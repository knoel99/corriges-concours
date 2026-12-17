# Mines-Ponts PSI — Sciences industrielles 2024 · Corrigé guidé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | mistral-large-4 | high · vitesse non renseignée | non renseignée | — |
| Révision | GPT-6.3 Astra | ultra · standard | 15/12/2026 | [voir le diff](https://github.com/knoel99/corriges-concours/commit/dcc95556bf52ef99c268e5e0e71c138aebadbe58#diff-4a325c15d9e555b462a7e53a548146581a3a87d8fca9a45aca5512d809e58d60) |

## Présentation du sujet

Épreuve de Sciences industrielles du concours Mines-Ponts, filière PSI, session 2024 (durée 4 h, **calculatrice interdite**). L'énoncé (20 pages + 2 pages d'annexes, document-réponse de 16 pages) étudie l'**inverseur de poussée électrique eTras®** de Safran sur Airbus A380 : un seul moteur à courant continu de 25 kW entraîne, par quatre flex-shafts, quatre systèmes vis-écrou qui translatent la partie mobile de la nacelle et déploient 22 volets déviant le flux d'air secondaire (contre-poussée au freinage).

**Découpage et notions mobilisées** — 34 questions en six parties :

- **Partie 2 — Mise en situation (Q1–Q6)** : freinage d'un A380 (400 t, 260 km/h) sur la piste glacée de 2700 m de CDG ; PFD et frottement de Coulomb, TEC intégré, schéma d'Euler explicite en Python, lecture de courbes de travaux, comparaison piste sèche/glacée avec/sans inverseurs ;
- **Partie 3 — Chaîne structurelle (Q7–Q8)** : chaîne de puissance et d'information (TRCU, codeur, RVDT), schéma-bloc fonctionnel ;
- **Partie 4 — Aval des flex-shafts (Q9–Q22)** : cinématique de l'ouverture (fermetures géométriques, régression linéaire Scikit-Learn, temps d'ouverture), torseurs d'action de l'air, inertie équivalente, bilan des puissances, hyperstatisme ;
- **Partie 5 — Asservissement (Q23–Q33)** : moteur CC (fonctions de transfert, correcteur PI à compensation de pôle), flex-shaft (raideur + frottement fluide, erreur de traînage), asservissement en position et correcteur à avance de phase (Bode, marge de phase 45°) ;
- **Partie 6 — Conclusion (Q34)** : validation des exigences.

**Difficulté et gestion du temps** : 4 h pour 34 questions, soit environ 7 minutes par question. Les questions de calcul direct (Q1, Q2, Q4, Q11, Q14, Q18–Q19, Q23, Q25, Q28–Q29, Q33) et de cours (Q10, Q17, Q22, Q31) rapportent vite : les mener en priorité. Les questions appuyées sur le document-réponse (code des Q3 et Q12, schémas des Q7, Q8, Q9, Q16 et Q24) se préparent au brouillon. **Questions à ne pas manquer** : Q1–Q2 (PFD/TEC), Q10 (fermeture géométrique), Q18 (inertie équivalente), Q22 (hyperstatisme), Q25 (identification du premier ordre), Q28–Q30 (flex-shaft), Q32–Q33 (avance de phase).

## Partie 2 — Mise en situation : freinage de l'A380 sur piste glacée

Cette partie quantifie l'énergie à dissiper à l'atterrissage et montre que, sur piste glacée, les seuls freins ne suffisent pas. **Rappel de cours** : PFD sur un solide en translation de direction $\vec x$ : $m a = \sum F_x$ ; frottement de Coulomb en glissement : $T = -f N$ (opposé au mouvement) ; TEC intégré : $\Delta E_c = \sum W(\vec F)$ ; Euler explicite : $y_{i+1} = y_i + \Delta t\, f(t_i, y_i)$.

### Q1
> [!INDICATION]
> Isoler l'avion entier (carlingue + roues bloquées) ; faire le bilan des actions (poids, piste, air) et utiliser le théorème de la résultante dynamique projeté sur la direction du mouvement.

> [!INDICATION]
> Roues bloquées qui glissent = frottement de Coulomb en phase de glissement : la résultante tangentielle vaut $-f$ fois la résultante normale. L'équilibre vertical donne la résultante normale totale.

#### Solution
On isole l'avion. Actions : poids $Mg$ (vertical), actions de la piste $\sum_i \vec R(P\to R_i) = \sum T_i\,\vec x + \sum N_i\,\vec y$, force aérodynamique $\vec F_a = -\frac{1}{2}\rho S C_x v^2\,\vec x$. Glissement des roues bloquées : $\sum T_i = -f\sum N_i$ ; équilibre vertical : $\sum N_i = Mg$. Théorème de la résultante dynamique projeté sur $\vec x$ :

$$M a = -f M g - \frac{1}{2}\rho S C_x v^2$$

$$\boxed{a = -f g - \frac{\rho S C_x}{2M}\,v^2}$$

soit $a = A_0 + A_1 v^2$ avec $A_0 = -fg = -1\ \text{m.s}^{-2}$ et $A_1 = -\dfrac{\rho S C_x}{2M} < 0$.

> [!PIEGE]
> Ne pas écrire $T = +fN$ : en glissement, la composante tangentielle s'oppose au mouvement. Ne pas oublier la traînée aérodynamique, qui s'ajoute au freinage.

### Q2
> [!INDICATION]
> Appliquer le TEC sous forme intégrée entre l'instant du contact (vitesse $v_0$) et l'arrêt (vitesse nulle) ; exprimer les travaux des frottements et de l'aérodynamique sous forme intégrale.

#### Solution
L'avion et ses roues bloquées sont en translation. Le poids et les réactions normales, perpendiculaires à la vitesse, ont une puissance nulle. Le théorème de l'énergie cinétique intégré du contact à l'arrêt donne

