# HEC Option scientifique — Mathématiques II 1998 · Corrigé guidé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | GPT-6.2 Astra | max · vitesse non renseignée | non renseignée | — |

## Présentation du sujet

Un gestionnaire répartit tout son capital entre plusieurs actifs, sans pouvoir prendre de proportion négative. Il ne cherche pas à maximiser le rendement moyen : **son seul critère est la variance du rendement**. L'épreuve demande d'abord de trouver de bonnes répartitions, puis d'expliquer pourquoi, sous une hypothèse sur les covariances, une seule répartition peut être optimale.

| Étape | Questions | Travail à mener |
|---|---|---|
| Préliminaire | Q1–Q2 | Programmer la variance en Pascal ; garantir que le minimum est atteint. |
| Partie 1 | Q3–Q11 | Optimiser un trinôme sur un segment ; comparer une loi normale et une somme d'uniformes. |
| Partie 2 | Q12–Q16 | Passer de trois poids à un triangle ; traiter séparément l'intérieur et les côtés. |
| Partie 3 | Q17–Q21 | Exploiter des covariances identiques ; calculer une loi discrète par dénombrement. |
| Partie 4 | Q22–Q28 | Relier variance, valeurs propres, produit scalaire et unicité du minimum. |

**Organisation possible des quatre heures, sans calculatrice.** On peut consacrer 15 minutes au préliminaire, 65 à la partie 1, 45 à la partie 2, 50 à la partie 3, 50 à la partie 4, et garder 15 minutes de relecture. Le calcul de convolution et la justification des minima sous contrainte demandent plus de soin que les calculs de moments. En cas de blocage sur une loi, les premières questions de la partie 4 restent accessibles directement à partir de la définition de la covariance.

Les repères en gras dans les solutions sont ceux de l'énoncé. Pour travailler une question, essayer d'abord sans indication ; après la première piste, reprendre le calcul avant de lire la solution.

## Préliminaire

Deux questions distinctes ouvrent le problème : comment évaluer le risque d'un portefeuille donné, et pourquoi un meilleur portefeuille existe-t-il ? La première relève d'une somme finie, la seconde d'un théorème de continuité.

### Q1
> [!INDICATION]
> Repérer les termes de variance sur la diagonale du tableau. Que devient le facteur $2$ des covariances si l'on parcourt toutes les cases ?

#### Solution

**1)** Le coefficient du produit $Q[i]Q[j]$ est $A[i,j]$ dans la somme sur tous les couples ordonnés $(i,j)$. En effet, $A[i,i]$ vaut $V(R_i)$, tandis que, pour $i\ne j$, les cases $(i,j)$ et $(j,i)$ contiennent la même covariance. Il suffit donc d'accumuler les contributions, sans traitement particulier de la diagonale.

```pascal
function V(Q: Tub): real;
var
  i, j: integer;
  s: real;
begin
  s := 0.0;
  for i := 1 to n do
    for j := 1 to n do
      s := s + Q[i] * A[i,j] * Q[j];
  V := s
end;
```

L'initialisation est faite **avant** les boucles ; l'affectation au nom de la fonction renvoie le total après le dernier passage.

> [!PIEGE]
> Deux écritures sont possibles : un triangle strict du tableau avec facteur $2$ et la diagonale à part, ou tout le tableau sans facteur $2$. Les mélanger double les termes croisés.

### Q2
> [!INDICATION]
> Quel théorème garantit qu'une fonction continue atteint ses bornes ? La fermeture est admise ; utiliser le budget total pour contrôler chaque coordonnée.

#### Solution

**2)** L'ensemble $H$ contient le portefeuille dont le premier poids vaut $1$ et les autres $0$. Il est donc non vide. Puisque les autres poids sont positifs ou nuls, aucun $x_i$ ne peut dépasser leur somme totale, qui vaut $1$. Ainsi $H$ est contenu dans le cube $[0,1]^n$.

Dans l'espace de dimension finie $\mathbb R^n$, un fermé borné est compact. Or $F$ est une somme de monômes en les $x_i$, à coefficients réels fixés : elle est continue sur $\mathbb R^n$. Le théorème des bornes atteintes sur un compact donne **un minimum de $F$ atteint en au moins un point de $H$**.

> [!METHODE]
> La variance est minorée par zéro, mais cela ne prouve pas que sa borne inférieure est atteinte. C'est la compacité du domaine qui règle ici la question de l'existence, sans aucun calcul de dérivée.

## Partie 1

Le budget permet de remplacer les deux poids par un seul réel $a\in[0,1]$. La covariance suffit alors à fixer la courbe de variance. Pour passer de cette courbe à une probabilité de dépassement, il faudra en revanche connaître la loi du rendement.

