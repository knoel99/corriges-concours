# CCINP MPI — Physique-chimie 2023 · Corrigé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | mistral-large-4 | high · vitesse non renseignée | non renseignée | — |
| Révision | GPT-6.3 Astra | ultra · standard | 15/12/2026 | [voir le diff](https://github.com/knoel99/corriges-concours/commit/fbea7db030dac30053a9f35c99575d7b7f221377#diff-d79f696538d7e68eca78d5a32cc15e4405e8fa8afeeb0090d0d3c13fa246361d) |

## Présentation du sujet

Épreuve spécifique Physique-chimie du concours CCINP, filière MPI, session 2023 (durée 4 h, calculatrices autorisées). Le sujet, intitulé « Le soleil a rendez-vous avec la pluie », porte sur les gouttes d'eau et l'arc-en-ciel. Il est constitué de **huit parties indépendantes et 42 questions** :

- **Parties I–III** : chute des gouttes dans l'air (vitesse limite, modèle de frottement quadratique), puis deux disdromètres à impact (platine sur suspension masse-ressort amorti ; capteur piézoélectrique) ;
- **Partie IV** : dimensionnement du disdromètre (distribution de Marshall-Palmer, surface maximale du capteur) et étalonnage par pluviométrie (intensité R de l'averse) ;
- **Partie V** : disdromètre optique (traitement du signal, vitesse et diamètre d'une goutte) ;
- **Parties VI–VII** : arc-en-ciel, théorie géométrique (déviation, caustique) puis théorie ondulatoire (interférences, arcs surnuméraires) ;
- **Partie VIII** : effet tunnel quantique et analogie avec l'« effet tunnel optique » dans une goutte d'eau.

## Partie I — Vitesse des gouttes de pluie

### Q1
#### Solution
Un **référentiel galiléen** est un référentiel dans lequel le principe d'inertie s'applique : tout point matériel soumis à une résultante des forces nulle est au repos ou en mouvement rectiligne uniforme. Le référentiel terrestre est, à l'échelle de la chute d'une goutte, une bonne approximation de référentiel galiléen.

La goutte étant supposée sphérique de diamètre $D$ et de masse volumique $\rho$, sa masse vaut :

$$m = \rho\,\frac{\pi D^3}{6}$$

Le **poids** est l'action mécanique de la Terre sur la goutte, appliquée au centre d'inertie, colinéaire à $\vec{g} = g\,\vec{e_z}$ avec $\vec{e_z}$ vertical descendant :

$$\boxed{\vec{P} = m\vec{g} = \frac{\pi}{6}\,\rho\, g\, D^3\,\vec{e_z}}$$

### Q2
#### Solution
L'expression $\vec{F}_{frott} = -C\pi\rho_a D^2 v^2\,\vec{e_z}$ est homogène à une force :

$$\begin{aligned}
[C\pi\rho_a D^2 v^2] &= \mathrm{kg\,m^{-3}\cdot m^2\cdot (m\,s^{-1})^2}\\
&= \mathrm{kg\,m\,s^{-2}}\\
&= \mathrm{N}.
\end{aligned}$$

Le coefficient $C$ (et le facteur $\pi$) est donc **sans dimension**.

### Q3
#### Solution
Deuxième loi de Newton appliquée à la goutte dans le référentiel terrestre supposé galiléen, en projetant sur $\vec{e_z}$ vertical descendant, avec $\vec{v} = v\,\vec{e_z}$ :

$$m\frac{dv}{dt} = mg - C\pi\rho_a D^2 v^2$$

À la vitesse limite, $dv/dt = 0$ :

$$C\pi\rho_a D^2 v_{lim}^2 = \frac{\pi}{6}\rho g D^3$$

$$v_{lim}^2 = \frac{\rho g}{6C\rho_a}\,D$$

$$\boxed{\begin{aligned}
\vec{v}_{lim} &= K\sqrt{D}\,\vec{e_z}\\
K &= \sqrt{\frac{\rho g}{6C\rho_a}}
\end{aligned}}$$

(la racine carrée est cohérente avec l'unité $\mathrm{m^{1/2}\,s^{-1}}$ de $K$ utilisée dans les parties suivantes).

Application numérique : $K = \sqrt{\dfrac{1000\times 9{,}8}{6\times 6{,}0\times10^{-2}\times 1{,}3}} \approx 1{,}45\times10^{2}\ \mathrm{m^{1/2}\,s^{-1}}$.

$$v_{lim}(1\ \mathrm{mm}) \approx 4{,}6\ \mathrm{m\,s^{-1}}$$

$$v_{lim}(3\ \mathrm{mm}) \approx 7{,}9\ \mathrm{m\,s^{-1}}$$

$$v_{lim}(5\ \mathrm{mm}) \approx 10{,}2\ \mathrm{m\,s^{-1}}$$

### Q4
#### Solution
La figure 1 montre que les pointillés passent **hors des barres d'incertitude** aux deux extrémités de la gamme. À $1\ \mathrm{mm}$ et $5\ \mathrm{mm}$, on mesure environ $4{,}0$ et $9{,}1\ \mathrm{m\,s^{-1}}$, contre $4{,}6$ et $10{,}2\ \mathrm{m\,s^{-1}}$ d'après Q3.

Les pointillés donnent environ $10{,}6\ \mathrm{m\,s^{-1}}$ à $5\ \mathrm{mm}$, ce qui correspond à la valeur de $K$ adoptée en partie II.

L'accord est meilleur autour de $2{,}5\ \mathrm{mm}$. Pour les petites gouttes, la loi de frottement quadratique à coefficient constant peut être inadaptée. Pour les grosses, un aplatissement de la goutte pourrait augmenter la traînée et expliquer que la vitesse mesurée plafonne alors que le modèle prévoit une croissance en $\sqrt D$.

## Partie II — Disdromètre à impact avec platine

### Q5
#### Solution
D'après la figure 2, le support est sous la platine. Le poids comprime donc le ressort. À l'équilibre, sa force vers le haut compense le poids de la platine.

$$k(l_0-l_{eq}) = Mg$$

$$\boxed{l_{eq} = l_0 - \frac{Mg}{k}}$$

### Q6
#### Solution
Un déplacement $Z$ vers le bas raccourcit le ressort, donc $l = l_{eq}-Z$. Sa force sur la platine est $k(l-l_0)\vec{e_z}$. Dans le référentiel galiléen du support, la deuxième loi de Newton projetée sur l'axe descendant donne

$$M\ddot{Z} = Mg + k(l_{eq}-Z-l_0) - \lambda\dot{Z} + F(t)$$

Le poids se compense avec la force du ressort à l'équilibre (Q5). Il reste

$$M\ddot{Z} = -kZ - \lambda\dot{Z} + F(t)$$

$$\boxed{\begin{aligned}
\ddot{Z} + \gamma\dot{Z} + \beta Z &= \frac{F(t)}{M}\\
\gamma &= \frac{\lambda}{M}\\
\beta &= \frac{k}{M}
\end{aligned}}$$

### Q7
#### Solution
$\tau$ est la **durée de l'impact**. La goutte s'écrase sur la platine. Entre le premier contact et l'arrivée de sa partie supérieure, celle-ci parcourt une distance de l'ordre de $D$ à une vitesse de l'ordre de $v_{lim}$. On estime donc

$$\tau(D) \approx \frac{D}{v_{lim}(D)}$$

Avec $v_{lim} = K\sqrt{D}$ et le facteur correctif $\xi = 0{,}65$ :

$$\tau(D) = \xi\,\frac{D}{K\sqrt{D}} = \frac{\xi}{K}\sqrt{D}$$

Application numérique pour $D = 2{,}5$ mm : $v_{lim} = 150\times\sqrt{2{,}5\times10^{-3}} = 7{,}5\ \mathrm{m\,s^{-1}}$, puis :

$$\tau = 0{,}65\times\frac{2{,}5\times10^{-3}}{7{,}5} \approx 2{,}2\times10^{-4}\ \mathrm{s}$$

$$\boxed{\tau \approx 0{,}22\ \mathrm{ms}}$$

### Q8
#### Solution
a) À $\beta$ fixé, on cherche la réponse la plus rapide **sans dépassement** à un échelon. L’équation caractéristique est $r^2+\gamma r+\beta=0$. Si $\gamma<2\sqrt{\beta}$, la réponse oscille. Sinon, le mode le plus lent décroît avec le taux

$$\frac{\gamma-\sqrt{\gamma^2-4\beta}}{2}
= \frac{2\beta}{\gamma+\sqrt{\gamma^2-4\beta}}.$$

Ce taux est maximal au seuil du **régime critique**, pour $\gamma=2\sqrt{\beta}$. Ainsi

$$\boxed{\beta = \frac{\gamma^2}{4}}$$

b) Pour $0<t<\tau$, la force vaut $F_0$. La solution particulière constante est $F_0/k$ puisque $\beta=k/M$. La racine double $-\gamma/2$ donne la solution générale

$$Z(t)=\frac{F_0}{k}+(A+Bt)e^{-\gamma t/2}.$$

La platine est initialement au repos à l'équilibre. Ainsi $Z(0)=0$ impose $A=-F_0/k$, puis $\dot Z(0)=0$ donne $B=\gamma A/2=-\gamma F_0/(2k)$. On obtient

$$\boxed{Z(t) = \frac{F_0}{k}\left[1 - \left(1+\frac{\gamma t}{2}\right)e^{-\gamma t/2}\right]}$$

c) On aurait $Z(\tau) = F_0/k$ exactement si $\left(1+\frac{\gamma\tau}{2}\right)e^{-\gamma\tau/2} = 0$, ce qui est impossible à $\gamma$ fini. On choisit donc $\gamma$ tel que le régime transitoire soit terminé avant la fin de l'impact, c'est-à-dire $\gamma\tau \gg 1$. Alors $Z(\tau) \approx F_0/k$.

Or $F_0 = m(D)\,v_{lim}(D)/\tau(D)$ avec $m = \pi\rho D^3/6$, $v_{lim} = K\sqrt{D}$ et $\tau = \xi D/v_{lim}$ :

$$F_0 = \frac{\pi\rho D^3}{6}\cdot K\sqrt{D}\cdot\frac{K\sqrt{D}}{\xi D} = \frac{\pi\rho K^2}{6\xi}\,D^3$$

$$Z(\tau) \approx \frac{F_0}{k} = \frac{\pi\rho K^2}{6\xi k}\,D^3$$

$$\boxed{Z(\tau) \propto D^{\alpha}\ \text{avec}\ \alpha = 3}$$

d) Posons $H(t)=1-(1+\gamma t/2)e^{-\gamma t/2}$. À $t=\tau$, la force retombe à zéro. Pour $t\geq\tau$, on soustrait par linéarité la réponse au même échelon retardé de $\tau$.

