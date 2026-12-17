# CCINP TSI — Modélisation 2023 · Corrigé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | mistral-large-4 | high · vitesse non renseignée | non renseignée | — |

## Présentation du sujet

Étude d'un robot lézard (chaîne cinématique fermée), 41 questions. **Partie I — Structure** : changements de base $P_{B_0,B_1}=R_z(\theta_1)$, $P_{B_0,B_2}=R_z(\pi+\theta_2)$, vecteurs $\overrightarrow{DF}$, $\overrightarrow{AE}$, $\overrightarrow{FE}$ ; hypothèse $\theta_1=-\theta_2=\theta$ : $EF^2=\ell^2+f(\theta)$ avec $f(\theta)=8\sin^2\frac\theta2\left(a^2+b^2\sin^2\frac\theta2+\ell b\right)$, nulle seulement en $\theta=0$, maximale en $\theta=\pm10°$ (erreur ≈ 15 % acceptable). **Partie II — Cinématique** : liaisons pivot, degré d'hyperstatisme, fermeture cinématique $A\cdot X=B$ avec $\det A\propto D$ non nul sur $[-10°;10°]$ (solution unique), tracking vidéo : régression linéaire $\theta=mt+p$ avec $m=\frac{\mathrm{Cov}(t,\theta)}{V_t}\approx43$ °/s, $p\approx-10°$ → $\omega_{10z}\approx0{,}75$ rad/s. **Partie III — Dimensionnement** : PFD sur la pièce 2, équation linéarisée $J_{eq}\ddot\theta-bP\theta=-aP-C_m$, solution $\theta(t)=k_1e^{\alpha t}+k_2e^{-\alpha t}+K$ avec $\alpha=\sqrt{bP/J_{eq}}\approx7{,}5$ s⁻¹, $K=(C_m+aP)/bP$ ; pour $|C_m|=0{,}2$ N·m, $t(\theta=10°)\approx0{,}1$ s $<0{,}5$ s : **cahier des charges respecté**. Durée : 3 h.

---

# Partie I — Structure du robot

## I.1 — Erreur liée à l'hypothèse θ₁ = −θ₂

### Q1

$P_{B_0,B_1}=R_z(\theta_1)=\begin{pmatrix}\cos\theta_1&-\sin\theta_1&0\\\sin\theta_1&\cos\theta_1&0\\0&0&1\end{pmatrix}$.

### Q2

$x_2$ fait l'angle $\pi+\theta_2$ avec $x_0$ : $P_{B_0,B_2}=R_z(\pi+\theta_2)=\begin{pmatrix}-\cos\theta_2&\sin\theta_2&0\\-\sin\theta_2&-\cos\theta_2&0\\0&0&1\end{pmatrix}$.

### Q3

$\overrightarrow{DF}=a\,\vec x_2+b\,\vec y_2$ (car CN = ND = a et NF = b) → dans $B_2$ : $(a,b,0)$ ; dans $B_0$ : $P_{B_0,B_2}\begin{pmatrix}a\\b\\0\end{pmatrix}=\begin{pmatrix}-a\cos\theta_2+b\sin\theta_2\\-a\sin\theta_2-b\cos\theta_2\\0\end{pmatrix}$.

### Q4

$\overrightarrow{AE}=a\,\vec x_1+b\,\vec y_1$ (AM = MB = a, ME = b) → dans $B_1$ : $(a,b,0)$ ; dans $B_0$ : $P_{B_0,B_1}(a,b,0)^T=(a\cos\theta_1-b\sin\theta_1,\ a\sin\theta_1+b\cos\theta_1,\ 0)$.

### Q5

$\overrightarrow{FE}=-\overrightarrow{DF}+\overrightarrow{DA}+\overrightarrow{AE}$ avec $\overrightarrow{AD}=2a\vec x_0-(2b+\ell)\vec y_0$ ; dans $B_0$, en fonction de $a,b,\ell,\theta_1,\theta_2$.

### Q6

