# BCE B/L — Mathématiques B/L (ESSEC-HEC) 2026 · Corrigé guidé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | mistral-large-4 | high · vitesse non renseignée | non renseignée | — |
| Révision | GPT-6.3 Astra | max · standard | 12/12/2026 | [voir le diff](https://github.com/knoel99/corriges-concours/commit/d6c95b1f39d0140f60256f056cb9406171a8f7a2#diff-a857240b220ece60607d8ca66780c899c97c02fcd2e99e5da695c79e3335646a) |
| Révision | Claude Fable 5.2 | max · standard | 20/12/2026 | [voir le diff](https://github.com/knoel99/corriges-concours/commit/2184dd5e04c3b44a5b826edf4fa156b45ebce17e#diff-a857240b220ece60607d8ca66780c899c97c02fcd2e99e5da695c79e3335646a) |

## Présentation du sujet

Épreuve de Mathématiques B/L (programme ENS B/L) du concours BCE, filière B/L, session 2026 : mardi 28 avril 2026, de 8 h à 12 h (4 h), **sans calculatrice ni aucun document** (code sujet 284). L'énoncé comporte **un exercice et un problème**, soit 25 questions au total.

- **Exercice (Q1 à Q10)** — probabilités. On part de $X \sim \mathcal{N}(0,1)$ et $Y = X^2 + 1$ : fonction de répartition de $Y$ (Q3–Q4), densité (Q5), puis quatre intégrales généralisées « gaussiennes » (Q6, Q7, Q9, Q10) et l'espérance de $Y$ (Q8). La densité sert en Q6 et l'espérance en Q9.
- **Problème (Q1 à Q15, quatre parties)** — algèbre linéaire dans $\mathbb{R}^3$ autour du produit vectoriel. Partie I : propriétés de $\wedge$ et double produit vectoriel. Partie II : pour $u$ unitaire, $f(x) = u \wedge x$ et la projection $p(x) = x - \langle u,x\rangle u$ ; matrice, rang, puissances de $M$, spectre. Partie III : formule de Taylor avec reste intégral et série entière de cosinus. Partie IV : $g = \mathrm{id} + \sin(1) f + (1-\cos(1)) f^2 = \exp(f)$ s'identifie à une rotation d'axe $\mathrm{Vect}(u)$ et d'angle 1.

**Notions du programme mobilisées** — Loi normale centrée réduite, fonction de répartition, variables à densité, intégrales généralisées, changements de variable et espérance. En algèbre, on utilise le produit scalaire, la linéarité, le noyau, le rang, les matrices, les projections orthogonales et la diagonalisation. L'analyse fait intervenir l'intégration par parties et les séries numériques.

Le sujet définit le produit vectoriel et l'exponentielle de la matrice $M$. Il fait démontrer la formule de Taylor avec reste intégral et le développement en série du cosinus.

**Difficulté et gestion du temps** : l'exercice est très progressif (les Q1–Q5 sont des questions de cours/calcul direct) ; le cœur du sujet est la Partie II du problème (Q6–Q9), qui demande de bien manier la formule du double produit vectoriel. La Partie III est une démonstration par récurrence (Q10(a)) puis des applications directes. Compter environ 1 h 15 pour l'exercice et 2 h 30 pour le problème ; **ne pas laisser passer** les questions rapides : Q1–Q5 de l'exercice, Q1–Q4 de la Partie I, Q6–Q8 du problème (calculs posés), Q12–Q15 (lecture de formules).

**Rappel de cours — probabilités.** Densité de $\mathcal{N}(0,1)$ : $\varphi(x) = \frac{1}{\sqrt{2\pi}} e^{-x^2/2}$, paire, d'intégrale 1 sur $\mathbb{R}$ ; $\Phi(-x) = 1 - \Phi(x)$, $\Phi(0) = \frac12$. Pour $Y = g(X)$, $F_Y(y) = P(g(X) \leqslant y)$. Dans cet exercice, l'événement se traduit par un intervalle pour $X$ lorsque $y>1$.

On cherche une densité en dérivant $F_Y$ sur les intervalles où elle est de classe $C^1$. Il faut vérifier la continuité de $F_Y$ aux points de raccord et retrouver $F_Y$ en intégrant la densité proposée.

Changement de variable dans une intégrale impropre : on l'effectue entre bornes finies, puis on passe à la limite. Ici, on posera $y = t^2$ (Q7, Q10) et $y = 2t^2+1$ (Q10). Intégrale de Gauss : $\int_{-\infty}^{+\infty} e^{-t^2/2}\,\mathrm{d}t = \sqrt{2\pi}$ et $\int_0^{+\infty} e^{-t^2}\,\mathrm{d}t = \frac{\sqrt{\pi}}{2}$.

Si $\int_{\mathbb R}|y|f_Y(y)\,\mathrm{d}y$ est finie, alors $Y$ admet une espérance et $E[Y] = \int_{\mathbb R} y f_Y(y)\,\mathrm{d}y$.

## Exercice

### Q1
> [!INDICATION]
> C'est une question de cours : écrire la densité usuelle de la loi $\mathcal{N}(0,1)$.

> [!INDICATION]
> Pour l'allure du graphe : parité de la densité, signe, variations, limites en $\pm\infty$, points d'inflexion (signe de la dérivée seconde).

#### Solution
La loi normale centrée réduite admet pour densité :

$$\boxed{f(x) = \frac{1}{\sqrt{2\pi}}\, e^{-x^2/2} \quad \text{pour tout } x \in \mathbb{R}}$$

Sa courbe représentative est la courbe « en cloche » usuelle : $f$ est paire (symétrie par rapport à l'axe des ordonnées), strictement positive, maximale en $x = 0$ avec $f(0) = \frac{1}{\sqrt{2\pi}} \approx 0{,}399$ ; $f''(x) = \frac{1}{\sqrt{2\pi}}(x^2-1)e^{-x^2/2}$ change de signe en $x = \pm 1$ (points d'inflexion) ; $\lim_{x\to\pm\infty} f(x) = 0$.

Comme $f'(x)=-xf(x)$, la courbe monte jusqu'en $0$ puis redescend. Les ordonnées du croquis sont arrondies.

```text
                       f(x)
                         ↑
0,399                 .──●──.
                     .´  │  `.
                    /    │    \
0,242              ●     │     ●
                  /      │      \
                 /       │       \
               .´        │        `.
0,054        ●´          │          `●
      ··───´             │             `───··
    0 ─┬─────┬─────┬─────┼─────┬─────┬─────┬─→ x
      -3    -2    -1     0     1     2     3
```

> [!METHODE]
> Pour tracer une densité usuelle sans calculatrice : parité, maximum, limites, points d'inflexion, et l'aire totale vaut 1.

### Q2
> [!INDICATION]
> Utiliser la parité de la densité $f$ de $X$ et le changement de variable $t \mapsto -t$ dans la définition de $\Phi$.

> [!INDICATION]
> Quelle valeur particulière obtient-on en prenant $x = 0$ ?

#### Solution
La densité $f$ est paire. Par le changement de variable $t \mapsto -t$, pour tout $x \in \mathbb{R}$ :

$$\Phi(-x) = \int_{-\infty}^{-x} f(t)\,\mathrm{d}t = \int_{x}^{+\infty} f(t)\,\mathrm{d}t = 1 - \Phi(x)$$

On retient cette relation de symétrie. En $x = 0$, elle donne $\Phi(0) = 1 - \Phi(0)$, d'où la seconde valeur :

$$\boxed{\Phi(-x) = 1 - \Phi(x)}$$

$$\boxed{\Phi(0) = \frac{1}{2}}$$

Le graphe de $\Phi$ a donc pour centre de symétrie le point $\bigl(0,\tfrac12\bigr)$.

### Q3
> [!INDICATION]
> Revenir à la définition $F_Y(y) = P(X^2 + 1 \leqslant y)$ et discuter selon le signe de $y - 1$. Que vaut $P(X = 0)$ ?

> [!INDICATION]
> Ne pas oublier le cas limite $y = 1$ : l'événement devient $\{X^2 \leqslant 0\}$.

#### Solution
$F_Y(y) = P(X^2 \leqslant y - 1)$. Si $y < 1$, l'événement est vide ; si $y = 1$, c'est $\{X = 0\}$, de probabilité nulle car $X$ est à densité. Donc :

$$\boxed{\forall y \leqslant 1,\quad F_Y(y) = 0}$$

### Q4
> [!INDICATION]
> Pour $y > 1$, écrire $\{X^2 \leqslant y-1\}$ comme un intervalle $[a,b]$ pour $X$, puis utiliser la propriété de symétrie de $\Phi$ (Q2).

> [!INDICATION]
> Le résultat doit ne faire intervenir que $\Phi(\sqrt{y-1})$ : éliminer $\Phi(-\sqrt{y-1})$ grâce à Q2.

#### Solution
Pour $y > 1$ : $\{X^2 \leqslant y-1\} = \{-\sqrt{y-1} \leqslant X \leqslant \sqrt{y-1}\}$, donc :

$$F_Y(y) = \Phi(\sqrt{y-1}) - \Phi(-\sqrt{y-1}) = 2\,\Phi(\sqrt{y-1}) - 1$$

$$\boxed{\forall y > 1,\quad F_Y(y) = 2\,\Phi\bigl(\sqrt{y-1}\bigr) - 1}$$

### Q5
> [!INDICATION]
> Vérifier la continuité de $F_Y$ en $1$. Dériver l'expression de Q4 pour $y>1$, puis intégrer cette dérivée entre $a$ et $y$ avec $1<a<y$. Que se passe-t-il quand $a$ tend vers $1$ ?

#### Solution
En $y = 1$, $F_Y(1) = 0 = 2\Phi(0) - 1$ : $F_Y$ est continue sur $\mathbb{R}$, $C^1$ sur $]-\infty,1[$ et $]1,+\infty[$. Pour $y > 1$, avec $\varphi = \Phi'$ :

$$f_Y(y) = F_Y'(y) = 2\varphi(\sqrt{y-1}) \cdot \frac{1}{2\sqrt{y-1}}$$

$$\boxed{f_Y(y) = \frac{1}{\sqrt{2\pi}\,\sqrt{y-1}}\, e^{-(y-1)/2}\ \text{ si } y > 1}$$

$$\boxed{f_Y(y) = 0\ \text{ si } y \leqslant 1}$$

Pour $1<a<y$, on a $\int_a^y f_Y(t)\,\mathrm{d}t=F_Y(y)-F_Y(a)$. Quand $a$ tend vers $1$ par valeurs supérieures, $F_Y(a)$ tend vers $0$.

Ainsi $F_Y(y)=\int_{-\infty}^y f_Y(t)\,\mathrm{d}t$, égalité également vraie pour $y\leqslant 1$. Cela prouve que $Y$ est à densité. On a choisi $f_Y(1)=0$ sans avoir à dériver $F_Y$ en $1$.

> [!PIEGE]
> Ne pas oublier le facteur de dérivation $\frac{1}{2\sqrt{y-1}}$ : la dérivée de $\Phi(\sqrt{y-1})$ fait intervenir la dérivée de la racine carrée.

### Q6
> [!INDICATION]
> Comparer l'intégrande à $f_Y(y)$ pour $y>1$. Quelle est la masse totale de cette densité sur $]1,+\infty[$ ?

#### Solution
Pour $y > 1$, $\frac{e^{-(y-1)/2}}{\sqrt{y-1}} = \sqrt{2\pi}\, f_Y(y)$. Or $f_Y$ est une densité, nulle sur $]-\infty,1]$. Son intégrale sur $]1,+\infty[$ converge donc et vaut $1$. L'intégrale demandée est ainsi convergente et :

$$\boxed{\int_1^{+\infty} \frac{e^{-(y-1)/2}}{\sqrt{y-1}}\,\mathrm{d}y = \sqrt{2\pi}\int_1^{+\infty} f_Y(y)\,\mathrm{d}y = \sqrt{2\pi}}$$

### Q7
> [!INDICATION]
> Poser $y=t^2$ pour faire disparaître la racine au dénominateur, puis se ramener à la densité de Q1.

> [!INDICATION]
> Pour vérifier la convergence aux deux bornes, majorer séparément l'intégrande sur $]0,1]$ et sur $[1,+\infty[$.

#### Solution
Pour $0 < y \leqslant 1$, l'intégrande est majoré par $1/\sqrt y$, intégrable en $0$. Pour $y\geqslant 1$, il est majoré par $e^{-y}$, intégrable en $+\infty$.

Avec $y = t^2$ pour $t>0$ ($\frac{\mathrm{d}y}{\sqrt{y}} = 2\,\mathrm{d}t$) :

$$\int_0^{+\infty} \frac{e^{-y}}{\sqrt{y}}\,\mathrm{d}y = 2\int_0^{+\infty} e^{-t^2}\,\mathrm{d}t$$

Avec $x=\sqrt{2}\,t$, la parité et la normalisation de la densité de Q1 donnent

$$
\begin{aligned}
\int_0^{+\infty}e^{-t^2}\,\mathrm{d}t
&=\frac{1}{\sqrt{2}}\int_0^{+\infty}e^{-x^2/2}\,\mathrm{d}x\\
&=\frac{\sqrt{\pi}}{2}.
\end{aligned}
$$

$$\boxed{\int_0^{+\infty} \frac{e^{-y}}{\sqrt{y}}\,\mathrm{d}y = \sqrt{\pi}}$$

### Q8
> [!INDICATION]
> Linéarité de l'espérance : $E[Y] = E[X^2] + 1$. Exprimer $E[X^2]$ avec la variance et l'espérance de $X \sim \mathcal{N}(0,1)$.

> [!INDICATION]
> Justifier l'existence de $E[Y]$ : $X$ admet un moment d'ordre 2, et $Y = X^2 + 1 \geqslant 1$.

#### Solution
$X$ admet un moment d'ordre 2, donc $X^2$ admet une espérance : $E[X^2] = \mathrm{Var}(X) + (E[X])^2 = 1 + 0 = 1$. Par linéarité, $Y = X^2 + 1$ admet une espérance et $E[Y] = E[X^2] + 1$ :

$$\boxed{E[Y] = 2}$$

### Q9
> [!INDICATION]
> Écrire $E[Y] = \int_1^{+\infty} y f_Y(y)\,\mathrm{d}y$ (définition de l'espérance d'une variable à densité), puis couper $y = (y-1) + 1$ et utiliser Q6 ($\int f_Y = 1$) et Q8 ($E[Y] = 2$).

#### Solution
D'après Q8, $Y$ admet une espérance. Comme $f_Y$ est nulle sur $]-\infty,1]$, elle s'écrit $E[Y] = \int_1^{+\infty} y f_Y(y)\,\mathrm{d}y$, intégrale convergente. En écrivant $y = (y-1) + 1$ :

$$\int_1^{+\infty} (y-1) f_Y(y)\,\mathrm{d}y = E[Y] - \int_1^{+\infty} f_Y(y)\,\mathrm{d}y = 2 - 1 = 1$$

La convergence découle de $0\leqslant (y-1)f_Y(y)\leqslant yf_Y(y)$ pour $y>1$ et de Q8. D'après Q5, pour $y>1$,

$$\sqrt{2\pi}\,(y-1)f_Y(y)=\sqrt{y-1}\,e^{-(y-1)/2}.$$

En intégrant, on trouve

$$\boxed{\int_1^{+\infty} \sqrt{y-1}\,e^{-(y-1)/2}\,\mathrm{d}y = \sqrt{2\pi}}$$

> [!METHODE]
> Pour évaluer une intégrale « en déduire » de l'espérance : c'est l'intégrale de $(y-1) f_Y$ (ou de $y f_Y$) qu'on connaît ; revenir à la densité évite tout calcul direct.

### Q10
> [!INDICATION]
> Dans l'intégrale de Q9 (écrite avec $\sqrt{y-1}$ au numérateur), poser $y = 2t^2 + 1$ pour obtenir $\int_0^{+\infty} t^2 e^{-t^2}\,\mathrm{d}t$. Dans l'intégrale de Q10, poser $y = t^2$.

> [!INDICATION]
> Vérifier la cohérence : le changement de variable doit faire apparaître la même intégrale $\int t^2 e^{-t^2}$ des deux côtés, à une constante multiplicative près.

#### Solution
Dans l'intégrale de Q9, avec $y = 2t^2 + 1$ ($\mathrm{d}y = 4t\,\mathrm{d}t$, $\sqrt{y-1} = \sqrt{2}\,t$) :

$$\sqrt{2\pi} = 4\sqrt{2}\int_0^{+\infty} t^2 e^{-t^2}\,\mathrm{d}t$$

d'où

$$\int_0^{+\infty} t^2 e^{-t^2}\,\mathrm{d}t = \frac{\sqrt{\pi}}{4}$$

Avec $y = t^2$ dans Q10 ($\mathrm{d}y = 2t\,\mathrm{d}t$) :

$$\int_0^{+\infty} \sqrt{y}\, e^{-y}\,\mathrm{d}y = 2\int_0^{+\infty} t^2 e^{-t^2}\,\mathrm{d}t$$

Les deux changements de variable se font pour $t>0$ entre bornes finies, puis par passage aux limites. La convergence de l'intégrale de Q9 entraîne donc celle de l'intégrale demandée.

$$\boxed{\int_0^{+\infty} \sqrt{y}\, e^{-y}\,\mathrm{d}y = \frac{\sqrt{\pi}}{2}}$$

#### Compléments de cours — Exercice (probabilités)

**Fonction de répartition d'une transformée.** Si $X$ est une variable aléatoire et $Y = g(X)$, alors $F_Y(y) = P(g(X) \leqslant y)$ : on ramène toujours à un événement portant sur $X$. Ici $g(x) = x^2 + 1$ n'est pas injective, mais l'événement $\{x^2 \leqslant y-1\}$ se lit directement comme l'intervalle $[-\sqrt{y-1}, \sqrt{y-1}]$ pour $y > 1$.

**Densité d'une variable transformée.** Dans cet exercice, $F_Y$ est continue partout mais n'est pas dérivable en $1$. L'intégration de $F_Y'$ sur $]1,y]$ est donc impropre en $1$ (Q5). Attention aux facteurs de dérivation : ici $\frac{\mathrm{d}}{\mathrm{d}y}\Phi(\sqrt{y-1}) = \varphi(\sqrt{y-1}) \cdot \frac{1}{2\sqrt{y-1}}$.