### Q3
> [!INDICATION]
> Former une combinaison linéaire de $X$ et $Y$ avec un coefficient réel libre. Sa variance peut-elle devenir négative pour une valeur de ce coefficient ?

#### Solution

**1)** Pour chaque réel $t$,

$$V(X+tY)=12+2ct+3t^2.$$

Ce trinôme en $t$, de coefficient dominant positif, est positif ou nul sur toute la droite. Son discriminant est donc négatif ou nul :

$$4c^2-4\cdot3\cdot12\le0.$$

On en tire $\boxed{-6\le c\le 6}$. Il est légitime ici de prendre $t$ quelconque : $X+tY$ n'a pas besoin d'être le rendement d'un portefeuille pour avoir une variance positive ou nulle.

> [!METHODE]
> Ce raisonnement est aussi une preuve de la borne de covariance $|\operatorname{cov}(X,Y)|\le\sqrt{V(X)V(Y)}$ : il suffit d'appliquer le même argument avec des variances quelconques strictement positives.

### Q4
> [!INDICATION]
> Écrire la variance de la combinaison avant de développer $1-a$. Distinguer les deux carrés et le produit croisé.

#### Solution

**2) a)** Dans la variance de $aX+(1-a)Y$, les contributions propres des deux actifs sont $a^2V(X)$ et $(1-a)^2V(Y)$. Les deux contributions mixtes sont égales par symétrie de la covariance. Ainsi,

$$\begin{aligned}
V(R)&=12a^2+3(1-2a+a^2)+2c(a-a^2)\\
&=\boxed{(15-2c)a^2+2(c-3)a+3}.
\end{aligned}$$

Aux extrémités, on retrouve $V(R)=3$ pour $a=0$ et $V(R)=12$ pour $a=1$, comme il se doit pour les placements entièrement investis dans $Y$ ou dans $X$.

### Q5
> [!INDICATION]
> Déterminer le signe du coefficient de $a^2$ à l'aide de la borne sur $c$.

> [!INDICATION]
> Comparer les signes de la dérivée aux deux extrémités du segment. Un sommet calculé sur $\mathbb R$ n'est pas toujours un choix de poids admissible.

#### Solution

**2) b)** Posons $D=15-2c$. Sa plus petite valeur possible est $3$, donc la parabole est tournée vers le haut. Sa dérivée $h'(a)=2Da+2(c-3)$ est strictement croissante. Aux extrémités :

$$\begin{aligned}
h'(0)&=2(c-3),\\
h'(1)&=2(12-c)>0.
\end{aligned}$$

**Premier cas : $-6\le c<3$.** La dérivée change de signe dans $]0,1[$. Son unique zéro est $a_0=(3-c)/D$. La fonction décroît strictement de $0$ à $a_0$, puis croît strictement de $a_0$ à $1$. Pour donner le portefeuille, il reste à calculer le complément à $1$ du poids obtenu :

$$\boxed{(a_0,1-a_0)=\left(\frac{3-c}{15-2c},\frac{12-c}{15-2c}\right)}.$$

Le minimum du trinôme vaut

$$\begin{aligned}
h(a_0)&=3-\frac{(3-c)^2}{15-2c}\\
&=\frac{36-c^2}{15-2c}.
\end{aligned}$$

**Second cas : $3\le c\le 6$.** La dérivée est positive sur $]0,1]$ et positive ou nulle en $0$. La fonction est donc strictement croissante sur tout le segment. **Le portefeuille optimal est $(0,1)$ et sa variance est $3$.** Pour $c=3$, la tangente horizontale au point d'abscisse $0$ ne crée pas d'autre minimiseur.

> [!PIEGE]
> Lorsque $c>3$, le zéro de la dérivée donne un poids négatif pour $X$. Ce n'est pas le portefeuille demandé : il faut minimiser sur le segment autorisé, et non sur la droite.

### Q6
> [!INDICATION]
> Substituer la covariance donnée dans le trinôme et chercher un carré. Interpréter ensuite le résultat à partir de la définition de la variance.

#### Solution

**3) a)** Pour $c=-6$, la variance se factorise :

$$h(a)=27a^2-18a+3=3(3a-1)^2.$$

Le zéro du carré appartient au segment admissible. L'unique portefeuille optimal est donc $\boxed{(1/3,2/3)}$, avec **variance minimale nulle**.

En effet, $V(R)$ est l'espérance de la variable positive ou nulle $(R-E(R))^2$. Si cette espérance est nulle, la variable est nulle presque sûrement. On a donc

$$R=\frac{E(X)+2E(Y)}{3}\quad\text{presque sûrement}.$$

