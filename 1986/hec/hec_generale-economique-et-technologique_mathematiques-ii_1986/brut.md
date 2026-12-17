# HEC Générale, économique et technologique — Mathématiques II 1986 · Corrigé brut

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | GPT-6.2 Astra | xhigh · ultrafast | 04/12/2026 | — |

## I. Tests par tirages de paquets de circuits, avec remise

### Question 1.a

Si $|A|=r$, les parties ne rencontrant pas $A$ sont exactement les parties de $C\setminus A$, ensemble de cardinal $n-r$. **Il y en a $2^{n-r}$.**

### Question 1.b

Une partie contenant $A$ s’écrit de manière unique $A\cup T$, où $T\subset C\setminus A$. **Il y en a encore $2^{n-r}$.**

### Question 2.a

Le tirage est uniforme sur l’ensemble des $2^n$ parties de $C$. **$P(G=B)=2^{-n}$** pour toute partie donnée $B$.

### Question 2.b

Par division du nombre de parties contenant $A$ par celui de toutes les parties, **$P(A\subset G)=2^{n-r}/2^n=2^{-r}$.**

### Question 2.c

Pour $j\ne n$, $P(c_n,c_j\in G)=1/4$ et $P(c_n\in G)=1/2$. Ainsi **$P(c_j\in G\mid c_n\in G)=1/2$.**

### Question 3.a

Chacune des $2^{n-1}$ parties $S$ contenant $c_n$ s’obtient comme $G_i$ si $B_i=S$ ou si $B_i=C\setminus S$. Ces deux paquets ont la même probabilité $2^{-n}$, donc $G_i$ est uniforme sur les parties contenant $c_n$. Un circuit sain $c_j$ figure dans la moitié de ces parties. Les $G_i$ sont indépendants car chacun dépend de son seul tirage $B_i$, et ces tirages se font indépendamment avec remise. **$P(c_j\in D_h)=(1/2)^h$** puisque $D_h=\bigcap_{i=1}^hG_i$.

### Question 3.b

Si $E$ est constitué de $r$ circuits sains, un paquet conservé qui contient $E$ est déterminé par les choix des $n-1-r$ circuits restants. Ainsi $P(E\subset G_i)=2^{n-1-r}/2^{n-1}=2^{-r}$. Par indépendance des tests, **$P(E\subset D_h)=2^{-rh}$**. Pour $E$ vide, cette formule vaut 1.

### Question 3.c

Pour chaque ensemble $J$ d’indices sains, la probabilité que tous les $c_j$, $j\in J$, appartiennent à $D_h$ vaut $2^{-h|J|}=\prod_{j\in J}P(c_j\in D_h)$, d’où **l’indépendance mutuelle des appartenances**. En posant $U_j=\mathbf1_{\{c_j\in D_h\}}$, le développement de $\prod_{j\in J}(1-U_j)$ et la même factorisation donnent $P(c_j\notin D_h,\ j\in J)=(1-2^{-h})^{|J|}$. **Les non-appartenances sont aussi mutuellement indépendantes.**

### Question 3.d

L’événement $D_h=\{c_n\}$ signifie que chacun des $n-1$ circuits sains a été exclu. La question précédente donne

$$
\boxed{P(D_h=\{c_n\})=(1-2^{-h})^{n-1}.}
$$

## II. Étude du nombre de tests nécessaires pour détecter la panne

### Question 1.a

Avec $a_k=1-(1-2^{-k})^{n-1}$, on a $a_0=1$, et $(a_k)$ décroît vers 0. Donc $a_{k-1}-a_k\ge0$ pour $k\ge1$ et $\sum_{k=1}^q(a_{k-1}-a_k)=1-a_q\to1$. **Ces poids définissent une probabilité sur $\mathbb N^*$.**

### Question 1.b

