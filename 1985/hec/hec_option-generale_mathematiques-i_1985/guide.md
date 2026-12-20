# HEC Option générale — Mathématiques I 1985 · Corrigé guidé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | mistral-large-4 | high · vitesse non renseignée | non renseignée | — |
| Révision | Claude Haiku 5.5 | max · standard | 20/12/2026 | [voir le diff](https://github.com/knoel99/corriges-concours/commit/af5389d1945507ae453bb9be7e0d72370146a5c2#diff-617b7e85e4c415e6e5a25f0309887cba9127ac5f90e00f95713de7a4cf8d901b) |

## Présentation du sujet

Problème de Mathématiques I du concours HEC, filière Option générale, session 1985 (durée non indiquée sur le sujet). L'objet est la **résolution approchée d'une équation différentielle linéaire du second ordre à conditions aux limites** : on dispose de $a, b$ continues sur $[0,1]$ avec $a(t) \ge 0$, et de $f$ de classe $C^4$ sur $[0,1]$ telle que

$$f''(t) - a(t)f(t) = b(t),$$

$$f(0) = \lambda,$$

$$f(1) = \mu,$$

les deux valeurs aux limites étant notées $\lambda$ et $\mu$, comme dans l'énoncé. On maille $[0,1]$ par $t_k = kh$, $h = \frac{1}{n+1}$, $n > 2$, et on note $M_p(g) = \sup_{[0,1]}\lvert g^{(p)}\rvert$.

**Découpage et notions mobilisées** — trois parties, les parties I et II étant indépendantes :

- **Partie I (Q1–Q3)** : analyse (lemme d'interpolation pour une fonction $C^2$ nulle en deux points, Taylor avec reste intégral, accroissements finis) ; application à l'interpolation affine par morceaux et à la propagation d'une erreur sur les nœuds. Notions : régularité $C^p$, $M_p(g)$, fonction affine par morceaux.
- **Partie II (Q4–Q8)** : algèbre linéaire numérique — système tridiagonal à diagonale dominante ($a_k \ge 2$), algorithme de Thomas (factorisation sans pivot), équivalence avec un système triangulaire, principe de positivité/comparaison. Notions : récurrence, substitution rétrograde, linéarité.
- **Partie III (Q9–Q12)** : schémas aux différences finies — formule de Taylor intégrale à l'ordre 3, erreur de troncature locale en $h^4$, puis erreur globale par propagation via la partie II. Notion centrale : convergence en $O(h^2)$ du schéma.

**Difficulté et gestion du temps.** Douze questions de longueur inégale : Q1 et Q5 sont les seules vraiment techniques ; Q6–Q8 sont des récurrences courtes ; Q9 est un calcul de routine si l'on suit l'indication de l'énoncé (fonction auxiliaire $F$) ; Q12 ne tient que parce que $(n+1)h = 1$. **Questions abordables à ne pas laisser passer** : Q2, Q3 (conséquences directes de Q1), Q4, Q6, Q10, Q11 (mise en œuvre mécanique de la partie II). La partie II étant indépendante, on peut y prendre des points même si la partie I bloque.

## Partie I — Approximation de f par une fonction affine par morceaux

Cette partie établit un **lemme d'interpolation** (Q1) qui sert deux fois : pour borner l'écart entre $f$ et son interpolée affine par morceaux $\varphi_h$ (Q2), puis pour propager une erreur $\delta_h$ sur les valeurs nodales (Q3). Notations : $\xi = \alpha$ et $\eta = \beta$ désignent les points de l'énoncé où $g$ s'annule ; $\varphi_h$ est l'interpolée affine de $f$ aux nœuds (notée $\psi_h$ dans l'énoncé), et $\widetilde\varphi_h$ celle des $u_k$ (notée $\varphi_h$ dans l'énoncé).

**Rappel de cours.** Formule de Taylor avec reste intégral : si $g$ est $C^2$ sur un segment contenant $\xi$ et $t$, alors $g(t) = g(\xi) + g'(\xi)(t-\xi) + \int_\xi^t (t-s)g''(s)\,\mathrm{d}s$. Théorème des accroissements finis : si $G$ est continue sur $[u,v]$ et dérivable sur $]u,v[$, il existe $c \in ]u,v[$ tel que $G(v)-G(u) = G'(c)(v-u)$.

### Q1
> [!INDICATION]
> Pour la continuité en $\xi$, reconnaître un taux d'accroissement : $G(t) = \frac{g(t)}{t-\xi}$ et $g(\xi)=0$, donc la limite en $\xi$ fait intervenir $g'(\xi)$.

> [!INDICATION]
> Pour la dérivée, exprimer $g(t)$ et $g'(t)$ par Taylor avec reste intégral en $\xi$, et combiner pour faire apparaître $\int_\xi^t (s-\xi)g''(s)\,\mathrm{d}s$ au numérateur de $G'(t)$.

> [!INDICATION]
> En $\xi$ : utiliser Taylor–Young à l'ordre 2 pour la dérivabilité, et la continuité de $g''$ pour la continuité de $G'$. Majorer chaque intégrale par $M_2(g)$ fois l'aire du triangle.

#### Solution

**I.1(a).** Pour $t \neq \xi$, $G$ est continue comme quotient de fonctions continues, à dénominateur non nul. En $\xi$, comme $g(\xi) = 0$,

$$\lim_{t\to\xi} G(t) = \lim_{t\to\xi} \frac{g(t)-g(\xi)}{t-\xi} = g'(\xi) = G(\xi),$$

donc **$G$ est continue sur $[0,1]$**.

Pour $t \neq \xi$, $G$ est dérivable et

$$G'(t) = \frac{g'(t)(t-\xi) - g(t)}{(t-\xi)^2}.$$

La formule de Taylor avec reste intégral en $\xi$ donne $g(t) = g'(\xi)(t-\xi) + \int_\xi^t (t-s)g''(s)\,\mathrm{d}s$ et $g'(t) = g'(\xi) + \int_\xi^t g''(s)\,\mathrm{d}s$, d'où

$$g'(t)(t-\xi) - g(t) = \int_\xi^t (s-\xi)\,g''(s)\,\mathrm{d}s,$$

puis

$$G'(t) = \frac{1}{(t-\xi)^2}\int_\xi^t (s-\xi)\,g''(s)\,\mathrm{d}s.$$

On en déduit

$$\lvert G'(t)\rvert \le \frac{M_2(g)}{(t-\xi)^2}\int_\xi^t \lvert s-\xi\rvert\,\mathrm{d}s = \frac{M_2(g)}{2},$$

car $\int_\xi^t \lvert s-\xi\rvert\,\mathrm{d}s = \frac{(t-\xi)^2}{2}$.

En $\xi$, Taylor–Young à l'ordre 2 donne

$$G'(\xi) = \lim_{t\to\xi}\frac{G(t)-G(\xi)}{t-\xi} = \lim_{t\to\xi}\frac{g(t)-g'(\xi)(t-\xi)}{(t-\xi)^2} = \frac{g''(\xi)}{2}.$$

