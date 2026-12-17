# Mines-Ponts PSI — Sciences industrielles 2024 · Corrigé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | mistral-large-4 | high · vitesse non renseignée | non renseignée | — |
| Révision | GPT-6.3 Astra | ultra · standard | 15/12/2026 | [voir le diff](https://github.com/knoel99/corriges-concours/commit/dcc95556bf52ef99c268e5e0e71c138aebadbe58#diff-e38ef57b3067d03783b3f3ed8243872850bf251ba2f0794a5d11a01f64613c96) |

## Présentation du sujet

Épreuve de Sciences industrielles du concours Mines-Ponts, filière PSI, session 2024 (épreuve A2024 SI PSI, durée 4 h, calculatrice et tout dispositif électronique interdits). L'énoncé comporte 20 pages de texte et 2 pages d'annexes ; le travail est reporté sur un document-réponse de 16 pages. Le sujet porte sur l'étude de l'**inverseur de poussée électrique eTras®** (Electrical Thrust Reverser Actuation System) de Safran, qui équipe la nacelle de l'Airbus A380 : un moteur à courant continu de 25 kW entraîne, via des flex-shafts, quatre systèmes vis-écrou qui translatent la partie mobile de la nacelle et déploient 22 volets déviant le flux d'air secondaire.

Le sujet comporte **six parties et 34 questions** :

- **Partie 2 — Mise en situation (Q1 à Q6)** : freinage d'un A380 de 400 t à 260 km/h sur la piste glacée (2700 m) de Paris-Charles de Gaulle ; décélération (PFD), théorème de l'énergie cinétique, schéma d'Euler explicite, lecture de courbes de travaux, intérêt des inverseurs de poussée ;
- **Partie 3 — Chaîne structurelle (Q7 à Q8)** : chaîne de puissance et d'information, schéma-bloc fonctionnel de l'asservissement ;
- **Partie 4 — Aval des flex-shafts (Q9 à Q22)** : cinématique de l'ouverture (fermeture géométrique, course, régression linéaire, temps d'ouverture), couple dû à la contre-poussée (torseurs, inertie équivalente, bilan des puissances), hyperstatisme du mécanisme ;
- **Partie 5 — Asservissement (Q23 à Q33)** : moteur à courant continu et asservissement en intensité (correcteur PI), modèle du flex-shaft (frottement fluide + raideur), asservissement en position et correcteur à avance de phase (Bode, marge de phase) ;
- **Partie 6 — Conclusion (Q34)** : validation des critères du diagramme des exigences.

## Partie 2 — Mise en situation : freinage de l'A380 sur piste glacée

### Q1
#### Solution
On isole l'avion (carlingue + 22 roues bloquées). Bilan des actions : le poids $M g$ (vertical), les actions de la piste sur les roues $\sum_i \vec R(P\to R_i) = \sum_i T_i\,\vec x + \sum_i N_i\,\vec y$, et la force aérodynamique $\vec F_a = -\frac{1}{2}\rho S C_x v^2\,\vec x$. Les roues bloquées glissent sur la piste : le frottement de Coulomb donne $\sum T_i = -f\sum N_i$ (opposé au mouvement), et l'équilibre vertical donne $\sum N_i = Mg$. Par le **théorème de la résultante dynamique** projeté sur $\vec x$ :

$$M a = -f M g - \frac{1}{2}\rho S C_x v^2$$

$$\boxed{a = -f g - \frac{\rho S C_x}{2M}\,v^2}$$

soit $a(t) = A_0 + A_1 v(t)^2$ avec $A_0 = -fg = -1\ \text{m.s}^{-2}$ et $A_1 = -\dfrac{\rho S C_x}{2M} < 0$.

### Q2
#### Solution
**Théorème de l'énergie cinétique (TEC) sous forme intégrée** entre l'instant initial (contact avec la piste, vitesse $v_0$) et l'instant final $T$ (arrêt). Le poids et les réactions normales ont une puissance nulle, car l'avion et ses roues bloquées se déplacent horizontalement.

$$\Delta E_c = W_f + W_a$$

$$E_c(T) - E_c(0) = -\frac{1}{2}M v_0^2$$

Les travaux des actions tangentielles et de la traînée s'écrivent

$$W_f = \int_0^T \left(-f M g\right) v(t)\,dt$$

$$W_a = -\int_0^T \frac{1}{2}\rho S C_x\, v(t)^3\,dt$$

Énergie cinétique initiale à dissiper, avec $M = 400\ \text{t} = 4{,}0\times10^5$ kg et $v_0 = 260\ \text{km.h}^{-1} \approx 72{,}22\ \text{m.s}^{-1}$ :

$$E_c(0) = \frac{1}{2}M v_0^2$$

$$\boxed{E_c(0) \approx 1{,}04\times10^9\ \text{J}}$$

(soit ≈ 1,04 GJ).

