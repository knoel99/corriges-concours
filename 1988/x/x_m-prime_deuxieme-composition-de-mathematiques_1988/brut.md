# X M prime — Deuxième composition de mathématiques 1988 · Corrigé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | GPT-6.2 Sol | ultra · standard | non renseignée | — |
| Révision | Claude Haiku 5.5 | max · standard | 20/12/2026 | [voir le diff](https://github.com/knoel99/corriges-concours/commit/d3e02752e41c5a1340fd805d6f299f8144001fd6#diff-71fa550eedbcdb320a35a59636c4dd249cc6cef5f3204dbdc247e056abbd92a9) |

## Présentation du sujet

Cette épreuve de quatre heures étudie les fonctions au voisinage de l’origine lorsque leur dérivée est intégrable avec un poids. La partie I établit les estimations de bord. La partie II les applique à un produit scalaire pondéré et à l’orthogonalité de solutions d’équations différentielles. La partie III ramène l’équation à coefficients constants, étudie les séries obtenues et résout une équation avec second membre. Elle peut être abordée dès que les notations sont connues.

Les questions Q1 à Q27 suivent l’ordre du sujet. Le repère imprimé figure au début de chaque solution. On note $\mathcal D=C^1(]0,a],\mathbb R)$.

## Partie I

### Q1

#### Solution

**I.1.a.** Si $\gamma=0$, l’intégrale de $f'$ sur $]0,a]$ converge absolument. Pour $t>0$, le théorème fondamental de l’analyse donne

$$
f(t)=f(a)-\int_t^a f'(u)\,\mathrm du.
$$

En faisant tendre $t$ vers zéro, on obtient

$$
\boxed{\lim_{t\to0^+} f(t)=f(a)-\int_0^a f'(u)\,\mathrm du.}
$$

Le prolongement continu sur $[0,a]$ est borné, donc **$f$ est bornée sur $]0,a]$**.

### Q2

#### Solution

**I.1.b.** Pour $0<t\le a$, partons de la même identité et utilisons $t^\gamma\le u^\gamma$ sur $[t,a]$.

$$
t^\gamma |f(t)|\le a^\gamma |f(a)|+\int_0^a u^\gamma |f'(u)|\,\mathrm du.
$$

Le majorant est indépendant de $t$. **La fonction $t\mapsto t^\gamma f(t)$ est bornée.**

### Q3

#### Solution

**I.1.c.** Pour $0<t<t_0\le a$, on a de même

$$
t^\gamma |f(t)|\le t^\gamma |f(t_0)|+\int_0^{t_0} u^\gamma |f'(u)|\,\mathrm du.
$$

Pour $t_0$ fixé, le premier terme tend vers zéro quand $t\to0^+$ puisque $\gamma>0$. Le second tend vers zéro quand $t_0\to0^+$ par convergence de l’intégrale. On en déduit

$$
\boxed{\lim_{t\to0^+} t^\gamma f(t)=0.}
$$

### Q4

#### Solution

