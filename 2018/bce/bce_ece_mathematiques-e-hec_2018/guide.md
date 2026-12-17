# BCE ECE — Mathématiques E (HEC) 2018 · Corrigé guidé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | GPT-6.2 Astra | max · vitesse non renseignée | non renseignée | — |

## Présentation du sujet

Deux questions donnent son unité à cette épreuve de quatre heures, sans calculatrice : *que peut-on déduire d’une suite de rangs ?* et *que peut-on déduire de lois de Bernoulli identiques sans supposer l’indépendance ?*

- **Exercice, questions 1 à 5.** Le calcul sur une matrice sert d’exemple pour le théorème du rang. Le passage délicat consiste ensuite à lire un vecteur d’effectifs comme une partition d’entier. Une bijection entre partitions explique les trois branches d’un programme Scilab.
- **Problème, partie I, questions 1 à 3.** Les covariances déterminent la variance d’une somme. Quand cette variance s’annule, on peut parfois décrire toute la loi du vecteur.
- **Parties II et III, questions 4 à 10.** Deux identités d’intégrales suffisent pour construire les lois bêta-binomiales. Avec deux variables seulement, un tableau de quatre probabilités permet ensuite de calculer les marginales, d’écrire une simulation et de choisir ses paramètres.

**Gestion du temps possible :** 75 minutes pour l’exercice, 40 pour la partie I du problème, 65 pour la partie II, 45 pour la partie III et 15 pour la relecture. La bijection de l’exercice ne doit pas bloquer l’accès au code : la récurrence à programmer est donnée dans l’énoncé. De même, les parties II et III du problème ne nécessitent pas d’avoir résolu la partie I. Les calculs de rang de l’exercice et la convergence de l’intégrale au début de la partie II sont de bons points d’entrée.

## Exercice

On part d’un endomorphisme $f$ de $\mathbb R^n$ tel que $f^n=0$. Pour comprendre comment ses images successives se réduisent, il est utile de suivre d’abord quelques vecteurs plutôt que de multiplier des matrices entières.

### Q1
> [!INDICATION]
> **a)** Lire la diagonale. Quelle serait la matrice diagonale d’un endomorphisme diagonalisable ayant ce seul spectre ?

> [!INDICATION]
> **b) et c)** Lire les images des vecteurs de base dans les colonnes. Suivre en particulier $e_4$ sous les itérations de $M$, puis appliquer un éventuel polynôme annulateur à ce même vecteur.

#### Solution

**a)** La matrice est

$$M=\begin{pmatrix}0&0&0&0\\0&0&1&0\\0&0&0&1\\0&0&0&0\end{pmatrix}.$$

Elle est triangulaire ; ses valeurs propres sont ses coefficients diagonaux. Ainsi **$\operatorname{Sp}(M)=\{0\}$**. Si une base de diagonalisation existait, $M$ serait semblable à la matrice nulle. Or tout changement de base laisse la matrice nulle inchangée, tandis que $M$ a des coefficients non nuls. **Elle n’est donc pas diagonalisable.**

**b)** Les vecteurs $e_1,e_2$ ont une image nulle. Les deux autres donnent la chaîne

$$e_4\ \longmapsto\ e_3\ \longmapsto\ e_2\ \longmapsto\ 0.$$

Les images non nulles des vecteurs de base par $M$ sont donc $e_3,e_2$, indépendants. À la deuxième itération, seul $e_4$ a une image non nulle, à savoir $e_2$. D’où **$\operatorname{rg}M=2$ et $\operatorname{rg}M^2=1$**. À la troisième itération, tous les vecteurs de base ont une image nulle.

**c)** Écrivons $A(X)=aX^3+bX^2+cX+d$ avec $a\ne 0$. Comme $M^3=0$, l’égalité $A(M)=0$ entraînerait

$$b e_2+c e_3+d e_4=0$$

en évaluant en $e_4$. Ces trois vecteurs appartiennent à une base, donc $b,c,d$ sont nuls. Dans l’autre sens, $aM^3=0$ quel que soit $a$. **Les annulateurs de degré exactement 3 sont les $aX^3$ pour $a\ne 0$.**

> [!METHODE]
> Tester une égalité d’endomorphismes sur un vecteur bien choisi peut donner plusieurs équations scalaires à la fois : ici, les itérés non nuls de $e_4$ sont indépendants. Pour la réciproque, on vérifie bien l’annulation sur l’espace entier.

### Q2
> [!INDICATION]
> **a) et b)** Identifier le domaine, l’image et le noyau de $g_j$. Dans le théorème du rang, de quel espace prend-on la dimension au départ ?

> [!INDICATION]
> **c)** Pour comparer deux pertes de rang, chercher une inclusion entre les noyaux des deux restrictions. Écrire $f^{j+1}$ en appliquant d’abord $f$, puis $f^j$.

#### Solution

**a)** Par définition, $F_j$ est l’ensemble des vecteurs qu’on obtient après $j$ applications de $f$. Au départ, $f^0$ est l’identité, donc $F_0=\mathbb R^n$. À l’étape $n$, on ne peut obtenir que le vecteur nul. Ainsi **$(r_0,r_n)=(n,0)$**.

