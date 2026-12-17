# Centrale-Supélec PSI — Maths 2 2020 · Corrigé guidé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | GPT-6.2 Astra | max · vitesse non renseignée | non renseignée | — |

## Présentation du sujet

Le problème part d'une équation simple à écrire, $te^t=x$, mais dont la réponse dépend de l'intervalle où l'on cherche $t$. Les fonctions $W$ et $V$ servent à nommer les deux réponses possibles. Aucune connaissance préalable des fonctions de Lambert n'est nécessaire.

- **I — Fonctions de Lambert (Q1–Q11).** Étudier les variations, construire les fonctions réciproques, puis lire sur la courbe une équation ou une inéquation. Le dessin de Q5 et les intervalles de Q10 serviront en probabilités.
- **II — Probabilités (Q12–Q20).** Dans une tombola puis dans une transmission de bits, on compare une borne suffisante de Markov au seuil exact. Les outils sont les lois de Poisson et binomiale, le conditionnement et le passage à l'événement complémentaire.
- **III — Développement en série entière (Q21–Q34).** Une base de polynômes permet de calculer une somme qui interviendra dans un produit de Cauchy. Une équation différentielle identifie ensuite la somme de la série. Q30 est la question de calcul la plus délicate.
- **IV — Approximation de $W$ (Q35–Q39).** On contrôle l'erreur d'une itération par une majoration de dérivée. La difficulté finale est d'obtenir une borne uniforme même là où le facteur de contraction approche $1$.

**Gestion des 4 heures.** Une répartition possible est de consacrer 45 minutes à I, 50 à II, 90 à III, 35 à IV et 20 à la relecture. La calculatrice est autorisée, mais les seuils demandés sont littéraux. Les questions de lois usuelles, de degrés de polynômes et de rayon de convergence sont accessibles indépendamment des calculs qui les suivent. Si Q30 bloque, son identité permet néanmoins de chercher Q31–Q34 ; la partie IV ne dépend pas de III.

## Partie I — Fonctions de Lambert

On note $c=-e^{-1}$. **Rappel de cours :** pour construire une réciproque sur un intervalle, établir la continuité, la stricte monotonie et l'image exacte. Pour dériver cette réciproque en un point, c'est la dérivée de la fonction initiale **en l'antécédent** qu'il faut examiner.

### Q1
> [!INDICATION]
> Dériver le produit, puis distinguer une dérivée nulle au bord d'une dérivée nulle sur tout un sous-intervalle.

#### Solution

Pour $f(t)=te^t$, la règle du produit donne $f'(t)=(1+t)e^t$. Sur $]-1,+\infty[$ les deux facteurs sont positifs. La fonction est donc strictement croissante sur $[-1,+\infty[$, bien que sa dérivée s'annule en $-1$.