### Q3
#### Solution
Dans le schéma d'Euler explicite, on évalue les dérivées à l'instant $t_i$.

$$v_{i+1} = v_i + \Delta t\, F(v_i)$$

$$x_{i+1} = x_i + \Delta t\, v_i$$

$$W_{a,i+1} = W_{a,i} - \Delta t\, \frac{1}{2}\rho S C_x\, v_i^3$$

$$W_{f,i+1} = W_{f,i} - \Delta t\, f M g\, v_i$$

avec $F(v_i) = A_0 + A_1 v_i^2$. Les quatre lignes à compléter dans le cahier-réponse sont

```python
while v > 0:                              # 13
    v = v + pas * FI(v)                   # 14
    x.append(x[-1] + pas * V[-1])         # 15
    V.append(v)                            # 16, fournie
    Wf.append(Wf[-1] + M*A0*v*pas)         # 17, fournie
    Wa.append(Wa[-1] + M*A1*V[-2]**3*pas)  # 18
```

À la ligne 15, `V[-1]` vaut encore $v_i$. Après l'ajout de $v_{i+1}$ à la ligne 16, `V[-2]` vaut $v_i$. La ligne 17 fournie utilise déjà $v_{i+1}$ pour le frottement. Pour appliquer aussi Euler à gauche à $W_f$, il faudrait y remplacer `v` par `V[-2]`.

### Q4
#### Solution
Les actions de la piste sont supposées **constantes** pendant le freinage : la résultante des frottements vaut $-fMg$ (constante) et la résultante des normales $Mg$. Le travail de la force de frottement constante, entre $x=0$ et la position $x$, vaut :

$$W_f(x) = -f M g\, x$$

Le travail algébrique est négatif. La figure 5 représente l'énergie dissipée $-W_f(x)=fMg\,x$, donc une **droite croissante passant par l'origine**. Sa pente est la valeur absolue de la résultante des frottements.

### Q5
#### Solution
Les deux graphiques montrent une énergie dissipée croissante, presque linéaire pour le total. À l'arrêt, $-(W_f+W_a)=E_c(0)$, soit environ 1,04 GJ ou 100 %. Sur la figure 5, vers 710 m, on lit environ 0,84 GJ pour le frottement et 0,19 GJ pour la traînée. Cette dernière contribution s'aplatit quand la vitesse diminue. La figure 6.a donne des parts voisines de 68 % et 32 %, contre environ 81 % et 19 % en simulation.

La pente de la droite de la figure 5 donne $f\simeq 0{,}84\times10^9/(710\,Mg)\simeq 0{,}30$. Cette simulation est plus proche du cas sec que du cas glacé du tableau 1 ($f=0{,}1$).

Sur glace ou piste mouillée, l'exigence 1.5.1 impose de laisser libre un tiers de la piste, donc $d\leq 2L/3=1\,800\ \mathrm{m}$. Sur piste sèche, on compare à la longueur disponible de 2 700 m.

| Piste | Sans inverseur (figures 6.a, 6.c) | Avec inverseurs (figures 6.b, 6.d) |
|---|---|---|
| Sèche | ≈ 800 m, conforme | ≈ 750 m, conforme |
| Glacée | ≈ 3 850 m, non conforme | ≈ 1 150 m, conforme |

### Q6
#### Solution
Sur piste sèche, le gain est modeste, environ $800-750=50\ \mathrm{m}$, soit 6 %. Sur glace, la distance diminue d'environ $3\,850-1\,150=2\,700\ \mathrm{m}$, soit **70 %**. L'inversion dissipe environ 15 % de l'énergie initiale sur le sec et près de la moitié sur glace (zones gris moyen de la figure 6).

La contre-poussée dépend peu de l'adhérence des pneus. La compagnie peut ainsi desservir une piste qui serait trop courte dans les conditions de l'étude, limiter les déroutements et réduire l'échauffement et l'usure des freins.

## Partie 3 — Analyse de la chaîne structurelle de l'eTras®

### Q7
#### Solution
**Chaîne de puissance**

- Alimenter le système par la génératrice du turboréacteur (115 V alternatif, 360 à 800 Hz).
- Distribuer la puissance avec l'électronique du TRCU, qui fournit du 24 V continu.
- Convertir l'énergie électrique en rotation avec l'unique moteur à courant continu de 25 kW.
- Transmettre la rotation par les flex-shafts primaires et secondaires et les renvois d'angle. Les quatre systèmes vis-écrou la transforment en translation de la nacelle. Les bielles commandent alors la rotation des volets, qui dévient le flux secondaire.

**Chaîne d'information**

Le codeur incrémental acquiert la position angulaire du moteur. Les quatre capteurs RVDT mesurent les positions angulaires des vis pour contrôler leur synchronisme. Le calculateur de l'inverseur traite ces mesures et la consigne, puis envoie les ordres au TRCU.

