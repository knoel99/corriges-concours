# B/L · Mathématiques · 19 juin 2023 · Planche 1 · Corrigé brut

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | GPT-6.2 Astra | ultra · vitesse non renseignée | 02/12/2026 | — |

## Exercice 1 · Changement de niveau

Notons $p_i$ la probabilité d’être au cours $i$ le lundi et $q_i$ celle d’y être le mardi. Les trois niveaux sont numérotés dans l’ordre croissant. On utilise les vecteurs colonnes $u=(p_1,p_2,p_3)^{\mathsf T}$ et $v=(q_1,q_2,q_3)^{\mathsf T}$.

### Question 1.1

Par la formule des probabilités totales, $q_1=p_1/2$, $q_2=p_1/2+p_2/2$ et $q_3=p_2/2+p_3$. Ces trois égalités sont précisément les lignes de $Au=v$, avec
$$
A=\begin{pmatrix}1/2&0&0\\1/2&1/2&0\\0&1/2&1\end{pmatrix}.
$$

![Les segments indiquent les transitions possibles du lundi au mardi et leur probabilité conditionnelle.](figures/transitions-niveaux.svg)

### Question 1.2

Oui. Il faut et il suffit que $p_1=2/3$. Toutes les solutions sont $(2/3,t,1/3-t)$ pour $0\le t\le1/3$. Chacune a des coordonnées positives ou nulles de somme un.

### Question 1.3

Les équations successives donnent $p_1=2q_1$, $p_2=2q_2-2q_1$ et $p_3=q_3-q_2+q_1$. La matrice triangulaire est inversible, car ses coefficients diagonaux sont non nuls, et
$$
A^{-1}=\begin{pmatrix}2&0&0\\-2&2&0\\1&-1&1\end{pmatrix}.
$$

### Question 1.4

Pour $v=(1/3,1/6,1/2)^{\mathsf T}$, l’unique antécédent est $A^{-1}v=(2/3,-1/3,2/3)^{\mathsf T}$. La deuxième coordonnée est négative. Il n’existe donc aucune répartition du lundi convenable.

## Exercice 2 · Un intervalle aléatoire

L’intervalle $[X,Y]$ a pour milieu $M$, de loi de Poisson de paramètre $\lambda>0$, et pour longueur $L$, de loi exponentielle de paramètre $\mu>0$. Les variables $M$ et $L$ sont indépendantes.

### Question 2.1

On a $X+Y=2M$ et $Y-X=L$. En ajoutant puis en retranchant ces équations, $Y=M+L/2$ et $X=M-L/2$.

### Question 2.2a

Comme $\mathbb E(M)=\lambda$ et $\mathbb E(L)=1/\mu$, la linéarité donne $\mathbb E(X)=\lambda-1/(2\mu)$ et $\mathbb E(Y)=\lambda+1/(2\mu)$.

### Question 2.2b

L’indépendance donne $\operatorname{Cov}(M,L)=0$. Puisque $\operatorname{Var}(M)=\lambda$ et $\operatorname{Var}(L)=1/\mu^2$, on a
$$
\operatorname{Var}(X)=\operatorname{Var}(Y)=\lambda+\frac1{4\mu^2}.
$$

### Question 2.3

Lorsque $M=j$, l’événement $Z=0$ signifie $L\ge 2j$. Par indépendance, sa probabilité conditionnelle vaut $e^{-2\mu j}$, y compris pour $j=0$. D’où
$$
\mathbb P(Z=0)=\sum_{j=0}^{\infty}e^{-\lambda}\frac{\lambda^j}{j!}e^{-2\mu j}
=\exp\bigl(-\lambda(1-e^{-2\mu})\bigr).
$$
Ainsi $Z$ suit la loi de Bernoulli de paramètre $1-\exp(-\lambda(1-e^{-2\mu}))$, qui est aussi son espérance.

### Question 2.4

Si une solution existe, $y>0$ et $\lambda=y-1/(2\mu)>0$, donc $\mu>1/(2y)$. Sur cet intervalle, $\mu\mapsto y-1/(2\mu)$ et $\mu\mapsto1-e^{-2\mu}$ sont strictement croissantes et positives. Leur produit est strictement croissant, et $t\mapsto 1-e^{-t}$ l’est aussi. À $y$ fixé, $\mathbb E(Z)$ est ainsi strictement croissante en $\mu$. La valeur $z$ détermine au plus un $\mu$, puis au plus un $\lambda$. Pour $y\le0$, aucune solution n’existe.
