# CCINP MP — Sciences industrielles 2017 · Corrigé guidé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | mistral-large-4 | high · vitesse non renseignée | non renseignée | — |

## Présentation du sujet

Épreuve de Sciences industrielles du concours CCINP, filière MP, session 2017 (jeudi 4 mai, 14 h–18 h, **4 h**, calculatrices autorisées, 20 pages dont 16 d'énoncé et 4 de documents réponses à rendre). Le sujet porte sur le **Discovery IGS 730** (GE Healthcare) : une base motorisée **AGV** — deux roues motrices orientables et deux doubles roues folles — transporte un arceau d'imagerie ; le point **isocentre $I_C$** doit rester immobile par rapport au patient lors des pivotements du système autour d'un axe vertical.

**Découpage et notions mobilisées** — Les 31 questions portent sur les trois sous-parties de la partie 2 et sur la partie 3.

- **Partie 2.1 (Q1–Q3)** : cinématique du solide (roulement sans glissement au contact roue/sol, composition des vitesses, changement de base) appliquée au pivotement de l'AGV ; objectif : vérifier l'exigence de précision de positionnement de l'axe de rotation (Id 1.1.2.1) ;
- **Partie 2.2 (Q4–Q17)** : asservissement en vitesse d'un moteur de propulsion modélisé par un moteur à courant continu équivalent — transformée de Laplace, schéma-bloc, FTBO/FTBF, forme canonique du second ordre ($K$, $\xi$, $\omega_0$), temps de réponse à 5 %, erreur statique, diagramme de Bode, marge de phase, correcteur PI (exigences Id 1.1.3) ;
- **Partie 2.3 (Q18–Q24)** : informatique embarquée (Python ou Scilab au choix, annexe p. 16) — odométrie différentielle, propagation de l'incertitude par la jacobienne ($\Sigma_2 = J_P\Sigma_pJ_P^T$), changement de repère global→local, prédiction des mesures laser, plus proche voisin et seuil, vecteur innovation ;
- **Partie 3 (Q25–Q31)** : mécanique du solide en translation (modèle plan) — TRD, TMD en un point, moment dynamique, adhérence de Coulomb à la limite du glissement, synthèse des décélérations limites (exigence Id 1.2.1.1).

**Difficulté et gestion du temps** : 4 h pour 31 questions, soit environ 7–8 minutes par question. Les questions de calcul direct rapportent vite : Q2–Q3 (géométrie), Q6–Q7, Q9, Q13–Q15 (formules), Q25–Q31 (mécanique avec valeurs numériques). Les questions de code (Q18–Q24) se rédigent calmement en suivant les relations admises. **Questions abordables à ne pas manquer** : Q1 (roulement sans glissement), Q5–Q7, Q25–Q27, Q29–Q31 (TRD/TMD guidés), Q22 (loi des cosinus). Les lectures graphiques (DR3, DR5, DR6) se préparent au brouillon.

## Partie 2.1 — Modélisation géométrique et cinématique de l'AGV

Cette partie fait le lien entre la condition de roulement sans glissement et l'orientation $\beta$ de la roue motrice : c'est la géométrie du pivotement autour de l'isocentre. **Rappel de cours** : roulement sans glissement au point de contact $I_D$ : $\vec{V}(I_D, \text{solide}/R) = \vec{0}$ ; composition des vitesses $\vec{V}(A, S_2/S_0) = \vec{V}(A, S_2/S_1) + \vec{V}(A, S_1/S_0)$ ; champ des vitesses d'un solide en rotation : $\vec{V}(B, S/R) = \vec{V}(A, S/R) + \vec{\omega}(S/R)\wedge\overrightarrow{AB}$ ; changement de base par l'angle de paramétrage ($\vec{x_P} = \cos\beta\,\vec{x_C} + \sin\beta\,\vec{y_C}$).

### Q1
> [!INDICATION]
> Écrire la condition de roulement sans glissement en $I_D$ et composer les vitesses roue/cadre et cadre/sol.

> [!INDICATION]
> Décomposer la rotation de la roue par rapport au cadre en orientation et rotation propre. Quelle composante disparaît dans le produit vectoriel avec $\overrightarrow{AI_D}$ ?

#### Solution
La base de la roue et celle du pivot ont $\vec{y_P}$ en commun. La figure 7 et la définition de $\theta_D$ imposent donc l'axe $(A,\vec{y_P})$ pour la rotation propre de la roue. La mention de $\vec{x}_{R_D}$ comme axe de rotation page 6 est une coquille.

Le roulement sans glissement impose $\vec{V}(I_D, \text{roue}/R_0) = \vec{0}$. Par composition, $\vec{V}(I_D, \text{roue}/\text{cadre}) + \vec{V}(I_D, \text{cadre}/R_0) = \vec{0}$.

Le point $A$ est commun à la roue et au cadre. La vitesse angulaire relative vaut $\dot{\beta}\vec{z_0} + \dot{\theta}_D\vec{y_P}$. Comme $\overrightarrow{AI_D} = -r\vec{z_0}$, la composante verticale disparaît du produit vectoriel.

$$\vec{V}(I_D, \text{roue}/\text{cadre}) = \dot{\theta}_D\vec{y_P}\wedge(-r\vec{z_0}) = -r\dot{\theta}_D\vec{x_P}$$

Pour la même raison, la rotation du cadre autour de $(I,\vec{z_0})$ donne $\vec{V}(I_D,\text{cadre}/R_0) = \vec{V}(A,\text{cadre}/R_0)$. D'où

$$\boxed{\vec{V}(\text{cadre}/R_0)(A) = r\,\dot{\theta}_D\,\vec{x_P}}$$

soit, dans la base $R_P$ :

$$\begin{pmatrix} r\,\dot{\theta}_D \\ 0 \\ 0 \end{pmatrix}_{R_P}$$

> [!METHODE]
> En roulement sans glissement, composer les vitesses au contact. Toute rotation autour d'un axe parallèle à $\overrightarrow{AI_D}$ contribue de la même façon aux vitesses en $A$ et en $I_D$.

### Q2
> [!INDICATION]
> Quand $\Delta y = 0$, l'isocentre $I_C$ est sur l'axe de rotation. Traduire la relation $\overrightarrow{I_CA}\cdot\vec{V}(\text{cadre}/R_0)(A) = 0$ avec le résultat de Q1.

> [!INDICATION]
> Exprimer $\overrightarrow{IA}$ dans la base du cadre (géométrie de la figure 7 : dimensions $a$ et $e/2$) et projeter sur $\vec{x_P}$ exprimée dans la base du cadre.

#### Solution
En vue de dessus, la figure 7 donne $\overrightarrow{I_CA} = \frac{e}{2}\vec{x_C} + a\vec{y_C}$. Pour $\Delta y = 0$, $I$ et $I_C$ coïncident en projection. D'après Q1, en mouvement, la condition imposée devient $\overrightarrow{I_CA}\cdot\vec{x_P} = 0$.

En projetant sur $\vec{x_P} = \cos\beta\,\vec{x_C} + \sin\beta\,\vec{y_C}$, on obtient

$$\frac{e}{2}\cos\beta + a\sin\beta = 0.$$

Sur la branche $-\pi/2 < \beta < 0$ de la figure 7,

$$\boxed{\beta_0 = -\arctan\!\left(\frac{e}{2a}\right) \approx -15{,}52^\circ}$$

avec $e/2 = 400\ \text{mm}$ et $a = 1\,440\ \text{mm}$.

> [!PIEGE]
> La cote $e/2$ se lit parallèlement à $\vec{x_C}$ et la cote $a$ parallèlement à $\vec{y_C}$. Les intervertir donne l'angle complémentaire en valeur absolue.

### Q3
> [!INDICATION]
> Quand $I$ et $I_C$ sont décalés, quel point reste sur l'axe de rotation ? Décomposer $\overrightarrow{IA}$ en passant par $I_C$.

> [!INDICATION]
> Linéariser la relation obtenue autour de la configuration de référence $(\beta_0,0)$ et convertir l'écart angulaire en radians.

#### Solution
On compte $\Delta y$ positivement de $I_C$ vers $I$ selon $\vec{y_C}$.

Le centre instantané de rotation est $I$. C'est donc $\overrightarrow{IA}$ qui est orthogonal à la vitesse de $A$.

$$\overrightarrow{IA} = \frac{e}{2}\vec{x_C} + (a-\Delta y)\vec{y_C}$$

$$\frac{e}{2}\cos\beta + (a-\Delta y)\sin\beta = 0$$

Il vient $\Delta y = a + \frac{e}{2}\cot\beta$. En linéarisant autour de $\beta_0$ et en exprimant l'écart angulaire en radians,

$$\Delta y \approx -\frac{e}{2\sin^2\beta_0}\,\Delta\beta.$$

Comme $\sin^2\beta_0 = e^2/(4a^2+e^2)$, le coefficient vaut $-5\,584\ \text{mm/rad}$. Pour $\Delta\beta = \pm 10^{-3}\,^\circ$,

$$\boxed{\Delta y \approx \mp 5\,584\times\frac{\pi}{180\,000}\ \text{mm} \approx \mp 0{,}0975\ \text{mm}}$$

L'écart absolu reste inférieur aux $5\ \text{mm}$ admis par la figure 3. **L'exigence 1.1.2.1 est respectée.**

> [!METHODE]
> Sensibilité d'une condition géométrique : écrire la relation générale, isoler le paramètre recherché, puis linéariser ($\mathrm{d}f = 0$) autour du point de fonctionnement.

#### Compléments de cours — Partie 2.1 (cinématique du pivotement)

**Roulement sans glissement.** Pour une roue de centre $A$ et de rayon $r$ roulant sur le sol (0) au point $I_D$, la condition est $\vec{V}(I_D, R/0) = \vec{0}$.

On en déduit $\vec{V}(A, R/0) = r\,\dot{\theta}\,\vec{t}$ où $\vec{t}$ est la direction de roulement (ici $\vec{x_P}$). Le centre de la roue a aussi la vitesse du cadre en ce point.

Si de plus le support de la roue tourne autour d'un axe fixe $(I, \vec{z_0})$, la vitesse de $A$ est aussi $\vec{\omega}\wedge\overrightarrow{IA}$ : l'égalité des deux expressions impose que la direction de roulement soit **perpendiculaire au rayon** $\overrightarrow{IA}$, c'est-à-dire tangente au cercle décrit par $A$ autour de $I$.

C'est exactement la condition $\overrightarrow{IA}\cdot\vec{x_P} = 0$ de Q2, qui détermine l'angle d'orientation $\beta$ nécessaire au pivotement autour de $I$.

**Interprétation géométrique.** À la position de référence, $\overrightarrow{IA}$ fait un angle de $15{,}52^\circ$ en valeur absolue avec l'axe de symétrie dirigé par $\vec{y_C}$. L'axe de la roue $\vec{y_P}$ est parallèle à ce rayon et la direction de roulement $\vec{x_P}$ lui est perpendiculaire.

**Sensibilité (Q3).** Pour $e$ fixé, la valeur absolue de la dérivée est $e/(2\sin^2\beta)$. Elle augmente lorsque $\beta$ se rapproche de zéro, car les axes des roues tendent alors à devenir parallèles.

## Partie 2.2 — Asservissement en vitesse du mouvement de translation de l'AGV

Cette partie enchaîne la modélisation du moteur (Q4–Q6), le bouclage (Q7–Q8), l'étude du système non corrigé (Q9–Q12) puis corrigé par PI (Q13–Q16), et la synthèse simulation/réel (Q17). **Rappel de cours** : transformée de Laplace à conditions initiales nulles ($\mathcal{L}\{f'\} = pF(p)$) ; moteur à courant continu : $u = Ri + L\frac{di}{dt} + e$, $e = K_e\omega$, $C_m = K_ci$, $J\frac{d\omega}{dt} = C_m - C_r$.

