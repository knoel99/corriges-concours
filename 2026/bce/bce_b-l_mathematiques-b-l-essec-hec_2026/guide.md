# BCE B/L — Mathématiques B/L (ESSEC-HEC) 2026 · Corrigé guidé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

**Rédaction** · mistral-large-4 High · vitesse non renseignée

## Présentation du sujet

Épreuve de Mathématiques B/L (programme ENS B/L) du concours BCE, filière B/L, session 2026 : mardi 28 avril 2026, de 8 h à 12 h (4 h), **sans calculatrice ni aucun document** (code sujet 284). L'énoncé comporte **un exercice et un problème**, soit 25 questions au total.

- **Exercice (Q1 à Q10)** — probabilités. On part de $X \sim \mathcal{N}(0,1)$ et $Y = X^2 + 1$ : fonction de répartition de $Y$ (Q3–Q4), densité (Q5), puis trois intégrales généralisées « gaussiennes » (Q6, Q7, Q9, Q10) et l'espérance de $Y$ (Q8). Les questions s'enchaînent : chaque résultat sert à la suivante.
- **Problème (Q1 à Q15, quatre parties)** — algèbre linéaire dans $\mathbb{R}^3$ autour du produit vectoriel. Partie I : propriétés de $\wedge$ et double produit vectoriel. Partie II : pour $u$ unitaire, $f(x) = u \wedge x$ et la projection $p(x) = x - \langle u,x\rangle u$ ; matrice, rang, puissances de $M$, spectre. Partie III : formule de Taylor avec reste intégral et série entière de cosinus. Partie IV : $g = \mathrm{id} + \sin(1) f + (1-\cos(1)) f^2 = \exp(f)$ s'identifie à une rotation d'axe $\mathrm{Vect}(u)$ et d'angle 1.

**Notions du programme mobilisées** : loi normale centrée réduite, fonction de répartition, variables à densité, changement de variable, intégrale de Gauss, espérance par transfert ; produit vectoriel, bilinéarité, noyau/rang, matrices d'endomorphismes, projections orthogonales, valeurs propres et diagonalisabilité, puissances de matrices, formule de Taylor avec reste intégral, séries entières, matrices orthogonales et rotations.

**Difficulté et gestion du temps** : l'exercice est très progressif (les Q1–Q5 sont des questions de cours/calcul direct) ; le cœur du sujet est la Partie II du problème (Q6–Q9), qui demande de bien manier la formule du double produit vectoriel. La Partie III est une récurrence de cours (Q10(a)) puis des applications directes. Compter environ 1 h 15 pour l'exercice et 2 h 30 pour le problème ; **ne pas laisser passer** les questions rapides : Q1–Q5 de l'exercice, Q1–Q4 de la Partie I, Q6–Q8 du problème (calculs posés), Q12–Q15 (lecture de formules).

**Rappel de cours — probabilités.** Densité de $\mathcal{N}(0,1)$ : $\varphi(x) = \frac{1}{\sqrt{2\pi}} e^{-x^2/2}$, paire, d'intégrale 1 sur $\mathbb{R}$ ; $\Phi(-x) = 1 - \Phi(x)$, $\Phi(0) = \frac12$. Pour $Y = g(X)$, $F_Y(y) = P(g(X) \leqslant y)$ : écrire l'événement comme un intervalle pour $X$. Une fonction de répartition continue et $C^1$ par morceaux est celle d'une variable à densité $f_Y = F_Y'$. Changement de variable dans une intégrale impropre : poser $t = \sqrt{y-1}$ (soit $y = t^2 + 1$, $\mathrm{d}y = 2t\,\mathrm{d}t$). Intégrale de Gauss : $\int_{-\infty}^{+\infty} e^{-t^2/2}\,\mathrm{d}t = \sqrt{2\pi}$ et $\int_0^{+\infty} e^{-t^2}\,\mathrm{d}t = \frac{\sqrt{\pi}}{2}$. Espérance par transfert : $E[Y] = \int y f_Y(y)\,\mathrm{d}y$ quand $Y$ est à densité positive.

## Exercice

### Q1
> [!INDICATION]
> C'est une question de cours : écrire la densité usuelle de la loi $\mathcal{N}(0,1)$.

> [!INDICATION]
> Pour l'allure du graphe : parité de la densité, signe, maximum en 0, limites en $\pm\infty$, points d'inflexion (signe de la dérivée seconde).

#### Solution
La loi normale centrée réduite admet pour densité :

$$\boxed{f(x) = \frac{1}{\sqrt{2\pi}}\, e^{-x^2/2} \quad \text{pour tout } x \in \mathbb{R}}$$

