# X TA — Première épreuve de mathématiques 1987 · Corrigé guidé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | GPT-6.2 Sol | ultra · standard | non renseignée | — |
| Révision | Claude Haiku 5.5 | max · standard | 20/12/2026 | [voir le diff](https://github.com/knoel99/corriges-concours/commit/95ab0cae2da518b429592840528cfd3729a5d260#diff-004b73d4fe2f7d6df3edd3e56d83fa53a292677ce798b909e82d1f2f43b88c78) |

## Présentation du sujet

Cette épreuve de quatre heures relie l'étude d'une somme de gaussiennes au calcul de séries trigonométriques. La partie I suit la fonction $\Theta$ de $+\infty$ vers $0^+$ par une équation fonctionnelle. La partie II reprend le calcul de Fourier pour une fonction générale et examine ce qui change si la dérivée a un saut en zéro. Notions mobilisées : séries de fonctions (convergence normale, dérivation terme à terme), transformée de Fourier d'une fonction intégrable, séries de Fourier et équations différentielles linéaires d'ordre 1. Le sujet compte 18 questions en partie I et 10 en partie II ; sa difficulté tient surtout à la justification des convergences et au traitement des termes de bord.

Les premières questions de chaque partie offrent des points d'appui, en particulier les comparaisons géométriques et les estimations par des intégrales de longueur $1$. Si la représentation en série de Fourier bloque en I.4 b), le calcul du coefficient en I.4 c) se travaille dès que la convergence normale est obtenue. Garder du temps pour II.3 b), où il faut reprendre avec précision les intégrations par parties et la dérivation de la somme. Lire une indication après une première tentative, puis reprendre le calcul avant de dérouler la solution.

## Partie I — Étude d'une fonction définie par une série

On contrôle d'abord les deux queues de $\Theta$. La transformée de Fourier de la gaussienne fournit ensuite les coefficients de la somme de ses translatées, ce qui relie les valeurs de $\Theta$ en $t$ et en $1/t$.

**Rappel de cours.** Une série de fonctions converge normalement sur un ensemble si la série des bornes supérieures des modules y converge. La convergence normale implique la convergence uniforme. Pour établir la régularité d'une somme, on peut travailler sur chaque segment du domaine. La convergence en un point et la convergence uniforme locale des dérivées permettent de dériver terme à terme.

### Q1

**I.1 a) — Régularité et variations**

> [!INDICATION]
> Comparez le carré de l'indice à sa valeur absolue et traitez les deux queues de la série.

#### Solution

La série à étudier est

$$
\Theta(t)=\sum_{n\in\mathbb Z}e^{-\pi n^2t}.
$$

Pour $t>0$ et $n\in\mathbb Z$, on a $n^2\ge |n|$, d'où la majoration

$$
|e^{-\pi n^2t}|\le e^{-\pi |n|t}.
$$

Les deux queues de la série majorante sont géométriques de raison $e^{-\pi t}<1$. **La série définissant $\Theta(t)$ converge absolument pour tout $t>0$.**

> [!METHODE]
> Pour sommer sur $\mathbb Z$, isolez le terme $n=0$, puis gérez les queues positive et négative. Ici la parité en $n$ permet de les ramener à deux copies de la même série.

### Q2

**I.1 b)**

> [!INDICATION]
> Fixez une borne inférieure strictement positive pour $t$. Cherchez un majorant indépendant de $t$ sur l'intervalle ainsi obtenu.

#### Solution

