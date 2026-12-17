# Centrale-Supélec MP-MPI — Maths 2 2023 · Corrigé guidé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | GPT-6.2 Astra | max · vitesse non renseignée | non renseignée | — |
| Révision | GPT-6.2 Sol | ultra · standard | 15/12/2026 | [voir le diff](https://github.com/knoel99/corriges-concours/commit/af289fe25949b2febd982b803265d989c98d1baf#diff-20774b008230e2ac3414af461db543c57a26312e71eee94897e0efd54dc1da33) |

## Présentation du sujet

Comment une marche dont chaque pas vaut $-1$ ou $1$ peut-elle avoir une limite décrite par une intégrale ? Le sujet construit le lien : à chaque valeur possible de la marche normalisée, on associe une cellule dont **l’aire est la probabilité de cette valeur**. Les hauteurs des cellules approchent la fonction gaussienne ; les aires de cellules consécutives approchent donc l’intégrale de cette fonction.

- **I — Résultats préliminaires (Q1–Q17).** Deux calculs d’une même limite déterminent l’intégrale de Gauss. On estime ensuite les queues gaussiennes. Un argument de premier franchissement, indépendant du calcul intégral, prépare l’étude du maximum de la marche.
- **II — Étude d’une suite de fonctions (Q18–Q27).** Le point technique est l’usage de Stirling pour un indice $k$ qui varie avec $n$. Il faut obtenir une erreur uniforme sur un segment avant de traiter les deux demi-droites restantes.
- **III — Applications (Q28–Q33).** L’interprétation des aires donne le théorème central limite dans le cas symétrique. La dernière question combine les parties I et III pour contrôler tous les instants $p\le n$ à la fois.

**Gestion des 4 heures.** Un partage possible est de réserver 1 h 15 à la partie I, 1 h 30 à la partie II et 1 h à la partie III, avec 15 minutes de relecture. Q1–Q4, Q7, Q18–Q19 et Q29–Q30 sont de bons points d’entrée. Si le calcul de Q24 résiste, son résultat permet de poursuivre dès Q25. À la relecture, vérifier en priorité de quels paramètres dépendent les constantes et les rangs de convergence.

## Partie I — Résultats préliminaires

Les deux premières sous-parties relèvent de l’analyse : comparaison d’intégrales, intégration par parties, convergence dominée et équivalents. Dans la troisième, la décomposition en événements disjoints remplace le calcul d’intégrales.

**I.A — Calcul d’une intégrale classique**

On intègre la même fonction $t\mapsto(1+t^2)^{-n}$ sur $[0,1]$ pour $I_n$, et sur $[0,+\infty[$ pour $K_n$.

**I.A.1)**

### Q1
> [!INDICATION]
> Sur $[0,1]$, chercher un majorant constant du dénominateur, puis tenir compte de la longueur de l’intervalle.

#### Solution

Sur tout l’intervalle, $1+t^2\le 2$. Comme $n>0$, l’inverse de sa puissance $n$ est au moins $2^{-n}$. L’intervalle est de longueur $1$, donc
$$\boxed{I_n\ge 2^{-n}.}$$

Une autre minoration, plus forte pour $n\ge 3$, se déduit de $\log(1+t^2)\le t^2\le t$. En intégrant $e^{-nt}$, on trouve $I_n\ge(1-e^{-n})/n$, donc aussi $I_n\ge 1/(2n)$. La première borne suffit pour Q4.

### Q2
> [!INDICATION]
> Vérifier d’abord la convergence au voisinage de chaque borne. Pour la valeur demandée, reconnaître une dérivée usuelle.

#### Solution

Sur tout segment de $\mathbb R_+$, l’intégrande est continue. À partir de $t=1$, elle est comprise entre $0$ et $t^{-2n}$. Le critère de Riemann s’applique car $2n\ge 2$. **L’intégrale impropre $K_n$ converge.**

Pour $n=1$, l’intégrale jusqu’à $T$ vaut $\arctan T-\arctan 0$. Le passage à la limite donne
$$\boxed{K_1=\frac{\pi}{2}.}$$

### Q3
> [!INDICATION]
> Chercher une droite située sous la parabole $t\mapsto 1+t^2$, avec égalité en $t=1$.

> [!INDICATION]
> Pour le comportement quand $n$ tend vers l’infini, il suffit d’intégrer le majorant pour $n\ge 2$.

#### Solution

La différence entre $1+t^2$ et sa tangente en $1$ est $(t-1)^2$. Ainsi $1+t^2\ge 2t$. Pour $t\ge 1$, cela donne un majorant qui conserve le facteur géométrique $2^{-n}$ :
$$\begin{aligned}
0\le\int_1^\infty (1+t^2)^{-n}\,dt
&\le 2^{-n}\int_1^\infty t^{-n}\,dt\\
&=\frac{1}{2^n(n-1)}\qquad(n\ge 2).
\end{aligned}$$
Comme $n/(n-1)$ est borné pour $n\ge 2$, cette dernière quantité est un $O(1/(n2^n))$. C’est **l’estimation demandée**.

### Q4
> [!INDICATION]
> Q3 contrôle une différence. Pour prouver un équivalent, à quelle quantité faut-il la rapporter ?

#### Solution

On a exactement $K_n=I_n+\int_1^\infty(1+t^2)^{-n}\,dt$. La minoration de $I_n$ en Q1 permet de transformer la majoration de la queue en majoration de l’erreur relative :
$$0\le\frac{K_n-I_n}{I_n}\le\frac{1}{n-1}\qquad(n\ge 2).$$
En ajoutant $1$ au quotient central, on obtient $K_n/I_n\to 1$. Donc
$$\boxed{I_n\sim K_n.}$$

> [!PIEGE]
> Savoir que $K_n-I_n$ tend vers $0$ ne suffit pas pour conclure à un équivalent : les deux termes peuvent eux-mêmes tendre vers $0$.

### Q5
> [!INDICATION]
> Réduire au même dénominateur la différence des intégrandes de $K_n$ et de $K_{n+1}$.

> [!INDICATION]
> Dans le numérateur obtenu, garder un facteur $t$ et associer l’autre à la dérivée de $(1+t^2)^{-n}$.

#### Solution

La différence des intégrandes vaut $t^2(1+t^2)^{-n-1}$. Or la dérivée de $(1+t^2)^{-n}$ est $-2nt(1+t^2)^{-n-1}$. Sur le segment $[0,T]$, une intégration par parties fournit
$$\int_0^T\frac{t^2}{(1+t^2)^{n+1}}\,dt
=-\frac{T}{2n(1+T^2)^n}+\frac{1}{2n}\int_0^T\frac{dt}{(1+t^2)^n}.$$
Le premier terme tend vers $0$ car $1-2n<0$. Le membre de gauche tend vers $K_n-K_{n+1}$ ; on a donc
$$\boxed{K_n=K_{n+1}+\frac{1}{2n}K_n.}$$

### Q6
> [!INDICATION]
> Itérer la récurrence à partir de $K_1$. Pour appliquer Stirling, exprimer le produit des entiers impairs à l’aide de celui des entiers pairs.

#### Solution

La relation de Q5 s’écrit $K_{j+1}=\frac{2j-1}{2j}K_j$. Pour atteindre le rang $m+1$, on utilise les rangs $j=1,\ldots,m$. Le produit des pairs jusqu’à $2m$ vaut $2^m m!$ ; celui des impairs jusqu’à $2m-1$ vaut donc $(2m)!/(2^m m!)$. Avec Q2,
$$K_{m+1}=\frac{\pi}{2}\frac{(2m)!}{4^m(m!)^2}.$$
Stirling donne, après simplification des puissances et des exponentielles,
$$\frac{(2m)!}{4^m(m!)^2}\sim \frac{\sqrt{4\pi m}}{2\pi m}=\frac{1}{\sqrt{\pi m}}.$$
Comme $\sqrt{n-1}\sim\sqrt n$ et que $I_n\sim K_n$, on conclut :
$$\boxed{I_n\sim\frac{\sqrt{\pi}}{2\sqrt n}.}$$

**I.A.2)**

### Q7
> [!INDICATION]
> Dilater l’intervalle d’un facteur $\sqrt n$ ; ne pas oublier de transformer la différentielle.

#### Solution

Posons $u=\sqrt n\,t$. À $t=0$ correspond $u=0$ et à $t=1$ correspond $u=\sqrt n$. Comme $t^2=u^2/n$, le changement de variable donne
$$\boxed{\sqrt n\,I_n=\int_0^{\sqrt n}\left(1+\frac{u^2}{n}\right)^{-n}\,du.}$$

Cette dilatation met en évidence l’échelle $t=u/\sqrt n$ : pour $u$ fixé, l’intégrande transformée a une limite non nulle.

### Q8
> [!INDICATION]
> Le théorème de convergence dominée s’applique sur un domaine fixe. Comment conserver la même intégrale en travaillant toujours sur $\mathbb R_+$ ?

> [!INDICATION]
> Pour la domination, regarder les deux premiers termes du binôme au dénominateur.

#### Solution

Prolongeons par zéro au-delà de $\sqrt n$ la fonction à intégrer en Q7 :
$$g_n(u)=\mathbf 1_{[0,\sqrt n]}(u)\left(1+\frac{u^2}{n}\right)^{-n}\qquad(u\ge 0).$$
Pour chaque $u$ fixé, le point $u$ appartient à l’intervalle dès que $n\ge u^2$. De plus, $n\log(1+u^2/n)\to u^2$. On obtient donc la convergence simple de $g_n$ vers $u\mapsto e^{-u^2}$.

Dans le développement de $(1+u^2/n)^n$, tous les termes sont positifs ou nuls ; la somme des deux premiers vaut $1+u^2$. Il en résulte
$$0\le g_n(u)\le\frac{1}{1+u^2}.$$
Le majorant est indépendant de $n$ et intégrable d’après Q2. Les fonctions $g_n$ sont continues par morceaux et leur limite est continue. Le théorème de convergence dominée donne
$$\boxed{\lim_{n\to\infty}\sqrt n\,I_n=\int_0^\infty e^{-u^2}\,du.}$$

> [!PIEGE]
> La borne $g_n\le 1$ est bien uniforme en $n$, mais la fonction constante $1$ n’est pas intégrable sur $\mathbb R_+$.

### Q9
> [!INDICATION]
> Identifier les deux expressions de la limite de $\sqrt n\,I_n$. Pour la seconde intégrale, distinguer l’effet de la parité de celui du changement d’échelle.

#### Solution

La Q6 fournit la valeur de la limite de gauche en Q8. On en déduit
$$\boxed{\int_0^\infty e^{-u^2}\,du=\frac{\sqrt\pi}{2}.}$$
Sur $\mathbb R$ intervient d’abord un facteur $2$ par parité. Ensuite, le changement de variable $u=\sqrt 2\,v$ fournit le facteur $\sqrt 2$ :
$$\int_{-\infty}^{+\infty}e^{-u^2/2}\,du=2\sqrt 2\int_0^\infty e^{-v^2}\,dv.$$
Par conséquent,
$$\boxed{\int_{-\infty}^{+\infty}e^{-u^2/2}\,du=\sqrt{2\pi}.}$$
C’est précisément la raison du facteur $1/\sqrt{2\pi}$ dans la définition de $\varphi$.

**I.B — Comportement asymptotique de $1-\Phi$**

Écrivons $H(x)=\int_x^\infty\varphi(t)\,dt$. D’après Q9, c’est aussi $1-\Phi(x)$. Une primitive de $\varphi$ n’est pas nécessaire : on utilisera la dérivée de $\varphi$ elle-même.

### Q10
> [!INDICATION]
> Quel facteur multiplicatif transforme $\varphi(t)$ en l’opposé de sa dérivée ?

#### Solution

On a $\varphi'(t)=-t\varphi(t)$. Pour $t\ge x>0$, on peut majorer $\varphi(t)$ par $(t/x)\varphi(t)$. En intégrant et en utilisant $\lim_{t\to\infty}\varphi(t)=0$, on obtient
$$\begin{aligned}
H(x)&\le\frac{1}{x}\int_x^\infty -\varphi'(t)\,dt\\
&=\frac{\varphi(x)}{x}.
\end{aligned}$$
Ainsi **$\varphi(x)/x$ est un majorant de la queue**.

### Q11
> [!INDICATION]
> Étudier la différence entre les deux membres de l’inégalité visée. Sa valeur limite à l’infini est plus simple que sa valeur en un point quelconque.

> [!INDICATION]
> Après dérivation, mettre $\varphi(x)$ en facteur avant de réduire au même dénominateur.

#### Solution

Choisissons $F(x)=H(x)-\frac{x}{1+x^2}\varphi(x)$. Sa limite en $+\infty$ est nulle : la première quantité est un reste d’intégrale convergente, et la seconde tend vers $0$.

La dérivée de $H$ est $-\varphi$, et celle de $x/(1+x^2)$ vaut $(1-x^2)/(1+x^2)^2$. Par dérivation du produit,
$$\begin{aligned}
F'(x)&=\varphi(x)\left(-1-\frac{1-x^2}{(1+x^2)^2}+\frac{x^2}{1+x^2}\right)\\
&=-\frac{2\varphi(x)}{(1+x^2)^2}.
\end{aligned}$$
La fonction $F$ décroît vers $0$ : ses valeurs sont donc supérieures ou égales à $0$. Cela prouve
$$\boxed{\frac{x}{1+x^2}\varphi(x)\le H(x).}$$

### Q12
> [!INDICATION]
> Pour comparer les deux bornes de $H(x)$, diviser l’encadrement par la borne supérieure.

#### Solution

Pour $x>0$, le diviseur $\varphi(x)/x$ est strictement positif. Q10 et Q11 conduisent à
$$\frac{x^2}{1+x^2}\le\frac{1-\Phi(x)}{\varphi(x)/x}\le 1.$$
Les extrémités de l’encadrement tendent toutes deux vers $1$ :
$$\boxed{1-\Phi(x)\sim\frac{e^{-x^2/2}}{x\sqrt{2\pi}}\qquad(x\to+\infty).}$$

**I.C — Une inégalité maximale**

Les sommes partielles $R_p=\sum_{i=1}^p Z_i$ ne sont en général pas indépendantes. Pour exploiter l’indépendance des $Z_i$, il faut séparer ce qui se passe **jusqu’à l’instant $p$** de ce qui se passe **après $p$**.

### Q13
> [!INDICATION]
> Pour une réalisation où le seuil est atteint, repérer le premier indice auquel cela arrive.

#### Solution

Sur $A$, l’ensemble des indices $p$ tels que $|R_p|\ge 3x$ est fini et non vide. Si son premier élément est $p$, tous les indices antérieurs vérifient $|R_i|<3x$ : c’est exactement la définition de $A_p$. Réciproquement, toute réalisation de $A_p$ appartient à $A$.

Le premier indice est unique, donc l’union obtenue est disjointe :
$$\boxed{A=\bigsqcup_{p=1}^n A_p.}$$
Pour $n=1$, on pose $A_1=A$ et la décomposition reste valable.

### Q14
> [!INDICATION]
> Découper $A$ suivant la position finale $R_n$, avant d’utiliser la décomposition de Q13.

#### Solution

Sur une réalisation de $A$, ou bien $|R_n|\ge x$, ou bien $|R_n|<x$. Dans le premier cas, on oublie la contrainte $A$ pour obtenir un majorant. Dans le second, on conserve la partition selon l’indice de premier franchissement :
$$\mathbb P(A\cap\{|R_n|<x\})=\sum_{p=1}^n\mathbb P(A_p\cap\{|R_n|<x\}).$$
En additionnant les deux contributions, on a
$$\boxed{\mathbb P(A)\le\mathbb P(|R_n|\ge x)+\sum_{p=1}^n\mathbb P(A_p\cap\{|R_n|<x\}).}$$

### Q15
> [!INDICATION]
> Si la somme est loin de $0$ à l’instant $p$ et proche de $0$ à l’instant $n$, que peut-on dire de la distance entre ces deux positions ?

#### Solution

L’inégalité triangulaire sous la forme $|R_p|\le |R_n|+|R_n-R_p|$ donne une minoration de l’accroissement. Sur l’événement considéré, $|R_p|\ge 3x$ et $|R_n|<x$ ; par conséquent $|R_n-R_p|>2x$. L’inégalité est stricte à cause de la condition sur $R_n$. On conserve la condition $A_p$, d’où
$$\boxed{A_p\cap\{|R_n|<x\}\subset A_p\cap\{|R_n-R_p|>2x\}.}$$

### Q16
> [!INDICATION]
> De quelles variables dépend chacun des deux événements à droite de l’inclusion de Q15 ?

> [!INDICATION]
> Dans une somme de produits positifs, majorer un des facteurs par son maximum. Que vaut la somme des probabilités des $A_p$ ?

#### Solution

L’événement $A_p$ est défini à partir de $Z_1,\ldots,Z_p$. L’accroissement $R_n-R_p$, lui, est la somme de $Z_{p+1},\ldots,Z_n$. Par indépendance des deux familles, $A_p$ et $\{|R_n-R_p|>2x\}$ sont indépendants. Pour $p=n$, ce dernier événement est vide. Q15 donne donc
$$\mathbb P(A_p\cap\{|R_n|<x\})\le\mathbb P(A_p)\mathbb P(|R_n-R_p|>2x).$$
Notons $m$ le maximum du dernier facteur pour $1\le p\le n$. La somme des produits est au plus $m\sum_p\mathbb P(A_p)$, soit $m\mathbb P(A)$ par disjonction. Elle est donc au plus $m$. En reportant dans Q14,
$$\boxed{\mathbb P(A)\le\mathbb P(|R_n|\ge x)+\max_{1\le p\le n}\mathbb P(|R_n-R_p|>2x).}$$

> [!PIEGE]
> On ne peut pas factoriser directement la probabilité de $A_p\cap\{|R_n|<x\}$ : $R_n$ utilise les premiers pas. C’est le remplacement de $R_n$ par l’accroissement dans Q15 qui rend la factorisation possible.

### Q17
> [!INDICATION]
> Si les deux positions $R_n$ et $R_p$ ont une valeur absolue inférieure à $x$, leur distance peut-elle dépasser $2x$ ?

#### Solution

Par l’inégalité triangulaire, l’événement $\{|R_n-R_p|>2x\}$ est inclus dans $\{|R_n|\ge x\}\cup\{|R_p|\ge x\}$. La probabilité d’une union est majorée par la somme des deux probabilités, sans hypothèse d’indépendance.

Posons $M=\max_{1\le j\le n}\mathbb P(|R_j|\ge x)$. Chacune des deux probabilités est au plus $M$, et le premier terme de la borne de Q16 est lui aussi au plus $M$. On en déduit
$$\boxed{\mathbb P\!\left(\max_{1\le p\le n}|R_p|\ge 3x\right)\le 3\max_{1\le p\le n}\mathbb P(|R_p|\ge x).}$$

> [!METHODE]
> Une simple majoration par la somme des probabilités de franchissement coûterait un facteur $n$. Partitionner selon le **premier** franchissement fait apparaître des poids $\mathbb P(A_p)$ dont la somme vaut $\mathbb P(A)\le 1$.

## Partie II — Étude d’une suite de fonctions

Posons $h_n=1/\sqrt n$, demi-largeur d’une cellule. Les centres sont espacés de $2h_n$ et la hauteur sur $C_{n,k}=[x_{n,k}-h_n,x_{n,k}+h_n[$ est $b_{n,k}=(\sqrt n/2)\,2^{-n}\binom nk$. On étudie d’abord la disposition de ces cellules, puis la taille de leurs hauteurs.

**II.A**

### Q18
> [!INDICATION]
> Écrire le centre avec un seul dénominateur et remplacer $k$ par $n-k$.

#### Solution

Sous la forme $x_{n,k}=(2k-n)/\sqrt n$, le numérateur change de signe lorsque $k$ devient $n-k$. Ainsi
$$\boxed{x_{n,n-k}=-x_{n,k}.}$$
La réflexion par rapport à $0$ échange donc les centres des cellules d’indices $k$ et $n-k$.

### Q19
> [!INDICATION]
> Il s’agit d’un supremum, pas nécessairement d’un maximum. Quelles propriétés de l’ensemble des valeurs suffisent à son existence dans $\mathbb R$ ?

#### Solution

Pour $n$ fixé, $B_n$ ne prend que la valeur $0$ et les $n+1$ hauteurs des cellules. Elle est donc bornée. La fonction $\varphi$ est positive et majorée par $\varphi(0)$. L’ensemble des valeurs de $|B_n-\varphi|$ est alors non vide et majoré ; par la propriété de la borne supérieure dans $\mathbb R$, **$\Delta_n$ existe et est fini**. Il n’est pas nécessaire de trouver un point où il est atteint.

### Q20
> [!INDICATION]
> Examiner d’abord un point intérieur à une cellule et son symétrique. La même justification vaut-elle pour une extrémité de cellule ?

> [!INDICATION]
> À un point de saut, approcher la valeur de $B_n$ par des points du côté où la fonction est continue.

#### Solution

Par Q18, les intérieurs de deux cellules d’indices $k$ et $n-k$ sont symétriques. Leurs hauteurs sont égales car $\binom nk=\binom n{n-k}$. Hors des extrémités de cellules, on a donc $B_n(-x)=B_n(x)$, y compris lorsque les deux valeurs sont nulles.

Voici la disposition pour $n=4$, obtenue directement à partir des coefficients binomiaux. Les ordonnées indiquent $16B_4(x)$ ; `*` signifie « compris » et `o` « exclu ».

```text
16 B4(x)
6                 *-----o
4           *-----o     *-----o
1     *-----o                 *-----o
0 ----o                             *---- x
     -5/2  -3/2  -1/2   1/2   3/2   5/2
```

Ainsi $B_4(-1/2)=6/16$, alors que $B_4(1/2)=4/16$. L’égalité des supremums ne provient donc **pas** d’une parité exacte.

Fixons $x<0$. Comme les extrémités sont en nombre fini, prenons une suite de points négatifs $y_j$ hors des extrémités, tendant vers $x$ par valeurs supérieures. Les cellules étant fermées à gauche, $B_n$ est continue à droite. La parité et la continuité de $\varphi$ donnent alors
$$\begin{aligned}
|B_n(x)-\varphi(x)|
&=\lim_{j\to\infty}|B_n(y_j)-\varphi(y_j)|\\
&=\lim_{j\to\infty}|B_n(-y_j)-\varphi(-y_j)|\\
&\le\sup_{z\ge 0}|B_n(z)-\varphi(z)|.
\end{aligned}$$
Les valeurs pour $x\ge 0$ vérifient déjà cette borne. Comme le supremum sur un sous-ensemble ne dépasse pas celui sur l’ensemble entier,
$$\boxed{\Delta_n=\sup_{x\ge 0}|B_n(x)-\varphi(x)|.}$$

### Q21
> [!INDICATION]
> Repérer la cellule contenant $0$, puis comparer deux hauteurs consécutives par leur quotient.

#### Solution

Si $n$ est pair, $0$ est le centre de la cellule $k=n/2$. Si $n$ est impair, les deux centres les plus proches de $0$ sont $-h_n$ et $h_n$. La cellule de droite commence en $0$ et le contient. Dans les deux cas, lorsqu’on parcourt $\mathbb R_+$, le premier indice est donc $k_0=\lceil n/2\rceil$.

Les facteurs indépendants de $k$ s’éliminent dans le quotient :
$$\frac{b_{n,k+1}}{b_{n,k}}=\frac{n-k}{k+1}.$$
Pour $k_0\le k<n$, ce quotient est au plus $1$. Au-delà de la dernière cellule, la hauteur tombe à $0$. Ainsi **$B_n$ est décroissante au sens large sur $\mathbb R_+$.**

**II.B**

On fixe un segment $[0,\ell]$. Ici $I_n$ n’est plus l’intégrale de la partie I : c’est l’ensemble des indices dont le centre appartient à $[0,\ell+1]$. La marge de $1$ permettra d’inclure une cellule qui rencontre le segment sans y avoir son centre.

### Q22
> [!INDICATION]
> Traduire la borne sur $x_{n,k}$ en une borne sur l’écart entre $k$ et $n/2$.

> [!INDICATION]
> Dans les erreurs de Stirling apparaissent $1/k$ et $1/(n-k)$. Il faut les contrôler par une même constante fois $1/n$, quel que soit l’indice autorisé.

#### Solution

Notons $a=x_{n,k}$. La formule du centre donne
$$k=\frac{n+a\sqrt n}{2}.$$
Le complément $n-k$ s’obtient en changeant le signe de $a$. Comme $0\le a\le\ell+1$, les deux entiers sont au moins $n/4$ dès que $(\ell+1)\sqrt n\le n/2$. Cette condition ne dépend pas de $k$.

On peut donc appliquer la formule de Stirling aux deux factorielles avec, dans chaque cas, une erreur relative en $O(1/n)$ uniforme. Les facteurs exponentiels se multiplient en $e^{-n}$. Le produit de deux facteurs $1+O(1/n)$ est encore de cette forme, donc
$$\boxed{k!(n-k)!=2\pi e^{-n}k^{k+1/2}(n-k)^{n-k+1/2}\bigl(1+O(n^{-1})\bigr).}$$

> [!METHODE]
> Avant d’appliquer Stirling à une famille de factorielles, rechercher le plus petit argument possible. Ici, c’est sa minoration proportionnelle à $n$, et non le seul fait qu’il tende vers l’infini, qui donne la précision en $1/n$.

### Q23
> [!INDICATION]
> Partir de la hauteur exacte. Après simplification, utiliser la somme des exposants au dénominateur pour y répartir une puissance de $n/2$.

#### Solution

Au centre de la cellule, la définition donne
$$B_n(a)=\frac{\sqrt n}{2^{n+1}}\frac{n!}{k!(n-k)!}.$$
Le numérateur $n!$ se développe en $\sqrt{2\pi}\,e^{-n}n^{n+1/2}(1+O(n^{-1}))$. Après division par Q22, les facteurs $e^{-n}$ disparaissent. Le facteur d’erreur au dénominateur peut être inversé : l’inverse de $1+O(n^{-1})$ est encore $1+O(n^{-1})$. Il reste
$$B_n(a)=\frac{1+O(n^{-1})}{\sqrt{2\pi}}\frac{(n/2)^{n+1}}{k^{k+1/2}(n-k)^{n-k+1/2}}.$$
Les deux exposants du dénominateur ont pour somme $n+1$. En divisant chacune des bases par $n/2$, on trouve
$$\boxed{B_n(a)=\frac{1}{\sqrt{2\pi}}\frac{1+O(n^{-1})}{(2k/n)^{k+1/2}(2-2k/n)^{n-k+1/2}}.}$$

### Q24
> [!INDICATION]
> Poser $s=x_{n,k}/\sqrt n$. Séparer, dans les deux exposants de Q23, une partie commune et deux parties opposées.

> [!INDICATION]
> Passer au logarithme du produit. Dans la différence $\log(1+s)-\log(1-s)$, observer quels termes du développement se compensent.

#### Solution

Écrivons toujours $a=x_{n,k}$ et posons $s=a/\sqrt n$. On a $2k/n=1+s$ et $2-2k/n=1-s$. Les exposants valent $(n+1)/2$ corrigé respectivement de $+a\sqrt n/2$ et de $-a\sqrt n/2$. Les deux bases élevées à l’exposant commun se regroupent puisque $(1+s)(1-s)=1-s^2$. La formule de Q23 devient
$$B_n(a)=\frac{1}{\sqrt{2\pi}}\frac{1+O(n^{-1})}{(1-a^2/n)^{(n+1)/2}(1+a/\sqrt n)^{a\sqrt n/2}(1-a/\sqrt n)^{-a\sqrt n/2}}.$$

Soit $D$ le produit des trois puissances au dénominateur. Pour $n$ assez grand, $|s|\le 1/2$ uniformément en $k$, de sorte que l’on peut prendre le logarithme :
$$\log D=\frac{n+1}{2}\log(1-s^2)+\frac{a\sqrt n}{2}\bigl(\log(1+s)-\log(1-s)\bigr).$$
Dans le premier terme, $\log(1-s^2)=-s^2+O(s^4)$. La contribution principale est $-a^2/2$ et l’erreur est en $O(1/n)$ : en particulier, $ns^4=a^4/n$ avec $a$ borné. Dans le second terme, la différence des logarithmes vaut $2s+O(s^3)$. La contribution principale est cette fois $a^2$, et l’erreur est encore en $O(1/n)$, car $|a|\sqrt n\,|s|^3=a^4/n$.

Au total, $\log D=a^2/2+O(n^{-1})$. Par exponentiation, $D^{-1}=e^{-a^2/2}(1+O(n^{-1}))$. On a donc même une erreur relative en $O(n^{-1})$ au centre des cellules, ce qui implique la formule demandée :
$$\boxed{B_n(x_{n,k})=\varphi(x_{n,k})\bigl(1+O(n^{-1/2})\bigr).}$$

> [!PIEGE]
> Remplacer simplement chaque base par son équivalent $1$ perd l’information cherchée : les exposants grandissent. Le logarithme permet de calculer le produit « grand exposant fois petit logarithme », reste compris.

### Q25
> [!INDICATION]
> Q24 ne concerne que les centres. Pour un point quelconque, ajouter et retrancher la valeur de $\varphi$ au centre de sa cellule.

> [!INDICATION]
> Utiliser la demi-largeur de cellule et une borne de $|\varphi'|$ qui ne dépende pas du point choisi.

#### Solution

Dès que $\sqrt n\ge\ell$, chaque point $x\in[0,\ell]$ appartient à une cellule. Son centre $a$ est non négatif, comme on l’a vu en Q21. De plus, $|a-x|\le h_n\le 1$. Ainsi $a\in[0,\ell+1]$ : l’indice de la cellule appartient bien à $I_n$.

Or $B_n(x)=B_n(a)$ et $\varphi$ est de classe $\mathcal C^1$. En posant $L_\ell=\sup_{[0,\ell+1]}|\varphi'|$, on obtient
$$\begin{aligned}
|B_n(x)-\varphi(x)|
&\le |B_n(a)-\varphi(a)|+|\varphi(a)-\varphi(x)|\\
&\le |B_n(a)-\varphi(a)|+L_\ell h_n.
\end{aligned}$$
L’erreur relative de Q24 donne une erreur absolue uniforme puisque $\varphi(a)\le\varphi(0)$. Avec la précision renforcée obtenue dans le calcul, il existe $C_\ell$ tel que, pour $n$ assez grand,
$$\sup_{x\in[0,\ell]}|B_n(x)-\varphi(x)|\le\frac{C_\ell}{n}+\frac{L_\ell}{\sqrt n}.$$
Le majorant tend vers $0$. On peut donc choisir un rang $n_1$ à partir duquel
$$\boxed{\sup_{x\in[0,\ell]}|B_n(x)-\varphi(x)|\le\frac{\varepsilon}{2}.}$$

**II.C**

Le segment $[0,\ell]$ est traité. Il reste à contrôler une infinité de points $x>\ell$, sans utiliser Stirling pour des centres qui ne seraient plus bornés.

### Q26
> [!INDICATION]
> Utiliser la convergence au point $\ell$. Pourquoi peut-on prendre comme tolérance la valeur de la fonction limite en ce point ?

#### Solution

Pour chaque $\ell>0$ fixé, l’estimation sur le segment établie en Q25 implique en particulier $B_n(\ell)\to\varphi(\ell)$. Ce résultat est valable pour tout segment fixé : sa preuve n’utilise pas la petitesse de $\varphi(\ell)$.

Comme $\varphi(\ell)>0$, il existe $n_2$ tel que $|B_n(\ell)-\varphi(\ell)|\le\varphi(\ell)$ dès que $n\ge n_2$. En ne gardant que la majoration,
$$\boxed{B_n(\ell)\le 2\varphi(\ell)\qquad(n\ge n_2).}$$

### Q27
> [!INDICATION]
> Sur $[\ell,+\infty[$, contrôler chaque fonction par sa valeur au bord gauche. Utiliser aussi leur signe.

#### Solution

Fixons $\varepsilon>0$ et choisissons $\ell>0$ tel que $\varphi(\ell)\le\varepsilon/2$. Pour $x\ge\ell$, la décroissance de $\varphi$ sur $\mathbb R_+$ donne $0\le\varphi(x)\le\varepsilon/2$. Pour $n\ge n_2$, celle de $B_n$ et Q26 donnent $0\le B_n(x)\le 2\varphi(\ell)\le\varepsilon$.

Les deux valeurs étant dans $[0,\varepsilon]$, leur distance est au plus $\varepsilon$. Il n’est pas nécessaire d’additionner leurs majorants. Sur $[0,\ell]$, Q25 assure déjà une erreur au plus $\varepsilon/2$ pour $n\ge n_1$. Dès le rang $\max(n_1,n_2)$, l’erreur est donc au plus $\varepsilon$ sur toute la demi-droite positive, et Q20 permet de conclure :
$$\boxed{\Delta_n\longrightarrow 0.}$$

> [!METHODE]
> Pour passer de la convergence uniforme sur tout segment à la convergence uniforme sur une demi-droite, il faut une information de plus sur les queues. Ici, la décroissance transforme l’estimation de toute la queue en une estimation au seul point $\ell$.

## Partie III — Applications

La marche $S_n$ est la somme de $n$ pas indépendants, de signes équiprobables. On va lire sa loi sur l’histogramme de la partie II ; on ne suppose pas connu le théorème central limite que l’on cherche à établir.

**III.A — Théorème central limite**

### Q28
> [!INDICATION]
> Intercaler l’intégrale de $f$ entre $u_n$ et $v_n$ pour séparer l’erreur sur la fonction de l’erreur sur les bornes.

> [!INDICATION]
> Les bornes sont convergentes. Sur quel segment peut-on majorer $|f|$, même si $I$ n’est pas borné ?

#### Solution

La réunion des valeurs de deux suites convergentes et de leurs limites est compacte. Son minimum et son maximum appartiennent à $I$ ; le segment $J$ qu’ils délimitent est donc inclus dans $I$. Il contient toutes les bornes dont on a besoin. Une fonction continue par morceaux sur un segment y est bornée ; écrivons $M=\sup_J|f|$.

L’erreur commise en changeant la fonction, sans changer les bornes, vérifie
$$\left|\int_{u_n}^{v_n}(f_n-f)\right|\le |v_n-u_n|\sup_J|f_n-f|.$$
Elle tend vers $0$, par convergence uniforme et bornitude des longueurs. Pour changer les bornes, la relation de Chasles donne
$$\left|\int_{u_n}^{v_n}f-\int_u^v f\right|
\le M\bigl(|u_n-u|+|v_n-v|\bigr).$$
Cette seconde erreur tend elle aussi vers $0$. Les estimations restant vraies pour des intégrales orientées, il n’y a pas d’ordre à imposer aux bornes. On conclut que
$$\boxed{\lim_{n\to\infty}\int_{u_n}^{v_n}f_n(x)\,dx=\int_u^v f(x)\,dx.}$$

### Q29
> [!INDICATION]
> Quelle information sur le $i$-ème pas est codée par $Y_i$ ? Comparer la probabilité d’une valeur de $T_n$ avec l’aire d’un rectangle.

#### Solution

La variable $Y_i=(X_i+1)/2$ vaut $1$ sur $\{X_i=1\}$ et $0$ sur $\{X_i=-1\}$. C’est donc une Bernoulli de paramètre $1/2$. Ces variables sont indépendantes car chacune est une fonction de son seul pas $X_i$. Leur somme $T_n$ compte presque sûrement les pas positifs et suit une loi binomiale :
$$\mathbb P(T_n=j)=2^{-n}\binom nj.$$
La cellule d’indice $j$ a pour largeur $2/\sqrt n$ et pour hauteur $(\sqrt n/2)\,2^{-n}\binom nj$. Le produit est exactement la probabilité précédente. La valeur en l’extrémité droite ne modifie pas l’intégrale, donc
$$\boxed{\mathbb P(T_n=j)=\int_{x_{n,j}-1/\sqrt n}^{x_{n,j}+1/\sqrt n}B_n(x)\,dx.}$$

> [!METHODE]
> Dans un histogramme dont le pas change avec $n$, c’est l’aire, et non la hauteur, qui représente une masse de probabilité. Le facteur $\sqrt n/2$ est l’inverse de la largeur de cellule.

### Q30
> [!INDICATION]
> Exprimer la position de la marche en fonction du nombre de pas positifs, puis résoudre les deux inégalités portant sur la position normalisée.

#### Solution

En sommant les identités $X_i=2Y_i-1$, on obtient $S_n=2T_n-n$. En posant $W_n=S_n/\sqrt n$, la condition $u\le W_n\le v$ s’écrit
$$\frac{n+u\sqrt n}{2}\le T_n\le\frac{n+v\sqrt n}{2}.$$
Comme $T_n$ est presque sûrement à valeurs dans $\{0,\ldots,n\}$, cet événement coïncide, à un événement de probabilité nulle près, avec la réunion des $\{T_n=j\}$ pour $j\in J_n$. La réunion est disjointe, d’où
$$\boxed{\mathbb P(u\le W_n\le v)=\sum_{j\in J_n}\mathbb P(T_n=j).}$$

### Q31
> [!INDICATION]
> Pour la première limite, réunir les cellules de la somme de Q30. Comparer leurs deux extrémités extérieures à $u$ et $v$ en utilisant le pas du réseau.

> [!INDICATION]
> Pour le passage à une demi-droite, il faut contrôler ce qui est perdu en tronquant très loin à droite. Calculer le second moment de la marche normalisée.

#### Solution

**Sur un intervalle borné.** L’indice $j$ appartient à $J_n$ exactement lorsque $x_{n,j}\in[u,v]$. Pour $n$ assez grand, $-\sqrt n<u<v<\sqrt n$ et le pas $2h_n$ est plus petit que $v-u$. Il y a donc au moins un centre dans $[u,v]$ et tous les indices sélectionnés sont consécutifs.

Appelons $c_n$ le premier centre retenu et $d_n$ le dernier. Le centre qui précède $c_n$ est strictement à gauche de $u$. Celui qui suit $d_n$ est strictement à droite de $v$. Ainsi $0\le c_n-u<2h_n$ et $0\le v-d_n<2h_n$.

La réunion des cellules est $[a_n,b_n[$, avec $a_n=c_n-h_n$ et $b_n=d_n+h_n$. L’écart de chaque borne à sa limite est au plus $h_n$, donc $a_n\to u$ et $b_n\to v$.

Par Q29 et Q30, la probabilité cherchée est l’intégrale de $B_n$ entre $a_n$ et $b_n$. L’intégrande converge uniformément vers $\varphi$ par Q27. Toutes les hypothèses de Q28 sont réunies, d’où
$$\boxed{\lim_{n\to\infty}\mathbb P(u\le W_n\le v)=\int_u^v\varphi(t)\,dt.}$$

**Sur une demi-droite.** Chaque pas est centré et de variance $1$. Les pas étant indépendants, $S_n$ est de variance $n$ et $W_n$ est centrée de variance $1$. Pour tout $v>\max(u,0)$, l’inégalité de Bienaymé-Tchebychev donne $\mathbb P(W_n>v)\le 1/v^2$, uniformément en $n$. On a par conséquent
$$0\le\mathbb P(W_n\ge u)-\mathbb P(u\le W_n\le v)\le \frac{1}{v^2}.$$
Pour tout $\eta>0$, choisissons $v>\max(u,0)$ tel que $v^{-2}+\int_v^\infty\varphi(t)\,dt<\eta/2$. À $v$ fixé, la première limite de Q31 rend l’écart entre $\mathbb P(u\le W_n\le v)$ et $\int_u^v\varphi(t)\,dt$ inférieur à $\eta/2$ pour $n$ assez grand.

L’écart entre $\mathbb P(W_n\ge u)$ et $1-\Phi(u)$ est donc inférieur à $\eta$, en ajoutant l’erreur de troncature sur la probabilité et sur l’intégrale. Ainsi
$$\boxed{\lim_{n\to\infty}\mathbb P(W_n\ge u)=1-\Phi(u).}$$

> [!PIEGE]
> La convergence uniforme sur $\mathbb R$ ne suffit pas à faire converger les intégrales sur un intervalle de longueur infinie. Le contrôle de la probabilité au-delà de $v$ est ici une étape distincte.

**III.B — Critère de tension**

On fixe $\varepsilon\in]0,1[$. Il faut distinguer le seuil normalisé $x$, le rang $n_x$ à partir duquel la queue de la marche est petite, et l’instant $p$ où l’on observe une somme partielle.

### Q32
> [!INDICATION]
> À $x$ fixé, exploiter la symétrie des deux queues et utiliser Q31. Ensuite seulement, étudier la limite obtenue lorsque $x$ grandit.

> [!INDICATION]
> Se réserver une marge dans le choix de $x_0$ pour pouvoir ensuite passer de la limite en $n$ à une inégalité à partir d’un certain rang.

#### Solution

La famille $(-X_1,\ldots,-X_n)$ a même loi que $(X_1,\ldots,X_n)$ par indépendance et symétrie des pas. En particulier, $W_n$ et $-W_n$ ont même loi. Pour $x>0$, l’événement $\{|W_n|\ge x\}$ se décompose en deux queues disjointes de même probabilité. Par la seconde limite de Q31,
$$\lim_{n\to\infty}x^2\mathbb P(|W_n|\ge x)=2x^2(1-\Phi(x)).$$
La borne de Q10 donne $2x^2(1-\Phi(x))\le 2x\varphi(x)$. Le membre de droite tend vers $0$ à l’infini. On peut donc choisir $x_0\ge 1$ tel que, **pour tout** $x\ge x_0$, la limite obtenue soit au plus $\varepsilon/2$.

Fixons maintenant un tel $x$. Il existe $n_x$ à partir duquel l’écart à la limite est au plus $\varepsilon/2$. En revenant à $S_n$, on obtient
$$\boxed{\forall n\ge n_x,\qquad x^2\mathbb P(|S_n|\ge x\sqrt n)\le\varepsilon.}$$

> [!PIEGE]
> Le choix de $x_0$ vaut pour tous les seuils suivants. En revanche, la convergence invoquée en Q31 est utilisée à $x$ fixé : le rang $n_x$ peut dépendre de $x$.

### Q33
> [!INDICATION]
> Appliquer l’inégalité maximale de la partie I avec un seul seuil, commun à tous les instants. Quelles probabilités individuelles reste-t-il à majorer ?

> [!INDICATION]
> Séparer les indices $p$ pour lesquels Q32 est disponible des indices antérieurs. Pour ces derniers, exploiter la taille de $p/n$.

#### Solution

Fixons $x\ge x_0$ et $n\ge N$ comme dans l’énoncé. Q17, appliquée aux variables indépendantes $X_i$ avec le paramètre $x\sqrt n$, ramène le problème au contrôle de $\mathbb P(|S_p|\ge x\sqrt n)$ pour chaque $1\le p\le n$.

**Si $p\ge n_x$**, on dispose de Q32 au rang $p$. Comme $x\sqrt n\ge x\sqrt p$, l’événement au seuil $x\sqrt n$ est le plus petit. Ainsi
$$x^2\mathbb P(|S_p|\ge x\sqrt n)\le x^2\mathbb P(|S_p|\ge x\sqrt p)\le\varepsilon.$$

**Si $p<n_x$**, Q32 ne s’applique pas au rang $p$. En revanche, la marche est centrée et $\mathbb E(S_p^2)=p$. Par Bienaymé-Tchebychev,
$$x^2\mathbb P(|S_p|\ge x\sqrt n)\le\frac{p}{n}.$$
C’est ici qu’intervient l’hypothèse sur $N$ : comme $n\ge n_x/\varepsilon$, le quotient $p/n$ est au plus $\varepsilon$.

Le contrôle vaut pour **tous** les indices ; il reste donc vrai pour le maximum des probabilités individuelles. L’inégalité maximale donne finalement
$$\boxed{x^2\mathbb P\!\left(\max_{1\le p\le n}|S_p|\ge 3x\sqrt n\right)\le 3\varepsilon.}$$

## Bilan

- **Calculer une intégrale par identification de limites.** La récurrence sur $K_n$ et la convergence dominée ne font pas double emploi : l’une calcule une constante, l’autre identifie l’intégrale dont c’est la valeur.
- **Rendre une approximation uniforme.** Le point décisif de Stirling est la minoration simultanée de $k$ et $n-k$. Après le calcul aux centres, deux arguments restent nécessaires : contrôler la variation de $\varphi$ sur une cellule, puis les queues hors d’un segment.
- **Passer du local au cumul.** Une masse discrète est une aire de cellule. Sur un intervalle borné, les cellules extrêmes déplacent les bornes d’au plus une demi-largeur ; sur une demi-droite, il faut en plus contrôler la masse lointaine.
- **Distinguer deux maximums.** La probabilité d’un maximum concerne une trajectoire entière. L’argument de premier franchissement la ramène à un maximum de probabilités à temps fixés, que l’on peut majorer séparément selon la taille de l’indice.

Pour retravailler les étapes les plus transposables, refaire Q8 en explicitant le dominant, Q20 en traitant un point de saut, Q24 en suivant les restes après multiplication par les exposants, et Q33 en retrouvant le rôle exact de $N$.