$$\Delta E_c = W_f + W_a$$

$$E_c(T) - E_c(0) = -\frac{1}{2}M v_0^2$$

$$W_f = \int_0^T (-fMg)\,v(t)\,dt$$

$$W_a = -\int_0^T \frac{1}{2}\rho S C_x v(t)^3\,dt$$

Énergie à dissiper, avec $v_0 = 260/3{,}6 \approx 72{,}22$ m.s$^{-1}$ et $M = 4{,}0\times10^5$ kg :

$$E_c(0) = \frac{1}{2}M v_0^2$$

$$\boxed{E_c(0) \approx 1{,}04\times10^9\ \text{J}}$$

(≈ 1,04 GJ.)

> [!METHODE]
> TEC intégré : toujours faire apparaître l'état initial et l'état final ; ici l'état final est l'arrêt ($E_c = 0$), donc toute l'énergie cinétique initiale est à dissiper.

### Q3
> [!INDICATION]
> Repérer où la liste `V` reçoit la nouvelle vitesse. Quel indice permet de retrouver $v_i$ avant et après cet ajout ?

#### Solution
$$v_{i+1} = v_i + \Delta t\, F(v_i)$$

avec $F(v_i) = A_0 + A_1 v_i^2$

$$x_{i+1} = x_i + \Delta t\, v_i$$

$$W_{a,i+1} = W_{a,i} - \Delta t\, \frac{1}{2}\rho S C_x\, v_i^3$$

$$W_{f,i+1} = W_{f,i} - \Delta t\, f M g\, v_i$$

Les quatre lignes à compléter dans le cahier-réponse sont

```python
while v > 0:                              # 13
    v = v + pas * FI(v)                   # 14
    x.append(x[-1] + pas * V[-1])         # 15
    V.append(v)                            # 16, fournie
    Wf.append(Wf[-1] + M*A0*v*pas)         # 17, fournie
    Wa.append(Wa[-1] + M*A1*V[-2]**3*pas)  # 18
```

À la ligne 15, `V[-1]` vaut encore $v_i$. Après l'ajout de $v_{i+1}$ à la ligne 16, `V[-2]` vaut $v_i$. La ligne 17 fournie utilise déjà $v_{i+1}$ pour le frottement. Pour appliquer aussi Euler à gauche à $W_f$, il faudrait y remplacer `v` par `V[-2]`.

> [!PIEGE]
> Pour Euler explicite, toutes les dérivées sont évaluées avec la vitesse du début du pas. Le travail élémentaire de la traînée vaut $dW_a=\vec F_a\cdot\vec v\,dt=-\frac12\rho SC_xv^3\,dt$.

### Q4
> [!INDICATION]
> Quelle est la composante de la force de frottement suivant le déplacement ? Comparer le signe de son travail à celui de l'ordonnée sur la figure 5.

#### Solution
La composante tangentielle totale vaut $-fMg$ pendant tout le glissement. En intégrant le travail élémentaire entre l'origine et la position $x$, on trouve

$$W_f(x)=\int_0^x(-fMg)\,d\xi=-fMg\,x$$

Le travail algébrique est négatif. La figure 5 représente l'énergie dissipée $-W_f(x)=fMg\,x$, donc une **droite croissante passant par l'origine**. Sa pente est la valeur absolue de la résultante des frottements.

### Q5
> [!INDICATION]
> Lire chaque abscisse à 100 % d'énergie dissipée. Pour la glace, déduire la distance admissible de la fraction de piste qui doit rester libre (figure 2).

#### Solution
Les deux graphiques montrent une énergie dissipée croissante, presque linéaire pour le total. À l'arrêt, $-(W_f+W_a)=E_c(0)$, soit environ 1,04 GJ ou 100 %. Sur la figure 5, vers 710 m, on lit environ 0,84 GJ pour le frottement et 0,19 GJ pour la traînée. Cette dernière contribution s'aplatit quand la vitesse diminue. La figure 6.a donne des parts voisines de 68 % et 32 %, contre environ 81 % et 19 % en simulation.

La pente de la droite de la figure 5 donne $f\simeq 0{,}84\times10^9/(710\,Mg)\simeq 0{,}30$. Cette simulation est plus proche du cas sec que du cas glacé du tableau 1 ($f=0{,}1$).

Sur glace ou piste mouillée, l'exigence 1.5.1 impose de laisser libre un tiers de la piste, donc $d\leq 2L/3=1\,800\ \mathrm{m}$. Sur piste sèche, on compare à la longueur disponible de 2 700 m.

| Piste | Sans inverseur (figures 6.a, 6.c) | Avec inverseurs (figures 6.b, 6.d) |
|---|---|---|
| Sèche | ≈ 800 m, conforme | ≈ 750 m, conforme |
| Glacée | ≈ 3 850 m, non conforme | ≈ 1 150 m, conforme |

> [!METHODE]
> Sur ce type de graphe « pourcentage d'énergie dissipée en fonction de la distance », la distance d'arrêt se lit à l'ordonnée 100 %.

### Q6
> [!INDICATION]
> Comparer (a) vs (b) puis (c) vs (d) : quelle part supplémentaire dissipe l'inverseur, et comment évolue la distance d'arrêt ? Penser au rôle pour la compagnie (sécurité, usure des freins).

#### Solution
Sur piste sèche, le gain est modeste, environ $800-750=50\ \mathrm{m}$, soit 6 %. Sur glace, la distance diminue d'environ $3\,850-1\,150=2\,700\ \mathrm{m}$, soit **70 %**. L'inversion dissipe environ 15 % de l'énergie initiale sur le sec et près de la moitié sur glace (zones gris moyen de la figure 6).