### Q8
#### Solution
Le comparateur forme $\varepsilon=N_c-N_m$. Le codeur prélève $\theta_m$ en amont du flex-shaft. Le couple résistant $C_r$ agit sur le moteur.

```text
θc → [Adaptateur] → Nc → (+) → ε → [Correcteur + TRCU] → Um → [Moteur] → θm
                          −                                      ↑        │
                          ↑                                     Cr        │
                          └──────── Nm ← [Codeur incrémental] ←───────────┘

θm → [Flex-shaft] → θf → [Vis-écrou] → λv → [Nacelle, bielles et volets] → θb
```

## Partie 4 — Modélisation du comportement du système en aval des flex-shafts

### Q9
#### Solution
La glissière conserve l'orientation de la base 2, donc $\mathcal B_2=\mathcal B_0$. Les normales sortant du plan de chaque figure directe sont $\vec x_1=\vec x_0$ pour la vis et $\vec z_4=\vec z_3=\vec z_2=\vec z_0$ pour les autres rotations. On a $\theta_{40}=\theta_b+\theta_{43}$ modulo $2\pi$.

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
On ferme la chaîne $O_1\to O_2\to O_3\to O_4\to O_1$ avec les vecteurs de l'énoncé.

$$\lambda\vec x_0+L_3\vec x_3+L_4\vec y_4-L\vec x_0-H\vec y_0=\vec 0$$

Les projections sur $\vec x_0$ et $\vec y_0$ donnent

$$\begin{aligned}
\lambda+L_3\cos\theta_b-L &= L_4\sin\theta_{40},\\
H-L_3\sin\theta_b &= L_4\cos\theta_{40}.
\end{aligned}$$

En sommant les carrés, on élimine $\theta_{40}$. Sur les figures 7 et 8, $O_3$ est à droite de $O_4$, donc $\lambda+L_3\cos\theta_b-L>0$. Ainsi

$$\boxed{\lambda(\theta_b)=L-L_3\cos\theta_b+\sqrt{L_4^2-(H-L_3\sin\theta_b)^2}}$$

### Q11
#### Solution
Sur la figure 9, $\lambda$ croît d'environ 250 mm à 785 mm entre $5^\circ$ et $85^\circ$. La loi de la Q10 avec les cotes du tableau 3 donne respectivement 250 mm et 786 mm à un millimètre près.

$$\boxed{C=\lambda(85^\circ)-\lambda(5^\circ)\approx 536\ \mathrm{mm}}$$

La course d'environ 54 cm **dépasse les 50 cm requis** par l'exigence 1.2.2.

### Q12
#### Solution
La nacelle parcourt toute la plage de $5^\circ$ à $85^\circ$. Une tangente ne décrit qu'un voisinage du point choisi. La régression univariée ajuste $\lambda=a\theta_b+b$ en minimisant la somme des carrés des écarts de position sur **toute la course**.

Sur $[5^\circ,30^\circ]$, la pente locale passe d'environ 14 à 6,5 mm par degré (figure 11.b). La droite globale surestime $\lambda$ d'environ 50 mm à $5^\circ$ et représente mal le rapport des vitesses au début de l'ouverture. La pente se stabilise ensuite autour de 6 mm par degré.

Dans le cahier-réponse, `X_train` contient les angles en degrés en une colonne et `Y` les déplacements en millimètres. On complète les lignes 22, 24 et 25.

```python
model_linReg.fit(X_train, Y)  # 22
a = model_linReg.coef_[0]     # 24
b = model_linReg.intercept_   # 25
```

### Q13
#### Solution
Par définition $V_{20} = \dfrac{d\lambda}{dt}$ et $\omega_b = \dfrac{d\theta_b}{dt}$, donc :

$$K_{cc} = \frac{\omega_b}{V_{20}}$$

En dérivant $\lambda=a\theta_b+b$, on obtient $V_{20}=a\omega_b$ dans les unités de la régression. Sur la droite de la figure 11.a, on lit environ 300 mm à $5^\circ$ et 800 mm à $85^\circ$, d'où

$$a\simeq\frac{800-300}{85-5}=6{,}25\ \mathrm{mm/{}^\circ}.$$

Le gain cherché est l'inverse de cette pente. On multiplie la valeur en degrés par millimètre par $10^3\pi/180$ pour passer en radians par mètre.

$$\boxed{K_{cc}=\frac{1}{a}\simeq 0{,}16\ {}^\circ\mathrm{mm}^{-1}\simeq 2{,}8\ \mathrm{rad\,m^{-1}}}$$

### Q14
#### Solution
À vitesse constante du moteur $N = N_m = 2000$ tr.min$^{-1}$, la liaison hélicoïdale (pas $p = 8$ mm.tr$^{-1}$) donne, en prenant la fréquence de rotation de la vis égale à celle du moteur, la vitesse d'ouverture en valeur absolue.

$$V_{20} = \frac{p\, N_m}{60}$$

