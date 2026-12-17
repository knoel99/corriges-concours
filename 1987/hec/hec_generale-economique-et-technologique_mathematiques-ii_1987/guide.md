# HEC Générale, économique et technologique — Mathématiques II 1987 · Corrigé guidé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | GPT-6.2 Astra | xhigh · ultrafast | 04/12/2026 | — |

## Présentation du sujet

Les observations sont $M_1=(0,0)$, $M_2=(1,1)$, $M_3=(-2,0)$. Quatre critères d’ajustement donnent des droites différentes selon la façon de mesurer les écarts et la direction de projection. Ensuite, un quatrième point modifie la corrélation et la régression. Tenir distincts le plan des observations $(x,y)$ et le plan des paramètres $(a,b)$ où l’on cherche une droite. Les questions sur la régression se simplifient en conservant les équations de minimisation, plutôt qu’en différenciant une nouvelle fraction.

## Partie I

On écrit $D:y=ax+b$. Tant que la projection est verticale, les écarts sont simplement les valeurs absolues des écarts en ordonnées.

### Question 1.a

> [!INDICATION]
> Une projection verticale conserve l’abscisse du point projeté.

#### Solution

Les projetés sont $(0,b)$, $(1,a+b)$ et $(-2,b-2a)$. Ainsi **$M_1m_1=|b|$, $M_2m_2=|a+b-1|$, $M_3m_3=|2a-b|$.**

### Question 1.b

> [!INDICATION]
> Repérer les deux abscisses où les expressions à l’intérieur des valeurs absolues changent de signe.

> [!INDICATION]
> Comparer leurs positions, puis écrire les pentes des segments.

#### Solution

Posons $u=b/2$ et $v=1-b$. Alors $\varphi(x)=2|x-u|+|x-v|$. À gauche des deux sommets, la pente vaut $-3$, à droite elle vaut $3$. Si $b<2/3$, on a $u<v$ et la pente intermédiaire est $1$. Si $b>2/3$, on a $v<u$ et la pente intermédiaire vaut $-1$. Lorsque $b=2/3$, les sommets coïncident et $\varphi(x)=3|x-1/3|$. Les valeurs aux deux cassures sont $\varphi(u)=|u-v|$ et $\varphi(v)=2|u-v|$. Pentes et cassures déterminent les tracés, dont trois exemples figurent ci-dessous. **Dans les trois cas, le minimum est atteint uniquement en $x=b/2$.**

![Graphes des trois configurations de la somme des écarts absolus, avec leurs minimums.](figures/mediane-1987.svg)

### Question 1.c

> [!INDICATION]
> Après minimisation en a, il reste une somme de deux valeurs absolues en b.

#### Solution

Pour $b$ fixé, $f(a,b)=|b|+\varphi(a)$ est minimal pour $a=b/2$. Cette valeur minimale est $|b|+|3b/2-1|$. Ses pentes successives, séparées par $b=0$ et $b=2/3$, valent $-5/2,-1/2,5/2$. Son minimum unique est obtenu en $b=2/3$, pour une valeur $2/3$. Ainsi **$(a_1,b_1)=(1/3,2/3)$ et $D_1:y=x/3+2/3$**. Le tracé comparatif de la question 3 montre cette droite passant par $M_2$ et $M_3$.

### Question 2.a

> [!INDICATION]
> Chaque inégalité enferme le point entre deux droites parallèles.

> [!INDICATION]
> Comparer les contraintes imposées à x quand y vaut au plus un tiers.

#### Solution

$E_1$ est la bande $-1/3\le y\le1/3$, $E_2$ la bande $2x-1/3\le y\le2x+1/3$, et $E_3$ la bande $2/3-x\le y\le4/3-x$. Les frontières sont incluses. Dans leur intersection, $y\le1/3$ et $x+y\ge2/3$ imposent $x\ge1/3$. En outre $2x\le y+1/3\le2/3$, donc $x\le1/3$. Il vient $x=y=1/3$. Ce point vérifie bien les trois inégalités. **L’intersection est le singleton $\{(1/3,1/3)\}$.**

![Bandes définies par les trois contraintes et leur point commun.](figures/bandes-1987.svg)

### Question 2.b

> [!INDICATION]
> Dans les trois bandes, lire maintenant x comme la pente a et y comme l’ordonnée à l’origine b.

#### Solution

D’après 1.a, $g(a,b)\le1/3$ équivaut exactement à $(a,b)\in E_1\cap E_2\cap E_3$. Au seul point de cet ensemble, les trois écarts valent $1/3$. Ailleurs l’un des écarts dépasse $1/3$. **Le minimum unique est $1/3$, pour $(a_2,b_2)=(1/3,1/3)$ et $D_2:y=x/3+1/3$**, tracée à la question 3.