Pour une boucle stable à retour unitaire, la FTBF est $H_{BO}/(1+H_{BO})$. Un second ordre sans zéro a pour forme canonique $H(p) = \frac{K}{1+\frac{2\xi}{\omega_0}p+\frac{p^2}{\omega_0^2}}$. Pour un échelon d'amplitude $V_0$, l'erreur statique est $V_0/(1+H_{BO}(0))$ en classe 0 et s'annule en classe 1. On règle ici le correcteur PI $C(p) = K_p(1 + \frac{1}{T_ip})$ à l'aide du diagramme de Bode.

### Q4
> [!INDICATION]
> Transformer les équations (1)–(4) terme à terme (conditions initiales nulles : la dérivée devient une multiplication par $p$).

> [!INDICATION]
> Partir des différences de tensions et de couples. Quel bloc convertit chacun de ces écarts en courant ou en vitesse ? D'où doit partir la branche de retour ?

#### Solution
$$U(p) = (R + Lp)I(p) + E(p)$$

$$C_m(p) = K_c I(p)$$

$$E(p) = K_e\,\Omega_m(p)$$

$$C_m(p) - C_r(p) = J_{eq}\,p\,\Omega_m(p)$$

Dans le DR1, `Om` désigne $\Omega_m(p)$. Le retour de force contre-électromotrice part de la sortie du bloc mécanique. Les sommateurs forment $U-E$ et $C_m-C_r$.

```text
                                                    Cr
                                                    |
                                                    v (-)
U --> (+) --> [1/(R+Lp)] --> I --> [Kc] --> Cm --> (+) --> [1/(Jeq p)] --> Om
       ^ (-)                                                               |
       |                                                                   |
       +--------------------------<-- E <-- [Ke] --------------------------+
```

### Q5
> [!INDICATION]
> En poursuite, annuler le couple perturbateur et éliminer $I$ et $E$ entre les équations de Laplace pour ne garder que $\Omega_m$ et $U$. En régulation, reprendre le calcul à tension nulle avec le couple perturbateur en entrée.

> [!INDICATION]
> Mettre sous forme canonique en divisant numérateur et dénominateur par $K_cK_e$ (faire apparaître $1 + \frac{2\xi}{\omega_0}p + \frac{p^2}{\omega_0^2}$).

#### Solution
En éliminant $I$, $E$ et $C_m$ dans les quatre équations de Q4, on trouve

$$\big[J_{eq}p(R+Lp)+K_cK_e\big]\Omega_m=K_cU-(R+Lp)C_r.$$

À perturbation nulle,

