# Mines-Ponts PSI — Maths 2 2019 · Corrigé guidé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | mistral-large-4 | high · vitesse non renseignée | non renseignée | — |
| Révision | Claude Opus 5.5 | max · standard | 18/12/2026 | [voir le diff](https://github.com/knoel99/corriges-concours/commit/b38e9dfd5d68572cb096e794ff596ce7d4a2e85e#diff-1284dba92d94ff1ce7f2b0256e893b5f5a449dfc2c046ae622372d9fa724eacd) |

## Présentation du sujet

Épreuve de 3 heures sans calculatrice, en 22 questions réparties en cinq parties, autour du **problème des moments** : une densité de probabilité $f$ sur un intervalle $I$ est-elle déterminée par la suite de ses moments $m_n(f)=\int_I x^n f(x)\,dx$ ?

- **Partie I (Q1–Q5)** : exemples introductifs — moments de l'exponentielle et de la gaussienne, exemple d'un moment d'ordre 1 non fini ;
- **Partie II (Q6–Q11)** : polynômes de Bernstein et démonstration du théorème de Stone-Weierstrass sur $[0,1]$ (toute fonction continue y est limite uniforme de fonctions polynomiales) ;
- **Partie III (Q12–Q14)** : unicité de la densité sur $[0,1]$ ;
- **Partie IV (Q15–Q18)** : transformée de Fourier de la gaussienne, $\widehat{\varphi}(\xi)=e^{-\xi^2/2}$, obtenue par une équation différentielle ;
- **Partie V (Q19–Q22)** : non-unicité sur $[0,+\infty[$ — une infinité non dénombrable de densités distinctes de mêmes moments.

**Notions mobilisées** : intégration et changement de variable, croissance comparée, coefficients binomiaux, continuité uniforme, convergence uniforme et passage à la limite sous l'intégrale, théorèmes de continuité et de dérivation sous le signe somme, intégration par parties, équations différentielles linéaires du premier ordre, partie imaginaire d'un complexe.

**Difficulté et gestion du temps** : 3 h pour 22 questions, soit environ 8 minutes par question en moyenne. Les questions courtes et payantes : Q1, Q3, Q6–Q9 (calculs de sommes directs), Q12, Q15, Q16, Q18, Q21. Les démonstrations à soigner : Q10–Q11 (inégalité puis limite), Q13–Q14 (passage à la limite), Q17 (intégration par parties et EDO), Q22 (construction de la famille de densités). Conseil : ne pas rester bloqué — la partie II se traite par des calculs de sommes mécaniques, et la partie V repose entièrement sur le résultat de la partie IV.

**Questions abordables à ne pas laisser passer** : Q1–Q5, Q6–Q9, Q12, Q15, Q16, Q18, Q21.

## Partie I — Quelques exemples

Cette partie calcule les moments de deux densités de référence et montre qu'un moment peut ne pas exister. **Rappel de cours** : une densité est une fonction continue, positive, intégrable et de masse 1 ; le moment d'ordre $n$ existe lorsque $|x|^n f(x)$ est intégrable. Croissance comparée : $e^x$ l'emporte sur toute puissance en $+\infty$, et $e^{x^2/2}$ sur toute puissance en $\pm\infty$. Intégration par parties : $\int u\,dv=[uv]-\int v\,du$. Parité : l'intégrale d'une fonction impaire intégrable sur $\mathbb R$ (symétrique) est nulle.

### Q1
> [!INDICATION]
> Vérifier une à une les conditions de la définition d'une densité : continuité, positivité, intégrabilité et masse 1 (primitive de $e^{-x}$).

> [!INDICATION]
> Pour la finitude des moments : la croissance comparée montre que $x^n e^{-x}$ est intégrable en $+\infty$. Pour la valeur du moment, poser $I_n$ et intégrer par parties pour obtenir une relation de récurrence sur $I_n$.

#### Solution
$g$ est continue et positive sur $[0,+\infty[$ et
$$\int_0^{+\infty} e^{-x}\,dx = 1,$$
donc $g$ est une densité sur $[0,+\infty[$.

Pour $n\in\mathbb N$, $x\mapsto x^n e^{-x}$ est continue sur $[0,+\infty[$ et $x^n e^{-x}=O(x^{-2})$ en $+\infty$ : $x^n g(x)$ est intégrable sur $[0,+\infty[$. Tous les moments de $g$ sont finis.

Posons $I_n=\int_0^{+\infty} x^n e^{-x}\,dx$ ; on a $I_0=1$. Pour $n\ge 1$, une intégration par parties donne
$$I_n = \left[-x^n e^{-x}\right]_0^{+\infty} + n\int_0^{+\infty} x^{n-1}e^{-x}\,dx,$$
le terme de bord étant nul, donc $I_n=nI_{n-1}$. Par récurrence,
$$\boxed{m_n(g)=I_n=n!}$$

> [!METHODE]
> Moments de l'exponentielle : le réflexe est la récurrence $I_n=nI_{n-1}$ obtenue par IPP ; avec $I_0=1$, on obtient $I_n=n!$. C'est la fonction Gamma en les entiers : $\Gamma(n+1)=n!$.

### Q2
> [!INDICATION]
> Montrer que $|x|^n\varphi(x)$ est intégrable sur $\mathbb R$ : continuité sur $\mathbb R$, puis domination par $C/x^2$ au voisinage de $\pm\infty$ grâce à la croissance comparée de l'exponentielle quadratique.

#### Solution
Soit $n\in\mathbb N$. La fonction $x\mapsto |x|^n\varphi(x)$ est continue sur $\mathbb R$ ; au voisinage de $\pm\infty$, $x^{n+2}e^{-x^2/2}\to 0$, donc $|x|^n\varphi(x)=O(x^{-2})$, ce qui assure l'intégrabilité sur $\mathbb R$. **Tous les moments de $\varphi$ sont finis.**

### Q3
> [!INDICATION]
> Reconnaître la parité de la fonction intégrée ; justifier l'intégrabilité grâce à Q2.

#### Solution
La fonction $x\mapsto x^{2p+1}\varphi(x)$ est impaire et intégrable sur $\mathbb R$ d'après Q2. Son intégrale sur l'intervalle symétrique $\mathbb R$ est nulle :
$$\boxed{m_{2p+1}(\varphi)=0}$$

> [!PIEGE]
> L'argument de parité exige que le moment soit fini, c'est-à-dire $|x|^{2p+1}\varphi(x)$ intégrable : c'est exactement ce que donne Q2. Sans Q2, l'intégrale $\int_{\mathbb R} x^{2p+1}\varphi$ ne serait pas définie : la nullité des intégrales $\int_{-A}^{A}$, toujours vraie par imparité, ne suffit pas.

### Q4
> [!INDICATION]
> Poser $I_{2p}$ et intégrer par parties en choisissant $u=x^{2p-1}$ et $dv=xe^{-x^2/2}dx$ : la dérivée de $e^{-x^2/2}$ fait apparaître le facteur $x$.

> [!INDICATION]
> La récurrence obtenue, initialisée par $I_0=1$, fait apparaître un produit de facteurs impairs ; l'exprimer aussi avec des factorielles.

#### Solution
Posons $I_{2p}=m_{2p}(\varphi)=\frac{1}{\sqrt{2\pi}}\int_{\mathbb R}x^{2p}e^{-x^2/2}\,dx$. On a $I_0=\int_{\mathbb R}\varphi=1$. Pour $p\ge 1$, l'intégration par parties avec $u=x^{2p-1}$ et $dv=xe^{-x^2/2}dx$ (soit $v=-e^{-x^2/2}$) donne, les termes de bord étant nuls,
$$I_{2p}=(2p-1)\,I_{2p-2}$$
D'où $I_{2p}=(2p-1)(2p-3)\cdots 3\cdot 1$, soit
$$\boxed{m_{2p}(\varphi)=(2p-1)!!=\frac{(2p)!}{2^p\,p!}}$$

> [!METHODE]
> Deux écritures équivalentes à retenir : $(2p-1)!!$ (double factorielle) et $\frac{(2p)!}{2^p p!}$. Vérification : pour $p=1$, $m_2(\varphi)=1$, la variance de la loi normale centrée réduite.

### Q5
> [!INDICATION]
> Il faut une densité $f$ telle que $|x|f(x)$ ne soit pas intégrable en $\pm\infty$, donc $f(x)$ équivalente à $1/|x|$ : penser à une densité du type $\frac{c}{1+x^2}$, dont la masse se calcule avec $\arctan$.

#### Solution
Prenons la densité de Cauchy
$$f(x)=\frac{1}{\pi(1+x^2)}$$
sur $\mathbb R$ : elle est continue, positive, et $\int_{\mathbb R}f=\frac{1}{\pi}[\arctan x]_{-\infty}^{+\infty}=1$.

Mais
$$\int_{\mathbb R}|x|f(x)\,dx=\frac{2}{\pi}\int_0^{+\infty}\frac{x}{1+x^2}\,dx=+\infty$$
car $\frac{x}{1+x^2}\sim\frac{1}{x}$ en $+\infty$ (intégrale de Riemann $\int_1^{+\infty}\frac{dx}{x}$ divergente). **Le moment d'ordre 1 de $f$ n'est pas fini.**

> [!PIEGE]
> Ne pas confondre « moment nul » et « moment non fini » : ici l'intégrale de $|x|f(x)$ diverge, le moment d'ordre 1 n'existe pas (donc $\int_{\mathbb R} x f(x)\,dx$ n'est pas définie, bien que $\int_{-A}^{A}xf(x)\,dx=0$ pour tout $A>0$ par imparité).

#### Compléments de cours — Partie I (densités et moments usuels)

**Densité et moments.** Une densité sur $I$ est continue, positive, intégrable, de masse 1. Le moment d'ordre $n$ est $m_n(f)=\int_I x^n f(x)\,dx$, défini seulement si $|x|^n f(x)$ est intégrable. La croissance comparée ($e^x$ l'emporte sur $x^n$ en $+\infty$, $e^{x^2/2}$ sur $x^n$ en $\pm\infty$) décide presque toujours de la finitude des moments.

**Moments de l'exponentielle.** $I_n=\int_0^{+\infty}x^n e^{-x}dx$ vérifie $I_n=nI_{n-1}$ (IPP) et $I_0=1$, donc $I_n=n!$.

**Moments de la gaussienne centrée réduite.** Parité : $m_{2p+1}(\varphi)=0$. Pour les pairs, $I_{2p}=(2p-1)I_{2p-2}$ avec $I_0=1$, d'où $m_{2p}(\varphi)=(2p-1)!!=\frac{(2p)!}{2^p p!}$ ; en particulier $m_2(\varphi)=1$.

**Loi de Cauchy.** $f(x)=\frac{1}{\pi(1+x^2)}$ est une densité sur $\mathbb R$ (primitive $\arctan$), mais $\int |x|^k f =+\infty$ dès $k\ge 1$ : aucun moment d'ordre $\ge 1$ n'est fini.

## Partie II — Théorème de Stone-Weierstrass

Cette partie construit les **polynômes de Bernstein** $B_n$ et prouve la convergence uniforme vers $f$ sur $[0,1]$. **Rappel de cours** : formule du binôme de Newton $(a+b)^n=\sum\binom{n}{k}a^k b^{n-k}$ ; identités $k\binom{n}{k}=n\binom{n-1}{k-1}$ et $k(k-1)\binom{n}{k}=n(n-1)\binom{n-2}{k-2}$ ; si $S\sim\mathcal B(n,x)$, alors $\mathbb E(S)=nx$ et $\operatorname{Var}(S)=nx(1-x)\le n/4$. Toute fonction continue sur un segment y est uniformément continue (théorème de Heine), ce qui justifie l'hypothèse (2) : $|x-y|<\alpha\Rightarrow|f(x)-f(y)|<\varepsilon$.

### Q6
> [!INDICATION]
> Reconnaître la formule du binôme de Newton appliquée à $x$ et $1-x$.

#### Solution
Par la formule du binôme de Newton,
$$\sum_{k=0}^n \binom{n}{k}x^k(1-x)^{n-k}=(x+1-x)^n=1$$

### Q7
> [!INDICATION]
> Faire sortir un facteur $k$ de la somme grâce à l'identité $k\binom{n}{k}=n\binom{n-1}{k-1}$, puis reconnaître une somme de Q6 à l'exposant $n-1$, multipliée par $nx$.

#### Solution
Pour $k\ge 1$, $k\binom{n}{k}=n\binom{n-1}{k-1}$. Donc, avec $j=k-1$,
$$\sum_{k=0}^n k\binom{n}{k}x^k(1-x)^{n-k}=nx\sum_{j=0}^{n-1}\binom{n-1}{j}x^j(1-x)^{n-1-j}$$
et par Q6 appliqué à l'exposant $n-1$ (pour $n\ge 1$ ; si $n=0$, les deux membres sont nuls),
$$\sum_{k=0}^n k\binom{n}{k}x^k(1-x)^{n-k}=nx$$

> [!METHODE]
> Interprétation probabiliste : c'est l'espérance de la loi binomiale $\mathcal B(n,x)$.

### Q8
> [!INDICATION]
> Écrire $k^2=k(k-1)+k$ et utiliser les identités sur les coefficients binomiaux, ou bien appliquer deux fois la méthode de Q7.

#### Solution
Pour $k\ge 2$, $k(k-1)\binom{n}{k}=n(n-1)\binom{n-2}{k-2}$, et $k\binom{n}{k}=n\binom{n-1}{k-1}$, donc
$$k^2\binom{n}{k}=n(n-1)\binom{n-2}{k-2}+n\binom{n-1}{k-1}$$
En sommant et en appliquant Q6 à l'exposant $n-2$ (pour $n\ge 2$ ; si $n\le 1$, les termes en $n(n-1)$ sont nuls) et Q7 :
$$\sum_{k=0}^n k^2\binom{n}{k}x^k(1-x)^{n-k}=n(n-1)x^2+nx$$

### Q9
> [!INDICATION]
> Développer $(k-nx)^2$ dans la somme et utiliser Q6, Q7, Q8 : la somme obtenue est exactement la variance de $\mathcal B(n,x)$.

> [!INDICATION]
> Majorer $x(1-x)$ sur $[0,1]$ par sa valeur maximale pour obtenir une constante $C$ explicite.

#### Solution
En développant $(k-nx)^2$ et en utilisant Q6, Q7 et Q8, il vient
$$\sum_{k=0}^n (k-nx)^2\binom{n}{k}x^k(1-x)^{n-k}=nx(1-x)$$
Or $x(1-x)\le \frac14$ sur $[0,1]$ (maximum atteint en $x=\frac12$), donc
$$\sum_{k=0}^n (k-nx)^2\binom{n}{k}x^k(1-x)^{n-k}\le \frac{n}{4}$$
La constante $C=\frac14$ convient.

> [!METHODE]
> C'est la variance de la loi binomiale $\mathcal B(n,x)$ : $nx(1-x)$. Le maximum $\frac14$ de $x(1-x)$ est le point clé de la preuve de Stone-Weierstrass.

### Q10
> [!INDICATION]
> Écrire $f(x)$ comme $\sum p_k f(x)$ (grâce à Q6) pour faire apparaître $B_n(x)-f(x)=\sum p_k(f(k/n)-f(x))$, puis couper la somme selon $X$ et $Y$.

> [!INDICATION]
> Sur $X$, utiliser l'hypothèse (2) avec $\varepsilon$ ; sur $Y$, majorer brutalement $|f(k/n)-f(x)|$ par $2\|f\|_\infty$.

#### Solution
Notons $p_k=\binom{n}{k}x^k(1-x)^{n-k}$. D'après Q6, $f(x)=\sum_{k=0}^n p_k f(x)$, donc
$$B_n(x)-f(x)=\sum_{k=0}^n p_k\left(f\left(\frac{k}{n}\right)-f(x)\right)$$
En coupant la somme sur $X$ et $Y$ : pour $k\in X$, $|k/n-x|<\alpha$ donc $|f(k/n)-f(x)|<\varepsilon$ d'après (2) ; pour $k\in Y$, $|f(k/n)-f(x)|\le 2\|f\|_\infty$. Ainsi
$$|B_n(x)-f(x)|\le \varepsilon\sum_{k\in X}p_k+2\|f\|_\infty\sum_{k\in Y}p_k$$
et comme $\sum_{k\in X}p_k\le 1$,
$$|B_n(x)-f(x)|\le \varepsilon+2\|f\|_\infty\sum_{k\in Y}\binom{n}{k}x^k(1-x)^{n-k}$$

### Q11
> [!INDICATION]
> Sur $Y$, $|k/n-x|\ge\alpha$ se réécrit $(k-nx)^2\ge n^2\alpha^2$ : en déduire une majoration de chaque $p_k$, $k\in Y$, par $\frac{(k-nx)^2}{n^2\alpha^2}p_k$, puis sommer et utiliser Q9.

> [!INDICATION]
> Conclure en choisissant $n$ assez grand pour que le terme restant de Q10 soit $\le\varepsilon$.

#### Solution
Soit $\varepsilon>0$ et soit $\alpha>0$ donné par (2). Pour $k\in Y$, $|k/n-x|\ge\alpha$ équivaut à $(k-nx)^2\ge n^2\alpha^2$, donc
$$\sum_{k\in Y}p_k\le \frac{1}{n^2\alpha^2}\sum_{k\in Y}(k-nx)^2p_k$$
D'après Q9, pour tout $x\in[0,1]$,
$$\sum_{k\in Y}\binom{n}{k}x^k(1-x)^{n-k}\le \frac{1}{4n\alpha^2}$$
En reportant dans Q10 :
$$|B_n(x)-f(x)|\le \varepsilon+\frac{\|f\|_\infty}{2n\alpha^2}$$
Pour $n\ge \frac{\|f\|_\infty}{2\varepsilon\alpha^2}$ (si $\|f\|_\infty>0$ ; si $f\equiv 0$, le résultat est trivial), on obtient
$$\boxed{\|B_n-f\|_\infty\le 2\varepsilon}$$

> [!METHODE]
> Schéma classique de Stone-Weierstrass par Bernstein : contrôle sur $X$ par la continuité uniforme, contrôle sur $Y$ par la variance (inégalité de Bienaymé-Tchebychev « à la main »). La masse de $Y$ est $O(1/n)$, donc $B_n\to f$ uniformément.

> [!PIEGE]
> Ne pas oublier que la majoration de Q10 vaut pour **chaque** $x\in[0,1]$ avec le même $n$ : c'est ce qui donne la norme infinie et donc la convergence uniforme (et non la convergence simple).

#### Compléments de cours — Partie II (polynômes de Bernstein et Stone-Weierstrass)

**Coefficients binomiaux.** Formule du binôme ; identités $k\binom{n}{k}=n\binom{n-1}{k-1}$ et $k(k-1)\binom{n}{k}=n(n-1)\binom{n-2}{k-2}$, obtenues en développant $k! = k\cdot(k-1)\cdot(k-2)!$. Elles permettent de calculer $\sum k p_k$ et $\sum k^2 p_k$ en ramenant à des sommes de binôme.

**Loi binomiale $\mathcal B(n,x)$.** Si $p_k=\binom{n}{k}x^k(1-x)^{n-k}$, alors $\sum p_k=1$, $\sum k p_k=nx$, $\sum k^2 p_k=nx+n(n-1)x^2$, d'où $\sum(k-nx)^2p_k=nx(1-x)\le n/4$. C'est l'espérance et la variance de $\mathcal B(n,x)$.

**Continuité uniforme.** Toute fonction continue sur un segment $[0,1]$ y est uniformément continue (théorème de Heine) : c'est l'hypothèse (2), qui fournit $\alpha$ pour chaque $\varepsilon$.

**Polynômes de Bernstein.** $B_n(x)=\sum_{k=0}^n p_k f(k/n)$ est un polynôme en $x$ de degré $\le n$. L'argument Q10–Q11 montre $\|B_n-f\|_\infty\to 0$ : **toute fonction continue sur $[0,1]$ est limite uniforme de polynômes** (Stone-Weierstrass, cas $[0,1]$).

## Partie III — Le problème des moments sur [0, 1]

Ici $I=[0,1]$ est un segment : Stone-Weierstrass s'applique. **Rappel de cours** : linéarité de l'intégrale ; si $u_n\to u$ uniformément sur un segment et les $u_n$ intégrables, alors $\int u_n\to\int u$ ; si $h$ est continue et positive sur un intervalle et d'intégrale nulle, alors $h\equiv 0$.

### Q12
> [!INDICATION]
> Écrire $P$ comme combinaison linéaire de monômes et utiliser la linéarité de l'intégrale ; conclure avec l'hypothèse $m_k(f)=m_k(g)$.

#### Solution
Soit $P(X)=\sum_{k=0}^d a_k X^k$. Par linéarité de l'intégrale,
$$\int_0^1 (f(x)-g(x))P(x)\,dx=\sum_{k=0}^d a_k\big(m_k(f)-m_k(g)\big)$$
et chaque $m_k(f)-m_k(g)=0$ par hypothèse, donc
$$\int_0^1 (f(x)-g(x))P(x)\,dx=0$$

### Q13
> [!INDICATION]
> Majorer $\left|\int h(P_n-h)\right|$ par $\|h\|_\infty\|P_n-h\|_\infty$ (longueur du segment = 1), et utiliser la convergence uniforme $P_n\to h=f-g$.

#### Solution
Posons $h=f-g$, continue sur $[0,1]$, et rappelons que $P_n\to h$ uniformément sur $[0,1]$. Alors
$$\left|\int_0^1 h(x)P_n(x)\,dx-\int_0^1 h(x)^2\,dx\right|\le \int_0^1 |h(x)|\,|P_n(x)-h(x)|\,dx\le \|h\|_\infty\,\|P_n-h\|_\infty$$
Le membre de droite tend vers 0 quand $n\to+\infty$, donc
$$\lim_{n\to+\infty}\int_0^1 (f(x)-g(x))P_n(x)\,dx=\int_0^1 (f(x)-g(x))^2\,dx$$

### Q14
> [!INDICATION]
> Combiner Q12 et Q13 : la suite constante égale à 0 a pour limite $\int_0^1(f-g)^2$. Conclure par continuité et positivité de $(f-g)^2$.

#### Solution
D'après Q12, $\int_0^1(f-g)P_n=0$ pour tout $n$ ; en passant à la limite (Q13),
$$\int_0^1 (f(x)-g(x))^2\,dx=0$$
Or $(f-g)^2$ est continue et positive sur $[0,1]$ : d'intégrale nulle, elle est identiquement nulle. **Donc $f=g$ sur $[0,1]$.**

> [!METHODE]
> Sur un **segment**, les moments déterminent la densité : c'est le point de départ du « problème des moments » de Hausdorff. L'argument clé est Stone-Weierstrass (partie II) + le fait qu'une fonction continue positive d'intégrale nulle est nulle.

#### Compléments de cours — Partie III (passage à la limite sous l'intégrale)

**Convergence uniforme et intégrale.** Si $u_n\to u$ uniformément sur $[a,b]$ et si chaque $u_n$ est intégrable, alors $u$ est intégrable et $\int_a^b u_n\to\int_a^b u$ : en effet $\left|\int u_n-\int u\right|\le (b-a)\|u_n-u\|_\infty$. C'est utilisé en Q13 avec $u_n=hP_n$ et $u=h^2$.

**Intégrale nulle d'une fonction continue positive.** Si $h\ge 0$ continue sur $[a,b]$ et $\int_a^b h=0$, alors $h\equiv 0$ (sinon $h(x_0)>0$ et par continuité $h>\frac{h(x_0)}{2}$ sur un voisinage, d'intégrale strictement positive). C'est le ressort de Q14.

## Partie IV — Transformée de Fourier de la densité gaussienne

On calcule $\widehat{\varphi}(\xi)=\int_{\mathbb R}e^{it\xi}\varphi(t)\,dt$. **Rappel de cours** : théorème de continuité sous le signe somme (si $\xi\mapsto F(t,\xi)$ est continue pour tout $t$ et $|F(t,\xi)|\le g(t)$ avec $g$ intégrable indépendante de $\xi$, alors $\xi\mapsto\int F(t,\xi)dt$ est continue) ; théorème de dérivation sous le signe somme (si $\xi\mapsto F(t,\xi)$ est de classe $C^1$ pour tout $t$, $t\mapsto F(t,\xi)$ intégrable pour tout $\xi$, et $|\partial F/\partial\xi(t,\xi)|\le g(t)$ avec $g$ intégrable indépendante de $\xi$, alors $\xi\mapsto\int F(t,\xi)dt$ est de classe $C^1$) ; intégration par parties ; EDO linéaire du premier ordre $y'=a(\xi)y$ : les solutions sont $y(\xi)=y(0)e^{\int_0^\xi a}$.

### Q15
> [!INDICATION]
> Pour la bonne définition : le module de l'intégrande est $\varphi(t)$, intégrable de masse 1. Pour la continuité : revenir à la définition et utiliser la convergence dominée avec la domination $2\varphi$.

#### Solution
Pour tout $\xi\in\mathbb R$, $|e^{it\xi}\varphi(t)|=\varphi(t)$ avec $\varphi\in L^1(\mathbb R)$ (masse 1), donc $\widehat{\varphi}(\xi)=\int_{\mathbb R}e^{it\xi}\varphi(t)\,dt$ est bien définie.

Continuité : pour $h\in\mathbb R$,
$$|\widehat{\varphi}(\xi+h)-\widehat{\varphi}(\xi)|\le \int_{\mathbb R}|e^{ith}-1|\,\varphi(t)\,dt$$
Le membre de droite tend vers 0 quand $h\to 0$ par convergence dominée (l'intégrande tend simplement vers 0 et est dominé par $2\varphi$, intégrable et indépendante de $h$). **$\widehat{\varphi}$ est continue sur $\mathbb R$.**

> [!METHODE]
> Pour montrer qu'une intégrale à paramètre est continue : majorer la différence par $\int|e^{ith}-1|\varphi(t)dt$ et conclure par convergence dominée — c'est le théorème de continuité sous le signe somme « à la main ».

### Q16
> [!INDICATION]
> Appliquer le théorème de dérivation sous le signe somme : la dérivée partielle par rapport à $\xi$ fait apparaître un facteur $it$, et $|t|\varphi(t)$ est intégrable d'après Q2 (moment d'ordre 1 fini).

#### Solution
Posons $F(t,\xi)=e^{it\xi}\varphi(t)$. Pour tout $\xi$, $t\mapsto F(t,\xi)$ est intégrable sur $\mathbb R$ (Q15) ; pour tout $t$, $\xi\mapsto F(t,\xi)$ est de classe $C^1$, de dérivée $\frac{\partial F}{\partial\xi}(t,\xi)=it\,e^{it\xi}\varphi(t)$, continue en $t$ ; enfin $\left|\frac{\partial F}{\partial\xi}(t,\xi)\right|=|t|\varphi(t)$, majorant indépendant de $\xi$ et intégrable sur $\mathbb R$ d'après Q2. Le théorème de dérivation sous le signe somme donne : $\widehat{\varphi}$ est de classe $C^1$ sur $\mathbb R$ et
$$\widehat{\varphi}\, '(\xi)=\frac{1}{\sqrt{2\pi}}\int_{\mathbb R} it\,e^{it\xi}e^{-t^2/2}\,dt$$
(la continuité de $\widehat{\varphi}\, '$ se prouve comme en Q15, avec la domination $|t|\varphi(t)$).

### Q17
> [!INDICATION]
> Remarquer que $te^{-t^2/2}$ est (au signe près) la dérivée de $e^{-t^2/2}$, puis intégrer par parties sur $[-A,A]$ et faire tendre $A\to+\infty$.

> [!INDICATION]
> Le terme de bord est majoré par $2e^{-A^2/2}$ et tend vers 0 ; il reste une relation entre $\widehat{\varphi}\, '(\xi)$ et $\widehat{\varphi}(\xi)$.

#### Solution
On a $(e^{-t^2/2})'=-te^{-t^2/2}$, donc $it e^{-t^2/2}=-i(e^{-t^2/2})'$. Par intégration par parties sur $[-A,A]$ :
$$\int_{-A}^A e^{it\xi}\,(-i)\,(e^{-t^2/2})'\,dt=\left[-i\,e^{it\xi}e^{-t^2/2}\right]_{-A}^A-\xi\int_{-A}^A e^{it\xi}e^{-t^2/2}\,dt$$
Quand $A\to+\infty$, le terme de bord tend vers 0 (il est majoré en module par $2e^{-A^2/2}$), d'où, avec Q16,
$$\widehat{\varphi}\, '(\xi)=-\xi\,\widehat{\varphi}(\xi)$$
**L'équation différentielle linéaire du premier ordre est**
$$\widehat{\varphi}\, '(\xi)+\xi\,\widehat{\varphi}(\xi)=0$$

> [!PIEGE]
> Le signe est la difficulté classique : $(e^{-t^2/2})'=-te^{-t^2/2}$, d'où le $-\xi$. Se tromper de signe conduirait à $\widehat{\varphi}(\xi)=e^{+\xi^2/2}$, absurde (non bornée).

### Q18
> [!INDICATION]
> Résoudre l'EDO de Q17 en considérant la dérivée de $e^{\xi^2/2}\widehat{\varphi}(\xi)$, puis calculer $\widehat{\varphi}(0)$.

#### Solution
De Q17,
$$\left(e^{\xi^2/2}\widehat{\varphi}(\xi)\right)'=e^{\xi^2/2}\left(\widehat{\varphi}\, '(\xi)+\xi\,\widehat{\varphi}(\xi)\right)=0$$
donc $\widehat{\varphi}(\xi)=\widehat{\varphi}(0)e^{-\xi^2/2}$. Or $\widehat{\varphi}(0)=\int_{\mathbb R}\varphi=1$, d'où
$$\boxed{\widehat{\varphi}(\xi)=e^{-\xi^2/2}\quad(\xi\in\mathbb R)}$$

> [!METHODE]
> L'astuce $e^{\xi^2/2}\widehat{\varphi}(\xi)$ (facteur intégrant) est générale pour les EDO linéaires du premier ordre. Résultat clé : $\widehat{\varphi}=\sqrt{2\pi}\,\varphi$, **la gaussienne est invariante par transformée de Fourier, à la constante $\sqrt{2\pi}$ près**.

#### Compléments de cours — Partie IV (intégrales à paramètre, EDO)

**Continuité et dérivation sous le signe somme.** Si $(t,\xi)\mapsto F(t,\xi)$ est continue en $\xi$ pour chaque $t$, et $|F(t,\xi)|\le g(t)$ (resp. de classe $C^1$ en $\xi$, avec $t\mapsto F(t,\xi)$ intégrable et $|\partial F/\partial\xi|\le g(t)$) avec $g$ intégrable indépendante de $\xi$, alors $\xi\mapsto\int F(t,\xi)dt$ est continue (resp. de classe $C^1$, de dérivée $\int\partial F/\partial\xi$). Ici, $g=\varphi$ pour Q15 et $g=|t|\varphi$ pour Q16.

**EDO linéaire du premier ordre.** $y'=a(\xi)y$ a pour solutions $y(\xi)=y(0)\exp\left(\int_0^\xi a(s)ds\right)$ ; on le retrouve par le facteur intégrant $e^{-\int a}$.

**Transformée de Fourier d'une densité.** $\widehat{\varphi}(\xi)=\int e^{it\xi}\varphi(t)dt$ est bien définie, continue, et $\widehat{\varphi}(0)=1$. Pour la gaussienne, $\widehat{\varphi}(\xi)=e^{-\xi^2/2}$, et l'énoncé admet le prolongement $\widehat{\varphi}(z)=e^{-z^2/2}$ pour $z\in\mathbb C$, utilisé en partie V.

## Partie V — Le problème des moments sur [0, +∞[

La densité $f$ est la densité **log-normale** : $f(x)\,dx=\varphi(u)\,du$ avec $u=\ln x$, c'est-à-dire que $\ln X$ suit la loi normale centrée réduite si $X$ a pour densité $f$. **Rappel de cours** : changement de variable $u=\ln x$ dans une intégrale sur $]0,+\infty[$ ; pour $z=a+ib$ ($a,b$ réels), $\operatorname{Im}(e^{izu})=e^{-bu}\sin(au)$ (ici $a=2\pi$, $b=-n$) ; $e^{2i\pi n}=1$ pour tout entier $n$.

### Q19
> [!INDICATION]
> Positivité et continuité sur $]0,+\infty[$ sont claires ; en $0$, poser $u=-\ln x$ et utiliser la croissance comparée pour la limite. Pour la masse, le changement de variable $u=\ln x$ ramène à la masse de la gaussienne.

#### Solution
Pour $x>0$, $f(x)>0$ et $f$ est continue sur $]0,+\infty[$. En $0$, avec $u=-\ln x\to+\infty$ quand $x\to 0^+$,
$$f(x)=\frac{1}{\sqrt{2\pi}}e^{u-u^2/2}\longrightarrow 0=f(0)$$
donc $f$ est continue sur $[0,+\infty[$ et positive.

Masse : par le changement de variable $u=\ln x$ ($x=e^u$, $dx=e^u\,du$, où $u\mapsto e^u$ est une bijection de classe $C^1$ strictement croissante de $\mathbb R$ sur $]0,+\infty[$ ; $f$ est donc intégrable sur $]0,+\infty[$ car $u\mapsto f(e^u)e^u=\varphi(u)$ l'est sur $\mathbb R$),
$$\int_0^{+\infty}f(x)\,dx=\int_{\mathbb R}\frac{1}{\sqrt{2\pi}}e^{-u^2/2}\,du=1$$
**$f$ est une densité sur $[0,+\infty[$** (moments finis admis par l'énoncé).

> [!METHODE]
> La densité log-normale est l'image de la gaussienne par l'exponentielle : tout calcul sur $f$ se ramène par $u=\ln x$ à un calcul sur $\varphi$. C'est le fil conducteur de toute la partie V.

### Q20
> [!INDICATION]
> Changement de variable $u=\ln x$ : $x^n f(x)dx$ devient $e^{nu}\varphi(u)du$. Exprimer $\sin(2\pi u)$ comme partie imaginaire de $e^{i(2\pi-in)u}$ pour faire apparaître la transformée de Fourier de $\varphi$ en $2\pi-in$.

#### Solution
L'intégrale $I_n$ existe : $|x^nf(x)\sin(2\pi\ln x)|\le x^nf(x)$, intégrable (moments de $f$ finis). Par le changement de variable $u=\ln x$ (comme en Q19),
$$I_n=\int_{\mathbb R}e^{nu}\sin(2\pi u)\,\varphi(u)\,du$$
Or $e^{nu}\sin(2\pi u)=\operatorname{Im}\!\left(e^{i(2\pi-in)u}\right)$, et $u\mapsto e^{i(2\pi-in)u}e^{-u^2/2}$ est intégrable sur $\mathbb R$ (son module $e^{nu-u^2/2}$ est un $O(u^{-2})$ en $\pm\infty$) ; la partie imaginaire passant sous l'intégrale,
$$I_n=\operatorname{Im}\left(\frac{1}{\sqrt{2\pi}}\int_{\mathbb R}e^{i(2\pi-in)u}e^{-u^2/2}\,du\right)$$
c'est-à-dire, en prolongeant $\widehat{\varphi}$ à $\mathbb C$ (admis après Q18),
$$I_n=\operatorname{Im}\,\widehat{\varphi}(2\pi-in)$$

### Q21
> [!INDICATION]
> Appliquer le prolongement de Q18 : $\widehat{\varphi}(2\pi-in)=e^{-(2\pi-in)^2/2}$. Développer $(2\pi-in)^2$.

> [!INDICATION]
> Le terme en $e^{2i\pi n}$ vaut 1 car $n$ est un entier : conclure que $\widehat{\varphi}(2\pi-in)$ est réel.

#### Solution
D'après Q18 prolongée à $\mathbb C$,
$$\widehat{\varphi}(2\pi-in)=e^{-(2\pi-in)^2/2}$$
Or
$$(2\pi-in)^2=4\pi^2-n^2-4i\pi n$$
donc
$$e^{-(2\pi-in)^2/2}=e^{(n^2-4\pi^2)/2}\,e^{2i\pi n}$$
Comme $n\in\mathbb N$, $e^{2i\pi n}=1$, si bien que $\widehat{\varphi}(2\pi-in)=e^{(n^2-4\pi^2)/2}\in\mathbb R$ et
$$\boxed{I_n=\operatorname{Im}\,\widehat{\varphi}(2\pi-in)=0}$$

> [!METHODE]
> C'est le cœur du contre-exemple : $\widehat{\varphi}(2\pi-in)=e^{(n^2-4\pi^2)/2}\,e^{2i\pi n}$, et le choix de la fréquence $2\pi$ dans $\sin(2\pi\ln x)$ rend le facteur de phase $e^{2i\pi n}$ égal à 1 pour tout entier $n$. Attention : $\widehat{\varphi}$ ne s'annule jamais ; c'est sa **partie imaginaire** qui est nulle aux points $2\pi-in$, d'où $I_n=0$.

### Q22
> [!INDICATION]
> Pour que $g_\alpha$ soit une densité : positivité impose $|\alpha|\le 1$ (prendre $|\alpha|<1$ pour la positivité stricte) ; la masse fait intervenir $I_0$ ; les moments font intervenir $I_n$.

> [!INDICATION]
> Utiliser Q21 pour annuler $I_0$ et tous les $I_n$, et exhiber un point où $g_\alpha\neq f$ pour $\alpha\neq 0$. Compter les $\alpha$ possibles.

#### Solution
Soit $\alpha\in\,]-1,1[$. On pose $g_\alpha(0)=0$ et, pour $x>0$, $g_\alpha(x)=f(x)(1+\alpha\sin(2\pi\ln x))$. Alors :

- $g_\alpha$ est continue sur $[0,+\infty[$ : en $0$, $|g_\alpha(x)|\le(1+|\alpha|)f(x)\to 0$ ;
- $g_\alpha$ est strictement positive sur $]0,+\infty[$ car $1+\alpha\sin(2\pi\ln x)\ge 1-|\alpha|>0$ ;
- $g_\alpha$ est intégrable, majorée par $(1+|\alpha|)f$ ;
- pour tout $n\in\mathbb N$, $0\le x^ng_\alpha(x)\le(1+|\alpha|)x^nf(x)$, intégrable : tous les moments de $g_\alpha$ sont finis.

Masse :
$$\int_0^{+\infty}g_\alpha(x)\,dx=\int_0^{+\infty}f(x)\,dx+\alpha I_0=1+\alpha\cdot 0=1$$
d'après Q21. Moments : pour tout $n\in\mathbb N$,
$$\int_0^{+\infty}x^n g_\alpha(x)\,dx=m_n(f)+\alpha I_n=m_n(f)$$
**$g_\alpha$ est donc une densité sur $[0,+\infty[$, de mêmes moments que $f$.**

Si $\alpha\neq 0$, $g_\alpha\neq f$ : en $x=e^{1/4}$, $\sin(2\pi\ln x)=\sin(\pi/2)=1$ et $f(x)>0$, donc $g_\alpha(x)=(1+\alpha)f(x)\neq f(x)$. L'ensemble $]-1,1[\setminus\{0\}$ est infini non dénombrable :
$$\boxed{\forall\alpha\in\,]-1,1[\setminus\{0\},\quad g_\alpha\text{ est une densité distincte de }f\text{ et }m_n(g_\alpha)=m_n(f)\ \forall n\in\mathbb N}$$

> [!PIEGE]
> Vérifier la positivité : avec $|\alpha|>1$, $1+\alpha\sin(2\pi\ln x)$ s'annule et devient négatif, $g_\alpha$ n'est plus une densité. D'où le choix $|\alpha|<1$.

> [!METHODE]
> Sur un intervalle **non borné** ($[0,+\infty[$ ou $\mathbb R$), les moments ne déterminent plus toujours la densité : pour la log-normale, le problème des moments de Stieltjes (sur $[0,+\infty[$) est indéterminé. La famille $g_\alpha$ en est l'exemple canonique (Heyde, 1963).

#### Compléments de cours — Partie V (loi log-normale et problème des moments indéterminé)

**Loi log-normale.** Si $u=\ln x$, alors $f(x)dx=\varphi(u)du$ : $f$ est la densité de $e^Z$ où $Z\sim\mathcal N(0,1)$. Tout moment de $f$ vaut $m_n(f)=\int_{\mathbb R}e^{nu}\varphi(u)du=\widehat{\varphi}(-in)=e^{n^2/2}$ (fini, admis ici).

**Partie imaginaire et changement de variable.** Pour $z=2\pi-in$, $\operatorname{Im}\int e^{izu}\varphi(u)du=\int e^{nu}\sin(2\pi u)\varphi(u)du$ : c'est exactement $I_n$ après $u=\ln x$.

**Le point clé.** $\widehat{\varphi}(2\pi-in)=e^{-(2\pi-in)^2/2}=e^{(n^2-4\pi^2)/2}e^{2i\pi n}$ est réel car $e^{2i\pi n}=1$ ($n\in\mathbb N$), donc $I_n=0$ : la perturbation $\sin(2\pi\ln x)$ est « orthogonale » à toutes les puissances $x^n$ pour la mesure $f(x)dx$.

**Conclusion.** Les densités $f$ et $g_\alpha$, $\alpha\in\,]-1,1[\setminus\{0\}$, sont distinctes, de mêmes moments : sur $[0,+\infty[$, la suite des moments ne caractérise pas la densité. (Sur $\mathbb R$, l'introduction annonce le même phénomène.)

## Bilan

**Méthodes à retenir** :

- **Moments usuels** : $m_n(e^{-x})=n!$ (récurrence par IPP) ; gaussienne : $m_{2p+1}=0$ (parité), $m_{2p}=(2p-1)!!=\frac{(2p)!}{2^p p!}$ (IPP sur $x^{2p-1}\cdot xe^{-x^2/2}$) ; Cauchy : aucun moment d'ordre $\ge 1$ fini (Q1–Q5).
- **Stone-Weierstrass sur $[0,1]$ via Bernstein** : les identités $k\binom nk=n\binom{n-1}{k-1}$, $k(k-1)\binom nk=n(n-1)\binom{n-2}{k-2}$ donnent $\sum(k-nx)^2p_k=nx(1-x)\le n/4$ ; la masse de $Y$ est $O(1/n)$, d'où $\|B_n-f\|_\infty\to 0$ (Q6–Q11).
- **Unicité sur $[0,1]$** : moments égaux $\Rightarrow$ intégrale nulle contre toute polynomiale $\Rightarrow$ par Stone-Weierstrass et passage à la limite, $\int_0^1(f-g)^2=0$ $\Rightarrow$ $f=g$ (Q12–Q14).
- **Transformée de Fourier de la gaussienne** : continuité et dérivation sous le signe somme (dominations $\varphi$, $|t|\varphi$), IPP donnant $\widehat{\varphi}\, '=-\xi\widehat{\varphi}$, donc $\widehat{\varphi}(\xi)=e^{-\xi^2/2}$, prolongée à $\mathbb C$ (Q15–Q18).
- **Non-unicité sur $[0,+\infty[$** : densité log-normale $f$ et perturbations $g_\alpha=f(1+\alpha\sin(2\pi\ln x))$, $\alpha\in\,]-1,1[\setminus\{0\}$ ; le changement de variable $u=\ln x$ ramène tout à $\varphi$, et $I_n=\operatorname{Im}\widehat{\varphi}(2\pi-in)=0$ car $e^{2i\pi n}=1$ (Q19–Q22).

**Pré-requis à revoir** : croissance comparée et intégrabilité, coefficients binomiaux et loi binomiale, continuité uniforme (Heine), convergence uniforme et intégrale, théorèmes de continuité/dérivation sous le signe somme et convergence dominée, IPP, EDO linéaires du premier ordre, changement de variable, partie imaginaire.

**Questions classiques transposables à d'autres sujets** : Q1 (moments de l'exponentielle, Gamma), Q4 (moments de la gaussienne), Q5 (Cauchy sans moments), Q6–Q9 (moments de la binomiale), Q10–Q11 (preuve de Stone-Weierstrass), Q13–Q14 (unicité par les moments sur un segment), Q15–Q18 (transformée de Fourier par EDO), Q20–Q22 (changement de variable log et non-unicité des moments).

**Réponse au problème posé en introduction** : sur $I=[0,1]$ (segment), oui — les moments déterminent la densité (partie III) ; sur $I=[0,+\infty[$, non — la famille $g_\alpha$ fournit une infinité non dénombrable de contre-exemples (partie V).