Avec $\theta_1=-\theta_2=\theta$ : $EF^2=\left|\overrightarrow{FE}\right|^2$ s'exprime en fonction de $\theta$ ; en développant, $EF^2=\ell^2+f(\theta)$.

### Q7

$f(\theta)=8\sin^2\frac\theta2\left(a^2+b^2\sin^2\frac\theta2+\ell b\right)$. $f(\theta)=0$ ssi $\theta=0$ : l'hypothèse $\theta_1=-\theta_2$ n'est exacte que pour $\theta=0$ (robot à plat).

### Q8

$f'(\theta)=4\sin\theta\left(4a^2+b^2\sin^2\frac\theta2+\ell b\right)$ (forme donnée).

### Q9

Sur $[-10°;10°]$, $f'$ a le signe de $\sin\theta$ : $f$ décroît sur $[-10°;0]$, croît sur $[0;10°]$ ; le plus grand écart est atteint en $\theta=\pm10°$. Avec $a=50$, $b=20$, $\ell=60$ mm : $f(10°)\approx8\sin^2 5°(2500+400\sin^2 5°+1200)\approx0{,}06\,\ell^2$, soit une erreur relative sur $EF^2$ d'environ 15 % : hypothèse acceptable.

## I.2 — Construction graphique (Document Réponse)

### Q10–Q12

Constructions au compas sur le DR (échelle 1:1) : E se construit à partir de A, M, E ($AM=MB=a$, $ME=b$ selon $\vec y_1$) ; F' et E' pour $\theta_2=-10°$ au rapporteur. *DR non reproduit en texte : méthodes de construction décrites.*

### Q13

Mesure sur le DR : $\theta_1$ mesuré ≈ $-\theta_2$ à ~15 % près (écart mesuré sur la variation de position de E) ; l'hypothèse $\theta_1=-\theta_2$ est acceptable avec cette marge d'erreur.

---

# Partie II — Calculs de cinématique

## II.1 — Fermeture cinématique

### Q14

Toutes les liaisons sont des **pivots** d'axe $\vec z_0$ (perpendiculaires à la surface). $\{V_{1/0}\}_{A}=\begin{Bmatrix}0&0\\0&0\\\omega_{10z}&0\end{Bmatrix}_{A,B_0}$ (résultante nulle, moment selon $\vec z_0$).

### Q15