Le risque mesuré par la variance a disparu, mais l'énoncé ne donne pas la valeur numérique de ce rendement certain.

### Q7
> [!INDICATION]
> Quelle valeur de la covariance peut-on déduire de l'indépendance ? Utiliser ensuite la répartition trouvée au 2) b).

#### Solution

**3) b)** Les variables étant indépendantes, $c=0$. On est dans le cas où le minimum est intérieur. Le poids de $X$ vaut $3/15$, celui de $Y$ son complément. Ainsi le portefeuille recherché est $\boxed{(1/5,4/5)}$.

Pour cette répartition, les variances s'ajoutent après multiplication par les **carrés** des poids :

$$V(R)=\frac{12}{25}+\frac{16\cdot3}{25}=\frac{12}{5}.$$

L'actif de variance quadruple reçoit un poids quatre fois plus petit. La variance obtenue est même inférieure à celle de l'actif le moins risqué pris seul.

### Q8
> [!INDICATION]
> Quelle propriété des normales indépendantes détermine la loi d'une combinaison linéaire ? Calculer séparément son espérance et sa variance.

> [!INDICATION]
> Pour utiliser la valeur de la fonction de répartition, soustraire la moyenne au seuil et diviser par l'écart-type. Repérer de quel côté du seuil se trouve la probabilité demandée.

#### Solution

**4)** Avec les poids précédents, $R=(X+4Y)/5$. Une combinaison linéaire de normales indépendantes est normale. Il suffit donc de préciser ses deux paramètres. La linéarité de l'espérance donne

$$E(R)=\frac{6+4\cdot3}{5}=\frac{18}{5}.$$

Les variances sont celles du 3) b) et l'indépendance est conservée : $V(R)=12/5$. **La loi est $\mathcal N(18/5,12/5)$.**

Après centrage et réduction, le seuil devient

$$\frac{4-18/5}{\sqrt{12/5}}=\frac1{\sqrt{15}}.$$

La loi étant continue, la probabilité d'atteindre exactement le seuil est nulle. La fonction $\Phi$ donne l'aire à gauche ; on veut ici l'aire à droite :

$$\boxed{P(R\ge4)=1-\Phi(1/\sqrt{15})\simeq 0{,}40}.$$

> [!PIEGE]
> Le seuil $4$ est supérieur à la moyenne $18/5$. Pour une loi normale, la réponse doit donc être inférieure à $1/2$ : c'est un contrôle du sens du complément.

### Q9
> [!INDICATION]
> Utiliser les formules des moments de l'uniforme sur un intervalle ; pour la variance, c'est la longueur de l'intervalle qui intervient.

#### Solution

**5) a)** Pour $U$ uniforme sur $[0,b]$, l'intégration de la densité constante donne $E(U)=b/2$ et $E(U^2)=b^2/3$. Par différence, $V(U)=b^2/12$. On obtient donc :

| Variable | Calcul de l'espérance | Calcul de la variance |
|---|---|---|
| $X$ | $12/2=6$ | $12^2/12=12$ |
| $Y$ | $6/2=3$ | $6^2/12=3$ |

Les deux premiers moments de chaque actif sont les mêmes que dans le modèle gaussien ; l'optimisation de la variance n'a pas à être refaite.

### Q10
> [!INDICATION]
> Commencer par le support et la densité de $4Y$. Pour la somme de deux variables indépendantes, penser au produit de convolution.

> [!INDICATION]
> Pour une valeur fixée $s$ de la somme, chercher les $t$ pour lesquels $X$ peut valoir $t$ et $4Y$ valoir $s-t$. La longueur de l'intersection des deux intervalles suffit.

#### Solution

**5) b)** Pour $0\le u\le24$, on a $P(4Y\le u)=P(Y\le u/4)=u/24$. Ainsi $\boxed{4Y\sim\mathcal U([0,24])}$ : sa densité vaut $1/24$ sur l'intervalle et zéro en dehors.

Posons $S=X+4Y$. L'indépendance de $X$ et de $Y$ entraîne celle de $X$ et de $4Y$. Dans la convolution, le produit des densités est constant là où il n'est pas nul :

$$\begin{aligned}
f_S(s)&=\int_{\mathbb R}f_X(t)f_{4Y}(s-t)\,dt\\
&=\frac{1}{288}\operatorname{longueur}\bigl([0,12]\cap[s-24,s]\bigr).
\end{aligned}$$

Pour $s$ allant de $0$ à $12$, l'intersection est $[0,s]$ : sa longueur croît. De $12$ à $24$, l'intervalle $[0,12]$ est entièrement couvert : c'est le palier. Enfin, de $24$ à $36$, l'intersection est $[s-24,12]$, dont la longueur décroît jusqu'à zéro. On obtient

