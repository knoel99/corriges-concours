# Mines-Ponts PC — Maths 1 2022 · Corrigé guidé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | GPT-6.2 Astra | max · vitesse non renseignée | non renseignée | — |
| Révision | GPT-6.2 Sol | ultra · standard | 15/12/2026 | [voir le diff](https://github.com/knoel99/corriges-concours/commit/4408bda0c968ec0149adec8548bc8bae26d96aaf#diff-879bb0c85d7d05824d3ab7a8b79bd718bca126eba6d1398f2a80b67fe232bd18) |

## Présentation du sujet

Comment majorer le nombre de partitions d’un entier sans énumérer ces partitions ? L’idée du sujet est de faire de $p_n$ le coefficient d’une série entière $P$. Deux renseignements deviennent alors utiles : la taille de $P$ au point réel $e^{-t}$ et la variation de son module quand on parcourt le cercle de ce rayon.

- **A, Q1–Q5.** Construire $P$ sous forme de produit à partir d’une série apparentée au logarithme. Les outils sont les séries géométriques et la dérivation des séries entières.
- **B, Q6–Q16.** Comparer une somme de logarithmes à une intégrale. La fonction périodique $q$ mesure l’erreur de cette comparaison. La difficulté principale est la limite d’une intégrale sur une demi-droite.
- **C, Q17–Q21.** Interpréter un produit de séries géométriques comme un dénombrement, puis isoler le coefficient $p_n$ par intégration.
- **D, Q22–Q25.** Majorer le module de $P$ sur un cercle. Deux estimations, valables dans des régions différentes, conduisent au même changement d’échelle pour l’intégrale.
- **E, Q26.** Choisir le rayon en fonction de $n$ et combiner les estimations.

**Gestion des trois heures.** Une répartition possible est de consacrer 20 minutes à A, 70 à B, 35 à C, 45 à D et E, en gardant 10 minutes de relecture. Les questions Q1–Q5 et Q17–Q19 permettent d’avancer sans les estimations les plus techniques. En particulier, en cas de blocage en B, on peut traiter C en repartant du produit de Q5. À la relecture, vérifier les signes en Q15–Q16 et les puissances de $t$ en Q24–Q26.

## Partie A — Fonctions $L$ et $P$

On travaille sur $D=\{z\in\mathbb C:|z|<1\}$. Il n’est pas nécessaire de définir un logarithme complexe : on identifiera $L$ sur l’axe réel, puis son **exponentielle** sur tout le disque.

### Q1

> [!INDICATION]
> Séparer les deux tâches : comparer les modules à une série connue, puis chercher quelle série réelle on peut intégrer pour faire apparaître le diviseur $n$.

#### Solution

Pour $z\in D$, posons $r=|z|$. Les modules des termes sont majorés par $r^n$, terme général d’une série géométrique convergente. Cela prouve la convergence absolue et définit $L(z)$.

Si $x\in]-1,1[$, la série $\sum_{k\ge0}u^k$ converge uniformément sur le segment entre $0$ et $x$, car $|u|\le|x|<1$. On peut donc intégrer sa somme :
$$\begin{aligned}
L(x)&=\sum_{k=0}^\infty\int_0^x u^k\,du\\
&=\int_0^x\frac{du}{1-u}.
\end{aligned}$$
On en déduit $\boxed{L(x)=-\ln(1-x)}$, y compris pour $x<0$ avec l’orientation usuelle de l’intégrale.

### Q2

> [!INDICATION]
> Considérer $t$ comme la variable de la série entière, $z$ comme un paramètre. Jusqu’où peut-on faire varier $t$ tout en gardant $tz$ dans le disque ?

#### Solution

Pour $z=0$, $\Phi$ est identiquement nulle et dérivable sur $\mathbb R$. Pour $0<|z|<1$, on écrit
$$\Phi(t)=\sum_{n=1}^\infty\frac{z^n}{n}t^n.$$
Cette série entière converge pour $|t|<1/|z|$. Comme $1/|z|>1$, cet intervalle ouvert contient même les deux extrémités de $[-1,1]$ en son intérieur. Le théorème de dérivation des séries entières y donne
$$\begin{aligned}
\Phi'(t)&=z\sum_{n=1}^\infty(tz)^{n-1}\\
&=\frac{z}{1-tz}.
\end{aligned}$$
La formule donne bien aussi la dérivée nulle dans le cas $z=0$.

### Q3

> [!INDICATION]
> Dériver le produit en utilisant Q2, puis chercher en quel point il est le plus facile de l’évaluer.

#### Solution

Le paramètre $t$ est réel : la règle de dérivation de l’exponentielle s’applique à la fonction complexe dérivable $t\mapsto L(tz)$. On obtient
$$\Psi'(t)=e^{L(tz)}\big(-z+(1-tz)\Phi'(t)\big).$$
La parenthèse s’annule par Q2. Une fonction à dérivée nulle sur un intervalle y est constante, ce qui s’applique ici à ses parties réelle et imaginaire. Or $L(0)=0$, donc la constante est $1$. La valeur en $t=1$ donne
$$\boxed{\exp(L(z))=\frac{1}{1-z}.}$$

> [!METHODE]
> Pour prouver une identité en $z$, on peut suivre le segment $t\mapsto tz$ depuis un point où elle est connue. Ici, la dérivée et la valeur en $0$ suffisent, sans choisir de détermination du logarithme.

### Q4

> [!INDICATION]
> Comparer la série en $z$ à celle en $|z|$. Pour l’argument $z^n$, chercher ensuite un majorant géométrique par rapport à $n$.

