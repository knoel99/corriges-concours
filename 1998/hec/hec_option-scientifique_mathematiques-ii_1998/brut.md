# HEC Option scientifique — Mathématiques II 1998 · Corrigé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | GPT-6.2 Astra | max · vitesse non renseignée | non renseignée | — |

## Présentation du sujet

L'épreuve, d'une durée de quatre heures sans calculatrice, porte sur la minimisation de la variance du rendement d'un portefeuille. Les proportions investies sont positives ou nulles et leur somme vaut $1$. Les rendements sont exprimés en pourcentage : le seuil $4$ signifie un rendement de $4\,\%$.

Le préliminaire établit l'existence d'un portefeuille optimal. Les parties 1 à 3 le déterminent dans plusieurs modèles à deux ou trois actifs. La partie 4 donne une condition générale d'unicité. Les repères en gras dans les solutions reprennent les numéros et lettres du sujet.

## Préliminaire

### Q1
#### Solution

**1)** En notant $A[i,j]=\operatorname{cov}(R_i,R_j)$, on a

$$V(R)=\sum_{i=1}^n\sum_{j=1}^n x_i A[i,j]x_j.$$

La diagonale fournit les termes de variance ; chaque covariance hors diagonale intervient deux fois. Avec les déclarations du sujet :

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

### Q2
#### Solution

**2)** L'ensemble $H$ est non vide, car il contient $(1,0,\ldots,0)$. Pour tout portefeuille, $0\le x_i\le 1$ : ainsi $H$ est borné. Étant fermé par hypothèse, il est compact dans $\mathbb R^n$. La fonction $F$, polynomiale, est continue. **Elle atteint donc son minimum sur $H$.**

## Partie 1

### Q3
#### Solution

**1)** Pour tout réel $t$, la variance de $X+tY$ est positive ou nulle :

$$12+2ct+3t^2\ge 0.$$

En prenant $t=-c/3$, on obtient $12-c^2/3\ge 0$, d'où

$$\boxed{|c|\le 6}.$$

### Q4
#### Solution

**2) a)** Pour $R=aX+(1-a)Y$, la bilinéarité de la covariance donne

$$V(R)=12a^2+3(1-a)^2+2ca(1-a).$$

En développant :

$$\boxed{V(R)=(15-2c)a^2+2(c-3)a+3}.$$

### Q5
#### Solution

**2) b)** Posons $D=15-2c$. Comme $c\le 6$, on a $D\ge 3$. La dérivée $h'(a)=2Da+2(c-3)$ est strictement croissante et s'annule en $a_0=(3-c)/D$.

- Si $-6\le c<3$, alors $a_0>0$ et $1-a_0=(12-c)/D>0$. La fonction $h$ décroît strictement sur $[0,a_0]$, puis croît strictement sur $[a_0,1]$. L'unique portefeuille optimal est
  $$\boxed{\left(\frac{3-c}{15-2c},\frac{12-c}{15-2c}\right)}.$$
  La variance minimale vaut $h(a_0)=3-(3-c)^2/D$, soit $(36-c^2)/(15-2c)$.
- Si $3\le c\le 6$, alors $h'(0)\ge 0$ et $h'(a)>0$ pour $a>0$. La fonction $h$ croît strictement sur $[0,1]$, y compris pour $c=3$. **L'unique portefeuille optimal est $(0,1)$, de variance $3$.**

### Q6
#### Solution

**3) a)** Pour $c=-6$, on a $h(a)=3(3a-1)^2$. Ainsi,

$$\boxed{(a,1-a)=\left(\tfrac13,\tfrac23\right),\qquad V_{\min}=0}.$$

Le rendement est **presque sûrement constant**, égal à $(E(X)+2E(Y))/3$. Il n'est pas nécessairement nul.

### Q7
#### Solution

**3) b)** L'indépendance entraîne $c=0$. D'après le 2) b), l'unique portefeuille optimal est

$$\boxed{\left(\tfrac15,\tfrac45\right)}.$$

Sa variance vaut $12/5$.