**b) (i)** Appliquer $g_j$, c’est appliquer $f$ à un vecteur qui a déjà la forme $f^j(x)$. Tous ces vecteurs et eux seuls sont autorisés au départ de $g_j$. Son image est donc exactement $F_{j+1}$, et **son rang est $r_{j+1}$**.

**(ii)** Un vecteur appartient au noyau de $g_j$ s’il appartient à son domaine $F_j$ et si $f$ l’annule. Le théorème du rang donne alors

$$\begin{aligned}
\dim F_j&=\dim\ker g_j+\operatorname{rg}g_j\\
&=\dim(F_j\cap\ker f)+r_{j+1}.
\end{aligned}$$

Ainsi **$r_j-r_{j+1}=\dim(F_j\cap\ker f)$**.

**c)** Tout vecteur de $F_{j+1}$ s’écrit $f^j(f(x))$ et appartient donc à $F_j$. En intersectant chaque espace avec le même noyau $\ker f$, on conserve ces inclusions. Les dimensions des intersections décroissent au sens large. La première est au plus $n$, la dernière est au moins nulle, d’où

$$\boxed{n\ge r_0-r_1\ge r_1-r_2\ge\cdots\ge r_{n-1}-r_n\ge 0}.$$

> [!PIEGE]
> La décroissance des rangs explique que les différences soient positives ou nulles. Elle n’explique pas que ces différences elles-mêmes décroissent. C’est l’interprétation comme dimensions d’intersections qui apporte ce second résultat.

### Q3
> [!INDICATION]
> **a)** Reconstituer la somme des chutes de rang à partir de leurs effectifs. Calculer ensuite la même somme sans regrouper les termes.

> [!INDICATION]
> **b) (i) et (ii)** Distinguer trois listes : les rangs, les chutes de rang et les nombres d’occurrences de ces chutes. Pour énumérer $P(4)$, classer les possibilités selon la plus grande part utilisée.

> [!INDICATION]
> **b) (iii)** Fabriquer des exemples sur la base canonique : on peut envoyer chaque vecteur d’une chaîne sur son prédécesseur et annuler le premier. Essayer plusieurs longueurs de chaînes, dont la somme vaut 4.

#### Solution

**a)** Notons $d_j=r_j-r_{j+1}$. D’après la question 2, toutes les valeurs de $d_j$ appartiennent à $\{0,\ldots,n\}$. Dans la somme des $d_j$, la valeur $i$ contribue pour $i x_i$. Il n’est donc pas nécessaire de connaître l’effectif des zéros. Or

$$\begin{aligned}
\sum_{i=1}^n i x_i&=\sum_{j=0}^{n-1}(r_j-r_{j+1})\\
&=r_0-r_n\\
&=n.
\end{aligned}$$

C’est précisément la condition d’appartenance à $P(n)$ pour le $n$-uplet d’entiers naturels $(x_1,\ldots,x_n)$.

**b) (i)** Il faut inclure le rang de l’identité au début et le rang de $M^4$ à la fin. La liste $(4,2,1,0,0)$ donne les différences $(2,1,1,0)$. On compte deux fois la valeur 1, une fois la valeur 2 et aucune fois les valeurs 3 et 4. Ainsi **$(x_1,x_2,x_3,x_4)=(2,1,0,0)$**.

**(ii)** La coordonnée $x_i$ indique combien de fois on utilise la part $i$ pour former 4. Les possibilités avec une part de taille au moins 3 sont $4$ et $3+1$. Sans part de taille 3 ou 4, il peut y avoir deux, une ou aucune part de taille 2 : cela donne $2+2$, $2+1+1$ et $1+1+1+1$. Par conséquent,

$$P(4)=\{(0,0,0,1),(1,0,1,0),(0,2,0,0),(2,1,0,0),(4,0,0,0)\}.$$

On a bien **$p(4)=5$**.

**(iii)** Partageons les quatre vecteurs de base en chaînes. Sur une chaîne de longueur $m$, notée $(v_1,\ldots,v_m)$, on définit $f(v_1)=0$ et $f(v_h)=v_{h-1}$ pour $2\le h\le m$. Après $j$ applications, les vecteurs qui restent dans l’image de cette chaîne engendrent un espace de dimension $\max(m-j,0)$. La chaîne contribue donc pour une unité à $d_j$ si $j<m$, et pour zéro sinon. Les contributions des chaînes disjointes de vecteurs de base s’ajoutent.

| Longueurs des chaînes | Chutes $(d_0,d_1,d_2,d_3)$ | Effectifs $(x_1,x_2,x_3,x_4)$ |
|---|---|---|
| $4$ | $(1,1,1,1)$ | $(4,0,0,0)$ |
| $3,1$ | $(2,1,1,0)$ | $(2,1,0,0)$ |
| $2,2$ | $(2,2,0,0)$ | $(0,2,0,0)$ |
| $2,1,1$ | $(3,1,0,0)$ | $(1,0,1,0)$ |
| $1,1,1,1$ | $(4,0,0,0)$ | $(0,0,0,1)$ |

Par exemple, avec deux chaînes de longueur 2, on pose $f(e_2)=e_1$ et $f(e_4)=e_3$, les autres images étant nulles. L’image est de dimension 2 et le carré est nul : on perd deux dimensions à chacune des deux premières étapes. Le tableau réalise bien **tous les éléments de $P(4)$**, avec $f^4=0$ puisque aucune chaîne ne dépasse quatre vecteurs.

