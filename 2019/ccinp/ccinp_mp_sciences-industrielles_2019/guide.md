# CCINP MP — Sciences industrielles 2019 · Corrigé guidé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | mistral-large-4 | high · vitesse non renseignée | non renseignée | — |
| Révision | Claude Opus 5.5 | max · standard | 19/12/2026 | [voir le diff](https://github.com/knoel99/corriges-concours/commit/33977f5e6e4be3cab0e7f4a6383cb1490a53f0ac#diff-a93f2958434ed96cacaedb9096872507d0204240b47c3739f3d81e34f3598dd7) |

## Présentation du sujet

Épreuve spécifique de Sciences industrielles du concours CCINP, filière MP, session 2019 (jeudi 2 mai, 14 h – 18 h, **durée 4 h**, calculatrices autorisées). Le sujet (16 pages, annexes en page 16, 4 pages de documents réponse) étudie la **réplique terrestre du système InSIGHT** (mission CNES d'étude de la structure interne de Mars) : le sous-système **SEIS** (sismomètre) est déposé par un **bras de déploiement DPL** à deux segments actionnés par moto-réducteurs pas à pas, puis mis à niveau par trois **vérins électriques** asservis en position ; une carte Arduino génère les consignes et une base de données stocke les mesures.

**Découpage et notions mobilisées** — sept parties indépendantes, **35 questions** :

- **Partie I — Positionnement (Q1–Q3)** : géométrie du bras (deux segments de longueur L = 0,5 m), fermeture vectorielle, projection, inversion du modèle géométrique direct (exigence 002 : position de la pince commandée par deux variables angulaires) ;
- **Partie II — Vitesse de la sphère (Q4–Q5)** : cinématique du solide (dérivation d'une position, composition des vitesses), translation circulaire, exigence 003 (vitesse de la pince ≤ 20 mm/s) ;
- **Partie III — Capacité statique (Q6–Q7)** : statique du solide, théorème du moment statique, calcul de couple moteur, rapport de réducteur (λ = 82) ;
- **Partie IV — Capacités dynamiques (Q8–Q12)** : matrice d'inertie et plans de symétrie, théorème de Huygens, moment cinétique, théorème du moment cinétique sur un axe fixe ;
- **Partie V — Vérin électrique (Q13–Q25)** : chaîne d'énergie (réducteur, vis-écrou, MCC), bilan de puissance et rendements, équations de la MCC et schémas-blocs, transformée de Laplace, fonction de transfert du 1er et du 2nd ordre, asservissement en position (FTBO/FTBF, classe, diagrammes de Bode, marges de stabilité, temps de réponse à 5 %, correcteur proportionnel) — exigences 004, 005, 006 ;
- **Partie VI — Loi de commande (Q26–Q30, informatique pour tous)** : Python sur Arduino (pinMode, digitalWrite, digitalRead, time), capteur à ultrasons (impulsion Trig, durée Echo, coefficient 17150) ;
- **Partie VII — Base de données (Q31–Q34, informatique pour tous)** : clés primaires, requêtes SQL (ORDER BY, WHERE, jointure) ;
- **Synthèse (Q35)** : validation des exigences 002 à 008.

**Difficulté et gestion du temps** : 4 h pour 35 questions, soit environ 6–7 minutes par question en moyenne. Questions sûres et rapides : Q1–Q7 (géométrie et statique guidées), Q13–Q14 (formules courtes), Q19–Q20, Q26–Q34 (code et SQL courts), Q35 (tableau). La partie V (asservissement, Q15–Q25) est la plus longue : la mener méthodiquement (schéma-blocs → FT → Bode → marges → correcteur) sans s'y attarder au détriment des parties VI–VII.

**Lectures graphiques** : les valeurs tirées du DR2 (Q18) et des courbes de la figure 13 (Q25) sont lues sur le sujet, à la précision d'une lecture de graduations ; les tracés à faire sur les documents réponse (DR1, DR3, DR5) sont décrits en texte et en tableaux.

## Partie I — Validation des capacités de positionnement du système de déploiement

Cette partie établit le modèle géométrique direct du bras à deux segments (bras 1 en rotation d'angle θ1 autour de O, avant-bras 2 en rotation d'angle θ2 autour de Q, avec OQ = QP = L), le projette, puis l'inverse pour exprimer les deux angles articulaires en fonction de la position (XP, YP) de la pince P. **Rappel de cours** : dans R0, $\vec{x_1} = \cos\theta_1\vec{x_0}+\sin\theta_1\vec{y_0}$ et $\vec{x_2} = \cos(\theta_1+\theta_2)\vec{x_0}+\sin(\theta_1+\theta_2)\vec{y_0}$ ; pour inverser un modèle polaire, penser aux formules de sommation (cos a + cos b, sin a + sin b) ou à $X_P^2+Y_P^2$.

### Q1
> [!INDICATION]
> Écrire la fermeture géométrique de la chaîne O → Q → P : OQ est porté par x1, QP par x2, et OP s'exprime avec XP, YP dans la base R0.

#### Solution
$\overrightarrow{OQ} = L\vec{x_1}$ et $\overrightarrow{QP} = L\vec{x_2}$, tandis que $\overrightarrow{OP} = X_P\vec{x_0}+Y_P\vec{y_0}$. La fermeture O → Q → P s'écrit :

$$
\boxed{X_P\,\vec{x_0} + Y_P\,\vec{y_0} = L\,\vec{x_1} + L\,\vec{x_2}}
$$

> [!METHODE]
> Modèle géométrique direct d'un bras articulé : on exprime toujours la position de l'effecteur comme une somme de vecteurs portés par les directions mobiles du mécanisme.

### Q2
> [!INDICATION]
> Exprimer x1 et x2 dans la base R0 grâce aux angles θ1 et θ1+θ2, puis projeter la relation de Q1 sur x0 et sur y0.

#### Solution
$\vec{x_1} = \cos\theta_1\vec{x_0}+\sin\theta_1\vec{y_0}$ et $\vec{x_2} = \cos(\theta_1+\theta_2)\vec{x_0}+\sin(\theta_1+\theta_2)\vec{y_0}$. Projection sur $\vec{x_0}$ puis sur $\vec{y_0}$ :

$$
\boxed{X_P = L\left[\cos\theta_1 + \cos(\theta_1+\theta_2)\right]}
$$

$$
\boxed{Y_P = L\left[\sin\theta_1 + \sin(\theta_1+\theta_2)\right]}
$$

### Q3
> [!INDICATION]
> Pour inverser : utiliser les formules de transformation des sommes en produits pour faire apparaître θ2/2 et θ1+θ2/2, puis élever au carré et sommer pour isoler θ2, et prendre le rapport YP/XP pour isoler θ1.

> [!INDICATION]
> Attention à la condition d'atteignabilité (norme de OP) et au choix de la branche pour θ2.

#### Solution
Sommation : $X_P = 2L\cos\frac{\theta_2}{2}\cos(\theta_1+\frac{\theta_2}{2})$ et $Y_P = 2L\cos\frac{\theta_2}{2}\sin(\theta_1+\frac{\theta_2}{2})$. Donc :

$$
X_P^2+Y_P^2 = 4L^2\cos^2\frac{\theta_2}{2}
$$

$$
\boxed{\theta_2 = 2\arccos\frac{\sqrt{X_P^2+Y_P^2}}{2L}}
$$

(atteignabilité : $X_P^2+Y_P^2 \le 4L^2$ ; branche symétrique $\theta_2 \to -\theta_2$ selon la configuration « coude haut/bas »), puis :

$$
\boxed{\theta_1 = \arctan\frac{Y_P}{X_P} - \frac{\theta_2}{2}}
$$

(arctan n'est défini qu'à π près : on choisit la détermination selon le signe de $X_P$, comme avec atan2). **Conclusion** : la position de P est entièrement commandée par les deux variables angulaires (θ1, θ2) : **l'exigence 002 est validée**.

> [!PIEGE]
> Ne pas oublier la condition $X_P^2+Y_P^2 \le 4L^2$ (disque atteignable de rayon 2L) et le choix de signe de θ2 : le modèle inverse a deux solutions.

#### Compléments de cours — Partie I (géométrie du bras)

**Modèle géométrique direct/inverse.** Pour un bras à n segments de longueurs $L_i$ et d'angles articulaires $\theta_i$, la position de l'effecteur s'obtient par fermeture vectorielle $\sum L_i\vec{x_i} = \overrightarrow{OP}$, projetée dans la base fixe. L'inversion se fait en éliminant les angles intermédiaires par les formules de sommation trigonométrique ; le nombre de solutions dépend du nombre de segments (deux configurations « coude » pour un bras plan à deux segments).

**Formules de sommation utiles.** $\cos a + \cos b = 2\cos\frac{a+b}{2}\cos\frac{a-b}{2}$ ; $\sin a + \sin b = 2\sin\frac{a+b}{2}\cos\frac{a-b}{2}$ ; $\cos^2 u = \frac{1+\cos 2u}{2}$.

## Partie II — Validation du non-dépassement de la vitesse de la sphère SEIS

Cette partie relie la vitesse de la pince aux vitesses angulaires articulaires, puis exploite la condition de translation de l'avant-bras pour borner Ω1/0. **Rappel de cours** : la vitesse d'un point s'obtient en dérivant sa position dans le référentiel fixe (les vecteurs de base mobiles tournent) ; un solide est en translation par rapport à un référentiel si sa vitesse de rotation est nulle, auquel cas tous ses points ont le même vecteur vitesse.

### Q4
> [!INDICATION]
> Dériver OP = L x1 + L x2 dans R0 : la dérivée de x1 dans R0 est θ̇1 y1, celle de x2 est (θ̇1+θ̇2) y2.

#### Solution
Par dérivation de $\overrightarrow{OP} = L\vec{x_1}+L\vec{x_2}$ dans R0 :

$$
\boxed{\vec{V}(P,2/R_0) = L\,\dot{\theta}_1\,\vec{y_1} + L\,(\dot{\theta}_1+\dot{\theta}_2)\,\vec{y_2}}
$$

### Q5
> [!INDICATION]
> Traduire « translation circulaire de 2 par rapport à R0 » : la vitesse de rotation Ω(2/0) est nulle, ce qui donne une relation entre θ̇1 et θ̇2. Exprimer alors la norme de la vitesse de P, et appliquer le seuil de 20 mm/s avec L = 0,5 m.

#### Solution
Translation de 2/R0 ⟺ $\vec{\Omega}(2/0) = (\dot\theta_1+\dot\theta_2)\vec{z_0} = \vec{0}$, soit $\dot\theta_2 = -\dot\theta_1$. Alors $\vec{V}(P,2/R_0) = L\dot\theta_1\vec{y_1}$, de norme $L\lvert\Omega_{1/0}\rvert$. L'exigence 003 (vitesse ≤ 20 mm/s = 0,02 m/s) donne :

$$
L\,\lvert\Omega_{1/0}\rvert \le 0{,}02\ \text{m/s}
$$

$$
\boxed{\lvert\Omega_{1/0}\rvert_{\max} = \frac{0{,}02}{0{,}5} = 0{,}04\ \text{rad/s}}
$$

> [!METHODE]
> Dès qu'un solide doit se déplacer « en translation », penser d'abord à annuler sa vitesse de rotation (condition sur les dérivées des angles), puis la vitesse de translation est celle d'un point quelconque du solide.

#### Compléments de cours — Partie II (cinématique)

**Dérivation dans un référentiel fixe.** Si $\vec{u}(\theta)$ est un vecteur unitaire d'une base tournante, $\frac{d\vec{u}}{dt}\Big|_{R_0} = \dot\theta\,\vec{v}$ avec $\vec{v}$ unitaire orthogonal. C'est ce qui produit les termes en $\dot\theta\vec{y}$.

**Translation.** Solide en translation ⟺ $\vec{\Omega}(S/R_0) = \vec{0}$ ⟺ tous les points de S ont le même vecteur vitesse à chaque instant. Une translation circulaire est le cas où ce vecteur vitesse commun décrit un cercle (mouvement circulaire de translation).

## Partie III — Validation de la capacité statique du système de déploiement

Cette partie calcule le couple que le moto-réducteur M01 doit exercer pour tenir le bras en équilibre dans la position la plus défavorable. **Rappel de cours** : en statique, le théorème du moment statique en un point O d'un axe (O, z) dit que la somme des moments en O des actions extérieures, projetée sur z, est nulle ; le moment du poids en G vaut $\overrightarrow{OG}\wedge m\vec{g}$ ; un réducteur de rapport λ multiplie le couple par λ (rendement 1).

### Q6
> [!INDICATION]
> Isoler Σ = {1, 2, S} (le couple de M02 est alors intérieur et disparaît). Appliquer le théorème du moment statique en O selon z0. Exprimer les bras de levier avec cosθ1 et cos(θ1+θ2) (g = −g y0, donc y0 est vertical ascendant).

> [!INDICATION]
> La position la plus défavorable maximise la valeur absolue du couple : tous les cosinus valent 1 (bras horizontal, θ1 = θ2 = 0). Ne pas oublier la sphère S (OGS = L x1 + L x2 − R y0 ; le terme en −R y0 ne crée pas de moment).

#### Solution
**Système isolé** : Σ = {1, 2, S}. **Théorème** : moment statique en O autour de (O, z0). Poids de 1 en G1 ($\overrightarrow{OG_1}=\frac{L}{2}\vec{x_1}$), de 2 en G2 ($\overrightarrow{OG_2}=L\vec{x_1}+\frac{L}{2}\vec{x_2}$), de S en GS ($\overrightarrow{OG_S}=L\vec{x_1}+L\vec{x_2}-R\vec{y_0}$), couple $C_{01}\vec{z_0}$ de M01. Avec $\vec{x_1}\wedge\vec{y_0}=\cos\theta_1\vec{z_0}$ et $\vec{x_2}\wedge\vec{y_0}=\cos(\theta_1+\theta_2)\vec{z_0}$ :

$$
C_{01} = gL\left[\left(\frac{m_1}{2}+m_2+m_S\right)\cos\theta_1 + \left(\frac{m_2}{2}+m_S\right)\cos(\theta_1+\theta_2)\right]
$$

Maximum à $\theta_1 = \theta_2 = 0$ (bras horizontal tendu) :

$$
\boxed{C_{01\max} = gL\left(\frac{m_1}{2}+\frac{3m_2}{2}+2m_S\right) = 9{,}81 \times 0{,}5 \times 3{,}104 \approx 15{,}2\ \text{N·m}}
$$

> [!PIEGE]
> Ne pas isoler le bras 1 seul : le couple de M02 est alors une inconnue supplémentaire. Isoler l'ensemble {1, 2, S} rend M02 intérieur. Ne pas oublier la sphère (mS = 1,2 kg, le terme prépondérant).

### Q7
> [!INDICATION]
> Le réducteur de rapport λ = 82 est entre le moteur et le bras : le couple côté bras vaut λ fois le couple moteur (rendement 1). Diviser le couple maximal par λ.

#### Solution
$C_{01} = \lambda C_{m1}$, donc :

$$
\boxed{C_{m1\min} = \frac{C_{01\max}}{\lambda} = \frac{15{,}2}{82} \approx 0{,}186\ \text{N·m}}
$$

#### Compléments de cours — Partie III (statique)

**Moment d'une force en un point.** $\vec{M}_O(\vec{F}) = \overrightarrow{OA}\wedge\vec{F}$ (A point d'application). Pour un poids $\vec{P} = m\vec{g}$ appliqué en G : $\vec{M}_O = \overrightarrow{OG}\wedge m\vec{g}$.

**Théorème du moment statique.** Solide en équilibre ⟺ résultante des forces nulle et moment en tout point nul ; sur un axe fixe (O, z) avec liaison pivot parfaite, la composante selon z des moments extérieurs équilibre le couple moteur.

**Réducteur.** Le rapport de réduction λ = 82 signifie $\omega_{bras} = \omega_{moteur}/82$ ; en négligeant les pertes (puissance conservée), $C_{bras}\,\omega_{bras} = C_{moteur}\,\omega_{moteur}$, donc $C_{bras} = \lambda\,C_{moteur}$ : le couple est multiplié par λ, la vitesse divisée par λ.

## Partie IV — Validation des capacités dynamiques du système de déploiement

Cette partie construit le modèle dynamique de l'ensemble Σ autour de l'axe (O, z0) : matrice d'inertie du bras 1, moments d'inertie par Huygens, puis théorème du moment cinétique avec M02 arrêté. **Rappel de cours** : un plan de symétrie matérielle annule les produits d'inertie correspondants ; théorème de Huygens $K_O = K_G + m\,d^2$ pour des axes parallèles distants de d ; théorème du moment cinétique sur axe fixe (O, z) : $\frac{d\sigma_z}{dt} = M_z^{ext}$, avec $\sigma_z = K_{O}\dot\theta$.

### Q8
> [!INDICATION]
> Un plan de symétrie (x1, G1, y1) annule les produits d'inertie contenant z (I_xz et I_yz) ; le plan (y1, G1, z1) annule ceux contenant x (I_xy et I_xz). Au total, tous les produits d'inertie sont nuls.

#### Solution
Si le plan $(\vec{x_1},G_1,\vec{y_1})$ est plan de symétrie, tout élément de masse en (x, y, z) a son symétrique en (x, y, −z), d'où $I_{xz} = I_{yz} = 0$. Si $(\vec{y_1},G_1,\vec{z_1})$ est aussi plan de symétrie, $I_{xy} = I_{xz} = 0$. Donc :

$$
J(G_1,1) = \begin{pmatrix} I_1 & 0 & 0 \\ 0 & J_1 & 0 \\ 0 & 0 & K_1 \end{pmatrix}_{R_1}
$$

### Q9
> [!INDICATION]
> Appliquer Huygens entre l'axe (G1, z1) et l'axe parallèle (O, z0) ; la distance entre axes vaut OG1 = L/2.

#### Solution
$$
\boxed{K_{O1} = K_1 + m_1\left(\frac{L}{2}\right)^2 = K_1 + \frac{m_1L^2}{4}}
$$

### Q10
> [!INDICATION]
> Les moments d'inertie s'additionnent pour les solides d'un même ensemble tournant autour du même axe : KOΣ = KO1 + KO2 + KOS, avec KO1 de Q9 (KO2 et KOS sont des notations de l'énoncé).

#### Solution
$$
\boxed{K_{O\Sigma} = K_{O1} + K_{O2} + K_{OS} = K_1 + \frac{m_1L^2}{4} + K_{O2} + K_{OS}}
$$

### Q11
> [!INDICATION]
> Isoler Σ = {1,2,S} et appliquer le théorème du moment cinétique en O selon z0. Avec θ2 = 0 constant (M02 arrêté), Σ tourne rigide autour de O à la vitesse θ̇1 : σz = KOΣ θ̇1. Reprendre le moment de la pesanteur de la partie III (avec θ2 = 0).

#### Solution
**Système isolé** : Σ. **Théorème** : moment cinétique en O, axe fixe (O, z0) :

$$
K_{O\Sigma}\,\ddot{\theta}_1 = C_{01} - gL\left[\left(\frac{m_1}{2}+m_2+m_S\right)\cos\theta_1 + \left(\frac{m_2}{2}+m_S\right)\cos\theta_1\right]
$$

$$
\boxed{C_{01} = K_{O\Sigma}\,\ddot{\theta}_1 + gL\left(\frac{m_1}{2}+\frac{3m_2}{2}+2m_S\right)\cos\theta_1}
$$

### Q12
> [!INDICATION]
> Négliger KOΣ devant le terme de pesanteur, puis linéariser au voisinage de la position la plus défavorable (θ1 ≈ 0, cosθ1 ≈ 1).

#### Solution
$$
\boxed{C_{01} \approx gL\left(\frac{m_1}{2}+\frac{3m_2}{2}+2m_S\right)\cos\theta_1 \approx 15{,}2\ \text{N·m}\ \text{au voisinage de } \theta_1 = 0}
$$

> [!METHODE]
> En dynamique de rotation autour d'un axe fixe, le réflexe est : isoler le système entier (pour éliminer les couples internes), écrire σz = K_O θ̇, puis TMC : K_O θ̈ = somme des moments extérieurs selon z.

#### Compléments de cours — Partie IV (dynamique du solide)

**Matrice d'inertie et symétries.** $I_{xy} = \sum m\,x\,y$, etc. ; un plan de symétrie perpendiculaire à une direction annule les deux produits d'inertie contenant cette direction. Deux plans de symétrie orthogonaux ⇒ matrice diagonale dans la base associée.

**Théorème de Huygens (Steiner).** $K_O = K_G + m\,d^2$ où d est la distance entre l'axe passant par G et l'axe parallèle passant par O.

**Théorème du moment cinétique sur axe fixe.** Pour un solide S tournant autour de (O, z) fixe : $\frac{d}{dt}\big(\vec{\sigma}(O,S/R_0)\cdot\vec{z}\big) = \vec{M}_O^{ext}\cdot\vec{z}$, avec $\vec{\sigma}(O,S/R_0)\cdot\vec{z} = K_{O,z}\,\dot\theta$. Les couples intérieurs à un système isolé ne comptent pas.

## Partie V — Validation du positionnement du module SEIS

Cette partie étudie un des trois vérins électriques des pieds : chaîne réducteur (r = 0,01, ηr = 0,95) + vis-écrou (pas pvis = 12 mm, ηv = 0,96) + MCC (R = 1 Ω, L = 20 µH, J = 4×10⁻⁵ kg·m², f = 0,002 N·m·s/rad, Kc = Ke = 0,35), hacheur (KH = 1,163), capteur (Kcapt = 588 imp/m), masse M = 1 kg. **Rappel de cours** : bilan de puissance d'une chaîne avec rendements (Cr·ωm = F·V/(ηvηr)) ; équations de la MCC (u = e + Ri + L di/dt, e = Keω, Cm = Kc i) ; en Laplace avec CI nulles, chaque équation devient un bloc (somme, 1/(R+Lp), gains) ; FTBO = produit chaîne directe × retour ; l'adaptateur de consigne, hors boucle, a le même gain que le capteur ; classe = nombre d'intégrateurs purs de la FTBO (erreur statique nulle en position si classe ≥ 1) ; Bode : pente −20 dB/déc par intégrateur, cassure à 1/τ, marge de phase lue à ωc (0 dB).

### Q13
> [!INDICATION]
> Isoler l'écrou et appliquer le principe fondamental de la statique : deux forces s'y appliquent (poids P = −Mg vertical, effort F de la vis selon la tige).

#### Solution
**Système isolé** : l'écrou. **Principe** : PFS (résultante nulle). $\vec{F} + \vec{P} = \vec{0}$ avec $P = Mg$, donc :

$$
\boxed{F = Mg = 9{,}81\ \text{N}}
$$

### Q14
> [!INDICATION]
> Bilan de puissance : Cr·ωm = F·V/(ηv·ηr), avec la liaison vis-écrou V = (pvis/2π)·ωvis et ωvis = r·ωm. Exprimer Cr, puis calculer.

#### Solution
$V = \frac{p_{vis}}{2\pi}\omega_{vis} = \frac{p_{vis}\,r}{2\pi}\omega_m$, d'où :

$$
C_r\,\omega_m = \frac{Mg\,p_{vis}\,r\,\omega_m}{2\pi\,\eta_v\,\eta_r}
$$

$$
\boxed{C_r(t) = \frac{M\,g\,p_{vis}\,r}{2\pi\,\eta_v\,\eta_r} = \frac{9{,}81 \times 0{,}012 \times 0{,}01}{2\pi \times 0{,}96 \times 0{,}95} \approx 2{,}05\times10^{-4}\ \text{N·m}}
$$

### Q15
> [!INDICATION]
> Transformer les trois équations de la MCC (CI nulles) : la première donne un comparateur U − E puis le bloc 1/(R+Lp) ; e = Ke·Ω est un retour ; Cm = Kc·I est un bloc de gain Kc.

#### Solution
$\varepsilon(p) = U(p) - E(p)$ ; $I(p) = \dfrac{\varepsilon(p)}{R+Lp}$ ; $E(p) = K_e\Omega(p)$ ; $C_m(p) = K_c I(p)$. Schéma (DR1) :

```text
          E(p) = Ke·Ω(p)
            |  (entrée -)
            v
U(p) --> (S) --> ε(p) --> [1/(R+Lp)] --> I(p) --> [Kc] --> Cm(p)
```

### Q16
> [!INDICATION]
> Appliquer le PFD au rotor autour de son axe : J dω/dt = Cm − Cr − fω. En Laplace, cela donne le comparateur (Cm − Cr) suivi du bloc 1/(Jp+f).

#### Solution
$$
(Jp+f)\,\Omega(p) = C_m(p) - C_r(p)
$$

```text
Cm(p) --> (S) --> [1/(Jp+f)] --> Ω(p)
            ^  (entrée -)
          Cr(p)
```

### Q17
> [!INDICATION]
> Avec Cr = 0, enchaîner les blocs : chaîne directe Kc/((R+Lp)(Jp+f)) rebouclée par Ke (retour). Mettre sous forme canonique du 2nd ordre et identifier G, ω0, ξ. Calculer les valeurs numériques.

#### Solution
$$
F_{m1}(p) = \frac{K_c}{(R+Lp)(Jp+f)+K_eK_c} = \frac{G}{1+\frac{2\xi}{\omega_0}p+\frac{p^2}{\omega_0^2}}
$$

$$
G = \frac{K_c}{Rf+K_eK_c}
$$

$$
\omega_0 = \sqrt{\frac{Rf+K_eK_c}{LJ}}
$$

$$
\xi = \frac{RJ+Lf}{2\sqrt{LJ(Rf+K_eK_c)}}
$$

$$
\boxed{F_{m1}(p) \approx \frac{2{,}81}{1+3{,}22\times10^{-4}p+6{,}43\times10^{-9}p^2}}
$$

avec $\omega_0 \approx 1{,}25\times10^4$ rad/s et $\xi \approx 2$.

### Q18
> [!INDICATION]
> Sur le DR2 (échelon 12 V), les repères cotés « 5 rad/s » et « 0,6 ms » donnent la valeur d'une division verticale et d'une division horizontale. Compter les divisions pour la valeur finale de ω, puis F0 = valeur finale/12 ; T0 est l'instant où ω atteint 63 % de sa valeur finale. Justifier l'ordre 1 par l'allure de la courbe (tangente à l'origine non nulle, pas de dépassement), et l'hypothèse simplificatrice par la séparation des constantes de temps (L/R = 20 µs, très inférieure à la constante de temps mécanique).

