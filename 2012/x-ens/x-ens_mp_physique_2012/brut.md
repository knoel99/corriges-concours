# X-ENS MP — Physique 2012 · Corrigé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | GPT-6.3 Astra | ultra · standard | non renseignée | — |

## Présentation du sujet

**Effet du champ gravitationnel terrestre sur le mouvement d’un gyroscope en orbite.** Cette composition de quatre heures, sans calculatrice, étudie les deux précessions mesurées par Gravity Probe B. Le modèle proposé transpose les équations de Maxwell aux courants de masse. Il vise les ordres de grandeur. Les applications numériques sont arrondies à un chiffre significatif.

- **Q1 à Q13 · I.1 à I.13** — Champs, forces et couple sur un gyroscope.
- **Q14 à Q18 · II.1 à II.5** — Effet géodétique dû à la révolution du satellite.
- **Q19 à Q26 · III.1 à III.8** — Effet Lense-Thirring dû à la rotation de la Terre.
- **Q27 à Q34 · IV.1 à IV.8** — Champ du gyroscope et précision de la mesure.

## I. Une théorie du gravitomagnétisme

### Q1

#### Solution

**I.1 — Champs d’une source ponctuelle**

Posons $\vec r=\overrightarrow{OM}$, de norme $r>0$, et $\vec e_r=\vec r/r$. Les lois de Coulomb et de Newton donnent respectivement

$$\boxed{\vec E(M)=\frac{q}{4\pi\varepsilon_0 r^2}\,\vec e_r}$$

$$\boxed{\vec g(M)=-\frac{Gm}{r^2}\,\vec e_r}$$

Le champ gravitationnel pointe vers la masse qui le crée.

### Q2

#### Solution

**I.2 — Équation locale et théorème de Gauss**

Par superposition, le passage d’une source ponctuelle à une densité conserve la correspondance entre les coefficients de Q1. Dans la loi électrostatique $\nabla\cdot\vec E=\rho_e/\varepsilon_0$, on remplace $\rho_e$ par $\rho$ et $1/(4\pi\varepsilon_0)$ par $-G$. On obtient

$$\nabla\cdot\vec g=-4\pi G\rho$$

En écrivant cette loi sous la forme demandée, il vient

$$\boxed{\nabla\cdot\vec g=\frac{\rho}{\varepsilon_g}}$$

$$\boxed{\varepsilon_g=-\frac{1}{4\pi G}}$$

Sur un volume $\mathcal V$ de frontière $\mathcal S$ orientée vers l’extérieur, le théorème de la divergence donne

$$\oiint_{\mathcal S}\vec g\cdot\mathrm d\vec S=\iiint_{\mathcal V}\nabla\cdot\vec g\,\mathrm d\tau$$

En notant $M_{\rm int}$ la masse contenue dans $\mathcal V$, on retrouve le **théorème de Gauss gravitationnel**,

$$\boxed{\oiint_{\mathcal S}\vec g\cdot\mathrm d\vec S=-4\pi G M_{\rm int}}$$

### Q3

#### Solution

**I.3 — Dimension du champ gravitomagnétique**

Comme $\nabla\times\vec g=-\partial_t\vec h$, la dimension de $\partial_t\vec h$ est celle d’une accélération divisée par une longueur, soit $\mathsf T^{-2}$. Ainsi

$$\boxed{[\vec h]=\mathsf T^{-1}}$$

Le champ $\vec h$ s’exprime en $\mathrm{s^{-1}}$.

### Q4

#### Solution

**I.4 — Conservation de la masse**

La divergence de $\nabla\times\vec h$ est nulle. En divisant par $\mu_g$ et en permutant les dérivations, on obtient

$$\nabla\cdot\vec j+\varepsilon_g\partial_t(\nabla\cdot\vec g)=0$$

La relation de Q2 et la définition $\vec j=\rho\vec v$ donnent la conservation locale de la masse,

$$\boxed{\partial_t\rho+\nabla\cdot(\rho\vec v)=0}$$

### Q5

#### Solution

**I.5 — Propagation dans le vide**

Dans le vide, $\rho=0$ et $\vec j=\vec 0$. On a donc $\nabla\cdot\vec g=0$. Le rotationnel de l’équation de Q3 donne

$$\nabla\times(\nabla\times\vec g)=-\partial_t(\nabla\times\vec h)$$

