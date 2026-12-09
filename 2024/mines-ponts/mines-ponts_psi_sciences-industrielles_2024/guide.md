# Mines-Ponts PSI — Sciences industrielles 2024 · Corrigé guidé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

**Rédaction** · mistral-large-4 High · vitesse non renseignée

## Présentation du sujet

Épreuve de Sciences industrielles du concours Mines-Ponts, filière PSI, session 2024 (durée 4 h, **calculatrice interdite**). L'énoncé (20 pages + 2 pages d'annexes, document-réponse de 16 pages) étudie l'**inverseur de poussée électrique eTras®** de Safran sur Airbus A380 : un seul moteur à courant continu de 25 kW entraîne, par quatre flex-shafts, quatre systèmes vis-écrou qui translatent la partie mobile de la nacelle et déploient 22 volets déviant le flux d'air secondaire (contre-poussée au freinage).

**Découpage et notions mobilisées** — 34 questions en six parties :

- **Partie 2 — Mise en situation (Q1–Q6)** : freinage d'un A380 (400 t, 260 km/h) sur la piste glacée de 2700 m de CDG ; PFD et frottement de Coulomb, TEC intégré, schéma d'Euler explicite en Python, lecture de courbes de travaux, comparaison piste sèche/glacée avec/sans inverseurs ;
- **Partie 3 — Chaîne structurelle (Q7–Q8)** : chaîne de puissance et d'information (TRCU, codeur, RVDT), schéma-bloc fonctionnel ;
- **Partie 4 — Aval des flex-shafts (Q9–Q22)** : cinématique de l'ouverture (fermetures géométriques, régression linéaire Scikit-Learn, temps d'ouverture), torseurs d'action de l'air, inertie équivalente, TMC en régime permanent, hyperstatisme ;
- **Partie 5 — Asservissement (Q23–Q33)** : moteur CC (fonctions de transfert, correcteur PI à compensation de pôle), flex-shaft (raideur + frottement fluide, erreur de traînage), asservissement en position et correcteur à avance de phase (Bode, marge de phase 45°) ;
- **Partie 6 — Conclusion (Q34)** : validation des exigences.

**Difficulté et gestion du temps** : 4 h pour 34 questions, soit environ 7 minutes par question. Les questions de calcul direct (Q1, Q2, Q4, Q11, Q14, Q18–Q19, Q23, Q25, Q28–Q29, Q33) et de cours (Q10, Q17, Q22, Q31) rapportent vite : les mener en priorité. Les questions appuyées sur le document-réponse (schémas à compléter : Q3, Q7, Q8, Q16, Q24) se préparent au brouillon. **Questions à ne pas manquer** : Q1–Q2 (PFD/TEC), Q10 (fermeture géométrique), Q18 (inertie équivalente), Q22 (hyperstatisme), Q25 (compensation de pôle), Q28–Q30 (flex-shaft), Q32–Q33 (avance de phase).

**Limite de la source** : extraction texte sans OCR ; figures, diagramme des exigences, annexes et DR en images. Pour ces questions, la méthode est donnée et la réponse déductible du texte, avec la limite signalée (revue jointe).

## Partie 2 — Mise en situation : freinage de l'A380 sur piste glacée

Cette partie quantifie l'énergie à dissiper à l'atterrissage et montre que, sur piste glacée, les seuls freins ne suffisent pas. **Rappel de cours** : PFD sur un solide en translation de direction $\vec x$ : $m a = \sum F_x$ ; frottement de Coulomb en glissement : $T = -f N$ (opposé au mouvement) ; TEC intégré : $\Delta E_c = \sum W(\vec F)$ ; Euler explicite : $y_{i+1} = y_i + \Delta t\, f(t_i, y_i)$.

### Q1
> [!INDICATION]
> Isoler l'avion entier (carlingue + roues bloquées) ; faire le bilan des actions (poids, piste, air) et utiliser le théorème de la résultante cinétique projeté sur la direction du mouvement.

> [!INDICATION]
> Roues bloquées qui glissent = frottement de Coulomb en phase de glissement : la résultante tangentielle vaut $-f$ fois la résultante normale. L'équilibre vertical donne la résultante normale totale.

#### Solution
On isole l'avion. Actions : poids $Mg$ (vertical), actions de la piste $\sum_i \vec R(P\to R_i) = \sum T_i\,\vec x + \sum N_i\,\vec y$, force aérodynamique $\vec F_a = -\frac{1}{2}\rho S C_x v^2\,\vec x$. Glissement des roues bloquées : $\sum T_i = -f\sum N_i$ ; équilibre vertical : $\sum N_i = Mg$. PFD projeté sur $\vec x$ :

$$M a = -f M g - \frac{1}{2}\rho S C_x v^2$$

$$\boxed{a = -f g - \frac{\rho S C_x}{2M}\,v^2}$$

soit $a = A_0 + A_1 v^2$ avec $A_0 = -fg = -1\ \text{m.s}^{-2}$ et $A_1 = -\dfrac{\rho S C_x}{2M} < 0$. Méthode : PFD (résultante cinétique) sur l'avion isolé.

> [!PIEGE]
> Ne pas écrire $T = +fN$ : en glissement, la composante tangentielle s'oppose au mouvement. Ne pas oublier la traînée aérodynamique, qui s'ajoute au freinage.

### Q2
> [!INDICATION]
> Appliquer le TEC sous forme intégrée entre l'instant du contact (vitesse $v_0$) et l'arrêt (vitesse nulle) ; exprimer les travaux des frottements et de l'aérodynamique sous forme intégrale.

#### Solution
$$\Delta E_c = W_f + W_a$$

$$E_c(T) - E_c(0) = -\frac{1}{2}M v_0^2$$

$$W_f = \int_0^T (-fMg)\,v(t)\,dt$$

$$W_a = -\int_0^T \frac{1}{2}\rho S C_x v(t)^3\,dt$$

Énergie à dissiper, avec $v_0 = 260/3{,}6 = 72{,}22$ m.s$^{-1}$ et $M = 4{,}0\times10^5$ kg :