**I.1.d.** Fixons $\delta\in]0,\gamma[$ et prenons $f(t)=t^{-\gamma+\delta/2}$. Cette fonction est dans $\mathcal D$ et

$$
t^\gamma |f'(t)|=(\gamma-\delta/2)t^{-1+\delta/2}.
$$

L’exposant $-1+\delta/2$ est strictement supérieur à $-1$, ce qui assure l’intégrabilité. Le produit $t^{\gamma-\delta}f(t)$ vaut $t^{-\delta/2}$, donc

$$
\boxed{t^{\gamma-\delta}f(t)\xrightarrow[t\to0^+]{}+\infty.}
$$

### Q5

#### Solution

**I.2.a.** Notons $M$ la racine carrée de $\int_0^a u^{2\alpha} f'(u)^2\,\mathrm du$. Pour $0<s<t\le a$, Cauchy–Schwarz appliquée à $u^\alpha f'(u)$ et $u^{-\alpha}$ donne

$$
\left|\int_s^t f'(u)\,\mathrm du\right| \le M\left(\frac{t^{1-2\alpha}-s^{1-2\alpha}}{1-2\alpha}\right)^{1/2}.
$$

L’expression de droite est majorée par $M t^{1/2-\alpha}/\sqrt{1-2\alpha}$ et tend vers zéro avec $t$. Le critère de Cauchy donne **une limite finie de $f$ en $0^+$**. Toutes les constantes satisfont l’hypothèse, donc **toute valeur réelle est possible** pour cette limite.

### Q6

#### Solution

**I.2.b.** Posons $\beta=\alpha-1/2>0$. Pour $0<t<t_0\le a$, Cauchy–Schwarz donne

$$
|f(t)-f(t_0)| \le \left(\int_0^{t_0} u^{2\alpha} f'(u)^2\,\mathrm du\right)^{1/2} \left(\int_t^{t_0}u^{-2\alpha}\,\mathrm du\right)^{1/2}.
$$

L’intégrale du second facteur est au plus $t^{-2\beta}/(2\beta)$. Ainsi

$$
t^\beta |f(t)|\le t^\beta |f(t_0)|+\frac{1}{\sqrt{2\beta}}\left(\int_0^{t_0} u^{2\alpha} f'(u)^2\,\mathrm du\right)^{1/2}.
$$

On fait tendre $t$ vers zéro, puis $t_0$ vers zéro.

$$
\boxed{\lim_{t\to0^+}t^{\alpha-1/2}f(t)=0.}
$$

Pour $\delta\in]0,\beta[$, prenons $f(t)=t^{-\beta+\delta/2}$. L’intégrande $t^{2\alpha}f'(t)^2$ est $(\beta-\delta/2)^2t^{-1+\delta}$, donc intégrable. Comme $t^{\beta-\delta}f(t)=t^{-\delta/2}$, on a

$$
\boxed{t^{\beta-\delta}f(t)\xrightarrow[t\to0^+]{}+\infty.}
$$

### Q7

#### Solution

**I.2.c.** Pour $f_1(t)=\ln(1+\ln(a/t))$, le changement de variable $v=1+\ln(a/t)$ donne, lorsque $\alpha=1/2$,

$$
\int_0^a t f_1'(t)^2\,\mathrm dt=\int_1^{+\infty}\frac{\mathrm dv}{v^2}.
$$

Cette intégrale vaut $1$, alors que $f_1(t)$ tend vers $+\infty$. Pour $f_2=1$, l’intégrale vaut zéro et la limite est $1$. **Au seuil $\alpha=1/2$, l’hypothèse ne garantit ni l’existence d’une limite finie ni une limite nulle.**

### Q8

#### Solution

**I.2.d.** Pour $\delta>0$, factorisons l’intégrande en $t^\alpha f'(t)$ et $t^{-1/2+\delta}$. Cauchy–Schwarz donne

$$
\int_0^a t^{\alpha-1/2+\delta}|f'(t)|\,\mathrm dt \le \left(\int_0^a t^{2\alpha}f'(t)^2\,\mathrm dt\right)^{1/2} \left(\frac{a^{2\delta}}{2\delta}\right)^{1/2}.
$$

Au seuil $\delta=0$, choisissons la primitive sur $]0,a]$ qui s’annule en $a$ et dont la dérivée est

$$
f'(t)=\frac{t^{-\alpha-1/2}}{1+\ln(a/t)}.
$$

Avec $v=1+\ln(a/t)$, les deux intégrales se ramènent respectivement à

$$
\int_0^a t^{2\alpha}f'(t)^2\,\mathrm dt=\int_1^{+\infty}\frac{\mathrm dv}{v^2}.
$$

$$
\int_0^a t^{\alpha-1/2}f'(t)\,\mathrm dt=\int_1^{+\infty}\frac{\mathrm dv}{v}.
$$

La première converge, **la seconde diverge**. Enfin, pour $\alpha<1/2$, le choix $\delta=1/2-\alpha$ rend le poids égal à $1$. La convergence absolue de $\int_0^a f'$ rend Q1 applicable et redonne **l’existence d’une limite finie**.

## Partie II

Dans la suite, $0<\alpha<1/2$. On note $\mathcal E$ l’ensemble des $f\in\mathcal D$ pour lesquelles $\int_0^a t^{2\alpha}f(t)^2\,\mathrm dt$ converge. L’espace $\mathcal F$ est défini dans $\mathcal D$ par la convergence des deux intégrales

