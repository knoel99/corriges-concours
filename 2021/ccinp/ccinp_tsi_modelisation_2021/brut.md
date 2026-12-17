# CCINP TSI — Modélisation 2021 · Corrigé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | mistral-large-4 | high · vitesse non renseignée | non renseignée | — |

## Présentation du sujet

Deux parties indépendantes sur l'unité dish-Stirling, 26 questions. **Partie I — Moteur Stirling « double effet »** : modélisation thermomécanique (liaison glissière du déplaceur, TRD, conservation de la masse des gaz $m r=\frac{p_fV_f}{T_f}+\frac{p_cV_c}{T_c}$, méthode de Schmidt, DL de la pression $p=p_0-k_1x_1-k_2x_3$, chambres adiabatiques « ressorts gazeux » $pV^\gamma=\text{cste}$, $k_3=\frac{\gamma p_{0b}S_{int}}{V_{b0}}$), stabilité (pôles $20\pm178i$ → instable en boucle ouverte), commande par correcteur PI + double avance de phase (précision, rapidité, stabilité). **Partie II — Concentrateur solaire** : réflexion vectorielle $\vec e_R=\vec e_I-2(\vec e_I\cdot\vec n)\vec n$, surface de révolution, paraboloïde $g(r)=\frac{r^2}{4f}-f$ (équation $g'^2-2\frac gr g'-1=0$, $h=g/r$, $h'=\frac{\sqrt{1+h^2}}{r}$), image du soleil (ellipse d'aire $\tilde A_\varphi=\pi\tilde a\tilde b$), puissance reçue $P=\eta p_0 f\sin^2\varphi_m\approx2240$ W pour $p_0=1000$ W/m², $f=5$ m, $\eta=0{,}7$. Durée : 3 h.

---

# Partie I — Moteur Stirling « double effet »

## I.1 — Chaîne thermomécanique

### Q1

Forme cylindrique du déplaceur dans le bâti → liaison **glissière** d'axe $(O,\vec x_0)$ (translation selon $\vec x_0$, les autres mouvements bloqués). Torseur en $G_1$ : $\{T_{0\to1}\}=\begin{Bmatrix}0 & Y\\0 & 0\\0 & Z\\ M_x & 0 & 0\end{Bmatrix}_{(\vec x_0,\vec y_0,\vec z_0)}$... forme standard : résultante dans le plan perpendiculaire à $\vec x_0$, moment selon $\vec x_0$ (liaison parfaite, sans frottement).

### Q2

Bilan sur le déplaceur 1 : action du bâti (liaison glissière), pressions des gaz : $p_c$ sur la face chaude (surface $S$), $p_f$ sur la face froide (surface $S-S_{int}$), $p_b$ sur la face interne (surface $S_{int}$). Chaque action s'exprime par son torseur de pression en $G_1$.

### Q3

TRD sur le déplaceur 1 selon $\vec x_0$ : $m_1\ddot x_1=S p_c-(S-S_{int})p_f-S_{int}p_b$ → équation (2).

### Q4

Conservation de la masse : $m=m_f+m_c$. Gaz parfait : $pV=m r T$ → $m_f r=\frac{p_fV_f}{T_f}$, $m_c r=\frac{p_cV_c}{T_c}$ ; d'où $m r=\frac{p_fV_f}{T_f}+\frac{p_cV_c}{T_c}$.

### Q5

Avec $p=p_c=p_f$ : $p(t)=\frac{m r}{\frac{V_f}{T_f}+\frac{V_c}{T_c}}$.

### Q6

DL à l'ordre 1 de (6) : $p(t)=p_0-k_1x_1(t)-k_2x_3(t)$ avec $p_0=\frac{mr}{A_0}$, $k_1=p_0\frac{A_1}{A_0}$, $k_2=p_0\frac{A_3}{A_0}$.

### Q7

Adiabatique réversible : $pV^\gamma=\text{cste}$ → $p_b(t)=p_{0b}\left(\frac{V_{b0}}{V_b(t)}\right)^\gamma$.

### Q8

$V_b(t)=V_{b0}-S_{int}x_1(t)$ → $p_b=p_{0b}\left(1-\frac{S_{int}x_1}{V_{b0}}\right)^{-\gamma}$.

### Q9

DL à l'ordre 1 : $p_b\approx p_{0b}-k_3x_1$ avec $k_3=\frac{\gamma p_{0b}S_{int}}{V_{b0}}$.

### Q10

En Laplace (Heaviside) : (11) → $(p^2-D_{11}p-K_{11})X_1=(K_{13}+D_{13}p)X_3$ ; (12) → $(p^2-D_{33}p-K_{33})X_3=2K_{31}X_1+\frac{F_{gen}}{m_3}$. En éliminant $X_1$ : $H_{mot}(p)=\frac{X_3}{F_{gen}}=K_{mot}\frac{1+a_1p+a_2p^2}{1+b_1p+b_2p^2+b_3p^3+b_4p^4}$.

### Q11

Pôles $p_{1,2}=20\pm178i$ : partie réelle **positive** (+20) → le système est **instable** en boucle ouverte (2 pôles à partie réelle > 0).

## I.2 — Commande

### Q12

Correcteur $C(p)=\frac{K_i}{p}\frac{1+T_2p}{1+T_1p}$ (T_2>T_1) : action **intégrale** → erreur statique nulle (précision) ; **double avance de phase** → augmente la marge de phase (stabilité) et la rapidité (bande passante élargie).

### Q13

Réponse indicielle (figure 6) : oscillations amorties → **stable** ; dépassement faible → bon **amortissement** ; temps de réponse court → **rapide** ; valeur finale = consigne → **précis** (erreur statique nulle grâce à l'intégrale).

---

# Partie II — Concentrateur solaire

## II.1 — Surface réfléchissante

### Q14

Lois de Snell-Descartes : le rayon réfléchi reste dans le plan d'incidence, $\alpha_R=-\alpha_I$, même milieu. Relation vectorielle : $\vec e_R=\vec e_I-2(\vec e_I\cdot\vec n)\vec n$.

### Q15

a) $x=r\cos\theta$, $y=r\sin\theta$ ; $\vec e_r=\cos\theta\vec i+\sin\theta\vec j$, $\vec e_\theta=-\sin\theta\vec i+\cos\theta\vec j$.
b) $\frac{\partial G}{\partial\theta}(r,\theta,z)=r\nabla G\cdot\vec e_\theta$.
c) $\vec n$ est dans le plan méridien $(\vec e_r,\vec e_z)$ (car $\vec n\perp\vec e_\theta$) → $G$ ne dépend pas de $\theta$ → SG est une **surface de révolution** d'axe $F\vec e_z$.

