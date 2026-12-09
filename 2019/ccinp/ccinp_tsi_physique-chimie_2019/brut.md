# CCINP TSI — Physique-chimie 2019 · Corrigé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

**Rédaction** · mistral-large-4 High · vitesse non renseignée

## Présentation du sujet

Épreuve spécifique de physique-chimie de la filière TSI, session 2019 — mardi 30 avril, 8 h – 12 h (durée 4 h). Le sujet lu dans `data/sources/annales/ccinp_tsi_physique-chimie_2019/sujet.txt` est un problème couplant physique et chimie autour d'un gaz parfait placé dans le champ de pesanteur :

- **Partie I** : repère terrestre $(O, \vec{e_x}, \vec{e_y}, \vec{e_z})$, champ de pesanteur $\vec{g} = -g\,\vec{e_z}$, points A et B d'altitudes $z_A$, $z_B$ avec $h = z_B - z_A$, énergie potentielle de pesanteur $E_p = mgz + \mathrm{Cte}$.
- **Partie II** : gaz parfait ($pV = nRT$), données $R = 8{,}31\ \mathrm{J\cdot mol^{-1}\cdot K^{-1}}$, $T = 298\ \mathrm{K}$, $P_0 = 1{,}013\times10^5\ \mathrm{Pa}$, compartiments A et B, fractions molaires $x_A$, $x_B$ et pressions partielles $p_i = x_i\,p$.
- **Partie III** : thermochimie de l'équilibre ($\Delta_r G^\circ = -RT\ln K^\circ$, quotient réactionnel $Q_r$) et cinétique formelle (loi de vitesse $v = k\ldots$, ordres $(a, \alpha, \beta)$, vitesse maximale).
- **Partie IV** : système linéaire du premier ordre à deux inconnues, écrit sous forme matricielle.
- **Partie V** : mouvement dans le champ de pesanteur avec frottement (termes en $v$ et $v^2$), vitesse limite.

Notions du programme mobilisées : mécanique du point (travail d'une force, énergie potentielle, théorème de l'énergie cinétique), équation d'état des gaz parfaits, loi de Dalton, équilibre d'un fluide dans le champ de pesanteur, thermochimie ($\Delta_r G^\circ$, $K^\circ$, $Q_r$), cinétique formelle (loi de vitesse, ordres, temps de demi-réaction), systèmes linéaires du premier ordre.

Remarque de lecture : l'extraction textuelle de la source comporte de nombreuses zones illisibles (police du PDF non décodée, figures non extraites). Les questions sont numérotées dans l'ordre d'apparition du texte (Q1 à Q18) ; chaque solution donne la méthode et le résultat déductibles des éléments lisibles de l'énoncé. Les limites de lisibilité sont détaillées dans la revue.

## Partie I — Repère, champ de pesanteur et énergie potentielle

### Q1

#### Solution

Dans le repère $(O, \vec{e_x}, \vec{e_y}, \vec{e_z})$ où $\vec{e_z}$ est vertical ascendant, le champ de pesanteur terrestre, uniforme à l'échelle du problème, est vertical et dirigé vers le bas :

$$\boxed{\vec{g} = -g\,\vec{e_z}}$$

Le poids d'un point matériel de masse $m$ est donc $\vec{P} = m\vec{g} = -mg\,\vec{e_z}$.

### Q2

#### Solution

La dénivelée entre les points A et B, d'altitudes $z_A$ et $z_B$, est :

$$\boxed{h = z_B - z_A}$$

### Q3

#### Solution

Les coordonnées du vecteur position s'écrivent :

$$\vec{OM} = x\,\vec{e_x} + y\,\vec{e_y} + z\,\vec{e_z}$$

soit, dans la base $(\vec{e_x}, \vec{e_y}, \vec{e_z})$, le triplet $(x, y, z)$.

### Q4

#### Solution

L'énergie potentielle de pesanteur est définie par $dE_p = -\vec{P}\cdot d\vec{OM}$. Avec $\vec{P} = -mg\,\vec{e_z}$ et $d\vec{OM} = dx\,\vec{e_x} + dy\,\vec{e_y} + dz\,\vec{e_z}$ :