**Intégrales de Gauss généralisées.** Les deux intégrales de référence sont $\int_{-\infty}^{+\infty} e^{-t^2/2}\,\mathrm{d}t = \sqrt{2\pi}$ et $\int_0^{+\infty} e^{-t^2}\,\mathrm{d}t = \frac{\sqrt{\pi}}{2}$. Le changement de variable $y = t^2$ ramène l'intégrale de Q7 à la seconde. Celles de Q6 et Q9 se lisent sur la densité de $Y$ (masse totale, espérance), et celle de Q10 se déduit de Q9 par $y = 2t^2+1$ puis $y = t^2$.

**Espérance d'une variable à densité.** Pour $Y$ de densité $f_Y$, $E[Y] = \int_{\mathbb{R}} y f_Y(y)\,\mathrm{d}y$ dès que l'intégrale converge absolument : c'est la définition. Ici, plutôt que de calculer cette intégrale, on utilise la linéarité $E[Y] = E[X^2] + 1$ avec $E[X^2] = \mathrm{Var}(X) + (E[X])^2 = 1$ ; l'égalité des deux expressions de $E[Y]$ sert ensuite à « en déduire » les intégrales de Q9 et Q10.

## Problème

**Définition du sujet — produit vectoriel.** Dans $\mathbb{R}^3$ muni du produit scalaire usuel, $x \wedge y = (x_2 y_3 - x_3 y_2,\ x_3 y_1 - x_1 y_3,\ x_1 y_2 - x_2 y_1)$.