Sa courbe représentative est la courbe « en cloche » usuelle : $f$ est paire (symétrie par rapport à l'axe des ordonnées), strictement positive, maximale en $x = 0$ avec $f(0) = \frac{1}{\sqrt{2\pi}} \approx 0{,}399$ ; $f''(x) = \frac{1}{\sqrt{2\pi}}(x^2-1)e^{-x^2/2}$ s'annule en $x = \pm 1$ (points d'inflexion) ; $\lim_{x\to\pm\infty} f(x) = 0$.

> [!METHODE]
> Pour tracer une densité usuelle sans calculatrice : parité, maximum, limites, points d'inflexion, et l'aire totale vaut 1.

### Q2
> [!INDICATION]
> Utiliser la parité de la densité $f$ de $X$ et le changement de variable $t \mapsto -t$ dans la définition de $\Phi$.

> [!INDICATION]
> Quelle valeur particulière obtient-on en prenant $x = 0$ ?

#### Solution
Pour tout $x \in \mathbb{R}$ :

$$\Phi(-x) = \int_{-\infty}^{-x} f(t)\,\mathrm{d}t = \int_{x}^{+\infty} f(t)\,\mathrm{d}t = 1 - \Phi(x)$$

En particulier :

$$\boxed{\Phi(-x) = 1 - \Phi(x)}$$

$$\boxed{\Phi(0) = \frac{1}{2}}$$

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
> Vérifier que $F_Y$ est continue (notamment en 1) et $C^1$ par morceaux : c'est alors la répartition d'une variable à densité. Dériver l'expression de Q4 pour $y > 1$, avec la dérivée de $x \mapsto \sqrt{x}$.

#### Solution
En $y = 1$, $F_Y(1) = 0 = 2\Phi(0) - 1$ : $F_Y$ est continue sur $\mathbb{R}$, $C^1$ sur $]-\infty,1[$ et $]1,+\infty[$. Pour $y > 1$, avec $\varphi = \Phi'$ :

$$f_Y(y) = F_Y'(y) = 2\varphi(\sqrt{y-1}) \cdot \frac{1}{2\sqrt{y-1}}$$

$$\boxed{f_Y(y) = \frac{1}{\sqrt{2\pi}\,\sqrt{y-1}}\, e^{-(y-1)/2}\ \text{ si } y > 1}$$

$$\boxed{f_Y(y) = 0\ \text{ si } y \leqslant 1}$$

> [!PIEGE]
> Ne pas oublier le facteur de dérivation $\frac{1}{2\sqrt{y-1}}$ : la dérivée de $\Phi(\sqrt{y-1})$ fait intervenir la dérivée de la racine carrée.

### Q6
> [!INDICATION]
> Reconnaître $\sqrt{2\pi}\, f_Y(y)$ dans l'intégrande (Q5) et utiliser que $f_Y$ est une densité. (Autre méthode : poser $t = \sqrt{y-1}$ et utiliser l'intégrale de Gauss.)

#### Solution
Pour $y > 1$, $\frac{e^{-(y-1)/2}}{\sqrt{y-1}} = \sqrt{2\pi}\, f_Y(y)$. L'intégrale est donc convergente et :

$$\boxed{\int_1^{+\infty} \frac{e^{-(y-1)/2}}{\sqrt{y-1}}\,\mathrm{d}y = \sqrt{2\pi}\int_1^{+\infty} f_Y(y)\,\mathrm{d}y = \sqrt{2\pi}}$$

### Q7
> [!INDICATION]
> Poser $y = t^2$ pour faire disparaître la racine au dénominateur, puis reconnaître l'intégrale de Gauss $\int_0^{+\infty} e^{-t^2}\,\mathrm{d}t = \frac{\sqrt{\pi}}{2}$. Justifier la convergence aux deux bornes.

> [!INDICATION]
> La convergence en 0 vient de l'intégrabilité de $y \mapsto y^{-1/2}$ ; en $+\infty$, de la décroissance exponentielle de $e^{-y}$.

#### Solution
Au voisinage de 0, $\frac{e^{-y}}{\sqrt{y}} \sim \frac{1}{\sqrt{y}}$ est intégrable ; en $+\infty$, la exponentielle assure la convergence. Avec $y = t^2$ ($\frac{\mathrm{d}y}{\sqrt{y}} = 2\,\mathrm{d}t$) :

$$\int_0^{+\infty} \frac{e^{-y}}{\sqrt{y}}\,\mathrm{d}y = 2\int_0^{+\infty} e^{-t^2}\,\mathrm{d}t$$

$$\boxed{\int_0^{+\infty} \frac{e^{-y}}{\sqrt{y}}\,\mathrm{d}y = \sqrt{\pi}}$$

### Q8
> [!INDICATION]
> Linéarité de l'espérance : $E[Y] = E[X^2] + 1$. Exprimer $E[X^2]$ avec la variance et l'espérance de $X \sim \mathcal{N}(0,1)$.

> [!INDICATION]
> Justifier l'existence de $E[Y]$ : $X$ admet un moment d'ordre 2, et $Y = X^2 + 1 \geqslant 1$.

#### Solution
$X$ admet un moment d'ordre 2, donc $Y$ admet une espérance, et $E[X^2] = \mathrm{Var}(X) + (E[X])^2 = 1 + 0 = 1$ :

$$\boxed{E[Y] = 2}$$

### Q9
> [!INDICATION]
> Écrire $E[Y] = \int_1^{+\infty} y f_Y(y)\,\mathrm{d}y$ (transfert), puis couper $y = (y-1) + 1$ et utiliser Q6 ($\int f_Y = 1$) et Q8 ($E[Y] = 2$).

#### Solution
$$\int_1^{+\infty} (y-1) f_Y(y)\,\mathrm{d}y = E[Y] - \int_1^{+\infty} f_Y(y)\,\mathrm{d}y = 2 - 1 = 1$$

L'intégrale est convergente (dominée par $y f_Y(y)$, intégrable), et avec l'expression de $f_Y$ :

$$\boxed{\int_1^{+\infty} \frac{(y-1)\, e^{-(y-1)/2}}{\sqrt{y-1}}\,\mathrm{d}y = \sqrt{2\pi}}$$

> [!METHODE]
> Pour évaluer une intégrale « en déduire » de l'espérance : c'est l'intégrale de $(y-1) f_Y$ (ou de $y f_Y$) qu'on connaît ; revenir à la densité évite tout calcul direct.

### Q10
> [!INDICATION]
> Dans l'intégrale de Q9 (écrite avec $\sqrt{y-1}$ au numérateur), poser $y = 2t^2 + 1$ pour obtenir $\int_0^{+\infty} t^2 e^{-t^2}\,\mathrm{d}t$. Dans l'intégrale de Q10, poser $y = t^2$.

> [!INDICATION]
> Vérifier la cohérence : le changement de variable doit faire apparaître la même intégrale $\int t^2 e^{-t^2}$ des deux côtés, à une constante multiplicative près.

#### Solution
Q9 se réécrit $\int_1^{+\infty} \sqrt{y-1}\, e^{-(y-1)/2}\,\mathrm{d}y = \sqrt{2\pi}$. Avec $y = 2t^2 + 1$ ($\mathrm{d}y = 4t\,\mathrm{d}t$, $\sqrt{y-1} = \sqrt{2}\,t$) :

$$\sqrt{2\pi} = 4\sqrt{2}\int_0^{+\infty} t^2 e^{-t^2}\,\mathrm{d}t$$

d'où

$$\int_0^{+\infty} t^2 e^{-t^2}\,\mathrm{d}t = \frac{\sqrt{\pi}}{4}$$

Avec $y = t^2$ dans Q10 ($\mathrm{d}y = 2t\,\mathrm{d}t$) :

$$\int_0^{+\infty} \sqrt{y}\, e^{-y}\,\mathrm{d}y = 2\int_0^{+\infty} t^2 e^{-t^2}\,\mathrm{d}t$$

$$\boxed{\int_0^{+\infty} \sqrt{y}\, e^{-y}\,\mathrm{d}y = \frac{\sqrt{\pi}}{2}}$$

#### Compléments de cours — Exercice (probabilités)

**Fonction de répartition d'une transformée.** Si $X$ est une variable aléatoire et $Y = g(X)$, alors $F_Y(y) = P(g(X) \leqslant y)$ : on ramène toujours à un événement portant sur $X$. Ici $g(x) = x^2 + 1$ n'est pas injective, mais l'événement $\{x^2 \leqslant y-1\}$ se lit directement comme l'intervalle $[-\sqrt{y-1}, \sqrt{y-1}]$ pour $y > 1$.

**Densité d'une variable transformée.** Si $F_Y$ est continue et $C^1$ par morceaux, $Y$ admet pour densité $f_Y = F_Y'$ (aux points de continuité). Attention aux facteurs de dérivation : ici $\frac{\mathrm{d}}{\mathrm{d}y}\Phi(\sqrt{y-1}) = \varphi(\sqrt{y-1}) \cdot \frac{1}{2\sqrt{y-1}}$.

**Intégrales de Gauss généralisées.** Les deux intégrales de référence sont $\int_{-\infty}^{+\infty} e^{-t^2/2}\,\mathrm{d}t = \sqrt{2\pi}$ et $\int_0^{+\infty} e^{-t^2}\,\mathrm{d}t = \frac{\sqrt{\pi}}{2}$. Les changements de variable $t = \sqrt{y-1}$ (soit $y = t^2+1$) et $y = t^2$ ramènent les intégrales de l'exercice à ces deux-là ; c'est aussi le lien avec la fonction $\Gamma$ : $\int_0^{+\infty} y^{\alpha-1}e^{-y}\,\mathrm{d}y = \Gamma(\alpha)$, d'où $\int_0^{+\infty} \frac{e^{-y}}{\sqrt{y}}\,\mathrm{d}y = \Gamma(\frac12) = \sqrt{\pi}$ et $\int_0^{+\infty} \sqrt{y}\,e^{-y}\,\mathrm{d}y = \Gamma(\frac32) = \frac{\sqrt{\pi}}{2}$.

**Espérance par transfert.** Pour $Y$ à densité $f_Y$ positive, $E[Y] = \int_{\mathbb{R}} y f_Y(y)\,\mathrm{d}y$ dès que l'intégrale converge absolument. Ici, plutôt que de calculer, on utilise la linéarité $E[Y] = E[X^2] + 1$ avec $E[X^2] = \mathrm{Var}(X) + (E[X])^2 = 1$ ; le transfert sert surtout à « en déduire » les intégrales de Q6, Q9 et Q10.

## Problème

**Rappel de cours — produit vectoriel.** Dans $\mathbb{R}^3$ muni du produit scalaire usuel, $x \wedge y = (x_2 y_3 - x_3 y_2,\ x_3 y_1 - x_1 y_3,\ x_1 y_2 - x_2 y_1)$. L'application $(x,y) \mapsto x \wedge y$ est **bilinéaire et antisymétrique**, et $x \wedge y$ est orthogonal à $x$ et à $y$. Le déterminant (produit mixte) vérifie $\det(u,v,w) = \langle u \wedge v, w\rangle$, et il est invariant par permutation circulaire.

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
> Ne pas conclure à l'associativité sur un seul exemple : comparer explicitement les deux vecteurs obtenus.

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

**b)** Antisymétrie : $x \wedge y = -\,y \wedge x$.

