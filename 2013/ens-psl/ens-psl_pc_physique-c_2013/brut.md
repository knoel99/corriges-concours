# ENS-PSL PC — Physique C 2013 · Corrigé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | GPT-6.2 Sol | max · standard | non renseignée | — |

## Présentation du sujet

Cette épreuve de six heures, avec calculatrice autorisée, porte sur la mesure de la constante de gravitation $G$. Le préambule compare la gravitation et l’électrostatique. Les quatre parties, largement indépendantes, étudient successivement le pendule de torsion, la gravimétrie différentielle, le gravimètre supraconducteur et le gravimètre atomique.

## Préambule — Comparaison entre interaction électromagnétique et gravitationnelle

### Q1

#### Solution

Les quatre interactions fondamentales sont **la gravitation, l’interaction électromagnétique, l’interaction nucléaire forte et l’interaction nucléaire faible**.

### Q2

#### Solution

Soit $\vec u_r$ le vecteur unitaire dirigé du proton vers l’électron. Les charges étant de signes opposés, la force exercée sur l’électron est attractive.

$$
\boxed{\vec F_{\mathrm C}=-\frac{e^2}{4\pi\varepsilon_0 r^2}\vec u_r}
$$

```text
       sens de u_r →
proton ●──────────────● électron
                      ← force de Coulomb
```

### Q3

#### Solution

Avec le même vecteur unitaire, la gravitation est attractive.

$$
\boxed{\vec F_{\mathrm g}=-\frac{Gm_em_p}{r^2}\vec u_r}
$$

```text
proton ●──────────────● électron
                      ← force gravitationnelle
```

### Q4

#### Solution

Le coefficient $e^2/(4\pi\varepsilon_0)$ a la dimension d’une force multipliée par une longueur au carré. Le produit $\hbar c$ a la même dimension, celle d’une énergie multipliée par une longueur.

$$
\boxed{\alpha=\frac{e^2}{4\pi\varepsilon_0\hbar c}}
$$

$$
\alpha\simeq 7{,}31\times10^{-3}
$$

### Q5

#### Solution

Dans la loi de Newton, le coefficient jouant le rôle de $e^2/(4\pi\varepsilon_0)$ est $Gm_em_p$.

$$
\boxed{\alpha_g=\frac{Gm_em_p}{\hbar c}}
$$

$$
\alpha_g\simeq3{,}23\times10^{-42}
$$

Le rapport entre les deux intensités vaut $\alpha_g/\alpha\simeq4{,}41\times10^{-40}$. La gravitation est donc négligeable à l’échelle du couple proton–électron.

### Q6

#### Solution

Les deux forces ont le même sens et la même loi en $1/r^2$. Elles s’additionnent.

$$
\boxed{\vec F_{\mathrm{tot}}=-\frac{\hbar c}{r^2}(\alpha+\alpha_g)\vec u_r}
$$

La gravitation revient à remplacer $\alpha$ par $\alpha+\alpha_g$ dans ce modèle.

### Q7

#### Solution

Pour des niveaux $E_n=-A\alpha^2/n^2$, où $A$ est indépendant de $\alpha$, l’énergie émise lors de la transition vaut $3A\alpha^2/4$. La fréquence est donc proportionnelle à $\alpha^2$. Au premier ordre en $\alpha_g/\alpha$,

$$
\boxed{\frac{\delta\nu}{\nu}\simeq2\frac{\alpha_g}{\alpha}}
$$

$$
\frac{\delta\nu}{\nu}\simeq8{,}8\times10^{-40}
$$

La fréquence augmente. Cet écart est hors de portée d’une mesure spectroscopique.

### Q8

#### Solution

Le flux de $\vec E$ à travers une surface fermée $\Sigma$, orientée vers l’extérieur, vaut la charge algébrique intérieure divisée par $\varepsilon_0$.

$$
\boxed{\oiint_\Sigma\vec E\cdot\mathrm d\vec S=\frac{Q_{\mathrm{int}}}{\varepsilon_0}}
$$

### Q9

#### Solution

Le flux sortant du champ d’une masse ponctuelle $M$ à travers une sphère centrée sur cette masse vaut $-4\pi GM$. La superposition et le théorème de Gauss donnent, pour une distribution quelconque,

$$
\boxed{\oiint_\Sigma\vec g\cdot\mathrm d\vec S=-4\pi G M_{\mathrm{int}}}
$$

Sous forme locale, $\nabla\cdot\vec g=-4\pi G\rho$.

## Partie I — Détermination de $G$ à l’aide d’un pendule de torsion

### Q10

#### Solution

On oriente l’axe $Oz$ de sorte que l’attraction des deux sphères produise un moment positif. La figure place chaque sphère proche presque à la perpendiculaire de la tige à vide.

L’hypothèse $l|\theta|\ll d$ permet de prendre une séparation proche de $d$ et une force perpendiculaire à la tige au premier ordre utile. Son moment suivant l’axe vaut alors $GMml/d^2$ par extrémité.

La sphère éloignée est à une distance de l’ordre de $2l$. Puisque $l\gg d$, sa force est plus faible que celle de la sphère proche d’un facteur de l’ordre de $(d/l)^2$. Son bras de levier est au plus $l$.

Le couple des deux attractions proches s’équilibre avec le couple de rappel.

$$
k\theta\simeq\frac{2GMml}{d^2}
$$

$$
\boxed{\theta\simeq\frac{2GMml}{kd^2}}
$$

### Q11

#### Solution

Avec la formule de Q10 et $d=0{,}20\,\mathrm m$,

$$
\boxed{\theta\simeq1{,}2\times10^{-3}\,\mathrm{rad}}
$$

Le déplacement $l\theta$ vaut environ $1{,}2\,\mathrm{mm}$, petit devant la séparation de $20\,\mathrm{cm}$. Le rapport $d/l$ vaut $0{,}20$.

### Q12

#### Solution

Chaque masse ponctuelle se trouve à distance $l$ de l’axe. Leurs moments d’inertie s’ajoutent.

$$
\boxed{I=2ml^2}
$$

### Q13

#### Solution

On mesure la raideur de torsion $k$ par la période $T_{\mathrm{tor}}$ des petites oscillations libres, avec les sphères d’attraction éloignées. En négligeant l’amortissement, l’équation est $I\ddot\theta=-k\theta$.

$$
k=\frac{4\pi^2 I}{T_{\mathrm{tor}}^2}
$$

En reportant dans l’équilibre de Q10 et en utilisant Q12, la masse $m$ s’élimine.

$$
\boxed{G\simeq\frac{4\pi^2l d^2\theta}{M T_{\mathrm{tor}}^2}}
$$

### Q14

#### Solution

Pour le pendule pesant de longueur $l$ aux petits angles,

$$
g=\frac{4\pi^2l}{T^2}
$$

Dans le modèle sphérique de la Terre, en assimilant la pesanteur à l’attraction terrestre de surface, $g=GM_T/R_T^2$. Le quotient de la mesure de $g$ par celle de $G$ donne