soit $V_{20} = \dfrac{8\times10^{-3} \times 2000}{60} \approx 0{,}267\ \text{m.s}^{-1}$ (16 m.min$^{-1}$). Le temps d'ouverture est le temps de parcourir la course $C$ (Q11) à cette vitesse :

$$t_{ouv}=\frac{C}{V_{20}}=\frac{60C}{pN_m}$$

$$\boxed{t_{ouv}\simeq\frac{60\times536}{8\times2\,000}\ \mathrm{s}\simeq 2{,}0\ \mathrm{s}}$$

À vitesse constante, le temps obtenu est **inférieur aux 3 s** de l'exigence 1.1.1. La figure 22 donne environ 2,6 s pour le système asservi, également conforme.

### Q15
#### Solution
Sur la figure 12, le flux arrive du côté de la normale extérieure $\vec y_3$. Il pousse le volet vers $-\vec y_3$, direction dont la composante selon $\vec x_0$ est positive. Avec $\overrightarrow{O_2M}=u\vec x_3+w\vec z_3$, on obtient

$$\begin{aligned}
d\vec R &=-p_s\,du\,dw\,\vec y_3,\\
d\vec M_{O_2}&=p_s(w\vec x_3-u\vec z_3)\,du\,dw.
\end{aligned}$$

On intègre pour $0\le u\le L_3$ et $-b/2\le w\le b/2$. Le terme en $w$ s'annule par symétrie. En notant $F_{air}=-p_sbL_3$ la composante algébrique de la résultante, le centre de poussée est le milieu $G_3$ du rectangle.

$$\vec R_{air\to3} = F_{air}\,\vec y_3$$

$$\vec M(O_2,air\to3)=\overrightarrow{O_2G_3}\wedge\vec R_{air\to3}=\frac{L_3}{2}F_{air}\,\vec z_3$$

$$\{\mathcal{T}_{air\to3}\}_{O_2} = \begin{pmatrix} F_{air}\,\vec y_3 \\ \frac{L_3}{2}F_{air}\,\vec z_3 \end{pmatrix}_{B_3}$$

Pour le modèle de la figure 12, on prend $L_3=0{,}30\ \mathrm{m}$ (le tableau 3 indiquait 0,32 m pour la cinématique) et $b=0{,}25\ \mathrm{m}$. Avec $p_s=2\,500\ \mathrm{Pa}$, on trouve **$F_{air}=-187{,}5\ \mathrm{N}$** et un moment selon $\vec z_3$ de **$-28{,}1\ \mathrm{N\,m}$**.

### Q16
#### Solution
Le graphe de la figure 13 comporte les arêtes suivantes.

| Solides | Liaison et caractéristiques |
|---|---|
| 0 et 1 | Pivot d'axe $(O_0,\vec x_0)$ |
| 0 et 1 | Sphère-cylindre de centre $O_0$ et d'axe $(O_0,\vec x_0)$ |
| 1 et 2 | Hélicoïdale d'axe $(O_0,\vec x_0)$, de pas $p$ à droite |
| 0 et 2 | Glissière de direction $\vec x_0$ |
| 2 et 3 | Pivot glissant d'axe $(O_2,\vec z_2)$ |
| 3 et 4 | Pivot d'axe $(O_3,\vec z_2)$ |
| 4 et 0 | Pivot d'axe $(O_4,\vec z_0)$ |

Ajouter le couple $C_f\vec x_0$ du flex-shaft sur 1, l'action de l'air sur 3 (Q15) et les poids de 1, 2 et 3 appliqués à leurs centres de gravité, suivant $-\vec y_0$. La masse de la bielle 4 est négligeable.

### Q17
#### Solution
**Vis 1.** On assimile la vis à un solide de révolution d'axe $(O_0,\vec x_0)$. Les plans contenant cet axe sont des plans de symétrie matérielle. Leurs normales sont des directions principales en $O_0$, donc la matrice est diagonale. L'invariance par rotation d'un quart de tour impose $B_1=C_1$.

**Volet 3.** Pour la plaque rectangulaire homogène de la figure 12, les plans médians passant par $G_3$ et normaux à $\vec x_3$, $\vec y_3$ et $\vec z_3$ sont des plans de symétrie. Leurs normales forment donc une base principale en $G_3$.

La plaque mince est dans le plan $(G_3,\vec x_3,\vec z_3)$, ce qui donne dans la limite d'épaisseur nulle $B_3=A_3+C_3$.

### Q18
#### Solution
On identifie l'énergie cinétique de $\{1,2,3,4\}/0$ à $\frac12 J_{eq}\omega_1^2$, avec $\omega_1=\dot\theta_f$. La bielle 4 a une masse négligeable. Le pas est à droite et la vis est fixe en translation. La vitesse axiale de 1 par rapport à 2 vaut donc $-V_{20}=p\omega_1/(2\pi)$.

On pose $r=p/(2\pi)>0$. Ainsi $V_{20}=-r\omega_1$ et $\omega_b=K_{cc}V_{20}$. Le volet a un mouvement plan général.

