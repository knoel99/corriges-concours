# CCINP MP — Sciences industrielles 2017 · Corrigé guidé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

**Rédaction** · mistral-large-4 High · vitesse non renseignée

## Présentation du sujet

Épreuve de Sciences industrielles du concours CCINP, filière MP, session 2017 (jeudi 4 mai, 14 h–18 h, **4 h**, calculatrices autorisées, 20 pages dont 16 d'énoncé et 4 de documents réponses à rendre). Le sujet porte sur le **Discovery IGS 730** (GE Healthcare) : une base motorisée **AGV** — deux roues motrices orientables et deux doubles roues folles — transporte un arceau d'imagerie ; le point **isocentre IC** doit rester immobile par rapport au patient lors des pivotements du système autour d'un axe vertical.

**Découpage et notions mobilisées** — 31 questions en trois parties :

- **Partie 2.1 (Q1–Q3)** : cinématique du solide (roulement sans glissement au contact roue/sol, composition des vitesses, changement de base) appliquée au pivotement de l'AGV ; objectif : vérifier l'exigence de précision de positionnement de l'axe de rotation (Id 1.1.2.1) ;
- **Partie 2.2 (Q4–Q17)** : asservissement en vitesse d'un moteur de propulsion modélisé par un moteur à courant continu équivalent — transformée de Laplace, schéma-bloc, FTBO/FTBF, forme canonique du second ordre ($K$, $\xi$, $\omega_0$), temps de réponse à 5 %, erreur statique, diagramme de Bode, marge de phase, correcteur PI (exigences Id 1.1.3) ;
- **Partie 2.3 (Q18–Q24)** : informatique embarquée (Python ou Scilab au choix, annexe p. 16) — odométrie différentielle, propagation de l'incertitude par la jacobienne ($\Sigma_2 = J_P\Sigma_pJ_P^T$), changement de repère global→local, prédiction des mesures laser, plus proche voisin et seuil, vecteur innovation ;
- **Partie 3 (Q25–Q31)** : mécanique du solide en translation (modèle plan) — TRD, TMD en un point, moment dynamique, adhérence de Coulomb à la limite du glissement, synthèse des décélérations limites (exigence Id 1.2.1.1).

**Difficulté et gestion du temps** : 4 h pour 31 questions, soit environ 7–8 minutes par question. Les questions de calcul direct rapportent vite : Q2–Q3 (géométrie), Q6–Q7, Q9, Q13–Q15 (formules), Q25–Q31 (mécanique avec valeurs numériques). Les questions de code (Q18–Q24) se rédigent calmement en suivant les relations admises. **Questions abordables à ne pas manquer** : Q1 (roulement sans glissement), Q5–Q7, Q25–Q27, Q29–Q31 (TRD/TMD guidés), Q22 (loi des cosinus). Les lectures graphiques (DR3, DR5, DR6) se préparent au brouillon.

**Limite de la source** : extraction texte sans OCR ; diagrammes SysML (figures 3 et 4), DR3 (abaque), DR4 (Bode), DR5 (réponses), DR6 (synthèse) et une partie de la figure 7 sont des images. Pour ces questions, la méthode est donnée et la réponse déductible du texte, avec la limite signalée (voir la revue).

## Partie 2.1 — Modélisation géométrique et cinématique de l'AGV

Cette partie fait le lien entre la condition de roulement sans glissement et l'orientation β de la roue motrice : c'est la géométrie du pivotement autour de l'isocentre. **Rappel de cours** : roulement sans glissement au point de contact $I_D$ : $\vec{V}(I_D, \text{solide}/R) = \vec{0}$ ; composition des vitesses $\vec{V}(A, S_2/S_0) = \vec{V}(A, S_2/S_1) + \vec{V}(A, S_1/S_0)$ ; champ des vitesses d'un solide en rotation : $\vec{V}(B, S/R) = \vec{V}(A, S/R) + \vec{\omega}(S/R)\wedge\overrightarrow{AB}$ ; changement de base par l'angle de paramétrage ($\vec{x_P} = \cos\beta\,\vec{x_C} + \sin\beta\,\vec{y_C}$).

### Q1
> [!INDICATION]
> Écrire la condition de roulement sans glissement en $I_D$ et composer les vitesses roue/cadre et cadre/sol.

> [!INDICATION]
> Exprimer $\vec{V}(I_D, \text{roue}/\text{cadre})$ avec le champ des vitesses (rotation $\dot{\theta}_D$ de la roue par rapport au cadre) et remarquer que $\overrightarrow{AI_D}$ est vertical, donc son moment avec la rotation du cadre autour de l'axe vertical est nul.

#### Solution
$\vec{V}(I_D, \text{roue}/R_0) = \vec{0}$. Par composition : $\vec{V}(I_D, \text{roue}/\text{cadre}) + \vec{V}(I_D, \text{cadre}/R_0) = \vec{0}$. Avec $\overrightarrow{AI_D} = -r\vec{z_0}$ et $\vec{\omega}(\text{roue}/\text{cadre}) = \dot{\theta}_D\vec{y_P}$ :

$$\vec{V}(I_D, \text{roue}/\text{cadre}) = \dot{\theta}_D\vec{y_P}\wedge(-r\vec{z_0}) = -r\dot{\theta}_D\vec{x_P}$$

et, le cadre tournant autour de $(I, \vec{z_0})$ : $\vec{V}(I_D, \text{cadre}/R_0) = \vec{V}(A, \text{cadre}/R_0)$. D'où :

$$\boxed{\vec{V}(\text{cadre}/R_0)(A) = r\,\dot{\theta}_D\,\vec{x_P}}$$

soit, dans la base $R_P$ :

$$\begin{pmatrix} r\,\dot{\theta}_D \\ 0 \\ 0 \end{pmatrix}_{R_P}$$

> [!METHODE]
> Roulement sans glissement : poser $\vec{V}(I_{\text{contact}}, \text{roue}/R_0) = \vec{0}$ et composer ; le bras de levier vertical $\overrightarrow{AI_D} = -r\vec{z_0}$ annule le moment de la rotation propre du cadre.

### Q2
> [!INDICATION]
> Quand $\Delta y = 0$, l'isocentre $IC$ est sur l'axe de rotation, donc $IC = I$. Traduire la relation $\overrightarrow{ICA}\cdot\vec{V}(\text{cadre}/R_0)(A) = 0$ avec le résultat de Q1.

> [!INDICATION]
> Exprimer $\overrightarrow{IA}$ dans la base du cadre (géométrie de la figure 7 : dimensions $a$ et $e/2$) et projeter sur $\vec{x_P}$ exprimée dans la base du cadre.

#### Solution
La condition devient $\overrightarrow{IA}\cdot\vec{x_P} = 0$. Avec $\overrightarrow{IA} = a\vec{x_C} + \frac{e}{2}\vec{y_C}$ et $\vec{x_P} = \cos\beta\vec{x_C} + \sin\beta\vec{y_C}$ :

$$a\cos\beta + \frac{e}{2}\sin\beta = 0$$

$$\boxed{\tan\beta = -\frac{2a}{e}}$$

$$\boxed{\beta = -\arctan(3{,}6) \approx -74{,}5° \; (\approx -1{,}30\ \text{rad})}$$

> [!PIEGE]
> Le signe négatif de β est cohérent avec la figure 7 ; ne pas oublier que $e/2$ est la demi-distance entre roues motrices, pas $e$.

### Q3
> [!INDICATION]
> Reprendre la condition générale $\overrightarrow{ICA}\cdot\vec{x_P} = 0$ avec le décalage $\Delta y$ de l'axe $(IC,\vec{z_0})$ par rapport à $(I,\vec{z_0})$ : exprimer $\overrightarrow{ICA}$ en fonction de $\overrightarrow{IA}$ et de $\Delta y$.

> [!INDICATION]
> Linéariser la relation obtenue autour de la configuration de référence ($\Delta y = 0$, $\beta = \beta_0$) : différencier, puis convertir $\Delta\beta = 10^{-3}°$ en radians.

#### Solution
$\overrightarrow{ICA} = \overrightarrow{IA} - \Delta y\,\vec{y_C}$, donc $a\cos\beta + (\frac{e}{2} - \Delta y)\sin\beta = 0$, soit $\Delta y = \frac{e}{2} + a\cot\beta$. Par différentiation autour de $(\beta_0, 0)$ :

$$\Delta y \approx -\frac{a}{\sin^2\beta_0}\Delta\beta$$

avec $\sin^2\beta_0 = \frac{4a^2}{4a^2+e^2} = 0{,}928$ et $\Delta\beta = 10^{-3}° = 1{,}75\times10^{-5}$ rad :

$$\boxed{|\Delta y| \approx 2{,}7\times10^{-2}\ \text{mm} \approx 0{,}027\ \text{mm}}$$

**Conclusion** : $\approx 0{,}03$ mm d'erreur sur l'axe de rotation pour $\pm10^{-3}°$ sur β — très inférieur à l'exigence Id 1.1.2.1 (valeur sur le diagramme d'exigences, image non OCRisée, de l'ordre du mm) : **exigence respectée**.

> [!METHODE]
> Sensibilité d'une condition géométrique : écrire la relation générale, isoler le paramètre recherché, puis linéariser ($\mathrm{d}f = 0$) autour du point de fonctionnement.

#### Compléments de cours — Partie 2.1 (cinématique du pivotement)

**Roulement sans glissement.** Pour une roue (R) de centre $A$ et de rayon $r$ roulant sur le sol (0) au point $I_D$ : $\vec{V}(I_D, R/0) = \vec{0}$, ce qui donne $\vec{V}(A, R/0) = r\,\dot{\theta}\,\vec{t}$ où $\vec{t}$ est la tangente au contact (ici $\vec{x_P}$) — c'est le résultat de Q1 appliqué au cadre. Si de plus le support de la roue tourne autour d'un axe fixe $(I, \vec{z_0})$, la vitesse de $A$ est aussi $\vec{\omega}\wedge\overrightarrow{IA}$ : l'égalité des deux expressions impose que la roue soit **perpendiculaire au rayon** $\overrightarrow{IA}$, c'est-à-dire tangente au cercle décrit par $A$ autour de $I$. C'est exactement la condition $\overrightarrow{IA}\cdot\vec{x_P} = 0$ de Q2, qui détermine l'angle d'orientation β nécessaire au pivotement autour de $I$.

**Interprétation géométrique.** Avec $\overrightarrow{IA} = a\vec{x_C} + \frac{e}{2}\vec{y_C}$, la roue motrice est à la distance $a$ de l'axe de rotation dans la direction longitudinale et décalée de $e/2$ latéralement ; l'angle β trouvé ($\approx -74{,}5°$) est le complément de l'angle $\arctan(e/2a) \approx 15{,}5°$ que fait $\overrightarrow{IA}$ avec l'axe du véhicule : la roue est bien quasi perpendiculaire au rayon, tangente à sa trajectoire circulaire.

**Sensibilité (Q3).** De $\Delta y = \frac{e}{2} + a\cot\beta$, la différentielle $\mathrm{d}(\Delta y) = -\frac{a}{\sin^2\beta}\,\mathrm{d}\beta$ montre que l'erreur sur la position de l'axe de rotation varie en $1/\sin^2\beta$ : plus la roue est perpendiculaire au rayon ($\beta$ proche de $\pm90°$), plus la sensibilité est faible — ici $|\Delta y| \approx 0{,}027$ mm pour $10^{-3}°$.

## Partie 2.2 — Asservissement en vitesse du mouvement de translation de l'AGV

Cette partie enchaîne la modélisation du moteur (Q4–Q6), le bouclage (Q7–Q8), l'étude du système non corrigé (Q9–Q12) puis corrigé par PI (Q13–Q16), et la synthèse simulation/réel (Q17). **Rappel de cours** : transformée de Laplace à conditions initiales nulles ($\mathcal{L}\{f'\} = pF(p)$) ; moteur à courant continu : $u = Ri + L\frac{di}{dt} + e$, $e = K_e\omega$, $C_m = K_ci$, $J\frac{d\omega}{dt} = C_m - C_r$ ; FTBF $= \frac{H_{BO}}{1+H_{BO}}$ ; forme canonique du second ordre $H(p) = \frac{K}{1+\frac{2\xi}{\omega_0}p+\frac{p^2}{\omega_0^2}}$ ; erreur statique d'une boucle de type 0 pour un échelon : $\varepsilon_{ss} = \frac{E_0}{1+K_{BO}(0)}$ (nulle si la BO comporte un intégrateur) ; diagramme de Bode et marge de phase ; correcteur PI $C(p) = K_p(1 + \frac{1}{T_ip})$.