**c)** $(\lambda x) \wedge y = \lambda\, (x \wedge y)$.

**d)** $x \wedge (y+z) = x \wedge y + x \wedge z$.

**e)** $(x+y) \wedge z = x \wedge z + y \wedge z$.

**f)** $\langle x, x \wedge y\rangle = x_1(x_2y_3 - x_3y_2) + x_2(x_3y_1 - x_1y_3) + x_3(x_1y_2 - x_2y_1) = 0$ (compensations deux à deux), et de même $\langle y, x \wedge y\rangle = 0$ : **$x$ et $y$ sont tous deux orthogonaux à $x \wedge y$**.

> [!METHODE]
> Bilan de Q3 : $\wedge$ est bilinéaire et antisymétrique, et $x \wedge y \in (\mathrm{Vect}(x,y))^\perp$. Ces trois faits servent dans tout le problème.

### Q4
> [!INDICATION]
> L'application $x \mapsto x \wedge w$ est linéaire (Q3) : son noyau est un sous-espace vectoriel. Résoudre $x \wedge w = 0$ composante par composante. Pour (b), comme $a \neq 0$ l'une des composantes de $a$ est non nulle (raisonner par disjonction) et exprime les autres composantes de $x$ en fonction de celle correspondante.

#### Solution
**a)** $E = \ker(x \mapsto x \wedge w)$ est un sous-espace vectoriel. Avec $w = (1,1,1)$, $x \wedge w = (x_2 - x_3, x_3 - x_1, x_1 - x_2) = 0 \iff x_1 = x_2 = x_3$ :