$$\vec V(G_3/0)=V_{20}\vec x_0+\frac{L_3}{2}\omega_b\vec y_3$$

Comme $\vec x_0\cdot\vec y_3=-\sin\theta_b$, on obtient

$$V(G_3/0)^2 = V_{20}^2 + \frac{L_3^2\omega_b^2}{4} - L_3 V_{20}\omega_b\sin\theta_b$$

$$E_c = \frac{1}{2}A_1\omega_1^2 + \frac{1}{2}M_2 V_{20}^2 + \frac{1}{2}M_3 V(G_3/0)^2 + \frac{1}{2}C_3\omega_b^2$$

$$E_c = \frac{1}{2}J_{eq}\,\omega_1^2$$

En remplaçant les vitesses, seuls des termes en $r^2$ subsistent dans les contributions de 2 et 3.

$$\boxed{J_{eq} = A_{eq} + B_{eq}\sin\theta_b}$$

$$A_{eq} = A_1 + r^2(M_2 + M_3) + (K_{cc} r)^2\left(C_3 + \frac{M_3 L_3^2}{4}\right)$$

$$B_{eq} = -M_3 L_3 K_{cc}\, r^2 = -M_3 L_3 K_{cc}\left(\frac{p}{2\pi}\right)^2$$

### Q19
#### Solution
On isole $\{1,2,3,4\}$ et on applique le **théorème de l'énergie cinétique** dans le référentiel du bâti supposé galiléen. Les liaisons parfaites ne fournissent aucune puissance au système. Le centre de la vis reste fixe, le solide 2 se déplace horizontalement et la masse de 4 est négligeable. Seul le poids de 3 intervient.

Posons $\ell=L_3/2$ et $V=V_{20}$. La résultante de l'air travaille en $O_2$ et son moment travaille dans la rotation du volet. Avec $\vec y_3\cdot\vec x_0=-\sin\theta_b$, les puissances sont

$$\begin{aligned}
\mathcal P_{air}&=F_{air}(-V\sin\theta_b+\ell\omega_b),\\
\mathcal P_{g}&=-M_3g\ell\omega_b\cos\theta_b,\\
\mathcal P_{flex}&=C_f\omega_1.
\end{aligned}$$

En mouvement, on dérive l'énergie de la Q18 en tenant compte de la variation de $J_{eq}$.

$$J_{eq}\omega_1\dot\omega_1+\tfrac12\dot J_{eq}\omega_1^2
=C_f\omega_1+V D$$

$$D=F_{air}(\ell K_{cc}-\sin\theta_b)-M_3g\ell K_{cc}\cos\theta_b$$

Avec $V=-r\omega_1$ et $\omega_b=K_{cc}V$, il vient pour $\omega_1\ne 0$

$$\boxed{C_f=J_{eq}\dot\omega_1+\tfrac12\dot J_{eq}\omega_1+rD}$$

**En position statique**, toutes les puissances réelles sont nulles. On applique le principe fondamental de la statique à chaque solide. On multiplie scalairement son équation de résultante par la vitesse d'un point et son équation de moment en ce point par la vitesse angulaire, pour un mouvement fictif compatible avec les liaisons. En sommant, les termes des liaisons parfaites s'éliminent. Il reste $C_f\omega_1^*+V^*D=0$ avec $V^*=-r\omega_1^*$. Pour le mécanisme à un volet étudié,

$$\boxed{C_f=\frac{p}{2\pi}\left[F_{air}(\ell K_{cc}-\sin\theta_b)-M_3g\ell K_{cc}\cos\theta_b\right]}$$

Le premier terme entre crochets est la contribution de l'air. La figure 14 porte déjà sur les 22 volets en mouvement.

### Q20
#### Solution
La phase **A** correspond à l'accélération initiale (environ $+14\ \mathrm{N\,m}$), **B** à l'ouverture à vitesse stabilisée et **C** au freinage final (environ $-26{,}5\ \mathrm{N\,m}$). En B, le couple varie d'environ $-5{,}3$ à $-7\ \mathrm{N\,m}$. La puissance mécanique vaut $P=C_m\Omega_m$. À 2 000 tr/min, sa valeur absolue maximale en phase B se calcule ainsi.

$$|\Omega_m|=\frac{2\pi N_m}{60}\simeq 209{,}4\ \mathrm{rad\,s^{-1}}$$

$$\boxed{\max_B |P|\simeq 7\times209{,}4\ \mathrm{W}\simeq 1{,}47\ \mathrm{kW}}$$

Pour une vitesse moteur comptée positive, le couple négatif en B correspond à une puissance absorbée par le moteur. La puissance échangée reste très inférieure aux **25 kW** annoncés en partie 3. Il faut aussi pouvoir freiner la charge.