## Partie I — Propriétés algébriques du produit vectoriel

Cette partie établit, par le calcul composante par composante, toutes les propriétés de $\wedge$ qui serviront ensuite : antisymétrie, bilinéarité, orthogonalité, et la formule du double produit vectoriel (Q5), qui est le nerf de la Partie II.

### Q1
> [!INDICATION]
> Appliquer la définition de $\wedge$ composante par composante aux vecteurs de la base canonique.

#### Solution
**a)** Chaque composante de $\varepsilon_i \wedge \varepsilon_i$ vaut $ab - ba = 0$ :

$$\varepsilon_1 \wedge \varepsilon_1 = \varepsilon_2 \wedge \varepsilon_2 = \varepsilon_3 \wedge \varepsilon_3 = (0,0,0)$$

**b)** Par la formule :

$$\varepsilon_1 \wedge \varepsilon_2 = (0,0,1) = \varepsilon_3$$

$$\varepsilon_2 \wedge \varepsilon_3 = (1,0,0) = \varepsilon_1$$

$$\varepsilon_3 \wedge \varepsilon_1 = (0,1,0) = \varepsilon_2$$

$$\varepsilon_1 \wedge \varepsilon_3 = (0,-1,0) = -\varepsilon_2$$

### Q2
> [!INDICATION]
> Calcul direct avec la définition, deux fois : d'abord $u \wedge v$ puis son produit vectoriel avec $w$ ; puis $v \wedge w$ et $u \wedge (v \wedge w)$. Comparer.

> [!INDICATION]
> Comparer explicitement les deux vecteurs obtenus. Un seul exemple où ils diffèrent suffit à écarter l'associativité, alors qu'un exemple où ils coïncident ne prouverait rien.

#### Solution
**a)** $u \wedge v = (0\times0 - 2\times1,\ 2\times2 - 1\times0,\ 1\times1 - 0\times2) = (-2, 4, 1)$, puis :

$$(u \wedge v) \wedge w = (4\times1 - 1\times1,\ 1\times1 - (-2)\times1,\ (-2)\times1 - 4\times1) = (3, 3, -6)$$