Le bord gauche a pour image $f(-1)=-e^{-1}$. À droite, $te^t$ tend vers $+\infty$. Par continuité, toute valeur comprise entre ces bornes est atteinte ; par stricte croissance, elle ne l'est qu'une fois. Ainsi **la restriction est bijective de $[-1,+\infty[$ sur $[c,+\infty[$**.

### Q2
> [!INDICATION]
> Examiner séparément la continuité sur l'intervalle image et le théorème de régularité de l'inverse sur son intérieur.

#### Solution

Le théorème de la bijection monotone assure que la réciproque $W$ est continue sur toute l'image $[c,+\infty[$, y compris à droite de la borne $c$ au sens de la continuité en cette borne.

Si $x>c$, alors $W(x)>-1$ par stricte croissance. En cet antécédent, $f'$ ne s'annule pas. Comme $f$ est $\mathcal C^\infty$, le théorème de la fonction réciproque en une variable donne **$W\in\mathcal C^\infty(]c,+\infty[)$**. Sa dérivée est

$$\begin{aligned}
W'(x)&=\frac1{f'(W(x))}\\
&=\frac{e^{-W(x)}}{1+W(x)}.
\end{aligned}$$

> [!PIEGE]
> La continuité au bord ne requiert pas que $f'(-1)$ soit non nulle. La formule de la dérivée, elle, ne s'applique pas en $x=c$.

### Q3
> [!INDICATION]
> Chercher l'antécédent de $0$ avant d'utiliser la formule de dérivation.

#### Solution

Une exponentielle n'étant jamais nulle, $te^t=0$ équivaut à $t=0$. Cet antécédent appartient bien à la branche de Q1. Ainsi $W(0)=0$. En ce point $f'(0)=1$, d'où

$$\boxed{W(0)=0,\qquad W'(0)=1}$$

### Q4
> [!INDICATION]
> Au voisinage de $0$, utiliser les données d'ordre un. À l'infini, prendre $t=W(x)$ comme nouvelle variable.

> [!INDICATION]
> Pour comparer $t$ à une fonction élémentaire de $x$, prendre le logarithme de l'identité qui relie $x$ à $t$.

#### Solution

Au voisinage de $0$, la dérivabilité donne $W(x)=W(0)+xW'(0)+o(x)$. Q3 fournit donc **$W(x)\sim x$**, des deux côtés de $0$.

Quand $x\to+\infty$, son antécédent $t=W(x)$ tend aussi vers $+\infty$, puisque $f$ croît de $-e^{-1}$ à $+\infty$ sur la branche considérée. On peut prendre le logarithme de $x=te^t$ pour $t>0$. Alors

$$\frac{\ln x}{t}=1+\frac{\ln t}{t}\longrightarrow 1.$$

On obtient **$W(x)\sim\ln x$ à l'infini**. La présence du facteur $t$ dans $te^t$ se traduit par un terme $\ln t$ négligeable devant $t$, et non par un terme nul.

### Q5
> [!INDICATION]
> Placer d'abord le minimum, l'origine et un point d'abscisse positive facile à calculer sur la courbe de $f$.

> [!INDICATION]
> La construction de la courbe réciproque échange les coordonnées. Déterminer quelle portion de la courbe de départ doit subir cet échange.

#### Solution

À gauche de $-1$, la dérivée de $f$ est négative et $te^t$ tend vers $0$ par valeurs négatives à $-\infty$. À droite de $-1$, la courbe monte. Sur cette deuxième portion, au point $(t,te^t)$ de la courbe de $f$ correspond le point $(te^t,t)$ de celle de $W$. On peut donc tracer les deux courbes à partir des repères suivants :

| Courbe de $f$, pour $t\ge-1$ | Courbe de $W$, par symétrie autour de $y=x$ |
|---|---|
| Minimum $A=(-1,c)$ | Extrémité $B=(c,-1)$ |
| Origine $O$ | Origine $O$ |
| $(1,e)$ | $(e,1)$ |

Voici le croquis d'allure ; `f` et `w` repèrent les deux courbes.

```text
                              y
                              ↑       f
                              │      f
                              │     f                          w
                              │    f                 w
                              │   f         w
                              │  f   w
                              │ fw
──────────────────────────────O─────────────────────────────────→ x
…ffff                     ff w│
     ffff              fff  w │
         ffff       fff    w  │
             fffAfff       w  │
                          w   │
                          w   │
                          B   │
```

À l'origine, la pente de chacune est $1$, donc **la tangente commune a pour équation $y=x$**. En $A$, la tangente à la courbe de $f$ est horizontale. Par symétrie, **la demi-tangente en $B$ à celle de $W$ est portée par $x=c$**. On peut contrôler la position relative des courbes : $f(t)-t=t(e^t-1)\ge0$, donc celle de $f$ est au-dessus de la diagonale, et celle de $W$ en dessous.

> [!PIEGE]
> Réfléchir aussi la partie $t<-1$ ferait apparaître une deuxième ordonnée pour certaines abscisses. Cette portion réfléchie n'appartient pas à la courbe de $W$.

### Q6
> [!INDICATION]
> Localiser l'unique borne impropre et y comparer l'intégrande à une puissance.

#### Solution

L'intégrande est continue sur tout segment contenu dans $]0,1]$ ; le problème se pose uniquement en $0$. Pour $x>0$, l'antécédent $W(x)$ est positif. Par Q4,

$$x^\alpha W(x)\sim x^{\alpha+1}\qquad(x\to0^+).$$

Pour des fonctions positives équivalentes, les intégrales impropres sont de même nature. En $0$, l'intégrale de $x^\beta$ est finie exactement si $\beta>-1$. Avec $\beta=\alpha+1$, **la condition est $\alpha>-2$**. À l'égalité, le modèle est $1/x$, non intégrable.

### Q7
> [!INDICATION]
> Le modèle à l'infini contient un logarithme. Un changement de variable logarithmique permet notamment de décider le cas limite.

#### Solution

Cette fois, Q4 ramène l'étude à celle de $x^\alpha\ln x$ à l'infini. La borne $1$ ne pose pas de difficulté de continuité. Pour $A>1$, posons $t=\ln x$ ; le facteur $dx=e^t\,dt$ intervient dans le nouvel exposant :

$$\int_1^A x^\alpha\ln x\,dx=\int_0^{\ln A}t e^{(\alpha+1)t}\,dt.$$

Lorsque $\alpha+1<0$, la décroissance exponentielle assure la convergence. Si $\alpha+1\ge0$, l'intégrande est au moins $t$ sur $\mathbb R_+$. **L'intégrabilité a donc lieu exactement pour $\alpha<-1$.**

### Q8
> [!INDICATION]
> Reprendre le théorème de la bijection sur l'autre intervalle de monotonie, en surveillant la borne qui n'est qu'une limite.

#### Solution

Sur $]-\infty,-1[$, le facteur $1+t$ est négatif, donc $f$ décroît strictement jusqu'à la valeur $c$ atteinte en $-1$. La limite à gauche vaut $0$, mais $te^t$ est strictement négatif sur toute la branche. La continuité donne **une bijection de $]-\infty,-1]$ sur $[c,0[$**. Sa réciproque $V$ est décroissante et ses valeurs sont inférieures ou égales à $-1$.

### Q9
> [!INDICATION]
> Compter les intersections avec une horizontale. Aux niveaux séparant les cas, vérifier si les points sont distincts et effectivement atteints.

#### Solution

La branche de droite fournit $W(m)$ si et seulement si $m\ge c$. Celle de gauche fournit $V(m)$ si et seulement si $c\le m<0$. En réunissant ces possibilités **sans compter deux fois le minimum**, on obtient :

| Valeur de $m$ | Solutions de $xe^x=m$ | Nombre |
|---|---|---:|
| $m<c$ | Aucune | 0 |
| $m=c$ | $x=-1$ | 1 |
| $c<m<0$ | $x=V(m)$ ou $x=W(m)$ | 2 |
| $m=0$ | $x=0$ | 1 |
| $m>0$ | $x=W(m)$ | 1 |

Dans le cas à deux solutions, elles sont ordonnées par $V(m)<-1<W(m)<0$. C'est cet ordre qui permettra de résoudre l'inéquation.

### Q10
> [!INDICATION]
> Après avoir placé les intersections de Q9, retenir non seulement les points d'intersection, mais tous les points sur ou sous la droite.

#### Solution

Pour $m<c$, la droite est sous le minimum. À $m=c$, elle touche la courbe en un seul point. Pour $c<m<0$, on entre dans la zone admissible sur la branche décroissante en $V(m)$, puis on en sort en $W(m)$ sur la branche croissante. Au niveau $0$, toute la portion à gauche de l'origine est sous la droite ou sur elle. Plus haut, seule la branche de droite impose une borne.

Voici les coupes correspondantes, projetées sur l'axe des abscisses ; les points pleins appartiennent à la solution.

```text
m < c          aucun point
m = c                      ●
                          −1
c < m < 0            ●━━━━━━━━━━━●
                    V(m)        W(m)
m = 0          ←━━━━━━━━━━━━━━━━━━━━━━●
                                      0
m > 0          ←━━━━━━━━━━━━━━━━━━━━━━━━━━━━●
                                           W(m)
```

Les ensembles solutions, dans l'ordre du dessin, sont **$\varnothing$, $\{-1\}$, $[V(m),W(m)]$, $]-\infty,0]$ et $]-\infty,W(m)]$**.

> [!METHODE]
> Pour une inéquation avec deux fonctions réciproques, conserver le tableau de variations de la fonction initiale. Il évite d'appliquer une réciproque sans savoir si elle conserve l'ordre.

### Q11
> [!INDICATION]
> Ramener l'équation à un produit « inconnue fois exponentielle de cette même inconnue ». Pour cela, déplacer l'exponentielle en multipliant par son inverse.

#### Solution

L'équation s'écrit $e^{ax}=-bx$. Après multiplication par $e^{-ax}$, elle devient $xe^{-ax}=-1/b$. Choisissons $t=-ax$ pour que le facteur devant l'exponentielle soit aussi son exposant. En multipliant par $-a$, on trouve

$$te^t=\frac ab.$$

Toutes les transformations sont réversibles : l'exponentielle ne s'annule pas et $a,b$ sont non nuls. On lit donc $t$ dans Q9 au niveau $m=a/b$, puis on revient à $x=-t/a$ :

- **$a/b<c$ :** pas de solution.
- **$a/b=c$ :** l'unique antécédent est $t=-1$, donc $x=1/a$.
- **$c<a/b<0$ :** les deux solutions sont $-V(a/b)/a$ et $-W(a/b)/a$.
- **$a/b>0$ :** l'unique solution est $-W(a/b)/a$.

> [!PIEGE]
> Le niveau est $a/b$, et non $-a/b$ : il y a un signe moins dans $xe^{-ax}=-1/b$ et un autre dans la définition de $t$.

## Partie II — Probabilités

Dans les deux situations, on veut limiter la probabilité d'**au moins deux** occurrences. Markov donne un premier réglage sans calculer la loi complète. Pour obtenir le meilleur réglage, on calcule exactement la probabilité de l'événement complémentaire : zéro ou une occurrence.

### II.A — Première situation

### Q12
> [!INDICATION]
> Fixer provisoirement le nombre de clients. Comment décrire les gains dans une journée de cette taille ?

> [!INDICATION]
> Utiliser ensuite la formule des probabilités totales et changer l'indice de sommation pour reconnaître une série exponentielle.

#### Solution

Conditionnellement à $N=n$, on a $n$ billets, chacun gagnant avec probabilité $p$, avec indépendance des tirages. Le nombre de billets gagnants a donc la loi $\mathcal B(n,p)$ sous cette condition. Pour calculer la probabilité de $k$ gains, les journées de moins de $k$ clients n'apportent rien. Ainsi,

$$\mathbb P(X=k)=\sum_{n=k}^{\infty}\mathbb P(N=n)\mathbb P(X=k\mid N=n).$$

En remplaçant les deux facteurs et en simplifiant le $n!$ avec celui du coefficient binomial, on trouve

$$\begin{aligned}
\mathbb P(X=k)
&=e^{-\lambda}\frac{(\lambda p)^k}{k!}
  \sum_{n=k}^\infty\frac{(\lambda(1-p))^{n-k}}{(n-k)!}\\
&=e^{-\lambda}\frac{(\lambda p)^k}{k!}\,e^{\lambda(1-p)}\\
&=e^{-\lambda p}\frac{(\lambda p)^k}{k!}.
\end{aligned}$$

C'est, pour tout $k\ge0$, la masse de la **loi de Poisson $\mathcal P(\lambda p)$**. Pour une telle loi, **l'espérance et la variance sont égales au paramètre $\lambda p$**.

> [!METHODE]
> Distinguer le nombre d'essais et le nombre de succès. La loi binomiale intervient à nombre d'essais fixé ; dans la loi finale, ce nombre a été moyenné avec ses propres probabilités.

### Q13
> [!INDICATION]
> Dans l'inégalité de Markov, le dénominateur est le seuil de l'événement dont on veut majorer la probabilité.

#### Solution

**Rappel de cours.** Pour une variable positive ou nulle $Y$ d'espérance finie et un réel $s>0$, on a $\mathbb P(Y\ge s)\le\mathbb E(Y)/s$. Ici, $X$ est un comptage et le seuil vaut $2$. Donc

$$\mathbb P(X\ge2)\le\frac{\lambda p}{2}.$$

Si $p\le 2(1-\alpha)/\lambda$, le membre de droite ne dépasse pas $1-\alpha$. **Cette condition est suffisante pour (II.1).** Elle n'est pas présentée comme nécessaire : une majoration trop grande ne prouve pas que la probabilité elle-même est trop grande.

### Q14
> [!INDICATION]
> Calculer la probabilité de l'événement complémentaire avec les deux premières masses de la loi de Poisson. Remplacer ensuite $1+\lambda p$ à l'aide de $x$.

#### Solution

Puisque $X$ est entier, le complément de $\{X\ge2\}$ est la réunion disjointe de $\{X=0\}$ et $\{X=1\}$. Ainsi (II.1) équivaut à $\mathbb P(X\le1)\ge\alpha$. Or

$$\begin{aligned}
\mathbb P(X\le1)&=e^{-\lambda p}+\lambda p\,e^{-\lambda p}\\
&=(1+\lambda p)e^{-\lambda p}.
\end{aligned}$$

Pour $x=-(1+\lambda p)$, le facteur affine est $-x$ et l'exposant est $x+1$. La probabilité vaut donc $-e\,xe^x$. En divisant la minoration par le nombre négatif $-e$, on obtient bien

$$\boxed{\text{(II.1)}\ \Longleftrightarrow\ xe^x\le-\alpha e^{-1}}$$

### Q15
> [!INDICATION]
> Situer le niveau $-\alpha e^{-1}$ dans le tableau de Q10, puis situer l'inconnue $x$ par rapport à $-1$.

> [!INDICATION]
> Après le retour à $p$, intersecter l'ensemble obtenu avec l'intervalle **ouvert** imposé dans l'énoncé.

#### Solution

Le niveau $m=-\alpha e^{-1}$ est strictement entre $c$ et $0$. Q10 donne donc deux bornes : $V(m)\le x\le W(m)$. Mais $x=-1-\lambda p$ est strictement inférieur à $-1$ ; il est donc déjà inférieur à $W(m)$. La seule condition effective est

$$V(m)\le -1-\lambda p.$$

Posons $T=-1-V(m)$. Il est strictement positif, et le critère est $p\le T/\lambda$. Discutons la position de cette borne par rapport à $1$ :

| Valeur de $\lambda$ | Valeurs admissibles de $p$ | Maximum |
|---|---|---|
| $\lambda>T$ | $]0,T/\lambda]$ | $T/\lambda$ |
| $\lambda=T$ | $]0,1[$ | Aucun |
| $0<\lambda<T$ | $]0,1[$ | Aucun |

> [!PIEGE]
> Écrire systématiquement $\min(1,T/\lambda)$ comme maximum serait erroné. Si cette expression vaut $1$, elle donne la borne supérieure, pas une valeur autorisée de $p$.

### II.B — Deuxième situation

### Q16
> [!INDICATION]
> Identifier l'événement que compte $X$. Le paramètre d'une Bernoulli est la probabilité de l'événement compté, même si cet événement est une erreur de transmission.

#### Solution

Pour chaque bit, l'indicatrice d'inversion a pour paramètre $1-p$, non $p$. Les $r$ indicatrices sont indépendantes, et $X$ est leur somme. D'où **$X\sim\mathcal B(r,1-p)$**, c'est-à-dire

$$\mathbb P(X=k)=\binom rk(1-p)^k p^{r-k}\qquad(k=0,\ldots,r).$$

Chaque indicatrice a pour espérance $1-p$ et pour variance $p(1-p)$. L'additivité de l'espérance et, par indépendance, celle des variances donnent **$\mathbb E(X)=r(1-p)$ et $\mathbb V(X)=rp(1-p)$**.

### Q17
> [!INDICATION]
> Reprendre Q13 avec l'espérance du nombre d'inversions, sans modifier le seuil.

#### Solution

Le nombre d'erreurs est positif ou nul. Markov au seuil $2$ donne

$$\mathbb P(X\ge2)\le\frac{r(1-p)}{2}.$$

Ainsi, **si $r\le 2(1-\alpha)/(1-p)$, alors (II.2) est satisfaite**. Là encore, on peut perdre de l'information avec Markov : par exemple, pour $r=1$, la véritable probabilité de deux erreurs est nulle, quelle que soit la valeur de cette majoration.

### Q18
> [!INDICATION]
> Factoriser la probabilité de zéro ou une erreur par celle de zéro erreur.

> [!INDICATION]
> Dans le facteur affine en $r$, exprimer le coefficient à l'aide de $\ln p$ et de $a$. Vérifier le signe du facteur par lequel on divisera.

#### Solution

Les deux premières masses de la loi binomiale donnent, pour un bloc d'au moins un bit,

$$\begin{aligned}
\mathbb P(X\le1)&=p^r+r(1-p)p^{r-1}\\
&=p^r\left(1+\frac{r(1-p)}p\right).
\end{aligned}$$

Comme $0<p<1$, les nombres $\ln p$ et $p-1$ sont tous deux négatifs : $a$ est strictement positif. Sa définition donne $(1-p)/p=-\ln(p)/a$. Le facteur entre parenthèses devient donc $1-r\ln(p)/a$, soit $-x/a$. Par ailleurs $r\ln p=x+a$, donc $p^r=e^{x+a}$. On obtient

$$\mathbb P(X\le1)=-\frac{e^a}{a}\,xe^x.$$

La condition (II.2) demande que cette probabilité soit **au moins** $\alpha$. Puisque $-e^a/a<0$, cela revient à

$$\boxed{xe^x\le-\alpha a e^{-a}}$$

### Q19
> [!INDICATION]
> Vérifier que le niveau de Q18 appartient au cas à deux intersections de Q10.

> [!INDICATION]
> Observer la position de $x=r\ln p-a$ pour un bloc d'un seul bit, puis son sens de variation avec $r$. Pour prouver l'existence d'un dernier entier, il faut aussi prouver que l'ensemble n'est pas vide.

#### Solution

Posons $m=-\alpha a e^{-a}$. La fonction $u\mapsto ue^{-u}$ sur $\mathbb R_+$ a pour maximum $1/e$ en $u=1$. Comme $a>0$ et $\alpha<1$, il vient $c<m<0$. D'après Q10, il faut donc placer $x$ entre $V(m)$ et $W(m)$.

Pour voir quelle borne compte, partons de $r=1$. L'abscisse correspondante se simplifie en

$$x(1)=\frac{\ln p}{1-p}.$$

L'inégalité stricte $\ln p<p-1$ pour $0<p<1$ donne $x(1)<-1$. Comme $\ln p<0$, la suite $x(r)$ décroît : **pour tout $r\ge1$, on est à gauche de $-1$**, donc déjà à gauche de $W(m)$. La condition restante est $x(r)\ge V(m)$.

Elle est réalisée pour $r=1$, car on ne peut pas avoir deux inversions sur un bit. Elle est violée pour tout $r$ assez grand, puisque $x(r)\to-\infty$ et que $V(m)$ est fini. On a donc **un ensemble non vide et fini d'entiers, qui admet toujours un plus grand élément**. Autoriser également $r=0$ dans $\mathbb N$ ne modifie pas ce maximum.

### Q20
> [!INDICATION]
> Isoler $r$ dans la borne encore active, puis choisir l'opération d'arrondi qui respecte une inégalité large.

#### Solution

On doit avoir $r\ln p-a\ge V(m)$. En ajoutant $a$ et en divisant par $\ln p<0$, on trouve

$$r\le\frac{a+V(m)}{\ln p}.$$

Par Q19, le membre de droite est au moins $1$. La condition inclut l'égalité : si cette borne est déjà un entier, c'est bien le dernier entier autorisé. Ainsi,

$$\boxed{r_{\max}=\left\lfloor\frac{a+V(-\alpha a e^{-a})}{\ln p}\right\rfloor}$$

> [!METHODE]
> Distinguer les deux optimisations de cette partie. En Q15, la borne $1$ pouvait être exclue du domaine réel ; ici, une fois la borne réelle calculée, la partie entière donne un maximum effectivement atteint.

## Partie III — Développement en série entière

L'objectif est de reconnaître $W$ dans une série dont les coefficients sont donnés. La première étape est algébrique : trouver une base dans laquelle les coordonnées d'un polynôme se lisent grâce à ses dérivées. L'identité ainsi obtenue servira au seul endroit où un produit de séries fait apparaître une somme compliquée.

### III.A — Le théorème binomial d'Abel

### Q21
> [!INDICATION]
> Examiner le terme dominant de chaque polynôme. Que devient celui de plus haut degré dans une relation linéaire ?

#### Solution

On a $A_0=1$. Pour $k\ge1$, le terme dominant de $X(X-ka)^{k-1}/k!$ est $X^k/k!$, quelle que soit la valeur de $a$. Ainsi, les degrés parcourent exactement $0,1,\ldots,n$.

Dans une combinaison linéaire nulle, s'il existait un coefficient non nul, le terme correspondant au plus grand indice de coefficient non nul ne pourrait être compensé par les degrés inférieurs. La famille est donc libre. Comme $\dim\mathbb C_n[X]=n+1$, **les $n+1$ polynômes forment une base**.

### Q22
> [!INDICATION]
> Séparer le premier indice, puis dériver le produit et mettre en facteur la plus petite puissance de $X-ka$.

#### Solution

Pour $k=1$, $A_1(X)=X$ et sa dérivée est le polynôme constant $A_0$. Pour $k\ge2$, on calcule

$$\begin{aligned}
k!A_k'(X)
&=(X-ka)^{k-1}+(k-1)X(X-ka)^{k-2}\\
&=\big(X-ka+(k-1)X\big)(X-ka)^{k-2}\\
&=k(X-a)(X-ka)^{k-2}.
\end{aligned}$$

Après division par $k!$, le premier facteur est $(X-a)/(k-1)!$. Pour le second, remarquons que $X-ka=(X-a)-(k-1)a$. C'est précisément la définition de $A_{k-1}$ évalué en $X-a$ :

$$\boxed{A_k'(X)=A_{k-1}(X-a)}$$

### Q23
> [!INDICATION]
> Suivre à la fois l'indice du polynôme et le décalage de son argument au fil des dérivations.

#### Solution

Une dérivation fait perdre une unité à l'indice et retranche $a$ à l'argument. Par récurrence, pour $0\le j\le k$,

$$A_k^{(j)}(X)=A_{k-j}(X-ja).$$

En effet, tant que $j<k$, on peut appliquer Q22 au membre de droite et la dérivée de l'argument $X-ja$ vaut $1$. Le choix de $X=ja$ ramène alors à la valeur en $0$ :

- Si $j<k$, le polynôme restant est d'indice positif et contient un facteur $X$. La valeur est **$0$**.
- Si $j=k$, le polynôme restant est $A_0$. La valeur est **$1$**.
- Si $j>k$, on a dépassé le degré. La dérivée est identiquement nulle, donc la valeur est **$0$**.

### Q24
> [!INDICATION]
> Appliquer à toute la décomposition de $P$ l'opération qui vient d'être testée sur chacun des vecteurs de base.

#### Solution

Écrivons $P=\sum_{k=0}^n\alpha_k A_k$. Par linéarité de la dérivation et de l'évaluation,

$$P^{(j)}(ja)=\sum_{k=0}^n\alpha_k A_k^{(j)}(ja).$$

Tous les termes s'annulent sauf celui d'indice $j$, qui vaut $\alpha_j$. Ainsi **$\alpha_j=P^{(j)}(ja)$**. En particulier, le coefficient de $A_0$ est $P(0)$.

> [!METHODE]
> Pour lire des coordonnées dans une base, chercher des opérations linéaires valant $1$ sur un vecteur de base et $0$ sur tous les autres. Ici, l'évaluation doit être faite en un point qui dépend de l'ordre de dérivation.

### Q25
> [!INDICATION]
> Lire le membre de gauche de l'identité demandée comme la valeur en $x$ d'un polynôme en $X$, à $y$ fixé.

#### Solution

Fixons $a,y\in\mathbb C$. Pour $P(X)=(X+y)^n$, la dérivée d'ordre $k$ est le produit de $(X+y)^{n-k}$ par $n!/(n-k)!$. Q24 donne donc pour coordonnée d'indice $k$ :

$$\alpha_k=\frac{n!}{(n-k)!}(ka+y)^{n-k}.$$

Pour $k=0$, cela donne $y^n$. Pour $k\ge1$, en multipliant $\alpha_k$ par $A_k(x)$, le facteur numérique devient $n!/(k!(n-k)!)$. L'identité $P(x)=\sum_{k=0}^n\alpha_k A_k(x)$ s'écrit ainsi

$$\boxed{(x+y)^n=y^n+\sum_{k=1}^n\binom nk x(x-ka)^{k-1}(y+ka)^{n-k}}$$

Le calcul porte sur des polynômes : il vaut pour tous les complexes $a,x,y$, sans restriction telle que $x\ne ka$.

### Q26
> [!INDICATION]
> Comparer les coefficients de degré un en $x$ de chaque côté. Une dérivée évaluée au bon point extrait ce coefficient.

#### Solution

Dérivons Q25 par rapport à $x$ en considérant $a$ et $y$ comme fixés, puis évaluons en $x=0$. À gauche, on trouve $ny^{n-1}$ pour $n\ge1$. À droite, $y^n$ disparaît. Pour chaque terme de la somme, la règle $(xg(x))'|_{x=0}=g(0)$ donne le facteur $(-ka)^{k-1}$. Ainsi,

$$\boxed{ny^{n-1}=\sum_{k=1}^n\binom nk(-ka)^{k-1}(y+ka)^{n-k}}$$

Une puissance d'exposant nul représente ici le polynôme constant $1$, notamment pour $k=n$ dans le dernier facteur. Si $n=0$, on dérive simplement une identité de polynômes constants.

### III.B — Développement en série entière de la fonction $W$

Le coefficient de la série est maintenant $a_n=(-n)^{n-1}/n!$ pour $n\ge1$. **Rappel de cours :** à l'intérieur du rayon de convergence, on peut dériver une série entière terme à terme et multiplier deux telles séries par produit de Cauchy. Ces résultats ne règlent pas la convergence aux extrémités.

### Q27
> [!INDICATION]
> Le quotient de deux coefficients consécutifs simplifie la factorielle. Prendre les valeurs absolues pour déterminer le rayon.

#### Solution

Les coefficients ne s'annulent pas. Le quotient se simplifie en

$$\begin{aligned}
\left|\frac{a_{n+1}}{a_n}\right|
&=\frac{(n+1)^n n!}{(n+1)!\,n^{n-1}}\\
&=\left(1+\frac1n\right)^{n-1}.
\end{aligned}$$

La limite vaut $e$, car $(n-1)\ln(1+1/n)\to1$. Pour les termes $a_nx^n$ à $x\ne0$, le quotient en valeur absolue tend donc vers $e|x|$. On a convergence absolue si cette limite est inférieure à $1$, divergence si elle lui est supérieure. Le rayon est

$$\boxed{R=e^{-1}}$$

### Q28
> [!INDICATION]
> Relier un coefficient de série entière à une dérivée en son centre. Traiter à part l'ordre zéro.

#### Solution

Sur $]-R,R[$, le théorème de dérivation des séries entières s'applique à tout ordre : **$S$ y est $\mathcal C^\infty$**. Dans la dérivée d'ordre $n$ évaluée en $0$, les termes de degré inférieur ont disparu et ceux de degré supérieur contiennent encore un facteur $x$. Le seul terme restant est $n!a_n$. Donc

$$S^{(n)}(0)=(-n)^{n-1}\qquad(n\ge1).$$

À l'ordre $0$, on lit directement **$S(0)=0$**, car la série n'a pas de terme constant.

### Q29
> [!INDICATION]
> Chercher une majoration valable simultanément pour tous les $x$ du segment fermé.

> [!INDICATION]
> À la valeur critique du rayon, utiliser Stirling pour faire apparaître la puissance de $n$ qui décide de la sommabilité.

#### Solution

Sur $[-R,R]$, la norme uniforme du terme d'indice $n$ est $|a_n|R^n$. La formule de Stirling donne $n!\sim\sqrt{2\pi n}(n/e)^n$. Les facteurs exponentiels se compensent exactement :

$$\frac{n^{n-1}e^{-n}}{n!}\sim\frac1{\sqrt{2\pi}\,n^{3/2}}.$$

L'exposant $3/2$ est strictement supérieur à $1$. La somme des normes uniformes est donc finie. La série converge normalement, donc uniformément, sur le segment fermé, et chaque terme est continu. **La somme $S$ existe aux deux bornes et est continue sur $[-R,R]$.**

> [!PIEGE]
> Le critère du quotient utilisé en Q27 donne ici une limite égale à $1$. Il est muet aux bornes ; ce n'est pas un critère de divergence dans ce cas.

### Q30
> [!INDICATION]
> Séparer $xS'$ et $xSS'$. Pour le produit, chercher toutes les paires de degrés qui contribuent à $x^n$.

> [!INDICATION]
> Multiplier le coefficient du produit par $n!$. Dans Q26, choisir les paramètres pour faire apparaître $(-k)^{k-1}$ et $(k-n)^{n-k}$, puis comparer les bornes des deux sommes.

#### Solution

Sur $]-R,R[$, les séries manipulées convergent absolument et la série dérivée représente $S'$. Écrivons le produit comme $S\cdot(xS')$. Le terme de degré $k$ du premier facteur a pour coefficient $a_k$ et celui de degré $j$ du second a pour coefficient $ja_j$. Ces deux degrés sont au moins $1$. Le coefficient de degré $n$ du produit est donc

$$c_n=\sum_{k=1}^{n-1}a_k(n-k)a_{n-k}.$$

Pour $k<n$, on a $(n-k)(k-n)^{n-k-1}=-(k-n)^{n-k}$. En substituant les coefficients et en regroupant les factorielles, on trouve

$$n!c_n=-\sum_{k=1}^{n-1}\binom nk(-k)^{k-1}(k-n)^{n-k}.$$

La spécialisation $a=1$, $y=-n$ de Q26 fournit précisément la somme nécessaire, **mais avec un terme de plus** :

$$\sum_{k=1}^{n}\binom nk(-k)^{k-1}(k-n)^{n-k}=n(-n)^{n-1}.$$

Le terme $k=n$ vaut $(-n)^{n-1}$, le facteur de puissance nulle valant $1$. Après l'avoir retranché et avoir rétabli le signe moins, on obtient $c_n=-(n-1)a_n$. Cela reste exact pour $n=1$ : le produit n'a pas de terme linéaire.

Il reste à ajouter $xS'$, de coefficient $na_n$ au degré $n$. On obtient $na_n-(n-1)a_n=a_n$, c'est-à-dire le coefficient de $S$. Les termes constants sont tous deux nuls, donc

$$\boxed{x(1+S(x))S'(x)=S(x)\qquad(-R<x<R)}$$

> [!METHODE]
> Garder le facteur $x$ avec $S'$ évite un décalage inutile : dans $xS'$, le coefficient d'indice $j$ est directement $ja_j$. Vérifier le degré $1$ permet aussi de contrôler le début de la convolution.

### Q31
> [!INDICATION]
> Calculer la dérivée de $u e^u$ avant de remplacer $u$ par $S(x)$.

#### Solution

La dérivée de $u\mapsto ue^u$ est $(1+u)e^u$. Par la règle de la chaîne,

$$h'(x)=(1+S(x))e^{S(x)}S'(x).$$

La multiplication par $x$ fait apparaître le membre de gauche de Q30, multiplié par $e^{S(x)}$. D'où $xh'(x)=S(x)e^{S(x)}$, soit **$xh'(x)-h(x)=0$ sur $]-R,R[$**. On n'a pas divisé par $x$, donc ce calcul inclut le point $0$.

### Q32
> [!INDICATION]
> Hors de $0$, chercher un quotient dont la dérivée soit proportionnelle à $xy'-y$.

> [!INDICATION]
> Pour raccorder les deux solutions, distinguer ce qu'impose l'équation en $0$ de ce qu'impose la dérivabilité en $0$.

#### Solution

Sur un intervalle ne contenant pas $0$, on peut écrire

$$\left(\frac{y(x)}x\right)'=\frac{xy'(x)-y(x)}{x^2}.$$

Une solution a donc un quotient $y(x)/x$ constant sur chacun des deux intervalles connexes. Réciproquement, les fonctions ainsi obtenues vérifient l'équation. Les solutions sont **$C_+x$ sur $]0,R[$ et $C_-x$ sur $]-R,0[$**.

Sur l'intervalle entier, l'équation en $0$ se réduit à $-y(0)=0$. Cette valeur raccorde les deux portions de manière continue, quelles que soient les pentes. Toutefois, le quotient $(y(x)-y(0))/x$ tend vers $C_+$ à droite et vers $C_-$ à gauche. L'existence de $y'(0)$ exige donc $C_+=C_-$. Inversement, chaque fonction $y(x)=Cx$ est dérivable et convient en tout point. Ainsi,

$$\boxed{y(x)=Cx\text{ sur }]-R,R[,\qquad C\in\mathbb R}$$

> [!PIEGE]
> La seule continuité en $0$ laisserait par exemple passer $y(x)=|x|$. Cette fonction vérifie l'équation de chaque côté, mais n'est pas une solution dérivable sur l'intervalle entier.

### Q33
> [!INDICATION]
> Déterminer la constante de Q32 pour $h$ grâce aux premiers coefficients de $S$.

> [!INDICATION]
> Après avoir obtenu une équation pour $S(x)$, il reste à choisir sa branche. Quelle valeur $S$ devrait-elle rencontrer pour quitter la branche qui contient $S(0)$ ?

#### Solution

Par Q31–Q32, il existe une constante $C$ telle que $h(x)=Cx$. Pour la trouver, prenons la dérivée en $0$. D'après Q28, $S(0)=0$ et $S'(0)=1$. La formule de Q31 donne donc $h'(0)=1$. Ainsi,

$$S(x)e^{S(x)}=x.$$

Cela ne suffit pas encore à écrire $S(x)=W(x)$ : pour un niveau négatif, $V(x)$ peut aussi être un antécédent. En $0$, on sait que $S(0)=0>-1$. Supposons que $S(x)\le-1$ pour un point de $]-R,R[$. Par continuité entre ce point et $0$, il existerait $u\in]-R,R[$ tel que $S(u)=-1$. L'identité précédente donnerait $u=-e^{-1}$, c'est-à-dire $u=-R$, impossible dans l'intervalle ouvert.

Ainsi $S$ reste strictement au-dessus de $-1$. L'unique antécédent de $x$ dans cette branche est $W(x)$. Cela prouve **$S=W$ sur $]-R,R[$**.

### Q34
> [!INDICATION]
> Pour atteindre les extrémités, il n'est pas nécessaire d'y dériver la série. Quels résultats de continuité sont déjà acquis ?

#### Solution

$S$ est continue sur le segment fermé par Q29. La fonction $W$ l'est aussi, car $-R=c$ appartient à son domaine de continuité par Q2. Les limites de l'égalité de Q33 à droite de $-R$ puis à gauche de $R$ donnent **$S(-R)=W(-R)$ et $S(R)=W(R)$**. Le résultat complet est donc

$$\boxed{W(x)=\sum_{n=1}^\infty\frac{(-n)^{n-1}}{n!}x^n\qquad(-e^{-1}\le x\le e^{-1})}$$

**Complément.** À gauche, la valeur vaut $-1$. Comme chaque terme de la série en $x=-e^{-1}$ est négatif, on obtient aussi l'identité numérique $\sum_{n\ge1} n^{n-1}e^{-n}/n!=1$. L'égalité aux bornes porte sur la somme, pas sur la possibilité de la dériver à ces bornes.

## Partie IV — Approximation de $W$

Ici $x$ joue le rôle d'un paramètre et $t$ celui de la variable de $\phi_x$. On cherche d'abord une estimation à $x$ fixé, puis une majoration qui ne dépende plus de $x$. **Rappel de cours :** la convergence uniforme sur $I$ signifie que $\sup_{x\in I}|w_n(x)-W(x)|$ tend vers $0$.

### Q35
> [!INDICATION]
> Réécrire l'équation définissant $W(x)$ avec une exponentielle négative. Observer que l'opération ainsi obtenue intervient deux fois dans $\phi_x$.

#### Solution

Pour $t=W(x)$, on a $te^t=x$, donc $t=xe^{-t}$. Ainsi $t$ est déjà fixe pour l'application $\psi_x:u\mapsto xe^{-u}$. Or $\phi_x=\psi_x\circ\psi_x$. En appliquant deux fois la relation de point fixe, on trouve

$$\boxed{\phi_x(W(x))=W(x)}$$

Le raisonnement vaut également pour $x=0$, où les deux membres sont nuls. On a prouvé que $W(x)$ est **un** point fixe, sans avoir besoin d'en affirmer l'unicité.

### Q36
> [!INDICATION]
> Dériver par rapport à $t$ en gardant $x$ constant. Donner un nom à la quantité positive ou nulle qui figure dans l'exponentielle extérieure.

#### Solution

Par produit et composition de fonctions $\mathcal C^\infty$, la fonction $\phi_x$ est $\mathcal C^\infty$ sur $\mathbb R$, donc en particulier $\mathcal C^2$. Posons $u=xe^{-t}$. Alors $u'=-u$ et $\phi_x(t)=xe^{-u}$. Par dérivation,

$$\phi_x'(t)=xu e^{-u}.$$

Cette expression est positive ou nulle. Pour la majorer pour tout $t$, étudions $u e^{-u}$ sur $[0,+\infty[$. Sa dérivée $(1-u)e^{-u}$ est positive avant $1$ et négative après $1$, donc son maximum vaut $1/e$. Finalement,

$$\boxed{0\le\phi_x'(t)\le x/e}$$

> [!METHODE]
> Dans une exponentielle composée, remplacer l'argument intérieur par une seule variable peut transformer la recherche d'un majorant global en une étude de variations élémentaire.

### Q37
> [!INDICATION]
> Comparer les images par la même fonction de l'itéré et du point fixe. Itérer ensuite l'inégalité obtenue sur les erreurs.

#### Solution

Fixons $x\in[0,e]$. D'après Q36 et l'inégalité des accroissements finis, la distance entre les images de deux réels par $\phi_x$ est au plus $x/e$ fois la distance initiale. On peut l'appliquer à $w_n(x)$ et $W(x)$ sans autre vérification d'intervalle, car la borne sur la dérivée vaut sur tout $\mathbb R$. Q35 donne

$$\begin{aligned}
|w_{n+1}(x)-W(x)|
&=|\phi_x(w_n(x))-\phi_x(W(x))|\\
&\le (x/e)|w_n(x)-W(x)|.
\end{aligned}$$

À chaque étape on multiplie le majorant précédent par le même facteur, $x$ étant fixé. L'erreur initiale vaut $|1-W(x)|$. Par récurrence,

$$\boxed{|w_n(x)-W(x)|\le (x/e)^n|1-W(x)|}$$

Au rang zéro, il s'agit de l'égalité initiale. En $x=e$, le facteur vaut $1$ : la formule reste vraie mais n'apporte pas de décroissance géométrique par ce facteur seul.

### Q38
> [!INDICATION]
> Sur l'intervalle proposé, chercher un majorant constant du facteur à la puissance $n$, puis un majorant de l'erreur initiale.

#### Solution

On connaît $W(0)=0$ et $W(e)=1$, car $f(1)=e$. Comme $W$ est croissante, $W(x)\in[0,1]$ pour $0\le x\le e$. L'erreur initiale est ainsi au plus $1$. Sur $[0,a]$, le facteur $x/e$ est au plus $a/e$. Q37 donne

$$\sup_{x\in[0,a]}|w_n(x)-W(x)|\le (a/e)^n.$$

Par hypothèse $a<e$, si bien que le membre de droite tend vers $0$. **La convergence est uniforme sur chaque segment $[0,a]$ avec $a<e$.** Pour un tel segment, la même majoration géométrique convient à toutes les abscisses.

### Q39
> [!INDICATION]
> Lorsque $x$ est très proche de $e$, le facteur géométrique n'est plus uniformément petit. Réexaminer alors l'autre facteur du majorant de Q37.

> [!INDICATION]
> Découper le segment en deux : utiliser Q38 loin de l'extrémité et la continuité de $W$ près de cette extrémité.

#### Solution

La difficulté vient des $x$ proches de $e$, et non du seul point $e$. Mais l'erreur initiale $1-W(x)$ tend vers $0$ quand $x\to e$, car $W(e)=1$. Fixons $\varepsilon>0$. Par continuité, choisissons $a\in]0,e[$ tel que $1-W(a)<\varepsilon/2$.

- Pour $a\le x\le e$, Q37 et la croissance de $W$ donnent $|w_n(x)-W(x)|\le 1-W(a)<\varepsilon/2$, **quel que soit $n$**.
- Pour $0\le x\le a$, Q38 donne un rang à partir duquel le supremum de l'erreur est inférieur à $\varepsilon/2$.

Le même rang convient donc sur tout le segment : **oui, $w_n$ converge uniformément vers $W$ sur $[0,e]$.**

**Complément quantitatif.** On peut obtenir un majorant explicite sans choisir $a$. Puisque $W(x)\le1$ sur ce segment, la relation $W(x)=xe^{-W(x)}$ donne $W(x)\ge x/e$. Si $u=x/e$, Q37 majore l'erreur par $u^n(1-u)$. Dans la somme $1+u+\cdots+u^n$, chacun des $n+1$ termes est au moins $u^n$. Par conséquent,

$$\begin{aligned}
(n+1)(1-u)u^n
&\le(1-u)(1+u+\cdots+u^n)\\
&=1-u^{n+1}\\
&\le1.
\end{aligned}$$

On dispose donc du **majorant uniforme $1/(n+1)$**. Ce calcul montre comment la petitesse de l'erreur initiale compense la perte du facteur de contraction strict.

## Bilan

- **Inverser sur la bonne branche.** Les niveaux $-e^{-1}$ et $0$ n'ont pas le même rôle : le premier est un minimum atteint, le second est une limite non atteinte sur la branche de gauche. Un tableau de variations permet de décider à la fois de l'existence et de l'ordre des antécédents.
- **Optimiser une probabilité.** Markov fournit une condition suffisante ; le calcul de la probabilité complémentaire fournit une équivalence. Après inversion, il reste à tenir compte du domaine : intervalle ouvert pour $p$, entiers pour $r$.
- **Identifier une série.** Distinguer trois étapes : établir la convergence, prouver une identité pour la somme, identifier la bonne solution de cette identité. Ici, la continuité intervient deux fois, pour choisir la branche puis pour atteindre les extrémités.
- **Établir l'uniformité.** Quand une borne géométrique dépend d'un paramètre, examiner simultanément le facteur géométrique et le facteur initial. Le comportement de leur produit peut être meilleur que celui que suggère la seule constante de contraction.