### Q21
#### Solution
Le dimensionnement doit tenir compte du démarrage et du freinage. La pointe de couple en C atteint environ $26{,}5\ \mathrm{N\,m}$, soit près de quatre fois le maximum en B en valeur absolue. Même à 2 000 tr/min, cette pointe correspondrait à environ $26{,}5\times 209{,}4\simeq 5\,550\ \mathrm{W}$ pour l'ensemble des volets.

Cela justifie une réserve par rapport au régime stabilisé. **Les données ne permettent pas d'établir la nécessité de 22 kW.** Il manque notamment les conditions de charge les plus sévères et les rendements. La partie 3 annonce 25 kW et la Q21 cite 22 kW, sans préciser de distinction entre puissances nominale et de crête.

### Q22
#### Solution
La figure 15 remplace le pivot en $O_3$ de la figure 13 par une **rotule**. La sphère-cylindre autorise trois rotations et une translation axiale, donc impose deux contraintes.

| Liaison | Nombre de contraintes |
|---|---:|
| Pivot 1/0 | 5 |
| Sphère-cylindre 1/0 | 2 |
| Hélicoïdale 1/2 | 5 |
| Glissière 2/0 | 5 |
| Pivot glissant 3/2 | 4 |
| Rotule 3/4 | 3 |
| Pivot 4/0 | 5 |

Pour $n=5$ solides, bâti compris, la mobilité est $m=1$. La vis impose la translation de 2, puis la fermeture de la chaîne fixe les rotations du volet et de la bielle. La position de la rotule, imposée par la bielle dans le plan, empêche tout coulissement indépendant du volet suivant $\vec z_2$.

$$h=\sum_i c_i-6(n-1)+m$$

$$\boxed{h=29-24+1=6}$$

- **Cycle 0–1–0.** Le pivot assure déjà le guidage de la vis. La sphère-cylindre ajoute deux contraintes redondantes.
- **Cycle 0–1–2–0.** En ne comptant que le pivot, l'hélicoïdale et la glissière, on obtient $15-12+1=4$ contraintes redondantes.
- **Cycle 0–2–3–4–0.** Les liaisons du volet et de la bielle ajoutent $4+3+5=12$ contraintes pour deux solides supplémentaires. Il n'y a aucune redondance supplémentaire.

L'appui en bout de vis reprend des efforts radiaux et **augmente la rigidité en flexion**. Il laisse libre la dilatation axiale et ne transmet pas de couple.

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
L'adaptateur agit sur la consigne et le capteur mesure le courant en sortie de $H_1$. Le correcteur commande la tension du moteur.

$$\begin{aligned}
\varepsilon_i(p)&=K_a I_c(p)-R_e I(p),\\
U(p)&=C(p)\varepsilon_i(p).
\end{aligned}$$

```text
Ic → [Ka] → (+) → εi → [C(p)] → U → (+) → [H1] → I
             −                       −           │
             ↑                       ↑           │
             │                       E           │
             └──────────── [Re] ←────────────────┘

I → [K2] → Cm → (+) → [H3] → Ωm → [K4] → E
                 −
                 ↑
                 Cr
```

Le retour de force contre-électromotrice $E=K_m\Omega_m$ se soustrait à $U$ et le couple résistant $C_r$ se soustrait à $C_m$.

Pour que l'annulation de $\varepsilon_i$ corresponde à $I=I_c$, il faut $K_a=R_e$.

### Q25
#### Solution
La réponse corrigée de la figure 18 est monotone et d'allure exponentielle. Pour un échelon supposé de 1 A, le plateau de 1 A donne un gain statique sans dimension voisin de 1. Le courant atteint environ 0,63 A à $0{,}10\ \mathrm{ms}$. On retient donc un **premier ordre** de constante de temps $\tau_b\simeq10^{-4}\ \mathrm{s}$, sans retard perceptible.

$$\boxed{\frac{I(p)}{I_c(p)}\simeq\frac{1}{1+10^{-4}p}}$$

Sur cette durée très courte, si la variation de force contre-électromotrice est négligeable, le PI avec $\tau=L/R$ compense le pôle électrique. On retrouve alors

$$\begin{aligned}
C(p)H_1(p)&=\frac{K_c}{Lp},\\
\frac{I(p)}{I_c(p)}&\simeq\frac{K_a C(p)H_1(p)}{1+R_e C(p)H_1(p)}\\
&=\frac{K_a/R_e}{1+\dfrac{L}{R_e K_c}p}.
\end{aligned}$$

### Q26
#### Solution
Sans correction, pour une consigne de 1 A, le courant se stabilise vers 0,09 A, soit une erreur d'environ 0,91 A. Avec le PI, l'intégrateur annule en régime établi l'écart au comparateur pour cet essai. Avec $K_a=R_e$, **l'erreur statique de courant est nulle**, en accord avec le plateau mesuré.

Pour le premier ordre identifié, le temps de réponse à 5 % vérifie $\exp(-t_{5\,\%}/\tau_b)=0{,}05$, soit

