# CCINP PSI — Maths 2023 · Corrigé guidé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

**Rédaction** · mistral-large-4 High · vitesse non renseignée

## Présentation du sujet

Épreuve de Mathématiques du concours CCINP, filière PSI, session 2023 (épreuve PSI1M, durée 4 h, **calculatrices interdites**). Le sujet comporte un exercice et deux problèmes indépendants, soit **35 questions** :

- **Exercice — Fonction de Bessel (Q1–Q8)** : intégrale à paramètre $f(x)=\int_0^\pi\cos(x\sin t)\,dt$, classe $C^2$, équation différentielle $xy''+y'+xy=0$, développement en série entière par interversion série-intégrale, unicité, puis calcul des intégrales de Wallis $W_n$. Notions : théorèmes sur les intégrales à paramètre, séries entières, unicité des coefficients.
- **Problème 1 — Marche aléatoire sur $\mathbb{Z}$ (Q9–Q17)** : trois parties. Partie I : série entière de $(1+x)^\alpha$ et de $(1-x)^{-1/2}$. Partie II : probabilité de retour $u_n=\mathbb{P}(S_n=0)$ via la loi binomiale, équivalent de Stirling. Partie III : nombre de passages par l'origine $T_n$, espérance et limite selon que $p=\frac12$ ou non (identité sur les coefficients centraux). Notions : lois usuelles, indépendance, espérance, Stirling.
- **Problème 2 — Puissances de matrices (Q18–Q35)** : trois parties. Partie I : spectre, diagonalisation et puissances de $M(a,b)$ (division euclidienne de $X^k$ par un annulateur scindé à racines simples). Partie II : limite de $T^k$ pour une matrice triangulaire à valeurs propres de module $<1$ (récurrence sur les colonnes), puis cas général par triangularisation. Partie III : convergence de la méthode de Gauss-Seidel pour une matrice à diagonale strictement dominante (rayon spectral de $B=M^{-1}F$ strictement inférieur à 1). Notions : réduction, polynômes annulateurs, Cayley-Hamilton, normes matricielles.

**Difficulté et gestion du temps** : 4 h pour 35 questions, soit environ 6–7 minutes par question en moyenne. L'exercice et la Partie I du problème 1 sont rapides et rapportent des points sûrs ; le cœur du temps doit aller au problème 2 (Q22–Q29 surtout, où la rédaction de la récurrence sur les colonnes demande du soin) et à Q33–Q35. **Questions abordables à ne pas laisser passer** : Q1–Q2, Q9–Q12, Q14–Q15, Q18–Q22, Q30–Q31, Q35 (la conclusion). **Piège de rédaction** : ne jamais diviser par $x$ dans l'équation (E) avant d'avoir traité $x=0$ (Q4 se traite sans division, par l'astuce de Q3).

## Exercice — Fonction de Bessel

Cette partie enchaîne l'étude d'une intégrale à paramètre (Q1–Q2), une astuce d'intégration d'une dérivée partielle (Q3–Q4), puis l'identification de $f$ comme solution développable en série entière d'une ED linéaire (Q5–Q7), ce qui livre les intégrales de Wallis (Q8). **Rappel de cours** : si $g(x,t)$ est $C^1$ en $x$ avec $\left|\frac{\partial g}{\partial x}\right|\le\varphi(t)$ intégrable sur $[a,b]$, alors $x\mapsto\int_a^b g(x,t)\,dt$ est dérivable et on dérive sous le signe somme ; pour intervertir série et intégrale, la convergence normale de la série de fonctions sur le segment suffit ; une série entière nulle a tous ses coefficients nuls.

### Q1
> [!INDICATION]
> Pour $x$ fixé, que dire de la fonction $t\mapsto\cos(x\sin t)$ sur $[0,\pi]$ ?

#### Solution
Pour tout $x\in\mathbb{R}$ fixé, $t\mapsto\cos(x\sin t)$ est continue sur le segment $[0,\pi]$ (composée de fonctions continues), donc intégrable : l'intégrale $\int_0^\pi\cos(x\sin t)\,dt$ est bien définie et finie.

$$\boxed{f \text{ est bien définie sur } \mathbb{R}}$$

### Q2
> [!INDICATION]
> Appliquer le théorème de dérivation sous le signe somme à $g(x,t)=\cos(x\sin t)$ : quelles dérivées partielles en $x$ faut-il dominer, et par quoi ?

> [!INDICATION]
> $|\sin|\le 1$ et $|\cos|\le 1$ donnent une domination par la constante 1, intégrable sur $[0,\pi]$. Deux applications du théorème donnent $C^2$.

#### Solution
$g$ est de classe $C^2$ sur $\mathbb{R}\times[0,\pi]$, avec :

$$\frac{\partial g}{\partial x}(x,t)=-\sin t\,\sin(x\sin t)$$

$$\frac{\partial^2 g}{\partial x^2}(x,t)=-\sin^2 t\,\cos(x\sin t)$$

Ces dérivées partielles sont majorées en valeur absolue par la constante $1$, intégrable sur $[0,\pi]$. Par deux applications du théorème de dérivation sous le signe somme, $f$ est de classe $C^2$ sur $\mathbb{R}$ et :

$$f'(x)=-\int_0^\pi \sin t\,\sin(x\sin t)\,dt$$

$$f''(x)=-\int_0^\pi \sin^2 t\,\cos(x\sin t)\,dt$$

> [!METHODE]
> Pour dériver une intégrale à paramètre : vérifier la régularité de l'intégrande, dominer chaque dérivée partielle par une fonction intégrable indépendante de $x$, conclure.

### Q3
> [!INDICATION]
> $h$ est un produit de fonctions $C^\infty$ de $(x,t)$ : les dérivées partielles en $t$ existent partout. Dériver $\cos t$ et $\sin(x\sin t)$ (composition avec $t\mapsto x\sin t$, de dérivée $x\cos t$).

#### Solution
$h(x,t)=\cos t\,\sin(x\sin t)$ est de classe $C^2$ sur $\mathbb{R}^2$, donc $\frac{\partial h}{\partial t}$ et $\frac{\partial^2 h}{\partial t^2}$ existent en tout point. Par dérivation :

