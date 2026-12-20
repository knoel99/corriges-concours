# HEC Option générale — Mathématiques I 1985 · Corrigé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | mistral-large-4 | high · vitesse non renseignée | non renseignée | — |
| Révision | Claude Haiku 5.5 | max · standard | 20/12/2026 | [voir le diff](https://github.com/knoel99/corriges-concours/commit/af5389d1945507ae453bb9be7e0d72370146a5c2#diff-94c947dd01ee9338f0cad3dc92a024860908a67eea7c903e4364d5aad0079da0) |

## Présentation du sujet

Problème de Mathématiques I du concours HEC, filière Option générale, session 1985 : la **résolution approchée d'une équation différentielle linéaire du second ordre à conditions aux limites**, par un schéma aux différences finies.

**Cadre commun.** Soient $a$ et $b$ des fonctions à valeurs réelles continues sur $[0,1]$, avec $a(t) \ge 0$ pour tout $t \in [0,1]$, et $f$ une fonction réelle de classe $C^4$ sur $[0,1]$ telle que, pour tout $t \in [0,1]$,

$$f''(t) - a(t)f(t) = b(t)$$

avec $f(0) = \lambda$ et $f(1) = \mu$ (réels donnés, notés ainsi dans l'énoncé). On introduit la subdivision $(t_0, t_1, \ldots, t_{n+1})$ à pas constant $h = \frac{1}{n+1}$ de $[0,1]$, où $n > 2$ est un entier, soit $t_k = kh$. Pour toute fonction $g$ de classe $C^p$ sur $[0,1]$, on pose

$$M_p(g) = \sup_{t\in[0,1]} \lvert g^{(p)}(t)\rvert.$$

- **Partie I** : un lemme d'interpolation (Q1), l'erreur d'approximation de $f$ par la fonction affine par morceaux $\varphi_h$ interpolant $f$ aux nœuds (Q2), puis la propagation d'une erreur $\delta_h$ commise sur les valeurs nodales (Q3).
- **Partie II** (indépendante de la partie I) : l'algorithme de Thomas pour un système tridiagonal à diagonale dominante ($a_k \ge 2$) — construction de coefficients $c_k \in ]0,1]$ (Q4), équivalence avec un système triangulaire, existence et unicité (Q5), positivité (Q6), et les bornes $\lvert u_k\rvert \le \frac{(n+1)^2}{2}\sup\lvert b_k\rvert$ (Q7, Q8).
- **Partie III** : le schéma aux différences finies centrées, d'ordre 2 (Q9, Q10), la construction des valeurs approchées $u_k$ à l'aide de la partie II (Q11), et la **convergence globale** $\lvert f(t) - \widetilde\varphi_h(t)\rvert \le A h^2$ avec $A = \frac{M_2(f)}{8} + \frac{M_4(f)}{24}$ (Q12).

## Partie I — Approximation de f par une fonction affine par morceaux

### Q1
#### Solution

**I.1(a).** On note $\xi = \alpha$ et $\eta = \beta$ ; $g$ s'annule en ces deux points. Pour $t \neq \xi$, $G$ est continue comme quotient de fonctions continues, à dénominateur non nul. En $\xi$, comme $g(\xi) = 0$,

$$\lim_{t\to\xi} G(t) = \lim_{t\to\xi} \frac{g(t)-g(\xi)}{t-\xi} = g'(\xi) = G(\xi),$$

donc **$G$ est continue sur $[0,1]$**.

Pour $t \neq \xi$, $G$ est dérivable et

$$G'(t) = \frac{g'(t)(t-\xi) - g(t)}{(t-\xi)^2}.$$

La formule de Taylor avec reste intégral en $\xi$ donne $g(t) = g'(\xi)(t-\xi) + \int_\xi^t (t-s)g''(s)\,\mathrm{d}s$ et $g'(t) = g'(\xi) + \int_\xi^t g''(s)\,\mathrm{d}s$, d'où

$$g'(t)(t-\xi) - g(t) = \int_\xi^t (s-\xi)\,g''(s)\,\mathrm{d}s,$$

puis

$$G'(t) = \frac{1}{(t-\xi)^2}\int_\xi^t (s-\xi)\,g''(s)\,\mathrm{d}s.$$

On en déduit, en majorant $\lvert g''\rvert$ par $M_2(g)$,

$$\lvert G'(t)\rvert \le \frac{M_2(g)}{(t-\xi)^2}\int_\xi^t \lvert s-\xi\rvert\,\mathrm{d}s = \frac{M_2(g)}{2}.$$

En $\xi$, la formule de Taylor–Young à l'ordre 2 ($g$ est $C^2$) donne

$$G'(\xi) = \lim_{t\to\xi}\frac{G(t)-G(\xi)}{t-\xi} = \lim_{t\to\xi}\frac{g(t)-g'(\xi)(t-\xi)}{(t-\xi)^2} = \frac{g''(\xi)}{2}.$$

