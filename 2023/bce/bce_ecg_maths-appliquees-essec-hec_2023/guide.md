# BCE ECG — Maths appliquées (ESSEC-HEC) 2023 · Corrigé guidé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | mistral-large-4 | high · vitesse non renseignée | non renseignée | — |
| Révision | Claude Fable 5.2 | max · standard | 12/12/2026 | [voir le diff](https://github.com/knoel99/corriges-concours/commit/ee4eb735285a50f28aa0f07ee75db3ba000769cd#diff-c5d0e7646b701ed843e10cedefbbff9c164200056a7db72a644571c84a6b0b22) |

## Présentation du sujet

Épreuve de mathématiques appliquées de la BCE, filière ECG, conception ESSEC-HEC Paris, session 2023 (code sujet 288, 4 heures, sans calculatrice, 21 questions). Le problème porte sur la **méthode de Stein** : la partie 1 construit, pour $h\in W$, une fonction $f_h$ telle que $f_h'(x)-xf_h(x)=c_h-h(x)$ et la borne ($|f_h|\leq 1$, $|f_h''|\leq 2$) ; la partie 2 en tire une majoration uniforme de la distance de Kolmogorov $d_X(x)=|F_X(x)-\Phi(x)|$ ; la partie 3 étudie un estimateur de la valeur $f(a)$ d'une densité (avec Python et pandas) ; la partie 4 applique la méthode aux sommes de variables indépendantes et démontre le résultat admis en partie 3.

Notations du sujet : $W$ est l'ensemble des fonctions $h$ de classe $C^1$ sur $\mathbb{R}$ telles que $|h'|\leq 1$, $N$ suit la loi normale centrée réduite, de fonction de répartition $\Phi$ et de densité $\varphi$, et $c_h=\mathbb{E}(h(N))$. On utilise librement : $\varphi > 0$, $\varphi$ est paire, $\varphi'(t)=-t\varphi(t)$, $\Phi'=\varphi$, $\Phi(-x)=1-\Phi(x)$, $0 < \Phi < 1$.

**Difficulté et gestion du temps.** Sujet long et progressif, où presque tous les résultats sont donnés : on peut admettre une question et poursuivre. La partie 1 est la plus technique (questions 3b et 5) ; la partie 3, largement indépendante, est la plus abordable. Compter environ 1 h 15 pour la partie 1, 45 min pour la partie 2, 1 h pour la partie 3 et 1 h pour la partie 4.

**Questions à ne pas laisser passer.** 1a, 2a, 3a, 6, 7, 8, 9a, 9b, 11, 12, 13, 16, 17a, 18, 19a, 20a et 21 : elles sont courtes et ne demandent que le cours ou un résultat donné par l'énoncé.

## Partie 1 — Transformation de Stein

On étudie l'équation de Stein $f'(x)-xf(x)=c_h-h(x)$ : la partie en construit une solution explicite $f_h$, puis la borne. Outils : intégrales généralisées, intégration par parties sur un segment, dérivation d'une intégrale fonction de sa borne.

### Q1
> [!INDICATION]
> Multiplier l'encadrement $0\leq x\leq t$ par $\varphi(t) > 0$, puis intégrer entre $x$ et $A$ : une primitive de $t\varphi(t)$ est connue grâce à la remarque de l'énoncé.

> [!INDICATION]
> Pour c), intégrer par parties sur un segment $[A,x]$ en dérivant $\Phi$ ; les encadrements de a) et b) donnent la limite du terme tout intégré.

#### Solution

a) Soit $x\geq 0$ et $t\geq x$. Comme $0\leq x\leq t$ et $\varphi(t) > 0$, on a $0\leq x\varphi(t)\leq t\varphi(t)$. On intègre sur $[x,A]$ avec $A\geq x$, en utilisant $t\varphi(t)=-\varphi'(t)$ :

$$0\leq x\int_x^A\varphi(t)\,dt\leq\int_x^A t\varphi(t)\,dt=\varphi(x)-\varphi(A)$$

Quand $A\to+\infty$, $\int_x^A\varphi(t)\,dt\to 1-\Phi(x)$ et $\varphi(A)\to 0$, donc :

$$\boxed{\forall x\geq 0,\ 0\leq x(1-\Phi(x))\leq\varphi(x)}$$

b) Soit $x\leq 0$ et $t\leq x$. Alors $t\leq x\leq 0$ et $\varphi(t) > 0$ donnent $t\varphi(t)\leq x\varphi(t)\leq 0$. On intègre sur $[A,x]$ avec $A\leq x$ :

$$\varphi(A)-\varphi(x)=\int_A^x t\varphi(t)\,dt\leq x\int_A^x\varphi(t)\,dt\leq 0$$

Quand $A\to-\infty$, $\int_A^x\varphi(t)\,dt\to\Phi(x)$ et $\varphi(A)\to 0$, donc :

$$\boxed{\forall x\leq 0,\ -\varphi(x)\leq x\Phi(x)\leq 0}$$

c) Soit $x$ réel et $A < x$. Les fonctions $\Phi$ et $t\mapsto t$ sont de classe $C^1$ ; par intégration par parties sur le segment $[A,x]$ :

$$\int_A^x\Phi(t)\,dt=x\Phi(x)-A\Phi(A)-\int_A^x t\varphi(t)\,dt=x\Phi(x)-A\Phi(A)+\varphi(x)-\varphi(A)$$

D'après b), pour $A\leq 0$, $|A\Phi(A)|\leq\varphi(A)$, donc $A\Phi(A)\to 0$ quand $A\to-\infty$, ainsi que $\varphi(A)$. L'intégrale $\int_{-\infty}^x\Phi(t)\,dt$ converge donc et :

$$\boxed{\int_{-\infty}^x\Phi(t)\,dt=x\Phi(x)+\varphi(x)}$$

De même, pour $B > x$, la dérivée de $1-\Phi$ étant $-\varphi$ :

$$\int_x^B(1-\Phi(t))\,dt=B(1-\Phi(B))-x(1-\Phi(x))+\int_x^B t\varphi(t)\,dt=B(1-\Phi(B))-x(1-\Phi(x))+\varphi(x)-\varphi(B)$$

D'après a), pour $B\geq 0$, $0\leq B(1-\Phi(B))\leq\varphi(B)$, qui tend vers $0$ quand $B\to+\infty$. L'intégrale converge et :

$$\boxed{\int_x^{+\infty}(1-\Phi(t))\,dt=-x(1-\Phi(x))+\varphi(x)}$$

> [!PIEGE]
> Au programme, l'intégration par parties ne se pratique que sur un segment : on intègre sur $[A,x]$, puis on fait tendre $A$ vers $-\infty$ en justifiant la limite de chaque terme.

### Q2
> [!INDICATION]
> a) : inégalité des accroissements finis, puis inégalité triangulaire avec $y=0$.

> [!INDICATION]
> b) : convergence absolue par comparaison à $\Phi$ ; intégration par parties sur $[A,x]$, le terme $h(A)\Phi(A)$ se contrôlant avec a) et 1b). c) : $c_h$ est une intégrale (théorème de transfert) que l'on coupe en $x$.

#### Solution

a) $h$ est de classe $C^1$ sur $\mathbb{R}$ et $|h'|\leq 1$ : l'inégalité des accroissements finis donne, pour tous réels $x$ et $y$ :

$$|h(x)-h(y)|\leq|x-y|$$

Avec $y=0$ et l'inégalité triangulaire :