### Question 3

> [!INDICATION]
> Dériver la somme des carrés en b, puis substituer le minimiseur. Examiner le coefficient dominant des deux quadratiques.

#### Solution

On a $h(a,b)=b^2+(a+b-1)^2+(b-2a)^2$. Comme $\partial_bh=2(3b-a-1)$ et $\partial_b^2h=6>0$, le minimum en $b$ est atteint uniquement en $b=(a+1)/3$. Il vaut $\frac23(7a^2-4a+1)$. Ce polynôme strictement convexe a son minimum en $a=2/7$, donc $b=3/7$. **$D_3:y=2x/7+3/7$ est la droite de régression de $Y$ sur $X$**, obtenue par moindres carrés verticaux.

![Nuage des trois observations et droites D₁, D₂, D₃.](figures/droites-1987.svg)

### Question 4.a

> [!INDICATION]
> Écrire le projeté comme le point de départ augmenté d’un multiple du vecteur (1,m).

#### Solution

Pour $m\ne a$, on a $m_i=M_i+t_i(1,m)$ avec $t_i=(ax_i+b-y_i)/(m-a)$. Les coordonnées sont donc
$m_1=(t_1,mt_1)$, $m_2=(1+t_2,1+mt_2)$, $m_3=(-2+t_3,mt_3)$, où
$t_1=b/(m-a)$, $t_2=(a+b-1)/(m-a)$, $t_3=(b-2a)/(m-a)$. Les distances au carré sont $(1+m^2)t_i^2$, donc

$$
\boxed{h_m(a,b)=\frac{1+m^2}{(a-m)^2}\,[b^2+(a+b-1)^2+(b-2a)^2].}
$$

### Question 4.b

> [!INDICATION]
> Réutiliser le minimum en b de la question 3.

> [!INDICATION]
> Étudier le signe de la dérivée de θ de chaque côté de son pôle.

#### Solution

Pour $a$ fixé, le facteur devant les crochets est positif et indépendant de $b$, donc le minimum unique reste $b=(a+1)/3$. Il vaut $\frac23(1+m^2)\theta(a)$ avec $\theta(a)=(7a^2-4a+1)/(a-m)^2$. Supposons $m\ne2/7$. Alors

$$
\theta'(a)=\frac{(4-14m)a+4m-2}{(a-m)^3},\qquad A=\frac{1-2m}{2-7m}.
$$

Le numérateur s’annule en $A$. On a $A-m=(7m^2-4m+1)/(2-7m)$, où $7m^2-4m+1>0$. Aux deux infinis, $\theta\to7$, et de part et d’autre de $m$, $\theta\to+\infty$.

