# Centrale-Supélec PSI — Maths 1 2020 · Corrigé guidé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | GPT-6.2 Astra | max · vitesse non renseignée | non renseignée | — |

## Présentation du sujet

Un système industriel peut absorber un certain nombre d'erreurs. Si l'on observe deux fois plus longtemps le système et que l'on double sa capacité de correction, comment évolue le risque de dépassement ? L'épreuve distingue deux réponses : un **équivalent** dans un modèle indépendant, puis une **borne supérieure** lorsque le nombre d'erreurs dépend de l'état précédent.

- **Partie I, Q1–Q10.** Les fonctions génératrices identifient la loi d'une somme de variables de Poisson. La difficulté est ensuite d'évaluer toute une queue de distribution, pas seulement son premier terme.
- **Partie II, Q11–Q27.** On démontre une partie du théorème de Perron-Frobenius. Le passage décisif est en Q15–Q21 : une inégalité triangulaire, associée à la stricte positivité d'une matrice, finit par imposer la direction d'un vecteur propre complexe.
- **Partie III, Q28–Q40.** La dépendance entre instants interdit de multiplier simplement des fonctions génératrices. Une puissance de matrice prend le relais. L'inégalité de Markov, puis une optimisation, la transforment en estimation probabiliste.

**Gestion des quatre heures.** Une répartition possible est de consacrer 50 minutes à la partie I, 1 h 35 à la partie II, 1 h 25 à la partie III et 10 minutes à la relecture. En cas de blocage sur la preuve spectrale, traiter Q28–Q30 et le code de Q33, puis reprendre la partie III avec les résultats annoncés. La calculatrice est autorisée ; en Q40, la difficulté est le sens de la comparaison, non la multiplication par $1{,}1$.

## Partie I — Cas de la loi de Poisson

**I.A — Identifier la loi de la somme.** Pour une variable à valeurs dans $\mathbb N$, le coefficient de $t^r$ dans sa fonction génératrice est la probabilité de la valeur $r$. L'intérêt de cet outil est qu'une somme de variables indépendantes conduit à un produit.

### Q1
> [!INDICATION]
> Repérer les indices dont dépend $S_n$. Utiliser l'indépendance de deux groupes de variables avant de prendre la somme.

#### Solution
Le premier groupe est $(X_1,\ldots,X_n)$ ; le second se réduit à $X_{n+1}$. Ces deux groupes sont indépendants parce que les variables de la suite sont mutuellement indépendantes. L'événement $\{S_n=s\}$ ne dépend que du premier groupe. Pour tous $s,r\in\mathbb N$, on a donc
$$
\mathbb P(S_n=s,\ X_{n+1}=r)=\mathbb P(S_n=s)\,\mathbb P(X_{n+1}=r).
$$
C'est **l'indépendance de $S_n$ et $X_{n+1}$**.

> [!PIEGE]
> L'argument utilise l'indépendance **mutuelle**. L'indépendance deux à deux de toute une famille ne permet pas en général de regrouper ainsi ses termes.

### Q2
> [!INDICATION]
> Partir de l'espérance de $t^{X_1}$, remplacer chaque probabilité par sa valeur, puis reconnaître une série entière usuelle.

#### Solution
La loi de Poisson de paramètre $1/2$ donne $\mathbb P(X_1=r)=e^{-1/2}(1/2)^r/r!$. Par définition de la fonction génératrice,
$$
\begin{aligned}
G_{X_1}(t)
&=\sum_{r=0}^{\infty}\mathbb P(X_1=r)t^r\\
&=e^{-1/2}\sum_{r=0}^{\infty}\frac{(t/2)^r}{r!}\\
&=e^{-1/2}e^{t/2}.
\end{aligned}
$$
La série converge absolument même pour $t$ négatif, car il s'agit de la série exponentielle. Ainsi
$$\boxed{G_{X_1}(t)=\exp\bigl((t-1)/2\bigr)\quad(t\in\mathbb R)}$$
On retrouve bien $G_{X_1}(1)=1$, somme des probabilités de la loi.

### Q3
> [!INDICATION]
> Écrire $t^{S_n}$ à l'aide des $t^{X_j}$. Pour utiliser la factorisation des espérances aussi lorsque $t<0$, vérifier l'intégrabilité.

#### Solution
Pour chaque $j$, l'espérance de $|t|^{X_j}$ est finie d'après Q2. Comme les variables sont indépendantes, l'espérance du produit des $|t|^{X_j}$ est le produit de ces espérances, donc est finie. On peut alors factoriser aussi le produit signé :
$$
\begin{aligned}
G_{S_n}(t)
&=\mathbb E\!\left(\prod_{j=1}^n t^{X_j}\right)\\
&=\prod_{j=1}^n G_{X_j}(t).
\end{aligned}
$$
L'indépendance a fourni le **produit** ; l'identité des lois permet de l'écrire comme une **puissance** :
$$\boxed{G_{S_n}(t)=\bigl(G_{X_1}(t)\bigr)^n}$$

### Q4
> [!INDICATION]
> Développer en puissances de $t$ l'expression trouvée. Que représente le coefficient d'ordre $r$ ?

#### Solution
En injectant Q2 dans Q3, on trouve
$$
\begin{aligned}
G_{S_n}(t)&=\exp\bigl(n(t-1)/2\bigr)\\
&=e^{-n/2}\sum_{r=0}^{\infty}\frac{(n/2)^r}{r!}\,t^r.
\end{aligned}
$$
Par unicité des coefficients d'une série entière, $\mathbb P(S_n=r)=e^{-n/2}(n/2)^r/r!$ pour tout $r\ge0$. On a donc
$$\boxed{S_n\sim\mathcal P(n/2)}$$
Le paramètre a été multiplié par $n$, conformément à l'addition des espérances.

**I.B — Estimer une queue de loi.** Les masses de Poisson sont explicites. Pour sommer celles situées au-delà de $n$, on les rapporte toutes à la masse au point $n$ ; il reste alors un facteur sans dimension à étudier.

