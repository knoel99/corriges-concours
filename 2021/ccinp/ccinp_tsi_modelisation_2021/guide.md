# CCINP TSI — Modélisation 2021 · Corrigé guidé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | mistral-large-4 | high · vitesse non renseignée | non renseignée | — |

## Présentation du sujet

Deux parties indépendantes sur l'unité dish-Stirling, 26 questions. **Partie I — Moteur Stirling « double effet »** : chaîne thermomécanique (liaison glissière, TRD sur déplaceur et piston), modèle thermodynamique de Schmidt (conservation de la masse, DL de la pression, chambres adiabatiques « ressorts gazeux »), stabilité en boucle ouverte, commande par correcteur PI + double avance de phase. **Partie II — Concentrateur solaire** : loi vectorielle de la réflexion, équation du paraboloïde de révolution ($g(r)=r^2/4f-f$), image du soleil dans le plan focal (ellipse), puissance reçue par l'absorbeur. Questions les plus accessibles : Q4–Q6, Q11–Q12, Q14–Q16, Q18–Q20, Q22–Q23, Q25–Q26. Durée : 3 h.

---

# Partie I — Moteur Stirling « double effet »

## I.1 — Chaîne thermomécanique

### Q1

> [!INDICATION]
> Forme cylindrique → un seul degré de liberté de translation.

#### Solution

Liaison **glissière** d'axe $(O,\vec x_0)$ ; torseur en $G_1$ avec résultante ⊥ $\vec x_0$ et moment selon $\vec x_0$ (liaison parfaite).

### Q2

> [!INDICATION]
> Bâti + pressions des trois chambres sur les faces du déplaceur.

#### Solution

Bilan : $\{T_{0\to1}\}$ (glissière), actions de pression de $p_c$ (face $S$), $p_f$ (face $S-S_{int}$), $p_b$ (face $S_{int}$), chacune exprimée en $G_1$.

### Q3

> [!INDICATION]
> TRD sur 1 selon $\vec x_0$.

#### Solution

$m_1\ddot x_1=S p_c-(S-S_{int})p_f-S_{int}p_b$ (équation 2).

### Q4

> [!INDICATION]
> $m=m_f+m_c$ et $pV=mrT$.

#### Solution

$m r=\frac{p_fV_f}{T_f}+\frac{p_cV_c}{T_c}$ (équation 4).

### Q5

> [!INDICATION]
> $p=p_c=p_f$ (équation 5).

#### Solution

$p(t)=\frac{mr}{\frac{V_f}{T_f}+\frac{V_c}{T_c}}$.

### Q6

> [!INDICATION]
> DL de (6) à l'ordre 1 en $x_1/A_0$, $x_3/A_0$.

#### Solution

$p=p_0-k_1x_1-k_2x_3$ ; $p_0=\frac{mr}{A_0}$, $k_1=p_0\frac{A_1}{A_0}$, $k_2=p_0\frac{A_3}{A_0}$.

### Q7

> [!INDICATION]
> $pV^\gamma=\text{cste}$ entre l'état de référence et l'état instantané.

#### Solution

$p_b(t)=p_{0b}\left(\frac{V_{b0}}{V_b(t)}\right)^\gamma$.

### Q8

> [!INDICATION]
> $V_b=V_{b0}-S_{int}x_1$.

#### Solution

$p_b=p_{0b}\left(1-\frac{S_{int}x_1}{V_{b0}}\right)^{-\gamma}$.

### Q9

> [!INDICATION]
> $(1-u)^{-\gamma}\approx1+\gamma u$.

#### Solution

$p_b\approx p_{0b}-k_3x_1$ ; $k_3=\frac{\gamma p_{0b}S_{int}}{V_{b0}}$.

### Q10

> [!INDICATION]
> Laplace sur (11)-(12), Heaviside, éliminer $X_1$.

#### Solution

$H_{mot}(p)=K_{mot}\frac{1+a_1p+a_2p^2}{1+b_1p+b_2p^2+b_3p^3+b_4p^4}$.

### Q11

> [!INDICATION]
> Signe des parties réelles des pôles.

#### Solution

$p_{1,2}=20\pm178i$ : partie réelle $+20>0$ → système **instable** en boucle ouverte.

## I.2 — Commande

### Q12

> [!INDICATION]
> Rôles de l'intégrale et de l'avance de phase.

#### Solution

Intégrale → erreur statique nulle (précision) ; double avance de phase → marge de phase augmentée (stabilité) et rapidité améliorée.

### Q13

> [!INDICATION]
> Lire la réponse indicielle figure 6.

#### Solution