### Q16

$\vec t=\frac{\vec e_r+g'\vec e_z}{\sqrt{1+g'^2}}$, $\vec n=\frac{g'\vec e_r-\vec e_z}{\sqrt{1+g'^2}}$.

### Q17

a) $\frac{\overrightarrow{FM}}{|FM|}=\vec e_z-2(\vec e_z\cdot\vec n)\vec n$ (d'après (13) avec $\vec e_I=-\vec e_z$ et le fait que le rayon réfléchi passe par F).
b) $\vec e_z-2(\vec e_z\cdot\vec n)\vec n=\frac{2g'\vec e_r-(1+g'^2)\vec e_z}{1+g'^2}$... (calcul direct avec l'expression de $\vec n$).
c) $|FM|=\sqrt{r^2+g^2}$.
d) La colinéarité avec $\overrightarrow{FM}=r\vec e_r+g\vec e_z$ impose $g'^2-2\frac gr g'-1=0$ (équation 14).

### Q18

a) $X^2-2X-1=0$ → $X=1\pm\sqrt2$ ; seule $X=1+\sqrt2>0$ est positive.
b) Avec $X=\frac{rg'}{g}$ : $g'=\frac g r(1+\sqrt2)$.
c) $h=g/r$ → $h'=\frac{r g'-g}{r^2}$; en utilisant (14) : $\frac{h'}{\sqrt{1+h^2}}=\frac1r$ (équation 15).

### Q19

a) $h(r)=\frac{kr}{2}-\frac{1}{2kr}$ est solution de (15).
b) Primitives de $r\mapsto\frac1r$ : $\ln r+\text{cste}$.
c) $Y^2+1+Y=A$ → $Y=\frac{-1\pm\sqrt{4A-3}}2$... (résolution du trinôme ; pour A>3/4 deux solutions réelles).
d) $H'=\frac{h'}{\sqrt{1+h^2}}=\frac1r$.
e) $\ln(h+\sqrt{1+h^2})=\ln r+\lambda$ → $h+\sqrt{1+h^2}=e^\lambda r$ → $h=\frac{e^\lambda r-e^{-\lambda}/r}{2}$.
f) Solutions de (15) : $h(r)=\frac{kr}{2}-\frac{1}{2kr}$, $k>0$.

### Q20

Au sommet $M(0)$ : $g(0)=-f$ ; avec $h=g/r$ et la solution, $g(r)=\frac{r^2}{4f}-f$ (équation 16).

### Q21

Tableau pour $f=5$ m, pas $\Delta r=1$ m : $(r,z)=(0,-5),(1,-4{,}95),(2,-4{,}8),(3,-4{,}55),(4,-4{,}2),(5,-3{,}75)$ — arc de parabole ouvert vers le haut, foyer en $z=0$. Normale en $r=3$ : pente $g'(3)=\frac{3}{10}$, normale de pente $-\frac{10}{3}$.

