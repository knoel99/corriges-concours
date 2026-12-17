# Centrale-Supélec PC — Maths 2 2018 · Corrigé guidé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | GPT-6.2 Astra | max · vitesse non renseignée | non renseignée | — |

## Présentation du sujet

Comment une somme de série peut-elle décrire la fréquence des couples d’entiers premiers entre eux ? Le sujet construit la réponse en trois parties.

- **I, Q1 à Q9.** On fixe les propriétés de la fonction zêta réelle. Une comparaison entre une somme et deux intégrales suffit à déterminer les deux asymptotes.
- **II, Q10 à Q23.** On étudie une série de différences de fractions. Deux opérations jouent des rôles distincts : décaler les indices pour trouver des équivalents ; dériver pour faire apparaître les valeurs de zêta aux entiers.
- **III, Q24 à Q35.** Une loi sur $\mathbb N^*$ donne une expression simple à la probabilité d’être multiple de $a$. On exploite cette propriété d’abord pour les nombres premiers, puis pour un PGCD.

**Organisation possible des 4 heures.** Compter 35 minutes pour I, 1 h 45 pour II, 1 h 25 pour III et 15 minutes de relecture. Les calculatrices sont autorisées, mais les résultats demandés sont essentiellement littéraux. Les premières questions de I et de III, les télescopages de Q12 et Q14 et le dénombrement de Q32 sont abordables indépendamment des points les plus délicats. En cas de blocage à Q19, reprendre à Q20 ; en cas de blocage à Q31, reprendre à Q32.

## Partie I — Fonction zêta

Il faut distinguer deux variables : $n$ est l’indice de sommation et $x$ le paramètre de la série. La convergence à $x$ fixé définit la fonction ; pour transmettre la continuité des termes à la somme, il faudra aussi contrôler les variations de $x$.

### Q1
> [!INDICATION]
> Fixer le réel $x$ et reconnaître une famille de séries numériques du cours.

#### Solution

À $x$ fixé, la série est une série de Riemann. Elle converge pour $x>1$. Pour $x\le1$, ses termes sont au moins égaux à ceux de la série harmonique divergente. Le domaine réel demandé est donc

$$\boxed{\mathcal D_\zeta=]1,+\infty[}$$

### Q2
> [!INDICATION]
> Autour d’un point du domaine, choisir un minorant $a$ de l’exposant qui reste strictement supérieur à 1.

#### Solution