**b)** $v \wedge w = (1, -2, 1)$, donc $u \wedge (v \wedge w) = (4, 1, -2) \neq (3,3,-6)$ :

$$\boxed{u \wedge (v \wedge w) \neq (u \wedge v) \wedge w \ \text{ : le produit vectoriel n'est pas associatif}}$$

### Q3
> [!INDICATION]
> Développer chaque composante. Pour (f), développer le produit scalaire $\langle x, x \wedge y\rangle$ et constater les compensations deux à deux ; même question avec $y$.

#### Solution
**a)** $x \wedge x = (0,0,0)$ (composantes $x_j x_k - x_k x_j$).

**b)** En échangeant $x$ et $y$, chaque différence $x_jy_k-x_ky_j$ change de signe. Ainsi $x \wedge y = -\,y \wedge x$.

**c)** En factorisant $\lambda$ dans chaque composante, on obtient $(\lambda x) \wedge y = \lambda\, (x \wedge y)$. Par antisymétrie, $x\wedge(\lambda y)=-(\lambda y)\wedge x=\lambda(x\wedge y)$.

**d)** Pour toute permutation circulaire $(i,j,k)$ de $(1,2,3)$, on a

$$
\begin{aligned}
\bigl(x\wedge(y+z)\bigr)_i
&=x_j(y_k+z_k)-x_k(y_j+z_j)\\
&=(x_jy_k-x_ky_j)+(x_jz_k-x_kz_j).
\end{aligned}
$$

On obtient donc $x \wedge (y+z) = x \wedge y + x \wedge z$.

**e)** Par (b) et (d), $(x+y)\wedge z=-z\wedge(x+y)=x\wedge z+y\wedge z$.

**f)** $\langle x, x \wedge y\rangle = x_1(x_2y_3 - x_3y_2) + x_2(x_3y_1 - x_1y_3) + x_3(x_1y_2 - x_2y_1) = 0$ (compensations deux à deux), et de même $\langle y, x \wedge y\rangle = 0$ : **$x$ et $y$ sont tous deux orthogonaux à $x \wedge y$**.

> [!METHODE]
> Bilan de Q3 : $\wedge$ est bilinéaire et antisymétrique, et $x \wedge y \in (\mathrm{Vect}(x,y))^\perp$. Ces trois faits servent dans tout le problème.

### Q4
> [!INDICATION]
> L'application $x \mapsto x \wedge w$ est linéaire (Q3) : son noyau est un sous-espace vectoriel. Résoudre $x \wedge w = 0$ composante par composante. Pour (b), choisir un indice $i$ tel que $a_i\neq 0$, puis exprimer les autres composantes de $x$ en fonction de $x_i$.

#### Solution
**a)** $E = \ker(x \mapsto x \wedge w)$ est un sous-espace vectoriel. Avec $w = (1,1,1)$, $x \wedge w = (x_2 - x_3, x_3 - x_1, x_1 - x_2) = 0 \iff x_1 = x_2 = x_3$ :

$$\boxed{E = \mathrm{Vect}\bigl((1,1,1)\bigr), \text{ de base } \bigl((1,1,1)\bigr)}$$

**b)** $F = \ker(x \mapsto x \wedge a)$ est un sous-espace vectoriel. Si $a_1 \neq 0$ et $x \wedge a = 0$, les composantes 2 et 3 donnent $x_3 = \frac{a_3}{a_1}x_1$ et $x_2 = \frac{a_2}{a_1}x_1$, donc $x = \frac{x_1}{a_1}a$ ; les autres cas se mènent de même. Réciproquement, si $x=\lambda a$, alors $x\wedge a=\lambda(a\wedge a)=0$ d'après Q3. On a donc les deux inclusions.

$$\boxed{F = \mathrm{Vect}(a), \text{ de base } (a)}$$

> [!METHODE]
> Résultat-clé (Q4(b)) : pour $a \neq 0$, $x \wedge a = 0 \iff x$ et $a$ sont colinéaires.

### Q5
> [!INDICATION]
> Calculer la première composante de $x \wedge (y \wedge z)$ et celle de $\langle x,z\rangle y - \langle x,y\rangle z$ ; conclure, et faire de même (ou invoquer une permutation circulaire des coordonnées) pour les deux autres. Pour la seconde formule, utiliser l'antisymétrie (Q3(b)) pour ramener $(x \wedge y) \wedge z$ à un double produit vectoriel de la forme déjà calculée.

#### Solution
La première composante de $x \wedge (y \wedge z)$ vaut $x_2(y_1z_2 - y_2z_1) - x_3(y_3z_1 - y_1z_3)$, celle du membre de droite $(x_1z_1 + x_2z_2 + x_3z_3)y_1 - (x_1y_1 + x_2y_2 + x_3y_3)z_1$ ; après développement, elles coïncident (les termes en $x_1y_1z_1$ se simplifient). Idem pour les autres composantes :

$$\boxed{x \wedge (y \wedge z) = \langle x, z\rangle\, y - \langle x, y\rangle\, z}$$

Puis $(x \wedge y) \wedge z = -z \wedge (x \wedge y) = -(\langle z,y\rangle x - \langle z,x\rangle y)$ :

$$\boxed{(x \wedge y) \wedge z = \langle x, z\rangle\, y - \langle y, z\rangle\, x}$$

> [!PIEGE]
> « bac-cab » : $x \wedge (y \wedge z) = \langle x,z\rangle y - \langle x,y\rangle z$. L'ordre des termes du membre de droite est contre-intuitif. Le vecteur $y$ y est multiplié par $\langle x,z\rangle$. Le vecteur $z$, précédé du signe moins, l'est par $\langle x,y\rangle$.

#### Compléments de cours — Partie I (produit vectoriel)

**Définition et premières propriétés.** $x \wedge y = (x_2y_3 - x_3y_2,\ x_3y_1 - x_1y_3,\ x_1y_2 - x_2y_1)$. L'application $(x,y) \mapsto x \wedge y$ est bilinéaire et antisymétrique ; en particulier $x \wedge x = 0$ et $x \wedge y = -y \wedge x$. Le vecteur $x \wedge y$ est orthogonal à $x$ et à $y$ (Q3(f)), donc colinéaire à tout vecteur orthogonal au plan $\mathrm{Vect}(x,y)$ lorsque $x$ et $y$ sont non colinéaires.

**Double produit vectoriel.** $x \wedge (y \wedge z) = \langle x,z\rangle y - \langle x,y\rangle z$ (formule « bac-cab ») et $(x \wedge y) \wedge z = \langle x,z\rangle y - \langle y,z\rangle x$. Conséquence : $x \wedge (y \wedge z)$ est dans le sous-espace $\mathrm{Vect}(y,z)$ — le produit vectoriel n'est pas associatif (Q2).

## Partie II — L'endomorphisme $f : x \mapsto u \wedge x$ et la projection $p$

Dans la suite, $u=(p,q,r)$ est un vecteur unitaire. La lettre $p$ désigne aussi la projection à partir de Q7.

**Rappel de cours.** Matrice d'un endomorphisme dans une base : les colonnes sont les coordonnées des images des vecteurs de la base. Théorème du rang : $\dim E = \dim\ker f + \mathrm{rg}(f)$. Un endomorphisme $p$ est une projection si $p \circ p = p$ ; on a alors $\mathrm{Im}(p) = \ker(p - \mathrm{id})$ et $E = \ker p \oplus \mathrm{Im}(p)$. La projection est orthogonale si $\ker p \perp \mathrm{Im}(p)$. Pour une matrice colonne $u$, $(u\,u^T)x = \langle u, x\rangle u$.

