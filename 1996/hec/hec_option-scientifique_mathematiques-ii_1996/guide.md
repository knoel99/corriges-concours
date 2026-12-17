# HEC Option scientifique — Mathématiques II 1996 · Corrigé guidé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | GPT-6.2 Astra | max · vitesse non renseignée | non renseignée | — |

## Présentation du sujet

Un banquier peut accepter le cours du jour ou attendre, mais il ne pourra ni revenir à un cours passé ni refuser le cours du dernier jour. Comment mesurer l'intérêt d'attendre ? L'épreuve prend pour critère **l'espérance du gain**. Elle distingue deux modèles pour les cours : une grille finie de valeurs équiprobables et l'intervalle continu $[0,1]$ muni de la loi uniforme.

- **Préliminaire** : calculer les termes d'une suite, prouver sa convergence, puis mesurer sa distance à la limite. La difficulté est le passage d'un encadrement des accroissements à un équivalent.
- **Partie I** : pour chacun des trois seuils $0$, $1/2$ et $1$, identifier l'événement qui donne telle valeur du gain. Les outils sont l'indépendance, les sommes géométriques et l'espérance d'une variable discrète.
- **Partie II** : passer de la description d'un événement à une fonction de répartition, puis à une densité. La dernière stratégie demande de relier le problème à $n+1$ jours au problème à $n$ jours : c'est ici que le préliminaire reprend son sens.

**Organisation possible des quatre heures.** Consacrer environ 45 minutes au préliminaire, 65 minutes à la partie I, 110 minutes à la partie II et 20 minutes aux vérifications. Une difficulté sur l'équivalent ne doit pas empêcher d'aborder les probabilités. Les premières stratégies et les questions à un ou deux tirages donnent des résultats simples qui serviront de contrôles.

## Préliminaire

Pour une suite définie par itération, il y a trois questions distinctes : dans quel intervalle restent les termes ? Dans quel sens varient-ils ? À quelle vitesse approchent-ils leur limite ? Les deux premières se traitent ici avec la fonction $h$ ; la troisième demande un changement de suite.

### Q1
> [!INDICATION]
> Au moment de chaque affichage, savoir quel indice correspond à la valeur mémorisée. Une seule variable réelle suffit.

#### Solution

**1.a.** On initialise la variable avec le premier terme. Une façon d'éviter tout décalage est d'afficher celui-ci avant la boucle et de ne faire entrer dans la boucle que les rangs suivants.

```pascal
program SuiteU;
var
  n: integer;
  u: double;
begin
  u := 0.5;
  writeln(1:3, ' ', u:0:10);
  for n := 2 to 100 do
  begin
    u := (1.0 + u*u) / 2.0;
    writeln(n:3, ' ', u:0:10);
  end;
end.
```

Au début du passage de rang `n`, `u` contient le terme précédent. Le membre de droite de l'affectation est calculé avec cette ancienne valeur ; c'est donc bien le terme de rang `n` qui est affiché.

### Q2
> [!INDICATION]
> Compter les mises à jour, et non le nombre de termes affichés. Conserver les décimales internes de la calculatrice.

#### Solution

**1.b.** Le premier terme est fourni. Pour aller de $u_1$ à $u_{100}$, on applique donc $99$ fois $x\mapsto (1+x^2)/2$. Le résultat numérique est

$$\boxed{u_{100}\simeq 0{,}9812084403}$$

L'arrondi à quatre décimales est $0{,}9812$. On peut contrôler le début du calcul avec $u_2=0{,}625$.

> [!PIEGE]
> Arrondir après chaque mise à jour modifie la récurrence. Lorsque les termes sont proches de $1$, l'incrément devient petit : un arrondi intermédiaire peut même donner l'impression que la suite ne varie plus.

### Q3
> [!INDICATION]
> Étudier les variations de $h$ ne suffit pas à comparer un terme au suivant. Comparer aussi $h(x)$ à $x$.

#### Solution

**2.a.** Sur $[0,1]$, on a $h'(x)=x$. La dérivée est strictement positive sur $]0,1]$, donc $h$ est strictement croissante sur tout l'intervalle. Elle est convexe puisque $h''(x)=1$. Les valeurs aux bornes sont $h(0)=1/2$ et $h(1)=1$ ; l'image de l'intervalle est donc $[1/2,1]$.

Pour situer le graphe par rapport à la diagonale, on calcule

$$
\begin{aligned}
h(x)-x&=\frac{1+x^2-2x}{2}\\
&=\boxed{\frac{(1-x)^2}{2}}.
\end{aligned}
$$

Ainsi $h(x)>x$ pour $x<1$ dans l'intervalle étudié. Le graphe touche la diagonale en $1$, qui est l'unique point fixe.

### Q4
> [!INDICATION]
> Construire un intervalle stable dont la borne supérieure est exclue, puis employer la comparaison avec la diagonale.

#### Solution

