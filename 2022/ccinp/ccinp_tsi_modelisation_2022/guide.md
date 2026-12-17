# CCINP TSI — Modélisation 2022 · Corrigé guidé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | mistral-large-4 | high · vitesse non renseignée | non renseignée | — |

## Présentation du sujet

Trois parties indépendantes sur le stabilisateur d'images Slick, 17 questions. **Partie I — Capteur MEMS** : modèle mécanique oscillateur (masse $m_4$, deux ressorts $k$, deux amortisseurs $\mu$), équation du second ordre forcée par l'accélération $a(t)$ de la caméra, puis modèle électrique à pont de capacités différentiel donnant la tension de sortie $v_3(t)$. **Partie II — Orientation** : matrices de rotation, angles de Cardan (avec le blocage de Cardan), quaternions représentés par des matrices 4×4 (lois de multiplication, norme, endomorphisme $u_Q$). **Partie III — Matériau du bras** : poutre encastrée en flexion (raideur $K=3EI/L^3$), section tubulaire rectangulaire, indice de performance $I_p=E/\rho$ sur un diagramme log-log. Questions les plus accessibles : Q1, Q4, Q7–Q10, Q13–Q14, Q16. Durée : 3 h.

---

# Partie I — Capteur d'accélération MEMS

### Q1

> [!INDICATION]
> TRD sur 4 selon $\vec x_0$ ; poser $x=x_4-x_3$, $a=\ddot x_3$.

#### Solution

a) $m_4\ddot x_4=-2k x-2\mu\dot x$ → $\ddot x+\frac{2\mu}{m_4}\dot x+\frac{2k}{m_4}x=-a(t)$.
b) $f\ll f_0=\frac1{2\pi}\sqrt{\frac{2k}{m_4}}$ (quasi-statique).

### Q2

> [!INDICATION]
> Loi des nœuds en $v_3$ avec les deux branches R et C ; $v_1=\frac{V_s}2+V_1\sin\omega t$, $v_2=\frac{V_s}2-V_1\sin\omega t$.

#### Solution

a) $C_1(\dot v_1-\dot v_3)+C_2(\dot v_2-\dot v_3)=\frac{V_s-v_3}{R}$.
b) $\dot v_3+\frac{v_3}{\tau}=\frac{C_1-C_2}{C_1+C_2}V_1\omega\cos\omega t+\frac{V_s}{2\tau}$, $\tau=\frac{R(C_1+C_2)}2$.

### Q3

> [!INDICATION]
> $C=\frac{\varepsilon S}e$ ; écartement $d\mp x$.

#### Solution

a) $C_1=\frac{\varepsilon S}{d-x}$, $C_2=\frac{\varepsilon S}{d+x}$ → $\frac{C_1-C_2}{C_1+C_2}=\frac xd$.
b) $a=-\frac{2k}{m_4}x=-\frac{2kd}{m_4}\frac{v_3(t)-V_s/2}{V_1\sin\omega t}$.

---

# Partie II — Orientation de la caméra

## II.1 — Angles de Cardan

### Q4

> [!INDICATION]
> Passage entre deux bases orthonormées directes.

#### Solution

$R^TR=I_3$, $\det R=1$ → $R\in SO_3(\mathbb R)$.

### Q5

> [!INDICATION]
> Lire $A_{31}=-\sin\theta$, $A_{32}$, $A_{33}$, $A_{11}$.

#### Solution

a) $A^TA=I_3$, $\det A=1$ : rotation.
b) $(\varphi,\theta,\psi)=(\frac\pi2,\frac\pi4,\frac{3\pi}4)$, unique dans les intervalles donnés.

### Q6

> [!INDICATION]
> $B_{31}=-\sin\theta=-1$.

#### Solution

a) Rotation (vérifier $B^TB=I_3$, $\det B=1$).
b) $\theta=\frac\pi2$ et $\psi-\varphi=\frac\pi2$ seulement.
c) Blocage de Cardan : perte d'un degré de liberté, singularité du redressement.

## II.2 — Quaternions

### Q7

> [!INDICATION]
> Combinaison linéaire de matrices de la forme $M(a,b,c,d)$.

#### Solution

H est un sous-espace vectoriel de $M_4(\mathbb R)$.

### Q8

> [!INDICATION]
> Les $E_i$ ont des 1 à des positions disjointes.

