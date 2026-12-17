# Centrale-Supélec PSI — Maths 1 2023 · Corrigé guidé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | GPT-6.2 Astra | max · vitesse non renseignée | non renseignée | — |
| Révision | GPT-6.2 Sol | ultra · standard | 15/12/2026 | [voir le diff](https://github.com/knoel99/corriges-concours/commit/f93728976473b670f34fec5474f6d5b26ccaa290#diff-8374b249ff372060fda00b7d22f67a43c43f14da12d7dbf8c2b36b481fe3ba7b) |

## Présentation du sujet

Le problème part d'une question de réciproque. Multiplier une matrice par des matrices inversibles, à gauche et à droite, ne change pas son rang. La transposer non plus. **Peut-on obtenir toutes les applications linéaires qui conservent le rang en combinant ces opérations ?** Une fois la réponse établie, on peut déterminer ce qui change si l'on exige la conservation du déterminant ou du polynôme caractéristique.

- **I, Q1 à Q4.** Deux outils de cours : la matrice d'une composée dans des bases distinctes et l'action d'un polynôme sur un vecteur propre.
- **II, Q5 à Q19.** On étudie l'application $M\mapsto AM$, puis les deux familles $M\mapsto PMQ$ et $M\mapsto PM^\top Q$. L'ordre des facteurs est essentiel dans les formules de composition et d'inversion.
- **III, Q20 à Q25.** Le choix de deux bases permet de réduire une matrice de rang $r$. La dernière question demande un seul couple de bases pour deux matrices différentes.
- **IV, Q26 à Q40.** C'est la partie la plus longue en calcul. On travaille dans $\mathcal M_2(\mathbb R)$, de dimension **quatre**. On impose le rang un à quelques matrices bien choisies pour déterminer les coefficients d'une matrice d'ordre quatre.
- **V, Q41 à Q49.** Une contradiction relie déterminant et rang. Les propriétés de la trace permettent ensuite de reconnaître une conjugaison, avec ou sans transposition préalable.

**Organisation possible des 4 heures :** 20 minutes pour I, 55 pour II, 25 pour III, 80 pour IV, 50 pour V, puis 10 de relecture. Les questions de cours Q1–Q4, Q20–Q23 et Q45–Q48 sont abordables indépendamment des calculs de IV.C. En cas de blocage à Q36, les résultats de classification indiqués par le sujet permettent de poursuivre en V.

On note $E=\mathcal M_n(\mathbb R)$. Les matrices de $E$ agissent sur $\mathbb R^n$ ; les applications comme $\Gamma_A$ ou $\Phi$ agissent, elles, sur $E$. Cette distinction intervient dès Q8.

## Partie I — Résultats préliminaires

Une matrice traduit une action sur des coordonnées. Pour composer deux matrices, il faut que la base utilisée à la sortie de la première action soit celle utilisée à l'entrée de la seconde.

**I.A — Matrices dans plusieurs bases**

### Q1
> [!INDICATION]
> Suivre un vecteur de la base de départ jusqu'à la base d'arrivée. Que fait la matrice de $f$ à une colonne de coordonnées dans $\mathcal E$ ?

#### Solution

Notons $[x]_{\mathcal B}$ la colonne des coordonnées de $x$ dans $\mathcal B$. Si $x=\sum_j x_j e_j$ dans $\mathcal E$, la linéarité donne $f(x)=\sum_j x_j f(e_j)$. Prendre les coordonnées dans $\mathcal F$ revient donc à combiner les colonnes de $\mathrm M_{\mathcal E,\mathcal F}(f)$ avec les coefficients $x_j$. Ainsi
$$[f(x)]_{\mathcal F}=\mathrm M_{\mathcal E,\mathcal F}(f)[x]_{\mathcal E}.$$
On applique la même observation à $g$ :
$$
\begin{aligned}
[(g\circ f)(x)]_{\mathcal G}
&=\mathrm M_{\mathcal F,\mathcal G}(g)[f(x)]_{\mathcal F}\\
&=\mathrm M_{\mathcal F,\mathcal G}(g)\,\mathrm M_{\mathcal E,\mathcal F}(f)[x]_{\mathcal E}.
\end{aligned}
$$
Le membre de gauche s'obtient aussi en multipliant $[x]_{\mathcal E}$ par la matrice de $g\circ f$. Puisque l'égalité vaut pour toute colonne $[x]_{\mathcal E}$,
$$\boxed{\mathrm M_{\mathcal E,\mathcal G}(g\circ f)=\mathrm M_{\mathcal F,\mathcal G}(g)\,\mathrm M_{\mathcal E,\mathcal F}(f)}$$

### Q2
> [!INDICATION]
> Insérer une identité avant $f$ pour convertir les coordonnées d'entrée et une autre après $f$ pour convertir celles de sortie.

#### Solution

La matrice $\mathrm M_{\mathcal E}(f)$ attend des coordonnées dans $\mathcal E$, alors que le vecteur d'entrée est décrit dans $\mathcal F$. On commence donc par appliquer $Q=\mathrm M_{\mathcal F,\mathcal E}(\mathrm{Id})$. Après l'action de $f$, les coordonnées sont dans $\mathcal E$ ; on les convertit dans $\mathcal G$ avec $P=\mathrm M_{\mathcal E,\mathcal G}(\mathrm{Id})$.

Ces conversions sont inversibles : échanger les deux bases réalise la conversion réciproque. Par Q1,
$$\boxed{\mathrm M_{\mathcal F,\mathcal G}(f)=P\,\mathrm M_{\mathcal E}(f)\,Q}$$

> [!PIEGE]
> On ne peut pas imposer $Q=P^{-1}$ en général : la base de départ $\mathcal F$ et la base d'arrivée $\mathcal G$ sont choisies indépendamment. C'est cette liberté qui servira en partie III.

**I.B — Valeurs propres et polynômes annulateurs**

### Q3
> [!INDICATION]
> Partir de la puissance zéro. Pour passer à la puissance suivante, appliquer la matrice à l'identité de récurrence.

#### Solution

On fait agir $M$ sur $\mathbb C^n$, puisque la valeur propre n'est pas nécessairement réelle. On a $M^0X=X$, ce qui est la formule au rang zéro avec la convention $\lambda^0=1$. Supposons la formule vraie au rang $k$. Alors
$$
\begin{aligned}
M^{k+1}X&=M(\lambda^kX)\\
&=\lambda^k MX\\
&=\lambda^{k+1}X .
\end{aligned}
$$
Cela prouve par récurrence **$M^kX=\lambda^kX$ pour tout $k\in\mathbb N$**.

### Q4
> [!INDICATION]
> Évaluer le polynôme de matrice sur un vecteur propre. À quel moment utilise-t-on le fait que ce vecteur est non nul ?

#### Solution

Écrivons $\Pi=\sum_{k=0}^p a_k X^k$ et notons $v$ le vecteur propre associé à $\lambda$. Q3 donne
$$
\begin{aligned}
\Pi(M)v&=\sum_{k=0}^p a_k M^k v\\
&=\left(\sum_{k=0}^p a_k\lambda^k\right)v\\
&=\Pi(\lambda)v.
\end{aligned}
$$
Si $\Pi$ annule $M$, la dernière expression est nulle. Comme $v\ne0$, le scalaire $\Pi(\lambda)$ est nul : **$\lambda$ est racine de $\Pi$**.

> [!PIEGE]
> On obtient une inclusion du spectre dans l'ensemble des racines, pas l'inclusion inverse. Multiplier un annulateur par un autre polynôme peut lui ajouter des racines sans modifier la matrice.

## Partie II — Étude de quelques endomorphismes de $\mathcal M_n(\mathbb R)$

Pour $A$ fixé, la multiplication à gauche agit sur chacune des colonnes de $M$. Pour étudier sa réduction, l'énoncé propose de transporter les identités polynomiales de $A$ à l'endomorphisme $\Gamma_A$.

**II.A — Multiplication à gauche par une matrice donnée**

### Q5
> [!INDICATION]
> Garder $A$ fixe et tester l'image d'une combinaison linéaire de deux matrices.

#### Solution

Le produit $AM$ est encore une matrice carrée d'ordre $n$, donc $\Gamma_A$ va bien de $E$ dans $E$. Pour $M,N\in E$ et $s,t\in\mathbb R$, la distributivité donne
$$\Gamma_A(sM+tN)=sAM+tAN.$$
Le membre de droite est $s\Gamma_A(M)+t\Gamma_A(N)$. Ainsi **$\Gamma_A\in\mathcal L(E)$**.

### Q6
> [!INDICATION]
> Plutôt que d'examiner les colonnes une par une, décrire l'ensemble de leurs combinaisons linéaires après multiplication par $A$.

#### Solution

Un vecteur de l'image de $AM$ est de la forme $A(Mx)$. Lorsque $x$ parcourt $\mathbb R^n$, $Mx$ parcourt $\operatorname{Im}M$. Il en résulte
$$\operatorname{Im}(AM)=A(\operatorname{Im}M).$$
Si $A$ est inversible, elle envoie toute base de $\operatorname{Im}M$ sur une base de cet espace transformé. Les deux dimensions coïncident, ce qui donne **$\operatorname{rg}(AM)=\operatorname{rg}M$**.

### Q7
> [!INDICATION]
> Cette fois, faire varier le facteur de gauche. Pour l'injectivité, chercher une matrice test qui permette de retrouver ce facteur à partir de l'application.

#### Solution

Pour toutes matrices $A,B,M$ et tous réels $s,t$, on a
$$\Gamma_{sA+tB}(M)=s\Gamma_A(M)+t\Gamma_B(M).$$
Puisque cette égalité vaut sur tout argument $M$, elle établit l'égalité des applications correspondantes. L'application $\Gamma:A\mapsto\Gamma_A$ est donc linéaire.

Il reste à déterminer son noyau. La valeur de $\Gamma_A$ en $I_n$ est $A$. Si $\Gamma_A$ est l'endomorphisme nul, cette valeur est nulle, donc $A=0_n$. Ainsi **$\Gamma$ est injective**.

### Q8
> [!INDICATION]
> Examiner d'abord la composition de deux multiplications à gauche, puis identifier l'endomorphisme qui correspond à la puissance zéro.

#### Solution

Pour toute matrice test $M$, appliquer $\Gamma_B$ puis $\Gamma_A$ donne $A(BM)=(AB)M$. C'est donc l'associativité qui fournit $\Gamma_A\circ\Gamma_B=\Gamma_{AB}$.

La formule demandée est vraie pour $k=0$ puisque multiplier à gauche par $I_n$ ne change pas $M$. Si elle est vraie pour $k$, alors
$$
\begin{aligned}
(\Gamma_A)^{k+1}&=\Gamma_A\circ\Gamma_{A^k}\\
&=\Gamma_{A^{k+1}}.
\end{aligned}
$$
D'où **$\Gamma_{A^k}=(\Gamma_A)^k$ pour toute puissance entière $k\ge0$**.

### Q9
> [!INDICATION]
> Développer le polynôme en puissances et utiliser les deux propriétés différentes établies en Q7 et Q8.

#### Solution

Si $\Pi(X)=\sum_{k=0}^p a_kX^k$, la linéarité de $\Gamma$ permet de séparer les termes ; Q8 identifie chacun d'eux :
$$
\begin{aligned}
\Gamma_{\Pi(A)}&=\sum_{k=0}^p a_k\Gamma_{A^k}\\
&=\sum_{k=0}^p a_k(\Gamma_A)^k\\
&=\Pi(\Gamma_A).
\end{aligned}
$$
Le terme constant est bien pris en compte : $a_0I_n$ correspond à $a_0\mathrm{Id}_E$.

### Q10
> [!INDICATION]
> Utiliser un critère de diagonalisabilité qui ne demande pas de construire une base de $n^2$ vecteurs propres.

> [!INDICATION]
> Dans Q9, à quelle condition le membre de gauche est-il l'application nulle ?

#### Solution

Par Q9, évaluer $\Pi$ en $\Gamma_A$ revient à multiplier à gauche par $\Pi(A)$. Cette multiplication est l'application nulle si et seulement si $\Pi(A)=0_n$, par injectivité de $\Gamma$. Ainsi
$$\Pi(\Gamma_A)=0\quad\Longleftrightarrow\quad \Pi(A)=0_n.$$

**Rappel de cours.** En dimension finie, la diagonalisabilité sur $\mathbb R$ équivaut à l'existence d'un polynôme annulateur scindé à racines simples sur $\mathbb R$. Si un tel polynôme existe pour l'un de nos deux opérateurs, le même convient pour l'autre. **Les diagonalisabilités de $A$ et de $\Gamma_A$ sont équivalentes.**

### Q11
> [!INDICATION]
> Appliquer Cayley-Hamilton deux fois, en précisant à chaque fois l'espace sur lequel agit l'opérateur. Transporter ensuite chaque identité.

#### Solution

Cayley-Hamilton appliqué à $A$ donne $\chi_A(A)=0_n$. Grâce à Q9, la multiplication à gauche par cette matrice est $\chi_A(\Gamma_A)$, donc **$\chi_A$ annule $\Gamma_A$**.

Appliquons maintenant Cayley-Hamilton à l'endomorphisme $\Gamma_A$ de l'espace $E$. On obtient $\chi_{\Gamma_A}(\Gamma_A)=0$. Par Q10, tout annulateur de $\Gamma_A$ annule $A$. Ainsi **$\chi_{\Gamma_A}$ annule $A$**.

### Q12
> [!INDICATION]
> Procéder par double inclusion. Pour chaque inclusion, choisir dans Q11 celui des deux annulateurs dont on sait interpréter les racines.

#### Solution

Soit $\lambda$ une valeur propre complexe de $\Gamma_A$. Le polynôme $\chi_A$ annule $\Gamma_A$ ; Q4, appliquée à une matrice de cet endomorphisme, donne $\chi_A(\lambda)=0$. Les racines complexes de $\chi_A$ étant exactement les valeurs propres complexes de $A$, on a la première inclusion.

Réciproquement, si $\lambda$ est valeur propre de $A$, on utilise l'annulateur $\chi_{\Gamma_A}$ de $A$ : $\lambda$ en est racine et appartient donc au spectre de $\Gamma_A$. Finalement,
$$\boxed{\operatorname{Sp}_{\mathbb C}(\Gamma_A)=\operatorname{Sp}_{\mathbb C}(A)}$$

> [!METHODE]
> **Complément sur les multiplicités.** Regrouper les matrices élémentaires par colonnes décompose $E$ en $n$ sous-espaces stables : dans le $j$-ième, seule la colonne $j$ peut être non nulle. Sur chacun d'eux, $\Gamma_A$ a pour matrice $A$. Sa matrice complète est donc diagonale par blocs, avec $n$ blocs $A$. Ainsi $\chi_{\Gamma_A}=(\chi_A)^n$ : mêmes valeurs propres ne signifie pas mêmes multiplicités.

**II.B — Multiplication à gauche et à droite par des matrices inversibles avec ou sans transposition préalable**

### Q13
> [!INDICATION]
> Distinguer la présence ou non d'une transposition dans l'application extérieure. Si elle est présente, transposer le produit intérieur tout entier.

#### Solution

Prenons deux couples d'inversibles $(P,Q)$ et $(R,S)$. Pour une application extérieure de type $\Phi$, les produits de gauche et de droite s'accumulent de part et d'autre de $M$ :
$$
\begin{aligned}
\Phi_{P,Q}\circ\Phi_{R,S}&=\Phi_{PR,SQ},\\
\Phi_{P,Q}\circ\Psi_{R,S}&=\Psi_{PR,SQ}.
\end{aligned}
$$
Pour une application extérieure de type $\Psi$, on utilise $(RMS)^\top=S^\top M^\top R^\top$. Si $M$ avait déjà été transposée, les deux transpositions s'annulent. D'où
$$
\begin{aligned}
\Psi_{P,Q}\circ\Phi_{R,S}&=\Psi_{PS^\top,R^\top Q},\\
\Psi_{P,Q}\circ\Psi_{R,S}&=\Phi_{PS^\top,R^\top Q}.
\end{aligned}
$$
Produits et transposées d'inversibles restent inversibles. **La réunion des deux familles est stable**.

**II.B.1 — Propriétés des deux familles**

### Q14
> [!INDICATION]
> Poser $N$ égal à la matrice de sortie et résoudre en $M$. Dans le cas avec transposition, isoler $M^\top$ avant de transposer.

#### Solution

De $N=PMQ$, on tire $M=P^{-1}NQ^{-1}$ : toute sortie a un et un seul antécédent. La première réciproque est donc
$$\boxed{(\Phi_{P,Q})^{-1}=\Phi_{P^{-1},Q^{-1}}}$$

Si $N=PM^\top Q$, on obtient d'abord $M^\top=P^{-1}NQ^{-1}$. En transposant cette dernière égalité, l'unique antécédent est $(Q^{-1})^\top N^\top(P^{-1})^\top$. Ainsi
$$\boxed{(\Psi_{P,Q})^{-1}=\Psi_{(Q^{-1})^\top,(P^{-1})^\top}}$$
Les deux applications linéaires sont bijectives : ce sont des automorphismes.

### Q15
> [!INDICATION]
> Décrire l'effet de la multiplication à droite par $Q$ sur l'ensemble des vecteurs $Mx$. Pour la gauche, Q6 est déjà disponible.

#### Solution

Comme $Q$ est surjective, les vecteurs $Qx$ parcourent tout $\mathbb R^n$. Les images de $MQ$ et de $M$ sont donc égales. Puis $P$, inversible, transforme cette image en un espace de même dimension. On en déduit $\operatorname{rg}(PMQ)=\operatorname{rg}M$.

En remplaçant $M$ par $M^\top$, l'argument donne $\operatorname{rg}(PM^\top Q)=\operatorname{rg}(M^\top)$. Le rang d'une matrice est celui de sa transposée, donc **les deux types d'applications conservent le rang**.

### Q16
> [!INDICATION]
> La multiplicativité du déterminant fait apparaître un facteur indépendant de $M$. Choisir ensuite une matrice test dont le déterminant est non nul.

#### Solution

Que la matrice centrale soit $M$ ou $M^\top$ ne change pas son déterminant. La formule de produit donne dans les deux cas $\det(PQ)\det M$. Pour avoir conservation pour tout $M$, le choix $M=I_n$ impose $\det(PQ)=1$. Si cette condition est réalisée, la formule montre la conservation pour tout $M$, y compris les matrices singulières.

$$\boxed{\det P\,\det Q=1}$$

> [!PIEGE]
> La condition porte sur le produit des déterminants. Les deux déterminants peuvent être différents de $1$. En ordre un, on a nécessairement $Q=P^{-1}$. À partir de l'ordre deux, d'autres couples conviennent.

### Q17
> [!INDICATION]
> Séparer la conjugaison par $P$ et la transposition éventuelle. Revenir à la définition du polynôme caractéristique pour traiter la transposition.

#### Solution

Avec $Q=P^{-1}$, la première transformation est une conjugaison. En effet
$$XI_n-PMP^{-1}=P(XI_n-M)P^{-1},$$
et la prise des déterminants laisse $\chi_M(X)$ inchangé. Cette preuve fonctionne aussi en partant de $M^\top$. Enfin $XI_n-M^\top$ est la transposée de $XI_n-M$, qui a le même déterminant. Il en résulte que **$\Phi_{P,P^{-1}}$ et $\Psi_{P,P^{-1}}$ conservent le polynôme caractéristique**.

**II.B.2 — Séparation des deux familles pour $n\ge2$**

### Q18
> [!INDICATION]
> Pour exclure la première famille, chercher une propriété commune à toutes ses applications mais que la transposition ne possède pas.

> [!INDICATION]
> Considérer deux matrices élémentaires dont les colonnes engendrent la même droite, mais pas les lignes.

#### Solution

Prendre $P=Q=I_n$ dans la définition de $\Psi$ donne $\mathcal T\in\mathcal L_2$. Pour tester l'appartenance à $\mathcal L_1$, observons que
$$\operatorname{Im}(PMQ)=P(\operatorname{Im}M).$$
Ainsi, si deux matrices ont la même image, une même transformation de type $\Phi$ leur donne encore la même image.

Notons $E_{ij}$ la matrice dont le seul coefficient non nul est un $1$ en position $(i,j)$. L'hypothèse $n\ge2$ permet de comparer $E_{11}$ et $E_{12}$ : leurs images valent toutes deux $\mathbb R e_1$. Leurs transposées sont $E_{11}$ et $E_{21}$, d'images respectives $\mathbb R e_1$ et $\mathbb R e_2$. **La transposition ne peut donc appartenir à $\mathcal L_1$.**

### Q19
> [!INDICATION]
> Dans une éventuelle égalité entre une application de chaque type, isoler la transposition en composant par une réciproque.

#### Solution

Supposons qu'une application soit à la fois $\Phi_{P,Q}$ et $\Psi_{R,S}$. Comme $\Psi_{R,S}=\Phi_{R,S}\circ\mathcal T$, on obtient
$$\mathcal T=(\Phi_{R,S})^{-1}\circ\Phi_{P,Q}.$$
La réciproque à droite est dans $\mathcal L_1$ par Q14, et la composée de deux membres de $\mathcal L_1$ reste dans $\mathcal L_1$ par la première formule de Q13. On contredit Q18. Ainsi **les deux familles sont disjointes** pour $n\ge2$. Pour $n=1$, l'argument ne s'applique pas : la transposition est alors l'identité.

## Partie III — Endomorphismes de rang donné

Pour simplifier la matrice d'une application linéaire, on peut choisir une base au départ qui contienne une base du noyau, puis choisir à l'arrivée les vecteurs qui rendront les autres colonnes les plus simples possible.

**III.A — Cas d'un isomorphisme**

### Q20
> [!INDICATION]
> La colonne $j$ contient les coordonnées de $f(e_j)$, non pas dans la base de départ, mais dans la base indiquée à l'arrivée.

#### Solution

Comme $f$ est un isomorphisme, les vecteurs $f(e_1),\ldots,f(e_n)$ forment une base : c'est précisément $\mathcal B'$. Dans cette base, $f(e_j)$ a une seule coordonnée non nulle, un $1$ en position $j$. En juxtaposant les colonnes,
$$\boxed{\mathrm M_{\mathcal B,\mathcal B'}(f)=I_n}$$

> [!PIEGE]
> Cette matrice identité ne signifie pas que $f$ fixe les vecteurs : on n'exprime pas l'entrée et la sortie dans la même base.

**III.B — Cas d'un endomorphisme non nul de noyau non trivial**

### Q21
> [!INDICATION]
> Ramener une relation entre les images à une assertion sur le noyau. Utiliser ensuite la façon dont la base de départ a été complétée.

#### Solution

Posons $F=\operatorname{Vect}(e_1,\ldots,e_k)$. La base obtenue en adjoignant $\mathcal B_2$ à ces $k$ vecteurs donne $\mathbb R^n=F\oplus\ker f$. Si une combinaison des images est nulle, la linéarité entraîne
$$f\left(\sum_{i=1}^k t_i e_i\right)=0.$$
Le vecteur entre parenthèses appartient à la fois à $F$ et à $\ker f$, donc il est nul. Comme les $e_i$ sont libres, tous les $t_i$ sont nuls : **les $f(e_i)$ sont libres**.

### Q22
> [!INDICATION]
> Compter combien de vecteurs de la base complète proviennent du noyau.

#### Solution

La base $\mathcal B$ a $n$ termes : $k$ vecteurs ajoutés et les $\dim\ker f$ vecteurs de $\mathcal B_2$. Par conséquent $k=n-\dim\ker f$. Le noyau contient au moins un vecteur non nul, donc **$k<n$**. Par le théorème du rang, ce nombre $k$ est aussi le rang de $f$.

### Q23
> [!INDICATION]
> Répartir les colonnes en deux groupes selon que le vecteur de départ appartient à la base ajoutée ou à celle du noyau.

#### Solution

Pour $1\le j\le k$, l'image de $e_j$ est le $j$-ième vecteur de la base d'arrivée. Pour $j>k$, le vecteur de départ appartient au noyau, donc toute sa colonne est nulle. La matrice est ainsi
$$\boxed{\mathrm M_{\mathcal B,\mathcal B'}(f)=\operatorname{diag}(I_k,0_{n-k})}$$
Les vecteurs servant à compléter la base d'arrivée après $f(e_k)$ n'interviennent dans aucune des images.

**III.C — Forme normale de rang $r$**

### Q24
> [!INDICATION]
> Pour un rang intermédiaire, Q23 donne la matrice dans deux bases adaptées. Utiliser Q2 dans le sens qui ramène à la matrice canonique.

> [!INDICATION]
> Ne pas oublier les rangs extrêmes, qui ne vérifient pas les hypothèses de III.B.

#### Solution

Supposons $0<r<n$, et soit $f$ l'endomorphisme de matrice canonique $M$. Par Q22, le nombre de vecteurs ajoutés à la base du noyau vaut $r$. La matrice de Q23 est donc $J_{n,r}$. Le changement des deux bases indépendantes s'écrit, par Q2,
$$J_{n,r}=P_0 M Q_0$$
avec deux inversibles. En multipliant par leurs inverses de part et d'autre, on obtient $M=P_0^{-1}J_{n,r}Q_0^{-1}$.

Si $r=0$, la matrice est nulle et $P=Q=I_n$ convient. Si $r=n$, la matrice $M$ est inversible et $J_{n,n}=I_n$ ; on peut prendre $P=M$ et $Q=I_n$. Ainsi, à tout rang,
$$\boxed{M=PJ_{n,r}Q\quad\text{avec }P,Q\in\mathrm{GL}_n(\mathbb R)}$$

> [!METHODE]
> Il s'agit d'**équivalence** de matrices : deux changements de bases, et le rang comme invariant. Pour la **similitude**, il n'y a qu'un changement de base, et le rang ne suffit pas.

**III.D — Deux matrices de rang un en dimension deux**

### Q25
> [!INDICATION]
> Choisir une base de départ adaptée à $A$ comme en Q23. À l'arrivée, une direction est déjà fixée ; utiliser la droite image de $B$ pour l'autre.

> [!INDICATION]
> Après ces choix, se demander quelle coordonnée de $Bx$ est toujours nulle dans la base d'arrivée, quel que soit $x$.

#### Solution

Choisissons $x$ hors de $\ker A$, et un vecteur non nul $y$ de $\ker A$. Puisque ce noyau est une droite, $(x,y)$ est une base de départ. À l'arrivée, choisissons le premier vecteur égal à $Ax$, non nul, et le second égal à un générateur $v$ de $\operatorname{Im}B$. Les droites $\operatorname{Im}A$ et $\operatorname{Im}B$ sont distinctes : $(Ax,v)$ forme une base.

Écrivons $S=\begin{pmatrix}x&y\end{pmatrix}$ et $P_2=\begin{pmatrix}Ax&v\end{pmatrix}$ en assemblant les colonnes. Alors $P_2^{-1}AS$ a pour colonnes les coordonnées de $Ax$ puis de $Ay=0$ dans $(Ax,v)$. Pour $B$, on a $Bx=\alpha v$ et $By=\beta v$ ; si les deux coefficients étaient nuls, $B$ serait nulle sur une base. On obtient donc, en posant $Q_2=S^{-1}$,
$$
\begin{aligned}
A&=P_2\begin{pmatrix}1&0\\0&0\end{pmatrix}Q_2,\\
B&=P_2\begin{pmatrix}0&0\\\alpha&\beta\end{pmatrix}Q_2.
\end{aligned}
$$
Les deux facteurs sont bien **les mêmes pour $A$ et pour $B$**, et $(\alpha,\beta)\ne(0,0)$.

## Partie IV — Endomorphismes de $\mathcal M_2(\mathbb R)$ conservant le rang

La base est ordonnée par lignes : $B_1=E_{11}$, $B_2=E_{12}$, $B_3=E_{21}$, $B_4=E_{22}$. Une colonne de quatre coordonnées représente donc une matrice d'ordre deux. Il faudra distinguer le déterminant de cette matrice d'ordre deux du déterminant de l'endomorphisme agissant sur les quatre coordonnées.

**IV.A — Matrices dans la base canonique**

### Q26
> [!INDICATION]
> Transposer successivement les quatre vecteurs de base et inscrire les coordonnées des résultats en colonnes.

#### Solution

Les deux matrices diagonales $B_1,B_4$ sont fixées. La transposée de $B_2$ est $B_3$ et celle de $B_3$ est $B_2$. Ainsi la deuxième colonne de $T$ est le troisième vecteur canonique de $\mathbb R^4$, et la troisième colonne est le deuxième. D'où
$$T=\begin{pmatrix}1&0&0&0\\0&0&1&0\\0&1&0&0\\0&0&0&1\end{pmatrix}.$$

### Q27
> [!INDICATION]
> Chercher un polynôme annulateur en pensant à l'opération représentée, sans développer de déterminant.

#### Solution

Transposer deux fois toute matrice redonne cette matrice. Ainsi $\mathcal T^2=\mathrm{Id}$ et $T^2=I_4$. Le polynôme $X^2-1$ annule $T$. Comme il se factorise sur $\mathbb R$ en facteurs linéaires distincts, le critère de Q10 assure que **$T$ est diagonalisable**.

### Q28
> [!INDICATION]
> Traduire les équations propres possibles en une condition de symétrie des coefficients de la matrice.

#### Solution

D'après Q27, seules les racines de $X^2-1$ peuvent être valeurs propres. Pour la valeur $1$, l'équation $M^\top=M$ dit que $M$ est symétrique : les deux coefficients diagonaux sont libres et les deux autres sont égaux. Pour la valeur $-1$, l'équation $M^\top=-M$ impose des coefficients diagonaux nuls et deux coefficients hors diagonale opposés. On lit donc les espaces propres :
$$
\begin{aligned}
E_1(\mathcal T)&=\operatorname{Vect}(B_1,B_4,B_2+B_3),\\
E_{-1}(\mathcal T)&=\operatorname{Vect}(B_2-B_3).
\end{aligned}
$$
Ces espaces, de dimensions respectives $3$ et $1$, sont tous deux non nuls : **les deux valeurs $1$ et $-1$ sont bien atteintes**.

### Q29
> [!INDICATION]
> Regrouper les quatre coordonnées de $M$ en deux colonnes de taille deux, chacune obtenue à partir d'une ligne de $M$.

> [!INDICATION]
> Étudier séparément $M\mapsto MQ$, qui traite chaque ligne, et la multiplication à gauche, qui combine les lignes.

#### Solution

Écrivons $L_1,L_2$ pour les lignes de $M$. Dans l'ordre choisi par l'énoncé, la colonne de coordonnées de $M$ s'obtient en empilant $L_1^\top$ et $L_2^\top$. Après multiplication par $Q$ à droite, la ligne $L_i$ devient $L_iQ$, dont la transposée est $Q^\top L_i^\top$.

Après multiplication par $P$ à gauche, la première ligne est $aL_1Q+bL_2Q$ ; la seconde est $cL_1Q+dL_2Q$. En reprenant les coordonnées sous forme de colonnes, on trouve
$$\mathrm M_{\mathcal B_{\mathrm{ca}}}(\Phi_{P,Q})=\begin{pmatrix}aU&bU\\cU&dU\end{pmatrix},$$
avec
$$U=Q^\top=\begin{pmatrix}e&g\\f&h\end{pmatrix}.$$

> [!PIEGE]
> Le bloc est $Q^\top$, non $Q$. Le produit se fait sur une **ligne**, alors que ses deux coordonnées sont rangées en **colonne** dans la représentation de l'endomorphisme.

**IV.B — Normalisation d'une application conservant le rang**

### Q30
> [!INDICATION]
> Quel rang peut avoir un élément du noyau de $\Phi$ ?

#### Solution

Si $M\in\ker\Phi$, son image est la matrice nulle, de rang zéro. Comme $\Phi$ conserve le rang, $M$ est aussi de rang zéro, donc toutes ses colonnes sont nulles. Le noyau de $\Phi$ est trivial. Un endomorphisme injectif d'un espace de dimension finie est surjectif : **$\Phi$ est un automorphisme de $\mathcal M_2(\mathbb R)$**.

### Q31
> [!INDICATION]
> Examiner le rang de la somme avant d'appliquer Q25. Que se passerait-il si les deux images de rang un avaient la même droite image ?

#### Solution

Les matrices $B_1$ et $B_4$ ont rang un. Leur somme est l'identité d'ordre deux. La conservation du rang donne donc **$1$, $1$ et $2$**, dans l'ordre de la question. Par linéarité, la troisième matrice considérée est la somme $\Phi(B_1)+\Phi(B_4)$.

L'image d'une somme est incluse dans la somme des images. Si les deux droites images étaient égales, leur somme serait cette même droite, et le rang de $\Phi(B_1)+\Phi(B_4)$ serait au plus un. Elles sont donc distinctes, ce qui permet d'appliquer Q25 à $A=\Phi(B_1)$ et $B=\Phi(B_4)$.

Q25 exprime les deux matrices à l'aide de facteurs $P_2,Q_2$ communs. Pour revenir aux formes réduites, prenons $P_1=P_2^{-1}$ et $Q_1=Q_2^{-1}$. L'application $\Phi'=\Phi_{P_1,Q_1}\circ\Phi$ vérifie alors
$$
\begin{aligned}
B'_1&=\begin{pmatrix}1&0\\0&0\end{pmatrix},\\
B'_4&=\begin{pmatrix}0&0\\\alpha&\beta\end{pmatrix}
\end{aligned}
$$
avec $(\alpha,\beta)\ne(0,0)$. La normalisation ne perd pas l'hypothèse de travail : par Q14 et Q15, **$\Phi'$ est encore bijective et conserve le rang**.

### Q32
> [!INDICATION]
> Relire les deux matrices de Q31 dans l'ordre $B_1,B_2,B_3,B_4$.

#### Solution

La colonne $C_j$ de $M'$ contient les coordonnées de $B'_j$, soit d'abord les deux coefficients de sa première ligne, puis ceux de la seconde. Par Q31,
$$
\begin{aligned}
C_1&=(1,0,0,0)^\top,\\
C_4&=(0,0,\alpha,\beta)^\top .
\end{aligned}
$$
En particulier, dans la suite, $c_4$ désigne $\alpha$ et $d_4$ désigne $\beta$.

### Q33
> [!INDICATION]
> Reconstruire la matrice d'ordre deux à partir de la colonne $C_i$ et utiliser le rang de $B_i$.

#### Solution

Pour chaque indice $i$, la matrice $B_i$ a rang un et il en est donc de même de $B'_i$. Dans l'ordre des coefficients fixé par l'énoncé,
$$B'_i=\begin{pmatrix}a_i&b_i\\c_i&d_i\end{pmatrix}.$$
Son rang étant strictement inférieur à deux, son déterminant s'annule. Ainsi, pour chacun des quatre indices,
$$\boxed{a_i d_i-b_i c_i=0}$$

### Q34
> [!INDICATION]
> Comparer le déterminant d'une matrice $B'_i$ avec celui de la même matrice à laquelle on ajoute $B'_1$. Un seul coefficient est modifié.

#### Solution

La matrice $B_1+B_2$ a seulement sa première ligne non nulle ; $B_1+B_3$ a seulement sa première colonne non nulle. Elles sont de rang un. Par linéarité et conservation du rang, $B'_1+B'_i$ a donc déterminant nul pour $i=2,3$.

En ajoutant $B'_1$, on ajoute un au coefficient supérieur gauche, sans toucher aux autres. Par conséquent
$$\det(B'_1+B'_i)-\det B'_i=d_i.$$
Les deux déterminants à gauche sont nuls, le second par Q33. Ainsi **$d_2=d_3=0$**. En reportant dans Q33, on obtient également $b_2c_2=0$ et $b_3c_3=0$.

> [!METHODE]
> La linéarité de $\Phi'$ permet de tester non seulement les quatre matrices de base, mais aussi leurs sommes. Choisir des sommes dont le rang est connu fournit des relations entre **différentes** colonnes de $M'$.

**IV.C — Cas $c_2=0$**

### Q35
> [!INDICATION]
> Inscrire tous les zéros déjà établis dans la matrice d'ordre quatre. Utiliser cette fois la bijectivité, non le rang individuel des $B'_i$.

#### Solution

Les colonnes extrêmes sont connues par Q32. La quatrième ligne est nulle sauf peut-être en position $4$, par Q32 et Q34. L'hypothèse $c_2=0$ fournit le dernier zéro nécessaire pour obtenir une matrice triangulaire :
$$M'=\begin{pmatrix}1&a_2&a_3&0\\0&b_2&b_3&0\\0&0&c_3&c_4\\0&0&0&d_4\end{pmatrix}.$$
Son déterminant est le produit $b_2c_3d_4$. Or $\Phi'$ est bijective, donc $M'$ est inversible. Aucun des trois facteurs ne peut s'annuler : **$b_2\ne0$, $c_3\ne0$ et $d_4\ne0$**.

### Q36
> [!INDICATION]
> Commencer par exploiter le produit nul de Q34 qui fait intervenir $c_3$. Examiner ensuite la somme dont la première ligne est la plus simple.

> [!INDICATION]
> Conserver l'équation donnée par $B'_2+B'_4$ pour la comparer à celle donnée par la somme des quatre matrices. Quels termes se retrouvent dans les deux déterminants ?

#### Solution

Q35 et la relation $b_3c_3=0$ imposent $b_3=0$. On utilise maintenant trois tests de rang un.

**Premier test.** $B_3+B_4$ n'a que sa seconde ligne non nulle. Son image est
$$B'_3+B'_4=\begin{pmatrix}a_3&0\\c_3+c_4&d_4\end{pmatrix}.$$
Le déterminant $a_3d_4$ doit être nul. Comme $d_4\ne0$, il vient $a_3=0$.

**Deuxième test.** $B_2+B_4$ n'a que sa seconde colonne non nulle. La première ligne de son image est $(a_2,b_2)$ et la seconde $(c_4,d_4)$. On obtient
$$a_2d_4-b_2c_4=0.$$

**Troisième test.** La somme des quatre $B_i$ est la matrice remplie de $1$, de rang un. En tenant compte de $a_3=0$, son image vaut
$$\sum_{i=1}^4 B'_i=\begin{pmatrix}1+a_2&b_2\\c_3+c_4&d_4\end{pmatrix}.$$
L'annulation du déterminant donne $(1+a_2)d_4-b_2(c_3+c_4)=0$. Soustraire l'équation du deuxième test élimine $a_2d_4$ et $b_2c_4$. Il reste $d_4=b_2c_3$. Reporter dans le deuxième test et diviser par $b_2\ne0$ donne $c_4=a_2c_3$. Finalement,
$$M'=\begin{pmatrix}1&a_2&0&0\\0&b_2&0&0\\0&0&c_3&a_2c_3\\0&0&0&b_2c_3\end{pmatrix}.$$

### Q37
> [!INDICATION]
> Relire Q29. Comparer les deux blocs diagonaux de la matrice de Q36 pour retrouver un facteur gauche et un facteur droit.

#### Solution

Soit $U=\begin{pmatrix}1&a_2\\0&b_2\end{pmatrix}$. Avec les relations de Q36, le second bloc diagonal vaut $c_3U$. Les deux autres blocs sont nuls. Cette structure est exactement celle de Q29 si l'on prend
$$
\begin{aligned}
P&=\operatorname{diag}(1,c_3),\\
Q&=U^\top.
\end{aligned}
$$
Ces choix sont admissibles : $\det P=c_3\ne0$ et $\det Q=b_2\ne0$. Les endomorphismes $\Phi'$ et $\Phi_{P,Q}$ ont ainsi la même matrice dans la même base, donc sont égaux.

Pour revenir à l'endomorphisme initial, on compose à gauche par $(\Phi_{P_1,Q_1})^{-1}$. Cette réciproque et $\Phi'$ appartiennent toutes deux à $\mathcal L_1$ ; leur composée aussi. D'où **$\Phi\in\mathcal L_1$**.

**IV.D — Cas $c_2\ne0$**

### Q38
> [!INDICATION]
> Repartir de IV.B, pas de la matrice finale de IV.C. Une transposition appliquée à l'entrée agit-elle sur les lignes ou sur les colonnes de la matrice de l'endomorphisme ?

#### Solution

Dans cette branche, $c_2\ne0$ et $b_2c_2=0$, donc $b_2=0$. On conserve également les informations de Q32 sur les colonnes extrêmes et $d_2=d_3=0$.

La colonne $j$ de la matrice cherchée représente $\Phi'(\mathcal T(B_j))$. Puisque $\mathcal T$ échange $B_2$ et $B_3$ seulement, les colonnes sont successivement $C_1,C_3,C_2,C_4$. On obtient
$$
\mathrm M_{\mathcal B_{\mathrm{ca}}}(\Phi'\circ\mathcal T)
=\begin{pmatrix}1&a_3&a_2&0\\0&b_3&0&0\\0&c_3&c_2&c_4\\0&0&0&d_4\end{pmatrix}.
$$

> [!PIEGE]
> Précomposer donne $M'T$, pas $TM'$. Une permutation des vecteurs à l'entrée permute les colonnes.

### Q39
> [!INDICATION]
> Dans la matrice de Q38, repérer une ligne où un seul coefficient peut assurer l'inversibilité. Revenir ensuite au produit nul de Q34.

#### Solution

Les deux facteurs $\Phi'$ et $\mathcal T$ sont bijectifs, donc la matrice de leur composée est inversible. Sa deuxième ligne est $(0,b_3,0,0)$ et ne peut être nulle. Ainsi $b_3\ne0$. La relation $b_3c_3=0$ de Q34 donne alors **$c_3=0$**.

### Q40
> [!INDICATION]
> Considérer $\Phi\circ\mathcal T$ comme une nouvelle application à classifier. Vérifier précisément quelle hypothèse de IV.C satisfait sa normalisée.

#### Solution

Posons $\Theta=\Phi\circ\mathcal T$. Elle conserve le rang car chacun des deux facteurs le conserve. La transposition fixe $B_1$ et $B_4$ ; on peut donc utiliser pour $\Theta$ les mêmes matrices de normalisation $P_1,Q_1$ qu'en Q31. Sa normalisée est $\Phi'\circ\mathcal T$.

Dans cette nouvelle matrice d'ordre quatre, le troisième coefficient de la deuxième colonne, celui que IV.C appelait $c_2$, est **l'ancien $c_3$**. Il est nul par Q39. L'argument de IV.C s'applique donc à $\Theta$ et donne $\Theta=\Phi_{R,S}$ avec $R,S$ inversibles. Une dernière précomposition par $\mathcal T$ rétablit l'application de départ :
$$\Phi(M)=\Theta(M^\top)=RM^\top S.$$
Ainsi **$\Phi\in\mathcal L_2$**. Avec Q15, les deux branches donnent l'équivalence annoncée pour $n=2$ ; son extension à $n>2$ est admise.

## Partie V — Endomorphisme de $\mathcal M_n(\mathbb R)$ conservant le déterminant ou le polynôme caractéristique

Le déterminant distingue les matrices inversibles des matrices singulières, mais ne distingue pas directement les différents rangs singuliers. En ordre deux, il manque seulement la distinction entre rang zéro et rang un : l'injectivité de l'application permettra de la faire.

**V.A — Conservation du déterminant**

### Q41
> [!INDICATION]
> Utiliser les deux informations disponibles séparément : la valeur du déterminant et la non-nullité de $A$.

#### Solution

On raisonne sous l'hypothèse qu'un $A\ne0_2$ appartient au noyau de $\Phi$. Comme $\Phi$ conserve le déterminant, on a $\det A=\det(0_2)=0$. Ainsi $A$ n'a pas rang deux. Comme elle n'est pas nulle, son rang n'est pas zéro non plus. **Son rang est donc un**.

### Q42
> [!INDICATION]
> Évaluer d'abord la somme avant d'appliquer $\Phi$. L'évaluer ensuite par l'intermédiaire de son image, où le terme $A$ disparaît.

#### Solution

Par la décomposition de III, $A=PJ_{2,1}Q$. Le choix $N=P(I_2-J_{2,1})Q$ complète, entre les mêmes facteurs, le bloc manquant :
$$A+N=PI_2Q.$$
La somme est inversible, donc son déterminant est non nul. En revanche, $I_2-J_{2,1}$ est de rang un, donc $N$ est de rang un et a un déterminant nul.

Puisque $A$ est dans le noyau de $\Phi$, la linéarité donne $\Phi(A+N)=\Phi(N)$. Par conservation du déterminant,
$$
\begin{aligned}
\det(A+N)&=\det\Phi(A+N)\\
&=\det\Phi(N)\\
&=\det N\\
&=0.
\end{aligned}
$$
La contradiction montre qu'aucune matrice non nulle n'est dans le noyau. Par dimension finie, **$\Phi$ est un automorphisme**.

> [!METHODE]
> Pour exclure un élément du noyau, on peut chercher un « complément » $N$ tel que $A+N$ et $N$ soient distingués par l'invariant. Si $\Phi(A)=0$, la linéarité leur donnerait pourtant la même image.

### Q43
> [!INDICATION]
> Traiter à part les rangs zéro et deux. De quelle information supplémentaire a-t-on besoin pour les matrices singulières non nulles ?

#### Solution

- Si $M$ est de rang zéro, $M=0_2$ et $\Phi(M)=0_2$ par linéarité.
- Si $M$ est de rang deux, son déterminant est non nul. Celui de $\Phi(M)$ l'est aussi, donc son rang vaut deux.
- Si $M$ est de rang un, elle est singulière et non nulle. L'égalité des déterminants garantit que son image est singulière ; **l'injectivité** de Q42 garantit que cette image n'est pas nulle. En ordre deux, cela suffit à lui donner le rang un.

Les trois cas sont exhaustifs, donc **$\Phi$ conserve le rang**.

### Q44
> [!INDICATION]
> Enchaîner les deux résultats de classification ou d'implication fournis par le sujet, puis reprendre le test de Q16. Vérifier à part le cas de l'ordre un.

#### Solution

Pour $n\ge2$, la conservation du déterminant entraîne celle du rang : c'est Q43 pour $n=2$, et l'implication est admise en général. La classification de IV, également admise pour $n>2$, impose alors $\Phi=\Phi_{P,Q}$ ou $\Phi=\Psi_{P,Q}$ avec $P,Q$ inversibles. On n'a utilisé jusqu'ici que la nécessité.

Q16 donne précisément le test qui termine les deux sens : parmi ces transformations, **conservent le déterminant exactement celles pour lesquelles $\det(PQ)=1$**. Pour $n=1$, la matrice s'identifie à son déterminant, donc l'application cherchée est l'identité. Les formes précédentes sont alors $x\mapsto pqx$ avec $pq=1$ : la description reste valable.

**V.B.1 — Propriétés de la trace**

### Q45
> [!INDICATION]
> Pour comparer les traces de deux produits, écrire d'abord un seul coefficient diagonal d'un produit et sommer sur son indice.

#### Solution

L'application $M\mapsto\operatorname{tr}M$ prend ses valeurs dans $\mathbb R$. Elle est linéaire car sommer les coefficients diagonaux commute aux combinaisons linéaires. C'est donc une forme linéaire.

Pour $A=(a_{ij})$ et $B=(b_{ij})$, le coefficient $(i,i)$ de $AB$ vaut $\sum_j a_{ij}b_{ji}$. Comme les sommes sont finies et les coefficients réels,
$$
\begin{aligned}
\operatorname{tr}(AB)&=\sum_{i=1}^n\sum_{j=1}^n a_{ij}b_{ji}\\
&=\sum_{j=1}^n\sum_{i=1}^n b_{ji}a_{ij}\\
&=\operatorname{tr}(BA).
\end{aligned}
$$

> [!METHODE]
> Avec trois facteurs ou davantage, on peut effectuer une permutation **cyclique** en groupant tous les facteurs sauf un. Cela n'autorise pas une permutation arbitraire.

### Q46
> [!INDICATION]
> Développer la trace en coefficients. Comparer le résultat avec le produit scalaire usuel sur un espace de coordonnées réelles.

#### Solution

La formule de Q45 appliquée à $A^\top$ et $B$ fait intervenir les coefficients de même position :
$$\operatorname{tr}(A^\top B)=\sum_{i,j=1}^n a_{ij}b_{ij}.$$
Il s'agit d'une forme bilinéaire, symétrique car chaque produit de réels est commutatif. Pour $B=A$,
$$\operatorname{tr}(A^\top A)=\sum_{i,j=1}^n a_{ij}^2.$$
Cette quantité est positive ou nulle, et elle est nulle seulement si tous les coefficients de $A$ sont nuls. Les propriétés de définition d'un **produit scalaire réel** sont donc réunies.

### Q47
> [!INDICATION]
> L'hypothèse vaut pour toute matrice test. En choisir une qui transforme la trace en un carré de norme pour le produit scalaire précédent.

#### Solution

Écrivons $\langle U,V\rangle=\operatorname{tr}(U^\top V)$. Alors $\operatorname{tr}(AM)=\langle A^\top,M\rangle$. L'hypothèse signifie que $A^\top$ est orthogonale à tout $E$, donc en particulier à elle-même, en prenant $M=A^\top$. La positivité définie du produit scalaire donne $A^\top=0_n$, soit **$A=0_n$**.

> [!PIEGE]
> Prendre $M=A$ ne suffit pas : $\operatorname{tr}(A^2)$ peut être nulle pour $A\ne0_n$. La transposition est ce qui fait apparaître une somme de carrés.

**V.B.2 — Application à la caractérisation des endomorphismes conservant le polynôme caractéristique**

### Q48
> [!INDICATION]
> Identifier deux coefficients particuliers de $\det(XI_n-M)$, dont l'un se lit en évaluant en zéro.

#### Solution

Avec la convention $\chi_M(X)=\det(XI_n-M)$, l'évaluation en zéro est $\det(-M)$, soit $(-1)^n\det M$.

Notons $M_i$ la colonne $i$ de $M$ et $e_i$ le vecteur canonique d'indice $i$. Par multilinéarité du déterminant, le coefficient de $X^{n-1}$ est la somme des déterminants obtenus en remplaçant une colonne $e_i$ de l'identité par $-M_i$. En développant chacun de ces déterminants suivant la colonne $i$, on obtient $-m_{ii}$. La somme vaut donc $-\operatorname{tr}M$.

Si $\chi_{\Phi(M)}=\chi_M$, leurs termes constants et leurs coefficients de $X^{n-1}$ sont égaux. **Le déterminant et la trace sont donc conservés**. En ordre un, ces deux informations coïncident.

### Q49
> [!INDICATION]
> La conservation du déterminant fournit déjà deux formes candidates. Pour contraindre les facteurs, traduire la conservation de la trace par une identité valable pour toute matrice.

> [!INDICATION]
> Faire passer un facteur d'un bout à l'autre sous la trace. Dans le cas transposé, changer de variable afin d'obtenir la même identité que dans le premier cas.

#### Solution

Soit $\Phi$ conservant le polynôme caractéristique. Par Q48 puis Q44, il existe $P,Q$ inversibles tels que $\Phi(M)=PMQ$ pour tout $M$, ou $\Phi(M)=PM^\top Q$ pour tout $M$. Pour traiter les deux formes simultanément, notons $N$ la matrice centrale. Dans les deux cas, elle parcourt tout $E$ quand $M$ le parcourt, et $\operatorname{tr}N=\operatorname{tr}M$.

Q48 exige aussi $\operatorname{tr}(PNQ)=\operatorname{tr}N$. Par cyclicité, le membre de gauche vaut $\operatorname{tr}(QPN)$. On obtient donc
$$\forall N\in E,\qquad \operatorname{tr}\big((QP-I_n)N\big)=0.$$
C'est précisément l'hypothèse de Q47 pour $A=QP-I_n$. On en déduit $QP=I_n$, donc $Q=P^{-1}$.

Réciproquement, Q17 a montré que la conjugaison par $P$, avec ou sans transposition préalable, conserve le polynôme caractéristique entier. **Les solutions sont exactement $M\mapsto PMP^{-1}$ et $M\mapsto PM^\top P^{-1}$ pour $P$ inversible.**

## Bilan

- **Rang** — $M\mapsto PMQ$ ou $M\mapsto PM^\top Q$, avec $P,Q$ inversibles.
- **Déterminant** — Mêmes formes, avec $\det(PQ)=1$.
- **Polynôme caractéristique** — Mêmes formes, avec $Q=P^{-1}$.

**Trois méthodes à retenir.** Pour comparer les réductions de deux opérateurs, chercher s'ils ont les mêmes polynômes annulateurs (Q9–Q12). Pour traiter le rang, adapter **deux** bases, puis exploiter le rang de sommes judicieusement choisies (Q25, Q31, Q36). Enfin, une identité de trace valable pour **toute** matrice test peut imposer une égalité de matrices (Q47–Q49).

**Portée de Q49.** La conservation de la trace seule caractérise une famille plus large. En effet, $\Phi$ conserve la trace si et seulement si $\Phi-\mathrm{Id}_E$ prend toutes ses valeurs dans le sous-espace des matrices de trace nulle. En Q49, la trace impose $Q=P^{-1}$ une fois les deux formes de Q44 obtenues par conservation du déterminant.