$$\begin{aligned}
H_1(p) &= \left.\frac{\Omega_m(p)}{U(p)}\right|_{C_r=0}\\
&= \frac{K_c}{J_{eq}p(R+Lp) + K_cK_e}\\
&= \frac{1/K_e}{1+\dfrac{RJ_{eq}}{K_cK_e}p+\dfrac{LJ_{eq}}{K_cK_e}p^2}.
\end{aligned}$$

À tension d'entrée nulle, on obtient

$$\begin{aligned}
H_2(p) &= \left.\frac{\Omega_m(p)}{C_r(p)}\right|_{U=0}\\
&= -\frac{R+Lp}{J_{eq}p(R+Lp)+K_cK_e}.
\end{aligned}$$

$$H_2(p) = -\frac{R}{K_cK_e}\,
\frac{1+\dfrac{L}{R}p}{1+\dfrac{RJ_{eq}}{K_cK_e}p+\dfrac{LJ_{eq}}{K_cK_e}p^2}$$

$$\boxed{\Omega_m(p) = H_1(p)U(p) + H_2(p)C_r(p)}$$

(superposition, le moteur étant linéaire).

### Q6
> [!INDICATION]
> Identifier $K$, $\tau_1+\tau_2$ et $\tau_1\tau_2$ sur la forme canonique de Q5, puis résoudre l'équation du second degré en $\tau$.

> [!INDICATION]
> Ordre de grandeur : $\tau_1$ (grande constante de temps, liée à $R$) et $\tau_2$ (petite, liée à $L$).

#### Solution
Par identification, $K = 1/K_e \approx 8{,}85\ \text{rad}\cdot\text{s}^{-1}\cdot\text{V}^{-1}$. Les constantes vérifient

$$\begin{aligned}
\tau_1+\tau_2 &= RJ_{eq}/(K_cK_e) \approx 0{,}0291\ \text{s},\\
\tau_1\tau_2 &= LJ_{eq}/(K_cK_e) \approx 6{,}23\times10^{-5}\ \text{s}^2.
\end{aligned}$$

En posant $S=\tau_1+\tau_2$ et $P=\tau_1\tau_2$, les deux constantes sont les racines de $t^2-St+P=0$, soit $(S\pm\sqrt{S^2-4P})/2$.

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
Le roulement sans glissement donne $v=rk_1k_2\omega_m$. Ainsi,

$$\boxed{K_R = r\,k_1k_2 = \frac{0{,}115}{4\times28{,}9} \approx 9{,}95\times10^{-4}\ \text{m}\cdot\text{rad}^{-1}}$$

Lorsque $v_c=v$, on impose $K_{conv}v_c=K_{Vit}\omega_m$, donc $K_{conv}K_R=K_{Vit}$.

$$\boxed{K_{conv} = \frac{K_{Vit}}{K_R} \approx 1{,}41\ \text{V}\cdot\text{s}\cdot\text{m}^{-1}}$$

### Q8
> [!INDICATION]
> Suivre chaque signal de la figure 8. Identifier le point de prélèvement de la mesure et les signes du comparateur avant de remplir les cases du DR2.

#### Solution
```text
Vc --> [Kconv] --> Uc --> (+) --> eps --> [C(p)] --> [KA] --> U --> [Hm(p)] --> Om --> [KR] --> V
                           ^ (-)                                                |
                           |                                                    |
                           +-----------------<-- Um <-- [KVit] -----------------+
```

Ici `Om` désigne $\Omega_m(p)$ et `eps` désigne $\varepsilon(p)=U_c(p)-U_m(p)$. Le retour part de la vitesse moteur avant le réducteur. On emploie $H_m(p) = \frac{K_m}{(1+\tau_1p)(1+\tau_2p)}$ et les gains de Q7.

### Q9
> [!INDICATION]
> Pour former la FTBF, distinguer la chaîne directe entre consigne et sortie du produit des blocs parcourus en un tour de boucle.

> [!INDICATION]
> Pour la forme canonique, diviser par $1+K_AK_mK_{Vit}$ ; utiliser $K_{conv}K_R = K_{Vit}$ pour simplifier le gain statique. Calculer $K$, $\omega_0$, $\xi$.

#### Solution
Pour $C(p)=1$, on a $\Omega_m=K_AH_m(K_{conv}V_c-K_{Vit}\Omega_m)$ et $V=K_R\Omega_m$. Comme $K_RK_{conv}=K_{Vit}$, on obtient

$$H(p)=\frac{K_AK_mK_{Vit}}{(1+\tau_1p)(1+\tau_2p)+K_AK_mK_{Vit}}.$$

On divise par le terme constant du dénominateur pour identifier les paramètres de

$$H(p) = \frac{V(p)}{V_c(p)} = \frac{K}{1+\frac{2\xi}{\omega_0}p+\frac{p^2}{\omega_0^2}}$$

$$K = \frac{K_AK_mK_{Vit}}{1+K_AK_mK_{Vit}} \approx 0{,}0892$$

$$\omega_0 = \sqrt{\frac{1+K_AK_mK_{Vit}}{\tau_1\tau_2}} \approx 133\ \text{rad/s}$$

$$\frac{2\xi}{\omega_0} = \frac{\tau_1+\tau_2}{1+K_AK_mK_{Vit}}$$

$$\boxed{\xi = \frac{\tau_1+\tau_2}{2\sqrt{\tau_1\tau_2(1+K_AK_mK_{Vit})}} \approx 1{,}77}$$

> [!PIEGE]
> $\xi > 1$ : le système non corrigé est apériodique (deux pôles réels) ; ne pas chercher de dépassement.

### Q10
> [!INDICATION]
> Sur une réponse indicielle, comparer la pente maximale à la pente moyenne entre 0 et $T_{r5\%}$ (où la sortie atteint 95 % de la valeur finale).

#### Solution
La réponse de Q9 est monotone ($\xi>1$). Au temps $T_{r5\%}$, elle atteint $0{,}95\,V_{max}$. La pente moyenne depuis le départ au repos vaut donc $0{,}95\,V_{max}/T_{r5\%}$. En assimilant la montée à une rampe et en remplaçant $0{,}95$ par $1$, on obtient l'estimation demandée

$$\boxed{a_{max}\approx a_{\mathrm{est}}=\frac{V_{max}}{T_{r5\%}}}$$

Cette estimation ne garantit pas le respect d'une limite instantanée. Le maximum réel est celui de la pente $\mathrm{d}v/\mathrm{d}t$.

### Q11
> [!INDICATION]
> L'abaque du DR3 donne $\omega_0T_{r5\%}$ en fonction de $\xi$ : se placer sur la courbe $\xi \approx 1{,}77$ et lire l'ordonnée.

> [!INDICATION]
> Déduire de l'accélération admissible une durée de montée pour la vitesse visée. À quelle valeur finale s'applique le temps lu sur le DR3 ?

#### Solution
Sur le DR3, la verticale d'abscisse $\xi \approx 1{,}77$ coupe la branche croissante à l'ordonnée $\omega_0 T_{r5\%}\approx 10$, lue par projection horizontale.

$$\boxed{T_{r5\%}\approx \frac{10}{133}\ \text{s}\approx 0{,}075\ \text{s}}$$

