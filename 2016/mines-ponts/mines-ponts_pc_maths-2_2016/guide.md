# Mines-Ponts PC — Maths 2 2016 · Corrigé guidé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | GPT-6.2 Astra | max · vitesse non renseignée | non renseignée | — |

## Présentation du sujet

Comment un déterminant de dérivées peut-il renseigner sur le nombre de termes d'une somme de puissances ? Le lien est la **minimalité** : si $X$ est écrit avec le moins de puissances possible, une relation entre ces puissances permettrait de raccourcir la somme. Le sujet construit un déterminant capable de détecter cette indépendance, puis exploite son degré.

- **A, Q1–Q4 : calculer le wronskien.** Les outils sont les changements de base polynomiale, la formule de Leibniz et les opérations sur les lignes ou colonnes d'un déterminant.
- **B, Q5–Q12 : interpréter son annulation.** Il faut distinguer un résultat local d'une relation valable sur tout un intervalle. Pour des séries entières, la difficulté est de choisir des fonctions dont les premiers termes ne se compensent pas dans le déterminant.
- **C, Q13–Q20 : encadrer $k(n)$.** Les différences finies construisent une solution. Pour la borne dans l'autre sens, une écriture du wronskien fournit des facteurs polynomiaux et une seconde écriture en majore le degré.

**Gestion des 3 heures, sans ordinateur ni calculatrice.** Une répartition possible est de réserver 30 minutes à A, 65 minutes à B, 75 minutes à C et 10 minutes à la relecture. Q8 et Q9 demandent de construire un raisonnement ; un blocage à cet endroit n'empêche pas de traiter Q13–Q15. Dans les dernières questions, il est utile de conserver le terme constant des inégalités de degré : il décide du caractère strict de la conclusion.

On écrira $B_m=\binom{m}{2}$ et on conviendra que $(d)_0=1$. Dans la matrice wronskienne $M_m$, la colonne $j$ correspond à la fonction $f_j$ et la ligne $r$ à l'ordre de dérivation $r$, de $0$ à $m-1$.

## Partie A — Propriétés élémentaires du Wronskien

Deux opérations vont revenir : combiner les lignes sans modifier le déterminant, et extraire de chaque ligne ou colonne un facteur commun. Le choix entre elles dépend de la façon dont l'entrée varie avec les deux indices.

### Q1
> [!INDICATION]
> Comparer le degré et le coefficient dominant de $(T)_r$ à ceux de $T^r$. Que devient cette comparaison si l'on évalue les deux polynômes successivement en $d_1,\ldots,d_n$ ?

#### Solution

Les premiers polynômes sont $1$, $T$, puis $T^2-T$. Par exemple, la troisième ligne de la matrice de $D$ est la troisième ligne de la matrice de Vandermonde moins la deuxième. Plus généralement, le produit $P_r(T)=T(T-1)\cdots(T-r+1)$ est unitaire de degré $r$. Il s'écrit

$$P_r(T)=T^r+\sum_{s=0}^{r-1}u_{rs}T^s.$$

Après évaluation aux $n$ points, cette identité décrit la ligne d'indice $r$ comme une combinaison des lignes d'indices $0$ à $r$ du Vandermonde, avec coefficient $1$ sur la dernière. La matrice des combinaisons est triangulaire inférieure et de déterminant $1$. D'où

$$\boxed{D(d_1,\ldots,d_n)=V(d_1,\ldots,d_n)}$$

> [!METHODE]
> Dans un déterminant d'évaluation, on peut remplacer les monômes de degrés successifs par des polynômes unitaires de mêmes degrés. La justification par matrice triangulaire reste valable même si certains points d'évaluation coïncident.

### Q2
> [!INDICATION]
> Écrire l'entrée d'indices $r,j$ après dérivation du monôme. Séparer ce qui ne dépend que de la colonne de ce qui ne dépend que de la ligne.

#### Solution

Pour $x>0$, la règle de dérivation des puissances réelles donne

$$\frac{\mathrm d^r}{\mathrm dx^r}(a_jx^{d_j})=a_j(d_j)_r x^{d_j-r}.$$