> [!PIEGE]
> $x_i$ n’est pas le nombre de chaînes de longueur $i$. Il compte les étapes auxquelles le rang **baisse de $i$**. Une seule chaîne de longueur 4 produit ainsi quatre baisses de 1.

### Q4
> [!INDICATION]
> **a)** Traduire les deux sommes $\sum i x_i$ et $\sum x_i$ : laquelle donne l’entier décomposé, laquelle compte les parts ?

> [!INDICATION]
> **b)** Écrire une partition en exactement $\ell$ parts comme une liste décroissante. Comment diminuer sa somme de $\ell$ en traitant toutes ses parts de la même façon ? Pour revenir en arrière, penser aux parts disparues.

> [!INDICATION]
> **c)** Séparer les partitions selon que la borne sur le nombre de parts est atteinte ou non. Examiner à part le cas où l’entier à décomposer est égal à cette borne.

#### Solution

**a) (i)** Une partition de $k>0$ doit comprendre au moins une part. Si elle en a au plus une, cette unique part vaut nécessairement $k$. Le vecteur des multiplicités a donc un 1 en dernière position et des zéros ailleurs :

$$\boxed{Q(1,k)=\{(0,\ldots,0,1)\}}.$$

Pour $k=1$, il s’agit du seul vecteur $(1)$.

**(ii)** Comme $i\ge 1$ et $x_i\ge 0$, le nombre de parts $\sum x_i$ est majoré par le poids $\sum i x_i$, qui vaut $k$. La contrainte « au plus $\ell$ parts » est donc automatique dès que $\ell\ge k$. Ainsi **$Q(\ell,k)=P(k)$**.

**b)** Partons d’une partition de $k$ en exactement $\ell$ parts positives rangées par ordre décroissant. Retrancher 1 à chacune laisse des entiers positifs ou nuls de somme $k-\ell$. Après suppression des zéros, il reste au plus $\ell$ parts ; comme $k>\ell$, la somme restante est strictement positive.

Réciproquement, partons d’une partition de $k-\ell$ en au plus $\ell$ parts. Complétons sa liste ordonnée par des zéros à droite pour obtenir exactement $\ell$ termes. En ajoutant 1 à chacun, on trouve $\ell$ parts positives de somme $k$. Le nombre de zéros à remettre est imposé : les deux transformations sont inverses. Par exemple, pour $(\ell,k)=(3,7)$, la partition $4+2+1$ devient $3+1$ ; la liste à utiliser au retour est $(3,1,0)$.

On a ainsi prouvé par bijection que **le nombre de partitions de $k$ en exactement $\ell$ parts est $q(\ell,k-\ell)$**.

**c) (i)** Les partitions en au plus $\ell$ parts se répartissent entre celles en au plus $\ell-1$ parts et celles en exactement $\ell$ parts. En additionnant les deux cardinaux, on obtient

$$\boxed{q(\ell,k)=q(\ell-1,k)+q(\ell,k-\ell)\quad(k>\ell\ge 2)}.$$

**(ii)** Pour $k=\ell$, atteindre $\ell$ parts positives impose que toutes soient égales à 1. Il y a une seule partition supplémentaire quand on passe de la borne $\ell-1$ à la borne $\ell$ :

$$\boxed{q(\ell,\ell)-q(\ell-1,\ell)=1}.$$

> [!METHODE]
> Pour justifier un dénombrement par transformation, décrire explicitement le retour. Ici, supprimer les parts nulles semblerait perdre une information ; c’est la longueur initiale fixée à $\ell$ qui permet de les rétablir.

### Q5
> [!INDICATION]
> **a) et b)** Repérer les trois régions de la matrice selon la position de la colonne par rapport à la ligne. Dans quelle région la borne sur le nombre de parts ne change-t-elle plus rien ?

> [!INDICATION]
> **c)** Sur la deuxième ligne, les valeurs vont par paires. Pour expliquer ce motif, décrire une partition à deux parts par la plus petite d’entre elles.

#### Solution

**a)** L’indice de ligne `L` est le nombre maximal de parts ; l’indice de colonne `K` est l’entier à décomposer. Si `K<L`, on a déjà autorisé au moins `K` parts à la ligne précédente. On **recopie la case du dessus**. Si `K==L`, on **ajoute 1 à la case du dessus**, pour la partition en unités. Si `K>L`, la récurrence de la question 4.c)(i) s’applique.

Voici la fonction complétée, avec les deux tests imbriqués du sujet :

```scilab
function q=qmatrix(n)
    q=ones(n,n);
    for L=2:n
        for K=2:n
            if (K<L) then
                q(L,K)=q(L-1,K);
            else
                if (K==L) then
                    q(L,K)=q(L-1,K)+1;
                else
                    q(L,K)=q(L-1,K)+q(L,K-L);
                end
            end
        end
    end
endfunction
```

La première ligne est correcte dès l’initialisation, car il n’y a qu’une partition en une part. La première colonne est également correcte, car l’entier 1 n’a qu’une partition. Dans la branche `K>L`, la case `q(L,K-L)` est à gauche de la case courante : elle a déjà été calculée.

