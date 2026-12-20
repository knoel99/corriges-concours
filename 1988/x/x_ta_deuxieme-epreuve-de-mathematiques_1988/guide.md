# X TA — Deuxième épreuve de mathématiques 1988 · Corrigé guidé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | GPT-6.2 Sol | ultra · standard | non renseignée | — |
| Révision | Claude Haiku 5.5 | max · standard | 20/12/2026 | [voir le diff](https://github.com/knoel99/corriges-concours/commit/7067d0d6d1f82f34fd111b2c7e2c0461b1b6a251#diff-297aa316977ab2a52626de21ec9f8f7b4d1ee706ff186f4dfb3e9f317ea7efaa) |

## Présentation du sujet

Cette épreuve de quatre heures enchaîne trois calculs. La partie I construit deux fonctions périodiques, puis évalue leurs séries de Fourier en des points où beaucoup de termes se simplifient. La partie II développe les quotients hyperboliques en sommes géométriques finies, avec reste, afin de calculer les intégrales $F$ et $G$. La partie III utilise ces formules pour calculer les intégrales qui correspondent aux dérivées de $F$ et $G$.

Les prolongements, les coefficients de Fourier et les valeurs particulières des intégrales sont de bons points d'entrée si un passage à la limite bloque. Dans la partie II, garder du temps pour justifier l'intégration des développements. Dans la partie III, la difficulté est de trouver une majoration commune à tout un segment de paramètres. Le calcul final des dérivées est court.

## Partie I

On fixe un réel $x$ strictement positif et non entier.

**Rappel de cours.** Une fonction paire a des coefficients de Fourier en sinus nuls et une fonction impaire a des coefficients en cosinus nuls. Dans la convention utilisée ici, le terme constant vaut la moitié du coefficient de cosinus d'indice zéro. Le théorème de Dirichlet donne, pour une fonction périodique de classe $\mathcal C^1$ par morceaux, la convergence ponctuelle vers la demi-somme des limites latérales. La Q4 en donne une preuve pour les fonctions de ce sujet.

### Q1

> [!INDICATION]
> Ramener tout réel à un représentant dans un intervalle de longueur $2\pi$.

> [!INDICATION]
> Examiner séparément la classe de $\pi$. Traduire l'imparité et la périodicité en deux relations entre les valeurs aux extrémités.

#### Solution

**I.1 a)** Pour $t\in\mathbb R$, soit $s$ son représentant modulo $2\pi$. On le choisit dans $]-\pi,\pi]$ et on pose $u(t)=\cos(xs)$.

L'égalité des valeurs de $\cos(xt)$ aux deux bornes assure le prolongement sur $[-\pi,\pi]$. La parité du cosinus donne celle de $u$, y compris sur la classe de $\pi$, qui est invariante par changement de signe.

Pour $v$, l'imparité donne $v(-\pi)=-v(\pi)$ et la périodicité donne $v(-\pi)=v(\pi)$. On est donc conduit à poser

$$
\boxed{v((2k+1)\pi)=0}
$$

pour tout $k\in\mathbb Z$. Sur les autres classes on pose $v(t)=\sin(xs)$. Ce choix définit un prolongement impair et $2\pi$-périodique. **Les deux prolongements sont uniques**, puisque toutes leurs valeurs sont imposées sur un intervalle représentant les classes modulo $2\pi$.

> [!METHODE]
> Un intervalle semi-ouvert de longueur égale à la période donne un représentant unique. Pour conserver les deux bornes dans la donnée initiale, il faut vérifier qu'elles portent la même valeur.

### Q2

> [!INDICATION]
> Sur une période, étudier les valeurs remarquables et le signe des dérivées de $\cos(2t/3)$ et $\sin(2t/3)$.

> [!INDICATION]
> Aux extrémités, distinguer les limites des arcs et les valeurs fixées par le prolongement.

#### Solution

**I.1 b)** Fixons $x=2/3$. La courbe de $u$ est croissante sur $[-\pi,0]$ et décroissante sur $[0,\pi]$.

Aux deux bornes, $u$ vaut $-1/2$. Son maximum vaut $1$ en zéro.

Ses zéros sont $-3\pi/4$ et $3\pi/4$. Le raccord en chaque multiple impair de $\pi$ est anguleux.

