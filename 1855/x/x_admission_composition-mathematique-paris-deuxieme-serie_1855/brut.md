# École polytechnique — Composition de mathématiques (Paris, 2e série) 1855 · Corrigé brut

*Corrigé rédigé par IA, non officiel.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | GPT-6.2 Astra | xhigh · ultrafast | 04/12/2026 | — |

## Infinité de racines

Posons $f(x)=\tan x-x$. Entre deux pôles consécutifs, $f'(x)=\tan^2x$. La dérivée est positive sauf en des points isolés, donc $f$ est strictement croissante sur chacune de ces branches. Sur la branche centrale, $f(0)=0$ et c’est l’unique racine.

Pour tout entier $k\geq 1$, $f(k\pi)=-k\pi<0$, tandis que $f(x)$ tend vers $+\infty$ quand $x$ tend vers $k\pi+\pi/2$ par valeurs inférieures. La continuité et la stricte croissance donnent **une racine unique entre $k\pi$ et $k\pi+\pi/2$**. Sur l’autre moitié de la même branche, $f(x)<f(k\pi)<0$. Par imparité, les opposés des racines positives sont les racines négatives. Il y a donc une infinité de racines réelles.

## Plus petite racine positive

La première branche qui livre une racine strictement positive correspond à $k=1$. Pour la calculer, employons $g(x)=\sin x-x\cos x$, de mêmes zéros que $f$ là où $\cos x\ne 0$. Dangereuse pour l’évaluation de $\tan x$, l’extrémité $3\pi/2$ est utilisable avec $g$ puisque $g(\pi)=\pi$ et $g(3\pi/2)=-1$. Sur cet intervalle, $g'(x)=x\sin x<0$ à l’intérieur.

En divisant l’intervalle en deux et en gardant à chaque fois la moitié aux extrémités de signes contraires, puis en contrôlant les deux bornes décimales, on obtient
$$g(4{,}493409)\simeq 2{,}01\times10^{-6},\qquad
g(4{,}493411)\simeq-6{,}76\times10^{-6}.$$
La racine appartient donc à $(4{,}493409\,;\,4{,}493411)$. Les deux bornes ont le même arrondi au dix-millième. La valeur demandée est **$4{,}4934$ radians**.
