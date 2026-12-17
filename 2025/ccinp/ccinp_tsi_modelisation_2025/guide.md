# CCINP TSI — Modélisation 2025 · Corrigé guidé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | mistral-large-4 | high · vitesse non renseignée | non renseignée | — |

## Présentation du sujet

**Format.** Épreuve de 4 heures. Trois parties indépendantes : planéité/cylindricité d'une surface palpée par moindres carrés et ACP (I, Q1–Q6), chaîne de puissance et asservissement en vitesse de l'axe X (II, Q7–Q12), étude probabiliste du déchet (III, Q13–Q14).

**Notions mobilisées.** Projection orthogonale dans R^n, équations normales ; théorème spectral, ACP, matrice de passage ; torseur cinétique/énergétique, liaison hélicoïdale, inertie équivalente, TEC ; moteur à courant continu en Laplace, pôle dominant, correcteur proportionnel, critères de stabilité/rapidité/précision ; loi géométrique, loi binomiale conditionnelle, probabilités totales.

**Cahier des charges (partie II).** Pour un échelon de 100 rad/s : erreur statique $\le$ 10 rad/s, temps de réponse à 5 % < 0,5 s, aucun dépassement.

---

### Q1

> [!INDICATION]
> $\delta$ est une norme au carré dans R^n ; reconnaître Z_F = aX+bY+cE $\in$ F.

> [!INDICATION]
> Théorème de projection sur un sev de dimension finie.

> [!INDICATION]
> Z − Z_0 est orthogonal à F.


#### Solution

a) $\delta = \sum_i e_i^2 = \|Z - (aX + bY + cE)\|^2 = \|Z - Z_F\|^2$ avec $Z_F = aX+bY+cE \in F = \mathrm{Vect}(X,Y,E)$.

b) $F$ est un sous-espace vectoriel de $\mathbb{R}^n$ (dimension finie) : par le **théorème de projection orthogonale**, le minimum de $\|Z - Z_F\|$ existe et est atteint en l'unique $Z_0 = p_F(Z)$, projeté orthogonal de $Z$ sur $F$.

c) $Z - Z_0 \perp F$, donc $(Z - Z_0 \,|\, X) = 0$, d'où $(Z_0|X) = (Z|X)$.

### Q2

> [!INDICATION]
> (E|E) = effectif = 100.

> [!INDICATION]
> Écrire les trois équations normales (Z_0|X)=(Z|X), etc., et diviser par 100.

> [!INDICATION]
> Résoudre le système 3×3 ; en déduire l'équation du plan.


#### Solution

a) $(E|E) = \sum_{i=1}^{100} 1 = \boxed{100}$.

b) Les équations normales $(Z_0|X)=(Z|X)$, $(Z_0|Y)=(Z|Y)$, $(Z_0|E)=(Z|E)$ avec $Z_0=aX+bY+cE$ donnent :

$$\begin{cases} 700a + 800b - 100c = -100 \\ 800a + 500b + 200c = 300 \\ -100a + 200b + 100c = -300 \end{cases} \iff \begin{cases} 7a + 8b - c = -1 \\ 8a + 5b + 2c = 3 \\ -a + 2b + c = -3 \end{cases}$$\

c) Résolution : $a = 1$, $b = -1$, $c = 0$. Le plan des moindres carrés est
$$z = \boxed{x - y}$$

Soit $\Pi : x - y - z = 0$.

### Q3

> [!INDICATION]
> Vecteur normal à $\Pi$ : coefficients de l'équation, normalisé.

> [!INDICATION]
> Distance d'un vecteur à un plan vectoriel = |produit scalaire avec le normal normé|.

> [!INDICATION]
> Défaut de planéité = étendue (max − min) des distances signées des points au plan.


#### Solution

a) $\vec n = \dfrac{1}{\sqrt{3}}\begin{pmatrix}1\\-1\\-1\end{pmatrix}$ (normé, orthogonal à $\Pi$).

b) $d(\vec u, \Pi) = |(\vec u \,|\, \vec n)|$.