**b)** Pour compter toutes les partitions de $n$, on peut autoriser jusqu’à $n$ parts. La réponse se lit donc en ligne $n$, colonne $n$ :

```scilab
n=input("Entier n >= 1 : ");
A=qmatrix(n);
disp(A(n,n));
```

**c)** La deuxième ligne donnée commence par $1,2,2,3,3,4,4,5,5$. On conjecture

$$\boxed{q(2,k)=1+\left\lfloor\frac{k}{2}\right\rfloor}.$$

Il y a toujours la partition réduite à $k$. Pour avoir deux parts, écrivons la plus petite $i$ et l’autre $k-i$. La contrainte est $1\le i\le k/2$. Chaque entier de cet intervalle donne une partition différente et toute partition à deux parts est obtenue. Cela prouve la formule, y compris pour $k=1$, où l’intervalle ne contient aucun entier.

> [!PIEGE]
> Sur la diagonale, la formule de la branche `K>L` demanderait une colonne d’indice zéro. La question 4.c)(ii) fournit précisément la valeur à utiliser sans accéder à cette colonne.

## Problème

On étudie maintenant $S_k=\sum_{i=1}^k X_i$, où chaque $X_i$ vaut 0 ou 1. Connaître les lois individuelles suffit pour l’espérance d’une telle somme, mais pas pour sa variance ni, en général, pour sa loi.

## Partie I. Valeurs possibles du coefficient de corrélation linéaire dans divers schémas de Bernoulli

**Rappel de cours.** Une variable de Bernoulli de paramètre $p$ a pour variance $\sigma^2=p(1-p)$. Ici $0<p<1$, donc on peut diviser par cette variance. Comme les écarts types sont égaux, la covariance de deux variables distinctes vaut $r\sigma^2$.

### Q1
> [!INDICATION]
> **a)** Dans le premier cas, la somme compte les succès d’épreuves indépendantes. Dans le second, exprimer toute la somme à l’aide d’une seule variable.

> [!INDICATION]
> **b) et c)** Développer la variance d’une somme en séparant les termes diagonaux des covariances. Compter les paires d’indices et exploiter le signe de la variance pour la somme complète.

#### Solution

**a) (i)** En cas d’indépendance, pour $i\ne j$ on a $\mathbb E(X_iX_j)=\mathbb E(X_i)\mathbb E(X_j)$ : la covariance est nulle et **$r=0$**. La somme compte les succès de $n$ épreuves de Bernoulli indépendantes de même paramètre. Elle suit donc **la loi binomiale $\mathcal B(n,p)$**, de masses

$$\mathbb P(S_n=h)=\binom nh p^h(1-p)^{n-h},\qquad 0\le h\le n.$$

Les variances s’ajoutent et **$\operatorname{Var}(S_n)=np(1-p)$**.

**(ii)** Si toutes les variables sont égales à $X_1$, la covariance de deux d’entre elles est la variance de $X_1$, donc **$r=1$**. Cette fois, $S_n=nX_1$. Elle ne prend que deux valeurs : **0 avec probabilité $1-p$, et $n$ avec probabilité $p$**. La multiplication d’une variable par $n$ multiplie sa variance par $n^2$, d’où **$\operatorname{Var}(S_n)=n^2p(1-p)$**.

**b)** Dans le développement de la variance de $S_k$, il y a $k$ variances. Pour chaque paire non ordonnée d’indices distincts, la covariance intervient deux fois. On a donc

$$\begin{aligned}
\operatorname{Var}(S_k)&=k\sigma^2+2\binom{k}{2}r\sigma^2\\
&=k\sigma^2\bigl(1+(k-1)r\bigr).
\end{aligned}$$

En remplaçant $\sigma^2$, cela donne **$kp(1-p)(1+(k-1)r)$**. Pour $k=1$, le terme de covariance disparaît comme il se doit.

**c)** Avec $k=n$, le facteur $np(1-p)$ est strictement positif. Il faut donc $1+(n-1)r\ge 0$, soit

$$\boxed{r\ge-\frac1{n-1}}.$$

> [!METHODE]
> Examiner le cas d’égalité dans une borne obtenue par positivité de la variance : cette borne est atteinte exactement quand $S_n$ est presque sûrement constante. Sa constante doit alors être son espérance $np$, et donc un entier. La borne n’est pas nécessairement atteignable pour tout $p$ fixé.

### Q2
> [!INDICATION]
> **a) et b)** Choisir comme inconnue la probabilité de deux succès. Les marginales étant fixées, cette seule inconnue détermine les quatre cases de la loi conjointe.

> [!INDICATION]
> **c)** Après avoir imposé la corrélation demandée, examiner les signes des probabilités des deux cases diagonales.

#### Solution

**a)** Notons $h=\mathbb P(X_1=1,X_2=1)$. Quand on enlève cette case à la probabilité marginale $p$, il reste $p-h$ pour chaque issue à un succès. La matrice des probabilités, lignes et colonnes classées dans l’ordre $0,1$, est donc

$$\begin{pmatrix}1-2p+h&p-h\\p-h&h\end{pmatrix}.$$

