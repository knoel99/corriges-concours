# Mines-Ponts PC — Physique 1 2021 · Corrigé guidé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | mistral-large-4 | high · vitesse non renseignée | non renseignée | — |

## Présentation du sujet

Première épreuve de physique du concours Mines-Ponts, filière PC, session 2021 : **durée 3 h, calculatrice et tout dispositif électronique interdits**, énoncé de 6 pages et **24 questions** en quatre parties relativement indépendantes. Le fil conducteur est historique : les expériences de **Jean Perrin** (1907–1909) sur les grains de gomme-gutte, qui ont décidé de la « controverse atomiste » en mesurant la constante de Boltzmann $k_B$ par deux voies indépendantes.

**Découpage et notions mobilisées** :

- **Partie I — Équilibre vertical d'un gaz (Q1–Q7)** : gaz parfait, loi barométrique, équation différentielle du premier ordre, facteur de Boltzmann. Notions : équation d'état $PV=nRT$, statique des fluides, énergie potentielle de pesanteur.
- **Partie II — Sédimentation d'une émulsion (Q8–Q14)** : chute de Stokes (poids, poussée d'Archimède, frottement visqueux $-\alpha\vec v$), vitesse limite, loi de Fick, profil exponentiel, relation d'Einstein $D = k_BT_0/(6\pi\eta R_b)$, première mesure de $k_B$. Notions : PFD, équation différentielle linéaire du premier ordre, conservation du nombre de particules.
- **Partie III — Modèle de Langevin du mouvement brownien (Q15–Q20)** : équation de Langevin avec force aléatoire, hypothèse ergodique, équipartition de l'énergie, marche aléatoire et $\langle x^2\rangle \propto t$, seconde mesure de $k_B$. Notions : moyennes temporelles, dérivation de produits, régime transitoire vs permanent.
- **Partie IV — Microscope (Q21–Q24)** : lentilles minces en conditions de Gauss, formules de Newton, réglage afocal (image finale à l'infini), puissance intrinsèque. Notions : stigmatisme/aplanétisme approchés, grandissement transversal, seuil angulaire de l'œil.

**Difficulté et gestion du temps** : 3 h pour 24 questions, soit environ 7 minutes par question — les parties sont indépendantes, il ne faut s'arrêter sur aucune. Questions rapides et sûres : Q1–Q5 (calculs directs), Q8–Q12 (formules de cours), Q15–Q19 (dérivées guidées par l'énoncé), Q21, Q23–Q24. Les questions Q13, Q14, Q20 s'appuient sur les figures 1 et 2 de l'énoncé (comptages de Perrin) : méthode de lecture graphique à préparer. **Questions à ne pas manquer** : Q5 (H), Q9 (vitesse limite), Q10–Q11 (Hb et relation d'Einstein), Q18–Q19 (Langevin), Q24 (puissance du microscope).

**Limite de la source** : l'extraction texte ne livre pas les figures 1 et 2 (données expérimentales) ni les figures 3 et 4 (schémas) ; pour les questions qui s'y appuient, la méthode est donnée et la réponse déductible du texte, la limite étant signalée.

## Partie I — Équilibre vertical d'un gaz à la température ambiante

Cette partie établit la loi barométrique : un gaz parfait soumis à la pesanteur a une pression qui décroît exponentiellement avec l'altitude. **Rappels de cours** : équation d'état du gaz parfait $PV = nRT$ (avec $R = N_Ak_B$) ; loi de la statique des fluides $dP/dz = -\rho g$ pour un fluide au repos dans le champ de pesanteur ; énergie potentielle de pesanteur $E_p = mgz$ ; une équation du premier ordre à coefficients constants $y' + ay = 0$ a pour solution $y(z) = y(0)e^{-az}$.

### Q1
> [!INDICATION]
> Choisir des conditions usuelles ($T_0$, $P_0$) et utiliser l'équation d'état pour exprimer le volume molaire $V_m = RT_0/P_0$.

> [!INDICATION]
> Le rapport demandé ne dépend pas du volume du récipient : exprimer le nombre de molécules par unité de volume ($N_A/V_m$) et multiplier par le volume d'une sphère moléculaire $\frac{4}{3}\pi R_m^3$.

#### Solution
Prenons $T_0 = 293\ \mathrm{K}$ (20 °C) et $P_0 = 1{,}0\times10^5\ \mathrm{Pa}$ (1 bar). Le volume molaire vaut :

$$V_m = \frac{RT_0}{P_0} = \frac{8{,}3\times293}{1{,}0\times10^5} \approx 2{,}4\times10^{-2}\ \mathrm{m^3\,mol^{-1}}$$

Le récipient de volume $V$ contient $n = P_0V/(RT_0)$ moles, soit $nN_A$ molécules. Avec $R_m \approx 10^{-10}\ \mathrm{m}$ (100 pm), le volume cumulé des sphères moléculaires vaut $nN_A\frac{4}{3}\pi R_m^3$, d'où :

$$\boxed{\frac{V_{\text{sphères}}}{V} = \frac{N_A\,\frac{4}{3}\pi R_m^3}{V_m} \approx 1\times10^{-4}}$$

Le rapport ne dépend pas de $V$ : les molécules occupent environ un dix-millième du volume du récipient.

### Q2
> [!INDICATION]
> Définition du modèle de gaz parfait : particules ponctuelles, pas d'interaction à distance, chocs élastiques, équation d'état $PV = nRT$.

> [!INDICATION]
> Comparer la fraction volumique trouvée en Q1 (et la distance moyenne entre molécules) aux dimensions moléculaires.

#### Solution
Un **gaz parfait** est un ensemble de particules ponctuelles sans interaction mutuelle à distance ; les seules interactions sont des chocs, supposés élastiques, entre particules et sur les parois. Son équation d'état est $PV = nRT$. Les ordres de grandeur de Q1 justifient d'adopter ce modèle : fraction volumique $10^{-4} \ll 1$, et distance moyenne entre molécules $(V_m/N_A)^{1/3} \approx 3\ \mathrm{nm}$, très grande devant le diamètre moléculaire $2R_m \approx 0{,}2\ \mathrm{nm}$ — le gaz est très dilué.

### Q3
> [!INDICATION]
> Écrire l'énergie cinétique d'une molécule de masse $m_m = M/N_A$ et son énergie potentielle de pesanteur à l'altitude $z$.

> [!INDICATION]
> Comparer la variation de $E_{pm}$ sur la hauteur du récipient à l'énergie thermique $k_BT_0$ : laquelle domine ?

#### Solution
Pour une molécule de masse $m_m = M/N_A = 5{,}0\times10^{-26}\ \mathrm{kg}$ :

$$E_{cm} = \frac{1}{2}m_m v^2$$

$$E_{pm}(z) = m_m g z$$

Sur la hauteur $h$ du récipient (quelques mètres), la variation d'énergie potentielle vaut $m_mgh \approx 1{,}5\times10^{-24}\ \mathrm{J}$, à comparer à l'énergie d'agitation thermique $k_BT_0 \approx 4{,}1\times10^{-21}\ \mathrm{J}$ (énergie cinétique moyenne de translation $\frac{3}{2}k_BT_0 \approx 6\times10^{-21}\ \mathrm{J}$). **L'agitation thermique domine de trois à quatre ordres de grandeur** : à température ambiante, le poids ne peut pas regrouper les molécules au fond du récipient, qui restent réparties dans tout le volume.

### Q4
> [!INDICATION]
> En équilibre thermodynamique local, appliquer l'équation d'état au gaz : exprimer $\rho(z)$ en fonction de $P(z)$.

> [!INDICATION]
> Faire le bilan des forces verticales sur une tranche $[z, z+dz]$ de section $S$ et passer à la limite $dz \to 0$.

#### Solution
À l'équilibre thermodynamique local, l'équation d'état s'écrit localement :

$$\rho(z) = \frac{MP(z)}{RT_0}$$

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
> Pour la détectabilité, comparer la chute de pression sur la hauteur du récipient à la pression atmosphérique, puis refaire le calcul pour un liquide incompressible ($\Delta P = \mu g h$).

#### Solution
L'intégration avec $P(0) = P_0$ donne :

$$\boxed{\frac{P(z)}{P_0} = A(z) = \exp\!\left(-\frac{z}{H}\right)}$$

avec :

$$H = \frac{RT_0}{Mg} = \frac{k_BT_0}{m_m g}$$

$$H = \frac{1{,}4\times10^{-23}\times293}{5{,}0\times10^{-26}\times9{,}8} \approx 8{,}4\times10^{3}\ \mathrm{m} \approx 8\ \mathrm{km}$$

Sur $h \approx 3\ \mathrm{m}$, la chute relative de pression est $h/H \approx 3{,}6\times10^{-4}$, soit $\Delta P \approx 36\ \mathrm{Pa} \approx 4\times10^{-4}\ \mathrm{bar}$ : **non détectable avec un manomètre usuel**, qui mesure des pressions de l'ordre du bar à $10^{-2}$–$10^{-3}$ près. Dans l'eau liquide (quasi incompressible), $\Delta P = \mu_e gh \approx 3\times10^{4}\ \mathrm{Pa} \approx 0{,}3\ \mathrm{bar}$ sur la même hauteur : **tout à fait détectable**.

> [!PIEGE]
> Ne pas confondre gaz (compressible : $H \sim 8\ \mathrm{km}$, variation négligeable sur quelques mètres) et liquide (incompressible : $\Delta P = \mu g h$ significatif). C'est le poids de la colonne qui compte.

### Q6
> [!INDICATION]
> Identifier $z/H$ à $E(z)/(k_BT_0)$ : quelle énergie potentielle varie linéairement avec $z$ ?

> [!INDICATION]
> Interpréter : le peuplement relatif de deux altitudes est donné par un facteur $\exp(-\Delta E/(k_BT_0))$. Comment s'appelle cette loi ?

#### Solution
Puisque $A(z) = \exp(-z/H)$, on peut écrire :

$$A(z) = \exp\!\left(-\frac{E(z)}{k_BT_0}\right)$$

ce qui identifie :

$$\boxed{E(z) = m_m g z}$$

$E(z)$ est **l'énergie potentielle de pesanteur d'une molécule à l'altitude $z$** (origine en $z = 0$). La loi $P(z) = P_0\exp(-E(z)/(k_BT_0))$ est la **loi de Boltzmann** : le peuplement relatif de deux tranches d'altitudes différentes est donné par le facteur de Boltzmann $\exp(-\Delta E/(k_BT_0))$ ; plus le coût énergétique de l'élévation est grand devant $k_BT_0$, plus la couche haute est dépeuplée. C'est la généralisation due à Boltzmann de la loi barométrique.

### Q7
> [!INDICATION]
> La concentration molaire est $c_g = n/V$ ; éliminer $P$ entre l'équation d'état et l'expression de Q5.

#### Solution
La concentration molaire vaut $c_g(z) = n(z)/V = P(z)/(RT_0)$ (équation d'état). Donc :

$$\boxed{c_g(z) = c_{g0}A(z)}$$

$$c_{g0} = \frac{P_0}{RT_0} = \frac{1{,}0\times10^5}{8{,}3\times293} \approx 4\times10^{1}\ \mathrm{mol\,m^{-3}}$$

## Partie II — Étude d'un équilibre de sédimentation

Cette partie modélise la répartition verticale des grains de gomme-gutte lâchés dans l'eau sucrée : chute freinée par Stokes, puis équilibre entre convection descendante et diffusion remontante. **Rappels de cours** : poussée d'Archimède (force opposée au poids du fluide déplacé, de norme $\mu_e V_b g$) ; force de Stokes sur une sphère de rayon $R_b$ en mouvement lent dans un fluide de viscosité $\eta$ : $\vec f = -6\pi\eta R_b\vec v = -\alpha\vec v$ ; loi de Fick $\vec j_n = -D\,\overrightarrow{\mathrm{grad}}\,c$ ; en régime permanent sans source, la conservation des particules impose un flux total nul ; équation $y' + ay = b$ : solution particulière constante plus solution de l'homogène.

### Q8
> [!INDICATION]
> Trois forces : poids, poussée d'Archimède (rappel : norme $\mu_e V_b g$, vers le haut), frottement de Stokes $-\alpha\vec v$. Préciser le sens de chacune pendant la chute.

#### Solution
Bilan des forces sur un grain en chute lente dans l'eau sucrée :

- son poids : $m_b\vec g$ (vers le bas) ;
- la poussée d'Archimède : $-\mu_e V_b\vec g$ (vers le haut), opposée au poids du liquide déplacé ;
- le frottement visqueux de Stokes : $\vec f = -\alpha\vec v$ (opposé à la vitesse).

### Q9
> [!INDICATION]
> Projeter le PFD sur la verticale descendante (vitesse scalaire $v > 0$ vers le bas) : faire apparaître $m^*g = (\mu_b-\mu_e)V_bg$.

> [!INDICATION]
> Résoudre l'équation du premier ordre avec $v(0) = 0$ : reconnaître $v_\ell$ et $\tau = m_b/\alpha$, puis calculer les ordres de grandeur.

#### Solution
La projection du PFD sur la verticale descendante ($\vec v = -v\,\vec e_z$, $v > 0$) donne :

$$m_b\frac{dv}{dt} = m_bg - \mu_e V_b g - \alpha v = m^*g - \alpha v$$

avec :

$$\boxed{m^* = (\mu_b - \mu_e)V_b = 6{,}8\times10^{-18}\ \mathrm{kg}}$$

$m^*$ est la **masse apparente** : la résultante du poids et de la poussée d'Archimède s'écrit $m^*\vec g$, comme le poids d'une masse $m^*$ (la masse inertielle, elle, reste $m_b$). Avec $v(0) = 0$ :

$$v(t) = v_\ell\left(1 - e^{-t/\tau}\right)$$

$$\boxed{v_\ell = \frac{m^*g}{\alpha}}, \qquad \boxed{\tau = \frac{m_b}{\alpha}}$$

$$v_\ell = \frac{6{,}8\times10^{-18}\times9{,}8}{4{,}5\times10^{-9}} \approx 1{,}5\times10^{-8}\ \mathrm{m\,s^{-1}}$$

$$\tau = \frac{4{,}1\times10^{-17}}{4{,}5\times10^{-9}} \approx 9\times10^{-9}\ \mathrm{s}$$

Ordres de grandeur : $v_\ell \sim 10^{-8}\ \mathrm{m\,s^{-1}}$ et $\tau \sim 10^{-8}\ \mathrm{s}$ — le régime permanent est atteint quasi instantanément.

> [!PIEGE]
> Ne pas confondre masse apparente $m^*$ (résultante poids + Archimède) et masse inertielle $m_b$ : c'est $m^*$ qui drive la vitesse limite, mais $m_b$ qui fixe la constante de temps $\tau$.

### Q10
> [!INDICATION]
> Un flux de particules est un nombre de grains traversant une unité d'aire par unité de temps : donner les unités de $j_c$ et $j_n$, puis celle de $D$ via la loi de Fick.

> [!INDICATION]
> À l'équilibre, aucun flux net : $\vec j_c + \vec j_n = \vec 0$. Attention aux signes selon $\vec e_z$ ascendant. Intégrer l'équation obtenue.

#### Solution
$[j_c] = [j_n] = \mathrm{m^{-2}\,s^{-1}}$ (nombre de grains par unité d'aire et de temps), et $[D] = \mathrm{m^2\,s^{-1}}$.

À l'état d'équilibre macroscopique, le flux total est nul à toute hauteur :

$$\vec j_c + \vec j_n = \vec 0$$

Avec $\vec j_c = -c(z)v_\ell\,\vec e_z$ (convection descendante) et $\vec j_n = -D\frac{dc}{dz}\vec e_z$ :

$$D\frac{dc}{dz} + v_\ell c = 0$$

d'où, avec $c(0) = c_0$ :

$$\boxed{c(z) = c_0 A(z) = c_0\exp\!\left(-\frac{z}{H_b}\right)}$$

$$H_b = \frac{D}{v_\ell} = \frac{6\pi\eta R_b D}{m^*g}$$

> [!METHODE]
> Équilibre entre convection et diffusion : poser « flux total nul », écrire les deux flux avec le même axe, intégrer — on retrouve un profil de Boltzmann avec une longueur caractéristique $H_b = D/v_\ell$.

### Q11
> [!INDICATION]
> L'énergie potentielle associée à la résultante conservative $-m^*g\,\vec e_z$ est $E_p^*(z) = m^*gz$ (nulle en $z=0$). Écrire $A(z)$ sous forme de Boltzmann et identifier $H_b$.

> [!INDICATION]
> Égaler les deux expressions de $H_b$ (Q10 et Boltzmann) pour obtenir $D$ : c'est la relation d'Einstein.

#### Solution
La résultante des forces conservatives sur un grain vaut $-m^*g\,\vec e_z$ ; son énergie potentielle, nulle en $z = 0$, est :

$$\boxed{E_p^*(z) = m^*gz}$$

L'équilibre s'écrit sous la forme de Boltzmann $A(z) = \exp(-E_p^*(z)/(k_BT_0))$, ce qui impose $H_b = k_BT_0/(m^*g)$. En rapprochant de $H_b = D/v_\ell = D\alpha/(m^*g)$ (Q10) :

$$\boxed{D = \frac{k_BT_0}{\alpha} = \frac{k_BT_0}{6\pi\eta R_b}}$$

$$D = \frac{1{,}4\times10^{-23}\times293}{4{,}5\times10^{-9}} \approx 9\times10^{-13}\ \mathrm{m^2\,s^{-1}}$$

### Q12
> [!INDICATION]
> Conservation de $N$ : $N = S\int_0^{h_1} c(z)\,dz$. Avec $h_1 \gg H_b$, calculer l'intégrale de l'exponentielle et isoler $c_0$.

#### Solution
$N = S\int_0^{h_1} c(z)\,dz = Sc_0H_b(1 - e^{-h_1/H_b})$. Avec $h_1 \gg H_b$ :

$$N = Sc_0H_b$$

$$\boxed{c_0 = \frac{N}{SH_b}}$$

### Q13
> [!INDICATION]
> Une tranche d'épaisseur $e$ et de section $S$ contient $n(z) = c(z)Se$ grains : $c(z) = n(z)/(Se)$. Quelle est la forme de $\ln n(z)$ en fonction de $z$ ?

> [!INDICATION]
> Deux comptages suffisent : $H_b = (z_2-z_1)/\ln[n(z_1)/n(z_2)]$. Pour le caractère « infini » de $h_1$, comparer $h_1$ à $H_b$ (le modèle prévoit $H_b = k_BT_0/(m^*g)$ avec les constantes de l'énoncé).

#### Solution
Une tranche d'épaisseur $e$ et de section $S$, centrée en $z$, contient $n(z) = c(z)Se$ grains, donc $c(z) = n(z)/(Se)$. Les comptages suivent $n(z) = n_0\exp(-z/H_b)$ : $\ln n(z)$ est affine de $z$, de pente $-1/H_b$. Deux comptages à des altitudes $z_1 < z_2$ donnent :

$$\boxed{H_b^{\text{mes}} = \frac{z_2 - z_1}{\ln\left[n(z_1)/n(z_2)\right]}}$$

**Limite de la source** : les valeurs de la figure 1 ne sont pas lisibles dans l'extrait texte ; la valeur mesurée de $H_b$ ne peut pas être chiffrée ici. Le modèle, avec les constantes fournies et $T_0 = 293\ \mathrm{K}$, prévoit :

$$H_b = \frac{k_BT_0}{m^*g} \approx 6\times10^{-5}\ \mathrm{m} = 60\ \mu\mathrm{m}$$

La hauteur $h_1 = 100\ \mu\mathrm{m}$ du récipient donne $h_1/H_b \approx 1{,}6$ : la fraction du profil exponentiel située au-dessus de $h_1$ vaut $e^{-h_1/H_b} \approx 0{,}2$. **L'hypothèse « $h_1$ infinie » n'est pas satisfaite de façon précise : $h_1 = 100\ \mu\mathrm{m}$ est insuffisante**, elle tronque environ 20 % du profil.

> [!PIEGE]
> « Hauteur infinie » signifie $h_1 \gg H_b$, pas seulement $h_1$ grand en valeur absolue : ici $100\ \mu\mathrm{m}$ est du même ordre que $H_b \approx 60\ \mu\mathrm{m}$.

### Q14
> [!INDICATION]
> Inverser $H_b = k_BT_0/(m^*g)$ : $k_B = m^*gH_b/T_0$ avec $m^* = (\mu_b-\mu_e)V_b$. Quels postes d'incertitude pèsent sur cette mesure ?

#### Solution
De $H_b = k_BT_0/(m^*g)$ (Q11) :

$$\boxed{k_B = \frac{m^*g}{T_0}\,H_b^{\text{mes}} = \frac{(\mu_b-\mu_e)V_b g}{T_0}\,H_b^{\text{mes}}}$$

avec le préfacteur $m^*g/T_0 \approx 2{,}3\times10^{-19}\ \mathrm{J\,K^{-1}\,m^{-1}}$ ; la valeur expérimentale de $k_B$ exige la pente de la figure 1, illisible dans l'extrait. Causes d'erreurs expérimentales : fluctuations statistiques de comptage (loi de Poisson sur $n(z)$), étalonnage des altitudes $z$, dispersion des rayons des grains ($m^* \propto R_b^3$, sensibilité cubique), incertitudes sur $\mu_b - \mu_e$ et sur $V_b$, stabilité de $T_0$, courants de convection résiduels, troncature du profil à $h_1$ finie, épaisseur finie $e$ des tranches.

## Partie III — Le modèle de Langevin

Cette partie établit l'équation du mouvement brownien unidimensionnel et en déduit la loi de diffusion $\langle x^2\rangle = D_x t$. **Rappels de cours** : PFD avec frottement visqueux linéaire ; moyenne temporelle $\langle\cdot\rangle$ et hypothèse ergodique ($\langle df/dt\rangle = d\langle f\rangle/dt$) ; théorème d'équipartition : chaque degré de liberté de translation reçoit $\frac{1}{2}k_BT_0$ en moyenne ; dérivation d'un produit $d(xv)/dt = v^2 + x\,dv/dt$. L'énoncé admet $\langle xF_c\rangle = 0$ et $m_bu^2 = k_BT_0$.

### Q15
> [!INDICATION]
> PFD sur le grain selon $\vec e_x$, sans pesanteur : frottement $-\alpha\vec v$ et force des chocs $\vec F_c$.

> [!INDICATION]
> Sans $\vec F_c$, résoudre : le mouvement est exponentiellement amorti — avec quelle constante de temps?

#### Solution
Le PFD s'écrit :

$$\boxed{m_b\frac{dv}{dt} = -\alpha v + F_c}\tag{EL}$$

En l'absence de $\vec F_c$ : $v(t) = v(0)e^{-t/\tau}$ avec $\tau = m_b/\alpha \approx 9\times10^{-9}\ \mathrm{s}$ — tout mouvement initial s'amortirait en quelques dizaines de nanosecondes, **très vite**. C'est la force aléatoire des chocs qui entretient l'agitation.

### Q16
> [!INDICATION]
> Dériver le produit $xv$ par rapport au temps et utiliser $dx/dt = v$.

#### Solution
$$x\frac{dv}{dt} = \frac{d(xv)}{dt} - v^2$$

### Q17
> [!INDICATION]
> $u = \sqrt{\langle v^2\rangle}$ par définition. Que dit $m_bu^2 = k_BT_0$ sur l'énergie cinétique moyenne par degré de liberté ?

#### Solution
La vitesse quadratique moyenne est $u = \sqrt{\langle v^2\rangle}$. La relation $m_bu^2 = k_BT_0$ s'écrit $\frac{1}{2}m_b\langle v^2\rangle = \frac{1}{2}k_BT_0$ : c'est le **théorème d'équipartition de l'énergie** — chaque degré de liberté de translation reçoit en moyenne $\frac{1}{2}k_BT_0$, indépendamment de la masse de la particule. C'est pourquoi, à énergie cinétique fixée, les petites particules ont une vitesse d'agitation d'autant plus grande (mouvement brownien plus actif).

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

$$\boxed{\varphi(t) = \frac{k_BT_0}{\alpha}\left(1 - e^{-t/\tau}\right)}, \qquad \tau = \frac{m_b}{\alpha}$$

> [!METHODE]
> Technique de Langevin : multiplier l'équation du mouvement par la position avant de moyenner, pour faire apparaître $\langle xv\rangle = \frac{1}{2}d\langle x^2\rangle/dt$ et relier directement la force aléatoire (de moyenne nulle avec $x$) à la diffusion.

### Q19
> [!INDICATION]
> $d(x^2)/dt = 2xv$ : avec l'hypothèse ergodique, $d\langle x^2\rangle/dt = 2\varphi$. Intégrer avec $\varphi$ de Q18 et $\langle x^2\rangle(0) = 0$.

> [!INDICATION]
> Comparer $\tau$ aux temps d'observation (~30 s) : quel terme disparaît aux grands temps ? Identifier $D_x$.

#### Solution
De $d(x^2)/dt = 2xv$ et de l'hypothèse ergodique, avec $\psi(t) = \langle x^2\rangle$ :

$$\frac{d\psi}{dt} = 2\varphi$$

d'où, avec $\psi(0) = 0$ :

$$\psi(t) = \frac{2k_BT_0}{\alpha}\left[t - \tau\left(1 - e^{-t/\tau}\right)\right]$$

Aux temps d'observation ($t \sim 30\ \mathrm{s} \gg \tau \sim 10^{-8}\ \mathrm{s}$), le terme retranché, au plus égal à $\tau$, est négligeable devant $t$ :

$$\langle x^2\rangle \simeq D_x t$$

$$\boxed{D_x = \frac{2k_BT_0}{\alpha} \approx 2\times10^{-12}\ \mathrm{m^2\,s^{-1}}}$$

> [!PIEGE]
> Ne pas confondre $\langle x^2\rangle$ (carré de la position, moyenné) et $\langle x\rangle^2$ : c'est $\langle x^2\rangle$ qui croît linéairement en $t$ ; $\langle x\rangle$ reste nul par symétrie du mouvement brownien.

### Q20
> [!INDICATION]
> Sur la figure 2, $\langle x^2\rangle$ est tracée en fonction de $t$ : mesurer sa pente $p$, puis inverser $D_x = p = 2k_BT_0/\alpha$.

> [!INDICATION]
> Comparer à la valeur de $k_B$ obtenue par sédimentation (Q14) : les deux expériences doivent conduire au même $k_B$. Que conclut-on ?

#### Solution
Si $p$ désigne la pente expérimentale de $\langle x^2\rangle(t)$ (en $\mathrm{m^2\,s^{-1}}$) :

$$\boxed{k_B = \frac{\alpha p}{2T_0}}$$

**Limite de la source** : les points de la figure 2 n'étant pas lisibles dans l'extrait, la pente $p$ ne peut pas être mesurée ici ; le modèle prévoit avec les constantes fournies $p = D_x \approx 1{,}8\times10^{-12}\ \mathrm{m^2\,s^{-1}}$ à $T_0 = 293\ \mathrm{K}$ (20 °C). Comparaison : la sédimentation (Q14) donne $k_B = m^*gH_b/T_0$ et la diffusion $k_B = \alpha p/(2T_0)$ ; les deux expériences de Perrin conduisent à la **même valeur de $k_B$**, de l'ordre de $1{,}4\times10^{-23}\ \mathrm{J\,K^{-1}}$ (cohérente avec $R/N_A$), aux incertitudes près — ce qui corrobore le modèle de Langevin et l'hypothèse atomique.

## Partie IV — Observations optiques

Dernière partie, indépendante : le microscope à deux lentilles minces convergentes utilisé par Perrin. **Rappels de cours** : en conditions de Gauss (rayons paraxiaux), une lentille mince centrée est approximativement stigmatique et aplanétique ; formules de Newton (origines aux foyers) : $\overline{FA}\times\overline{F'A'} = -f'^2$ et grandissement $\gamma = -\overline{F'A'}/\overline{FA}$ ; un microscope est afocal quand l'image intermédiaire est dans le plan focal objet de l'oculaire, l'image finale est alors à l'infini ; puissance intrinsèque $P_i = \alpha'/AB$ en dioptries ($1\ \delta = 1\ \mathrm{m^{-1}}$).

### Q21
> [!INDICATION]
> Conditions de Gauss = rayons paraxiaux. Quelles sont les deux propriétés approchées d'une lentille mince centrée dans ces conditions ?

#### Solution
Les **conditions de Gauss** consistent à n'utiliser que des rayons paraxiaux : proches de l'axe optique et faiblement inclinés sur celui-ci. Au premier ordre, une lentille mince centrée vérifie :

- le **stigmatisme approché** : tous les rayons issus d'un point objet passent, à l'approximation, par un unique point image (ou leurs prolongements) ;
- l'**aplanétisme approché** : l'image d'un petit objet plan perpendiculaire à l'axe est un petit plan perpendiculaire à l'axe.

### Q22
> [!INDICATION]
> Tracer trois rayons issus de $B$ : parallèle à l'axe (passe par $F_1'$ après $L_1$), passant par $O_1$ (non dévié), passant par $F_1$ (parallèle à l'axe après $L_1$). Ils se coupent en $B_1$.

> [!INDICATION]
> Côté oculaire : $B_1$ étant dans le plan focal objet de $L_2$, les rayons issus de $B_1$ ressortent tous parallèles, dans la direction $B_1O_2$. L'image finale est à l'infini.

#### Solution
On place $A$ juste en amont de $F_1$, l'image intermédiaire $A_1B_1$ au voisinage de $F_2$ (plan focal objet de $L_2$). Schéma de principe, non à l'échelle :

```text
        L1 (f1' = 1 mm)                     L2 (f2' = 2 cm)
  B      |                                  |            ↗
  |\     |                                  |          ↗
  | \    |                                  |        ↗   ← rayons issus de B1,
  |  \   |                                  |      ↗       tous parallèles
──A──F1──O1─────────F1'──────Δ──────F2──────O2──────F2'──→ axe
       \ |                     \  B1      |    ↗
        \|                      \ |       |  ↗
         I (rayon BF1 → // axe)  \|       |↗
                                    A1 = F2 (plan focal objet de L2)
```

- rayon 1 : de $B$ parallèle à l'axe → passe par $F_1'$ après $L_1$ ;
- rayon 2 : de $B$ passant par $O_1$ → non dévié ;
- ces deux rayons se coupent en $B_1$ : image intermédiaire **réelle et renversée** ;
- rayon 3 : de $B$ passant par $F_1$ → parallèle à l'axe après $L_1$, passe aussi par $B_1$ ;
- côté $L_2$ : tous les rayons issus de $B_1$ ressortent parallèles entre eux, dans la direction du rayon $B_1O_2$ (non dévié). L'image finale $A_2B_2$ est à l'infini, vue sous l'angle $\alpha' \approx A_1B_1/f_2'$.

> [!METHODE]
> Tracé de rayons : choisir les rayons « gratuite » (parallèle à l'axe, par le centre optique, par le foyer), faire le tracé de l'objectif d'abord, puis traiter l'image intermédiaire comme l'objet de l'oculaire.

### Q23
> [!INDICATION]
> $A_1 = F_2$, donc $\overline{F_1'A_1} = \Delta$. Appliquer Newton à l'objectif : $\overline{F_1A}\times\Delta = -(f_1')^2$, d'où $\overline{AF_1} = (f_1')^2/\Delta$.

> [!INDICATION]
> Pourquoi l'image à l'infini intéresse-t-elle l'œil emmétrope ? Où se forme $A_1B_1$ ? Et si $AF_1 < 0$ ?

#### Solution
Avec $\overline{F_1'A_1} = \Delta$, la relation de Newton pour l'objectif donne :

$$\overline{AF_1} = \frac{(f_1')^2}{\Delta} = \frac{(10^{-3})^2}{0{,}15} \approx 6{,}7\times10^{-6}\ \mathrm{m} \approx 7\ \mu\mathrm{m}$$

C'est positif et très petit devant $f_1' = 1\ \mathrm{mm}$ : **l'objet est quasiment sur $F_1$, en amont** ($AF_1 > 0$). Observer une image à l'infini permet à un œil emmétrope de voir net **sans accommoder** (œil au repos). L'image intermédiaire $A_1B_1$ se forme dans le **plan focal objet de l'oculaire** (plan de $F_2$), réelle et renversée. Si $AF_1 < 0$ (objet entre $F_1$ et $O_1$), l'objectif donne une image **virtuelle, droite, en amont de l'objectif**.

### Q24
> [!INDICATION]
> Grandissement de l'objectif $\gamma_1 = -\Delta/f_1'$ (Newton) ; l'angle émergent vaut $\alpha' \approx |A_1B_1|/f_2'$ ; en déduire $P_i = \alpha'/AB$.

> [!INDICATION]
> Pour résoudre un grain de diamètre $2R_b$, il faut que l'angle sous lequel il est vu dépasse le seuil de l'œil (~1 minute d'arc) : $P_i \geq \varepsilon/(2R_b)$. Conclure.

#### Solution
Avec $\gamma_1 = -\Delta/f_1'$, on a $|A_1B_1| = (\Delta/f_1')AB$, et $\alpha' \approx |A_1B_1|/f_2'$ (image à l'infini). Donc :

$$P_i = \frac{\alpha'}{AB} = \frac{\Delta}{f_1'f_2'}$$

$$P_i = \frac{0{,}15}{10^{-3}\times2\times10^{-2}} = 7{,}5\times10^3\ \mathrm{m^{-1}} = 7{,}5\times10^3\ \text{dioptries}$$

Pour un grain de diamètre $2R_b = 0{,}4\ \mu\mathrm{m}$ et un œil emmétrope de seuil $\varepsilon \approx 1' \approx 2{,}9\times10^{-4}\ \mathrm{rad}$ :

$$P_i \geq \frac{\varepsilon}{2R_b} \approx 7\times10^2\ \delta$$

Le microscope de l'exemple fournit pour ce diamètre $\alpha' = P_i\times2R_b \approx 3\times10^{-3}\ \mathrm{rad} \approx 10' > 1'$. **Oui : un microscope usuel permet d'observer les grains avec un œil supposé emmétrope** (au sens du grossissement angulaire ; la résolution des détails dépend aussi de l'ouverture numérique et du contraste).

> [!PIEGE]
> La puissance intrinsèque se compte en dioptries ($1\ \delta = 1\ \mathrm{m^{-1}}$) : c'est un rapport angle/longueur, pas un grandissement sans dimension.

## Bilan

**Méthodes à retenir** :

- **Statique des fluides + gaz parfait** : bilan de forces sur une tranche + équation d'état locale → équation différentielle du premier ordre → profil exponentiel (loi barométrique), de longueur caractéristique $H = k_BT_0/(m_mg)$ (Q4–Q5). Le facteur de Boltzmann $\exp(-E_p/(k_BT_0))$ gouverne tous les équilibres thermiques (Q6–Q7, Q11).
- **Chute freinée de Stokes** : trois forces (poids, Archimède, $-\alpha\vec v$) ; masse apparente $m^* = (\mu_b-\mu_e)V_b$ ; vitesse limite $v_\ell = m^*g/\alpha$, constante de temps $\tau = m_b/\alpha$ (Q8–Q9).
- **Équilibre convection–diffusion** : flux total nul, loi de Fick → profil exponentiel $c(z) = c_0 e^{-z/H_b}$, $H_b = D/v_\ell$ ; identification à la forme de Boltzmann → relation d'Einstein $D = k_BT_0/(6\pi\eta R_b)$ (Q10–Q11). Conservation de $N$ : $c_0 = N/(SH_b)$ (Q12). Mesure de $k_B$ par la pente de $\ln n(z)$ (Q13–Q14).
- **Langevin** : multiplier (EL) par $x$ avant de moyenner ($\langle xF_c\rangle = 0$) → équation sur $\langle xv\rangle$ ; puis $\langle x^2\rangle' = 2\langle xv\rangle$ → $\langle x^2\rangle \simeq D_xt$ avec $D_x = 2k_BT_0/\alpha$ aux grands devant $\tau$ (Q15–Q19). Mesure de $k_B$ par la pente de $\langle x^2\rangle(t)$ (Q20).
- **Optique géométrique** : conditions de Gauss, formules de Newton, réglage afocal image à l'infini ($\overline{AF_1} = (f_1')^2/\Delta$), puissance intrinsèque $P_i = \Delta/(f_1'f_2')$ (Q21–Q24).

**Pré-requis à revoir** : équation d'état des gaz parfaits et statique des fluides ; PFD avec frottement visqueux linéaire et poussée d'Archimède ; équations différentielles linéaires du premier ordre ; loi de Fick et flux de particules ; moyennes et hypothèse ergodique, équipartition de l'énergie ; lentilles minces, formules de Newton, microscope afocal.

**Questions classiques transposables à d'autres sujets** : Q5 (loi barométrique, facteur de Boltzmann), Q9 (vitesse limite de Stokes), Q10–Q11 (profil de sédimentation et relation d'Einstein — lien direct avec la partie III : $D_x = 2D = 2v_\ell H_b$), Q18–Q19 (équation de Langevin et loi de diffusion $\langle x^2\rangle \propto t$), Q23–Q24 (réglage afocal et puissance d'un microscope).

**Limites** : les figures 1 et 2 de l'énoncé (comptages de Perrin) sont des images sans données lisibles dans l'extrait texte ; pour Q13, Q14 et Q20, la méthode de lecture graphique est donnée avec les prévisions déductibles du texte ($H_b \approx 60\ \mu\mathrm{m}$, pente $\approx 1{,}8\times10^{-12}\ \mathrm{m^2\,s^{-1}}$), sans inventer de valeur expérimentale ; la figure 3 est décrite en texte pour Q22.