Fixons $\alpha>0$. Sur $[\alpha,+\infty[$, chaque terme $t\mapsto e^{-\pi n^2t}$ est continu et majoré en valeur absolue par $e^{-\pi n^2\alpha}$. La série de ces majorants converge par Q1. La série converge donc normalement sur $[\alpha,+\infty[$. **Sa somme est continue sur $]0,+\infty[$.**

> [!PIEGE]
> Pour établir la continuité, obtenez la convergence uniforme au voisinage de chaque $t>0$. Sur $]0,+\infty[$ tout entier, le supremum de chaque terme est $1$, d'où l'intérêt de fixer une borne inférieure positive.

### Q3

**I.1 c)**

> [!INDICATION]
> Calculez la dérivée d'ordre $m$ du terme général.

> [!INDICATION]
> Pour majorer uniformément le produit d'une puissance par une exponentielle sur $t\ge\alpha$, gardez une partie de la décroissance exponentielle pour sommer en $n$.

#### Solution

Pour tout entier $m\ge 0$, la dérivée d'ordre $m$ du terme général est $(-\pi n^2)^m e^{-\pi n^2t}$. Le facteur est pris égal à $1$ pour $m=0$.

Pour $t\ge\alpha>0$, cette dérivée est majorée en module par $C_{m,\alpha}e^{-\pi\alpha n^2/2}$. La constante $C_{m,\alpha}$ est la borne de $y\mapsto (\pi y)^m e^{-\pi\alpha y/2}$ sur $[0,+\infty[$.

La série majorante converge par Q1. On dérive donc terme à terme à tout ordre sur $]0,+\infty[$.

$$
\boxed{\Theta^{(m)}(t)=\sum_{n\in\mathbb Z}(-\pi n^2)^m e^{-\pi n^2t}}
$$

Pour voir d'où vient le majorant, décomposer $e^{-\pi\alpha n^2}$ en deux facteurs identiques. L'un, multiplié par la puissance de $n$, est borné par croissance comparée. La somme de l'autre converge. Sur chaque segment, on applique le théorème de dérivation d'abord à la série initiale, puis à la série dérivée, et ainsi de suite jusqu'à l'ordre voulu.

### Q4

**I.1 d)**

> [!INDICATION]
> Déterminez le signe des deux premières dérivées terme à terme. Examinez un indice non nul pour le caractère strict.

#### Solution

En groupant les indices opposés, on obtient

$$
\Theta'(t)=-2\pi\sum_{n=1}^{\infty}n^2 e^{-\pi n^2t}.
$$

$$
\Theta''(t)=2\pi^2\sum_{n=1}^{\infty}n^4 e^{-\pi n^2t}.
$$

Chaque somme est strictement positive. **$\Theta$ est strictement décroissante et strictement convexe sur $]0,+\infty[$.**

Le terme d'indice $1$ est strictement positif dans chacune des sommes. Il assure $\Theta'(t)<0$ et $\Theta''(t)>0$ pour chaque $t>0$, ce qui donne aussi le sens de courbure requis pour Q18.

### Q5

**I.2 a) — Étude asymptotique au voisinage de $+\infty$**

> [!INDICATION]
> Écrivez $n=k+j$ dans la queue.

> [!INDICATION]
> Développez $(k+j)^2$ et isolez le terme linéaire en $j$ pour comparer à une série géométrique.

#### Solution

Pour $k\ge 1$, le reste $R_k(t)=\sum_{n=k}^{\infty} e^{-\pi n^2t}$ est positif. Pour $j\ge 0$, on a $(k+j)^2\ge k^2+2kj$. En posant $n=k+j$ dans $R_k(t)$ et en sommant la majoration géométrique, on obtient

$$
\boxed{R_k(t)\le \frac{e^{-\pi k^2t}}{1-e^{-2\pi kt}}}.
$$

Avant sommation, la comparaison s'écrit

$$
e^{-\pi(k+j)^2t}\le e^{-\pi k^2t}\bigl(e^{-2\pi kt}\bigr)^j.
$$

Le facteur $e^{-\pi k^2t}$ est le premier terme de la queue. Le terme quadratique $j^2$ a été écarté pour obtenir une raison constante $e^{-2\pi kt}$.

### Q6

**I.2 b)**

> [!INDICATION]
> Séparez le terme d'indice zéro, puis utilisez la majoration de la queue sur les deux demi-séries.

#### Solution

Le terme d'indice nul et les deux queues symétriques donnent

$$
\Theta(t)=1+2R_1(t).
$$

La majoration de Q5 avec $k=1$ tend vers zéro quand $t\to+\infty$. Ainsi

$$
\boxed{\lim_{t\to+\infty}\Theta(t)=1}.
$$

> [!METHODE]
> Quand un paramètre tend vers une valeur limite, séparez d'abord les termes dominants. Ici une estimation de la queue entière suffit, car son numérateur tend vers zéro et son dénominateur vers $1$.

### Q7

**I.2 c)**

> [!INDICATION]
> Séparez les termes d'indices $0$, $1$ et $-1$.

> [!INDICATION]
> Faites jouer la condition $t\ge1$ sur le numérateur et sur le dénominateur du majorant du reste.

#### Solution

En isolant l'indice nul et les indices $\pm1$, on trouve

$$
\Theta(t)-(1+2e^{-\pi t})=2R_2(t).
$$

Pour $t\ge 1$, Q5 donne

$$
2R_2(t)\le \frac{2e^{-4\pi t}}{1-e^{-4\pi t}}.
$$

Le membre de droite est décroissant en $t$ et vaut moins de $7{,}0\times10^{-6}$ en $t=1$. La différence est positive par positivité de $R_2$, et

$$
\boxed{\Theta(t)-(1+2e^{-\pi t})\le 10^{-5}}.
$$

On peut certifier $10^{-5}$ sans arrondir la valeur de l'exponentielle. La somme des sept premiers termes du développement de $e^{5/2}$ dépasse $12$. Comme $4\pi>25/2$, on a $e^{4\pi}>12^5$.

La borne au point $1$, de la forme $2/(e^{4\pi}-1)$, est donc inférieure à $2/(12^5-1)$. Cette dernière quantité est inférieure à $10^{-5}$.

### Q8

**I.3 a) — Calcul d'une intégrale auxiliaire**

> [!INDICATION]
> Prenez le module de l'intégrande. Ramenez ensuite l'intégrale obtenue à la gaussienne admise par un changement d'échelle.

#### Solution

Fixons $t>0$ et posons $f(x)=e^{-\pi t x^2}$. On étudie l'intégrale (1).

$$
\widehat f(u)=\int_{\mathbb R}f(x)e^{-2i\pi ux}\,dx.
$$

Le module de $f(x)e^{-2i\pi ux}$ vaut $f(x)$. Avec $y=\sqrt{\pi t}\,x$, l'intégrale admise dans l'énoncé donne

$$
\int_{\mathbb R} f(x)\,dx=\frac{1}{\sqrt{\pi t}}\int_{\mathbb R}e^{-y^2}\,dy.
$$

Cette intégrale est finie, donc $\widehat f(u)$ converge absolument pour tout $u\in\mathbb R$. En particulier,

$$
\boxed{\widehat f(0)=\frac{1}{\sqrt t}}.
$$

La fréquence $u$ intervient uniquement dans un facteur de module $1$. On a donc le même majorant intégrable pour toutes les fréquences. Ce fait explique pourquoi le contrôle de l'erreur de troncature à la question suivante peut être uniforme sur $\mathbb R$.

### Q9

**I.3 b)**

> [!INDICATION]
> Suivez la suggestion du sujet en dérivant sur le segment $[-p,p]$.

> [!INDICATION]
> Cherchez des bornes des queues indépendantes de $u$ pour les intégrales et pour leurs dérivées.

#### Solution

On tronque l'intégrale en posant $\varphi_p(u)=\int_{-p}^p f(x)e^{-2i\pi ux}\,dx$. La dérivation sur le segment donne

$$
\varphi_p'(u)=-2i\pi\int_{-p}^{p} x f(x)e^{-2i\pi ux}\,dx.
$$