$$f_S(s)=
\begin{cases}
s/288 & 0\le s<12,\\
1/24 & 12\le s\le24,\\
(36-s)/288 & 24<s\le36,\\
0 & \text{ailleurs}.
\end{cases}$$

```text
f_S
1/24              ●───────────●
                ╱               ╲
              ╱                   ╲
            ╱                       ╲
   0 ─────●                           ●───── s
          0       12          24      36
```

Pour un tracé à la règle, placer les quatre abscisses $0,12,24,36$ à intervalles égaux, et les deux sommets centraux à la hauteur $1/24$. L'aire des deux triangles vaut $1/4$ chacun ; celle du rectangle central vaut $1/2$. Le graphe est ainsi normalisé.

### Q11
> [!INDICATION]
> Traduire le seuil donné pour $R$ en seuil pour $S$. Sur le graphe précédent, décomposer l'aire restante en figures simples.

#### Solution

**5) c)** Le rendement est $S/5$. L'événement cherché est donc $\{S\ge20\}$. Sur $[20,24]$, l'aire à retenir est celle d'un rectangle de base $4$ ; sur $[24,36]$, c'est tout le triangle décroissant :

$$\begin{aligned}
P(R\ge4)
&=4\cdot\frac1{24}+\frac12\cdot12\cdot\frac1{24}\\
&=\frac16+\frac14\\
&=\boxed{\frac5{12}}.
\end{aligned}$$

Ce résultat est exact. Il diffère de la probabilité du modèle gaussien : optimiser le même critère ne donne pas aux deux rendements la même loi.

## Partie 2

Avec trois actifs, deux poids suffisent à décrire un portefeuille. La difficulté est de conserver toutes les inégalités sur ces poids : le minimum d'une fonction sur le plan et son minimum sur le triangle des choix admissibles peuvent être différents.

### Q12
> [!INDICATION]
> Éliminer le troisième poids par la contrainte de budget. Traduire aussi la condition que ce poids est positif ou nul.

> [!INDICATION]
> Avant la substitution, écrire les trois termes de variance et les trois termes mixtes. Le signe de chaque covariance doit rester visible.

#### Solution

**1)** La variance avant élimination de $z$ est

$$V(R)=2x^2+6y^2+6z^2-2xy+4xz+2yz.$$

Par exemple, le coefficient de $xz$ est deux fois $\operatorname{cov}(X,Z)$, donc vaut $4$. En posant $z=1-x-y$ et en regroupant, on trouve

$$V(R)=4x^2+10y^2+4xy-8x-10y+6.$$

On reconnaît précisément $f(x,y)$. Les coordonnées restantes vérifient $x\ge0$, $y\ge0$ et $x+y\le1$. Réciproquement, tout point de ce domaine donne un et un seul portefeuille en lui adjoignant $1-x-y$. **La minimisation de $f$ sur $K$ est donc équivalente au problème posé.**

```text
y
1 ●
  │╲
  │ ╲   x+y=1
  │ K╲
0 ●───●──── x
  0   1
```

C'est le triangle plein de sommets $(0,0)$, $(1,0)$ et $(0,1)$. Sur chacun de ses côtés, un poids au moins est nul ; un sommet correspond à un placement dans un seul actif.

### Q13
> [!INDICATION]
> Chercher d'abord les points critiques sans tenir compte du triangle.

> [!INDICATION]
> Pour passer de « point critique » à « minimum », examiner la partie quadratique de l'accroissement autour du point trouvé.

#### Solution

**2) a)** La fonction est polynomiale sur le plan. L'annulation de ses deux dérivées partielles conduit au système

$$\begin{cases}
8x+4y-8=0,\\
4x+20y-10=0.
\end{cases}$$

Après simplification, les équations sont $2x+y=2$ et $2x+10y=5$. Leur différence donne $y_0=1/3$, puis $x_0=5/6$. Ce point critique est unique.

On calcule $f(x_0,y_0)=1$. Pour des accroissements réels $u,v$, les termes de degré un disparaissent au point critique, et il reste

$$\begin{aligned}
f(x_0+u,y_0+v)-f(x_0,y_0)
&=4u^2+4uv+10v^2\\
&=(2u+v)^2+9v^2.
\end{aligned}$$

Cette différence est strictement positive si $(u,v)\ne(0,0)$. **Le point $(5/6,1/3)$ est un minimum local strict ; il est même l'unique minimum global sur le plan.**

> [!METHODE]
> Pour une fonction du second degré, le développement au point critique est exact, sans reste. Mettre la partie quadratique en somme de carrés prouve alors directement la minimalité.

### Q14
> [!INDICATION]
> Un point où le minimum est atteint à l'intérieur d'un domaine ouvert doit satisfaire une condition nécessaire. Le point qui la satisfait ici est-il admissible ?

