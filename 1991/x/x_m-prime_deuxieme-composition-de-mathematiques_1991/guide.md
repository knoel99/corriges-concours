# X M prime — Deuxième composition de mathématiques 1991 · Corrigé guidé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | GPT-6.2 Sol | ultra · standard | non renseignée | — |

## Présentation du sujet

Pendant quatre heures, l'épreuve fait suivre une même série, de terme général $x^n/\sqrt n$, dans trois régimes. Sur l'axe réel positif, on mesure sa divergence quand $x$ approche $1$. Une formule intégrale donne ensuite une valeur au-delà du disque, notamment pour $x$ réel négatif. Sur le cercle, des oscillations permettent à la série de converger en tout point distinct de $1$, et on étudie sa partie réelle quand l'angle devient petit.

- **Partie I, Q1–Q2.** Relier l'aire sous une fonction décroissante aux rectangles construits avec ses valeurs discrètes. On contrôle successivement la somme entière et l'erreur locale.
- **Partie II, Q3–Q6.** Calculer le rayon, puis le terme dominant et le terme constant de la singularité réelle. La fonction en escalier des sommes partielles sert d'intermédiaire.
- **Partie III, Q7–Q9.** Déterminer où la formule intégrale a un sens, établir son accord avec la série et estimer sa valeur à grande distance sur l'axe négatif.
- **Partie IV, Q10–Q14.** Traiter la convergence sur le bord, puis étudier le signe et les variations du noyau réel pour en déduire la limite de son intégrale.

Les comparaisons de séries, les intégrales impropres et le critère des séries alternées suffisent à lancer les premières questions. Q6 et Q14 demandent davantage de recul, car il faut choisir une estimation adaptée au passage à la limite. Sur une première lecture, repérez les dépendances Q2–Q6 et Q8–Q12. Les étapes directes de Q3, Q5, Q7 et Q11 donnent des points d'appui si une estimation résiste.

## Partie I

**Rappel de cours.** Sur tout segment où une fonction est décroissante, la hauteur au bord droit minore la valeur de la fonction. Un rectangle de cette hauteur minore donc l'aire sous la courbe. Pour une intégrale impropre convergente au voisinage de $0$, l'aire sur $]0,h]$ tend vers zéro. En Q2, on additionne des différences d'aires sur des intervalles unités. Si leur majorant est une différence de valeurs consécutives, toutes les valeurs intermédiaires s'éliminent dans la somme.

### Q1

> [!INDICATION]
> a) Pour un entier $n$ fixé, encadrez $\phi$ sur l'intervalle qui précède $nh$. Comparez ensuite la somme finie des rectangles à l'intégrale.

> [!INDICATION]
> b) Placez le même rectangle sur l'intervalle qui suit $nh$. Comparez les deux intégrales obtenues après sommation et isolez l'aire près de l'origine.

#### Solution

**a)** Pour $h>0$ et $n\geq 1$, la décroissance de $\phi$ donne

$$
h\phi(nh)\leq\int_{(n-1)h}^{nh}\phi(t)\,dt.
$$

Les sommes partielles de la série à termes positifs sont majorées par l'intégrale sur $]0,+\infty[$. **La série converge pour tout $h>0$.**

**b)** Sur l'intervalle suivant, la même décroissance donne

$$
\int_{nh}^{(n+1)h}\phi(t)\,dt\leq h\phi(nh).
$$

En sommant les deux inégalités, on encadre l'écart

$$
\left|\int_0^{+\infty}\phi(t)\,dt-\sum_{n=1}^{+\infty}h\phi(nh)\right|\leq\int_0^h\phi(t)\,dt.
$$

Le dernier terme tend vers zéro par convergence de l'intégrale en $0$. Ainsi

$$
\boxed{\lim_{h\downarrow 0}\sum_{n=1}^{+\infty}h\phi(nh)=\int_0^{+\infty}\phi(t)\,dt}.
$$

> [!METHODE]
> Encadrez d'abord au rang fini, puis augmentez le nombre de rectangles. La seconde comparaison utilise les mêmes hauteurs avec un décalage d'un intervalle. Ce décalage explique pourquoi seule l'aire sur la première maille apparaît dans l'estimation finale, même si la fonction est singulière en zéro.

### Q2

