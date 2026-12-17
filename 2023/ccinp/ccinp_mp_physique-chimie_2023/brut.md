# CCINP MP — Physique-chimie 2023 · Corrigé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | mistral-large-4 | high · vitesse non renseignée | non renseignée | — |
| Révision | GPT-6.3 Astra | ultra · standard | 15/12/2026 | [voir le diff](https://github.com/knoel99/corriges-concours/commit/e3a640a983aeb9f8889af3279c930caf7d72a26e#diff-f7a08daebd91993add3a20df41225ccb304bf4b8d6b0d64bfddcfbdcf1eb1ccf) |

## Présentation du sujet

Épreuve spécifique de Physique-Chimie du concours CCINP, filière MP, session 2023 (MP2PC, durée 4 h, calculatrices autorisées). Intitulé « Le soleil a rendez-vous avec la pluie » : **8 parties indépendantes et 43 questions**, de la chute des gouttes de pluie à l'arc-en-ciel et à la valorisation chimique des eaux de pluie.

- **Partie I** (Q1–Q4) : mécanique du point, chute d'une goutte, frottement quadratique, vitesse limite ;
- **Partie II** (Q5–Q8) : disdromètre à impact, oscillateur masse-ressort amorti, régime critique, mesure du diamètre ;
- **Partie III** (Q9–Q12) : électrostatique du capteur piézoélectrique (plan chargé, théorème de Gauss) ;
- **Partie IV** (Q13–Q18) : distribution de Marshall-Palmer, surface utile du capteur, intensité de pluie R ;
- **Partie V** (Q19–Q22) : disdromètre optique, traitement du signal (suppression de la composante continue, inversion, racine carrée) ;
- **Partie VI** (Q23–Q28) : optique géométrique de l'arc-en-ciel (lois de Descartes, déviation, extremum de déviation) ;
- **Partie VII** (Q29–Q33) : interférences de deux ondes lumineuses, arcs surnuméraires ;
- **Partie VIII** (Q34–Q43) : électrolyse de l'eau pure puis d'une eau salée (thermodynamique, cinétique, surtensions sur platine).

## Partie I — Vitesse des gouttes de pluie

### Q1
#### Solution
Un **référentiel galiléen** est un référentiel dans lequel le principe d'inertie est vérifié : tout corps isolé (ou pseudo-isolé) y est au repos ou en mouvement rectiligne uniforme. Le référentiel terrestre est une bonne approximation de référentiel galiléen à l'échelle de la chute d'une goutte.

La goutte est sphérique, de diamètre $D$ et de masse volumique $\rho$ :
$$m = \rho\,\frac{\pi D^3}{6}$$
Son poids, force de pesanteur exercée sur la goutte, est $\vec{P} = m\vec{g}$, avec $\vec{g} = g\vec{e_z}$ :
$$\boxed{\vec{P} = \rho\,\frac{\pi D^3}{6}\,g\,\vec{e_z}}$$

### Q2
#### Solution
Le coefficient $C$ est sans dimension. L'expression $C\pi\rho_a D^2 v^2$ a pour dimension :
$$[\rho_a D^2 v^2] = \mathrm{kg\,m^{-3}}\cdot \mathrm{m^2}\cdot \mathrm{m^2\,s^{-2}}$$
$$\mathrm{kg\,m\,s^{-2}} = \mathrm{N}$$
La formule est bien homogène à une force.

### Q3
#### Solution
Seconde loi de Newton appliquée à la goutte dans le référentiel terrestre galiléen, en projetant sur l'axe $Oz$ vertical descendant (vitesse $v = \dot{z}$) :
$$m\frac{dv}{dt} = mg - C\pi\rho_a D^2 v^2$$
À la vitesse limite, le régime est permanent ($dv/dt = 0$) :
$$mg = C\pi\rho_a D^2 v_{lim}^2$$
$$v_{lim}^2 = \frac{\rho\,\dfrac{\pi D^3}{6}\,g}{C\pi\rho_a D^2}$$
qui se simplifie en
$$v_{lim}^2 = \frac{\rho g}{6C\rho_a}\,D$$
$$\boxed{\vec{v}_{lim} = K\sqrt{D}\,\vec{e_z}}$$
$$K = \sqrt{\frac{\rho g}{6C\rho_a}}$$
Application numérique : $K = \sqrt{\dfrac{1000\times 9{,}8}{6\times 0{,}060\times 1{,}3}} = \sqrt{\dfrac{9800}{0{,}468}} \approx 145\ \mathrm{m^{1/2}\,s^{-1}}$ ; on trouve $v_{lim}(1\ \mathrm{mm}) \approx 4{,}6\ \mathrm{m/s}$, $v_{lim}(3\ \mathrm{mm}) \approx 7{,}9\ \mathrm{m/s}$ et $v_{lim}(5\ \mathrm{mm}) \approx 10{,}2\ \mathrm{m/s}$.

### Q4
#### Solution
La courbe en pointillés de la figure 1 sort des barres d’incertitude pour les petites et les grosses gouttes. À $D=1$ mm, on lit environ $4{,}0$ m/s en trait plein contre $4{,}7$ m/s en pointillés.

L'accord est bon vers $2{,}5$ mm. À $5$ mm, la vitesse mesurée plafonne vers $9{,}1$ m/s, alors que la courbe en pointillés atteint environ $10{,}6$ m/s. Ces pointillés correspondent à $K\simeq150\ \mathrm{m^{1/2}\,s^{-1}}$, valeur adoptée en partie II. Le calcul de Q3 donne un coefficient légèrement inférieur.

La loi de traînée à **coefficient constant** est donc insuffisante. Pour les petites gouttes, la résistance de l'air peut s'écarter de la loi quadratique. Les grosses gouttes réelles peuvent s'aplatir, ce qui augmente la traînée par rapport au modèle sphérique.

## Partie II — Disdromètre à impact avec platine

### Q5
#### Solution
La figure 2 place le ressort **sous** la platine. À l'équilibre, le ressort comprimé exerce une force vers le haut qui compense le poids.
$$k(l_0-l_{eq}) = Mg$$
$$\boxed{l_{eq} = l_0 - \frac{Mg}{k}}$$

### Q6
#### Solution
Un déplacement $Z$ vers le bas réduit la longueur du ressort à $l=l_{eq}-Z$. Sa force vaut $k(l-l_0)\vec{e_z}$. En projetant la seconde loi de Newton sur l'axe descendant, avec le poids, le frottement et la force d'impact, on obtient
$$M\ddot{Z} = Mg + k(l_{eq}-Z-l_0) - \lambda\dot{Z} + F(t)$$
Les termes constants se compensent puisque $Mg = k(l_0-l_{eq})$ d'après Q5.
$$M\ddot{Z} = -kZ - \lambda\dot{Z} + F(t)$$
$$\boxed{\ddot{Z} + \gamma\dot{Z} + \beta Z = \frac{F(t)}{M}}$$
$$\gamma = \frac{\lambda}{M}$$
$$\beta = \frac{k}{M}$$

### Q7
#### Solution
$\tau$ est la **durée du contact goutte-platine** (durée de l'impact). Ordre de grandeur : c'est le temps mis par la goutte pour parcourir son propre diamètre à sa vitesse limite, soit $\tau \approx D/v_{lim}$.

Avec le facteur correctif $\xi = 0{,}65$ : pour $D = 2{,}5$ mm, $v_{lim} = K\sqrt{D} = 150\times\sqrt{2{,}5\times10^{-3}} = 7{,}5\ \mathrm{m/s}$, d'où :
$$\tau = \frac{0{,}65\times 2{,}5\times10^{-3}}{7{,}5}$$
$$\boxed{\tau \approx 2{,}2\times10^{-4}\ \mathrm{s} \approx 0{,}22\ \mathrm{ms}}$$

### Q8
#### Solution
a) La réponse la plus rapide sans oscillation est le **régime critique** (apériodique critique), obtenu quand le discriminant de l'équation caractéristique est nul, soit $\gamma^2 - 4\beta = 0$ :
$$\boxed{\beta = \frac{\gamma^2}{4}}$$

b) Avec $\beta = \gamma^2/4$, la racine de l'équation caractéristique est double ($-\gamma/2$) : la solution homogène est $Z_h(t) = (A + Bt)e^{-\gamma t/2}$. Pour $0 \le t \le \tau$, $F(t) = F_0$ constante, et une solution particulière est $Z_p = F_0/k$.