La contre-poussée dépend peu de l'adhérence des pneus. La compagnie peut ainsi desservir une piste qui serait trop courte dans les conditions de l'étude, limiter les déroutements et réduire l'échauffement et l'usure des freins.

#### Compléments de cours — Partie 2 (freinage : PFD, TEC, Euler explicite)

**PFD et frottement de Coulomb.** Sur un solide en translation, $m\vec a = \sum\vec F$ ; en glissement, la composante tangentielle du contact vaut $T = -fN$, opposée à la vitesse de glissement (Q1). L'aérodynamique ajoute une traînée $\vec F_a = -\frac{1}{2}\rho SC_xv^2\vec x$, d'où une décélération de la forme $a = A_0 + A_1v^2$ avec $A_0 = -fg$ et $A_1 = -\rho SC_x/(2M)$.

**TEC intégré.** $\Delta E_c = \sum W(\vec F)$ entre deux instants (Q2) : ici $E_c$ passe de $\frac{1}{2}Mv_0^2$ à 0, l'énergie est dissipée par les frottements (travail $-fMgd$) et la traînée ($-\int\frac{1}{2}\rho SC_xv^3dt$).

Pour l'A380, $v_0 \simeq 72{,}22$ m/s, $M = 4\times10^5$ kg → $E_c(0) \approx 1{,}04$ GJ.

**Schéma d'Euler explicite.** $y_{i+1} = y_i + \Delta t\,f(t_i,y_i)$ (Q3) : on évalue la dérivée à gauche ; le travail élémentaire d'une force $\vec F$ vaut $dW = \vec F\cdot\vec v\,dt$. Pour une force constante, $W=\vec F\cdot\overrightarrow{AB}$ (droite en $x$, Q4). Lecture d'un graphe « % d'énergie dissipée en fonction de la distance » : la distance d'arrêt est l'abscisse où la courbe atteint 100 % (Q5–Q6).

## Partie 3 — Analyse de la chaîne structurelle de l'eTras®

Rappel : une chaîne de puissance relie la source d'énergie à l'effecteur (avec les adaptateurs), une chaîne d'information relie consigne, calculateur et capteurs. **Rappel de cours** : schéma-bloc d'un asservissement = consigne → comparateur (écart) → correcteur → actionneur → système → sortie, avec retour capteur.

### Q7
> [!INDICATION]
> Suivre le flux de puissance depuis le réseau avion (115 V~, 360–800 Hz) jusqu'aux volets, en nommant TRCU, moteur, flex-shafts, vis-écrou ; puis la chaîne d'information (calculateur, codeur incrémental, RVDT).

#### Solution
**Chaîne de puissance**

- Alimenter le système par la génératrice du turboréacteur (115 V alternatif, 360 à 800 Hz).
- Distribuer la puissance avec l'électronique du TRCU, qui fournit du 24 V continu.
- Convertir l'énergie électrique en rotation avec l'unique moteur à courant continu de 25 kW.
- Transmettre la rotation par les flex-shafts primaires et secondaires et les renvois d'angle. Les quatre systèmes vis-écrou la transforment en translation de la nacelle. Les bielles commandent alors la rotation des volets, qui dévient le flux secondaire.

**Chaîne d'information**

Le codeur incrémental acquiert la position angulaire du moteur. Les quatre capteurs RVDT mesurent les positions angulaires des vis pour contrôler leur synchronisme. Le calculateur de l'inverseur traite ces mesures et la consigne, puis envoie les ordres au TRCU.

### Q8
> [!INDICATION]
> Suivre les grandeurs de la consigne aux volets. Identifier l'arbre qui porte le codeur et le bloc qui reçoit la perturbation mécanique.

#### Solution
Le comparateur forme $\varepsilon=N_c-N_m$. Le codeur prélève $\theta_m$ en amont du flex-shaft. Le couple résistant $C_r$ agit sur le moteur.

```text
θc → [Adaptateur] → Nc → (+) → ε → [Correcteur + TRCU] → Um → [Moteur] → θm
                          −                                      ↑        │
                          ↑                                     Cr        │
                          └──────── Nm ← [Codeur incrémental] ←───────────┘

θm → [Flex-shaft] → θf → [Vis-écrou] → λv → [Nacelle, bielles et volets] → θb
```

#### Compléments de cours — Partie 3 (chaînes de puissance et d'information, schéma-bloc)

**Chaîne de puissance / chaîne d'information.** La chaîne de puissance suit l'énergie (source → adaptateur → actionneur → transmission → effecteur, Q7) ; la chaîne d'information suit les consignes et les mesures (calculateur → actionneur, capteurs → calculateur). Ici : TRCU = adaptateur (115 V~ 360–800 Hz → 24 V=), moteur CC = actionneur, flex-shafts + vis-écrou = transmission, partie mobile et volets = effecteur ; le codeur assure le retour en position du moteur (Q8) et les RVDT surveillent la synchronisation des vis (Q7).

**Schéma-bloc d'un asservissement.** Consigne → comparateur (écart = consigne − mesure) → correcteur → actionneur → système → sortie, avec rebouclage par le capteur ; les perturbations (ici le couple de contre-poussée $C_r$) s'injectent sur la chaîne directe (Q8).

## Partie 4 — Modélisation du comportement du système en aval des flex-shafts

### Q9
> [!INDICATION]
> Une rotation d'angle $\theta$ autour d'un axe $\vec z$ s'écrit : $\vec x' = \cos\theta\,\vec x + \sin\theta\,\vec y$ et $\vec y' = -\sin\theta\,\vec x + \cos\theta\,\vec y$. Identifier l'axe de chaque rotation (x0 pour θf, z2 pour θb, z3 pour θ43, z0 pour θ40).