Les queues de $\varphi_p$ sont majorées par l'intégrale de $f$ sur $\{|x|>p\}$, indépendamment de la fréquence. Celles de $\varphi_p'$ sont majorées par l'intégrale de $2\pi |x|f(x)$ sur le même ensemble. Cette dernière fonction est intégrable, puisque $\int_0^\infty x e^{-\pi t x^2}\,dx=1/(2\pi t)$.

Les deux suites convergent donc uniformément. Le théorème de dérivation des suites de fonctions donne $\widehat f\in C^1(\mathbb R)$ et

$$
\boxed{(\widehat f)'(u)=-2i\pi\int_{\mathbb R} x f(x)e^{-2i\pi ux}\,dx}.
$$

Pour tout $u$, on dispose en particulier de

$$
|\widehat f(u)-\varphi_p(u)|\le\int_{|x|>p}f(x)\,dx.
$$

Pour la suite des dérivées, la limite candidate est l'intégrale sur $\mathbb R$ dans la formule encadrée. Son écart à $\varphi_p'$ est contrôlé par la queue du premier moment absolu. Les majorants tendent vers zéro, indépendamment de $u$.

### Q10

**I.3 c)**

> [!INDICATION]
> Exprimez le facteur $xf(x)$ de l'intégrande au moyen de $f'(x)$.

> [!INDICATION]
> Intégrez par parties sur un intervalle borné et vérifiez la limite du terme de bord.

#### Solution

Puisque $f'(x)=-2\pi t x f(x)$, Q9 entraîne

$$
(\widehat f)'(u)=\frac{i}{t}\int_{\mathbb R} f'(x)e^{-2i\pi ux}\,dx.
$$

L'intégration par parties sur un intervalle borné, suivie du passage aux bornes infinies, donne

$$
\int_{\mathbb R} f'(x)e^{-2i\pi ux}\,dx=2i\pi u\,\widehat f(u).
$$

Le terme de bord tend vers zéro car $f(x)$ tend vers zéro aux deux infinis. Il vient

$$
\boxed{(\widehat f)'(u)=-\frac{2\pi u}{t}\widehat f(u)}.
$$

Dans l'intégration par parties, dériver $e^{-2i\pi ux}$ apporte le facteur $-2i\pi u$. Le signe de l'intégration par parties en fait $+2i\pi u$ devant $\widehat f(u)$. La multiplication par $i/t$ ramène ensuite le signe négatif de l'équation différentielle.

### Q11

**I.3 d)**

> [!INDICATION]
> Multipliez l'équation différentielle par un facteur intégrant. La valeur en zéro fixe la constante.

#### Solution

D'après Q10, la dérivée de $u\mapsto e^{\pi u^2/t}\widehat f(u)$ est nulle. La constante est sa valeur en zéro, donnée par Q8. Ainsi

$$
\boxed{\widehat f(u)=\frac{1}{\sqrt t}\,e^{-\pi u^2/t}}.
$$

> [!METHODE]
> Pour une équation scalaire $y'=a(u)y$, multipliez par l'exponentielle de l'opposé d'une primitive de $a$. Le produit a une dérivée nulle. La démarche s'applique ici à une fonction à valeurs complexes et ne demande aucune division par la solution.

### Q12

**I.4 a) — Équation fonctionnelle**

> [!INDICATION]
> Sur un segment, minorez $|x+p|$ lorsque $|p|$ est grand.

> [!INDICATION]
> Pour la périodicité, écrivez le terme général de $F(x+1)$ et effectuez une translation de l'indice.

#### Solution

Pour étudier la somme (2), on considère la série

$$
F(x)=\sum_{p\in\mathbb Z} f(x+p).
$$

Soit $M>0$. Pour $|x|\le M$ et $|p|\ge 2M$, on a $|x+p|\ge |p|/2$. Par suite,

$$
|f(x+p)|\le e^{-\pi t p^2/4}.
$$

Cela assure la convergence normale sur tout segment, donc la convergence absolue en chaque point et la continuité de $F$. L'absolue convergence autorise le changement d'indice $q=p+1$ dans $F(x+1)$, ce qui donne **$F(x+1)=F(x)$**.

L'inégalité triangulaire donne $|x+p|\ge |p|-M$. Seuls un nombre fini d'indices échappent au majorant retenu, et leurs termes sont continus sur le segment. Cette façon de traiter les grands indices servira aussi pour la série des dérivées.

### Q13

**I.4 b)**

> [!INDICATION]
> Étudiez la série des dérivées, puis estimez les coefficients par intégration par parties.

> [!INDICATION]
> Pour justifier la représentation, on peut pondérer les coefficients par $r^{|n|}$, sommer le noyau géométrique correspondant et comparer son intégrale à la valeur de $F$ quand $r\to1^-$.

#### Solution

Les deux premières dérivées de $f$ sont de la forme $P(x)e^{-\pi t x^2}$ avec $P$ polynomial. Leur module est donc majoré par une constante fois $e^{-\pi t x^2/2}$. L'estimation de Q12 s'applique aux séries des dérivées, d'où $F\in C^2(\mathbb R)$.

Pour $n\in\mathbb Z$, posons $c_n=\int_0^1F(s)e^{-2i\pi ns}\,ds$. Pour $n\ne0$, deux intégrations par parties, avec annulation des termes de bord par périodicité de $F$ et $F'$, donnent

$$
|c_n|\le\frac{1}{4\pi^2n^2}\int_0^1|F''(s)|\,ds.
$$

On justifie la représentation par une série avec le raisonnement suivant, valable pour toute fonction continue $1$-périodique dont les coefficients $c_n$ sont absolument sommables. Pour $0<r<1$, on somme les deux séries géométriques du noyau

$$
K_r(y)=\sum_{n\in\mathbb Z}r^{|n|}e^{2i\pi ny}.
$$

$$
K_r(y)=\frac{1-r^2}{1-2r\cos(2\pi y)+r^2}.
$$

Le noyau est positif et son intégrale sur $[-1/2,1/2]$ vaut $1$, par intégration terme à terme. Sur $\delta\le |y|\le 1/2$ pour $0<\delta<1/2$, il tend uniformément vers zéro quand $r\to 1^-$.