#### Solution
Tangente à l'origine non nulle, pas de dépassement, asymptote horizontale : **1er ordre**. Échelles : une division vaut 5 rad/s verticalement et 0,6 ms horizontalement. La vitesse monte d'environ 6,5 divisions, soit $\omega_\infty \approx 32$ rad/s :

$$
F_0 = \frac{\omega_\infty}{12} \approx \frac{32}{12} \approx 2{,}7\ (\text{rad/s})/\text{V}
$$

Le point à 63 % (environ 20 rad/s) est atteint moins d'une demi-division après l'échelon : $T_0$ vaut au plus 0,3 ms environ. L'énoncé retient $T_0 = 0{,}28$ ms dans la FTBO donnée après Q20 :

$$
\boxed{F_{m2}(p) = \frac{F_0}{1+T_0p} \approx \frac{2{,}7}{1+2{,}8\times10^{-4}p}}
$$

**Hypothèse simplificatrice** : $L\frac{di}{dt}\approx 0$ (inductance négligeable : $\tau_e = L/R = 20$ µs, très inférieure à la constante de temps mécanique ; le pôle électrique, rapide, est négligeable devant le pôle mécanique). Avec $L = 0$, $F_{m1}$ devient un 1er ordre de gain $\frac{K_c}{Rf+K_eK_c} \approx 2{,}81$ (rad/s)/V et de constante de temps $\frac{RJ}{Rf+K_eK_c} \approx 0{,}32$ ms, du même ordre que les valeurs relevées.