### Q4
> [!INDICATION]
> Transformer les équations (1)–(4) terme à terme (conditions initiales nulles : la dérivée devient une multiplication par $p$).

> [!INDICATION]
> Le schéma-bloc du DR1 se lit sur les équations : un sommateur $U - E$, un bloc électrique, un bloc $K_c$, un sommateur $C_m - C_r$, un bloc mécanique, et le retour de la f.c.e.m. $E = K_e\Omega_m$. Quelles transmittances manquent ?

#### Solution
$$U(p) = (R + Lp)I(p) + E(p)$$

$$C_m(p) = K_c I(p)$$

$$E(p) = K_e\,\Omega_m(p)$$

$$C_m(p) - C_r(p) = J_{eq}\,p\,\Omega_m(p)$$

Schéma-bloc complété (transmittances $1/(R+Lp)$, $K_c$, $1/(J_{eq}p)$, $K_e$) :

```text
U(p) -->(+)--->[1/(R+Lp)]--> I(p) --[Kc]--> Cm(p) -->(+)--->[1/(Jeq p)]--> Om(p)
          ^ -                                        ^ -
          |                                          |
          +---------[Ke]---------- E(p) <-----------+
```

### Q5
> [!INDICATION]
> En poursuite ($C_r = 0$) : éliminer $I$ et $E$ entre les équations de Laplace pour ne garder que $\Omega_m$ et $U$. En régulation ($U = 0$) : même démarche avec $C_r$.

