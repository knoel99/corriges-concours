# HEC Option scientifique — Mathématiques II 1997 · Corrigé guidé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | GPT-6.3 Astra | max · standard | non renseignée | — |

## Présentation du sujet

L’épreuve du 24 avril 1997 dure quatre heures. Une éprouvette contient initialement quatre bactéries de type A et six de type B. Les proportions restent inchangées pendant la multiplication, mais un prélèvement aléatoire peut les modifier. Que devient la proportion de type A si l’on répète l’expérience ?

- **Préliminaire et partie 1 (Q1 à Q13).** Après la modélisation, on ramène l’effectif à trois pour calculer toute la loi par diagonalisation. La dernière question de cette partie porte sur le premier franchissement d’un seuil.
- **Partie 2, A (Q14 à Q25).** Pour un effectif quelconque, deux calculs d’espérance et une inégalité de probabilités permettent de déterminer la loi limite sans calculer les puissances d’une grande matrice.
- **Partie 2, B et C (Q26 à Q29).** On étudie la durée de coexistence des deux types, puis on interprète les résultats pour l’éprouvette initiale.

La difficulté se concentre dans le changement de base de Q8 et dans le passage d’une loi à un rang donné à un événement portant sur plusieurs rangs. Q2 à Q5 et Q14 à Q17 sont des calculs classiques. En cas de blocage sur Q8, la loi donnée au 5) a) de la partie 1 permet de reprendre à Q10. La partie 2 peut se traiter indépendamment.

On peut réserver 15 minutes à la lecture et au préliminaire, 1 h 30 à la partie 1, 1 h 25 à la section A, 35 minutes aux sections B et C et 15 minutes aux vérifications. La calculatrice est autorisée. Les repères d’origine figurent au début des solutions numérotées.

**Notations.** Chaque prélèvement a un effectif $N$. L’état initial est $X_0=k_0$ et sa fréquence de type A est $p=k_0/N$. On pose $q=1-p$. On notera $F_n=X_n/N$ et $\pi_n(i)=\mathbb P(X_n=i)$.

## Préliminaire

### Q1
> [!INDICATION]
> Distinguer les deux moments de l’expérience. À quel moment le hasard intervient-il ? Que représente un succès dans un tirage individuel ?

> [!INDICATION]
> Comparer la taille du prélèvement à celle de la population disponible. Pour interpréter (H), comparer deux histoires qui aboutissent à la même composition.

#### Solution

Pour $n\ge 1$, **$X_n$ compte les bactéries de type A dans le $n$-ième prélèvement**. Ainsi $F_n$ est leur proportion dans ce prélèvement.

Au départ, $N=10$ et $k_0=4$. La proportion initiale est donc $0{,}4$.

Supposons que $X_n=k$. Au moment du prélèvement suivant, la proportion de type A vaut encore $k/N$. Un succès consiste à obtenir une bactérie de type A. Un prélèvement sans remise dans une population finie donnerait exactement une loi hypergéométrique. Ici, retirer quelques individus parmi plusieurs milliers modifie très peu la proportion. On assimile donc les tirages à des tirages avec remise.

**Rappel de cours.** Le nombre de succès dans $N$ épreuves de Bernoulli indépendantes de même probabilité de succès $r$ suit la loi binomiale $\mathcal B(N,r)$. Dans le modèle, la loi de $X_{n+1}$ sachant que $X_n=k$ est ainsi

$$
\boxed{\mathcal B\left(N,\frac{k}{N}\right)}.
$$

L’hypothèse **(H)** traduit le fait que deux histoires de probabilité positive aboutissant au même effectif $k$ donnent la même loi pour le prélèvement suivant. La composition actuelle suffit à déterminer cette loi.

> [!PIEGE]
> L’indépendance des tirages individuels dans le modèle s’entend pour une composition fixée. Les effectifs de deux prélèvements successifs sont en général dépendants.

## Partie 1

On fixe $N=3$. Après l’étude des deux cas extrêmes en Q2, on prendra $k_0=1$ de Q3 à Q13.

On range les états dans l’ordre $0,1,2,3$ et l’on désigne par $e_i$ le vecteur de la base canonique associé à l’état $i$. Le vecteur colonne $U_n$ contient les quatre masses $\pi_n(i)$ dans cet ordre.

### Q2
> [!INDICATION]
> Examiner les conventions de l’énoncé pour les deux valeurs extrêmes du paramètre d’une loi binomiale.

#### Solution

**1)** Si $k_0=0$, chaque tirage a une probabilité nulle de donner le type A. Alors $X_1$ vaut 0 presque sûrement et l’on retrouve la même situation au rang suivant. Si $k_0=3$, la probabilité d’obtenir le type A vaut 1 et le même raisonnement s’applique à la valeur 3.

Par récurrence, à chaque rang, l’effectif vaut sa valeur initiale presque sûrement. Une intersection dénombrable d’événements de probabilité 1 a encore pour probabilité 1. **La suite est donc presque sûrement constante égale à 0 dans le premier cas et à 3 dans le second.** On dit que ces deux états sont absorbants.

### Q3
> [!INDICATION]
> Fixer l’état de départ. Écrire les quatre probabilités d’arrivée dans le même ordre que les composantes de $U_n$.