#### Solution

L’inégalité triangulaire s’applique aux sommes partielles et se conserve à la limite. Comme les coefficients de $L$ sont positifs, on obtient
$$|L(z)|\le\sum_{m=1}^\infty\frac{|z|^m}{m}=-\ln(1-|z|).$$
Pour démontrer la sommabilité en $n$, fixons $r=|z|<1$ et majorons $1/m$ par $1$ :
$$\begin{aligned}
|L(z^n)|&\le\sum_{m=1}^\infty (r^n)^m\\
&=\frac{r^n}{1-r^n}.
\end{aligned}$$
Pour $n\ge1$, le dénominateur est au moins $1-r$. On a donc un majorant $r^n/(1-r)$ dont la somme en $n$ est finie. **La série qui figure dans la définition de $P$ converge absolument.**

### Q5

> [!INDICATION]
> Exponentier d’abord une somme finie. Pour la dernière identité, vérifier que l’on prend le logarithme d’un réel strictement positif.

#### Solution

La somme $S(z)=\sum_{n\ge1}L(z^n)$ existe d’après Q4. Par définition, $P(z)=e^{S(z)}$ est non nul. Pour une somme tronquée, la règle de multiplication des exponentielles et Q3 donnent
$$\exp\!\left(\sum_{n=1}^N L(z^n)\right)=\prod_{n=1}^N\frac1{1-z^n}.$$
Par continuité de l’exponentielle,
$$\boxed{P(z)=\lim_{N\to\infty}\prod_{n=1}^N(1-z^n)^{-1}.}$$