Le membre de gauche se réduit à $-\Delta\vec g$ d’après le formulaire. À droite, on remplace $\nabla\times\vec h$ par $\mu_g\varepsilon_g\,\partial_t\vec g$. Il vient

$$\boxed{\Delta\vec g-\mu_g\varepsilon_g\,\partial_t^2\vec g=\vec 0}$$

La célérité imposée fixe $\mu_g\varepsilon_g=1/c^2$. Par Q2,

$$\boxed{\mu_g=-\frac{4\pi G}{c^2}}$$

### Q6

#### Solution

**I.6 — Force sur une masse en mouvement**

La contribution newtonienne est

$$\boxed{\vec F_g=m\vec g}$$

Le terme magnétique $q\vec v\times\vec B$ a pour analogue

$$\boxed{\vec F_h=m\vec v\times\vec h}$$

La force totale est la somme de ces deux termes.

### Q7

#### Solution

**I.7 — Champ d’un fil immobile**

Prenons le fil pour axe $Oz$ et notons $s$ la distance à cet axe. Le plan méridien passant par $M$ et le plan transversal passant par $M$ sont des plans de symétrie. Le champ polaire $\vec g$ appartient à leur intersection, la droite radiale. On oriente $\vec e_s$ du fil vers $M$. Les invariances par translation suivant $Oz$ et par rotation autour de cet axe donnent $\vec g=g_s(s)\vec e_s$.

Sur un cylindre coaxial de rayon $s$ et de longueur $L$, le flux à travers les bases est nul. La masse intérieure vaut $\lambda L$. Par Q2,

$$2\pi s L\,g_s(s)=-4\pi G\lambda L$$

En tout point extérieur,

$$\boxed{\vec g(M)=-\frac{2G\lambda}{s}\,\vec e_s}$$

### Q8

#### Solution

**I.8 — Attraction par unité de longueur**

Soit $\vec e_{12}$ le vecteur unitaire perpendiculaire aux fils dirigé du premier vers le second. Un tronçon de longueur $L$ du second fil subit la force $\lambda L\,\vec g_1(d)$. Par unité de longueur, avec la notation de l’énoncé,

$$\boxed{\vec F_g=-\frac{2G\lambda^2}{d}\,\vec e_{12}}$$

**Les fils s’attirent.**

### Q9

#### Solution

**I.9 — Champ d’un courant de masse rectiligne**

Écrivons $\vec v=v\vec e_z$, avec $v$ algébrique, et posons $\vec e_\varphi=\vec e_z\times\vec e_s$. Le courant est invariant par réflexion dans le plan méridien de $M$. Le champ axial $\vec h$ est donc normal à ce plan. Les invariances de translation et de rotation donnent $\vec h=h_\varphi(s)\vec e_\varphi$.

Le régime est stationnaire car la densité linéique et la vitesse ne changent en aucun point du fil. Le terme $\partial_t\vec g$ est nul et le débit massique à travers le disque de rayon $s$ centré sur l’axe, de normale $\vec e_z$, vaut $\lambda v$. Le théorème d’Ampère appliqué au bord de ce disque donne

$$2\pi s\,h_\varphi(s)=\mu_g\lambda v$$

Par Q5,

$$\boxed{\vec h(M)=-\frac{2G\lambda v}{c^2s}\,\vec e_\varphi}$$

### Q10

#### Solution

**I.10 — Interaction de deux courants parallèles**

Notons $v_1$ et $v_2$ les vitesses algébriques suivant $Oz$. La force linéique sur le second fil vaut $\lambda v_2\vec e_z\times\vec h_1(d)$. Comme $\vec e_z\times\vec e_\varphi=-\vec e_{12}$ au second fil,

$$\vec F_h=\frac{2G\lambda^2v_1v_2}{dc^2}\,\vec e_{12}$$

À vitesses égales, la contribution gravitomagnétique est **répulsive**,

$$\boxed{\vec F_h=\frac{2G\lambda^2v^2}{dc^2}\,\vec e_{12}}$$

$$\boxed{\frac{\|\vec F_h\|}{\|\vec F_g\|}=\frac{v^2}{c^2}}$$

Pour $v\ll c$, cette correction est négligeable et l’interaction totale reste attractive. Inverser une seule vitesse rend $\vec F_h$ **attractive**, à norme inchangée.

### Q11

#### Solution