> [!INDICATION]
> Décomposer chaque probabilité au rang suivant selon les valeurs de $X_n$. Dans le produit d’une matrice par une colonne, repérer quelle partie de la matrice est multipliée par $\pi_n(k)$.

#### Solution

**2)** Si l’on part de l’état 1, la probabilité de succès est $1/3$. Dans $(2/3+z/3)^3$, choisir le terme en $z$ dans exactement $i$ facteurs revient à placer les succès. Les coefficients donnent donc les probabilités de zéro, un, deux et trois succès dans cet ordre,

$$
\left(\frac23+\frac z3\right)^3=\frac{8+12z+6z^2+z^3}{27}.
$$

En partant de 2, les rôles des deux types sont échangés. Pour obtenir $i$ individus de type A, il faut alors compter $3-i$ individus de type B, de probabilité individuelle $1/3$. On lit donc les mêmes coefficients dans l’ordre inverse.

Aux départs 0 et 3 correspondent les colonnes $e_0$ et $e_3$ d’après Q2. En plaçant chaque loi d’arrivée dans la colonne de son état de départ, on obtient

$$
A=\frac1{27}
\begin{pmatrix}
27&8&1&0\\
0&12&6&0\\
0&6&12&0\\
0&1&8&27
\end{pmatrix}.
$$

Par la formule des probabilités totales, chaque masse d’arrivée est la somme des probabilités de transition pondérées par les masses de départ,

$$
\pi_{n+1}(i)=\sum_{k=0}^3 A_{ik}\,\pi_n(k).
$$

Les colonnes d’états de probabilité nulle ne contribuent pas. La formule vaut aussi pour $n=0$ car la loi initiale est $U_0=e_1$ et la deuxième colonne est précisément la loi prescrite pour $X_1$. Finalement,

$$
\boxed{U_{n+1}=AU_n}.
$$

> [!METHODE]
> Un départ certain en $k$ donne le produit $Ae_k$. Il doit donc sélectionner la colonne d’indice $k$. Ici chaque colonne doit avoir pour somme 1.

### Q4
> [!INDICATION]
> Interpréter le produit de la ligne $V$ par une colonne de probabilités. Utiliser le premier moment de la loi correspondante.

#### Solution

**3) a)** Le vecteur $V=\begin{pmatrix}0&1&2&3\end{pmatrix}$ contient les valeurs possibles de l’effectif. Son produit par la colonne d’indice $k$ est donc l’espérance de la binomiale de paramètres $3$ et $k/3$. Cette espérance vaut $k$.

Par exemple, pour la colonne d’indice 1, le numérateur sur 27 est $12+2\times 6+3\times 1$, soit 27. En répétant le calcul pour les quatre départs, on retrouve

$$
\boxed{VA=V}.
$$

### Q5
> [!INDICATION]
> Écrire la somme qui définit l’espérance, puis utiliser l’associativité du produit matriciel pour passer du rang $n$ au rang suivant.

#### Solution

**3) b)** L’espérance de l’effectif est la somme de ses valeurs pondérées par leurs probabilités. Cela donne exactement le produit ligne par colonne

$$
\begin{aligned}
\mathbb E(X_n)&=\sum_{i=0}^3 i\,\pi_n(i)\\
&=VU_n.
\end{aligned}
$$

En utilisant successivement Q3 puis Q4, il vient

$$
\begin{aligned}
\mathbb E(X_{n+1})&=V(AU_n)\\
&=(VA)U_n\\
&=VU_n.
\end{aligned}
$$

Cette suite d’espérances est constante. Or $X_0$ vaut 1 avec certitude. On a donc, à tout rang,

$$
\boxed{\mathbb E(X_n)=1}.
$$

> [!PIEGE]
> L’espérance peut rester fixe pendant que la loi change. Ici $X_0$ est certain alors que $X_1$ peut prendre quatre valeurs.

### Q6
> [!INDICATION]
> Calculer les produits avec $27A$ pour éviter les fractions. Comparer ensuite chaque résultat au vecteur de départ, y compris les signes des deux coordonnées centrales.

#### Solution

**4) a)** Les deux colonnes proposées sont

$$
\begin{aligned}
Y_2&=\begin{pmatrix}1\\-3\\3\\-1\end{pmatrix},\\
Y_3&=\begin{pmatrix}1\\-1\\-1\\1\end{pmatrix}.
\end{aligned}
$$

Pour le premier produit, la première ligne donne $27-24+3$, soit 6. La deuxième donne $-36+18$, soit $-18$. En effectuant les deux produits complets,

$$
\begin{aligned}
27AY_2&=\begin{pmatrix}6\\-18\\18\\-6\end{pmatrix},\\
27AY_3&=\begin{pmatrix}18\\-18\\-18\\18\end{pmatrix}.
\end{aligned}
$$

Les coefficients de proportionnalité pour $27A$ sont 6 et 18. Après division par 27,

$$
\boxed{\begin{aligned}
AY_2&=\frac29Y_2,\\
AY_3&=\frac23Y_3.
\end{aligned}}
$$

### Q7
> [!INDICATION]
> Les deux colonnes extrêmes de la matrice fournissent encore des directions propres. Examiner l’indépendance des vecteurs correspondant à une même valeur propre.

#### Solution