Le facteur $a_jx^{d_j}$ est commun à toute la colonne $j$. Après son extraction, le facteur $x^{-r}$ est commun à toute la ligne $r$. Il reste la matrice de coefficients $(d_j)_r$. Les facteurs de ligne expliquent la soustraction de $0+1+\cdots+(n-1)$ dans l'exposant total. Par Q1,

$$\boxed{W_n(a_1x^{d_1},\ldots,a_nx^{d_n})(x)=\left(\prod_{j=1}^n a_j\right)V(d_1,\ldots,d_n)\,x^{\sum_{j=1}^n d_j-B_n}}$$

Pour des monômes polynomiaux, le calcul est aussi valable pour $x<0$. Si les degrés sont distincts, leur somme est au moins $0+1+\cdots+(n-1)$, donc la formule se prolonge en $0$ comme identité de polynômes. S'ils ne sont pas distincts, deux colonnes sont proportionnelles ou l'une est nulle : le résultat est le polynôme nul.

> [!PIEGE]
> Avec des exposants réels quelconques, $x^d$ n'est pas en général une fonction réelle définie sur toute la droite. La situation polynomiale, où l'on peut prolonger le résultat en $0$, doit être distinguée du calcul sur $x>0$.

### Q3
> [!INDICATION]
> Appliquer Leibniz à une entrée de la matrice. Pour un ordre $r$ fixé, les coefficients devant les différentes dérivées de $f_j$ dépendent-ils de $j$ ?

#### Solution

La formule de Leibniz s'écrit

$$(gf_j)^{(r)}=\sum_{s=0}^r\binom{r}{s}g^{(r-s)}f_j^{(s)}.$$

Cette expression indique une opération sur les **lignes** : pour former la ligne d'ordre $r$ des produits, on utilise les lignes d'ordres $0$ à $r$ des fonctions initiales. Ainsi,

$$M_n(gf_1,\ldots,gf_n)=L\,M_n(f_1,\ldots,f_n).$$

Par exemple, pour trois fonctions, la matrice de gauche du produit est

$$L=\begin{pmatrix}g&0&0\\g'&g&0\\g''&2g'&g\end{pmatrix}.$$

En toute dimension, $L$ est triangulaire inférieure et le coefficient de sa diagonale est $g$, celui du terme où les $r$ dérivations portent sur $f_j$. Son déterminant vaut $g^n$, point par point. On conclut que

$$\boxed{W_n(gf_1,\ldots,gf_n)=g^nW_n(f_1,\ldots,f_n)}$$

Le raisonnement ne divise pas par $g$ et reste donc valable aux zéros de cette fonction.

### Q4
> [!INDICATION]
> Utiliser $f_1$ comme facteur commun de toutes les fonctions. Examiner alors la première colonne avant de développer le déterminant.

#### Solution

Sur $I$, les quotients $h_j=f_j/f_1$ sont bien définis et $n-1$ fois dérivables. On a $h_1=1$. En appliquant Q3 au facteur commun $f_1$, il vient

$$W_n(f_1,\ldots,f_n)=f_1^nW_n(1,h_2,\ldots,h_n).$$

Dans le dernier wronskien, la colonne de $1$ contient un $1$ en tête et des zéros en dessous. Le mineur associé au $1$ commence par la ligne des dérivées premières de $h_2,\ldots,h_n$ et se termine par celle des dérivées d'ordre $n-1$. C'est donc la matrice wronskienne des $n-1$ fonctions $h_2',\ldots,h_n'$. On obtient

$$\boxed{W_n(f_1,\ldots,f_n)=f_1^n W_{n-1}\!\left(\left(\frac{f_2}{f_1}\right)',\ldots,\left(\frac{f_n}{f_1}\right)'\right)}$$

## Partie B — Annulation du wronskien

Une relation de dépendance entre fonctions exige des coefficients constants, valables en tout point de l'intervalle considéré. Or la singularité d'une matrice de dérivées en chaque point ne fournit, à elle seule, qu'un vecteur du noyau en chaque point.