$$
\int_0^a t^{2\alpha-2} f(t)^2\,\mathrm dt
$$

et

$$
\int_0^a t^{2\alpha} f'(t)^2\,\mathrm dt.
$$

L’ensemble $\mathcal G$ est formé des $f\in\mathcal F$ telles que $f(a)=0$.

### Q9

#### Solution

**II.1.a.** L’inégalité $(x+y)^2\le 2x^2+2y^2$ donne la stabilité par addition pour chacune des conditions d’intégrabilité. La stabilité par multiplication par un scalaire et la présence de la fonction nulle sont immédiates. De plus,

$$
\int_0^a t^{2\alpha} f(t)^2\,\mathrm dt \le a^2\int_0^a t^{2\alpha-2} f(t)^2\,\mathrm dt.
$$

Ainsi $\mathcal E$ est un espace vectoriel et $\mathcal F$ en est un sous-espace vectoriel. Enfin, $\mathcal G$ est le noyau de l’évaluation en $a$ sur $\mathcal F$, donc **un sous-espace vectoriel de $\mathcal E$**.

### Q10

#### Solution

**II.1.b.** Pour $f,g\in\mathcal E$, Cauchy–Schwarz assure la convergence absolue de l’intégrale qui définit

$$
(f\mid g)=\int_0^a t^{2\alpha} f(t)g(t)\,\mathrm dt.
$$

La forme est bilinéaire, symétrique et positive. Si $(f\mid f)=0$, la fonction continue et positive ou nulle $t\mapsto t^{2\alpha}f(t)^2$ est identiquement nulle sur $]0,a]$. Comme le poids y est strictement positif, $f=0$. **La forme est un produit scalaire** et la norme associée vérifie

$$
\|f\|^2=\int_0^a t^{2\alpha} f(t)^2\,\mathrm dt.
$$

### Q11

#### Solution

**II.1.c.** Posons $q_n=1/2+1/n-\alpha$. Pour $f_n(t)=(a-t)t^{q_n}$, on a $f_n(a)=0$. Au voisinage de zéro, $f_n(t)=O(t^{q_n})$ et $f_n'(t)=O(t^{q_n-1})$. Les deux intégrandes de $\mathcal F$ sont donc $O(t^{-1+2/n})$ et $f_n\in\mathcal G$.

Posons $f_*(t)=(a-t)t^{1/2-\alpha}$. Cette fonction appartient à $\mathcal E$ puisque $t^{2\alpha}f_*(t)^2=(a-t)^2t$. On a

$$
\|f_n-f_*\|^2=\int_0^a (a-t)^2t\bigl(t^{1/n}-1\bigr)^2\,\mathrm dt.
$$

L’intégrande tend vers zéro et est dominé par un multiple de $(a-t)^2t$ puisque $t^{1/n}\le\max(1,a)$. Par convergence dominée, **$f_n$ converge vers $f_*$ en norme**. Or

$$
t^{2\alpha-2} f_*(t)^2=\frac{(a-t)^2}{t}.
$$

L’intégrale diverge à l’origine. Ainsi $f_*\notin\mathcal F$ et **ni $\mathcal F$ ni $\mathcal G$ ne sont fermés dans $\mathcal E$**.

### Q12

#### Solution

**II.2.a.** Fixons $\rho\in\mathbb R$ et $\lambda\ge0$, avec $\psi_\lambda\in\mathcal F$ solution de $E_\lambda$. L’équation donne

$$
t^{\alpha+1}\psi_\lambda'' =-2\alpha t^\alpha\psi_\lambda' -\lambda t^{\alpha+1}\psi_\lambda +\rho t^{\alpha-1}\psi_\lambda.
$$

Les carrés de $t^\alpha\psi_\lambda'$ et $t^{\alpha-1}\psi_\lambda$ sont intégrables puisque $\psi_\lambda\in\mathcal F$. Le carré de $t^{\alpha+1}\psi_\lambda$ l’est aussi, car ce terme est $t^2(t^{\alpha-1}\psi_\lambda)$ et $t$ est borné. Le carré du membre de gauche est donc intégrable. **L’intégrale $\int_0^a t^{2\alpha+2}\psi_\lambda''(t)^2\,\mathrm dt$ converge.**

### Q13

#### Solution