> [!INDICATION]
> a) Pour $k\geq2$, comparez la hauteur de la courbe sur $[k-1,k]$ à celles de ses deux extrémités. Traitez le premier intervalle avec l'hypothèse d'intégrabilité.

> [!INDICATION]
> b) Remplacez $s(x)$ par la somme jusqu'à $E(x)$, puis faites intervenir la queue de $C$. Isolez le défaut du premier intervalle qui contient une portion à droite de $x$.

#### Solution

Pour $m=E(x)$, $s(x)$ est la somme des $\phi(k)$ pour $1\leq k\leq m$, avec la convention de la somme vide. Les défauts $c_k$ et la fonction $\psi$ sont donnés par

$$
c_k=\int_{k-1}^k\phi(t)\,dt-\phi(k).
$$

$$
\psi(x)=s(x)-\int_0^x\phi(t)\,dt+C.
$$

**a)** Le terme $c_1$ est fini par hypothèse. La décroissance montre que chaque $c_k$ est positif ou nul et que, pour $k\geq 2$,

$$
c_k\leq\phi(k-1)-\phi(k).
$$

La somme des majorants de $c_2$ à $c_N$ vaut $\phi(1)-\phi(N)$, donc elle est majorée par $\phi(1)$. **La série des $c_k$ converge et $C$ existe.**

**b)** Pour $x>0$, soit $m=E(x)$. Sur les $m$ premiers intervalles unités, la définition de $c_k$ donne

$$
s(x)-\int_0^m\phi(t)\,dt=-\sum_{k=1}^m c_k.
$$

Cette identité couvre $0<x<1$ par la convention de la somme vide. En isolant $c_{m+1}$ dans la queue de la série, il vient

$$
\psi(x)=\int_x^{m+1}\phi(t)\,dt-\phi(m+1)+\sum_{k=m+2}^{+\infty}c_k.
$$

Par le télescopage de a), la dernière somme est comprise entre $0$ et $\phi(m+1)$. Comme l'intégrale est positive ou nulle, on a $\psi(x)\geq-\phi(m+1)$. On obtient aussi

$$
\psi(x)\leq\int_x^{m+1}\phi(t)\,dt.
$$

Comme $m+1-x\leq1$, la décroissance majore l'intégrale et $\phi(m+1)$ par $\phi(x)$. Comme $\phi$ est strictement positive, le quotient $\theta(x)=\psi(x)/\phi(x)$ est bien défini et vérifie

$$
\boxed{|\theta(x)|\leq1}.
$$

> [!PIEGE]
> La queue à partir de $m+1$ se majore par $\phi(m)$ lorsque $m\geq1$. Or la décroissance donne $\phi(m)\geq\phi(x)$ et ce sens est insuffisant pour obtenir une borne de $\psi(x)/\phi(x)$. Isoler $c_{m+1}$ remplace cette valeur à gauche de $x$ par celle en $m+1$, où la fonction est plus petite. La même écriture contourne l'évaluation de $\phi$ en zéro.

## Partie II

**Rappel de cours.** Le quotient des modules des termes consécutifs permet d'établir la convergence absolue quand sa limite est inférieure à $1$ et la divergence quand elle est supérieure à $1$. Au bord, il faut un autre argument. Une fois le rayon établi, un équivalent du premier ordre suffit pour comparer des termes dominants. Pour obtenir une limite après soustraction d'un terme dominant divergent, il faut une estimation du reste à l'échelle de la constante.

### Q3

> [!INDICATION]
> Calculez le quotient de deux termes consécutifs en module. Pour la limite réelle, fixez d'abord un nombre de termes, puis faites tendre $x$ vers $1$ dans la somme finie.

#### Solution

Dans cette partie, les sommes partielles des coefficients sont notées $A_N=\sum_{k=1}^N k^{-1/2}$. La série étudiée est

$$
f(x)=\sum_{n=1}^{+\infty}\frac{x^n}{\sqrt n}.
$$

Pour $x\ne0$, le quotient de deux termes consécutifs en module est $|x|\sqrt{n/(n+1)}$. Sa limite vaut $|x|$, donc **le rayon de convergence vaut $1$**.

