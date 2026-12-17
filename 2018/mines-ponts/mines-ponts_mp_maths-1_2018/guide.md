# Mines-Ponts MP — Maths 1 2018 · Corrigé guidé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | GPT-6.2 Astra | max · vitesse non renseignée | non renseignée | — |

## Présentation du sujet

Deux questions conduisent ce problème. Comment une inégalité entre les termes d’une suite peut-elle imposer une limite ? Quelle longueur de liste croissante peut-on extraire d’une permutation, non plus dans le meilleur cas, mais en moyenne ?

- **A, Q1–Q2.** Deux estimations à conserver pour la fin : découper une espérance à un seuil et minorer une factorielle.
- **B, Q3–Q9.** Construire les limites inférieure et supérieure à partir des queues d’une suite, puis démontrer le lemme de Fekete par division euclidienne.
- **C, Q10–Q12.** Utiliser l’indépendance de deux blocs d’observations pour appliquer ce lemme à une probabilité.
- **D, Q13–Q14.** Prouver le théorème d’Erdös-Szekeres en suivant l’histoire des jetons, sans perdre l’ordre de leurs indices.
- **E, Q15–Q20.** Combiner une symétrie de la permutation uniforme, un dénombrement et une estimation de probabilité pour encadrer une espérance.

**Gestion des trois heures, sans calculatrice.** Un découpage possible est de consacrer 15 minutes à A, 45 à B, 25 à C, 25 à D et une heure à E, avec 10 minutes de relecture. Q1–Q5 et Q15–Q16 sont des points d’entrée accessibles. Les deux passages à soigner sont la récurrence de Q13 et le choix du seuil de Q20. Ni formule de Stirling ni loi des grands nombres ne sont nécessaires.

## Partie A — Préliminaires

On cherche des inégalités plutôt que des valeurs exactes. Dans Q1, la partition pertinente est celle de l’espace des issues ; dans Q2, c’est celle d’un intervalle en segments de longueur $1$.

### Q1
> [!INDICATION]
> Séparer les issues selon que $X$ atteint ou non le seuil $m$. Quelle est la plus grande valeur permise dans chaque cas ?

#### Solution

Sur l’événement $H=\{X\ge m\}$, on dispose de la borne $X\le n$. Sur son complémentaire, la borne est plus précise : comme $X$ est entière, $X<m$ signifie $X\le m-1$.

Multiplions chaque borne par l’indicatrice correspondante, puis prenons l’espérance. L’espérance d’une indicatrice étant la probabilité de son événement, on trouve
$$\begin{aligned}
\mathbb E(X)&\le (m-1)P(X<m)+nP(X\ge m)\\
&\le m-1+nP(X\ge m).
\end{aligned}$$

> [!METHODE]
> Une borne uniforme $X\le n$ peut être trop grossière pour estimer l’espérance. Le découpage permet de ne payer cette borne que sur l’événement où le seuil est atteint. C’est ce qui la rendra utile en Q20.

### Q2
> [!INDICATION]
> Sur $[k-1,k]$, choisir le rectangle qui majore l’aire sous la courbe du logarithme.

#### Solution

Pour $k\ge2$ et $k-1\le t\le k$, on a $\ln t\le\ln k$. L’intervalle étant de longueur $1$, l’intégrale sur cet intervalle est au plus $\ln k$. En sommant sur $k$ et en rajoutant le terme nul $\ln 1$, on obtient
$$\int_1^n\ln t\,dt\le\sum_{k=1}^n\ln k.$$
Une primitive est $t\mapsto t\ln t-t$. La borne $1$ fournit le terme constant :
$$\boxed{n\ln n-n+1\le\sum_{k=1}^n\ln k.}$$
Cette formule reste vraie pour $n=1$. La somme de droite vaut $\ln(n!)$. Par croissance de l’exponentielle, $n!\ge e(n/e)^n$, ce qui est un peu plus fort que la borne demandée :
$$\boxed{n!\ge(n/e)^n.}$$

## Partie B — Le lemme de sous-additivité de Fekete

Jusqu’à Q6, on suppose la suite $u$ bornée et l’on étudie ses enveloppes sur les queues. À partir de Q7, on ne suppose plus $u$ bornée : c’est la suite **normalisée** qu’il faudra contrôler.