**II.2.b.** Pour $f\in\mathcal F$, posons $\chi=\psi_\lambda'f$. La dérivation donne

$$
t^{2\alpha}\chi' =(t^{\alpha+1}\psi_\lambda'')(t^{\alpha-1}f) +(t^\alpha\psi_\lambda')(t^\alpha f').
$$

Chaque facteur est de carré intégrable par Q12 ou par la définition de $\mathcal F$. Les deux produits sont intégrables en valeur absolue par Cauchy–Schwarz. Ensuite $\chi\in\mathcal D$ : $\psi_\lambda''$, donnée par $E_\lambda$, est continue sur $]0,a]$, donc $\chi'$ aussi. On applique Q3 à $\chi$ avec $\gamma=2\alpha>0$.

$$
\boxed{\lim_{t\to0^+} t^{2\alpha}\psi_\lambda'(t)f(t)=0.}
$$

### Q14

#### Solution

**II.3.a.** Posons

$$
W(t)=t^{2\alpha}\bigl(\psi_\lambda(t)\psi_\mu'(t)-\psi_\mu(t)\psi_\lambda'(t)\bigr).
$$

L’équation $E_\lambda$ donne $(t^{2\alpha}\psi_\lambda')'=t^{2\alpha}(\rho/t^2-\lambda)\psi_\lambda$, et l’équation $E_\mu$ donne la formule correspondante. En dérivant $W$, les termes en $\psi_\lambda'\psi_\mu'$ se compensent. Le terme en $\rho/t^2$ disparaît par différence. Puisque $\lambda\ne\mu$, on obtient

$$
\boxed{t^{2\alpha}\psi_\lambda(t)\psi_\mu(t)=\frac{W'(t)}{\lambda-\mu}.}
$$

### Q15

#### Solution

**II.3.b.** L’appartenance à $\mathcal G$ annule $\psi_\lambda(a)$ et $\psi_\mu(a)$, donc $W(a)=0$. Les deux termes de $W(t)$ tendent vers zéro à l’origine par Q13. On intègre Q14 sur $[\varepsilon,a]$ puis on fait tendre $\varepsilon$ vers zéro. L’intégrale converge par Q10. Il vient

$$
\boxed{(\psi_\lambda\mid\psi_\mu)=0.}
$$

## Partie III

On prend désormais $a=\pi$ et $\rho=\alpha-\alpha^2$.

### Q16

#### Solution

**III.1.a.** Pour que le changement d’inconnue $y=\theta z$ soit inversible, le multiplicateur $\theta$ doit être partout non nul. L’application de l’opérateur du second ordre à $\theta z$, en particulier à $\theta$ elle-même pour $z=1$, exige que $\theta$ soit deux fois dérivable sur l’intervalle où se fait le changement. Le coefficient de $z'$ après division par $\theta$ est $2\theta'/\theta+2\alpha/t$. S’il est constant, égal à $b$, l’équation du premier ordre sur $\theta$ impose

$$
\boxed{\theta(t)=C t^{-\alpha}\mathrm e^{bt/2}.}
$$

Ici $C\in\mathbb R\setminus\{0\}$ et $b\in\mathbb R$. Ces fonctions sont de classe $C^2$. Pour vérifier le coefficient de $z$, on observe que l’opérateur différentiel sans le terme $\lambda y$ vérifie

$$
y''+\frac{2\alpha}{t}y'-\frac{\alpha-\alpha^2}{t^2}y =t^{-\alpha}(t^\alpha y)''.
$$

En substituant $\theta$, on obtient bien une équation à coefficients constants.

$$
z''+bz'+(\lambda+b^2/4)z=0.
$$

**Le terme en $z'$ disparaît exactement lorsque $b=0$.**

La famille ci-dessus convient sur $]0,+\infty[$, comme le demande l’énoncé. La suite n’utilise que sa restriction à $]0,\pi]$.

### Q17

#### Solution

**III.1.b.** Avec $z=t^\alpha y$ (et $\lambda\ge0$, convention de II.2), l’équation devient

$$
z''+\lambda z=0.
$$

Pour $\lambda=0$, toutes ses solutions sont $z(t)=A+Bt$. Pour $\lambda>0$, ce sont $z(t)=A\cos(\sqrt\lambda\,t)+B\sin(\sqrt\lambda\,t)$. Les solutions de $E_\lambda$ s’obtiennent en multipliant ces expressions par $t^{-\alpha}$.

Pour ces solutions, $\mathcal F$ exige que $z(t)^2/t^2$ soit intégrable à l’origine, ce qui force $z(0)=0$. Réciproquement, si $z(0)=0$, alors $z(t)=O(t)$ et $z'$ est bornée. Les deux intégrandes de $\mathcal F$ sont $z^2/t^2$ et $(z'-\alpha z/t)^2$, toutes deux bornées. **Les solutions dans $\mathcal F$ sont donc celles avec $A=0$.**

Il reste à imposer $z(\pi)=0$. Pour $\lambda=0$, la seule solution dans $\mathcal G$ est nulle. Pour $\lambda>0$, une solution non nulle existe exactement quand $\sin(\sqrt\lambda\,\pi)=0$. Les valeurs sont donc

$$
\boxed{\lambda_n=n^2}
$$

pour $n\ge1$. À chacun de ces paramètres correspond la droite engendrée par $t^{-\alpha}\sin(nt)$. Les fonctions suivantes sont orthonormales par les intégrales usuelles des produits de sinus sur $[0,\pi]$.

$$
\boxed{\varphi_n(t)=\sqrt{\frac{2}{\pi}}\,t^{-\alpha}\sin(nt).}
$$

### Q18

#### Solution

**III.2.a.** Pour $f(t)=t^{-\alpha}$, le poids compense les deux facteurs $t^{-\alpha}$ dans le produit scalaire. En intégrant $\sin(nt)$, on obtient

$$
\widehat f_n=\sqrt{\frac{2}{\pi}}\int_0^\pi \sin(nt)\,\mathrm dt.
$$

$$
\boxed{\widehat f_n=\sqrt{\frac{2}{\pi}}\,\frac{1-(-1)^n}{n}.}
$$

### Q19

#### Solution

**III.2.b.** Notons $P_N$ la somme partielle jusqu’à l’indice $N$ et $M$ le nombre d’indices impairs inférieurs ou égaux à $N$. Posons

$$
S_M(t)=\sum_{j=0}^{M-1}\frac{\sin((2j+1)t)}{2j+1}.
$$

Le calcul de Q18 donne

$$
P_N(t)=\frac{4}{\pi}t^{-\alpha}S_M(t).
$$

À $t=\pi/2$, $S_M(\pi/2)$ est la somme des $M$ premiers termes de $\sum_{j\ge0}(-1)^j/(2j+1)$. En intégrant la somme géométrique $\sum_{j=0}^{M-1}(-x^2)^j$ sur $[0,1]$, on obtient la limite $\int_0^1(1+x^2)^{-1}\,\mathrm dx=\pi/4$. L’erreur en valeur absolue est au plus $1/(2M+1)$.

Sur $]0,\pi[$, le télescopage de $2\sin t\cos((2j+1)t)$ donne

$$
S_M'(t)=\frac{\sin(2Mt)}{2\sin t}.
$$

L’intégration par parties de cette expression entre $\pi/2$ et $t$ donne $S_M(t)-S_M(\pi/2)=O(1/M)$ uniformément sur tout segment de $]0,\pi[$, puisque $(2\sin t)^{-1}$ et sa dérivée sont bornées sur le segment agrandi jusqu’à $\pi/2$. Ainsi **$P_N$ converge vers $f$ sur $]0,\pi[$, uniformément sur chacun de ses segments**.

L’énoncé inclut $\pi$, mais la somme y vaut $0$, alors que $f(\pi)=\pi^{-\alpha}>0$. La convergence simple vers $f$ sur $]0,\pi]$ est donc fausse. Sur $]0,\pi[$, **la convergence vers $f$ est non uniforme**. Pour chaque $N$, on a $P_N(t)=O(t^{1-\alpha})$ quand $t\to0^+$, alors que $f(t)$ tend vers $+\infty$ : $P_N-f$ n’est pas bornée sur $]0,\pi[$, donc la convergence n’y est pas uniforme. Chaque $P_N$ est bornée sur $]0,\pi]$ (continue, nulle en $\pi$, tendant vers $0$ en $0^+$) ; une limite uniforme serait donc bornée, alors que la somme vaut $f$ sur $]0,\pi[$, non bornée. La convergence uniforme vers la somme sur $]0,\pi]$ échoue donc aussi.

