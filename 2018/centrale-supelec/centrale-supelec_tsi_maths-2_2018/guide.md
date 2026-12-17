# Centrale-Supélec TSI — Maths 2 2018 · Corrigé guidé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | GPT-6.2 Astra | max · vitesse non renseignée | non renseignée | — |

## Présentation du sujet

Comment passer de la décroissance d’une solution exacte à une garantie sur un calcul numérique ? Le sujet distingue trois questions : retrouve-t-on la bonne valeur au temps final, la solution exacte vérifie-t-elle presque la relation discrète, et que devient une erreur réintroduite à chaque pas ?

- **Partie I, Q1 à Q8.** La tension d’un condensateur obéit à deux équations successives. Il faut raccorder les solutions, puis exploiter une primitive pour l’énergie.
- **Partie II, Q9 à Q31.** On construit Euler explicite à partir de droites. Des limites usuelles et des sommes géométriques permettent de séparer l’erreur d’approximation de l’effet des arrondis.
- **Partie III, Q32 à Q46.** Un changement de base transforme un système en deux équations scalaires. Cette même base sert à étudier l’inverse et les puissances de la matrice d’un pas d’Euler implicite.

**Organisation possible des 4 heures**, calculatrices autorisées : 35 minutes pour I, 1 h 45 pour II, 1 h 20 pour III et 20 minutes de relecture. Les questions sont nombreuses mais souvent courtes. Les Q6–Q8, Q16–Q18 et Q32–Q35 sont abordables indépendamment d’une grande partie des calculs. Les points qui demandent davantage de soin sont les changements de limite ($N\to\infty$ ou $n\to\infty$), les quantificateurs de Q30 et la distinction entre les deux schémas d’Euler.

## Partie I — Décharge et charge d’un condensateur

La constante de temps est $\tau=RC>0$. Sur chaque phase, on cherche d’abord la tension d’équilibre : c’est **l’écart** à cette tension qui suit une équation homogène.

**I.A — Décharge**

### Q1
> [!INDICATION]
> Chercher un facteur par lequel multiplier $u$ pour obtenir une fonction de dérivée nulle.

#### Solution

En ramenant tous les termes à gauche, on trouve $u'+u/\tau=0$. La dérivée du produit $e^{t/\tau}u(t)$ est donc nulle. Le produit est constant sur l’intervalle, et inversement toute fonction de la forme suivante vérifie l’équation :

$$\boxed{u(t)=k e^{-t/\tau},\qquad k\in\mathbb R.}$$

Pour la décharge étudiée ensuite, la constante vaut $u_0$. Cette résolution inclut la solution nulle sans avoir à diviser par $u$.

### Q2
> [!INDICATION]
> Exprimer la tension en proportion de sa valeur initiale. Distinguer l’instant d’égalité et l’intervalle d’inégalité stricte.

#### Solution

La proportion restante est $e^{-t/\tau}$ ; elle décroît strictement de $1$ vers $0$. Au seuil de 10 %, le logarithme donne $-t/\tau=\ln(1/10)$. L’unique instant correspondant est

$$\boxed{t_1=\tau\ln 10.}$$

On a $u(t_1)=u_0/10$. C’est pour $t>t_1$, et non en $t_1$, que la décharge **si elle était prolongée** donnerait une tension strictement inférieure au seuil.

**I.B — Commutation à l’instant $t_1$**

### Q3
> [!INDICATION]
> Repérer une solution constante de la nouvelle équation. Quelle équation vérifie la différence entre deux solutions ?

> [!INDICATION]
> Prendre comme origine des temps le début de la seconde phase.

#### Solution

La fonction constante de valeur $U$ vérifie (I.2). Si l’on pose $w=u-U$, il vient $w'=-w/\tau$. Notons $b=u_0/10$ la valeur de la tension au raccord. La valeur initiale de $w$ pour cette phase est donc $b-U$, à l’instant $t_1$. D’où

$$\boxed{u(t)=U+(b-U)e^{-(t-t_1)/\tau}\qquad (t\ge t_1).}$$

> [!METHODE]
> Pour une équation de relaxation, écrire « valeur d’équilibre + écart initial à l’équilibre × facteur de décroissance ». Dans l’exponentielle figure la **durée écoulée** depuis la donnée initiale.

### Q4
> [!INDICATION]
> Utiliser séparément les deux équations différentielles pour obtenir les deux pentes au raccord.

> [!INDICATION]
> Sur la seconde phase, isoler dans $u'$ le facteur dont dépend le signe.

#### Solution

La première branche est $u_0 e^{-t/\tau}$. Elle est strictement décroissante car $u_0>0$, et sa pente à l’arrivée au raccord vaut $-b/\tau$. La seconde branche part bien de $b$, de sorte que la tension est continue. En dérivant Q3 sur la droite de $t_1$, on trouve

$$u'(t)=\frac{U-b}{\tau}e^{-(t-t_1)/\tau}.$$

Ainsi, les deux pentes cherchées sont

$$\begin{aligned}
u'_-(t_1)&=-\frac{u_0}{10\tau},\\
u'_+(t_1)&=\frac{U-u_0/10}{\tau}.
\end{aligned}$$

