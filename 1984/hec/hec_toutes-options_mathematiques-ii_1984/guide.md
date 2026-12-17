# HEC Toutes options — Mathématiques II 1984 · Corrigé guidé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | GPT-6.2 Astra | xhigh · ultrafast | 04/12/2026 | — |

## Présentation du sujet

Une récurrence d’ordre trois admet les suites constantes. Former des différences successives fait apparaître une récurrence d’ordre deux dont les racines gouvernent les bases réelles et la convergence. La seconde partie conserve l’ordre trois et représente le passage d’un rang au suivant par une matrice. Sur les quatre heures prévues, garder distincts les deux paramètres exceptionnels, celui qui donne une racine double à l’équation du second ordre et celui qui fait apparaître la racine 1 dans cette équation.

## Première partie

Le paramètre $a$ est réel positif ou nul. On note $E_a$ l’espace défini par $4u_{n+3}=4(1+a)u_{n+2}-(1+4a)u_{n+1}+u_n$ pour tout $n\ge0$.

### Question 1.a

> [!INDICATION]
> Ramener tous les termes de la récurrence dans un même membre.

#### Solution

Dans l’espace de toutes les suites réelles, l’application qui à $u$ associe la suite de terme $4u_{n+3}-4(1+a)u_{n+2}+(1+4a)u_{n+1}-u_n$ est linéaire. **$E_a$ est son noyau, donc un sous-espace vectoriel.**

### Question 1.b

> [!INDICATION]
> Une fois trois termes successifs connus, combien de choix reste-t-il pour le quatrième ?

#### Solution

L’application linéaire $u\mapsto(u_0,u_1,u_2)$ de $E_a$ dans $\mathbb R^3$ est injective, puisque la récurrence détermine tous les termes après les trois premiers. Elle est surjective, puisque tout triplet de réels permet de définir la suite rang par rang en divisant par 4. **C’est un isomorphisme et $\dim E_a=3$.**

### Question 2.a

> [!INDICATION]
> Substituer une même constante aux quatre termes.

#### Solution

Pour $u_n=c$, le membre droit de la récurrence vaut $(4+4a-1-4a+1)c=4c$. Ainsi **l’espace $K$ des suites constantes est inclus dans $E_a$**.

### Question 2.b

> [!INDICATION]
> Développer une combinaison des différences et retrouver la récurrence initiale.

#### Solution

Pour $v_n=u_{n+1}-u_n$, le membre $4v_{n+2}-4av_{n+1}+v_n$ vaut $4u_{n+3}-4(1+a)u_{n+2}+(1+4a)u_{n+1}-u_n=0$. Donc la relation (2) est

$$
\boxed{v_{n+2}=a v_{n+1}-\tfrac14v_n.}
$$

### Question 2.c

> [!INDICATION]
> Soustraire la relation du rang n de celle du rang suivant.

> [!INDICATION]
> Le polynôme du second ordre a un discriminant dont le signe distingue les trois cas.

#### Solution

L’ensemble $F_a$ des suites vérifiant (2) est un espace vectoriel de dimension 2, par le même raisonnement qu’en 1.b avec deux conditions initiales. Soustraire la relation $4v_{n+2}-4av_{n+1}+v_n=0$ de la même relation au rang $n+1$ donne la relation de $E_a$. Ainsi **$F_a\subset E_a$**.

Son polynôme caractéristique est $q(X)=X^2-aX+1/4$. Les bases réelles ci-dessous sont données par leurs termes généraux.

| Paramètre | Racines de $q$ | Base de $F_a$ |
|---|---|---|
| $0\le a<1$, $a=\cos\theta$, $0<\theta\le\pi/2$ | $e^{i\theta}/2,\ e^{-i\theta}/2$ | $2^{-n}\cos(n\theta),\ 2^{-n}\sin(n\theta)$ |
| $a=1$ | $1/2$ double | $2^{-n},\ n2^{-n}$ |
| $a>1$, $a=\cosh\theta$, $\theta>0$ | $r_+=e^\theta/2,\ r_-=e^{-\theta}/2$ | $r_+^n,\ r_-^n$ |