De plus $G'(t) \to \frac{g''(\xi)}{2}$ quand $t \to \xi$ (écrire $g''(s) = g''(\xi) + \omega(s)$ avec $\omega(s) \to 0$ dans l'intégrale ci-dessus) : **$G$ est de classe $C^1$ sur $[0,1]$**, et pour tout $t \in [0,1]$,

$$\boxed{\lvert G'(t)\rvert \le \frac{M_2(g)}{2}}.$$

**I.1(b).** On a $G(\eta) = \frac{g(\eta)}{\eta-\xi} = 0$. Soit $t \in [0,1]$. Si $t = \eta$, alors $g(t) = 0$ et l'inégalité cherchée est vraie. Si $t \neq \eta$, le théorème des accroissements finis appliqué à $G$ (de classe $C^1$) entre $t$ et $\eta$ fournit un réel $c$ entre $t$ et $\eta$ tel que

$$G(t) = G(t) - G(\eta) = G'(c)(t-\eta),$$

d'où $\lvert G(t)\rvert \le \frac{M_2(g)}{2}\lvert t-\eta\rvert$. Comme $g(t) = G(t)(t-\xi)$, on conclut que pour tout $t \in [0,1]$,

$$\boxed{\lvert g(t)\rvert \le \frac{1}{2}\,\lvert (t-\xi)(t-\eta)\rvert\,M_2(g)}.$$

### Q2
#### Solution

**I.2.** Ici $\varphi_h$ désigne l'interpolée affine par morceaux de $f$ aux nœuds (notée $\psi_h$ dans l'énoncé) ; $\widetilde\varphi_h$ sera celle des $u_k$ (notée $\varphi_h$ dans l'énoncé). Soit $t \in [t_k, t_{k+1}]$ avec $0 \le k \le n$. Posons $g = f - \varphi_h$ sur $[t_k, t_{k+1}]$ : $g$ est de classe $C^2$ sur ce segment, $g(t_k) = g(t_{k+1}) = 0$, et $g'' = f''$ puisque $\varphi_h$ y est affine. La preuve de Q1 s'applique sur tout segment : avec $\xi = t_k$ et $\eta = t_{k+1}$,

$$\lvert f(t) - \varphi_h(t)\rvert \le \frac{1}{2}\,\lvert (t-t_k)(t-t_{k+1})\rvert\,M_2(f).$$

Or $\lvert (t-t_k)(t-t_{k+1})\rvert \le \left(\frac{t_{k+1}-t_k}{2}\right)^2 = \frac{h^2}{4}$, le maximum du produit étant atteint au milieu du segment. Donc, pour tout $t \in [0,1]$,

$$\boxed{\lvert f(t) - \varphi_h(t)\rvert \le \frac{h^2}{8}\,M_2(f)}.$$

### Q3
#### Solution

**I.3.** Sur $[t_k, t_{k+1}]$, la fonction $\widetilde\varphi_h - \varphi_h$ est affine et vaut $u_k - f(t_k)$ en $t_k$, $u_{k+1} - f(t_{k+1})$ en $t_{k+1}$. Une fonction affine sur un segment atteint son maximum de module en une extrémité, donc pour tout $t \in [t_k, t_{k+1}]$, avec $\delta_h = \sup_{0\le k\le n+1}\lvert f(t_k) - u_k\rvert$,

$$\lvert \widetilde\varphi_h(t) - \varphi_h(t)\rvert \le \delta_h.$$

Avec Q2, pour tout $t \in [0,1]$,

$$\lvert f(t) - \widetilde\varphi_h(t)\rvert \le \lvert f(t)-\varphi_h(t)\rvert + \lvert \varphi_h(t)-\widetilde\varphi_h(t)\rvert \le \frac{h^2}{8}M_2(f) + \delta_h.$$

A fortiori,

$$\boxed{\lvert f(t) - \widetilde\varphi_h(t)\rvert \le \frac{h^2}{2}\,M_2(f) + \delta_h}.$$

L'énoncé imprime cette borne sans le terme $\delta_h$ dans l'inégalité : sans lui, elle serait fausse dès que les $u_k$ s'écartent des $f(t_k)$ ; on la démontre donc avec $+\delta_h$.

## Partie II — Algorithme de résolution d'un système linéaire

Soient $(a_1,\ldots,a_n)$ et $(b_1,\ldots,b_n)$ des suites de nombres réels, avec $a_k \ge 2$ pour tout $k$ de $[1,n]$. On considère le système tridiagonal (1) :

$$\begin{cases}
a_1 u_1 - u_2 = b_1 \\
-u_1 + a_2 u_2 - u_3 = b_2 \\
\quad\vdots \\
-u_{k-1} + a_k u_k - u_{k+1} = b_k \\
\quad\vdots \\
-u_{n-2} + a_{n-1} u_{n-1} - u_n = b_{n-1} \\
-u_{n-1} + a_n u_n = b_n
\end{cases}$$

(avec la convention $u_0 = u_{n+1} = 0$).

### Q4
#### Solution

**II.1.** Initialisation : $c_1 = \frac{1}{a_1} \in \left]0,\frac{1}{2}\right] \subset \left]0,1\right]$. Hérédité : si $c_k \in \left]0,1\right]$, alors $a_{k+1} - c_k \ge 2 - 1 = 1$, donc