$$|h(x)|\leq|h(x)-h(0)|+|h(0)|\leq|x|+|h(0)|$$

b) La fonction $t\mapsto h'(t)\Phi(t)$ est continue sur $]-\infty,x]$ et $|h'(t)\Phi(t)|\leq\Phi(t)$. Comme $\int_{-\infty}^x\Phi(t)\,dt$ converge (question 1c), l'intégrale $\int_{-\infty}^x h'(t)\Phi(t)\,dt$ est absolument convergente, donc convergente.

Pour $A < x$, par intégration par parties sur $[A,x]$ ($h$ et $\Phi$ sont de classe $C^1$) :

$$\int_A^x h'(t)\Phi(t)\,dt=h(x)\Phi(x)-h(A)\Phi(A)-\int_A^x h(t)\varphi(t)\,dt$$

D'après a) et 1b), pour $A\leq 0$ :

$$|h(A)\Phi(A)|\leq|A\Phi(A)|+|h(0)|\Phi(A)\leq\varphi(A)+|h(0)|\Phi(A)$$

Ce majorant tend vers $0$ quand $A\to-\infty$. Le membre de gauche de l'intégration par parties ayant une limite finie, $\int_A^x h(t)\varphi(t)\,dt$ en a une aussi, et :

$$\boxed{\int_{-\infty}^x h'(t)\Phi(t)\,dt=h(x)\Phi(x)-\int_{-\infty}^x h(t)\varphi(t)\,dt}$$

c) $N$ admet une espérance et $h\in W$, donc $c_h=\mathbb{E}(h(N))$ existe et, par le théorème de transfert, $c_h=\int_{-\infty}^{+\infty}h(t)\varphi(t)\,dt$. En ajoutant l'opposé de l'égalité de b) et l'égalité admise, puis par la relation de Chasles :

$$-\int_{-\infty}^x h'(t)\Phi(t)\,dt+\int_x^{+\infty}h'(t)(1-\Phi(t))\,dt=-h(x)\Phi(x)-h(x)(1-\Phi(x))+\int_{-\infty}^{+\infty}h(t)\varphi(t)\,dt$$

Le membre de droite vaut $-h(x)+c_h$, d'où :

$$\boxed{-\int_{-\infty}^x h'(t)\Phi(t)\,dt+\int_x^{+\infty}h'(t)(1-\Phi(t))\,dt=c_h-h(x)}$$

### Q3
> [!INDICATION]
> a) : dériver le quotient avec $\varphi'(x)=-x\varphi(x)$ ; pour la troisième égalité, utiliser la parité de $\varphi$ et la symétrie de $\Phi$.

> [!INDICATION]
> b) : les deux intégrales sont, à une constante près, des primitives de fonctions continues. En dérivant $f_h$, les termes en $h'(x)$ se compensent ; remplacer ensuite $\theta'$ par son expression.

> [!INDICATION]
> c) : appliquer l'égalité de b) au point $X(\omega)$, puis prendre l'espérance.

#### Solution

a) $\Phi$ et $\varphi$ sont de classe $C^\infty$ et $\varphi > 0$, donc $\theta$ est de classe $C^\infty$ sur $\mathbb{R}$. Avec $\Phi'=\varphi$ et $\varphi'(x)=-x\varphi(x)$ :

$$\theta'(x)=\frac{\varphi(x)^2+x\varphi(x)\Phi(x)}{\varphi(x)^2}=1+x\theta(x)$$

En dérivant cette relation :

$$\theta''(x)=\theta(x)+x\theta'(x)=x+(1+x^2)\theta(x)$$

Enfin, $\varphi(-x)=\varphi(x)$ et $\Phi(-x)=1-\Phi(x)$ donnent :

$$\theta(-x)\Phi(x)=\frac{(1-\Phi(x))\Phi(x)}{\varphi(x)}=\theta(x)(1-\Phi(x))$$

b) On pose $G(x)=\int_{-\infty}^x h'(t)\Phi(t)\,dt$ et $H(x)=\int_x^{+\infty}h'(t)(1-\Phi(t))\,dt$, de sorte que $f_h(x)=\theta(-x)G(x)+\theta(x)H(x)$. Par la relation de Chasles, $G(x)=G(0)+\int_0^x h'(t)\Phi(t)\,dt$ ; la fonction $h'\Phi$ étant continue sur $\mathbb{R}$, $G$ est de classe $C^1$ et $G'(x)=h'(x)\Phi(x)$. De même $H(x)=H(0)-\int_0^x h'(t)(1-\Phi(t))\,dt$, donc $H$ est de classe $C^1$ et $H'(x)=-h'(x)(1-\Phi(x))$. Comme $\theta$ et $x\mapsto\theta(-x)$ sont de classe $C^1$, **$f_h$ est de classe $C^1$ sur $\mathbb{R}$** et :

$$f_h'(x)=-\theta'(-x)G(x)+\theta'(x)H(x)+h'(x)\left[\theta(-x)\Phi(x)-\theta(x)(1-\Phi(x))\right]$$

Le crochet est nul d'après a). Avec $\theta'(-x)=1-x\theta(-x)$ et $\theta'(x)=1+x\theta(x)$ :

$$f_h'(x)=-G(x)+H(x)+x\left[\theta(-x)G(x)+\theta(x)H(x)\right]=-G(x)+H(x)+xf_h(x)$$

D'après 2c), $-G(x)+H(x)=c_h-h(x)$, donc :

$$\boxed{f_h'(x)-xf_h(x)=c_h-h(x)}$$

Ainsi $f_h'(x)=xf_h(x)+c_h-h(x)$ : $f_h'$ est somme et produit de fonctions de classe $C^1$ ($f_h$, $h$, $x\mapsto x$), donc $f_h'$ est de classe $C^1$, c'est-à-dire que **$f_h$ est de classe $C^2$ sur $\mathbb{R}$**.

c) En appliquant b) au point $X(\omega)$ pour tout $\omega$ : $f_h'(X)-Xf_h(X)=c_h-h(X)$. Comme $X$ admet une espérance et $h\in W$, $\mathbb{E}(h(X))$ existe ; la variable $f_h'(X)-Xf_h(X)$ admet donc une espérance, égale à $c_h-\mathbb{E}(h(X))=\mathbb{E}(h(N))-\mathbb{E}(h(X))$. En valeur absolue :

$$\boxed{|\mathbb{E}(h(X))-\mathbb{E}(h(N))|=|\mathbb{E}(f_h'(X)-Xf_h(X))|}$$

> [!METHODE]
> Pour dériver $x\mapsto\int_{-\infty}^x g(t)\,dt$ avec $g$ continue, on écrit l'intégrale comme une constante plus $\int_0^x g(t)\,dt$ : la dérivée est $g(x)$.

### Q4
> [!INDICATION]
> a) : remplacer les deux intégrales par leurs valeurs $(R_1)$ et regrouper les termes en $x$.

> [!INDICATION]
> b) : inégalité triangulaire dans chaque intégrale, $|h'|\leq 1$, tous les autres facteurs étant positifs.

#### Solution

a) D'après $(R_1)$, la somme étudiée vaut :

$$\theta(-x)\left(x\Phi(x)+\varphi(x)\right)+\theta(x)\left(-x(1-\Phi(x))+\varphi(x)\right)=x\left[\theta(-x)\Phi(x)-\theta(x)(1-\Phi(x))\right]+\varphi(x)\left[\theta(-x)+\theta(x)\right]$$