Cette partie est le cœur du sujet : on étudie $f(x) = u \wedge x$ ($u$ unitaire) et la projection $p$ sur $u^\perp$, on exprime la matrice $M$ de $f$ et toutes ses puissances grâce à la relation $M^2 = -P$.

### Q6
> [!INDICATION]
> (a) Utiliser la bilinéarité de $\wedge$ (Q3). (b) Que vaut $x \wedge x$ ? (c) Le noyau de $f$ a été caractérisé en Q4(b) ; conclure avec le théorème du rang. (d) Les colonnes de la matrice de $f$ sont les $f(\varepsilon_j) = u \wedge \varepsilon_j$. (e) Que vaut $M u$ ?

#### Solution
**a)** $f(\lambda x + \mu y) = u \wedge (\lambda x + \mu y) = \lambda f(x) + \mu f(y)$ : **$f$ est un endomorphisme**.

**b)** $f(u) = u \wedge u = 0$ : $0$ est valeur propre et $u \in E_0(f)$. Par Q4(b), $\ker f = \mathrm{Vect}(u)$, donc :

$$\boxed{E_0(f) = \mathrm{Vect}(u), \text{ de base } (u)}$$

**c)** $\dim\ker f = 1$, donc $\mathrm{rg}(f) = 3 - 1$ :

$$\boxed{\mathrm{rg}(f) = 2}$$

(et $\mathrm{Im}(f) = u^\perp$, car $u \wedge x \perp u$ d'après Q3(f) et les dimensions coïncident).

**d)** $u \wedge \varepsilon_1 = (0, r, -q)$, $u \wedge \varepsilon_2 = (-r, 0, p)$, $u \wedge \varepsilon_3 = (q, -p, 0)$ :

$$\boxed{M = \begin{pmatrix} 0 & -r & q \\ r & 0 & -p \\ -q & p & 0 \end{pmatrix}}$$

**e)** $M u = 0$ avec $u \neq 0$ : **$M$ n'est pas inversible**.

### Q7
> [!INDICATION]
> (a) $p$ est une combinaison d'applications linéaires. (b) Utiliser $\|u\| = 1$. (c) Calculer $\langle u, p(x)\rangle$ pour montrer $p \circ p = p$. (d) et (e) double inclusion. (f) $p(x) = 0$ se réécrit $x = \langle u,x\rangle u$. (g) Comparer $\ker p$ et $\mathrm{Im}(p)$ à l'aide de (e) et (f).

#### Solution
**a)** La linéarité de $x\mapsto\langle u,x\rangle$ entraîne celle de $x\mapsto\langle u,x\rangle u$. Par différence avec l'identité, $p \in \mathcal{L}(\mathbb{R}^3)$.

**b)** $p(u) = u - \|u\|^2 u = 0$.

**c)** $\langle u, p(x)\rangle = \langle u,x\rangle - \langle u,x\rangle\|u\|^2 = 0$, donc $p(p(x)) = p(x)$ : **$p$ est une projection**.

**d)** $y = p(x) \Rightarrow p(y) = y$ ; réciproquement $p(y) = y \Rightarrow y \in \mathrm{Im}(p)$ :

$$\mathrm{Im}(p) = \ker(p - \mathrm{id}_{\mathbb{R}^3})$$

**e)** $y = p(x) \Rightarrow \langle y, u\rangle = 0$ ; réciproquement $\langle y,u\rangle = 0 \Rightarrow p(y) = y$ :

$$\boxed{\mathrm{Im}(p) = u^\perp = (\mathrm{Vect}(u))^\perp}$$

**f)** $p(x) = 0 \iff x = \langle u,x\rangle u \iff x \in \mathrm{Vect}(u)$ : $\ker(p) = \mathrm{Vect}(u)$, de base $(u)$.

**g)** $\mathrm{Im}(p) = (\ker p)^\perp$ : **$p$ est la projection orthogonale sur $u^\perp$**.

### Q8
> [!INDICATION]
> (a) Utiliser l'écriture matricielle du produit scalaire. (b) Appliquer Q5 à $u\wedge(u\wedge x)$ et utiliser $\|u\|=1$.
>
> (c) Calculer $MP$ à l'aide de $Mu=0$, puis utiliser le fait que $P$ est une projection. (d) Séparer les exposants pairs et impairs.

#### Solution
**a)** Avec $u$ matrice-colonne $(p,q,r)^T$ :

$$\boxed{P = I_3 - u\,u^T = \begin{pmatrix} 1-p^2 & -pq & -pr \\ -pq & 1-q^2 & -qr \\ -pr & -qr & 1-r^2 \end{pmatrix}}$$

**b)** $f^2(x) = u \wedge (u \wedge x) = \langle u,x\rangle u - \langle u,u\rangle x = \langle u,x\rangle u - x = -p(x)$, donc :

$$\boxed{M^2 = -P}$$

**c)** $M^3 = M M^2 = -M P = -M$ (car $M u = 0$ donc $MP = M$) ; $M^4 = (M^2)^2 = P^2 = P = -M^2$ :

$$\boxed{M^3 = -M}$$

$$\boxed{M^4 = -M^2}$$

**d)** Pour $n=0$, les deux égalités sont immédiates. Pour $n\geqslant 1$, $P^n=P$ car $P^2=P$. On obtient donc $M^{2n+1}=M(-P)^n=(-1)^nMP=(-1)^nM$ par (c). En multipliant par $M$, on obtient la puissance paire suivante.

$$\boxed{\forall n \in \mathbb{N},\quad M^{2n+1} = (-1)^n M}$$

$$\boxed{\forall n \in \mathbb{N},\quad M^{2n+2} = (-1)^n M^2}$$

> [!METHODE]
> Relation-clé de toute la Partie II : $M^2 = -P$. Toutes les puissances de $M$ s'en déduisent. Sur $u^\perp$, $f^2$ agit comme l'opposé de l'identité, tandis que $f$ s'annule sur $\mathrm{Vect}(u)$.

### Q9
> [!INDICATION]
> (a) $P$ est la matrice d'une projection : tester $P$ sur $u$ et sur les vecteurs de $u^\perp$ ; conclure avec la décomposition $\mathbb{R}^3 = \mathrm{Vect}(u) \oplus u^\perp$. (b) Si $Mx=\lambda x$ pour un vecteur non nul, calculer $\langle x,Mx\rangle$ à l'aide de Q3(f). Comparer ensuite la dimension du sous-espace propre à celle de $\mathbb R^3$.

#### Solution
**a)** $Pu = 0$ et $Px = x$ pour $x \in u^\perp$ : $0$ et $1$ sont valeurs propres.

Il n'y en a pas d'autre. Soit $x \neq 0$ tel que $Px = \lambda x$. Comme $P^2 = P$, on a $\lambda^2 x = \lambda x$, donc $\lambda \in \{0,1\}$.

Ainsi $\mathrm{sp}_{\mathbb{R}}(P) = \{0,1\}$ avec $E_0 = \mathrm{Vect}(u)$, $E_1 = u^\perp$. Comme $\mathbb{R}^3 = E_0 \oplus E_1$, **$P$ est diagonalisable sur $\mathbb{R}$** (oui).