> [!PIEGE]
> Les repères cotés « 5 rad/s » et « 0,6 ms » du DR2 sont des échelles (une division), pas la valeur finale ni un temps caractéristique de la réponse. Ne pas confondre non plus la constante de temps (63 %), le temps de réponse à 5 % (3 T0) et le temps de montée 10–90 % (2,2 T0).

### Q19
> [!INDICATION]
> M(p) relie V (m/s) à D (m) : c'est une intégration. Kred relie Ω (rad/s) à V (m/s) via le pas de vis et le rapport r : Kred = r·pvis/(2π). Kadapt est hors de la boucle : écrire l'écart ε = Kadapt·Dc − Kcapt·D et exiger qu'il soit nul quand D = Dc.

#### Solution
$$
\boxed{M(p) = \frac{D(p)}{V(p)} = \frac{1}{p}}
$$

$$
K_{red} = \frac{r\,p_{vis}}{2\pi} \approx 1{,}91\times10^{-5}\ \text{m/rad}
$$

L'écart vaut $\varepsilon(p) = K_{adapt}D_c(p) - K_{capt}D(p)$ ; il doit être nul quand la position atteint la consigne ($D = D_c$) :

$$
\boxed{K_{adapt} = K_{capt} = 588\ \text{impulsions/m}}
$$