$$\boxed{E = \mathrm{Vect}\bigl((1,1,1)\bigr), \text{ de base } \bigl((1,1,1)\bigr)}$$

**b)** $F = \ker(x \mapsto x \wedge a)$ est un sous-espace vectoriel. Si $a_1 \neq 0$ et $x \wedge a = 0$, les composantes 2 et 3 donnent $x_3 = \frac{a_3}{a_1}x_1$ et $x_2 = \frac{a_2}{a_1}x_1$, donc $x = \frac{x_1}{a_1}a$ ; les autres cas se mènent de même. D'où :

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
> « bac-cab » : $x \wedge (y \wedge z) = \langle x,z\rangle y - \langle x,y\rangle z$ — l'ordre des termes du membre de droite est contre-intuitif (c'est $z$ avec $y$, pas l'inverse).

#### Compléments de cours — Partie I (produit vectoriel)

**Définition et premières propriétés.** $x \wedge y = (x_2y_3 - x_3y_2,\ x_3y_1 - x_1y_3,\ x_1y_2 - x_2y_1)$. L'application $(x,y) \mapsto x \wedge y$ est bilinéaire et antisymétrique ; en particulier $x \wedge x = 0$ et $x \wedge y = -y \wedge x$. Le vecteur $x \wedge y$ est orthogonal à $x$ et à $y$ (Q3(f)), donc colinéaire à tout vecteur orthogonal au plan $\mathrm{Vect}(x,y)$ lorsque $x$ et $y$ sont non colinéaires.

**Lien avec le déterminant.** Le produit mixte $\det(x,y,z) = \langle x \wedge y, z\rangle$ est trilinéaire alterné, invariant par permutation circulaire : $\det(x,y,z) = \det(y,z,x) = \det(z,x,y)$. C'est lui qui donne le coefficient dans $u \wedge v = \det(u,v,w)\, w$ en Q12.

**Double produit vectoriel.** $x \wedge (y \wedge z) = \langle x,z\rangle y - \langle x,y\rangle z$ (formule « bac-cab ») et $(x \wedge y) \wedge z = \langle x,z\rangle y - \langle y,z\rangle x$. Conséquence : $x \wedge (y \wedge z)$ est dans le plan $\mathrm{Vect}(y,z)$ — le produit vectoriel n'est pas associatif (Q2).

## Partie II — L'endomorphisme $f : x \mapsto u \wedge x$ et la projection $p$

**Rappel de cours.** Matrice d'un endomorphisme dans une base : les colonnes sont les coordonnées des images des vecteurs de la base. Théorème du rang : $\dim E = \dim\ker f + \mathrm{rg}(f)$. Une application $p$ est une projection si $p \circ p = p$ ; on a alors $\mathrm{Im}(p) = \ker(p - \mathrm{id})$ et $E = \ker p \oplus \mathrm{Im}(p)$. La projection est orthogonale si $\ker p \perp \mathrm{Im}(p)$. Pour une matrice colonne $u$, $(u\,{}^t u)x = \langle u, x\rangle u$. Une matrice antisymétrique ($M^T = -M$) a ses valeurs propres réelles nulles.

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

**e)** $M u = 0$ avec $u \neq 0$ : **$M$ n'est pas inversible** ($\det M = 0$, aussi parce que $M$ est antisymétrique d'ordre impair).

### Q7
> [!INDICATION]
> (a) $p$ est une combinaison d'applications linéaires. (b) Utiliser $\|u\| = 1$. (c) Calculer $\langle u, p(x)\rangle$ pour montrer $p \circ p = p$. (d) et (e) double inclusion. (f) $p(x) = 0$ se réécrit $x = \langle u,x\rangle u$. (g) Comparer $\ker p$ et $\mathrm{Im}(p)$ à l'aide de (e) et (f).

#### Solution
**a)** $p \in \mathcal{L}(\mathbb{R}^3)$. **b)** $p(u) = u - \|u\|^2 u = 0$.

**c)** $\langle u, p(x)\rangle = \langle u,x\rangle - \langle u,x\rangle\|u\|^2 = 0$, donc $p(p(x)) = p(x)$ : **$p$ est une projection**.

**d)** $y = p(x) \Rightarrow p(y) = y$ ; réciproquement $p(y) = y \Rightarrow y \in \mathrm{Im}(p)$ :

$$\mathrm{Im}(p) = \ker(p - \mathrm{id}_{\mathbb{R}^3})$$

**e)** $y = p(x) \Rightarrow \langle y, u\rangle = 0$ ; réciproquement $\langle y,u\rangle = 0 \Rightarrow p(y) = y$ :

$$\boxed{\mathrm{Im}(p) = u^\perp = (\mathrm{Vect}(u))^\perp}$$

**f)** $p(x) = 0 \iff x = \langle u,x\rangle u \iff x \in \mathrm{Vect}(u)$ : $\ker(p) = \mathrm{Vect}(u)$, de base $(u)$.

**g)** $\mathrm{Im}(p) = (\ker p)^\perp$ : **$p$ est la projection orthogonale sur $u^\perp$**.

