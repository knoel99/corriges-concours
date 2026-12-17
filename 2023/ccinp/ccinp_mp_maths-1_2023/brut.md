# CCINP MP — Mathématiques 1 2023 · Corrigé brut

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | mistral-large-4 | high · vitesse non renseignée | non renseignée | — |

Épreuve de 4 heures, calculatrice interdite. Deux exercices (Python/SQL sur les graphes, fonction de deux variables) et un problème (intégrale $I(\alpha)$, lien avec Gamma, formule des compléments, intégrale de Gauss).

---

# EXERCICE I — Graphes (Python, SQL)

### Q1

```python
def produit(A, B):
    n = len(A)
    C = [[0] * n for _ in range(n)]
    for i in range(n):
        for j in range(n):
            s = 0
            for k in range(n):
                s += A[i][k] * B[k][j]
            C[i][j] = s
    return C
```

### Q2

```python
def oriente(A):
    n = len(A)
    for i in range(n):
        for j in range(n):
            if A[i][j] != A[j][i]:
                return True
    return False
```

### Q3

```python
def distance(A, i, j):
    P = A
    p = 1
    while P[i][j] == 0:
        P = produit(P, A)
        p += 1
    return p
```

### Q4

```sql
SELECT id FROM CLIENTS WHERE ville = 'Toulouse';
```

### Q5

```sql
SELECT c.email
FROM CLIENTS c JOIN PARTENAIRES p ON c.id = p.id_client
WHERE p.partenaire = 'SCEI';
```

---

# EXERCICE II — Fonction de deux variables

$f(x,y)=x^2-2xy+2y^2+e^{-x}$.

### Q6

$g(x)=e^{-x}-x$ est strictement décroissante ($g'(x)=-e^{-x}-1<0$), continue, avec $g(0)=1>0$ et $g(1)=e^{-1}-1<0$. Par le théorème des valeurs intermédiaires, **$e^{-x}=x$ admet une unique solution $x_0\in\,]0;1[$**.

### Q7

$$\frac{\partial f}{\partial x}=2x-2y-e^{-x},\qquad \frac{\partial f}{\partial y}=-2x+4y.$$
Le point critique vérifie $y=\dfrac x2$ et $2x-2y=e^{-x}$, soit $x=e^{-x}$ : $x=x_0$, $y_0=\dfrac{x_0}{2}$. **Unique point critique** $\boxed{(x_0,\,x_0/2)}$.

### Q8

$$H=\begin{pmatrix}2+e^{-x}&-2\\-2&4\end{pmatrix}.$$
$\det H=4(2+e^{-x})-4=4+4e^{-x}>0$ et $H_{11}>0$ : $H$ est définie positive en $(x_0,y_0)$, donc $f$ y admet un **minimum local** (strict).

---

# PROBLÈME — Intégrale $I(\alpha)$ et formule des compléments

$I(\alpha)=\int_0^1\dfrac{x^{\alpha-1}}{1+x}\mathrm dx$, $J(\alpha)=\int_1^{+\infty}\dfrac{x^{\alpha-1}}{1+x}\mathrm dx$, $\alpha\in\,]0;1[$.

## Partie I

### Q9

En 0 : $\dfrac{x^{\alpha-1}}{1+x}\sim x^{\alpha-1}$ avec $\alpha-1>-1$ : intégrable sur $]0;1]$. En $+\infty$ : $\sim x^{\alpha-2}$ avec $\alpha-2<-1$ : intégrable sur $[1;+\infty[$.

### Q10

Par le changement de variable $x=\dfrac1t$ :
$$J(\alpha)=\int_1^{+\infty}\frac{x^{\alpha-1}}{1+x}\mathrm dx=\int_0^1\frac{t^{1-\alpha}}{1+t}\cdot\frac{\mathrm dt}{t^2}\cdot t=\int_0^1\frac{t^{-\alpha}}{1+t}\mathrm dt=I(1-\alpha).$$
Donc $\boxed{J(\alpha)=I(1-\alpha)}$.

### Q11

Pour $x\in\,]0;1[$ : $\dfrac{1}{1+x}=\sum_{n\ge0}(-1)^n x^n$, donc $\dfrac{x^{\alpha-1}}{1+x}=\sum_{n\ge0}f_n(x)$ avec $f_n(x)=(-1)^n x^{n+\alpha-1}$.

La convergence **n’est pas uniforme** sur $]0;1[$ : le reste de la série géométrique alternée vérifie $|R_n(x)|\le\dfrac{x^{n+1}}{1+x}$, de supremum $\dfrac12$ sur $[0;1]$, qui ne tend pas vers 0.

### Q12

$S_n(x)=x^{\alpha-1}\dfrac{1-(-x)^{n+1}}{1+x}$, donc $|S_n(x)|\le\dfrac{2x^{\alpha-1}}{1+x}\le2x^{\alpha-1}$, fonction intégrable sur $]0;1]$ (car $\alpha>0$). Par convergence dominée :
$$I(\alpha)=\lim_{n\to+\infty}\int_0^1 S_n(x)\mathrm dx=\sum_{n\ge0}(-1)^n\int_0^1 x^{n+\alpha-1}\mathrm dx,$$
soit $\boxed{I(\alpha)=\sum_{n\ge0}\dfrac{(-1)^n}{n+\alpha}.}$