De plus $G'(t) \to \frac{g''(\xi)}{2}$ quand $t \to \xi$ : écrire $g''(s) = g''(\xi) + \omega(s)$ avec $\omega(s)\to 0$ dans l'expression intégrale de $G'(t)$. Donc **$G$ est de classe $C^1$ sur $[0,1]$**, et pour tout $t \in [0,1]$,

$$\boxed{\lvert G'(t)\rvert \le \frac{M_2(g)}{2}}.$$

**I.1(b).** On a $G(\eta) = \frac{g(\eta)}{\eta-\xi} = 0$. Soit $t \in [0,1]$. Si $t = \eta$, $g(t)=0$ et le résultat est vrai. Si $t \neq \eta$, les accroissements finis appliqués à $G$ entre $t$ et $\eta$ donnent un $c$ entre $t$ et $\eta$ tel que

$$G(t) = G(t) - G(\eta) = G'(c)(t-\eta),$$

d'où $\lvert G(t)\rvert \le \frac{M_2(g)}{2}\lvert t-\eta\rvert$. Comme $g(t) = G(t)(t-\xi)$, on conclut

$$\boxed{\lvert g(t)\rvert \le \frac{1}{2}\,\lvert (t-\xi)(t-\eta)\rvert\,M_2(g)}.$$

> [!METHODE]
> Lemme d'interpolation : pour borner une fonction $C^2$ qui s'annule en deux points $\xi,\eta$, on divise par $(t-\xi)$, on borne la dérivée du quotient par $M_2/2$, puis on applique les accroissements finis entre $t$ et le second point d'annulation.

> [!PIEGE]
> Ne pas oublier de justifier la classe $C^1$ en $\xi$ : la dérivabilité du quotient en $\xi$ ne va pas de soi, elle vient de Taylor–Young à l'ordre 2 (hypothèse $C^2$ essentielle).

### Q2
> [!INDICATION]
> Appliquer le lemme de I.1(b) sur chaque segment $[t_k, t_{k+1}]$ à la fonction $g = f - \varphi_h$, qui y est $C^2$ et s'annule aux deux extrémités.

> [!INDICATION]
> Il reste à majorer $\lvert (t-t_k)(t-t_{k+1})\rvert$ sur le segment : penser au sommet de la parabole.

#### Solution

Soit $t \in [t_k, t_{k+1}]$. Posons $g = f - \varphi_h$ sur ce segment : $g$ est $C^2$, $g(t_k) = g(t_{k+1}) = 0$, et $g'' = f''$ car $\varphi_h$ est affine. La preuve de Q1 s'applique sur tout segment, donc

$$\lvert f(t) - \varphi_h(t)\rvert \le \frac{1}{2}\,\lvert (t-t_k)(t-t_{k+1})\rvert\,M_2(f).$$

Or $\lvert (t-t_k)(t-t_{k+1})\rvert \le \left(\frac{t_{k+1}-t_k}{2}\right)^2 = \frac{h^2}{4}$ (maximum atteint au milieu du segment). D'où, pour tout $t \in [0,1]$,

$$\boxed{\lvert f(t) - \varphi_h(t)\rvert \le \frac{h^2}{8}\,M_2(f)}.$$

> [!METHODE]
> L'erreur d'interpolation affine par morceaux se lit segment par segment : c'est un lemme local + le pas $h$. Le facteur $\frac{1}{8}$ vient du $\frac{1}{2}$ du lemme et du $\frac{h^2}{4}$ du produit.

### Q3
> [!INDICATION]
> Décomposer $f - \widetilde\varphi_h = (f - \varphi_h) + (\varphi_h - \widetilde\varphi_h)$ et utiliser Q2 pour le premier terme.

> [!INDICATION]
> Le second terme est affine par morceaux et vaut $u_k - f(t_k)$ aux nœuds : une fonction affine sur un segment est majorée en module par ses valeurs aux extrémités.

#### Solution

Sur $[t_k, t_{k+1}]$, $\widetilde\varphi_h - \varphi_h$ est affine, égale à $u_k - f(t_k)$ en $t_k$ et à $u_{k+1} - f(t_{k+1})$ en $t_{k+1}$ ; donc pour tout $t$ de ce segment, avec $\delta_h = \sup_{0\le k\le n+1}\lvert f(t_k) - u_k\rvert$,

$$\lvert \widetilde\varphi_h(t) - \varphi_h(t)\rvert \le \delta_h.$$

Avec Q2 :

$$\lvert f(t) - \widetilde\varphi_h(t)\rvert \le \frac{h^2}{8}M_2(f) + \delta_h \le \frac{h^2}{2}M_2(f) + \delta_h,$$

d'où

$$\boxed{\lvert f(t) - \widetilde\varphi_h(t)\rvert \le \frac{h^2}{2}\,M_2(f) + \delta_h}.$$

L'énoncé imprime cette borne sans le terme $\delta_h$ dans l'inégalité : sans lui, elle serait fausse dès que les $u_k$ s'écartent des $f(t_k)$ ; on la démontre donc avec $+\delta_h$.

> [!METHODE]
> **Stabilité de l'interpolation affine par morceaux** : une erreur $\delta_h$ sur les nœuds ne cause qu'une erreur $\delta_h$ (au plus) sur toute la fonction — c'est ce qui rend exploitable le calcul approché des $u_k$ en partie III.

## Partie II — Algorithme de résolution d'un système linéaire

Cette partie, indépendante de la partie I, construit l'**algorithme de Thomas** pour le système tridiagonal (1)

$$\begin{cases}
a_1 u_1 - u_2 = b_1 \\
-u_1 + a_2 u_2 - u_3 = b_2 \\
\quad\vdots \\
-u_{k-1} + a_k u_k - u_{k+1} = b_k \\
\quad\vdots \\
-u_{n-1} + a_n u_n = b_n
\end{cases}$$

avec $a_k \ge 2$ (convention $u_0 = u_{n+1} = 0$), et en établit le **principe de comparaison** qui servira en III.4.

**Rappel de cours.** Élimination de Gauss sans pivot sur une matrice tridiagonale = algorithme de Thomas : on cherche à transformer (1) en un système triangulaire $u_k - c_k u_{k+1} = d_k$ en substituant, dans l'équation $k$, l'expression de $u_{k-1}$ tirée de l'équation $k-1$. La diagonale dominante ($a_k \ge 2$) garantit que les pivots $a_k - c_{k-1}$ restent $\ge 1$. Principe de comparaison : si la matrice est à diagonale positive et coefficients extra-diagonaux négatifs (M-matrice), un second membre positif donne une solution positive.

### Q4
> [!INDICATION]
> Démontrer par récurrence que $c_k \in ]0,1]$ : l'initialisation $c_1 = 1/a_1$ est immédiate, et l'hérédité n'utilise que $a_{k+1} \ge 2$.

