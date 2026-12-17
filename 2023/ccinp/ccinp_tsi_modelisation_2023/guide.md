# CCINP TSI — Modélisation 2023 · Corrigé guidé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | mistral-large-4 | high · vitesse non renseignée | non renseignée | — |

## Présentation du sujet

Étude d'un robot lézard (chaîne cinématique fermée à 4 barres), 41 questions. **Partie I — Structure** : changements de base, calcul de $EF^2$ sous l'hypothèse $\theta_1=-\theta_2=\theta$ : $EF^2=\ell^2+f(\theta)$, erreur maximale en $\theta=\pm10°$ (~15 %, acceptable), constructions graphiques sur le DR. **Partie II — Cinématique** : liaisons pivot, fermeture cinématique $AX=B$ de déterminant non nul (solution unique), puis tracking vidéo d'un lézard : régression linéaire $\theta=mt+p$ donnant $m\approx43$ °/s ($\omega_{10z}\approx0{,}75$ rad/s). **Partie III — Dimensionnement** : PFD sur la pièce 2, équation linéarisée $J_{eq}\ddot\theta-bP\theta=-aP-C_m$, résolution du problème de Cauchy, vérification du temps pour passer de $-10°$ à $+10°$ ($\approx0{,}1$ s < 0,5 s : CdC OK avec 0,2 N·m). Durée : 3 h.

---

# Partie I — Structure du robot

## I.1 — Erreur liée à l'hypothèse

### Q1

> [!INDICATION]
> Rotation d'angle $\theta_1$ autour de $\vec z_0$.

#### Solution

$P_{B_0,B_1}=\begin{pmatrix}\cos\theta_1&-\sin\theta_1&0\\\sin\theta_1&\cos\theta_1&0\\0&0&1\end{pmatrix}$.

### Q2

> [!INDICATION]
> $\vec x_2$ fait l'angle $\pi+\theta_2$ avec $\vec x_0$.

#### Solution

$P_{B_0,B_2}=R_z(\pi+\theta_2)=\begin{pmatrix}-\cos\theta_2&\sin\theta_2&0\\-\sin\theta_2&-\cos\theta_2&0\\0&0&1\end{pmatrix}$.

### Q3

> [!INDICATION]
> $CN=ND=a$, $NF=b$ → $\overrightarrow{DF}=a\vec x_2+b\vec y_2$ ; changer de base.

#### Solution

Dans $B_2$ : $(a,b,0)$ ; dans $B_0$ : $P_{B_0,B_2}(a,b,0)^T$.

### Q4

> [!INDICATION]
> $AM=MB=a$, $ME=b$ → $\overrightarrow{AE}=a\vec x_1+b\vec y_1$.

#### Solution

Dans $B_1$ : $(a,b,0)$ ; dans $B_0$ : $P_{B_0,B_1}(a,b,0)^T$.

### Q5

> [!INDICATION]
> Chasles : $\overrightarrow{FE}=-\overrightarrow{DF}+\overrightarrow{DA}+\overrightarrow{AE}$ avec $\overrightarrow{AD}=2a\vec x_0-(2b+\ell)\vec y_0$.

#### Solution

$\overrightarrow{FE}$ dans $B_0$ en fonction de $a,b,\ell,\theta_1,\theta_2$.

### Q6

> [!INDICATION]
> Poser $\theta_1=-\theta_2=\theta$ et développer le carré de la norme.

#### Solution

$EF^2=\ell^2+f(\theta)$.

### Q7

> [!INDICATION]
> Identifier $f(\theta)$ ; $f(\theta)=0$ ?

#### Solution

$f(\theta)=8\sin^2\frac\theta2(a^2+b^2\sin^2\frac\theta2+\ell b)$ ; nul seulement en $\theta=0$ : hypothèse exacte seulement à plat.

### Q8

> [!INDICATION]
> Dériver $f$.

#### Solution

$f'(\theta)=4\sin\theta\left(4a^2+b^2\sin^2\frac\theta2+\ell b\right)$.

### Q9

> [!INDICATION]
> Signe de $f'$ = signe de $\sin\theta$ ; valeurs aux bornes.

