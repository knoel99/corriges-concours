# CCINP TSI — Physique-chimie 2019 · Corrigé guidé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

**Rédaction** · mistral-large-4 High · vitesse non renseignée

## Présentation du sujet

Épreuve spécifique de physique-chimie de la filière TSI, session 2019 — mardi 30 avril, 8 h – 12 h (durée 4 h). Le sujet lu dans `data/sources/annales/ccinp_tsi_physique-chimie_2019/sujet.txt` est un problème couplant physique et chimie autour d'un gaz parfait placé dans le champ de pesanteur. Le découpage en parties et ce que chacune mobilise :

- **Partie I (Q1 à Q5) — repère, pesanteur, énergie potentielle** : un repère terrestre $(O, \vec{e_x}, \vec{e_y}, \vec{e_z})$, le champ de pesanteur $\vec{g} = -g\,\vec{e_z}$, deux points A et B d'altitudes $z_A$, $z_B$ ($h = z_B - z_A$), et l'énergie potentielle de pesanteur $E_p = mgz + \mathrm{Cte}$. C'est la mise en place géométrique et énergétique du problème.
- **Partie II (Q6 à Q9) — gaz parfaits et compartiments A/B** : l'équation d'état $pV = nRT$, les données numériques $R = 8{,}31\ \mathrm{J\cdot mol^{-1}\cdot K^{-1}}$, $T = 298\ \mathrm{K}$, $P_0 = 1{,}013\times10^5\ \mathrm{Pa}$, puis les compartiments A et B avec fractions molaires $x_A$, $x_B$ et pressions partielles $p_i = x_i\,p$ (loi de Dalton).
- **Partie III (Q10 à Q15) — équilibre chimique et cinétique formelle** : la fonction $f(M)$ de la loi barométrique, la constante d'équilibre $K^\circ$ reliée à $\Delta_r G^\circ = -RT\ln K^\circ$, le quotient réactionnel $Q_r$, la pression d'un gaz $P_{(g)} = x\,p$, la loi de vitesse $v = k\ldots$ avec les ordres $(a, \alpha, \beta)$ et la vitesse maximale.
- **Partie IV (Q16 à Q17) — système linéaire du premier ordre** : un système à deux inconnues $(x, z)$ écrit sous forme matricielle $X' = AX$, équivalent à un oscillateur amorti.
- **Partie V (Q18) — mouvement avec frottement et vitesse limite** : équation du mouvement avec des termes en $v$ et $v^2$, et la vitesse limite $v_{\max}$.

Notions du programme mobilisées : mécanique du point (travail d'une force, énergie potentielle, théorème de l'énergie cinétique), équation d'état des gaz parfaits, loi de Dalton, équilibre d'un fluide dans le champ de pesanteur, thermochimie ($\Delta_r G^\circ$, $K^\circ$, $Q_r$), cinétique formelle (loi de vitesse, ordres, temps de demi-réaction), systèmes linéaires du premier ordre.