On soustrait $F(x)$ sous l'intégrale grâce à la masse $1$ du noyau. Sur $|y|<\delta$, la contribution est au plus $\sup_{|y|<\delta}|F(x-y)-F(x)|$.

Sur $|y|\ge\delta$, la contribution tend vers zéro pour $\delta$ fixé. En choisissant $\delta$ petit par continuité de $F$ en $x$, on obtient la limite $F(x)$.

L'intégration terme à terme et la périodicité donnent

$$
\int_{-1/2}^{1/2}F(x-y)K_r(y)\,dy =\sum_{n\in\mathbb Z}r^{|n|}c_ne^{2i\pi nx}.
$$

Dans la somme de droite on passe à la limite grâce à $\sum_{n\in\mathbb Z}|c_n|<\infty$. **La série de Fourier de $F$ représente donc $F$ et converge normalement.**

**Rappel de cours.** Le coefficient complexe en fréquence $n$ est la moyenne de $F(x)e^{-2i\pi nx}$ sur une période. Les deux intégrations par parties donnent un facteur $1/(2i\pi n)$ chacune, puisque les valeurs aux bords d'une période coïncident. On obtient ainsi un majorant sommable en $n$.

Dans le raisonnement avec $K_r$, le dénominateur de la formule fermée peut s'écrire $(1-r)^2+2r(1-\cos(2\pi y))$. Pour $\delta\le|y|\le1/2$, son second terme reste minoré par une constante positive lorsque $r$ est assez proche de $1$. On obtient donc bien la petite contribution loin de $y=0$.

Pour passer à la limite dans la somme, on peut contrôler uniformément sa queue par $\sum_{|n|>N}|c_n|$, puis laisser tendre $r$ vers $1$ dans les termes restants.

### Q14

**I.4 c)**

> [!INDICATION]
> Insérez la série des translatées dans l'intégrale sur $[0,1]$.

> [!INDICATION]
> Pour l'indice $p$, translatez l'intervalle d'intégration et utilisez le fait que la fréquence $n$ est entière.

#### Solution

Par convergence normale sur $[0,1]$, on intègre la série définissant $F$ terme à terme. Pour le terme d'indice $p$, le changement $s=x+p$ laisse le facteur exponentiel inchangé puisque $e^{2i\pi np}=1$. Ainsi

$$
c_n=\sum_{p\in\mathbb Z}\int_p^{p+1}f(s)e^{-2i\pi ns}\,ds.
$$

Les intervalles recouvrent $\mathbb R$ avec seuls des recouvrements aux extrémités, et l'intégrande est absolument intégrable. On obtient $c_n=\widehat f(n)$, d'où, par Q11,

$$
\boxed{c_n=\frac{1}{\sqrt t}\,e^{-\pi n^2/t}}.
$$

> [!METHODE]
> La translation $s=x+p$ transforme les intervalles d'une période en une partition de la droite. Elle crée aussi le facteur $e^{2i\pi np}$. Celui-ci vaut $1$ grâce au caractère entier des deux indices, ce qui permet de recoller les intégrales en une seule transformée.

### Q15

**I.4 d)**

> [!INDICATION]
> Évaluez les deux expressions de $F$ en zéro. Repérez le paramètre qui apparaît dans la nouvelle somme de gaussiennes.

#### Solution

La définition de $F$ donne $F(0)=\Theta(t)$. En $x=0$, son développement de Fourier et Q14 donnent

$$
F(0)=\frac{1}{\sqrt t}\sum_{n\in\mathbb Z}e^{-\pi n^2/t}.
$$

On obtient donc, pour $t>0$,

$$
\boxed{\Theta(t)=\frac{1}{\sqrt t}\Theta\!\left(\frac1t\right)}.
$$

Le calcul échange les deux sommes évaluées en zéro. Dans la première, on échantillonne la gaussienne de paramètre $t$ aux entiers. Dans la seconde, on échantillonne sa transformée aux mêmes points. Le nouveau paramètre est apporté par l'exposant de la transformée, et la racine au dénominateur par son facteur de normalisation.

### Q16

**I.5 a) — Application à l'étude de la fonction thêta**

> [!INDICATION]
> Posez $s=1/t$, de façon à réutiliser les estimations près de l'infini.

> [!INDICATION]
> Pour la limite de la différence, conservez un facteur exponentiel dans le reste. Pour l'encadrement sur $]0,1]$, transportez directement l'inégalité de I.2 c).

#### Solution

Par Q15 et Q6, la différence $\Theta(t)-t^{-1/2}$ vaut $2t^{-1/2}R_1(1/t)$. Elle est positive. D'après Q5,

$$
\Theta(t)-\frac1{\sqrt t}\le\frac{2e^{-\pi/t}}{\sqrt t(1-e^{-2\pi/t})}.
$$

Ce majorant tend vers zéro par croissance comparée. Ainsi

$$
\boxed{\lim_{t\to0^+}\left(\Theta(t)-\frac1{\sqrt t}\right)=0}.
$$

Pour $0<t\le1$, posons $A(t)=t^{-1/2}(1+2e^{-\pi/t})$. En appliquant Q7 à $1/t$ et en multipliant par $t^{-1/2}$, il vient

$$
\boxed{A(t)\le \Theta(t)}.
$$

$$
\boxed{\Theta(t)\le A(t)+\frac{10^{-5}}{\sqrt t}}.
$$

Comme $A(t)-t^{-1/2}=2e^{-\pi/t}/\sqrt t$, on en déduit l'encadrement de $\Theta(t)-t^{-1/2}$ :

$$
\boxed{\frac{2e^{-\pi/t}}{\sqrt t}\le \Theta(t)-\frac{1}{\sqrt t}\le \frac{2e^{-\pi/t}+10^{-5}}{\sqrt t}}.
$$