### Q8
#### Solution

**4)** Le rendement $R=(X+4Y)/5$ est gaussien, comme combinaison linéaire de gaussiennes indépendantes. Ses paramètres sont

$$\begin{aligned}
E(R)&=\frac{6+4\cdot 3}{5}=\frac{18}{5},\\
V(R)&=\frac{12+16\cdot 3}{25}=\frac{12}{5}.
\end{aligned}$$

Ainsi $\boxed{R\sim\mathcal N(18/5,12/5)}$, le second paramètre étant la variance. Avec $\Phi$ la fonction de répartition normale centrée réduite, on obtient

$$\begin{aligned}
P(R\ge 4)
&=1-\Phi\left(\frac{4-18/5}{\sqrt{12/5}}\right)\\
&=1-\Phi(1/\sqrt{15}).
\end{aligned}$$

La valeur fournie donne $\boxed{P(R\ge 4)\simeq 0{,}40}$.

### Q9
#### Solution

**5) a)** Pour une loi uniforme sur $[0,b]$, l'espérance est $b/2$ et la variance $b^2/12$. D'où :

| Variable | Espérance | Variance |
|---|---:|---:|
| $X$ | $6$ | $12$ |
| $Y$ | $3$ | $3$ |

### Q10
#### Solution

**5) b)** Par changement d'échelle, $\boxed{4Y\sim\mathcal U([0,24])}$. Les variables $X$ et $4Y$ sont indépendantes. Par convolution, la densité de $S=X+4Y$ en $s$ est la longueur de $[0,12]\cap[s-24,s]$ divisée par $12\cdot24$. Ainsi, une densité est

$$f_S(s)=
\begin{cases}
s/288 & \text{si }0\le s<12,\\
1/24 & \text{si }12\le s\le 24,\\
(36-s)/288 & \text{si }24<s\le 36,\\
0 & \text{sinon}.
\end{cases}$$

Son graphe relie par des segments les points $(0,0)$, $(12,1/24)$, $(24,1/24)$ et $(36,0)$, et coïncide ailleurs avec l'axe des abscisses.

```text
f_S
1/24              ●───────────●
                ╱               ╲
              ╱                   ╲
            ╱                       ╲
   0 ─────●                           ●───── s
          0       12          24      36
```

### Q11
#### Solution

**5) c)** Comme $R=S/5$, il faut intégrer la densité de $S$ à partir de $20$. L'aire comprend un rectangle jusqu'à $24$, puis un triangle :

$$\begin{aligned}
P(R\ge 4)
&=\frac{24-20}{24}+\frac12(36-24)\frac1{24}\\
&=\boxed{\frac5{12}}.
\end{aligned}$$

## Partie 2

### Q12
#### Solution

**1)** Les données de covariance donnent

$$V(R)=2x^2+6y^2+6z^2-2xy+4xz+2yz.$$

La contrainte de budget impose $z=1-x-y$. Par substitution,

$$V(R)=4x^2+10y^2+4xy-8x-10y+6=f(x,y).$$

Les portefeuilles correspondent bijectivement aux points de

$$\boxed{K=\{(x,y):x\ge 0,\ y\ge 0,\ x+y\le 1\}}.$$

Minimiser la variance revient donc à minimiser $f$ sur le triangle fermé suivant, intérieur et côtés compris :

```text
y
1 ●
  │╲
  │ ╲   x+y=1
  │ K╲
0 ●───●──── x
  0   1
```

### Q13
#### Solution

**2) a)** Les équations du gradient nul sont $8x+4y-8=0$ et $4x+20y-10=0$. Leur unique solution est $(x_0,y_0)=(5/6,1/3)$. Or

$$f(x,y)=1+(2x+y-2)^2+9(y-1/3)^2.$$

Les deux carrés s'annulent simultanément au seul point $(x_0,y_0)$. Ainsi, $f$ y admet un **minimum strict, même global sur $\mathbb R^2$, de valeur $1$**.

### Q14
#### Solution