#### Solution

Famille libre → base de H, $\dim H=4$.

### Q9

> [!INDICATION]
> Calcul matriciel direct.

#### Solution

a) $E_1I_4=E_1$, $E_1^2=-I_4$, $E_1E_2=E_3$, $E_1E_3=-E_2$.
b) La table de multiplication reste dans H.

### Q10

> [!INDICATION]
> $Q^T$ ; produit ; déterminant.

#### Solution

a) $Q^T=aI_4-bE_1-cE_2-dE_3$.
b) $QQ^T=N(Q)I_4$.
c) $|\det Q|=N(Q)^2$, $p=2$.
d) Oui pour tout $Q\ne0$ (car $N(Q)=0\Rightarrow Q=0$).

### Q11

> [!INDICATION]
> Linéarité ; $N(Q)=1$.

#### Solution

a) Endomorphisme de H.
b) $u_Q(I_4)=I_4$, $u_Q(Q)=Q$ : valeur propre 1.
c) $Q'=bE_1+cE_2+dE_3$ vecteur propre pour 1, dans $\mathrm{Vect}(E_1,E_2,E_3)$.

### Q12

> [!INDICATION]
> $a=b=c=\frac12$, $d=-\frac12$.

#### Solution

a) $N(Q)=1$ ; première colonne $(1,0,0,0)^T$.
b) $A_Q=\begin{pmatrix}1&0&0&0\\0&0&1&0\\0&0&0&-1\\0&-1&0&0\end{pmatrix}$.
c) F stable ; matrice de $f$ : $\begin{pmatrix}0&1&0\\0&0&-1\\-1&0&0\end{pmatrix}$.
d) Axe : vecteur propre de $f$ pour 1 → $E_1+E_2-E_3$.

---

# Partie III — Matériau du bras 1

### Q13

> [!INDICATION]
> Moment fléchissant en $x$ ; $EIv''=M_f$ ; encastrement en 0.

#### Solution

a) $M_f(x)=-F(L-x)$.
b) $EI v''=M_f$ ; $v(0)=v'(0)=0$.
c) $v(x)=-\frac{F}{EI}(\frac{Lx^2}2-\frac{x^3}6)$ ; $v(L)=-\frac{FL^3}{3EI}$.

### Q14

> [!INDICATION]
> $K=F/|v(L)|$.

#### Solution

$K=\frac{3EI}{L^3}$.

### Q15

> [!INDICATION]
> $I=\frac{bh^3-(b-2e)(h-2e)^3}{12}$ ; développer à l'ordre 1 en $e$.

#### Solution

a) $I=\frac{bh^3-(b-2e)(h-2e)^3}{12}$.
b) $I\approx\frac{(3b+h)h^2e}{6}$.

### Q16

> [!INDICATION]
> Éliminer $e$ entre (6), (7) et $I=\frac{KL^3}{3E}$.

#### Solution

$m=\frac{4KL^4(b+h)}{(3b+h)h^2}\times\frac{\rho}{E}$ : $\alpha=4$, $f(\rho,E)=\frac{\rho}{E}$, $g=\frac{KL^4(b+h)}{(3b+h)h^2}$.

### Q17

> [!INDICATION]
> $\log E=\log\rho+\log I_p$ : droites de pente 1.

#### Solution

Meilleur $I_p$ = plus grande ordonnée à l'origine → carbures (SiC, B$_4$C, WC) ; avec les contraintes (Re > 140 MPa, eau/UV) : carbure de silicium, ou alliage de magnésium parmi les métaux.

---

## Compléments de calcul détaillés

