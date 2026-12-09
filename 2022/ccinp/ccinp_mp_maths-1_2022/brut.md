# CCINP MP — Maths 1 2022 · Corrigé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

**Rédaction** · mistral-large-4 High · vitesse non renseignée

## Présentation du sujet

Épreuve de Mathématiques 1 du concours CCINP, filière MP, session 2022 (durée 4 h, calculatrices interdites). Le sujet comporte un **exercice** et un **problème** dont les parties sont largement indépendantes, soit **27 questions** :

- **Exercice (Q1–Q6)** — « code oublié » : loi géométrique (fonction génératrice, espérance), probabilité de trouver un code à 4 chiffres, loi de la variable « nombre d'essais » selon que le tirage se fait sans ou avec remise, puis deux questions d'informatique (Python) : simulation de la recherche du code et fonction de cryptage ;
- **Problème — Intégrales de Fresnel (Q7–Q27)** : Partie I, étude de $H(x)=\int_0^x e^{it^2}\,dt$ (régularité, parité, série entière, changement de variable, intégration par parties, convergence de l'intégrale généralisée, méthodes des rectangles en Python) ; Partie II, calcul des intégrales de Fresnel à l'aide de $g(x)=\int_{-\infty}^{+\infty}\frac{e^{-x^2(t^2-i)}}{t^2-i}\,dt$ (convergence dominée, dérivation sous le signe intégral, décomposition en éléments simples, valeur en 0) ; Partie III, étude de la série de fonctions $S(x)=\sum_{n=1}^{+\infty}\frac{e^{inx}}{n}$ sur $]0,2\pi[$ (transformation d'Abel, somme géométrique, comparaison série/intégrale, équivalent en $0^+$).

**Notions mobilisées** : probabilités discrètes (loi géométrique, fonction génératrice) ; séries entières et intégration terme à terme ; intégration par parties et critère de Cauchy pour les intégrales généralisées ; théorèmes de convergence dominée et de dérivation sous le signe intégral ; décomposition en éléments simples dans $\mathbb{C}(X)$ ; transformation d'Abel (sommation par parties) ; scripts Python (boucles, fonctions, nombres complexes).

**Gestion du temps** : 4 h pour 27 questions ; les questions courtes (Q2–Q4, Q8, Q15, Q22–Q23) doivent être enchaînées sans s'arrêter ; les questions Python (Q5, Q6, Q13, Q14) rapportent des points facilement.

**Source** : extraction texte de l'énoncé. Quelques formules de l'énoncé (Q10, Q11, Q20, Q21, Q25) sont partiellement illisibles dans le texte fourni ; elles ont été restituées par le calcul et les résultats obtenus sont cohérents entre eux — la limite est signalée dans la revue. L'énoncé ne comporte aucune figure.

## Exercice — Deviner un code à 4 chiffres

### Q1
#### Solution
Soit $X$ une variable aléatoire suivant la loi géométrique de paramètre $p\in\,]0,1[$ sur $\mathbb{N}^*$ : pour $k\ge1$,

$$
\mathbb{P}(X=k)=(1-p)^{k-1}p
$$

Sa fonction génératrice est

$$
G_X(z)=\mathbb{E}(z^X)=\sum_{k=1}^{+\infty}(1-p)^{k-1}p\,z^k
$$

somme d'une série géométrique de raison $(1-p)z$, d'où

$$
\boxed{G_X(z)=\frac{pz}{1-(1-p)z}\qquad\left(|z|<\frac{1}{1-p}\right)}
$$

L'espérance s'obtient en dérivant et en évaluant en $z=1$ :

$$
G_X'(z)=\frac{p}{\left(1-(1-p)z\right)^2}
$$

$$
\boxed{\mathbb{E}(X)=G_X'(1)=\frac{1}{p}}
$$

### Q2
#### Solution
Il y a $10^4$ codes possibles (4 chiffres, chacun de 0 à 9), équiprobables. En un essai au hasard, la probabilité de tomber sur le bon code est

$$
\boxed{p=\frac{1}{10^4}=10^{-4}}
$$

### Q3
#### Solution
M. Toutlemonde choisit à chaque étape un code au hasard **parmi les codes non encore testés** : à l'étape $k$, le bon code a probabilité $\frac{1}{10^4-k+1}$ d'être tiré, conditionnellement aux échecs précédents, ce qui conduit à la loi uniforme. Plus directement : par symétrie des $10^4$ codes, la position du bon code dans l'ordre des essais est équiprobable sur $\{1,\dots,10^4\}$ :

$$
\forall k\in\{1,\dots,10^4\},\quad \mathbb{P}(X=k)=\frac{1}{10^4}
$$

$$
\boxed{\mathbb{E}(X)=\frac{1}{10^4}\sum_{k=1}^{10^4}k=\frac{10^4+1}{2}=\frac{10001}{2}=5000{,}5}
$$

### Q4
#### Solution
Avec remise, les essais sont indépendants et ont chacun la probabilité $p=10^{-4}$ de réussir : $X$ suit la **loi géométrique** de paramètre $p=10^{-4}$ (Q1) :

$$
\forall k\ge1,\quad \mathbb{P}(X=k)=(1-10^{-4})^{k-1}\,10^{-4}
$$

$$
\boxed{\mathbb{E}(X)=\frac{1}{p}=10^4=10000}
$$

### Q5
#### Solution
Script complété ($k$ compte l'essai en cours : le premier essai vaut $k=1$, et chaque essai infructueux incrémente $k$) :

```python
code = 4714
n = int(input('Taper un code à 4 chiffres : '))
k = 1
while n != code:
    n = int(input('Taper un code à 4 chiffres : '))
    k = k + 1
print('Vous avez trouvé le code en ' + str(k) + ' essais.')
```

### Q6
#### Solution

```python
def crypte(m):
    return [(c + 5) % 10 for c in m]
```

Vérification : `crypte([4,7,1,4])` renvoie `[9,2,6,9]`.

## Problème — Intégrales de Fresnel

## Partie I — Intégrales fonctions de leur borne

On définit $H(x)=\int_0^x e^{it^2}\,dt$ sur $\mathbb{R}$.

### Q7
#### Solution
La fonction $t\mapsto e^{it^2}$ est continue sur $\mathbb{R}$ ; par le théorème fondamental de l'analyse, $H$ est de classe $C^1$ sur $\mathbb{R}$ et

$$
H'(x)=e^{ix^2}
$$

La fonction $x\mapsto e^{ix^2}$ est $C^\infty$ sur $\mathbb{R}$ ; si $H$ est de classe $C^k$, alors $H^{(k)}=(e^{ix^2})^{(k-1)}$ est $C^\infty$, donc $H$ est $C^{k+1}$. Par récurrence :

$$
\boxed{H\text{ est définie et de classe }C^\infty\text{ sur }\mathbb{R},\qquad H'(x)=e^{ix^2}}
$$

### Q8
#### Solution
Par le changement de variable $u=-t$ dans l'intégrale définissant $H(-x)$ :

$$
H(-x)=\int_0^{-x}e^{it^2}\,dt=-\int_0^{x}e^{iu^2}\,du=-H(x)
$$

$$
\boxed{H\text{ est impaire}}
$$

### Q9
#### Solution
Pour tout $t\in\mathbb{R}$, la série entière de l'exponentielle donne

$$
e^{it^2}=\sum_{n=0}^{+\infty}\frac{(it^2)^n}{n!}=\sum_{n=0}^{+\infty}\frac{i^n t^{2n}}{n!}
$$

série entière en $t$ de rayon $+\infty$. Par intégration terme à terme sur $[0,x]$ (licite sur tout segment) :

$$
H(x)=\sum_{n=0}^{+\infty}\frac{i^n}{n!}\int_0^x t^{2n}\,dt
$$

$$
\boxed{H(x)=\sum_{n=0}^{+\infty}\frac{i^n\,x^{2n+1}}{n!\,(2n+1)}\quad\text{valable sur }\mathbb{R}\text{ tout entier}}
$$

### Q10
#### Solution
Pour $x>0$, on pose $u=t^2$, soit $t=\sqrt u$ et $dt=\frac{du}{2\sqrt u}$ ; quand $t$ parcourt $[0,x]$, $u$ parcourt $[0,x^2]$ :

$$
\boxed{H(x)=\int_0^{x^2}\frac{e^{iu}}{2\sqrt u}\,du\qquad(x>0)}
$$

### Q11
#### Solution
Pour $x>2\pi$ (c'est-à-dire $x^2>4\pi^2>2\pi$), Q10 donne

$$
H(x)-H(2\pi)=\int_{2\pi}^{x^2}\frac{e^{iu}}{2\sqrt u}\,du
$$

Intégration par parties avec $v(u)=\frac{1}{2\sqrt u}$ et $dw=e^{iu}\,du$ (donc $w=\frac{e^{iu}}{i}$) :

$$
H(x)-H(2\pi)=\left[\frac{e^{iu}}{2i\sqrt u}\right]_{2\pi}^{x^2}+\frac{1}{4i}\int_{2\pi}^{x^2}\frac{e^{iu}}{u^{3/2}}\,du
$$

Comme $\frac{1}{i}=-i$ et $e^{2\pi i}=1$ :

$$
\boxed{H(x)-H(2\pi)=-\frac{i\,e^{ix^2}}{2x}+\frac{i}{2\sqrt{2\pi}}-\frac{i}{4}\int_{2\pi}^{x^2}\frac{e^{iu}}{u^{3/2}}\,du}
$$

### Q12
#### Solution
Pour $x_2>x_1>2\pi$, le même calcul appliqué sur $[x_1^2,x_2^2]$ (intégration par parties, puis majoration $|e^{iu}|=1$) donne

$$
|H(x_2)-H(x_1)|\le\frac{1}{2x_1}+\frac{1}{2x_2}+\frac14\int_{x_1^2}^{x_2^2}u^{-3/2}\,du
$$

Or $\int_{x_1^2}^{x_2^2}u^{-3/2}\,du=2\left(\frac{1}{x_1}-\frac{1}{x_2}\right)$, donc

$$
|H(x_2)-H(x_1)|\le\frac{1}{2x_1}+\frac{1}{2x_2}+\frac12\left(\frac{1}{x_1}-\frac{1}{x_2}\right)=\frac{1}{x_1}
$$

Comme $\frac{1}{x_1}\to0$ quand $x_1\to+\infty$, le critère de Cauchy assure l'existence de $\lim_{x\to+\infty}H(x)$ :

$$
\boxed{\text{l'intégrale généralisée }\int_0^{+\infty}e^{it^2}\,dt\text{ converge}}
$$

### Q13
#### Solution
Méthode des rectangles (ici rectangles à gauche) : on découpe $[a,b]$ en $n$ intervalles de largeur $h=\frac{b-a}{n}$ et on approche l'intégrale par $\sum_{k=0}^{n-1}h\,f(a+kh)$ :

```python
def I(f, a, b, n):
    h = (b - a) / n
    S = 0
    for k in range(n):
        S = S + f(a + k * h)
    return h * S
```

### Q14
#### Solution
$H(x)=\int_0^x e^{it^2}\,dt$ s'obtient avec la fonction `I` de Q13, appliquée à $f(t)=e^{it^2}$ (soit `exp(1j*t**2)` en Python) sur $[0,x]$ :

```python
from cmath import exp

def H(x, n):
    return I(lambda t: exp(1j * t**2), 0, x, n)
```

## Partie II — Calcul des intégrales de Fresnel

$g(x)=\int_{-\infty}^{+\infty}\frac{e^{-x^2(t^2-i)}}{t^2-i}\,dt$ et $f(x,t)=\frac{e^{-x^2(t^2-i)}}{t^2-i}$.

### Q15
#### Solution
Pour $(x,t)\in\mathbb{R}^2$, avec $|e^z|=e^{\operatorname{Re}(z)}$ :

$$
\left|e^{-x^2(t^2-i)}\right|=e^{\operatorname{Re}(-x^2(t^2-i))}=e^{-x^2t^2}
$$

$$
\boxed{|t^2-i|=\sqrt{t^4+1}}
$$

### Q16
#### Solution
Parité : $f(x,-t)=f(x,t)$ car l'expression ne dépend que de $t^2$, donc

$$
g(x)=2\int_0^{+\infty}f(x,t)\,dt
$$

Or, d'après Q15,

$$
|f(x,t)|=\frac{e^{-x^2t^2}}{\sqrt{t^4+1}}\le\frac{1}{\sqrt{t^4+1}}
$$

et $t\mapsto\frac{1}{\sqrt{t^4+1}}$ est intégrable sur $[0,+\infty[$ (équivalent à $\frac{1}{t^2}$ en $+\infty$). Donc $g$ est définie sur $\mathbb{R}$. Pour la continuité : si $x_n\to x$, alors $f(x_n,t)\to f(x,t)$ pour tout $t\in\mathbb{R}$ et la domination ci-dessus (indépendante de $n$) permet d'appliquer le théorème de convergence dominée, d'où $g(x_n)\to g(x)$ :

$$
\boxed{g\text{ est définie et continue sur }\mathbb{R}}
$$

### Q17
#### Solution
Soit $(x_n)$ une suite tendant vers $+\infty$. Pour $t\neq0$, $e^{-x_n^2t^2}\to0$, donc $f(x_n,t)\to0$ ; de plus $|f(x_n,t)|\le\frac{1}{\sqrt{t^4+1}}$, fonction intégrable sur $\mathbb{R}$ (l'ensemble $\{0\}$ est négligeable). Par convergence dominée :

$$
\lim_{n\to+\infty}g(x_n)=\int_{-\infty}^{+\infty}\lim_{n\to+\infty}f(x_n,t)\,dt=0
$$

Ceci vaut pour toute suite $x_n\to+\infty$, donc $\lim_{x\to+\infty}g(x)=0$. Enfin $f(-x,t)=f(x,t)$, donc $g$ est paire, ce qui donne aussi la limite en $-\infty$ :

$$
\boxed{\lim_{x\to+\infty}g(x)=\lim_{x\to-\infty}g(x)=0}
$$

### Q18
#### Solution
Soit $[a,b]\subset\mathbb{R}^*$ un segment compact ; posons $a_0=\min(|a|,|b|)>0$ et $M=\max(|a|,|b|)$. Pour $x\in[a,b]$,

$$
\left|\frac{\partial f}{\partial x}(x,t)\right|=\left|-2x(t^2-i)f(x,t)\right|=2|x|\,e^{-x^2t^2}\le 2M\,e^{-a_0^2t^2}
$$

et $t\mapsto e^{-a_0^2t^2}$ est intégrable sur $\mathbb{R}$. Le théorème de dérivation sous le signe intégral s'applique sur $[a,b]$, et ceci pour tout segment de $\mathbb{R}^*$ : $g$ est $C^1$ sur $\mathbb{R}^*$ et

$$
g'(x)=\int_{-\infty}^{+\infty}\frac{\partial f}{\partial x}(x,t)\,dt=-2x\int_{-\infty}^{+\infty}e^{-x^2(t^2-i)}\,dt
$$

### Q19
#### Solution
Pour $x>0$, par le changement de variable $u=xt$ :

$$
\int_{-\infty}^{+\infty}e^{-x^2(t^2-i)}\,dt=e^{ix^2}\int_{-\infty}^{+\infty}e^{-x^2t^2}\,dt
$$

$$
\int_{-\infty}^{+\infty}e^{-x^2t^2}\,dt=\frac1x\int_{-\infty}^{+\infty}e^{-u^2}\,du=\frac{\sqrt\pi}{x}
$$

En reportant dans l'expression de $g'(x)$ (Q18) :

$$
\boxed{\forall x>0,\quad g'(x)=-2x\cdot e^{ix^2}\cdot\frac{\sqrt\pi}{x}=-2\sqrt\pi\,e^{ix^2}}
$$

### Q20
#### Solution
Les racines de $X^2-i$ dans $\mathbb{C}$ sont $\pm a$ avec $a=e^{i\pi/4}=\frac{1+i}{\sqrt2}$ (car $a^2=i$). La décomposition en éléments simples dans $\mathbb{C}(X)$ est donc

$$
\frac{1}{X^2-i}=\frac{1}{2a}\left(\frac{1}{X-a}-\frac{1}{X+a}\right)
$$

$$
\boxed{\frac{1}{X^2-i}=\frac{1-i}{2\sqrt2}\left(\frac{1}{X-\frac{1+i}{\sqrt2}}-\frac{1}{X+\frac{1+i}{\sqrt2}}\right)}
$$

L'énoncé admet ensuite une décomposition réelle faisant intervenir $X^4+1=(X^2-\sqrt2 X+1)(X^2+\sqrt2 X+1)$ ; on retiendra surtout l'identité

$$
\frac{1}{X^2-i}=\frac{X^2+i}{X^4+1}
$$

On en déduit les intégrales demandées. D'abord $\frac{t^2-\sqrt2 t+1}{t^4+1}=\frac{1}{t^2+\sqrt2 t+1}$, et par le changement $u=\sqrt2 t+1$ :

$$
\int_{-\infty}^{+\infty}\frac{t^2-\sqrt2 t+1}{t^4+1}\,dt=\int_{-\infty}^{+\infty}\frac{dt}{t^2+\sqrt2 t+1}
$$

$$
\int_{-\infty}^{+\infty}\frac{dt}{(t+\frac{1}{\sqrt2})^2+\frac12}=\sqrt2\left[\arctan(\sqrt2\,t+1)\right]_{-\infty}^{+\infty}=\pi\sqrt2
$$

$$
\boxed{\int_{-\infty}^{+\infty}\frac{t^2-\sqrt2 t+1}{t^4+1}\,dt=\pi\sqrt2}
$$

Par le changement $t\mapsto-t$, $\int_{-\infty}^{+\infty}\frac{t^2+\sqrt2 t+1}{t^4+1}\,dt=\pi\sqrt2$ également. Comme $t^2+1=\frac{(t^2+\sqrt2 t+1)+(t^2-\sqrt2 t+1)}{2}$ :

$$
\int_{-\infty}^{+\infty}\frac{t^2+1}{t^4+1}\,dt=\pi\sqrt2
$$

Enfin, par le changement $t\mapsto\frac1t$, $\int_{-\infty}^{+\infty}\frac{t^2}{t^4+1}\,dt=\int_{-\infty}^{+\infty}\frac{1}{t^4+1}\,dt$, d'où

$$
\boxed{\int_{-\infty}^{+\infty}\frac{dt}{t^4+1}=\int_{-\infty}^{+\infty}\frac{t^2\,dt}{t^4+1}=\frac{\pi\sqrt2}{2}}
$$

Il vient finalement

$$
g(0)=\int_{-\infty}^{+\infty}\frac{dt}{t^2-i}=\int_{-\infty}^{+\infty}\frac{t^2+i}{t^4+1}\,dt
$$

$$
\boxed{g(0)=\frac{\pi\sqrt2}{2}+i\,\frac{\pi\sqrt2}{2}=\frac{(1+i)\,\pi\sqrt2}{2}=\frac{(1+i)\pi}{\sqrt2}}
$$

### Q21
#### Solution
D'après Q18 et Q19, pour $x>0$ : $g'(x)=-2\sqrt\pi\,e^{ix^2}=-2\sqrt\pi\,H'(x)$, donc $g+2\sqrt\pi H$ est constante sur $]0,+\infty[$. Par continuité de $g$ en $0$ (Q16) et de $H$ :

$$
\boxed{\forall x>0,\quad g(x)=g(0)-2\sqrt\pi\,H(x)=\frac{(1+i)\pi}{\sqrt2}-2\sqrt\pi\,H(x)}
$$

Quand $x\to+\infty$, $g(x)\to0$ (Q17) et $H(x)\to C:=\int_0^{+\infty}e^{it^2}\,dt$ (Q12), donc

$$
0=\frac{(1+i)\pi}{\sqrt2}-2\sqrt\pi\,C
$$

$$
\boxed{\int_0^{+\infty}e^{it^2}\,dt=C=\frac{(1+i)\pi}{2\sqrt{2\pi}}=\frac{(1+i)\sqrt{2\pi}}{4}}
$$

En prenant les parties réelle et imaginaire :

$$
\boxed{\int_0^{+\infty}\cos(t^2)\,dt=\int_0^{+\infty}\sin(t^2)\,dt=\frac{\sqrt{2\pi}}{4}=\sqrt{\frac{\pi}{8}}}
$$

## Partie III — Étude d'une série de fonctions

$S(x)=\sum_{n=1}^{+\infty}\frac{e^{inx}}{n}$, et $f_n(x)=\frac{e^{inx}}{n}$ pour $n\ge1$.

### Q22
#### Solution
Posons $M=\sup_{n}|b_n|<+\infty$. L'identité admise (sommation par parties) est

$$
\sum_{n=1}^{N}a_n(b_n-b_{n-1})=\sum_{n=1}^{N}(a_n-a_{n+1})b_n+a_{N+1}b_N-a_1b_0
$$

La série $\sum(a_n-a_{n+1})b_n$ converge absolument, car $a_n-a_{n+1}\ge0$ et

$$
\sum_{n=1}^{N}|a_n-a_{n+1}|\,|b_n|\le M\sum_{n=1}^{N}(a_n-a_{n+1})=M(a_1-a_{N+1})\le Ma_1<+\infty
$$

De plus $a_{N+1}b_N\to0$ quand $N\to+\infty$ (car $a_n\to0$ et $(b_n)$ est bornée). La somme partielle de gauche a donc une limite :

$$
\boxed{\text{la série }\sum_{n\ge1}a_n(b_n-b_{n-1})\text{ converge}}
$$

### Q23
#### Solution
Pour $x\in\,]0,2\pi[$, $e^{ix}\neq1$ et la somme géométrique donne

$$
\sum_{k=1}^{n}e^{ikx}=e^{ix}\,\frac{1-e^{inx}}{1-e^{ix}}
$$

Or $1-e^{ix}=-2i\,e^{ix/2}\sin\frac{x}{2}$ et $1-e^{inx}=-2i\,e^{inx/2}\sin\frac{nx}{2}$, donc

$$
\boxed{\sum_{k=1}^{n}e^{ikx}=e^{i(n+1)x/2}\,\frac{\sin(nx/2)}{\sin(x/2)}}
$$

### Q24
#### Solution
Soit $x\in\,]0,2\pi[$. Posons $a_n=\frac1n$ (suite positive décroissante de limite nulle) et $b_n=\sum_{k=1}^{n}e^{ikx}$ avec $b_0=0$. Alors $b_n-b_{n-1}=e^{inx}$ et, d'après Q23,

$$
|b_n|\le\frac{1}{|\sin(x/2)|}=\frac{1}{\sin(x/2)}
$$

car $\sin(x/2)>0$ sur $]0,2\pi[$ : la suite $(b_n)$ est bornée. La question Q22 s'applique à $\sum a_n(b_n-b_{n-1})=\sum\frac{e^{inx}}{n}$ :

$$
\boxed{S(x)=\sum_{n=1}^{+\infty}\frac{e^{inx}}{n}\text{ est définie pour tout }x\in\,]0,2\pi[}
$$

### Q25
#### Solution
L'inégalité admise se réécrit, puisque $\frac{e^{i(k+1)x}-e^{ikx}}{ikx}=\frac{e^{ix}-1}{ix}\cdot\frac{e^{ikx}}{k}$ :

$$
\left|\frac{e^{ix}-1}{ix}\cdot\frac{e^{ikx}}{k}-\int_k^{k+1}\frac{e^{itx}}{t}\,dt\right|\le\frac{3}{4k^2}
$$

En sommant pour $k=1,\dots,N$ (les intégrales se recollent en $\int_1^{N+1}$) et par inégalité triangulaire :

$$
\left|\frac{e^{ix}-1}{ix}\sum_{k=1}^{N}\frac{e^{ikx}}{k}-\int_1^{N+1}\frac{e^{itx}}{t}\,dt\right|\le\sum_{k=1}^{N}\frac{3}{4k^2}\le\frac{3}{4}\sum_{k=1}^{+\infty}\frac{1}{k^2}=\frac{\pi^2}{8}
$$

Quand $N\to+\infty$, la série converge (Q24) et $\int_1^{N+1}\frac{e^{itx}}{t}\,dt$ converge (intégration par parties, $x\neq0$ fixé), donc à la limite :

$$
\boxed{\exists C>0\ (\text{ex. }C=\tfrac{\pi^2}{8}),\ \forall x\in\,]0,2\pi[\ :\ \left|\frac{e^{ix}-1}{ix}\,S(x)-\int_1^{+\infty}\frac{e^{itx}}{t}\,dt\right|\le C}
$$

### Q26
#### Solution
Par le changement de variable $u=tx$ (pour $x>0$) :

$$
I(x)=x\int_1^{+\infty}\frac{e^{itx}}{t}\,dt=x\int_x^{+\infty}\frac{e^{iu}}{u}\,du
$$

On coupe $\int_x^{+\infty}=\int_x^1+\int_1^{+\infty}$. L'intégrale $\int_1^{+\infty}\frac{e^{iu}}{u}\,du$ converge (IPP), donc $x\int_1^{+\infty}\frac{e^{iu}}{u}\,du\to0$. Sur $]0,1]$, $|e^{iu}-1|\le u$, donc

$$
\int_x^1\frac{e^{iu}}{u}\,du=\int_x^1\frac{du}{u}+\int_x^1\frac{e^{iu}-1}{u}\,du=-\ln x+O(1)
$$

d'où $x\int_x^1\frac{e^{iu}}{u}\,du=-x\ln x+O(x)\to0$ par croissance comparée. Finalement :

$$
\boxed{\lim_{x\to0^+}I(x)=0}
$$

### Q27
#### Solution
D'abord

$$
\frac{e^{ix}-1}{ix}\xrightarrow[x\to0^+]{}1
$$

D'après Q25, $\frac{e^{ix}-1}{ix}S(x)=\frac{I(x)}{x}+O(1)$ avec $\frac{I(x)}{x}=\int_x^{+\infty}\frac{e^{iu}}{u}\,du$. D'après Q26, $\frac{I(x)}{x}=-\ln x+O(1)\sim-\ln x\to+\infty$. Comme $\frac{e^{ix}-1}{ix}\to1$, on en déduit

$$
\boxed{S(x)\sim\frac{I(x)}{x}\sim-\ln x\qquad(x\to0^+)}
$$

## Bilan

- **Exercice** : fonction génératrice de la loi géométrique $G_X(z)=\frac{pz}{1-(1-p)z}$, $\mathbb{E}(X)=\frac1p$ ; un essai au hasard : $p=10^{-4}$ ; tirage sans remise → loi uniforme sur $\{1,\dots,10^4\}$, $\mathbb{E}(X)=\frac{10001}{2}$ ; tirage avec remise → loi géométrique de paramètre $10^{-4}$, $\mathbb{E}(X)=10^4$ ; scripts Python de simulation et de cryptage (`(c+5)%10`).
- **Partie I** : $H\in C^\infty(\mathbb{R})$, $H'(x)=e^{ix^2}$, $H$ impaire ; $H(x)=\sum_{n\ge0}\frac{i^n x^{2n+1}}{n!(2n+1)}$ sur $\mathbb{R}$ ; pour $x>0$, $H(x)=\int_0^{x^2}\frac{e^{iu}}{2\sqrt u}\,du$ ; IPP entre $x_1^2$ et $x_2^2$ → $|H(x_2)-H(x_1)|\le\frac{1}{x_1}$ → convergence de $\int_0^{+\infty}e^{it^2}\,dt$ ; méthode des rectangles en Python (`I(f,a,b,n)`, `H(x,n)`).
- **Partie II** : $g$ définie, continue, paire sur $\mathbb{R}$, de limite nulle en $\pm\infty$ (convergence dominée) ; $g\in C^1(\mathbb{R}^*)$ et $g'(x)=-2\sqrt\pi e^{ix^2}$ pour $x>0$ ; $g(0)=\frac{(1+i)\pi}{\sqrt2}$ ; d'où $g(x)=\frac{(1+i)\pi}{\sqrt2}-2\sqrt\pi H(x)$ et les valeurs de Fresnel $\int_0^{+\infty}e^{it^2}\,dt=\frac{(1+i)\sqrt{2\pi}}{4}$, $\int_0^{+\infty}\cos t^2\,dt=\int_0^{+\infty}\sin t^2\,dt=\frac{\sqrt{2\pi}}{4}$.
- **Partie III** : transformation d'Abel (Q22) + somme géométrique bornée (Q23) → convergence de $S$ sur $]0,2\pi[$ ; comparaison terme à terme série/intégrale (Q25, constante $\frac{\pi^2}{8}$) ; $I(x)=x\int_x^{+\infty}\frac{e^{iu}}{u}\,du\to0$ et $S(x)\sim-\ln x$ en $0^+$.
- **Limites de la source** : les formules de Q10, Q11, Q20, Q21, Q25, partiellement illisibles dans l'extraction texte, ont été restituées par le calcul (cohérence interne vérifiée, voir la revue) ; aucune figure dans l'énoncé.
