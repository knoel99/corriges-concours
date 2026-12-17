# Centrale-Supélec PSI — Maths 2 2018 · Corrigé guidé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | GPT-6.2 Astra | max · vitesse non renseignée | non renseignée | — |

## Présentation du sujet

Un moment consiste à pondérer une loi, une suite ou une fonction par une puissance d’ordre fixé, puis à sommer ou à intégrer. Le sujet pose deux questions différentes : **comment calculer les moments à partir d’une fonction génératrice ?** Et, pour des suites ou des fonctions à valeurs réelles, **peut-on avoir des moments tous nuls sans être identiquement nul ?**

- **Partie I, Q1 à Q13.** La formule de transfert pour une variable discrète et le développement de l’exponentielle conduisent à la génératrice des moments. Les exemples de Poisson, de Bernoulli et de loi uniforme font travailler deux limites classiques.
- **Partie II, Q14 à Q31.** C’est la partie la plus longue. On part d’une fonction dont toutes les dérivées s’annulent en $1$. Pour que cette propriété se traduise par des identités sur les coefficients d’une série entière, il faudra justifier l’évaluation des séries dérivées **au bord** de leur intervalle de convergence.
- **Partie III, Q32 à Q38.** Elle se traite indépendamment de la partie II. Une exponentielle complexe facilite les dérivations ; le choix d’une composante réelle et une symétrie de la gaussienne permettent de conclure.

**Organisation possible des 4 heures** : 55 minutes pour I, 1 h 50 pour II, 55 minutes pour III et 20 minutes de relecture. Les calculatrices sont autorisées, mais les calculs sont littéraux. Les exemples de I.B, les raccords de fonctions et la symétrie de Q36 sont accessibles même si l’on bloque sur la série double de II.B. Aux Q23, Q27 et Q29, réserver une phrase à la convergence : elle justifie une opération différente dans chacune de ces questions.

## Partie I — Moments d’une variable aléatoire

Pour une variable discrète prenant les valeurs $x_j$ avec probabilités $\pi_j$, le critère d’existence de $\mathbb E(g(X))$ est la convergence de $\sum_j\pi_j|g(x_j)|$. Pour les puissances de la variable positive $X$, il suffit donc de contrôler une série à termes positifs.

### Q1
> [!INDICATION]
> Comparer deux puissances d’un même réel en distinguant les bases plus petites que $1$ des bases plus grandes que $1$.

#### Solution
On raisonne pour chaque issue $\omega$, en posant $x=X(\omega)$. Si $x\le1$, la puissance $x^k$ reste entre $0$ et $1$. Si $x\ge1$, la fonction $j\mapsto x^j$ est croissante, de sorte que $x^k\le x^n$ pour $k\le n$. Le majorant $1+x^n$ convient dans les deux cas :
$$\boxed{0\le X^k\le1+X^n\qquad(1\le k\le n).}$$

### Q2
> [!INDICATION]
> Multiplier l’inégalité ponctuelle par la probabilité de la valeur considérée, puis sommer.

#### Solution
Le terme $x_j^k\pi_j$ est positif et majoré par $(1+x_j^n)\pi_j$. La somme des majorants vaut $1+m_n(X)$, qui est finie par hypothèse. Le critère de comparaison assure donc l’existence de l’espérance de $X^k$ pour tout $1\le k<n$, avec
$$\boxed{m_k(X)\le1+m_n(X).}$$

### I.A – Fonction génératrice des moments

### Q3
> [!INDICATION]
> Quelle opération sur une série entière, suivie d’une évaluation au centre, isole un coefficient ?

#### Solution
À l’intérieur du rayon de convergence, on peut dériver la série entière autant de fois que nécessaire. Après $p$ dérivations, les termes d’ordre inférieur à $p$ ont disparu. En évaluant en zéro, les termes qui provenaient des degrés strictement supérieurs à $p$ s’annulent aussi. Le terme restant est le coefficient de $t^p$ multiplié par $p!$. Ce coefficient étant $m_p(X)/p!$, on trouve
$$\boxed{M_X^{(p)}(0)=m_p(X).}$$
Cela inclut $p=0$, puisque $M_X(0)=1$. Deux suites différentes ne peuvent donc pas produire la même fonction $M_X$ sur un voisinage de zéro.

### Q4
> [!INDICATION]
> Faire apparaître deux indices : l’un pour les valeurs prises par $X$, l’autre pour les puissances dans le développement de l’exponentielle.

> [!INDICATION]
> Avant d’intervertir les deux sommes, écrire la somme sur les valeurs de $X$ pour les termes pris en valeur absolue. À quel point faut-il alors évaluer la série entière ?

#### Solution
Fixons $t$ tel que $|t|<R_X$ et notons $\pi_j=\mathbb P(X=x_j)$. Le terme double à considérer est
$$u_{n,j}=\frac{t^n}{n!}x_j^n\pi_j.$$
À $n$ fixé, l’existence de $m_n(X)$ donne
$$\sum_j|u_{n,j}|=\frac{|t|^n}{n!}m_n(X).$$
Ces sommes sont à leur tour sommables sur $n$, par convergence de la série entière en $|t|$. Les deux hypothèses du préambule sont vérifiées. En sommant d’abord sur $j$, on obtient $M_X(t)$ ; en sommant d’abord sur $n$, on obtient
$$\sum_j\pi_j\left(\sum_{n=0}^\infty\frac{(tx_j)^n}{n!}\right)=\sum_j\pi_j e^{tx_j}.$$
Cette dernière somme est finie et ses termes sont positifs : c’est bien l’espérance de $e^{tX}$. Ainsi
$$\boxed{M_X(t)=\mathbb E(e^{tX})\qquad(|t|<R_X).}$$

> [!METHODE]
> La convergence de la série de l’exponentielle pour chaque valeur $x_j$ ne justifie pas à elle seule l’échange. Le calcul en $|t|$ donne exactement le contrôle global requis, y compris lorsque $t<0$.

