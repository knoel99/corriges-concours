# HEC Option scientifique — Mathématiques II 1996 · Corrigé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | GPT-6.2 Astra | max · vitesse non renseignée | non renseignée | — |

## Présentation du sujet

Le critère de comparaison des stratégies est l'espérance $g_n$ du prix de vente. Avec $n$ observations indépendantes de même loi, on accepte la première observation qui atteint son seuil ; si les $n-1$ premières ont été refusées, on accepte obligatoirement $X_n$. Le préliminaire étudie une suite qui donnera la valeur de la stratégie optimale dans le modèle uniforme continu. La partie I traite d'une loi uniforme discrète, la partie II de la loi uniforme sur $[0,1]$.

Pour un seuil constant $b$, notons $A_k(b)$ l'événement « les $k$ premières observations sont strictement inférieures à $b$ », avec $A_0(b)=\Omega$.

## Préliminaire

### Q1
#### Solution

**1.a.** Programme Pascal :

```pascal
program CentTermes;
var
  k: integer;
  u: double;
begin
  u := 0.5;
  for k := 1 to 100 do
  begin
    writeln(k:3, ' ', u:0:10);
    if k < 100 then
      u := (1.0 + u*u) / 2.0;
  end;
end.
```

À l'affichage de rang $k$, la variable `u` contient $u_k$.

### Q2
#### Solution

**1.b.** En appliquant 99 fois la récurrence à partir de $u_1=1/2$, on obtient

$$\boxed{u_{100}\simeq 0{,}9812084403}$$

soit, en particulier, $0{,}9812$ à $10^{-4}$ près.

### Q3
#### Solution

**2.a.** La fonction $h:x\mapsto (1+x^2)/2$ a pour dérivée $h'(x)=x$. Elle est strictement croissante sur $[0,1]$, convexe, et son image est $[1/2,1]$. De plus,

$$\boxed{h(x)-x=\frac{(1-x)^2}{2}}$$

Son graphe est au-dessus de la première bissectrice ; son unique point fixe est $1$.

### Q4
#### Solution