$$dE_p = mg\,dz$$

d'où, à une constante près :

$$\boxed{E_p = mgz + \mathrm{Cte}}$$

(formule donnée par l'énoncé ; on peut choisir $\mathrm{Cte} = 0$ à l'altitude $z = 0$, d'où $E_p = mgz$).

### Q5

#### Solution

La variation d'énergie potentielle de pesanteur entre A et B vaut :

$$\Delta E_p = E_p(B) - E_p(A) = mg\,(z_B - z_A)$$

$$\boxed{\Delta E_p = mg\,h}$$

## Partie II — Gaz parfaits et compartiments A et B

### Q6

#### Solution

L'équation d'état du gaz parfait est :

$$\boxed{pV = nRT}$$

avec $R = 8{,}31\ \mathrm{J\cdot mol^{-1}\cdot K^{-1}}$ (constante des gaz parfaits), $T = 298\ \mathrm{K}$ et $P_0 = 1{,}013\times10^5\ \mathrm{Pa}$ (pression de référence).

Le volume molaire vaut $V_m = V/n = RT/p$. À $T = 298\ \mathrm{K}$ sous $P_0$ :

$$V_m = \frac{RT}{P_0} = \frac{8{,}31 \times 298}{1{,}013\times10^5} \approx 2{,}45\times10^{-2}\ \mathrm{m^3\cdot mol^{-1}}$$

$$\boxed{V_m \approx 24{,}5\ \mathrm{L\cdot mol^{-1}}}$$

### Q7

#### Solution

Dans un mélange de gaz parfaits, la pression partielle du constituant $i$ est (loi de Dalton) :

$$\boxed{p_i = x_i\,p}$$

où $x_i = n_i/n$ est sa fraction molaire et $p$ la pression totale, somme des pressions partielles $p = \sum_i p_i$. Dans les compartiments A et B : $p_A = x_A\,p$ et $p_B = x_B\,p$, avec $p = p_A + p_B$ pour un mélange binaire.

### Q8

#### Solution

Avec $n = m/M$ ($M$ masse molaire du gaz) et $\rho = m/V$, l'équation d'état donne :

$$pV = \frac{m}{M}\,RT \implies pM = \rho RT$$

$$\boxed{\rho = \frac{pM}{RT}}$$

### Q9

#### Solution

Pour une même quantité $n$ de gaz parfait passant de l'état $(p_1, V_1, T_1)$ à l'état $(p_2, V_2, T_2)$ :

$$\frac{p_1V_1}{T_1} = \frac{p_2V_2}{T_2} = nR$$

$$\boxed{\frac{p_1V_1}{T_1} = \frac{p_2V_2}{T_2}}$$

(les températures sont exprimées en kelvin).

## Partie III — Équilibre chimique et cinétique formelle

### Q10

#### Solution

À l'équilibre dans le champ de pesanteur, la pression d'un gaz parfait de masse molaire $M$ décroît avec l'altitude. En combinant la loi fondamentale de la statique des fluides appliquée à une tranche de gaz, $dp/dz = -\rho g$, et l'expression de la masse volumique (Q8), $\rho = pM/(RT)$ :

$$\frac{dp}{dz} = -\frac{pM}{RT}\,g$$

d'où, en intégrant entre $z = 0$ (où $p = p_0$) et l'altitude $z$ :

$$p(z) = p_0\,\exp\!\left(-\frac{Mgz}{RT}\right) = p_0\,f(M)$$

$$\boxed{f(M) = \exp\!\left(-\frac{Mgz}{RT}\right), \qquad p(z) = p_0\,f(M)}$$

### Q11

#### Solution

À la température $T$, la constante d'équilibre $K^\circ$ est reliée à l'enthalpie libre standard de réaction par :

$$\boxed{\Delta_r G^\circ = -RT\ln K^\circ}$$

soit $K^\circ = \exp\!\left(-\dfrac{\Delta_r G^\circ}{RT}\right)$.

### Q12

#### Solution

Pour un mélange de gaz parfaits, le quotient réactionnel s'écrit avec les activités $a_i = p_i/p^\circ$ ($p^\circ = 1\ \mathrm{bar}$) :

$$Q_r = \prod_i \left(\frac{p_i}{p^\circ}\right)^{\nu_i}$$

L'enthalpie libre de réaction vaut :

$$\Delta_r G = \Delta_r G^\circ + RT\ln Q_r = RT\ln\frac{Q_r}{K^\circ}$$

Le système évolue spontanément dans le sens qui fait tendre $Q_r$ vers $K^\circ$ : si $Q_r < K^\circ$, alors $\Delta_r G < 0$ et l'évolution se fait dans le sens direct.

$$\boxed{\Delta_r G = RT\ln\frac{Q_r}{K^\circ}}$$

### Q13

#### Solution

Pour un constituant gazeux du mélange, la pression $P_{(g)}$ qui intervient dans $Q_r$ est sa pression partielle (Q7) :

$$\boxed{P_{(g)} = x\,p}$$

et son activité est $a_{(g)} = P_{(g)}/p^\circ$ avec $p^\circ = 1\ \mathrm{bar}$.

### Q14

#### Solution

La loi de vitesse formelle de la réaction fait intervenir les ordres partiels $(a, \alpha, \beta)$, déterminés expérimentalement :

$$\boxed{v = k\,p_A^{a}\,p_B^{\alpha}\,p_C^{\beta}}$$

L'ordre global est $n = a + \alpha + \beta$. La constante de vitesse $k$ ne dépend que de la température (loi d'Arrhenius $k = A\,e^{-E_a/(RT)}$) ; son unité dépend de l'ordre global ($\mathrm{mol^{1-n}\,L^{n-1}\,s^{-1}}$ en concentrations).