Pour atteindre $0{,}3\ \text{m/s}$ avec une accélération limitée à $0{,}8\ \text{m/s}^2$, le critère de Q10 impose $T_{r5\%}\geq 0{,}3/0{,}8=0{,}375\ \text{s}$. Une montée jusqu'à la vitesse visée en $0{,}075\ \text{s}$ demanderait environ $4\ \text{m/s}^2$ selon cette estimation.

Le temps lu concerne en fait la valeur finale $K\,V_0$, qui ne vaut que $0{,}0267\ \text{m/s}$ pour la consigne $V_0=0{,}3\ \text{m/s}$. **L'exigence 1.1.3.1.1 n'est pas satisfaite.** Il faut assurer le suivi de la consigne et ralentir la montée, par exemple en réglant le gain du PI puis en limitant la pente de la consigne.

> [!METHODE]
> Pour vérifier le pic sur le modèle non corrigé, factoriser le dénominateur de Q9 en $(1+T_1p)(1+T_2p)$. L'identification donne $T_1\simeq 24{,}37\ \text{ms}$ et $T_2\simeq 2{,}32\ \text{ms}$.
>
> En décomposant $pV(p)=V_0H(p)$ en éléments simples, on trouve $a(t)=K V_0(\exp(-t/T_1)-\exp(-t/T_2))/(T_1-T_2)$. Dès $t=6\ \text{ms}$, on obtient environ $0{,}86\ \text{m/s}^2$, malgré la faible vitesse finale.

### Q12
> [!INDICATION]
> Appliquer le théorème de la valeur finale à la sortie pour un échelon. Comment passer de l'erreur de vitesse à l'écart de tension au comparateur ?

> [!INDICATION]
> Pour annuler l'erreur statique d'une boucle de type 0, quel terme ajouter dans le correcteur ?

#### Solution
$v(\infty) = K V_0$, donc :

$$\boxed{e_{v,\infty} = V_0(1 - K) \approx 0{,}911\,V_0}$$

Pour $V_0 = 0{,}3\ \text{m/s}$, l'erreur de vitesse vaut $0{,}273\ \text{m/s}$, soit environ $91\,\%$ de la consigne. L'écart en tension du DR2 vaut $\varepsilon_\infty = K_{conv}e_{v,\infty}\approx 0{,}385\ \text{V}$.

La boucle de classe 0 ne satisfait pas **l'exigence 1.1.3.2.1 d'erreur permanente nulle**. Une action intégrale dans le correcteur (PI, Q13) porte la classe à 1 et annule cette erreur pour un échelon si la boucle fermée est stable.

### Q13
> [!INDICATION]
> Ouvrir la boucle au niveau de $U_m$. Quels blocs parcourt-on en faisant un tour complet de la boucle ?

> [!INDICATION]
> Écrire le PI sous forme d'une seule fraction et isoler le facteur $p$ au dénominateur.

#### Solution
On a $H_{BO}(p) = C(p)K_AH_m(p)K_{Vit}$. Le convertisseur de consigne et le réducteur sont extérieurs à cette boucle. En remplaçant $C(p)$ par $K_p(T_ip+1)/(T_ip)$, on trouve

$$H_{BO}(p) = \frac{K_{BO}(T_ip+1)}{p(1+\tau_1p)(1+\tau_2p)}$$

$$\boxed{K_{BO} = \frac{K_pK_AK_mK_{Vit}}{T_i}}$$

### Q14
> [!INDICATION]
> « Compenser le mode le plus lent » : le zéro $-1/T_i$ du PI doit coïncider avec le pôle le plus lent de la chaîne directe. Lequel est le plus lent, $-1/\tau_1$ ou $-1/\tau_2$ ?

#### Solution
Le pôle $-1/\tau_1$ est le plus proche de l'origine car $\tau_1 > \tau_2$. Pour le compenser, il faut que le zéro $-1/T_i$ du PI lui soit égal.

$$\boxed{T_i = \tau_1 = 0{,}027\ \text{s}}$$

Avec les valeurs de la figure 8, Q13 donnerait alors $K_{BO}\approx 3{,}63\,K_p\ \text{s}^{-1}$. Pour la suite, l'énoncé impose explicitement $K_{BO}=37\,K_p\ \text{s}^{-1}$.

### Q15
> [!INDICATION]
> Étudier la stabilité de la boucle fermée après compensation puis examiner le gain de la boucle ouverte lorsque la pulsation tend vers zéro.

> [!INDICATION]
> Pour le diagramme de Bode, additionner les contributions de l'intégrateur et du premier ordre restant. À quelle pulsation la phase atteint-elle la limite imposée par la marge ? Comment varie le gain en dB quand on multiplie la fonction de transfert par $K_p$ ?

#### Solution
**Précision.** Après compensation, $H_{BO}(p)=37K_p/[p(1+\tau_2p)]$. Pour $K_p>0$, les racines de $\tau_2p^2+p+37K_p$ ont une partie réelle strictement négative. L'intégrateur assure donc une erreur permanente nulle en réponse à un échelon. **L'exigence 1.1.3.2.1 est satisfaite.**

**Tracé sur le DR4.** Pour $K_p=1$, les courbes réelles ont pour équations

$$\begin{aligned}
G_{\mathrm{dB}}(\omega)&=20\log_{10}\!\left(\frac{37}{\omega}\right)-10\log_{10}\!\left(1+(\tau_2\omega)^2\right),\\
\varphi(\omega)&=-\frac{\pi}{2}-\arctan(\tau_2\omega).
\end{aligned}$$

La première asymptote de gain passe par $(1\,\text{rad/s},31{,}4\,\text{dB})$ et descend de $20$ dB par décade. À $\omega_2=1/\tau_2\approx435\ \text{rad/s}$, elle atteint $-21{,}4$ dB. La deuxième part de ce point avec une pente de $-40$ dB par décade.

Les asymptotes de phase sont les horizontales à $-90^\circ$ puis $-180^\circ$, de part et d'autre de $\omega_2$.

Pour tracer les courbes réelles, relier les points suivants sur l'échelle logarithmique des pulsations.

$$\begin{array}{r|rr}
\omega\ (\text{rad/s}) & G_{\mathrm{dB}}\ (\text{dB}) & \varphi\ ({}^\circ)\\ \hline
1 & 31{,}4 & -90{,}1\\
10 & 11{,}4 & -91{,}3\\
37 & -0{,}03 & -94{,}9\\
100 & -8{,}9 & -103{,}0\\
435 & -24{,}4 & -135{,}0\\
1\,000 & -36{,}6 & -156{,}5\\
10\,000 & -75{,}9 & -177{,}5\\
100\,000 & -115{,}9 & -179{,}8
\end{array}$$

**Réglage.** Augmenter $K_p$ translate le gain de $20\log_{10}K_p$ dB vers le haut sans changer la phase. Celle-ci décroît avec $\omega$.

La plus grande pulsation de coupure à $0$ dB compatible avec une marge d'au moins $45^\circ$ vérifie donc $\varphi(\omega_c)=-135^\circ$, soit $\omega_c=1/\tau_2$. Il faut remonter le gain de $24{,}4$ dB, ce qui donne $37K_p/(\omega_c\sqrt{2})=1$.

$$\boxed{K_p = \frac{\sqrt2}{37\,\tau_2} \approx 16{,}6}$$