La branche de $v$ part de la limite $-\sqrt3/2$ au bord gauche. Elle descend au minimum $-1$ en $-3\pi/4$. Il monte ensuite jusqu'au maximum $1$ en $3\pi/4$ en passant par l'origine.

Il redescend vers $\sqrt3/2$ au bord droit. En $\pm\pi$, la valeur de $v$ est zéro.

Croquis sur une période. Les cercles vides indiquent les extrémités exclues de l'arc.

```text
u
 1                ···●···
                ···  │  ····
              ··     │     ··
1/2         ···      │      ···
           ··        │        ··
          ··         │         ··
 0   ───·●·──────────┼───────────●·───
       ··            │            ··
      ··             │             ··
-1/2 ●·              │               ●
     −π    −3π/4     0      3π/4    π

v
 1                   │        ···●···
                     │      ···     ·○
                     │    ··
1/2                  │   ··
                     │ ··
                     │··
 0   ●───────────────●·──────────────●
                   ··│
                  ·· │
-1/2            ···  │
               ··    │
     ○·     ····     │
-1    ···●···        │
     −π    −3π/4     0      3π/4    π
```

**Les deux tracés se répètent par translations horizontales de $2k\pi$.**

> [!METHODE]
> Pour prolonger le tracé, décaler les arcs et leurs pastilles pleines ensemble. Au raccord de $v$, les deux arcs adjacents donnent deux limites distinctes et la valeur ponctuelle se lit sur l'axe.

### Q3

> [!INDICATION]
> Transformer chaque produit en somme ou différence de cosinus avant d'intégrer.

> [!INDICATION]
> Utiliser le fait que $n$ soit entier pour simplifier les sinus obtenus aux bornes.

#### Solution

**I.1 c)** On transforme le produit des cosinus en demi-somme des cosinus de fréquences $x-n$ et $x+n$. Le produit des sinus donne la demi-différence des mêmes cosinus. Comme $x\pm n\ne 0$ et $\sin((x\pm n)\pi)=(-1)^n\sin(\pi x)$, il vient

$$
A_n=\frac{(-1)^n\sin(\pi x)}{\pi}\left(\frac1{x-n}+\frac1{x+n}\right).
$$

$$
B_n=\frac{(-1)^n\sin(\pi x)}{\pi}\left(\frac1{x-n}-\frac1{x+n}\right).
$$

Pour tout $n\in\mathbb N$, on a donc

$$
\boxed{A_n=\frac{2(-1)^n x\sin(\pi x)}{\pi(x^2-n^2)}}.
$$

$$
\boxed{B_n=\frac{2(-1)^n n\sin(\pi x)}{\pi(x^2-n^2)}}.
$$

> [!PIEGE]
> Dans le calcul de $B_n$, le cosinus de fréquence $x+n$ intervient avec le signe moins. Le cas $n=0$ fournit un contrôle immédiat puisque le facteur $\sin(nt)$ est alors nul.

### Q4

> [!INDICATION]
> Identifier les coefficients à l'aide des parités. Pour la convergence, comparer la valeur de chaque fonction à la demi-somme de ses limites latérales.

> [!INDICATION]
> Écrire la somme de Fourier sous forme d'intégrale à l'aide de la somme finie des cosinus. Isoler un petit segment près de l'origine avant d'intégrer par parties.

#### Solution

**I.1 d)** Par parité, la série de $u$ a pour coefficients de cosinus les $A_n$ et ses coefficients de sinus sont nuls. La série de $v$ a pour coefficients de sinus les $B_n$ et ses coefficients de cosinus sont nuls.

Pour justifier la convergence, soit $w$ l'une des deux fonctions, de classe $\mathcal C^1$ par morceaux (Q2). Posons $m_t=(w(t+)+w(t-))/2$ et notons $S_Nw$ la somme de Fourier jusqu'à l'ordre $N$. La somme finie des exponentielles donne le noyau

$$
D_N(s)=1+2\sum_{n=1}^N\cos(ns).
$$

Pour $0<s\le\pi$, il s'écrit

$$
D_N(s)=\frac{\sin((N+1/2)s)}{\sin(s/2)}.
$$