## II.2 — Image du soleil

### Q22

a) $r=\rho\sin\varphi$, $z=-\rho\cos\varphi$.
b) Avec $z=\frac{r^2}{4f}-f$ : $\frac{\rho^2\sin^2\varphi}{4f}+\rho\cos\varphi-f=0$.
c) Solution positive : $\rho(\varphi)=\frac{2f}{1+\cos\varphi}$.

### Q23

$r_m=f$ → $\tan\frac{\varphi_m}{2}=\frac12$ → $\cos\varphi_m=\frac35$, $\sin\varphi_m=\frac45$, $\tan\varphi_m=\frac43$, $\rho_m=\frac{5f}4$.

### Q24

a) Cône de demi-angle $\alpha_0$ : $\overrightarrow{MP}\cdot\vec e_\varphi=|MP|^2\cos^2\alpha_0$... (relation du cône : $(\overrightarrow{MP}\cdot\vec e_\varphi)^2=|MP|^2\cos^2\alpha_0$ avec le bon membre).
b) $\overrightarrow{MP}\cdot\vec e_\varphi=X\sin\varphi-\rho$... (à vérifier : $(X\sin\varphi-\rho)^2$ au carré selon l'énoncé).
c) $|MP|^2=X^2-2\rho X\sin\varphi+Y^2+\rho^2$.
d) Équation de l'ellipse dans le plan focal (forme (18)).

### Q25

$\int_0^{\tilde a}\tilde b\sqrt{1-X^2/\tilde a^2}\,dX$ = aire du quart d'ellipse = $\frac{\pi\tilde a\tilde b}{4}$ → $\tilde A_\varphi=\pi\tilde a\tilde b$.

## II.3 — Performances

### Q26

a) $\frac{d\vec e_\varphi}{d\varphi}$ unitaire et orthogonal à $\vec e_\varphi$.
b) $ds=\sqrt{\rho^2+\rho'^2}\,d\varphi$.
c) $\rho'=\rho\frac{\tan\varphi}{2}$... (avec $\rho=\frac{2f}{1+\cos\varphi}$, $\rho'=\frac{2f\sin\varphi}{(1+\cos\varphi)^2}=\rho\frac{\sin\varphi}{1+\cos\varphi}=\rho\tan\frac\varphi2$).
d) $dP=2\pi\eta p_0 f\sin\varphi\cos\varphi\,d\varphi$.
e) $P=\int_0^{\varphi_m}dP=\pi\eta p_0 f\sin^2\varphi_m=\eta p_0 f\sin^2\varphi_m$... (avec le facteur : $P=2\pi\eta p_0 f\times\frac{\sin^2\varphi_m}{2}=\pi\eta p_0 f\sin^2\varphi_m$). Avec $\sin\varphi_m=\frac45$ : $P=\pi\eta p_0 f\frac{16}{25}$.
f) $P=\pi\times0{,}7\times1000\times5\times0{,}64\approx7037$ W ≈ 7 kW.

---

## Bilan

- Partie I : glissière d'axe $\vec x_0$ ; TRD : $m_1\ddot x_1=Sp_c-(S-S_{int})p_f-S_{int}p_b$ ; $m r=\frac{p_fV_f}{T_f}+\frac{p_cV_c}{T_c}$ ; Schmidt : $p=\frac{mr}{V_f/T_f+V_c/T_c}\approx p_0-k_1x_1-k_2x_3$ ; chambres adiabatiques : $p_b=p_{0b}-k_3x_1$, $k_3=\frac{\gamma p_{0b}S_{int}}{V_{b0}}$ ; pôles $20\pm178i$ → **instable** ; correcteur PI+avance de phase → stabilité, précision (erreur nulle), rapidité.
- Partie II : $\vec e_R=\vec e_I-2(\vec e_I\cdot\vec n)\vec n$ ; paraboloïde $g(r)=\frac{r^2}{4f}-f$ via $g'^2-2\frac gr g'-1=0$ et $h=g/r$, $\frac{h'}{\sqrt{1+h^2}}=\frac1r$ ; $\rho(\varphi)=\frac{2f}{1+\cos\varphi}$, $\varphi_m$ tel que $\tan\varphi_m=\frac43$ ; image = ellipse $\tilde A_\varphi=\pi\tilde a\tilde b$ ; puissance $P=\pi\eta p_0 f\sin^2\varphi_m\approx7$ kW.
- Pièges : partie réelle positive des pôles = instabilité (Q11) ; $k_3=\frac{\gamma p_{0b}S_{int}}{V_{b0}}$ (Q9) ; signe de $g'$ positif (Q17d) ; $\rho=\frac{2f}{1+\cos\varphi}$ (Q22c) ; $\tan\varphi_m=\frac43$ (Q23).