Les conditions initiales (équilibre avant l'impact) $Z(0) = 0$ et $\dot{Z}(0) = 0$ donnent $A = -F_0/k$ et $B = \gamma A/2 = -\gamma F_0/(2k)$, d'où :
$$\boxed{Z(t) = \frac{F_0}{k}\left[1 - \left(1 + \frac{\gamma t}{2}\right)e^{-\gamma t/2}\right]}$$

c) L'égalité $Z(\tau)=F_0/k$ est impossible en temps fini. Pour s'en approcher, il faut rendre l'écart relatif $(1+\gamma\tau/2)e^{-\gamma\tau/2}$ négligeable, donc choisir $\gamma\tau\gg1$. Pour $\gamma\tau=10$, l'écart vaut encore environ $4\,\%$.
$$Z(\tau) \approx \frac{F_0}{k}$$
Or, avec $m(D) = \rho\pi D^3/6$, $v_{lim} = K\sqrt{D}$ et $\tau = \xi D/v_{lim}$ :
$$F_0 = \frac{m(D)\,v_{lim}}{\tau}$$
$$F_0 = \frac{m\,v_{lim}^2}{\xi D}$$
$$F_0 = \frac{mK^2}{\xi}$$
$$F_0 = \frac{\rho\pi K^2}{6\xi}\,D^3$$
Donc $Z(\tau) \approx F_0/k \propto D^3$ :
$$\boxed{Z(\tau)\approx\frac{\rho\pi K^2}{6\xi k}\,D^\alpha}$$
$$\alpha = 3$$

d) Posons $a=\gamma/2$ et $f(t)=1-(1+at)e^{-at}$ pour $t\ge 0$. Le déplacement croît à partir de zéro avec une tangente horizontale. À $t=\tau$, la suppression de la force équivaut à ajouter un échelon de valeur $-F_0$. Par superposition, pour $t\ge\tau$,
$$Z(t)=\frac{F_0}{k}\big[f(t)-f(t-\tau)\big].$$
Comme $f'(t)=a^2t e^{-at}$, la vitesse reste positive à $\tau$. Elle s'annule lorsque $t=(t-\tau)e^{a\tau}$, puis devient négative. Le maximum se situe donc **juste après** $\tau$ lorsque $\gamma\tau\gg1$, puis la platine revient vers zéro sans osciller.
$$t_{\max}=\tau+\frac{\tau}{e^{a\tau}-1}.$$

```text
 Z(t)
   ↑
F₀/k · · · · · · · · · · · · · · · · ·
   │          ╭──────────╮
   │       ╭──╯          ┆╰──╮
   │     ╭─╯             ┆   ╰─╮
   │   ╭─╯               ┆     ╰──╮
   │╭──╯                 ┆        ╰──────────
   └─────────────────────┴─────────────────────→ t
   0                     τ                    2τ
```

e) La mesure de l'amplitude de $Z(t)$ (en pratique $Z(\tau) \approx Z_{max}$) donne le diamètre par :
$$\boxed{D \approx \left(\frac{6\xi\,k\,Z_{max}}{\rho\pi K^2}\right)^{1/3}}$$
Le disdromètre mesure donc $D$ via l'amplitude du déplacement de la platine.

## Partie III — Disdromètre à impact avec piézoélectrique

### Q9
#### Solution
L'électrode chargée $+Q$ est modélisée par un plan infini d'épaisseur nulle en $z = e/2$, de densité surfacique uniforme $\sigma = Q/S$.