**4) b)** D’après Q3, $Ae_0=e_0$ et $Ae_3=e_3$. Les vecteurs $e_0$ et $e_3$ sont indépendants car leurs coordonnées non nulles occupent des positions différentes.

**Rappel de cours.** Les sous-espaces propres associés à des valeurs propres distinctes sont en somme directe. On peut réunir des familles libres prises dans ces différents sous-espaces pour obtenir une famille libre.

Les deux vecteurs de Q6 sont non nuls et associés à deux valeurs propres distinctes, toutes deux différentes de 1. Avec les deux vecteurs précédents, cela donne quatre vecteurs indépendants dans $\mathbb R^4$. **La matrice $A$ est diagonalisable** et l’on obtient la base propre

$$
\boxed{(e_0,e_3,Y_2,Y_3)}.
$$

Dans cette base, les coefficients diagonaux sont dans l’ordre $1,1,2/9,2/3$. La valeur propre 1 est donc double.

### Q8
> [!INDICATION]
> Pour reconstruire une matrice dans la base canonique, calculer les images des vecteurs de cette base. Deux d’entre eux ont déjà été traités.

> [!INDICATION]
> Écrire $Y_2$ et $Y_3$ à l’aide des vecteurs canoniques. Isoler la somme et la différence des deux vecteurs centraux, puis appliquer la puissance de $A$.

#### Solution

**4) c)** Si $AY=\lambda Y$, une récurrence donne $A^nY=\lambda^nY$. Il suffit donc d’exprimer les quatre vecteurs canoniques dans la base propre. Les vecteurs $e_0$ et $e_3$ sont fixes.

Les deux coordonnées centrales de $Y_3$ sont égales, celles de $Y_2$ sont opposées. En isolant les termes correspondants, on lit directement

$$
\begin{aligned}
e_1+e_2&=e_0+e_3-Y_3,\\
e_1-e_2&=\frac13(e_0-e_3-Y_2).
\end{aligned}
$$

On additionne puis on soustrait ces relations et l’on divise par 2,

$$
\begin{aligned}
e_1&=\frac23e_0+\frac13e_3-\frac16Y_2-\frac12Y_3,\\
e_2&=\frac13e_0+\frac23e_3+\frac16Y_2-\frac12Y_3.
\end{aligned}
$$

Posons $a_n=(2/3)^n$ et $b_n=(2/9)^n$. En appliquant Q6 aux deux décompositions, on obtient

$$
\begin{aligned}
A^ne_1&=\frac23e_0+\frac13e_3-\frac{b_n}{6}Y_2-\frac{a_n}{2}Y_3,\\
A^ne_2&=\frac13e_0+\frac23e_3+\frac{b_n}{6}Y_2-\frac{a_n}{2}Y_3.
\end{aligned}
$$

En revenant aux coordonnées canoniques et en rangeant les images par colonnes, il vient

$$
\boxed{A^n=\frac16
\begin{pmatrix}
6&4-3a_n-b_n&2-3a_n+b_n&0\\
0&3(a_n+b_n)&3(a_n-b_n)&0\\
0&3(a_n-b_n)&3(a_n+b_n)&0\\
0&2-3a_n+b_n&4-3a_n-b_n&6
\end{pmatrix}}.
$$

> [!METHODE]
> Au rang zéro, les deux puissances valent 1. Les termes hors diagonale doivent alors s’annuler. Au rang 1, la deuxième colonne doit redonner les quatre probabilités calculées en Q3. Ces deux contrôles repèrent une inversion de signes ou de valeurs propres.

### Q9
> [!INDICATION]
> Partir de la loi certaine de $X_0$ et itérer Q3. Quel vecteur canonique faut-il placer à droite de la matrice obtenue en Q8 ?

#### Solution

**5) a)** À l’instant initial, l’unique masse non nulle est celle de l’état 1, donc $U_0=e_1$. Une récurrence donne $U_n=A^ne_1$. Comme la numérotation commence à zéro, on lit la **deuxième colonne** de Q8.

Avec $a_n=(2/3)^n$ et $b_n=(2/9)^n$, la loi de $X_n$ est donnée par

$$
\boxed{\begin{aligned}
\pi_n(0)&=\frac23-\frac12a_n-\frac16b_n,\\
\pi_n(1)&=\frac12(a_n+b_n),\\
\pi_n(2)&=\frac12(a_n-b_n),\\
\pi_n(3)&=\frac13-\frac12a_n+\frac16b_n.
\end{aligned}}
$$

Les deux masses centrales ont pour somme $a_n$. Celles des extrémités ont pour somme $1-a_n$, ce qui vérifie la normalisation.

### Q10
> [!INDICATION]
> Commencer par écrire les valeurs possibles de la fréquence. Pour chacune, passer à la limite dans la probabilité correspondante de Q9.

#### Solution