### Q20

#### Solution

**III.2.c.** Fixons $N$ et $\varepsilon\in]0,\pi/2[$. D’après Q19, $P_M$ converge uniformément vers $f$ sur $[\varepsilon,\pi-\varepsilon]$. Pour $M>N$, l’orthonormalité donne

$$
\int_\varepsilon^{\pi-\varepsilon} t^{2\alpha}|P_M(t)-P_N(t)|^2\,\mathrm dt \le\sum_{n=N+1}^{M}\widehat f_n^2.
$$

On fait tendre $M$ vers l’infini, puis $\varepsilon$ vers zéro. Les carrés des coefficients sont sommables par Q18, et $f-P_N$ appartient à $\mathcal E$. Il vient

$$
\|f-P_N\|^2\le\sum_{n>N}\widehat f_n^2.
$$

Le majorant tend vers zéro. **La série converge donc vers $f$ en norme.**

### Q21

#### Solution

**III.3.a.** Pour $g(t)=t^{-2\alpha}$, l’intégrande de $\|g\|^2$ est $t^{-2\alpha}$, intégrable car $2\alpha<1$. Le changement de variable $u=nt$ donne

$$
\widehat g_n=\sqrt{\frac{2}{\pi}}\,n^{\alpha-1}\int_0^{n\pi} u^{-\alpha}\sin u\,\mathrm du.
$$

Pour $j\ge0$, posons

$$
b_j=\int_0^\pi (j\pi+v)^{-\alpha}\sin v\,\mathrm dv.
$$

L’intégrale $b_0$ est finie. Les $b_j$ sont strictement positifs, strictement décroissants et tendent vers zéro. L’intégrale jusqu’à $n\pi$ est la somme alternée des $n$ premiers $b_j$. Les $b_j$ décroissent vers zéro : le critère des séries alternées donne une limite, et toutes les sommes partielles d’indice $n\ge2$ sont comprises entre $b_0-b_1$ et $b_0$. Cette limite est donc comprise entre $b_0-b_1>0$ et $b_0$. En notant $A$ cette limite multipliée par $\sqrt{2/\pi}$, on trouve

$$
\boxed{\widehat g_n\sim A n^{\alpha-1}.}
$$

On a **$\beta=\alpha-1$ et $A>0$**.

### Q22

#### Solution

**III.3.b.** Puisque $\alpha-1>-1$, l’équivalent positif de Q21 donne **la divergence vers $+\infty$ de $\sum_{n\ge1}\widehat g_n$**. Comme $2\alpha-2<-1$, il donne aussi **la convergence de $\sum_{n\ge1}\widehat g_n^2$**.

### Q23

#### Solution

**III.4.a.** Posons $c=\sqrt{2/\pi}$. Pour tout $\varepsilon\in]0,\pi[$, tout $t\in[\varepsilon,\pi]$ et tout $n$, on a

$$
|\gamma_n\varphi_n(t)|\le c\varepsilon^{-\alpha}|\gamma_n|.
$$

La série converge normalement sur $[\varepsilon,\pi]$. Elle converge donc **simplement sur $]0,\pi]$ et uniformément sur toute partie à distance positive de zéro**.