### Q3
> [!INDICATION]
> Que devient l’ensemble $U_n$ lorsqu’on augmente $n$ d’une unité ? Distinguer l’effet sur la borne inférieure et l’effet sur la borne supérieure.

#### Solution

La queue $U_n=\{u_k:k\ge n\}$ contient $u_n$ et est donc non vide. Si $a$ et $b$ encadrent la suite $u$, ils encadrent aussi chaque $U_n$. La propriété de la borne supérieure dans $\mathbb R$, et son analogue pour la borne inférieure, assurent l’existence de $\overline{u}_n=\sup U_n$ et de $\underline{u}_n=\inf U_n$.

En passant de $U_n$ à $U_{n+1}$, on restreint l’ensemble. L’infimum ne peut que monter, le supremum ne peut que descendre. Ainsi $\underline{u}$ est croissante et majorée par $b$, tandis que $\overline{u}$ est décroissante et minorée par $a$. **Toutes deux convergent.**

> [!PIEGE]
> Un infimum n’est pas nécessairement un minimum. Par exemple, chaque queue de la suite $(1/k)$ a pour infimum $0$, sans contenir $0$.

### Q4
> [!INDICATION]
> Pour une majorante décroissante $v$, comparer $v_n$ non seulement à $u_n$, mais à tous les $u_k$ d’indices $k\ge n$.

#### Solution

Puisque $u_n\in U_n$, la suite $\overline{u}$ majore $u$ ; elle est décroissante par Q3. Reste à montrer qu’elle est la plus petite parmi les suites ayant ces deux propriétés.

Soit donc $v$ une majorante décroissante. Pour $k\ge n$, on a $v_n\ge v_k$ par décroissance et $v_k\ge u_k$ par hypothèse. Le réel $v_n$ est ainsi un majorant de **toute** la queue $U_n$. Il est au moins égal à son supremum. On a donc $\overline{u}_n\le v_n$ à chaque rang.

Pour l’autre sens, $\underline{u}$ est déjà une minorante croissante. Si $w$ est une autre minorante croissante, $w_n\le w_k\le u_k$ pour chaque $k\ge n$. Le réel $w_n$ minore $U_n$ et vérifie $w_n\le\underline{u}_n$. On a bien **la plus petite majorante décroissante et la plus grande minorante croissante**, pour l’ordre terme à terme.

### Q5
> [!INDICATION]
> Travailler d’abord à rang $n$ fixé : comparer les deux bornes inférieures entre elles, puis les deux bornes supérieures.

#### Solution

Supposons $u_k\le v_k$ pour chaque $k$. Alors $\underline{u}_n$ minore tous les $v_k$ pour $k\ge n$, donc $\underline{u}_n\le\underline{v}_n$. De même, $\overline{v}_n$ majore tous les $u_k$ pour $k\ge n$, donc $\overline{u}_n\le\overline{v}_n$. Les enveloppes étant convergentes, le passage à la limite donne
$$\boxed{\liminf_{n\to\infty}u_n\le\liminf_{n\to\infty}v_n.}$$
$$\boxed{\limsup_{n\to\infty}u_n\le\limsup_{n\to\infty}v_n.}$$
Si $u$ et $v$ convergent, on retrouve la comparaison de leurs limites ordinaires.

> [!PIEGE]
> On ne peut pas remplacer la limite supérieure de $v$ par sa limite inférieure dans la seconde comparaison. Prendre $u_n=v_n=(-1)^n$ suffit à le voir.

### Q6
> [!INDICATION]
> Dans un sens, utiliser l’encadrement de $u_n$ par ses enveloppes. Dans l’autre, traduire la convergence de $u$ par une propriété de toute une queue $U_n$.

#### Solution

Si les enveloppes sont adjacentes, elles convergent vers le même réel $\ell$. L’encadrement $\underline{u}_n\le u_n\le\overline{u}_n$ entraîne $u_n\to\ell$.

Inversement, supposons $u_n\to\ell$. Pour tout $\varepsilon>0$, il existe $N$ tel que tous les $u_k$ d’indice $k\ge N$ appartiennent à l’intervalle fermé $[\ell-\varepsilon,\ell+\varepsilon]$. Dès que $n\ge N$, cet intervalle contient $U_n$, donc aussi son infimum et son supremum. Cela prouve la convergence des deux enveloppes vers $\ell$. Leur écart tend vers zéro et, par Q3, leurs sens de variation sont opposés : elles sont adjacentes.