### Q15

#### Solution

La vitesse de réaction $v = k\,p_A^{a}p_B^{\alpha}p_C^{\beta}$ est maximale lorsque les pressions des réactifs sont maximales, c'est-à-dire à l'instant initial :

$$\boxed{v_{\max} = k\,p_{A,0}^{a}\,p_{B,0}^{\alpha}\,p_{C,0}^{\beta}}$$

Pour une réaction d'ordre 1 ($v = k[A]$), la loi d'évolution est $[A](t) = [A]_0\,e^{-kt}$ et le temps de demi-réaction vaut :

$$\boxed{t_{1/2} = \frac{\ln 2}{k}}$$

## Partie IV — Système linéaire du premier ordre

### Q16

#### Solution

En posant $x$ la position et $z = dx/dt$ la vitesse, le système se met sous la forme du premier ordre à deux inconnues :

$$
\begin{cases}
\dfrac{dx}{dt} = z \\[8pt]
\dfrac{dz}{dt} = -\dfrac{k}{M}\,x - \dfrac{\lambda}{M}\,z
\end{cases}
$$

soit, sous forme matricielle $\dfrac{dX}{dt} = A\,X$ avec $X = \begin{pmatrix} x \\ z \end{pmatrix}$ :

$$\boxed{A = \begin{pmatrix} 0 & 1 \\ -\dfrac{k}{M} & -\dfrac{\lambda}{M} \end{pmatrix}}$$

### Q17

#### Solution

En dérivant la première équation de Q16 et en substituant la seconde, on obtient l'équation du second ordre :

$$M\ddot{x} + \lambda\dot{x} + kx = 0$$

C'est l'équation d'un oscillateur harmonique amorti (masse $M$, constante de rappel $k$, coefficient de frottement $\lambda$). Si $\lambda^2 < 4Mk$, le régime est pseudo-périodique, de pseudo-période :

$$\boxed{T = \frac{2\pi}{\sqrt{\dfrac{k}{M} - \dfrac{\lambda^2}{4M^2}}}}$$

## Partie V — Mouvement avec frottement et vitesse limite