Le premier crochet est nul (question 3a) et, $\varphi$ étant paire, $\varphi(x)\left[\theta(-x)+\theta(x)\right]=\Phi(-x)+\Phi(x)=1$. Donc :

$$\boxed{\theta(-x)\int_{-\infty}^x\Phi(t)\,dt+\theta(x)\int_x^{+\infty}(1-\Phi(t))\,dt=1}$$

b) On a $\theta > 0$, $\Phi\geq 0$, $1-\Phi\geq 0$ et $|h'|\leq 1$. Par l'inégalité triangulaire (les intégrales sont absolument convergentes) puis a) :

$$|f_h(x)|\leq\theta(-x)\int_{-\infty}^x|h'(t)|\Phi(t)\,dt+\theta(x)\int_x^{+\infty}|h'(t)|(1-\Phi(t))\,dt\leq 1$$

$$\boxed{\forall x\in\mathbb{R},\ |f_h(x)|\leq 1}$$

### Q5
> [!INDICATION]
> a) : écrire $\theta''(x)$ et $\theta''(-x)$ avec 3a), puis réutiliser 4a).

> [!INDICATION]
> b) : dériver l'expression de $f_h'$ en fonction de $\theta'$ et des deux intégrales, obtenue en cours de route en 3b), plutôt que l'équation différentielle.

> [!INDICATION]
> c) : factoriser $\theta''(x)$ pour faire apparaître la fonction étudiée ; le signe de $\theta''$ permet ensuite de majorer comme en 4b).

#### Solution

a) Avec $\theta''(x)=x+(1+x^2)\theta(x)$, $\theta''(-x)=-x+(1+x^2)\theta(-x)$ et $(R_1)$, la somme étudiée vaut :

$$(1+x^2)\left[\theta(-x)\int_{-\infty}^x\Phi(t)\,dt+\theta(x)\int_x^{+\infty}(1-\Phi(t))\,dt\right]-x\left(x\Phi(x)+\varphi(x)\right)+x\left(-x(1-\Phi(x))+\varphi(x)\right)$$

Le crochet vaut $1$ (question 4a) et les deux derniers termes ont pour somme $-x^2\Phi(x)-x^2(1-\Phi(x))=-x^2$. Donc :

$$\boxed{\theta''(-x)\int_{-\infty}^x\Phi(t)\,dt+\theta''(x)\int_x^{+\infty}(1-\Phi(t))\,dt=1}$$

b) On a vu en 3b) que $f_h'(x)=-\theta'(-x)G(x)+\theta'(x)H(x)$, où $\theta'$, $G$ et $H$ sont de classe $C^1$. On dérive, avec $G'(x)=h'(x)\Phi(x)$ et $H'(x)=-h'(x)(1-\Phi(x))$ :

$$f_h''(x)=\theta''(-x)G(x)+\theta''(x)H(x)-h'(x)\left[\theta'(-x)\Phi(x)+\theta'(x)(1-\Phi(x))\right]$$

Or, d'après 3a) :

$$\theta'(-x)\Phi(x)+\theta'(x)(1-\Phi(x))=\Phi(x)+1-\Phi(x)-x\left[\theta(-x)\Phi(x)-\theta(x)(1-\Phi(x))\right]=1$$

$$\boxed{f_h''(x)=-h'(x)+\theta''(-x)\int_{-\infty}^x h'(t)\Phi(t)\,dt+\theta''(x)\int_x^{+\infty}h'(t)(1-\Phi(t))\,dt}$$

c) Soit $u(x)=\Phi(x)+\frac{x}{1+x^2}\varphi(x)$. La fonction $u$ est dérivable sur $\mathbb{R}$ et, avec $\varphi'(x)=-x\varphi(x)$ :

$$u'(x)=\varphi(x)\left[1+\frac{1-x^2}{(1+x^2)^2}-\frac{x^2}{1+x^2}\right]=\frac{2\varphi(x)}{(1+x^2)^2}$$

Donc $u' > 0$ : **$u$ est strictement croissante sur $\mathbb{R}$**. Comme $\Phi(x)\to 0$ et $\frac{x}{1+x^2}\varphi(x)\to 0$ quand $x\to-\infty$, $u$ tend vers $0$ en $-\infty$ (et vers $1$ en $+\infty$). Une fonction strictement croissante de limite $0$ en $-\infty$ est strictement positive : **$u > 0$ sur $\mathbb{R}$**. Or :

$$\theta''(x)=x+(1+x^2)\frac{\Phi(x)}{\varphi(x)}=\frac{1+x^2}{\varphi(x)}\,u(x)$$

donc **$\theta'' > 0$ sur $\mathbb{R}$**. Par b), l'inégalité triangulaire, $|h'|\leq 1$, la positivité de $\theta''(-x)$ et $\theta''(x)$, puis a) :

$$|f_h''(x)|\leq 1+\theta''(-x)\int_{-\infty}^x\Phi(t)\,dt+\theta''(x)\int_x^{+\infty}(1-\Phi(t))\,dt=2$$

$$\boxed{\forall x\in\mathbb{R},\ |f_h''(x)|\leq 2}$$

> [!PIEGE]
> On ne peut sortir $\theta''(x)$ et $\theta''(-x)$ des valeurs absolues qu'après avoir prouvé qu'ils sont positifs : c'est l'objet de l'étude de signe.

## Partie 2 — Majoration uniforme de la distance de Kolmogorov

On passe des fonctions régulières de $W$ aux indicatrices $h_x$, qui donnent les fonctions de répartition, en les majorant par des fonctions lissées construites avec $\gamma$. Outils : théorème de transfert, croissance de l'espérance, étude de fonction.

### Q6
> [!INDICATION]
> Quelles valeurs prend $h_x(X)$, et avec quelle probabilité vaut-elle $1$ ?

#### Solution

$h_x(X)$ ne prend que les valeurs $0$ et $1$, et $\mathbb{P}(h_x(X)=1)=\mathbb{P}(X\leq x)=F_X(x)$ : **$h_x(X)$ suit la loi de Bernoulli de paramètre $F_X(x)$**. C'est une variable finie, elle admet donc une espérance :

$$\boxed{\mathbb{E}(h_x(X))=F_X(x)}$$

En particulier $\mathbb{E}(h_x(N))=\Phi(x)$.

### Q7
> [!INDICATION]
> Une structure `if / elif / else` suffit. Pour le tracé, se demander si la fonction écrite s'applique à un tableau `numpy` entier.

#### Solution

a)

```python
def gamma(t):
    if t < 0:
        return 1
    elif t > 1:
        return 0
    else:
        return 1 - 3*t**2 + 2*t**3
```

b) La fonction `gamma` contient un test : elle ne s'applique pas directement à un tableau, on calcule donc les ordonnées point par point.

```python
import numpy as np
import matplotlib.pyplot as plt

T = np.linspace(-1, 2, 300)
Y = [gamma(t) for t in T]
plt.plot(T, Y)
plt.show()
```

> [!PIEGE]
> `plt.plot(T, gamma(T))` échoue : le test `t < 0` n'a pas de sens pour un tableau. On passe par une liste en compréhension ou par une boucle.

### Q8
> [!INDICATION]
> Seuls les points de raccord $0$ et $1$ demandent un examen : comparer les limites à gauche et à droite à la valeur.

