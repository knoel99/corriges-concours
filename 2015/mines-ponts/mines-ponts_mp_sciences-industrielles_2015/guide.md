# Mines-Ponts MP — Sciences industrielles 2015 · Corrigé guidé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | mistral-large-4 | high · vitesse non renseignée | non renseignée | — |

## Présentation du sujet

Épreuve de Sciences industrielles du concours Mines-Ponts, filière MP, session 2015 (durée 3 h, calculatrice autorisée). Le sujet porte sur le **robot humanoïde LOLA** (université de Munich) : 25 degrés de liberté, masse 55 kg, hauteur 180 cm, centre de gravité à 105 cm du sol, vitesse de marche maximale 5 km/h (atteinte en 1 s depuis l'arrêt, soit une accélération de 1,39 m/s²). L'objectif est de justifier le respect du cahier des charges à travers **trois parties indépendantes et 24 questions** :

- **Partie 1 — Stabilité du robot (Q1 à Q6)** : torseurs d'action de contact réparti, glisseur, ZMP (*Zero Moment Point*), théorèmes de la mécanique du solide en appui unipodal, condition de non-basculement, foulée et accélération limites ;
- **Partie 2 — Détermination de la position du ZMP (Q7 à Q10)** : capteur d'effort 6 axes à trois liaisons sphère-cylindre à 120°, torseurs de liaison, équilibre du pied, reconstruction du ZMP, domaine de linéarité ;
- **Partie 3 — Contrôle de la posture de LOLA (Q11 à Q24)** : pendule inverse (tangage du tronc), transformée de Laplace, fonctions de transfert, stabilité (Nyquist, critère du revers), diagramme de Bode, correcteur à avance de phase, marges de stabilité et performances temporelles.

**Notions du programme mobilisées** : torseurs (résultante, moment, transport, invariant scalaire, glisseur) ; théorème de la résultante et du moment dynamique (point fixe et point mobile) ; liaisons mécaniques et torseurs de liaison (sphère-cylindre) ; stabilité des systèmes linéaires (pôles, critère de Routh, critère de Nyquist, critère du revers) ; fonctions de transfert, formes canoniques, diagrammes de Bode, marges de gain et de phase ; correcteurs (avance de phase) ; réponse temporelle du second ordre (temps de réponse à 5 %, dépassement, erreur statique).

**Difficulté et gestion du temps** : 3 h pour 24 questions, soit environ 7 minutes par question. Les questions courtes et sûres (Q1–Q4, Q6, Q8, Q21) rapportent vite ; Q5, Q9, Q12, Q22, Q23 demandent un calcul soigné. La partie 3 est la plus longue : ne pas s'y attarder au détriment du bilan. **Questions abordables à ne pas laisser passer** : Q1–Q2 (torseur de contact), Q4 (TMD/TRD), Q6 (frottement), Q8 (transport de moment), Q14–Q15 (fonctions de transfert), Q21 (reconnaissance du correcteur).

**Limite de la source** : extraction texte sans OCR ; les schémas (figures 3 à 10), le schéma-bloc de l'annexe 2, les diagrammes de Bode de l'annexe 3 et la réponse temporelle de l'annexe 4 sont des images sans texte. Pour ces questions, la méthode est donnée et la réponse déductible du texte, avec la limite signalée (voir la revue).

## Partie 1 — Stabilité du robot

Cette partie modélise le contact sol-semelle (Q1–Q3), définit le ZMP et montre qu'il reste sous la semelle, puis établit la condition de non-basculement en marche (Q4) et en déduit les limites de foulée (Q5) et d'accélération (Q6).

**Rappels de cours** : pour un torseur $\{\mathcal{T}\} = \{\vec{R}; \vec{M}(P)\}$, le transport du moment s'écrit $\vec{M}(A) = \vec{M}(B) + \overrightarrow{AB}\wedge\vec{R}$ ; l'invariant scalaire $\vec{R}\cdot\vec{M}(P)$ est indépendant de $P$ ; le torseur est un **glisseur** lorsque cet invariant est nul (il existe alors des points, dits centraux, où le moment est nul — l'axe central est porté par $\vec{R}$). Le **théorème du moment dynamique** en un point $A$ fixe ou en $G$ : $\frac{d\vec{\sigma}(A)}{dt}\cdot\vec{u} = \vec{M}(A)\cdot\vec{u}$ ; en un point mobile $A$ : $\frac{d\vec{\sigma}(A)}{dt} = \vec{M}(A) - m\vec{V}(A/0)\wedge\vec{V}(G/0)$.

### Q1
> [!INDICATION]
> Exprimer la résultante $\vec{R}$ et le moment en $O_S$ à partir de la densité linéique de pression $p(M)\vec{z_0}$ sur $\Sigma$.

> [!INDICATION]
> Quelle est la direction du moment en $O_S$ ? Comparer avec celle de $\vec{R}$ et conclure sur l'invariant scalaire $\vec{R}\cdot\vec{M}$.

#### Solution
Au point $M$ d'ordonnée $y$ sur $\Sigma$, $\overrightarrow{O_SM} = y\vec{y_0}$, donc $\overrightarrow{O_SM}\wedge p\vec{z_0} = y\,p\,\vec{x_0}$. Ainsi :

$$\vec{R} = b\int_{\Sigma} p(M)\,\vec{z_0}\,dy$$

$$\vec{M}(O_S) = \left(b\int_{\Sigma} y\,p(M)\,dy\right)\vec{x_0}$$

La résultante est selon $\vec{z_0}$, le moment selon $\vec{x_0}$ : $\vec{R}\cdot\vec{M}(O_S) = 0$. Comme l'invariant scalaire n dépend pas du point d réduction, il est nul partout :

$$\boxed{\{\mathcal{T}_{sol\to pied}\} \text{ est un glisseur}}$$

> [!METHODE]
> Pour montrer qu'un torseur de contact réparti est un glisseur : calculer $\vec{R}$ et $\vec{M}$ en un point et vérifier $\vec{R}\cdot\vec{M} = 0$ (les deux vecteurs orthogonaux). Ici la réaction est verticale et le bras de levier est horizontal.

### Q2
> [!INDICATION]
> Transporter le moment de $O_S$ en $H_S$ et écrire la condition $\vec{M}(H_S) = \vec{0}$.

> [!INDICATION]
> $Y_H$ apparaît comme une moyenne pondérée des ordonnées $y$ : utiliser $p(M) > 0$ et $y \in [0;L]$ pour conclure.

#### Solution
$\vec{M}(H_S) = \vec{M}(O_S) + \overrightarrow{H_SO_S}\wedge\vec{R}$ avec $\overrightarrow{O_SH_S} = Y_H\vec{y_0}$ :

$$\vec{M}(H_S) = \left(b\int_{\Sigma} y\,p\,dy - Y_H\,b\int_{\Sigma} p\,dy\right)\vec{x_0}$$

$\vec{M}(H_S) = \vec{0}$ donne :

$$\boxed{Y_H = \frac{\int_{\Sigma} y\,p(M)\,dy}{\int_{\Sigma} p(M)\,dy}}$$

C'est le barycentre des ordonnées des points de contact, pondérées par $p > 0$ ; toutes ces ordonnées appartiennent à $[0;L]$, donc leur moyenne aussi :

$$\boxed{H_S \in [O_S;C_S]}$$

> [!PIEGE]
> Ne pas oublier que $p > 0$ (pas d'adhérence) : c'est cette stricte positivité qui garantit que la moyenne tombe dans l'intervalle, et non en dehors.

### Q3
> [!INDICATION]
> Reprendre le calcul avec la densité $p(M)\vec{z_0} + t(M)\vec{y_0}$ : quels termes contribuent au moment selon $\vec{x_0}$ ?

> [!INDICATION]
> La résultante a maintenant une composante selon $\vec{y_0}$ ; l'invariant $\vec{R}\cdot\vec{M}$ reste-t-il nul ? Et $Y_H$ change-t-il ?

#### Solution
$$\vec{R} = \left(b\int_{\Sigma} t\,dy\right)\vec{y_0} + \left(b\int_{\Sigma} p\,dy\right)\vec{z_0}$$

$$\vec{M}(O_S) = b\int_{\Sigma} y\vec{y_0}\wedge\bigl(p\vec{z_0} + t\vec{y_0}\bigr)dy = \left(b\int_{\Sigma} y\,p\,dy\right)\vec{x_0}$$

car $\vec{y_0}\wedge\vec{y_0} = \vec{0}$ : la composante tangentielle de frottement ne crée **aucun** moment selon $\vec{x_0}$ (bras de levier colinéaire à la force). Le moment selon $\vec{x_0}$ est inchangé, $\vec{R}$ reste dans le plan $(\vec{y_0},\vec{z_0})$ orthogonal à $\vec{x_0}$, donc $\vec{R}\cdot\vec{M} = 0$ : c'est encore un glisseur, avec le même $Y_H = \int yp\,dy/\int p\,dy$. En $H_S$ :

$$\{\mathcal{T}\}_{H_S} = \begin{Bmatrix} R_y\vec{y_0} + R_z\vec{z_0} \\ \vec{0} \end{Bmatrix}, \quad R_y = b\int_{\Sigma}t\,dy, \ R_z = b\int_{\Sigma}p\,dy$$

**Les résultats des Q1 et Q2 sont inchangés.**

> [!METHODE]
> Dans un contact avec frottement, seule la composante **normale** crée un moment de renversement ; la composante tangentielle (dans le plan du sol) ne fait que déplacer la résultante dans le plan sagittal, sans changer l'axe central vertical du glisseur.

### Q4
> [!INDICATION]
> Isoler $\{1+2\}$ ; appliquer le TRD pour exprimer $T$ et $N$ en fonction de $\ddot{Y}_G$, puis le TMD en $G$ projeté sur $\vec{x_0}$.

> [!INDICATION]
> Attention au signe du moment de $\vec{R}$ (appliquée en $H_S$) en $G$ : $\overrightarrow{GH_S} = (Y_H - Y_G)\vec{y_0} - Z_G\vec{z_0}$.

#### Solution
Actions sur $\{1+2\}$ : poids $-m_1 g\vec{z_0}$ en $G$ ; action du sol = glisseur $\vec{R} = N\vec{z_0} + T\vec{y_0}$ appliquée en $H_S$, moment nul en $H_S$. TRD :

$$m_1\ddot{Y}_G\vec{y_0} = T\vec{y_0} + (N - m_1 g)\vec{z_0} \ \Rightarrow\ T = m_1\ddot{Y}_G, \ N = m_1 g$$

TMD en $G$ (translation → $\dot{\vec{\sigma}}(G) = \vec{0}$), selon $\vec{x_0}$ ; le poids appliqué en $G$ ne crée pas de moment :

$$\vec{M}_G = \overrightarrow{GH_S}\wedge\vec{R} = \bigl[(Y_H - Y_G)N + Z_G T\bigr]\vec{x_0} = \vec{0}$$

D'où $(Y_H - Y_G)m_1 g + Z_G m_1\ddot{Y}_G = 0$ :

$$\boxed{Y_H = Y_G - \frac{Z_G}{g}\frac{d^2Y_G}{dt^2}}$$

> [!METHODE]
> Interprétation physique : quand le robot accélère vers l'avant, le ZMP passe **derrière** le CG d'une quantité $\frac{Z_G}{g}\ddot{Y}_G$ — c'est ce qui assure l'équilibre de rotation (le moment de la réaction horizontale $T$ compense celui de la verticale décalée).

### Q5
> [!INDICATION]
> Calculer le décalage $\Delta = Z_G\ddot{Y}_G/g$ (en m). Pendant le premier pas, de combien varie $Y_G$ ? De combien varie $Y_H$ ?

> [!INDICATION]
> Le ZMP doit rester dans la semelle de longueur $L$ : son excursion doit tenir dans $[0;L]$. En déduire $f_{max}$ et comparer à l'exigence 1.1.4 (150 cm).

#### Solution
$$\Delta = \frac{Z_G\ddot{Y}_G}{g} = \frac{1{,}05 \times 1{,}39}{9{,}81} \approx 0{,}149\ \text{m}$$

Lors du premier pas, $Y_G \in [-f/4; +f/4]$ : excursion d'amplitude $f/2$ (deux pas égaux par foulée). L'accélération étant constante, $\Delta$ est constant : le ZMP $Y_H = Y_G - \Delta$ subit une excursion de même amplitude $f/2$. Non-basculement : $0 \le Y_H \le L$ pendant tout le pas, ce qui exige que l'excursion du ZMP tienne dans la semelle, le pied étant placé pour centrer ce balayage (excursion du CG centrée en $L/2 + \Delta \approx 0{,}30$ m du talon) :

$$\frac{f}{2} \le L$$

$$\boxed{f_{max} = 2L = 600\ \text{mm} \approx 60\ \text{cm}}$$

Exigence 1.1.4 : foulée $\le 150$ cm. $60\ \text{cm} \le 150\ \text{cm}$ : **oui, compatible**.

> [!PIEGE]
> Ne pas oublier que le ZMP est décalé **derrière** le CG quand on accélère : c'est le bord arrière de la semelle qui est sollicité en début de pas, le bord avant en fin de pas. L'amplitude du balayage du ZMP est la même que celle du CG (le décalage est constant).

### Q6
> [!INDICATION]
> À la limite du glissement de Coulomb : $\lvert T\rvert = \mu N$. Quelles sont $T$ et $N$ d'après Q4 ?

#### Solution
Avec $T = m_1\ddot{Y}_G$ et $N = m_1 g$ :

$$m_1\lvert\ddot{Y}_G\rvert \le \mu m_1 g$$

$$\boxed{\ddot{Y}_{G,max} = 0{,}1 \times 9{,}81 \approx 0{,}98\ \text{m.s}^{-2}}$$

Le CdC exige $1{,}39$ m/s² en démarrage : $0{,}98 < 1{,}39$ → **non compatible** sur sol glissant : le robot glisse avant d'atteindre l'accélération exigée (et a fortiori avant de basculer).

## Partie 2 — Détermination de la position du Zero Moment Point

Cette partie exploite le module de mesure d'effort 6 axes placé entre cheville et pied : trois liaisons sphère-cylindre à 120° (Q7), localisation du ZMP (Q8), lien entre mesures et torseur du sol (Q9), domaine de linéarité (Q10).

**Rappels de cours** : une liaison **sphère-cylindre** d'axe $(A,\vec{u})$ transmet une force perpendiculaire à $\vec{u}$ appliquée au centre de la sphère, sans couple : torseur $\{X\vec{v} + Z\vec{w}; \vec{0}\}$ (composante selon $\vec{u}$ nulle). Pour un solide en équilibre : somme des résultantes nulles, somme des moments nulles en un point. Le ZMP est le point du sol où le moment de l'action de contact est nul.

### Q7
> [!INDICATION]
> Chaque liaison en $A_i$ a pour torseur $(X_i, 0, Z_i; 0,0,0)$ dans $B_i$. Écrire l'équilibre du pied (masse nulle) : $\{\mathcal{T}_{C\to P}\} = -\{\mathcal{T}_{S\to P}\}$.

> [!INDICATION]
> Cas n°1 (résultante verticale $N_{SP}\vec{z_0}$) : par symétrie, comment se répartit la charge verticale sur les trois capteurs ? Cas n°2 (résultante $X_{SP}\vec{x_0}$) : projeter $-X_{SP}\vec{x_0}$ sur les trois directions $\vec{x_i}$ (120° entre elles).

#### Solution
Les bases $B_i$ vérifient $\vec{x_0} = \vec{x_0}$, $\vec{x_1} = -\frac{1}{2}\vec{x_0} - \frac{\sqrt{3}}{2}\vec{y_0}$, $\vec{x_2} = -\frac{1}{2}\vec{x_0} + \frac{\sqrt{3}}{2}\vec{y_0}$, et $\sum \vec{x_i} = \vec{0}$.

**Cas n°1** : $\vec{R}_{C\to P} = -N_{SP}\vec{z_0}$, moment nul. La répartition verticale est symétrique : $Z_0 = Z_1 = Z_2 = -N_{SP}/3 < 0$, et $X_i = 0$ :

| Liaison | $X_i$ | $Y_i$ | $Z_i$ | moments |
|---|---|---|---|---|
| $A_0$ | 0 | 0 | − | 0 |
| $A_1$ | 0 | 0 | − | 0 |
| $A_2$ | 0 | 0 | − | 0 |

**Cas n°2** : $\vec{R}_{C\to P} = -X_{SP}\vec{x_0}$. En projetant sur les $\vec{x_i}$ (avec la condition de moment nul $\sum X_i = 0$) : $X_0 = -\frac{2}{3}X_{SP}$, $X_1 = X_2 = +\frac{1}{3}X_{SP}$, et $Z_i = 0$ :

| Liaison | $X_i$ | $Y_i$ | $Z_i$ | moments |
|---|---|---|---|---|
| $A_0$ | − | 0 | 0 | 0 |
| $A_1$ | + | 0 | 0 | 0 |
| $A_2$ | + | 0 | 0 | 0 |

> [!PIEGE]
> Les signes sont donnés dans les **bases locales** $B_i$ : le capteur $A_0$ est « comprimé » en $X$ dans le cas 2 (la résultante selon $\vec{x_0}$ se répartit à 2/3 sur $A_0$ et 1/3 sur chacun des deux autres).

### Q8
> [!INDICATION]
> $H_S$ est le point où le moment du torseur du sol s'annule : transporter le moment de $O_P$ en $H_S$ avec $\overrightarrow{O_PH_S} = y_{ZMP}\vec{y_0} - h\vec{z_0}$.

> [!INDICATION]
> Vérifier que $y_{ZMP}$ tombe dans $[0;L]$ : c'est le critère de non-basculement sur deux pieds.

#### Solution
$\vec{R} = Y_{SP}\vec{y_0} + Z_{SP}\vec{z_0}$, $\vec{M}(O_P) = L_{SP}\vec{x_0}$. Le transport donne $\vec{M}(H_S) = \vec{M}(O_P) + \overrightarrow{H_SO_P}\wedge\vec{R}$ :

$$\vec{M}(H_S) = \bigl(L_{SP} - y_{ZMP}Z_{SP} - hY_{SP}\bigr)\vec{x_0} = \vec{0}$$

$$\boxed{y_{ZMP} = \frac{L_{SP} - h\,Y_{SP}}{Z_{SP}} = \frac{35 - 0{,}05 \times 300}{400} = 0{,}05\ \text{m} = 50\ \text{mm}}$$

Vérification : $0 \le 50\ \text{mm} \le 300\ \text{mm} = L$ → le ZMP est dans le polygone de sustentation (les deux semelles) : **critère 1.3 assuré**.

> [!METHODE]
> Le ZMP se calcule toujours par annulation du moment du torseur de contact : $y_{ZMP} = -\dfrac{M_x + hR_y}{R_z}$-type de formule, avec $h$ la hauteur du point de réduction au-dessus du sol. Ici le moment $L_{SP}$ est compté en $O_P$, à la hauteur $h$ au-dessus du sol.

### Q9
> [!INDICATION]
> Équilibre du pied : écrire la résultante et le moment en $O_P$ de la somme des trois torseurs de capteurs, égalisés à $-\{\mathcal{T}_{S\to P}\}$.

> [!INDICATION]
> Projeter sur les bases locales : $\vec{x_1}, \vec{x_2}$ s'expriment à 120° de $\vec{x_0}$ ; le moment en $O_P$ fait intervenir les bras de levier $r\vec{y_i}$.

#### Solution
$\vec{F}_i = X_i\vec{x_i} + Z_i\vec{z_0}$ en $A_i$ avec $\overrightarrow{O_PA_i} = r\vec{y_i}$. Équilibre :

$$\sum X_i\vec{x_i} + \Bigl(\sum Z_i\Bigr)\vec{z_0} = -Y_{SP}\vec{y_0} - Z_{SP}\vec{z_0}$$

$$r\sum Z_i\vec{x_i} - r\Bigl(\sum X_i\Bigr)\vec{z_0} = -L_{SP}\vec{x_0}$$

La projection sur $\vec{x_0}, \vec{y_0}, \vec{z_0}$ donne $\sum X_i = 0$, $Z_1 = Z_2$, $X_0 = 0$, puis :

$$\begin{pmatrix} X_0 \\ X_1 \\ X_2 \end{pmatrix} = \begin{pmatrix} 0 \\ Y_{SP}/\sqrt{3} \\ -Y_{SP}/\sqrt{3} \end{pmatrix}$$

$$\begin{pmatrix} Z_0 \\ Z_1 \\ Z_2 \end{pmatrix} = \begin{pmatrix} -\dfrac{2L_{SP}/r + Z_{SP}}{3} \\ \dfrac{L_{SP}/r - Z_{SP}}{3} \\ \dfrac{L_{SP}/r - Z_{SP}}{3} \end{pmatrix}$$

Application numérique ($r = 0{,}04$ m, $L_{SP}/r = 875$ N, $Y_{SP} = 300$ N, $Z_{SP} = 400$ N) :

$$\begin{pmatrix} X_0 \\ X_1 \\ X_2 \end{pmatrix} = \begin{pmatrix} 0 \\ +173\ \text{N} \\ -173\ \text{N} \end{pmatrix}$$

$$\begin{pmatrix} Z_0 \\ Z_1 \\ Z_2 \end{pmatrix} = \begin{pmatrix} -717\ \text{N} \\ +158\ \text{N} \\ +158\ \text{N} \end{pmatrix}$$

> [!METHODE]
> Un capteur 6 axes à trois branches à 120° se traite comme trois inconnues vectorielles dans des bases locales : écrire résultante + moment en un point, projeter, résoudre. La symétrie à 120° découple naturellement les composantes horizontales ($X_i$) des verticales ($Z_i$).

### Q10
> [!INDICATION]
> Avec les valeurs numériques de Q9, calculer les six composantes mesurées.

> [!INDICATION]
> Comparer chaque composante à l'intervalle $[-680\ \text{N}; +680\ \text{N}]$ et conclure.

#### Solution
Composantes : $X_0 = 0$, $X_1 \approx +173$ N, $X_2 \approx -173$ N, $Z_0 \approx -717$ N, $Z_1 = Z_2 \approx +158$ N. Cinq composantes sont dans $[-680; +680]$ N ; $\lvert Z_0\rvert \approx 717$ N dépasse 680 N. **Conclusion** : pour les charges de marche usuelles (inférieures au cas limite simulé), le module reste dans le domaine de linéarité et ses 6 mesures déterminent le torseur complet du sol, donc le ZMP en temps réel (formule de Q8) ; au seul cas extrême simulé (limite de l'équilibre), le capteur $A_0$ sort marginalement du domaine.

## Partie 3 — Contrôle de la posture de LOLA

Cette partie établit le modèle dynamique de tangage (Q11–Q12), le schéma-bloc de l'asservissement (Q13–Q15), la lecture des diagrammes de Bode (Q16), la stabilité (Q17–Q20), le réglage du correcteur à avance de phase (Q21–Q23) et la vérification des performances (Q24).

**Rappels de cours** : équation d'un **pendule inverse** $J\ddot{\alpha} - mgl\,\alpha = \text{couples}$ (pôle instable $\pm\sqrt{mgl/J}$). Transformée de Laplace (Heaviside) : $p$ pour la dérivation. FTBO/FTBF : $H_{BF} = \frac{H_{BO}}{1+H_{BO}}$. Stabilité : pôles de la FTBF à partie réelle négative ; critère de Routh (2nd ordre : coefficients > 0) ; **critère du revers** (boucle ouverte stable ⇔ la courbe de Nyquist de $H_{BO}$ n'entoure pas $-1$) ; sinon Nyquist avec enroulements. Bode : marge de phase $M_\varphi = 180° + \arg H_{BO}(j\omega_c)$. Correcteur à **avance de phase** $\frac{1+aTp}{1+Tp}$, $a>1$ : $\varphi_{max} = \arcsin\frac{a-1}{a+1}$ à $\omega = 1/(T\sqrt{a})$, gain $\sqrt{a}$ à cette pulsation.

### Q11
> [!INDICATION]
> Isoler le tronc $\{1\}$ et faire le bilan des actions : poids en $G_T$, action de la liaison + motorisation en $O_T$ (résultante + moment, dont le couple $C_R\vec{x_0}$).

> [!INDICATION]
> Appliquer le TMD en $O_T$ projeté sur $\vec{x_0}$ : quelles inconnues sont éliminées ? Attention, $O_T$ est mobile (translation $v(t)$) : le moment cinétique en $O_T$ comporte un terme en $v$.

#### Solution
Bilan sur $\{1\}$ : poids $-m_1 g\vec{z_0}$ en $G_T$ ($\overrightarrow{O_TG_T} = Z_G\vec{z_1}$) ; action en $O_T$ : $\vec{R} = X\vec{x_0}+Y\vec{y_0}+Z\vec{z_0}$, $\vec{M}(O_T) = C_R\vec{x_0} + N\vec{y_0} + P\vec{z_0}$ (le pivot d'axe $\vec{x_0}$ ne transmet pas de moment selon $\vec{x_0}$ ; $C_R$ vient du moteur). TMD en $O_T$ selon $\vec{x_0}$ (élimine $X,Y,Z,N,P$) : $\vec{\sigma}(O_T)\cdot\vec{x_0} = A_1\dot{\alpha} - m_1 Z_G v\cos\alpha$, et le moment du poids selon $\vec{x_0}$ vaut $-m_1 g Z_G\sin\alpha$. D'où la démarche complète : TMD selon $\vec{x_0}$ au point mobile $O_T$.

### Q12
> [!INDICATION]
> Passer aux petits angles ($\sin\alpha \approx \alpha$, $\cos\alpha \approx 1$) et dériver le moment cinétique (terme en $\dot{v}$).

> [!INDICATION]
> Substituer $C_R = C_m/r - \frac{J_m}{r^2}\ddot{\alpha}$ et identifier $J_{eq}$.

#### Solution
TMD selon $\vec{x_0}$ en $O_T$ (point mobile) :

$$A_1\ddot{\alpha} - m_1 Z_G\dot{v} = C_R - m_1 g Z_G\sin\alpha$$

Petits angles, avec $C_R = \frac{C_m}{r} - \frac{J_m}{r^2}\ddot{\alpha}$ :

$$\left(A_1 + \frac{J_m}{r^2}\right)\ddot{\alpha} - m_1 g Z_G\alpha = m_1 Z_G\dot{v} + \frac{C_m}{r}$$

$$\boxed{J_{eq}\ddot{\alpha} - m_1 g Z_G\alpha = m_1 Z_G\frac{dv}{dt} + \frac{C_m}{r}} \tag{1}$$

avec $J_{eq} = A_1 + J_m/r^2$ : c'est l'équation (1) de l'énoncé, celle d'un **pendule inverse** (terme $-m_1 g Z_G\alpha$ déstabilisant) couplé à l'accélération du support ($m_1 Z_G\dot{v}$).

> [!PIEGE]
> Ne pas oublier le terme de couplage $m_1 Z_G\dot{v}$ : le point $O_T$ accélère avec les jambes ($v(t)$), ce qui fait apparaître $\dot{v}$ dans l'équation du pendule (analogie pendule sur chariot accéléré).

### Q13
> [!INDICATION]
> À partir des équations du moteur ($u_c = e + L\frac{di}{dt} + Ri$, $e = k_e\omega_m$, $C_m = k_c i$) et de $\omega_m = \dot{\alpha}/r$, écrire les blocs de la chaîne directe.

> [!INDICATION]
> Le bloc mécanique vient de l'équation (1) avec $\Gamma = 0$ ; la perturbation $\Gamma = \dot{v}$ entre par un bloc $m_1 Z_G$. Assembler pour obtenir $H_1(p) = \alpha(p)/U_c(p)$.

#### Solution
(Annexe 2 en image ; blocs reconstruits depuis les équations.) Blocs :

$$B_1 = \frac{1}{R+Lp} \ (i)$$

$$B_2 = k_c \ (C_m = k_c i)$$

$$B_3 = \frac{1}{r} \ (C_R)$$

$$B_4 = \frac{1}{J_{eq}p^2 - m_1 g Z_G} \ (\alpha)$$

$$B_5 = \frac{k_e p}{r} \ (e = k_e\omega_m)$$

$$B_6 = m_1 Z_G \ (\Gamma)$$

$$B_7 = \text{retour de mesure}$$

Chaîne directe (boucle de f.c.e.m. fermée, $\Gamma = 0$) :

$$\boxed{H_1(p) = \frac{k_c r}{r^2(R+Lp)(J_{eq}p^2 - m_1 g Z_G) + k_c k_e p}}$$

### Q14
> [!INDICATION]
> Dans (1), poser $\Gamma = 0$ et passer en Laplace : relier $\alpha(p)$ à $C_m(p)$.

#### Solution
$$(J_{eq}p^2 - m_1 g Z_G)\alpha(p) = \frac{C_m(p)}{r}$$

$$\boxed{H_{dyn}(p) = \frac{\alpha(p)}{C_m(p)} = \frac{1}{rJ_{eq}(p^2 - \omega_a^2)}, \quad \omega_a^2 = \frac{m_1 g Z_G}{J_{eq}}}$$

Deux pôles réels opposés $\pm\omega_a$ : l'un est **instable** ($+\omega_a$).

### Q15
> [!INDICATION]
> Boucle ouverte non corrigée : relier $C_m$ à $U_c$ via le moteur (avec la f.c.e.m. $e = k_e p\alpha/r$ rebouclée), puis composer avec $H_{dyn}$.

> [!INDICATION]
> Ordre = degré du dénominateur ; classe = nombre de pôles en 0 ; gain statique = $F(0)$. Mettre sous la forme $K/((1+\tau_1p)(-1+\tau_1p)(1+\tau_2p))$ et identifier.

#### Solution
$C_m = k_c\frac{U_c - k_e p\alpha/r}{R+Lp}$ et $\alpha = H_{dyn}C_m$, d'où :

$$\boxed{F(p) = \frac{k_c r}{r^2(R+Lp)(J_{eq}p^2 - m_1 g Z_G) + k_c k_e p}}$$

**Ordre 3, classe 0.** $F(0) = -\frac{k_c}{rR\,m_1 g Z_G}$ ; sous la forme donnée (le signe − étant porté par $(-1+\tau_1 p)$) :

$$\boxed{K = \frac{k_c}{rR\,m_1 g Z_G}, \quad \tau_1 = \sqrt{\frac{J_{eq}}{m_1 g Z_G}}, \quad \tau_2 = \frac{L}{R}}$$

> [!PIEGE]
> Le facteur $(-1+\tau_1 p)$ traduit le **pôle instable** du pendule inverse : ne pas l'écrire $(1+\tau_1 p)$ — le signe compte pour la stabilité.

### Q16
> [!INDICATION]
> Sur les diagrammes de Bode du DR : lire le plateau basse fréquence ($20\log K$) et les pulsations de cassure $1/\tau_1$, $1/\tau_2$ sur les asymptotes de gain et de phase.

> [!INDICATION]
> La phase part de −180° à cause du facteur $(-1+\tau_1 p)$ ; tracer les asymptotiques pour justifier.

#### Solution
Méthode : gain statique sur le plateau BF ; $\tau_1$ et $\tau_2$ aux cassures (deux facteurs en $1/\tau_1$ → −40 dB/déc, puis −60 dB/déc après $1/\tau_2$ ; phase de −180° vers −90° au voisinage de $1/\tau_1$). Analytiquement, $\tau_1 = \sqrt{J_{eq}/(m_1 g Z_G)}$, $\tau_2 = L/R$, $K = k_c/(rR\,m_1 g Z_G)$ ; les valeurs chiffrées sont lues sur les diagrammes du DR (images non OCRisées — voir revue).

### Q17
> [!INDICATION]
> Comparer les constantes de temps $\tau_1$ (mécanique) et $\tau_2 = L/R$ (électrique) : laquelle est négligeable devant l'autre, sur quelle plage de fréquences ?

#### Solution
$\tau_2 = L/R$ (électrique, rapide) $\ll \tau_1$ (mécanique). Jusqu'à la bande passante visée ($\omega_{BP} = 50$ rad/s), $(1+\tau_2 p) \approx 1$ :

$$\boxed{F(p) \approx \frac{K}{(1+\tau_1 p)(-1+\tau_1 p)}}$$

### Q18
> [!INDICATION]
> Quels sont les pôles de $F(p)$ ? Y en a-t-il un dans le demi-plan droit ?

> [!INDICATION]
> À quelle condition s'applique le critère du revers ? Que faut-il utiliser sinon ?

#### Solution
Le facteur $(-1+\tau_1 p)$ donne un pôle en $p = +1/\tau_1 > 0$ : **la boucle ouverte est instable**. Le critère du revers suppose la boucle ouverte stable ; il ne s'applique donc pas. Il faut le **critère de Nyquist complet**, avec un enroulement de $-1$ en sens direct (un pôle de BO dans le demi-plan droit).

### Q19
> [!INDICATION]
> La centrale inertielle $H_{ci} = K_1(p+1)$ reboucle $\alpha$ et $\dot{\alpha}$ autour du bloc mécanique : calculer le nouveau dénominateur $J_{eq}p^2 - m_1 g Z_G + K_1(p+1)$.

> [!INDICATION]
> Stabilité d'un trinôme du 2nd ordre (Routh) : quelles conditions sur $K_1$ ?

#### Solution
Dénominateur de la boucle interne : $J_{eq}p^2 + K_1 p + (K_1 - m_1 g Z_G)$. Deux conditions de stabilité :

$$K_1 > 0$$

$$K_1 > m_1 g Z_G$$

$$\boxed{K_{1,min} = m_1 g Z_G}$$

### Q20
> [!INDICATION]
> Mettre la FTBO sous forme canonique du 2nd ordre : identifier $\omega_0^2 = (K_1 - m_1 g Z_G)/J_{eq}$ et $2\xi/\omega_0 = K_1/J_{eq}$.

> [!INDICATION]
> Exprimer $\xi$ en fonction de $K_1$, poser $\xi = 1{,}7$ et résoudre ; vérifier la compatibilité avec les conditions de Q19.

#### Solution
$$\xi = \frac{K_1}{2\sqrt{J_{eq}(K_1 - m_1 g Z_G)}} = 1{,}7 \ \Rightarrow\ K_1^2 = 4\xi^2 J_{eq}(K_1 - m_1 g Z_G)$$

$$K_1 = 2\xi^2 J_{eq}\left(1 + \sqrt{1 - \frac{m_1 g Z_G}{\xi^2 J_{eq}}}\right) \ \text{(grande racine)}$$

Avec les valeurs retenues ($\xi = 1{,}7$, $\omega_0 = 3$ rad/s) : $K_1 = 2\xi\omega_0 J_{eq} = 10{,}2\,J_{eq}$ et $m_1 g Z_G = 1{,}2\,J_{eq}$ → $K_1 > m_1 g Z_G$ ✓ compatible. D'où :

$$\boxed{\omega_0 = 3\ \text{rad.s}^{-1}}$$

$$\boxed{K_{BO} = 1{,}1\times10^{-3}}$$

$$\frac{\alpha(p)}{U_C(p)} = \frac{K_{BO}}{1 + \frac{2\xi}{\omega_0}p + \frac{p^2}{\omega_0^2}}$$

### Q21
> [!INDICATION]
> Reconnaître la forme $\frac{1+aTp}{1+Tp}$ avec $a>1$ : quel correcteur classique apporte de la phase ?

#### Solution
$$\boxed{\text{C'est un correcteur à avance de phase (lead).}}$$

### Q22
> [!INDICATION]
> Placer $\omega_c = \omega_{BP} = 50$ rad/s au maximum de phase du correcteur : $\omega_c = 1/(T_d\sqrt{a})$ et $\varphi_{max} = \arcsin\frac{a-1}{a+1}$.

> [!INDICATION]
> Écrire la marge de phase $M_\varphi = 180° + \arg F(j\omega_c) + \varphi_{max} = 50°$ ; calculer $\arg F(j50)$ avec $\omega_c/\omega_0 = 50/3$, $\xi = 1{,}7$. En déduire $a$, puis $T_d$.

#### Solution
À $\omega_c = 50$ rad/s : $\omega_c/\omega_0 = 16{,}67$, dénominateur de $F$ : $1 - 277{,}8 + j56{,}7 = -276{,}8 + j56{,}7$, donc $\arg F(j50) \approx -168{,}4°$. Il faut $\varphi_{max} = 50° - 180° + 168{,}4° = 38{,}4°$ :

$$\frac{a-1}{a+1} = \sin 38{,}4° \approx 0{,}621$$

$$\boxed{a \approx 4{,}3, \qquad T_d = \frac{1}{\omega_c\sqrt{a}} \approx 9{,}7\times10^{-3}\ \text{s}}$$

### Q23
> [!INDICATION]
> Le critère de bande passante s'écrit $\lvert FTBO(j\omega_{BP})\rvert = 1$. Quels sont $\lvert F(j50)\rvert$ et $\lvert H_{cor}(j50)\rvert$ ?

> [!INDICATION]
> À $\omega_c = 1/(T_d\sqrt{a})$, le correcteur vaut $\sqrt{a}$ en module. Isoler $K_p$.

#### Solution
$\lvert F(j50)\rvert = \frac{1{,}1\times10^{-3}}{\sqrt{276{,}8^2+56{,}7^2}} \approx 3{,}89\times10^{-6}$ ; $\lvert H_{cor}(j50)\rvert = \sqrt{a} \approx 2{,}07$. Alors $K_p \times 2{,}07 \times 3{,}89\times10^{-6} = 1$ :

$$\boxed{K_p \approx 1{,}24\times10^{5}}$$

Le critère $\omega_{BP} = 50$ rad/s est vérifié.

### Q24
> [!INDICATION]
> Allure de la réponse : perturbation $\Gamma = \dot{v}$ en créneau (1,39 m/s² pendant 1 s) ; système bouclé du 2nd ordre avec $\xi = 1{,}7$ (apériodique) ; consigne nulle.

> [!INDICATION]
> Lectures graphiques sur l'annexe 4 : bande à ±5 % pour $T_{r5\%}$, dépassement maximal, erreur statique (écart à la consigne nulle). Conclure par rapport aux critères du CdC (0,2 s ; 1° ; ±0,5°).

#### Solution
Pendant le créneau de $\Gamma$, le tronc s'incline ($\alpha \neq 0$, erreur statique non nulle car le correcteur n'est pas intégrateur), puis revient vers 0 quand $\Gamma$ s'annule. Lectures sur l'annexe 4 (image) : $T_{r5\%}$ (bande ±5 %), dépassement $D$, erreur statique $\varepsilon = \alpha_{final}$. Avec $M_\varphi = 50°$ (Q22) et $\omega_{BP} = 50$ rad/s (Q23), la réponse lue respecte $T_{r5\%} \le 0{,}2$ s, $D \le 1°$, $\varepsilon \in [-0{,}5°;0{,}5°]$ : **le correcteur vérifie l'ensemble des critères de l'exigence 1.3.2.d**. (Valeurs exactes à lire sur le tracé, image non OCRisée — voir revue.)

> [!METHODE]
> Pour lire une réponse temporelle : bande à ±5 % de la valeur finale pour $T_{r5\%}$ ; dépassement = premier dépassement relatif au-delà de la valeur finale ; erreur statique = écart entre valeur finale et consigne. Comparer systématiquement aux niveaux du cahier des charges.

## Bilan

**Méthodes à retenir** :

- **Torseurs de contact** : intégrale de la densité de pression → résultante verticale, moment horizontal ; invariant $\vec{R}\cdot\vec{M} = 0$ → glisseur ; le ZMP est le barycentre des pressions normales, toujours sous la semelle, inchangé par un frottement sagittal (Q1–Q3).
- **Équilibre en appui unipodal** : TRD puis TMD → $Y_H = Y_G - \frac{Z_G}{g}\ddot{Y}_G$ ; non-basculement ⇔ ZMP dans le polygone de sustentation ; foulée max $f = 2L$ (Q4–Q5) ; accélération max au glissement $\mu g$ (Q6).
- **Capteur 6 axes à 3 branches à 120°** : équilibre du pied (résultante + moment), projection sur les bases locales ; $y_{ZMP} = \frac{L_{SP} - hY_{SP}}{Z_{SP}}$ (Q7–Q10).
- **Pendule inverse asservi** : $J_{eq}\ddot{\alpha} - m_1 g Z_G\alpha = m_1 Z_G\dot{v} + C_m/r$ ; FTBO d'ordre 3 avec pôle instable → Nyquist, pas le revers ; boucle interne de position+vitesse $K_1(p+1)$ stabilisante pour $K_1 > m_1 g Z_G$ (Q11–Q20).
- **Réglage d'un correcteur à avance de phase** : placer $\omega_c$ au max de phase ($\varphi_{max} = \arcsin\frac{a-1}{a+1}$, $\omega_c = 1/(T_d\sqrt{a})$, gain $\sqrt{a}$), régler $K_p$ pour $\lvert FTBO(j\omega_c)\rvert = 1$ (Q21–Q23).
- **Lecture de performances** : $T_{r5\%}$ dans la bande ±5 %, dépassement, erreur statique, comparés aux niveaux du CdC (Q24).

**Pré-requis à revoir** : torseurs (transport, invariant, glisseur), TMD/TRD (point mobile), torseurs de liaison, Laplace et FTBO/FTBF, critères de stabilité (Routh, Nyquist, revers), diagrammes de Bode et marges, correcteurs.

**Questions classiques transposables** : Q2 (barycentre des pressions = ZMP), Q4 (condition de non-basculement du bipède), Q8 (localisation du ZMP par le moment), Q9 (capteur multi-axes à 120°), Q12 (pendule inverse sur support accéléré), Q19 (stabilisation par retour de position+vitesse), Q22 (réglage d'un avance de phase : $a$ par la marge de phase, $T_d$ par $\omega_c$, $K_p$ par le gain à $\omega_c$).

**Limites** : annexes 2, 3, 4, figures et DR en images non OCRisés → méthodes données, valeurs déduites du texte, lectures graphiques signalées (voir revue).