### Q5
> [!INDICATION]
> Dans la somme des masses, utiliser comme nouvel indice la distance de la valeur prise à l'entier $n$. Prêter attention à la première valeur autorisée.

#### Solution
La variable $S_n$ est entière. Sa première valeur strictement supérieure à $n$ est $n+1$, donc
$$
\begin{aligned}
\mathbb P(S_n>n)
&=\sum_{k=1}^{\infty}\mathbb P(S_n=n+k)\\
&=e^{-n/2}\left(\frac n2\right)^n
  \sum_{k=1}^{\infty}\frac{(n/2)^k}{(n+k)!}.
\end{aligned}
$$
En multipliant par le facteur indiqué dans la question, il vient
$$\boxed{n!\left(\frac2n\right)^n\mathbb P(S_n>n)
=e^{-n/2}\sum_{k=1}^{\infty}\frac{n!\,n^k}{(n+k)!}\,2^{-k}}$$

> [!PIEGE]
> Commencer à $k=0$ calculerait $\mathbb P(S_n\ge n)$. Ici la masse en $n$ n'est pas négligeable : Q9 montrera qu'elle est équivalente à toute la queue strictement au-delà de $n$.

### Q6
> [!INDICATION]
> Simplifier les factorielles. Comparer séparément chacun des facteurs qui restent au plus petit d'entre eux et à $1$.

#### Solution
Dans $(n+k)!$, les facteurs qui ne sont pas dans $n!$ vont de $n+1$ à $n+k$. En distribuant les $k$ facteurs $n$ du numérateur, on obtient
$$
\frac{n!\,n^k}{(n+k)!}=\prod_{j=1}^{k}\frac{n}{n+j}.
$$
Chaque dénominateur est au plus $n+k$ et au moins $n$. Les facteurs sont tous positifs, de sorte que leurs bornes peuvent être multipliées :
$$\boxed{\left(\frac{n}{n+k}\right)^k\le\frac{n!\,n^k}{(n+k)!}\le1}$$

### Q7
> [!INDICATION]
> Pour une convergence normale, la majoration du terme général doit être indépendante de la variable $x$. Où le facteur $(1+kx)^{-k}$ est-il le plus grand ?

