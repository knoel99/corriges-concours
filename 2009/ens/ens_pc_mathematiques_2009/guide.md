# ENS PC — Mathématiques 2009 · Corrigé guidé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | GPT-6.2 Sol | ultra · standard | non renseignée | — |

## Présentation du sujet

L’épreuve de mathématiques de la filière PC est commune aux ENS de Paris, Lyon et Cachan. Elle dure quatre heures, sans calculatrice. Son objectif est de localiser toutes les racines réelles d’un polynôme en construisant une réunion finie d’intervalles à partir des seuls calculs sur le polynôme.

- **Partie A** — On construit un rayon d’exclusion par la formule de Taylor et on le compare à la distance aux racines. Cette partie mobilise la continuité, les dérivées latérales, le théorème des accroissements finis et les limites.
- **Partie B** — On cherche des bornes sur les racines à partir des coefficients. La monotonie d’une expression normalisée et les comparaisons de termes successifs sont les outils principaux.
- **Partie C** — On combine les deux parties pour prouver la terminaison du balayage et sa précision, puis on fait la même vérification avec des rayons approchés.

QA.1 à QA.6 et QB.1 à QB.4 sont accessibles avec les outils de base. Dans la partie A, la factorisation de QA.7.2 sert à la fois pour l’existence des dérivées et pour la borne de QA.8. Réservez du temps à la partie C. Un dessin au brouillon des points testés et de l’intervalle conservé aide à repérer quels bords doivent être inclus.

## A — Fonction d’exclusion associée à un polynôme

Soit $P(X)=\sum_{k=0}^n a_kX^k$ de degré $n\geq 1$. On note $Z$ son ensemble, supposé non vide, de racines réelles. On utilise la fonction

$$
M(x,t)=|P(x)|-\sum_{k=1}^n \frac{|P^{(k)}(x)|}{k!}t^k.
$$

La formule de Taylor exacte d’un polynôme réunit ses dérivées en un même point. Prendre les modules des termes de degré positif transforme ce développement en un certificat d’absence de racines. Les questions suivantes étudient comment varie la borne ainsi construite.

**Rappels de cours.** Le théorème des valeurs intermédiaires donne l’existence d’un zéro à partir de deux signes, et la stricte monotonie donne l’unicité. Les valeurs absolues sont continues partout. Pour les dériver, on doit examiner ce qui se passe lorsque leur argument s’annule. Une borne sur $|m'|$ pourra être étendue d’un segment à l’autre en utilisant la continuité aux points de raccordement.

### QA.1

> [!INDICATION]
> Sur la demi-droite positive, comparez les monômes en deux points distincts. Quel coefficient garantit une variation stricte même si certaines dérivées en $x$ s’annulent ?

#### Solution