Pour un zéro $r$ de $q$, la suite $r^n$ vérifie (2). Prendre ses parties réelle et imaginaire donne le premier couple. Au cas double, la substitution directe de $n2^{-n}$ vérifie (2). Dans les trois cas, les couples des valeurs aux rangs 0 et 1 sont linéairement indépendants, car leurs déterminants respectifs sont $\sin\theta/2$, $1/2$ et $r_--r_+$, tous non nuls. Ils fournissent donc les bases annoncées.

### Question 2.d

> [!INDICATION]
> Tester la suite constante égale à 1 dans la seconde récurrence.

#### Solution

On a $K\subset F_a$ si et seulement si $1=a-1/4$. **L’unique paramètre est $a_0=5/4$.**

### Question 2.e

> [!INDICATION]
> Une suite constante non nulle pourrait-elle appartenir à l’intersection ?

#### Solution

Pour $a\ne5/4$, aucune constante non nulle ne satisfait (2). Ainsi $K\cap F_a=\{0\}$. Leur somme est incluse dans $E_a$ et sa dimension est $1+2=3$. **$E_a=K\oplus F_a$**. Dans chacun des trois cas de 2.c, **la suite 1 suivie des deux suites de la ligne correspondante** constitue donc une base de $E_a$, pour $a\ne5/4$.

### Question 2.f

> [!INDICATION]
> Examiner la première différence de la suite n et utiliser la relation de 2.b.

#### Solution

Pour $a_0=5/4$, la différence de la suite $u_n=n$ est constante égale à 1. Elle vérifie (2) par 2.d, donc $u$ vérifie la première récurrence par l’identité de 2.b. Dans ce cas les racines de $q$ sont 1 et $1/4$, de sorte que $1$ et $4^{-n}$ forment une base de $F_{a_0}$. Tous ses éléments sont bornés, contrairement à la suite $n$. Ainsi

$$
\boxed{(1,\ 4^{-n},\ n)\text{ est une base de }E_{5/4}.}
$$

### Question 3

> [!INDICATION]
> Retrancher la constante 1. Les trois valeurs initiales obtenues suggèrent une sinusoïde ou un sinus hyperbolique décalé d’un rang.

> [!INDICATION]
> Pour la convergence, comparer la plus grande racine réelle du second ordre à 1.

#### Solution

Posons $s=\sqrt{|a^2-1|}$. Les trois premiers termes de $u_n-1$ sont $-s,0,s/4$. Avec les paramètres $\theta$ de 2.c, on obtient

$$
\boxed{
u_n=\begin{cases}
1+2^{-n}\sin((n-1)\theta),&0\le a<1,\\
1,&a=1,\\
1+2^{-n}\sinh((n-1)\theta),&a>1.
\end{cases}}
$$

En effet, le terme ajouté à 1 est une combinaison linéaire du couple de 2.c, et il possède les trois valeurs initiales voulues, puisque $s=\sin\theta$ ou $s=\sinh\theta$ dans les cas correspondants. L’isomorphisme de 1.b conclut.