### Q13

$I(\alpha)+J(\alpha)=I(\alpha)+I(1-\alpha)=\sum_{n\ge0}\dfrac{(-1)^n}{n+\alpha}+\sum_{n\ge0}\dfrac{(-1)^n}{n+1-\alpha}$. En regroupant :
$$\boxed{I(\alpha)+J(\alpha)=\frac1\alpha+\sum_{n\ge1}(-1)^n\Bigl(\frac1{\alpha-n}+\frac1{\alpha+n}\Bigr)=\frac1\alpha+2\alpha\sum_{n\ge1}\frac{(-1)^n}{\alpha^2-n^2}.}$$

### Q14

La formule admise, évaluée en $x=0$ (où $\cos(nx)=1$) :
$$1=\frac{\sin(\pi\alpha)}{\pi}\Bigl[\frac1\alpha+2\alpha\sum_{n\ge1}\frac{(-1)^n}{\alpha^2-n^2}\Bigr]=\frac{\sin(\pi\alpha)}{\pi}\bigl(I(\alpha)+J(\alpha)\bigr).$$
Donc
$$\boxed{\int_0^{+\infty}\frac{x^{\alpha-1}}{1+x}\mathrm dx=I(\alpha)+J(\alpha)=\frac{\pi}{\sin(\pi\alpha)}.}$$

## Partie II — Lien avec Gamma

### Q15