> [!INDICATION]
> c) : revenir au taux d'accroissement de chaque côté de $1$ ; le polynôme s'annule en $1$, donc se factorise. d) : continuité de $\gamma'$ en $0$ et $1$, puis maximum de $t(1-t)$ sur $[0,1]$.

#### Solution

a) Sur $]-\infty,0[$ et sur $]1,+\infty[$, $\gamma$ est constante ; sur $]0,1[$, elle est polynomiale. Elle est donc de classe $C^1$ sur chacun de ces intervalles ouverts, donc sur $\mathbb{R}$ privé de $0$ et $1$, et continue en tout point autre que $0$ et $1$. En $0$ : $\gamma(0)=1$, la limite à gauche vaut $1$ et la limite à droite vaut $1-0+0=1$. En $1$ : $\gamma(1)=1-3+2=0$, la limite à gauche vaut $0$ et la limite à droite vaut $0$. **$\gamma$ est continue sur $\mathbb{R}$.**

b) Pour $t\in[0,1]$, $\gamma'(t)=-6t+6t^2=-6t(1-t)\leq 0$, avec égalité seulement en $0$ et $1$ : $\gamma$ est strictement décroissante sur $[0,1]$, de $\gamma(0)=1$ à $\gamma(1)=0$. Donc $\gamma(t)\in[0,1]$ pour $t\in[0,1]$ ; ailleurs $\gamma$ vaut $0$ ou $1$. **Pour tout réel $t$, $\gamma(t)\in[0,1]$.**

c) Pour $t > 1$, $\frac{\gamma(t)-\gamma(1)}{t-1}=0$. Pour $t\in[0,1[$, comme $1-3t^2+2t^3=(t-1)^2(2t+1)$ :

$$\frac{\gamma(t)-\gamma(1)}{t-1}=(t-1)(2t+1)\xrightarrow[t\to 1^-]{}0$$

Les limites à gauche et à droite du taux d'accroissement sont égales à $0$ : **$\gamma$ est dérivable en $1$ et $\gamma'(1)=0$.**

d) $\gamma'$ vaut $0$ sur $]-\infty,0]$ et sur $[1,+\infty[$ (avec $\gamma'(0)=0$ admis et $\gamma'(1)=0$), et $-6t(1-t)$ sur $]0,1[$. Comme $-6t(1-t)$ tend vers $0$ quand $t\to 0^+$ et quand $t\to 1^-$, $\gamma'$ est continue en $0$ et en $1$, donc sur $\mathbb{R}$ : **$\gamma$ est de classe $C^1$ sur $\mathbb{R}$.** Pour $t\in[0,1]$, $t(1-t)=\frac14-\left(t-\frac12\right)^2\leq\frac14$, donc $|\gamma'(t)|=6t(1-t)\leq\frac32$ ; ailleurs $\gamma'(t)=0$.

$$\boxed{\forall t\in\mathbb{R},\ |\gamma'(t)|\leq\frac32}$$

### Q9
> [!INDICATION]
> a) : distinguer $y\leq x$ et $y > x$. b) : croissance de l'espérance, puis ajouter et retrancher un même terme.

> [!INDICATION]
> c) : théorème de transfert, en repérant où $k_x$ vaut $1$ et où elle vaut $0$.

> [!INDICATION]
> d) : dériver la composée ; appliquer la définition de $M_X$ à $g$, et majorer $k_x\varphi$ par une constante sur $[x,x+t]$.

#### Solution

a) Si $y\leq x$, alors $\frac{y-x}{t}\leq 0$, donc $k_x(y)=1=h_x(y)$ (car $\gamma=1$ sur $]-\infty,0]$). Si $y > x$, alors $h_x(y)=0\leq k_x(y)$ puisque $\gamma\geq 0$. Dans tous les cas $h_x(y)\leq k_x(y)$.

b) D'après a), $h_x(X)\leq k_x(X)$ ; par croissance de l'espérance, $\mathbb{E}(h_x(X))\leq\mathbb{E}(k_x(X))$. On retranche $\mathbb{E}(h_x(N))$, puis on ajoute et retranche $\mathbb{E}(k_x(N))$ :

$$\mathbb{E}(h_x(X))-\mathbb{E}(h_x(N))\leq\mathbb{E}(k_x(X))-\mathbb{E}(k_x(N))+\mathbb{E}(k_x(N))-\mathbb{E}(h_x(N))$$

c) $k_x$ est continue et bornée ; par le théorème de transfert, $\mathbb{E}(k_x(N))=\int_{-\infty}^{+\infty}k_x(u)\varphi(u)\,du$. Or $k_x(u)=1$ si $u\leq x$ et $k_x(u)=0$ si $u\geq x+t$ (car alors $\frac{u-x}{t}\geq 1$). Donc :

$$\mathbb{E}(k_x(N))=\Phi(x)+\int_x^{x+t}k_x(u)\varphi(u)\,du$$

Comme $\mathbb{E}(h_x(N))=\Phi(x)$ (question 6) :

$$\boxed{\mathbb{E}(k_x(N))-\mathbb{E}(h_x(N))=\int_x^{x+t}k_x(u)\varphi(u)\,du}$$

d) $g(u)=\frac{2t}{3}\gamma\!\left(\frac{u-x}{t}\right)$ est de classe $C^1$ sur $\mathbb{R}$ (composée de $\gamma$, de classe $C^1$, et d'une fonction affine) et :

$$|g'(u)|=\frac23\left|\gamma'\!\left(\frac{u-x}{t}\right)\right|\leq\frac23\times\frac32=1$$

Donc **$g\in W$**. Par définition de $M_X$, $|\mathbb{E}(g(X))-\mathbb{E}(g(N))|\leq M_X$, soit par linéarité :

$$\mathbb{E}(k_x(X))-\mathbb{E}(k_x(N))\leq\frac{3}{2t}M_X$$

Par ailleurs $0\leq k_x\leq 1$ et $0 < \varphi\leq\frac{1}{\sqrt{2\pi}}$, donc :

$$\int_x^{x+t}k_x(u)\varphi(u)\,du\leq\frac{t}{\sqrt{2\pi}}$$

Avec b) et c), et puisque $\sqrt{2\pi}\geq 2$ (car $2\pi\geq 4$) :

$$\boxed{\mathbb{E}(h_x(X))-\mathbb{E}(h_x(N))\leq\frac{3}{2t}M_X+\frac{t}{\sqrt{2\pi}}\leq\frac{3}{2t}M_X+\frac{t}{2}}$$

### Q10
> [!INDICATION]
> Les deux majorations sont vraies pour tout $t > 0$ : on choisit le $t$ qui rend le majorant le plus petit.

> [!INDICATION]
> Conclure avec la question 6, appliquée à $X$ et à $N$.

#### Solution

On note $\psi(t)=\frac{3}{2t}M_X+\frac{t}{2}$ pour $t > 0$ ; $M_X\geq 0$ car il majore une valeur absolue. Les deux inégalités précédentes (question 9d et inégalité admise) valent pour tout $t > 0$, donc :

$$\forall t > 0,\ |\mathbb{E}(h_x(X))-\mathbb{E}(h_x(N))|\leq\psi(t)$$

Si $M_X > 0$ : $\psi'(t)=\frac{t^2-3M_X}{2t^2}$, donc $\psi$ décroît sur $]0,\sqrt{3M_X}]$ et croît sur $[\sqrt{3M_X},+\infty[$. Son minimum est atteint en $t_0=\sqrt{3M_X}$ et vaut :