#### Solution
La glissière conserve l'orientation de la base 2, donc $\mathcal B_2=\mathcal B_0$. Les normales sortant du plan de chaque figure directe sont $\vec x_1=\vec x_0$ pour la vis et $\vec z_4=\vec z_3=\vec z_2=\vec z_0$ pour les autres rotations. On a $\theta_{40}=\theta_b+\theta_{43}$ modulo $2\pi$.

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
> Fermer la chaîne de $O_1$ à $O_1$ en passant par $O_2$, $O_3$ et $O_4$. Attention à la direction du vecteur porté par la bielle 4.

> [!INDICATION]
> Isoler les deux composantes de $\overrightarrow{O_3O_4}$ et utiliser sa longueur pour éliminer $\theta_{40}$. Repérer la position de $O_4$ par rapport à $O_3$ pour choisir la racine.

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

> [!METHODE]
> Fermeture géométrique d'une chaîne de solides : $\sum \overrightarrow{A_iA_{i+1}} = \vec 0$, chaque vecteur exprimé dans la base du solide qui le porte, puis projection sur une base fixe grâce aux angles de paramétrage.

### Q11
> [!INDICATION]
> La course est $C = \lambda(\theta_{b,max}) - \lambda(\theta_{b,min})$ avec $\theta_b \in [5^\circ; 85^\circ]$ ; la lire sur la Figure 9 et la comparer à l'exigence du diagramme (Figure 2).

#### Solution
Sur la figure 9, $\lambda$ croît d'environ 250 mm à 785 mm entre $5^\circ$ et $85^\circ$. La loi de la Q10 avec les cotes du tableau 3 donne respectivement 250 mm et 786 mm à un millimètre près.

$$C = \lambda(85^\circ) - \lambda(5^\circ)$$

$$\boxed{C \approx 536\ \text{mm} \approx 0{,}54\ \text{m}}$$

La course d'environ 54 cm **dépasse les 50 cm requis** par l'exigence 1.2.2.

### Q12
> [!INDICATION]
> Comparer la plage angulaire parcourue à celle où une tangente approche correctement la courbe. Observer la variation de pente sur la figure 11.b.

> [!INDICATION]
> Repérer dans l'annexe 2 la méthode d'entraînement et les deux attributs qui fournissent la pente et l'ordonnée à l'origine.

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
> [!INDICATION]
> Lire les axes de la figure 11.a, choisir deux points éloignés sur la droite et dériver la loi affine par rapport au temps. Vérifier les unités du rapport demandé.

#### Solution
$$K_{cc} = \frac{\omega_b}{V_{20}}$$

En dérivant $\lambda=a\theta_b+b$, on obtient $V_{20}=a\omega_b$ dans les unités de la régression. Sur la droite de la figure 11.a, on lit environ 300 mm à $5^\circ$ et 800 mm à $85^\circ$, d'où

$$a\simeq\frac{800-300}{85-5}=6{,}25\ \mathrm{mm/{}^\circ}.$$

Le gain cherché est l'inverse de cette pente. On multiplie la valeur en degrés par millimètre par $10^3\pi/180$ pour passer en radians par mètre.

$$\boxed{K_{cc}=\frac{1}{a}\simeq 0{,}16\ {}^\circ\mathrm{mm}^{-1}\simeq 2{,}8\ \mathrm{rad\,m^{-1}}}$$

### Q14
> [!INDICATION]
> Combien de tours faut-il à la vis pour parcourir la course ? Convertir la fréquence de rotation en tours par seconde.

#### Solution
On suppose que la vis effectue autant de tours que le moteur. En ouverture, avec $N_m$ en tours par minute, la vitesse de translation en valeur absolue vaut

$$V_{20} = \frac{p\,N_m}{60}$$

soit $V_{20} \approx 0{,}267\ \text{m.s}^{-1}$. Le temps d'ouverture :

$$t_{ouv}=\frac{C}{V_{20}}=\frac{60C}{pN_m}$$

$$\boxed{t_{ouv}\simeq\frac{60\times536}{8\times2\,000}\ \mathrm{s}\simeq 2{,}0\ \mathrm{s}}$$

À vitesse constante, le temps obtenu est **inférieur aux 3 s** de l'exigence 1.1.1. La figure 22 donne environ 2,6 s pour le système asservi, également conforme.

> [!PIEGE]
> Exprimer le pas et la course dans la même unité de longueur. Le facteur 60 convertit les minutes en secondes.

### Q15
> [!INDICATION]
> La pression uniforme $p_s$ sur la surface du volet donne une résultante normale au volet, appliquée au centre de poussée (milieu du volet) ; calculer le moment en $O_2$.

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
> [!INDICATION]
> Identifier les deux liaisons en parallèle entre la vis et le bâti. Pour chaque solide, rechercher aussi les actions à distance et les efforts imposés.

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
> [!INDICATION]
> Quelle direction principale déduit-on d'un plan de symétrie matérielle passant par le point de calcul ? Quelle égalité supplémentaire impose une symétrie de révolution ?

#### Solution
**Vis 1.** On assimile la vis à un solide de révolution d'axe $(O_0,\vec x_0)$. Les plans contenant cet axe sont des plans de symétrie matérielle. Leurs normales sont des directions principales en $O_0$, donc la matrice est diagonale. L'invariance par rotation d'un quart de tour impose $B_1=C_1$.

**Volet 3.** Pour la plaque rectangulaire homogène de la figure 12, les plans médians passant par $G_3$ et normaux à $\vec x_3$, $\vec y_3$ et $\vec z_3$ sont des plans de symétrie. Leurs normales forment donc une base principale en $G_3$.