#### Solution

Initialisation : $c_1 = \frac{1}{a_1} \in \left]0,\frac{1}{2}\right] \subset \left]0,1\right]$. Hérédité : si $c_k \in \left]0,1\right]$, alors $a_{k+1} - c_k \ge 2 - 1 = 1$, donc

$$c_{k+1} = \frac{1}{a_{k+1} - c_k} \in \left]0,1\right].$$

Par récurrence, la suite $(c_k)$ est bien définie et vérifie, pour tout $k \in [1,n]$,

$$\boxed{0 < c_k \le 1}.$$

### Q5
> [!INDICATION]
> Montrer l'équivalence entre (1) et le système triangulaire $u_k - c_k u_{k+1} = d_k$ ($1 \le k \le n$, $u_{n+1}=0$), par récurrence dans les deux sens : substituer $u_{k-1} = d_{k-1} + c_{k-1}u_k$ dans l'équation $k$ de (1).

> [!INDICATION]
> Utiliser $c_k(a_k - c_{k-1}) = 1$ et la définition $d_k = (b_k + d_{k-1})c_k$. Conclure par la substitution rétrograde sur le système triangulaire.

#### Solution

**De (1) vers (T).** Récurrence sur $k$. Pour $k=1$ : $a_1 u_1 - u_2 = b_1$ et $c_1 = \frac{1}{a_1}$, donc