- Si $m<2/7$, $A>m$. Sur $]-\infty,m[$, $\theta$ croît de 7 à $+\infty$. Sur $]m,A]$ elle décroît de $+\infty$ à $\theta(A)$, puis croît sur $[A,+\infty[$ vers 7.
- Si $m>2/7$, $A<m$. Sur $]-\infty,A]$ elle décroît de 7 à $\theta(A)$, puis croît sur $[A,m[$ vers $+\infty$. Sur $]m,+\infty[$ elle décroît de $+\infty$ vers 7.

Dans les deux cas, $\theta(A)<7$ et c’est l’unique minimum global. **$a_4=(1-2m)/(2-7m)$ et $b_4=(1-3m)/(2-7m)$** donnent l’unique droite cherchée.

### Question 4.c

> [!INDICATION]
> Compléter le carré au numérateur pour la pente exceptionnelle.

#### Solution

Pour $m=2/7$, $7a^2-4a+1=7(a-2/7)^2+3/7$. Ainsi $\theta(a)=7+3/[7(a-2/7)^2]>7$ pour tout $a$ admissible. L’infimum 7 est approché quand $|a|\to\infty$ mais jamais atteint. **Il n’existe pas de droite de la forme demandée qui minimise $h_m$ dans ce cas.**

## Partie II

Le point supplémentaire est $M_0=(x_0,y_0)$. Les trois premiers points sont maintenus, de sorte que les deux variances restent strictement positives pour tout $M_0$.

### Question 1.a

> [!INDICATION]
> Calculer les trois moyennes de produits utiles, puis centrer.

#### Solution

Avec la convention des moyennes empiriques, $\bar x=-1/3$, $\bar y=1/3$, $\overline{x^2}=5/3$, $\overline{y^2}=1/3$, $\overline{xy}=1/3$. Ainsi $V_X=\overline{x^2}-\bar x^2=14/9$, $V_Y=2/9$ et $C_{XY}=\overline{xy}-\bar x\bar y=4/9$. **$\rho=C_{XY}/\sqrt{V_XV_Y}=2/\sqrt7$.**

### Question 1.b

> [!INDICATION]
> Employer les sommes brutes des quatre valeurs. Les dénominateurs de covariance et variances se simplifient dans le rapport.

#### Solution

En posant $x=x_0,y=y_0$, les sommes $\sum x_i$, $\sum y_i$, $\sum x_iy_i$, $\sum x_i^2$, $\sum y_i^2$ valent $x-1$, $y+1$, $xy+1$, $x^2+5$, $y^2+1$. Par la formule de 1.a appliquée aux quatre observations,

$$
\boxed{\rho(M_0)=\frac{4(xy+1)-(x-1)(y+1)}
{\sqrt{\bigl[4(x^2+5)-(x-1)^2\bigr]\bigl[4(y^2+1)-(y+1)^2\bigr]}}.}
$$

### Question 1.c

> [!INDICATION]
> Comparer les termes dominants lorsque le point supplémentaire s’éloigne.

> [!INDICATION]
> Pour les valeurs extrêmes de corrélation, se rappeler la condition d’égalité dans Cauchy–Schwarz.

#### Solution

Le dénominateur de II.1.b est strictement positif car les abscisses initiales ne sont pas toutes identiques, et les ordonnées non plus. Les fonctions $\alpha(k)=\rho(5+k,k)$ et $\beta(k)=\rho(5+k,-k)$ sont donc continues. Pour $k=0$, leur numérateur vaut $4-(5-1)=0$, donc **$\alpha(0)=\beta(0)=0$**. Pour $k\to+\infty$, le numérateur est équivalent à $3k^2$ chez $\alpha$ et à $-3k^2$ chez $\beta$. Le dénominateur est dans les deux cas équivalent à $3k^2$. **Les limites sont 1 et $-1$.**

Par continuité, chaque $r\in[0,1[$ est atteint par $\alpha$ et chaque $r\in]-1,0]$ par $\beta$. **Toutes les valeurs de $]-1,1[$ sont atteintes.** L’égalité $|\rho|=1$ exigerait que les valeurs centrées de $X$ et de $Y$ soient proportionnelles, donc que les quatre points soient alignés. Les trois points fixes ne le sont pas. **Ni 1 ni $-1$ ne peut être atteint.**

### Question 2.a

> [!INDICATION]
> Pour que D soit la droite de régression, écrire les deux équations normales sur les résidus. Quelle information la première impose-t-elle au nouveau résidu ?

#### Solution

Posons $R_i=y_i-ax_i-b$, $d=3b-a-1$. La droite de régression est caractérisée par $\sum_{i=0}^3 R_i=0$ et $\sum_{i=0}^3x_iR_i=0$ (annulation des dérivées de la somme des carrés, qui a un unique minimum car les abscisses sont distinctes pour au moins deux points). Pour les trois points fixes, les deux sommes valent respectivement $-d$ et $1-5a+b$. Il faut et il suffit donc que $R_0=d$ et $x_0d=5a-b-1$. Si $d\ne0$, **l’unique point est**

$$
\boxed{x_0=\frac{5a-b-1}{3b-a-1},\qquad y_0=ax_0+b+(3b-a-1).}
$$

### Question 2.b

> [!INDICATION]
> Que deviennent les deux équations lorsque le nouveau résidu est nul ?

#### Solution

Si $d=0$, il faut $R_0=0$ et $5a-b-1=0$. Avec $3b-a-1=0$, cette dernière égalité donne $a=2/7,b=3/7$. Si le couple diffère de celui-ci, **aucun point $M_0$ ne convient.**

### Question 2.c

> [!INDICATION]
> Si les trois premières observations ont déjà leur droite optimale, que peut apporter un point placé sur cette droite ?

> [!INDICATION]
> Réciproquement, utiliser le fait que chaque droite de régression passe par le centre du nuage.

#### Solution

Pour $(a,b)=(2/7,3/7)$, les deux conditions de II.2.a se réduisent à $R_0=0$. **L’ensemble cherché est toute la droite $D_3$.**

Géométriquement, ajouter un point situé sur $D_3$ ajoute une erreur nulle au minimum précédent, et ne peut améliorer aucune autre droite. Réciproquement, si $D_3$ reste droite de régression, elle contient les centres de gravité des deux nuages. Le centre des quatre points est le barycentre du centre des trois anciens points (poids 3) et de $M_0$ (poids 1). Comme les deux centres appartiennent à $D_3$, $M_0$ y appartient aussi.

## Bilan

La somme des écarts absolus se règle par les changements de pente, le maximum par une intersection de bandes, et la somme des carrés par des équations linéaires. Pour la projection oblique, le seul facteur nouveau dépend de la pente et modifie profondément la question de l’existence du minimum. Les deux équations normales fournissent aussi un moyen direct de construire l’observation supplémentaire qui impose une droite donnée.