$$
\boxed{M_T\simeq\frac{M R_T^2}{d^2\theta}\left(\frac{T_{\mathrm{tor}}}{T}\right)^2}
$$

### Q15

#### Solution

Les deux centres des sphères occupent $\vec R$ et $-\vec R$. En prenant le potentiel nul à l’infini, on somme les potentiels par unité de masse.

$$
\boxed{V(\vec r)=-GM\left(\frac{1}{\lVert\vec r-\vec R\rVert}+\frac{1}{\lVert\vec r+\vec R\rVert}\right)}
$$

### Q16

#### Solution

Le potentiel est invariant par **rotation autour de l’axe des sphères**. Le plan médiateur des deux centres est un plan de symétrie. L’inversion $\vec r\mapsto-\vec r$ échange les deux termes de Q15 et laisse donc le potentiel invariant.

### Q17

#### Solution

Pour $r<R$, on applique le formulaire avec $\eta=r/R$ et $x=\cos\gamma$ pour la sphère en $\vec R$. Pour la sphère opposée, l’argument est $-\cos\gamma$. Le coefficient de $-r^n/R^{n+1}$ s’écrit

$$
a_n(\gamma)=GM\bigl(1+(-1)^n\bigr)P_n(\cos\gamma)
$$

$$
\boxed{a_{2p}(\gamma)=2GM P_{2p}(\cos\gamma)}
$$

$$
\boxed{a_{2p+1}(\gamma)=0}
$$

### Q18

#### Solution

Les termes d’ordre zéro et deux du développement en $r/R$ sont

$$
V(\gamma,r)=-\frac{2GM}{R}-\frac{GM r^2}{R^3}(3\cos^2\gamma-1)+O\left(\frac{GM r^4}{R^5}\right)
$$

En posant $V_0(r)=-2GM/R+GM r^2/R^3$, on obtient à l’ordre demandé

$$
\boxed{V(\gamma,r)\simeq V_0(r)-\frac{3G}{2}Q r^2\cos^2\gamma}
$$

$$
\boxed{Q=\frac{2M}{R^3}}
$$

### Q19

#### Solution

Les extrémités sont à la même distance $l$ de $O$. Leurs angles avec $\vec R$ diffèrent de $\pi$ et donnent le même carré du cosinus. La somme des deux énergies potentielles $mV$ vaut

$$
\boxed{E_p(\phi)\simeq E_0-\frac{3G}{2}qQ\cos^2\phi}
$$

Ici $E_0=2mV_0(l)$ et **$q=2ml^2$**.

### Q20

#### Solution

Le moment suivant $Oz$ est l’opposé de la dérivée de l’énergie potentielle par rapport à $\phi$.

$$
\boxed{\vec\Gamma_g=-\frac{3G}{2}qQ\sin(2\phi)\vec e_z}
$$

Une petite déviation positive par rapport à l’alignement produit ainsi un moment négatif.

### Q21

#### Solution

Les deux masses du pendule sont opposées et égales, donc leur premier moment de masse autour de $O$ est nul. De plus, le potentiel des sphères est pair en $\vec r$. Son terme linéaire en position est nul et **aucun moment dipolaire du pendule ne peut s’y coupler**.

### Q22

#### Solution

Dans $\mathcal R'$, la force d’inertie d’entraînement est l’opposé de la masse multipliée par l’accélération d’entraînement. La force de Coriolis dépend de la vitesse relative $\vec v$.

$$
\boxed{\vec F_e=-m\vec a_e}
$$

$$
\boxed{\vec F_c=-2m\vec\omega\times\vec v}
$$

### Q23

#### Solution

L’accélération d’entraînement est l’accélération, vue du laboratoire, du point qui coïncide à l’instant considéré avec la particule et reste fixe dans $\mathcal R'$. L’origine $O$ étant fixe, elle se compose des termes centripète et tangentiel.

$$
\boxed{\vec a_e=-l\omega^2\vec u_r+l\dot\omega\vec u_\theta}
$$

Pour la particule, $\vec v=l\dot\theta\vec u_\theta$. Les forces en résultent.

$$
\vec F_e=ml\omega^2\vec u_r-ml\dot\omega\vec u_\theta
$$

$$
\vec F_c=2ml\omega\dot\theta\vec u_r
$$

Pour $\dot\omega>0$, la composante tangentielle de $\vec F_e$ s’oppose à $\vec u_\theta$. Le dessin prend le cas $\omega\dot\theta>0$. La force de Coriolis s’inverse si ce produit devient négatif.

```text
                     ↑ u_θ
O ──────────────── m ●────→ u_r, force centrifuge, F_c
                     └──↘ F_e
                     ↓ composante tangentielle de F_e
```

### Q24

#### Solution

Les forces radiales ont un moment nul autour de $Oz$. La composante tangentielle d’entraînement a pour moment $-ml^2\dot\omega$ par masse. Les deux moments ont le même signe.

$$
\boxed{\vec\Gamma_{\mathrm{in}}=-I\dot\omega\vec e_z}
$$

### Q25

#### Solution

Dans le référentiel tournant, les moments selon $Oz$ sont le rappel élastique, le moment des sphères et le moment d’inertie d’entraînement. Le théorème du moment cinétique donne

$$
\boxed{I\ddot\theta=-k\theta-\frac{3G}{2}qQ\sin(2\phi)-I\dot\omega}
$$

### Q26

#### Solution

L’asservissement impose $\theta=0$ en permanence. Le rappel du fil disparaît et le pendule tourne avec le moteur. Avec $\phi(0)=0$, son angle dans le laboratoire est

$$
\phi(t)=\omega_0 t+\int_0^t\delta\omega(s)\,\mathrm ds
$$

L’équation intégro-différentielle s’obtient en prenant le moment résultant nul dans le référentiel tournant.

$$
\boxed{\frac{\mathrm d\delta\omega}{\mathrm dt}=-\frac{3GqQ}{2I}\sin\left(2\omega_0t+2\int_0^t\delta\omega(s)\,\mathrm ds\right)}
$$

### Q27

#### Solution

À l’ordre zéro en $\varepsilon=GQq/(I\omega_0^2)$, $\delta\omega$ est constante. Sa moyenne étant nulle, cette constante vaut zéro. Pour le premier ordre, ce résultat s’injecte dans le sinus puisque son coefficient est déjà d’ordre un.

$$
\frac{\mathrm d\delta\omega}{\mathrm dt}\simeq-\frac{3GqQ}{2I}\sin(2\omega_0t)
$$

En intégrant, la moyenne nulle élimine la constante additive.

$$
\boxed{\delta\omega(t)\simeq\delta\omega_0\cos(\omega_m t)}
$$

$$
\boxed{\delta\omega_0=\frac{3GqQ}{4I\omega_0}}
$$

$$
\boxed{\omega_m=2\omega_0}
$$

### Q28

#### Solution

L’amplitude mesurée donne la constante gravitationnelle à l’ordre retenu.

$$
\boxed{G\simeq\frac{4I\omega_0\delta\omega_0}{3qQ}}
$$

Pour les deux masses ponctuelles du pendule, $q=I$. Pour les deux sphères attractrices, $Q=2M/R^3$.

