# Mines-Ponts PC — Physique 1 2021 · Corrigé guidé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | mistral-large-4 | high · vitesse non renseignée | non renseignée | — |
| Révision | Claude Fable 5.2 | max · standard | 18/12/2026 | [voir le diff](https://github.com/knoel99/corriges-concours/commit/06965893a8cbc5a73c13ffbad0e873bf131375a2#diff-1de18ffa4de726cc682ceed373c01e9165a43fa0522b11c2f049ac389c662826) |

## Présentation du sujet

Première épreuve de physique du concours Mines-Ponts, filière PC, session 2021 : **durée 3 h, calculatrice et tout dispositif électronique interdits**, énoncé de 6 pages et **24 questions** en quatre parties relativement indépendantes. Le fil conducteur est historique : les expériences de **Jean Perrin** (1907–1909) sur les grains de gomme-gutte, qui ont décidé de la « controverse atomiste » en mesurant la constante de Boltzmann $k_B$ par deux voies indépendantes.

**Découpage et notions mobilisées** :

- **Partie I — Équilibre vertical d'un gaz (Q1–Q7)** : gaz parfait, loi barométrique, équation différentielle du premier ordre, facteur de Boltzmann. Notions : équation d'état $PV=nRT$, statique des fluides, énergie potentielle de pesanteur.
- **Partie II — Sédimentation d'une émulsion (Q8–Q14)** : chute de Stokes (poids, poussée d'Archimède, frottement visqueux $-\alpha\vec v$), vitesse limite, loi de Fick, profil exponentiel, relation d'Einstein $D = k_BT_0/(6\pi\eta R_b)$, première mesure de $k_B$. Notions : PFD, équation différentielle linéaire du premier ordre, conservation du nombre de particules.
- **Partie III — Modèle de Langevin du mouvement brownien (Q15–Q20)** : équation de Langevin avec force aléatoire, hypothèse ergodique, équipartition de l'énergie, marche aléatoire et $\langle x^2\rangle \propto t$, seconde mesure de $k_B$. Notions : moyennes temporelles, dérivation de produits, régime transitoire et régime permanent.
- **Partie IV — Microscope (Q21–Q24)** : lentilles minces en conditions de Gauss, formules de Newton, réglage pour une image finale à l'infini, puissance intrinsèque. Notions : stigmatisme/aplanétisme approchés, grandissement transversal, seuil angulaire de l'œil.

**Difficulté et gestion du temps** : 3 h pour 24 questions, soit environ 7 minutes par question — les parties sont relativement indépendantes. Questions rapides et sûres : Q1–Q5 (calculs directs), Q8–Q12 (formules de cours), Q15–Q19 (dérivées guidées par l'énoncé), Q21, Q23–Q24. Les questions Q13, Q14, Q20 s'appuient sur les figures 1 et 2 de l'énoncé (comptages de Perrin) : méthode de lecture graphique à préparer. **Questions à ne pas manquer** : Q5 ($H$), Q9 (vitesse limite), Q10–Q11 ($H_b$ et relation d'Einstein), Q18–Q19 (Langevin), Q24 (puissance du microscope).

Les résultats numériques sont arrondis à un chiffre significatif, comme demandé. Les calculs intermédiaires conservent les chiffres utiles.

## Partie I — Équilibre vertical d'un gaz à la température ambiante

Cette partie établit la loi barométrique : un gaz parfait à température uniforme soumis à la pesanteur a une pression qui décroît exponentiellement avec l'altitude. **Rappels de cours** : équation d'état du gaz parfait $PV = nRT$ (avec $R = N_Ak_B$) ; loi de la statique des fluides $dP/dz = -\rho g$ pour un fluide au repos dans le champ de pesanteur ; énergie potentielle de pesanteur $E_p = mgz$ ; une équation du premier ordre à coefficients constants $y' + ay = 0$ a pour solution $y(z) = y(0)e^{-az}$.

### Q1
> [!INDICATION]
> Choisir des conditions usuelles ($T_0$, $P_0$) et utiliser l'équation d'état pour exprimer le volume molaire $V_m$.

> [!INDICATION]
> Combien de molécules y a-t-il dans une mole ? Comparer le volume cumulé des sphères correspondantes au volume molaire.

#### Solution
Prenons $T_0 = 293\ \mathrm{K}$ (20 °C) et $P_0 = 1{,}0\times10^5\ \mathrm{Pa}$ (1 bar). Le volume molaire vaut :

$$V_m = \frac{RT_0}{P_0} = \frac{8{,}3\times293}{1{,}0\times10^5} \approx 2\times10^{-2}\ \mathrm{m^3\,mol^{-1}}$$

Le récipient de volume $V$ contient $n = P_0V/(RT_0)$ moles, soit $nN_A$ molécules. Avec $R_m \approx 10^{-10}\ \mathrm{m}$ (100 pm), le volume cumulé des sphères moléculaires vaut $nN_A\frac{4}{3}\pi R_m^3$, d'où :

$$\boxed{\frac{V_{\text{sphères}}}{V} = \frac{N_A\,\frac{4}{3}\pi R_m^3}{V_m} \approx 1\times10^{-4}}$$

Le rapport ne dépend pas de $V$ : les molécules occupent environ un dix-millième du volume du récipient.

### Q2
> [!INDICATION]
> Que suppose le modèle du gaz parfait sur le volume propre des particules et sur leurs interactions ?

