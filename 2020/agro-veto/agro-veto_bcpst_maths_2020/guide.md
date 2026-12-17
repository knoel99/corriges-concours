# Agro-Véto BCPST — Maths 2020 · Corrigé guidé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | modèle exact non renseigné (famille GPT-6) | effort non renseigné · vitesse non renseignée | 06/12/2026 | — |

## I — Décalage circulaire et racines de l’unité

> [!INDICATION]
> Écrivez l’image d’une colonne sous la forme d’un déplacement de ses coordonnées. Vérifiez ensuite que la somme des coordonnées définit une forme linéaire sur le corps précisé dans l’énoncé.

**1a–b.** $D_p(x_1,\ldots,x_p)^t=(x_2,\ldots,x_p,x_1)^t$. Son inverse effectue donc le décalage opposé. En particulier
$$D_3^{-1}=\begin{pmatrix}0&0&1\\1&0&0\\0&1&0\end{pmatrix},\qquad
D_4^{-1}=\begin{pmatrix}0&0&0&1\\1&0&0&0\\0&1&0&0\\0&0&1&0\end{pmatrix}.$$
En dimension $p$, $D_p^{-1}=D_p^t=D_p^{p-1}$, car $p$ décalages successifs ramènent la colonne à l’identique.

**2a–d.** Pour $u,v\in\mathbb C^p$ et $c\in\mathbb C$, la somme des coordonnées de $cu+v$ vaut $cf(u)+f(v)$. Le vecteur non nul $(1,-1,0,\ldots,0)^t$ appartient au noyau, donc $f$ n’est pas injective. Tout $z\in\mathbb C$ a pour antécédent $(z,0,\ldots,0)^t$. La surjectivité donne un rang complexe égal à 1. Le noyau a dimension complexe $p-1$ par le théorème du rang.

**3.** Posons $\omega=e^{2\pi i/p}\ne1$. La somme géométrique vaut $\sum_{k=0}^{p-1}\omega^k=(1-\omega^p)/(1-\omega)=0$. Ainsi la moyenne des affixes est nulle et le centre de gravité des sommets est l’origine.

**4.** Si $z=re^{i\theta}$, avec $r>0$, l’égalité $z^p=1$ équivaut à $r^p=1$ et $p\theta\in2\pi\mathbb Z$. Cela équivaut à $r=1$, $\theta=2k\pi/p$ pour un entier $k$. Chacune des valeurs ainsi obtenues a bien sa puissance $p$ égale à 1.

## II — Diffusion sur le cercle

> [!INDICATION]
> Les voisins du sommet zéro sont les sommets $1$ et $p-1$. Passez des probabilités aux vecteurs propres du décalage, puis rassemblez les racines qui ont la même partie réelle. L’hypothèse d’un nombre impair de sommets devient importante pour prendre la limite des puissances.

**5–7.** Avec des indices pris modulo $p$, la formule des probabilités totales donne $P(U_{n+1}=j)=[P(U_n=j-1)+P(U_n=j+1)]/2$. La ligne $j$ de $M_p$ a donc deux coefficients $1/2$ aux colonnes $j-1,j+1$ et zéro ailleurs. Ainsi $X_n=M_p^nX_0$ avec $X_0=(1,0,\ldots,0)^t$. Les deux permutations de coordonnées étant inverses, $M_p=(D_p+D_p^{-1})/2$.

**8a–b.** Pour $p=3$, $M_3$ est réelle symétrique. Sur $u=(1,1,1)^t$ elle agit par 1 et sur le plan des vecteurs de somme nulle elle agit par $-1/2$. On peut donc choisir
$$P=\begin{pmatrix}1&1&1\\1&-1&0\\1&0&-1\end{pmatrix},\quad
D=\operatorname{diag}(1,-1/2,-1/2),\quad
P^{-1}=\tfrac13\begin{pmatrix}1&1&1\\1&-2&1\\1&1&-2\end{pmatrix}.$$
Ses colonnes donnent une base propre et la multiplication vérifie $PP^{-1}=I_3$.

**8c.** Dans $M_3^nX_0$, le terme suivant $u$ est $u/3$ et le reste est multiplié par $(-1/2)^n$. Chaque sommet a donc une probabilité limite de $1/3$.

**9–10.** L’équation $D_pv=zv$ impose successivement $v_j=z^{j-1}v_1$ pour $j=1,\ldots,p$, puis $z^p v_1=v_1$. Un vecteur propre non nul a $v_1\ne0$. Les valeurs propres sont donc les $z_k$, avec droites propres engendrées par $v_k=(1,z_k,\ldots,z_k^{p-1})^t$. Construire $Q$ avec ces $p$ colonnes. Elles sont indépendantes car les valeurs propres sont distinctes et donnent la diagonalisation demandée. Pour $k\ne0$, $f(v_k)=0$ par sommation géométrique.

