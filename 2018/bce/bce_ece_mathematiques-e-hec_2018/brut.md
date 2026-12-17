# BCE ECE — Mathématiques E (HEC) 2018 · Corrigé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | GPT-6.2 Astra | max · vitesse non renseignée | non renseignée | — |

## Présentation du sujet

L’épreuve du 30 avril 2018 dure quatre heures, sans calculatrice. L’exercice relie les rangs des puissances d’un endomorphisme nilpotent aux partitions d’un entier. Le problème étudie des sommes de variables de Bernoulli de même paramètre, puis construit et simule un modèle de couple corrélé. La numérotation est celle du sujet : questions 1 à 5 de l’exercice, puis 1 à 10 du problème.

## Exercice

On suppose $n\ge 2$ et $f^n=0$ sur $\mathbb R^n$. On note $e_i$ les vecteurs de la base canonique.

### Q1
#### Solution

**a)** La matrice $M$ est triangulaire supérieure à diagonale nulle, donc **son spectre est $\{0\}$**. Si elle était diagonalisable, elle serait semblable à la matrice diagonale nulle, donc nulle, ce qui est faux. **Elle n’est pas diagonalisable.**

**b)** Les deux premières colonnes sont nulles ; les deux suivantes sont $e_2$ et $e_3$. Ainsi $\operatorname{Im}M=\operatorname{Vect}(e_2,e_3)$. Comme $Me_2=0$ et $Me_3=e_2$, l’image de $M^2$ est $\operatorname{Vect}(e_2)$. Donc

$$\boxed{\bigl(\operatorname{rg}M,\operatorname{rg}M^2\bigr)=(2,1)}.$$

**c)** On a $M^3=0$. Soit $A(X)=aX^3+bX^2+cX+d$ de degré 3. Si $A(M)=0$, alors

$$0=A(M)e_4=b e_2+c e_3+d e_4.$$

L’indépendance des trois vecteurs impose $b=c=d=0$. Réciproquement tout multiple de $X^3$ annule $M$. Les polynômes demandés sont exactement

$$\boxed{A(X)=aX^3,\qquad a\in\mathbb R^*}.$$

### Q2
#### Solution

**a)** L’image de $f^0=\operatorname{Id}$ est $\mathbb R^n$ ; celle de $f^n$ est $\{0\}$. Ainsi **$r_0=n$ et $r_n=0$**.

**b) (i)** L’image de $g_j$ est $f(F_j)=F_{j+1}$, donc **$\operatorname{rg}g_j=r_{j+1}$**.

**(ii)** Le noyau de la restriction est $\ker g_j=F_j\cap\ker f$. Le théorème du rang, appliqué sur l’espace de départ $F_j$, donne

$$\boxed{r_j-r_{j+1}=\dim(\ker f\cap F_j)}.$$

**c)** Comme $F_{j+1}=f^j(f(\mathbb R^n))\subset F_j$, les sous-espaces $\ker f\cap F_j$ sont emboîtés dans l’ordre décroissant. Leurs dimensions sont comprises entre $0$ et $n$. D’après **b) (ii)**,

$$\boxed{n\ge r_0-r_1\ge r_1-r_2\ge\cdots\ge r_{n-1}-r_n\ge 0}.$$

### Q3
#### Solution

**a)** Posons $d_j=r_j-r_{j+1}$ pour $0\le j<n$. L’entier $x_i$ compte les occurrences de $i$ parmi les $d_j$. Les éventuels termes nuls ne contribuent pas à la somme. Par télescopage,

$$\begin{aligned}
\sum_{i=1}^n i x_i&=\sum_{j=0}^{n-1}d_j\\
&=r_0-r_n\\
&=n.
\end{aligned}$$

Les $x_i$ étant des entiers naturels, **$(x_1,\ldots,x_n)\in P(n)$**.

**b) (i)** Pour $M$, les rangs successifs sont $(4,2,1,0,0)$, donc les chutes de rang sont $(2,1,1,0)$. Il vient

$$\boxed{(x_1,x_2,x_3,x_4)=(2,1,0,0)}.$$