$$Z(t)=\frac{F_0}{k}\big[H(t)-H(t-\tau)\big].$$

Comme $H'(t)=(\gamma^2 t/4)e^{-\gamma t/2}$, la vitesse reste positive à $\tau$. Elle s'annule lorsque $t e^{-\gamma\tau/2}=t-\tau$, puis devient négative. Le maximum se situe donc **juste après** $\tau$ dans le régime de c).

$$t_{max}=\frac{\tau}{1-e^{-\gamma\tau/2}}\approx\tau.$$

La courbe part de zéro à tangente horizontale, atteint presque le plateau puis redescend vers zéro.

```text
 Z(t)
F0/k ┤      ╭──────────╮
     │    ╭─╯          ╰─╮
     │   ╭╯              ╰╮
     │  ╭╯                ╰─╮
   0 ┼──╯──────────────┬────╰─────────────┬──→ t
     0                 τ                  2τ
```

e) On mesure le maximum du signal. Dans l'approximation de c), $Z_{max}\approx Z(\tau)\approx F_0/k$. On en déduit

$$\boxed{D \approx \left(\frac{6\xi k\,Z_{max}}{\pi\rho K^2}\right)^{1/3}}$$

## Partie III — Disdromètre à impact avec piézoélectrique

### Q9
#### Solution
Tout plan passant par $M$ et perpendiculaire au plan chargé est un plan de symétrie de la distribution. Hors de la nappe, $\vec E(M)$ appartient à tous ces plans, donc à leur intersection, la normale à la nappe passant par $M$. Les translations parallèles à la nappe laissent la distribution invariante, donc le champ ne dépend que de $z$.