Le facteur exponentiel est positif à tout instant fini et tend vers zéro à l’infini. On en déduit :

| Comparaison | Sur $[0,t_1]$ | Sur $[t_1,+\infty[$ | Limite en $+\infty$ |
|---|---|---|---|
| $U<b$ | stricte décroissance jusqu’à $b$ | stricte décroissance | $U$ |
| $U=b$ | stricte décroissance jusqu’à $b$ | tension constante égale à $b$ | $U$ |
| $U>b$ | stricte décroissance jusqu’à $b$ | stricte croissance | $U$ |

> [!PIEGE]
> La continuité de la tension n’impose pas la continuité de sa dérivée. La pente subit un saut de $U/\tau$ ; les deux pentes coïncident dans le cas particulier $U=0$.

### Q5
> [!INDICATION]
> Placer le point initial, le point de commutation et le niveau limite avant de tracer. Pour choisir la courbure de chaque branche, examiner sa dérivée seconde.

#### Solution

On place d’abord $(0,u_0)$ et $(t_1,b)$. On les relie par un arc décroissant, de moins en moins pentu : sa dérivée seconde vaut $u_0e^{-t/\tau}/\tau^2>0$. Pour poursuivre le tracé, on dessine l’horizontale $u=U$. Sur la deuxième branche, la différence $u(t)-U$ garde le signe de $b-U$, et

$$u''(t)=\frac{b-U}{\tau^2}e^{-(t-t_1)/\tau}.$$

- Si $U<b$, l’arc descend vers l’horizontale **par au-dessus**, en restant convexe.
- Si $U=b$, le graphe se poursuit par une **demi-droite horizontale**.
- Si $U>b$, l’arc remonte vers l’horizontale **par en dessous**, en restant concave.

```text
     U < b                    U = b                   U > b
 u₀ ●                     u₀ ●                    u₀ ●
     ╲                        ╲                       ╲       ····· U
      ╲__                      ╲__                     ╲       ___·
  b      ●╲__              b      ●──────────       b   ╲___●╱
             ──··· U
    0    t₁       → t        0    t₁       → t       0      t₁    → t
```

Ces croquis ne fixent pas d’échelle : dans le troisième, $U$ pourrait aussi être égal ou supérieur à $u_0$. Les deux tangentes en $t_1$ se construisent avec les pentes de Q4 ; si $U\ne b$, le deuxième arc n’atteint pas son niveau limite à un temps fini.

**I.C — Énergie emmagasinée**

### Q6
> [!INDICATION]
> Reconnaître dans l’intégrale la dérivée d’un carré, plutôt que de remplacer $u$ par une exponentielle.

#### Solution

Sur la première phase, une primitive de $Cuu'$ est $Cu^2/2$. L’expression intégrale donne donc

$$E(t_1)-E(0)=\frac{C}{2}\bigl(u(t_1)^2-u_0^2\bigr).$$

Le terme en $u_0^2$ se compense avec l’énergie initiale. La tension étant divisée par dix, l’énergie est divisée par cent :

$$\boxed{E(t_1)=\frac{Cu_0^2}{200}.}$$

### Q7
> [!INDICATION]
> Repartir de l’énergie au raccord et évaluer la même primitive entre les nouvelles bornes.

#### Solution

Sur la seconde phase, l’intégrale mesure une **variation** d’énergie. Il faut donc lui ajouter l’énergie de Q6 :

$$\begin{aligned}
E(t)&=\frac{Cb^2}{2}+\frac C2\bigl(u(t)^2-b^2\bigr)\\
&=\frac C2 u(t)^2.
\end{aligned}$$

**L’énergie s’exprime par la même fonction de la tension sur les deux phases**, même si les dérivées de la tension au raccord diffèrent.

### Q8
> [!INDICATION]
> Utiliser la limite déjà déterminée pour la tension : il n’est pas nécessaire de recalculer une intégrale impropre.

#### Solution

La tension tend vers $U$. La fonction $s\mapsto Cs^2/2$ étant continue en $U$, on peut passer à la limite dans la formule de Q7 :

$$\boxed{\lim_{t\to+\infty}E(t)=\frac12 CU^2.}$$

## Partie II — La méthode d’Euler

L’équation scalaire sera étudiée à trois échelles : un pas de longueur $h$, un temps final $T$ fixé atteint en $N$ pas, puis une infinité de pas à $h$ fixé. Les préliminaires fournissent les comparaisons et limites utiles aux deux premières échelles.

**II.A — Résultats préliminaires**

**II.A.1)**

### Q9
> [!INDICATION]
> Étudier les variations de la différence entre les deux membres.

#### Solution

Posons $g(x)=e^{-x}-1+x$. Sa dérivée est $1-e^{-x}$ : elle est strictement négative à gauche de zéro et strictement positive à droite. Le minimum sur $\mathbb R$ est atteint uniquement en zéro et vaut $g(0)=0$. Par suite,

$$\boxed{e^{-x}\ge1-x,}$$

et l’inégalité est stricte dès que $x\ne0$.

### Q10
> [!INDICATION]
> Chercher la pente de la courbe exponentielle au point d’égalité de Q9.

#### Solution

La courbe $c$ d’équation $y=e^{-x}$ passe par $(0,1)$ avec une pente $-1$. La droite $d$ d’équation $y=1-x$, que l’on trace grâce aux points $(0,1)$ et $(1,0)$, est donc sa tangente en zéro. **À toute abscisse, l’ordonnée sur $c$ est supérieure ou égale à l’ordonnée sur $d$.** Le contact en $(0,1)$ est le seul point d’égalité.

```text
 2,5  d     c        │
 2,0       d  c      │
 1,5            dc   │
 1,0                 ●
 0,5                 │    d c
0,25                 │       d     c
   0  ───────────────┼─────────d────────────→ x
−0,5                 │              d
                     0         1
```

> [!METHODE]
> Une fonction dérivable convexe est au-dessus de ses tangentes. Ici la dérivée seconde $e^{-x}$ est strictement positive : cette lecture géométrique fournit aussi une démonstration de Q9.

**II.A.2)**