$$c_{k+1} = \frac{1}{a_{k+1} - c_k} \in \left]0,1\right].$$

Par récurrence, la suite $(c_1,\ldots,c_n)$ est bien définie et vérifie, pour tout $k \in [1,n]$,

$$\boxed{0 < c_k \le 1}.$$

### Q5
#### Solution

**II.2.** Montrons que (1) est équivalent au système triangulaire (T), pour $1 \le k \le n$ avec la convention $u_{n+1} = 0$ :

$$u_k - c_k u_{k+1} = d_k.$$

**De (1) vers (T).** Raisonnons par récurrence sur $k$. Pour $k=1$ : $a_1 u_1 - u_2 = b_1$ et $c_1 = \frac{1}{a_1}$, donc

$$u_1 - c_1 u_2 = c_1 b_1 = d_1.$$

Si $u_{k-1} - c_{k-1}u_k = d_{k-1}$, la $k$-ième équation de (1) donne, en remplaçant $u_{k-1}$ par $d_{k-1} + c_{k-1}u_k$,

$$(a_k - c_{k-1})u_k - u_{k+1} = b_k + d_{k-1}.$$

Comme $c_k(a_k - c_{k-1}) = 1$, on obtient $u_k - c_k u_{k+1} = c_k(b_k + d_{k-1}) = d_k$.

**De (T) vers (1).** Si (T) est vérifié, alors $u_{k-1} = d_{k-1} + c_{k-1}u_k$ et la relation $u_k - c_k u_{k+1} = d_k = (b_k + d_{k-1})c_k$ se réécrit $(a_k - c_{k-1})u_k - u_{k+1} = b_k + d_{k-1}$, d'où

$$-u_{k-1} + a_k u_k - u_{k+1} = b_k.$$

Par récurrence, (T) entraîne toutes les équations de (1).

Le système triangulaire (T) admet une solution et une seule, obtenue par substitution rétrograde. **Le système (1) admet donc une solution et une seule**, déterminée pour $1 \le k \le n-1$ par

$$\boxed{u_n = d_n}$$

$$\boxed{u_k = d_k + c_k u_{k+1}}.$$

### Q6
#### Solution

**II.3.** On a $c_k > 0$ pour tout $k$. D'abord $d_1 = b_1 c_1 \ge 0$, et si $d_k \ge 0$, alors

$$d_{k+1} = (b_{k+1} + d_k)c_{k+1} \ge 0,$$

puisque $b_{k+1} \ge 0$ et $c_{k+1} > 0$ : par récurrence, $d_k \ge 0$ pour tout $k$. Alors $u_n = d_n \ge 0$, et si $u_{k+1} \ge 0$, alors $u_k = d_k + c_k u_{k+1} \ge 0$ : par récurrence rétrograde, pour tout $k \in [1,n]$,

$$\boxed{u_k \ge 0}.$$

### Q7
#### Solution

**II.4.** Ici $b_k = 1$ pour tout $k$. Montrons par récurrence que $d_k \le k$ : on a $d_1 = c_1 \le \frac{1}{2} \le 1$, et si $d_k \le k$, alors, comme $c_{k+1} \le 1$,

$$d_{k+1} = (1 + d_k)c_{k+1} \le 1 + d_k \le k+1.$$

D'après Q6, $u_k \ge 0$, et comme $0 < c_k \le 1$, la relation rétrograde donne $u_k = d_k + c_k u_{k+1} \le d_k + u_{k+1}$, d'où

$$u_k \le \sum_{j=k}^{n} d_j \le \sum_{j=1}^{n} j = \frac{n(n+1)}{2} \le \frac{(n+1)^2}{2}.$$