En intégrant les termes de la somme finie et en utilisant la périodicité, on obtient

$$
S_Nw(t)=\frac1{2\pi}\int_{-\pi}^{\pi}w(t-s)D_N(s)\,ds.
$$

Cette écriture vient de $\cos(n(t-y))$ sous la forme $\cos(nt)\cos(ny)+\sin(nt)\sin(ny)$. Chaque terme intégré sur une période produit ainsi le coefficient correspondant. Le changement de variable $s=t-y$ ramène le noyau à la variable d'intégration.

Le noyau est pair et son intégrale sur $[-\pi,\pi]$ vaut $2\pi$. Par conséquent,

$$
S_Nw(t)-m_t=\frac1{2\pi}\int_0^\pi
\frac{w(t+s)+w(t-s)-2m_t}{\sin(s/2)}\sin((N+1/2)s)\,ds.
$$

Le quotient est borné au voisinage de zéro, puisque son numérateur est $O(s)$ pour les branches trigonométriques latérales. Sur $[\varepsilon,\pi]$, ce quotient est de classe $\mathcal C^1$ par morceaux. L'intégration par parties sur chacun de ces morceaux donne une intégrale qui tend vers zéro.

La contribution de $[0,\varepsilon]$ est de module au plus $C_t\varepsilon$, indépendamment de $N$. En laissant $\varepsilon$ tendre vers zéro, on obtient $S_Nw(t)\to m_t$.

Pour $u$, la continuité donne $m_t=u(t)$. Pour $v$, la même conclusion vaut aux points de continuité et, en $(2k+1)\pi$, les limites sont opposées et la valeur est zéro. On déduit de Q3, pour tout $t\in\mathbb R$,

$$
\boxed{u(t)=\frac{\sin(\pi x)}{\pi x}+
\frac{2\sin(\pi x)}{\pi}\sum_{n=1}^{\infty}\frac{(-1)^n x}{x^2-n^2}\cos(nt)}.
$$

$$
\boxed{v(t)=\frac{2\sin(\pi x)}{\pi}\sum_{n=1}^{\infty}\frac{(-1)^n n}{x^2-n^2}\sin(nt)}.
$$

> [!PIEGE]
> La valeur limite d'une série de Fourier au raccord dépend des limites latérales. Pour $v$, c'est le choix de la valeur zéro aux raccords qui fait coïncider la série avec la fonction partout.

### Q5

> [!INDICATION]
> Chercher deux points d'évaluation où les $\cos(nt)$ prennent des valeurs particulièrement simples. Distinguer les cas où ces valeurs dépendent ou non de la parité de $n$.

#### Solution

**I.2 a)** En prenant $t=0$ dans la série de $u$, on obtient $u(0)=1$.

En prenant $t=\pi$, on utilise $u(\pi)=\cos(\pi x)$ et $\cos(n\pi)=(-1)^n$. Comme $\sin(\pi x)\ne0$, on trouve respectivement

$$
\boxed{\frac1{\sin(\pi x)}=\frac1{\pi x}+
\frac2\pi\sum_{n=1}^\infty\frac{(-1)^n x}{x^2-n^2}}.
$$

$$
\boxed{\cot(\pi x)=\frac1{\pi x}+
\frac2\pi\sum_{n=1}^\infty\frac{x}{x^2-n^2}}.
$$

> [!METHODE]
> Les évaluations en $0$ et en $\pi$ distinguent les indices grâce au facteur $(-1)^n$. Dans les deux cas, conserver la contribution constante avant de diviser par $\sin(\pi x)$.

### Q6

> [!INDICATION]
> Réunir les deux identités de la question précédente en séparant les termes d'indice pair et impair. On obtient deux équations pour les deux sommes.

> [!INDICATION]
> Ramener les combinaisons de la cotangente et de l'inverse du sinus à un angle moitié.

#### Solution

**I.2 b)** Considérons la série de terme $x/(x^2-n^2)$ pour $n\ge1$. On note $O$ la somme de ses termes d'indice impair et $P$ celle de ses termes d'indice pair. La convergence absolue permet de séparer les deux familles. Les identités de Q5 donnent

$$
P+O=\frac{\pi}{2}\cot(\pi x)-\frac{1}{2x}.
$$

