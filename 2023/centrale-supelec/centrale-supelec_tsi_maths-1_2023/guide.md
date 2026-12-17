# Centrale-Supélec TSI — Maths 1 2023 · Corrigé guidé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | GPT-6.2 Astra | max · vitesse non renseignée | non renseignée | — |
| Révision | GPT-6.2 Sol | ultra · standard | 15/12/2026 | [voir le diff](https://github.com/knoel99/corriges-concours/commit/2e185e6776f2f4a78c50663af9ecf0a703640d2a#diff-82ee7850d595e051a4b9bf982af9a13e8516f117a06e4425d9ccc3aa03bd376c) |

## Présentation du sujet

Cette épreuve de 4 heures, calculatrice autorisée, comprend 46 questions. Son fil directeur est le suivant : une intégrale peut transformer une équation différentielle en équation algébrique, mais à quelle condition la résolution de la seconde permet-elle de retrouver la fonction de départ ?

- **I et II — Construire la transformation.** On contrôle la convergence des intégrales sur $\mathbb R_+$, puis on calcule quelques transformées. Garder à portée de main les résultats sur les monômes, les sinus amortis et les dérivées : ils resserviront dans les deux applications.
- **III — Approcher par des polynômes.** Cette partie est indépendante des calculs de Laplace. La loi binomiale fournit à la fois les coefficients d’une moyenne pondérée et une mesure de la dispersion autour du point où l’on veut approcher la fonction.
- **IV.A — Prouver l’injectivité.** C’est l’enchaînement le plus délicat. Il faut passer d’une intégrale sur une demi-droite à une famille d’intégrales sur un segment, puis choisir la bonne fonction à approcher. Les fonctions de départ sont à valeurs **complexes**.
- **IV.B et IV.C — Résoudre deux problèmes de Cauchy.** Dans chaque cas, la résolution classique permet de contrôler la résolution par transformation de Laplace, notamment les signes et les conditions initiales.

**Gestion du temps possible :** 50 minutes pour I–II, 55 pour III, 50 pour IV.A, 70 pour les deux applications et 15 de relecture. Les questions sur le binôme et la variance (Q14–Q20), la solution particulière (Q35) et la diagonalisation (Q41–Q42) restent abordables même si une preuve d’analyse a résisté.

## Partie I — Question préliminaire

Une intégrale généralisée est définie par une limite. La bonne identité est donc d’abord une identité sur un segment ; la question est de savoir quels termes ont une limite lorsque ce segment s’agrandit.

### Q1
> [!INDICATION]
> Faire une intégration par parties sur $[0,R]$ sans passer immédiatement à la limite.

> [!INDICATION]
> Regrouper les deux intégrales tronquées dans le même membre. Que sait-on de leur somme ?

#### Solution

En intégrant $(uv)'=u'v+uv'$ entre $0$ et $R$, on obtient
$$
\int_0^R u'(t)v(t)\,dt+\int_0^R u(t)v'(t)\,dt=u(R)v(R)-u(0)v(0).
$$
Cette formule vaut aussi pour des fonctions complexes, l’intégration se faisant sur les parties réelle et imaginaire. Par hypothèse, le membre de droite tend vers une limite finie. Si la première intégrale tronquée tend vers une limite finie, la seconde aussi, comme différence de deux termes convergents. Le raisonnement est symétrique si l’on part de la seconde.

Cela prouve que les intégrales généralisées sont de même nature. Dans le cas convergent, il reste à isoler le premier terme :
$$
\boxed{\int_0^\infty u'(t)v(t)\,dt=[uv]_0^\infty-\int_0^\infty u(t)v'(t)\,dt},
$$
avec $[uv]_0^\infty=\lim_{R\to\infty}u(R)v(R)-u(0)v(0)$.

> [!PIEGE]
> La limite du produit ne garantit pas à elle seule la convergence des intégrales. Par exemple, pour $u(t)=e^{it}$ et $v(t)=e^{-it}$, le produit est constant mais $u'v=i$ n’a pas d’intégrale convergente sur la demi-droite.

## Partie II — Transformée de Laplace, généralités

Le paramètre $p$ est **réel et strictement positif**. Pour un calcul donné, on le fixe ; pour établir une appartenance à $E$, la preuve doit fonctionner pour chaque $p>0$.

### II.A — Définition et linéarité

### Q2
> [!INDICATION]
> Comparer le module de l’intégrande à la fonction qui intervient dans la définition de $E$.

#### Solution

Le poids $e^{-pt}$ est réel positif, donc $|f(t)e^{-pt}|=|f(t)|e^{-pt}$. L’intégrabilité du membre de droite fait partie de l’hypothèse $f\in E$. L’intégrale complexe est ainsi absolument convergente, donc convergente. On peut définir, pour chaque $p>0$,
$$
F(p)=\int_0^\infty f(t)e^{-pt}\,dt.
$$
La fonction $F$ ainsi obtenue est $\mathcal L(f)$.

### Q3
> [!INDICATION]
> Pour établir une égalité entre deux fonctions du paramètre, comparer leurs valeurs en un $p$ arbitraire.

#### Solution

Soient $f,g\in E$ et $\lambda,\mu\in\mathbb C$. La combinaison $\lambda f+\mu g$ appartient à $E$ par la structure d’espace vectoriel admise. Fixons $p>0$. Les intégrales existent par Q2, ce qui autorise le calcul
$$
\begin{aligned}
\mathcal L(\lambda f+\mu g)(p)
&=\int_0^\infty\big(\lambda f(t)+\mu g(t)\big)e^{-pt}\,dt\\
&=\lambda\mathcal L(f)(p)+\mu\mathcal L(g)(p).
\end{aligned}
$$
Cette égalité ponctuelle vaut sur tout $\mathbb R_+^*$. **C’est la linéarité de $\mathcal L$ sur $\mathbb C$.**

### II.B — Quelques exemples

**II.B.1) Monômes**

### Q4
> [!INDICATION]
> Garder une partie de la décroissance exponentielle pour obtenir un majorant dont l’intégrale est connue.

#### Solution

Le monôme $t\mapsto t^n$ est continu, et positif ou nul sur la demi-droite. Fixons $p>0$. Dans le produit $t^ne^{-pt}$, séparons deux facteurs :
$$
t^ne^{-pt}=(t^ne^{-pt/2})e^{-pt/2}.
$$
Par croissances comparées, le premier facteur tend vers $0$. Il est donc inférieur à $1$ pour $t$ assez grand. L’intégrande est alors majoré par $e^{-pt/2}$, d’intégrale finie sur $\mathbb R_+$.