**b)** Soit $x \neq 0$ un vecteur propre réel de $M$, associé à $\lambda$. Alors $\lambda\|x\|^2 = \langle x, Mx\rangle = \langle x, u \wedge x\rangle = 0$ d'après Q3(f), donc $\lambda = 0$. C'est aussi ce que donne l'antisymétrie de $M$, puisque $x^T M x = -x^T M x$. Avec $Mu = 0$ :

$$\boxed{\mathrm{sp}_{\mathbb{R}}(M) = \{0\}}$$

**$M$ n'est pas diagonalisable sur $\mathbb{R}$** : son seul sous-espace propre réel, $\ker f = \mathrm{Vect}(u)$, est de dimension $1 < 3$. Autre rédaction : diagonalisable avec la seule valeur propre $0$, elle serait semblable à $0_3$, donc nulle, ce que contredit $\mathrm{rg}(M) = 2$.

> [!PIEGE]
> Avoir une valeur propre réelle ne garantit pas l'existence d'une base de vecteurs propres. Ici tous les vecteurs propres réels appartiennent à la même droite.

#### Compléments de cours — Partie II (endomorphismes, rang, projections)

**Matrice d'un endomorphisme.** Dans une base $B = (e_1, e_2, e_3)$, la $j$-ième colonne de la matrice de $f$ est le vecteur des coordonnées de $f(e_j)$. Ici $f(\varepsilon_j) = u \wedge \varepsilon_j$ donne directement $M$, antisymétrique.

**Rang et noyau.** Théorème du rang : $\dim E = \dim\ker f + \mathrm{rg} f$. Ici $\ker f = \{x : u \wedge x = 0\} = \mathrm{Vect}(u)$ (Q4(b)), de dimension 1, donc rang 2. De plus $\mathrm{Im}(f) \subset u^\perp$ (Q3(f)) et $\dim u^\perp = 2$ : égalité.

**Projections.** Un endomorphisme $p$ est une projection si $p \circ p = p$ ; on a alors $E = \ker p \oplus \mathrm{Im}(p)$ et $\mathrm{Im}(p) = \ker(p - \mathrm{id})$. La projection est dite orthogonale lorsque $\ker p \perp \mathrm{Im}(p)$. Ici $p(x) = x - \langle u,x\rangle u$ a pour matrice $P = I_3 - u\,u^T$, symétrique, de noyau $\mathrm{Vect}(u)$ et d'image $u^\perp$ : c'est la projection orthogonale sur $u^\perp$. Son spectre est $\{0, 1\}$ et elle est diagonalisable grâce à la somme directe des deux sous-espaces propres.

**Matrice antisymétrique.** Si $M^T = -M$, alors pour tout $x$, $\langle x, Mx\rangle = 0$ ; les valeurs propres réelles sont nulles. Ici, $0$ est la seule valeur propre réelle de $M$ et son sous-espace propre est de dimension $1$. Ainsi $M$ n'est pas diagonalisable sur $\mathbb R$.

**Puissances de $M$.** La formule du double produit vectoriel donne $f^2 = -p$, soit $M^2 = -P$. Comme $P$ est une projection et $MP = M$, on obtient $M^3 = -M$, $M^4 = -M^2$, puis par récurrence $M^{2n+1} = (-1)^n M$ et $M^{2n+2} = (-1)^n M^2$ : seules deux matrices suffisent à exprimer toutes les puissances d'exposant strictement positif.

## Partie III — Formule de Taylor et série entière de cosinus

**Rappel de cours.** Une série numérique converge lorsque ses sommes partielles ont une limite finie. Son terme général tend alors vers zéro, puisqu'il est la différence de deux sommes partielles consécutives.

On démontre la formule de Taylor avec reste intégral pour obtenir le développement du cosinus, valable pour tout réel $x$. En Q11, on utilise les séries du sinus et du cosinus en $1$ pour calculer les coefficients de $M$ et de $M^2$.

### Q10
> [!INDICATION]
> (a) Pour passer de $n$ à $n+1$, préciser la classe de la fonction considérée avant d'intégrer le reste par parties. (b) Dériver la formule au rang $k$. (c) Évaluer en $0$.
>
> (d) Poser $t=xs$ dans le reste pour traiter les deux signes de $x$. (e) À $x$ fixé, comparer la borne du reste au terme général de la série exponentielle.
>
> (f) Soustraire à $1$ la somme de (e) puis diviser par $x^2$.

#### Solution
**a)** Au rang $n = 0$ : $g(x) = g(0) + \int_0^x g'(t)\,\mathrm{d}t$ (théorème fondamental).

Supposons la formule vraie au rang $n$ pour toute fonction de classe $C^{n+1}$ sur $\mathbb R$.

Pour le rang $n+1$, prenons $g$ de classe $C^{n+2}$. L'hypothèse de récurrence s'applique à $g$ et $g^{(n+1)}$ est de classe $C^1$.

Dans le reste, on intègre par parties avec la primitive $t\mapsto -(x-t)^{n+1}/(n+1)!$ de $t\mapsto (x-t)^n/n!$.

$$
\begin{aligned}
\int_0^x\frac{(x-t)^n}{n!}g^{(n+1)}(t)\,\mathrm{d}t
&=\frac{x^{n+1}}{(n+1)!}g^{(n+1)}(0)\\
&\quad+\int_0^x\frac{(x-t)^{n+1}}{(n+1)!}g^{(n+2)}(t)\,\mathrm{d}t.
\end{aligned}
$$

Le premier terme prolonge la somme jusqu'à l'indice $n+1$ et le second est le reste au rang $n+1$. La récurrence établit, pour toute fonction $g$ de classe $C^{n+1}$ sur $\mathbb R$,

$$\boxed{\forall x,\quad g(x) = \sum_{k=0}^{n} \frac{g^{(k)}(0)}{k!}x^k + \int_0^x \frac{(x-t)^n}{n!}g^{(n+1)}(t)\,\mathrm{d}t}$$

**b)** Au rang $k=0$, on a $\cos^{(0)}(x)=\cos x$. Pour passer au rang suivant, on dérive l'égalité au rang $k$ en utilisant $\frac{\mathrm{d}}{\mathrm{d}x}\cos(x + k\frac{\pi}{2}) = -\sin(x + k\frac{\pi}{2}) = \cos(x + (k+1)\frac{\pi}{2})$ :

$$\boxed{\cos^{(k)}(x) = \cos\Bigl(x + k\frac{\pi}{2}\Bigr)}$$

**c)** $\cos^{(k)}(0) = \cos(k\frac{\pi}{2})$, nul si $k$ impair, égal à $(-1)^{k/2}$ si $k$ pair.

**d)** Notons $R_n(x)$ le reste de (a) appliqué à $\cos$. Pour $x\neq 0$, posons $t=xs$ dans l'intégrale. Même pour $x<0$, $s$ va de $0$ à $1$ et $\mathrm{d}t=x\,\mathrm{d}s$.

Comme $|\cos^{(n+1)}(xs)|\leqslant 1$ d'après (b), on obtient

$$
\begin{aligned}
|R_n(x)|
&=\left|\frac{x^{n+1}}{n!}\int_0^1(1-s)^n\cos^{(n+1)}(xs)\,\mathrm{d}s\right|\\
&\leqslant \frac{|x|^{n+1}}{n!}\int_0^1(1-s)^n\,\mathrm{d}s\\
&=\frac{|x|^{n+1}}{(n+1)!}.
\end{aligned}
$$

Pour $x=0$, le reste est nul. Ainsi, pour tout réel $x$,

