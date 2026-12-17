# Mines-Ponts PSI — Maths 1 2022 · Corrigé guidé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | GPT-6.2 Astra | max · vitesse non renseignée | non renseignée | — |
| Révision | GPT-6.2 Sol | ultra · standard | 15/12/2026 | [voir le diff](https://github.com/knoel99/corriges-concours/commit/c670e2fcea8fc02f1b63eddc21e61a431c9b34cb#diff-e1238af31aeffd5291dc79cf1ed5d8cab38897870524061edc158493ee24700d) |

## Présentation du sujet

Dans une partition, $3+1$ et $1+3$ désignent la même décomposition. Pour compter sans introduire d'ordre, on décrit donc une partition par le nombre de fois où chaque taille de part intervient. C'est ce qui explique le produit de séries géométriques au centre du problème.

L'épreuve dure **3 heures, sans calculatrice**, et comporte **26 questions**. Les cinq parties n'ont pas le même rôle :

- **A, Q1–Q5** : construire le produit infini $P$ à partir d'une série $L$ dont on sait prendre l'exponentielle.
- **B, Q6–Q16** : évaluer le logarithme de $P$ près de $1$ sur l'axe réel. La partie délicate est la limite d'une intégrale dont la convergence repose sur des compensations de signe.
- **C, Q17–Q21** : démontrer que $p_n$ est le coefficient de $z^n$ dans $P(z)$, puis extraire ce coefficient par une intégrale.
- **D, Q22–Q25** : sur le cercle de rayon $e^{-t}$, contrôler la taille de $P$ par rapport à sa valeur pour l'angle nul.
- **E, Q26** : choisir le rayon du cercle en fonction de $n$ et réunir les estimations.

**Organisation possible.** Consacrer environ 20 minutes à A, 65 à B, 35 à C, 40 à D, puis 10 à E et 10 à la relecture. Si le passage à la limite de Q14 bloque, on peut exploiter son résultat en Q16. La partie C repart d'un dénombrement élémentaire : Q17–Q19 restent accessibles indépendamment des calculs de B. Pour la relecture, vérifier en priorité le signe des logarithmes en Q15–Q16 et le sens des inégalités dans les exponentielles en Q23–Q24.

## Partie A — Fonctions $L$ et $P$

Le disque de travail est $D=\{z\in\mathbb C:|z|<1\}$. On connaît le logarithme réel ; pour les arguments complexes, la méthode du sujet consiste à dériver une fonction d'une **variable réelle** plutôt qu'à introduire un logarithme complexe.

### Q1
> [!INDICATION]
> Pour la convergence, comparer les modules à une série géométrique. Pour le calcul sur l'axe réel, chercher quelle série géométrique admet $L$ pour primitive nulle en zéro.

#### Solution

Pour chaque $z\in D$, la série $\sum_{n\ge1}|z|^n$ converge. Comme $|z^n/n|\le |z|^n$, la définition de $L(z)$ a un sens et la convergence est absolue.

Fixons maintenant un réel $x$ de module strictement inférieur à $1$. Sur le segment entre $0$ et $x$, la série $\sum_{j\ge0}u^j$ converge normalement, ses termes étant majorés en module par $|x|^j$. On peut l'intégrer terme à terme, y compris si $x<0$ :

$$
\begin{aligned}
L(x)&=\sum_{j=0}^\infty\int_0^x u^j\,du\\
&=\int_0^x\frac{du}{1-u}.
\end{aligned}
$$

Par conséquent, $\boxed{L(x)=-\ln(1-x)}$ pour $-1<x<1$.

### Q2
> [!INDICATION]
> Fixer $z$ et considérer la série en $t$, à coefficients complexes. Sur quel intervalle a-t-on encore $|tz|<1$ ?

#### Solution

Si $z=0$, alors $\Phi$ est nulle sur $\mathbb R$ et sa dérivée aussi. Supposons $z\ne0$. On dispose du développement

$$\Phi(t)=\sum_{n=1}^{\infty}\frac{z^n}{n}t^n$$

pour $|t|<1/|z|$. Il s'agit bien d'un intervalle ouvert contenant les deux extrémités $-1$ et $1$, puisque $|z|<1$. À l'intérieur de son intervalle de convergence, une série entière se dérive terme à terme. Il vient

$$
\begin{aligned}
\Phi'(t)&=\sum_{n=1}^\infty z^n t^{n-1}\\
&=z\sum_{j=0}^\infty(tz)^j.
\end{aligned}
$$

Ainsi, pour tout $t\in[-1,1]$ et tout $z\in D$,

$$\boxed{\Phi'(t)=\frac{z}{1-tz}.}$$

### Q3
> [!INDICATION]
> Dériver le produit $\Psi$ avant de chercher à calculer $e^{L(z)}$. Choisir ensuite la valeur de $t$ où la constante se lit directement.

#### Solution

Par produit et composition,

$$\Psi'(t)=e^{\Phi(t)}\bigl[-z+(1-tz)\Phi'(t)\bigr].$$

La formule de Q2 annule le crochet. Les parties réelle et imaginaire de $\Psi$ ont donc des dérivées nulles sur l'intervalle : $\Psi$ est constante. En zéro, le facteur affine vaut $1$ et $L(0)=0$, donc la constante vaut $1$. À l'autre extrémité, on obtient $(1-z)e^{L(z)}=1$, d'où

$$\boxed{e^{L(z)}=\frac1{1-z}.}$$

> [!METHODE]
> Pour établir une identité entre deux expressions non nulles, il peut être plus simple de montrer que leur quotient a une dérivée nulle le long d'un segment. Ici, cela évite tout choix d'argument complexe.

### Q4
> [!INDICATION]
> Prendre d'abord le module dans la série de $L(z)$. Pour la seconde série, il faut ensuite un majorant sommable en $n$, avec $z$ fixé.

#### Solution

Écrivons $r=|z|$. L'inégalité triangulaire compare le module de la somme à la série obtenue au point réel $r$. D'après Q1,

$$\boxed{|L(z)|\le -\ln(1-r).}$$

Au point $z^n$, cela donne le majorant $L(r^n)$. Pour le comparer à un terme géométrique en $n$, on peut simplement supprimer les dénominateurs $j$ dans sa série :

$$
\begin{aligned}
|L(z^n)|&\le\sum_{j=1}^{\infty}r^{nj}\\
&=\frac{r^n}{1-r^n}\\
&\le\frac{r^n}{1-r}.
\end{aligned}
$$

Le facteur $1/(1-r)$ est indépendant de $n$. La convergence géométrique en $n$ prouve donc la **convergence absolue** de la série $\sum_{n\ge1}L(z^n)$.

### Q5
> [!INDICATION]
> Passer d'abord d'une somme finie à un produit fini. N'utiliser le logarithme réel qu'après avoir particularisé le point $z$.

#### Solution

L'exposant qui définit $P(z)$ est un nombre complexe fini par Q4. Son exponentielle n'est jamais nulle. Pour toute somme partielle, Q3 donne

$$\exp\!\left(\sum_{n=1}^N L(z^n)\right)=\prod_{n=1}^N\frac1{1-z^n}.$$

La continuité de l'exponentielle assure le passage à la limite, donc

$$\boxed{P(z)=\lim_{N\to\infty}\prod_{n=1}^N(1-z^n)^{-1}\ne0.}$$

Pour $z=e^{-t}$ avec $t>0$, tous les $L(z^n)$ sont réels et $P(e^{-t})>0$. On peut donc prendre le logarithme réel de l'exponentielle définissant $P$, puis appliquer Q1 :

$$\boxed{\ln P(e^{-t})=-\sum_{n=1}^{\infty}\ln(1-e^{-nt}).}$$

> [!PIEGE]
> Un produit fini de facteurs non nuls est non nul, mais sa limite pourrait être nulle. C'est la représentation comme exponentielle d'une **somme convergente** qui exclut cette possibilité.

## Partie B — Développement asymptotique en variable réelle

La somme de Q5 va être comparée à une intégrale. Le rôle de $q(u)=u-\lfloor u\rfloor-\tfrac12$ est de mesurer, intervalle par intervalle, la différence entre ces deux quantités. La constante finale exige de conserver les termes de bord.

### Q6
> [!INDICATION]
> Décrire $q$ entre deux entiers consécutifs. Pour la parité, traiter séparément les entiers : la partie entière ne se comporte pas de la même façon en ces points.

#### Solution

Pour $j\le x<j+1$ avec $j\in\mathbb Z$, on a $q(x)=x-j-\tfrac12$. La fonction est affine sur chaque morceau, avec des limites finies aux extrémités, et seulement un nombre fini de sauts sur chaque segment. Elle est donc continue par morceaux sur $\mathbb R$. Ajouter $1$ à $x$ ajoute aussi $1$ à sa partie entière : cela ne change pas $q(x)$.

Si $x$ n'est pas entier, sa partie fractionnaire et celle de $-x$ ont pour somme $1$. Après soustraction de $\tfrac12$, on trouve $q(-x)=-q(x)$. Si $x$ est entier, $q(x)$ et $q(-x)$ valent tous deux $-\tfrac12$. On a dans les deux cas $|q(-x)|=|q(x)|$. Ainsi **$q$ est $1$-périodique et $|q|$ est paire**. Sa description affine donne aussi la borne $|q(x)|\le\tfrac12$.

### Q7
> [!INDICATION]
> Mettre $e^{tu}$ en facteur au dénominateur et utiliser $u\ge1$. Le paramètre $t$ est ici fixé, strictement positif.

#### Solution

Il n'y a pas de singularité en $1$, car $e^t-1>0$. Sur tout segment de $[1,\infty[$, la fonction à intégrer est continue par morceaux. Pour étudier l'infini, observons que $1-e^{-tu}\ge1-e^{-t}$ pour $u\ge1$. Ainsi

$$\left|\frac{q(u)}{e^{tu}-1}\right|\le\frac{1}{2(1-e^{-t})}e^{-tu}.$$

L'exponentielle de droite est intégrable en $u$ à l'infini. **L'intégrale existe et converge absolument pour chaque $t>0$.**

### Q8
> [!INDICATION]
> Scinder l'intégrale aux entiers. Sur chaque intervalle, diviser l'expression affine de $q(u)$ par $u$ avant d'intégrer.

> [!INDICATION]
> Dans la somme des logarithmes, relever le coefficient d'un $\ln j$ intérieur, puis celui du dernier logarithme.

#### Solution

Sur $[j,j+1[$, le quotient vaut $1-(j+\tfrac12)/u$. La valeur à l'extrémité droite ne change pas l'intégrale. Il vient

$$\int_j^{j+1}\frac{q(u)}u\,du=1-\left(j+\tfrac12\right)\bigl(\ln(j+1)-\ln j\bigr).$$

Sommons pour $j$ allant de $1$ à $n-1$. Dans le résultat, $\ln j$ pour $2\le j\le n-1$ a pour coefficient $(j+\tfrac12)-(j-\tfrac12)=1$. Le dernier logarithme n'a qu'une contribution, de coefficient $-(n-\tfrac12)$. Ainsi

$$
\begin{aligned}
\int_1^n\frac{q(u)}u\,du
&=(n-1)+\ln((n-1)!)-\left(n-\tfrac12\right)\ln n\\
&=\ln(n!)+(n-1)-n\ln n-\tfrac12\ln n.
\end{aligned}
$$

En regroupant les termes qui interviendront dans la formule de Stirling, cela devient

$$\boxed{\int_1^n\frac{q(u)}u\,du=\ln\!\left(\frac{n!\,e^n}{n^n\sqrt n}\right)-1.}$$

### Q9
> [!INDICATION]
> La formule de Stirling traite les bornes entières. Que reste-t-il à majorer pour que la borne supérieure puisse tendre vers l'infini par valeurs réelles ?

#### Solution

Pour $x\ge1$, écrivons $m=\lfloor x\rfloor$. Sur le dernier intervalle, $u\ge m$, et il suffit désormais d'une estimation en valeur absolue :

$$\left|\int_m^x\frac{q(u)}u\,du\right|\le\frac{x-m}{2m}.$$

Comme $x-m<1$, cette contribution tend vers zéro. D'autre part, la formule de Stirling s'écrit $n!\sim\sqrt{2\pi n}(n/e)^n$. Elle montre que l'argument du logarithme de Q8 tend vers $\sqrt{2\pi}$, limite strictement positive. On connaît donc la limite de l'intégrale jusqu'à $m$ ; l'estimation du dernier intervalle permet d'affirmer que c'est aussi celle de l'intégrale jusqu'à $x$. D'où

$$\boxed{\int_1^\infty\frac{q(u)}u\,du=\tfrac12\ln(2\pi)-1.}$$

> [!PIEGE]
> Cette intégrale n'est pas absolument convergente. En effet, l'aire sous $|q|$ sur $[j,j+1]$ vaut $1/4$, donc l'intégrale de $|q(u)|/u$ sur cet intervalle est au moins $1/(4(j+1))$. La convergence trouvée utilise les signes de $q$.

### Q10
> [!INDICATION]
> Utiliser Q1 au point $e^{-u}$, puis vérifier l'hypothèse du théorème d'intégration terme à terme sur un intervalle non borné.

#### Solution

Pour $u>0$, on a $e^{-u}\in]0,1[$ et donc

$$-\ln(1-e^{-u})=\sum_{j=1}^\infty\frac{e^{-ju}}{j}.$$

Les termes sont continus, positifs et intégrables sur $]0,\infty[$. Pour justifier que la somme peut être intégrée, calculons

$$\int_0^\infty\frac{e^{-ju}}j\,du=\frac1{j^2}.$$

La somme de ces intégrales de modules est finie et la fonction somme est continue sur $]0,\infty[$. Le théorème d'intégration terme à terme donne à la fois l'intégrabilité de la somme et la valeur de son intégrale. L'identité admise au début du sujet donne, en rétablissant le signe,

$$\boxed{\int_0^\infty\ln(1-e^{-u})\,du=-\frac{\pi^2}{6}.}$$

### Q11
> [!INDICATION]
> L'intégrande ressemble à $\ln u$ quand $t$ est petit, mais il est singulier en $u=0$. Isoler $\ln u$ avant d'essayer de majorer l'erreur.

> [!INDICATION]
> Écrire $(1-e^{-v})/v$ comme l'intégrale d'une exponentielle sur un segment fixe.

#### Solution

La fonction $h(v)=(1-e^{-v})/v$, pour $v>0$, s'écrit

$$h(v)=\int_0^1e^{-sv}\,ds.$$

Son prolongement en zéro vaut $1$. Elle est décroissante, car l'intégrande décroît en $v$ pour chaque $s$. Pour $0<u\le1$, on peut écrire

$$\ln\!\left(\frac{1-e^{-tu}}t\right)-\ln u=\ln h(tu).$$

Comme $h(t)\le h(tu)\le1$, la différence est comprise entre $\ln h(t)$ et zéro sur **tout** l'intervalle $]0,1]$. Elle est bornée pour $t$ fixé et converge uniformément vers zéro quand $t\to0^+$. Le terme singulier restant est intégrable : la primitive $u\ln u-u$ a pour limite zéro en zéro. On en déduit

$$\boxed{\lim_{t\to0^+}\int_0^1\ln\!\left(\frac{1-e^{-tu}}t\right)\,du=\int_0^1\ln u\,du=-1.}$$

### Q12
> [!INDICATION]
> Étudier d'abord le poids de $q(u)$ pour $u$ fixé. Pour passer à l'intégrale, remarquer que le segment d'intégration ne contient pas zéro.

#### Solution

Notons $I_k=[k/2,(k+1)/2]$. Pour $u\in I_k$, on a $u>0$. Définissons le poids $w_t(u)=t/(e^{tu}-1)$ si $t>0$, et $w_0(u)=1/u$. Pour $u$ fixé, l'équivalent $e^{tu}-1\sim tu$ montre que $t\mapsto w_t(u)$ est continue en zéro ; sa continuité pour $t>0$ est immédiate.

Pour appliquer le théorème de continuité d'une intégrale à paramètre, on utilise $e^v-1\ge v$ pour $v\ge0$. Le poids est donc au plus $1/u$, même en $t=0$. En particulier,

$$|q(u)w_t(u)|\le\frac1{2u}.$$

Cette fonction majorante est intégrable sur le segment $I_k$, indépendamment de $t$. Les intégrandes sont continus par morceaux en $u$. Le théorème s'applique et **$u_k:t\mapsto\int_{I_k}q(u)w_t(u)\,du$ est continue sur $\mathbb R_+$**.

### Q13
> [!INDICATION]
> Vérifier le signe directement sur le premier demi-intervalle, puis sur le suivant. Pour estimer un reste alterné, il faudra aussi comparer les modules de deux termes consécutifs.

> [!INDICATION]
> Deux demi-intervalles voisins sont symétriques par rapport à leur extrémité commune. Examiner l'effet de cette réflexion sur $|q|$, puis sur le poids $w_t$.

#### Solution

Sur $]1/2,1[$, la fonction $q(u)=u-\tfrac12$ est positive ; sur $]1,3/2[$, la fonction $q(u)=u-\tfrac32$ est négative. La périodicité donne tous les signes suivants. Sur l'intérieur de chaque $I_k$, le signe est constant, donc on peut déplacer la valeur absolue à l'intérieur de l'intégrale :

$$A_k(t):=|u_k(t)|=\int_{I_k}|q(u)|w_t(u)\,du.$$

**Il y a une inversion de signe dans l'énoncé fourni.** Puisque $w_t>0$, le premier terme est strictement positif et les termes alternent. La bonne relation est

$$\boxed{u_k(t)=(-1)^{k+1}A_k(t).}$$

Comparons les modules. Pour $u\in I_k$, son symétrique dans $I_{k+1}$ est $k+1-u$. Par périodicité et parité, $|q(k+1-u)|=|q(u)|$. Le point réfléchi est à droite de $u$ ; le poids $w_t$ y est donc plus petit, car son dénominateur croît en $u$. Le changement de variable par réflexion donne précisément

$$
\begin{aligned}
A_{k+1}(t)&=\int_{I_k}|q(u)|w_t(k+1-u)\,du\\
&\le A_k(t).
\end{aligned}
$$

Enfin, le poids est majoré par $1/u$, donc par $2/k$ sur $I_k$. En multipliant ce majorant par la longueur $1/2$ et par la borne $1/2$ sur $|q|$, on trouve $A_k(t)\le1/(2k)$. Les modules décroissent ainsi vers zéro. Par le théorème des séries alternées, le module de la somme à partir de l'indice $n$ est majoré par le module du premier terme conservé :

$$\boxed{\left|\sum_{k=n}^\infty u_k(t)\right|\le\frac1{2n}.}$$

> [!METHODE]
> La réflexion, et non la translation d'un demi-pas, assure la comparaison point par point de $|q|$. La dernière borne ne dépend pas de $t$ : c'est cette uniformité, davantage que la convergence pour chaque $t$, qui servira en Q14.

### Q14
> [!INDICATION]
> Chercher l'indice du demi-intervalle qui commence en $1$. Pour échanger limite et somme, utiliser le contrôle du reste plutôt qu'une majoration par une série de modules.

#### Solution

L'intervalle $I_2$ commence en $1$. En juxtaposant les demi-intervalles à partir de celui-ci et en utilisant Q7, on a, pour $t>0$,

$$\int_1^\infty\frac{tq(u)}{e^{tu}-1}\,du=\sum_{k=2}^\infty u_k(t).$$

Pour $t=0$, le même découpage donne la série de somme $\int_1^\infty q(u)/u\,du$, dont l'existence a été démontrée en Q9.

La borne $1/(2n)$ de Q13 est aussi valable en zéro, comme l'autorise l'énoncé. Elle tend vers zéro indépendamment de $t$ : la série de fonctions converge donc uniformément sur $\mathbb R_+$. Ses termes étant continus d'après Q12, sa somme est continue, en particulier en zéro. Sa limite à droite y est sa valeur, d'où, par Q9,

$$\boxed{\lim_{t\to0^+}\int_1^\infty\frac{tq(u)}{e^{tu}-1}\,du=\frac{\ln(2\pi)}2-1.}$$

> [!PIEGE]
> La domination de Q12 suffit sur un demi-intervalle fixé, pas sur $[1,\infty[$ : le majorant $1/(2u)$ n'y est pas intégrable. Le reste **signé** de Q13 permet précisément de franchir cet obstacle.

### Q15
> [!INDICATION]
> Chercher une primitive du poids $t/(e^{tu}-1)$. Intégrer par parties là où $q$ est affine et ne sommer qu'ensuite.

> [!INDICATION]
> À l'extrémité droite de chaque morceau, utiliser la limite à gauche de la fonction affine. Compter combien de fois intervient une borne intérieure.

#### Solution

Fixons $t>0$ et posons $f_t(u)=\ln(1-e^{-tu})$. En dérivant le logarithme, on trouve $f_t'(u)=t/(e^{tu}-1)$. Il s'agit donc d'intégrer $q f_t'$.

Sur $[j,j+1]$, on peut remplacer $q$ par la fonction affine $u-j-\tfrac12$, y compris à l'extrémité droite puisque la valeur ponctuelle ne change pas l'intégrale. Le facteur affine passe de $-\tfrac12$ à $+\tfrac12$ et sa dérivée vaut $1$. L'intégration par parties donne

$$\int_j^{j+1}q(u)f_t'(u)\,du=\frac{f_t(j+1)+f_t(j)}2-\int_j^{j+1}f_t(u)\,du.$$

Dans la somme pour $j$ de $1$ à $m-1$, chaque entier intérieur reçoit deux demi-poids, les deux extrémités un seul. Ainsi

$$\int_1^m q(u)f_t'(u)\,du=\sum_{j=1}^{m}f_t(j)-\frac{f_t(1)}2-\frac{f_t(m)}2-\int_1^m f_t(u)\,du.$$

À l'infini, $f_t(u)\sim-e^{-tu}$ ; l'intégrale et la série de droite convergent et $f_t(m)\to0$. À gauche, la convergence est acquise par Q7. Enfin, Q5 identifie la série de droite à $-\ln P(e^{-t})$. Il reste

$$\boxed{\int_1^\infty\frac{tq(u)}{e^{tu}-1}\,du=-\tfrac12\ln(1-e^{-t})-\ln P(e^{-t})-\int_1^\infty\ln(1-e^{-tu})\,du.}$$

### Q16
> [!INDICATION]
> Compléter l'intégrale sur $[1,\infty[$ en une intégrale sur $]0,\infty[$, pour laquelle le changement de variable $v=tu$ est efficace. Évaluer séparément le morceau ajouté près de zéro.

#### Solution

Notons $I(t)$ le membre de gauche de Q15. En isolant le logarithme cherché, on part de

$$\ln P(e^{-t})=-I(t)-\tfrac12 f_t(1)-\int_1^\infty f_t(u)\,du.$$

Voici les trois contributions à droite.

- Par Q14, $-I(t)=1-\tfrac12\ln(2\pi)+o(1)$.
- Comme $(1-e^{-t})/t\to1$, on a $f_t(1)=\ln t+o(1)$.
- Sur toute la demi-droite positive, le changement de variable $v=tu$ et Q10 donnent $\int_0^\infty f_t(u)\,du=-\pi^2/(6t)$. Quant au morceau qu'il faut retrancher, Q11 donne

$$
\begin{aligned}
\int_0^1 f_t(u)\,du
&=\ln t+\int_0^1\ln\!\left(\frac{1-e^{-tu}}t\right)\,du\\
&=\ln t-1+o(1).
\end{aligned}
$$

Ainsi le terme $-\int_1^\infty f_t$ contribue pour $\pi^2/(6t)+\ln t-1+o(1)$. Les constantes $+1$ et $-1$ se compensent ; le logarithme de $t$ reste avec le coefficient $1-\tfrac12$. Finalement,

$$\boxed{\ln P(e^{-t})=\frac{\pi^2}{6t}+\frac12\ln t-\frac12\ln(2\pi)+o(1).}$$

> [!METHODE]
> Pour exponentier un développement asymptotique, c'est une erreur **additive** $o(1)$ dans le logarithme qui devient un facteur $1+o(1)$. Un simple équivalent de $\ln P(e^{-t})$ ne permettrait pas de retrouver la puissance de $t$ qui intervient en Q26.

## Partie C — Développement de $P$ en série entière

La coordonnée $a_k$ compte les parts de taille $k$. On commence avec des tailles autorisées de $1$ à $N$ ; la stabilisation des coefficients permettra ensuite de supprimer cette restriction.

### Q17
> [!INDICATION]
> Dans une somme de termes positifs ou nuls égale à $n$, chaque terme est au plus $n$. Pour comparer deux valeurs de $N$, prolonger une liste sans changer la somme qu'elle représente.

#### Solution

Pour toute liste de $\mathcal P_{n,N}$, chaque terme $ka_k$ est au plus $n$, donc chaque coordonnée appartient à $\{0,\ldots,n\}$. L'ensemble est inclus dans la puissance cartésienne finie $\{0,\ldots,n\}^N$. Il n'est pas vide : on peut utiliser $n$ parts de taille $1$, soit la liste $(n,0,\ldots,0)$. Cela couvre aussi $n=0$, pour lequel seule la liste nulle convient.

En ajoutant un zéro à la fin de chaque liste, on construit une injection dans $\mathcal P_{n,N+1}$, et donc $p_{n,N}\le p_{n,N+1}$. Si $N+1>n$, une part de taille $N+1$ est impossible ; toutes les listes à l'arrivée se terminent nécessairement par zéro. Supprimer ce zéro donne l'application réciproque. D'où **la croissance, puis la constance pour $N\ge\max(n,1)$**. En particulier, la valeur stabilisée $p_n$ est toujours au moins $1$.

### Q18
> [!INDICATION]
> Quels degrés apparaissent dans la série géométrique de raison $z^N$ ? Dans une liste de longueur $N$, fixer la dernière coordonnée et examiner la somme que doivent encore représenter les précédentes.

#### Solution

Pour $|z|<1$, la série de $1/(1-z^N)$ est la somme des $z^{jN}$ pour $j\ge0$. On prend donc $a_{n,N}=1$ quand $n$ est multiple de $N$, zéro sinon. Le terme constant vaut bien $1$.

Passons au produit. Pour $N=1$, il existe une seule liste, $(n)$, de somme pondérée $n$. Les coefficients sont donc tous égaux à $1$, conformément à la série de $1/(1-z)$. Supposons la formule établie au rang $N-1$. Dans le produit par le nouveau facteur, pour obtenir le degré $n$, on doit prendre un degré $Nj$ dans ce facteur et le degré $n-Nj$ dans l'ancien produit. Par produit de Cauchy, le coefficient cherché est

$$\sum_{j=0}^{\lfloor n/N\rfloor}p_{n-Nj,N-1}.$$

Cette formule a une interprétation exacte : si $a_N=j$, il reste à répartir $n-Nj$ entre les tailles de $1$ à $N-1$. Les valeurs possibles de $j$ classent les listes en ensembles disjoints et exhaustifs ; la somme est donc $p_{n,N}$. Les séries géométriques étant absolument convergentes sur $D$, les produits de Cauchy successifs le sont aussi. La récurrence prouve

$$\boxed{\prod_{k=1}^N(1-z^k)^{-1}=\sum_{n=0}^\infty p_{n,N}z^n.}$$

### Q19
> [!INDICATION]
> Choisir $N$ de sorte que tous les coefficients de la somme jusqu'à $\ell$ aient déjà atteint leur valeur finale. Pour établir la valeur exacte du rayon, penser aussi au point $x=1$.

#### Solution

Fixons $\ell$ et choisissons $N\ge\max(1,\ell)$. Pour $0\le n\le\ell$, Q17 garantit $p_{n,N}=p_n$. Comme $x$ est réel et positif ou nul, les termes de la série de Q18 sont positifs ou nuls. On a donc

$$
\begin{aligned}
\sum_{n=0}^{\ell}p_nx^n
&\le\sum_{n=0}^{\infty}p_{n,N}x^n\\
&=\prod_{k=1}^N(1-x^k)^{-1}.
\end{aligned}
$$

Chaque facteur étant au moins égal à $1$, les produits finis croissent vers $P(x)$ d'après Q5. Cela prouve la majoration annoncée, pour tout $\ell$, par le même nombre $P(x)$.

Il en résulte que la série $\sum p_n x^n$ converge pour chaque $x\in[0,1[$ : ses sommes partielles sont croissantes et bornées. Son rayon est au moins $1$. S'il était strictement supérieur à $1$, la série convergerait en $1$, alors que son terme général y est $p_n\ge1$. Ainsi **le rayon de convergence vaut $1$**.

### Q20
> [!INDICATION]
> Annuler d'abord les coefficients identiques dans la différence des deux séries. Il ne restera à estimer qu'une queue, à l'aide d'une série convergente indépendante de $N$.

#### Solution

Les deux séries indiquées sont absolument convergentes pour $z\in D$, par Q18 et Q19. Pour $n\le N$, la différence $p_n-p_{n,N}$ est nulle ; pour $n>N$, elle est positive ou nulle et au plus égale à $p_n$. Par conséquent,

$$
\begin{aligned}
\left|\sum_{n=0}^\infty p_nz^n-\sum_{n=0}^\infty p_{n,N}z^n\right|
&\le\sum_{n>N}(p_n-p_{n,N})|z|^n\\
&\le\sum_{n>N}p_n|z|^n.
\end{aligned}
$$

Ce dernier membre tend vers zéro car c'est le reste d'une série convergente. La somme de coefficients $p_{n,N}$ représente, par Q18, le produit fini dont Q5 donne la limite. On a donc bien

$$\boxed{P(z)=\sum_{n=0}^\infty p_n z^n.}$$

> [!PIEGE]
> La convergence de chaque coefficient quand $N\to\infty$ n'autorise pas, à elle seule, un passage à la limite dans la somme. La majoration de la queue est l'argument qui le justifie, même pour $z$ non réel.

### Q21
> [!INDICATION]
> Sur le cercle de rayon $r=e^{-t}$, le terme de degré $k$ porte la fréquence $k$. Comment faire disparaître toutes les fréquences sauf celle d'indice $n$ par intégration sur une période ?

#### Solution

En posant $r=e^{-t}\in]0,1[$, Q20 donne

$$P(re^{i\theta})=\sum_{k=0}^\infty p_kr^k e^{ik\theta}.$$

La convergence est normale sur $[-\pi,\pi]$, car le module du terme d'indice $k$ est $p_kr^k$ et ces nombres sont sommables. La multiplication par $e^{-in\theta}$ ne change pas ce majorant. On intègre donc terme à terme. Pour $k\ne n$, l'exponentielle $e^{i(k-n)\theta}$ a une intégrale nulle sur une période ; pour $k=n$, on intègre la constante $1$. Il reste

$$\int_{-\pi}^{\pi}e^{-in\theta}P(re^{i\theta})\,d\theta=2\pi p_n r^n.$$

On divise par $2\pi r^n$, puis on sort le facteur positif $P(r)$ pour faire apparaître le rapport dont la partie D estimera le module. C'est la formule (1) :

$$\boxed{p_n=\frac{e^{nt}P(e^{-t})}{2\pi}\int_{-\pi}^{\pi}e^{-in\theta}\frac{P(e^{-t}e^{i\theta})}{P(e^{-t})}\,d\theta.}$$

## Partie D — Contrôle de $P$

Le module de $P(xe^{i\theta})$ est au plus $P(x)$ par positivité des coefficients, mais cette inégalité seule ne mesure pas la décroissance quand l'angle s'éloigne de zéro. On revient donc au **produit**. Notons $M_x(\theta)=|P(xe^{i\theta})|/P(x)$ pour $0\le x<1$.

### Q22
> [!INDICATION]
> Exprimer le module du quotient de deux facteurs à l'aide de Q3 et de $|e^w|=e^{\Re w}$. Quel est le signe des termes de la différence qui apparaît à l'exposant ?

> [!INDICATION]
> Dans le facteur d'indice $m$ du produit de $P(xe^{i\theta})$, le rayon et l'angle ont tous deux changé. Faire les deux substitutions avant de multiplier les majorations.

#### Solution

Q3 transforme le quotient $(1-x)/(1-xe^{i\theta})$ en l'exponentielle de $L(xe^{i\theta})-L(x)$. Comme $L(x)$ est réel, l'exposant à considérer pour le module est

$$\Re L(xe^{i\theta})-L(x)=-\sum_{k=1}^\infty\frac{x^k}{k}(1-\cos(k\theta)).$$

La prise de partie réelle est licite par convergence absolue. Tous les termes après le signe moins sont positifs ou nuls. En supprimant ceux d'indice $k\ge2$, on **augmente** l'exposant. Ainsi

$$\boxed{\left|\frac{1-x}{1-xe^{i\theta}}\right|\le\exp\bigl(-x(1-\cos\theta)\bigr).}$$

Pour le facteur d'indice $m$, il faut remplacer $x$ par $x^m$ et $\theta$ par $m\theta$. En multipliant jusqu'à $N$, on obtient comme majorant l'exponentielle de $-\sum_{m=1}^Nx^m(1-\cos(m\theta))$. À gauche, le quotient de produits tend en module vers $M_x(\theta)$, car le produit au dénominateur tend vers $P(x)>0$. À droite, les deux séries géométriques convergent absolument. Leur terme d'indice zéro se compense dans la différence, si bien que

$$
\begin{aligned}
-\sum_{m=1}^\infty x^m(1-\cos(m\theta))
&=-\sum_{m=0}^\infty x^m+\Re\sum_{m=0}^\infty(xe^{i\theta})^m\\
&=-\frac1{1-x}+\Re\!\left(\frac1{1-xe^{i\theta}}\right).
\end{aligned}
$$

L'exponentielle de cette dernière expression est **le majorant demandé de $M_x(\theta)$**.

### Q23
> [!INDICATION]
> Rationaliser le dénominateur complexe. Dans son module au carré, faire apparaître un terme qui ne dépend que de $x$ et un terme qui s'annule à l'angle nul.

> [!INDICATION]
> Pour minorer une fraction positive, majorer son dénominateur. Selon lequel des deux termes domine, on ne conserve pas la même dépendance en $\theta$.

#### Solution

Posons $a=1-x$ et $b=x(1-\cos\theta)$. Ainsi $a>0$ et $b\ge0$. Le dénominateur commun utile est

$$|1-xe^{i\theta}|^2=a^2+2b.$$

La partie réelle de $(1-xe^{i\theta})^{-1}$ a pour numérateur $1-x\cos\theta=a+b$ sur ce dénominateur. Notons $\Delta$ l'opposé de l'exposant final de Q22. On trouve

$$
\begin{aligned}
\Delta&=\frac1a-\frac{a+b}{a^2+2b}\\
&=\frac{(2-a)b}{a(a^2+2b)}\\
&=\frac{(1+x)b}{a(a^2+2b)}.
\end{aligned}
$$

En minorant $1+x$ par $1$, on obtient précisément

$$\Delta\ge\frac{x(1-\cos\theta)}{(1-x)\bigl((1-x)^2+2x(1-\cos\theta)\bigr)}.$$

Supposons désormais $x\ge1/2$.

- **Si $b\le a^2$**, alors $a^2+2b\le3a^2$. Le minorant de $\Delta$ est donc au moins $b/(3a^3)$. Or $b\ge(1-\cos\theta)/2$. Comme $M_x(\theta)\le e^{-\Delta}$, on a

$$M_x(\theta)\le\exp\!\left(-\frac{1-\cos\theta}{6(1-x)^3}\right).$$

- **Si $b\ge a^2$**, on a cette fois $a^2+2b\le3b$. Le facteur $b$ est strictement positif et se simplifie, d'où $\Delta\ge1/(3a)$. On obtient alors

$$M_x(\theta)\le\exp\!\left(-\frac{1}{3(1-x)}\right).$$

Ces deux cas couvrent tous les angles. Il s'agit d'une **alternative**, pas de deux estimations affirmées simultanément.

### Q24
> [!INDICATION]
> Une comparaison de $1-\cos\theta$ à $\theta^2$ près de zéro ne suffit pas à elle seule. Utiliser la concavité du sinus sur un segment, ou prolonger un quotient en zéro et prendre son minimum.

> [!INDICATION]
> Pour $x=e^{-t}$, comparer $1-x$ à $t$. Dans le second cas de Q23, se servir de la borne $|\theta|\le\pi$ pour introduire la puissance de l'angle.

#### Solution

Par concavité, sur $[0,\pi/2]$, le graphe du sinus est au-dessus de la corde qui joint ses extrémités : $\sin v\ge2v/\pi$. En appliquant cette inégalité à $v=|\theta|/2$ puis en élevant au carré, on obtient

$$1-\cos\theta\ge\frac{2}{\pi^2}\theta^2\qquad(-\pi\le\theta\le\pi).$$

La constante $\alpha=2/\pi^2$ convient donc sur tout le segment.

Choisissons $t_0=\ln 2$. Pour $0<t\le t_0$, on a $e^{-t}\ge1/2$, ce qui permet d'appliquer Q23. De plus $1-e^{-t}\le t$ puisque $e^{-t}\ge1-t$.

Dans le premier cas de Q23, on minore le numérateur $1-\cos\theta$ et on majore le dénominateur $6(1-e^{-t})^3$. On en tire

$$M_{e^{-t}}(\theta)\le \exp\!\left(-\frac{\alpha\theta^2}{6t^3}\right).$$

C'est la première estimation avec $\beta=\alpha/6$. Dans le second cas, on a d'abord $M_{e^{-t}}(\theta)\le e^{-1/(3t)}$. Pour l'écrire à l'échelle angulaire de la première estimation, notons que

$$(t^{-3/2}|\theta|)^{2/3}=\frac{|\theta|^{2/3}}t.$$

Si $\gamma=1/(3\pi^{2/3})$, le produit de cette expression par $\gamma$ ne dépasse pas $1/(3t)$. Par décroissance de $s\mapsto e^{-s}$, on a bien dans ce second cas

$$M_{e^{-t}}(\theta)\le\exp\!\left(-\gamma(t^{-3/2}|\theta|)^{2/3}\right).$$

### Q25
> [!INDICATION]
> Une estimation en module suffit : la phase oscillante ne coûte rien. Chercher un seul majorant utilisable sans connaître le cas de Q24 qui s'applique.

> [!INDICATION]
> Dans les deux exponentielles, lire la même variable angulaire redimensionnée. Quel facteur le changement de variable produit-il devant l'intégrale ?

#### Solution

Notons $J(t)$ l'intégrale à estimer. Le module de $e^{-i\pi^2\theta/(6t^2)}$ vaut $1$ pour tout angle réel. L'inégalité triangulaire donne donc

$$|J(t)|\le \int_{-\pi}^{\pi} M_{e^{-t}}(\theta)\,d\theta.$$

Pour chaque angle et $0<t\le t_0$, au moins une des deux bornes de Q24 est valable. La **somme** des deux majorants, tous deux positifs, convient alors pour tous les angles. En posant $v=\theta/t^{3/2}$ dans l'intégrale de cette somme, on obtient

$$|J(t)|\le t^{3/2}\int_{-\pi/t^{3/2}}^{\pi/t^{3/2}}\left(e^{-\beta v^2}+e^{-\gamma |v|^{2/3}}\right)\,dv.$$

L'intégrande est continu et, pour $|v|\to\infty$, chaque terme est $o(|v|^{-2})$ par croissances comparées. Étendre les bornes à $\mathbb R$ fournit donc une constante finie indépendante de $t$. Il s'ensuit que

$$\boxed{J(t)=O(t^{3/2})\qquad(t\to0^+).}$$

> [!PIEGE]
> Une alternative « majoré par $A$ **ou** par $B$ » permet de majorer par $\max(A,B)$, donc ici par $A+B$. Prendre le minimum demanderait que **les deux** bornes soient valables au même point.

## Partie E — Conclusion

Il reste à faire coïncider les phases de Q21 et Q25. Le rayon dépendra donc de l'indice du coefficient à estimer.

### Q26
> [!INDICATION]
> Identifier les coefficients de $\theta$ dans les deux phases. Rassembler ensuite les exponentielles d'une part et les puissances de $t$ d'autre part.

#### Solution

Pour $n\ge1$, prenons $t=t_n=\pi/\sqrt{6n}$. Alors $\pi^2/(6t_n^2)=n$. La phase de Q25 est exactement le facteur $e^{-in\theta}$ de la formule (1). De plus $t_n\to0$, de sorte que les estimations asymptotiques sont applicables.

En exponentiant Q16, on obtient, car $e^{o(1)}=1+o(1)$,

$$P(e^{-t})=\sqrt{\frac{t}{2\pi}}\,\exp\!\left(\frac{\pi^2}{6t}\right)(1+o(1)).$$

Dans Q21, la partie angulaire est $O(t_n^{3/2})$ par Q25. Son produit par le facteur $\sqrt{t_n}$ de la formule précédente est donc $O(t_n^2)$. En conservant aussi le facteur extérieur $e^{nt_n}$ de Q21, il vient

$$p_n=O\!\left(t_n^2\exp\!\left(nt_n+\frac{\pi^2}{6t_n}\right)\right).$$

La relation de choix du paramètre donne $\pi^2/(6t_n)=nt_n$. L'exposant vaut donc $2nt_n=\pi\sqrt{2n/3}$. Enfin, $t_n^2=\pi^2/(6n)$, d'où

$$\boxed{p_n=O\!\left(\frac{\exp(\pi\sqrt{2n/3})}{n}\right)\qquad(n\to\infty).}$$

> [!METHODE]
> On peut aussi retrouver le rayon choisi en minimisant l'exposant $nt+\pi^2/(6t)$ pour $t>0$. Les deux termes sont égaux au minimum. Cette optimisation explique la constante dans l'exponentielle ; le dénominateur $n$, lui, exige aussi l'estimation angulaire.

## Bilan

- **Pour justifier un passage à la limite**, identifier la variable qui doit être contrôlée uniformément. En Q12, une domination sur un segment suffit ; en Q14, c'est la borne uniforme du reste alterné qui permet de sommer ces segments jusqu'à l'infini.
- **Pour comparer une somme à une intégrale**, l'intégration par parties sur chaque intervalle de régularité garde trace des deux demi-poids de bord. C'est ainsi que le terme logarithmique de Q16 est déterminé avec son coefficient exact.
- **Pour passer du dénombrement à l'analyse**, une taille de part fournit un facteur géométrique ; la stabilisation contrôle les premiers coefficients et la convergence absolue contrôle la queue. L'orthogonalité des exponentielles permet ensuite d'isoler un coefficient.
- **Pour lire la précision du résultat**, distinguer le contrôle de la taille et le calcul d'un équivalent. En Q25, le passage au module suffit pour obtenir une largeur effective d'ordre $t^{3/2}$ dans la majoration. Il ne calcule pas le terme principal de l'intégrale : la constante de l'équivalent de Hardy et Ramanujan, citée dans l'épilogue, ne s'en déduit pas.
