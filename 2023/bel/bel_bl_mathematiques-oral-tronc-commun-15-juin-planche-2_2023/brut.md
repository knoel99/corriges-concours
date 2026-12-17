# B/L · Mathématiques · 15 juin 2023 · Planche 2 · Corrigé brut

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | GPT-6.2 Astra | ultra · vitesse non renseignée | 02/12/2026 | — |

## Exercice 1 · Parité d’une somme de variables de Bernoulli

Les variables indépendantes $X_k$ ont la loi de Bernoulli de paramètre $1/4$. Pour $n\ge1$, posons $S_n=\sum_{k=1}^nX_k$ et $Z_n=(-1)^{S_n}$. La colonne $v_n=(p_n,q_n)^{\mathsf T}$ donne les probabilités des signes $+1$ et $-1$, dans cet ordre. La matrice donnée est
$$
A=\begin{pmatrix}3/4&1/4\\1/4&3/4\end{pmatrix}.
$$

### Question 1.1

La somme garde sa parité lorsque $X_{n+1}=0$, ce qui a probabilité $3/4$, et change de parité lorsque $X_{n+1}=1$, de probabilité $1/4$. Comme $X_{n+1}$ est indépendante de $(X_1,\ldots,X_n)$, elle est indépendante de $Z_n$. La formule des probabilités totales donne
$$
p_{n+1}=\tfrac34p_n+\tfrac14q_n,\qquad q_{n+1}=\tfrac14p_n+\tfrac34q_n.
$$
C’est exactement $v_{n+1}=Av_n$.

### Question 1.2

La somme $S_1=X_1$ vaut zéro avec probabilité $3/4$ et un avec probabilité $1/4$. Ainsi $v_1=(3/4,1/4)^{\mathsf T}$. En itérant la relation précédente $n-1$ fois, $v_n=A^{n-1}v_1$ pour tout $n\ge1$.

### Question 1.3

Les vecteurs $u=(1,1)^{\mathsf T}$ et $v=(1,-1)^{\mathsf T}$ vérifient $Au=u$ et $Av=v/2$. Ils sont indépendants, donc forment une base propre. Ainsi
$$
P=\begin{pmatrix}1&1\\1&-1\end{pmatrix},\quad D=\begin{pmatrix}1&0\\0&1/2\end{pmatrix},\quad
P^{-1}=\tfrac12 P,\qquad A=PDP^{-1}.
$$

### Question 1.4

On a $v_1=\frac12u+\frac14v$. En appliquant $A^{n-1}$,
$$
v_n=\tfrac12u+2^{-(n+1)}v
=\tfrac12\begin{pmatrix}1+2^{-n}\\1-2^{-n}\end{pmatrix}.
$$

### Question 1.5

Puisque $2^{-n}\to0$, $\mathbb P(Z_n=1)=p_n\to1/2$.

## Exercice 2 · Du demi-plan au disque par une homographie

On note $H=\{z\in\mathbb C:\operatorname{Im}z>0\}$ et $D=\{z\in\mathbb C:|z|<1\}$.

### Question 2.1

Le demi-plan $H$ est l’ensemble des points $(x,y)$ avec $y>0$, strictement au-dessus de l’axe réel. Le disque $D$ a pour centre l’origine et pour rayon 1, car il est défini par $x^2+y^2<1$. L’axe réel et le cercle unité forment les frontières exclues de ces deux ouverts.

![Le demi-plan supérieur ouvert et le disque unité ouvert. Les zones colorées donnent les deux ensembles et les pointillés en indiquent les frontières.](figures/demi-plan-et-disque.svg)

### Question 2.2

Le seul pôle possible est $-i$, qui est hors de $H$. Écrivons $z=x+iy$ avec $y>0$. Comme $1+iz=i(z-i)$,
$$
|z+i|^2-|1+iz|^2=x^2+(y+1)^2-x^2-(y-1)^2=4y>0.
$$
Le quotient $F(z)=(1+iz)/(z+i)$ est ainsi défini et de module strictement inférieur à 1.

### Question 2.3

Pour $|w|<1$, $w\ne i$. L’équation $w(z+i)=1+iz$ impose
$$
z=G(w)=\frac{1-iw}{w-i}.
$$
En écrivant $w=u+iv$ puis en multipliant par le conjugué du dénominateur, on obtient $\operatorname{Im}G(w)=(1-u^2-v^2)/|w-i|^2>0$. Donc $G(w)\in H$ et son dénominateur dans $F$ ne peut s’annuler. Les transformations algébriques étant réversibles, $F(G(w))=w$ et cet antécédent est unique. $F$ est bijective, de réciproque $G$.

### Question 2.4

Pour $\operatorname{Im}z\ge0$, le pôle $-i$ reste exclu et la comparaison des modules donne $|F(z)|\le1$. Si $|w|\le1$ et $w\ne i$, la formule précédente donne un unique $G(w)$ de partie imaginaire positive ou nulle. En revanche, $F(z)=i$ impliquerait $1+iz=i(z+i)=iz-1$, impossible. La fonction est injective et son image est le disque fermé privé du point $i$. Elle n’est donc pas bijective sur le disque fermé entier.
