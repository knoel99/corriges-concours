# B/L · Mathématiques · 20 juin 2023 · Planche 1 · Corrigé brut

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | GPT-6.2 Astra | ultra · vitesse non renseignée | 02/12/2026 | — |

## Exercice 1 · Signe d’une différence exponentielle

On étudie la fonction $f(x)=x-e^{-1/x}$ et le signe de sa dérivée.

### Question 1.1

Comme $e>2>0$, on a $e^2>4$. En passant aux inverses de nombres strictement positifs, il vient $e^{-2}<1/4$.

### Question 1.2

Le domaine est $\mathbb R\setminus\{0\}$. Lorsque $x\to\pm\infty$, l’exponentielle tend vers $1$, donc $f(x)\to\pm\infty$ respectivement. Lorsque $x\to0^-$, $-1/x\to+\infty$ et $f(x)\to-\infty$. Lorsque $x\to0^+$, $-1/x\to-\infty$ et $f(x)\to0$.

### Question 1.3

Sur son domaine, $f$ est de classe $C^1$ par composition et différence de fonctions de classe $C^1$. Pour $x\ne0$, $f'(x)=1-x^{-2}e^{-1/x}=1-g(1/x)$ avec $g(t)=t^2e^{-t}$ pour $t\in\mathbb R$.

### Question 1.4

On a $g'(t)=t(2-t)e^{-t}$. Ainsi $g$ décroît strictement de $+\infty$ à $0$ sur $]-\infty,0]$, croît de $0$ à $4e^{-2}$ sur $[0,2]$, puis décroît vers $0$ sur $[2,+\infty[$. La limite en $+\infty$ découle de la domination des puissances par l’exponentielle. Le tableau est donné ci-dessous. Sur la partie positive, $g(t)\le 4e^{-2}<1$. Sur la partie négative $g$ est continue et strictement décroissante de $+\infty$ à $0$, donc il existe un unique $c<0$ tel que $g(c)=1$.

![Variations de g sur la droite réelle. Le sommet de la branche positive a pour valeur 4e⁻².](figures/variations-g.svg)

### Question 1.5

Pour $x>0$, on a $g(1/x)\le4e^{-2}<1$. Donc $f'(x)>0$ et $f$ croît strictement sur $]0,+\infty[$. Sa limite en $0^+$ vaut $0$, d’où $f(x)>0$ pour tout $x>0$.

## Exercice 2 · Rang d’une matrice aléatoire

L’endomorphisme $u$ a pour matrice $M$ dans la base canonique $(e_i)$ de $\mathbb R^n$. À la ligne $i$, tous les coefficients situés à partir de la diagonale valent $a_i$, ceux à sa gauche sont nuls.

### Question 2.1

Avec $e'_1=e_1$ et $e'_i=e_i-e_{i-1}$ pour $i\ge2$, on a $e_j=\sum_{i=1}^j e'_i$ par télescopage. La famille $(e'_i)$ engendre donc tout l’espace. Comme elle compte $n$ éléments, c’est une base.

### Question 2.2

La colonne $j$ donne $u(e_j)=\sum_{i=1}^j a_i e_i$. Pour $j\ge2$, en lui soustrayant la colonne $j-1$, on trouve $u(e'_j)=a_j e_j$. Pour $j=1$ cette même formule résulte de la première colonne.

### Question 2.3

Soit $J=\{j\mid a_j\ne0\}$ et $r=|J|$. L’image de $\sum_j t_j e'_j$ est $\sum_j t_j a_j e_j$. Elle s’annule exactement si $t_j=0$ pour chaque $j\in J$. Une base du noyau est $(e'_j)_{j\notin J}$ et sa dimension est $n-r$. L’image a pour base $(e_j)_{j\in J}$ et dimension $r$, car ces vecteurs sont atteints et indépendants.

### Question 2.4

Ici le rang vaut $\sum_{j=1}^n a_j$, somme de $n$ variables de Bernoulli indépendantes de paramètre $p$. Il suit donc $\mathcal B(n,p)$ et son espérance vaut $np$, y compris pour $p=0,1$.

### Question 2.5

La matrice est inversible si tous les $a_j$ valent $1$. Pour $p_n=\alpha-\beta n^{-\gamma}$, la probabilité est donc $p_n^n$. Si $\alpha<1$, $0\le p_n^n\le\alpha^n\to0$. Pour $\alpha=1$ et $n$ assez grand,
$$
n\log p_n=n\log(1-\beta n^{-\gamma})\sim-\beta n^{1-\gamma}.
$$
Après exponentiation, la limite vaut $0$ pour $0<\gamma<1$, $e^{-\beta}$ pour $\gamma=1$, et $1$ pour $\gamma>1$.