$$u_1 - c_1 u_2 = c_1 b_1 = d_1.$$

Si $u_{k-1} - c_{k-1}u_k = d_{k-1}$, la $k$-ième équation de (1), avec $u_{k-1} = d_{k-1} + c_{k-1}u_k$, donne

$$(a_k - c_{k-1})u_k - u_{k+1} = b_k + d_{k-1}.$$

Comme $c_k(a_k - c_{k-1}) = 1$, on obtient $u_k - c_k u_{k+1} = c_k(b_k + d_{k-1}) = d_k$.

**De (T) vers (1).** Si (T) est vérifié, $u_{k-1} = d_{k-1} + c_{k-1}u_k$ et $u_k - c_k u_{k+1} = d_k = (b_k + d_{k-1})c_k$ se réécrivent $(a_k - c_{k-1})u_k - u_{k+1} = b_k + d_{k-1}$, d'où

$$-u_{k-1} + a_k u_k - u_{k+1} = b_k.$$

Par récurrence, (T) entraîne (1). Le système triangulaire (T) admet une solution unique par substitution rétrograde. **Le système (1) admet donc une solution et une seule**, donnée pour $1 \le k \le n-1$ par

$$\boxed{u_n = d_n}$$

$$\boxed{u_k = d_k + c_k u_{k+1}}.$$