> [!PIEGE]
> Après multiplication par $t^{-1/2}$, une erreur constante de taille $10^{-5}$ est majorée par une quantité qui diverge au voisinage de zéro. Pour la limite de la différence, le facteur $e^{-\pi/t}$ de Q5 l'emporte sur la puissance $t^{-1/2}$.

### Q17

**I.5 b)**

> [!INDICATION]
> Dérivez avant d'évaluer l'équation fonctionnelle en son point fixe.

> [!INDICATION]
> Pour l'arrondi, serrez la borne d'erreur en conservant assez de termes de la somme gaussienne.

#### Solution

On dérive l'équation fonctionnelle de Q15.

$$
\Theta'(t)=-\frac{\Theta(1/t)}{2t^{3/2}}-\frac{\Theta'(1/t)}{t^{5/2}}.
$$

En évaluant en $t=1$, les deux occurrences de $\Theta'(1)$ se regroupent et donnent

$$
\boxed{\Theta'(1)=-\frac14\Theta(1)}.
$$

On approche $\Theta(1)$ par $1+2e^{-\pi}+2e^{-4\pi}$. D'après Q5, l'erreur $2R_3(1)$ est au plus $2e^{-9\pi}/(1-e^{-6\pi})<1{,}1\times10^{-12}$. L'erreur transmise à $\Theta'(1)$ est quatre fois plus petite. Les valeurs arrondies à $10^{-5}$ sont

$$
\boxed{\Theta(1)\simeq 1{,}08643}.
$$

$$
\boxed{\Theta'(1)\simeq -0{,}27161}.
$$

**Rappel de cours.** La dérivée de la composée $\Theta(1/t)$ fait intervenir la dérivée de l'inverse, soit $-1/t^2$. Le facteur supplémentaire $t^{-1/2}$ explique le terme en $t^{-5/2}$ dans la dérivée de l'équation fonctionnelle.

La seule marge de $10^{-5}$ dans l'encadrement de Q7 laisse ouverte la question de l'arrondi. Avec le terme $2e^{-4\pi}$ et la nouvelle borne de reste, on obtient $1{,}08643481121<\Theta(1)<1{,}08643481122$. Cet intervalle certifie l'arrondi à cinq décimales.

### Q18

**I.5 c)**

> [!INDICATION]
> Réunissez les deux comportements aux bords, les signes des dérivées et la tangente à l'abscisse $1$.

> [!INDICATION]
> Calculez quelques ordonnées avec le paramètre $t$ ou son inverse, en choisissant celui qui donne la troncature la plus précise.

#### Solution

Dans un repère orthonormal d'abscisse $t$, tracer les asymptotes $t=0$ et $y=1$.

La courbe descend de $+\infty$ vers $1$, reste au-dessus de $y=1$ et est strictement convexe. Près de $0$, elle s'approche de la courbe $y=t^{-1/2}$ par valeurs supérieures. La tangente à l'abscisse $1$ a pour équation

$$
\boxed{y=\Theta(1)\left(1-\frac{t-1}{4}\right)}.
$$

Placer les points suivants et les relier en respectant la décroissance, la convexité et la tangente. Les ordonnées sont obtenues avec les termes d'indices $0,\pm1,\pm2$ et la borne de Q5 avec $k=3$, en appliquant d'abord Q15 pour $t<1$.

| $t$ | 0,125 | 0,25 | 0,5 | 0,75 | 1 | 1,5 | 2 | 3 |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| $\Theta(t)$ à $10^{-5}$ | 2,82843 | 2,00001 | 1,41950 | 1,18972 | 1,08643 | 1,01797 | 1,00373 | 1,00016 |

Croquis dans la fenêtre $1\le y\le3$. L'axe vertical porte l'asymptote $t=0$. À droite, la branche rejoint les pointillés à la résolution du croquis.

```text
    y
    ^
3,0 | *
2,8 | **
2,6 |  *
2,4 |  **
2,2 |   **
2,0 |    **
1,8 |     **
1,6 |      ***
1,4 |        ****
1,2 |           ********
1,0 +..................****************.  y = 1
    0         0,5       1,0       1,5   t
```

Pour effectuer le tracé, prendre la même longueur pour une unité sur les deux axes. La courbe est très proche de $y=t^{-1/2}$ avant $t=0{,}25$. Vers la droite, l'écart à l'horizontale devient inférieur à $0{,}004$ dès $t=2$. Autour de $t=1$, tracer d'abord la tangente à l'aide de sa pente calculée en Q17. Comme $\Theta$ est convexe, les arcs de part et d'autre du point de tangence restent au-dessus de cette droite.

## Partie II — Étude d'une formule sommatoire

Dans le cas général, on remplace les majorants géométriques par des estimations en fonction des intégrales absolues de $f$, $f'$ et $f''$. Ces trois intégrales servent à contrôler les translatées, leurs dérivées et les coefficients de Fourier.

**Rappel de cours.** Dans une intégration par parties sur une demi-droite, commencer par écrire le terme de bord sur un intervalle fini. Son passage à la limite dépend ici de la convergence de $f$ et de $f'$ vers zéro. Les bornes unilatérales se calculent séparément quand on découpe l'intégrale en zéro.

On suppose $f$ de classe $C^2$ sur $\mathbb R$. Les intégrales absolues de $f$, $f'$ et $f''$ sont supposées finies.

On reprend les définitions (1) de $\widehat f$ et (2) de $F$. On note $N_1(g)=\int_{\mathbb R}|g(s)|\,ds$ et $N_\infty(g)=\sup_{s\in\mathbb R}|g(s)|$ lorsque ces quantités sont finies.

### Q19

**II.1 a) — Étude de la fonction $\widehat f$**

> [!INDICATION]
> Encadrez le module de l'intégrande et étudiez la convergence uniforme des intégrales tronquées en fréquence.

#### Solution