#### Solution

**2) b)** Sur l'ouvert $K_0$, tout minimum serait en particulier un minimum local pour une fonction différentiable sur un voisinage du point. Ses deux dérivées partielles devraient donc être nulles. L'unique candidat est celui du 2) a). Or

$$x_0+y_0=\frac76>1.$$

Il exigerait un troisième poids négatif. Il n'appartient même pas à $K$. **Aucun minimum n'est atteint dans $K_0$.**

> [!PIEGE]
> Ce n'est pas parce que $K_0$ est ouvert qu'un minimum y est impossible. L'ouverture fournit la condition du gradient nul ; c'est l'absence de point critique admissible qui permet de conclure.

### Q15
> [!INDICATION]
> Sur chaque côté, il ne reste qu'une variable dans $[0,1]$. Paramétrer l'hypoténuse en conservant $x$ comme paramètre.

> [!INDICATION]
> Mettre chacun des trois trinômes sous forme canonique et vérifier si son sommet appartient au segment, extrémités comprises.

#### Solution

**3) a)** Sur $K_1$, on pose $x=0$. La restriction est $10y^2-10y+6$, soit $10(y-1/2)^2+7/2$. **Minimum : $7/2$ en $(0,1/2)$.**

Sur $K_2$, on pose $y=0$. La restriction est $4x^2-8x+6$, soit $4(x-1)^2+2$. Le carré s'annule au bout du segment. **Minimum : $2$ en $(1,0)$.**

Sur $K_3$, on peut soit substituer $y=1-x$ dans $f$, soit constater que le troisième actif disparaît et reprendre la variance de $xX+(1-x)Y$. La seconde écriture donne

$$\begin{aligned}
f(x,1-x)&=2x^2+6(1-x)^2-2x(1-x)\\
&=10x^2-14x+6\\
&=10(x-7/10)^2+11/10.
\end{aligned}$$

Le minimiseur appartient bien à $[0,1]$. **Minimum : $11/10$ en $(7/10,3/10)$.** Les trois minima sur les côtés sont chacun atteints en un seul point.

### Q16
> [!INDICATION]
> La recherche dans l'intérieur et celle sur les trois côtés épuisent-elles le domaine ? Comparer les valeurs et reconstituer le poids éliminé.

#### Solution

**3) b)** On sait qu'un minimum existe sur $K$ ; on sait aussi qu'il ne peut être dans $K_0$. Il suffit donc de comparer les valeurs du bord. Comme $11/10<2<7/2$, seul le côté $K_3$ peut porter le minimum global. Son minimiseur y est unique et vérifie $x+y=1$, donc $z=0$.

$$\boxed{(x,y,z)=\left(\tfrac7{10},\tfrac3{10},0\right),\qquad V_{\min}=\tfrac{11}{10}}.$$

On peut maintenant préciser la distinction du 2) b) : des points intérieurs peuvent tendre vers $(7/10,3/10)$, donc $11/10$ est aussi la borne inférieure sur $K_0$, mais cette borne n'y est pas atteinte.

## Partie 3

Lorsque toutes les variances sont égales entre elles et toutes les covariances aussi, on peut éviter les dérivées. L'exemple des lois géométriques montre comment une telle structure apparaît même si les trois actifs n'ont pas la même espérance.

### Q17
> [!INDICATION]
> La positivité de la variance de la somme fournit une des bornes. Pour l'autre, essayer une différence de deux rendements.

#### Solution

**1) a)** En développant $V(X+Y+Z)$, les trois termes diagonaux valent $1$. Chacune des trois paires distinctes contribue pour $2c$. On obtient

$$\boxed{V(X+Y+Z)=3+6c}.$$

Cette variance est positive ou nulle, ce qui impose $c\ge-1/2$. Pour une majoration, il suffit d'utiliser deux variables : la variance de $X-Y$ est $2-2c$, elle aussi positive ou nulle. Finalement,

$$\boxed{-\tfrac12\le c\le 1}.$$

La borne inférieure utilise bien les **trois** rendements : appliquer seulement l'inégalité de covariance à une paire donnerait la borne moins précise $c\ge-1$.

### Q18
> [!INDICATION]
> Développer le carré du budget total pour exprimer les produits croisés en fonction de la somme des carrés des poids.

> [!INDICATION]
> Pour minimiser cette somme à budget fixé, centrer chaque poids autour de la moyenne des trois poids.

#### Solution

**1) b)** Posons $s_2=x^2+y^2+z^2$. La contrainte de budget donne $2(xy+xz+yz)=1-s_2$, d'où