> [!METHODE]
> Algorithme de Thomas : les suites $(c_k)$ (coefficients de la factorisation) et $(d_k)$ (second membre transformé) se calculent en un balayage avant ; la solution se reconstruit en un balayage arrière. C'est l'élimination de Gauss sans pivot, justifiée ici par la diagonale dominante.

> [!PIEGE]
> L'équivalence (1) ⇔ (T) se prouve dans les **deux sens** (ou bien : (T) a une unique solution et on vérifie qu'elle satisfait (1)). Se contenter d'un seul sens ne prouve pas l'existence pour (1).

### Q6
> [!INDICATION]
> Montrer d'abord que tous les $d_k$ sont positifs ou nuls, par récurrence sur $k$ en utilisant $c_k > 0$.

#### Solution

On a $c_k > 0$. D'abord $d_1 = b_1 c_1 \ge 0$ ; si $d_k \ge 0$, alors $d_{k+1} = (b_{k+1}+d_k)c_{k+1} \ge 0$ puisque $b_{k+1} \ge 0$. Donc $d_k \ge 0$ pour tout $k$. Alors $u_n = d_n \ge 0$ et, par récurrence rétrograde pour tout $k$,

$$\boxed{u_k = d_k + c_k u_{k+1} \ge 0}.$$

> [!METHODE]
> Principe de positivité : pour une matrice tridiagonale à diagonale positive et termes extra-diagonaux négatifs (et diagonale dominante), second membre positif ⇒ solution positive. On s'en resservira en Q8 et en III.4.

### Q7
> [!INDICATION]
> Avec $b_k = 1$, chercher une borne simple de $d_k$ par récurrence (une borne affine en $k$ suffit, utiliser $c_{k+1} \le 1$).

> [!INDICATION]
> Ensuite, sommer la relation rétrograde $u_k = d_k + c_k u_{k+1}$ : utiliser Q6 ($u_{k+1} \ge 0$) et $c_k \le 1$ pour obtenir $u_k \le \sum_{j=k}^n d_j$.

#### Solution

Montrons par récurrence que $d_k \le k$ : $d_1 = c_1 \le \frac{1}{2} \le 1$, et si $d_k \le k$ alors, comme $c_{k+1} \le 1$,

$$d_{k+1} = (1 + d_k)c_{k+1} \le 1 + d_k \le k+1.$$

D'après Q6, $u_k \ge 0$, donc $u_k = d_k + c_k u_{k+1} \le d_k + u_{k+1}$, d'où

$$u_k \le \sum_{j=k}^{n} d_j \le \sum_{j=1}^{n} j = \frac{n(n+1)}{2} \le \frac{(n+1)^2}{2}.$$

Finalement, pour tout $k \in [1,n]$,

$$\boxed{0 \le u_k \le \frac{(n+1)^2}{2}}.$$

> [!PIEGE]
> Pour majorer $c_k u_{k+1} \le u_{k+1}$, il faut savoir que $u_{k+1} \ge 0$ : c'est exactement Q6. Sans positivité, l'inégalité $c_k \le 1$ ne suffit pas.

### Q8
> [!INDICATION]
> Poser $B = \sup\lvert b_k\rvert$ et encadrer le vecteur $b$ entre $-B$ et $B$ (second membre constant). Utiliser la linéarité : la solution pour le second membre constant $B$ est $B$ fois la solution de Q7.

> [!INDICATION]
> Appliquer le principe de positivité (Q6) aux seconds membres $b + B$ et $B - b$, qui sont positifs, pour encadrer $u$ entre $-Bw$ et $Bw$.

#### Solution

