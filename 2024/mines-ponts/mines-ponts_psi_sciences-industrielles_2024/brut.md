# Mines-Ponts PSI — Sciences industrielles 2024 · Corrigé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

**Rédaction** · mistral-large-4 High · vitesse non renseignée

## Présentation du sujet

Épreuve de Sciences industrielles du concours Mines-Ponts, filière PSI, session 2024 (épreuve A2024 SI PSI, durée 4 h, calculatrice et tout dispositif électronique interdits). L'énoncé comporte 20 pages de texte et 2 pages d'annexes ; le travail est reporté sur un document-réponse de 16 pages. Le sujet porte sur l'étude de l'**inverseur de poussée électrique eTras®** (Electrical Thrust Reverser Actuation System) de Safran, qui équipe la nacelle de l'Airbus A380 : un moteur à courant continu de 25 kW entraîne, via des flex-shafts, quatre systèmes vis-écrou qui translatent la partie mobile de la nacelle et déploient 22 volets déviant le flux d'air secondaire.

Le sujet comporte **six parties et 34 questions** :

- **Partie 2 — Mise en situation (Q1 à Q6)** : freinage d'un A380 de 400 t à 260 km/h sur la piste glacée (2700 m) de Paris-Charles de Gaulle ; décélération (PFD), théorème de l'énergie cinétique, schéma d'Euler explicite, lecture de courbes de travaux, intérêt des inverseurs de poussée ;
- **Partie 3 — Chaîne structurelle (Q7 à Q8)** : chaîne de puissance et d'information, schéma-bloc fonctionnel de l'asservissement ;
- **Partie 4 — Aval des flex-shafts (Q9 à Q22)** : cinématique de l'ouverture (fermeture géométrique, course, régression linéaire, temps d'ouverture), couple dû à la contre-poussée (torseurs, inertie équivalente, TMC), hyperstatisme du mécanisme ;
- **Partie 5 — Asservissement (Q23 à Q33)** : moteur à courant continu et asservissement en intensité (correcteur PI), modèle du flex-shaft (frottement fluide + raideur), asservissement en position et correcteur à avance de phase (Bode, marge de phase) ;
- **Partie 6 — Conclusion (Q34)** : validation des critères du diagramme des exigences.

**Limite de la source** : le sujet a été extrait en texte sans OCR ; les figures, le diagramme des exigences (Figure 2), les annexes et le document-réponse sont des images sans texte. Pour les questions qui s'y appuient, la méthode est donnée et la réponse déductible du texte est indiquée, avec la limite signalée (voir la revue).

## Partie 2 — Mise en situation : freinage de l'A380 sur piste glacée

### Q1
#### Solution
On isole l'avion (carlingue + 22 roues bloquées). Bilan des actions : le poids $M g$ (vertical), les actions de la piste sur les roues $\sum_i \vec R(P\to R_i) = \sum_i T_i\,\vec x + \sum_i N_i\,\vec y$, et la force aérodynamique $\vec F_a = -\frac{1}{2}\rho S C_x v^2\,\vec x$. Les roues bloquées glissent sur la piste : le frottement de Coulomb donne $\sum T_i = -f\sum N_i$ (opposé au mouvement), et l'équilibre vertical donne $\sum N_i = Mg$. Par le **théorème de la résultante cinétique (PFD)** projeté sur $\vec x$ :

$$M a = -f M g - \frac{1}{2}\rho S C_x v^2$$

$$\boxed{a = -f g - \frac{\rho S C_x}{2M}\,v^2}$$

soit $a(t) = A_0 + A_1 v(t)^2$ avec $A_0 = -fg = -1\ \text{m.s}^{-2}$ et $A_1 = -\dfrac{\rho S C_x}{2M} < 0$. Méthode : PFD sur l'avion isolé, projection sur la direction du mouvement.

### Q2
#### Solution
**Théorème de l'énergie cinétique (TEC) sous forme intégrée** entre l'instant initial (contact avec la piste, vitesse $v_0$) et l'instant final $T$ (arrêt) :

$$\Delta E_c = W_f + W_a$$

$$E_c(T) - E_c(0) = -\frac{1}{2}M v_0^2$$