L'intégrande dans (1) est majoré en module par $|f|$, donc $\widehat f$ est bien définie et

$$
\boxed{N_\infty(\widehat f)\le N_1(f)}.
$$

Pour la continuité, les intégrales tronquées sont continues en $u$. Elles convergent uniformément vers $\widehat f$ car l'erreur est majorée par $\int_{|x|>p}|f(x)|\,dx$, qui tend vers zéro. **$\widehat f$ est continue et bornée.**

La majoration des queues ne dépend pas de $u$ : appliquée aux seules queues, elle garantit que les intégrales tronquées $\varphi_p$ convergent uniformément sur $\mathbb R$ vers $\widehat f$. Chaque $\varphi_p$ est continue en $u$ par convergence dominée, car l'intégrande est dominé par $|f|$ sur $[-p,p]$.

### Q20

**II.1 b)**

> [!INDICATION]
> Montrez d'abord que $f$ et $f'$ ont des limites aux deux infinis grâce à l'intégrabilité de leur dérivée.

> [!INDICATION]
> Utilisez leur intégrabilité absolue pour déterminer ces limites, puis intégrez par parties avec la même exponentielle pour chaque dérivée.

#### Solution

Soit $g=f$ ou $g=f'$. La relation $g(x)=g(0)+\int_0^x g'(s)\,ds$ et l'intégrabilité de $|g'|$ donnent des limites finies aux deux infinis. L'intégrabilité de $|g|$ impose que ces limites soient nulles, car une limite non nulle minorerait $|g|$ par une constante positive sur une demi-droite.

L'intégration par parties donne alors

$$
\widehat{g'}(u)=2i\pi u\,\widehat g(u).
$$

En appliquant cette relation successivement à $f$ et à $f'$,

$$
\boxed{\widehat{f'}(u)=2i\pi u\,\widehat f(u)}.
$$

$$
\boxed{\widehat{f''}(u)=(2i\pi u)^2\widehat f(u)}.
$$

> [!PIEGE]
> Établissez d'abord l'existence de la limite grâce à l'intégrabilité absolue de la dérivée. L'intégrabilité absolue de la fonction permet ensuite de conclure que cette limite est nulle.

### Q21

**II.1 c)**

> [!INDICATION]
> Isolez le terme de fréquence nulle. Aux autres fréquences entières, estimez la transformée de $f''$ par son intégrale absolue.

#### Solution

Pour $n\ne 0$, on combine Q20 et la majoration de la transformée de $f''$ par son intégrale absolue.

$$
|\widehat f(n)|\le\frac{N_1(f'')}{4\pi^2 n^2}.
$$

Le terme $\widehat f(0)$ est fini. **La série $\sum_{n\in\mathbb Z}\widehat f(n)$ converge absolument.**

Le carré de $2i\pi n$ explique la vitesse de décroissance en $n^{-2}$. Cette estimation justifie la sommation sur les deux demi-axes d'indices et sera suffisante pour représenter $F$ par sa série.

### Q22

**II.2 a) — Étude de la fonction $F$**

> [!INDICATION]
> Sur $[x+p,x+p+1]$, écrivez la différence entre la valeur à gauche et la valeur en un point quelconque sous forme d'intégrale.

> [!INDICATION]
> Moyennez sur l'intervalle, appliquez l'inégalité triangulaire, puis sommez en $p$ : pour $x$ fixé, les intervalles $[x+p,x+p+1]$ recouvrent $\mathbb R$ sans chevauchement, sauf aux extrémités.

#### Solution

Posons $b=x+p$. Pour $s\in[b,b+1]$, le théorème fondamental de l'analyse donne

$$
|f(b)-f(s)|\le\int_b^{b+1}|f'(v)|\,dv.
$$

En intégrant en $s$ sur cet intervalle de longueur $1$, on obtient l'inégalité demandée.

$$
\boxed{\left|f(b)-\int_b^{b+1}f(s)\,ds\right|\le \int_b^{b+1}|f'(s)|\,ds}.
$$

Il en résulte

$$
|f(x+p)|\le\int_{x+p}^{x+p+1}\bigl(|f(s)|+|f'(s)|\bigr)\,ds.
$$

Pour $x$ fixé, la somme des intégrales de droite sur $p\in\mathbb Z$ vaut $N_1(f)+N_1(f')$. **La série (2) converge donc absolument.**

Le rôle de la longueur $1$ apparaît lorsqu'on intègre $f(b)-f(s)$ en $s$. La valeur fixe $f(b)$ devient exactement l'intégrale de la constante sur la cellule. Le résultat fournit un moyen de majorer une valeur ponctuelle par deux quantités intégrales, applicable même lorsque $f$ est complexe.

### Q23

**II.2 b)**

> [!INDICATION]
> Pour la continuité, fixez d'abord une cellule $[m,m+1]$. Cherchez un intervalle fixe qui contienne $[x+p,x+p+1]$ pour tout $x$ dans la cellule.

> [!INDICATION]
> Comptez les recouvrements des intervalles fixes, puis revenez aux intervalles de longueur $1$ pour la borne de la somme.

#### Solution

Le changement d'indice dans la série absolument convergente donne $F(x+1)=F(x)$. Pour $x\in[m,m+1]$ avec $m\in\mathbb Z$, la dernière inégalité de Q22 donne

$$
|f(x+p)|\le\int_{m+p}^{m+p+2}\bigl(|f(s)|+|f'(s)|\bigr)\,ds.
$$

La somme des majorants est finie puisque chaque intervalle élémentaire entre deux entiers est compté deux fois. La convergence normale sur chaque $[m,m+1]$ donne la continuité sur $\mathbb R$. Enfin, en sommant l'estimation de Q22 à $x$ fixé, on obtient

$$
\boxed{N_\infty(F)\le N_1(f)+N_1(f')}.
$$

> [!METHODE]
> Pour la convergence normale, la borne doit être indépendante de $x$ sur la cellule. L'élargissement de $[x+p,x+p+1]$ donne des intervalles de longueur $2$ et assure un recouvrement contrôlé. Pour estimer $|F(x)|$, on peut ensuite fixer $x$ et utiliser la partition initiale de longueur $1$.

### Q24

**II.2 c)**

> [!INDICATION]
> Réutilisez l'estimation uniforme sur une cellule en prenant la dérivée de $f$ comme nouvelle fonction.

#### Solution

On reprend la majoration uniforme de Q23 en remplaçant $(f,f')$ par $(f',f'')$. La série des dérivées converge normalement sur chaque $[m,m+1]$, donc sur tout segment. La dérivation terme à terme donne **$F\in C^1(\mathbb R)$** et

$$
\boxed{F'(x)=\sum_{p\in\mathbb Z}f'(x+p)}.
$$

L'hypothèse d'intégrabilité de $|f''|$ fournit ici le majorant de la série des dérivées, en plus de son rôle dans la décroissance des coefficients à Q21. Sur un segment qui traverse un entier, il suffit de couvrir le segment par un nombre fini de cellules pour en déduire la convergence uniforme.

### Q25

**II.3 a) — Développement de $F$ en série de Fourier**

> [!INDICATION]
> Calculez les coefficients de $F$ comme pour la gaussienne. Vérifiez l'hypothèse de sommabilité nécessaire à la représentation.

> [!INDICATION]
> Pour la formule sans facteurs exponentiels, cherchez une abscisse où toutes les phases valent $1$.

#### Solution

L'intégration terme à terme sur $[0,1]$ est permise par Q23. Comme en Q14, la translation $s=x+p$ et l'identité $e^{2i\pi np}=1$ donnent

$$
c_n(F)=\sum_{p\in\mathbb Z}\int_p^{p+1}f(s)e^{-2i\pi ns}\,ds.
$$

En regroupant les intégrales, on obtient $c_n(F)=\widehat f(n)$. Q21 assure la sommabilité absolue de ces coefficients, et la continuité de $F$ permet d'appliquer le raisonnement de Q13. La relation (3) est donc

$$
\boxed{F(x)=\sum_{n\in\mathbb Z}\widehat f(n)e^{2i\pi nx}}.
$$

En $x=0$, cela donne la formule sommatoire (4).

$$
\boxed{\sum_{p\in\mathbb Z}f(p)=\sum_{n\in\mathbb Z}\widehat f(n)}.
$$

La formule (3) identifie deux objets. La somme des translatées est contrôlée en espace par les intégrales sur des cellules. La série de Fourier est contrôlée en fréquence par la décroissance des coefficients. L'évaluation en zéro donne une identité entre deux sommes échantillonnées, et leur convergence absolue est déjà acquise des deux côtés.

### Q26

**II.3 b)**

> [!INDICATION]
> Découpez chaque intégration par parties à zéro et comparez les traces à gauche et à droite.

> [!INDICATION]
> Pour la série des dérivées de $F$, localisez les translatées dont l'argument s'annule. Reprenez les estimations sur les autres translatées.

#### Solution

Supposons $f$ continue sur $\mathbb R$. Ses restrictions aux demi-droites fermées d'origine $0$ sont de classe $C^2$. Les trois intégrales absolues sont toujours supposées finies. On intègre par parties sur chacune des deux demi-droites ouvertes, et on pose $J=f'(0^+)-f'(0^-)$.

**II.1 a).** La preuve de Q19 n'utilise que l'intégrabilité absolue de $f$ pour majorer les queues et contrôler $N_\infty(\widehat f)$. Elle s'applique.

**II.1 b) et c).** L'argument de Q20 s'applique sur chaque demi-droite et montre que $f$ et $f'$ tendent vers zéro aux infinis. En intégrant par parties séparément de part et d'autre de zéro, les contributions en $0$ de $f$ se compensent par continuité. Celles de $f'$ donnent $f'(0^-)-f'(0^+)$. Ainsi

