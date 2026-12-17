# CCINP MPI — Mathématiques 1 2023 · Corrigé brut

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | mistral-large-4 | high · vitesse non renseignée | non renseignée | — |

Épreuve de 4 heures, calculatrice interdite. Deux exercices (norme matricielle et norme subordonnée ; fonction de deux variables) et un problème (intégrale $I(\alpha)$ évaluée par série, lien avec la fonction Gamma, formule des compléments, intégrale de Gauss). Les 24 questions sont traitées dans l'ordre du sujet.

---

# EXERCICE I — Norme matricielle $N$ et norme subordonnée $|||A|||$

Pour $A=(a_{ij})\in\mathcal M_n(\mathbb R)$, on note $N(A)=\max\limits_{1\le i\le n}\sum\limits_{j=1}^n|a_{ij}|$ (somme des valeurs absolues par ligne, puis max).

### Q1

**Séparation.** Si $N(A)=0$, alors pour tout $i$, $\sum_j|a_{ij}|=0$, donc $a_{ij}=0$ pour tout $j$ : $A=0$. Réciproquement $N(0)=0$.

**Homogénéité.** Pour $\lambda\in\mathbb R$ :
$$N(\lambda A)=\max_i\sum_j|\lambda a_{ij}|=|\lambda|\,N(A).$$

**Inégalité triangulaire.** Pour chaque ligne $i$ :
$$\sum_{j=1}^n|a_{ij}+b_{ij}|\le\sum_{j=1}^n|a_{ij}|+\sum_{j=1}^n|b_{ij}|,$$
puis, en majorant chaque somme partielle par la norme de la ligne :
$$\sum_{j=1}^n|a_{ij}|+\sum_{j=1}^n|b_{ij}|\le N(A)+N(B).$$
En passant au max sur $i$, $N(A+B)\le N(A)+N(B)$. **$N$ est une norme sur $\mathcal M_n(\mathbb R)$.**

### Q2

Soit $X\in S$ (c'est-à-dire $\|X\|_\infty=1$) et $A\in\mathcal M_n(\mathbb R)$. La $i$-ème composante de $AX$ vaut $(AX)_i=\sum_{j=1}^n a_{ij}x_j$, donc :
$$|(AX)_i|\le\sum_{j=1}^n|a_{ij}|\,|x_j|\le\Bigl(\sum_{j=1}^n|a_{ij}|\Bigr)\max_{1\le j\le n}|x_j|\le N(A).$$
Ainsi $\|AX\|_\infty=\max_i|(AX)_i|\le N(A)$ pour tout $X\in S$. L'ensemble $\{\|AX\|_\infty,\ X\in S\}$ est **non vide** ($S\neq\varnothing$ : prendre $X=(1,0,\dots,0)$) et **majoré** par $N(A)$ : sa borne supérieure existe.

### Q3

Si $X=0$, l'inégalité est immédiate. Si $X\neq 0$, posons $Y=X/\|X\|_\infty\in S$. Par homogénéité de la norme, $AX=\|X\|_\infty\,AY$, donc :
$$\|AX\|_\infty=\|X\|_\infty\,\|AY\|_\infty\le\|X\|_\infty\,|||A|||.$$

### Q4

D'après Q2, $|||A|||=\sup_{X\in S}\|AX\|_\infty\le N(A)$. Réciproquement, soit $i_0$ une ligne réalisant le max : $\sum_j|a_{i_0j}|=N(A)$ (si $A=0$, l'égalité est triviale). Prenons $X\in S$ défini par $x_j=\operatorname{sgn}(a_{i_0j})$ si $a_{i_0j}\neq 0$, et $x_j=1$ sinon. Alors $x_ja_{i_0j}=|a_{i_0j}|$ pour tout $j$, donc :
$$(AX)_{i_0}=\sum_{j=1}^n a_{i_0j}x_j=\sum_{j=1}^n|a_{i_0j}|=N(A).$$
On en déduit $|||A|||\ge\|AX\|_\infty\ge|(AX)_{i_0}|=N(A)$, d'où $\boxed{|||A|||=N(A)}$.

### Q5

Pour $A=\begin{pmatrix}2&0&-1\\3&-2&3\\5&0&1\end{pmatrix}$, les sommes des valeurs absolues par ligne valent $2+0+1=3$, $3+2+3=8$, $5+0+1=6$. Donc $N(A)=8$ et, par Q4, $\boxed{|||A|||=8}$.

---

# EXERCICE II — Fonction de deux variables

$f(x,y)=x^2-2xy+2y^2+e^{-x}$ sur $\mathbb R^2$.

### Q6

