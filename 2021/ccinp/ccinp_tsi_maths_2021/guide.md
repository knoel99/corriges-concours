# CCINP TSI — Maths 2021 · Corrigé guidé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | mistral-large-4 | high · vitesse non renseignée | non renseignée | — |
| Révision | Claude Fable 5.2 | max · standard | 18/12/2026 | [voir le diff](https://github.com/knoel99/corriges-concours/commit/4df14a695c884ab4e04476ffad8cee88815a10a7#diff-70c23f2743b2f476baaeb1d22769478dc6f264c1956197fa10dce200ec90d219) |

## Présentation du sujet

Épreuve spécifique de mathématiques de la filière TSI, durée 4 heures, calculatrices interdites. Le sujet comporte **trois problèmes indépendants**, pour 52 questions au total (Q1 à Q52), d'un niveau classique de TSI : beaucoup de questions sont très abordables, quelques-unes sont plus techniques.

- **Problème 1 (Q1–Q19)** : étude de la fonction $g : x \mapsto x^x$ sur $]0,+\infty[$ (dérivabilité, variations, tangente en 1, position relative, encadrement graphique de $\int_0^1 x^x\,\mathrm{d}x$) ; expression de $\int_0^1 x^x\,\mathrm{d}x$ comme somme d'une série, via les intégrales $\int_0^1 x^n(\ln x)^k\,\mathrm{d}x$ et une fonction Python d'approximation ; étude du point critique de la surface $z = x^y - x$. Thèmes : analyse réelle (croissance comparée, DL, séries), un peu d'algorithmique Python, fonctions de deux variables.
- **Problème 2 (Q20–Q30)** : convergence et limite des intégrales $I_n = \int_0^{+\infty}\frac{\sin((2n+1)x)}{\sin x}e^{-x}\,\mathrm{d}x$. La clé est l'identité géométrique finie $\sum_{k=-n}^n e^{2ikx} = \frac{\sin((2n+1)x)}{\sin x}$, un découpage en intervalles de longueur $\pi$, puis le lien avec les coefficients de Fourier de la fonction $2\pi$-périodique égale à $e^{-t/2}$ sur $[0,2\pi[$ et le théorème de Dirichlet.
- **Problème 3 (Q31–Q52)** : rotations du plan et racines $n$-ièmes de l'unité (géométrie complexe) ; marche aléatoire de la boussole sur $\{1,i,-1,-i\}$ (matrice de transition $M$, spectre, diagonalisation) ; puis structure euclidienne sur l'espace $V_f(\Omega)$ des variables aléatoires discrètes finies muni de $\Phi(X,Y)=\mathrm{E}(XY)$, et orthonormalité de lois de Rademacher indépendantes.

Notions du programme mobilisées : dérivation et croissance comparée, développements limités et série entière de l'exponentielle, intégration par parties et majoration de restes de séries, fonctions de deux variables (point critique, plan tangent), séries de Fourier et théorème de Dirichlet, géométrie complexe (rotations, racines de l'unité), probabilités (loi binomiale, indépendance, espérance), réduction des matrices symétriques, produits scalaires sur des espaces de variables aléatoires.

Questions abordables à ne pas laisser passer : Q1, Q2, Q3, Q7, Q11, Q20, Q21, Q22, Q26, Q31, Q32, Q33, Q36, Q46, Q47, Q50. Questions plus techniques : Q10 (récurrence), Q12 (intégration terme à terme), Q14 (reste + Python), Q17 (DL composé), Q23 (somme géométrique), Q25 (domination + Chasles), Q27 (changement de variables), Q30 (Dirichlet), Q38–Q39 (probabilités totales), Q44 (dimensions), Q52 (projection). Gestion du temps : compter environ 1 h 20 par problème, dont 10 minutes pour la question Python (Q14) dans le premier problème.

## Problème 1 — Fonction $x^x$, somme d'une série et point critique d'une surface

### Partie I — Étude de la fonction $g$

Rappel de cours : pour $x>0$, $x^\alpha = e^{\alpha\ln x}$ ; en particulier $g(x) = x^x = e^{x\ln x}$, ce qui ramène l'étude de $g$ à celle de $x\ln x$ par composition avec $\exp$. Croissance comparée : pour tout $n>0$ et tout $k$, $\lim_{x\to 0^+} x^n |\ln x|^k = 0$. La tangente au point d'abscisse $a$ a pour équation $y = f(a) + f'(a)(x-a)$ ; la position relative s'obtient en étudiant le signe de $f(x) - (f(a)+f'(a)(x-a))$ grâce au DL.

### Q1

> [!INDICATION]
> Écrire $g$ comme composée de $\exp$ et de $x \mapsto x\ln x$ : la dérivabilité vient alors de la composition de fonctions dérivables.

> [!INDICATION]
> Pour la dérivée, appliquer la formule $(e^u)' = u'e^u$ avec $u(x) = x\ln x$.

#### Solution

$g(1) = 1^1 = \boxed{1}$.

Sur $I = ]0,+\infty[$, $g = \exp \circ u$ avec $u : x \mapsto x\ln x$. La fonction $u$ est dérivable sur $I$ (produit de fonctions dérivables, $\ln$ étant définie sur $I$) et $\exp$ est dérivable sur $\mathbb{R}$ : $g$ est dérivable sur $I$, et

$$g'(x) = (1+\ln x)\,e^{x\ln x} = (1+\ln x)\,x^x.$$

> [!METHODE]
> Dès qu'une puissance dépend de la variable ($x^x$), repasser par l'exponentielle : $x^x = e^{x\ln x}$.

### Q2

> [!INDICATION]
> Le signe de $g'$ est celui de $1+\ln x$ (car $x^x>0$) : résoudre $1+\ln x = 0$.

> [!INDICATION]
> Pour les limites, utiliser la croissance comparée sur $x\ln x$ avant de conclure par continuité de $\exp$.

#### Solution

Pour $x \in I$, $x^x > 0$, donc $\operatorname{sgn} g'(x) = \operatorname{sgn}(1+\ln x)$ : $g'(x) < 0$ sur $]0,e^{-1}[$, $g'(e^{-1}) = 0$, $g'(x) > 0$ sur $]e^{-1},+\infty[$.

Limites : par croissance comparée, $\lim_{x\to 0^+} x\ln x = 0$, donc $\lim_{x\to 0^+} g(x) = e^0 = 1$ ; et $\lim_{x\to+\infty} x\ln x = +\infty$, donc $\lim_{x\to+\infty} g(x) = +\infty$.

Tableau de variations :

| $x$ | $0$ | | $e^{-1}$ | | $+\infty$ |
|---|---|---|---|---|---|
| $g'(x)$ | | $-$ | $0$ | $+$ | |
| $g(x)$ | $1$ | $\searrow$ | $e^{-1/e}$ | $\nearrow$ | $+\infty$ |

avec $g(e^{-1}) = (e^{-1})^{e^{-1}} = e^{-1/e} \approx 0{,}69$ (minimum) et $g(1) = 1$.

### Q3

> [!INDICATION]
> Appliquer la formule de la tangente en $a=1$ : $y = g(1)+g'(1)(x-1)$, en utilisant Q1 et l'expression de $g'$.

#### Solution

La tangente au point d'abscisse $1$ a pour équation $y = g(1) + g'(1)(x-1)$. Or $g(1) = 1$ et $g'(1) = (1+\ln 1)\cdot 1^1 = 1$, donc

$$\boxed{y = 1 + (x-1) = x.}$$

### Q4

> [!INDICATION]
> Comparer $g(x)$ à l'équation de la tangente trouvée en Q3 : étudier le signe de la différence, que le DL admis développe à l'ordre 2.

> [!INDICATION]
> Quel est le signe du premier terme non nul de cet écart de part et d'autre de $1$ ?

#### Solution

L'écart entre la courbe et la tangente vaut, d'après le développement limité admis,

$$g(x) - \big(1+(x-1)\big) = (x-1)^2 + o\big((x-1)^2\big) \underset{x\to 1}{\sim} (x-1)^2 > 0 \text{ pour } x \neq 1.$$

**La courbe est strictement au-dessus de la tangente au voisinage de $1$**, avec contact au point $(1,1)$.

> [!PIEGE]
> Ne pas conclure « au-dessus » sans le voisinage : la position relative n'est lue que localement (ici, elle vaut d'ailleurs sur tout $I$, mais ce n'est pas demandé).

### Q5

> [!INDICATION]
> Placer les points et données connus : limite en $0^+$, minimum en $e^{-1}$, point $(1,1)$, valeur en $2$, et la tangente $y=x$.

> [!INDICATION]
> Pour étendre la comparaison de Q4 à tout l'intervalle, étudier le signe de $\ln(g(x)/x)$.

#### Solution

Sur $]0,2]$ : la courbe part de la limite $1$ en $0^+$, décroît jusqu'au minimum $(e^{-1}, e^{-1/e}) \approx (0{,}37\,;\,0{,}69)$, croît en passant par $(1,1)$ où elle touche la tangente $y=x$, et atteint $g(2) = 2^2 = 4$. Pour étendre la conclusion locale de Q4, on remarque que, pour $x>0$ et $x\ne 1$,