$$
\boxed{G\simeq\frac{2R^3\omega_0\delta\omega_0}{3M}}
$$

### Q29

#### Solution

Un élément de la plaque a pour masse $\sigma(X,Z)\,\mathrm dX\,\mathrm dZ$. Sa distance à l’axe vertical vaut $|X|$. En notant $\mathcal S$ la surface de la plaque,

$$
\boxed{I=\iint_{\mathcal S}X^2\sigma(X,Z)\,\mathrm dX\,\mathrm dZ}
$$

### Q30

#### Solution

La projection de $\vec r$ sur l’axe horizontal des sphères vaut $X\cos\phi$, où $\phi$ est l’angle de cet axe avec l’horizontale de la plaque. Dans Q18, on remplace donc $r^2\cos^2\gamma$ par $X^2\cos^2\phi$. Comme $r=\sqrt{X^2+Z^2}$, l’énergie élémentaire au même ordre est

$$
\boxed{\mathrm dE_p\simeq\left[V_0(r)-\frac{3G}{2}QX^2\cos^2\phi\right]\sigma(X,Z)\,\mathrm dX\,\mathrm dZ}
$$

### Q31

#### Solution

Le terme $V_0(r)$ s’intègre en une constante $E_0$ indépendante de l’orientation.

$$
E_p(\phi)\simeq E_0-\frac{3G}{2}Q\cos^2\phi\iint_{\mathcal S}X^2\sigma(X,Z)\,\mathrm dX\,\mathrm dZ
$$

L’intégrale est à la fois le coefficient $q$ de l’énergie et le moment d’inertie de Q29.

$$
\boxed{\frac{I}{q}=1}
$$

### Q32

#### Solution

Pour la plaque, $q/I=1$ et la formule de Q28 donne

$$
\delta\omega_0\simeq\frac{3GM}{2R^3\omega_0}
$$

$$
\boxed{\delta\omega_0\simeq8{,}65\times10^{-6}\,\mathrm{rad\,s^{-1}}}
$$

Cela correspond à une période $\pi/\omega_0\simeq157\,\mathrm s$ et à une amplitude d’accélération $2\omega_0\delta\omega_0\simeq3{,}46\times10^{-7}\,\mathrm{rad\,s^{-2}}$. Le tracé du sujet montre une période compatible et une amplitude de l’ordre de $5\times10^{-7}\,\mathrm{rad\,s^{-2}}$.

### Q33

#### Solution

À paramètres angulaires fixés, $G$ est proportionnel à $R^3/M$. La différentielle relative vaut

$$
\frac{\mathrm dG}{G}=3\frac{\mathrm dR}{R}-\frac{\mathrm dM}{M}
$$

Les contributions relatives de la distance et de la masse sont respectivement $1{,}79\times10^{-5}$ et $3{,}69\times10^{-7}$. Sous l’hypothèse d’incertitudes indépendantes,

$$
\frac{u(G)}{G}=\sqrt{\left(3\frac{u(R)}{R}\right)^2+\left(\frac{u(M)}{M}\right)^2}
$$

$$
\boxed{u(G)\simeq1{,}2\times10^{-15}\,\mathrm{m^3\,kg^{-1}\,s^{-2}}}
$$

Une estimation majorante par somme des contributions donne $1{,}22\times10^{-15}\,\mathrm{m^3\,kg^{-1}\,s^{-2}}$. **L’incertitude sur $R$ domine.**

## Partie II — Détermination de $G$ à l’aide d’un gravimètre

### Q34

#### Solution

Les vecteurs $\vec d_i$ vont de la particule test vers la masse $M$. En posant $d_i=\lVert\vec d_i\rVert$, le principe fondamental de la dynamique donne

$$
\vec a_i=\vec g+GM\frac{\vec d_i}{d_i^3}
$$

Soit $\vec D$ la différence des facteurs géométriques.

$$
\vec D=\frac{\vec d_1}{d_1^3}-\frac{\vec d_2}{d_2^3}
$$

En soustrayant les accélérations mesurées, le champ terrestre commun s’élimine.

$$
\boxed{G=\frac{(\vec a_1-\vec a_2)\cdot\vec D}{M\lVert\vec D\rVert^2}}
$$

### Q35

#### Solution

La masse inertielle, qui relie force et accélération, est égale à la masse gravitationnelle passive, qui fixe la force subie. Leur quotient vaut un. L’indépendance de l’accélération vis-à-vis du corps test exprime **l’universalité de la chute libre**, ou **principe d’équivalence faible**. La **relativité générale** repose sur le principe d’équivalence.

### Q36

#### Solution

Déplacer la masse source tout en gardant le gravimètre en place maintient la particule test dans le même champ terrestre et dans le même environnement gravitationnel local. Si le gravimètre se déplaçait, le gradient vertical de pesanteur et les masses environnantes modifieraient aussi l’accélération mesurée. L’effet à isoler est la faible variation créée par la source.

### Q37

#### Solution

La source est d’abord à distance $d$ au-dessus de la particule puis à la même distance au-dessous. Les attractions sont opposées. Avec $\Delta a=\lVert\vec a_1-\vec a_2\rVert$,

$$
M=\frac{\Delta a\,d^2}{2G}
$$

$$
\boxed{M\simeq7{,}3\times10^3\,\mathrm{kg}}
$$

Un matériau de masse volumique $8\times10^3\,\mathrm{kg\,m^{-3}}$ occuperait environ $0{,}9\,\mathrm{m^3}$, soit une dimension typique de l’ordre du mètre. Pour une forme quelconque, cette dimension est comparable à $d$, ce qui invalide l’approximation ponctuelle. **Une masse à symétrie sphérique fait exception à l’extérieur** par le théorème de Gauss.

### Q38

#### Solution

On place le plan en $z=0$. Les symétries imposent un champ normal au plan, indépendant des coordonnées parallèles, de même norme et de sens opposé de part et d’autre. Un cylindre de Gauss de section $S$ traverse le plan. Le flux latéral est nul et les deux bases donnent un flux total $-2g_{\mathrm p}S$ si $g_{\mathrm p}$ désigne la norme du champ. La masse intérieure vaut $\sigma S$.

$$
\boxed{\vec g_{\mathrm p}(z)=-2\pi G\sigma\,\operatorname{sgn}(z)\vec e_z}
$$

```text
          champ ↓    z > 0
─────────────────── plan
          champ ↑    z < 0
```

### Q39

#### Solution

La couche d’eau disparue est la superposition de plans de masse surfacique totale $\rho_{\mathrm{eau}}h$. Chaque plan attire le gravimètre vers le bas avec le champ de Q38. En notant $\Delta g$ la diminution de la norme de la pesanteur,

$$
\boxed{\Delta g=2\pi G\rho_{\mathrm{eau}}h}
$$

Pour $\rho_{\mathrm{eau}}\simeq1{,}0\times10^3\,\mathrm{kg\,m^{-3}}$ et $h=20\,\mathrm m$,

$$
\Delta g\simeq8{,}4\times10^{-6}\,\mathrm{m\,s^{-2}}
$$