### Q5
> [!INDICATION]
> Partir d'une relation valable sur $I$ et chercher un même vecteur qui annule chacune des lignes de la matrice wronskienne.

#### Solution

La famille étant liée, il existe un vecteur constant $\lambda\ne0$ tel que $\sum_j\lambda_j f_j=0$ sur $I$. En dérivant l'identité $r$ fois, on obtient $\sum_j\lambda_j f_j^{(r)}=0$. Cela vaut pour chaque ligne, donc

$$M_n(f_1,\ldots,f_n)(x)\lambda=0\quad\text{pour tout }x\in I.$$

Chaque matrice a un noyau non trivial, donc un déterminant nul. **Le wronskien est la fonction nulle sur $I$.**

### Q6
> [!INDICATION]
> Quelle dérivée a pour numérateur $f_1f_2'-f_1'f_2$ ? Où le quotient correspondant est-il défini ?

#### Solution

L'hypothèse sur le produit garantit notamment que $f_1$ ne s'annule pas. Le wronskien d'ordre deux étant $f_1f_2'-f_1'f_2$, on reconnaît

$$\left(\frac{f_2}{f_1}\right)'=\frac{W_2(f_1,f_2)}{f_1^2}.$$

Le membre de droite est nul. Une fonction de dérivée nulle sur un intervalle y est constante, d'après le théorème des accroissements finis. Ainsi $f_2=cf_1$ sur $I$, ce qui établit **la dépendance linéaire**. En fait, il suffisait que le dénominateur $f_1$ ne s'annule pas.

### Q7
> [!INDICATION]
> Chercher deux fonctions qui soient non nulles de part et d'autre d'un point, mais jamais simultanément.

> [!INDICATION]
> Pour les définir par morceaux, choisir des polynômes dont assez de dérivées s'annulent au point de raccordement.

#### Solution

Soit $c$ un point intérieur de $I$. Avec la notation $t_+=\max(t,0)$, posons

$$f_1(x)=(x-c)_+^n,\qquad f_2(x)=(c-x)_+^n.$$

À droite de $c$, $f_1$ est la puissance $(x-c)^n$ ; à gauche, elle est nulle. Les valeurs et les dérivées des deux morceaux jusqu'à l'ordre $n-1$ se raccordent à zéro. On a la même propriété pour $f_2$ en échangeant gauche et droite. Les fonctions sont donc bien de classe $C^{n-1}$, quelle que soit la valeur de $n$ fixée par le sujet.

Pour $x>c$, $f_2$ et $f_2'$ sont nulles ; pour $x<c$, ce sont $f_1$ et $f_1'$ qui le sont. En $c$, la première ligne du wronskien est nulle. On a ainsi $W_2(f_1,f_2)=0$ partout. Pourtant, si $\lambda_1 f_1+\lambda_2 f_2=0$, la restriction à droite impose $\lambda_1=0$ et celle à gauche impose $\lambda_2=0$. **La famille est libre sur $I$.**

### Q8
> [!INDICATION]
> Q4 diminue la taille du déterminant. Pour raisonner par récurrence, sur quel intervalle peut-on effectuer la première division ?

> [!INDICATION]
> Après application de l'hypothèse de récurrence, on dispose d'une relation entre des dérivées de quotients. Que devient la constante qui apparaît lorsqu'on remonte aux quotients ?

#### Solution

Démontrons la propriété pour $m$ fonctions $m-1$ fois dérivables, en demandant que l'intervalle obtenu soit ouvert et non vide. Pour $m=1$, le wronskien est la fonction elle-même : si elle est nulle, la famille à un élément est liée.

Passons de $m-1$ à $m$. Si $f_1$ est identiquement nulle sur $I$, nous avons déjà une relation. Sinon il existe un point où elle ne s'annule pas. Par continuité, il est contenu dans un intervalle ouvert $U\subset I$ où $f_1$ reste non nulle. Q4 permet alors de déduire de $W_m=0$ l'identité

$$W_{m-1}\!\left(\left(\frac{f_2}{f_1}\right)',\ldots,\left(\frac{f_m}{f_1}\right)'\right)=0\quad\text{sur }U.$$