**(ii)** Si $x_4=1$, les autres coordonnées sont nulles. Si $x_3=1$, il reste une unité, donc $x_1=1$. Si $x_3=x_4=0$, on résout $x_1+2x_2=4$ avec $x_2\in\{0,1,2\}$. Ainsi

$$P(4)=\{(4,0,0,0),(2,1,0,0),(0,2,0,0),(1,0,1,0),(0,0,0,1)\}.$$

En particulier, **$p(4)=5$**.

**(iii)** Voici, pour chaque quadruplet, un endomorphisme qui le réalise. Les images des vecteurs de base non précisées sont nulles. La dernière colonne se déduit en appliquant successivement $f$ aux vecteurs de la base.

| $(x_1,x_2,x_3,x_4)$ | Images non nulles | $(d_0,d_1,d_2,d_3)$ |
|---|---|---|
| $(4,0,0,0)$ | $f(e_4)=e_3$, $f(e_3)=e_2$, $f(e_2)=e_1$ | $(1,1,1,1)$ |
| $(2,1,0,0)$ | $f(e_4)=e_3$, $f(e_3)=e_2$ | $(2,1,1,0)$ |
| $(0,2,0,0)$ | $f(e_4)=e_3$, $f(e_2)=e_1$ | $(2,2,0,0)$ |
| $(1,0,1,0)$ | $f(e_2)=e_1$ | $(3,1,0,0)$ |
| $(0,0,0,1)$ | Aucune | $(4,0,0,0)$ |

Dans chaque cas $f^4=0$, et les effectifs des chutes strictement positives sont bien ceux de la première colonne.

### Q4
#### Solution

Un élément de $P(k)$ représente une partition de $k$ : il y a $x_i$ parts de taille $i$. Leur nombre est $\sum_{i=1}^k x_i$.

**a) (i)** Pour obtenir $k>0$ avec au plus une part, il faut prendre la part $k$. Ainsi **$Q(1,k)=\{(0,\ldots,0,1)\}$**, où le vecteur a $k$ coordonnées.

**(ii)** Chaque part vaut au moins 1, donc toute partition de $k$ possède au plus $k$ parts. Pour $\ell\ge k$, **$Q(\ell,k)=P(k)$**.

**b)** Soit $k>\ell\ge 2$. Dans une partition de $k$ en exactement $\ell$ parts, on retranche 1 à chaque part et on supprime les zéros. On obtient une partition de $k-\ell$ en au plus $\ell$ parts. Inversement, on complète une telle partition par des zéros jusqu’à avoir $\ell$ termes, puis on ajoute 1 à chacun. Ces opérations sont réciproques sur les partitions rangées par ordre décroissant. D’où

$$\boxed{q(\ell,k-\ell)=\operatorname{Card}\left\{x\in P(k):\sum_{i=1}^k x_i=\ell\right\}}.$$

**c) (i)** Parmi les partitions de $k$ en au plus $\ell$ parts, celles qui ont au plus $\ell-1$ parts et celles qui en ont exactement $\ell$ forment deux classes disjointes. Par **b)**,

$$\boxed{q(\ell,k)=q(\ell-1,k)+q(\ell,k-\ell)\quad(k>\ell)}.$$

**(ii)** L’unique partition de $\ell$ en exactement $\ell$ parts est la somme de $\ell$ unités. Ainsi

$$\boxed{q(\ell,\ell)-q(\ell-1,\ell)=1}.$$

### Q5
#### Solution

**a)** Si $K<L$, les bornes $L$ et $L-1$ autorisent toutes les partitions de $K$. Si $K=L$, on applique la question 4.c)(ii). Les lignes (5) et (6) sont donc :

```scilab
if (K<L) then q(L,K)=q(L-1,K);
else if (K==L) then q(L,K)=q(L-1,K)+1;
```

**b)** Puisque $p(n)=q(n,n)$, une fois `qmatrix` définie, le script est :

```scilab
n=input("Entier n >= 1 : ");
A=qmatrix(n);
disp(A(n,n));
```

**c)** La deuxième ligne suggère la formule