Tout plan vertical passant par $M$ est un plan de symétrie de la distribution. Le champ en $M$ appartient à chacun de ces plans, donc à leur intersection, la verticale passant par $M$. Les translations parallèles à l'électrode laissent la distribution invariante. Le champ dépend donc seulement de $z$.
$$\boxed{\vec{E}(M) = E(z)\,\vec{e_z}}$$

### Q10
#### Solution
**Théorème de Gauss**. Le flux sortant de $\vec{E}$ à travers une surface fermée est égal à la charge intérieure divisée par $\varepsilon_0$. On choisit un cylindre d'axe $Oz$ dont les bases de section $S'$ sont symétriques par rapport au plan chargé. Par symétrie, si $E_+$ désigne la composante verticale sur la base supérieure, elle vaut $-E_+$ sur l'autre base. Le flux latéral est nul.
$$2\,E_+\,S' = \frac{\sigma S'}{\varepsilon_0}$$
D'où, avec $\sigma = Q/S$ :
$$\boxed{\vec{E} = \pm\frac{Q}{2\varepsilon_0 S}\,\vec{e_z}}$$
(signe $+$ pour $z > e/2$, signe $-$ pour $z < e/2$ : le champ s'éloigne du plan chargé positivement).

Sur la nappe idéale elle-même, à $z=e/2$, le champ n'a pas de valeur unique. Les deux signes donnent ses limites de part et d'autre.

### Q11
#### Solution
Les deux électrodes (+$Q$ en $z = e/2$, −$Q$ en $z = -e/2$) créent entre elles des champs colinéaires de même sens (de la positive vers la négative) : ils s'ajoutent ; à l'extérieur, ils se compensent. Entre les électrodes, dans le vide :
$$\boxed{\vec{E}_{vide} = -\frac{Q}{\varepsilon_0 S}\,\vec{e_z}}$$
Dans un matériau de permittivité $\varepsilon = \varepsilon_0\varepsilon_r$, on remplace $\varepsilon_0$ par $\varepsilon$ :
$$\boxed{\vec{E}_{piezo} = -\frac{Q}{\varepsilon S}\,\vec{e_z}}$$

### Q12
#### Solution
Avec l'axe $Oz$ orienté vers le haut sur la figure 3, choisissons la tension de l'électrode positive par rapport à la négative. Le champ est uniforme entre elles.
$$u=V(e/2)-V(-e/2)=-E_z\,e.$$
$$u=\frac{Qe}{\varepsilon S}.$$
Comme $Q \propto F(t)$, on a $u(t) \propto F(t)$. Pendant l'impact ($0 < t < \tau$), le modèle de la partie II donne $F(t)=F_0=\dfrac{\rho\pi K^2}{6\xi}D^3$ (Q8c).
$$\boxed{u(t) \propto D^3}$$

## Partie IV — Dimensionnement et étalonnage du disdromètre à impact

### Q13
#### Solution
Pendant la durée $\tau$ d'un impact, les gouttes qui atteignent la surface $S$ sont celles contenues dans le cylindre de base $S$ et de hauteur $v_{lim}\tau$ :
$$G = N\,S\,v_{lim}\,\tau$$
$$\boxed{G = N S \xi D}$$
On dimensionne le capteur en imposant $G\le 1$ **en moyenne**. Pour des arrivées aléatoires, ce critère ne garantit pas l'absence de tout chevauchement.
$$\boxed{S_{max} = \frac{1}{N\xi D}}$$

### Q14
#### Solution
Le diamètre moyen est :
$$\langle D \rangle = \frac{\displaystyle\int_0^\infty D\,n(D)\,dD}{\displaystyle\int_0^\infty n(D)\,dD}$$
Avec $n(D) = n_0 e^{-D/D_0}$ et le changement de variable $x = D/D_0$ :
$$\int_0^\infty D\,n(D)\,dD = n_0 D_0^2$$
$$\int_0^\infty n(D)\,dD = n_0 D_0$$
$$\boxed{\langle D \rangle = D_0}$$
$D_0$ est bien le diamètre moyen de la distribution de Marshall-Palmer.

### Q15
#### Solution
Pendant une durée commune $\tau$ fixée, le nombre moyen de gouttes reçues est
$$G_\tau=S\tau\int_0^\infty n(D)v_{lim}(D)\,dD.$$
Pour la distribution de Marshall et Palmer, le changement de variable $x=D/D_0$ donne
$$G_\tau=S\tau K n_0D_0^{3/2}\int_0^\infty \sqrt{x}\,e^{-x}\,dx.$$
Pour le dimensionnement, chaque classe contribue pendant **sa propre durée d'impact** $\tau(D)$. Le nombre moyen d'impacts en cours à un instant donné s'obtient en multipliant le débit de chaque classe par cette durée.
$$dG=S\,n(D)v_{lim}(D)\tau(D)\,dD=S\xi D\,n(D)\,dD.$$
En intégrant avec Q14 et en imposant $G\le 1$ comme en Q13, on obtient
$$G = S\xi\int_0^\infty n(D)\,D\,dD$$
$$\boxed{G = S\,\xi\,n_0 D_0^2}$$
$$\boxed{S_{max} = \frac{1}{\xi n_0 D_0^2}}$$
Application numérique avec $\xi = 6{,}5$, $n_0 = 8{,}0\times10^3\ \mathrm{m^{-3}\,mm^{-1}} = 8{,}0\times10^6\ \mathrm{m^{-4}}$ et $D_0 = 1{,}5\times10^{-3}$ m :
$$S_{max} = \frac{1}{6{,}5\times 8{,}0\times10^6\times (1{,}5\times10^{-3})^2}$$
$$\boxed{S_{max} \approx 8{,}5\times10^{-3}\ \mathrm{m^2} \approx 85\ \mathrm{cm^2}}$$
Un disque de cette surface a pour diamètre $2\sqrt{S_{max}/\pi}\approx 10{,}4$ cm. C'est cohérent avec la taille du disque visible sur la photo 2, où la flèche donne une échelle de 10 cm.

### Q16
#### Solution
Chaque goutte de diamètre $D_0$ apporte le volume $\pi D_0^3/6$ ; le débit de gouttes par unité de surface est $N v_{lim}(D_0)$. L'intensité $R$ (hauteur d'eau par unité de temps) est donc :
$$\boxed{R = N\,v_{lim}(D_0)\,\frac{\pi D_0^3}{6}}$$