### Q8
> [!INDICATION]
> (a) Écrire $p(x) = (I_3 - u\,{}^t u)x$ et développer. (b) Appliquer la formule du double produit vectoriel (Q5) à $f^2(x) = u \wedge (u \wedge x)$, en utilisant $\|u\| = 1$. (c) $M^3 = M M^2$ et $M P = M$ car $M u = 0$ ; $M^4 = (M^2)^2 = P^2$. (d) Récurrence, ou écrire $M^{2n+1} = M(M^2)^n$.

#### Solution
**a)** Avec $u$ matrice-colonne $(p,q,r)^T$ :

$$\boxed{P = I_3 - u\,{}^t u = \begin{pmatrix} 1-p^2 & -pq & -pr \\ -pq & 1-q^2 & -qr \\ -pr & -qr & 1-r^2 \end{pmatrix}}$$

**b)** $f^2(x) = u \wedge (u \wedge x) = \langle u,x\rangle u - \langle u,u\rangle x = \langle u,x\rangle u - x = -p(x)$, donc :

$$\boxed{M^2 = -P}$$

**c)** $M^3 = M M^2 = -M P = -M$ (car $M u = 0$ donc $MP = M$) ; $M^4 = (M^2)^2 = P^2 = P = -M^2$ :

$$\boxed{M^3 = -M}$$

$$\boxed{M^4 = -M^2}$$

**d)** Par récurrence (ou $M^{2n+1} = M(M^2)^n = M(-P)^n = (-1)^n M$) :

$$\boxed{\forall n \in \mathbb{N},\quad M^{2n+1} = (-1)^n M}$$

$$\boxed{\forall n \in \mathbb{N},\quad M^{2n+2} = (-1)^n M^2}$$

> [!METHODE]
> Relation-clé de toute la Partie II : $M^2 = -P$. Toutes les puissances de $M$ s'en déduisent ; retenir que $M$ se comporte comme un « $i$ » matriciel ($M^2 = -P$, $M^3 = -M$).

### Q9
> [!INDICATION]
> (a) $P$ est la matrice d'une projection : tester $P$ sur $u$ et sur les vecteurs de $u^\perp$ ; conclure avec la décomposition $\mathbb{R}^3 = \mathrm{Vect}(u) \oplus u^\perp$ (ou le théorème spectral, $P$ étant symétrique). (b) Pour $M$ : si $\lambda$ est valeur propre réelle avec vecteur propre $x$, que vaut $\langle x, Mx\rangle$ ? Calculer aussi le polynôme caractéristique (ou utiliser $Mu = 0$ et le rang).

#### Solution
**a)** $Pu = 0$ et $Px = x$ pour $x \in u^\perp$ : $\mathrm{sp}_{\mathbb{R}}(P) = \{0,1\}$ avec $E_0 = \mathrm{Vect}(u)$, $E_1 = u^\perp$. Comme $\mathbb{R}^3 = E_0 \oplus E_1$, **$P$ est diagonalisable sur $\mathbb{R}$** (oui).

**b)** $M$ est antisymétrique : pour $x \neq 0$ vecteur propre réel, $\lambda\|x\|^2 = \langle x, Mx\rangle = 0$ (car ${}^t x M x = -{}^t x M x$), donc $\lambda = 0$. Avec $Mu = 0$ :

$$\boxed{\mathrm{sp}_{\mathbb{R}}(M) = \{0\}}$$

$$\chi_M(X) = X^3 + X = X(X^2+1)$$

**$M$ n'est pas diagonalisable sur $\mathbb{R}$** : seule valeur propre réelle $0$, donc si elle était diagonalisable elle serait semblable à $0_3$, donc nulle — contredit par $\mathrm{rg}(M) = 2$.