$$\boxed{\left|\cos(x) - \sum_{k=0}^{n}\frac{\cos^{(k)}(0)}{k!}x^k\right| \leqslant \frac{|x|^{n+1}}{(n+1)!}}$$

**e)** Pour $x$ fixé, la série $\sum_{k=0}^{+\infty} |x|^k/k!$ converge vers $e^{|x|}$. Son terme général tend donc vers zéro, ce qui donne $\frac{|x|^{n+1}}{(n+1)!}\to 0$. Pour $n=2m$, le polynôme de (d) est la somme des termes d'indices pairs jusqu'à $2m$ d'après (c) :

$$\left|\cos(x) - \sum_{k=0}^{m}\frac{(-1)^k x^{2k}}{(2k)!}\right| \leqslant \frac{|x|^{2m+1}}{(2m+1)!}$$

Le majorant tend vers zéro quand $m$ tend vers $+\infty$. Les sommes partielles de la série convergent donc vers $\cos(x)$ : la série converge et

$$\boxed{\cos(x) = \sum_{k=0}^{+\infty}\frac{(-1)^k x^{2k}}{(2k)!}}$$

**f)** Pour $x \neq 0$, $1 - \cos x = \sum_{k=1}^{+\infty}\frac{(-1)^{k-1}x^{2k}}{(2k)!}$, puis division par $x^2$ :

$$\boxed{\frac{1-\cos(x)}{x^2} = \sum_{n=1}^{+\infty}\frac{(-1)^{n-1}x^{2n-2}}{(2n)!}}$$

> [!METHODE]
> Pour chaque $x$ fixé, majorer la valeur absolue du reste de Taylor par une quantité qui tend vers zéro quand $n$ tend vers l'infini. C'est ce qui justifie le passage des sommes finies à la série.

### Q11
> [!INDICATION]
> (a) Remplacer les puissances par leurs expressions de Q8(d) dans les sommes finies. (b) Comparer les coefficients à la série du sinus admise et à Q10(f), en prenant $x=1$. (c) Reprendre la définition de $\exp(M)$, puis utiliser la correspondance entre matrices et endomorphismes.

#### Solution
**a)** Avec $M^{2n+1} = (-1)^n M$ ($n\geqslant 0$) et $M^{2n} = (-1)^{n-1}M^2$ ($n \geqslant 1$) :

$$\boxed{\sum_{n=0}^{N}\frac{M^{2n+1}}{(2n+1)!} = \sum_{n=0}^{N}\frac{(-1)^n}{(2n+1)!}\,M}$$

$$\boxed{\sum_{n=1}^{N}\frac{M^{2n}}{(2n)!} = \sum_{n=1}^{N}\frac{(-1)^{n-1}}{(2n)!}\,M^2}$$

**b)** D'après la formule du sinus admise et Q10(f) en $x=1$, $\sum_{n=0}^{+\infty}\frac{(-1)^n}{(2n+1)!} = \sin(1)$ et $\sum_{n=1}^{+\infty}\frac{(-1)^{n-1}}{(2n)!} = 1 - \cos(1)$ :

$$\boxed{\alpha = \sin(1)}$$

$$\boxed{\beta = 1 - \cos(1)}$$

**c)** On ajoute $I_3$ aux deux sommes de (b), puis on utilise le fait que $I_3$, $M$ et $M^2$ représentent respectivement l'identité, $f$ et $f^2$ dans la base canonique.

$$\boxed{\exp(M) = I_3 + \sin(1)\, M + (1-\cos(1))\, M^2}$$

$$\boxed{\exp(f) = \mathrm{id}_{\mathbb{R}^3} + \sin(1) f + (1-\cos(1)) f^2}$$

> [!METHODE]
> En Q11(a), on met $M$ ou $M^2$ en facteur dans chaque somme finie. Il ne reste alors que deux limites de suites réelles à calculer.

#### Compléments de cours — Partie III (Taylor, séries entières)

**Formule de Taylor avec reste intégral.** Si $g$ est de classe $C^{n+1}$ sur un intervalle contenant 0 et $x$, alors $g(x) = \sum_{k=0}^n \frac{g^{(k)}(0)}{k!}x^k + R_n(x)$ avec $R_n(x) = \int_0^x \frac{(x-t)^n}{n!}g^{(n+1)}(t)\,\mathrm{d}t$. La preuve est une récurrence sur $n$ avec une intégration par parties du reste (Q10(a)). Si de plus $|g^{(n+1)}| \leqslant K$ sur tout le segment d'extrémités $0$ et $x$, on a la majoration $|R_n(x)| \leqslant K\frac{|x|^{n+1}}{(n+1)!}$ (Taylor-Lagrange).

**Série entière de cosinus.** Les dérivées successives de cosinus sont $\cos^{(k)}(x) = \cos(x + k\pi/2)$ ; en 0, seules les dérivées d'ordre pair sont non nulles, $\cos^{(2m)}(0) = (-1)^m$. Comme $\frac{|x|^{n+1}}{(n+1)!} \to 0$ pour tout $x$ fixé, le reste tend vers 0 et $\cos x = \sum_{k=0}^{+\infty} \frac{(-1)^k x^{2k}}{(2k)!}$ sur $\mathbb{R}$. On admet de même $\sin x = \sum_{k=0}^{+\infty} \frac{(-1)^k x^{2k+1}}{(2k+1)!}$.

**Puissances paires et impaires.** La formule $M^{2n+1}=(-1)^n M$ vaut dès $n=0$. Pour les puissances paires, $M^{2n}=(-1)^{n-1}M^2$ exige $n\geqslant 1$. C'est pourquoi on isole $M^0=I_3$ dans la définition de $\exp(M)$.

## Partie IV — L'endomorphisme $g = \exp(f)$ : une rotation

**Rappel de cours.** Si $U = (u,v,w)$ est une base orthonormée de $\mathbb{R}^3$, un vecteur orthogonal à $u$ et $v$ est colinéaire à $w$. Dans cette base, le produit scalaire de deux vecteurs de coordonnées $X$ et $Y$ s'écrit $X^T Y$.

Ici $g = \exp(f)$ d'après Q11(c) : on calcule son action sur la base orthonormée $U$ et on reconnaît une rotation.

### Q12
> [!INDICATION]
> Remplacer $u$ par $v\wedge w$ dans $f(z)$. Quelle formule de Q5 respecte l'ordre des parenthèses ?

> [!INDICATION]
> Utiliser l'orthonormalité de $v$ et $w$ dans les produits scalaires, d'abord pour $z=v$, puis pour $z=w$.

#### Solution
Comme $u=v\wedge w$, la seconde formule de Q5 donne, pour tout $z\in\mathbb R^3$,

$$f(z)=(v\wedge w)\wedge z=\langle v,z\rangle w-\langle w,z\rangle v.$$

La base $U$ est orthonormée, donc $\langle v,w\rangle=0$ et $\|v\|=\|w\|=1$. Pour $z=v$ puis $z=w$, on obtient

$$\boxed{f(v) = u \wedge v = w}$$

$$\boxed{f(w) = u \wedge w = -v}$$

### Q13
> [!INDICATION]
> Appliquer $f$ aux résultats de Q12 (linéarité).

#### Solution
$$\boxed{f^2(v) = f(w) = -v}$$

$$\boxed{f^2(w) = f(-v) = -w}$$

### Q14
> [!INDICATION]
> Appliquer la définition $g = \mathrm{id} + \sin(1) f + (1-\cos(1)) f^2$ à $u$, $v$, $w$, avec $f(u) = f^2(u) = 0$ et les Q12–Q13.

