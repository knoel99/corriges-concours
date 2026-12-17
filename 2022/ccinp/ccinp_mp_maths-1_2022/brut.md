# CCINP MP — Maths 1 2022 · Corrigé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | mistral-large-4 | high · vitesse non renseignée | non renseignée | — |
| Révision | Claude Fable 5.2 | max · standard | 12/12/2026 | [voir le diff](https://github.com/knoel99/corriges-concours/commit/e90927a7fb1603604a1a181931338280ded06ca5#diff-57284c810279ad82c1065e9290dd663246c8c34c2dfc4e0bb56f129d1c59183b) |

## Présentation du sujet

Épreuve de Mathématiques 1 du concours CCINP, filière MP, session 2022 (durée 4 h, calculatrices interdites). Le sujet comporte un **exercice** et un **problème** dont les parties sont largement indépendantes, soit **27 questions** :

- **Exercice (Q1–Q6)** — « code oublié » : loi géométrique (fonction génératrice, espérance), probabilité de trouver un code à 4 chiffres, loi de la variable « nombre d'essais » selon que le tirage se fait sans ou avec remise, puis deux questions d'informatique (Python) : simulation de la recherche du code et fonction de cryptage ;
- **Problème — Intégrales de Fresnel (Q7–Q27)** : Partie I, étude de $H(x)=\int_0^x e^{it^2}\,dt$ (régularité, parité, série entière, changement de variable, intégration par parties, convergence de l'intégrale généralisée, méthodes des rectangles en Python) ; Partie II, calcul des intégrales de Fresnel à l'aide de $g(x)=\int_{-\infty}^{+\infty}\frac{e^{-x^2(t^2-i)}}{t^2-i}\,dt$ (convergence dominée, dérivation sous le signe intégral, décomposition en éléments simples, valeur en 0) ; Partie III, étude de la série de fonctions $S(x)=\sum_{n=1}^{+\infty}\frac{e^{inx}}{\sqrt n}$ sur $]0,2\pi[$ (transformation d'Abel, somme géométrique, comparaison série/intégrale, équivalent en $0^+$).

**Notions mobilisées** : probabilités discrètes (loi géométrique, fonction génératrice) ; séries entières et intégration terme à terme ; intégration par parties, changement de variable et intégrabilité pour les intégrales généralisées ; théorèmes de convergence dominée et de dérivation sous le signe intégral ; décomposition en éléments simples dans $\mathbb{C}(X)$ ; transformation d'Abel (sommation par parties) ; scripts Python (boucles, fonctions, nombres complexes).

**Gestion du temps** : 4 h pour 27 questions ; les questions courtes (Q2–Q4, Q8, Q15, Q22–Q23) doivent être enchaînées sans s'arrêter ; les questions Python (Q5, Q6, Q13, Q14) rapportent des points facilement.

**Source** : énoncé officiel de la banque (PDF), formules relues sur l'original. L'énoncé ne comporte aucune figure.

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

Le rayon de convergence $\frac{1}{1-p}$ est strictement supérieur à 1 : $G_X$ est dérivable en 1, donc $X$ est d'espérance finie et $\mathbb{E}(X)=G_X'(1)$. Or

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
M. Toutlemonde choisit à chaque étape un code au hasard **parmi les codes non encore testés** : $X$ prend ses valeurs dans $\{1,\dots,N\}$ avec $N=10^4$. Sachant que les $j-1$ premiers essais ont échoué, il reste $N-j+1$ codes équiprobables, dont le bon : le $j$-ième essai échoue avec la probabilité $\frac{N-j}{N-j+1}$ et réussit avec la probabilité $\frac{1}{N-j+1}$. Par la formule des probabilités composées (produit télescopique), pour $k\in\{1,\dots,N\}$ :

$$
\mathbb{P}(X=k)=\frac{N-1}{N}\times\frac{N-2}{N-1}\times\cdots\times\frac{N-k+1}{N-k+2}\times\frac{1}{N-k+1}=\frac{1}{N}
$$

$X$ suit donc la loi uniforme sur $\{1,\dots,10^4\}$ :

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
Soit $x>0$. L'application $u\mapsto\sqrt u$ est une bijection strictement croissante et de classe $C^1$ de $]0,x^2]$ sur $]0,x]$. Le changement de variable $t=\sqrt u$, $dt=\frac{du}{2\sqrt u}$, est donc licite dans $\int_0^x e^{it^2}\,dt$ : l'intégrale $\int_0^{x^2}\frac{e^{iu}}{2\sqrt u}\,du$, généralisée en 0, converge et lui est égale.

$$
\boxed{H(x)=\frac12\int_0^{x^2}\frac{e^{iu}}{\sqrt u}\,du\qquad(x>0)}
$$

### Q11
#### Solution
Soit $x>4\pi^2$ ; en particulier $x>\sqrt{2\pi}$, donc $x^2>2\pi$ (seule cette inégalité sert). Q10 appliquée en $x$ et en $\sqrt{2\pi}$ donne, par la relation de Chasles,

$$
H(x)-H(\sqrt{2\pi})=\frac12\int_{2\pi}^{x^2}\frac{e^{iu}}{\sqrt u}\,du
$$

Intégration par parties sur le segment $[2\pi,x^2]$ (fonctions de classe $C^1$) : on dérive $u\mapsto\frac{1}{2\sqrt u}$ et on primitive $u\mapsto e^{iu}$ en $u\mapsto\frac{e^{iu}}{i}$ :

$$
H(x)-H(\sqrt{2\pi})=\left[\frac{e^{iu}}{2i\sqrt u}\right]_{2\pi}^{x^2}+\frac{1}{4i}\int_{2\pi}^{x^2}\frac{e^{iu}}{u^{3/2}}\,du
$$

Comme $\frac{1}{i}=-i$, $\sqrt{x^2}=x$ et $e^{2i\pi}=1$ :

$$
\boxed{H(x)-H(\sqrt{2\pi})=-i\,\frac{e^{ix^2}}{2x}+\frac{i}{2\sqrt{2\pi}}-\frac{i}{4}\int_{2\pi}^{x^2}\frac{e^{iu}}{u^{3/2}}\,du}
$$

### Q12
#### Solution
On fait tendre $x$ vers $+\infty$ dans l'égalité de Q11. D'une part $\left|\frac{e^{ix^2}}{2x}\right|=\frac{1}{2x}\to0$. D'autre part $\left|\frac{e^{iu}}{u^{3/2}}\right|=\frac{1}{u^{3/2}}$ et $u\mapsto\frac{1}{u^{3/2}}$ est intégrable sur $[2\pi,+\infty[$ (Riemann, $\frac32>1$) : $u\mapsto\frac{e^{iu}}{u^{3/2}}$ y est intégrable, donc $\int_{2\pi}^{x^2}\frac{e^{iu}}{u^{3/2}}\,du$ a une limite finie quand $x\to+\infty$. Ainsi

$$
\lim_{x\to+\infty}H(x)=H(\sqrt{2\pi})+\frac{i}{2\sqrt{2\pi}}-\frac{i}{4}\int_{2\pi}^{+\infty}\frac{e^{iu}}{u^{3/2}}\,du
$$

$H(x)=\int_0^x e^{it^2}\,dt$ a une limite finie quand $x\to+\infty$, ce qui est la définition de la convergence :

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
Pour tout $x$ réel, $t\mapsto f(x,t)$ est continue sur $\mathbb{R}$ (le dénominateur $t^2-i$ ne s'annule pas). Parité : $f(x,-t)=f(x,t)$ car l'expression ne dépend que de $t^2$, donc, sous réserve de convergence,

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
Soit $(x_n)$ une suite tendant vers $+\infty$. Par parité (Q16), $g(x_n)=2\int_0^{+\infty}f(x_n,t)\,dt$ : on travaille sur $]0,+\infty[$. Pour tout $t>0$, $|f(x_n,t)|=\frac{e^{-x_n^2t^2}}{\sqrt{t^4+1}}\to0$ : la suite de fonctions continues $t\mapsto f(x_n,t)$ converge simplement vers la fonction nulle sur $]0,+\infty[$ (en $t=0$, $f(x_n,0)=i\,e^{ix_n^2}$ ne tend pas vers 0, d'où le choix de l'intervalle ouvert). De plus $|f(x_n,t)|\le\frac{1}{\sqrt{t^4+1}}$, fonction intégrable sur $]0,+\infty[$ et indépendante de $n$. Par convergence dominée :

$$
\lim_{n\to+\infty}g(x_n)=2\int_0^{+\infty}\lim_{n\to+\infty}f(x_n,t)\,dt=0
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

et $t\mapsto e^{-a_0^2t^2}$ est intégrable sur $\mathbb{R}$. Par ailleurs, pour tout $t$, $x\mapsto f(x,t)$ est de classe $C^1$ ; pour tout $x$, $t\mapsto f(x,t)$ est intégrable sur $\mathbb{R}$ (Q16) et $t\mapsto\frac{\partial f}{\partial x}(x,t)$ est continue. Le théorème de dérivation sous le signe intégral s'applique donc, avec cette domination sur tout segment : $g$ est $C^1$ sur $]-\infty,0[$ et sur $]0,+\infty[$, donc sur $\mathbb{R}^*$, et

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

**Première intégrale.** Le trinôme $t^2-\sqrt2\,t+1=\left(t-\frac{\sqrt2}{2}\right)^2+\frac12$ ne s'annule pas sur $\mathbb{R}$ : $t\mapsto\frac{1}{t^2-\sqrt2\,t+1}$ est continue sur $\mathbb{R}$, équivalente à $\frac{1}{t^2}$ en $\pm\infty$, donc intégrable sur $\mathbb{R}$. Une primitive est $t\mapsto\sqrt2\arctan(\sqrt2\,t-1)$, d'où

$$
\int_{-\infty}^{+\infty}\frac{dt}{t^2-\sqrt2\,t+1}=\left[\sqrt2\arctan(\sqrt2\,t-1)\right]_{-\infty}^{+\infty}=\sqrt2\left(\frac\pi2+\frac\pi2\right)
$$

$$
\boxed{\int_{-\infty}^{+\infty}\frac{dt}{t^2-\sqrt2\,t+1}=\pi\sqrt2}
$$

**Deuxième intégrale.** Le changement de variable $t\mapsto-t$ transforme $t^2+\sqrt2\,t+1$ en $t^2-\sqrt2\,t+1$ :

$$
\boxed{\int_{-\infty}^{+\infty}\frac{dt}{t^2+\sqrt2\,t+1}=\pi\sqrt2}
$$

**Valeur de $g(0)$.** On a $g(0)=\int_{-\infty}^{+\infty}\frac{dt}{t^2-i}$ et on intègre la décomposition admise. Les deux termes en $\frac{2t\mp\sqrt2}{t^2\mp\sqrt2\,t+1}$ ne sont pas intégrables séparément (équivalents à $\frac2t$ en $\pm\infty$) : on les regroupe. Leur différence vaut

$$
\frac{2t-\sqrt2}{t^2-\sqrt2\,t+1}-\frac{2t+\sqrt2}{t^2+\sqrt2\,t+1}=\frac{2\sqrt2\,(t^2-1)}{t^4+1}
$$

fonction continue sur $\mathbb{R}$, dominée par $\frac{1}{t^2}$ en $\pm\infty$, donc intégrable sur $\mathbb{R}$. Une primitive en est $t\mapsto\ln\frac{t^2-\sqrt2\,t+1}{t^2+\sqrt2\,t+1}$, de limite $\ln1=0$ en $+\infty$ comme en $-\infty$ :

$$
\int_{-\infty}^{+\infty}\left(\frac{2t-\sqrt2}{t^2-\sqrt2\,t+1}-\frac{2t+\sqrt2}{t^2+\sqrt2\,t+1}\right)dt=0
$$

Par linéarité (trois fonctions intégrables), avec les deux intégrales précédentes :

$$
g(0)=\frac{1-i}{4}\left(\frac{\sqrt2}{2}\times0+i\,\pi\sqrt2+i\,\pi\sqrt2\right)=\frac{(1-i)\,i\,\pi\sqrt2}{2}
$$

$$
\boxed{g(0)=\frac{(1+i)\,\pi\sqrt2}{2}=\frac{(1+i)\pi}{\sqrt2}}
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

$S(x)=\sum_{n=1}^{+\infty}\frac{e^{inx}}{\sqrt n}$, et $f_n(x)=\frac{e^{inx}}{\sqrt n}$ pour $n\ge1$.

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
Soit $x\in\,]0,2\pi[$. Posons $a_n=\frac{1}{\sqrt n}$ (suite positive décroissante de limite nulle) et $b_n=\sum_{k=1}^{n}e^{ikx}$ avec $b_0=0$. Alors $b_n-b_{n-1}=e^{inx}$ et, d'après Q23,

$$
|b_n|\le\frac{1}{|\sin(x/2)|}=\frac{1}{\sin(x/2)}
$$

car $\sin(x/2)>0$ sur $]0,2\pi[$ : la suite $(b_n)$ est bornée. La question Q22 s'applique à $\sum a_n(b_n-b_{n-1})=\sum\frac{e^{inx}}{\sqrt n}$ :

$$
\boxed{S(x)=\sum_{n=1}^{+\infty}\frac{e^{inx}}{\sqrt n}\text{ est définie pour tout }x\in\,]0,2\pi[}
$$

### Q25
#### Solution
Soient $x\in\,]0,2\pi[$ et $k\ge1$. Puisque $\frac{e^{i(k+1)x}-e^{ikx}}{ix\sqrt k}=\frac{e^{ix}-1}{ix}\cdot\frac{e^{ikx}}{\sqrt k}$, l'inégalité admise s'écrit

$$
\left|\frac{e^{ix}-1}{ix}\cdot\frac{e^{ikx}}{\sqrt k}-\int_k^{k+1}\frac{e^{itx}}{\sqrt t}\,dt\right|\le\frac{1}{4k^{3/2}}
$$

En sommant pour $k=1,\dots,N$ (relation de Chasles pour les intégrales, inégalité triangulaire) :

$$
\left|\frac{e^{ix}-1}{ix}\sum_{k=1}^{N}\frac{e^{ikx}}{\sqrt k}-\int_1^{N+1}\frac{e^{itx}}{\sqrt t}\,dt\right|\le\sum_{k=1}^{N}\frac{1}{4k^{3/2}}\le C
$$

où $C=\frac14\sum_{k=1}^{+\infty}\frac{1}{k^{3/2}}>0$ est la somme d'une série de Riemann convergente ($\frac32>1$), indépendante de $x$ et de $N$. Quand $N\to+\infty$, la somme partielle tend vers $S(x)$ (Q24). L'intégrale $\int_1^{+\infty}\frac{e^{itx}}{\sqrt t}\,dt$ converge : par le changement de variable $t=\frac{u^2}{x}$ (bijection strictement croissante de classe $C^1$ de $[\sqrt x,+\infty[$ sur $[1,+\infty[$, avec $\sqrt t=\frac{u}{\sqrt x}$ et $dt=\frac{2u}{x}\,du$), elle est de même nature que $\frac{2}{\sqrt x}\int_{\sqrt x}^{+\infty}e^{iu^2}\,du$, qui converge d'après Q12. En passant à la limite dans l'inégalité large :

$$
\boxed{\forall x\in\,]0,2\pi[,\quad\left|\frac{e^{ix}-1}{ix}\,S(x)-\int_1^{+\infty}\frac{e^{itx}}{\sqrt t}\,dt\right|\le C\qquad\text{avec }C=\frac14\sum_{k=1}^{+\infty}\frac{1}{k^{3/2}}}
$$

### Q26
#### Solution
Soit $x\in\,]0,2\pi[$. Le changement de variable $t=\frac{u^2}{x}$ de Q25 ($\sqrt t=\frac{u}{\sqrt x}$, $dt=\frac{2u}{x}\,du$, $e^{itx}=e^{iu^2}$) donne

$$
\int_1^{+\infty}\frac{e^{itx}}{\sqrt t}\,dt=\frac{2}{\sqrt x}\int_{\sqrt x}^{+\infty}e^{iu^2}\,du
$$

Donc, en notant $L=\int_0^{+\infty}e^{iu^2}\,du$ (Q12) :

$$
I(x)=2\int_{\sqrt x}^{+\infty}e^{iu^2}\,du=2\left(L-H(\sqrt x)\right)
$$

Or $H$ est continue en 0 et $H(0)=0$, donc $H(\sqrt x)\to0$ quand $x\to0^+$. Avec la valeur de $L$ obtenue en Q21 :

$$
\boxed{\lim_{x\to0^+}I(x)=2\int_0^{+\infty}e^{iu^2}\,du=\frac{(1+i)\sqrt{2\pi}}{2}=(1+i)\sqrt{\frac{\pi}{2}}}
$$

### Q27
#### Solution
D'abord, $e^{ix}=1+ix+o(x)$ quand $x\to0$, donc

$$
\frac{e^{ix}-1}{ix}\xrightarrow[x\to0^+]{}1
$$

Notons $\ell=(1+i)\sqrt{\frac{\pi}{2}}\neq0$ la limite de Q26. Comme $\int_1^{+\infty}\frac{e^{itx}}{\sqrt t}\,dt=\frac{I(x)}{\sqrt x}$, l'inégalité de Q25 multipliée par $\sqrt x$ donne

$$
\left|\frac{e^{ix}-1}{ix}\,\sqrt x\,S(x)-I(x)\right|\le C\sqrt x\xrightarrow[x\to0^+]{}0
$$

Donc $\frac{e^{ix}-1}{ix}\,\sqrt x\,S(x)\to\ell$, puis $\sqrt x\,S(x)\to\ell$ puisque $\frac{e^{ix}-1}{ix}\to1$. Comme $\ell\neq0$ :

$$
\boxed{S(x)\underset{x\to0^+}{\sim}\frac{\ell}{\sqrt x}=(1+i)\sqrt{\frac{\pi}{2x}}}
$$

## Bilan

- **Exercice** : fonction génératrice de la loi géométrique $G_X(z)=\frac{pz}{1-(1-p)z}$, $\mathbb{E}(X)=\frac1p$ ; un essai au hasard : $p=10^{-4}$ ; tirage sans remise → loi uniforme sur $\{1,\dots,10^4\}$, $\mathbb{E}(X)=\frac{10001}{2}$ ; tirage avec remise → loi géométrique de paramètre $10^{-4}$, $\mathbb{E}(X)=10^4$ ; scripts Python de simulation et de cryptage (`(c+5)%10`).
- **Partie I** : $H\in C^\infty(\mathbb{R})$, $H'(x)=e^{ix^2}$, $H$ impaire ; $H(x)=\sum_{n\ge0}\frac{i^n x^{2n+1}}{n!(2n+1)}$ sur $\mathbb{R}$ ; pour $x>0$, $H(x)=\frac12\int_0^{x^2}\frac{e^{iu}}{\sqrt u}\,du$ ; IPP sur $[2\pi,x^2]$ → terme de bord en $\frac{1}{2x}$ et reste $\int\frac{e^{iu}}{u^{3/2}}\,du$ absolument convergent → convergence de $\int_0^{+\infty}e^{it^2}\,dt$ ; méthode des rectangles en Python (`I(f,a,b,n)`, `H(x,n)`).
- **Partie II** : $g$ définie, continue, paire sur $\mathbb{R}$, de limite nulle en $\pm\infty$ (convergence dominée) ; $g\in C^1(\mathbb{R}^*)$ et $g'(x)=-2\sqrt\pi e^{ix^2}$ pour $x>0$ ; $g(0)=\frac{(1+i)\pi}{\sqrt2}$ ; d'où $g(x)=\frac{(1+i)\pi}{\sqrt2}-2\sqrt\pi H(x)$ et les valeurs de Fresnel $\int_0^{+\infty}e^{it^2}\,dt=\frac{(1+i)\sqrt{2\pi}}{4}$, $\int_0^{+\infty}\cos t^2\,dt=\int_0^{+\infty}\sin t^2\,dt=\frac{\sqrt{2\pi}}{4}$.
- **Partie III** : transformation d'Abel (Q22) + somme géométrique bornée (Q23) → convergence de $S(x)=\sum\frac{e^{inx}}{\sqrt n}$ sur $]0,2\pi[$ ; comparaison terme à terme série/intégrale (Q25, constante $C=\frac14\sum\frac{1}{k^{3/2}}$) ; $I(x)=2\int_{\sqrt x}^{+\infty}e^{iu^2}\,du\to(1+i)\sqrt{\frac{\pi}{2}}$ et $S(x)\sim(1+i)\sqrt{\frac{\pi}{2x}}$ en $0^+$.
- **Source** : énoncé officiel (PDF), formules relues sur l'original ; aucune figure dans l'énoncé.