$$\boxed{\vec{E}(M) = E(z)\,\vec{e_z}}$$

### Q10
#### Solution
**Théorème de Gauss.** Dans le vide, le flux sortant du champ électrique à travers toute surface fermée est égal à la charge intérieure divisée par $\varepsilon_0$.

On prend un cylindre d'axe $Oz$ dont les bases d'aire $S$ sont symétriques par rapport au plan $z=e/2$. Par symétrie de la distribution, $E_z$ prend des valeurs opposées sur les deux bases.

Chacune contribue donc pour $SE$ au flux sortant, où $E$ désigne la composante $E_z$ sur la base supérieure. Le flux latéral est nul. La charge intérieure vaut $\sigma S$ avec $\sigma=Q/S$.

$$2S E = \frac{\sigma S}{\varepsilon_0}$$

$$\boxed{\vec E(M)=
\begin{cases}
\dfrac{\sigma}{2\varepsilon_0}\vec e_z & \text{si } z>e/2,\\
-\dfrac{\sigma}{2\varepsilon_0}\vec e_z & \text{si } z<e/2.
\end{cases}}$$

Sur la nappe idéale d'épaisseur nulle, les deux limites diffèrent et le champ n'a pas de valeur unique.

### Q11
#### Solution
Par superposition des deux plans chargés ($+Q$ en $z = e/2$, $-Q$ en $z = -e/2$) : entre les électrodes, les deux champs ont la même direction (de $+Q$ vers $-Q$) et s'ajoutent ; à l'extérieur, ils se compensent. Dans le vide, on obtient

$$\vec E_{vide}=-\frac{\sigma}{\varepsilon_0}\vec e_z=-\frac{Q}{\varepsilon_0 S}\vec e_z.$$

Dans un matériau de permittivité $\varepsilon$, on remplace $\varepsilon_0$ par $\varepsilon$ :

$$\boxed{\vec E_{piezo}=-\frac{Q}{\varepsilon S}\vec e_z}$$

### Q12
#### Solution
La charge est proportionnelle à la force, $Q=aF(t)$ avec $a$ constant. On choisit $u=V_{+}-V_{-}$. Le champ étant uniforme, $u=Ee$ avec $E=\|\vec E_{piezo}\|=Q/(\varepsilon S)$. Ainsi

$$u(t) = \frac{a\,e}{\varepsilon S}\,F(t)$$

Pendant l'impact ($0 < t < \tau$), $F(t) = F_0 = m(D)\,v_{lim}(D)/\tau(D)$, qui d'après Q8c vaut $\dfrac{\pi\rho K^2}{6\xi}D^3$ :

$$\boxed{u(t) =
\begin{cases}
\dfrac{a\,e}{\varepsilon S}\,\dfrac{\pi\rho K^2}{6\xi}\,D^3 & \text{pour } 0<t<\tau,\\
0 & \text{pour } t>\tau.
\end{cases}}$$

La tension aux bornes du capteur piézoélectrique est bien proportionnelle à $D^3$.

## Partie IV — Dimensionnement et étalonnage du disdromètre à impact

### Q13
#### Solution
Pendant la durée $\tau$ d'un impact, les gouttes qui atteignent la surface $S$ sont celles contenues dans le cylindre de base $S$ et de hauteur $v_{lim}\tau$ :

$$G = N\,S\,v_{lim}\,\tau = N S K\sqrt{D}\cdot\frac{\xi D}{K\sqrt{D}}$$

$$\boxed{G = \xi N S D}$$

Le critère de dimensionnement consiste à demander **au plus un impact en moyenne** pendant $\tau$, soit $G\leq 1$. Des arrivées aléatoires peuvent encore se chevaucher. On vise en pratique $G\ll 1$ pour limiter ce risque. La surface seuil est donc

$$\boxed{S_{max} = \frac{1}{\xi N D}}$$

### Q14
#### Solution
Le diamètre moyen de la distribution est :

$$\langle D\rangle = \frac{\int_0^{\infty} D\,n(D)\,dD}{\int_0^{\infty} n(D)\,dD}$$

Avec $x = D/D_0$ et $\int_0^{\infty} x e^{-x}dx = 1$ :

$$\int_0^{\infty} D\,n_0 e^{-D/D_0}\,dD = n_0 D_0^2\int_0^{\infty} x e^{-x}\,dx = n_0 D_0^2$$

$$\int_0^{\infty} n_0 e^{-D/D_0}\,dD = n_0 D_0$$

$$\boxed{\langle D\rangle = D_0}$$

$D_0$ représente bien le **diamètre moyen** des gouttes de la distribution de Marshall-Palmer.