Pour $0<x<1$, $f(x)$ est minorée par sa somme partielle d'ordre $N$. Lorsque $x\uparrow1$, cette somme tend vers $A_N$. La série des $n^{-1/2}$ diverge par comparaison avec la série harmonique. On peut donc choisir $N$ tel que $A_N$ dépasse toute borne prescrite, puis prendre $x$ assez proche de $1$. Il en résulte

$$
\boxed{\lim_{x\uparrow1}f(x)=+\infty}.
$$

> [!METHODE]
> En présence de termes positifs, une somme partielle fournit une minoration pour chaque $x$. Pour prouver que la limite vaut $+\infty$, choisissez le rang à partir du seuil visé. La continuité en $1$ de cette somme finie fournit ensuite le voisinage de $1$ qui convient.

### Q4

> [!INDICATION]
> Le changement de variable $x=e^{-h}$ fait apparaître les points $nh$ d'un maillage. Réécrivez $1/\sqrt n$ à partir de $nh$ pour appliquer Q1.

> [!INDICATION]
> L'intégrale obtenue contient une racine au dénominateur. Cherchez un changement de variable qui la fasse disparaître, puis comparez $h$ et $1-x$.

#### Solution

Pour $0<x<1$, posons $h=-\ln x$ et appliquons Q1 à $\phi(t)=e^{-t}/\sqrt t$. Cette fonction est positive et décroissante. Le changement de variable $t=u^2$ et la formule de Gauss donnée établissent l'intégrabilité et donnent

$$
\int_0^{+\infty}\phi(t)\,dt=\sqrt\pi.
$$

Puisque $e^{-nh}=x^n$, on a

$$
\sqrt h\,f(x)=\sum_{n=1}^{+\infty}h\phi(nh).
$$

Le membre de droite tend vers $\sqrt\pi$ par Q1b. Comme $-\ln x\sim1-x$ lorsque $x\uparrow1$, on conclut

$$
\boxed{f(x)\sim\frac{\sqrt\pi}{\sqrt{1-x}}}.
$$

> [!METHODE]
> Dans une somme de Riemann de pas $h$, le facteur $h$ multiplie chaque valeur de la fonction. Ici $h\phi(nh)$ porte un facteur $\sqrt h$ après simplification. L'exposant de $h$ dans le terme dominant vient donc du poids $n^{-1/2}$ et du pas de discrétisation.

### Q5

> [!INDICATION]
> Intégrez d'abord sur un intervalle où $s$ est constante. Dans la somme finie qui en résulte, faites apparaître $A_n-A_{n-1}$ et contrôlez le terme de bord.

#### Solution

Sur $[0,1[$, $s$ est nulle. Sur chaque $[n,n+1[$ pour $n\geq1$, elle vaut $A_n$. Pour $h=-\ln x$ avec $0<x<1$, on obtient donc

$$
h\int_0^{N+1}s(y)e^{-hy}\,dy=\sum_{n=1}^N A_n(x^n-x^{n+1}).
$$

Par décalage d'indice et avec $A_0=0$,

$$
\sum_{n=1}^N A_n(x^n-x^{n+1})=\sum_{n=1}^N\frac{x^n}{\sqrt n}-A_Nx^{N+1}.
$$

Comme $0\leq s(y)\leq y$, l'intégrale converge. De plus, $A_N\leq N$, donc $A_Nx^{N+1}$ tend vers zéro. Le passage à la limite donne

$$
\boxed{f(x)=h\int_0^{+\infty}s(y)e^{-hy}\,dy}.
$$

> [!PIEGE]
> Le terme $A_N x^{N+1}$ apparaît dès que l'on décale un indice dans la somme tronquée. Pour le faire disparaître, on exploite à la fois la croissance au plus linéaire de $A_N$ et la décroissance géométrique de $x^{N+1}$ pour $x$ fixé.

### Q6

> [!INDICATION]
> a) Identifiez dans Q5 la fonction en escalier de Q2 pour un choix convenable de $\phi$. Intégrez séparément ses trois termes.

> [!INDICATION]
> a) Estimez la contribution de $\psi$ avec Q2b. Pour changer de variable asymptotique, comparez les deux termes singuliers par leur différence.

> [!INDICATION]
> b) Prenez une somme partielle de rang pair de la série en $-1$. Isolez les indices pairs et utilisez l'estimation des $A_N$ issue de a).

#### Solution

**a)** On applique Q2 à $\phi(y)=y^{-1/2}$. Notons $C_0$ la constante $C$ obtenue dans ce cas. L'identité $\int_0^y\phi(t)\,dt=2\sqrt y$ donne