$$
P-O=\frac{\pi}{2\sin(\pi x)}-\frac{1}{2x}.
$$

Pour détailler la simplification, posons $\theta=\pi x$. Les deux combinaisons de Q5 s'expriment par

$$
\cot\theta-\frac1{\sin\theta}=-\tan(\theta/2).
$$

$$
\cot\theta+\frac1{\sin\theta}=\cot(\theta/2).
$$

La première identité résulte de la factorisation de $(\cos\theta-1)/\sin\theta$, la seconde de celle de $(\cos\theta+1)/\sin\theta$.

En soustrayant puis en additionnant les deux égalités et en utilisant les formules d'angle moitié, on obtient

$$
\boxed{\sum_{n=0}^\infty\frac{x}{x^2-(2n+1)^2}=-\frac{\pi}{4}\tan\!\left(\frac{\pi x}{2}\right)}.
$$

$$
\boxed{\sum_{n=1}^\infty\frac{x}{x^2-4n^2}=\frac{\pi}{4}\cot\!\left(\frac{\pi x}{2}\right)-\frac{1}{2x}}.
$$

> [!METHODE]
> Comparer une somme et sa version alternée permet d'isoler les indices pairs et impairs. On vérifie d'abord que les deux séries utilisées convergent.

### Q7

> [!INDICATION]
> Revenir à la série de $v$. Chercher un point d'évaluation où les sinus d'indice pair s'annulent.

> [!INDICATION]
> Pour les indices impairs, garder la trace du signe de $\sin((2n+1)t)$ et utiliser ensuite la formule de l'angle double.

#### Solution

**I.3** On évalue la série de $v$ en $t=\pi/2$. Les termes d'indice pair s'annulent, et pour les indices impairs $\sin((2n+1)\pi/2)=(-1)^n$. En appliquant cette sélection aux sommes partielles, Q4 donne

$$
\sin\!\left(\frac{\pi x}{2}\right)=\frac{2\sin(\pi x)}{\pi}
\sum_{n=0}^\infty\frac{(-1)^{n+1}(2n+1)}{x^2-(2n+1)^2}.
$$

La formule du sinus de l'angle double et l'hypothèse $x\notin\mathbb Z$ donnent

$$
\boxed{\sum_{n=0}^\infty\frac{(-1)^{n+1}(2n+1)}{x^2-(2n+1)^2}
=\frac{\pi}{4\cos(\pi x/2)}}.
$$

> [!PIEGE]
> Les termes survivants ont un module équivalent à $1/(2n+1)$. L'évaluation se justifie en supprimant les termes nuls dans les sommes partielles, ce qui conserve l'ordre des termes.

## Partie II