La plaque mince est dans le plan $(G_3,\vec x_3,\vec z_3)$, ce qui donne dans la limite d'épaisseur nulle $B_3=A_3+C_3$.

### Q18
> [!INDICATION]
> Additionner les énergies cinétiques de la vis, de l'écrou et du volet, la masse de la bielle étant négligée. Exprimer toutes les vitesses en fonction de celle de la vis.

> [!INDICATION]
> Pour le volet 3, $V(G_3/0)^2 = V_{20}^2 + (L_3\omega_b/2)^2 + 2\vec V(O_2)\cdot(\omega_b\vec z\wedge\overrightarrow{O_2G_3})$ ; le produit scalaire fait apparaître $\sin\theta_b$.

#### Solution
On identifie l'énergie cinétique de $\{1,2,3,4\}/0$ à $\frac12 J_{eq}\omega_1^2$, avec $\omega_1=\dot\theta_f$. La bielle 4 a une masse négligeable. Le pas est à droite et la vis est fixe en translation. La vitesse axiale de 1 par rapport à 2 vaut donc $-V_{20}=p\omega_1/(2\pi)$.

On pose $r=p/(2\pi)>0$. Ainsi $V_{20}=-r\omega_1$ et $\omega_b=K_{cc}V_{20}$. Le volet a un mouvement plan général.

$$\vec V(G_3/0)=V_{20}\vec x_0+\frac{L_3}{2}\omega_b\vec y_3$$

Comme $\vec x_0\cdot\vec y_3=-\sin\theta_b$, on obtient

$$V(G_3/0)^2 = V_{20}^2 + \frac{L_3^2\omega_b^2}{4} - L_3 V_{20}\omega_b\sin\theta_b$$

$$E_c = \frac{1}{2}A_1\omega_1^2 + \frac{1}{2}M_2V_{20}^2 + \frac{1}{2}M_3V(G_3/0)^2 + \frac{1}{2}C_3\omega_b^2$$

$$E_c = \frac{1}{2}J_{eq}\omega_1^2$$

En remplaçant les vitesses, seuls des termes en $r^2$ subsistent dans les contributions de 2 et 3.

$$\boxed{J_{eq} = A_{eq} + B_{eq}\sin\theta_b}$$

$$A_{eq} = A_1 + r^2(M_2+M_3) + (K_{cc}r)^2\left(C_3 + \frac{M_3L_3^2}{4}\right)$$

$$B_{eq} = -M_3L_3K_{cc}r^2$$

> [!METHODE]
> Inertie équivalente ramenée sur un axe : écrire $E_c = \frac{1}{2}J_{eq}\omega^2$ en exprimant toutes les vitesses en fonction de $\omega$ grâce aux rapports cinématiques.

### Q19
> [!INDICATION]
> Isoler les quatre solides mobiles et reprendre l'énergie cinétique de la Q18. Quelles puissances s'annulent du fait des liaisons parfaites ?

> [!INDICATION]
> Réduire le torseur de l'air en $O_2$, point mobile, et tenir compte du déplacement vertical de $G_3$. Distinguer le mouvement de la situation d'équilibre.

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
> [!INDICATION]
> Comparer le couple des phases A et C à celui de la phase B. Quelle phase correspond à la vitesse nominale ?

> [!INDICATION]
> Convertir 2000 tr/min en rad/s ($\times 2\pi/60$) ; comparer la puissance obtenue à la puissance disponible du moteur (25 kW) pour conclure.

#### Solution
La phase **A** correspond à l'accélération initiale (environ $+14\ \mathrm{N\,m}$), **B** à l'ouverture à vitesse stabilisée et **C** au freinage final (environ $-26{,}5\ \mathrm{N\,m}$). En B, le couple varie d'environ $-5{,}3$ à $-7\ \mathrm{N\,m}$. La puissance mécanique vaut $P=C_m\Omega_m$. À 2 000 tr/min, sa valeur absolue maximale en phase B se calcule ainsi.

$$|\Omega_m|=\frac{2\pi N_m}{60}\simeq 209{,}4\ \mathrm{rad\,s^{-1}}$$

$$\boxed{\max_B |P|\simeq 7\times209{,}4\ \mathrm{W}\simeq 1{,}47\ \mathrm{kW}}$$

Pour une vitesse moteur comptée positive, le couple négatif en B correspond à une puissance absorbée par le moteur. La puissance échangée reste très inférieure aux **25 kW** annoncés en partie 3. Il faut aussi pouvoir freiner la charge.

### Q21
> [!INDICATION]
> Examiner les pointes de couple au démarrage et au freinage. Que peut-on déduire de la courbe sans connaître la vitesse instantanée pendant ces phases ?

#### Solution
Le dimensionnement doit tenir compte du démarrage et du freinage. La pointe de couple en C atteint environ $26{,}5\ \mathrm{N\,m}$, soit près de quatre fois le maximum en B en valeur absolue. Même à 2 000 tr/min, cette pointe correspondrait à environ $26{,}5\times 209{,}4\simeq 5\,550\ \mathrm{W}$ pour l'ensemble des volets.

Cela justifie une réserve par rapport au régime stabilisé. **Les données ne permettent pas d'établir la nécessité de 22 kW.** Il manque notamment les conditions de charge les plus sévères et les rendements. La partie 3 annonce 25 kW et la Q21 cite 22 kW, sans préciser de distinction entre puissances nominale et de crête.

### Q22
> [!INDICATION]
> Compter les mouvements autorisés par chaque liaison de la figure 15 et en déduire le nombre de contraintes. Comparer en particulier le symbole en $O_3$ à celui de la figure 13.

> [!INDICATION]
> Repérer les cycles du graphe des liaisons (3 cycles indépendants) ; la sphère-cylindre de même axe que le pivot ajoute des contraintes redondantes : quel rôle réel joue-t-elle en bout de vis ?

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