$$\psi(t_0)=\frac{3M_X}{2\sqrt{3M_X}}+\frac{\sqrt{3M_X}}{2}=\sqrt{3M_X}$$

Si $M_X=0$ : $\psi(t)=\frac{t}{2}$ tend vers $0=\sqrt{3M_X}$ quand $t\to 0^+$. Dans les deux cas :

$$|\mathbb{E}(h_x(X))-\mathbb{E}(h_x(N))|\leq\sqrt{3M_X}$$

D'après la question 6, $\mathbb{E}(h_x(X))=F_X(x)$ et $\mathbb{E}(h_x(N))=\Phi(x)$, d'où :

$$\boxed{\forall x\in\mathbb{R},\ d_X(x)\leq\sqrt{3M_X}}$$

> [!METHODE]
> Une majoration vraie pour toute valeur d'un paramètre $t > 0$ s'optimise : on étudie le majorant comme fonction de $t$ et on prend son minimum.

## Partie 3 — Estimation d'une densité

Partie statistique : $f_n$ est la proportion d'observations proches de $a$, rapportée à la longueur $2h_n$ de la fenêtre. Outils : loi binomiale, taux d'accroissement, formule de Taylor-Young, quantiles de la loi normale, pandas.

### Q11
> [!INDICATION]
> a) : `pd.read_csv` renvoie un tableau dont on extrait une colonne par son nom. b) : la condition traduit l'appartenance de $X_i$ à l'intervalle $]a-h,a+h]$ ; relire la définition de $f_n$ pour le dénominateur.

#### Solution

a)

```python
données = pd.read_csv('stats.csv')
échantillon = données['salaire']
```

b) On compte les valeurs situées dans $]a-h,a+h]$ (inégalité stricte à gauche, large à droite), puis on divise par $2nh$ ; `numpy` est supposé importé sous le nom `np`.

```python
a = float(input('a='))
n = échantillon.count()
h = 1 / np.sqrt(n)
C = 0
for i in range(n):
    if échantillon[i] > a - h and échantillon[i] <= a + h:
        C += 1
print(C / (2 * n * h))
```

### Q12
> [!INDICATION]
> Écrire $C_n$ comme une somme de variables indicatrices indépendantes ; la probabilité de succès s'exprime avec $F$.

#### Solution

Pour $i\in\llbracket 1,n\rrbracket$, on note $B_i$ la variable qui vaut $1$ si $X_i\in\,]a-h_n,a+h_n]$ et $0$ sinon. Les $X_i$ étant indépendantes et de même loi que $X$, les $B_i$ sont des variables de Bernoulli indépendantes de même paramètre :

$$\boxed{p_n=\mathbb{P}(a-h_n < X\leq a+h_n)=F(a+h_n)-F(a-h_n)}$$

Comme $C_n=\sum_{i=1}^n B_i$, **$C_n$ suit la loi binomiale de paramètres $(n,p_n)$**. La variable $f_n=\frac{C_n}{2nh_n}$ est finie, donc admet une espérance, et $\mathbb{E}(C_n)=np_n$ donne :

$$\boxed{\mathbb{E}(f_n)=\frac{np_n}{2nh_n}=\frac{F(a+h_n)-F(a-h_n)}{2h_n}}$$

### Q13
> [!INDICATION]
> a) : faire apparaître deux taux d'accroissement de $F$ en $a$.

> [!INDICATION]
> b) : variance d'une loi binomiale, puis isoler le facteur $\frac{p_n}{2h_n}$, dont on connaît la limite.

#### Solution

a) $f$ est continue en $a$, donc $F$ est dérivable en $a$ et $F'(a)=f(a)$. On écrit :

$$\mathbb{E}(f_n)=\frac12\left[\frac{F(a+h_n)-F(a)}{h_n}+\frac{F(a-h_n)-F(a)}{-h_n}\right]$$

Comme $h_n\to 0$ avec $h_n\neq 0$, chacun des deux taux d'accroissement tend vers $F'(a)=f(a)$ :

$$\boxed{\lim_{n\to+\infty}\mathbb{E}(f_n)=f(a)}$$

b) $f_n$ est finie, donc admet une variance, et $\mathbb{V}(C_n)=np_n(1-p_n)$ donne :

$$\mathbb{V}(f_n)=\frac{np_n(1-p_n)}{4n^2h_n^2}=\frac{p_n}{2h_n}\times(1-p_n)\times\frac{1}{2nh_n}$$

Or $\frac{p_n}{2h_n}=\mathbb{E}(f_n)\to f(a)$, $0\leq 1-p_n\leq 1$ et $\frac{1}{2nh_n}\to 0$ puisque $nh_n\to+\infty$. Donc $0\leq\mathbb{V}(f_n)\leq\frac{\mathbb{E}(f_n)}{2nh_n}$ et, par encadrement :

$$\boxed{\lim_{n\to+\infty}\mathbb{V}(f_n)=0}$$

> [!METHODE]
> Espérance qui tend vers $f(a)$ et variance qui tend vers $0$ : le risque quadratique de $f_n$ tend vers $0$, donc $f_n$ est un estimateur convergent de $f(a)$.

### Q14
> [!INDICATION]
> a) : écrire la formule de Taylor-Young en $a+h_n$ et en $a-h_n$, puis soustraire.

> [!INDICATION]
> c) : exprimer $C_n$ en fonction de $D_n$ et remplacer $2h_n$ par son expression en $\theta_n$. Pour la seconde limite, écrire $o(h_n^2)=h_n^2\varepsilon_n$ et faire apparaître $nh_n^3$.

#### Solution

a) $F$ est de classe $C^2$ au voisinage de $a$ et $F'(a)=f(a)$ ; la formule de Taylor-Young à l'ordre 2 donne, quand $h\to 0$ :

$$F(a+h)=F(a)+hf(a)+\frac{h^2}{2}F''(a)+o(h^2)$$

On l'applique avec $h=h_n$ et $h=-h_n$ (tous deux de limite nulle) et on soustrait : les termes d'ordre $0$ et $2$ se simplifient. Comme $\theta_n^2=2h_nf(a)$ :

$$\boxed{p_n=2h_nf(a)+o(h_n^2)=\theta_n^2+o(h_n^2)}$$

b) Comme $f(a) > 0$ et $h_n\to 0$ :

$$\frac{p_n}{2h_nf(a)}=1+\frac{o(h_n^2)}{2h_nf(a)}=1+o(h_n)\xrightarrow[n\to+\infty]{}1$$

Donc $p_n\sim 2h_nf(a)$. Par suite $np_n\sim 2f(a)\,nh_n$, qui tend vers $+\infty$ car $f(a) > 0$ et $nh_n\to+\infty$ :

$$\boxed{\lim_{n\to+\infty}np_n=+\infty}$$

c) On a $C_n=\sigma_nD_n+np_n$ et $\frac{1}{2h_n}=\frac{f(a)}{\theta_n^2}$, donc :

$$f_n-f(a)=\frac{\sigma_nD_n+np_n}{2nh_n}-f(a)=\frac{f(a)}{\theta_n^2}\left(\frac{\sigma_n}{n}D_n+p_n-\theta_n^2\right)$$

En multipliant par $\frac{\theta_n\sqrt n}{f(a)}$ :

$$\boxed{\hat f_n=\frac{\sigma_n}{\theta_n\sqrt n}D_n+\sqrt n\left(\frac{p_n}{\theta_n}-\theta_n\right)}$$