Les fonctions de ce nouveau wronskien sont $m-2$ fois dérivables : c'est précisément la régularité requise au rang inférieur. Il existe donc un intervalle ouvert non vide $J\subset U$ et des constantes $\lambda_2,\ldots,\lambda_m$ non toutes nulles donnant une relation entre ces dérivées sur $J$. La fonction $\sum_{j=2}^m\lambda_j f_j/f_1$ a une dérivée nulle, donc une valeur constante $c$ sur $J$. Finalement,

$$-cf_1+\sum_{j=2}^m\lambda_j f_j=0\quad\text{sur }J.$$

Les coefficients ne sont pas tous nuls. **La dépendance locale est établie au rang $m$**, et donc au rang $n$.

> [!PIEGE]
> Le premier intervalle sert à autoriser une division ; le second est fourni par la récurrence. Rien n'assure que la relation obtenue sur le second se prolonge à tout $I$, comme le montre Q7.

### Q9
> [!INDICATION]
> Pour deux séries de même ordre, examiner le coefficient qui doit disparaître dans une combinaison des deux. Pourquoi la série résultante ne peut-elle être identiquement nulle ?

> [!INDICATION]
> Dans une famille plus grande, choisir une colonne pivot d'ordre minimal. Ne modifier ensuite que les colonnes qui n'ont pas encore servi de pivots.

#### Solution

Comme les séries représentent les fonctions sur $I$, une combinaison dont tous les coefficients de série seraient nuls serait une relation de fonctions sur $I$. La liberté garantit donc que toute combinaison à coefficients non tous nuls a un ordre fini.

**Deux fonctions.** Si les deux ordres diffèrent, il n'y a rien à éliminer. Sinon, soit $d$ leur ordre commun et soient $c_1,c_2$ leurs coefficients en degré $d$. La fonction $f_2-(c_2/c_1)f_1$ n'a plus de terme de degré $d$, ni de degré inférieur. Elle n'est pas identiquement nulle par liberté. Son ordre est donc strictement plus grand que $d$. La transformation correspond à la matrice inversible

$$A_2=\begin{pmatrix}1&-c_2/c_1\\0&1\end{pmatrix}.$$

**Cas général.** On permute les colonnes pour mettre en tête une fonction d'ordre minimal $d$. Soit $c$ son coefficient initial. Pour toute autre colonne de coefficient $b$ en degré $d$, on lui retranche $b/c$ fois la colonne pivot ; ce nombre est nul si son ordre dépassait déjà $d$. Désormais, toutes les colonnes sauf la première ont un ordre supérieur à $d$. Aucune n'est nulle, puisque la transformation de la famille est inversible.

On recommence parmi les colonnes non encore fixées. À chaque étape on fixe une colonne de plus, avec un ordre strictement supérieur au précédent. Le produit des matrices des opérations est une matrice inversible $A$ satisfaisant

$$(f_1,\ldots,f_n)A=(g_1,\ldots,g_n).$$

**Les ordres des $g_j$ sont strictement croissants.** Les coefficients des séries initiales étant réels, $A$ peut être choisie réelle, ce qui satisfait a fortiori la demande sur $\mathbb C$.

> [!METHODE]
> Le pivot porte sur le premier coefficient non nul, pas sur le degré du polynôme ni sur le numéro de la colonne. Par exemple, $1$ et $1+x^3$ ont le même ordre, mais leur différence révèle immédiatement l'ordre $3$.

### Q10
> [!INDICATION]
> Dériver les séries entières terme à terme, puis reprendre les extractions par colonnes et par lignes de Q2.

> [!INDICATION]
> Une fois les puissances de $x$ extraites, identifier la matrice limite. Il faut vérifier que son déterminant ne s'annule pas.

#### Solution

Écrivons $g_j(x)=\sum_{\ell\ge d_j}c_{\ell j}x^\ell$ et notons $c_j=c_{d_j,j}$ son coefficient initial. Comme $r\le n-1\le d_j$, le terme de degré $d_j$ subsiste après $r$ dérivations. Par dérivation terme à terme à l'intérieur de l'intervalle de convergence,