$$
s(y)=2\sqrt y-C_0+\psi(y).
$$

D'après Q2b, $|\psi(y)|\leq y^{-1/2}$ pour $y>0$. Par intégration par parties, le terme en $2\sqrt y$ dans Q5 vérifie

$$
h\int_0^{+\infty}2\sqrt y\,e^{-hy}\,dy=\int_0^{+\infty}y^{-1/2}e^{-hy}\,dy.
$$

Le terme de bord s'annule aux deux extrémités. L'intégrale de droite vaut $\sqrt{\pi/h}$ par le changement de variable $u=\sqrt{hy}$. Le terme constant de $s$ contribue pour $-C_0$ et le reste vérifie

$$
\left|h\int_0^{+\infty}\psi(y)e^{-hy}\,dy\right|\leq\sqrt{\pi h}.
$$

Ainsi $f(x)-\sqrt{\pi/h}$ tend vers $-C_0$. Le développement du logarithme donne $h=(1-x)(1+O(1-x))$. En appliquant le développement de $(1+v)^{-1/2}$ en $v=0$, on obtient

$$
h^{-1/2}-(1-x)^{-1/2}=O(\sqrt{1-x}).
$$

On note $L$ la limite demandée. Par conséquent,

$$
\boxed{\lim_{x\uparrow1}\left(f(x)-\frac{\sqrt\pi}{\sqrt{1-x}}\right)=-C_0}.
$$

**b)** La série définissant $f(-1)$ converge par le critère des séries alternées. Dans sa somme partielle d'ordre $2N$, on rassemble les termes d'indice pair en écrivant

$$
\sum_{n=1}^{2N}\frac{(-1)^n}{\sqrt n}=\sqrt2\,A_N-A_{2N}.
$$

D'après a), en prenant $y=N$ dans l'expression de $s(y)$, on a

$$
A_N=2\sqrt N-C_0+O(N^{-1/2}).
$$

Les termes en $\sqrt N$ se compensent. La limite de la somme partielle paire vaut $(1-\sqrt2)C_0$, donc

$$
\boxed{L=(1+\sqrt2)f(-1)}.
$$

> [!METHODE]
> L'intégrale avec le poids $he^{-hy}$ conserve exactement les constantes, puisque ce poids a pour intégrale $1$. En revanche, la contribution du défaut $\psi$ est de l'ordre de $\sqrt h$. Comparer ces deux contributions explique pourquoi la constante des écarts de Q2 se retrouve dans le développement de $f$.
>
> En b), l'annulation des termes dominants a lieu dès les sommes finies. On peut donc passer à la limite en s'appuyant sur le seul critère des séries alternées et sur l'estimation de $A_N$.

> [!PIEGE]
> L'équivalence de Q4 ne règle pas la question 6a. Lorsque deux quantités divergent, un quotient qui tend vers $1$ laisse leur différence libre de diverger. Le contrôle du logarithme à l'ordre suivant assure ici que la différence des deux termes singuliers tend vers zéro.

## Partie III

**Rappel de cours.** Une intégrale sur une demi-droite se traite d'abord au voisinage de chaque singularité éventuelle, puis à l'infini. Pour une intégrale à valeurs complexes, une majoration intégrable du module suffit. On utilisera aussi le reste exact d'une somme géométrique finie. Sa norme intégrale permet de passer à la limite en gardant une estimation chiffrée.

### Q7

> [!INDICATION]
> Repérez d'abord les paramètres pour lesquels le dénominateur peut s'annuler sur le chemin d'intégration. Comparez ensuite les ordres d'annulation à l'origine et en un point strictement positif.

#### Solution