Sur le segment restant il est continu. Ceci vaut pour chaque $p>0$, donc **$f_n\in E$ pour tout $n\in\mathbb N$**.

> [!PIEGE]
> La seule limite $t^ne^{-pt}\to0$ ne serait pas un critère d’intégrabilité. C’est la comparaison avec une fonction intégrable qui conclut.

### Q5
> [!INDICATION]
> Le monôme de degré zéro est la fonction constante égale à $1$. Intégrer le poids sur un segment.

#### Solution

Pour $p>0$ et $R>0$, on a
$$
\int_0^R e^{-pt}\,dt=\frac{1-e^{-pR}}{p}.
$$
Le terme $e^{-pR}$ tend vers $0$. Par conséquent
$$
\boxed{F_0(p)=\frac1p}.
$$

### Q6
> [!INDICATION]
> Dans l’intégration par parties, choisir le facteur à dériver de manière à faire baisser le degré.

#### Solution

Une primitive de $e^{-pt}$ est $-e^{-pt}/p$.

Pour $n\ge1$, son produit avec $t^n$ est nul en $0$ et tend vers zéro à l’infini par croissances comparées. Les conditions pour utiliser Q1 sont réunies. On trouve
$$
\begin{aligned}
F_n(p)&=\left[-\frac{t^ne^{-pt}}p\right]_0^\infty+\frac1p\int_0^\infty nt^{n-1}e^{-pt}\,dt\\
&=\frac np F_{n-1}(p).
\end{aligned}
$$
Le signe positif provient des deux signes moins, celui de la primitive et celui de l’intégration par parties. Le cas $n=0$ a été traité séparément : son terme de bord en $0$ n’est pas nul.

### Q7
> [!INDICATION]
> Fixer le paramètre, initialiser au rang zéro et appliquer Q6 au rang suivant.

#### Solution

Pour $p>0$ fixé, Q5 fournit l’initialisation $F_0(p)=0!/p$. Supposons la formule du sujet vraie au rang $n$. Au rang suivant,
$$
\begin{aligned}
F_{n+1}(p)&=\frac{n+1}{p}F_n(p)\\
&=\frac{n+1}{p}\frac{n!}{p^{n+1}}\\
&=\frac{(n+1)!}{p^{n+2}}.
\end{aligned}
$$
L’hérédité est démontrée. Le paramètre fixé étant arbitraire, on a bien
$$
\boxed{F_n(p)=\frac{n!}{p^{n+1}}}
$$
pour tout $n\ge0$ et tout $p>0$.

### II.B.2) Exponentielles complexes et fonctions trigonométriques

### Q8
> [!INDICATION]
> Regrouper les exponentielles avant d’intégrer. Quelle partie de l’exposant contrôle le module ?

#### Solution

Après multiplication par le poids, l’intégrande est $e^{-(p+a-ib)t}$. Posons $z=p+a-ib$. Sa partie réelle $p+a$ est strictement positive, même lorsque $a=0$. Ainsi
$$
|e^{-zt}|=e^{-(p+a)t}.
$$
Le membre de droite est intégrable ; la continuité de $f_{a,b}$ et le caractère arbitraire de $p>0$ assurent $f_{a,b}\in E$.

Le nombre $z$ est non nul et $e^{-zR}$ tend vers $0$ en module. L’intégrale de $e^{-zt}$ sur $[0,R]$ vaut $(1-e^{-zR})/z$. À la limite,
$$
\boxed{F_{a,b}(p)=\frac1{p+a-ib}}.
$$

### Q9
> [!INDICATION]
> Relier les deux fonctions réelles à l’exponentielle de Q8, puis mettre sa transformée sous forme algébrique.

#### Solution

Par la formule d’Euler, $g_{a,b}=\Re f_{a,b}$ et $h_{a,b}=\Im f_{a,b}$. Elles sont continues et chacune est majorée en valeur absolue par $|f_{a,b}|$. La comparaison avec l’intégrale de Q8 prouve leur appartenance à $E$.

Comme le poids est réel, prendre la partie réelle ou imaginaire commute avec l’intégration pondérée. Or
$$
F_{a,b}(p)=\frac{p+a+ib}{(p+a)^2+b^2}.
$$
On lit donc les deux résultats :
$$
\boxed{G_{a,b}(p)=\frac{p+a}{(p+a)^2+b^2}}
$$
et
$$
\boxed{H_{a,b}(p)=\frac{b}{(p+a)^2+b^2}}.
$$

> [!METHODE]
> Un contrôle de signe consiste à changer $b$ en $-b$. Le cosinus ne change pas, le sinus change de signe : les deux fractions doivent avoir les mêmes parités en $b$.

### II.B.3) Fonctions bornées et contre-exemple

### Q10
> [!INDICATION]
> Utiliser une borne du module de $f$ qui ne dépende pas de $t$.

#### Solution

Il existe $M\ge0$ tel que $|f(t)|\le M$ sur $\mathbb R_+$. Pour chaque $p>0$, l’intégrande positif $|f(t)|e^{-pt}$ est majoré par $Me^{-pt}$.

L’intégrale du majorant vaut $M/p$ d’après Q5. Par comparaison, et puisque $f$ est continue, **$f$ appartient à $E$**.

### Q11
> [!INDICATION]
> Pour réfuter une condition exigée pour tout $p>0$, chercher une fonction qui neutralise le poids pour une valeur de $p$.

#### Solution

Prenons $f(t)=e^t$, continue sur la demi-droite. Au paramètre $p=1$, on a $|f(t)|e^{-pt}=1$. L’intégrale de cette constante sur $\mathbb R_+$ diverge. Ainsi **$t\mapsto e^t$ n’est pas dans $E$**.

Pour cet exemple, les paramètres $p>1$ donneraient pourtant des intégrales convergentes. En revanche, la non-bornitude seule ne permettrait pas de répondre : Q4 fournit des fonctions non bornées qui sont dans $E$.

### II.C — Transformées de Laplace d’une dérivée et d’une dérivée seconde

### Q12
> [!INDICATION]
> Transférer la dérivation de $f$ sur le poids exponentiel et distinguer les deux extrémités dans le terme de bord.

#### Solution