$$V(R)=s_2+c(1-s_2)=(1-c)s_2+c.$$

La moyenne des poids est $1/3$. En développant les écarts au carré et en utilisant encore $x+y+z=1$, on trouve

$$(x-1/3)^2+(y-1/3)^2+(z-1/3)^2=s_2-\tfrac13.$$

On en déduit la décomposition

$$\boxed{V(R)=(1-c)\left[(x-1/3)^2+(y-1/3)^2+(z-1/3)^2\right]+\frac{1+2c}{3}}.$$

Le coefficient des carrés est strictement positif puisque $c\le 1$ et $c\ne1$. Leur somme peut s'annuler, mais seulement si les trois poids valent $1/3$. **Le portefeuille optimal est unique : $(1/3,1/3,1/3)$, de variance $(1+2c)/3$.**

> [!METHODE]
> L'exclusion de $c=1$ a un sens précis : pour cette valeur, la pénalité liée aux écarts entre les poids disparaît. La variance vaut alors $1$ pour tout portefeuille et le choix optimal n'est plus unique.

### Q19
> [!INDICATION]
> Vérifier la convention de la loi géométrique : ici le support commence à $1$. Pour chaque covariance de sommes, repérer quelle variable de départ est commune aux deux sommes.

#### Solution

**2) a)** Pour une géométrique sur $\mathbb N^*$ de paramètre $p$, les moments utiles sont $E(A)=1/p$ et $V(A)=(1-p)/p^2$. Avec $p=1/2$, l'espérance et la variance valent toutes deux $2$, et de même pour $B,C$.

Les espérances s'ajoutent en incluant les constantes. Pour les variances, les constantes disparaissent et les contributions des variables indépendantes s'ajoutent :

| Rendement | Espérance | Variance |
|---|---:|---:|
| $X=B+C$ | $4$ | $4$ |
| $Y=A+C+1$ | $5$ | $4$ |
| $Z=A+B+2$ | $6$ | $4$ |

Pour les covariances, par exemple, dans $\operatorname{cov}(B+C,A+C)$, les termes formés avec deux variables différentes sont nuls. Il ne reste que $\operatorname{cov}(C,C)$. De même, la variable commune à $X$ et $Z$ est $B$, celle commune à $Y$ et $Z$ est $A$. La matrice de covariance est donc

$$M=\begin{pmatrix}4&2&2\\2&4&2\\2&2&4\end{pmatrix}.$$

> [!PIEGE]
> Ce sont $A,B,C$ qui sont indépendantes, pas $X,Y,Z$. La présence d'une même variable dans deux rendements explique précisément leur covariance non nulle.

### Q20
> [!INDICATION]
> Deux voies sont possibles : ramener les trois variances à l'unité par un changement d'échelle commun, ou reprendre la décomposition en somme de carrés avec la nouvelle matrice.

#### Solution

**2) b)** La division de $X,Y,Z$ par $2$ ramène toutes les variances à $1$ et les covariances à $1/2$. Le rendement correspondant est $R/2$. Minimiser $V(R/2)$ ou $V(R)$ revient au même, car ces deux quantités diffèrent d'un facteur positif constant. Le 1) b) donne donc **le portefeuille équipondéré $(1/3,1/3,1/3)$, et lui seul**.

On peut lire la valeur du minimum directement sur la variance non normalisée. En notant toujours $s_2=x^2+y^2+z^2$,

$$\begin{aligned}
V(R)&=4s_2+4(xy+xz+yz)\\
&=2s_2+2.
\end{aligned}$$

Pour les trois poids égaux, $s_2=1/3$, d'où $\boxed{V_{\min}=8/3}$. Les différences entre les espérances trouvées au 2) a) n'interviennent pas dans le choix des poids.

### Q21
> [!INDICATION]
> Pour une somme fixée $k$, comparer les probabilités des différents triplets de valeurs possibles de $(A,B,C)$. Reste alors un dénombrement de triplets ordonnés.

> [!INDICATION]
> Exprimer le rendement équipondéré en fonction de la seule somme. Pour la probabilité de dépassement, regarder si l'événement complémentaire ne demande que quelques valeurs.

#### Solution

**2) c)** Soit $S=A+B+C$. Son support commence à $3$. Pour des entiers strictement positifs $i,j,\ell$ de somme $k$, l'indépendance donne

$$P(A=i,B=j,C=\ell)=2^{-i}2^{-j}2^{-\ell}=2^{-k}.$$

Pour compter ces triplets, alignons $k$ unités. Deux coupures dans deux des $k-1$ intervalles entre unités les séparent en trois blocs non vides ; leurs tailles donnent $i,j,\ell$ dans cet ordre. Cette correspondance est bijective. Par conséquent,

