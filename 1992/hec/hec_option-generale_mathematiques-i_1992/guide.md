# HEC Option générale — Mathématiques I 1992 · Corrigé guidé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | GPT-6.2 Astra | max · vitesse non renseignée | non renseignée | — |

## Présentation du sujet

Comment calculer une tangente sans évaluer de sinus ou de cosinus, et sans effectuer une division à chaque étape ? Le sujet propose de choisir des **angles dont les tangentes sont déjà des puissances de dix**. Ajouter un tel angle reste une opération trigonométrique simple ; le choix de sa tangente rend aussi le calcul arithmétique peu coûteux.

On note $\theta\in[0,\pi/4[$ l’angle donné, $\alpha_j$ les angles de la table et $\theta_n$ les approximations successives de $\theta$. Tous les angles sont en radians. Les trois parties sont liées :

- **Partie I :** étudier la tangente et sa réciproque, encadrer les $\alpha_j$ et préparer la table à la précision voulue.
- **Partie II :** approcher $\theta$ par une somme d’angles de la table, garantir la précision sur la tangente, puis calculer celle-ci en conservant séparément un numérateur et un dénominateur.
- **Partie III :** compter combien de fois chaque angle peut servir et traduire ce nombre en coûts de calcul.

**Pour organiser la recherche.** Les variations, la bijection réciproque et la somme géométrique du début sont des questions de cours accessibles. La difficulté principale vient ensuite des indices : il vaut la peine d’écrire explicitement ce qu’il reste de l’angle **avant** et **après** un pas. Cette précaution fait gagner du temps aussi bien pour la preuve d’arrêt que pour les derniers décomptes.

## Partie I — Étude des angles élémentaires

On a besoin de deux informations différentes sur l’arc tangente : sa croissance, pour classer les angles, et un encadrement quantitatif près de zéro, pour maîtriser leur taille. Les questions d’intégration donnent cet encadrement sans recourir à une série infinie.

**1. Étude de la fonction tangente**

### Q1
> [!INDICATION]
> Étudier le quotient du sinus par le cosinus sur l’intervalle où le cosinus est positif. Pour placer une tangente au graphe, relever à la fois la valeur de la fonction et celle de sa dérivée.

#### Solution

**I.1(a).** Sur $]-\pi/2,\pi/2[$, la dérivée s’écrit

$$\tan' x=\frac{1}{\cos^2x}=1+\tan^2x.$$

Elle est strictement positive. Aux deux bornes, $\cos x$ tend vers zéro par valeurs positives, tandis que $\sin x$ tend respectivement vers $-1$ et $1$. Le tableau s’en déduit :

$$
\begin{array}{c|ccccc}
x&-\pi/2&&0&&\pi/2\\ \hline
\tan' x&&+&1&+&\\
\tan x&-\infty&\nearrow&0&\nearrow&+\infty
\end{array}
$$

Pour tracer la branche, on place les asymptotes verticales $x=-\pi/2$ et $x=\pi/2$. La branche passe par l’origine, où elle change de convexité : la dérivée seconde $2\tan x(1+\tan^2x)$ change de signe de $-$ à $+$. Les deux moitiés se correspondent par la symétrie de centre $O$, car la tangente est impaire.

En $0$, l’ordonnée vaut $0$ et la pente vaut $1$ : la droite cherchée est **$y=x$**. En $\pi/4$, l’ordonnée vaut $1$, mais la pente vaut $1+1^2=2$ : la deuxième droite est

$$\boxed{y=1+2(x-\pi/4)}$$

### Q2
> [!INDICATION]
> Réduire l’angle par périodicité puis par imparité. Pour un angle positif encore trop grand, considérer son complémentaire.

> [!INDICATION]
> Si l’on doit inverser un nombre approché, examiner l’effet d’une erreur sur ce nombre avant de choisir la précision de calcul.

#### Solution

**I.1(b).** Soit $x$ un réel distinct des pôles $\pi/2+k\pi$. On peut lui retrancher un multiple entier de $\pi$ pour obtenir $r\in]-\pi/2,\pi/2[$ sans changer la tangente. On calcule ensuite la tangente de $|r|$ et on restitue le signe de $r$.

Pour $|r|<\pi/4$, on est dans le domaine de l’algorithme. La borne exclue ne pose pas de difficulté : $\tan(\pi/4)=1$. Reste le cas $\pi/4<|r|<\pi/2$. L’angle $u=\pi/2-|r|$ appartient alors à $]0,\pi/4[$ et

$$\tan |r|=\frac1{\tan u}.$$

Cette inversion permet une approximation arbitrairement fine, puisque $\tan u>0$. Plus précisément, écrivons $t=\tan u$. La dérivée de la tangente étant au moins $1$, on a $t\ge u$. Si la valeur calculée $v$ vérifie $|v-t|\le\delta$ avec $\delta\le u/2$, alors $v\ge u/2$ et

$$\left|\frac1v-\frac1t\right|=\frac{|v-t|}{vt}\le\frac{2\delta}{u^2}.$$

En choisissant une précision décimale $\delta$ assez fine pour que le dernier majorant soit au plus $10^{-N}$, on obtient la précision voulue pour $\tan x$.

> [!PIEGE]
> Près d’un pôle, le complémentaire $u$ est petit. Une erreur absolue de $10^{-N}$ sur $\tan u$ ne reste pas nécessairement inférieure à $10^{-N}$ après inversion.

**2. Étude de la fonction réciproque de la fonction tangente**

### Q3
> [!INDICATION]
> Séparer les deux points à vérifier : qu’est-ce qui assure que tout réel est atteint ? Qu’est-ce qui assure qu’il ne l’est qu’une fois ?

#### Solution

**I.2(a).** La continuité de $f:x\mapsto\tan x$ et les deux limites infinies permettent d’appliquer le théorème des valeurs intermédiaires : chaque réel est atteint. La stricte croissance établie en Q1 donne l’unicité de l’antécédent. Ainsi **$f$ est une bijection strictement croissante de $]-\pi/2,\pi/2[$ sur $\mathbb R$**.

Pour tracer $g=f^{-1}$, on échange les coordonnées de chaque point du graphe de $f$. C’est une symétrie par rapport à la droite $y=x$. La nouvelle courbe passe par $(0,0)$ et $(1,\pi/4)$ ; elle reste croissante et symétrique par rapport à l’origine. À gauche, elle s’approche de l’asymptote horizontale $y=-\pi/2$ ; à droite, de $y=\pi/2$.

### Q4
> [!INDICATION]
> Vérifier l’hypothèse sur la dérivée de $f$ avant d’utiliser le théorème de dérivation de la réciproque.

#### Solution

**I.2(b).** Le théorème s’applique sur tout l’intervalle de départ : $f$ est de classe $C^1$ et $f'(x)=1+\tan^2x$ n’est jamais nul. Sa réciproque est donc de classe $C^1$ sur l’intervalle image, c’est-à-dire sur $\mathbb R$.

Dans $f(g(t))=t$, la dérivation donne $f'(g(t))g'(t)=1$. Or la tangente de l’angle $g(t)$ vaut $t$. Par suite,

$$\boxed{g'(t)=\frac1{1+t^2}}$$

### Q5
> [!INDICATION]
> Reconnaître une somme géométrique finie. La multiplier par un facteur qui annule deux à deux ses termes intermédiaires.

#### Solution

**I.2(c).** La raison est $-t^2$ et la somme contient $p+1$ termes. L’identité $(1-q)\sum_{j=0}^{p}q^j=1-q^{p+1}$ donne ici

$$(1+t^2)\sum_{j=0}^{p}(-1)^jt^{2j}=1-(-1)^{p+1}t^{2p+2}.$$

Après division par $1+t^2$, on passe le terme de reste de l’autre côté :

$$\boxed{\frac1{1+t^2}=\sum_{j=0}^{p}(-1)^jt^{2j}+(-1)^{p+1}\frac{t^{2p+2}}{1+t^2}}$$

> [!METHODE]
> Une somme géométrique **finie** donne une identité algébrique avec un reste exact. Il n’y a pas à supposer $|t|<1$ : cette condition concernerait un passage à une somme infinie.

### Q6
> [!INDICATION]
> Exprimer $g(x)$ comme une intégrale. Encadrer son intégrande par deux polynômes dont les primitives donnent les puissances recherchées.

#### Solution

**I.2(d).** On connaît $g(0)=0$ et on vient de calculer $g'$. Ainsi,

$$g(x)=\int_0^x\frac{dt}{1+t^2}.$$

Le dénominateur est au moins $1$, d’où la majoration de l’intégrande par $1$. Pour la minoration, on peut prendre $p=1$ en Q5 :

$$\frac1{1+t^2}=1-t^2+\frac{t^4}{1+t^2}.$$

Le dernier terme est positif ou nul. En intégrant les deux inégalités de $0$ à $x$, dans cet ordre puisque $x\ge0$, on trouve

$$\boxed{x-\frac{x^3}{3}\le g(x)\le x}\tag{1}$$

### Q7
> [!INDICATION]
> Conserver le reste de l’identité finie pendant l’intégration. Pour en majorer la valeur absolue, regarder le dénominateur de son intégrande.

#### Solution

**I.2(e).** Tous les termes de Q5 sont continus sur $[0,x]$. L’intégrale de $t^{2j}$ est $x^{2j+1}/(2j+1)$ sur cet intervalle. Il vient donc

$$g(x)=\sum_{j=0}^{p}(-1)^j\frac{x^{2j+1}}{2j+1}+R_p(x),$$

où le reste est donné, et pas seulement estimé, par

$$R_p(x)=(-1)^{p+1}\int_0^x\frac{t^{2p+2}}{1+t^2}\,dt.$$

L’intégrale est positive ou nulle, et ne dépasse pas l’intégrale de $t^{2p+2}$. D’où, pour tout $p\ge0$ entier et tout $x\ge0$,

$$\boxed{|R_p(x)|\le\frac{x^{2p+3}}{2p+3}}\tag{2}$$

Le dernier terme **conservé** est de degré $2p+1$, alors que la majoration de l’erreur fait intervenir le degré $2p+3$. C’est ce second degré qui interviendra dans le choix de la précision.

**3. Construction de la suite des angles élémentaires**

### Q8
> [!INDICATION]
> Déterminer l’image de l’intervalle d’angles imposé, puis y situer la puissance de dix donnée.

#### Solution

**I.3(a).** La tangente réalise une bijection de $]0,\pi/4]$ sur $]0,1]$. Pour $0\le n\le N$, le nombre $10^{-n}$ est dans cet intervalle image : il possède donc un unique antécédent admissible. Par définition de $g$,