Première limite : $p_n\sim 2h_nf(a)$ donne $p_n\to 0$, donc $1-p_n\to 1$, et :

$$\frac{\sigma_n}{\theta_n\sqrt n}=\sqrt{\frac{p_n}{2h_nf(a)}(1-p_n)}\xrightarrow[n\to+\infty]{}1$$

Seconde limite : d'après a), $p_n-\theta_n^2=h_n^2\varepsilon_n$ avec $\varepsilon_n\to 0$, donc :

$$\sqrt n\left(\frac{p_n}{\theta_n}-\theta_n\right)=\frac{\sqrt n\,h_n^2\,\varepsilon_n}{\sqrt{2h_nf(a)}}=\frac{\varepsilon_n\sqrt{nh_n^3}}{\sqrt{2f(a)}}\xrightarrow[n\to+\infty]{}0$$

car $nh_n^3\to 0$.

### Q15
> [!INDICATION]
> a) : élever $\hat f_n$ au carré ; l'inégalité proposée se ramène à un encadrement de $\hat f_n$ par deux quantiles opposés.

> [!INDICATION]
> b) : lire l'inégalité de a) comme une inéquation du second degré d'inconnue $f(a)$.

#### Solution

a) Comme $\theta_n^2=2h_nf(a)$ :

$$\hat f_n^{\,2}=\frac{\theta_n^2\,n}{f(a)^2}(f_n-f(a))^2=\frac{2nh_n}{f(a)}(f_n-f(a))^2$$

Puisque $f(a) > 0$ et $nh_n > 0$ :

$$\hat f_n^{\,2}\leq\eta_\alpha\iff(f_n-f(a))^2\leq\frac{\eta_\alpha}{2nh_n}f(a)\iff(f(a))^2-\left(2f_n+\frac{\eta_\alpha}{2nh_n}\right)f(a)+f_n^2\leq 0$$

Comme $1-\frac{\alpha}{2} > \frac12$, on a $t_\alpha > 0$, donc $\hat f_n^{\,2}\leq t_\alpha^2$ équivaut à $-t_\alpha\leq\hat f_n\leq t_\alpha$. Le résultat admis donne, avec $\Phi(t_\alpha)=1-\frac{\alpha}{2}$ et $\Phi(-t_\alpha)=\frac{\alpha}{2}$ :

$$\lim_{n\to+\infty}\mathbb{P}(-t_\alpha\leq\hat f_n\leq t_\alpha)=\Phi(t_\alpha)-\Phi(-t_\alpha)=1-\alpha$$

$$\boxed{\lim_{n\to+\infty}\mathbb{P}\left((f(a))^2-\left(2f_n+\frac{\eta_\alpha}{2nh_n}\right)f(a)+f_n^2\leq 0\right)=1-\alpha}$$

b) On pose $b_n=f_n+\frac{\eta_\alpha}{4nh_n}$. Comme $b_n\geq f_n\geq 0$, on a $b_n^2-f_n^2\geq 0$ et $\Delta_n$ est bien défini. Pour tout réel $z$ :

$$z^2-\left(2f_n+\frac{\eta_\alpha}{2nh_n}\right)z+f_n^2=(z-b_n)^2-\Delta_n^2$$

Cette quantité est négative ou nulle si et seulement si $|z-b_n|\leq\Delta_n$, c'est-à-dire $z\in[b_n-\Delta_n,b_n+\Delta_n]$. Avec $z=f(a)$, l'événement de a) est donc l'événement « $f(a)\in[b_n-\Delta_n,b_n+\Delta_n]$ » :

$$\boxed{\lim_{n\to+\infty}\mathbb{P}\left(f(a)\in\left[f_n+\frac{\eta_\alpha}{4nh_n}-\Delta_n,\ f_n+\frac{\eta_\alpha}{4nh_n}+\Delta_n\right]\right)=1-\alpha}$$

C'est un intervalle de confiance asymptotique de $f(a)$ au niveau de confiance $1-\alpha$.

> [!METHODE]
> Intervalle de confiance asymptotique : partir d'une convergence en loi vers $N$, encadrer par les quantiles $\pm t_\alpha$, puis résoudre l'inégalité par rapport au paramètre inconnu.

## Partie 4 — Convergence « uniforme » en loi vers la loi normale

On applique la partie 1 à une somme de variables indépendantes, en comparant $S_n$ à $Y_k=S_n-X_k$, indépendante de $X_k$. Outils : lemme des coalitions, accroissements finis, résultats $(R_2)$ et $(R_3)$.

### Q16
> [!INDICATION]
> a) : $Y_k$ ne dépend pas de $X_k$ ; lemme des coalitions, puis espérance d'un produit de variables indépendantes.

> [!INDICATION]
> b) : utiliser que $X_k$ est centrée. c) : soustraire les deux égalités obtenues.

#### Solution

a) $Y_k=\sum_{j\neq k}X_j$ est fonction des $X_j$ pour $j\neq k$ : par le lemme des coalitions, $X_k$ et $Y_k$ sont indépendantes, donc $X_k^2$ et $f'(Y_k)$ aussi. Ces deux variables admettent une espérance, donc :

$$\mathbb{E}\left(X_k^2f'(Y_k)\right)=\mathbb{E}(X_k^2)\,\mathbb{E}(f'(Y_k))=v_k\,\mathbb{E}(f'(Y_k))$$

Par linéarité, puis avec $\sum_{k=1}^n v_k=1$ :

$$\sum_{k=1}^n v_k\mathbb{E}(f'(S_n)-f'(Y_k))+\sum_{k=1}^n\mathbb{E}\left(X_k^2f'(Y_k)\right)=\sum_{k=1}^n v_k\,\mathbb{E}(f'(S_n))=\mathbb{E}(f'(S_n))$$

b) $X_k$ et $f(Y_k)$ sont indépendantes, admettent une espérance ($f$ est bornée) et $X_k$ est centrée, donc $\mathbb{E}(X_kf(Y_k))=\mathbb{E}(X_k)\mathbb{E}(f(Y_k))=0$. Par linéarité de l'espérance, et comme $\sum_{k=1}^n X_k=S_n$ :

$$\sum_{k=1}^n\mathbb{E}\left(X_k\left[f(S_n)-f(Y_k)\right]\right)=\sum_{k=1}^n\mathbb{E}(X_kf(S_n))=\mathbb{E}(S_nf(S_n))$$

c) On retranche l'égalité de b) à celle de a) et on regroupe les deux dernières sommes par linéarité :

$$\boxed{\mathbb{E}(f'(S_n)-S_nf(S_n))=\sum_{k=1}^n v_k\mathbb{E}(f'(S_n)-f'(Y_k))+\sum_{k=1}^n\mathbb{E}\left(X_k\left[X_kf'(Y_k)-(f(S_n)-f(Y_k))\right]\right)}$$

### Q17
> [!INDICATION]
> a) : reconnaître en $bf'(a+tb)$ la dérivée de $t\mapsto f(a+tb)$.

> [!INDICATION]
> b) : accroissements finis pour $f'$, dont la dérivée est bornée.

> [!INDICATION]
> c) : appliquer b) avec $a=Y_k$ et $b=X_k$. Pour $(R_3)$, il faut un majorant valable pour toute $h\in W$ : choisir $f=f_h$ et vérifier ses propriétés avec la partie 1.

#### Solution