> [!PIEGE]
> « Antisymétrique réelle ⇒ valeurs propres imaginaires pures » : ne pas conclure que $M$ est diagonalisable (sur $\mathbb{R}$ elle ne l'est pas ; sur $\mathbb{C}$, oui, car normale).

#### Compléments de cours — Partie II (endomorphismes, rang, projections)

**Matrice d'un endomorphisme.** Dans une base $B = (e_1, e_2, e_3)$, la $j$-ième colonne de la matrice de $f$ est le vecteur des coordonnées de $f(e_j)$. Ici $f(\varepsilon_j) = u \wedge \varepsilon_j$ donne directement $M$, antisymétrique.

**Rang et noyau.** Théorème du rang : $\dim E = \dim\ker f + \mathrm{rg} f$. Ici $\ker f = \{x : u \wedge x = 0\} = \mathrm{Vect}(u)$ (Q4(b)), de dimension 1, donc rang 2. De plus $\mathrm{Im}(f) \subset u^\perp$ (Q3(f)) et $\dim u^\perp = 2$ : égalité.

**Projections.** $p$ est une projection si $p \circ p = p$ ; on a alors $E = \ker p \oplus \mathrm{Im}(p)$ et $\mathrm{Im}(p) = \ker(p - \mathrm{id})$. La projection est dite orthogonale lorsque $\ker p \perp \mathrm{Im}(p)$ (ou lorsque sa matrice est symétrique). Ici $p(x) = x - \langle u,x\rangle u$ a pour matrice $P = I_3 - u\,{}^t u$, symétrique, de noyau $\mathrm{Vect}(u)$ et d'image $u^\perp$ : c'est la projection orthogonale sur $u^\perp$. Son spectre est $\{0, 1\}$ et elle est diagonalisable (matrice symétrique réelle).

**Matrice antisymétrique.** Si $M^T = -M$, alors pour tout $x$, $\langle x, Mx\rangle = 0$ ; les valeurs propres réelles sont nulles et le polynôme caractéristique de $M$ ici vaut $X^3 + X$ (racines $0, \pm i$) : $M$ n'est pas diagonalisable sur $\mathbb{R}$.

**Puissances de $M$.** La formule du double produit vectoriel donne $f^2 = -p$, soit $M^2 = -P$. Comme $P$ est une projection et $MP = M$, on obtient $M^3 = -M$, $M^4 = -M^2$, puis par récurrence $M^{2n+1} = (-1)^n M$ et $M^{2n+2} = (-1)^n M^2$ : seules deux matrices suffisent à exprimer toutes les puissances.

## Partie III — Formule de Taylor et série entière de cosinus

**Rappel de cours.** Taylor avec reste intégral : si $g$ est $C^{n+1}$, $g(x) = \sum_{k=0}^n \frac{g^{(k)}(0)}{k!}x^k + \int_0^x \frac{(x-t)^n}{n!}g^{(n+1)}(t)\,\mathrm{d}t$. Séries entières usuelles : $\cos x = \sum \frac{(-1)^k x^{2k}}{(2k)!}$, $\sin x = \sum \frac{(-1)^k x^{2k+1}}{(2k+1)!}$ (convergence normale sur tout segment, donc sur $\mathbb{R}$).

Cette partie applique Taylor à $g = \cos$ pour retrouver la série entière de cosinus, puis « branche » cette série sur la matrice $M$ de la Partie II (Q11).

### Q10
> [!INDICATION]
> (a) Récurrence sur $n$ ; au rang $n$, intégrer le reste intégral par parties (poser $u = g^{(n+1)}(t)$, $\mathrm{d}v = \frac{(x-t)^n}{n!}\mathrm{d}t$). (b) Récurrence immédiate en dérivant. (c) Évaluer en 0. (d) Majorer $|\cos^{(n+1)}|$ par 1 dans le reste de (a) et intégrer. (e) Faire tendre $n \to +\infty$ à $x$ fixé ; utiliser (c) pour ne garder que les termes pairs. (f) Retrancher le terme $k=0$ de la série de (e) et diviser par $x^2$.

#### Solution
**a)** Au rang $n = 0$ : $g(x) = g(0) + \int_0^x g'(t)\,\mathrm{d}t$ (théorème fondamental). Hérédité : par parties dans le reste, $\int_0^x \frac{(x-t)^n}{n!}g^{(n+1)}(t)\,\mathrm{d}t = \frac{x^{n+1}}{(n+1)!}g^{(n+1)}(0) + \int_0^x \frac{(x-t)^{n+1}}{(n+1)!}g^{(n+2)}(t)\,\mathrm{d}t$. D'où :

$$\boxed{\forall x,\quad g(x) = \sum_{k=0}^{n} \frac{g^{(k)}(0)}{k!}x^k + \int_0^x \frac{(x-t)^n}{n!}g^{(n+1)}(t)\,\mathrm{d}t}$$

**b)** Par récurrence : $\frac{\mathrm{d}}{\mathrm{d}x}\cos(x + k\frac{\pi}{2}) = -\sin(x + k\frac{\pi}{2}) = \cos(x + (k+1)\frac{\pi}{2})$ :

$$\boxed{\cos^{(k)}(x) = \cos\Bigl(x + k\frac{\pi}{2}\Bigr)}$$

**c)** $\cos^{(k)}(0) = \cos(k\frac{\pi}{2})$, nul si $k$ impair, égal à $(-1)^{k/2}$ si $k$ pair.

**d)** Avec le reste de (a) et $|\cos^{(n+1)}| \leqslant 1$ :

$$\boxed{\left|\cos(x) - \sum_{k=0}^{n}\frac{\cos^{(k)}(0)}{k!}x^k\right| \leqslant \frac{|x|^{n+1}}{(n+1)!}}$$

**e)** À $x$ fixé, $\frac{|x|^{n+1}}{(n+1)!} \to 0$ : le reste tend vers 0, d'où, avec (c) :

$$\boxed{\cos(x) = \sum_{k=0}^{+\infty}\frac{(-1)^k x^{2k}}{(2k)!}}$$

**f)** Pour $x \neq 0$, $1 - \cos x = \sum_{k=1}^{+\infty}\frac{(-1)^{k-1}x^{2k}}{(2k)!}$, puis division par $x^2$ :

$$\boxed{\frac{1-\cos(x)}{x^2} = \sum_{n=1}^{+\infty}\frac{(-1)^{n-1}x^{2n-2}}{(2n)!}}$$

> [!METHODE]
> Pour montrer qu'une série entière a pour somme une fonction : écrire le reste de Taylor, le majorer indépendamment (ici par $\frac{|x|^{n+1}}{(n+1)!}$), et conclure à la convergence.

### Q11
> [!INDICATION]
> (a) Remplacer $M^{2n+1}$ et $M^{2n}$ par leurs expressions de Q8(d) dans chaque somme finie. (b) Passer à la limite $N \to +\infty$ : les séries scalaires obtenues sont celles de $\sin(1)$ et de $1 - \cos(1)$ (Q10(e) en $x = 1$, et la série de sinus admise). (c) Sommer les trois blocs de la définition de $\exp(M)$.

#### Solution
**a)** Avec $M^{2n+1} = (-1)^n M$ et $M^{2n} = (-1)^{n-1}M^2$ ($n \geqslant 1$) :

$$\boxed{\sum_{n=0}^{N}\frac{M^{2n+1}}{(2n+1)!} = \sum_{n=0}^{N}\frac{(-1)^n}{(2n+1)!}\,M}$$

$$\boxed{\sum_{n=1}^{N}\frac{M^{2n}}{(2n)!} = \sum_{n=1}^{N}\frac{(-1)^{n-1}}{(2n)!}\,M^2}$$