**L’adjacence équivaut donc à la convergence de $u$, et les trois suites ont alors la même limite.**

### Q7
> [!INDICATION]
> Découper $m$ en blocs de taille $n$. Prévoir un dernier bloc qui reste non vide même lorsque $n$ divise $m$.

> [!INDICATION]
> Le reste de la division euclidienne peut être rattaché à l’un des blocs entiers.

#### Solution

Écrivons $m=qn+r$, où $q\ge2$ et $0\le r<n$. On garde $q-1$ blocs de longueur $n$ ; il reste une longueur $n+r$. La sous-additivité permet de détacher le premier bloc de longueur $n$, puis le suivant, jusqu’à ne garder que le dernier bloc. On obtient
$$\boxed{u_m\le(q-1)u_n+u_{n+r}.}$$
Le dernier indice appartient à $\{n,\ldots,2n-1\}$. À $n$ fixé, sa contribution est donc majorée par le nombre fini $M_n=\max\{u_n,\ldots,u_{2n-1}\}$. En remplaçant $q-1$ par $(m-n-r)/n$ et en divisant par $m$, il vient
$$\boxed{\frac{u_m}{m}\le\frac{m-n-r}{m}\,\frac{u_n}{n}+\frac{M_n}{m}.}$$

> [!PIEGE]
> Écrire directement $u_m\le q u_n+u_r$ introduirait $u_0$ lorsque $r=0$. Ce terme n’est pas défini dans le sujet.

### Q8
> [!INDICATION]
> Pour la borne uniforme, choisir une taille de bloc qui divise tous les entiers. Pour la limite supérieure, garder ensuite une taille de bloc arbitraire, mais fixée.

#### Solution

Avec $n=1$, le reste est toujours nul et Q7 donne $u_m\le m u_1$ dès que $m\ge2$. C’est encore vrai pour $m=1$. Par positivité de $u$,
$$0\le\frac{u_m}{m}\le u_1.$$
Les limites inférieure et supérieure de cette suite sont donc bien définies et finies.

Fixons $n$ et faisons tendre $m$ vers l’infini. Le reste $r$ dépend de $m$, mais $n+r\le2n-1$ ; le coefficient $(m-n-r)/m$ tend donc vers $1$. Quant à $M_n/m$, il tend vers zéro car $M_n$ est fixe. La suite normalisée est ainsi majorée, à partir de $m=2n$, par une suite qui converge vers $u_n/n$. On en déduit
$$\boxed{\limsup_{m\to\infty}\frac{u_m}{m}\le\frac{u_n}{n}.}$$

### Q9
> [!INDICATION]
> La majoration de Q8 est vraie pour toute taille de bloc. Comparer le meilleur de ces majorants à un minorant commun de tous les termes de la suite normalisée.

#### Solution

Posons $L=\inf_{k\ge1}u_k/k$, réel qui existe d’après Q8. La limite supérieure est inférieure ou égale à chacun des nombres $u_k/k$, donc à leur infimum $L$. D’autre part, comme chaque terme est au moins $L$, l’infimum de chaque queue est aussi au moins $L$. Il en est de même de la limite inférieure.

La limite inférieure ne pouvant pas dépasser la limite supérieure, toutes deux valent $L$. Q6 permet de conclure :
$$\boxed{\lim_{n\to\infty}\frac{u_n}{n}=\inf_{k\ge1}\frac{u_k}{k}.}$$

> [!METHODE]
> Dans la preuve du lemme de Fekete, l’ordre des opérations compte : faire tendre la longueur totale vers l’infini **à taille de bloc fixée**, puis prendre l’infimum sur les tailles de bloc. On n’a pas eu besoin de majorer $M_n$ uniformément en $n$.

## Partie C — Une application probabiliste

Une moyenne sur deux blocs est une combinaison convexe des deux moyennes séparées. L’indépendance interviendra pour calculer une probabilité d’intersection, non pour établir cette identité. Aucune hypothèse d’intégrabilité sur $X_1$ n’est requise.

### Q10
> [!INDICATION]
> Chercher, dans chaque cas, un événement portant sur les $n$ observations qui impose à leur moyenne d’être du bon côté de $x$.

#### Solution