En général, la convergence uniforme sur $]0,\pi]$ échoue. Prenons $\gamma_{2^j}=2^{-j\alpha}$ pour $j\ge2$ et les autres coefficients nuls. La série des modules converge. Au point $t_j=\pi/(2\cdot2^j)$, le terme d’indice $2^j$ a pour module $c(2/\pi)^\alpha$, indépendant de $j$. Le terme général ne tend donc pas uniformément vers zéro.

### Q24

#### Solution

**III.4.b.** Soit $k$ la somme. Le produit $K(t)=t^\alpha k(t)$ se prolonge sur $[0,\pi]$ par la série

$$
K(t)=c\sum_{n\ge1}\gamma_n\sin(nt).
$$

La convergence normale sur $[0,\pi]$ rend $K$ continue et bornée. On a donc

$$
\int_0^\pi t^{2\alpha}k(t)^2\,\mathrm dt=\int_0^\pi K(t)^2\,\mathrm dt.
$$

Cette intégrale est finie. Cependant, la définition de $\mathcal E$ exige aussi que $k$ soit de classe $C^1$. Reprenons les coefficients de Q23. Pour $t_*=\pi/2$, on a $K(t_*)=0$. Prenons $h_m=\pi/2^m$ avec $m\ge3$. À $t_*+h_m$, les sinus d’indice $2^j$ valent $\sin(\pi 2^{j-m})$. Ils sont nuls pour $j\ge m$, positifs pour $2\le j<m$, et le sinus d’indice $2^{m-1}$ vaut $1$. Par conséquent,