$$
\widehat{f'}(u)=2i\pi u\,\widehat f(u).
$$

$$
\widehat{f''}(u)=(2i\pi u)^2\widehat f(u)-J.
$$

Pour $n\ne0$,

$$
|\widehat f(n)|\le \frac{N_1(f'')+|J|}{4\pi^2n^2}.
$$

La série des coefficients reste absolument convergente.

**II.2 a) et b).** Le théorème fondamental de l'analyse s'applique à $f$ sur un intervalle traversant zéro en le scindant en deux et en utilisant la continuité de $f$ au raccord. Les estimations de Q22 et Q23, ainsi que la périodicité et la continuité de $F$, restent valables.

**II.2 c).** Fixons une cellule $[m,m+1]$. Pour les indices $p$ tels que $0\notin[m+p,m+p+2]$, la majoration de Q23 avec $(f',f'')$ s'applique. Les termes correspondant aux indices restants sont en nombre fini. Leurs dérivées sont continues à l'intérieur et se prolongent du côté de la cellule à ses deux extrémités. La série des dérivées converge donc uniformément sur la cellule avec ces valeurs aux extrémités.

La dérivation terme à terme donne $F\in C^1(\mathbb R\setminus\mathbb Z)$ et des dérivées unilatérales aux entiers. À l'entier $m$, seul le terme $p=-m$ contribue au saut éventuel, d'où

$$
\boxed{F'(m^+)-F'(m^-)=J}.
$$

Si $J=0$, les dérivées se raccordent. La fonction $F$ est alors de classe $C^1(\mathbb R)$.

Le calcul des coefficients de Q25 utilise la convergence normale de la série (2). On obtient encore $c_n(F)=\widehat f(n)$. Par continuité de $F$ et sommabilité absolue de ces coefficients, Q13 donne **les relations (3) et (4) sous les hypothèses affaiblies**.

Pour voir le signe du terme de raccord, considérez l'intégration par parties appliquée à $f'$ sur $[-A,0]$ et sur $[0,A]$. L'extrémité droite du premier intervalle fournit $+f'(0^-)$. L'extrémité gauche du second fournit $-f'(0^+)$. Le facteur exponentiel vaut $1$ en zéro dans les deux cas.

> [!PIEGE]
> La continuité de $f$ suffit à faire disparaître son propre terme de raccord. Il faut vérifier séparément celui de $f'$. La formule de Fourier porte sur les valeurs de la fonction $F$, qui reste continue même aux entiers.

### Q27

**II.4 a) — Application**