Si $P(X_1<x)=1$, l’identité des lois donne $P(X_k\ge x)=0$ pour tout $k$. La réunion de ces événements pour $1\le k\le n$ est encore de probabilité nulle. En dehors de cette réunion, les $n$ observations sont toutes strictement inférieures à $x$ : leur moyenne l’est aussi. D’où **$P(Y_n<x)=1$**.

Supposons maintenant $p=P(X_1\ge x)>0$. L’événement où les $n$ observations sont toutes au moins égales à $x$ a, par indépendance, la probabilité $p^n$. Sur cet événement, $Y_n\ge x$. On a donc
$$P(Y_n\ge x)\ge p^n>0.$$
Il s’agit bien d’une minoration : la moyenne peut atteindre $x$ sans que toutes les observations l’atteignent.

### Q11
> [!INDICATION]
> Isoler les termes d’indices $m+1$ à $m+n$. Avec quels poids les deux moyennes partielles interviennent-elles dans la moyenne totale ?

#### Solution

Introduisons la moyenne du second bloc :
$$Z_{m,n}=\frac1n\sum_{k=m+1}^{m+n}X_k.$$
La moyenne totale vérifie
$$Y_{m+n}=\frac{m}{m+n}Y_m+\frac{n}{m+n}Z_{m,n}.$$
Les poids sont positifs et de somme $1$. Si les deux moyennes partielles sont au moins égales à $x$, il en est de même de la moyenne totale. C’est l’inclusion
$$\{Y_m\ge x\}\cap\{Z_{m,n}\ge x\}\subseteq\{Y_{m+n}\ge x\}.$$

Les vecteurs des observations du premier et du second bloc sont indépendants, donc $Y_m$ et $Z_{m,n}$ le sont aussi. De plus, le second vecteur a la même loi que $(X_1,\ldots,X_n)$, d’où l’identité des lois de $Z_{m,n}$ et $Y_n$. En prenant la probabilité de l’intersection, on obtient
$$\boxed{P(Y_{m+n}\ge x)\ge P(Y_m\ge x)P(Y_n\ge x).}$$

> [!PIEGE]
> Ce n’est pas $Y_n$ lui-même qui est indépendant de $Y_m$ : leurs sommes utilisent certaines des mêmes variables. On utilise une moyenne **de même loi** que $Y_n$, calculée sur un bloc disjoint.

### Q12
> [!INDICATION]
> Transformer l’inégalité entre produits de probabilités en une inégalité de sous-additivité. Vérifier au préalable que la transformation est définie.

#### Solution

Notons $p_n=P(Y_n\ge x)$. Avant de prendre un logarithme, distinguons les deux cas de Q10. Si $p_1=0$, tous les $p_n$ sont nuls et leurs racines $n$-ièmes convergent vers $0$.

Si $p_1>0$, Q10 assure que tous les $p_n$ appartiennent à $]0,1]$. Posons $u_n=-\ln p_n$. Le signe moins rend $u_n$ positif ou nul et inverse le sens de l’inégalité de Q11 :
$$u_{m+n}\le u_m+u_n.$$
Par Q9, $u_n/n$ converge vers $\inf_{k\ge1}u_k/k$. Or $p_n^{1/n}=\exp(-u_n/n)$. La continuité de l’exponentielle prouve la convergence. Plus précisément, l’exponentielle négative transforme ici l’infimum en supremum :
$$\boxed{\lim_{n\to\infty}p_n^{1/n}=\sup_{k\ge1}p_k^{1/k}.}$$
Cette formule inclut aussi le cas de la suite nulle.

## Partie D — Le théorème de Erdös-Szekeres

Une extraction doit respecter l’ordre d’arrivée des jetons. Dans une pile, cet ordre se lit du bas vers le haut. Entre deux piles, il faut retrouver quel jeton était déjà présent au moment d’un dépôt.

### Q13
> [!INDICATION]
> Formuler une propriété de récurrence portant sur **chaque** jeton d’une pile donnée, pas seulement sur le sommet final.

> [!INDICATION]
> Revenir à l’instant où le jeton choisi a été placé. Pourquoi la pile immédiatement à sa gauche n’a-t-elle pas été retenue ?

#### Solution

Pour $j\ge1$, considérons la propriété suivante : dans tout rangement ayant au moins $j$ piles, chaque jeton de la pile $j$ termine une extraction décroissante comportant un jeton de chacune des piles $1,\ldots,j$, dans cet ordre. Les numéros d’origine de ces jetons seront notés $t_1<\cdots<t_j$. Dans la formulation du sujet, $i$ désigne le rang du jeton dans l’extraction et celui de sa pile ; son numéro d’origine est $t_i$, pas nécessairement $i$.

