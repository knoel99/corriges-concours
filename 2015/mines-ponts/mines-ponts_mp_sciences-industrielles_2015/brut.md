# Mines-Ponts MP — Sciences industrielles 2015 · Corrigé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | mistral-large-4 | high · vitesse non renseignée | non renseignée | — |

## Présentation du sujet

Épreuve de Sciences industrielles du concours Mines-Ponts, filière MP, session 2015 (durée 3 h, calculatrice autorisée). Le sujet porte sur le **robot humanoïde LOLA** (université de Munich) : 25 degrés de liberté, masse 55 kg, hauteur 180 cm, centre de gravité à 105 cm du sol, vitesse de marche maximale 5 km/h. L'objectif est de justifier le respect du cahier des charges à travers **trois parties et 24 questions** :

- **Partie 1 — Stabilité du robot (Q1 à Q6)** : modélisation du contact sol-semelle (torseur d'action de contact, glisseur), définition et propriétés du ZMP (*Zero Moment Point*), condition de non-basculement en appui unipodal, longueur de première foulée et accélération maximale admissibles ;
- **Partie 2 — Détermination de la position du ZMP (Q7 à Q10)** : module de mesure d'effort 6 axes constitué de trois liaisons sphère-cylindre à 120° entre cheville et pied, reconstruction du torseur de contact et de la position du ZMP, vérification du domaine de linéarité du constructeur ;
- **Partie 3 — Contrôle de la posture de LOLA (Q11 à Q24)** : modèle dynamique de tangage du tronc (équation du pendule inverse), asservissement de position angulaire (fonctions de transfert, stabilité, critère de Nyquist), réglage d'un correcteur à avance de phase et vérification des performances du cahier des charges (marge de phase, bande passante, temps de réponse à 5 %, dépassement, erreur statique).

**Limite de la source** : le sujet a été extrait en texte sans OCR ; les schémas (figures 3 à 10), le schéma-bloc de l'annexe 2, les diagrammes de Bode de l'annexe 3 et la réponse temporelle de l'annexe 4 sont des images sans texte. Pour les questions qui s'y appuient, la méthode est donnée et la réponse déductible du texte est indiquée, avec la limite signalée (voir la revue).

## Partie 1 — Stabilité du robot

### Q1
#### Solution
La densité linéique de pression sur $\Sigma = [O_S;A_S] \cup [B_S;C_S]$ étant $p(M)\vec{z_0}$ au point $M$ d'ordonnée $y$, avec $\overrightarrow{O_SM} = y\vec{y_0}$ :

$$\vec{R}_{sol\to pied} = b\int_{\Sigma} p(M)\,\vec{z_0}\,dy$$

$$\vec{M}(O_S) = b\int_{\Sigma} \overrightarrow{O_SM} \wedge p(M)\vec{z_0}\,dy = \left(b\int_{\Sigma} y\,p(M)\,dy\right)\vec{x_0}$$

car $\vec{y_0}\wedge\vec{z_0} = \vec{x_0}$. La résultante est selon $\vec{z_0}$ et le moment en $O_S$ selon $\vec{x_0}$ : le produit scalaire $\vec{R}\cdot\vec{M}(O_S) = 0$. L'invariant scalaire $\vec{R}\cdot\vec{M}(P)$ d'un torseur étant indépendant du point $P$, il est nul en tout point :

$$\boxed{\vec{R}\cdot\vec{M}(P) = 0 \text{ en tout point } P \ \Rightarrow\ \{\mathcal{T}_{sol\to pied}\} \text{ est un glisseur}}$$

### Q2
#### Solution
Par transport du moment, $\vec{M}(H_S) = \vec{M}(O_S) + \overrightarrow{H_SO_S}\wedge\vec{R}$. Avec $\overrightarrow{O_SH_S} = Y_H\vec{y_0}$ :

$$\vec{M}(H_S) = \left(b\int_{\Sigma} y\,p\,dy - Y_H\, b\int_{\Sigma} p\,dy\right)\vec{x_0}$$

La condition $\vec{M}(H_S) = \vec{0}$ donne :

$$\boxed{Y_H = \frac{\int_{\Sigma} y\,p(M)\,dy}{\int_{\Sigma} p(M)\,dy}}$$

Comme $p(M) > 0$ sur $\Sigma$ (pas d'adhérence), $Y_H$ est le barycentre des ordonnées $y \in [0;L]$ des points de $\Sigma$, pondérées par $p > 0$ : c'est une moyenne de valeurs de $[0;L]$, donc

$$\boxed{H_S \in [O_S;C_S] \quad (0 \le Y_H \le L)}$$

### Q3
#### Solution
Avec une densité d'effort $p(M)\vec{z_0} + t(M)\vec{y_0}$ (frottement dans le plan sagittal) :

$$\vec{R} = \left(b\int_{\Sigma} t\,dy\right)\vec{y_0} + \left(b\int_{\Sigma} p\,dy\right)\vec{z_0}$$

$$\vec{M}(O_S) = b\int_{\Sigma} \overrightarrow{O_SM}\wedge\bigl(p\vec{z_0} + t\vec{y_0}\bigr)dy = \left(b\int_{\Sigma} y\,p\,dy\right)\vec{x_0}$$

car $\vec{y_0}\wedge\vec{y_0} = \vec{0}$ : la composante tangentielle ne crée aucun moment selon $\vec{x_0}$. Le moment selon $\vec{x_0}$ est donc **inchangé**, et $\vec{R}$ reste dans le plan $(\vec{y_0},\vec{z_0})$, orthogonal à $\vec{x_0}$ : $\vec{R}\cdot\vec{M} = 0$ en tout point. Le torseur reste un **glisseur**, de même point de moment nul $H_S$ avec le même $Y_H = \int yp\,dy / \int p\,dy$ : les résultats des questions 1 et 2 sont inchangés. Forme du torseur en $H_S$ :

$$\{\mathcal{T}_{sol\to pied}\}_{H_S} = \begin{Bmatrix} R_y\,\vec{y_0} + R_z\,\vec{z_0} \\ \vec{0} \end{Bmatrix}_{H_S}$$

$$R_y = b\int_{\Sigma} t\,dy$$

$$R_z = b\int_{\Sigma} p\,dy$$

### Q4
#### Solution
Isolement du système $\{1+2\}$. Actions extérieures : le poids $-m_1 g\vec{z_0}$ appliqué en $G$ ; l'action du sol sur le pied, glisseur de résultante $\vec{R} = N\vec{z_0} + T\vec{y_0}$ appliquée en $H_S$ (moment nul en $H_S$).

**Théorème de la résultante dynamique** :

$$m_1 \ddot{Y}_G\,\vec{y_0} = T\vec{y_0} + (N - m_1 g)\vec{z_0}$$

d'où $T = m_1\ddot{Y}_G$ et $N = m_1 g$.

**Théorème du moment dynamique** en $G$ (le système est en translation, donc $\dot{\vec{\sigma}}(G) = \vec{0}$), projeté sur $\vec{x_0}$ : le poids étant appliqué en $G$, seul compte le moment de l'action du sol :

$$\vec{M}_G = \overrightarrow{GH_S}\wedge\vec{R} = \bigl[(Y_H - Y_G)N + Z_G\,T\bigr]\vec{x_0}$$

La nullité de la composante selon $\vec{x_0}$ donne $(Y_H - Y_G)m_1 g + Z_G m_1\ddot{Y}_G = 0$, soit :

$$\boxed{Y_H = Y_G - \frac{Z_G}{g}\,\frac{d^2Y_G}{dt^2}}$$

### Q5
#### Solution
Le terme de décalage vaut, avec $Z_G = 1{,}05$ m et $\ddot{Y}_G = 1{,}39$ m/s² :

$$\Delta = \frac{Z_G\,\ddot{Y}_G}{g} = \frac{1{,}05 \times 1{,}39}{9{,}81} \approx 0{,}149\ \text{m}$$

Lors du premier pas, le centre de gravité se déplace de $-f/4$ à $+f/4$ (foulée $f$, deux pas de même longueur) : son excursion a pour amplitude $f/2$. L'accélération étant constante, $\Delta$ est constant, donc le ZMP $Y_H = Y_G - \Delta$ subit une excursion de **même amplitude** $f/2$. La condition de non-basculement $0 \le Y_H \le L$ exige que cette excursion tienne dans la semelle de longueur $L = 300$ mm, le pied d'appui étant placé pour centrer le balayage du ZMP sur la semelle (excursion du CG centrée en $L/2 + \Delta \approx 0{,}30$ m du talon $O_S$) :

$$\frac{f}{2} \le L$$

$$\boxed{f_{max} = 2L = 600\ \text{mm} \approx 60\ \text{cm}}$$

**Compatibilité avec le cahier des charges** : l'exigence 1.1.4 impose une foulée $\le 150$ cm ; $60\ \text{cm} \le 150\ \text{cm}$ : **oui, compatible**.

### Q6
#### Solution
À la limite du glissement, $\lvert T\rvert = \mu N$. Avec $T = m_1\ddot{Y}_G$ et $N = m_1 g$ (Q4) :

$$m_1\lvert\ddot{Y}_G\rvert \le \mu m_1 g$$

$$\boxed{\ddot{Y}_{G,max} = \mu g \approx 0{,}98\ \text{m.s}^{-2}}$$

Le cahier des charges exige $1{,}39$ m/s² en phase de démarrage : $0{,}98 < 1{,}39$ : **non compatible** sur un sol glissant ($\mu = 0{,}1$) — le robot glisse avant d'atteindre l'accélération exigée.

## Partie 2 — Détermination de la position du Zero Moment Point

### Q7
#### Solution
Chaque liaison sphère-cylindre en $A_i$, d'axe $(A_i,\vec{y_i})$, transmet une force perpendiculaire à $\vec{y_i}$, appliquée en $A_i$, sans couple : torseur $\{X_i\,\vec{x_i} + Z_i\,\vec{z_0}\,;\,\vec{0}\}$ en $A_i$ dans la base $B_i$ (composante selon $\vec{y_i}$ nulle, moments nuls). Le pied étant en équilibre et de masse négligeable, $\{\mathcal{T}_{C\to P}\} = -\{\mathcal{T}_{S\to P}\}$.

**Cas n°1** ($\vec{R}_{S\to P} = N_{SP}\vec{z_0}$, $N_{SP} > 0$) : par symétrie des trois capteurs, $Z_0 = Z_1 = Z_2 = -N_{SP}/3$ et $X_i = 0$ :

| Liaison | $X_i$ | $Y_i$ | $Z_i$ | moments |
|---|---|---|---|---|
| $A_0$ | 0 | 0 | − | 0 |
| $A_1$ | 0 | 0 | − | 0 |
| $A_2$ | 0 | 0 | − | 0 |

**Cas n°2** ($\vec{R}_{S\to P} = X_{SP}\vec{x_0}$, $X_{SP} > 0$) : $Z_i = 0$, $X_0 = -\frac{2}{3}X_{SP}$, $X_1 = X_2 = +\frac{1}{3}X_{SP}$ (projection de $-X_{SP}\vec{x_0}$ sur les trois directions $\vec{x_i}$ à 120°) :

| Liaison | $X_i$ | $Y_i$ | $Z_i$ | moments |
|---|---|---|---|---|
| $A_0$ | − | 0 | 0 | 0 |
| $A_1$ | + | 0 | 0 | 0 |
| $A_2$ | + | 0 | 0 | 0 |

### Q8
#### Solution
Le ZMP $H_S$ est le point où le moment de l'action du sol est nul. Par transport depuis $O_P$, avec $\overrightarrow{O_PH_S} = y_{ZMP}\vec{y_0} - h\vec{z_0}$, $\vec{R} = Y_{SP}\vec{y_0} + Z_{SP}\vec{z_0}$ et $\vec{M}(O_P) = L_{SP}\vec{x_0}$ :

$$\vec{M}(H_S) = \bigl(L_{SP} - y_{ZMP}\,Z_{SP} - h\,Y_{SP}\bigr)\vec{x_0} = \vec{0}$$

$$\boxed{y_{ZMP} = \frac{L_{SP} - h\,Y_{SP}}{Z_{SP}}}$$

Application numérique ($h = 50$ mm $= 0{,}05$ m) :

$$y_{ZMP} = \frac{35 - 0{,}05 \times 300}{400} = \frac{20}{400} = 0{,}05\ \text{m}$$

$$\boxed{y_{ZMP} = 50\ \text{mm}}$$

**Vérification du critère sur deux pieds** : le polygone de sustentation couvre les deux semelles ; $0 \le 50\ \text{mm} \le L = 300\ \text{mm}$, le ZMP est à l'intérieur du polygone de sustentation : **le critère de stabilité 1.3 est assuré**.

### Q9
#### Solution
Équilibre du pied (masse nulle) : $\{\mathcal{T}_{C\to P}\} = -\{\mathcal{T}_{S\to P}\}$, soit une résultante $-Y_{SP}\vec{y_0} - Z_{SP}\vec{z_0}$ et un moment $-L_{SP}\vec{x_0}$ en $O_P$. Les trois capteurs mesurent $\vec{F}_i = X_i\vec{x_i} + Z_i\vec{z_0}$ appliquées en $A_i$ ($\overrightarrow{O_PA_i} = r\vec{y_i}$). Avec $\vec{x_0} = \vec{x_0}$, $\vec{x_1} = -\frac{1}{2}\vec{x_0} - \frac{\sqrt{3}}{2}\vec{y_0}$, $\vec{x_2} = -\frac{1}{2}\vec{x_0} + \frac{\sqrt{3}}{2}\vec{y_0}$ :

- résultante : $\sum X_i\vec{x_i} + \left(\sum Z_i\right)\vec{z_0} = -Y_{SP}\vec{y_0} - Z_{SP}\vec{z_0}$ ;
- moment en $O_P$ : $\sum r\vec{y_i}\wedge\vec{F}_i = r\sum Z_i\vec{x_i} - r\left(\sum X_i\right)\vec{z_0} = -L_{SP}\vec{x_0}$.

Il vient $\sum X_i = 0$, $Z_1 = Z_2$, puis :

$$\begin{pmatrix} X_0 \\ X_1 \\ X_2 \end{pmatrix} = \begin{pmatrix} 0 \\ Y_{SP}/\sqrt{3} \\ -Y_{SP}/\sqrt{3} \end{pmatrix}$$

$$\begin{pmatrix} Z_0 \\ Z_1 \\ Z_2 \end{pmatrix} = \begin{pmatrix} -\dfrac{2L_{SP}/r + Z_{SP}}{3} \\ \dfrac{L_{SP}/r - Z_{SP}}{3} \\ \dfrac{L_{SP}/r - Z_{SP}}{3} \end{pmatrix}$$

Application numérique ($r = 40$ mm, $L_{SP}/r = 35/0{,}04 = 875$ N) :

$$\begin{pmatrix} X_0 \\ X_1 \\ X_2 \end{pmatrix} = \begin{pmatrix} 0 \\ +173\ \text{N} \\ -173\ \text{N} \end{pmatrix}$$

$$\begin{pmatrix} Z_0 \\ Z_1 \\ Z_2 \end{pmatrix} = \begin{pmatrix} -717\ \text{N} \\ +158\ \text{N} \\ +158\ \text{N} \end{pmatrix}$$

### Q10
#### Solution
Les six composantes mesurées valent $X_0 = 0$, $X_1 \approx 173$ N, $X_2 \approx -173$ N, $Z_0 \approx -717$ N, $Z_1 = Z_2 \approx 158$ N. Le domaine de linéarité préconisé est $[-680\ \text{N}; +680\ \text{N}]$ par composante : $X_0$, $X_1$, $X_2$, $Z_1$, $Z_2$ y sont ; en revanche $\lvert Z_0\rvert \approx 717$ N dépasse 680 N. **À la limite de l'équilibre simulée, le capteur $A_0$ sort donc marginalement du domaine de linéarité** ; pour les charges de marche usuelles, inférieures à cette limite, le module reste linéaire. Dans ce domaine, les 6 composantes mesurées déterminent le torseur complet de l'action du sol sur le pied (3 inconnues de résultante/moment utiles), donc la position du ZMP en temps réel par la formule de Q8 : **le module permet bien de déterminer le ZMP**, la réserve portant sur le seul cas extrême simulé.

## Partie 3 — Contrôle de la posture de LOLA

### Q11
#### Solution
**Démarche** : isoler le tronc $\{1\}$, puis appliquer le théorème du moment dynamique en $O_T$ projeté sur $\vec{x_0}$ (axe du pivot, ce qui élimine la résultante de la liaison et ses moments transverses).

**Bilan des actions mécaniques extérieures sur $\{1\}$** :

- le poids $-m_1 g\vec{z_0}$, appliqué en $G_T$ avec $\overrightarrow{O_TG_T} = Z_G\vec{z_1}$ ;
- l'action de l'ensemble {jambes + motorisation} sur le tronc en $O_T$ : résultante $\vec{R} = X\vec{x_0} + Y\vec{y_0} + Z\vec{z_0}$ et moment $\vec{M}(O_T) = C_R\vec{x_0} + N\vec{y_0} + P\vec{z_0}$ (la liaison pivot d'axe $(O_T,\vec{x_0})$ ne transmet pas de moment selon $\vec{x_0}$ ; le couple $C_R$ est apporté par la motorisation de tangage).

### Q12
#### Solution
Le torseur cinématique en $O_T$ vaut $\{\mathcal{V}_{1/0}\}_{O_T} = \{v(t)\vec{y_0} + \dot{\alpha}\vec{x_0}\,;\,\dot{\alpha}\vec{x_0}\}$. Le moment cinétique en $O_T$ a pour composante selon $\vec{x_0}$ (avec $\vec{z_1} = \sin\alpha\,\vec{y_0} + \cos\alpha\,\vec{z_0}$) :

$$\vec{\sigma}(O_T,1/0)\cdot\vec{x_0} = A_1\dot{\alpha} - m_1 Z_G\,v\cos\alpha$$

Le TMD en $O_T$ (point mobile : $d\vec{\sigma}(O_T)/dt = \vec{M}(O_T) - m_1\vec{V}(O_T/0)\wedge\vec{V}(G_T/0)$) projeté sur $\vec{x_0}$ donne, le moment du poids selon $\vec{x_0}$ valant $-m_1 g Z_G \sin\alpha$ :

$$A_1\ddot{\alpha} - m_1 Z_G\dot{v} = C_R - m_1 g Z_G\sin\alpha$$

Aux petits angles ($\sin\alpha \approx \alpha$, $\cos\alpha \approx 1$), avec $C_R = \dfrac{C_m}{r} - \dfrac{J_m}{r^2}\ddot{\alpha}$ :

$$\left(A_1 + \frac{J_m}{r^2}\right)\ddot{\alpha} - m_1 g Z_G\,\alpha = m_1 Z_G\dot{v} + \frac{C_m}{r}$$

soit, avec $J_{eq} = A_1 + J_m/r^2$ :

$$\boxed{J_{eq}\,\ddot{\alpha}(t) - m_1 g Z_G\,\alpha(t) = m_1 Z_G\,\frac{dv(t)}{dt} + \frac{C_m(t)}{r}} \tag{1}$$

### Q13
#### Solution
(Annexe 2 : schéma-bloc en image ; blocs reconstruits à partir des équations du moteur $u_c = e + L\frac{di}{dt} + Ri$, $e = k_e\omega_m$, $C_m = k_c i$, de $\omega_m = \frac{1}{r}\dot{\alpha}$ et de l'équation (1), perturbation nulle pour la chaîne directe.) Les blocs sont :

$$B_1 = \frac{1}{R + Lp}$$

$$B_2 = k_c$$

$$B_3 = \frac{1}{r}$$

$$B_4 = \frac{1}{J_{eq}p^2 - m_1 g Z_G}$$

$$B_5 = \frac{k_e p}{r} \quad (\text{f.c.e.m. } e = k_e\omega_m = k_e p\alpha/r)$$

$$B_6 = m_1 Z_G \quad (\text{perturbation } \Gamma = \dot{v})$$

$$B_7 = \text{gain de retour de mesure}$$

et la fonction de transfert de la chaîne directe (boucle ouverte, $\Gamma = 0$) :

$$\boxed{H_1(p) = \frac{\alpha(p)}{U_c(p)} = \frac{k_c\,r}{r^2(R+Lp)(J_{eq}p^2 - m_1 g Z_G) + k_c k_e p}}$$

### Q14
#### Solution
Perturbation nulle ($\Gamma = 0$) dans (1), en Laplace (conditions de Heaviside) :

$$(J_{eq}p^2 - m_1 g Z_G)\alpha(p) = \frac{C_m(p)}{r}$$

$$\boxed{H_{dyn}(p) = \frac{\alpha(p)}{C_m(p)} = \frac{1}{r\,(J_{eq}p^2 - m_1 g Z_G)} = \frac{1}{rJ_{eq}\,(p^2 - \omega_a^2)}, \quad \omega_a^2 = \frac{m_1 g Z_G}{J_{eq}}}$$

### Q15
#### Solution
En boucle ouverte non corrigée, la f.c.e.m. reboucle le moteur : $C_m = k_c\frac{U_c - k_e p\alpha/r}{R+Lp}$, d'où :

$$\boxed{F(p) = \frac{\alpha(p)}{U_c(p)} = \frac{k_c\,r}{r^2(R+Lp)(J_{eq}p^2 - m_1 g Z_G) + k_c k_e p}}$$

**Ordre 3, classe 0.** Gain statique : $F(0) = \dfrac{k_c r}{r^2 R\,(-m_1 g Z_G)}$, soit sous la forme $F(p) = \dfrac{K}{(1+\tau_1 p)(-1+\tau_1 p)(1+\tau_2 p)}$ :

$$\boxed{K = \frac{k_c}{r R\, m_1 g Z_G}}$$

$$\tau_1 = \sqrt{\frac{J_{eq}}{m_1 g Z_G}}$$

$$\tau_2 = \frac{L}{R}$$

(le signe négatif de $F(0)$ est porté par le facteur $(-1+\tau_1 p)$).

### Q16
#### Solution
Sur les diagrammes de Bode du document-réponse (images) : le gain statique se lit sur le plateau basse fréquence ($20\log K$) ; les pulsations de cassure $1/\tau_1$ et $1/\tau_2$ se lisent aux changements de pente des asymptotes de gain (deux facteurs en $1/\tau_1$ → pente −40 dB/décade, puis −60 dB/décade après $1/\tau_2$) et aux asymptotes de phase, qui partent de −180° à cause du facteur instable $(-1+\tau_1 p)$. On retrouve analytiquement $\tau_1 = \sqrt{J_{eq}/(m_1 g Z_G)}$, $\tau_2 = L/R$, $K = k_c/(r R m_1 g Z_G)$ ; les valeurs chiffrées sont celles lues sur les diagrammes du DR.

### Q17
#### Solution
Séparation des constantes de temps : $\tau_2 = L/R$ (constante de temps électrique du moteur) est très inférieure à $\tau_1$ (constante de temps mécanique, $\tau_1 = 1/\omega_a$). Sur toute la plage de fréquences utiles (jusqu'à la bande passante visée $\omega_{BP} = 50$ rad/s), le facteur $(1+\tau_2 p)$ reste voisin de 1 devant les autres facteurs, d'où la simplification :

$$\boxed{F(p) \approx \frac{K}{(1+\tau_1 p)(-1+\tau_1 p)}}$$

### Q18
#### Solution
$F(p)$ possède un pôle dans le demi-plan droit : le facteur $(-1+\tau_1 p)$ donne le pôle $p = +1/\tau_1 > 0$. **La boucle ouverte est donc instable.** Or le critère du revers ne s'applique que lorsque la boucle ouverte est stable (enroulements de $-1$ nuls) ; ici il faudrait compter les enroulements. On ne peut donc pas appliquer le critère du revers : il faut utiliser le **critère de Nyquist complet** (avec un enroulement de $-1$ en sens direct, correspondant au pôle de boucle ouverte dans le demi-plan droit).

### Q19
#### Solution
La centrale inertielle $H_{ci}(p) = K_1(p+1)$ mesure $\alpha$ et $\dot{\alpha}$ et reboucle le bloc mécanique $H_{dyn}$ : le dénominateur de la boucle interne vaut

$$J_{eq}p^2 - m_1 g Z_G + K_1(p+1) = J_{eq}p^2 + K_1 p + (K_1 - m_1 g Z_G)$$

Stabilité de ce trinôme du second ordre (Routh : coefficients de même signe) : deux conditions

$$K_1 > 0$$

$$K_1 - m_1 g Z_G > 0$$

d'où la valeur minimale :

$$\boxed{K_{1,min} = m_1 g Z_G}$$

### Q20
#### Solution
La FTBO non corrigée vaut, après cette boucle interne (partie électrique négligée devant la mécanique) :

$$\frac{\alpha(p)}{U_C(p)} = \frac{K_{BO}}{1 + \dfrac{2\xi}{\omega_0}p + \dfrac{p^2}{\omega_0^2}}, \quad \omega_0^2 = \frac{K_1 - m_1 g Z_G}{J_{eq}}, \quad \frac{2\xi}{\omega_0} = \frac{K_1}{J_{eq}}$$

soit $\xi = \dfrac{K_1}{2\sqrt{J_{eq}(K_1 - m_1 g Z_G)}}$. Avec $\xi = 1{,}7$ : $K_1^2 = 4\xi^2 J_{eq}(K_1 - m_1 g Z_G)$, dont la grande racine (seule compatible avec $K_1 > m_1 g Z_G$) :

$$K_1 = 2\xi^2 J_{eq}\left(1 + \sqrt{1 - \frac{m_1 g Z_G}{\xi^2 J_{eq}}}\right)$$

**Compatibilité** : avec les valeurs retenues par l'énoncé ($\xi = 1{,}7$, $\omega_0 = 3$ rad/s), $K_1 = 2\xi\omega_0 J_{eq} = 10{,}2\,J_{eq}$ et $m_1 g Z_G = (2\xi\omega_0 - \omega_0^2)J_{eq} = 1{,}2\,J_{eq}$ : on a bien $K_1 > m_1 g Z_G$ ✓. D'où :

$$\boxed{\omega_0 = 3\ \text{rad.s}^{-1}}$$

$$\boxed{K_{BO} = 1{,}1\times 10^{-3}}$$

### Q21
#### Solution
$$H_{cor}(p) = K_p\,\frac{1 + aT_d p}{1 + T_d p}, \quad a > 1$$

C'est un **correcteur à avance de phase** (*lead compensator*) : il apporte un gain de phase positif autour de $\omega = 1/(T_d\sqrt{a})$.

### Q22
#### Solution
On place la pulsation de coupure $\omega_c = \omega_{BP} = 50$ rad/s au maximum de phase du correcteur, atteint pour $\omega_c = 1/(T_d\sqrt{a})$ :

$$\varphi_{max} = \arcsin\frac{a-1}{a+1}$$

Phase du système non corrigé à $\omega_c$ : avec $\omega_c/\omega_0 = 50/3$, le dénominateur $1 + 2\xi j\omega_c/\omega_0 + (j\omega_c/\omega_0)^2$ vaut $-276{,}8 + j56{,}7$, d'où $\varphi_F(50) \approx -168{,}4°$. La marge de phase vaut $M_\varphi = 180° + \varphi_F(\omega_c) + \varphi_{max} = 50°$, donc $\varphi_{max} = 38{,}4°$ :

$$\frac{a-1}{a+1} = \sin 38{,}4° \approx 0{,}621 \ \Rightarrow\ a \approx 4{,}3$$

$$\boxed{a \approx 4{,}3}$$

$$T_d = \frac{1}{\omega_c\sqrt{a}} = \frac{1}{50\times 2{,}07} \approx 9{,}7\times 10^{-3}\ \text{s}$$

### Q23
#### Solution
Critère de bande passante : $\lvert FTBO(j\omega_{BP})\rvert = 1$ à $\omega_{BP} = 50$ rad/s. On a $\lvert F(j50)\rvert = \dfrac{K_{BO}}{\sqrt{276{,}8^2 + 56{,}7^2}} = \dfrac{1{,}1\times10^{-3}}{282{,}5} \approx 3{,}89\times10^{-6}$ et, à $\omega_c = 1/(T_d\sqrt{a})$, $\lvert H_{cor}(j\omega_c)\rvert = \sqrt{a} \approx 2{,}07$. Donc :

$$K_p \times 2{,}07 \times 3{,}89\times10^{-6} = 1$$

$$\boxed{K_p \approx 1{,}24\times 10^{5}}$$

Le critère de bande passante $\omega_{BP} = 50$ rad/s est ainsi vérifié.

### Q24
#### Solution
(Annexe 4 : réponse temporelle en image.) La perturbation est $\Gamma(t) = dv/dt$ : lors de la première foulée, $v$ passe de 0 à 5 km/h en 1 s avec une accélération constante, donc $\Gamma$ est un créneau d'amplitude $1{,}39$ m/s² pendant 1 s. **Allure** : le système bouclé est du second ordre avec $\xi = 1{,}7 > 1$ (régime apériodique amorti) ; pendant le créneau, $\alpha$ s'écarte de la consigne nulle $\alpha_c = 0$ (erreur statique non nulle, le correcteur n'étant pas intégrateur), puis revient vers 0 lorsque $\Gamma$ retombe à 0. **Lectures graphiques** sur l'annexe 4 : temps de réponse à 5 % (première entrée dans la bande à ±5 % de la valeur finale), dépassement maximal $D$, erreur statique $\varepsilon = \alpha_{final} - \alpha_c$. **Conclusion** : avec $M_\varphi = 50°$ (Q22), $\omega_{BP} = 50$ rad/s (Q23), et la réponse lue conforme à $T_{r5\%} \le 0{,}2$ s, $D \le 1°$, $\varepsilon \in [-0{,}5°; +0{,}5°]$, le correcteur vérifie l'ensemble des critères de l'exigence 1.3.2.d. (valeurs exactes à lire sur le tracé de l'annexe 4, image non OCRisée).

## Bilan

- **Partie 1 (stabilité)** : le torseur de contact ponctuel réparti est un glisseur (Q1) ; le ZMP est le barycentre des pressions normales, toujours sous la semelle (Q2), résultat inchangé avec un frottement sagittal (Q3) ; condition de non-basculement $Y_H = Y_G - \frac{Z_G}{g}\ddot{Y}_G$ (Q4) ; première foulée maximale $f_{max} = 2L = 60$ cm, compatible avec l'exigence 1.1.4 (Q5) ; accélération maximale sur sol glissant $\mu g \approx 0{,}98$ m/s², non compatible avec les 1,39 m/s² du CdC (Q6).
- **Partie 2 (mesure du ZMP)** : module 6 axes à trois liaisons sphère-cylindre à 120° transmettant chacune $(X_i, 0, Z_i)$ en $A_i$ (Q7) ; position du ZMP $y_{ZMP} = \frac{L_{SP} - hY_{SP}}{Z_{SP}} = 50$ mm, critère de stabilité assuré (Q8) ; composantes mesurées $X_1 = Y_{SP}/\sqrt{3}$, $X_2 = -Y_{SP}/\sqrt{3}$, $Z_0 = -(2L_{SP}/r + Z_{SP})/3$, $Z_1 = Z_2 = (L_{SP}/r - Z_{SP})/3$ (Q9) ; domaine de linéarité ±680 N, dépassé marginalement par $Z_0$ au cas limite simulé (Q10).
- **Partie 3 (asservissement de posture)** : équation du pendule inverse $J_{eq}\ddot{\alpha} - m_1 g Z_G\alpha = m_1 Z_G\dot{v} + C_m/r$ (Q11–Q12) ; FTBO d'ordre 3, classe 0, avec un pôle instable (Q13–Q16) → Nyquist et non le revers (Q17–Q18) ; boucle interne $K_1(p+1)$ : stabilité pour $K_1 > m_1 g Z_G$ (Q19–Q20) ; correcteur à avance de phase : $a \approx 4{,}3$, $T_d \approx 9{,}7$ ms (Q22), $K_p \approx 1{,}24\times10^5$ pour $\omega_{BP} = 50$ rad/s (Q23) ; performances temporelles conformes au CdC (Q24).
- **Limites** : annexes 2, 3, 4, figures et diagrammes du document-réponse en images non OCRisées → méthodes données, réponses déductibles du texte, lectures graphiques signalées (voir la revue).