Fixons $x_0>1$ et choisissons $a$ tel que $1<a<x_0$. Pour $x\in[a,+\infty[$, tous les termes vérifient

$$|n^{-x}|\le n^{-a}.$$

Le majorant ne dépend plus de $x$ et sa série converge. Il y a donc convergence normale, en particulier uniforme, sur $[a,+\infty[$. Chaque fonction $x\mapsto e^{-x\ln n}$ est continue. Le théorème de continuité de la somme s’applique en $x_0$, ce qui prouve **la continuité de $\zeta$ sur tout son domaine**.

> [!METHODE]
> Pour prouver une propriété locale, on peut choisir l’ensemble de convergence uniforme après avoir fixé le point étudié. Ici, prendre le supremum sur tout $]1,+\infty[$ donnerait pour majorant $1/n$, dont la série diverge.

### Q3
> [!INDICATION]
> Comparer en deux points les termes de même indice. Pour la stricte monotonie, garder la contribution d’un indice bien choisi.

#### Solution

Soient $1<x<y$. Pour $n\ge2$, on a $n^{-x}>n^{-y}$ ; le terme d’indice 1 est constant. Les séries convergeant, on peut les soustraire terme à terme. En ne conservant que la différence d’indice 2, on obtient

$$\zeta(x)-\zeta(y)\ge 2^{-x}-2^{-y}>0.$$

**La fonction $\zeta$ est strictement décroissante sur $]1,+\infty[$.**

### Q4
> [!INDICATION]
> Quel théorème donne l’existence d’une limite sans qu’il soit nécessaire de la calculer ?

#### Solution

Isolons le terme d’indice 1 : la somme vaut 1 plus une somme de termes positifs. La décroissance de Q3 et ce minorant montrent que **la limite en $+\infty$ existe et est finie**. Par exemple, à partir de $x=2$, les valeurs sont toutes comprises entre 1 et $\zeta(2)$.

### Q5
> [!INDICATION]
> Dessiner mentalement le rectangle de hauteur $n^{-x}$ sur chacun des deux intervalles de longueur 1 adjacents à $n$.

#### Solution

Pour $x>1$, la fonction $t\mapsto t^{-x}$ décroît. À droite de $n$, sa valeur est inférieure ou égale à la hauteur du rectangle ; à gauche de $n$, elle lui est supérieure ou égale. En intégrant chacune de ces comparaisons sur un intervalle de longueur 1, on obtient, pour $n\ge2$,

$$\boxed{\int_n^{n+1}t^{-x}\,\mathrm dt\le n^{-x}\le\int_{n-1}^n t^{-x}\,\mathrm dt}$$

### Q6
> [!INDICATION]
> Commencer la sommation à $n=2$. De part et d’autre, regarder de quel point part le premier intervalle d’intégration.

> [!INDICATION]
> Ne passer à la limite qu’après avoir regroupé les intégrales voisines.

#### Solution

Pour une somme arrêtée à $N$, la relation de Chasles donne

$$\int_2^{N+1}t^{-x}\,\mathrm dt\le\sum_{n=2}^N n^{-x}\le\int_1^N t^{-x}\,\mathrm dt.$$

Les trois quantités ont une limite finie car $x>1$. L’intégrale sur $[b,+\infty[$ vaut $b^{1-x}/(x-1)$ : la borne de départ $b=2$ à gauche explique le facteur $2^{1-x}$. La somme centrale tend vers $\zeta(x)-1$. En rétablissant le terme manquant,

$$\boxed{1+\frac{1}{(x-1)2^{x-1}}\le\zeta(x)\le1+\frac1{x-1}}$$

### Q7
> [!INDICATION]
> Pour établir une divergence vers $+\infty$, lequel des deux côtés de l’encadrement faut-il utiliser ?

#### Solution

Quand $x$ tend vers 1 par valeurs supérieures, $2^{x-1}$ tend vers 1 et $x-1$ reste positif. Le minorant de Q6 tend donc vers $+\infty$ :

$$\boxed{\lim_{x\to1^+}\zeta(x)=+\infty}$$

L’encadrement précise même la vitesse de divergence : en le multipliant par $x-1$, les deux bornes tendent vers 1. Ainsi, $\zeta(x)\sim1/(x-1)$ en $1^+$.

### Q8
> [!INDICATION]
> Estimer non plus $\zeta(x)$, mais la contribution de tous les indices autres que 1.

#### Solution

Le terme d’indice 1 vaut toujours 1. Les autres constituent une somme positive à laquelle Q6 donne la majoration

$$0\le \zeta(x)-1\le\frac1{x-1}.$$

Le majorant tend vers zéro. La limite cherchée est donc **1**.

> [!PIEGE]
> Que chacun des termes d’indice $n\ge2$ tende vers zéro ne suffit pas, à lui seul, pour faire tendre leur somme vers zéro. L’inégalité porte ici sur toute la somme restante.

### Q9
> [!INDICATION]
> Placer les deux droites asymptotes avant de tracer la branche. De quel côté de chacune d’elles doit-on rester ?

#### Solution

La courbe n’existe qu’à droite de la droite $x=1$. Elle part vers $+\infty$ lorsque l’on s’approche de cette droite, puis descend continûment et strictement vers la hauteur 1 :

| Abscisse | $1^+$ | $1<x<+\infty$ | $+\infty$ |
|---|---:|:---:|---:|
| Ordonnée $\zeta(x)$ | $+\infty$ | $\searrow$ | $1$ |

On trace donc **une asymptote verticale $x=1$ et une asymptote horizontale $y=1$**. La branche reste au-dessus de $y=1$, sans la couper. Pour préciser sa courbure, chaque $x\mapsto n^{-x}$ est convexe, puisque sa dérivée seconde vaut $(\ln n)^2n^{-x}$. On peut isoler le terme strictement convexe $2^{-x}$ : la somme des autres est convexe par passage à la limite dans l’inégalité de convexité. La courbe obtenue est donc strictement convexe.

## Partie II — Étude d’une fonction définie par une somme

La série définit $f$ grâce à une compensation entre $1/(n+x)$ et $1/n$. On conservera cette compensation pour étudier la convergence, puis on isolera certains termes lorsque l’on s’intéressera aux singularités.

### II.A – Ensemble de définition et variations

### Q10
> [!INDICATION]
> Séparer deux questions : chaque terme a-t-il un sens ? Une fois les termes définis, quelle est leur taille pour $n$ grand ?

#### Solution

Un dénominateur s’annule si et seulement si $x$ est l’opposé d’un entier strictement positif. En dehors de ces valeurs, réduisons au même dénominateur :

$$u_n(x)=\frac1{n+x}-\frac1n=-\frac{x}{n(n+x)}.$$

Puisque $x$ est fixé, le dénominateur est équivalent à $n^2$. Le terme est donc en $O(n^{-2})$, y compris pour $x=0$ où il est nul. La convergence absolue donne

$$\boxed{\mathcal D_f=\mathbb R\setminus\{-1,-2,-3,\ldots\}}$$

### Q11
> [!INDICATION]
> Sur un segment du domaine, $|x|$ est borné. Chercher à partir de quel rang $|n+x|$ est au moins de l’ordre de $n$, uniformément en $x$.

> [!INDICATION]
> Pour les variations, comparer les termes entre deux abscisses sans franchir de valeur interdite.

#### Solution

Soit $K$ un segment inclus dans $\mathcal D_f$. Posons $M=\max_{x\in K}|x|$. Dès que $n>2M$, on a $|n+x|\ge n-M\ge n/2$. La formule de Q10 donne alors

$$\sup_{x\in K}|u_n(x)|\le\frac{2M}{n^2}.$$

Les premiers termes sont continus sur $K$, et la queue de la série converge normalement. La somme est continue sur tout tel segment, donc **sur $\mathcal D_f$**.

Si $a<b$ appartiennent à une même composante du domaine, $n+a$ et $n+b$ ont le même signe. Ainsi,

$$u_n(a)-u_n(b)=\frac{b-a}{(n+a)(n+b)}>0.$$

La somme de ces différences est strictement positive. **$f$ décroît strictement sur chacun des intervalles $]-k-1,-k[$, pour $k\ge1$, et sur $]-1,+\infty[$.**

> [!PIEGE]
> Le signe du produit $(n+a)(n+b)$ n’est pas garanti si un pôle se trouve entre $a$ et $b$. Le résultat de variation porte sur chaque intervalle du domaine.

### II.B – Équivalents

### Q12
> [!INDICATION]
> Écrire les deux listes de dénominateurs dans la somme arrêtée à $N$. Quels termes ne se compensent pas ?

#### Solution

Posons $H_k=\sum_{j=1}^k1/j$. Dans la première somme, les indices des dénominateurs vont de $k+1$ à $N+k$ ; dans la seconde, de 1 à $N$. La différence vaut

$$
\begin{aligned}
\sum_{n=1}^N u_n(k)
&=H_{N+k}-H_N-H_k\\
&=\sum_{j=1}^k\frac1{N+j}-H_k.
\end{aligned}
$$

À $k$ fixé, la somme des $k$ termes terminaux tend vers zéro. Par conséquent, **$f(k)=-H_k$**.

> [!METHODE]
> Un décalage d’indice s’effectue sans difficulté sur une somme finie. Il ne serait pas licite de partir d’une différence de deux sommes harmoniques infinies, qui divergent séparément.

### Q13
> [!INDICATION]
> Comparer un réel à ses deux entiers voisins, puis utiliser la monotonie établie en Q11.

> [!INDICATION]
> Pour estimer les sommes harmoniques, comparer leur terme général avec l’intégrale d’une fonction décroissante.

#### Solution

La comparaison des rectangles sous la courbe $t\mapsto1/t$ donne

$$\ln(m+1)\le H_m\le 1+\ln m.$$

Il en résulte $H_m\sim\ln m$ lorsque $m\to\infty$. Prenons maintenant $m=\lfloor x\rfloor$ pour $x\ge1$. Puisque $f$ décroît, $f(m+1)\le f(x)\le f(m)$. Avec Q12, cela devient

$$H_m\le -f(x)\le H_{m+1}.$$

Comme $m\le x<m+1$, les logarithmes de $m$ et de $m+1$ sont tous deux équivalents à $\ln x$. On conclut par encadrement :

$$\boxed{f(x)\underset{x\to+\infty}{\sim}-\ln x}$$

### Q14
> [!INDICATION]
> Si $x+k$ était un entier strictement négatif, que serait $x$ ?

> [!INDICATION]
> Soustraire les deux sommes partielles au même rang : les termes $-1/n$ disparaissent avant le décalage.

#### Solution

L’égalité $x+k=-j$, où $j$ serait un entier au moins égal à 1, entraînerait $x=-(j+k)\notin\mathcal D_f$. **Le domaine est donc stable par translation de $+k$.**

Dans la différence des sommes partielles, il ne reste que les fractions de dénominateurs $n+x+k$ et $n+x$. Les $k$ premiers termes de la seconde liste portent un signe moins :

$$\sum_{n=1}^N\bigl(u_n(x+k)-u_n(x)\bigr)=\sum_{j=1}^k\frac1{N+x+j}-\sum_{j=1}^k\frac1{x+j}.$$

Les termes de la première somme tendent vers zéro et leur nombre est fixé. Ainsi,

$$\boxed{f(x+k)-f(x)=-\sum_{j=1}^k\frac1{x+j}}$$

Le cas $x=0$, pour lequel $f(0)=0$, redonne bien le signe trouvé en Q12.

### Q15
> [!INDICATION]
> Lorsque $x$ se rapproche de $-k$, le point $x+k$ se rapproche d’un point de continuité de $f$. Isoler la seule fraction non bornée dans la relation de translation.

#### Solution

Résolvons la relation de Q14 en $f(x)$ :

$$f(x)-\frac1{x+k}=f(x+k)+\sum_{j=1}^{k-1}\frac1{x+j}.$$

À droite, $f(x+k)$ tend vers $f(0)=0$ ; la somme finie a une limite, et elle est vide pour $k=1$. La différence écrite à gauche reste donc bornée. En la multipliant par $x+k$, on trouve $(x+k)f(x)\to1$. Ainsi,

$$\boxed{f(x)\underset{x\to-k}{\sim}\frac1{x+k}}$$

Le signe de $x+k$ donne les limites : **$+\infty$ à droite, $-\infty$ à gauche**. Cette différence confirme qu’on ne peut pas prolonger la décroissance d’un intervalle au suivant.

### II.C – Série entière

### Q16
> [!INDICATION]
> Examiner les valeurs absolues des coefficients à l’aide de la partie I. Aux bornes, tester le terme général avant tout critère de série alternée.

#### Solution

Pour $k\ge1$, on a $\zeta(k+1)\le\zeta(2)$, et Q8 donne $\zeta(k+1)\to1$. Si $|x|<1$, les termes sont majorés en valeur absolue par ceux de la série géométrique $\sum_{k\ge1}\zeta(2)|x|^k$. Si $|x|>1$, leurs valeurs absolues tendent vers l’infini. On en déduit **$R=1$**.

Pour $x=1$ comme pour $x=-1$, la valeur absolue du terme général tend vers 1, et non vers zéro. **La série diverge aux deux bornes.** En particulier, l’existence de $f(1)$ ne garantit pas la convergence en 1 de la série entière étudiée.

### Q17
> [!INDICATION]
> Calculer d’abord la dérivée d’ordre $k$ d’un seul terme, pour $k\ge1$.

> [!INDICATION]
> Pour passer à la somme, reprendre le segment et la minoration du dénominateur utilisés en Q11.

#### Solution

Après une dérivation, la constante $-1/n$ a disparu. Des dérivations successives donnent

$$u_n^{(k)}(x)=(-1)^k k!(n+x)^{-(k+1)}.$$

Fixons $k\ge1$ et un segment $K\subset\mathcal D_f$. Avec $M=\max_{x\in K}|x|$, le rang $n>2M$ assure

$$\sup_{x\in K}|u_n^{(k)}(x)|\le \frac{2^{k+1}k!}{n^{k+1}}.$$

L’exposant $k+1$ vaut au moins 2 : la série majorante converge. La série initiale converge déjà sur $K$ et toutes les séries de dérivées y convergent uniformément. Par applications successives du théorème de dérivation terme à terme, **$f$ est de classe $\mathcal C^\infty$ sur $\mathcal D_f$**, avec

$$\boxed{f^{(k)}(x)=(-1)^k k!\sum_{n=1}^\infty\frac1{(n+x)^{k+1}}}$$

### Q18
> [!INDICATION]
> Quel indice empêche d’obtenir immédiatement une borne uniforme lorsque $x$ approche $-1$ ? Le traiter à part.

> [!INDICATION]
> Pour les autres indices, chercher un majorant de série qui fonctionne dès le plus petit ordre de dérivation demandé.

#### Solution

Sur $]-1,1[$, les dénominateurs sont tous positifs. La valeur absolue de la dérivée divisée par $k!$ est donc exactement

$$\frac{|f^{(k)}(x)|}{k!}=\frac1{(1+x)^{k+1}}+\sum_{n=2}^\infty\frac1{(n+x)^{k+1}}.$$

Pour $n\ge2$, la base $n+x$ est supérieure à $n-1\ge1$. Une augmentation de l’exposant ne peut alors qu’abaisser l’inverse de la puissance. Comme $k+1\ge2$, la queue est majorée par $\sum_{n=2}^\infty(n-1)^{-2}$, indépendamment de $k$ et de $x$. On peut choisir **$A=\zeta(2)$**, ce qui donne

$$\boxed{|f^{(k)}(x)|\le k!\left(A+\frac1{(1+x)^{k+1}}\right)}$$

### Q19
> [!INDICATION]
> Garder séparé le terme particulier de Q18 : on connaît son développement par la série géométrique.

> [!INDICATION]
> Pour la somme restante, utiliser la borne sur les dérivées dans une formule de Taylor avec contrôle du reste.

#### Solution

Écrivons $f=h+g$, où $h(x)=(1+x)^{-1}-1$ est le terme d’indice 1. La fonction $g$ est la somme des termes d’indice $n\ge2$. D’après la preuve de Q18, **c’est $g$ qui vérifie la borne uniforme** $|g^{(k)}(t)|\le k!A$ sur tout $]-1,1[$.

Fixons $|x|<1$. Le segment entre 0 et $x$ est contenu dans cet intervalle. L’inégalité de Taylor-Lagrange donne à l’ordre $N$ :

$$\left|g(x)-\sum_{k=0}^N\frac{g^{(k)}(0)}{k!}x^k\right|\le A|x|^{N+1}.$$

Le membre de droite tend vers zéro : $g$ est la somme de sa série de Taylor en $x$. Le terme constant est nul et, pour $k\ge1$, la formule de Q17 privée du terme $n=1$ donne

$$\frac{g^{(k)}(0)}{k!}=(-1)^k\bigl(\zeta(k+1)-1\bigr).$$

Enfin, la série géométrique de raison $-x$ donne $h(x)=\sum_{k\ge1}(-1)^kx^k$. L’addition des deux développements conduit à

$$\boxed{f(x)=\sum_{k=1}^\infty(-1)^k\zeta(k+1)x^k\qquad(|x|<1)}$$

> [!PIEGE]
> Calculer tous les coefficients de Taylor ne prouve pas l’égalité entre la série et la fonction. De plus, pour $x<0$ proche de $-1$, majorer directement $(1+t)^{-(k+1)}$ par son maximum entre $x$ et 0 donne une mauvaise estimation du reste. Séparer $h$ résout ces deux difficultés.

### II.D – Intégrales

### Q20
> [!INDICATION]
> Étudier séparément 0 et 1. Au voisinage de 1, le numérateur s’annule lui aussi.

#### Solution

La fonction $t\mapsto t^x$ est dérivable en 1 avec dérivée $x$. Ainsi, $(t^x-1)/(1-t)$ tend vers $-x$ en 1 : il n’y a pas de divergence à cette borne.

Au voisinage de 0, distinguons trois cas :

- si $x>0$, l’intégrande tend vers $-1$ ;
- si $x=0$, il est nul sur $]0,1[$ ;
- si $x<0$, il est équivalent à $t^x$, positif, dont l’intégrale en 0 converge exactement pour $x>-1$.

L’ensemble des paramètres de convergence est donc **$]-1,+\infty[$**. Dans tous ces cas, la valeur absolue de l’intégrande est elle aussi intégrable.

### Q21
> [!INDICATION]
> Remplacer le noyau géométrique par une somme finie avant d’intégrer.

> [!INDICATION]
> Pour faire tendre la longueur de la somme vers l’infini, utiliser un majorant dont l’intégrabilité vient d’être établie.

#### Solution

Fixons $x>-1$. Pour $0<t<1$, posons $s_N(t)=(t^x-1)\sum_{n=0}^{N-1}t^n$. La somme géométrique partielle est positive et au plus égale à $1/(1-t)$. On a donc convergence simple vers l’intégrande de Q20 et domination par $|t^x-1|/(1-t)$, intégrable.

Par convergence dominée, la limite des intégrales de $s_N$ est l’intégrale cherchée. Or $n+x>-1$ pour $n\ge0$, donc on peut intégrer chaque puissance :

$$
\begin{aligned}
\int_0^1 s_N(t)\,\mathrm dt
&=\sum_{n=0}^{N-1}\left(\frac1{n+x+1}-\frac1{n+1}\right)\\
&=\sum_{j=1}^{N}\left(\frac1{j+x}-\frac1j\right).
\end{aligned}
$$

C’est précisément la somme partielle de $f(x)$. On a démontré

$$\boxed{f(x)=\int_0^1\frac{t^x-1}{1-t}\,\mathrm dt\qquad(x>-1)}$$

> [!PIEGE]
> Séparer d’emblée l’intégrale en une intégrale de $t^x/(1-t)$ et une intégrale de $1/(1-t)$ ferait perdre la compensation en 1. Ces deux intégrales divergent.

### Q22
> [!INDICATION]
> Quelle quantité déjà calculée en $x=0$ fait apparaître $\zeta(k+1)$ ? La calculer aussi à partir de Q21.

> [!INDICATION]
> Pour dériver sous l’intégrale en 0, il suffit de dominer les dérivées pour $x$ dans un petit segment autour de 0.

#### Solution

Q17 donne $f^{(k)}(0)=(-1)^k k!\zeta(k+1)$. Dans l’intégrale de Q21, la dérivée d’ordre $j\ge1$ de l’intégrande par rapport à $x$ est $t^x(\ln t)^j/(1-t)$. Pour $|x|\le1/2$, sa valeur absolue est majorée par

$$G_j(t)=\frac{t^{-1/2}|\ln t|^j}{1-t}.$$

Vérifions les deux bornes. En 0, les puissances du logarithme croissent moins vite que $t^{-1/4}$, donc $G_j(t)=O(t^{-3/4})$. En 1, $-\ln t\sim 1-t$, donc $G_j(t)=O((1-t)^{j-1})$. Ces deux comparaisons assurent l’intégrabilité pour chaque $j\ge1$.

On peut donc dériver successivement sous l’intégrale jusqu’à l’ordre $k$ et évaluer en 0 :

$$f^{(k)}(0)=\int_0^1\frac{(\ln t)^k}{1-t}\,\mathrm dt.$$

En identifiant les deux expressions et en absorbant le signe dans la puissance, on obtient

$$\boxed{\zeta(k+1)=\frac1{k!}\int_0^1\frac{(-\ln t)^k}{1-t}\,\mathrm dt}$$

### Q23
> [!INDICATION]
> Prendre comme nouvelle variable la quantité positive qui est élevée à la puissance $k$.

#### Solution

Posons $u=-\ln t$, soit $t=e^{-u}$. Lorsque $t$ croît de 0 à 1, $u$ décroît de $+\infty$ à 0. Le facteur différentiel devient

$$\frac{\mathrm dt}{1-t}=-\frac{\mathrm du}{e^u-1}.$$

Le signe moins disparaît en échangeant les bornes. D’après Q22,

$$\boxed{\zeta(k+1)=\frac1{k!}\int_0^\infty\frac{u^k}{e^u-1}\,\mathrm du}$$

On retrouve la convergence directement : en 0, l’intégrande est équivalent à $u^{k-1}$ ; en $+\infty$, il est équivalent à $u^ke^{-u}$.

## Partie III — Probabilités

La distinction essentielle est celle entre « être égal à $a$ » et « être multiple de $a$ ». On notera $\{a\mid X\}$ le second événement. Pour les intersections, le rappel d’arithmétique utile est que la divisibilité par plusieurs premiers distincts équivaut à la divisibilité par leur produit.

### III.A – Loi zêta

### Q24
> [!INDICATION]
> Quelles sont les deux vérifications à faire pour qu’une famille de masses soit une loi sur un ensemble dénombrable ?

#### Solution

Les masses proposées sont positives, puisque $x>1$ assure que $\zeta(x)$ est finie et positive. Leur somme est

$$\sum_{n=1}^\infty\frac1{\zeta(x)n^x}=\frac{\zeta(x)}{\zeta(x)}=1.$$

Ces masses définissent donc **une probabilité sur $\mathbb N^*$**. Pour construire une variable réalisant cette loi, il suffit de prendre comme univers $\mathbb N^*$ muni de cette probabilité et de poser $X(n)=n$.

### Q25
> [!INDICATION]
> Pondérer la masse de l’entier $n$ par la valeur prise par $X$ en cet entier.

#### Solution

$X$ est positive, donc son espérance est finie exactement lorsque sa série d’espérance converge. Le facteur $n$ transforme l’exposant du dénominateur :

$$\sum_{n\ge1}n\,\mathbb P(X=n)=\frac1{\zeta(x)}\sum_{n\ge1}\frac1{n^{x-1}}.$$

Le seuil de Riemann est $x-1>1$, soit **$x>2$**. Dans ce cas,

$$\boxed{\mathbb E(X)=\frac{\zeta(x-1)}{\zeta(x)}}$$

Pour $1<x\le2$, la série à termes positifs diverge vers $+\infty$.

### Q26
> [!INDICATION]
> Appliquer la formule de transfert à la fonction $n\mapsto n^k$ et regarder l’exposant qui reste au dénominateur.

#### Solution

La série qui détermine le moment d’ordre $k$ est

$$\sum_{n\ge1}n^k\,\mathbb P(X=n)=\frac1{\zeta(x)}\sum_{n\ge1}n^{-(x-k)}.$$

Elle converge exactement pour $x-k>1$. Par conséquent, **le moment est fini si et seulement si $x>k+1$**, et alors

$$\boxed{\mathbb E(X^k)=\frac{\zeta(x-k)}{\zeta(x)}}$$

Cela inclut $k=0$ : la condition se réduit à l’hypothèse $x>1$ et la formule redonne $\mathbb E(1)=1$.

### Q27
> [!INDICATION]
> Avant d’appliquer la formule qui relie variance et moments, vérifier le seuil d’existence du moment d’ordre 2.

#### Solution

Si $x>3$, les moments d’ordres 1 et 2 sont finis. En appliquant $\operatorname{Var}(X)=\mathbb E(X^2)-\mathbb E(X)^2$, on obtient

$$\boxed{\operatorname{Var}(X)=\frac{\zeta(x-2)}{\zeta(x)}-\left(\frac{\zeta(x-1)}{\zeta(x)}\right)^2}$$

Pour $2<x\le3$, la moyenne $\mu$ existe, mais $\mathbb E(X^2)$ est infinie. Le centrage ne rétablit pas la convergence : pour tout entier $n\ge2\mu$, on a $(n-\mu)^2\ge n^2/4$. Pour $1<x\le2$, on ne dispose même pas d’une moyenne finie pour centrer $X$. Ainsi, **$x>3$ est nécessaire et suffisant pour une variance finie**.

### Q28
> [!INDICATION]
> Énumérer sans répétition les valeurs que prend $X$ dans l’événement demandé.

#### Solution

Les multiples positifs de $a$ sont les $aj$ pour $j\ge1$. Les événements $\{X=aj\}$ sont disjoints, d’où

$$
\begin{aligned}
\mathbb P(a\mid X)
&=\sum_{j=1}^\infty\frac1{\zeta(x)(aj)^x}\\
&=\frac{a^{-x}}{\zeta(x)}\sum_{j=1}^\infty j^{-x}\\
&=\boxed{a^{-x}}.
\end{aligned}
$$

Le facteur de normalisation disparaît pour l’événement « être multiple de $a$ », alors qu’il intervient dans la masse ponctuelle $\mathbb P(X=a)$.

### III.B – Mutuelle indépendance

### Q29
> [!INDICATION]
> Écrire le test d’indépendance pour une sous-famille quelconque, et non seulement pour l’intersection des $n$ événements.

> [!INDICATION]
> Traduire l’intersection choisie en un seul événement de divisibilité.

#### Solution

Pour $I\subset\{1,\ldots,n\}$ non vide, posons $d_I=\prod_{i\in I}q_i$. Les $q_i$ étant premiers distincts, demander que chacun divise $X$ revient à demander que $d_I$ divise $X$. D’après Q28,

$$
\begin{aligned}
\mathbb P\left(\bigcap_{i\in I}\{q_i\mid X\}\right)
&=d_I^{-x}\\
&=\prod_{i\in I}q_i^{-x}\\
&=\prod_{i\in I}\mathbb P(q_i\mid X).
\end{aligned}
$$

L’égalité est valable pour **toute** sous-famille : les événements sont **mutuellement indépendants**.

### Q30
> [!INDICATION]
> Ajouter un premier à la définition de $B_n$ ajoute-t-il des issues ou une contrainte ? Déterminer ensuite quels entiers satisfont toutes les contraintes.

#### Solution

L’événement $B_n$ exige qu’aucun des $n$ premiers nombres premiers ne divise $X$. On a $B_{n+1}\subset B_n$. La valeur 1 appartient à tous les ensembles de valeurs ainsi autorisées ; toute valeur au moins égale à 2 en est exclue dès que l’on a testé l’un de ses diviseurs premiers. Donc

$$\bigcap_{n\ge1}B_n=\{X=1\}.$$

La continuité décroissante de la probabilité donne $\lim_n\mathbb P(B_n)=\mathbb P(X=1)$. Pour chaque $n$ fini, l’indépendance des complémentaires en Q29 permet le calcul

$$\mathbb P(B_n)=\prod_{k=1}^n(1-p_k^{-x}).$$

Comme la masse en 1 est $1/\zeta(x)$, on a démontré

$$\boxed{\lim_{n\to\infty}\prod_{k=1}^n(1-p_k^{-x})=\frac1{\zeta(x)}}$$

> [!METHODE]
> Pour obtenir un produit infini de probabilités, calculer d’abord un produit fini par indépendance. Justifier ensuite la limite par la monotonie des événements. Les deux étapes reposent sur des propriétés différentes.

### III.C – Deux variables indépendantes suivant une loi zêta

### Q31
> [!INDICATION]
> Considérer, pour chaque premier, l’événement défavorable où il divise simultanément les deux variables.

> [!INDICATION]
> Pour plusieurs premiers, regrouper d’un côté toutes les conditions sur $X$, de l’autre toutes les conditions sur $Y$. À quel endroit intervient leur indépendance ?

#### Solution

Écrivons $D_k=\{p_k\mid X\}\cap\{p_k\mid Y\}$. Son complémentaire exprime qu’au moins l’une des deux variables n’est pas divisible par $p_k$. Par conséquent $C_n=\bigcap_{k=1}^n D_k^c$. L’absence de tout diviseur premier commun se traduit par

$$\boxed{A=\bigcap_{n\ge1}C_n}$$

Pour un ensemble fini non vide $I$ d’indices, posons $d=\prod_{k\in I}p_k$. L’intersection des $D_k$ pour $k\in I$ demande que $d$ divise chacune des deux variables. Par indépendance de $X$ et $Y$, puis par Q28,

$$
\begin{aligned}
\mathbb P\left(\bigcap_{k\in I}D_k\right)
&=\mathbb P(d\mid X)\mathbb P(d\mid Y)\\
&=d^{-2x}\\
&=\prod_{k\in I}p_k^{-2x}.
\end{aligned}
$$

Pour un seul indice, cela donne $\mathbb P(D_k)=p_k^{-2x}$. La formule pour tout $I$ démontre donc la mutuelle indépendance requise, qui passe aux complémentaires. On peut maintenant calculer $\mathbb P(C_n)=\prod_{k=1}^n(1-p_k^{-2x})$. Comme les $C_n$ décroissent, la continuité décroissante et Q30 appliquée à $2x$ donnent

$$\boxed{\mathbb P(A)=\frac1{\zeta(2x)}}$$

Autrement dit, c’est la probabilité que $X$ et $Y$ soient premiers entre eux.

### III.D – Deux variables indépendantes suivant une loi uniforme

### Q32
> [!INDICATION]
> Traduire la divisibilité du PGCD en deux conditions. Pour une variable uniforme, il suffit alors de compter les entiers admissibles.

#### Solution

Par la propriété caractéristique du PGCD, $k\mid W_n$ signifie à la fois $k\mid U_n$ et $k\mid V_n$. Parmi les entiers de 1 à $n$, les multiples de $k$ sont les $jk$ avec $1\le j\le\lfloor n/k\rfloor$. La probabilité pour une seule variable est donc $\lfloor n/k\rfloor/n$. L’indépendance fournit le carré :

$$\boxed{\mathbb P(k\mid W_n)=\left(\frac{\lfloor n/k\rfloor}{n}\right)^2}$$

La formule couvre aussi $k>n$ : la partie entière est alors nulle.

### Q33
> [!INDICATION]
> La convergence de chacune des $m$ premières masses est admise. Pour minorer leur somme, quelle probabilité complémentaire faut-il majorer uniformément en $n$ ?

> [!INDICATION]
> Pour une valeur exacte du PGCD, utiliser comme majoration la probabilité d’un événement de divisibilité de Q32.

#### Solution

Si $W_n=k$, alors $k$ divise $W_n$. Comme $\lfloor n/k\rfloor\le n/k$, Q32 donne pour tout $n$

$$\mathbb P(W_n=k)\le\frac1{k^2}.$$

C’est l’uniformité de cette borne qui permet de contrôler la masse portée par les grands entiers :

$$
\begin{aligned}
\mathbb P(W_n>m)
&=\sum_{k>m}\mathbb P(W_n=k)\\
&\le\sum_{k=m+1}^\infty k^{-2}\\
&\le\int_m^\infty t^{-2}\,\mathrm dt\\
&=\frac1m.
\end{aligned}
$$

La somme des $m$ premières masses est donc comprise entre $1-1/m$ et 1. **Gardons $m$ fixé** et faisons tendre $n$ vers l’infini. Comme il n’y a que $m$ limites à prendre, on obtient

$$1-\frac1m\le\sum_{k=1}^m\ell_k\le1.$$

Étant donné $\varepsilon>0$, le choix $M=\lceil1/\varepsilon\rceil$ assure que $1/m\le\varepsilon$ pour tout $m\ge M$. C’est l’encadrement demandé.

> [!PIEGE]
> Des limites ponctuelles de masses peuvent perdre toute leur masse totale : si une variable vaut $n$ avec probabilité 1, sa masse en chaque entier fixé tend vers zéro. Ici, la majoration de la queue par $1/m$, indépendante de $n$, exclut ce phénomène.

### Q34
> [!INDICATION]
> Reprendre les deux conditions de Q24. L’une est immédiate par passage à la limite ; Q33 a été construite pour l’autre.

#### Solution

Chaque $\ell_k$ est limite d’une suite de probabilités, donc $\ell_k\ge0$. La somme des $m$ premières valeurs est comprise entre $1-1/m$ et 1, d’après la preuve de Q33. En faisant tendre $m$ vers l’infini, on obtient

$$\sum_{k=1}^\infty\ell_k=1.$$

On peut donc **définir la loi de $W$ par $\mathbb P(W=k)=\ell_k$** sur $\mathbb N^*$.

### Q35
> [!INDICATION]
> Utiliser le passage à la limite admis sur l’ensemble des multiples d’un entier fixé. Comparer avec une loi déjà rencontrée, plutôt que chercher directement chaque masse.

> [!INDICATION]
> Pour interpréter la masse en 1, revenir à la définition de $W_n$ et à la loi du couple $(U_n,V_n)$.

#### Solution

Fixons $a\ge1$. Le résultat admis pour toute partie de $\mathbb N^*$ s’applique à $a\mathbb N^*$. Par Q32,

$$
\begin{aligned}
\mathbb P(a\mid W)
&=\lim_{n\to\infty}\left(\frac{\lfloor n/a\rfloor}{n}\right)^2\\
&=\frac1{a^2}.
\end{aligned}
$$

En effet, la différence entre $n/a$ et sa partie entière est inférieure à 1. Or, par Q28, une variable de loi zêta de paramètre 2 a les mêmes probabilités sur tous les ensembles de multiples. Le second résultat admis permet d’identifier les lois. **Le PGCD limite $W$ suit la loi zêta de paramètre 2**, soit

$$\boxed{\mathbb P(W=k)=\ell_k=\frac1{\zeta(2)k^2}}$$

Le couple $(U_n,V_n)$ est uniforme sur le carré $\{1,\ldots,n\}^2$. Sa probabilité d’être constitué de deux entiers premiers entre eux est exactement la proportion des couples de ce carré dont le PGCD vaut 1. Sa limite est donc

$$\boxed{\lim_{n\to\infty}\mathbb P(U_n\wedge V_n=1)=\frac1{\zeta(2)}}$$

**Complément : valeur de la proportion.** L’identification précédente suffit à répondre au sujet. On peut aussi évaluer la constante avec des outils élémentaires. Posons $h(t)=t(2\pi-t)$ sur $[0,\pi]$. Deux intégrations par parties, avec $h'(\pi)=0$ et $h'(0)=2\pi$, donnent, pour $j\ge1$,

$$\int_0^\pi h(t)\cos(jt)\,\mathrm dt=-\frac{2\pi}{j^2}.$$

D’autre part, la somme géométrique des exponentielles de pas $it$ donne, en prenant les parties réelles,

$$2\sum_{j=1}^N\cos(jt)=\frac{\sin((N+1/2)t)}{\sin(t/2)}-1\qquad(0<t\le\pi).$$

Multiplions par $h(t)$ et intégrons. Le quotient $h(t)/\sin(t/2)$ se prolonge en une fonction de classe $\mathcal C^1$ en 0 ; une intégration par parties montre donc que son intégrale contre $\sin((N+1/2)t)$ est en $O(1/N)$. À la limite, on obtient $4\pi\zeta(2)=\int_0^\pi h(t)\,\mathrm dt$. Cette dernière intégrale vaut $2\pi^3/3$, d’où $\zeta(2)=\pi^2/6$. **La proportion limite est donc $6/\pi^2$, soit environ $60{,}8\,\%$.**

> [!PIEGE]
> Il ne s’agit pas d’une loi uniforme sur tous les entiers positifs : une telle loi n’existe pas. La proportion est définie en tirant dans un carré fini, puis en faisant croître sa taille.

## Bilan

- **Contrôler une somme par son reste.** En Q6, une intégrale encadre la queue d’une série de Riemann ; en Q33, le même outil empêche une perte de masse lors du passage à la limite. Dans le second cas, il est essentiel que la borne soit indépendante de $n$.
- **Choisir le terme à isoler.** En Q15, la fraction $1/(x+k)$ porte toute la singularité au voisinage de $-k$. En Q19, retirer le terme d’indice 1 rend possible un contrôle uniforme des dérivées et donc du reste de Taylor.
- **Traduire avant de calculer.** En Q29 et Q31, une intersection de conditions de divisibilité devient une condition sur un produit. En Q35, c’est la connaissance des probabilités sur les ensembles de multiples, et non un calcul direct des masses, qui identifie la loi du PGCD.

Pour s’entraîner, reprendre Q19 en justifiant l’égalité avec la série, Q31 en précisant chaque usage de l’indépendance, puis Q33 en indiquant explicitement laquelle des deux limites est prise en premier.