**5) b)** Le passage de $X_n$ à $F_n$ divise les valeurs par 3 et conserve les probabilités correspondantes. Les deux suites $a_n$ et $b_n$ tendent vers zéro car leurs raisons appartiennent à $]0,1[$.

Dans l’ordre des valeurs $0,1/3,2/3,1$ de la fréquence, on obtient d’après Q9

$$
\lim_{n\to\infty}
\begin{pmatrix}\pi_n(0)\\\pi_n(1)\\\pi_n(2)\\\pi_n(3)\end{pmatrix}
=\begin{pmatrix}\frac23\\0\\0\\\frac13\end{pmatrix}.
$$

Pour tout réel $x$, on additionne les masses aux points inférieurs ou égaux à $x$ pour obtenir la fonction de répartition. Cette somme finie passe à la limite. La suite converge donc en loi vers **une loi de Bernoulli de paramètre $1/3$**.

> [!PIEGE]
> Pour $X_n$, les masses limites sont en 0 et en 3. C’est la division par 3 qui place la seconde masse en 1.

### Q11
> [!INDICATION]
> Les nombres $x_{k+1}$ et $y_{k+1}$ concernent deux parcours qui ont le même début. Isoler ce début dans la formule des probabilités composées.

> [!INDICATION]
> Appliquer (H) à la dernière transition. Initialiser à partir de la loi de $X_1$ avant d’itérer.

#### Solution

**6) a)** Appelons $D_k$ l’événement où les $k$ premiers prélèvements donnent chacun exactement un individu de type A. Par définition, $y_k=\mathbb P(D_k)$. Pour obtenir l’événement de probabilité $x_{k+1}$, il faut réaliser $D_k$ puis obtenir 0. Pour obtenir celui de probabilité $y_{k+1}$, on prolonge le même début par 1.

Pour $D_k$ de probabilité positive, l’hypothèse (H) permet de remplacer la connaissance du parcours complet par celle de son dernier état, ici 1. On utilise alors la colonne d’indice 1 de la matrice de Q3,

$$
\begin{aligned}
x_{k+1}&=y_k\left(\frac23\right)^3\\
&=\frac8{27}y_k,\\
y_{k+1}&=y_k\,3\left(\frac13\right)\left(\frac23\right)^2\\
&=\frac49y_k.
\end{aligned}
$$

On a $y_1=4/9$, donc chaque $y_k$ est strictement positif par récurrence. La seconde relation donne une suite géométrique. On reporte sa valeur dans la première, en vérifiant séparément $x_1=8/27$. Pour tout $n\ge 1$,

$$
\boxed{\begin{aligned}
x_n&=\frac8{27}\left(\frac49\right)^{n-1},\\
y_n&=\left(\frac49\right)^n.
\end{aligned}}
$$

> [!PIEGE]
> $y_k$ impose l’état 1 à chacun des $k$ rangs. La masse $\pi_k(1)$ autorise par exemple un passage par l’état 2 suivi d’un retour à 1.

### Q12
> [!INDICATION]
> Sur $B_n$, classer les parcours selon le premier rang où l’effectif s’annule. Penser aussi aux parcours où cela ne s’est pas produit à la date $n$.

#### Solution

**6) b)** L’événement $B_n$ impose de rester dans $\{0,1\}$ pendant les $n$ premiers prélèvements. Deux possibilités se présentent.

- Si le premier 0 apparaît au rang $k$, l’effectif valait 1 à chacun des $k-1$ rangs précédents. Une fois atteint, 0 est presque sûrement conservé. Le parcours a donc pour probabilité $x_k$, y compris si $k=1$.
- Si 0 n’apparaît pas, on réalise $D_n$, de probabilité $y_n$.

Les cas sont incompatibles. En sommant et en utilisant les $n$ premiers termes d’une suite géométrique de raison $4/9$, on trouve

$$
\begin{aligned}
\mathbb P(B_n)&=\sum_{k=1}^n x_k+y_n\\
&=\frac8{27}\sum_{j=0}^{n-1}\left(\frac49\right)^j+\left(\frac49\right)^n\\
&=\frac8{15}\left[1-\left(\frac49\right)^n\right]+\left(\frac49\right)^n\\
&=\boxed{\frac8{15}+\frac7{15}\left(\frac49\right)^n}.
\end{aligned}
$$

La puissance de $4/9$ tend vers zéro. Par suite,

$$
\boxed{\lim_{n\to\infty}\mathbb P(B_n)=\frac8{15}}.
$$

### Q13
> [!INDICATION]
> Traduire « il existe un rang » en prenant le complémentaire. Examiner le sens de variation des événements $B_n$ avant de passer à la limite.

#### Solution

**6) c)** Notons $G$ l’événement où la fréquence de type A dépasse strictement $1/2$ au moins une fois. Avec trois individus, cela équivaut à observer un effectif de 2 ou 3. La fréquence initiale $1/3$ ne dépasse pas le seuil.

Pour ne jamais le dépasser, il faut réaliser simultanément tous les $B_n$. Chaque nouvel essai ajoute une condition, donc $B_{n+1}\subseteq B_n$. Par continuité décroissante des probabilités,

$$
\begin{aligned}
\mathbb P(G)&=1-\mathbb P\left(\bigcap_{n\ge 1}B_n\right)\\
&=1-\lim_{n\to\infty}\mathbb P(B_n)\\
&=\boxed{\frac7{15}}.
\end{aligned}
$$

> [!METHODE]
> Pour comprendre l’écart entre Q10 et Q13, considérer un parcours qui atteint 2 puis tombe à 0 au prélèvement suivant. Ce parcours a une probabilité strictement positive. Le type A y a été majoritaire avant de disparaître.

## Partie 2 — A. Loi de $X_n$