En 0 : $t^{x-1}e^{-t}\sim t^{x-1}$, intégrable car $x>0$. En $+\infty$ : $e^{-t}$ domine toute puissance. Donc **$\Gamma$ est bien définie sur $]0;+\infty[$**.

### Q16

Pour $x\ge0$ : $\dfrac{t^{\alpha-1}e^{-xt}}{t+1}\le\dfrac{t^{\alpha-1}}{t+1}$, intégrable sur $]0;+\infty[$ (en 0 : $t^{\alpha-1}$, $\alpha>0$ ; en $+\infty$ : $\sim t^{\alpha-2}$, $\alpha<1$). Par convergence dominée, $f_\alpha$ est bien définie et **continue** sur $[0;+\infty[$.

### Q17

Sur tout segment $[a;b]\subset\,]0;+\infty[$, la dérivée partielle $\dfrac{\partial}{\partial x}\Bigl(\dfrac{t^{\alpha-1}e^{-xt}}{t+1}\Bigr)=-\dfrac{t^{\alpha}e^{-xt}}{t+1}$ est dominée par $\dfrac{t^{\alpha}e^{-at}}{t+1}$, intégrable. Donc $f_\alpha$ est $C^1$ sur $]0;+\infty[$ et
$$f_\alpha'(x)=-\int_0^{+\infty}\frac{t^{\alpha}e^{-xt}}{t+1}\mathrm dt.$$

### Q18

Pour $t>0$, $e^{-xt}\to0$ quand $x\to+\infty$, et $\dfrac{t^{\alpha-1}e^{-xt}}{t+1}\le\dfrac{t^{\alpha-1}}{t+1}$ intégrable. Par convergence dominée : $\boxed{\lim_{x\to+\infty}f_\alpha(x)=0.}`

### Q19

En 0 : $\dfrac{e^{-t}}{t^\alpha}\sim t^{-\alpha}$, intégrable car $\alpha<1$. En $+\infty$ : $e^{-t}$ domine. Donc $t\mapsto\dfrac{e^{-t}}{t^\alpha}$ est intégrable sur $]0;+\infty[$, et $\boxed{\lim_{x\to+\infty}\int_x^{+\infty}\frac{e^{-t}}{t^\alpha}\mathrm dt=0}$ (reste d’une intégrale convergente).

### Q20

$$f_\alpha(x)-f_\alpha'(x)=\int_0^{+\infty}\frac{(t^{\alpha-1}+t^\alpha)e^{-xt}}{t+1}\mathrm dt=\int_0^{+\infty}t^{\alpha-1}e^{-xt}\mathrm dt.$$
Par le changement de variable $u=xt$ : $\int_0^{+\infty}t^{\alpha-1}e^{-xt}\mathrm dt=\dfrac{\Gamma(\alpha)}{x^\alpha}$. Donc
$$\boxed{f_\alpha(x)-f_\alpha'(x)=\frac{\Gamma(\alpha)}{x^\alpha}.}$$

### Q21

$g_\alpha(x)=\Gamma(\alpha)e^x\int_x^{+\infty}\dfrac{e^{-t}}{t^\alpha}\mathrm dt$. En dérivant : $g_\alpha'(x)=g_\alpha(x)-\dfrac{\Gamma(\alpha)}{x^\alpha}$, donc $g_\alpha-g_\alpha'=\dfrac{\Gamma(\alpha)}{x^\alpha}$ : $g_\alpha$ est solution particulière de $y-y'=\dfrac{\Gamma(\alpha)}{x^\alpha}$. $f_\alpha$ aussi (Q20), donc $f_\alpha-g_\alpha=Ce^x$. Quand $x\to+\infty$, $f_\alpha\to0$ (Q18) et $g_\alpha(x)\sim\dfrac{\Gamma(\alpha)}{x^\alpha}\to0$ (Q19), donc $C=0$ :
$$\boxed{f_\alpha=g_\alpha.}$$

### Q22

Par continuité en 0 (Q16) et égalité sur $]0;+\infty[$ : $f_\alpha(0)=g_\alpha(0)$, soit
$$\boxed{\int_0^{+\infty}\frac{t^{\alpha-1}}{t+1}\mathrm dt=\Gamma(\alpha)\int_0^{+\infty}\frac{e^{-t}}{t^\alpha}\mathrm dt=\Gamma(\alpha)\,\Gamma(1-\alpha).}$$

### Q23

D’après Q14 et Q22 :
$$\boxed{\Gamma(\alpha)\Gamma(1-\alpha)=\frac{\pi}{\sin(\pi\alpha)}.}$$

### Q24

Pour $\alpha=\dfrac12$ : $\Gamma\Bigl(\dfrac12\Bigr)^2=\pi$, donc $\Gamma\Bigl(\dfrac12\Bigr)=\sqrt\pi$. Or $\Gamma\Bigl(\dfrac12\Bigr)=\int_0^{+\infty}t^{-1/2}e^{-t}\mathrm dt=2\int_0^{+\infty}e^{-u^2}\mathrm du$ (changement $t=u^2$). Donc
$$\boxed{\int_0^{+\infty}e^{-u^2}\mathrm du=\frac{\sqrt\pi}{2}.}$$