On fixe $x\in]-1,1[$. On note $F(x)$ et $G(x)$ les intégrales des fonctions introduites respectivement en Q8 et Q15. Dans les deux cas, le domaine d'intégration est $[0,+\infty[$.

**Rappel de cours.** Pour une série géométrique de raison $q$, le reste après le terme d'indice $p$ s'obtient en multipliant le premier terme omis par l'inverse de $1$ moins la raison. Avec une intégrale impropre, on peut intégrer la somme finie puis montrer que l'intégrale du reste tend vers zéro. La majoration porte alors directement sur l'erreur du calcul de l'intégrale.

### Q8

> [!INDICATION]
> Comparer le numérateur et le dénominateur à des exponentielles. Pour traiter les deux signes de $x$, utiliser la parité du cosinus hyperbolique.

#### Solution

**II.1 a)** La fonction $f(t)=\cosh(xt)/\cosh t$ est continue sur $[0,+\infty[$. Comme $\cosh(xt)\le e^{|x|t}$ et $\cosh t\ge e^t/2$ pour $t\ge0$, on obtient

$$
|f(t)|\le 2e^{-(1-|x|)t}.
$$

L'exponentielle est intégrable, puisque $1-|x|>0$. **L'intégrale qui définit $F(x)$ converge.**

### Q9

> [!INDICATION]
> Choisir un changement de variable dont la dérivée fait apparaître un cosinus hyperbolique : celui du dénominateur pour $F(0)$, celui du numérateur pour $F(1/2)$.

> [!INDICATION]
> Utiliser une identité hyperbolique pour obtenir une fraction rationnelle du type $1/(1+u^2)$ après un changement d'échelle.

#### Solution

**II.1 b)** Dans $F(0)$, on pose $u=\sinh t$, de sorte que $du=\cosh t\,dt$. Comme $\cosh^2t=1+u^2$, on en déduit

$$
F(0)=\int_0^\infty\frac{du}{1+u^2}.
$$

Dans $F(1/2)$, on pose $u=\sinh(t/2)$. Alors $2\,du=\cosh(t/2)\,dt$ et $\cosh t=1+2u^2$, d'où

$$
F(1/2)=2\int_0^\infty\frac{du}{1+2u^2}.
$$

La primitive $\arctan$, avec une remise à l'échelle pour la seconde intégrale, donne

$$
\boxed{F(0)=\frac{\pi}{2}}.
$$

$$
\boxed{F(1/2)=\frac{\pi}{\sqrt2}}.
$$

> [!METHODE]
> Faire les changements de variable sur une intégrale à borne supérieure finie. Ici les deux variables de substitution croissent vers l'infini et on utilise la même limite de la fonction $\arctan$.

### Q10

> [!INDICATION]
> Développer $\cosh(xt)$ en exponentielles et vérifier le signe de chacun des deux taux de décroissance.

#### Solution

**II.2 a)** Avec $f_n(t)=2(-1)^n\cosh(xt)e^{-(2n+1)t}$, le développement du cosinus hyperbolique fait apparaître deux exponentielles de taux $2n+1-x$ et $2n+1+x$. Les taux sont strictement positifs. L'intégrale de $f_n$ converge donc absolument et vaut

$$
J_n(x)=(-1)^n\left(\frac1{2n+1-x}+\frac1{2n+1+x}\right).
$$

Ainsi,

$$
\boxed{J_n(x)=\frac{2(-1)^{n+1}(2n+1)}{x^2-(2n+1)^2}}.
$$

> [!METHODE]
> Vérifier la positivité des taux au plus petit indice suffit, puisqu'ils augmentent de $2$ à chaque pas. Cela assure que chacune des deux primitives possède une limite à l'infini.

### Q11

> [!INDICATION]
> Dans $f_n(t)$, regrouper tout ce qui dépend de $n$ en une puissance. Sommer jusqu'à $p$ inclus puis reconnaître le facteur qui correspond à $f$.

#### Solution

**II.2 b)** La somme $S_p=\sum_{n=0}^p f_n$ est obtenue par la formule de la somme géométrique finie de raison $-e^{-2t}$. Le facteur $2\cosh(xt)e^{-t}/(1+e^{-2t})$ vaut $f(t)$. On trouve, pour tout $t\ge0$,

$$
\boxed{S_p(t)=f(t)\bigl(1-(-e^{-2t})^{p+1}\bigr)}.
$$

$$
\boxed{R_p(t)=f(t)(-e^{-2t})^{p+1}}.
$$

> [!PIEGE]
> La formule de somme finie s'applique même en $t=0$, où la raison vaut $-1$. La série infinie des $f_n(0)$ diverge.

### Q12

> [!INDICATION]
> Comparer $|x|t$ et $t$ dans le cosinus hyperbolique. Il reste à intégrer la majorante exponentielle obtenue à partir de Q11.

#### Solution

