# Mines-Ponts PC — Physique 1 2021 · Corrigé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | mistral-large-4 | high · vitesse non renseignée | non renseignée | — |

## Présentation du sujet

Première épreuve de physique du concours Mines-Ponts, filière PC, session 2021 : durée 3 h, calculatrice et tout dispositif électronique interdits, énoncé de 6 pages et 24 questions réparties en quatre parties relativement indépendantes. Le sujet revient sur les expériences de Jean Perrin (1907–1909) qui ont décidé de la controverse atomiste : profil vertical d'un gaz parfait (partie I), sédimentation d'une émulsion de grains de gomme-gutte (partie II), modèle de Langevin du mouvement brownien et expériences de diffusion (partie III), puis microscope utilisé pour les observations (partie IV).

Données communes : grains sphériques de rayon $R_b = 0{,}2\ \mu\mathrm{m}$, de volume $V_b = 3{,}4\times10^{-20}\ \mathrm{m^3}$, de masse volumique $\mu_b = 1{,}2\times10^3\ \mathrm{kg\,m^{-3}}$ et de masse $m_b = 4{,}1\times10^{-17}\ \mathrm{kg}$ ; eau légèrement sucrée de masse volumique $\mu_e = 1{,}0\times10^3\ \mathrm{kg\,m^{-3}}$ et de viscosité dynamique $\eta = 1{,}2\times10^{-3}\ \mathrm{Pa\,s}$, d'où le coefficient de frottement $\alpha = 6\pi\eta R_b = 4{,}5\times10^{-9}\ \mathrm{kg\,s^{-1}}$ ; gaz de masse molaire $M = 30\ \mathrm{g\,mol^{-1}}$ ; $g = 9{,}8\ \mathrm{m\,s^{-2}}$, $k_B = 1{,}4\times10^{-23}\ \mathrm{J\,K^{-1}}$, $N_A = 6{,}0\times10^{23}\ \mathrm{mol^{-1}}$, $R = 8{,}3\ \mathrm{J\,K^{-1}\,mol^{-1}}$. On utilisera $A(z) = \exp(-z/H)$.

**Limite de la source** : l'extraction texte ne livre pas les figures 1 et 2 (comptages expérimentaux de Perrin) ni les dessins des figures 3 et 4. Pour Q13, Q14 et Q20, la méthode complète est donnée, appuyée sur les prévisions déductibles du texte ; pour Q22, le tracé des rayons est décrit en texte. Aucune valeur expérimentale n'est inventée.

## Partie I — Équilibre vertical d'un gaz à la température ambiante

### Q1
#### Solution

Prenons $T_0 = 293\ \mathrm{K}$ (20 °C) et $P_0 = 1{,}0\times10^5\ \mathrm{Pa}$ (1 bar). L'équation d'état du gaz parfait donne le volume molaire :

$$V_m = \frac{RT_0}{P_0} = \frac{8{,}3\times293}{1{,}0\times10^5} \approx 2{,}4\times10^{-2}\ \mathrm{m^3\,mol^{-1}}$$

Le récipient de volume $V$ contient $n = P_0V/(RT_0)$ moles, soit $nN_A$ molécules. Avec $R_m \approx 10^{-10}\ \mathrm{m}$ (100 pm), le volume cumulé des sphères moléculaires vaut $nN_A\frac{4}{3}\pi R_m^3$, d'où :

$$\boxed{\frac{V_{\text{sphères}}}{V} = \frac{N_A\,\frac{4}{3}\pi R_m^3}{V_m} \approx 1\times10^{-4}}$$

Le rapport ne dépend pas de $V$ : les molécules occupent environ un dix-millième du volume du récipient.

### Q2
#### Solution

Un **gaz parfait** est un ensemble de particules ponctuelles sans interaction mutuelle à distance ; les seules interactions sont des chocs, supposés élastiques, entre particules et sur les parois. Son équation d'état est $PV = nRT$. Les ordres de grandeur de Q1 justifient d'adopter ce modèle : fraction volumique $10^{-4} \ll 1$, et distance moyenne entre molécules $(V_m/N_A)^{1/3} \approx 3\ \mathrm{nm}$, très grande devant le diamètre moléculaire $2R_m \approx 0{,}2\ \mathrm{nm}$ — le gaz est très dilué.