**I.11 — Moment magnétique d’une spire**

Lorsque les doigts de la main droite suivent le sens du courant, le pouce indique la normale unitaire $\vec n$. Le moment magnétique de la spire vaut

$$\boxed{\vec M=I\pi R^2\vec n}$$

### Q12

#### Solution

**I.12 — Moment gravitomagnétique et moment cinétique**

Pour une vitesse de rotation de norme $\omega$, toute la masse $m$ franchit une section fixe en une période $2\pi/\omega$. Le courant massique vaut donc $I_m=m\omega/(2\pi)$. La normale orientée est celle de $\vec\omega$. Par Q11,

$$\vec M_g=\frac{mR^2}{2}\vec\omega$$

Tous les éléments de masse étant à la distance $R$ de l’axe, le moment d’inertie est $mR^2$. Le moment cinétique vaut $\vec\sigma=mR^2\vec\omega$. Ainsi

$$\boxed{\vec M_g=\frac12\vec\sigma}$$

### Q13

#### Solution

**I.13 — Précession dans un champ uniforme**

Le couple magnétique est $\vec\Gamma=\vec M\times\vec B$. Sous le seul couple gravitomagnétique, le théorème du moment cinétique et Q12 donnent

$$\boxed{\frac{\mathrm d\vec\sigma}{\mathrm dt}=\frac12\vec\sigma\times\vec h}$$

En écrivant cette dérivée sous la forme $\vec\omega_p\times\vec\sigma$, on identifie le vecteur de précession

$$\boxed{\vec\omega_p=-\frac12\vec h}$$

La dérivée est orthogonale à $\vec\sigma$ et à $\vec h$. La norme de $\vec\sigma$ et sa projection sur le champ constant sont conservées. **Le moment cinétique décrit un cône de révolution** autour de la direction du champ, à la vitesse angulaire $\|\vec h\|/2$, dans le sens donné par $-\vec h$. Il reste fixe si le couple est nul.

## II. Effet gravitomagnétique sur un satellite dû à sa révolution

### Q14

#### Solution

**II.1 — Vitesse et période orbitales**

On note $r=R_\oplus+a$ le rayon de l’orbite. L’attraction terrestre est centrale et fournit l’accélération centripète,

$$\frac{v^2}{r}=\frac{GM_\oplus}{r^2}$$

Il vient, en utilisant ensuite $GM_\oplus=gR_\oplus^2$,

$$\boxed{v=\sqrt{\frac{GM_\oplus}{R_\oplus+a}}}$$

$$\boxed{v=R_\oplus\sqrt{\frac{g}{R_\oplus+a}}}$$

La distance parcourue en une période est $2\pi r$, d’où

$$\boxed{T=2\pi\sqrt{\frac{(R_\oplus+a)^3}{gR_\oplus^2}}}$$

À basse altitude, $v\simeq\sqrt{gR_\oplus}$ et $T\simeq 2\pi\sqrt{R_\oplus/g}$. Avec les données du sujet,

$$\boxed{v\simeq 8\times10^3\ \mathrm{m\,s^{-1}}}$$

$$\boxed{T\simeq 5\times10^3\ \mathrm s}$$

### Q15

#### Solution

**II.2 — Champ au centre d’une spire**

Pour une spire de rayon $R$, la normale unitaire $\vec n$ étant orientée par le courant comme en Q11, le champ magnétique au centre est

$$\boxed{\vec B_{\rm centre}=\frac{\mu_0 I}{2R}\,\vec n}$$

### Q16

#### Solution

**II.3 — Champ dû à la révolution apparente de la Terre**

Soit $\vec n_{\rm orb}$ la normale orientée par le mouvement du satellite autour de la Terre. Dans le référentiel du satellite, supposé galiléen ici, les vecteurs position et vitesse de la Terre sont les opposés de ceux du satellite dans le référentiel géocentrique. Leur produit vectoriel conserve donc le même sens.

Le courant massique moyen sur la spire de rayon $r$ est $M_\oplus/T$. Au centre, le champ est normal au plan de l’orbite par symétrie de réflexion. Sa valeur ne dépend pas de la phase orbitale, une rotation autour de la normale laissant ce vecteur inchangé. On peut donc calculer ce champ par le courant moyen dans l’analogie du sujet.

La transposition de Q15 donne

$$\vec h=\frac{\mu_g M_\oplus}{2rT}\,\vec n_{\rm orb}$$