**b)** À la limite, $\sum_{n=0}^{+\infty}\frac{(-1)^n}{(2n+1)!} = \sin(1)$ et $\sum_{n=1}^{+\infty}\frac{(-1)^{n-1}}{(2n)!} = 1 - \cos(1)$ :

$$\boxed{\alpha = \sin(1)}$$

$$\boxed{\beta = 1 - \cos(1)}$$

**c)** Donc :

$$\boxed{\exp(M) = I_3 + \sin(1)\, M + (1-\cos(1))\, M^2}$$

$$\boxed{\exp(f) = \mathrm{id}_{\mathbb{R}^3} + \sin(1) f + (1-\cos(1)) f^2}$$

> [!METHODE]
> On a « branché » la série entière de cosinus/sinus sur la matrice $M$ parce que les puissances de $M$ sont connues (Q8(d)) : c'est le principe de l'exponentielle d'endomorphisme, ici facilité par $M^2 = -P$.

#### Compléments de cours — Partie III (Taylor, séries entières)

**Formule de Taylor avec reste intégral.** Si $g$ est de classe $C^{n+1}$ sur un intervalle contenant 0 et $x$, alors $g(x) = \sum_{k=0}^n \frac{g^{(k)}(0)}{k!}x^k + R_n(x)$ avec $R_n(x) = \int_0^x \frac{(x-t)^n}{n!}g^{(n+1)}(t)\,\mathrm{d}t$. La preuve est une récurrence sur $n$ avec une intégration par parties du reste (Q10(a)). Si de plus $|g^{(n+1)}| \leqslant M$ au voisinage, on a la majoration $|R_n(x)| \leqslant M\frac{|x|^{n+1}}{(n+1)!}$ (Taylor-Lagrange).

**Série entière de cosinus.** Les dérivées successives de cosinus sont $\cos^{(k)}(x) = \cos(x + k\pi/2)$ ; en 0, seules les dérivées d'ordre pair sont non nulles, $\cos^{(2m)}(0) = (-1)^m$. Comme $\frac{|x|^{n+1}}{(n+1)!} \to 0$ pour tout $x$ fixé, le reste tend vers 0 et $\cos x = \sum_{k=0}^{+\infty} \frac{(-1)^k x^{2k}}{(2k)!}$ sur $\mathbb{R}$ (convergence normale sur tout segment). On admet de même $\sin x = \sum_{k=0}^{+\infty} \frac{(-1)^k x^{2k+1}}{(2k+1)!}$.

**Série entière d'une matrice.** Si les puissances d'une matrice $M$ s'expriment simplement (ici $M^{2n+1} = (-1)^n M$, $M^{2n} = (-1)^{n-1}M^2$), les séries $\sum \frac{M^k}{k!}$ se ramènent à des séries scalaires connues : c'est ce qui donne $\exp(M) = I_3 + \sin(1) M + (1-\cos(1))M^2$ en Q11.

## Partie IV — L'endomorphisme $g = \exp(f)$ : une rotation

**Rappel de cours.** Si $U = (u,v,w)$ est une base orthonormée de $\mathbb{R}^3$, un vecteur orthogonal à $u$ et $v$ est colinéaire à $w$. Le produit mixte $\det(a,b,c) = \langle a \wedge b, c\rangle$ est invariant par permutation circulaire. Une matrice de rotation plane d'angle $\theta$ est $\begin{pmatrix} \cos\theta & -\sin\theta \\ \sin\theta & \cos\theta \end{pmatrix}$ ; elle vérifie ${}^t R R = I$. Une matrice $G$ vérifiant ${}^t G G = I$ est orthogonale : l'endomorphisme associé conserve le produit scalaire.

Ici $g = \exp(f)$ d'après Q11(c) : on calcule son action sur la base orthonormée $U$ et on reconnaît une rotation.

### Q12
> [!INDICATION]
> $u \wedge v$ est orthogonal à $u$ et à $v$ (Q3(f)) : c'est un multiple de $w$. Pour trouver le coefficient, prendre le produit scalaire avec $w$ : $\langle u \wedge v, w\rangle = \det(u,v,w)$, invariant par permutation circulaire, et utiliser $v \wedge w = u$. Même démarche pour $u \wedge w$.

> [!INDICATION]
> Pour $u \wedge w$, le coefficient est $\det(u,w,v) = -\det(u,v,w)$ : penser au signe (antisymétrie du déterminant).

#### Solution
$u \wedge v = \lambda w$ avec $\lambda = \det(u,v,w) = \det(v,w,u) = \langle v \wedge w, u\rangle = \langle u,u\rangle = 1$ :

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
$$\boxed{g(u) = u}$$

$$\boxed{g(v) = \cos(1)\, v + \sin(1)\, w}$$

$$\boxed{g(w) = -\sin(1)\, v + \cos(1)\, w}$$

### Q15
> [!INDICATION]
> (a) Les colonnes de la matrice de $g$ dans $U$ sont les coordonnées de $g(u), g(v), g(w)$ (Q14). (b) Calculer ${}^t G G$ bloc par bloc avec $\cos^2 + \sin^2 = 1$ ; conclure sur la nature de $G$ et de $g$.

> [!INDICATION]
> Reconnaître dans le bloc $2\times2$ une matrice de rotation d'angle 1 ; que vaut son déterminant ?

#### Solution
**a)** D'après Q14 :

$$\boxed{G = \begin{pmatrix} 1 & 0 & 0 \\ 0 & \cos(1) & -\sin(1) \\ 0 & \sin(1) & \cos(1) \end{pmatrix}}$$

**b)** En développant avec $\cos^2(1) + \sin^2(1) = 1$ et les compensations des termes croisés :

$$\boxed{{}^t G\, G = I_3}$$