$$\frac{g(x)}{x}=\exp\big((x-1)\ln x\big)>1,$$

car $x-1$ et $\ln x$ ont le même signe strict. La courbe est donc au-dessus de la tangente sur tout $]0,2]$, avec égalité seulement en $1$.

Les étoiles tracent la courbe et les points la tangente. Le cercle vide indique la limite en $0$. Les points $M$, $A$ et $B$ repèrent respectivement le minimum, le contact et l'extrémité droite.

```text
    y
  4 |                                                     B  y = x^x
    |                                                    *
    |                                                    *
    |                                                   *
    |                                                   *
    |                                                  *
    |                                                 *
  3 |                                                *
    |                                               *
    |                                               *
    |                                              *
    |                                             *
    |                                           **
    |                                          *
  2 |                                         *          ··  y = x
    |                                       **       ····
    |                                      *     ····
    |                                    **  ····
    |                                  **····
    |                               ***··
    |                            ***·
  1 o                        **A*
    |**                 *****·
    |  *******M*********··
    |             ····
    |         ····
    |     ····
    | ····
  0 +--------------------------+--------------------------+---> x
    0                          1                          2
```

> [!METHODE]
> Pour un tracé rapide : limites, extremums, points particuliers (ici $(1,1)$ et $(2,4)$), tangente en un point, position relative.

### Q6

> [!INDICATION]
> Sur $[0,1]$, lire sur le graphique deux constantes qui encadrent $g(x)$ : le minimum lu (ou donné) et la valeur $1$.

> [!INDICATION]
> Comparer $e^{-1/e}$ à $e^{-1}$ et repérer où $g(x)<1$ avant d'intégrer sur $[0,1]$.

#### Solution

Sur $[0,1]$, le graphique (Q5) montre que la courbe reste entre les deux horizontales $y=e^{-1}$ et $y=1$ :

- le minimum de $g$ sur $[0,1]$ vaut $g(e^{-1}) = e^{-1/e} \approx 0{,}69 > e^{-1} \approx 0{,}37$, donc $g(x) > e^{-1}$ sur $[0,1]$ ;
- $g(x) < 1$ sur $]0,1[$ (la fonction décroît depuis la limite $1$ en $0^+$, puis croît vers $g(1)=1$).

Ces fonctions sont continues sur $[0,1]$ ($g$ étant prolongée par $g(0)=1$) et les inégalités sont strictes sur $]0,1[$, donc les intégrales vérifient les mêmes inégalités strictes :

$$e^{-1} = \int_0^1 e^{-1}\,\mathrm{d}x < \int_0^1 x^x\,\mathrm{d}x < \int_0^1 1\,\mathrm{d}x = 1,$$

d'où $\boxed{e^{-1} < \int_0^1 x^x\,\mathrm{d}x < 1}$.

> [!PIEGE]
> Après prolongement, $g(0)=g(1)=1$. L'inégalité stricte sur $]0,1[$ suffit pour obtenir une inégalité stricte entre les intégrales de ces fonctions continues.

### Partie II — Une approximation plus précise de $\int_0^1 x^x\,\mathrm{d}x$

Pour intégrer par parties lorsque le logarithme intervient en $0$, travailler d'abord sur $[a,1]$ avec $0<a<1$, puis faire tendre $a$ vers $0$. Pour intégrer une série terme à terme, on peut majorer l'écart entre la somme et la somme partielle par un nombre indépendant de $x$ qui tend vers $0$.

### II.1 — Un calcul d'intégrales

### Q7

> [!INDICATION]
> Une primitive de $x^n$ est immédiate.

#### Solution

$$\int_0^1 x^n\,\mathrm{d}x = \left[\frac{x^{n+1}}{n+1}\right]_0^1 = \boxed{\frac{1}{n+1}}.$$

### Q8

> [!INDICATION]
> Montrer que $x^n(\ln x)^k \to 0$ quand $x\to 0^+$ : c'est la croissance comparée (la puissance $x^n$ avec $n\geq 1$ l'emporte sur toute puissance de $|\ln x|$).

> [!INDICATION]
> Attention à l'hypothèse sur $n$ : la propriété exige $n\geq 1$ (comme en Q9) ; que se passe-t-il si $n=0$ ?

#### Solution

Soit $(n,k)\in\mathbb{N}^*\times\mathbb{N}$ comme dans l'énoncé. Par croissance comparée, on obtient

$$\lim_{x\to 0^+} x^n (\ln x)^k = 0,$$

puisque $n \geq 1$ donne une puissance strictement positive de $x$, qui l'emporte sur toute puissance de $|\ln x|$. La fonction $x \mapsto x^n(\ln x)^k$ est donc prolongeable par continuité en $0$, la valeur du prolongement en $0$ étant $0$. Dans la suite, on note de la même façon la fonction prolongée.

> [!PIEGE]
> Le prolongement par continuité exige une limite finie : c'est faux pour $n=0, k\geq 1$ ($(\ln x)^k$ diverge), d'où l'importance de l'hypothèse $n\in\mathbb{N}^*$.

### Q9

> [!INDICATION]
> Intégration par parties en dérivant $(\ln x)^k$ et en intégrant $x^n$ : poser $u=(\ln x)^k$, $\mathrm{d}v = x^n\mathrm{d}x$.

> [!INDICATION]
> Justifier que le terme de bord s'annule : en $1$ grâce à $\ln 1 = 0$, en $0$ grâce à Q8.

#### Solution

La relation demandée suppose $k\geq 1$, bien que l'énoncé autorise $k=0$. Pour $k=0$, l'intégrale de droite contiendrait $x^n/\ln x\sim 1/(x-1)$ en $1$ et divergerait. L'intégrale de gauche vaut alors $1/(n+1)$ par Q7.

Pour $n,k\geq 1$, on intègre par parties sur $[a,1]$ avec $0<a<1$. On pose $u = (\ln x)^k$ et $\mathrm{d}v = x^n\,\mathrm{d}x$, donc $\mathrm{d}u = k(\ln x)^{k-1}\frac{\mathrm{d}x}{x}$ et $v = \frac{x^{n+1}}{n+1}$.

$$\int_a^1 x^n(\ln x)^k\,\mathrm{d}x = \left[\frac{x^{n+1}}{n+1}(\ln x)^k\right]_a^1 - \frac{k}{n+1}\int_a^1 x^n(\ln x)^{k-1}\,\mathrm{d}x.$$

Le terme de bord est nul en $1$ et tend vers $0$ en $a$ quand $a\to0^+$, d'après Q8. Les deux intégrandes se prolongent continûment en $0$ par Q8. En passant à la limite, on obtient

$$\boxed{\int_0^1 x^n(\ln x)^k\,\mathrm{d}x = -\frac{k}{n+1}\int_0^1 x^n(\ln x)^{k-1}\,\mathrm{d}x.}$$

> [!METHODE]
> Dériver la puissance du logarithme fait baisser son exposant d'une unité. Le facteur $1/x$ ainsi obtenu ramène la puissance de $x$ à $n$.

### Q10

> [!INDICATION]
> Récurrence sur $k$ à $n$ fixé : l'initialisation est Q7, l'hérédité est Q9.

> [!INDICATION]
> Vérifier que la formule devinée à l'hérédité fait bien apparaître $(-1)^k k!/(n+1)^{k+1}$.

#### Solution

Fixons $n \in \mathbb{N}^*$ et montrons par récurrence sur $k \in \mathbb{N}$ la propriété

$$\mathcal{P}(k) : \int_0^1 x^n(\ln x)^k\,\mathrm{d}x = \frac{(-1)^k k!}{(n+1)^{k+1}}.$$

