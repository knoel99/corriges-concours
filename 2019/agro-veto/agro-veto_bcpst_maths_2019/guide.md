# Agro-Véto BCPST — Maths 2019 · Corrigé guidé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | modèle exact non renseigné (famille GPT-6) | effort non renseigné · vitesse non renseignée | 06/12/2026 | — |

## Exercice — Temps d’attente d’un double face

> [!INDICATION]
> Pour que le premier double face se termine au rang $n+3$, déterminez les trois derniers résultats sans imposer de contrainte supplémentaire au rang $n$.

**1–3.** Par indépendance, pour $k\ge1$, $\mathbb P(T=k)=2^{-k}$ (obtenir $k-1$ piles puis face). La loi géométrique de paramètre $1/2$ donne $\mathbb ET=2$ et $\operatorname{Var}(T)=2$. L’événement $T>n$ correspond à $n$ piles, donc $\mathbb P(T>n)=2^{-n}$, y compris pour $n=0$. En divisant $2^{-(n+m)}$ par $2^{-n}$, on trouve $\mathbb P(T>n+m\mid T>n)=2^{-m}=\mathbb P(T>m)$. Le nombre de lancers restant à attendre garde la même loi.

**4–6.** On a $p_1=0$, $p_2=1/4$, $p_3=1/8$ (pile, face, face) et $p_4=1/8$ (deuxième lancer pile, puis deux faces, indépendamment du premier). Ainsi $(q_1,q_2,q_3,q_4)=(1,3/4,5/8,1/2)$. Les événements $\{S=k\}$ sont disjoints et leur réunion pour $k\le n$ vaut $\{S\le n\}$. Donc $q_n=\mathbb P(S>n)\in[0,1]$. Cette suite décroissante est minorée et converge.

**7–8.** L’événement $S=n+3$ exige et suffit qu’il n’y ait aucun double face durant les $n$ premiers lancers et que les trois suivants soient pile, face, face. Ces conditions sont indépendantes. Par conséquent $p_{n+3}=q_n/8$ et $q_{n+3}=q_{n+2}-q_n/8$. À la limite, $\ell=\ell-\ell/8$, d’où $\ell=0$. Par continuité décroissante, un double face apparaît presque sûrement.

**9.** Conditionner sur le début des $n+2$ lancers. S’ils commencent par pile, les $n+1$ suivants doivent éviter le double face. S’ils commencent par face, le résultat suivant doit être pile et les $n$ derniers doivent éviter le double face. Les deux cas sont disjoints et les blocs sont indépendants. D’où $q_{n+2}=q_{n+1}/2+q_n/4$.

**10–13.** Les racines sont $r_1=(1-\sqrt5)/4$ et $r_2=(1+\sqrt5)/4$. Le déterminant du système pour $(A,B)$ est $r_1r_2(r_2-r_1)\ne0$, d’où existence et unicité. Les suites $r_i^n$ vérifient la récurrence de la question 9. Leur combinaison $Ar_1^n+Br_2^n$ s’accorde avec $q_n$ aux rangs 1 et 2, puis à tout rang par récurrence. Enfin $B=(q_2-r_1q_1)/(r_2(r_2-r_1))>0$ et $|r_1|<r_2$. Ainsi $q_n\sim Br_2^n$.

## Problème — Récurrences d’ordre trois

> [!INDICATION]
> Les deux dernières lignes de la matrice compagnon décalent les anciennes valeurs. Un vecteur propre de valeur propre $\lambda$ y est nécessairement proportionnel à $(\lambda^2,\lambda,1)$.

**I.1.** Posons $X_n=(u_{n+2},u_{n+1},u_n)^{\mathsf T}$. La récurrence est exactement $X_{n+1}=AX_n$. Comme $A^0=I$, la récurrence donne $X_n=A^nX_0$.

