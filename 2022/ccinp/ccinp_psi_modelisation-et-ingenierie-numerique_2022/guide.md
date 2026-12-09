# CCINP PSI — Modélisation et ingénierie numérique 2022 · Corrigé guidé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

**Rédaction** · mistral-large-4 High · vitesse non renseignée

## Présentation du sujet

Épreuve spécifique de la filière PSI (PSI3MO) du concours CCINP, session 2022 : **4 heures, calculatrices interdites**, sujet de 16 pages en **trois parties indépendantes** et **37 questions**, sur un thème unique : la **modélisation de la prévention des tsunamis** (détection sismique, localisation de l'épicentre, propagation de l'onde en mer).

**Découpage et notions mobilisées** :

- **Partie I — Les sismomètres (Q1–Q18)** : électromagnétisme (force de Laplace, f.e.m. induite, loi de Lenz), modèle masse-ressort-amortisseur du sismomètre vertical, équation différentielle du mouvement relatif, transformée de Laplace, fonction de transfert **passe-haut du second ordre**, diagramme de Bode (figure 6), réponse harmonique, réglage de $\omega_0$ et $\xi$ pour satisfaire l'exigence 0,1–100 Hz (tableau 1) ;
- **Partie II — Localisation du séisme (Q19–Q24)** : géométrie (cercles, droites), algèbre linéaire : système $AX = R$ de rang 2, conditionnement $\lVert A' \rVert \lVert A'^{-1} \rVert$, pseudo-inverse $A^+ = ({}^t\!A A)^{-1}\,{}^t\!A$ et moindres carrés ;
- **Partie III — Propagation d'un tsunami (Q25–Q37)** : mécanique des fluides parfait incompressible en eau peu profonde ($h/\lambda \ll 1$), pression hydrostatique, bilan de masse sur une tranche, équation de d'Alembert, célérité $c = \sqrt{gh}$, non-dispersion, amplification côtière, intégration numérique (méthode des rectangles en Python).