$$\boxed{q(2,k)=1+\left\lfloor\frac{k}{2}\right\rfloor\quad(k\ge 1)}.$$

En effet, outre la partition à une part, les possibilités sont $i+(k-i)$ avec $1\le i\le k-i$. Il y en a exactement $\lfloor k/2\rfloor$.

## Problème

On note $S_k=\sum_{i=1}^k X_i$.

## Partie I. Valeurs possibles du coefficient de corrélation linéaire dans divers schémas de Bernoulli

Les $X_i$ suivent la loi de Bernoulli de paramètre $p\in(0,1)$. Leur variance commune est $\sigma^2=p(1-p)$ ; pour deux indices distincts, leur covariance vaut $r\sigma^2$.

### Q1
#### Solution

**a) (i)** En cas d’indépendance mutuelle, les covariances entre variables distinctes sont nulles : **$r=0$**. La somme de ces $n$ variables de Bernoulli indépendantes suit la **loi binomiale $\mathcal B(n,p)$**, et

$$\boxed{\operatorname{Var}(S_n)=np(1-p)}.$$

**(ii)** Si toutes les variables sont égales, leur covariance deux à deux vaut $\sigma^2$, donc **$r=1$**. Comme $S_n=nX_1$, sa loi est donnée par **$\mathbb P(S_n=0)=1-p$ et $\mathbb P(S_n=n)=p$**, et

$$\boxed{\operatorname{Var}(S_n)=n^2p(1-p)}.$$

**b)** En développant la variance de la somme, on obtient

$$\begin{aligned}
\operatorname{Var}(S_k)&=\sum_{i=1}^k\operatorname{Var}(X_i)+2\sum_{1\le i<j\le k}\operatorname{Cov}(X_i,X_j)\\
&=k\sigma^2+k(k-1)r\sigma^2.
\end{aligned}$$

Ainsi, pour $1\le k\le n$,

$$\boxed{\operatorname{Var}(S_k)=kp(1-p)\bigl(1+(k-1)r\bigr)}.$$

**c)** Pour $k=n$, la variance est positive ou nulle et $np(1-p)>0$. On en déduit

$$\boxed{r\ge -\frac{1}{n-1}}.$$

### Q2
#### Solution

**a)** Pour $n=2$, posons $h=\mathbb P(X_1=1,X_2=1)$. Le produit $X_1X_2$ est l’indicatrice de cet événement. La covariance vaut donc $h-p^2$, d’où

$$r=\frac{h-p^2}{p(1-p)}.$$

Comme le dénominateur est strictement positif,

$$\boxed{r=-1\ \Longleftrightarrow\ h=p(2p-1)}.$$

**b)** Par passage au complémentaire de l’union des deux événements de succès, la probabilité de deux échecs vaut $1-2p+h$. Sous l’hypothèse $r=-1$, on obtient

$$\boxed{\mathbb P(X_1=0,X_2=0)=(1-p)(1-2p)}.$$

**c)** La non-négativité de $h$ impose $p\ge 1/2$ ; celle de la probabilité de deux échecs impose $p\le 1/2$. Ainsi **$p=1/2$**, et les probabilités de deux succès et de deux échecs sont alors nulles. Donc **$\mathbb P(S_2=1)=1$**. Réciproquement, ces conditions donnent $h=0$ et donc $r=-1$.

### Q3
#### Solution

**a)** Si $S_n=1$ presque sûrement, son espérance vaut 1 et sa variance est nulle. Par linéarité de l’espérance, $np=1$. En appliquant la formule de la question 1.b) à $k=n$, on obtient

$$\boxed{p=\frac1n\,,\qquad r=-\frac1{n-1}}.$$

**b)** Seuls les $n$ vecteurs ayant exactement une coordonnée égale à 1 peuvent avoir une probabilité strictement positive. Pour le vecteur dont le 1 est en position $i$, l’événement correspondant coïncide presque sûrement avec $\{X_i=1\}$. **Chacun de ces vecteurs a donc pour probabilité $1/n$**, et les autres ont pour probabilité 0.

## Partie II. Lois bêta-binomiales

