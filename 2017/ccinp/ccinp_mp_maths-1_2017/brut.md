# CCINP MP — Mathématiques 1 2017 · Corrigé brut

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | mistral-large-4 | high · vitesse non renseignée | non renseignée | — |

Épreuve de 4 heures, calculatrice interdite. Deux exercices (différentiabilité et jacobiennes ; familles sommables) et un problème sur les séries trigonométriques (convergence normale, coefficients, exemple de $x^2$). Les 22 questions sont traitées dans l'ordre du sujet.

---

# EXERCICE 1 — Différentiabilité, matrices jacobiennes

$f(x,y)=\sin(x^2-y^2)$ et $g(x,y)=(x+y,\,x-y)$.

### Q1

$f$ est de classe $C^1$ sur $\mathbb R^2$ (composée de $\sin$ et d'un polynôme), donc différentiable en tout point. Sa matrice jacobienne (ligne $1\times 2$) est :
$$J_f(x,y)=\begin{pmatrix}2x\cos(x^2-y^2)&-2y\cos(x^2-y^2)\end{pmatrix}.$$
$g$ est linéaire, donc différentiable en tout point, de jacobienne constante :
$$J_g(x,y)=\begin{pmatrix}1&1\\1&-1\end{pmatrix}.$$

### Q2

**Méthode 1 (calcul direct).** $f\circ g(x,y)=\sin\bigl((x+y)^2-(x-y)^2\bigr)=\sin(4xy)$, donc :
$$d(f\circ g)(x,y)\cdot(u,v)=4(yu+xv)\cos(4xy).$$

**Méthode 2 (produit de jacobiennes).** $J_{f\circ g}(x,y)=J_f(g(x,y))\,J_g(x,y)$, avec $c=\cos(4xy)$ :
$$J_{f\circ g}(x,y)=\begin{pmatrix}2(x+y)c&-2(x-y)c\end{pmatrix}\begin{pmatrix}1&1\\1&-1\end{pmatrix}=\begin{pmatrix}4yc&4xc\end{pmatrix}.$$
Appliquée à $(u,v)$ : $d(f\circ g)(x,y)\cdot(u,v)=4c\,(yu+xv)$. **Les deux méthodes coïncident.**

---

# EXERCICE 2 — Familles sommables

On admet $\sum\limits_{n=1}^{+\infty}\frac1{n^2}=\frac{\pi^2}{6}$ et on pose $A=\mathbb N^*\times\mathbb N^*$.

### Q3

La famille $\left(\frac{1}{p^2q^2}\right)_{(p,q)\in A}$ est à termes positifs. Par produit de familles sommables :
$$\sum_{(p,q)\in A}\frac{1}{p^2q^2}=\Bigl(\sum_{p=1}^{+\infty}\frac1{p^2}\Bigr)\Bigl(\sum_{q=1}^{+\infty}\frac1{q^2}\Bigr)=\Bigl(\frac{\pi^2}{6}\Bigr)^2=\boxed{\frac{\pi^4}{36}}.$$

### Q4

Partitionnons $A$ selon $p+q$ : pour $n\ge2$, $D_n=\{(p,q)\in A : p+q=n\}$ a $n-1$ éléments, et sur $D_n$ chaque terme vaut $\frac{1}{(p+q)^2}=\frac1{n^2}$. Alors :
$$\sum_{(p,q)\in A}\frac{1}{(p+q)^2}\ge\sum_{n=2}^{+\infty}\frac{n-1}{n^2},$$
et $\frac{n-1}{n^2}\sim\frac1n$, série divergente. **La famille n'est pas sommable.**

---

# PROBLÈME — Séries trigonométriques

## Partie I — Exemples

### Q5

Pour tout $x\in\mathbb R$ et tout $n$ :
$$\Bigl|\frac{\cos(nx)}{2^n}+\frac{\sin(nx)}{3^n}\Bigr|\le\frac1{2^n}+\frac1{3^n},$$
et $\sum\left(\frac1{2^n}+\frac1{3^n}\right)$ converge (séries géométriques) : **convergence normale** sur $\mathbb R$ (critère de Weierstrass).

Pour $p\ge2$, $|e^{ix}/p|=1/p<1$, donc $\sum\limits_{n=0}^{+\infty}\frac{e^{inx}}{p^n}=\frac{1}{1-e^{ix}/p}=\frac{p}{p-e^{ix}}$. En passant à la partie réelle et à la partie imaginaire, avec $|p-e^{ix}|^2=p^2-2p\cos x+1$ :
$$\sum_{n=0}^{+\infty}\frac{\cos(nx)}{p^n}=\frac{p(p-\cos x)}{p^2-2p\cos x+1},\qquad\sum_{n=0}^{+\infty}\frac{\sin(nx)}{p^n}=\frac{p\sin x}{p^2-2p\cos x+1}.$$
Donc, pour $p=2$ et $p=3$ :
$$\sum_{n=0}^{+\infty}\Bigl(\frac{\cos(nx)}{2^n}+\frac{\sin(nx)}{3^n}\Bigr)=\frac{2(2-\cos x)}{5-4\cos x}+\frac{3\sin x}{10-6\cos x}.$$

### Q6

$\phi(x)=e^{\cos x}\cos(\sin x)=\operatorname{Re}\bigl(e^{e^{ix}}\bigr)$. Or $e^{e^{ix}}=\sum\limits_{n=0}^{+\infty}\frac{e^{inx}}{n!}$ (série exponentielle, convergence normale sur $\mathbb R$), donc :
$$\phi(x)=\sum_{n=0}^{+\infty}\frac{\cos(nx)}{n!}.$$

### Q7

Prenons $a_n=\frac{1}{n+1}$, qui tend vers $0$. En $x=0$, $\sum a_n\cos(0)=\sum\frac1{n+1}=+\infty$ : **la série ne converge pas simplement en $0$**, donc pas sur $\mathbb R$.

### Q8

$\sup\limits_{x\in\mathbb R}\left|\frac{\sin(nx)}{\sqrt n}\right|=\frac1{\sqrt n}$ (atteint par exemple en $x=\frac{\pi}{2n}$), et $\sum\frac1{\sqrt n}$ diverge (Riemann, $\frac12\le1$). **Pas de convergence normale** sur $\mathbb R$.

## Partie II — Propriétés

### Q9

Si $\sum|a_n|$ et $\sum|b_n|$ convergent, alors pour tout $x$ :
$$|a_n\cos(nx)+b_n\sin(nx)|\le|a_n|+|b_n|,$$
et $\sum(|a_n|+|b_n|)$ converge : **convergence normale** sur $\mathbb R$ par Weierstrass.

### Q10

Posons $R=\sqrt{a^2+b^2}$. Si $R=0$ c'est trivial ; sinon, il existe $\varphi$ tel que $a=R\cos\varphi$ et $b=R\sin\varphi$, d'où $a\cos x+b\sin x=R\cos(x-\varphi)$. Alors $|a\cos x+b\sin x|\le R$, avec égalité pour $x=\varphi$ (mod $2\pi$). Donc $\boxed{\max\limits_{x\in\mathbb R}|a\cos x+b\sin x|=\sqrt{a^2+b^2}}$.

### Q11

La convergence normale signifie $\sum M_n<+\infty$ avec $M_n=\sup\limits_x|a_n\cos(nx)+b_n\sin(nx)|$. D'après Q10, $M_n=\sqrt{a_n^2+b_n^2}$. Ainsi $\sqrt{a_n^2+b_n^2}\to0$, donc $a_n\to0$ et $b_n\to0$ ; de plus $\sum\sqrt{a_n^2+b_n^2}<+\infty$, et comme $|a_n|\le\sqrt{a_n^2+b_n^2}$ et $|b_n|\le\sqrt{a_n^2+b_n^2}$, **les séries $\sum|a_n|$ et $\sum|b_n|$ convergent**.

### Q12

Chaque fonction $x\mapsto a_n\cos(nx)+b_n\sin(nx)$ est continue et $2\pi$-périodique. La convergence normale entraîne la convergence uniforme, donc la somme $f$ est continue et $2\pi$-périodique : **$f\in C_{2\pi}$**.

### Q13

Pour $n\ge1$, $\cos^2(nx)=\frac{1+\cos(2nx)}{2}$ et $\int_{-\pi}^{\pi}\cos(2nx)\,dx=0$, donc $\int_{-\pi}^{\pi}\cos^2(nx)\,dx=\pi$. Pour $n=0$, $\cos^2(0)=1$ et l'intégrale vaut $2\pi$. Enfin $x\mapsto\sin(kx)\cos(nx)$ est impaire, donc $\int_{-\pi}^{\pi}\sin(kx)\cos(nx)\,dx=0$ pour $k\neq n$.

### Q14

La convergence normale sur $\mathbb R$ permet d'intervertir somme et intégrale sur $[-\pi,\pi]$ (convergence uniforme sur ce segment). Pour $n\ge1$ :
$$\alpha_n(f)=\frac1\pi\int_{-\pi}^{\pi}f(x)\cos(nx)\,dx=\sum_{k=0}^{+\infty}\Bigl(a_k\frac1\pi\int_{-\pi}^{\pi}\cos(kx)\cos(nx)\,dx+b_k\frac1\pi\int_{-\pi}^{\pi}\sin(kx)\cos(nx)\,dx\Bigr).$$
Par orthogonalité ($\int\cos(kx)\cos(nx)dx=\pi\delta_{kn}$ pour $k,n\ge1$, et les termes en $\sin(kx)\cos(nx)$ sont d'intégrale nulle), il reste $\alpha_n(f)=a_n$. Pour $n=0$ : $\alpha_0(f)=\frac1\pi\int f=\frac1\pi\cdot a_0\cdot2\pi=\boxed{2a_0}$ ; ainsi $\boxed{\alpha_n(f)=a_n\ (n\ge1)}$.

### Q15

La série defining $g$ converge normalement, donc Q14 s'applique à $g$, dont les coefficients trigonométriques sont $\frac{\alpha_0(f)}2$, $\alpha_k(f)$, $\beta_k(f)$. On obtient :
$$\alpha_n(g)=\alpha_n(f)\ \text{ pour }n\ge1,\qquad\alpha_0(g)=2\cdot\frac{\alpha_0(f)}2=\alpha_0(f),\qquad\beta_n(g)=\beta_n(f).$$
**Bilan : $\alpha_n(g)=\alpha_n(f)$ et $\beta_n(g)=\beta_n(f)$ pour tout $n$.**

### Q16

Posons $h=f-g$. Alors $h\in C_{2\pi}$ (différence de fonctions continues $2\pi$-périodiques) et, d'après Q15, $\alpha_n(h)=\alpha_n(f)-\alpha_n(g)=0$ et $\beta_n(h)=0$ pour tout $n$. Par l'admis, $h$ est la fonction nulle, donc $\boxed{g(x)=f(x)}$ pour tout $x$.

### Q17

Si $f$ est paire, $x\mapsto f(x)\sin(nx)$ est impaire, donc $\boxed{\beta_n(f)=0}$. Par parité de l'intégrande :
$$\alpha_n(f)=\frac1\pi\int_{-\pi}^{\pi}f(x)\cos(nx)\,dx=\boxed{\frac2\pi\int_0^{\pi}f(x)\cos(nx)\,dx}.$$

### Q18

$f(x)=x^2$ sur $[-\pi,\pi]$, prolongée par $2\pi$-périodicité, est paire et continue (car $f(-\pi)=f(\pi)=\pi^2$) : c'est une parabole sur chaque intervalle $[(2k-1)\pi,(2k+1)\pi]$, avec des points anguleux aux raccords $x=(2k+1)\pi$.

Coefficients : $\beta_n(f)=0$ (Q17). $\alpha_0(f)=\frac1\pi\int_{-\pi}^{\pi}x^2dx=\frac{2\pi^2}{3}$. Pour $n\ge1$, deux intégrations par parties :
$$\int_0^{\pi}x^2\cos(nx)\,dx=\frac{2\pi(-1)^n}{n^2},$$
d'où $\alpha_n(f)=\frac2\pi\cdot\frac{2\pi(-1)^n}{n^2}=\frac{4(-1)^n}{n^2}$.

Comme $\sum\frac{4}{n^2}$ converge, la série trigonométrique $\frac{\pi^2}{3}+\sum\limits_{n=1}^{+\infty}\frac{4(-1)^n}{n^2}\cos(nx)$ **converge normalement sur $\mathbb R$**, et par Q16 sa somme est $f$ :
$$f(x)=\frac{\pi^2}{3}+\sum_{n=1}^{+\infty}\frac{4(-1)^n}{n^2}\cos(nx).$$

### Q19

En $x=\pi$ : $\pi^2=\frac{\pi^2}{3}+\sum\limits_{n=1}^{+\infty}\frac{4(-1)^n\cos(n\pi)}{n^2}=\frac{\pi^2}{3}+4\sum\limits_{n=1}^{+\infty}\frac1{n^2}$ (car $(-1)^n\cos(n\pi)=1$), donc $\boxed{\sum\limits_{n=1}^{+\infty}\frac1{n^2}=\frac{\pi^2}{6}}$.

En $x=0$ : $0=\frac{\pi^2}{3}+4\sum\limits_{n=1}^{+\infty}\frac{(-1)^n}{n^2}$, donc $\boxed{\sum\limits_{n=1}^{+\infty}\frac{(-1)^n}{n^2}=-\frac{\pi^2}{12}}$.

Enfin $\sum\limits_{n=0}^{+\infty}\frac1{(2n+1)^2}=\sum\frac1{n^2}-\sum\frac1{(2n)^2}=\frac{\pi^2}{6}-\frac14\cdot\frac{\pi^2}{6}=\boxed{\frac{\pi^2}{8}}$.

### Q20

En $0$, $\frac{\ln(1+x)}{x}\to1$ : la fonction est intégrable sur $]0,1]$ (prolongeable par continuité). Pour $x\in[0,1[$, $\ln(1+x)=\sum\limits_{n=1}^{+\infty}\frac{(-1)^{n+1}x^n}{n}$, donc $\frac{\ln(1+x)}x=\sum\limits_{n=1}^{+\infty}\frac{(-1)^{n+1}x^{n-1}}{n}$. Les sommes partielles de cette série alternée sont majorées par le premier terme, $1$ : par convergence dominée sur $[0,1]$,
$$\int_0^1\frac{\ln(1+x)}x\,dx=\sum_{n=1}^{+\infty}\frac{(-1)^{n+1}}{n}\int_0^1x^{n-1}dx=\sum_{n=1}^{+\infty}\frac{(-1)^{n+1}}{n^2}=\frac{\pi^2}{12},$$
car $\sum\frac{(-1)^{n+1}}{n^2}=-\sum\frac{(-1)^n}{n^2}=\frac{\pi^2}{12}$ (Q19).

### Q21

**Non** : la fonction $f$ de Q18 est somme d'une série trigonométrique normalement convergente, mais n'est pas dérivable aux points $(2k+1)\pi$ (points anguleux). **Condition suffisante** : si $\sum n|a_n|$ et $\sum n|b_n|$ convergent, alors la série dérivée $\sum[-na_n\sin(nx)+nb_n\cos(nx)]$ converge normalement (Weierstrass), donc par le théorème de dérivation terme à terme la somme est de classe $C^1$, en particulier dérivable sur $\mathbb R$.

### Q22

Pour $x\in\mathbb R$, $\left|\frac{e^{ix}}3\right|=\frac13<1$, donc :
$$\sum_{n=1}^{+\infty}\frac{\cos(nx)}{3^n}=\operatorname{Re}\Bigl(\frac{e^{ix}/3}{1-e^{ix}/3}\Bigr)=\operatorname{Re}\Bigl(\frac{e^{ix}}{3-e^{ix}}\Bigr)=\operatorname{Re}\Bigl(\frac{3e^{ix}-1}{10-6\cos x}\Bigr),$$
d'où $\boxed{\sum\limits_{n=1}^{+\infty}\frac{\cos(nx)}{3^n}=\dfrac{3\cos x-1}{10-6\cos x}}$.