> [!METHODE]
> Réglage « plus rapide avec marge de phase imposée » : la marge de phase fixe la pulsation de coupure maximale $\omega_c$ (ici où la phase vaut $-180^\circ+M_\varphi$), puis le gain se règle par $|H_{BO}(j\omega_c)| = 1$.

### Q16
> [!INDICATION]
> Placer sur le DR5 le seuil à 95 % de la valeur finale. Pour chaque courbe, lire le temps de réponse et utiliser l'approximation de Q10.

> [!INDICATION]
> Vérifier la marge de phase à l'aide de Q15. Parmi les réponses admissibles selon Q10, laquelle est la plus rapide ? Comparer aussi le début des courbes à la droite de pente $0{,}8\ \text{m/s}^2$.

#### Solution
Les trois gains sont positifs et inférieurs à $16{,}6$. Ils assurent donc tous la marge de phase demandée (Q15). Sur le DR5, tracer l'horizontale à $0{,}95\times0{,}3=0{,}285\ \text{m/s}$ et projeter ses intersections avec les courbes sur l'axe des temps. La verticale à $t=0{,}375\ \text{s}$ marque la limite de Q11.

$$\begin{array}{c|cc}
K_p & T_{r5\%}\ (\text{s}) & a_{\mathrm{est}}\ (\text{m/s}^2)\\ \hline
0{,}1 & 0{,}81 & 0{,}37\\
0{,}2 & 0{,}40 & 0{,}75\\
0{,}3 & 0{,}27 & 1{,}11
\end{array}$$

Avec l'approximation de Q10, les deux premiers gains conviennent. Le plus rapide des deux est **$K_p=0{,}2$**.

Si la limite porte strictement sur le pic d'accélération, tracer aussi la droite $v=0{,}8t$ issue de l'origine. À $0{,}10$ s, même la courbe la plus lente atteint environ $0{,}092\ \text{m/s}$, au-dessus de $0{,}080\ \text{m/s}$. La pente moyenne sur ce court intervalle dépasse déjà la limite. **Aucun des trois gains ne respecte le plafond instantané pour un échelon.**

> [!PIEGE]
> « Le plus rapide » ne veut pas dire « le plus grand $K_p$ » : ici la contrainte d'accélération maximale pénalise les grandes valeurs de $K_p$.

### Q17
> [!INDICATION]
> Sur le DR6, comparer les vitesses finales, les temps de réponse à 5 % et les premières pentes. Pour chiffrer l'écart relatif de temps, préciser quelle courbe sert de référence.

#### Solution
Sur le DR6, on relève l'entrée définitive dans la bande $[0{,}285\,;\,0{,}315]\ \text{m/s}$ et la vitesse en régime établi.

$$\begin{array}{l|cc}
 & \text{Système réel} & \text{Simulation}\\ \hline
v\ \text{en régime établi (m/s)} & 0{,}300\pm0{,}002 & 0{,}300\\
T_{r5\%}\ (\text{s}) & 0{,}55 & 0{,}40\\
a_{\mathrm{est}}\ (\text{m/s}^2) & 0{,}55 & 0{,}75
\end{array}$$

Aucun dépassement significatif n'apparaît. L'erreur permanente est nulle en simulation et indiscernable des fluctuations autour de la consigne sur le relevé réel (exigence 1.1.3.2.1). **Le système réel met environ $0{,}15$ s de plus que le modèle**, soit près de $38\,\%$ du temps simulé.

Selon Q10, les deux estimations restent sous $0{,}8\ \text{m/s}^2$. La simulation est plus proche de la durée minimale estimée de $0{,}375$ s.

Toutefois, à $0{,}10$ s, on lit déjà environ $0{,}13\ \text{m/s}$ en réel et $0{,}16\ \text{m/s}$ en simulation. Les pentes moyennes correspondantes, $1{,}3$ et $1{,}6\ \text{m/s}^2$, montrent que **la limite instantanée de l'exigence 1.1.3.1.1 est dépassée**. Ces réponses indicielles ne permettent pas de mesurer une marge de phase.

#### Compléments de cours — Partie 2.2 (asservissement en vitesse)

**Moteur à courant continu équivalent.** Les équations (1)–(4) donnent, en poursuite, une fonction de transfert du second ordre $H_1(p) = \frac{1/K_e}{1+\frac{RJ_{eq}}{K_cK_e}p+\frac{LJ_{eq}}{K_cK_e}p^2}$ : la constante de temps électromagnétique $\tau_e = L/R$ est ici très petite devant la constante de temps électromécanique $\tau_m = RJ_{eq}/(K_cK_e)$, d'où la factorisation $K/[(1+\tau_1p)(1+\tau_2p)]$ avec $\tau_1 \approx \tau_m$ et $\tau_2 \approx \tau_e$ (Q6).

**Chaîne d'asservissement et gains.** La consigne de vitesse plateforme $v_c$ (m/s) est convertie en tension $u_c = K_{conv}v_c$ ; la mesure de la vitesse moteur $\omega_m$ est convertie en tension $u_m = K_{Vit}\omega_m$.

La condition « $v = v_c \Rightarrow \varepsilon = 0$ » fixe la calibration $K_{conv}K_R = K_{Vit}$ (Q7), ce qui fait apparaître un gain statique de FTBF $K = \frac{K_AK_mK_{Vit}}{1+K_AK_mK_{Vit}} < 1$ (Q9) : la boucle non corrigée est de type 0.

**Erreur statique et type de la boucle.** En boucle fermée stable, pour un échelon, l'erreur de vitesse vaut $V_0(1-K)$ en classe 0. L'écart au comparateur s'en déduit par multiplication par $K_{conv}$. En classe 1, l'intégrateur annule l'erreur statique pour un échelon. D'où le correcteur PI $C(p) = K_p(1+\frac{1}{T_ip})$ (Q13), avec $T_i = \tau_1$ pour compenser le pôle le plus lent (Q14).

**Marge de phase et réglage.** Avec $T_i = \tau_1$, $H_{BO}(p) = \frac{37K_p}{p(1+\tau_2p)}$ (Q15) : la phase vaut $-90^\circ - \arctan(\tau_2\omega)$, donc la marge de phase $M_\varphi = 90^\circ - \arctan(\tau_2\omega_c)$.

Imposer $M_\varphi = 45^\circ$ fixe $\omega_c = 1/\tau_2$ (bande passante maximale), puis $K_p$ par $|H_{BO}(j\omega_c)| = 1$ → $K_p = \frac{\sqrt2}{37\tau_2} \approx 16{,}6$. Ce réglage maximise la bande passante sous la seule contrainte de marge de phase.

**Rapidité et accélération.** Le temps de réponse à 5 % correspond à l'entrée définitive dans la bande de tolérance autour de la valeur finale. Le quotient de Q10 caractérise la montée globale. Pour contrôler un plafond instantané, examiner les pentes locales comme en Q16 et Q17.

## Partie 2.3 — Localisation de l'AGV : estimation de la position

Cette partie met en place la localisation par odométrie puis la fusion avec le capteur laser. **Langage choisi pour toutes les fonctions — Python.** Après `from numpy import *`, le programme principal fixe les variables globales `r` et `e`. Les tableaux commencent à l'indice 0, `array([...])` crée un vecteur et `zeros((n,m))` une matrice nulle. On utilise `dot(A,B)` pour le produit matriciel, `transpose(M)` pour la transposée et des angles en radians pour `cos` et `sin`.