a) La fonction $t\mapsto f(a+tb)$ est de classe $C^1$ sur $[0,1]$, de dérivée $t\mapsto bf'(a+tb)$, donc $\int_0^1 bf'(a+tb)\,dt=f(a+b)-f(a)$. Comme $\int_0^1 bf'(a)\,dt=bf'(a)$, par linéarité de l'intégrale :

$$\boxed{bf'(a)-(f(a+b)-f(a))=\int_0^1 b\left(f'(a)-f'(a+tb)\right)dt}$$

b) $f'$ est de classe $C^1$ et $|f''|\leq 2$ : par l'inégalité des accroissements finis, $|f'(a)-f'(a+tb)|\leq 2t|b|$ pour $t\in[0,1]$. Donc :

$$\left|bf'(a)-(f(a+b)-f(a))\right|\leq\int_0^1|b|\times 2t|b|\,dt=b^2$$

c) On part de 16c) avec l'inégalité triangulaire et $|\mathbb{E}(Z)|\leq\mathbb{E}(|Z|)$. D'une part $S_n=Y_k+X_k$, donc par l'inégalité des accroissements finis appliquée à $f'$ : $|f'(S_n)-f'(Y_k)|\leq 2|X_k|$. D'autre part, b) avec $a=Y_k$ et $b=X_k$ donne $|X_kf'(Y_k)-(f(S_n)-f(Y_k))|\leq X_k^2$. Par croissance de l'espérance ($X_k$ admet un moment d'ordre 3) :

$$\boxed{|\mathbb{E}(f'(S_n)-S_nf(S_n))|\leq 2\sum_{k=1}^n v_k\mathbb{E}(|X_k|)+\sum_{k=1}^n\mathbb{E}(|X_k|^3)}$$

On note $M$ ce majorant. Soit $h\in W$. La fonction $f_h$ est de classe $C^2$ (question 3b), $|f_h|\leq 1$ (question 4b) et $|f_h''|\leq 2$ (question 5c) : on peut prendre $f=f_h$ ci-dessus. Comme $S_n$ admet une espérance, la question 3c) donne alors :

$$|\mathbb{E}(h(S_n))-\mathbb{E}(h(N))|=|\mathbb{E}(f_h'(S_n)-S_nf_h(S_n))|\leq M$$

$M$ ne dépend pas de $h$ : on peut appliquer $(R_2)$ à $X=S_n$ avec $M_{S_n}=M$, d'où, pour tout réel $x$ :

$$\boxed{d_{S_n}(x)\leq\sqrt{3\left(2\sum_{k=1}^n v_k\mathbb{E}(|X_k|)+\sum_{k=1}^n\mathbb{E}(|X_k|^3)\right)}}$$

> [!PIEGE]
> $(R_2)$ demande un majorant indépendant de $h$ : il faut dire explicitement que $f_h$ vérifie les hypothèses imposées à $f$, ce qui mobilise les questions 3, 4 et 5.

### Q18
> [!INDICATION]
> a) : vérifier une à une les hypothèses de la partie 4 (indépendance, centrage, moment d'ordre 3, somme des $v_k$).

> [!INDICATION]
> b) : le majorant ne dépend pas de $x$ ; reconnaître en $S_n$ une somme centrée réduite.

#### Solution

a) Les variables $X_1,\dots,X_n$ sont indépendantes (chaque $X_k$ est fonction de la seule $Z_k$), centrées, et admettent un moment d'ordre 3 comme les $Z_k$. De plus $s_2=\mathbb{V}(Z_k)=\sigma^2$, donc :

$$v_k=\mathbb{E}(X_k^2)=\frac{s_2}{\sigma^2n}=\frac1n$$

et $\sum_{k=1}^n v_k=1$ : les hypothèses de $(R_3)$ sont vérifiées. On a $\mathbb{E}(|X_k|)=\frac{s_1}{\sigma\sqrt n}$ et $\mathbb{E}(|X_k|^3)=\frac{s_3}{\sigma^3n\sqrt n}$, donc :

$$2\sum_{k=1}^n v_k\mathbb{E}(|X_k|)+\sum_{k=1}^n\mathbb{E}(|X_k|^3)=\frac{2s_1}{\sigma\sqrt n}+\frac{s_3}{\sigma^3\sqrt n}=\frac{2\sigma^2s_1+s_3}{\sigma^3\sqrt n}$$

$$\boxed{d_{S_n}(x)\leq\sqrt{3\,\frac{2\sigma^2s_1+s_3}{\sigma^3\sqrt n}}}$$

b) Le majorant $\delta_n=\sqrt{3\,\frac{2\sigma^2s_1+s_3}{\sigma^3\sqrt n}}$ ne dépend pas de $x$ et tend vers $0$ quand $n\to+\infty$ : **$(S_n)_{n\geq 1}$ converge uniformément en loi vers $N$**, donc converge en loi vers $N$ (résultat admis). Comme $S_n=\frac{1}{\sigma\sqrt n}\sum_{k=1}^n(Z_k-\mathbb{E}(Z_k))$ est la somme centrée réduite de $Z_1,\dots,Z_n$, indépendantes, de même loi et de variance $\sigma^2$ non nulle, **le théorème central limite** donnait directement cette convergence en loi.

### Q19
> [!INDICATION]
> a) : $|Z_k-p_n|$ ne prend que deux valeurs ; exprimer $p_n(1-p_n)$ avec $\sigma_n$.

> [!INDICATION]
> c) : $d_X$ ne dépend que de la loi de $X$ ; chercher la loi de $\sum Z_k$, puis les limites de $\frac{\sigma_n}{n}$ et de $\sigma_n$.

#### Solution

a) $|Z_k-p_n|$ vaut $1-p_n$ avec la probabilité $p_n$ et $p_n$ avec la probabilité $1-p_n$. Donc, avec $p_n(1-p_n)=\frac{\sigma_n^2}{n}$ :

$$\mathbb{E}(|X_k|)=\frac{2p_n(1-p_n)}{\sigma_n}=\frac{2\sigma_n}{n}$$

De même, comme $(1-p_n)^2+p_n^2\leq\left((1-p_n)+p_n\right)^2=1$ :

$$\mathbb{E}(|Z_k-p_n|^3)=p_n(1-p_n)\left[(1-p_n)^2+p_n^2\right]\leq p_n(1-p_n)=\frac{\sigma_n^2}{n}$$

$$\boxed{\mathbb{E}(|X_k|^3)\leq\frac{1}{n\sigma_n}\leq\frac{2}{n\sigma_n}}$$

b) Les $X_k$ sont indépendantes, centrées ($\mathbb{E}(Z_k)=p_n$), finies, et $v_k=\frac{\mathbb{V}(Z_k)}{\sigma_n^2}=\frac1n$, donc $\sum_{k=1}^n v_k=1$ : $(R_3)$ s'applique. D'après a) :

$$2\sum_{k=1}^n v_k\mathbb{E}(|X_k|)+\sum_{k=1}^n\mathbb{E}(|X_k|^3)\leq\frac{4\sigma_n}{n}+\frac{2}{\sigma_n}=4\left(\frac{\sigma_n}{n}+\frac{1}{2\sigma_n}\right)$$

$$\boxed{d_{S_n}(x)\leq 2\sqrt{3\left(\frac{\sigma_n}{n}+\frac{1}{2\sigma_n}\right)}}$$