Le produit $X_1X_2$ vaut 1 uniquement dans la dernière case, d’où $\mathbb E(X_1X_2)=h$. Le coefficient de corrélation s’écrit

$$r=\frac{h-p^2}{p(1-p)}.$$

Imposer $r=-1$ équivaut à $h=p^2-p(1-p)$. Toutes les opérations sont réversibles car $p(1-p)>0$. Ainsi

$$\boxed{r=-1\ \Longleftrightarrow\ h=p(2p-1)}.$$

**b)** Pour $r=-1$, on remplace $h$ dans la première case et on factorise :

$$\begin{aligned}
\mathbb P(X_1=0,X_2=0)&=1-2p+p(2p-1)\\
&=(1-p)(1-2p).
\end{aligned}$$

**c)** La dernière case doit être positive ou nulle. Comme $p>0$, cela impose $2p-1\ge 0$. Pour la première case, comme $1-p>0$, il faut au contraire $1-2p\ge 0$. On obtient **$p=1/2$**. Les deux cases diagonales sont alors nulles : il y a **exactement un succès presque sûrement**. Les deux autres cases ont chacune pour probabilité $1/2$. Inversement, cette loi donne bien $r=-1$.

> [!PIEGE]
> Une valeur de $h$ obtenue par résolution algébrique ne définit pas nécessairement une loi de probabilité. Ici, c’est la non-négativité des cases, et non l’équation de corrélation seule, qui fixe $p$.

### Q3
> [!INDICATION]
> **a)** Prendre l’espérance puis la variance de la somme supposée constante. Ces deux opérations n’apportent pas la même information.

> [!INDICATION]
> **b)** Sur l’événement de probabilité 1 où la somme vaut 1, que sait-on de toutes les autres coordonnées dès que $X_i$ vaut 1 ?

#### Solution

**a)** Par linéarité, $\mathbb E(S_n)=np$, que les variables soient ou non indépendantes. La somme étant presque sûrement égale à 1, on obtient **$p=1/n$**. Sa variance est également nulle. La formule de la question 1.b), dont le facteur $np(1-p)$ n’est pas nul, impose **$r=-1/(n-1)$**.

**b)** Un vecteur qui n’a pas exactement un 1 est de probabilité nulle, car il ne satisfait pas la contrainte sur la somme. Pour chacun des autres vecteurs, notons $e_i$ celui qui a un 1 en position $i$. On a l’égalité d’événements

$$\{(X_1,\ldots,X_n)=e_i\}=\{X_i=1\}\cap\{S_n=1\}.$$

L’intersection avec un événement de probabilité 1 ne modifie pas la probabilité. Il vient donc **$\mathbb P((X_1,\ldots,X_n)=e_i)=1/n$** pour chacun des $n$ indices. On n’a pas supposé ces vecteurs équiprobables : on l’a déduit de la contrainte et des marginales.

## Partie II. Lois bêta-binomiales

On quitte le calcul des covariances. L’outil de cette partie est une intégrale dont on décale les deux paramètres. La formule d’incrément s’obtient sans connaître de valeur explicite de l’intégrale.

### Q4
> [!INDICATION]
> **a)** Près de 0, isoler le facteur qui a une limite finie non nulle et comparer l’autre à une puissance de référence.

> [!INDICATION]
> **b) et c)** Chercher une substitution qui échange les extrémités 0 et 1. L’effectuer sur les bornes tronquées avant de passer à la limite.

#### Solution

**a)** Pour $x,y$ réels, la fonction $t\mapsto t^{x-1}(1-t)^{y-1}$ est continue à l’intérieur de $]0,1[$. Sur la première moitié de l’intervalle, seul 0 peut poser problème. Comme $(1-t)^{y-1}$ tend vers 1 en 0,

$$t^{x-1}(1-t)^{y-1}\underset{t\to0^+}{\sim}t^{x-1}.$$

Les fonctions sont positives. On peut donc décider de la convergence par cet équivalent. Pour $x\ne 0$, une primitive de $t^{x-1}$ est $t^x/x$ ; pour $x=0$, c’est $\ln t$. **L’intégrale de 0 à $1/2$ converge exactement pour $x>0$**, sans condition sur $y$.

**b)** Posons $u=1-t$. À la borne de départ, $u=1/2$ ; à la borne d’arrivée, $u=\varepsilon$. Le signe de $dt=-du$ disparaît lorsqu’on rétablit l’ordre croissant des bornes :

$$\int_{1/2}^{1-\varepsilon} t^{x-1}(1-t)^{y-1}\,dt
=\int_{\varepsilon}^{1/2}u^{y-1}(1-u)^{x-1}\,du.$$

**c)** Quand $\varepsilon$ tend vers 0, le second membre relève de **a)** avec échange des paramètres. La condition au bord droit est donc $y>0$. En coupant l’intégrale en $1/2$, on obtient le critère complet :

$$\boxed{\int_0^1t^{x-1}(1-t)^{y-1}\,dt\ \text{converge si et seulement si }x>0\text{ et }y>0}.$$

> [!METHODE]
> Une intégrale impropre aux deux extrémités doit converger à chaque extrémité séparément. Une fois cette convergence acquise, la substitution $u=1-t$ sur l’intégrale entière donne aussi la symétrie $B(x,y)=B(y,x)$.