**II.2 c)** La fonction $\cosh$ est paire et croissante sur $[0,+\infty[$. Comme $|x|t\le t$, on a $0<f(t)\le1$. Il s'ensuit que

$$
|R_p(t)|\le e^{-2(p+1)t}.
$$

En intégrant la majoration,

$$
\int_0^\infty |R_p(t)|\,dt\le\frac1{2(p+1)}.
$$

Par conséquent, **l'intégrale de $R_p$ tend vers zéro quand $p$ tend vers l'infini**.

> [!METHODE]
> Le reste est proche de zéro rapidement pour $t$ éloigné de zéro. Près de zéro, sa borne est d'ordre $1$ mais l'intégrale de la majorante est de taille $1/(p+1)$ sur toute la demi-droite.

### Q13

> [!INDICATION]
> Intégrer l'identité définissant le reste pour un $p$ fini. Utiliser ensuite Q12.

#### Solution

**II.3 a)** En intégrant l'identité finie $f=S_p+R_p$, on obtient

$$
F(x)-\sum_{n=0}^p J_n(x)=\int_0^\infty R_p(t)\,dt.
$$

Q12 permet de passer à la limite, d'où

$$
\boxed{F(x)=\sum_{n=0}^\infty J_n(x)}.
$$

> [!METHODE]
> Le passage à la limite utilise le contrôle de l'intégrale du reste. La série des intégrales hérite de l'ordre des sommes finies et peut converger même si la série de leurs modules diverge.

### Q14

> [!INDICATION]
> Comparer $J_n(x)$ au terme de la série de I.3. Pour couvrir le domaine entier, regarder le signe de $x$ et traiter la valeur centrale.

#### Solution

**II.3 b)** Pour $0<x<1$, la formule de Q10 et la somme calculée en I.3 donnent

$$
F(x)=2\,\frac{\pi}{4\cos(\pi x/2)}.
$$

L'intégrale $F$ est paire. La valeur $F(0)$, obtenue en Q9, coïncide avec la formule en zéro. Ainsi, sur $]-1,1[$,

$$
\boxed{F(x)=\frac{\pi}{2\cos(\pi x/2)}}.
$$

En $x=1/2$, on retrouve bien $\pi/\sqrt2$.

> [!PIEGE]
> I.3 suppose $x$ positif et non entier. La parité et le calcul direct de $F(0)$ permettent de conclure sur le domaine complet.

### Q15

> [!INDICATION]
> Étudier le quotient près de zéro avec des équivalents ou un développement limité. À l'infini, faire apparaître le terme dominant dans le dénominateur.

#### Solution

**II.4 a)** Pour $t>0$, on pose $g(t)=\sinh(xt)/\sinh t$, et l'énoncé fixe $g(0)=x$. Au voisinage de zéro, $\sinh(xt)=xt+o(t)$ et $\sinh t=t+o(t)$. Le quotient tend donc vers $x$, ce qui établit la continuité en zéro.

Pour $t\ge1$, le dénominateur est minoré par $(1-e^{-2})e^t/2$, tandis que $|\sinh(xt)|\le e^{|x|t}$. Ainsi,

$$
|g(t)|\le \frac{2}{1-e^{-2}}e^{-(1-|x|)t}.
$$

**La fonction $g$ est continue sur $[0,+\infty[$ et l'intégrale $G(x)$ converge absolument.**

> [!METHODE]
> Traiter séparément les deux bornes d'une intégrale impropre. Ici la continuité après prolongement règle l'origine et la décroissance exponentielle règle la borne infinie.

### Q16

> [!INDICATION]
> Pour $x=1/2$, transformer le sinus hyperbolique du dénominateur par une formule d'angle double. Ramener l'intégrale à une valeur déjà calculée.

#### Solution

**II.4 b)** Le numérateur de $g$ est nul lorsque $x=0$, donc

$$
\boxed{G(0)=0}.
$$

Lorsque $x=1/2$, l'identité $\sinh t=2\sinh(t/2)\cosh(t/2)$ et le changement de variable $u=t/2$ donnent

$$
G(1/2)=\int_0^\infty\frac{du}{\cosh u}.
$$

D'après Q9,

$$
\boxed{G(1/2)=\frac{\pi}{2}}.
$$

> [!METHODE]
> La formule de duplication de $\sinh$ annule le facteur $\sinh(t/2)$ pour $t>0$. Le prolongement en zéro est cohérent avec la valeur du quotient simplifié en zéro.

### Q17

> [!INDICATION]
> Écrire $\sinh t$ à l'aide des exponentielles pour reconnaître une raison géométrique. Reprendre le contrôle du reste de II.2.

> [!INDICATION]
> Après intégration, réduire la différence de fractions au même dénominateur et repérer dans I.2 b) la famille d'indices concernée.

#### Solution

**II.5** Pour $n\ge0$, posons $g_n(t)=2\sinh(xt)e^{-(2n+1)t}$. Pour $t>0$, la somme géométrique finie de raison $e^{-2t}$ donne

$$
g(t)-\sum_{n=0}^p g_n(t)=g(t)e^{-2(p+1)t}.
$$