> [!INDICATION]
> Calculez la transformée en séparant les demi-droites. Dans la somme des translatées, distinguez les signes de $x+p$ sur l'intervalle demandé.

> [!INDICATION]
> Regroupez les fréquences opposées dans (3) en ayant isolé la fréquence nulle.

#### Solution

Prenons $f(x)=e^{-2\pi a|x|}$ avec $a>0$. La fonction est continue et $C^2$ sur chacune des demi-droites fermées. Sur chacune des demi-droites ouvertes, ses dérivées sont des multiples de $f$, donc les trois intégrales absolues convergent. En séparant les demi-droites,

$$
\widehat f(u)=\frac{1}{2\pi(a+iu)}+\frac{1}{2\pi(a-iu)}.
$$

$$
\widehat f(u)=\frac{a}{\pi(a^2+u^2)}.
$$

La relation (3) s'écrit sur $\mathbb R$

$$
\boxed{\sum_{p\in\mathbb Z}e^{-2\pi a|x+p|} =\frac{a}{\pi}\sum_{n\in\mathbb Z}\frac{e^{2i\pi nx}}{n^2+a^2}}.
$$

Pour $0\le x<1$, les indices $p\ge0$ et $p\le -1$ donnent deux séries géométriques.

$$
F(x)=\frac{e^{-2\pi ax}+e^{-2\pi a(1-x)}}{1-e^{-2\pi a}}.
$$

$$
F(x)=\frac{\cosh\bigl(\pi a(1-2x)\bigr)}{\sinh(\pi a)}.
$$

Le terme $n=0$ dans (3) vaut $1/(\pi a)$. Le regroupement des indices opposés donne la somme cherchée.

$$
\boxed{\sum_{n=1}^{\infty}\frac{\cos(2\pi nx)}{n^2+a^2} =\frac{\pi}{2a}\frac{\cosh\bigl(\pi a(1-2x)\bigr)}{\sinh(\pi a)} -\frac{1}{2a^2}}.
$$

Pour l'intégrale de transformée, la substitution $s=-x$ sur la demi-droite négative change le signe de la phase. Pour la somme des translatées, les indices négatifs s'écrivent $p=-1-j$ avec $j\ge0$. On a alors $|x+p|=1-x+j$ sur $[0,1[$. Cette écriture explique le second terme géométrique, qui reste présent à $x=0$.

La forme hyperbolique s'obtient en multipliant le numérateur et le dénominateur par $e^{\pi a}$. On utilise ensuite $e^{i\theta}+e^{-i\theta}=2\cos\theta$ pour réunir les fréquences opposées.

### Q28

**II.4 b)**

> [!INDICATION]
> Faites tendre $a$ vers zéro avec un majorant sommable indépendant de $a$.

> [!INDICATION]
> Factorisez le premier terme de $\sinh(\pi a)$ avant le développement limité. Cherchez le premier terme qui subsiste après l'annulation des termes en $a^{-2}$.

#### Solution

Lorsque $a\to0^+$, on passe à la limite dans la série de Q27 par domination par $\sum_{n\ge1}n^{-2}$. Pour calculer la limite de son expression fermée, posons $z=\pi a$ et $b=1-2x$. Les développements limités donnent

$$
\cosh(bz)=1+\frac{b^2z^2}{2}+O(z^4).
$$

$$
\frac{\sinh z}{z}=1+\frac{z^2}{6}+O(z^4).
$$

Le membre de droite de Q27 est $\frac1{2a^2}\bigl(\frac{\cosh(bz)}{\sinh z/z}-1\bigr)$. Sa limite est $\frac{\pi^2}{2}\bigl(\frac{b^2}{2}-\frac16\bigr)$. En développant $b^2$, on trouve, pour $0\le x<1$,

$$
\boxed{\sum_{n=1}^{\infty}\frac{\cos(2\pi nx)}{n^2} =\pi^2\left(x^2-x+\frac16\right)}.
$$

> [!METHODE]
> Une expression de la forme $a^{-2}(H(a)-1)$ demande un développement de $H(a)$ jusqu'au terme d'ordre deux. Ici la factorisation de $\sinh z$ montre l'annulation des termes singuliers avant de prendre la limite.

La formule obtenue en $x=0$ redonne $\sum_{n\ge1}n^{-2}=\pi^2/6$. Elle est symétrique sous $x\mapsto1-x$ à l'intérieur de l'intervalle, comme la série de cosinus.

## Bilan

- **Séries de fonctions.** S'entraîner à construire un majorant uniforme sur un segment, puis à recommencer pour les dérivées. Q2, Q3 et Q24 donnent trois applications de cette démarche.
- **Transformée de Fourier.** Vérifier les termes de bord, suivre le signe de la phase et distinguer la dérivée de $\widehat f$ de la transformée de $f'$. Refaire le calcul de la gaussienne en Q8–Q11 et celui du saut en Q26.
- **Périodisation.** Retrouver le coefficient de Fourier à partir d'une période en décalant l'intégrale pour chaque translatée. La décroissance en $n^{-2}$ permet de retrouver la somme périodique à partir de ses coefficients.
- **Estimations et limites.** Dans Q16, une erreur absolue à l'infini doit garder sa décroissance après changement d'échelle. Dans Q28, justifier d'abord l'échange de limite dans la série, puis calculer le terme d'ordre deux de l'expression fermée.