$$t_{5\,\%}=\tau_b\ln 20\simeq 0{,}30\ \mathrm{ms}.$$

Le modèle avec $\tau_b=0{,}10\ \mathrm{ms}$ donne environ 0,2996 ms. Le seuil strict de 0,3 ms est donc tout juste respecté dans ce modèle. **La précision du graphique ne permet pas de garantir l'inégalité stricte.** L'amélioration manifeste porte sur la précision statique.

### Q27
#### Solution
À partir du modèle de connaissance ($C_r = C_{ff} + C_e$, $C_{ff} = f(\omega_m - \omega_f)$, $C_e = k(\theta_m - \theta_f)$, $\Omega_f = C_r/(J_r p)$) :

$$G_1(p) = f$$

$$G_2(p) = \frac{k}{p}$$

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

Pour $J_r,f,k>0$, les racines du dénominateur ont une somme négative et un produit positif. Réelles ou complexes conjuguées, elles ont donc une partie réelle strictement négative. Le théorème de la valeur finale donne

$$\lim_{t\to\infty}\bigl(\omega_m(t) - \omega_f(t)\bigr) = \lim_{p\to 0} p\,\Delta\Omega(p)$$

$$\boxed{\lim_{t\to\infty}(\omega_m-\omega_f)=\lim_{p\to0}\frac{p\,a_{m0}J_r}{J_rp^2+fp+k}=0}$$

### Q30
#### Solution
Les vitesses se rejoignent, donc $C_{ff}=f(\omega_m-\omega_f)\to0$. La torsion a pour transformée $\Delta\Theta(p)=\Delta\Omega(p)/p$. En utilisant la Q29 et le théorème de la valeur finale,

$$\lim_{t\to\infty}(\theta_m-\theta_f)=\lim_{p\to0}\Delta\Omega(p)=\frac{a_{m0}J_r}{k}.$$

Le flex-shaft transmet la rampe **sans erreur permanente de vitesse**, mais conserve une torsion constante. Le ressort fournit à lui seul le couple d'accélération $C_e\to J_r a_{m0}$.

### Q31
#### Solution
Pour $C_2(p)=C_2(1+a\tau p)/(1+\tau p)$ avec $a>1$ et $C_2>0$, les cassures sont $\omega_1=1/(a\tau)$ et $\omega_2=1/\tau$.

Posons $G_0=20\log_{10} C_2$ et $G_\infty=G_0+20\log_{10}a$.

```text
Gain asymptotique (dB)          Gain réel (dB)
G∞ │                ┌────────   G∞ │                    ______
   │              ╱                │                _.-'
   │            ╱  +20 dB/déc      │             .-'
G₀ │──────────┘                 G₀ │__________.-'
   └──────────┬──┬──┬──→ log ω     └──────────┬──┬──┬──→ log ω
              ω₁ ωm ω₂                        ω₁ ωm ω₂

Phase asymptotique (°)          Phase réelle (°)
90 │          ┌─────┐           φm │            .-^-.
   │          │     │              │          .'     '.
 0 │──────────┘     └────────    0 │________.'         '._____
   └──────────┬──┬──┬──→ log ω     └──────────┬──┬──┬──→ log ω
              ω₁ ωm ω₂                        ω₁ ωm ω₂
```

Les plateaux asymptotiques de gain sont horizontaux. Le tracé réel passe progressivement de l'un à l'autre. La phase réelle tend vers zéro aux deux extrémités. Ses valeurs et celles du gain sont données par

$$\begin{aligned}
G(\omega)&=G_0+10\log_{10}\frac{1+(a\tau\omega)^2}{1+(\tau\omega)^2},\\
\phi(\omega)&=\arctan(a\tau\omega)-\arctan(\tau\omega).
\end{aligned}$$

Sur le croquis, $\omega_m$ désigne ici la pulsation du maximum de phase et $\phi_m$ sa valeur. En annulant la dérivée de la phase, on obtient $a(\tau\omega_m)^2=1$. Ainsi

$$\boxed{\omega_{\max}=\sqrt{\omega_1\omega_2}=\frac{1}{\tau\sqrt a}}$$

Dans la formule du sujet, la racine porte uniquement sur $a$. Le module vaut alors $C_2\sqrt a$, soit le gain médian $(G_0+G_\infty)/2$ en décibels. L'avance maximale vérifie

$$\sin\phi_{max} = \frac{a-1}{a+1}$$

### Q32
#### Solution
La figure 21 situe la coupure **sans correction** près de $\omega_{BP}/100$. À la pulsation visée $\omega_{BP}$, on lit, à la précision des graduations, un gain voisin de $-40\ \mathrm{dB}$ et une phase voisine de $-180^\circ$.

Pour une marge de $45^\circ$, il faut une phase de boucle ouverte de $-180^\circ+45^\circ=-135^\circ$ à la nouvelle coupure. En centrant l'avance sur $\omega_{BP}$, on retient donc, avec ces lectures arrondies,