### Q40

#### Solution

La couche est remplacée par de l’air. La différence de masse volumique détermine donc la variation.

$$
\boxed{\Delta g=2\pi G(\rho_{\mathrm{eau}}-\rho_{\mathrm{air}})h}
$$

Pour un gaz parfait de masse molaire $M_{\mathrm{air}}$, à la pression $P$ et à la température $T_{\mathrm{air}}$,

$$
\rho_{\mathrm{air}}=\frac{P M_{\mathrm{air}}}{R T_{\mathrm{air}}}
$$

Pour une estimation à $P=1{,}0\times10^5\,\mathrm{Pa}$ et $T_{\mathrm{air}}=293\,\mathrm K$, on obtient $\rho_{\mathrm{air}}\simeq1{,}2\,\mathrm{kg\,m^{-3}}$. La correction relative à la valeur de Q39 est de l’ordre de $1{,}2\times10^{-3}$. **Elle doit être prise en compte à $10^{-5}$ près.**

### Q41

#### Solution

L’unité de $G$ est le $\mathrm{m^3\,kg^{-1}\,s^{-2}}$. Dans le SI en vigueur en **2013**, la seconde est définie à partir de la fréquence de la transition hyperfine de l’état fondamental du césium 133, le mètre à partir de la vitesse de la lumière dans le vide et de la seconde, et le kilogramme par la masse du prototype international du kilogramme.

### Q42

#### Solution

On mesure l’allongement $\Delta\ell$ du ressort par rapport à sa longueur à vide. À l’équilibre, sa force de rappel compense le poids.

$$
\boxed{g=\frac{k}{m}\Delta\ell}
$$

Une variation de pesanteur se déduit de la variation d’allongement lorsque $k/m$ est connu.

### Q43

#### Solution

Une séparatrice distribue le faisceau du laser entre un bras à miroir fixe et un bras vertical à réflecteur en chute libre sous vide. Elle recombine les deux faisceaux vers le photodétecteur.

```text
                   photodétecteur
                         ↑
laser ───────────→ séparatrice ⇄ miroir fixe
                         ↕
                         ↕ bras vertical sous vide
              réflecteur en chute libre
```

En comptant positivement le déplacement $x$ qui allonge le bras mobile, la longueur optique aller-retour varie de $2x$. Le déphasage recombiné vérifie

$$
\Phi(t)=\Phi_0+\frac{4\pi}{\lambda}x(t)
$$

$$
x(t)=x_0+v_0t+\frac{1}{2}gt^2
$$

Une frange correspond à un déplacement $\lambda/2$. On relève le passage des franges pour ajuster la loi horaire, en particulier son terme quadratique, ou on exploite la courbure de la phase déroulée.

$$
\boxed{g=\frac{\lambda}{4\pi}\frac{\mathrm d^2\Phi}{\mathrm dt^2}}
$$

### Q44

#### Solution

**Le gravimètre à chute libre et Michelson** fournit une mesure absolue de $g$ à partir d’une longueur, reliée à $\lambda$, et d’une durée. Le gravimètre à ressort fournit surtout des variations et sa conversion dépend d’un étalonnage de $k/m$ et de la stabilité du ressort. Pour l’expérience du lac, on répète la mesure absolue aux deux hauteurs et on en prend la différence.

## Partie III — Gravimètre supraconducteur

### Q45

#### Solution

Dans le modèle sans collisions, on considère l’accélération longitudinale du gaz d’électrons due au champ électrique. La force magnétique est transverse à la vitesse et le modèle linéaire de London écarte la déviation magnétique du courant.

$$
m_e\frac{\partial\vec v}{\partial t}=-e\vec E
$$

Comme $\vec j=-ne\vec v$ à densité $n$ constante,

$$
\boxed{\frac{\partial\vec j}{\partial t}=\frac{ne^2}{m_e}\vec E}
$$

### Q46

#### Solution

On suit un contour fixe $\Gamma$ fermé dans le fil de la bobine. Maxwell–Faraday et la première équation de London donnent

$$
\frac{\mathrm d\phi_\Gamma}{\mathrm dt}=-\oint_\Gamma\vec E\cdot\mathrm d\vec\ell
$$

$$
\frac{\mathrm d}{\mathrm dt}\left(\phi_\Gamma+\frac{m_e}{ne^2}\oint_\Gamma\vec j\cdot\mathrm d\vec\ell\right)=0
$$

La grandeur exactement conservée est le fluxoïde, qui inclut le terme de circulation de $\vec j$. Dans le modèle de bobine massive, on choisit $\Gamma$ dans le volume du fil à une profondeur grande devant la longueur de pénétration de Q47. Le courant y est négligeable, comme le montre Q49, et **le flux magnétique $\phi$ à travers la bobine est alors conservé** à cette approximation.

### Q47

#### Solution

Dans le régime quasi stationnaire, Maxwell–Ampère se réduit à $\nabla\times\vec B=\mu_0\vec j$. En prenant le rotationnel, en utilisant $\nabla\cdot\vec B=0$ et la seconde équation de London, on trouve

$$
\Delta\vec B=\frac{\mu_0ne^2}{m_e}\vec B
$$

$$
\boxed{\lambda_L=\sqrt{\frac{m_e}{\mu_0ne^2}}}
$$

Le champ vérifie donc $\Delta\vec B=\vec B/\lambda_L^2$.

### Q48

#### Solution

Dans la géométrie plane, le champ s’écrit $\vec B=B_y(z)\vec e_y$. Sa composante vérifie $B_y''=B_y/\lambda_L^2$. Comme le courant est réparti sur une épaisseur finie, le champ tangentiel se raccorde à $B_0$ aux deux faces. La solution est paire.

$$
\boxed{\vec B(z)=B_0\frac{\cosh(z/\lambda_L)}{\cosh(l/\lambda_L)}\vec e_y}
$$

Pour $l\gg\lambda_L$, la courbe part de $B_0$ à $-l$, décroît sur une longueur $\lambda_L$ et reste presque nulle jusqu’à la couche voisine de $+l$, où elle remonte symétriquement à $B_0$.

```text
B_y
B₀     ●╲                         ╱●
         ╲                       ╱
          ╰─────────────────────╯
       −l            0            l   z
```

### Q49

#### Solution

La densité $n=1{,}8\times10^{22}\,\mathrm{cm^{-3}}$ correspond à $1{,}8\times10^{28}\,\mathrm{m^{-3}}$. En utilisant Q47,

$$
\boxed{\lambda_L\simeq4{,}0\times10^{-8}\,\mathrm m}
$$

Le champ est **pratiquement nul en volume** dans un supraconducteur macroscopique dans l’état de Meissner. Il pénètre sur quelques dizaines de nanomètres près de la surface dans le modèle de London.

### Q50

#### Solution

La sphère expulse le champ magnétique. Dans le modèle de la spire, on impose donc que le flux créé par la bobine et celui créé par la spire se compensent.

$$
\boxed{\phi_s=0}
$$

### Q51

#### Solution