Posons $g(x)=e^{-x}-x$. $g$ est continue sur $\mathbb R$ et $g'(x)=-e^{-x}-1<0$ : $g$ est strictement décroissante. De plus $g(0)=1>0$ et $g(1)=e^{-1}-1<0$. Par le théorème des valeurs intermédiaires, $g$ s'annule dans $]0,1[$ ; la stricte décroissance garantit l'unicité. $\boxed{e^{-x}=x\text{ admet une unique solution }x_0\in\,]0,1[}$.

### Q7

$$\frac{\partial f}{\partial x}(x,y)=2x-2y-e^{-x},\qquad\frac{\partial f}{\partial y}(x,y)=-2x+4y.$$
Un point critique vérifie $\partial_y f=0$, soit $y=x/2$, puis $\partial_x f=0$, soit $x=e^{-x}$, donc $x=x_0$ d'après Q6. **Unique point critique** $\boxed{(x_0,y_0)=\left(x_0,\,\dfrac{x_0}{2}\right)}$.

### Q8

La matrice hessienne de $f$ est :
$$H(x,y)=\begin{pmatrix}2+e^{-x}&-2\\-2&4\end{pmatrix}.$$
En $(x_0,y_0)$ : $\det H=4(2+e^{-x_0})-4=4+4e^{-x_0}>0$ et $\partial_x^2f(x_0,y_0)=2+e^{-x_0}>0$. La hessienne est **définie positive** : $f$ admet un **minimum local strict** en $(x_0,y_0)$.

---

# PROBLÈME — Intégrale $I(\alpha)$, série, Gamma, formule des compléments

Dans tout le problème, $\alpha\in\,]0,1[$, $I(\alpha)=\displaystyle\int_0^1\frac{x^{\alpha-1}}{1+x}\,dx$ et $J(\alpha)=\displaystyle\int_1^{+\infty}\frac{x^{\alpha-1}}{1+x}\,dx$.

## Partie I — Calcul d'une intégrale à l'aide d'une série

### Q9

La fonction $x\mapsto\dfrac{x^{\alpha-1}}{1+x}$ est continue sur $]0,1]$ et sur $[1,+\infty[$. Au voisinage de $0$, $\dfrac{x^{\alpha-1}}{1+x}\sim x^{\alpha-1}$ avec $\alpha-1>-1$ : intégrable sur $]0,1]$. Au voisinage de $+\infty$, $\dfrac{x^{\alpha-1}}{1+x}\sim x^{\alpha-2}$ avec $\alpha-2<-1$ : intégrable sur $[1,+\infty[$.

### Q10

Dans $J(\alpha)$, le changement de variable $x=1/t$ ($dx=-dt/t^2$) donne :
$$J(\alpha)=\int_0^1\frac{t^{1-\alpha}}{1+1/t}\,\frac{dt}{t^2}=\int_0^1\frac{t^{-\alpha}}{1+t}\,dt=I(1-\alpha).$$

### Q11

Pour $x\in\,]0,1[$, $\frac{1}{1+x}=\sum\limits_{n=0}^{+\infty}(-1)^nx^n$ (série géométrique), donc :
$$\frac{x^{\alpha-1}}{1+x}=\sum_{n=0}^{+\infty}f_n(x),\qquad f_n(x)=(-1)^nx^{n+\alpha-1}.$$
**La série ne converge pas uniformément sur $]0,1[$** : pour $x\in\,]0,1[$, elle est alternée à termes décroissants en module, donc $|R_n(x)|\le x^{n+\alpha}$, et $\sup_{x\in\,]0,1[}|R_n(x)|=1$ pour tout $n$ (atteint par passage à la limite $x\to1^-$) ne tend pas vers $0$. En revanche, la convergence est uniforme sur tout segment $[0,a]$ avec $a<1$.

### Q12

Pour $x\in\,]0,1[$, $S_n(x)=\sum\limits_{k=0}^n(-1)^kx^{k+\alpha-1}\xrightarrow[n\to+\infty]{}\dfrac{x^{\alpha-1}}{1+x}$ (Q11). La série étant alternée à termes décroissants en module, les sommes partielles vérifient $|S_n(x)|\le x^{\alpha-1}$ pour tout $n$, et $x\mapsto x^{\alpha-1}$ est intégrable sur $]0,1[$ car $\alpha>0$. Par le **théorème de convergence dominée** :
$$I(\alpha)=\lim_{n\to+\infty}\int_0^1S_n(x)\,dx=\lim_{n\to+\infty}\sum_{k=0}^n\frac{(-1)^k}{k+\alpha}=\sum_{n=0}^{+\infty}\frac{(-1)^n}{n+\alpha}.$$

### Q13

Par Q10 et Q12, $J(\alpha)=I(1-\alpha)=\sum\limits_{n=0}^{+\infty}\dfrac{(-1)^n}{n+1-\alpha}$, que l'on réindexe ($n\mapsto n-1$) :
$$J(\alpha)=-\sum_{n=1}^{+\infty}\frac{(-1)^n}{n-\alpha}.$$
En sommant avec Q12 :
$$I(\alpha)+J(\alpha)=\frac1\alpha+\sum_{n=1}^{+\infty}(-1)^n\Bigl(\frac{1}{n+\alpha}-\frac{1}{n-\alpha}\Bigr)=\frac1\alpha+\sum_{n=1}^{+\infty}\frac{2\alpha(-1)^n}{\alpha^2-n^2}.$$

### Q14

La formule admise, évaluée en $x=0$ où $\cos(0)=1$ et $\cos(n\cdot 0)=1$, donne :
$$1=\frac{\sin(\pi\alpha)}{\pi}\Bigl(\frac1\alpha+\sum_{n=1}^{+\infty}\frac{2\alpha(-1)^n}{\alpha^2-n^2}\Bigr)=\frac{\sin(\pi\alpha)}{\pi}\,\bigl(I(\alpha)+J(\alpha)\bigr)$$
d'après Q13. Comme $\sin(\pi\alpha)\neq0$ pour $\alpha\in\,]0,1[$ :
$$\boxed{\int_0^{+\infty}\frac{x^{\alpha-1}}{1+x}\,dx=I(\alpha)+J(\alpha)=\frac{\pi}{\sin(\pi\alpha)}}.$$

## Partie II — Lien avec la fonction Gamma

On pose $\Gamma(x)=\displaystyle\int_0^{+\infty}t^{x-1}e^{-t}\,dt$ pour $x>0$, et $f_\alpha(x)=\displaystyle\int_0^{+\infty}\frac{t^{\alpha-1}}{1+t}\,e^{-xt}\,dt$ pour $x\ge0$.

### Q15

$t\mapsto t^{x-1}e^{-t}$ est continue sur $]0,+\infty[$. En $0$, $t^{x-1}e^{-t}\sim t^{x-1}$ avec $x-1>-1$ : intégrable. En $+\infty$, $t^{x-1}e^{-t}=O(e^{-t/2})$ : intégrable. **$\Gamma$ est bien définie sur $]0,+\infty[$.**

### Q16

Pour $x\ge0$, $\Bigl|\frac{t^{\alpha-1}}{1+t}e^{-xt}\Bigr|\le\frac{t^{\alpha-1}}{1+t}$, fonction intégrable sur $]0,+\infty[$ (en $0\sim t^{\alpha-1}$ avec $\alpha-1>-1$ ; en $+\infty\sim t^{\alpha-2}$ avec $\alpha-2<-1$). Donc $f_\alpha$ est bien définie sur $[0,+\infty[$. Pour la continuité, si $x_n\to x$ dans $[0,+\infty[$, l'intégrande converge simplement et reste dominé par $\frac{t^{\alpha-1}}{1+t}$ : par convergence dominée, $f_\alpha(x_n)\to f_\alpha(x)$. **$f_\alpha$ est continue sur $[0,+\infty[$.**

### Q17

La dérivée partielle en $x$ de l'intégrande est $-\frac{t^{\alpha}}{1+t}e^{-xt}$. Pour $x\in[a,b]\subset\,]0,+\infty[$ avec $a>0$ :
$$\Bigl|\frac{t^{\alpha}}{1+t}e^{-xt}\Bigr|\le\frac{t^{\alpha}}{1+t}e^{-at},$$
fonction intégrable sur $]0,+\infty[$ (en $0\sim t^\alpha$ avec $\alpha>-1$ ; en $+\infty$ dominée par $e^{-at/2}$). Par le théorème de dérivation sous le signe somme, $f_\alpha$ est de classe $C^1$ sur $]0,+\infty[$ et :
$$f_\alpha'(x)=-\int_0^{+\infty}\frac{t^{\alpha}}{1+t}\,e^{-xt}\,dt.$$

### Q18

Quand $x\to+\infty$, l'intégrande $\frac{t^{\alpha-1}}{1+t}e^{-xt}$ tend vers $0$ pour tout $t>0$ et reste dominé par $\frac{t^{\alpha-1}}{1+t}$ (intégrable, indépendante de $x\ge0$). Par convergence dominée :
$$\lim_{x\to+\infty}f_\alpha(x)=0.$$

### Q19

En $0$, $t^\alpha e^{-t}\sim t^\alpha$ avec $\alpha>-1$ ; en $+\infty$, $t^\alpha e^{-t}=O(e^{-t/2})$ : **$t\mapsto t^\alpha e^{-t}$ est intégrable sur $]0,+\infty[$**. L'intégrale $\int_x^{+\infty}t^\alpha e^{-t}\,dt$ est le reste d'une intégrale convergente, donc :
$$\lim_{x\to+\infty}\int_x^{+\infty}t^\alpha e^{-t}\,dt=0.$$

## Partie III — Vers la formule des compléments

### Q20

D'après Q17 :
$$f_\alpha(x)-f_\alpha'(x)=\int_0^{+\infty}\frac{t^{\alpha-1}+t^{\alpha}}{1+t}\,e^{-xt}\,dt=\int_0^{+\infty}t^{\alpha-1}e^{-xt}\,dt,$$
car $\frac{t^{\alpha-1}+t^\alpha}{1+t}=t^{\alpha-1}$. Le changement de variable $u=xt$ donne :
$$\int_0^{+\infty}t^{\alpha-1}e^{-xt}\,dt=\frac{1}{x^\alpha}\int_0^{+\infty}u^{\alpha-1}e^{-u}\,du=\frac{\Gamma(\alpha)}{x^\alpha}.$$
Donc $\boxed{f_\alpha(x)-f_\alpha'(x)=\dfrac{\Gamma(\alpha)}{x^\alpha}}$.

### Q21

$g_\alpha(x)=\Gamma(\alpha)e^x\displaystyle\int_x^{+\infty}\frac{e^{-t}}{t^\alpha}\,dt$ est bien définie pour $x>0$. Sa dérivée vaut :
$$g_\alpha'(x)=g_\alpha(x)-\Gamma(\alpha)e^x\cdot\frac{e^{-x}}{x^\alpha}=g_\alpha(x)-\frac{\Gamma(\alpha)}{x^\alpha},$$
donc $g_\alpha-g_\alpha'=\Gamma(\alpha)/x^\alpha$ : **$g_\alpha$ est une solution particulière** de $y-y'=\dfrac{\Gamma(\alpha)}{x^\alpha}$.

Posons $h=f_\alpha-g_\alpha$. Alors $h-h'=(f_\alpha-f_\alpha')-(g_\alpha-g_\alpha')=0$, donc $h(x)=Ce^x$. Montrons que $h$ tend vers $0$ en $+\infty$ : d'une part $f_\alpha(x)\to0$ (Q18) ; d'autre part, pour $t\ge x>0$, $t^{-\alpha}\le x^{-\alpha}$, donc
$$0\le g_\alpha(x)\le\Gamma(\alpha)e^x\cdot\frac{1}{x^\alpha}\int_x^{+\infty}e^{-t}\,dt=\frac{\Gamma(\alpha)}{x^\alpha}\xrightarrow[x\to+\infty]{}0$$
(puisque $\alpha>0$). Ainsi $h(x)=Ce^x\to0$, ce qui impose $C=0$ : $\boxed{f_\alpha=g_\alpha}$ sur $]0,+\infty[$.

### Q22

Par continuité de $f_\alpha$ en $0$ (Q16), $f_\alpha(0)=\displaystyle\int_0^{+\infty}\frac{t^{\alpha-1}}{1+t}\,dt=I(\alpha)+J(\alpha)$. D'autre part, d'après Q21, quand $x\to0^+$ :
$$f_\alpha(x)=\Gamma(\alpha)e^x\int_x^{+\infty}t^{-\alpha}e^{-t}\,dt\xrightarrow[x\to0^+]{}\Gamma(\alpha)\int_0^{+\infty}t^{-\alpha}e^{-t}\,dt=\Gamma(\alpha)\Gamma(1-\alpha),$$
car $1-\alpha>0$. D'où :
$$\boxed{\int_0^{+\infty}\frac{t^{\alpha-1}}{1+t}\,dt=\Gamma(\alpha)\int_0^{+\infty}\frac{e^{-t}}{t^\alpha}\,dt=\Gamma(\alpha)\,\Gamma(1-\alpha)}.$$

### Q23

En combinant Q22 et Q14 :
$$\boxed{\Gamma(\alpha)\,\Gamma(1-\alpha)=\int_0^{+\infty}\frac{t^{\alpha-1}}{1+t}\,dt=\frac{\pi}{\sin(\pi\alpha)}}.$$

### Q24

Pour $\alpha=\dfrac12$, Q23 donne $\Gamma(\frac12)^2=\dfrac{\pi}{\sin(\pi/2)}=\pi$, donc $\Gamma(\frac12)=\sqrt\pi$. Avec $t=u^2$ dans $\Gamma(\frac12)=\int_0^{+\infty}t^{-1/2}e^{-t}\,dt$ :
$$\Gamma\Bigl(\frac12\Bigr)=2\int_0^{+\infty}e^{-u^2}\,du,$$
d'où l'intégrale de Gauss $\boxed{\displaystyle\int_0^{+\infty}e^{-t^2}\,dt=\frac{\sqrt\pi}{2}}$.