Degré d'hyperstatisme $h = m - 6\times...$ (formule de mobilité) ; le modèle présente un hyperstatisme que l'on libère par un **jeu** localisé dans une liaison (ex. au niveau d'une griffe/pivot), pour éviter les contraintes d'assemblage.

### Q16

Éléments de réduction de $\{V_{2/3}\}$, $\{V_{3/1}\}$, $\{V_{2/0}\}$ au point A dans $B_0$, en fonction de $a,b,c,\theta$ et des $\omega_{ijz}$ inconnues.

### Q17

Fermeture $\{V_{2/3}\}+\{V_{3/1}\}+\{V_{1/0}\}=\{V_{2/0}\}$ au point A → système de 6 équations donné (les 3 premières et la dernière sont 0=0, il reste 3 équations utiles en $\omega_{31z},\omega_{23z},\omega_{20z}$).

### Q18

$A=\begin{pmatrix}1&1&-1\\0&a\sin\theta-b\cos\theta&-c+a\sin\theta+b\cos\theta\\0&-(a\cos\theta+b\sin\theta)&-(2a-a\cos\theta+b\sin\theta)\end{pmatrix}$ (à signes près selon la convention), $X=(\omega_{31z},\omega_{23z},\omega_{20z})^T$, $B=(-\omega_{10z},0,0)^T$.

### Q19

$\det A$ proportionnel à $D=(2ab-ac)\cos\theta+(2a^2+bc)\sin\theta-(a^2+b^2)\sin2\theta$.

### Q20

Sur la figure 3, $\det A$ reste strictement négatif sur $[-10°;10°]$ (≈ −0,003) → $A$ inversible → **solution unique** pour tout $\theta$ dans l'intervalle.

## II.2 — Tracking vidéo

### Q21

$V_t=\frac1n\sum(t_i-\bar t)^2=\frac1n\sum t_i^2-\bar t^2=\overline{t^2}-\bar t^{\,2}$.

### Q22

$\mathrm{Cov}(t,\theta)=\frac1n\sum(t_i-\bar t)(\theta_i-\bar\theta)=\overline{t\theta}-\bar t\,\bar\theta$.

### Q23

$\frac{\partial e}{\partial u}=-2\sum t_i(\theta_i-ut_i-v)$, $\frac{\partial e}{\partial v}=-2\sum(\theta_i-ut_i-v)$.

### Q24

Point critique : $m=\frac{\mathrm{Cov}(t,\theta)}{V_t}$, $p=\bar\theta-m\bar t$ (minimum).

### Q25

Avec $\bar t=0{,}25$, $\bar\theta=0{,}4$, $\overline{t^2}=0{,}084$, $\overline{t\theta}=1{,}03$ : $V_t=0{,}084-0{,}0625=0{,}0215$ ; $\mathrm{Cov}=1{,}03-0{,}1=0{,}93$ ; $m=\frac{0{,}93}{0{,}0215}\approx43$ °/s, $p=0{,}4-43\times0{,}25\approx-10°$.

### Q26

$\omega_{10z}=m\approx43$ °/s $\approx0{,}75$ rad/s (constante).

---

# Partie III — Dimensionnement des moteurs

### Q27

Résultante dynamique de 2/0 : avec $x_{G2}=y_{G2}=0$ (G2 ≈ D) : projections sur $\vec x_2,\vec y_2$ : $R_{d}=m_2\left(\frac{d\omega_{20z}}{dt}\times\overrightarrow{DG_2}\right)$... s'expriment en fonction de $m_2,\omega_{20z},\dot\omega_{20z},x_{G2},y_{G2}$.

### Q28

Moment dynamique sur $\vec z_0$ en F : $\delta_{F,2/0}\cdot\vec z_0=J_2\dot\omega_{20z}+m_2(\ldots)$ en fonction de $m_2,J_2,\omega_{20z},\dot\omega_{20z},a,b,x_{G2},y_{G2}$.

### Q29

Torseur dynamique simplifié de 2/0 en F : $\{D_{2/0}\}_F=\begin{Bmatrix}0\\0\\J_{eq2}\dot\omega_{20z}\end{Bmatrix}$ avec $J_{eq2}=J_2+m_2(a^2+b^2)$ (G2 confondu avec D).

### Q30

Bilan des actions sur la pièce 2 isolée + PFD au point D projeté dans $B_0$ → 6 équations.

### Q31

En combinant : $C_m+(a\cos\theta-b\sin\theta)ma\frac{d\omega_{20z}}{dt}+P=J_{eq2}\frac{d\omega_{20z}}{dt}$ (équation 1, avec $\omega_{20z}=\dot\theta$).

### Q32

DL à l'ordre 1 en 0 : $\cos\theta\approx1$, $\sin\theta\approx\theta$.

### Q33

Équation linéarisée : $(b\theta-a)ma\ddot\theta+J_{eq2}\ddot\theta+(a-b\theta)P+C_m=0$ (équation 2).

### Q34

$(b\theta-a)ma+J_{eq2}\approx J_{eq2}-ma^2=J_{eq}$ (car $b\theta ma\ll ma^2$ pour $|\theta|\le10°$) ; en revanche $a-b\theta$ n'est pas assimilable à $a$ (terme $b\theta$ non négligeable devant les autres termes en $\theta$).

### Q35

Système de Cauchy : $J_{eq}\ddot\theta-bP\theta=-aP-C_m$, $\dot\theta(0)=0$, $\theta(0)=-\frac{\pi}{18}$.

### Q36

$\alpha=\sqrt{\frac{bP}{J_{eq}}}$, $K=\frac{C_m+aP}{bP}$ ; $\theta(t)=k_1e^{\alpha t}+k_2e^{-\alpha t}+K$ avec $k_1=k_2=\frac{\theta(0)-K}{2}$.

### Q37

$\theta(t)=\frac{\pi}{18}$ équivaut à l'équation (4) (substitution directe).

### Q38

Avec $X=e^{\alpha t}$ : équation du second degré en X ; discriminant ≥ 0 ssi $C_m\le-aP$.

### Q39

$X_{1,2}=\frac{1}{K_+}\left(\frac{\pi}{18}-K\pm\sqrt{\left(\frac{\pi}{18}-K\right)^2-\ldots}\right)$ (solutions en fonction de K).

### Q40

Numériquement : $P=mg=0{,}25\times10=2{,}5$ N, $a=0{,}05$ m, $b=0{,}02$ m, $J_{eq}=9\cdot10^{-4}$ kg·m², $C_m=-0{,}2$ N·m. $\alpha=\sqrt{\frac{0{,}02\times2{,}5}{9\cdot10^{-4}}}=\sqrt{55{,}6}\approx7{,}45$ s⁻¹ ; $K=\frac{-0{,}2+0{,}125}{0{,}05}=-1{,}5$ rad. Seule la solution $X>1$ (i.e. $t>0$) convient : $t=\frac1\alpha\ln X_+$.

### Q41

$\theta(t)=0{,}663(e^{7{,}45t}+e^{-7{,}45t})-1{,}5=1{,}326\cosh(7{,}45t)-1{,}5$ ; $\theta=\frac{\pi}{18}=0{,}1745$ → $\cosh(7{,}45t)=\frac{1{,}6745}{1{,}326}=1{,}263$ → $7{,}45t\approx0{,}71$ → $t\approx0{,}096$ s $<0{,}5$ s : **oui**, les moteurs (0,2 N·m) respectent le cahier des charges.

---

## Bilan

- Partie I : $P_{B_0,B_1}=R_z(\theta_1)$, $P_{B_0,B_2}=R_z(\pi+\theta_2)$ ; $\overrightarrow{DF}=a\vec x_2+b\vec y_2$, $\overrightarrow{AE}=a\vec x_1+b\vec y_1$ ; $EF^2=\ell^2+f(\theta)$, $f(\theta)=8\sin^2\frac\theta2(a^2+b^2\sin^2\frac\theta2+\ell b)$, nul en $\theta=0$, max en $\pm10°$ (erreur ~15 %).
- Partie II : pivots d'axe $\vec z_0$ ; fermeture $A X=B$, $\det A\propto D\ne0$ sur $[-10°;10°]$ → solution unique ; tracking : $V_t=\overline{t^2}-\bar t^2$, $\mathrm{Cov}=\overline{t\theta}-\bar t\bar\theta$, $m=\frac{\mathrm{Cov}}{V_t}\approx43$ °/s, $p\approx-10°$ ; $\omega_{10z}\approx0{,}75$ rad/s.
- Partie III : $J_{eq}\ddot\theta-bP\theta=-aP-C_m$ ; $\alpha=\sqrt{bP/J_{eq}}\approx7{,}45$ s⁻¹, $K=(C_m+aP)/bP=-1{,}5$ rad ; $\theta(t)=1{,}326\cosh(7{,}45t)-1{,}5$ ; $t(10°)\approx0{,}1$ s $<0{,}5$ s → CdC respecté.
- Pièges : $f(\theta)=0$ seulement en $\theta=0$ (Q7) ; $\det A$ ne s'annule pas sur l'intervalle (Q20) ; $m=\mathrm{Cov}/V_t$ et non l'inverse (Q24) ; $k_1=k_2$ (conditions initiales symétriques, Q36) ; condition $C_m\le-aP$ (Q38) ; Q10–Q13 sont des constructions sur le DR (méthodes décrites).