> [!INDICATION]
> Regrouper les termes en $v$ et en $w$ pour faire apparaître $\cos(1)$ et $\sin(1)$.

#### Solution
D'après Q6(b), $f(u)=f^2(u)=0$. Les Q12 et Q13 donnent $f^2(z)=-z$ pour $z=v$ ou $z=w$, donc $g(z)=\cos(1)z+\sin(1)f(z)$ pour ces deux vecteurs. En remplaçant $f(v)$ et $f(w)$ par leurs valeurs, on trouve

$$\boxed{g(u) = u}$$

$$\boxed{g(v) = \cos(1)\, v + \sin(1)\, w}$$

$$\boxed{g(w) = -\sin(1)\, v + \cos(1)\, w}$$

### Q15
> [!INDICATION]
> (a) Les colonnes de la matrice de $g$ dans $U$ sont les coordonnées de $g(u), g(v), g(w)$ (Q14). (b) Calculer $G^T G$ bloc par bloc avec $\cos^2 + \sin^2 = 1$ ; conclure sur la nature de $G$ et de $g$.

> [!INDICATION]
> Pour interpréter le bloc $2\times2$, calculer l'image de $\cos(t)v+\sin(t)w$ et utiliser les formules d'addition.

#### Solution
**a)** D'après Q14 :

$$\boxed{G = \begin{pmatrix} 1 & 0 & 0 \\ 0 & \cos(1) & -\sin(1) \\ 0 & \sin(1) & \cos(1) \end{pmatrix}}$$

**b)** En développant avec $\cos^2(1) + \sin^2(1) = 1$ et les compensations des termes croisés :

$$\boxed{G^T\, G = I_3}$$

Ainsi $G$ est orthogonale et $G^{-1}=G^T$. Soient $X$ et $Y$ les colonnes des coordonnées de $x$ et $y$ dans la base orthonormée $U$. On a

$$
\begin{aligned}
\langle g(x),g(y)\rangle
&=X^T G^T G Y\\
&=X^T Y\\
&=\langle x,y\rangle.
\end{aligned}
$$

Donc **$g$ est un endomorphisme orthogonal**. Il conserve aussi la norme, en prenant $y=x$.

De plus, $g(u)=u$ et les formules d'addition donnent, pour tout réel $t$,

$$g(\cos(t)v+\sin(t)w)=\cos(t+1)v+\sin(t+1)w.$$

On reconnaît la **rotation d'axe dirigé par $u$ et d'angle $1$ radian**, l'angle étant mesuré de $v$ vers $w$.

> [!METHODE]
> Pour reconnaître une isométrie : écrire sa matrice dans une base orthonormée et vérifier $G^T G = I$ ; ici la base $U$ fait apparaître un bloc de rotation d'angle 1 dans le plan $(v,w)$ et le vecteur $u$ fixe.

#### Compléments de cours — Partie IV (isométries, rotations)

**Produits des vecteurs de la base.** La relation $v\wedge w=u$ est donnée par le sujet. La Q12 fournit $u\wedge v=w$ et, par antisymétrie, $w\wedge u=v$.

**Endomorphismes orthogonaux de l'espace.** Un endomorphisme $g$ conserve le produit scalaire si et seulement si sa matrice $G$ dans une base orthonormée vérifie $G^T G = I$ ($G$ orthogonale).

**Lien avec l'exponentielle.** La Q11(c) a montré que $g=\exp(f)$. Sur le plan $u^\perp$, les Q12 et Q13 donnent $f^2(x)=-x$ par linéarité. Ainsi $g(x)=\cos(1)x+\sin(1)f(x)$ sur ce plan, tandis que $g$ fixe chaque multiple de $u$.

## Bilan

**Méthodes à retenir**

- **Exercice (probabilités)** : pour $g(x)=x^2+1$ et $y>1$, $F_Y(y) = P(g(X) \leqslant y)$ s'obtient en écrivant l'événement sur $X$ comme un intervalle ; $\Phi(-a) = 1 - \Phi(a)$ ; dériver $F_Y$ par morceaux pour la densité (attention à la dérivée de $\sqrt{y-1}$). Les intégrales de Q6 et Q9 se lisent sur la densité de $Y$ (masse totale, espérance) ; les changements de variable $y = t^2$ et $y = 2t^2+1$ donnent celles de Q7 et Q10. Espérance par linéarité, égale par définition à $\int y f_Y(y)\,\mathrm{d}y$. Valeurs : $\sqrt{2\pi}$, $\sqrt{\pi}$, $\sqrt{2\pi}$, $\frac{\sqrt{\pi}}{2}$, $E[Y] = 2$.
- **Produit vectoriel** : bilinéarité, antisymétrie, $x \wedge y \perp x, y$, $x \wedge a = 0 \iff x \in \mathrm{Vect}(a)$ ($a \neq 0$), double produit vectoriel $x \wedge (y \wedge z) = \langle x,z\rangle y - \langle x,y\rangle z$. Le produit vectoriel n'est pas associatif.
- **Endomorphismes de $\mathbb{R}^3$** : matrice (colonnes = images des vecteurs de la base), théorème du rang, projection ($p^2 = p$, $\mathrm{Im}(p) = \ker(p - \mathrm{id})$), projection orthogonale. Pour $f(x) = u \wedge x$ avec $\|u\| = 1$ : $\ker f = \mathrm{Vect}(u)$, rang 2, $M$ antisymétrique, spectre réel $\{0\}$, non diagonalisable sur $\mathbb{R}$ ; $P = I_3 - u\,u^T$ symétrique, spectre $\{0,1\}$, diagonalisable ; **$M^2 = -P$** d'où $M^{2n+1} = (-1)^n M$, $M^{2n+2} = (-1)^n M^2$.
- **Analyse** : Taylor avec reste intégral (récurrence + parties), $\cos^{(k)}(x) = \cos(x + k\pi/2)$, reste $\leqslant \frac{|x|^{n+1}}{(n+1)!}$, série $\cos x = \sum \frac{(-1)^k x^{2k}}{(2k)!}$ ; sur une matrice dont on connaît les puissances : $\exp(M) = I_3 + \sin(1) M + (1-\cos(1)) M^2$.
- **Géométrie** : dans une base orthonormée $(u,v,w)$ avec $v \wedge w = u$, $f(v) = w$, $f(w) = -v$ ; $g = \exp(f)$ a pour matrice $\begin{pmatrix} 1 & 0 & 0 \\ 0 & \cos 1 & -\sin 1 \\ 0 & \sin 1 & \cos 1 \end{pmatrix}$, orthogonale ($G^T G = I_3$) : rotation d'axe $\mathrm{Vect}(u)$, d'angle 1.

**Prérequis à revoir** — Loi normale et espérance, changements de variable, intégration par parties, séries numériques, rang, projections, valeurs propres, diagonalisation et calculs dans une base orthonormée.

**Questions classiques transposables à d'autres sujets** : exercice Q4–Q6 (loi de $X^2+1$ et densité associée), Q7/Q10 (intégrales de Gauss généralisées par changement de variable) ; problème Q5 (double produit vectoriel), Q6–Q8 (matrice antisymétrique $x \mapsto u \wedge x$ et puissances), Q9 (spectres), Q10 (Taylor reste intégral), Q11 (exponentielle de matrice), Q15 (vérifier la conservation du produit scalaire par $G^T G = I_3$ et lire la rotation sur $G$).