$$\boxed{\alpha_n=g(10^{-n})}$$

Pour $n=0$, il s’agit de l’antécédent de $1$ ; c’est **$\alpha_0=\pi/4$**.

### Q9
> [!INDICATION]
> Comparer les arguments de $g$. Examiner séparément le tout dernier terme de la suite.

#### Solution

**I.3(b).** Quand $n$ passe de $0$ à $N$, la suite $10^{-n}$ est strictement décroissante. Par croissance stricte de $g$, les angles $\alpha_0,\ldots,\alpha_N$ le sont aussi. Le terme suivant n’est pas défini par la même formule : on pose $\alpha_{N+1}=0$. Comme $10^{-N}>0$, son arc tangente $\alpha_N$ est encore strictement positif. On a bien

$$\boxed{\pi/4=\alpha_0>\alpha_1>\cdots>\alpha_N>\alpha_{N+1}=0}$$

### Q10
> [!INDICATION]
> Former des intervalles avec les termes consécutifs de la suite. Regarder à quel intervalle appartient une extrémité commune.

#### Solution

**I.3(c).** En ordonnant les bornes de gauche à droite, on obtient les intervalles

$$[\alpha_{N+1},\alpha_N[,\ [\alpha_N,\alpha_{N-1}[,\ \ldots,\ [\alpha_1,\alpha_0[.$$

Leur réunion est $[0,\pi/4[$. L’extrémité droite d’un intervalle est exclue et l’extrémité gauche du suivant est incluse : il n’y a ni lacune ni double appartenance. Ainsi, pour tout $x$ considéré, **il existe un unique $n\in\{1,\ldots,N+1\}$ tel que $\alpha_n\le x<\alpha_{n-1}$**. En particulier, $x=0$ correspond à $n=N+1$.

**4. Étude de la suite des angles élémentaires**

### Q11
> [!INDICATION]
> Comparer les deux fonctions de $x$ en étudiant la dérivée de leur différence et sa valeur à l’origine.

#### Solution

**I.4(a).** Posons $D(x)=10g(x)-g(10x)$. La règle de dérivation des fonctions composées donne

$$D'(x)=\frac{10}{1+x^2}-\frac{10}{1+100x^2}.$$

Pour $x>0$, le second dénominateur est strictement plus grand que le premier, donc $D'(x)>0$. Comme $D(0)=0$, on obtient **$g(10x)<10g(x)$ pour $x>0$**.

Pour comparer deux angles consécutifs, prendre comme argument $x$ la **plus petite** des deux puissances de dix, soit $10^{-(n+1)}$. L’argument $10x$ vaut alors $10^{-n}$, d’où

$$\boxed{\alpha_n<10\alpha_{n+1}\qquad(0\le n\le N-1)}\tag{3}$$

### Q12
> [!INDICATION]
> Substituer la valeur de l’argument dans l’encadrement intégral (1). Factoriser par le terme principal.

#### Solution

**I.4(b).** En $x=10^{-n}$, le terme cubique de (1) est $10^{-3n}/3$. Après factorisation par $10^{-n}$, il reste une correction relative égale à $10^{-2n}/3$. On trouve donc

$$\boxed{10^{-n}\left(1-\frac{1}{3\cdot10^{2n}}\right)\le\alpha_n\le10^{-n}\qquad(0\le n\le N)}$$

L’angle n’est pas égal à la puissance de dix : c’est **sa tangente** qui lui est égale. L’encadrement précise l’erreur que l’on ferait en les confondant.

### Q13
> [!INDICATION]
> Pour mettre à l’épreuve une constante censée être indépendante de la longueur de la table, considérer des tables de plus en plus longues. Étudier un rapport plutôt qu’une différence.

#### Solution

**I.4(c).** Multiplions l’encadrement de Q12 par $10^n$. Les deux bornes tendent vers $1$, donc $10^n\alpha_n\to1$. Ce passage à la limite a un sens en choisissant, par exemple, une table de longueur $N=n+1$ pour chaque $n$ : les angles d’indice au plus $N$ sont toujours donnés par la même fonction $g$.

Le rapport de deux termes voisins vérifie alors

$$\frac{\alpha_n}{\alpha_{n+1}}=10\,\frac{10^n\alpha_n}{10^{n+1}\alpha_{n+1}}\longrightarrow10.$$

Ainsi, pour chaque $c<10$, ce rapport est supérieur à $c$ pour $n$ assez grand. **La constante uniforme de (3) ne peut pas être diminuée.**

> [!PIEGE]
> Pour un $N$ fixé, il n’y a qu’un nombre fini de rapports et ils sont tous strictement inférieurs à $10$. C’est l’exigence d’une constante valable pour **tous** les $N$ qui change la réponse.

### Q14
> [!INDICATION]
> Pour minorer le grand angle par un multiple du petit, utiliser le minorant du premier et le majorant du second. Exploiter l’hypothèse $n\ge1$.

#### Solution

**I.4(d).** Dès que $n\ge1$, on a $10^{2n}\ge100$. Le facteur correctif dans le minorant de Q12 est donc au moins $1-1/300$, qui est supérieur à $9/10$. Cela donne

$$\alpha_n\ge\frac9{10}\,10^{-n}.$$

Le membre de droite vaut $9\cdot10^{-(n+1)}$. Pour $n\le N-1$, le majorant de Q12 s’applique aussi au terme suivant : $\alpha_{n+1}\le10^{-(n+1)}$. On conclut que

$$\boxed{9\alpha_{n+1}\le\alpha_n\qquad(1\le n\le N-1)}$$

### Q15
> [!INDICATION]
> Le premier angle est connu exactement. Pour le comparer à des multiples du deuxième, encadrer celui-ci par des rationnels, puis utiliser un encadrement usuel de $\pi$.

#### Solution

**I.4(e).** Le minorant et le majorant de $\alpha_1$ sont particulièrement simples :

$$\frac{299}{3000}\le\alpha_1\le\frac{1}{10}.$$

Pour la première comparaison, $7\alpha_1\le7/10$, tandis que $\pi>3$ assure $\alpha_0>3/4$. Pour la seconde, l’inégalité classique $\pi<22/7$ donne $\alpha_0<11/14$. Il reste à comparer ce dernier rationnel à $8$ fois le **minorant** de $\alpha_1$ : c’est bien le bon sens puisque

$$\frac{11}{14}<\frac{299}{375}=8\,\frac{299}{3000}.$$

Ainsi,

$$\boxed{7\alpha_1\le\alpha_0<8\alpha_1}$$

Le premier rapport $\alpha_0/\alpha_1$ se distingue donc des rapports traités en Q14. C’est pourquoi le décompte de la partie III isolera le premier niveau.

**5. Algorithme de calcul de valeurs approchées des angles**

### Q16
> [!INDICATION]
> Dans (2), écrire la puissance de $x$ comme une puissance de $10$. Chercher une condition suffisante sur son exposant, sans essayer d’optimiser le facteur du dénominateur.

> [!INDICATION]
> Pour passer à une boucle de calcul, regarder comment obtenir le numérateur signé d’un terme à partir du précédent.

#### Solution

**I.5.** Pour l’angle $\alpha_n$, on choisit la somme finie

$$S_p=\sum_{j=0}^p\frac{(-1)^j10^{-n(2j+1)}}{2j+1}.$$

D’après Q7, l’erreur absolue est au plus $10^{-n(2p+3)}/(2p+3)$. Elle ne dépasse donc pas $10^{-K}$ dès que $n(2p+3)\ge K$. Or, si $2np\ge K-3$, on a

$$2np+3n\ge K-3+3n\ge K,$$

car $n\ge1$. Le plus petit entier **naturel** satisfaisant la condition proposée est

$$\boxed{p=\max\left(0,\left\lceil\frac{K-3}{2n}\right\rceil\right)}$$

Pour calculer la somme :

1. Initialiser un accumulateur $S$ à $0$ et un numérateur signé $u$ à $10^{-n}$.
2. Pour $j=0,\ldots,p$, ajouter $u/(2j+1)$ à $S$, puis multiplier $u$ par $-10^{-2n}$.
3. Renvoyer $S$ comme valeur approchée de $\alpha_n$.

En effet, à l’entrée du tour $j$, le numérateur est $(-1)^j10^{-n(2j+1)}$. Le choix de $p$ est **suffisant**, mais ne prétend pas être le plus économique pour chaque couple $(n,K)$. Les divisions par les entiers impairs appartiennent à la préparation de la table, non au calcul ultérieur d’une tangente pour un angle donné.

## Partie II — Approximation de l’angle et de sa tangente

On va maintenant garder la table fixe. L’idée est de retrancher au reste le plus grand angle disponible qui ne le dépasse pas. La variable importante pour la preuve comme pour l’algorithme est ce **reste**, et non la tangente elle-même.

**1. Construction de la suite $\bigl(\tan\theta_n\bigr)$**

### Q17
> [!INDICATION]
> Se donner le reste avant le prochain choix et lui appliquer la partition de Q10. Que faut-il vérifier sur le nouveau reste pour pouvoir recommencer ?

#### Solution

**II.1(a).** Au départ, on pose $h(0)=0$ et $r_0=\theta$. Supposons le reste $r_{n-1}$ déjà construit dans $[0,\pi/4[$. La partition de Q10 lui associe un unique indice $j\in\{1,\ldots,N+1\}$ tel que

$$\alpha_j\le r_{n-1}<\alpha_{j-1}.$$

On définit $h(n)=j$, puis $r_n=r_{n-1}-\alpha_j$. La borne de gauche permet la soustraction sans passer sous zéro. Puisque $\alpha_j\ge0$, le nouveau reste est au plus égal à l’ancien. On a donc encore $r_n\in[0,\pi/4[$.

Après $n-1$ choix, le reste est exactement

$$r_{n-1}=\theta-\sum_{i=1}^{n-1}\alpha_{h(i)}.$$

Au premier tour, la somme est vide. L’encadrement définissant $j$ est donc bien celui demandé à tous les rangs. On a à la fois **l’existence**, car le nouveau reste est toujours admissible, et **l’unicité**, car une fois les choix précédents fixés, la partition impose le suivant.

> [!METHODE]
> Pour justifier une construction par récurrence, montrer que chaque pas est déterminé ne suffit pas : il faut aussi montrer que son résultat vérifie l’hypothèse nécessaire au pas suivant.

### Q18
> [!INDICATION]
> Quand le reste diminue, un angle déjà écarté comme trop grand peut-il redevenir utilisable ? Pour l’arrêt, chercher le plus petit retrait strictement positif possible.

#### Solution

**II.1(b).** Si $h(n)=j$, on savait avant le retrait que $r_{n-1}<\alpha_{j-1}$. C’est encore vrai pour $r_n$, qui n’est pas plus grand. Aucun indice inférieur à $j$ ne peut donc être choisi au tour suivant, car il correspondrait à un angle au moins égal à $\alpha_{j-1}$. Ainsi $h(n+1)\ge h(n)$ ; cette croissance vaut aussi à partir de $h(0)=0$.

Chaque pas de rang positif pour lequel $h(n)\le N$ consomme au moins $\alpha_N$. S’il y a $q$ tels pas, alors $q\alpha_N\le\theta$, puisque le reste ne devient jamais négatif. Il ne peut y en avoir une infinité. Quand le reste est strictement inférieur à $\alpha_N$, le seul choix est $N+1$, qui retranche zéro et laisse le même reste pour toujours.

En notant $m$ le nombre de pas positifs, on a donc **$h(m)<N+1$, puis $h(n)=N+1$ pour tout $n\ge m+1$**. Si $\theta<\alpha_N$, le premier choix est déjà $N+1$ ; dans ce cas $m=0$ et la condition sur $h(m)$ est vérifiée par $h(0)=0$.

### Q19
> [!INDICATION]
> Garder l’indice courant après un retrait réussi. Ne passer à un angle plus petit que lorsqu’une comparaison a montré que l’angle courant est trop grand.

#### Solution

**II.1(c).** La croissance de $h$ permet de parcourir la table dans un seul sens. Voici le parcours, avec $r$ pour le reste et $s$ pour la somme des angles retenus :

```text
r ← θ
s ← 0
pour j de 1 à N :
    tant que r ≥ α[j] :
        r ← r − α[j]
        s ← s + α[j]
        émettre le couple (j, s)
```

Au moment d’un succès, tous les angles d’indice inférieur à $j$ sont trop grands : soit $j=1$ et $\alpha_0>\theta$, soit on les a déjà écartés, et le reste n’a pu que diminuer depuis. L’angle $\alpha_j$ est donc bien celui que prescrivait Q17. Le couple émis lors du $n$-ième succès est $(h(n),\theta_n)$.

Le programme n’émet pas la suite infinie des $N+1$ : après l’échec au niveau $N$, elle est connue. **Les seules opérations sur les réels sont les comparaisons, les soustractions et les additions.** Si on ne veut que les indices, on supprime $s$ et sa mise à jour.

**2. Propriétés de la suite $(\theta_n)$**

### Q20
> [!INDICATION]
> Examiner l’accroissement entre deux sommes partielles consécutives, de part et d’autre du dernier pas utile.

#### Solution

**II.2(a).** On a $\theta_0=0$ et $\theta_n=\sum_{i=1}^n\alpha_{h(i)}$ pour $n\ge1$. Jusqu’au rang $m$ inclus, chaque terme ajouté est strictement positif. Si $n<m$, la différence $\theta_m-\theta_n$ est donc une somme non vide de termes strictement positifs.

Après $m$, chaque terme ajouté vaut $\alpha_{N+1}=0$. On obtient ainsi

$$\boxed{\theta_n<\theta_m\ \text{pour }n<m,\qquad\theta_n=\theta_m\ \text{pour }n\ge m}$$

Lorsque $m=0$, seule la seconde assertion intervient.

### Q21
> [!INDICATION]
> Traduire le choix de l’indice au rang $m+1$ en un encadrement du reste, en prenant garde au décalage d’un rang.

#### Solution

**II.2(b).** L’indice $h(m+1)$ est choisi à partir du reste **après $m$ retraits**. Comme cet indice vaut $N+1$, l’intervalle qui contient $r_m$ est $[\alpha_{N+1},\alpha_N[$. Par définition du reste,

$$0\le\theta-\theta_m<\alpha_N.$$

En ajoutant $\theta_m$, cela donne

$$\boxed{\theta_m\le\theta<\theta_m+\alpha_N}$$

La première inégalité peut être une égalité : c’est le cas lorsque les angles retenus reconstituent exactement $\theta$.

### Q22
> [!INDICATION]
> Chercher une borne de la dérivée de la tangente sur le seul intervalle parcouru. Une fois les deux bornes sur la tangente obtenues, où placer la valeur renvoyée pour équilibrer les erreurs ?

#### Solution

**II.2(c).** Sur $[0,\pi/4]$, on a $0\le\tan x\le1$, donc $1+\tan^2x\le2$. Comme $\theta_m\le\theta$, la croissance de la tangente fixe le signe de la différence ; l’inégalité des accroissements finis en majore la taille :

$$0\le\tan\theta-\tan\theta_m\le2(\theta-\theta_m).$$

D’après Q21, l’erreur sur l’angle est **strictement** inférieure à $\alpha_N$. D’après Q12, cet angle élémentaire est au plus égal à $10^{-N}$. On en déduit l’intervalle certifié

$$\boxed{\tan\theta_m\le\tan\theta<\tan\theta_m+2\cdot10^{-N}}$$

En renvoyant $\tan\theta_m$ seul, on ne tirerait de ce raisonnement qu’une borne $2\cdot10^{-N}$ sur l’erreur. Le milieu de l’intervalle est $\tan\theta_m+10^{-N}$ ; tout point de l’intervalle est à distance au plus $10^{-N}$ de ce milieu. C’est donc la valeur approchée demandée.

> [!METHODE]
> Une erreur **unilatérale** est une information plus précise qu’une simple borne en valeur absolue. Ici, elle permet de diviser par deux la garantie d’erreur en décalant la réponse d’une quantité connue.

**3. Algorithme de calcul de $\tan\theta_m$**

### Q23
> [!INDICATION]
> Isoler le dernier terme dans la somme d’angles, puis utiliser la propriété qui a motivé la construction de la table.

#### Solution

**II.3(a).** Pour $1\le n\le m$, on a $\theta_n=\theta_{n-1}+\alpha_{h(n)}$. Le second angle est un angle positif de la table, si bien que $\tan(\alpha_{h(n)})=10^{-h(n)}=k_n$. La formule d’addition donne alors

$$\boxed{\tan\theta_n=\frac{\tan\theta_{n-1}+k_n}{1-k_n\tan\theta_{n-1}}}$$

Les angles restent dans le domaine voulu : en particulier, $0\le\theta_{n-1}\le\theta<\pi/4$. Sa tangente est strictement inférieure à $1$, et $k_n\le1/10$. Le dénominateur est donc strictement positif.

> [!PIEGE]
> La formule n’est demandée que pour les pas utiles. À l’indice de fin $N+1$, on a imposé $\alpha_{N+1}=0$ ; sa tangente n’est pas $10^{-(N+1)}$.

### Q24
> [!INDICATION]
> Écrire l’ancienne tangente comme une fraction et chasser son dénominateur à la fois en haut et en bas de la formule d’addition. Contrôler que le nouveau dénominateur ne peut pas s’annuler.

#### Solution

**II.3(b).** Au départ, $(a_0,b_0)=(1,0)$, donc $\tan\theta_0=b_0/a_0$. Montrons par récurrence que le quotient représente la tangente et que $a_n$ reste strictement positif.

Au rang $n-1$, supposons ces deux propriétés acquises. La mise à jour de la première coordonnée se réécrit

$$a_n=a_{n-1}\bigl(1-k_n\tan\theta_{n-1}\bigr).$$

Les deux facteurs sont positifs, le second d’après Q23. On peut donc former le nouveau quotient. En divisant en haut et en bas par $a_{n-1}$, il vient

$$
\begin{aligned}
\frac{b_n}{a_n}
&=\frac{k_na_{n-1}+b_{n-1}}{a_{n-1}-k_nb_{n-1}}\\
&=\frac{k_n+\tan\theta_{n-1}}{1-k_n\tan\theta_{n-1}}\\
&=\tan\theta_n.
\end{aligned}
$$

Cela établit **$a_n>0$ et $\tan\theta_n=b_n/a_n$ pour tout $0\le n\le m$**.

### Q25
> [!INDICATION]
> Distinguer la justification par un quotient de ce qu’il faut réellement calculer à chaque tour. Faire l’inventaire des opérations d’une mise à jour du couple.

#### Solution

**II.3(c).** Les indices étant connus, le calcul à chaque pas est

$$(a,b)\longleftarrow(a-k_nb,\ b+k_na),$$

avec les **anciennes** valeurs de $a$ et $b$ dans les deux expressions de droite. On forme deux produits par $k_n$, donc par une puissance de $10$, et l’on effectue une soustraction et une addition. Aucune division n’est nécessaire pour conserver le couple.

Il y a $m$ mises à jour. On forme seulement à la fin le quotient $b_m/a_m$. En appliquant la récurrence telle qu’elle est écrite, cela donne **$2m$ multiplications par des puissances de $10$, $2m$ additions et une division** pour calculer $\tan\theta_m$.

> [!METHODE]
> Garder séparément le numérateur et le dénominateur permet de différer les divisions. Dans une mise en œuvre, une mise à jour simultanée ou une variable temporaire évite d’écraser $a$ avant le calcul de la seconde coordonnée.

## Partie III — Complexité de l’algorithme

Il faut maintenant compter deux choses : les **pas acceptés**, qui font progresser la somme d’angles, et les **essais refusés**, qui font progresser dans la table. On compte les opérations sur les réels ; on ne compte ni la préparation de la table ni la gestion des indices entiers de boucle.

**1. Nombre d’occurrences de chaque angle**

### Q26
> [!INDICATION]
> Classer les rangs utiles d’après la valeur de l’indice émis. Quels rangs ne figurent dans aucune de ces classes ?

#### Solution

**III.1(a).** Aux rangs $1,\ldots,m$, chaque valeur de $h$ est comprise entre $1$ et $N$. Pour chaque $k$ dans cet ensemble, $X_k$ compte exactement la classe des rangs ayant donné $k$. Ces classes sont disjointes. Les rangs à partir de $m+1$ ne sont pas comptés, car ils correspondent tous à $N+1$ ; le rang $0$ n’intervient pas non plus. Par conséquent,

$$\boxed{m=X_1+\cdots+X_N}$$

### Q27
> [!INDICATION]
> Au premier niveau, relier le nombre de retraits possibles à l’encadrement qui caractérise la partie entière. Pour le majorer, utiliser la comparaison particulière entre les deux premiers angles de la table.

#### Solution

**III.1(b).** On part de $\theta$ et l’on retranche $\alpha_1$ aussi longtemps que le reste est au moins égal à $\alpha_1$. Il en reste à la fin une quantité positive ou nulle, mais insuffisante pour un retrait de plus. Cela se traduit par

$$X_1\alpha_1\le\theta<(X_1+1)\alpha_1.$$

Après division par $\alpha_1>0$, on reconnaît la caractérisation de la partie entière, notée $\operatorname{Int}$ dans le sujet :

$$\boxed{X_1=\left\lfloor\frac{\theta}{\alpha_1}\right\rfloor}$$

Comme $\theta<\alpha_0$ et $\alpha_0<8\alpha_1$ d’après Q15, le quotient est strictement inférieur à $8$. **L’entier $X_1$ est donc au plus égal à $7$.**

### Q28
> [!INDICATION]
> Pour reprendre le raisonnement au niveau $k$, remplacer l’angle initial par ce qu’ont laissé les niveaux précédents. Quel test vient d’échouer au niveau $k-1$ ?

#### Solution

**III.1(c).** Pour $2\le k\le N$, posons

$$s_{k-1}=\theta-\sum_{j=1}^{k-1}X_j\alpha_j.$$

Cette quantité est le reste après **tous** les retraits aux niveaux $1$ à $k-1$. Le test au niveau $k-1$ a fini par échouer, donc $0\le s_{k-1}<\alpha_{k-1}$. Cela est vrai même si aucun angle de ce niveau n’a été accepté.

Au niveau $k$, les $X_k$ retraits donnent à leur tour

$$X_k\alpha_k\le s_{k-1}<(X_k+1)\alpha_k.$$

Ainsi,

$$\boxed{X_k=\left\lfloor\frac{\theta-\sum_{j=1}^{k-1}X_j\alpha_j}{\alpha_k}\right\rfloor}$$

Pour borner cette partie entière, il suffit de remarquer que $s_{k-1}<\alpha_{k-1}$ et que (3) donne $\alpha_{k-1}<10\alpha_k$. Le quotient est strictement inférieur à $10$ : **$X_k\le9$**.

> [!PIEGE]
> Le reste après le traitement du niveau $k-1$ n’est pas en général le reste après $k-1$ pas. Un même niveau peut être utilisé plusieurs fois, ou pas du tout.

### Q29
> [!INDICATION]
> Sommer les bornes sur les effectifs en gardant à part le premier niveau.

#### Solution

**III.1(d).** Le premier effectif est au plus égal à $7$ et les $N-1$ autres sont chacun au plus égaux à $9$. En utilisant la somme exacte de Q26,

$$m\le7+9(N-1).$$

Ainsi **$m\le9N-2$**, y compris pour $N=1$, où seul le premier niveau existe. Cette borne est uniforme en l’angle d’entrée ; elle ne suppose pas qu’une même entrée maximise simultanément tous les effectifs.

**2. Complexité de la détermination des indices**

### Q30
> [!INDICATION]
> À un niveau donné, compter séparément les comparaisons qui déclenchent un retrait et celle qui permet de quitter ce niveau.

#### Solution

**III.2(a).** Reprenons le parcours de Q19. Pour le niveau $k$, chaque réponse vraie au test $r\ge\alpha_k$ donne exactement une occurrence de $k$, soit $X_k$ succès. Il y a ensuite une réponse fausse : elle fait passer au niveau suivant ou, si $k=N$, termine l’algorithme. En particulier, un niveau inutilisé coûte encore un test.

En sommant sur les $N$ niveaux, on trouve

$$T_N=\sum_{k=1}^N(X_k+1)=m+N.$$

La borne de Q29 donne donc

$$\boxed{T_N\le10N-2}$$

Il n’y a pas de test supplémentaire contre $\alpha_{N+1}=0$ : l’échec contre $\alpha_N$ suffit pour connaître la suite des indices.

### Q31
> [!INDICATION]
> La question porte ici sur les indices seuls. Identifier la variable réelle qu’il faut absolument mettre à jour et les tours où sa valeur change.

#### Solution

**III.2(b).** Pour émettre les $h(n)$, il suffit de garder le reste $r$. À chaque succès on le remplace par $r-\alpha_k$, pour le prix d’une addition au sens de l’énoncé. En cas d’échec on passe à l’indice suivant sans modifier de réel. Le coût exact du parcours par le reste est donc

$$\boxed{A_N=\sum_{k=1}^{N}X_k=m\le9N-2}$$

> [!METHODE]
> Un compte exact s’attache à une mise en œuvre. Si l’on formait plutôt une somme candidate $\theta_{n-1}+\alpha_k$ pour la comparer à $\theta$, on pourrait garder cette somme en cas de succès, mais on l’aurait calculée même en cas d’échec. Cette variante ferait une addition par test. Comparer directement le reste évite les additions des essais refusés.

**3. Coût total pour la valeur approchée de $\tan\theta$**

### Q32
> [!INDICATION]
> Une fois les indices déterminés, vérifier si les formules sur le couple ou la correction finale exigent encore un test sur des réels.

#### Solution

**III.3(a).** Le parcours de la table est la seule étape qui compare des réels. La positivité de $a_m$ est démontrée, il n’est donc pas nécessaire de la tester avant de diviser. Le total reste $m+N$, d’où **au plus $10N-2$ comparaisons** pour toute entrée admissible.

### Q33
> [!INDICATION]
> Distinguer le calcul des indices, celui de la tangente de l’angle approché et celui de la valeur effectivement renvoyée.

#### Solution

**III.3(b).** La détermination des indices coûte $m$ soustractions. Le calcul des $m$ couples coûte $2m$ additions, soustractions comprises. Il reste une opération : au quotient $b_m/a_m$, il faut **ajouter $10^{-N}$** pour centrer l’intervalle d’erreur comme en Q22.

Le total est donc $3m+1$. En utilisant $m\le9N-2$, on obtient

$$\boxed{3m+1\le27N-5\ \text{additions}}$$

### Q34
> [!INDICATION]
> Relever les opérations utilisant effectivement un facteur décimal. Ne pas confondre la lecture d’une constante déjà connue avec une multiplication.

#### Solution

**III.3(c).** Les tests sur les angles et les soustractions sur le reste n’exigent aucun produit. En revanche, chaque mise à jour de la fraction utilise la puissance $10^{-h(n)}$ pour multiplier chacune des deux anciennes coordonnées. Le nombre de ces produits est $2m$. Ainsi le calcul nécessite

$$\boxed{\text{au plus }18N-4\text{ multiplications par des puissances de }10}$$

La constante $10^{-N}$ du centrage est ajoutée au résultat, elle ne le multiplie pas.

### Q35
> [!INDICATION]
> Les parties entières de Q27 et Q28 sont-elles évaluées par le programme, ou servent-elles uniquement à démontrer des bornes ?

#### Solution

**III.3(d).** Les parties entières décrivent le nombre de passages dans les boucles. L’algorithme ne calcule pas les quotients qui figurent dans leurs expressions. De même, l’identité $\tan\theta_n=b_n/a_n$ justifie la récurrence mais n’impose pas d’évaluer chaque fraction intermédiaire.

La seule division à effectuer est celle de $b_m$ par $a_m$ : **le majorant uniforme est $1$**. Pour $m=0$, le quotient est même connu d’avance, puisqu’il vaut $0/1$.

## Bilan

Trois méthodes se retrouvent dans ce problème :

- **Passer d’une identité exacte à une précision numérique.** La somme géométrique finie donne un reste intégral contrôlé. C’est ce contrôle, et non le seul aspect du polynôme, qui autorise le choix du rang de troncature.
- **Raisonner sur le reste d’une construction.** L’invariant $r_n=\theta-\theta_n\ge0$ explique le sens des tests. La borne d’arrêt $r_m<\alpha_N$ se transfère à la tangente par une borne sur sa dérivée, puis le centrage donne la précision $10^{-N}$.
- **Compter ce que le programme fait réellement.** Un pas accepté impose un retrait et une mise à jour du couple ; un niveau abandonné impose un test échoué. La preuve utilise des quotients, mais le programme n’en évalue qu’un.

Le résultat final est **$b_m/a_m+10^{-N}$ à $10^{-N}$ près**, en un nombre d’opérations sur les réels linéaire en $N$, une fois la table préparée.