La fonction de répartition vaut **$F(x)=0$ pour $x<1$ et $F(x)=(1-2^{-\lfloor x\rfloor})^{n-1}$ pour $x\ge1$**. Pour $n=3$, les premières marches, sur $[1,2[$, $[2,3[$ et $[3,4[$, ont respectivement pour hauteurs $1/4$, $9/16$ et $49/64$.

![Fonction de répartition en escalier pour trois circuits.](figures/repartition-1986.svg)

### Question 2.a

Pour $k\ge1$, les $D_j$ sont décroissants pour l’inclusion et contiennent toujours $c_n$. Ainsi $\{X_n\le k\}=\{D_k=\{c_n\}\}$. Par I.3.d, **$P(X_n\le k)=(1-2^{-k})^{n-1}=1-a_k$.** Cette probabilité tendant vers 1, la détection intervient presque sûrement en un temps fini.

### Question 2.b

Pour $k\ge1$, avec $P(X_n\le0)=0$, la différence des probabilités cumulées donne **$P(X_n=k)=a_{k-1}-a_k$**, loi de II.1.a.

### Question 3.a

Pour $s\ge1$, $\sum_{k\ge0}(2^{-k})^s$ est géométrique de rapport $2^{-s}<1$, et sa somme vaut $(1-2^{-s})^{-1}$. Le binôme donne $a_k=\sum_{s=1}^{n-1}(-1)^{s+1}\binom{n-1}{s}(2^{-k})^s$. C’est une combinaison finie de termes de séries absolument convergentes. **$\sum_{k\ge0}a_k$ converge.**

### Question 3.b

Pour $q\ge1$, on trouve $\sum_{k=1}^q k(a_{k-1}-a_k)=\sum_{k=0}^{q-1}a_k-q a_q$. Or $a_q\le(n-1)2^{-q}$, par l’inégalité $1-(1-t)^{n-1}\le(n-1)t$ sur $[0,1]$ (ou par la borne d’union des survies). Donc $qa_q\to0$, et la différence des sommes demandée tend vers zéro. On en tire

$$
\boxed{\mathbb E(X_n)=\sum_{k=0}^{+\infty}a_k<+\infty.}
$$

### Question 4.a

Pour $p\ge1$ et $t\ge0$, $0\le f_p(t)=1-(1-e^{-t})^p\le p e^{-t}$, par la même inégalité que précédemment. La fonction est continue et l’exponentielle intégrable. **$I_p=\int_0^{+\infty} f_p(t)\,dt$ converge.**

### Question 4.b

On a $f_{p+1}(t)-f_p(t)=e^{-t}(1-e^{-t})^p$, dont une primitive est $(1-e^{-t})^{p+1}/(p+1)$. Les valeurs aux bornes donnent $I_{p+1}-I_p=1/(p+1)$. Comme $I_1=\int_0^{+\infty}e^{-t}\,dt=1$, la sommation donne **$I_{n-1}=\sum_{m=1}^{n-1}1/m$.**

### Question 4.c

La décroissance de $1/t$ fournit pour $m\ge2$

$$
\int_m^{m+1}\frac{dt}{t}\le\frac1m\le\int_{m-1}^m\frac{dt}{t}.
$$

L’inégalité de gauche vaut aussi pour $m=1$. En la sommant de 1 à $n-1$, puis en sommant celle de droite de 2 à $n-1$ après avoir isolé le terme 1, on obtient **$\ln n\le I_{n-1}\le 1+\ln(n-1)$**. Les deux bornes divisées par $\ln n$ tendent vers 1, donc **$I_{n-1}/\ln n\to1$.**

### Question 4.d

Sur $[0,+\infty[$, $1-2^{-u}$ croît de 0 à 1. Par conséquent $g_n(u)=1-(1-2^{-u})^{n-1}$ décroît de 1 à 0, et $g_n(k)=a_k$. Sur $[k-1,k]$ elle reste entre les hauteurs $a_k$ et $a_{k-1}$, d’où **$a_k\le\int_{k-1}^k g_n(u)\,du\le a_{k-1}$.**

### Question 4.e

Pour $q\ge2$, II.4.d donne
$\sum_{k=1}^q a_k\le\int_0^q g_n(u)\,du\le\sum_{k=0}^{q-1}a_k$. Pour $t=u\ln2$ l’intégrale devient $(\ln2)^{-1}\int_0^{q\ln2} f_{n-1}(t)\,dt$. À la limite, le membre de gauche est $\mathbb E(X_n)-a_0$ et celui de droite $\mathbb E(X_n)$. Donc

$$
\boxed{\mathbb E(X_n)-1\le I_{n-1}/\ln2\le\mathbb E(X_n).}
$$

### Question 4.f

Par II.4.c et e,

$$
\frac{\ln n}{\ln2}\le\mathbb E(X_n)\le1+\frac{1+\ln(n-1)}{\ln2}.
$$

Les deux bornes, multipliées par $\ln2/\ln n$, tendent vers 1. **$\mathbb E(X_n)\sim \ln n/\ln 2$.**

### Question 5.a

Les circuits sont testés un par un jusqu’au test positif. Le rang de $c_n$ est uniforme dans une permutation de $C$. **$P(Y_n=j)=1/n$ pour $1\le j\le n$.**

### Question 5.b

On obtient **$\mathbb E(Y_n)=n^{-1}\sum_{j=1}^n j=(n+1)/2$.**

### Question 6.a

$\mathbb E(X_n)/\mathbb E(Y_n)\sim 2\ln n/(n\ln2)$, donc **la limite est zéro**.

### Question 6.b

Pour $n=100$, l’encadrement de II.4.f donne $6{,}64<\mathbb E(X_{100})<9{,}08$, tandis que $\mathbb E(Y_{100})=50{,}5$. Pour $n=1\,000$, il donne $9{,}96<\mathbb E(X_{1000})<12{,}42$, contre $\mathbb E(Y_{1000})=500{,}5$. **Dans les deux cas, les tests par paquets demandent moins de tests en moyenne.**