Pour deux circuits distincts de couplage imparfait, l’énergie de champ est strictement positive pour tout couple de courants non nul. Elle s’écrit sous la forme

$$
E_M=\frac{L_s}{2}\left(I_s+\frac{M}{L_s}I_b\right)^2+\frac{1}{2}\left(L_b-\frac{M^2}{L_s}\right)I_b^2
$$

En choisissant $I_s=-MI_b/L_s$ et $I_b\ne0$, il vient $L_bL_s-M^2>0$. On peut donc définir l’inductance positive

$$
\boxed{L=\sqrt{L_bL_s-M^2}}
$$

### Q52

#### Solution

Les deux courants ont la même orientation de référence sur le dessin. L’inductance mutuelle $M$ est positive avec cette convention.

$$
\phi=L_b I_b+M I_s
$$

$$
0=M I_b+L_s I_s
$$

En résolvant ce système,

$$
\boxed{I_b=\frac{L_s\phi}{L^2}}
$$

$$
\boxed{I_s=-\frac{M\phi}{L^2}}
$$

Les courants réels sont de signes opposés. C’est la **loi de Lenz**. Le courant induit s’oppose au flux imposé par la bobine.

### Q53

#### Solution

L’énergie des deux circuits couplés s’écrit comme la demi-somme des produits courant–flux.

$$
E_M=\frac{1}{2}(I_b\phi+I_s\phi_s)
$$

Avec $\phi_s=0$ et l’expression de $I_b$,

$$
\boxed{E_M=\frac{L_s\phi^2}{2L^2}}
$$

### Q54

#### Solution

En posant $u=M^2/(L_bL_s)$, l’énergie est $\phi^2/[2L_b(1-u)]$. Pour $u\ll1$,

$$
\boxed{E_M=\frac{\phi^2}{2L_b}\left(1+\frac{M^2}{L_bL_s}+O(u^2)\right)}
$$

### Q55

#### Solution

On oriente le courant positif suivant la règle de la main droite autour de $+\vec e_z$. Dans la formule de Biot–Savart, les composantes transversales s’annulent par symétrie. La projection axiale du numérateur géométrique vaut $R^2\,\mathrm d\vartheta$ et la distance de tout élément de la spire au point d’observation vaut $\sqrt{R^2+z^2}$.

$$
\boxed{\vec B_b(z)=\frac{\mu_0 I_b R^2}{2(R^2+z^2)^{3/2}}\vec e_z}
$$

### Q56

#### Solution

Comme $r\ll R$, le champ de la bobine est approximativement uniforme à travers la petite spire. Le flux propre à la bobine qui la traverse vaut $\pi r^2 B_b(z)$. En identifiant ce flux à $MI_b$,

$$
\boxed{M(z)\simeq\frac{\mu_0\pi r^2 R^2}{2(R^2+z^2)^{3/2}}}
$$

### Q57

#### Solution

À flux conservé, l’énergie potentielle est la somme de l’énergie de pesanteur et de l’énergie magnétique. Avec $M_0=\mu_0\pi r^2/(2R)$, on obtient, à une constante additive près et à l’ordre de Q54,

$$
\boxed{E_p(z)\simeq mgz+\frac{\phi^2 M_0^2}{2L_b^2L_s}\left(1+\frac{z^2}{R^2}\right)^{-3}}
$$

Pour $z\ge0$, la force magnétique est répulsive et sa norme, en posant $x=z/R$, vaut

$$
F_M(z)=\frac{3\phi^2 M_0^2}{L_b^2L_s R}\frac{x}{(1+x^2)^4}
$$

Elle part de zéro, culmine à $x=1/\sqrt7$ puis redescend vers zéro. Au seuil, le maximum compense le poids. D’où, au même ordre,

$$
\boxed{|\phi_c|\simeq\frac{L_b}{M_0}\left(\frac87\right)^2\sqrt{\frac{mg L_s R\sqrt7}{3}}}
$$

| Flux | Allure de $E_p$ quand $z$ augmente à partir de zéro | Équilibres au-dessus de la bobine |
|---|---|---|
| Faible | Croissance continue | Aucun |
| Au seuil | Croissance avec tangente horizontale au point de tangence | Équilibre marginal sans minimum |
| Fort | Croissance, maximum, décroissance, minimum, puis croissance vers $mgz$ à une constante près | Le maximum est instable et le minimum est stable |

### Q58

#### Solution

Posons $A=\phi^2 M_0^2 R^6/(2L_b^2L_s)$, constant lors de la variation de $g$. L’équilibre s’écrit

$$
mg=\frac{6Az_e}{(R^2+z_e^2)^4}
$$

En différentiant cette relation à flux fixé,

$$
\frac{\delta g}{g}=\frac{R^2-7z_e^2}{R^2+z_e^2}\frac{\delta z_e}{z_e}
$$

Sur la branche stable, $7z_e^2>R^2$.

$$
\boxed{\frac{\delta z_e}{z_e}=-\frac{R^2+z_e^2}{7z_e^2-R^2}\frac{\delta g}{g}}
$$

Avec $R=5\,\mathrm{cm}$ et $z_e=1{,}9\,\mathrm{cm}$,

$$
\boxed{\frac{\delta z_e}{z_e}\simeq-106\frac{\delta g}{g}}
$$

### Q59

#### Solution

À pesanteur fixée, la force magnétique augmente avec le module du flux pour une hauteur donnée. Sur la branche stable, elle décroît avec la hauteur. L’équilibre s’éloigne donc de $z_c=R/\sqrt7$ quand $|\phi|$ augmente.

Le facteur de sensibilité relative $(R^2+z_e^2)/(7z_e^2-R^2)$ décroît. Au voisinage du seuil, un faible accroissement du flux réduit aussi fortement le déplacement absolu par unité de $g$. On choisit donc **un flux légèrement supérieur au seuil**, avec une marge pour que les variations de pesanteur et les perturbations laissent subsister un équilibre stable.

### Q60

#### Solution

Dans le circuit ci-dessous, les trois armatures à entourer sont les plaques de $C_-$, de $C_+$ et de $C_s$ reliées au point $P$. Elles forment le même conducteur, la sphère. $D$ est l’armature de lecture de l’autre côté de $C_s$.

```text
A o─────────┬─────────────────┬────
            │                 │
           C₋                 C
            │                 │
            ● P───Cₛ──o D     o N
            │                 │
           C₊                 C
            │                 │
B o─────────┴─────────────────┴────

Entrée : potentiel de A moins celui de B.
Sortie : potentiel de D moins celui de N.
```

### Q61

#### Solution

C’est **un pont capacitif**, analogue à un pont de Wheatstone. À vide, les nœuds de lecture sont équipotentiels lorsque les deux diviseurs ont le même rapport. Le bras de référence a deux capacités égales. Pour une excitation non nulle et $C_s$ non nul, **la condition d’équilibre est $C_+=C_-$**.

### Q62

#### Solution

On prend $B$ pour référence des potentiels et on suppose la sortie à vide. Aucun courant alternatif ne traverse $C_s$, donc $V_D=V_P$. Le diviseur de référence donne $V_N=V_e/2$. Dans le bras de la sphère, la loi des nœuds en $P$ donne