**11–13.** $D_p^{-1}v_k=z_k^{-1}v_k$. La même base diagonalise $M_p$ avec valeurs propres $(z_k+z_k^{-1})/2=\cos(2k\pi/p)$. La valeur 1 correspond uniquement à $k=0$, donc $G_0=\mathbb C u$ avec $u=(1,\ldots,1)^t$. Pour $p=2q+1$ et $1\le k\le q$, les seuls indices aux mêmes cosinus sont $k,p-k$. Ainsi $G_k=\operatorname{Vect}(v_k,v_{p-k})$ a dimension 2 et est inclus dans $\ker f$.

**14a–b.** Les groupes précédents partagent une base complète en sous-bases disjointes. Tout $V$ s’écrit donc de façon unique $\sum_{k=0}^qV_k$ avec $V_k\in G_k$. Tous les termes sauf $V_0$ ont somme nulle. Comme $f(u)=p$, on trouve $V_0=f(V)u/p$.

**15a–c.** Pour $1\le k\le q$, $0<2k\pi/p<\pi$, donc $|\cos(2k\pi/p)|<1$ et sa puissance $n$ tend vers zéro. Décomposer $X_0$ comme en 14 et appliquer $M_p^n$ donne $X_n\to u/p$, car $f(X_0)=1$. La loi sur les sommets tend vers la loi uniforme.

## III — Une variable aléatoire issue de la cotangente

> [!INDICATION]
> Exploitez la symétrie des points d’indices $k$ et $p-k$. Pour l’équivalent final, encadrez la somme par deux intégrales de rectangles, jusqu’à identifier l’ordre de grandeur des erreurs de bord.

**16a–b.** Le domaine est $\mathbb R\setminus\pi\mathbb Z$. Sur chaque intervalle $(k\pi,(k+1)\pi)$ la cotangente décroît de $+\infty$ à $-\infty$ et s’annule en $(k+1/2)\pi$.

![Figure 1 — Graphe de la cotangente sur quatre intervalles consécutifs.](figures/cotangente.svg)

**17.** Pour $\theta=2k\pi/p$, la droite passant par $(1,0)$ et $(\cos\theta,\sin\theta)$ a pente $\sin\theta/(\cos\theta-1)$. En $x=-1$ l’ordonnée est $2\sin\theta/(1-\cos\theta)=2\cot(\theta/2)$ par les formules d’angle double.

**18–19.** Pour $p=3$ les valeurs $2/\sqrt3$ et $-2/\sqrt3$ sont équiprobables, donc $E(Z_3)=0$ et $E(|Z_3|)=2/\sqrt3$. En général les termes $k,p-k$ sont opposés car $\cot(\pi-x)=-\cot x$. Ils se compensent dans l’espérance de $Z_p$, qui est nulle.

**20.** Les termes sont positifs pour $1\le k\le q$. La symétrie des valeurs absolues donne $E(|Z_p|)=4pS_p/(p-1)$.

**21.** Au voisinage de zéro, $\cot x\sim1/x$. L’intégrale de cette fonction positive sur $(0,\pi/2]$ diverge. On peut aussi utiliser la primitive $\ln(\sin x)$.

**22–23.** La cotangente décroît sur $(0,\pi)$, donc sur chaque intervalle $[k\pi/p,(k+1)\pi/p]$, sa valeur est majorée par celle à l’extrémité gauche. L’intégration donne l’inégalité de la Q22. En sommant pour $1\le k\le q$ et en divisant par $\pi$, il vient
$$S_p\ge\frac{\ln\sin((q+1)\pi/p)-\ln\sin(\pi/p)}{\pi}.$$

**24–25.** Puisque $(q+1)/p\to1/2$, le premier logarithme tend vers zéro et le second vers $-\infty$. Ainsi $S_p\to+\infty$ et $E(|Z_p|)\to+\infty$. Comme $\sin(\pi/p)\sim\pi/p$, on a $\ln\sin(\pi/p)=\ln\pi-\ln p+o(1)\sim-\ln p$.

**26.** Pour le majorant isoler $k=1$ puis utiliser le rectangle de droite pour $2\le k\le q$. On obtient
$$\pi S_p\le\frac\pi p\cot(\pi/p)+\ln\sin(q\pi/p)-\ln\sin(\pi/p).$$
Le premier terme tend vers 1 et le deuxième vers zéro. Avec le minorant de 23, $\pi S_p=\ln p+O(1)$. Le long des impairs, $E(|Z_p|)\sim(4/\pi)\ln p$.
