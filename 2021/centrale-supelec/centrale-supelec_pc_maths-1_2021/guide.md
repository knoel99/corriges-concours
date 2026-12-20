# Centrale-Supélec PC — Maths 1 2021 · Corrigé guidé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | GPT-6.2 Astra | max · vitesse non renseignée | non renseignée | — |
| Révision | Claude Sonnet 5.5 | max · standard | 20/12/2026 | [voir le diff](https://github.com/knoel99/corriges-concours/commit/f5291451ff71358ffcf96791a11b5a42ca020c9d#diff-fba9339ca5f98a20ec0986f186b1f4684f2bd9e0ae4ed121834b3dc24abd4f51) |

## Présentation du sujet

Pourquoi des nombres qui comptent des trajectoires de particule apparaissent-ils dans un déterminant ? Le lien à construire est la notion de **moment** : dans la dernière partie, le nombre de Catalan $C_n$ sera le produit scalaire du monôme $X^n$ avec $1$.

- **Partie I, Q1–Q20.** On part de sauts indépendants. Le dénombrement des chemins donne la loi du premier retour, puis une relation de convolution. Les outils d'analyse sont le produit de Cauchy, les séries entières, le développement du binôme et la formule de Stirling.
- **Partie II, Q21–Q26.** Indépendamment de la marche, on étudie la matrice d'un produit scalaire dans deux bases de polynômes. C'est la partie la plus courte ; on peut l'aborder même si l'étude de la série génératrice n'a pas abouti.
- **Partie III, Q27–Q37.** Un changement de variable trigonométrique donne une base orthogonale explicite. Une intégration par parties identifie les moments. Les dernières questions demandent surtout de bien repérer les lignes et les colonnes d'un déterminant.

**Organisation possible des 4 heures**, calculatrice autorisée : 1 h 50 pour I, 35 min pour II, 1 h 20 pour III, puis 15 min de relecture. Les Q1–Q5, Q21–Q24 et Q27–Q29 se prêtent à des arguments courts. Deux passages méritent davantage de temps : distinguer *retour* et *premier retour* en I.B, puis comprendre pourquoi les cofacteurs de Q36 ne changent pas quand on remplace une ligne.

## Partie I — Étude d'une marche aléatoire sur $\mathbb Z$

On notera $q=1-p$ et $a=pq$. Deux objets sont à distinguer : $S_n$ décrit la position à un instant fixé ; $T$ dépend de toute la trajectoire et, par convention, vaut **zéro en l'absence de retour**.

### I.A – Espérance et variance de $S_n$

### Q1
> [!INDICATION]
> Transformer « nombre de fois où » en une somme d'indicatrices. Quelles hypothèses permettent de reconnaître la loi de cette somme ?

#### Solution

Pour chaque $k$, l'indicatrice $B_k=\mathbf 1_{\{X_k=1\}}$ vaut $1$ avec probabilité $p$ et $0$ avec probabilité $q$. Les $B_k$ sont indépendantes car chacune ne dépend que du saut $X_k$. Or $Y_n=\sum_{k=1}^n B_k$ : **$Y_n$ suit la loi $\mathcal B(n,p)$**. Pour $k$ entier entre $0$ et $n$,

$$\mathbb P(Y_n=k)=\binom nk p^kq^{n-k}.$$

Le coefficient binomial compte les choix des $k$ instants de montée. La moyenne d'une indicatrice vaut $p$ et sa variance vaut $pq$. En additionnant les moyennes, et aussi les variances grâce à l'indépendance, on trouve

$$\begin{aligned}
\mathbb E(Y_n)&=np,\\
\operatorname{Var}(Y_n)&=npq.
\end{aligned}$$

### Q2
> [!INDICATION]
> Une fois connu le nombre de montées, reste-t-il une incertitude sur le nombre de descentes ? Sur la position finale ?

#### Solution

Les $Y_n$ montées contribuent pour $+Y_n$ au déplacement. Les $n-Y_n$ descentes contribuent pour $-(n-Y_n)$. D'où

$$\boxed{S_n=2Y_n-n}$$

L'espérance subit la même transformation affine. Pour la variance, une translation n'a pas d'effet et le facteur multiplicatif est élevé au carré :

$$\begin{aligned}
\mathbb E(S_n)&=2np-n\\
 &=n(2p-1),\\
\operatorname{Var}(S_n)&=4\operatorname{Var}(Y_n)\\
 &=4npq.
\end{aligned}$$

Enfin $S_n+n$ est le double d'un entier. Ainsi $S_n\equiv n\pmod 2$ ; **une position nulle est impossible à un instant impair**.

### I.B – Chemins de Dyck et loi du premier retour à l'origine

### Q3
> [!INDICATION]
> Tracer les chemins pas à pas, en éliminant une branche dès qu'elle descend sous zéro ou qu'il ne reste plus assez de pas pour revenir à zéro.

#### Solution

On trouve **$C_3=5$**. Voici une représentation par les ordonnées des sommets : dans chaque ligne, on relie successivement les points d'abscisses $0,1,\ldots,6$.

| Chemin | $0$ | $1$ | $2$ | $3$ | $4$ | $5$ | $6$ |
|---|---:|---:|---:|---:|---:|---:|---:|
| 1 | 0 | 1 | 2 | 3 | 2 | 1 | 0 |
| 2 | 0 | 1 | 2 | 1 | 2 | 1 | 0 |
| 3 | 0 | 1 | 2 | 1 | 0 | 1 | 0 |
| 4 | 0 | 1 | 0 | 1 | 2 | 1 | 0 |
| 5 | 0 | 1 | 0 | 1 | 0 | 1 | 0 |

Le troisième chemin, par exemple, touche zéro à l'instant $4$. Cela est autorisé : pour un chemin de Dyck, il est demandé de **ne pas passer sous zéro**, non de ne revenir à zéro qu'au dernier pas.

### Q4
> [!INDICATION]
> Marquer le point d'abscisse $2r$ et le point d'arrivée. À quelles hauteurs peuvent se trouver les sommets situés strictement entre ces deux points ?

> [!INDICATION]
> Repérer les extrémités de la portion correspondant aux pas de $\beta$, puis choisir une nouvelle hauteur de référence pour cette portion.

#### Solution

Voici la découpe ; les portions marquées $\alpha$ et $\beta$ désignent des chemins, pas des segments horizontaux.

```text
                      (2r+1,1) --- β, à hauteur ≥ 1 --- (2n+1,1)
                         /                                  \
(0,0) --- α --- (2r,0)                                       (2n+2,0)
```

À l'instant $2r$, le chemin est sur l'axe et ne peut pas passer en dessous : **$\gamma_{2r+1}=1$**. Juste avant l'arrivée, il est nécessairement à la hauteur $1$, puisqu'il doit atteindre $0$ en un seul pas : **$\gamma_{2n+2}=-1$**.

Le chemin $\alpha$ hérite de la non-négativité de $\gamma$ et se termine à la hauteur $0$. C'est donc un chemin de Dyck. Pour $\beta$, utilisons le fait que **tous les zéros ont une abscisse paire**. Par définition de $r$, il n'y en a aucun entre $2r$ et $2n+2$ strictement. Pour $0\le j\le 2(n-r)$, l'ordonnée relative sur $\beta$ est

$$s_\beta(j)=s_\gamma(2r+1+j)-1.$$

Elle est positive ou nulle, et vaut zéro aux deux extrémités. Ainsi $\beta$ est lui aussi un chemin de Dyck.

### Q5
> [!INDICATION]
> Quelle information sur les effectifs des deux types de pas donne la condition $s_\gamma(2n)=0$ ?

#### Solution

Si le chemin comporte $b$ montées, sa hauteur finale est $b-(2n-b)$. Elle vaut zéro, donc il comporte exactement $n$ montées et $n$ descentes. L'événement $A_{t,\gamma}$ impose **l'ordre** de ces pas. Par indépendance, sa probabilité est le produit des $2n$ probabilités individuelles :

$$\boxed{\mathbb P(A_{t,\gamma})=p^nq^n=a^n}$$

Elle ne dépend pas de $t$, car la loi de chaque saut est la même à tous les instants. Il n'y a pas de facteur binomial : on calcule la probabilité d'un seul chemin prescrit.

### Q6
> [!INDICATION]
> Pour un premier retour, étudier le signe des hauteurs strictement intermédiaires, en distinguant le premier pas.

> [!INDICATION]
> Dans le cas d'un premier pas positif, enlever les pas initial et final. Quel chemin voit-on si l'on place le nouvel axe à la hauteur $1$ ?

#### Solution

Un retour impose une hauteur nulle, donc un instant pair par Q2. Si la particule ne revient pas, $T=0$ est également pair.

Supposons que le premier retour ait lieu à l'instant $2n+2$ et que le premier pas soit positif. Entre les instants $1$ et $2n+1$, les hauteurs sont strictement positives : on ne peut passer du côté négatif par pas unitaires sans toucher zéro. Les hauteurs aux deux extrémités de cet intervalle valent $1$. Après suppression du premier et du dernier pas et translation d'une unité vers le bas, il reste un chemin de Dyck de longueur $2n$.

La construction est réversible : on peut choisir librement ce chemin parmi $C_n$ possibilités. Pour un premier pas négatif, la réflexion par rapport à l'axe fournit encore $C_n$ possibilités. Chaque chemin complet a exactement $n+1$ montées et $n+1$ descentes, donc la probabilité $a^{n+1}$. Ces prescriptions étant disjointes,

$$\boxed{\mathbb P(T=2n+2)=2C_n a^{n+1}\qquad(n\ge0)}$$

Pour $n=0$, on retrouve les deux trajets de longueur $2$ : montée-descente et descente-montée.

> [!PIEGE]
> Si $p\ne1/2$, la réflexion n'est pas une symétrie de la loi de tous les chemins. Elle préserve ici les probabilités parce que chaque trajet considéré possède autant de montées que de descentes.

### I.B.1) Série génératrice des nombres de Catalan

### Q7
> [!INDICATION]
> Classer les chemins de longueur $2n+2$ selon la position du dernier zéro avant l'arrivée. Penser aux deux valeurs extrêmes de $r$.

#### Solution

À $r$ fixé, Q4 donne une paire : un préfixe $\alpha$ de longueur $2r$ et un chemin $\beta$ de longueur $2(n-r)$. Inversement, choisissons deux chemins de Dyck de ces longueurs et concaténons

$$\alpha,\quad +1,\quad \beta,\quad -1.$$

Durant $\beta$, la hauteur absolue vaut $1$ plus la hauteur d'un chemin de Dyck. On ne peut donc pas toucher zéro dans cette portion. Le dernier zéro avant l'arrivée est bien situé juste après $\alpha$. Cela prouve la bijection et explique pourquoi on **multiplie** les deux nombres de choix à $r$ fixé.

Pour $r=0$, le préfixe est vide ; pour $r=n$, c'est $\beta$ qui est vide. La convention $C_0=1$ compte exactement ce choix. En **additionnant** les effectifs pour les différentes valeurs de $r$, il vient

$$\boxed{C_{n+1}=\sum_{r=0}^{n} C_rC_{n-r}}$$

> [!METHODE]
> Une décomposition en deux morceaux de tailles complémentaires produit une convolution. Il faut prouver la réciproque de la découpe : sans elle, on ne sait pas si tous les couples sont permis ni s'ils donnent des objets distincts.

### Q8
> [!INDICATION]
> Les nombres à sommer sont indépendants du biais de la marche. Choisir la marche pour laquelle le poids d'un chemin fournit précisément la puissance de $4$ voulue.

#### Solution

Choisissons $p=1/2$, de sorte que $a=1/4$. La loi de Q6 donne alors

$$\mathbb P(T=2n+2)=\frac12\,\frac{C_n}{4^n}.$$

Pour tout $N$, la somme des probabilités de ces événements, de $n=0$ à $n=N$, est au plus $1$ puisqu'ils sont deux à deux incompatibles. On en déduit

$$\sum_{n=0}^N\frac{C_n}{4^n}\le 2.$$

Comme $C_n\ge0$, les sommes partielles croissent : **la série est convergente**. À ce stade, la majoration suffit ; il n'est pas nécessaire de savoir si le retour est presque sûr.

### Q9
> [!INDICATION]
> Revenir à la définition de la convergence normale : quelle série numérique doit-on étudier ?

#### Solution

Pour parler de convergence normale, il faut sommer les normes uniformes des termes, et non seulement vérifier leur convergence vers zéro. Ici, pour tout $n$,

$$\sup_{t\in[-1/4,1/4]}|C_nt^n|=\frac{C_n}{4^n}.$$

Ce maximum est atteint, par exemple, en $t=1/4$. La série des normes converge d'après Q8, d'où la **convergence normale sur tout $I$**, bornes comprises. Les sommes partielles étant continues, la limite uniforme $f$ est continue sur $I$. Ce dernier fait servira à sélectionner une racine en Q14.

### Q10
> [!INDICATION]
> Isoler le terme d'indice zéro dans $G_T$. Dans le reste de la série, regrouper le poids probabiliste et la puissance de $t$ avant d'utiliser $f$.

#### Solution

Le terme constant est $\mathbb P(T=0)$, qui n'est pas encore connu. Les indices strictement positifs s'écrivent $2n+2$ dès qu'ils ont une probabilité non nulle. Par conséquent,

$$\begin{aligned}
G_T(t)-\mathbb P(T=0)
 &=2\sum_{n=0}^\infty C_n (at^2)^{n+1}\\
 &=2at^2 f(at^2).
\end{aligned}$$

En effet, $a=1/4-(p-1/2)^2$ et donc $at^2\in[0,1/4]$ si $|t|\le1$. On peut utiliser la définition de $g$ même aux bornes :

$$\boxed{G_T(t)=\mathbb P(T=0)+g(at^2)\qquad(-1\le t\le1)}$$

### Q11
> [!INDICATION]
> Si la marche est biaisée, où se trouve $a$ par rapport à la borne droite de $I$ ? En déduire si $t=1$ est un point intérieur pour la série entière de $G_T$.

#### Solution

Pour $p\ne1/2$, on a $a<1/4$. Par Q9, $\sum C_nx^n$ converge absolument pour $|x|\le1/4$. La série entière en $t$ obtenue en Q10 est donc absolument convergente dès que $a|t|^2\le1/4$. Cela inclut un intervalle ouvert de rayon $1/(2\sqrt a)$ **strictement supérieur à $1$**.

Rappelons qu'une série entière se dérive terme à terme à l'intérieur de son intervalle de convergence. Sa série dérivée converge donc ici en $t=1$. On obtient

$$G_T'(1)=\sum_{k\ge1}k\mathbb P(T=k)<+\infty.$$

Le membre de droite est la série qui définit l'espérance d'une variable à valeurs dans $\mathbb N$. **$T$ est donc intégrable.**

> [!PIEGE]
> La seule convergence de $G_T(1)$ ne permet pas de conclure : pour toute loi de probabilité, cette somme vaut $1$. C'est la convergence de la série **dérivée** qui importe.

### Q12
> [!INDICATION]
> Reconnaître dans Q7 les coefficients d'un produit de Cauchy. Comment compenser le décalage d'un rang entre $C_n$ et $C_{n+1}$ ?

#### Solution

À $t\in I$ fixé, on peut multiplier les séries absolument convergentes. En tenant compte du terme constant $C_0=1$, le calcul donne

$$\begin{aligned}
t f(t)^2
 &=\sum_{n=0}^{\infty}\left(\sum_{r=0}^{n} C_rC_{n-r}\right)t^{n+1}\\
 &=\sum_{n=0}^{\infty}C_{n+1}t^{n+1}\\
 &=f(t)-1.
\end{aligned}$$

Il reste à produire le carré de $g(t)$ : on multiplie l'identité par $4t$. Le membre de gauche devient $(2tf(t))^2$, celui de droite devient $4tf(t)-4t$. D'où

$$\boxed{g(t)^2=2g(t)-4t\qquad(t\in I)}$$

On n'a divisé ni par $t$ ni par une quantité susceptible de s'annuler aux bornes : l'identité est valable sur tout l'intervalle demandé.

### Q13
> [!INDICATION]
> Compléter le carré. En quel point le choix d'un signe devient-il indifférent ?

#### Solution

La relation de Q12 équivaut à

$$(g(t)-1)^2=1-4t.$$

Le membre de droite est positif ou nul sur $I$. Pour chaque $t<1/4$, $g(t)-1$ vaut donc, au signe près, $\sqrt{1-4t}$. On définit $\varepsilon(t)$ comme le signe de cette différence. En $1/4$, la différence est nulle ; on pose par exemple $\varepsilon(1/4)=-1$. Ainsi $\varepsilon$ est définie sur tout $I$, à valeurs dans $\{-1,1\}$, et

$$\boxed{g(t)=1+\varepsilon(t)\sqrt{1-4t}}$$

Cette résolution est pour l'instant **ponctuelle** : il reste à vérifier que la branche choisie ne change pas avec $t$.

### Q14
> [!INDICATION]
> Là où la racine carrée ne s'annule pas, exprimer le signe par un quotient. Utiliser ensuite une valeur de $g$ connue sans calcul de série.

#### Solution

Sur l'intervalle $J=[-1/4,1/4[$, le dénominateur de

$$\varepsilon(t)=\frac{g(t)-1}{\sqrt{1-4t}}$$

ne s'annule pas. Le numérateur est continu, car $f$ est continue d'après Q9. Le quotient est donc continu sur $J$. S'il y prenait les deux valeurs $-1$ et $1$, il prendrait aussi la valeur $0$ par le théorème des valeurs intermédiaires, ce qui est exclu. Ainsi $\varepsilon$ est constante sur $J$.

Or $g(0)=0$ par sa définition, donc $\varepsilon(0)=-1$. En $1/4$, on sait déjà que $g(1/4)=1$, quelle que soit la valeur attribuée au signe. Finalement,

$$\boxed{g(t)=1-\sqrt{1-4t}\qquad(-1/4\le t\le1/4)}$$

### Q15
> [!INDICATION]
> En quel point la série génératrice somme-t-elle toutes les probabilités de la loi ? Interpréter soigneusement son terme constant.

#### Solution

Par définition, $G_T(1)=1$, et le terme constant compte précisément l'absence de retour. La formule de Q10 donne donc

$$\begin{aligned}
\mathbb P(T\ne0)
 &=g(a)\\
 &=1-\sqrt{1-4p(1-p)}\\
 &=1-|2p-1|.
\end{aligned}$$

Si $p=1/2$, cette probabilité vaut $1$ : **la marche symétrique revient à l'origine presque sûrement**. Si $p\ne1/2$, il reste au contraire une probabilité $|2p-1|$ de ne jamais y revenir.

> [!METHODE]
> On peut maintenant préciser Q8 : pour la marche symétrique, les probabilités des retours strictement positifs somment à $1$, donc $\sum_{n\ge0}C_n/4^n=2$. L'ordre des arguments évite de supposer le retour presque sûr pour le démontrer ensuite.

### Q16
> [!INDICATION]
> Étudier $G_T$ près de $1$ dans le cas symétrique. Si l'espérance était finie, quelle majoration obtiendrait-on à partir de $1-t^k=(1-t)(1+\cdots+t^{k-1})$ ?

#### Solution

Pour $p=1/2$, le terme constant est nul et $G_T(t)=1-\sqrt{1-t^2}$. Pour $0<t<1$, on peut écrire

$$\begin{aligned}
\frac{1-G_T(t)}{1-t}
 &=\sum_{k\ge1}\mathbb P(T=k)\frac{1-t^k}{1-t}\\
 &\le\sum_{k\ge1}k\mathbb P(T=k).
\end{aligned}$$

En effet, la somme géométrique qui apparaît dans le quotient comporte $k$ termes, tous inférieurs ou égaux à $1$. Mais l'expression explicite de la génératrice donne

$$\frac{1-G_T(t)}{1-t}=\sqrt{\frac{1+t}{1-t}},$$

qui tend vers $+\infty$ lorsque $t$ tend vers $1$ à gauche. Le majorant ne peut donc être fini : **le premier retour a lieu presque sûrement, mais son temps n'a pas d'espérance finie**.

### I.C – Expression des nombres de Catalan et équivalent

### Q17
> [!INDICATION]
> Partir du développement de $(1+x)^\alpha$ à l'origine. Pour obtenir un coefficient binomial à indices entiers, séparer les facteurs pairs et impairs de $(2n)!$.

#### Solution

Le développement du binôme réel s'applique pour $|x|<1$. Avec $\alpha=1/2$, le terme constant vaut $1$ et le coefficient $a_n$ de $x^{n+1}$ est

$$a_n=\frac{(1/2)(1/2-1)\cdots(1/2-n)}{(n+1)!}.$$

Les $n$ facteurs suivant le premier sont négatifs. Après extraction de leur signe et de tous les dénominateurs $2$, il reste au numérateur le produit des entiers impairs de $1$ à $2n-1$. Les facteurs pairs de $(2n)!$ ont pour produit $2^n n!$. Il en résulte

$$\begin{aligned}
a_n
 &=\frac{(-1)^n(2n)!}{2^{2n+1}n!(n+1)!}\\
 &=\boxed{\frac{(-1)^n}{2\,4^n(n+1)}\binom{2n}{n}}.
\end{aligned}$$

La formule inclut $a_0=1/2$, le coefficient de $x$ et non le terme constant.

### Q18
> [!INDICATION]
> Écrire $g$ de deux façons au voisinage de zéro. Comparer les coefficients d'un même degré, en tenant compte du facteur $t$ dans la définition de $g$.

#### Solution

Les deux développements à comparer sont ceux de $2tf(t)$ et de $1-\sqrt{1-4t}$. Dans le second, on utilise Q17 avec $x=-4t$ ; c'est permis sur l'intervalle ouvert $|t|<1/4$. L'égalité des fonctions donne

$$2\sum_{n=0}^\infty C_nt^{n+1}=-\sum_{n=0}^\infty a_n(-4)^{n+1}t^{n+1}.$$

Par unicité du développement en série entière, $2C_n=-a_n(-4)^{n+1}$. Le signe compense celui de $a_n$, et les puissances de $4$ se simplifient. On trouve

$$\boxed{C_n=\frac{1}{n+1}\binom{2n}{n}}$$

On vérifie notamment $C_3=\binom63/4=5$, comme sur les tracés de Q3.

### Q19
> [!INDICATION]
> Appliquer Stirling séparément à la factorielle du numérateur et à celles du dénominateur. Conserver les facteurs en racine carrée.

#### Solution

Lorsque $n$ tend vers $+\infty$, l'équivalent de Stirling est

$$n!\sim\sqrt{2\pi n}\left(\frac ne\right)^n.$$

Dans le coefficient binomial central, cela donne

$$\begin{aligned}
\binom{2n}{n}
 &\sim\frac{\sqrt{4\pi n}\,(2n/e)^{2n}}{2\pi n\,(n/e)^{2n}}\\
 &=\frac{4^n}{\sqrt{\pi n}}.
\end{aligned}$$

Il faut encore diviser par $n+1$, équivalent à $n$. Ainsi

$$\boxed{C_n\sim\frac{4^n}{\sqrt{\pi}\,n^{3/2}}}$$

### Q20
> [!INDICATION]
> Pour tester l'espérance, de quelle série faut-il prendre le terme général : celle des probabilités, ou celle des probabilités pondérées par le temps ?

#### Solution

La valeur $T=0$ ne contribue pas à l'espérance. La convergence à étudier est celle de la série de terme $b_n=(2n+2)\mathbb P(T=2n+2)$. Par Q6 puis Q19,

$$\begin{aligned}
b_n
 &=4(n+1)a^{n+1}C_n\\
 &\sim\frac{4a}{\sqrt{\pi}}\,\frac{(4a)^n}{\sqrt n}.
\end{aligned}$$

- **Marche biaisée.** Le facteur $4a$ est strictement inférieur à $1$. À partir d'un certain rang, $b_n$ est majoré par une constante fois $(4a)^n$. La série converge.
- **Marche symétrique.** Le facteur géométrique disparaît : $b_n\sim1/\sqrt{\pi n}$. Par comparaison de séries à termes positifs, la série diverge.

On retrouve les deux conclusions. Dans le cas biaisé, la convention $T=0$ lors d'un non-retour est essentielle pour parler d'une espérance finie.

> [!METHODE]
> Complément : en cas de biais, Q11 autorise aussi le calcul de $G_T'(1)$. En dérivant l'expression des Q10 et Q14, on obtient $\mathbb E(T)=4a/|2p-1|$. C'est une moyenne pour la variable de l'énoncé, **pas** une moyenne conditionnelle sachant qu'il y a retour.

## Partie II — Calcul d'un déterminant à l'aide d'un système orthogonal

Le produit scalaire est ici quelconque. L'idée est de remplacer les monômes par des polynômes orthogonaux sans modifier le déterminant de Gram. Les deux conditions sur les polynômes jouent des rôles distincts : l'orthogonalité annule des produits scalaires ; le coefficient dominant égal à $1$ contrôle le déterminant de la matrice de passage.

### II.A – Définition et propriétés d'un système orthogonal

### Q21
> [!INDICATION]
> Regarder le terme de plus haut degré dans une éventuelle relation linéaire, puis compter les vecteurs.

#### Solution

Supposons qu'une relation linéaire non triviale lie $V_0,\ldots,V_n$. Si $j$ est le plus grand indice dont le coefficient est non nul, le terme de degré $j$ provenant de $V_j$ ne peut être compensé par les polynômes précédents. C'est impossible dans le polynôme nul : la famille est libre.

La dimension de $\mathbb R_n[X]$ étant $n+1$, cette famille libre de $n+1$ éléments en est une base. Elle est orthogonale par définition du système. On a bien **une base orthogonale**, sans que ses éléments soient nécessairement de norme $1$.

### Q22
> [!INDICATION]
> Dans quelle base peut-on développer $P$ sans utiliser le vecteur $V_n$ ?

#### Solution

Si $n\ge1$, la condition sur le degré impose $P\in\mathbb R_{n-1}[X]$. La question précédente au rang $n-1$ donne donc des scalaires $\lambda_j$ tels que $P=\sum_{j=0}^{n-1}\lambda_j V_j$. Alors

$$(V_n\mid P)=\sum_{j=0}^{n-1}\lambda_j(V_n\mid V_j)=0.$$

Pour $n=0$, le seul cas possible est $P=0$, et le produit scalaire est encore nul. Ainsi $V_n$ est orthogonal **à tout l'espace des polynômes de degré inférieur**, et pas seulement aux polynômes du système qui le précèdent.

### Q23
> [!INDICATION]
> Que devient le terme dominant lorsqu'on soustrait les deux candidats de degré $n$ ? Appliquer Q22 deux fois à leur différence.

#### Solution

Posons $R=V_n-W_n$. Puisque les deux polynômes sont unitaires, le coefficient de $X^n$ dans $R$ est $0$. Si $R$ n'est pas déjà nul, son degré est donc strictement inférieur à $n$. On peut appliquer Q22 d'une part au système $(V_j)$, d'autre part au système $(W_j)$, pour obtenir

$$\begin{aligned}
\|R\|^2
 &=(V_n\mid R)-(W_n\mid R)\\
 &=0.
\end{aligned}$$

La positivité définie impose $R=0$. Ainsi **les deux systèmes coïncident à tout rang**.

> [!METHODE]
> Pour identifier deux polynômes unitaires de degré $n$, il suffit souvent de montrer qu'ils sont tous deux orthogonaux à $\mathbb R_{n-1}[X]$. Leur différence appartient alors à l'espace auquel elle est orthogonale. On retrouvera cette caractérisation à la dernière question.

### II.B – Expression de $\det G_n$ à l'aide de la suite $(V_n)_{n\in\mathbb N}$

### Q24
> [!INDICATION]
> Écrire la colonne qui représente $V_{j-1}$. Jusqu'à quelle ligne peut-elle contenir un coefficient non nul ?

#### Solution

Les colonnes de $Q_n$ sont les coordonnées des nouveaux vecteurs dans la base des monômes. Par exemple, si $V_1=X+b$ et $V_2=X^2+cX+d$, la matrice au rang $2$ est

$$Q_2=\begin{pmatrix}1&b&d\\0&1&c\\0&0&1\end{pmatrix}.$$

En général, $q_{i,j}$ est le coefficient de $X^{i-1}$ dans $V_{j-1}$. Il est nul dès que $i>j$, car le degré du polynôme est dépassé. Pour $i=j$, c'est le coefficient dominant, égal à $1$. La matrice est donc **triangulaire supérieure**, et le produit de ses termes diagonaux donne

$$\boxed{\det Q_n=1}$$

### Q25
> [!INDICATION]
> Pour calculer le produit scalaire de deux polynômes du système, développer chacun dans la base des monômes. Repérer les deux colonnes qui interviennent.

#### Solution

La colonne $i$ contient les coefficients de $V_{i-1}$ ; de même pour la colonne $j$ et $V_{j-1}$. Par bilinéarité, leur produit scalaire s'écrit

$$\begin{aligned}
(V_{i-1}\mid V_{j-1})
 &=\sum_{r=1}^{n+1}\sum_{s=1}^{n+1}q_{r,i}(X^{r-1}\mid X^{s-1})q_{s,j}\\
 &=(Q_n^\top G_nQ_n)_{ij}.
\end{aligned}$$

Le membre de gauche est l'entrée $(i,j)$ de $G'_n$. L'égalité de toutes les entrées fournit

$$\boxed{G'_n=Q_n^\top G_nQ_n}$$

> [!PIEGE]
> Ce n'est pas la formule de changement de base d'un endomorphisme. Le produit scalaire fait intervenir **deux** vecteurs de coordonnées : le premier fournit une colonne transposée, d'où $Q_n^\top$ et non $Q_n^{-1}$.

### Q26
> [!INDICATION]
> Prendre les déterminants dans la relation précédente. Quelle information supplémentaire apporte l'orthogonalité dans la nouvelle base ?

#### Solution

La multiplicativité du déterminant donne $\det G'_n=(\det Q_n)^2\det G_n$. Le facteur provenant du changement de base vaut $1$ par Q24. Dans $G'_n$, tous les coefficients hors diagonale sont nuls et le coefficient diagonal d'indice $i+1$ vaut $(V_i\mid V_i)$. On conclut que

$$\boxed{\det G_n=\prod_{i=0}^n\|V_i\|^2}$$

Le carré de la norme est important : un polynôme **unitaire** a son coefficient dominant égal à $1$, ce qui ne donne en général aucune valeur particulière à sa norme.

## Partie III — Déterminant de Hankel des nombres de Catalan

Le produit scalaire est désormais donné par une intégrale. Avant toute identification de déterminants, on va vérifier deux faits : les $U_n$ ont norme $1$ et les produits scalaires des monômes se calculent à l'aide des $C_n$.

### III.A – Produit scalaire

### Q27
> [!INDICATION]
> Localiser l'unique borne où le facteur de poids peut devenir non borné. Les facteurs polynomiaux ont-ils un effet sur l'intégrabilité en cette borne ?

#### Solution

Sur le segment $[0,1]$, la fonction $x\mapsto P(4x)Q(4x)$ est continue et sa valeur absolue admet un maximum $M$. Comme $\sqrt{1-x}\le1$, il vient pour $0<x\le1$ :

$$\left|P(4x)Q(4x)\frac{\sqrt{1-x}}{\sqrt{x}}\right|\le\frac{M}{\sqrt{x}}.$$

Or $\int_0^1 x^{-1/2}\,\mathrm dx=2$. Le majorant est donc intégrable ; la fonction étudiée, continue sur $]0,1]$, est **absolument intégrable** sur cet intervalle. Aucune condition telle que $P(0)=0$ n'est nécessaire.