$$\boxed{P(S=k)=\binom{k-1}{2}2^{-k}\quad(k\ge3)}$$

pour $k$ entier, avec probabilité nulle pour $k<3$.

Dans la somme $X+Y+Z$, chacune des variables $A,B,C$ figure deux fois. Les constantes ajoutent $3$. Ainsi $R=1+2S/3$, et la condition $R\ge5$ équivaut à $S\ge6$. Le complément est la réunion des trois événements $S=3$, $S=4$, $S=5$ :

$$\begin{aligned}
P(R\ge5)
&=1-\left(\binom22\,2^{-3}+\binom32\,2^{-4}+\binom42\,2^{-5}\right)\\
&=1-\left(\frac18+\frac3{16}+\frac6{32}\right)\\
&=\boxed{\frac12}.
\end{aligned}$$

> [!PIEGE]
> Ici le rendement est discret. Supprimer l'égalité dans « supérieur ou égal » ferait perdre la masse de $S=6$, contrairement à ce qui se passait pour les lois à densité de la partie 1.

## Partie 4

L'écriture matricielle permet de séparer deux propriétés : une variance n'est jamais négative ; si la matrice de covariance est inversible, la variance d'une combinaison de coefficients non tous nuls est même strictement positive. Cette distinction est la clé de l'unicité.

### Q22
> [!INDICATION]
> Développer le produit de la ligne $U^\top$, de la matrice $M$ et de la colonne $U$. Comparer chaque coefficient à celui de la variance.

#### Solution

**1)** La coordonnée $i$ de $MU$ est $\sum_j M_{ij}x_j$. Multiplier à gauche par $U^\top$ pondère cette coordonnée par $x_i$ et somme sur $i$. D'où

$$\begin{aligned}
U^\top M U
&=\sum_{i=1}^n\sum_{j=1}^n x_i x_j\operatorname{cov}(R_i,R_j)\\
&=\operatorname{cov}\left(\sum_{i=1}^n x_iR_i,\sum_{j=1}^n x_jR_j\right)\\
&=\boxed{V(T)}.
\end{aligned}$$

Cette identité vaut pour **toute colonne réelle** $U$. Aucune condition de budget ou de signe des coefficients n'intervient dans la bilinéarité.

### Q23
> [!INDICATION]
> Quelle propriété de la covariance se traduit par une symétrie de la matrice ? Utiliser le théorème de réduction adapté.

#### Solution

**2) a)** Permuter $R_i$ et $R_j$ ne change pas leur covariance. Ainsi $M_{ij}=M_{ji}$ pour tous les indices. La matrice est réelle symétrique, donc le théorème spectral donne une base orthonormée de vecteurs propres. En particulier, **$M$ est diagonalisable sur $\mathbb R$**. On peut écrire $M=PDP^\top$, avec $P$ orthogonale et $D$ diagonale réelle.

### Q24
> [!INDICATION]
> Dans l'identité du 1), choisir pour colonne un vecteur propre. Quel facteur de la valeur propre est alors strictement positif ?

#### Solution

**2) b)** Soit $U$ un vecteur propre pour $\lambda$. Par définition, $U$ est non nul. La relation $MU=\lambda U$ donne

$$U^\top M U=\lambda U^\top U.$$

Le membre de gauche est une variance, donc est positif ou nul. Le facteur $U^\top U$, somme des carrés des composantes d'un vecteur non nul, est strictement positif. La division donne $\boxed{\lambda\ge0}$.

> [!METHODE]
> Le vecteur propre n'est généralement pas un portefeuille. C'est la validité du 1) sur tout $\mathbb R^n$, et non sur le seul ensemble $H$, qui autorise ce choix.

### Q25
> [!INDICATION]
> Que change l'inversibilité à la liste des valeurs propres possibles ? Évaluer ensuite la forme quadratique dans la base orthonormée de vecteurs propres.

#### Solution

**3) a)** L'inversibilité exclut $0$ des valeurs propres. Comme elles sont toutes positives ou nulles, elles sont maintenant toutes strictement positives. Notons $u_1,\ldots,u_n$ les coordonnées de $U$ dans la base orthonormée de diagonalisation. Dans cette base,

$$U^\top M U=\sum_{i=1}^n\lambda_i u_i^2.$$

Si le résultat est nul, chaque terme, positif ou nul, est nul. Comme aucun $\lambda_i$ n'est nul, chaque $u_i$ s'annule, d'où $\boxed{U=0}$.

> [!PIEGE]
> On ne peut pas « simplifier par $U^\top$ » dans l'équation $U^\top M U=0$. C'est la positivité de tous les coefficients dans la base propre qui interdit une compensation entre termes.