Les valeurs prises par $e^{u^2}$ pour $u\geq0$ forment $[1,+\infty[$. Pour $x$ hors de cette demi-droite, l'intégrande est continu sur tout segment de $[0,+\infty[$. Pour $u$ assez grand, $e^{u^2}\geq 2|x|$, d'où

$$
\left|\frac{1}{e^{u^2}-x}\right|\leq2e^{-u^2}.
$$

L'intégrale converge alors absolument. Pour $x=1$, l'intégrande est équivalent à $u^{-2}$ au voisinage de $0$. Pour $x>1$, il y a un pôle en $a=\sqrt{\ln x}$, et au voisinage de $a$,

$$
\frac{1}{e^{u^2}-x}\sim\frac{1}{2ax(u-a)}.
$$

L'intégrale diverge de part et d'autre de ce point par comparaison avec l'intégrale de $1/|u-a|$ en module, le signe étant constant de chaque côté. **Le domaine de convergence est $\mathbb C\setminus[1,+\infty[$.** Sur ce domaine, l'énoncé pose

$$
g(x)=\frac{2x}{\sqrt\pi}\int_0^{+\infty}\frac{du}{e^{u^2}-x}.
$$

> [!PIEGE]
> Lorsqu'un pôle est intérieur à l'intervalle, les deux intégrales de part et d'autre doivent converger séparément. Une éventuelle compensation des divergences par une troncature symétrique relève de la valeur principale, qui est une autre notion.

### Q8

> [!INDICATION]
> Multipliez numérateur et dénominateur par $e^{-u^2}$. Écrivez la somme géométrique à un rang fini et évaluez séparément l'intégrale des puissances et celle du reste.

#### Solution

Pour $|x|<1$, posons $q=xe^{-u^2}$. Alors

$$
\frac{x}{e^{u^2}-x}=\sum_{n=1}^Nq^n+\frac{q^{N+1}}{1-q}.
$$

Le module du reste est majoré par $|x|^{N+1}e^{-(N+1)u^2}/(1-|x|)$. Son intégrale tend vers zéro par la formule de Gauss. Pour chaque $n\geq1$, le changement de variable $v=\sqrt n\,u$ donne

$$
\int_0^{+\infty}q^n\,du=\frac{\sqrt\pi\,x^n}{2\sqrt n}.
$$

En intégrant la somme finie et en passant à la limite, avec le facteur $2/\sqrt\pi$ de la définition de $g$, on obtient **$g(x)=f(x)$ sur le disque ouvert unité.**

> [!METHODE]
> Dans le disque ouvert, $1-|x|$ donne une borne inférieure du dénominateur indépendante de $u$. La décroissance de $e^{-(N+1)u^2}$ apporte un facteur supplémentaire en $1/\sqrt{N+1}$ après intégration. C'est précisément le facteur qui permettra de reprendre le calcul sur le cercle en Q12.

### Q9

> [!INDICATION]
> Posez $x=-e^{t^2}$. Comparez le noyau obtenu à la fonction qui vaut $1$ sur $[0,t]$ et $0$ après $t$.

> [!INDICATION]
> Pour estimer l'écart de chaque côté de $t$, factorisez $u^2-t^2$ et minorez $u+t$ sur chacun des deux intervalles.

#### Solution

Pour $x=-e^{t^2}$ avec $t>0$, posons $\phi_t(u)=1/(1+e^{u^2-t^2})$ et $I_t=\int_0^{+\infty}\phi_t(u)\,du$. La définition de $g$ donne

$$
g(-e^{t^2})=-\frac{2}{\sqrt\pi} I_t.
$$

Pour $0\leq u\leq t$, la quantité $1-\phi_t(u)$ est au plus $e^{u^2-t^2}$, donc au plus $e^{-t(t-u)}$. Ainsi

$$
\int_0^t(1-\phi_t(u))\,du\leq\frac1t.
$$

Pour $u\geq t$, $\phi_t(u)$ est au plus $e^{t^2-u^2}$, donc au plus $e^{-2t(u-t)}$. Il vient

$$
\int_t^{+\infty}\phi_t(u)\,du\leq\frac1{2t}.
$$

La différence $I_t-t$ est la seconde intégrale moins la première. Elle tend donc vers zéro. Puisque $t=\sqrt{\ln |x|}$, on obtient

$$
\boxed{\lim_{x\to-\infty}\left(g(x)+\frac2{\sqrt\pi}\sqrt{\ln|x|}\right)=0}.
$$

> [!METHODE]
> Le déficit à gauche et l'excès à droite sont deux quantités positives. En les estimant séparément, on contrôle l'erreur absolue autour de l'aire $t$. Un simple équivalent de $I_t$ donnerait une erreur relative et laisserait ouverte la question de la différence $I_t-t$.

## Partie IV

**Rappel de cours.** La sommation par parties est la version discrète de l'intégration par parties. On remplace une suite oscillante par les différences de ses sommes partielles. Si ces sommes sont bornées et que les poids positifs décroissent vers zéro, les blocs de la série deviennent petits. La convergence uniforme exige que ces blocs deviennent petits avec la même borne pour tous les angles de l'intervalle.

### Q10

> [!INDICATION]
> Regroupez le cosinus et le sinus dans une exponentielle complexe. Pour appliquer le critère de Cauchy, commencez par majorer un bloc géométrique sans le poids $1/\sqrt n$.

> [!INDICATION]
> Introduisez les sommes partielles de ce bloc et réorganisez la somme pondérée. Aux deux extrémités de l'intervalle, examinez directement les termes de la série des sinus.

#### Solution

Pour $0<\theta<2\pi$, la formule de la somme géométrique donne, pour $1\leq m\leq k$,

$$
\left|\sum_{n=m}^k e^{in\theta}\right|\leq\frac2{|1-e^{i\theta}|}.
$$

Posons $B_k=\sum_{n=m}^ke^{in\theta}$. Par sommation par parties,

$$
\sum_{n=m}^N\frac{e^{in\theta}}{\sqrt n}=\frac{B_N}{\sqrt N}+\sum_{k=m}^{N-1}B_k\left(\frac1{\sqrt k}-\frac1{\sqrt{k+1}}\right).
$$

Les poids sont positifs et leur somme, avec le poids $1/\sqrt N$, vaut $1/\sqrt m$. Le bloc est donc majoré en module par $2/(\sqrt m\,|1-e^{i\theta}|)$. Par le critère de Cauchy, la série converge. **Ses parties réelle et imaginaire donnent $C(\theta)$ et $S(\theta)$ pour $0<\theta<2\pi$.**

En $\theta=0$ et $\theta=2\pi$, la série des sinus est identiquement nulle, ce qui donne $S(0)=S(2\pi)=0$. L'écriture $\operatorname{Im} f(e^{i\theta})$ s'applique seulement sur l'intervalle ouvert, puisque la série qui définit $f(1)$ diverge.

> [!METHODE]
> La borne du bloc est uniforme sur tout segment strictement inclus dans $]0,2\pi[$, car $|1-e^{i\theta}|$ y a un minimum strictement positif. Près de zéro, ce dénominateur peut devenir arbitrairement petit. C'est dans cette zone que Q11 cherchera des blocs qui empêchent la convergence uniforme.

### Q11

> [!INDICATION]
> a) Pour les indices du bloc, localisez l'angle dans un intervalle où le sinus a un minorant indépendant de $n$. Comptez les termes.

> [!INDICATION]
> b) Le critère de Cauchy uniforme autorise un angle différent pour chaque bloc. Choisissez l'angle qui ramène le bloc à celui de a).