### Q15
#### Solution
Sur une durée commune $T$, le nombre moyen de gouttes reçues serait $ST\int_0^\infty n(D)v_{lim}(D)\,dD$. Pour le chevauchement, chaque classe contribue pendant sa propre durée $\tau(D)$. En multipliant le débit de chaque classe par cette durée, on obtient le nombre moyen $G$ d'impacts en cours à un instant donné.

$$\begin{aligned}
G &= S\int_0^\infty n(D)v_{lim}(D)\tau(D)\,dD\\
  &= \xi S n_0\int_0^\infty D e^{-D/D_0}\,dD\\
  &= \xi S n_0 D_0^2.
\end{aligned}$$

Le critère de Q13 donne $S_{max} = \dfrac{1}{\xi n_0 D_0^2}$. Application numérique avec $\xi = 6{,}5$, $n_0 = 8{,}0\times10^{3}\ \mathrm{m^{-3}\,mm^{-1}} = 8{,}0\times10^{6}\ \mathrm{m^{-4}}$ et $D_0 = 1{,}5\times10^{-3}$ m :

$$S_{max} = \frac{1}{6{,}5\times 8{,}0\times10^{6}\times(1{,}5\times10^{-3})^{2}} \approx 8{,}5\times10^{-3}\ \mathrm{m^2}$$

$$\boxed{S_{max} \approx 85\ \mathrm{cm^2}}$$

La surface circulaire correspondante a pour diamètre $2\sqrt{S_{max}/\pi}\approx 10{,}4\ \mathrm{cm}$, en accord avec les $10\ \mathrm{cm}$ indiqués sur la photo 2.

### Q16
#### Solution
L'intensité $R$ est la hauteur d'eau déposée par unité de temps : c'est le flux de gouttes (nombre par unité de surface et de temps, $N v_{lim}$) multiplié par le volume d'une goutte $\pi D_0^3/6$ :

$$\boxed{R = \frac{\pi}{6}\,N\,D_0^3\,v_{lim}(D_0)}$$

### Q17
#### Solution
En sommant la contribution de chaque classe de diamètre $dN = n(D)\,dD$ (flux $n(D)\,dD\cdot v_{lim}(D)$, volume $\pi D^3/6$) :

$$\boxed{R = \int_0^{\infty} n(D)\,v_{lim}(D)\,\frac{\pi}{6}D^3\,dD}$$

Avec Marshall-Palmer et $v_{lim} = K\sqrt{D}$, en posant $x = D/D_0$ :

$$R = \frac{\pi}{6}n_0 K\int_0^{\infty} D^{7/2}e^{-D/D_0}\,dD = \frac{\pi}{6}n_0 K D_0^{9/2}\int_0^{\infty} x^{7/2}e^{-x}\,dx$$

Avec $\int_0^{\infty} x^{3{,}5}e^{-x}dx \approx 11{,}6$, $n_0 = 8{,}0\times10^{6}\ \mathrm{m^{-4}}$, $K = 150\ \mathrm{m^{1/2}\,s^{-1}}$, $D_0 = 1{,}5\times10^{-3}$ m :

$$R = \frac{\pi}{6}\times 8{,}0\times10^{6}\times 150\times(1{,}5\times10^{-3})^{9/2}\times 11{,}6 \approx 1{,}4\times10^{-3}\ \mathrm{m\,s^{-1}}$$

$$\boxed{R \approx 5{,}1\times10^{3}\ \mathrm{mm\,h^{-1}}}$$

### Q18
#### Solution
On lit l'effectif $N_{classe}$ de chaque classe sur la figure 4. On assimile les gouttes de la classe à des sphères de diamètre égal au centre $D$ de la classe. Chacune apporte alors un volume $\pi D^3/6$. La hauteur d'eau totale est le volume recueilli divisé par $S$. L'intensité moyenne sur la durée $T$ vaut ainsi

$$\boxed{\overline R \approx \frac{\pi}{6\,S\,T}\sum_{classes} N_{classe}\,D^3}$$

Avec $T=24\ \mathrm h$, $S=80\ \mathrm{cm^2}=8\,000\ \mathrm{mm^2}$ et les diamètres en millimètres, on obtient directement des $\mathrm{mm\,h^{-1}}$. Les effectifs tiennent déjà compte des largeurs de classe et des vitesses de chute.

## Partie V — Disdromètre optique

### Q19
#### Solution
- **Élimination de la composante continue** par un filtre **passe-haut**. On place un condensateur en série et une résistance à la masse, avec la sortie aux bornes de la résistance. Le condensateur bloque le courant continu. On choisit $RC$ très supérieur à la durée de l'impulsion ($1{,}8\ \mathrm{ms}$ sur la figure 6) pour limiter la déformation du signal.
- **Inversion du signal** : amplificateur opérationnel en montage **inverseur** (gain $-1$).

### Q20
#### Solution
La goutte est dans le faisceau de $t_0$ à $t_3$, soit pendant $t_3 - t_0 = 1{,}8$ ms, et elle y parcourt la distance $h + D$.

Le signal croît de $t_0$ à $t_1$ (durée $t_1 - t_0 = 0{,}3$ ms) pendant que la goutte pénètre dans le faisceau, soit un trajet $D$. On a donc $v = D/(t_1-t_0)$ et $h = v\,[(t_3-t_0)-(t_1-t_0)] = v\,(t_3-t_1)$, d'où :

$$v = \frac{h}{t_3-t_1} = \frac{1{,}0\times10^{-2}\ \mathrm{m}}{(3{,}1-1{,}6)\times10^{-3}\ \mathrm{s}}$$

$$\boxed{v \approx 6{,}7\ \mathrm{m\,s^{-1}}}$$

(Cohérent avec $D = v(t_1-t_0) \approx 2{,}0$ mm et $v_{lim} = K\sqrt{D} = 150\times\sqrt{2\times10^{-3}} \approx 6{,}7\ \mathrm{m\,s^{-1}}$.)