### Q4
#### Solution

**a)** L’intégrande est continu sur $]0,1/2]$. En $0^+$, il est positif et équivalent à $t^{x-1}$, car $(1-t)^{y-1}$ tend vers 1. Par le critère des intégrales de puissances en 0, **l’intégrale converge si et seulement si $x>0$**.

**b)** Le changement de variable $u=1-t$ donne $dt=-du$. Pour $0<\varepsilon<1/2$, on a donc

$$\boxed{\int_{1/2}^{1-\varepsilon}t^{x-1}(1-t)^{y-1}\,dt
=\int_{\varepsilon}^{1/2}u^{y-1}(1-u)^{x-1}\,du}.$$

**c)** En faisant tendre $\varepsilon$ vers 0, on voit par **a)** que l’intégrale sur $[1/2,1[$ converge exactement pour $y>0$. La convergence sur $]0,1[$ exige et suffit à avoir la convergence aux deux bornes. **La condition est $x>0$ et $y>0$.** On note alors l’intégrale $B(x,y)$.

### Q5
#### Solution

**a)** Pour $x,y>0$, on intègre $t^x(1-t)^{y-1}$ par parties, en dérivant $t^x$ et en prenant pour primitive du second facteur $-(1-t)^y/y$. On travaille d’abord sur un segment intérieur à $]0,1[$. Le terme de bord tend vers zéro aux deux bornes car $x,y>0$, et les intégrales convergent d’après la question 4. Ainsi

$$\boxed{B(x+1,y)=\frac{x}{y}B(x,y+1)}.$$

**b)** En insérant $1=t+(1-t)$ dans l’intégrale de $B(x,y)$, on trouve

$$B(x,y)=B(x+1,y)+B(x,y+1).$$

La relation précédente donne alors

$$\boxed{B(x,y+1)=\frac{y}{x+y}B(x,y)}.$$

Il en résulte aussi $B(x+1,y)=\dfrac{x}{x+y}B(x,y)$.

### Q6
#### Solution

En appliquant $k$ fois la relation d’incrément du premier argument, on obtient

$$B(x+k,y)=\frac{(x)^{[k]}}{(x+y)^{[k]}}B(x,y).$$

À partir de $(x+k,y)$, on incrémente ensuite $\ell-k$ fois le second argument :

$$B(x+k,y+\ell-k)=\frac{(y)^{[\ell-k]}}{(x+y+k)^{[\ell-k]}}B(x+k,y).$$

Les deux produits du dénominateur se concatènent en $(x+y)^{[\ell]}$. Finalement,

$$\boxed{B(x+k,y+\ell-k)=\frac{(x)^{[k]}(y)^{[\ell-k]}}{(x+y)^{[\ell]}}B(x,y)}.$$

La convention du produit vide couvre $k=0$ et $k=\ell$, y compris $\ell=0$.

### Q7
#### Solution

**a)** Pour $a,b>0$, posons $w(t)=t^{a-1}(1-t)^{b-1}/B(a,b)$ sur $]0,1[$. Son intégrale vaut 1. Par la question 6,

$$p_k=\int_0^1 w(t)\binom nk t^k(1-t)^{n-k}\,dt.$$

La somme est finie. En la faisant entrer sous l’intégrale, le binôme de Newton donne le facteur $(t+1-t)^n=1$. Ainsi **$\sum_{k=0}^n p_k=1$**.

**b)** Pour $a=b=1$, on a $(1)^{[k]}=k!$ et $(2)^{[n]}=(n+1)!$. Chaque masse vaut

$$\binom nk\frac{k!(n-k)!}{(n+1)!}=\frac1{n+1}.$$

**La loi $\mathbf B(n;1,1)$ est uniforme sur $\{0,\ldots,n\}$.**

**c)** Pour $k\ge 1$, on utilise $k\binom nk=n\binom{n-1}{k-1}$. En sommant et en appliquant le binôme de Newton à l’ordre $n-1$, il vient

$$\sum_{k=1}^n k\binom nk t^k(1-t)^{n-k}=nt.$$

La représentation intégrale de **a)** donne donc