c) On suppose $p_n\in\,]0,1[$ pour que le quotient ait un sens. Ici $S_n=\frac{1}{\sigma_n}\left(\sum_{k=1}^n Z_k-np_n\right)$ et $\sum_{k=1}^n Z_k$ suit la loi binomiale $(n,p_n)$ : $T_n^*=\frac{T_n-np_n}{\sqrt{np_n(1-p_n)}}$ a la même loi que $S_n$, donc la même fonction de répartition, et pour tout réel $x$ :

$$d_{T_n^*}(x)=d_{S_n}(x)\leq\delta_n=2\sqrt{3\left(\frac{\sigma_n}{n}+\frac{1}{2\sigma_n}\right)}$$

Or $\frac{\sigma_n}{n}=\sqrt{\frac{p_n(1-p_n)}{n}}\leq\frac{1}{2\sqrt n}\to 0$, et $\sigma_n=\sqrt{np_n(1-p_n)}\to+\infty$ puisque $np_n\to+\infty$ et $1-p_n\to 1$. Donc $\delta_n\to 0$ : **$(T_n^*)_{n\geq 1}$ converge uniformément en loi vers $N$.**

### Q20
> [!INDICATION]
> a) : résoudre l'inégalité $\alpha X+\beta\leq x$ par rapport à $X$, en surveillant le signe de $\alpha$.

> [!INDICATION]
> b) : appliquer a) ; le point où l'on évalue $d_{V_n}$ dépend de $n$, c'est là que l'uniformité sert. c) : continuité de $\Phi$.

#### Solution

a) Comme $\alpha > 0$ :

$$F_{\alpha X+\beta}(x)=\mathbb{P}\left(X\leq\frac{x-\beta}{\alpha}\right)=F_X\!\left(\frac{x-\beta}{\alpha}\right)$$

De même $F_{\alpha N+\beta}(x)=\Phi\!\left(\frac{x-\beta}{\alpha}\right)$. Par différence :

$$\boxed{|F_{\alpha X+\beta}(x)-F_{\alpha N+\beta}(x)|=d_X\!\left(\frac{x-\beta}{\alpha}\right)}$$

b) Soit $(\delta_n)$ une suite de limite nulle telle que $d_{V_n}(y)\leq\delta_n$ pour tout $n$ et tout réel $y$. D'après a) avec $X=V_n$, $\alpha=a_n > 0$ et $\beta=b_n$ :

$$\left|\mathbb{P}(a_nV_n+b_n\leq x)-\mathbb{P}(a_nN+b_n\leq x)\right|=d_{V_n}\!\left(\frac{x-b_n}{a_n}\right)\leq\delta_n$$

Par encadrement :

$$\boxed{\lim_{n\to+\infty}\left(\mathbb{P}(a_nV_n+b_n\leq x)-\mathbb{P}(a_nN+b_n\leq x)\right)=0}$$

c) $\mathbb{P}(a_nN+b_n\leq x)=\Phi\!\left(\frac{x-b_n}{a_n}\right)$. Comme $\frac{x-b_n}{a_n}\to\frac{x-b}{a}$ ($a > 0$) et que $\Phi$ est continue :

$$\lim_{n\to+\infty}\mathbb{P}(a_nN+b_n\leq x)=\Phi\!\left(\frac{x-b}{a}\right)=\mathbb{P}(aN+b\leq x)$$

En ajoutant la limite de b) : pour tout réel $x$, $\mathbb{P}(a_nV_n+b_n\leq x)\to\mathbb{P}(aN+b\leq x)$. La fonction de répartition de $a_nV_n+b_n$ converge en tout point vers celle de $aN+b$ (continue sur $\mathbb{R}$) : **$(a_nV_n+b_n)_{n\geq 1}$ converge en loi vers $aN+b$**, qui suit **la loi normale d'espérance $b$ et de variance $a^2$**.

> [!PIEGE]
> La convergence en loi simple de $(V_n)$ ne suffirait pas en b) : on évalue la fonction de répartition en un point $\frac{x-b_n}{a_n}$ qui change avec $n$.

### Q21
> [!INDICATION]
> a) : question 19c), avec la loi de $C_n$ et les limites de la question 14. b) : écrire $\hat f_n$ sous la forme $a_nD_n+b_n$.

#### Solution

a) $C_n$ suit la loi binomiale $(n,p_n)$ (question 12) avec $p_n\in\,]0,1[$, $p_n\to 0$ (car $p_n\sim 2h_nf(a)$ et $h_n\to 0$) et $np_n\to+\infty$ (question 14b). D'après la question 19c), **$D_n=\frac{C_n-np_n}{\sigma_n}$ converge uniformément en loi vers $N$**.

b) D'après la question 14c), $\hat f_n=a_nD_n+b_n$ avec $a_n=\frac{\sigma_n}{\theta_n\sqrt n} > 0$, $a_n\to 1$ et $b_n=\sqrt n\left(\frac{p_n}{\theta_n}-\theta_n\right)\to 0$. La question 20 (avec $V_n=D_n$, $a=1 > 0$, $b=0$) montre que **$(\hat f_n)_{n\geq 1}$ converge en loi vers $1\times N+0=N$** : c'est le résultat admis dans la partie 3.

## Bilan

- **Partie 1** : $f_h$ est de classe $C^2$, vérifie $f_h'(x)-xf_h(x)=c_h-h(x)$, $|f_h|\leq 1$ et $|f_h''|\leq 2$ ; d'où $|\mathbb{E}(h(X))-\mathbb{E}(h(N))|=|\mathbb{E}(f_h'(X)-Xf_h(X))|$.
- **Partie 2** : si $|\mathbb{E}(h(X))-\mathbb{E}(h(N))|\leq M_X$ pour tout $h\in W$, alors $d_X(x)\leq\sqrt{3M_X}$ pour tout réel $x$ $(R_2)$.
- **Partie 3** : $C_n$ suit la loi binomiale $(n,p_n)$ avec $p_n=F(a+h_n)-F(a-h_n)$ ; $\mathbb{E}(f_n)\to f(a)$ et $\mathbb{V}(f_n)\to 0$ ; intervalle de confiance asymptotique $\left[f_n+\frac{\eta_\alpha}{4nh_n}-\Delta_n,\ f_n+\frac{\eta_\alpha}{4nh_n}+\Delta_n\right]$ au niveau $1-\alpha$.
- **Partie 4** : majoration $(R_3)$ de $d_{S_n}$ ; on retrouve le théorème central limite (question 18), la convergence de la loi binomiale centrée réduite quand $p_n\to 0$ et $np_n\to+\infty$ (question 19), puis la convergence en loi de $(\hat f_n)$ vers $N$ (question 21).
- **Méthodes à retenir** : intégration par parties sur un segment puis passage à la limite ; dérivation d'une intégrale fonction de sa borne ; majoration d'une indicatrice par une fonction régulière ; optimisation d'un majorant qui dépend d'un paramètre ; intervalle de confiance obtenu en résolvant une inéquation du second degré.
- **Prérequis à revoir** : loi normale centrée réduite ($\Phi$, $\varphi$, quantiles), théorème de transfert, inégalité des accroissements finis, formule de Taylor-Young, loi binomiale, lemme des coalitions, convergence en loi et théorème central limite, lecture d'un fichier avec pandas.
- **Questions transposables** : 1c (intégrales de $\Phi$ et de $1-\Phi$), 8 (raccord $C^1$ d'une fonction définie par morceaux), 12 à 15 (estimateur, espérance, variance, intervalle de confiance asymptotique), 20 (transformation affine et convergence en loi).
