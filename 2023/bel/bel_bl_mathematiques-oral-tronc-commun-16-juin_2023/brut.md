# B/L · Mathématiques · 16 juin 2023 · Corrigé brut

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | GPT-6.2 Astra | ultra · vitesse non renseignée | 02/12/2026 | — |

## Exercice 1 · De quelle classe vient l’élève choisi ?

Les quatre effectifs sont $n_1,n_2,n_3,n_4$ et leur somme vaut $N>0$.

### Question 1.1

Si $I$ est le numéro de la classe tirée, $X=n_I$ et chacun des quatre numéros a probabilité $1/4$. Par conséquent $\mathbb E(X)=\frac14\sum_{i=1}^4n_i=N/4$. Cette somme porte sur les classes, même lorsque deux effectifs sont égaux.

### Question 1.2

Parmi les $N$ élèves, $n_i$ conduisent à la classe $i$. Si $J$ est le numéro de classe de l’élève tiré, $\mathbb P(J=i)=n_i/N$ et $Y=n_J$. Ainsi
$$
\mathbb E(Y)=\sum_{i=1}^4 n_i\,\mathbb P(J=i)=\frac{\sum_{i=1}^4 n_i^2}{N}.
$$

### Question 1.3

Par Cauchy–Schwarz appliquée à $(1,1,1,1)$ et $(n_1,n_2,n_3,n_4)$, on a $N^2\le 4\sum_i n_i^2$. En divisant par $4N>0$, on obtient $\mathbb E(X)\le\mathbb E(Y)$. L’égalité a lieu exactement quand les quatre effectifs sont égaux. Une classe deux fois plus peuplée propose deux fois plus d’élèves au second tirage, alors que chaque classe a une voix au premier. Ce biais en faveur des grandes classes explique le sens de l’inégalité.

## Exercice 2 · Une boîte de volume imposé

### Question 2.1

Notons $h$ la hauteur. Le volume en mètres cubes vérifie $xyh=1$, donc $h=1/(xy)$. Le fond a pour aire $xy$, les deux paires de faces latérales ont pour aires totales $2xh$ et $2yh$. L’aire en mètres carrés est
$$
f(x,y)=xy+\frac 2x+\frac 2y.
$$
Toute paire $(x,y)$ de réels strictement positifs définit une unique hauteur admissible.

![Patron de la boîte ouverte. Un fond de côtés x et y porte quatre parois de hauteur h.](figures/patron-boite.svg)

### Question 2.2

Pour $t>0$, prenons $x=y=t$. Alors $f(t,t)=t^2+4/t\ge t^2$. Pour dépasser un seuil $B>0$, il suffit de choisir $t>\sqrt B$.

### Question 2.3

Sur le quadrant ouvert, les équations du gradient nul sont $y=2/x^2$ et $x=2/y^2$. Elles donnent $x^2y=xy^2=2$. Puisque $xy>0$, on a $x=y$, puis $x^3=2$. En posant $a=\sqrt[3]{2}$, le seul point critique est donc $(a,a)$, qui vérifie bien les deux équations.

### Question 2.4

La hessienne a pour coefficients diagonaux $4/x^3$ et $4/y^3$, et pour coefficients mixtes $1$. Au point $(a,a)$ sa forme quadratique vaut
$$
2u^2+2uv+2v^2=u^2+v^2+(u+v)^2>0
$$
pour $(u,v)\ne(0,0)$. Comme $f$ est de classe $C^2$ et que son gradient y est nul, $(a,a)$ est un minimum local strict.

### Question 2.5

Pour tout $a>0$ et tout $t>-a$, une réduction au même dénominateur donne
$$
\frac1{a+t}-\left(\frac1a-\frac{t}{a^2}\right)
=\frac{t^2}{a^2(a+t)}\ge 0.
$$
Reprenons $a=\sqrt[3]{2}$ et posons $s=\sqrt{xy}>0$. De $x+y\ge 2s$, on tire $2/x+2/y=2(x+y)/s^2\ge 4/s$. Appliquons l’inégalité précédente à $t=s-a$. Comme $4/a^2=2a$ et $4/a=2a^2$, on obtient
$$
f(x,y)\ge s^2+\frac4s
\ge s^2+\frac4a-\frac4{a^2}(s-a)
=(s-a)^2+3a^2\ge 3\cdot 2^{2/3}.
$$
L’égalité impose $x=y$ et $s=a$, donc $x=y=a$ et $h=1/a^2=a/2$. L’aire minimale vaut $3\cdot 2^{2/3}$ mètres carrés. Sur la demi-droite $x=y=t\ge a$, l’aire est continue, part du minimum et tend vers l’infini. Par le théorème des valeurs intermédiaires, toutes les aires de $[3\cdot 2^{2/3},+\infty[$ sont possibles.