Par hypothèse, les transformées de $f$ et de $f'$ existent. Avec $u=f$ et $v(t)=e^{-pt}$, Q1 s’applique puisque le produit tend vers $0$ à l’infini. On obtient
$$
\mathcal L(f')(p)=[f(t)e^{-pt}]_0^\infty-\int_0^\infty f(t)(-p)e^{-pt}\,dt.
$$
Au bord inférieur, le poids vaut $1$ et la valeur doit être **soustraite**. Il vient
$$
\boxed{\mathcal L(f')(p)=p\mathcal L(f)(p)-f(0)}.
$$

### Q13
> [!INDICATION]
> Quelle fonction faut-il substituer à $f$ dans Q12 ? Vérifier que les hypothèses supplémentaires le permettent.

#### Solution

La fonction $f'$ est de classe $\mathcal C^1$, sa dérivée $f''$ appartient à $E$ et $f'(t)e^{-pt}$ tend vers $0$.

Avec l’appartenance de $f'$ à $E$ déjà supposée, on peut appliquer la formule précédente.
$$
\begin{aligned}
\mathcal L(f'')(p)&=p\mathcal L(f')(p)-f'(0)\\
&=p\big(p\mathcal L(f)(p)-f(0)\big)-f'(0).
\end{aligned}
$$
Ainsi
$$
\boxed{\mathcal L(f'')(p)=p^2\mathcal L(f)(p)-pf(0)-f'(0)}.
$$

> [!METHODE]
> Pour retrouver les termes initiaux, mieux vaut itérer la formule du premier ordre que mémoriser les signes séparément. Il s’agit de transformer une dérivée en $t$, non de dériver par rapport à $p$.

## Partie III — Approximation de fonctions de classe $\mathcal C^1$ sur un segment par des fonctions polynomiales

Les polynômes de Bernstein vont servir de poids. L’idée est de remplacer la valeur de $\varphi$ en $t$ par une moyenne de ses valeurs aux points $k/n$. La variable binomiale permet d’estimer l’erreur de cette moyenne sans développer les polynômes.

### III.A — Une famille des fonctions polynomiales

### Q14
> [!INDICATION]
> Examiner le terme de plus haut degré du produit, y compris lorsque l’un des facteurs est constant.

#### Solution

Le polynôme considéré est
$$
B_{nk}(T)=\binom nk T^k(1-T)^{n-k}.
$$
Les degrés des deux facteurs non nuls du produit sont $k$ et $n-k$. Le coefficient du terme de degré $n$ est $\binom nk(-1)^{n-k}$, non nul pour $0\le k\le n$. Il n’y a donc pas de perte de degré :
$$
\boxed{\deg B_{nk}=n}.
$$
Lorsque $n=k=0$, c’est bien la constante non nulle $1$, de degré zéro.

### Q15
> [!INDICATION]
> Reconnaître une somme binomiale et identifier les deux termes qui jouent le rôle des variables du binôme.

#### Solution

Dans la formule du binôme de Newton, prenons $t$ et $1-t$. On obtient
$$
\sum_{k=0}^n\binom nk t^k(1-t)^{n-k}=(t+(1-t))^n.
$$
La somme entre parenthèses vaut $1$, donc
$$
\boxed{\sum_{k=0}^n B_{nk}(t)=1}.
$$
Sur $[0,1]$, tous ces poids sont de plus positifs ou nuls : on pourra les interpréter comme des probabilités.

### III.B — Deux résultats généraux

### Q16
> [!INDICATION]
> Repartir de la somme qui définit l’espérance d’une variable finie. Pour la comparaison, se ramener à une seule variable positive.

#### Solution

Si $Z$ est finie, son espérance est la somme, sur ses valeurs possibles $z$, des termes $z\,\mathbb P(Z=z)$. Lorsque $z\ge0$, chacun de ces termes est positif ou nul. On a donc $\mathbb E(Z)\ge0$.

Si $X\le Y$, la variable finie $Z=Y-X$ vérifie cette hypothèse. On obtient par linéarité
$$
\mathbb E(Y)-\mathbb E(X)=\mathbb E(Y-X)\ge0.
$$
Ainsi
$$
\boxed{\mathbb E(X)\le\mathbb E(Y)}.
$$
Aucune hypothèse d’indépendance n’est nécessaire.

### Q17
> [!INDICATION]
> Écrire la variance comme un moment de la variable centrée. Dans le développement, sa moyenne de départ est un nombre, pas une variable aléatoire.

#### Solution

Notons $m=\mathbb E(X)$. Par définition, la variance de $X$ est la moyenne du carré de son écart à $m$ :
$$
\mathbb V(X)=\mathbb E\big((X-m)^2\big).
$$
Par développement puis linéarité de l’espérance,
$$
\begin{aligned}
\mathbb V(X)&=\mathbb E(X^2)-2m\mathbb E(X)+m^2\\
&=\mathbb E(X^2)-m^2.
\end{aligned}
$$
On retrouve l’expression
$$
\boxed{\mathbb V(X)=\mathbb E(X^2)-(\mathbb E(X))^2}.
$$

### Q18
> [!INDICATION]
> Combiner le signe de la variance avec la seconde expression de Q17.

#### Solution

La variable $(X-\mathbb E(X))^2$ est positive ou nulle puisque $X$ est réelle. Son espérance est donc positive ou nulle par Q16. En utilisant Q17, cela donne
$$
(\mathbb E(X))^2\le\mathbb E(X^2).
$$
La racine carrée est croissante sur $\mathbb R_+$. La racine du carré du membre de gauche fait apparaître une valeur absolue :
$$
\boxed{|\mathbb E(X)|\le\sqrt{\mathbb E(X^2)}}.
$$

### III.C — Approximation à l’aide de la loi binomiale

### Q19
> [!INDICATION]
> Pour retrouver les formules de la loi binomiale, la représenter par une somme d’indicatrices de succès indépendants.

#### Solution

$S_n$ a la même loi que la somme de $n$ variables de Bernoulli indépendantes de paramètre $t$. Chacune a pour espérance $t$ et pour variance $t(1-t)$. Les espérances s’ajoutent par linéarité ; les variances s’ajoutent ici grâce à l’indépendance. On obtient
$$
\boxed{\mathbb E(S_n)=nt}
$$
et
$$
\boxed{\mathbb V(S_n)=nt(1-t)}.
$$

### Q20
> [!INDICATION]
> Centrer la proportion $S_n/n$. Quel est le lien entre moment d’ordre deux et variance pour une variable centrée ?

#### Solution

Posons $D_n=S_n/n-t$. Sa moyenne vaut
$$
\begin{aligned}
\mathbb E(D_n)&=\frac{\mathbb E(S_n)}n-t\\
&=0.
\end{aligned}
$$
Le moment d’ordre deux cherché est donc $\mathbb V(D_n)$ d’après Q17. Une translation ne change pas la variance ; une multiplication par $1/n$ la multiplie par $1/n^2$. Avec Q19, cela donne
$$
\begin{aligned}
\mathbb E(D_n^2)&=\frac{\mathbb V(S_n)}{n^2}\\
&=\frac{t(1-t)}{n}.
\end{aligned}
$$
En particulier, le résultat reste valable pour $t=0$ et $t=1$, cas où la proportion n’a aucune dispersion.

### Q21
> [!INDICATION]
> Utiliser d’abord la continuité de la dérivée sur le segment, puis un théorème reliant une différence de valeurs à la dérivée entre les deux points.

#### Solution

Puisque $\varphi$ est de classe $\mathcal C^1$, $|\varphi'|$ est continue sur le segment $[0,1]$. Le **théorème des bornes atteintes** permet de poser
$$
M_\varphi=\max_{x\in[0,1]}|\varphi'(x)|.
$$
Pour $0\le a<b\le1$, la fonction réelle $\varphi$ est continue sur $[a,b]$ et dérivable sur $(a,b)$. Le **théorème des accroissements finis** donne un $c\in(a,b)$ tel que
$$
\varphi(b)-\varphi(a)=\varphi'(c)(b-a).
$$
On prend la valeur absolue et on majore $|\varphi'(c)|$ par $M_\varphi$. Si $b<a$, on échange les deux points ; si $a=b$, les deux membres sont nuls. Dans tous les cas,
$$
\boxed{|\varphi(b)-\varphi(a)|\le M_\varphi|b-a|}.
$$

### Q22
> [!INDICATION]
> Q18 permet de contrôler une moyenne par un moment d’ordre deux. Reste à majorer le carré de l’écart entre les deux valeurs de $\varphi$.

> [!INDICATION]
> Utiliser Q21 pour chaque valeur possible de $S_n/n$, avant de prendre l’espérance.

#### Solution

Les deux arguments $S_n/n$ et $t$ se trouvent dans $[0,1]$. Appliquée à chacun des résultats de l’expérience aléatoire, Q21 donne
$$
|X_n|\le M_\varphi|D_n|.
$$
Les deux membres étant positifs ou nuls, on peut élever au carré. Q16 permet ensuite de prendre l’espérance dans cette inégalité. En partant de Q18, la chaîne complète est
$$
\begin{aligned}
|\mathbb E(X_n)|&\le\sqrt{\mathbb E(X_n^2)}\\
&\le M_\varphi\sqrt{\mathbb E(D_n^2)}\\
&=M_\varphi\sqrt{\frac{t(1-t)}{n}}.
\end{aligned}
$$
La dernière étape est exactement le calcul de Q20.

> [!PIEGE]
> Même si $S_n/n$ a pour moyenne $t$, la moyenne de $\varphi(S_n/n)$ n’est pas en général $\varphi(t)$. C’est justement cet écart que l’on estime.

### Q23
> [!INDICATION]
> Exprimer l’espérance d’une fonction de $S_n$ en sommant sur les valeurs de $S_n$, sans chercher la loi de l’image par $\varphi$.

#### Solution

Le **théorème de transfert**, pour une variable finie, exprime l’espérance d’une fonction de cette variable à partir de sa loi. Ici $\mathbb P(S_n=k)=B_{nk}(t)$. En appliquant le théorème à $k\mapsto\varphi(k/n)$,
$$
\mathbb E\big(\varphi(S_n/n)\big)=\sum_{k=0}^n\varphi(k/n)B_{nk}(t).
$$
Pour obtenir $\mathbb E(X_n)$, il faut retrancher la constante $\varphi(t)$. La valeur absolue ne dépend pas du sens de la soustraction, si bien que Q22 donne
$$
\boxed{\left|\varphi(t)-\sum_{k=0}^n\varphi(k/n)B_{nk}(t)\right|\le M_\varphi\sqrt{\frac{t(1-t)}n}}.
$$

### Q24
> [!INDICATION]
> Justifier l’existence du maximum indépendamment de son calcul, puis écrire le trinôme sous forme canonique.

#### Solution

Le polynôme $w$ est continu sur le segment $[0,1]$, donc le théorème des bornes atteintes garantit l’existence d’un maximum. Pour le déterminer, écrivons
$$
w(t)=\frac14-\left(t-\frac12\right)^2.
$$
La quantité retranchée est positive ou nulle et s’annule pour $t=1/2$, qui appartient au segment. Ainsi **le maximum est $1/4$, atteint en $1/2$**.

### Q25
> [!INDICATION]
> Dans Q23, distinguer les coefficients qui dépendent seulement de $n,k$ et les facteurs qui dépendent de la variable. Puis rendre le majorant indépendant de cette variable.

#### Solution

Pour chaque entier $n\ge1$, prenons
$$
P_n(T)=\sum_{k=0}^n\varphi(k/n)B_{nk}(T).
$$
Les valeurs $\varphi(k/n)$ sont des scalaires : $P_n$ est bien un polynôme de degré au plus $n$. Par Q23, l’erreur au point $t$ est majorée par un multiple de $\sqrt{t(1-t)/n}$. Q24 fournit alors une borne valable **simultanément** en tous les points du segment :
$$
\|\varphi-P_n\|_\infty\le\frac{M_\varphi}{2\sqrt n}.
$$
Ici la norme uniforme est le supremum de la valeur absolue sur $[0,1]$. Le membre de droite tend vers zéro : c’est la convergence demandée.

> [!METHODE]
> Pour passer du ponctuel à l’uniforme, chercher une borne de l’erreur qui ne dépende plus du point. Pour une fonction seulement continue, l’énoncé admet l’existence d’une approximation uniforme ; il ne lui attribue pas l’estimation obtenue avec $\max|\varphi'|$.

## Partie IV — Injectivité de la transformation de Laplace et applications

### IV.A — Injectivité de la transformation de Laplace

On part d’une fonction $f\in E$ dont la transformée est nulle pour tout $p>0$. La primitive pondérée $g$ permet de travailler avec une fonction bornée et admettant une limite à l’infini ; le changement de variable logarithmique transportera cette limite sur une extrémité du segment $[0,1]$.

### Q26
> [!INDICATION]
> Quel théorème relie l’intégrale à borne supérieure variable et l’intégrande continu ?

#### Solution

La fonction $s\mapsto f(s)e^{-s}$ est continue comme produit de fonctions continues. Le théorème fondamental de l’analyse, appliqué aux parties réelle et imaginaire si nécessaire, assure que
$$
g(t)=\int_0^t f(s)e^{-s}\,ds
$$
est sa primitive nulle en $0$. Ainsi $g$ est de classe $\mathcal C^1$ sur $\mathbb R_+$, avec une dérivée à droite en $0$, et
$$
\boxed{g'(t)=f(t)e^{-t}}.
$$

### Q27
> [!INDICATION]
> Faire entrer le module dans l’intégrale à l’aide d’une inégalité, puis agrandir le domaine d’intégration.

#### Solution

L’inégalité triangulaire et la positivité de l’intégrande majorant donnent
$$
\begin{aligned}
|g(t)|&\le\int_0^t |f(s)|e^{-s}\,ds\\
&\le\int_0^\infty |f(s)|e^{-s}\,ds.
\end{aligned}
$$
La dernière intégrale est finie : c’est celle de la définition de $E$ au paramètre $1$. Elle ne dépend pas de $t$ ; **$g$ est donc bornée**, sans qu’il ait fallu supposer $f$ bornée.

### Q28
> [!INDICATION]
> Traiter l’existence à l’aide de Q10. Pour le calcul, essayer la formule de Laplace de la dérivée en vérifiant ses hypothèses pour $g$.

#### Solution

D’après Q26 et Q27, $g$ est continue et bornée. Q10 assure $g\in E$, donc l’existence de $\mathcal L(g)(p)$ pour tout $p>0$. La bornitude implique également $g(t)e^{-pt}\to0$. Enfin, par Q26,
$$
|g'(t)|e^{-pt}=|f(t)|e^{-(p+1)t}.
$$
L’intégrale du membre de droite converge pour chaque $p>0$ puisque $f\in E$. On dispose donc de $g'\in E$ et de toutes les hypothèses de Q12. Comme $g(0)=0$, il vient
$$
\begin{aligned}
p\mathcal L(g)(p)&=\mathcal L(g')(p)\\
&=\int_0^\infty f(t)e^{-(p+1)t}\,dt\\
&=\mathcal L(f)(p+1).
\end{aligned}
$$
La division par $p$ donne l’identité annoncée. En particulier, **$\mathcal L(g)$ est nulle**, puisque $\mathcal L(f)$ l’est.

### Q29
> [!INDICATION]
> Séparer le domaine où la formule utilise le logarithme et le point de raccord. À quelle limite de $g$ correspond ce point ?

#### Solution

Sur $(0,1]$, $u\mapsto-\ln u$ est continue à valeurs dans $\mathbb R_+$ et $g$ est continue. Leur composée $\varphi$ est donc continue sur cet intervalle.

Pour $u\to0^+$, l’argument $-\ln u$ tend vers $+\infty$. Or la définition même de l’intégrale généralisée donne
$$
\lim_{t\to\infty}g(t)=\int_0^\infty f(s)e^{-s}\,ds.
$$
Cette intégrale existe et vaut $\mathcal L(f)(1)$. La définition de $\varphi(0)$ a précisément retenu cette valeur : la limite à droite vaut la valeur en $0$. Ainsi **$\varphi$ est continue sur le segment entier**.

### Q30
> [!INDICATION]
> Vérifier les propriétés du changement de variable sur l’intervalle ouvert en $0$. Suivre séparément la transformation du poids, celle de la différentielle et le sens des bornes.

#### Solution

Le **théorème de changement de variable pour les intégrales généralisées** s’énonce notamment ainsi : si $\theta$ est un changement de variable bijectif de classe $\mathcal C^1$, strictement monotone et de dérivée non nulle à l’intérieur, avec les limites appropriées aux bornes, on peut transporter une intégrale de $h$ continue par cette substitution. Avec des bornes rangées en ordre croissant, l’intégrande transporté est $(h\circ\theta)|\theta'|$ ; les deux intégrales sont de même nature et ont la même valeur en cas de convergence.

Ici $\theta(u)=-\ln u$ est une telle bijection décroissante de $(0,1]$ sur $[0,\infty)$. Sa dérivée est $-1/u$.

La borne $t=0$ correspond à $u=1$, et $t\to\infty$ à $u\to0^+$. Comme $e^{-p\theta(u)}=u^p$, l’identité sur un intervalle tronqué est
$$
\int_0^R g(t)e^{-pt}\,dt=\int_{e^{-R}}^1\varphi(u)u^{p-1}\,du.
$$
Le membre de gauche converge en vertu de Q28. Le théorème donne donc
$$
\boxed{\int_0^\infty g(t)e^{-pt}\,dt=\int_0^1\varphi(u)u^{p-1}\,du}.
$$

> [!PIEGE]
> Pour $0<p<1$, la puissance $u^{p-1}$ est non bornée en $0$. Cela n’empêche pas la convergence : elle y est intégrable et $\varphi$ est bornée. Il ne faut pas exiger que l’intégrande transformé soit continu sur le segment fermé.

### Q31
> [!INDICATION]
> Choisir une valeur du paramètre pour obtenir une puissance entière donnée, puis passer des puissances aux polynômes.

#### Solution

Pour obtenir $u^n$ dans Q30, prenons $p=n+1$, qui est admissible même si $n=0$. On obtient
$$
\begin{aligned}
\int_0^1\varphi(u)u^n\,du&=\mathcal L(g)(n+1)\\
&=\frac{\mathcal L(f)(n+2)}{n+1}\\
&=0.
\end{aligned}
$$
Pour $P(u)=\sum_{k=0}^m a_k u^k$, l’intégrale de $P\varphi$ est la somme des intégrales précédentes multipliées par les $a_k$. Cette somme est nulle, y compris pour des coefficients complexes. Ainsi
$$
\boxed{\int_0^1P(u)\varphi(u)\,du=0\quad\text{pour tout polynôme }P}.
$$

### Q32
> [!INDICATION]
> Le résultat admis après Q25 est énoncé pour des fonctions réelles. Comment l’utiliser pour une fonction continue à valeurs complexes ?

> [!INDICATION]
> Réunir les deux intégrales à comparer et majorer le produit sous l’intégrale à l’aide des normes uniformes.

#### Solution

Les deux fonctions réelles $\Re\varphi$ et $\Im\varphi$ sont continues sur $[0,1]$ par Q29. D’après le résultat admis, on peut les approcher uniformément par deux suites de polynômes réels, notées respectivement $(A_n)$ et $(B_n)$. Posons $P_n=A_n+iB_n$. L’inégalité
$$
\|P_n-\varphi\|_\infty\le\|A_n-\Re\varphi\|_\infty+\|B_n-\Im\varphi\|_\infty
$$
prouve que $P_n$ converge uniformément vers $\varphi$.

La différence des deux intégrales est l’intégrale de $(P_n-\varphi)\varphi$. Puisque le segment est de longueur $1$,
$$
\left|\int_0^1 P_n(t)\varphi(t)\,dt-\int_0^1\varphi(t)^2\,dt\right|
\le \|P_n-\varphi\|_\infty\|\varphi\|_\infty.
$$
La seconde norme est une constante finie et la première tend vers zéro. **La différence a donc pour limite zéro**, avec bien le carré $\varphi^2$ écrit dans la question.

### Q33
> [!INDICATION]
> Pour déduire une nullité ponctuelle d’une intégrale nulle, chercher un intégrande réel positif ou nul. Le carré d’un nombre complexe n’a pas cette propriété.

> [!INDICATION]
> Quelle opération sur les coefficients de $P_n$ permet de tester une autre limite uniforme dans l’identité de Q31 ?

#### Solution

Avec les seuls polynômes $P_n$ de Q32, on obtient par Q31 que l’intégrale de $\varphi^2$ est nulle. Pour traiter le cas complexe, prenons maintenant les polynômes $Q_n$ dont les coefficients sont ceux de $P_n$ conjugués.

Pour $t$ réel, $Q_n(t)=\overline{P_n(t)}$. Par conséquent $Q_n$ converge uniformément vers $\overline\varphi$.

Q31 donne encore $\int_0^1 Q_n\varphi=0$ pour tout $n$. En passant à la limite avec l’estimation de Q32, cette fois pour $Q_n-\overline\varphi$, il vient
$$
\int_0^1|\varphi(t)|^2\,dt=0.
$$
Si $|\varphi|^2$ était strictement positive en un point, elle serait, par continuité, minorée par un nombre strictement positif sur un sous-intervalle de longueur non nulle. Son intégrale serait alors strictement positive. Ainsi $\varphi$ est identiquement nulle.

Pour $t\ge0$, le point $e^{-t}$ appartient à $(0,1]$, et la définition de $\varphi$ donne $g(t)=\varphi(e^{-t})$. Ainsi $g$ est identiquement nulle et sa dérivée est nulle.

Or $g'(t)=f(t)e^{-t}$ et l’exponentielle ne s’annule pas. **On a donc $f=0$.**

> [!PIEGE]
> L’exemple $u\mapsto e^{2i\pi u}$ a un carré d’intégrale nulle sur $[0,1]$ sans s’annuler nulle part. C’est la possibilité de tester **tout** polynôme en Q31, et non la seule valeur de l’intégrale de $\varphi^2$, qui fait aboutir la preuve.

### Q34
> [!INDICATION]
> Transformer une égalité entre deux images en une assertion sur le noyau d’une application linéaire.

#### Solution

Supposons que $y_1,y_2\in E$ vérifient $\mathcal L(y_1)=\mathcal L(y_2)$. Comme $E$ est un espace vectoriel, $f=y_1-y_2$ est dans $E$. Par Q3, sa transformée est nulle.

Or Q26–Q33 ont montré que toute fonction de $E$ de transformée nulle est elle-même nulle. On a donc $y_1=y_2$, ce qui prouve que **$\mathcal L$ est injective sur $E$**.

### IV.B — Problème de Cauchy (IV.1)

Le second membre est affine. La méthode classique additionne une solution particulière et une solution de l’équation homogène. La méthode par transformation incorpore au contraire les données initiales dès le passage aux transformées.

**IV.B.1) Résolution classique**

### Q35
> [!INDICATION]
> Substituer la forme affine dans le membre de gauche et comparer les coefficients, en n’oubliant pas le terme issu de la dérivée première.

#### Solution

Essayons $y_p(t)=at+b$. Sa dérivée est $a$ et sa dérivée seconde est nulle. Le membre de gauche devient
$$
y_p''+2y_p'+2y_p=2at+(2a+2b).
$$
Pour retrouver $t+1$, le coefficient de $t$ impose $2a=1$, puis le terme constant impose $2a+2b=1$. Ces conditions sont compatibles : $a=1/2$ et $b=0$. On a exhibé la solution particulière
$$
\boxed{y_p(t)=t/2}.
$$

### Q36
> [!INDICATION]
> Résoudre l’équation homogène par son polynôme caractéristique. Imposer les données initiales à la solution complète, pas seulement à la partie homogène.

#### Solution

Le polynôme caractéristique $r^2+2r+2$ s’écrit $(r+1)^2+1$. Ses racines $-1+i$ et $-1-i$ fournissent les solutions homogènes réelles
$$
y_h(t)=e^{-t}(C\cos t+D\sin t).
$$
La solution générale est $y=y_p+y_h$. En $0$, les conditions conduisent à
$$
\begin{aligned}
y(0)&=C,\\
y'(0)&=\tfrac12-C+D.
\end{aligned}
$$
Le $1/2$ vient de la dérivée de la solution particulière. La position initiale impose $C=0$, et la dérivée initiale égale à $1$ impose alors $D=1/2$. Les deux constantes étant déterminées, la solution est unique :
$$
\boxed{y(t)=\frac{t+e^{-t}\sin t}{2}}.
$$

### IV.B.2) Résolution utilisant la transformation de Laplace

### Q37
> [!INDICATION]
> Transformer séparément les deux dérivées et le second membre. Garder les termes dus aux conditions initiales jusqu’au regroupement final.

#### Solution

Écrivons $Y(p)=\mathcal L(y)(p)$. Les hypothèses de II.C sont ici supposées. Q12, avec $y(0)=0$, donne $\mathcal L(y')(p)=pY(p)$. Q13, avec de plus $y'(0)=1$, donne $\mathcal L(y'')(p)=p^2Y(p)-1$.

Par Q7, les transformées de $t\mapsto t$ et de la constante $1$ sont respectivement $1/p^2$ et $1/p$.

On transforme donc l’équation différentielle en
$$
\big(p^2Y(p)-1\big)+2pY(p)+2Y(p)=\frac1{p^2}+\frac1p.
$$
En passant la constante $-1$ à droite et en réduisant au même dénominateur, on obtient
$$
\boxed{(p^2+2p+2)Y(p)=\frac{1+p+p^2}{p^2}}.
$$

### Q38
> [!INDICATION]
> Réduire la décomposition proposée au dénominateur commun. Les numérateurs doivent coïncider comme polynômes.

#### Solution

Pour $p>0$, on peut multiplier les deux expressions par $p^2((p+1)^2+1)$. On demande alors
$$
1+p+p^2=a(p^2+2p+2)+bp^2.
$$
Les coefficients constants et ceux de degré $1$ conduisent à la même équation $2a=1$. Les coefficients de degré $2$ donnent $a+b=1$. D’où
$$
\boxed{(a,b)=(1/2,1/2)}.
$$
Réciproquement, ces valeurs assurent l’identité des numérateurs, donc celle des fractions sur le domaine demandé.

### Q39
> [!INDICATION]
> Reconnaître dans chacun des deux termes de Q38 une transformée de la partie II.B à un facteur constant près.

#### Solution

Le facteur $p^2+2p+2$ ne s’annule pas pour $p>0$, et Q37–Q38 donnent
$$
Y(p)=\frac1{2p^2}+\frac1{2((p+1)^2+1)}.
$$
Le premier terme est la transformée de $t\mapsto t/2$ d’après Q7. Pour le second, on utilise le sinus amorti de Q9 avec $a=b=1$. Il vient, par linéarité,
$$
Y=\mathcal L\left(t\mapsto\frac{t+e^{-t}\sin t}{2}\right).
$$
Cette fonction est dans $E$, comme combinaison de fonctions de II.B, et $y\in E$ par hypothèse. L’injectivité de Q34 permet donc d’affirmer l’égalité des fonctions :
$$
\boxed{y(t)=\frac{t+e^{-t}\sin t}{2}}.
$$

> [!METHODE]
> Pour identifier un original, il suffit ici de trouver une fonction de $E$ ayant la bonne transformée, puis d’invoquer l’injectivité. Il n’est pas nécessaire de disposer d’une formule générale de transformation inverse.

### Q40
> [!INDICATION]
> La démarche précédente partait d’une solution supposée. Pour établir la réciproque, dériver le candidat, puis vérifier l’équation et les deux valeurs initiales.

#### Solution

La fonction trouvée est de classe $\mathcal C^2$ et ses dérivées valent
$$
\begin{aligned}
y'(t)&=\tfrac12+\tfrac12e^{-t}(\cos t-\sin t),\\
y''(t)&=-e^{-t}\cos t.
\end{aligned}
$$
À l’origine, le terme en sinus de $y$ est nul, d’où $y(0)=0$. Dans $y'(0)$, il reste deux contributions égales à $1/2$, donc $y'(0)=1$. Enfin,
$$
\begin{aligned}
y''+2y'+2y
&=-e^{-t}\cos t+1+e^{-t}(\cos t-\sin t)+t+e^{-t}\sin t\\
&=t+1.
\end{aligned}
$$
Le candidat est bien solution. Il satisfait aussi aux hypothèses de II.C : son module est majoré par $(t+1)/2$, ses dérivées sont bornées, et multiplier $y$ ou $y'$ par $e^{-pt}$ les fait tendre vers zéro pour tout $p>0$. L’unicité sans restriction supplémentaire a été établie en Q36.

### IV.C — Système différentiel (IV.2)

La résolution classique sépare les deux équations dans une base de vecteurs propres. La transformation de Laplace conserve les coordonnées de départ, mais remplace le système différentiel par un système linéaire de deux équations algébriques.

**IV.C.1) Résolution classique**

### Q41
> [!INDICATION]
> Les valeurs de la diagonale sont prescrites. Chercher une direction propre pour chacune, puis choisir l’ordre des colonnes de la matrice de passage.

#### Solution

La matrice $A=\begin{pmatrix}2&-3\\6&-7\end{pmatrix}$ a pour trace $-5$ et déterminant $4$. Son polynôme caractéristique est
$$
\begin{aligned}
\chi_A(\lambda)&=\lambda^2+5\lambda+4\\
&=(\lambda+1)(\lambda+4).
\end{aligned}
$$
Pour $\lambda=-1$, les deux lignes de l’équation $(A+I)X=0$ imposent la même condition $x=y$. Un vecteur propre est donc de coordonnées $(1,1)$.

Pour $\lambda=-4$, les lignes de $A+4I$ imposent $2x=y$. On peut prendre le vecteur de coordonnées $(1,2)$.

On place les coordonnées de ces vecteurs dans les colonnes de
$$
P=\begin{pmatrix}1&1\\1&2\end{pmatrix}.
$$
Son déterminant vaut $1$. Si $D=\begin{pmatrix}-1&0\\0&-4\end{pmatrix}$, l’égalité $AP=PD$ exprime précisément les deux relations propres. En multipliant à droite par $P^{-1}$, on trouve
$$
\boxed{A=PDP^{-1}}.
$$

### Q42
> [!INDICATION]
> Transformer à la fois l’équation et le vecteur initial. Résoudre dans la nouvelle base avant de revenir aux coordonnées de départ.

#### Solution

Puisque $P^{-1}$ est constante, la dérivation de $U=P^{-1}X$ donne
$$
\begin{aligned}
U'&=P^{-1}APU\\
&=DU.
\end{aligned}
$$
Pour fixer les constantes des deux équations découplées, calculons l’image du vecteur initial :
$$
U(0)=\begin{pmatrix}2&-1\\-1&1\end{pmatrix}
\begin{pmatrix}0\\1\end{pmatrix}
=\begin{pmatrix}-1\\1\end{pmatrix}.
$$
La première équation est $u'=-u$ avec $u(0)=-1$. La seconde est $v'=-4v$ avec $v(0)=1$. Leurs uniques solutions sont
$$
\boxed{(u(t),v(t))=(-e^{-t},e^{-4t})}.
$$
Pour revenir à $X$, on multiplie par $P$ et non par $P^{-1}$. La première ligne donne $x=u+v$, la seconde $y=u+2v$. Finalement,
$$
\boxed{(x(t),y(t))=(e^{-4t}-e^{-t},\,2e^{-4t}-e^{-t})}.
$$

### IV.C.2) Résolution en utilisant la transformation de Laplace

### Q43
> [!INDICATION]
> Écrire le système transformé en gardant le vecteur des valeurs initiales au second membre.

> [!INDICATION]
> Calculer le déterminant avant toute division par une expression dépendant de $p$.

#### Solution

Pour un $p>0$ fixé, notons $L_x=\mathcal L(x)(p)$ et $L_y=\mathcal L(y)(p)$.

Avec $x(0)=0$, Q12 transforme $x'$ en $pL_x$. Comme $y(0)=1$, la transformée de $y'$ vaut $pL_y-1$. En ramenant les inconnues à gauche, on obtient
$$
\begin{aligned}
(p-2)L_x+3L_y&=0,\\
-6L_x+(p+7)L_y&=1.
\end{aligned}
$$
La matrice du système est $pI-A$. Son déterminant est
$$
\begin{aligned}
\Delta&=(p-2)(p+7)+18\\
&=(p+1)(p+4).
\end{aligned}
$$
Il est strictement positif sur le domaine de calcul. La première équation donne $3L_y=-(p-2)L_x$. En substituant cette expression dans la seconde équation multipliée par $3$, on obtient
$$
\big((p-2)(p+7)+18\big)L_x=-3.
$$
On divise par $\Delta$ pour obtenir $L_x$, puis on revient à la première équation pour obtenir $L_y$. Ainsi
$$
\boxed{L_x=\frac{-3}{(p+1)(p+4)}}
$$
et
$$
\boxed{L_y=\frac{p-2}{(p+1)(p+4)}}.
$$

> [!PIEGE]
> Isoler $L_x$ en divisant par $p-2$ dans la première équation imposerait de traiter $p=2$ séparément. Le déterminant, lui, ne s’annule pour aucun $p>0$.

### Q44
> [!INDICATION]
> Après avoir chassé les dénominateurs, choisir des valeurs qui annulent une partie des termes dans les identités polynomiales.

#### Solution

La décomposition de la première transformée revient à l’identité
$$
-3=a(p+4)+b(p+1).
$$
Elle est demandée sur $p>0$, mais après multiplication il s’agit d’une identité entre polynômes : si elle est vraie sur cet intervalle, elle est vraie pour tout réel. En prenant successivement $p=-1$ et $p=-4$, on trouve $a=-1$ et $b=1$.

De même, pour la seconde transformée,
$$
p-2=c(p+4)+d(p+1).
$$
En $-1$ on lit $-3=3c$, et en $-4$ on lit $-6=-3d$. Les valeurs ainsi trouvées vérifient les deux identités par substitution. On obtient
$$
\boxed{(a,b,c,d)=(-1,1,-1,2)}.
$$
Les substitutions aux valeurs négatives ont porté sur les numérateurs, jamais sur les transformées elles-mêmes.

### Q45
> [!INDICATION]
> Relire Q8 dans le cas d’une exponentielle sans oscillation. Utiliser la linéarité puis préciser ce qui autorise le retour aux fonctions.

#### Solution

La formule de Q8 à fréquence nulle associe $t\mapsto e^{-at}$ à $p\mapsto1/(p+a)$ pour $a\ge0$. Les deux dénominateurs de Q44 correspondent donc aux fonctions $t\mapsto e^{-t}$ et $t\mapsto e^{-4t}$, toutes deux dans $E$.

Les coefficients de Q44 et la linéarité donnent des fonctions ayant les mêmes transformées que $x$ et $y$. L’injectivité sur $E$ impose alors
$$
\boxed{x(t)=-e^{-t}+e^{-4t}}
$$
et
$$
\boxed{y(t)=-e^{-t}+2e^{-4t}}.
$$
Les deux exponentielles sont celles des équations découplées de Q42 ; la décomposition en fractions simples a permis de les retrouver sans changer de base.

### Q46
> [!INDICATION]
> Vérifier les deux équations composante par composante, puis distinguer la vérification d’existence et l’argument d’unicité.

#### Solution

Les fonctions de Q45 sont de classe $\mathcal C^\infty$. À l’origine, on a $x(0)=-1+1=0$ et $y(0)=-1+2=1$. En dérivant,
$$
\begin{aligned}
x'(t)&=e^{-t}-4e^{-4t},\\
y'(t)&=e^{-t}-8e^{-4t}.
\end{aligned}
$$
Le calcul des seconds membres donne
$$
\begin{aligned}
2x(t)-3y(t)&=(-2+3)e^{-t}+(2-6)e^{-4t},\\
6x(t)-7y(t)&=(-6+7)e^{-t}+(6-14)e^{-4t}.
\end{aligned}
$$
On retrouve exactement $x'$ et $y'$. La réciproque est établie ; les fonctions et leurs dérivées sont en outre bornées et vérifient les conditions de II.C.

La méthode par transformation a identifié tout couple solution soumis aux hypothèses de Laplace. La résolution de Q42 assure que le couple trouvé est, plus généralement, **l’unique solution de classe $\mathcal C^1$ du système avec les conditions initiales données**.

## Bilan

- **Intégrales généralisées :** tronquer avant d’intégrer par parties ou de changer de variable. Le terme de bord en $0$ explique la présence des données initiales dans les transformées des dérivées.
- **Approximation uniforme :** la loi binomiale donne une moyenne de valeurs de $\varphi$ ; sa variance et la borne de $|\varphi'|$ quantifient l’écart. Le maximum de $t(1-t)$ rend le contrôle uniforme.
- **Injectivité :** des intégrales nulles contre tous les monômes donnent des intégrales nulles contre tous les polynômes. L’approximation uniforme permet ensuite de tester la conjuguée de la fonction et d’obtenir une intégrale positive.
- **Équations différentielles :** transformer, résoudre algébriquement, reconnaître des transformées connues, invoquer l’injectivité, puis vérifier le candidat. La vérification finale distingue une condition nécessaire sur la solution d’une véritable résolution du problème de Cauchy.
