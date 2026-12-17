# HEC Toutes options — Mathématiques II 1985 · Corrigé guidé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | GPT-6.2 Astra | xhigh · ultrafast | 04/12/2026 | — |

## Présentation du sujet

L’entreprise reçoit les candidats dans un ordre aléatoire et décide après chaque entretien. Que vaut une stratégie qui refuse d’abord un échantillon de candidats, puis engage le premier qui surpasse tout cet échantillon ? Les sommes harmoniques de la première partie permettront de choisir le seuil et de calculer la probabilité de recruter le meilleur. Dans les quatre heures prévues, distinguer trois événements qui auront des probabilités différentes : engager au rang $j$, engager le meilleur au rang $j$, ou simplement entendre le candidat de rang $j$.

## Première partie

On note $H_n=\sum_{k=1}^n1/k$ et $H_0=0$. On étudie $u_n=H_n-\ln n$ et $v_n=H_n-\ln(n+1)$.

### Question 1

> [!INDICATION]
> Dériver les deux fonctions et prendre zéro comme point de référence.

#### Solution

Sur $]-1,+\infty[$, $\varphi(x)=\ln(1+x)-x$ et $\psi(x)=\ln(1+x)-x/(1+x)$ ont pour dérivées $-x/(1+x)$ et $x/(1+x)^2$. Ainsi $\varphi$ croît puis décroît de part et d’autre de 0, tandis que $\psi$ décroît puis croît. Elles valent toutes deux 0 en 0. **$\varphi\le0$ et $\psi\ge0$, avec égalité seulement pour $x=0$.**

### Question 2

> [!INDICATION]
> Exprimer séparément les deux différences successives et choisir l’argument convenable pour chacune.

#### Solution

On obtient $u_{n+1}-u_n=1/(n+1)-\ln(1+1/n)=-\psi(1/n)<0$. De même $v_{n+1}-v_n=1/(n+1)-\ln(1+1/(n+1))=-\varphi(1/(n+1))>0$. **$u$ est strictement décroissante et $v$ strictement croissante.**

### Question 3

> [!INDICATION]
> Contrôler l’écart entre les deux suites, et chercher une borne pour chacune.

#### Solution

On a $u_n-v_n=\ln(1+1/n)>0$, et cet écart tend vers zéro. Ainsi $v_1\le v_n<u_n\le u_1$. Les suites monotones et bornées convergent, et leurs limites coïncident. **Leur limite commune $a$ vérifie $v_n\le a\le u_n$.**

### Question 4.a

> [!INDICATION]
> Encadrer la limite en utilisant des indices différents pour les deux bornes afin de simplifier leur différence.

#### Solution

Pour $n\ge2$ on a $v_{n-1}\le a\le u_n$, et $u_n-v_{n-1}=1/n$. Ainsi **$n_0=100$ convient** puisque $0\le a-v_{n-1}\le1/n\le10^{-2}$ pour $n\ge100$.

### Question 4.b

> [!INDICATION]
> À une précision moindre, un nombre plus petit de termes peut suffire.

#### Solution

En sommant dix termes, on obtient $v_{10}\simeq0{,}53107$ et $u_{10}\simeq0{,}62638$. Toute valeur dans cet encadrement est à moins de $0{,}1$ de **$0{,}6$**, valeur approchée de $a$ demandée.

## Deuxième partie

Les $n!$ ordres de passage sont équiprobables, avec $n\ge5$. L’échantillon initial a $s-1$ membres. Le seuil $s$ est donc le rang du premier entretien auquel une embauche est possible.

### Question 1.a

> [!INDICATION]
> Une place donnée n’a aucun privilège dans une permutation uniforme. Appliquer ce fait une fois à toute la liste, une fois à un préfixe.

#### Solution

Pour $s\le k\le n$, le meilleur de tous les candidats est uniforme parmi les $n$ positions. Le meilleur des $k-1$ premiers occupe une position uniforme parmi ces $k-1$ places. Par conséquent **$P(E_k)=1/n$ et $P(F_{k,s})=(s-1)/(k-1)$**.

### Question 1.b

> [!INDICATION]
> Une fois fixée la place du meilleur de tous, que sait-on de l’ordre des candidats précédents ?

#### Solution

Conditionnellement à $E_k$, les $k-1$ premières places sont encore échangeables, donc $P(F_{k,s}\mid E_k)=(s-1)/(k-1)$. Le meilleur est recruté en $k$ exactement lorsque $E_k$ se produit et que personne entre le seuil et $k-1$ n’a dépassé l’échantillon. Cette dernière condition est $F_{k,s}$. Ainsi $P(E_k\cap F_{k,s})=(s-1)/(n(k-1))$. Les rangs de recrutement étant incompatibles, leur sommation donne

$$
\boxed{\theta_n(s)=\frac{s-1}{n}\sum_{k=s-1}^{n-1}\frac1k.}
$$

### Question 1.c

> [!INDICATION]
> À seuil fixé, séparer la somme harmonique croissante d’une somme initiale constante.

#### Solution

La somme de II.1.b vaut $H_{n-1}-H_{s-2}=\ln n+v_{n-1}-H_{s-2}$. Pour $s$ fixé, $v_{n-1}$ converge et $\ln n/n\to0$. **$\theta_n(s)\to0$.**

### Question 2.a

> [!INDICATION]
> À quelle place se trouve le meilleur de toute la liste si personne ne dépasse l’échantillon ?

#### Solution

Il n’y a aucun recrutement si et seulement si le meilleur des $n$ se trouve parmi les $s-1$ candidats de l’échantillon. Cette place est uniforme, donc **$P(\text{aucun recrutement})=(s-1)/n$**.

### Question 2.b

> [!INDICATION]
> Restreindre le raisonnement à la liste des j premiers, sans imposer que le recruté soit le meilleur de tous les n.

#### Solution

Le candidat $j$ est recruté si et seulement s’il est le meilleur des $j$ premiers et si le meilleur des $j-1$ premiers se trouvait dans l’échantillon. La probabilité du premier fait est $1/j$. Conditionnellement à ce fait, toutes les places antérieures restent échangeables. Ainsi

$$
\boxed{P(\text{recrutement en }j)=\frac{s-1}{j(j-1)}\quad(s\le j\le n).}
$$

### Question 2.c

> [!INDICATION]
> Le dernier entretien peut être atteint même si aucune embauche n’a lieu.

> [!INDICATION]
> Pour l’espérance, compter la probabilité d’entendre chaque candidat.

#### Solution

Pour $s\le j<n$, $X=j$ signifie recrutement en $j$. Pour $j=n$, il faut ajouter le cas sans recrutement. **La loi est**

$$
P(X=j)=\begin{cases}
\dfrac{s-1}{j(j-1)},&s\le j<n,\\[3pt]
\dfrac{s-1}{n-1},&j=n,\\[3pt]
0,&\text{sinon}.
\end{cases}
$$

Le cas $j=n$ vient de $(s-1)/(n(n-1))+(s-1)/n$. Le nombre $X$ est la somme des indicatrices des entretiens effectivement tenus. Pour les $s-1$ premiers la probabilité vaut 1. Pour $s\le j\le n$, entendre le candidat $j$ exige que le meilleur des $j-1$ premiers ait été dans l’échantillon, de probabilité $(s-1)/(j-1)$. Ainsi

$$
\boxed{\mathbb E(X)=(s-1)\left(1+\sum_{k=s-1}^{n-1}\frac1k\right).}
$$

> [!PIEGE]
> Confondre $X=n$ et « le candidat de rang $n$ est engagé » ferait disparaître le cas où aucun candidat n’est engagé.

## Troisième partie

Notons $B_n(r)=\sum_{k=r}^{n-1}1/k$ pour $1\le r<n$ et $B_n(n)=0$. À $n$ fixé ces sommes décroissent strictement lorsque leur première borne augmente.

### Question 1.a

> [!INDICATION]
> Comparer deux valeurs consécutives du seuil, puis chercher où la différence change de signe.

> [!INDICATION]
> Vérifier aux deux extrémités que le changement de signe existe.

#### Solution

Pour $2\le s<n$, la formule II.1.b donne

$$
\theta_n(s+1)-\theta_n(s)=\frac{s B_n(s)-(s-1)(1/(s-1)+B_n(s))}{n}
=\boxed{\frac{B_n(s)-1}{n}}.
$$

On a $B_n(2)\ge1/2+1/3+1/4>1$ et $B_n(n-1)=1/(n-1)<1$. Aucune des sommes $B_n(s)$, $2\le s<n$, ne vaut 1, d’après le résultat admis. Il existe donc un unique $s_n$, premier rang tel que $B_n(s_n)<1$, avec $3\le s_n\le n-1$. Les différences successives sont positives avant ce rang, négatives à partir de ce rang. **$s_n$ est l’unique maximum, caractérisé par $B_n(s_n)<1<B_n(s_n-1)$.**

### Question 1.b

> [!INDICATION]
> Pour chaque n, repérer deux sommes de rangs consécutifs de part et d’autre de 1.

#### Solution

Les sommes donnent les valeurs suivantes.

| $n$ | $s_n$ | $B_n(s_n)$ | $B_n(s_n-1)$ |
|---:|---:|---:|---:|
| 5 | 3 | $7/12$ | $13/12$ |
| 6 | 3 | $47/60$ | $77/60$ |
| 7 | 3 | $19/20$ | $29/20$ |
| 8 | 4 | $319/420$ | $153/140$ |

### Question 1.c

> [!INDICATION]
> Passer de n à n+1 ajoute la même quantité à chacune des sommes. Comparer ensuite deux premières bornes consécutives.

#### Solution

$B_{n+1}(s_n-1)=B_n(s_n-1)+1/n>1$ impose $s_{n+1}\ge s_n$. Or $B_{n+1}(s_n+1)=B_n(s_n)-1/s_n+1/n<1$ car $s_n<n$. Ainsi **$s_{n+1}=s_n$ ou $s_n+1$.**

### Question 2.a

> [!INDICATION]
> Minorer chaque terme d’une tranche par son dernier terme, puis découper la longue somme en deux tranches.

#### Solution

Les $q$ termes d’indices $q+1$ à $2q$ sont chacun au moins égaux à $1/(2q)$ et le premier est strictement supérieur si $q>1$. **Leur somme dépasse $1/2$.** La même comparaison appliquée à $2q$ montre que la tranche de $2q+1$ à $4q$ dépasse elle aussi $1/2$. **De $q+1$ à $4q$, la somme dépasse donc 1.**

### Question 2.b

> [!INDICATION]
> Choisir q de sorte que la première tranche commence au seuil optimal.

#### Solution

Posons $q=s_n-1\ge2$. Si $4q\le n-1$, la somme $B_n(s_n)$ contiendrait la tranche allant de $q+1$ à $4q$, supérieure à 1. Cela contredirait III.1.a. Donc **$s_n-1>(n-1)/4$.**

### Question 3.a

> [!INDICATION]
> Les deux sommes qui encadrent 1 ne diffèrent que d’un terme. Utiliser III.2.b pour contrôler ce terme.

#### Solution

On a $1<B_n(s_n-1)=B_n(s_n)+1/(s_n-1)<1+1/(s_n-1)$. Par III.2.b, $s_n\to+\infty$, donc **$B_n(s_n-1)\to1$**. Par II.1.b, cette somme est exactement $n\theta_n(s_n)/(s_n-1)$, **qui tend aussi vers 1**.

### Question 3.b

> [!INDICATION]
> Écrire chacune des sommes harmoniques comme une suite de la partie I plus un logarithme.

#### Solution

L’expression à étudier vaut

$$
B_n(s_n-1)-\ln\frac n{s_n-1}
=[H_{n-1}-\ln n]-[H_{s_n-2}-\ln(s_n-1)]
=v_{n-1}-v_{s_n-2}.
$$

Les deux indices tendent vers $+\infty$ et les deux termes vers $a$, donc **la différence tend vers zéro**.

### Question 3.c

> [!INDICATION]
> Réunir les deux limites précédentes et appliquer l’exponentielle.

#### Solution

On a $\ln(n/(s_n-1))\to1$, d’où $n/(s_n-1)\to e$. Comme $(s_n-1)/s_n\to1$, **$n/s_n\to e$**. La formule $\theta_n(s_n)=(s_n-1)B_n(s_n-1)/n$ donne **$\theta_n(s_n)\to1/e$**.

### Question 4.a

> [!INDICATION]
> Utiliser la limite pour une première estimation. Un test de deux sommes consécutives départage les seuils entiers proches.

#### Solution

Pour $n=300$, $300/e\simeq110{,}36$ donne un seuil voisin de 110. Plus précisément, $B_{300}(110)\simeq1{,}00619$ et $B_{300}(111)\simeq0{,}99710$. **Le seuil optimal est 111**. On refuse donc d’abord 110 candidats.

### Question 4.b

> [!INDICATION]
> La limite donne une approximation immédiate ; la somme harmonique précise le résultat au seuil trouvé.

#### Solution

La probabilité est voisine de **$1/e\simeq0{,}368$**. Au seuil 111, la formule exacte donne $(110/300)B_{300}(110)\simeq0{,}36894$.

### Question 4.c

> [!INDICATION]
> Dans l’espérance, utiliser à la fois la taille de l’échantillon et la limite de la somme harmonique.

#### Solution

Comme $s_n-1\sim n/e$ et $B_n(s_n-1)\to1$, on a $\mathbb E(X)\sim2n/e$. Pour 300 candidats, cela donne **environ 221 entretiens**. La formule du rang exact donne $110(1+B_{300}(110))\simeq220{,}68$.

### Question 5.a

> [!INDICATION]
> Au seuil inchangé, la somme gagne un terme, mais le facteur qui la multiplie diminue.

#### Solution

Posons $s=s_n=s_{n+1}$ et $B=B_n(s-1)>1$. Alors

$$
\alpha_n=\frac{\theta_{n+1}(s)}{\theta_n(s)}
=\frac n{n+1}\frac{B+1/n}{B}
=\frac{n+1/B}{n+1}<1.
$$

### Question 5.b

> [!INDICATION]
> Calculer la dérivée de la fraction homographique. Identifier ensuite l’argument de f qui donne le rapport des probabilités.

#### Solution

Posons $s=s_n$. Le facteur constant $sn/((n+1)(s-1))$ de $f$ est positif. Sur $[0,1]$, la dérivée de $(x+1/n)/(x+1/(s-1))$ vaut

$$
\frac{1/(s-1)-1/n}{(x+1/(s-1))^2}>0.
$$

**$f$ est strictement croissante** et $f(1)=1$. Si $s_{n+1}=s+1$, la formule de II.1.b donne $\alpha_n=f(B_n(s))$, puisque le numérateur fait intervenir $B_n(s)+1/n$ et le dénominateur $B_n(s)+1/(s-1)$. Comme $0<B_n(s)<1$, **$\alpha_n<1$ également dans ce cas.**

### Question 6

> [!INDICATION]
> Pour exclure deux augmentations consécutives, comparer la somme de deux nouveaux termes à celle du terme qui disparaît au bas de la somme.

#### Solution

Comme $n/s_n\to e>2$, on a pour tout $n$ assez grand $1/s_n>2/n>1/n+1/(n+1)$. Posons $s=s_n$ et supposons $s_{n+1}=s+1$. Alors

$$
B_{n+2}(s+1)=B_n(s)-1/s+1/n+1/(n+1)<B_n(s)<1.
$$

Le premier rang où la somme est inférieure à 1 vérifie donc $s_{n+2}\le s+1$. La monotonie de III.1.c donne $s_{n+2}\ge s_{n+1}=s+1$. Ainsi **$s_{n+2}=s_{n+1}$**.

## Bilan

Refuser un nombre fixe de candidats donne une probabilité de succès qui tend vers zéro. Refuser une fraction convenablement choisie de la liste conserve une chance positive, et le maximum se repère sans comparer toutes les probabilités une à une. Il suffit de chercher où une somme d’inverses franchit 1. La différence entre deux seuils peut compter pour le nombre d’entretiens, même quand les probabilités de succès sont très proches.