On revient à $N\ge 2$ et à $k_0\in\{1,\ldots,N-1\}$. La quantité $u_n=\pi_n(0)+\pi_n(N)$ mesure la probabilité qu’un seul type soit présent. Sa complémentaire $v_n=1-u_n$ mesure la probabilité de coexistence.

On va suivre deux fonctions de l’effectif. L’une distingue les deux extrémités, l’autre s’annule aux deux extrémités et reste strictement positive entre elles.

### Q14
> [!INDICATION]
> Décomposer l’événement d’arrivée en distinguant tous les états de départ. Pour un départ de probabilité nulle, raisonner sur l’intersection des événements.

#### Solution

**1)** Fixons deux indices $i$ et $k$ entre 0 et $N$. On note $t_{ik}$ la probabilité de $i$ succès sous la loi $\mathcal B(N,k/N)$.

Avec la convention $0^0=1$, on a

$$
t_{ik}=\binom Ni\left(\frac{k}{N}\right)^i\left(1-\frac{k}{N}\right)^{N-i}.
$$

Supposons que l’état de départ $k$ ait une probabilité positive au rang $n$. Par définition de la probabilité conditionnelle, la probabilité de partir de cet état puis d’arriver en $i$ vaut $\pi_n(k)t_{ik}$. Si l’état de départ est de probabilité nulle, l’intersection est aussi de probabilité nulle et le même produit vaut zéro.

Les événements obtenus pour les différents $k$ sont incompatibles et recouvrent l’événement d’arrivée. La formule des probabilités totales donne donc

$$
\boxed{\pi_{n+1}(i)=\sum_{k=0}^N\pi_n(k)\binom Ni
\left(\frac{k}{N}\right)^i\left(1-\frac{k}{N}\right)^{N-i}}.
$$

Pour $n=0$, seule la valeur $k_0$ a un poids non nul. La formule donne bien la loi $\mathcal B(N,p)$ de $X_1$.

### Q15
> [!INDICATION]
> Multiplier la formule de Q14 par la valeur d’arrivée et sommer. Inverser les deux sommes pour reconnaître un moment binomial.

#### Solution

**2)** Pour un départ $k$ fixé, les $t_{ik}$ forment une loi binomiale lorsque $i$ varie. La somme des $i\,t_{ik}$ est donc l’espérance de cette loi, soit $k$.

Toutes les sommes étant finies, on peut écrire

$$
\begin{aligned}
\mathbb E(X_{n+1})&=\sum_{i=0}^N i\sum_{k=0}^N\pi_n(k)t_{ik}\\
&=\sum_{k=0}^N\pi_n(k)\sum_{i=0}^N i\,t_{ik}\\
&=\sum_{k=0}^N k\,\pi_n(k)\\
&=\mathbb E(X_n).
\end{aligned}
$$

En remontant jusqu’au rang zéro, on trouve donc

$$
\boxed{\mathbb E(X_n)=k_0}.
$$

En particulier, la fréquence de type A a pour espérance $p$ à chaque rang.

> [!METHODE]
> Le calcul se transpose à une fonction $g$ de l’effectif. Pour chaque départ $k$, calculer la moyenne de $g$ sous la loi d’arrivée, puis pondérer cette moyenne par $\pi_n(k)$. C’est le principe utilisé en Q16.

### Q16
> [!INDICATION]
> Travailler d’abord avec une seule binomiale de paramètre de succès fixé. Développer le produit demandé et exprimer le moment d’ordre deux à l’aide de la variance.

> [!INDICATION]
> Une fois la moyenne calculée pour le départ $k$, factoriser par $k(N-k)$ avant de sommer sur les départs.

#### Solution

**3) a)** Prenons une variable $Y$ de loi $\mathcal B(N,k/N)$. On veut calculer l’espérance de $Y(N-Y)$.

**Rappel de cours.** La variance d’une binomiale de paramètres $N$ et $r$ vaut $Nr(1-r)$. L’identité $\mathbb E(Y^2)=\operatorname{Var}(Y)+\mathbb E(Y)^2$ donne ici

$$
\begin{aligned}
\mathbb E(Y^2)&=k\left(1-\frac{k}{N}\right)+k^2\\
&=\frac{k(N-k)}{N}+k^2.
\end{aligned}
$$

Comme $\mathbb E(Y)=k$, on obtient

$$
\begin{aligned}
\mathbb E[Y(N-Y)]&=Nk-k^2-\frac{k(N-k)}N\\
&=\frac{N-1}{N}k(N-k).
\end{aligned}
$$

Pour passer à l’effectif au rang suivant, on applique le calcul de Q15 avec la fonction $i\mapsto i(N-i)$. On en déduit

$$
\begin{aligned}
\mathbb E[X_{n+1}(N-X_{n+1})]
&=\sum_{k=0}^N\pi_n(k)\frac{N-1}{N}k(N-k)\\
&=\boxed{\frac{N-1}{N}\mathbb E[X_n(N-X_n)]}.
\end{aligned}
$$

### Q17
> [!INDICATION]
> Identifier la nature de la suite d’espérances dans Q16. Le premier terme se calcule avec l’effectif avant tout tirage.

#### Solution

**3) b)** Posons $Z_n=X_n(N-X_n)$. La suite des espérances est géométrique de raison $(N-1)/N$. Son terme d’indice zéro vaut $k_0(N-k_0)$ puisque l’état initial est certain. Il faut donc appliquer la raison $n$ fois,

