# B/L · Mathématiques · 14 juin 2023 · Planche 2 · Corrigé brut

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | GPT-6.2 Astra | ultra · vitesse non renseignée | 02/12/2026 | — |

## Exercice 1 · Aire d’un rectangle aléatoire

Les longueurs indépendantes $B$ et $H$ suivent la même loi géométrique de paramètre $0<p<1$ sur les entiers strictement positifs. On écrit $q=1-p$, si bien que $\mathbb P(B=k)=p q^{k-1}$ pour $k\ge1$.

### Question 1.1

Les deux possibilités sont $(B,H)=(1,2)$ et $(2,1)$. Elles sont disjointes. Par indépendance, chacune a pour probabilité $p\cdot pq$. Ainsi $\mathbb P(BH=2)=2p^2q=2p^2(1-p)$.

### Question 1.2

Les longueurs sont indépendantes et de même espérance $1/p$. Donc $\mathbb E(BH)=\mathbb E(B)\mathbb E(H)=1/p^2$.

### Question 1.3

Les événements $\{B=H=k\}$, $k\ge1$, sont disjoints. Par indépendance,
$$
\mathbb P(B=H)=\sum_{k=1}^\infty p^2q^{2(k-1)}
=\frac{p^2}{1-q^2}=\frac{p}{2-p}.
$$

## Exercice 2 · Une suite de fonctions et ses croisements

Pour $n\ge1$ et $t>0$, on étudie $f_n(t)=(t/n)^n\exp(t+n)$.

### Question 2.1

On a $\log f_n(t)=n\log(t/n)+t+n$. Sa dérivée vaut $n/t+1>0$. Comme $f_n(t)>0$, on obtient $f'_n(t)=(1+n/t)f_n(t)>0$ pour tout $t>0$.

### Question 2.2

À $t>0$ fixé, $f_n(t)=e^t(et/n)^n$. Pour $n\ge 2et$, cette quantité est au plus $e^t2^{-n}$ et tend vers zéro. À $n$ fixé, pour $t\ge n$ on a $(t/n)^n\ge1$, donc $f_n(t)\ge e^{t+n}\to+\infty$.

### Question 2.3

Comme $\log(1+u)\sim u$ en zéro, $n\log(1+1/n)\to1$. Par continuité de l’exponentielle, $((n+1)/n)^n\to e$. Le terme $(n/(n+1))^n$ est son inverse, donc tend vers $1/e$.

### Question 2.4

Le quotient se réduit à
$$
\frac{f_{n+1}(t)}{f_n(t)}=\frac{e\,n^n}{(n+1)^{n+1}}t=\frac{t}{t_n},
\qquad t_n=\frac{(n+1)^{n+1}}{e\,n^n}>0.
$$
Il est inférieur à 1 pour $0<t<t_n$, égal à 1 en $t_n$, supérieur à 1 pour $t>t_n$. La pente est strictement positive, donc l’abscisse de croisement est unique.

### Question 2.5

On obtient
$$
\frac{t_n}{n}=\frac1e\left(1+\frac1n\right)^{n+1}
=\frac1e\left(1+\frac1n\right)^n\left(1+\frac1n\right)\longrightarrow 1.
$$

### Question 2.6

Chaque courbe part avec une limite nulle lorsque $t\downarrow0$, croît et tend vers $+\infty$. Les premières intersections entre rangs consécutifs sont aux abscisses $4/e$, $27/(4e)$ et $256/(27e)$. À chaque croisement, la courbe de rang supérieur passe de dessous à dessus. Pour $t$ fixé, les courbes de grand rang ont une ordonnée qui tend vers zéro.

![Les quatre premiers rangs sur axes linéaires puis logarithmiques en ordonnée. Les points repèrent les trois croisements consécutifs.](figures/courbes-et-croisements.svg)