**2) b)** Un minimum sur l'ouvert $K_0$ serait un point critique de $f$. Or l'unique point critique vérifie $x_0+y_0=7/6>1$. **Il n'y a pas de minimum sur $K_0$.**

### Q15
#### Solution

**3) a)** Sur chaque côté, le paramètre varie dans $[0,1]$. La mise sous forme canonique donne :

| Côté | Restriction de $f$ | Point minimisant | Minimum |
|---|---|---|---:|
| $K_1$ | $f(0,y)=10(y-1/2)^2+7/2$ | $(0,1/2)$ | $7/2$ |
| $K_2$ | $f(x,0)=4(x-1)^2+2$ | $(1,0)$ | $2$ |
| $K_3$ | $f(x,1-x)=10(x-7/10)^2+11/10$ | $(7/10,3/10)$ | $11/10$ |

Dans chaque ligne, le carré s'annule en un unique point du côté considéré.

### Q16
#### Solution

**3) b)** Le minimum existe ; il ne se trouve pas dans $K_0$, donc il est sur l'un des trois côtés. La plus petite des trois valeurs est $11/10$, atteinte uniquement sur $K_3$ en $(7/10,3/10)$. Le troisième poids est alors nul :

$$\boxed{(x,y,z)=\left(\tfrac7{10},\tfrac3{10},0\right),\qquad V_{\min}=\tfrac{11}{10}}.$$

## Partie 3

### Q17
#### Solution

**1) a)** La variance de la somme comprend trois variances égales à $1$ et trois termes de covariance comptés deux fois :

$$\boxed{V(X+Y+Z)=3+6c}.$$

Sa positivité donne $c\ge-1/2$. D'autre part, $V(X-Y)=2-2c\ge 0$, donc $\boxed{c\in[-1/2,1]}$.

### Q18
#### Solution

**1) b)** En utilisant $(x+y+z)^2=1$, on obtient

$$\begin{aligned}
V(R)&=x^2+y^2+z^2+2c(xy+xz+yz)\\
&=(1-c)(x^2+y^2+z^2)+c\\
&=(1-c)\left[(x-1/3)^2+(y-1/3)^2+(z-1/3)^2\right]+\frac{1+2c}{3}.
\end{aligned}$$

Puisque $c\ne 1$, le coefficient $1-c$ est strictement positif. Les trois carrés sont simultanément nuls pour un unique portefeuille :

$$\boxed{(x,y,z)=\left(\tfrac13,\tfrac13,\tfrac13\right),\qquad V_{\min}=\frac{1+2c}{3}}.$$

### Q19
#### Solution

**2) a)** Chacune des géométriques de paramètre $1/2$ sur $\mathbb N^*$ a pour espérance $2$ et pour variance $2$. Les constantes ajoutées n'affectent ni les variances ni les covariances. L'indépendance de $A,B,C$ donne :

| Variable | Espérance | Variance |
|---|---:|---:|
| $X=B+C$ | $4$ | $4$ |
| $Y=A+C+1$ | $5$ | $4$ |
| $Z=A+B+2$ | $6$ | $4$ |

Dans la covariance de $X,Y$, seul subsiste $V(C)$ ; pour $X,Z$, c'est $V(B)$, et pour $Y,Z$, c'est $V(A)$. **Chacune des trois covariances vaut $2$.**

### Q20
#### Solution

**2) b)** Avec ces variances et covariances, et puisque $x+y+z=1$,

$$V(R)=2(x^2+y^2+z^2)+2.$$

La somme des carrés est au moins $1/3$, avec égalité uniquement lorsque les trois poids sont égaux, d'après la décomposition du 1) b). Ainsi,

$$\boxed{(x,y,z)=\left(\tfrac13,\tfrac13,\tfrac13\right),\qquad V_{\min}=\tfrac83}.$$

### Q21
#### Solution

**2) c)** Posons $S=A+B+C$. Pour $k\ge3$, chaque triplet d'entiers strictement positifs de somme $k$ a probabilité $2^{-k}$ par indépendance. Il y a $\binom{k-1}{2}$ tels triplets, par choix de deux coupures parmi $k-1$. La loi est donc