$$\begin{aligned}
\mathbb E(S)&=n\int_0^1 t w(t)\,dt\\
&=n\frac{B(a+1,b)}{B(a,b)}.
\end{aligned}$$

Par la question 5, **$\displaystyle \mathbb E(S)=\frac{na}{a+b}$**.

## Partie III. Un modèle possible dans le cas où $n=2$

### Q8
#### Solution

**a)** Posons $s=a+b$ et $D=s(s+1)$. La formule du sujet et la question 6 donnent la matrice des probabilités conjointes, avec les valeurs $0,1$ de $X_1$ en ligne et de $X_2$ en colonne :

$$\bigl(\mathbb P(X_1=i,X_2=j)\bigr)_{0\le i,j\le 1}
=\frac1D\begin{pmatrix}b(b+1)&ab\\ab&a(a+1)\end{pmatrix}.$$

La somme de la dernière ligne vaut $a(s+1)/D=a/s$. Par symétrie, c’est aussi la somme de la dernière colonne. **Les deux variables suivent la loi de Bernoulli de paramètre $a/(a+b)$.**

**b)** Pour $k\in\{0,1,2\}$, il existe $\binom 2k$ couples de somme $k$, tous de même probabilité. Ainsi

$$\mathbb P(S_2=k)=\binom 2k\frac{(a)^{[k]}(b)^{[2-k]}}{(a+b)^{[2]}}.$$

Les trois masses sont strictement positives : **$S_2$ suit la loi $\mathbf B(2;a,b)$**.

**c)** En divisant la probabilité de deux succès par celle du premier succès, on obtient

$$\boxed{\mathbb P(X_2=1\mid X_1=1)=\frac{a(a+1)/D}{a/s}=\frac{a+1}{a+b+1}}.$$

### Q9
#### Solution

**a)** `rand()` simulant la loi uniforme sur $[0,1]$, **$u$ simule la loi uniforme sur $[0,a+b]$**.

**b)** Le test `u<a` a pour probabilité $a/s$. La variable $v$, indépendante de $u$, est uniforme sur $[0,s+1]$. Si $X_1=1$, la probabilité visée pour le second succès est $(a+1)/(s+1)$. Si $X_1=0$, elle est

$$\mathbb P(X_2=1\mid X_1=0)=\frac{ab/D}{b/s}=\frac{a}{s+1}.$$

On complète donc les lignes (5) et (6) par les tests suivants, le `end` de la ligne (7) fermant le test sur `u` :

```scilab
if (u<a) then x(1,1)=1; if (v<a+1) then x(1,2)=1; end;
else if (v<a) then x(1,2)=1; end;
```

### Q10
#### Solution

**a)** Le produit $X_1X_2$ a pour espérance $a(a+1)/[s(s+1)]$. Par conséquent,

$$\begin{aligned}
\operatorname{Cov}(X_1,X_2)&=\frac{a(a+1)}{s(s+1)}-\frac{a^2}{s^2}\\
&=\frac{ab}{s^2(s+1)}.
\end{aligned}$$

Chaque variance vaut $ab/s^2$. Le coefficient de corrélation est donc

$$\boxed{r=\frac1{a+b+1}}.$$

**b)** Pour obtenir les paramètres prescrits, il faut $s=(1-r)/r$ et $a=ps$. Cela donne le couple strictement positif

$$\boxed{(a,b)=\frac{1-r}{r}\bigl(p,1-p\bigr)}.$$

Un seul appel fournit les deux composantes du couple demandé :

```scilab
x=randbetabin(p*(1-r)/r,(1-p)*(1-r)/r);
```

## Bilan

Les chutes de rang sont des entiers décroissants de somme $n$ ; leurs effectifs définissent une partition. La récurrence sur le nombre maximal de parts permet de calculer $p(n)$ sur la diagonale de `qmatrix`. Dans le problème, la positivité de la variance borne la corrélation commune. Le modèle bêta-binomial de la dernière partie réalise, pour deux variables de Bernoulli de paramètre $p\in(0,1)$, toute corrélation $r\in(0,1)$.