### Q11
> [!INDICATION]
> Faire apparaître au numérateur la différence de deux valeurs du logarithme.

#### Solution

On peut retrancher $\ln 1$ au numérateur sans changer sa valeur. On obtient le taux d’accroissement de $\ln$ en $1$, avec un incrément $\varepsilon$ non nul suffisamment petit pour que $1+\varepsilon>0$. Comme $(\ln)'(1)=1$,

$$\boxed{\lim_{\varepsilon\to0}\frac{\ln(1+\varepsilon)}{\varepsilon}=1.}$$

### Q12
> [!INDICATION]
> Regrouper les deux inégalités à l’aide d’une valeur absolue, puis choisir un entier strictement positif assez grand.

#### Solution

Pour obtenir $|x/n|\le1/2$, il suffit que $n\ge2|x|$ et que $n>0$. Le rang

$$N=\max\bigl(1,\lceil 2|x|\rceil\bigr)$$

convient. Pour tous les entiers $n\ge N$, il donne bien $-1/2\le x/n\le1/2$. Le maximum avec $1$ permet notamment de traiter $x=0$ sans introduire $n=0$.

### Q13
> [!INDICATION]
> Vérifier d’abord les domaines du logarithme et du quotient. Ensuite, adapter le dénominateur à celui de Q11, si $x$ le permet.

#### Solution

Pour $n\ge N$, on a $1+x/n\ge1/2>0$. Le logarithme existe et le dénominateur $1/n$ ne s’annule pas. Si $x\ne0$, on écrit

$$n\ln(1+x/n)=x\,\frac{\ln(1+x/n)}{x/n}.$$

La fraction tend vers $1$ par Q11 puisque $x/n\to0$. Si $x=0$, le terme initialement proposé est nul pour tout $n\ge N$. Dans les deux cas,

$$\boxed{\lim_{n\to\infty}\frac{\ln(1+x/n)}{1/n}=x.}$$

### Q14
> [!INDICATION]
> Transformer la puissance en exponentielle pour faire apparaître la suite étudiée à la question précédente.

#### Solution

À partir du rang $N$, la base $1+x/n$ est strictement positive, ce qui autorise l’écriture

$$\left(1+\frac xn\right)^n=\exp\bigl(n\ln(1+x/n)\bigr).$$

La quantité dans l’exponentielle tend vers $x$. Par continuité,

$$\boxed{\left(1+\frac xn\right)^n\longrightarrow e^x.}$$

> [!PIEGE]
> La base tend vers $1$, mais l’exposant n’est pas fixé. Remplacer seulement la base par sa limite ferait perdre l’effet cumulé des $n$ facteurs.

**II.A.3)**

### Q15
> [!INDICATION]
> Repérer au numérateur l’opposé du dénominateur. Une simplification permet de se contenter d’un équivalent du premier ordre.

#### Solution

Pour $x\ne0$, le dénominateur ne s’annule pas. En séparant le terme $x$ du numérateur, il vient

$$\frac{e^{-x}-1+x}{1-e^{-x}}=\frac{x}{1-e^{-x}}-1.$$

Or $(1-e^{-x})/x$ tend vers $1$ par dérivabilité en zéro. Son inverse tend également vers $1$. **La limite cherchée est donc nulle.**

**II.B — Schéma d’approximation par la méthode d’Euler**

### Q16
> [!INDICATION]
> Reprendre la résolution de l’équation homogène de la partie I et utiliser la valeur initiale.

#### Solution

La dérivée de $e^{\lambda t}f(t)$ est nulle, donc cette fonction est constante. En zéro, sa valeur est $c$. Ainsi,

$$\boxed{f(t)=ce^{-\lambda t}\qquad (t\in[0,T]).}$$

Cette expression donne une référence exacte pour contrôler les valeurs calculées par le schéma.

### Q17
> [!INDICATION]
> Utiliser la forme d’une équation de droite qui fait intervenir un point connu et la pente.

#### Solution