### Q17
#### Solution
En sommant sur toutes les tailles, $dR = n(D)dD \cdot v_{lim}(D) \cdot \pi D^3/6$ :
$$\boxed{R = \int_0^\infty n(D)\,v_{lim}(D)\,\frac{\pi D^3}{6}\,dD}$$
Avec $v_{lim} = K\sqrt{D}$ et $n(D) = n_0 e^{-D/D_0}$, par $x = D/D_0$ :
$$R = \frac{\pi K n_0}{6}\int_0^\infty D^{7/2} e^{-D/D_0}\,dD$$
$$R=\frac{\pi K n_0}{6} D_0^{9/2}\int_0^\infty x^{7/2}e^{-x}\,dx.$$
Avec $\int_0^\infty x^{3{,}5} e^{-x}dx \approx 11{,}6$, $K = 150\ \mathrm{m^{1/2}\,s^{-1}}$, $n_0 = 8{,}0\times10^6\ \mathrm{m^{-4}}$, $D_0 = 1{,}5\times10^{-3}$ m :
$$R = \frac{\pi\times 150\times 8{,}0\times10^6\times(1{,}5\times10^{-3})^{9/2}\times 11{,}6}{6} \approx 1{,}4\times10^{-3}\ \mathrm{m/s}$$
$$\boxed{R \approx 5{,}1\times10^3\ \mathrm{mm\,h^{-1}}}$$

### Q18
#### Solution
Pour chaque classe de la figure 4 (diamètre moyen $D_i$, largeur $\delta D_i$, effectif $N_i$ mesuré pendant $T = 24$ h sur la surface $S = 80\ \mathrm{cm^2}$), on assimile les gouttes à des sphères de diamètre $D_i$.

On obtient $N_i \approx n(D_i)\,\delta D_i \cdot S \cdot v_{lim}(D_i) \cdot T$. L'intensité s'écrit alors :
$$R \approx \sum_i n(D_i)\,v_{lim}(D_i)\,\frac{\pi D_i^3}{6}\,\delta D_i$$
$$R \approx \frac{\pi}{6ST}\sum_i N_i D_i^3$$
**Méthode** : pour chaque classe, multiplier l'effectif $N_i$ par le volume d'une goutte $\pi D_i^3/6$ de cette classe, sommer sur toutes les classes, diviser par $S\times 24\ \mathrm{h}$ et convertir en mm/h. La vitesse de chute s'élimine entre le comptage et le calcul de $R$ : on somme simplement les volumes d'eau effectivement reçus.

## Partie V — Disdromètre optique

### Q19
#### Solution
- **Élimination de la composante continue** par un **filtre RC passe-haut** avec un condensateur en série, une résistance entre la sortie et la masse et la tension de sortie prise aux bornes de la résistance. On choisit $RC$ grand devant la durée du passage pour peu déformer l'impulsion.
- **Inversion du signal** : un **amplificateur opérationnel en montage inverseur** (gain $-1$, deux résistances égales).

### Q20
#### Solution
Le signal $s(t)$ est non nul tant que la goutte occulte le faisceau. Notons $t_0$ (début), $t_1$ (début du palier à $s_{max}$), $t_2$ (fin du palier), $t_3$ (fin).

La goutte, de diamètre $D < h$, est entièrement dans le faisceau d'épaisseur $h$ entre $t_1$ et $t_2$. Elle parcourt alors $h - D$, tandis que l'entrée et la sortie durent $D/v$ chacune.

On a donc $v(t_1 - t_0) = D$ et $v(t_2 - t_0) = h$, d'où :
$$v = \frac{1{,}0\times10^{-2}}{(2{,}8 - 1{,}3)\times10^{-3}}$$
$$\boxed{v \approx 6{,}7\ \mathrm{m/s}}$$
(Cohérence : $D = v(t_1-t_0) \approx 6{,}7\times 0{,}3\times10^{-3} \approx 2{,}0$ mm, et $v(t_3-t_0) = h + D = 12$ mm.)

