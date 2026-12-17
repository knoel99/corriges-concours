# Mines-Ponts MPI — Maths 1 2023 · Corrigé guidé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | GPT-6.2 Astra | max · vitesse non renseignée | non renseignée | — |
| Révision | GPT-6.2 Sol | ultra · standard | 15/12/2026 | [voir le diff](https://github.com/knoel99/corriges-concours/commit/17e5f8ad3de492021da7ca37fb1b760a0576960a#diff-5288d96f45f6fbf099b2424ef8f4b92a8d0b3cd647f6559da35964139e5d357e) |

## Présentation du sujet

Comment passer de la décroissance des solutions de $y'=a(y)$ à celle des solutions de $y'=\varphi(y)$, lorsque $a=d\varphi(0)$ ? Remplacer $\varphi(y)$ par $a(y)$ ne suffit pas : l’erreur est petite près de $0$, mais il faut aussi prouver que la trajectoire reste près de $0$. C’est cette difficulté que résout la forme quadratique de la partie C.

- **Partie A, Q1 à Q3.** On apprend à majorer l’effet d’une application linéaire sur tous les vecteurs à la fois. Les outils sont la compacité en dimension finie et l’homogénéité.
- **Partie B, Q4 à Q14.** On calcule l’exponentielle sur les sous-espaces caractéristiques, sans supposer l’endomorphisme diagonalisable. Le point décisif est de distinguer le facteur polynomial du facteur exponentiel.
- **Partie C, Q15 à Q20.** L’intégrale de l’énergie du système linéaire définit un produit scalaire adapté. Sa forme quadratique permet d’abord une estimation de dérivée, puis une estimation de trajectoire.

**Gestion des 3 heures.** Une répartition possible est de consacrer 20 minutes à A, 80 minutes à B, 65 minutes à C et 15 minutes à la relecture. Les Q1 à Q3, Q6 à Q8 et Q17 demandent peu de calcul ; il importe surtout d’y préciser les définitions. Si la décomposition de l’exponentielle bloque, on peut reprendre en C avec l’estimation de Q14 : c’est le seul résultat des deux premières parties nécessaire à la suite.

## Partie A — Étude d’une norme sur $\mathcal L(E)$

La norme sur $E$ est induite par la norme euclidienne ou hermitienne de $\mathbb K^n$. On cherche une constante qui borne le rapport de la longueur de l’image à celle du vecteur de départ.

### Q1
> [!INDICATION]
> Que devient le rapport si l’on multiplie le vecteur de départ par un réel strictement positif ?

> [!INDICATION]
> Après avoir choisi un représentant de norme $1$ dans chaque direction, utiliser un théorème d’existence de maximum.

#### Solution

Supposons $E\ne\{0\}$. Pour $x\ne0$, posons $z=x/\|x\|$. La linéarité de $u$ donne

$$\frac{\|u(x)\|}{\|x\|}=\|u(z)\|.$$

Réciproquement, tout vecteur unitaire $z$ est obtenu par cette normalisation : il suffit de partir de $x=z$. Les deux ensembles de valeurs dont on prend les bornes supérieures sont donc identiques.

Il reste à montrer qu’ils sont non vides et majorés. La sphère unité $S_E$ est non vide ; elle est fermée et bornée dans un espace de dimension finie, donc compacte. L’application $z\mapsto\|u(z)\|$ est continue, puisque toute application linéaire de source de dimension finie est continue. Elle atteint sur $S_E$ un maximum réel. Ainsi,

$$\boxed{\sup_{x\in E\setminus\{0\}}\frac{\|u(x)\|}{\|x\|}=\max_{z\in S_E}\|u(z)\|}$$

**Cas de l’espace nul.** Si $E=\{0\}$, il n’y a pas de vecteur à normaliser. Les suprema ne sont pas définis dans $\mathbb R$ au sens usuel. On pose directement que la norme de l’unique endomorphisme est nulle ; c’est aussi la valeur obtenue en prenant le maximum sur la *boule* unité fermée, réduite à $\{0\}$.

### Q2
> [!INDICATION]
> Pour la séparation, revenir à l’image d’un vecteur quelconque. Pour l’inégalité triangulaire, fixer le vecteur unitaire avant de prendre un supremum.

#### Solution

Si $E=\{0\}$, les trois propriétés d’une norme sont immédiates avec la convention de Q1.

Supposons désormais $E\ne\{0\}$ et notons $N(u)$ la quantité obtenue en Q1. Elle est finie et positive ou nulle. Sa définition donne l’inégalité fondamentale

$$\|u(x)\|\le N(u)\|x\|.$$

Elle vaut également pour $x=0$, puisque les deux membres sont alors nuls.

- **Séparation.** Si $N(u)=0$, l’inégalité précédente impose $u(x)=0$ pour tout $x$. Réciproquement, l’endomorphisme nul a pour norme $0$.
- **Homogénéité.** Pour un scalaire $c$, le facteur $|c|$ dans $\|cu(x)\|$ est indépendant de $x$. Le passage au maximum donne $N(cu)=|c|N(u)$.
- **Inégalité triangulaire.** Pour tout $x$ unitaire, $\|(u+v)(x)\|$ est majoré par $\|u(x)\|+\|v(x)\|$, donc par $N(u)+N(v)$. Ce dernier majorant vaut encore pour le maximum sur $x$.

**$N$ est donc une norme sur $\mathcal L(E)$.**

> [!METHODE]
> $N(u)$ est la plus petite constante positive ou nulle $L$ vérifiant $\|u(x)\|\le L\|x\|$ sur $E$. Si $E\ne\{0\}$, on teste l’inégalité sur la sphère unité pour obtenir $N(u)\le L$. Si $E=\{0\}$, la constante $0$ convient.

### Q3
> [!INDICATION]
> Dans la composée, appliquer l’inégalité fondamentale d’abord au vecteur intermédiaire. Il n’est pas nécessaire de supposer ce vecteur non nul.

#### Solution

Pour tout $x\in E$, la propriété de Q2, appliquée successivement à $u$ et à $v$, donne

$$\begin{aligned}
\|u(v(x))\|&\le N(u)\|v(x)\|\\
&\le N(u)N(v)\|x\|.
\end{aligned}$$

La meilleure constante pour $uv$ est donc au plus $N(u)N(v)$ :

$$\boxed{N(uv)\le N(u)N(v)}$$

Pour les puissances, on part de $k=1$. Si $N(u^k)\le N(u)^k$, la sous-multiplicativité appliquée à $u^k u$ établit la majoration au rang $k+1$. Ainsi,

$$\boxed{N(u^k)\le N(u)^k\qquad(k\ge1)}$$

Au rang $0$, on évalue la norme de l’identité : elle vaut $1$ si $E\ne\{0\}$. Avec la convention scalaire $s^0=1$, la majoration s’étend donc à $k=0$. Si $E=\{0\}$, le membre de gauche est toujours nul.

## Partie B — Étude de la stabilité en 0 du système linéaire

On travaille d’abord sur $\mathbb C$, pour que le polynôme caractéristique soit scindé. Une fois l’exponentielle estimée en norme complexe, on reviendra aux solutions réelles. Les indices $i$, $c$ et $r$ sur les normes d’opérateur désignent respectivement les espaces $E_i$, $\mathbb C^n$ et $\mathbb R^n$.

### Q4
> [!INDICATION]
> Chercher un polynôme annulateur qui se factorise à l’aide des valeurs propres de $a$.

> [!INDICATION]
> Quel théorème sur les noyaux s’applique à un produit de facteurs deux à deux premiers entre eux ?

#### Solution

Soient $\lambda_1,\ldots,\lambda_r$ les racines distinctes du polynôme caractéristique $\chi_a$, et $m_i$ la multiplicité de $\lambda_i$. Puisque $\mathbb C$ est algébriquement clos et que $\deg\chi_a=n\ge1$, il y a au moins une racine et

$$\chi_a(X)=\prod_{i=1}^r(X-\lambda_i)^{m_i}.$$

Le théorème de Cayley-Hamilton assure que le noyau de $\chi_a(a)$ est tout $\mathbb C^n$. Les facteurs associés à deux racines distinctes sont premiers entre eux. Par le lemme de décomposition des noyaux, en notant $E_i=\ker\big((a-\lambda_i I)^{m_i}\big)$, il vient

$$\boxed{\mathbb C^n=\bigoplus_{i=1}^r E_i}$$

> [!METHODE]
> Pour retrouver le lemme dans le cas de deux facteurs $P,Q$, écrire une identité de Bézout $UP+VQ=1$. Si $(PQ)(a)x=0$, elle décompose $x$ en $U(a)P(a)x$, annulé par $Q(a)$, et $V(a)Q(a)x$, annulé par $P(a)$. La même identité donne que les deux noyaux ont une intersection nulle. On itère pour plusieurs facteurs.

### Q5
> [!INDICATION]
> Parmi les trois applications de la composée, laquelle ne change pas la norme ? Laquelle dépend de la géométrie de la somme directe ?

#### Solution

L’injection $q_i:E_i\to\mathbb C^n$ conserve la norme puisque $E_i$ porte la norme induite. En revanche, $p_i$ extrait une composante suivant les autres sous-espaces de la décomposition. Cette application est linéaire par unicité de la décomposition, donc continue en dimension finie. Posons

$$C_i=\max_{\|x\|=1}\|p_i(x)\|.$$

Ce maximum existe par compacité. Il est strictement positif : pour un vecteur unitaire $x$ de l’espace propre associé à $\lambda_i$, on a $x\in E_i$ et $p_i(x)=x$.

Soit maintenant $u\in\mathcal L(E_i)$. Pour un vecteur unitaire $x$ de $\mathbb C^n$,

$$\begin{aligned}
\|q_iup_i(x)\|&=\|u(p_i(x))\|\\
&\le\|u\|_i\,\|p_i(x)\|\\
&\le C_i\|u\|_i.
\end{aligned}$$

Le maximum du premier membre est la norme de l’endomorphisme composé, d’où

$$\boxed{\|q_iup_i\|_c\le C_i\|u\|_i}$$

> [!PIEGE]
> La somme directe des $E_i$ n’est pas nécessairement orthogonale. Extraire une composante peut augmenter la norme ; on ne peut pas imposer $C_i=1$ en général.

### Q6
> [!INDICATION]
> Pour montrer qu’une image appartient à un noyau, lui appliquer l’endomorphisme qui définit ce noyau. Utiliser la commutation des polynômes en $a$ avec $a$.

#### Solution

Posons $D_i=(a-\lambda_i I)^{m_i}$. Pour $x\in E_i$, on a $D_i x=0$. Or $D_i$ commute avec $a$, donc

$$D_i(ax)=a(D_ix)=0.$$

Cela montre que **$a(E_i)\subset E_i$**. En particulier, sur un vecteur de $E_i$, l’opération $p_i$ dans $a_i=p_i a q_i$ ne fait perdre aucune composante après l’action de $a$. L’identité qui traduit cette observation, avec les bons espaces de départ et d’arrivée, est

$$a q_i=q_i a_i.$$

### Q7
> [!INDICATION]
> Partir d’un vecteur de $E_j$ et écrire toutes les composantes de son image par $q_j$. Pour la somme demandée, partir cette fois d’un vecteur de $\mathbb C^n$.

#### Solution

Soit $y\in E_j$. Après injection dans $\mathbb C^n$, la composante de $q_j(y)$ d’indice $j$ est $y$, et toutes les autres sont nulles. En extrayant celle d’indice $i$, on obtient

$$p_iq_j=
\begin{cases}
I_{E_j} & \text{si } i=j,\\
0_{E_j\to E_i} & \text{si } i\ne j.
\end{cases}$$

Soit à présent $x\in\mathbb C^n$. L’opération $q_i p_i$ prend la composante de $x$ dans $E_i$ et la considère comme un vecteur de l’espace total. La somme de ces vecteurs étant exactement $x$, on a

$$\boxed{\sum_{i=1}^r q_ip_i=I_{\mathbb C^n}}$$

> [!PIEGE]
> $p_i q_i$ est l’identité de $E_i$. Dans l’autre ordre, $q_i p_i$ est un projecteur de $\mathbb C^n$ : il ne conserve que la composante d’indice $i$.

### Q8
> [!INDICATION]
> Décomposer le vecteur avant de lui appliquer $a$. La stabilité établie en Q6 permet de calculer son image composante par composante.

#### Solution

Pour $x\in\mathbb C^n$, Q7 permet d’écrire $x=\sum_i q_i p_i(x)$. Par linéarité de $a$, puis par Q6,

$$\begin{aligned}
a(x)&=\sum_{i=1}^r a q_i p_i(x)\\
&=\sum_{i=1}^r q_i a_i p_i(x).
\end{aligned}$$

L’égalité ayant lieu sur tout vecteur, on en déduit

$$\boxed{a=\sum_{i=1}^r q_i a_i p_i}$$

### Q9
> [!INDICATION]
> Avant la série exponentielle, traiter les puissances de $a$. Vérifier à part le terme constant de la série.

> [!INDICATION]
> Former les sommes partielles. Quelle estimation de la partie B assure que les compositions à gauche et à droite respectent le passage à la limite ?

#### Solution

Q7 donne la décomposition pour $k=0$ et Q8 pour $k=1$. Pour passer de $k\ge1$ à $k+1$, on compose à gauche par $a$. Cela transforme $q_i a_i^k$ en $q_i a_i^{k+1}$ puisque $a q_i=q_i a_i$. Par récurrence,

$$a^k=\sum_{i=1}^r q_i a_i^k p_i\qquad(k\ge0).$$

Pour un entier $N\ge0$, on peut alors regrouper les termes de la somme finie :

$$\sum_{k=0}^N\frac{t^k}{k!}a^k
=\sum_{i=1}^r q_i\left(\sum_{k=0}^N\frac{t^k}{k!}a_i^k\right)p_i.$$

À gauche comme dans chaque parenthèse, on a une série absolument convergente en norme d’opérateur : Q3 donne une domination par une série exponentielle scalaire. D’après Q5, une erreur qui tend vers zéro en norme sur $E_i$ tend encore vers zéro en norme sur $\mathbb C^n$ après composition par $q_i$ et $p_i$. Il n’y a qu’un nombre fini d’indices $i$. D’où, à la limite,

$$\boxed{e^{ta}=\sum_{i=1}^r q_i e^{ta_i}p_i\qquad(t\in\mathbb R)}$$

> [!PIEGE]
> On n’a pas distribué une exponentielle sur une somme d’endomorphismes. On a montré que, dans une décomposition en blocs stables, chaque puissance, terme constant compris, se calcule bloc par bloc.

### Q10
> [!INDICATION]
> Sur $E_i$, retrancher la partie scalaire de $a_i$. Que dit alors la définition de $E_i$ sur les puissances du reste ?

> [!INDICATION]
> Vérifier la commutation avant de séparer deux facteurs exponentiels.

#### Solution

Posons $N_i=a_i-\lambda_i I_{E_i}$. Sur $E_i$, cet endomorphisme est la restriction de $a-\lambda_i I$. Sa puissance $m_i$ est donc nulle sur tout $E_i$, précisément parce que $E_i$ est le noyau de $(a-\lambda_i I)^{m_i}$.

La partie scalaire commute avec $N_i$. L’exponentielle de leur somme est donc le produit de leurs exponentielles. La série de $e^{tN_i}$ s’arrête au plus tard au rang $m_i-1$, ce qui donne la formule exacte

$$e^{ta_i}=e^{t\lambda_i}\sum_{k=0}^{m_i-1}\frac{t^k}{k!}N_i^k.$$

On prend ensuite la norme : le scalaire complexe sort en module, la somme est majorée par la somme des normes, et Q3 contrôle chaque puissance. Ainsi,

$$\boxed{\|e^{ta_i}\|_i\le |e^{t\lambda_i}|\sum_{k=0}^{m_i-1}\frac{|t|^k}{k!}\|N_i\|_i^k}$$

Le terme de rang $0$ vaut $1$, y compris si $N_i=0$. Si $N_i$ n’est pas nul, il explique la présence d’un facteur polynomial en plus de l’exponentielle scalaire.

### Q11
> [!INDICATION]
> La majoration par blocs fait apparaître un polynôme par indice. Chercher un polynôme qui les domine tous sur la demi-droite positive en utilisant le signe de leurs coefficients.

#### Solution

Pour chaque $i$, incluons la constante de Q5 dans le polynôme défini par

$$P_i(X)=C_i\sum_{k=0}^{m_i-1}\frac{\|N_i\|_i^k}{k!}X^k.$$

Tous ses coefficients sont réels et positifs ou nuls. Dans l’expression de Q9, appliquons successivement l’inégalité triangulaire, Q5 et la majoration de Q10. Comme $|e^{t\lambda_i}|=e^{t\operatorname{Re}\lambda_i}$ pour $t$ réel, il vient

$$\|e^{ta}\|_c\le\sum_{i=1}^r P_i(|t|)e^{t\operatorname{Re}\lambda_i}.$$

Le polynôme $P=\sum_i P_i$ domine chacun des $P_i$ sur $[0,+\infty[$, puisque les autres termes de la somme y sont positifs ou nuls. On peut donc sortir le même majorant de tous les termes :

$$\boxed{\|e^{ta}\|_c\le P(|t|)\sum_{i=1}^r e^{t\operatorname{Re}\lambda_i}}$$

> [!PIEGE]
> Le maximum point par point de plusieurs polynômes n’est pas en général un polynôme. Par ailleurs, c’est $|t|$ qui intervient dans la majoration des puissances, mais bien $t$, avec son signe, dans le module de l’exponentielle complexe.

### Q12
> [!INDICATION]
> Comparer l’action des puissances de la matrice sur un vecteur réel selon qu’on la considère comme réelle ou complexe. Comparer ensuite les deux sphères sur lesquelles on maximise.

#### Solution

Pour $x\in\mathbb R^n$, les vecteurs $u_A^k(x)$ et $v_A^k(x)$ ont les mêmes coordonnées réelles. En multipliant par les coefficients réels $t^k/k!$ puis en sommant, on obtient $e^{tu_A}x=e^{tv_A}x$. Or un vecteur réel unitaire est aussi un vecteur complexe unitaire. Maximiser sur les seuls vecteurs réels donne donc

$$\boxed{\|e^{tu_A}\|_r\le\|e^{tv_A}\|_c}$$

**Le choix universel $C=1$ suffit.**

> [!METHODE]
> Pour ces normes euclidienne et hermitienne, on a même égalité. En écrivant $z=x+iy$ avec $x,y$ réels, le carré de la norme de $e^{tv_A}z$ est la somme des carrés des normes de $e^{tu_A}x$ et de $e^{tu_A}y$. Elle est donc majorée par $\|e^{tu_A}\|_r^2\|z\|^2$. La séparation des parties réelle et imaginaire servira aussi dans la réciproque de Q13.

### Q13
> [!INDICATION]
> Distinguer les deux sens. Pour aller du spectre aux trajectoires, repérer l’exponentielle qui décroît le moins vite dans la majoration de Q11.

> [!INDICATION]
> Pour remonter des trajectoires au spectre, on voudrait tester un vecteur propre. Comment le faire si ce vecteur n’est pas réel et que l’hypothèse ne concerne que des données initiales réelles ?

#### Solution

La fonction $t\mapsto e^{tu}x_0$ a pour dérivée $u(e^{tu}x_0)$ et pour valeur $x_0$ en $0$. Par unicité pour le système linéaire, c’est $g_{x_0}$.

**Du spectre aux trajectoires.** Posons $s=\max_{\lambda\in\operatorname{Sp}(A)}\operatorname{Re}\lambda$ et supposons $s<0$. Pour $t\ge0$, chaque exponentielle de Q11 est au plus $e^{st}$. En appliquant Q11 à $v_A$ et en revenant à l’espace réel par Q12, on obtient

$$\|e^{tu}\|_r\le rP(t)e^{st}.$$

Pour chaque monôme de $P$, la croissance comparée des puissances et de l’exponentielle assure que son produit par $e^{st}$ tend vers $0$. Ainsi la norme d’opérateur tend vers $0$. Pour chaque $x_0$, l’inégalité $\|g_{x_0}(t)\|\le\|e^{tu}\|_r\|x_0\|$ entraîne la convergence demandée.

**Des trajectoires au spectre.** Supposons que pour tout $x\in\mathbb R^n$, le vecteur $e^{tu}x$ tende vers $0$. Soit $\lambda$ une valeur propre complexe et soit $z=x+iy$ un vecteur propre associé non nul, avec $x,y$ réels. Par linéarité complexe et par la propriété de restriction de Q12,

$$e^{tv_A}z=e^{tu}x+i e^{tu}y.$$

Chaque terme de droite tend vers $0$ par hypothèse. Or, sur le vecteur propre $z$, la série de l’exponentielle donne $e^{tv_A}z=e^{t\lambda}z$. Sa norme vaut $e^{t\operatorname{Re}\lambda}\|z\|$ ; comme $\|z\|>0$, elle ne tend vers $0$ que si $\operatorname{Re}\lambda<0$. Ceci vaut pour chaque valeur propre, donc

$$\boxed{\left(\forall x_0\in\mathbb R^n,\ \|g_{x_0}(t)\|\xrightarrow[t\to+\infty]{}0\right)\ \Longleftrightarrow\ \operatorname{Sp}(A)\subset\mathbb R_-^*+i\mathbb R}$$

> [!PIEGE]
> C’est la convergence de **toutes** les trajectoires qui caractérise le spectre. Une trajectoire particulière peut tendre vers zéro même si le système possède une direction instable ; la trajectoire issue de $0$ en est déjà un exemple.

### Q14
> [!INDICATION]
> Un facteur polynomial de degré positif peut empêcher de conserver le taux exponentiel de Q13. Réserver une partie de la décroissance exponentielle pour absorber ce polynôme.

#### Solution

Notons $\rho=-\max_{\lambda\in\operatorname{Sp}(A)}\operatorname{Re}\lambda$. L’hypothèse assure $\rho>0$. La majoration obtenue en Q13 est le produit de $rP(t)$ par $e^{-\rho t}$. Fixons un taux $\alpha_{\mathrm L}$ strictement compris entre $0$ et $\rho$, par exemple $\rho/2$. On peut écrire

$$rP(t)e^{-\rho t}=\left(rP(t)e^{-(\rho-\alpha_{\mathrm L})t}\right)e^{-\alpha_{\mathrm L}t}.$$

La parenthèse tend vers $0$ à l’infini. Elle est continue, donc bornée aussi sur tout segment ; elle admet ainsi un majorant $C_2>0$ sur toute la demi-droite. On a démontré

$$\boxed{\|e^{tu}\|_r\le C_2e^{-\alpha_{\mathrm L}t}\qquad(t\ge0)}$$

Ce majorant ne dépend pas de la donnée initiale. En appliquant l’opérateur à $x_0$,

$$\boxed{\|g_{x_0}(t)\|\le C_2e^{-\alpha_{\mathrm L}t}\|x_0\|}$$

> [!PIEGE]
> Le choix $\alpha_{\mathrm L}=\rho$ n’est pas toujours possible. Par exemple, pour $A=\begin{pmatrix}-1&1\\0&-1\end{pmatrix}$, le coefficient supérieur droit de $e^{tA}$ est $te^{-t}$. Aucune constante ne le majore par $C_2e^{-t}$ pour tout $t\ge0$.

## Partie C — Démonstration du théorème de Liapounov

On note maintenant $a=d\varphi(0)$. La forme $q$ à construire mesure l’intégrale, sur tous les temps futurs, de la norme au carré d’une solution **linéaire**. Une fois construite, c’est cette même forme que l’on évalue sur une solution **non linéaire**. L’existence sur $\mathbb R_+$ de cette dernière est admise par le sujet.

### Q15
> [!INDICATION]
> Pour l’existence de l’intégrale, combiner une inégalité de produit scalaire avec l’estimation uniforme de Q14.

> [!INDICATION]
> Pour la stricte positivité sur la diagonale, regarder ce qui se passe dans un petit intervalle à partir de $t=0$.

#### Solution

Soient $x,y\in\mathbb R^n$. L’intégrande est continu. Pour $t\ge0$, Cauchy-Schwarz pour le produit scalaire usuel puis Q14 donnent

$$\begin{aligned}
|\langle e^{ta}x,e^{ta}y\rangle|&\le\|e^{ta}x\|\,\|e^{ta}y\|\\
&\le C_2^2e^{-2\alpha_{\mathrm L}t}\|x\|\|y\|.
\end{aligned}$$

Le majorant est intégrable sur $\mathbb R_+$ puisque $\alpha_{\mathrm L}>0$. Ainsi $b(x,y)$ est bien défini par une intégrale absolument convergente. Posons $K=\frac{C_2^2}{2\alpha_{\mathrm L}}$. En intégrant la majoration, on obtient

$$|b(x,y)|\le K\|x\|\|y\|.$$

La symétrie est celle du produit scalaire réel. La linéarité de $e^{ta}$ et celle de l’intégrale assurent la bilinéarité de $b$. Il reste à examiner

$$b(x,x)=\int_0^{+\infty}\|e^{ta}x\|^2\,\mathrm dt.$$

L’intégrande est positif ou nul. Si $x\ne0$, sa valeur en $0$ est $\|x\|^2$ ; par continuité, il reste supérieur à $\|x\|^2/2$ sur un intervalle de longueur strictement positive. D’où $b(x,x)>0$. **La forme $b$ est un produit scalaire réel** et sa forme quadratique $q$ est définie positive.

### Q16
> [!INDICATION]
> Pour obtenir la différentielle, distinguer le terme linéaire et le terme quadratique dans l’accroissement $q(x+h)-q(x)$.

> [!INDICATION]
> Pour calculer la différentielle dans la direction $a(x)$, suivre la trajectoire linéaire issue de $x$. Dans l’intégrale qui définit son énergie, essayer une translation de la variable temps.

#### Solution

La symétrie de $b$ donne le développement exact

$$q(x+h)-q(x)=2b(x,h)+q(h).$$

Le premier terme est linéaire et continu en $h$. Le second est majoré en valeur absolue par $K\|h\|^2$ d’après Q15, donc négligeable devant $\|h\|$. La différentielle vaut ainsi $dq(x)[h]=2b(x,h)$.

Pour calculer sa valeur en $h=a(x)$, posons $F(s)=q(e^{sa}x)$ pour $s\ge0$. Grâce à $e^{ta}e^{sa}=e^{(t+s)a}$, une translation donne

$$\begin{aligned}
F(s)&=\int_0^{+\infty}\|e^{(t+s)a}x\|^2\,\mathrm dt\\
&=\int_s^{+\infty}\|e^{ua}x\|^2\,\mathrm du\\
&=F(0)-\int_0^s\|e^{ua}x\|^2\,\mathrm du.
\end{aligned}$$

L’intégrande étant continu, la dérivée à droite de $F$ en $0$ vaut $-\|x\|^2$. D’autre part, la vitesse de $s\mapsto e^{sa}x$ en $0$ est $a(x)$. La règle de la chaîne identifie cette même dérivée à $dq(x)[a(x)]$. On a donc $dq(x)[a(x)]=2b(x,a(x))$ et

$$\boxed{2b(x,a(x))=-\|x\|^2}$$

> [!METHODE]
> L’interprétation de $q(e^{sa}x)$ comme l’intégrale restante à partir de l’instant $s$ explique le signe moins. Elle évite aussi de dériver une intégrale impropre sous le signe intégral.

### Q17
> [!INDICATION]
> Dans la dérivée de l’énergie, isoler la contribution de la vitesse linéaire. Veiller à évaluer le reste au même instant que la trajectoire.

#### Solution

Notons $f=f_{x_0}$. Introduisons le reste ponctuel $R(x)=\varphi(x)-a(x)$ : la fonction du temps notée $\varepsilon(f)$ dans le sujet est $t\mapsto R(f(t))$.

L’équation différentielle est exacte sous la forme $f'(t)=a(f(t))+R(f(t))$. Par dérivation de la composée et par Q16,

$$\begin{aligned}
(q\circ f)'(t)&=dq(f(t))[f'(t)]\\
&=2b(f(t),a(f(t)))+2b(f(t),R(f(t))).
\end{aligned}$$

Le premier terme est connu pour tout vecteur, donc en particulier pour $f(t)$. Il reste

$$\boxed{(q\circ f)'(t)=-\|f(t)\|^2+2b(f(t),\varepsilon(f)(t))}$$

À ce stade il s’agit d’une égalité, pas d’une approximation. La petitesse du reste n’interviendra qu’à la question suivante.

### Q18
> [!INDICATION]
> Sur la sphère unité euclidienne, quelles bornes la forme quadratique $q$ admet-elle ? Utiliser ensuite son homogénéité.

> [!INDICATION]
> Traduire la différentiabilité de $\varphi$ en $0$ en une estimation de $R(x)$. Comparer alors le terme d’erreur de Q17 à la quantité dissipée, en gardant une fraction de cette dissipation.

#### Solution

**Comparer les deux mesures de taille.** La fonction $q$ est continue et strictement positive sur la sphère unité, qui est compacte. Son minimum $m$ y est donc strictement positif et son maximum $M$ est fini. Par homogénéité de degré deux, pour tout $x$,

$$m\|x\|^2\le q(x)\le M\|x\|^2.$$

L’inégalité de Cauchy-Schwarz dans le produit scalaire $b$ donne $|b(x,y)|\le\sqrt{q(x)q(y)}$. Avec la borne supérieure précédente, il vient

$$|b(x,y)|\le M\|x\|\|y\|.$$

**Absorber le reste.** Comme $\varphi(0)=0$ et $a=d\varphi(0)$, on a $\|R(x)\|/\|x\|\to0$ en $0$ pour $x\ne0$. On peut donc choisir $\delta>0$ tel que, sur la boule fermée de rayon $\delta$,

$$\|R(x)\|\le\frac{1}{4M}\|x\|.$$

La relation vaut aussi à l’origine puisque $R(0)=0$. Dans cette boule, $2|b(x,R(x))|$ ne dépasse pas $\|x\|^2/2$.

**Passer à un sous-niveau de $q$.** Posons $\alpha=m\delta^2$. Dès que $q(x)\le\alpha$, la minoration par $m\|x\|^2$ assure $\|x\|\le\delta$. On a alors

$$\begin{aligned}
-\|x\|^2+2b(x,R(x))&\le-\tfrac12\|x\|^2\\
&\le-\frac{1}{2M}q(x).
\end{aligned}$$

En prenant $\beta=1/(2M)$ et $x=f_{x_0}(t)$, on obtient bien

$$\boxed{q(f_{x_0}(t))\le\alpha\ \Longrightarrow\ (q\circ f_{x_0})'(t)\le-\beta q(f_{x_0}(t))}$$

> [!PIEGE]
> Les deux bornes sur $q$ jouent des rôles différents. La borne **inférieure** fait entrer le sous-niveau dans la petite boule. Pour conclure sur la dérivée, c’est la borne **supérieure** qui donne une majoration de $-\|x\|^2$ par un multiple négatif de $q(x)$.

### Q19
> [!INDICATION]
> L’inégalité différentielle n’est encore que conditionnelle. Imaginer le premier instant où la trajectoire pourrait atteindre le bord du sous-niveau.

> [!INDICATION]
> Sur l’intervalle précédant cet instant, utiliser un facteur intégrant, sans diviser par l’énergie.

#### Solution

Posons $w(t)=q(f_{x_0}(t))$. C’est une fonction de classe $C^1$ et l’on suppose $w(0)<\alpha$. Si l’ensemble des instants où $w(t)\ge\alpha$ était non vide, il aurait un premier élément $T$ par continuité de $w$. On aurait $T>0$, puis $w(T)=\alpha$ par le théorème des valeurs intermédiaires.

Sur $[0,T]$, on sait que $w(t)\le\alpha$. On est donc autorisé à appliquer Q18 sur cet intervalle. L’inégalité $w'+\beta w\le0$ s’écrit

$$\frac{\mathrm d}{\mathrm dt}\big(e^{\beta t}w(t)\big)\le0.$$

En particulier, $w(T)\le e^{-\beta T}w(0)<\alpha$, ce qui contredit la définition de $T$. Ainsi le sous-niveau strict est invariant : $w(t)<\alpha$ pour tout $t\ge0$.

On peut maintenant appliquer la même inégalité différentielle sur un segment $[0,t]$ quelconque. La décroissance de la fonction pondérée donne

$$\boxed{q(f_{x_0}(t))\le e^{-\beta t}q(x_0)\qquad(t\ge0)}$$

> [!METHODE]
> Le premier temps d’atteinte sert à transformer une estimation locale en une estimation pour tous les temps. Intégrer directement sur $\mathbb R_+$ avant cet argument supposerait déjà que la trajectoire reste dans la région où l’estimation est valable.

### Q20
> [!INDICATION]
> Inscrire une boule euclidienne dans le sous-niveau initial autorisé. Après application de Q19, se rappeler que l’énergie est comparable à une norme **au carré**.

#### Solution

L’hypothèse de Q19 est exprimée à l’aide de $q$, tandis que le théorème vise une condition sur $\|x_0\|$. Comme $q(x_0)\le M\|x_0\|^2$, le rayon

$$\widetilde\alpha=\sqrt{\frac{\alpha}{M}}$$

convient : pour $\|x_0\|<\widetilde\alpha$, on a bien $q(x_0)<\alpha$. Pour une telle donnée initiale et tout $t\ge0$, comparons l’énergie à la norme aux deux extrémités de l’estimation de Q19 :

$$\begin{aligned}
\|f_{x_0}(t)\|^2&\le\frac{1}{m}q(f_{x_0}(t))\\
&\le\frac{1}{m}e^{-\beta t}q(x_0)\\
&\le\frac{M}{m}e^{-\beta t}\|x_0\|^2.
\end{aligned}$$

En prenant la racine carrée, avec $C=\sqrt{M/m}$, on conclut que

$$\boxed{\|f_{x_0}(t)\|\le C e^{-(\beta/2)t}\|x_0\|\qquad(t\ge0)}$$

Le taux pour la norme est donc $\beta/2$, tandis que celui de Q19 pour l’énergie est $\beta$. Le rayon, le facteur $C$ et le taux sont indépendants de la trajectoire choisie.

**Complément sur l’unicité.** L’existence sur $\mathbb R_+$ étant admise, on peut vérifier l’unicité sans nouvelle hypothèse. Sur un segment de temps $[0,T]$, deux solutions $f,g$ issues du même point restent dans une même boule fermée. Sur cette boule convexe, $\varphi$ est lipschitzienne avec une constante $L$, car sa différentielle y est bornée. La fonction $D(t)=\|f(t)-g(t)\|^2$ vérifie, par Cauchy-Schwarz, $D'(t)\le2L D(t)$. Ainsi $e^{-2Lt}D(t)$ est décroissante, positive ou nulle, et nulle initialement. Elle est identiquement nulle. Comme $T$ est quelconque, les solutions coïncident.

## Bilan

- **Pour une exponentielle d’endomorphisme**, décomposer en sous-espaces caractéristiques plutôt que supposer une diagonalisation. La partie nilpotente produit un polynôme ; une fraction de la marge spectrale suffit pour l’absorber.
- **Pour construire une énergie**, intégrer la norme au carré de la trajectoire linéaire future. Sa variation dans la direction $a(x)$ vaut exactement $-\|x\|^2$, quantité qui domine l’erreur non linéaire au voisinage de $0$.
- **Pour exploiter une inégalité différentielle locale**, établir d’abord l’invariance d’un sous-niveau, puis intégrer. Le retour de l’énergie à la norme explique le facteur $1/2$ dans l’exposant final.

La conclusion contient à la fois la stabilité et l’attraction. Pour rester dans une boule de rayon $\eta>0$ à tout instant, il suffit de partir à une distance strictement inférieure à $\min(\widetilde\alpha,\eta/C)$ de l’origine. L’exponentielle assure de plus que cette distance tend vers zéro.