Pour un point $(t,y)$ de $D_n$, le déplacement vertical à partir de $(t_n,y_n)$ est le produit de la pente $-\lambda y_n$ par le déplacement horizontal $t-t_n$. Une équation cartésienne est donc

$$\boxed{y-y_n=-\lambda y_n(t-t_n).}$$

### Q18
> [!INDICATION]
> Dans l’équation de la droite, se placer à l’abscisse du nœud suivant.

#### Solution

Au point cherché, $t-t_n=h$. L’accroissement d’ordonnée est donc $-\lambda h y_n$. En le rajoutant à $y_n$, on trouve

$$\boxed{y_{n+1}=(1-\lambda h)y_n.}$$

> [!METHODE]
> Un pas d’Euler **explicite** utilise la pente calculée avec l’ordonnée déjà connue, ici $y_n$. Il n’y a pas d’équation à résoudre pour obtenir l’ordonnée suivante.

### Q19
> [!INDICATION]
> Construire trois pas de Q18 sans arrondir. Calculer séparément les quatre ordonnées de la solution exacte.

> [!INDICATION]
> Deux points numériques consécutifs déterminent une des droites demandées. Prolonger ces droites dans le même repère que la courbe exacte.

#### Solution

On a $t_n=n/10$, $y_0=1$ et la raison d’un pas est $1-1/10=0{,}9$. Pour le tracé de la solution exacte, on utilise $f(t)=e^{-t}$. Les abscisses et les deux séries d’ordonnées sont :

| $n$ | Abscisse $t_n$ | Ordonnée d’Euler $y_n$ | Ordonnée exacte $e^{-t_n}$ arrondie |
|---:|---:|---:|---:|
| 0 | 0,000 | 1,000 | 1,000 |
| 1 | 0,100 | 0,900 | 0,905 |
| 2 | 0,200 | 0,810 | 0,819 |
| 3 | 0,300 | 0,729 | 0,741 |

Pour chaque $D_n$, la pente est l’opposé de l’ordonnée numérique de départ. En appliquant Q17 à ces données, les équations à tracer sont

$$\begin{aligned}
D_0 &: y=1-t,\\
D_1 &: y=0{,}990-0{,}900t,\\
D_2 &: y=0{,}972-0{,}810t.
\end{aligned}$$

Voici les quatre tracés sur un seul repère. Les chiffres désignent les droites, `f` la solution, `*` une superposition à la résolution du dessin. Les quatre repères `B` marquent les positions des couples de points du tableau ; celui-ci permet de distinguer leurs ordonnées au millième.

```text
   y
1,00 │B
0,95 │2 *
0,90 │    B
0,85 │      *
0,80 │        B f
0,75 │          * B
0,70 │            * *
0,65 │              0 * f
0,60 │                0 * f f
0,55 │                  0 * 2 f
0,50 │                    0 1 2 f f
0,45 │                      0 1 2   f f f
0,40 │                        0 1 2       f f
0,35 │                          0 1 2         f
0,30 │                            0 1 2 2
0,25 │                              0 1 1 2
0,20 │                                0   1 2
0,15 │                                  0   1 2
0,10 │                                    0   1
0,05 │                                      0
0,00 └────────────────────────────────────────0 → t
      0       0,2     0,4     0,6     0,8     1
```

À chaque abscisse $t_1,t_2,t_3$ de ce maillage, le point numérique est **au-dessous** du point exact : en effet, $0{,}9<e^{-0{,}1}$ d’après Q9, et on compare les puissances de ces deux nombres positifs.

> [!PIEGE]
> Seule $D_0$ est la tangente à la solution exacte au nœud de départ correspondant. Pour $D_1$ et $D_2$, la pente et le point de départ utilisent **l’ordonnée numérique**, non l’ordonnée exacte.

### Q20
> [!INDICATION]
> Identifier le facteur multiplicatif d’un pas, puis compter les pas depuis le rang zéro.

#### Solution

À pas $h$ fixé, la récurrence de Q18 est géométrique, de raison $1-\lambda h$. Il faut $n$ multiplications pour passer de $y_0=c$ à $y_n$. D’où

$$\boxed{y_n=c(1-\lambda h)^n.}$$

Au rang zéro, le facteur de puissance zéro vaut $1$ ; la formule couvre aussi le cas où la raison est nulle.

### Q21
> [!INDICATION]
> Au dernier nœud, exprimer le pas en fonction du nombre de pas avant de prendre la limite.

#### Solution

Le temps final est toujours $T$, quelle que soit la finesse du maillage. L’expression de Q20 au dernier rang est donc

$$y_N=c\left(1-\frac{\lambda T}{N}\right)^N.$$

C’est précisément la puissance de Q14, avec le réel fixé $x=-\lambda T$. On en déduit

$$\boxed{y_N\longrightarrow c e^{-\lambda T}=f(T).}$$

> [!METHODE]
> Ici, $N$ augmente **et** $h=T/N$ diminue. Ce n’est pas la limite, à raison fixée, d’une seule suite géométrique : c’est la convergence de l’approximation au même instant physique $T$.

**II.C — Étude de l’erreur de consistance du schéma d’approximation**

### Q22
> [!INDICATION]
> Injecter la solution exacte aux deux instants et isoler le facteur associé à la durée d’un pas.