$$g_j^{(r)}(x)=x^{d_j-r}\big(c_j(d_j)_r+O(x)\big).$$

Pour $x\ne0$, on extrait $x^{d_j}$ de la colonne $j$ et $x^{-r}$ de la ligne $r$. La puissance totale extraite est $x^s$ avec $s=\sum_j d_j-B_n$. La nouvelle matrice tend vers la matrice de coefficients $c_j(d_j)_r$. Par continuité du déterminant, le quotient du wronskien par $x^s$ tend donc vers

$$C=\left(\prod_{j=1}^n c_j\right)V(d_1,\ldots,d_n).$$

En effet, on peut extraire $c_j$ de la colonne $j$ de la matrice limite, puis appliquer Q1. Aucun $c_j$ n'est nul. Aucun facteur $d_j-d_i$ du Vandermonde ne l'est non plus. Le réel $C$ est donc non nul, ce qui donne bien

$$\boxed{W_n(g_1,\ldots,g_n)(x)=Cx^s(1+o(1))}$$

> [!PIEGE]
> On ne dérive pas un simple équivalent. Ici, c'est l'existence de séries entières dérivables terme à terme qui justifie les premiers termes de toutes les dérivées. Ensuite seulement on passe à la limite dans le déterminant.

### Q11
> [!INDICATION]
> Calculer le wronskien des $x^ag_j$ de deux façons. Dans le coefficient de Q10, distinguer ce qui dépend des coefficients initiaux et ce qui dépend des différences d'ordres.

#### Solution

Prenons un entier naturel $a$ tel que $d_j+a\ge n-1$ pour tout $j$ ; par exemple, $a=n-1$ convient. Les nouvelles fonctions $h_j=x^ag_j$ ont les mêmes coefficients initiaux que les $g_j$, mais leurs ordres sont augmentés de $a$. Les différences entre deux ordres restent les mêmes. Le Vandermonde, donc le coefficient $C$ calculé à la Q10, est inchangé.

La somme des ordres a, elle, augmenté de $na$. En appliquant Q10 aux $h_j$, il vient

$$W_n(h_1,\ldots,h_n)(x)=Cx^{s+na}(1+o(1)).$$

D'autre part, Q3 appliquée au facteur commun $x^a$ donne l'identité exacte

$$W_n(h_1,\ldots,h_n)(x)=x^{na}W_n(g_1,\ldots,g_n)(x).$$

On simplifie par $x^{na}$ pour $x\ne0$ ; cela suffit pour une formule asymptotique en $0$. **La formule (1) est donc valable pour tous les ordres distincts.** Son exposant $s$ est non négatif : rangés par ordre croissant, les entiers naturels $d_j$ vérifient $d_j\ge j-1$.

### Q12
> [!INDICATION]
> Que devient l'identité de changement de base de Q9 quand on dérive ses deux membres à chacun des ordres de la matrice wronskienne ?

#### Solution

Les coefficients de $A$ étant constants, chaque ligne de la matrice des $g_j$ est la ligne correspondante de la matrice des $f_j$ multipliée à droite par $A$. Par passage au déterminant,

$$W_n(g_1,\ldots,g_n)=(\det A)W_n(f_1,\ldots,f_n).$$

Or $\det A\ne0$. Les Q10–Q11 donnent par conséquent

$$W_n(f_1,\ldots,f_n)(x)=\frac{C}{\det A}x^s(1+o(1)).$$

Pour $x$ suffisamment proche de $0$, le facteur $1+o(1)$ est non nul. Ainsi **le wronskien est non nul pour tout $x$ suffisamment proche de $0$ et différent de $0$**.

> [!PIEGE]
> Il ne faut pas conclure que sa valeur en $0$ est non nulle. Les fonctions $1$ et $x^2$ sont libres et leur wronskien est $2x$. Ce qui est exclu, c'est notamment un wronskien identiquement nul sur un voisinage de $0$.

## Partie C — Problème de Waring sur $\mathbb C[X]$