- Q1 : pulsation propre $\omega_0=\sqrt{2k/m_4}$, facteur de qualité $Q=\frac{m_4\omega_0}{2\mu}=\frac12\sqrt{\frac{2km_4}{\mu^2}}$... (ordre : $Q=\frac{\sqrt{2km_4}}{2\mu}$).
- Q2 : en régime permanent, $v_3(t)=\frac{V_s}2+\frac{C_1-C_2}{C_1+C_2}V_1\sin\omega t$ ; l'amplitude du terme utile est $\frac{x}{d}V_1$.
- Q5 : vérification : avec $(\frac\pi2,\frac\pi4,\frac{3\pi}4)$, $R_3R_2R_1$ redonne bien A.
- Q10.c : $\det(QQ^T)=\det(Q)\det(Q^T)=\det(Q)^2=N(Q)^4$ car $\det(N(Q)I_4)=N(Q)^4$.
- Q12.b : la matrice de rotation associée à Q dans la base $(E_1,E_2,E_3)$ est $\begin{pmatrix}0&1&0\\0&0&-1\\-1&0&0\end{pmatrix}$, de trace $-1$... (rotation d'angle $2\arccos(a)=2\arccos(1/2)=\frac{2\pi}3$ autour de $E_1+E_2-E_3$, ce qui correspond bien à la matrice B de Q6).
- Q13.c : $v(x)=-\frac{F}{6EI}(3Lx^2-x^3)$ ; flèche $v(L)=-\frac{FL^3}{3EI}$ (résultat classique de la poutre encastrée chargée en bout).
- Q15 : $(b-2e)(h-2e)^3\approx bh^3-2eh^3-6bhe^2+...$ ; à l'ordre 1 en $e$ : $I\approx\frac{2eh(b^2... )}{}$... le résultat annoncé $\frac{(3b+h)h^2e}{6}$ s'obtient en développant $(h-2e)^3\approx h^3-6h^2e$ : $I\approx\frac{bh^3-(b-2e)(h^3-6h^2e)}{12}\approx\frac{6bh^2e+2eh^3}{12}=\frac{(3b+h)h^2e}{6}$.
- Q16 : avec $K$ imposé, $I=\frac{KL^3}{3E}$, puis $e=\frac{6I}{(3b+h)h^2}$, et $m=2\rho e(b+h)L$. La masse est minimale quand $\rho/E$ est minimal, soit $I_p=E/\rho$ maximal.
- Q17 : sur le diagramme log-log, $\log E$ en fonction de $\log\rho$ ; les droites de pente 1 ont pour ordonnée à l'origine $\log I_p$. Le meilleur matériau est celui de plus grande ordonnée : en haut à gauche du nuage, les céramiques dures (carbure de bore B$_4$C, carbure de silicium SiC, carbure de tungstène WC) ; parmi les métaux, les alliages de magnésium. Les contraintes (limite élastique > 140 MPa, tenue à l'eau salée et aux UV) orientent vers le **carbure de silicium** ou un **alliage de magnésium** traité.

---

## Bilan