#### Solution

Le défaut demandé compare $f(t_n)$ au résultat d’un pas numérique **démarrant de la valeur exacte** $f(t_{n-1})$. Entre ces deux instants, la solution exacte est multipliée par $e^{-\lambda h}$, contre $1-\lambda h$ pour Euler. La différence des multiplicateurs donne

$$\boxed{\varepsilon_n(h)=c e^{-\lambda t_{n-1}}\bigl(e^{-\lambda h}-1+\lambda h\bigr).}$$

### Q23
> [!INDICATION]
> Rechercher si le cas d’égalité de Q9 est possible avec l’argument considéré.

#### Solution

L’argument $\lambda h$ est strictement positif. D’après Q9, on a alors $e^{-\lambda h}>1-\lambda h$. Le facteur entre parenthèses de Q22 est donc positif au sens strict. Il en va de même du facteur exponentiel extérieur. **Le produit étudié est strictement positif** ; c’est seulement lorsqu’on le multiplie par $c$ que le signe peut changer.

### Q24
> [!INDICATION]
> Après passage à la valeur absolue, chercher quel facteur dépend encore de $n$.

> [!INDICATION]
> Énumérer les exposants du premier et du dernier terme avant d’utiliser la somme géométrique.

#### Solution

La Q23 permet d’enlever les valeurs absolues sur tous les facteurs autres que $c$. Posons $q=e^{-\lambda h}$, qui appartient à $]0,1[$. Comme $t_{n-1}=(n-1)h$, la somme qui reste après factorisation est

$$\begin{aligned}
\sum_{n=1}^{N}e^{-\lambda t_{n-1}}
&=\sum_{k=0}^{N-1}q^k\\
&=\frac{1-q^N}{1-q}.
\end{aligned}$$

Dans cette expression, $q^N=e^{-\lambda T}$. On obtient donc exactement

$$\boxed{\varepsilon(h)=|c|\bigl(e^{-\lambda h}-1+\lambda h\bigr)\frac{1-e^{-\lambda T}}{1-e^{-\lambda h}}.}$$

### Q25
> [!INDICATION]
> Regrouper les termes dépendant de $h$ pour retrouver un quotient des préliminaires.

#### Solution

Le facteur $|c|(1-e^{-\lambda T})$ est constant lorsqu’on raffine le maillage. Il multiplie le quotient

$$\frac{e^{-\lambda h}-1+\lambda h}{1-e^{-\lambda h}}.$$

Quand $h=T/N\to0$, on peut appliquer Q15 à $x=\lambda h$. Le quotient tend vers zéro et l’on obtient $\boxed{\lim_{h\to0}\varepsilon(h)=0}$. C’est la **consistance** au sens de l’énoncé.

> [!METHODE]
> Un contrôle de l’ordre de grandeur explique cette limite : $e^{-x}-1+x=x^2/2+o(x^2)$ en zéro. Chaque défaut de Q22 est donc en $O(h^2)$, uniformément sur les nœuds puisque $e^{-\lambda t_{n-1}}\le1$. Il y a $T/h$ défauts à additionner, d’où une somme en $O(h)$.

**II.D — Étude de la stabilité du schéma d’approximation**

On change maintenant de limite : on **fixe $h>0$** et on peut effectuer autant de pas que l’on veut. L’erreur étudiée est celle entre deux calculs numériques, dont l’un subit une perturbation constante $\eta$ à chaque pas.

**II.D.1)**

### Q26
> [!INDICATION]
> Revenir à la définition de $a$ pour examiner le dénominateur de $r$.

#### Solution

Le dénominateur $1-a$ vaut $\lambda h$. Les deux facteurs étant strictement positifs, ce dénominateur ne s’annule pas. Ainsi, $\boxed{r=\eta/(\lambda h)}$ existe pour tout pas autorisé.

### Q27
> [!INDICATION]
> Soustraire les récurrences du calcul perturbé et du calcul non perturbé au même rang.

#### Solution

Le terme calculé avec perturbation contient $az_n+\eta$ ; le terme sans perturbation est $ay_n$. Leur différence au rang suivant est donc $a(z_n-y_n)+\eta$. Avec la notation d’erreur du sujet,

$$\boxed{u_{n+1}=a u_n+\eta,\qquad u_0=z_0-y_0.}$$

### Q28
> [!INDICATION]
> Chercher le rôle de $r$ dans la récurrence affine : quelle équation vérifierait une erreur constante ?

> [!INDICATION]
> Soustraire cette équation à la récurrence avant d’itérer.

#### Solution

Une erreur stationnaire doit vérifier $r=ar+\eta$, ce qui est bien le cas du $r$ de Q26. Par différence,

$$u_{n+1}-r=a(u_n-r).$$

L’écart $v_n=u_n-r$ est donc géométrique de raison $a$. Sa valeur initiale est $z_0-y_0-r$, ce qui donne

$$\boxed{v_n=a^n\left(z_0-y_0-\frac{\eta}{1-a}\right).}$$

Pour revenir à l’erreur elle-même, il reste à rétablir la valeur stationnaire :