Avec Q5 et $GM_\oplus/r=v^2$,

$$\boxed{\vec h=-\frac{2\pi}{T}\frac{v^2}{c^2}\,\vec n_{\rm orb}}$$

### Q17

#### Solution

**II.4 — Sens de la précession géodétique**

Le champ de Q16 est constant. Par Q13, $\vec\omega_1=-\vec h/2$. La vitesse angulaire de précession et son vecteur sont donc

$$\boxed{\omega_1=\frac{\pi}{T}\frac{v^2}{c^2}}$$

$$\boxed{\vec\omega_1=\omega_1\vec n_{\rm orb}}$$

Initialement perpendiculaire au champ, $\vec\sigma$ demeure dans le plan orbital. **Il tourne dans le sens de la révolution du satellite.** Dans le schéma, l’observateur regarde le plan orbital depuis le côté de la normale positive. Le gyroscope est en $S$.

```text
                                     ↑ variation de σ
                                     │
  révolution ↺          S ───────────→  σ initial
                              ↺ précession

  ⊙ normale orbitale et ω₁          ⊗ champ h
```

Le symbole $\odot$ désigne un vecteur sortant du plan et $\otimes$ un vecteur entrant.

### Q18

#### Solution

**II.5 — Déviation en un an**

Pendant une durée $\tau$ d’un an, l’angle parcouru vaut

$$\alpha_1=\pi\frac{\tau}{T}\frac{v^2}{c^2}$$

Avec $\tau=3{,}2\times10^7\ \mathrm s$ et les expressions de Q14 à basse altitude,

$$\boxed{\alpha_1\simeq 1\times10^{-5}\ \mathrm{rad}}$$

Le rapport de la prévision à la mesure de $3{,}2\times10^{-5}\ \mathrm{rad}$ vaut environ $0{,}4$ avant arrondi de l’angle. **Le modèle sous-estime la déviation mais donne le bon ordre de grandeur.**

## III. Effet gravitomagnétique de la rotation de la Terre sur un satellite

### Q19

#### Solution

**III.1 — Moment de la Terre en rotation**

L’axe terrestre $Oz$ est un axe principal d’inertie dans le modèle de la Terre en rotation. Son moment cinétique propre est $J_\oplus\Omega_\oplus\vec e_z$. La relation de Q12 donne

$$\boxed{\vec M_g=\frac{J_\oplus\Omega_\oplus}{2}\,\vec e_z}$$

### Q20

#### Solution

**III.2 — Dipôle terrestre et lignes de champ**

Au point $P$, on note $r=OP$, $\vec n=\overrightarrow{OP}/r$ et $\vartheta$ la colatitude comptée depuis $+Oz$. Introduisons l’amplitude positive

$$H(r)=\frac{GJ_\oplus\Omega_\oplus}{2c^2r^3}$$

La formule du dipôle avec $\mu_g=-4\pi G/c^2$ et le moment de Q19 donne

$$\boxed{\vec h(P)=H(r)\bigl(\vec e_z-3\cos\vartheta\,\vec n\bigr)}$$

Dans un demi-plan méridien, on prend $\vec e_\vartheta$ dans le sens des colatitudes croissantes. Les composantes sont

$$h_r=-2H(r)\cos\vartheta$$

$$h_\vartheta=-H(r)\sin\vartheta$$

Hors de l’axe, la tangence impose $\mathrm d r/(r\,\mathrm d\vartheta)=2\cot\vartheta$. En intégrant, on trouve, pour une constante $C>0$,

$$\boxed{r=C\sin^2\vartheta}$$

**À l’extérieur de la Terre, les lignes sortent au sud, traversent l’équateur vers le nord et rentrent au nord.** Sur l’axe, le champ est dirigé vers $-Oz$ de part et d’autre de la Terre.

```text
  z ↑                  ↓
    │     ╭───────↘    N    ↙───────╮
        ╭─╯         .─────.         ╰─╮
        ↑          /       \          ↑
        │         │    O    │         │  équateur
        ↑          \       /          ↑
        ╰─╮         '─────'         ╭─╯
          ╰───────↙    S    ↘───────╯
                       ↓
```

### Q21

#### Solution

**III.3 — Champ le long de l’orbite polaire**