$$P(S=k)=
\begin{cases}
\binom{k-1}{2}2^{-k} & \text{pour } k\in\mathbb N,\ k\ge3,\\
0 & \text{pour les autres entiers}.
\end{cases}$$

Pour le portefeuille trouvé, $R=(2S+3)/3$. Par conséquent,

$$\begin{aligned}
P(R\ge5)&=P(S\ge6)\\
&=1-\left(\frac18+\frac3{16}+\frac6{32}\right)\\
&=\boxed{\frac12}.
\end{aligned}$$

## Partie 4

### Q22
#### Solution

**1)** Pour toute colonne réelle $U$ de coordonnées $x_i$, la bilinéarité de la covariance donne

$$\begin{aligned}
V(T)&=\sum_{i=1}^n\sum_{j=1}^n x_i x_j\operatorname{cov}(R_i,R_j)\\
&=\boxed{U^\top M U}.
\end{aligned}$$

### Q23
#### Solution

**2) a)** Par symétrie de la covariance, $M$ est réelle symétrique. Le théorème spectral assure que **$M$ est diagonalisable dans une base orthonormée réelle**.

### Q24
#### Solution

**2) b)** Soit $U\ne0$ un vecteur propre de $M$ associé à $\lambda$. Alors $U^\top M U=\lambda U^\top U$. Le membre de gauche est une variance et $U^\top U>0$. Donc $\boxed{\lambda\ge 0}$.

### Q25
#### Solution

**3) a)** Si $M$ est inversible, ses valeurs propres $\lambda_i$ sont toutes strictement positives. En notant $u_i$ les coordonnées de $U$ dans une base orthonormée de vecteurs propres, on a

$$U^\top M U=\sum_{i=1}^n\lambda_i u_i^2.$$

Cette somme ne s'annule que si chaque $u_i$ est nul. Ainsi, $\boxed{U^\top M U=0\ \Longrightarrow\ U=0}$.

### Q26
#### Solution

**3) b)** L'application $\varphi(U,W)=U^\top M W$ est bilinéaire par les règles du produit matriciel. Elle est symétrique car $M^\top=M$. Enfin, $\varphi(U,U)\ge 0$ par le 1), avec égalité seulement pour $U=0$ par le 3) a). **C'est un produit scalaire**, de norme associée

$$\boxed{N(U)=\sqrt{U^\top M U}}.$$

### Q27
#### Solution

**3) c)** Le libellé de cet item n'est pas lisible dans l'extrait. Le résultat intermédiaire suivant permet de traiter d) sans présumer du texte manquant. En développant $N(U+W)^2$ et $N(U-W)^2$ par bilinéarité, puis en les ajoutant, on obtient

$$\boxed{N\left(\frac{U+W}{2}\right)^2
=\frac{N(U)^2+N(W)^2}{2}-\frac{N(U-W)^2}{4}}.$$

En particulier, pour deux colonnes distinctes de même norme, la norme de leur milieu est strictement plus petite que leur norme commune.

### Q28
#### Solution

**3) d)** Supposons que deux portefeuilles distincts $U,W$ réalisent la variance minimale $m$. Leur milieu est un portefeuille : ses coefficients sont positifs ou nuls et leur somme vaut $1$. Sa variance est

$$N\left(\frac{U+W}{2}\right)^2=m-\frac14N(U-W)^2<m,$$

ce qui contredit la définition de $m$. L'existence ayant été établie au préliminaire, **si $M$ est inversible, il existe un unique portefeuille de variance minimale**.

## Bilan

La continuité sur l'ensemble compact des portefeuilles donne l'existence du minimum. Sa position dépend des covariances : il peut être intérieur, situé sur un côté, ou même en un sommet. L'inversibilité de la matrice de covariance donne l'unicité par l'inégalité stricte au milieu de deux portefeuilles distincts. En revanche, connaître cette matrice et les espérances ne suffit pas pour calculer une probabilité de dépassement : les deux modèles de la partie 1 l'illustrent.
