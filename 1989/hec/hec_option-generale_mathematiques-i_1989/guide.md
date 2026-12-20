# HEC Option générale — Mathématiques I 1989 · Corrigé guidé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | GPT-6.2 Astra | max · vitesse non renseignée | non renseignée | — |
| Révision | Claude Haiku 5.5 | max · standard | 20/12/2026 | [voir le diff](https://github.com/knoel99/corriges-concours/commit/d3d9c063f668b31822ba8801d8a97719ba0b5105#diff-f20cbffb55e0e587825e8dcc0b6543bb793528e857cfde5f8c43d53ce52aa0de) |

## Présentation du sujet

Comment passer d'une somme de fractions, $\sum_{p=1}^{\infty}1/p^{2k}$, à une expression contenant $\pi^{2k}$ ? L'idée de l'épreuve est de produire le facteur $1/p^2$ par **deux intégrations par parties** contre $\cos(2\pi px)$. On somme ensuite les intégrales jusqu'à un rang fini $n$. Une identité trigonométrique permet de déterminer ce qui subsiste quand $n$ tend vers l'infini.

- **Préliminaire (Q1).** Un même encadrement prouve la convergence et servira, à la fin de chaque partie, à estimer le reste.
- **Partie I (Q2 à Q12).** Le calcul de $S_2$ fournit le modèle. L'étude de fonction du début a un but précis : justifier une intégration par parties jusqu'aux bornes $0$ et $1$.
- **Partie II.A (Q13 à Q19).** On construit des polynômes dont la dérivation abaisse l'indice. La difficulté est de comprendre comment sont fixées les constantes d'intégration.
- **Partie II.B (Q20 à Q27).** On reprend la partie I avec ces polynômes. Il faut distinguer le terme constant qui disparaît contre un cosinus de celui qui subsiste dans une intégrale sans oscillation.

**Organisation du travail.** Les questions de télescopage, le calcul de $I_p$ et les premiers polynômes sont abordables indépendamment d'un tracé parfait en I.1 (d). Il est utile de garder visibles les résultats de I.2 et I.4 (a) pour la seconde partie. L'épreuve interdit la calculatrice ; les algorithmes ci-dessous explicitent les additions qui fournissent les tableaux numériques.

## Préliminaire

On note $S_{2k}(n)$ la somme jusqu'au rang $n$ inclus. Son reste $R_{2k}(n)$ commencera donc au rang $n+1$.

### Q1
> [!INDICATION]
> Chercher une fonction dont la dérivée soit $-t^{-2k}$. Comment encadrer sa variation entre deux entiers consécutifs ?

> [!INDICATION]
> Pour majorer la somme partielle, isoler son premier terme. Les termes suivants se comparent à des différences dont la somme est télescopique.

#### Solution

Posons $F_k(t)=t^{1-2k}/(2k-1)$ pour $t>0$. Par le théorème des accroissements finis, il existe $c_p\in]p,p+1[$ tel que
$$F_k(p)-F_k(p+1)=-F_k'(c_p).$$
La valeur à droite est $c_p^{-2k}$. La fonction $t\mapsto t^{-2k}$ étant décroissante, on obtient l'encadrement demandé :
$$\boxed{\frac{1}{(p+1)^{2k}}\le
\frac{1}{2k-1}\left(\frac{1}{p^{2k-1}}-\frac{1}{(p+1)^{2k-1}}\right)
\le \frac{1}{p^{2k}}.}\tag{0}$$

Pour majorer $\sum_{p=2}^n p^{-2k}$, on utilise la partie **gauche** de (0), avec l'indice variant de $1$ à $n-1$. Les termes centraux se simplifient deux à deux :
$$\sum_{p=2}^n\frac1{p^{2k}}\le F_k(1)-F_k(n).$$
En ajoutant le premier terme, qui vaut $1$, on voit que les sommes partielles sont majorées par $1+F_k(1)$. Comme elles sont croissantes, elles convergent. Leur limite vérifie
$$\boxed{S_{2k}\le 1+\frac1{2k-1}.}$$

> [!METHODE]
> Conserver la forme « différence $F_k(p)-F_k(p+1)$ ». Le calcul de la somme à partir de $p=n$, plutôt qu'à partir de $p=1$, donnera une information sur le reste et non plus sur la somme totale.

## Partie I

On abrège le facteur polynomial en posant $h(x)=(x^2-x)/2$. Il intervient avec deux facteurs trigonométriques différents : $f_1=h\cot(\pi\,\cdot)$ dans l'étude de régularité, puis $h(x)\cos(2\pi px)$ dans le calcul des intégrales.

### Q2
> [!INDICATION]
> Remplacer $x$ par $1-x$ séparément dans le trinôme et dans les deux fonctions qui constituent la cotangente.

#### Solution

**I.1 (a).** Le produit $x(x-1)$ ne change pas sous la substitution $x\mapsto 1-x$. Dans $\cot(\pi x)=\cos(\pi x)/\sin(\pi x)$, le sinus garde sa valeur et le cosinus prend la valeur opposée. Il en résulte
$$\boxed{f_1(1-x)=-f_1(x).}$$
Les deux points du graphe d'abscisses $x$ et $1-x$ ont donc pour milieu $(1/2,0)$ : c'est une **symétrie centrale**, et non une symétrie d'axe $x=1/2$. En particulier, $f_1(1/2)=0$.

### Q3
> [!INDICATION]
> En $0$, regrouper le facteur $x$ du polynôme avec la cotangente. À l'autre borne, éviter un deuxième calcul.

#### Solution

**I.1 (b).** Puisque $\sin(\pi x)\sim\pi x$ et $\cos(\pi x)\to 1$ en $0$, le produit $x\cot(\pi x)$ tend vers $1/\pi$. L'autre facteur de $f_1$, à savoir $(x-1)/2$, tend vers $-1/2$. Cela fixe la valeur à donner en $0$ ; la relation de Q2 fixe celle en $1$ :
$$\boxed{f_1(0)=-\frac{1}{2\pi},\qquad f_1(1)=\frac{1}{2\pi}.}$$
Le prolongement est continu sur tout $[0,1]$.

### Q4
> [!INDICATION]
> Dériver le produit sur l'intervalle ouvert. Aux bornes, éviter de faire tendre séparément vers leur limite des termes divergents de la dérivée.

> [!INDICATION]
> Étudier plutôt $u(x)=x\cot(\pi x)$ près de $0$. Pour la classe $C^1$, vérifier à la fois la dérivabilité en $0$ et la limite de $u'$.

#### Solution

**I.1 (c).** Sur $]0,1[$, la dérivée de la cotangente composée est $-\pi/\sin^2(\pi x)$. Comme $h'(x)=x-1/2$, on obtient
$$\boxed{f_1'(x)=\left(x-\frac12\right)\cot(\pi x)+\frac{\pi x(1-x)}{2\sin^2(\pi x)}.}$$

Prolongeons $u$ par $u(0)=1/\pi$. À l'aide de $\sin t=t+O(t^3)$ et $\cos t=1+O(t^2)$, on trouve $u(x)=1/\pi+O(x^2)$. Le taux d'accroissement de $u$ en $0$ tend ainsi vers $0$, d'où $u'(0)=0$. Il reste à vérifier la continuité de cette dérivée. Pour $x>0$ voisin de $0$,
$$u'(x)=\frac{\tfrac12\sin(2\pi x)-\pi x}{\sin^2(\pi x)}.$$
Le terme linéaire du numérateur s'annule : ce numérateur est $O(x^3)$, alors que le dénominateur équivaut à $\pi^2x^2$. Ainsi $u'(x)\to u'(0)$.

L'écriture $f_1(x)=(x-1)u(x)/2$ donne alors la classe $C^1$ au voisinage de $0$ et $f_1'(0)=1/(2\pi)$. Près de $1$ on utilise $f_1(x)=-f_1(1-x)$ : la composition est $C^1$, et les deux signes moins se compensent à la dérivation. **Ainsi $f_1\in C^1([0,1])$ et $f_1'(1)=f_1'(0)$.**

> [!PIEGE]
> Un développement limité à l'ordre un permet de lire la dérivée au point. À lui seul, il ne prouve pas que les dérivées aux points voisins tendent vers cette valeur.

### Q5
> [!INDICATION]
> Il suffit d'étudier les variations sur la moitié gauche. Y utiliser l'écriture de $f_1$ à l'aide de $u$ et comparer $\sin t$ à $t$ pour $t>0$.

> [!INDICATION]
> Outre les extrémités et le centre, choisir un point où la cotangente se calcule exactement. Reporter ensuite les points et les tangentes par symétrie.

#### Solution

**I.1 (d).** Sur $]0,1/2[$, on a $u(x)>0$. La formule de Q4 pour $u'$ montre que $u'(x)<0$, puisque $\sin(2\pi x)<2\pi x$. Or
$$2f_1'(x)=u(x)+(x-1)u'(x).$$
Les deux termes de droite sont positifs sur cet intervalle. Sur la moitié droite, $f_1'(x)=f_1'(1-x)>0$. Au centre, la formule de Q4 donne $f_1'(1/2)=\pi/8$.

La construction s'appuie donc sur les éléments suivants :

| Abscisse | $0$ | $1/4$ | $1/2$ | $3/4$ | $1$ |
|---|---:|---:|---:|---:|---:|
| Ordonnée | $-1/(2\pi)$ | $-3/32$ | $0$ | $3/32$ | $1/(2\pi)$ |
| Variation vers le point suivant | croît | croît | croît | croît | — |

Au point d'abscisse $1/4$, par exemple, $\cot(\pi/4)=1$, donc l'ordonnée est simplement $h(1/4)$. Les tangentes extrêmes ont la même pente $1/(2\pi)$ ; la tangente centrale, de pente $\pi/8$, est plus inclinée. Voici un croquis, avec des échelles distinctes sur les deux axes :

```text
  1/(2π) |                                    ...*
         |                                ....
    3/32 |                             .*.
         |                        .....
       0 +-------------------*-------------------- x
         |              .....
   -3/32 |         .*..
         |     ....
 -1/(2π) *....
         0         1/4       1/2       3/4       1
```

### Q6
> [!INDICATION]
> Pour faire apparaître $1/n$, prendre une primitive du sinus. Le facteur qui reste sous l'intégrale doit être majoré indépendamment de $n$.

#### Solution

**I.2.** Une primitive de $\sin(2\pi nx)$ est $-\cos(2\pi nx)/(2\pi n)$. Pour $f\in C^1([0,1])$, l'intégration par parties est valable sur le segment entier :
$$\int_0^1 f(x)\sin(2\pi nx)\,dx
=\frac{f(0)-f(1)}{2\pi n}+\frac1{2\pi n}\int_0^1 f'(x)\cos(2\pi nx)\,dx.$$
Le terme de bord n'est pas nécessairement nul : c'est le fait que les **cosinus** aux deux bornes valent $1$ qui permet de l'écrire ainsi. Par l'inégalité triangulaire et $|\cos|\le 1$,
$$\left|\int_0^1 f(x)\sin(2\pi nx)\,dx\right|
\le \frac{|f(0)-f(1)|+\int_0^1|f'(x)|\,dx}{2\pi n}.$$
Le numérateur est fini. En lui ajoutant $1$ et en divisant par $2\pi$, on obtient une constante $a$ **strictement positive**, indépendante de $n$, même si $f$ est constante. La majoration par $a/n$ entraîne
$$\boxed{\lim_{n\to\infty}\int_0^1 f(x)\sin(2\pi nx)\,dx=0.}$$

### Q7
> [!INDICATION]
> Dériver le polynôme à chaque intégration par parties. Examiner le terme de bord après chacune des deux opérations : ce ne sont pas les mêmes fonctions trigonométriques aux bornes.

#### Solution

**I.3.** Posons $\lambda=2\pi p$. Une première intégration par parties donne
$$I_p=-\frac1\lambda\int_0^1 h'(x)\sin(\lambda x)\,dx,$$
car la primitive du cosinus s'annule aux deux bornes. À la deuxième intégration, le terme de bord contient au contraire un cosinus :
$$I_p=\frac{h'(1)-h'(0)}{\lambda^2}
-\frac1{\lambda^2}\int_0^1 h''(x)\cos(\lambda x)\,dx.$$
La dernière intégrale est nulle : $h''$ est la constante $1$ et le cosinus effectue $p$ périodes entières sur $[0,1]$. Comme $h'(x)=x-1/2$, la différence des dérivées aux bornes vaut $1$. Finalement,
$$\boxed{I_p=\frac{1}{(2\pi p)^2}.}$$

> [!METHODE]
> C'est la différence $h'(1)-h'(0)$ qui produit ici le numérateur non nul. En partie II, la même formule servira avec des polynômes dont les dérivées ont, cette fois, des valeurs égales aux deux bornes.

### Q8
> [!INDICATION]
> Après multiplication par $\sin(\pi x)$, transformer chaque produit sinus-cosinus en différence de deux sinus. Observer les indices de deux termes successifs.

#### Solution

**I.4 (a).** Écrivons $t=\pi x$. La formule d'addition donne
$$2\sin t\cos(2pt)=\sin((2p+1)t)-\sin((2p-1)t).$$
Dans la somme en $p$, le premier sinus au rang $p$ est exactement celui qui sera retranché au rang $p+1$. Il reste donc
$$2\sin t\sum_{p=1}^n\cos(2pt)=\sin((2n+1)t)-\sin t.$$
Pour faire apparaître l'angle $2nt$, on développe $\sin(2nt+t)$. Puisque $0<t<\pi$, on peut diviser par $\sin t$ :
$$\boxed{2\sum_{p=1}^n\cos(2\pi px)=\cot(\pi x)\sin(2\pi nx)+\cos(2\pi nx)-1.}$$

### Q9
> [!INDICATION]
> Faire apparaître les $I_p$ dans le membre de gauche en choisissant le bon multiplicateur. Quel produit du membre de droite a déjà été prolongé aux bornes ?

#### Solution

**I.4 (b).** On multiplie les deux membres de Q8 par $h(x)/2$. À gauche, chaque terme est alors $h(x)\cos(2\pi px)$, dont l'intégrale est $I_p$. À droite, le premier terme contient $h(x)\cot(\pi x)=f_1(x)$. Après intégration,
$$\begin{aligned}
\sum_{p=1}^n I_p
&=\frac12\int_0^1 f_1(x)\sin(2\pi nx)\,dx\\
&\quad+\frac12\int_0^1 h(x)\cos(2\pi nx)\,dx
-\frac12\int_0^1 h(x)\,dx .
\end{aligned}$$
L'identité trigonométrique n'avait été divisée par $\sin(\pi x)$ qu'à l'intérieur du segment. Cela ne pose aucune difficulté pour l'intégration : les produits utilisés ont des prolongements continus aux bornes.

### Q10
> [!INDICATION]
> À gauche, utiliser la valeur de $I_p$. À droite, traiter séparément le sinus, le cosinus au rang $n$ et le terme qui ne dépend pas de $n$.

#### Solution

**I.4 (c).** La somme à gauche de Q9 vaut $S_2(n)/(4\pi^2)$ et le préliminaire assure l'existence de sa limite. Pour le membre de droite :

- le terme en sinus tend vers $0$ par Q6, applicable grâce à la régularité prouvée en Q4 ;
- l'intégrale contre le cosinus vaut $I_n=1/(4\pi^2n^2)$ et tend donc vers $0$ ;
- la dernière intégrale vaut $[x^3/6-x^2/4]_0^1=-1/12$.

Il reste donc $S_2/(4\pi^2)=1/24$, soit
$$\boxed{S_2=\frac{\pi^2}{6}.}$$

> [!PIEGE]
> Le sinus $\sin(2\pi nx)$ ne tend pas en général vers zéro pour $x$ fixé. C'est **l'intégrale** qui tend vers zéro, par la majoration de Q6. On n'a pas non plus eu besoin d'intégrer une série trigonométrique infinie.

### Q11
> [!INDICATION]
> Utiliser un accumulateur et veiller à inclure le rang $n$. Ne faire l'arrondi qu'après avoir calculé les deux approximations.

#### Solution

**I.5 (a).** L'accumulateur part de $0$. Après l'addition au rang $p$, il contient la somme des $p$ premiers termes.

```python
def s2(n):
    total = 0.0
    for p in range(1, n + 1):
        total += 1 / p**2
    return total
```

Pour chaque ligne, on calcule $s=S_2(n)$ puis $s+1/n$ avec la valeur de $s$ non encore arrondie. La référence est $\pi^2/6\simeq 1{,}644934066848$.

| $n$ | $S_2(n)$ au millionième | $S_2(n)+1/n$ au millionième | $\pi^2/6$ au millionième |
|---:|---:|---:|---:|
| 10 | 1,549768 | 1,649768 | 1,644934 |
| 100 | 1,634984 | 1,644984 | 1,644934 |
| 1 000 | 1,643935 | 1,644935 | 1,644934 |

La valeur de référence se situe entre les deux approximations. Pour $n=1\,000$, la somme non corrigée manque la référence d'environ un millième ; la valeur corrigée n'en diffère plus que sur la dernière décimale affichée.

### Q12
> [!INDICATION]
> Sommer les trois membres de (0) à partir de $p=n$, non de $p=1$. Repérer le premier terme de chacune des deux sommes qui encadrent la différence télescopique.

#### Solution

**I.5 (b).** Ici $F_1(p)=1/p$. Pour $n\le N$, l'encadrement des sommes finies est
$$\sum_{p=n}^N\frac1{(p+1)^2}
\le \frac1n-\frac1{N+1}
\le \sum_{p=n}^N\frac1{p^2}.$$
Lorsque $N$ tend vers l'infini, la somme de gauche donne le reste $R_2(n)$, tandis que la somme de droite contient **un terme de plus**, $1/n^2$. Ainsi
$$R_2(n)\le \frac1n\le \frac1{n^2}+R_2(n).$$
La première inégalité majore l'erreur de troncature ; la seconde limite l'excès introduit quand on remplace le reste par $1/n$. Avec la valeur exacte de $S_2$ :
$$\boxed{0\le \frac{\pi^2}{6}-S_2(n)\le \frac1n,}$$
$$\boxed{0\le S_2(n)+\frac1n-\frac{\pi^2}{6}\le \frac1{n^2}.}$$

En appliquant aussi la partie droite de (0) à partir de $p=n+1$, on trouve $R_2(n)\ge 1/(n+1)$. L'erreur de troncature est donc équivalente à $1/n$. L'ajout de $1/n$ en compense la partie principale : pour $n=1\,000$, l'erreur corrigée est au plus $10^{-6}$. Cela n'exige pas que les deux **arrondis** au millionième soient identiques : les valeurs peuvent se trouver de part et d'autre d'un seuil d'arrondi.

## Partie II — A) Étude d'une suite de polynômes

La relation $P_n'=P_{n-1}$ facilite les intégrations par parties, mais elle laisse libre une constante à chaque intégration. C'est la condition aux bornes, utilisée au **rang suivant**, qui va déterminer cette constante.

### Q13
> [!INDICATION]
> Dans l'équation d'indice $n$, quelle est la constante de plus grand indice ? Regarder son coefficient avant de commencer les calculs numériques.

#### Solution

**II.A.1 (a).** L'équation $\sum_{j=0}^{n-1}r_j/(n-j)!=0$ s'arrête au terme $r_{n-1}/1!$. On peut donc la résoudre sans division supplémentaire :
$$r_{n-1}=-\sum_{j=0}^{n-2}\frac{r_j}{(n-j)!}.$$
Avec $r_0=1$, cette formule permet de **construire** la suite ; elle ne laisse aucun choix à chaque étape, ce qui prouve l'**unicité**. Chaque terme est rationnel car il est calculé à partir de rationnels par additions et divisions par des entiers non nuls.

| Équation de rang | Somme des termes déjà connus | Nouveau terme, opposé de cette somme |
|---:|---:|---:|
| $2$ | $1/2!$ | $r_1=-1/2$ |
| $3$ | $1/6-1/4$ | $r_2=1/12$ |
| $4$ | $1/24-1/12+1/24$ | $r_3=0$ |
| $5$ | $1/120-1/48+1/72$ | $r_4=-1/720$ |

### Q14
> [!INDICATION]
> Dériver le monôme $X^m/m!$ pour $m\ge 1$. Pour l'égalité aux bornes, chercher quel terme est éliminé lorsque l'on retranche $P_n(0)$ de $P_n(1)$.

#### Solution

**II.A.1 (b).** Dans la formule $P_n(X)=\sum_{j=0}^n r_j X^{n-j}/(n-j)!$, l'indice $n=0$ donne $P_0=1$. Pour $n\ge 1$, le terme constant disparaît à la dérivation et les factorielles donnent
$$P_n'(X)=\sum_{j=0}^{n-1}\frac{r_jX^{n-1-j}}{(n-1-j)!}.$$
C'est exactement $P_{n-1}(X)$. En $0$, seul le terme $r_n$ subsiste. Il s'ensuit que
$$P_n(1)-P_n(0)=\sum_{j=0}^{n-1}\frac{r_j}{(n-j)!},$$
quantité nulle pour $n\ge 2$ d'après Q13. Les propriétés (1), (2) et (3) sont donc toutes satisfaites. Par substitution des premiers $r_j$ :
$$\begin{aligned}
P_1(X)&=X-\tfrac12,\\
P_2(X)&=\tfrac12 X^2-\tfrac12X+\tfrac1{12},\\
P_3(X)&=\tfrac16 X^3-\tfrac14X^2+\tfrac1{12}X,\\
P_4(X)&=\tfrac1{24}X^4-\tfrac1{12}X^3+\tfrac1{24}X^2-\tfrac1{720}.
\end{aligned}$$
On reconnaît dès maintenant le polynôme de la partie I : $h=P_2-r_2$.

### Q15
> [!INDICATION]
> Pour toute suite qui satisfait les trois propriétés, exprimer les dérivées successives de $Q_n$. Quelle formule restitue exactement un polynôme à partir de ses dérivées en $0$ ?

#### Solution

**II.A.2 (a).** En dérivant $m$ fois avec (2), on obtient $Q_n^{(m)}=Q_{n-m}$ tant que $0\le m\le n$. Après $n$ dérivations, il reste la constante $Q_0=1$. La dérivée suivante est donc nulle, et $Q_n$ est de degré $n$.

La formule de Taylor des polynômes en $0$ est une **égalité exacte** :
$$Q_n(X)=\sum_{m=0}^n\frac{Q_n^{(m)}(0)}{m!}X^m.$$
Le coefficient de $X^m$ s'écrit donc $Q_{n-m}(0)/m!$. En posant $j=n-m$, il vient
$$\boxed{Q_n(X)=\sum_{j=0}^n \frac{Q_j(0)}{(n-j)!}X^{n-j}.}$$

### Q16
> [!INDICATION]
> Évaluer le polynôme de Q15 en $1$. Ne pas inclure deux fois son terme constant.

#### Solution

**II.A.2 (b).** La propriété (1) donne $Q_0(0)=1$. Dans la somme donnant $Q_n(1)$, le terme correspondant à $j=n$ vaut $Q_n(0)/0!=Q_n(0)$. Il disparaît lorsqu'on forme la différence entre les deux valeurs aux bornes. Or (3) impose que cette différence soit nulle pour $n\ge 2$. On obtient précisément
$$\boxed{\sum_{j=0}^{n-1}\frac{Q_j(0)}{(n-j)!}=0\qquad(n\ge 2).}$$

### Q17
> [!INDICATION]
> Comparer d'abord les suites de constantes à l'origine. L'égalité des polynômes suivra alors coefficient par coefficient.

#### Solution

**II.A.2 (c).** Les deux suites $(Q_j(0))$ et $(r_j)$ ont le même premier terme. Si elles coïncident jusqu'à l'indice $n-2$, l'équation de Q16 et celle de Q13 imposent la même valeur à l'indice $n-1$. Il en résulte par récurrence que $Q_j(0)=r_j$ pour tout $j$. Ce raisonnement vaut même si les $Q_j(0)$ ne sont pas supposés rationnels au départ.

En remplaçant $Q_j(0)$ par $r_j$ dans la formule de Q15, on retrouve la définition de $P_n$. **La suite $(P_n)$ est donc l'unique suite réelle de polynômes vérifiant les trois conditions.**

### Q18
> [!INDICATION]
> Plutôt que de développer $P_n(1-X)$, tester les trois propriétés sur la suite transformée. Dans la propriété de dérivation, tenir compte de la dérivée de $1-X$.

#### Solution

**II.A.3 (a).** Posons $T_n(X)=(-1)^nP_n(1-X)$. La condition initiale est satisfaite puisque $T_0=P_0=1$. Pour $n\ge 1$, on calcule
$$T_n'(X)=(-1)^{n+1}P_{n-1}(1-X).$$
Comme $n+1$ et $n-1$ ont même parité, c'est $T_{n-1}(X)$. Enfin, les valeurs de $T_n$ en $0$ et $1$ sont celles de $P_n$ en $1$ et $0$, multipliées par le même signe : elles sont égales pour $n\ge 2$. L'unicité établie en Q17 permet de conclure sans identifier les coefficients :
$$\boxed{P_n(X)=(-1)^nP_n(1-X).}$$

> [!METHODE]
> Pour prouver qu'un objet défini de façon unique possède une symétrie, appliquer cette symétrie à l'objet et vérifier que sa caractérisation est inchangée.

### Q19
> [!INDICATION]
> Pour un indice impair, évaluer la symétrie en $X=0$ puis utiliser la condition (3). Vérifier à partir de quel indice les deux arguments s'appliquent simultanément.

> [!INDICATION]
> Pour les deux constantes encore demandées, choisir le rang de récurrence qui fait apparaître chacune en dernière position. Éliminer d'abord les termes nuls.

#### Solution

**II.A.3 (b).** Prenons $n=2k+1$ avec $k\ge 1$. La symétrie donne $P_n(0)=-P_n(1)$, alors que la condition aux bornes donne $P_n(0)=P_n(1)$. Leur valeur commune est donc nulle, d'où
$$\boxed{r_{2k+1}=0\qquad(k\ge 1).}$$
L'indice $1$ est exclu : on sait au contraire que $r_1=-1/2$.

Pour $r_6$, on utilise la récurrence au rang $7$ ; les termes d'indices $3$ et $5$ sont nuls. Pour alléger les fractions, on multiplie par $7!$ :
$$7!\,r_6=-\left(1-\frac72+\frac{42}{12}-\frac{840}{720}\right).$$
La parenthèse vaut $-1/6$, d'où $r_6=1/30240$. Pour $r_8$, on utilise le rang $9$, en tenant compte de $r_7=0$. Cette fois,
$$9!\,r_8=-\left(1-\frac92+\frac{72}{12}-\frac{3024}{720}+\frac{60480}{30240}\right).$$
La parenthèse vaut $3/10$. Les résultats réduits sont donc
$$\boxed{r_6=\frac1{30240},\qquad r_8=-\frac1{1209600}.}$$

## Partie II — B) Expression de $S_{2k}$

Le polynôme $H_k=P_{2k}-r_{2k}$ joue le rôle tenu par $h$ dans la partie I. Il faut d'abord vérifier la régularité de $H_k(x)\cot(\pi x)$, puis refaire le calcul des intégrales. Pour $k=1$, ces deux étapes ont déjà été traitées.

### Q20
> [!INDICATION]
> L'indice du polynôme est $2k$, quelle que soit la parité de $k$. Examiner séparément le facteur polynomial et le facteur trigonométrique.

#### Solution

**II.B.1 (a).** Pour $k\ge 2$, la formule de Q18 au rang pair $2k$ donne $P_{2k}(1-x)=P_{2k}(x)$. La soustraction de la constante $r_{2k}$ conserve cette propriété. Comme $\cot(\pi(1-x))=-\cot(\pi x)$, on obtient
$$\boxed{f_k(1-x)=-f_k(x).}$$
Comme pour $f_1$, l'étude en $1$ se ramène ainsi à l'étude en $0$.

### Q21
> [!INDICATION]
> Le polynôme $H_k$ s'annule en $0$ par construction. Pour connaître l'effet de la multiplication par la cotangente, examiner aussi sa dérivée en $0$.

#### Solution

**II.B.1 (b).** On a $H_k(0)=0$. Par la relation de dérivation des polynômes,
$$H_k'(0)=P_{2k-1}(0).$$
Cette valeur est $r_{2k-1}$, qui est nulle : $2k-1$ est impair et, puisque $k\ge 2$, il est au moins égal à $3$. Le polynôme $H_k$ est donc divisible par $X^2$. En particulier $H_k(x)=O(x^2)$ au voisinage de $0$. La cotangente y est équivalente à $1/(\pi x)$ : la multiplication laisse un produit $O(x)$, qui tend vers $0$. Q20 donne la limite en $1$. Le prolongement vérifie donc
$$\boxed{f_k(0)=f_k(1)=0.}$$

> [!PIEGE]
> Pour $k=1$, l'indice $2k-1$ vaut $1$ et $r_1$ n'est pas nul. C'est pourquoi les valeurs aux bornes obtenues dans la partie I étaient non nulles.

### Q22
> [!INDICATION]
> Réutiliser la fonction $u$ déjà prolongée en Q4. Après avoir regroupé $x$ avec la cotangente, quel facteur polynomial reste-t-il ?

#### Solution

**II.B.1 (c).** Par Q21, on peut écrire $H_k(X)=X^2L_k(X)$ pour un polynôme $L_k$. L'identité utile près de $0$ est donc
$$f_k(x)=xL_k(x)u(x).$$
Le membre de droite est un produit de fonctions $C^1$ jusqu'en $0$, dont la valeur en $0$ est bien celle choisie en Q21. Il ne s'agit donc pas seulement d'une estimation de $f_k$ : on dispose d'une **expression régulière du prolongement**. On peut même lire sa dérivée :
$$f_k'(0)=\frac{L_k(0)}{\pi}.$$
Or $2L_k(0)=H_k''(0)=r_{2k-2}$. À l'autre borne, $f_k(x)=-f_k(1-x)$ fournit le même prolongement $C^1$ par composition, avec la même dérivée. Sur l'intervalle ouvert, le dénominateur $\sin(\pi x)$ ne s'annule pas. Ainsi **$f_k$ est $C^1$ sur tout $[0,1]$.**

### Q23
> [!INDICATION]
> Comparer $P_2$ au polynôme intégré en I.3. Sur une période entière, que devient la contribution d'une constante multipliée par un cosinus ?

#### Solution

**II.B.2 (a).** La différence entre $P_2$ et $h$ est la constante $r_2=1/12$. Pour $p$ entier non nul,
$$\int_0^1\cos(2\pi px)\,dx=0.$$
Ainsi, intégrer $P_2$ ou $h$ contre ce cosinus donne le même résultat. La valeur initiale de la nouvelle suite d'intégrales est donc déjà connue :
$$\boxed{J_p(1)=\frac1{(2\pi p)^2}.}$$

### Q24
> [!INDICATION]
> Pour passer de $P_{2k+2}$ à $P_{2k}$, compter le nombre de dérivations nécessaires. Écrire le terme de bord avant de le simplifier.

> [!INDICATION]
> Après avoir trouvé la récurrence en $k$, comparer $I_p(k)$ et $J_p(k)$ par le même argument qu'à la question précédente.

#### Solution

**II.B.2 (b).** Fixons $p$ et posons $\lambda=2\pi p$. Le calcul de Q7, appliqué à un polynôme $A$, s'écrit
$$\int_0^1 A(x)\cos(\lambda x)\,dx
=\frac{A'(1)-A'(0)}{\lambda^2}-\frac1{\lambda^2}\int_0^1 A''(x)\cos(\lambda x)\,dx.$$
En effet, le premier terme de bord, qui contient un sinus, est nul. Le second contient $\cos(\lambda)=\cos(0)=1$.

Prenons $A=P_{2k+2}$. Sa dérivée est $P_{2k+1}$ et sa dérivée seconde est $P_{2k}$. Pour $k\ge 1$, les valeurs de $P_{2k+1}$ aux deux bornes coïncident. Il ne reste que l'intégrale :
$$\boxed{J_p(k+1)=-\frac{1}{(2\pi p)^2}J_p(k).}$$
Entre le rang $1$ et le rang $k$, il y a $k-1$ multiplications par ce facteur. Compte tenu de Q23, on trouve $J_p(k)=(-1)^{k-1}/(2\pi p)^{2k}$. Enfin, dans $I_p(k)$, la constante soustraite a une contribution nulle, puisque le cosinus est d'intégrale nulle. D'où
$$\boxed{I_p(k)=J_p(k)=\frac{(-1)^{k-1}}{(2\pi p)^{2k}}.}$$

### Q25
> [!INDICATION]
> Première voie : sommer la valeur explicite des intégrales. Seconde voie : sommer les cosinus avant d'intégrer, comme en I.4.

> [!INDICATION]
> Dans la seconde voie, isoler le terme sans oscillation. Pour intégrer $P_{2k}$ entre $0$ et $1$, utiliser une primitive déjà construite en partie II.A.

#### Solution

**II.B.3 (a).** **Première expression.** En sortant les facteurs indépendants de $p$ de la formule de Q24, on obtient
$$\sum_{p=1}^n I_p(k)=\frac{(-1)^{k-1}}{(2\pi)^{2k}}S_{2k}(n).$$

**Deuxième expression.** Dans la définition intégrale, la somme est finie. On peut donc regrouper les cosinus, appliquer Q8 et multiplier par $H_k(x)/2$. Après intégration,
$$\begin{aligned}
\sum_{p=1}^n I_p(k)
&=\frac12\int_0^1 f_k(x)\sin(2\pi nx)\,dx\\
&\quad+\frac12 I_n(k)-\frac12\int_0^1 H_k(x)\,dx .
\end{aligned}$$

La première intégrale tend vers zéro par Q6, car Q22 assure la régularité demandée (Q4 si $k=1$). L'intégrale $I_n(k)$ tend aussi vers zéro, par sa valeur explicite. Reste à calculer la moyenne de $H_k$. Comme $P_{2k+1}'=P_{2k}$, elle se déduit de
$$\int_0^1 P_{2k}(x)\,dx=P_{2k+1}(1)-P_{2k+1}(0).$$
La différence est nulle. En revanche, la constante $-r_{2k}$ intégrée sur un segment de longueur $1$ donne bien $-r_{2k}$. Ainsi la seconde expression tend vers $r_{2k}/2$. En l'identifiant à la limite de la première, on trouve
$$\boxed{S_{2k}=\frac{(-1)^{k-1}}{2}(2\pi)^{2k}r_{2k}\qquad(k\ge 1).}$$

> [!METHODE]
> Le signe se contrôle sans refaire le calcul : $S_{2k}$ est positif. La formule impose donc que $r_{2k}$ soit du signe de $(-1)^{k-1}$, ce qui concorde avec les constantes déjà calculées.

### Q26
> [!INDICATION]
> Regrouper les puissances de $2$ avant de remplacer les $r_{2k}$. Les polynômes ont été définis avec des factorielles : ne pas ajouter de factorielle à la formule finale.

#### Solution

**II.B.3 (b).** Le coefficient qui multiplie $r_{2k}\pi^{2k}$ est $(-1)^{k-1}2^{2k-1}$. Les quatre substitutions sont donc :

| $2k$ | Coefficient | $r_{2k}$ | Somme |
|---:|---:|---:|---:|
| 2 | $2$ | $1/12$ | $S_2=\pi^2/6$ |
| 4 | $-8$ | $-1/720$ | $S_4=\pi^4/90$ |
| 6 | $32$ | $1/30240$ | $S_6=\pi^6/945$ |
| 8 | $-128$ | $-1/1209600$ | $S_8=\pi^8/9450$ |

Le calcul général redonne bien celui de la première partie. Pour $S_8$, par exemple, c'est la simplification de $1209600/128$ qui donne le dénominateur $9450$.

### Q27
> [!INDICATION]
> Reprendre le télescopage de Q12 en gardant l'exposant $2k$. Quel terme est présent dans la somme de droite et absent de la somme de gauche à la limite ?

> [!INDICATION]
> Pour comparer des arrondis au millionième, choisir un rang qui donne une marge de précision, puis calculer la somme corrigée avec quelques décimales de garde.

#### Solution

**II.B.4.** En sommant (0) pour $n\le p\le N$, on obtient
$$\sum_{p=n}^N(p+1)^{-2k}\le F_k(n)-F_k(N+1)\le \sum_{p=n}^N p^{-2k}.$$
Le terme $F_k(N+1)$ tend vers $0$. À gauche on retrouve $R_{2k}(n)$, tandis qu'à droite figure en plus $n^{-2k}$. En retranchant $R_{2k}(n)$, puis en utilisant $R_{2k}(n)=S_{2k}-S_{2k}(n)$, on obtient
$$\boxed{0\le S_{2k}(n)+\frac1{(2k-1)n^{2k-1}}-S_{2k}\le \frac1{n^{2k}}.}$$

Pour le calcul numérique, posons $A_{2k}(n)=S_{2k}(n)+F_k(n)$. L'intervalle garanti pour la somme exacte est
$$A_{2k}(n)-n^{-2k}\le S_{2k}\le A_{2k}(n).$$
Prenons $n=100$ pour les trois exposants. La largeur de cet intervalle est alors au plus $10^{-8}$ dès le premier cas. Le calcul de $A_{2k}(100)$ ne fait pas intervenir $\pi$ ; on peut même le réaliser en rationnels avant tout arrondi :

```python
from fractions import Fraction

def somme_corrigee(k, n):
    s = sum(Fraction(1, p**(2*k)) for p in range(1, n + 1))
    return s + Fraction(1, (2*k - 1) * n**(2*k - 1))
```

| $2k$ | $A_{2k}(100)$ à $10^{-9}$ près | Largeur de l'intervalle | Expression exacte à $10^{-9}$ près |
|---:|---:|---:|---:|
| 4 | 1,082323239 | $10^{-8}$ | 1,082323234 |
| 6 | 1,017343062 | $10^{-12}$ | 1,017343062 |
| 8 | 1,004077356 | $10^{-16}$ | 1,004077356 |

Dans chaque cas, les deux bornes de l'intervalle s'arrondissent au même millionième. On obtient ainsi **$S_4\simeq 1{,}082323$, $S_6\simeq 1{,}017343$ et $S_8\simeq 1{,}004077$**, en accord avec l'évaluation des expressions en puissances de $\pi$. Dans les deux dernières lignes, l'égalité des affichages à neuf décimales ne signifie pas que l'erreur est nulle.

## Bilan

- **Contrôler un reste.** La même différence télescopique sert d'abord à prouver la convergence, puis à approcher la somme. C'est le choix du premier indice de sommation qui change le résultat.
- **Lever une singularité.** Pour une limite, des équivalents peuvent suffire. Pour une preuve de classe $C^1$, factoriser de façon à faire apparaître une fonction dont la dérivée est elle aussi contrôlée.
- **Exploiter une caractérisation unique.** Les constantes $P_n(0)$ déterminent tous les coefficients par dérivation successive. L'unicité permet ensuite de prouver la symétrie des polynômes sans les développer.
- **Sommer avant de passer à la limite.** Les intégrations par parties calculent chaque coefficient en $p^{-2k}$. L'identité trigonométrique traite leur somme finie ; la majoration intégrale de I.2 élimine seulement ensuite les termes oscillants. Cet ordre des opérations évite toute hypothèse sur la convergence d'une série de fonctions.
