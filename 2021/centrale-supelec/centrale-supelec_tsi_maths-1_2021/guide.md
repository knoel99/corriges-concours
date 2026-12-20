# Centrale-Supélec TSI — Maths 1 2021 · Corrigé guidé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | GPT-6.2 Astra | max · vitesse non renseignée | non renseignée | — |
| Révision | Claude Sonnet 5.5 | max · standard | 20/12/2026 | [voir le diff](https://github.com/knoel99/corriges-concours/commit/edc44fd25f03500e9026c377e011cc025049f599#diff-1f141d82ce1c906f33a6f2bcd81401892ddcf81486ee83e19f7029fbbda0534b) |

## Présentation du sujet

Deux problèmes indépendants mettent en jeu deux façons d’utiliser une série. Dans le premier, il s’agit de **sommer** : une identité sur les coefficients binomiaux conduit à une formule qui dispense ensuite de calculer séparément une infinité de probabilités. Dans le second, il s’agit de **décomposer une fonction** : pour résoudre l’équation de la chaleur, on cherche comment évolue l’amplitude de chaque sinus du profil de température.

- **Q1 à Q16 — Séries et probabilités.** Les outils sont le rayon de convergence, la dérivation des séries entières, la relation de Pascal, les lois géométrique et binomiale et la formule des probabilités totales. La question charnière est Q12 : la borne inférieure d’une somme dépend de l’événement que l’on étudie.
- **Q17 à Q38 — Fourier et chaleur.** Il faut maîtriser la parité, l’intégration par parties et les raccords d’un prolongement périodique. L’énoncé fournit les résultats de Fourier nécessaires. La difficulté est de les appliquer à la bonne fonction : selon la question, c’est le profil, sa dérivée seconde ou sa dérivée troisième.

**Gestion des 4 heures.** Une répartition possible est de réserver 1 h 35 au premier problème, 2 h 10 au second et 15 minutes à la relecture. Les questions de loi usuelle (Q8 et Q11), de parité (Q17 et Q18) et de géométrie (Q27 et Q28) sont abordables sans calcul long. En fin d’épreuve, l’équation différentielle utile à Q37 est donnée : même si un développement de Fourier a posé problème, on peut reprendre à cet endroit.

## Partie I — Séries et probabilités

On calcule d’abord une famille de sommes dépendant d’un entier $k$. Lors du passage aux probabilités, cet entier désignera le nombre de succès, tandis que l’indice de sommation désignera le nombre de lancers.

## I.A — Calcul de la somme d’une série

### Q1
> [!INDICATION]
> Dans les deux coefficients à comparer, quel entier reste fixe ? Écrire leur quotient avant de chercher un équivalent de chacun.

#### Solution

Pour tout $n\geq k$, le dénominateur du quotient est non nul. Avec les factorielles,
$$
\begin{aligned}
\frac{\binom{n+1}{k}}{\binom{n}{k}}
&=\frac{(n+1)!(n-k)!}{n!(n+1-k)!}\\
&=\frac{n+1}{n+1-k}.
\end{aligned}
$$
Diviser le numérateur et le dénominateur par $n$ montre que le quotient tend vers 1, car $k$ ne dépend pas de $n$. C’est exactement l’équivalence
$$\boxed{\binom{n+1}{k}\sim\binom{n}{k}.}$$

### Q2
> [!INDICATION]
> Introduire la puissance de $x$ dans le quotient de Q1. Quel critère de convergence exploite directement le quotient obtenu ?

#### Solution

Posons $u_n=\binom{n}{k}x^n$. Pour $x\neq0$, les termes sont non nuls à partir du rang $k$. La limite utile est
$$
\lim_{n\to\infty}\left|\frac{u_{n+1}}{u_n}\right|=|x|.
$$
Par le critère de d’Alembert, la série converge absolument lorsque cette limite est strictement inférieure à 1 ; elle diverge lorsqu’elle est strictement supérieure à 1. Le cas $x=0$ ne présente pas de difficulté, car tous les termes de rang strictement positif y sont nuls. La frontière entre les deux régions donne **$R=1$.**

> [!METHODE]
> Déterminer un rayon ne nécessite pas d’étudier les deux points frontières. En revanche, pour donner le domaine de définition de la somme, il faut savoir si ces points en font partie.

### Q3
> [!INDICATION]
> Simplifier le coefficient binomial lorsque l’on ne choisit aucun élément.

#### Solution

Le coefficient $\binom{n}{0}$ vaut 1 pour tout $n$, y compris pour $n=0$. On reconnaît la série géométrique de premier terme 1. Son domaine réel est **$]-1,1[$** et, sur ce domaine,
$$\boxed{S_0(x)=\frac1{1-x}.}$$

### Q4
> [!INDICATION]
> Quelle opération sur la série géométrique fait apparaître un facteur $n$ ? Comparer ensuite l’exposant obtenu à celui qui figure dans $S_1$.

#### Solution

**Rappel de cours.** Si une série entière $\sum_{n\geq0}a_n x^n$ a pour rayon $R>0$, sa série dérivée $\sum_{n\geq1}n a_n x^{n-1}$ a le même rayon. Sur $]-R,R[$, la somme initiale est dérivable et sa dérivée est la somme de la série dérivée.

Ici le rayon est 1. En dérivant la somme de Q3 puis en la multipliant par $x$, on trouve, pour $|x|<1$,
$$
\begin{aligned}
S_0'(x)&=\frac{1}{(1-x)^2},\\
xS_0'(x)&=\sum_{n=1}^{\infty}n x^n.
\end{aligned}
$$
Les coefficients de la dernière série sont $\binom{n}{1}$. Ainsi,
$$\boxed{S_1(x)=\frac{x}{(1-x)^2}.}$$

> [!PIEGE]
> La dérivation abaisse l’exposant d’une unité. Oublier la multiplication finale par $x$ donnerait notamment une valeur fausse en 0 : la série $S_1$ n’a pas de terme constant.

### Q5
> [!INDICATION]
> Dans un ensemble de $n+1$ éléments, en distinguer un. Comment classer les choix de $k+1$ éléments en deux familles disjointes ?

#### Solution

Comptons les parties à $k+1$ éléments. Si l’élément distingué est choisi, il reste à choisir $k$ éléments parmi les $n$ autres, soit $\binom{n}{k}$ possibilités. S’il n’est pas choisi, tous les $k+1$ éléments doivent être pris parmi ces $n$ autres : il y a $\binom{n}{k+1}$ possibilités. Ces deux cas couvrent tous les choix sans recouvrement. Ainsi,
$$\boxed{\binom{n+1}{k+1}=\binom{n}{k}+\binom{n}{k+1}.}$$

### Q6
> [!INDICATION]
> Partir de la somme $S_{k+1}$ et écrire son indice sous la forme $n+1$.

> [!INDICATION]
> Après ce changement, examiner séparément la première valeur de $n$ : Q5 a été énoncée avec une inégalité stricte.

#### Solution

Le premier coefficient de $S_{k+1}$ est $\binom{k+1}{k+1}$. Avec l’indice décalé, il correspond à $n=k$. À ce rang aussi, l’identité de Pascal est vraie : elle se lit $1=1+0$ grâce à la convention $\binom{k}{k+1}=0$.

Fixons $x$ tel que $|x|<1$. La convergence absolue permet de séparer les sommes :
$$
\begin{aligned}
S_{k+1}(x)
&=\sum_{n=k}^{\infty}\binom{n+1}{k+1}x^{n+1}\\
&=x\sum_{n=k}^{\infty}\binom{n}{k}x^n
  +x\sum_{n=k}^{\infty}\binom{n}{k+1}x^n.
\end{aligned}
$$
Dans la seconde somme, le terme d’indice $k$ est nul, donc on peut commencer à $k+1$. On reconnaît ainsi les deux sommes voulues :
$$\boxed{S_{k+1}(x)=xS_k(x)+xS_{k+1}(x).}$$

### Q7
> [!INDICATION]
> Isoler la somme de rang $k+1$ dans Q6. Quel est le facteur qui permet de passer d’un rang au suivant ?

#### Solution

Fixons $x\in]-1,1[$. Au rang 0, la formule annoncée coïncide avec la somme géométrique de Q3. Pour l’hérédité, regroupons à gauche les deux termes de Q6 qui contiennent $S_{k+1}$. Le facteur obtenu est $1-x$, non nul sur l’intervalle étudié. Si la formule est vraie au rang $k$, il vient
$$
\begin{aligned}
S_{k+1}(x)
&=\frac{x}{1-x}\frac{x^k}{(1-x)^{k+1}}\\
&=\frac{x^{k+1}}{(1-x)^{k+2}}.
\end{aligned}
$$
C’est l’expression au rang suivant. La récurrence donne donc
$$\boxed{S_k(x)=\frac{x^k}{(1-x)^{k+1}}\qquad(k\geq0,\ |x|<1).}$$
La preuve reste valable en $x=0$ : on n’a jamais divisé par $x$.

## I.B — Étude d’une expérience aléatoire

On notera $p=1/6$ et $q=5/6$ les probabilités respectives d’une face blanche et d’une face noire. Les deux étapes ont des règles différentes : dans la première on fixe le critère d’arrêt ; dans la seconde, une fois $N$ connu, le nombre de lancers est fixé.

### Q8
> [!INDICATION]
> Pour que l’expérience s’arrête exactement au lancer $n$, quels résultats sont imposés avant ce lancer, puis à ce lancer ?

#### Solution

Il faut obtenir $n-1$ faces noires, puis la face blanche. L’indépendance des lancers permet de multiplier leurs probabilités. Par conséquent,
$$\boxed{\mathbb P(N=n)=q^{n-1}p,\qquad n\in\mathbb N^*.}$$
C’est **la loi géométrique de paramètre $p$**, dans la convention où l’on compte le lancer du premier succès. La probabilité de ne jamais obtenir la face blanche est nulle, puisque la probabilité d’avoir encore échoué après $n$ lancers vaut $q^n$ et tend vers zéro.

### Q9
> [!INDICATION]
> Faire apparaître les puissances $q^n$ dans l’expression des moments pour pouvoir utiliser I.A.

> [!INDICATION]
> Au lieu de sommer directement des $n^2$, décomposer ce carré à l’aide du produit $n(n-1)$.

#### Solution

La loi de Q8 donne
$$
\begin{aligned}
\mathbb E(N)
&=\sum_{n=1}^{\infty}n p q^{n-1}\\
&=\frac{p}{q}S_1(q)\\
&=\frac{p}{(1-q)^2}.
\end{aligned}
$$
Cette somme est finie car $q<1$. Puisque $1-q=p$, **$\mathbb E(N)=1/p=6$.**

Passons au moment factoriel d’ordre deux, c’est-à-dire à la moyenne du produit $N(N-1)$. Le terme pour $n=1$ est nul ; pour $n\geq2$, on a $n(n-1)=2\binom{n}{2}$. D’où
$$
\begin{aligned}
\mathbb E\big(N(N-1)\big)
&=\frac{2p}{q}S_2(q)\\
&=\frac{2p}{q}\frac{q^2}{(1-q)^3}\\
&=\frac{2q}{p^2}.
\end{aligned}
$$
Ce moment vaut 60. En lui ajoutant $\mathbb E(N)$, on obtient $\mathbb E(N^2)=66$. Finalement,
$$
\begin{aligned}
\operatorname{V}(N)
&=\frac{2q}{p^2}+\frac1p-\frac1{p^2}\\
&=\frac{q}{p^2}\\
&=30.
\end{aligned}
$$

> [!METHODE]
> Pour une loi dont les masses font intervenir une puissance, le moment factoriel fait apparaître le coefficient binomial de rang 2. Cela permet de calculer la variance avec les mêmes sommes que l’espérance, sans nouvelle technique.

### Q10
> [!INDICATION]
> L’événement contraire se décrit-il sans préciser le rang du premier succès ?

#### Solution

L’inégalité $N>n$ signifie qu’il n’y a pas eu de face blanche parmi les $n$ premiers lancers. Aucun résultat ultérieur n’est imposé. L’indépendance donne $\mathbb P(N>n)=q^n$. En prenant le complémentaire,
$$\boxed{\mathbb P(N\leq n)=1-\left(\frac56\right)^n.}$$

### Q11
> [!INDICATION]
> Placer une séparation entre le lancer qui arrête la première étape et les lancers dont les résultats sont comptés par $X$.

#### Solution

Une fois l’événement $\{N=n\}$ réalisé, la seconde série est constituée de $n$ nouveaux lancers du dé. Ils sont indépendants et la probabilité d’une face blanche est toujours $p$. Si $k\leq n$, il faut choisir les $k$ positions des faces blanches. Chaque choix impose $k$ succès et $n-k$ échecs. Si $k>n$, l’événement est impossible. D’où la **loi binomiale conditionnelle** :
$$
\mathbb P(X=k\mid N=n)=
\begin{cases}
\displaystyle\binom{n}{k}p^k q^{n-k},&0\leq k\leq n,\\
0,&k>n.
\end{cases}
$$

> [!PIEGE]
> La face blanche qui termine la première étape n’entre pas dans le compte de $X$. En particulier, $X$ peut être nul, même si $N$ ne l’est jamais.

### Q12
> [!INDICATION]
> Sur quelle partition peut-on utiliser la formule des probabilités totales ? Écrire la première valeur admissible de $n$ avant de transformer la somme.

> [!INDICATION]
> Dans le produit de la probabilité du premier rang de succès et de la probabilité conditionnelle, regrouper tous les facteurs dont l’exposant dépend de $n$.

#### Solution

La probabilité demandée est la somme des probabilités conjointes de $\{X=k\}$ et de $\{N=n\}$. Or $N$ commence à 1, et, dans la seconde étape, il faut au moins $k$ lancers pour obtenir $k$ succès. La borne inférieure générale est donc $\max(1,k)$.

**Cas $k=0$.** À taille $n$ fixée, il faut que les $n$ lancers de la seconde étape soient noirs, ce qui a pour probabilité $q^n$. Ainsi,
$$
\begin{aligned}
\mathbb P(X=0)
&=\sum_{n=1}^{\infty}p q^{n-1}q^n\\
&=\frac{p}{q}\sum_{n=1}^{\infty}(q^2)^n\\
&=\frac{pq}{1-q^2}\\
&=\frac5{11}.
\end{aligned}
$$

**Cas $k\geq1$.** Cette fois, la somme part de $n=k$. Les probabilités totales et Q11 donnent
$$
\begin{aligned}
\mathbb P(X=k)
&=\sum_{n=k}^{\infty}p q^{n-1}\binom{n}{k}p^k q^{n-k}\\
&=\left(\frac{p}{q}\right)^{k+1}
  \sum_{n=k}^{\infty}\binom{n}{k}(q^2)^n.
\end{aligned}
$$
La dernière somme est exactement $S_k(q^2)$, avec $q^2=25/36<1$. Par Q7,
$$
\begin{aligned}
\mathbb P(X=k)
&=\left(\frac{p}{q}\right)^{k+1}\frac{q^{2k}}{(1-q^2)^{k+1}}\\
&=\frac{p}{q(1-q^2)}\left(\frac{pq}{1-q^2}\right)^k.
\end{aligned}
$$
Le facteur constant vaut $36/55$, tandis que la raison vaut $5/11$. Finalement,
$$\boxed{\mathbb P(X=k)=\frac{36}{55}\left(\frac5{11}\right)^k\qquad(k\geq1).}$$

> [!PIEGE]
> Substituer $k=0$ dans la dernière formule reviendrait à utiliser $S_0(q^2)$ avec son terme d’indice $n=0$. Ce terme correspondrait à une première étape de longueur nulle, exclue par l’expérience.

### Q13
> [!INDICATION]
> Isoler la masse qui n’appartient pas à la progression géométrique. À quel rang commence la somme restante ?

#### Solution

Écrivons $C=36/55$ et $r=5/11$ pour la suite. Chaque entier $k\geq0$ a une probabilité strictement positive. Pour additionner les masses, la somme des puissances commence à $r^1$ et non à $r^0$ :
$$
\begin{aligned}
\sum_{k=0}^{\infty}\mathbb P(X=k)
&=\frac5{11}+C\sum_{k=1}^{\infty}r^k\\
&=\frac5{11}+\frac{36}{55}\frac{5}{6}\\
&=1.
\end{aligned}
$$
La partie strictement positive de la loi a donc une masse totale de $6/11$, complémentaire de celle de l’atome en 0.

### Q14
> [!INDICATION]
> Dans le calcul de la moyenne, quel est le poids de l’atome en 0 ? Identifier la somme qu’il reste à calculer.

#### Solution

La valeur 0 ne contribue pas à la moyenne. Pour les autres valeurs, les termes à sommer sont $kCr^k$, tous positifs. Leur somme est finie puisque $r<1$ et que $S_1$ a pour rayon 1. Ainsi,
$$
\begin{aligned}
\mathbb E(X)
&=C S_1(r)\\
&=\frac{36}{55}\frac{5/11}{(6/11)^2}\\
&=1.
\end{aligned}
$$

> [!METHODE]
> Pour $k\geq1$, on peut écrire $\mathbb P(X=k)=(1-r)\big[(1-r)r^{k-1}\big]$. Le facteur entre crochets est la masse en $k$ d’une loi géométrique de paramètre $1-r$. Dans la somme qui définit $\mathbb E(X)$, la valeur 0 ne contribue pas. On obtient donc $1-r$ fois l’espérance de cette loi, soit $(1-r)/(1-r)=1$.

### Q15
> [!INDICATION]
> Quel coefficient binomial permet d’écrire le produit de deux entiers consécutifs ? Reprendre le calcul du moment correspondant en Q9.

#### Solution

Si $X$ prend la valeur 0 ou 1, le produit $X(X-1)$ est nul. Pour $k\geq2$, on peut remplacer $k(k-1)$ par $2\binom{k}{2}$. On obtient donc une somme de rang 2 :
$$
\begin{aligned}
\mathbb E\big(X(X-1)\big)
&=C\sum_{k=2}^{\infty}k(k-1)r^k\\
&=2C S_2(r)\\
&=\frac{2Cr^2}{(1-r)^3}.
\end{aligned}
$$
La convergence est assurée par $r<1$. Pour le calcul numérique, on peut isoler $Cr/(1-r)^2$, égal à 1 d’après Q14. Il reste $2r/(1-r)$, soit
$$\boxed{\mathbb E\big(X(X-1)\big)=\frac53.}$$

### Q16
> [!INDICATION]
> Revenir d’abord au second moment ordinaire ; celui-ci et la variance ne sont pas la même quantité.

#### Solution

L’égalité $X^2=X(X-1)+X$ fait apparaître deux variables d’espérances finies d’après Q14 et Q15. Ainsi $\mathbb E(X^2)$ existe et vaut $5/3+1$, soit $8/3$. On peut alors appliquer la formule de la variance :
$$
\begin{aligned}
\operatorname{V}(X)
&=\mathbb E(X^2)-\mathbb E(X)^2\\
&=\frac83-1\\
&=\frac53.
\end{aligned}
$$
Ici, la variance et le moment factoriel d’ordre deux ont la même valeur parce que $\mathbb E(X)=1$ ; ce n’est pas une identité générale.

## Partie II — Séries de Fourier et équation de la chaleur

La période est 2 : le mode d’indice $n$ a donc pour pulsation $\omega_n=n\pi$. Dans la convention de l’énoncé, $a_0$ est déjà la moyenne de la fonction ; les autres coefficients sont les intégrales sur $[-1,1]$ contre le cosinus ou le sinus correspondant.

## II.A — Propriétés des coefficients de Fourier

### Q17
> [!INDICATION]
> Examiner la parité de l’intégrande complet sur l’intervalle symétrique, plutôt que celle de $F$ seule.

#### Solution

Le sinus est impair. Si $F$ est paire, le produit $F(t)\sin(n\pi t)$ est impair. Ses intégrales sur $[-1,0]$ et $[0,1]$ se compensent. Cela donne **$b_n(F)=0$ pour $n\geq1$.**

Le cosinus est pair. Si $F$ est impaire, le produit $F(t)\cos(n\pi t)$ est impair et son intégrale est nulle. Il reste à traiter le coefficient constant : l’intégrale de $F$ est nulle pour la même raison. Ainsi **$a_n(F)=0$ pour tout $n\geq0$.**

### Q18
> [!INDICATION]
> Dériver l’identité de parité. Quel facteur provient de la dérivation de l’argument $-x$ ?

#### Solution

Si $F$ est paire, l’égalité $F(-x)=F(x)$ donne par dérivation $-F'(-x)=F'(x)$. C’est la définition de l’imparité de $F'$.

Si $F$ est impaire, on part de $F(-x)=-F(x)$. La dérivation donne $-F'(-x)=-F'(x)$, donc $F'$ est paire. **Une dérivation inverse la parité ; deux dérivations la rétablissent.**

### Q19
> [!INDICATION]
> Traiter à part la moyenne de la dérivée. Pour les autres coefficients, intégrer par parties en gardant les crochets aux bornes jusqu’à leur évaluation.

#### Solution

L’intervalle $[-1,1]$ couvre une période entière. Par le théorème fondamental de l’analyse et la périodicité,
$$
\begin{aligned}
a_0(F')&=\tfrac12\big(F(1)-F(-1)\big)\\
&=0.
\end{aligned}
$$
Pour le cosinus, l’intégration par parties transfère la dérivation de $F$ au cosinus. Avec $\omega_n=n\pi$, cela donne
$$
a_n(F')=[F(t)\cos(\omega_n t)]_{-1}^1
+\omega_n\int_{-1}^1 F(t)\sin(\omega_n t)\,\mathrm dt.
$$
Les cosinus aux deux bornes valent $(-1)^n$ ; le crochet est nul car $F(1)=F(-1)$. Ainsi **$a_n(F')=\omega_n b_n(F)$.**

Dans le calcul du coefficient de sinus, la dérivée du sinus est positive devant le cosinus :
$$
b_n(F')=[F(t)\sin(\omega_n t)]_{-1}^1
-\omega_n\int_{-1}^1 F(t)\cos(\omega_n t)\,\mathrm dt.
$$
Cette fois, ce sont les sinus qui sont nuls aux bornes. On obtient **$b_n(F')=-\omega_n a_n(F)$.**

> [!METHODE]
> Pour contrôler les signes, prendre une seule fonction $\sin(n\pi x)$ : sa dérivée a un coefficient de cosinus positif. Pour $\cos(n\pi x)$, le coefficient de sinus de la dérivée est négatif.

### Q20
> [!INDICATION]
> À quelle fonction appliquer le rappel ii) pour faire apparaître un facteur $n$ dans chacun des coefficients avant de l’élever au carré ?

#### Solution

La relation $F(x+2)=F(x)$ se dérive : $F'$ est donc 2-périodique. Elle est aussi continue, car $F$ est de classe $C^1$. On peut lui appliquer le rappel ii), qui assure la convergence de la somme des carrés de ses coefficients. D’après Q19, son terme de rang $n\geq1$ est
$$
a_n(F')^2+b_n(F')^2=\pi^2 n^2\big(b_n(F)^2+a_n(F)^2\big).
$$
Diviser par la constante $\pi^2$ ne change pas la nature de la série. Chacune des deux contributions est positive ou nulle et majorée par leur somme. **Les séries des $n^2 a_n(F)^2$ et des $n^2 b_n(F)^2$ convergent donc séparément.**

### Q21
> [!INDICATION]
> Suivre d’abord la parité lors de trois dérivations, puis appliquer Q19 au seul type de coefficient non constant qui reste à calculer.

#### Solution

Maintenant $F$ est impaire et de classe $C^3$. Successivement, $F'$ est paire, $F''$ impaire et $F^{(3)}$ paire. D’après Q17, **$b_n(F^{(3)})=0$ pour tout $n\geq1$.** Le coefficient constant est également nul : $F^{(3)}$ est la dérivée de $F''$, périodique, donc **$a_0(F^{(3)})=0$.**

Pour $n\geq1$, suivons le coefficient de sinus de $F$ :
$$
\begin{aligned}
a_n(F')&=\omega_n b_n(F),\\
b_n(F'')&=-\omega_n a_n(F'),\\
a_n(F^{(3)})&=\omega_n b_n(F'').
\end{aligned}
$$
En reportant à chaque ligne le résultat de la précédente,
$$\boxed{a_n(F^{(3)})=-(n\pi)^3 b_n(F).}$$

> [!PIEGE]
> La parité de $F^{(3)}$ ne permet pas d’annuler sa moyenne. Cette annulation vient du fait qu’on intègre une dérivée sur une période.

### Q22
> [!INDICATION]
> Repérer, parmi les coefficients calculés en Q21, celui dont le carré contient le poids demandé.

#### Solution

La dérivée troisième est continue et 2-périodique : ses coefficients sont de carrés sommables par le rappel ii). Pour tout $n\geq1$, Q21 donne
$$
n^6 b_n(F)^2=\frac{a_n(F^{(3)})^2}{\pi^6}.
$$
Le facteur $1/\pi^6$ étant constant, **la série $\sum_{n\geq1}n^6 b_n(F)^2$ converge.** Il suffit ici de connaître la convergence du rappel ii), sans calculer la somme des carrés.

### Q23
> [!INDICATION]
> Chercher un carré dont le développement fasse apparaître le produit des deux valeurs absolues.

#### Solution

Pour tous réels $a$ et $b$, le carré de $|a|-|b|$ est positif ou nul. En le développant,
$$
a^2-2|a||b|+b^2\geq0.
$$
On isole le terme croisé :
$$\boxed{|a||b|\leq\tfrac12(a^2+b^2).}$$
Il y a égalité exactement lorsque $|a|=|b|$.

### Q24
> [!INDICATION]
> Choisir les facteurs du produit en partant des deux carrés que l’on souhaite obtenir au membre de droite.

#### Solution

Le premier carré doit être $n^6 b_n(F)^2$ : on choisit donc $a=n^3 b_n(F)$. Le second doit être $1/n^2$, d’où le choix $b=1/n$, possible puisque $n\geq1$. Le produit de leurs valeurs absolues vaut bien $n^2|b_n(F)|$. Q23 donne alors
$$\boxed{n^2|b_n(F)|\leq\frac12\left(n^6 b_n(F)^2+\frac1{n^2}\right).}$$

### Q25
> [!INDICATION]
> Quelle est la nature de chacune des deux séries figurant dans le majorant ? Observer que la comparaison porte sur une valeur absolue.

#### Solution

La première série du majorant converge par Q22 ; la seconde est une série de Riemann d’exposant 2. Le majorant est donc sommable. Par le théorème de comparaison pour les séries à termes positifs, $\sum n^2|b_n(F)|$ est convergente. On a prouvé plus que la convergence simple : **$\sum n^2 b_n(F)$ converge absolument.**

> [!METHODE]
> Cette conclusion sert aussi pour une série de fonctions : multiplier chaque terme par $\sin(n\pi x)$ ne fait pas augmenter sa valeur absolue. Le même majorant, indépendant de $x$, contrôle alors les restes de la série pour tous les $x$ à la fois.

## II.B — Un problème de prolongement

L’objectif est de partir d’un profil défini seulement sur la barre, donc sur $[0,1]$, et de fabriquer une fonction à laquelle appliquer les résultats de Fourier de la partie précédente.

### Q26
> [!INDICATION]
> Que doit valoir le prolongement sur $[-1,0]$ s’il est impair ? Une fois ce choix fait, quelle longueur d’intervalle a-t-on couverte ?

> [!INDICATION]
> Vérifier les points où deux prescriptions peuvent se rencontrer : le centre du motif et les extrémités de deux motifs consécutifs.

#### Solution

**Construction.** Pour $0\leq x\leq1$, on pose $H(x)=f(x)$. Pour $-1\leq x<0$, on pose $H(x)=-f(-x)$. La valeur $f(0)=0$ est compatible avec l’imparité en 0. Les deux extrémités du motif valent zéro puisque $f(1)=0$.

Écrivons un réel quelconque sous la forme $x=2m+s$, avec $m\in\mathbb Z$ et $s\in[-1,1]$. Posons $F(x)=H(s)$. Si deux écritures sont possibles, leurs restes sont $1$ et $-1$, qui donnent la même valeur. La fonction est donc définie partout.

Ajouter 2 à $x$ ne change pas la valeur. Pour $-x$, on peut choisir le reste $-s$, et $H(-s)=-H(s)$. Le prolongement a donc les deux propriétés requises.

**Unicité.** Deux prolongements admissibles coïncident sur $[0,1]$ avec $f$, puis sur $[-1,0]$ par imparité, puis sur toute la droite par périodicité. **Il y a exactement un prolongement.**

### Q27
> [!INDICATION]
> Traduire l’imparité en une transformation de points $(x,y)$ ; traduire ensuite la périodicité.

#### Solution

À chaque point $(x,f(x))$ de l’arc initial, on adjoint le point $(-x,-f(x))$. Il s’agit d’une **symétrie centrale de centre $(0,0)$**, c’est-à-dire d’un demi-tour, et non d’une réflexion par rapport à l’axe des ordonnées. L’arc initial et son image forment le motif sur $[-1,1]$.

On reporte ensuite **le motif entier par les translations de vecteurs $(2m,0)$**, pour tous les entiers relatifs $m$. Ces copies couvrent la droite sans ambiguïté puisque les extrémités des arcs qui se rejoignent sont à la même hauteur.

### Q28
> [!INDICATION]
> Sous un demi-tour centré au point de raccord, que devient la droite portant une demi-tangente ?

> [!INDICATION]
> Près de l’abscisse 1, composer la symétrie de Q27 avec une translation d’une période. Transporter ensuite le résultat à l’abscisse $-1$.

#### Solution

Comme $f$ est de classe $C^1$ sur $[0,1]$, l’arc initial possède des demi-tangentes à ses extrémités. Leurs pentes sont $f'(0)$ et $f'(1)$, avec les dérivées prises du côté intérieur à l’intervalle.

- **À l’abscisse 0**, le demi-tour autour de l’origine fournit la demi-tangente de gauche à partir de celle de droite. Toute droite passant par le centre du demi-tour est conservée : les deux demi-tangentes sont donc sur la même droite, de pente $f'(0)$.
- **À l’abscisse 1**, l’application $(x,y)\mapsto(2-x,-y)$ envoie l’arc de gauche sur celui de droite. C’est le demi-tour de centre $(1,0)$. Il conserve de même la droite portant la demi-tangente de pente $f'(1)$.
- **À l’abscisse $-1$**, la translation de vecteur $(-2,0)$ envoie le raccord en 1 sur le raccord en $-1$ sans modifier la pente.

En 0, la pente est donc **$f'(0)$**. En 1 et en $-1$, elle vaut **$f'(1)$**. Aucune de ces pentes n’a besoin d’être nulle.

## II.C — L’équation de la chaleur

On distingue le **profil spatial** $g_t:x\mapsto u(t,x)$, à temps fixé, et l’**évolution temporelle** $h_x:t\mapsto u(t,x)$, à position fixée. L’équation de la chaleur relie une dérivée du second type à une dérivée seconde du premier.

### Q29
> [!INDICATION]
> Fixer l’abscisse à l’une des extrémités. Quelle fonction d’une seule variable décrit alors la condition au bord ?

#### Solution

À l’extrémité d’abscisse 0, la fonction $h_0:t\mapsto u(t,0)$ est constante, égale à 0 à tout instant. Sa dérivée est donc nulle. Le même raisonnement s’applique à $h_1:t\mapsto u(t,1)$. Ainsi,
$$\boxed{\partial_t u(t,a)=0\quad\text{pour }t\geq0\text{ et }a\in\{0,1\}.}$$
À l’instant initial, il s’agit de la dérivée à droite, puisque le temps est positif ou nul.

### Q30
> [!INDICATION]
> Aux coins du domaine, quelles informations fournissent respectivement la donnée initiale, l’équation de la chaleur et Q29 ?

#### Solution

Choisissons $a=0$ ou $a=1$. À l’instant 0, le profil spatial est $f$, donc sa dérivée seconde en $a$ est $f''(a)$, avec les dérivées prises du côté de la barre. Or l’équation de la chaleur est imposée sur tout $\Delta$, y compris au point $(0,a)$. On a donc
$$
\begin{aligned}
f''(a)&=\partial_x^2u(0,a)\\
&=\partial_tu(0,a)\\
&=0.
\end{aligned}
$$
Les deux valeurs demandées sont **$f''(0)=f''(1)=0$.**

> [!PIEGE]
> On ne déduit pas ces deux annulations des seules valeurs $f(0)$ et $f(1)$. C’est l’équation aux extrémités, jointe au fait que leur température reste constante dans le temps, qui les impose. Il s’agit d’une condition de compatibilité de la donnée initiale.

### Q31
> [!INDICATION]
> Séparer la construction du prolongement et la justification de sa régularité aux raccords. Quels résultats de II.B traitent ces deux points ?

#### Solution

Les températures aux extrémités à l’instant 0 imposent $f(0)=f(1)=0$. La fonction $f$ satisfait donc les conditions de Q26, qui construit le prolongement impair et 2-périodique et en établit l’unicité.

Il reste la classe $C^3$ aux points de raccord. Par hypothèse, $f$ est de classe $C^3$ sur $[0,1]$, et Q30 assure l’annulation de ses dérivées secondes aux deux extrémités. Le résultat admis à la fin de II.B s’applique. **Le prolongement unique $F$ est de classe $C^3$ sur toute la droite.**

### Q32
> [!INDICATION]
> Refaire le test de Q31, mais pour le profil à un instant $t$ fixé. Quelle relation remplace le calcul de $f''$ aux bords ?

#### Solution

Fixons un instant $t\geq0$. La régularité demandée à la solution donne directement $g_t\in C^3([0,1])$. Les conditions aux extrémités donnent $g_t(0)=g_t(1)=0$. Pour la condition portant sur la dérivée seconde, on utilise l’équation puis Q29 : pour $a\in\{0,1\}$,
$$
\begin{aligned}
g_t''(a)&=\partial_x^2u(t,a)\\
&=\partial_tu(t,a)\\
&=0.
\end{aligned}
$$
Toutes les hypothèses de II.B sont réunies pour $g_t$. **Il existe donc un unique prolongement $G_t$ impair, 2-périodique et de classe $C^3$ sur $\mathbb R$.** Le raisonnement porte sur un profil à la fois et ne demande pas de dériver le prolongement par rapport au temps.

### Q33
> [!INDICATION]
> Quel rappel permet d’identifier une fonction à la somme de sa série de Fourier ? Que reste-t-il de cette série pour le prolongement choisi ?

#### Solution

La fonction $G_t$ est continue et de classe $C^1$ sur $\mathbb R$. Elle satisfait en particulier l’hypothèse « continue et $C^1$ par morceaux » du rappel iii). La somme de sa série de Fourier coïncide donc avec elle en **tout** point.

La moyenne et tous les coefficients de cosinus sont nuls par imparité. En choisissant pour $\beta_n(t)$ le coefficient de sinus $b_n(G_t)$, on obtient
$$\boxed{G_t(x)=\sum_{n=1}^{\infty}\beta_n(t)\sin(n\pi x)\qquad(x\in\mathbb R).}$$
C’est le choix du prolongement impair qui rend le développement compatible, terme par terme, avec les valeurs nulles aux deux extrémités de la barre.

### Q34
> [!INDICATION]
> Comparer $G_0$ et $F$ sur $[0,1]$ puis invoquer la propriété caractéristique de leurs prolongements.

#### Solution

Le profil $g_0$ est précisément la donnée initiale $f$. Les fonctions $G_0$ et $F$ en sont deux prolongements impairs et 2-périodiques ; elles sont donc identiques. Par définition du coefficient de Fourier pour la période 2,
$$\boxed{\beta_n(0)=b_n(F)=\int_{-1}^1 F(s)\sin(n\pi s)\,\mathrm ds.}$$
Si l’on dispose seulement de $f$ sur la barre, on peut utiliser la parité : le produit de deux fonctions impaires est pair. Ainsi,
$$
\beta_n(0)=2\int_0^1 f(s)\sin(n\pi s)\,\mathrm ds.
$$

### Q35
> [!INDICATION]
> Plutôt que de dériver une série, partir de la fonction déjà dérivée. Quelle est sa classe ? Comment calculer ses propres coefficients de Fourier ?

#### Solution

Comme $G_t$ est de classe $C^3$, sa dérivée seconde est de classe $C^1$. Elle reste 2-périodique et est impaire puisque deux dérivations rétablissent la parité initiale. Le rappel iii) assure que $G_t''$ est égale en tout point à la somme de sa propre série de Fourier, où seuls les sinus subsistent.

Pour $n\geq1$, deux applications de Q19 donnent
$$
\begin{aligned}
b_n(G_t'')&=-\omega_n a_n(G_t')\\
&=-\omega_n^2 b_n(G_t)\\
&=-(n\pi)^2\beta_n(t).
\end{aligned}
$$
En insérant ces coefficients dans la série de $G_t''$, on trouve
$$\boxed{G_t''(x)=-\pi^2\sum_{n=1}^{\infty}n^2\beta_n(t)\sin(n\pi x).}$$

> [!METHODE]
> Cette preuve évite toute dérivation terme à terme non justifiée. Elle repose sur deux résultats distincts : le calcul des coefficients de la dérivée, puis le théorème qui identifie la série de cette dérivée à la fonction.

### Q36
> [!INDICATION]
> Écrire les deux membres de l’équation de la chaleur à l’aide des représentations disponibles. Sur quel domaine sait-on que $U$ et $u$ coïncident ?

#### Solution

Sur la barre, $G_t$ prolonge le profil $g_t$. On a donc $U(t,x)=u(t,x)$ sur $\Delta$. À $x$ fixé dans $[0,1]$, l’égalité est vraie à tout instant. On peut employer la représentation admise de $\partial_t U$ pour $\partial_t u$. À temps fixé, la dérivée spatiale seconde de $u$ sur $[0,1]$ est représentée par $G_t''$, calculée en Q35.

En substituant ces deux expressions dans $\partial_tu=\partial_x^2u$, on trouve sur $\Delta$ :
$$\boxed{\sum_{n=1}^{\infty}\beta_n'(t)\sin(n\pi x)=-\pi^2\sum_{n=1}^{\infty}n^2\beta_n(t)\sin(n\pi x).}$$

> [!METHODE]
> L’identification des coefficients est admise pour la suite. Pour la retrouver, fixons $t$ et posons $d_n=\beta_n'(t)+n^2\pi^2\beta_n(t)$. La série $\sum |d_n|$ converge d’après l’énoncé et Q25 appliquée à $G_t$. L’égalité de Q36 dit que la série des $d_n\sin(n\pi x)$ a une somme nulle sur $[0,1]$.
>
> Sa somme partielle $S_N(x)=\sum_{n=1}^N d_n\sin(n\pi x)$ est donc, en valeur absolue, majorée par $\sum_{n>N}|d_n|$. Pour $N\geq m\geq1$, multiplions la somme partielle par $\sin(m\pi x)$ et intégrons sur $[0,1]$. Par orthogonalité des sinus, seul le terme d’indice $m$ contribue. On en déduit
> $$
> \begin{aligned}
> \frac{|d_m|}{2}&=\left|\int_0^1 S_N(x)\sin(m\pi x)\,\mathrm dx\right|\\
> &\leq\sum_{n>N}|d_n|.
> \end{aligned}
> $$
> Le reste tend vers 0 quand $N$ tend vers l’infini, donc $d_m=0$.

### Q37
> [!INDICATION]
> Chercher un facteur qui transforme le membre de gauche de l’équation en dérivée d’un produit.

#### Solution

Fixons l’indice $n\geq1$. En multipliant l’équation par $e^{n^2\pi^2t}$, on reconnaît la dérivée de $e^{n^2\pi^2t}y(t)$. La fonction $y$ est solution si et seulement si ce produit est constant sur $[0,+\infty[$. Les solutions sont donc
$$\boxed{y(t)=C e^{-n^2\pi^2t},\qquad C\in\mathbb R.}$$
La constante est $y(0)$ ; le choix $C=0$ inclut la solution nulle.

### Q38
> [!INDICATION]
> Quelle donnée détermine la constante de Q37 pour chaque indice $n$ ? Revenir ensuite du coefficient au profil spatial.

#### Solution

L’identification admise après Q36 assure que $\beta_n'+n^2\pi^2\beta_n=0$. La constante de Q37 est donc propre au mode $n$ ; sa valeur est $\beta_n(0)$, calculée à partir de la donnée initiale en Q34. Il en résulte
$$
\beta_n(t)=b_n(F)e^{-n^2\pi^2t}.
$$
En reportant dans le développement de $G_t$ et en se limitant aux abscisses de la barre, on obtient l’expression cherchée :
$$\boxed{u(t,x)=\sum_{n=1}^{\infty}b_n(F)e^{-n^2\pi^2t}\sin(n\pi x),\qquad (t,x)\in\Delta.}$$

Deux vérifications permettent de relire la formule. Aux extrémités, chaque sinus est nul, quel que soit l’instant. À $t=0$, chaque exponentielle vaut 1 : on retrouve la série de Fourier de $F$, donc le profil $f$ sur la barre. Le signe négatif dans l’exponentielle traduit l’atténuation des modes, d’autant plus rapide que $n$ est grand. Le raisonnement détermine la seule solution possible ; la preuve complète que la série possède toutes les régularités demandées ne fait pas partie de la question.

## Bilan

- **Passer d’une série à une autre.** La dérivation fait apparaître un facteur $n$ ; l’identité de Pascal relie deux rangs binomiaux. Dans les deux cas, contrôler le premier terme après l’opération évite de perdre un facteur $x$ ou une masse de probabilité.
- **Conditionner sur la taille de l’expérience.** À taille donnée, $X$ est binomiale ; sans conditionnement, elle ne l’est pas. La somme sur les tailles admissibles explique à la fois la raison géométrique pour $k\geq1$ et le traitement séparé de $k=0$.
- **Relier régularité et coefficients.** Chaque dérivation introduit un facteur $n\pi$ dans les coefficients de Fourier. Appliquer la sommabilité des carrés à la fonction dérivée fournit donc une information plus forte sur les coefficients de la fonction de départ.
- **Résoudre la chaleur mode par mode.** Le prolongement impair adapte les sinus aux bords nuls. La dérivée seconde spatiale multiplie le mode $n$ par $-(n\pi)^2$ ; l’équation aux dérivées partielles devient alors une équation différentielle pour chaque amplitude. Sa valeur initiale est le coefficient de Fourier du profil initial, non une constante commune à tous les modes.