### Q5
> [!INDICATION]
> **a)** Dans l’intégrale de $B(x+1,y)$, choisir le facteur à dériver de façon à diminuer la puissance de $t$. Vérifier le terme de bord avant de le supprimer.

> [!INDICATION]
> **b)** Il manque une seconde équation entre les deux intégrales décalées. Pour l’obtenir, décomposer le facteur 1 dans l’intégrale non décalée.

#### Solution

**a)** On suppose désormais $x,y>0$. Dans $B(x+1,y)$, le facteur $t^x$ a pour dérivée $x t^{x-1}$, et le facteur $(1-t)^{y-1}$ a pour primitive $-(1-t)^y/y$. L’intégration par parties sur $[\delta,1-\eta]\subset ]0,1[$ fait apparaître le terme de bord

$$\left[-\frac1y t^x(1-t)^y\right]_{\delta}^{1-\eta}.$$

Quand $\delta$ et $\eta$ tendent vers 0, le facteur $t^x$ assure l’annulation à gauche et le facteur $(1-t)^y$ l’annulation à droite. Les intégrales restantes convergent d’après la question 4. On obtient

$$\begin{aligned}
B(x+1,y)&=\frac xy\int_0^1t^{x-1}(1-t)^y\,dt\\
&=\frac xy B(x,y+1).
\end{aligned}$$

**b)** Multiplions l’intégrande de $B(x,y)$ par $t+(1-t)$. Après distribution, le premier terme incrémente $x$, le second incrémente $y$. Ainsi

$$B(x,y)=B(x+1,y)+B(x,y+1).$$

En remplaçant $B(x+1,y)$ par l’expression obtenue en **a)**, le coefficient de $B(x,y+1)$ est $1+x/y$. En divisant, on trouve

$$\boxed{B(x,y+1)=\frac{y}{x+y}B(x,y)}.$$

On en déduit aussi la règle qui servira pour l’autre argument :

$$\boxed{B(x+1,y)=\frac{x}{x+y}B(x,y)}.$$

### Q6
> [!INDICATION]
> Choisir un chemin de $(x,y)$ à $(x+k,y+\ell-k)$ en n’augmentant qu’un paramètre à chaque étape.

> [!INDICATION]
> Écrire à part les facteurs du dénominateur. Quelle quantité augmente d’une unité à chacune des étapes, quel que soit le paramètre choisi ?

#### Solution

La notation $(z)^{[m]}$ désigne le produit de $m$ facteurs consécutifs commençant à $z$. Le produit à zéro facteur vaut 1.

Commençons par les $k$ incréments du premier argument. Lors de l’incrément de $x+i$ à $x+i+1$, la règle de la question 5 apporte le facteur $(x+i)/(x+y+i)$. Par multiplication,

$$B(x+k,y)=\frac{(x)^{[k]}}{(x+y)^{[k]}}B(x,y).$$

Fixons maintenant le premier argument à $x+k$. Pour augmenter le second argument de $y+j$ à $y+j+1$, le facteur est $(y+j)/(x+y+k+j)$. Après $\ell-k$ incréments,

$$B(x+k,y+\ell-k)=\frac{(y)^{[\ell-k]}}{(x+y+k)^{[\ell-k]}}B(x+k,y).$$

Le dénominateur de la première étape commence à $x+y$, et celui de la deuxième commence à $x+y+k$, exactement là où la première étape s’est arrêtée après $k$ facteurs. Leur produit est donc $(x+y)^{[\ell]}$. On conclut :

$$\boxed{B(x+k,y+\ell-k)=\frac{(x)^{[k]}(y)^{[\ell-k]}}{(x+y)^{[\ell]}}B(x,y)}.$$

Si $k=0$ ou $k=\ell$, une des étapes est vide. Pour $\ell=0$, les deux étapes sont vides et l’égalité reste vraie.

> [!PIEGE]
> Au deuxième stade, le premier argument n’est plus $x$ mais $x+k$. Recommencer le dénominateur à $x+y$ au lieu de $x+y+k$ ferait compter deux fois certains facteurs.

### Q7
> [!INDICATION]
> **a)** Remplacer le quotient de produits croissants par le quotient d’intégrales de la question 6. Après mise en facteur de ce qui ne dépend pas de $k$, reconnaître un binôme.

> [!INDICATION]
> **b) et c)** Pour les paramètres égaux à 1, écrire les produits sous forme de factorielles. Pour l’espérance, repartir de la somme intégrale de **a)** et absorber le facteur $k$ dans le coefficient binomial.

#### Solution

**a)** La question 6, avec $(x,y)=(a,b)$ et $\ell=n$, permet d’écrire

$$p_k=\binom nk\frac{B(a+k,b+n-k)}{B(a,b)}.$$

Le dénominateur est fini et strictement positif. Introduisons le poids normalisé

$$w(t)=\frac{t^{a-1}(1-t)^{b-1}}{B(a,b)},\qquad 0<t<1.$$

Son intégrale vaut 1. Dans l’intégrale du numérateur restent, en plus de ce poids, les facteurs $t^k$ et $(1-t)^{n-k}$. Par linéarité pour une somme finie,