Questions abordables à ne pas laisser passer : Q1, Q2, Q3, Q4, Q5, Q6, Q7, Q11, Q13 (résultats directs du cours ou de l'énoncé). Questions plus techniques : Q10 (loi barométrique, à mener en combinant deux lois), Q12 (signe de $\Delta_r G$), Q16-Q17 (forme matricielle et équation du second ordre), Q18 (vitesse limite). Gestion du temps : environ 40 min pour les parties I et II, 1 h 15 pour la partie III, 45 min pour les parties IV et V, en gardant 15 min de relecture.

Remarque de lecture : l'extraction textuelle de la source comporte de nombreuses zones illisibles (police du PDF non décodée, figures non extraites). Les questions sont numérotées dans l'ordre d'apparition du texte (Q1 à Q18) ; chaque indication oriente la méthode et chaque solution donne le résultat déductible des éléments lisibles de l'énoncé. Les limites de lisibilité sont détaillées dans la revue.

## Partie I — Repère, champ de pesanteur et énergie potentielle

Rappel de cours : dans un repère terrestre $(O, \vec{e_x}, \vec{e_y}, \vec{e_z})$ avec $\vec{e_z}$ vertical ascendant, le champ de pesanteur uniforme vaut $\vec{g} = -g\,\vec{e_z}$ ($g \approx 9{,}81\ \mathrm{m\cdot s^{-2}}$) ; le poids est $\vec{P} = m\vec{g}$. L'énergie potentielle de pesanteur vérifie $dE_p = -\vec{P}\cdot d\vec{OM}$.

### Q1

> [!INDICATION]
> Quel est la direction et le sens du champ de pesanteur terrestre, et quelle base du repère est verticale ?

#### Solution

Dans le repère $(O, \vec{e_x}, \vec{e_y}, \vec{e_z})$ où $\vec{e_z}$ est vertical ascendant, le champ de pesanteur terrestre, uniforme à l'échelle du problème, est vertical et dirigé vers le bas :

$$\boxed{\vec{g} = -g\,\vec{e_z}}$$

Le poids d'un point matériel de masse $m$ est donc $\vec{P} = m\vec{g} = -mg\,\vec{e_z}$.

### Q2

> [!INDICATION]
> La dénivelée h entre deux points est la différence de leurs altitudes : laquelle est soustraite à laquelle pour que h soit positif si B est au-dessus de A ?

#### Solution

La dénivelée entre les points A et B, d'altitudes $z_A$ et $z_B$, est :

$$\boxed{h = z_B - z_A}$$

### Q3

> [!INDICATION]
> Décomposer le vecteur position $\vec{OM}$ sur la base du repère : quelles coordonnées accompagnent $\vec{e_x}$, $\vec{e_y}$, $\vec{e_z}$ ?

#### Solution

Les coordonnées du vecteur position s'écrivent :

$$\vec{OM} = x\,\vec{e_x} + y\,\vec{e_y} + z\,\vec{e_z}$$

soit, dans la base $(\vec{e_x}, \vec{e_y}, \vec{e_z})$, le triplet $(x, y, z)$.

### Q4

> [!INDICATION]
> Partir de la définition $dE_p = -\vec{P}\cdot d\vec{OM}$ ; calculer le produit scalaire avec $\vec{P} = -mg\vec{e_z}$.

> [!INDICATION]
> Intégrer $dE_p = mg\,dz$ : à quoi sert la constante d'intégration ?

#### Solution

L'énergie potentielle de pesanteur est définie par $dE_p = -\vec{P}\cdot d\vec{OM}$. Avec $\vec{P} = -mg\,\vec{e_z}$ et $d\vec{OM} = dx\,\vec{e_x} + dy\,\vec{e_y} + dz\,\vec{e_z}$ :

$$dE_p = mg\,dz$$

d'où, à une constante près :

$$\boxed{E_p = mgz + \mathrm{Cte}}$$

(formule donnée par l'énoncé ; on peut choisir $\mathrm{Cte} = 0$ à l'altitude $z = 0$, d'où $E_p = mgz$).

> [!METHODE]
> Pour retrouver une énergie potentielle à partir de la force, toujours écrire $dE_p = -\vec{F}\cdot d\vec{OM}$ et projeter sur l'axe du mouvement.

### Q5

> [!INDICATION]
> Appliquer la formule de Q4 en B et en A, puis faire la différence ; faire apparaître h de Q2.

#### Solution

La variation d'énergie potentielle de pesanteur entre A et B vaut :

$$\Delta E_p = E_p(B) - E_p(A) = mg\,(z_B - z_A)$$

$$\boxed{\Delta E_p = mg\,h}$$

> [!PIEGE]
> Ne pas écrire $\Delta E_p = -mgh$ sans précaution : le signe dépend de l'orientation de l'axe $z$ (ici $z$ ascendant, donc $\Delta E_p = +mgh$ quand B est au-dessus de A).

## Partie II — Gaz parfaits et compartiments A et B

Rappel de cours : un gaz parfait vérifie $pV = nRT$ ($R = 8{,}31\ \mathrm{J\cdot mol^{-1}\cdot K^{-1}}$). Dans un mélange, la loi de Dalton donne la pression partielle $p_i = x_i\,p$ avec $x_i = n_i/n$, et $p = \sum_i p_i$. La masse volumique se déduit de $n = m/M$ et $\rho = m/V$.

### Q6

> [!INDICATION]
> Écrire l'équation d'état du gaz parfait et lire les données numériques de l'énoncé (R, T, P₀).

> [!INDICATION]
> Le volume molaire est $V_m = V/n = RT/p$ ; l'application numérique se fait à T = 298 K et p = P₀ = 1,013×10⁵ Pa.

#### Solution

L'équation d'état du gaz parfait est :

$$\boxed{pV = nRT}$$

avec $R = 8{,}31\ \mathrm{J\cdot mol^{-1}\cdot K^{-1}}$ (constante des gaz parfaits), $T = 298\ \mathrm{K}$ et $P_0 = 1{,}013\times10^5\ \mathrm{Pa}$ (pression de référence).

Le volume molaire vaut $V_m = V/n = RT/p$. À $T = 298\ \mathrm{K}$ sous $P_0$ :

$$V_m = \frac{RT}{P_0} = \frac{8{,}31 \times 298}{1{,}013\times10^5} \approx 2{,}45\times10^{-2}\ \mathrm{m^3\cdot mol^{-1}}$$

$$\boxed{V_m \approx 24{,}5\ \mathrm{L\cdot mol^{-1}}}$$

### Q7

> [!INDICATION]
> Loi de Dalton : la pression partielle d'un constituant d'un mélange de gaz parfaits est le produit de sa fraction molaire par la pression totale.

#### Solution

Dans un mélange de gaz parfaits, la pression partielle du constituant $i$ est (loi de Dalton) :

$$\boxed{p_i = x_i\,p}$$

où $x_i = n_i/n$ est sa fraction molaire et $p$ la pression totale, somme des pressions partielles $p = \sum_i p_i$. Dans les compartiments A et B : $p_A = x_A\,p$ et $p_B = x_B\,p$, avec $p = p_A + p_B$ pour un mélange binaire.

### Q8

> [!INDICATION]
> Exprimer n avec la masse m et la masse molaire M (n = m/M), et la masse volumique avec m et V (ρ = m/V) ; combiner avec pV = nRT.

#### Solution

Avec $n = m/M$ ($M$ masse molaire du gaz) et $\rho = m/V$, l'équation d'état donne :

$$pV = \frac{m}{M}\,RT \implies pM = \rho RT$$

$$\boxed{\rho = \frac{pM}{RT}}$$

### Q9

> [!INDICATION]
> Écrire pV = nRT dans l'état 1 et dans l'état 2, avec la même quantité n de gaz : que reste-t-il en égalité ?

#### Solution

Pour une même quantité $n$ de gaz parfait passant de l'état $(p_1, V_1, T_1)$ à l'état $(p_2, V_2, T_2)$ :

$$\frac{p_1V_1}{T_1} = \frac{p_2V_2}{T_2} = nR$$

$$\boxed{\frac{p_1V_1}{T_1} = \frac{p_2V_2}{T_2}}$$

(les températures sont exprimées en kelvin).

> [!PIEGE]
> Ne jamais appliquer cette égalité avec des températures en degré Celsius : l'équation d'état exige des kelvin.

## Partie III — Équilibre chimique et cinétique formelle

Rappel de cours : l'enthalpie libre standard de réaction et la constante d'équilibre sont liées par $\Delta_r G^\circ = -RT\ln K^\circ$. À un état quelconque, $\Delta_r G = \Delta_r G^\circ + RT\ln Q_r = RT\ln(Q_r/K^\circ)$ ; le système évolue spontanément vers l'équilibre ($Q_r \to K^\circ$). L'activité d'un gaz parfait dans un mélange est $a = p_i/p^\circ$ avec $p^\circ = 1\ \mathrm{bar}$. En cinétique formelle, $v = k\prod_i [i]^{\text{ordre}_i}$, l'ordre étant expérimental.

### Q10

> [!INDICATION]
> Un gaz parfait à l'équilibre dans le champ de pesanteur : écrire la loi fondamentale de la statique des fluides pour une tranche d'épaisseur dz, $dp/dz = -\rho g$.

> [!INDICATION]
> Remplacer ρ par son expression en fonction de p, M, R, T (Q8), puis séparer les variables p et z et intégrer entre 0 et z.

#### Solution

À l'équilibre dans le champ de pesanteur, la pression d'un gaz parfait de masse molaire $M$ décroît avec l'altitude. En combinant la loi fondamentale de la statique des fluides appliquée à une tranche de gaz, $dp/dz = -\rho g$, et l'expression de la masse volumique (Q8), $\rho = pM/(RT)$ :

$$\frac{dp}{dz} = -\frac{pM}{RT}\,g$$

d'où, en intégrant entre $z = 0$ (où $p = p_0$) et l'altitude $z$ :

$$p(z) = p_0\,\exp\!\left(-\frac{Mgz}{RT}\right) = p_0\,f(M)$$

$$\boxed{f(M) = \exp\!\left(-\frac{Mgz}{RT}\right), \qquad p(z) = p_0\,f(M)}$$

> [!METHODE]
> La loi barométrique s'obtient toujours par le même enchaînement : statique des fluides ($dp/dz = -\rho g$) + équation d'état du gaz parfait ($\rho = pM/RT$) + séparation des variables.

### Q11

> [!INDICATION]
> C'est la relation de définition entre constante d'équilibre et enthalpie libre standard de réaction ; l'écrire, puis isoler K°.

#### Solution

À la température $T$, la constante d'équilibre $K^\circ$ est reliée à l'enthalpie libre standard de réaction par :

$$\boxed{\Delta_r G^\circ = -RT\ln K^\circ}$$

soit $K^\circ = \exp\!\left(-\dfrac{\Delta_r G^\circ}{RT}\right)$.

### Q12

> [!INDICATION]
> Exprimer le quotient réactionnel Q_r avec les activités des gaz (pressions partielles sur p°), puis écrire Δ_rG = Δ_rG° + RT ln Q_r.

> [!INDICATION]
> Faire apparaître K° grâce à Q11 ; discuter le signe de Δ_rG selon que Q_r est inférieur ou supérieur à K°.

#### Solution

Pour un mélange de gaz parfaits, le quotient réactionnel s'écrit avec les activités $a_i = p_i/p^\circ$ ($p^\circ = 1\ \mathrm{bar}$) :

$$Q_r = \prod_i \left(\frac{p_i}{p^\circ}\right)^{\nu_i}$$

L'enthalpie libre de réaction vaut :

$$\Delta_r G = \Delta_r G^\circ + RT\ln Q_r = RT\ln\frac{Q_r}{K^\circ}$$

Le système évolue spontanément dans le sens qui fait tendre $Q_r$ vers $K^\circ$ : si $Q_r < K^\circ$, alors $\Delta_r G < 0$ et l'évolution se fait dans le sens direct.

$$\boxed{\Delta_r G = RT\ln\frac{Q_r}{K^\circ}}$$

### Q13

> [!INDICATION]
> La pression P(g) d'un constituant gazeux dans le mélange est sa pression partielle : utiliser la loi de Dalton (Q7).

#### Solution

Pour un constituant gazeux du mélange, la pression $P_{(g)}$ qui intervient dans $Q_r$ est sa pression partielle (Q7) :

$$\boxed{P_{(g)} = x\,p}$$

et son activité est $a_{(g)} = P_{(g)}/p^\circ$ avec $p^\circ = 1\ \mathrm{bar}$.

### Q14

> [!INDICATION]
> La loi de vitesse formelle s'écrit v = k fois le produit des pressions (ou concentrations) des réactifs élevés à leurs ordres partiels ; l'énoncé donne les ordres (a, α, β).

#### Solution

La loi de vitesse formelle de la réaction fait intervenir les ordres partiels $(a, \alpha, \beta)$, déterminés expérimentalement :

$$\boxed{v = k\,p_A^{a}\,p_B^{\alpha}\,p_C^{\beta}}$$

L'ordre global est $n = a + \alpha + \beta$. La constante de vitesse $k$ ne dépend que de la température (loi d'Arrhenius $k = A\,e^{-E_a/(RT)}$) ; son unité dépend de l'ordre global ($\mathrm{mol^{1-n}\,L^{n-1}\,s^{-1}}$ en concentrations).

### Q15

> [!INDICATION]
> La vitesse v = k… dépend des pressions des réactifs : à quel instant sont-elles maximales ?

> [!INDICATION]
> Pour un ordre 1, intégrer v = k[A] = -d[A]/dt pour trouver [A](t), puis définir t_{1/2} par [A](t_{1/2}) = [A]_0/2.

#### Solution

La vitesse de réaction $v = k\,p_A^{a}p_B^{\alpha}p_C^{\beta}$ est maximale lorsque les pressions des réactifs sont maximales, c'est-à-dire à l'instant initial :

$$\boxed{v_{\max} = k\,p_{A,0}^{a}\,p_{B,0}^{\alpha}\,p_{C,0}^{\beta}}$$

Pour une réaction d'ordre 1 ($v = k[A]$), la loi d'évolution est $[A](t) = [A]_0\,e^{-kt}$ et le temps de demi-réaction vaut :

$$\boxed{t_{1/2} = \frac{\ln 2}{k}}$$

> [!PIEGE]
> Le temps de demi-réaction $t_{1/2} = \ln 2/k$ n'est valable qu'à l'ordre 1 ; aux autres ordres, il dépend de la concentration initiale.

## Partie IV — Système linéaire du premier ordre

Rappel de cours : pour transformer une équation du second ordre $M\ddot{x} + \lambda\dot{x} + kx = 0$ en système du premier ordre, on pose $z = \dot{x}$ ; on obtient $X' = AX$ avec $A = \begin{pmatrix} 0 & 1 \\ -k/M & -\lambda/M \end{pmatrix}$. Le régime est pseudo-périodique si $\lambda^2 < 4Mk$.

### Q16

> [!INDICATION]
> Poser z = dx/dt : quelles sont alors dx/dt et dz/dt en fonction de x et z (les coefficients de l'énoncé sont M, λ, k) ?

> [!INDICATION]
> Écrire le système sous la forme matricielle dX/dt = A X, avec X = (x, z)ᵀ : remplir la matrice A (2×2).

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

> [!INDICATION]
> Dériver dx/dt = z, puis remplacer dz/dt par la seconde équation de Q16 : quelle équation du second ordre obtient-on sur x ?

> [!INDICATION]
> Reconnaître l'oscillateur amorti M ẍ + λ ẋ + k x = 0 ; discuter le régime selon le signe de λ² − 4Mk et donner la pseudo-période.

#### Solution

En dérivant la première équation de Q16 et en substituant la seconde, on obtient l'équation du second ordre :

$$M\ddot{x} + \lambda\dot{x} + kx = 0$$

C'est l'équation d'un oscillateur harmonique amorti (masse $M$, constante de rappel $k$, coefficient de frottement $\lambda$). Si $\lambda^2 < 4Mk$, le régime est pseudo-périodique, de pseudo-période :

$$\boxed{T = \frac{2\pi}{\sqrt{\dfrac{k}{M} - \dfrac{\lambda^2}{4M^2}}}}$$

## Partie V — Mouvement avec frottement et vitesse limite

Rappel de cours : le principe fondamental de la dynamique projeté sur l'axe vertical donne $m\,dv/dt = mg - f(v)$, où $f(v)$ est la force de frottement fluide (linéaire en $v$, ou quadratique en $v^2$ : $f = \tfrac{1}{2}\rho S C_x v^2$). La vitesse limite est atteinte quand $dv/dt = 0$.

### Q18

> [!INDICATION]
> Appliquer le principe fondamental de la dynamique à la masse m en mouvement vertical : quels termes (poids, frottements en v et v²) apparaissent dans m dv/dt ?

> [!INDICATION]
> La vitesse limite v_lim (v_max de l'énoncé) est la vitesse atteinte quand dv/dt = 0 : égaler alors le poids au frottement ; si le terme en v² domine, isoler v_lim.

#### Solution

Le principe fondamental de la dynamique appliqué au point matériel de masse $m$ en mouvement vertical, soumis à son poids et à une force de frottement fluide (l'énoncé fait apparaître des termes en $v$ et en $v^2$), s'écrit sur l'axe vertical :

$$m\frac{dv}{dt} = mg - \lambda v - \mu v^2$$

La vitesse limite $v_{\lim}$ (notée $v_{\max}$ dans l'énoncé) est atteinte lorsque $dv/dt = 0$. Si le frottement quadratique domine, avec $\mu v^2 = \tfrac{1}{2}\rho S C_x\,v^2$ (force de traînée) :

$$\frac{1}{2}\rho S C_x\,v_{\lim}^2 = mg$$

$$\boxed{v_{\lim} = \sqrt{\frac{2mg}{\rho S C_x}}}$$

> [!METHODE]
> Pour toute vitesse limite : poser dv/dt = 0 dans l'équation du mouvement, il reste une équation algébrique sur v_lim.

## Bilan

- **Mécanique du point** : $\vec{g} = -g\vec{e_z}$ (Q1) ; $\vec{OM} = x\vec{e_x} + y\vec{e_y} + z\vec{e_z}$ (Q3) ; $E_p = mgz + \mathrm{Cte}$ obtenue par $dE_p = -\vec{P}\cdot d\vec{OM}$ (Q4) ; $\Delta E_p = mg(z_B - z_A) = mgh$ (Q2, Q5).
- **Gaz parfaits** : $pV = nRT$ (Q6) avec $R = 8{,}31\ \mathrm{J\cdot mol^{-1}\cdot K^{-1}}$, $T = 298\ \mathrm{K}$, $P_0 = 1{,}013\times10^5\ \mathrm{Pa}$ ; $V_m = RT/p \approx 24{,}5\ \mathrm{L\cdot mol^{-1}}$ (Q6) ; loi de Dalton $p_i = x_i\,p$ (Q7) ; $\rho = pM/(RT)$ (Q8) ; $p_1V_1/T_1 = p_2V_2/T_2$ en kelvin (Q9).
- **Loi barométrique** : $dp/dz = -\rho g$ + $\rho = pM/(RT)$ donnent $p(z) = p_0\exp(-Mgz/(RT)) = p_0 f(M)$ (Q10).
- **Thermochimie** : $\Delta_r G^\circ = -RT\ln K^\circ$ (Q11) ; $\Delta_r G = RT\ln(Q_r/K^\circ)$, évolution vers $Q_r = K^\circ$ (Q12) ; $a_{(g)} = P_{(g)}/p^\circ$ avec $P_{(g)} = x\,p$ (Q13).
- **Cinétique formelle** : $v = k\,p_A^a p_B^\alpha p_C^\beta$ (Q14) ; $v_{\max}$ à $t = 0$ et $t_{1/2} = \ln 2/k$ à l'ordre 1 (Q15).
- **Système linéaire** : $X' = AX$, $A = \begin{pmatrix} 0 & 1 \\ -k/M & -\lambda/M \end{pmatrix}$ (Q16), équivalent à $M\ddot{x} + \lambda\dot{x} + kx = 0$, pseudo-périodique si $\lambda^2 < 4Mk$ (Q17).
- **Vitesse limite** : $m\,dv/dt = mg - \lambda v - \mu v^2$ ; $v_{\lim} = \sqrt{2mg/(\rho S C_x)}$ si le frottement quadratique domine (Q18).

Méthodes à retenir : dériver $E_p$ à partir du travail du poids (Q4) ; combiner statique des fluides et équation d'état pour la loi barométrique (Q10) ; écrire $\Delta_r G = RT\ln(Q_r/K^\circ)$ pour le sens d'évolution (Q12) ; passer d'une équation d'ordre 2 à la forme matricielle $X' = AX$ en posant $z = \dot{x}$ (Q16) ; la vitesse limite s'obtient en annulant $dv/dt$ (Q18). Questions classiques transposables : loi barométrique de l'atmosphère, évolution d'un système chimique vers l'équilibre, oscillateur amorti, chute avec frottement fluide.