### Q21
#### Solution
Dans le modèle de traitement idéal, l'élimination de $kI_0$ donne $-kI(t)$, puis l'inversion et la racine carrée donnent $s(t)=\sqrt{kI(t)}$. On suppose l'éclairement uniforme sur la section $hl$. Lorsque la goutte est entièrement dans le faisceau ($D<h$), son disque projeté d'aire $\pi D^2/4$ occulte une fraction maximale du flux lumineux. On a donc

$$I_{max} = I_0\,\frac{\pi D^2/4}{h\,l}$$

d'où :

$$s_{max} = \sqrt{k I_{max}} = \sqrt{\frac{\pi k I_0}{4hl}}\,D$$

$$\boxed{\begin{aligned}
s_{max} &= K'D\\
K' &= \sqrt{\frac{\pi k I_0}{4hl}}
\end{aligned}}$$

Le bloc « extraction de la racine carrée » linéarise la réponse en $D$.

### Q22
#### Solution
Pour une goutte isolée, le disdromètre optique mesure **séparément la vitesse et le diamètre**, sans contact. Les durées donnent $v$ (Q20) et l'amplitude donne $D$ (Q21). On peut donc se passer de la loi de vitesse limite utilisée pour interpréter la force d'impact. Deux occultations simultanées peuvent toutefois se superposer.

## Partie VI — Théorie géométrique de l'arc-en-ciel

### Q23
#### Solution
**Lois de Descartes** pour la réfraction : le rayon réfracté appartient au plan d'incidence (plan contenant le rayon incident et la normale au dioptre) ; la relation de Snell-Descartes, avec l'air d'indice 1 et l'eau d'indice $n$, est :

$$\boxed{\sin i = n\sin r}$$

### Q24
#### Solution
Chaque corde intérieure forme avec deux rayons de la sphère un triangle isocèle. Les angles de la corde avec les normales aux deux extrémités sont donc égaux. La réflexion conserve cet angle $r$, et la réfraction de sortie redonne l'angle $i$ dans l'air.

Les trois rotations sont horaires. Avec la convention positive pour $\Delta$ de la figure 7, chaque réfraction contribue pour $i-r$ et la réflexion pour $\pi-2r$.

$$\Delta = 2(i-r) + (\pi - 2r)$$

$$\boxed{\Delta = \pi + 2i - 4r}$$

Avec $x = \sin i$ et $\sin r = x/n$ :

$$\boxed{\Delta(x) = \pi + 2\arcsin x - 4\arcsin\frac{x}{n}}$$

### Q25
#### Solution

Pour $0\leq x<1$, on obtient

$$\frac{d\Delta}{dx} = \frac{2}{\sqrt{1-x^2}} - \frac{4}{\sqrt{n^2-x^2}}.$$

La dérivée s'annule lorsque $\sqrt{n^2-x^2}=2\sqrt{1-x^2}$. Les deux membres étant positifs, on peut les élever au carré.

$$n^2 - x^2 = 4 - 4x^2$$

$$\boxed{x_m = \sin i_m = \sqrt{\frac{4-n^2}{3}}}$$

Le signe de la dérivée est celui de $\sqrt{n^2-x^2}-2\sqrt{1-x^2}$, donc celui de $3x^2+n^2-4$. Pour $1<n<2$, comme pour l'eau, il passe de négatif à positif en $x_m$. Il s'agit d'un **minimum**.

### Q26
#### Solution
La figure 8 montre $\Delta(i)$ passant par un **minimum** vers $i_m\simeq 60^\circ$. Au voisinage de $i_m$, $d\Delta/di \approx 0$ : tout un intervalle d'angles d'incidence autour de $i_m$ donne des rayons émergents dans une direction quasi identique $\Delta_m$.

En optique géométrique, l'énergie lumineuse par unité d'angle solide y diverge (caustique) : il y a **accumulation de lumière dans la direction $\Delta_m = \Delta(x_m)$**, direction de l'arc-en-ciel principal.

### Q27
#### Solution
Pour chaque indice, on utilise $x_m$ de Q25, puis $i_m=\arcsin x_m$ et $r_m=\arcsin(x_m/n)$. On calcule $\Delta_m=180^\circ+2i_m-4r_m$ avant d'arrondir.

- Pour le **violet** ($n=1{,}343$), $x_m\simeq0{,}85564$. Avec $i_m\simeq58{,}830^\circ$ et $r_m\simeq39{,}577^\circ$, on trouve $\boxed{\Delta_m\simeq139{,}4^\circ}$.
- Pour le **rouge** ($n=1{,}330$), $x_m\simeq0{,}86238$. Avec $i_m\simeq59{,}585^\circ$ et $r_m\simeq40{,}422^\circ$, on trouve $\boxed{\Delta_m\simeq137{,}5^\circ}$.

### Q28
#### Solution
Le Soleil est derrière l'observateur, qui regarde vers le rideau de pluie. Dans la coupe verticale passant par le sommet de l'arc, les rayons incidents sont ici horizontaux. Les flèches obliques indiquent les rayons qui reviennent vers l'œil. L'écart entre les couleurs est exagéré.

```text
                                           Rideau de pluie
Soleil ─────────────────────────────────→ ● R (rouge)
                                      ↙   │
                                  ↙       │
       ───────────────────────↙─────────→ ● B (bleu)
                           ↙        ↙     │
                       ↙      ↙           │
                   ↙    ↙                 │
               ↙  ↙                       │
      Œil  ●································→ axe antisolaire
```

Le rayon angulaire de l'arc est $180^\circ-\Delta_m$, soit environ $42{,}5^\circ$ pour le rouge. L'eau réfracte davantage le bleu, dont la déviation minimale est plus grande et le rayon angulaire plus petit. La valeur $139{,}4^\circ$ de Q27 concerne le violet. Le rouge provient donc des gouttes les plus hautes sur ce schéma et se trouve **à l'extérieur de l'arc principal**.