$$
\frac{K(t_*+h_m)-K(t_*)}{h_m} \ge\frac{c}{\pi}\,2^{m-(m-1)\alpha}.
$$

Le quotient tend vers $+\infty$ le long de cette suite. $K$ n’est pas dérivable en $t_*$, donc $k$ ne l’est pas non plus. **L’appartenance de $k$ à $\mathcal E$ n’est pas garantie.**

### Q25

#### Solution

**III.5.a.** Notons $L$ l’opérateur

$$
Ly=y''+\frac{2\alpha}{t}y'-\frac{\alpha-\alpha^2}{t^2}y.
$$

La différence $y$ de deux solutions dans $\mathcal G$ appartient à $\mathcal G$ et vérifie $Ly=0$. D’après Q16, $Z=t^\alpha y$ satisfait $Z''=0$, donc $Z(t)=A+Bt$. L’intégrabilité de $Z^2/t^2$ force $A=0$, puis $y(\pi)=0$ impose $B=0$. **Il y a au plus une solution dans $\mathcal G$.**

### Q26

#### Solution

**III.5.b.** Puisque $L\varphi_n=-n^2\varphi_n$, prenons

$$
\boxed{\beta_n=-\frac{\gamma_n}{n^2}.}
$$

Posons

$$
Z(t)=c\sum_{n\ge1}\beta_n\sin(nt).
$$

Cette série et les séries obtenues par une ou deux dérivations convergent normalement sur $[0,\pi]$. Leurs termes sont majorés en module par $c|\gamma_n|$ dans les trois cas. On a donc $Z\in C^2([0,\pi])$ et

$$
Z''(t)=c\sum_{n\ge1}\gamma_n\sin(nt).
$$

Pour $t>0$, posons $h(t)=t^{-\alpha}Z(t)$. Sur tout $[\varepsilon,\pi]$, le facteur $t^{-\alpha}$ et ses deux premières dérivées sont bornés, ce qui légitime les deux dérivations terme à terme pour la série de $h$ par la règle du produit. Enfin, Q16 identifie $Lh$ à $t^{-\alpha}Z''$. Cette dernière expression vaut $k$.

$$
\boxed{Lh=k.}
$$

### Q27

#### Solution

**III.5.c.** Tous les sinus s’annulent aux deux extrémités, donc $Z(0)=0$ et $Z(\pi)=0$. La continuité de $Z'$ sur $[0,\pi]$ donne

$$
|Z(t)|\le t\|Z'\|_\infty.
$$

Comme $h=t^{-\alpha}Z$, ses intégrandes pondérés s’écrivent

$$
t^{2\alpha-2} h(t)^2=\left(\frac{Z(t)}{t}\right)^2.
$$

$$
t^{2\alpha}h'(t)^2=\left(Z'(t)-\alpha\frac{Z(t)}{t}\right)^2.
$$

Les deux sont bornés sur $]0,\pi]$. Ainsi $h\in\mathcal F$, puis $h(\pi)=0$ entraîne $h\in\mathcal G$. **La série de Q26 fournit l’unique solution cherchée.**

## Bilan

La petitesse des intégrales sur $]0,t_0]$ donne les limites à l’origine et justifie l’annulation du terme de bord. Le changement $z=t^\alpha y$ réduit l’équation à une équation ordinaire et ramène les conditions pondérées à des conditions lisibles sur $z$. Pour les séries, l’orthonormalité contrôle la norme de $\mathcal E$, tandis que la convergence normale des séries dérivées assure la régularité requise pour résoudre l’équation.