### Q26
> [!INDICATION]
> Vérifier successivement la bilinéarité, la symétrie et le caractère défini positif. Les deux questions précédentes évitent tout nouveau calcul de valeurs propres.

#### Solution

**3) b)** Posons $\varphi(U,W)=U^\top M W$. Le produit matriciel est linéaire en $W$ et l'expression est aussi linéaire en $U$. De plus, transposer le scalaire $U^\top M W$ ne le change pas et donne $W^\top M^\top U$. Comme $M^\top=M$, on obtient la symétrie de $\varphi$.

Sur la diagonale, $\varphi(U,U)$ est une variance. Elle est donc positive ou nulle et, d'après le 3) a), n'est nulle que pour la colonne nulle. Les propriétés d'un **produit scalaire réel** sont vérifiées. Sa norme est

$$\boxed{N(U)=\sqrt{\varphi(U,U)}=\sqrt{U^\top M U}}.$$

Pour un portefeuille, $N(U)$ est donc l'écart-type du rendement et $N(U)^2$ sa variance.

### Q27
> [!INDICATION]
> Le texte de c) manque dans l'extraction. Pour préparer la déduction demandée en d), comparer le carré de la norme d'un milieu aux carrés des normes de ses extrémités.

> [!INDICATION]
> Développer les carrés des normes d'une somme et d'une différence. Les termes mixtes ont des signes opposés.

#### Solution

**3) c)** Sans attribuer un libellé au passage manquant, on peut établir l'identité nécessaire à une preuve de d). Par bilinéarité et symétrie,

$$\begin{aligned}
N(U+W)^2&=N(U)^2+2\varphi(U,W)+N(W)^2,\\
N(U-W)^2&=N(U)^2-2\varphi(U,W)+N(W)^2.
\end{aligned}$$

En ajoutant, on trouve l'identité du parallélogramme. Exprimer $N(U+W)^2$ à partir de cette somme, puis diviser par $4$, donne l'identité du milieu :

$$\boxed{N\left(\frac{U+W}{2}\right)^2
=\frac{N(U)^2+N(W)^2}{2}-\frac14N(U-W)^2}.$$

Si $U,W$ sont distincts, le terme retranché est **strictement positif**. En particulier, deux colonnes distinctes de même norme ont un milieu de norme strictement inférieure à leur norme commune. C'est le caractère strict, et pas seulement l'inégalité triangulaire large, qui va exclure deux solutions optimales.

### Q28
> [!INDICATION]
> Supposer donnés deux portefeuilles optimaux distincts. Avant de comparer des variances, vérifier que le portefeuille moyen respecte encore les contraintes.

#### Solution

**3) d)** Soient $U,W$ deux portefeuilles de variance minimale $m$. La colonne $(U+W)/2$ est admissible : chaque coordonnée est une moyenne de proportions positives ou nulles, et la somme des coordonnées reste $1$.

Si $U\ne W$, l'identité du milieu donne

$$\begin{aligned}
N\left(\frac{U+W}{2}\right)^2
&=m-\frac14N(U-W)^2\\
&<m.
\end{aligned}$$

Le membre de gauche est la variance d'un portefeuille admissible : la dernière inégalité est impossible. Les deux colonnes sont donc égales. Avec l'existence obtenue par compacité, on a montré que **la matrice de covariance inversible assure l'existence d'un unique portefeuille de variance minimale**.

> [!METHODE]
> Cette preuve utilise une propriété du domaine et une propriété du critère. Le domaine contient le milieu de deux points admissibles ; le critère au milieu de deux points distincts est strictement inférieur à la moyenne de ses valeurs. Aucune hypothèse sur la position intérieure ou frontalière du minimum n'est nécessaire.

## Bilan

- **Écrire le domaine avant d'optimiser.** À deux actifs, un poids varie sur un segment. À trois actifs, une contrainte d'égalité élimine un poids mais laisse trois inégalités : le domaine est un triangle, pas le plan entier.
- **Distinguer existence, calcul et unicité.** La compacité donne l'existence sans fournir les poids. Les dérivées et l'étude du bord calculent les poids dans les exemples. En dimension quelconque, une comparaison au milieu suffit pour l'unicité si la matrice est inversible.
- **Choisir l'outil probabiliste selon ce qu'on demande.** Les covariances suffisent pour minimiser une variance. Pour une probabilité, on a utilisé successivement une standardisation normale, une aire sous une densité de convolution et le dénombrement de compositions d'un entier.
- **Savoir reconnaître les cas limites.** Une covariance assez négative peut permettre une variance nulle, sans que le rendement soit nul. Une matrice singulière n'interdit pas forcément l'unicité : dans la partie 1, le cas $c=-6$ conserve un unique portefeuille optimal.