Stable (oscillations amorties), rapide (temps de réponse court), précis (erreur statique nulle), amortissement correct (léger dépassement).

---

# Partie II — Concentrateur solaire

## II.1 — Surface réfléchissante

### Q14

> [!INDICATION]
> Lois de Snell-Descartes vectorielles.

#### Solution

Plan d'incidence, $\alpha_R=-\alpha_I$ → $\vec e_R=\vec e_I-2(\vec e_I\cdot\vec n)\vec n$.

### Q15

> [!INDICATION]
> Coordonnées cylindriques ; dérivation composée.

#### Solution

a) $x=r\cos\theta$, $y=r\sin\theta$.
b) $\frac{\partial G}{\partial\theta}=r\nabla G\cdot\vec e_\theta$.
c) $\vec n\in(\vec e_r,\vec e_z)$ → $G$ indépendante de $\theta$ → surface de révolution d'axe $F\vec e_z$.

### Q16

> [!INDICATION]
> $\vec t=\frac{d\overrightarrow{FM}/dr}{|d\overrightarrow{FM}/dr|}$.

#### Solution

$\vec t=\frac{\vec e_r+g'\vec e_z}{\sqrt{1+g'^2}}$, $\vec n=\frac{g'\vec e_r-\vec e_z}{\sqrt{1+g'^2}}$.

### Q17

> [!INDICATION]
> Rayon réfléchi passant par F : $\overrightarrow{FM}/|FM|=\vec e_z-2(\vec e_z\cdot\vec n)\vec n$.

#### Solution

a) Relation vectorielle admise.
b) Calcul avec $\vec n$ : $\vec e_z-2(\vec e_z\cdot\vec n)\vec n$.
c) $|FM|=\sqrt{r^2+g^2}$.
d) Colinéarité → $g'^2-2\frac gr g'-1=0$ ; $g'>0$.

### Q18

> [!INDICATION]
> $X=\frac{rg'}{g}$.

#### Solution

a) $X=1+\sqrt2$.
b) $g'=\frac gr(1+\sqrt2)$.
c) $h=g/r$ → $\frac{h'}{\sqrt{1+h^2}}=\frac1r$.

### Q19

> [!INDICATION]
> Vérification directe ; primitives de $1/r$ ; équation en Y.

#### Solution

a) $h=\frac{kr}2-\frac{1}{2kr}$ solution.
b) $\ln r+\text{cste}$.
c) $Y=\frac{-1\pm\sqrt{4A-3}}2$.
d) $H'=\frac{h'}{\sqrt{1+h^2}}=\frac1r$.
e) $h=\frac{e^\lambda r-e^{-\lambda}/r}{2}$.
f) $h(r)=\frac{kr}2-\frac{1}{2kr}$, $k>0$.

### Q20

> [!INDICATION]
> $g(0)=-f$ et $h=g/r$.

#### Solution

$g(r)=\frac{r^2}{4f}-f$.

### Q21

> [!INDICATION]
> Tableau de valeurs pour $f=5$ m, pas 1 m.

#### Solution

$(r,z)$ : (0,−5), (1,−4,95), (2,−4,8), (3,−4,55), (4,−4,2), (5,−3,75) ; parabole ouverte vers le haut, foyer en $z=0$ ; normale en $r=3$ de pente $-1/g'(3)=-10/3$.

## II.2 — Image du soleil

### Q22

> [!INDICATION]
> $r=\rho\sin\varphi$, $z=-\rho\cos\varphi$ ; injecter dans (16).

#### Solution

a) $r=\rho\sin\varphi$, $z=-\rho\cos\varphi$.
b) $\frac{\rho^2\sin^2\varphi}{4f}+\rho\cos\varphi-f=0$.
c) $\rho(\varphi)=\frac{2f}{1+\cos\varphi}$.

### Q23

> [!INDICATION]
> $r_m=f$ et $\rho=\frac{2f}{1+\cos\varphi}$.

#### Solution

$\tan\frac{\varphi_m}2=\frac12$ → $\cos\varphi_m=\frac35$, $\sin\varphi_m=\frac45$, $\tan\varphi_m=\frac43$, $\rho_m=\frac{5f}4$.

### Q24

> [!INDICATION]
> Équation du cône ; section par le plan focal.

#### Solution

a)–c) Relations de projection.
d) Ellipse d'équation $\frac{(X-X_c)^2}{a^2}+\frac{Y^2}{b^2}=1$ avec $a,b,X_c$ donnés en (18).

### Q25

> [!INDICATION]
> Aire d'un quart d'ellipse.

#### Solution