### Q28
> [!INDICATION]
> Pour la propriété « définie positive », supposer l'intégrale du carré nulle. Sur quel intervalle ouvert le poids est-il strictement positif ?

#### Solution

La question 27 garantit d'abord que $(P\mid Q)$ est un nombre réel pour tous $P,Q$. L'échange de $P$ et $Q$ ne modifie pas l'intégrande : la forme est symétrique. La distributivité du produit et la linéarité de l'intégrale donnent la bilinéarité.

Pour $P=Q$, on intègre le carré $P(4x)^2$ contre un poids positif : $(P\mid P)\ge0$. Si cette quantité est nulle et que $P(4x_0)\ne0$ en un point $x_0\in]0,1[$, l'intégrande est strictement positif en ce point. Par continuité, il est minoré par une constante strictement positive sur un petit segment autour de $x_0$, ce qui rendrait l'intégrale strictement positive. Ainsi $P(4x)=0$ pour tout $x\in]0,1[$. Un polynôme qui s'annule sur $]0,4[$ est nul.

La forme est donc **un produit scalaire sur $\mathbb R[X]$**. Le fait que le poids s'annule en $1$ ne gêne pas la preuve.

### III.B – Système orthogonal

### Q29
> [!INDICATION]
> Faire deux usages de la récurrence : d'abord ne conserver que le terme dominant, puis ne conserver que le terme constant.

#### Solution

$U_0=1$ et $U_1=X-1$ satisfont les conditions de degré et de coefficient dominant. Supposons-les vraies pour $U_n$ et $U_{n+1}$. Le produit par $X-2$ fait apparaître dans $(X-2)U_{n+1}$ le terme $X^{n+2}$ avec coefficient $1$. Le polynôme soustrait, $U_n$, est de degré $n$ et ne change donc pas ce terme. La récurrence à deux rangs établit que **$U_n$ est unitaire de degré $n$**.

Évaluons maintenant la relation en $0$. Pour $u_n=U_n(0)$, elle devient

$$u_{n+2}=-2u_{n+1}-u_n.$$

Les premières valeurs sont $1$ et $-1$. En substituant $u_n=(-1)^n$ dans le membre de droite, on trouve $(-1)^{n+2}$. L'initialisation et la récurrence déterminent toute la suite, d'où

$$\boxed{U_n(0)=(-1)^n}$$

### Q30
> [!INDICATION]
> Après la substitution $X=4\cos^2\theta$, simplifier le coefficient $X-2$. Chercher dans les formules d'addition une récurrence portant sur trois sinus successifs d'angles impairs.

#### Solution

Fixons $\theta$ et posons $v_n=U_n(4\cos^2\theta)\sin\theta$. La relation $4\cos^2\theta-2=2\cos(2\theta)$ transforme la récurrence polynomiale en

$$v_{n+2}=2\cos(2\theta)v_{n+1}-v_n.$$

Pour $w_n=\sin((2n+1)\theta)$, l'addition des sinus d'angles $(2n+3)\theta+2\theta$ et $(2n+3)\theta-2\theta$ donne précisément $w_{n+2}+w_n=2\cos(2\theta)w_{n+1}$.

Il reste à comparer deux valeurs initiales, et non une seule. On a $v_0=\sin\theta$. Puis

$$\begin{aligned}
v_1
 &=(4\cos^2\theta-1)\sin\theta\\
 &=3\sin\theta-4\sin^3\theta\\
 &=\sin(3\theta).
\end{aligned}$$

Les deux suites coïncident, d'où

$$\boxed{U_n(4\cos^2\theta)\sin\theta=\sin((2n+1)\theta)}$$

La preuve n'a pas divisé par $\sin\theta$ ; elle inclut donc les multiples de $\pi$.

### Q31
> [!INDICATION]
> Linéariser le produit de sinus. Parmi les fréquences obtenues, laquelle peut être nulle ?

#### Solution

La formule produit-somme donne

$$2\sin((2m+1)\theta)\sin((2n+1)\theta)
=\cos(2(m-n)\theta)-\cos(2(m+n+1)\theta).$$

Pour $k$ entier non nul, la primitive de $\cos(2k\theta)$ qui s'annule en $0$ vaut $\sin(2k\theta)/(2k)$ ; elle s'annule aussi en $\pi/2$. Le second cosinus ne contribue donc jamais à l'intégrale. Le premier ne contribue que si $m=n$, auquel cas il est constant égal à $1$.

Compte tenu du facteur $2$ à gauche, le résultat est **nul pour $m\ne n$ et égal à $\pi/4$ pour $m=n$**. En notant $\delta_{mn}$ l'indicatrice de l'égalité des indices, cela s'écrit

$$\int_0^{\pi/2}\sin((2m+1)\theta)\sin((2n+1)\theta)\,\mathrm d\theta=\frac{\pi}{4}\delta_{mn}.$$

### Q32
> [!INDICATION]
> Dans le changement de variable suggéré, combiner le poids et la différentielle avant de transformer les polynômes.

> [!INDICATION]
> Répartir la puissance de sinus obtenue entre les deux facteurs polynomiaux pour pouvoir appliquer Q30 à chacun.

#### Solution

On pose $x=\cos^2\theta$ sur $0<\theta<\pi/2$. Alors $\sqrt{1-x}/\sqrt{x}=\sin\theta/\cos\theta$ et $\mathrm dx=-2\cos\theta\sin\theta\,\mathrm d\theta$. Quand $x$ croît de $0$ à $1$, $\theta$ décroît de $\pi/2$ à $0$. Le signe moins disparaît en remettant les bornes dans l'ordre croissant. Ce changement de variable dans l'intégrale convergente donne

$$(U_m\mid U_n)=\frac4\pi\int_0^{\pi/2}
 U_m(4\cos^2\theta)U_n(4\cos^2\theta)\sin^2\theta\,\mathrm d\theta.$$

On associe un $\sin\theta$ à chaque polynôme. Grâce à Q30 puis Q31,

$$\begin{aligned}
(U_m\mid U_n)
 &=\frac4\pi\int_0^{\pi/2}\sin((2m+1)\theta)\sin((2n+1)\theta)\,\mathrm d\theta\\
 &=\delta_{mn}.
\end{aligned}$$

Pour $m\ne n$, c'est l'orthogonalité ; pour $m=n$, c'est $\|U_n\|^2=1$. La condition supplémentaire de la définition du système, à savoir être unitaire de degré $n$, a été vérifiée en Q29. **Les $U_n$ constituent donc le système orthogonal demandé et sont tous de norme $1$.**

### III.C – Application

### Q33
> [!INDICATION]
> Écrire les deux moments avec le même facteur devant l'intégrale. Quel facteur reste-t-il à l'intérieur après la soustraction ?

> [!INDICATION]
> Pour l'intégration par parties, chercher à augmenter de $1$ la puissance de $x$ et à diminuer de $1$ celle de $1-x$.

#### Solution

Dans le moment $(X^n\mid1)$, le monôme s'évalue en $4x$ et fournit donc un facteur $4^n$. En posant $K_n=2\,4^n/\pi$, on obtient

$$\mu_n=K_n\int_0^1 x^{n-1/2}(1-x)^{1/2}\,\mathrm dx.$$

Comme $4K_{n-1}=K_n$, la différence demandée a pour intégrande commun $x^{n-3/2}(1-x)^{1/2}$ multiplié par $1-x$. Ainsi, pour $n\ge1$,

$$4\mu_{n-1}-\mu_n=K_n\int_0^1 x^{n-3/2}(1-x)^{3/2}\,\mathrm dx.$$

On primitive le facteur en $x$ en $x^{n-1/2}/(n-1/2)$. La dérivée de $(1-x)^{3/2}$ vaut $-\tfrac32(1-x)^{1/2}$. Le produit de bord s'annule en $1$ et tend vers $0$ en $0$ car $n-1/2>0$. On peut faire le calcul sur $[\eta,1]$ puis faire tendre $\eta$ vers $0$, y compris pour $n=1$. Il vient

$$\begin{aligned}
4\mu_{n-1}-\mu_n
 &=K_n\frac{3/2}{n-1/2}\int_0^1 x^{n-1/2}(1-x)^{1/2}\,\mathrm dx\\
 &=\boxed{\frac{3}{2n-1}\mu_n}.
\end{aligned}$$

### Q34
> [!INDICATION]
> Comparer les rapports de deux termes consécutifs. Pour l'initialisation, la norme d'un des polynômes $U_n$ évite de calculer une nouvelle intégrale.

#### Solution

En ramenant les termes en $\mu_n$ du même côté dans Q33, on trouve

$$\mu_n=\frac{2(2n-1)}{n+1}\mu_{n-1}.$$

Calculons le rapport analogue pour les nombres de Catalan à l'aide de Q18 :

$$\begin{aligned}
\frac{C_n}{C_{n-1}}
 &=\frac{n}{n+1}\frac{\binom{2n}{n}}{\binom{2n-2}{n-1}}\\
 &=\frac{n}{n+1}\frac{(2n)(2n-1)}{n^2}\\
 &=\frac{2(2n-1)}{n+1}.
\end{aligned}$$

Les récurrences sont identiques. Comme $U_0=1$ est de norme $1$, $\mu_0=(1\mid1)=1$, qui est aussi $C_0$. On en déduit

$$\boxed{\mu_n=C_n\qquad(n\ge0)}$$

### Q35
> [!INDICATION]
> Comparer, coefficient par coefficient, la matrice de Hankel proposée et la matrice de Gram des monômes. Pourquoi leurs indices ne font-ils intervenir que la somme des degrés ?

#### Solution

Pour le produit scalaire intégral, le produit des valeurs des deux monômes est $(4x)^i(4x)^j=(4x)^{i+j}$. On a donc

$$\begin{aligned}
(X^i\mid X^j)
 &=(X^{i+j}\mid1)\\
 &=C_{i+j}.
\end{aligned}$$

En prenant les degrés de $0$ à $n$, la matrice de ces produits scalaires est exactement la matrice dont $H_n$ est le déterminant. Dans la notation de la partie II, $H_n=\det G_n$. Le système des polynômes $U_i$ permet d'appliquer Q26 ; grâce à Q32, chaque facteur du produit des normes carrées vaut $1$. D'où

$$\boxed{H_n=1\qquad(n\ge0)}$$

> [!PIEGE]
> L'égalité $(X^i\mid X^j)=(X^{i+j}\mid1)$ ne découle pas des seuls axiomes d'un produit scalaire. Elle résulte ici de la forme de l'intégrande ; c'est ce qui fait de la matrice de Gram une matrice de Hankel.

### III.D – Un autre déterminant de Hankel

### Q36
> [!INDICATION]
> Toute la dépendance en $X$ se trouve sur une seule ligne. Développer le déterminant selon cette ligne, sans chercher à calculer les cofacteurs.

> [!INDICATION]
> Après le produit scalaire avec $X^k$, relire la somme obtenue comme le développement d'un autre déterminant selon sa dernière ligne.

#### Solution

Notons $b_0,\ldots,b_n$ les cofacteurs successifs de la dernière ligne, **signes compris**. Puisque cette ligne disparaît dans le calcul de ses cofacteurs, les $b_j$ sont des réels indépendants de $X$. Le développement s'écrit

$$D_n(X)=\sum_{j=0}^n b_jX^j.$$

En prenant le produit scalaire avec $X^k$ et en utilisant le calcul des produits de monômes de Q35, on obtient

$$(D_n\mid X^k)=\sum_{j=0}^n b_j C_{k+j}.$$

La somme de droite correspond aux **mêmes cofacteurs**, mais associés à la dernière ligne $(C_k,C_{k+1},\ldots,C_{k+n})$. Or les $n$ premières lignes de $D_n$ commencent respectivement par $C_0,C_1,\ldots,C_{n-1}$ et leurs indices croissent de $1$ en allant vers la droite. Pour $k<n$, la dernière ligne modifiée est une copie de la ligne numéro $k+1$. L'alternance du déterminant donne

$$\boxed{(D_n\mid X^k)=0\qquad(0\le k<n)}$$

### Q37
> [!INDICATION]
> Quelle est la contribution de la dernière colonne au coefficient dominant du polynôme ? Utiliser ensuite la caractérisation d'un système orthogonal unitaire.

> [!INDICATION]
> Pour faire apparaître le déterminant décalé, choisir la valeur de $X$ qui élimine le plus de termes sur la dernière ligne. Contrôler le signe du cofacteur restant.

#### Solution

**Identification de $D_n$.** Pour $n\ge1$, le coefficient de $X^n$ est le cofacteur de la case inférieure droite. Son signe est positif et le mineur est formé des moments $C_{i+j}$ pour $0\le i,j\le n-1$. Il vaut donc $H_{n-1}=1$. Ainsi $D_n$ est de degré $n$ et unitaire. Au rang zéro, le déterminant se réduit à $D_0=1$.

La question 36 assure que $D_n$ est orthogonal aux monômes de degrés $0$ à $n-1$, donc à toutes leurs combinaisons linéaires. En particulier, $(D_n\mid D_j)=0$ pour $j<n$. La suite $(D_n)$ est un système orthogonal pour le même produit scalaire que $(U_n)$. L'unicité de Q23 donne

$$\boxed{D_n=U_n\qquad(n\ge0)}$$

**Calcul de $H'_n$.** Revenons au déterminant définissant $D_n$, cette fois en $X=0$ et pour $n\ge1$. La dernière ligne devient $(1,0,\ldots,0)$. Développer sur cette ligne revient à supprimer la ligne $n+1$ et la colonne $1$. La matrice qui reste est de taille $n$ ; son premier coefficient est $C_1$ et son dernier $C_{2n-1}$. Plus précisément, ses coefficients sont $C_{i+j+1}$ pour $0\le i,j<n$ : son déterminant est bien $H'_n$. Avec le signe du cofacteur, cela donne

$$D_n(0)=(-1)^{(n+1)+1} H'_n.$$

D'autre part, $D_n(0)=U_n(0)=(-1)^n$ par Q29. Les signes se compensent et

$$\boxed{H'_n=1\qquad(n\ge1)}$$

Un contrôle en petite taille permet de distinguer les indices : $H_1$ est un déterminant de taille $2$, tandis que $H'_1$ est le déterminant de taille $1$ réduit à $C_1$.

## Bilan

- **Compter un premier retour.** Une contrainte sur le passé d'une trajectoire ne se traduit pas par la seule position finale. Ici, retirer les deux pas extrêmes transforme la condition de premier retour en une condition de non-négativité.
- **Passer d'une récurrence à une fonction.** Une convolution appelle un produit de Cauchy. La convergence absolue justifie le produit ; la continuité et une valeur initiale permettent ensuite de choisir une branche dans une équation algébrique.
- **Tester une espérance.** Il faut pondérer les probabilités par la valeur de la variable. La distinction entre les séries en $n^{-3/2}$ et en $n^{-1/2}$ explique pourquoi la marche symétrique revient presque sûrement sans avoir de temps moyen de retour fini.
- **Calculer un déterminant de moments.** Reconnaître une matrice de Gram dispense de manipuler ses lignes une à une. Une base orthogonale donne un produit de normes, et l'unitarité des polynômes évite tout facteur de changement de base.
- **Exploiter une ligne polynomiale.** Dans $D_n$, le terme dominant, les produits scalaires contre des monômes et la valeur en zéro s'obtiennent par le même développement selon la dernière ligne. Chacune de ces trois lectures répond à une question différente : degré, orthogonalité, puis déterminant décalé.