### Q18
> [!INDICATION]
> Écrire les trois composantes du déplacement $(\Delta x, \Delta y, \Delta\theta)$ à partir des relations admises, en fonction de $\theta(t)$ (troisième composante de `p0`), puis former `p1 = p0 + deplacement`.

> [!INDICATION]
> `r` et `e` sont des variables globales ; renvoyer un tableau de dimension 3 avec `array`.

#### Solution
Le déplacement moyen se projette selon le cap à mi-pas $\theta(t)+\Delta\theta/2$, comme dans les deux arguments trigonométriques de la page 11.

```python
def position_odometrie(delta_d, delta_g, p0):
    x, y, theta = p0[0], p0[1], p0[2]
    dtheta = r*(delta_d - delta_g)/e
    ds = r*(delta_d + delta_g)/2
    dx = ds*cos(theta + dtheta/2)
    dy = ds*sin(theta + dtheta/2)
    p1 = array([x + dx, y + dy, theta + dtheta])
    return p1
```

### Q19
> [!INDICATION]
> La relation admise est matricielle : $\Sigma_2 = J_P\Sigma_pJ_P^T$. Quelles fonctions de l'annexe réalisent le produit matriciel et la transposée ?

#### Solution
Dans $\Sigma_{p'}=\Sigma_1+\Sigma_2$, on cherche la contribution des incertitudes antérieures. On calcule d'abord $\Sigma_pJ_P^T$, puis on multiplie le résultat à gauche par $J_P$.

```python
def calcul_sigma_2(mat_sigmap, mat_jacob):
    mat_sigma2 = dot(mat_jacob, dot(mat_sigmap, transpose(mat_jacob)))
    return mat_sigma2
```

### Q20
> [!INDICATION]
> Changement de repère : écrire $(x_i, y_i)$ en fonction de $(x, y, \theta)$ et des coordonnées locales $(r_i, \phi_i)$, puis inverser (passage polaire ↔ cartésien).

> [!INDICATION]
> Sur la figure 9, comparer l'axe qui définit le cap et la demi-droite qui sert d'origine à l'angle du laser. Utiliser `arctan2(dy, dx)` pour retrouver la direction absolue de la cible.

#### Solution
Sur la figure 9, $\theta$ repère l'axe longitudinal de la plateforme. L'angle $\phi_i$ est mesuré à partir de la demi-droite allant de $P$ vers la roue droite, d'angle $\theta-\pi/2$ avec $\vec{x_0}$.

La direction absolue de $\overrightarrow{PC_i}$ est donc $\theta-\pi/2+\phi_i$. On obtient ainsi les coordonnées globales.

$$\begin{aligned}
x_i &= x + r_i\cos(\theta-\pi/2+\phi_i),\\
y_i &= y + r_i\sin(\theta-\pi/2+\phi_i).
\end{aligned}$$

Par inversion, pour une cible distincte de $P$,

$$r_i = \sqrt{(x_i-x)^2+(y_i-y)^2}$$

$$\boxed{\phi_i \equiv \operatorname{atan2}(y_i-y,\,x_i-x)-\theta+\frac{\pi}{2}\pmod{2\pi}}$$

On choisit le représentant dans $[-\pi,\pi[$. La fonction `arctan2` de NumPy tient compte du quadrant.

```python
def global_local(xi, yi, p1):
    dx = xi - p1[0]
    dy = yi - p1[1]
    ri = sqrt(dx**2 + dy**2)
    phii = arctan2(dy, dx) - p1[2] + pi/2
    phii = (phii + pi) % (2*pi) - pi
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

La distance est la racine positive ou nulle de cette expression.

$$\boxed{d_{ij}=\sqrt{r_i^2+r_j^2-2r_ir_j\cos(\phi_j-\phi_i)}}$$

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
    # La question 24 complète le traitement de cette cible.
```

### Q24
> [!INDICATION]
> Pour éviter une racine carrée, comment comparer la distance au carré et le seuil global `dmax` ? Penser au cas où les deux angles sont de part et d'autre de la coupure en $\pi$.

#### Solution
Si la distance est strictement inférieure au seuil global `dmax`, on forme $v_{i_0j}=z_j-\hat z_{i_0}$ en ramenant la différence angulaire dans $[-\pi,\pi[$. Ainsi deux directions voisines de part et d'autre de la coupure ne donnent pas un écart proche de $2\pi$. En cas de rejet, l'énoncé ne précise pas la valeur à renvoyer. On conserve par convention un tableau nul pour signifier qu'aucune correction n'est appliquée.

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
    if dmax > 0 and d2_min < dmax**2:
        ecart_phi = (zj[1] - phi_pp + pi) % (2*pi) - pi
        vij = array([zj[0] - r_pp, ecart_phi])
    else:
        vij = array([0.0, 0.0])
    return vij
```

> [!PIEGE]
> Comparer le carré de la distance au carré du seuil. Un résidu nul peut aussi correspondre à une observation exacte. Si la suite du calcul doit distinguer ce cas d'un rejet, il faut signaler le rejet séparément.

#### Compléments de cours — Partie 2.3 (localisation par odométrie et fusion laser)

**Odométrie différentielle.** L'avance moyenne $r(\Delta\theta_D+\Delta\theta_G)/2$ se projette selon le cap $\theta+\Delta\theta/2$, avec $\Delta\theta=r(\Delta\theta_D-\Delta\theta_G)/e$. Pour deux déplacements angulaires opposés, la plateforme tourne sur place. La fonction `position_odometrie` (Q18) donne alors $\Delta x=\Delta y=0$.

**Incertitude et jacobienne.** La covariance de l'estimation vaut $\Sigma_{p'}=\Sigma_1+J_P\Sigma_pJ_P^T$. La jacobienne $J_P$ donnée dans l'énoncé linéarise la mise à jour de la position par rapport à la position courante. Les deux produits matriciels de Q19 fournissent le second terme.

**Fusion de données (filtre de Kalman, étapes 1–4).** Prédiction de l'observation laser : pour chaque cible $C_i$ de la carte, coordonnées locales $(r_i, \phi_i)$ depuis la position estimée (Q20–Q21) ; comparaison : plus proche voisin au sens de la distance euclidienne $d_{ij}$ (loi des cosinus, Q22) avec un seuil $d_{max}$ (Q23–Q24) ; le vecteur innovation $v_{ij} = z_j - \hat z_{i0}$ alimente ensuite l'étape de correction (filtre de Kalman, non demandée ici).

**Fonctions Python.** L'annexe p. 16 rappelle notamment `array`, `zeros`, `dot` et `transpose`. NumPy fournit aussi `sqrt` pour la racine carrée et `arctan2(dy, dx)` pour l'angle en radians. Les fonctions demandées renvoient des tableaux de dimensions fixées (3, 3×3, 2, 12×2, 2).

## Partie 3 — Exigence de sécurité lors d'une procédure de freinage d'urgence

Cette partie porte sur la dynamique plane du freinage. On projette la résultante dynamique suivant la direction du mouvement, puis on applique le théorème du moment dynamique à la roue et à l'ensemble.

**Rappel de cours.** Dans le référentiel galiléen de la salle, $m\vec{\Gamma}(G) = \sum\vec{F}_{ext}$ et le moment dynamique en tout point est égal au moment résultant des actions extérieures en ce point. Une force $\vec{F}$ appliquée en $B$ a pour moment en $A$ le vecteur $\overrightarrow{AB}\wedge\vec F$. Pour un solide en translation, $\vec{\delta}(A) = m\,\overrightarrow{AG}\wedge\vec{\Gamma}(G)$.

Le roulement sans glissement donne $u = r\dot{\theta}_R$. Au seuil de glissement, la loi de Coulomb donne $|T| = \mu N$. Au seuil de basculement, la réaction normale du contact qui se décolle s'annule.

### Q25
> [!INDICATION]
> Faire le bilan des forces extérieures sur $\Sigma$. Laquelle a une composante suivant la direction fixe du mouvement ?

#### Solution
On isole $\Sigma$ et on projette le théorème de la résultante dynamique sur l'axe fixe $\vec{x}$ de la salle. La roue folle ne transmet aucun effort tangentiel. Le poids et les réactions normales sont verticaux. Avec $\vec{\Gamma}(G)=-\gamma\vec{x}$, il reste

$$-X_{01} = -m_\Sigma\gamma.$$

$$\boxed{X_{01} = m_\Sigma\,\gamma}$$

### Q26
> [!INDICATION]
> Isoler la roue (1) et calculer le moment de l'action du sol avec le bras de levier $\overrightarrow{AI_1}=-r\vec{z}$. Relier l'accélération angulaire à la décélération par roulement sans glissement.

#### Solution
On isole la roue motrice (1). La liaison pivot parfaite et le poids de la roue centrée en $A$ ne créent pas de moment selon $(A,\vec{y})$. Comme $\overrightarrow{AI_1}=-r\vec{z}$, le moment du sol est

$$(-r\vec{z})\wedge(-X_{01}\vec{x}+Z_{01}\vec{z})=rX_{01}\vec{y}.$$

Le frein exerce le couple $-C_f\vec{y}$. Le théorème du moment dynamique en $A$ projeté sur $\vec{y}$ donne

$$J\ddot{\theta}_R = rX_{01} - C_f$$

Le roulement sans glissement donne $r\ddot{\theta}_R=-\gamma$. On remplace $X_{01}$ par le résultat de Q25.

$$\boxed{C_f = \gamma\left(r\,m_\Sigma + \frac{J}{r}\right)}$$

### Q27
> [!INDICATION]
> Comparer $J/r$ à $rm_\Sigma$ : l'énoncé dit $J \ll m_\Sigma r^2$. Quelle simplification ?

#### Solution
Comme $J\ll m_\Sigma r^2$, on a $J/r\ll m_\Sigma r$. On conserve donc le terme dominant de Q26.

$$\boxed{C_f \approx \gamma\,r\,m_\Sigma}$$

### Q28
> [!INDICATION]
> Distinguer la translation du cadre et la rotation propre des roues. Quels termes subsistent après l'approximation de Q27 ? Transporter le moment dynamique de $G$ en $I_2$.

#### Solution
La roue motrice apporte en son centre le moment dynamique $J\ddot{\theta}_R\vec{y}$, négligé après Q27. La roue folle, supposée équilibrée, ne reçoit aucun moment autour de son axe (réaction normale passant par le centre, pivot parfait, résistance au roulement négligée). Les centres des roues et le cadre ont la même accélération. Il reste la contribution de translation de l'ensemble.

$$\overrightarrow{I_2G}=(x_G-\ell)\vec{x}+z_G\vec{z}$$

$$\begin{aligned}
\vec{\delta}(I_2,\Sigma/\mathcal R)
&\simeq \overrightarrow{I_2G}\wedge m_\Sigma(-\gamma\vec{x})\\
&=-m_\Sigma z_G\gamma\,\vec{y}.
\end{aligned}$$

### Q29
> [!INDICATION]
> Calculer les moments extérieurs en $I_2$ suivant $\vec{y}$. Quelles forces ont leur droite d'action passant par $I_2$ ? Préciser comment on compte l'action du frein sur le système isolé.

> [!INDICATION]
> Isoler $Z_{01}$, puis annuler $Z_{01}$ (décollement de la roue motrice) pour trouver $\gamma_{NB,1}$ ; application numérique en SI.

#### Solution
En $I_2$, l'action sur la roue folle a un moment nul. La force tangentielle en $I_1$ a sa droite d'action passant par $I_2$. Suivant $\vec{y}$, il reste $\ell Z_{01}$ pour l'action du sol et $(x_G-\ell)m_\Sigma g$ pour le poids.

**Bilan des moments.** La partie 3.1 énumère l'action du frein sur la roue sans préciser son ancrage. En comptant le couple $-C_f\vec{y}$ comme extérieur à $\Sigma$, le théorème du moment dynamique donne, avec Q28,

$$\ell\,Z_{01} + (x_G-\ell)m_\Sigma g - C_f = -m_\Sigma z_G\gamma$$

On remplace $C_f$ par $\gamma r m_\Sigma$ d'après Q27, puis on isole $Z_{01}$.

$$\boxed{Z_{01} = \frac{m_\Sigma}{\ell}\Big[\gamma(r-z_G) - (x_G-\ell)g\Big]}$$

La limite de maintien du contact correspond à $Z_{01}=0$. Avec $g=9{,}81\ \text{m/s}^2$ et les longueurs en mètres, on obtient

$$\boxed{\gamma_{NB,1} = \frac{(\ell-x_G)g}{z_G-r} \approx 6{,}46\ \text{m}\cdot\text{s}^{-2}}$$

**Portée du modèle.** Si le frein est solidaire du cadre (3), il exerce aussi sur celui-ci le couple opposé. Le freinage est alors interne à $\Sigma$ et les deux couples s'annulent dans son bilan, tout en laissant Q26 inchangée. Dans cette hypothèse, on obtient

$$Z_{01}=\frac{m_\Sigma}{\ell}\big[(\ell-x_G)g-z_G\gamma\big],$$

$$\gamma_{NB,1}=\frac{(\ell-x_G)g}{z_G}\approx 5{,}68\ \text{m/s}^2.$$

> [!METHODE]
> Pour éviter le basculement, la réaction normale doit rester positive. Son annulation marque le seuil de décollement. Calculer le moment au point de contact restant élimine l'autre réaction normale.

### Q30
> [!INDICATION]
> À la limite du glissement : $|X_{01}| = \mu Z_{01}$. Substituer $X_{01}$ (Q25) et $Z_{01}$ (Q29, avant annulation), puis isoler $\gamma$.

> [!INDICATION]
> Application numérique avec $\mu = 0{,}5$.

#### Solution
À la limite d'adhérence, $X_{01}=\mu Z_{01}$ car $X_{01}=m_\Sigma\gamma$ est positif. En reprenant le premier bilan de Q29 et en divisant par $m_\Sigma$, on trouve

$$\ell\gamma=\mu\big[(\ell-x_G)g-(z_G-r)\gamma\big].$$

$$\boxed{\gamma_{NG,1} = \frac{\mu(\ell-x_G)g}{\ell + \mu(z_G-r)}}$$

$$\gamma_{NG,1} \approx \frac{0{,}5\times0{,}55\times9{,}81}{1+0{,}5\times0{,}835}\ \text{m/s}^2 \approx 1{,}90\ \text{m/s}^2$$

Avec un frein solidaire du cadre, la seconde expression de $Z_{01}$ de Q29 donne de même

$$\gamma_{NG,1}=\frac{\mu(\ell-x_G)g}{\ell+\mu z_G}\approx 1{,}83\ \text{m/s}^2.$$

### Q31
> [!INDICATION]
> Synthèse : il faut respecter simultanément les quatre limites (non-basculement et non-glissement dans chaque sens). Quelle opération retenir ?

#### Solution
Aux deux seuils de Q29 et Q30 s'ajoutent ceux du sens 2 donnés par l'énoncé, $4{,}5\ \text{m/s}^2$ pour le basculement et $5{,}5\ \text{m/s}^2$ pour le glissement. Les quatre conditions doivent être vérifiées simultanément.

$$\gamma_{\mathrm{lim}}=\min(\gamma_{NB,1},\gamma_{NG,1},\gamma_{NB,2},\gamma_{NG,2})$$

Le **glissement de la roue motrice en sens 1** fixe la limite. Elle vaut $1{,}90\ \text{m/s}^2$ avec le couple compté comme extérieur et $1{,}83\ \text{m/s}^2$ avec un frein solidaire du cadre. Dans les deux cas, la décélération prescrite par la figure 3 (exigence 1.2.1.1) est inférieure à cette limite.

$$\boxed{\gamma_{\text{prescrite}}=1\,500\ \text{mm/s}^2=1{,}50\ \text{m/s}^2}$$

**L'exigence est compatible avec le non-basculement et le non-glissement dans les deux sens.**

#### Compléments de cours — Partie 3 (freinage d'urgence)

**Modèle plan et torseurs.** La base fixe de la salle est $(\vec{x},\vec{y},\vec{z})$. La base $(\vec{x_R},\vec{y},\vec{z_R})$ tourne avec la roue. En freinage, $\vec{\Gamma}(G)=-\gamma\vec{x}=r\ddot{\theta}_R\vec{x}$ avec $\ddot{\theta}_R<0$.

Le sol exerce $-X_{01}\vec{x}+Z_{01}\vec{z}$ en $I_1$ et $Z_{02}\vec{z}$ en $I_2$. Le poids $-m_\Sigma g\vec{z}$ agit en $G$.

Le couple $-C_f\vec{y}$ intervient sur la roue isolée. Pour l'ensemble, il faut préciser si la réaction du frein est transmise au cadre (Q29).

**TRD puis TMD.** La projection du TRD sur $\vec{x}$ donne directement la composante tangentielle $X_{01} = m_\Sigma\gamma$ (Q25).

Le TMD sur la roue seule en $A$ relie le couple de freinage à la décélération via l'inertie de roue $J$ : $C_f = \gamma(rm_\Sigma + J/r) \approx \gamma rm_\Sigma$ (Q26–Q27).

Le TMD sur $\Sigma$ en $I_2$ (point de contact de la roue folle, où la réaction normale a un moment nul) élimine $Z_{02}$ et fait apparaître $Z_{01}$ (Q28–Q29) : la décélération de basculement s'obtient en annulant $Z_{01}$ (décollement de la roue motrice, rotation autour de $I_2$).

**Non-glissement.** Au seuil de glissement, $|X_{01}|=\mu Z_{01}$. Le freinage décharge ici la roue motrice, ce qui limite l'effort transmissible avant même le décollement. C'est ce seuil qu'il faut comparer à la décélération prescrite de $1{,}50\ \text{m/s}^2$.

## Bilan

**Méthodes à retenir** :

- **Cinématique du pivotement (2.1)** : roulement sans glissement $\vec{V}(I_D,\text{roue}/R_0)=\vec{0}$ + composition des vitesses → vitesse du cadre au centre de roue ; condition isocentre → produit scalaire nul → $\tan\beta = -e/(2a)$ ; sensibilité par linéarisation ($\Delta y \approx -\dfrac{e}{2\sin^2\beta_0}\Delta\beta$).
- **Asservissement (2.2).** Partir du moteur $H_m(p)=\frac{K_m}{(1+\tau_1p)(1+\tau_2p)}$ et adapter les gains de chaîne par $K_{conv}K_R=K_{Vit}$. L'erreur statique de $91\,\%$ motive le PI. Compenser le pôle lent avec $T_i=\tau_1$, puis régler le gain à partir de la marge de phase. Pour le choix sur le DR5, distinguer l'accélération estimée sur la montée entière et le maximum de pente.
- **Localisation (2.3)** : odométrie différentielle (Q18) ; propagation d'incertitude $\Sigma_2 = J_P\Sigma_pJ_P^T$ (Q19) ; changement de repère global→local (Q20–Q21) ; distance au plus proche voisin par la loi des cosinus (Q22) ; seuil $d_{max}$ et innovation (Q23–Q24). Penser aux indices (0 en Python, 1 en Scilab) et aux fonctions de l'annexe (`dot`, `transpose`, `zeros`).
- **Freinage d'urgence (partie 3).** Le TRD donne $X_{01}=m_\Sigma\gamma$ et le TMD sur la roue donne $C_f\approx\gamma r m_\Sigma$. Le TMD en $I_2$ fournit la réaction normale $Z_{01}$. Comparer le seuil de décollement $Z_{01}=0$ et le seuil d'adhérence $X_{01}=\mu Z_{01}$ dans les deux sens.

**Pré-requis à revoir** : composition des vitesses et roulement sans glissement, transformée de Laplace et schémas-blocs, formes canoniques et diagramme de Bode (marge de phase), calcul matriciel sous Python/Scilab, TRD/TMD en mécanique du solide plane et loi de Coulomb.

**Questions classiques transposables** : Q1 (roulement sans glissement), Q2–Q3 (géométrie de pivotement et sensibilité), Q6 (factorisation d'un second ordre), Q9–Q12 (étude de boucle : gain, $\xi$, $\omega_0$, erreur statique), Q15 (réglage d'un PI par la marge de phase), Q18–Q24 (odométrie et fusion capteurs en Python), Q25–Q31 (freinage : non-basculement, non-glissement).

**Grandeurs numériques de référence**

- Pour $\beta_0\approx -15{,}52^\circ$, l'erreur angulaire maximale donne $|\Delta y|\approx0{,}0975\ \text{mm}$.
- Le moteur a pour gain $K_m=8{,}85$ en unités SI et pour constantes de temps $0{,}027$ s et $0{,}0023$ s. Les gains de la chaîne sont $K_R\approx9{,}95\times10^{-4}$ m/rad et $K_{conv}\approx1{,}41$ V·s/m.
- Sans correction, $K\approx0{,}0892$, $\omega_0\approx133$ rad/s et $\xi\approx1{,}77$. Le temps de réponse à 5 % vaut environ $0{,}075$ s.
- Avec le PI, $K_p\approx16{,}6$ donne une marge de phase de $45^\circ$. Le critère approché de Q10 conduit à $K_p=0{,}2$ sur le DR5. Aucun des trois gains ne respecte la limite instantanée pour un échelon.
- Le glissement en sens 1 fixe la limite de décélération à $1{,}90\ \text{m/s}^2$ avec le couple de freinage compté comme extérieur ou à $1{,}83\ \text{m/s}^2$ si le frein est solidaire du cadre. La consigne de $1{,}50\ \text{m/s}^2$ est admissible dans les deux cas.
