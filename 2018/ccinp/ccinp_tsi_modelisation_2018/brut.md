# CCINP TSI — Modélisation 2018 · Corrigé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | mistral-large-4 | high · vitesse non renseignée | non renseignée | — |
| Révision | Claude Fable 5.2 | max · standard | 12/12/2026 | [voir le diff](https://github.com/knoel99/corriges-concours/commit/6d98450c44602a9305a299f1e4da80914be23731#diff-4f51d0efc45d8c82365fa2bef6566231e68db956d42846ae6a7f159ad7e91bdd) |

## Présentation du sujet

Épreuve spécifique de modélisation de la filière TSI, durée 3 heures, calculatrice interdite. Le sujet porte sur le **compresseur à spirales** (scroll) et comporte **trois parties indépendantes**, pour **42 questions** au total.

- **Partie I (Q1 à Q9)** — analyse du fonctionnement : torseurs cinématiques des liaisons, fermeture cinématique au point A, degré de mobilité, mouvement de la spirale mobile, durée de la compression.
- **Partie II (Q10 à Q28)** — géométrie de la spirale fixe (courbe paramétrée, tangentes, points de paramètres décalés de 2π), étanchéité entre chambres (points communs et tangence des deux spirales), calcul de l'aire de la chambre de compression par la formule de Green-Riemann, rapport volumétrique théorique et comparaison à la performance attendue de 1,5.
- **Partie III (Q29 à Q42)** — méthode d'équilibrage : longueur et masse de la spirale, accélérations des centres d'inertie, résultante et moments dynamiques de l'ensemble S = {1 ∪ 2}, actions mécaniques de la liaison pivot, position des masselottes, critique du modèle.

Notions mobilisées : torseurs cinématiques et fermeture de chaîne cinématique, degré de mobilité cinématique, courbe paramétrée et tangente, périodicité, formule de Green-Riemann, intégration par parties, matrice d'inertie et torseurs cinétique/dynamique, théorèmes de la résultante et du moment dynamiques, conditions d'équilibrage d'un solide en rotation autour d'un axe fixe.

## Partie I — Analyse du fonctionnement du compresseur à spirales

### Q1

#### Solution

Liaison pivot (1)/(0) d'axe $(O,\vec z_0)$ : le point $O$ est fixe dans (0) et dans (1), donc $\vec V(O,1/0)=\vec 0$ et $\vec\Omega(1/0)=\omega_{10}^{z}\vec z_0$ :

$$\{\mathcal V_{1/0}\}_O=\{\omega_{10}^{z}\vec z_0\ ;\ \vec 0\}.$$

Liaison pivot (2)/(1) d'axe $(A,\vec z_0)$ : le point $A$ appartient aux deux solides :

$$\{\mathcal V_{2/1}\}_A=\{\omega_{21}^{z}\vec z_0\ ;\ \vec 0\}.$$

Liaison glissière (3)/(2) de direction $\vec x_0$ : aucune rotation, une seule translation selon $\vec x_0$ :

$$\{\mathcal V_{3/2}\}_A=\{\vec 0\ ;\ V_{32}^{x}(A)\,\vec x_0\}.$$

Liaison glissière (3)/(0) de direction $\vec y_0$ : comme $\vec x_3=\vec x_0$, $\vec y_3=\vec y_0$ et $\vec z_3=\vec z_0$, le repère $R_3$ est en translation par rapport à $R_0$, donc $\vec\Omega(3/0)=\vec 0$ ; de plus $\vec V(B,3/0)=V_{30}^{y}(B)\vec y_0$ et $\vec V(A,3/0)=\vec V(B,3/0)$ puisque $\vec\Omega(3/0)=\vec 0$ :

$$\{\mathcal V_{3/0}\}_A=\{\vec 0\ ;\ V_{30}^{y}(A)\,\vec y_0\}.$$

Dans la base $(\vec x_0,\vec y_0,\vec z_0)$, les seules composantes non nulles sont donc $\omega_{10}^{z}$, $\omega_{21}^{z}$, $V_{32}^{x}(A)$ et $V_{30}^{y}(A)$.

### Q2

#### Solution

Fermeture cinématique au point $A$ :

$$\{\mathcal V_{3/0}\}_A=\{\mathcal V_{3/2}\}_A+\{\mathcal V_{2/1}\}_A+\{\mathcal V_{1/0}\}_A.$$

Calcul de $\vec V(A,1/0)$ par changement de point, sachant que $\vec V(O,1/0)=\vec 0$ et $\overrightarrow{OA}=e\vec x_1$ :

$$\vec V(A,1/0)=\vec\Omega(1/0)\wedge\overrightarrow{OA}=\omega_{10}^{z}\vec z_0\wedge e\vec x_1.$$

Avec $\vec x_1=\cos\theta_{10}\vec x_0+\sin\theta_{10}\vec y_0$, $\vec z_0\wedge\vec x_0=\vec y_0$ et $\vec z_0\wedge\vec y_0=-\vec x_0$ :

$$\vec V(A,1/0)=e\omega_{10}^{z}\bigl(-\sin\theta_{10}\,\vec x_0+\cos\theta_{10}\,\vec y_0\bigr).$$

La projection de la fermeture sur $(\vec x_0,\vec y_0,\vec z_0)$ donne les 6 équations scalaires :

$$\begin{cases}
0=0\\
0=0\\
\omega_{10}^{z}+\omega_{21}^{z}=0\\
V_{32}^{x}(A)-e\sin\theta_{10}\,\omega_{10}^{z}=0\\
e\cos\theta_{10}\,\omega_{10}^{z}-V_{30}^{y}(A)=0\\
0=0
\end{cases}$$

On retrouve le système annoncé avec $K_1=-e\sin\theta_{10}$ et $K_2=e\cos\theta_{10}$, fonctions de $e$ et $\theta_{10}$.

### Q3

#### Solution

Les inconnues cinématiques sont $\omega_{10}^{z}$, $\omega_{21}^{z}$, $V_{32}^{x}(A)$ et $V_{30}^{y}(A)$ :

$$N_c=4.$$

Parmi les 6 équations, 3 sont triviales ($0=0$) et les 3 autres sont indépendantes (chacune fait intervenir une inconnue distincte) :

$$r_c=3.$$

Le degré de mobilité cinématique est :

$$\boxed{m_c=N_c-r_c=4-3=1.}$$

Le mécanisme a un seul degré de liberté : la rotation de l'arbre moteur (1) impose tous les autres paramètres.

### Q4

#### Solution

$$\boxed{\vec\Omega(1/0)=\dot\theta_{10}\,\vec z_0.}$$

La première composante est connue, c'est $\dot\theta_{10}$ ; la résolution du système de Q2 donne $\omega_{21}^{z}=-\omega_{10}^{z}=-\dot\theta_{10}$, $V_{32}^{x}(A)=e\sin\theta_{10}\,\dot\theta_{10}$ et $V_{30}^{y}(A)=e\cos\theta_{10}\,\dot\theta_{10}$. D'où les torseurs :

$$\{\mathcal V_{1/0}\}_O=\{\dot\theta_{10}\vec z_0\ ;\ \vec 0\},$$

$$\{\mathcal V_{2/1}\}_A=\{-\dot\theta_{10}\vec z_0\ ;\ \vec 0\},$$

$$\{\mathcal V_{3/2}\}_A=\{\vec 0\ ;\ e\dot\theta_{10}\sin\theta_{10}\,\vec x_0\},$$

$$\{\mathcal V_{3/0}\}_A=\{\vec 0\ ;\ e\dot\theta_{10}\cos\theta_{10}\,\vec y_0\}.$$

### Q5

#### Solution

$$\{\mathcal V_{2/0}\}_A=\{\mathcal V_{2/1}\}_A+\{\mathcal V_{1/0}\}_A.$$

En résultante : $\vec\Omega(2/0)=\vec\Omega(2/1)+\vec\Omega(1/0)=(-\dot\theta_{10}+\dot\theta_{10})\vec z_0=\vec 0$.

En moment au point $A$ (c'est $e\dot\theta_{10}\,\vec y_1$) : $\vec V(A,2/0)=\vec V(A,2/1)+\vec V(A,1/0)=e\dot\theta_{10}(-\sin\theta_{10}\vec x_0+\cos\theta_{10}\vec y_0)$.

$$\boxed{\ \{\mathcal V_{2/0}\}_A=\{\vec 0\ ;\ e\dot\theta_{10}(-\sin\theta_{10}\,\vec x_0+\cos\theta_{10}\,\vec y_0)\}\ }$$

Le vecteur rotation $\vec\Omega(2/0)$ est nul : le mouvement de (2) par rapport à (0) est une **translation**. De plus $\overrightarrow{OA}=e\vec x_1$ avec $e$ constante, donc $A$ décrit le cercle de centre $O$ et de rayon $e$, et $\vec V(A,2/0)=\dfrac{d\overrightarrow{OA}}{dt}$. Ainsi tout point de la spirale mobile décrit un cercle de rayon $e$ : la spirale mobile (2) est en **translation circulaire de rayon $e$** par rapport à la spirale fixe liée au bâti (0).

### Q6

#### Solution

Non, ce n'est pas utile. L'établissement du mouvement de (2) par rapport à (0) ne relève que de la **cinématique** : la fermeture de la chaîne cinématique (composition des torseurs) n'utilise que la géométrie des liaisons, et elle est valable dans tout repère, galiléen ou non. Le caractère galiléen de $R_0$ et les actions mécaniques transmises (frottements, liaisons parfaites ou non) n'interviennent que pour la dynamique (principe fondamental appliqué à un solide), pas pour la détermination du mouvement. Seul compte, pour la validité du modèle cinématique, l'absence de jeu dans les liaisons, qui définit les torseurs utilisés.

### Q7

#### Solution

Sur la figure 2, le joint d'oldham (3) porte un **pion** qui coulisse dans une **rainure** solidaire de la spirale mobile (2). Un tel assemblage pion-rainure bloque les deux translations perpendiculaires à la rainure ainsi que toute rotation relative, et n'autorise que la translation selon la direction de la rainure, ici $\vec x_0$ : c'est exactement une **glissière de direction $\vec x_0$** entre (3) et (2).

### Q8

#### Solution

On a $s_k(t)=\dfrac{\pi}{2}-\omega t+k\pi$, donc

$$s_{k+1}(t)-s_k(t)=\pi>0,$$

ce qui entraîne, pour tout $t$, $s_3(t)<s_4(t)<s_5(t)<s_6(t)$, a fortiori $s_3(t)\leqslant s_4(t)\leqslant s_5(t)\leqslant s_6(t)$.

Condition d'appartenance à $[\pi,\,5\pi+\pi/2]=[\pi,\,11\pi/2]$ :

$$\pi\leqslant \frac{\pi}{2}-\omega t+k\pi\leqslant \frac{11\pi}{2}\iff \frac{(k-5)\pi}{\omega}\leqslant t\leqslant \frac{(k-\tfrac12)\pi}{\omega}.$$

Pour $k=3$ : $t\leqslant \dfrac{5\pi}{2\omega}$ ; pour $k=4$ : $t\leqslant \dfrac{7\pi}{2\omega}$ ; pour $k=5$ : $0\leqslant t\leqslant \dfrac{9\pi}{2\omega}$ ; pour $k=6$ : $\dfrac{\pi}{\omega}\leqslant t\leqslant \dfrac{11\pi}{2\omega}$.

Les quatre paramètres appartiennent tous à l'intervalle si et seulement si

$$\boxed{\ t\in\left[\frac{\pi}{\omega}\ ;\ \frac{5\pi}{2\omega}\right]\ }$$

La compression se fait pendant cet intervalle de temps.

### Q9

#### Solution

La durée de la compression est

$$\Delta t=\frac{5\pi}{2\omega}-\frac{\pi}{\omega}=\frac{3\pi}{2\omega}.$$

Avec $T=\dfrac{2\pi}{\omega}$ :

$$\boxed{\ \Delta t=\frac{3}{4}\,T\ }$$

**Commentaire** : la compression dure les trois quarts de la période du mouvement de la spirale mobile. En valeur relative, cette durée est indépendante de la vitesse de rotation $\omega$ : à $\omega$ plus grande, la compression est plus courte en secondes, mais elle occupe toujours 75 % de la période. L'air suivi est aspiré pendant $T/2$ (de $t=0$ à $t=\pi/\omega$), puis comprimé pendant $3T/4$ : l'ensemble dure $5T/4>T$. Le mouvement étant $T$-périodique, une nouvelle quantité d'air est admise à chaque tour alors que la précédente est encore en cours de compression : plusieurs chambres travaillent en même temps, ce qui régularise le débit.

## Partie II — Rapport volumétrique du compresseur

### Q10

#### Solution

$\vec u(s)=\begin{pmatrix}\cos s\\ \sin s\end{pmatrix}$ est $2\pi$-périodique car $\cos$ et $\sin$ le sont :

$$\vec u(s+2\pi)=\vec u(s).$$

Ses dérivées :

$$\vec u\,'(s)=\begin{pmatrix}-\sin s\\ \cos s\end{pmatrix},\qquad \vec u\,''(s)=\begin{pmatrix}-\cos s\\ -\sin s\end{pmatrix}=-\vec u(s).$$

Enfin :

$$\overrightarrow{OM}(s)=\begin{pmatrix}x(s)\\ y(s)\end{pmatrix}=e\begin{pmatrix}-\cos s-s\sin s\\ -\sin s+s\cos s\end{pmatrix}=e\bigl(-\vec u(s)+s\,\vec u\,'(s)\bigr).$$

$$\boxed{\ \overrightarrow{OM}(s)=e\bigl(-\vec u(s)+s\,\vec u\,'(s)\bigr)\ }$$

### Q11

#### Solution

Comme $\vec u$ et $\vec u\,'$ sont $2\pi$-périodiques, Q10 donne :

$$\overrightarrow{OM}(s+2p\pi)=e\bigl(-\vec u(s)+(s+2p\pi)\vec u\,'(s)\bigr),$$

d'où

$$\overrightarrow{M(s)M(s+2p\pi)}=\overrightarrow{OM}(s+2p\pi)-\overrightarrow{OM}(s)=2\pi p e\,\vec u\,'(s).$$

$$\boxed{\ \overrightarrow{M(s)M(s+2p\pi)}=2\pi p e\,\vec u\,'(s)\ }$$

Comme $\|\vec u\,'(s)\|=1$, la distance entre $M(s)$ et $M(s+2p\pi)$ vaut :

$$\boxed{\ d\bigl(M(s),M(s+2p\pi)\bigr)=2\pi e\,|p|\ }$$

### Q12

#### Solution

En dérivant la relation de Q10 :

$$\frac{d\overrightarrow{OM}}{ds}(s)=e\bigl(-\vec u\,'(s)+\vec u\,'(s)+s\vec u\,''(s)\bigr)=e\,s\,\vec u\,''(s)=-e\,s\,\vec u(s).$$

$$\boxed{\ \frac{d\overrightarrow{OM}}{ds}(s)=-e\,s\,\vec u(s)\ }$$

Donc $x'(s)=-e\,s\cos s$ et $y'(s)=-e\,s\sin s$. Sur $[\pi,3\pi]$, $s>0$, donc $\operatorname{sgn}(x')=-\operatorname{sgn}(\cos s)$ et $\operatorname{sgn}(y')=-\operatorname{sgn}(\sin s)$ :

```text
s        π           3π/2         2π           5π/2          3π
x'(s)    eπ     +    0       −    −2eπ    −    0        +    3eπ
y'(s)    0      +    3eπ/2   +    0       −    −5eπ/2   −    0
x(s)     e      ↗    3eπ/2   ↘    −e      ↘    −5eπ/2   ↗    e
y(s)     −eπ    ↗    e       ↗    2eπ     ↘    −e       ↘    −3eπ
```

Valeurs remarquables : $x(\pi)=e$, $x(3\pi/2)=3e\pi/2$ (maximum), $x(2\pi)=-e$, $x(5\pi/2)=-5e\pi/2$ (minimum), $x(3\pi)=e$ ; $y(\pi)=-e\pi$, $y(3\pi/2)=e$, $y(2\pi)=2e\pi$ (maximum), $y(5\pi/2)=-e$, $y(3\pi)=-3e\pi$.

### Q13

#### Solution

D'après Q12, $\dfrac{d\overrightarrow{OM}}{ds}(s)=-e\,s\,\vec u(s)$ : ce vecteur directeur de la tangente est colinéaire à $\vec u(s)$ puisque $e\,s>0$ sur $[\pi,5\pi+\pi/2]$. La tangente à $F$ au point $M(s)$ est donc dirigée par $\vec u(s)$.

Comme $\vec u$ est $2\pi$-périodique, $\vec u(s+2p\pi)=\vec u(s)$ : les tangentes à $F$ en $M(s)$ et $M(s+2p\pi)$ sont parallèles.

### Q14

#### Solution

$M_k=M\left(\pi+k\dfrac{\pi}{2}\right)$, soit $M_0=M(\pi)$, $M_1=M(3\pi/2)$, $M_2=M(2\pi)$ et $M_3=M(5\pi/2)$. D'après Q13, la tangente en $M_k$ est dirigée par $\vec u\left(\pi+k\dfrac{\pi}{2}\right)$ : $\vec u(\pi)=-\vec\imath$, $\vec u(3\pi/2)=-\vec\jmath$, $\vec u(2\pi)=\vec\imath$, $\vec u(5\pi/2)=\vec\jmath$.

La tangente est donc **horizontale** (dirigée par $\vec\imath$) en $M_0$ et $M_2$, et **verticale** (dirigée par $\vec\jmath$) en $M_1$ et $M_3$.

### Q15

#### Solution

D'après Q11, avec $s=\pi+k\dfrac{\pi}{2}$ :

$$\overrightarrow{M_kM\left(\pi+k\frac{\pi}{2}+2p\pi\right)}=2\pi p e\,\vec u\,'\left(\pi+k\frac{\pi}{2}\right),$$

et $\vec u\,'(s)=\begin{pmatrix}-\sin s\\ \cos s\end{pmatrix}$, donc $\vec u\,'(\pi)=-\vec\jmath$, $\vec u\,'(3\pi/2)=\vec\imath$, $\vec u\,'(2\pi)=\vec\jmath$ et $\vec u\,'(5\pi/2)=-\vec\imath$. Ainsi, pour $k=0,1,2,3$ :

$$\overrightarrow{M_0M(\pi+2p\pi)}=-2\pi p e\,\vec\jmath,\qquad \overrightarrow{M_1M\left(\tfrac{3\pi}{2}+2p\pi\right)}=2\pi p e\,\vec\imath,$$

$$\overrightarrow{M_2M(2\pi+2p\pi)}=2\pi p e\,\vec\jmath,\qquad \overrightarrow{M_3M\left(\tfrac{5\pi}{2}+2p\pi\right)}=-2\pi p e\,\vec\imath.$$

### Q16

#### Solution

Méthode de tracé (à faire sur la copie, dans un repère orthonormé $(O,\vec\imath,\vec\jmath)$ où $e\pi$ vaut 1,5 cm, donc $2\pi e=3$ cm) :

- Placer les points de paramètres $s\in[\pi,11\pi/2]$, en commençant par les $M_k$ et les points de paramètres $\pi+k\pi/2+2p\pi$ ($k\in\{0,1,2,3\}$, $p\in\{0,1,2\}$) qui appartiennent à l'intervalle : ce sont les dix points de paramètres $\pi$, $3\pi/2$, $2\pi$, …, $11\pi/2$ (pour $p=2$, seuls $k=0$ et $k=1$ conviennent). Avec $e=1{,}5/\pi\approx 0{,}48$ cm, leurs coordonnées (en unités de $e$) sont :

```text
s          π        3π/2     2π       5π/2      3π       7π/2      4π       9π/2      5π       11π/2
(x,y)/e   (1,−π)  (3π/2,1) (−1,2π) (−5π/2,−1) (1,−3π) (7π/2,1) (−1,4π) (−9π/2,−1) (1,−5π) (11π/2,1)
```

- Tracer les tangentes en ces points : horizontales (direction $\vec\imath$) aux points de paramètre multiple de $\pi$ ($\pi$, $2\pi$, $3\pi$, $4\pi$, $5\pi$), verticales (direction $\vec\jmath$) aux points de paramètre $3\pi/2$, $5\pi/2$, $7\pi/2$, $9\pi/2$, $11\pi/2$ (Q13, Q14).
- Relier en une courbe lisse : on obtient la **spirale** $F$ (une développante du cercle de centre $O$ et de rayon $e$), qui s'enroule dans le sens trigonométrique en s'éloignant de $O$, avec un écart de $2\pi e=3$ cm entre deux spires consécutives (Q11, Q15).

### Q17

#### Solution

La translation de vecteur $\vec v(t)=e\pi\cos(\omega t)\,\vec\imath-e\pi\sin(\omega t)\,\vec\jmath$ envoie $M(s)=(x(s),y(s))$ sur $M(s)+\vec v(t)$, puis la symétrie par rapport à $O$ change $(X,Y)$ en $(-X,-Y)$. L'image de $M(s)$ est donc $N(t,s)$ tel que

$$\overrightarrow{ON}(t,s)=-\overrightarrow{OM}(s)-\vec v(t),$$

c'est-à-dire $\overrightarrow{ON}(t,s)=-\bigl(\overrightarrow{OM}(s)+\vec v(t)\bigr)$, ce qu'il fallait montrer. En coordonnées :

$$\boxed{\ X(t,s)=-e\pi\cos(\omega t)-x(s),\qquad Y(t,s)=e\pi\sin(\omega t)-y(s)\ }$$

qui sont bien les équations annoncées pour $\Gamma_t$.

### Q18

#### Solution

On a $s_{2k-1}(t)=s_{2k}(t)-\pi$. Calculons $x(s-\pi)$ pour tout $s$ :

$$x(s-\pi)=e\bigl(-\cos(s-\pi)-(s-\pi)\sin(s-\pi)\bigr)=e\bigl(\cos s+(s-\pi)\sin s\bigr)=-x(s)-e\pi\sin s,$$

car $-x(s)=e(\cos s+s\sin s)$. En prenant $s=s_{2k}(t)=\dfrac{\pi}{2}-\omega t+2k\pi$, on a $\sin s_{2k}(t)=\sin\left(\dfrac{\pi}{2}-\omega t\right)=\cos(\omega t)$, donc

$$x\bigl(s_{2k-1}(t)\bigr)=-x\bigl(s_{2k}(t)\bigr)-e\pi\cos(\omega t)=X\bigl(t,s_{2k}(t)\bigr).$$

$$\boxed{\ x\bigl(s_{2k-1}(t)\bigr)=X\bigl(t,s_{2k}(t)\bigr)\ }$$

### Q19

#### Solution

Comme $\overrightarrow{ON}(t,s)=-\overrightarrow{OM}(s)-\vec v(t)$ et que $\vec v(t)$ ne dépend pas de $s$ :

$$\frac{\partial\overrightarrow{ON}}{\partial s}(t,s)=-\frac{d\overrightarrow{OM}}{ds}(s).$$

### Q20

#### Solution

La tangente à $F$ en $M(s)$ est dirigée par $\dfrac{d\overrightarrow{OM}}{ds}(s)=-e\,s\,\vec u(s)$ (Q12). La tangente à $\Gamma_t$ en $N(t,s)$ est dirigée par $\dfrac{\partial\overrightarrow{ON}}{\partial s}(t,s)=-\dfrac{d\overrightarrow{OM}}{ds}(s)=+e\,s\,\vec u(s)$ (Q19).

Au point commun $M(s_{2k-1}(t))=N(t,s_{2k}(t))$ : la tangente à $F$ est dirigée par $-\vec u(s_{2k-1})$ et celle de $\Gamma_t$ par $+\vec u(s_{2k})$. Or $s_{2k-1}=s_{2k}-\pi$, donc $\vec u(s_{2k-1})=-\vec u(s_{2k})$ : les deux tangentes ont la même direction. Les spirales $F$ et $\Gamma_t$ sont donc **tangentes en leurs points communs**.

On en déduit que, au cours du mouvement (translation de la spirale mobile, Q5), les deux spirales glissent l'une sur l'autre **le long de leur tangente commune**, sans s'interpénétrer : les points de contact délimitent des chambres étanches.

### Q21

#### Solution

$$\det\bigl(\vec u(s),\vec u\,'(s)\bigr)=\cos s\times\cos s-\sin s\times(-\sin s)=\cos^2 s+\sin^2 s.$$

$$\boxed{\ \det\bigl(\vec u(s),\vec u\,'(s)\bigr)=1\ }$$

### Q22

#### Solution

D'après Q10, $\overrightarrow{OM}(s)=e(-\vec u(s)+s\vec u\,'(s))$, et d'après Q12, $\dfrac{d\overrightarrow{OM}}{ds}(s)=-e\,s\,\vec u(s)$. Alors :

$$\det\left(\overrightarrow{OM}(s),\frac{d\overrightarrow{OM}}{ds}(s)\right)=\det\Bigl(e(-\vec u+s\vec u\,'),\,-e\,s\,\vec u\Bigr)=-e^2s\Bigl(-\underbrace{\det(\vec u,\vec u)}_{0}+s\det(\vec u\,',\vec u)\Bigr).$$

Or $\det(\vec u\,',\vec u)=-\det(\vec u,\vec u\,')=-1$ (Q21), donc :

$$\boxed{\ \det\left(\overrightarrow{OM}(s),\frac{d\overrightarrow{OM}}{ds}(s)\right)=e^2s^2\ }$$

### Q23

#### Solution

Avec $\overrightarrow{ON}(t,s)=-\overrightarrow{OM}(s)-\vec v(t)$ (Q17) et $\dfrac{\partial\overrightarrow{ON}}{\partial s}=-\dfrac{d\overrightarrow{OM}}{ds}$ (Q19) :

$$\det\left(\overrightarrow{ON}(t,s),\frac{\partial\overrightarrow{ON}}{\partial s}(t,s)\right)=\det\left(-\overrightarrow{OM}(s)-\vec v(t),-\frac{d\overrightarrow{OM}}{ds}(s)\right)=\det\left(\overrightarrow{OM}(s)+\vec v(t),\frac{d\overrightarrow{OM}}{ds}(s)\right).$$

En développant et avec Q22 :

$$\det\left(\overrightarrow{OM}(s),\frac{d\overrightarrow{OM}}{ds}(s)\right)+\det\left(\vec v(t),\frac{d\overrightarrow{OM}}{ds}(s)\right)=e^2s^2+\det\bigl(\vec v(t),-e\,s\,\vec u(s)\bigr)=e^2s^2-e\,s\det\bigl(\vec v(t),\vec u(s)\bigr).$$

Or $\vec v(t)=\begin{pmatrix}e\pi\cos\omega t\\ -e\pi\sin\omega t\end{pmatrix}$, donc

$$\det\bigl(\vec v(t),\vec u(s)\bigr)=e\pi\cos(\omega t)\sin s+e\pi\sin(\omega t)\cos s=e\pi\sin(s+\omega t).$$

Finalement :

$$\boxed{\ \det\left(\overrightarrow{ON}(t,s),\frac{\partial\overrightarrow{ON}}{\partial s}(t,s)\right)=e^2\bigl(s^2-\pi s\sin(s+\omega t)\bigr)\ }$$

### Q24

#### Solution

Intégration par parties, avec $u(s)=s$ et $\mathrm{d}v=\sin(s+\omega t)\,\mathrm{d}s$, donc $\mathrm{d}u=\mathrm{d}s$ et $v(s)=-\cos(s+\omega t)$. **Hypothèses** : $u$ et $v$ sont de classe $C^1$ sur $\mathbb{R}$ (elles sont même $C^\infty$), ce qui légitime l'intégration par parties sur tout intervalle de $\mathbb{R}$. Alors :

$$\int s\sin(s+\omega t)\,\mathrm{d}s=-s\cos(s+\omega t)+\int\cos(s+\omega t)\,\mathrm{d}s,$$

$$\boxed{\ \int s\sin(s+\omega t)\,\mathrm{d}s=-s\cos(s+\omega t)+\sin(s+\omega t)+\text{cste}\ }$$

### Q25

#### Solution

La formule de Green-Riemann donne, pour $t\in\left[\pi/\omega,5\pi/(2\omega)\right]$ :

$$A(t)=\frac12\left[\int_{s_4(t)}^{s_6(t)}\det\left(\overrightarrow{ON},\frac{\partial\overrightarrow{ON}}{\partial s}\right)\mathrm{d}s-\int_{s_3(t)}^{s_5(t)}\det\left(\overrightarrow{OM},\frac{d\overrightarrow{OM}}{ds}\right)\mathrm{d}s\right].$$

Avec Q22 et Q23 :

$$A(t)=\frac{e^2}{2}\left[\int_{s_4}^{s_6}\bigl(s^2-\pi s\sin(s+\omega t)\bigr)\mathrm{d}s-\int_{s_3}^{s_5}s^2\,\mathrm{d}s\right].$$

Les primitives de $s^2$ donnent $\dfrac{s_6^3-s_4^3}{3}-\dfrac{s_5^3-s_3^3}{3}$. Pour l'autre intégrale, la primitive de Q24 évaluée entre $s_4$ et $s_6$ vaut

$$\Bigl[-s\cos(s+\omega t)+\sin(s+\omega t)\Bigr]_{s_4}^{s_6}.$$

Or $s_k(t)+\omega t=\dfrac{\pi}{2}+k\pi$, donc $\cos(s_k+\omega t)=0$ et $\sin(s_6+\omega t)=\sin(s_4+\omega t)=1$ : cette intégrale est nulle. Il reste

$$A(t)=\frac{e^2}{6}\Bigl[s_6^3-s_4^3-s_5^3+s_3^3\Bigr],$$

avec $s_k=\dfrac{\pi}{2}-\omega t+k\pi$, soit $s_6=\dfrac{13\pi}{2}-\omega t$, $s_3=\dfrac{7\pi}{2}-\omega t$, $s_5=\dfrac{11\pi}{2}-\omega t$, $s_4=\dfrac{9\pi}{2}-\omega t$ :

$$\boxed{\ A(t)=\frac{e^2}{6}\left[\left(\frac{13\pi}{2}-\omega t\right)^{3}+\left(\frac{7\pi}{2}-\omega t\right)^{3}-\left(\frac{11\pi}{2}-\omega t\right)^{3}-\left(\frac{9\pi}{2}-\omega t\right)^{3}\right]\ }$$

### Q26

#### Solution

Le rapport volumétrique théorique est le rapport de l'aire maximale (début de la compression, $t=\pi/\omega$) à l'aire minimale (fin de la compression, $t=5\pi/(2\omega)$) :

$$r=\frac{A(\pi/\omega)}{A(5\pi/(2\omega))}.$$

En $t=\pi/\omega$, les quatre paramètres $s_6,s_3,s_5,s_4$ valent $11\pi/2$, $5\pi/2$, $9\pi/2$, $7\pi/2$, d'où, avec $11^3+5^3-9^3-7^3=384$ :

$$A(\pi/\omega)=\frac{e^2}{6}\times\frac{\pi^3}{8}\times 384=8\,e^2\pi^3.$$

En $t=5\pi/(2\omega)$, ils valent $4\pi$, $\pi$, $3\pi$, $2\pi$, d'où, avec $64+1-27-8=30$ :

$$A\left(\frac{5\pi}{2\omega}\right)=\frac{e^2}{6}\times\pi^3\times 30=5\,e^2\pi^3.$$

$$\boxed{\ r=\frac{8\,e^2\pi^3}{5\,e^2\pi^3}=\frac{8}{5}\ }$$

(fraction irréductible).

### Q27

#### Solution

Le modèle donne $r=\dfrac85=1{,}6$, alors que la performance attendue est $1{,}5=\dfrac32$. Comme $\dfrac85\neq\dfrac32$, la modélisation ne permet pas d'obtenir **exactement** le rapport volumétrique 1,5. L'écart relatif vaut

$$\frac{\frac85-\frac32}{\frac32}=\frac{1/10}{3/2}=\frac{1}{15}\approx 6{,}7\,\%.$$

La modélisation valide donc la performance attendue **à 6,7 % près** : la valeur obtenue (1,6) est proche de 1,5, sans toutefois l'égaler.

### Q28

#### Solution

Si l'étanchéité entre les spirales fixe et mobile n'est pas totale, une partie de l'air comprimé des chambres haute pression fuit vers les chambres basse pression (côté admission). Le volume réellement aspiré puis refoulé diminue, donc le **rapport volumétrique réel est inférieur** au rapport théorique $\dfrac85$ calculé sur le modèle étanche.

## Partie III — Méthode de détermination des masselottes additionnelles

### Q29

#### Solution

D'après Q12, $\dfrac{d\overrightarrow{OM}}{ds}(s)=-e\,s\,\vec u(s)$, et $\|\vec u(s)\|=1$, $s\geqslant\pi>0$, donc :

$$\boxed{\ \left\|\frac{d\overrightarrow{OM}}{ds}(s)\right\|=e\,s\ }$$

### Q30

#### Solution

La longueur de $F$ sur $[\pi,5\pi+\pi/2]=[\pi,11\pi/2]$ est

$$L=\int_{\pi}^{11\pi/2}\left\|\frac{d\overrightarrow{OM}}{ds}(s)\right\|\mathrm{d}s=\int_{\pi}^{11\pi/2}e\,s\,\mathrm{d}s=\frac{e}{2}\left[\left(\frac{11\pi}{2}\right)^{2}-\pi^{2}\right].$$

$$\boxed{\ L=\frac{e\pi^{2}}{2}\left(\frac{121}{4}-1\right)=\frac{117\,e\,\pi^{2}}{8}\ }$$

### Q31

#### Solution

Les spirales fixe et mobile ayant la même masse, et la masse de (2) ne provenant que de la spirale de masse linéique $\sigma_2$ :

$$\boxed{\ m_2=\sigma_2 L=\sigma_2\,\frac{117\,e\,\pi^{2}}{8}=6{,}5\times\frac{117\,e\,\pi^{2}}{8}\ \text{(en kg, avec } e \text{ en m)}\ }$$

Application numérique avec $e=8\ \text{mm}=8\times10^{-3}\ \text{m}$ et $\pi^2\approx 10$ :

$$L=\frac{117\times 8\times10^{-3}\times 10}{8}=1{,}17\ \text{m},$$

$$\boxed{\ m_2=6{,}5\times 1{,}17=7{,}605\approx 7{,}6\ \text{kg}\ }$$

### Q32

#### Solution

$G_1$ est fixe dans (1) et $\overrightarrow{OG_1}=g_1\vec x_1$. Avec $\ddot\theta_{10}=0$, $\vec\Omega(1/0)=\dot\theta_{10}\vec z_0$ est constant en norme et direction, donc

$$\vec\gamma(G_1,1/0)=\vec\Omega(1/0)\wedge\bigl(\vec\Omega(1/0)\wedge\overrightarrow{OG_1}\bigr)=\dot\theta_{10}\vec z_0\wedge\bigl(\dot\theta_{10}\vec z_0\wedge g_1\vec x_1\bigr)=\dot\theta_{10}\vec z_0\wedge\bigl(g_1\dot\theta_{10}\vec y_1\bigr).$$

$$\boxed{\ \vec\gamma(G_1,1/0)=-g_1\dot\theta_{10}^{2}\,\vec x_1\ }$$

### Q33

#### Solution

La spirale mobile (2) est en translation par rapport à (0) ($\vec\Omega(2/0)=\vec 0$) : tous ses points ont la même accélération, donc

$$\vec\gamma(G_2,2/0)=\vec\gamma(A,2/0)=\frac{d^2\overrightarrow{OA}}{dt^2}=\frac{d^2}{dt^2}\bigl(e\vec x_1\bigr).$$

Avec $\ddot\theta_{10}=0$ et $\vec x_1=\cos\theta_{10}\vec x_0+\sin\theta_{10}\vec y_0$ :

$$\boxed{\ \vec\gamma(G_2,2/0)=-e\dot\theta_{10}^{2}\,\vec x_1\ }$$

### Q34

#### Solution

Par définition de la résultante dynamique de $S=\{1\cup2\}$ :

$$\vec R_d(S/0)=m_1\vec\gamma(G_1,1/0)+m_2\vec\gamma(G_2,2/0).$$

Avec Q32 et Q33 :

$$\boxed{\ \vec R_d(S/0)=-(m_1g_1+m_2e)\,\dot\theta_{10}^{2}\,\vec x_1\ }$$

### Q35

#### Solution

Le moment cinétique en $O$ de (1) s'obtient par $\vec\sigma(O,1/0)=I(O,1)\cdot\vec\Omega(1/0)$. Dans la base $(\vec x_1,\vec y_1,\vec z_0)$, $\vec\Omega(1/0)=\dot\theta_{10}\vec z_0$ a pour coordonnées $(0,0,\dot\theta_{10})$, donc :

$$I(O,1)\cdot\vec\Omega(1/0)=\begin{pmatrix}A_1&0&-E_1\\ 0&B_1&0\\ -E_1&0&C_1\end{pmatrix}\begin{pmatrix}0\\ 0\\ \dot\theta_{10}\end{pmatrix}=\begin{pmatrix}-E_1\dot\theta_{10}\\ 0\\ C_1\dot\theta_{10}\end{pmatrix}.$$

$$\boxed{\ \vec\sigma(O,1/0)=-E_1\dot\theta_{10}\,\vec x_1+C_1\dot\theta_{10}\,\vec z_0\ }$$

### Q36

#### Solution

$$\vec\delta(O,1/0)=\frac{d\vec\sigma(O,1/0)}{dt}\bigg|_{R_0}=\frac{d\vec\sigma(O,1/0)}{dt}\bigg|_{R_1}+\vec\Omega(1/0)\wedge\vec\sigma(O,1/0).$$

Les composantes de $\vec\sigma(O,1/0)$ dans $R_1$ sont constantes (car $\ddot\theta_{10}=0$), donc la dérivée dans $R_1$ est nulle, et :

$$\vec\delta(O,1/0)=\dot\theta_{10}\vec z_0\wedge\bigl(-E_1\dot\theta_{10}\vec x_1+C_1\dot\theta_{10}\vec z_0\bigr)=-E_1\dot\theta_{10}^{2}\,\vec y_1.$$

$$\boxed{\ \vec\delta(O,1/0)=-E_1\dot\theta_{10}^{2}\,\vec y_1\ }$$

### Q37

#### Solution

La spirale mobile (2) est en translation par rapport à (0), donc $\vec\Omega(2/0)=\vec 0$, d'où

$$\vec\sigma(G_2,2/0)=I(G_2,2)\cdot\vec\Omega(2/0)=\vec 0,$$

et par conséquent :

$$\boxed{\ \vec\delta(G_2,2/0)=\vec 0\ }$$

### Q38

#### Solution

Formule de transport du moment dynamique : $\vec\delta(O,2/0)=\vec\delta(G_2,2/0)+\overrightarrow{OG_2}\wedge\vec R_d(2/0)$. Avec $\overrightarrow{OG_2}=\overrightarrow{OA}+\overrightarrow{AG_2}=e\vec x_1+g_2\vec x_0$ et $\vec R_d(2/0)=m_2\vec\gamma(G_2,2/0)=-m_2e\dot\theta_{10}^{2}\vec x_1$ (Q33, Q34) :

$$\vec\delta(O,2/0)=(e\vec x_1+g_2\vec x_0)\wedge\bigl(-m_2e\dot\theta_{10}^{2}\vec x_1\bigr)=-m_2e g_2\dot\theta_{10}^{2}\,(\vec x_0\wedge\vec x_1).$$

Comme $\vec x_0\wedge\vec x_1=\sin\theta_{10}\,\vec z_0$ :

$$\boxed{\ \vec\delta(O,2/0)=-m_2e g_2\,\dot\theta_{10}^{2}\sin\theta_{10}\,\vec z_0\ }$$

### Q39

#### Solution

Par additivité des moments dynamiques pour $S=\{1\cup2\}$ :

$$\vec\delta(O,S/0)=\vec\delta(O,1/0)+\vec\delta(O,2/0).$$

Avec Q36 et Q38 :

$$\boxed{\ \vec\delta(O,S/0)=-E_1\dot\theta_{10}^{2}\,\vec y_1-m_2e g_2\dot\theta_{10}^{2}\sin\theta_{10}\,\vec z_0\ }$$

### Q40

#### Solution

Appliquons le PFD et le TMD à $S=\{1\cup2\}$ dans $R_0$ galiléen. Les actions extérieures sont : la liaison pivot (torseur $\{\vec R\ ;\ \vec M(O)\}$ en $O$, avec $\vec M(O)\cdot\vec z_0=0$ car une pivot parfaite d'axe $(O,\vec z_0)$ ne transmet aucun moment autour de son axe) et le couple moteur $\vec C_m=C_m\vec z_0$ (résultante nulle), les actions des glissières et la pesanteur étant négligées par le modèle.

PFD : $\vec R=\vec R_d(S/0)$, donc (Q34) :

$$\vec R=-(m_1g_1+m_2e)\dot\theta_{10}^{2}\,\vec x_1.$$

TMD en $O$ : $\vec M(O)+\vec C_m=\vec\delta(O,S/0)$. Avec Q39, la projection sur $\vec z_0$ fixe le couple moteur, $C_m=-m_2e g_2\dot\theta_{10}^{2}\sin\theta_{10}$, et il reste pour la liaison :

$$\vec M(O)=-E_1\dot\theta_{10}^{2}\,\vec y_1.$$

Dans la base $(\vec x_0,\vec y_0,\vec z_0)$, avec $\vec x_1=\cos\theta_{10}\vec x_0+\sin\theta_{10}\vec y_0$ et $\vec y_1=-\sin\theta_{10}\vec x_0+\cos\theta_{10}\vec y_0$ :

$$\vec R=-(m_1g_1+m_2e)\dot\theta_{10}^{2}\bigl(\cos\theta_{10}\,\vec x_0+\sin\theta_{10}\,\vec y_0\bigr),$$

$$\vec M(O)=E_1\dot\theta_{10}^{2}\sin\theta_{10}\,\vec x_0-E_1\dot\theta_{10}^{2}\cos\theta_{10}\,\vec y_0.$$

Les composantes de $\vec R$ et de $\vec M(O)$ selon $\vec x_0$ et $\vec y_0$ dépendent du temps via $\theta_{10}=\omega t$ : le torseur des actions de la liaison pivot **dépend du temps**, donc **le compresseur n'est pas équilibré** (il y a balourd). Le couple moteur, porté par $\vec z_0$, n'y change rien.

### Q41

#### Solution

Pour que $S'=\{S\cup\text{masselottes}\}$ soit équilibré en rotation autour de $(O,\vec z_0)$, il faut et il suffit que :

- le centre d'inertie $G'$ de $S'$ appartienne à l'axe de rotation :

$$\boxed{\ \overrightarrow{OG'}=h\,\vec z_0\ }$$

(coordonnées $(0,0,h)$ dans la base $(\vec x_0,\vec y_0,\vec z_0)$) ;

- l'axe $(O,\vec z_0)$ soit **axe principal d'inertie** de $S'$ en $O$, c'est-à-dire que les produits d'inertie $D'$ et $E'$ soient nuls ; avec des masselottes placées dans le plan $(O,\vec x_1,\vec z_0)$, la matrice garde la forme de $I(O,1)$ avec $E'=0$ :

$$\boxed{\ I(O,S')=\begin{pmatrix}A'&0&0\\ 0&B'&0\\ 0&0&C'\end{pmatrix}_{(\vec x_1,\vec y_1,\vec z_0)}\ }$$

En effet, on a alors $\vec R_d(S'/0)=m'\vec\gamma(G',S'/0)=\vec 0$ (car $G'$ est fixe sur l'axe) et $\vec\delta(O,S'/0)$ n'a plus de composante selon $\vec y_1$ (car $E'=0$, cf. Q36) : le torseur de la liaison pivot est indépendant du temps.

### Q42

#### Solution

- **Inertie du joint d'oldham (3) négligée** : le joint possède pourtant une masse et il est animé, par rapport au bâti, d'une translation rectiligne alternative selon $\vec y_0$ (glissière (3)/(0), Q4), d'accélération $-e\dot\theta_{10}^{2}\sin\theta_{10}\,\vec y_0$. Cet effort d'inertie alternatif, de direction fixe, n'est pas pris en compte dans le calcul des masselottes, et des masselottes tournantes ne peuvent pas l'annuler exactement : il subsiste des vibrations résiduelles selon $\vec y_0$. L'effet est faible si le joint est léger devant (1) et (2).
- **Effets de pesanteur négligés** : la résultante de la pesanteur est constante dans $R_0$ (verticale) ; elle ajoute au torseur de la liaison pivot une composante **indépendante du temps**, qui ne change ni la condition d'équilibrage ni le calcul des masselottes (elle ne joue que sur la charge statique moyenne du palier).
- **Actions des liaisons glissières négligées** : dans la réalité, les glissières (2)-(3) et (3)-(0) transmettent des efforts qui dépendent du temps (c'est l'action du joint sur la spirale mobile qui l'empêche de tourner sur elle-même) ; les négliger fausse le bilan des actions extérieures appliquées à $S$, donc les actions calculées dans la liaison pivot. Les masselottes déterminées par le modèle sont donc approchées.

**Conclusion** : le modèle proposé est une première approximation correcte — il capture le balourd dominant dû aux masses excentrées de l'arbre (1) et de la spirale mobile (2) — mais les termes négligés dépendant du temps (inertie du joint, actions des glissières) font que l'équilibrage obtenu n'est pas exact : il faudra affiner les masselottes (par mesure ou modèle plus fin).

## Bilan

- **Partie I** : la fermeture cinématique $\{\mathcal V_{3/0}\}=\{\mathcal V_{3/2}\}+\{\mathcal V_{2/1}\}+\{\mathcal V_{1/0}\}$ au point $A$, avec $\vec V(A,1/0)=\vec\Omega(1/0)\wedge\overrightarrow{OA}$, donne 6 équations dont 3 utiles ; $N_c=4$, $r_c=3$, $m_c=1$. La spirale mobile est en **translation circulaire de rayon $e$** ($\vec\Omega(2/0)=\vec 0$, $OA=e$). La compression dure $\Delta t=3T/4$ sur l'intervalle $t\in[\pi/\omega,5\pi/(2\omega)]$.
- **Partie II** : pour la spirale $F$ (développante de cercle), $\overrightarrow{OM}(s)=e(-\vec u(s)+s\vec u\,'(s))$ avec $\vec u=(\cos s,\sin s)$, d'où $\dfrac{d\overrightarrow{OM}}{ds}=-es\vec u(s)$ : tangente dirigée par $\vec u(s)$, distance $2\pi e|p|$ entre points de paramètres décalés de $2p\pi$. Les deux spirales ont les mêmes points de contact, tangentes (glissement tangentiel, chambres étanches). Par Green-Riemann, $A(t)=\dfrac{e^2}{6}[s_6^3+s_3^3-s_5^3-s_4^3]$, d'où le **rapport volumétrique** $r=A(\pi/\omega)/A(5\pi/(2\omega))=8/5=1{,}6$ (au lieu de 1,5 attendu, écart ≈ 6,7 % ; une fuite d'étanchéité diminue $r$).
- **Partie III** : longueur $L=117e\pi^2/8$, masse $m_2=\sigma_2L\approx7{,}6$ kg. Accélérations $\vec\gamma(G_1,1/0)=-g_1\dot\theta_{10}^2\vec x_1$ et $\vec\gamma(G_2,2/0)=-e\dot\theta_{10}^2\vec x_1$ ; $\vec R_d(S/0)=-(m_1g_1+m_2e)\dot\theta_{10}^2\vec x_1$ ; $\vec\sigma(O,1/0)=-E_1\dot\theta_{10}\vec x_1+C_1\dot\theta_{10}\vec z_0$ et $\vec\delta(O,1/0)=-E_1\dot\theta_{10}^2\vec y_1$ ; $\vec\delta(O,2/0)=-m_2eg_2\dot\theta_{10}^2\sin\theta_{10}\vec z_0$. Le torseur de la liaison pivot dépend du temps : le compresseur **n'est pas équilibré**. L'équilibrage s'obtient en plaçant le centre d'inertie de $S'$ sur l'axe $(O,\vec z_0)$ et en rendant cet axe principal d'inertie ($I(O,S')$ diagonale dans $(\vec x_1,\vec y_1,\vec z_0)$, produit d'inertie $E'$ nul).

Méthodes à retenir : écrire un torseur de liaison en ne gardant que les termes non nuls, puis fermer la chaîne cinématique en un point bien choisi ; calculer $\vec V(A,i/j)$ par $\vec\Omega(i/j)\wedge\overrightarrow{OA}$ ; reconnaître une translation à $\vec\Omega=\vec 0$ ; pour une courbe paramétrée, chercher une écriture $\overrightarrow{OM}=e(-\vec u+s\vec u\,')$ avec $\vec u\,'=\vec u$ tourné et $\vec u\,''=-\vec u$ ; utiliser Green-Riemann avec les déterminants $\det(\overrightarrow{OM},\overrightarrow{OM}')$ ; en dynamique du solide, $\vec\sigma=I\cdot\vec\Omega$, $\vec\delta=\dfrac{d\vec\sigma}{dt}\big|_{R_0}=\dfrac{d\vec\sigma}{dt}\big|_{R_1}+\vec\Omega\wedge\vec\sigma$, et la formule de transport $\vec\delta(O)=\vec\delta(G)+\overrightarrow{OG}\wedge\vec R_d$ ; un solide en rotation autour d'un axe fixe est équilibré si $G$ est sur l'axe et si l'axe est principal d'inertie.