$$
C_-(V_P-V_e)+C_+V_P=0
$$

Avec le sens de mesure du schéma, $V_s=V_D-V_N$. Il vient

$$
\boxed{V_s=\frac{V_e}{2}\frac{C_--C_+}{C_-+C_+}}
$$

### Q63

#### Solution

Quand la sphère monte de $\delta z$, elle s’éloigne de $B$ et se rapproche de $A$. Sur le schéma, les capacités $C_+$ et $C_-$ désignent respectivement les capacités avec l’armature inférieure et avec l’armature supérieure.

$$
\boxed{C_+=\frac{\varepsilon_0 S}{d+\delta z}}
$$

$$
\boxed{C_-=\frac{\varepsilon_0 S}{d-\delta z}}
$$

### Q64

#### Solution

Le quotient $(C_--C_+)/(C_-+C_+)$ vaut $\delta z/d$ dans ce modèle symétrique de plaques parallèles, les deux termes ayant le même dénominateur en $d^2-\delta z^2$.

$$
\boxed{V_s\simeq\frac{V_e}{2d}\delta z}
$$

Dans le modèle de Q63, cette relation est exacte. La proportionnalité est celle attendue au premier ordre pour le capteur réel.

### Q65

#### Solution

L’amplificateur doit charger faiblement la sortie. Pour trouver l’impédance de Thévenin, on annule la tension de la source idéale. Les bornes $A$ et $B$ sont alors au même potentiel.

Entre $D$ et $N$, on voit en série la capacité $C_s$, le parallèle des capacités $C_-$ et $C_+$, puis le parallèle des deux capacités de référence. Avec la convention $e^{\mathrm i\omega t}$,

$$
Z_{\mathrm{Th}}=\frac{1}{\mathrm i\omega}\left(\frac{1}{C_s}+\frac{1}{C_-+C_+}+\frac{1}{2C}\right)
$$

La tension du pont à vide est retrouvée lorsque

$$
\boxed{|Z|\gg|Z_{\mathrm{Th}}|}
$$

### Q66

#### Solution

L’amplitude de sortie minimale donne, par Q64,

$$
|\delta z|_{\min}=\frac{2d\,|V_s|_{\min}}{|V_e|}
$$

$$
\boxed{|\delta z|_{\min}\simeq1{,}0\times10^{-11}\,\mathrm m}
$$

Avec le réglage numérique de Q58, la variation relative correspondante vaut

$$
\left|\frac{\delta g}{g}\right|_{\min}\simeq\frac{|\delta z|_{\min}}{106z_e}
$$

$$
\boxed{\left|\frac{\delta g}{g}\right|_{\min}\simeq5{,}0\times10^{-12}}
$$

Il s’agit du seuil associé à la détection électrique dans le modèle.

### Q67

#### Solution

La faible raideur verticale près du seuil de lévitation amplifie le mouvement. Le pont capacitif convertit ce mouvement en une tension différentielle mesurable. La conversion en pesanteur absolue demande un étalonnage du champ et de la géométrie magnétiques, du point de fonctionnement et du capteur de position. La dérive de ces paramètres et les défauts de modélisation limitent l’exactitude. **L’appareil convient particulièrement à la mesure de petites variations de $g$.**

## Partie IV — Gravimètre atomique

### Q68

#### Solution

Le champ de l’onde 1 a pour vecteur d’onde $-K\vec e_z$ et celui de l’onde 2 a pour vecteur d’onde $+K\vec e_z$. À l’absorption, l’atome reçoit la quantité de mouvement du premier photon. À l’émission, il cède celle du second.

$$
\boxed{\vec p_d=\vec p_i-2\hbar K\vec e_z}
$$

### Q69

#### Solution

Le photon absorbé et le photon émis ont la même énergie $\hbar\Omega$. L’atome retrouve son état interne initial, donc son énergie cinétique est conservée.

$$
\frac{p_d^2}{2m}=\frac{p_i^2}{2m}
$$

$$
\boxed{p_d=p_i}
$$

### Q70

#### Solution

On élève au carré la relation vectorielle de Q68 et on utilise l’égalité des normes. La composante verticale incidente doit donc vérifier

$$
p_{i,z}=\hbar K
$$

Comme $\theta_i$ est mesuré depuis l’horizontale sur la figure, $p_{i,z}=p_i\sin\theta_i$.

$$
\boxed{\theta_i=\arcsin\left(\frac{\hbar K}{p_i}\right)}
$$

Il faut $p_i\ge\hbar K$ pour qu’un tel angle existe. La composante horizontale reste inchangée et la composante verticale devient $-\hbar K$. L’angle d’émergence a **la même valeur absolue** que l’angle d’incidence. Les directions sont symétriques par rapport à l’horizontale.

```text
              ↑ ℏK e_z
              │    ↗ p_i
              │  ╱
horizontale ──●────────────→ x
                ╲
                  ↘ p_d
```

### Q71

#### Solution

Pour $\theta_i=\pi/2$, la composante horizontale est nulle. Les composantes verticales de Q70 fixent les deux vecteurs.

$$
\boxed{\vec p_i=\hbar K\vec e_z}
$$

$$
\boxed{\vec p_d=-\hbar K\vec e_z}
$$

### Q72

#### Solution

Avec $V=0$, l’insertion de $\psi(\vec r,t)=\phi(\vec r)e^{-\mathrm i\omega t}$ dans l’équation de Schrödinger donne

$$
\boxed{\Delta\phi+\frac{2m\omega}{\hbar}\phi=0}
$$

### Q73

#### Solution

On prend $\phi(\vec r)=A e^{\mathrm i\vec k\cdot\vec r}$, dont le laplacien est $-k^2\phi$. On obtient une onde plane progressive monochromatique et la relation

$$
\boxed{\omega=\frac{\hbar k^2}{2m}}
$$

La relation de dispersion de l’onde de matière est quadratique. Le vide est non dispersif pour la lumière, dont la relation est $\omega=ck$.

### Q74

#### Solution

La vitesse de groupe du paquet d’ondes libre est le gradient de $\omega$ dans l’espace des vecteurs d’onde.

$$
\boxed{\vec v_g=\frac{\hbar\vec k}{m}}
$$

On identifie la vitesse de déplacement du paquet à celle de la particule représentée, de quantité de mouvement $m\vec v_g$.

$$
\boxed{\vec p=\hbar\vec k}
$$

### Q75

#### Solution

Les deux champs s’ajoutent. Le champ réel résultant vaut $2E_0\cos(Kz)\cos(\Omega t)\vec e_x$. Dans la convention de normalisation de Q79, $I$ désigne la moyenne temporelle du carré du champ électrique.

$$
\boxed{I(z)=E_0^2\bigl(1+\cos(2Kz)\bigr)}
$$

L’irradiance effective équivalente en unités SI est $\varepsilon_0c\,I(z)$. Elle caractérise le couplage au champ électrique local de l’onde stationnaire, dont le flux d’énergie moyen est nul. Dans la convention de $I$ retenue pour $\beta$ par l’énoncé, l’addition d’une constante retire la moyenne spatiale.