$$\frac{\partial h}{\partial t}(x,t)=-\sin t\,\sin(x\sin t)+x\cos^2 t\,\cos(x\sin t)$$

$$\frac{\partial^2 h}{\partial t^2}(x,t)=-\cos t\,\sin(x\sin t)-3x\sin t\cos t\,\cos(x\sin t)-x^2\cos^3 t\,\sin(x\sin t)$$

### Q4
> [!INDICATION]
> Former $x f''+f'+x f$ avec les expressions de Q2 : le terme en $x\cos(x\sin t)$ se combine avec $-x\sin^2 t\cos(x\sin t)$ en $-x\cos^2 t\cos(x\sin t)$.

> [!INDICATION]
> Reconnaître $-\frac{\partial h}{\partial t}(x,t)$ (Q3) dans l'intégrande, intégrer en $t$ : il reste $h(x,\pi)-h(x,0)$, nul car $\sin 0=\sin\pi=0$. Ne jamais diviser par $x$ : la méthode marche aussi en $x=0$.

#### Solution
Pour tout $x\in\mathbb{R}$, d'après Q2 et Q3, en remarquant que $1-\sin^2 t=\cos^2 t$ :

$$\begin{aligned}
x f''(x)+f'(x)+x f(x)&=\int_0^\pi\Big[-x\cos^2 t\cos(x\sin t)-\sin t\sin(x\sin t)\Big]dt\\
&=-\int_0^\pi \frac{\partial h}{\partial t}(x,t)\,dt\\
&=-\big[h(x,\pi)-h(x,0)\big]\\
&=0
\end{aligned}$$

car $h(x,0)=h(x,\pi)=0$. Ainsi :

$$\boxed{x f''(x)+f'(x)+x f(x)=0 \quad\text{pour tout } x\in\mathbb{R}}$$

$f$ est solution de (E) sur $\mathbb{R}$.

> [!METHODE]
> Astuce classique : pour obtenir une ED sur une intégrale à paramètre, chercher une dérivée partielle en la variable d'intégration dont l'intégrale se calcule par le théorème fondamental (ici $\partial_t h$).

### Q5
> [!INDICATION]
> Sur $]-R;R[$, dériver la série terme à terme deux fois, injecter dans (E), et utiliser l'unicité du développement en série entière d'une fonction nulle.

> [!INDICATION]
> Attention aux indices : $xy''$ décale les puissances. Le coefficient de $x^n$ fait intervenir $a_{n+1}$ et $a_{n-1}$.

#### Solution
Soit $y(x)=\sum_{n\ge0}a_n x^n$ de rayon $R>0$ solution de (E). Sur $]-R;R[$ :

$$y'(x)=\sum_{n\ge 0}(n+1)a_{n+1}x^n$$

$$y''(x)=\sum_{n\ge 0}(n+2)(n+1)a_{n+2}x^n$$

En injectant dans (E) et en regroupant par puissances de $x$ : le coefficient de $x^0$ donne $a_1=0$ ; pour $n\ge1$, celui de $x^n$ donne $(n+1)n\,a_{n+1}+(n+1)a_{n+1}+a_{n-1}=0$, soit $(n+1)^2a_{n+1}+a_{n-1}=0$. En posant $m=n+1\ge2$, on obtient $a_1=0$ et, pour tout $m\ge2$ :

$$\boxed{a_1=0}$$

$$\boxed{a_m=-\frac{a_{m-2}}{m^2}}$$

> [!PIEGE]
> L'erreur fréquente est d'écrire $na_n$ au lieu de $(n+1)^2 a_{n+1}$ : refaire le changement d'indice au brouillon.

### Q6
> [!INDICATION]
> Développer $\cos(x\sin t)$ en série entière en la variable $x\sin t$, puis justifier l'interversion série-intégrale par convergence normale sur $[0,\pi]$ (uniforme sur tout $[-r,r]$).

#### Solution
Pour tout $u\in\mathbb{R}$, $\cos u=\sum_{n\ge0}\frac{(-1)^n}{(2n)!}u^{2n}$, donc :

$$\cos(x\sin t)=\sum_{n\ge 0}\frac{(-1)^n x^{2n}}{(2n)!}\sin^{2n} t$$

Pour $x\in[-r,r]$, le terme général est majoré en valeur absolue par $\frac{r^{2n}}{(2n)!}$, terme général d'une série convergente : convergence normale sur $[0,\pi]$, uniforme en $x\in[-r,r]$, pour tout $r>0$. Par le théorème d'interversion série-intégrale :

$$\boxed{f(x)=\sum_{n\ge 0}\frac{(-1)^n W_n}{(2n)!}\,x^{2n}}$$

Les coefficients impairs sont nuls : $f$ est développable en série entière au voisinage de 0, avec $a_{2n}=\frac{(-1)^n W_n}{(2n)!}$.

### Q7
> [!INDICATION]
> Toute solution développable en série entière de (E) a ses coefficients fixés par $a_0$ (Q5). Comparer avec la série de $f$ (Q6) : son coefficient $a_0$ vaut $W_0=\pi=f(0)$.

> [!INDICATION]
> Pour conclure sur $\mathbb{R}$ tout entier : $f-g$ s'annule au voisinage de 0 ; hors de 0, (E) s'écrit $y''=-y'/x-y$ et le théorème de Cauchy-Lipschitz propage l'unicité de chaque côté de 0.

#### Solution
$f$ est solution de (E) (Q4) et $f(0)=\int_0^\pi dt=\pi$. Soit $g$ solution de (E) développable en série entière au voisinage de 0, avec $g(0)=\pi$. Par Q5, les coefficients de $g$ sont entièrement déterminés par $a_0=g(0)=\pi$ via $a_1=0$ et $a_m=-a_{m-2}/m^2$. Le coefficient $a_0$ de la série de $f$ (Q6) vaut $W_0=\pi$. Les deux séries ont donc les mêmes coefficients : $f=g$ au voisinage de 0. Sur $]\varepsilon;+\infty[$ (resp. $]-\infty;-\varepsilon[$), (E) s'écrit $y''=-\frac{y'}{x}-y$ : équation linéaire du second ordre à coefficients continus, le théorème de Cauchy-Lipschitz assure l'unicité de la solution connaissant $y(\varepsilon),y'(\varepsilon)$ (resp. en $-\varepsilon$) ; comme $f-g$ et sa dérivée s'annulent en $\pm\varepsilon$, $f=g$ sur $\mathbb{R}$.

