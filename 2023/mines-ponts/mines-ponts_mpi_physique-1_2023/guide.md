# Mines-Ponts MPI — Physique 1 2023 · Corrigé guidé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | GPT-6.2 Astra | max · vitesse non renseignée | non renseignée | — |
| Révision | GPT-6.2 Sol | ultra · standard | 15/12/2026 | [voir le diff](https://github.com/knoel99/corriges-concours/commit/f98e95e3d47f0a85a43bdf8bec188bcec0de930b#diff-e8708316937d6600946f69303a370a3ba3425908c2c103c960eedc253185b5cc) |

## Présentation du sujet

**Fonctions spéciales** ne signifie pas qu’il faille connaître trois formulaires. Chaque partie commence par une loi physique du programme. La difficulté est de conduire le calcul jusqu’à une forme que la fonction donnée permet d’inverser ou d’intégrer.

- **Partie I, Q1–Q15.** Appliquer la loi de Newton, sans puis avec frottement linéaire, et distinguer les deux solutions de l’équation de retour au sol.
- **Partie II, Q16–Q22.** Calculer la période d’un pendule par l’énergie, puis approcher une intégrale.
- **Partie III, Q23–Q34.** Partir d’un bilan d’énergie sur une tranche de matière, introduire la variable de similarité, puis établir un bilan à la frontière mobile.

**Organisation possible des 3 h, sans calculatrice :** 65 min pour I, 40 min pour II, 65 min pour III et 10 min de vérifications. Q1–Q6, Q16–Q18 et Q24–Q26 reposent sur des méthodes classiques. Si l’inversion de Q13 bloque, Q15 reste accessible avec la formule fournie ; de même, on peut aborder le bilan de solidification sans avoir terminé la résolution du problème de diffusion.

## Partie I — La fonction de W de Lambert

On commence par fixer les axes et le signe de la pesanteur. Ce choix sert ensuite aux trois descriptions du mouvement : équations horaires, trajectoire géométrique et portée.

### I.A — Tir d’un projectile sans frottements

### Q1
> [!INDICATION]
> Quelle expérience idéale permet de reconnaître un référentiel galiléen ? Distinguer ensuite les mouvements de la Terre du mouvement étudié à sa surface.

#### Solution

Dans un **référentiel galiléen**, le principe d’inertie est vérifié : si la résultante des forces exercées sur un point matériel est nulle, son vecteur vitesse est constant. Cela inclut le repos.

Un repère lié au sol tourne avec la Terre et accompagne son mouvement orbital : il n’est pas rigoureusement galiléen. Pour un mouvement de courte durée devant un jour et d’étendue locale, on emploie la pesanteur effective du lieu. On néglige notamment l’accélération de Coriolis si elle est petite devant les accélérations utiles à la précision visée. **C’est une approximation portant sur l’expérience considérée.**

> [!PIEGE]
> Tenir $g$ pour uniforme et tenir le référentiel pour galiléen sont deux approximations distinctes. La première concerne la variation du champ avec la position ; la seconde concerne les accélérations liées au référentiel.

### Q2
> [!INDICATION]
> Projeter la loi de Newton dans les trois directions, y compris celle pour laquelle la vitesse initiale est nulle.

#### Solution

On choisit $Oy$ dans la direction horizontale du mouvement, $Oz$ vertical ascendant, et $Ox$ perpendiculaire aux deux. Notons $V_h=v_0\cos\theta_0$ et $V_z=v_0\sin\theta_0$.

Le projectile, au départ en $O$, subit seulement son poids. Son accélération est $-g\vec u_z$.

Les deux composantes horizontales de la vitesse sont donc constantes : $v_x=0$ et $v_y=V_h$. La composante verticale est $v_z=V_z-gt$. Une intégration avec la position initiale donne
$$
\begin{aligned}
x(t)&=0,\\
y(t)&=V_h t,\\
z(t)&=V_z t-\tfrac12gt^2.
\end{aligned}
$$
La première de ces équations prouve que **le mouvement a lieu dans le plan vertical $Oyz$**. Une accélération nulle selon $x$ ne suffirait pas seule à le prouver : on a aussi utilisé $v_x(0)=0$.

### Q3
> [!INDICATION]
> Utiliser la coordonnée qui progresse uniformément pour éliminer le temps. Où se trouve l’axe de symétrie du polynôme obtenu ?

#### Solution

Pour un départ oblique, $V_h>0$. Le passage à l’abscisse $y$ a lieu à l’unique instant $t=y/V_h$. En reportant cet instant dans $z(t)$,
$$\boxed{z(y)=\frac{V_z}{V_h}y-\frac{g}{2V_h^2}y^2.}$$
Le coefficient du carré est négatif : la trajectoire est un arc de parabole ouvert vers le bas. Sa dérivée s’annule en $y_S=V_hV_z/g$. Deux positions d’abscisses $y_S-d$ et $y_S+d$ ont la même altitude : **l’axe de symétrie est la verticale $y=y_S$ dans le plan du mouvement**.

### Q4
> [!INDICATION]
> Ne pas confondre les deux événements : au sommet, une composante de la vitesse s’annule ; au retour au sol, c’est une coordonnée qui s’annule.

> [!INDICATION]
> Une fois la portée écrite en fonction de l’angle double, il suffit de borner un sinus.

#### Solution

Au sommet, $v_z=0$ donne $t_S=V_z/g$. En substituant dans les équations horaires,
$$
\begin{aligned}
x_S&=0,\\
y_S&=\frac{v_0^2\sin\theta_0\cos\theta_0}{g},\\
z_S&=\frac{v_0^2\sin^2\theta_0}{2g}.
\end{aligned}
$$
La portée est la distance horizontale parcourue jusqu’au retour à l’altitude de départ. L’équation $t(V_z-gt/2)=0$ donne, outre le départ, l’instant de retour $2V_z/g$. Ainsi,
$$\boxed{\ell=V_h\frac{2V_z}{g}=\frac{v_0^2}{g}\sin(2\theta_0).}$$
À $v_0$ fixé, il faut maximiser le sinus pour $0<\theta_0<\pi/2$. Il vaut $1$ pour **$\theta_0=45^\circ$**, d’où $\ell_{\max}=v_0^2/g$. On retrouve $y_S=\ell/2$, comme le demandait la symétrie.

### I.B — Tir d’un projectile avec frottements

### Q5
> [!INDICATION]
> Vérifier le signe de la puissance du frottement. Quelle combinaison du coefficient de frottement et de la masse peut mesurer une durée ?

#### Solution

La force qui s’oppose à la vitesse est $\vec f=-\alpha\vec v$, avec $\alpha>0$. On le contrôle par $\vec f\cdot\vec v=-\alpha v^2$. Un rapport force/vitesse s’exprime en $\mathrm{N\,s\,m^{-1}}$, soit en $\mathrm{kg\,s^{-1}}$. On a donc $[\alpha]=\mathsf{M\,T^{-1}}$ et
$$\boxed{\tau=\frac{m}{\alpha}.}$$
Normalement au plan initial, la loi de Newton devient $\dot v_x=-v_x/\tau$. Sa solution est $v_x(t)=v_x(0)e^{-t/\tau}$. La composante étant initialement nulle, elle reste nulle, et $x(t)=0$. **Le frottement ne fait pas sortir le point du plan initial.**

### Q6
> [!INDICATION]
> Résoudre d’abord pour la vitesse. Chercher une vitesse particulière constante, puis ajouter la solution de l’équation homogène.

> [!INDICATION]
> Dans la coordonnée verticale, intégrer séparément la partie constante et la partie exponentielle de la vitesse.

#### Solution

La loi de Newton se met sous la forme
$$\frac{d\vec v}{dt}+\frac{\vec v}{\tau}=-g\vec u_z.$$
Une solution particulière est $\vec v_p=-g\tau\vec u_z$. L’écart $\vec v-\vec v_p$ décroît exponentiellement avec la constante de temps $\tau$. Les deux composantes utiles sont donc
$$
\begin{aligned}
v_y(t)&=V_h e^{-t/\tau},\\
v_z(t)&=-g\tau+(V_z+g\tau)e^{-t/\tau}.
\end{aligned}
$$
Pour passer à la position, l’intégrale de $e^{-t/\tau}$ entre $0$ et $t$ vaut $\tau(1-e^{-t/\tau})$. Le résultat est $x(t)=0$ et
$$
\begin{aligned}
y(t)&=\tau V_h(1-e^{-t/\tau}),\\
z(t)&=\tau(V_z+g\tau)(1-e^{-t/\tau})-g\tau t.
\end{aligned}
$$

> [!METHODE]
> Pour contrôler une solution horaire, vérifier sa valeur **et sa dérivée** à $t=0$. Ici le terme $g\tau$ dans le coefficient de l’exponentielle verticale est indispensable pour retrouver exactement $V_z$.

### Q7
> [!INDICATION]
> Développer $1-e^{-t/\tau}$ avant de simplifier $z(t)$. Pousser le développement d’un ordre de plus si l’on veut voir la courbure.

#### Solution

Dans la limite initiale, $1-e^{-t/\tau}=t/\tau-t^2/(2\tau^2)+O((t/\tau)^3)$. Les termes verticaux $g\tau t$ se compensent. Il reste
$$
\begin{aligned}
y(t)&=V_h t-\frac{V_h}{2\tau}t^2+O(t^3),\\
z(t)&=V_z t-\frac12\left(g+\frac{V_z}{\tau}\right)t^2+O(t^3).
\end{aligned}
$$
Au premier ordre, $\overrightarrow{OM}\simeq t\vec v_0$ : on observe un départ presque rectiligne, à vitesse voisine de la vitesse initiale. Au second ordre en temps, la pesanteur **et** le frottement interviennent.

On peut préciser l’allure géométrique. Dans la combinaison $z-(V_z/V_h)y$, les termes en $t^2/\tau$ se compensent aussi. Comme $t=y/V_h+O(y^2)$, il vient
$$z(y)=y\tan\theta_0-\frac{g}{2V_h^2}y^2+O(y^3).$$
La tangente et la courbure initiales sont ainsi celles de la parabole sans frottement. Cela ne rend pas les deux mouvements horaires identiques.

### Q8
> [!INDICATION]
> Faire tendre vers zéro le terme transitoire dans la vitesse, puis examiner la position. Une coordonnée tend-elle vers une limite finie ?

#### Solution

Une fois l’exponentielle négligeable, $v_y$ est voisin de zéro et $v_z$ de $-g\tau$. Le poids et la force de frottement se compensent à la limite. La vitesse limite a pour **norme $v_\infty=g\tau$** et pour direction la verticale descendante. Les équations horaires simplifiées sont
$$
\begin{aligned}
y(t)&\simeq y_\infty=\tau V_h,\\
z(t)&\simeq \tau(V_z+g\tau)-g\tau t.
\end{aligned}
$$
Si le retour au sol se produit dans ce régime, il a lieu près du point $(0,y_\infty,0)$. Plus précisément, la distance horizontale qui sépare le point de chute de cette verticale est $y_\infty e^{-t_*/\tau}$. Cela fixe le sens et la taille de l’approximation.

> [!PIEGE]
> La vitesse horizontale tend vers zéro, mais la position horizontale ne tend pas vers zéro. Inversement, $y_\infty$ est une asymptote du mouvement prolongé, pas la portée exacte à un instant fini.

### Q9
> [!INDICATION]
> Suivre successivement la direction initiale de la vitesse, le changement de signe de sa composante verticale, puis la vitesse terminale.

#### Solution

1. **Près du départ**, le point monte dans une direction presque confondue avec la tangente d’angle $\theta_0$. Sa vitesse horizontale commence à diminuer.
2. **Pendant l’incurvation**, les composantes horizontale et verticale évoluent différemment. L’annulation de $(V_z+g\tau)e^{-t/\tau}-g\tau$ donne le sommet à $t_S=\tau\ln(1+V_z/(g\tau))$. La vitesse n’y est pas nulle : elle est horizontale. Ensuite, le point descend tout en continuant à avancer selon $+Oy$.
3. **En fin de vol**, si le vol est assez long pour que le transitoire soit éteint, le point perd de l’altitude à la vitesse presque constante $g\tau$ sans presque plus avancer horizontalement.

Le croquis doit donc **rompre la symétrie de la parabole** : la fin de la branche descendante longe la verticale $y=y_\infty$.

### Q10
> [!INDICATION]
> Pour décider s’il faut dessiner une tangente verticale au sol, examiner $v_y$ à l’instant du retour. Pour la concavité, étudier la pente $v_z/v_y$.

#### Solution

Durant le vol, $v_y>0$ ; on peut utiliser $y$ comme paramètre de la courbe. La pente est
$$\frac{dz}{dy}=\frac{V_z+g\tau-g\tau e^{t/\tau}}{V_h}.$$
Elle part de $\tan\theta_0$, s’annule, puis devient négative. Comme elle décroît avec $t$ et que $y$ croît avec $t$, la concavité est partout tournée vers le bas. À $t_*$ de l’ordre de $\tau$, la pente est finie : on ne doit pas prolonger le dessin par un segment vertical uniforme.

```text
z
^               S
|           .-'' ''-.
|       .-'          `.
|    .-'               \
| .-'                   \
O------------------------A---------|----> y
                         ell       y_inf
```

On peut reconstruire ce tracé sans choisir de paramètres numériques. Dans Q6, remplacer $e^{-t/\tau}$ par $1-y/y_\infty$ et $t$ par $-\tau\ln(1-y/y_\infty)$. Cela donne
$$z(y)=\frac{V_z+g\tau}{V_h}y+g\tau^2\ln(1-y/y_\infty).$$
On s’arrête au **premier retour à $z=0$**, et non à la singularité du logarithme.

### I.C — La portée maximale d’un tir avec frottement

### Q11
> [!INDICATION]
> Étudier le signe de la dérivée avant de parler de réciproque. Quel morceau du graphe donne une seule ordonnée pour chaque abscisse après réflexion ?

#### Solution

La fonction à inverser est $T(s)=se^s$. Dans $T'(s)=(1+s)e^s$, seul le premier facteur peut changer de signe. Le produit $s e^s$ tend vers zéro par valeurs négatives à gauche et vers $+\infty$ à droite.

$$
\begin{array}{c|ccccc}
s & -\infty & & -1 & & +\infty \\
\hline
T'(s) & & - & 0 & + & \\
T(s) & 0^- & \searrow & -1/e & \nearrow & +\infty
\end{array}
$$

Le graphe de $T$ quitte l’asymptote d’ordonnée zéro, atteint son **minimum global $\beta=-1/e$ en $s=-1$**, puis remonte et traverse l’origine.

```text
                         T(s)
                           ↑               ╱
                           │             ╱
                           │          _╱
                           │     _.-´
───────────────────────────O─────────────────→ s
········\_______●_____.-´  │
               −1          0
```

Pour tracer $W$, on garde **seulement** la partie à droite du minimum et on échange les deux coordonnées de chacun de ses points. Le point $(-1,-1/e)$ devient $(-1/e,-1)$ et l’origine est inchangée. Le point $(1,e)$ devient $(e,1)$. La tangente horizontale au minimum devient verticale au début de la courbe de $W$.

> [!METHODE]
> Avant d’inverser une fonction, préciser l’intervalle de départ et l’image. Ici la restriction $T:[-1,+\infty[\ \to[\beta,+\infty[$ est bijective. Elle explique le choix de solution en Q13.

### Q12
> [!INDICATION]
> Identifier la valeur initiale à partir de la courbe directe. Dans Euler explicite, à quel point de la maille calcule-t-on la pente ?

#### Solution

$0e^0=0$ avec $0$ dans l’intervalle de départ de la branche inversée ; ainsi $W(0)=0$. Si $w_k$ approche $W(x_k)$, l’équation différentielle fournit la pente à gauche de la maille :
$$w_{k+1}=w_k+\frac{h}{x_k+e^{w_k}}.$$
Avec $h=10^{-4}$, on veut les indices de $0$ à $24999$ : le point d’abscisse $2{,}5$ est exclu.

```python
from math import exp
import matplotlib.pyplot as plt

h = 0.0001
n = 25000
x = [k*h for k in range(n)]
w = [0.0]*n                 # w[0] est la condition initiale
for k in range(n - 1):
    pente = 1.0/(x[k] + exp(w[k]))
    w[k + 1] = w[k] + h*pente

plt.plot(x, w)
plt.xlabel("x")
plt.ylabel("W(x)")
plt.show()
```

Au départ, la pente vaut $1$, ce qui est aussi l’inverse de $T'(0)$. Ce contrôle détecte une erreur de point initial ou de dénominateur sans faire appel à une bibliothèque de fonctions spéciales.

### Q13
> [!INDICATION]
> Mesurer le temps en unités de $\tau$ et partir de l’équation d’altitude nulle. Regrouper l’inconnue pour faire apparaître un produit de la forme « quantité fois exponentielle de cette même quantité ».

> [!INDICATION]
> Une solution est déjà connue avant tout calcul. Sur quel intervalle de variation de $T$ se trouve son antécédent ?

#### Solution

Posons $s=t/\tau$ et $u=-(1+V_z/(g\tau))<-1$, comme dans l’énoncé. En divisant $z(t)=0$ par $g\tau^2$, on trouve
$$s+u-u e^{-s}=0.$$
On reconnaît la forme de la formule fournie avec $a=1$, $b=u$, $c=-u$ et $d=-1$. Elle donne $s=-u+W(ue^u)$.

Pour justifier que cet instant est le retour, on écrit $s+u=u e^{-s}$ et on multiplie par $e^{s+u}$.
$$(s+u)e^{s+u}=ue^u.$$
Le membre de droite appartient à $]-1/e,0[$. Il possède deux antécédents par la fonction de Q11 :

- l’antécédent $u<-1$ donne $s+u=u$, donc $s=0$ : c’est le **départ** ;
- l’antécédent de la branche croissante est $W(ue^u)>-1$. Il donne $s=W(ue^u)-u>0$ : c’est le **retour**.

Ainsi
$$\boxed{t_*=\tau\bigl[W(ue^u)-u\bigr].}$$

> [!PIEGE]
> Écrire $W(ue^u)=u$ pour tout réel $u$ ferait disparaître le vol ! Cette simplification vaut pour $u\geq-1$, pas pour le $u$ de cette question.

### Q14
> [!INDICATION]
> Dans l’expression de $y(t_*)$, c’est l’exponentielle du temps de vol qui intervient. La définition de $W$ permet d’éviter une nouvelle inversion.

#### Solution

Posons $w=W(ue^u)$. D’après Q13, $-t_*/\tau=u-w$. L’identité $we^w=ue^u$ donne alors
$$e^{-t_*/\tau}=\frac{w}{u}.$$
La portée est l’abscisse du projectile à cet instant :
$$\boxed{\ell=\tau v_0\cos\theta_0\left(1-\frac{W(ue^u)}{u}\right).}$$
Les deux nombres $w$ et $u$ sont négatifs, mais $|w|<1<|u|$. Ainsi le rapport retranché appartient à $]0,1[$ : la portée est positive et strictement inférieure à $y_\infty$, comme sur le croquis.

### Q15
> [!INDICATION]
> Calculer d’abord le rapport des deux vitesses. Attention à distinguer l’argument de $W$, son ordonnée et le sinus de l’angle recherché.

#### Solution

La norme de la vitesse terminale est $g\tau=3{,}92\ \mathrm{m\,s^{-1}}$. Ainsi $\gamma=v_0/(g\tau)\simeq2{,}55$. Avec $w=W((\gamma^2-1)/e)$, la ligne $\gamma\ne1$ de la formule devient
$$\sin\theta_{\max}=\frac{\gamma w}{\gamma^2-1-w}.$$
L’abscisse calculée vaut environ $2{,}03$. Le graphe de droite de la figure 2 se termine à $2$, où l’on lit $W(2)\simeq0{,}85$. Cette lecture suffit pour estimer $w$, car les deux abscisses sont très proches.

$$\sin\theta_{\max}\simeq\frac{2{,}55\times0{,}85}{2{,}55^2-1-0{,}85}\simeq0{,}47.$$
Il faut encore prendre l’arc sinus : **$\theta_{\max}\simeq28^\circ$**. L’angle n’est donc pas celui de la parabole sans frottement ; accroître le temps passé en l’air ne se traduit plus par un déplacement horizontal proportionnel à ce temps.

## Partie II — L’intégrale elliptique de première espèce

Le pendule fournit un exemple où l’on peut obtenir la période sans connaître $\theta(t)$ sous forme explicite. Les deux opérations à distinguer sont la linéarisation de la dynamique et l’évaluation numérique de la période non linéarisée.

### Q16
> [!INDICATION]
> Choisir un point de calcul du moment qui fasse disparaître la force inconnue exercée par la tige.

#### Solution

On repère le pendule par l’angle à la verticale descendante. Autour de l’axe passant par $O$ et normal au plan, le moment cinétique est $m\ell^2\dot\theta$ dans le sens positif choisi. La force de liaison passe par $O$ ; seul le poids contribue au moment résultant. Son bras de levier est $\ell\sin\theta$ et son action est de rappel. D’où
$$m\ell^2\ddot\theta=-mg\ell\sin\theta.$$
Après simplification,
$$\boxed{\ddot\theta+\frac{g}{\ell}\sin\theta=0.}$$
Le lâcher impose $\theta(0)=\theta_0$ et $\dot\theta(0)=0$. Pour $\theta_0>0$, l’accélération angulaire initiale est bien négative.

### Q17
> [!INDICATION]
> Linéariser autour de la position d’équilibre stable. Le coefficient de l’angle dans l’équation réduite est-il une pulsation ou son carré ?

#### Solution

Pour des angles petits exprimés en radians, on remplace $\sin\theta$ par $\theta$. On reconnaît $\ddot\theta+\omega_0^2\theta=0$ avec $\omega_0^2=g/\ell$. Le départ sans vitesse sélectionne la solution en cosinus, $\theta(t)=\theta_0\cos(\omega_0t)$. La période est
$$\boxed{T_0=\frac{2\pi}{\omega_0}=2\pi\sqrt{\frac{\ell}{g}}.}$$
L’indépendance de cette période vis-à-vis de l’amplitude est une propriété de l’équation **linéarisée**. C’est précisément cette propriété que la suite met à l’épreuve.

### Q18
> [!INDICATION]
> Utiliser une quantité conservée plutôt que chercher à intégrer l’équation du second ordre. Choisir l’origine de l’énergie potentielle à la position la plus basse.

> [!INDICATION]
> Déterminer le signe de $\dot\theta$ au premier passage, puis identifier quelle fraction de la période on calcule entre un point de rebroussement et la verticale.

#### Solution

La force exercée par la tige est perpendiculaire à la vitesse ; le poids dérive d’une énergie potentielle. L’énergie mécanique s’écrit donc
$$E=\tfrac12m\ell^2\dot\theta^2+mg\ell(1-\cos\theta).$$
Au lâcher, elle vaut $mg\ell(1-\cos\theta_0)$. On en déduit, sans approximation angulaire,
$$\dot\theta=\pm\sqrt{\frac{2g}{\ell}(\cos\theta-\cos\theta_0)}.$$
Pendant la première descente, $\theta$ décroît : le signe à prendre est le signe moins. On écrit $dt=d\theta/\dot\theta$, puis on remet les bornes angulaires dans l’ordre croissant :
$$\frac{T}{4}=\sqrt{\frac{\ell}{g}}\int_0^{\theta_0}\frac{d\theta}{\sqrt{2(\cos\theta-\cos\theta_0)}}.$$
Il y a quatre trajets de même durée dans une oscillation complète, car le potentiel est pair et le mouvement sans dissipation. Avec la définition de $T_0$,
$$\boxed{T=\frac{2T_0}{\pi}\int_0^{\theta_0}\frac{d\theta}{\sqrt{2(\cos\theta-\cos\theta_0)}}.}$$

> [!METHODE]
> Une vitesse qui s’annule au point de rebroussement n’implique pas une durée infinie. Ici $\cos\theta-\cos\theta_0$ est proportionnel à $\theta_0-\theta$ près de la borne haute ; la singularité en inverse de racine est intégrable. La substitution donnée dans l’énoncé l’élimine pour le calcul numérique.

### Q19
> [!INDICATION]
> Placer le milieu de chaque base avant de fixer la hauteur du rectangle. Pour comparer deux découpages, regarder sur le graphe le milieu d’une corde de la courbe concave.

> [!INDICATION]
> Si l’on veut annoncer un facteur précis de réduction d’erreur, vérifier les hypothèses de régularité au bord gauche.

#### Solution

On trace $f(x)=1+\sqrt{x}$ de $(0,1)$ à $(9,4)$, en passant par $(1,2)$ et $(4,3)$. La fonction croît avec une pente décroissante.

Le pas est $h=1$. Pour $j=0,\ldots,8$, le rectangle de base $[j,j+1]$ a pour hauteur $f(j+1/2)$. La courbe pointillée passe par le milieu marqué de chaque bord supérieur.

```text
  f(x)
4                                         ├─●──┐
                                     ├─●──│·   │
                               ·├─●──│    │    │
                         ··├─●──│    │    │    │
3                   ··├─●──│    │    │    │    │
                ·├─●──│    │    │    │    │    │
            ├─●──│    │    │    │    │    │    │
       ├─●──│    │    │    │    │    │    │    │
2     ·│·   │    │    │    │    │    │    │    │
  ┌─●──│    │    │    │    │    │    │    │    │
  │·   │    │    │    │    │    │    │    │    │
  │    │    │    │    │    │    │    │    │    │
1 ·    │    │    │    │    │    │    │    │    │
  │    │    │    │    │    │    │    │    │    │
  │    │    │    │    │    │    │    │    │    │
  │    │    │    │    │    │    │    │    │    │
0 └────┴────┴────┴────┴────┴────┴────┴────┴────┴→ x
  0    1    2    3    4    5    6    7    8    9
```

Pour $n$ rectangles et $h=9/n$, la somme approchée est
$$I_n=h\sum_{j=0}^{n-1}\left(1+\sqrt{(j+1/2)h}\right).$$
L’intégrale exacte vaut $I=9+(2/3)9^{3/2}=27$. Par concavité, la hauteur au milieu est supérieure à la hauteur moyenne sur la maille. De plus, les milieux des deux demi-mailles sont symétriques par rapport à l’ancien milieu ; la moyenne de leurs hauteurs est inférieure à l’ancienne hauteur. On a donc **$I<I_{2n}<I_n$**.

Numériquement $I_9-I\simeq0{,}05395$ et $I_{18}-I\simeq0{,}01979$. Le doublement réduit bien l’écart, mais pas d’un facteur quatre. On peut en voir la raison dès la première maille : pour la partie en racine, l’erreur sur $[0,h]$ est
$$
h\sqrt{h/2}-\int_0^h\sqrt{x}\,dx
=\left(\frac{1}{\sqrt2}-\frac23\right)h^{3/2}.
$$
Ce terme positif excède, pour $h$ assez petit, toute borne de la forme $C h^2$ à constante fixée ; les autres erreurs, de même signe, ne le compensent pas.

> [!PIEGE]
> La majoration usuelle de l’erreur globale des rectangles médians en $O(h^2)$ utilise, par exemple, une dérivée seconde bornée. Elle convient à l’intégrande lisse de Q20 pour le paramètre demandé, mais pas à $1+\sqrt{x}$ sur tout $[0,9]$.

### Q20
> [!INDICATION]
> Identifier séparément les bornes de l’intégrale, les points d’évaluation et le paramètre transmis à la fonction $K$.

#### Solution

Le changement de variable $\sin(\theta/2)=\sin(\theta_0/2)\sin\phi$ conduit à l’intégrale fournie :
$$K(p)=\int_0^{\pi/2}\frac{d\phi}{\sqrt{1-p\sin^2\phi}}.$$
Pour $\theta_0=\pi/3$, on a $\sin(\theta_0/2)=1/2$. **Le paramètre $p$ est son carré, $1/4$.**

Le code de l’énoncé nomme ce paramètre $x$. Sa ligne 11 donne $\sin^2(\theta_0)=3/4$ car il manque la division de l’angle par deux. Voici le squelette complété avec la ligne corrigée.

```python
import math as m

def f(x, phi):
    return 1 / m.sqrt(1 - x * m.sin(phi)**2)

S = 0.
N = 100
a = 0.
b = m.pi / 2.
pas = (b - a) / N
theta_0 = m.pi / 3.
x = m.sin(theta_0 / 2)**2
for i in range(N):
    phi = a + (i + 0.5) * pas
    S = S + f(x, phi)

print(pas * S)
```

Avec 100 rectangles, on trouve $K(1/4)\simeq1{,}686$. Dans la boucle, le milieu du premier intervalle est à un demi-pas de $a$ et le dernier est à un demi-pas de $b$. Si l’on fixe $x=0$ pour tester le calcul, tous les rectangles ont la hauteur $1$ et leur aire totale doit être $\pi/2$.

### Q21
> [!INDICATION]
> Passer du rapport de périodes à la durée d’un cycle réel. Combien de cycles l’horloge compte-t-elle pour annoncer une heure ?

#### Solution

Sur la figure 4, l’abscisse $50^\circ$ est à mi-chemin entre $40^\circ$ et $60^\circ$. On y lit $r=T/T_0\simeq1{,}05$. On retrouve cette valeur par le calcul de Q20 avec $p=\sin^2(25^\circ)$, qui donne $r\simeq1{,}0498$.

Avec $T_0=1\ \mathrm{s}$, **un cycle réel dure environ $1{,}05\ \mathrm{s}$**. Si chaque cycle est compté comme une seconde, l’horloge retarde. Deux comparaisons temporelles proches sont possibles :

- **Pour une heure indiquée**, l’horloge a compté 3 600 cycles. Le temps réel est $3600r$ secondes et l’écart est environ $179\ \mathrm{s}$, soit **3 min** à la précision d’une lecture graphique.
- **Au bout d’une heure réelle**, l’horloge n’a indiqué que $3600/r$ secondes. Le retard est alors environ $171\ \mathrm{s}$, soit $2\ \mathrm{min}\ 51\ \mathrm{s}$.

> [!METHODE]
> Pour calculer la dérive d’une horloge, préciser laquelle des deux durées est fixée. On multiplie le nombre de cycles par la période réelle pour passer de l’indication au temps réel ; on divise le temps réel par cette période pour compter les cycles.

### Q22
> [!INDICATION]
> Chercher un mouvement familier associant translation du centre d’un disque et rotation de ce disque. Préciser quel point on suit et par rapport à quoi.

#### Solution

Une marque située **sur la circonférence d’une roue roulant sans glisser sur un sol rectiligne** décrit une cycloïde dans le référentiel du sol. Par exemple, on peut suivre une marque sur la bande de roulement d’un pneu de vélo. Le centre de la roue, lui, décrit une droite, et la marque vue depuis l’axe dans un repère non tournant décrit un cercle : le choix du point et du référentiel fait partie de la réponse.

## Partie III — La fonction d’erreur de Gauss : $\operatorname{erf}$

La première situation est une diffusion dans un solide sans changement d’état. La seconde conserve la même équation **dans le solide**, mais il faut en plus déterminer la position de l’interface avec le liquide. L’axe $Oy$ est désormais orienté de la surface vers l’intérieur du matériau.

### III.A — Introduction au problème de Stefan

### Q23
> [!INDICATION]
> Pour déduire un âge d’un flux de chaleur, quelles hypothèses faut-il faire sur l’origine de cette chaleur et sur son transport jusqu’à la surface ?

#### Solution

Le modèle de Kelvin fait provenir le flux observé de la perte progressive du stock de chaleur initial, par conduction. Dans ce modèle, la couche refroidie s’épaissit et le gradient de température près de la surface diminue rapidement.

En réalité, **la convection du manteau apporte de la chaleur à la couche superficielle conductrice**, ce qui maintient un gradient et un flux de surface importants sur une durée bien plus longue. Les désintégrations radioactives contribuent également au budget thermique interne. C’est l’hypothèse d’un transport partout conductif qui fait principalement sous-estimer l’âge dans le modèle de Kelvin.

### Q24
> [!INDICATION]
> Partir d’une surface orientée et d’une durée élémentaire. Pour retrouver le signe de Fourier, choisir un axe le long duquel la température augmente.

#### Solution

À travers une surface de normale unitaire $\vec n$, la quantité d’énergie passant dans le sens de $\vec n$ pendant $dt$ est
$$\delta Q=(\vec j_Q\cdot\vec n)\,dS\,dt.$$
Le vecteur $\vec j_Q$ est la **densité de flux thermique**. Son unité se lit sur la formule : un joule par seconde et par mètre carré, soit $\mathrm{W\,m^{-2}}$. Sa dimension est $\mathsf{M\,T^{-3}}$.

Pour la conduction, dans un milieu isotrope à l’équilibre thermodynamique local et en réponse linéaire au gradient,
$$\boxed{\vec j_Q=-\kappa\vec\nabla T.}$$
La température doit avoir un sens local et varier à des échelles grandes devant les échelles microscopiques. La loi décrit le flux **conductif**, pas un transport de chaleur par déplacement global de matière. La conductivité $\kappa$ est positive : si $T$ augmente selon $+Oy$, la conduction transporte l’énergie vers $-Oy$.

Le gradient s’exprime en $\mathrm{K\,m^{-1}}$. Par quotient, $\kappa$ s’exprime en **$\mathrm{W\,m^{-1}\,K^{-1}}$**, de dimension $\mathsf{M\,L\,T^{-3}\,\Theta^{-1}}$.

### Q25
> [!INDICATION]
> Calculer « ce qui entre moins ce qui sort » sur la tranche. Quelle opération transforme la différence entre les flux aux deux faces en une expression locale ?

> [!INDICATION]
> Évaluer séparément l’énergie stockée à partir de la masse de la tranche. N’introduire la loi constitutive de Fourier qu’après le bilan.

#### Solution

Notons $j_Q$ le flux algébrique selon $+Oy$. La face d’abscisse $y$ fournit le terme entrant et celle d’abscisse $y+dy$ le terme sortant. L’énergie reçue est
$$\delta Q=[j_Q(y,t)-j_Q(y+dy,t)]S\,dt.$$
Au premier ordre, elle vaut $-\partial_y j_Q\,S\,dy\,dt$. La tranche est **mésoscopique** : assez grande à l’échelle moléculaire pour qu’une capacité thermique et une température y soient définies, assez petite à l’échelle du profil pour utiliser les champs locaux et leurs dérivées.

Il n’y a ici ni travail mécanique ni source volumique de chaleur. Le premier principe donne $dU=\delta Q$. D’autre part, pour la masse $\rho S\,dy$ sans changement de phase, $dU$ est le produit de la capacité thermique par l’élévation locale de température. D’où les deux expressions demandées :
$$
\begin{aligned}
dU&=-\partial_y j_Q\,S\,dy\,dt,\\
dU&=\rho c S\,dy\,\partial_tT\,dt.
\end{aligned}
$$
En égalant puis en substituant $j_Q=-\kappa\partial_yT$ pour des coefficients constants, on trouve
$$\boxed{\partial_t T=D\,\partial_{yy}T.}$$
La diffusivité $D=\kappa/(\rho c)$ a pour dimension $\mathsf{L^2\,T^{-1}}$ et s’exprime en $\mathrm{m^2\,s^{-1}}$.

Si $L$ est la profondeur caractéristique de variation du profil après une durée $t$, les deux membres de l’équation sont respectivement de l’ordre de $\Delta T/t$ et $D\Delta T/L^2$. Donc **$L\sim\sqrt{Dt}$**, à un facteur numérique près.

> [!METHODE]
> Un bilan de conservation porte sur la différence des flux, pas sur le flux lui-même. Un flux spatialement uniforme peut traverser la tranche sans y changer l’énergie stockée.

### Q26
> [!INDICATION]
> Tester la définition de $\theta$ pour chacune des deux températures constantes. À grande profondeur et à temps fixé, laquelle retrouve-t-on ?

#### Solution

On suppose $T_0\ne T_1$ et l’on écrit $T=T_1+(T_0-T_1)\theta$. Dans l’équation de la chaleur, les dérivées éliminent la constante $T_1$ et le facteur $T_0-T_1$ se simplifie. L’équation reste donc
$$\partial_t\theta=D\,\partial_{yy}\theta.$$
Initialement, tout point intérieur est à $T_1$. Pour $t>0$, la surface est à $T_0$ ; infiniment loin de la surface, la température reste asymptotiquement $T_1$. Cela donne
$$
\begin{aligned}
\theta(y,0)&=0 &&(y>0),\\
\theta(0,t)&=1 &&(t>0),\\
\lim_{y\to+\infty}\theta(y,t)&=0 &&(t>0).
\end{aligned}
$$
Il n’est pas nécessaire de faire coïncider les deux premières valeurs au point $(0,0)$ : le problème impose précisément un changement instantané de température à la surface.

### Q27
> [!INDICATION]
> Dans une dérivée temporelle de l’équation de la chaleur, maintient-on $y$ ou $\eta$ fixe ? Faire les deux dérivations spatiales séparément.

#### Solution

Écrivons $\theta(y,t)=f(\eta)$ pour distinguer le champ de son profil, avec $\eta=y/(2\sqrt{Dt})$.

À $y$ fixé, $\eta$ varie comme $t^{-1/2}$. À $t$ fixé, elle est linéaire en $y$. On en déduit
$$
\begin{aligned}
\partial_t\eta&=-\frac{\eta}{2t},\\
\partial_y\eta&=\frac{1}{2\sqrt{Dt}},\\
\partial_{yy}\eta&=0.
\end{aligned}
$$
La dérivation composée donne $\partial_t\theta=-\eta f'/(2t)$. Pour la dérivée spatiale seconde, il ne reste que le terme $f''(\partial_y\eta)^2$, d’où $D\partial_{yy}\theta=f''/(4t)$.

En multipliant l’équation de la chaleur par $4t$, on obtient
$$\boxed{f''(\eta)+2\eta f'(\eta)=0.}$$
C’est l’équation demandée avec $f$ noté $\theta$. La variable de similarité ramène donc une équation aux dérivées partielles à une équation différentielle ordinaire.

### Q28
> [!INDICATION]
> Reconnaître une équation du premier ordre pour la dérivée du profil. Utiliser la condition de surface comme borne d’intégration, puis la condition à l’infini pour normaliser.

#### Solution

Avec $\varphi=f'$, la quantité $e^{\eta^2}\varphi$ a une dérivée nulle. On en déduit $\varphi(\eta)=C e^{-\eta^2}$. Une nouvelle intégration et $f(0)=1$ donnent
$$f(\eta)=1+C\int_0^\eta e^{-z^2}\,dz.$$
À $\eta\to+\infty$, le profil doit tendre vers zéro. Comme l’intégrale sur la demi-droite vaut $\sqrt{\pi}/2$, il faut $C=-2/\sqrt{\pi}$. Le profil normalisé est donc
$$\boxed{f(\eta)=1-\operatorname{erf}(\eta).}$$
En revenant à la température dimensionnée,
$$\boxed{T(y,t)=T_0+(T_1-T_0)\frac{2}{\sqrt{\pi}}\int_0^{y/(2\sqrt{Dt})}e^{-z^2}\,dz.}$$
À $y=0$, l’intégrale est nulle et on retrouve $T_0$. À $y>0$ fixé, lorsque $t$ tend vers zéro par valeurs positives, la borne tend vers l’infini : on retrouve cette fois $T_1$. Le même profil satisfait donc à la fois la condition initiale intérieure et la condition à grande profondeur.

### III.B — Formation d’une croûte de lave solide

### Q29
> [!INDICATION]
> L’équation du profil ne change pas, mais la définition de la température normalisée et les deux points où on l’impose changent. Repartir de la solution générale.

#### Solution

Dans le solide, la nouvelle normalisation est $\theta=(T-T_0)/(T_f-T_0)$. Le profil général trouvé en intégrant Q27 est $A+B\operatorname{erf}(\eta)$. À la surface, $\eta=0$ et $\theta=0$, d’où $A=0$.

À l’interface $y=y_s(t)$, la valeur de la coordonnée de similarité est constante. Notons-la $\lambda>0$. On y impose $\theta=1$, d’où $B=1/\operatorname{erf}(\lambda)$. Ainsi,
$$\boxed{\theta(\eta)=\frac{\operatorname{erf}(\eta)}{\operatorname{erf}(\lambda)}.}$$
Ce profil ne concerne que $0\leq\eta\leq\lambda$. Au-delà, le liquide est supposé à $T_f$ ; on ne prolonge pas la formule du solide jusqu’à l’infini.

### Q30
> [!INDICATION]
> Convertir l’accroissement d’épaisseur en masse ayant changé d’état. Le changement demandé est-il une fusion ou sa transformation inverse ?

#### Solution

Pendant $dt$, la couche qui se solidifie a pour volume $S\,dy_s$ et pour masse $\rho S\,dy_s$. La fusion de l’unité de masse absorberait l’enthalpie $h_f=h_{\mathrm{sol}\to\mathrm{liq}}(T_f)>0$. La transformation inverse, à la même température, libère la même énergie par unité de masse. L’énergie libérée est donc
$$\boxed{\delta Q_{\mathrm{lib}}=\rho S\,dy_s\,h_f.}$$
L’énergie **reçue** sous forme thermique par la matière qui change d’état est l’opposée. On n’ajoute pas de terme en $c\,dT$ pour cette transformation à $T_f$.

### Q31
> [!INDICATION]
> Orienter le flux de Fourier au voisinage immédiat de l’interface. Comparer ce qui quitte l’interface par le solide et ce qui arrive du côté liquide.

#### Solution

La température croît de $T_0$ à $T_f$ quand $y$ augmente dans le solide. Ainsi $\partial_yT>0$ et le flux de Fourier $j_Q=-\kappa\partial_yT$ est négatif. C’est bien un transfert de l’interface vers la surface froide. Du côté liquide, le gradient est nul.

La quantité qui quitte l’interface pendant $dt$ est donc $-j_Q(y_s^-,t)S\,dt$, où le signe $-$ en exposant de $y_s^-$ désigne la limite **côté solide**. Par conservation de l’énergie, cette quantité égale $\rho S\,dy_s\,h_f$. Après division par $S\,dt$,
$$\boxed{\rho h_f\frac{dy_s}{dt}=\kappa\left.\partial_y T\right|_{y_s^-}.}$$
Les deux membres sont des puissances par unité de surface, positives pour une interface en cours de solidification.

> [!PIEGE]
> Le bilan est **local à l’interface**. On ne remplace pas le gradient en $y_s^-$ par le gradient en $0$ : entre ces deux faces, la croûte elle-même se refroidit et son énergie interne varie.

### Q32
> [!INDICATION]
> Pour calculer le flux, dériver le profil par rapport à $y$ à $t$ fixé, puis évaluer à l’interface. Pour calculer sa vitesse, dériver la position de l’interface par rapport à $t$.

> [!INDICATION]
> Après substitution dans le bilan, remplacer la conductivité par son expression en fonction de la diffusivité et de la capacité thermique volumique.

#### Solution

D’après Q29, $T=T_0+(T_f-T_0)\operatorname{erf}(\eta)/\operatorname{erf}(\lambda)$. La dérivée de $\operatorname{erf}$ est $(2/\sqrt{\pi})e^{-\eta^2}$ ; le facteur $2$ compense celui du dénominateur de $\partial_y\eta$. Le gradient au front est donc
$$\left.\partial_yT\right|_{y_s^-}=\frac{(T_f-T_0)e^{-\lambda^2}}{\operatorname{erf}(\lambda)\sqrt{\pi Dt}}.$$
D’autre part, en dérivant $y_s(t)=2\lambda\sqrt{Dt}$ avec $\lambda$ constant, on trouve $dy_s/dt=\lambda\sqrt{D/t}$. Le bilan de Q31 devient, après multiplication par $\sqrt{Dt}$,
$$\rho h_f\lambda D=\frac{\kappa(T_f-T_0)e^{-\lambda^2}}{\sqrt{\pi}\operatorname{erf}(\lambda)}.$$
Puisque $\kappa=\rho c D$, il reste l’équation sans dimension
$$\boxed{\frac{e^{-\lambda^2}}{\lambda\operatorname{erf}(\lambda)}=\frac{\sqrt{\pi}\,h_f}{c(T_f-T_0)}.}$$
La disparition du temps est un contrôle du raisonnement : avec cette loi en racine du temps, le flux diffusif et la puissance libérée au front décroissent tous deux en $t^{-1/2}$.

### Q33
> [!INDICATION]
> Choisir une forme de l’équation pour laquelle on peut encadrer le zéro sans diviser par une quantité très petite près de l’origine.

#### Solution

On peut inverser l’équation de Q32 et soustraire son membre constant :
$$G(x)=x e^{x^2}\operatorname{erf}(x)-\frac{c(T_f-T_0)}{\sqrt{\pi}\,h_f}.$$
Cette fonction est continue en $0$, où elle est négative. Pour $x>0$, les trois facteurs du produit sont positifs et croissants, et le produit tend vers l’infini. Il existe donc une **unique racine positive**.

Une **dichotomie** suffit. On choisit $a=0$ et un $b>0$ assez grand pour que $G(b)>0$. Si nécessaire, on double $b$ jusqu’au changement de signe.

On calcule $G$ au milieu de $[a,b]$. Si cette valeur est négative, on remplace $a$ par le milieu. Si elle est positive, on remplace $b$. Si elle est nulle, on a terminé. Au bout de $n$ divisions, la largeur de l’encadrement initial a été divisée par $2^n$.

> [!METHODE]
> La recherche de zéro demande deux justifications différentes : le changement de signe et la continuité assurent l’existence ; la stricte croissance assure qu’on ne choisit pas entre plusieurs fronts possibles.

### Q34
> [!INDICATION]
> Commencer par l’équation sans dimension : peut-on conserver les kilojoules pour les deux énergies massiques ? Pour l’épaisseur, vérifier ensuite l’unité de temps requise par $D$.

> [!INDICATION]
> Une comparaison expérimentale exige une même date et une même grandeur sur les deux séries. Distinguer ce que prédit le calcul de ce que l’on peut effectivement lire.

#### Solution

Posons $F(x)=e^{-x^2}/(x\operatorname{erf}(x))$. Le niveau à atteindre sur le graphe de $F$ est le rapport
$$F(\lambda)=\frac{\sqrt{\pi}\,h_f}{c(T_f-T_0)}\simeq\frac{1{,}77\times400}{1\times1000}\simeq0{,}71.$$
L’enthalpie de fusion et $c(T_f-T_0)$ ont toutes deux été exprimées en $\mathrm{kJ\,kg^{-1}}$. Sur la figure 7, l’horizontale d’ordonnée $0{,}71$ coupe la courbe entre les abscisses $0{,}8$ et $0{,}9$, vers **$\lambda\simeq0{,}86$**.

Six mois représentent environ $1{,}57\times10^7\ \mathrm{s}$. Avec la diffusivité en unités SI, on trouve $Dt\simeq11\ \mathrm{m^2}$. L’épaisseur n’est pas simplement $\sqrt{Dt}$ ; le bilan à l’interface en a fixé le facteur multiplicatif :
$$\boxed{y_s(t)=2\lambda\sqrt{Dt}\simeq2\times0{,}86\times\sqrt{11}\ \mathrm{m}\simeq5{,}7\ \mathrm{m}.}$$

**Comparaison avec la figure 8.** L’épaisseur croît vers le bas sur l’axe vertical. Au voisinage de six mois, on lit environ $6\ \mathrm{m}$ pour Kilauea Iki et $5\ \mathrm{m}$ pour Makaopuhi. Pour Alae, les mesures encadrant cette date donnent environ $5{,}5\ \mathrm{m}$ vers $0{,}43$ an et $7{,}7\ \mathrm{m}$ vers $0{,}8$ an.

La valeur calculée est proche de la courbe théorique de la figure, voisine de $6\ \mathrm{m}$ à six mois, et du même ordre que les mesures. La dispersion est visible, notamment pour Makaopuhi.

## Bilan

Trois réflexes de résolution se dégagent de l’épreuve :

- **Identifier la bonne inverse.** Dans le problème de vol, trouver un antécédent de $ue^u$ ne suffit pas : il faut sélectionner celui qui correspond à l’événement demandé.
- **Calculer la grandeur utile plutôt que tout le mouvement.** Pour une période, séparer les variables à partir de l’énergie est plus direct que chercher la position à tout instant. La quadrature numérique doit ensuite respecter les bornes, le paramètre et la régularité de l’intégrande.
- **Séparer loi d’échelle et condition physique.** En diffusion, $\sqrt{Dt}$ donne une longueur caractéristique, non une épaisseur exacte. La valeur de l’épaisseur exige en plus la température à l’interface et le bilan de chaleur latente.
