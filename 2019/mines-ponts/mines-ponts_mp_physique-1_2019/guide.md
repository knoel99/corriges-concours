# Mines-Ponts MP — Physique 1 2019 · Corrigé guidé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | mistral-large-4 | high · vitesse non renseignée | non renseignée | — |
| Révision | Claude Opus 5.5 | max · standard | 19/12/2026 | [voir le diff](https://github.com/knoel99/corriges-concours/commit/c52245ef4d18da9cd5f6b619cbb2866429566a10#diff-53b7ab34bce1dbd615805bfb713f4235bf6ff9e0434f8bf8e2a62f756afc85de) |

## Présentation du sujet

Épreuve de Physique 1 du concours Mines-Ponts, filière MP, session 2019 : durée 3 h, calculatrice et tout dispositif électronique interdits, 6 pages, **deux parties indépendantes et 23 questions**. Thème unificateur : « Physique en arctique ». Les données numériques et le formulaire (champ d'un dipôle, énergie et couple d'un dipôle, coordonnées sphériques) sont en fin d'énoncé ; les applications numériques se font à 2 chiffres significatifs. On utilisera notamment $B_E = 3{,}0\times10^{-5}$ T et $R_T = 6{,}4\times10^{3}$ km, ainsi que $g_0 = 9{,}8$ m·s⁻², $\mu_0 = 4\pi\times10^{-7}$ H·m⁻¹ et $\ln 20 \simeq 3{,}0$.

**Découpage et notions mobilisées** :

- **Partie I — Pôles géographiques et magnétiques** (Q1–Q11) : électromagnétisme (dipôle magnétique, couple et énergie potentielle, champ créé par un dipôle, forces de Laplace, f.é.m. induite par rotation) et mécanique (oscillateur harmonique, théorème du moment cinétique, système différentiel couplé, intégrale première, portrait de phase). La sous-partie I.A (Q1–Q5) décrit le champ géomagnétique par un dipôle central ; la sous-partie I.B (Q6–Q11) propose un modèle autodynamo du noyau terrestre.
- **Partie II — La glace de la banquise** (Q12–Q23) : mécanique du point et du solide (transmission de la tension par une corde, frottement de Coulomb statique et dynamique, mouvement circulaire) pour un traîneau (II.A, Q12–Q16), puis thermique (loi de Fourier, équation de la diffusion, résistances thermiques, loi de Newton, chaleur latente) pour la croissance de l'épaisseur de glace (II.B, Q17–Q23).

**Difficulté et gestion du temps** : 3 h pour 23 questions, soit environ 8 minutes par question en moyenne — les deux parties étant indépendantes, on peut commencer par celle où l'on est le plus à l'aise. Questions rapides à ne pas manquer : Q2, Q4, Q14, Q15 (calculs directs), Q17, Q19, Q20 (formules de cours), Q10 (dérivation soignée mais guidée). Les questions de synthèse Q9, Q11, Q22, Q23 demandent plus de recul. **Attention aux signes** (Q4, Q5, Q6–Q9) et aux unités (Q14–Q15).

**Limite de la source** : les figures (boussole, autodynamo, trajectoire circulaire, banquise, circuit équivalent, coordonnées sphériques) sont des schémas dont le texte donne tous les éléments utiles ; chaque question est résoluble à partir du texte seul, rien n'est inventé.

## Partie I — Pôles géographiques et magnétiques

Cette partie passe du champ dipolaire (géométrie sphérique, Q1–Q5) au modèle dynamique autodynamo (Q6–Q11). **Rappel de cours** : un dipôle de moment $\vec{m}$ placé dans un champ $\vec{B}$ possède l'énergie potentielle $E_p = -\vec{m}\cdot\vec{B}$ et subit le couple $\vec{\Gamma} = \vec{m}\wedge\vec{B}$ ; le champ créé par un dipôle $\vec{M}$ à la position $\vec{R}$ vaut $\vec{B} = \frac{\mu_0}{4\pi}\frac{3(\vec{M}\cdot\vec{R})\vec{R}/R^2 - \vec{M}}{R^3}$ ; en coordonnées sphériques, pour $\vec{M} = M_0\vec{e_z}$ : $\vec{B} = \frac{\mu_0 M_0}{4\pi r^3}(2\cos\theta\,\vec{e_r} + \sin\theta\,\vec{e_\theta})$.

**I.A — Boussole, champ géomagnétique et dipôle central**

### Q1
> [!INDICATION]
> Un dipôle magnétique dans un champ extérieur possède une énergie potentielle ; l'équilibre correspond à un extremum de cette énergie. Penser à la projection du champ dans le plan horizontal (l'aiguille ne tourne que selon l'axe vertical).

> [!INDICATION]
> Exprimer $E_p$ en fonction de l'angle entre $\vec{m}$ et la composante horizontale de $\vec{B}$, puis discuter la stabilité par la dérivée seconde.

#### Solution
L'aiguille est soumise au couple $\vec{\Gamma} = \vec{m}\wedge\vec{B}$ et à l'énergie potentielle $E_p = -\vec{m}\cdot\vec{B}$. Dans le plan horizontal, à l'équilibre, $\vec{m}$ s'aligne sur la projection horizontale de $\vec{B}$ ; dans l'hémisphère nord, cette composante horizontale pointe vers le nord : **la boussole indique le nord**.

Stabilité : avec $\theta$ l'écart angulaire dans le plan horizontal, $E_p = -m B_h\cos\theta$ ($B_h$ = composante horizontale de $\vec{B}$). La dérivée seconde $E_p''(0) = m B_h > 0$ : $\theta = 0$ est un **minimum** d'énergie, l'équilibre est **stable** ($\theta = \pi$ est instable).

> [!METHODE]
> Pour la stabilité d'un équilibre de rotation : écrire l'énergie potentielle en fonction de l'angle, l'équilibre stable est le minimum d'énergie.

### Q2
> [!INDICATION]
> Écrire le théorème du moment cinétique de l'aiguille selon son axe de rotation, pour de petits écarts à l'équilibre.

#### Solution
$$I\frac{d^2\theta}{dt^2} = -m B_h\sin\theta \approx -m B_h\,\theta$$

Oscillateur harmonique ; le frottement du pivot étant faible, la pseudo-période se confond avec la période propre $\tau_{osc} = 2\pi\sqrt{I/(m B_h)}$, d'où :

$$\boxed{B_h = \frac{4\pi^2 I}{m\,\tau_{osc}^2}}$$

**On mesure la composante horizontale $B_h$ du champ géomagnétique.**

> [!PIEGE]
> Ne pas confondre $B_h$ et $B$ : l'aiguille ne « voit » que la projection horizontale du champ (son axe est vertical).

### Q3
> [!INDICATION]
> Appliquer la formule du formulaire (champ d'un dipôle) avec $\vec{M} = M_0\vec{e_z}$ et $\vec{R} = R_T\vec{e_r}$ ; exprimer $\vec{M}\cdot\vec{e_r}$ avec l'angle polaire $\theta$.

#### Solution
$$\vec{B}(P) = \frac{\mu_0}{4\pi}\left(\frac{3(\vec{M}\cdot\vec{e_r})\vec{e_r} - \vec{M}}{R_T^3}\right)$$

avec $\vec{M}\cdot\vec{e_r} = M_0\cos\theta$ :

$$\boxed{\vec{B}(P) = \frac{\mu_0 M_0}{4\pi R_T^3}\left(2\cos\theta\,\vec{e_r} + \sin\theta\,\vec{e_\theta}\right)}$$

soit, avec la latitude $\lambda = \pi/2 - \theta$ : $2\cos\theta = 2\sin\lambda$, $\sin\theta = \cos\lambda$. Rappel : $\vec{e_\theta}$ pointe vers le sud (direction des $\theta$ croissants).

### Q4
> [!INDICATION]
> Évaluer le résultat de Q3 à l'équateur ($\theta = \pi/2$) et confronter à la donnée de l'énoncé : champ horizontal, vers le nord, de norme $B_E$. En déduire le signe de $M_0$.

> [!INDICATION]
> Pour la valeur numérique, utiliser $\mu_0 = 4\pi\times10^{-7}$ (d'où le facteur $10^7$) et $R_T = 6{,}4\times10^6$ m. Aux pôles, reprendre l'expression de Q3 en $\theta = 0$ et $\theta = \pi$.

#### Solution
À l'équateur : $\vec{B} = \dfrac{\mu_0 M_0}{4\pi R_T^3}\,\vec{e_\theta}$, horizontale. Elle doit être dirigée vers le nord, c'est-à-dire selon $-\vec{e_\theta}$, avec la norme $B_E$ ; il faut donc $\dfrac{\mu_0 M_0}{4\pi R_T^3} = -B_E$, soit **$M_0 < 0$** :

$$\boxed{M_0 = -\frac{4\pi R_T^3 B_E}{\mu_0} = -10^{7}\,R_T^3 B_E \approx -7{,}9\times10^{22}\ \text{A·m}^2}$$

Aux pôles : $|\vec{B}| = 2B_E$ :

$$\boxed{B_{\text{pôles}} = 2B_E = 6{,}0\times10^{-5}\ \text{T}}$$

Au pôle nord, $\vec{B}$ est vertical dirigé **vers le bas** (vers le sol) ; au pôle sud, vertical dirigé **vers le haut** (vers le ciel). (Cohérent avec les lignes de champ qui rentrent au pôle nord magnétique.)

> [!PIEGE]
> Le signe de $M_0$ est négatif : le « pôle nord magnétique » est en réalité un pôle de type sud pour le dipôle équivalent. Ne pas oublier que $\vec{e_\theta}$ pointe vers le sud à l'équateur.

### Q5
> [!INDICATION]
> Exprimer $\tan D$ comme le rapport de la composante verticale de $\vec{B}$ (vers le haut) sur sa composante horizontale vers le nord ; utiliser les composantes de Q3.

> [!INDICATION]
> Relier $\theta$ à la latitude $\lambda$, puis discuter le signe de $D$ au nord, la limite aux pôles (composante horizontale nulle), et ce qu'une boussole peut mesurer.

#### Solution
Avec $C = \dfrac{\mu_0 M_0}{4\pi R_T^3} = -B_E < 0$ : composante verticale (vers le haut) $B_r = 2C\cos\theta$, composante horizontale vers le nord $-B_\theta = -C\sin\theta$. La déclinaison $D$ (positive vers le haut) vérifie :

$$\tan D = \frac{B_r}{-B_\theta} = \frac{2C\cos\theta}{-C\sin\theta} = -2\cot\theta$$

$$\boxed{\tan D = -2\tan\lambda}$$

Dans l'hémisphère nord ($\lambda > 0$) : **$D < 0$** (le champ plonge vers le sol). La courbe $D(\lambda) = -\arctan(2\tan\lambda)$ décroît de $+90°$ (pôle sud) à $-90°$ (pôle nord), nulle à l'équateur. Elle est impaire, de pente $dD/d\lambda = -2/(\cos^2\lambda + 4\sin^2\lambda)$. Cette pente vaut $-2$ à l'équateur et $-1/2$ aux pôles : la courbe est plus raide que la seconde bissectrice au centre, plus plate aux extrémités.

Près des pôles, $B_h = |\vec{B}|\cos D \to 0$ : le couple de rappel $m B_h\sin\theta$ s'annule, les frottements dominent, l'aiguille n'est plus guidée — **les boussoles « s'affolent » à proximité des pôles**.

Hémisphère : avec la seule boussole à axe vertical décrite, **non** (elle indique le nord dans les deux hémisphères). Si l'aiguille peut s'incliner (boussole d'inclinaison), le signe de $D$ renseigne : $D < 0$ au nord (l'extrémité nord plonge), $D > 0$ au sud.

> [!METHODE]
> Déclinaison = angle de « plongée » du champ : $\tan D = B_{\text{vertical}}/B_{\text{horizontal}}$. Cet angle est d'ordinaire appelé inclinaison magnétique (l'énoncé le nomme déclinaison) ; son signe distingue les deux hémisphères.

**I.B — Modèle autodynamo et fluctuations du champ**

Rappel de cours : force de Laplace sur un élément de courant $i\,d\vec{\ell}$ placé dans $\vec{B}$ : $d\vec{F} = i\,d\vec{\ell}\wedge\vec{B}$, de moment $d\vec{\Gamma} = \vec{r}\wedge d\vec{F}$ ; loi des mailles avec inductance propre $L$ : $L\,di/dt + Ri = e$ ; théorème du moment cinétique sur un solide en rotation selon un axe fixe : $I\,d\omega/dt = \sum\Gamma_{\text{axe}}$.

### Q6
> [!INDICATION]
> Quelle symétrie le dispositif (N spires circulaires centrées sur Oz) impose-t-il à la direction du champ au point P du disque ? Quel est le lien entre le signe de $\vec{e_z}\cdot\vec{B}$ et celui de $i$ (sens des spires) ?

> [!INDICATION]
> Pour $L$ : écrire le flux propre à travers les N spires, $\Phi = N\int B_z\,dS$ avec $dS = 2\pi r\,dr$, et faire apparaître $M_a$. Comparer $M_a$ et $M_b$ en comparant les domaines d'intégration.

#### Solution
Le champ est dû pour l'essentiel aux N spires ($N \gg 1$). Leur plan, qui contient P, est un plan de symétrie de ces courants : le champ magnétique y est perpendiculaire. En P :

$$\vec{B}(P) = B_z(r)\,\vec{e_z}$$

Avec le sens positif de $i$ cohérent avec le courant A→O dans le disque, $B_z$ et $i$ sont de signes opposés, de sorte que $M_{r_{max}} = -\dfrac{1}{i}\displaystyle\int_0^{r_{max}} r\,\vec{e_z}\cdot\vec{B}(P)\,dr$ est positif :

$$\boxed{M_a > M_b > 0}$$

($M_a > M_b$ car l'intégrale s'étend de 0 à $a > b$ avec un intégrande de signe constant : à l'intérieur des spires, $B_z$ garde le signe du champ au centre. C'est ce signe de $M_b$ qui rend positives les constantes de Q9.)

Flux propre à travers les N spires : $\Phi = 2\pi N\displaystyle\int_0^a r\,(-B_z)\,dr = 2\pi N\,i\,M_a$, d'où :

$$\boxed{L = \frac{\Phi}{i} = 2\pi N M_a}$$

### Q7
> [!INDICATION]
> Écrire la force de Laplace sur un élément de longueur $dr$ à la distance $r$, parcouru de A vers O ($d\vec{\ell} = -dr\,\vec{e_r}$), puis son moment par rapport à O ; intégrer de 0 à $b$ en faisant apparaître $M_b$.

#### Solution
$$d\vec{F}_L = i\,d\vec{\ell}\wedge\vec{B} = i\,B_z(r)\,dr\,\vec{e_\phi}$$

Moment : $d\vec{\Gamma} = r\vec{e_r}\wedge d\vec{F}_L = r\,i\,B_z(r)\,dr\,\vec{e_z}$. Avec $\displaystyle\int_0^b rB_z\,dr = -iM_b$ :

$$\boxed{\vec{\Gamma}_L = -M_b\,i^2\,\vec{e_z}}$$

soit $\Gamma_L = -M_b i^2 < 0$ : **couple résistant** (freineur), expression inchangée pour toute répartition du courant de A vers O (admis).

> [!PIEGE]
> Le couple $\Gamma_L = -M_b i^2$ ne dépend pas du signe de $i$ : inverser le courant inverse aussi le champ des spires. Son signe ne dépend que du sens d'enroulement des spires par rapport au trajet A → O (signe de $M_b$) ; ici il est résistant, comme dans un générateur.

### Q8
> [!INDICATION]
> La f.é.m. induite par la rotation du disque (effet homopolaire) convertit de la puissance mécanique en puissance électrique : écrire la conservation de la puissance $e\,i = -\Gamma_L\,\omega$.

#### Solution
Conservation de la puissance lors de la conversion électromécanique :

$$e(t)\,i(t) = -\Gamma_L\,\omega(t) = M_b\,i^2\omega$$

$$\boxed{e(t) = M_b\,i(t)\,\omega(t)}$$

### Q9
> [!INDICATION]
> Deux équations : la loi des mailles ($L\,di/dt + Ri = e$) et le théorème du moment cinétique sur le disque ($I\,d\omega/dt = \Gamma_0 + \Gamma_L$). Identifier $\alpha, \beta, \gamma, \delta$ par comparaison avec le système de l'énoncé.

#### Solution
Loi des mailles :

$$L\frac{di}{dt} + Ri = e = M_b\,i\,\omega$$

$$\boxed{\frac{di}{dt} = i\left(\frac{M_b}{L}\omega - \frac{R}{L}\right)}$$

Théorème du moment cinétique selon $(O,\vec{e_z})$ :

$$I\frac{d\omega}{dt} = \Gamma_0 - M_b i^2$$

$$\boxed{\frac{d\omega}{dt} = \frac{\Gamma_0}{I} - \frac{M_b}{I}\,i^2}$$

D'où, toutes positives :

$$\boxed{\alpha = \frac{M_b}{L}}$$

$$\boxed{\beta = \frac{R}{L}}$$

$$\boxed{\gamma = \frac{\Gamma_0}{I}}$$

$$\boxed{\delta = \frac{M_b}{I}}$$

### Q10
> [!INDICATION]
> Dériver $H$ le long des trajectoires : $\frac{dH}{dt} = \frac{\partial H}{\partial\omega}\dot\omega + \frac{\partial H}{\partial i}\dot\imath$, et remplacer $\dot\omega$ et $\dot\imath$ par les équations de Q9. Quels coefficients faut-il pour que tout se compense ?

> [!INDICATION]
> Pour $\nabla H = 0$ : annuler $\partial H/\partial\omega$ et $\partial H/\partial i$ (attention aux deux racines en $i$). Comparer avec les points où $di/dt = d\omega/dt = 0$.

#### Solution
$H(\omega,i) = \dfrac{I}{2}\omega^2 + \dfrac{L}{2}i^2 - \dfrac{L\Gamma_0}{M_b}\ln\dfrac{i}{i_0} - \dfrac{IR}{M_b}\omega$. En dérivant et en injectant $\dot\imath/i = (M_b\omega - R)/L$ et $\dot\omega = (\Gamma_0 - M_b i^2)/I$, tous les termes se compensent deux à deux :

$$\boxed{\frac{dH}{dt} = 0}$$

**$H$ est une intégrale première** : elle reste constante au cours du mouvement, et les trajectoires dans le plan $(i,\omega)$ sont ses lignes de niveau. Elle joue le rôle d'une énergie (elle contient $\frac12 I\omega^2$ et $\frac12 Li^2$), mais ce n'est pas l'énergie du système, qui varie (couple moteur, effet Joule).

$\nabla H = 0$ : $\partial H/\partial\omega = I\omega - IR/M_b = 0$ et $\partial H/\partial i = Li - L\Gamma_0/(M_b i) = 0$, soit deux points symétriques :

$$\boxed{\omega^* = \frac{R}{M_b}}$$

$$\boxed{i^* = \pm\sqrt{\frac{\Gamma_0}{M_b}}}$$

Ce sont exactement les points d'équilibre du système ($di/dt = d\omega/dt = 0$) : les **régimes permanents de la dynamo** (champ géomagnétique constant). Le système et $H$ étant invariants par $i \to -i$, les deux équilibres ont même vitesse et des courants opposés : ce sont les **deux polarités possibles du champ** (normale et inversée).

> [!METHODE]
> Pour montrer qu'une fonction est conservée : dériver le long des trajectoires et substituer les équations du mouvement ; les points critiques d'une intégrale première sont les équilibres du système.

### Q11
> [!INDICATION]
> Reconnaître dans $H$ la même structure que $f(x,y) = \frac{x^2}{2} + \frac{y^2}{2} - \ln x - y$ de la figure 3 (changement d'échelle $x = i/i^*$, $y = \omega/\omega^*$). Étudier les points critiques de $f$ et la nature des courbes de niveau tracées.

> [!INDICATION]
> La nature du point critique (minimum de $f$) se lit sur la Hessienne ; les courbes de niveau fermées autour d'un minimum correspondent à des trajectoires périodiques. Que vaut $H$ quand $i \to 0^+$ ?

#### Solution
Avec $x = i/i^*$ et $y = \omega/\omega^*$ (où $i^* > 0$) :

$$H = \frac{L\Gamma_0}{M_b}\left(\frac{x^2}{2} - \ln x\right) + \frac{IR^2}{M_b^2}\left(\frac{y^2}{2} - y\right) + \text{cste}$$

À des facteurs d'échelle près sur chaque variable, c'est la structure de $f$ (proportionnalité exacte si $L\Gamma_0 M_b = IR^2$). $f$ admet un unique point critique $(1,1)$, minimum strict (Hessienne $\mathrm{diag}(2,1) > 0$), avec $f(1,1) = 0$ ; les courbes de niveau de la figure 3 ($c = 0{,}01$ à $0{,}9$) sont des **ovales fermés** autour de ce minimum. L'équilibre $(i^*, \omega^*)$ est donc un **centre** : **stable** (pas asymptotiquement), entouré de trajectoires fermées.

Sur la portion de plan de phase représentée ($i > 0$), $i$ et $\omega$ **oscillent périodiquement autour de $(i^*, \omega^*)$** : le modèle rend compte de **fluctuations périodiques du champ** autour d'une valeur moyenne. L'équilibre symétrique $(-i^*, \omega^*)$, hors de la figure, est de même nature par invariance $i \to -i$ : le champ de polarité inversée est lui aussi stable. Pas d'inversion : $H \to +\infty$ quand $i \to 0^+$, les trajectoires n'atteignent jamais $i = 0$ (le champ ne s'annule pas et ne change pas de signe).

> [!PIEGE]
> Un centre est stable mais pas asymptotiquement stable : pas d'amortissement dans ce modèle, les oscillations ne s'amortissent pas.

#### Compléments de cours — Partie I (dipôle, autodynamo)

**Champ dipolaire et déclinaison.** Pour un dipôle $\vec{M}$ aligné sur l'axe polaire, les composantes à la surface terrestre sont $B_r = \frac{\mu_0 M}{2\pi R_T^3}\cos\theta$ et $B_\theta = \frac{\mu_0 M}{4\pi R_T^3}\sin\theta$ : le champ horizontal vaut $B_h = \frac{\mu_0|M|}{4\pi R_T^3}\sin\theta$ et la verticale $B_r = 2B_h\cot\theta$, d'où $\tan D = B_r/B_h = 2\cot\theta = 2\tan\lambda$ (au signe près). Le champ est horizontal à l'équateur et vertical aux pôles, où il vaut le double.

**Conversion électromécanique (effet homopolaire).** Pour un courant radial $i$ allant de la périphérie au centre d'un disque en rotation dans un champ axial $B_z$, les forces de Laplace ont pour moment $\Gamma_L = i\int_0^b r B_z\,dr$. La conservation de la puissance, $e\,i = -\Gamma_L\omega$ (f.é.m. orientée dans le sens de $i$), donne alors $e = -\omega\int_0^b r B_z\,dr$ sans autre calcul. On peut le vérifier avec le champ électromoteur $\vec{v}\wedge\vec{B}$ (hors programme), dont la circulation de la périphérie au centre redonne cette expression.

**Intégrale première et portrait de phase.** Pour un système autonome à deux variables, une fonction $H$ constante le long des trajectoires ($dH/dt = 0$) est une intégrale première ; ses points critiques sont les équilibres. Si $H$ y admet un minimum strict, l'équilibre est un centre (trajectoires fermées autour, oscillations périodiques) ; s'il présente un col (point selle), les lignes de niveau qui y passent sont des séparatrices. Ici, le terme en $-\ln i$ rend $H \to +\infty$ quand $i \to 0^+$ : la trajectoire reste confinée à $i > 0$, le champ ne peut pas s'inverser dans ce modèle.

## Partie II — La glace de la banquise

Cette partie enchaîne mécanique du traîneau (II.A) et croissance thermique de la banquise (II.B). **Rappel de cours** : loi de Coulomb du frottement solide (statique : $|T| \leq \mu_s N$ ; dynamique : $|T| = \mu_d N$ opposé au glissement) ; théorème de la puissance cinétique / PFD en projection ; loi de Fourier $\Phi = -\lambda S\,\partial T/\partial z$ ; équation de la diffusion $\rho c\,\partial T/\partial t = \lambda\partial^2 T/\partial z^2$ (diffusivité $D = \lambda/(\rho c)$) ; analogie électro-thermique ($T \leftrightarrow$ potentiel, $\Phi \leftrightarrow$ courant, $R_{\text{th}} = e/(\lambda S)$ pour une couche, $R_{\text{th}} = 1/(hS)$ pour une interface de Newton).

**II.A — Un traîneau sur la glace**

### Q12
> [!INDICATION]
> Appliquer le principe fondamental de la dynamique à un élément de corde de masse négligeable : la résultante des forces est nulle. Que deviennent les deux tensions aux extrémités de l'élément ? Pour leur direction, écrire le théorème du moment cinétique en une extrémité.

#### Solution
Soit un élément de corde entre deux points voisins $P_1$ et $P_2$, de poids négligeable, soumis aux seules tensions $\vec{T}_1$ et $\vec{T}_2$ exercées par les parties voisines. Sa masse étant nulle, sa quantité de mouvement et son moment cinétique le sont aussi :

- principe fondamental de la dynamique : $\vec{T}_1 + \vec{T}_2 = \vec{0}$, les deux tensions sont opposées et **de même norme** : la tension se transmet intégralement ;
- théorème du moment cinétique en $P_1$ : $\overrightarrow{P_1P_2}\wedge\vec{T}_2 = \vec{0}$, donc $\vec{T}_2$ (et $\vec{T}_1 = -\vec{T}_2$) est **colinéaire à $\overrightarrow{P_1P_2}$**, c'est-à-dire à la corde.

### Q13
> [!INDICATION]
> Bilan des forces sur le traîneau en projection sur la direction de la pente : poids, réaction normale $N = Mg\cos\alpha$, frottement $\mu_d N$, traction $F$. Comparer à l'équation horizontale $M\,dv/dt = F - \mu_d Mg$ et faire apparaître une expression de la forme $F - \mu'_d Mg$.

#### Solution
$$M\frac{dv}{dt} = F - Mg\sin\alpha - \mu_d Mg\cos\alpha$$

À l'horizontale, $M\,dv/dt = F - \mu_d Mg$. Les deux équations ont la même forme, $M\,dv/dt = F - \mu'_d Mg$, avec :

$$\boxed{\mu'_d = \mu_d\cos\alpha + \sin\alpha}$$

soit, pour une faible pente ($\cos\alpha \simeq 1$, $\sin\alpha \simeq \alpha$), $\mu'_d \simeq \mu_d + \alpha$. Rapporté à la réaction réelle $N = Mg\cos\alpha$, le frottement effectif s'écrit aussi $(\mu_d + \tan\alpha)N$ : même résultat au premier ordre en $\alpha$.

### Q14
> [!INDICATION]
> Condition de démarrage : la traction doit dépasser le frottement statique maximal $\mu_s Mg$ (trajet horizontal, $\alpha = 0$). Application numérique avec $M = 5{,}0\times10^{2}$ kg, $\mu_s = 8{,}0\times10^{-2}$, $g_0 = 9{,}8$ m·s⁻².

#### Solution
$$F_0 > \mu_s Mg$$

$$\boxed{F_{0,\min} = \mu_s Mg = 8{,}0\times10^{-2}\times5{,}0\times10^{2}\times9{,}8 \approx 3{,}9\times10^{2}\ \text{N}}$$

### Q15
> [!INDICATION]
> Écrire l'équation du mouvement horizontal $M\,dv/dt = F_0 - \beta v - \mu_d Mg$ ; en déduire le régime permanent $v_0$ et la solution $v(t)$ partant de 0 (premier ordre). La condition « à 5 % près à $t_1$ » se traduit par $v(t_1) = 0{,}95\,v_0$, soit $e^{-\beta t_1/M} = 0{,}05$ — penser à $\ln 20 \simeq 3{,}0$.

#### Solution
Régime permanent : $F_0 = \beta v_0 + \mu_d Mg$. Solution : $v(t) = v_0(1 - e^{-\beta t/M})$. Avec $v(t_1) = 0{,}95\,v_0$ : $\beta t_1/M = \ln 20$ :

$$\boxed{\beta = \frac{M\ln 20}{t_1} = \frac{5{,}0\times10^{2}\times3{,}0}{5} = 3{,}0\times10^{2}\ \text{kg·s}^{-1}}$$

$$\boxed{F_0 = \beta v_0 + \mu_d Mg = 3{,}0\times10^{2}\times3 + 5{,}0\times10^{-2}\times5{,}0\times10^{2}\times9{,}8 \approx 1{,}1\times10^{3}\ \text{N}}$$

> [!PIEGE]
> « Atteinte à 5 % près » signifie $v(t_1) = 0{,}95\,v_0$ : c'est l'écart à $v_0$ qui vaut 5 %. D'où $e^{-\beta t_1/M} = 0{,}05 = 1/20$ et le $\ln 20$ des données. Écrire $e^{-\beta t_1/M} = 0{,}95$ donnerait un $\beta$ environ soixante fois trop petit.

### Q16
> [!INDICATION]
> En courbe à vitesse constante, projeter le bilan des forces sur la tangente (frottement $\mu_d Mg$ à plat, $N = Mg$) et sur la normale (force centripète $Mv_0^2/R$). La tension de la corde est la traction transmise (Q12).

#### Solution
Tangentiel : $T\cos\theta = \mu_d Mg$ ; normal : $T\sin\theta = \dfrac{Mv_0^2}{R}$. D'où :

$$\boxed{\tan\theta = \frac{v_0^2}{\mu_d g R}}$$

$$\boxed{T = \sqrt{(\mu_d Mg)^2 + \left(\frac{Mv_0^2}{R}\right)^2}}$$

En courbe, $T$ dépasse la valeur en ligne droite $F_0 - \beta v_0 = \mu_d Mg$ : les chiens doivent tirer plus fort pour maintenir $v_0$.

> [!METHODE]
> Mouvement circulaire uniforme : deux projections indépendantes — la composante tangentielle de la traction équilibre le frottement (vitesse constante), la composante normale fournit la résultante centripète.

**II.B — Croissance hivernale de l'épaisseur de glace**

### Q17
> [!INDICATION]
> Bilan thermique d'une tranche de glace d'épaisseur $\delta z$ (masse $\rho_g S\,\delta z$) : variation d'énergie interne = flux entrant moins flux sortant, avec le flux de Fourier $\Phi = -\lambda_g S\,\partial T_g/\partial z$. Faire un développement limité à l'ordre 1 en $\delta z$.

#### Solution
$$\rho_g c_g S\,\delta z\,\frac{\partial T_g}{\partial t} = \Phi(z,t) - \Phi(z+\delta z,t) = -\frac{\partial\Phi}{\partial z}\,\delta z$$

$$\boxed{\rho_g c_g\,\frac{\partial T_g}{\partial t} = \lambda_g\,\frac{\partial^2 T_g}{\partial z^2}}$$

Équation de la **diffusion thermique**, de diffusivité $D_g = \lambda_g/(\rho_g c_g)$.

### Q18
> [!INDICATION]
> Ordre de grandeur du temps de diffusion sur $\Delta z$ : poser $\partial T/\partial t \sim T/\Delta t$ et $\partial^2 T/\partial z^2 \sim T/(\Delta z)^2$ dans l'équation de Q17. Comparer ensuite le temps de diffusion à travers $z_g$ au temps de croissance $z_g/v_g$.

#### Solution
$$\boxed{\Delta t \sim \frac{(\Delta z)^2}{D_g} = \frac{\rho_g c_g(\Delta z)^2}{\lambda_g}}$$

Pour que $T_g$ ne dépende pratiquement plus du temps, il faut attendre quelques fois la durée de diffusion sur toute l'épaisseur, $\tau_d = \rho_g c_g z_g^2/\lambda_g = z_g^2/D_g$ : le régime transitoire est alors éteint. Le profil reste ensuite quasi statique si l'épaisseur varie peu pendant $\tau_d$, soit $\tau_d \ll z_g/v_g$, c'est-à-dire :

$$\boxed{v_g \ll \frac{D_g}{z_g}}$$

« Assez lentes » = croissance telle que $v_g z_g/D_g \ll 1$ : la diffusion est quasi instantanée à l'échelle de la variation d'épaisseur.

### Q19
> [!INDICATION]
> Définition d'une résistance thermique de conduction : $R_{\text{th}} = \Delta T/\Phi$ avec $\Phi = \lambda S\,\Delta T/e$. Appliquer à la couche de glace (épaisseur $z_g$) et à la couche d'eau (épaisseur $e$).

#### Solution
En régime stationnaire (ou quasi statique), le flux $\Phi$ est uniforme dans chaque couche et le profil de température y est affine. La résistance thermique est définie par $R_{th} = \Delta T/\Phi$, où $\Delta T$ est l'écart de température entre les deux faces. La loi de Fourier donne $\Phi = \lambda S\,\Delta T/\ell$ pour une couche d'épaisseur $\ell$, d'où :

$$\boxed{R_g = \frac{z_g}{\lambda_g S}}$$

$$\boxed{R_e = \frac{e}{\lambda_e S}}$$

### Q20
> [!INDICATION]
> Loi de Newton : puissance par unité d'aire $|P_u| = h|T_s - T_2|$ ; pour l'aire $S$, $|\Phi| = hS\,|T_s - T_2|$, d'où $R_i = |T_s - T_2|/|\Phi|$.

#### Solution
$$\boxed{R_i = \frac{1}{hS}}$$

### Q21
> [!INDICATION]
> Quand la glace croît de $dz_g$, quelle masse d'eau gèle ? Quelle chaleur latente est libérée, et quel flux (puissance) cela représente-t-il par unité de temps ? C'est le « courant » du générateur du schéma équivalent.

> [!INDICATION]
> Faire le bilan d'énergie de l'interface eau-glace pendant $dt$ : ce qu'elle reçoit de l'eau, ce que libère la solidification, ce qui repart à travers la glace. Quelle loi de l'électricité ce bilan traduit-il ?

#### Solution
Analogie électrique (températures ↔ potentiels, flux ↔ courants) : en régime quasi permanent, chaque couche est une résistance (Q19-Q20) traversée par un flux uniforme.

- L'eau refroidie conduit vers le haut, de $T_1$ à $T_0$, le flux $\Phi_e = (T_1 - T_0)/R_e$.
- La glace puis l'interface, en série de $T_0$ à $T_2$, évacuent le flux $\Phi_g = (T_0 - T_2)/(R_g + R_i)$.
- La base de la glace, siège du changement d'état, est à la température imposée $T_0 = 0$ °C : c'est le rôle du dipôle D (« potentiel » fixé sans appel de courant).

Pendant $dt$, la masse $dm = \rho_g S\,dz_g$ d'eau se solidifie et libère $l_f\,dm$. L'interface, sans épaisseur, ne stocke rien : le flux qui repart à travers la glace est la somme du flux reçu de l'eau et de la puissance libérée :

$$\Phi_g = \Phi_e + \Phi$$

C'est la loi des nœuds au nœud $T_0$ de la figure 6, avec pour « courant » du générateur :

$$\boxed{\Phi = \rho_g l_f S\,v_g}$$

avec $v_g = dz_g/dt$.

### Q22
> [!INDICATION]
> Écrire la loi des nœuds de Q21 avec les résistances de Q19-Q20 : c'est l'équation différentielle générale. Que signifie l'hypothèse $e/\lambda_e \gg z_g/\lambda_g + 1/h$ pour le flux venu de l'eau ?

> [!INDICATION]
> Séparer les variables, intégrer avec $z_g(0) = 0$, puis identifier avec la forme demandée $\tau_g[\ell_g z_g + z_g^2] = \ell_g^2 t$ : $\ell_g$ doit être une longueur et $\tau_g$ une durée.

#### Solution
Loi des nœuds (Q21), divisée par $S$ :

$$\rho_g l_f\,\frac{dz_g}{dt} = \frac{T_0 - T_2}{\dfrac{z_g}{\lambda_g} + \dfrac{1}{h}} - \frac{\lambda_e\,(T_1 - T_0)}{e}$$

L'hypothèse $e/\lambda_e \gg z_g/\lambda_g + 1/h$ s'écrit $R_e \gg R_g + R_i$ : la couche d'eau refroidie oppose une forte résistance thermique et ne transmet qu'un flux négligeable devant celui qu'évacuent la glace et l'interface. De plus, $T_1 - T_0 = 4$ K est dix fois plus petit que $T_0 - T_2 = 40$ K. On néglige donc le terme dû à l'eau :

$$\boxed{\frac{dz_g}{dt} = \frac{\lambda_g h(T_0-T_2)}{\rho_g l_f(\lambda_g + h z_g)}}$$

Intégration avec $z_g(0) = 0$ :

$$\lambda_g z_g + \frac{h}{2}z_g^2 = \frac{\lambda_g h(T_0-T_2)}{\rho_g l_f}\,t$$

soit :

$$z_g^2 + \frac{2\lambda_g}{h}\,z_g = \frac{2\lambda_g(T_0-T_2)}{\rho_g l_f}\,t$$

La forme demandée, $\tau_g\left[\ell_g z_g + z_g^2\right] = \ell_g^2\,t$, s'écrit $z_g^2 + \ell_g z_g = (\ell_g^2/\tau_g)\,t$. Par identification :

$$\boxed{\ell_g = \frac{2\lambda_g}{h}}$$

$$\boxed{\tau_g = \frac{2\rho_g l_f\,\lambda_g}{h^2(T_0-T_2)}}$$

$\ell_g$ est une longueur (épaisseur pour laquelle $R_g = 2R_i$), $\tau_g$ une durée (voir Q23).

> [!PIEGE]
> L'hypothèse porte sur les résistances : $e/\lambda_e$ grand signifie une couche d'eau **mauvaise** conductrice. Si elle conduisait très bien, le flux venu de l'eau à 4 °C empêcherait la glace de croître. Vérifier aussi les dimensions de $\ell_g$ et $\tau_g$ après identification.

> [!METHODE]
> Analogie électro-thermique : températures = potentiels, flux de chaleur = courant, $R_{\text{th}}$ en série s'ajoutent ; le changement de phase à l'interface se modélise par un générateur de courant $\Phi = \rho_g l_f S v_g$.

### Q23
> [!INDICATION]
> Résoudre l'équation du second degré en $z_g$ (racine positive) ; discuter les deux limites $t \ll \tau_g$ (glace mince, $z_g \ll \ell_g$) et $t \gg \tau_g$ (glace épaisse). Laquelle des deux résistances $R_g$ et $R_i$ l'emporte dans chaque cas ?

#### Solution
$$\boxed{z_g(t) = -\frac{\lambda_g}{h} + \sqrt{\left(\frac{\lambda_g}{h}\right)^2 + \frac{2\lambda_g(T_0-T_2)}{\rho_g l_f}\,t}}$$

soit, avec les grandeurs de Q22 :

$$z_g(t) = \frac{\ell_g}{2}\left(\sqrt{1 + \frac{4t}{\tau_g}} - 1\right)$$

Deux régimes successifs, séparés par la durée $\tau_g$ :

- **début** ($t \ll \tau_g$, glace mince) — croissance **linéaire**. La glace oppose peu de résistance : $R_g \ll R_i$, c'est l'échange à l'interface air-glace (loi de Newton) qui limite. Le flux évacué, $h(T_0 - T_2)$ par unité de surface, est constant, donc la vitesse de croissance aussi :

$$\boxed{z_g \simeq \frac{h(T_0-T_2)}{\rho_g l_f}\,t}$$

- **ensuite** ($t \gg \tau_g$, glace épaisse) — croissance **en racine carrée** du temps (loi de Stefan). La conduction dans la glace limite désormais : $R_g \gg R_i$. Plus la glace est épaisse, plus elle isole et plus sa croissance ralentit :

$$\boxed{z_g \simeq \sqrt{\frac{2\lambda_g(T_0-T_2)}{\rho_g l_f}\,t}}$$

Ces deux lois s'écrivent $z_g \simeq \ell_g t/\tau_g$ et $z_g \simeq \ell_g\sqrt{t/\tau_g}$ ; elles se coupent au point $(\tau_g, \ell_g)$.

Allure : la courbe part de l'origine avec la pente finie $h(T_0-T_2)/(\rho_g l_f)$ ; la droite du premier régime est sa tangente à l'origine. Elle est concave (sa pente décroît), reste sous cette tangente et rejoint une branche en $\sqrt{t}$, sans asymptote oblique : la vitesse de croissance tend vers zéro.

Remarque : la croissance sans fin vient de ce que l'on a négligé le flux venu de l'eau. Ce flux impose en réalité une épaisseur limite, pour laquelle la solidification cesse ($\Phi = 0$) et vers laquelle tend l'épaisseur ; d'après l'hypothèse de Q22, elle est très supérieure aux épaisseurs étudiées ici.

> [!PIEGE]
> L'ordre des régimes se lit sur l'équation de Q22 : en $z_g = 0$, $dz_g/dt$ est fini (pas de tangente verticale). C'est quand la glace s'épaissit que sa résistance $R_g$, proportionnelle à $z_g$, freine la croissance.

#### Compléments de cours — Partie II (traîneau, croissance de la glace)

**Frottement de Coulomb et traîneau.** Statique : le solide ne démarre que si la traction dépasse $\mu_s N$ (d'où $F_{0,\min} = \mu_s Mg$ à l'horizontale). Dynamique : le frottement vaut $\mu_d N$, opposé au mouvement. Sur une pente d'angle $\alpha$, la force qui s'oppose à la montée vaut $Mg\sin\alpha + \mu_d Mg\cos\alpha = (\mu_d\cos\alpha + \sin\alpha)Mg$. D'où le coefficient effectif $\mu'_d = \mu_d\cos\alpha + \sin\alpha$, voisin de $\mu_d + \alpha$ pour une faible pente. La force de traction des chiens $F = F_0 - \beta v$ (linéaire en la vitesse) conduit à une équation du premier ordre $M\dot v = F_0 - \beta v - \mu_d Mg$, de solution $v(t) = v_0(1-e^{-t/\tau})$ avec $\tau = M/\beta$ et $v_0 = (F_0-\mu_d Mg)/\beta$ ; « à 5 % près à $t_1$ » s'écrit $e^{-t_1/\tau} = 0{,}05$. En virage circulaire à vitesse constante, la traction se décompose en composante tangentielle (équilibre du frottement) et normale (force centripète $Mv_0^2/R$).

**Diffusion thermique et régime quasi statique.** L'équation de la diffusion $\rho c\,\partial_t T = \lambda\partial_z^2 T$ donne l'ordre de grandeur du temps de diffusion sur $\Delta z$ : $\Delta t \sim (\Delta z)^2/D$ avec $D = \lambda/(\rho c)$. Le profil est quasi statique quand ce temps est négligeable devant le temps caractéristique de l'évolution imposée (ici la croissance $z_g/v_g$). En quasi statique, le profil est linéaire dans chaque couche et tout se calcule avec des résistances thermiques en série : $R_{\text{cond}} = e/(\lambda S)$, $R_{\text{Newton}} = 1/(hS)$.

**Croissance d'une couche de glace (problème de Stefan avec échange de surface).** À l'interface eau-glace, à $T_0 = 0$ °C, la solidification d'une masse $\rho_g S\,dz_g$ libère l'enthalpie $l_f\rho_g S\,dz_g$. C'est le générateur de courant $\Phi = \rho_g l_f S v_g$ du schéma équivalent. L'interface ne stockant rien, la glace et l'interface air-glace, en série ($R_g + R_i$), évacuent ce flux augmenté du flux venu de l'eau : $\Phi_g = \Phi_e + \Phi$. Si ce dernier est négligeable ($R_e \gg R_g + R_i$), $\rho_g l_f S\,dz_g/dt = (T_0-T_2)/(R_g + R_i)$. Cette équation s'intègre en $z_g^2 + \frac{2\lambda_g}{h}z_g = \frac{2\lambda_g(T_0-T_2)}{\rho_g l_f}t$. Deux régimes : $z_g \propto t$ au début (glace mince, l'échange de surface limite) puis $z_g \propto \sqrt{t}$ (loi de Stefan : glace épaisse, la conduction limite).

## Bilan

**Méthodes à retenir** :

- **Dipôle magnétique** : énergie $E_p = -\vec{m}\cdot\vec{B}$ et couple $\vec{m}\wedge\vec{B}$ ; stabilité = minimum d'énergie (Q1) ; oscillateur harmonique pour mesurer une composante de champ, $B_h = 4\pi^2 I/(m\tau_{osc}^2)$ (Q2) ; champ dipolaire en coordonnées sphériques, signe de $M_0$ par la direction au nord, champ double aux pôles (Q3–Q4) ; déclinaison $\tan D = -2\tan\lambda$ (Q5).
- **Autodynamo** : champ axial des spires, $M_a > M_b > 0$, $L = 2\pi N M_a$ (Q6) ; force de Laplace radiale → couple $\Gamma_L = -M_b i^2$ (Q7) ; conservation de la puissance → f.é.m. $e = M_b i\omega$ (Q8) ; équations couplées $di/dt = i(\alpha\omega-\beta)$, $d\omega/dt = \gamma - \delta i^2$ (Q9) ; intégrale première $H$ (Q10) dont les points critiques sont les équilibres $(\pm\sqrt{\Gamma_0/M_b}, R/M_b)$, les deux polarités du champ ; portrait de phase : centres stables, oscillations périodiques sans inversion (Q11).
- **Traîneau** : corde = tension transmise intégralement et colinéairement (Q12) ; pente $\mu'_d = \mu_d\cos\alpha + \sin\alpha \simeq \mu_d + \alpha$ (Q13) ; démarrage $F_{0,\min} = \mu_s Mg \approx 3{,}9\times10^2$ N (Q14) ; premier ordre : $\beta = M\ln20/t_1 = 3{,}0\times10^2$ kg·s⁻¹, $F_0 \approx 1{,}1\times10^3$ N (Q15) ; virage : $\tan\theta = v_0^2/(\mu_d g R)$, $T = \sqrt{(\mu_d Mg)^2 + (Mv_0^2/R)^2}$ (Q16).
- **Croissance de la glace** : diffusion $\rho_g c_g\partial_t T_g = \lambda_g\partial_z^2 T_g$ (Q17), quasi statique si $v_g \ll D_g/z_g$ (Q18) ; $R_g = z_g/(\lambda_g S)$, $R_e = e/(\lambda_e S)$, $R_i = 1/(hS)$ (Q19–Q20) ; $\Phi = \rho_g l_f S v_g$ et loi des nœuds $\Phi_g = \Phi_e + \Phi$ (Q21) ; flux de l'eau négligé, loi $\tau_g(\ell_g z_g + z_g^2) = \ell_g^2 t$ avec $\ell_g = 2\lambda_g/h$ et $\tau_g = 2\rho_g l_f\lambda_g/(h^2(T_0-T_2))$ (Q22) ; régime linéaire puis régime de Stefan en $\sqrt{t}$ (Q23).

**Pré-requis à revoir** : champ et énergie d'un dipôle magnétique, coordonnées sphériques ; forces de Laplace et conversion électromécanique (effet homopolaire) ; équations différentielles couplées, intégrales premières, stabilité des équilibres ; frottement de Coulomb, mouvement circulaire ; loi de Fourier, équation de la diffusion, résistances thermiques, analogie électro-thermique, changement de phase.

**Questions classiques transposables** : Q2 (mesure d'un champ par oscillateur), Q5 (déclinaison magnétique), Q7–Q9 (couplage électromécanique d'un moteur/générateur homopolaire), Q10–Q11 (intégrale première et portrait de phase), Q13–Q16 (frottement et virage d'un traîneau), Q17–Q18 (diffusion et critère quasi statique), Q22–Q23 (problème de Stefan avec résistance de surface).

**Limites** : les figures de l'énoncé sont des schémas décrits par le texte (boussole, autodynamo, trajectoire, banquise, circuit équivalent, coordonnées sphériques) ; toutes les réponses sont déduites du texte et des formules de l'énoncé, aucune valeur de figure n'a été inventée.