- **Initialisation** ($k=0$) : Q7 donne $\int_0^1 x^n\,\mathrm{d}x = \frac{1}{n+1} = \frac{(-1)^0 0!}{(n+1)^1}$.
- **Hérédité** : si $\mathcal{P}(k-1)$ est vraie, Q9 donne

$$\int_0^1 x^n(\ln x)^k\,\mathrm{d}x = -\frac{k}{n+1}\cdot\frac{(-1)^{k-1}(k-1)!}{(n+1)^k} = \frac{(-1)^k k!}{(n+1)^{k+1}}.$$

Donc pour tout $k \in \mathbb{N}$ :

$$\boxed{\int_0^1 x^n(\ln x)^k\,\mathrm{d}x = \frac{(-1)^k k!}{(n+1)^{k+1}}.}$$

Pour $(n,k) = (0,0)$ : $\int_0^1 x^0(\ln x)^0\,\mathrm{d}x = \int_0^1 1\,\mathrm{d}x = 1 = \frac{(-1)^0 0!}{1^1}$.

### II.2 — Expression de $\int_0^1 x^x\,\mathrm{d}x$ à l'aide d'une série

### Q11

> [!INDICATION]
> C'est le développement en série entière usuel de l'exponentielle, à connaître avec son rayon.

#### Solution

$$\boxed{e^z = \sum_{n=0}^{+\infty}\frac{z^n}{n!}, \quad \text{rayon de convergence } R = +\infty.}$$

### Q12

> [!INDICATION]
> Écrire $x^x = e^{x\ln x}$ et appliquer Q11 à $z = x\ln x$ : il reste à justifier l'intégration terme à terme sur $[0,1]$.

> [!INDICATION]
> À l'aide de Q2, borner $|x\ln x|$ sur $[0,1]$. Comment majorer le reste de la série exponentielle indépendamment de $x$ ?

#### Solution

Pour $x \in ]0,1]$, $x^x = e^{x\ln x}$, donc d'après Q11 :

$$x^x = \sum_{n=0}^{+\infty}\frac{(x\ln x)^n}{n!}.$$

Posons $u_n(x) = \frac{(x\ln x)^n}{n!}$ sur $]0,1]$, avec $u_0(0)=1$ et $u_n(0)=0$ pour $n\geq 1$. Ces fonctions sont continues sur $[0,1]$ par Q8. D'après Q2, $x\ln x=\ln g(x)$ atteint son minimum $-1/e$ en $e^{-1}$ et son maximum $0$ aux bornes après prolongement.

Ainsi $|u_n(x)|\leq M_n$ avec $M_n=(1/e)^n/n!$. Par Q11, la série de ces majorants a pour somme $e^{1/e}$. En majorant le reste pour tout $x\in[0,1]$, on obtient

$$\begin{aligned}
\left|\int_0^1 x^x\,\mathrm{d}x-\sum_{n=0}^N\int_0^1 u_n(x)\,\mathrm{d}x\right|
&\leq \int_0^1\left|x^x-\sum_{n=0}^N u_n(x)\right|\,\mathrm{d}x\\
&\leq \sum_{n=N+1}^{+\infty} M_n.
\end{aligned}$$

Ce dernier reste tend vers $0$ quand $N\to+\infty$. On en déduit

$$\boxed{\int_0^1 x^x\,\mathrm{d}x = \sum_{n=0}^{+\infty}\frac{1}{n!}\int_0^1 (x\ln x)^n\,\mathrm{d}x = \sum_{n=0}^{+\infty}\frac{1}{n!}\int_0^1 x^n(\ln x)^n\,\mathrm{d}x.}$$

> [!METHODE]
> Une borne du reste indépendante de $x$ permet de contrôler l'erreur sur l'intégrale en multipliant cette borne par la longueur du segment.

### Q13

> [!INDICATION]
> Il ne reste qu'à évaluer chaque intégrale du membre de droite : c'est Q10 avec $k=n$.

#### Solution

D'après Q10 appliquée avec $k=n$ (pour $n=0$, c'est le cas $(n,k)=(0,0)$) : $\int_0^1 x^n(\ln x)^n\,\mathrm{d}x = \frac{(-1)^n n!}{(n+1)^{n+1}}$. En injectant dans Q12 :

$$\boxed{\int_0^1 x^x\,\mathrm{d}x = \sum_{n=0}^{+\infty}\frac{(-1)^n}{(n+1)^{n+1}}.}$$

### Q14

> [!INDICATION]
> La borne admise sur $|R_p|$ dépend du premier terme omis. Quel est son indice si le dernier terme ajouté est celui d'indice $p$ ?

> [!INDICATION]
> Pour la fonction Python : approcher l'intégrale par la somme partielle $S_p$ et augmenter $p$ jusqu'à ce que la borne $\frac{1}{(p+2)^{p+2}}$ soit $\leq e$. Une boucle `while` convient.

> [!INDICATION]
> Pour une erreur d'au plus $1/27$, comparer les bornes du reste aux deux premiers rangs à la précision demandée.

#### Solution

On approche $I = \int_0^1 x^x\,\mathrm{d}x$ par la somme partielle $S_p = \sum_{n=0}^{p}\frac{(-1)^n}{(n+1)^{n+1}}$. L'énoncé admet la majoration

$$|I-S_p| = |R_p| \leq \frac{1}{(p+2)^{p+2}}.$$

On utilise `Fraction(a, b)` pour représenter exactement le rationnel $a/b$ et éviter les erreurs d'arrondi dans la somme.

```python
from fractions import Fraction

def approximation(e):
    p = 0
    while Fraction(1, (p + 2) ** (p + 2)) > e:
        p = p + 1
    somme = Fraction(0)
    for n in range(p + 1):
        somme = somme + Fraction((-1) ** n, (n + 1) ** (n + 1))
    return somme
```

La borne tend vers $0$, donc la boucle s'arrête pour tout $e>0$ au premier entier $p$ tel que $\frac{1}{(p+2)^{p+2}} \leq e$. La fonction renvoie alors $S_p$ et $|I-S_p|\leq e$.

Pour $e=1/27$, la borne vaut $1/4$ au rang $0$ et $1/27$ au rang $1$. Il suffit donc de deux termes.

$$\boxed{S_1=1-\frac14=\frac34},\qquad \left|\int_0^1 x^x\,\mathrm{d}x-\frac34\right|\leq\frac1{27}.$$

> [!PIEGE]
> Le paramètre `e` désigne la précision demandée. Pour tester exactement le seuil $1/27$, appeler `approximation(Fraction(1, 27))`. L'écriture `1/27` en Python donne un flottant légèrement inférieur au seuil et fait ajouter un terme de plus.

### Partie III — Étude du point critique de la surface $z = x^y - x$

Rappel de cours : pour $f : (x,y) \mapsto f(x,y)$ de classe $C^1$, un point critique annule les deux dérivées partielles ; le plan tangent en $(a,b)$ a pour équation $z = f(a,b) + \frac{\partial f}{\partial x}(a,b)(x-a) + \frac{\partial f}{\partial y}(a,b)(y-b)$. La position relative s'étudie par le signe de $f(x,y) - z_{\text{tangente}}$, en comparant par exemple les valeurs obtenues dans deux directions.

### Q15

> [!INDICATION]
> Reprendre la définition de $x^y$ donnée au début du problème. Quelle contrainte impose le logarithme ?

#### Solution

$f(x,y) = x^y - x = e^{y\ln x} - x$ est définie si et seulement si $x > 0$ :

$$\boxed{D_f = \left]0,+\infty\right[\times\mathbb{R},}$$

représenté dans le plan par le demi-plan ouvert situé à droite de l'axe des ordonnées ($x>0$). La zone hachurée exclut l'axe en pointillés.

```text
          y
          ^
          :  / / / / / /
          : / / / / / /
          :  / / / / / /
  --------O--------------> x
          :  / / / / / /
          : / / / / / /
          :  / / / / / /
```

### Q16

> [!INDICATION]
> Calculer les deux dérivées partielles de $e^{y\ln x}-x$, puis résoudre le système « gradient nul ».

> [!INDICATION]
> L'équation $\frac{\partial f}{\partial y} = 0$ se simplifie beaucoup car $x^y > 0$.

#### Solution

$f$ est de classe $C^1$ sur $D_f$ et