#### Solution

**a)** Pour $n+1\leq k\leq2n$, l'angle $k\pi/(4n)$ appartient à $[\pi/4,\pi/2]$. Son sinus est au moins $1/\sqrt 2$ et $1/\sqrt k$ est au moins $1/\sqrt{2n}$. En sommant les $n$ termes, on obtient

$$
\sum_{k=n+1}^{2n}\frac{\sin(k\pi/(4n))}{\sqrt k}\geq\frac{\sqrt n}{2}.
$$

**La constante $K=1/2$ convient.**

**b)** Pour $\theta_n=\pi/(4n)$, le bloc d'indices $n+1$ à $2n$ évalué en $\theta_n$ est celui de a). Son module est au moins $\sqrt n/2$. Le critère de Cauchy uniforme échoue. **La série des sinus ne converge pas uniformément sur $[0,2\pi]$.**

> [!PIEGE]
> Pour réfuter la convergence uniforme, on considère le supremum du module d'un bloc sur tout l'intervalle. Il suffit donc d'évaluer chaque bloc en un angle bien choisi, même si la suite de ces angles varie avec le rang.

### Q12

> [!INDICATION]
> Reprenez le reste géométrique de Q8 avec $x=e^{i\theta}$. Cherchez un minorant du dénominateur en faisant varier $e^{-u^2}$ dans un segment compact.