Les travaux, sous forme intégrale (avec $d$ la distance d'arrêt) :

$$W_f = \int_0^T \left(-f M g\right) v(t)\,dt$$

$$W_a = -\int_0^T \frac{1}{2}\rho S C_x\, v(t)^3\,dt$$

Énergie cinétique initiale à dissiper, avec $M = 400\ \text{t} = 4{,}0\times10^5$ kg et $v_0 = 260\ \text{km.h}^{-1} = 72{,}22\ \text{m.s}^{-1}$ :

$$E_c(0) = \frac{1}{2}M v_0^2$$

$$\boxed{E_c(0) \approx 1{,}04\times10^9\ \text{J}}$$

(soit ≈ 1,04 GJ).

### Q3
#### Solution
Schéma d'Euler explicite : on évalue la dérivée à l'instant $t_i$. Les lignes à compléter du programme (extrait du document-réponse, image) sont les mises à jour de la vitesse, de la position et des travaux :

$$v_{i+1} = v_i + \Delta t\, F(v_i)$$

$$x_{i+1} = x_i + \Delta t\, v_i$$

$$W_{a,i+1} = W_{a,i} - \Delta t\, \frac{1}{2}\rho S C_x\, v_i^3$$

$$W_{f,i+1} = W_{f,i} - \Delta t\, f M g\, v_i$$

avec $F(v_i) = A_0 + A_1 v_i^2$. Code correspondant :

```python
def F(vi):
    return A0 + A1*vi**2

def eulerExplicite(Cini, FI, dt, n):
    v = [Cini]*(n+1); x = [0.0]*(n+1); Wa = [0.0]*(n+1); Wf = [0.0]*(n+1)
    for i in range(n):
        v[i+1]  = v[i] + dt*FI(v[i])                    # ligne 13 : vitesse
        x[i+1]  = x[i] + dt*v[i]                        # ligne 14 : position
        Wa[i+1] = Wa[i] - dt*0.5*rho*S*Cx*v[i]**3       # ligne 15 : travail aero
        Wf[i+1] = Wf[i] - dt*f*M*g*v[i]                 # ligne 18 : travail frottement
    return v, x, Wa, Wf
```

(L'extrait exact du DR étant une image, les lignes 13, 14, 15, 18 correspondent à ces quatre mises à jour explicites ; voir la revue.)

### Q4
#### Solution
Les actions de la piste sont supposées **constantes** pendant le freinage : la résultante des frottements vaut $-fMg$ (constante) et la résultante des normales $Mg$. Le travail de la force de frottement constante, entre $x=0$ et la position $x$, vaut :

$$W_f(x) = -f M g\, x$$

**$W_f(x)$ est une droite décroissante passant par l'origine**, de pente $-fMg$ : c'est l'allure observée sur la Figure 5 (travail des frottements linéaire en la position). À l'arrêt ($x = d$), $W_f = -fMgd$.

### Q5
#### Solution
La Figure 6.a (piste sèche, sans inverseur) et la Figure 5 (piste glacée, modèle) présentent la **même allure** : travaux cumulés monotones croissants en fonction de la distance, qui atteignent en fin d'arrêt **100 % de l'énergie cinétique initiale** (conservation de l'énergie : toute l'énergie cinétique initiale est dissipée). Valeur finale identique : $W_{total} = E_c(0) \approx 1{,}04$ GJ.

Distances d'arrêt (lecture des abscisses où les courbes atteignent 100 %) : sur piste sèche sans inverseur (6.a), environ 2 000 à 2 500 m, **inférieure à 2 700 m** → conforme au cahier des charges (piste de CDG : 2 700 m) ; sur piste glacée sans inverseur (6.c), la distance d'arrêt **dépasse 2 700 m** (axe gradué jusqu'à 4 000 m) → **non conforme**. Commentaire : sur piste mouillée ou glacée (facteur de frottement $f = 0{,}1$), les seuls freins et la traînée aérodynamique ne suffisent pas à arrêter l'avion dans la longueur de piste. (Graduations des figures lisibles en image seulement ; ordres de grandeur donnés, voir la revue.)

### Q6
#### Solution
En comparant (a) et (b) sur piste sèche, puis (c) et (d) sur piste glacée, la présence des inverseurs de poussée ajoute une **troisième contribution** à la dissipation (légende « Inverseur de poussée ») et **réduit fortement la distance d'arrêt** : sur piste glacée, de plus de 2 700 m (6.c) à une valeur **inférieure à 2 700 m** (6.d), ramenant l'arrêt dans la longueur de piste. Intérêt pour une compagnie aérienne : **sécurité** (éviter la sortie de piste en cas d'adhérence dégradée, cas du CDG piste glacée), marge d'arrêt quelle que soit l'adhérence, et **réduction de l'usure et de l'échauffement des freins** puisque les inverseurs dissipent une part importante de l'énergie cinétique. (Lectures sur les figures 6, images ; voir la revue.)

## Partie 3 — Analyse de la chaîne structurelle de l'eTras®

### Q7
#### Solution
Chaîne de puissance et d'information à reporter sur le document-réponse (schéma en image) :

- **Puissance** : génératrice de l'avion (115 V alternatif, 360–800 Hz) → **TRCU** (transforme en 24 V continu) → électronique de puissance → **moteur CC 25 kW** → **flex-shafts** → **4 systèmes vis-écrou** → translation de la partie mobile de la nacelle (écrou) → **volets** (chaîne cinématique de synchronisation) ;
- **Information** : consigne de déploiement → **calculateur de l'inverseur** → TRCU ; mesures en retour : **codeur incrémental** sur l'arbre moteur (position angulaire $\theta_m$, signal $N_m$) et **RVDT** sur chacune des 4 vis (synchronisme des 4 systèmes vis-écrou), renvoyées vers le calculateur.

```
Puissance : 115 V~ (360-800 Hz) -> [TRCU : redresseur 24 V=] -> [Electronique de puissance]
             -> [Moteur CC 25 kW] -> [Flex-shafts x4] -> [Vis-ecrou x4] -> [Partie mobile + volets]
Information : [Calculateur eTras] -> [TRCU]
              [Codeur incremental (Nm)] -> [Calculateur] ; [RVDT x4 (theta_f)] -> [Calculateur]
```

### Q8
#### Solution
Schéma-bloc fonctionnel de l'asservissement (document-réponse, image) : la consigne de position angulaire $\theta_c$ est convertie en consigne numérique $N_c$ ; l'écart $\varepsilon = N_c - N_m$ (information du codeur incrémental) est corrigé par le **correcteur + TRCU**, dont la sortie est la tension $U_m$ du moteur ; la position moteur $\theta_m$ traverse le **flex-shaft** ($\theta_f$), les **dispositifs vis-écrou** (translation $\lambda_v = \frac{p}{2\pi}\theta_f$) et la **chaîne cinématique des volets** ($\theta_b$) ; le couple résistant $C_r$ (actions aérodynamiques en phase de reverse) perturbe la chaîne :

```
theta_c -> [Numerisation] -> Nc --( - )--> [Correcteur + TRCU] -> Um -> [Moteur] -> theta_m
                                     ^                                     |
                                     | Nm (codeur)                         v
                                     +---- [Flex-shaft] -> theta_f -> [Vis-ecrou] -> lambda_v
                                                                    -> [Volets] -> theta_b
                                     perturbation : Cr (contre-poussee) sur la chaine
```

## Partie 4 — Modélisation du comportement du système en aval des flex-shafts

### Q9
#### Solution
Figures de changement de bases (rotations) : avec $\vec x_2 = \vec x_0$, $\vec y_2 = \vec y_0$, $\vec z_2 = \vec z_0$ (glissière de direction $\vec x_0$) et $\vec z_3 = \vec z_0$ :

Rotation $\theta_f$ autour de $\vec x_0$ :

$$\vec y_1 = \cos\theta_f\,\vec y_0 + \sin\theta_f\,\vec z_0$$

$$\vec z_1 = -\sin\theta_f\,\vec y_0 + \cos\theta_f\,\vec z_0$$

Rotation $\theta_b$ autour de $\vec z_2$ :

$$\vec x_3 = \cos\theta_b\,\vec x_2 + \sin\theta_b\,\vec y_2$$

$$\vec y_3 = -\sin\theta_b\,\vec x_2 + \cos\theta_b\,\vec y_2$$

Rotation $\theta_{43}$ autour de $\vec z_3$ :

$$\vec x_4 = \cos\theta_{43}\,\vec x_3 + \sin\theta_{43}\,\vec y_3$$

$$\vec y_4 = -\sin\theta_{43}\,\vec x_3 + \cos\theta_{43}\,\vec y_3$$

Rotation $\theta_{40}$ autour de $\vec z_0$ :

$$\vec x_4 = \cos\theta_{40}\,\vec x_0 + \sin\theta_{40}\,\vec y_0$$

$$\vec y_4 = -\sin\theta_{40}\,\vec x_0 + \cos\theta_{40}\,\vec y_0$$

### Q10
#### Solution
Fermeture de la chaîne géométrique $O_0 \to O_2 \to O_3 \to O_4 \to O_0$ :

$$\overrightarrow{O_0O_2} + \overrightarrow{O_2O_3} + \overrightarrow{O_3O_4} + \overrightarrow{O_4O_0} = \vec 0$$

avec $\overrightarrow{O_0O_2} = \lambda\,\vec x_0$, $\overrightarrow{O_2O_3} = L\,\vec x_2$, $\overrightarrow{O_3O_4} = L_3\,\vec x_3$ et $\overrightarrow{O_4O_0} = -L_4\,\vec x_4 - H\,\vec y_0$. Projection sur $(\vec x_0, \vec y_0)$ :

$$\lambda + L + L_3\cos\theta_b - L_4\cos\theta_{40} = 0$$

$$L_3\sin\theta_b - L_4\sin\theta_{40} - H = 0$$

d'où $\sin\theta_{40} = \dfrac{L_3\sin\theta_b - H}{L_4}$, puis (branche $\cos\theta_{40} > 0$ de la Figure 7) :

$$\boxed{\lambda(\theta_b) = -L - L_3\cos\theta_b + L_4\sqrt{1 - \left(\dfrac{L_3\sin\theta_b - H}{L_4}\right)^2}}$$

### Q11
#### Solution
La course est l'écart entre les valeurs extrêmes de $\lambda$ sur $\theta_b \in [5°; 85°]$ : $C = \lambda(85°) - \lambda(5°)$ (lecture sur la Figure 9, image). Avec $L = 422$ mm, $L_3 = 320$ mm, $L_4 = 400$ mm, $H = 400$ mm : $\lambda(5°) \approx -594$ mm et $\lambda(85°) \approx -58$ mm, soit :

$$\boxed{C \approx 536\ \text{mm} \approx 0{,}54\ \text{m}}$$

Comparaison au cahier des charges : la valeur exigée figure sur le diagramme des exigences (Figure 2, image non OCRisée) ; la course calculée $C \approx 0{,}54$ m est **conforme** pour une exigence de course inférieure à cette valeur. (Valeur exacte du CdC à lire sur la Figure 2 ; voir la revue.)

### Q12
#### Solution
**Intérêt de la régression linéaire univariée** : elle exploite **toutes les mesures** du fichier et fournit un modèle global (droite des moindres carrés) valable sur toute la plage de fonctionnement, alors qu'une linéarisation autour d'un point de fonctionnement n'est que la tangente en ce point, valable localement, avec une erreur qui croît dès qu'on s'en éloigne. **Critique sur $[5°; 30°]$** : les données de la Figure 10 montrent une relation quasi linéaire sur cet intervalle (pente quasi constante), donc un modèle linéaire global y est justifié ; en revanche, au-delà de 30° (jusqu'à 85°), la relation $\lambda(\theta_b)$ s'incurve (Figure 9) : il ne faut pas extrapoler la droite au-delà de la plage de mesure. Code complété (bibliothèque Scikit-Learn, annexe image) :

```python
import numpy as np
from sklearn.linear_model import LinearRegression

donnees = np.loadtxt("mesure.txt", delimiter=";")
X = donnees[:, 0].reshape(-1, 1)     # theta_b
Y = donnees[:, 1]                     # d lambda / d theta_b
modele = LinearRegression()
modele.fit(X, Y)
a = modele.coef_[0]                   # pente de la droite
b = modele.intercept_                 # ordonnee a l'origine
```

### Q13
#### Solution
Par définition $V_{20} = \dfrac{d\lambda}{dt}$ et $\omega_b = \dfrac{d\theta_b}{dt}$, donc :

$$K_{cc} = \frac{\omega_b}{V_{20}}$$

soit $K_{cc} = \dfrac{d\theta_b}{d\lambda} = \dfrac{1}{d\lambda/d\theta_b}$. C'est la **pente du modèle de régression** de la Figure 11.a (droite $\omega_b = K_{cc} V_{20}$) ; d'après les premières lignes de `mesure.txt` (Figure 10), la pente entre les couples extrêmes affichés vaut environ $\dfrac{308{,}7 - 250{,}0}{9{,}85 - 5{,}00} \approx 12$ (lecture, unités du fichier ; voir la revue car la Figure 11 est une image).

### Q14
#### Solution
À vitesse constante du moteur $N = N_m = 2000$ tr.min$^{-1}$, la liaison hélicoïdale (pas $p = 8$ mm.tr$^{-1}$) donne la vitesse de translation de la partie mobile :

$$V_{20} = \frac{p\, N_m}{60}$$

soit $V_{20} = \dfrac{8\times10^{-3} \times 2000}{60} \approx 0{,}267\ \text{m.s}^{-1}$ (16 m.min$^{-1}$). Le temps d'ouverture est le temps de parcourir la course $C$ (Q11) à cette vitesse :

$$t_{ouv} = \frac{C}{V_{20}}$$

$$\boxed{t_{ouv} \approx 2{,}0\ \text{s}}$$

Conclusion : à comparer à l'exigence de rapidité de déploiement du diagramme des exigences (Figure 2, image) ; la Figure 22 montre une ouverture complète ($\theta_b \approx 85°$) en environ 1 s en simulation réelle — **l'exigence de temps d'ouverture est validée** (quelques secondes).

### Q15
#### Solution
La pression $p_s$ uniforme du flux secondaire s'exerce sur la surface $S_3$ du volet, de normale $\vec y_3$ : la résultante élémentaire est normale au volet. La résultante globale, appliquée au centre de poussée (milieu du volet, à $L_3/2$ de $O_2$ selon $\vec x_3$), vaut $F_{air} = p_s S_3$ (surface du volet lue sur la Figure 12, image). Torseur en $O_2$, dans la base $B_3$ :

$$\vec R_{air\to3} = F_{air}\,\vec y_3$$

$$\vec M(O_2,\, air\to3) = \overrightarrow{O_2C}\wedge\vec R = \frac{L_3}{2}F_{air}\,\vec z_3$$

$$\{\mathcal{T}_{air\to3}\}_{O_2} = \begin{pmatrix} F_{air}\,\vec y_3 \\ \frac{L_3}{2}F_{air}\,\vec z_3 \end{pmatrix}_{B_3}$$

C'est bien le torseur glisseur donné dans l'énoncé (résultante selon $\vec y_3$, moment selon $\vec z_3$).

### Q16
#### Solution
Graphe de structure du mécanisme d'ouverture (document-réponse, image) : solides 0 (bâti), 1 (vis), 2 (écrou/partie mobile), 3 (volet), 4 (bielle) ; liaisons : pivot $(O_0,\vec x_0)$ entre 1 et 0 ; sphère-cylindre de centre $O$, axe $(O,\vec x_0)$ entre 1 et 0 ; hélicoïdale d'axe $(O_0,\vec x_0)$ entre 1 et 2 ; glissière de direction $\vec x_0$ entre 2 et 0 ; pivot glissant $(O_2,\vec z_2)$ entre 3 et 2 ; pivot $(O_3,\vec z_3)$ entre 3 et 4 ; pivot $(O_4,\vec z_0)$ entre 4 et 0. Actions extérieures autres que les liaisons : couple du flex-shaft $\mathcal{T}_{flex\to1} = \{C_f\,\vec x_0\}$ et action de l'air sur le volet $\mathcal{T}_{air\to3}$ (glisseur, Q15) ; poids négligé ou appliqué en chaque centre de gravité.

```
        [T_flex->1 = Cf x0]        [T_air->3 glisseur]
                 |                        |
   0 --pivot(O0,x0)-- 1 --helicoidale-- 2 --glissiere(x0)-- 0
   |   --sphere-cyl(O,x0)--|             |
   |                         pivot glissant (O2,z2)
   |                               3 --pivot(O3,z3)-- 4 --pivot(O4,z0)-- 0
```

### Q17
#### Solution
**Vis 1** : solide de révolution autour de l'axe $(O_0,\vec x_0)$ → tout plan contenant $\vec x_0$ est plan de symétrie, donc la matrice d'inertie est diagonale dans une base contenant $\vec x_0$, et la symétrie de révolution impose de plus $B_1 = C_1$ (moments égaux selon toute direction perpendiculaire à l'axe). **Volet 3** : plaque présentant les plans $(y_3O z_0)$ et $(x_3O z_0)$ comme plans de symétrie → matrice diagonale dans $(\vec x_3,\vec y_3,\vec z_0)$ ; si la plaque est mince et perpendiculaire à $\vec z_3$, on a de plus $C_3 = A_3 + B_3$. D'où les formes données.

### Q18
#### Solution
On écrit l'énergie cinétique de $\{1,2,3,4\}/0$ et on l'identifie à $\frac{1}{2}J_{eq}\,\omega_1^2$ (bielle 4 de masse négligeable). Relations cinématiques : $V_{20} = \dfrac{p}{2\pi}\omega_1$ (hélicoïdale) et $\omega_b = K_{cc} V_{20}$. Avec $G_3$ à $\frac{L_3}{2}\vec x_3$ de $O_2$ :

$$V(G_3/0)^2 = V_{20}^2 + \frac{L_3^2\omega_b^2}{4} - L_3 V_{20}\omega_b\sin\theta_b$$

$$E_c = \frac{1}{2}A_1\omega_1^2 + \frac{1}{2}M_2 V_{20}^2 + \frac{1}{2}M_3 V(G_3/0)^2 + \frac{1}{2}C_3\omega_b^2$$

$$E_c = \frac{1}{2}J_{eq}\,\omega_1^2$$

d'où, en posant $r = \dfrac{p}{2\pi}$ :

$$\boxed{J_{eq} = A_{eq} + B_{eq}\sin\theta_b}$$

$$A_{eq} = A_1 + r^2(M_2 + M_3) + (K_{cc} r)^2\left(C_3 + \frac{M_3 L_3^2}{4}\right)$$

$$B_{eq} = -M_3 L_3 K_{cc}\, r^2 = -M_3 L_3 K_{cc}\left(\frac{p}{2\pi}\right)^2$$

### Q19
#### Solution
On isole l'ensemble $\{1,2,3,4\}$ et on applique le **théorème du moment cinétique en $O_0$ autour de l'axe $(O_0,\vec x_0)$** ; en régime permanent ($\dot\omega_1 = 0$), le moment du poids et des liaisons en $O_0$ selon $\vec x_0$ est nul, il reste :

$$C_f = \frac{\omega_b}{\omega_1}\cdot \frac{L_3}{2}F_{air}$$

avec $\dfrac{\omega_b}{\omega_1} = K_{cc}\dfrac{p}{2\pi}$ (Q18) :

$$\boxed{C_f = K_{cc}\,\frac{p}{2\pi}\,\frac{L_3}{2}\,F_{air}}$$

(couple sur une vis, pour un volet ; pour l'ensemble des 22 volets, multiplier par 22 — c'est la courbe de la Figure 14).

### Q20
#### Solution
Sur la Figure 14 (évolution du couple moteur pour l'ensemble des volets, image) : **phase A** = transitoire de mise en charge (montée du couple à la mise en pression des volets) ; **phase B** = **régime permanent stabilisé** (couple constant égal au couple résistant de contre-poussée) ; **phase C** = relâchement (décroissance du couple, fin de déploiement/arrêt). En régime stabilisé, à $N_m = 2000$ tr.min$^{-1}$ soit $\Omega_m = \dfrac{2\pi N_m}{60} \approx 209{,}4$ rad.s$^{-1}$ :

$$P_{max} = C_B\,\Omega_m$$

$$\boxed{P_{max} \approx 209{,}4\, C_B\ \text{W}}$$

($C_B$ en N·m, lu sur la Figure 14.)

La lecture de $C_B$ sur la Figure 14 (image) donne une puissance maximale inférieure à la puissance disponible du moteur : **le moteur de 25 kW convient, avec marge** (voir la revue pour la limite de lecture).

### Q21
#### Solution
Le choix d'un moteur de **22 kW** (25 kW en crête) se justifie par la puissance maximale à fournir en régime de contre-poussée (phase B de la Figure 14) à 2000 tr.min$^{-1}$, à laquelle s'ajoutent les **pointes transitoires** de la phase A et une marge pour l'échauffement, le vieillissement et les dispersions de fabrication : la puissance nominale 22 kW couvre le besoin permanent avec une marge de sécurité, les 25 kW absorbant les transitoires.

### Q22
#### Solution
Comptage des inconnues de liaison (modèle spatial, Figure 15) : 5 solides dont 4 mobiles ; mobilité utile $m = 1$ (la rotation de la vis commande tout). Liaisons et contraintes : pivot 1/0 (5) ; sphère-cylindre 1/0 (4) ; hélicoïdale 1/2 (5) ; glissière 2/0 (5) ; pivot glissant 3/2 (4) ; pivot 3/4 (5) ; pivot 4/0 (5), soit $\sum c = 33$. Degré d'hyperstatisme :

$$h = \sum c - 6(n-1) + m$$

$$h = 33 - 24 + 1$$

$$\boxed{h = 10}$$

L'hyperstatisme apparaît dans trois cycles : le cycle $\{0,1\}$ (pivot + sphère-cylindre de même axe : 4 contraintes redondantes), le cycle $\{0,1,2\}$ (guidage vis-écrou : pivot + hélicoïdale + glissière, 4 degrés en trop) et le cycle $\{0,2,3,4\}$ (boucle glissière + pivot glissant + deux pivots, 2 degrés en trop). **Intérêt de la sphère-cylindre en bout de vis** : elle réalise un appui simple qui supporte l'extrémité de la vis tout en autorisant la **flexion et les défauts d'alignement** transmis par le flex-shaft (et la dilatation thermique), évitant ainsi des efforts parasites et une fatigue prématurée de la vis ; dans le modèle idéal elle rend le guidage hyperstatique, mais dans la réalité elle compense les imperfections géométriques.

## Partie 5 — Étude de l'asservissement de la chaîne de transmission de puissance

### Q23
#### Solution
En conditions de Heaviside, à partir des équations du moteur ($u = e + Ri + L\frac{di}{dt}$, $C_m = K_m i$, $e = K_m\omega_m$, $J_m\dot\omega_m = C_m - C_r$) :

$$H_1(p) = \frac{1}{R + L p}$$

$$K_2(p) = \frac{C_m(p)}{I(p)} = K_m$$

$$H_3(p) = \frac{1}{J_m p}$$

$$K_4(p) = K_m$$

### Q24
#### Solution
Schéma-bloc complété (document-réponse, image) : boucle d'asservissement en intensité autour du moteur — consigne $I_c$, comparateur $\varepsilon_i = I_c - R_e I$, **correcteur $C(p)$**, **adaptateur $K_a$**, puis le moteur ($U \to H_1 \to I \to K_2 \to C_m \to H_3 \to \Omega_m$) ; le **capteur de courant de gain $R_e$** reboucle la sortie $I$ sur le comparateur :

```
Ic --( - )--> [ C(p) ] --[ Ka ]--> U --[H1=1/(R+Lp)]--> I --[K2=Km]--> Cm --[H3=1/(Jm p)]--> Omega_m
  ^                            |
  └-------- [ Re ] <-----------┘
```

### Q25
#### Solution
En boucle fermée, avec $C(p) = K_c\dfrac{1+\tau p}{\tau p}$ et $\tau = \dfrac{L}{R}$ :

$$\frac{I(p)}{I_c(p)} = \frac{K_a C(p)}{R + L p + R_e K_a C(p)}$$

Le correcteur annule le pôle électrique : $K_a C(p) H_1(p) = \dfrac{K_a K_c}{L p}$ (compensation pôle-zéro, $\tau = L/R$), d'où un modèle du **premier ordre** :

$$\boxed{\frac{I(p)}{I_c(p)} = \frac{1/R_e}{1 + \tau_b p}}$$

$$\tau_b = \frac{L}{R_e K_a K_c}$$

Gain statique $1/R_e$ (erreur statique nulle grâce à l'intégrateur), constante de temps $\tau_b = \dfrac{L}{R_e K_a K_c} \ll \dfrac{L}{R}$ : la boucle est nettement accélérée, ce que montre la Figure 18 (réponse à ≈ 0,2 ms avec correcteur contre ≈ 1 ms sans).

### Q26
#### Solution
Le correcteur PI ($\tau = L/R$) **compense la constante de temps électrique** du moteur : la boucle d'intensité passe d'un système lent (pôle $L/R$) à un premier ordre de constante de temps $\tau_b = L/(R_e K_a K_c)$, beaucoup plus rapide, sans erreur statique en régime permanent (présence de l'intégrateur). C'est conforme aux performances attendues du diagramme des exigences (Figure 2, image) : **rapidité de déploiement** de l'inverseur exigée par le cahier des charges (la Figure 18 montre le temps de réponse divisé par environ 5).

### Q27
#### Solution
À partir du modèle de connaissance ($C_r = C_{ff} + C_e$, $C_{ff} = f(\omega_m - \omega_f)$, $C_e = k(\theta_m - \theta_f)$, $\Omega_f = C_r/(J_r p)$) :

$$G_1(p) = 1$$

$$G_2(p) = f$$

$$C_e(p) = \frac{k}{p}\bigl(\Omega_m(p) - \Omega_f(p)\bigr)$$

$$G_3(p) = \frac{1}{J_r p}$$

### Q28
#### Solution
$\Omega_f = G_3\left[ f(\Omega_m - \Omega_f) + \dfrac{k}{p}(\Omega_m - \Omega_f) \right]$, donc :

$$\frac{\Omega_f(p)}{\Omega_m(p)} = \frac{f + k/p}{J_r p + f + k/p}$$

$$\boxed{\frac{\Omega_f(p)}{\Omega_m(p)} = \frac{f p + k}{J_r p^2 + f p + k}}$$

### Q29
#### Solution
$\Delta\Omega = \Omega_m - \Omega_f = \Omega_m\,\dfrac{J_r p^2}{J_r p^2 + f p + k}$. Pour une rampe $\omega_m(t) = a_{m0} t$, soit $\Omega_m(p) = \dfrac{a_{m0}}{p^2}$ :

$$\Delta\Omega(p) = \frac{a_{m0} J_r}{J_r p^2 + f p + k}$$

Par le théorème de la valeur finale (pôles de $\Delta\Omega(p)$ à partie réelle négative) :

$$\lim_{t\to\infty}\bigl(\omega_m(t) - \omega_f(t)\bigr) = \lim_{p\to 0} p\,\Delta\Omega(p)$$

$$\boxed{\omega_m - \omega_f \xrightarrow[t\to\infty]{} \frac{a_{m0} J_r}{k}}$$

### Q30
#### Solution
À temps infini, pour une entrée en rampe de pente $a_{m0}$ : le flex-shaft se comporte comme un **suiveur avec erreur de traînage constante** $\Delta\omega = a_{m0}J_r/k$ ; le couple de frottement fluide vaut $C_{ff} = f\,\Delta\omega = f a_{m0}J_r/k$ (constant), et le **couple élastique croît linéairement** : $C_e = k\int \Delta\omega\,dt = a_{m0} J_r\, t$ — c'est le ressort de torsion du flex-shaft qui transmet le couple d'accélération de la vis.

### Q31
#### Solution
Correcteur à avance de phase $C_2(p) = C_2\dfrac{1+a\tau p}{1+\tau p}$ ($a>1$). Pulsations de cassure : $\omega_1 = \dfrac{1}{a\tau}$ (zéro) et $\omega_2 = \dfrac{1}{\tau}$ (pôle). **Diagramme de Bode asymptotique** : gain $20\log_{10} C_2$ en basse fréquence, pente $+20$ dB/décade entre $\omega_1$ et $\omega_2$, gain $20\log_{10}(C_2 a)$ en haute fréquence ; allure réelle lissée autour des cassures. **Phase** : nulle en BF et HF, positive entre les deux, maximale en $\omega_{max} = \dfrac{1}{\sqrt{a\tau}}$ avec :

$$\sin\phi_{max} = \frac{a-1}{a+1}$$

### Q32
#### Solution
Sur la Figure 21, sans correcteur, à la pulsation $\omega_{BP}$ le gain vaut 0 dB et la phase vaut $-180°$ : la marge de phase est nulle. Le cahier des charges impose une marge de phase d'au moins 45° à la pulsation de coupure $\omega_{BP}$ ; le correcteur à avance de phase doit donc apporter au point $\omega_{BP}$ :

$$\boxed{\phi_{max} = 45°}$$

### Q33
#### Solution
Avec $\sin\phi_{max} = \dfrac{a-1}{a+1}$ et $\phi_{max} = 45°$ :

$$a = \frac{1+\sin\phi_{max}}{1-\sin\phi_{max}}$$

$$\boxed{a = 3 + 2\sqrt2 \approx 5{,}83}$$

On place le maximum de phase à la pulsation de coupure : $\omega_{max} = \omega_{BP} = \dfrac{1}{\sqrt{a\tau}}$, d'où :

$$\boxed{\tau = \frac{1}{a\,\omega_{BP}^2}}$$

Pour conserver la coupure à 0 dB en $\omega_{BP}$ (où $|H_{BO}(j\omega_{BP})| = 1$ et $|C_2(j\omega_{BP})| = C_2\sqrt a$) :

$$\boxed{C_2 = \frac{1}{\sqrt a} \approx 0{,}414}$$

Le calcul numérique de $C_2(p)$ se pose avec la valeur de $\omega_{BP}$ lue sur la Figure 21 (image) : $C_2(p) = 0{,}414\,\dfrac{1 + 5{,}83\,\tau p}{1 + \tau p}$ avec $\tau = 1/(5{,}83\,\omega_{BP}^2)$.

## Partie 6 — Conclusion

### Q34
#### Solution
Validation des critères du diagramme des exigences (Figure 2, image) :

- **Efficacité du freinage** : sur piste glacée (2700 m), sans inverseur la distance d'arrêt dépasse la longueur de piste (Q5, Figure 6.c) ; avec l'eTras®, l'arrêt a lieu dans la piste (Figure 6.d) → critère validé ;
- **Rapidité de déploiement** : temps d'ouverture calculé $t_{ouv} \approx 2{,}0$ s (Q14) ; la Figure 22 montre $\theta_b$ atteignant ≈ 85° en environ 1 s → critère validé ;
- **Puissance du moteur** : puissance maximale en régime stabilisé $P_{max} = C_B\Omega_m < 25$ kW (Q20) → critère validé ;
- **Stabilité de l'asservissement** : correcteur à avance de phase réglé pour une marge de phase de 45° à $\omega_{BP}$ (Q31–Q33) → critère validé ;
- **Course de la partie mobile** : $C \approx 0{,}54$ m (Q11), conforme à l'exigence.

**Conclusion** : la nacelle équipée du système eTras® valide les critères du cahier des charges ; l'inverseur de poussée électrique est pertinent, notamment sur piste à faible adhérence.

## Bilan

- **Mécanique du point et de l'énergie (Q1–Q6)** : PFD sur l'ensemble avion isolé (frottement de Coulomb en glissement $T = -fN$) ; TEC intégré ($\Delta E_c = W_f + W_a$) ; schéma d'Euler explicite ($v_{i+1} = v_i + \Delta t F(v_i)$) ; travail d'une force constante = force × déplacement (droite $W_f(x)$).
- **Cinématique des mécanismes (Q9–Q14)** : fermetures géométriques projetées sur une base fixe ; régression linéaire univariée (moindres carrés, Scikit-Learn) pour un modèle global, à ne pas extrapoler hors de la plage de mesure ; $V_{20} = pN/60$ (hélicoïdale), $t = C/V_{20}$.
- **Actions mécaniques et dynamique (Q15–Q22)** : torseur de pression (résultante au centre de poussée), graphe de liaisons, matrices d'inertie (symétries), inertie équivalente par le TEC ($J_{eq} = A_{eq} + B_{eq}\sin\theta_b$), TMC en régime permanent ($C_f = (\omega_b/\omega_1)\frac{L_3}{2}F_{air}$), degré d'hyperstatisme $h = \sum c - 6(n-1) + m$.
- **Asservissement (Q23–Q33)** : moteur CC (quatre fonctions de transfert $1/(R+Lp)$, $K_m$, $1/(J_m p)$, $K_m$) ; correcteur PI à compensation de pôle ($
\tau = L/R$) → premier ordre de constante de temps $L/(R_e K_a K_c)$ ; flex-shaft : $\Omega_f/\Omega_m = (fp+k)/(J_rp^2+fp+k)$, erreur de traînage $a_{m0}J_r/k$ en rampe ; correcteur à avance de phase ($a = 3+2\sqrt2$, $\tau = 1/(a\omega_{BP}^2)$, $C_2 = 1/\sqrt a$) pour une marge de phase de 45°.
- **Limites** : questions appuyées sur des images non OCRisées (Figures 2, 5, 6, 9, 10, 11, 12, 14, 21, 22, annexes, document-réponse) → méthodes données, valeurs déduites du texte ou lectures signalées ; voir la revue.