### Q3
#### Solution

Pour une molécule de masse $m_m = M/N_A = 5{,}0\times10^{-26}\ \mathrm{kg}$, à l'altitude $z$ (origine de l'énergie potentielle au fond du récipient) :

$$E_{cm} = \frac{1}{2}m_m v^2$$

$$E_{pm}(z) = m_m g z$$

Sur la hauteur $h$ du récipient (quelques mètres), la variation d'énergie potentielle vaut $m_mgh \approx 1{,}5\times10^{-24}\ \mathrm{J}$, à comparer à l'énergie d'agitation thermique $k_BT_0 \approx 4{,}1\times10^{-21}\ \mathrm{J}$ (énergie cinétique moyenne de translation $\frac{3}{2}k_BT_0 \approx 6\times10^{-21}\ \mathrm{J}$). **L'agitation thermique domine de trois à quatre ordres de grandeur** : à température ambiante, le poids ne peut pas regrouper les molécules au fond du récipient, qui restent réparties dans tout le volume.

### Q4
#### Solution

À l'équilibre thermodynamique local, l'équation d'état s'écrit localement :

$$\rho(z) = \frac{MP(z)}{RT_0}$$

Bilan des forces verticales sur la tranche de gaz comprise entre $z$ et $z+dz$, de section $S$ (force de pression $P(z)S$ vers le haut en $z$, $P(z+dz)S$ vers le bas en $z+dz$, poids $\rho(z)gS\,dz$ vers le bas) :

$$P(z)S - P(z+dz)S - \rho(z)gS\,dz = 0$$

d'où la loi de la statique des fluides $dP/dz = -\rho g$, soit :

$$\boxed{\frac{dP}{dz} + \frac{Mg}{RT_0}P = 0}$$

### Q5
#### Solution

L'intégration avec $P(0) = P_0$ donne :

$$\boxed{\frac{P(z)}{P_0} = A(z) = \exp\!\left(-\frac{z}{H}\right)}$$

avec :

$$H = \frac{RT_0}{Mg} = \frac{k_BT_0}{m_m g}$$

$$H = \frac{1{,}4\times10^{-23}\times293}{5{,}0\times10^{-26}\times9{,}8} \approx 8{,}4\times10^{3}\ \mathrm{m} \approx 8\ \mathrm{km}$$

Sur $h \approx 3\ \mathrm{m}$, la chute relative de pression est $h/H \approx 3{,}6\times10^{-4}$, soit $\Delta P \approx 36\ \mathrm{Pa} \approx 4\times10^{-4}\ \mathrm{bar}$ : **non détectable avec un manomètre usuel**, qui mesure des pressions de l'ordre du bar à $10^{-2}$–$10^{-3}$ près. Dans l'eau liquide (quasi incompressible), $\Delta P = \mu_e gh \approx 3\times10^{4}\ \mathrm{Pa} \approx 0{,}3\ \mathrm{bar}$ sur la même hauteur : **tout à fait détectable**.

### Q6
#### Solution

Puisque $A(z) = \exp(-z/H)$, on peut écrire :

$$A(z) = \exp\!\left(-\frac{E(z)}{k_BT_0}\right)$$

ce qui identifie :

$$\boxed{E(z) = m_m g z}$$

$E(z)$ est **l'énergie potentielle de pesanteur d'une molécule à l'altitude $z$** (origine en $z = 0$). La loi $P(z) = P_0\exp(-E(z)/(k_BT_0))$ est la **loi de Boltzmann** : le peuplement relatif de deux tranches d'altitudes différentes est donné par le facteur de Boltzmann $\exp(-\Delta E/(k_BT_0))$ ; plus le coût énergétique de l'élévation est grand devant $k_BT_0$, plus la couche haute est dépeuplée. C'est la généralisation due à Boltzmann de la loi barométrique.

### Q7
#### Solution

