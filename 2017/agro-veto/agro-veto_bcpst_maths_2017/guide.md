# Agro-Véto BCPST — Maths 2017 · Corrigé guidé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | modèle exact non renseigné (famille GPT-6) | effort non renseigné · vitesse non renseignée | 06/12/2026 | — |

## Exercice — Matrices nilpotentes

> [!INDICATION]
> Pour une matrice nilpotente d’indice 3, partez d’un vecteur dont l’image par $M^2$ est non nulle. L’application successive de $M^2$ et de $M$ à une relation linéaire révèle ses coefficients.

**1–2.** La matrice est triangulaire de diagonale nulle. Sa seule valeur propre est 0, dont l’espace propre est engendré par le troisième vecteur canonique. Sa dimension 1 interdit la diagonalisation. On a $Ae_1=e_2$, $Ae_2=e_3$, $Ae_3=0$. Donc $A^2$ a pour seul coefficient non nul un 1 en $(3,1)$ et $A^3=0$.

**3a–c.** Tout polynôme en $A$ commute avec $A$. Pour la réciproque, les colonnes de $MA$ sont celles de $M$ numéros 2, 3, puis la colonne nulle. Les lignes de $AM$ sont la ligne nulle puis celles de $M$ numéros 1 et 2. En identifiant, $b=c=f=0$, $e=i=a$, $h=d$. Ainsi $M=aI+dA+gA^2$. Cette forme est nécessaire et suffisante.

**4a.** Si $M=PAP^{-1}$, alors $M^k=PA^kP^{-1}$. Ainsi $M^3=0$ et $M^2\ne0$, car $A^2\ne0$.

**4b.i–v.** Pour la matrice donnée, $M^2$ a pour première ligne $(2,2,-2)$, pour deuxième ligne $(0,0,0)$ et pour troisième ligne $(2,2,-2)$. En multipliant encore, on trouve $M^3=0$. On peut choisir $X=e_1$, car $M^2e_1=(2,0,2)^{\mathsf T}\ne0$. Si $aX+bMX+cM^2X=0$, appliquer $M^2$ donne $a=0$, puis appliquer $M$ donne $b=0$, enfin $c=0$. Ces trois vecteurs forment donc une base. Leurs images sont respectivement la deuxième colonne de base, la troisième et le vecteur nul. La matrice de l’application dans cette base est $A$. En plaçant ces vecteurs en colonnes de $P$, on a $M=PAP^{-1}$.

**4c.i–ii et d.** Pour tout $M$ tel que $M^2\ne0$, une des colonnes de $M^2$ est non nulle. Choisir le vecteur canonique correspondant donne $M^2X\ne0$. La preuve de liberté et le changement de base précédents se généralisent dès que $M^3=0$. Ainsi $M\in S'$ si et seulement si $M$ est semblable à $A$.

## Problème — Urne renforcée

**I.1–3.** Pour la loi uniforme sur les entiers de 1 à $n$, $\mathbb EX=(n+1)/2$. La formule $\sum_{k=1}^n k^2=n(n+1)(2n+1)/6$ est vraie au rang 1. Ajouter $(n+1)^2$ au membre de droite donne $(n+1)(n+2)(2n+3)/6$, ce qui prouve l’hérédité. Ainsi $\mathbb E(X^2)=(n+1)(2n+1)/6$ et $\operatorname{Var}(X)=(n^2-1)/12$.

> [!INDICATION]
> Pour arriver à $k$ boules blanches, on pouvait disposer de $k-1$ boules et tirer blanc ou de $k$ boules et tirer noir. Les cas extrêmes n’ont qu’un seul prédécesseur.

**II.1–3.** Au départ il y a une boule de chaque couleur. $X_1$ vaut 1 ou 2 avec probabilité $1/2$. Dès lors $X_2$ vaut 1, 2 ou 3 avec probabilité $1/3$ chacun : le rang intérieur reçoit deux contributions $1/6$, chaque extrémité une contribution $1/3$. Supposons $X_n$ uniforme sur $\{1,\ldots,n+1\}$. Au rang suivant il y a $n+2$ boules avant le tirage. Pour $2\le k\le n+1$, la probabilité d’arriver à $k$ est
$$
\frac1{n+1}\left(\frac{k-1}{n+2}+\frac{n+2-k}{n+2}\right)=\frac1{n+2}.
$$
Pour $k=1$ ou $k=n+2$, l’unique prédécesseur a probabilité $1/(n+1)$ et la transition probabilité $(n+1)/(n+2)$. L’uniformité se propage donc par récurrence.

**II.4–5a.** $\mathbb P(B_{n+1})=\mathbb E[X_n/(n+2)]=1/2$ grâce à la moyenne de la loi uniforme. $Y_n=(X_n-1)/n$ est uniforme sur $\{0,1/n,\ldots,1\}$, de masses $1/(n+1)$.

**II.5b–d.** La répartition uniforme continue est $F(x)=0$ pour $x<0$, $F(x)=x$ sur $[0,1]$ et $F(x)=1$ pour $x>1$. Pour $0\le x\le1$, il y a $\lfloor nx\rfloor+1$ points de la grille inférieurs ou égaux à $x$, d’où $F_{Y_n}(x)=(\lfloor nx\rfloor+1)/(n+1)$. Comme $nx-1<\lfloor nx\rfloor\le nx$, la limite est $x$. À l’extérieur de $[0,1]$, les répartitions sont déjà égales à $F$.

**III.1.** En posant $N=N_1+N_2$, on a $\mathbb P(B_1)=N_1/N$. Les deux issues du premier tirage donnent $\mathbb P(B_2)=[N_1(N_1+1)+N_2N_1]/[N(N+1)]=N_1/N$.

**III.2a–c.** Au rang $n$ la probabilité conditionnelle de blanc connaissant $X_{n-1}=k$ est $k/(N+n-1)$. La formule des probabilités totales donne $\sum_k k\mathbb P(X_{n-1}=k)=(N+n-1)\mathbb P(B_n)$. Après un blanc au rang $n$, la probabilité du blanc suivant est $(k+1)/(N+n)$ ; après un noir, elle vaut $k/(N+n)$. En moyennant sur ces deux cas, on trouve
$$
\mathbb P(B_{n+1}\mid X_{n-1}=k)=
\frac{k+k/(N+n-1)}{N+n}=\frac{k}{N+n-1}.
$$
La moyenne sur $k$ redonne $\mathbb P(B_n)$.

**III.3.** Ainsi $\mathbb P(B_n)=N_1/N$ pour tout $n\ge1$. L’identité $X_n=N_1+\sum_{j=1}^n\mathbf1_{B_j}$ et la linéarité de l’espérance donnent $\mathbb E X_n=N_1+nN_1/N$.
