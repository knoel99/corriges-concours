# Agro-Véto BCPST — Maths 2015 · Corrigé guidé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | modèle exact non renseigné (famille GPT-6) | effort non renseigné · vitesse non renseignée | 06/12/2026 | — |

## I — La fonction arcsinus

> [!INDICATION]
> Sur l’intervalle choisi, le cosinus est positif à l’intérieur. C’est ce qui fixe le signe de la racine dans la dérivée de la réciproque.

**1–3.** Le sinus est continu et strictement croissant de $-1$ à $1$ sur $[-\pi/2,\pi/2]$. Il y réalise une bijection sur $[-1,1]$. Sa réciproque $A$ vérifie $A(1/2)=\pi/6$ et $A(-\sqrt2/2)=-\pi/4$. Son graphe est le symétrique de la branche du sinus par rapport à $y=x$. Il joint $(-1,-\pi/2)$ à $(1,\pi/2)$ en passant par $(0,0)$.

![Figure 1 — Graphe de l’arcsinus dans un repère orthonormé.](figures/arcsinus.svg)

**4–6.** $\sin A(x)=x$ et $A(x)\in[-\pi/2,\pi/2]$, donc $\cos A(x)=\sqrt{1-x^2}$. Le théorème de la réciproque donne $A'(x)=1/\sqrt{1-x^2}$ pour $|x|<1$. Au voisinage de zéro, $(1-t)^{-1/2}=1+t/2+o(t)$. Par substitution $t=x^2$ puis intégration depuis zéro, $A(x)=x+x^3/6+o(x^3)$.

## II — Aire d’une maille aléatoire

**1–2.** Pour $0\le x\le1$, $\mathbb P(\sin\Theta\le x)=\mathbb P(\Theta\le A(x))=2A(x)/\pi$. La répartition vaut 0 à gauche de 0 et 1 à droite de 1. Elle est continue partout. Sa dérivée sur $]0,1[$ donne la densité $2/(\pi\sqrt{1-x^2})$, nulle ailleurs. L’intégration redonne la répartition jusqu’en 1 par continuité.

**3a–b et 4.** Comme $0\le X\le1$, tous les moments considérés existent. En utilisant la loi de $\Theta$, $\mathbb EX=(2/\pi)\int_0^{\pi/2}\sin t\,dt=2/\pi$. L’aire moyenne de la maille est donc $2ab/\pi$. De même $\mathbb E X^2=(2/\pi)\int_0^{\pi/2}\sin^2t\,dt=1/2$ grâce à $\sin^2t=(1-\cos 2t)/2$. Cela revient à substituer $x=\sin t$ dans l’intégrale de la densité sur l’intervalle de bijectivité.

**5a–c.** Poser $\mu=2/\pi$, $\sigma^2=1/2-4/\pi^2$. Par indépendance, $\mathbb E M_n=\mu$ et $\operatorname{Var}M_n=\sigma^2/n$. Pour une variable $Z$ de variance finie, $\mathbb P(|Z-\mathbb EZ|\ge t)\le\operatorname{Var}(Z)/t^2$ pour $t>0$. Prendre $t=\sqrt{20\sigma^2/n}$ donne $\mathbb P(\mu-t\le M_n\le\mu+t)\ge0{,}95$.

**6a–b.** Le développement de $A$ donne $\mathbb P(X\le1/n)=2/(\pi n)+1/(3\pi n^3)+o(n^{-3})$, d’où les constantes demandées $2/\pi$ et $1/(3\pi)$. Comme $p_n=1-2A(1-1/n)/\pi$, $p_n\to0$ et $\sin(\pi(1-p_n)/2)=1-1/n$. Or $\cos u=1-u^2/2+o(u^2)$. En prenant $u=\pi p_n/2$, on a $1/n\sim\pi^2p_n^2/8$, donc $p_n\sim(2\sqrt2/\pi)/\sqrt n$.

## III — Une suite de polynômes

> [!INDICATION]
> Appliquez la formule de somme des cosinus aux angles $2(n+1)A(x)$ et $2A(x)$. Vous obtenez une récurrence sans calculer ces angles.

**1–3.** $P_0=1$, $P_1=1-2X^2$ par l’angle double, puis $P_2=2P_1^2-1=1-8X^2+8X^4$. On a $\cos(a+b)+\cos(a-b)=2\cos a\cos b$. Avec $a=2(n+1)A(x)$ et $b=2A(x)$, $f_{n+2}=2(1-2x^2)f_{n+1}-f_n$. La même récurrence définit les $P_n$. Si les rangs $n,n+1$ ont degrés $2n,2n+2$, le premier terme au rang suivant a degré $2n+4$ et son terme dominant ne peut être annulé par $P_n$. La récurrence prouve les degrés et l’égalité avec $f_n$ sur $[-1,1]$.

**4a–b.** Pour $|x|<1$, en posant $v=2nA(x)$,
$$
f'_n=-\frac{2n\sin v}{\sqrt{1-x^2}},\qquad
f''_n=-\frac{4n^2\cos v}{1-x^2}
-\frac{2nx\sin v}{(1-x^2)^{3/2}}.
$$
On déduit après simplification $(x^2-1)f''_n+xf'_n-4n^2 f_n=0$.

## IV — Éléments propres de l’endomorphisme

**1–2a.** On a $\phi(X^j)=j^2X^j-j(j-1)X^{j-2}$ pour $j\ge2$, et $\phi(1)=0,\ \phi(X)=X$. Le degré n’augmente pas, ce qui donne l’endomorphisme demandé. Dans la base canonique de $\mathbb R_3[X]$ sa matrice est
$$
\begin{pmatrix}0&0&-2&0\\0&1&0&-6\\0&0&4&0\\0&0&0&9\end{pmatrix}.
$$

**2b.** Les quatre valeurs diagonales distinctes donnent une base propre. Par exemple les vecteurs de coordonnées de $1,X,2X^2-1,4X^3-3X$ (valeurs propres 0, 1, 4, 9) conviennent par le calcul précédent.

**3–5.** Dans la base $1,X,\ldots,X^{2n+1}$, avec indices débutant à 0, la colonne $j$ porte $j^2$ en ligne $j$ et, pour $j\ge2$, $-j(j-1)$ en ligne $j-2$, toutes les autres entrées étant nulles. La matrice triangulaire a $2n+2$ valeurs propres distinctes $j^2$ pour $0\le j\le2n+1$. Elle est diagonalisable et tous ses espaces propres sont des droites. L’équation de III.4 donne $\phi(P_k)=(2k)^2P_k$, d’abord sur $]-1,1[$ puis comme identité polynomiale. Comme $P_k\ne0$, $E_{(2k)^2}=\operatorname{Vect}(P_k)$.