Le corps des coefficients intervient de manière concrète : pour $u\in\mathbb C$, on peut écrire $uP^n=(\alpha P)^n$ en prenant une racine $n$-ième de $u$. Cela permettra de passer de combinaisons linéaires de puissances à des sommes de puissances.

### Q13
> [!INDICATION]
> Examiner le terme de plus haut degré de $P(X+1)-P(X)$. Puis interpréter la différence itérée comme une puissance de la différence de deux opérateurs qui commutent.

> [!INDICATION]
> Une fois un polynôme affine représenté, chercher une substitution affine qui donne exactement $X$ sans ajouter un terme à la somme.

#### Solution

Si $P$ a pour terme dominant $cX^d$ avec $d\ge1$, les termes en $X^d$ se compensent dans $\Delta P$. Dans la différence des termes dominants, le binôme fournit $cdX^{d-1}$ ; les différences des termes de plus bas degré ne peuvent pas modifier ce coefficient. Chaque application de $\Delta$ diminue donc le degré de un et multiplie le coefficient dominant par le degré avant l'opération. Après $n-1$ applications à $X^n$,

$$\Delta^{n-1}(X^n)=aX+b$$

avec $a=n!$, en particulier $a\ne0$.

Pour compter les puissances obtenues, notons $T$ la translation d'une unité. On a $\Delta=T-\mathrm{Id}$ et $T^jP(Y)=P(Y+j)$. Le binôme de Newton pour ces opérateurs donne donc

$$aY+b=\sum_{j=0}^{n-1}(-1)^{n-1-j}\binom{n-1}{j}(Y+j)^n.$$

Le membre de droite compte $n$ termes. Il reste à obtenir le bon membre de gauche et à absorber les coefficients. Substituons $Y=(X-b)/a$ et choisissons $\alpha_j$ dont la puissance $n$-ième est le coefficient du terme d'indice $j$. Alors

$$X=\sum_{j=0}^{n-1}\left[\alpha_j\left(\frac{X-b}{a}+j\right)\right]^n.$$

C'est une représentation par des puissances de polynômes affines complexes. L'ensemble des nombres de termes possibles est donc un ensemble non vide d'entiers naturels ; il possède un minimum et

$$\boxed{k(n)\le n}$$

> [!PIEGE]
> Isoler $X$ en ajoutant une constante au membre de droite risque de produire un terme de trop. La substitution affine élimine la constante sans augmenter le nombre de puissances.

### Q14
> [!INDICATION]
> Considérer la représentation de l'indéterminée comme une identité dans une variable auxiliaire $Y$. Que peut-on substituer à $Y$ ?

#### Solution

Soit une représentation minimale $Y=\sum_{i=1}^{k(n)}f_i(Y)^n$. On compose cette identité avec le polynôme $g$ : la substitution respecte l'addition et la multiplication, donc aussi les puissances. Il vient

$$g(X)=\sum_{i=1}^{k(n)}\big(f_i(g(X))\big)^n.$$

Ainsi **on peut prendre $g_i=f_i\circ g$**. Cela vaut aussi si $g$ est constant. La question donne une représentation pour tout $g$, sans exiger qu'elle soit minimale pour chacun.

### Q15
> [!INDICATION]
> La majoration est déjà acquise. Pour la minoration, le degré permet-il qu'un seul terme suffise ?

#### Solution

Avec $n=2$, la Q13 garantit une représentation à au plus deux termes. S'il n'y en avait qu'un, on aurait $X=f^2$ avec $f\ne0$. Le membre de droite serait de degré $2\deg f$, alors que celui de gauche a pour degré $1$. D'où

$$\boxed{k(2)=2}$$

On peut vérifier la borne supérieure directement par la différence de deux carrés, le signe moins étant absorbé dans un carré complexe :

$$X=\left(\frac{X+1}{2}\right)^2+\left(\frac{\mathrm i(X-1)}{2}\right)^2.$$

### Q16
> [!INDICATION]
> Pour comparer les deux déterminants, écrire la colonne de $X$ à l'aide des colonnes des puissances, dérivées comprises.

> [!INDICATION]
> Pour la non-annulation, supposer qu'il existe une relation entre les puissances. Essayer de l'utiliser pour éliminer une puissance dans l'écriture de $X$.