$$\boxed{f \text{ est l'unique solution développable en série entière de (E) vérifiant } f(0)=\pi}$$

### Q8
> [!INDICATION]
> Appliquer la récurrence de Q5 aux coefficients de la série de Q6, avec $a_0=\pi$ : montrer $a_{2n}=\frac{(-1)^n\pi}{4^n(n!)^2}$, puis identifier avec $\frac{(-1)^n W_n}{(2n)!}$.

#### Solution
Par récurrence immédiate sur $n$ : $a_{2n+1}=0$ et $a_{2n}=-\frac{a_{2n-2}}{(2n)^2}$ donne $a_{2n}=\frac{(-1)^n\pi}{\prod_{k=1}^n(2k)^2}=\frac{(-1)^n\pi}{4^n(n!)^2}$. En identifiant avec Q6 :

$$\frac{(-1)^n W_n}{(2n)!}=\frac{(-1)^n\pi}{4^n(n!)^2}$$

Pour tout $n\in\mathbb{N}$ :

$$\boxed{W_n=\frac{\pi(2n)!}{4^n(n!)^2}}$$

$$\boxed{W_n=\frac{\pi}{4^n}\binom{2n}{n}}$$

> [!METHODE]
> C'est la formule classique des intégrales de Wallis ; on la retrouve ici comme « coefficient de Fourier » de la fonction de Bessel $J_0$. Vérification : $W_0=\pi$ et $W_1=\int_0^\pi\sin^2 t\,dt=\frac\pi2$, conformes à la formule.

## Problème 1 — Marche aléatoire sur ℤ · Partie I — Un développement en série entière

Cette partie prépare les outils de la Partie III : la série entière de $(1+x)^\alpha$ (Q9) puis celle de $(1-x)^{-1/2}$ (Q10), qui servira à sommer les probabilités de retour. **Rappel de cours** : pour $\alpha\in\mathbb{R}\setminus\mathbb{N}$, $(1+x)^\alpha=\sum_n\binom{\alpha}{n}x^n$ avec $\binom{\alpha}{n}=\frac{\alpha(\alpha-1)\cdots(\alpha-n+1)}{n!}$, rayon 1 ; les coefficients centraux vérifient $\binom{2n}{n}\sim\frac{4^n}{\sqrt{\pi n}}$ (Stirling).

### Q9
> [!INDICATION]
> C'est le développement en série entière usuel de $(1+x)^\alpha$ (formule du binôme généralisée). Rayon : règle de d'Alembert sur $\left|\frac{a_{n+1}}{a_n}\right|=\left|\frac{\alpha-n}{n+1}\right|$ ; il vaut 1 car $\alpha\notin\mathbb{N}$ (aucun coefficient nul).

#### Solution
Pour $\alpha\in\mathbb{R}\setminus\mathbb{N}$ :

$$(1+x)^\alpha=\sum_{n\ge 0}\binom{\alpha}{n}x^n$$

avec $\binom{\alpha}{n}=\frac{\alpha(\alpha-1)\cdots(\alpha-n+1)}{n!}$. Le rayon de convergence vaut $R=1$ : les coefficients sont tous non nuls et $\left|\frac{a_{n+1}}{a_n}\right|=\left|\frac{\alpha-n}{n+1}\right|\to 1$.

### Q10
> [!INDICATION]
> Appliquer Q9 avec $\alpha=-\frac12$ et $x$ remplacé par $-x$. Il reste à réécrire $\binom{-1/2}{n}(-1)^n$ sous la forme $\frac{1}{2^{2n}}\binom{2n}{n}$ : faire apparaître le produit des impairs $1\cdot3\cdots(2n-1)$ et le compléter en $(2n)!$.

#### Solution
Avec $\alpha=-\frac12$, pour $x\in\,]-1;1[$ :

$$\frac{1}{\sqrt{1-x}}=(1-x)^{-1/2}$$

$$(1-x)^{-1/2}=\sum_{n\ge 0}\binom{-1/2}{n}(-x)^n$$

Or $\binom{-1/2}{n}(-1)^n=\frac{1\cdot3\cdots(2n-1)}{2^n n!}$, et en complétant par les entiers pairs $1\cdot3\cdots(2n-1)=\frac{(2n)!}{2^n n!}$, donc :

$$\binom{-1/2}{n}(-1)^n=\frac{1}{2^{2n}}\binom{2n}{n}$$

d'où :

$$\boxed{\frac{1}{\sqrt{1-x}}=\sum_{n\ge 0}\frac{1}{2^{2n}}\binom{2n}{n}x^n}$$

## Problème 1 — Marche aléatoire sur ℤ · Partie II — Probabilité de retour à l'origine

On relie la position $S_n$ à une loi binomiale (Q11), ce qui donne $u_n$ (Q12), puis un équivalent par Stirling (Q13). **Rappel de cours** : somme de $n$ variables de Bernoulli indépendantes de même paramètre $p$ = loi binomiale $\mathcal{B}(n,p)$ ; $\mathbb{P}(\mathcal{B}(n,p)=k)=\binom nk p^k(1-p)^{n-k}$ ; Stirling : $n!\sim\sqrt{2\pi n}(n/e)^n$.

### Q11
> [!INDICATION]
> Quelles valeurs prend $\frac{X_t+1}{2}$, avec quelles probabilités ? C'est une Bernoulli. Conclure par l'indépendance et la définition de la binomiale.

#### Solution
$\frac{X_t+1}{2}$ vaut $1$ si $X_t=1$ (probabilité $p$) et $0$ si $X_t=-1$ (probabilité $1-p$) : c'est une variable de Bernoulli $\mathcal{B}(p)$. Les $(X_t)$ étant indépendantes, les $\frac{X_t+1}{2}$ le sont aussi, donc leur somme suit $\mathcal{B}(n,p)$ :

$$\frac{S_n+n}{2}=\sum_{t=1}^n\frac{X_t+1}{2}$$

qui suit la loi $\mathcal{B}(n,p)$.

### Q12
> [!INDICATION]
> $S_n=0$ équivaut à $\frac{S_n+n}{2}=\frac n2$ : penser d'abord à la parité de $n$. Si $n=2m$, appliquer la formule de la loi binomiale en $k=m$.

#### Solution
$S_n=0$ équivaut à $\frac{S_n+n}{2}=\frac n2$, ce qui impose $n$ pair. Si $n=2m$ :

$$u_{2m}=\mathbb{P}\big(\mathcal{B}(2m,p)=m\big)$$

$$u_{2m}=\binom{2m}{m}\big(p(1-p)\big)^m$$

$$\boxed{u_n=\begin{cases}\displaystyle\binom{n}{n/2}\big(p(1-p)\big)^{n/2} & \text{si } n \text{ est pair}\\ 0 & \text{sinon}\end{cases}}$$

### Q13
> [!INDICATION]
> Appliquer Stirling à $\binom{2n}{n}=\frac{(2n)!}{(n!)^2}$ pour obtenir $\binom{2n}{n}\sim\frac{4^n}{\sqrt{\pi n}}$, puis discuter selon que $4p(1-p)$ vaut 1 ou est $<1$ (égalité ssi $p=\frac12$).

#### Solution
Par Stirling :

$$\binom{2n}{n}\sim\frac{4^n}{\sqrt{\pi n}}$$

On en déduit :

$$u_{2n}=\binom{2n}{n}\big(p(1-p)\big)^n$$

puis, par Stirling :

$$u_{2n}\sim\frac{\big(4p(1-p)\big)^n}{\sqrt{\pi n}}$$

- Si $p\neq\frac12$ : $4p(1-p)=1-(2p-1)^2<1$, donc $u_{2n}\to0$ (décroissance géométrique).
- Si $p=\frac12$ : $u_{2n}\sim\frac{1}{\sqrt{\pi n}}\to0$.

Dans tous les cas :

$$\boxed{\lim_{n\to+\infty}u_{2n}=0}$$

Interprétation : la probabilité d'être de retour à l'origine à l'instant $2n$ tend vers 0 ; la particule s'éloigne en probabilité (dérive si $p\neq\frac12$, dispersion en $\sqrt n$ si $p=\frac12$).

## Problème 1 — Marche aléatoire sur ℤ · Partie III — Nombre de passages par l'origine

Dernière partie : on compte les passages par l'origine aux instants pairs (Q14–Q15), et on somme grâce à Q10 si $p\neq\frac12$ (Q16), ou par une identité exacte sur les coefficients centraux si $p=\frac12$ (Q17). **Rappel de cours** : linéarité de l'espérance (pas besoin d'indépendance) ; $\sum_{j=0}^n\binom{2j}{j}x^j$ se somme en $\frac{1}{\sqrt{1-4x}}$ pour $|x|<\frac14$ d'après Q10.

### Q14
> [!INDICATION]
> Relire la définition : $O_{2j}$ vaut 1 exactement quand la particule est à l'origine à l'instant $2j$. Que compte la somme $T_n$ ?

#### Solution
$T_n=\sum_{j=0}^n O_{2j}$ compte le **nombre de passages de la particule par l'origine aux instants pairs** $0,2,4,\ldots,2n$ (l'instant initial $t=0$ est inclus, car $S_0=0$ donc $O_0=1$).

### Q15
> [!INDICATION]
> $O_{2j}$ est une Bernoulli : son espérance est $\mathbb{P}(S_{2j}=0)=u_{2j}$. Sommer par linéarité de l'espérance et utiliser Q12.

#### Solution
$O_{2j}\sim\mathcal{B}(u_{2j})$ avec $u_{2j}=\binom{2j}{j}(p(1-p))^j$ (et $u_0=1$). Par linéarité de l'espérance :

$$\mathbb{E}(T_n)=\sum_{j=0}^n u_{2j}$$

avec $u_{2j}=\binom{2j}{j}\big(p(1-p)\big)^j$, soit :

$$\mathbb{E}(T_n)=\sum_{j=0}^n\binom{2j}{j}\big(p(1-p)\big)^j$$

### Q16
> [!INDICATION]
> Poser $x=4p(1-p)$ ; si $p\neq\frac12$, alors $x\in\,]0;1[$ et $\binom{2j}{j}(p(1-p))^j=\frac{1}{2^{2j}}\binom{2j}{j}x^j$. Sommer avec Q10 et simplifier $1-4p(1-p)=(2p-1)^2$.

#### Solution
Si $p\neq\frac12$, $x=4p(1-p)\in\,]0;1[$ et d'après Q10 :

$$\sum_{j\ge0}\frac{1}{2^{2j}}\binom{2j}{j}x^j=\frac{1}{\sqrt{1-x}}$$

Or $1-x=1-4p(1-p)=(2p-1)^2$, donc :

Donc :

$$\boxed{\lim_{n\to+\infty}\mathbb{E}(T_n)=\frac{1}{|2p-1|}}$$

Interprétation : le nombre espéré de passages par l'origine est fini — la marche est **transiente**.

### Q17
> [!INDICATION]
> Pour $p=\frac12$, $x=1$ est exclu de Q10 : il faut une identité finie. Poser $E_n=\sum_{j=0}^n\frac{1}{4^j}\binom{2j}{j}$ et montrer par récurrence $E_n=\frac{2n+1}{4^n}\binom{2n}{n}$, en utilisant $\binom{2n+2}{n+1}=\frac{2(2n+1)}{n+1}\binom{2n}{n}$.

> [!INDICATION]
> Pour la limite, appliquer Stirling à $\frac{2n+1}{4^n}\binom{2n}{n}$.

#### Solution
Pour $p=\frac12$, montrons par récurrence que, pour tout $n\in\mathbb{N}$ :

$$\mathbb{E}(T_n)=\frac{2n+1}{2^{2n}}\binom{2n}{n}$$

- Initialisation ($n=0$) : $\mathbb{E}(T_0)=u_0=1$. ✓
- Hérédité : avec $\binom{2n+2}{n+1}=\frac{2(2n+1)}{n+1}\binom{2n}{n}$,

$$\begin{aligned}
\mathbb{E}(T_{n+1})&=\mathbb{E}(T_n)+\frac{1}{2^{2n+2}}\binom{2n+2}{n+1}\\
&=\frac{2n+1}{2^{2n}}\binom{2n}{n}+\frac{2n+1}{2^{2n+1}(n+1)}\binom{2n}{n}\\
&=\frac{2n+1}{2^{2n}}\binom{2n}{n}\left(1+\frac{1}{2(n+1)}\right)\\
&=\frac{2n+3}{2^{2n+2}}\binom{2n+2}{n+1}
\end{aligned}$$

ce qui est la formule au rang $n+1$. ✓ Par Stirling, $\frac{2n+1}{2^{2n}}\binom{2n}{n}\sim\frac{2n+1}{\sqrt{\pi n}}\to+\infty$, donc :

$$\boxed{\lim_{n\to+\infty}\mathbb{E}(T_n)=+\infty}$$

Interprétation : pour la marche symétrique, le nombre espéré de retours à l'origine est infini — la marche est **récurrente**.

> [!METHODE]
> Transience/récurrence en marche aléatoire : comparer $\sum_n u_n$ à une série convergente ou divergente ; ici Q10 fournit la somme quand $4p(1-p)<1$, et l'identité exacte de Q17 règle le cas limite $p=\frac12$.

## Problème 2 — Puissances de matrices et limites de suites de matrices · Partie I — Diagonalisation et puissances d'une matrice particulière

$M(a,b)$ a $b$ sur la diagonale et $a$ ailleurs. **Rappel de cours** : une matrice réelle symétrique est diagonalisable (théorème spectral) ; si $Q$ est scindé à racines simples et annule $M$, alors $M$ est diagonalisable et $M^k$ s'exprime sur la base $(I,M)$ par division euclidienne de $X^k$ par $Q$ ; Cayley-Hamilton : le polynôme caractéristique annule la matrice.

### Q18
> [!INDICATION]
> Si $(a,b)\in\mathbb{R}^2$, quelle propriété structurelle a $M(a,b)$ ? Quel théorème de réduction s'applique ?

#### Solution
Si $(a,b)\in\mathbb{R}^2$, $M(a,b)$ est réelle symétrique ; le théorème spectral assure qu'elle est diagonalisable dans une base orthonormée de $\mathbb{R}^n$.

$$\boxed{(a,b)\in\mathbb{R}^2 \Rightarrow M(a,b) \text{ diagonalisable}}$$

### Q19
> [!INDICATION]
> Calculer $M(a,b)V$ ligne par ligne : chaque ligne contient combien de $b$ et de $a$ ?

#### Solution
$$V=\begin{pmatrix}1\\1\\\vdots\\1\end{pmatrix}\in M_{n,1}(\mathbb{C})$$

Chaque ligne de $M(a,b)$ contient un $b$ et $n-1$ coefficients $a$, donc chaque composante de $M(a,b)V$ vaut $b+(n-1)a$ :

$$M(a,b)V=\big(b+(n-1)a\big)V$$

$$\boxed{V \text{ vecteur propre de } M(a,b) \text{ pour } b+(n-1)a}$$

### Q20
> [!INDICATION]
> Écrire $M(1,0)=J-I_n$ avec $J$ la matrice de tous les 1. Que vaut $JW$ selon que la somme des composantes de $W$ est nulle ou non ? Quelles sont les droites/hyperplans stables ?

#### Solution
$M(1,0)=J-I_n$. On a $JV=nV$. Si $W\in V^\perp$ (somme des composantes nulle), $JW=0$, donc $M(1,0)W=-W$. $\mathbb{C}V$ et $V^\perp$ (dimension $n-1$) sont supplémentaires et stables : les valeurs propres sont $n-1$ (simple) et $-1$ (multiplicité $n-1$), d'où :

$$\boxed{P_{1,0}(X)=(X-(n-1))(X+1)^{n-1}}$$

### Q21
> [!INDICATION]
> $M(a,b)=bI_n+aM(1,0)$ : exprimer $\det(XI_n-M(a,b))$ en fonction de $P_{1,0}$ évalué en $\frac{X-b}{a}$ (penser à la factorisation $a^n$ hors du déterminant).

#### Solution
Pour $a\neq0$ :

$$\begin{aligned}
P_{a,b}(X)&=\det\big(XI_n-M(a,b)\big)\\
&=\det\big((X-b)I_n-aM(1,0)\big)\\
&=a^nP_{1,0}\!\left(\frac{X-b}{a}\right)
\end{aligned}$$

Les valeurs propres de $M(a,b)$ se lisent sur $P_{1,0}$. Ce sont :

$$\boxed{b+(n-1)a \text{ : valeur propre simple}}$$

$$\boxed{b-a \text{ : valeur propre de multiplicité } n-1}$$

### Q22
> [!INDICATION]
> $P_{a,b}$ est multiple de $Q_{a,b}$ : écrire la factorisation. Cayley-Hamilton donne $P_{a,b}(M)=0$, donc $Q_{a,b}(M)=0$. Pour la diagonalisation : un polynôme annulateur scindé à racines simples suffit — distinguer $a\neq0$ (racines distinctes car $na\neq0$) et $a=0$.

#### Solution
$P_{a,b}(X)=(X-(b+(n-1)a))(X-(b-a))^{n-1}=Q_{a,b}(X)(X-(b-a))^{n-2}$, donc par Cayley-Hamilton $Q_{a,b}(M(a,b))=0$ : $Q_{a,b}$ est annulateur de $M(a,b)$.

- Si $a\neq0$ : $Q_{a,b}$ est scindé à racines simples ($b-a\neq b+(n-1)a$ car $na\neq0$) et annule $M(a,b)$ : $M(a,b)$ est diagonalisable.
- Si $a=0$ : $M(0,b)=bI_n$ est déjà diagonale.

$$\boxed{M(a,b) \text{ diagonalisable pour tout } (a,b)\in\mathbb{C}^2}$$

> [!METHODE]
> « Polynôme annulateur scindé à racines simples » est le critère standard de diagonalisation ; ne pas confondre avec le polynôme caractéristique (les multiplicités y comptent).

### Q23
> [!INDICATION]
> Diviser $X^k$ par $Q_{a,b}$ (degré 2) : le reste est $\alpha X+\beta$. Évaluer l'égalité en les deux racines $\lambda_1=b-a$, $\lambda_2=b+(n-1)a$ pour trouver $\alpha,\beta$ (système de Cramer, déterminant $\lambda_2-\lambda_1=na$). Conclure par Cayley-Hamilton.

#### Solution
Soient $\lambda_1=b-a$, $\lambda_2=b+(n-1)a$, distinctes. $X^k=Q_{a,b}(X)S(X)+\alpha X+\beta$. En $\lambda_1,\lambda_2$ :

$$\lambda_1^k=\alpha\lambda_1+\beta$$

$$\lambda_2^k=\alpha\lambda_2+\beta$$

$$\alpha=\frac{\lambda_2^k-\lambda_1^k}{na}$$

$$\beta=\frac{\lambda_2\lambda_1^k-\lambda_1\lambda_2^k}{na}$$

Comme $Q_{a,b}(M(a,b))=0$ (Q22) :

$$\boxed{M(a,b)^k=\alpha\,M(a,b)+\beta\,I_n}$$

### Q24
> [!INDICATION]
> Si les deux racines sont de module $<1$, que deviennent $\lambda_1^k,\lambda_2^k$, donc $\alpha_k,\beta_k$ ? Conclure par l'inégalité triangulaire sur $\|\alpha_k M+\beta_k I\|$.

#### Solution
Si $|b-a|<1$ et $|b+(n-1)a|<1$, alors $\lambda_1^k\to0$ et $\lambda_2^k\to0$, donc $\alpha_k,\beta_k\to0$. Pour toute norme matricielle :

$$\begin{aligned}
\|M(a,b)^k\|&=\|\alpha_k M(a,b)+\beta_k I_n\|\\
&\le |\alpha_k|\,\|M(a,b)\|+|\beta_k|\,\|I_n\|\\
&\xrightarrow[k\to+\infty]{}0
\end{aligned}$$

$$\boxed{\lim_{k\to+\infty}M(a,b)^k=0}$$

## Problème 2 — Puissances de matrices et limites de suites de matrices · Partie II — Limite des puissances d'une matrice

Objectif : si toutes les valeurs propres de $u$ sont de module $<1$, alors $A^k\to0$. On le montre d'abord pour $A=T$ triangulaire supérieure (Q25–Q28), par récurrence sur les colonnes, puis en général par triangularisation (Q29). **Rappel de cours** : la $j$-ième colonne de la matrice de $u^k$ dans la base canonique est $u^k(e_j)$ ; sur $\mathbb{C}$ toute matrice est triangularisable, et la diagonale de la triangulaire est le spectre.

### Q25
> [!INDICATION]
> Quelle est la première colonne de $T$ ? En déduire $u(e_1)$, puis $u^k(e_1)=\lambda_1^k e_1$, et conclure avec $|\lambda_1|<1$.

#### Solution
La première colonne de $T$ est $(\lambda_1,0,\ldots,0)^T$, donc $u(e_1)=\lambda_1e_1$ et $u^k(e_1)=\lambda_1^k e_1$. Comme $|\lambda_1|<1$ :

$$\begin{aligned}
\|u^k(e_1)\|&=|\lambda_1|^k\|e_1\|\\
&\xrightarrow[k\to+\infty]{}0
\end{aligned}$$

D'où $\lim_{k\to+\infty}u^k(e_1)=0$.

### Q26
> [!INDICATION]
> La colonne $i+1$ de $T$ n'a que des zéros sous la diagonale : écrire $u(e_{i+1})=\lambda_{i+1}e_{i+1}+x$ avec $x\in\mathrm{Vect}(e_1,\ldots,e_i)$. Itérer cette relation (récurrence sur $k$) pour faire apparaître la somme télescopique.

#### Solution
Il existe $x\in\mathrm{Vect}(e_j)_{j\le i}$ tel que $u(e_{i+1})=\lambda_{i+1}e_{i+1}+x$. Par récurrence sur $k\ge1$ :

$$u^k(e_{i+1})=\lambda_{i+1}^k e_{i+1}+\sum_{m=0}^{k-1}\lambda_{i+1}^{k-1-m}u^m(x)$$

Initialisation ($k=1$) : la relation ci-dessus. Hérédité : si la formule est vraie au rang $k$,

$$\begin{aligned}
u^{k+1}(e_{i+1})&=\lambda_{i+1}u^k(e_{i+1})+u^k(x)\\
&=\lambda_{i+1}^{k+1}e_{i+1}+\sum_{m=0}^{k-1}\lambda_{i+1}^{k-m}u^m(x)+u^k(x)
\end{aligned}$$

ce qui est la formule au rang $k+1$. ✓

### Q27
> [!INDICATION]
> Majorer la norme de la somme par $\sum|\lambda|^{k-1-m}\|u^m(x)\|$. Couper la somme en $m<M$ et $m\ge M$ : utiliser $u^m(x)\to0$ (car $x$ est combinaison des $e_j$, $j\le i$) pour rendre le morceau $m\ge M$ arbitrairement petit, et $|\lambda|^{k-M}\to0$ pour le morceau $m<M$.

#### Solution
Posons $\lambda=\lambda_{i+1}$. Par hypothèse, $u^m(e_j)\to0$ pour $j\le i$, donc par linéarité $u^m(x)\to0$ : la suite $(\|u^m(x)\|)$ est bornée, de borne $C$. Soit $\varepsilon>0$ et $M$ tel que $m\ge M\Rightarrow\|u^m(x)\|\le\varepsilon$. Pour $k>M$ :

$$\left\|\sum_{m=0}^{k-1}\lambda^{k-1-m}u^m(x)\right\|\le C\sum_{m=0}^{M-1}|\lambda|^{k-1-m}+\varepsilon\sum_{m=M}^{k-1}|\lambda|^{k-1-m}$$

Le premier terme tend vers 0 (termes en nombre fixe, majorés par $C|\lambda|^{k-M}$) et le second est $\le\frac{\varepsilon}{1-|\lambda|}$. Donc la somme tend vers 0, et avec $\lambda^k e_{i+1}\to0$ :

$$\boxed{\lim_{k\to+\infty}u^k(e_{i+1})=0}$$

> [!PIEGE]
> « La somme est bornée » ne suffit pas : il faut la couper en deux pour montrer qu'elle tend vers 0 (argument $\varepsilon/2$ standard).

### Q28
> [!INDICATION]
> Récapituler : Q25 initialise la récurrence sur $i$, Q26–Q27 la font passer de $i$ à $i+1$. Toutes les colonnes de $T^k$ tendent vers 0 ; conclure par l'équivalence rappelée dans l'énoncé (coefficients $\Leftrightarrow$ norme).

#### Solution
Par récurrence sur $i\in[\![1;n]\!]$ : $u^k(e_j)\to0$ pour tout $j$. La $j$-ième colonne de $T^k$ est $u^k(e_j)$ : tous les coefficients de $T^k$ tendent vers 0, donc (équivalence de l'énoncé) :

$$\boxed{\lim_{k\to+\infty}T^k=0}$$

### Q29
> [!INDICATION]
> Sur $\mathbb{C}$, $A$ est triangularisable : $A=PTP^{-1}$, la diagonale de $T$ étant le spectre de $u$ (toutes de module $<1$). Appliquer Q28 à $T$, puis conclure sur $A^k=PT^kP^{-1}$.

#### Solution
$A=PTP^{-1}$ avec $T$ triangulaire supérieure de diagonale $(\lambda_1,\ldots,\lambda_n)$, valeurs propres de $u$, toutes de module $<1$. Par Q28, $T^k\to0$, donc :

$$A^k=PT^kP^{-1}$$

tend vers $P\cdot0\cdot P^{-1}=0$, c'est-à-dire :

$$\boxed{\lim_{k\to+\infty}A^k=0}$$

> [!METHODE]
> C'est le résultat fondamental « rayon spectral $<1$ $\Rightarrow$ $A^k\to0$ », démontré ici élémentairement, sans invoquer la formule du rayon spectral.

## Problème 2 — Puissances de matrices et limites de suites de matrices · Partie III — Application à la méthode de Gauss-Seidel

$A$ à diagonale strictement dominante, $A=M-F$, $B=M^{-1}F$, itération $X_{k+1}=BX_k+M^{-1}Y$. Le but est de montrer que $B^k\to0$ (Partie II) en prouvant que toute valeur propre de $B$ est de module $<1$ (Q32–Q34), grâce à l'inégalité triangulaire au rang où $|v_i|$ est maximal. **Rappel de cours** : une matrice triangulaire inférieure est inversible ssi ses coefficients diagonaux sont non nuls ; inégalité triangulaire $|\sum z_j|\le\sum|z_j|$ ; la dominance stricte est ce qui permet de conclure quand $|\lambda|\ge1$.

### Q30
> [!INDICATION]
> $M$ est triangulaire inférieure : son déterminant est le produit des $a_{ii}$. La stricte dominance implique $|a_{ii}|>0$.

#### Solution
$M$ est triangulaire inférieure de diagonale $(a_{11},\ldots,a_{nn})$. Pour tout $i$, $|a_{ii}|>\sum_{j\neq i}|a_{ij}|\ge0$, donc $a_{ii}\neq0$ et $\det M=\prod_i a_{ii}\neq0$.

$$\boxed{M \text{ inversible}}$$

### Q31
> [!INDICATION]
> Partir de $AX=Y$, remplacer $A$ par $M-F$, passer $FX$ à droite, multiplier par $M^{-1}$.

#### Solution
$AX=Y\Leftrightarrow (M-F)X=Y\Leftrightarrow MX=Y+FX$, d'où en multipliant par $M^{-1}$ (Q30) :

$$X=M^{-1}Y+M^{-1}FX$$

c'est-à-dire :

$$\boxed{X=BX+M^{-1}Y}$$

### Q32
> [!INDICATION]
> $BV=\lambda V$ donne $FV=\lambda MV$. Écrire les composantes : $(FV)_i$ ne fait intervenir que les $v_j$, $j>i$ (avec $f_{ij}=-a_{ij}$) ; $(MV)_i$ fait intervenir les $v_j$, $j\le i$.

#### Solution
$FV=\lambda MV$. Ligne $i$ : $(FV)_i=-\sum_{j=i+1}^n a_{ij}v_j$ et $(MV)_i=a_{ii}v_i+\sum_{j=1}^{i-1}a_{ij}v_j$, donc :

$$\lambda a_{ii}v_i=-\sum_{j=i+1}^n a_{ij}v_j-\lambda\sum_{j=1}^{i-1}a_{ij}v_j$$

### Q33
> [!INDICATION]
> Choisir $i_0$ réalisant le max de $|v_j|$ (possible car $V\neq0$). Passer aux valeurs absolues dans Q32, majorer chaque $|v_j|$ par $|v_{i_0}|$, diviser par $|v_{i_0}|>0$.

#### Solution
Soit $i_0$ tel que $|v_{i_0}|=\max_{j}|v_j|>0$. En passant aux valeurs absolues à la ligne $i_0$ de Q32 et en majorant $|v_j|\le|v_{i_0}|$ :

$$|\lambda|\,|a_{i_0i_0}|\,|v_{i_0}|\le\left(\sum_{j>i_0}|a_{i_0j}|+|\lambda|\sum_{j<i_0}|a_{i_0j}|\right)|v_{i_0}|$$

$$\boxed{|\lambda a_{i_0i_0}|\le\sum_{j=i_0+1}^n|a_{i_0j}|+|\lambda|\sum_{j=1}^{i_0-1}|a_{i_0j}|}$$

### Q34
> [!INDICATION]
> Raisonnement par l'absurde : si $|\lambda|\ge1$, alors $|\lambda|\sum_{j<i_0}|a_{i_0j}|\le\sum_{j<i_0}|a_{i_0j}|$ permet de majorer le membre de droite de Q33 par $|\lambda|\sum_{j\neq i_0}|a_{i_0j}|$, strictement inférieur à $|\lambda||a_{i_0i_0}|$ par dominance stricte : contradiction. Conclure avec Q29.

#### Solution
Si $|\lambda|\ge1$, Q33 donne :

$$\begin{aligned}
|\lambda|\,|a_{i_0i_0}|&\le\sum_{j>i_0}|a_{i_0j}|+|\lambda|\sum_{j<i_0}|a_{i_0j}|\\
&\le|\lambda|\sum_{j\neq i_0}|a_{i_0j}|\\
&<|\lambda|\,|a_{i_0i_0}|
\end{aligned}$$

contradiction. Donc toute valeur propre $\lambda$ de $B$ vérifie $|\lambda|<1$, et par Q29 :

$$\boxed{\lim_{k\to+\infty}B^k=0}$$

> [!METHODE]
> C'est la preuve classique du théorème de Levy-Desplanques (dominance stricte $\Rightarrow$ inversibilité, via le rayon spectral de $B=M^{-1}F$ strictement inférieur à 1) ; l'astuce est le choix de l'indice où $|v_i|$ est maximal.

### Q35
> [!INDICATION]
> Soustraire $X=BX+M^{-1}Y$ (Q31) à $X_{k+1}=BX_k+M^{-1}Y$ : on obtient $X_{k+1}-X=B(X_k-X)$, d'où par récurrence $X_k-X=B^k(X_0-X)$. Conclure avec Q34 et l'inégalité $\|B^k(X_0-X)\|\le\|B^k\|\|X_0-X\|$.

#### Solution
Par récurrence immédiate :

$$X_{k+1}-X=B(X_k-X)$$

$$\boxed{X_k-X=B^k(X_0-X) \quad \forall k\in\mathbb{N}}$$

Comme $B^k\to0$ (Q34) :

$$\begin{aligned}
\|X_k-X\|&=\|B^k(X_0-X)\|\\
&\le\|B^k\|\,\|X_0-X\|\\
&\xrightarrow[k\to+\infty]{}0
\end{aligned}$$

$$\boxed{\lim_{k\to+\infty}X_k=X}$$

**Conclusion** : pour toute matrice à diagonale strictement dominante, la suite de Gauss-Seidel converge vers l'unique solution de $AX=Y$, quel que soit $X_0$.

## Bilan

**Méthodes à retenir** :

- **Intégrales à paramètre** : dérivation sous le signe somme avec domination par une intégrable (Q2) ; interversion série-intégrale par convergence normale (Q6) ; astuce de l'intégration d'une dérivée partielle en $t$ pour obtenir une ED sans diviser par $x$ (Q3–Q4).
- **Séries entières et ED** : unicité des coefficients d'une solution développable en série entière (récurrence sur les coefficients, Q5), unicité globale par Cauchy-Lipschitz hors du point singulier (Q7) ; la série de $(1-x)^{-1/2}$ vaut $\sum\frac{1}{4^n}\binom{2n}{n}x^n$ (Q10).
- **Probabilités** : $\frac{S_n+n}{2}\sim\mathcal{B}(n,p)$ (Q11) ; $u_{2n}=\binom{2n}{n}(p(1-p))^n\sim\frac{(4p(1-p))^n}{\sqrt{\pi n}}$ (Q12–Q13) ; espérance du nombre de retours : $\frac{1}{|2p-1|}$ si $p\neq\frac12$, $+\infty$ si $p=\frac12$, avec l'identité $\sum_{j=0}^n\frac{1}{4^j}\binom{2j}{j}=\frac{2n+1}{4^n}\binom{2n}{n}$ (Q15–Q17).
- **Réduction et matrices** : $M(a,b)$ a pour spectre $\{b+(n-1)a,\,b-a\}$ (Q19–Q21) ; polynôme annulateur scindé à racines simples $\Rightarrow$ diagonalisable et $M^k=\alpha_k M+\beta_k I$ par division euclidienne de $X^k$ (Q22–Q23) ; si les racines sont de module $<1$, $M^k\to0$ (Q24) ; limite des puissances d'une triangulaire par récurrence sur les colonnes avec argument $\varepsilon$ (Q25–Q28), cas général par triangularisation (Q29) ; Gauss-Seidel : dominance stricte $\Rightarrow$ $|\lambda|<1$ pour tout $\lambda\in\mathrm{Sp}(M^{-1}F)$ (Q32–Q34) $\Rightarrow B^k\to0$ et $X_k-X=B^k(X_0-X)\to0$ (Q35).

**Pré-requis à revoir** : théorèmes sur les intégrales à paramètre (dérivation, interversion série-intégrale), séries entières (rayon, unicité des coefficients), lois usuelles et espérance/linéarité, formule de Stirling, théorème spectral, Cayley-Hamilton, critère de diagonalisation par annulateur scindé à racines simples, triangularisation sur $\mathbb{C}$, normes en dimension finie et équivalences de convergence des suites de matrices.

**Questions classiques transposables à d'autres sujets** : Q4 (ED par intégration d'une dérivée partielle), Q6 (interversion série-intégrale), Q8 (intégrales de Wallis), Q10 (série de $(1-x)^{-1/2}$), Q13 (Stirling + binomiale), Q16 (sommation d'une série de probabilités), Q17 (identité sur les coefficients centraux), Q20–Q22 (spectre d'une matrice « diagonale + constante », annulateur), Q23 (division euclidienne de $X^k$), Q26–Q27 (récurrence sur les colonnes d'une matrice triangulaire, argument $\varepsilon$), Q33–Q34 (inégalité au rang du maximum pour le rayon spectral), Q35 (point fixe d'une itération linéaire).

**Limites de la source** : le sujet fourni est une extraction texte ; les deux affichages matriciels (définition de $M(a,b)$ et de $T$) y étaient dégradés mais entièrement décrits en words (« $b$ sur la diagonale, $a$ ailleurs », « triangulaire supérieure de diagonale $\lambda_1,\ldots,\lambda_n$ ») : ils ont été reconstitués à partir de ces descriptions, sans rien inventer. Aucune figure ni abaque n'intervient dans les réponses.