La concentration molaire vaut $c_g(z) = n(z)/V = P(z)/(RT_0)$ (équation d'état). Donc :

$$\boxed{c_g(z) = c_{g0}A(z)}$$

$$c_{g0} = \frac{P_0}{RT_0} = \frac{1{,}0\times10^5}{8{,}3\times293} \approx 4\times10^{1}\ \mathrm{mol\,m^{-3}}$$

## Partie II — Étude d'un équilibre de sédimentation

### Q8
#### Solution

Bilan des forces sur un grain en chute lente dans l'eau sucrée :

- son poids : $m_b\vec g$ (vers le bas) ;
- la poussée d'Archimède : $-\mu_e V_b\vec g$ (vers le haut), opposée au poids du liquide déplacé ;
- le frottement visqueux de Stokes : $\vec f = -\alpha\vec v$.

### Q9
#### Solution

Notons $v > 0$ la vitesse scalaire de chute (le vecteur vitesse est $-v\,\vec e_z$, $\vec e_z$ étant ascendant). La projection du PFD sur la verticale descendante donne :

$$m_b\frac{dv}{dt} = m_bg - \mu_e V_b g - \alpha v = m^*g - \alpha v$$

avec :

$$\boxed{m^* = (\mu_b - \mu_e)V_b = (1{,}2-1{,}0)\times10^3 \times 3{,}4\times10^{-20} = 6{,}8\times10^{-18}\ \mathrm{kg}}$$

$m^*$ est la **masse apparente** : la résultante du poids et de la poussée d'Archimède s'écrit $m^*\vec g$, comme le poids d'une masse $m^*$ (la masse inertielle, elle, reste $m_b$). Avec $v(0) = 0$, la solution est :

$$v(t) = v_\ell\left(1 - e^{-t/\tau}\right)$$

avec la vitesse limite et la durée caractéristique du régime transitoire :

$$\boxed{v_\ell = \frac{m^*g}{\alpha}}$$

$$\boxed{\tau = \frac{m_b}{\alpha}}$$

$$v_\ell = \frac{6{,}8\times10^{-18}\times9{,}8}{4{,}5\times10^{-9}} \approx 1{,}5\times10^{-8}\ \mathrm{m\,s^{-1}}$$

$$\tau = \frac{4{,}1\times10^{-17}}{4{,}5\times10^{-9}} \approx 9\times10^{-9}\ \mathrm{s}$$

Ordres de grandeur : $v_\ell \sim 10^{-8}\ \mathrm{m\,s^{-1}}$ et $\tau \sim 10^{-8}\ \mathrm{s}$ — le régime permanent est atteint quasi instantanément.

### Q10
#### Solution

Unités : $\vec j_c$ et $\vec j_n$ sont des nombres de grains par unité d'aire et par unité de temps :

$$[j_c] = [j_n] = \mathrm{m^{-2}\,s^{-1}}$$

et, comme $j_n = -D\,dc/dz$ avec $[c] = \mathrm{m^{-3}}$ :

$$[D] = \mathrm{m^2\,s^{-1}}$$

À l'état d'équilibre macroscopique (température uniforme $T_0$, profil $c(z)$ indépendant du temps), il n'y a ni accumulation ni appauvrissement local, et aucun flux ne traverse le fond : le flux total est nul à toute hauteur :

$$\vec j_c + \vec j_n = \vec 0$$

Avec $\vec j_c = -c(z)v_\ell\,\vec e_z$ (convection descendante) et $\vec j_n = -D\frac{dc}{dz}\vec e_z$ (loi de Fick) :

$$D\frac{dc}{dz} + v_\ell c = 0$$

d'où, avec $c(0) = c_0$ :

$$\boxed{c(z) = c_0 A(z) = c_0\exp\!\left(-\frac{z}{H_b}\right)}$$

$$H_b = \frac{D}{v_\ell} = \frac{6\pi\eta R_b D}{m^*g}$$

### Q11
#### Solution

La résultante des forces conservatives (poids + poussée d'Archimède) sur un grain vaut $-m^*g\,\vec e_z$ ; son énergie potentielle, nulle en $z = 0$, est :

$$\boxed{E_p^*(z) = m^*gz}$$

L'équilibre s'écrit sous la forme de Boltzmann $A(z) = \exp(-E_p^*(z)/(k_BT_0))$, ce qui impose $H_b = k_BT_0/(m^*g)$. En rapprochant de $H_b = D/v_\ell = D\alpha/(m^*g)$ (Q10) :

$$\boxed{D = \frac{k_BT_0}{\alpha} = \frac{k_BT_0}{6\pi\eta R_b}}$$

$$D = \frac{1{,}4\times10^{-23}\times293}{4{,}5\times10^{-9}} \approx 9\times10^{-13}\ \mathrm{m^2\,s^{-1}}$$

(relation d'Einstein–Stokes).

### Q12
#### Solution

La conservation du nombre total de grains s'écrit $N = S\int_0^{h_1} c(z)\,dz$. Avec $h_1 \gg H_b$ (hauteur supposée infinie) :

$$N = Sc_0H_b$$

$$\boxed{c_0 = \frac{N}{SH_b}}$$

### Q13
#### Solution

Une tranche d'épaisseur $e$ et de section $S$, centrée en $z$, contient $n(z) = c(z)Se$ grains, donc :

$$c(z) = \frac{n(z)}{Se}$$

Comme $c(z) = c_0\exp(-z/H_b)$, les comptages suivent $n(z) = n_0\exp(-z/H_b)$ : $\ln n(z)$ est affine de $z$, de pente $-1/H_b$. Deux comptages à des altitudes $z_1 < z_2$ donnent donc :

$$\boxed{H_b^{\text{mes}} = \frac{z_2 - z_1}{\ln\left[n(z_1)/n(z_2)\right]}}$$

**Limite de la source** : les valeurs de la figure 1 ne sont pas lisibles dans l'extrait texte ; la valeur mesurée de $H_b$ ne peut pas être chiffrée ici. Le modèle, avec les constantes fournies et $T_0 = 293\ \mathrm{K}$, prévoit :

$$H_b = \frac{k_BT_0}{m^*g} \approx 6\times10^{-5}\ \mathrm{m} = 60\ \mu\mathrm{m}$$

La hauteur $h_1 = 100\ \mu\mathrm{m}$ du récipient donne $h_1/H_b \approx 1{,}6$ : la fraction du profil exponentiel située au-dessus de $h_1$ vaut $e^{-h_1/H_b} \approx 0{,}2$. **L'hypothèse « $h_1$ infinie » n'est pas satisfaite de façon précise : $h_1 = 100\ \mu\mathrm{m}$ est insuffisante**, elle tronque environ 20 % du profil.

### Q14
#### Solution

De $H_b = k_BT_0/(m^*g)$ (Q11), la mesure de sédimentation fournit :

$$\boxed{k_B = \frac{m^*g}{T_0}\,H_b^{\text{mes}} = \frac{(\mu_b-\mu_e)V_b g}{T_0}\,H_b^{\text{mes}}}$$

avec le préfacteur $m^*g/T_0 = 6{,}8\times10^{-18}\times9{,}8/293 \approx 2{,}3\times10^{-19}\ \mathrm{J\,K^{-1}\,m^{-1}}$ ; la valeur expérimentale de $k_B$ exige la pente de la figure 1, illisible dans l'extrait. Causes d'erreurs expérimentales : fluctuations statistiques de comptage (loi de Poisson sur $n(z)$), étalonnage des altitudes $z$, dispersion des rayons des grains ($m^* \propto R_b^3$, sensibilité cubique), incertitudes sur $\mu_b - \mu_e$ et sur $V_b$, stabilité de la température $T_0$, courants de convection résiduels, troncature du profil à $h_1$ finie, épaisseur finie $e$ des tranches.

## Partie III — Le modèle de Langevin

### Q15
#### Solution

Langevin néglige la pesanteur et tient compte du frottement visqueux et de la force aléatoire des chocs $\vec F_c = F_c\vec e_x$. Le PFD sur le grain (masse $m_b$, vitesse $\vec v = v\vec e_x$) s'écrit :

$$\boxed{m_b\frac{dv}{dt} = -\alpha v + F_c}\tag{EL}$$

En l'absence de $\vec F_c$ : $v(t) = v(0)e^{-t/\tau}$ avec $\tau = m_b/\alpha \approx 9\times10^{-9}\ \mathrm{s}$ — tout mouvement initial s'amortirait en quelques dizaines de nanosecondes, **très vite**.

### Q16
#### Solution

Par dérivation du produit et avec $dx/dt = v$ :

$$x\frac{dv}{dt} = \frac{d(xv)}{dt} - v^2$$

### Q17
#### Solution

La vitesse quadratique moyenne est $u = \sqrt{\langle v^2\rangle}$. La relation $m_bu^2 = k_BT_0$ s'écrit $\frac{1}{2}m_b\langle v^2\rangle = \frac{1}{2}k_BT_0$ : c'est le **théorème d'équipartition de l'énergie** — chaque degré de liberté de translation reçoit en moyenne $\frac{1}{2}k_BT_0$, indépendamment de la masse de la particule. C'est pourquoi, à énergie cinétique fixée, les petites particules ont une vitesse d'agitation d'autant plus grande (mouvement brownien plus actif).

### Q18
#### Solution

Multiplions (EL) par $x$ et prenons la moyenne temporelle. Avec Q16 :

$$m_b\frac{d\langle xv\rangle}{dt} - m_b\langle v^2\rangle = -\alpha\langle xv\rangle + \langle xF_c\rangle$$

L'hypothèse de Langevin donne $\langle xF_c\rangle = 0$, et $\langle v^2\rangle = u^2 = k_BT_0/m_b$. En posant $\varphi(t) = \langle xv\rangle$ (hypothèse ergodique : la moyenne temporelle est traitée comme une fonction du temps) :

$$m_b\frac{d\varphi}{dt} + \alpha\varphi = k_BT_0$$

Équation du premier ordre à coefficients constants ; avec $\varphi(0) = 0$ (le grain est en $O$ à $t = 0$) :

$$\boxed{\varphi(t) = \frac{k_BT_0}{\alpha}\left(1 - e^{-t/\tau}\right)}, \qquad \tau = \frac{m_b}{\alpha}$$

### Q19
#### Solution

De $d(x^2)/dt = 2xv$ et de l'hypothèse ergodique, avec $\psi(t) = \langle x^2\rangle$ :

$$\frac{d\psi}{dt} = 2\varphi$$

Comme $\psi(0) = 0$, l'intégration avec $\varphi$ de Q18 donne :

$$\psi(t) = \frac{2k_BT_0}{\alpha}\left[t - \tau\left(1 - e^{-t/\tau}\right)\right]$$

Aux temps d'observation ($t \sim 30\ \mathrm{s} \gg \tau \sim 10^{-8}\ \mathrm{s}$), le terme retranché, au plus égal à $\tau$, est négligeable devant $t$ :

$$\langle x^2\rangle \simeq D_x t$$

$$\boxed{D_x = \frac{2k_BT_0}{\alpha} \approx 2\times10^{-12}\ \mathrm{m^2\,s^{-1}}}$$

### Q20
#### Solution

Si $p$ désigne la pente expérimentale de $\langle x^2\rangle$ en fonction de $t$ (en $\mathrm{m^2\,s^{-1}}$), alors $D_x = p$ et :

$$\boxed{k_B = \frac{\alpha p}{2T_0}}$$

**Limite de la source** : les points de la figure 2 n'étant pas lisibles dans l'extrait, la pente $p$ ne peut pas être mesurée ici ; le modèle prévoit avec les constantes fournies $p = D_x \approx 1{,}8\times10^{-12}\ \mathrm{m^2\,s^{-1}}$ à $T_0 = 293\ \mathrm{K}$ (20 °C). Comparaison : la sédimentation (Q14) donne $k_B = m^*gH_b/T_0$ et la diffusion $k_B = \alpha p/(2T_0)$ ; les deux expériences de Perrin conduisent à la **même valeur de $k_B$**, de l'ordre de $1{,}4\times10^{-23}\ \mathrm{J\,K^{-1}}$ (cohérente avec $R/N_A$), aux incertitudes expérimentales près — ce qui corrobore le modèle de Langevin et l'hypothèse atomique.

## Partie IV — Observations optiques

### Q21
#### Solution

Les **conditions de Gauss** consistent à n'utiliser que des rayons paraxiaux : proches de l'axe optique et faiblement inclinés sur celui-ci. Au premier ordre, une lentille mince centrée vérifie alors deux propriétés :

- le **stigmatisme approché** : tous les rayons issus d'un point objet passent, à l'approximation, par un unique point image (ou leurs prolongements) ;
- l'**aplanétisme approché** : l'image d'un petit objet plan perpendiculaire à l'axe est un petit plan perpendiculaire à l'axe.

### Q22
#### Solution

On place $A$ juste en amont de $F_1$ ($|\overline{AO_1}|$ légèrement supérieur à $f_1'$), l'image intermédiaire $A_1B_1$ se formant au voisinage de $F_2$, réglée dans le plan focal objet de $L_2$ pour que l'image finale soit à l'infini. Tracé (schéma de principe, non à l'échelle) :

```text
        L1 (f1' = 1 mm)                     L2 (f2' = 2 cm)
  B      |                                  |            ↗
  |\     |                                  |          ↗
  | \    |                                  |        ↗   ← rayons issus de B1,
  |  \   |                                  |      ↗       tous parallèles
──A──F1──O1─────────F1'──────Δ──────F2──────O2──────F2'──→ axe
       \ |                     \  B1      |    ↗
        \|                      \ |       |  ↗
         I (rayon BF1 → // axe)   \|       |↗
                                    A1 = F2 (plan focal objet de L2)
```

- rayon 1 : de $B$ parallèle à l'axe, il passe par $F_1'$ après $L_1$ ;
- rayon 2 : de $B$ passant par $O_1$, il n'est pas dévié ;
- ces deux rayons se coupent en $B_1$ : image intermédiaire **réelle et renversée** de $B$ (de même $A_1$ pour $A$, sur l'axe) ;
- rayon 3 : de $B$ passant par $F_1$, il ressort de $L_1$ parallèle à l'axe et passe aussi par $B_1$ (cohérence du stigmatisme approché) ;
- côté oculaire : $B_1$ étant dans le plan focal objet de $L_2$, tous les rayons issus de $B_1$ ressortent de $L_2$ **parallèles entre eux**, dans la direction du rayon $B_1O_2$ (non dévié). L'image finale $A_2B_2$ est à l'infini, vue sous l'angle $\alpha' \approx A_1B_1/f_2'$.

### Q23
#### Solution

L'image intermédiaire étant dans le plan focal objet de $L_2$ ($A_1 = F_2$), on a $\overline{F_1'A_1} = \Delta$. La relation de conjugaison de Newton pour l'objectif, $\overline{F_1A}\times\overline{F_1'A_1} = -(f_1')^2$, donne :

$$\overline{AF_1} = \frac{(f_1')^2}{\Delta} = \frac{(10^{-3})^2}{0{,}15} \approx 6{,}7\times10^{-6}\ \mathrm{m} \approx 7\ \mu\mathrm{m}$$

C'est positif et très petit devant $f_1' = 1\ \mathrm{mm}$ : **l'objet $AB$ est quasiment sur le foyer objet $F_1$, tout en restant en amont** ($AF_1 > 0$). Observer une image à l'infini permet à un observateur dont la vision n'a pas de défaut (œil emmétrope) de voir net **sans accommoder**, l'œil étant au repos. L'image intermédiaire $A_1B_1$ se forme dans le **plan focal objet de l'oculaire** (le plan de $F_2$). Si $AF_1 < 0$ (objet réel placé entre $F_1$ et $O_1$), l'objectif en donne une image **virtuelle, droite, située en amont de l'objectif** — et non plus dans le plan de $F_2$.

### Q24
#### Solution

Le grandissement transversal de l'objectif vaut $\gamma_1 = -\Delta/f_1'$ (formules de Newton), donc $|A_1B_1| = (\Delta/f_1')\,AB$. L'oculaire formant l'image finale à l'infini, l'angle sous lequel l'objet est vu en sortie de l'instrument est $\alpha' \approx |A_1B_1|/f_2'$. Par définition de la puissance intrinsèque $P_i = \alpha'/AB$ :

$$P_i = \frac{\Delta}{f_1'f_2'}$$

$$P_i = \frac{0{,}15}{10^{-3}\times2\times10^{-2}} = 7{,}5\times10^3\ \mathrm{m^{-1}} = 7{,}5\times10^3\ \text{dioptries}$$

Pour qu'un grain de gomme-gutte, de diamètre $2R_b = 0{,}4\ \mu\mathrm{m}$, soit vu sous un angle au moins égal au seuil de résolution angulaire d'un œil emmétrope (usuellement $\varepsilon \approx 1' \approx 2{,}9\times10^{-4}\ \mathrm{rad}$), il faut :

$$P_i \geq \frac{\varepsilon}{2R_b} \approx \frac{2{,}9\times10^{-4}}{4\times10^{-7}} \approx 7\times10^2\ \delta$$

Le microscope de l'exemple fournit pour ce diamètre un angle $\alpha' = P_i\times2R_b \approx 3\times10^{-3}\ \mathrm{rad} \approx 10'$, supérieur au seuil. **Oui : un microscope usuel permet d'observer les grains avec un œil supposé emmétrope** (au sens du grossissement angulaire ; la résolution effective des détails dépend en outre de l'ouverture numérique de l'objectif et du contraste).

## Bilan

- **Partie I (gaz parfait)** : loi barométrique $P(z) = P_0\exp(-z/H)$ avec $H = k_BT_0/(m_mg) \approx 8\ \mathrm{km}$ ; facteur de Boltzmann $A(z) = \exp(-E_p(z)/(k_BT_0))$ où $E_p(z) = m_mgz$ ; $c_g(z) = c_{g0}A(z)$ avec $c_{g0} = P_0/(RT_0) \approx 41\ \mathrm{mol\,m^{-3}}$. Sur 3 m : $\Delta P \approx 36\ \mathrm{Pa}$ dans le gaz (indécelable au manomètre usuel), $\approx 0{,}3\ \mathrm{bar}$ dans l'eau (détectable).
- **Partie II (sédimentation)** : chute de Stokes, masse apparente $m^* = (\mu_b-\mu_e)V_b = 6{,}8\times10^{-18}\ \mathrm{kg}$, $v_\ell = m^*g/\alpha \approx 1{,}5\times10^{-8}\ \mathrm{m\,s^{-1}}$, $\tau = m_b/\alpha \approx 9\ \mathrm{ns}$ ; profil $c(z) = c_0\exp(-z/H_b)$ avec $H_b = D/v_\ell = k_BT_0/(m^*g) \approx 60\ \mu\mathrm{m}$ ; relation d'Einstein $D = k_BT_0/(6\pi\eta R_b) \approx 9\times10^{-13}\ \mathrm{m^2\,s^{-1}}$ ; $c_0 = N/(SH_b)$ ; mesure $k_B = m^*gH_b/T_0$ ; $h_1 = 100\ \mu\mathrm{m}$ est insuffisant ($h_1/H_b \approx 1{,}6$, profil tronqué à ~20 %).
- **Partie III (Langevin)** : équation $m_b\dot v = -\alpha v + F_c$ ; $\varphi = \langle xv\rangle = (k_BT_0/\alpha)(1-e^{-t/\tau})$ ; $\langle x^2\rangle = (2k_BT_0/\alpha)[t-\tau(1-e^{-t/\tau})] \simeq D_xt$ avec $D_x = 2k_BT_0/\alpha \approx 2\times10^{-12}\ \mathrm{m^2\,s^{-1}}$ ; mesure $k_B = \alpha p/(2T_0)$. Lien avec la partie II : $D_x = 2D = 2v_\ell H_b$, les deux expériences donnent le même $k_B$.
- **Partie IV (microscope)** : réglage afocal image finale à l'infini, $\overline{AF_1} = (f_1')^2/\Delta \approx 7\ \mu\mathrm{m}$, puissance intrinsèque $P_i = \Delta/(f_1'f_2') \approx 7{,}5\times10^3\ \delta$ ; condition d'observation des grains $P_i \geq \varepsilon/(2R_b) \approx 7\times10^2\ \delta$ : vérifiée pour un microscope usuel et un œil emmétrope.
- **Limites** : figures 1 et 2 illisibles dans l'extrait texte — pour Q13, Q14 et Q20, méthode complète et prévisions du modèle données, valeurs expérimentales non inventées ; figure 3 (schéma du microscope) décrite en texte pour Q22.