Pour $j=1$, l’extraction réduite au jeton considéré convient. Supposons la propriété démontrée pour $j$. Soit $z$ la valeur d’un jeton de la pile $j+1$. Juste avant son arrivée, la pile $j$ existait, y compris si le dépôt de $z$ a créé la pile $j+1$. Appelons $y$ la valeur du sommet de la pile $j$ à cet instant. Si $z$ avait été supérieure à $y$, la recherche de la première pile admissible n’aurait pas dépassé la pile $j$. On a donc $z<y$, les valeurs étant distinctes.

Par récurrence, une extraction passant par les $j$ premières piles se termine en $y$. On lui ajoute $z$ : la dernière comparaison est bien décroissante, et le jeton de valeur $z$ a un numéro d’origine strictement supérieur à celui de valeur $y$. La nouvelle liste est donc encore extraite de $a$. La récurrence est établie. **Pour $j=s$, elle donne la liste voulue pour tout $z$ de la dernière pile.**

Dans l’exemple du sujet, quand $5$ arrive, le sommet de la deuxième pile est $6$ ; quand $6$ est arrivé, le sommet de la première était $7$. On retrouve $(7,6,5)$, avec les numéros d’origine $5,6,7$. Lire les seuls sommets finaux ne donnerait pas ce raisonnement.

### Q14
> [!INDICATION]
> Distinguer le cas où les piles sont nombreuses et celui où elles le sont peu. Dans le second cas, raisonner sur leur hauteur.

#### Solution

S’il y a $s\ge q+1$ piles, choisissons un jeton de la dernière. Q13 fournit une extraction décroissante de longueur $s$, dont les $q+1$ premiers termes conviennent.

S’il y a au plus $q$ piles, celles-ci ne pourraient contenir que $pq$ jetons au total si chacune avait une hauteur au plus $p$. Or il y a $pq+1$ jetons. Une pile a donc une hauteur au moins égale à $p+1$. Du bas vers le haut, les valeurs y croissent par la règle de dépôt, et les indices d’arrivée y croissent également. Ses $p+1$ premiers jetons donnent une extraction croissante.

**L’une au moins des deux extractions demandées existe.** Le terme $+1$ dans l’hypothèse est précisément ce qui interdit d’avoir à la fois au plus $q$ piles et au plus $p$ jetons par pile.

## Partie E — Comportement asymptotique d’une suite aléatoire

Les coordonnées de la permutation ne sont pas des tirages indépendants. On dispose en revanche de l’uniformité des $n!$ permutations : elle permet de compter les ordres possibles à des positions fixées et de transformer une extraction croissante en extraction décroissante.

### Q15
> [!INDICATION]
> Examiner la possibilité de trouver la valeur $1$ à deux positions distinctes, après avoir calculé sa probabilité à une seule position.

#### Solution

À la position $i$, imposer la valeur $1$ laisse les $n-1$ autres valeurs libres de se permuter. Il s’ensuit que $P(A_i=1)=(n-1)!/n!=1/n$. En revanche, puisque $n\ge2$ et qu’une permutation ne répète aucune valeur,
$$P\big(\{A_1=1\}\cap\{A_2=1\}\big)=0.$$
Sous l’hypothèse d’indépendance, cette probabilité vaudrait $1/n^2$. **Même les deux premières coordonnées ne sont pas indépendantes**, ce qui exclut l’indépendance mutuelle.

### Q16
> [!INDICATION]
> Aux $k$ positions choisies, fixer d’abord l’ensemble des valeurs, sans les ordonner. Combien de leurs ordres sont favorables ? Combien de places restera-t-il à remplir ?

#### Solution

On considère des positions d’extraction, donc $1\le s_1<\cdots<s_k\le n$. On peut choisir l’ensemble des $k$ valeurs qui y figurent de $\binom nk$ façons. Une fois cet ensemble choisi, la plus petite valeur doit aller à la position $s_1$, la suivante à la position $s_2$, et ainsi de suite : il n’y a qu’une affectation favorable. Il reste exactement $(n-k)!$ façons de remplir les autres positions.