#### Solution

Posons $k=k(n)$ et $F_i=f_i^n$. La colonne des dérivées de $X$ est la somme des colonnes des dérivées des $F_i$. Ajouter à la première colonne de $Z_1$ toutes les autres ne modifie pas son déterminant. La matrice obtenue est celle de $Z_2$, ce qui établit $Z_1=Z_2$.

Pour utiliser la partie B, c'est la liberté des **puissances** $F_i$, et non celle des $f_i$, qu'il faut prouver. Supposons qu'il existe une relation linéaire à coefficients complexes entre les $F_i$, et choisissons-y un coefficient $\lambda_j\ne0$. Soustrayons à l'identité $X=\sum_iF_i$ la relation divisée par $\lambda_j$. Le coefficient de $F_j$ disparaît et l'on obtient

$$X=\sum_{i\ne j}\left(1-\frac{\lambda_i}{\lambda_j}\right)F_i.$$

Le coefficient de chaque $F_i$ peut être incorporé dans la puissance $n$-ième en prenant une racine complexe. Si un coefficient est nul, on omet le terme. Ce serait donc une représentation à au plus $k-1$ termes, contrairement à la définition de $k$. La famille des $F_i$ est libre sur $\mathbb C$.

Enfin, les polynômes sont leurs propres séries entières en $0$. L'argument de Q9 s'effectue sur leurs coefficients complexes sans modification. Dans la nouvelle base d'ordres distincts, le coefficient dominant du wronskien calculé en Q10–Q11 est le produit de nombres complexes non nuls et d'un Vandermonde non nul ; le retour à la base initiale le divise par un déterminant non nul. On a bien

$$\boxed{Z_1=Z_2\not\equiv0}$$

### Q17
> [!INDICATION]
> Voir $f_i^n$ comme un produit de $n$ facteurs. Après $r$ dérivations, combien de facteurs, au minimum, sont restés intacts dans chaque terme ?

#### Solution

La formule de dérivation d'un produit montre que $(f_i^n)^{(r)}$ est une somme de multiples de produits de la forme

$$f_i^{(r_1)}\cdots f_i^{(r_n)},\qquad r_1+\cdots+r_n=r.$$

Au plus $r$ des indices $r_j$ sont strictement positifs. Dans chaque produit, au moins $n-r$ facteurs sont donc égaux à $f_i$. Dans la colonne $i$, l'ordre de dérivation le plus élevé est $k-1$. Ainsi $f_i^{n-k+1}$ divise toutes les entrées de cette colonne ; l'exposant est positif puisque $k\le n$ par Q13.

En extrayant un facteur de chaque colonne, on obtient un déterminant à coefficients polynomiaux multiplié par le produit des facteurs extraits. Par conséquent,

$$\boxed{\prod_{i=1}^{k} f_i^{\,n-k+1}\mid Z_1}$$

> [!METHODE]
> L'extraction colonne par colonne prouve la divisibilité par le produit sans aucune hypothèse de coprimalité entre les $f_i$. Des divisibilités prouvées séparément sur le seul polynôme $Z_1$ ne permettraient pas, en général, la même conclusion.

### Q18
> [!INDICATION]
> Développer mentalement le déterminant par permutations. Pour calculer le degré d'un produit non nul, il suffit de connaître les ordres de dérivation qui y figurent, pas la permutation précise.

#### Solution

Écrivons $Z_2=W_k(P_1,\ldots,P_k)$ avec $P_1=X$ et $P_i=f_i^n$ pour $i\ge2$. Aucun $f_i$ n'est nul, sinon la représentation ne serait pas minimale. Dans un terme du développement du déterminant, chaque colonne $i$ fournit $P_i^{(r_i)}$ et les $r_i$ parcourent, dans un certain ordre, les entiers $0,\ldots,k-1$.

Si $r_i>\deg P_i$, le terme est nul et n'intervient pas. Sinon, pour un produit non nul, le degré de chaque facteur est exactement $\deg P_i-r_i$. Le degré du produit est par conséquent

