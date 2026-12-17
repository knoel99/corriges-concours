# Agro-Véto BCPST — Modélisation mathématique et informatique 2015 · Corrigé guidé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | modèle exact non renseigné (famille GPT-6) | effort non renseigné · vitesse non renseignée | 06/12/2026 | — |

## Problème 1 — Une population répartie en classes d’âge

> [!INDICATION]
> Les naissances remplissent la première ligne de la matrice. Une classe intermédiaire reçoit les survivants de la classe précédente. Dans la dernière classe, il faut aussi compter ceux qui y restent.

**1–2.3.** L’effectif total au temps $s$ est $\sum_{i=1}^{p}n_{s,i}$. Les naissances de toutes les classes donnent $n_{s+1,1}=\sum_iF_i n_{s,i}$. Dans une grande classe, si les survies individuelles sont indépendantes de même probabilité $P_j$, la loi des grands nombres rapproche leur proportion observée de $P_j$. On approxime donc le nombre de survivants par $P_jn_{s,j}$. La matrice $M$ a les $F_i$ en première ligne, $P_1,\ldots,P_{p-1}$ sur la sous-diagonale et $P_p$ dans le dernier coin diagonal, les autres coefficients étant nuls. Le produit par $N_s$ redonne les effectifs de chaque nouvelle classe.

**3.1–3.2.** Pour l’exemple numérique, $F=(0,13,12)$ et $P=(1/4,1/2,0)$. Ainsi
$$
N_{s+1}=AN_s,\qquad A=\begin{pmatrix}0&13&12\\1/4&0&0\\0&1/2&0\end{pmatrix}.
$$
Au rang 0, $A^0N_0=N_0$. Si $N_s=A^sN_0$, alors $N_{s+1}=AA^sN_0=A^{s+1}N_0$, ce qui prouve la formule pour tout $s$.

**3.3.1–3.3.2.** Le polynôme caractéristique est $\lambda^3-13\lambda/4-3/2=(\lambda-2)(\lambda+3/2)(\lambda+1/2)$. Les trois valeurs propres réelles distinctes, dans l’ordre des modules, sont $2,-3/2,-1/2$. L’espace propre pour $\lambda$ est engendré par $V(\lambda)=(8\lambda^2,2\lambda,1)^{\mathsf T}$ : les deux dernières lignes imposent les rapports des coordonnées et la première équivaut au polynôme caractéristique. On obtient donc les colonnes $(32,4,1)$, $(18,-3,1)$ et $(2,-1,1)$. Elles sont indépendantes car associées à des valeurs propres distinctes, ce qui donne une base et la diagonalisation.

**3.4.1–3.4.3.** Si $N_0=\sum_i c_iV_i$, alors $N_s=\sum_i\lambda_i^s c_i V_i$ puisque $A^sV_i=\lambda_i^sV_i$. En divisant par $2^s$, on trouve $c_1V_1+\varepsilon_s$ avec $\varepsilon_s=(-3/4)^s c_2V_2+(-1/4)^s c_3V_3\to0$. Pour une population initiale non nulle à effectifs positifs ou nuls, $c_1>0$. En effet $(1,8,6)$ est orthogonal aux deux derniers vecteurs et son produit scalaire avec $V_1$ vaut 70, d’où $c_1=(n_{0,1}+8n_{0,2}+6n_{0,3})/70>0$. La troisième composante de $N_s/2^s$ tend vers $c_1$. Les rapports $n_{s,1}/n_{s,3}$ et $n_{s,2}/n_{s,3}$ tendent respectivement vers **32** et **4**.

## Problème 2 — Approximation d’un vecteur propre

**1–2.** Pour la norme, parcourir tous les coefficients et garder le plus grand module rencontré sans appeler une fonction de maximum. Pour la normalisation d’une colonne non nulle, diviser tous ses coefficients par cette norme strictement positive.

```python
import numpy as np


def Norme(M):
    valeur = 0
    for i in range(M.shape[0]):
        for j in range(M.shape[1]):
            if abs(M[i, j]) > valeur:
                valeur = abs(M[i, j])
    return valeur


def Normalise(v):
    return v / Norme(v)
```