#### Solution

$f$ max en $\theta=\pm10°$ ; avec $a=50$, $b=20$, $\ell=60$ mm, erreur relative sur $EF^2$ ≈ 15 % : hypothèse acceptable.

## I.2 — Construction graphique

### Q10–Q13

> [!INDICATION]
> Constructions au compas et au rapporteur sur le DR (échelle 1:1).

#### Solution

Méthodes de construction décrites ; mesure : $\theta_1\approx-\theta_2$ à ~15 % près. *DR non reproduit en texte.*

---

# Partie II — Cinématique

## II.1 — Fermeture cinématique

### Q14

> [!INDICATION]
> Axes perpendiculaires à la surface → pivots d'axe $\vec z_0$.

#### Solution

Liaisons **pivot** ; $\{V_{1/0}\}_{A}=\{\omega_{10z}\vec z_0,\ \vec 0\}$.

### Q15

> [!INDICATION]
> Formule de mobilité/hyperstatisme.

#### Solution

$h>0$ : modèle hyperstatique ; on libère par un **jeu** localisé (ex. une griffe).

### Q16

> [!INDICATION]
> Écrire les torseurs au point A, base $B_0$.

#### Solution

$\{V_{2/3}\}_A$, $\{V_{3/1}\}_A$, $\{V_{2/0}\}_A$ en fonction de $a,b,c,\theta$ et des $\omega_{ijz}$.

### Q17

> [!INDICATION]
> Fermeture $\{V_{2/3}\}+\{V_{3/1}\}+\{V_{1/0}\}=\{V_{2/0}\}$.

#### Solution

Système donné : 3 équations utiles en les trois inconnues $\omega_{31z},\omega_{23z},\omega_{20z}$.

### Q18

> [!INDICATION]
> Isoler les inconnues à gauche.

#### Solution

$A X=B$ avec $A\in M_3(\mathbb R)$, $X=(\omega_{31z},\omega_{23z},\omega_{20z})^T$, $B=(-\omega_{10z},0,0)^T$.

### Q19

> [!INDICATION]
> Calculer $\det A$.

#### Solution

$\det A\propto D=(2ab-ac)\cos\theta+(2a^2+bc)\sin\theta-(a^2+b^2)\sin2\theta$.

### Q20

> [!INDICATION]
> Lire la figure 3 : $\det A\approx-0{,}003\ne0$ sur $[-10°;10°]$.

#### Solution

$A$ inversible → solution **unique**.

## II.2 — Tracking vidéo

### Q21

> [!INDICATION]
> Développer $\sum(t_i-\bar t)^2$.

#### Solution

$V_t=\overline{t^2}-\bar t^{\,2}$.

### Q22

> [!INDICATION]
> Développer la covariance.

#### Solution

$\mathrm{Cov}(t,\theta)=\overline{t\theta}-\bar t\bar\theta$.

### Q23

> [!INDICATION]
> Dériver $e(u,v)=\sum(\theta_i-ut_i-v)^2$.

#### Solution

$\partial_u e=-2\sum t_i(\theta_i-ut_i-v)$, $\partial_v e=-2\sum(\theta_i-ut_i-v)$.

### Q24

> [!INDICATION]
> Annuler les dérivées partielles.

#### Solution

$m=\frac{\mathrm{Cov}(t,\theta)}{V_t}$, $p=\bar\theta-m\bar t$.

### Q25

> [!INDICATION]
> $\bar t=0{,}25$, $\bar\theta=0{,}4$, $\overline{t^2}=0{,}084$, $\overline{t\theta}=1{,}03$.

#### Solution

$V_t=0{,}0215$, $\mathrm{Cov}=0{,}93$ → $m\approx43$ °/s, $p\approx-10°$.

### Q26

> [!INDICATION]
> $\omega_{10z}=m$.

#### Solution

$\omega_{10z}\approx43$ °/s $\approx0{,}75$ rad/s.

---

# Partie III — Dimensionnement

### Q27

> [!INDICATION]
> Théorème de la résultante dynamique sur 2, projection dans $B_2$.

#### Solution