$$\begin{aligned}
\sum_{k=0}^n p_k
&=\int_0^1 w(t)\sum_{k=0}^n\binom nk t^k(1-t)^{n-k}\,dt\\
&=\int_0^1 w(t)\bigl(t+(1-t)\bigr)^n\,dt\\
&=1.
\end{aligned}$$

Les $p_k$, déjà strictement positifs, définissent donc bien une loi.

**b)** Pour $a=b=1$, les deux produits du numérateur valent $k!$ et $(n-k)!$. Le dénominateur commence à 2 et s’arrête à $n+1$, donc vaut $(n+1)!$. La simplification par le coefficient binomial donne

$$p_k=\frac{n!}{(n+1)!}.$$

Cette masse ne dépend pas de $k$. **C’est la loi uniforme discrète sur les $n+1$ entiers de 0 à $n$**, de masse $1/(n+1)$ en chacun.

**c)** L’espérance est la somme des $k p_k$. Dans la représentation de **a)**, examinons d’abord la somme à $t$ fixé. Le terme $k=0$ est nul. Pour les autres, l’identité $k\binom nk=n\binom{n-1}{k-1}$ permet de sortir le facteur $nt$ :

$$\begin{aligned}
\sum_{k=1}^n k\binom nk t^k(1-t)^{n-k}
&=nt\sum_{j=0}^{n-1}\binom{n-1}{j}t^j(1-t)^{n-1-j}\\
&=nt.
\end{aligned}$$

On intègre cette quantité contre $w(t)$. Multiplier le poids par $t$ augmente de 1 le premier paramètre de l’intégrale bêta, d’où

$$\begin{aligned}
\mathbb E(S)&=n\int_0^1t w(t)\,dt\\
&=n\frac{B(a+1,b)}{B(a,b)}\\
&=\frac{na}{a+b}.
\end{aligned}$$

> [!METHODE]
> À $t$ fixé, les termes sous l’intégrale sont les masses d’une loi binomiale de paramètre $t$. Leur somme vaut 1 et leur moyenne vaut $nt$. L’intégration contre le même poids $w$ explique pourquoi les calculs de normalisation et d’espérance se ressemblent.

## Partie III. Un modèle possible dans le cas où $n=2$

Le point de départ est ici la probabilité d’un **couple ordonné** $(x_1,x_2)$. On va d’abord additionner ces probabilités pour obtenir des lois, puis les diviser pour obtenir des probabilités conditionnelles de simulation.

### Q8
> [!INDICATION]
> **a)** Dresser le tableau des quatre couples en utilisant la question 6 avec $\ell=2$. Pour trouver les marginales, additionner par ligne ou par colonne.

> [!INDICATION]
> **b) et c)** Pour la somme, regrouper les couples ayant le même nombre de succès. Pour le conditionnement, ne garder que la ligne compatible avec la condition et la renormaliser.

#### Solution

**a)** Posons $s=a+b$ et $D=s(s+1)$. Pour un couple fixé ayant $k=x_1+x_2$ succès, la probabilité donnée par le sujet devient

$$\frac{B(a+k,b+2-k)}{B(a,b)}=\frac{(a)^{[k]}(b)^{[2-k]}}{D}.$$

En plaçant $X_1$ en ligne et $X_2$ en colonne, dans l’ordre $0,1$ pour les deux indices, on obtient

$$\frac{1}{D}\begin{pmatrix}b(b+1)&ab\\ab&a(a+1)\end{pmatrix}.$$

La symétrie du tableau montre déjà que les marginales sont identiques. Pour trouver le paramètre, additionnons la ligne $X_1=1$ :

$$\begin{aligned}
\mathbb P(X_1=1)&=\frac{ab+a(a+1)}{s(s+1)}\\
&=\frac as.
\end{aligned}$$

Les variables ne prenant que les valeurs 0 et 1, ce calcul détermine leur loi : **elles sont toutes deux de Bernoulli de paramètre $a/(a+b)$**.

**b)** Pour $S_2=1$, il faut additionner les deux cases hors diagonale. Pour $S_2=0$ ou 2, il n’y a qu’une case à prendre. Autrement dit, pour chaque $k$ il y a $\binom 2k$ couples ordonnés de somme $k$, de même probabilité. Il vient

$$\boxed{\mathbb P(S_2=k)=\binom 2k\frac{(a)^{[k]}(b)^{[2-k]}}{(a+b)^{[2]}}\qquad(k\in\{0,1,2\}).}$$

Les trois valeurs sont effectivement prises avec probabilité positive puisque $a,b>0$. On reconnaît **$\mathbf B(2;a,b)$**.

**c)** L’événement conditionnant est de probabilité $a/s>0$. La dernière case du tableau donne la probabilité de l’intersection. Donc

$$\begin{aligned}
\mathbb P(X_2=1\mid X_1=1)&=\frac{a(a+1)/D}{a/s}\\
&=\frac{a+1}{a+b+1}.
\end{aligned}$$

> [!PIEGE]
> Le coefficient binomial intervient dans la loi de $S_2$, pas dans la probabilité d’un couple fixé. Le mettre dès la case $(1,0)$ reviendrait à y compter aussi l’issue $(0,1)$.

### Q9
> [!INDICATION]
> **a)** Un multiple positif d’une variable uniforme sur $[0,1]$ est encore uniforme. Repérer l’intervalle sur lequel se fait chaque tirage.