c) Le défaut de planéité se modélise par l'**étendue des distances signées** des points $M_i$ au plan $\Pi$ : on calcule $d_i = (\overrightarrow{OM_i} \,|\, \vec n)$ pour chaque point, et le défaut vaut $\boxed{\max_i d_i - \min_i d_i}$.

## I.2 — Surface cylindrique

### Q4

> [!INDICATION]
> A symétrique réelle → diagonalisable (théorème spectral).

> [!INDICATION]
> Écrire A = 30 I − 10 U avec U la matrice de 1 ; spectre de U.

> [!INDICATION]
> e3 = (1,1,1)/$\sqrt{3}$ ; compléter par une base orthonormée directe du plan x+y+z=0.


#### Solution

a) $A$ est symétrique réelle : le **théorème spectral** assure qu'elle est diagonalisable (et diagonalisable dans une base orthonormée).

b) On écrit $A = 30 I_3 - 10 U$, où $U$ est la matrice de tous les 1.

Les valeurs propres de $U$ sont $3$ (vecteur $(1,1,1)$) et $0$ (double).

Donc celles de $A$ sont :
$$\begin{aligned}
\lambda &= \boxed{0} \text{ (simple)}, \quad \mu \\
\boxed{0} \text{ (simple)}, \quad \mu &= \boxed{30} \text{ (double)}
\end{aligned}$$

c) Base orthonormée directe de vecteurs propres :
$$\vec e_1 = \frac{1}{\sqrt2}\begin{pmatrix}1\\-1\\0\end{pmatrix},\quad \vec e_2 = \frac{1}{\sqrt6}\begin{pmatrix}1\\1\\-2\end{pmatrix},\quad \vec e_3 = \frac{1}{\sqrt3}\begin{pmatrix}1\\1\\1\end{pmatrix},$$
avec $\vec e_3$ associé à $\lambda = 0$ et $(\vec e_1, \vec e_2, \vec e_3)$ directe.

### Q5

> [!INDICATION]
> P = matrice des coordonnées des e_i dans la base canonique ; X' = P^T X.

> [!INDICATION]
> Changement d'origine : X'' = P^T(X − $\omega$).

> [!INDICATION]
> Distance à l'axe ($\Omega$, e3) = norme des deux premières coordonnées dans R2.


#### Solution

a) Matrice de passage (colonnes = coordonnées des $\vec e_i$ dans la base canonique) :
$$P = \begin{pmatrix} 1/\sqrt2 & 1/\sqrt6 & 1/\sqrt3 \\ -1/\sqrt2 & 1/\sqrt6 & 1/\sqrt3 \\ 0 & -2/\sqrt6 & 1/\sqrt3 \end{pmatrix}, \qquad X_i' = P^{\top} X_i.$$

b) $X_i'' = P^{\top}(X_i - \omega)$ où $\omega = (\bar x, \bar y, \bar z)^{\top}$.

c) L'axe du cylindre est $(\Omega, \vec e_3)$ : la distance de $M_i$ à l'axe ne dépend que des deux premières coordonnées dans $\mathcal R_2$ :
$$\boxed{d_i = \sqrt{(x_i'')^2 + (y_i'')^2}.}$$

### Q6

> [!INDICATION]
> Dériver f(R) = $\Sigma$(d_i − R)${2}$ ; signe de f'.

> [!INDICATION]
> Minimum en la moyenne des d_i.


#### Solution

a) $f(R) = \sum (d_i - R)^2$, donc $f'(R) = -2\sum(d_i - R) = 2\left(nR - \sum d_i\right)$. $f'$ s'annule en $R_0 = \frac1n\sum d_i$, négative avant, positive après : $f$ décroît sur $[0, R_0]$ puis croît.

b) Le minimum est atteint en
$$\boxed{R = \frac1n \sum_{i=1}^n d_i.}$$

# Partie II — Chaîne de puissance de l'axe X

### Q7

> [!INDICATION]
> Repérer chaque bloc sur le schéma : consigne → adaptateur H1, carte H2, moteur H3, retour H4.

> [!INDICATION]
> Convertir 1000 tr/min en rad/s avec $\pi$ $\approx$ 3.