Alors $\varepsilon(p) = K_{capt}\,[D_c(p) - D(p)]$ est l'image de l'erreur de position.

### Q20
> [!INDICATION]
> Écrire GBO comme le produit des blocs de la boucle, de ε à la sortie du capteur (Kadapt n'en fait pas partie), la mettre sous la forme K/(p(1+τp)) et compter les intégrateurs purs (les p en facteur au dénominateur). La classe donne la précision : erreur statique de position nulle si classe ≥ 1.

#### Solution
$$
GBO(p) = K_H\,\frac{F_0}{1+T_0p}\,K_{red}\,\frac{1}{p}\,K_{capt}
$$

$$
\boxed{GBO(p) = \frac{K_{BO}}{p(1+T_0p)}}
$$

avec $K_{BO} = K_HF_0K_{red}K_{capt}$ (en $\text{s}^{-1}$). L'énoncé donne ensuite $K_{BO} = 0{,}0112\ \text{s}^{-1}$ et $T_0 = 2{,}8\times10^{-4}$ s. Comme $K_{red}K_{capt} \approx 0{,}0112$, cela revient à $K_HF_0 \approx 1$ ; avec $F_0 \approx 2{,}7$ lu au DR2, on trouverait environ $0{,}035\ \text{s}^{-1}$. On garde la valeur de l'énoncé pour la suite.

**Classe 1** (et $K_{adapt} = K_{capt}$) → **erreur statique nulle en position** (exigence 005 satisfaite).

### Q21
> [!INDICATION]
> Tracer le Bode de GBO sur le DR3 : gain 20log10(0,0112/ω) en −20 dB/déc, cassure à 1/τ ≈ 3571 rad/s, phase de −90° vers −180°. Lire ωc à 0 dB (ωc ≪ 1/τ donc ωc ≈ 0,0112 rad/s), puis la phase à ωc pour la marge. Comparer à 70° (exigence 006).

#### Solution
Tracé : asymptote de pente −20 dB/déc passant par −39 dB à 1 rad/s ($20\log_{10}0{,}0112$), puis pente −40 dB/déc après la cassure à 3571 rad/s, où le gain asymptotique vaut environ −110 dB ; la courbe réelle y passe 3 dB sous les asymptotes et la phase, qui va de −90° à −180°, y vaut −135°.

$$
\omega_c \approx 0{,}0112\ \text{rad/s}
$$

$$
\Delta\varphi = 180° - 90° - \arctan(\tau\omega_c) \approx 90°
$$

$$
\boxed{\Delta\varphi \approx 90° > 70°}
$$

Exigence 006 validée.

(marge de gain infinie, la phase n'atteint pas −180°).

### Q22
> [!INDICATION]
> GBF = GBO/(1+GBO), car Kadapt = Kcapt (retour unitaire équivalent). Mettre sous forme canonique du 2nd ordre, identifier ω0 et ξ, puis appliquer la formule tr5% ≈ 6ξ/ω0 valable pour ξ > 1/√2. Conclure sur l'exigence 004 (tr5% < 5 s).

#### Solution
$$
GBF(p) = \frac{0{,}0112}{0{,}00028p^2+p+0{,}0112} = \frac{1}{1+89{,}3p+0{,}025p^2}
$$

$$
\omega_0 = \sqrt{40} \approx 6{,}32\ \text{rad/s}
$$

$$
\xi \approx 282
$$

$$
\boxed{t_{r5\%} \approx \frac{6\xi}{\omega_0} \approx 268\ \text{s}}
$$

**Exigence 004 non respectée** avec C0 = 1.

### Q23
> [!INDICATION]
> Avec C0 = KD, la marge de phase de 70° correspond à une phase de −110° à ωc : arctan(0,00028 ωc) = 20°, d'où ωc. La condition |GBO_KD(jωc)| = 1 donne KD1. Sur le DR3, cela se lit graphiquement (ωc lu où la phase vaut −110°, puis KD1 = gain à ajouter pour amener le 0 dB en ce point).

#### Solution
$$
\omega_c = \frac{\tan20°}{0{,}00028} \approx 1300\ \text{rad/s}
$$

$$
\boxed{K_{D1} = \frac{\omega_c\sqrt{1+(0{,}00028\omega_c)^2}}{0{,}0112} \approx 1{,}2\times10^{5}}
$$

Une marge supérieure à 70° impose donc $K_D \le 1{,}2\times10^5$ ; la figure 13 utilise $K_{D1} = 220\,000$, valeur plus forte (voir Q25). **Peu réaliste** : gain ~10⁵ → saturation du hacheur, dépassements, sensibilité au bruit.

### Q24
> [!INDICATION]
> À partir de GBF = 1/((0,025/KD)p² + (89/KD)p + 1), exprimer ω0 et ξ en fonction de KD, puis tr5% ≈ 6ξ/ω0 (ξ > 1/√2) en fonction de KD seulement. Imposer tr5% = 5 s. Vérifier la condition ξ > 1.

#### Solution
$\omega_0 = \sqrt{40K_D}$, $\xi = 281/\sqrt{K_D}$ (ξ > 1 tant que $K_D < 79\,200$), d'où :

$$
t_{r5\%} \approx \frac{6\xi}{\omega_0} \approx \frac{267}{K_D}
$$

$$
\boxed{K_{D2} = \frac{267}{5} \approx 53}
$$

(vérification : $\xi = 281/\sqrt{53} \approx 39 > 1$, conforme à l'imposé).

### Q25
> [!INDICATION]
> Comparer les deux courbes de la figure 13 (échelon de 10 cm) : vitesse (tr5%), dépassement, et réalisme du gain. Retenir le correcteur qui respecte 004 (tr5% < 5 s) et 006 (pas de dépassement, marge > 70°) avec un gain réaliste.

#### Solution
- $K_{D1} = 220\,000$ : réponse très rapide (tr5% de l'ordre de 2 ms, exigence 004 satisfaite), sans erreur statique, mais **dépassement d'environ 10 %** bien visible (maximum proche de 0,11 m) : exigence 006 non respectée. Ce gain dépasse la valeur de Q23 : il ne laisse qu'environ 59° de marge de phase (ξ ≈ 0,6). Il est en outre irréaliste (saturation du hacheur) ;
- $K_{D2} = 53$ : réponse lente et apériodique, sans dépassement (ξ > 1), 95 % de la consigne atteints vers 5 s (exigence 004 à la limite), marge de phase ≈ 90° (exigence 006 satisfaite).

**Correcteur retenu : $K_{D2} = 53$** — gain réaliste, stabilité et précision assurées (classe 1 → erreur statique nulle, exigence 005), rapidité conforme à l'imposé.

#### Compléments de cours — Partie V (asservissement du vérin)

**Machine à courant continu.** $u = e + Ri + L\frac{di}{dt}$ ; $e = K_e\omega$ ; $C_m = K_c i$ ; PFD rotor : $J\frac{d\omega}{dt} = C_m - C_r - f\omega$. En Laplace (CI nulles), chaque équation se traduit en blocs : comparateur, $\frac{1}{R+Lp}$, gains $K_e$, $K_c$, $\frac{1}{Jp+f}$.

**Fonctions de transfert.** FTBO = (chaîne directe) × (retour) ; FTBF = FTBO/(1+FTBO). Forme canonique du 2nd ordre : $\frac{G}{1+\frac{2\xi}{\omega_0}p+\frac{p^2}{\omega_0^2}}$ ; du 1er ordre : $\frac{K}{1+\tau p}$ (temps de montée 10–90 % = 2,2τ ; tr5 % = 3τ).

**Précision et classe.** Classe = nombre d'intégrateurs purs de la FTBO. Classe ≥ 1 ⇒ erreur statique nulle en position (échelon de consigne).

**Stabilité (marges).** Sur le Bode de la FTBO : marge de phase $\Delta\varphi = 180° + \arg FTBO(j\omega_c)$ où $\omega_c$ est la pulsation de coupure à 0 dB ; marge de gain à la pulsation où la phase vaut −180°. Exigence 006 : $\Delta\varphi > 70°$.

**Temps de réponse à 5 %.** Pour un 2nd ordre : si $\xi < \frac{1}{\sqrt{2}}$, $t_{r5\%} \approx \frac{3}{\xi\omega_0}$ ; si $\xi > \frac{1}{\sqrt{2}}$, $t_{r5\%} \approx \frac{6\xi}{\omega_0}$ (formules (4) de l'énoncé). Avec un correcteur proportionnel $K_D$ (Q24), la FTBF vaut $\frac{1}{\frac{0{,}025}{K_D}p^2+\frac{89}{K_D}p+1}$, d'où $\omega_0 = \sqrt{40K_D}$, $\xi = 281/\sqrt{K_D}$ et $t_{r5\%} \approx 267/K_D$ : augmenter $K_D$ accélère mais diminue ξ (risque de dépassement).

## Partie VI — Analyse de la loi de commande (informatique pour tous)

Cette partie écrit les fonctions Python/Arduino qui génèrent la consigne rapide/lente de chaque vérin et lisent le capteur à ultrasons. **Rappel de cours** : `pinMode(pin, OUTPUT/INPUT)` configure une broche ; `digitalWrite(pin, HIGH/LOW)` écrit un niveau ; `digitalRead(pin)` lit un niveau ; `time.sleep(d)` attend d secondes ; `time.time()` renvoie l'heure en secondes (float). Principe du capteur à ultrasons : impulsion ≥ 10 µs sur Trig → 8 salves à 40 kHz → Echo haut pendant une durée tc proportionnelle à la distance ; distance [cm] = tc [s] × 17150 (car 343 m/s / 2 = 17150 cm/s).

### Q26
> [!INDICATION]
> Les deux arguments sont en cm ; 10 mm = 1 cm. L'écart tige–sol vaut distance − distance_verin. Retourner la variable globale rapide ou lente selon le test.

#### Solution
```python
def consigne(distance, distance_verin):
    ecart = distance - distance_verin   # écart tige du vérin - sol, en cm
    if ecart > 1.0:                     # 10 mm = 1 cm
        return rapide
    else:
        return lente
```

### Q27
> [!INDICATION]
> Capteur 1 : Trig sur la broche 2 (sortie de la carte), Echo sur la broche 4 (entrée). Initialiser avec pinMode, et mettre la sortie Trig à LOW avec digitalWrite.

#### Solution
```python
def setup():
    pinMode(2, OUTPUT)     # broche 2 : Trig du capteur 1, en sortie
    pinMode(4, INPUT)      # broche 4 : Echo du capteur 1, en entrée
    digitalWrite(2, LOW)   # niveau bas sur la sortie Trig au repos
```

### Q28
> [!INDICATION]
> Impulsion de 20 µs : digitalWrite(S, HIGH), attendre 20e-6 s avec time.sleep, puis digitalWrite(S, LOW).

#### Solution
```python
def impulsion(S):
    digitalWrite(S, HIGH)
    time.sleep(20e-6)      # 20 µs
    digitalWrite(S, LOW)
```

### Q29
> [!INDICATION]
> Lire le code DR4 ligne à ligne : la première boucle mémorise l'instant du front montant de Echo (dernier instant où le signal vaut 0), la seconde l'instant du front descendant ; la différence est la durée tc du niveau haut. Le coefficient 17150 = 34300/2 (aller-retour). E désigne la broche Echo du capteur 1.

#### Solution
- boucle `while (digitalRead(E) == 0): pulse_start = time.time()` : attend le front montant ; `pulse_start` = instant du front montant (dernier instant à 0) ;
- boucle `while (digitalRead(E) == 1): pulse_end = time.time()` : attend le front descendant ; `pulse_end` = instant du front descendant ;
- `pulse_duration = pulse_end - pulse_start` = durée $t_c$ du niveau haut de Echo ;
- `distance = pulse_duration * 17150` : distance en cm (17150 = 34 300/2, vitesse du son 343 m/s, aller-retour).

**E = 4** (broche Echo du capteur 1).

### Q30
> [!INDICATION]
> Enchaîner impulsion sur la broche Trig (2) et calcul_distance sur la broche Echo (4) ; la valeur retournée est en cm. Type de mes : float (time.time() est un float).

#### Solution
```python
def mesure():
    impulsion(2)               # déclenchement sur Trig (broche 2)
    mes = calcul_distance(4)   # lecture sur Echo (broche 4)
    return mes                 # distance en cm
```

`mes` est de type **float**.

#### Compléments de cours — Partie VI (Arduino et capteur à ultrasons)

**Broches et niveaux.** `pinMode(pin, INPUT/OUTPUT)` ; `digitalWrite(pin, HIGH/LOW)` (5 V / 0 V) ; `digitalRead(pin)` renvoie 1 (HIGH) ou 0 (LOW). **Temporisation.** `time.sleep(d)` en secondes (float accepté) ; `time.time()` en secondes depuis l'epoch (float).

**Capteur à ultrasons (type HC-SR04).** Déclenchement par impulsion ≥ 10 µs sur Trig ; émission de 8 salves à 40 kHz ; Echo passe à HIGH pendant $t_c$ proportionnelle à la distance aller-retour : $d = \frac{c\,t_c}{2}$, soit en cm avec c = 343 m/s : $d[\text{cm}] = 17150\,t_c[\text{s}]$. Mesure par fronts : on date le front montant et le front descendant de Echo.

## Partie VII — Exploitation de la base de données du système de mesure (informatique pour tous)

Cette partie interroge en SQL les trois tables du module SEIS (Sismique : Mesure, Date, Température ; LargeBande : Id_LB, Date, MLBx/y/z ; CourteBande : Id_CB, Date, MCBx/y/z). **Rappel de cours** : une clé primaire identifie de façon unique chaque ligne d'une table ; `SELECT ... FROM ... WHERE ... ORDER BY champ` trie le résultat ; une jointure `JOIN ... ON` apparie les lignes de deux tables sur un champ commun (ici Date).

### Q31
> [!INDICATION]
> Dans chaque table, le champ « numéro de la mesure » (Mesure, Id_LB, Id_CB) identifie chaque ligne de façon unique.

#### Solution
- Sismique : clé primaire **Mesure** ;
- LargeBande : clé primaire **Id_LB** ;
- CourteBande : clé primaire **Id_CB**.

### Q32
> [!INDICATION]
> Trier la table CourteBande par MCBx croissant et n'afficher que le champ Date. Lire les valeurs de MCBx dans le tableau (0,0014 ; 0,1525 ; 0,2805 ; 0,5824).

#### Solution
`SELECT Date FROM CourteBande ORDER BY MCBx` → ordre des mesures 0004, 0001, 0002, 0003 :

| Date |
|---|
| 18.02.2019_09H52 |
| 15.02.2019_04H02 |
| 16.02.2019_15H15 |
| 16.02.2019_22H47 |

### Q33
> [!INDICATION]
> Sélectionner MCBz avec un filtre WHERE MCBz > 0,2, et trier par date croissante avec ORDER BY Date.

#### Solution
```sql
SELECT MCBz FROM CourteBande WHERE MCBz > 0.2 ORDER BY Date;
```

Résultat : **0,8845** (16.02.2019_15H15) puis **0,8250** (18.02.2019_09H52).

### Q34
> [!INDICATION]
> Les champs MLB* sont dans LargeBande, la température dans Sismique : il faut une jointure sur le champ commun Date, puis un filtre WHERE Température > −30.

#### Solution
```sql
SELECT MLBx, MLBy, MLBz
FROM LargeBande L JOIN Sismique S ON L.Date = S.Date
WHERE S.Température > -30;
```

Résultat (seule la date 15.02.2019_04H02, à −22 °C, passe le filtre ; −38 °C est exclu) : **0,1480 ; 0,3412 ; 0,1835**.

#### Compléments de cours — Partie VII (SQL)

**Clé primaire.** Champ (ou groupe de champs) dont la valeur identifie chaque ligne de manière unique. **SELECT / WHERE / ORDER BY.** `SELECT champs FROM table WHERE condition ORDER BY champ [ASC|DESC]`. **Jointure.** `FROM A JOIN B ON A.champ = B.champ` apparie les lignes partageant la même valeur (ici les mêmes dates de mesure) ; on filtre ensuite avec WHERE sur n'importe quelle table de la jointure.

## Synthèse globale de l'étude

### Q35
> [!INDICATION]
> Relire le diagramme d'exigences (figure 6, texte extrait) : 002 position par deux variables angulaires, 003 vitesse pince ≤ 20 mm/s, 004 tr5% < 5 s, 005 erreur statique nulle, 006 marge de phase > 70°, 007 lois de commande implantables sur microcontrôleur, 008 mesures stockées en BDD. Faire correspondre chaque exigence à la partie qui la valide ; les parties III–IV dimensionnent les actionneurs sans exigence directe du diagramme.

#### Solution
| Partie | 002 | 003 | 004 | 005 | 006 | 007 | 008 |
|---|---|---|---|---|---|---|---|
| I | **validée** (Q3) | | | | | | |
| II | | **validée** (Q5) | | | | | |
| III | — | — | — | — | — | — | — |
| IV | — | — | — | — | — | — | — |
| V | | | **validée** (KD2 = 53) | **validée** (classe 1) | **validée** (marge ≈ 90°) | | |
| VI | | | | | | **validée** (Q26–Q30) | |
| VII | | | | | | | **validée** (Q31–Q34) |

Parties III–IV : dimensionnement en couple des actionneurs (condition de faisabilité de 002 et 003), pas d'exigence 002–008 directement.

## Bilan

**Méthodes à retenir** :

- Modèle géométrique direct/inverse d'un bras articulé : fermeture vectorielle, projection, inversion par sommation trigonométrique (Partie I ; Q1–Q3) ;
- Cinématique : dérivation d'une position dans R0, translation ⟺ vitesse de rotation nulle (Partie II ; Q4–Q5, $\lvert\Omega_{1/0}\rvert_{\max}=0{,}04$ rad/s) ;
- Statique : isoler le système entier pour éliminer les couples internes, moment statique en O (Partie III ; Q6–Q7, $C_{01\max}\approx 15{,}2$ N·m, $C_{m1\min}\approx 0{,}186$ N·m) ;
- Dynamique : plans de symétrie ⇒ matrice d'inertie diagonale, Huygens, TMC sur axe fixe (Partie IV ; Q8–Q12) ;
- Chaîne d'énergie et MCC : bilan de puissance avec rendements, équations de la MCC, schémas-blocs, FT du 1er/2nd ordre (Partie V ; Q13–Q18) ;
- Asservissement : FTBO/FTBF, classe et précision, Bode et marges, tr5 %, correcteur proportionnel (Partie V ; Q19–Q25 : $K_{adapt}=K_{capt}$, $GBO=\frac{0{,}0112}{p(0{,}00028p+1)}$, marge ≈ 90°, $K_{D2}\approx 53$) ;
- Arduino/ultrasons : pinMode/digitalWrite/digitalRead, time.sleep/time.time, mesure par fronts, ×17150 (Partie VI ; Q26–Q30) ;
- SQL : clés primaires, SELECT/WHERE/ORDER BY, jointure sur Date (Partie VII ; Q31–Q34).

**Pré-requis à revoir** : géométrie vectorielle et trigonométrie (sommation), dérivation des vecteurs tournants, statique (moments) et dynamique du solide (Huygens, TMC), électrocinétique de la MCC, transformée de Laplace et schémas-blocs, diagrammes de Bode et marges de stabilité, bases de Python embarqué et de SQL.

**Questions classiques transposables** : Q1–Q3 (modèle inverse d'un bras 2 axes), Q6–Q7 (couple statique d'un bras, réducteur), Q8–Q12 (inerties et TMC), Q13–Q14 (vis-écrou et rendement), Q15–Q18 (MCC, schémas-blocs, identification), Q19–Q25 (asservissement classe 1, Bode, correcteur P), Q26–Q30 (capteur ultrasons Arduino), Q31–Q34 (SQL de base).

**Lectures graphiques** : F0 et T0 (Q18) sont lus sur le DR2 (une division vaut 5 rad/s verticalement et 0,6 ms horizontalement) ; ωc et KD1 (Q21, Q23) sont calculés puis reportés sur le DR3 ; le commentaire de Q25 s'appuie sur les courbes de la figure 13.