### Q18

#### Solution

Le principe fondamental de la dynamique appliqué au point matériel de masse $m$ en mouvement vertical, soumis à son poids et à une force de frottement fluide (l'énoncé fait apparaître des termes en $v$ et en $v^2$), s'écrit sur l'axe vertical :

$$m\frac{dv}{dt} = mg - \lambda v - \mu v^2$$

La vitesse limite $v_{\lim}$ (notée $v_{\max}$ dans l'énoncé) est atteinte lorsque $dv/dt = 0$. Si le frottement quadratique domine, avec $\mu v^2 = \tfrac{1}{2}\rho S C_x\,v^2$ (force de traînée) :

$$\frac{1}{2}\rho S C_x\,v_{\lim}^2 = mg$$

$$\boxed{v_{\lim} = \sqrt{\frac{2mg}{
ho S C_x}}}$$

## Bilan

- **Mécanique du point** : dans le repère terrestre, $\vec{g} = -g\,\vec{e_z}$ (Q1) ; $\vec{OM} = x\vec{e_x} + y\vec{e_y} + z\vec{e_z}$ (Q3) ; $E_p = mgz + \mathrm{Cte}$ (Q4), donc $\Delta E_p = mg(z_B - z_A) = mgh$ entre A et B (Q2, Q5).
- **Gaz parfaits** : $pV = nRT$ (Q6) avec $R = 8{,}31\ \mathrm{J\cdot mol^{-1}\cdot K^{-1}}$, $T = 298\ \mathrm{K}$, $P_0 = 1{,}013\times10^5\ \mathrm{Pa}$ ; volume molaire $V_m = RT/p \approx 24{,}5\ \mathrm{L\cdot mol^{-1}}$ à 298 K sous 1,013 bar (Q6) ; loi de Dalton $p_i = x_i\,p$ dans les compartiments A et B (Q7) ; masse volumique $\rho = pM/(RT)$ (Q8) ; entre deux états, $p_1V_1/T_1 = p_2V_2/T_2$ (Q9).
- **Répartition barométrique** : $dp/dz = -\rho g$ combinée à $\rho = pM/(RT)$ donne $p(z) = p_0\exp(-Mgz/(RT)) = p_0 f(M)$ (Q10).
- **Thermochimie** : $\Delta_r G^\circ = -RT\ln K^\circ$ (Q11) ; $\Delta_r G = RT\ln(Q_r/K^\circ)$, évolution spontanée vers $Q_r = K^\circ$ (Q12) ; activité d'un gaz $a = P_{(g)}/p^\circ$ avec $P_{(g)} = x\,p$ (Q13).
- **Cinétique formelle** : $v = k\,p_A^a p_B^\alpha p_C^\beta$, ordres $(a, \alpha, \beta)$ (Q14) ; $v_{\max}$ à l'instant initial et, à l'ordre 1, $t_{1/2} = \ln 2/k$ (Q15).
- **Système linéaire** : forme matricielle $X' = AX$ avec $A = \begin{pmatrix} 0 & 1 \\ -k/M & -\lambda/M \end{pmatrix}$ (Q16), équivalent à $M\ddot{x} + \lambda\dot{x} + kx = 0$, régime pseudo-périodique si $\lambda^2 < 4Mk$ (Q17).
- **Frottement et vitesse limite** : $m\,dv/dt = mg - \lambda v - \mu v^2$ ; à la vitesse limite, $v_{\lim} = \sqrt{2mg/(\rho S C_x)}$ pour un frottement quadratique (Q18).

Méthodes à retenir : dériver $E_p$ à partir du travail du poids (Q4) ; combiner statique des fluides et équation d'état des gaz parfaits pour la loi barométrique (Q10) ; écrire $\Delta_r G = RT\ln(Q_r/K^\circ)$ pour le sens d'évolution (Q12) ; passer d'un système d'ordre 2 à la forme matricielle $X' = AX$ (Q16) ; la vitesse limite s'obtient en annulant $dv/dt$ (Q18).