> [!INDICATION]
> Adaptateur et génératrice ont la même constante de conversion.


#### Solution

a) $H_1$ = adaptateur (consigne), $H_2$ = carte de puissance, $H_3$ = moteur, $H_4$ = génératrice tachymétrique.

b) Gain = $3\ \text{V} / 1000\ \text{tr/min}$. Avec $1000\ \text{tr/min} = 1000\cdot\frac{2\pi}{60} \approx 100\ \text{rad/s}$ ($\pi$ $\approx$ 3) :
$$\boxed{H_4 = 0{,}03\ \text{V}/(\text{rad/s}).}$$

c) L'adaptateur et la génératrice tachymétrique réalisent la même conversion consigne$\leftrightarrow$tension : **$H_1(p) = H_4(p)$** (même constante de conversion).

### Q8

> [!INDICATION]
> Convertir g·cm${2}$ en kg·m${2}$ (10^-3 × 10^-4).

> [!INDICATION]
> Moment axial d'un cylindre : m d${2}$/8.

> [!INDICATION]
> Énergie cinétique de rotation $\frac{1}{2}$J$\omega{2}$.

> [!INDICATION]
> Énergie cinétique de translation $\frac{1}{2}$mv${2}$.

> [!INDICATION]
> Liaison hélicoïdale : v_2 = (p_12/2$\pi$)$\omega$_m ; ramener à l'arbre.


#### Solution

a) $J_m = 460\ \text{g·cm}^2 = 460\cdot10^{-3}\cdot10^{-4}\ \text{kg·m}^2 = \boxed{4{,}6\cdot10^{-5}\ \text{kg·m}^2}$.

b) Le cylindre d'arbre a pour moment d'inertie axial $\frac{m_c d_c^2}{8}$, donc
$$J_1 = J_m + \frac{m_c d_c^2}{8}.$$

c) $\mathcal E_c(\text{arbre 1}) = \frac12 J_1 \omega_m(t)^2$.

d) $\mathcal E_c(\text{chariot 2}) = \frac12 m_2 v_2(t)^2$.

e) Liaison hélicoïdale de pas $p_{12}$ : $v_2 = \frac{p_{12}}{2\pi}\omega_m$. En ramenant tout à l'arbre :
$$\boxed{J_{eq} = J_1 + m_2\left(\frac{p_{12}}{2\pi}\right)^2.}$$

### Q9

> [!INDICATION]
> Puissance d'un couple : c_m $\omega$_m.

> [!INDICATION]
> Pesanteur : puissance nulle (déplacements perpendiculaires / point d'application sur l'axe).

> [!INDICATION]
> Liaisons parfaites → puissances nulle.

> [!INDICATION]
> TEC sur S dans R galiléen.


#### Solution

a) $\mathcal P_{\text{mot}} = c_m(t)\,\omega_m(t)$.

b) $\mathcal P_{\text{pesanteur}} = 0$ : le poids du chariot est vertical et le chariot translate horizontalement ; le poids de l'arbre s'applique en $G$ sur l'axe de rotation.

c) $\mathcal P_{\text{bâti}} = 0$ : liaisons parfaites.

d) $\mathcal P_{\text{int}} = 0$ : liaisons parfaites (pas de frottement).

e) **Théorème de l'énergie cinétique** appliqué à $S = \{\text{arbre 1, chariot 2}\}$ dans $\mathcal R$ galiléen : $\frac{\mathrm d}{\mathrm dt}\left(\frac12 J_{eq}\omega_m^2\right) = c_m\omega_m$, d'où
$$\boxed{J_{eq}\frac{\mathrm d\omega_m}{\mathrm dt} = c_m(t).}$$

### Q10

> [!INDICATION]
> Passer les 4 équations en Laplace.

> [!INDICATION]
> Éliminer I_m, C_m, E pour obtenir H_mot = (1/k_e)/(1 + ...p + ...p${2}$).

> [!INDICATION]
> Pôle dominant = plus grande constante de temps ; négliger l'autre facteur.


#### Solution

a) En Laplace (CI nulles) : $U_m = (R_m + L_m p)I_m + E$ ; $J_{eq} p\,\Omega_m = C_m$ ; $E = k_e \Omega_m$ ; $C_m = k_c I_m$.