**2.b.** Comme $h([0,1[)\subset[1/2,1[$, une récurrence à partir de $u_1=1/2$ donne $1/2\le u_n<1$. Par conséquent,

$$u_{n+1}-u_n=\frac{(1-u_n)^2}{2}>0.$$

**La suite est strictement croissante.**

### Q5
#### Solution

**2.c.** Croissante et majorée par $1$, la suite converge vers un réel $\ell\in[1/2,1]$. La continuité de $h$ donne $\ell=h(\ell)$. D'après la question 2.a,

$$\boxed{\lim_{n\to\infty}u_n=1}$$

### Q6
#### Solution

**3.a.** Posons $v_n=1-u_n$. Alors $v_1=1/2$, $v_n>0$ et

$$v_{n+1}=v_n\left(1-\frac{v_n}{2}\right).$$

Par soustraction des inverses,

$$\boxed{\frac1{v_{n+1}}-\frac1{v_n}=\frac1{2-v_n}}$$

Le membre de droite est supérieur à $1/2$. En sommant les accroissements depuis le rang $1$, et en utilisant $1/v_1=2$, on obtient

$$\boxed{\frac1{v_n}\ge\frac{n+3}{2}\qquad(n\ge1)}$$

### Q7
#### Solution

**3.b.** Pour $0\le x\le1$,

$$\frac{1+x}{2}-\frac1{2-x}=\frac{x(1-x)}{2(2-x)}\ge0.$$

L'inégalité est stricte à l'intérieur de l'intervalle, avec égalité aux deux bornes. En l'appliquant à $v_n$ puis en utilisant $v_n\le 2/(n+3)$, il vient

$$\frac1{v_{n+1}}-\frac1{v_n}\le\frac12+\frac1{n+3}.$$

Pour $k\ge2$, la stricte décroissance de $x\mapsto 1/x$ donne $1/k<\int_{k-1}^k dx/x$. Ainsi,

$$\boxed{\sum_{k=2}^n\frac1k<\ln n\qquad(n\ge2)}$$

En sommant la majoration des accroissements, pour $n\ge1$,

$$
\begin{aligned}
\frac1{v_n}
&\le\frac{n+3}{2}+\sum_{k=4}^{n+2}\frac1k\\
&=\frac{n+2}{2}-\frac13+\sum_{k=2}^{n+2}\frac1k\\
&<\frac{n+2}{2}+\ln(n+2).
\end{aligned}
$$

### Q8
#### Solution

**3.c.** Les bornes de 3.a et 3.b, divisées par $n$, tendent toutes deux vers $1/2$. Donc $1/(nv_n)\to1/2$ et

$$\boxed{v_n\sim\frac2n}$$

## Partie I — Exemples d'expériences aléatoires discrètes

### Q9
#### Solution

**I.1. Première stratégie.** Le seuil $0$ est atteint dès le premier tirage. Ainsi $G_n=X_1$, et

$$
\begin{aligned}
g_n&=\frac1{r(r+1)}\sum_{j=0}^r j\\
&=\boxed{\frac12}.
\end{aligned}
$$

### Q10
#### Solution

**I.2.a. Deuxième stratégie.** Posons $m=(r-1)/2$. Les indices strictement inférieurs à $r/2$ sont $0,\ldots,m$, soit exactement la moitié des $r+1$ indices. Ainsi,

$$\boxed{\mathbb P(X_1<1/2)=\frac12}$$

### Q11
#### Solution

**I.2.b.** Pour $0\le j\le m$, le gain $j/r$ ne peut être réalisé qu'au dernier tirage :

$$\{G_n=j/r\}=A_{n-1}(1/2)\cap\{X_n=j/r\}.$$

Pour $m+1\le j\le r$, en distinguant le rang de la vente, on a l'union disjointe

$$\{G_n=j/r\}=\bigcup_{k=1}^n\bigl(A_{k-1}(1/2)\cap\{X_k=j/r\}\bigr).$$

Par indépendance, le terme de rang $k$ a pour probabilité $2^{1-k}/(r+1)$. La somme géométrique dans le second cas donne la **loi du gain** :

$$
\mathbb P(G_n=j/r)=
\begin{cases}
\dfrac{2}{r+1}\,2^{-n},&0\le j\le m,\\[4pt]
\dfrac{2}{r+1}(1-2^{-n}),&m+1\le j\le r.
\end{cases}
$$

### Q12
#### Solution

**I.2.c.** La moitié basse de la grille reçoit la probabilité totale $2^{-n}$. À l'intérieur de chaque moitié, les gains sont équiprobables. Leurs moyennes respectives sont $L=(r-1)/(4r)$ et $H=(3r+1)/(4r)$, demi-sommes des valeurs extrêmes. Il en résulte

$$
\begin{aligned}
g_n&=2^{-n}L+(1-2^{-n})H\\
&=\boxed{\frac{3r+1}{4r}-\frac{r+1}{2r}\,2^{-n}}.
\end{aligned}
$$

La suite est strictement croissante. À $r$ fixé,

$$\boxed{\lim_{n\to\infty}g_n=\frac{3r+1}{4r}}$$

C'était prévisible : la probabilité de refuser les $n-1$ premières observations tend vers zéro, et la première valeur acceptée au seuil est uniforme sur la moitié haute. À $n$ fixé, en faisant tendre $r$ vers l'infini parmi les impairs,

$$\boxed{\lim_{r\to\infty}g_n=\frac34-\frac1{2^{n+1}}}$$

### Q13
#### Solution

**I.3.a. Troisième stratégie.** Notons $q=r/(r+1)$ la probabilité qu'un tirage soit inférieur à $1$. Pour $j<r$,

$$\{G_n=j/r\}=A_{n-1}(1)\cap\{X_n=j/r\}.$$

Le gain vaut $1$ si et seulement si au moins un des $n$ tirages vaut $1$. Par indépendance,

$$
\mathbb P(G_n=j/r)=
\begin{cases}
\dfrac{q^{n-1}}{r+1},&0\le j<r,\\[4pt]
1-q^n,&j=r.
\end{cases}
$$

### Q14
#### Solution

**I.3.b.** Si l'un des $n-1$ premiers tirages vaut $1$, le gain vaut $1$. Sinon, le dernier tirage, indépendant des précédents, a pour espérance $1/2$. Donc

$$\boxed{g_n=1-\frac12\left(\frac r{r+1}\right)^{n-1}}$$

Puisque $0<q<1$, la suite est strictement croissante et **tend vers $1$ à $r$ fixé** : avec une probabilité tendant vers $1$, on rencontre effectivement la valeur maximale. À $n$ fixé, $q\to1$ lorsque $r\to\infty$, donc **$g_n\to1/2$**.

### Q15
#### Solution

**I.4. Comparaison.** Notons $g_n^{(j)}$ l'espérance de la stratégie $j$. À un tirage, toutes valent $1/2$. Dès $n=2$, les stratégies 2 et 3 améliorent strictement la vente immédiate. Entre elles, il n'y a pas d'ordre uniforme. En effet,

$$g_2^{(2)}-g_2^{(3)}=\frac{(r-1)^2}{8r(r+1)}>0,$$

mais, à $r$ fixé, la stratégie 3 finit par l'emporter car sa limite est $1$, contre $(3r+1)/(4r)<1$. À l'inverse, à $n\ge2$ fixé et pour $r$ assez grand, la stratégie 2 est meilleure : sa limite est strictement supérieure à $1/2$, alors qu'attendre exactement $1$ ne procure plus d'avantage à la limite.

## Partie II — Exemples d'expériences aléatoires continues

### Q16
#### Solution

**II.1.** Comme $G_1=X_1$ est uniforme sur $[0,1]$, sa fonction de répartition est

$$
F_1(t)=
\begin{cases}
0,&t<0,\\
t,&0\le t<1,\\
1,&t\ge1.
\end{cases}
$$

### Q17
#### Solution

**II.2. Première stratégie.** Le seuil $0$ entraîne la vente immédiate. Ainsi $G_n=X_1$ et

$$\boxed{g_n=\int_0^1 t\,dt=\frac12}$$

### Q18
#### Solution

**II.3.a. Deuxième stratégie.** Le seuil est $a\in[0,1[$. On a $F_n(t)=0$ pour $t<0$ et $F_n(t)=1$ pour $t\ge1$.

Pour $0\le t<a$, seule la vente forcée peut rapporter au plus $t$ :

$$\{G_n\le t\}=A_{n-1}(a)\cap\{X_n\le t\}.$$

Pour $a\le t<1$, on décompose suivant le rang où est pris le gain supérieur à $t$ :

$$\{G_n>t\}=\bigcup_{k=1}^n\bigl(A_{k-1}(a)\cap\{X_k>t\}\bigr).$$

Cette union est disjointe. Comme $\mathbb P(A_{k-1}(a))=a^{k-1}$, l'indépendance et la somme géométrique donnent

$$
F_n(t)=
\begin{cases}
a^{n-1}t,&0\le t<a,\\[2pt]
1-(1-t)\dfrac{1-a^n}{1-a},&a\le t<1.
\end{cases}
$$

Les expressions se raccordent en $a$ à la valeur $a^n$. La fonction de répartition est continue et affine par morceaux. Ses pentes fournissent la densité

$$
f_n(t)=
\begin{cases}
a^{n-1},&0\le t<a,\\
\dfrac{1-a^n}{1-a},&a\le t\le1,\\
0,&\text{sinon}.
\end{cases}
$$

Les puissances d'exposant zéro valent $1$ par convention de produit vide.

### Q19
#### Solution

**II.3.b.** En intégrant $t f_n(t)$ sur les deux intervalles,

$$
\begin{aligned}
g_n&=\frac{a^{n+1}}2+\frac{1-a^n}{1-a}\,\frac{1-a^2}{2}\\
&=\boxed{\frac{1+a-a^n}{2}}.
\end{aligned}
$$

L'accroissement vaut $a^n(1-a)/2$. La suite est croissante, strictement si $a>0$, constante si $a=0$. À seuil fixé,

$$\boxed{\lim_{n\to\infty}g_n=\frac{1+a}{2}}$$

En effet, la probabilité $a^{n-1}$ d'atteindre le dernier tirage tend vers zéro ; un tirage accepté au seuil est uniforme sur $[a,1]$, de moyenne $(1+a)/2$.

### Q20
#### Solution

**II.3.c.** Pour $n\ge2$, la dérivée de $g_n$ par rapport à $a$ est $(1-na^{n-1})/2$. Elle est positive puis négative de part et d'autre de son unique zéro. Le **meilleur seuil constant** est donc

$$\boxed{a^*(n)=n^{-1/(n-1)}}$$

Comme $(a^*)^n=a^*/n$, la valeur maximale est

$$\max_{0\le a<1}g_n=\frac{1+(1-1/n)a^*(n)}{2}.$$

Pour $n=1$, le gain ne dépend d'aucun seuil.

### Q21
#### Solution

**II.3.d.** Pour $a=0{,}5$, seuil de comparaison de I.2, on obtient

$$\boxed{g_n=\frac34-\frac1{2^{n+1}}}$$

C'est exactement la limite de l'espérance discrète lorsque $r\to\infty$ à $n$ fixé. À $r$ fini, l'espérance discrète dépasse cette valeur de $(1-2^{1-n})/(4r)$ pour $n>1$.

Le chiffre du seuil est mal reconnu dans l'extrait. Si l'on lit $a=0{,}3$, la même formule générale donne $g_n=13/20-\tfrac12(3/10)^n$ ; il ne s'agit plus du même seuil qu'en I.2.

### Q22
#### Solution

**II.4.a. Troisième stratégie.** Notons $\alpha_i=a_{n-i}$ le seuil au jour $i$ pour un horizon de $n$ jours. Avec une seule observation, $G_1=X_1$, comme en II.2. Sa densité est l'indicatrice de $[0,1]$ et

$$\boxed{g_1=\frac12}$$

### Q23
#### Solution

**II.4.b.** Avec deux observations, il y a un seul seuil $a_1$. D'après II.3.a, $G_2$ a pour densité $a_1$ sur $[0,a_1[$, $1+a_1$ sur $[a_1,1]$ et $0$ ailleurs. Son espérance existe et II.3.b donne

$$
\begin{aligned}
g_2&=\frac{1+a_1-a_1^2}{2}\\
&=\frac58-\frac12\left(a_1-\frac12\right)^2.
\end{aligned}
$$

Ainsi **$a_1=1/2=g_1$ est l'unique seuil optimal et $g_2=5/8$ à l'optimum.**

### Q24
#### Solution

**II.4.c.** À l'horizon $n+1$, le premier seuil est $a_n$. Après un refus, le gain $\widetilde G_n$ construit avec $X_2,\ldots,X_{n+1}$ est indépendant de $X_1$ et de même loi que $G_n$ : il reste les mêmes $n$ observations en loi et les mêmes seuils $a_{n-1},\ldots,a_1$.

Pour $0\le t\le1$, la contribution du refus à $F_{n+1}(t)$ est $a_nF_n(t)$ ; celle de la vente immédiate est $\mathbb P(a_n\le X_1\le t)$. D'où

$$
F_{n+1}(t)=
\begin{cases}
a_n F_n(t),&0\le t<a_n,\\
t-a_n+a_n F_n(t),&a_n\le t<1.
\end{cases}
$$

En dehors de ces intervalles, $F_{n+1}$ vaut $0$ à gauche et $1$ à partir de $1$. Cette répartition est l'intégrale de la densité

$$\boxed{f_{n+1}(t)=a_n f_n(t)+\mathbf 1_{[a_n,1]}(t)}$$

Le gain est borné. En intégrant $t f_{n+1}(t)$, on trouve

$$
\begin{aligned}
g_{n+1}&=a_n g_n+\frac{1-a_n^2}{2}\\
&=\frac{1+g_n^2}{2}-\frac{(a_n-g_n)^2}{2}.
\end{aligned}
$$

Le choix **$a_n=g_n$** est admissible : $g_n<1$ par hypothèse et $g_n>0$ car le gain est presque sûrement positif. Il maximise uniquement l'espérance. Pour ce choix,

$$\boxed{g_{n+1}=\frac{1+g_n^2}{2}\in[1/2,1[}$$

### Q25
#### Solution

**II.4.d.** L'initialisation $g_1=1/2$ et la récurrence optimale sont exactement celles du préliminaire. Donc $g_n=u_n$ pour tout $n$ et

$$\boxed{\lim_{n\to\infty}g_n=1}$$

Plus précisément, $1-g_n\sim 2/n$.

### Q26
#### Solution

**II.5. Comparaison.** La vente immédiate rapporte $1/2$ en moyenne, quel que soit $n$. Le seuil constant $a\in]0,1[$ fait mieux dès $n=2$, mais sa limite à $a$ fixé est $(1+a)/2<1$.

**La troisième stratégie maximise l'espérance à chaque horizon.** En effet, pour un premier seuil $b$, l'espérance $b\,g_n+(1-b^2)/2$ est croissante au sens large en la valeur de continuation $g_n$. On peut donc optimiser d'abord les $n$ observations restantes, puis choisir $b=g_n$. C'est la construction de II.4.

À $n=2$, le meilleur seuil constant coïncide avec le seuil optimal. Pour $n\ge3$, aucun seuil constant ne réalise l'optimum : les deux derniers seuils de décision optimaux sont $g_2=5/8$ puis $g_1=1/2$, et les maximisations sont strictes. Si l'on réajuste toutefois le meilleur seuil constant à chaque horizon, son espérance maximale tend elle aussi vers $1$, puisque $a^*(n)\to1$ dans la formule de II.3.c.

## Bilan

Dans le modèle discret, attendre la valeur maximale convient à un horizon long **à grille fixée** ; raffiner la grille à horizon fixé produit un tout autre résultat. Dans le modèle continu, la règle optimale est de **vendre si l'offre atteint l'espérance de ce que rapporterait la poursuite**. Ainsi, pour dix jours et des cours uniformes indépendants sur $[0,1]$, les seuils successifs sont $u_9,u_8,\ldots,u_1$, puis la vente est forcée au dixième jour.