Pour $a<1$, le terme ajouté tend vers zéro. Pour $a>1$, il vaut $(e^{-\theta}r_+^n-e^\theta r_-^n)/2$. On a $r_-<1$ et $r_+=1$ si et seulement si $\theta=\ln2$, soit $a=5/4$. La croissance de $\cosh$ sur $[0,+\infty[$ donne donc

$$
\boxed{\lim_{n\to\infty}u_n=
\begin{cases}
1,&0\le a<5/4,\\
5/4,&a=5/4,\\
+\infty,&a>5/4 .
\end{cases}}
$$

Au seuil, la formule exacte se simplifie en $u_n=5/4-4^{-n}$.

## Deuxième partie

Les deux premières lignes de la matrice décalent les coordonnées d’un rang. La troisième applique la récurrence de la première partie.

### Question 1

> [!INDICATION]
> Développer le déterminant suivant sa première ligne et reconnaître q.

#### Solution

Pour $M$ dont les lignes sont $(0,1,0)$, $(0,0,1)$, $(1/4,-a-1/4,a+1)$, il vient

$$
\delta_M(X)=X^3-(a+1)X^2+(a+1/4)X-1/4
=\boxed{(X-1)(X^2-aX+1/4)}.
$$

La valeur propre 1 est présente pour tout $a$. Les deux autres, comptées avec multiplicité, sont **$e^{\pm i\theta}/2$** pour $0\le a<1$, **$1/2$ et $1/2$** pour $a=1$, **$e^{\pm\theta}/2$** pour $a>1$. Pour $a=5/4$ la liste est $1,1,1/4$.

### Question 2

> [!INDICATION]
> Écrire les deux premières équations de l’équation propre. Elles imposent la forme du vecteur.

> [!INDICATION]
> En cas de valeur propre double, déterminer la dimension de son espace propre.

#### Solution

Pour toute valeur propre $r$, les deux premières équations de $Mv=rv$ imposent $v=(c,rc,r^2c)^\mathsf T$, et la troisième est satisfaite grâce à $\delta_M(r)=0$. Ainsi chaque espace propre a dimension 1. Aux paramètres $a=1$ et $a=5/4$, une valeur propre est double et $M$ ne peut pas être diagonalisée. Dans les autres cas, les trois valeurs propres sont distinctes et

$$
\boxed{P=\begin{pmatrix}1&1&1\\1&r_+&r_-\\1&r_+^2&r_-^2\end{pmatrix},\qquad
D=P^{-1}MP=\operatorname{diag}(1,r_+,r_-),}
$$

où $r_\pm=e^{\pm i\theta}/2$ ou $e^{\pm\theta}/2$ suivant le cas. Les colonnes sont indépendantes (déterminant de Vandermonde). **La diagonalisabilité sur $\mathbb C$ équivaut donc à $a\notin\{1,5/4\}$.**

### Question 3

> [!INDICATION]
> Diviser le monôme par le polynôme caractéristique. Pourquoi le reste donne-t-il la puissance ?

> [!INDICATION]
> En présence d’une racine double, faire coïncider aussi les dérivées en cette racine.

#### Solution

La division de $X^n$ par $\delta_M$ dans $\mathbb R[X]$ donne un reste $R_n(X)=\alpha_nX^2+\beta_nX+\gamma_n$. Comme $\delta_M(M)=0$, le triplet convient. Pour l’unicité, la première ligne de $I_3$ est $(1,0,0)$, celle de $M$ est $(0,1,0)$ et celle de $M^2$ est $(0,0,1)$. Ainsi une combinaison linéaire nulle de ces matrices a nécessairement ses trois coefficients nuls.

Pour **$a=5/4$**, $\delta_M=(X-1)^2(X-1/4)$. Les conditions sur le reste sont $R_n(1)=1$, $R_n'(1)=n$, $R_n(1/4)=4^{-n}$. Écrivons $R_n(X)=1+n(X-1)+c(X-1)^2$. La troisième condition donne

$$
c=\frac{16}{9}\left(4^{-n}-1+\frac{3n}{4}\right),\qquad
\boxed{(\alpha_n,\beta_n,\gamma_n)=(c,\ n-2c,\ 1-n+c).}
$$

Pour **$a=1$**, $\delta_M=(X-1)(X-1/2)^2$. On écrit $R_n(X)=2^{-n}+2n2^{-n}(X-1/2)+d(X-1/2)^2$ pour obtenir la valeur et la dérivée de $X^n$ en $1/2$. L’évaluation en 1 donne

$$
d=4\bigl(1-(1+n)2^{-n}\bigr),\qquad
\boxed{(\alpha_n,\beta_n,\gamma_n)=(d,\ 2n2^{-n}-d,\ (1-n)2^{-n}+d/4).}
$$

Enfin $M^n(u_0,u_1,u_2)^\mathsf T=(u_n,u_{n+1},u_{n+2})^\mathsf T$. Pour $a=1$, le vecteur initial $(1,1,1)^\mathsf T$ est propre de valeur 1, avec $R_n(1)=1$, d’où **$u_n=1$**. Pour $a=5/4$, il vaut $\frac54(1,1,1)^\mathsf T-(1,1/4,1/16)^\mathsf T$. En appliquant $R_n(M)$ aux deux vecteurs propres, la première coordonnée donne **$u_n=5/4-4^{-n}$**, de limite $5/4$.

## Bilan

Former des différences revient à retirer le facteur $X-1$ de la récurrence. On peut réintroduire les constantes par somme directe tant que 1 n’est pas déjà racine du second facteur. Pour une puissance de matrice, le reste de la division d’un monôme contient toute l’information nécessaire. Une racine double impose deux conditions au reste, sur sa valeur et sur sa dérivée.