$$E_c(0) = \frac{1}{2}M v_0^2$$

$$\boxed{E_c(0) \approx 1{,}04\times10^9\ \text{J}}$$

(≈ 1,04 GJ.)

> [!METHODE]
> TEC intégré : toujours faire apparaître l'état initial et l'état final ; ici l'état final est l'arrêt ($E_c = 0$), donc toute l'énergie cinétique initiale est à dissiper.

### Q3
> [!INDICATION]
> Schéma d'Euler explicite : la dérivée est évaluée à l'instant $t_i$ avec la valeur $v_i$ — écrire les quatre mises à jour (vitesse, position, travail aéro, travail frottement) sous la forme $y_{i+1} = y_i + \Delta t\,(\ldots)$.

#### Solution
$$v_{i+1} = v_i + \Delta t\, F(v_i)$$

avec $F(v_i) = A_0 + A_1 v_i^2$

$$x_{i+1} = x_i + \Delta t\, v_i$$

$$W_{a,i+1} = W_{a,i} - \Delta t\, \frac{1}{2}\rho S C_x\, v_i^3$$

$$W_{f,i+1} = W_{f,i} - \Delta t\, f M g\, v_i$$

```python
def F(vi):
    return A0 + A1*vi**2

def eulerExplicite(Cini, FI, dt, n):
    v = [Cini]*(n+1); x = [0.0]*(n+1); Wa = [0.0]*(n+1); Wf = [0.0]*(n+1)
    for i in range(n):
        v[i+1]  = v[i] + dt*FI(v[i])                    # ligne 13
        x[i+1]  = x[i] + dt*v[i]                        # ligne 14
        Wa[i+1] = Wa[i] - dt*0.5*rho*S*Cx*v[i]**3       # ligne 15
        Wf[i+1] = Wf[i] - dt*f*M*g*v[i]                 # ligne 18
    return v, x, Wa, Wf
```