#### Solution
Pour $x\ge0$, le facteur $(1+kx)^{-k}$ est compris entre $0$ et $1$, et vaut $1$ en $x=0$. La norme uniforme de $u_k$ est donc exactement
$$
\|u_k\|_{\infty,[0,+\infty[}=2^{-k}.
$$
La série géométrique de ces normes converge, sa somme à partir de $k=1$ valant $1$. C'est précisément la **convergence normale sur tout $[0,+\infty[$**.

### Q8
> [!INDICATION]
> Considérer la somme des fonctions de Q7 comme une seule fonction $U$. À quels arguments est-elle évaluée dans la question ?

> [!INDICATION]
> Rechercher la propriété de $U$ en $0$ que garantit la convergence uniforme.

#### Solution
La convergence normale implique la convergence simple à chaque point, donc en particulier en $1/n$ pour tout entier $n\ge1$. Elle implique aussi la convergence uniforme. Comme chaque $u_k$ est continue, la fonction $U=\sum_{k\ge1}u_k$ est continue sur l'intervalle, notamment à droite en $0$.

Or la somme de l'énoncé est $U(1/n)$. Son argument tend vers $0$ et
$$
U(0)=\sum_{k=1}^{\infty}2^{-k}=1.
$$
D'où
$$\boxed{\lim_{n\to\infty}\sum_{k=1}^{\infty}\left(1+\frac{k}{n}\right)^{-k}2^{-k}=1}$$

> [!METHODE]
> Une série dépendant de $n$ peut être la valeur en $1/n$ d'une série de fonctions. La continuité de la somme en $0$ justifie alors le passage à la limite, sans manipulation formelle d'une somme infinie.

### Q9
> [!INDICATION]
> Reconnaître la masse de Poisson en $n$ dans l'équivalent proposé. Encadrer le quotient de la queue par cette masse.

#### Solution
Posons $R_n=\mathbb P(S_n>n)/\mathbb P(S_n=n)$. Diviser la somme de Q5 par la masse en $n$ laisse
$$
R_n=\sum_{k=1}^{\infty}2^{-k}\frac{n!\,n^k}{(n+k)!}.
$$
Le majorant de Q6 donne $R_n\le\sum_{k\ge1}2^{-k}=1$. Son minorant donne $R_n\ge U(1/n)$, car $(n/(n+k))^k=(1+k/n)^{-k}$. Q8 assure que la borne inférieure tend elle aussi vers $1$. Le théorème d'encadrement donne $R_n\to1$, ce qui signifie exactement
$$\boxed{\mathbb P(S_n>n)\sim e^{-n/2}\frac{(n/2)^n}{n!}}$$

### Q10
> [!INDICATION]
> Appliquer Stirling au dénominateur de Q9. Rassembler tous les facteurs élevés à la puissance $n$ avant d'étudier le facteur restant.

#### Solution
Dans la formule $n!\sim\sqrt{2\pi n}(n/e)^n$, la puissance $n^n$ simplifie celle du numérateur de Q9. Le facteur exponentiel restant est $e^{-n/2}e^n/2^n$. On en déduit
$$\boxed{\mathbb P(S_n>n)\sim\frac{1}{\sqrt{2\pi n}}\left(\frac{\sqrt e}{2}\right)^n}$$
La base $\alpha=\sqrt e/2$ est strictement positive et inférieure à $1$. Le quotient de la probabilité par $\alpha^n$ tend même vers $0$ ; en particulier, **la probabilité est un $O(\alpha^n)$**.

> [!METHODE]
> Conserver le facteur $1/\sqrt{2\pi n}$ pour un équivalent. Pour une simple majoration en $O(\alpha^n)$, il suffit que le facteur qui accompagne $\alpha^n$ reste borné.

## Partie II — Quelques résultats sur les matrices

Ici, « positive » se lit **coefficient par coefficient**. Il n'est question ni de forme quadratique ni de matrice symétrique. L'outil principal est que la multiplication par $A>0$ transforme un vecteur positif non nul en un vecteur sans aucune coordonnée nulle.

**II.A — Positivité et normalisation.**

### Q11
> [!INDICATION]
> Écrire une composante de $Ax$. Si une coordonnée de $x$ est strictement positive, dans quelles lignes du produit intervient-elle ?

#### Solution
Si $x\ge0$, chacun des produits $a_{ij}x_j$ est positif ou nul. Leur somme $(Ax)_i$ l'est également, pour tout $i$. Si de plus $x\ne0$, choisissons $j_0$ tel que $x_{j_0}>0$. Pour toute ligne $i$,
$$
(Ax)_i\ge a_{ij_0}x_{j_0}>0.
$$
Le même indice $j_0$ suffit pour toutes les lignes. Ainsi **$Ax\ge0$ dans le premier cas, et $Ax>0$ dans le second**.

### Q12
> [!INDICATION]
> Voir les colonnes de $A^{k+1}$ comme les images par $A$ des colonnes de $A^k$.

#### Solution
Pour $k=1$, le résultat est l'hypothèse sur $A$. Supposons toutes les colonnes de $A^k$ strictement positives. Ce sont en particulier des vecteurs positifs non nuls ; par Q11, leurs images par $A$ sont strictement positives. Ce sont les colonnes de $A^{k+1}$, ce qui achève la récurrence :
$$\boxed{A^k>0\quad\text{pour tout }k\ge1}$$

### Q13
> [!INDICATION]
> Si le rayon spectral était nul, quel serait le polynôme caractéristique ? Utiliser le théorème de Cayley-Hamilton, puis Q12.

#### Solution
Un rayon spectral nul signifierait que toutes les racines complexes du polynôme caractéristique sont nulles. Ce polynôme unitaire de degré $n$ serait donc $X^n$. Par Cayley-Hamilton, on en déduirait $A^n=0$, alors que tous les coefficients de $A^n$ sont strictement positifs. Ainsi $\rho(A)>0$ et la division demandée est légitime.

Diviser une matrice par le scalaire $\rho(A)$ divise toutes ses valeurs propres par ce scalaire. Le maximum de leurs modules est donc divisé par lui-même :
$$\boxed{\rho\bigl(A/\rho(A)\bigr)=1}$$

### Q14
> [!INDICATION]
> Choisir une base de diagonalisation qui ne dépend pas de $k$. Dans cette base, que devient le calcul d'une puissance ?

#### Solution
Écrivons $A=PDP^{-1}$ sur $\mathbb C$, où la diagonale de $D$ contient les valeurs propres $\lambda_i$. Les coefficients diagonaux de $D^k$ sont les $\lambda_i^k$. Si $\rho(A)<1$, chacun tend vers zéro. Les autres coefficients sont déjà nuls : $D^k$ tend donc vers la matrice nulle.

Comme $P$ et $P^{-1}$ sont fixes, la continuité du produit matriciel donne **$A^k=PD^kP^{-1}\to0$**. La suite du sujet autorise cette dernière implication sans supposer la diagonalisabilité.

**II.B — Faire apparaître la valeur propre $1$.** Après normalisation, on sait qu'il existe une valeur propre de module $1$, mais on ne sait pas encore si $1$ lui-même est valeur propre. On part donc d'un vecteur propre éventuellement complexe.

### Q15
> [!INDICATION]
> Comparer le module d'une somme de nombres complexes à la somme des modules. Utiliser ensuite l'équation propre sur la même ligne.

#### Solution
Pour une ligne $i$, on a $(Ax)_i=\lambda x_i$. Comme $|\lambda|=1$, prendre le module du membre de droite donne $|x_i|$. Dans le membre de gauche, les coefficients $a_{ij}$ sont réels positifs, donc
$$
\begin{aligned}
|x_i|
&=\left|\sum_{j=1}^n a_{ij}x_j\right|\\
&\le\sum_{j=1}^n a_{ij}|x_j|\\
&=(A|x|)_i.
\end{aligned}
$$
Cette comparaison pour chaque $i$ donne $\boxed{|x|\le A|x|}$.

### Q16
> [!INDICATION]
> Raisonner sur le vecteur d'écart. Même si l'écart n'est non nul que sur une seule coordonnée, que se passe-t-il après multiplication par $A$ ?

> [!INDICATION]
> Pour comparer deux vecteurs strictement positifs à un facteur près, examiner les quotients de leurs coordonnées de même indice.

#### Solution
Posons $d=A|x|-|x|$. Pour arriver à une contradiction en Q19, il faut éliminer **tout** cas de non-égalité : supposons donc seulement $d\ge0$ et $d\ne0$. Q11 donne $Ad>0$. Par ailleurs, $u=A|x|$ est strictement positif puisque $|x|$ est positif non nul.

Chacun des nombres $(Ad)_i/u_i$ est strictement positif. Ils sont en nombre fini : leur minimum $\eta$ est lui aussi strictement positif. Prenons $\varepsilon=\eta/2$ pour obtenir une inégalité stricte sur chaque coordonnée. Il vient $Ad>\varepsilon u$, soit
$$\boxed{A^2|x|-A|x|>\varepsilon A|x|}$$

> [!PIEGE]
> La négation de l'égalité entre deux vecteurs déjà ordonnés n'impose pas un écart strict sur **toutes** les coordonnées. C'est l'application de $A$ à l'écart non nul qui assure cette stricte positivité.

### Q17
> [!INDICATION]
> Traduire d'abord Q16 en une comparaison portant sur $Bu$, où $u=A|x|$. Chercher ensuite pourquoi la comparaison se conserve par itération.

#### Solution
Q16 s'écrit $Au-u>\varepsilon u$. En divisant par $1+\varepsilon$, il vient $Bu>u$, ce qui donne en particulier l'inégalité large au rang $1$. La matrice $B$ préserve l'ordre : si $v-w\ge0$, alors $B(v-w)\ge0$. Supposons donc $B^ku\ge u$. En multipliant par $B$, on trouve $B^{k+1}u\ge Bu$, lui-même supérieur ou égal à $u$.

La récurrence établit
$$\boxed{B^kA|x|\ge A|x|\quad(k\ge1)}$$

### Q18
> [!INDICATION]
> Calculer l'effet du facteur scalaire définissant $B$ sur le rayon spectral. Revenir à l'implication admise après Q14.

#### Solution
Le rayon spectral est multiplié par le module du facteur scalaire. Comme $\rho(A)=1$,
$$
\rho(B)=\frac{1}{1+\varepsilon}<1.
$$
La matrice $B$ n'a pas été supposée diagonalisable. C'est donc la version **admise** du résultat sur les puissances qu'il faut invoquer. Elle donne
$$\boxed{B^k\longrightarrow0}$$

### Q19
> [!INDICATION]
> Appliquer la limite matricielle de Q18 au vecteur fixe qui intervient dans la minoration de Q17.

#### Solution
Avec $u=A|x|>0$, Q18 donne $B^ku\to0$. Mais Q17 minore chaque coordonnée de $B^ku$ par la coordonnée correspondante de $u$, strictement positive et indépendante de $k$. Ces deux résultats sont incompatibles.

L'hypothèse $d\ne0$ de Q16 est donc fausse. On a **$A|x|=|x|$** et $|x|\ne0$. Cette relation montre que **$1$ est valeur propre de $A$**, quelle qu'ait été la valeur propre de module $1$ utilisée au départ.

**II.C — Unicité sur le cercle unité et dimension de l'espace propre.**

### Q20
> [!INDICATION]
> Le vecteur propre construit en Q19 est positif non nul. Exploiter le fait qu'il est aussi sa propre image par $A$.

#### Solution
Le vecteur $|x|$ possède au moins une coordonnée strictement positive. D'après Q11, $A|x|$ n'a alors que des coordonnées strictement positives. Or Q19 identifie ces deux vecteurs. Ainsi
$$\boxed{|x|=A|x|>0}$$
Nous avons trouvé un vecteur propre **réel strictement positif** pour $1$. Le raisonnement montre aussi que tout vecteur propre initial de valeur propre de module $1$ a toutes ses coordonnées non nulles.

### Q21
> [!INDICATION]
> Revenir à l'inégalité triangulaire de Q15 : d'après Q19, que sait-on de son cas d'égalité sur une ligne ?

> [!INDICATION]
> Exploiter l'argument commun des termes complexes sur cette ligne. Une multiplication par un réel strictement positif ne change pas un argument.

#### Solution
Soit $x$ un vecteur propre associé à une valeur propre $\lambda$ de module $1$. Q19 donne l'égalité, notamment sur la première ligne :
$$
\left|\sum_{j=1}^n a_{1j}x_j\right|=\sum_{j=1}^n |a_{1j}x_j|.
$$
Tous les termes sont non nuls par Q20. Le cas d'égalité donné dans l'énoncé impose qu'ils aient le même argument. Les $a_{1j}$ étant strictement positifs, les $x_j$ ont eux-mêmes le même argument. On peut donc écrire $x=\omega|x|$, avec $|\omega|=1$.

La linéarité de $A$ et Q19 donnent alors
$$
Ax=\omega A|x|=\omega|x|.
$$
Le dernier vecteur est $x$, tandis que $Ax=\lambda x$. Comme $x\ne0$, on a **$\lambda=1$**. Une seule ligne a suffi, car aucun de ses coefficients n'est nul.

### Q22
> [!INDICATION]
> Si l'on avait deux vecteurs propres indépendants pour $1$, pourrait-on former une combinaison linéaire non nulle dont la première coordonnée soit nulle ?

#### Solution
Fixons $u>0$ dans l'espace propre de $1$, ce qui est possible par Q20. Pour tout $y\in\ker(A-I_n)$, formons
$$
z=y-\frac{y_1}{u_1}\,u.
$$
Le vecteur $z$ appartient au même espace propre et sa première coordonnée est nulle. S'il était non nul, il serait un vecteur propre pour $1$, dont toutes les coordonnées devraient être non nulles d'après Q20. C'est impossible. On a donc $z=0$, si bien que $y$ est colinéaire à $u$. Il en résulte
$$\boxed{\dim\ker(A-I_n)=1}$$
La preuve vaut aussi dans l'espace complexifié, où le coefficient de colinéarité peut être complexe.

### Q23
> [!INDICATION]
> Distinguer ce qui change et ce qui ne change pas quand on multiplie une matrice par un scalaire non nul.

#### Solution
Pour une matrice $A>0$ non nécessairement normalisée, posons $C=A/\rho(A)$. Q13 garantit que $C$ est bien définie et de rayon spectral $1$. Par Q19 et Q21, $1$ est valeur propre de $C$ et toutes les autres sont de module strictement inférieur à $1$. Par Q20 et Q22, $E_1(C)$ est une droite dirigée par un vecteur strictement positif.

En revenant à $A$, les valeurs propres sont multipliées par $\rho(A)$, et $E_1(C)$ devient, sans changement de vecteurs, $E_{\rho(A)}(A)$. Cela donne toutes les assertions de la **proposition 1 : dominance de $\rho(A)$, dimension $1$ de son espace propre, direction strictement positive**.

**II.D — Limite des puissances normalisées.** Dans cette sous-partie, la diagonalisabilité permet de traiter séparément les composantes d'un vecteur dans les différents espaces propres.

### Q24
> [!INDICATION]
> Sur un espace propre, l'action d'une puissance de matrice se ramène à celle d'une puissance de scalaire.

#### Solution
Notons $\rho=\rho(A)$. Si $AY=\lambda Y$, alors, par itération,
$$
\left(\frac A\rho\right)^pY=\left(\frac\lambda\rho\right)^pY.
$$
Pour $\lambda\in S$, la dominance est stricte : $|\lambda/\rho|<1$. La puissance scalaire converge donc vers zéro, même si $\lambda$ est complexe. Par conséquent, **$Y_p\to0$ sur tout espace propre autre que $E_\rho(A)$**.

### Q25
> [!INDICATION]
> Décomposer $Y$ selon la somme directe des espaces propres. Quelle composante est fixe sous l'action de $A/\rho$ ?

> [!INDICATION]
> Pour le signe de la limite, commencer par passer à la limite dans des inégalités larges. Utiliser ensuite l'équation propre.

#### Solution
La diagonalisabilité sur $\mathbb C$ permet d'écrire, de manière unique,
$$
Y=U+\sum_{\lambda\in S}V_\lambda,
$$
avec $U\in E_\rho(A)$ et $V_\lambda\in E_\lambda(A)$. Le vecteur $U$ est précisément la projection sur $E_\rho(A)$ parallèlement à la somme des autres espaces propres. En appliquant la puissance normalisée, on trouve
$$
Y_p=U+\sum_{\lambda\in S}\left(\frac{\lambda}{\rho}\right)^pV_\lambda.
$$
Chaque terme de la somme finie tend vers zéro par Q24. Ainsi **la limite est bien le projeté $U$** ; cette projection n'a aucune raison d'être orthogonale.

Si $Y$ est réel positif, tous les $Y_p$ le sont. Leur limite $U$ est donc réelle positive. Si $U\ne0$, Q11 assure $AU>0$. L'équation $U=AU/\rho$ montre cette fois que **$U>0$**. La droite qu'il dirige est celle de la proposition 1.

> [!METHODE]
> Une limite de vecteurs strictement positifs n'est pas nécessairement strictement positive. Ici on obtient d'abord la positivité large par passage à la limite, puis la stricte positivité d'une limite non nulle grâce à l'équation propre.

**II.E — Retrouver la valeur propre dominante à l'aide de traces.**

### Q26
> [!INDICATION]
> La diagonalisabilité n'est plus supposée. Quelle réduction reste toujours possible sur $\mathbb C$ et permet de lire la trace ?

#### Solution
Sur $\mathbb C$, le polynôme caractéristique est scindé. Toute matrice $A$ est donc semblable à une matrice triangulaire supérieure $T$. Sa diagonale donne la liste des valeurs propres $\lambda_1,\ldots,\lambda_n$, **avec** leurs multiplicités algébriques.

Si $A=PTP^{-1}$, alors $A^k=PT^kP^{-1}$. Or le produit de deux matrices triangulaires supérieures est triangulaire supérieur et les coefficients diagonaux se multiplient position par position. Ainsi **$T^k$ est triangulaire de diagonale $(\lambda_1^k,\ldots,\lambda_n^k)$**. La même matrice de changement de base convient pour tous les $k$.

### Q27
> [!INDICATION]
> Dans la somme donnant la trace, isoler toutes les occurrences de $\rho(A)$. Normaliser avant de former le quotient.

#### Solution
La trace est invariante par similitude. Q26 donne donc $\operatorname{tr}(A^k)=\sum_{i=1}^n\lambda_i^k$. Notons $d$ le nombre d'occurrences de $\rho$ dans cette liste. Après division par $\rho^k$, les $d$ termes associés à $\rho$ valent $1$, tandis que chacun des autres tend vers zéro en vertu de la dominance. On a ainsi
$$
\frac{\operatorname{tr}(A^k)}{\rho^k}\longrightarrow d.
$$
La trace est strictement positive par Q12. On peut donc écrire
$$
\frac{\operatorname{tr}(A^{k+1})}{\operatorname{tr}(A^k)}
=\rho\,\frac{\operatorname{tr}(A^{k+1})/\rho^{k+1}}{\operatorname{tr}(A^k)/\rho^k}.
$$
Le dernier quotient tend vers $1$ puisque $d\ne0$. La **limite cherchée vaut $\rho(A)$**.

> [!PIEGE]
> Q22 a porté sur la dimension d'un espace propre, pas sur la multiplicité algébrique. Il est inutile d'affirmer que $d=1$ : le même facteur $d$ apparaît au numérateur et au dénominateur.

## Partie III — Une inégalité pour les chaînes de Markov

**III.A — Justification de l'existence des lois $(\Pi_n)_{n\ge1}$.** L'indice de ligne de $Q$ désigne l'état de départ, l'indice de colonne l'état d'arrivée. Cette convention fixe le sens de tous les produits matriciels probabilistes de la partie.

### Q28
> [!INDICATION]
> Fixer l'état actuel et considérer tous les états possibles à l'instant suivant.

#### Solution
Lorsque l'état actuel est $i$, le prochain état prend exactement une valeur parmi $0,\ldots,N$. Les probabilités conditionnelles des différentes issues doivent donc avoir pour somme $1$. Comme il s'agit des $q_{i,j}$ à $i$ fixé, on obtient
$$\boxed{\sum_{j=0}^N q_{i,j}=1\quad(0\le i\le N)}$$
Ce sont les **lignes** de $Q$ qui ont pour somme $1$.

### Q29
> [!INDICATION]
> Fixer cette fois l'état d'arrivée $j$. Sommer les probabilités de toutes les façons d'y arriver en un pas.

#### Solution
Pour arriver en $j$ à l'instant $n+1$, la chaîne doit avoir été dans l'un des états $i$ à l'instant $n$. La formule des probabilités totales donne
$$
\mathbb P(X_{n+1}=j)=\sum_{i=0}^N\mathbb P(X_n=i)\,q_{i,j}.
$$
Dans un produit matrice-colonne, l'indice de ligne du résultat est celui qui reste libre, ici $j$. La matrice à utiliser a donc pour coefficient de ligne $j$ et de colonne $i$ le nombre $q_{i,j}$. C'est $Q^\top$, et
$$\boxed{\Pi_{n+1}=Q^\top\Pi_n}$$

### Q30
> [!INDICATION]
> Compter le nombre de transitions effectuées entre les instants $1$ et $n$.

#### Solution
Comme $Q$ ne dépend pas du temps, chaque pas applique la même transformation $Q^\top$ à la loi colonne. Il y a $n-1$ pas à partir de l'instant $1$, donc
$$\boxed{\Pi_n=(Q^\top)^{n-1}\Pi_1}$$
Au rang $n=1$, la puissance nulle est l'identité. Ainsi, pour $Q$ donnée, aucune autre donnée que la loi de $X_1$ n'est nécessaire pour connaître **chacune des lois marginales**.

**III.B — Définition de la fonction de taux $\lambda$.** Pour étudier la somme $S_n$, on pondère chaque arrivée en $j$ par $e^{jt}$. La multiplication des poids le long d'une trajectoire fournit alors l'exponentielle de la somme.

### Q31
> [!INDICATION]
> Vérifier les hypothèses de la proposition 1 sur les coefficients de la matrice pondérée ; la somme d'une ligne n'est pas en cause.

#### Solution
Quelle que soit la valeur réelle de $t$, le facteur $e^{jt}$ est strictement positif. Comme aucune transition $q_{i,j}$ n'est nulle, tous les coefficients $a_{i,j}(t)$ sont strictement positifs. La proposition 1 s'applique à cette matrice de taille $N+1$ :
$$\boxed{\gamma(t)=\rho(A(t))>0\text{ est valeur propre dominante de }A(t)}$$
Il n'est pas nécessaire que $A(t)$ soit une matrice de transition, ni qu'elle soit diagonalisable.

### Q32
> [!INDICATION]
> Après division par une puissance de $\gamma(t)$, utiliser le résultat admis après Q25. Vérifier que le facteur qui subsiste devant cette puissance n'est pas nul.

> [!INDICATION]
> Pour contrôler le sens d'une transposition, suivre le poids de toutes les trajectoires qui se terminent en un état $j$ fixé.

#### Solution
Fixons $t$ et écrivons $A=A(t)$, $Z=Z(t)$ et $\gamma=\gamma(t)$. Avec la convention des lois en colonnes, considérons le vecteur de composantes
$$
V_j^{(n)}=\mathbb E\!\left(e^{tS_n}\mathbf1_{\{X_n=j\}}\right).
$$
Au premier instant, $V^{(1)}=Z$. Une trajectoire qui se termine en $i$ au temps $n$ et se prolonge vers $j$ acquiert un facteur de probabilité $q_{i,j}$ par la propriété de Markov, et un facteur exponentiel $e^{jt}$. Ainsi $V_j^{(n+1)}=\sum_i a_{i,j}(t)V_i^{(n)}$. La récurrence exacte pour ces vecteurs colonnes utilise donc **$A^\top$**. En sommant leurs composantes et en transposant le scalaire obtenu,
$$
\begin{aligned}
\mathbb E(e^{tS_n})&=\mathbf1^\top(A^\top)^{n-1}Z\\
&=Z^\top A^{n-1}\mathbf1.
\end{aligned}
$$

Le vecteur $\mathbf1$ est strictement positif. D'après la généralisation admise après Q25, $(A/\gamma)^{n-1}\mathbf1$ converge vers un vecteur $w>0$. Le vecteur $Z$ est positif et au moins une de ses coordonnées est non nulle, puisque la loi initiale a pour masse totale $1$. Le scalaire $c=Z^\top w$ est donc **strictement positif**. Cela donne
$$
\mathbb E(e^{tS_n})=\gamma^{n-1}\bigl(c+o(1)\bigr).
$$
En prenant le logarithme et en divisant par $n$, la contribution de $c+o(1)$ tend vers zéro, tandis que $(n-1)\ln(\gamma)/n$ tend vers $\ln(\gamma)$. Finalement,
$$\boxed{\lim_{n\to\infty}\frac{\ln\mathbb E(e^{tS_n})}{n}=\lambda(t),\qquad \lambda(t)=\ln\gamma(t)}$$

**Lecture de l'identité admise dans le sujet.** Le texte écrit $A^{n-1}Z$ au lieu de $(A^\top)^{n-1}Z$. Si l'on part directement de cette identité admise, on obtient la même limite logarithmique : $AZ/\gamma$ est strictement positif, et l'on applique la proposition généralisée à ce vecteur avec l'exposant $n-2$. Il ne faut pas supposer sans justification que $Z$ lui-même est strictement positif.

**III.C — Programmes Python.** Les quotients de traces de Q27 offrent un moyen d'approcher $\gamma(t)$ sans calculer toutes les valeurs propres.

### Q33
> [!INDICATION]
> Suivre l'exposant de la matrice stockée après chaque élévation au carré. Quelle matrice faut-il stocker avant le premier passage ?

#### Solution
L'exposant de départ est $2^0=1$. On initialise donc la variable à $M$, et non à la matrice identité :
```python
def puiss2k(M, k):
    B = M
    for _ in range(k):
        B = np.dot(B, B)
    return B
```

L'invariant est le suivant : après $r$ tours, `B` représente $M^{2^r}$. En effet, le carré de cette puissance a pour exposant $2\cdot2^r=2^{r+1}$. L'invariant est vrai à l'initialisation et préservé par la boucle. À la sortie, on a bien **$M^{2^k}$, avec exactement $k$ appels au produit matriciel**. Si $k=0$, on renvoie $M$ sans effectuer de produit.

### Q34
> [!INDICATION]
> Identifier la forme du tableau `E` et écrire l'élément d'indices `i, j` du produit `Q * E`.

> [!INDICATION]
> Distinguer l'exposant obtenu en multipliant `B` par `A` de celui que donnerait un nouveau carré de `B`.

#### Solution
Les lignes de `maxSp` s'interprètent comme suit :

- `n = Q.shape[1]` récupère le nombre de colonnes, soit $N+1$. Le tableau `E` a pour élément d'indice $j$ le nombre $e^{jt}$, le premier indice étant $0$.
- Pour NumPy, `E` est un tableau à un seul axe. Dans `Q * E`, cet axe s'aligne sur le **dernier** axe de `Q`. Ainsi `A[i, j]` vaut `Q[i, j] * E[j]`, soit $q_{i,j}e^{jt}$.
- `B` contient $A(t)^{2^k}$. Le produit `C = np.dot(A, B)` ajoute **un** à l'exposant et donne $A(t)^{2^k+1}$.

Le résultat renvoyé est donc
$$
\frac{\operatorname{tr}(A(t)^{2^k+1})}{\operatorname{tr}(A(t)^{2^k})}.
$$
La trace au dénominateur n'est pas nulle, car la matrice est strictement positive. Comme $2^k\to\infty$, Q27 donne **une approximation de $\gamma(t)$, et non de son logarithme**. Il s'agit d'une convergence mathématique ; des puissances très élevées peuvent déborder en arithmétique flottante.

> [!PIEGE]
> Le rappel de diffusion du texte décrit des colonnes toutes égales à `E`, au lieu de lignes toutes égales à `E`. Cette autre lecture formerait $DQ$ plutôt que $QD$, avec $D=\operatorname{diag}(e^{jt})_{0\le j\le N}$. Ici, exceptionnellement, elle ne changerait pas le quotient de traces : $DQ=D(QD)D^{-1}$. Elle changerait bien les coefficients de la matrice.

**III.D — Une majoration théorique et son interprétation.** L'idée est de rendre coûteuses les grandes valeurs de $S_n$ en exponentiant, puis de choisir le paramètre $t$ qui donne la meilleure majoration.

### Q35
> [!INDICATION]
> Écrire les quantificateurs de la convergence uniforme pour l'erreur $\varepsilon$. Quel paramètre ne doit pas intervenir dans le choix du rang ?

#### Solution
Soit $f_n(t)=n^{-1}\ln\mathbb E(e^{tS_n})$. La convergence uniforme **admise** dit que, pour $\varepsilon>0$ fixé, il existe $n_0$ tel que, pour tous $n\ge n_0$ et tous $t\ge0$,
$$
|f_n(t)-\lambda(t)|\le\varepsilon.
$$
On garde seulement la majoration $f_n(t)\le\lambda(t)+\varepsilon$, puis on multiplie par l'entier positif $n$ :
$$\boxed{\ln\mathbb E(e^{tS_n})\le n\bigl(\lambda(t)+\varepsilon\bigr)}$$
Le même rang $n_0$ convient pour tous les choix ultérieurs de $t$.

### Q36
> [!INDICATION]
> Pour la variable positive à laquelle on applique l'inégalité de Markov, choisir le seuil correspondant à $S_n=nam$. Traiter $t=0$ sans utiliser une stricte croissance.

#### Solution
Sur l'événement $\{S_n\ge nam\}$, on a $e^{tS_n}\ge e^{tnam}$ puisque $t\ge0$. Pour $t>0$, les deux événements sont même égaux ; pour $t=0$, l'inclusion suffit. Par l'inégalité de Markov, appliquée avec le seuil strictement positif $e^{tnam}$,
$$
\begin{aligned}
\mathbb P(S_n\ge nam)
&\le \mathbb P(e^{tS_n}\ge e^{tnam})\\
&\le e^{-tnam}\mathbb E(e^{tS_n}).
\end{aligned}
$$
L'espérance est finie, puisque $0\le S_n\le nN$. Pour $n\ge n_0$, on peut utiliser Q35 et exponentier sa majoration :
$$\boxed{\mathbb P(S_n\ge nam)\le e^{-ntam}e^{n(\lambda(t)+\varepsilon)}}$$

### Q37
> [!INDICATION]
> La même probabilité est majorée pour tous les $t\ge0$. Chercher le meilleur de ces majorants en tenant compte du signe de l'exposant.

#### Solution
Pour $n\ge n_0$, le majorant précédent s'écrit
$$
\exp\!\left[-n\bigl(tam-\lambda(t)-\varepsilon\bigr)\right].
$$
Plus $tam-\lambda(t)$ est grand, plus ce majorant est petit. On peut prendre l'infimum des majorants car le rang $n_0$ ne change pas avec $t$. Par continuité et décroissance de l'exponentielle de $-nu$, cela revient à prendre le supremum de $tam-\lambda(t)$. Ce dernier est $\lambda^*(am)$ par définition. Ainsi
$$\boxed{\mathbb P(S_n\ge nam)\le e^{-n(\lambda^*(am)-\varepsilon)}}$$

> [!METHODE]
> Il n'est pas nécessaire d'exhiber un $t$ optimal, ni même de savoir si le supremum est atteint. Une suite de valeurs de $t$ approchant le supremum fournit des majorants qui tendent vers la borne annoncée.

### Q38
> [!INDICATION]
> Interpréter d'abord $\mathbb E(S_n)/n$. Vérifier ensuite de quel côté du seuil $m$ se trouve $am$, et choisir $\varepsilon$ en conséquence.

#### Solution
Par linéarité de l'espérance,
$$
\frac{\mathbb E(S_n)}{n}=\frac1n\sum_{k=1}^n\mathbb E(X_k).
$$
Le nombre $m$ est donc **la moyenne attendue d'erreurs par instant sur une longue période**. Ce n'est pas nécessairement l'espérance au premier instant : la loi initiale n'est pas supposée stationnaire.

Vérifions que le seuil $am$ est bien supérieur à $m$. L'état $1$ existe puisque $N\ge1$. Posons $\delta=\min_i q_{i,1}>0$. À chaque instant $k\ge2$, la formule des probabilités totales donne $\mathbb P(X_k=1)\ge\delta$, donc $\mathbb E(X_k)\ge\delta$. Après moyenne et passage à la limite, $m\ge\delta>0$. Ainsi $am>m$, et par la propriété admise, $\lambda^*(am)>0$.

Choisissons $0<h<\lambda^*(am)$ et $\varepsilon>0$ assez petit pour que $\lambda^*(am)-\varepsilon\ge h$. Alors, à partir d'un certain rang,
$$\boxed{\mathbb P(S_n/n\ge am)\le e^{-nh}}$$
Le système dont la capacité cumulée est fixée à $a$ fois le niveau moyen court donc un risque de dépassement qui décroît au moins exponentiellement. L'intuition de la loi des grands nombres est qu'une moyenne observée s'écarte rarement de sa valeur de long terme. Ici on quantifie une **déviation supérieure** ; on n'a pas établi un équivalent de sa probabilité ni étudié la déviation inférieure.

**III.E — Application numérique.** Il reste deux passages du théorique au numérique : remplacer un supremum par un maximum sur un maillage, puis lire un seuil à partir de valeurs approchées.

### Q39
> [!INDICATION]
> Séparer deux remplacements : celui du domaine continu par la grille et celui des valeurs exactes de $\lambda$ par leurs approximations.

> [!INDICATION]
> Si l'on modifie chacun des termes d'une liste finie d'au plus $\delta$, de combien son maximum peut-il changer ?

#### Solution
Fixons le point $x_i$ et posons $F_i(t)=tx_i-\lambda(t)$. Avec les valeurs **exactes** sur la grille, on obtiendrait
$$
M_i=\max_{1\le j\le K}F_i(t_j)\le\lambda^*(x_i).
$$
Pour que $M_i$ soit proche du supremum, il faut d'abord que l'intervalle $[0,t_K]$ contienne un $t$ presque optimal. Il faut ensuite que le maillage de cet intervalle soit assez fin.

On peut préciser ce deuxième point sans hypothèse de dérivabilité. Comme $0\le S_n\le nN$, pour $s,t\ge0$,
$$
e^{tS_n}\le e^{nN|t-s|}e^{sS_n}.
$$
En prenant l'espérance puis le logarithme divisé par $n$, et en échangeant $s$ et $t$, on obtient $|f_n(t)-f_n(s)|\le N|t-s|$. La limite $\lambda$ vérifie la même inégalité. Par conséquent, si le pas maximal de la grille est $\Delta$, remplacer un point de $[0,t_K]$ par un point de grille distant d'au plus $\Delta$ fait varier $F_i$ d'au plus $(|x_i|+N)\Delta$.

Enfin, posons $\delta=\max_j|\widehat\lambda(t_j)-\lambda(t_j)|$. Chaque valeur optimisée sur la grille est perturbée d'au plus $\delta$. En majorant terme à terme dans les deux sens, on en déduit
$$
|\widehat\lambda^*(x_i)-M_i|\le\delta.
$$
La formule est donc **raisonnable si l'intervalle couvre les valeurs utiles de $t$, si le pas est assez petit et si les $\widehat\lambda(t_j)$ sont précises**. Pour des suites arbitraires, aucune précision n'est garantie. Si $x_i>N$, on a même $\lambda(t)\le Nt$ pour $t\ge0$, et le supremum théorique vaut $+\infty$, contrairement à un maximum sur une grille finie.

### Q40
> [!INDICATION]
> Repérer le passage d'un taux pratiquement nul à un taux nettement positif. Le très petit nombre répété en début de tableau doit-il être interprété comme un taux physique mesuré avec douze décimales ?

> [!INDICATION]
> Pour minorer le taux en $1{,}1m$, choisir un point de grille situé du bon côté de ce seuil. Garder une marge pour le $\varepsilon$ de Q37.

#### Solution
**Lecture de $m$.** La fonction exacte est nulle jusqu'à $m$, puis strictement positive. Les valeurs calculées restent à $4{,}1\times10^{-12}$ jusqu'à $x=4{,}70$. À $x=4{,}75$, on lit $5{,}1\times10^{-4}$, puis les valeurs augmentent. En interprétant le premier plateau comme un zéro numérique, on estime
$$\boxed{4{,}70\lesssim m\lesssim4{,}75\ \text{erreurs par instant}}$$

**Choix du taux.** Le seuil $1{,}1m$ se situerait alors entre $5{,}17$ et $5{,}225$ environ. Pour obtenir un taux utilisable sur tout cet intervalle, il faut regarder **en dessous** de sa borne basse. En effet, chaque fonction $x\mapsto tx-\lambda(t)$ est croissante au sens large pour $t\ge0$, donc leur supremum $\lambda^*$ l'est aussi. Si $1{,}1m\ge5{,}15$, le taux en $5{,}15$ est un minorant du taux cherché. Le tableau indique
$$
\widehat\lambda^*(5{,}15)=4{,}1\times10^{-2}.
$$
On peut donc proposer, avec une marge par rapport à cette estimation,
$$\boxed{h=0{,}030}$$

**Passage à la probabilité.** Ce dont on a rigoureusement besoin est $h<\lambda^*(1{,}1m)$. Dès que c'est le cas, on peut choisir $\varepsilon>0$ de façon que le taux de Q37 reste au moins égal à $h$. Le rang $n_0$ correspondant vérifie alors
$$
\begin{aligned}
\mathbb P(S_n>1{,}1nm)
&\le\mathbb P(S_n\ge1{,}1nm)\\
&\le e^{-nh}\qquad(n\ge n_0).
\end{aligned}
$$
Le tableau donne un **choix numérique**, non un certificat d'erreur. Pour le certifier, il suffirait par exemple de contrôler que $1{,}1m\ge5{,}15$ et que le vrai taux en $5{,}15$ est strictement supérieur à $0{,}030$. Le sujet ne donne ni ces contrôles ni de valeur explicite de $n_0$.

## Bilan

- **Queue de distribution.** Pour une loi discrète explicite, diviser la queue par la masse au seuil peut faire apparaître une série que l'on sait encadrer. Vérifier le premier indice avant tout calcul d'équivalent.
- **Positivité matricielle.** Les deux réflexes utiles sont de propager un écart positif par $A$ et, pour un vecteur complexe, de rechercher le cas d'égalité dans l'inégalité triangulaire. Ce sont eux qui font passer du module d'une valeur propre à une direction propre réelle.
- **Puissances et traces.** Une valeur propre dominante se lit soit sur l'action des puissances normalisées, soit sur un quotient de traces. La première méthode demande de vérifier qu'il subsiste une composante non nulle ; la seconde exploite la trace même en l'absence de diagonalisabilité.
- **Probabilité de dépassement.** Le moment exponentiel mesure la croissance des trajectoires pondérées. L'inégalité de Markov le convertit en majorant, et l'optimisation choisit le meilleur paramètre. À la lecture d'une table approchée, distinguer enfin le taux théorique, le taux calculé et le taux plus petit retenu pour la majoration.