$$
\boxed{\mathbb E(Z_n)=k_0(N-k_0)\left(1-\frac1N\right)^n}.
$$

Le produit $Z_n$ compte les couples formés d’un individu de type A et d’un individu de type B. Il donne une mesure de la coexistence que l’on pourra comparer à $v_n$.

### Q18
> [!INDICATION]
> Examiner ce qui peut arriver après un prélèvement où un seul type est représenté. Comparer les événements de présence d’un seul type à deux dates successives.

#### Solution

**4)** En partant de 0, on reste en 0 avec certitude. En partant de $N$, on reste en $N$ avec certitude. À la masse déjà présente aux deux extrémités s’ajoutent donc les arrivées depuis l’intérieur.

Plus précisément, en appliquant Q14 aux deux extrémités et en isolant les deux départs extrêmes,

$$
u_{n+1}-u_n=\sum_{k=1}^{N-1}\pi_n(k)
\left[\left(1-\frac{k}{N}\right)^N+\left(\frac{k}{N}\right)^N\right].
$$

Chaque terme est positif ou nul. Celui d’indice $k_0$ est même strictement positif. En effet, depuis l’état initial, retrouver le même effectif en un pas a une probabilité positive. Par Q14, la masse $\pi_n(k_0)$ reste donc positive par récurrence.

Les deux états extrêmes sont incompatibles, donc leur probabilité totale est majorée par 1. **La suite $(u_n)$ est croissante et convergente** par le théorème de convergence monotone des suites.

### Q19
> [!INDICATION]
> Sur l’événement dont on cherche à majorer la probabilité, minorer $X$ par le seuil. En dehors de cet événement, utiliser le signe de $X$.

#### Solution

**5) a)** Posons $D=\{X\ge a\}$. L’indicatrice $\mathbf 1_D$ vaut 1 sur $D$ et 0 ailleurs. Sur $D$, la variable $X$ vaut au moins $a$. Ailleurs, elle est positive ou nulle. On a donc partout

$$
X\ge a\,\mathbf 1_D.
$$

La variable ne prend qu’un nombre fini de valeurs, donc son espérance existe. Par croissance de l’espérance et puisque $\mathbb E(\mathbf 1_D)=\mathbb P(D)$,

$$
\mathbb E(X)\ge a\,\mathbb P(D).
$$

La division par $a>0$ donne **l’inégalité de Markov**,

$$
\boxed{\mathbb P(D)\le \frac{\mathbb E(X)}{a}}.
$$

### Q20
> [!INDICATION]
> Chercher le sommet de la parabole et comparer les valeurs aux deux bornes. Vérifier aussi le cas du plus petit effectif permis.

#### Solution

**5) b)** Pour $f(x)=x(N-x)$, la dérivée vaut $N-2x$. Si $N>2$, elle est strictement positive avant $N/2$, nulle en ce point et strictement négative après.

Ainsi $f$ croît strictement sur $[1,N/2]$ puis décroît strictement sur $[N/2,N-1]$.

La symétrie de la parabole donne la même valeur aux deux extrémités. On trouve

$$
\boxed{\begin{aligned}
\min_{[1,N-1]} f&=N-1,\\
\max_{[1,N-1]} f&=\frac{N^2}{4}.
\end{aligned}}
$$

Le minimum est atteint en 1 et en $N-1$, le maximum en $N/2$. Pour $N=2$, les trois points coïncident et $f(1)=1$.

### Q21
> [!INDICATION]
> Parmi les valeurs que peut prendre le produit de Q17, séparer celles correspondant aux deux types présents de celles correspondant à un seul type.

> [!INDICATION]
> Chercher le plus grand seuil qui laisse tous les états intérieurs dans l’événement de Q19. Utiliser le minimum obtenu en Q20.

#### Solution

**5) c)** Si $X_n$ vaut 0 ou $N$, le produit $Z_n=X_n(N-X_n)$ vaut zéro. Si les deux types coexistent, l’effectif est entier et appartient à $[1,N-1]$. Par Q20, le produit vaut alors au moins $N-1$.

L’événement de coexistence est donc exactement $\{Z_n\ge N-1\}$. Ce seuil est strictement positif car $N\ge 2$. On applique Q19 à la variable positive ou nulle $Z_n$, puis Q17,

$$
\begin{aligned}
v_n&\le\frac{\mathbb E(Z_n)}{N-1}\\
&=\frac{k_0(N-k_0)}{N-1}\left(1-\frac1N\right)^n.
\end{aligned}
$$

La borne inférieure vient de la positivité des probabilités. Pour la borne supérieure, on utilise $k_0(N-k_0)=N^2pq$. Il vient

$$
\boxed{\begin{aligned}
0&\le v_n,\\
v_n&\le pq\,\frac{N^2}{N-1}\left(1-\frac1N\right)^n.
\end{aligned}}
$$

> [!METHODE]
> Pour $N=3$, les deux états intérieurs donnent tous deux le produit 2. La majoration est alors une égalité. Avec un état initial égal à 1, elle redonne la somme des deux masses centrales calculée en Q9.

### Q22
> [!INDICATION]
> Dans la majoration de Q21, distinguer les paramètres fixés du seul facteur qui varie avec le rang.

#### Solution