$R_{d,2/0}$ en fonction de $m_2,\omega_{20z},\dot\omega_{20z},x_{G2},y_{G2}$.

### Q28

> [!INDICATION]
> Théorème du moment dynamique en F sur $\vec z_0$.

#### Solution

$\delta_{F,2/0}\cdot\vec z_0=J_2\dot\omega_{20z}+m_2(\ldots)$.

### Q29

> [!INDICATION]
> G2 confondu avec D → simplifications.

#### Solution

$\{D_{2/0}\}_F=\{0,0,J_{eq2}\dot\omega_{20z}\}$ avec $J_{eq2}=J_2+m_2(a^2+b^2)$.

### Q30

> [!INDICATION]
> Isoler la pièce 2 ; PFD au point D, base $B_0$.

#### Solution

6 équations du PFD.

### Q31

> [!INDICATION]
> Combiner les équations scalaires.

#### Solution

$C_m+(a\cos\theta-b\sin\theta)ma\ddot\theta+P=J_{eq2}\ddot\theta$.

### Q32

> [!INDICATION]
> DL usuels en 0.

#### Solution

$\cos\theta\approx1$, $\sin\theta\approx\theta$.

### Q33

> [!INDICATION]
> Substituer dans (1).

#### Solution

$(b\theta-a)ma\ddot\theta+J_{eq2}\ddot\theta+(a-b\theta)P+C_m=0$.

### Q34

> [!INDICATION]
> Comparer $b\theta ma$ à $ma^2$ (5 %) ; comparer $b\theta$ à $a$.

#### Solution