Finalement, pour tout $k \in [1,n]$,

$$\boxed{0 \le u_k \le \frac{(n+1)^2}{2}}.$$

### Q8
#### Solution

**II.5.** Posons $B = \sup_{1\le k\le n}\lvert b_k\rvert$. Si $B = 0$, alors $b = 0$ et l'unicité (Q5) donne $u = 0$. Supposons $B > 0$, et soit $w$ la solution de (1) pour le second membre constant égal à 1 : d'après Q7, $0 \le w_k \le \frac{(n+1)^2}{2}$. Par linéarité, $Bw$ est la solution de (1) pour le second membre constant $B$.

Les seconds membres $b + B$ et $B - b$ sont à coefficients positifs ou nuls, donc par Q6 les solutions associées $u + Bw$ et $Bw - u$ sont à coefficients positifs ou nuls. Ainsi $-Bw \le u \le Bw$ composante par composante, d'où

$$\lvert u_k\rvert \le B\,w_k \le B\,\frac{(n+1)^2}{2}.$$

$$\boxed{\sup_{1\le k\le n}\lvert u_k\rvert \le \frac{(n+1)^2}{2}\sup_{1\le k\le n}\lvert b_k\rvert}.$$

## Partie III — Obtention de valeurs approchées de f aux points t_k

### Q9
#### Solution

**III.1.** Soit $F$ la fonction auxiliaire définie sur $[-h,h]$ par

$$F(x) = f(t+x) + f(t-x) - 2f(t) - x^2 f''(t).$$

$F$ est de classe $C^4$ et paire. Ses dérivées successives sont

$$F'(x) = f'(t+x) - f'(t-x) - 2x f''(t),$$

$$F''(x) = f''(t+x) + f''(t-x) - 2f''(t),$$

$$F'''(x) = f'''(t+x) - f'''(t-x),$$

d'où $F(0) = F'(0) = F''(0) = 0$. De plus

$$F'''(x) = \int_{t-x}^{t+x} f^{(4)}(s)\,\mathrm{d}s,$$

donc

$$\lvert F'''(x)\rvert \le 2\lvert x\rvert\,M_4(f).$$

La formule de Taylor avec reste intégral à l'ordre 3 en $0$ s'écrit, puisque $F(0)=F'(0)=F''(0)=0$,

$$F(x) = \int_0^x \frac{(x-s)^2}{2}\,F'''(s)\,\mathrm{d}s.$$

Pour $x \ge 0$ :

$$\lvert F(x)\rvert \le M_4(f)\int_0^x (x-s)^2 s\,\mathrm{d}s = \frac{M_4(f)\,x^4}{12}.$$

$F$ étant paire, $\lvert F(x)\rvert \le \frac{M_4(f)\lvert x\rvert^4}{12}$ pour tout $x \in [-h,h]$. En $x = h$ :

$$\boxed{\left\lvert f(t+h) + f(t-h) - 2f(t) - h^2 f''(t)\right\rvert \le \frac{h^4}{12}\,M_4(f)}.$$

### Q10
#### Solution

**III.2.** Pour $1 \le k \le n$, on a $[t_k - h, t_k + h] \subset [0,1]$ ; appliquons Q9 en $t = t_k$ :

$$f(t_{k-1}) + f(t_{k+1}) - 2f(t_k) - h^2 f''(t_k) = \varepsilon_k,$$

$$\lvert \varepsilon_k\rvert \le \frac{h^4}{12}M_4(f).$$

Comme $f''(t_k) = a(t_k)f(t_k) + b(t_k)$ (équation différentielle), on obtient

$$\boxed{f(t_{k-1}) - \bigl(2 + h^2 a(t_k)\bigr)f(t_k) + f(t_{k+1}) = h^2 b(t_k) + \varepsilon_k}.$$

C'est la relation (2) de l'énoncé multipliée par $-1$ : le résidu $\varepsilon_k$ ci-dessus est donc l'opposé de celui de (2), de même borne.

### Q11
#### Solution

**III.3.** On connaît $u_0 = f(0) = \lambda$ et $u_{n+1} = f(1) = \mu$. Pour approcher $f(t_1),\ldots,f(t_n)$, on remplace les relations (2) par le système linéaire, d'inconnues $u_1,\ldots,u_n$, pour $1 \le k \le n$ :

$$-u_{k-1} + \bigl(2 + h^2 a(t_k)\bigr)u_k - u_{k+1} = -h^2 b(t_k).$$

Posons $a_k = 2 + h^2 a(t_k)$ : comme $a(t_k) \ge 0$, on a bien $a_k \ge 2$, hypothèse de la partie II. En passant à droite les termes de bord connus ($u_0 = \lambda$, $u_{n+1} = \mu$), le second membre devient