$$\boxed{u_n=\frac{\eta}{1-a}+a^n\left(z_0-y_0-\frac{\eta}{1-a}\right).}$$

> [!METHODE]
> Translater une récurrence affine par son point fixe la rend linéaire. La même opération fonctionnera en dimension deux, même lorsque le multiplicateur sera une matrice.

**II.D.2)**

### Q29
> [!INDICATION]
> Étudier le module des puissances de $a$. Dans la preuve de nécessité, utiliser l’hypothèse sur la valeur initiale.

#### Solution

D’après Q28, la différence $u_n-r$ vaut $a^n(u_0-r)$. Si $|a|\le1$, on dispose pour tout $n$ de la borne

$$|u_n|\le |r|+|u_0-r|.$$

Si au contraire $|a|>1$, le nombre $|a|^n$ tend vers $+\infty$. Comme $|u_0-r|>0$, le module de l’écart à $r$ tend vers $+\infty$, ce qui est incompatible avec une suite $(u_n)$ bornée. On a donc **l’équivalence avec $|a|\le1$**.

> [!PIEGE]
> À la frontière $a=-1$, l’erreur peut alterner entre deux valeurs. Elle ne converge alors pas, mais elle est bien **bornée** : il ne faut pas demander $|a|<1$.

### Q30
> [!INDICATION]
> Traduire le critère en inégalités sur $\lambda h$. Pour vérifier la nécessité, distinguer « une valeur de $\eta$ » et « toute valeur de $\eta$ ».

#### Solution

Si $|1-\lambda h|\le1$, la borne de Q29 est valable quelle que soit $\eta$, même si l’erreur est initialement au point fixe. Inversement, si le module dépasse $1$, seule la valeur $\eta=(1-a)u_0$ placerait exactement l’erreur initiale au point fixe. Il existe donc une perturbation non nulle pour laquelle l’erreur n’est pas bornée.

L’encadrement $-1\le1-\lambda h\le1$ donne $0\le\lambda h\le2$. Les paramètres étant strictement positifs, la condition nécessaire et suffisante est

$$\boxed{0<h\le2/\lambda.}$$

Cette stabilité est **conditionnelle** : la borne supérieure sur le pas dépend du coefficient de l’équation. L’inclusion du pas frontière utilise ici le modèle de perturbation constante.

**II.D.3 — Exemple**

### Q31
> [!INDICATION]
> Comparer le pas choisi au seuil de Q30, puis vérifier que l’erreur initiale n’est pas le point fixe exceptionnel.

#### Solution

Pour $\lambda=100$, le seuil est $2/100$. Prenons $\boxed{h=3/100}$. Le facteur numérique est alors $a=-2$. La solution exacte prolongée aux temps positifs donne $f(t_n)=e^{-3n}$, suite bornée par $1$ en valeur absolue.

Puisque $z_0=y_0$, l’erreur initiale vaut zéro ; en revanche, $r=\eta/3$ n’est pas nul. La formule de Q28 devient

$$u_n=\frac{\eta}{3}\bigl(1-(-2)^n\bigr).$$

Son module n’est pas borné. La décroissance de la solution physique ne suffit donc pas à garantir la stabilité du calcul.

## Partie III — Étude de la stabilité d’un schéma numérique dans le cas d’un système différentiel

La matrice du système admet une base propre orthonormée. On va garder cette base pour trois opérations différentes : résoudre le système diagonal, inverser la matrice d’un pas et étudier les effets d’une répétition de ce pas.

**III.A — Étude d’un système différentiel**

**III.A.1)**

### Q32
> [!INDICATION]
> Écrire une ligne de la matrice pour chaque composante de la dérivée, dans l’ordre où les inconnues figurent dans $Y$.

#### Solution

Dans la première équation, les coefficients de $y_1$ et $y_2$ sont respectivement $-3/2$ et $1/2$. Dans la deuxième, ils sont $1/2$ et $-3/2$. Le produit de la matrice suivante par la colonne $Y$ restitue donc $Y'$ :

$$A=\frac12\begin{pmatrix}-3&1\\1&-3\end{pmatrix}.$$

### Q33
> [!INDICATION]
> Chercher un théorème applicable à la seule lecture des coefficients de la matrice.

#### Solution

Les coefficients de $A$ sont réels et la matrice est symétrique. Le **théorème spectral** affirme qu’une telle matrice est diagonalisable sur $\mathbb R$, et même que l’on peut choisir une base propre orthonormée. Aucun calcul de déterminant n’est nécessaire.

### Q34
> [!INDICATION]
> Le théorème spectral justifie l’orthogonalité du changement de base, mais il reste à identifier les valeurs à inscrire sur la diagonale.

> [!INDICATION]
> Comparer l’action de la matrice sur deux composantes égales, puis sur deux composantes opposées.

#### Solution

Posons $p=\begin{pmatrix}1\\1\end{pmatrix}$ et $m=\begin{pmatrix}1\\-1\end{pmatrix}$. Le produit par $A$ donne

$$\begin{aligned}
Ap&=-p,\\
Am&=-2m.
\end{aligned}$$