> [!INDICATION]
> Comparer la fraction volumique de Q1 à l'unité, puis la distance typique entre molécules à leur diamètre.

#### Solution
Un **gaz parfait** est un ensemble de particules ponctuelles sans interaction mutuelle à distance ; les seules interactions sont des chocs, supposés élastiques, entre particules et sur les parois. Son équation d'état est $PV = nRT$. La fraction volumique de Q1 vaut $10^{-4} \ll 1$. La distance typique entre molécules $(V_m/N_A)^{1/3} \approx 3\ \mathrm{nm}$ est grande devant le diamètre moléculaire $2R_m \approx 0{,}2\ \mathrm{nm}$. Le faible encombrement justifie l'approximation ponctuelle. Dans ce gaz très dilué, l'approximation de gaz parfait est raisonnable si les interactions sont de courte portée devant cette distance.

### Q3
> [!INDICATION]
> Écrire l'énergie cinétique d'une molécule de masse $m_m = M/N_A$ et son énergie potentielle de pesanteur à l'altitude $z$.

> [!INDICATION]
> Comparer la variation de $E_{pm}$ sur la hauteur du récipient à l'énergie thermique $k_BT_0$ : laquelle domine ?

#### Solution
Pour une molécule de masse $m_m = M/N_A = 5\times10^{-26}\ \mathrm{kg}$ :

$$E_{cm} = \frac{1}{2}m_m v^2$$

$$E_{pm}(z) = m_m g z$$

Pour une hauteur $h = 3\ \mathrm{m}$, la variation d'énergie potentielle vaut $m_mgh \approx 1\times10^{-24}\ \mathrm{J}$, à comparer à l'énergie d'agitation thermique $k_BT_0 \approx 4\times10^{-21}\ \mathrm{J}$ (énergie cinétique moyenne de translation $\frac{3}{2}k_BT_0 \approx 6\times10^{-21}\ \mathrm{J}$). **L'agitation thermique domine de trois à quatre ordres de grandeur** : à température ambiante, le poids ne peut pas regrouper les molécules au fond du récipient. Elles restent réparties dans tout le volume.

### Q4
> [!INDICATION]
> En équilibre thermodynamique local, appliquer l'équation d'état au gaz : exprimer $\rho(z)$ en fonction de $P(z)$.

> [!INDICATION]
> Faire le bilan des forces verticales sur une tranche $[z, z+dz]$ de section $S$ et passer à la limite $dz \to 0$.

#### Solution
À l'équilibre thermodynamique local, l'équation d'état s'écrit localement :

$$\rho(z) = \frac{MP(z)}{RT_0}$$

La température $T_0$ étant uniforme, $\rho$ est proportionnelle à $P$ : comme la pression dépend de $z$, la masse volumique en dépend aussi.

Bilan des forces verticales sur la tranche de gaz entre $z$ et $z+dz$, de section $S$ :

$$P(z)S - P(z+dz)S - \rho(z)gS\,dz = 0$$

d'où la loi de la statique des fluides $dP/dz = -\rho g$, soit :

$$\boxed{\frac{dP}{dz} + \frac{Mg}{RT_0}P = 0}$$

> [!METHODE]
> Loi de la statique des fluides : sur une tranche d'épaisseur $dz$, la différence des forces de pression équilibre le poids — toujours écrire le bilan avec des aires et passer à la limite.

### Q5
> [!INDICATION]
> Intégrer l'équation différentielle de Q4 avec $P(0) = P_0$ : reconnaître la fonction $A(z) = \exp(-z/H)$.

> [!INDICATION]
> Comparer la chute de pression sur la hauteur du récipient à la résolution d'un manomètre usuel. Refaire le calcul pour un liquide incompressible.

#### Solution
L'intégration avec $P(0) = P_0$ donne :

$$\boxed{\frac{P(z)}{P_0} = A(z) = \exp\!\left(-\frac{z}{H}\right)}$$

avec :

$$H = \frac{RT_0}{Mg} = \frac{k_BT_0}{m_m g}$$

$$H = \frac{1{,}4\times10^{-23}\times293}{5{,}0\times10^{-26}\times9{,}8} \approx 8{,}4\times10^{3}\ \mathrm{m} \approx 8\ \mathrm{km}$$

Sur $h = 3\ \mathrm{m}$, la chute relative de pression vaut $1-e^{-h/H} \simeq h/H \approx 4\times10^{-4}$. La chute de pression $\Delta P \approx 4\times10^{1}\ \mathrm{Pa}$ est **indétectable avec un manomètre usuel** gradué, par exemple, au millibar près ($10^2\ \mathrm{Pa}$). Dans l'eau liquide (quasi incompressible), $\Delta P = \mu_e gh \approx 3\times10^{4}\ \mathrm{Pa} \approx 0{,}3\ \mathrm{bar}$ sur la même hauteur est **tout à fait détectable**.

> [!PIEGE]
> Ne pas confondre gaz (compressible : $H \sim 8\ \mathrm{km}$, variation négligeable sur quelques mètres) et liquide (incompressible : $\Delta P = \mu g h$ significatif). C'est le poids de la colonne qui compte.

### Q6
> [!INDICATION]
> Identifier $z/H$ à $E(z)/(k_BT_0)$ : quelle énergie potentielle varie linéairement avec $z$ ?

> [!INDICATION]
> Comparer les populations de deux tranches de même volume. Que se passe-t-il lorsque l'écart d'énergie entre les deux altitudes dépasse largement l'énergie thermique ?