**2.b.** Si $0\le x<1$, alors $1/2\le h(x)<1$. Comme le premier terme appartient à $[1/2,1[$, la relation $u_{n+1}=h(u_n)$ laisse tous les termes dans cet intervalle. On sait maintenant que $u_n$ n'est jamais le point fixe. D'où

$$u_{n+1}-u_n=\frac{(1-u_n)^2}{2}>0.$$

La suite est **strictement croissante**.

> [!METHODE]
> Le signe de $h'$ compare $h(x)$ à $h(y)$ lorsque $x<y$. Le signe de $h(x)-x$ compare directement deux termes successifs de l'itération. Ce ne sont pas les mêmes comparaisons.

### Q5
> [!INDICATION]
> Justifier d'abord l'existence d'une limite. L'équation de point fixe permettra ensuite de l'identifier.

#### Solution

**2.c.** La croissance et la majoration par $1$ assurent la convergence. Notons $\ell$ la limite. La suite décalée $(u_{n+1})$ a la même limite, et $h$ est continue. Le passage à la limite dans la récurrence donne donc $\ell=h(\ell)$. Le seul point fixe trouvé en 2.a étant $1$,

$$\boxed{u_n\longrightarrow1}$$

L'équation $\ell=h(\ell)$ seule n'aurait pas prouvé que la suite converge.

### Q6
> [!INDICATION]
> Réécrire la récurrence en remplaçant $u_n$ par $1-v_n$. Factoriser avant de prendre les inverses.

> [!INDICATION]
> Pour passer d'un accroissement minoré à une minoration du terme général, sommer à partir de la valeur initiale.

#### Solution

**3.a.** La suite $v_n=1-u_n$ est strictement positive et tend vers zéro. En développant le carré de $1-v_n$, on obtient

$$
\begin{aligned}
v_{n+1}&=1-\frac{1+(1-v_n)^2}{2}\\
&=v_n\left(1-\frac{v_n}{2}\right).
\end{aligned}
$$

La différence $v_n-v_{n+1}$ vaut $v_n^2/2$. Par conséquent,

$$
\begin{aligned}
\frac1{v_{n+1}}-\frac1{v_n}
&=\frac{v_n^2/2}{v_n^2(1-v_n/2)}\\
&=\boxed{\frac1{2-v_n}}.
\end{aligned}
$$

Cet accroissement est au moins $1/2$. Entre les rangs $1$ et $n$, il y a $n-1$ accroissements. En partant de $1/v_1=2$, on trouve

$$\boxed{\frac1{v_n}\ge 2+\frac{n-1}{2}=\frac{n+3}{2}}$$

> [!METHODE]
> Pourquoi l'inverse ? La diminution de $v_n$ est proportionnelle à $v_n^2$. La différence des inverses fait apparaître au dénominateur $v_n v_{n+1}$, de même ordre que ce carré. On obtient des accroissements qui ne tendent plus vers zéro.

### Q7
> [!INDICATION]
> Mettre la différence des deux expressions en $x$ au même dénominateur. Pour utiliser le résultat en $v_n$, la question précédente fournit déjà un majorant de $v_n$.

> [!INDICATION]
> Sur $[k-1,k]$, comparer l'intégrale de $1/x$ à l'aire du rectangle de hauteur $1/k$. Avant de sommer, repérer les premier et dernier indices.

#### Solution

**3.b.** Le dénominateur $2-x$ est positif sur $[0,1]$, et

$$\frac12+\frac x2-\frac1{2-x}=\frac{x(1-x)}{2(2-x)}.$$

Le numérateur est positif ou nul : on a bien $1/(2-x)\le (1+x)/2$, avec égalité en $0$ et en $1$. Pour $x=v_n$, le résultat de 3.a fournit alors

$$
\begin{aligned}
\frac1{v_{n+1}}-\frac1{v_n}
&\le\frac12+\frac{v_n}{2}\\
&\le\frac12+\frac1{n+3}.
\end{aligned}
$$

La correction au terme constant est donc majorée par un terme de type harmonique. Pour $k\ge2$, on a $1/x>1/k$ sur $[k-1,k[$. L'intégration, puis la somme sur les intervalles consécutifs, donnent

$$\sum_{k=2}^n\frac1k<\int_1^n\frac{dx}{x}=\ln n.$$

Il reste à appliquer ce résultat avec les indices qui apparaissent réellement. La somme des $1/(k+3)$ pour $1\le k\le n-1$ commence à $1/4$ et s'arrête à $1/(n+2)$. Ainsi,

$$
\begin{aligned}
\frac1{v_n}
&\le 2+\frac{n-1}{2}+\sum_{j=4}^{n+2}\frac1j\\
&=\frac{n+3}{2}-\frac12-\frac13+\sum_{j=2}^{n+2}\frac1j\\
&<\frac{n+2}{2}-\frac13+\ln(n+2).
\end{aligned}
$$

Cela entraîne la borne demandée :

$$\boxed{\frac1{v_n}<\frac{n+2}{2}+\ln(n+2)}$$

La somme qui commence à $j=4$ est vide si $n=1$ ; la borne reste valable.

### Q8
> [!INDICATION]
> Les deux bornes de $1/v_n$ ont le même terme dominant. Choisir la division qui le fait apparaître.

#### Solution

**3.c.** Divisons les bornes par $n$ :

$$\frac{n+3}{2n}\le\frac1{nv_n}<\frac{n+2}{2n}+\frac{\ln(n+2)}n.$$

Le logarithme est négligeable devant $n$. Les deux côtés tendent donc vers $1/2$. Cette limite n'étant pas nulle, on peut prendre les inverses : $nv_n\to2$, ce qui signifie

$$\boxed{1-u_n=v_n\sim\frac2n}$$

Ce résultat mesure une distance à la limite ; dire seulement que $u_n\sim1$ ne donnerait aucune information sur cette distance.

## Partie I — Exemples d'expériences aléatoires discrètes

La grille contient $r+1$ valeurs, de $0$ à $1$, et non $r$. Pour décrire les ventes, posons $A_k(b)=\bigcap_{i=1}^k\{X_i<b\}$ et $A_0(b)=\Omega$. **Rappel de cours :** l'indépendance permet de multiplier les probabilités portant sur des tirages différents ; c'est la disjonction des événements, et non leur indépendance, qui permet ensuite d'additionner les probabilités des différents rangs de vente.

### Q9
> [!INDICATION]
> Que devient la règle d'arrêt lorsque même la plus petite valeur de la grille atteint le premier seuil ?

#### Solution

**I.1. Première stratégie.** Le cours $X_1$ est toujours supérieur ou égal à $0$. La vente a donc lieu au premier tirage pour tout horizon et $G_n=X_1$. Par équiprobabilité,

$$
\begin{aligned}
g_n&=\frac1{r+1}\sum_{j=0}^r\frac jr\\
&=\frac{r(r+1)}{2r(r+1)}\\
&=\boxed{\frac12}.
\end{aligned}
$$

On retrouve cette moyenne par symétrie : les cours $j/r$ et $(r-j)/r$ ont pour demi-somme $1/2$.

### Q10
> [!INDICATION]
> Écrire $r$ sous la forme $2m+1$ et repérer les deux points de la grille qui encadrent le seuil.

#### Solution

**I.2.a. Deuxième stratégie.** Pour $r=2m+1$, l'inégalité $j/r<1/2$ équivaut à $j\le m$. Les $m+1$ indices $0,\ldots,m$ conviennent, sur $2m+2$ au total. Donc

$$\boxed{\mathbb P(X_1<1/2)=\frac12}$$

L'imparité de $r$ garantit que le seuil lui-même n'est pas sur la grille.

### Q11
> [!INDICATION]
> Une petite valeur et une grande valeur peuvent-elles être obtenues aux mêmes jours ? Traiter séparément les deux moitiés de la grille.

> [!INDICATION]
> Pour vendre au jour $k$, ne rien imposer aux jours qui suivent $k$. En revanche, décrire précisément tous les refus qui le précèdent.

#### Solution

**I.2.b.** Prenons d'abord $0\le j\le m$. Le cours $j/r$ serait refusé avant le dernier jour. Pour qu'il soit le gain, toutes les tentatives précédentes doivent donc avoir échoué, et le dernier cours doit être exactement $j/r$. Cela s'écrit

$$\{G_n=j/r\}=A_{n-1}(1/2)\cap\{X_n=j/r\}.$$

Les $n-1$ refus ont probabilité $2^{1-n}$ et le dernier tirage est indépendant d'eux. La probabilité du gain considéré est donc $2^{1-n}/(r+1)$.

Prenons maintenant $m+1\le j\le r$. Ce cours sera accepté à n'importe quel rang, y compris au dernier. L'événement cherché est

$$\{G_n=j/r\}=\bigcup_{k=1}^n\bigl(A_{k-1}(1/2)\cap\{X_k=j/r\}\bigr).$$

Les événements sont incompatibles deux à deux : une vente au rang $k$ exclut un refus à ce même rang, nécessaire pour vendre plus tard. On peut donc sommer :

$$
\begin{aligned}
\mathbb P(G_n=j/r)
&=\frac1{r+1}\sum_{k=1}^n(1/2)^{k-1}\\
&=\frac{2}{r+1}(1-2^{-n}).
\end{aligned}
$$

La **loi complète** comporte donc deux masses par point : $\frac{2}{r+1}2^{-n}$ dans la moitié basse et $\frac{2}{r+1}(1-2^{-n})$ dans la moitié haute. Chaque moitié ayant $(r+1)/2$ points, la somme des probabilités est bien $1$.

> [!PIEGE]
> Le gain n'est pas le maximum de toutes les observations : si une offre est acceptée aujourd'hui, un cours plus élevé demain ne changera pas le gain.

### Q12
> [!INDICATION]
> Au lieu de développer deux sommes d'entiers, chercher la moyenne dans chaque demi-grille et la probabilité totale de cette demi-grille.

> [!INDICATION]
> Dans une limite, préciser ce qui reste fixé : le nombre de jours ou la finesse de la grille.

#### Solution

**I.2.c.** Le gain est uniforme conditionnellement à chacune des deux moitiés. Dans la moitié basse, sa moyenne est la demi-somme de $0$ et de $m/r$, soit $L=(r-1)/(4r)$. Dans la moitié haute, les extrémités sont $(m+1)/r$ et $1$, d'où $H=(3r+1)/(4r)$.

La probabilité totale de la moitié basse vaut $2^{-n}$. En pondérant les deux moyennes,

$$
\begin{aligned}
g_n&=H-(H-L)2^{-n}\\
&=\boxed{\frac{3r+1}{4r}-\frac{r+1}{2r}\,2^{-n}}.
\end{aligned}
$$

Le coefficient de $2^{-n}$ que l'on retranche est positif ; l'espérance augmente donc strictement avec $n$. À **grille fixée**, elle tend vers

$$\boxed{H=\frac{3r+1}{4r}}$$

En effet, on finit avec une probabilité tendant vers $1$ par accepter un cours de la moitié haute avant la vente forcée. Rien dans la règle ne privilégie le plus grand des cours de cette moitié : sa **moyenne**, et non son maximum, est la limite naturelle.

À **horizon fixé**, on fait au contraire varier $r$. La moyenne de la moitié haute tend vers $3/4$, celle de la moitié basse vers $1/4$, et leurs poids ne changent pas. Il vient

$$\boxed{\lim_{r\to\infty}g_n=\frac34-\frac1{2^{n+1}}}$$

### Q13
> [!INDICATION]
> Pour un gain strictement inférieur à $1$, reconnaître de nouveau une vente forcée. Pour le gain égal à $1$, passer par l'événement contraire.

#### Solution

**I.3.a. Troisième stratégie.** La probabilité de manquer la valeur $1$ à un tirage est $q=r/(r+1)$. Pour $0\le j<r$, il faut manquer $1$ aux $n-1$ premiers tirages puis obtenir $j/r$ au dernier :

$$\{G_n=j/r\}=A_{n-1}(1)\cap\{X_n=j/r\}.$$

Sa probabilité est $q^{n-1}/(r+1)$. Pour le dernier point de la grille, on peut observer que ne pas gagner $1$ exige de le manquer **aux $n$ tirages**, dernier compris. Ainsi,

$$
\mathbb P(G_n=j/r)=
\begin{cases}
q^{n-1}/(r+1),&0\le j<r,\\
1-q^n,&j=r.
\end{cases}
$$

Ces formules redonnent la loi uniforme de départ si $n=1$.

### Q14
> [!INDICATION]
> Pour l'espérance, séparer « la vente a déjà eu lieu avant le dernier jour » et « le dernier jour est atteint ». Dans le second cas, quelle est la loi du dernier cours ?

#### Solution

**I.3.b.** Avec probabilité $1-q^{n-1}$, on a vendu avant le jour $n$, nécessairement au prix $1$. Avec probabilité $q^{n-1}$, on atteint le dernier jour. Son cours, indépendant des refus passés, a encore pour moyenne $1/2$. Par suite,

$$
\begin{aligned}
g_n&=(1-q^{n-1})+\frac12q^{n-1}\\
&=\boxed{1-\frac12\left(\frac r{r+1}\right)^{n-1}}.
\end{aligned}
$$

À $r$ fixé, la puissance de $q$ décroît strictement vers zéro. La suite des espérances est donc **strictement croissante vers $1$**. La prévision repose sur la probabilité *positive*, à chaque tentative, d'obtenir exactement $1$.

Si $n$ est fixé et si $r$ augmente, cette probabilité de succès à un tirage, $1/(r+1)$, tend vers zéro. On arrive au dernier jour avec une probabilité tendant vers $1$. La formule confirme alors **$g_n\to1/2$**.

> [!PIEGE]
> « Atteindre le dernier jour » a pour probabilité $q^{n-1}$, tandis que « ne pas gagner $1$ » a pour probabilité $q^n$. Le dernier cours peut encore être $1$ même si la vente y est forcée.

### Q15
> [!INDICATION]
> Tester d'abord un horizon de deux jours, puis un horizon très long sur la même grille. Les deux comparaisons vont-elles dans le même sens ?

#### Solution

**I.4. Comparaison.** Pour $n=1$, il n'y a aucune décision : les trois espérances sont identiques. Pour $n>1$, les stratégies à seuil $1/2$ et à seuil $1$ ont toutes deux une espérance strictement supérieure aux $1/2$ de la vente immédiate, d'après leurs croissances strictes.

Pour départager les deux stratégies d'attente, considérons $n=2$. En notant les stratégies par des exposants entre parenthèses, on calcule

$$
\begin{aligned}
g_2^{(2)}-g_2^{(3)}
&=\frac{r+1}{8r}-\frac1{2(r+1)}\\
&=\frac{(r-1)^2}{8r(r+1)}>0.
\end{aligned}
$$

Avec une seule autre offre disponible, refuser tous les cours sauf $1$ est trop exigeant. Mais si l'on garde la grille fixe et que l'on augmente $n$, la stratégie 3 finit par dépasser la stratégie 2 : leurs limites sont respectivement $1$ et $(3r+1)/(4r)$.

Enfin, à $n\ge2$ fixé, une grille très fine favorise le seuil $1/2$ : une moitié des points vérifie ce seuil, alors qu'un seul point vérifie le seuil $1$. Les limites calculées en I.2.c et I.3.b confirment cette comparaison. **Il n'existe pas de classement unique des deux stratégies d'attente indépendamment de $n$ et de $r$.**

## Partie II — Exemples d'expériences aléatoires continues

Pour une loi uniforme sur $[0,1]$, la probabilité d'un intervalle inclus dans $[0,1]$ est sa longueur. **Rappel de cours :** une fonction de répartition continue, affine sur un nombre fini d'intervalles, est l'intégrale d'une densité constante par morceaux. Les valeurs d'une densité en des points isolés ne modifient pas la loi.

### Q16
> [!INDICATION]
> Intégrer la densité jusqu'à $t$ en tenant compte de son support. Une fonction de répartition est définie sur toute la droite réelle.

#### Solution

**II.1.** Avec un seul tirage, $G_1=X_1$. Pour $t$ compris entre $0$ et $1$, la probabilité de $\{X_1\le t\}$ est la longueur de $[0,t]$. À gauche du support elle est nulle ; à droite elle vaut $1$. Ainsi,

$$
F_1(t)=
\begin{cases}
0,&t<0,\\
t,&0\le t<1,\\
1,&t\ge1.
\end{cases}
$$

### Q17
> [!INDICATION]
> Examiner la décision au premier jour avant de chercher une loi dépendant de $n$.

#### Solution

**II.2. Première stratégie.** Dès le premier jour, $X_1\ge0$ presque sûrement. Le vendeur ne poursuit donc pas les tirages et la loi de $G_n$ est celle de $X_1$. Son espérance est

$$\boxed{g_n=\int_0^1 t\,dt=\frac12}$$

Cette valeur servira de référence pour mesurer le bénéfice des stratégies d'attente.

### Q18
> [!INDICATION]
> Si $t$ est en dessous du seuil, comment un cours aussi bas peut-il devenir le gain ? Si $t$ est au-dessus du seuil, chercher plutôt les ventes dont le cours dépasse $t$.

> [!INDICATION]
> Dans le second cas, sommer les probabilités par jour de vente. Avant de dériver, vérifier le raccordement des deux expressions de la fonction de répartition.

#### Solution

**II.3.a. Deuxième stratégie.** Fixons le seuil $a\in[0,1[$. Toutes les valeurs possibles du gain appartiennent à $[0,1]$ : pour $t<0$, $F_n(t)=0$, et pour $t\ge1$, $F_n(t)=1$.

**En dessous du seuil**, soit $0\le t<a$. Un prix au plus égal à $t$ serait refusé un jour où la décision reste libre. Il faut donc atteindre la vente forcée, puis tirer un cours au plus égal à $t$ :

$$\{G_n\le t\}=A_{n-1}(a)\cap\{X_n\le t\}.$$

Chaque refus a pour probabilité $a$ ; le dernier événement est indépendant des refus et a pour probabilité $t$. D'où

$$F_n(t)=a^{n-1}t.$$

**À partir du seuil**, soit $a\le t<1$. Pour gagner plus de $t$ au rang $k$, il faut avoir tout refusé avant $k$ et observer $X_k>t$. Ce dernier cours atteint automatiquement le seuil. Ainsi,

$$\{G_n>t\}=\bigcup_{k=1}^n\bigl(A_{k-1}(a)\cap\{X_k>t\}\bigr).$$

Il s'agit d'une union disjointe. Chaque terme a pour probabilité $a^{k-1}(1-t)$ ; le terme $k=1$ correspond à un produit vide de probabilités de refus. Par complémentarité,

$$
\begin{aligned}
F_n(t)&=1-(1-t)\sum_{k=1}^n a^{k-1}\\
&=1-(1-t)\frac{1-a^n}{1-a}.
\end{aligned}
$$

Au point $a$, la seconde formule donne $1-(1-a^n)=a^n$, valeur atteinte aussi par prolongement de la première. Les raccordements en $0$ et $1$ sont également continus. La fonction est affine par morceaux ; ses pentes donnent une densité :

$$
f_n(t)=
\begin{cases}
a^{n-1},&0\le t<a,\\[2pt]
\dfrac{1-a^n}{1-a},&a\le t\le1,\\
0,&\text{sinon}.
\end{cases}
$$

Vérification : la masse de l'intervalle bas est $a^n$, celle de l'intervalle haut est $1-a^n$. Pour $a=0$, l'intervalle bas est vide et la densité est simplement uniforme. Pour $n=1$, on retrouve aussi la densité uniforme, l'exposant zéro correspondant au produit vide.

> [!PIEGE]
> Dans l'événement de vente au rang $k$, les cours antérieurs doivent être **inférieurs à $a$**, pas seulement inférieurs à $t$. Un cours antérieur entre $a$ et $t$ aurait déjà déclenché la vente.

### Q19
> [!INDICATION]
> Intégrer $t f_n(t)$ sur les deux morceaux. Pour la limite, distinguer la loi d'une offre acceptée au seuil et celle d'une offre prise par obligation au dernier jour.

#### Solution

**II.3.b.** La variable est bornée, donc son espérance existe. En utilisant la densité précédente, on obtient

$$
\begin{aligned}
g_n
&=a^{n-1}\int_0^a t\,dt+\frac{1-a^n}{1-a}\int_a^1 t\,dt\\
&=\frac{a^{n+1}}2+\frac{(1-a^n)(1+a)}2\\
&=\boxed{\frac{1+a-a^n}{2}}.
\end{aligned}
$$

À seuil inchangé, le bénéfice d'un tirage disponible supplémentaire est

$$g_{n+1}-g_n=\frac{a^n(1-a)}2.$$

Il est strictement positif si $0<a<1$ ; pour $a=0$, on n'utilise jamais ce jour supplémentaire et la suite est constante. Comme $a^n\to0$,

$$\boxed{g_n\longrightarrow\frac{1+a}{2}}$$

Ce résultat s'interprète sans intégrale : la probabilité d'atteindre la vente forcée est $a^{n-1}$ et tend vers zéro. Or un cours uniforme conditionné à être au moins égal à $a$ est uniforme sur $[a,1]$. C'est la moyenne de cet intervalle que l'on retrouve à la limite.

### Q20
> [!INDICATION]
> Cette fois, fixer $n$ et faire varier $a$. Ne pas confondre l'optimisation à horizon fini avec celle de la limite obtenue à seuil fixé.

#### Solution

**II.3.c.** Pour $n\ge2$, notons $g_n(a)$ l'espérance en tant que fonction du seuil. Sa dérivée est

$$g_n'(a)=\frac{1-na^{n-1}}{2}.$$

Elle est positive à $0$ et négative au voisinage de $1$. Comme $a\mapsto na^{n-1}$ est strictement croissante sur $[0,1[$, il y a exactement un changement de signe, de $+$ à $-$. Le maximum est atteint pour

$$\boxed{a^*(n)=n^{-1/(n-1)}}$$

Ce nombre est bien strictement compris entre $0$ et $1$. Au maximum, la relation $n(a^*)^{n-1}=1$ permet de remplacer $(a^*)^n$ par $a^*/n$. On obtient

$$\max_{0\le a<1}g_n(a)=\frac{1+(1-1/n)a^*(n)}{2}.$$

En particulier, le seuil optimal pour deux tirages vaut $1/2$. Pour un seul tirage, aucun choix n'est exercé et toute valeur formelle du seuil donne la même espérance.

> [!METHODE]
> Le terme $a$ dans le numérateur de $g_n(a)$ favorise un seuil élevé ; le terme $-a^n$ pénalise le risque de manquer toutes les bonnes offres. Optimiser seulement la limite en $n$ ferait disparaître cette pénalité.

### Q21
> [!INDICATION]
> Remplacer $a$ dans la formule générale. Pour la comparaison, reprendre le résultat discret à nombre de tirages fixé, sans confondre égalité pour une grille finie et égalité à la limite.

#### Solution

**II.3.d.** Le chiffre du seuil est dégradé dans l'extrait. Prenons d'abord $a=0{,}5$, qui est le seuil de la deuxième stratégie discrète. On obtient

$$
\begin{aligned}
g_n(1/2)&=\frac{1+1/2-(1/2)^n}{2}\\
&=\boxed{\frac34-\frac1{2^{n+1}}}.
\end{aligned}
$$

C'est précisément la limite de I.2.c lorsque $r$ augmente parmi les impairs, à $n$ fixé. **Les deux modèles ne donnent pas exactement la même moyenne à grille finie.** En effet, la différence « discret moins continu » vaut

$$g_n^{\mathrm{discret}}-g_n(1/2)=\frac{1-2^{1-n}}{4r}.$$

Elle est positive pour $n>1$ et tend vers zéro. La probabilité d'appartenir à chaque demi-grille est la même que pour le demi-intervalle correspondant, mais leurs moyennes conditionnelles diffèrent légèrement.

Pour l'autre lecture possible, $a=0{,}3$, le résultat est

$$g_n(0{,}3)=\frac{13}{20}-\frac12\left(\frac3{10}\right)^n.$$

Cette valeur est inférieure à $g_n(1/2)$ pour $n\ge2$ : sur $[0{,}3,0{,}5[$, la dérivée de II.3.c est positive puisque $na^{n-1}<n/2^{n-1}\le1$. Dans cette lecture, on compare donc des seuils différents.

### Q22
> [!INDICATION]
> Compter les jours où un refus est encore autorisé lorsqu'il n'y a qu'une observation.

#### Solution

**II.4.a. Troisième stratégie.** Pour éviter de confondre le rang du jour et le nombre de jours restants, écrivons $\alpha_i=a_{n-i}$ : $\alpha_i$ est le seuil au jour $i$ et l'indice de $a$ compte les observations disponibles **après** ce jour.

À l'horizon $1$, la vente est forcée dès le début. Comme dans la première stratégie, le gain est simplement $X_1$. Il admet donc la densité $f_1=\mathbf 1_{[0,1]}$ et une espérance

$$\boxed{g_1=\frac12}$$

### Q23
> [!INDICATION]
> Quand il n'y a qu'une décision libre, le problème à seuils variables est aussi un problème à seuil constant. Spécialiser les résultats de II.3.

#### Solution

**II.4.b.** Avec deux observations, on accepte $X_1$ s'il atteint $a_1$, sinon on prend $X_2$. Dans la densité de II.3.a, on peut donc remplacer $n$ par $2$ et $a$ par $a_1$ :

$$
f_2(t)=
\begin{cases}
a_1,&0\le t<a_1,\\
1+a_1,&a_1\le t\le1,\\
0,&\text{sinon}.
\end{cases}
$$

Cette densité à support borné donne une espérance finie. En reprenant II.3.b, puis en mettant le trinôme sous forme canonique,

$$
\begin{aligned}
g_2&=\frac{1+a_1-a_1^2}{2}\\
&=\frac58-\frac12(a_1-1/2)^2.
\end{aligned}
$$

L'unique maximum est **$5/8$, obtenu pour $a_1=1/2$**. Ce seuil a une interprétation : c'est l'espérance du dernier cours. Si l'on refuse la première offre, c'est précisément à cette espérance que l'on renonce à comparer un prix certain.

### Q24
> [!INDICATION]
> Écrire les deux décisions possibles au premier jour d'un horizon $n+1$. En cas de refus, comparer la liste des seuils restants à celle d'un horizon $n$.

> [!INDICATION]
> Construire le gain de continuation avec les observations à partir de $X_2$. Ajouter séparément à la fonction de répartition la contribution de la vente immédiate.

> [!INDICATION]
> Une fois la densité obtenue, intégrer contre $t$. Pour l'optimisation, considérer l'espérance future comme fixée et le premier seuil comme variable.

#### Solution

**II.4.c.** Pour $n+1$ jours, les seuils successifs sont $a_n,a_{n-1},\ldots,a_1$. Si l'on refuse la première offre, il reste les observations $X_2,\ldots,X_{n+1}$ et les seuils $a_{n-1},\ldots,a_1$. Appelons $\widetilde G_n$ le gain que produirait cette règle sur ces observations restantes. Il a la même loi que $G_n$, puisque les tirages sont identiquement distribués et indépendants. De plus, **$\widetilde G_n$ est indépendant de $X_1$**, car il ne dépend que des tirages suivants.

L'événement $\{G_{n+1}\le t\}$ est la réunion de deux événements incompatibles :

- $\{X_1<a_n\}\cap\{\widetilde G_n\le t\}$ : on refuse, puis le gain futur est au plus $t$ ;
- $\{a_n\le X_1\le t\}$ : on vend immédiatement à un prix au plus égal à $t$.

La première probabilité est le produit $a_n F_n(t)$. La seconde est nulle pour $t<a_n$ et vaut $t-a_n$ pour $a_n\le t<1$. Ainsi,

$$
F_{n+1}(t)=
\begin{cases}
0,&t<0,\\
a_n F_n(t),&0\le t<a_n,\\
t-a_n+a_nF_n(t),&a_n\le t<1,\\
1,&t\ge1.
\end{cases}
$$

La contribution des refus est l'intégrale de $a_n f_n$. La contribution des ventes immédiates est l'intégrale de l'indicatrice de $[a_n,1]$. On obtient donc une densité du gain :

$$\boxed{f_{n+1}(t)=a_n f_n(t)+\mathbf 1_{[a_n,1]}(t)}$$

Son intégrale est bien $a_n+(1-a_n)=1$. L'espérance existe car le gain reste dans $[0,1]$. Le calcul fait apparaître séparément la valeur des deux décisions :

$$
\begin{aligned}
g_{n+1}
&=a_n\int_0^1 t f_n(t)\,dt+\int_{a_n}^1 t\,dt\\
&=a_n g_n+\frac{1-a_n^2}{2}\\
&=\frac{1+g_n^2}{2}-\frac{(a_n-g_n)^2}{2}.
\end{aligned}
$$

Le dernier carré mesure exactement la perte due à un mauvais choix du premier seuil. Il est nul pour **$a_n=g_n$**, et pour ce choix seulement. Le choix est autorisé : $g_n<1$ par hypothèse et $g_n>0$ puisque, presque sûrement, tous les cours parmi lesquels le gain est pris sont positifs. À l'optimum,

$$\boxed{g_{n+1}=\frac{1+g_n^2}{2}}$$

Comme $0<g_n<1$, cette nouvelle valeur appartient encore à $[0,1[$. La récurrence peut donc se poursuivre.

> [!PIEGE]
> Le gain de continuation est une **copie de même loi** que $G_n$. Le gain construit avec $X_1,\ldots,X_n$ ne serait pas, en général, indépendant de $X_1$. C'est le décalage des observations qui justifie le produit des probabilités.

### Q25
> [!INDICATION]
> Pour identifier deux suites récurrentes, vérifier à la fois la fonction d'itération et le terme initial.

#### Solution

**II.4.d.** Sous les choix optimaux, l'espérance initiale est $g_1=1/2$ et l'on passe de $g_n$ à $g_{n+1}$ par la fonction $h$ du préliminaire. Par récurrence, on a donc $g_n=u_n$ pour tout $n$. Il vient

$$\boxed{\lim_{n\to\infty}g_n=1}$$

Le travail sur $v_n$ apporte un complément : le manque à gagner moyen par rapport à la borne $1$ vérifie $1-g_n\sim 2/n$. Tendre vers $1$ ne signifie pas vendre exactement à $1$ : à horizon fini, la probabilité qu'un cours uniforme continu vaille exactement $1$ est nulle.

### Q26
> [!INDICATION]
> Comparer d'une part les espérances à horizon donné et d'autre part leurs limites. Dans le second exercice, préciser si le seuil constant reste le même lorsque l'horizon change.

> [!INDICATION]
> Pour justifier l'optimalité de toute la suite de décisions, se demander si améliorer la continuation peut détériorer l'espérance vue du premier jour.

#### Solution

**II.5. Comparaison.** La première stratégie donne toujours $1/2$. La deuxième donne $(1+a-a^n)/2$, strictement supérieur à $1/2$ si $0<a<1$ et $n>1$. Son gain limite est $(1+a)/2$ à seuil fixé. La troisième donne $u_n$ et tend vers $1$.

La troisième stratégie n'est pas seulement préférable à un seuil fixé quand l'horizon est grand : **elle maximise l'espérance pour chaque horizon**. En effet, si la poursuite de la stratégie a pour espérance $v$, l'espérance obtenue avec un premier seuil $b$ est

$$b\,v+\frac{1-b^2}{2}.$$

À $b$ donné, cette expression ne peut que croître si l'on améliore $v$. On peut donc commencer par choisir la meilleure continuation, puis optimiser le premier seuil, exactement comme en II.4.c. En partant du dernier jour, où aucun choix n'est possible, ce raisonnement justifie toutes les décisions successives.

Pour $n=2$, le seuil constant optimal suffit puisqu'il n'y a qu'une décision. Dès $n=3$, les deux derniers seuils libres optimaux sont différents : $5/8$ lorsqu'il reste deux observations après celle du jour, $1/2$ lorsqu'il n'en reste qu'une. Un seuil constant positif laisse une probabilité positive d'atteindre ces décisions et ne peut être optimal pour toutes deux. Le seuil nul donne, lui, la vente immédiate.

Enfin, il faut distinguer **un seuil fixé une fois pour toutes** et **le meilleur seuil constant recalculé pour chaque horizon**. Dans le second cas,

$$a^*(n)=\exp\left(-\frac{\ln n}{n-1}\right)\longrightarrow1.$$

D'après II.3.c, l'espérance ainsi optimisée tend elle aussi vers $1$. Cela n'efface pas l'avantage strict des seuils variables à chaque horizon fini $n\ge3$.

## Bilan

- **Décrire avant de calculer.** Une vente libre au jour $k$ nécessite $k-1$ refus et une offre acceptable ; une vente forcée au dernier jour ne nécessite aucune condition de seuil sur le dernier cours. Cette distinction explique les exposants $n-1$ et $n$ rencontrés dans les lois.
- **Identifier ce que l'on moyenne.** Un seuil fixe sélectionne une plage de valeurs, pas la meilleure valeur de cette plage. À horizon long, c'est la moyenne des valeurs acceptables qui intervient.
- **Raisonner à rebours.** Après un refus, l'indépendance rend la valeur moyenne de la continuation indépendante du cours refusé. On compare donc un prix observé à cette valeur moyenne. Dans l'exemple à dix jours du modèle uniforme continu, on commence au seuil $u_9$ ; après des refus successifs, on descend jusqu'au seuil $u_1$ la veille du dernier jour.
- **Contrôler les réponses.** Avec un seul tirage, toute stratégie doit rendre la loi initiale. Toute loi calculée doit avoir masse totale $1$. Enfin, pour une limite dans le modèle discret, il faut annoncer si l'on augmente l'horizon ou si l'on raffine la grille.