En divisant le nombre de permutations favorables par $n!$, on obtient
$$\boxed{P(A_s)=\frac{\binom nk(n-k)!}{n!}=\frac1{k!}.}$$
L’ordre relatif est donc uniforme sans que les valeurs placées soient indépendantes.

> [!PIEGE]
> Le mot « croissante » appliqué à la liste d’indices doit ici s’entendre au sens strict. Si l’on autorise $s=(1,1)$, la liste des deux valeurs est toujours croissante au sens large. Plus généralement, avec $d$ indices distincts, l’événement se ramène à ces $d$ positions et sa probabilité est $1/d!$.

### Q17
> [!INDICATION]
> Chercher une bijection sur les permutations qui conserve les positions mais renverse toutes les comparaisons de valeurs.

> [!INDICATION]
> Pour utiliser Q14, fixer une permutation et prendre pour paramètres ses deux longueurs maximales. À quelle contradiction aboutirait-on si la liste était assez longue pour appliquer le théorème avec ces paramètres ?

#### Solution

La bijection $\rho:j\mapsto n+1-j$ renverse l’ordre des valeurs. Composer à gauche par $\rho$ est une involution de $S_n$ ; cela ne change donc pas la loi uniforme de $B$. Pour les mêmes indices, une extraction est décroissante dans $B$ si et seulement si elle est croissante dans $\rho\circ B$. La longueur maximale croissante de la permutation transformée est donc $D_n$. Comme la permutation transformée est uniforme, **$D_n$ a la même loi que $C_n$**.

Fixons maintenant une réalisation et notons $c$ sa longueur maximale croissante, $d$ sa longueur maximale décroissante. Si $cd<n$, la liste des $cd+1$ premiers termes existe. Avec $p=c$ et $q=d$, Q14 y donne une extraction plus longue que l’un des deux maxima, contradiction. On a donc, pour chaque réalisation,
$$C_nD_n\ge n.$$
On veut utiliser l’égalité des espérances, ce qui incite à passer du produit à la somme. L’inégalité arithmético-géométrique donne $C_n+D_n\ge2\sqrt n$. En prenant l’espérance, le membre de gauche devient $2\mathbb E(C_n)$. On obtient la borne $\mathbb E(C_n)\ge\sqrt n$, plus forte que la borne requise
$$\boxed{\mathbb E(C_n)\ge\frac{\sqrt n}{2}.}$$

> [!METHODE]
> Une égalité en loi donne une égalité des espérances, pas une indépendance. Passer à une **somme** avant de prendre l’espérance évite toute factorisation injustifiée de l’espérance du produit.

### Q18
> [!INDICATION]
> Traduire « il existe une extraction » en une opération sur les événements de Q16. A-t-on besoin que ces événements soient disjoints pour obtenir une majoration ?

#### Solution

Si $C_n\ge k$, il existe une extraction croissante de longueur au moins $k$. En n’en gardant que $k$ termes, on obtient des indices $s_1<\cdots<s_k$ pour lesquels $A_s$ est réalisé. Réciproquement, la réalisation d’un tel $A_s$ impose $C_n\ge k$. Ainsi,
$$\{C_n\ge k\}=\bigcup_{1\le s_1<\cdots<s_k\le n}A_s.$$
Il y a $\binom nk$ choix d’indices et chacun a la probabilité $1/k!$ de donner une liste croissante. La probabilité d’une réunion étant majorée par la somme des probabilités, on obtient
$$\boxed{P(C_n\ge k)\le\frac{\binom nk}{k!}.}$$
Plusieurs extractions peuvent convenir pour la même permutation : la somme n’est pas en général une probabilité exacte.

### Q19
> [!INDICATION]
> Arrondir le seuil dans le sens adapté à l’événement « supérieur ou égal ». Vérifier que l’entier choisi appartient au domaine de Q18 avant d’utiliser cette question.

> [!INDICATION]
> Écrire le coefficient binomial comme un produit divisé par $k!$, puis faire intervenir Q2.

#### Solution

Pour $n=1$, on utilise naturellement $C_1=1$. Pour tout $n\ge1$, posons $t=\alpha e\sqrt n$. L’entier $k=\lceil t\rceil$ existe, est positif et vérifie $k-1<t\le k$. Comme $C_n$ est entière, atteindre $t$ revient exactement à atteindre $k$. Si $k>n$, c’est impossible et la borne demandée est immédiate.