**6) a)** L’effectif $N$ est fixé. La raison $r=1-1/N$ est strictement comprise entre 0 et 1. Ainsi le majorant de Q21 tend vers zéro. La borne inférieure étant zéro, le théorème d’encadrement donne

$$
\boxed{\lim_{n\to\infty}v_n=0}.
$$

La probabilité complémentaire $u_n$ tend donc vers 1.

### Q23
> [!INDICATION]
> Comparer l’événement où l’effectif vaut un entier intérieur fixé à l’événement de coexistence.

#### Solution

**6) b)** Soit $k\in\{1,\ldots,N-1\}$. Si l’effectif de type A vaut $k$, les deux types sont présents. La probabilité $\pi_n(k)$ est donc positive ou nulle et majorée par $v_n$. D’après Q22,

$$
\boxed{\lim_{n\to\infty}\pi_n(k)=0}.
$$

### Q24
> [!INDICATION]
> Les deux masses aux extrémités ont une somme de limite connue. Pour les séparer, revenir à l’espérance de Q15 et y isoler les deux termes extrêmes.

#### Solution

**6) c)** La valeur 0 n’apporte rien à l’espérance. La valeur $N$ y contribue pour $N\pi_n(N)$. Q15 donne à tout rang

$$
k_0=N\pi_n(N)+\sum_{k=1}^{N-1}k\,\pi_n(k).
$$

Il y a un nombre fixe de termes dans la somme et chacun tend vers zéro d’après Q23. On peut aussi majorer la somme par $(N-1)v_n$. En isolant la dernière masse puis en divisant par $N$, on obtient

$$
\boxed{\lim_{n\to\infty}\pi_n(N)=p}.
$$

Comme $\pi_n(0)=u_n-\pi_n(N)$ et que $u_n$ tend vers 1, il vient

$$
\boxed{\lim_{n\to\infty}\pi_n(0)=q}.
$$

> [!METHODE]
> Lorsqu’il ne reste que deux valeurs possibles à la limite, la somme des masses et l’espérance donnent deux équations. Ici le choix des valeurs 0 et $N$ rend la seconde équation particulièrement simple.

### Q25
> [!INDICATION]
> Reprendre le raisonnement de Q10. Pour un réel fixé, quelles masses faut-il additionner pour obtenir la fonction de répartition de la fréquence ?

#### Solution

**6) d)** La fréquence prend les valeurs $k/N$ avec les masses $\pi_n(k)$. Par Q23, les masses aux points strictement compris entre 0 et 1 tendent toutes vers zéro. Par Q24, la masse en 0 tend vers $q$ et celle en 1 tend vers $p$.

**Rappel de cours.** Pour établir la convergence en loi, il suffit de prouver la convergence des fonctions de répartition aux points de continuité de la fonction de répartition limite.

Ici, la somme des masses aux points inférieurs ou égaux à $x$ comporte au plus $N+1$ termes. On peut donc passer à la limite pour tout $x$.

- Sur $]-\infty,0[$, la somme est vide et vaut 0.
- Sur $[0,1[$, elle comprend la masse en 0 et éventuellement des masses intérieures. Sa limite est donc $q$.
- Sur $[1,+\infty[$, toutes les masses sont incluses et leur somme vaut 1.

C’est la fonction de répartition d’une variable de Bernoulli de paramètre $p$. Ainsi

$$
\boxed{F_n\xrightarrow{\mathcal L}\operatorname{Bernoulli}(p)}.
$$

## Partie 2 — B. Temps d’arrêt

Le sujet appelle $T$ le premier rang où l’un des deux types est seul et lui donne la valeur 0 si cela ne se produit jamais. L’état initial contient les deux types. On va relier les masses $\tau_n=\mathbb P(T=n)$ aux probabilités de coexistence déjà calculées.

### Q26
> [!INDICATION]
> Traiter d’abord l’événement exceptionnel prévu dans la définition de $T$. Comparer sa probabilité à celle d’observer les deux types à une date arbitraire.

> [!INDICATION]
> Pour un rang strictement positif, comparer la présence des deux types juste avant et juste après le prélèvement. Utiliser le caractère absorbant des deux extrémités.

#### Solution

**1)** Soit $I_n$ l’événement de coexistence au rang $n$. Sa probabilité est $v_n$. Comme $I_0$ est certain, avoir $T=0$ signifie que tous les $I_n$ sont réalisés.

La probabilité de cette intersection est majorée par chaque $v_n$. En faisant tendre $n$ vers l’infini dans cette majoration, Q22 donne

$$
\boxed{\tau_0=0}.
$$

À chaque rang, la probabilité de quitter un état extrême après l’avoir atteint est nulle. La réunion de ces événements sur tous les rangs est encore de probabilité nulle. En dehors de cette réunion, les événements $I_n$ sont décroissants.

Pour $n\ge 1$, la première disparition d’un type au rang $n$ correspond donc à $I_{n-1}\setminus I_n$, à un événement négligeable près. On soustrait les probabilités de ces deux événements emboîtés,

$$
\boxed{\tau_n=v_{n-1}-v_n}.
$$

En particulier, la formule vaut dès le rang 1 car $v_0=1$.

> [!PIEGE]
> Avant de montrer que $\mathbb P(T=0)=0$, il faut tenir compte des parcours sans absorption. Sur ces parcours les deux types sont toujours présents et pourtant $T$ vaut 0. Après la première étape de la preuve, on peut écrire $\mathbb P(T>n)=v_n$.

### Q27
> [!INDICATION]
> Remplacer la probabilité ponctuelle par la différence obtenue en Q26. Décaler l’indice dans une seule somme, puis isoler les deux termes qui n’ont pas de partenaire.

#### Solution

**2) a)** On travaille à rang fini pour conserver tous les termes de bord. En reportant Q26 et en posant $j=k-1$ dans la première somme, on obtient

$$
\begin{aligned}
\sum_{k=1}^n k\,\tau_k&=\sum_{k=1}^n k v_{k-1}-\sum_{k=1}^n k v_k\\
&=\sum_{j=0}^{n-1}(j+1)v_j-\sum_{j=1}^n jv_j\\
&=v_0+\sum_{j=1}^{n-1}v_j-nv_n\\
&=\boxed{\sum_{j=0}^{n-1}v_j-nv_n}.
\end{aligned}
$$

Aux indices communs, le coefficient de $v_j$ est la différence entre $j+1$ et $j$. Le dernier terme de la seconde somme reste seul, d’où son signe négatif.

### Q28
> [!INDICATION]
> Reprendre la vitesse de décroissance donnée par Q21. Examiner séparément la série et le terme de bord de Q27.

> [!INDICATION]
> Calculer la somme de la série géométrique qui majore la série des probabilités de coexistence. Le premier indice est zéro.

#### Solution

**2) b)** Posons $C=pqN^2/(N-1)$ et $r=1-1/N$. Q21 donne la majoration $v_n\le Cr^n$.

