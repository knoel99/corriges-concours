# X TA — Première épreuve de mathématiques 1985 · Corrigé guidé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | GPT-6.2 Sol | ultra · standard | non renseignée | — |
| Révision | Claude Haiku 5.5 | max · standard | 20/12/2026 | [voir le diff](https://github.com/knoel99/corriges-concours/commit/2591516f464b4ed2e8c45b0dfd6b53079260d23b#diff-cd2e8832ceca1fe87deee4cc121e5dcbaf17bdc5d912d9c7c0ad8c4147cc9b15) |

## Présentation du sujet

Cette épreuve de quatre heures relie trois thèmes d'analyse. Les quotients de coefficients donnent un rayon de convergence, l'équation différentielle fournit une expression explicite et la série entière donne accès aux sommes et aux signes des dérivées.

Les deux premières parties peuvent être abordées séparément. La troisième part de l'équation de la deuxième et se traite sans les résultats de la première. La quatrième réunit les résultats sur les séries et l'équation différentielle. La dernière utilise la série pour la branche de gauche et l'expression logarithmique pour celle de droite. Les quatorze questions suivent la numérotation de l'énoncé, qui recommence dans chaque partie. On note $C_n=\binom{2n}{n}$.

Les calculs de rayon en I.1 et III.1 sont des points d'entrée courts. Dans la deuxième partie, réserver du temps au raccord en zéro, qui demande de contrôler la limite de la dérivée. La quatrième partie se déroule efficacement une fois les coefficients de $\phi$ obtenus. Si le calcul de $g''$ prend du temps, traiter d'abord les variations de la branche gauche et le signe de $g'$. Chercher une question avant d'ouvrir l'indication, puis reprendre le calcul avant de consulter la solution.

## Première partie

**Rappel de cours.** Si le quotient des modules de deux coefficients successifs tend vers $\ell>0$, le rayon de convergence vaut $1/\ell$. Aux extrémités, le quotient des termes tend vers $1$ en module. Il faut alors étudier les termes et leurs signes. Une série alternée converge si les modules décroissent vers zéro. Une série de Riemann de terme $1/n^\alpha$ converge si $\alpha>1$.

### Q1

> [!INDICATION]
> Écrire le coefficient binomial du rang suivant à l'aide des factorielles. Dans le quotient, simplifier les factorielles avant de passer à la limite.

> [!INDICATION]
> Traiter les trois séries ensemble en écrivant leur coefficient avec un facteur de la forme une puissance de l'indice.

#### Solution

Pour $n\geq 1$, les trois termes généraux du sujet sont $u_n(x)=x^n/C_n$, $v_n(x)=x^n/(nC_n)$ et $w_n(x)=x^n/(n^2C_n)$.

Le quotient de deux coefficients binomiaux successifs vérifie

$$
\frac{C_{n+1}}{C_n}=\frac{(2n+2)(2n+1)}{(n+1)^2}.
$$

Pour chaque $k\in\{0,1,2\}$, le quotient de deux coefficients successifs de la série de terme $x^n/(n^k C_n)$ vaut

$$
\frac{1/((n+1)^k C_{n+1})}{1/(n^k C_n)} =\left(\frac{n}{n+1}\right)^k\frac{(n+1)^2}{(2n+2)(2n+1)}.
$$

Il tend vers $1/4$. Le critère de d'Alembert donne donc le rayon commun

$$
\boxed{R=4}.
$$

> [!METHODE]
> Le quotient établi donne aussi l'absolue convergence pour $|x|<4$ et la divergence pour $|x|>4$. Pour un $x$ fixé, la limite du quotient des modules des termes est $|x|/4$. Quand elle dépasse $1$, les termes ne peuvent pas tendre vers zéro.

### Q2

> [!INDICATION]
> Appliquer Stirling au numérateur et au dénominateur du coefficient binomial central. Comparer les modules des termes à des puissances de l'indice.

> [!INDICATION]
> Pour une série à signes alternés dont la convergence absolue échoue, calculer le quotient des modules successifs pour établir la monotonie.

#### Solution

La formule de Stirling, appliquée à $(2n)!$ et à $n!$, donne

$$
C_n\sim \frac{\sqrt{4\pi n}\,(2n/e)^{2n}}{2\pi n\,(n/e)^{2n}}.
$$

Les puissances en $n/e$ se simplifient et il reste

$$
C_n\sim\frac{4^n}{\sqrt{\pi n}}.
$$

Pour $u_n$, on a $|u_n(\pm 4)|\sim\sqrt{\pi n}$. Les séries **divergent grossièrement** aux deux bornes.

Pour $v_n$, l'équivalent $v_n(4)\sim\sqrt{\pi}/\sqrt n$ entraîne la **divergence** en $4$ par comparaison à une série de Riemann. En $-4$, la série est alternée. Le module $b_n=4^n/(nC_n)$ tend vers zéro et vérifie

$$
\frac{b_{n+1}}{b_n}=\frac{2n}{2n+1}.
$$

Le critère des séries alternées donne la convergence en $-4$. Elle est **conditionnelle** puisque la série des modules diverge.

Pour $w_n$, on a $|w_n(\pm 4)|\sim\sqrt{\pi}/n^{3/2}$. Les séries **convergent absolument** aux deux bornes.

Les domaines de convergence des sommes $U$, $V$ et $W$ sont respectivement $]-4,4[$, $[-4,4[$ et $[-4,4]$.

> [!PIEGE]
> L'équivalent du module suffit pour les comparaisons à une série de Riemann, mais la décroissance du module demande un argument supplémentaire. Pour la série alternée en $-4$, c'est le quotient exact des modules qui assure la décroissance.

## Deuxième partie

**Rappel de cours.** Sur un intervalle où $a$ est continue, un facteur intégrant $\mu$ pour l'équation $y'+ay=b$ vérifie $\mu'=a\mu$. On résout alors en intégrant $(\mu y)'=\mu b$. Ici, la mise sous forme normalisée est possible séparément sur les trois intervalles délimités par les zéros du coefficient de $y'$.

### Q1

> [!INDICATION]
> Comparer le coefficient de $y$ au demi-coefficient de $y'$ dérivé. Chercher un facteur intégrant en fonction de la valeur absolue de ce coefficient.

> [!INDICATION]
> Sur les intervalles extérieurs, dériver le logarithme indiqué par l'énoncé. Sur l'intervalle central, dériver l'arc cosinus.

#### Solution

Posons $p(x)=x(x+2)$ et $\mu(x)=\sqrt{|p(x)|}$. Sur chacun des intervalles $I_1=]-\infty,-2[$, $I_2=]-2,0[$ et $I_3=]0,+\infty[$,

$$
\frac{\mu'(x)}{\mu(x)}=\frac{x+1}{p(x)}.
$$

L'équation $(E)$ équivaut donc à

$$
(\mu y)'(x)=\frac{\operatorname{sgn}(p(x))}{\mu(x)}.
$$

Pour vérifier la primitive sur les intervalles extérieurs, le signe de l'argument du logarithme peut être positif ou négatif, mais cet argument ne s'annule pas. En divisant la dérivée de cet argument par l'argument lui-même, on trouve

$$
\frac{d}{dx}\ln|x+1+\sqrt{p(x)}| =\frac{1+(x+1)/\sqrt{p(x)}}{x+1+\sqrt{p(x)}}.
$$

Le quotient de droite vaut $1/\sqrt{p(x)}$. La dérivée de $\arccos(x+1)$ vaut $-1/\sqrt{1-(x+1)^2}$ sur l'intervalle central.

Sur $I_1$ et $I_3$, une primitive de $1/\mu$ est $\ln|x+1+\sqrt{p(x)}|$. Sur $I_2$, une primitive de $-1/\mu$ est $\arccos(x+1)$. Les solutions sur $I_1$ et $I_3$ s'écrivent ainsi

$$
\boxed{y(x)=\frac{C+\ln|x+1+\sqrt{x(x+2)}|}{\sqrt{x(x+2)}}}.
$$

Sur $I_2$, elles sont données par

$$
\boxed{y(x)=\frac{C+\arccos(x+1)}{\sqrt{-x(x+2)}}}.
$$

La constante réelle $C$ se choisit indépendamment sur chaque intervalle. Les formules donnent des solutions de classe $\mathcal C^1$ par l'équivalence précédente.

> [!METHODE]
> La valeur absolue dans $\sqrt{|x(x+2)|}$ fournit un facteur intégrant positif sur chaque intervalle. Le signe de $x(x+2)$ reste visible dans le second membre de l'équation pour $(\mu y)'$. Sur $I_1$, on a $-x-1>\sqrt{x(x+2)}$, donc l'argument du logarithme avant valeur absolue est négatif.

### Q2

> [!INDICATION]
> Multiplier la formule générale par le facteur intégrant et prendre la limite en zéro. Une branche bornée impose alors une condition sur la constante.

> [!INDICATION]
> Une fois la constante fixée, paramétrer la branche négative par un angle. Pour la branche positive, penser au logarithme et à l'inverse de son exponentielle.

#### Solution

De chaque côté de zéro, $\mu(x)$ tend vers zéro, tandis que $\mu(x)y(x)$, égal à $C+\arccos(1+x)$ à gauche ou à $C+\ln(1+x+\sqrt{x(x+2)})$ à droite, tend vers $C$. Pour que $y$ reste bornée, il faut que $\mu(x)y(x)$ tende vers zéro, donc que $C=0$. Les seules candidates sont

$$
\boxed{u(x)=\frac{\arccos(1+x)}{\sqrt{-x(x+2)}}}.
$$

$$
\boxed{v(x)=\frac{\ln(1+x+\sqrt{x(x+2)})}{\sqrt{x(x+2)}}}.
$$

À gauche de zéro, posons $\theta=\arccos(1+x)$. Alors $u(x)=\theta/\sin\theta$, de limite $1$ lorsque $\theta$ tend vers zéro.

À droite, posons $s=\ln(1+x+\sqrt{x(x+2)})$. Le produit des deux expressions conjuguées vaut $1$, d'où $\exp(-s)=1+x-\sqrt{x(x+2)}$. On en tire $\sinh s=\sqrt{x(x+2)}$, puis $v(x)=s/\sinh s$, de limite $1$ lorsque $s$ tend vers zéro.

$$
\boxed{u(0)=1}.
$$

$$
\boxed{v(0)=1}.
$$

> [!METHODE]
> Le passage de la condition de limite à la constante se fait en deux temps. Multiplier par le dénominateur sélectionne la candidate. Calculer ensuite le quotient à l'aide d'un paramètre établit que cette candidate a effectivement la limite voulue.

### Q3

> [!INDICATION]
> Développer les deux expressions paramétrées à l'ordre deux. Relier ensuite le carré de chaque paramètre à l'abscisse $x$.

> [!INDICATION]
> Après le calcul du taux d'accroissement en zéro, isoler $f'(x)$ dans l'équation pour établir la limite de la dérivée.

#### Solution

Le raccord est continu et $f(0)=1$. À gauche de zéro, les développements de $\cos$ et de $\sin$ donnent

$$
x=-\frac{\theta^2}{2}+O(\theta^4).
$$

$$
u(x)=1+\frac{\theta^2}{6}+O(\theta^4).
$$

À droite, $1+x=\cosh s$ et les développements de $\cosh$ et de $\sinh$ donnent

$$
x=\frac{s^2}{2}+O(s^4).
$$

$$
v(x)=1-\frac{s^2}{6}+O(s^4).
$$

Dans chaque cas, le carré du paramètre est $O(|x|)$, puisque le rapport de $x$ à ce carré a une limite non nulle. À gauche, on tire de la première formule

$$
\theta^2=-2x+O(x^2).
$$

À droite, on a de même

$$
s^2=2x+O(x^2).
$$

En substituant dans les deux expressions du quotient, le coefficient de $x$ est identique. On obtient des deux côtés

$$
f(x)=1-\frac{x}{3}+O(x^2).
$$

Il en résulte que $f$ est dérivable en zéro et que

$$
\boxed{f'(0)=-\frac13}.
$$

Pour $x\ne 0$ au voisinage de zéro, l'équation donne

$$
f'(x)=\frac{1-(x+1)f(x)}{x(x+2)}.
$$

Le numérateur vaut $-2x/3+O(x^2)$, donc $f'(x)$ tend vers $-1/3$. La dérivée est continue en zéro et $f$ est de classe $\mathcal C^1$ sur $]-2,+\infty[$.

> [!PIEGE]
> Un développement limité détermine ici la dérivée en zéro par le taux d'accroissement. La continuité de la dérivée se contrôle ensuite par l'équation différentielle. Dériver le reste d'un développement limité demanderait une justification de régularité supplémentaire.

### Q4

> [!INDICATION]
> Restreindre une solution continue aux deux intervalles séparés par zéro et utiliser les conditions de II.2.

> [!INDICATION]
> Pour examiner une extension à toute la droite, étudier le numérateur et le dénominateur de la branche centrale au voisinage de son extrémité gauche.

#### Solution

Au point $0$, l'équation $(E)$ se réduit à $f(0)=1$, vérifié par le raccord. Toute solution continue sur $]-2,+\infty[$ a une limite finie en zéro de chaque côté. Par II.2, ses restrictions sont $u$ et $v$, et la continuité impose sa valeur en zéro. **La solution continue sur $]-2,+\infty[$ est unique.**

Quand $x\to-2^+$, le numérateur de $u$ tend vers $\pi$ et son dénominateur tend vers zéro par valeurs positives. Ainsi

$$
\lim_{x\to-2^+}f(x)=+\infty.
$$

Toute solution continue sur $\mathbb R$ coïnciderait avec $f$ à droite de $-2$, ce qui est incompatible avec une valeur finie en $-2$. **Il n'existe aucune solution continue sur $\mathbb R$.**

> [!METHODE]
> La condition algébrique au point singulier donne la valeur que doit prendre une solution en ce point. Pour décider d'une extension sur un intervalle plus grand, les limites des branches sont déterminantes. Ici, le comportement de la branche à droite de $-2$ suffit à conclure.

## Troisième partie

**Rappel de cours.** Une série entière se dérive terme à terme dans son intervalle ouvert de convergence. La série dérivée a le même rayon. Deux séries entières égales au voisinage de zéro ont les mêmes coefficients, ce qui permet d'identifier tous les coefficients d'une solution éventuelle.

### Q1

> [!INDICATION]
> Dans le produit de la série dérivée par $x(x+2)$, isoler le terme en $x$ de celui en $x^2$. Identifier ensuite le terme constant, puis le coefficient de degré $n$.

> [!INDICATION]
> Exprimer le produit des dénominateurs impairs en fonction de factorielles. Pour les bornes du rayon, étudier séparément le module et le signe.

#### Solution

On cherche $\phi(x)=\sum_{n\geq 0}a_nx^n$. Dans l'intervalle ouvert de convergence, la dérivation terme à terme et l'identification des coefficients dans $(E)$ donnent

$$
a_0=1.
$$

Pour $n\geq 1$, le terme $2xy'+y$ fournit $(2n+1)a_n$ et le terme $x^2y'+xy$ fournit $na_{n-1}$. On obtient

$$
(2n+1)a_n+na_{n-1}=0.
$$

Le rapport est $a_n/a_{n-1}=-n/(2n+1)$. Par itération,

$$
a_n=\frac{(-1)^n n!}{\prod_{k=1}^n(2k+1)}.
$$

Les facteurs pairs de $(2n+1)!$ forment le produit $2^n n!$. Les facteurs impairs restants sont donc ceux du dénominateur, puisque le facteur $1$ est neutre. Pour tout $n\geq 0$, il vient

$$
\boxed{a_n=\frac{(-2)^n(n!)^2}{(2n+1)!}}.
$$

En particulier, $a_n=(-2)^n/((2n+1)C_n)$. Le quotient $|a_{n+1}/a_n|$ vaut $(n+1)/(2n+3)$ et tend vers $1/2$. D'où

$$
\boxed{R_1=2}.
$$

Les coefficients ainsi construits définissent une série entière sur $]-2,2[$. En y substituant sa somme et sa dérivée dans $(E)$, la récurrence annule chaque coefficient du membre de gauche. Cela prouve l'existence de la solution cherchée.

Posons $d_n=2^n|a_n|$. Par Stirling,

$$
d_n\sim\frac{\sqrt{\pi}}{2\sqrt n}.
$$

La série de terme $a_n(-2)^n=d_n$ diverge vers $+\infty$. Le quotient $d_{n+1}/d_n=(2n+2)/(2n+3)$ est inférieur à $1$, et $d_n$ tend vers zéro. La série de terme $a_n2^n=(-1)^nd_n$ converge par le critère des séries alternées et sa série des modules diverge. **La convergence en $2$ est conditionnelle.**

> [!METHODE]
> La récurrence fournit d'abord les seuls coefficients possibles. Le calcul du rayon donne ensuite un intervalle où la série définit une fonction. La substitution sur cet intervalle valide la solution et termine l'argument d'existence.

### Q2

> [!INDICATION]
> Comparer les domaines de définition. Sur chacun des deux côtés de zéro où les fonctions sont définies ensemble, revenir à la constante d'intégration.

#### Solution

La fonction $\phi$ est continue en zéro et résout $(E)$ sur $]-2,2[$. Sur $]-2,0[$ et $]0,2[$, les constantes d'intégration de II.1 sont nulles, par le même argument qu'en II.2 ($\mu$ tend vers zéro et $\phi$ reste bornée près de zéro). Les restrictions de $\phi$ coïncident donc avec celles de $f$. Les deux fonctions valent $1$ en zéro, d'où

$$
\boxed{f=\phi\text{ sur }]-2,2[}.
$$

En prolongeant $\phi$ en $2$ par la somme de la série convergente, le théorème d'Abel admis dans l'énoncé donne aussi $\phi(2)=f(2)$.

> [!METHODE]
> L'unicité latérale s'applique aussi sur un intervalle tronqué comme $]0,2[$. Le facteur intégrant $\mu$ reste le même sur cet intervalle, et la borne en zéro impose de nouveau $C=0$. Cette observation permet d'identifier la série à la solution explicite.

## Quatrième partie

**Rappel de cours.** Multiplier une série entière par la variable décale ses coefficients d'un rang. Dériver multiplie par l'indice et abaisse le degré d'une unité. Intégrer depuis zéro divise par le nouveau degré. Le théorème d'Abel donné dans les préliminaires identifie la somme à une extrémité à la limite prise de l'intérieur, lorsque la série converge à cette extrémité.

### Q1

> [!INDICATION]
> Utiliser la dérivée de la série de $\phi$. Relier le facteur extérieur $-x$ à l'argument $-x/2$ pour identifier le coefficient de chaque puissance.

> [!INDICATION]
> Pour obtenir une expression explicite, isoler le terme contenant la dérivée dans l'équation différentielle et utiliser les expressions de II.2.

#### Solution

Pour $|x|<4$, l'argument $-x/2$ est à l'intervalle ouvert de convergence de $\phi$. En dérivant terme à terme, puis en ajoutant, on trouve

$$
\phi(-x/2)-x\phi'(-x/2)=\sum_{n\geq 0}(2n+1)a_n(-x/2)^n.
$$

Le terme constant vaut $1$ et, pour $n\geq1$, le terme de rang $n$ vaut $x^n/C_n$. Ainsi

$$
\boxed{\phi(-x/2)-x\phi'(-x/2)=1+U(x)}.
$$

Posons $z=-x/2$. L'équation $(E)$ appliquée à $f$ donne

$$
f(z)+2zf'(z)=\frac{2-zf(z)}{z+2}.
$$

En utilisant III.2, on en déduit $U(x)=x(1+f(-x/2))/(4-x)$. Pour expliciter cette formule, posons

$$
q(x)=1-\frac{x}{2}.
$$

Pour $0<x<4$, on écrit $\theta(x)=\arccos(q(x))$. Pour $-4\leq x<0$, on écrit $L(x)=\ln(q(x)+\sqrt{q(x)^2-1})$. Les expressions de II.2 donnent

$$
\boxed{U(x)=\frac{x}{4-x}\left(1+\frac{\theta(x)}{\sqrt{1-q(x)^2}}\right)}
$$

pour $0<x<4$, et

$$
\boxed{U(x)=\frac{x}{4-x}\left(1+\frac{L(x)}{\sqrt{q(x)^2-1}}\right)}
$$

pour $-4<x<0$. On a $U(0)=0$. Les sommes $S_1$ et $S_2$ sont les valeurs de $U$ en $1$ et $-1$. En $1$, $q$ vaut $1/2$ et $\theta$ vaut $\pi/3$. Le radical au dénominateur vaut alors $\sqrt 3/2$. En $-1$, $q$ vaut $3/2$, de sorte que $\sqrt{q^2-1}$ vaut $\sqrt 5/2$. On obtient

$$
\boxed{S_1=\frac13+\frac{2\pi}{9\sqrt 3}}.
$$

$$
\boxed{S_2=-\frac15-\frac{2}{5\sqrt 5}\ln\!\left(\frac{3+\sqrt 5}{2}\right)}.
$$

> [!METHODE]
> L'opérateur qui transforme $\phi(z)$ en $\phi(z)+2z\phi'(z)$ multiplie le coefficient de degré $n$ par $2n+1$. Ce facteur élimine celui qui apparaît au dénominateur de $a_n$. L'équation différentielle donne ensuite une manière directe de simplifier l'expression obtenue.

### Q2

> [!INDICATION]
> Dans le produit par $x/2$, le terme de degré $n$ vient du terme de degré précédent de $\phi(-x/2)$. Simplifier les factorielles.

> [!INDICATION]
> Pour couvrir tout le domaine de convergence de $V$, examiner l'extrémité où la série converge conditionnellement.

#### Solution

Pour $|x|<4$, le coefficient de $x^n$ dans $(x/2)\phi(-x/2)$, pour $n\geq1$, vaut

$$
\frac{(-1)^{n-1}a_{n-1}}{2^n}=\frac{1}{nC_n}.
$$

En effet, en remplaçant $a_{n-1}$ par sa formule, le coefficient vaut d'abord $(n-1)!^2/(2(2n-1)!)$. On retrouve $1/(nC_n)$ en multipliant numérateur et dénominateur par $2n$ et en utilisant $n!=n(n-1)!$. La série obtenue a donc pour somme

$$
\boxed{V(x)=\frac{x}{2}\phi(-x/2)}.
$$

Avec les notations de IV.1 et l'identité de III.2, on en déduit

$$
\boxed{V(x)=\frac{x\,\theta(x)}{2\sqrt{1-q(x)^2}}}
$$

pour $0<x<4$, et

$$
\boxed{V(x)=\frac{x\,L(x)}{2\sqrt{q(x)^2-1}}}
$$

pour $-4<x<0$. On a $V(0)=0$. La série converge aussi en $-4$ d'après I.2. Le théorème d'Abel y prolonge la deuxième formule, dont le membre de droite est continu en $-4$. Les sommes $S_3$ et $S_4$ sont les valeurs de $V$ en $1$ et $-1$. On obtient

$$
\boxed{S_3=\frac{\pi}{3\sqrt 3}}.
$$

$$
\boxed{S_4=-\frac{1}{\sqrt 5}\ln\!\left(\frac{3+\sqrt 5}{2}\right)}.
$$

> [!PIEGE]
> Dans l'identité de $V$, utiliser $a_{n-1}$ pour obtenir le coefficient de $x^n$. La relation entre deux coefficients binomiaux centraux successifs permet ensuite de retrouver le facteur $n$ au dénominateur.

### Q3

> [!INDICATION]
> Comparer le terme général de la série dérivée de $W$ à celui de $V$. Intégrer ensuite à partir de zéro.

> [!INDICATION]
> Les numérateurs dans les deux expressions de $\phi$ sont des fonctions dont les dérivées font apparaître les dénominateurs. Rechercher des primitives qui exploitent cette structure.

#### Solution

Pour $0<|x|<4$, la dérivation terme à terme donne $W'(x)=V(x)/x$. Par IV.2 et par continuité en zéro de $W'$ et de $\phi(-x/2)$,

$$
W'(x)=\frac12\phi(-x/2)
$$

sur $]-4,4[$. Cette identité vaut aussi en zéro grâce à la continuité des deux fonctions. En intégrant avec $W(0)=0$, on obtient $\int_0^x\phi(-s/2)\,ds/2$. Le changement de variable $t=-s/2$ donne un signe moins devant l'intégrale. Il vient

$$
\boxed{W(x)=-\int_0^{-x/2}\phi(t)\,dt}.
$$

Pour $t<0$, la dérivée de $-\arccos^2(1+t)/2$ vaut $f(t)$. Pour $t>0$, celle de $\ln^2(1+t+\sqrt{t(t+2)})/2$ vaut $f(t)$. Les deux primitives tendent vers zéro en zéro. Avec III.2, cela donne

$$
\boxed{W(x)=\frac{\theta(x)^2}{2}}
$$

pour $0<x<4$, et

$$
\boxed{W(x)=-\frac{L(x)^2}{2}}
$$

pour $-4<x<0$. On a $W(0)=0$. La convergence aux deux bornes ayant été établie en I.2, le théorème d'Abel permet de calculer $S_5$ et $S_6$ en faisant tendre $x$ vers $4$ et $-4$ respectivement.

$$
\boxed{S_5=\frac{\pi^2}{2}}.
$$

$$
\boxed{S_6=-\frac12\ln^2(3+2\sqrt 2)}.
$$

> [!METHODE]
> Les fonctions dont on connaît la dérivée sous la forme $1/\sqrt{|t(t+2)|}$ servent ici deux fois. Après leur apparition dans le numérateur de $f$, la dérivée d'un carré fournit une primitive. Pour les sommes aux bornes, l'étude de convergence de I.2 précède le passage à la limite.

## Cinquième partie

**Rappel de cours.** Le signe de la dérivée donne les variations et celui de la dérivée seconde donne le sens de courbure. Pour le tracé, placer les points de raccord et leurs tangentes, puis tenir compte des asymptotes. Une asymptote verticale à gauche correspond ici à une limite infinie. Une limite finie quand l'abscisse tend vers $+\infty$ donne une asymptote horizontale.

### Q1

> [!INDICATION]
> Dans la série entière de $f$, absorber le signe alterné des coefficients dans une puissance de $-x$. Répéter l'opération pour les deux séries dérivées.

> [!INDICATION]
> Pour esquisser la branche, compléter les signes avec la limite en $-2$ et la tangente en zéro.

#### Solution

Écrivons $a_n=(-1)^n c_n$ avec $c_n>0$. Pour $-2<x\leq 0$, le développement de III.1 et la dérivation terme à terme donnent

$$
f(x)=\sum_{n\geq 0}c_n(-x)^n.
$$

$$
-f'(x)=\sum_{n\geq 1}nc_n(-x)^{n-1}.
$$

$$
f''(x)=\sum_{n\geq 2}n(n-1)c_n(-x)^{n-2}.
$$

Dans chaque somme, tous les termes sont positifs ou nuls et le premier est strictement positif, même en zéro. **Sur $]-2,0]$, $f$ est positive, strictement décroissante et strictement convexe.** Le premier terme de la série dérivée seconde vaut $2c_2$. Ainsi

$$
f''(0)=\frac{4}{15}.
$$

La formule de $u$ donne, à droite de $-2$,

$$
f(x)\sim\frac{\pi}{\sqrt{2(x+2)}}.
$$

Le tableau résume la branche de gauche.

| Abscisse | $-2$ (limite à droite) | $]-2,0[$ | $0$ |
| --- | --- | --- | --- |
| $f'$ | | $-$ | $-1/3$ |
| $f''$ | | $+$ | $4/15$ |
| $f$ | $+\infty$ | Décroissante et convexe | $1$ |

La branche a pour asymptote verticale $x=-2$ et descend de $+\infty$ jusqu'à $(0,1)$, où sa tangente a pour équation $y=1-x/3$. Son allure est la suivante.

    x = −2                    y
       ┆                      ↑
       ┆ •                    │
       ┆  •                   │
       ┆   •                  │
       ┆     •                │
       ┆        •             │
       ┆            •   •     │
       ┆                    • ● (0,1)
    ───┼──────────────────────┼────→ x

> [!METHODE]
> L'écriture en puissances de $-x$ rend le signe de chaque terme visible. Pour inclure le point $0$, repérer dans chaque série le terme de degré zéro. Son coefficient strictement positif fixe le signe au raccord.

### Q2

> [!INDICATION]
> Dériver le quotient qui donne $g$. Dans la formule de $t$, le facteur choisi simplifie les dénominateurs.

> [!INDICATION]
> Étudier la dérivée de cette expression simplifiée et partir de sa valeur en $1$.

#### Solution

Pour $x>1$, posons $D=\sqrt{x^2-1}$ et $A=\ln(x+D)$. Alors $g(x)=A/D$ et $A'=1/D$, donc

$$
g'(x)=\frac{1}{D^2}-\frac{xA}{D^3}.
$$

La fonction auxiliaire de l'énoncé, $t(x)=D^3g'(x)/x$, satisfait

$$
t(x)=\frac{D}{x}-A.
$$

Elle vaut $0$ en $1$, car $g'(1)=f'(0)$ est fini. Pour $x>1$, la dérivée de $D/x$ vaut $1/D-D/x^2$. La dérivée de $A$ fait disparaître le premier terme. Il vient

$$
t'(x)=-\frac{D}{x^2}.
$$

Ainsi $t(x)<0$ pour $x>1$, et $g'(x)$ a le même signe. Comme $g'(1)=-1/3$, **$f$ est strictement décroissante sur $[0,+\infty[$.** Enfin $D/x$ tend vers $1$ et $A-\ln(2x)$ tend vers zéro. Il en résulte

$$
g(x)\sim\frac{\ln(2x)}{x}.
$$

Donc $f$ décroît de $1$ vers $0$ et reste strictement positive.

> [!METHODE]
> Lorsqu'une dérivée contient une différence de deux expressions positives, multiplier par un facteur positif peut produire une fonction auxiliaire plus facile à dériver. Sa valeur à l'extrémité de l'intervalle et le signe de sa dérivée déterminent alors son signe.

### Q3

> [!INDICATION]
> Dériver la formule de $g'$ avec un dénominateur commun. Regrouper les termes qui contiennent le logarithme.

> [!INDICATION]
> Pour étudier le signe du numérateur, diviser par le coefficient positif du logarithme. Comparer la fonction obtenue à sa valeur en $1$.

#### Solution

Pour $x>1$, on utilise $D'=x/D$ et $A'=1/D$. En dérivant $1/D^2$, on obtient $-2x/D^4$. Dans la dérivée de $-xA/D^3$, le terme où l'on dérive $A$ fournit encore $-x/D^4$. Les termes contenant $A$ se regroupent en $(2x^2+1)A/D^5$. On obtient

$$
\boxed{g''(x)=\frac{(2x^2+1)A-3xD}{D^5}}.
$$

Posons $r(x)=A-3xD/(2x^2+1)$, avec $r(1)=0$ par continuité. La règle du quotient donne

$$
\left(\frac{3xD}{2x^2+1}\right)'=\frac{3(4x^2-1)}{D(2x^2+1)^2}.
$$

On soustrait ce terme à $A'=1/D$. Au dénominateur commun, le numérateur se factorise.

$$
(2x^2+1)^2-3(4x^2-1)=4(x^2-1)^2.
$$

En utilisant $D^2=x^2-1$, il vient

$$
r'(x)=\frac{4D^3}{(2x^2+1)^2}.
$$

Cette dérivée est strictement positive pour $x>1$. Donc $r(x)>0$ et $g''(x)>0$ sur $]1,+\infty[$. Au point $1$, la dérivée seconde vaut $4/15$ d'après V.1 et la translation des abscisses. **La branche de $f$ sur $[0,+\infty[$ est strictement convexe.** Elle descend depuis $(0,1)$ avec la tangente $y=1-x/3$ et s'approche par au-dessus de l'asymptote horizontale $y=0$.

| Abscisse | $0$ | $]0,+\infty[$ | $+\infty$ |
| --- | --- | --- | --- |
| $f'$ | $-1/3$ | $-$ | |
| $f''$ | $4/15$ | $+$ | |
| $f$ | $1$ | Décroissante et convexe | $0$ |

    y
    ↑
    ● (0,1)
    │  •
    │     •
    │         •
    │              •
    │                     •     •        •
    ┼───────────────────────────────────────→ x
    0

> [!METHODE]
> En $x=1$, le dénominateur de la formule de $g''$ s'annule. Le développement en série de $f$ près de zéro donne directement la dérivée seconde au raccord. À droite de $1$, la normalisation du numérateur suffit pour le signe.

## Bilan

- **Étudier une série entière jusqu'aux bornes.** Le quotient des coefficients détermine le rayon. Aux bornes, utiliser Stirling pour la taille des termes, puis examiner les signes. L'usage du théorème d'Abel permet ensuite d'évaluer une somme lorsque la convergence est acquise.
- **Raccorder une solution d'équation différentielle.** Résoudre d'abord sur les intervalles où le coefficient de $y'$ est non nul. Au point singulier, imposer la continuité, calculer le taux d'accroissement et vérifier la limite de la dérivée.
- **Passer d'une série à une autre.** L'identification des coefficients après dérivation, multiplication ou intégration permet de rattacher les trois séries à la même fonction. Refaire IV.1 et IV.2 permet de s'entraîner à suivre les indices.
- **Choisir la représentation pour étudier les signes.** À gauche, les coefficients du développement en puissances de $-x$ donnent directement les signes. À droite, les expressions logarithmiques se prêtent au calcul de dérivées et aux comparaisons par variation. Les deux branches ont la même tangente en zéro.