L'identité vaut aussi en $t=0$, puisque chaque $g_n(0)$ est nul. Par croissance et imparité de $\sinh$, on a $|g(t)|\le1$. L'intégrale du reste est donc de module au plus $1/(2p+2)$. Comme $2n+1\pm x>0$, l'intégration des deux exponentielles donne

$$
\int_0^\infty g_n(t)\,dt=\frac1{2n+1-x}-\frac1{2n+1+x}.
$$

En intégrant la somme finie puis en passant à la limite, on obtient

$$
G(x)=-2\sum_{n=0}^\infty\frac{x}{x^2-(2n+1)^2}.
$$

Pour $0<x<1$, la première somme de I.2 b) permet de conclure. L'imparité de $G$ et la valeur en zéro étendent le résultat à $]-1,1[$,

$$
\boxed{G(x)=\frac{\pi}{2}\tan\!\left(\frac{\pi x}{2}\right)}.
$$

En $x=1/2$, on retrouve $\pi/2$.

> [!PIEGE]
> Conserver ensemble les deux fractions issues de l'intégration de chaque $g_n$. Chacune prise séparément ferait apparaître une série de type harmonique. Leur différence est d'ordre $1/n^2$.

## Partie III

Pour $x\in]-1,1[$, on étudie les intégrales

$$
A(x)=\int_0^\infty\frac{t\sinh(xt)}{\cosh t}\,dt.
$$

$$
B(x)=\int_0^\infty\frac{t\cosh(xt)}{\sinh t}\,dt.
$$

**Rappel de cours.** Pour une intégrale à paramètre, on peut commencer par dériver une intégrale sur un segment. Si les fonctions convergent en un point et si leurs dérivées convergent uniformément sur un segment de paramètres, la limite est dérivable sur ce segment, de dérivée la limite des dérivées. Le théorème fondamental de l'analyse permet alors de retrouver la dérivée de la fonction limite.

### Q18

> [!INDICATION]
> Étudier les limites en zéro séparément. À l'infini, adapter les majorations des intégrandes de II.1 et II.4 au facteur $t$ supplémentaire.

#### Solution

**III.1** En zéro, les deux intégrandes tendent respectivement vers $0$ et $1$ : pour $A$, $t\sinh(xt)/\cosh t\sim xt^2$ ; pour $B$, $t\cosh(xt)/\sinh t\to1$, car $\sinh t/t\to1$ et $\cosh(xt)\to1$.

Pour $t\ge1$, les estimations de Q8 et Q15 sur les fonctions hyperboliques majorent leurs modules par $C t e^{-(1-|x|)t}$, où $C=2/(1-e^{-2})$ convient pour les deux. Cette fonction est intégrable puisque $|x|<1$. **Les deux intégrales convergent absolument.**

> [!METHODE]
> Un facteur polynomial devant une exponentielle décroissante reste intégrable à l'infini. Ici on peut le vérifier par une intégration par parties de la majorante.

### Q19

> [!INDICATION]
> Suivre les troncatures proposées. Examiner les deux intervalles omis pour $G_n$ et l'intervalle omis pour $F_n$.

> [!INDICATION]
> Fixer $r<1$ et chercher des majorations valables simultanément pour $|x|\le r$. Intégrer les dérivées tronquées entre $0$ et $x$ pour exploiter ces bornes.

#### Solution

**III.2** Pour $n\ge1$, considérons les intégrales tronquées

$$
F_n(x)=\int_0^n\frac{\cosh(xt)}{\cosh t}\,dt.
$$

$$
G_n(x)=\int_{1/n}^n\frac{\sinh(xt)}{\sinh t}\,dt.
$$

Sur chaque segment tronqué, les dérivées secondes en $x$ des intégrandes sont bornées uniformément en $t$ au voisinage d'un paramètre fixé. La formule de Taylor donne donc un reste $O(h^2)$ uniforme en $t$ pour un accroissement $h$ du paramètre.

En intégrant le développement puis en faisant tendre $h$ vers zéro, on obtient

$$
F_n'(x)=\int_0^n\frac{t\sinh(xt)}{\cosh t}\,dt.
$$

$$
G_n'(x)=\int_{1/n}^n\frac{t\cosh(xt)}{\sinh t}\,dt.
$$

Fixons $0<r<1$ et $|x|\le r$. Les estimations de Q18 majorent les deux intégrandes en module par $Ct e^{-(1-r)t}$ pour $t\ge1$.

Pour $0<t\le1$, on a $t/\sinh t\le1$ et $\cosh(xt)\le\cosh r$. Il vient

$$
|A(x)-F_n'(x)|\le C\int_n^\infty t e^{-(1-r)t}\,dt.
$$

$$
|B(x)-G_n'(x)|\le \frac{\cosh r}{n}+C\int_n^\infty t e^{-(1-r)t}\,dt.
$$

Les dérivées convergent donc uniformément sur $[-r,r]$, et les limites $A$ et $B$ y sont continues.

Par convergence des intégrales, $F_n(x)\to F(x)$. Pour $G_n$, les morceaux omis vérifient $\left|\int_0^{1/n}\frac{\sinh(xt)}{\sinh t}\,dt\right|\le\frac1n$ (car $|g|\le1$ par Q17) et $\int_n^\infty$ tend vers zéro : $G_n(x)\to G(x)$.

Par exemple, pour $F_n$, le contrôle du passage à la limite vaut pour les deux signes de $x$ puisque

$$
\left|\int_0^x\bigl(F_n'(s)-A(s)\bigr)\,ds\right|
\le r\sup_{|s|\le r}|F_n'(s)-A(s)|.
$$

La même borne, avec $G_n'$ et $B$, tend vers zéro. Le passage à la limite dans les identités de calcul intégral pour $F_n(x)-F_n(0)$ et $G_n(x)-G_n(0)$ donne

$$
F(x)-F(0)=\int_0^x A(s)\,ds.
$$

$$
G(x)-G(0)=\int_0^x B(s)\,ds.
$$

Le nombre $r$ peut être choisi aussi proche de $1$ qu'on veut. Les relations précédentes montrent que **$F$ et $G$ sont de classe $\mathcal C^1$ sur l'intervalle ouvert entier**, avec

$$
\boxed{F'=A}.
$$

$$
\boxed{G'=B}.
$$

> [!PIEGE]
> La majoration à l'infini doit valoir pour tout $|x|\le r$. Si on prend $r=1$, le taux de décroissance disparaît. Les segments avec $r<1$ suffisent à couvrir l'intervalle ouvert.

### Q20

> [!INDICATION]
> Dériver les formules de la partie II. Appliquer la règle de dérivation d'une composée à l'angle $\pi x/2$.

#### Solution

**III.3** La dérivation des expressions de Q14 et Q17 donne, pour tout $x\in]-1,1[$,

$$
\boxed{A(x)=\frac{\pi^2}{4}\frac{\sin(\pi x/2)}{\cos^2(\pi x/2)}}.
$$

$$
\boxed{B(x)=\frac{\pi^2}{4\cos^2(\pi x/2)}}.
$$

> [!METHODE]
> Les formules dérivées respectent la parité attendue. L'intégrande de $A$ est impair en $x$. Celui de $B$ est pair.

## Bilan

- **Fourier.** Utiliser la parité avant de calculer les coefficients. Vérifier les limites aux raccords avant d'évaluer la série. Le choix de $0$, de $\pi$ et de $\pi/2$ dans cette épreuve illustre trois façons de sélectionner les termes utiles.
- **Sommes sous une intégrale impropre.** Partir d'une somme finie et expliciter son reste. Ici les raisons $-e^{-2t}$ et $e^{-2t}$ donnent des signes différents, mais la même borne intégrable pour les deux restes.
- **Dérivation par rapport à un paramètre.** Travailler sur un segment strictement intérieur au domaine, tronquer l'intégrale et majorer les morceaux omis par des quantités indépendantes du paramètre. On peut alors passer à la limite dans le théorème fondamental de l'analyse.

Pour retravailler les techniques de calcul, refaire Q3 sans regarder les formules de produit, puis Q9 et Q16 en retrouvant les changements de variable. Pour les passages à la limite, refaire Q12 et Q19 en précisant à chaque fois la quantité qui tend vers zéro et les variables dont dépend la majoration.
