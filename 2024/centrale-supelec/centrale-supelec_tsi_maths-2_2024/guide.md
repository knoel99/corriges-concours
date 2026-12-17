# Centrale-Supélec TSI — Maths 2 2024 · Corrigé guidé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | GPT-6.2 Astra | max · vitesse non renseignée | non renseignée | — |
| Révision | GPT-6.2 Sol | ultra · standard | 15/12/2026 | [voir le diff](https://github.com/knoel99/corriges-concours/commit/1999110fd87904bf38c14572c20fe281d7cfad95#diff-0c33b271d549f8f8d07a72537843d142c02970f38c5cad34262139d2943220a0) |

## Présentation du sujet

Une fonction génératrice enregistre la loi d’une variable entière : l’exposant indique la valeur prise et le coefficient indique sa probabilité. Le sujet demande de choisir comment exploiter cette écriture : lire ses coefficients, la factoriser ou la dériver.

- **Partie I, Q1 à Q14.** Après le calcul de quelques polynômes générateurs, on confronte deux descriptions de la somme des dés. Le point décisif consiste à passer d’un problème sur des probabilités inconnues à un problème de racines de polynômes.
- **Partie II, Q15 à Q26.** Il faut d’abord justifier des opérations sur les séries entières. La série exponentielle permet ensuite de traiter la loi de Poisson, la transformation de ses valeurs paires et impaires, puis sa multiplication par une variable de Bernoulli indépendante.

**Organisation possible des 4 heures :** 1 h 30 pour la partie I, 2 h 10 pour la partie II et 20 minutes de relecture. Les calculs de lois usuelles en Q1–Q5 et Q18–Q19 sont de bons points d’entrée. Réserver du temps aux justifications de Q11–Q14 et Q17. La calculatrice est autorisée, mais les vérifications les plus utiles ici sont exactes : somme des probabilités, degré d’un produit, existence d’un moment.

## Partie I — Cas d’un univers fini

**I.A – Définition et propriétés**

Dans un univers fini, on peut regrouper les termes d’une espérance sans condition de convergence. On distingue le polynôme $G_X$ de sa valeur réelle $G_X(t)$ en un point fixé.

### Q1
> [!INDICATION]
> Fixer $t$ et regrouper les issues donnant la même valeur de $X$. Que vaut $t^X$ sur chacun des groupes ?

#### Solution
En sommant d’abord sur les issues élémentaires, on écrit
$$G_X(t)=\sum_{\omega\in\Omega}P(\{\omega\})t^{X(\omega)}$$
Dans le groupe défini par $X(\omega)=x_k$, le facteur $t^{x_k}$ est commun et la somme des probabilités des issues vaut $P(X=x_k)$. Les groupes recouvrent tout l’univers et sont disjoints, donc
$$\boxed{G_X(t)=\sum_{k=1}^{n}P(X=x_k)t^{x_k}}$$
On convient que $t^0=1$, même en $t=0$. Les exposants sont des entiers naturels et le nombre de termes est fini : $G_X$ est bien une fonction polynomiale.

> [!METHODE]
> Le coefficient de $t^j$ est précisément la masse en $j$. En particulier, le terme constant d’une fonction génératrice est la probabilité que la variable vaille zéro.

### Q2
> [!INDICATION]
> Que devient le poids attribué à chaque événement de la partition lorsque l’on évalue le polynôme au point demandé ?

#### Solution
En remplaçant $t$ par $1$, chaque puissance de $t$ vaut $1$. La valeur du polynôme est donc la somme des masses de la loi de $X$ :
$$\boxed{G_X(1)=1}$$
Cela fournit un contrôle immédiat pour les trois calculs suivants.

### Q3
> [!INDICATION]
> Écrire séparément la contribution de l’échec et celle du succès.

#### Solution
Pour une variable de Bernoulli, l’échec a pour valeur zéro : sa probabilité $1-p$ donne le terme constant. Le succès a pour valeur un : sa probabilité $p$ donne le coefficient de $t$. Ainsi,
$$\boxed{G_X(t)=1-p+pt}$$
C’est un polynôme du premier degré, qui ne se décompose pas davantage en facteurs non constants.

### Q4
> [!INDICATION]
> Quelle somme de puissances obtient-on lorsque toutes les masses sont identiques ? Tenir compte du premier exposant.

> [!INDICATION]
> Pour une factorisation en polynômes réels irréductibles, partir des racines de $T^n-1$ et regrouper les racines non réelles conjuguées.

#### Solution
La somme commence à la puissance un, et non à la puissance zéro :
$$G_X(t)=\frac{t}{n}(1+t+\cdots+t^{n-1})$$
La forme géométrique, pour $t\ne1$, est donc
$$G_X(t)=\frac{t}{n}\frac{t^n-1}{t-1}$$
Au point $1$, la somme initiale donne $G_X(1)=1$.

Pour obtenir la factorisation réelle complète, on retire la racine $1$ de $T^n-1$. Si $n$ est pair, il reste la racine réelle $-1$, qui fournit un facteur $t+1$. Chaque paire de racines restantes, d’arguments opposés $\theta$ et $-\theta$, fournit le facteur
$$(t-e^{i\theta})(t-e^{-i\theta})=t^2-2t\cos\theta+1$$
En prenant un angle par paire, et en notant $\varepsilon_n$ l’entier égal à $1$ pour $n$ pair et à $0$ pour $n$ impair, on obtient
$$\boxed{G_X(t)=\frac{t}{n}(t+1)^{\varepsilon_n}\prod_{j=1}^{\lfloor(n-1)/2\rfloor}\left(t^2-2t\cos(2\pi j/n)+1\right)}$$
Cette formule est polynomiale et vaut aussi en $1$. Pour $n=1$, le produit est vide et on retrouve $G_X(t)=t$.

> [!PIEGE]
> Le dénominateur $t-1$ est introduit par la formule géométrique. Il n’indique pas une valeur interdite pour la fonction génératrice elle-même.

### Q5
> [!INDICATION]
> Partir de la probabilité de $k$ succès pour un nombre fixé d’essais. Regrouper la puissance de $t$ avec celle du paramètre de succès.

#### Solution
Une loi binomiale nécessite deux paramètres. Appelons $m$ le nombre d’essais et $p$ la probabilité de succès à chaque essai. Pour $k\in\{0,\ldots,m\}$, la probabilité de $k$ succès vaut
$$P(X=k)=\binom{m}{k}p^k(1-p)^{m-k}$$
La multiplication par $t^k$ remplace $p^k$ par $(pt)^k$. On reconnaît alors le développement du binôme :
$$\begin{aligned}
G_X(t)&=\sum_{k=0}^{m}\binom{m}{k}(pt)^k(1-p)^{m-k}\\
&=(1-p+pt)^m
\end{aligned}$$
L’exposant est **le nombre d’essais**. Il vaut $n$ pour la loi notée $\mathcal B(n,p)$ ; en revanche, si $n$ compte les valeurs de masse non nulle, il y a $m+1$ telles valeurs et l’exposant vaut $n-1$.

### Q6
> [!INDICATION]
> Sur un événement où les valeurs des deux variables sont fixées, séparer la puissance associée à leur somme. À quel endroit l’indépendance permet-elle ensuite de factoriser ?

#### Solution
Notons $A=X(\Omega)$ et $B=Y(\Omega)$. Les événements définis par un couple de valeurs donnent une somme double. L’indépendance permet de remplacer chaque probabilité conjointe par le produit des masses :
$$\begin{aligned}
G_{X+Y}(t)&=\sum_{i\in A}\sum_{j\in B}t^{i+j}P(X=i,Y=j)\\
&=\sum_{i\in A}\sum_{j\in B}\bigl(t^iP(X=i)\bigr)\bigl(t^jP(Y=j)\bigr)\\
&=\left(\sum_{i\in A}t^iP(X=i)\right)\left(\sum_{j\in B}t^jP(Y=j)\right)
\end{aligned}$$
Les facteurs sont les deux fonctions génératrices évaluées en $t$. Ainsi,
$$\boxed{G_{X+Y}=G_XG_Y}$$

> [!METHODE]
> On retrouve Q5 sans développer un seul coefficient : le nombre de succès est une somme de $m$ variables de Bernoulli indépendantes. Leur polynôme de degré un intervient donc $m$ fois en facteur.

**I.B – Une application**

Pour chercher si un choix des probabilités des faces est possible, on n’a pas besoin de les déterminer une à une. On va écrire la même fonction génératrice d’abord à partir de la loi souhaitée pour la somme, puis à partir des deux dés.

### Q7
> [!INDICATION]
> Quelle information faut-il conserver dans une issue pour pouvoir y lire séparément le résultat du premier et celui du second dé ?

#### Solution
Une issue doit distinguer, par exemple, « premier dé : 1, second dé : 6 » de « premier dé : 6, second dé : 1 ». On choisit donc un univers de couples ordonnés :
$$\boxed{\Omega=\{1,\ldots,6\}\times\{1,\ldots,6\}}$$
Les variables $X$ et $Y$ en lisent respectivement la première et la seconde coordonnée. Le choix de ces 36 issues ne fixe pas leurs probabilités.

### Q8
> [!INDICATION]
> Après avoir borné la somme, donner une manière de réaliser chaque entier entre les bornes.

#### Solution
La plus petite somme est $2$ et la plus grande est $12$. Pour une somme $s$ entre $2$ et $7$, on fixe le premier dé à $1$ et l’autre à $s-1$. Pour une somme $s$ entre $8$ et $12$, on fixe le premier dé à $6$ et l’autre à $s-6$. Les faces ainsi prescrites sont bien disponibles. Il n’y a donc aucun entier manquant :
$$\boxed{Z(\Omega)=\{2,\ldots,12\}}$$

### Q9
> [!INDICATION]
> Utiliser seulement l’hypothèse sur la loi de la somme. Décaler les exposants de façon à faire apparaître un terme constant dans le facteur restant.

#### Solution
Il y a onze entiers de $2$ à $12$, bornes comprises. Si la loi de $Z$ est uniforme, les onze coefficients correspondants de $G_Z$ sont identiques et valent $1/11$. On a donc
$$\begin{aligned}
G_Z(t)&=\frac{1}{11}\sum_{s=2}^{12}t^s\\
&=t^2\left(\frac{1}{11}\sum_{k=0}^{10}t^k\right)
\end{aligned}$$
Le polynôme cherché est
$$\boxed{P(t)=\frac{1}{11}\sum_{k=0}^{10}t^k}$$
Son coefficient de degré dix n’étant pas nul, son degré est exactement dix.

> [!PIEGE]
> L’uniformité utilisée ici est une hypothèse sur les **sommes**, pas sur les couples de faces. Compter les couples comme s’ils étaient équiprobables reviendrait à étudier des dés équilibrés.

### Q10
> [!INDICATION]
> Repartir cette fois des probabilités des faces de chaque dé. Quelle propriété de I.A exploite l’indépendance ?

#### Solution
Puisque la première face est numérotée $1$, les polynômes générateurs des deux dés n’ont pas de terme constant. On peut écrire $G_X(t)=tQ(t)$ et $G_Y(t)=tR(t)$, où
$$\begin{aligned}
Q(t)&=\alpha_1+\alpha_2t+\cdots+\alpha_6t^5\\
R(t)&=\beta_1+\beta_2t+\cdots+\beta_6t^5
\end{aligned}$$
À ce stade, la construction montre que les degrés sont **au plus** égaux à cinq. La formule de Q6 donne alors
$$\boxed{G_Z(t)=t^2Q(t)R(t)}$$

### Q11
> [!INDICATION]
> Comparer les deux écritures comme des identités de polynômes. Quelle contrainte le degré du produit impose-t-il aux deux degrés majorés en Q10 ?

#### Solution
Q9 et Q10 donnent $T^2P=T^2QR$ dans $\mathbb R[T]$. On peut simplifier par le polynôme non nul $T^2$, d’où
$$\boxed{P=QR}$$
Aucun des facteurs n’est nul. Le degré de leur produit est la somme de leurs degrés, donc
$$\deg Q+\deg R=10$$
Si l’un avait un degré strictement inférieur à cinq, l’autre devrait dépasser cinq, ce qui contredirait Q10. **Les deux degrés valent donc cinq.** On peut le contrôler sur la somme maximale : seul le couple $(6,6)$ donne $12$, si bien que $\alpha_6\beta_6=1/11$.

### Q12
> [!INDICATION]
> Utiliser l’identité de la somme géométrique en traitant séparément la valeur pour laquelle le quotient n’est pas défini.

> [!INDICATION]
> Une fois les solutions complexes décrites, examiner les solutions de l’équation de puissance sur l’axe réel.

#### Solution
Pour $z=1$, la somme des onze termes est non nulle. Pour tout autre $z$, on dispose de l’équivalence
$$\sum_{k=0}^{10}z^k=0\quad\Longleftrightarrow\quad z^{11}=1$$
Les racines onzièmes de l’unité ont pour arguments $2\pi j/11$, avec $j$ allant de $0$ à $10$. On doit ôter celle qui correspond à $j=0$. Ainsi, l’ensemble cherché est
$$\boxed{\left\{e^{2\pi i j/11}:j\in\{1,\ldots,10\}\right\}}$$
Si $z$ est réel, la stricte croissance de $x\mapsto x^{11}$ impose que la seule racine onzième de $1$ soit $1$ elle-même. C’est précisément la valeur exclue : **aucune solution n’est réelle**.

### Q13
> [!INDICATION]
> Étudier le signe du terme dominant de chaque polynôme aux deux extrémités de l’axe réel. Quel théorème permet ensuite de conclure ?

#### Solution
Le coefficient dominant de $Q$ est $\alpha_6$, strictement positif puisque c’est une probabilité non nulle par Q11. Le terme $\alpha_6t^5$ entraîne que $Q(t)$ tend vers $-\infty$ à gauche et vers $+\infty$ à droite. On peut choisir deux réels où $Q$ a des signes contraires. Comme $Q$ est continu, le théorème des valeurs intermédiaires donne une racine réelle entre ces deux réels. Le même argument s’applique à $R$, de coefficient dominant $\beta_6>0$. **Chacun des deux facteurs admet donc une racine réelle.**

### Q14
> [!INDICATION]
> Évaluer l’identité de Q11 en une racine de l’un des facteurs et confronter le résultat à Q12.

#### Solution
Soit $r$ une racine réelle de $Q$. L’égalité $P=QR$ impose $P(r)=0$. Pourtant, à la constante non nulle $1/11$ près, $P$ est le polynôme étudié en Q12 : il ne peut s’annuler en aucun réel. L’hypothèse d’uniformité conduit donc à une contradiction.

**Il n’existe pas de lois pour deux dés à six faces indépendants qui rendent leur somme uniforme sur $\{2,\ldots,12\}$.** Le rôle de l’indépendance est précis : c’est elle qui imposait la factorisation de Q10.

## Partie II — Cas d’un univers infini

**II.A – Définition et propriétés**

Le polynôme est remplacé par une série entière. Il faut désormais distinguer deux opérations : sommer la série au point voulu et y dériver sa somme. Elles ne se justifient pas par le même argument.

### Q15
> [!INDICATION]
> Pour $|t|\le1$, chercher une série majorante qui utilise la normalisation de la loi de $X$.

#### Solution
Écrivons $p_k=P(X=k)$. La famille des événements $\{X=k\}$ est une partition dénombrable, donc la série de terme général $p_k$ a pour somme $1$. Lorsque $|t|\le1$, on a
$$|p_kt^k|\le p_k$$
La comparaison prouve la convergence absolue de la série génératrice pour tous ces $t$. En particulier, son intervalle de convergence contient $]-1,1[$, donc
$$\boxed{R\ge1}$$

> [!PIEGE]
> La série converge même aux deux points $-1$ et $1$, mais cela ne suffit pas pour affirmer que son rayon est **strictement** supérieur à $1$.

### Q16
> [!INDICATION]
> Quel théorème propre aux séries entières permet de dériver leur somme ? Préciser le domaine sur lequel il s’applique.

#### Solution
À l’intérieur de l’intervalle de convergence d’une série entière, la somme est dérivable et sa dérivée est la somme de la série dérivée terme à terme. Comme cette nouvelle série a encore pour rayon $R$, on peut recommencer à tout ordre. Pour $|t|<R$ et $m\ge1$ entier, cela donne
$$G_X^{(m)}(t)=\sum_{k=m}^{\infty}k(k-1)\cdots(k-m+1)p_kt^{k-m}$$
Il en résulte que **$G_X$ est de classe $\mathcal C^\infty$ sur $]-R,R[$**. Ce théorème ne prescrit pas de dériver terme à terme à une borne de l’intervalle.

### Q17
> [!INDICATION]
> Placer $1$ par rapport à l’intervalle ouvert de Q16. Identifier les poids qui apparaissent dans les deux premières séries dérivées en ce point.

> [!INDICATION]
> Comparer le poids issu de la dérivée seconde avec celui dont on a besoin pour calculer le moment d’ordre deux.

#### Solution
Lorsque $R>1$, la série définit une fonction de classe $\mathcal C^\infty$ sur un voisinage de $1$. Ses deux premières dérivées existent donc en $1$, avec
$$\begin{aligned}
G_X'(1)&=\sum_{k=1}^{\infty}kp_k\\
G_X''(1)&=\sum_{k=2}^{\infty}k(k-1)p_k
\end{aligned}$$
Les deux séries sont convergentes et à termes positifs ou nuls. Par le théorème de transfert, elles établissent à la fois l’existence et la valeur des espérances suivantes :
$$\boxed{\mathbb E(X)=G_X'(1)}$$
$$\boxed{\mathbb E\bigl(X(X-1)\bigr)=G_X''(1)}$$
Pour obtenir le moment d’ordre deux, on utilise $X^2=X(X-1)+X$. Les deux termes à droite sont intégrables, donc $\mathbb E(X^2)$ existe et vaut $G_X''(1)+G_X'(1)$. La formule de la variance donne finalement
$$\boxed{V(X)=G_X''(1)+G_X'(1)-\bigl(G_X'(1)\bigr)^2}$$

> [!PIEGE]
> La dérivée seconde fournit le poids $k(k-1)$, non le poids $k^2$. Oublier le terme de dérivée première dans la variance conduit notamment à une valeur erronée pour la loi de Poisson.

**Un exemple : loi de Poisson**

### Q18
> [!INDICATION]
> Reconnaître la série comportant une factorielle au dénominateur. Identifier l’expression élevée à la puissance $k$ au numérateur.

#### Solution
En insérant les probabilités de la loi de Poisson dans la définition, on trouve
$$G_X(t)=e^{-\lambda}\sum_{k=0}^{\infty}\frac{(\lambda t)^k}{k!}$$
Pour tout $t\ne0$, le quotient des valeurs absolues de deux termes consécutifs de la série vaut $|\lambda t|/(k+1)$ et tend vers zéro. En $t=0$, seul le terme constant subsiste. Ainsi la convergence est absolue pour tout réel et **$R=+\infty$**.

La somme reconnue est celle de l’exponentielle en $\lambda t$. Après multiplication par $e^{-\lambda}$, on obtient
$$\boxed{G_X(t)=e^{\lambda(t-1)}}$$
L’écriture avec $t-1$ rend visible la normalisation en $t=1$.

### Q19
> [!INDICATION]
> Utiliser le rayon établi en Q18, puis dériver l’expression fermée plutôt que de recalculer deux sommes de moments.

#### Solution
Le rayon infini permet d’appliquer Q17 et garantit les moments demandés. Les dérivées sont
$$\begin{aligned}
G_X'(t)&=\lambda e^{\lambda(t-1)}\\
G_X''(t)&=\lambda^2 e^{\lambda(t-1)}
\end{aligned}$$
L’évaluation de la première en $1$ donne
$$\boxed{\mathbb E(X)=\lambda}$$
Pour la variance, la dérivée seconde apporte $\lambda^2$, puis on ajoute $\lambda$ et l’on retranche le carré de l’espérance. Il vient
$$\boxed{V(X)=\lambda}$$

**II.B – Première application : une loi construite à partir de la loi de Poisson**

La transformation qui définit $Y$ n’est pas injective : plusieurs valeurs de $X$ ont la même image. Pour trouver une masse de $Y$, il faut prendre en compte tous les antécédents de la valeur visée.

### Q20
> [!INDICATION]
> Chercher les antécédents de zéro dans chacune des deux branches de la définition de $Y$.

#### Solution
Dans la branche paire, $X/2$ est nul seulement pour $X=0$. Dans la branche impaire, toutes les valeurs de $X$ donnent $Y=0$. Ces cas ne se recouvrent pas. La somme de leurs probabilités est donc
$$\begin{aligned}
P(Y=0)&=P(X=0)+\sum_{k=0}^{\infty}P(X=2k+1)\\
&=e^{-\lambda}+e^{-\lambda}\sum_{k=0}^{\infty}\frac{\lambda^{2k+1}}{(2k+1)!}
\end{aligned}$$
En reconnaissant la série $f$ du sujet, on obtient
$$\boxed{P(Y=0)=e^{-\lambda}\bigl(1+f(\lambda)\bigr)}$$

### Q21
> [!INDICATION]
> Comparer les coefficients de même rang dans les développements de $e^\lambda$ et de $e^{-\lambda}$. Quelle opération sélectionne les rangs impairs ?

#### Solution
Les deux séries exponentielles convergent absolument. On peut les soustraire terme à terme :
$$e^\lambda-e^{-\lambda}=\sum_{j=0}^{\infty}\bigl(1-(-1)^j\bigr)\frac{\lambda^j}{j!}$$
Le facteur entre parenthèses vaut zéro aux rangs pairs et deux aux rangs impairs. Le membre de droite vaut donc $2f(\lambda)$, d’où
$$\boxed{f(\lambda)=\frac{e^\lambda-e^{-\lambda}}{2}}$$

> [!METHODE]
> Pour extraire la partie impaire d’une série entière de somme $g$, former la demi-différence de $g(t)$ et de $g(-t)$. La demi-somme sélectionne au contraire les indices pairs.

### Q22
> [!INDICATION]
> Une valeur cible strictement positive peut-elle provenir des deux branches de la transformation ?

#### Solution
La variable $Y$ est à valeurs dans $\mathbb N$. Pour $k\ge1$, aucun entier impair ne peut donner $Y=k$ ; la seule possibilité est $X=2k$. On en déduit la masse
$$\boxed{P(Y=k)=e^{-\lambda}\frac{\lambda^{2k}}{(2k)!}}$$
Pour la valeur zéro, il faut conserver la masse spéciale de Q20. En y remplaçant $f(\lambda)$ par l’expression de Q21, on trouve
$$\boxed{P(Y=0)=e^{-\lambda}+\frac{1-e^{-2\lambda}}{2}}$$
La loi est complète : zéro, les entiers impairs et les entiers pairs strictement positifs épuisent toutes les valeurs de $X$.

### Q23
> [!INDICATION]
> Justifier d’abord l’existence de l’espérance par une comparaison avec $X$.

> [!INDICATION]
> Dans le terme de rang $k$ de l’espérance, faire apparaître $2k$ pour simplifier la factorielle. Examiner la parité de l’indice restant.

#### Solution
Comme $0\le Y\le X/2$ et que $\mathbb E(X)=\lambda$ est finie, $Y$ est intégrable. La masse particulière en zéro ne contribue pas à la valeur de l’espérance. Il reste
$$\mathbb E(Y)=e^{-\lambda}\sum_{k=1}^{\infty}k\frac{\lambda^{2k}}{(2k)!}$$
On écrit $k=(2k)/2$. Après simplification par $2k$, on extrait aussi un facteur $\lambda$ pour accorder l’exposant à la nouvelle factorielle :
$$\mathbb E(Y)=\frac{\lambda e^{-\lambda}}{2}\sum_{k=1}^{\infty}\frac{\lambda^{2k-1}}{(2k-1)!}$$
Les indices $2k-1$ parcourent tous les entiers impairs positifs. La série est donc exactement $f(\lambda)$, sans terme manquant. Par Q21,
$$\boxed{\mathbb E(Y)=\frac{\lambda}{4}\bigl(1-e^{-2\lambda}\bigr)}$$

**II.C – Seconde application : une loi produit**

Dans cette sous-partie, $Y$ désigne désormais une Bernoulli indépendante de la variable de Poisson $X$. Sa valeur indique si le produit $Z$ conserve la valeur de $X$ ou la remplace par zéro.

### Q24
> [!INDICATION]
> Partager l’univers suivant les deux valeurs de $Y$ avant d’examiner la condition sur $X$.

#### Solution
Si $Y=0$, le produit est nul sans condition sur $X$. Si $Y=1$, le produit n’est nul que pour $X=0$. En additionnant les probabilités de ces événements disjoints, on a
$$P(Z=0)=P(Y=0)+P(Y=1,X=0)$$
La dernière probabilité se factorise par indépendance. Avec $q=1-p$, le résultat est
$$\boxed{P(Z=0)=q+pe^{-\lambda}}$$

> [!PIEGE]
> Ajouter directement les probabilités de $\{Y=0\}$ et de $\{X=0\}$ compterait deux fois le cas où les deux variables sont nulles.

### Q25
> [!INDICATION]
> Pour une valeur cible $k$ strictement positive, identifier l’unique valeur possible de $Y$. Réintroduire ensuite la masse particulière en zéro dans la série.

> [!INDICATION]
> Une fois $G_X(t)$ reconnue dans le calcul, comparer la fonction qui lui est appliquée au polynôme de Q3.

#### Solution
Si $k\ge1$, l’événement $\{Z=k\}$ impose $Y=1$ et $X=k$, et ces deux conditions suffisent. L’indépendance donne $P(Z=k)=pP(X=k)$. Or dans la masse en zéro de Q24, le terme $pe^{-\lambda}$ vaut $pP(X=0)$. Ainsi,
$$\begin{aligned}
G_Z(t)&=q+pP(X=0)+p\sum_{k=1}^{\infty}P(X=k)t^k\\
&=q+pG_X(t)
\end{aligned}$$
Cette série converge absolument pour tout réel $t$ puisque celle de $X$ a un rayon infini. Comme la fonction génératrice de $Y$ est l’application affine $u\mapsto q+pu$, la dernière expression est $G_Y(G_X(t))$. Par conséquent,
$$\boxed{G_Z=G_Y\circ G_X}$$

> [!METHODE]
> Cette composition n’est pas une règle pour un produit quelconque de variables indépendantes. Elle traduit ici un mélange de deux lois : celle de la constante zéro, de fonction génératrice $1$, et celle de $X$, avec les poids respectifs $q$ et $p$.

### Q26
> [!INDICATION]
> Utiliser l’expression affine en $G_X$ de Q25. Que devient le terme constant lorsque l’on calcule les deux dérivées nécessaires ?

#### Solution
Le rayon de la série de $Z$ étant infini, on peut appliquer Q17. Dans les dérivées d’ordre un et deux, le terme $q$ disparaît et le facteur $p$ reste. Les valeurs obtenues à partir de Q19 sont
$$\begin{aligned}
G_Z'(1)&=p\lambda\\
G_Z''(1)&=p\lambda^2
\end{aligned}$$
Il vient donc
$$\boxed{\mathbb E(Z)=p\lambda}$$
La formule de la variance donne
$$V(Z)=p\lambda^2+p\lambda-p^2\lambda^2$$
Après factorisation,
$$\boxed{V(Z)=p\lambda+p(1-p)\lambda^2}$$

> [!METHODE]
> Pour vérifier le second moment, on utilise les masses de Q25. La masse en zéro ne contribue pas et chaque masse en $k\ge1$ vaut $pP(X=k)$. En sommant les contributions $k^2pP(X=k)$, on obtient $\mathbb E(Z^2)=p(\lambda^2+\lambda)$ d’après Q19, ce qui redonne la variance trouvée. Pour $0<p<1$, cette variance dépasse l’espérance : $Z$ n’est donc pas une variable de Poisson de paramètre $p\lambda$.

## Bilan

- **Pour une somme indépendante**, traduire l’indépendance en produit de fonctions génératrices. Si une loi de somme est imposée, examiner les degrés et les racines avant de chercher les probabilités inconnues.
- **Pour calculer des moments**, vérifier d’abord que le point d’évaluation est intérieur à l’intervalle de convergence. En $1$, la dérivée première donne l’espérance ; la seconde donne un moment factoriel qu’il faut convertir en moment ordinaire.
- **Pour une variable transformée**, chercher les antécédents de chaque valeur. Dans les deux applications, zéro requiert un traitement à part, mais pour des raisons différentes : en II.B, tous les impairs y sont envoyés ; en II.C, il peut provenir de l’un ou de l’autre facteur du produit.