> [!INDICATION]
> Après l'intégration, multipliez par le conjugué du dénominateur pour lire la partie réelle sous l'intégrale.

#### Solution

Fixons $0<\theta<2\pi$ et posons $x=e^{i\theta}$. Le minimum $d_\theta$ de $|1-rx|$ pour $r\in[0,1]$ est strictement positif par continuité, car $rx$ ne vaut jamais $1$. On utilise l'identité géométrique de Q8 avec $q=xe^{-u^2}$. L'intégrale du reste en module vérifie

$$
\int_0^{+\infty}\left|\frac{q^{N+1}}{1-q}\right|du\leq\frac{\sqrt\pi}{2d_\theta\sqrt{N+1}}.
$$

En intégrant chaque puissance comme en Q8 et en utilisant Q10, on obtient **$g(e^{i\theta})=f(e^{i\theta})$.** En multipliant $x/(e^{u^2}-x)$ par le conjugué du dénominateur en haut et en bas, sa partie réelle vaut

$$
W_\theta(u)=\frac{e^{u^2}\cos\theta-1}{e^{2u^2}-2e^{u^2}\cos\theta+1}.
$$

En prenant la partie réelle de l'intégrale, on obtient

$$
\boxed{C(\theta)=\frac{2}{\sqrt\pi}\int_0^{+\infty}W_\theta(u)\,du}.
$$

> [!METHODE]
> Sur le cercle, la borne $1-|x|$ de Q8 devient nulle. La séparation géométrique entre le segment allant de $0$ à $e^{i\theta}$ et le point $1$ fournit un minorant pour chaque angle fixé. Le reste intégré décroît encore en $1/\sqrt{N+1}$, ce qui suffit pour identifier les deux sommes.

### Q13

> [!INDICATION]
> Étudiez d'abord le quotient comme fonction de $v=e^{u^2}$. Le signe du quotient se lit au numérateur et celui de la dérivée en $v$ se ramène à un trinôme.

> [!INDICATION]
> Dans la dérivée en $u$, vérifiez le facteur provenant de $v'(u)$ et la plage des valeurs de $v$. Placez ensuite sur le même axe l'origine, l'annulation et le maximum.

#### Solution

Pour $0<\theta<\pi/2$, posons $c=\cos\theta$, $s=\sin\theta$ et $v=e^{u^2}$. Le dénominateur $D=v^2-2cv+1$ est strictement positif. Le numérateur $cv-1$ s'annule une seule fois pour $u\geq0$, en

$$
\boxed{a=\sqrt{\ln(1/c)}}.
$$

La fonction est négative avant $a$ et positive après $a$. En dérivant par rapport à $u$, on obtient

$$
W_\theta'(u)=\frac{2uv(-cv^2+2v-c)}{D^2}.
$$

Le trinôme en $v$ a pour racines $(1-s)/c$ et $(1+s)/c$. La première vaut $c/(1+s)$ et est strictement inférieure à $1$. La seconde est supérieure à $1/c$. **La dérivée s'annule en $0$ et en $b$**, où

$$
\boxed{b=\sqrt{\ln((1+s)/c)}}.
$$