$$b'_1 = \lambda - h^2 b(t_1),$$

$$b'_k = -h^2 b(t_k),$$

$$b'_n = \mu - h^2 b(t_n),$$

avec $b'_k = -h^2 b(t_k)$ pour $2 \le k \le n-1$. On applique alors l'algorithme de la partie II au couple $((a_k),(b'_k))$ : calcul des $c_k$ et $d_k$ par

$$c_1 = \frac{1}{a_1},$$

$$c_{k+1} = \frac{1}{a_{k+1} - c_k},$$

$$d_1 = b'_1 c_1,$$

$$d_{k+1} = (b'_{k+1} + d_k)c_{k+1},$$

puis substitution rétrograde pour $k = n-1,\ldots,1$ :

$$u_n = d_n,$$

$$u_k = d_k + c_k u_{k+1}.$$

La suite $(u_0, u_1, \ldots, u_{n+1})$ est ainsi entièrement construite, avec $u_0 = \lambda$ et $u_{n+1} = \mu$.

### Q12
#### Solution

**III.4.** Posons $e_k = f(t_k) - u_k$ pour $0 \le k \le n+1$. On a $e_0 = e_{n+1} = 0$, et pour $1 \le k \le n$, en soustrayant membre à membre le système discret de la relation (2) :

$$-e_{k-1} + a_k e_k - e_{k+1} = -\varepsilon_k.$$

C'est un système de la forme (1) de la partie II, avec $a_k \ge 2$ et un second membre de module au plus $\frac{h^4}{12}M_4(f)$. D'après Q8 :

$$\sup_{1\le k\le n}\lvert e_k\rvert \le \frac{(n+1)^2}{2}\cdot\frac{h^4}{12}M_4(f) = \frac{h^2}{24}M_4(f),$$

car $(n+1)h = 1$. Donc

$$\boxed{\delta_h = \sup_{0\le k\le n+1}\lvert f(t_k) - u_k\rvert \le \frac{h^2}{24}\,M_4(f)}.$$

Enfin, pour tout $t \in [0,1]$, avec Q2 et Q3 (borne fine) :

$$\lvert f(t) - \widetilde\varphi_h(t)\rvert \le \frac{h^2}{8}M_2(f) + \delta_h \le h^2\left(\frac{M_2(f)}{8} + \frac{M_4(f)}{24}\right),$$

d'où, avec $A = \frac{M_2(f)}{8} + \frac{M_4(f)}{24}$,

$$\boxed{\lvert f(t) - \widetilde\varphi_h(t)\rvert \le A\,h^2}.$$

## Bilan

- **Lemme d'interpolation (I.1)** : si $g$ est $C^2$ sur un segment et s'annule en $\xi < \eta$, alors $\lvert g(t)\rvert \le \frac{1}{2}\lvert (t-\xi)(t-\eta)\rvert M_2(g)$ ; la preuve passe par le prolongement $G = g/(t-\xi)$ et les accroissements finis. Conséquences : erreur d'interpolation affine par morceaux $\le \frac{h^2}{8}M_2(f)$ (I.2) et stabilité par rapport aux valeurs nodales (I.3).
- **Système tridiagonal à diagonale dominante (II)** : factorisation de Thomas, $c_{k+1} = \frac{1}{a_{k+1}-c_k}$, qui donne $0 < c_k \le 1$ dès que $a_k \ge 2$ ; le système (1) équivaut au système triangulaire $u_k - c_k u_{k+1} = d_k$, d'où existence, unicité et construction rétrograde ; principe de positivité (II.3) et borne uniforme $\lvert u_k\rvert \le \frac{(n+1)^2}{2}\sup\lvert b_k\rvert$ (II.4–II.5).
- **Schéma aux différences finies (III)** : la quantité $f(t+h)+f(t-h)-2f(t)-h^2f''(t)$ est un $O(h^4)$ (Taylor intégral, III.1), le schéma est donc d'ordre 2 ; l'erreur nodale se propage avec le facteur $\frac{(n+1)^2}{2} = \frac{1}{2h^2}$, ce qui redonne une erreur globale en $h^2$ : $\lvert f - \widetilde\varphi_h\rvert_\infty \le A h^2$ avec $A = \frac{M_2(f)}{8} + \frac{M_4(f)}{24}$.
- **Notations** : $f(0) = \lambda$ et $f(1) = \mu$, comme dans l'énoncé ; $\alpha$ et $\beta$ sont les bornes de la partie I, notées $\xi$ et $\eta$ dans cette correction.