#### Solution
Puisque $A(z) = \exp(-z/H)$, on peut écrire :

$$A(z) = \exp\!\left(-\frac{E(z)}{k_BT_0}\right)$$

ce qui identifie :

$$\boxed{E(z) = m_m g z}$$

$E(z)$ est **l'énergie potentielle de pesanteur d'une molécule à l'altitude $z$** (origine en $z = 0$). À température fixée, la densité moléculaire est proportionnelle à la pression. D'après la **loi de Boltzmann**, le rapport des populations de deux tranches minces de même volume est donc $\exp(-\Delta E/(k_BT_0))$. Plus le coût énergétique de l'élévation est grand devant $k_BT_0$, plus la couche haute est dépeuplée.

### Q7
> [!INDICATION]
> Appliquer l'équation d'état à une tranche de gaz à l'altitude $z$, puis utiliser Q5.

#### Solution
Dans un volume élémentaire $dV$ à l'altitude $z$, la quantité de matière $dn$ vérifie $P(z)\,dV = RT_0\,dn$. Ainsi $c_g(z) = dn/dV = P(z)/(RT_0)$. D'après Q5,

$$\boxed{c_g(z) = c_{g0}A(z)}$$

$$c_{g0} = \frac{P_0}{RT_0} = \frac{1{,}0\times10^5}{8{,}3\times293} \approx 4\times10^{1}\ \mathrm{mol\,m^{-3}}$$

## Partie II — Étude d'un équilibre de sédimentation

Cette partie modélise la répartition verticale des grains de gomme-gutte lâchés dans l'eau sucrée : chute freinée par Stokes, puis équilibre entre convection descendante et diffusion remontante. **Rappels de cours** : poussée d'Archimède (force opposée au poids du fluide déplacé, de norme $\mu_e V_b g$) ; force de Stokes sur une sphère de rayon $R_b$ en mouvement lent dans un fluide de viscosité $\eta$ : $\vec f = -6\pi\eta R_b\vec v = -\alpha\vec v$ ; loi de Fick $\vec j_n = -D\,\overrightarrow{\mathrm{grad}}\,c$ ; en régime permanent sans source, le flux total se conserve d'une section à l'autre.

Pour résoudre $y' + ay = b$ avec $a\ne 0$ et $b$ constants, on ajoute à une solution particulière constante la solution générale de l'équation homogène.

### Q8
> [!INDICATION]
> Distinguer l'action de la Terre et les deux actions du liquide. Préciser le sens de chaque force pendant la chute.

#### Solution
Bilan des forces sur un grain en chute lente dans l'eau sucrée :

- son poids : $m_b\vec g$ (vers le bas) ;
- la poussée d'Archimède : $-\mu_e V_b\vec g$ (vers le haut), opposée au poids du liquide déplacé ;
- le frottement visqueux de Stokes : $\vec f = -\alpha\vec v$ (opposé à la vitesse).

### Q9
> [!INDICATION]
> Projeter le principe fondamental de la dynamique sur la verticale descendante. Regrouper le poids et la poussée d'Archimède.

> [!INDICATION]
> Résoudre l'équation du premier ordre avec $v(0) = 0$. Identifier la limite et la constante de temps de l'exponentielle.

#### Solution
La projection du PFD sur la verticale descendante ($\vec v = -v\,\hat e_z$, $v > 0$) donne :

$$m_b\frac{dv}{dt} = m_bg - \mu_e V_b g - \alpha v = m^*g - \alpha v$$

avec :

$$\boxed{m^* = (\mu_b - \mu_e)V_b \approx 7\times10^{-18}\ \mathrm{kg}}$$

$m^*$ est la **masse apparente** : la résultante du poids et de la poussée d'Archimède s'écrit $m^*\vec g$, comme le poids d'une masse $m^*$ (la masse inertielle, elle, reste $m_b$). Avec $v(0) = 0$ :

$$v(t) = v_\ell\left(1 - e^{-t/\tau}\right)$$

$$\boxed{v_\ell = \frac{m^*g}{\alpha}}$$

$$\boxed{\tau = \frac{m_b}{\alpha}}$$

$$v_\ell = \frac{6{,}8\times10^{-18}\times9{,}8}{4{,}5\times10^{-9}} \approx 1\times10^{-8}\ \mathrm{m\,s^{-1}}$$

$$\tau = \frac{4{,}1\times10^{-17}}{4{,}5\times10^{-9}} \approx 9\times10^{-9}\ \mathrm{s}$$

Ordres de grandeur : $v_\ell \sim 10^{-8}\ \mathrm{m\,s^{-1}}$ et $\tau \sim 10^{-8}\ \mathrm{s}$ — le régime permanent est atteint quasi instantanément.

> [!PIEGE]
> La résultante du poids et de la poussée d'Archimède vaut $m^*\vec g$. La masse apparente $m^*$ détermine donc la vitesse limite, tandis que la masse inertielle $m_b$ fixe la constante de temps $\tau$ à frottement donné.

### Q10
> [!INDICATION]
> Retrouver les unités des densités de flux à partir de $cv_\ell$, puis celle de $D$ à partir de la loi de Fick.

> [!INDICATION]
> Faire un bilan du nombre de grains entre le fond et l'altitude $z$. Quel flux peut traverser le fond ? Tenir compte du sens de $\hat e_z$ pour écrire l'équation à intégrer.