La dérivée est positive sur $]0,b[$ et négative sur $]b,+\infty[$. À l'origine et à l'infini, on trouve

$$
\boxed{W_\theta(0)=-\frac12}.
$$

$$
\boxed{\lim_{u\to+\infty}W_\theta(u)=0}.
$$

La convergence se fait par valeurs positives, car $W_\theta(u)\sim c/v$ à l'infini. Au sommet, la substitution de $v=(1+s)/c$ donne $W_\theta(b)=(1-s)/(2s)$. L'esquisse, sans échelle, indique le passage par $a$, le maximum en $b$ et l'asymptote horizontale.

~~~text
   Wθ
   ↑                           ● b
   │                        ╱     ╲
   │                      ╱          ╲____
   │                    ╱                  ‾‾‾→ 0⁺
 0 ┼──────────────────● a─────────────────────────→ u
   │              ╱
   │          _╱
−½ ●──────‾
~~~

> [!PIEGE]
> Seule la racine du trinôme qui appartient à $[1,+\infty[$ peut produire un zéro de la dérivée pour $u>0$. Il faut traiter l'origine séparément, car la dérivée de $u\mapsto e^{u^2}$ y est nulle. La courbe commence donc par une tangente horizontale.

### Q14

> [!INDICATION]
> Calculez la limite du noyau pour $u>0$. Pour discuter son intégrale, fixez d'abord une borne inférieure strictement positive.

> [!INDICATION]
> Utilisez le signe trouvé à la question précédente et cherchez une minoration valable jusqu'à l'origine en ajoutant $1/2$ au noyau. Vous pourrez ensuite faire décroître la borne de troncature.

#### Solution

Avec les notations de Q13, on a

$$
W_\theta(u)+\frac12=\frac{v^2-1}{2D}.
$$

Cette quantité est positive ou nulle. Fixons $0<\delta<1$. Comme $a=\sqrt{\ln(1/\cos\theta)}$ tend vers $0$, pour $\theta$ assez petit, $W_\theta$ est positive pour $u\geq\delta$. On en déduit

$$
\int_0^{+\infty}W_\theta(u)\,du\geq-\frac{\delta}{2}+\int_\delta^1 W_\theta(u)\,du.
$$

Sur $[\delta,1]$, $W_\theta(u)$ tend uniformément vers $1/(e^{u^2}-1)$. En effet, le quotient de Q12 est continu en $(u,\theta)$ sur ce segment jusqu'à $\theta=0$, son dénominateur restant minoré par $(e^{\delta^2}-1)^2$. Par conséquent,

$$
\liminf_{\theta\downarrow0}\int_0^{+\infty}W_\theta(u)\,du\geq-\frac{\delta}{2}+\int_\delta^1\frac{du}{e^{u^2}-1}.
$$

Lorsque $\delta\downarrow0$, le membre de droite croît vers $+\infty$ puisque l'intégrande est équivalent à $u^{-2}$ en $0$. D'après Q12,

$$
\boxed{\lim_{\theta\downarrow0}C(\theta)=+\infty}.
$$

> [!METHODE]
> Pour prouver que l'intégrale franchit tout seuil, choisissez d'abord $\delta$ assez petit pour que l'intégrale limite sur $[\delta,1]$ soit grande. Choisissez ensuite $\theta$ assez petit pour retrouver presque la même valeur sur ce segment. La minoration uniforme sur $[0,\delta]$ et le signe sur $[1,+\infty[$ permettent de transférer cette estimation à l'intégrale entière.
>
> La convergence sur un segment éloigné de zéro est ordinaire. C'est en rapprochant le segment de zéro que l'on révèle la divergence, grâce au comportement en $u^{-2}$.

## Bilan

En approchant $1$ par l'axe réel, on a obtenu la singularité principale $\sqrt\pi/\sqrt{1-x}$ et le terme constant $(1+\sqrt2)f(-1)$. Sur le cercle, la série converge aux points différents de $1$ et sa partie réelle diverge vers $+\infty$ à l'approche de ce point. La représentation intégrale explique ces comportements et permet aussi de traiter l'axe réel loin du disque.

**Méthodes à retenir**

- Q1–Q2. Comparer les rectangles à l'intégrale grâce à la décroissance et sommer les écarts par télescopage. Pour une erreur relative, la hauteur de comparaison doit être évaluée du bon côté du point étudié.
- Q5–Q6. Passer des coefficients aux sommes partielles et réintégrer la fonction en escalier. Isoler l'ordre constant en contrôlant séparément le reste et le changement de variable.
- Q8, Q10 et Q12. Utiliser les sommes géométriques finies de deux façons. Leur reste exact sert à intégrer terme par terme, tandis que les blocs de sommes géométriques servent à la sommation par parties sur le cercle.
- Q9 et Q14. Contrôler les zones séparément avant de passer à la limite. En Q9, on estime l'écart près du seuil mobile $t$. En Q14, on éloigne provisoirement l'intégrale du point singulier pour en établir la divergence.

**À revoir.** Les intégrales impropres de référence, la sommation par parties, les développements limités du logarithme et le critère de Cauchy uniforme. Pour s'entraîner sur des situations classiques, reprendre Q1 avec une autre fonction décroissante intégrable ou Q10 avec un autre poids positif décroissant vers zéro.