$$\frac{\partial f}{\partial x}(x,y) = y\,x^{y-1} - 1, \qquad \frac{\partial f}{\partial y}(x,y) = \ln(x)\,x^y.$$

Un point critique annule les deux dérivées partielles. Comme $x^y > 0$, $\frac{\partial f}{\partial y}(x,y) = 0 \iff \ln x = 0 \iff x = 1$ ; alors $\frac{\partial f}{\partial x}(1,y) = y-1 = 0 \iff y = 1$. Réciproquement, $(1,1)$ annule bien le gradient. Donc

$$\boxed{\text{l'unique point critique de } f \text{ est } (1,1), \quad f(1,1) = 1^1 - 1 = 0.}$$

### Q17

> [!INDICATION]
> Écrire $(1+h)^{1-h} = \exp\big((1-h)\ln(1+h)\big)$ et faire un DL à l'ordre 2 de l'exposant, puis de l'exponentielle.

> [!INDICATION]
> Ne garder que les termes jusqu'à l'ordre 2 : $\ln(1+h) = h - h^2/2 + o(h^2)$ et $e^u = 1+u+u^2/2+o(u^2)$.

#### Solution

$f(1+h,1-h) = (1+h)^{1-h} - (1+h)$. Or $(1+h)^{1-h} = \exp\big((1-h)\ln(1+h)\big)$ et, à l'ordre 2 au voisinage de $0$ :

$$(1-h)\ln(1+h) = (1-h)\left(h - \frac{h^2}{2} + o(h^2)\right) = h - \frac{3h^2}{2} + o(h^2).$$

Avec $u = h - \frac{3h^2}{2} + o(h^2)$ (donc $u^2 = h^2 + o(h^2)$), $\exp(u) = 1 + u + \frac{u^2}{2} + o(u^2)$ donne

$$(1+h)^{1-h} = 1 + h - h^2 + o(h^2),$$

d'où

$$\boxed{f(1+h,1-h) = -h^2 + o(h^2).}$$

> [!PIEGE]
> L'exposant $(1-h)$ dépend de $h$ : il faut pousser le DL du produit $(1-h)\ln(1+h)$ jusqu'à l'ordre 2, pas seulement l'ordre 1.

### Q18

> [!INDICATION]
> Un extremum local en $(1,1)$ exigerait que $f - f(1,1)$ garde un signe constant au voisinage. Tester deux directions.

> [!INDICATION]
> La direction $(1,1)$ fait apparaître $g(1+h)-(1+h)$ : utiliser Q4. La direction $(1,-1)$ est Q17.

#### Solution

On a $f(1,1) = 0$. D'une part, Q4 appliquée à $g$ en $1+h$ donne $g(1+h) = 1+h+h^2+o(h^2)$, donc le long de la direction $(1,1)$ :

$$f(1+h,1+h) = g(1+h) - (1+h) = h^2 + o(h^2) > 0 \text{ pour } h\neq 0 \text{ assez petit}.$$

D'autre part, Q17 donne, le long de la direction $(1,-1)$ : $f(1+h,1-h) = -h^2 + o(h^2) < 0$ pour $h\neq 0$ assez petit. Dans tout voisinage de $(1,1)$, $f$ prend donc des valeurs strictement supérieures et strictement inférieures à $f(1,1)=0$ : **le point critique $(1,1)$ n'est pas un extremum local** (point col).

> [!METHODE]
> Pour exclure un extremum local en un point critique, il suffit de trouver, arbitrairement près de ce point, des valeurs strictement plus grandes et d'autres strictement plus petites.

### Q19

> [!INDICATION]
> Écrire l'équation du plan tangent en $(1,1)$ avec la formule du cours, en utilisant les dérivées partielles de Q16.

> [!INDICATION]
> Que montre Q18 sur la position de la surface par rapport à ce plan ? Pour préciser le signe de $f(x,y)$, mettre $x$ en facteur.

#### Solution

Le plan tangent à la surface $z=f(x,y)$ au point $(1,1,0)$ a pour équation

$$z = f(1,1) + \frac{\partial f}{\partial x}(1,1)(x-1) + \frac{\partial f}{\partial y}(1,1)(y-1) = 0,$$

soit $\boxed{z = 0}$ (plan horizontal passant par $(1,1,0)$). D'après Q18, **la surface traverse son plan tangent** en $(1,1,0)$. Plus précisément,

$$f(x,y)=x\left(e^{(y-1)\ln x}-1\right).$$

Comme $x>0$ et que $\ln x$ a le signe de $x-1$, cette expression a le signe de $(x-1)(y-1)$. La surface est au-dessus du plan lorsque ce produit est positif et au-dessous lorsqu'il est négatif. Dans $D_f$, l'intersection avec le plan correspond à $x=1$ ou $y=1$.

## Problème 2 — Calcul d'une limite à l'aide d'une série de Fourier

Rappel de cours : somme d'une série géométrique $\sum_{j=0}^{m} r^j = \frac{r^{m+1}-1}{r-1}$ ($r\neq 1$) ; identité $e^{i\theta}-e^{-i\theta} = 2i\sin\theta$ ; pour $f$ $2\pi$-périodique et $C^1$ par morceaux, théorème de Dirichlet : en tout point $t$, la série de Fourier converge vers $\frac{f(t^+)+f(t^-)}{2}$, et en particulier $\frac{a_0}{2}+\sum_{k\geq 1}(a_k\cos kt + b_k\sin kt) = \frac{f(t^+)+f(t^-)}{2}$.

### Partie I — Existence des $I_n$ et réécriture

### Q20

> [!INDICATION]
> $I_0$ est une intégrale de référence : primitive de $e^{-x}$, limite en $+\infty$.

#### Solution

$I_0 = \int_0^{+\infty} e^{-x}\,\mathrm{d}x$ converge (intégrale de référence) et

$$\boxed{I_0 = \left[-e^{-x}\right]_0^{+\infty} = 1.}$$

### Q21

> [!INDICATION]
> Reconnaître une série géométrique ; vérifier que la raison est dans $]-1,1[$.

#### Solution

$\sum_{p\geq 0} e^{-p\pi}$ est une série géométrique de raison $e^{-\pi} \in \,]0,1[$, donc elle converge et

$$\boxed{\sum_{p=0}^{+\infty} e^{-p\pi} = \frac{1}{1-e^{-\pi}}.}$$

### Q22

> [!INDICATION]
> Factoriser par $e^{i\theta}$ pour faire apparaître $e^{-i\theta}-e^{i\theta}$.

#### Solution

$$1 - e^{2i\theta} = e^{i\theta}\left(e^{-i\theta} - e^{i\theta}\right) = e^{i\theta}\left(-2i\sin\theta\right),$$

d'où $\boxed{1 - e^{2i\theta} = -2i\,e^{i\theta}\sin\theta}$.

### Q23

> [!INDICATION]
> Avec le changement d'indice $k \leftarrow k+n$, la somme devient une somme géométrique finie de raison $e^{2ix}$.

> [!INDICATION]
> Appliquer la formule de la somme géométrique, puis Q22 aux deux facteurs $e^{2i(2n+1)x}-1$ et $e^{2ix}-1$ pour faire apparaître des sinus.

#### Solution

Soit $x \in \mathbb{R}$ avec $\sin x \neq 0$. Par le changement d'indice $k \leftarrow k+n$ :

$$\sum_{k=-n}^{n} e^{2ikx} = \sum_{j=0}^{2n} e^{2i(j-n)x} = e^{-2inx}\sum_{j=0}^{2n}\left(e^{2ix}\right)^j = e^{-2inx}\,\frac{e^{2i(2n+1)x}-1}{e^{2ix}-1}.$$

D'après Q22, $e^{2i(2n+1)x}-1 = 2i\,e^{i(2n+1)x}\sin((2n+1)x)$ et $e^{2ix}-1 = 2i\,e^{ix}\sin x$, donc

$$\sum_{k=-n}^{n} e^{2ikx} = e^{-2inx}\cdot e^{2inx}\cdot\frac{\sin((2n+1)x)}{\sin x} = \boxed{\frac{\sin((2n+1)x)}{\sin x}}.$$

En $x=p\pi$ avec $p\in\mathbb Z$, le quotient n'est pas défini. La somme de gauche est continue et chacun de ses $2n+1$ termes vaut alors $1$. Le quotient admet donc en chacun de ces points un **prolongement continu de valeur $2n+1$**, que l'on utilise dans la suite.

> [!METHODE]
> C'est l'identité « noyau de Dirichlet » sous forme finie : à retenir, elle réapparaît dans toutes les sommes de sinus en progression arithmétique.

### Q24

> [!INDICATION]
> Majorer la valeur absolue du quotient de sinus avec Q23 et l'inégalité triangulaire : chaque $|e^{2ikx}|=1$.

#### Solution

Pour $x\geq 0$, d'après Q23 et l'inégalité triangulaire :

$$\left|\frac{\sin((2n+1)x)}{\sin x}\right|e^{-x} = \left|\sum_{k=-n}^{n} e^{2ikx}\right|e^{-x} \leq \left(\sum_{k=-n}^{n}1\right)e^{-x},$$

d'où $\boxed{\left|\frac{\sin((2n+1)x)}{\sin x}\right|e^{-x} \leq (2n+1)\,e^{-x}}$ pour tout $x\geq 0$.

### Q25

> [!INDICATION]
> En chaque multiple de $\pi$, utiliser le prolongement de Q23. Pour la convergence à l'infini, se servir de la majoration de Q24.

> [!INDICATION]
> Pour la réécriture, découper $[0,+\infty[$ en intervalles $[p\pi,(p+1)\pi]$ (valable car l'intégrale converge) et appliquer Q23 sur chaque morceau.

#### Solution

**Convergence.** Avec le prolongement de Q23, la fonction $h_n(x) = \frac{\sin((2n+1)x)}{\sin x}e^{-x}$ est continue sur $[0,+\infty[$. Par Q24, $|h_n(x)| \leq (2n+1)e^{-x}$, dont l'intégrale est finie d'après Q20. L'intégrale $I_n$ converge donc absolument.

**Réécriture.** Par la relation de Chasles, pour tout $N\in\mathbb N$,

$$\sum_{p=0}^{N}\int_{p\pi}^{(p+1)\pi}h_n(x)\,\mathrm{d}x
=\int_0^{(N+1)\pi}h_n(x)\,\mathrm{d}x.$$

Le membre de droite tend vers $I_n$ quand $N\to+\infty$. En utilisant Q23 dans chaque intégrale, on obtient

$$\boxed{I_n = \sum_{p=0}^{+\infty}\int_{p\pi}^{(p+1)\pi}\left(\sum_{k=-n}^{n} e^{2ikx}\right)e^{-x}\,\mathrm{d}x.}$$

> [!PIEGE]
> La convergence de la série des intégrales sur les intervalles successifs ne contrôlerait que les bornes supérieures multiples de $\pi$. On justifie donc d'abord la convergence de l'intégrale grâce à la majoration de Q24.

### Partie II — Étude de la convergence de $(I_n)$

Rappel de cours : $f$ est ici la fonction $2\pi$-périodique égale à $e^{-t/2}$ sur $[0,2\pi[$ ; ses coefficients de Fourier sont $a_k(f) = \frac{1}{\pi}\int_0^{2\pi}f(t)\cos(kt)\,\mathrm{d}t$ et $b_k(f) = \frac{1}{\pi}\int_0^{2\pi}f(t)\sin(kt)\,\mathrm{d}t$, de sorte que $\int_0^{2\pi} f(t)e^{ikt}\,\mathrm{d}t = \pi(a_k(f)+i b_k(f))$. La parité de $\cos$ et l'imparité de $\sin$ relient les coefficients d'indices $k$ et $-k$.

### Q26

> [!INDICATION]
> Utiliser la parité de cos et sin pour relier $a_{-k}$ à $a_k$ et $b_{-k}$ à $b_k$.

#### Solution

Pour $k \in \mathbb{N}^*$, $\cos(-kt) = \cos(kt)$ et $\sin(-kt) = -\sin(kt)$, donc

$$\boxed{a_k(f)+a_{-k}(f) = 2a_k(f), \qquad b_k(f)+b_{-k}(f) = 0.}$$

### Q27

> [!INDICATION]
> Dans chaque intégrale $\int_{p\pi}^{(p+1)\pi}$, poser $t = 2x-2p\pi$ ; alors $e^{-x}$ fait apparaître $e^{-t/2}=f(t)$ pour $0\leq t<2\pi$ et un facteur $e^{-p\pi}$, et $e^{2ikx}$ devient $e^{ikt}$ car $e^{2ikp\pi}=1$.

> [!INDICATION]
> Ne pas oublier le jacobien $\mathrm{d}x = \mathrm{d}t/2$.

#### Solution

Dans $\int_{p\pi}^{(p+1)\pi}$, posons $t = 2x-2p\pi$, c'est-à-dire $x = \frac{t+2p\pi}{2}$ et $\mathrm{d}x = \frac{\mathrm{d}t}{2}$ ; quand $x$ décrit $[p\pi,(p+1)\pi]$, $t$ décrit $[0,2\pi]$. Alors $e^{-x} = e^{-t/2}e^{-p\pi} = f(t)e^{-p\pi}$ sur $[0,2\pi[$ et $e^{2ikx} = e^{ik(t+2p\pi)} = e^{ikt}e^{2ikp\pi} = e^{ikt}$. Donc

$$\int_{p\pi}^{(p+1)\pi} e^{2ikx}e^{-x}\,\mathrm{d}x = \frac{e^{-p\pi}}{2}\int_0^{2\pi} e^{ikt}f(t)\,\mathrm{d}t.$$

En reportant dans Q25 :

$$\boxed{I_n = \frac{1}{2}\sum_{p=0}^{+\infty}\int_0^{2\pi}\left(\sum_{k=-n}^{n} e^{ikt}\right)e^{-t/2}e^{-p\pi}\,\mathrm{d}t.}$$

### Q28

> [!INDICATION]
> Sommer la série géométrique $\sum_p e^{-p\pi}$ avec Q21 (elle est indépendante de $k$), et reconnaître $\int_0^{2\pi}f(t)e^{ikt}\mathrm{d}t = \pi(a_k+ib_k)$.

#### Solution

D'après Q21, $\sum_{p\geq 0}e^{-p\pi} = \frac{1}{1-e^{-\pi}}$, et $\int_0^{2\pi} f(t)e^{ikt}\,\mathrm{d}t = \int_0^{2\pi}f(t)\cos(kt)\,\mathrm{d}t + i\int_0^{2\pi}f(t)\sin(kt)\,\mathrm{d}t = \pi\left(a_k(f)+i\,b_k(f)\right)$. Q27 donne alors

$$\boxed{I_n = \frac{\pi}{2(1-e^{-\pi})}\sum_{k=-n}^{n}\left(a_k(f)+i\,b_k(f)\right).}$$

### Q29

> [!INDICATION]
> Regrouper les termes d'indices $k$ et $-k$ dans la somme : utiliser Q26, et remarquer que $b_0(f)=0$.

#### Solution

D'après Q26, $\sum_{k=-n}^{n}b_k(f) = b_0(f) + \sum_{k=1}^{n}(b_k+b_{-k}) = 0$ (car $b_0(f) = \frac{1}{\pi}\int_0^{2\pi}f(t)\sin 0\,\mathrm{d}t = 0$), et $\sum_{k=-n}^{n}a_k(f) = a_0(f) + 2\sum_{k=1}^{n}a_k(f)$. Q28 devient

$$\boxed{I_n = \frac{\pi}{1-e^{-\pi}}\left(\frac{a_0(f)}{2} + \sum_{k=1}^{n}a_k(f)\right).}$$

### Q30

> [!INDICATION]
> Appliquer le théorème de Dirichlet à $f$ en $0$ : la série de Fourier en $0$ vaut la valeur moyenne des limites à droite et à gauche de $f$ en $0$. Quelles sont $f(0^+)$ et $f(0^-)=f(2\pi^-)$ ?

> [!INDICATION]
> Faire tendre $n\to+\infty$ dans Q29.

#### Solution

La fonction $f$ (prolongement $2\pi$-périodique de $t \mapsto e^{-t/2}$) est $C^1$ par morceaux sur $\mathbb{R}$, avec en $0$ un saut : $f(0^+) = 1$ et $f(0^-) = f(2\pi^-) = e^{-\pi}$. Le théorème de Dirichlet appliqué en $0$ donne

$$\frac{a_0(f)}{2} + \sum_{k=1}^{+\infty}a_k(f) = \frac{f(0^+)+f(0^-)}{2} = \frac{1+e^{-\pi}}{2}.$$

Par Q29, quand $n\to+\infty$ :

$$\boxed{I_n \underset{n\to+\infty}{\longrightarrow} \frac{\pi}{1-e^{-\pi}}\cdot\frac{1+e^{-\pi}}{2} = \frac{\pi}{2}\cdot\frac{1+e^{-\pi}}{1-e^{-\pi}}.}$$

> [!METHODE]
> En un point de saut, le théorème de Dirichlet donne la demi-somme des deux limites latérales. Ici, cette moyenne diffère de $f(0)$.

## Problème 3 — Variables aléatoires à valeurs dans $\{-1,1\}$

Rappel de cours : une rotation d'angle $\theta$ du plan a pour matrice $\begin{pmatrix}\cos\theta & -\sin\theta\\ \sin\theta & \cos\theta\end{pmatrix}$ et, dans $\mathbb{C}$, s'écrit $z \mapsto e^{i\theta}z$. Les racines $n$-ièmes de l'unité sont les $e^{2k\pi i/n}$, $k=0,\dots,n-1$. Pour des variables aléatoires discrètes, $E(XY)=E(X)E(Y)$ dès que $X$ et $Y$ sont indépendantes ; une famille orthonormale est libre ; la projection orthogonale sur un sous-espace de base orthonormée $(e_i)$ est $p_F(x)=\sum \langle x,e_i\rangle e_i$. Le théorème spectral affirme que toute matrice symétrique réelle est diagonalisable dans $\mathbb{R}$.

### Partie I — Marche aléatoire sur un carré

### I.1 — Rotations du plan

### Q31

> [!INDICATION]
> C'est la matrice de rotation classique du cours : image des vecteurs de base.

#### Solution

$$\boxed{R_\theta = \begin{pmatrix} \cos\theta & -\sin\theta \\ \sin\theta & \cos\theta \end{pmatrix}}$$

### Q32

> [!INDICATION]
> Appliquer la matrice de Q31 au vecteur colonne $(x,y)^T$.

#### Solution

$$\boxed{f_\theta(x,y) = (x\cos\theta - y\sin\theta,\; x\sin\theta + y\cos\theta).}$$

### Q33

> [!INDICATION]
> Calculer l'affixe de $f_\theta(x,y)$ et factoriser par $\cos\theta + i\sin\theta$.

#### Solution

L'affixe de $f_\theta(x,y)$ est

$$(x\cos\theta - y\sin\theta) + i(x\sin\theta + y\cos\theta) = x(\cos\theta+i\sin\theta) + iy(\cos\theta+i\sin\theta) = e^{i\theta}(x+iy),$$

d'où $\boxed{\text{affixe de } f_\theta(x,y) = e^{i\theta}(x+iy).}$

### I.2 — Racines $n$-ièmes de l'unité

### Q34

> [!INDICATION]
> Vérifier que chaque $\omega_k$ vérifie $\omega_k^n = 1$, qu'ils sont distincts, et conclure par le degré de $z^n-1$.

#### Solution

Pour $k \in \{0,\dots,n-1\}$ : $\omega_k^n = \left(e^{2k\pi i/n}\right)^n = e^{2k\pi i} = 1$, donc chaque $\omega_k$ est racine $n$-ième de l'unité. Les $\omega_k$ sont deux à deux distincts (leurs arguments $\frac{2k\pi}{n}$ sont distincts dans $[0,2\pi[$). Le polynôme $z^n-1$, de degré $n$, admet au plus $n$ racines : les $n$ nombres $\omega_0,\dots,\omega_{n-1}$ sont donc exactement toutes les racines $n$-ièmes de l'unité.

### Q35

> [!INDICATION]
> Multiplier $\omega_k$ par $e^{2\pi i/n}$ et regrouper les exposants ; traiter à part le cas $k=n-1$ (indice modulo $n$).

#### Solution

$$r_{2\pi/n}(\omega_k) = e^{2\pi i/n}\omega_k = e^{2\pi i/n}e^{2k\pi i/n} = e^{2(k+1)\pi i/n} = \omega_{k+1} \text{ pour } k \in \{0,\dots,n-2\},$$

et pour $k=n-1$ : $r_{2\pi/n}(\omega_{n-1}) = e^{2n\pi i/n} = 1 = \omega_0$. Donc $\boxed{r_{2\pi/n}(\omega_k) = \omega_{k+1}}$ (indices pris modulo $n$).

### Q36

> [!INDICATION]
> Appliquer la définition avec $n=4$ : $\omega_k = e^{k\pi i/2}$, puis passer en forme algébrique.

#### Solution

Pour $n=4$, $\omega_k = e^{k\pi i/2}$, donc

$$\boxed{\omega_0 = 1,\quad \omega_1 = i,\quad \omega_2 = -1,\quad \omega_3 = -i.}$$

### I.3 — Marche aléatoire sur un carré

### Q37

> [!INDICATION]
> Par quelle rotation passe-t-on d'un point de la boussole au suivant dans le sens trigonométrique ? Dans le sens inverse ? Traduire chaque cas avec $r_\theta$, en distinguant les deux valeurs de $D_n$.

#### Solution

Si $D_n = 1$ (sens trigonométrique), $e^{i\pi D_n/2} = e^{i\pi/2} = i$ et $A_{n+1} = iA_n$ : quart de tour dans le sens direct. Si $D_n = -1$, $e^{i\pi D_n/2} = e^{-i\pi/2} = -i$ et $A_{n+1} = -iA_n$ : quart de tour dans le sens inverse. Dans les deux cas :

$$\boxed{A_{n+1} = e^{i\pi D_n/2}A_n.}$$

### Q38

> [!INDICATION]
> Utiliser la formule des probabilités totales avec le système complet $\{(A_n=v)\}$ : pour arriver en $1$, depuis quelles positions et avec quel sens ?

> [!INDICATION]
> Depuis $A_n=-i$ avec $D_n=1$, ou depuis $A_n=i$ avec $D_n=-1$ ; chaque cas a probabilité $\frac{1}{2}$.

#### Solution

Le système $\{(A_n=1),(A_n=i),(A_n=-1),(A_n=-i)\}$ est complet. Sachant $A_n = v$, on atteint $1$ à l'étape $n+1$ si et seulement si $(v,D_n) = (-i,1)$ ou $(v,D_n) = (i,-1)$, chaque cas se réalisant avec probabilité $\frac{1}{2}$ (sens équiprobable, quel que soit $v$). Par la formule des probabilités totales :

$$P(A_{n+1}=1) = \frac{1}{2}P(A_n=-i) + \frac{1}{2}P(A_n=i) = \boxed{\frac{1}{2}P(A_n=i) + \frac{1}{2}P(A_n=-i).}$$

### Q39

> [!INDICATION]
> Même démarche, en écrivant pour chaque direction d'arrivée les deux prédécesseurs possibles et le sens correspondant.

#### Solution

Par le même raisonnement (arriver en $i$ depuis $1$ avec $D_n=1$, ou depuis $-1$ avec $D_n=-1$, etc.) :

$$\boxed{P(A_{n+1}=i) = \frac{1}{2}P(A_n=1) + \frac{1}{2}P(A_n=-1),}$$

$$\boxed{P(A_{n+1}=-1) = \frac{1}{2}P(A_n=i) + \frac{1}{2}P(A_n=-i),}$$

$$\boxed{P(A_{n+1}=-i) = \frac{1}{2}P(A_n=1) + \frac{1}{2}P(A_n=-1).}$$

> [!METHODE]
> Ces quatre formules se lisent aussi sur la matrice de transition $M$ introduite ensuite : $U_{n+1} = M U_n$.

### Q40

> [!INDICATION]
> Observer la matrice $M$ : que dire de $M^T$ ? Conclure avec le théorème spectral.

#### Solution

$M$ est symétrique réelle ($M_{12}=M_{21}=\frac{1}{2}$, etc.) : d'après le théorème spectral, toute matrice symétrique réelle est diagonalisable dans une base orthonormée de $\mathbb{R}^4$. Donc $\boxed{M \text{ est diagonalisable dans } \mathbb{R}.}$

### Q41

> [!INDICATION]
> Une matrice est inversible si et seulement si son déterminant est non nul : regarder les lignes de $M$.

#### Solution

Les première et troisième lignes de $M$ sont égales, donc $\det M = 0$ :

$$\boxed{M \text{ n'est pas inversible.}}$$

(Autre lecture : $\ker M \neq \{0\}$, par exemple $M(1,0,-1,0)^T = 0$.)

### Q42

> [!INDICATION]
> Chercher un vecteur propre à coordonnées $\pm 1$ : tester par exemple $(1,-1,1,-1)^T$ et calculer $Mv$.

#### Solution

$$M\begin{pmatrix}1\\-1\\1\\-1\end{pmatrix} = \begin{pmatrix} \frac{-1-1}{2} \\ \frac{1+1}{2} \\ \frac{-1-1}{2} \\ \frac{1+1}{2} \end{pmatrix} = \begin{pmatrix}-1\\1\\-1\\1\end{pmatrix} = -\begin{pmatrix}1\\-1\\1\\-1\end{pmatrix}.$$

Le vecteur non nul $(1,-1,1,-1)^T$ est donc vecteur propre de $M$ pour la valeur propre $\boxed{-1}$.

### Q43

> [!INDICATION]
> Calculer directement $M(1,1,1,1)^T$ : chaque composante est une demi-somme de deux 1.

#### Solution

$$M\begin{pmatrix}1\\1\\1\\1\end{pmatrix} = \begin{pmatrix}1\\1\\1\\1\end{pmatrix}.$$

Donc $\boxed{(1,1,1,1)^T \text{ est vecteur propre de } M \text{, associé à la valeur propre } 1.}$

### Q44

> [!INDICATION]
> L'image de $M$ est engendrée par ses colonnes : comparer les quatre colonnes. Pour la diagonalisabilité, lister les sous-espaces propres (Q42, Q43, et $\ker M$) et leurs dimensions.

> [!INDICATION]
> $\dim\ker M$ se déduit du théorème du rang appliqué à la dimension de l'image trouvée.

#### Solution

Les colonnes de $M$ sont $c_1 = c_3 = (0,\frac{1}{2},0,\frac{1}{2})^T$ et $c_2 = c_4 = (\frac{1}{2},0,\frac{1}{2},0)^T$, non colinéaires. Donc

$$\operatorname{Im} M = \operatorname{Vect}(c_1,c_2), \quad \boxed{\text{une base de } \operatorname{Im} M \text{ est } \left\{(0,\tfrac{1}{2},0,\tfrac{1}{2})^T,\;(\tfrac{1}{2},0,\tfrac{1}{2},0)^T\right\}, \quad \dim\operatorname{Im} M = 2.}$$

Sous-espaces propres : $E_0 = \ker M = \{v : v_2+v_4=0,\ v_1+v_3=0\} = \operatorname{Vect}((1,0,-1,0)^T,(0,1,0,-1)^T)$ est de dimension 2 (théorème du rang : $\dim\ker M = 4-\dim\operatorname{Im}M = 2$). D'après Q43 et Q42, $1$ et $-1$ sont valeurs propres, donc $\dim E_1 \geq 1$ et $\dim E_{-1} \geq 1$. Les sous-espaces propres étant en somme directe, la somme de leurs dimensions est au plus $4$, ce qui impose $\dim E_1 = \dim E_{-1} = 1$ : $E_1 = \operatorname{Vect}((1,1,1,1)^T)$ et $E_{-1} = \operatorname{Vect}((1,-1,1,-1)^T)$. Ainsi

$$\dim E_1 + \dim E_{-1} + \dim E_0 = 1+1+2 = 4 = \dim\mathbb{R}^4,$$

ce qui prouve que $\mathbb{R}^4$ est somme directe des sous-espaces propres de $M$, i.e. que $M$ est diagonalisable dans $\mathbb{R}$.

### Q45

> [!INDICATION]
> Q38–Q39 s'écrivent matriciellement : $U_{n+1} = M U_n$, donc $U_n = M^n U_0$.

> [!INDICATION]
> Les puissances d'une matrice diagonale sont immédiates : comment les résultats de Q40 à Q44 permettent-ils d'en déduire $M^n$ ?

#### Solution

D'après Q38–Q39, avec $U_n = \big(P(A_n=1),P(A_n=i),P(A_n=-1),P(A_n=-i)\big)^T$ :

$$U_{n+1} = M U_n, \quad \text{donc } U_n = M^n U_0, \quad U_0 = (1,0,0,0)^T.$$

**Démarche** : diagonaliser $M$ dans la base de vecteurs propres déterminée en Q43–Q44 — valeurs propres $1,-1,0,0$, vecteurs propres $(1,1,1,1)^T$, $(1,-1,1,-1)^T$, $(1,0,-1,0)^T$, $(0,1,0,-1)^T$ — écrire $M = PDP^{-1}$ avec $D = \operatorname{diag}(1,-1,0,0)$, d'où $M^n = P\operatorname{diag}(1,(-1)^n,0,0)P^{-1}$ pour $n\geq 1$, puis calculer $U_n = M^nU_0$ ; chaque probabilité s'obtient en lisant une composante de $U_n$, ce qui fournit une expression de la forme $\alpha+\beta(-1)^n$. (Les calculs menés jusqu'au bout donnent, pour $n\geq 1$ : $P(A_n=\pm1) = \frac{1+(-1)^n}{4}$ et $P(A_n=\pm i) = \frac{1-(-1)^n}{4}$.)

### Partie II — Orthonormalité des lois de Rademacher

### II.1 — Un produit scalaire

### Q46

> [!INDICATION]
> $X(\Omega)=\{-1,1\}$ est fini : que vaut $E(X)$ avec la définition de l'espérance d'une variable discrète ?

#### Solution

Si $X$ suit une loi de Rademacher, $X(\Omega) = \{-1,1\}$ est fini, donc $\boxed{X \in V_f(\Omega)}$, et

$$E(X) = (-1)\cdot\frac{1}{2} + 1\cdot\frac{1}{2} = \boxed{0}.$$

### Q47

> [!INDICATION]
> Vérifier les deux propriétés de stabilité : la somme et la multiplication par un scalaire d'une variable à valeurs finies restent à valeurs finies.

#### Solution

$V_f(\Omega)$ est une partie de l'espace vectoriel des fonctions de $\Omega$ dans $\mathbb{R}$. La fonction nulle appartient à $V_f(\Omega)$. Si $X,Y \in V_f(\Omega)$ et $\lambda \in \mathbb{R}$ : $(X+Y)(\Omega) \subset X(\Omega)+Y(\Omega)$ est fini, et $(\lambda X)(\Omega) = \lambda X(\Omega)$ est fini ; donc $X+Y \in V_f(\Omega)$ et $\lambda X \in V_f(\Omega)$. C'en est donc un sous-espace vectoriel, et $\boxed{V_f(\Omega) \text{ est un } \mathbb{R}\text{-espace vectoriel}.}$

### Q48

> [!INDICATION]
> Vérifier les trois axiomes d'un produit scalaire ; la linéarité vient de celle de l'espérance, la positivité de $E(X^2) = \sum x^2 P(X=x)$.

> [!INDICATION]
> Pour le caractère défini : $E(X^2)=0$ entraîne $P(X=x)=0$ pour tout $x\neq 0$, donc $X=0$ presque sûrement.

#### Solution

Pour $X,Y,Z \in V_f(\Omega)$ et $\lambda \in \mathbb{R}$, $\Phi(X,Y)=E(XY)$ vérifie :

- **bilinéarité** : linéarité de l'espérance, $E((\lambda X+Y)Z) = \lambda E(XZ)+E(YZ)$ ;
- **symétrie** : $XY = YX$ ;
- **positivité** : $\Phi(X,X) = E(X^2) = \sum_{x\in X(\Omega)}x^2P(X=x) \geq 0$ ;
- **caractère défini** : si $\Phi(X,X)=0$, alors $P(X=x)=0$ pour tout $x\neq 0$, donc $X=0$ presque sûrement ; en identifiant les variables égales presque sûrement, $X=0$.

Donc $\boxed{\Phi \text{ est un produit scalaire sur } V_f(\Omega).}$

> [!PIEGE]
> « Presque sûrement » suffit pour le caractère défini : on identifie les variables égales presque sûrement, ce qui est l'usage sur $V_f(\Omega)$.

### II.2 — Orthonormalité et projection

### Q49

> [!INDICATION]
> Pour $i\neq j$, factoriser $E(X_iX_j)$ grâce à l'indépendance ; pour $i=j$, remarquer que $X_i^2=1$.

#### Solution

Pour $i\neq j$, par indépendance de $X_i$ et $X_j$ puis Q46 : $\Phi(X_i,X_j) = E(X_iX_j) = E(X_i)E(X_j) = 0\cdot 0 = 0$. De plus $X_i^2 = 1$ (car $X_i$ vaut $\pm 1$), donc $\Phi(X_i,X_i) = E(X_i^2) = E(1) = 1$. Ainsi

$$\boxed{(X_1,\dots,X_n) \text{ est une famille orthonormale de } (V_f(\Omega),\Phi).}$$

### Q50

> [!INDICATION]
> Toute famille orthonormale est libre ; ici elle engendre $F$ par définition.

#### Solution

Une famille orthonormale est libre (Q49), et elle engendre $F$ par définition : c'est une base de $F$, donc

$$\boxed{\dim F = n.}$$

### Q51

> [!INDICATION]
> Calculer $\Phi(X,X_i) = E(XX_i)$ en utilisant l'indépendance de $X$ et $X_i$, puis Q46.

> [!INDICATION]
> Conclure par bilinéarité : orthogonale à chaque générateur, donc à tout $F$.

#### Solution

Soit $X \in V_f(\Omega)$ indépendante de chaque $X_i$. Pour tout $i$, par indépendance puis Q46 : $\Phi(X,X_i) = E(XX_i) = E(X)E(X_i) = E(X)\cdot 0 = 0$. Donc $X$ est orthogonale à chaque $X_i$, et par bilinéarité à tout élément de $F = \operatorname{Vect}(X_1,\dots,X_n)$ :

$$\boxed{X \in F^\perp.}$$

### Q52

> [!INDICATION]
> Quelles valeurs prend $\frac{X_i+1}{2}$, et avec quelles probabilités ? Reconnaître ensuite la loi d'une somme de $n$ variables indépendantes de ce type.

> [!INDICATION]
> Pour la distance, séparer dans $X$ la combinaison linéaire des $X_i$ et la partie constante. Où se situe une variable constante par rapport à $F$ (Q46 ou Q51) ?

#### Solution

**Loi de $X$.** Pour tout $i$, posons $B_i = \frac{X_i+1}{2}$. Cette variable vaut $1$ si $X_i = 1$ et $0$ si $X_i = -1$ : elle suit la loi de Bernoulli de paramètre $\frac{1}{2}$. Les $B_i$ sont mutuellement indépendantes, car les $X_i$ le sont. Leur somme $X$ compte les indices $i$ tels que $X_i = 1$ et suit donc la loi binomiale $\mathcal{B}(n,\frac{1}{2})$. Ainsi $X(\Omega) = \{0,\dots,n\}$ et

$$\boxed{P(X = j) = \binom{n}{j}\frac{1}{2^n}, \quad j\in\{0,\dots,n\}.}$$

**Distance à $F$.** Notons $C$ la variable aléatoire constante égale à $1$, qui appartient à $V_f(\Omega)$, et $Y = \frac{1}{2}\sum_{i=1}^n X_i$, qui appartient à $F$. Alors

$$X = \sum_{i=1}^n \frac{X_i}{2} + \frac{n}{2} = Y + \frac{n}{2}\,C.$$

Pour tout $i$, $\Phi(C,X_i) = E(X_i) = 0$ d'après Q46 (c'est aussi Q51, une variable constante étant indépendante de chaque $X_i$). Par bilinéarité, $C \in F^\perp$. Comme $Y \in F$ et $X - Y = \frac{n}{2}C \in F^\perp$, $Y$ est le projeté orthogonal de $X$ sur $F$. Enfin $\lVert C\rVert^2 = E(C^2) = 1$, donc

$$\boxed{d(X,F) = \lVert X-Y\rVert = \frac{n}{2}\,\lVert C\rVert = \frac{n}{2}.}$$

> [!METHODE]
> Pour calculer $d(X,F)$, écrire $X = Y + Z$ avec $Y \in F$ et $Z \in F^\perp$ : alors $Y = p_F(X)$ et $d(X,F) = \lVert Z\rVert$. La formule $p_F(X) = \sum_i \Phi(X,X_i)\,X_i$ redonne ici $Y$, car $\Phi(X,X_i) = \frac{1}{2}$ pour tout $i$.

> [!PIEGE]
> Ne pas oublier le « $+1$ » de l'énoncé : $X$ n'est pas $\frac{1}{2}\sum X_i$ et n'appartient pas à $F$. La constante $\frac{n}{2}$ est orthogonale à $F$ : c'est elle qui donne la distance.

## Bilan

- **Problème 1** : $g(x)=x^x$ se lit comme $e^{x\ln x}$ ; dérivée $(1+\ln x)x^x$, minimum $e^{-1/e}$ en $e^{-1}$, limites $1$ en $0^+$ et $+\infty$ en $+\infty$ ; tangente en 1 : $y=x$, courbe au-dessus (Q4–Q5) ; graphiquement $e^{-1}<\int_0^1 x^x\,\mathrm{d}x<1$, et exactement $\int_0^1 x^x\,\mathrm{d}x = \sum_{n\geq 0}\frac{(-1)^n}{(n+1)^{n+1}}$ (à $1/27$ près, $S_1=3/4$) ; $f(x,y)=x^y-x$ a pour unique point critique $(1,1)$ (valeur 0), point col : $f(1+h,1+h)\sim h^2$ (Q4) et $f(1+h,1-h)\sim -h^2$ (Q17) ; plan tangent $z=0$, traversé par la surface.
- **Problème 2** : l'identité $\sum_{k=-n}^n e^{2ikx}=\frac{\sin((2n+1)x)}{\sin x}$ permet de dominer l'intégrande par $(2n+1)e^{-x}$ (convergence de $I_n$) puis de découper en paquets de longueur $\pi$ ; après le changement de variables $t=2x-2p\pi$, on reconnaît les coefficients de Fourier de $f(t)=e^{-t/2}$ : $I_n = \frac{\pi}{1-e^{-\pi}}\left(\frac{a_0(f)}{2}+\sum_{k=1}^n a_k(f)\right)$, et Dirichlet en 0 donne $\lim I_n = \frac{\pi}{2}\frac{1+e^{-\pi}}{1-e^{-\pi}}$.
- **Problème 3** : rotation complexe $z\mapsto e^{i\theta}z$ ; racines $n$-ièmes $\omega_k = e^{2k\pi i/n}$ permutées cycliquement par $r_{2\pi/n}$ ; la marche sur le carré a pour matrice de transition $M$ (symétrique, de spectre $\{1,-1,0,0\}$), d'où $U_n = M^nU_0$ et $P(A_n=\pm1)=\frac{1+(-1)^n}{4}$, $P(A_n=\pm i)=\frac{1-(-1)^n}{4}$ pour $n\geq 1$ ; $\Phi(X,Y)=E(XY)$ munit $V_f(\Omega)$ d'une structure euclidienne, les lois de Rademacher indépendantes forment une famille orthonormale, et $X=\sum_{i=1}^n\frac{X_i+1}{2}$ suit la loi binomiale $\mathcal{B}(n,\frac{1}{2})$ ; son projeté orthogonal sur $F$ est $\frac{1}{2}\sum X_i$, d'où $d(X,F)=\frac{n}{2}$.

Méthodes à retenir : passer par $e^{x\ln x}$ pour $x^x$ ; croissance comparée pour les limites en $0^+$ ; IPP en dérivant le logarithme, puis récurrence (Q9–Q10) ; majoration du reste pour intégrer terme à terme (Q12) et choisir le rang de troncature (Q14) ; DL composés pour les points critiques (Q17–Q19) ; identité géométrique finie du noyau de Dirichlet (Q23) ; domination puis découpage en paquets (Q24–Q25) ; changement de variables $t=2x-2p\pi$ et $e^{2ikp\pi}=1$ (Q27) ; Dirichlet en un point de discontinuité = demi-somme des limites (Q30) ; théorème spectral pour $M$ symétrique (Q40) ; indépendance $\Rightarrow$ $E(XY)=E(X)E(Y)$ (Q49, Q51) ; loi binomiale pour une somme de variables de Bernoulli indépendantes, puis décomposition sur $F$ et $F^\perp$ pour calculer une distance (Q52).

Prérequis à revoir si besoin : croissance comparée et DL usuels, restes de séries, théorème de Dirichlet, théorème spectral et réduction, espérance et indépendance, produits scalaires et projection orthogonale.