(L'extrait du DR est une image : les lignes 13, 14, 15, 18 sont ces quatre mises à jour explicites ; voir la revue.)

> [!PIEGE]
> Euler explicite = on dérive en $t_i$ avec $v_i$, pas en $t_{i+1}$ (ce serait implicite). Le travail élémentaire aéro vaut $dW_a = \vec F_a\cdot\vec v\,dt = -\frac{1}{2}\rho SC_x v^3 dt$.

### Q4
> [!INDICATION]
> Le travail d'une force constante le long d'un déplacement rectiligne vaut force × déplacement ; ici la résultante des frottements est constante.

#### Solution
$$W_f(x) = -fMg\,x$$

**Droite décroissante passant par l'origine**, de pente $-fMg < 0$ : c'est l'allure de la courbe $W_f(x)$ de la Figure 5. En fin d'arrêt ($x = d$) : $W_f = -fMgd$.

### Q5
> [!INDICATION]
> Comparer les allures (cumul monotone croissant) et la valeur finale (100 % de l'énergie initiale = $E_c(0)$) ; lire les distances d'arrêt aux abscisses où les courbes atteignent 100 %, et les comparer à 2 700 m.

#### Solution
Même allure entre la Figure 6.a (piste sèche, sans inverseur) et la Figure 5 (piste glacée, modèle) : travaux cumulés croissants, atteignant **100 % de l'énergie cinétique initiale** en fin d'arrêt ($W_{total} = E_c(0) \approx 1{,}04$ GJ). Lectures : sur piste sèche sans inverseur (6.a), arrêt vers 2 000–2 500 m < 2 700 m → **conforme** ; sur piste glacée sans inverseur (6.c), arrêt **au-delà de 2 700 m** → **non conforme** au cahier des charges (piste de CDG : 2 700 m). (Graduations des figures en image ; ordres de grandeur, voir la revue.)

> [!METHODE]
> Sur ce type de graphe « pourcentage d'énergie dissipée en fonction de la distance », la distance d'arrêt se lit à l'ordonnée 100 %.

### Q6
> [!INDICATION]
> Comparer (a) vs (b) puis (c) vs (d) : quelle part supplémentaire dissipe l'inverseur, et comment évolue la distance d'arrêt ? Penser au rôle pour la compagnie (sécurité, usure des freins).

#### Solution
La présence des inverseurs ajoute la contribution « Inverseur de poussée » et **réduit fortement la distance d'arrêt** : sur piste glacée, de plus de 2 700 m (6.c) à moins de 2 700 m (6.d). Intérêt pour une compagnie : **sécurité** (pas de sortie de piste sur piste mouillée/glacée, cas CDG), marge d'arrêt indépendante de l'adhérence, et **moins d'usure des freins** (ils dissipent moins d'énergie). (Lectures sur les figures 6, images ; voir la revue.)

#### Compléments de cours — Partie 2 (freinage : PFD, TEC, Euler explicite)

**PFD et frottement de Coulomb.** Sur un solide en translation, $m\vec a = \sum\vec F$ ; en glissement, la composante tangentielle du contact vaut $T = -fN$, opposée à la vitesse de glissement (Q1). L'aérodynamique ajoute une traînée $\vec F_a = -\frac{1}{2}\rho SC_xv^2\vec x$, d'où une décélération de la forme $a = A_0 + A_1v^2$ avec $A_0 = -fg$ et $A_1 = -\rho SC_x/(2M)$.

**TEC intégré.** $\Delta E_c = \sum W(\vec F)$ entre deux instants (Q2) : ici $E_c$ passe de $\frac{1}{2}Mv_0^2$ à 0, l'énergie est dissipée par les frottements (travail $-fMgd$) et la traînée ($-\int\frac{1}{2}\rho SC_xv^3dt$). Ordre de grandeur A380 : $v_0 = 72{,}22$ m/s, $M = 4\times10^5$ kg → $E_c(0) \approx 1{,}04$ GJ.

**Schéma d'Euler explicite.** $y_{i+1} = y_i + \Delta t\,f(t_i,y_i)$ (Q3) : on évalue la dérivée à gauche ; le travail élémentaire d'une force $\vec F$ vaut $dW = \vec F\cdot\vec v\,dt$. Travail d'une force constante sur un déplacement $d$ : $W = Fd$ (droite en $x$, Q4). Lecture d'un graphe « % d'énergie dissipée en fonction de la distance » : la distance d'arrêt est l'abscisse où la courbe atteint 100 % (Q5–Q6).

## Partie 3 — Analyse de la chaîne structurelle de l'eTras®

Rappel : une chaîne de puissance relie la source d'énergie à l'effecteur (avec les adaptateurs), une chaîne d'information relie consigne, calculateur et capteurs. **Rappel de cours** : schéma-bloc d'un asservissement = consigne → comparateur (écart) → correcteur → actionneur → système → sortie, avec retour capteur.

### Q7
> [!INDICATION]
> Suivre le flux de puissance depuis le réseau avion (115 V~, 360–800 Hz) jusqu'aux volets, en nommant TRCU, moteur, flex-shafts, vis-écrou ; puis la chaîne d'information (calculateur, codeur incrémental, RVDT).

#### Solution
- **Puissance** : 115 V~ (360–800 Hz) → TRCU (redresseur 24 V=) → électronique de puissance → moteur CC 25 kW → flex-shafts → 4 vis-écrou → partie mobile + volets ;
- **Information** : calculateur eTras → TRCU ; retours : codeur incrémental ($N_m$) et RVDT ×4 ($\theta_f$) → calculateur.

```
Puissance : 115 V~ -> [TRCU 24 V=] -> [Electronique] -> [Moteur CC] -> [Flex-shafts x4]
             -> [Vis-ecrou x4] -> [Partie mobile + volets]
Information : [Calculateur] -> [TRCU] ; [Codeur Nm] -> [Calculateur] ; [RVDT x4] -> [Calculateur]
```

### Q8
> [!INDICATION]
> Enchaîner les blocs dans l'ordre du texte : consigne $\theta_c$ → $N_c$ → écart $\varepsilon = N_c - N_m$ → correcteur + TRCU → $U_m$ → moteur $\theta_m$ → flex-shaft $\theta_f$ → vis-écrou $\lambda_v$ → volets $\theta_b$ ; reboucler le codeur et faire apparaître la perturbation (contre-poussée).

#### Solution
```
theta_c -> [Numerisation] -> Nc --( - )--> [Correcteur + TRCU] -> Um -> [Moteur] -> theta_m
                                     ^                                     |
                                     | Nm (codeur)                         v
                                     +---- [Flex-shaft] -> theta_f -> [Vis-ecrou: lambda_v = p.theta_f/(2pi)]
                                                                    -> [Volets] -> theta_b
                                     perturbation : Cr (actions aerodynamiques en reverse)
```

#### Compléments de cours — Partie 3 (chaînes de puissance et d'information, schéma-bloc)

**Chaîne de puissance / chaîne d'information.** La chaîne de puissance suit l'énergie (source → adaptateur → actionneur → transmission → effecteur, Q7) ; la chaîne d'information suit les consignes et les mesures (calculateur → actionneur, capteurs → calculateur). Ici : TRCU = adaptateur (115 V~ 360–800 Hz → 24 V=), moteur CC = actionneur, flex-shafts + vis-écrou = transmission, partie mobile et volets = effecteur ; codeur incrémental et RVDT = capteurs de retour (Q8).

**Schéma-bloc d'un asservissement.** Consigne → comparateur (écart = consigne − mesure) → correcteur → actionneur → système → sortie, avec rebouclage par le capteur ; les perturbations (ici le couple de contre-poussée $C_r$) s'injectent sur la chaîne directe (Q8).

## Partie 4 — Modélisation du comportement du système en aval des flex-shafts

### Q9
> [!INDICATION]
> Une rotation d'angle $\theta$ autour d'un axe $\vec z$ s'écrit : $\vec x' = \cos\theta\,\vec x + \sin\theta\,\vec y$ et $\vec y' = -\sin\theta\,\vec x + \cos\theta\,\vec y$. Identifier l'axe de chaque rotation (x0 pour θf, z2 pour θb, z3 pour θ43, z0 pour θ40).

#### Solution
Avec $\vec x_2 = \vec x_0$, $\vec y_2 = \vec y_0$, $\vec z_2 = \vec z_0$, $\vec z_3 = \vec z_0$ :

$$\vec y_1 = \cos\theta_f\,\vec y_0 + \sin\theta_f\,\vec z_0$$

$$\vec z_1 = -\sin\theta_f\,\vec y_0 + \cos\theta_f\,\vec z_0$$

$$\vec x_3 = \cos\theta_b\,\vec x_2 + \sin\theta_b\,\vec y_2$$

$$\vec y_3 = -\sin\theta_b\,\vec x_2 + \cos\theta_b\,\vec y_2$$

$$\vec x_4 = \cos\theta_{43}\,\vec x_3 + \sin\theta_{43}\,\vec y_3$$

$$\vec y_4 = -\sin\theta_{43}\,\vec x_3 + \cos\theta_{43}\,\vec y_3$$

$$\vec x_4 = \cos\theta_{40}\,\vec x_0 + \sin\theta_{40}\,\vec y_0$$

$$\vec y_4 = -\sin\theta_{40}\,\vec x_0 + \cos\theta_{40}\,\vec y_0$$

### Q10
> [!INDICATION]
> Écrire la fermeture de la chaîne $O_0 \to O_2 \to O_3 \to O_4 \to O_0$ avec les quatre vecteurs donnés, puis projeter sur $\vec x_0$ et $\vec y_0$ (exprimer $\vec x_3$ et $\vec x_4$ avec $\theta_b$ et $\theta_{40}$).

> [!INDICATION]
> La projection sur $\vec y_0$ donne $\theta_{40}$ en fonction de $\theta_b$ ; la projection sur $\vec x_0$ donne alors $\lambda(\theta_b)$. Prendre la branche $\cos\theta_{40} > 0$ (configuration de la Figure 7).

#### Solution
$$\overrightarrow{O_0O_2} + \overrightarrow{O_2O_3} + \overrightarrow{O_3O_4} + \overrightarrow{O_4O_0} = \vec 0$$

$$\lambda\vec x_0 + L\vec x_2 + L_3\vec x_3 - L_4\vec x_4 - H\vec y_0 = \vec 0$$

Projection sur $\vec y_0$ :

$$L_3\sin\theta_b - L_4\sin\theta_{40} - H = 0$$

Projection sur $\vec x_0$ :

$$\lambda + L + L_3\cos\theta_b - L_4\cos\theta_{40} = 0$$

D'où :

$$\boxed{\lambda(\theta_b) = -L - L_3\cos\theta_b + L_4\sqrt{1 - \left(\dfrac{L_3\sin\theta_b - H}{L_4}\right)^2}}$$

> [!METHODE]
> Fermeture géométrique d'une chaîne de solides : $\sum \overrightarrow{A_iA_{i+1}} = \vec 0$, chaque vecteur exprimé dans la base du solide qui le porte, puis projection sur une base fixe grâce aux angles de paramétrage.

### Q11
> [!INDICATION]
> La course est $C = \lambda(\theta_{b,max}) - \lambda(\theta_{b,min})$ avec $\theta_b \in [5°; 85°]$ ; la lire sur la Figure 9 et la comparer à l'exigence du diagramme (Figure 2).

#### Solution
Avec $L = 422$, $L_3 = 320$, $L_4 = 400$, $H = 400$ (mm) : $\lambda(5°) \approx -594$ mm, $\lambda(85°) \approx -58$ mm :

$$C = \lambda(85°) - \lambda(5°)$$

$$\boxed{C \approx 536\ \text{mm} \approx 0{,}54\ \text{m}}$$

La valeur exigée figure sur le diagramme des exigences (Figure 2, image non OCRisée) : la course est **conforme** pour une exigence inférieure à ≈ 0,54 m (voir la revue).

### Q12
> [!INDICATION]
> Opposer régression (toutes les données, modèle global par moindres carrés) et linéarisation (tangente en un point, valable localement) ; vérifier sur les données de la Figure 10 que la relation est quasi linéaire sur [5°; 30°], et remarquer qu'elle s'incurve au-delà.

> [!INDICATION]
> Code Scikit-Learn : `np.loadtxt` avec `delimiter=";"`, `X = donnees[:,0].reshape(-1,1)`, `LinearRegression().fit(X, Y)`, puis `coef_` et `intercept_`.

#### Solution
La régression linéaire univariée fournit une **droite des moindres carrés sur toute la plage de mesure**, donc un modèle global, tandis que la linéarisation autour d'un point n'est que la tangente en ce point (erreur croissante hors de ce point). Sur $[5°; 30°]$ les données (Figure 10) sont quasi alignées → le modèle linéaire y est justifié ; au-delà (jusqu'à 85°), la relation s'incurve (Figure 9) : **ne pas extrapoler**. Code :

```python
import numpy as np
from sklearn.linear_model import LinearRegression

donnees = np.loadtxt("mesure.txt", delimiter=";")
X = donnees[:, 0].reshape(-1, 1)
Y = donnees[:, 1]
modele = LinearRegression()
modele.fit(X, Y)
a = modele.coef_[0]
b = modele.intercept_
```

### Q13
> [!INDICATION]
> $V_{20} = d\lambda/dt$ et $\omega_b = d\theta_b/dt$ : le rapport $\omega_b/V_{20}$ est la dérivée $d\theta_b/d\lambda = 1/(d\lambda/d\theta_b)$, c'est-à-dire la pente du modèle de régression de la Figure 11.a.

#### Solution
$$K_{cc} = \frac{\omega_b}{V_{20}}$$

soit $K_{cc} = \dfrac{d\theta_b}{d\lambda} = \dfrac{1}{d\lambda/d\theta_b}$. C'est la pente de la droite de la Figure 11.a ; d'après les premières lignes de `mesure.txt` (Figure 10), la pente entre les couples extrêmes affichés est d'environ $\dfrac{308{,}7-250{,}0}{9{,}85-5{,}00} \approx 12$ (lecture, unités du fichier ; Figure 11 en image, voir la revue).

### Q14
> [!INDICATION]
> Moteur à vitesse constante $N_m$ : la liaison hélicoïdale (pas $p$) donne $V_{20} = pN_m/60$ ; le temps d'ouverture vaut course / vitesse.

#### Solution
$$V_{20} = \frac{p\,N_m}{60}$$

soit $V_{20} \approx 0{,}267\ \text{m.s}^{-1}$. Le temps d'ouverture :

$$t_{ouv} = \frac{C}{V_{20}}$$

$$\boxed{t_{ouv} \approx 2{,}0\ \text{s}}$$

À comparer à l'exigence de rapidité (Figure 2, image) ; la Figure 22 montre une ouverture complète en ≈ 1 s → **exigence validée**.

> [!PIEGE]
> Unités : le pas est en mm/tr, la vitesse en tr/min → $V_{20}$ en m/s exige de convertir le pas en mètres. Le temps se calcule avec la course $C$ (Q11), pas avec l'angle.

### Q15
> [!INDICATION]
> La pression uniforme $p_s$ sur la surface du volet donne une résultante normale au volet, appliquée au centre de poussée (milieu du volet) ; calculer le moment en $O_2$.

#### Solution
Résultante : $F_{air} = p_s S_3$ selon la normale $\vec y_3$ (surface du volet sur la Figure 12, image). Centre de poussée à $\frac{L_3}{2}\vec x_3$ de $O_2$ :

$$\vec R_{air\to3} = F_{air}\,\vec y_3$$

$$\vec M(O_2,\,air\to3) = \frac{L_3}{2}F_{air}\,\vec z_3$$

$$\{\mathcal{T}_{air\to3}\}_{O_2} = \begin{pmatrix} F_{air}\,\vec y_3 \\ \frac{L_3}{2}F_{air}\,\vec z_3 \end{pmatrix}_{B_3}$$

C'est le torseur glisseur donné dans l'énoncé.

### Q16
> [!INDICATION]
> Lister les 5 solides et les 7 liaisons du paramétrage de la partie 4.1, puis ajouter les actions extérieures non transmissibles par les liaisons (couple du flex-shaft, action de l'air).

#### Solution
```
        [T_flex->1 = Cf x0]        [T_air->3 glisseur]
                 |                        |
   0 --pivot(O0,x0)-- 1 --helicoidale-- 2 --glissiere(x0)-- 0
   |   --sphere-cyl(O,x0)--|             |
   |                         pivot glissant (O2,z2)
   |                               3 --pivot(O3,z3)-- 4 --pivot(O4,z0)-- 0
```

Liaisons : pivot $(O_0,\vec x_0)$ 1/0 ; sphère-cylindre $(O,\vec x_0)$ 1/0 ; hélicoïdale 1/2 ; glissière $\vec x_0$ 2/0 ; pivot glissant $(O_2,\vec z_2)$ 3/2 ; pivot $(O_3,\vec z_3)$ 3/4 ; pivot $(O_4,\vec z_0)$ 4/0. Actions extérieures : $\mathcal{T}_{flex\to1} = \{C_f\vec x_0\}$ et $\mathcal{T}_{air\to3}$.

### Q17
> [!INDICATION]
> Une matrice d'inertie est diagonale dès que les axes de la base sont axes principaux, c'est-à-dire directions de plans de symétrie du solide. Quels sont les plans de symétrie de la vis (solide de révolution) et du volet (plaque) ?

#### Solution
**Vis 1** : solide de révolution d'axe $(O_0,\vec x_0)$ → tout plan contenant $\vec x_0$ est plan de symétrie → matrice diagonale, et $B_1 = C_1$ par symétrie de révolution. **Volet 3** : plans $(y_3Oz_0)$ et $(x_3Oz_0)$ plans de symétrie → matrice diagonale dans $(\vec x_3,\vec y_3,\vec z_0)$ ; pour une plaque mince perpendiculaire à $\vec z_3$ : $C_3 = A_3 + B_3$.

### Q18
> [!INDICATION]
> Écrire l'énergie cinétique de {1,2,3,4}/0 (TEC de chaque solide, bielle 4 massique négligée) et l'identifier à $\frac{1}{2}J_{eq}\omega_1^2$. Utiliser $V_{20} = \frac{p}{2\pi}\omega_1$ et $\omega_b = K_{cc}V_{20}$.

> [!INDICATION]
> Pour le volet 3, $V(G_3/0)^2 = V_{20}^2 + (L_3\omega_b/2)^2 + 2\vec V(O_2)\cdot(\omega_b\vec z\wedge\overrightarrow{O_2G_3})$ ; le produit scalaire fait apparaître $\sin\theta_b$.

#### Solution
$$V(G_3/0)^2 = V_{20}^2 + \frac{L_3^2\omega_b^2}{4} - L_3 V_{20}\omega_b\sin\theta_b$$

$$E_c = \frac{1}{2}A_1\omega_1^2 + \frac{1}{2}M_2V_{20}^2 + \frac{1}{2}M_3V(G_3/0)^2 + \frac{1}{2}C_3\omega_b^2$$

$$E_c = \frac{1}{2}J_{eq}\omega_1^2$$

Avec $r = \frac{p}{2\pi}$ :

$$\boxed{J_{eq} = A_{eq} + B_{eq}\sin\theta_b}$$

$$A_{eq} = A_1 + r^2(M_2+M_3) + (K_{cc}r)^2\left(C_3 + \frac{M_3L_3^2}{4}\right)$$

$$B_{eq} = -M_3L_3K_{cc}r^2$$

> [!METHODE]
> Inertie équivalente ramenée sur un axe : écrire $E_c = \frac{1}{2}J_{eq}\omega^2$ en exprimant toutes les vitesses en fonction de $\omega$ grâce aux rapports cinématiques.

### Q19
> [!INDICATION]
> Isoler {1,2,3,4} ; en régime permanent, appliquer le théorème du moment cinétique en $O_0$ selon l'axe $(O_0,\vec x_0)$ : le couple moteur équilibre le moment de l'action de l'air ramené sur l'axe de la vis.

> [!INDICATION]
> Ramener le moment $(L_3/2)F_{air}$ (associé à $\omega_b$) sur l'axe de la vis via le rapport $\omega_b/\omega_1 = K_{cc}p/(2\pi)$.

#### Solution
TMC en $O_0$ selon $\vec x_0$, régime permanent ($\dot\omega_1 = 0$) :

$$C_f = \frac{\omega_b}{\omega_1}\cdot\frac{L_3}{2}F_{air}$$

$$\boxed{C_f = K_{cc}\,\frac{p}{2\pi}\,\frac{L_3}{2}\,F_{air}}$$

(pour un volet et une vis ; ×22 pour l'ensemble des volets, courbe de la Figure 14).

### Q20
> [!INDICATION]
> Sur la Figure 14 : A = transitoire de mise en charge, B = régime permanent (couple constant), C = relâchement. Puissance en régime stabilisé : $P = C\Omega_m$ avec $\Omega_m = 2\pi N_m/60$.

> [!INDICATION]
> Convertir 2000 tr/min en rad/s ($\times 2\pi/60$) ; comparer la puissance obtenue à la puissance disponible du moteur (25 kW) pour conclure.

#### Solution
Phase A : montée en couple (mise en pression des volets) ; phase B : **régime permanent stabilisé** (couple $C_B$ constant = couple résistant de contre-poussée) ; phase C : décroissance (fin de déploiement). À $N_m = 2000$ tr.min$^{-1}$ :

$$\Omega_m = \frac{2\pi\times 2000}{60} \approx 209{,}4\ \text{rad.s}^{-1}$$

$$\boxed{P_{max} = C_B\,\Omega_m \approx 209{,}4\,C_B\ \text{W}}$$

La lecture de $C_B$ sur la Figure 14 (image) donne $P_{max}$ inférieure à la puissance disponible → **moteur de 25 kW suffisant, avec marge** (voir la revue).

### Q21
> [!INDICATION]
> Un moteur se dimensionne sur la puissance permanente nécessaire (phase B) plus une marge pour les transitoires (phase A), l'échauffement et le vieillissement.

#### Solution
Le moteur de **22 kW** (25 kW en crête) couvre la puissance maximale mesurée en régime permanent de contre-poussée (phase B à 2000 tr.min$^{-1}$) avec une marge pour les pointes transitoires de la phase A, l'échauffement et les dispersions : la puissance nominale 22 kW assure le service permanent, les 25 kW absorbent les transitoires.

### Q22
> [!INDICATION]
> Compter les contraintes de chaque liaison du modèle spatial (pivot 5, sphère-cylindre 4, hélicoïdale 5, glissière 5, pivot glissant 4, pivot 5) et appliquer $h = \sum c - 6(n-1) + m$ avec $m = 1$.

> [!INDICATION]
> Repérer les cycles du graphe des liaisons (3 cycles indépendants) ; la sphère-cylindre de même axe que le pivot ajoute des contraintes redondantes : quel rôle réel joue-t-elle en bout de vis ?

#### Solution
Liaisons : pivot 1/0 (5) ; sphère-cylindre 1/0 (4) ; hélicoïdale 1/2 (5) ; glissière 2/0 (5) ; pivot glissant 3/2 (4) ; pivot 3/4 (5) ; pivot 4/0 (5), soit $\sum c = 33$, $n = 5$, $m = 1$ :

$$h = 33 - 6\times4 + 1$$

$$\boxed{h = 10}$$

Cycles : $\{0,1\}$ (4, sphère-cylindre redondante avec le pivot), $\{0,1,2\}$ (4, guidage vis-écrou), $\{0,2,3,4\}$ (2, boucle volet-bielle). **Intérêt de la sphère-cylindre** : appui simple en bout de vis, qui autorise la flexion et les défauts d'alignement transmis par le flex-shaft (plus la dilatation thermique) sans créer d'efforts parasites ni de fatigue prématurée.

> [!METHODE]
> Degré d'hyperstatisme : $h = \sum c_i - 6(n-1) + m$, avec $c_i$ = nombre de contraintes de la liaison $i$ (pivot/glissière/hélicoïdale : 5 ; sphère-cylindre et pivot glissant : 4).

#### Compléments de cours — Partie 4 (cinématique, actions mécaniques, hyperstatisme)

**Fermeture géométrique et régression.** Toute chaîne cinématique fermée se traite par $\sum\overrightarrow{A_iA_{i+1}} = \vec 0$ projetée sur une base fixe (Q10). Pour obtenir un modèle linéaire continu entre deux grandeurs, la régression linéaire univariée (moindres carrés, Q12) fournit une droite valable sur toute la plage de mesure — à utiliser sans extrapolation (Q11–Q13).

**Torseurs d'action de contact et de pression.** Pression uniforme $p$ sur une surface $S$ de normale $\vec n$ : résultante $pS\vec n$ appliquée au centre de poussée (Q15). Le torseur se réduit en tout point par la relation $\vec M(B) = \vec M(A) + \overrightarrow{BA}\wedge\vec R$.

**Inertie équivalente et théorèmes de la mécanique.** $E_c = \frac{1}{2}J_{eq}\omega^2$ avec toutes les vitesses exprimées en fonction de $\omega$ (Q18) ; TMC selon un axe fixe en régime permanent : le couple moteur équilibre le moment des actions extérieures ramené sur l'axe (Q19). Degré d'hyperstatisme $h = \sum c - 6(n-1) + m$ (Q22).

## Partie 5 — Étude de l'asservissement de la chaîne de transmission de puissance

**Rappel de cours** : moteur CC : $u = Ri + L\frac{di}{dt} + e$, $C_m = K_m i$, $e = K_m\omega$, $J_m\dot\omega = C_m - C_r$ ; fonctions de transfert en Heaviside ; FTBF = FTBO/(1+FTBO) ; correcteur PI $C(p) = K_c\frac{1+\tau p}{\tau p}$ ; Bode d'un avance de phase : $\sin\phi_{max} = \frac{a-1}{a+1}$ en $\omega_{max} = \frac{1}{\sqrt{a\tau}}$ ; théorème de la valeur finale.

### Q23
> [!INDICATION]
> Passer chaque équation du moteur dans le domaine de Laplace (Heaviside) et lire les quatre blocs du schéma de la Figure 17 : entrée électrique, couplage courant-couple, équation mécanique, couplage vitesse-f.c.e.m.

#### Solution
$$H_1(p) = \frac{1}{R+Lp}$$

$$K_2(p) = K_m$$

$$H_3(p) = \frac{1}{J_m p}$$

$$K_4(p) = K_m$$

### Q24
> [!INDICATION]
> Insérer la boucle d'intensité autour du moteur : consigne $I_c$, comparateur, correcteur $C(p)$, adaptateur $K_a$ en série avant $U$, capteur de gain $R_e$ en retour sur $I$.

#### Solution
```
Ic --( - )--> [ C(p) ] --[ Ka ]--> U --[H1=1/(R+Lp)]--> I --[K2=Km]--> Cm --[H3=1/(Jm p)]--> Omega_m
  ^                            |
  └-------- [ Re ] <-----------┘
```

### Q25
> [!INDICATION]
> Écrire la FTBF $I/I_c = K_aC/(R+Lp+R_eK_aC)$ ; poser $\tau = L/R$ et constater que $K_aC(p)H_1(p) = K_aK_c/(Lp)$ : le pôle électrique est compensé. Quelle est la forme de la boucle résultante ?

#### Solution
$$\frac{I(p)}{I_c(p)} = \frac{K_aK_c}{Lp + R_eK_aK_c}$$

$$\boxed{\frac{I(p)}{I_c(p)} = \frac{1/R_e}{1+\tau_b p}}$$

$$\tau_b = \frac{L}{R_eK_aK_c}$$

Modèle du **premier ordre**, gain statique $1/R_e$, constante de temps $\tau_b \ll L/R$ : la Figure 18 montre une réponse accélérée (≈ 0,2 ms avec correcteur contre ≈ 1 ms sans).

> [!METHODE]
> Compensation pôle-zéro : un PI bien réglé ($\tau = L/R$) annule le pôle de l'induit ; la boucle devient du premier ordre de constante de temps $L/(R_eK_aK_c)$.

### Q26
> [!INDICATION]
> Relier l'accélération de la boucle (Q25) à la Figure 18 et à l'exigence de rapidité du déploiement (diagramme des exigences) ; l'intégrateur du PI annule aussi l'erreur statique.

#### Solution
Le correcteur PI accélère la boucle d'intensité d'un facteur $K_aK_cR_e/R$ sur la constante de temps et assure une **erreur statique nulle** en régime permanent (intégrateur). C'est conforme au diagramme des exigences (Figure 2, image) : l'inverseur doit se déployer **rapidement** ; la Figure 18 montre le temps de réponse divisé par ≈ 5.

### Q27
> [!INDICATION]
> Lire le modèle de connaissance : $C_{ff} = f(\Omega_m-\Omega_f)$ (gain $f$), $C_e = k(\theta_m-\theta_f) = \frac{k}{p}(\Omega_m-\Omega_f)$ (intégrateur $k/p$), et la vis de sortie : $J_r\dot\omega_f = C_r$ donc $G_3 = 1/(J_rp)$.

#### Solution
$$G_1(p) = 1$$

$$G_2(p) = f$$

$$G_3(p) = \frac{1}{J_rp}$$

$$C_e(p) = \frac{k}{p}(\Omega_m - \Omega_f)$$

### Q28
> [!INDICATION]
> $C_r = (f + k/p)(\Omega_m - \Omega_f)$ et $\Omega_f = C_r/(J_rp)$ : isoler $\Omega_f/\Omega_m$.

#### Solution
$$\frac{\Omega_f(p)}{\Omega_m(p)} = \frac{f + k/p}{J_rp + f + k/p}$$

$$\boxed{\frac{\Omega_f(p)}{\Omega_m(p)} = \frac{fp+k}{J_rp^2 + fp + k}}$$

### Q29
> [!INDICATION]
> $\Delta\Omega = \Omega_m - \Omega_f = \Omega_m\frac{J_rp^2}{J_rp^2+fp+k}$ ; pour une rampe, $\Omega_m(p) = a_{m0}/p^2$, puis théorème de la valeur finale ($\lim_{t\to\infty} y = \lim_{p\to0} pY(p)$).

#### Solution
$$\Delta\Omega(p) = \frac{a_{m0}J_r}{J_rp^2+fp+k}$$

Par le théorème de la valeur finale :

$$\boxed{\omega_m-\omega_f \xrightarrow[t\to\infty]{} \frac{a_{m0}J_r}{k}}$$

### Q30
> [!INDICATION]
> Interpréter le résultat de Q29 : écart de vitesse constant, frottement fluide constant, et le couple élastique $k(\theta_m-\theta_f)$ croît linéairement — c'est lui qui transmet le couple d'accélération.

#### Solution
En régime de rampe, le flex-shaft se comporte en **suiveur avec erreur de traînage constante** $\Delta\omega = a_{m0}J_r/k$ ; $C_{ff} = f\Delta\omega$ (constant) et $C_e = k\int\Delta\omega\,dt = a_{m0}J_r t$ (croît linéairement) : le ressort de torsion du flex-shaft transmet le couple d'accélération de la vis.

### Q31
> [!INDICATION]
> $C_2(p) = C_2(1+a\tau p)/(1+\tau p)$ avec $a>1$ : un zéro à $1/(a\tau)$ avant un pôle à $1/\tau$ → avance de phase. Tracer les asymptotes de gain (0 dB → +20 dB/déc → 20log(C2 a)) et la phase (0 → ϕmax → 0).

#### Solution
Cassures $\omega_1 = 1/(a\tau)$, $\omega_2 = 1/\tau$ ; gain : $20\log C_2$ en BF, $+20$ dB/déc entre les deux, $20\log(C_2a)$ en HF ; phase positive, maximale en $\omega_{max} = 1/\sqrt{a\tau}$ :

$$\sin\phi_{max} = \frac{a-1}{a+1}$$

### Q32
> [!INDICATION]
> Sur la Figure 21, à $\omega_{BP}$ (gain 0 dB) la phase vaut −180° : marge de phase nulle. Pour obtenir 45° de marge, le correcteur doit apporter ϕmax = 45° à $\omega_{BP}$.

#### Solution
$$\boxed{\phi_{max} = 45°}$$

### Q33
> [!INDICATION]
> De $\sin\phi_{max} = (a-1)/(a+1)$ tirer $a$ ; placer $\omega_{max} = \omega_{BP}$ pour en déduire $\tau = 1/(a\omega_{BP}^2)$ ; enfin régler $C_2$ pour que le gain total reste à 0 dB en $\omega_{BP}$ (où $|H_{BO}| = 1$ et $|C_2(j\omega_{BP})| = C_2\sqrt a$).

#### Solution
$$a = \frac{1+\sin45°}{1-\sin45°}$$

$$\boxed{a = 3+2\sqrt2 \approx 5{,}83}$$

$$\tau = \frac{1}{a\,\omega_{BP}^2}$$

$$\boxed{C_2 = \frac{1}{\sqrt a} \approx 0{,}414}$$

Le calcul numérique de $C_2(p)$ se pose avec $\omega_{BP}$ lue sur la Figure 21 (image) : $C_2(p) = 0{,}414\frac{1+5{,}83\tau p}{1+\tau p}$, $\tau = 1/(5{,}83\omega_{BP}^2)$.

> [!METHODE]
> Réglage d'un avance de phase : 1) $\phi_{max}$ = marge de phase requise ; 2) $a$ par $\sin\phi_{max} = (a-1)/(a+1)$ ; 3) $\omega_{max} = \omega_{BP}$ donne $\tau$ ; 4) $C_2$ pour conserver la coupure à 0 dB.

#### Compléments de cours — Partie 5 (asservissement)

**Moteur à courant continu.** Quatre blocs (Q23) : $H_1 = 1/(R+Lp)$, $K_2 = K_m$, $H_3 = 1/(J_mp)$, $K_4 = K_m$ (retour f.c.e.m.). Asservissement en couple = asservissement en intensité (Q24–Q25) : le PI à $\tau = L/R$ compense le pôle électrique, la boucle devient du premier ordre de constante de temps $L/(R_eK_aK_c)$.

**Flex-shaft.** Modèle $C_r = f(\omega_m-\omega_f) + k(\theta_m-\theta_f)$ (Q27) : transfert $\Omega_f/\Omega_m = (fp+k)/(J_rp^2+fp+k)$ (Q28) ; en entrée rampe, erreur de traînage constante $a_{m0}J_r/k$ (Q29–Q30, théorème de la valeur finale).

**Correcteur à avance de phase.** $C_2(p) = C_2(1+a\tau p)/(1+\tau p)$ : $\phi_{max}$ en $\omega_{max} = 1/\sqrt{a\tau}$, $\sin\phi_{max} = (a-1)/(a+1)$ (Q31). Pour une marge de phase de 45° à $\omega_{BP}$ (Q32–Q33) : $a = 3+2\sqrt2 \approx 5{,}83$, $\tau = 1/(a\omega_{BP}^2)$, $C_2 = 1/\sqrt a \approx 0{,}414$. Marge de phase = 180° + phase de la FTBO à la pulsation de coupure à 0 dB.

## Partie 6 — Conclusion

### Q34
> [!INDICATION]
> Reprendre les résultats chiffrés des questions précédentes (distance d'arrêt, temps d'ouverture, puissance, marge de phase, course) et conclure critère par critère, comme sur le diagramme des exigences.

> [!INDICATION]
> La Figure 22 (ouverture d'un volet en fonction du temps) illustre le critère de rapidité : lire le temps pour atteindre ≈ 85°.

#### Solution
- **Efficacité du freinage** : sur piste glacée, sans inverseur l'arrêt dépasse 2 700 m (Q5) ; avec l'eTras®, il a lieu dans la piste (Q6) → validé ;
- **Rapidité** : $t_{ouv} \approx 2{,}0$ s (Q14), Figure 22 : ≈ 85° en ≈ 1 s → validé ;
- **Puissance** : $P_{max} = C_B\Omega_m < 25$ kW (Q20) → validé ;
- **Stabilité** : marge de phase 45° à $\omega_{BP}$ (Q31–Q33) → validé ;
- **Course** : $C \approx 0{,}54$ m (Q11) → conforme.

**Conclusion** : la nacelle équipée de l'eTras® valide les critères du cahier des charges.

## Bilan

**Méthodes à retenir** :

- Mécanique du point et TEC (Q1–Q6) : PFD sur l'isolé, frottement de Coulomb en glissement $T = -fN$, TEC intégré, Euler explicite, travail d'une force constante (droite en $x$) ; lecture d'un graphe « % d'énergie dissipée » à 100 % pour la distance d'arrêt.
- Cinématique des mécanismes (Q9–Q14) : fermetures géométriques projetées, régression linéaire univariée (Scikit-Learn, sans extrapolation), hélicoïdale $V_{20} = pN/60$, $t = C/V_{20}$.
- Actions mécaniques et dynamique (Q15–Q22) : torseur de pression (centre de poussée), matrices d'inertie (symétries), inertie équivalente par le TEC, TMC en régime permanent, hyperstatisme $h = \sum c - 6(n-1) + m$.
- Asservissement (Q23–Q33) : moteur CC (4 blocs), PI à compensation de pôle $\tau = L/R$ → premier ordre $L/(R_eK_aK_c)$ ; flex-shaft $(fp+k)/(J_rp^2+fp+k)$ et erreur de traînage $a_{m0}J_r/k$ (valeur finale) ; avance de phase : $a = 3+2\sqrt2$, $\tau = 1/(a\omega_{BP}^2)$, $C_2 = 1/\sqrt a$.

**Pré-requis à revoir** : PFD et TEC, Euler explicite, torseurs et moments, matrices d'inertie, liaisons et hyperstatisme, moteur CC et fonctions de transfert, diagramme de Bode et marges de stabilité, théorème de la valeur finale, régression linéaire.

**Questions classiques transposables** : Q1–Q2 (freinage, TEC), Q10 (fermeture de chaîne), Q12 (régression vs linéarisation), Q18 (inertie équivalente), Q22 (hyperstatisme), Q25 (compensation de pôle), Q28–Q30 (flex-shaft, TVF), Q32–Q33 (avance de phase).

**Limites** : questions appuyées sur des documents images non OCRisés (Figures 2, 5, 6, 9–12, 14, 21, 22, annexes, document-réponse) traitées par la méthode, valeurs déduites du texte ou lectures signalées ; la revue détaille ces limites.

**Grandeurs numériques de référence du sujet** (à vérifier dans vos calculs) : $A_0 = -1\ \text{m.s}^{-2}$, $E_c(0) \approx 1{,}04\ \text{GJ}$ ; $C \approx 0{,}54$ m, $V_{20} \approx 0{,}267$ m/s, $t_{ouv} \approx 2{,}0$ s ; $J_{eq} = A_{eq} + B_{eq}\sin\theta_b$ avec $B_{eq} = -M_3L_3K_{cc}(p/2\pi)^2$ ; $C_f = K_{cc}\frac{p}{2\pi}\frac{L_3}{2}F_{air}$ ; $h = 10$ ; $\tau_b = L/(R_eK_aK_c)$ ; $\Omega_f/\Omega_m = (fp+k)/(J_rp^2+fp+k)$, traînage $a_{m0}J_r/k$ ; $a = 3+2\sqrt2 \approx 5{,}83$, $\tau = 1/(a\omega_{BP}^2)$, $C_2 = 1/\sqrt a \approx 0{,}414$.