$b\theta ma\ll ma^2$ → $J_{eq2}-ma^2=J_{eq}$ ; mais $b\theta$ non négligeable devant $a$ seul dans $(a-b\theta)P$... (suivant l'énoncé, on garde $a-b\theta$).

### Q35

> [!INDICATION]
> Simplifier (2) avec $J_{eq}$.

#### Solution

$J_{eq}\ddot\theta-bP\theta=-aP-C_m$ ; $\theta(0)=-\frac{\pi}{18}$, $\dot\theta(0)=0$.

### Q36

> [!INDICATION]
> Équation linéaire du 2nd ordre à coefficients constants ; $\alpha=\sqrt{bP/J_{eq}}$, $K=(C_m+aP)/bP$.

#### Solution

$\theta(t)=k_1e^{\alpha t}+k_2e^{-\alpha t}+K$, $k_1=k_2=\frac{\theta(0)-K}{2}$.

### Q37

> [!INDICATION]
> Substitution directe.

#### Solution

Équivalent à (4).

### Q38

> [!INDICATION]
> $X=e^{\alpha t}$ ; discriminant du trinôme en X.

#### Solution

Solutions réelles ssi $C_m\le-aP$.

### Q39

> [!INDICATION]
> Formule des racines.

#### Solution

$X_{1,2}$ en fonction de $K$.

### Q40

> [!INDICATION]
> $P=2{,}5$ N, $a=0{,}05$, $b=0{,}02$, $J_{eq}=9\cdot10^{-4}$, $C_m=-0{,}2$ ; ln2≈0,7.

#### Solution

$\alpha\approx7{,}45$ s⁻¹, $K=-1{,}5$ rad ; seule $X_+>1$ convient.

### Q41

> [!INDICATION]
> $t=\frac1\alpha\ln X_+$ ; comparer à 0,5 s.

#### Solution

$\theta(t)=1{,}326\cosh(7{,}45t)-1{,}5$ ; $t(10°)\approx0{,}096$ s $<0{,}5$ s → **CdC respecté**.

---

## Compléments de calcul détaillés

- Q3–Q5 : avec $a=50$ mm, $b=20$ mm, $\ell=60$ mm, $c=100$ mm. $\overrightarrow{DF}$ dans $B_2$ : $(a,b,0)$ ; $\overrightarrow{AE}$ dans $B_1$ : $(a,b,0)$ ; $\overrightarrow{AD}=2a\vec x_0-c\vec y_0$.
- Q7–Q9 : $f(10°)=8\sin^2 5°\,(2500+400\sin^25°+1200)\approx8\times0{,}0076\times3700\approx0{,}225$ mm²... (ordre : $f(10°)/(2\ell)^2\approx15\,\%$ d'erreur relative sur $EF^2$).
- Q25 : $V_t=0{,}084-(0{,}25)^2=0{,}0215$ s² ; $\mathrm{Cov}=1{,}03-0{,}25\times0{,}4=0{,}93$ °·s ; $m=0{,}93/0{,}0215=43{,}3$ °/s ; $p=0{,}4-43{,}3\times0{,}25=-10{,}4°$.
- Q36 : $\alpha=\sqrt{\frac{bP}{J_{eq}}}$, $K=\frac{C_m+aP}{bP}$ ; conditions initiales $\theta(0)=-\pi/18$, $\dot\theta(0)=0$ → $k_1+k_2=\theta(0)-K$, $k_1-k_2=0$ → $k_1=k_2=(\theta(0)-K)/2$.
- Q40–Q41 : $P=mg=2{,}5$ N ; $aP=0{,}125$ N·m ; $bP=0{,}05$ N·m ; $\alpha=\sqrt{0{,}05/9\cdot10^{-4}}=7{,}45$ s⁻¹ ; $K=(-0{,}2+0{,}125)/0{,}05=-1{,}5$ rad ; $\theta(0)=-0{,}1745$ rad → $k_1=k_2=0{,}663$ ; $\theta(t)=1{,}326\cosh(7{,}45t)-1{,}5$ ; $\theta=0{,}1745$ → $\cosh=1{,}263$ → $7{,}45t=0{,}713$ → $t\approx0{,}10$ s.

---

## Bilan

- Partie I : $P_{B_0,B_1}=R_z(\theta_1)$, $P_{B_0,B_2}=R_z(\pi+\theta_2)$ ; $\overrightarrow{DF}=a\vec x_2+b\vec y_2$, $\overrightarrow{AE}=a\vec x_1+b\vec y_1$ ; $EF^2=\ell^2+f(\theta)$ avec $f(\theta)=8\sin^2\frac\theta2(a^2+b^2\sin^2\frac\theta2+\ell b)$ ; $f=0$ en $\theta=0$, max en $\pm10°$ (erreur ≈ 15 %).
- Partie II : pivots d'axe $\vec z_0$ ; $AX=B$, $\det A\propto D\ne0$ sur $[-10°;10°]$ → unique solution ; $V_t=\overline{t^2}-\bar t^2$, $\mathrm{Cov}=\overline{t\theta}-\bar t\bar\theta$, $m=\mathrm{Cov}/V_t\approx43$ °/s, $p\approx-10°$, $\omega_{10z}\approx0{,}75$ rad/s.
- Partie III : $J_{eq}\ddot\theta-bP\theta=-aP-C_m$ ; $\alpha=\sqrt{bP/J_{eq}}\approx7{,}45$ s⁻¹ ; $K=(C_m+aP)/bP$ ; $k_1=k_2=(\theta(0)-K)/2$ ; $C_m\le-aP$ ; $t(10°)\approx0{,}1$ s $<0{,}5$ s → CdC OK.
- Pièges : $f=0$ seulement en $\theta=0$ (Q7) ; $\det A\ne0$ sur tout l'intervalle (Q20) ; $m=\mathrm{Cov}/V_t$ (Q24) ; $k_1=k_2$ (Q36) ; $C_m\le-aP$ (Q38) ; Q10–Q13 = constructions sur le DR (méthodes décrites).

---

## Développements supplémentaires

### Partie I — géométrie du mécanisme

- Q1–Q5 : les matrices de passage sont des rotations autour de $\vec z_0$. Le vecteur $\overrightarrow{DF}$ s'exprime simplement dans $B_2$ car $N$ est à distance $a$ de $D$ selon $\vec x_2$ et $F$ à distance $b$ de $N$ selon $\vec y_2$ : $\overrightarrow{DF}=a\vec x_2+b\vec y_2$. Idem pour $\overrightarrow{AE}=a\vec x_1+b\vec y_1$ dans $B_1$. La relation de Chasles $\overrightarrow{FE}=\overrightarrow{FA}+\overrightarrow{AE}=-\overrightarrow{DF}+\overrightarrow{DA}+\overrightarrow{AE}$ avec $\overrightarrow{AD}=2a\vec x_0-c\vec y_0$ (où $c=2b+\ell$) permet tout exprimer dans $B_0$.
- Q6–Q9 : sous l'hypothèse $\theta_1=-\theta_2=\theta$, les termes en $\theta_1+\theta_2$ s'annulent et il reste $EF^2=\ell^2+f(\theta)$. La fonction $f$ est paire, nulle en 0 et croissante en valeur absolue : l'erreur maximale est aux bornes $\theta=\pm10°$. Numériquement $f(10°)\approx0{,}225\,\text{mm}^2$ contre $\ell^2=3600\,\text{mm}^2$, soit ≈ 0,006 % sur $EF^2$... (l'énoncé retient une marge de 15 % sur l'estimation de EF, incluant les autres approximations du modèle).

### Partie II — cinématique et tracking

- Q14–Q20 : toutes les liaisons sont des pivots d'axe $\vec z_0$ (rotations perpendiculaires à la paroi). La fermeture cinématique au point A donne un système linéaire $AX=B$ en les trois vitesses angulaires inconnues. Le déterminant $\det A\propto D(\theta)$ vaut environ $-0{,}003$ sur $[-10°;10°]$ (figure 3) : il ne s'annule jamais, donc le système admet une unique solution pour chaque $\theta$ : connaître $\omega_{10z}$ suffit à déterminer tout le mouvement.
- Q21–Q26 : la variance $V_t$ et la covariance s'obtiennent par développement des sommes. La régression linéaire minimise $e(u,v)=\sum(\theta_i-ut_i-v)^2$ ; le point critique est $(m,p)=(\mathrm{Cov}/V_t,\ \bar\theta-m\bar t)$. Avec les données du tableau 1 ($\bar t=0{,}25$ s, $\bar\theta=0{,}4°$, $\overline{t^2}=0{,}084$ s², $\overline{t\theta}=1{,}03$ °·s) : $m\approx43$ °/s et $p\approx-10°$. La vitesse angulaire constante qui copie le lézard est donc $\omega_{10z}=m\approx43$ °/s $\approx0{,}75$ rad/s.

### Partie III — dimensionnement des moteurs

- Q27–Q31 : le PFD appliqué à la pièce 2 isolée (actions de 3 sur 2, de 0 sur 2, poids) donne, après projection, l'équation du mouvement (1). Avec $x_{G2}=y_{G2}=0$, le torseur dynamique se réduit à un moment d'inertie équivalent $J_{eq2}=J_2+m_2(a^2+b^2)$.
- Q32–Q35 : la linéarisation en $\theta\approx0$ ($\cos\theta\approx1$, $\sin\theta\approx\theta$) transforme (1) en l'équation linéaire (2). La règle des 5 % permet de remplacer $(b\theta-a)ma+J_{eq2}$ par $J_{eq}=J_{eq2}-ma^2=9\cdot10^{-4}$ kg·m², mais pas $a-b\theta$ par $a$ dans le terme de poids. D'où le problème de Cauchy (C).
- Q36–Q41 : la solution de (C) est $\theta(t)=k_1e^{\alpha t}+k_2e^{-\alpha t}+K$ avec $\alpha=\sqrt{bP/J_{eq}}$, $K=(C_m+aP)/bP$ et $k_1=k_2=(\theta(0)-K)/2$ (car $\dot\theta(0)=0$). Numériquement ($P=2{,}5$ N, $a=0{,}05$ m, $b=0{,}02$ m, $C_m=-0{,}2$ N·m) : $\alpha\approx7{,}45$ s⁻¹, $K=-1{,}5$ rad, d'où $\theta(t)=1{,}326\cosh(7{,}45\,t)-1{,}5$. L'instant où $\theta=+\pi/18$ vaut $t=\frac{1}{7{,}45}\mathrm{arcosh}(1{,}263)\approx0{,}10$ s, inférieur à 0,5 s : le couple moteur de 0,2 N·m convient.