$G$ est orthogonale : **$g$ est un endomorphisme orthogonal** (il conserve le produit scalaire et la norme). C'est la **rotation d'axe $\mathrm{Vect}(u)$ et d'angle $1$ radian** — cohérent avec $g = \exp(f)$ (Q11(c)).

> [!METHODE]
> Pour reconnaître une isométrie : écrire sa matrice dans une base orthonormée et vérifier ${}^t G G = I$ ; ici la base $U$ fait apparaître un bloc de rotation d'angle 1 dans le plan $(v,w)$ et le vecteur $u$ fixe.

#### Compléments de cours — Partie IV (isométries, rotations)

**Base orthonormée directe.** La famille $U = (u,v,w)$ est orthonormée et vérifie $v \wedge w = u$ : le produit mixte $\det(v,w,u) = \langle v \wedge w, u\rangle = 1$, donc $U$ est directe. Dans une base orthonormée directe, les produits vectoriels se lisent cycliquement : $u \wedge v = w$, $v \wedge w = u$, $w \wedge u = v$ (et l'antisymétrie donne les autres).

**Endomorphismes orthogonaux de l'espace.** Un endomorphisme $g$ conserve le produit scalaire si et seulement si sa matrice $G$ dans une base orthonormée vérifie ${}^t G G = I$ ($G$ orthogonale). En dimension 3, une telle isométrie directe est une rotation d'axe dirigé par son sous-espace fixe de dimension 1 et d'angle donné par le bloc $\begin{pmatrix} \cos\theta & -\sin\theta \\ \sin\theta & \cos\theta \end{pmatrix}$ dans le plan orthogonal.

**Lien avec l'exponentielle.** Q11(c) a montré $g = \exp(f)$ avec $f(x) = u \wedge x$ ; géométriquement, $f$ est (à un facteur près) l'infinitésimal de la rotation d'axe $u$, et $\exp(f)$ est la rotation d'angle 1 — ce que confirme le calcul direct de Q12–Q15.

## Bilan

**Méthodes à retenir**

- **Exercice (probabilités)** : $F_Y(y) = P(g(X) \leqslant y)$ s'obtient en écrivant l'événement sur $X$ comme un intervalle ; $\Phi(-a) = 1 - \Phi(a)$ ; dériver $F_Y$ par morceaux pour la densité (attention à la dérivée de $\sqrt{y-1}$). Changements de variable $t = \sqrt{y-1}$, $y = t^2$ pour ramener aux intégrales de Gauss ($\sqrt{2\pi}$, $\sqrt{\pi}$). Espérance par transfert $E[Y] = \int y f_Y$ ou par linéarité. Valeurs : $\sqrt{2\pi}$, $\sqrt{\pi}$, $\sqrt{2\pi}$, $\frac{\sqrt{\pi}}{2}$, $E[Y] = 2$.
- **Produit vectoriel** : bilinéarité, antisymétrie, $x \wedge y \perp x, y$, $x \wedge a = 0 \iff x \in \mathrm{Vect}(a)$ ($a \neq 0$), double produit vectoriel $x \wedge (y \wedge z) = \langle x,z\rangle y - \langle x,y\rangle z$. Le produit vectoriel n'est pas associatif.
- **Endomorphismes de $\mathbb{R}^3$** : matrice (colonnes = images des vecteurs de la base), théorème du rang, projection ($p^2 = p$, $\mathrm{Im}(p) = \ker(p - \mathrm{id})$), projection orthogonale. Pour $f(x) = u \wedge x$ avec $\|u\| = 1$ : $\ker f = \mathrm{Vect}(u)$, rang 2, $M$ antisymétrique, $\chi_M = X^3 + X$, spectre réel $\{0\}$, non diagonalisable sur $\mathbb{R}$ ; $P = I_3 - u\,{}^t u$ symétrique, spectre $\{0,1\}$, diagonalisable ; **$M^2 = -P$** d'où $M^{2n+1} = (-1)^n M$, $M^{2n+2} = (-1)^n M^2$.
- **Analyse** : Taylor avec reste intégral (récurrence + parties), $\cos^{(k)}(x) = \cos(x + k\pi/2)$, reste $\leqslant \frac{|x|^{n+1}}{(n+1)!}$, série $\cos x = \sum \frac{(-1)^k x^{2k}}{(2k)!}$ ; sur une matrice dont on connaît les puissances : $\exp(M) = I_3 + \sin(1) M + (1-\cos(1)) M^2$.
- **Géométrie** : dans une base orthonormée directe avec $v \wedge w = u$, $f(v) = w$, $f(w) = -v$ ; $g = \exp(f)$ a pour matrice $\begin{pmatrix} 1 & 0 & 0 \\ 0 & \cos 1 & -\sin 1 \\ 0 & \sin 1 & \cos 1 \end{pmatrix}$, orthogonale (${}^t G G = I_3$) : rotation d'axe $\mathrm{Vect}(u)$, d'angle 1.

**Pré-requis à revoir** : lois usuelles et changement de variable en probabilités ; produit vectoriel et déterminant/produit mixte ; rang, projections, réduction des endomorphismes (valeurs propres, diagonalisabilité) ; formule de Taylor, séries entières usuelles ; matrices orthogonales et rotations du plan.

**Questions classiques transposables à d'autres sujets** : exercice Q4–Q6 (loi de $X^2$ et densité associée), Q7/Q10 (intégrales de Gauss généralisées par changement de variable) ; problème Q5 (double produit vectoriel), Q6–Q8 (matrice antisymétrique $x \mapsto u \wedge x$ et puissances), Q9 (spectres), Q10 (Taylor reste intégral), Q11 (exponentielle de matrice), Q15 (reconnaître une rotation via ${}^t G G = I_3$).