Posons $B = \sup_{1\le k\le n}\lvert b_k\rvert$. Si $B=0$, alors $u=0$ par unicité. Sinon, soit $w$ la solution de (1) pour $b_k = 1$ : Q7 donne $0 \le w_k \le \frac{(n+1)^2}{2}$. Par linéarité, $Bw$ est solution pour le second membre constant $B$. Les seconds membres $b+B$ et $B-b$ sont à coefficients $\ge 0$, donc par Q6 les solutions $u + Bw$ et $Bw - u$ sont à coefficients $\ge 0$. Ainsi $-Bw \le u \le Bw$, d'où

$$\boxed{\sup_{1\le k\le n}\lvert u_k\rvert \le \frac{(n+1)^2}{2}\sup_{1\le k\le n}\lvert b_k\rvert}.$$

> [!METHODE]
> **Principe de comparaison** : encadrer le second membre, utiliser la linéarité et la positivité. C'est la norme $\infty$ de la matrice inverse qui vaut ici au plus $\frac{(n+1)^2}{2}$ — c'est ce facteur qui propagera l'erreur de troncature en III.4.

## Partie III — Obtention de valeurs approchées de f aux points t_k

Cette partie met en œuvre le **schéma aux différences finies centrées** d'ordre 2 pour l'équation $f'' - af = b$ : on quantifie d'abord l'erreur de troncature locale (Q9, Q10), on construit les valeurs approchées $u_k$ par la partie II (Q11), puis on conclut à la convergence globale en $h^2$ (Q12).

**Rappel de cours.** Différence finie centrée : $f(t+h) + f(t-h) - 2f(t) = h^2 f''(t) + \frac{h^4}{12}f^{(4)}(\theta)$. Taylor avec reste intégral à l'ordre 3 : si $F(0)=F'(0)=F''(0)=0$, alors $F(x) = \int_0^x \frac{(x-s)^2}{2}F'''(s)\,\mathrm{d}s$. Convergence d'un schéma : erreur globale = erreur d'interpolation + norme de l'inverse du système discret × erreur de troncature.

### Q9
> [!INDICATION]
> Suivre l'indication de l'énoncé : poser $F(x) = f(t+x)+f(t-x)-2f(t)-x^2f''(t)$ sur $[-h,h]$, calculer $F, F', F'', F'''$ et leurs valeurs en $0$.

> [!INDICATION]
> Majorer $\lvert F'''(x)\rvert$ à l'aide de $M_4(f)$ en écrivant $f'''(t+x)-f'''(t-x)$ comme une intégrale de $f^{(4)}$, puis appliquer Taylor avec reste intégral à l'ordre 3 en $0$. Ne pas oublier que $F$ est paire.

#### Solution

Soit $F(x) = f(t+x) + f(t-x) - 2f(t) - x^2 f''(t)$ sur $[-h,h]$. $F$ est $C^4$ et paire, et

$$F'(x) = f'(t+x) - f'(t-x) - 2x f''(t),$$

$$F''(x) = f''(t+x) + f''(t-x) - 2f''(t),$$

$$F'''(x) = f'''(t+x) - f'''(t-x),$$

d'où $F(0)=F'(0)=F''(0)=0$. De plus

$$F'''(x) = \int_{t-x}^{t+x} f^{(4)}(s)\,\mathrm{d}s,$$

donc

$$\lvert F'''(x)\rvert \le 2\lvert x\rvert\,M_4(f).$$

Taylor avec reste intégral à l'ordre 3 en $0$ :

$$F(x) = \int_0^x \frac{(x-s)^2}{2}\,F'''(s)\,\mathrm{d}s.$$

Pour $x \ge 0$ :

$$\lvert F(x)\rvert \le M_4(f)\int_0^x (x-s)^2 s\,\mathrm{d}s = \frac{M_4(f)\,x^4}{12},$$

puis, $F$ étant paire, $\lvert F(x)\rvert \le \frac{M_4(f)\lvert x\rvert^4}{12}$ pour tout $x \in [-h,h]$. En $x = h$ :

$$\boxed{\left\lvert f(t+h) + f(t-h) - 2f(t) - h^2 f''(t)\right\rvert \le \frac{h^4}{12}\,M_4(f)}.$$

> [!METHODE]
> Pour quantifier $f(t+h)+f(t-h)-2f(t)-h^2f''(t)$, penser fonction auxiliaire paire dont les trois premières dérivées s'annulent en 0 : le reste intégral ne fait intervenir que $F'''$, majorée par $M_4$. Le $\frac{1}{12}$ vient de $\int_0^1 u(1-u)^2\,\mathrm{d}u = \frac{1}{12}$.