$$
\boxed{V(z)=-\frac{\alpha_r E_0^2}{2\varepsilon_0c}\cos(2Kz)}
$$

$$
\boxed{d=\frac{\pi}{K}}
$$

### Q76

#### Solution

Deux plans du réseau séparés de $d\vec e_z$ donnent une différence de phase $(\vec k_i-\vec k_d)\cdot d\vec e_z$. Elle doit être un multiple de $2\pi$. L’invariance par translation parallèle aux plans conserve la composante tangentielle. Avec $n$ entier,

$$
\boxed{\vec k_d=\vec k_i+2nK\vec e_z}
$$

Pour une diffraction élastique par ce potentiel fixe, les ordres qui se propagent doivent en outre vérifier $\lVert\vec k_d\rVert=\lVert\vec k_i\rVert$.

### Q77

#### Solution

Pour $\vec k_i=K\vec e_z$, le premier ordre vers le bas est obtenu avec $n=-1$ dans Q76.

$$
\boxed{\vec k_d=-K\vec e_z}
$$

### Q78

#### Solution

Les deux nombres d’onde de signe opposé ont la même norme et la même pulsation libre.

$$
\boxed{\omega=\frac{\hbar K^2}{2m}}
$$

Le premier terme, porté par $c_0$, décrit l’onde incidente ou transmise vers le haut. Le second, porté par $c_1$, décrit l’onde diffractée vers le bas.

### Q79

#### Solution

La pulsation de Q78 annule les termes libres de Schrödinger dans l’ansatz. Le potentiel de Q75 s’écrit

$$
V(z)=-\hbar\beta\bigl(e^{2\mathrm iKz}+e^{-2\mathrm iKz}\bigr)
$$

En le multipliant par l’onde, on obtient des termes en $e^{\pm\mathrm iKz}$ et en $e^{\pm3\mathrm iKz}$. On ne retient que les deux modes résonants en $\pm K$. Les modes en $\pm3K$ sont décalés en pulsation libre de $8\omega$, ce qui justifie leur omission lorsque le couplage $\beta$ est faible devant ce décalage.

$$
\boxed{\mathrm i\dot c_0=-\beta c_1}
$$

$$
\boxed{\mathrm i\dot c_1=-\beta c_0}
$$

### Q80

#### Solution

Avant l’allumage, seule l’onde incidente montante est présente. On fixe l’amplitude incidente à un, avec une phase globale nulle.

$$
\boxed{c_0(0)=1}
$$

$$
\boxed{c_1(0)=0}
$$

### Q81

#### Solution

On dérive la première équation de Q79 et on utilise la seconde. L’équation obtenue est $\ddot c_0+\beta^2 c_0=0$, avec $\dot c_0(0)=0$. La seconde amplitude s’en déduit.

$$
\boxed{c_0(t)=\cos(\beta t)}
$$

$$
\boxed{c_1(t)=\mathrm i\sin(\beta t)}
$$

Les populations sont $\cos^2(\beta t)$ et $\sin^2(\beta t)$. Elles oscillent entre zéro et un avec une période $\pi/\beta$. Les points du tracé sur la première période sont les suivants.

| $\beta t$ | $0$ | $\pi/4$ | $\pi/2$ | $3\pi/4$ | $\pi$ |
|---|---:|---:|---:|---:|---:|
| $\lvert c_0\rvert^2$ | 1 | 1/2 | 0 | 1/2 | 1 |
| $\lvert c_1\rvert^2$ | 0 | 1/2 | 1 | 1/2 | 0 |

### Q82

#### Solution

La première égalité des populations se produit lorsque $\beta t=\pi/4$. Comme $\beta>0$,

$$
\boxed{\tau=\frac{\pi}{4\beta}}
$$

### Q83

#### Solution

Lorsque les lasers s’éteignent, le couplage cesse. Les deux amplitudes prennent leurs valeurs à $\tau$ et chaque onde continue d’évoluer à la même pulsation libre.

$$
\boxed{\psi(z,t)=\frac{e^{-\mathrm i\omega t}}{\sqrt2}\left(e^{\mathrm iKz}+\mathrm i e^{-\mathrm iKz}\right)}
$$

Cette expression vaut pour $t>\tau$.

### Q84

#### Solution

L’onde transmise garde le vecteur d’onde montant $K\vec e_z$. L’onde réfléchie, de vecteur d’onde $-K\vec e_z$, se propage vers le bas.

$$
\boxed{\psi_{\mathrm t}(z,t)=\frac{1}{\sqrt2}e^{-\mathrm i(\omega t-Kz)}}
$$

$$
\boxed{\psi_{\mathrm r}(z,t)=\frac{\mathrm i}{\sqrt2}e^{-\mathrm i(\omega t+Kz)}}
$$

### Q85

#### Solution

Les coefficients du dioptre fictif sont les rapports des amplitudes au point $z_0$ à l’amplitude de l’onde incidente au même point. Pour la réflexion, le rapport des facteurs spatiaux est $e^{-2\mathrm iKz_0}$. Le facteur $\mathrm i$ de Q84 donne une phase supplémentaire $\pi/2$.

$$
\boxed{r_\tau=\frac{1}{\sqrt2}\exp\left(-2\mathrm iKz_0+\mathrm i\frac{\pi}{2}\right)}
$$

$$
\boxed{t_\tau=\frac{1}{\sqrt2}}
$$

### Q86

#### Solution

Pour une impulsion de durée $2\tau$, Q81 donne $c_0(2\tau)=0$ et $c_1(2\tau)=\mathrm i$. Pour $t>2\tau$,

$$
\boxed{\psi(z,t)=\mathrm i e^{-\mathrm i(\omega t+Kz)}}
$$

Le dispositif réalise un **miroir**. Le même calcul de rapport au point $z_0$ donne

$$
\boxed{r_{2\tau}=\exp\left(-2\mathrm iKz_0+\mathrm i\frac{\pi}{2}\right)}
$$

$$
\boxed{t_{2\tau}=0}
$$

### Q87

#### Solution

Au détecteur $a$, les deux amplitudes ont chacune pour module $1/2$ relativement à l’onde incidente. Chaque chemin passe par deux lames 50/50 et un miroir. En sommant les amplitudes puis en prenant le carré du module, on obtient

$$
\boxed{N_a=\frac{N_0}{2}\bigl(1+\cos\Delta\varphi_a\bigr)}
$$

La seconde sortie reçoit le complément, puisque l’interféromètre est sans pertes.

$$
\boxed{N_b=\frac{N_0}{2}\bigl(1-\cos\Delta\varphi_a\bigr)}
$$

### Q88

#### Solution

Après la première impulsion, $B_1$ est sur la branche montante et $B_2$ sur la branche descendante. L’impulsion du milieu inverse les deux sens. Au port $a$, la branche remontant de $B_2$ est transmise et celle descendant de $B_1$ est réfléchie.