> [!METHODE]
> Chaque liaison spatiale de mobilité $m_i$ apporte $c_i=6-m_i$ contraintes. Dans $h=\sum_i c_i-6(n-1)+m$, la mobilité globale $m$ inclut les mobilités internes éventuelles.

#### Compléments de cours — Partie 4 (cinématique, actions mécaniques, hyperstatisme)

**Fermeture géométrique et régression.** Toute chaîne cinématique fermée se traite par $\sum\overrightarrow{A_iA_{i+1}} = \vec 0$ projetée sur une base fixe (Q10). Pour obtenir un modèle linéaire continu entre deux grandeurs, la régression linéaire univariée (moindres carrés, Q12) ajuste une droite sur l'ensemble des mesures. Il faut contrôler la variation locale de pente avant d'en déduire un rapport de vitesses constant (Q11–Q13).

**Torseurs d'action de contact et de pression.** Pression uniforme $p$ sur une surface plane $S$ de normale extérieure $\vec n$ : résultante $-pS\vec n$ appliquée au centre de poussée (Q15). Le torseur se réduit en tout point par la relation $\vec M(B) = \vec M(A) + \overrightarrow{BA}\wedge\vec R$.

**Inertie équivalente et théorèmes de la mécanique.** $E_c = \frac{1}{2}J_{eq}\omega^2$ avec toutes les vitesses exprimées en fonction de $\omega$ (Q18). Si $J_{eq}$ varie, le théorème de l'énergie cinétique fait intervenir sa dérivée. Une force appliquée au volet contribue au bilan des puissances par sa résultante et son moment au point de réduction (Q19). Degré d'hyperstatisme $h = \sum c - 6(n-1) + m$ (Q22).

## Partie 5 — Étude de l'asservissement de la chaîne de transmission de puissance

**Rappel de cours** : moteur CC : $u = Ri + L\frac{di}{dt} + e$, $C_m = K_m i$, $e = K_m\omega$, $J_m\dot\omega = C_m - C_r$ ; fonctions de transfert en Heaviside.

Pour un retour unitaire négatif, FTBF = FTBO/(1+FTBO). On utilise le correcteur PI $C(p) = K_c\frac{1+\tau p}{\tau p}$ et le correcteur à avance de phase, dont le maximum vérifie $\sin\phi_{max} = \frac{a-1}{a+1}$ en $\omega_{max} = \frac{1}{\tau\sqrt a}$.

### Q23
> [!INDICATION]
> Passer chaque équation du moteur dans le domaine de Laplace (Heaviside) et lire les quatre blocs du schéma de la Figure 17 : entrée électrique, couplage courant-couple, équation mécanique, couplage vitesse-f.c.e.m.

#### Solution
Les conditions initiales sont nulles. L'équation électrique donne $(R+Lp)I=U-E$, le couplage donne $C_m=K_m I$ et $E=K_m\Omega_m$, et l'équation mécanique donne $J_mp\Omega_m=C_m-C_r$. On lit donc les quatre blocs de la figure 17.

$$H_1(p) = \frac{1}{R+Lp}$$

$$K_2(p) = K_m$$

$$H_3(p) = \frac{1}{J_m p}$$

$$K_4(p) = K_m$$

### Q24
> [!INDICATION]
> Le comparateur doit recevoir deux grandeurs de même nature. Où prélever le courant réel ? Conserver aussi les deux entrées soustractives de la figure 17.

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
> [!INDICATION]
> Identifier le modèle sur la courbe corrigée de la figure 18. Relever le plateau et l'instant où le courant atteint 63 % de sa variation finale. Vérifier l'unité de l'axe horizontal.

#### Solution
La réponse corrigée de la figure 18 est monotone et d'allure exponentielle. Pour un échelon supposé de 1 A, le plateau de 1 A donne un gain statique sans dimension voisin de 1. Le courant atteint environ 0,63 A à $0{,}10\ \mathrm{ms}$. On retient donc un **premier ordre** de constante de temps $\tau_b\simeq10^{-4}\ \mathrm{s}$, sans retard perceptible.

$$\boxed{\frac{I(p)}{I_c(p)}\simeq\frac{1}{1+10^{-4}p}}$$

Sur cette durée très courte, si la variation de force contre-électromotrice est négligeable, le PI avec $\tau=L/R$ compense le pôle électrique. On retrouve alors

$$\begin{aligned}
C(p)H_1(p)&=\frac{K_c}{Lp},\\
\frac{I(p)}{I_c(p)}&\simeq\frac{K_a C(p)H_1(p)}{1+R_e C(p)H_1(p)}\\
&=\frac{K_a/R_e}{1+\dfrac{L}{R_e K_c}p}.
\end{aligned}$$

> [!METHODE]
> Sur une réponse indicielle du premier ordre, on lit la constante de temps à 63 % du plateau. Pour le temps de réponse à 5 %, on cherche l'entrée définitive dans la bande de 95 % à 105 % du plateau.

### Q26
> [!INDICATION]
> Comparer les deux valeurs finales au courant demandé, puis le temps de réponse de la boucle corrigée au seuil de l'exigence 1.4.1.

#### Solution
Sans correction, pour une consigne de 1 A, le courant se stabilise vers 0,09 A, soit une erreur d'environ 0,91 A. Avec le PI, l'intégrateur annule en régime établi l'écart au comparateur pour cet essai. Avec $K_a=R_e$, **l'erreur statique de courant est nulle**, en accord avec le plateau mesuré.

Pour le premier ordre identifié, le temps de réponse à 5 % vérifie $\exp(-t_{5\,\%}/\tau_b)=0{,}05$, soit