Sur l’orbite de rayon $r=R_\oplus+a$, on note simplement $H$ la valeur constante de $H(r)$. L’angle orbital $\theta$ est orienté de $+Oz$ vers $+Oy$ et décrit un tour complet. La direction radiale est $\vec n=\sin\theta\,\vec e_y+\cos\theta\,\vec e_z$. La projection du champ de Q20 donne $h_x=0$ et

$$\boxed{h_y=-3H\sin\theta\cos\theta}$$

$$\boxed{h_z=H(1-3\cos^2\theta)}$$

### Q22

#### Solution

**III.4 — Variation du moment cinétique en un tour**

Les axes barycentriques restent parallèles aux axes géocentriques. La force d’inertie de translation a un moment nul au centre de masse du gyroscope. On peut donc y appliquer le théorème du moment cinétique pour étudier le couple dû à la rotation terrestre.

Choisissons $\vec\sigma_0=\sigma\vec e_y$ avec $\sigma>0$. La faible variation de $\vec\sigma$ permet, au premier ordre en $HT$, de le remplacer par $\vec\sigma_0$ dans le couple. Ainsi

$$\delta\vec\sigma\simeq\frac12\vec\sigma_0\times\int_0^T\vec h(t)\,\mathrm dt$$

La vitesse angulaire orbitale est constante en norme. La moyenne temporelle d’une fonction de $\theta$ est donc sa moyenne sur un tour. Le produit $\sin\theta\cos\theta$ est de moyenne nulle et $\cos^2\theta$ de moyenne $1/2$. Il vient

$$\langle\vec h\rangle=-\frac H2\vec e_z$$

Comme $\vec e_y\times\vec e_z=\vec e_x$, on obtient

$$\boxed{\delta\vec\sigma\simeq-\frac{\sigma HT}{4}\,\vec e_x}$$

Si le moment initial est dirigé vers $-Oy$, la variation est opposée.

### Q23

#### Solution

**III.5 — Angle et vitesse moyenne de précession**

La variation de Q22 est perpendiculaire au moment initial. Au premier ordre, l’angle net en radians entre les orientations initiale et finale du moment vaut $\|\delta\vec\sigma\|/\sigma$. Par Q22,

$$\boxed{\varepsilon\simeq\frac{HT}{4}}$$

La rotation se fait autour de $+\vec e_z$ car $\vec e_z\times\vec e_y=-\vec e_x$. Le vecteur de précession moyenne est $\vec\omega_2=\omega_2\vec e_z$. En divisant l’angle par la période et en remplaçant $H$,

$$\boxed{\omega_2\simeq\frac{GJ_\oplus\Omega_\oplus}{8c^2(R_\oplus+a)^3}}$$

### Q24

#### Solution

**III.6 — Limite de basse altitude**

Avec $J_\oplus\simeq M_\oplus R_\oplus^2/3$ et $v^2=GM_\oplus/r$, Q23 devient

$$\omega_2\simeq\frac{\Omega_\oplus}{24}\frac{v^2}{c^2}\left(\frac{R_\oplus}{r}\right)^2$$

Pour $a\ll R_\oplus$, on en déduit

$$\boxed{\omega_2\simeq\frac{\Omega_\oplus}{24}\frac{v^2}{c^2}}$$

### Q25

#### Solution

**III.7 — Comparaison des deux précessions**

En divisant les modules des vitesses angulaires de Q24 et Q17 dans la limite de basse altitude, on obtient

$$\boxed{\frac{\omega_2}{\omega_1}\simeq\frac{\Omega_\oplus T}{24\pi}}$$

On prend pour période de rotation terrestre $D$ un jour, soit environ $86\,400\ \mathrm s$. Comme $\Omega_\oplus=2\pi/D$, le rapport vaut $T/(12D)$, d’où

$$\boxed{\frac{\omega_2}{\omega_1}\simeq 5\times10^{-3}}$$

Sur un an de durée $\tau$, l’angle théorique à basse altitude s’écrit

$$\alpha_2\simeq\frac{2\pi\tau}{24D}\frac{gR_\oplus}{c^2}$$

On trouve ainsi

$$\boxed{|\omega_2|\simeq 7\times10^{-8}\ \mathrm{rad/an}}$$

La mesure de $1{,}9\times10^{-7}\ \mathrm{rad/an}$ est environ trois fois supérieure. **L’ordre de grandeur est compatible avec le modèle.**

### Q26

#### Solution