#### Solution
Le produit $cv_\ell$ donne $[j_c] = [j_n] = \mathrm{m^{-2}\,s^{-1}}$ (nombre de grains par unité d'aire et de temps). Comme $dc/dz$ s'exprime en $\mathrm{m^{-4}}$, la loi de Fick donne $[D] = \mathrm{m^2\,s^{-1}}$.

À l'équilibre, le nombre de grains entre le fond et toute section d'altitude $z$ est constant. Le fond étant imperméable, le flux total à travers cette section est donc nul.

$$\vec j_c + \vec j_n = \vec 0$$

Avec $\vec j_c = -c(z)v_\ell\,\hat e_z$ (convection descendante) et $\vec j_n = -D\frac{dc}{dz}\hat e_z$ :

$$D\frac{dc}{dz} + v_\ell c = 0$$

d'où, avec $c(0) = c_0$ :

$$\boxed{c(z) = c_0 A(z) = c_0\exp\!\left(-\frac{z}{H_b}\right)}$$

$$H_b = \frac{D}{v_\ell} = \frac{6\pi\eta R_b D}{m^*g}$$

> [!METHODE]
> Équilibre entre convection et diffusion : poser « flux total nul », écrire les deux flux avec le même axe, intégrer — on retrouve un profil de Boltzmann avec une longueur caractéristique $H_b = D/v_\ell$.

### Q11
> [!INDICATION]
> Relier la composante verticale de la résultante conservative à la dérivée de l'énergie potentielle. En déduire l'exposant du facteur de Boltzmann.

> [!INDICATION]
> Égaler les deux expressions de $H_b$ (Q10 et Boltzmann) pour obtenir $D$ : c'est la relation d'Einstein.

#### Solution
La résultante des forces conservatives sur un grain vaut $-m^*g\,\hat e_z$ ; son énergie potentielle, nulle en $z = 0$, est :

$$\boxed{E_p^*(z) = m^*gz}$$

L'équilibre s'écrit sous la forme de Boltzmann $A(z) = \exp(-E_p^*(z)/(k_BT_0))$, ce qui impose $H_b = k_BT_0/(m^*g)$. En rapprochant de $H_b = D/v_\ell = D\alpha/(m^*g)$ (Q10) :

$$\boxed{D = \frac{k_BT_0}{\alpha} = \frac{k_BT_0}{6\pi\eta R_b}}$$

$$D = \frac{1{,}4\times10^{-23}\times293}{4{,}5\times10^{-9}} \approx 9\times10^{-13}\ \mathrm{m^2\,s^{-1}}$$

### Q12
> [!INDICATION]
> Conservation de $N$ : $N = S\int_0^{h_1} c(z)\,dz$. Avec $h_1 \gg H_b$, calculer l'intégrale de l'exponentielle et isoler $c_0$.

#### Solution
$N = S\int_0^{h_1} c(z)\,dz = Sc_0H_b(1 - e^{-h_1/H_b})$. Avec $h_1 \gg H_b$ :

$$N \simeq Sc_0H_b$$

$$\boxed{c_0 \simeq \frac{N}{SH_b}}$$

### Q13
> [!INDICATION]
> Quel est le volume d'une tranche d'épaisseur $e$ ? Relier le comptage moyen à la concentration dans cette tranche.

> [!INDICATION]
> Identifier la pente de la droite de la figure 1 en vérifiant l'unité de l'abscisse. Quel terme a-t-on négligé en Q12 ?

#### Solution
Pour une tranche de section $S$ et d'épaisseur $e \ll H_b$ centrée en $z$, le nombre moyen de grains est $n(z) \simeq c(z)Se$. Ainsi,

$$c(z) \simeq \frac{n(z)}{Se}$$

Comme $c(z) = c_0\exp(-z/H_b)$, les comptages suivent $n(z) = n_0\exp(-z/H_b)$ : $\ln n(z)$ est affine de $z$, de pente $-1/H_b$. Deux comptages à des altitudes $z_1 < z_2$ donnent donc :

$$\boxed{H_b^{\text{mes}} = \frac{z_2 - z_1}{\ln\left[n(z_1)/n(z_2)\right]}}$$

La droite d'ajustement de la figure 1 a pour pente $-(24/1000)\ \mu\mathrm{m}^{-1}$. On en déduit

$$\boxed{H_b^{\text{mes}} = \frac{1000}{24}\ \mu\mathrm{m} \approx 4\times10^{-5}\ \mathrm{m}}$$

Avec $h_1 = 100\ \mu\mathrm{m}$, on obtient $h_1/H_b^{\text{mes}} = 2{,}4$. La fraction du profil infini située au-dessus de $h_1$ est donc $e^{-2{,}4} \approx 9\,\%$.

**La hauteur suffit pour un ordre de grandeur**, mais l'approximation de Q12 sous-estime $c_0$ d'environ $9\,\%$. Pour un calcul précis, il faut conserver le facteur $1-e^{-h_1/H_b}$.

> [!PIEGE]
> La hauteur du récipient intervient dans la normalisation du profil. Elle ne change pas la pente de $\ln n(z)$ dans ce modèle.

### Q14
> [!INDICATION]
> Utiliser l'expression de $H_b$ obtenue en Q11 avec la pente mesurée en Q13. Comment une erreur sur le rayon se répercute-t-elle sur la masse apparente ?

#### Solution
D'après Q11, $H_b = k_BT_0/(m^*g)$. En isolant la constante de Boltzmann, on obtient

$$\boxed{k_B = \frac{m^*g}{T_0}\,H_b^{\text{mes}} = \frac{(\mu_b-\mu_e)V_b g}{T_0}\,H_b^{\text{mes}}}$$

Avec $T_0 = 293\ \mathrm{K}$ et la pente de la figure 1, on trouve

$$k_B = \frac{6{,}8\times10^{-18}\times 9{,}8}{293}\,\frac{1000}{24}\times10^{-6}\ \mathrm{J\,K^{-1}}$$

$$\boxed{k_B \approx 9\times10^{-24}\ \mathrm{J\,K^{-1}}}$$

Les fluctuations de comptage et l'étalonnage des altitudes affectent la pente. La masse apparente est sensible à la différence des masses volumiques et à la dispersion des rayons, car $m^* \propto R_b^3$. Des variations de température ou des courants de convection peuvent perturber l'équilibre.

L'épaisseur des tranches, elle, ne fausse pas la pente : même si $e$ n'est pas négligeable devant $H_b$, l'intégrale $n(z)=S\int_{z-e/2}^{z+e/2}c(u)\,du$ reste proportionnelle à $e^{-z/H_b}$. En effet, le changement de variable $u=z+s$ fait sortir ce facteur de l'intégrale, dont les bornes deviennent indépendantes de $z$.

## Partie III — Le modèle de Langevin

Cette partie établit l'équation du mouvement brownien unidimensionnel et en déduit la loi de diffusion $\langle x^2\rangle \simeq D_x t$ aux temps longs.

**Rappels de cours** : PFD avec frottement visqueux linéaire ; température cinétique du gaz parfait monoatomique, $\frac{1}{2}mu^2 = \frac{3}{2}k_BT$, soit $\frac{1}{2}k_BT$ par direction de translation ; dérivation d'un produit $d(xv)/dt = v^2 + x\,dv/dt$. L'énoncé admet $\langle xF_c\rangle = 0$ et $m_bu^2 = k_BT_0$. Sous l'hypothèse dite « ergodique » du sujet, on peut ici permuter la moyenne et la dérivation en temps.

### Q15
> [!INDICATION]
> Recenser les deux actions du liquide qui subsistent lorsque la pesanteur est négligée.

> [!INDICATION]
> Supprimer la force des chocs et comparer l'équation obtenue à celle du régime transitoire de Q9.

#### Solution
En négligeant la pesanteur, le principe fondamental de la dynamique donne $m_b\,d\vec v/dt = -\alpha\vec v + \vec F_c$. En projetant sur $\hat e_x$, on obtient

$$\boxed{m_b\frac{dv}{dt} = -\alpha v + F_c}\tag{EL}$$

En l'absence de $\vec F_c$ : $v(t) = v(0)e^{-t/\tau}$ avec $\tau = m_b/\alpha \approx 9\times10^{-9}\ \mathrm{s}$ — tout mouvement initial s'amortirait en quelques dizaines de nanosecondes, **très vite**. C'est la force aléatoire des chocs qui entretient l'agitation.

### Q16
> [!INDICATION]
> Dériver le produit $xv$ par rapport au temps et utiliser $dx/dt = v$.

#### Solution
Puisque $\dot x=v$, la dérivée du produit vaut $d(xv)/dt = v^2+x\,dv/dt$. On en déduit

$$x\frac{dv}{dt} = \frac{d(xv)}{dt} - v^2$$

### Q17
> [!INDICATION]
> Dans quel ordre faut-il effectuer le carré, la moyenne et la racine carrée ? Que dit $m_bu^2 = k_BT_0$ sur l'énergie cinétique moyenne par degré de liberté ?

#### Solution
La vitesse quadratique moyenne est $u = \sqrt{\langle v^2\rangle}$. La relation $m_bu^2 = k_BT_0$ s'écrit $\frac{1}{2}m_b\langle v^2\rangle = \frac{1}{2}k_BT_0$ : c'est le **théorème d'équipartition de l'énergie** — chaque degré de liberté de translation reçoit en moyenne $\frac{1}{2}k_BT_0$, indépendamment de la masse de la particule. À température fixée, $u=\sqrt{k_BT_0/m_b}$ est donc plus grande pour les grains plus légers.

Ce résultat prolonge celui du cours sur le gaz parfait monoatomique, $\frac{1}{2}mu^2 = \frac{3}{2}k_BT$ à trois dimensions, soit $\frac{1}{2}k_BT$ par direction. Bien que très lourd devant une molécule, le grain en équilibre thermique avec le liquide a donc la même énergie cinétique moyenne par direction.

### Q18
> [!INDICATION]
> Multiplier (EL) par $x$, utiliser Q16, puis moyenner : $\langle xF_c\rangle = 0$ et $\langle v^2\rangle = u^2$.

> [!INDICATION]
> On obtient une équation du premier ordre sur $\varphi = \langle xv\rangle$ ; la résoudre avec $\varphi(0) = 0$ (grain en $O$ à $t=0$).

#### Solution
En multipliant (EL) par $x$, avec Q16 et la moyenne :

$$m_b\frac{d\langle xv\rangle}{dt} - m_b\langle v^2\rangle = -\alpha\langle xv\rangle + \langle xF_c\rangle$$

Avec $\langle xF_c\rangle = 0$, $\langle v^2\rangle = u^2 = k_BT_0/m_b$ et $\varphi(t) = \langle xv\rangle$ (hypothèse ergodique) :

$$m_b\frac{d\varphi}{dt} + \alpha\varphi = k_BT_0$$

Avec $\varphi(0) = 0$ :

$$\boxed{\varphi(t) = \frac{k_BT_0}{\alpha}\left(1 - e^{-t/\tau}\right)}$$

On retrouve la constante de temps $\tau = m_b/\alpha$ de Q9.

> [!METHODE]
> Multiplier l'équation par la position avant de moyenner permet d'éliminer le terme aléatoire grâce à $\langle xF_c\rangle = 0$. Le terme de frottement fait alors intervenir $\langle xv\rangle$, que l'on peut relier au déplacement quadratique moyen.

### Q19
> [!INDICATION]
> Dériver $x^2$ avant de prendre la moyenne. Relier le résultat à $\varphi$ et intégrer à partir de la position initiale du grain.

> [!INDICATION]
> Comparer $\tau$ aux temps d'observation de plusieurs dizaines de secondes. Quel terme devient négligeable devant $t$ ?

#### Solution
De $d(x^2)/dt = 2xv$ et de l'hypothèse ergodique, avec $\psi(t) = \langle x^2\rangle$ :

$$\frac{d\psi}{dt} = 2\varphi$$

d'où, avec $\psi(0) = 0$ :

$$\psi(t) = \frac{2k_BT_0}{\alpha}\left[t - \tau\left(1 - e^{-t/\tau}\right)\right]$$

Aux temps d'observation ($t \sim 30\ \mathrm{s} \gg \tau \sim 10^{-8}\ \mathrm{s}$), le terme retranché, au plus égal à $\tau$, est négligeable devant $t$ :

$$\langle x^2\rangle \simeq D_x t$$

$$\boxed{D_x = \frac{2k_BT_0}{\alpha} \approx 2\times10^{-12}\ \mathrm{m^2\,s^{-1}}}$$

> [!PIEGE]
> Ne pas confondre $\langle x^2\rangle$ (carré de la position, moyenné) et $\langle x\rangle^2$ : c'est $\langle x^2\rangle$ qui croît linéairement aux temps longs. $\langle x\rangle$ reste nul par symétrie du mouvement brownien.

### Q20
> [!INDICATION]
> Sur la figure 2, lire deux points de la droite d'ajustement éloignés l'un de l'autre. Exprimer sa pente en unités SI avant d'utiliser Q19.

> [!INDICATION]
> Comparer la mesure par diffusion à celle de Q14 avant d'arrondir. Peut-on conclure à leur compatibilité sans connaître les incertitudes ?

#### Solution
D'après Q19, la pente expérimentale $p$ de $\langle x^2\rangle$ en fonction de $t$ estime $D_x = 2k_BT_0/\alpha$. On en déduit

$$\boxed{k_B = \frac{\alpha p}{2T_0}}$$

Sur la figure 2, la droite d'ajustement passe près de l'origine et atteint environ $190\ \mu\mathrm{m}^2$ à $120\ \mathrm{s}$. Comme $1\ \mu\mathrm{m}^2=10^{-12}\ \mathrm{m}^2$, on estime sa pente à

$$p \simeq \frac{190}{120}\times10^{-12}\ \mathrm{m^2\,s^{-1}} \simeq 1{,}6\times10^{-12}\ \mathrm{m^2\,s^{-1}}.$$

À $T_0 = 293\ \mathrm{K}$, on obtient donc

$$\boxed{k_B \simeq \frac{4{,}5\times10^{-9}\times1{,}6\times10^{-12}}{2\times293}\ \mathrm{J\,K^{-1}} \approx 1\times10^{-23}\ \mathrm{J\,K^{-1}}}$$

Avant arrondi, la diffusion donne environ $1{,}23\times10^{-23}\ \mathrm{J\,K^{-1}}$ contre $0{,}95\times10^{-23}\ \mathrm{J\,K^{-1}}$ par sédimentation, soit environ $30\,\%$ de plus. **Les deux mesures donnent le même ordre de grandeur.** Celle par diffusion est plus proche de la valeur de référence $1{,}4\times10^{-23}\ \mathrm{J\,K^{-1}}$. Sans bilan des incertitudes, on ne peut pas conclure à l'accord quantitatif des deux mesures.

Il reste que deux expériences indépendantes, l'une d'équilibre (sédimentation), l'autre de dynamique (diffusion), fournissent le même ordre de grandeur de $k_B$, donc du nombre d'Avogadro $N_A = R/k_B$ : c'est cette concordance qui a fait admettre l'hypothèse atomique.

## Partie IV — Observations optiques

Dernière partie, indépendante : le microscope à deux lentilles minces convergentes utilisé par Perrin. **Rappels de cours** : en conditions de Gauss (rayons paraxiaux), une lentille mince centrée est approximativement stigmatique et aplanétique. Les formules de Newton, avec origines aux foyers, s'écrivent

$$\overline{FA}\times\overline{F'A'} = -(f')^2$$

$$\gamma = \frac{f'}{\overline{FA}} = -\frac{\overline{F'A'}}{f'}.$$

L'oculaire donne une image à l'infini si l'image intermédiaire se trouve dans son plan focal objet. Un système afocal donnerait une image à l'infini d'un objet à l'infini, ce qui exigerait ici $F_1'=F_2$. Or $\Delta\ne 0$. La puissance intrinsèque $P_i = \alpha'/AB$ s'exprime en dioptries ($1\ \delta = 1\ \mathrm{m^{-1}}$).

### Q21
> [!INDICATION]
> Quelles restrictions impose-t-on aux rayons ? Penser ensuite à l'image d'un point, puis à celle d'un petit objet plan perpendiculaire à l'axe.

#### Solution
Les **conditions de Gauss** consistent à n'utiliser que des rayons paraxiaux : proches de l'axe optique et faiblement inclinés sur celui-ci. Au premier ordre, une lentille mince centrée vérifie :

- le **stigmatisme approché** signifie que les rayons issus d'un même point objet, ou leurs prolongements, passent au premier ordre par un même point image. Pour une image à l'infini, les rayons émergents sont parallèles.
- l'**aplanétisme approché** : l'image d'un petit objet plan perpendiculaire à l'axe est un petit plan perpendiculaire à l'axe.

### Q22
> [!INDICATION]
> Compléter les deux rayons issus de $B$ représentés sur la figure 3. Lequel n'est pas dévié par l'objectif ?

> [!INDICATION]
> Pour trouver la direction des rayons après l'oculaire, tracer la droite passant par $B_1$ et le centre optique $O_2$.

#### Solution
On place $A$ juste en amont de $F_1$ et $A_1$ en $F_2$ pour que l'oculaire forme l'image finale à l'infini. Sur ce schéma de principe sans souci d'échelle, les pointillés indiquent la direction auxiliaire $B_1O_2$.

```text
                                                                      ↗
                                                                    ╱
              L₁                            L₂                    ╱
     B        ↑                             ↑                   ╱
     ↑────→───●                             │                 ╱       ↗
     │╲ ╲     │ ╲                           │               ╱       ╱
     │ ╲   ╲ O₁   ╲ F₁′       A₁=F₂        O₂         F₂′ ╱       ╱   ↗
─────┴──┼─────┼─────┼───────────┼───────────┼───────────╳───────╳───╳──→
     A F₁╲    │  ╲    ╲         │         · │         ╱       ╱   ╱
          ╲   │     ╲   ╲       │       ·   │       ╱       ╱   ╱
           ╲  │        ╲  ╲     │     ·     │     ╱       ╱   ╱
            ╲ │           ╲ ╲   │   ·       │   ╱       ╱   ╱
             ╲│              ╲╲ │ ·         │ ╱       ╱   ╱
              ●─────────→───────▼───────────●       ╱   ╱
              │              B₁   ╲╲        │     ╱   ╱
              │                     ╲ ╲     │   ╱   ╱
              │                       ╲  ╲  │ ╱   ╱
              │                         ╲   ●   ╱
              │                           ╲ │ ╱
              │                             ●
              ↓                             ↓
```

- rayon 1 : de $B$ parallèle à l'axe → passe par $F_1'$ après $L_1$ ;
- rayon 2 : de $B$ passant par $O_1$ → non dévié ;
- ces deux rayons se coupent en $B_1$ : image intermédiaire **réelle et renversée** ;
- rayon 3 : de $B$ passant par $F_1$ → parallèle à l'axe après $L_1$, passe aussi par $B_1$ ;
- côté $L_2$ : tous les rayons issus de $B_1$ ressortent parallèles entre eux, dans la direction du rayon $B_1O_2$ (non dévié). L'image finale $A_2B_2$ est à l'infini, vue sous l'angle $\alpha' \approx |A_1B_1|/f_2'$.

> [!METHODE]
> Tracé de rayons : choisir les rayons particuliers (parallèle à l'axe, par le centre optique, par le foyer), faire le tracé de l'objectif d'abord, puis traiter l'image intermédiaire comme l'objet de l'oculaire.

### Q23
> [!INDICATION]
> Repérer le plan dans lequel l'oculaire doit recevoir l'image intermédiaire. Appliquer la relation de conjugaison de Newton à l'objectif en conservant les signes des distances algébriques.

> [!INDICATION]
> Pourquoi l'image à l'infini intéresse-t-elle l'œil emmétrope ? Où se forme $A_1B_1$ ? Et si $\overline{AF_1} < 0$ ?

#### Solution
Pour que l'image finale soit à l'infini, il faut $A_1=F_2$, donc $\overline{F_1'A_1} = \Delta$. En appliquant $\overline{F_1A}\times\overline{F_1'A_1} = -(f_1')^2$ à l'objectif, on trouve

$$\overline{AF_1} = \frac{(f_1')^2}{\Delta} = \frac{(10^{-3})^2}{0{,}15} \approx 6{,}7\times10^{-6}\ \mathrm{m} \approx 7\ \mu\mathrm{m}$$

C'est positif et très petit devant $f_1' = 1\ \mathrm{mm}$ : **l'objet est quasiment sur $F_1$, en amont** ($\overline{AF_1} > 0$). Observer une image à l'infini permet à un œil emmétrope de voir net **sans accommoder** (œil au repos). L'image intermédiaire $A_1B_1$ se forme dans le **plan focal objet de l'oculaire** (plan de $F_2$), réelle et renversée.

Si $\overline{AF_1}<0$, l'objet réel est entre $F_1$ et $O_1$. Comme $0<\overline{AO_1}<f_1'$, la relation de Descartes donne

$$\frac{1}{\overline{O_1A_1}} = \frac{1}{f_1'} - \frac{1}{\overline{AO_1}} < 0.$$

L'image intermédiaire est alors **virtuelle, en amont de l'objectif**, et droite car le grandissement $\overline{O_1A_1}/\overline{O_1A}$ est positif.

### Q24
> [!INDICATION]
> Utiliser la formule de Newton pour le grandissement de l'objectif, puis exprimer l'angle émergent à l'aide du triangle $A_1B_1O_2$.

> [!INDICATION]
> Comparer l'angle sous lequel on voit le diamètre du grain à la limite de résolution de l'œil, de l'ordre d'une minute d'arc.

#### Solution
Avec $\gamma_1 = -\Delta/f_1'$, on a $|A_1B_1| = (\Delta/f_1')AB$, et $\alpha' \approx |A_1B_1|/f_2'$ (image à l'infini). Donc :

$$P_i = \frac{\alpha'}{AB} = \frac{\Delta}{f_1'f_2'}$$

$$P_i = \frac{0{,}15}{10^{-3}\times2\times10^{-2}}\ \mathrm{m^{-1}} = 7{,}5\times10^3\ \delta \approx 8\times10^3\ \delta$$

Pour un grain de diamètre $2R_b = 0{,}4\ \mu\mathrm{m}$ et un œil emmétrope de seuil $\varepsilon \approx 1' \approx 2{,}9\times10^{-4}\ \mathrm{rad}$ :

$$P_i \geq \frac{\varepsilon}{2R_b} \approx 7\times10^2\ \delta$$

Le microscope de l'exemple fournit pour ce diamètre $\alpha' = P_i\times2R_b \approx 3\times10^{-3}\ \mathrm{rad} \approx 10' > 1'$. **Oui : un microscope usuel permet d'observer les grains avec un œil supposé emmétrope** (au sens du grossissement angulaire ; la résolution des détails dépend aussi de l'ouverture numérique et du contraste).

> [!PIEGE]
> La puissance intrinsèque se compte en dioptries ($1\ \delta = 1\ \mathrm{m^{-1}}$) : c'est un rapport angle/longueur, pas un grandissement sans dimension.

## Bilan

**Méthodes à retenir** :

- **Statique des fluides + gaz parfait** : bilan de forces sur une tranche + équation d'état locale → équation différentielle du premier ordre → profil exponentiel (loi barométrique), de longueur caractéristique $H = k_BT_0/(m_mg)$ (Q4–Q5). Le facteur de Boltzmann $\exp(-E_p/(k_BT_0))$ décrit les deux profils de concentration à température uniforme étudiés ici (Q6–Q7, Q11).
- **Chute freinée de Stokes** : trois forces (poids, Archimède, $-\alpha\vec v$) ; masse apparente $m^* = (\mu_b-\mu_e)V_b$ ; vitesse limite $v_\ell = m^*g/\alpha$, constante de temps $\tau = m_b/\alpha$ (Q8–Q9).
- **Équilibre convection–diffusion** : flux total nul, loi de Fick → profil exponentiel $c(z) = c_0 e^{-z/H_b}$, $H_b = D/v_\ell$ ; identification à la forme de Boltzmann → relation d'Einstein $D = k_BT_0/(6\pi\eta R_b)$ (Q10–Q11). Pour $h_1\gg H_b$, la conservation du nombre de grains donne $c_0 \simeq N/(SH_b)$ (Q12).

  La pente de $\ln n(z)$ donne $H_b^{\text{mes}} \approx 4\times10^{-5}\ \mathrm{m}$, puis $k_B \approx 9\times10^{-24}\ \mathrm{J\,K^{-1}}$ (Q13–Q14).
- **Langevin** : multiplier (EL) par $x$ avant de moyenner ($\langle xF_c\rangle = 0$) → équation sur $\langle xv\rangle$ (Q15–Q18).

  Puis $\langle x^2\rangle' = 2\langle xv\rangle$ → $\langle x^2\rangle \simeq D_xt$ avec $D_x = 2k_BT_0/\alpha$ pour des temps grands devant $\tau$ (Q19).

  La pente de $\langle x^2\rangle(t)$ donne $k_B \approx 1\times10^{-23}\ \mathrm{J\,K^{-1}}$ (Q20). Avant arrondi, cette mesure dépasse d'environ $30\,\%$ celle de Q14.
- **Optique géométrique** : conditions de Gauss, formules de Newton, réglage pour une image finale à l'infini ($\overline{AF_1} = (f_1')^2/\Delta$), puissance intrinsèque $P_i = \Delta/(f_1'f_2')$ (Q21–Q24).

**Pré-requis à revoir** : équation d'état des gaz parfaits et statique des fluides ; PFD avec frottement visqueux linéaire et poussée d'Archimède ; équations différentielles linéaires du premier ordre ; loi de Fick et flux de particules ; moyennes et énergie cinétique de translation ; lentilles minces, formules de Newton, observation sans accommodation.

**Questions classiques transposables à d'autres sujets** : Q5 (loi barométrique, facteur de Boltzmann), Q9 (vitesse limite de Stokes), Q10–Q11 (profil de sédimentation et relation d'Einstein — lien direct avec la partie III : $D_x = 2D = 2v_\ell H_b$), Q18–Q19 (équation de Langevin et loi de diffusion $\langle x^2\rangle \propto t$), Q23–Q24 (réglage pour une vision sans accommodation et puissance d'un microscope).