$$\boxed{\phi_{\max}\simeq45^\circ}$$

### Q33
#### Solution
Avec $\sin\phi_{max} = \dfrac{a-1}{a+1}$ et $\phi_{max} = 45^\circ$ :

$$a = \frac{1+\sin\phi_{max}}{1-\sin\phi_{max}}$$

$$\boxed{a = 3 + 2\sqrt2 \approx 5{,}83}$$

On impose $\omega_{\max}=\omega_{BP}$, d'où

$$\boxed{\tau=\frac{1}{\omega_{BP}\sqrt a}}$$

Soit $G_{BP}$ le gain en décibels de la boucle ouverte non corrigée à $\omega_{BP}$. À cette pulsation, le correcteur a pour module $C_2\sqrt a$. La condition de coupure s'écrit

$$G_{BP}+20\log_{10}(C_2\sqrt a)=0.$$

Avec $G_{BP}\simeq-40\ \mathrm{dB}$, le calcul demandé est donc

$$\boxed{C_2=\frac{10^{-G_{BP}/20}}{\sqrt a}\simeq\frac{10^{40/20}}{\sqrt{5{,}83}}\simeq41{,}4}$$

La figure 21 ne donne pas de valeur absolue de $\omega_{BP}$. Le réglage est sensible aux arrondis de lecture. En lisant plus finement le tracé à $\omega_{BP}$, on trouve environ $-38{,}1\ \mathrm{dB}$ et $-182{,}5^\circ$.

Pour viser la même marge de $45^\circ$ avec ces valeurs, il faut prendre $\phi_{\max}\simeq47{,}5^\circ$, soit $a\simeq6{,}6$ et $C_2\simeq31$.

## Partie 6 — Conclusion

### Q34
#### Solution
La figure 22 montre que le volet passe de $5^\circ$ à $85^\circ$ en environ 2,6 s. Ce temps inclut la mise en mouvement, alors que le calcul à vitesse constante donnait 2,0 s.

| Id. | Exigence de la figure 2 | Valeur trouvée | Validation |
|---|---|---|---|
| 1.1.1 | Ouverture en moins de 3 s | ≈ 2,6 s | Oui |
| 1.2.1 | Rotation des volets de 5° à 85° | De 5° à 85°, soit 80° | Oui |
| 1.2.2 | Course d'au moins 50 cm | ≈ 53,6 cm | Oui |
| 1.4.1 | Erreur statique de courant nulle et réponse en moins de 0,3 ms | Erreur nulle et temps à 5 % ≈ 0,30 ms | Précision validée, rapidité à la limite de lecture |
| 1.4.2 | Marge de phase d'au moins 45° et coupure à $\omega_{BP}$ | 45° à $\omega_{BP}$ après réglage | Oui, sur le modèle approché |

Sur glace, l'arrêt en environ 1 150 m avec les inverseurs laisse 1 550 m libres, au-delà des 900 m requis (1.5.1). **Le freinage et l'ouverture satisfont les critères étudiés.** Pour le courant, il faudrait une mesure plus précise du temps de réponse pour certifier le respect du seuil strict.

## Bilan

- **Mécanique du point et de l'énergie (Q1–Q6)** : PFD sur l'ensemble avion isolé (frottement de Coulomb en glissement $T = -fN$) ; TEC intégré ($\Delta E_c = W_f + W_a$) ; schéma d'Euler explicite ($v_{i+1} = v_i + \Delta t F(v_i)$) ; travail d'une force constante = force × déplacement (droite $W_f(x)$).
- **Cinématique des mécanismes (Q9–Q14)** : fermetures géométriques projetées sur une base fixe ; régression linéaire univariée (moindres carrés, Scikit-Learn) pour un modèle global, à ne pas extrapoler hors de la plage de mesure ; $|V_{20}| = pN/60$ (hélicoïdale), $t = C/|V_{20}|$.
- **Actions mécaniques et dynamique (Q15–Q22)** : torseur de pression (résultante au centre de poussée), graphe de liaisons, matrices d'inertie (symétries), inertie équivalente par identification de l’énergie cinétique ($J_{eq} = A_{eq} + B_{eq}\sin\theta_b$), bilan des puissances en mouvement et équilibre statique, degré d'hyperstatisme $h = \sum c - 6(n-1) + m$.
- **Asservissement (Q23–Q33)**. La boucle de courant corrigée a une constante de temps voisine de $0{,}10\ \mathrm{ms}$. Le transfert du flexible est $(fp+k)/(J_rp^2+fp+k)$. Pour une rampe de vitesse, la torsion tend vers $a_{m0}J_r/k$ et l'écart de vitesse vers zéro. Le correcteur à avance de phase est centré sur $\omega_{BP}$ avec $\tau=1/(\omega_{BP}\sqrt a)$. Son gain compense l'atténuation lue à cette pulsation.