Puisque $r$ est strictement compris entre 0 et 1, la série de terme général $v_n$ converge par comparaison. De plus, $nv_n$ est positif ou nul et majoré par $Cnr^n$, qui tend vers zéro par croissances comparées.

Le membre de droite de Q27 admet donc une limite finie. Celui de gauche est une somme partielle de la série à termes positifs ou nuls qui définit l’espérance de $T$. **Cette espérance existe.** En passant à la limite,

$$
\begin{aligned}
\mathbb E(T)&=\sum_{j=0}^{\infty}v_j\\
&\le C\sum_{j=0}^{\infty}r^j\\
&=\frac{C}{1-r}.
\end{aligned}
$$

Comme $1-r=1/N$, on obtient

$$
\boxed{\mathbb E(T)\le pq\,\frac{N^3}{N-1}}.
$$

> [!PIEGE]
> La seule convergence de $v_n$ vers zéro ne suffirait pas. Par exemple, $1/(n+1)$ tend vers zéro alors que la série correspondante diverge. Ici la majoration géométrique justifie les deux passages à la limite.

## Partie 2 — C. Retour aux bactéries

### Q29
> [!INDICATION]
> Distinguer deux questions. La coexistence peut-elle se prolonger indéfiniment ? Comment identifier le type qui subsiste à partir des masses limites de Q24 ?

#### Solution

Dans l’exemple initial, $N=10$ et $k_0=4$. On obtient donc $p=0{,}4$ et $q=0{,}6$.

La majoration de Q21 précise ce qui se passe après un grand nombre de prélèvements. En remplaçant les paramètres par leurs valeurs, on obtient

$$
v_n\le\frac83\left(\frac9{10}\right)^n.
$$

Q26 prouve que l’un des deux types finit par disparaître presque sûrement. Dès cet instant, le type restant est seul à tous les rangs suivants, puisque les deux états extrêmes sont absorbants.

À un événement de probabilité nulle près, les événements $\{X_n=N\}$ sont croissants. Leur réunion signifie que le type A finit par être seul. Par continuité croissante, sa probabilité est la limite de $\pi_n(N)$. En raisonnant de même pour le type B et en utilisant Q24, on conclut

$$
\boxed{\begin{aligned}
\mathbb P(\text{seul le type A subsiste})&=0{,}4,\\
\mathbb P(\text{seul le type B subsiste})&=0{,}6.
\end{aligned}}
$$

**La proportion de type A se stabilise presque sûrement à 0 ou à 1.** D’après Q15, son espérance reste égale à 40 % à tout rang. Ces 40 % donnent aussi la probabilité que le type A subsiste seul.

## Bilan

- **Passer d’une loi à la suivante.** Quand les lois sont rangées en colonnes, les lois conditionnelles occupent les colonnes de la matrice de transition. Pour la mettre à la puissance $n$, décomposer les vecteurs canoniques dans une base propre suffit.
- **Choisir la quantité à suivre.** L’espérance de l’effectif conserve l’information sur la proportion initiale. Le produit des deux effectifs permet de majorer la probabilité de coexistence. Les deux calculs réunis déterminent la loi limite.
- **Distinguer une date d’un parcours.** Avec un seul individu de type A sur trois, la probabilité de dépasser un jour la moitié vaut $7/15$. Celle de subsister seul vaut $1/3$. L’écart vient des parcours où le type A perd ensuite sa majorité et disparaît.
- **Étudier une durée.** À partir des probabilités de coexistence, une différence donne la loi du temps d’arrêt et une somme donne son espérance. Pour refaire Q27 et Q28, revoir les changements d’indice dans les sommes finies et la convergence des séries géométriques.