Supposons $k\le n$. Dans le numérateur de $\binom nk$, chacun des $k$ facteurs du produit $n(n-1)\cdots(n-k+1)$ est au plus $n$. Q18 donne alors
$$P(C_n\ge t)\le\frac{n^k}{(k!)^2}.$$
Par Q2, $k!\ge(k/e)^k$. Par conséquent,
$$P(C_n\ge t)\le\left(\frac{e\sqrt n}{k}\right)^{2k}.$$
Le choix de $k$ assure que la base est au plus $1/\alpha$. Il reste à remplacer l’exposant entier par l’exposant annoncé : comme $1/\alpha<1$, augmenter l’exposant diminue la puissance. Ainsi $\alpha^{-2k}\le\alpha^{-2t}$, ce qui donne
$$\boxed{P(C_n\ge\alpha e\sqrt n)\le\left(\frac1\alpha\right)^{2\alpha e\sqrt n}.}$$

### Q20
> [!INDICATION]
> Réutiliser la coupure de l’espérance de Q1. Choisir le paramètre de Q19 en fonction de $n$ pour faire apparaître le terme principal demandé.

> [!INDICATION]
> Dans le terme d’erreur, la base de la puissance tend vers $1$. Passer à l’exponentielle et estimer le logarithme de cette base plutôt que de conclure sur la seule valeur de l’exposant.

#### Solution

Prenons $\alpha_n=1+n^{-1/4}$ et posons $t_n=e\alpha_n\sqrt n$. En dessous de $t_n$, la variable $C_n$ est majorée par $t_n$ ; au-dessus, on utilise $C_n\le n$. Le raisonnement de Q1 donne donc, même si $t_n$ dépasse $n$,
$$\mathbb E(C_n)\le t_n+nP(C_n\ge t_n).$$
Après division par $\sqrt n$, le premier terme est $e(1+n^{-1/4})$. Q19 majore le second par
$$\varepsilon_n=\sqrt n\,\exp\big(-2e\sqrt n\,\alpha_n\ln\alpha_n\big).$$

Vérifions que le facteur $\sqrt n$ ne compromet pas la convergence vers zéro. Pour $h\ge0$, la fonction $t\mapsto1/(1+t)$ est minorée sur $[0,h]$ par $1/(1+h)$. L’intégration donne $(1+h)\ln(1+h)\ge h$. Avec $h=n^{-1/4}$, on en déduit
$$0\le\varepsilon_n\le\exp\left(\tfrac12\ln n-2e n^{1/4}\right).$$
L’exposant tend vers $-\infty$, car $\ln n=o(n^{1/4})$. On a donc bien $\varepsilon_n\to0$ et, pour tout $n\ge1$,
$$\boxed{\frac{\mathbb E(C_n)}{\sqrt n}\le (1+n^{-1/4})e+\varepsilon_n.}$$

Le membre de droite converge vers $e$. La suite de gauche, positive, est donc bornée ; les supremums de ses queues forment une suite décroissante minorée, comme en Q3. Sa limite supérieure existe dans $\mathbb R$. Par la comparaison de Q5,
$$\boxed{\limsup_{n\to\infty}\frac{\mathbb E(C_n)}{\sqrt n}\le e.}$$

> [!PIEGE]
> Une majoration par une suite convergente n’est pas un encadrement par deux suites de même limite. Elle contrôle la limite **supérieure** ; elle ne démontre pas que les espérances normalisées convergent.

## Bilan

- **Pour une suite sous-additive**, tester une taille de bloc fixe, contrôler l’extrémité du découpage et seulement ensuite optimiser sur la taille du bloc. Le logarithme négatif permet de transporter ce raisonnement aux probabilités de Q12.
- **Pour construire une extraction**, vérifier séparément l’ordre des valeurs et celui des indices. Dans Q13, le choix du prédécesseur au moment du dépôt assure les deux à la fois.
- **Pour une permutation uniforme**, distinguer le coût d’un ordre imposé à $k$ positions, soit $1/k!$, et le nombre $\binom nk$ de choix de positions. C’est leur combinaison qui fait apparaître l’échelle $\sqrt n$ dans Q19.
- **Pour revenir à une espérance**, choisir un seuil dont le dépassement est assez rare pour compenser la valeur maximale de la variable. Ici, ce choix fournit une majoration asymptotique par $(e+o(1))\sqrt n$, tandis que les piles donnent une minoration de l’ordre de $\sqrt n$.