> [!INDICATION]
> Mettre sous forme canonique en divisant numérateur et dénominateur par $K_cK_e$ (faire apparaître $1 + \frac{2\xi}{\omega_0}p + \frac{p^2}{\omega_0^2}$).

#### Solution
$$H_1(p) = \frac{\Omega_m(p)}{U(p)}\bigg|_{C_r=0} = \frac{K_c}{J_{eq}p(R+Lp)+K_cK_e} = \frac{1/K_e}{1+\frac{RJ_{eq}}{K_cK_e}p+\frac{LJ_{eq}}{K_cK_e}p^2}$$

$$H_2(p) = \frac{\Omega_m(p)}{C_r(p)}\bigg|_{U=0} = -\frac{R+Lp}{J_{eq}p(R+Lp)+K_cK_e}$$

$$\boxed{\Omega_m(p) = H_1(p)U(p) + H_2(p)C_r(p)}$$

(superposition, le moteur étant linéaire).

### Q6
> [!INDICATION]
> Identifier $K$, $\tau_1+\tau_2$ et $\tau_1\tau_2$ sur la forme canonique de Q5, puis résoudre l'équation du second degré en $\tau$.

> [!INDICATION]
> Ordre de grandeur : $\tau_1$ (grande constante de temps, liée à $R$) et $\tau_2$ (petite, liée à $L$).

#### Solution
$K = 1/K_e = 8{,}85$ ; $\tau_1+\tau_2 = RJ_{eq}/(K_cK_e) = 0{,}0291$ s ; $\tau_1\tau_2 = LJ_{eq}/(K_cK_e) = 6{,}23\times10^{-5}$ s² :

$$\boxed{\frac{\Omega_m(p)}{U(p)} = \frac{K}{(1+\tau_1p)(1+\tau_2p)}}$$

$$\begin{aligned}
\tau_1 &\approx 0{,}027\ \text{s} \\
\tau_2 &\approx 0{,}0023\ \text{s}
\end{aligned}$$

(cohérent avec les valeurs imposées ensuite pour $H_m$).

### Q7
> [!INDICATION]
> $K_R$ relie la vitesse de translation $v$ à la vitesse moteur $\omega_m$ : passer par la vitesse de rotation de la roue ($v = r\omega_{roue}$, $\omega_{roue} = k_1k_2\omega_m$).

> [!INDICATION]
> $K_{conv}$ se règle par la condition « $v = v_c \Rightarrow \varepsilon = 0$ », c'est-à-dire $U_c = U_m$ avec $U_m = K_{Vit}\omega_m$ et $v = K_R\omega_m$. Quelles unités pour $K_{conv}$ ?

#### Solution
$$\boxed{K_R = r\,k_1k_2 = \frac{0{,}115}{4\times28{,}9} \approx 9{,}95\times10^{-4}\ \text{m}}$$

$$\boxed{K_{conv} = \frac{K_{Vit}}{K_R} \approx 1{,}41\ \text{V}\cdot\text{s}\cdot\text{m}^{-1}}$$

### Q8
> [!INDICATION]
> Suivre le signal sur la figure 8 : consigne $V_c$ → convertisseur → comparateur ($-$ retour de $U_m$) → correcteur → amplificateur $K_A$ → moteur → réducteur+roue → sortie $V$ ; le retour de mesure se fait sur la vitesse moteur $\Omega_m$ via $K_{Vit}$.

#### Solution
```text
Vc(p) --[Kconv]--> Uc(p) -->(+)---> eps(p) --[C(p)]-->[KA]--> U(p) --[Hm(p)]--> Om(p) --[KR]--> V(p)
                          ^  -                                                  |
                          |                                                   |
                          +----------------[KVit]---------- Um(p) <-----------+
```

avec $H_m(p) = \frac{K_m}{(1+\tau_1p)(1+\tau_2p)}$.

### Q9
> [!INDICATION]
> FTBF de la boucle : $H = \frac{\text{chaîne directe}}{1 + \text{retour}}$ ; avec $C(p)=1$, le dénominateur est $(1+\tau_1p)(1+\tau_2p) + K_AK_mK_{Vit}$.

> [!INDICATION]
> Pour la forme canonique, diviser par $1+K_AK_mK_{Vit}$ ; utiliser $K_{conv}K_R = K_{Vit}$ pour simplifier le gain statique. Calculer $K$, $\omega_0$, $\xi$.

#### Solution
$$H(p) = \frac{V(p)}{V_c(p)} = \frac{K}{1+\frac{2\xi}{\omega_0}p+\frac{p^2}{\omega_0^2}}$$

$$K = \frac{K_AK_mK_{Vit}}{1+K_AK_mK_{Vit}} \approx 0{,}0891$$

$$\omega_0 = \sqrt{\frac{1+K_AK_mK_{Vit}}{\tau_1\tau_2}} \approx 133\ \text{rad/s}$$