Les vecteurs $p$ et $m$ sont non nuls et orthogonaux. Une fois normalisés, ils constituent une base orthonormée de $\mathbb R^2$. En prenant ces vecteurs normalisés comme colonnes de $P$, **dans cet ordre**, on obtient $P\in O_2(\mathbb R)$ et

$$\boxed{P^{-1}AP=D.}$$

L’ordre est utile : la première valeur affichée sur la diagonale de $D$ est $-1$, et non $-2$.

### Q35
> [!INDICATION]
> Écrire séparément les deux équations du système diagonal. Combien de constantes indépendantes faut-il introduire ?

#### Solution

La première équation $x'_1=-x_1$ donne $x_1(t)=\alpha e^{-t}$. La seconde $x'_2=-2x_2$ donne $x_2(t)=\beta e^{-2t}$. Faute de condition initiale, $\alpha$ et $\beta$ sont deux réels arbitraires. On obtient toutes les solutions sur $\mathbb R$ :

$$X(t)=\begin{pmatrix}\alpha e^{-t}\\\beta e^{-2t}\end{pmatrix}.$$

> [!METHODE]
> Pour revenir au système de matrice $A$, on pose $Y=PX$. La matrice $P$ est constante : dériver ce changement d’inconnue n’introduit pas de terme supplémentaire.

**III.A.2)**

### Q36
> [!INDICATION]
> Écrire $I_2-hA$ dans la base qui diagonalise $A$, puis appliquer le critère d’inversibilité d’une matrice diagonale.

#### Solution

Le changement de base laisse l’identité inchangée. Il remplace $A$ par $D$, d’où

$$P^{-1}(I_2-hA)P=\begin{pmatrix}1+h&0\\0&1+2h\end{pmatrix}.$$

Pour $h>0$, aucun des deux coefficients diagonaux n’est nul. Cette matrice est inversible ; par similitude, **$I_2-hA$ l’est aussi**.

### Q37
> [!INDICATION]
> Conserver la même base pour passer à l’inverse, puis à la puissance.

#### Solution

Dans la base propre, $B_h$ est l’inverse de la matrice diagonale de Q36. Notons ses coefficients diagonaux

$$\begin{aligned}
q_1&=(1+h)^{-1},\\
q_2&=(1+2h)^{-1}.
\end{aligned}$$

Dans un produit de $n$ matrices $B_h$, les changements de base intérieurs se simplifient car $P^{-1}P=I_2$. La puissance dans la base propre est donc la puissance de la diagonale :

$$P^{-1}B_h^nP=\begin{pmatrix}(1+h)^{-n}&0\\0&(1+2h)^{-n}\end{pmatrix}.$$

Il s’agit bien d’une **similitude**, avec la même matrice $P$ pour tout $n$. Pour $n=0$, les deux membres sont l’identité.

### Q38
> [!INDICATION]
> Suivre, dans la base propre, le devenir de chacune des coordonnées d’un vecteur fixé.

#### Solution

Soient $\xi_1,\xi_2$ les coordonnées de $U$ dans la base propre. Les coordonnées de $B_h^nU$ dans cette base sont $q_1^n\xi_1$ et $q_2^n\xi_2$. Pour tout pas $h>0$, les deux raisons sont strictement comprises entre $0$ et $1$ ; les deux coordonnées tendent donc vers zéro. Cela donne la convergence vectorielle

$$\boxed{\lim_{n\to\infty}B_h^nU=0_{\mathbb R^2}.}$$

On peut aussi contrôler la taille du vecteur : l’orthonormalité de la base et $0<q_2\le q_1<1$ donnent $\|B_h^nU\|_2\le q_1^n\|U\|_2$.

**III.B — Méthode d’Euler**

### Q39
> [!INDICATION]
> Identifier le taux d’accroissement de chaque composante en prenant $t$ comme point fixe. À l’extrémité de l’intervalle, examiner les incréments admissibles.

#### Solution

Pour $h\ne0$ tel que $t-h\in[0,T]$, on peut écrire

$$\frac{F(t)-F(t-h)}{h}=\frac{F(t-h)-F(t)}{-h}.$$

Chaque composante de $F$ est dérivable puisqu’elle est composante d’une solution du système. Les deux quotients scalaires tendent donc vers les deux composantes de $F'(t)$ ; en $t=T$, il s’agit de la dérivée à gauche. La limite existe ainsi dans $\mathbb R^2$ et l’équation différentielle donne sa valeur :

$$\boxed{\lim_{h\to0}\frac{F(t)-F(t-h)}{h}=AF(t).}$$

### Q40
> [!INDICATION]
> Au rang $n+1$, regrouper tous les termes contenant le vecteur inconnu du nouveau pas.

#### Solution

Le schéma évalue la dérivée à l’extrémité d’arrivée. En multipliant par $h$, puis en regroupant les termes, on obtient successivement

$$\begin{aligned}
Y_{n+1}-Y_n&=hAY_{n+1},\\
(I_2-hA)Y_{n+1}&=Y_n.
\end{aligned}$$

La matrice de gauche est inversible par Q36 et son inverse est précisément $B_h$. Il vient donc