**Difficulté et gestion du temps** : 4 h pour 37 questions, soit environ 6 minutes par question. Les questions rapides et sûres : Q2–Q4 (Laplace), Q6–Q8 (capteur), Q9–Q12 (mise en équations), Q19–Q23 (géométrie/algèbre), Q25–Q26, Q28–Q32 (fluide), Q34–Q35 (intégrale + Python). Les questions demandant une lecture de figure : Q15, Q17 (figure 6), Q27 (figures 10-11), Q33 (figures 12-14), Q36 (figure 15). **Questions à ne pas manquer** : Q12 (forme canonique), Q16–Q18 (choix de $\omega_0$, $\xi$ et conclusion sur l'exigence), Q22–Q24 (rang, conditionnement, pseudo-inverse), Q31 (d'Alembert), Q35 (fonction Python), Q37 (conclusion sur l'alerte). Données numériques : $g \simeq 10\ \mathrm{m\cdot s^{-2}}$, $\rho = 1{,}0\cdot 10^3\ \mathrm{kg\cdot m^{-3}}$.

**Limite de la source** : extraction texte sans OCR ; les figures 1 à 15 sont des images sans texte. Pour les questions qui s'y appuient, la méthode est donnée et la réponse déductible du texte, avec la limite signalée (voir la revue).

## Partie I — Les sismomètres

Cette partie enchaîne l'étude du **capteur de vitesse** (Q2–Q8 : force de Laplace, f.e.m., schéma électrique, condition sur $R_S$) et le **modèle de connaissance** du sismomètre vertical (Q9–Q18 : équilibre, équation du mouvement, fonction de transfert, réponse harmonique, réglage). **Rappels de cours** : force de Laplace $d\vec{F} = i\, d\vec{l} \wedge \vec{B}$ ; loi de Faraday et modération de Lenz ; pour un oscillateur amorti $M\ddot{z} + \lambda\dot{z} + kz = F_{ext}$, la forme canonique fait apparaître $\omega_0 = \sqrt{k/M}$ et $\xi = \lambda/(2\sqrt{kM})$ ; en régime sinusoïdal forcé, la sortie a même pulsation que l'entrée, amplitude $\times |H(j\omega)|$, phase $+ \arg H(j\omega)$.

### Q1
> [!INDICATION]
> Même architecture que le sismomètre vertical, transposée dans une direction horizontale : le ressort et l'amortisseur travaillent horizontalement, le capteur mesure la vitesse relative masse/socle selon cette direction.

#### Solution
Modèle pour les vibrations horizontales (direction $\vec{u_x}$, par exemple Est-Ouest) : socle rigide encastré au sol, masse ponctuelle $M$ suspendue au socle par un ressort de raideur $k$ et un amortisseur de coefficient $\lambda$ montés **horizontalement**, capteur électromagnétique de vitesse mesurant la vitesse relative de la masse par rapport au socle selon $\vec{u_x}$ :

```
   masse M ──[ ressort k ]──┬── socle encastré au sol
        │                    │
        └──[ amortisseur λ ]─┘
   capteur de vitesse (bobine + aimant) -> vitesse relative horizontale
```

### Q2
> [!INDICATION]
> Formule de cours de la force de Laplace sur un élément de courant $i\, d\vec{l}$ dans un champ $\vec{B}$.

#### Solution
$$\boxed{d\vec{F}_{Lap} = i\, d\vec{l} \wedge \vec{B}}$$

### Q3
> [!INDICATION]
> Le champ de l'aimant torique est radial : projeter $d\vec{F}_{Lap}$ sur $\vec{u_z}$ et sommer sur toute la longueur de fil $l$ du bobinage.

#### Solution
Les composantes radiales se compensent par symétrie de révolution ; il reste la composante verticale :

$$\boxed{\vec{F}_{Lap} = -B\, l\, i\, \vec{u_z}}$$

### Q4
> [!INDICATION]
> Écrire l'égalité entre la puissance électrique fournie par la f.e.m. et la puissance mécanique de la force de Laplace (conversion électromécanique) ; la f.e.m. induite s'obtient par la loi de Faraday (flux coupé par le déplacement de la bobine).

#### Solution
La puissance électrique fournie au circuit est $e\,i$ et la puissance mécanique de la force de Laplace est $\vec{F}_{Lap}\cdot\vec{v_b} = -B l\, i\, v_b$. La conservation de l'énergie impose $e\,i = -\vec{F}_{Lap}\cdot\vec{v_b}$, d'où, avec les conventions de la figure 4 :

$$\boxed{e(t) = B\, l\, v_b(t)}$$

**Interprétation** : la f.e.m. induite convertit l'énergie mécanique prélevée au mouvement de la bobine en énergie électrique dissipée dans $R_S$ (effet génératrice) — c'est la modération de Lenz.

### Q5
> [!INDICATION]
> La bobine se comporte comme une source de f.e.m. $e(t)$ en série avec son inductance propre $L$ ; $u$ est la tension aux bornes de $R_S$.

#### Solution

```
          i
   ┌───→───[ L ]───┬───[ R_S ]───┐
   +               │     +       │
   e(t)          bobine  u       │
   −               │     −       │
   └───────────────┴─────────────┘
```

### Q6
> [!INDICATION]
> Loi des mailles sur la maille $e$, $L$, $R_S$, avec $u = R_S i$ ; éliminer $i$.

#### Solution
$e = L\dfrac{di}{dt} + u$ et $u = R_S i$ donnent :

$$\frac{L}{R_S}\frac{du}{dt} + u = B\, l\, v_b(t)$$

En Laplace (Heaviside) :

$$U(p) = \frac{B\, l\, R_S}{L p + R_S}\, V_b(p) = \frac{B\, l}{1 + \dfrac{L}{R_S}\,p}\, V_b(p)$$

> [!METHODE]
> Un capteur est « instantané » si sa constante de temps est très inférieure aux périodes des signaux utiles : ici le capteur est un passe-bas de constante de temps $\tau = L/R_S$ et de gain statique $B l$.

### Q7
> [!INDICATION]
> $u$ proportionnelle à $v_b$ sur toute la bande [0,1 ; 100] Hz si la fréquence de coupure $f_c = R_S/(2\pi L)$ dépasse $f_{max} = 100$ Hz.

#### Solution
$$\boxed{R_S \geq 2\pi L f_{max} = 2\pi \times 0{,}1 \times 100 \approx 63\ \Omega}$$

En pratique on prend $R_S$ très supérieure à cette valeur minimale pour que $u \approx B l\, v_b$ sur toute la bande.

> [!PIEGE]
> Ne pas oublier que $L = 100$ mH $= 0{,}1$ H : l'erreur d'unité change le résultat d'un facteur 1000.

### Q8
> [!INDICATION]
> En régime quasi-statique ($\tau$ négligeable), exprimer $i = u/R_S$ puis réinjecter dans $\vec{F}_{Lap}$. La force obtenue doit s'opposer au mouvement : c'est la loi de Lenz.

#### Solution
$u \approx B l\, v_b$, donc $i = u/R_S = B l\, v_b / R_S$ et :

$$\vec{F}_{Lap} = -B l\, i\, \vec{u_z} = -\frac{(B l)^2}{R_S}\, v_b\, \vec{u_z} = -\lambda_e\, \vec{v_b}$$

$$\boxed{\lambda_e = \frac{(B\, l)^2}{R_S}}$$

Oui : la force de Laplace s'oppose au mouvement (frottement électromagnétique), conformément à la loi de modération de Lenz.

### Q9
> [!INDICATION]
> Bilan statique sur la masse : poids et action du ressort (amortisseur et capteur nuls au repos) ; relier l'allongement $L_0 - L_v$ aux positions $z_0$ et $z_v$ repérées depuis le socle.

#### Solution
Théorème de la résultante statique : $-M g - k(L_0 - L_v) = 0$, avec $L_0 - L_v = z_0 - z_v$ :

$$\boxed{k\,(z_v - z_0) = M g \qquad\text{soit}\qquad z_0 = z_v - \frac{M g}{k}}$$

> [!METHODE]
> Cette relation d'équilibre statique sert à éliminer la longueur à vide dans le bilan dynamique (Q11) : c'est le poids qui « pré-tend » le ressort.

### Q10
> [!INDICATION]
> Dans le référentiel galiléen $R$, la position de $M$ est la somme de la position du socle et de la position relative ; dériver deux fois.

#### Solution
$\overrightarrow{OM} = \overrightarrow{OA_s} + \overrightarrow{A_sM} = (Z_s(t) + L(t))\,\vec{u_z}$ avec $L(t) = L_0 + z(t)$ :

$$\boxed{\vec{a}(M/R) = \big(\ddot{Z_s}(t) + \ddot{z}(t)\big)\,\vec{u_z}}$$

> [!PIEGE]
> Le référentiel du socle n'est plus galiléen pendant le séisme : le PFD s'écrit dans $R$, d'où le terme d'entraînement $\ddot{Z_s}$.

### Q11
> [!INDICATION]
> PFD dans le référentiel galiléen $R$ sur la masse soumise au poids, au ressort, à l'amortisseur et au capteur ; utiliser Q9 pour simplifier.

#### Solution
$M(\ddot{Z_s} + \ddot{z}) = -M g - k(L - L_v) - (\lambda_e + \lambda_m)\dot{z}$. Avec $L - L_v = (L_0 - L_v) + z$ et $k(L_0 - L_v) = -Mg$ (Q9) :

$$\boxed{M\,\ddot{z} + (\lambda_e + \lambda_m)\,\dot{z} + k\, z = -M\,\ddot{Z_s}}$$

### Q12
> [!INDICATION]
> Passer en Laplace avec les conditions d'Heaviside ; diviser par $k$ et identifier $\omega_0^2 = k/M$ et $2\xi\omega_0 = (\lambda_e+\lambda_m)/M$.

#### Solution
$$H(p) = \frac{DZ(p)}{ZS(p)} = \frac{-M p^2}{M p^2 + (\lambda_e + \lambda_m)p + k}$$

$$\boxed{H(p) = \frac{-\dfrac{p^2}{\omega_0^2}}{1 + \dfrac{2\xi}{\omega_0}\,p + \dfrac{p^2}{\omega_0^2}}}, \qquad \boxed{\omega_0 = \sqrt{\frac{k}{M}}, \quad \xi = \frac{\lambda_e + \lambda_m}{2\sqrt{k M}}}$$

> [!METHODE]
> Le numérateur en $-p^2$ est caractéristique d'un **passe-haut** : dériver deux fois l'entrée dans le domaine temporel correspond à multiplier par $p^2$ en Laplace.

### Q13
> [!INDICATION]
> Passer $p = j\omega$ et poser $r = \omega/\omega_0$ ; calculer module et argument du quotient ; distinguer $r < 1$, $r = 1$ et $r > 1$.

#### Solution
$$|H(j\omega)| = \frac{r^2}{\sqrt{(1 - r^2)^2 + (2\xi r)^2}}$$

- $r \ll 1$ : $|H| \approx r^2$ (pente $+40$ dB/décade), $\arg H \approx 0$ ;
- $r = 1$ : $|H| = \dfrac{1}{2\xi}$, $\arg H = -\dfrac{\pi}{2}$ ;
- $r \gg 1$ : $|H| \to 1$ (0 dB), $\arg H \to -\pi$.

Pour $r < 1$ :

$$\arg H(j\omega) = -\arctan\frac{2\xi r}{1 - r^2}$$

Pour $r > 1$ :

$$\arg H(j\omega) = -\pi + \arctan\frac{2\xi r}{r^2 - 1}$$

### Q14
> [!INDICATION]
> En régime sinusoïdal forcé permanent, la sortie a la même pulsation que l'entrée ; amplitude = entrée $\times |H(j\omega)|$, phase = entrée $+ \arg H(j\omega)$.

#### Solution
$$\boxed{dz(t) = Z_s\, \frac{r^2}{\sqrt{(1-r^2)^2 + (2\xi r)^2}}\, \cos\big(\omega t + \arg H(j\omega)\big)}$$

### Q15
> [!INDICATION]
> Reconnaître sur la figure 6 un passe-haut du 2nd ordre (pente +40 dB/déc puis plateau 0 dB ; phase 0 → −180° par −90° à $\omega_0$ ; pic de résonance si $\xi$ faible). Interpréter chaque zone physiquement.

#### Solution
La figure 6 est exactement le diagramme de Bode du passe-haut du second ordre : gain de $-\infty$ (pente $+40$ dB/déc) sous $\omega_0$, plateau à 0 dB au-delà, résonance à $\omega_0$ d'autant plus marquée que $\xi$ est petit (visible pour $\xi = 0{,}1$) ; phase de $0$ à $-180°$, valant $-90°$ à $\omega_0$. Physiquement : à basse fréquence la masse suit le sol ($dz \to 0$) ; à haute fréquence l'inertie rend la masse immobile dans $R$ et $dz \approx -Z_s$ ($|H| \to 1$). Le modèle proposé rend bien compte de ces deux régimes.

### Q16
> [!INDICATION]
> L'amplitude mesurée doit être égale à celle du séisme ($|H| \approx 1$) sur toute la bande : placer tout le plateau au-dessus de la bande, donc $\omega_0$ très en dessous de $\omega_{min}$.

#### Solution
$$\boxed{\omega_0 \ll \omega_{min} = 2\pi f_{min} \approx 0{,}63\ \mathrm{rad\cdot s^{-1}} \qquad (\omega_0 \leq \omega_{min}/10 \ \text{en pratique})}$$

**Interprétation** : sur toute la bande, la masse reste quasi immobile dans le référentiel galiléen ; le déplacement relatif mesure alors fidèlement le déplacement du sol.

### Q17
> [!INDICATION]
> Réponse la plus rapide sans dépassement = amortissement critique. Avec cette valeur de $\xi$, lire sur la figure 6 (ou recalculer $|H|$) le rapport $r$ pour lequel le gain vaut 0,99, et en déduire la contrainte sur $\omega_0$ à la fréquence minimale.

#### Solution
$$\boxed{\xi = 1}$$

Avec $\xi = 1$ : $|H| = \dfrac{r^2}{1+r^2}$. Exiger $|H| \geq 0{,}99$ à $f_{min}$ impose $r \geq \sqrt{99} \approx 10$, donc :

$$\boxed{\omega_0 \leq \frac{\omega_{min}}{10} = \frac{2\pi f_{min}}{10} \approx 0{,}063\ \mathrm{rad\cdot s^{-1}} \ \text{pour} \ f_{min} = 0{,}1\ \mathrm{Hz}}$$

### Q18
> [!INDICATION]
> Calculer $f_0 = \omega_0/2\pi$ ; évaluer $r$ à 0,1 Hz et $|H|$ ; conclure sur la bande mesurable et l'exigence du tableau 1.

#### Solution
$f_0 = \dfrac{0{,}1}{2\pi} \approx 0{,}016$ Hz et $\xi = \dfrac{\sqrt{2}}{2} \approx 0{,}707$. À $f = 0{,}1$ Hz : $r = 2\pi \approx 6{,}28$ et

$$|H| = \frac{r^2}{\sqrt{(1-r^2)^2 + 2r^2}} \approx 0{,}9997 \approx 1$$

Aux fréquences supérieures, $|H| \to 1$. Toute la bande [0,1 ; 100] Hz est à $|H| \approx 1$ :

$$\boxed{\text{Le sismomètre mesure 0,1–100 Hz : l'exigence est vérifiée.}}$$

#### Compléments de cours — Partie I (capteur électromagnétique et sismomètre)

**Conversion électromécanique d'un capteur de vitesse.** Une bobine de longueur de fil $l$ se déplaçant à la vitesse $\vec{v_b}$ dans un champ $\vec{B}$ perpendiculaire subit la force de Laplace $\vec{F}_{Lap} = -B l i\,\vec{u_z}$ et le phénomène d'induction y crée la f.e.m. $e = B l\, v_b$. Les puissances vérifient $e\,i = -\vec{F}_{Lap}\cdot\vec{v_b}$ : l'énergie mécanique est convertie en énergie électrique. Si la bobine est fermée sur une résistance $R_S$ (et une inductance $L$), le courant $i \approx B l v_b/R_S$ développe en retour une force $-\lambda_e \vec{v_b}$ avec $\lambda_e = (Bl)^2/R_S$ : **tout capteur de vitesse électromagnétique amortit le mouvement qu'il mesure** (c'est la loi de Lenz). Pour que la tension $u = R_S i$ soit proportionnelle à la vitesse sur la bande $[f_{min}, f_{max}]$, il faut $R_S/(2\pi L) \geq f_{max}$.

**Oscillateur amorti et forme canonique.** $M\ddot{z} + \lambda\dot{z} + kz = F_{ext}$ se met sous la forme $\ddot{z} + \dfrac{2\xi}{\omega_0}\dot{z} + \omega_0^2 z = \dfrac{F_{ext}}{M}$ avec $\omega_0 = \sqrt{k/M}$ et $\xi = \lambda/(2\sqrt{kM})$. En Laplace (Heaviside) : $Z(p) = \dfrac{1}{M}\dfrac{1}{p^2 + 2\xi\omega_0 p + \omega_0^2} F(p)$.

**Sismomètre = passe-haut du 2nd ordre.** Avec l'excitation sismique $\ddot{Z_s}$, l'équation du mouvement relatif $z$ fait apparaître $-M\ddot{Z_s}$ au second membre, d'où $H(p) = DZ/ZS = \dfrac{-p^2}{p^2 + 2\xi\omega_0 p + \omega_0^2}$ : le **dénominateur** est celui de l'oscillateur, le **numérateur** $-p^2$ en fait un passe-haut. En régime harmonique, avec $r = \omega/\omega_0$ : $|H| = \dfrac{r^2}{\sqrt{(1-r^2)^2 + (2\xi r)^2}}$, $\arg H = -\arg\big((1-r^2) + 2j\xi r\big)$. Trois régimes : $r \ll 1$ (masse solidaire du sol, gain $\approx r^2$) ; $r = 1$ (résonance, $|H| = 1/(2\xi)$, phase $-90°$) ; $r \gg 1$ (masse immobile dans $R$, $dz \approx -Z_s$, gain 1, phase $-180°$). **Règle de conception** : pour mesurer fidèlement une bande $[f_{min}, f_{max}]$, choisir $\omega_0 \ll 2\pi f_{min}$ (typiquement $\omega_0 \leq 2\pi f_{min}/10$ avec $\xi = 1$, amortissement critique = plus rapide sans dépassement).

## Partie II — Localisation du séisme

Cette partie passe de la géométrie des cercles (Q19–Q20) au système linéaire (Q21–Q22), puis à l'étude de sa sensibilité (conditionnement, Q23) et à la résolution avec de nombreuses stations (pseudo-inverse, Q24). **Rappels de cours** : équation d'un cercle ; rang d'une matrice = nombre de lignes/colonnes indépendantes ; conditionnement $\kappa(A) = \lVert A \rVert \lVert A^{-1} \rVert \geq 1$ (il majore l'amplification relative des erreurs : $\dfrac{\lVert \delta X \rVert}{\lVert X \rVert} \leq \kappa(A)\, \dfrac{\lVert \delta R \rVert}{\lVert R \rVert}$) ; pour un système surdéterminé $AX = R$ ($m > n$, rang $n$), la solution des moindres carrés est $X = A^+ R$ avec $A^+ = ({}^t\!A A)^{-1}\,{}^t\!A$.

### Q19
> [!INDICATION]
> Équation d'un cercle de centre $(x_i, y_i)$ et de rayon $r_i$, écrite pour le point $(x, y)$ = épicentre.

#### Solution
$$\boxed{(x - x_i)^2 + (y - y_i)^2 = r_i^2 \qquad (i = 1,\ 2,\ 3)}$$

### Q20
> [!INDICATION]
> Développer chaque équation de cercle, puis soustraire membre à membre : que deviennent les termes en $x^2 + y^2$ ?

#### Solution
Forme développée : $x^2 + y^2 - 2x_i x - 2y_i y + x_i^2 + y_i^2 - r_i^2 = 0$. La différence (cercle 1) − (cercle 2) élimine $x^2 + y^2$ :

$$\boxed{2(x_2 - x_1)\,x + 2(y_2 - y_1)\,y = (x_2^2 + y_2^2 - r_2^2) - (x_1^2 + y_1^2 - r_1^2)}$$

**Application numérique** : à faire avec les valeurs $(x_i, y_i, r_i)$ lues sur la figure 8a (image non OCRisée — voir revue).

> [!METHODE]
> « Différence de deux cercles = droite radicale » : c'est la droite des points de même puissance par rapport aux deux cercles ; elle passe par leurs points d'intersection, donc par l'épicentre.

### Q21
> [!INDICATION]
> Chaque droite $d_{ij}$ a la forme $a\,x + b\,y = c$ (résultat de Q20) ; empiler $d_{12}$, $d_{13}$, $d_{23}$ pour former $A$ (3×2), $X$ et $R$.

#### Solution
$$2(x_2-x_1)\,x + 2(y_2-y_1)\,y = (x_2^2+y_2^2-r_2^2)-(x_1^2+y_1^2-r_1^2)$$

$$2(x_3-x_1)\,x + 2(y_3-y_1)\,y = (x_3^2+y_3^2-r_3^2)-(x_1^2+y_1^2-r_1^2)$$

$$2(x_3-x_2)\,x + 2(y_3-y_2)\,y = (x_3^2+y_3^2-r_3^2)-(x_2^2+y_2^2-r_2^2)$$

$$
A = \begin{pmatrix}
2(x_2-x_1) & 2(y_2-y_1) \\
2(x_3-x_1) & 2(y_3-y_1) \\
2(x_3-x_2) & 2(y_3-y_2)
\end{pmatrix}
$$

$$
X = \begin{pmatrix} x \\ y \end{pmatrix}
$$

$$
R = \begin{pmatrix}
(x_2^2+y_2^2-r_2^2)-(x_1^2+y_1^2-r_1^2) \\
(x_3^2+y_3^2-r_3^2)-(x_1^2+y_1^2-r_1^2) \\
(x_3^2+y_3^2-r_3^2)-(x_2^2+y_2^2-r_2^2)
\end{pmatrix}
$$

### Q22
> [!INDICATION]
> Y a-t-il une relation linéaire entre les trois droites $d_{12}$, $d_{13}$, $d_{23}$ ? Combien de lignes indépendantes reste-t-il ? Garder deux droites pour former $A'$ carrée.

#### Solution
$d_{23} = d_{13} - d_{12}$ (vérification immédiate sur les coefficients) : la troisième ligne de $A$ est combinaison des deux autres, donc $\mathrm{rang}(A) = 2$. Avec $d_{12}$ et $d_{13}$ :

$$
A' = \begin{pmatrix}
2(x_2-x_1) & 2(y_2-y_1) \\
2(x_3-x_1) & 2(y_3-y_1)
\end{pmatrix}
$$

$$
R' = \begin{pmatrix}
(x_2^2+y_2^2-r_2^2)-(x_1^2+y_1^2-r_1^2) \\
(x_3^2+y_3^2-r_3^2)-(x_1^2+y_1^2-r_1^2)
\end{pmatrix}
$$

### Q23
> [!INDICATION]
> Le conditionnement $\kappa = \lVert A' \rVert \lVert A'^{-1} \rVert$ peut-il être négatif ? Peut-il être inférieur à 1 ? Quand vaut-il exactement 1 ?

#### Solution
$\kappa \geq 1$ toujours (car $\lVert I \rVert \leq \lVert A' \rVert\, \lVert A'^{-1} \rVert$), donc les valeurs négatives sont impossibles. **Plausibles : 1, 1 000, 10 000 ; le meilleur conditionnement est $\kappa = 1$**, atteint quand $A'$ est proportionnelle à une matrice orthogonale (droites $d_{12}$, $d_{13}$ orthogonales et de poids comparables — stations bien réparties autour de l'épicentre). Une matrice mal conditionnée ($\kappa = 10\,000$) amplifie les incertitudes sur les distances $r_i$ en incertitudes sur la position de l'épicentre.

### Q24
> [!INDICATION]
> Avec $m \gg 2$ stations, $A$ est $m \times 2$ de rang 2 : ${}^t\!A A$ (2×2) est inversible. La solution des moindres carrés s'obtient par la pseudo-inverse $A^+ = ({}^t\!A A)^{-1}\,{}^t\!A$.

#### Solution
$$\boxed{X = A^+ R = ({}^t\!A\, A)^{-1}\, {}^t\!A\, R}$$

Cette solution minimise $\lVert AX - R \rVert$ : c'est la position de l'épicentre la plus compatible avec l'ensemble des droites issues de toutes les stations (moindres carrés), de norme minimale.

#### Compléments de cours — Partie II (trilatération et moindres carrés)

**Du cercle à la droite.** $(x-x_i)^2 + (y-y_i)^2 = r_i^2$ se développe en $x^2+y^2 - 2x_i x - 2y_i y + x_i^2+y_i^2 - r_i^2 = 0$. La différence de deux telles équations élimine $x^2+y^2$ : on obtient une **équation linéaire** en $(x, y)$, la droite radicale $d_{ij}$. Avec 3 stations, on obtient 3 droites, mais $d_{23} = d_{13} - d_{12}$ : le système $AX = R$ (3 équations, 2 inconnues) est de **rang 2** ; deux droites suffisent ($A'$ 2×2).

**Conditionnement.** $\kappa(A') = \lVert A' \rVert \lVert A'^{-1} \rVert \geq 1$ majore l'amplification des erreurs : $\dfrac{\lVert \delta X \rVert}{\lVert X \rVert} \leq \kappa(A')\dfrac{\lVert \delta R \rVert}{\lVert R \rVert}$. $\kappa = 1$ (matrice orthogonale à un scalaire près) = conditionnement optimal ; $\kappa$ grand = géométrie défavorable (stations alignées ou trop proches), les erreurs sur les $r_i$ explosent dans la position estimée.

**Pseudo-inverse et moindres carrés.** Si $A$ est $m \times n$ de rang $n$ avec $m > n$, ${}^t\!A A$ est inversible et $A^+ = ({}^t\!A A)^{-1}\,{}^t\!A$ ; $X = A^+ R$ minimise $\lVert AX - R \rVert^2$ (solution des moindres carrés, ici de norme minimale). Avec des centaines de stations (séisme du 11 mars 2011, figure 7), c'est la méthode standard de localisation.

## Partie III — Propagation d'un tsunami

Cette partie établit l'équation de propagation d'une onde de surface en **eau peu profonde** (Q26–Q31), discute la dispersion et l'amplification côtière (Q32–Q33), puis calcule le temps de propagation par intégration numérique (Q34–Q36). **Rappels de cours** : équation d'Euler pour un fluide parfait incompressible $\dfrac{\partial \vec{v}}{\partial t} = -\dfrac{1}{\rho}\overrightarrow{\mathrm{grad}}\,P + \vec{g}$ ; incompressibilité $\overrightarrow{\mathrm{div}}\,\vec{v} = 0$ ; équation de d'Alembert $\dfrac{\partial^2 u}{\partial t^2} = c^2 \dfrac{\partial^2 u}{\partial x^2}$, non dispersive (toutes les fréquences à la même vitesse $c$) ; méthode des rectangles pour $\int f(x)\,dx$. Données : $g \simeq 10\ \mathrm{m\cdot s^{-2}}$, $\rho = 1{,}0\cdot 10^3\ \mathrm{kg\cdot m^{-3}}$, $\lambda_T \simeq 100$ km, $T_T \simeq 30$ min en haute mer.

### Q25
> [!INDICATION]
> Comparer l'amplitude $\zeta_{max}$, la longueur d'onde $\lambda_T$ et la profondeur $h$ en haute mer : quelle est la pente de la surface libre ? La déformation est-elle visible depuis un navire ?

#### Solution
$\zeta_{max}$ = quelques décimètres, $\lambda_T \simeq 100$ km, $h$ = plusieurs km (figure 13) : la pente $\zeta_{max}/\lambda_T \sim 10^{-5}$–$10^{-6}$ et $\zeta_{max} \ll h$. Quelques décimètres d'amplitude sur des dizaines de kilomètres, avec une période de 30 min, sont **imperceptibles en haute mer** : la détection nécessite des capteurs immergés (bouées DART mesurant la pression au fond).

### Q26
> [!INDICATION]
> Propagation unidimensionnelle selon $(Ox)$ : invariance selon $Oy$ ; par symétrie du plan vertical $(xOz)$, pas de composante selon $y$. Quelles sont alors les dépendances des composantes ?

#### Solution
$$\boxed{\vec{v} = v_x(x, z, t)\,\vec{u_x} + v_z(x, z, t)\,\vec{u_z}}$$

### Q27
> [!INDICATION]
> Allure des trajectoires sur la figure 11 quand $h/\lambda$ diminue ; à la limite, que devient l'axe vertical des ellipses ? (On peut aussi utiliser l'incompressibilité : $v_x$ varie sur $\lambda$, $v_z$ sur $h$.)

#### Solution
Les ellipses s'aplatissent quand $h/\lambda \to 0$ : le mouvement vertical devient négligeable. Avec $\partial v_x/\partial x + \partial v_z/\partial z = 0$, on a $v_z \sim (h/\lambda)\, v_x \ll v_x$ :

$$\boxed{\vec{v} \simeq v_x(x, t)\,\vec{u_x}}$$

### Q28
> [!INDICATION]
> Projeter l'équation (1) avec $\vec{v} \simeq v_x(x,t)\vec{u_x}$ et $\vec{g} = -g\vec{u_z}$ sur $x$ puis sur $z$.

#### Solution
Selon $x$ :

$$\frac{\partial v_x}{\partial t} = -\frac{1}{\rho}\frac{\partial P}{\partial x}$$

Selon $z$ :

$$0 = -\frac{1}{\rho}\frac{\partial P}{\partial z} - g$$

$$\boxed{\frac{\partial P}{\partial z} = -\rho g}$$

### Q29
> [!INDICATION]
> Intégrer $\partial P/\partial z = -\rho g$ à $x, t$ fixés ; déterminer la fonction d'intégration par continuité de la pression à la surface libre $z = h + \zeta$, où $P = P_0$.

#### Solution
$P(x, z, t) = -\rho g z + f(x, t)$ et, à la surface libre, $P_0 = -\rho g (h + \zeta) + f(x,t)$ donne $f(x,t) = P_0 + \rho g (h + \zeta(x,t))$ :

$$\boxed{P(x, z, t) = P_0 + \rho g\,\big(h + \zeta(x, t) - z\big)}$$

> [!METHODE]
> En eau peu profonde, la pression reste **hydrostatique** à chaque instant : c'est l'hypothèse fondamentale qui fait apparaître $\partial P/\partial x = \rho g\, \partial\zeta/\partial x$.

### Q30
> [!INDICATION]
> Bilan de masse sur la tranche $[x, x+dx] \times [0, h+\zeta] \times [0, L_y]$ entre $t$ et $t+dt$ : exprimer la masse entrante de deux façons (flux aux faces verticales / variation de $\zeta$ dans la tranche) ; linéariser ($\zeta \ll h$).

#### Solution
- flux aux faces : $\delta m_e = \rho L_y (h+\zeta)[v_x(x,t) - v_x(x+dx,t)]\,dt \approx -\rho h L_y \dfrac{\partial v_x}{\partial x}\, dx\, dt$ ;
- variation de masse dans la tranche : $\delta m_e = \rho L_y\, dx\, \dfrac{\partial \zeta}{\partial t}\, dt$.

Égalité (approximation des petites perturbations, termes en $\zeta v_x$ négligés) :

$$\boxed{\frac{\partial \zeta}{\partial t} \simeq -h\, \frac{\partial v_x}{\partial x}}$$

### Q31
> [!INDICATION]
> Dériver l'équation de continuité (Q30) par rapport à $t$ ; éliminer $\partial v_x/\partial t$ grâce à la projection sur $x$ de (1) et à l'expression de $P$ (Q29) ; reconnaître l'équation obtenue.

#### Solution
$\dfrac{\partial v_x}{\partial t} = -\dfrac{1}{\rho}\dfrac{\partial P}{\partial x} = -g\dfrac{\partial\zeta}{\partial x}$, donc :

$$\frac{\partial^2 \zeta}{\partial t^2} = -h\frac{\partial}{\partial x}\left(\frac{\partial v_x}{\partial t}\right) = g h\, \frac{\partial^2 \zeta}{\partial x^2}$$

$$\boxed{\frac{\partial^2 \zeta}{\partial t^2} - c^2 \frac{\partial^2 \zeta}{\partial x^2} = 0, \qquad c = \sqrt{g h}}$$

C'est l'**équation de d'Alembert**.

### Q32
> [!INDICATION]
> La célérité $c = \sqrt{gh}$ dépend-elle de la fréquence quand $h$ est constante ? Rappel : un milieu est dispersif si la vitesse de phase dépend de la fréquence.

#### Solution
Non : $c = \sqrt{gh}$ est indépendante de $\omega$ (et de $\lambda$) lorsque $h$ est constante ; toutes les composantes de Fourier ont la même vitesse de phase $c_p = c$.

$$\boxed{\text{Non dispersif lorsque } h \text{ est constante.}}$$

### Q33
> [!INDICATION]
> Relire les figures 12-14 à la lumière de $c = \sqrt{gh}$ : que deviennent célérité, longueur d'onde et amplitude quand $h$ diminue vers la côte ? Le paquet s'étale-t-il en plusieurs oscillations (signe de dispersion) ou reste-t-il unique ?

#### Solution
- **Amplitude** : oui, elle croît vers les côtes (figures 12 et 14). Quand $h$ diminue, $c$ diminue donc $\lambda = cT$ diminue (paquet comprimé) et, par conservation du flux d'énergie ($\zeta^2\sqrt{h} \approx$ cste), $\zeta$ croît comme $h^{-1/4}$.
- **Célérité** : oui, elle diminue avec la profondeur ($c = \sqrt{gh}$).
- **Compatibilité avec Q32** : oui. Localement $h$ est quasi constante à l'échelle du paquet, donc non dispersif : le paquet reste unique (pas d'étalement en train d'ondes) mais se déforme globalement (compression + amplification) parce que $c$ varie avec $x$.

### Q34
> [!INDICATION]
> Temps élémentaire $dt = dx/c(x)$ avec $c(x) = \sqrt{g h(x)}$ ; sommer (intégrer) de 0 à $d$.

#### Solution
$$\boxed{\tau_p = \int_0^d \frac{dx}{\sqrt{g\, h(x)}}}$$

### Q35
> [!INDICATION]
> Boucler sur les intervalles $[M_i, M_{i+1}]$ ; méthode des rectangles à gauche ($c$ évaluée en $M_i$) ; convertir km → m et s → h.

#### Solution
```python
def Tpropag(dist):
    g = 10.0                        # intensite de la pesanteur, en m/s^2
    tau = 0.0                       # temps de propagation, en secondes
    for i in range(len(dist) - 1):
        dx = dist[i][0] * 1e3       # distance Mi Mi+1, convertie de km en m
        h = dist[i][1]              # profondeur de l'eau en Mi, en m
        tau += dx / (g * h) ** 0.5  # rectangle a gauche : c(xi) = sqrt(g*h(xi))
    return tau / 3600.0             # conversion du resultat en heures
```

> [!PIEGE]
> Unités : `dist[i][0]` est en **km** (× 1000 pour des mètres) et le résultat doit être rendu en **heures** (÷ 3600), sinon le résultat est faux d'un facteur 3,6·10⁶.

### Q36
> [!INDICATION]
> Le résultat est acceptable si l'écart relatif à la valeur réelle est ≤ 1 % : écrire la condition sur $\tau_{réel}$ (cela donne un intervalle) ; lire l'instant d'arrivée de la première vague sur la figure 15.

#### Solution
Acceptable si $\lvert 7{,}66 - \tau_{réel} \rvert \leq 0{,}01\,\tau_{réel}$, soit :

$$\boxed{\tau_{réel} \in [7{,}58\,;\, 7{,}74]\ \mathrm{h}}$$

La figure 15 (enregistrement DART n°51407, image non OCRisée) montre l'arrivée de la première vague environ 7,6 h après le séisme : l'écart $\approx 0{,}06$ h est inférieur à la marge $0{,}076$ h (≈ 4,6 min). Le résultat 7,66 h est donc **acceptable à 1 % près**.

### Q37
> [!INDICATION]
> Reprendre la chaîne complète : détection par les sismomètres (ondes rapides), localisation, confirmation par les bouées DART, estimation du temps d'arrivée ; quel préavis pour les côtes ?

#### Solution
**Oui.** Les sismomètres détectent et localisent le séisme en quelques minutes ; les bouées DART confirment en mer la génération et la propagation du tsunami ; le temps d'arrivée estimé par le modèle (≈ 7,7 h ici pour la traversée du Pacifique) laisse un **préavis de plusieurs heures** pour alerter et évacuer les côtes. Limite : près de l'épicentre, le préavis n'est que de quelques minutes à quelques dizaines de minutes.

#### Compléments de cours — Partie III (ondes de surface en eau peu profonde)

**Hypothèse d'eau peu profonde.** Si $h/\lambda \ll 1$, les trajectoires des particules s'aplatissent et $\vec{v} \simeq v_x(x,t)\vec{u_x}$ : l'écoulement est quasi horizontal. L'incompressibilité donne alors $\partial v_x/\partial x + \partial v_z/\partial z = 0$ avec $v_z \sim (h/\lambda) v_x$. La projection verticale de l'équation d'Euler redonne la loi hydrostatique instantanée $P = P_0 + \rho g (h + \zeta - z)$, d'où $\partial P/\partial x = \rho g\, \partial\zeta/\partial x$. Le bilan de masse sur une tranche (équation de continuité linéarisée) $\partial\zeta/\partial t = -h\,\partial v_x/\partial x$ et la projection horizontale $\partial v_x/\partial t = -g\,\partial\zeta/\partial x$ se combinent en l'équation de d'Alembert :

$$\frac{\partial^2 \zeta}{\partial t^2} = g h\, \frac{\partial^2 \zeta}{\partial x^2}, \qquad c = \sqrt{g h}$$

**Non-dispersion et shoaling.** Tant que $h$ est constante, $c$ ne dépend pas de la fréquence : pas de dispersion. Quand $h$ varie lentement avec $x$ (figure 13), on applique localement $c(x) = \sqrt{g h(x)}$ : le temps de propagation est $\tau_p = \int_0^d dx/\sqrt{g h(x)}$ (intégré numériquement par la méthode des rectangles, fonction `Tpropag`). Vers la côte, $c$ et $\lambda = cT$ diminuent (le paquet se comprime) et l'amplitude croît par conservation de l'énergie ($\zeta \propto h^{-1/4}$) : c'est l'amplification du tsunami à l'approche des côtes, visible sur les figures 12 et 14.

## Bilan

**Méthodes à retenir** :

- **Capteur électromagnétique de vitesse** : $\vec{F}_{Lap} = -B l i\,\vec{u_z}$, f.e.m. $e = B l\, v_b$, puissance $e i = -\vec{F}_{Lap}\cdot\vec{v_b}$ (Lenz) ; fermée sur $R_S$, la bobine exerce un frottement $\lambda_e = (Bl)^2/R_S$ ; capteur instantané si $R_S \geq 2\pi L f_{max}$ (Q2–Q8).
- **Sismomètre** : $M\ddot{z} + (\lambda_e+\lambda_m)\dot{z} + k z = -M\ddot{Z_s}$ ; $H(p)$ **passe-haut** du 2nd ordre, $\omega_0 = \sqrt{k/M}$, $\xi = (\lambda_e+\lambda_m)/(2\sqrt{kM})$ ; $|H(j\omega)| = r^2/\sqrt{(1-r^2)^2+(2\xi r)^2}$ ; mesure fidèle si $\omega_0 \ll \omega_{min}$ et $\xi = 1$ (critique) → ici bande 0,1–100 Hz vérifiée (Q9–Q18).
- **Localisation** : différence de cercles = droite radicale ; système 3×2 de rang 2 ($d_{23} = d_{13}-d_{12}$) ; $\kappa \geq 1$, optimal à 1 ; nombreuses stations → pseudo-inverse $A^+ = ({}^t\!A A)^{-1}\,{}^t\!A$, moindres carrés $X = A^+ R$ (Q19–Q24).
- **Tsunami** : eau peu profonde → $P = P_0 + \rho g(h+\zeta-z)$, continuité $\partial\zeta/\partial t = -h\partial v_x/\partial x$, d'Alembert avec $c = \sqrt{gh}$, non dispersif si $h$ cste ; $\tau_p = \int dx/\sqrt{gh(x)}$ par rectangles (Python) ; amplification côtière ($\zeta \propto h^{-1/4}$) ; alerte possible avec plusieurs heures de préavis (Q25–Q37).

**Pré-requis à revoir** : force de Laplace et loi de Faraday (électromagnétisme), oscillateur harmonique amorti et forme canonique, transformée de Laplace et passe-haut du 2nd ordre, rang/conditionnement/pseudo-inverse en algèbre linéaire, équation d'Euler et bilan de masse en mécanique des fluides, méthode des rectangles en intégration numérique.

**Questions classiques transposables à d'autres sujets** : Q6–Q8 (capteur de vitesse à bobine, condition sur $R_S$), Q12–Q14 (forme canonique et réponse harmonique d'un passe-haut), Q16–Q17 (choix de $\omega_0$ et $\xi$ pour une bande passante), Q20–Q22 (droite radicale, rang), Q23 (conditionnement), Q24 (moindres carrés), Q30–Q31 (équation de d'Alembert en eau peu profonde), Q35 (intégration numérique d'un temps de trajet).

**Limites** : les questions appuyées sur des figures images non OCRisées (figure 6 pour Q15/Q17, figure 8a pour l'application numérique de Q20, figures 10-11 pour Q27, figures 12-14 pour Q33, figure 15 pour Q36) ont été traitées par la méthode et les réponses déductibles du texte ; les lectures graphiques sont signalées et la revue détaille ces limites.