```text
z
↑                     B₁
│                  ╱      ╲
│               ╱            ╲            ╱ a
│            ╱                  ╲      ╱
│         A                        C
│      ╱     ╲                  ╱      ╲
│   ╱           ╲            ╱            ╲ b
│                  ╲      ╱
│                     B₂
└─────────┬───────────┬────────────┬─────────→ t
          0           T           2T
```

Les deux branches entre $A$ et $C$ forment un losange dans le diagramme, avec $B_1$ et $B_2$ à l’instant $T$. Les segments et leurs vecteurs d’onde sont précisément les suivants.

| Segment | Vecteur d’onde |
|---|---|
| Incident jusqu’à $A$ | $+K\vec e_z$ |
| $A\to B_1$ | $+K\vec e_z$ |
| $B_1\to C$ | $-K\vec e_z$ |
| $A\to B_2$ | $-K\vec e_z$ |
| $B_2\to C$ | $+K\vec e_z$ |
| $C\to a$ | $+K\vec e_z$ |
| $C\to b$ | $-K\vec e_z$ |

### Q89

#### Solution

Le chemin $A\to B_2\to C\to a$ comprend une réflexion à $A$ pour l’onde incidente en $+K$, une réflexion à $B_2$ pour l’onde incidente en $-K$, puis une transmission à $C$. Les deux réflexions donnent la phase

$$
\boxed{\varphi^{\mathrm{refl}}_{B_2}=\pi-2Kz_A+2Kz_{B_2}}
$$

### Q90

#### Solution

Le chemin $A\to B_1\to C\to a$ comprend une transmission à $A$, une réflexion à $B_1$ pour l’onde incidente en $+K$, puis une réflexion à $C$ pour l’onde incidente en $-K$.

$$
\varphi^{\mathrm{refl}}_{B_1}=\pi-2Kz_{B_1}+2Kz_C
$$

En retranchant cette phase à celle de Q89,

$$
\boxed{\Delta\varphi_a^{\mathrm{refl}}=2K(z_{B_1}+z_{B_2}-z_A-z_C)}
$$

### Q91

#### Solution

Pour un segment de durée $T$ parcouru avec le nombre d’onde algébrique $k$, la phase de propagation est $k(z_{\text{fin}}-z_{\text{début}})-\omega T$. Pour le chemin supérieur,

$$
\varphi^{\mathrm{prop}}_{A\to B_1}=K(z_{B_1}-z_A)-\omega T
$$

$$
\varphi^{\mathrm{prop}}_{B_1\to C}=-K(z_C-z_{B_1})-\omega T
$$

$$
\boxed{\varphi^{\mathrm{prop}}_{B_1}=K(2z_{B_1}-z_A-z_C)-2\omega T}
$$

Pour le chemin inférieur,

$$
\varphi^{\mathrm{prop}}_{A\to B_2}=-K(z_{B_2}-z_A)-\omega T
$$

$$
\varphi^{\mathrm{prop}}_{B_2\to C}=K(z_C-z_{B_2})-\omega T
$$

$$
\boxed{\varphi^{\mathrm{prop}}_{B_2}=K(z_A+z_C-2z_{B_2})-2\omega T}
$$

### Q92

#### Solution

Soit $v_0=\hbar K/m$ la norme de la vitesse. En l’absence de force, les vitesses sont constantes entre les impulsions puis s’inversent à $T$.

$$
\boxed{z_{B_1}=v_0T}
$$

$$
\boxed{z_{B_2}=-v_0T}
$$

$$
\boxed{z_C=0}
$$

### Q93

#### Solution

Sans gravité, $z_A=z_C=0$ et $z_{B_1}+z_{B_2}=0$. Le terme de réflexion de Q90 est nul et les phases de propagation de Q91 sont égales.

$$
\boxed{\Delta\varphi_a=0}
$$

L’interférence est constructive en $a$.

$$
\boxed{N_a=N_0}
$$

### Q94

#### Solution

Dans le diagramme $(t,z)$, les segments du losange deviennent des **arcs paraboliques concaves vers le bas**, de courbure $\mathrm d^2z/\mathrm dt^2=-g$. Ces arcs partent de $A$ avec des pentes $+v_0$ et $-v_0$.

À $t=T$, chacun rejoint son point $B_i$ puis repart avec la pente opposée à sa pente juste avant la réflexion. Les arcs intérieurs se rejoignent en $C$ à $t=2T$. L’écart entre les deux branches croît jusqu’au miroir puis décroît jusqu’à leur rencontre.

Pour tracer les quatre arcs, on utilise l’abscisse auxiliaire $s(t)=\min(t,2T-t)$ sur l’intervalle de $0$ à $2T$. L’inversion des vitesses à $T$ fait parcourir à chaque branche le même profil d’altitude en temps inverse.

$$
z_{1,2}(t)=\pm v_0 s(t)-\frac12g\,s(t)^2
$$

### Q95

#### Solution

Les vitesses initiales sont $+v_0$ et $-v_0$ avec $v_0=\hbar K/m$. L’accélération verticale est $-g$.

$$
\boxed{z_{B_1}=v_0T-\frac12gT^2}
$$

$$
\boxed{z_{B_2}=-v_0T-\frac12gT^2}
$$

Juste après le miroir, les vitesses deviennent $-v_0+gT$ sur la branche 1 et $+v_0+gT$ sur la branche 2. Sur les deux branches, le second déplacement est l’opposé du premier.

$$
\boxed{z_C=0}
$$

### Q96

#### Solution

L’énoncé admet la compensation des phases de propagation. Il reste la différence des phases de réflexion donnée par Q90. Avec $z_A=z_C=0$, elle est proportionnelle à la somme des altitudes au miroir.

$$
z_{B_1}+z_{B_2}=-gT^2
$$

$$
\boxed{\Delta\varphi_a=-2KgT^2}
$$

### Q97

#### Solution

En utilisant $K=2\pi/\lambda$, la variation de phase d’un interféromètre est

$$
\delta(\Delta\varphi_a)=-\frac{4\pi T^2}{\lambda}\delta g
$$

Avec $\lambda=780\,\mathrm{nm}$, $T=160\,\mathrm{ms}$ et $\delta g=7\times10^{-8}g$,

$$
\boxed{\delta(\Delta\varphi_a)\simeq-0{,}28\,\mathrm{rad}}
$$

$$
\boxed{\left|\delta(2\Delta\varphi_a)\right|\simeq0{,}57\,\mathrm{rad}}
$$

Les deux plateaux du tracé sont vers $1{,}90\,\mathrm{rad}$ et $1{,}34\,\mathrm{rad}$. Leur écart est compatible avec cette amplitude différentielle.

## Bilan

Le pendule de torsion donne accès à $G$ par un couple. L’asservissement à déviation nulle supprime l’effet du fil, tandis que la géométrie plane permet d’éliminer le moment d’inertie de la mesure.

La gravimétrie isole la contribution d’une masse source en soustrayant deux accélérations. Le gravimètre supraconducteur amplifie les déplacements près du seuil de lévitation. L’interféromètre atomique convertit une variation de pesanteur en une variation de phase proportionnelle à $KT^2$.