**III.8 — Séparation des deux effets**

Pour $\theta$ croissant, la normale orbitale est $-\vec e_x$. En effet, au passage en $+Oz$, la vitesse est dirigée selon $+\vec e_y$. La précession géodétique a donc pour axe $-Ox$, tandis que la précession moyenne de Q23 a pour axe $+Oz$.

Pour $\vec\sigma_0=\sigma\vec e_y$, les contributions initiales à la dérive, la seconde étant moyennée sur l’orbite, sont

$$\left(\frac{\mathrm d\vec\sigma}{\mathrm dt}\right)_1=-\sigma\omega_1\vec e_z$$

$$\left\langle\frac{\mathrm d\vec\sigma}{\mathrm dt}\right\rangle_2\simeq-\sigma\omega_2\vec e_x$$

**La dérive géodétique est dans le plan orbital et la dérive Lense-Thirring lui est perpendiculaire.** Les projections sur $Oz$ et sur $Ox$ permettent de les mesurer séparément. Une inversion du sens de parcours change le signe de la première seulement.

## IV. Mesure du mouvement du gyroscope

### Q27

#### Solution

**IV.1 — Dimension du potentiel vecteur**

Comme $\vec B=\nabla\times\vec A$, le potentiel vecteur s’exprime en $\mathrm{T\,m}$. D’après la force de Lorentz, le tesla équivaut à $\mathrm{kg\,C^{-1}\,s^{-1}}$. Ainsi

$$\boxed{\left[\frac{e\vec A}{m_e}\right]=\mathsf L\,\mathsf T^{-1}}$$

La relation donnée est **homogène à une vitesse**.

### Q28

#### Solution

**IV.2 — Courant électronique**

Chaque électron porte la charge $-e$, avec $e>0$. Pour $N$ électrons par unité de volume,

$$\boxed{\vec j=-Ne\vec v}$$

La relation admise en Q27 conduit à

$$\boxed{\vec j=-\frac{Ne^2}{m_e}\vec A}$$

### Q29

#### Solution

**IV.3 — Conservation de la charge et condition sur le potentiel**

Notons $\rho_{\rm ch}$ la densité volumique totale de charge. Sa conservation s’écrit

$$\boxed{\partial_t\rho_{\rm ch}+\nabla\cdot\vec j=0}$$

Dans le modèle ohmique de l’énoncé, au repos et pour un courant fini, la résistivité nulle impose $\vec E=\vec 0$ dans le volume. Par Maxwell-Gauss, $\rho_{\rm ch}=0$ à l’intérieur. Il en résulte $\nabla\cdot\vec j=0$. Avec Q28 et $N$ uniforme,

$$\boxed{\nabla\cdot\vec A=0}$$

### Q30

#### Solution

**IV.4 — Champs exprimés à l’aide du courant**

Posons $K=m_e/(Ne^2)$, constant pour le matériau homogène considéré. Alors $\vec A=-K\vec j$. Le potentiel scalaire étant nul, $\vec E=-\partial_t\vec A$ et $\vec B=\nabla\times\vec A$. Par suite,

$$\boxed{\vec E=K\,\partial_t\vec j}$$

$$\boxed{\vec B=-K\,\nabla\times\vec j}$$

Dans le régime de Q29, le champ électrique nul impose en outre $\partial_t\vec j=\vec 0$.

### Q31

#### Solution

**IV.5 — Équations de Maxwell satisfaites**

La divergence d’un rotationnel est identiquement nulle. Par ailleurs, $\nabla\times\vec E=K\partial_t(\nabla\times\vec j)$. Ainsi **Maxwell-Thomson et Maxwell-Faraday** sont des identités pour les champs de Q30,

$$\nabla\cdot\vec B=0$$

$$\nabla\times\vec E=-\partial_t\vec B$$

En outre, $\nabla\cdot\vec E=K\partial_t(\nabla\cdot\vec j)$ est nul d’après Q29. Comme $\rho_{\rm ch}=0$, **Maxwell-Gauss** est aussi satisfaite dans le volume étudié.

**Maxwell-Ampère reste à imposer.** Avec le courant de Q28 comme seule source et $\nabla\cdot\vec j=0$, elle exigerait

$$\Delta\vec j-\frac{1}{c^2}\partial_t^2\vec j=\frac{\mu_0}{K}\vec j$$

### Q32

#### Solution