$$\frac{2\xi}{\omega_0} = \frac{\tau_1+\tau_2}{1+K_AK_mK_{Vit}}$$

$$\xi \approx 1{,}77$$

> [!PIEGE]
> $\xi > 1$ : le système non corrigé est apériodique (deux pôles réels) ; ne pas chercher de dépassement.

### Q10
> [!INDICATION]
> Sur une réponse indicielle, comparer la pente maximale à la pente moyenne entre 0 et $T_{r5\%}$ (où la sortie atteint 95 % de la valeur finale).

#### Solution
Entre $t=0$ et $T_{r5\%}$, $v$ passe de 0 à $0{,}95V_{max}$ : la pente moyenne vaut $\approx V_{max}/T_{r5\%}$, et pour une réponse apériodique la pente maximale est du même ordre :

$$\boxed{a_{max} \approx \frac{V_{max}}{T_{r5\%}}}$$

### Q11
> [!INDICATION]
> L'abaque du DR3 donne $\omega_0T_{r5\%}$ en fonction de $\xi$ : se placer sur la courbe $\xi \approx 1{,}77$ et lire l'ordonnée.

> [!INDICATION]
> Comparer le $T_{r5\%}$ obtenu à l'exigence Id 1.1.3.1.1 (diagramme d'exigences). Si elle n'est pas satisfaite, quel paramètre du correcteur augmente la rapidité ?

#### Solution
Pour $\xi \approx 1{,}77$, on lit $\omega_0T_{r5\%} \approx 9{,}7$ (lecture DR3, image) :

$$\boxed{T_{r5\%} \approx \frac{9{,}7}{133} \approx 0{,}073\ \text{s}}$$

Si l'exigence Id 1.1.3.1.1 (image du diagramme d'exigences) est plus sévère, il faut augmenter le gain de boucle $K_p$ (Q15–Q16) : la bande passante augmente et $T_{r5\%}$ diminue.

### Q12
> [!INDICATION]
> Erreur statique pour un échelon : $\varepsilon_{ss} = \lim_{p\to0} p\,\varepsilon(p)$, ou directement $v(\infty) = H(0)V_0$. Quel est le type de la boucle non corrigée ?

> [!INDICATION]
> Pour annuler l'erreur statique d'une boucle de type 0, quel terme ajouter dans le correcteur ?

#### Solution
$v(\infty) = K V_0$, donc :

$$\boxed{\varepsilon_{ss} = V_0(1-K) \approx 0{,}911\,V_0}$$