- Partie I : $\ddot x+\frac{2\mu}{m_4}\dot x+\frac{2k}{m_4}x=-a$ ; $f\ll\frac1{2\pi}\sqrt{2k/m_4}$ ; $\tau=\frac{R(C_1+C_2)}2$ ; $\frac{C_1-C_2}{C_1+C_2}=\frac xd$ ; $a=-\frac{2kd}{m_4}\frac{v_3-V_s/2}{V_1\sin\omega t}$.
- Partie II : $R\in SO_3$ ; Cardan $(\frac\pi2,\frac\pi4,\frac{3\pi}4)$, blocage à $\theta=\frac\pi2$ ; quaternions : $\dim H=4$, $E_1^2=-I_4$, $E_1E_2=E_3$, $E_1E_3=-E_2$, $Q^TQ^T=N(Q)I_4$, $|\det Q|=N(Q)^2$, $u_Q(M)=QMQ^T$ de valeur propre 1 sur $I_4$ et $Q$ ; exemple : axe $E_1+E_2-E_3$.
- Partie III : $M_f=-F(L-x)$, $EI v''=M_f$, $v(L)=-\frac{FL^3}{3EI}$, $K=\frac{3EI}{L^3}$, $I\approx\frac{(3b+h)h^2e}{6}$, $m\approx2\rho e(b+h)L=\frac{4KL^4(b+h)}{(3b+h)h^2}\frac{\rho}{E}$, $I_p=\frac E\rho$ à maximiser (droite de pente 1 en log-log, plus grande ordonnée à l'origine → carbure de silicium/bore).
- Pièges : $\tau=\frac{R(C_1+C_2)}2$ (Q2) ; $C_1$ au dénominateur $d-x$ (Q3) ; $\theta=\frac\pi2$ = blocage (Q6) ; $p=2$ pour le déterminant (Q10c) ; $N(Q)=0\Leftrightarrow Q=0$ (Q10d).

---

## Développements supplémentaires

### Partie I — capteur MEMS

- Q1 : l'équation (1) est celle d'un oscillateur harmonique amorti forcé : pulsation propre $\omega_0=\sqrt{2k/m_4}$, facteur de qualité $Q=\frac{m_4\omega_0}{2\mu}$. L'approximation (2) revient à négliger l'inertie de la masse suspendue ($\ddot x\approx0$) : valable quand la fréquence de $a(t)$ est très inférieure à $f_0=\omega_0/2\pi$. Le capteur se comporte alors comme un « ressort » : le déplacement $x$ est directement proportionnel à l'accélération.
- Q2–Q3 : le pont capacitif différentiel convertit le déplacement $x$ en capacité différentielle. Avec $C_1=\frac{\varepsilon S}{d-x}$ et $C_2=\frac{\varepsilon S}{d+x}$, le rapport $\frac{C_1-C_2}{C_1+C_2}=\frac{x}{d}$ est linéaire en $x$ (pour $x\ll d$). Le conditionnement par les résistances R et l'excitation différentielle $v_1,v_2$ en opposition de phase donnent une tension de sortie $v_3$ dont la composante utile en $\sin\omega t$ vaut $\frac{x}{d}V_1$ : la mesure de $v_3$ (démodulée) donne $x$, donc $a$ par (2). C'est le principe des accéléromètres MEMS capacitifs.

### Partie II — Cardan et quaternions

- Q5 : la décomposition $R=R_3(\varphi)R_2(\theta)R_1(\psi)$ est unique sauf aux pôles $\theta=\pm\frac\pi2$ (blocage de Cardan, Q6) où seuls $\varphi\pm\psi$ sont déterminés. Ici $\theta=\frac\pi4$, pas de singularité.
- Q6c : au blocage, une infinité de couples $(\varphi,\psi)$ donnent la même rotation : le pilotage par trois rotations successives devient singulier (un degré de liberté disparaît), d'où des comportements erratiques possibles près de $\theta=\pm\frac\pi2$. Les quaternions évitent cette singularité.
- Q9–Q12 : les quaternions de Hamilton : $E_1^2=E_2^2=E_3^2=-I_4$, $E_1E_2=E_3=-E_2E_1$ (anti-commutation), etc. La norme $N(Q)=QQ^T$ est multiplicative, et $|\det Q|=N(Q)^2$. Un quaternion unitaire $Q=\cos\frac{\alpha}2 I_4+\sin\frac{\alpha}2\,\vec u$ représente la rotation d'angle $\alpha$ autour de l'axe $\vec u$ via $u_Q(M)=QMQ^T$ ; dans l'exemple, $\cos\frac\alpha2=\frac12$ → $\alpha=\frac{2\pi}3$, axe $\vec u\propto E_1+E_2-E_3$, ce qui correspond à la matrice B de Q6 (rotation de $2\pi/3$ autour de $(1,1,-1)/\sqrt3$).

### Partie III — choix du matériau

- Q13–Q14 : poutre encastrée, charge transversale en bout : le moment fléchissant varie linéairement de $-FL$ à 0 ; la flèche en bout vaut $FL^3/(3EI)$ et la raideur $K=3EI/L^3$ (formules classiques du cours de RDM).
- Q15–Q16 : pour un tube mince rectangulaire ($e\ll b,h$), $I\approx\frac{(3b+h)h^2e}{6}$ et la masse $m\approx2\rho e(b+h)L$. En imposant la raideur K, on élimine l'épaisseur $e$ : la masse résiduelle est proportionnelle à $\rho/E=1/I_p$. Minimiser la masse à raideur imposée revient donc à **maximiser $I_p=E/\rho$**.
- Q17 : en coordonnées log-log, $\log E=\log\rho+\log I_p$ : chaque matériau est un point, et les droites de pente 1 (parallèles) correspondent à $I_p$ constant, d'ordonnée à l'origine $\log I_p$. Le meilleur matériau est celui qui se trouve sur la droite de pente 1 la plus haute : sur la figure 11, les carbures (B$_4$C, SiC, WC) surplombent largement les polymères et les alliages légers. Avec les contraintes du cahier des charges (limite élastique > 140 MPa, tenue à l'eau et aux UV), on choisit le **carbure de silicium** (excellent compromis) ou, si l'usinage céramique est exclu, un **alliage de magnésium**.