### Q21
#### Solution
Après suppression de $kI_0$ et inversion, la tension vaut $kI(t)$. On a donc $s(t)=\sqrt{kI(t)}$. Pour un faisceau uniformément éclairé et une goutte entièrement dans le faisceau, la fraction occultée est le rapport de l'aire projetée $\pi D^2/4$ à la section $hl$ du faisceau.
$$I_{max} = I_0\,\frac{\pi D^2}{4hl}$$
$$s_{max} = \sqrt{\frac{\pi k I_0}{4hl}}\,D$$
$$\boxed{s_{max} = K' D}$$
$$K' = \sqrt{\frac{\pi k I_0}{4hl}}$$

### Q22
#### Solution
Le disdromètre optique est **non intrusif** et mesure **simultanément la vitesse et le diamètre** grâce aux temps de passage et à l'amplitude du signal. Ces deux mesures sont indépendantes de la loi de chute supposée pour le modèle à impact.

## Partie VI — Théorie géométrique de l'arc-en-ciel

### Q23
#### Solution
**Lois de Descartes de la réfraction** : (1) le rayon réfracté appartient au plan d'incidence ; (2) $n_1\sin i_1 = n_2\sin i_2$. Avec $n_{air} = 1$ et $n_{eau} = n$ :
$$\boxed{\sin i = n\sin r}$$

### Q24
#### Solution
Chaque corde intérieure fait le même angle avec les rayons de la sphère à ses extrémités, car ils forment un triangle isocèle avec cette corde. La loi de la réflexion conserve cet angle $r$, puis la réfraction à la sortie redonne l'angle $i$.

Déviations subies par le rayon : à l'entrée $i - r$, à la réflexion interne $\pi - 2r$, à la sortie $i - r$. Avec la convention de signe de l'énoncé (opposé de la déviation totale) :
$$\Delta = 2(i-r) + (\pi - 2r)$$
$$\boxed{\Delta = \pi - 4r + 2i}$$
Avec $x = \sin i$, $r = \arcsin(x/n)$ et $i = \arcsin x$ :
$$\boxed{\Delta(x) = \pi + 2\arcsin x - 4\arcsin\frac{x}{n}}$$

### Q25
#### Solution
$$\frac{d\Delta}{dx} = \frac{2}{\sqrt{1-x^2}} - \frac{4}{n\sqrt{1-x^2/n^2}}$$
L'extremum vérifie $d\Delta/dx = 0$ :
$$\frac{2}{\sqrt{1-x^2}} = \frac{4}{n\sqrt{1-x^2/n^2}}$$
En élevant au carré : $\dfrac{4}{1-x^2} = \dfrac{16}{n^2 - x^2}$, soit $n^2 - x^2 = 4 - 4x^2$, donc $3x^2 = 4 - n^2$ :
$$\boxed{x_m = \sin i_m}$$
$$\sin i_m = \sqrt{\frac{4 - n^2}{3}}$$
Pour l'eau, $1<n<2$. Sur $[0,1[$, les deux termes que l'on soustrait dans la dérivée sont positifs. Leur différence a donc le signe de la différence de leurs carrés, soit celui de $3x^2+n^2-4$. La dérivée passe du signe négatif au signe positif en $x_m$. C'est bien un **minimum**.

### Q26
#### Solution
Sur la figure 8, quand $i$ passe de $50^\circ$ à $70^\circ$, la déviation reste comprise entre environ $137{,}5^\circ$ et $140^\circ$. La tangente est horizontale au minimum, vers $i_m=60^\circ$ à la précision du tracé.

Tout un intervalle d'incidences voisines de $i_m$ envoie donc de la lumière dans un petit intervalle angulaire autour de $\Delta_m$. Cette **accumulation de lumière** explique la luminosité de l'arc.

### Q27
#### Solution
On calcule $i_m=\arcsin x_m$ et $r_m=\arcsin(x_m/n)$, puis $\Delta_m=180^\circ+2i_m-4r_m$ sans arrondir les valeurs intermédiaires.

- Violet ($\lambda=400$ nm, $n=1{,}343$) avec $i_m\simeq58{,}83^\circ$ et $r_m\simeq39{,}58^\circ$.

$$\boxed{x_m\simeq0{,}856\quad\text{et}\quad\Delta_m\simeq139{,}4^\circ}$$

- Rouge ($\lambda=700$ nm, $n=1{,}330$) avec $i_m\simeq59{,}58^\circ$ et $r_m\simeq40{,}42^\circ$.

$$\boxed{x_m\simeq0{,}862\quad\text{et}\quad\Delta_m\simeq137{,}5^\circ}$$

### Q28
#### Solution
Le Soleil est dans le dos de l'observateur. La direction de propagation du rayon émergent fait l'angle $\Delta_m$ avec celle du rayon incident. Pour regarder la goutte, l'œil vise dans le sens opposé au rayon émergent. Le rayon angulaire de l'arc autour du point antisolaire vaut donc $180^\circ-\Delta_m$.

```text
Soleil                         Rideau de pluie
  ──────────────────────────────→● rouge
                               ↙ │
                             ╱   │
                           ╱     │
  ───────────────────────╳──────→● bleu
                       ╱      ↙  │
                     ╱     ╱     │
                   ↙    ╱        │
                 ╱   ↙           │
               ╱  ╱              │
             ╱ ╱                 │
           ╱╱                    │
  Œil    ○·······················→ direction antisolaire
```

Le schéma exagère la séparation des couleurs. D'après Q27, le rayon angulaire vaut $42{,}5^\circ$ pour le rouge et $40{,}6^\circ$ pour le violet. Le bleu, d'indice intermédiaire, se situe entre les deux. **Le rouge est à l'extérieur de l'arc et le bleu plus à l'intérieur.**

## Partie VII — Théorie ondulatoire de l'arc-en-ciel

### Q29
#### Solution
a) Pour la lumière visible, $\lambda \in [400; 700]$ nm et $\omega = 2\pi c/\lambda$, soit $\omega \in [2{,}7\times10^{15}; 4{,}7\times10^{15}]$ rad/s :
$$\boxed{\omega \simeq 4\times10^{15}\ \mathrm{rad/s}\ \text{pour une longueur d'onde de }500\ \mathrm{nm}}$$

b) L'œil ne peut pas suivre les variations de période $2\pi/\omega \sim 10^{-15}$ s : la moyenne est calculée sur la **durée de réponse de l'œil** (persistance rétinienne), soit $\tau \approx 0{,}1$ s, avec $\tau \gg 2\pi/\omega$.

c) Posons $A_j=\omega_j t-k_j x_j+\varphi_j$. En développant le carré de $s_1+s_2$ et en utilisant la moyenne de $\cos^2$ sur un grand nombre de périodes, on obtient
$$\boxed{I(P)=I_1+I_2+I_{12}(P)}$$
avec $I_j=Ka_j^2/2$ et
$$I_{12}(P)=Ka_1a_2\left\langle\cos(A_1+A_2)+\cos(A_1-A_2)\right\rangle_\tau.$$
Le terme à la pulsation $\omega_1+\omega_2$ est négligeable en moyenne. Pour l'autre terme, posons $\Delta\omega=\omega_1-\omega_2$ et notons $\psi$ le déphasage $A_1-A_2$ au milieu de la durée d'observation. En intégrant le cosinus sur cet intervalle, il vient
$$
\frac{1}{\tau}\int_{-\tau/2}^{\tau/2}\cos(\psi+\Delta\omega\,u)\,du
=\cos\psi\,\frac{\sin(\Delta\omega\,\tau/2)}{\Delta\omega\,\tau/2}.
$$
Le quotient de sinus par son argument vaut 1 par continuité à pulsations égales. Si $|\Delta\omega|\tau\gg1$, le terme croisé devient négligeable. Des interférences bien visibles demandent des ondes cohérentes, de déphasage constant ou très lentement variable pendant la mesure.