b) En éliminant $I_m$, $C_m$, $E$ :
$$\begin{aligned}
H_{mot}(p) &= \frac{\Omega_m(p)}{U_m(p)} \\
\frac{\Omega_m(p)}{U_m(p)} &= \frac{1/k_e}{1 + \frac{R_m J_{eq}}{k_e k_c}p + \frac{L_m J_{eq}}{k_e k_c}p^2} \\
\frac{1/k_e}{1 + \frac{R_m J_{eq}}{k_e k_c}p + \frac{L_m J_{eq}}{k_e k_c}p^2} &= \boxed{\frac{1/k_e}{(1+\tau_1 p)(1+\tau_2 p)}}.
\end{aligned}$$

c) Pôle dominant = celui de plus grande constante de temps : $p = -1/\tau_1 = -1/0{,}24 \approx -4{,}17$ (le pôle $-1/0{,}004 = -250$ est négligeable devant). Approximation du premier ordre :
$$\boxed{H_{mot}(p) \approx \frac{15}{1 + 0{,}24p}.}$$

### Q11

> [!INDICATION]
> Écrire H_BF = (chaîne directe)/(1 + chaîne ouverte).

> [!INDICATION]
> Pôle réel négatif → stable.

> [!INDICATION]
> t_r5% $\approx$ 3/|pôle| < 0,5 s.

> [!INDICATION]
> Écart statique = $\omega$_0/(1+gain boucle ouverte) $\le$ 10.

> [!INDICATION]
> Premier ordre → pas de dépassement.

> [!INDICATION]
> K_0 au-dessus du max des bornes.


#### Solution

a) Fonction de transfert en boucle fermée (retour unitaire après adaptateur/génératrice de même gain) :
$$H(p) = \frac{K_0 H_2 H_{mot} H_1}{1 + K_0 H_1 H_2 H_{mot} H_4}, soit, avec $H_{mot} \approx \frac{15}{1+0{,}24p}$ et $H_1 = H_4$, une forme canonique du premier ordre $H(p) = \frac{K}{1+\tau p}$.$$

b) Le pôle est $p = -1/\tau$ avec $\tau = 0{,}24\ \text{s} > 0$ : **la boucle est stable** (pôle réel négatif).

c) Pour un système du premier ordre de pôle $p$, $t_{r5\%} \approx \frac{3}{|p|}$.

La condition $t_{r5\%} < 0{,}5$ s'écrit $|p| > 6$, ce qui donne une borne inférieure sur $K_0$.

d) Écart statique pour un échelon $\omega_0 = 100$ : $\varepsilon_s = \frac{\omega_0}{1 + K_{BO}}$ où $K_{BO}$ est le gain de la boucle ouverte ; la condition $\varepsilon_s \le 10$ équivaut à $K_{BO} \ge 9$, ce qui borne inférieurement $K_0$.

e) Système du premier ordre : **aucun dépassement** quel que soit $K_0$ (la condition est toujours satisfaite).

f) $K_0$ doit être choisi supérieur au maximum des deux bornes inférieures (temps de réponse et écart statique) ; la plus petite valeur respectant tout le cahier des charges est retenue pour la simulation.

### Q12

> [!INDICATION]
> Saturateur à ±18 V en sortie de carte de puissance.

> [!INDICATION]
> Lire figure 9 : dépassement nul, t_r < 0,5 s, écart $\le$ 10 rad/s.


#### Solution

a) Ajouter un **saturateur** en sortie de la carte de puissance, limité à la tension nominale $\pm 18$ V.

b) Sur la figure 9 : la vitesse atteint la consigne sans dépassement, le temps de réponse à 5 % est inférieur à 0,5 s et l'écart statique est inférieur à 10 rad/s : **les trois critères sont vérifiés**.

# Partie III — Étude du déchet d'une production

### Q13

> [!INDICATION]
> Loi géométrique : P(X=k) = p q^{k-1}, E(X) = 1/p.

> [!INDICATION]
> 1/p $\approx$ 4 → p $\approx$ 0,25.