$$t_{5\,\%}=\tau_b\ln 20\simeq 0{,}30\ \mathrm{ms}.$$

Le modèle avec $\tau_b=0{,}10\ \mathrm{ms}$ donne environ 0,2996 ms. Le seuil strict de 0,3 ms est donc tout juste respecté dans ce modèle. **La précision du graphique ne permet pas de garantir l'inégalité stricte.** L'amélioration manifeste porte sur la précision statique.

### Q27
> [!INDICATION]
> Dans la figure 19, suivre les deux branches issues de l'écart des vitesses. Laquelle doit reconstituer une différence de positions angulaires ?

#### Solution
La branche haute de la figure 19 produit le couple de frottement $C_{ff}$ et la branche médiane le couple élastique $C_e$. À conditions initiales nulles, la torsion s'obtient en intégrant la différence de vitesses. L'équation de la vis est $J_rp\Omega_f=C_{ff}+C_e$.

$$G_1(p) = f$$

$$G_2(p) = \frac{k}{p}$$

$$G_3(p) = \frac{1}{J_rp}$$

$$C_e(p) = \frac{k}{p}(\Omega_m - \Omega_f)$$

### Q28
> [!INDICATION]
> $C_r = (f + k/p)(\Omega_m - \Omega_f)$ et $\Omega_f = C_r/(J_rp)$ : isoler $\Omega_f/\Omega_m$.

#### Solution
Les deux branches en parallèle s'ajoutent, donc $J_rp\Omega_f=(f+k/p)(\Omega_m-\Omega_f)$. En regroupant les termes en $\Omega_f$, on trouve

$$\frac{\Omega_f(p)}{\Omega_m(p)} = \frac{f + k/p}{J_rp + f + k/p}$$

$$\boxed{\frac{\Omega_f(p)}{\Omega_m(p)} = \frac{fp+k}{J_rp^2 + fp + k}}$$

### Q29
> [!INDICATION]
> Former le transfert de l'écart à partir de la Q28. Multiplier par la transformée de Laplace d'une rampe avant d'appliquer le théorème de la valeur finale.

#### Solution
On pose $\Delta\Omega=\Omega_m-\Omega_f$. D'après la Q28, $\Delta\Omega/\Omega_m=J_rp^2/(J_rp^2+fp+k)$. Pour la rampe $\omega_m(t)=a_{m0}t$, on a $\Omega_m(p)=a_{m0}/p^2$, d'où

$$\Delta\Omega(p) = \frac{a_{m0}J_r}{J_rp^2+fp+k}$$

Pour $J_r,f,k>0$, les racines du dénominateur ont une somme négative et un produit positif. Réelles ou complexes conjuguées, elles ont donc une partie réelle strictement négative. Le théorème de la valeur finale donne

$$\boxed{\lim_{t\to\infty}(\omega_m-\omega_f)=\lim_{p\to0}\frac{p\,a_{m0}J_r}{J_rp^2+fp+k}=0}$$

### Q30
> [!INDICATION]
> Chercher la torsion du flexible en intégrant l'écart de vitesse. Quelle branche de la figure 19 transmet le couple d'accélération à long terme ?

#### Solution
Les vitesses se rejoignent, donc $C_{ff}=f(\omega_m-\omega_f)\to0$. La torsion a pour transformée $\Delta\Theta(p)=\Delta\Omega(p)/p$. En utilisant la Q29 et le théorème de la valeur finale,

$$\lim_{t\to\infty}(\theta_m-\theta_f)=\lim_{p\to0}\Delta\Omega(p)=\frac{a_{m0}J_r}{k}.$$

Le flex-shaft transmet la rampe **sans erreur permanente de vitesse**, mais conserve une torsion constante. Le ressort fournit à lui seul le couple d'accélération $C_e\to J_r a_{m0}$.

### Q31
> [!INDICATION]
> Séparer le gain constant, le zéro et le pôle. Placer les deux cassures sur un axe logarithmique, puis additionner les contributions en décibels et en phase.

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
> [!INDICATION]
> Distinguer la coupure actuelle de la coupure visée. Quelle phase de boucle ouverte faut-il à la pulsation visée pour disposer de la marge demandée ?

#### Solution
La figure 21 situe la coupure **sans correction** près de $\omega_{BP}/100$. À la pulsation visée $\omega_{BP}$, on lit, à la précision des graduations, un gain voisin de $-40\ \mathrm{dB}$ et une phase voisine de $-180^\circ$.

Pour une marge de $45^\circ$, il faut une phase de boucle ouverte de $-180^\circ+45^\circ=-135^\circ$ à la nouvelle coupure. En centrant l'avance sur $\omega_{BP}$, on retient donc, avec ces lectures arrondies,

$$\boxed{\phi_{\max}\simeq45^\circ}$$

### Q33
> [!INDICATION]
> Isoler $a$ dans la relation donnant le sinus de l'avance maximale. Centrer cette avance sur $\omega_{BP}$, puis compenser le gain de la boucle non corrigée à cette même pulsation.

#### Solution
On utilise $\sin\phi_{\max}=(a-1)/(a+1)$ et la lecture arrondie de la Q32.

$$a=\frac{1+\sin\phi_{\max}}{1-\sin\phi_{\max}}$$

$$\boxed{a = 3+2\sqrt2 \approx 5{,}83}$$

On impose $\omega_{\max}=\omega_{BP}$, d'où

$$\boxed{\tau=\frac{1}{\omega_{BP}\sqrt a}}$$

Soit $G_{BP}$ le gain en décibels de la boucle ouverte non corrigée à $\omega_{BP}$. À cette pulsation, le correcteur a pour module $C_2\sqrt a$. La condition de coupure s'écrit