Pour $\omega_1=\omega_2$ et les phases initiales constantes du sujet,
$$I_{12}(P)=Ka_1a_2\cos\!\big(k(x_2-x_1)+\varphi_1-\varphi_2\big).$$
Même alors, le terme croisé s’annule en $P$ si une amplitude est nulle ou si le déphasage vaut $\pi/2$ modulo $\pi$.

d) Si $\omega_1 = \omega_2 = \omega$ et $\varphi_1 = \varphi_2$, avec $k = n\omega/c = 2\pi n/\lambda$ :
$$I_{12} = 2\sqrt{I_1I_2}\cos\left(\frac{2\pi}{\lambda}\,n(x_1 - x_2)\right)$$
$$\boxed{I(P) = I_1 + I_2 + 2\sqrt{I_1I_2}\cos\left(\frac{2\pi\,\delta(P)}{\lambda}\right)}$$
$$\delta(P) = n(x_1 - x_2)$$
$\delta(P)$ est la **différence des chemins optiques** $S_1P$ et $S_2P$ dans le milieu d'indice $n$.

### Q30
#### Solution
À intensités fixées, $I(\delta)$ est une sinusoïde de période $\lambda$, centrée sur $I_1+I_2$. Elle atteint ses maxima pour $\delta=m\lambda$ et ses minima pour $\delta=(m+1/2)\lambda$, avec $m\in\mathbb Z$.

```text
             I
             ↑
       I_max ●──╮             ╭──●──╮             ╭──●
             │   ╲           ╱       ╲           ╱
     I₁ + I₂ ├····╲·········╱·········╲·········╱····
             │     ╲       ╱           ╲       ╱
       I_min │      ╰──●──╯             ╰──●──╯
             └─────────┬─────────┬─────────┬─────────┬──→ δ
             0        λ/2        λ       3λ/2       2λ
```

D'après Q29d, $I_{max}=(\sqrt{I_1}+\sqrt{I_2})^2$ et $I_{min}=(\sqrt{I_1}-\sqrt{I_2})^2$. Les premières franges de la photo 5 sont très contrastées, donc **les deux intensités sont voisines**. Un minimum nul impliquerait $I_1=I_2$. La photographie seule ne permet pas de trancher l'égalité exacte.

### Q31
#### Solution
Les deux rayons émergents étant **parallèles**, ils interfèrent **à l'infini** : en pratique dans le plan focal d'une lentille convergente, ou directement **sur la rétine de l'œil** (le cristallin focalise les rayons parallèles en un point du plan focal).

### Q32
#### Solution
Interférences constructives : la différence de marche est un multiple entier de la longueur d'onde :
$$\boxed{D\big[\cos i_2 - \cos i_1 - 2n(\cos r_2 - \cos r_1)\big] = m\lambda}$$
pour tout entier relatif $m$.
Écrivons $\delta=D f(\theta)$, où $\theta$ repère la direction d'observation. Entre deux franges claires consécutives, $f$ varie en valeur absolue de $\lambda/D$. Pour une même direction où $f'(\theta)\ne 0$, on obtient localement
$$|\Delta\theta|\simeq\frac{\lambda}{D\,|f'(\theta)|}.$$
**Les petites gouttes donnent les franges les plus espacées.** L'espacement n'est pas uniforme puisque la pente de $f$ dépend de la direction.

### Q33
#### Solution
D'après la loi de Descartes, $r_j=\arcsin(\sin i_j/n)$.

Pour $i_1=50{,}13^\circ$, $i_2=67{,}98^\circ$ et $n=1{,}330$, on trouve $r_1\simeq35{,}24461^\circ$ et $r_2\simeq44{,}18939^\circ$.

On pose $\delta=BD$. En conservant toute la précision des angles dans le calcul,
$$
\begin{aligned}
B&=\cos i_2-\cos i_1-2n(\cos r_2-\cos r_1)\\
 &\simeq -0{,}266117638+0{,}265085440\\
 &\simeq -1{,}03220\times10^{-3}.
\end{aligned}
$$
La frange claire d'ordre $-2$ vérifie $BD=-2\lambda$. Pour $\lambda=700$ nm,
$$D=\frac{-2\times700\times10^{-9}}{-1{,}03220\times10^{-3}}\ \mathrm{m}.$$
$$\boxed{D\simeq1{,}36\ \mathrm{mm}}$$

Le parallélisme est approché dans les données. Avec les angles fournis, Q24 donne des déviations de $139{,}28^\circ$ et $139{,}20^\circ$. Le calcul conserve ces incidences et admet le parallélisme demandé.

## Partie VIII — Valorisation des eaux de pluie par électrolyse en ligne

### Q34
#### Solution
- **Anode (+)** : oxydation de l'eau : $2\,\mathrm{H_2O} \rightarrow \mathrm{O_2} + 4\,\mathrm{H^+} + 4e^-$ ;
- **Cathode (−)** : réduction des ions $\mathrm{H^+}$ : $4\,\mathrm{H^+} + 4e^- \rightarrow 2\,\mathrm{H_2}$.

Pour une unité stœchiométrique d'eau (2 électrons échangés) :
- anode : $\mathrm{H_2O} \rightarrow \tfrac{1}{2}\mathrm{O_2} + 2\mathrm{H^+} + 2e^-$ ;
- cathode : $2\mathrm{H^+} + 2e^- \rightarrow \mathrm{H_2}$ ;
- bilan :
$$\boxed{\mathrm{H_2O(l)} \rightarrow \mathrm{H_2(g)} + \tfrac{1}{2}\mathrm{O_2(g)}}$$

### Q35
#### Solution
Pour le couple $\mathrm{O_2/H_2O}$ : $\mathrm{O_2} + 4\mathrm{H^+} + 4e^- \rightarrow 2\mathrm{H_2O}$, $E^\circ = 1{,}23$ V, donc $\Delta_f G^\circ(\mathrm{H_2O,l}) = -\dfrac{4F E^\circ}{2} = -2\times 96500\times 1{,}23 \approx -237{,}4\ \mathrm{kJ/mol}$.

Pour le bilan de l'électrolyse ($n = 2$ électrons, $E^\circ_{cell} = 0 - 1{,}23 = -1{,}23$ V) :
$$\Delta_r G^\circ=-2FE^\circ_{cell}=2\times96500\times1{,}23\ \mathrm{J/mol}$$
$$\boxed{\Delta_r G^\circ \approx +237\ \mathrm{kJ/mol}}$$
Avec $\Delta_r G^\circ=-RT\ln K^\circ$, on obtient
$$K^\circ = \exp\left(-\frac{237390}{8{,}31\times 298}\right)$$
$$\boxed{K^\circ \approx 2{,}3\times10^{-42}}$$

### Q36
#### Solution
$$\Delta_r H^\circ = \Delta_f H^\circ(\mathrm{H_2}) + \tfrac{1}{2}\Delta_f H^\circ(\mathrm{O_2}) - \Delta_f H^\circ(\mathrm{H_2O,l})$$
$$\boxed{\Delta_r H^\circ = +285{,}5\ \mathrm{kJ/mol}}$$
La réaction est endothermique et produit des gaz ($\Delta_r S^\circ > 0$) : $\Delta_r G^\circ = \Delta_r H^\circ - T\Delta_r S^\circ$ **décroît quand $T$ augmente**, donc la tension minimale $U_{min} = \Delta_r G^\circ/(nF)$ diminue. Il est préférable de pratiquer l'électrolyse à **haute température** (une partie de l'énergie est alors fournie sous forme de chaleur ; la cinétique est aussi améliorée).