**3.** Tirer une colonne initiale ayant le bon nombre de lignes, puis appliquer exactement $n$ fois le produit et sa normalisation. Au rang zéro, la colonne renvoyée est la colonne initiale.

```python
def PuissanceIteree(A, n):
    v = np.random.random((A.shape[0], 1))
    for _ in range(n):
        v = Normalise(A @ v)
    return v
```

**4.** Les versions **A et C** traduisent le critère annoncé : elles mettent à jour l’itéré et calculent de nouveau l’écart entre deux termes successifs. B conserve son écart initial. Si celui-ci est supérieur ou égal à $e$, la boucle ne s’arrête pas. Une précision mathématique s’impose pour l’assertion de convergence du sujet : si la valeur propre dominante est négative, les colonnes normalisées peuvent alterner de signe. Ainsi pour $A=(-2)$ et une colonne initiale positive, A et C calculent bien l’écart demandé mais ce dernier demeure égal à 2. La convergence en direction n’implique alors pas la convergence des colonnes.

## Problème 3 — Comparaison de deux variables positives

> [!INDICATION]
> Après la transformation logarithmique, la comparaison devient une probabilité de queue pour une différence d’exponentielles. Le signe du seuil dépend de l’ordre entre $r$ et $s$.

**1–2.3.** Pour $\alpha>0$, la fonction est positive sur $]0,r[$ et son intégrale y vaut $[(t/r)^\alpha]_0^r=1$. Pour $\alpha=0$, elle est nulle et pour $\alpha<0$ elle est négative sur cet intervalle. Sa fonction de répartition est nulle pour $x\le0$, égale à $(x/r)^\alpha$ pour $0<x<r$ et à 1 pour $x\ge r$. En particulier $\mathbb P(X\le0)=0$. Pour $w\ge0$, $\mathbb P(-\log(X/r)>w)=\mathbb P(X<r e^{-w})=e^{-\alpha w}$ ; cette variable est positive et de loi exponentielle de paramètre $\alpha$.

**3.1–3.2.** La variable $-U_2$ a pour densité $\mu e^{\mu t}$ sur $t\le0$, nulle ailleurs. Par indépendance et convolution, la densité de $U_1-U_2$ en $t$ vaut
$$
\lambda\mu e^{\mu t}\int_{\max(0,t)}^\infty e^{-(\lambda+\mu)u}\,du
=\frac{\lambda\mu}{\lambda+\mu}
\begin{cases}e^{-\lambda t}&t>0,\\e^{\mu t}&t\le0.\end{cases}
$$

**3.3.** Les variables $-\log(X/r)$ et $-\log(Y/s)$ sont indépendantes de lois exponentielles de paramètres $\alpha,\beta$. Leur différence est $Z=-\log(sX/(rY))$, de densité donnée par la formule précédente avec $\lambda=\alpha,\mu=\beta$. L’événement $X<Y$ équivaut à $Z>\log(r/s)$. En intégrant la branche positive si $s<r$, ou en soustrayant la queue inférieure sur la branche négative si $r\le s$, on obtient
$$
\mathbb P(X<Y)=
\begin{cases}
\dfrac{\beta}{\alpha+\beta}(s/r)^\alpha&s<r,\\
1-\dfrac{\alpha}{\alpha+\beta}(r/s)^\beta&r\le s.
\end{cases}
$$

**4.1–4.2.** Chez les sujets atteints, la deuxième formule donne $\mathbb P(R\mid M)=1-(4/6)(400/800)^2=5/6$. Chez les sujets indemnes, la première donne $\mathbb P(R\mid\overline M)=(3/5)(50/100)^2=3/20$. Avec la prévalence $1/40$, la probabilité recherchée s’obtient par Bayes :
$$
\mathbb P(M\mid R)=\frac{(5/6)(1/40)}
{(5/6)(1/40)+(3/20)(39/40)}=\frac{50}{401}\simeq12{,}5\,\%.
$$
Le résultat positif augmente la probabilité par rapport aux 2,5 % initiaux, mais la plupart des résultats positifs concernent des sujets indemnes dans cette population.