**IV.6 — Champ dans la pellicule en rotation**

Les électrons sont entraînés par le matériau. Dans le référentiel où le centre est fixe et où le solide tourne,

$$\boxed{\vec v(\vec r)=\vec\Omega\times\vec r}$$

Pour $\vec\Omega=\Omega\vec e_z$, le champ de vitesse est $\vec v=-\Omega y\,\vec e_x+\Omega x\,\vec e_y$. Seule la composante suivant $Oz$ de son rotationnel est non nulle,

$$\partial_x v_y-\partial_y v_x=2\Omega$$

Comme $\vec A=(m_e/e)\vec v$ dans la pellicule, il vient

$$\boxed{\vec B_0=\frac{2m_e}{e}\,\vec\Omega}$$

Le champ est **uniforme et de même sens que $\vec\Omega$**. Dans le volume neutre en rotation, le courant du réseau positif compense celui des électrons entraînés avec lui.

### Q33

#### Solution

**IV.7 — Champ dans le quartz**

Dans la boule de quartz, assimilée à un milieu non magnétique sans courant en régime stationnaire, $\vec B$ a une divergence et un rotationnel nuls. Le champ uniforme $\vec B_0$ de Q32 vérifie ces deux conditions. La continuité de la composante normale de $\vec B$ à la surface interne du revêtement impose à $\vec b=\vec B-\vec B_0$ de vérifier $\vec b\cdot\vec n=0$ au bord.

Le champ $\vec b$ est irrotationnel dans une boule. Par le théorème de Stokes, sa circulation sur tout contour fermé y est nulle. Il existe donc un potentiel $u$ tel que $\vec b=\nabla u$. Puisque $\nabla\cdot\vec b=0$, on a $\nabla\cdot(u\vec b)=\|\vec b\|^2$. En intégrant sur la boule $\mathcal V$,

$$\iiint_{\mathcal V}\|\vec b\|^2\,\mathrm d\tau=\oiint_{\partial\mathcal V}u\vec b\cdot\vec n\,\mathrm dS$$

Le flux est nul. L’intégrande de gauche étant continu et positif ou nul, $\vec b$ s’annule partout. **Le champ est uniforme dans tout le quartz**,

$$\boxed{\vec B=\frac{2m_e}{e}\,\vec\Omega}$$

Avec $\Omega=900\ \mathrm{rad\,s^{-1}}$, on obtient

$$\boxed{B\simeq 1\times10^{-8}\ \mathrm T}$$

### Q34

#### Solution

**IV.8 — Précision du SQUID sur l’effet Lense-Thirring**

Le champ suit l’axe du gyroscope. Pour une déviation $\alpha_2$ dans la direction de l’effet Lense-Thirring, la composante transverse correspondante, initialement nulle, varie en valeur absolue de $B|\sin\alpha_2|$. Au premier ordre sur la durée $\tau$,

$$|\Delta B_\perp|\simeq B|\omega_2|\tau$$

Pour la déviation mesurée en un an, soit $1{,}9\times10^{-7}\ \mathrm{rad}$, on attend

$$|\Delta B_\perp|\simeq 2\times10^{-15}\ \mathrm T$$

La résolution angulaire $\delta B/B$ est voisine de $5\times10^{-9}\ \mathrm{rad}$. La précision relative due à la seule résolution du SQUID est donc

$$\frac{\delta\omega_2}{|\omega_2|}\simeq\frac{\delta B}{B|\omega_2|\tau}$$

En utilisant $\delta B=5\times10^{-17}\ \mathrm T$ et la valeur de $B$ avant arrondi,

$$\boxed{\frac{\delta\omega_2}{|\omega_2|}\simeq 3\,\%}$$

## Bilan

Les deux vitesses de précession comportent le facteur $v^2/c^2$. À basse altitude, il multiplie la moitié de la vitesse angulaire orbitale pour l’effet géodétique et le vingt-quatrième de la vitesse angulaire terrestre pour l’effet Lense-Thirring. Le modèle rend compte de leur ordre de grandeur et de la séparation géométrique de leurs effets sur une orbite polaire.

Le niobium en rotation fournit un champ axial d’environ $10^{-8}\ \mathrm T$. Sa variation transverse due à l’effet Lense-Thirring mesuré sur un an dépasse la résolution du SQUID, ce qui donne une précision relative théorique de quelques pour cent.