### Q5
> [!INDICATION]
> Prendre d’abord un paramètre strictement positif. Dans quel sens peut-on maintenant sommer la famille de Q4 en utilisant directement l’hypothèse ?

> [!INDICATION]
> Distinguer deux objectifs : obtenir les moments, puis établir la convergence de la série qui les a pour coefficients.

#### Solution
Fixons $0<s<R$ et reprenons la famille positive $\pi_j(sx_j)^n/n!$. Cette fois, la somme connue est celle obtenue **en commençant par $n$** : pour chaque valeur $x_j$, elle vaut $\pi_j e^{sx_j}$, puis la somme sur $j$ vaut $\mathbb E(e^{sX})<\infty$.

Le préambule s’applique donc en prenant $j$ comme indice de ligne. À $n$ fixé, la somme sur $j$ est finie ; comme $s^n/n!>0$, cela donne l’existence du moment $m_n(X)$. L’égalité des deux sommes itérées donne ensuite
$$\sum_{n=0}^\infty m_n(X)\frac{s^n}{n!}=\mathbb E(e^{sX}).$$
La série entière converge ainsi pour chaque $s\in]0,R[$. Son rayon $R_X$ est donc au moins $R$. Nous sommes désormais dans les hypothèses de Q4, qui conclut aussi pour les paramètres négatifs et pour zéro :
$$\boxed{M_X(t)=\mathbb E(e^{tX})\qquad(-R<t<R).}$$

> [!PIEGE]
> L’existence séparée de chaque moment ne prouve pas que la série entière ait un rayon positif. Il faut contrôler la somme sur **tous** les ordres, pas seulement chaque terme.

### Q6
> [!INDICATION]
> Avant de développer des puissances de $X+Y$, factoriser son exponentielle. Quelle question fournit ensuite les moments en même temps que la génératrice ?

#### Solution
Posons $\rho=\min(R_X,R_Y)$. Pour $|t|<\rho$, Q4 fournit les espérances finies de $e^{tX}$ et $e^{tY}$. Ces variables sont indépendantes car elles sont des fonctions respectivement de $X$ et de $Y$. Leur produit admet donc une espérance et
$$\begin{aligned}
\mathbb E(e^{t(X+Y)})&=\mathbb E(e^{tX})\,\mathbb E(e^{tY})\\
&=M_X(t)M_Y(t).
\end{aligned}$$
La variable $X+Y$ est discrète et positive. Son exponentielle étant intégrable sur tout l’intervalle requis de paramètres, Q5 montre que **$X+Y$ a des moments de tous ordres** et que
$$\boxed{M_{X+Y}(t)=M_X(t)M_Y(t)\qquad(|t|<\rho).}$$

> [!METHODE]
> En identifiant le coefficient de $t^p$ dans ce produit et en le multipliant par $p!$, on retrouve la formule $\displaystyle m_p(X+Y)=\sum_{j=0}^p\binom pj m_j(X)m_{p-j}(Y)$. La génératrice rassemble ainsi toutes les formules du binôme en une seule identité.

### I.B – Exemples

Poisson et Bernoulli peuvent prendre la valeur zéro. Cela ne change rien aux preuves précédentes : elles demandent seulement $X\ge0$, avec la convention $X^0=1$.

### I.B.1) Loi de Poisson

### Q7
> [!INDICATION]
> Écrire le terme de la série définissant le moment d’ordre $p$. Quel critère de convergence convient à une série contenant une factorielle ?

#### Solution
Pour $\lambda>0$, la probabilité de la valeur $k$ est $e^{-\lambda}\lambda^k/k!$. Fixons $p\in\mathbb N$. Le terme en $k=0$ ne pose pas de problème ; pour $k\ge1$, le rapport de deux termes consécutifs de la série du moment vaut
$$\frac{(k+1)^p\lambda^{k+1}/(k+1)!}{k^p\lambda^k/k!}
=\left(1+\frac1k\right)^p\frac{\lambda}{k+1}.$$
Le premier facteur tend vers $1$ car $p$ est fixé, le second vers $0$. Le critère de d’Alembert s’applique et prouve que **$m_p(Z)$ existe pour tout $p$**. Si la loi de Poisson de paramètre nul est incluse par convention, elle est concentrée en zéro et a aussi tous ses moments.

### Q8
> [!INDICATION]
> Appliquer la formule de transfert à $e^{tZ}$ et reconnaître la série entière usuelle qui apparaît.

> [!INDICATION]
> Pour les deux moments, dériver la fonction trouvée plutôt que de calculer deux nouvelles sommes.

#### Solution
Pour tout réel $t$,
$$\begin{aligned}
\sum_{k=0}^{\infty} e^{tk}\mathbb P(Z=k)
&=e^{-\lambda}\sum_{k=0}^{\infty}\frac{(\lambda e^t)^k}{k!}\\
&=e^{-\lambda}e^{\lambda e^t}.
\end{aligned}$$
L’espérance est donc finie pour tout $t$. Q5 donne un rayon infini et
$$\boxed{M_Z(t)=\exp\bigl(\lambda(e^t-1)\bigr).}$$
Pour dériver, on peut conserver $M_Z$ en facteur :
$$\begin{aligned}
M_Z'(t)&=\lambda e^tM_Z(t),\\
M_Z''(t)&=(\lambda e^t+\lambda^2e^{2t})M_Z(t).
\end{aligned}$$
En $t=0$, $M_Z(0)=1$. La lecture des dérivées donne **$m_1(Z)=\lambda$ et $m_2(Z)=\lambda+\lambda^2$**.

> [!PIEGE]
> Le moment d’ordre deux est $\mathbb E(Z^2)$, pas la variance. C’est après soustraction de $m_1(Z)^2$ que l’on retrouve la variance $\lambda$.

### I.B.2) Somme de variables de Bernoulli

### Q9
> [!INDICATION]
> Calculer l’espérance de l’exponentielle pour une seule Bernoulli, puis exploiter l’indépendance mutuelle.

#### Solution
Écrivons $b=\lambda/n$ ; l’existence des lois considérées suppose $0\le b\le1$. Dans l’espérance de $e^{tX_i}$, la valeur zéro de $X_i$ contribue pour $1-b$ et la valeur un pour $be^t$. Par ailleurs, $S_n$ est bornée par $n$, donc son exponentielle est intégrable pour tout $t$. Ainsi
$$\begin{aligned}
M_{S_n}(t)&=\prod_{i=1}^n\mathbb E(e^{tX_i})\\
&=(1-b+be^t)^n.
\end{aligned}$$
En revenant au paramètre du sujet,
$$\boxed{M_{S_n}(t)=\left(1+\frac{\lambda}{n}(e^t-1)\right)^n.}$$

### Q10
> [!INDICATION]
> Prendre le logarithme à $t$ fixé. Quel développement limité suffit quand $n$ devient grand ?

#### Solution
Posons $c=\lambda(e^t-1)$, qui ne dépend plus de $n$. La base $1+c/n$ est positive pour $n$ assez grand et
$$n\ln(1+c/n)=c+O(1/n).$$
En passant à l’exponentielle, on obtient
$$\boxed{\lim_{n\to\infty}M_{S_n}(t)=\exp\bigl(\lambda(e^t-1)\bigr).}$$
Le calcul inclut $c=0$ : dans ce cas la puissance vaut constamment $1$. Pour $\lambda\ge0$ fixé, la condition $\lambda/n\le1$ ne restreint pas le passage à la limite.

### Q11
> [!INDICATION]
> Comparer comme fonctions de $t$, pas seulement au point $0$. Pour vérifier les premiers moments séparément, on peut utiliser la variance d’une somme indépendante.

#### Solution
L’expression limite de Q10 est exactement la génératrice obtenue en Q8 :
$$\boxed{\lim_{n\to\infty}M_{S_n}(t)=M_Z(t)\qquad(t\in\mathbb R).}$$
C’est la relation entre binomiale de paramètres $(n,\lambda/n)$ et loi de Poisson de paramètre $\lambda$, vue sur leurs génératrices. Pour les deux premiers moments, le contrôle est direct. La somme des espérances vaut $\lambda$, et la somme des variances vaut $\lambda(1-\lambda/n)$. Il en résulte
$$m_2(S_n)=\lambda(1-\lambda/n)+\lambda^2\xrightarrow[n\to\infty]{}\lambda+\lambda^2.$$
On retrouve ainsi les deux valeurs de Q8 à la limite.

> [!PIEGE]
> La convergence simple des génératrices ne justifierait pas, à elle seule, une dérivation de la limite. Le calcul par les variances évite cet échange.

### I.B.3) Loi uniforme discrète

### Q12
> [!INDICATION]
> Écrire d’abord la moyenne sur les $n$ valeurs équiprobables. Avant d’utiliser la formule géométrique, examiner le cas où la raison vaut $1$.

#### Solution
Les valeurs de $Y_n$ sont $1/n,2/n,\ldots,1$. Sa génératrice, définie sur $\mathbb R$ puisque le support est fini, vaut
$$M_{Y_n}(t)=\frac1n\sum_{k=1}^n e^{tk/n}.$$
Lorsque $t=0$, tous les termes valent $1$, donc **$M_{Y_n}(0)=1$**. Sinon, posons $v=e^{t/n}$. La somme de $v^k$ pour $k=1,\ldots,n$ vaut $v(v^n-1)/(v-1)$. Comme $v^n=e^t$, cela donne
$$\boxed{M_{Y_n}(t)=\frac{e^t-1}{n(1-e^{-t/n})}\qquad(t\ne0).}$$

### Q13
> [!INDICATION]
> Reprendre la moyenne avant sa simplification. À quelle subdivision de $[0,1]$ correspondent les points $k/n$ ?

#### Solution
Pour $t$ fixé, $u\mapsto e^{tu}$ est continue sur $[0,1]$. La formule en somme de Q12 est sa somme de Riemann aux extrémités droites des intervalles d’une subdivision de pas $1/n$. Par conséquent,
$$\lim_{n\to\infty}M_{Y_n}(t)=\int_0^1 e^{tu}\,du.$$
Cette intégrale vaut **$(e^t-1)/t$ pour $t\ne0$ et $1$ pour $t=0$**. On reconnaît la moyenne de l’exponentielle pour la loi uniforme sur le segment. On pouvait aussi, pour $t\ne0$, utiliser $n(1-e^{-t/n})\to t$ dans la forme géométrique.

## Partie II — Moments d’une suite numérique

La fonction $\varphi$ vaut $1$ en zéro, mais elle est construite pour se raccorder à la fonction nulle en $1$. Le but est de faire de son développement en zéro une suite de coefficients et de traduire le raccord en $1$ en identités sur cette suite.

### II.A – Étude d’une fonction

### Q14
> [!INDICATION]
> En dehors du raccord, utiliser les règles de composition. Pour le raccord, réécrire l’exposant en fonction de la seule quantité $\sqrt{1-x}$.

#### Solution
Pour $x<1$, le dénominateur est strictement positif et l’expression est une composition de fonctions $C^\infty$. Pour $x>1$, la fonction est constante. Au point $1$, posons $s=\sqrt{1-x}$ à gauche ; comme $x=1-s^2$, on a
$$-\frac{x}{\sqrt{1-x}}=s-\frac1s.$$
Lorsque $x\to1^-$, $s\to0^+$ et cette expression tend vers $-\infty$. Donc $\varphi(x)\to0$. C’est à la fois la valeur de $\varphi(1)$ et celle de la branche de droite. **La continuité est établie sur $\mathbb R$ et la régularité $C^\infty$ en dehors de $1$.**

### Q15
> [!INDICATION]
> Dériver d’abord par rapport à $s$, puis multiplier par $ds/dx$.

> [!INDICATION]
> Distinguer la limite de la dérivée sur la branche de gauche et l’existence de la dérivée au point de raccord.

#### Solution
Avec les notations de Q14, on dérive $e^{s-1/s}$. La dérivée de l’exposant par rapport à $s$ vaut $1+s^{-2}$ ; celle de $s$ par rapport à $x$ vaut $-1/(2s)$. Ainsi
$$\varphi'(x)=-\frac{1+s^2}{2s^3}e^s e^{-1/s}\qquad(x<1).$$
En posant $u=1/s$, le facteur potentiellement divergent se ramène à une puissance de $u$ multipliée par $e^{-u}$ : **la limite de $\varphi'(x)$ à gauche est nulle**.

Au point $1$ lui-même, le taux d’accroissement à gauche est
$$\frac{\varphi(x)-\varphi(1)}{x-1}=-s^{-2}e^{s-1/s}.$$
Il tend lui aussi vers zéro, et le taux d’accroissement à droite est nul. Donc $\varphi'(1)=0$. Les limites latérales de la dérivée sont égales à cette valeur : **$\varphi$ est $C^1$ sur $\mathbb R$**.

### Q16
> [!INDICATION]
> Il n’est pas nécessaire de calculer les dérivées successives. Factoriser l’exponentielle et chercher une classe de facteurs stable par dérivation.

> [!INDICATION]
> À chaque dérivation, l’opération sur une fonction de $s$ est $-\frac{1}{2s}\frac{d}{ds}$. Suivre les puissances de $s$ au dénominateur.

#### Solution
On peut choisir explicitement le dénominateur. Partons de $P_0=1$ et cherchons une écriture
$$\varphi^{(p)}(x)=\frac{P_p(s)}{s^{3p}}e^{s-1/s}.$$
Elle est exacte pour $p=0$. À l’ordre suivant, on dérive par rapport à $s$ le produit de $P_p(s)$, de $s^{-3p}$ et de l’exponentielle, puis on multiplie par $-1/(2s)$. En mettant au dénominateur commun $s^{3p+3}$, on trouve pour numérateur
$$P_{p+1}(s)=-\frac12\left[s^2P_p'(s)+(s^2-3ps+1)P_p(s)\right].$$
C’est un polynôme réel si $P_p$ en est un. La récurrence prouve donc l’écriture voulue avec **$Q_p(T)=T^{3p}$**, qui ne s’annule pas lorsque $T=\sqrt{1-x}>0$. À l’ordre un, le numérateur est $-(s^2+1)/2$, en accord avec Q15.

### Q17
> [!INDICATION]
> Une fois le dénominateur contrôlé, comparer la puissance de $1/s$ obtenue à l’exponentielle, en faisant tendre $1/s$ vers l’infini.

#### Solution
Pour $s$ proche de $0$, $P_p(s)$ est borné par continuité. La valeur absolue de la dérivée est donc majorée par une constante fois $s^{-3p}e^s e^{-1/s}$. Ici $e^s$ reste borné, et $u^{3p}e^{-u}\to0$ pour $u=1/s\to+\infty$. On a donc, pour tout ordre fixé,
$$\boxed{\lim_{x\to1^-}\varphi^{(p)}(x)=0.}$$

### Q18
> [!INDICATION]
> Faire une récurrence sur la régularité au point de raccord. À quelle fonction continue appliquer le théorème de la limite de la dérivée à l’étape $p$ ?

#### Solution
La continuité de $\varphi$ est acquise. Supposons le raccord déjà établi jusqu’à l’ordre $p-1$. La fonction $\varphi^{(p-1)}$ est alors continue en $1$ et dérivable de part et d’autre. Sa dérivée tend à gauche vers zéro par Q17 et elle est nulle à droite. Le théorème de la limite de la dérivée, conséquence du théorème des accroissements finis, assure que $\varphi^{(p-1)}$ est dérivable en $1$ et que sa dérivée y vaut zéro. Cette nouvelle dérivée est continue en $1$ d’après les mêmes limites. La récurrence donne
$$\boxed{\varphi\in C^\infty(\mathbb R),\qquad \varphi^{(p)}(1)=0\quad(p\ge1).}$$

> [!METHODE]
> Une fonction peut avoir toutes ses dérivées nulles en un point, y compris sa valeur, sans être nulle dans un voisinage. Ici $\varphi(x)>0$ pour $x<1$ : son développement de Taylor en $1$, dont tous les coefficients sont nuls, ne représente pas la fonction à gauche de $1$.

### II.B – Développements en série

### Q19
> [!INDICATION]
> Utiliser la série de l’exponentielle en conservant tout l’exposant comme argument.

#### Solution
La formule $e^w=\sum_{q=0}^\infty w^q/q!$ est valable pour tout réel $w$. Pour $|x|<1$, nous sommes sur la branche exponentielle de $\varphi$ et pouvons prendre $w=-x/\sqrt{1-x}$. En élevant ce réel à la puissance $q$, on trouve
$$\boxed{\varphi(x)=\sum_{q=0}^\infty\frac{(-1)^q}{q!}x^q(1-x)^{-q/2}.}$$
Ce n’est pas encore une série entière en $x$ : le facteur qui accompagne $x^q$ dépend toujours de $x$.

### Q20
> [!INDICATION]
> Penser au développement d’une puissance réelle de $1-x$. On peut aussi le retrouver par l’équation différentielle satisfaite par cette puissance.

> [!INDICATION]
> Pour reconnaître $H_p$, lire le produit de $p$ facteurs consécutifs du plus grand au plus petit.

#### Solution
Posons $a=q/2>0$. Retrouvons les coefficients du développement du binôme. La fonction cherchée satisfait $(1-x)S'=aS$ avec $S(0)=1$. Pour une série de coefficients $c_p$, cela suggère $c_0=1$ et
$$c_{p+1}=\frac{a+p}{p+1}c_p.$$
Réciproquement, avec ces coefficients, le rapport $c_{p+1}/c_p$ tend vers $1$, donc la série $S(x)=\sum_p c_px^p$ converge pour $|x|<1$. La relation de récurrence y entraîne $(1-x)S'=aS$ par dérivation terme à terme. Ainsi la dérivée de $(1-x)^aS(x)$ est nulle ; sa valeur en zéro étant $1$, on a bien $S(x)=(1-x)^{-a}$.

Pour $p\ge1$, le coefficient $c_p$ est le produit de $a,a+1,\ldots,a+p-1$ divisé par $p!$. C’est $H_p(a+p-1)$ par définition, et $c_0=H_0(a-1)$. D’où
$$\boxed{(1-x)^{-q/2}=\sum_{p=0}^\infty H_p\left(\frac q2+p-1\right)x^p\qquad(|x|<1).}$$

### Q21
> [!INDICATION]
> Traiter à part le terme de Q19 auquel Q20 ne s’applique pas. Décaler ensuite l’indice extérieur pour le faire commencer à zéro.

#### Solution
Le terme de rang $q=0$ est la constante $1$. Pour chaque $q\ge1$, on peut développer le facteur $(1-x)^{-q/2}$ par Q20 :
$$\varphi(x)-1=\sum_{q=1}^\infty\frac{(-1)^q x^q}{q!}
\left(\sum_{p=0}^\infty H_p(q/2+p-1)x^p\right).$$
Posons $i=q-1$ dans la somme extérieure et $j=p$ dans la somme intérieure. La puissance de $x$ est $i+j+1$, et l’argument de $H_j$ est $(i-1)/2+j$. Ainsi
$$a_{i,j}(x)=\frac{(-1)^{i+1}}{(i+1)!}H_j\left(\frac{i-1}{2}+j\right)x^{i+j+1},$$
et l’on obtient **$\displaystyle\varphi(x)=1+\sum_{i=0}^\infty\left(\sum_{j=0}^\infty a_{i,j}(x)\right)$**. À ce stade, on a conservé l’ordre des deux sommations : aucune sommation par diagonales n’a encore été faite.

### Q22
> [!INDICATION]
> Examiner le signe des facteurs dans le produit qui définit le coefficient de Hilbert pour ces arguments précis.

> [!INDICATION]
> Refaire la sommation intérieure de Q20 au point $r=|x|$, puis reconnaître la série restante.

#### Solution
Pour $a=(i+1)/2$, le coefficient $H_j(a+j-1)$ est positif : il vaut $1$ si $j=0$, et sinon ses $j$ facteurs au numérateur sont tous au moins $a>0$. En prenant les valeurs absolues, le signe $(-1)^{i+1}$ disparaît et la puissance de $x$ devient une puissance de $r=|x|$. On trouve pour une ligne :
$$\begin{aligned}
\sum_{j=0}^\infty|a_{i,j}(x)|
&=\frac{r^{i+1}}{(i+1)!}\sum_{j=0}^\infty H_j(a+j-1)r^j\\
&=\frac{1}{(i+1)!}\left(\frac r{\sqrt{1-r}}\right)^{i+1}.
\end{aligned}$$
Puisque $i+1$ parcourt les entiers à partir de $1$, on obtient
$$\boxed{\sum_{i=0}^\infty\sum_{j=0}^\infty |a_{i,j}(x)|
=\exp\left(\frac{|x|}{\sqrt{1-|x|}}\right)-1.}$$
La finitude de ce nombre, pour tout $|x|<1$, est ce qui permettra le regroupement suivant.

### Q23
> [!INDICATION]
> Dans le tableau de termes doubles, sur quels indices se trouve une même puissance de $x$ ?

> [!INDICATION]
> Fixer la puissance $n\ge1$, appeler $k$ l’indice intérieur $j$ et exprimer l’indice extérieur en fonction de $n$ et $k$.

#### Solution
Q22 fournit la sommabilité absolue exigée au préambule. On peut donc regrouper selon la valeur de $i+j$. Puisque l’exposant est $i+j+1$, le coefficient de $x^n$ provient de la diagonale $i+j=n-1$. Sur cette diagonale, $j=k$ varie de $0$ à $n-1$ et $i=n-1-k$. Le signe est $(-1)^{n-k}$, le dénominateur $(n-k)!$, et l’argument du polynôme est
$$\frac{n-2-k}{2}+k=\frac{n+k}{2}-1.$$
Il n’y a aucun terme constant dans le tableau ; la constante de Q21 donne $a_0=1$. Finalement, pour tout $|x|<1$, **$\varphi(x)=\sum_{n=0}^\infty a_nx^n$**, avec
$$\boxed{a_n=\sum_{k=0}^{n-1}\frac{(-1)^{n-k}}{(n-k)!}H_k\left(\frac{n+k}{2}-1\right)\qquad(n\ge1).}$$
On peut vérifier le décalage à l’ordre un : le seul couple possible est $(0,0)$ et son terme vaut $-x$, en accord avec $\varphi'(0)=-1$.

### II.C – Un prolongement dans $\mathbb C$

### Q24
> [!INDICATION]
> Entre $|z|$ et $1$, choisir un réel où la convergence est déjà connue. Que sait-on alors du terme général en ce point ?

#### Solution
Fixons $z$ dans le disque ouvert et choisissons $\rho$ tel que $|z|<\rho<1$. Par Q23, $\sum_n a_n\rho^n$ converge. La suite $(a_n\rho^n)$ tend donc vers zéro et est bornée en module par un réel $C$. Pour tout $n$,
$$|a_n z^n|\le C\left(\frac{|z|}{\rho}\right)^n.$$
La raison du majorant géométrique est strictement inférieure à $1$. Ainsi **la série converge absolument dans tout le disque ouvert**, et son rayon est au moins $1$. Il n’a pas été nécessaire de donner un sens complexe à la racine carrée de la définition de $\varphi$.

### Q25
> [!INDICATION]
> Quel est le coefficient de degré $n$ après $p$ dérivations formelles ? Rappeler la propriété du rayon de convergence des séries dérivées.

#### Solution
Le terme qui donne le degré $n$ après $p$ dérivations est celui de degré initial $n+p$. Son nouveau coefficient est
$$b_{n,p}=\frac{(n+p)!}{n!}a_{n+p}.$$
Le théorème sur les séries entières garantit que chaque série dérivée formelle conserve le rayon de convergence. D’après Q24, **$\sum_n b_{n,p}z^n$ converge pour tout $|z|<1$**. Sur l’intervalle réel $]-1,1[$, la dérivation terme à terme calcule effectivement la dérivée d’ordre $p$ de la somme. Comme cette somme initiale est $\varphi$, on obtient
$$\boxed{\Phi_p(x)=\varphi^{(p)}(x)\qquad(-1<x<1).}$$
Le théorème ne fournit encore aucune information de convergence au point $x=1$.

### Q26
> [!INDICATION]
> L’intervalle demandé est ouvert. Peut-on utiliser la régularité établie en II.A sur un intervalle fermé plus grand ?

#### Solution
Pour $p=0$ comme pour $p\ge1$, $\varphi^{(p)}$ est continue sur $\mathbb R$. En particulier, sa valeur absolue admet un maximum fini sur le segment $[-1,1]$. Ce maximum majore $|\varphi^{(p)}|$ sur le sous-intervalle $]-1,1[$. **La fonction demandée est donc bornée.**

> [!PIEGE]
> Cette preuve porte seulement sur la variable réelle. Une borne sur un diamètre ne donne pas, par cet argument, une borne sur tout le disque. La bornitude de $\Phi_p$ sur $\mathcal D$ est une **donnée admise** du sujet.

### Q27
> [!INDICATION]
> Sur le cercle de rayon $r$, écrire la dépendance en $\theta$ du monôme de degré $k$. Quel est l’effet du facteur $e^{-in\theta}$ ?

> [!INDICATION]
> Avant de prendre la moyenne sur un tour, chercher un majorant sommable indépendant de l’angle.

#### Solution
Pour $0<r<1$, la série entière de Q25 converge absolument au point réel $r$. Ainsi $\sum_k |b_{k,p}|r^k$ est finie. Sur le cercle, après multiplication par $e^{-in\theta}$, le terme de rang $k$ est $b_{k,p}r^k e^{i(k-n)\theta}$ ; son module ne dépend pas de $\theta$. La série converge donc normalement, et en particulier uniformément sur $[0,2\pi]$. On peut intégrer terme à terme.

Si $k\ne n$, la primitive de $e^{i(k-n)\theta}$ prend la même valeur en $0$ et en $2\pi$. Si $k=n$, on intègre la constante $1$. En divisant par $2\pi$, seul subsiste le terme $b_{n,p}r^n$, d’où
$$\boxed{\frac1{2\pi}\int_0^{2\pi}\Phi_p(re^{i\theta})e^{-in\theta}\,d\theta
=\frac{(n+p)!}{n!}a_{n+p}r^n.}$$

> [!METHODE]
> La moyenne sur un cercle permet ici d’extraire un coefficient par l’identité élémentaire sur les exponentielles $e^{ik\theta}$. Aucune formule d’intégration en variable complexe n’est nécessaire.

### Q28
> [!INDICATION]
> Majorer le module de la moyenne de Q27 grâce à la donnée qui suit Q26. De quelles variables cette borne est-elle indépendante ?

> [!INDICATION]
> Faire varier $r$ à indices fixés, puis estimer le produit de $p$ facteurs consécutifs lorsque l’indice du coefficient est grand.

#### Solution
Fixons $p\ge1$ et notons $B_p$ une borne de $|\Phi_p|$ sur le disque. Pour chaque $n\ge1$, le module de la moyenne intégrale est au plus $B_p$. Q27 fournit donc, pour tout $0<r<1$,
$$\frac{(n+p)!}{n!}|a_{n+p}|r^n\le B_p.$$
On fait tendre $r$ vers $1$ : le facteur $r^n$ tend vers $1$ et le membre de droite ne change pas. Posons maintenant $m=n+p$. Pour $m\ge2p$, les entiers $m-p+1,\ldots,m$ sont tous au moins $m/2$. Leur produit est donc au moins $(m/2)^p$. En divisant la borne précédente par ce produit, on a
$$\boxed{|a_m|\le 2^pB_p\,m^{-p}\qquad(m\ge2p).}$$
Cela donne $K_p=2^pB_p$ et $N_p=2p$. Pour $p=0$, on demande seulement une borne constante : la borne déjà obtenue pour $p=1$ convient, par exemple avec $K_0=K_1$ et $N_0=2$.

> [!PIEGE]
> On n’a pas remplacé $r$ par $1$ sous l’intégrale. C’est l’**inégalité sur le coefficient**, valable pour chaque $r<1$, que l’on passe à la limite.

### Q29
> [!INDICATION]
> Quelle puissance dans la borne de Q28 donne une série numérique convergente ? Utiliser ensuite la continuité de la somme plutôt qu’une substitution formelle de $x=1$.

#### Solution
Sur $[0,1]$, la norme uniforme de $x\mapsto a_nx^n$ est $|a_n|$, atteinte en $1$. Q28 donne $|a_n|\le K_2/n^2$ à partir d’un certain rang, donc la somme des normes est finie. C’est exactement la **convergence normale sur $[0,1]$**.

Les termes étant continus, la somme est continue sur le segment, y compris à l’extrémité droite. Sur $[0,1[$, la somme vaut $\varphi(x)$ par Q23. Sa valeur en $1$ est donc la limite à gauche de $\varphi$, soit zéro. D’où
$$\boxed{\sum_{n=0}^\infty a_n=0.}$$

### Q30
> [!INDICATION]
> Le coefficient de la série dérivée présente $p$ facteurs supplémentaires. Choisir dans Q28 un ordre qui compense ces facteurs tout en laissant un majorant sommable.

#### Solution
Le coefficient de degré $n$ est $b_{n,p}=(n+p)\cdots(n+1)a_{n+p}$. Le produit comporte $p$ facteurs, chacun au plus égal à $n+p$. On applique Q28 à l’indice $n+p$, avec l’ordre **$p+2$**. Pour $n$ assez grand,
$$\begin{aligned}
|b_{n,p}|&\le (n+p)^p |a_{n+p}|\\
&\le \frac{K_{p+2}}{(n+p)^2}.
\end{aligned}$$
Le majorant est sommable et convient pour $|b_{n,p}x^n|$ sur tout $[0,1]$. Il y a convergence normale, donc continuité de la somme sur le segment. À l’intérieur elle coïncide avec $\varphi^{(p)}$ ; on connaît par Q18 sa limite à gauche en $1$. Par conséquent,
$$\boxed{\sum_{n=0}^\infty (n+p)(n+p-1)\cdots(n+1)a_{n+p}=\varphi^{(p)}(1)=0.}$$

### Q31
> [!INDICATION]
> Réindexer Q30 pour que le terme de la suite s’écrive $a_n$. Quelle famille de polynômes en $n$ a-t-on alors devant soi ?

> [!INDICATION]
> Pour passer à $n^p$, il n’est pas nécessaire de calculer les coefficients de changement de base : les degrés des polynômes suffisent.

#### Solution
Il faut établir à la fois l’existence et la valeur de chaque moment. Pour l’existence, Q28 à l’ordre $p+2$ majore $n^p|a_n|$ par $K_{p+2}/n^2$ pour $n$ assez grand. On peut donc définir, pour tout polynôme réel $P$, la somme absolument convergente
$$L(P)=\sum_{n=0}^\infty P(n)a_n.$$
Elle dépend linéairement de $P$.

Posons $F_0=1$ et $F_j(T)=T(T-1)\cdots(T-j+1)$ pour $j\ge1$. Q29 dit que $L(F_0)=0$. Q30, avec $p=j$, dit que $\sum_{m=j}^\infty F_j(m)a_m=0$ après réindexation. On ne change pas cette somme en la faisant commencer en zéro, car $F_j(m)=0$ pour $m=0,\ldots,j-1$. Ainsi $L(F_j)=0$ pour tout $j$.

Les polynômes $F_0,\ldots,F_p$ sont de degrés échelonnés de $0$ à $p$ ; ils forment une base de l’espace des polynômes de degré au plus $p$. Par exemple, $T^2=F_2+F_1$. En général, $T^p$ est combinaison linéaire des $F_j$ pour $j\le p$, donc $L(T^p)=0$. On a construit **une suite non nulle** puisque $a_0=1$, telle que
$$\boxed{\sum_{n=0}^{\infty}n^pa_n=0\qquad(p\in\mathbb N).}$$

## Partie III — Moments d’une fonction

Les deux facteurs utiles sont l’enveloppe réelle, qui rend les intégrales convergentes, et l’oscillation, qui permet les compensations de signe. L’écriture complexe les réunit dans une fonction dont les dérivées ont une forme simple.

### III.A – Étude d’une fonction à valeurs dans $\mathbb C$

### Q32
> [!INDICATION]
> Quelle partie de l’exposant contrôle le module d’une exponentielle complexe ?

#### Solution
Pour $x>0$, le facteur $\exp(i\ln x/(2\pi))$ a pour module $1$. Le module de $\theta$ se réduit donc à
$$|\theta(x)|=\exp\left(-\frac{(\ln x)^2}{4\pi^2}\right).$$
Lorsque $x\to0^+$, le logarithme tend vers $-\infty$, son carré vers $+\infty$. Ainsi **le module tend vers zéro**, ce qui donne aussi la continuité de $\theta$ au point de raccord.

### Q33
> [!INDICATION]
> Noter $h$ le polynôme qui est appliqué à $\ln x$ dans l’exposant. Commencer par exprimer $\theta'$ en factorisant $\theta$.

> [!INDICATION]
> Pour l’hérédité, dériver les trois facteurs $x^{-n}$, $P_n(\ln x)$ et $\theta(x)$ en gardant un dénominateur commun.

#### Solution
Sur $]0,+\infty[$, le logarithme est $C^\infty$. En posant
$$h(T)=-\frac{T^2}{4\pi^2}+\frac{iT}{2\pi},$$
on a $\theta(x)=e^{h(\ln x)}$, de classe $C^\infty$ sur cet intervalle. Sa première dérivée est $x^{-1}h'(\ln x)\theta(x)$, où $h'(T)=-T/(2\pi^2)+i/(2\pi)$.

Partons de $P_0=1$. Supposons que $\theta^{(n)}(x)=x^{-n}P_n(\ln x)\theta(x)$. Après dérivation, on factorise $x^{-n-1}\theta(x)$. Il reste, évalués en $\ln x$, les trois termes $-nP_n$, $P_n'$ et $h'P_n$. Le choix
$$P_{n+1}=P_n'+(h'-n)P_n$$
assure donc l’hérédité. Chacun de ces termes est polynomial à coefficients complexes, ce qui prouve
$$\boxed{\theta^{(n)}(x)=\frac{P_n(\ln x)}{x^n}\theta(x)\qquad(x>0).}$$

### Q34
> [!INDICATION]
> Avec $y=-\ln x$, traduire séparément la puissance $x^{-n}$ et le module de $\theta$. Comparer les degrés des termes dans l’exposant obtenu.

#### Solution
Le changement de variable envoie $x\to0^+$ sur $y\to+\infty$. On a $x^{-n}=e^{ny}$, d’où
$$|\theta^{(n)}(e^{-y})|=|P_n(-y)|\,e^{ny-y^2/(4\pi^2)}.$$
Le terme linéaire $ny$ ne peut pas compenser le terme quadratique négatif. Plus précisément, pour $y\ge8\pi^2 n$, l’exposant est au plus $-y^2/(8\pi^2)$. Le produit d’un polynôme en $y$ par cette gaussienne tend vers zéro. Ainsi
$$\boxed{\lim_{x\to0^+}|\theta^{(n)}(x)|=0.}$$

### Q35
> [!INDICATION]
> Reprendre le raccord de Q18. Comment appliquer un résultat sur les dérivées de fonctions réelles lorsque la fonction est à valeurs complexes ?

#### Solution
Sur $]-\infty,0[$, toutes les dérivées de $\theta$ sont nulles. Q32 assure la continuité en $0$. Supposons que le raccord $C^n$ soit déjà établi. Sur la branche de droite, Q34 à l’ordre $n+1$ assure que la dérivée de $\theta^{(n)}$ tend vers zéro. Les parties réelle et imaginaire de $\theta^{(n)}$ sont continues et ont donc chacune des dérivées latérales hors de zéro dont les limites sont nulles des deux côtés. Le théorème de la limite de la dérivée appliqué à chacune donne le raccord à l’ordre suivant, avec dérivée nulle en zéro. Ainsi
$$\boxed{\theta\in C^\infty(\mathbb R,\mathbb C),\qquad \theta^{(n)}(0)=0\quad(n\ge0).}$$

### III.B – Étude d’une intégrale

### Q36
> [!INDICATION]
> Vérifier l’intégrabilité avant de chercher une compensation. Pour la symétrie, où se trouve le centre de la gaussienne ?

#### Solution
La valeur absolue du sinus ne dépasse pas $1$, donc il suffit d’intégrer $e^{-(t-p\pi)^2}$. Cette gaussienne est intégrable : après translation, $e^{-u^2}\le e^{-|u|}$ pour $|u|\ge1$, et la fonction est continue sur le segment restant. Ainsi $I_p$ est absolument convergente.

Posons maintenant $u=t-p\pi$. Comme $p$ est entier, $\sin(u+p\pi)=(-1)^p\sin u$, de sorte que
$$I_p=(-1)^p\int_{-\infty}^{+\infty} e^{-u^2}\sin u\,du.$$
La gaussienne est paire et le sinus impair. Les intégrales sur les deux demi-droites sont donc opposées, d’où **$I_p=0$ pour chaque $p\in\mathbb N$**.

### Q37
> [!INDICATION]
> Écrire séparément la différentielle du changement de variable et le terme croisé dans le développement du carré. Ils contribuent tous deux à la puissance de $x$.

#### Solution
Quand $x$ parcourt $]0,+\infty[$, $t=(\ln x)/(2\pi)$ parcourt $\mathbb R$ dans le sens croissant. La différentielle est $dt=dx/(2\pi x)$. L’exposant devient
$$\begin{aligned}
-\left(\frac{\ln x}{2\pi}-p\pi\right)^2
&=-\frac{(\ln x)^2}{4\pi^2}+p\ln x-p^2\pi^2.
\end{aligned}$$
En exponentiant, le terme croisé donne le facteur $x^p$. Le $1/x$ de la différentielle ramène sa puissance à $p-1$. Le sinus s’écrit $\sin((\ln x)/(2\pi))$. Ainsi
$$\boxed{I_p=\frac{e^{-p^2\pi^2}}{2\pi}\int_0^{+\infty}x^{p-1}
\exp\left(-\frac{(\ln x)^2}{4\pi^2}\right)
\sin\left(\frac{\ln x}{2\pi}\right)\,dx.}$$
Le changement de variable s’applique aussi au module de l’intégrande : l’intégrale écrite à droite est **absolument convergente** par Q36.

### Q38
> [!INDICATION]
> Quelle composante de $\theta$ contient le sinus de Q37 ? Vérifier qu’elle prend au moins une valeur non nulle.

> [!INDICATION]
> Fixer l’ordre du moment désiré, puis choisir l’entier de Q37 en tenant compte de la différentielle calculée à cette question.

#### Solution
Prenons la partie imaginaire de $\theta$. La fonction réelle candidate est donc
$$f(x)=
\begin{cases}
0,&x\le0,\\
\exp\left(-\dfrac{(\ln x)^2}{4\pi^2}\right)
\sin\left(\dfrac{\ln x}{2\pi}\right),&x>0.
\end{cases}$$
Par Q35, elle est de classe $C^\infty$ sur $\mathbb R$, raccord compris. Pour vérifier qu’elle n’est pas nulle, prenons $\ln x=\pi^2$ : l’argument du sinus est $\pi/2$ et $f(e^{\pi^2})=e^{-\pi^2/4}>0$.

Soit maintenant $k\in\mathbb N$. Il faut une puissance $x^k$ dans l’intégrale : choisissons **$p=k+1$** en Q37. La convergence absolue établie à cette question assure que $x\mapsto x^kf(x)$ est intégrable sur la demi-droite positive ; elle est identiquement nulle sur l’autre demi-droite. Le moment existe donc et vaut
$$\boxed{\mu_k(f)=2\pi e^{(k+1)^2\pi^2}I_{k+1}=0.}$$
L’ordre zéro est bien inclus : il correspond à $I_1$, pas à $I_0$.

## Bilan

Trois passages de ce sujet sont particulièrement transposables :

- **De l’espérance à la série entière.** Écrire les termes à deux indices, puis sommer leurs modules dans l’ordre permis par les hypothèses. En Q4, on connaît d’abord les moments ; en Q5, on connaît d’abord l’espérance de l’exponentielle.
- **Du disque ouvert au point du bord.** Extraire un coefficient sur un cercle de rayon $r<1$, utiliser une borne indépendante de $r$, puis laisser $r$ tendre vers $1$ dans l’inégalité. La décroissance des coefficients ainsi obtenue assure ensuite la convergence normale : c’est seulement alors que les valeurs en $1$ donnent les sommes des séries dérivées.
- **D’une intégrale oscillante à un moment.** Identifier le centre de symétrie, établir la convergence absolue, puis suivre la différentielle dans le changement de variable. Le décalage d’un indice en Q38 vient entièrement du facteur $1/x$.

Pour distinguer les trois situations, retenir les points d’évaluation : en I, les dérivées en **zéro** lisent les coefficients d’une génératrice exponentielle ; en II, les dérivées au bord en **un** somment des coefficients pondérés ; en III, c’est une **symétrie de l’intégrale** qui annule les moments. Les deux exemples de nullité reposent sur des compensations de signe, et non sur un défaut d’existence des moments.