$$\deg\left(\prod_{i=1}^kP_i^{(r_i)}\right)=\sum_{i=1}^k\deg P_i-B_k.$$

La première colonne contribue par le degré $1$ de $X$, en lieu et place du degré d'une puissance. En sommant les termes signés, il peut y avoir des compensations, mais pas d'augmentation de degré. Ainsi,

$$\boxed{\deg Z_2\le1+n\sum_{i=2}^k\deg f_i-\frac{k(k-1)}2}$$

### Q19
> [!INDICATION]
> Utiliser le diviseur de Q17 pour minorer un degré et Q18 pour majorer le même degré. Introduire la somme totale des degrés pour isoler celui de $f_1$.

#### Solution

Posons $p_i=\deg f_i$ et $S=\sum_{i=1}^k p_i$. La non-annulation de Q16 est ici indispensable : le degré de $Z_1$ est bien défini et il est au moins égal à celui du produit qui le divise. La Q17 donne donc

$$(n-k+1)S\le\deg Z_1.$$

Comme $Z_1=Z_2$, la Q18 donne de l'autre côté

$$\deg Z_1\le1+n(S-p_1)-B_k.$$

En rapprochant les deux estimations, il reste à soustraire $(n-k+1)S$ de $nS$, ce qui laisse $(k-1)S$. Il vient

$$\boxed{n p_1\le (k-1)S-B_k+1}$$

> [!METHODE]
> Les deux écritures du même déterminant ont des rôles différents : dans $Z_1$, toutes les colonnes fournissent des facteurs ; dans $Z_2$, un degré potentiellement grand est remplacé par celui de $X$. Leur comparaison fait ainsi apparaître le degré manquant $p_1$.

### Q20
> [!INDICATION]
> Le polynôme placé en première position a-t-il joué un rôle particulier dans l'identité de départ ? Choisir cet indice de façon à pouvoir majorer $S$.

> [!INDICATION]
> Examiner le signe du terme $1-B_k$. Traiter le cas où il est nul avant de conclure à une inégalité stricte.

#### Solution

Choisissons l'ordre des $f_i$ de telle sorte que $p_1$ soit le plus grand de leurs degrés. Alors $S\le kp_1$. De plus, $p_1>0$, car une somme de puissances de constantes ne vaut pas $X$. Par Q19,

$$np_1\le k(k-1)p_1+1-B_k.$$

Une seule puissance ne suffit pas : son degré serait un multiple de $n$, alors que $\deg X=1$. Donc $k\ge2$, ce qui donne $B_k\ge1$. On a déjà $n\le k(k-1)$ en divisant par $p_1>0$.

Si $k=2$, cette dernière inégalité impose $n\le2$. Pour les $n\ge3$ considérés ici, il faut donc que $k\ge3$. Cette fois $1-B_k$ est **strictement négatif**. L'inégalité avant division donne alors $np_1<k(k-1)p_1$, soit

$$\boxed{n<k(n)^2-k(n)\qquad(n\ge3)}$$

Le cas $n=2$ montre pourquoi la distinction est nécessaire : pour $k(2)=2$, le terme correctif s'annule et il y a égalité.

## Bilan

- **Déterminants de dérivées.** La formule de Leibniz se traduit par une multiplication triangulaire sur les lignes. Le changement de base des fonctions, lui, agit sur les colonnes.
- **Dépendance des fonctions.** Un wronskien nul force ici une relation sur un sous-intervalle, mais pas nécessairement sur tout $I$. Pour les fonctions représentées par leurs séries en $0$, l'élimination des premiers coefficients produit des ordres distincts et le Vandermonde empêche l'annulation du terme dominant.
- **Sommes de puissances.** Les différences finies donnent la borne constructive $k(n)\le n$. Pour la borne inférieure, les étapes décisives sont la liberté issue de la minimalité, la comparaison des degrés de deux écritures du wronskien, puis le choix d'un polynôme de degré maximal.

Comme vérification, pour $n=3$ la borne stricte exclut deux termes, tandis que la construction par différences en fournit trois : on obtient ainsi $k(3)=3$.