$$\boxed{Y_{n+1}=B_hY_n\qquad (0\le n<N).}$$

> [!PIEGE]
> Avec $AY_n$ à la place de $AY_{n+1}$ dans la première ligne, on obtiendrait **Euler explicite**, de matrice $I_2+hA$. Ici la présence du vecteur à calculer dans le membre de droite explique l’inversion : c’est **Euler implicite**.

### Q41
> [!INDICATION]
> Composer les applications correspondant à plusieurs pas en tenant compte de la constance de la matrice.

#### Solution

Un pas donne $Y_1=B_hY_0$ ; un deuxième donne $Y_2=B_h^2Y_0$. En appliquant Q40 au rang suivant, chaque pas ajoute à gauche un facteur $B_h$. Par récurrence jusqu’au dernier nœud,

$$\boxed{Y_N=B_h^N Y_0.}$$

### Q42
> [!INDICATION]
> Reprendre la soustraction de Q27, cette fois pour des vecteurs.

#### Solution

La même matrice agit sur les deux suites. Lorsque l’on retranche $Y_{n+1}$ de $Z_{n+1}$, la linéarité permet donc de factoriser $B_h$ devant $Z_n-Y_n$. Seul le calcul perturbé apporte le terme supplémentaire $V$. Ainsi,

$$\boxed{U_{n+1}=B_hU_n+V.}$$

### Q43
> [!INDICATION]
> Quelle valeur propre de $B_h$ empêcherait l’inversibilité de $I_2-B_h$ ?

#### Solution

Dans la base propre de Q37, $I_2-B_h$ est diagonale. Les deux coefficients sont

$$\begin{aligned}
1-q_1&=\frac{h}{1+h},\\
1-q_2&=\frac{2h}{1+2h}.
\end{aligned}$$

Ils sont strictement positifs pour $h>0$. **L’inverse de $I_2-B_h$ existe** : autrement dit, $1$ n’est pas valeur propre de $B_h$.

### Q44
> [!INDICATION]
> Réécrire la définition de $U_\infty$ sans inverse et la comparer à la relation de Q42.

#### Solution

En multipliant par $I_2-B_h$, on obtient $(I_2-B_h)U_\infty=V$. Cette égalité signifie que $U_\infty$ est un point fixe de l’application $U\mapsto B_hU+V$. On peut donc soustraire $U_\infty=B_hU_\infty+V$ de la récurrence de l’erreur. La perturbation s’élimine :

$$\boxed{U_{n+1}-U_\infty=B_h(U_n-U_\infty).}$$

### Q45
> [!INDICATION]
> Itérer la récurrence homogène sur l’écart, puis exprimer de nouveau l’erreur elle-même.

#### Solution

L’écart initial au point fixe est $U_0-U_\infty$. La Q44 montre qu’après $n$ itérations cet écart est devenu $B_h^n(U_0-U_\infty)$. Par conséquent,

$$U_n=U_\infty+B_h^n(U_0-U_\infty).$$

En regroupant les termes appliqués au même vecteur, on obtient la forme demandée :

$$\boxed{U_n=(I_2-B_h^n)U_\infty+B_h^nU_0.}$$

### Q46
> [!INDICATION]
> Appliquer le résultat de Q38 au vecteur initial d’écart au point fixe. Quelle propriété de toute suite convergente permet alors de conclure ?

#### Solution

À $h>0$ et $V$ fixés, $U_\infty$ est un vecteur bien défini par Q43. L’écart $U_0-U_\infty$ est un vecteur constant auquel s’applique Q38. La Q45 donne ainsi

$$\boxed{U_n\longrightarrow U_\infty=(I_2-B_h)^{-1}V.}$$

En particulier, les deux coordonnées de $U_n$ sont des suites réelles convergentes et donc bornées. **La stabilité demandée vaut pour tout $V$ et tout $h>0$**, sans restriction supérieure sur le pas.

> [!PIEGE]
> Stabilité ne signifie pas disparition de l’erreur : si $V\ne0$, l’erreur limite n’est pas nulle. La bornitude est affirmée en fonction de $n$ pour chaque pas fixé ; la valeur limite peut dépendre de ce pas.

## Bilan

| Propriété étudiée | Ce que l’on fait varier | Ce que démontre le sujet |
|---|---|---|
| Convergence au temps final | On fixe $T$ et on raffine le maillage. | Pour Euler explicite, $y_N\to f(T)$. |
| Consistance | On insère la solution exacte à chaque pas du maillage. | La somme des modules des défauts tend vers zéro. |
| Stabilité vis-à-vis d’une perturbation constante | On fixe le pas et on laisse croître le nombre d’itérations. | L’erreur reste bornée sous une condition de pas en II, pour tout pas positif en III. |

Deux méthodes se transposent. **Soustraire un équilibre** transforme l’équation de charge, puis chacune des deux récurrences affines d’erreur, en une équation homogène. **Choisir la base propre** transforme le problème matriciel en deux problèmes scalaires : pour savoir ce qui subsiste après de nombreux pas, il suffit alors d’examiner les puissances de deux nombres.
