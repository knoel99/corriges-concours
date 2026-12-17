# Agro-Véto BCPST — Maths 2018 · Corrigé guidé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | modèle exact non renseigné (famille GPT-6) | effort non renseigné · vitesse non renseignée | 06/12/2026 | — |

## Exercice — Une densité sur la demi-droite

> [!INDICATION]
> Sur la demi-droite positive, la densité est l’opposée de la dérivée de $\exp(-t^2/(2c^2))$. Cette observation sert aussi au calcul des moments.

**1–2.** Pour $t>0$, $f'(t)=c^{-2}e^{-t^2/(2c^2)}(1-t^2/c^2)$. Nulle sur $]-\infty,0]$, $f$ est continue en 0, croît jusqu’à $t=c$, où elle atteint $1/(c\sqrt e)$, puis décroît vers 0 par domination exponentielle. Elle est positive ou nulle et son intégrale vaut $[-e^{-t^2/(2c^2)}]_0^\infty=1$. C’est une densité.

![Figure 1 — Graphe avec axes exprimés en unités de c et de 1/c.](figures/densite.svg)

**3a–c.** L’intégrale gaussienne sur $\mathbb R$ vaut $\sqrt{2\pi}$. Par parité et avec $u=t/c$, on en déduit $\int_0^\infty e^{-t^2/(2c^2)}\,dt=c\sqrt{\pi/2}$. Une intégration par parties sur $[0,R]$ donne $\int_0^R t f(t)\,dt=-R e^{-R^2/(2c^2)}+\int_0^Re^{-t^2/(2c^2)}\,dt$. Le terme de bord tend vers zéro. L’espérance existe et vaut $c\sqrt{\pi/2}$.

**4–5.** De même, pour $n\ge0$, une intégration par parties avec le facteur $t^{n+2}$ donne $\mathbb E(X^{n+2})=(n+2)\int_0^\infty t^{n+1}e^{-t^2/(2c^2)}\,dt=c^2(n+2)\mathbb E(X^n)$. Les termes de bord sont nuls et le membre de droite est fini par hypothèse. Partir de $1$ et $c\sqrt{\pi/2}$ donne respectivement les produits des entiers pairs et impairs, donc

$$
\mathbb E(X^{2n})=2^nc^{2n}n!,\qquad
\mathbb E(X^{2n+1})=\sqrt{2\pi}\frac{(2n+1)!\,c^{2n+1}}{2^{n+1}n!}.
$$

En passant de $n$ à $n+1$, ces deux expressions sont bien multipliées par $(2n+2)c^2$ et $(2n+3)c^2$.

**6a–c.** Pour toute variable de variance finie et tout $a>0$, $\mathbb P(|X-\mathbb EX|\ge a)\le\operatorname{Var}(X)/a^2$. Ici $\mathbb E(X^2)=2c^2$, donc $\sigma^2=c^2(4-\pi)/2$. Poser $\mu=c\sqrt{\pi/2}$. L’intervalle $[\mu-10\sigma,\mu+10\sigma]$ contient $X$ avec probabilité au moins $0{,}99$.

**7–8.** Pour $\gamma\ge0$, $\mathbb P(X\le\gamma)=1-e^{-\gamma^2/(2c^2)}$. Le seuil exact vaut $\gamma=c\sqrt{2\log 100}\simeq3{,}03c$. La borne inférieure de l’intervalle précédent est négative et sa borne supérieure vaut environ $7{,}80c$. L’intervalle exact $[0,\gamma]$ est donc strictement inclus dans l’intervalle obtenu par l’inégalité.

## Problème — Diffusion d’Ehrenfest

> [!INDICATION]
> Les probabilités de transition issues d’un état se lisent dans une même colonne, car la loi est écrite comme un vecteur colonne.

**I.1a–b.** Si l’état vaut 0 ou 2, l’état suivant est 1. S’il vaut 1, il devient 0 ou 2 avec probabilité $1/2$ chacun. En appliquant les probabilités totales, les composantes de $Y_{n+1}$ valent $(Y_{n,1}/2,Y_{n,0}+Y_{n,2},Y_{n,1}/2)$, ce qui donne la matrice annoncée. Elle admet trois vecteurs propres indépendants $(1,2,1)$, $(1,-2,1)$ et $(1,0,-1)$ pour $1,-1,0$ respectivement, donc elle est diagonalisable.

**I.2.** Depuis $j$, on va vers $j-1$ avec probabilité $j/N$ et vers $j+1$ avec probabilité $(N-j)/N$. La colonne $j$ de $A$ contient ces deux valeurs aux lignes correspondantes, avec une seule issue aux bords. La formule des probabilités totales sur les états $j$ donne $Y_{n+1}=AY_n$.

**I.3–5.** Pour $A^{\mathsf T}x=x$, l’équation en 0 impose $x_0=x_1$. Pour $0<j<N$, $Nx_j=jx_{j-1}+(N-j)x_{j+1}$. Si $x_{j-1}=x_j$, elle impose $x_{j+1}=x_j$. Ainsi pour $N=2,3$ les espaces demandés sont respectivement engendrés par $(1,1,1)$ et $(1,1,1,1)$. Dans tout format, les colonnes de $A$ somment à 1, donc le vecteur constant non nul est propre pour $A^{\mathsf T}$ au titre de 1. La matrice $(A-I)^{\mathsf T}$ a un noyau non trivial. Son déterminant, égal à celui de $A-I$, est nul, donc 1 est aussi valeur propre de $A$.

**II.1–2.** L’incrément vaut $+1$ ou $-1$. Son espérance conditionnelle en l’état $k$ est $(N-k)/N-k/N=1-2k/N$. En moyennant sur $k$, $\mathbb E(X_{n+1}-X_n)=1-2\mathbb E(X_n)/N$.

**II.3–4.** Avec $m_n=\mathbb E(X_n)$, $m_{n+1}-N/2=(1-2/N)(m_n-N/2)$. Ainsi $m_n=N/2+(1-2/N)^n(m_0-N/2)$. Pour $N>2$ le facteur géométrique tend vers zéro. En moyenne, l’urne 1 finit par contenir la moitié des boules.

> [!INDICATION]
> Dans le régime stationnaire, examinez le flux entre deux niveaux consécutifs. L’équation au bord fixe le premier flux, puis la récurrence fixe les suivants.

**III.1–2.** Si $Ax=x$, le bord donne $x_1=Nx_0$. Poser $J_k=(N-k)x_k-(k+1)x_{k+1}$ pour $0\le k<N$. L’équation de la ligne intérieure $k$ s’écrit $J_{k-1}=J_k$. Donc tous les $J_k$ sont nuls et $x_{k+1}=(N-k)x_k/(k+1)$. Le produit donne $x_k=\binom Nk x_0$. Ces valeurs satisfont les équations ainsi que le dernier bord $Nx_N=x_{N-1}$. L’espace propre est de dimension 1.

**III.3–6.** Le binôme donne $\sum_{k=0}^N\binom Nk=2^N$. L’unique normalisation est $\pi_k=2^{-N}\binom Nk$. C’est la loi binomiale $\mathcal B(N,1/2)$, de moyenne $N/2$ et de variance $N/4$. Si $Y_0=\pi$, alors $Y_n=A^n\pi=\pi$ pour tout $n$. Cette loi est stationnaire, bien que chaque réalisation change d’état à chaque étape.