(0,27 m/s pour $V_0 = 0{,}3$ m/s). La boucle est de type 0 (pas d'intégrateur) : **l'exigence Id 1.1.3.2.1 n'est pas satisfaite**. Remède : une action intégrale dans le correcteur (PI, Q13), qui rend la boucle de type 1 ($\varepsilon_{ss} = 0$ pour un échelon).

### Q13
> [!INDICATION]
> FTBO = produit des blocs de la boucle ouverte au retour de $U_m$ : $C(p)K_AH_m(p)K_{Vit}$. Avec $C(p) = K_p\frac{T_ip+1}{T_ip}$, regrouper sous la forme demandée.

> [!INDICATION]
> Identifier $K_{BO}$ : c'est le produit des gains statiques divisé par $T_i$.

#### Solution
$$H_{BO}(p) = \frac{K_{BO}(T_ip+1)}{p(1+\tau_1p)(1+\tau_2p)}$$

$$\boxed{K_{BO} = \frac{K_pK_AK_mK_{Vit}}{T_i}}$$

### Q14
> [!INDICATION]
> « Compenser le mode le plus lent » : le zéro $-1/T_i$ du PI doit coïncider avec le pôle le plus lent de la chaîne directe. Lequel est le plus lent, $-1/\tau_1$ ou $-1/\tau_2$ ?

#### Solution
$\tau_1 = 0{,}027$ s $> \tau_2 = 0{,}0023$ s, donc :

$$\boxed{T_i = \tau_1 = 0{,}027\ \text{s}}$$

### Q15
> [!INDICATION]
> Précision : le PI apporte un intégrateur → type 1 → erreur statique nulle pour un échelon. Vérifier.

> [!INDICATION]
> Bode avec $K_p = 1$ et $T_i = \tau_1$ : après simplification, $H_{BO} = \frac{37}{p(1+\tau_2p)}$. Tracer les asymptotes (pente, pulsation de cassure). Marge de phase 45° : à quelle pulsation la phase vaut-elle $-135°$ ? En déduire $K_p$ par $|H_{BO}(j\omega_c)| = 1$.

#### Solution
Précision : oui, $\varepsilon_{ss} = 0$ (type 1).

Avec $K_p = 1$ : $H_{BO}(p) = \frac{37}{p(1+\tau_2p)}$ — asymptote $-20$ dB/déc jusqu'à $\omega_2 = 1/\tau_2 \approx 435$ rad/s, puis $-40$ dB/déc ; phase de $-90°$ à $-180°$, valant $-135°$ en $\omega_2$. La marge de phase 45° au plus rapide impose $\omega_c = 1/\tau_2$, et $|H_{BO}(j\omega_c)| = 37K_p/(\omega_c\sqrt2) = 1$ :

$$\boxed{K_p = \frac{\sqrt2}{37\,\tau_2} \approx 16{,}6}$$

> [!METHODE]
> Réglage « plus rapide avec marge de phase imposée » : la marge de phase fixe la pulsation de coupure maximale $\omega_c$ (ici où la phase vaut $-180°+M_\varphi$), puis le gain se règle par $|H_{BO}(j\omega_c)| = 1$.

### Q16
> [!INDICATION]
> Sur le DR5, pour chaque courbe proposée : lire $T_{r5\%}$, en déduire $a_{max} = 0{,}3/T_{r5\%}$ (Q10), et vérifier la stabilité (marge de phase $\geq 45°$ ⇔ $K_p \leq 16{,}6$). Quelles courbes sont rejetées par la contrainte $a_{max} \leq 0{,}8$ m/s² ?

> [!INDICATION]
> La contrainte $a_{max} \leq 0{,}8$ m/s² équivaut à $T_{r5\%} \geq 0{,}375$ s : retenir la plus grande valeur de $K_p$ proposée compatible avec cette contrainte et la stabilité.

#### Solution
Critère de choix : $a_{max} = 0{,}3/T_{r5\%} \leq 0{,}8$ m/s² soit $T_{r5\%} \geq 0{,}375$ s, avec $K_p \leq 16{,}6$ pour la stabilité. La contrainte d'accélération est la plus sévère (elle impose $K_p \lesssim 2{,}2$ via le pôle lent de la boucle fermée $\approx K_AK_mK_{Vit}K_p/\tau_1$). **On retient donc, parmi les trois valeurs proposées sur le DR5 (image), la plus petite valeur de $K_p$, seule compatible avec $a_{max} \leq 0{,}8$ m/s² tout en restant stable.**

> [!PIEGE]
> « Le plus rapide » ne veut pas dire « le plus grand $K_p$ » : ici la contrainte d'accélération maximale pénalise les grandes valeurs de $K_p$.

### Q17
> [!INDICATION]
> Sur le DR6, lire pour les courbes réelle et simulée : valeur finale (erreur statique), $T_{r5\%}$, dépassement. Comparer entre elles et au cahier des charges (exigences 1.1.3.1.1, 1.1.3.2.1, 1.1.3.3.1).

#### Solution
Lecture DR6 (image) : avec le PI, $v(\infty) = 0{,}3$ m/s (erreur statique nulle, conforme à Id 1.1.3.2.1) ; les courbes réelle et simulée ont des $T_{r5\%}$ et dépassements voisins, d'où des écarts de quelques pour cent : le modèle de simulation est validé, et les performances respectent le cahier des charges (rapidité, précision, stabilité avec marge de phase $\geq 45°$). Les valeurs chiffrées exactes se lisent sur le DR6.

#### Compléments de cours — Partie 2.2 (asservissement en vitesse)

**Moteur à courant continu équivalent.** Les équations (1)–(4) donnent, en poursuite, une fonction de transfert du second ordre $H_1(p) = \frac{1/K_e}{1+\frac{RJ_{eq}}{K_cK_e}p+\frac{LJ_{eq}}{K_cK_e}p^2}$ : la constante de temps électromagnétique $\tau_e = L/R$ est ici très petite devant la constante de temps électromécanique $\tau_m = RJ_{eq}/(K_cK_e)$, d'où la factorisation $K/[(1+\tau_1p)(1+\tau_2p)]$ avec $\tau_1 \approx \tau_m$ et $\tau_2 \approx \tau_e$ (Q6).

**Chaîne d'asservissement et gains.** La consigne de vitesse plateforme $v_c$ (m/s) est convertie en tension $u_c = K_{conv}v_c$ ; la mesure de la vitesse moteur $\omega_m$ est convertie en tension $u_m = K_{Vit}\omega_m$ ; la condition « $v = v_c \Rightarrow \varepsilon = 0$ » fixe la calibration $K_{conv}K_R = K_{Vit}$ (Q7), ce qui fait apparaître un gain statique de FTBF $K = \frac{K_AK_mK_{Vit}}{1+K_AK_mK_{Vit}} < 1$ (Q9) : la boucle non corrigée est de type 0.

**Erreur statique et type de la boucle.** Pour un échelon, $\varepsilon_{ss} = V_0(1-K)$ si la boucle est de type 0 ; elle est nulle si la FTBO comporte un intégrateur (type 1). D'où le correcteur PI $C(p) = K_p(1+\frac{1}{T_ip})$ (Q13), avec $T_i = \tau_1$ pour compenser le pôle le plus lent (Q14).

**Marge de phase et réglage.** Avec $T_i = \tau_1$, $H_{BO}(p) = \frac{37K_p}{p(1+\tau_2p)}$ (Q15) : la phase vaut $-90° - \arctan(\tau_2\omega)$, donc la marge de phase $M_\varphi = 90° - \arctan(\tau_2\omega_c)$ ; imposer $M_\varphi = 45°$ fixe $\omega_c = 1/\tau_2$ (bande passante maximale), puis $K_p$ par $|H_{BO}(j\omega_c)| = 1$ → $K_p = \frac{\sqrt2}{37\tau_2} \approx 16{,}6$. Le réglage « le plus rapide » est toujours celui qui amène la pulsation de coupure à 0 dB au maximum permis par la marge de phase.

**Rapidité et accélération.** $T_{r5\%}$ se lit dans la bande à ±5 % de la valeur finale (abaque DR3 en $\omega_0T_{r5\%} = f(\xi)$) ; l'accélération maximale d'une réponse indicielle s'approche par $a_{max} \approx V_{max}/T_{r5\%}$ (Q10), contrainte à $0{,}8$ m/s² dans le cahier des charges (Q16).

## Partie 2.3 — Localisation de l'AGV : estimation de la position

Cette partie met en place la localisation par odométrie puis la fusion avec le capteur laser : fonctions Python (ou Scilab) à écrire à partir des relations admises. **Rappel de cours** : sous Python avec `from numpy import *`, les tableaux commencent à l'indice 0, `array([...])` crée un vecteur, `zeros((n,m))` une matrice nulle, `dot(A,B)` le produit matriciel, `transpose(M)` la transposée, `cos`/`sin`/`sqrt` travaillent en radians ; sous Scilab, indices à partir de 1, produit `A*B`, transposée `M'`, `atan(y,x)` pour l'angle de deux coordonnées.

### Q18
> [!INDICATION]
> Écrire les trois composantes du déplacement $(\Delta x, \Delta y, \Delta\theta)$ à partir des relations admises, en fonction de $\theta(t)$ (troisième composante de `p0`), puis former `p1 = p0 + deplacement`.

> [!INDICATION]
> `r` et `e` sont des variables globales ; renvoyer un tableau de dimension 3 avec `array`.

#### Solution
```python
def position_odometrie(delta_d, delta_g, p0):
    x, y, theta = p0[0], p0[1], p0[2]
    dx = r*(delta_d + delta_g)/2*cos(theta) + r*(delta_d - delta_g)/(2*e)
    dy = r*(delta_d + delta_g)/2*sin(theta) + r*(delta_d - delta_g)/(2*e)
    dtheta = r*(delta_d - delta_g)/e
    p1 = array([x + dx, y + dy, theta + dtheta])
    return p1
```

### Q19
> [!INDICATION]
> La relation admise est matricielle : $\Sigma_2 = J_P\Sigma_pJ_P^T$. Quelles fonctions de l'annexe réalisent le produit matriciel et la transposée ?

#### Solution
```python
def calcul_sigma_2(mat_sigmap, mat_jacob):
    mat_sigma2 = dot(mat_jacob, dot(mat_sigmap, transpose(mat_jacob)))
    return mat_sigma2
```

### Q20
> [!INDICATION]
> Changement de repère : écrire $(x_i, y_i)$ en fonction de $(x, y, \theta)$ et des coordonnées locales $(r_i, \phi_i)$, puis inverser (passage polaire ↔ cartésien).

> [!INDICATION]
> L'angle absolu de la cible vaut $\theta + \phi_i$ ; utiliser `arctan2(dy, dx)` pour l'angle orienté (sous Scilab : `atan(dy, dx)`).

#### Solution
$x_i = x + r_i\cos(\theta+\phi_i)$, $y_i = y + r_i\sin(\theta+\phi_i)$, d'où :

$$r_i = \sqrt{(x_i-x)^2+(y_i-y)^2}$$

$$\phi_i = \arctan2(y_i-y,\,x_i-x) - \theta$$

```python
def global_local(xi, yi, p1):
    dx = xi - p1[0]
    dy = yi - p1[1]
    ri = sqrt(dx**2 + dy**2)
    phii = arctan2(dy, dx) - p1[2]
    return array([ri, phii])
```

### Q21
> [!INDICATION]
> `cible_map` est un tableau 12×2 ; boucler sur les 12 cibles en appelant `global_local`, et stocker chaque résultat dans une ligne de `zpred` (tableau 12×2 initialisé par `zeros`).

#### Solution
```python
def prediction(p1, cible_map):
    n = len(cible_map)
    zpred = zeros((n, 2))
    for i in range(n):
        zpred[i, :] = global_local(cible_map[i, 0], cible_map[i, 1], p1)
    return zpred
```

### Q22
> [!INDICATION]
> Exprimer la distance au carré entre les deux cibles dans le repère local, en coordonnées cartésiennes (convertir les polaires), puis développer.

> [!INDICATION]
> Le terme croisé fait apparaître $\cos\phi_i\cos\phi_j + \sin\phi_i\sin\phi_j = \cos(\phi_i-\phi_j)$ : c'est la loi des cosinus dans le triangle plateforme–$C_i$–$C_j$.

#### Solution
$d_{ij}^2 = (r_i\cos\phi_i - r_j\cos\phi_j)^2 + (r_i\sin\phi_i - r_j\sin\phi_j)^2$, qui se développe en :

$$\boxed{d_{ij}^2 = r_i^2 + r_j^2 - 2r_ir_j\cos(\phi_j - \phi_i)}$$

### Q23
> [!INDICATION]
> Balayer `zpred`, calculer $d_{ij}^2$ avec la formule de Q22, et mémoriser l'indice du minimum (initialiser avec la première cible, puis comparer avec `<`).

> [!INDICATION]
> À la fin, `r_pp` et `phi_pp` sont les coordonnées de la cible $C_{i0}$ plus proche voisin de $C_j$.

#### Solution
```python
def comparaison(zj, zpred):
    n = len(zpred)
    d2_min = zpred[0,0]**2 + zj[0]**2 - 2*zpred[0,0]*zj[0]*cos(zj[1] - zpred[0,1])
    i0 = 0
    for i in range(1, n):
        d2 = zpred[i,0]**2 + zj[0]**2 - 2*zpred[i,0]*zj[0]*cos(zj[1] - zpred[i,1])
        if d2 < d2_min:
            d2_min = d2
            i0 = i
    r_pp = zpred[i0, 0]
    phi_pp = zpred[i0, 1]
    ...
```

### Q24
> [!INDICATION]
> Le seuil `dmax` est une variable globale ; ne retenir la correspondance que si $\sqrt{d^2_{min}} < d_{max}$, puis former l'innovation $v_{ij} = z_j - \hat z_{i0}$ (sinon vecteur nul).

#### Solution
```python
def comparaison(zj, zpred):
    n = len(zpred)
    d2_min = zpred[0,0]**2 + zj[0]**2 - 2*zpred[0,0]*zj[0]*cos(zj[1] - zpred[0,1])
    i0 = 0
    for i in range(1, n):
        d2 = zpred[i,0]**2 + zj[0]**2 - 2*zpred[i,0]*zj[0]*cos(zj[1] - zpred[i,1])
        if d2 < d2_min:
            d2_min = d2
            i0 = i
    r_pp = zpred[i0, 0]
    phi_pp = zpred[i0, 1]
    if sqrt(d2_min) < dmax:
        vij = array([zj[0] - r_pp, zj[1] - phi_pp])
    else:
        vij = array([0.0, 0.0])
    return vij
```

> [!PIEGE]
> Ne pas comparer des distances mais des distances au carré dans la boucle (évite un `sqrt` à chaque itération) ; le seuil, lui, se compare à la distance (prendre `sqrt(d2_min)`).

#### Compléments de cours — Partie 2.3 (localisation par odométrie et fusion laser)

**Odométrie différentielle.** Les déplacements angulaires des roues droite et gauche ($\Delta\theta_D$, $\Delta\theta_G$) donnent le déplacement de la plateforme : avance moyenne $r(\Delta\theta_D+\Delta\theta_G)/2$ selon la direction de cap $\theta$, rotation $\Delta\theta = r(\Delta\theta_D-\Delta\theta_G)/e$ (les relations admises complètent par le terme de couplage en $r(\Delta\theta_D-\Delta\theta_G)/(2e)$). La fonction `position_odometrie` (Q18) accumule ces déplacements : $\hat p' = \hat p + \Delta p$.

**Incertitude et jacobienne.** La matrice de variance-covariance de l'estimation se propage par $\Sigma_{\hat p'} = \Sigma_1 + J_P\Sigma_pJ_P^T$ (Q19) : la jacobienne $J_P$ (donnée dans l'énoncé) linéarise le modèle de déplacement par rapport à la position courante. Numériquement, un seul produit matriciel : `dot(JP, dot(Σp, transpose(JP)))`.

**Fusion de données (filtre de Kalman, étapes 1–4).** Prédiction de l'observation laser : pour chaque cible $C_i$ de la carte, coordonnées locales $(r_i, \phi_i)$ depuis la position estimée (Q20–Q21) ; comparaison : plus proche voisin au sens de la distance euclidienne $d_{ij}$ (loi des cosinus, Q22) avec un seuil $d_{max}$ (Q23–Q24) ; le vecteur innovation $v_{ij} = z_j - \hat z_{i0}$ alimente ensuite l'étape de correction (filtre de Kalman, non demandée ici).

**Python/Scilab (annexe p. 16).** Python : indices à partir de 0, `array`, `zeros((n,m))`, `dot`, `transpose`, `cos`/`sin`/`sqrt` en radians, `arctan2(dy,dx)`. Scilab : indices à partir de 1, `A*B`, `M'`, `atan(y,x)`. Les fonctions demandées renvoient des tableaux de dimensions fixées (3, 3×3, 2, 12×2, 2).

## Partie 3 — Exigence de sécurité lors d'une procédure de freinage d'urgence

Cette partie est un problème de mécanique du solide en translation (modèle plan) : TRD selon la direction du mouvement, TMD sur la roue puis sur l'ensemble, conditions de non-basculement (réaction normale nulle) et de non-glissement (loi de Coulomb à la limite). **Rappel de cours** : TRD : $m\vec{\Gamma}(G) = \sum\vec{F}_{ext}$ ; TMD en un point $A$ fixe dans le référentiel galiléen (ou en $G$) : $\vec{\delta}(A)\cdot\vec{u} = \sum\mathcal{M}_A(\vec{F}_{ext})\cdot\vec{u}$ ; moment d'une force $\vec{F}$ en $A$ : $\overrightarrow{AB}\wedge\vec{F}$ ; moment dynamique d'un solide en translation : $\vec{\delta}(A) = m\,\overrightarrow{AG}\wedge\vec{\Gamma}(G)$ ; roulement sans glissement : $u = r\dot{\theta}_R$ ; loi de Coulomb à la limite du glissement : $|T| = \mu N$.

### Q25
> [!INDICATION]
> Projeter le TRD sur $\vec{x_R}$ : seules comptent $X_{01}$ et la composante d'inertie $-m_\Sigma\gamma$.

#### Solution
$$\boxed{X_{01} = m_\Sigma\,\gamma}$$

### Q26
> [!INDICATION]
> TMD sur la roue (1) en $A$ selon $\vec{y_R}$ : le moment de $\vec{F}_{0\to1}$ en $A$ vaut $rX_{01}$ (bras de levier vertical $-r\vec{z_R}$) ; utiliser $\ddot{\theta}_R = -\gamma/r$ (roulement sans glissement).

#### Solution
$$J\ddot{\theta}_R = rX_{01} - C_f$$

$$\boxed{C_f = \gamma\left(r\,m_\Sigma + \frac{J}{r}\right)}$$

### Q27
> [!INDICATION]
> Comparer $J/r$ à $rm_\Sigma$ : l'énoncé dit $J \ll m_\Sigma r^2$. Quelle simplification ?

#### Solution
$$\boxed{C_f \approx \gamma\,r\,m_\Sigma}$$

### Q28
> [!INDICATION]
> $\Sigma$ est en translation : $\vec{\delta}(I_2) = m_\Sigma\,\overrightarrow{I_2G}\wedge\vec{\Gamma}$. Exprimer $\overrightarrow{I_2G}$ avec $x_G$, $z_G$, $\ell$ et projeter sur $\vec{y_R}$.

#### Solution
$\overrightarrow{I_2G} = (x_G-\ell)\vec{x_R} + z_G\vec{z_R}$, $\vec{\Gamma} = -\gamma\vec{x_R}$ :

$$\boxed{\vec{\delta}(I_2,\Sigma/R)\cdot\vec{y_R} = -m_\Sigma\,z_G\,\gamma}$$

### Q29
> [!INDICATION]
> TMD en $I_2$ selon $\vec{y_R}$ : sommer les moments en $I_2$ (sol sur la roue motrice en $I_1$ : bras de levier $\ell$ ; poids en $G$ ; couple de freinage $-C_f$) et égaler au moment dynamique de Q28.

> [!INDICATION]
> Isoler $Z_{01}$, puis annuler $Z_{01}$ (décollement de la roue motrice) pour trouver $\gamma_{NB,1}$ ; application numérique en SI.

#### Solution
$$\ell\,Z_{01} + (x_G-\ell)m_\Sigma g - C_f = -m_\Sigma z_G\gamma$$

$$\boxed{Z_{01} = \frac{m_\Sigma}{\ell}\Big[\gamma(r-z_G) - (x_G-\ell)g\Big]}$$

$Z_{01} = 0$ donne :

$$\boxed{\gamma_{NB,1} = \frac{(\ell-x_G)g}{z_G-r} \approx 6{,}46\ \text{m}\cdot\text{s}^{-2}}$$

> [!METHODE]
> Non-basculement = annulation de la réaction normale au point de contact qui se décolle ; le TMD au point de contact restant élimine l'autre réaction normale.

### Q30
> [!INDICATION]
> À la limite du glissement : $|X_{01}| = \mu Z_{01}$. Substituer $X_{01}$ (Q25) et $Z_{01}$ (Q29, avant annulation), puis isoler $\gamma$.

> [!INDICATION]
> Application numérique avec $\mu = 0{,}5$.

#### Solution
$$\boxed{\gamma_{NG,1} = \frac{\mu(\ell-x_G)g}{\ell + \mu(z_G-r)} = \frac{0{,}5\times0{,}55\times9{,}81}{1+0{,}5\times0{,}835} \approx 1{,}90\ \text{m}\cdot\text{s}^{-2}}$$

### Q31
> [!INDICATION]
> Synthèse : il faut respecter simultanément les quatre limites (non-basculement et non-glissement dans chaque sens). Quelle opération retenir ?

#### Solution
$$\boxed{\gamma_{lim} = \min(\gamma_{NB,1}; \gamma_{NG,1}; \gamma_{NB,2}; \gamma_{NG,2}) = \min(6{,}46; 1{,}90; 4{,}5; 5{,}5) \approx 1{,}9\ \text{m}\cdot\text{s}^{-2}}$$

La décélération limite retenue est $\approx 1{,}9$ m/s², imposée par le **glissement de la roue motrice en sens 1** ; le basculement n'est pas le critère dimensionnant.

#### Compléments de cours — Partie 3 (freinage d'urgence)

**Modèle plan et torseurs.** Le système $\Sigma$ (roue motrice (1), roue folle (2), cadre et arceau (3)) est étudié dans le plan vertical $(I_1, \vec{x_R}, \vec{z_R})$ ; il est en translation de vitesse $u(t)\vec{x_R}$ avec $u = r\dot{\theta}_R$ (roulement sans glissement en $I_1$). En freinage, $\vec{\Gamma} = -\gamma\vec{x_R} = r\ddot{\theta}_R\vec{x_R}$ avec $\ddot{\theta}_R < 0$. Actions extérieures données : sol sur (1) en $I_1$ ($-X_{01}\vec{x_R} + Z_{01}\vec{z_R}$), sol sur (2) en $I_2$ ($Z_{02}\vec{z_R}$), poids $-m_\Sigma g\vec{z_R}$ en $G$, couple de freinage $-C_f\vec{y_R}$ en $A$.

**TRD puis TMD.** La projection du TRD sur $\vec{x_R}$ donne directement la composante tangentielle $X_{01} = m_\Sigma\gamma$ (Q25) ; le TMD sur la roue seule en $A$ relie le couple de freinage à la décélération via l'inertie de roue $J$ : $C_f = \gamma(rm_\Sigma + J/r) \approx \gamma rm_\Sigma$ (Q26–Q27). Le TMD sur $\Sigma$ en $I_2$ (point de contact de la roue folle, où la réaction normale a un moment nul) élimine $Z_{02}$ et fait apparaître $Z_{01}$ (Q28–Q29) : la décélération de basculement s'obtient en annulant $Z_{01}$ (décollement de la roue motrice, rotation autour de $I_2$).

**Non-glissement.** La loi de Coulomb au contact roue motrice/sol, à la limite du glissement, s'écrit $|X_{01}| = \mu Z_{01}$ ; en y réinjectant $X_{01}$ et $Z_{01}$, on obtient la décélération limite de glissement $\gamma_{NG,1} = \frac{\mu(\ell-x_G)g}{\ell+\mu(z_G-r)}$ (Q30), inférieure ici au seuil de basculement : c'est elle qui dimensionne le freinage d'urgence, d'où $\gamma_{lim} \approx 1{,}9$ m/s² (Q31).

## Bilan

**Méthodes à retenir** :

- **Cinématique du pivotement (2.1)** : roulement sans glissement $\vec{V}(I_D,\text{roue}/R_0)=\vec{0}$ + composition des vitesses → vitesse du cadre au centre de roue ; condition isocentre → produit scalaire nul → $\tan\beta = -2a/e$ ; sensibilité par linéarisation ($\Delta y \approx -(a/\sin^2\beta_0)\Delta\beta$).
- **Asservissement (2.2)** : moteur CC → $H_m(p)=\frac{K}{(1+\tau_1p)(1+\tau_2p)}$ ; gains de chaîne ($K_R = rk_1k_2$, $K_{conv} = K_{Vit}/K_R$) ; FTBF du second ordre ($K \approx 0{,}089$, $\omega_0 \approx 133$ rad/s, $\xi \approx 1{,}77$) ; type 0 → erreur statique $\approx 91\ \%$ → correcteur PI ($T_i = \tau_1$, $K_{BO} = K_pK_AK_mK_{Vit}/T_i$) ; marge de phase 45° → $\omega_c = 1/\tau_2$, $K_p \approx 16{,}6$ ; $a_{max} \approx V_{max}/T_{r5\%}$.
- **Localisation (2.3)** : odométrie différentielle (Q18) ; propagation d'incertitude $\Sigma_2 = J_P\Sigma_pJ_P^T$ (Q19) ; changement de repère global→local (Q20–Q21) ; distance plus proche voisin par la loi des cosinus (Q22) ; seuil $d_{max}$ et innovation (Q23–Q24). Penser aux indices (0 en Python, 1 en Scilab) et aux fonctions de l'annexe (`dot`, `transpose`, `zeros`, `arctan2`).
- **Freinage d'urgence (partie 3)** : TRD → $X_{01} = m_\Sigma\gamma$ ; TMD roue → $C_f \approx \gamma r m_\Sigma$ ; TMD en $I_2$ → $Z_{01} = \frac{m_\Sigma}{\ell}[\gamma(r-z_G)-(x_G-\ell)g]$ ; non-basculement $\gamma_{NB,1} = \frac{(\ell-x_G)g}{z_G-r} \approx 6{,}46$ m/s² ; non-glissement $\gamma_{NG,1} = \frac{\mu(\ell-x_G)g}{\ell+\mu(z_G-r)} \approx 1{,}90$ m/s² ; synthèse $\gamma_{lim} = \min(\ldots) \approx 1{,}9$ m/s².

**Pré-requis à revoir** : composition des vitesses et roulement sans glissement, transformée de Laplace et schémas-blocs, formes canoniques et diagramme de Bode (marge de phase), calcul matriciel sous Python/Scilab, TRD/TMD en mécanique du solide plane et loi de Coulomb.

**Questions classiques transposables** : Q1 (roulement sans glissement), Q2–Q3 (géométrie de pivotement et sensibilité), Q6 (factorisation d'un second ordre), Q9–Q12 (étude de boucle : gain, $\xi$, $\omega_0$, erreur statique), Q15 (réglage d'un PI par la marge de phase), Q18–Q24 (odométrie et fusion capteurs en Python), Q25–Q31 (freinage : non-basculement, non-glissement).

**Limites** : les questions appuyées sur des images non OCRisées (figures 3 et 4 SysML, DR3, DR4, DR5, DR6, figure 7 partiellement) ont été traitées par la méthode et les valeurs déduites du texte ; les lectures graphiques et le choix final de $K_p$ (Q16) sont à confirmer sur les documents papier — la revue détaille ces limites.

**Grandeurs numériques de référence** : $\beta \approx -74{,}5°$, $|\Delta y| \approx 0{,}027$ mm ; $K = 8{,}85$, $\tau_1 \approx 0{,}027$ s, $\tau_2 \approx 0{,}0023$ s, $K_R \approx 9{,}95\times10^{-4}$ m, $K_{conv} \approx 1{,}41$ V·s/m, $K \approx 0{,}089$, $\omega_0 \approx 133$ rad/s, $\xi \approx 1{,}77$, $T_{r5\%} \approx 0{,}073$ s, $K_p \approx 16{,}6$ ; $\gamma_{NB,1} \approx 6{,}46$ m/s², $\gamma_{NG,1} \approx 1{,}90$ m/s², $\gamma_{lim} \approx 1{,}9$ m/s².