### Q10
> [!INDICATION]
> Appliquer Q9 en $t = t_k$ pour $1 \le k \le n$ (vérifier que $[t_k-h, t_k+h] \subset [0,1]$), puis remplacer $f''(t_k)$ grâce à l'équation différentielle.

#### Solution

Pour $1 \le k \le n$, Q9 en $t = t_k$ donne

$$f(t_{k-1}) + f(t_{k+1}) - 2f(t_k) - h^2 f''(t_k) = \varepsilon_k,$$

$$\lvert \varepsilon_k\rvert \le \frac{h^4}{12}M_4(f).$$

Comme $f''(t_k) = a(t_k)f(t_k) + b(t_k)$ :

$$\boxed{f(t_{k-1}) - \bigl(2 + h^2 a(t_k)\bigr)f(t_k) + f(t_{k+1}) = h^2 b(t_k) + \varepsilon_k}.$$

> [!PIEGE]
> C'est la relation (2) de l'énoncé multipliée par $-1$ : le signe devant $h^2 b(t_k)$ vient de $f'' - af = b$, et le résidu $\varepsilon_k$ est l'opposé de celui de (2), de même borne. Ne pas le perdre : il sera le second membre de III.4.

### Q11
> [!INDICATION]
> Remplacer (2) par le système discret $-u_{k-1} + (2+h^2a(t_k))u_k - u_{k+1} = -h^2 b(t_k)$ avec $u_0 = \lambda$, $u_{n+1} = \mu$ ; vérifier que $a_k = 2 + h^2 a(t_k) \ge 2$ grâce à $a(t_k) \ge 0$.

> [!INDICATION]
> Passer les termes de bord au second membre ($b'_1 = \lambda - h^2b(t_1)$, $b'_n = \mu - h^2b(t_n)$) et dérouler l'algorithme de la partie II (Q4–Q5).

#### Solution

On pose $a_k = 2 + h^2 a(t_k) \ge 2$ (car $a(t_k) \ge 0$) et on approche (2), pour $1 \le k \le n$, par

$$-u_{k-1} + a_k u_k - u_{k+1} = -h^2 b(t_k),$$

avec $u_0 = \lambda$ et $u_{n+1} = \mu$ connus. Les inconnues $u_1,\ldots,u_n$ forment un système de la forme (1) de la partie II, de second membre

$$b'_1 = \lambda - h^2 b(t_1),$$

$$b'_k = -h^2 b(t_k),$$

$$b'_n = \mu - h^2 b(t_n),$$

avec $b'_k = -h^2 b(t_k)$ pour $2 \le k \le n-1$. On applique l'algorithme de Thomas : balayage avant

$$c_1 = \frac{1}{a_1},$$

$$c_{k+1} = \frac{1}{a_{k+1}-c_k},$$

$$d_1 = b'_1 c_1,$$