Pour $x$ fixé, chaque terme $t\mapsto |P^{(k)}(x)|t^k/k!$ est croissant au sens large sur $[0,+\infty[$. Celui d’indice $n$ est strictement croissant, car son coefficient vaut $|a_n|>0$. Ainsi $M(x,\cdot)$ est continue et strictement décroissante sur cet intervalle. On a $M(x,0)=|P(x)|$ et $M(x,t)\to-\infty$ quand $t\to+\infty$. Le théorème des valeurs intermédiaires et la stricte décroissance donnent **un unique zéro $m(x)$ positif ou nul**.

L’égalité $M(x,m(x))=0$ donne l’identité de référence.

$$
|P(x)|-\sum_{k=1}^n\frac{|P^{(k)}(x)|}{k!}m(x)^k=0 \tag{1}
$$

> [!PIEGE]
> La dérivée de $M(x,\cdot)$ peut s’annuler en $0$. La stricte décroissance se lit en comparant ses valeurs en deux points distincts. Le terme dominant suffit à rendre cette comparaison stricte.

### QA.2

> [!INDICATION]
> Écrivez l’équation du rayon sous la forme d’un trinôme en $t$, puis complétez le carré en tenant compte de $t\geq 0$.

> [!INDICATION]
> Séparez d’abord les régimes $|x|<1$ et $|x|>1$. Pour étudier les pentes latérales, tenez aussi compte du changement de signe de $x$ en zéro.

#### Solution

Pour $P(X)=X^2-1$, l’équation $M(x,t)=0$ équivaut à

$$
t^2+2|x|t=|x^2-1|.
$$

En complétant le carré puis en prenant la racine carrée positive ou nulle de $(t+|x|)^2$, on obtient

$$
\boxed{m(x)=-|x|+\sqrt{x^2+|x^2-1|}}.
$$

Cette expression est continue sur $\mathbb R$. Sur $]-1,1[$, elle vaut $1-|x|$. Pour $|x|>1$, elle vaut $\sqrt{2x^2-1}-|x|$. Ces expressions sont dérivables sur chacun des quatre intervalles ouverts délimités par $-1$, $0$ et $1$. Sur $]-\infty,-1[$, la dérivée vaut $1+2x/\sqrt{2x^2-1}$. Sur $]1,+\infty[$, elle vaut $-1+2x/\sqrt{2x^2-1}$. Les formules de chaque côté s’étendent de façon dérivable jusqu’à l’extrémité concernée, d’où les pentes latérales suivantes.

- En $-1$, les dérivées à gauche et à droite valent respectivement $-1$ et $1$.
- En $0$, elles valent respectivement $1$ et $-1$.
- En $1$, elles valent respectivement $-1$ et $1$.

> [!METHODE]
> Pour calculer une dérivée latérale, utilisez le prolongement de la formule du bon côté. Par exemple, près de $1$ à gauche on prolonge $1-x$, alors qu’à droite on prolonge $-x+\sqrt{2x^2-1}$. Les deux prolongements prennent bien la même valeur en $1$.

### QA.3

> [!INDICATION]
> Évaluez $M(x,t)$ en $t=0$ puis utilisez l’unicité établie en QA.1.

#### Solution

Par unicité du zéro de $M(x,\cdot)$ sur $[0,+\infty[$, on a $m(x)=0$ exactement quand $M(x,0)=0$. Or $M(x,0)=|P(x)|$. Ainsi **les zéros de $m$ sont exactement les racines réelles de $P$**.

### QA.4

> [!INDICATION]
> Développez $P(y)$ autour de $x$. Isolez $P(x)$ avant d’appliquer l’inégalité triangulaire.

> [!INDICATION]
> Comparez ensuite les valeurs de $M(x,\cdot)$ aux rayons $|y-x|$ et $m(x)$.

#### Solution

La formule de Taylor au point $x$ est exacte pour $P$.

$$
P(y)=P(x)+\sum_{k=1}^n\frac{P^{(k)}(x)}{k!}(y-x)^k.
$$

En isolant $P(x)$ et en appliquant l’inégalité triangulaire, on obtient

$$
|P(y)|\geq |P(x)|-\sum_{k=1}^n\frac{|P^{(k)}(x)|}{k!}|y-x|^k.
$$

Le membre de droite est $M(x,|y-x|)$. Si $P(x)\ne 0$ et $|y-x|<m(x)$, la stricte décroissance de $M(x,\cdot)$ donne

$$
M(x,|y-x|)>0.
$$

Ainsi **$P(y)\ne 0$ sur l’intervalle ouvert de centre $x$ et de rayon $m(x)$**.

> [!PIEGE]
> La preuve exclut tout point à une distance strictement inférieure au rayon. Au bord, on obtient seulement $|P(y)|\geq 0$. Pour $P(X)=X$, le bord de la zone d’exclusion peut précisément être la racine $0$.

### QA.5

> [!INDICATION]
> Appliquez QA.4 à une racine qui réalise le minimum définissant $d(x,Z)$. Examinez séparément le cas $x\in Z$.

#### Solution

Si $x\in Z$, alors $m(x)$ et $d(x,Z)$ sont tous deux nuls. Si $x\notin Z$, QA.4 implique que chaque $z\in Z$ vérifie $|x-z|\geq m(x)$. En prenant le minimum sur l’ensemble fini non vide $Z$, il vient

$$
\boxed{m(x)\leq d(x,Z)}.
$$

### QA.6.1

> [!INDICATION]
> Évaluez $M(x,\cdot)$ de part et d’autre de son zéro. Pour transporter un signe en $y$, gardez le second argument fixé et faites varier seulement le premier.

#### Solution

Fixons $\varepsilon>0$ et supposons $m(x)>\varepsilon$. La stricte décroissance de $M(x,\cdot)$, qui s’annule en $m(x)$, donne

$$
M(x,m(x)+\varepsilon)<0.
$$

$$
M(x,m(x)-\varepsilon)>0.
$$

Pour chaque $t$ fixé, l’application $u\mapsto M(u,t)$ est continue, car les dérivées de $P$ et la valeur absolue sont continues. Il existe donc un même $\eta>0$ tel que, pour tout $y$ vérifiant $|y-x|<\eta$, **les deux signes stricts persistent**.

$$
M(y,m(x)+\varepsilon)<0.
$$

$$
M(y,m(x)-\varepsilon)>0.
$$

### QA.6.2

> [!INDICATION]
> Repérez lequel des deux points de test de QA.6.1 reste toujours dans le domaine de monotonie de $M(x,\cdot)$.

#### Solution

Si $m(x)\leq\varepsilon$, la stricte décroissance en $t$ donne encore $M(x,m(x)+\varepsilon)<0$. Par continuité en la première variable, il existe $\eta>0$ tel que, si $|y-x|<\eta$, alors

$$
\boxed{M(y,m(x)+\varepsilon)<0}.
$$

### QA.6.3

> [!INDICATION]
> Chaque signe de $M(y,t)$ place son zéro d’un côté de $t$. Si l’un des points de test manque, servez-vous de la contrainte $m(y)\geq 0$.

> [!INDICATION]
> Si vous obtenez une borne large, appliquez les deux questions précédentes à une tolérance plus petite que celle demandée.

#### Solution

Soit $\delta>0$ et appliquons QA.6.1 ou QA.6.2 avec $\varepsilon=\delta/2$. Pour $y$ suffisamment proche de $x$, la borne supérieure de ces questions et la décroissance de $M(y,\cdot)$ donnent $m(y)<m(x)+\varepsilon$. Si $m(x)>\varepsilon$, la borne inférieure de QA.6.1 donne $m(y)>m(x)-\varepsilon$. Si $m(x)\leq\varepsilon$, on a directement $m(y)\geq m(x)-\varepsilon$, car $m(y)\geq 0$. Dans les deux cas $|m(y)-m(x)|<\delta$. **La fonction $m$ est continue sur $\mathbb R$.**

### QA.7.1

> [!INDICATION]
> Soustrayez les deux versions de (1). Dans une différence de produits, ajoutez puis retranchez le produit qui prend le coefficient en $x+h$ et la puissance de $m$ en $x$.

#### Solution

Soustrayons l’égalité (1) en $x$ de la même égalité en $x+h$. Dans chaque différence de produits, ajoutons puis retranchons $|P^{(k)}(x+h)|m(x)^k$. Le terme de différence des coefficients d’indice $n$ est nul, car $P^{(n)}$ est constante. En divisant par $h\ne 0$, il reste

$$
\begin{aligned}
&\frac{|P(x+h)|-|P(x)|}{h}\\
&\ \ -\sum_{k=1}^n |P^{(k)}(x+h)|\frac{m(x+h)^k-m(x)^k}{hk!}\\
&\ \ -\sum_{k=1}^{n-1}\frac{|P^{(k)}(x+h)|-|P^{(k)}(x)|}{hk!}m(x)^k=0.
\end{aligned}
$$

L’identité algébrique utilisée se vérifie en développant son membre de droite.

$$
ab-cd=a(b-d)+(a-c)d.
$$

On prend ici $a=|P^{(k)}(x+h)|$ et $c=|P^{(k)}(x)|$. Les facteurs $b$ et $d$ sont les puissances correspondantes de $m$. Cette disposition conserve le même facteur $m(x)^k$ dans toute la seconde somme.

### QA.7.2

> [!INDICATION]
> Isolez le taux d’accroissement de $m$. La factorisation de $u^k-v^k$ permet de le faire apparaître dans les termes de la première somme de QA.7.1.

> [!INDICATION]
> Calculez la limite du facteur qui le multiplie avant de diviser. Pour les autres termes, déterminez le signe local de chaque dérivée du polynôme.

#### Solution

Dans la première somme de QA.7.1, la différence des puissances se factorise sous la forme

$$
m(x+h)^k-m(x)^k=(m(x+h)-m(x))\sum_{j=0}^{k-1}m(x+h)^{k-1-j}m(x)^j.
$$

Ainsi le coefficient de $(m(x+h)-m(x))/h$, lorsqu’on isole ce quotient, tend par continuité de $m$ vers

$$
D(x)=\sum_{k=1}^n\frac{|P^{(k)}(x)|}{(k-1)!}m(x)^{k-1}.
$$

Ici $m^0$ désigne la fonction constante $1$. Puisque $P(x)\ne 0$, QA.3 donne $m(x)>0$, et le terme d’indice $n$ assure $D(x)>0$. Pour $0\leq k<n$, chaque $P^{(k)}(x)$ est non nul. La dérivée de $|P^{(k)}|$ en $x$ vaut donc $P^{(k+1)}(x)\operatorname{signe}(P^{(k)}(x))$, avec $P^{(0)}=P$. Les autres quotients de QA.7.1 ont ainsi une limite. En isolant le taux d’accroissement de $m$ et en réindexant la somme du numérateur, on obtient

$$
\boxed{m'(x)=
\frac{P'(x)\operatorname{signe}(P(x))-
\displaystyle\sum_{k=2}^n\frac{P^{(k)}(x)\operatorname{signe}(P^{(k-1)}(x))}{(k-1)!}m(x)^{k-1}}
{\displaystyle\sum_{k=1}^n\frac{|P^{(k)}(x)|}{(k-1)!}m(x)^{k-1}}}.
$$

> [!METHODE]
> L’identité de QA.7.1 contient deux variations distinctes. Celle des coefficients est calculable à partir du polynôme. Celle des puissances de $m$ donne le taux d’accroissement inconnu. La factorisation donne son coefficient par continuité, sans supposer au préalable que $m$ est dérivable.

### QA.7.3

> [!INDICATION]
> Si $g(x)=0$, écrivez le développement à l’ordre un de $g(x+h)$, puis passez à la valeur absolue avant de diviser par $h$.

> [!INDICATION]
> Pour tester l’égalité des pentes à gauche et à droite, revenez au point de QA.2 où $P'$ s’annule.

#### Solution

Si $g$ est dérivable en $x$ et $g(x)=0$, son développement à l’ordre un donne

$$
|g(x+h)|=|g'(x)|\,|h|+o(|h|).
$$

Les dérivées latérales de $|g|$ en $x$ valent alors $-|g'(x)|$ à gauche et $|g'(x)|$ à droite. Si $g(x)\ne 0$, les deux valent $\operatorname{signe}(g(x))g'(x)$. En appliquant ces résultats à $P$ et à ses dérivées, tous les quotients autres que celui de $m$ dans QA.7.1 ont une limite de chaque côté. Le coefficient du quotient de $m$ tend toujours vers $D(x)>0$, puisque $P(x)\ne 0$. **Les deux dérivées latérales de $m$ existent.**

Elles peuvent différer. Pour $P(X)=X^2-1$ en $x=0$, on a $P(0)\ne 0$ et $P'(0)=0$. QA.2 donne $m'_-(0)=1$ et $m'_+(0)=-1$.

On peut préciser la non-dérivabilité dans le cas de l’énoncé. Le passage de la pente gauche à la pente droite d’un terme $|P^{(k)}|$ qui s’annule augmente sa pente de $2|P^{(k+1)}(x)|$. Dans l’équation du taux d’accroissement de $m$, tous ces termes apparaissent avec un signe moins et des poids strictement positifs. Pour le plus grand indice $k<n$ tel que $P^{(k)}(x)=0$, la dérivée suivante est non nulle, grâce à la maximalité ou à $P^{(n)}=n!a_n$. Au moins une contribution est donc strictement négative, d’où $m'_+(x)<m'_-(x)$ dans cette situation.

### QA.7.4

> [!INDICATION]
> Dans (1) appliquée en $z+h$, sortez un seul facteur $m(z+h)$. Comparez ensuite la limite du facteur restant et celle du taux d’accroissement de $P$ en $z$.

#### Solution

Supposons désormais jusqu’à la fin de la partie A que toutes les racines réelles de $P$ sont simples. Soit $z\in Z$. On a $m(z)=0$ et $P'(z)\ne 0$. En appliquant (1) en $z+h$, puis en factorisant par $m(z+h)$ et en divisant par $|h|$, on trouve

$$
\frac{|P(z+h)|}{|h|}=\frac{m(z+h)}{|h|}
\left(|P'(z+h)|+\sum_{k=2}^n\frac{|P^{(k)}(z+h)|}{k!}m(z+h)^{k-1}\right).
$$

Quand $h\to 0$, le membre de gauche et le facteur entre parenthèses tendent tous deux vers $|P'(z)|>0$, le second par continuité de $m$ en $z$. Il en résulte

$$
\lim_{h\to 0}\frac{m(z+h)}{|h|}=1.
$$

En rétablissant le signe de $h$ au dénominateur du taux d’accroissement, on obtient

$$
\boxed{m'_-(z)=-1}.
$$

$$
\boxed{m'_+(z)=1}.
$$

> [!METHODE]
> La racine simple fournit un terme non nul au premier ordre. Elle explique le comportement local $m(z+h)=|h|+o(|h|)$ et la valeur à choisir pour prolonger le quotient de QA.10.

### QA.8

> [!INDICATION]
> Majorez le numérateur de QA.7.2 terme à terme et comparez avec son dénominateur.

> [!INDICATION]
> Repérez les points où cette formule est indisponible. Combien y en a-t-il dans un segment, et quelles sont les hypothèses du théorème des accroissements finis sur les segments obtenus ?

#### Solution

À tout point où les $P^{(k)}$ pour $0\leq k<n$ sont non nuls, l’inégalité triangulaire majore le module du numérateur de QA.7.2 par $D(x)$. Le terme $|P'(x)|$ correspond à $k=1$ dans cette somme. On a donc $|m'(x)|\leq 1$ en tout tel point.

Pour $x<y$, subdivisons $[x,y]$ aux zéros intérieurs des polynômes $P,P',\ldots,P^{(n-1)}$. Ils sont en nombre fini, chaque polynôme étant non nul. Sur chaque sous-intervalle fermé, $m$ est continue, et elle est dérivable à l’intérieur avec $|m'|\leq 1$. Le théorème des accroissements finis borne le module de la variation de $m$ sur chaque sous-intervalle par sa longueur. On somme ces bornes par l’inégalité triangulaire. Le cas $x=y$ est immédiat et le cas $x>y$ s’obtient par symétrie. On en déduit

$$
\boxed{|m(y)-m(x)|\leq |y-x|}.
$$

> [!PIEGE]
> Le théorème des accroissements finis exige la dérivabilité à l’intérieur du segment considéré. En plaçant les points exceptionnels aux extrémités des sous-segments, la continuité à ces points suffit.

### QA.9.1

> [!INDICATION]
> Normalisez (1) par le module du terme dominant de $P$. Dans chaque produit de la somme, isolez une puissance de $m(x)/|x|$.

> [!INDICATION]
> Identifiez le terme dominant de $P^{(k)}$ et simplifiez son coefficient après division par $k!$.

#### Solution

Pour $x\ne 0$, divisons (1) par $|a_n||x|^n$.

$$
\frac{|P(x)|}{|a_n||x|^n}=
\sum_{k=1}^n\frac{|P^{(k)}(x)|}{k!|a_n||x|^{n-k}}
\left(\frac{m(x)}{|x|}\right)^k.
$$

Lorsque $|x|\to\infty$, le membre de gauche tend vers $1$ et le coefficient de $(m(x)/|x|)^k$ vers $\binom nk$, par les termes dominants de $P$ et de ses dérivées. Les limites admises de $m(x)/|x|$ sont positives ou nulles et finies, puisque QA.5 donne $m(x)\leq |x-z|$ pour n’importe quel $z\in Z$. En passant à la limite dans la somme finie aux deux infinis, on obtient, pour chaque $\ell\in\{m_-,m_+\}$,

$$
\boxed{1-\sum_{k=1}^n\binom nk\ell^k=0}.
$$

Plus précisément, le terme dominant de $P^{(k)}(x)$ est $a_n n!x^{n-k}/(n-k)!$. Une fois son module pris, $|x|^{n-k}$ s’élimine et le facteur $1/k!$ donne le coefficient binomial. L’argument est valable à gauche aussi, car la normalisation utilise $|x|$.

### QA.9.2

> [!INDICATION]
> Reconnaissez dans la somme le développement du binôme, en rétablissant son terme d’indice zéro. Rappelez-vous le signe des limites cherchées.

#### Solution

D’après le binôme de Newton, l’équation précédente s’écrit $(1+\ell)^n=2$. Comme $\ell\geq 0$, elle admet une seule solution possible. Ainsi

$$
\boxed{m_-=2^{1/n}-1}.
$$

$$
\boxed{m_+=2^{1/n}-1}.
$$

### QA.10

> [!INDICATION]
> Étudiez d’abord $f$ au voisinage de chaque racine. La finitude de $Z$ permet de déterminer la distance à $Z$ assez près de cette racine.

> [!INDICATION]
> Étudiez ensuite la limite de $f$ aux deux infinis et appliquez le théorème des bornes atteintes sur le segment restant.

#### Solution

La distance à $Z$ est continue, comme minimum d’un nombre fini de fonctions continues. Le quotient $f=m/d(\cdot,Z)$ est donc continu et strictement positif hors de $Z$. Pour chaque $z\in Z$, si $x$ est assez proche de $z$, ce dernier est la racine la plus proche et $d(x,Z)=|x-z|$. QA.7.4 donne alors $f(x)\to 1$ quand $x\to z$ hors de $Z$. Avec la valeur prescrite $f(z)=1$, la fonction $f$ est continue et strictement positive sur $\mathbb R$.

Posons $L=\max_{z\in Z}|z|$. Les inégalités triangulaires donnent $d(x,Z)\geq |x|-L$ et $d(x,Z)\leq |x|+L$, donc $d(x,Z)/|x|\to 1$ aux deux infinis. Par QA.9.2, $f$ y tend vers $c_n=2^{1/n}-1>0$. Il existe donc $T>0$ tel que $f(x)\geq c_n/2$ pour $|x|\geq T$. Sur $[-T,T]$, le minimum de $f$ est strictement positif par continuité et compacité. Pour le polynôme $P$ fixé, prenons

$$
\alpha_n=\min\left(\frac{c_n}{2},\min_{x\in[-T,T]} f(x)\right).
$$

On a $f(x)\geq\alpha_n$ sur $\mathbb R$. En multipliant par $d(x,Z)$ hors de $Z$, et puisque les deux membres sont nuls sur $Z$, on obtient

$$
\boxed{\alpha_n d(x,Z)\leq m(x)}.
$$

Pour justifier le choix de la racine la plus proche, lorsque $Z$ contient plusieurs points, fixons $z\in Z$ et prenons un rayon inférieur à la moitié de sa distance aux autres racines. L’inégalité triangulaire montre alors que, dans ce voisinage de $z$, toute autre racine est plus éloignée que $z$. Pour un singleton, la formule de la distance est immédiate sur toute la droite.

> [!PIEGE]
> Une fonction strictement positive sur toute la droite peut avoir un infimum nul, comme $x\mapsto 1/(1+x^2)$. Ici la limite strictement positive de $f$ aux deux infinis donne la borne que la compacité fournit seulement sur un segment.

## B — Détermination d’un intervalle de $\mathbb R$ contenant toutes les racines de $P$

On exploite l’égalité $P(z)=0$ pour comparer la contribution dominante au reste du polynôme. Le rayon cherché majore $x_0$, le plus grand module d’une racine réelle.

**Rappel de cours.** Pour un polynôme unitaire de degré $n$, le coefficient de $X^n$ vaut $1$. Après application de l’inégalité triangulaire au point $z$, diviser par $|z|^n$ pour $z\ne 0$ fait apparaître des puissances négatives. Elles ordonnent les rayons admissibles, ce qui permet de valider un rayon par un seul test.

### QB.1

> [!INDICATION]
> Sur $r>0$, divisez $Q(r)$ par son terme dominant. Le signe est conservé et chaque terme de la somme devient une puissance négative.

#### Solution

Dans cette partie, $a_n=1$ et au moins un coefficient $a_k$ d’indice $k<n$ est non nul. Sur $]0,+\infty[$, posons

$$
H(r)=\frac{Q(r)}{r^n}.
$$

$$
H(r)=1-\sum_{k=0}^{n-1}\frac{|a_k|}{r^{n-k}}.
$$

La fonction $H$ est continue et strictement croissante, car chaque terme soustrait est décroissant au sens large et au moins un l’est strictement. Elle tend vers $-\infty$ en $0^+$ et vers $1$ en $+\infty$. Elle admet donc un unique zéro $\rho>0$, qui est aussi **l’unique zéro strictement positif de $Q$**.

### QB.2

> [!INDICATION]
> À une racine $z$ de $P$, isolez le terme de degré $n$ et appliquez l’inégalité triangulaire. Exploitez ensuite la monotonie de la fonction auxiliaire de QB.1.

#### Solution

Pour toute racine réelle $z$, l’égalité $P(z)=0$ et l’inégalité triangulaire donnent

$$
|z|^n\leq\sum_{k=0}^{n-1}|a_k||z|^k.
$$

Si $z\ne 0$, on a donc $H(|z|)\leq 0$. Or $Q(r)>0$ donne $H(r)>0$, d’où $|z|<r$ par stricte croissance de $H$. Si $z=0$, on a aussi $|z|<r$. En particulier

$$
\boxed{x_0\leq r}.
$$

Le même raisonnement avec $Q(r)\geq 0$ donne $|z|\leq r$.

> [!METHODE]
> Le zéro positif $\rho$ de $Q$ sert de seuil. Un rayon $r$ de signe strictement positif pour $Q$ dépasse ce seuil, et le cas $Q(r)=0$ donne encore un majorant large. Cette distinction est utilisée en QB.5.

### QB.3

> [!INDICATION]
> Traitez d’abord les racines dont le module dépasse $1$. Pour ces racines, remplacez toutes les puissances sous le degré $n$ par une même majorante.

#### Solution

Soit $S=\sum_{k=0}^{n-1}|a_k|$. Si une racine $z$ satisfait $|z|>1$, alors $|z|^k\leq |z|^{n-1}$ pour $k\leq n-1$. L’inégalité de QB.2 donne

$$
|z|^n\leq S|z|^{n-1}.
$$

En divisant par $|z|^{n-1}$, on obtient $|z|\leq S$. Les autres racines ont un module au plus égal à $1$. Ainsi

$$
\boxed{x_0\leq\max(1,S)}.
$$

### QB.4

> [!INDICATION]
> Choisissez le facteur linéaire de sorte que les coefficients du produit soient des différences successives. Réutilisez QB.3.

> [!INDICATION]
> Évaluez le nouveau polynôme au zéro du facteur linéaire pour contrôler la somme des coefficients sous le terme dominant.

#### Solution

Prenons $c=1$ et appliquons QB.3 au polynôme unitaire $(X-1)P(X)$, qui contient toutes les racines de $P$. Son coefficient de $X^n$ vaut $a_{n-1}-1$ et son terme constant vaut $-a_0$. Le coefficient de $X^k$ vaut $a_{k-1}-a_k$ pour $1\leq k\leq n-1$. La somme de leurs modules est

$$
T=|a_{n-1}-1|+\sum_{k=1}^{n-1}|a_k-a_{k-1}|+|a_0|.
$$

Cette somme est au moins égale au module de la somme de ces coefficients. Cette dernière vaut $-1$, car $(X-1)P(X)$ s’annule en $1$ et son coefficient dominant vaut $1$. Ainsi $\max(1,T)=T$, et

$$
\boxed{x_0\leq |a_{n-1}-1|+\sum_{k=1}^{n-1}|a_k-a_{k-1}|+|a_0|}.
$$

> [!METHODE]
> Cette borne mesure les variations entre coefficients successifs, avec $1$ et $0$ comme extrémités. Une suite de coefficients presque constante donne donc peu de contribution au milieu de la somme.

### QB.5

> [!INDICATION]
> Au rayon proposé, regardez les termes pondérés $a_k r^k$. Traduisez les rapports qui définissent $r$ en comparaisons entre deux termes successifs.

> [!INDICATION]
> Cherchez une récurrence qui compare un terme à la somme de tous ceux qui le précèdent. Commencez par les indices $0$ et $1$.

#### Solution

Tous les $a_k$ sont ici strictement positifs, avec $a_n=1$. Pour écrire la borne de l’énoncé, posons

$$
r=\max\left(\{a_0/a_1\}\cup\{2a_{k-1}/a_k : 2\leq k\leq n\}\right).
$$

Le second ensemble est vide si $n=1$. Avec $b_k=a_k r^k$, le choix de $r$ donne $b_0\leq b_1$. Pour $2\leq k\leq n$, il donne $2b_{k-1}\leq b_k$. Montrons par récurrence que $\sum_{j=0}^{k-1}b_j\leq b_k$ pour $1\leq k\leq n$. Le cas $k=1$ est acquis. Si la propriété est vraie au rang $k-1$, la somme au rang $k$ est au plus $2b_{k-1}$, donc au plus $b_k$.

Au rang $n$, c’est exactement $Q(r)\geq 0$, puisque $b_n=r^n$. La version large de QB.2 conclut.

$$
\boxed{x_0\leq r}.
$$

> [!PIEGE]
> Le rapport $a_0/a_1$ sert à comparer les deux premiers termes. Le facteur $2$ intervient ensuite, quand on doit majorer à la fois le terme précédent et la somme qui le précède.

### QB.6

> [!INDICATION]
> Essayez deux produits de facteurs linéaires à racines strictement négatives. Développez-les puis comparez les valeurs des deux majorants.

#### Solution

Pour $P_1(X)=(X+1)(X+2)$, les coefficients sous le terme dominant sont $a_1=3$ et $a_0=2$. QB.4 donne $2+1+2=5$, tandis que QB.5 donne $\max(6,2/3)=6$. **QB.4 est meilleure pour $P_1$.**

Pour $P_2(X)=(X+2)(X+3)$, ils sont $a_1=5$ et $a_0=6$. QB.4 donne $4+1+6=11$, tandis que QB.5 donne $\max(10,6/5)=10$. **QB.5 est meilleure pour $P_2$.**

## C — Algorithme d’exclusion

Le balayage part de $-R$ avec $F_{0,\varepsilon}=\varnothing$, pour un rayon $R$ qui encadre toutes les racines réelles. On suppose toujours ces racines simples. L’ensemble cible $Z_\varepsilon$ est la réunion des intervalles fermés de rayon $\varepsilon/\alpha_n$ centrés aux racines.

**Rappel de cours.** Si $m$ est $1$-lipschitzienne, connaître une borne de $m$ en un point $c$ donne une borne dans tout son voisinage. Pour obtenir une information sur la distance à une racine, il faut utiliser le sens $\alpha_n d(x,Z)\leq m(x)$ établi en QA.10. En particulier, majorer $m$ sur la zone conservée permet d’y majorer cette distance.

### QC.1

> [!INDICATION]
> Il y a deux arrêts à établir. Pour un pas sur la grille, étudiez $m$ loin à droite. Pour le balayage complet, trouvez un minorant uniforme des incréments.

#### Solution

Selon QA.9.2, $m(t)/t$ tend vers $2^{1/n}-1>0$ quand $t\to+\infty$, donc $m(t)\to+\infty$. Pour chaque $y_j$, la recherche d’un entier $k$ tel que $m(y_j+k\varepsilon)\geq\varepsilon/2$ aboutit. Dans la branche directe l’incrément est au moins $\varepsilon/2$. Dans l’autre branche il est au moins $\varepsilon$. Par récurrence

$$
y_j\geq -R+j\varepsilon/2.
$$

Tout entier $n_0>4R/\varepsilon$ convient. **L’algorithme peut s’arrêter au premier indice $n_0$ tel que $y_{n_0}>R$.**

### QC.2

> [!INDICATION]
> Placez chaque racine dans le pas qui la contient, en comptant le bord gauche et en reportant le bord droit au pas suivant.

> [!INDICATION]
> Pour un saut direct, centrez l’exclusion au départ. Pour le pas sur la grille, regardez au contraire le rayon au point d’arrivée.

#### Solution

Les intervalles $[y_j,y_{j+1}[$ pour $0\leq j<n_0$ recouvrent $[-R,R]$. Si le pas est direct, tout $u$ de cet intervalle satisfait $|u-y_j|<m(y_j)$, donc $P(u)\ne 0$ par QA.4.

Dans la branche de recherche sur la grille, une racine $z\in[y_j,y_{j+1}[$ doit satisfaire $y_{j+1}-z\geq m(y_{j+1})$, toujours par QA.4, cette fois au centre $y_{j+1}$. Elle se trouve donc dans $[y_j,y_{j+1}-m(y_{j+1})]$, qui est ajouté à $F_{j+1,\varepsilon}$. Si le bord droit de cet intervalle est à gauche de $y_j$, aucune racine ne se trouve dans le pas considéré. Les ensembles $F_{j,\varepsilon}$ sont croissants pour l’inclusion. Chaque racine est donc présente à l’arrêt.

$$
\boxed{Z\subseteq F_{n_0,\varepsilon}}.
$$

> [!PIEGE]
> Gardez fermé le bord $y_{j+1}-m(y_{j+1})$ de la zone conservée. La preuve d’exclusion porte sur une distance strictement inférieure au rayon, et une racine sur ce bord doit être conservée.

### QC.3

> [!INDICATION]
> Repérez les points où le test a échoué avant l’acceptation de $y_{j+1}$. Le point de départ fait aussi partie de cette liste.

> [!INDICATION]
> Contrôlez la distance d’un point conservé au plus proche de ces tests. Examinez le dernier bout d’intervalle à l’aide du rayon du point accepté.

#### Solution

Seule la branche de recherche sur la grille ajoute des points. Considérons un intervalle ajouté avec $y_{j+1}=y_j+k\varepsilon$. Les points $c_i=y_j+i\varepsilon$ pour $0\leq i<k$ vérifient tous $m(c_i)<\varepsilon/2$, par le test d’entrée dans la branche et le choix minimal de $k$. Le bord droit de l’intervalle ajouté vérifie

$$
y_{j+1}-m(y_{j+1})\leq c_{k-1}+\varepsilon/2.
$$

Tout point $u$ de cet intervalle est donc à distance au plus $\varepsilon/2$ d’un $c_i$. Entre deux points successifs de la grille, on prend le plus proche, et au-delà du dernier, on prend $c_{k-1}$. Par QA.8,

$$
m(u)\leq m(c_i)+|u-c_i|.
$$

Le membre de droite est strictement inférieur à $\varepsilon$. Par QA.10, on obtient $d(u,Z)<\varepsilon/\alpha_n$. Le minimum définissant cette distance est atteint, donc $u$ appartient à l’un des $B_{i,\varepsilon}$. Ainsi

$$
\boxed{F_{n_0,\varepsilon}\subseteq Z_\varepsilon}.
$$

> [!METHODE]
> Le point accepté règle la coupure de l’intervalle, tandis que les points rejetés fournissent chacun une petite valeur de $m$. Les rôles de ces deux types de points interviennent à des endroits distincts de la preuve.

### QC.4

> [!INDICATION]
> Encadrez le zéro de $M(u,\cdot)$ par dichotomie. Quel côté de l’encadrement peut servir de rayon sans éliminer une racine ?

> [!INDICATION]
> Dans la preuve de QC.3, réservez une part de la tolérance à l’erreur de dichotomie et une autre à la distance à un point de grille. Ajustez le pas en conséquence.

#### Solution

En chaque point d’évaluation $u$, construisons par dichotomie un minorant $\ell(u)$ de $m(u)$ à $\varepsilon/4$ près. La stricte décroissance de $M(u,\cdot)$ permet de partir de $[0,T]$ avec $M(u,T)\leq 0$, en augmentant $T>0$ jusqu’à ce que ce soit le cas. On conserve un intervalle contenant le zéro et on s’arrête dès que sa longueur est au plus $\varepsilon/4$. Son extrémité gauche $\ell(u)$ vérifie

$$
\ell(u)\leq m(u).
$$

$$
m(u)\leq\ell(u)+\varepsilon/4.
$$

Dans l’algorithme, utilisons partout $\ell$ à la place de $m$, gardons le seuil $\varepsilon/2$ et prenons un pas de grille $\varepsilon/2$. La recherche finit car $\ell(u)\to+\infty$ quand $u\to+\infty$. Chaque incrément est au moins $\varepsilon/2$, donc le balayage finit aussi. Puisque chaque rayon utilisé est un minorant du vrai rayon d’exclusion, la preuve de QC.2 conserve toutes les racines.

Dans un pas sur la grille, posons $c_i=y_j+i\varepsilon/2$ pour $0\leq i\leq k$, où $c_k=y_{j+1}$ est le premier point accepté. On a

$$
c_k-\ell(c_k)\leq c_{k-1}.
$$

Tout point de l’intervalle conservé, si celui-ci est non vide, est donc à distance au plus $\varepsilon/4$ d’un point rejeté $c_i$ d’indice $i<k$. En ce point, $m(c_i)\leq\ell(c_i)+\varepsilon/4<3\varepsilon/4$. La propriété de Lipschitz donne $m(u)<\varepsilon$ sur l’intervalle conservé. Comme en QC.3, QA.10 donne alors $u\in Z_\varepsilon$. **L’algorithme approché conserve les deux inclusions pour le même $Z_\varepsilon$.**

La dichotomie s’applique aux $y_j$ et à chaque point d’essai intermédiaire. À chaque étape, le signe de $M$ au milieu permet de garder une moitié qui contient $m(u)$. La largeur est divisée par deux à chaque itération, ce qui assure l’obtention de l’erreur prescrite en un nombre fini d’évaluations. On compare ensuite $\ell(u)$ au seuil, y compris lorsqu’il y a égalité.

> [!METHODE]
> Un minorant certifié sécurise les exclusions. La largeur de l’encadrement borne l’erreur ajoutée quand on convertit la valeur approchée d’un point rejeté en borne sur $m$. C’est ensuite la taille de la maille qui contrôle le dernier terme de l’erreur.

## Bilan

Le développement de Taylor construit un rayon $m(x)$ avec deux usages. Un rayon grand permet d’écarter un intervalle ouvert autour de $x$ par QA.4. Un rayon petit force la proximité d’une racine par QA.10. L’algorithme utilise le premier fait pour éliminer des points et le second pour borner l’erreur sur les intervalles restants.

- **Pour une équation paramétrée**, encadrez le zéro avec deux tests de signe, puis factorisez les différences avant de faire tendre l’incrément vers zéro. C’est la démarche de QA.6 et QA.7.
- **Pour utiliser les accroissements finis**, cherchez d’abord les points où manque la dérivabilité. S’ils sont en nombre fini, découpez et sommez comme en QA.8.
- **Pour contrôler les racines à partir des coefficients**, isolez le terme dominant et normalisez le reste. Les bornes de QB.4 et QB.5 font jouer respectivement les différences et les rapports entre coefficients.
- **Pour remplacer un rayon exact par un rayon approché**, identifiez le sens de l’approximation qui préserve les exclusions, puis répartissez la tolérance entre l’erreur de calcul et le pas de grille. Reprendre QC.2 à QC.4 permet de vérifier séparément conservation et précision.

Les prérequis à revoir sont la formule de Taylor des polynômes, les dérivées latérales de la valeur absolue, la continuité sur un segment, les suites définies par récurrence et la dichotomie.