$\int_0^{\tilde a}\tilde b\sqrt{1-X^2/\tilde a^2}dX=\frac{\pi\tilde a\tilde b}4$ → $\tilde A_\varphi=\pi\tilde a\tilde b$.

## II.3 — Performances

### Q26

> [!INDICATION]
> Paramétrage polaire de la parabole ; $ds$.

#### Solution

a) $\frac{d\vec e_\varphi}{d\varphi}\perp\vec e_\varphi$, unitaire.
b) $ds=\sqrt{\rho^2+\rho'^2}d\varphi$.
c) $\rho'=\rho\tan\frac\varphi2$.
d) $dP=2\pi\eta p_0 f\sin\varphi\cos\varphi d\varphi$.
e) $P=\pi\eta p_0 f\sin^2\varphi_m$.
f) $P=\pi\times0{,}7\times1000\times5\times\frac{16}{25}\approx7{,}0\cdot10^3$ W ≈ 7 kW.

---

## Compléments de calcul détaillés

- Q6 : $A_0=\frac{V_0}{T_c}+\frac{V_0}{T_f}$, $A_1=\frac S{T_c}-\frac{S-S_{int}}{T_f}$, $A_3=\frac S{T_f}$ ; $p_0=\frac{mr}{A_0}$, $k_1=p_0A_1/A_0$, $k_2=p_0A_3/A_0$.
- Q9 : $(1-u)^{-\gamma}\approx1+\gamma u$ pour $|u|\ll1$ → $k_3=\gamma p_{0b}S_{int}/V_{b0}$.
- Q11 : critère du revers : stabilité ssi toutes les parties réelles < 0 ; ici +20 → instable.
- Q17 : avec $\vec n=\frac{g'\vec e_r-\vec e_z}{\sqrt{1+g'^2}}$, $\vec e_z\cdot\vec n=\frac{-1}{\sqrt{1+g'^2}}$, d'où $\vec e_z-2(\vec e_z\cdot\vec n)\vec n=\frac{2g'\vec e_r+(g'^2-1)\vec e_z}{1+g'^2}$ ; la colinéarité avec $r\vec e_r+g\vec e_z$ donne $\frac{2g'}{r}=\frac{g'^2-1}{g}$, soit $g'^2-2\frac gr g'-1=0$.
- Q18–Q20 : avec $h=g/r$, l'équation devient $\frac{h'}{\sqrt{1+h^2}}=\frac1r$ ; en posant $h=\sinh u$, $u'=1/r$ → $h=\sinh(\ln r+\lambda)=\frac{kr}{2}-\frac{1}{2kr}$ ; la condition $g(0)=-f$ fixe $k=\frac1{2f}$, d'où $g=\frac{r^2}{4f}-f$.
- Q22–Q23 : $\rho=\frac{2f}{1+\cos\varphi}$ (conique de révolution de foyer F) ; $r_m=f$ donne $\tan\frac{\varphi_m}{2}=\frac{r_m}{2f}=\frac12$, soit $\cos\varphi_m=\frac35$, $\sin\varphi_m=\frac45$, $\rho_m=\frac{5f}{4}$.
- Q26 : $ds=\sqrt{\rho^2+\rho'^2}d\varphi$ avec $\rho'=\rho\tan\frac\varphi2$ et $ds\cos\varphi=r d\varphi$... après simplification $dP=2\pi\eta p_0 f\sin\varphi\cos\varphi d\varphi$ ; $P=\int_0^{\varphi_m}dP=\pi\eta p_0 f\sin^2\varphi_m=\pi\times0{,}7\times1000\times5\times0{,}64\approx7037$ W.

---

## Bilan

- Partie I : glissière d'axe $\vec x_0$ ; $m_1\ddot x_1=Sp_c-(S-S_{int})p_f-S_{int}p_b$ ; $m r=\frac{p_fV_f}{T_f}+\frac{p_cV_c}{T_c}$ ; $p\approx p_0-k_1x_1-k_2x_3$ ; $p_b\approx p_{0b}-\frac{\gamma p_{0b}S_{int}}{V_{b0}}x_1$ ; pôles $20\pm178i$ → instable ; correcteur PI+avance de phase.
- Partie II : $\vec e_R=\vec e_I-2(\vec e_I\cdot\vec n)\vec n$ ; paraboloïde $g=\frac{r^2}{4f}-f$ ; $\rho=\frac{2f}{1+\cos\varphi}$ ; $\cos\varphi_m=\frac35$, $\sin\varphi_m=\frac45$ ; image elliptique $\tilde A_\varphi=\pi\tilde a\tilde b$ ; $P=\pi\eta p_0 f\sin^2\varphi_m\approx7$ kW.
- Pièges : instabilité = partie réelle **positive** (Q11) ; $k_3$ avec $\gamma$ (Q9) ; $g'>0$ (Q17) ; $\rho=\frac{2f}{1+\cos\varphi}$ (Q22) ; $\tan\varphi_m=\frac43$ (Q23) ; Q21 est un tracé sur copie (tableau de valeurs fourni).

---

## Développements supplémentaires

### Partie I — moteur Stirling

- Q1–Q3 : le déplaceur 1 est un cylindre coulissant dans le bâti cylindrique : la liaison glissière d'axe $\vec x_0$ est parfaite (pas de frottement). Le TRD sur le piston 3 donne (1) et celui sur le déplaceur 1 donne (2) ; les pressions différentielles créent les forces de rappel et de mise en mouvement.
- Q4–Q6 : la méthode de Schmidt suppose un régime permanent sinusoïdal, des transformations isothermes dans les chambres chaude et froide, et un gaz parfait sans fuite. La pression uniforme $p(t)$ s'obtient par conservation de la masse totale de gaz ; le DL à l'ordre 1 montre que les petits déplacements $x_1, x_3$ modulent linéairement la pression autour de $p_0$ : ce sont les « raideurs gazeuses » du modèle.
- Q7–Q9 : les chambres B et M, adiabatiques, se comportent comme des ressorts de gaz : $pV^\gamma=\text{cste}$ ; à l'ordre 1, $p_b=p_{0b}-k_3x_1$ avec $k_3=\gamma p_{0b}S_{int}/V_{b0}$ (raideur du ressort gazeux).
- Q10–Q11 : en Laplace, le couplage des deux équations (11)-(12) donne une fonction de transfert du 4ᵉ ordre au dénominateur. Les pôles $20\pm178i$ ont une partie réelle positive : le moteur est instable en boucle ouverte, d'où la nécessité de l'asservissement (Q12-Q13).
- Q12–Q13 : le correcteur PI (action intégrale) annule l'erreur statique de position ; les deux avances de phase compensent le déphasage du moteur et augmentent la marge de phase. La réponse indicielle simulée montre un système stable, rapide, précis et correctement amorti en boucle fermée.

### Partie II — concentrateur solaire

- Q14–Q17 : la loi vectorielle de la réflexion s'obtient en décomposant $\vec e_I$ en composantes normale et tangentielle : la composante tangentielle est conservée, la normale change de signe. Pour un paraboloïde de révolution de foyer F, tout rayon parallèle à l'axe repart vers F, ce qui impose l'équation différentielle $g'^2-2\frac{g}{r}g'-1=0$.
- Q18–Q20 : avec $h=g/r$, l'équation se ramène à $\frac{h'}{\sqrt{1+h^2}}=\frac1r$, dont les solutions sont $h=\frac{kr}{2}-\frac{1}{2kr}$ ; la condition au sommet $g(0)=-f$ fixe $k=\frac{1}{2f}$, d'où la parabole $g(r)=\frac{r^2}{4f}-f$ de distance focale $f$.
- Q21 : pour $f=5$ m, les points $(r,z)$ à tracer sont (0,−5), (1,−4,95), (2,−4,8), (3,−4,55), (4,−4,2), (5,−3,75) (échelle 1/100) ; la normale en $r=3$ a pour pente $-1/g'(3)=-10/3$.
- Q22–Q25 : en coordonnées polaires centrées en F, la parabole a pour équation $\rho=\frac{2f}{1+\cos\varphi}$ (c'est la définition focale d'une conique). Au bord $r_m=f$, $\tan\frac{\varphi_m}{2}=\frac12$, soit $\cos\varphi_m=\frac35$, $\sin\varphi_m=\frac45$. L'image du soleil issue d'un point M(φ) est une ellipse d'aires $\tilde A_\varphi=\pi\tilde a\tilde b$ avec $\tilde a\approx\rho\tan\alpha_0/\cos\varphi$, $\tilde b\approx\rho\tan\alpha_0$.
- Q26 : la puissance reçue par l'absorbeur s'obtient en intégrant les contributions des anneaux du paraboloïde : $dP=2\pi\eta p_0 f\sin\varphi\cos\varphi d\varphi$ entre 0 et $\varphi_m$, soit $P=\pi\eta p_0 f\sin^2\varphi_m$. Numériquement avec $p_0=1000$ W/m², $f=5$ m, $\eta=0{,}7$, $\sin\varphi_m=4/5$ : $P=\pi\times0{,}7\times1000\times5\times0{,}64\approx7037$ W, soit environ **7 kW** thermiques reçus par l'absorbeur.