> [!INDICATION]
> **b)** Il faut deux probabilités conditionnelles différentes. Celle qui manque se lit dans la ligne $X_1=0$ du tableau. Convertir ensuite chaque probabilité en une longueur sur l’intervalle de tirage de $v$.

#### Solution

**a)** Avec le générateur uniforme `rand()` du script, multiplier le tirage par $s=a+b$ donne **la loi uniforme sur $[0,s]$**. Le choix d’inclure ou non les bornes est sans effet sur cette loi continue.

**b)** Le premier test est convenable puisque $\mathbb P(u<a)=a/s$. Pour le second tirage, $v$ est uniforme sur $[0,s+1]$ et indépendant du premier tirage. Un test `v<c`, pour $0\le c\le s+1$, réussit donc avec probabilité $c/(s+1)$ dans chacune des branches.

- Si `u<a`, on a simulé $X_1=1$. La question 8.c) donne la probabilité conditionnelle $(a+1)/(s+1)$, d’où le **seuil $a+1$**.
- Sinon, on a simulé $X_1=0$. La case $(0,1)$ a pour probabilité $ab/D$ et la ligne $X_1=0$ a pour probabilité $b/s$. Leur quotient vaut $a/(s+1)$, d’où le **seuil $a$**.

La fonction complète est donc :

```scilab
function x=randbetabin(a,b)
    x=zeros(1,2);
    u=(a+b)*rand();
    v=(a+b+1)*rand();
    if (u<a) then
        x(1,1)=1;
        if (v<a+1) then
            x(1,2)=1;
        end
    else
        if (v<a) then
            x(1,2)=1;
        end
    end
endfunction
```

Les composantes initialisées à zéro n’ont pas à être modifiées en cas d’échec.

> [!METHODE]
> Pour simuler une loi conjointe, tirer d’abord la première marginale, puis la seconde variable selon la loi conditionnelle appropriée. Les deux appels au générateur uniforme sont indépendants ; les deux composantes produites ne le sont pas, car le seuil du second test dépend du premier résultat.

### Q10
> [!INDICATION]
> **a)** Reprendre la case de deux succès et les marginales. Garder la notation $s=a+b$ pour simplifier la différence qui définit la covariance.

> [!INDICATION]
> **b)** Rechercher d’abord la somme des deux paramètres, puis la répartir de manière à obtenir la bonne probabilité de succès.

#### Solution

**a)** Pour des indicatrices, l’espérance du produit est la probabilité de l’intersection. Ici $\mathbb E(X_1X_2)=a(a+1)/[s(s+1)]$, alors que le produit des espérances vaut $a^2/s^2$. Par mise au même dénominateur,

$$\begin{aligned}
\operatorname{Cov}(X_1,X_2)&=\frac{a(a+1)s-a^2(s+1)}{s^2(s+1)}\\
&=\frac{a(s-a)}{s^2(s+1)}\\
&=\frac{ab}{s^2(s+1)}.
\end{aligned}$$

Les deux variances sont égales à $(a/s)(1-a/s)=ab/s^2$. Le produit des écarts types a donc cette même valeur, strictement positive. Après division, on obtient

$$\boxed{r=\frac{1}{s+1}=\frac{1}{a+b+1}}.$$

**b)** Dans cette famille, la corrélation dépend uniquement de $s$, tandis que le paramètre de Bernoulli dépend du rapport $a/s$. Partant des valeurs souhaitées, on résout d’abord $r=1/(s+1)$, ce qui donne $s=(1-r)/r>0$. Pour avoir $a/s=p$, il reste à prendre

$$\boxed{a=p\frac{1-r}{r}} \qquad \boxed{b=(1-p)\frac{1-r}{r}}.$$

Ces deux paramètres sont strictement positifs car $0<p<1$ et $0<r<1$. Le script d’utilisation est :

```scilab
s=(1-r)/r;
x=randbetabin(p*s,(1-p)*s);
```

Il faut lire les **deux composantes du même appel**. Prendre la première composante d’un appel et la seconde d’un autre ferait perdre la dépendance construite à la question 9.

## Bilan

- **Algèbre linéaire :** pour interpréter une perte de dimension, identifier l’application qui fait passer d’une image à la suivante. C’est le théorème du rang appliqué à cette restriction qui transforme une différence d’entiers en dimension de noyau.
- **Dénombrement :** préciser ce que code chaque coordonnée. Les multiplicités d’une partition, ses parts rangées par taille et son nombre de parts décrivent le même objet sous trois formes différentes. Le bon choix rend la bijection et les conditions de bord du programme lisibles.
- **Probabilités :** les espérances s’additionnent sans indépendance. Pour les variances, compter les covariances ; pour la loi d’une somme, regrouper les issues conjointes. Une marginale, une probabilité conditionnelle et une masse de la somme ne se lisent pas de la même façon dans un tableau.
- **Vérification transversale :** prendre $a=b=1$ dans le dernier modèle. Les deux marginales sont équilibrées, mais $r=1/3$. La somme est uniforme sur $\{0,1,2\}$, conformément à la partie II, et non binomiale comme elle le serait pour deux tirages indépendants.