$$d_{k+1} = (b'_{k+1} + d_k)c_{k+1},$$

puis balayage arrière pour $k = n-1,\ldots,1$ :

$$u_n = d_n,$$

$$u_k = d_k + c_k u_{k+1}.$$

La suite $(u_0,\ldots,u_{n+1})$ est entièrement construite.

### Q12
> [!INDICATION]
> Poser $e_k = f(t_k) - u_k$ ; montrer que $e_0 = e_{n+1} = 0$ et que $(e_1,\ldots,e_n)$ vérifie un système de la forme (1) de la partie II, de second membre $-\varepsilon_k$. Appliquer Q8.

> [!INDICATION]
> Le facteur $(n+1)^2$ se simplifie avec $h^4$ grâce à $(n+1)h = 1$ : c'est le cœur du calcul. Conclure avec Q2–Q3 pour tout $t \in [0,1]$.

#### Solution

Posons $e_k = f(t_k) - u_k$. On a $e_0 = e_{n+1} = 0$ et, pour $1 \le k \le n$, en soustrayant le système discret de (2) :

$$-e_{k-1} + a_k e_k - e_{k+1} = -\varepsilon_k.$$

C'est un système de la forme (1), avec $a_k \ge 2$ et $\sup\lvert \varepsilon_k\rvert \le \frac{h^4}{12}M_4(f)$. Par Q8 :

$$\sup_{1\le k\le n}\lvert e_k\rvert \le \frac{(n+1)^2}{2}\cdot\frac{h^4}{12}M_4(f) = \frac{h^2}{24}M_4(f),$$

car $(n+1)h = 1$. Donc

$$\boxed{\delta_h = \sup_{0\le k\le n+1}\lvert f(t_k)-u_k\rvert \le \frac{h^2}{24}\,M_4(f)}.$$

Enfin, pour tout $t \in [0,1]$, avec Q2 et Q3 (borne fine) :

$$\lvert f(t) - \widetilde\varphi_h(t)\rvert \le \frac{h^2}{8}M_2(f) + \delta_h \le h^2\left(\frac{M_2(f)}{8} + \frac{M_4(f)}{24}\right),$$

d'où, avec $A = \frac{M_2(f)}{8} + \frac{M_4(f)}{24}$,

$$\boxed{\lvert f(t) - \widetilde\varphi_h(t)\rvert \le A\,h^2}.$$

> [!METHODE]
> **Convergence d'un schéma aux différences finies** : erreur de troncature locale (ici $\frac{h^4}{12}M_4$ par équation) × norme de l'inverse du système discret (ici $\frac{(n+1)^2}{2} = \frac{1}{2h^2}$) = erreur nodale en $\frac{h^2}{24}M_4$, à laquelle s'ajoute l'erreur d'interpolation $\frac{h^2}{8}M_2$. Le produit $(n+1)^2 h^4 = h^2$ est ce qui fait « gagner » deux ordres.

> [!PIEGE]
> Ne pas oublier les conditions de bord : $e_0 = e_{n+1} = 0$ est ce qui permet d'appliquer la partie II au vecteur $(e_1,\ldots,e_n)$.

## Bilan

**Méthodes à retenir**

- Lemme d'interpolation (I.1) : quotient $g/(t-\xi)$ prolongé par $g'(\xi)$, Taylor intégral, accroissements finis ; erreur d'interpolation affine par morceaux $\frac{h^2}{8}M_2(f)$ (I.2), stabilité aux nœuds (I.3).
- Algorithme de Thomas pour un système tridiagonal à diagonale dominante (II.1–II.2) : balayages avant/arrière, unicité ; principe de positivité (II.3) et de comparaison (II.5), borne $\frac{(n+1)^2}{2}\sup\lvert b_k\rvert$. Le cas $b_k=1$ se traite par $d_k \le k$ (II.4).
- Schéma aux différences finies centrées (III) : erreur de troncature locale $\frac{h^4}{12}M_4$ par Taylor intégral sur la fonction auxiliaire paire $F$ (III.1) ; construction des $u_k$ par la partie II (III.3) ; convergence globale $\lvert f - \widetilde\varphi_h\rvert_\infty \le A h^2$, $A = \frac{M_2(f)}{8} + \frac{M_4(f)}{24}$ (III.4).

**Pré-requis à revoir** : formules de Taylor (Young, reste intégral) et accroissements finis ; récurrence et substitution rétrograde ; systèmes tridiagonaux et élimination de Gauss ; principe de comparaison des M-matrices ; ordre d'un schéma aux différences finies.

**Questions classiques transposables à d'autres sujets** : Q1 (lemme d'interpolation, très classique), Q5 (Thomas), Q6/Q8 (positivité et comparaison), Q9 (différence finie centrée à l'ordre 4), Q12 (propagation d'erreur et facteur $(n+1)^2h^4 = h^2$).

**Notations** : $f(0) = \lambda$ et $f(1) = \mu$, comme dans l'énoncé ; $\alpha$ et $\beta$ sont les bornes de la partie I, notées $\xi$ et $\eta$ dans cette correction.