$$G_{BP}+20\log_{10}(C_2\sqrt a)=0.$$

Avec $G_{BP}\simeq-40\ \mathrm{dB}$, le calcul demandé est donc

$$\boxed{C_2=\frac{10^{-G_{BP}/20}}{\sqrt a}\simeq\frac{10^{40/20}}{\sqrt{5{,}83}}\simeq41{,}4}$$

La figure 21 ne donne pas de valeur absolue de $\omega_{BP}$. Le réglage est sensible aux arrondis de lecture. En lisant plus finement le tracé à $\omega_{BP}$, on trouve environ $-38{,}1\ \mathrm{dB}$ et $-182{,}5^\circ$.

Pour viser la même marge de $45^\circ$ avec ces valeurs, il faut prendre $\phi_{\max}\simeq47{,}5^\circ$, soit $a\simeq6{,}6$ et $C_2\simeq31$.

> [!METHODE]
> L'avance nécessaire est la différence entre la phase visée et la phase lue à la future coupure. Le gain se règle ensuite avec le module de la boucle non corrigée et celui du correcteur à cette pulsation.

#### Compléments de cours — Partie 5 (asservissement)

**Moteur à courant continu.** Quatre blocs (Q23) : $H_1 = 1/(R+Lp)$, $K_2 = K_m$, $H_3 = 1/(J_mp)$, $K_4 = K_m$ (retour f.c.e.m.). Asservissement en couple = asservissement en intensité (Q24–Q25) : à force contre-électromotrice quasi constante, le PI réglé avec $\tau=L/R$ compense le pôle électrique. Le modèle du premier ordre a pour constante de temps $L/(R_e K_c)$.

**Flex-shaft.** Modèle $C_r = f(\omega_m-\omega_f) + k(\theta_m-\theta_f)$ (Q27) : transfert $\Omega_f/\Omega_m = (fp+k)/(J_rp^2+fp+k)$ (Q28) ; en entrée rampe, erreur de vitesse nulle et torsion permanente $a_{m0}J_r/k$ (Q29–Q30, théorème de la valeur finale).

**Correcteur à avance de phase.** L'avance est maximale en $\omega_{\max}=1/(\tau\sqrt a)$, avec $\sin\phi_{\max}=(a-1)/(a+1)$. À la coupure, la marge de phase vaut $180^\circ$ plus la phase de la boucle ouverte corrigée exprimée en degrés. Le module de cette boucle doit y valoir 1.

## Partie 6 — Conclusion

### Q34
> [!INDICATION]
> Pour chacun des cinq identifiants du cahier-réponse, indiquer l'exigence, la valeur obtenue et le verdict. Distinguer la constante de temps du temps de réponse à 5 %.

> [!INDICATION]
> La Figure 22 (ouverture d'un volet en fonction du temps) illustre le critère de rapidité : lire le temps pour atteindre ≈ 85°.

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

**Méthodes à retenir** :

- Mécanique du point et TEC (Q1–Q6) : PFD sur l'isolé, frottement de Coulomb en glissement $T = -fN$, TEC intégré, Euler explicite, travail d'une force constante (droite en $x$) ; lecture d'un graphe « % d'énergie dissipée » à 100 % pour la distance d'arrêt.
- Cinématique des mécanismes (Q9–Q14) : fermetures géométriques projetées, régression linéaire univariée (Scikit-Learn, sans extrapolation), hélicoïdale $|V_{20}| = pN/60$, $t = C/|V_{20}|$.
- Actions mécaniques et dynamique (Q15–Q22) : torseur de pression (centre de poussée), matrices d'inertie (symétries), inertie équivalente par identification de l’énergie cinétique, bilan des puissances en mouvement et équilibre statique, hyperstatisme $h = \sum c - 6(n-1) + m$.
- **Asservissement (Q23–Q33)**. La boucle de courant corrigée a une constante de temps voisine de $0{,}10\ \mathrm{ms}$. Le transfert du flexible est $(fp+k)/(J_rp^2+fp+k)$. Pour une rampe de vitesse, la torsion tend vers $a_{m0}J_r/k$ et l'écart de vitesse vers zéro. Le correcteur à avance de phase est centré sur $\omega_{BP}$ avec $\tau=1/(\omega_{BP}\sqrt a)$. Son gain compense l'atténuation lue à cette pulsation.

**Pré-requis à revoir** : PFD et TEC, Euler explicite, torseurs et moments, matrices d'inertie, liaisons et hyperstatisme, moteur CC et fonctions de transfert, diagramme de Bode et marges de stabilité, théorème de la valeur finale, régression linéaire.

**Questions classiques transposables** : Q1–Q2 (freinage, TEC), Q10 (fermeture de chaîne), Q12 (régression vs linéarisation), Q18 (inertie équivalente), Q22 (hyperstatisme), Q25 (compensation de pôle), Q28–Q30 (flex-shaft, TVF), Q32–Q33 (avance de phase).

**Grandeurs numériques de référence du sujet**

- Freinage initial avec $A_0=-1\ \mathrm{m\,s^{-2}}$ et $E_c(0)\simeq1{,}04\ \mathrm{GJ}$.
- Ouverture sur une course $C\simeq0{,}536\ \mathrm{m}$ en 2,0 s à vitesse constante de $0{,}267\ \mathrm{m\,s^{-1}}$, et en 2,6 s sur la figure 22.
- Mécanisme de degré d'hyperstatisme $h=6$. Puissance maximale échangée en régime stabilisé d'environ 1,47 kW.
- Pour les lectures arrondies de $-40\ \mathrm{dB}$ et $-180^\circ$, on obtient $a=3+2\sqrt2\simeq 5{,}83$ et $C_2\simeq41{,}4$.