### Q37
#### Solution
La flèche de $U$ pointe vers la gauche sur la figure 10. La borne positive alimente donc l'anode à gauche et la borne négative est reliée à la cathode à droite.

```text
                          ← U
             ┌───── (+ générateur −) ─────┐
             │                            │
       I ↓   │   ↑ e⁻              e⁻ ↓   │   ↑ I
             │                            │
        O₂ ↑ │                            │ ↑ H₂
       │  anode (+)      I →       cathode (−)  │
       │     │          H⁺ →              │     │
       │     │          ← OH⁻             │     │
       └────────────────────────────────────────┘
```

Les électrons vont de l'anode à la borne positive et de la borne négative à la cathode. Le courant circule en sens inverse dans chaque fil. Dans la solution, les cations se dirigent vers la cathode et les anions vers l'anode.

### Q38
#### Solution
Pour des pressions de gaz de 1 bar, la loi de Nernst à 298 K donne, en volts,
$$E(\mathrm{O_2/H_2O})=1{,}23-0{,}06\,\mathrm{pH},$$
$$E(\mathrm{H^+/H_2})=-0{,}06\,\mathrm{pH}.$$
Au démarrage, le pH est le même aux deux électrodes. Les deux corrections se compensent dans la tension réversible.
$$U_{min} = E(\mathrm{O_2/H_2O}) - E(\mathrm{H^+/H_2})$$
$$\boxed{U_{min} = 1{,}23\ \mathrm{V}}$$

### Q39
#### Solution
Sur la figure 11, la branche de courant négatif correspond à la réduction des ions $\mathrm{H^+}$ du couple $\mathrm{H^+/H_2}$ à la cathode et la branche de courant positif à l'oxydation de l'eau du couple $\mathrm{O_2/H_2O}$ à l'anode. Les repères $0$ et $1{,}23$ V sont les potentiels standard.

Les surpotentiels seuils déplacent le potentiel de l'anode de $+0{,}77$ V et celui de la cathode de $-0{,}07$ V. À pH commun, les termes en pH de Q38 s'éliminent encore.
$$U_{cin} = (1{,}23 + 0{,}77) - (0 - 0{,}07)$$
$$\boxed{U_{cin} = 2{,}07\ \mathrm{V}}$$
soit $1{,}23 + 0{,}77 + 0{,}07 = 2{,}07$ V.

### Q40
#### Solution
À 298 K, l'eau pure contient très peu d'ions, $[\mathrm{H^+}]=[\mathrm{OH^-}]=10^{-7}\ \mathrm{mol/L}$. Sa conductivité est donc très faible et la résistance $R$ de la solution très grande. Pour une tension imposée juste au-dessus du seuil, la chute ohmique $RI$ ne peut dépasser $U-U_{cin}$, d'où un courant **extrêmement faible**.

### Q41
#### Solution
L'ajout de NaCl apporte des ions $\mathrm{Na^+}$ et $\mathrm{Cl^-}$ de même concentration initiale. Avec $M(\mathrm{NaCl})=58{,}5\ \mathrm{g/mol}$,
$$c=\frac{0{,}100\ \mathrm{g/L}}{58{,}5\ \mathrm{g/mol}}\simeq1{,}71\times10^{-3}\ \mathrm{mol/L}.$$

**À la cathode**, le couple $\mathrm{Na^+/Na}$ a un potentiel d'équilibre $-2{,}71+0{,}06\log_{10}(c/c^\circ)\simeq-2{,}88$ V, avec $c^\circ=1\ \mathrm{mol/L}$. La réduction de l'eau en dihydrogène reste donc privilégiée, son seuil valant $-0{,}06\,\mathrm{pH}-0{,}07$ V.

**À l'anode**, l'oxydation des chlorures concurrence celle de l'eau. Pour les pressions de gaz de 1 bar, la loi de Nernst et les surpotentiels sur platine donnent les seuils suivants, en volts.
$$
\begin{aligned}
E_{a,\mathrm{Cl_2}}&=1{,}36-0{,}06\log_{10}(c/c^\circ)+0{,}08\\
&\simeq 1{,}61,\\
E_{a,\mathrm{O_2}}&=1{,}23-0{,}06\,\mathrm{pH}+0{,}77\\
&=2{,}00-0{,}06\,\mathrm{pH}.
\end{aligned}
$$

Le pH local de l'eau de pluie n'est pas donné. À pH 7, le seuil du dioxygène est de $1{,}58$ V, légèrement inférieur à celui du dichlore. À la concentration initiale, l'ordre s'inverse pour un pH inférieur à environ $6{,}6$. Les deux oxydations peuvent coexister si les deux seuils sont dépassés.