## Partie VII — Théorie ondulatoire de l'arc-en-ciel

### Q29
#### Solution
a) $\omega = 2\pi c/\lambda$ ; pour $\lambda \in [400\,;\,800]$ nm :

$$\omega \in [2{,}4\times10^{15}\ ;\ 4{,}7\times10^{15}]\ \mathrm{rad\,s^{-1}}$$

Les deux pulsations sont donc de l'ordre de **quelques $10^{15}\ \mathrm{rad\,s^{-1}}$**.

b) La valeur moyenne est calculée sur la **durée de réponse de l'œil** (persistance rétinienne) :

$$\tau \approx 0{,}1\ \mathrm{s}$$

très grande devant la période optique $T = 2\pi/\omega \approx 10^{-15}$ s.

c) Avec $s = s_1 + s_2$, on a $s^2 = s_1^2 + s_2^2 + 2s_1s_2$, donc $I(P) = K\langle s^2\rangle$ :

$$I(P) = I_1 + I_2 + I_{12}(P)$$

avec $I_1 = K a_1^2/2$, $I_2 = K a_2^2/2$ et, via $\cos a\cos b = \frac{1}{2}[\cos(a+b)+\cos(a-b)]$ :

$$I_{12}(P) = K a_1 a_2\Big\langle\cos\big((\omega_1-\omega_2)t - k_1x_1 + k_2x_2 + \varphi_1-\varphi_2\big)\Big\rangle$$

Le terme à la pulsation $\omega_1+\omega_2$ a une moyenne négligeable. Pour l'autre terme, posons $\Delta\omega=\omega_1-\omega_2$ et $\Phi=-k_1x_1+k_2x_2+\varphi_1-\varphi_2$. En intégrant le cosinus sur une durée $\tau$ centrée en $t_c$, on trouve

$$I_{12}(P)\simeq Ka_1a_2\cos(\Delta\omega\,t_c+\Phi)\,
\frac{\sin(\Delta\omega\,\tau/2)}{\Delta\omega\,\tau/2}.$$

Le quotient vaut 1 par continuité pour $\Delta\omega=0$. Si $|\Delta\omega|\tau\gg1$, les battements sont moyennés et le terme devient négligeable. Il peut rester appréciable pour des **ondes quasi synchrones** dont le déphasage varie peu pendant la mesure.

À pulsations égales et déphasage constant, les franges sont fixes. Pour deux amplitudes non nulles, $I_{12}$ s'annule encore aux points où $\cos\Phi=0$.

