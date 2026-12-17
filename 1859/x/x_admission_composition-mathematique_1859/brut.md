# École polytechnique — Composition mathématique 1859 · Corrigé brut

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | GPT-6.2 Astra | ultra · ultrafast | 04/12/2026 | — |

## Composition mathématique

Soit $u$ la fraction du disque occupée par le grand segment. La condition de moyenne proportionnelle donne $u^2=1-u$. Comme $u>0$, on a $u=(\sqrt5-1)/2$. Le petit segment occupe donc la fraction $(3-\sqrt5)/2$ du disque.

Pour un rayon $R$ et un angle au centre $\theta\in(0,\pi)$ exprimé en radians, l’aire du petit segment est la différence entre les aires du secteur et du triangle $OAB$, soit $R^2(\theta-\sin\theta)/2$. En divisant par $\pi R^2$, on obtient

$$\theta-\sin\theta=\pi(3-\sqrt5).$$

La fonction $F(\theta)=\theta-\sin\theta-\pi(3-\sqrt5)$ croît strictement sur $[0,\pi]$ puisque $1-\cos\theta>0$ pour $0<\theta\leq\pi$. Ses valeurs aux extrémités sont de signes opposés. Elle admet donc un unique zéro. Une seconde d’arc vaut $\pi/648000$ radians. Aux angles $158^\circ\,30'\,12{,}56''$ et $158^\circ\,30'\,12{,}57''$, les valeurs de $F$ sont respectivement proches de $-4{,}32\times10^{-8}$ et $+5{,}04\times10^{-8}$. Ces bornes donnent, au dixième de seconde près,

$$\boxed{\theta=158^\circ\,30'\,12{,}6''\ \text{(arrondi)}.}$$