Dans le cas de la **production de dichlore envisagée par le sujet**, seule la réaction anodique change. La réduction cathodique de Q34 s'écrit ici avec l'eau et les ions hydroxyde.

- anode : $2\mathrm{Cl^-} \rightarrow \mathrm{Cl_2} + 2e^-$ ;
- cathode : $2\mathrm{H_2O} + 2e^- \rightarrow \mathrm{H_2} + 2\mathrm{OH^-}$ ;
- bilan :
$$\boxed{2\,\mathrm{Cl^-} + 2\,\mathrm{H_2O} \rightarrow \mathrm{Cl_2(g)} + \mathrm{H_2(g)} + 2\,\mathrm{OH^-}}$$

### Q42
#### Solution
On suppose que tous les ions chlorure ajoutés sont oxydés et que la totalité du courant sert à l'oxydation des chlorures à l'anode. D'après Q41, chaque ion chlorure libère un électron. La charge nécessaire par unité de volume est donc, avec $c=100/58{,}5\simeq1{,}71\ \mathrm{mol/m^3}$,
$$\frac{Q}{V}=Fc\simeq1{,}65\times10^5\ \mathrm{C/m^3}.$$
En une heure, $Q=I\Delta t=10\times3600=3{,}6\times10^4$ C. Le volume correspondant est $V=Q/(Fc)\simeq0{,}218\ \mathrm{m^3}$, soit un débit théorique
$$\boxed{\frac{V}{\Delta t}\simeq0{,}22\ \mathrm{m^3/h}\simeq220\ \mathrm{L/h}}.$$
Le débit réel dépend de la fraction de chlorure à convertir et du rendement faradique de production du dichlore.

### Q43
#### Solution
$$\boxed{\mathrm{Cl_2 + H_2O \rightarrow HClO + HCl}}$$
Le chlore passe du nombre d'oxydation 0 (dans $\mathrm{Cl_2}$) à $+1$ (dans $\mathrm{HClO}$) et à $-1$ (dans $\mathrm{HCl}$) : c'est une **réaction d'oxydo-réduction** (dismutation du dichlore), et non une réaction acido-basique.

## Bilan

- **Partie I** : chute avec frottement quadratique ; à vitesse limite, poids = traînée, d'où $v_{lim} = K\sqrt{D}$ avec $K = \sqrt{\rho g/(6C\rho_a)} \approx 145\ \mathrm{m^{1/2}\,s^{-1}}$ (4,6 / 7,9 / 10,2 m/s pour 1 / 3 / 5 mm) ; modèle valable seulement aux tailles intermédiaires (régime visqueux aux petits $D$, déformation aux gros $D$).
- **Partie II** : oscillateur forcé $\ddot{Z} + \gamma\dot{Z} + \beta Z = F/M$ ($\gamma = \lambda/M$, $\beta = k/M$) ; régime critique $\beta = \gamma^2/4$.
  Si $\gamma\tau \gg 1$, $Z(\tau) \approx F_0/k \propto D^3$ ($\alpha = 3$), $\tau = \xi D/v_{lim}$.
- **Partie III** : plan infini chargé (Gauss) : $|E| = \sigma/(2\varepsilon_0)$ de chaque côté ; condensateur plan : $|E| = Q/(\varepsilon S)$ ; d'où $u \propto Q \propto F_0 \propto D^3$.
- **Partie IV** : $G = NS\xi D$ puis $G = S\xi n_0 D_0^2$ (Marshall-Palmer, $\langle D\rangle = D_0$) ; $S_{max} \approx 85\ \mathrm{cm^2}$ ; $R = \int n v_{lim} \pi D^3/6\, dD \approx 5{,}1\times10^3$ mm/h pour $D_0 = 1{,}5$ mm.
  Pour l’histogramme, $R \approx \frac{\pi}{6ST}\sum N_i D_i^3$.
- **Partie V** : passe-haut (condensateur) + AOP inverseur + racine carrée ; $v = h/(t_2-t_0) \approx 6{,}7$ m/s ; $s_{max} = K'D$ avec $K' = \sqrt{\pi k I_0/(4hl)}$.
- **Partie VI** : $\sin i = n\sin r$ ; $\Delta = \pi - 4r + 2i$ ; extremum en $\sin i_m = \sqrt{(4-n^2)/3}$.
  On obtient $\Delta_m \approx 139{,}4^\circ$ (violet) et $137{,}5^\circ$ (rouge) ; rouge à l'extérieur de l'arc.
- **Partie VII**. Pour des ondes synchrones de même phase initiale, $I=I_1+I_2+2\sqrt{I_1I_2}\cos(2\pi\delta/\lambda)$ avec $\delta=n(x_1-x_2)$. Les rayons parallèles interfèrent à l'infini. Les franges claires vérifient $\delta=m\lambda$ et sont plus espacées pour les petites gouttes. En Q33, $D\simeq1{,}36$ mm pour l'ordre $-2$.
- **Partie VIII** : électrolyse de l'eau $\mathrm{H_2O} \rightarrow \mathrm{H_2} + \tfrac{1}{2}\mathrm{O_2}$, $\Delta_r G^\circ \approx +237$ kJ/mol, $K^\circ \approx 2{,}3\times10^{-42}$, $\Delta_r H^\circ = +285{,}5$ kJ/mol (haute température préférable), $U_{min} = 1{,}23$ V, $U_{cin} = 2{,}07$ V (surtensions 0,77 V et 0,07 V).
  L’eau pure est peu conductrice. Si les chlorures sont oxydés, le bilan est $2\mathrm{Cl^-} + 2\mathrm{H_2O} \rightarrow \mathrm{Cl_2} + \mathrm{H_2} + 2\mathrm{OH^-}$, soit un débit théorique d'environ 0,22 m³/h à 10 A ; $\mathrm{Cl_2 + H_2O \rightarrow HClO + HCl}$ (dismutation, redox).