> [!INDICATION]
> Somme géométrique des P(X=k) pour k $\ge$ n.

> [!INDICATION]
> 0,75^{n-1} $\le$ 0,1 avec ln(0,1)/ln(0,75) $\approx$ 8.


#### Solution

a) $X \hookrightarrow \mathcal G(p)$ : $P(X = k) = p\,q^{k-1}$ pour $k \ge 1$, et $E(X) = \dfrac1p$.

b) $E(X) \approx 4$ donne $\boxed{p \approx 0{,}25}$.

c) $P(X \ge n) = \sum_{k\ge n} p q^{k-1} = p q^{n-1}\sum_{j\ge0} q^j = \frac{p q^{n-1}}{1-q} = \boxed{q^{n-1}}$.

90 % des pièces finies à partir du passage $n$ : $P(X \ge n) \le 0{,}10$, soit $0{,}75^{n-1} \le 0{,}1$. Avec $\frac{\ln 0{,}1}{\ln 0{,}75} \approx 8$ : $n - 1 \ge 8$, donc
$$\boxed{n = 9 \text{ passages}.}$$

### Q14

> [!INDICATION]
> Z | X=n ~ B(n, p_1) ; P(Y=0|X=n) = q_1^n.

> [!INDICATION]
> Probabilités totales, série géométrique en q q_1.

> [!INDICATION]
> P(Y=1) = 1 − P(Y=0), avec 1 − q q_1 = p + q p_1.

> [!INDICATION]
> p_1 = 0,001 → $\approx$ 0,4 %.


#### Solution

a) Sachant $X = n$, les $n$ apparitions de rayures sont indépendantes de probabilité $p_1$ : $Z \mid X=n \hookrightarrow \mathcal B(n, p_1)$. Donc $P_{X=n}(Y=0) = P(Z=0 \mid X=n) = \boxed{q_1^n}$.

b) Formule des probabilités totales avec le système complet $(X=n)_{n\ge1}$ :
$$\begin{aligned}
P(Y=0) &= \sum_{n\ge1} P(X=n)\,q_1^n \\
\sum_{n\ge1} P(X=n)\,q_1^n &= 
\end{aligned}$$
$$\sum_{n\ge1} p q^{n-1} q_1^n = p q_1 \sum_{n\ge1} (q q_1)^{n-1} = \boxed{\frac{p q_1}{1 - q q_1}.}$$

c) $P(Y=1) = 1 - P(Y=0) = \frac{1 - q q_1 - p q_1}{1 - q q_1}$. Comme $p+q=1$, $1 - q q_1 - p q_1 = 1 - q_1 = p_1$, et $1 - q q_1 = p + q - q q_1 = p + q p_1$. Donc
$$\boxed{P(Y=1) = \frac{p_1}{p + q p_1}.}$$

Avec $p_1 = 0{,}001$, $p = 0{,}25$, $q = 0{,}75$ :
$$P(Y=1) = \frac{0{,}001}{0{,}25 + 0{,}00075} \approx 0{,}00399,$$
soit environ $\boxed{0{,}4\ \%}$ de pièces rayées.

**FIN**


---

## Bilan

- **Moindres carrés** : minimiser ||Z − Z_F|| par projection orthogonale ; équations normales (Z_0|X)=(Z|X), etc.
- **ACP** : la matrice de covariance symétrique réelle se diagonalise dans une base orthonormée ; l'axe du cylindre est dirigé par le vecteur propre de la plus petite valeur propre.
- **Chaîne de puissance** : J_eq = J_1 + m_2(p_12/2$\pi$)${2}$, TEC → J_eq d$\omega$/dt = c_m ; moteur du 2nd ordre approché au 1er ordre par son pôle dominant.
- **Asservissement** : stabilité (pôle négatif), t_r5% $\approx$ 3/|p|, écart statique = échelon/(1+gain de boucle), premier ordre = pas de dépassement.
- **Probabilités** : loi géométrique (E = 1/p, P(X$\ge$n) = q^{n-1}) ; loi binomiale conditionnelle et somme géométrique pour P(Y=0).