**II.2–4.** On calcule $\det(xI-A)=x^3-2x^2-x+2=(x-1)(x+1)(x-2)$. Les trois valeurs propres réelles distinctes fournissent une base propre. Si $A=P\operatorname{diag}(1,-1,2)P^{-1}$ et si $E_{ii}$ est la matrice unité à la position $(i,i)$, poser $R_i=PE_{ii}P^{-1}$. On obtient $A^n=R_1+(-1)^nR_2+2^nR_3$ pour tout $n\ge0$. Les troisièmes coordonnées de $R_3X_0,R_1X_0,R_2X_0$ sont des constantes $\alpha,\beta,\gamma$. Elles donnent $u_n=\alpha2^n+\beta+\gamma(-1)^n$.

**III.5–6.** Cette fois $\det(xI-A)=x^3-4x^2+5x-2=(x-1)^2(x-2)$. Tout vecteur propre vaut un multiple de $(\lambda^2,\lambda,1)^{\mathsf T}$ d’après les deux dernières lignes. L’espace propre pour 1 est donc de dimension 1 malgré sa multiplicité 2. La matrice n’est pas diagonalisable. En revanche $AU=2U$, donc sa droite est stable.

**III.7a–c.** On calcule $AV=(-4,0,2)^{\mathsf T}$. Il est indépendant de $V=(0,2,3)^{\mathsf T}$, donc ils engendrent un plan. On obtient $A^2V=(-12,-4,0)^{\mathsf T}=-2V+3AV$. Les images de ses deux générateurs appartenant au plan, il est stable.

**IV.8.** La droite de vecteur directeur $U\ne0$ est stable si et seulement si $AU$ est sur cette droite, c’est-à-dire $AU=\lambda U$ pour un scalaire $\lambda$.

**IV.9a–c.** Une base engendre le plan, ainsi la stabilité équivaut aux deux inclusions $AX_i\in P$, $i=1,2$. Comme $P=X_3^\perp$, on a $AX_i\in P$ exactement si $(AX_i)^{\mathsf T}X_3=X_i^{\mathsf T}A^{\mathsf T}X_3=0$. Les deux conditions disent que $A^{\mathsf T}X_3$ est dans $P^\perp=\operatorname{Vect}(X_3)$, soit que $X_3$ est propre pour $A^{\mathsf T}$.

> [!INDICATION]
> Pour former une base adaptée, prenez un plan stable qui contient un vecteur propre associé à 1 et qui ne contient pas la droite propre associée à 2.

**V.10–11.** Les deux droites stables sont dirigées par $(1,1,1)$ et $(4,2,1)$. Un vecteur normal $(a,b,c)$ d’un plan stable vérifie $(4a+b,-5a+c,2a)=\lambda(a,b,c)$. Pour $\lambda=1$ les normales sont les multiples de $(1,-3,2)$ et pour $\lambda=2$ les multiples de $(1,-2,1)$. Les plans sont donc $x-3y+2z=0$ et $x-2y+z=0$.

**V.12–13a–b.** Prendre $e_1=(4,2,1)$, $e_2=(1,1,1)$ et $e_3=(2,1,0)$. Les deux derniers sont indépendants dans le second plan, tandis que $e_1$ en est extérieur. C’est une base. On a $Ae_1=2e_1$, $Ae_2=e_2$ et $Ae_3=e_2+e_3$. Par changement de base $A$ est semblable à

$$
B=\begin{pmatrix}2&0&0\\0&1&1\\0&0&1\end{pmatrix},
$$

ce qui répond à la forme demandée avec $\delta=1$.

**V.13c–14.** Dans le bloc inférieur $I+N$, $N^2=0$, donc $(I+N)^n=I+nN$. Ainsi $B^n$ a pour diagonale $(2^n,1,1)$ et pour seul terme hors diagonale éventuellement non nul le coefficient $n\delta$ en $(2,3)$. Si $P$ contient les colonnes $e_i$, alors $X_n=PB^nP^{-1}X_0$. Chaque coordonnée est une combinaison linéaire de $2^n,1,n$, notamment $u_n=\alpha2^n+\beta+\gamma n$.