d) Si $\omega_1 = \omega_2 = \omega$ et $\varphi_1 = \varphi_2$, avec $k = n\omega/c = 2\pi n/\lambda$ ($\lambda$ : longueur d'onde dans le vide) :

$$I(P) = I_1 + I_2 + 2\sqrt{I_1 I_2}\cos\big(k(x_2-x_1)\big)$$

$$\boxed{\begin{aligned}
I(P) &= I_1 + I_2 + 2\sqrt{I_1 I_2}\cos\left(\frac{2\pi}{\lambda}\delta(P)\right)\\
\delta(P) &= n(x_2-x_1)
\end{aligned}}$$

$\delta(P)$ est la différence de marche (différence des chemins optiques $nx_1$ et $nx_2$).

### Q30
#### Solution
$I(\delta)$ est une sinusoïde de période $\lambda$ en $\delta$, oscillant entre $I_{min} = (\sqrt{I_1}-\sqrt{I_2})^2$ et $I_{max} = (\sqrt{I_1}+\sqrt{I_2})^2$ :

```text
 I(δ)
Imax ┤─╮           ╭───╮           ╭───╮
     │  ╲         ╱     ╲         ╱     ╲
     │   ╲       ╱       ╲       ╱       ╲
     │    ╲     ╱         ╲     ╱         ╲
Imin ┤     ╰───╯           ╰───╯           ╰─
     └───────┬───────┬───────┬───────┬──────→ δ
     0      λ/2      λ      3λ/2     2λ
```

Les maxima sont en $\delta=m\lambda$ et les minima en $\delta=(m+1/2)\lambda$, avec $m\in\mathbb Z$. Les premières franges de la photo 5 sont bien contrastées. Un minimum faible devant le maximum indique que **$I_1$ et $I_2$ sont voisines**. La photo ne permet pas d'affirmer qu'elles sont égales.

### Q31
#### Solution
Les deux rayons émergents sont **parallèles** : ils ne se coupent pas à distance finie. Ils interfèrent **à l'infini**, c'est-à-dire dans le plan focal de l'œil de l'observateur (sur sa rétine), dans la direction émergente commune.

### Q32
#### Solution
Interférences constructives :

$$\boxed{\delta(P) = m\lambda \quad (m \in \mathbb{Z})}$$

À longueur d'onde fixée, on peut écrire $\delta=D f(\Delta)$ d'après la formule donnée. Les angles $i_1,i_2,r_1,r_2$ dépendent de la direction émergente, indépendamment de $D$. Entre deux franges claires consécutives, la différence de marche varie de $\lambda$. Pour des franges proches, là où $f'(\Delta)\ne 0$, leur écart angulaire $\varepsilon$ vaut donc approximativement

$$\varepsilon\simeq \frac{\lambda}{D\,|f'(\Delta)|}.$$

À direction d'observation comparable, l'écart est **plus grand pour les petites gouttes**.

### Q33
#### Solution
Avec $r_j=\arcsin(\sin i_j/n)$ et $n=1{,}330$, on trouve $r_1\simeq35{,}24461^\circ$ et $r_2\simeq44{,}18939^\circ$.

La formule de Q24 donne alors des déviations de $139{,}282^\circ$ et $139{,}202^\circ$. Les directions diffèrent d'environ $0{,}08^\circ$. On admet le parallélisme indiqué dans le sujet et on conserve les incidences fournies.

En calculant sans arrondi intermédiaire, on obtient

$$\frac{\delta}{D}=\cos i_2-\cos i_1-2n(\cos r_2-\cos r_1)
\simeq -1{,}0321984\times10^{-3}.$$

Pour la frange claire d'ordre $-2$, $\delta=-2\lambda$. On en déduit

$$D\simeq\frac{-2\times700\times10^{-9}}{-1{,}0321984\times10^{-3}}\ \mathrm m$$

$$\boxed{D\simeq 1{,}36\ \mathrm{mm}}$$

## Partie VIII — Effet tunnel optique

### Q34
#### Solution
Sur la figure 10, le maximum principal, de largeur finie, se situe vers $138{,}3^\circ$, près du minimum de déviation de la figure 8 (tracée pour une autre longueur d'onde). L'intensité décroît progressivement du côté des petites déviations, où l'optique géométrique ne prévoit plus de rayon à une réflexion interne.

Du côté des grandes déviations, les maxima suivants, vers $139{,}4^\circ$, $140{,}1^\circ$, puis au-delà, s'affaiblissent et se resserrent comme les arcs surnuméraires de la photo 5. Des **oscillations beaucoup plus fines** se superposent à ces larges lobes.

### Q35
#### Solution
La goutte, considérée comme opaque, de diamètre $D$, diffracte l'onde dans un cône d'angle caractéristique :

$$\theta \approx \frac{\lambda}{D}$$

Application numérique ($D = 0{,}6$ mm, $\lambda = 632$ nm) :

$$\theta \approx \frac{632\times10^{-9}}{0{,}6\times10^{-3}} \approx 1{,}05\times10^{-3}\ \mathrm{rad}$$

$$\boxed{\theta \approx 0{,}060°}$$

La figure 10 montre une dizaine d'oscillations fines par degré, soit un pas de l'ordre de $0{,}1^\circ$. L'angle de diffraction est du même ordre de grandeur. Il faut donc tenir compte de la diffraction à cette échelle.

### Q36
#### Solution
Deux applications de l'effet tunnel : le **microscope à effet tunnel (STM)** et la **diode tunnel (diode Esaki)**. (On peut aussi citer la mémoire flash — effet Fowler-Nordheim —, la désintégration $\alpha$ de Gamow, ou la fusion nucléaire dans les étoiles.)

### Q37
#### Solution
En posant $\psi(x,t)=\phi(x)e^{-iEt/\hbar}$, on obtient $i\hbar\partial_t\psi=E\psi$. On simplifie l'équation de Schrödinger par le facteur temporel commun, ce qui donne

$$\phi''(x) + \frac{2m}{\hbar^2}\big(E - V(x)\big)\phi(x) = 0$$

Dans la région II ($V = V_0 > E$), en posant $\kappa = \sqrt{2m(V_0-E)}/\hbar$ :

$$\boxed{\phi_{II}(x) = A_{II}e^{-\kappa x} + B_{II}e^{\kappa x}}$$

La particule arrive de la droite. À une distance $s=x_3-x$ de l'entrée dans la barrière, le terme en $e^{\kappa x}$ est proportionnel à $e^{-\kappa s}$. Son amplitude est divisée par $e$ pour $s=1/\kappa$. La profondeur de pénétration est donc

$$\boxed{\delta = \frac{1}{\kappa} = \frac{\hbar}{\sqrt{2m(V_0-E)}}}$$

### Q38
#### Solution
$\delta$ se compare à la **largeur de la barrière**, $a = x_3 - x_2$. L'effet tunnel est peu important si :

$$\boxed{\delta \ll x_3 - x_2 \quad\Longleftrightarrow\quad \frac{\hbar}{\sqrt{2m(V_0-E)}} \ll a}$$

### Q39
#### Solution
En distinguant les deux milieux, on obtient

$$V(r)=\begin{cases}
E(1-n^2)+Eb^2/r^2 & \text{pour } 0<r\le a,\\
Eb^2/r^2 & \text{pour } r>a.
\end{cases}$$

Chaque branche est décroissante. Le potentiel tend vers $+\infty$ quand $r\to0^+$ et vers zéro à l'infini. En allant de l'eau vers l'air, il présente un **saut vers le haut** de $V(a^+)-V(a)=E(n^2-1)$. L'hypothèse $b^2/a^2>n^2-1$ assure que le fond du puits $V(a)$ est positif.

Voici le cas où $V(a)<E<V(a^+)$. Le point plein correspond à l'eau et le point ouvert à la limite côté air.

```text
 V(r)
   ↑
   │╲
   │ ╲
   │  ╲           ○
   │   ╲          ┊╲
   │    ╲         ┊ ╲
 E ├·····×········┊···×··················
   │      ╲       ┊    ╲
   │       ╰──────●     ╰──╮
   │                       ╰──────────→ 0
 0 └─────┬────────┬───┬─────────────────→ r
        b/n       a   b
```

La droite d'énergie coupe la branche intérieure en $r=b/n$ et la branche extérieure en $r=b$. Le puits permet la propagation pour $b/n<r\leq a$.

Pour $b>a$, la zone d'air $a<r<b$, où $V>E$, constitue la **barrière**. Si $b\leq a$, il n'y a pas de barrière extérieure.

### Q40
#### Solution
Le potentiel décroît jusqu'à $a$ dans la goutte. Pour qu'il existe un intervalle de propagation à l'intérieur, il faut et il suffit donc que le minimum $V(a)$ soit strictement inférieur à $E$.

$$E\left(1-n^2+\frac{b^2}{a^2}\right) < E \quad\Longleftrightarrow\quad \frac{b^2}{a^2} < n^2$$

$$\boxed{b_0 = n\,a > a}$$

Pour $a<b<b_0$, le rayon peut atteindre cette zone par effet tunnel. À $b=b_0$, l'intervalle intérieur se réduit à un point.

### Q41
#### Solution
La barrière dans l'air s'étend de $a$ à $b$. Sa largeur $b-a$ tend vers sa valeur maximale lorsque $b$ tend vers $b_0=na$ par valeurs inférieures.

$$\boxed{L_{max}=(n-1)a}$$

Pour la particule libre de même énergie, le nombre d'onde vaut $k_0=\sqrt{2mE}/\hbar$. La formule de Q37 se réécrit

$$\delta=\frac{1}{k_0\sqrt{V_0/E-1}}.$$

Par analogie, on prend $k_0=2\pi/\lambda$ dans l'air. La barrière varie avec $r$, donc on évalue la profondeur de pénétration **locale** au bord de la goutte, côté air. On remplace ainsi $V_0$ par $V(a^+)=Eb^2/a^2$. Il vient

$$\boxed{\delta_{opt} = \frac{\lambda}{2\pi\sqrt{b^2/a^2 - 1}}}$$

Pour $b=b_0=na$, on reprend à titre d'exemple la longueur d'onde de la figure 10, $\lambda=632\ \mathrm{nm}$, avec $n\simeq 1{,}33$.

$$\delta_{opt} = \frac{\lambda}{2\pi\sqrt{n^2-1}} \approx \frac{632\times10^{-9}}{2\pi\times 0{,}877} \approx 1{,}1\times10^{-7}\ \mathrm{m}$$

$$\boxed{\delta_{opt} \approx 0{,}11\ \mu\mathrm{m}}$$

Pour la goutte de diamètre $0{,}6\ \mathrm{mm}$ de la figure 10, la largeur limite vaut $(n-1)a\simeq 99\ \mu\mathrm m$. Elle est très supérieure à $\delta_{opt}$. D'après le critère de Q38, l'effet tunnel est donc **très faible** à cette limite.

### Q42
#### Solution
Après avoir pénétré par effet tunnel, le rayon se propage entre les sphères de rayons $b/n$ et $a$. À chaque rencontre avec la surface, une partie de l'onde ressort par effet tunnel et l'autre poursuit son trajet par réflexion.

Les ondes cohérentes qui émergent dans une même direction après des trajets différents se superposent. Leur déphasage varie avec l'angle d'observation, ce qui peut renforcer ou atténuer l'intensité. Ces interférences peuvent expliquer les **oscillations fines** de la figure 10, superposées aux larges franges surnuméraires étudiées en partie VII.

## Bilan

- **Chute d'une goutte** : PFD avec traînée quadratique $\vec{F} = -C\pi\rho_a D^2 v^2\vec{e_z}$ → $v_{lim} = K\sqrt{D}$ avec $K = \sqrt{\rho g/(6C\rho_a)} \approx 145\ \mathrm{m^{1/2}\,s^{-1}}$ ; validité limitée (écarts aux mesures pour les petites et les grosses gouttes, saturation vers 9 m/s).
- **Disdromètre à impact** : oscillateur forcé $\ddot{Z}+\gamma\dot{Z}+\beta Z = F(t)/M$ ($\gamma = \lambda/M$, $\beta = k/M$) ; réponse sans dépassement la plus rapide à $\beta$ fixé en régime critique $\beta = \gamma^2/4$.

  Si $\gamma\tau \gg 1$, $Z(\tau) \approx F_0/k \propto D^3$ ($\alpha = 3$) ; capteur piézoélectrique : $u = Ee = Qe/(\varepsilon S) \propto F_0 \propto D^3$.
- **Dimensionnement et étalonnage** : $G = \xi N S D$, $S_{max} = 1/(\xi N D)$ ; Marshall-Palmer : $\langle D\rangle = D_0$, $S_{max} = 1/(\xi n_0 D_0^2) \approx 85\ \mathrm{cm^2}$ pour $D_0 = 1{,}5$ mm.

  Intensité $R = \frac{\pi}{6}\int n v_{lim} D^3 dD \approx 5{,}1\times10^3\ \mathrm{mm\,h^{-1}}$ ; depuis un histogramme : $\overline R \approx \frac{\pi}{6ST}\sum N_{classe}D^3$.
- **Disdromètre optique** : passe-haut + inverseur + racine carrée ; $v = h/(t_3-t_1) \approx 6{,}7\ \mathrm{m\,s^{-1}}$ ; $s_{max} = K'D$ avec $K' = \sqrt{\pi k I_0/(4hl)}$.
- **Arc-en-ciel géométrique** : $\Delta = \pi + 2i - 4r$, extremum en $\sin i_m = \sqrt{(4-n^2)/3}$, caustique en $\Delta_m$ (rouge ≈ 137,5°, violet ≈ 139,4° ; le rouge est à l'extérieur de l'arc).
- **Interférences** : $I = I_1+I_2+2\sqrt{I_1I_2}\cos(2\pi\delta/\lambda)$ avec $\delta = n(x_2-x_1)$ ; franges surnuméraires : $\delta = m\lambda$, écart angulaire local à direction fixée $\propto 1/D$.
- **Effet tunnel** : $\delta = \hbar/\sqrt{2m(V_0-E)}$, effet faible si $\delta \ll$ largeur de la barrière.

  Analogie optique $V(r) = E(1-n^2)+Eb^2/r^2$, $b_0 = na$, $\delta_{opt} = \frac{\lambda}{2\pi\sqrt{b^2/a^2-1}} \approx 0{,}11\ \mu\mathrm{m}$ pour $b = b_0$ → effet tunnel optique très faible à la limite $b_0$.
