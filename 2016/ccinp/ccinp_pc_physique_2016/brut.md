# CCINP PC — Physique 2016 · Corrigé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | mistral-large-4 | high · vitesse non renseignée | non renseignée | — |

## Présentation du sujet

Épreuve spécifique de Physique du concours CCINP, filière PC, session 2016 (mercredi 4 mai 2016, 8 h–12 h, 4 h, calculatrices autorisées). L'énoncé comporte **deux problèmes indépendants**, de poids respectifs ≈ 45 % et 55 %, soit **48 questions** au total.

- **Problème A — Le haut-parleur électrodynamique** : modélisation du couplage électromécanique (équation électrique avec f.é.m. de déplacement $e = Blv$, équation mécanique de l'équipage mobile), régime sinusoïdal forcé et impédance du haut-parleur (impédance motionnelle, circuit équivalent avec $C_m$, $L_m$, $R_m$), étude énergétique (bilans de puissance, rendement).
- **Problème B — Radioactivité α** : généralités (particule α, électronvolt, modèle de la goutte liquide), probabilité de désintégration selon le modèle de Gamov (effet tunnel, barrière de Coulomb, coefficient de transmission, constante radioactive du polonium 210, barrière rectangulaire et équation de Schrödinger), énergie cinétique de la particule α, radioprotection (portée, règle de Bragg, loi de décroissance, activité massique, émission thermique).

**Limite de la source** : le sujet a été fourni en extraction textuelle sans OCR des figures ; pour les questions appuyées sur les courbes (figures 4, 6 et 12), la méthode est donnée et les valeurs déductibles du texte sont indiquées, la limite étant signalée dans la revue.

## Problème A — Le haut-parleur électrodynamique

Données : $B = 1{,}05$ T, $l = 3{,}81$ m, $m = 4{,}0$ g, puis $k = 1\,250$ N·m⁻¹ et $\lambda = 1{,}0$ kg·s⁻¹.

**A.1 — Étude temporelle du fonctionnement**

### Q1 (A.1.1)
#### Solution
Le haut-parleur est un **convertisseur électromécanique** : il convertit l'énergie électrique reçue à ses bornes (tension $u$, courant $i$) en énergie mécanique de l'équipage mobile (déplacement $z$, vitesse $v$) grâce à la force de Laplace exercée sur la bobine dans l'entrefer. Le couplage est **réversible** : le déplacement de la bobine dans le champ $\vec{B}$ y engendre une f.é.m. induite $e = Blv$ (loi de Faraday). L'énergie mécanique est ensuite transmise à l'air sous forme d'onde acoustique.

### Q2 (A.1.2.1)
#### Solution
La bobine se déplace à la vitesse d'entraînement $\vec{v} = v\,\vec{u_z}$ dans le champ magnétique radial $\vec{B} = B\,\vec{u_r}$. Chaque porteur de charge $q$ du conducteur subit la force de Lorentz $q\,\vec{v}\wedge\vec{B}$, qui développe le long du fil une f.é.m. de déplacement. Par la loi de Faraday, c'est la variation du flux magnétique coupé par la bobine qui intervient : $\Phi = Bl\,z$, donc $e = -\mathrm{d}\Phi/\mathrm{d}t$. Avec les conventions de la figure 2, on pose :
$$e(t) = B\,l\,v(t)$$

### Q3 (A.1.2.2)
#### Solution
Loi des mailles sur le schéma de la figure 2 (avec l'orientation de la flèche de $e$) :
$$u(t) = R\,i(t) + L\,\frac{\mathrm{d}i(t)}{\mathrm{d}t} - e(t)$$
- $R\,i$ : tension aux bornes de la résistance de la bobine (pertes par effet Joule) ;
- $L\,\mathrm{d}i/\mathrm{d}t$ : f.é.m. d'auto-induction (tension aux bornes de l'inductance) ;
- $-e$ : f.é.m. induite par le déplacement de la bobine dans l'entrefer, terme de couplage électromécanique ($e = Blv$).

### Q4 (A.1.3)
#### Solution
Force élémentaire de Laplace :
$$\mathrm{d}\vec{F}_L = i(t)\,\mathrm{d}\vec{l}\wedge\vec{B}$$
Avec $\mathrm{d}\vec{l} = \mathrm{d}l\,\vec{u_\theta}$ et $\vec{B} = B\,\vec{u_r}$ :
$$\mathrm{d}\vec{F}_L = -\,i(t)\,B\,\mathrm{d}l\,\vec{u_z}$$
car $\vec{u_\theta}\wedge\vec{u_r} = -\vec{u_z}$. Sur tout le bobinage (longueur totale $l$) :
$$\vec{F}_L = -\,i(t)\,l\,B\,\vec{u_z}$$

### Q5 (A.1.4)
#### Solution
Interprétation des termes du PFD $m\,\mathrm{d}v/\mathrm{d}t = -ilB\,\vec{u_z} - kz\,\vec{u_z} - \lambda\vec{v}$ :
- $-ilB\,\vec{u_z}$ : **force de Laplace** (force motrice électromagnétique) ;
- $-kz\,\vec{u_z}$ : **force de rappel élastique** des suspensions (spider + suspension périphérique), de raideur $k$ ;
- $-\lambda\vec{v}$ : **force de frottement fluide visqueux**, proportionnelle à la vitesse.

Équation mécanique (avec $v = \dot{z}$) :
$$m\,\ddot{z} + \lambda\,\dot{z} + k\,z = -\,B\,l\,i(t)$$

### Q6 (A.2.1)
#### Solution
En notation complexe (à $u = U\,e^{j\omega t}$ on associe la grandeur réelle $\mathrm{Re}(u)$, partie réelle) :
$$u = (R + jL\omega)\,i - B\,l\,v$$
$$\left(\lambda + j\left(m\omega - \frac{k}{\omega}\right)\right)v = -\,B\,l\,i$$
ou, avec $v = j\omega z$ :
$$\left(k - m\omega^2 + j\lambda\omega\right)z = -\,B\,l\,i$$

### Q7 (A.2.2)
#### Solution
En éliminant $v$ entre les deux équations :
$$Z(\omega) = \frac{u}{i} = R + jL\omega + \frac{(Bl)^2}{\lambda + j\left(m\omega - \dfrac{k}{\omega}\right)}$$

### Q8 (A.2.3)
#### Solution
Par identification avec $Z = Z_e + Z_m$ (série) :
$$Z_e(\omega) = R + jL\omega$$
(impédance propre, partie purement électrique)
$$Z_m(\omega) = \frac{(Bl)^2}{\lambda + j\left(m\omega - \dfrac{k}{\omega}\right)}$$
(impédance motionnelle, partie purement mécanique).

### Q9 (A.2.4)
#### Solution
$$Y_m(\omega) = \frac{1}{Z_m(\omega)} = \frac{\lambda + j\left(m\omega - \dfrac{k}{\omega}\right)}{(Bl)^2}$$
soit
$$Y_m(\omega) = j\,C_m\,\omega + \frac{1}{j\,L_m\,\omega} + \frac{1}{R_m}$$
avec
$$C_m = \frac{m}{(Bl)^2}, \qquad L_m = \frac{(Bl)^2}{k}, \qquad R_m = \frac{(Bl)^2}{\lambda}$$
Application numérique : $Bl = 1{,}05\times3{,}81 = 4{,}00$ et $(Bl)^2 = 16{,}0$, donc :
$$C_m = \frac{4{,}0\times10^{-3}}{16{,}0} = 2{,}5\times10^{-4}\ \text{F}$$
$$L_m = \frac{16{,}0}{1\,250} = 12{,}8\times10^{-3}\ \text{H} = 12{,}8\ \text{mH}$$
$$R_m = \frac{16{,}0}{1{,}0} = 16\ \Omega$$
Valeurs conformes à celles données dans l'énoncé.

### Q10 (A.2.5)
#### Solution
Schéma équivalent : la résistance $R$ et l'inductance $L$ en série, le tout en série avec le dipôle formé de $C_m$, $L_m$ et $R_m$ **en parallèle** (car $Y_m$ est une admittance de parallèle) :

```text
          R       L
   ┌───/\/\/────(((────┬────┬────┐
   │                   │    │    │
  (u)                 C_m  L_m  R_m    → i(t)
   │                   │    │    │
   └───────────────────┴────┴────┘
```

### Q11 (A.2.6)
#### Solution
On a $\lambda + j(m\omega - k/\omega) = \lambda\left[1 + jR_m\left(C_m\omega - \dfrac{1}{L_m\omega}\right)\right]$ et $(Bl)^2/\lambda = R_m$, donc :
$$Z_m = \frac{R_m}{1 + jR_m\left(C_m\omega - \dfrac{1}{L_m\omega}\right)}$$
Sa partie réelle est :
$$\mathrm{Re}(Z_m) = \frac{R_m}{1 + R_m^2\left(C_m\omega - \dfrac{1}{L_m\omega}\right)^2}$$
d'où :
$$R_T = R + \frac{R_m}{1 + R_m^2\left(C_m\,\omega - \dfrac{1}{L_m\,\omega}\right)^2}$$

### Q12 (A.2.7)
#### Solution
Hors résonance ($\omega\to 0$ ou $\omega\to\infty$), le terme motionnel tend vers 0 : la courbe de la figure 4 admet pour asymptote $R_T = R$, lu sur l'axe des ordonnées :
$$\boxed{R = 8\ \Omega}$$
La résonance a lieu quand $C_m\omega_0 = 1/(L_m\omega_0)$, soit $L_mC_m\omega_0^2 = 1$. Comme $L_mC_m = m/k$, on retrouve la condition $m\omega_0^2 = k$ :
$$\omega_0 = \sqrt{\frac{k}{m}} = \sqrt{\frac{1\,250}{4{,}0\times10^{-3}}} \approx 559\ \text{rad·s}^{-1}$$
$$f_0 = \frac{\omega_0}{2\pi} \approx 89\ \text{Hz}$$
Cohérence : au pic de la figure 4 ($\omega \approx 560$ rad·s⁻¹), $R_T = R + R_m = 8 + 16 = 24\ \Omega$, ce qui correspond au maximum de la courbe.

### Q13 (A.3.1)
#### Solution
En multipliant la loi des mailles par $i$ :
$$u\,i = \frac{\mathrm{d}}{\mathrm{d}t}\left(\frac{1}{2}L i^2\right) + R\,i^2 - e\,i$$
soit
$$u(t)\,i(t) = \frac{\mathrm{d}E_{magn}}{\mathrm{d}t} + P_J + P_L$$
avec
$$E_{magn} = \frac{1}{2}L\,i^2, \qquad P_J = R\,i^2, \qquad P_L = -\,e\,i = -\,B\,l\,v\,i$$
$P_L$ est la **puissance de la force de Laplace** cédée à l'équipage mobile. Interprétation : la puissance fournie par la source se répartit entre stockage magnétique, pertes Joule dans la bobine et transfert vers la partie mécanique.

### Q14 (A.3.2)
#### Solution
En multipliant le PFD par $v$ (projection sur la vitesse) :
$$\frac{\mathrm{d}}{\mathrm{d}t}\left(\frac{1}{2}m v^2\right) = -\,B\,l\,v\,i - k\,z\,\dot{z} - \lambda v^2$$
soit
$$\frac{\mathrm{d}E_c}{\mathrm{d}t} + \lambda\,v^2 + \frac{\mathrm{d}E_{pe}}{\mathrm{d}t} = P_A$$
avec
$$E_c = \frac{1}{2}m\,v^2, \qquad E_{pe} = \frac{1}{2}k\,z^2, \qquad P_A = -\,B\,l\,i\,v = -\,e\,i$$
$P_A$ : puissance de la force de Laplace reçue par l'équipage mobile ; $\lambda v^2$ : puissance dissipée par le frottement fluide.

### Q15 (A.3.3)
#### Solution
En combinant Q13 et Q14, avec $E_M = E_c + E_{pe}$ :
$$u(t)\,i(t) = \frac{\mathrm{d}E_{magn}}{\mathrm{d}t} + P_J + \frac{\mathrm{d}E_M}{\mathrm{d}t} + \lambda\,v(t)^2$$
Le dernier terme est la puissance dissipée par les frottements fluides qui — l'hypothèse étant une conversion mécanique → acoustique sans perte — devient la puissance acoustique rayonnée.

### Q16 (A.3.4)
#### Solution
En régime périodique établi, les valeurs moyennes des dérivées de $E_{magn}$ et de $E_M$ sont nulles, donc :
$$P_S = \langle u\,i\rangle = R\,\langle i^2\rangle + \lambda\,\langle v^2\rangle$$
La **puissance utile** est $P_u = \lambda\langle v^2\rangle$ (rayonnée sous forme acoustique). Le rendement vaut :
$$\eta = \frac{P_u}{P_S} = \frac{\lambda\,\langle v^2\rangle}{R\,\langle i^2\rangle + \lambda\,\langle v^2\rangle}$$

### Q17 (A.3.5)
#### Solution
En sinusoïdal, $\langle u\,i\rangle = R_T\,I_{eff}^2$ (seule la partie réelle de $Z$ dissipe de la puissance moyenne). D'autre part $\lambda\langle v^2\rangle = \mathrm{Re}(Z_m)\,I_{eff}^2$ avec $\mathrm{Re}(Z_m) = R_T - R$. Donc :
$$\eta = \frac{R_T - R}{R_T}$$

### Q18 (A.3.6)
#### Solution
$\eta = \mathrm{Re}(Z_m)/(R + \mathrm{Re}(Z_m))$ est maximale quand $\mathrm{Re}(Z_m)$ est maximale, c'est-à-dire à la résonance $C_m\omega = 1/(L_m\omega)$, soit $\omega = \omega_0 = \sqrt{k/m}$ :
$$f = f_0 \approx 89\ \text{Hz}, \qquad \eta_{max} = \frac{R_m}{R + R_m} = \frac{16}{24} \approx 0{,}67$$
La figure 6 montre un pic de $\eta$ vers $\omega \approx 560$ rad·s⁻¹ : accord avec $f_0 = 89$ Hz et avec les valeurs numériques précédentes.

### Q19 (A.3.7)
#### Solution
L'utilisation est intéressante **au voisinage de la résonance** $f_0 \approx 89$ Hz, là où $\eta$ est proche de son maximum (≈ 0,67). L'oreille humaine perçoit les sons de **20 Hz à 20 kHz**.

### Q20 (A.3.8)
#### Solution
Un haut-parleur n'a un bon rendement qu'au voisinage de sa fréquence de résonance $f_0$ (fixée par $k$ et $m$) ; il ne peut couvrir seul, avec un rendement correct, toute la bande audible (20 Hz – 20 kHz). D'où les enceintes à **plusieurs haut-parleurs** (grave, médium, aigu), chacun travaillant dans sa bande de fréquences, associés à des filtres répartiteurs.

## Problème B — Radioactivité α

Données : $h = 6{,}63\times10^{-34}$ J·s, $\hbar = 1{,}05\times10^{-34}$ J·s, $N_A = 6{,}02\times10^{23}$ mol⁻¹, $e = 1{,}6\times10^{-19}$ C, $\varepsilon_0 = 1/(36\pi\times10^9)$ F·m⁻¹, $1$ u ≈ $1{,}66\times10^{-27}$ kg, $m_\alpha \approx 4$ u, $m_X \approx A$ u.

**B.1 — Généralités**

### Q21 (B.1.1)
#### Solution
La particule α est un **noyau d'hélium 4** $^{4}_{2}\mathrm{He}$ : 2 protons et 2 neutrons, de charge $+2e$. Oui, elle est sensible aux champs électriques et magnétiques (force de Lorentz $q\vec{E} + q\vec{v}\wedge\vec{B}$ avec $q = +2e > 0$) : elle est déviée par $\vec{E}$ et $\vec{B}$.

### Q22 (B.1.2)
#### Solution
C'est la **conservation de la charge électrique** (conservation du nombre de protons $Z$) qui donne le nombre de protons du noyau fils :
$$Z_Y = Z_X - 2$$

### Q23 (B.1.3)
#### Solution
Partant du repos, l'électron accéléré sous la tension $U_{AB} = 1$ V acquiert l'énergie cinétique $eU$ (théorème de l'énergie cinétique) :
$$1\ \text{eV} = e\times 1\ \text{V} = 1{,}6\times10^{-19}\ \text{J}$$

### Q24 (B.1.4)
#### Solution
Masse du noyau : $m \approx A\,u = \rho\,\frac{4}{3}\pi R^3$ (masse volumique $\rho$ constante), d'où
$$R = \left(\frac{3A\,u}{4\pi\rho}\right)^{1/3} = r_0\,A^{1/3}$$
Le modèle de la goutte liquide suppose un grand nombre de nucléons : il est **peu approprié pour le noyau d'hélium 4** ($A = 4$), noyau très léger où les effets de structure quantique dominent.

**B.2 — Estimation de la probabilité de désintégration α**

### Q25 (B.2.1)
#### Solution
C'est l'**effet tunnel**. Classiquement, il n'y a pas de désintégration α si $E_\alpha < V_2$ (la particule reste confinée dans le puits) ; en mécanique quantique, la probabilité de transmission n'est jamais nulle, sauf si la barrière est infranchissable (hauteur ou épaisseur infinie, $P \to 0$).

### Q26 (B.2.2)
#### Solution
Le puits de potentiel est dû à l'**interaction forte** (nucléaire) : attractive, très intense, de très courte portée (quelques fm), elle confine la particule α à l'intérieur du noyau (puits de profondeur $-V_1$) et est négligeable à l'extérieur.

### Q27 (B.2.3)
#### Solution
Pour $r > R$, seule subsiste l'interaction **de Coulomb** (répulsive) entre la particule α (charge $+2e$) et le noyau fils (charge $+(Z-2)e$) :
$$V(r) = \frac{K}{r}, \qquad K = \frac{2(Z-2)e^2}{4\pi\varepsilon_0}$$

### Q28 (B.2.4.1)
#### Solution
Avec $Z = 84$ (polonium 210) :
$$K = \frac{2\times 82\times(1{,}6\times10^{-19})^2}{4\pi\varepsilon_0} \approx 3{,}8\times10^{-26}\ \text{J·m} \approx 236\ \text{MeV·fm}$$
Point de retour classique, défini par $V(R_2) = E_\alpha$ :
$$R_2 = \frac{K}{E_\alpha} = \frac{236}{5{,}4}\ \text{fm} \approx 43{,}7\ \text{fm} \approx 4{,}4\times10^{-14}\ \text{m}$$
Hauteur de la barrière au bord du puits ($r = R_1$) :
$$V_2 = \frac{K}{R_1} = \frac{236}{7{,}6}\ \text{MeV} \approx 31\ \text{MeV}$$
**Barrière épaisse** : épaisseur $a = R_2 - R_1 \approx 36$ fm, très supérieure à la longueur d'onde de de Broglie de la particule α ($\lambda = h/\sqrt{2m_\alpha E_\alpha} \approx 6$ fm) ; de plus $E_\alpha = 5{,}4$ MeV $< V_2 \approx 31$ MeV : l'approximation de barrière épaisse (WKB) est justifiée.

### Q29 (B.2.4.2)
#### Solution
Le facteur de Gamov s'évalue par l'intégrale WKB :
$$\gamma = \frac{2}{\hbar}\int_{R_1}^{R_2}\sqrt{2m_\alpha\left(\frac{K}{r} - E_\alpha\right)}\,\mathrm{d}r$$
$$\gamma = \frac{2K}{\hbar}\sqrt{\frac{2m_\alpha}{E_\alpha}}\left[\arccos\sqrt{\frac{R_1}{R_2}} - \sqrt{\frac{R_1}{R_2}\left(1-\frac{R_1}{R_2}\right)}\right] \approx 68$$
d'où
$$P \approx e^{-\gamma} \approx e^{-68} \approx 3\times10^{-30}$$
**Ordre de grandeur : $P \sim 10^{-30}$.**

### Q30 (B.2.4.3)
#### Solution
Dans le puits, l'énergie cinétique de la particule α vaut $E_\alpha + V_1$ (le potentiel y vaut $-V_1$), donc sa vitesse est $v = \sqrt{2(E_\alpha+V_1)/m_\alpha}$. Elle parcourt $2R_1$ par aller-retour, d'où :
$$f = \frac{v}{2R_1} = \frac{1}{2R_1}\sqrt{\frac{2(E_\alpha+V_1)}{m_\alpha}}$$
$$f = \frac{1}{2\times7{,}6\times10^{-15}}\sqrt{\frac{2\times(15{,}4\times1{,}6\times10^{-13})}{6{,}64\times10^{-27}}} \approx 1{,}8\times10^{21}\ \text{s}^{-1}$$

### Q31 (B.2.4.4)
#### Solution
La probabilité par unité de temps d'émission est le produit du nombre d'essais par seconde par la probabilité de transmission à chaque essai :
$$\lambda = f\,P \approx 1{,}8\times10^{21}\times 3\times10^{-30}$$
$$\boxed{\lambda \approx 5\times10^{-9}\ \text{s}^{-1}}$$

### Q32 (B.2.5.1)
#### Solution
L'équation de Schrödinger stationnaire $-\frac{\hbar^2}{2m_\alpha}\varphi'' + V\varphi = E_\alpha\varphi$ donne, selon les régions :
- région 1 ($V = -V_1$) : $\varphi_1 = A\,e^{jk_1 r} + B\,e^{-jk_1 r}$ avec
$$k_1 = \frac{\sqrt{2m_\alpha(E_\alpha+V_1)}}{\hbar}$$
- région 2 ($V = V_2 > E_\alpha$) : $\varphi_2 = C\,e^{k_2 r} + D\,e^{-k_2 r}$ avec
$$k_2 = \frac{\sqrt{2m_\alpha(V_2-E_\alpha)}}{\hbar}$$
- région 3 ($V = 0$) : $\varphi_3 = F\,e^{jk_3 r} + G\,e^{-jk_3 r}$ avec
$$k_3 = \frac{\sqrt{2m_\alpha E_\alpha}}{\hbar}$$
En région 2, ce sont des **ondes évanescentes** (exponentielles réelles, non propagatives). Allure : sinusoïdale en région 1, exponentielle en région 2 (terme décroissant dominant), sinusoïdale à nouveau en région 3 (onde transmise).

### Q33 (B.2.5.2)
#### Solution
$$G = 0$$
Justification : il n'y a pas d'onde incidente venant de $r \to +\infty$ (la particule arrive de la région 1) ; en région 3, seule existe l'onde transmise, se propageant vers les $r$ croissants (condition de rayonnement sortant).

### Q34 (B.2.5.3)
#### Solution
Le potentiel étant fini par morceaux, la fonction d'onde **et sa dérivée** sont continues en $r = R_1$ et $r = R_2$ (sinon $\varphi''$ contiendrait des distributions et le courant de probabilité ne serait pas conservé) :
$$\varphi_1(R_1) = \varphi_2(R_1)$$
$$\varphi_1'(R_1) = \varphi_2'(R_1)$$
$$\varphi_2(R_2) = \varphi_3(R_2)$$
$$\varphi_2'(R_2) = \varphi_3'(R_2)$$

### Q35 (B.2.5.4)
#### Solution
$J_1 = \frac{\hbar k_1}{m_\alpha}\left(|A|^2 - |B|^2\right)\vec{u_r}$ est la somme du courant incident et du courant réfléchi. La quantité
$$J_{inc} = \frac{\hbar k_1}{m_\alpha}|A|^2\,\vec{u_r}$$
est le **courant de probabilité de l'onde incidente** (propagation vers les $r$ croissants). Le coefficient de transmission est le rapport du courant transmis au courant incident :
$$P = \frac{J_{trans}}{J_{inc}} = \frac{k_3|F|^2}{k_1|A|^2}$$
$$P = \frac{k_3}{k_1}\left|\frac{F}{A}\right|^2$$

### Q36 (B.2.5.5)
#### Solution
Épaisseur de la barrière :
$$a = R_2 - R_1 \approx 43{,}7 - 7{,}6 = 36{,}1\ \text{fm} \approx 3{,}6\times10^{-14}\ \text{m}$$
Avec $V_2 - E_\alpha \approx 25{,}7$ MeV :
$$k_2 = \frac{\sqrt{2m_\alpha(V_2-E_\alpha)}}{\hbar} \approx 2{,}2\times10^{15}\ \text{m}^{-1}$$
$$P \approx e^{-2k_2 a} = e^{-2\times2{,}2\times10^{15}\times3{,}6\times10^{-14}} \approx e^{-161} \approx 10^{-70}$$
La barrière rectangulaire donne $P \sim 10^{-70}$, très inférieure à la valeur de Gamov ($10^{-30}$) : la barrière de Coulomb, qui décroît comme $1/r$, est bien plus « basse et étroite » en moyenne que le rectangle de hauteur $V_2$ sur toute l'épaisseur. C'est la **valeur de Gamov ($P \sim 10^{-30}$) qui est la plus crédible**, car elle tient compte de la forme réelle $V(r) = K/r$.

**B.3 — Estimation de l'énergie cinétique de la particule α**

### Q37 (B.3.1)
#### Solution
Conservation de la quantité de mouvement dans le repère galiléen du laboratoire, le noyau père étant au repos :
$$\vec{p}_X = \vec{p}_\alpha + \vec{p}_Y = \vec{0}$$
$$\vec{p}_Y = -\,\vec{p}_\alpha$$
Les flèches noires de la figure 7 représentent les **vecteurs quantité de mouvement** de la particule α et du noyau fils : opposés, de même norme.

### Q38 (B.3.2)
#### Solution
Conservation de l'énergie totale (père non excité et au repos) :
$$m_X c^2 = m_\alpha c^2 + E_{c\alpha} + E_\alpha^* + m_Y c^2 + E_{cY} + E_Y^*$$
Le premier état excité du noyau d'hélium 4 étant à 20 MeV, valeur supérieure à $Q_\alpha$ (compris entre 4 et 10 MeV), on a $E_\alpha^* = 0$. Avec $Q_\alpha = (m_X - m_\alpha - m_Y)c^2$ :
$$Q_\alpha = E_{c\alpha} + E_{cY} + E_Y^*$$

### Q39 (B.3.3)
#### Solution
De $\vec{p}_Y = -\vec{p}_\alpha$ : $m_\alpha v_\alpha = m_Y v_Y$, donc $E_{cY} = \frac{m_\alpha}{m_Y}E_{c\alpha}$. En reportant dans le bilan :
$$E_{c\alpha} = \frac{m_Y}{m_\alpha+m_Y}\,(Q_\alpha - E_Y^*)$$
Condition nécessaire (mais pas suffisante) de désintégration : $E_{c\alpha} > 0$, soit $Q_\alpha > E_Y^*$ (en particulier $Q_\alpha > 0$). C'est cohérent avec B.2.1 : disposer de l'énergie nécessaire ($Q_\alpha > 0$) ne suffit pas, il faut encore franchir la barrière de Coulomb — ici par effet tunnel, puisque $E_\alpha < V_2$.

### Q40 (B.3.4)
#### Solution
Avec $\dfrac{m_\alpha}{m_Y} \approx \dfrac{4}{A-4}$ :
$$E_{c\alpha} = \frac{A-4}{A}\,(Q_\alpha - E_Y^*)$$
Le polonium 210 est un émetteur α « pur » ($E_Y^* = 0$), avec $Q_\alpha = 5{,}4$ MeV :
$$E_{c\alpha} = \frac{206}{210}\times 5{,}4\ \text{MeV} \approx 5{,}3\ \text{MeV}$$

### Q41 (B.3.5)
#### Solution
Pour les émetteurs non purs (²³⁸U, ²³⁵U), le noyau fils peut être émis dans un état excité ($E_Y^* > 0$) : la particule α emporte alors moins d'énergie, d'où **plusieurs raies α discrètes** au lieu d'une seule. Les modèles de la partie B.2 supposent une particule α préformée avec une énergie $E_\alpha$ bien définie et un noyau fils dans son état fondamental : ils s'appliquent bien aux émetteurs purs, et seulement raie par raie (énergie et barrière différentes) aux autres ; la probabilité de préformation elle-même varie d'un noyau à l'autre. Ce sont les principales limites du modèle de Gamov.

**B.4 — Radioprotection associée à la radioactivité α**

### Q42 (B.4.1.1)
#### Solution
Dans l'air (CNTP), la portée vaut $L = 0{,}32\,E_{c\alpha}^{3/2}$ cm avec $E_{c\alpha}$ en MeV ; pour $E_{c\alpha}$ entre 4 et 9 MeV :
$$L \approx 2{,}6\ \text{cm}\ \text{à}\ 8{,}6\ \text{cm}$$
Quelques centimètres d'air (ou la couche morte de la peau) arrêtent donc les α : **pas de danger d'irradiation externe**. En revanche, ingérés ou inhalés, les émetteurs α irradient directement les tissus vivants (irradiation interne très dangereuse).

### Q43 (B.4.1.2)
#### Solution
Règle de Bragg :
$$\frac{L_{eau}}{L_{air}} = \frac{\rho_{air}\,M_{eau}}{\rho_{eau}\,M_{air}} = \frac{1{,}3\times10^{-3}\times 18}{1{,}0\times 29} \approx 8\times10^{-4}$$
Pour $E_{c\alpha} = 5$ MeV ($L_{air} \approx 3{,}6$ cm), la portée dans l'eau n'est plus que $L_{eau} \approx 3\ \mu$m. Une pellicule d'eau de rosée de quelques micromètres absorbe donc tous les α émis par le sol : **non**, tant que la rosée recouvre la zone, un détecteur placé au-dessus du sol ne détecte plus les α et aucune cartographie rapide n'est possible (il faut attendre l'évaporation de la rosée). Celle-ci a du moins l'avantage de fixer la contamination au sol.

### Q44 (B.4.2)
#### Solution
Loi de décroissance radioactive :
$$N(t) = N_0\,e^{-\lambda t}$$
Sur la figure 12, $N$ est divisée par 2 en $T_{1/2} \approx 138$ jours, d'où :
$$\lambda = \frac{\ln 2}{T_{1/2}} = \frac{0{,}693}{138\times 86\,400\ \text{s}} \approx 5{,}8\times10^{-8}\ \text{s}^{-1}$$
Comparaison avec la partie B.2 ($\lambda \approx 5\times10^{-9}$ s⁻¹ dans le modèle de Gamov) : accord à un facteur ≈ 10 près, ce qui valide l'ordre de grandeur du modèle. Masse initiale de l'échantillon :
$$m_0 = N_0\,m_{^{210}\mathrm{Po}} = N_0\times 210\,u \approx 3{,}5\times10^{-25}\,N_0\ \text{kg}$$
(avec $N_0$ lu à l'instant initial sur la figure 12 — étiquettes d'axe illisibles dans l'extraction textuelle, voir revue).

### Q45 (B.4.3)
#### Solution
$$T_{1/2} = \frac{\ln 2}{\lambda}$$
Avec $\lambda \approx 5{,}8\times10^{-8}$ s⁻¹ : $T_{1/2} \approx 1{,}2\times10^{7}$ s, soit **≈ 138 jours** pour le polonium 210. Après 10 périodes, $N = N_0/2^{10} \approx N_0/1000$ : il reste environ 0,1 % des noyaux initiaux, ce qui est en pratique négligeable — la règle des « 10 périodes » est raisonnable, à nuancer si l'activité initiale était très élevée (il reste toujours des noyaux résiduels).

### Q46 (B.4.4)
#### Solution
L'assertion est **fondée au sens de l'activité massique** : d'après le tableau 1, $A_m(^{239}\mathrm{Pu}) = 2{,}3\times10^{9}$ Bq/g contre $A_m(^{235}\mathrm{U}) = 8{,}0\times10^{4}$ Bq/g (facteur ≈ 3×10⁴), et $A_m(^{238}\mathrm{Pu}) = 6{,}3\times10^{11}$ Bq/g contre $A_m(^{238}\mathrm{U}) = 1{,}2\times10^{4}$ Bq/g (facteur ≈ 5×10⁷). Cela se comprend par la loi $\lambda = \ln 2/T_{1/2}$ : les périodes du plutonium (87,7 a ; 2,4×10⁴ a) sont beaucoup plus courtes que celles de l'uranium (7×10⁸ a ; 4,5×10⁹ a), donc un gramme de plutonium contient des noyaux qui se désintègrent bien plus vite. Nuances : les énergies des α émis sont voisines (≈ 5 MeV), donc la dangerosité par désintégration est comparable ; en revanche l'**émission thermique** du plutonium est bien plus forte (²³⁸Pu : 5,6×10² W/kg), ce qui contraint fortement le stockage du combustible usagé ; enfin le ²⁴¹Pu est un émetteur β⁻ (période 14,4 a), qui pose un problème de radioprotection différent de celui des α.

### Q47 (B.4.5)
#### Solution
Le polonium 210 a une **activité massique colossale** ($1{,}7\times10^{14}$ Bq/g) : une fraction de microgramme délivre déjà une activité interne potentiellement létale. C'est un **émetteur α pur** : les α, arrêtés par quelques centimètres d'air, ne sont **pas détectables à l'extérieur du corps** (discrétion : aucun signal externe ne trahit la présence du poison), mais une fois ingéré, chaque désintégration dépose plusieurs MeV dans une portée de quelques dizaines de micromètres de tissu vivant → lésions cellulaires massives et syndrome d'irradiation aiguë mortel. Sa période (138 j) est assez longue pour agir, et assez courte pour que l'activité massique soit énorme. C'est donc un poison radiotoxique interne « idéal », indétectable extérieurement.

### Q48 (B.4.6)
#### Solution
L'émission thermique (W/kg) est la **puissance thermique dégagée par kilogramme de matière** lors des désintégrations (produit de l'activité massique par l'énergie moyenne déposée par particule émise). Pour l'exploitant : le combustible neuf (²³⁵U et ²³⁸U seuls) dégage environ 10⁻⁵–10⁻⁶ W/kg, ce qui est négligeable ; mais le combustible usagé contient du plutonium et d'autres noyaux apparus dans le réacteur, beaucoup plus « chauds » (²³⁸Pu : 5,6×10² W/kg) : il faut **évacuer en permanence cette puissance résiduelle** (refroidissement des piscines d'entreposage, dimensionnement des emballages de transport, protection contre tout défaut de refroidissement, sous peine de dégradation du combustible).

## Bilan

- **Problème A (haut-parleur)** : couplage électromécanique — équation électrique $u = Ri + L\dot{i} - e$ avec $e = Blv$, équation mécanique $m\ddot{z} + \lambda\dot{z} + kz = -Bl\,i$ ; impédance $Z = R + jL\omega + (Bl)^2/(\lambda + j(m\omega - k/\omega))$, impédance motionnelle équivalente au parallèle $(C_m, L_m, R_m)$ avec $C_m = m/(Bl)^2 = 2{,}5\times10^{-4}$ F, $L_m = (Bl)^2/k = 12{,}8$ mH, $R_m = (Bl)^2/\lambda = 16\ \Omega$ ; $R = 8\ \Omega$ (asymptote de $R_T$), $f_0 = \frac{1}{2\pi}\sqrt{k/m} = 89$ Hz ; bilans de puissance : $P_S = R\langle i^2\rangle + \lambda\langle v^2\rangle$, $P_u = \lambda\langle v^2\rangle$, $\eta = (R_T - R)/R_T$, maximal à la résonance ($\eta_{max} = R_m/(R+R_m) \approx 0{,}67$) ; un seul haut-parleur ne couvre pas la bande 20 Hz–20 kHz, d'où les enceintes multi-haut-parleurs.
- **Problème B (radioactivité α)** : effet tunnel et barrière de Coulomb ($K = 2(Z-2)e^2/4\pi\varepsilon_0$) ; pour le ²¹⁰Po : $R_2 \approx 44$ fm, $V_2 \approx 31$ MeV, $\gamma \approx 68$, $P \sim 10^{-30}$, $f \approx 1{,}8\times10^{21}$ s⁻¹, $\lambda = fP \approx 5\times10^{-9}$ s⁻¹ (modèle), contre $\lambda_{exp} \approx 5{,}8\times10^{-8}$ s⁻¹ ($T_{1/2} = 138$ j) ; barrière rectangulaire : $P \approx e^{-2k_2 a} \sim 10^{-70}$, non crédible ; énergie de la particule α : $E_{c\alpha} = \frac{A-4}{A}(Q_\alpha - E_Y^*) \approx 5{,}3$ MeV pour le ²¹⁰Po ; portée dans l'air ≈ 3–9 cm, dans l'eau ≈ quelques µm (règle de Bragg) → pas d'irradiation externe, mais danger majeur en cas d'ingestion/inhalation ; activité massique du ²¹⁰Po : 1,7×10¹⁴ Bq/g.
- **Limites** : figures 4, 6 et 12 non OCRisées — lectures graphiques (R = 8 Ω, pic de η vers ω₀, T₁/₂ ≈ 138 j) données avec la méthode ; limites détaillées dans la revue.