Pour $z=e^{-t}$ avec $t>0$, tous les arguments $z^n$ sont dans $]0,1[$. La somme $S(e^{-t})$ est réelle, de sorte que le logarithme réel de $P(e^{-t})$ redonne exactement cette somme. La formule de Q1 conduit à
$$\boxed{\ln P(e^{-t})=-\sum_{n=1}^\infty\ln(1-e^{-nt}).}$$

## Partie B — Développement asymptotique en variable réelle

La somme de Q5 fait intervenir les valeurs aux entiers de $u\mapsto\ln(1-e^{-tu})$. Pour la comparer à l’intégrale de cette fonction, on travaille d’abord entre deux entiers consécutifs. Il faut distinguer le passage à l’infini à $t$ fixé du passage ultérieur à la limite $t\to0^+$.

### Q6

> [!INDICATION]
> Écrire $x=j+s$ avec $j$ entier et $0\le s<1$. Pour étudier $-x$, traiter à part le cas $s=0$.

#### Solution

Sur $[j,j+1[$, la définition donne $q(x)=x-j-\tfrac12$. La fonction y est affine ; à chaque entier, elle admet pour limites à gauche $\tfrac12$ et à droite $-\tfrac12$. Il n’y a qu’un nombre fini de telles coupures sur tout segment, ce qui établit la continuité par morceaux. La translation de $1$ ne change pas la partie fractionnaire, donc **$q$ est $1$-périodique**.

Si $x=j+s$ avec $0<s<1$, la partie fractionnaire de $-x$ est $1-s$. Il en résulte $q(-x)=-q(x)$. Si $x$ est entier, $q(x)$ et $q(-x)$ valent tous deux $-\tfrac12$. Dans les deux cas, **$|q(-x)|=|q(x)|$**.

> [!PIEGE]
> $q$ n’est pas impaire sur $\mathbb R$ : sa valeur en $0$ suffit à le voir. C’est bien la parité de **$|q|$** qui servira à comparer deux demi-intervalles.

### Q7

> [!INDICATION]
> À $t$ fixé, isoler une exponentielle décroissante dans l’inverse du dénominateur. La borne inférieure $u=1$ est utile.

#### Solution

Pour $u\ge1$, le dénominateur $e^{tu}-1$ est strictement positif. L’intégrande est donc continu par morceaux. Pour contrôler l’infini, écrivons
$$\left|\frac{q(u)}{e^{tu}-1}\right|=\frac{|q(u)|e^{-tu}}{1-e^{-tu}}.$$
Dans cette expression, $|q(u)|\le\tfrac12$ et $1-e^{-tu}\ge1-e^{-t}>0$. On a ainsi un majorant constant en $u$ fois $e^{-tu}$, intégrable sur la demi-droite. **L’intégrale est absolument convergente pour chaque $t>0$.** Cette comparaison n’est pas uniforme lorsque $t$ tend vers $0$.

### Q8

> [!INDICATION]
> Sur un intervalle d’extrémités entières consécutives, remplacer $q$ par sa formule affine. Quelle primitive choisir pour le facteur $1/u$ ?

> [!INDICATION]
> Après l’intégration par parties, compter combien de fois chaque borne entière contribue à la somme : les deux extrémités n’ont pas le même poids que les entiers intérieurs.

#### Solution

Sur $[j,j+1[$, on utilise $q(u)=u-j-\tfrac12$. Modifier la valeur au seul point $j+1$ ne change pas l’intégrale : on peut donc utiliser le prolongement affine à tout le segment. Pour $f$ de classe $C^1$, l’intégration par parties donne la formule qui resservira en Q15 :
$$\int_j^{j+1}q(u)f'(u)\,du=\frac{f(j)+f(j+1)}2-\int_j^{j+1}f(u)\,du.$$
Le signe **plus** entre les valeurs aux deux bornes provient des valeurs opposées du facteur affine : $-\tfrac12$ à gauche et $\tfrac12$ à droite.

Prenons $f(u)=\ln u$ et sommons de $j=1$ à $n-1$. Chaque $\ln j$ intérieur intervient deux fois avec le poids $\tfrac12$. Il reste un demi-poids en $n$, et le terme en $1$ est nul. On obtient
$$\begin{aligned}
\int_1^n\frac{q(u)}u\,du
&=\ln(n!)-\tfrac12\ln n-\int_1^n\ln u\,du\\
&=\ln(n!)-\tfrac12\ln n-n\ln n+n-1.
\end{aligned}$$
En regroupant les logarithmes,
$$\boxed{\int_1^n\frac{q(u)}u\,du=\ln\!\left(\frac{n!\,e^n}{n^n\sqrt n}\right)-1.}$$

### Q9

> [!INDICATION]
> Q8 traite les bornes entières. Contrôler le dernier morceau pour une borne réelle, puis choisir un équivalent de la factorielle qui conserve la constante multiplicative.

#### Solution

Pour $x\ge1$, posons $m=\lfloor x\rfloor$. Le morceau $[m,x]$ a une longueur inférieure à $1$ ; le module de son intégrande est au plus $1/(2m)$. Par conséquent,
$$\left|\int_{\lfloor x\rfloor}^x\frac{q(u)}u\,du\right|\le\frac1{2\lfloor x\rfloor}\longrightarrow 0.$$
Pour la partie allant jusqu’à $m$, la formule de Stirling $m!\sim\sqrt{2\pi m}(m/e)^m$ donne
$$\lim_{m\to\infty}\frac{m!\,e^m}{m^m\sqrt m}=\sqrt{2\pi}.$$
Il suffit de prendre le logarithme de cette limite strictement positive dans Q8 et d’ajouter le dernier morceau. La limite existe pour $x$ réel, ce qui est bien la définition de l’intégrale impropre :
$$\boxed{\int_1^\infty\frac{q(u)}u\,du=\frac12\ln(2\pi)-1.}$$

> [!PIEGE]
> Cette convergence n’est pas absolue. Sur chaque $[j,j+1]$ avec $j\ge1$, l’intégrale de $|q|$ vaut $1/4$, donc celle de $|q(u)|/u$ vaut au moins $1/[4(j+1)]$. On ne pourra pas se servir de $|q(u)|/u$ comme dominant intégrable sur toute la demi-droite.

### Q10

> [!INDICATION]
> Développer le logarithme en utilisant Q1. Pour justifier l’échange avec l’intégrale impropre, calculer l’intégrale du module de chaque terme.

#### Solution

Pour chaque $u>0$, $e^{-u}\in]0,1[$, donc
$$-\ln(1-e^{-u})=\sum_{m=1}^\infty\frac{e^{-mu}}{m}.$$
Les termes sont positifs, continus et intégrables sur $]0,+\infty[$. L’intégrale du terme d’indice $m$ est $1/m^2$ ; la série de ces intégrales est convergente. La somme des fonctions étant elle-même continue sur l’intervalle ouvert, le théorème d’intégration terme à terme s’applique. En remettant le signe du logarithme et en utilisant l’identité admise,
$$\boxed{\int_0^\infty\ln(1-e^{-u})\,du=-\frac{\pi^2}{6}.}$$

### Q11

> [!INDICATION]
> Extraire $\ln u$ du logarithme. Il reste alors à contrôler une fonction du produit $tu$ pour tous les $u$ du segment à la fois.

> [!INDICATION]
> Le quotient $(1-e^{-x})/x$ peut s’écrire comme l’intégrale d’une exponentielle sur $[0,1]$. Cette écriture permet de le comparer à ses valeurs aux extrémités.

#### Solution

Posons $h(x)=(1-e^{-x})/x$ pour $x>0$. La représentation
$$h(x)=\int_0^1 e^{-sx}\,ds$$
montre que $h$ est décroissante. On prolonge $h$ en $0$ par $h(0)=1$, sa limite. Pour $0<u\le1$, le nombre $h(tu)$ est donc compris entre $h(t)$ et $1$.

L’intégrande s’écrit $\ln u+\ln h(tu)$. Le premier terme porte toute la singularité en $u=0$ ; il est intégrable, d’intégrale $-1$ par la primitive $u\ln u-u$. Le second terme est compris entre $\ln h(t)$ et $0$. En intégrant,
$$-1+\ln h(t)\le\int_0^1\ln\!\left(\frac{1-e^{-tu}}{t}\right)\,du\le-1.$$
Comme $\ln h(t)\to0$, **la limite demandée est $-1$**.

### Q12

> [!INDICATION]
> Pour $u$ fixé, étudier le prolongement en $t=0$ du poids qui multiplie $q(u)$. Pour intégrer, tenir compte du fait que $k/2$ est strictement positif.

#### Solution

Introduisons pour $u>0$ le poids
$$w_t(u)=
\begin{cases}
t/(e^{tu}-1),&t>0,\\
1/u,&t=0.
\end{cases}$$
Pour chaque $u$, il est continu en $t>0$, et l’équivalent $e^{tu}-1\sim tu$ lorsque $t\to0^+$ assure sa continuité en $0$. L’inégalité $e^y-1\ge y$ pour $y\ge0$ donne $0<w_t(u)\le1/u$, également vrai avec la définition en $0$.

Sur $I_k=[k/2,(k+1)/2]$, les fonctions $q w_t$ sont continues par morceaux en $u$ et dominées en module par $1/(2u)$. Cette fois, l’intégration se fait sur un segment éloigné de $0$ : le dominant y est bien intégrable. Le théorème de continuité des intégrales à paramètre montre que **$u_k$ est continue sur $\mathbb R_+$**, y compris à droite en $0$.

### Q13

> [!INDICATION]
> Relever le signe de $q$ à l’intérieur des deux premiers demi-intervalles avant de proposer le signe général.

> [!INDICATION]
> Pour comparer deux intégrales consécutives en module, réfléchir le premier demi-intervalle autour de leur borne commune. Examiner séparément ce que deviennent $|q|$ et le poids $w_t$.

#### Solution

Sur le demi-intervalle qui commence à un entier, $q$ est négative à l’intérieur ; sur celui qui finit à un entier, elle est positive à l’intérieur. Le poids est toujours positif. Il n’y a donc pas de compensation à l’intérieur d’un seul demi-intervalle :
$$|u_k(t)|=\int_{I_k}|q(u)|w_t(u)\,du.$$
Le premier intervalle, $I_1=[1/2,1]$, donne une intégrale strictement **positive**. Il y a une coquille dans la relation de signe du sujet. Avec son indexation, la relation correcte est
$$\boxed{u_k(t)=(-1)^{k+1}|u_k(t)|.}$$

Pour appliquer le théorème des séries alternées, il faut encore la décroissance des modules. La réflexion $u\mapsto k+1-u$ transforme $I_k$ en $I_{k+1}$. La périodicité de $|q|$ permet de retrancher l’entier $k+1$, puis sa parité de remplacer $-u$ par $u$. Par changement de variable,
$$|u_{k+1}(t)|=\int_{I_k}|q(u)|w_t(k+1-u)\,du.$$
Or $k+1-u\ge u$ sur $I_k$, et $w_t$ décroît avec son argument. Ceci donne $|u_{k+1}(t)|\le |u_k(t)|$.

Enfin, on majore sur $I_k$ les deux facteurs : $|q|\le\tfrac12$ et $w_t(u)\le1/u\le2/k$. La longueur d’intégration vaut $\tfrac12$, donc $|u_k(t)|\le1/(2k)$. Les modules tendent vers $0$. La série converge par alternance, avec un reste majoré en module par le premier terme de ce reste :
$$\boxed{\left|\sum_{k=n}^\infty u_k(t)\right|\le |u_n(t)|\le\frac1{2n}.}$$

> [!METHODE]
> Le point décisif pour la suite est que la borne ne dépend pas de $t$. C’est le **module de la somme** qu’on contrôle, et non la somme des modules : le changement de signe entre demi-intervalles est indispensable.

### Q14

> [!INDICATION]
> Écrire l’intégrale comme une série de fonctions continues de $t$. Quel indice correspond à la borne inférieure $1$ ? Quelle propriété du reste permet de conserver la continuité de la somme ?

#### Solution

La réunion des intervalles $I_k$ à partir de $k=2$ couvre $[1,+\infty[$. Pour $t>0$, l’intégrale à étudier converge par Q7 ; pour $t=0$, c’est celle de Q9. L’additivité sur un nombre fini de segments, puis le passage à la limite sur la borne supérieure, donnent dans les deux cas
$$J(t):=\int_1^\infty q(u)w_t(u)\,du=\sum_{k=2}^\infty u_k(t).$$
Chaque terme est continu d’après Q12. Pour tout $n\ge2$, le reste à partir de $n$ est majoré en module par $1/(2n)$ pour tout $t>0$, et aussi pour $t=0$ comme l’autorise l’énoncé. On a donc la convergence uniforme de la série, qui rend sa somme continue en $0$. Ainsi,
$$\boxed{\lim_{t\to0^+}J(t)=J(0)=\frac{\ln(2\pi)}{2}-1.}$$

> [!METHODE]
> Quand le passage à la limite sous une intégrale sur une demi-droite résiste à la domination, on peut contrôler uniformément la queue et traiter séparément un segment fini. La convergence uniforme de la série réalise exactement cette séparation.

### Q15

> [!INDICATION]
> Identifier une primitive de $w_t$. La formule d’intégration par parties de Q8 peut alors servir avec une autre fonction que le logarithme de $u$.

> [!INDICATION]
> Écrire l’identité jusqu’à un entier $M$ et faire apparaître la somme complète de $1$ à $M$ avant de passer à la limite.

#### Solution

Fixons $t>0$ et posons $f_t(u)=\ln(1-e^{-tu})$. En dérivant,
$$f_t'(u)=\frac{t e^{-tu}}{1-e^{-tu}}=w_t(u).$$
La formule locale de Q8 dit que l’intégrale de $qf_t'$ sur $[j,j+1]$ est la demi-somme des deux valeurs de $f_t$ aux bornes, moins l’intégrale de $f_t$. En additionnant pour $j=1,\ldots,M-1$, les ordonnées intérieures sont comptées avec poids $1$, les ordonnées extrêmes avec poids $1/2$. Ainsi
$$\int_1^M q(u)f_t'(u)\,du
=\sum_{j=1}^M f_t(j)-\frac12 f_t(1)-\frac12 f_t(M)-\int_1^M f_t(u)\,du.$$
À l’infini, $f_t(u)\sim-e^{-tu}$, donc $f_t(M)\to0$ et l’intégrale de $f_t$ converge. À gauche, la convergence vient de Q7. Enfin, $\sum_{j\ge1} f_t(j)=-\ln P(e^{-t})$ par Q5. On trouve
$$\boxed{J(t)=-\frac12\ln(1-e^{-t})-\ln P(e^{-t})-\int_1^\infty\ln(1-e^{-tu})\,du.}$$

### Q16

> [!INDICATION]
> Dans l’intégrale de Q15, ajouter puis retrancher le morceau entre $0$ et $1$. Q10 et Q11 ne s’appliquent pas au même morceau.

> [!INDICATION]
> Isoler $\ln P(e^{-t})$, puis regrouper séparément les termes en $1/t$, les logarithmes de $t$ et les constantes.

#### Solution

Sur toute la demi-droite, le changement de variable $v=tu$ dans Q10 donne
$$\int_0^\infty f_t(u)\,du=-\frac{\pi^2}{6t}.$$
Sur le petit segment, on écrit $f_t(u)=\ln t+\ln((1-e^{-tu})/t)$. Q11 fournit donc
$$\int_0^1 f_t(u)\,du=\ln t-1+o(1).$$
En soustrayant ces deux intégrales, on obtient
$$\int_1^\infty f_t(u)\,du=-\frac{\pi^2}{6t}-\ln t+1+o(1).$$

Reste le terme de bord : puisque $(1-e^{-t})/t\to1$, on a $f_t(1)=\ln t+o(1)$. Q15 s’écrit
$$\ln P(e^{-t})=-J(t)-\tfrac12 f_t(1)-\int_1^\infty f_t(u)\,du.$$
Le $+1$ provenant de $-J(t)$ d’après Q14 compense le $-1$ provenant de la dernière intégrale avec son signe. On arrive à
$$\boxed{\ln P(e^{-t})=\frac{\pi^2}{6t}+\frac12\ln t-\frac12\ln(2\pi)+o(1).}$$

> [!PIEGE]
> Un simple équivalent de $\ln P(e^{-t})$ ne suffirait pas : après exponentiation, un terme en $\ln t$ devient une puissance de $t$. C’est cette puissance qui interviendra dans la borne finale sur $p_n$.

## Partie C — Développement de $P$ en série entière

Dans une liste $(a_1,\ldots,a_N)$, le nombre $a_k$ indique combien de parts de taille $k$ sont utilisées. L’ordre des parts ne joue donc aucun rôle. On va d’abord autoriser un nombre fini de tailles, puis lever cette restriction.

### Q17

> [!INDICATION]
> Borner chaque coordonnée en oubliant les autres. Pour comparer deux ensembles successifs, chercher comment transformer une liste à $N$ coordonnées en liste à $N+1$ coordonnées de même poids.

#### Solution

Tous les termes de $\sum_{k=1}^N ka_k=n$ étant positifs ou nuls, chaque $a_k$ est au plus $\lfloor n/k\rfloor$, donc au plus $n$. L’ensemble cherché est inclus dans $\{0,\ldots,n\}^N$, qui est fini. Il est non vide : on peut prendre $n$ parts de taille $1$ et aucune autre.

L’application $(a_1,\ldots,a_N)\mapsto(a_1,\ldots,a_N,0)$ est injective et ne change pas la somme pondérée. Il en résulte $p_{n,N}\le p_{n,N+1}$. Si $N\ge n$, aucune part de taille $N+1$ n’est possible ; la dernière coordonnée de toute liste à $N+1$ entrées doit être nulle. Effacer cette coordonnée est alors l’application réciproque. **Les cardinaux sont constants pour $N\ge\max(n,1)$.** En particulier, pour $n=0$, il n’y a que la liste nulle et $p_0=1$.

### Q18

> [!INDICATION]
> Développer un facteur géométrique et regarder non pas son rang dans la somme, mais l’exposant de $z$ qu’il produit.

> [!INDICATION]
> Pour l’hérédité, classer les listes suivant le nombre de parts de la taille nouvellement autorisée.

#### Solution

Comme $|z^N|<1$, on a
$$\frac1{1-z^N}=\sum_{j=0}^\infty z^{Nj}.$$
Le coefficient $a_{n,N}$ est donc **$1$ si $n$ est multiple de $N$, et $0$ sinon**, le coefficient constant valant bien $1$.

Pour $N=1$, il y a une seule liste de poids $n$, à savoir $(n)$ ; la série des $p_{n,1}$ est donc celle de $1/(1-z)$. Supposons maintenant le résultat acquis au rang $N$. Comme les coefficients $p_{n,N}$ sont positifs ou nuls, l’hypothèse de récurrence appliquée en $|z|$ assure la convergence absolue de la série en $z$. La série géométrique de $1/(1-z^{N+1})$ converge aussi absolument. Le produit de Cauchy donne alors pour coefficient de $z^n$
$$\sum_{j=0}^{\lfloor n/(N+1)\rfloor}p_{n-(N+1)j,N}.$$
En effet, le nouveau facteur fournit un exposant $(N+1)j$, et il faut compléter l’exposant avec les $N$ anciens facteurs. Du côté des listes, une fois $a_{N+1}=j$ fixé, les $N$ autres coordonnées doivent représenter exactement $n-(N+1)j$. Les classes ainsi comptées sont disjointes et épuisent les possibilités. La somme vaut donc $p_{n,N+1}$, ce qui achève la récurrence :
$$\boxed{\prod_{k=1}^N\frac1{1-z^k}=\sum_{n=0}^\infty p_{n,N}z^n.}$$

### Q19

> [!INDICATION]
> Choisir $N$ de sorte que tous les coefficients demandés, jusqu’à $\ell$, soient déjà définitifs. Exploiter le fait que $x$ est réel positif ou nul.

> [!INDICATION]
> La majoration à l’intérieur du disque ne donne qu’un sens pour l’inégalité sur le rayon. Examiner aussi la série au point $1$.

#### Solution

Fixons $\ell$ et prenons $N\ge\max(\ell,1)$. Pour chacun des indices $0\le n\le\ell$, Q17 donne $p_{n,N}=p_n$. Or pour $0\le x<1$ tous les termes de la série de Q18 sont positifs ou nuls. Ainsi,
$$\sum_{n=0}^{\ell}p_nx^n\le \sum_{n=0}^\infty p_{n,N}x^n.$$
Le membre de droite est le produit fini de Q18. Faisons maintenant tendre $N$ vers l’infini, en gardant $\ell$ fixé. La limite du produit est connue par Q5, d’où
$$\boxed{\sum_{n=0}^{\ell}p_nx^n\le P(x).}$$

À $x$ fixé, on dispose donc, pour tout $\ell$, d’une même borne. Les sommes partielles sont croissantes ; la série converge pour tout $0\le x<1$, ce qui assure la convergence absolue pour tout $|z|<1$ en prenant $x=|z|$. Enfin, $p_n\ge1$ puisque tout $n$ peut être représenté en utilisant uniquement des $1$. En $z=1$ le terme général ne tend pas vers $0$. Le rayon ne peut donc pas dépasser $1$ : **il vaut $1$**.

### Q20

> [!INDICATION]
> Dans la différence entre série complète et série du produit tronqué, quels sont les premiers coefficients qui peuvent différer ? Pour le reste, passer au module de $z$.

#### Solution

On sait maintenant que les deux séries à comparer convergent absolument sur $D$. Leur différence s’écrit
$$\sum_{n=0}^\infty(p_n-p_{n,N})z^n=\sum_{n>N}(p_n-p_{n,N})z^n,$$
car les coefficients jusqu’à $N$ coïncident. La croissance établie en Q17 donne $0\le p_n-p_{n,N}\le p_n$. On en tire
$$\left|\sum_{n>N}(p_n-p_{n,N})z^n\right|\le\sum_{n>N}p_n|z|^n.$$
À $z$ fixé, le majorant tend vers $0$ comme reste d’une série convergente par Q19. La série des $p_nz^n$ est donc la limite, quand $N$ tend vers l’infini, de la série des $p_{n,N}z^n$. Celle-ci est le produit fini de Q18, dont la limite est $P(z)$. Ainsi
$$\boxed{P(z)=\sum_{n=0}^\infty p_nz^n.}$$

> [!PIEGE]
> La stabilisation de chaque coefficient pris isolément n’autorise pas, à elle seule, à échanger limite et somme infinie. Ici, c’est la borne sur toute la queue en $p_n|z|^n$ qui justifie le passage.

### Q21

> [!INDICATION]
> Sur un cercle, les monômes en $z$ donnent des exponentielles de fréquences entières en $\theta$. Comment sélectionner une seule fréquence par intégration ?

#### Solution

Posons $r=e^{-t}<1$. Sur le cercle de rayon $r$, Q20 donne
$$P(re^{i\theta})=\sum_{k=0}^\infty p_k r^k e^{ik\theta}.$$
Le module du terme d’indice $k$ est $p_k r^k$, indépendamment de $\theta$. La convergence de la série de ces majorants donne la convergence normale, donc uniforme sur $[-\pi,\pi]$. La multiplication par $e^{-in\theta}$ ne change pas les modules et on peut intégrer terme à terme.

Pour $j$ entier non nul, une primitive de $e^{ij\theta}$ donne une intégrale nulle sur $[-\pi,\pi]$ ; pour $j=0$, l’intégrale vaut $2\pi$. Avec $j=k-n$, on en déduit
$$\frac1{2\pi}\int_{-\pi}^\pi e^{-in\theta}P(re^{i\theta})\,d\theta=p_n r^n.$$
On isole $p_n$ et on met en facteur $P(r)$, qui est strictement positif :
$$\boxed{p_n=\frac{e^{nt}P(e^{-t})}{2\pi}\int_{-\pi}^{\pi}e^{-in\theta}\frac{P(e^{-t}e^{i\theta})}{P(e^{-t})}\,d\theta.}$$

> [!METHODE]
> L’extraction d’un coefficient par intégration ne demande ici que la convergence uniforme sur le cercle et l’intégrale des exponentielles entières. Le rayon reste libre : on pourra le choisir en fonction de l’indice à estimer.

## Partie D — Contrôle de $P$

À $\theta=0$, le quotient de Q21 vaut $1$. Le majorer partout par $1$ perdrait l’information sur la petite largeur angulaire où il peut rester grand. Pour gagner cette largeur dans l’intégrale, on reprend le produit de Q5 facteur par facteur.

### Q22

> [!INDICATION]
> Pour traiter un facteur, transformer le module d’une exponentielle en exponentielle d’une partie réelle. Examiner le signe des termes de la série ainsi obtenue.

> [!INDICATION]
> Dans le facteur d’indice $k$ du produit, le rayon et l’angle changent tous les deux. Après multiplication des estimations, chercher deux séries géométriques.

#### Solution

Par Q3, le quotient $(1-x)/(1-xe^{i\theta})$ est l’exponentielle de $L(xe^{i\theta})-L(x)$. Le logarithme réel de son module vaut donc
$$\begin{aligned}
\ln\left|\frac{1-x}{1-xe^{i\theta}}\right|
&=\Re L(xe^{i\theta})-L(x)\\
&=\sum_{m=1}^\infty\frac{x^m}{m}\big(\cos(m\theta)-1\big).
\end{aligned}$$
Comme $x\ge0$, chaque terme est négatif ou nul. En conservant seulement le terme $m=1$, on obtient un **majorant**, d’où
$$\boxed{\left|\frac{1-x}{1-xe^{i\theta}}\right|\le \exp\big(-x(1-\cos\theta)\big).}$$

Notons $R(x,\theta)=|P(xe^{i\theta})/P(x)|$. Dans le produit fini qui approche ce module, on peut appliquer l’estimation précédente avec le couple $(x^k,k\theta)$ au facteur d’indice $k$. Multiplier les majorants revient à additionner leurs exposants. En passant à la limite par Q5, on trouve
$$R(x,\theta)\le\exp\!\left(\sum_{k=1}^\infty x^k(\cos(k\theta)-1)\right).$$
La série dans l’exposant converge absolument. On peut y ajouter le terme nul d’indice $0$ et reconnaître la différence entre la partie réelle d’une série géométrique en $xe^{i\theta}$ et une série géométrique en $x$. Ainsi
$$\boxed{R(x,\theta)\le\exp\!\left(-\frac1{1-x}+\Re\!\left(\frac1{1-xe^{i\theta}}\right)\right).}$$

### Q23

> [!INDICATION]
> Multiplier par le conjugué pour calculer la partie réelle. Dans le module au carré du dénominateur, faire apparaître les deux quantités que l’énoncé invite à comparer.

> [!INDICATION]
> Dans chacun des deux cas, majorer le dénominateur de la fraction positive par un multiple de son terme dominant.

#### Solution

Introduisons $a=1-x>0$ et $b=x(1-\cos\theta)\ge0$. Le calcul du module au carré donne
$$|1-xe^{i\theta}|^2=(1-x)^2+2x(1-\cos\theta).$$
Il vaut donc $a^2+2b$, et la partie réelle du conjugué au numérateur de l’inverse vaut $1-x\cos\theta=a+b$. La différence à minorer, notée $\Delta$, satisfait
$$\begin{aligned}
\Delta&=\frac1a-\frac{a+b}{a^2+2b}\\
&=\frac{(2-a)b}{a(a^2+2b)}\\
&=\frac{(1+x)b}{a(a^2+2b)}.
\end{aligned}$$
En minorant $1+x$ par $1$, on trouve bien
$$\Delta\ge\frac{x(1-\cos\theta)}{(1-x)\big((1-x)^2+2x(1-\cos\theta)\big)}.$$

Q22 donne $R(x,\theta)\le e^{-\Delta}$ : c’est bien une **minoration** de $\Delta$ qu’il faut exploiter. Supposons $x\ge1/2$.

- Si $b\le a^2$, le facteur $a^2+2b$ vaut au plus $3a^2$, donc $\Delta\ge b/(3a^3)$. Comme $b\ge(1-\cos\theta)/2$, ceci donne $R(x,\theta)\le \exp(-(1-\cos\theta)/(6a^3))$.
- Si $b\ge a^2$, alors $b>0$ et $a^2+2b\le3b$. La simplification par $b$ donne $\Delta\ge1/(3a)$, donc $R(x,\theta)\le\exp(-1/(3a))$.

En remplaçant $a$ par $1-x$, on a les deux majorations annoncées, **l’une ou l’autre** selon le cas.

### Q24

> [!INDICATION]
> Pour obtenir une inégalité sur tout $[-\pi,\pi]$, écrire $1-\cos\theta$ à l’aide du sinus de l’angle moitié, puis étudier les variations de $y\mapsto\sin(y)/y$ sur $]0,\pi/2]$.

> [!INDICATION]
> Choisir une plage de $t$ garantissant l’hypothèse sur $x$ de Q23. Dans le second cas, se servir de la borne supérieure de $|\theta|$ pour introduire le même angle redimensionné que dans le premier.

#### Solution

Sur $]0,\pi/2]$, la dérivée de $y\mapsto\sin(y)/y$ vaut $(y\cos y-\sin y)/y^2$. Le numérateur est nul en $0$ et sa dérivée $-y\sin y$ est négative ou nulle sur le segment. Le quotient est donc décroissant et reste supérieur ou égal à sa valeur $2/\pi$ en $\pi/2$. On a ainsi $\sin y\ge 2y/\pi$, également en $0$. En appliquant cette inégalité à $y=|\theta|/2$ dans l’identité $1-\cos\theta=2\sin^2(\theta/2)$, on obtient
$$1-\cos\theta\ge\alpha\theta^2,\qquad \alpha=\frac{2}{\pi^2}.$$
C’est une borne sur tout le segment, et non un simple équivalent local.

Prenons $t_0=\ln 2$. Pour $0<t\le t_0$, on a $x=e^{-t}\ge1/2$. D’après Q11, $h(t)\le1$, donc $1-e^{-t}\le t$. Dans le premier cas de Q23, l’exposant pris avec son signe positif vérifie
$$\frac{1-\cos\theta}{6(1-e^{-t})^3}\ge\frac{\alpha}{6}\frac{\theta^2}{t^3}.$$
Avec $\beta=\alpha/6$, la première borne est donc
$$R(e^{-t},\theta)\le e^{-\beta(t^{-3/2}\theta)^2}.$$

Dans le second cas, $1/[3(1-e^{-t})]\ge1/(3t)$. Or, puisque $|\theta|\le\pi$,
$$\frac1{3t}\ge\frac1{3\pi^{2/3}}\big(t^{-3/2}|\theta|\big)^{2/3}.$$
Avec $\gamma=1/(3\pi^{2/3})$, on a alors
$$R(e^{-t},\theta)\le e^{-\gamma(t^{-3/2}|\theta|)^{2/3}}.$$
Les trois constantes $t_0,\beta,\gamma$ sont strictement positives et indépendantes de $t$ et de $\theta$.

### Q25

> [!INDICATION]
> Passer au module de l’intégrale. Comment utiliser l’alternative de Q24 sans avoir à calculer la frontière entre les deux cas ?

> [!INDICATION]
> Changer de variable pour que les deux exponentielles deviennent indépendantes de $t$, puis vérifier l’intégrabilité du majorant sur la droite.

#### Solution

Notons
$$I(t)=\int_{-\pi}^{\pi}e^{-i\pi^2\theta/(6t^2)}\frac{P(e^{-t}e^{i\theta})}{P(e^{-t})}\,d\theta.$$
La phase a pour module $1$, donc $|I(t)|$ est majoré par l’intégrale de $R(e^{-t},\theta)$. On ne sait pas utiliser partout la première borne de Q24, ni partout la seconde. En revanche, leur **somme** majore $R$ dans les deux cas. Introduisons la fonction positive
$$F(s)=e^{-\beta s^2}+e^{-\gamma|s|^{2/3}}.$$
Pour $0<t\le t_0$, le majorant au point $\theta$ est $F(t^{-3/2}\theta)$. Avec $s=t^{-3/2}\theta$, on trouve
$$\begin{aligned}
|I(t)|&\le t^{3/2}\int_{-\pi t^{-3/2}}^{\pi t^{-3/2}}F(s)\,ds\\
&\le t^{3/2}\int_{\mathbb R}F(s)\,ds.
\end{aligned}$$
Cette dernière intégrale est une constante finie : $F$ est continue, et les deux exponentielles décroissent plus vite que $|s|^{-2}$ à l’infini. Par conséquent,
$$\boxed{I(t)=O(t^{3/2})\qquad(t\to0^+).}$$

> [!METHODE]
> Le facteur $t^{3/2}$ vient de la largeur angulaire : c’est le facteur de changement de variable dans $d\theta$. La preuve d’une borne supérieure n’a pas nécessité d’exploiter les oscillations de la phase.

## Partie E — Conclusion

Il reste à employer ensemble trois résultats de natures différentes : l’identité exacte de Q21, le développement réel de Q16 et la borne intégrale de Q25.

### Q26

> [!INDICATION]
> Comparer les fréquences des phases de Q21 et de Q25 pour le choix de $t$ proposé.

> [!INDICATION]
> Dans le produit final, établir d’un côté le facteur exponentiel et de l’autre la puissance de $t$. Ne remplacer $t$ par sa valeur en fonction de $n$ qu’à la fin.

#### Solution

Pour $n\ge1$, prenons $t=\pi/\sqrt{6n}$. Ce choix donne précisément $\pi^2/(6t^2)=n$, si bien que l’intégrale de Q21 est $I(t)$. Puisque $t$ tend vers $0$ lorsque $n$ tend vers l’infini, on peut appliquer Q25. L’identité exacte donne alors
$$p_n=O\!\left(e^{nt}P(e^{-t})t^{3/2}\right).$$
En exponentiant Q16 et en utilisant $e^{o(1)}=1+o(1)$, on a
$$P(e^{-t})=\sqrt{\frac{t}{2\pi}}\exp\!\left(\frac{\pi^2}{6t}\right)(1+o(1)).$$
Le facteur $\sqrt{t}$ se multiplie par $t^{3/2}$ pour donner $t^2$. D’autre part, le choix de $t$ entraîne $\pi^2/(6t)=nt$, et donc
$$nt+\frac{\pi^2}{6t}=2\pi\sqrt{\frac n6}.$$
L’exposant est ainsi $\pi\sqrt{2n/3}$ et $t^2$ vaut $\pi^2/(6n)$. Il en résulte
$$\boxed{p_n=O\!\left(\frac{\exp(\pi\sqrt{2n/3})}{n}\right).}$$

> [!METHODE]
> On peut retrouver le rayon sans connaître la phase de Q25 : dans le facteur exponentiel à majorer, la fonction $t\mapsto nt+\pi^2/(6t)$ décroît puis croît, avec un minimum là où $n=\pi^2/(6t^2)$. Le rayon choisi équilibre ainsi les deux contributions à l’exposant.

## Bilan

- **Passer d’une somme à une intégrale.** En Q8 et Q15, une intégration par parties sur chaque maille fait apparaître les demi-poids des bornes. La faire d’un seul tenant en ignorant les sauts de $q$ ferait perdre la somme aux entiers.
- **Passer à la limite avec un paramètre.** La domination sur un segment suffit en Q12 ; sur toute la demi-droite, c’est le contrôle uniforme d’un reste alterné qui fonctionne en Q14.
- **Traduire un dénombrement.** Une taille de part donne un facteur géométrique ; le produit de Cauchy additionne les poids. La stabilisation des coefficients puis la majoration des queues justifient le passage au produit infini.
- **Estimer un coefficient.** L’intégration sur un cercle l’isole exactement. Le choix du rayon règle le facteur exponentiel, tandis que le contrôle angulaire apporte la puissance de $t$ qui manquait.

La dernière étape est une majoration du module de l’intégrale, non un développement de cette intégrale. Elle explique à la fois la qualité de la borne obtenue et la raison pour laquelle la constante de l’équivalent de Hardy et Ramanujan ne découle pas de cette preuve.
