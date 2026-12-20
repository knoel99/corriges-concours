# HEC Option générale — Mathématiques II 1989 · Corrigé guidé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | GPT-6.2 Astra | max · vitesse non renseignée | non renseignée | — |
| Révision | Claude Haiku 5.5 | max · standard | 20/12/2026 | [voir le diff](https://github.com/knoel99/corriges-concours/commit/9568df909cfc027f1be1b5f95734d9c3de3d0d9d#diff-77d433a2417ab39553fb1600da2a88edb25ad24ae0cf8b8ae8135bf5973a41b4) |

## Présentation du sujet

Depuis la première case, le jeton choisit l'une des quatre cases avec la même probabilité. Depuis chacune des trois autres, sa marche est imposée. Cette dissymétrie explique qu'un choix uniforme au départ de $C_1$ ne conduise pas à des probabilités d'occupation uniformes à long terme.

- **Partie I, Q1–Q2.** Résoudre un système dont les équations sont liées. La valeur de la somme des inconnues fournit l'information qui manque pour l'unicité.
- **Partie II, Q3–Q10.** Prouver la convergence d'une suite sans supposer qu'elle est monotone. On suit le minimum et le maximum de quatre termes consécutifs, puis on traduit la récurrence en algorithme.
- **Partie III, Q11–Q16.** Relier une matrice de transition à la moyenne de la partie II. Pour compter les visites, on somme des indicatrices et on retrouve le système de la partie I.
- **Partie IV, Q17–Q22.** Distinguer être sur une case et l'atteindre **pour la première fois**. Pour la deuxième cible, on ne conserve que les trajectoires qui l'ont évitée.

**Organisation possible sur quatre heures.** Prévoir environ 20 minutes pour I, 50 pour II, 85 pour III, 60 pour IV et 25 pour les vérifications. La majoration de II.2.a et le raccord entre I et III.2.c demandent plus d'attention que de calcul. Si l'on bloque sur l'une des deux, la matrice de transition, les questions d'indicatrices et les premiers chemins de IV.1 restent accessibles.

## Partie I — Système linéaire

On cherche d'abord **quels seconds membres sont possibles**, puis **quelle solution** a la somme imposée. Ces deux questions d'existence et d'unicité ne se règlent pas par le même argument.

### Q1

**I.1 — Condition de compatibilité.**

> [!INDICATION]
> Additionner les équations avant de commencer une élimination. Que deviennent les coefficients de chaque inconnue ?

> [!INDICATION]
> Pour la réciproque, fixer provisoirement la première inconnue et parcourir les lignes de la dernière vers la deuxième. Reste-t-il une contrainte indépendante à la première ligne ?

#### Solution

Pour rendre le signe du second membre explicite, on écrit le système sous la forme normalisée $BX=Z$ : on divise les deux membres par le coefficient de $x_4$ dans la dernière ligne, qui vaut $-1$. La matrice avec ce coefficient ramené à $+1$ est

$$
B=\begin{pmatrix}
3/4&-1&0&0\\
-1/4&1&-1&0\\
-1/4&0&1&-1\\
-1/4&0&0&1
\end{pmatrix}.
$$

Le système du sujet a pour matrice $-B$ : sa forme normalisée est donc $BX=Z$ avec $z_i=-y_i$ pour tout $i$. Si l'on écrivait $BX=Y$, on aurait $z_i=y_i$ : ce n'est pas le système du sujet, et cette variante ne sert qu'à comparer les signes dans Q2.

Dans la première colonne, $3/4$ est compensé par trois coefficients $-1/4$. Dans chacune des colonnes suivantes, les deux coefficients non nuls sont $1$ et $-1$. En additionnant les équations, tous les $x_i$ disparaissent. Le second membre doit donc avoir une somme nulle.

Montrons que cela suffit. Fixons une valeur de $x_1$. La ligne 4 permet de calculer $x_4$. Une fois $x_4$ connu, la ligne 3 donne $x_3$ ; la ligne 2 donne ensuite $x_2$. La somme des premiers membres étant identiquement nulle, le premier membre de la ligne 1 vaut alors $-(z_2+z_3+z_4)$. C'est exactement $z_1$ sous la condition trouvée. On a donc l'équivalence

$$\boxed{\text{Le système est compatible si et seulement si }y_1+y_2+y_3+y_4=0.}$$

> [!PIEGE]
> Une relation entre les lignes ne fournit d'abord qu'une condition nécessaire. C'est la résolution effective de trois lignes, pour tout second membre qui satisfait cette condition, qui prouve la suffisance.

### Q2

**I.2 — Solution de somme donnée.**

> [!INDICATION]
> Choisir comme paramètre la quantité qui revient dans chacune des trois dernières lignes, plutôt que d'éliminer tous les quarts à chaque étape.

> [!INDICATION]
> Calculer d'abord les quatre composantes en fonction de ce paramètre. N'utiliser leur somme qu'à la fin.

#### Solution

Prenons $t=x_1/4$ dans l'écriture $BX=Z$. La ligne 4 dit que $x_4$ dépasse $t$ de $z_4$. La ligne 3 donne $x_3=t+x_4+z_3$, et la ligne 2 donne $x_2=t+x_3+z_2$. Il en résulte

$$
\begin{aligned}
x_1&=4t,\\
x_2&=3t+z_2+z_3+z_4,\\
x_3&=2t+z_3+z_4,\\
x_4&=t+z_4.
\end{aligned}
$$

Dans la somme, $z_2$ intervient une fois, $z_3$ deux fois et $z_4$ trois fois. Le coefficient de $t$ est $4+3+2+1=10$. Ainsi

$$\boxed{t=\frac{a-z_2-2z_3-3z_4}{10}.}$$

Ces quatre expressions donnent la solution unique, car imposer $a$ fixe le seul paramètre libre. Explicitement :

- pour le système du sujet, dont la dernière équation est $x_1/4-x_4=y_4$, prendre $z_j=-y_j$ : $t=(a+y_2+2y_3+3y_4)/10$ et le quadruplet $(4t,\,3t-y_2-y_3-y_4,\,2t-y_3-y_4,\,t-y_4)$ ;
- pour la variante $BX=Y$, dont la dernière équation est $x_4-x_1/4=y_4$ (ce n'est pas celle du sujet), prendre $z_j=y_j$ dans les formules.

> [!METHODE]
> Pour contrôler les coefficients, annuler le second membre. Les solutions sont alors les multiples de $(4,3,2,1)$. Leur somme n'est nulle que pour le multiple nul : prescrire une somme distingue bien une unique solution.

## Partie II — Suite définie par une moyenne

Le nouveau terme remplace le plus ancien dans une fenêtre de quatre termes. L'outil de cours est le théorème de convergence monotone, mais il s'applique **aux bornes de la fenêtre**, non directement aux termes $p_n$.

### Q3

**II.1.a — Monotonie des extrema.**

> [!INDICATION]
> Comparer les deux fenêtres commençant aux indices $n$ et $n+1$. Pour leur partie commune, aucun calcul n'est nécessaire.

#### Solution

Par définition, $m_n$ et $M_n$ sont les extrema de $p_n,p_{n+1},p_{n+2},p_{n+3}$. Trois de ces termes, ceux d'indices $n+1,n+2,n+3$, restent dans la fenêtre suivante. Ils sont déjà compris entre $m_n$ et $M_n$.

Le seul nouvel entrant est

$$p_{n+4}=\frac14\sum_{j=0}^3p_{n+j}.$$

Dans cette somme, chaque terme est au moins $m_n$ et au plus $M_n$. La division par quatre donne donc aussi $m_n\le p_{n+4}\le M_n$. Le nouvel intervalle des valeurs est inclus dans le précédent :

$$[m_{n+1},M_{n+1}]\subseteq[m_n,M_n].$$

En lisant l'inclusion à gauche puis à droite, on conclut : **$(m_n)$ est croissante et $(M_n)$ est décroissante**, au sens large.

### Q4

**II.1.b — Bornes valables à tout rang.**

> [!INDICATION]
> Distinguer l'appartenance de $p_n$ à sa propre fenêtre et la comparaison des bornes de cette fenêtre avec celles du départ.

#### Solution

Le terme $p_n$ fait partie de la famille qui définit $m_n$ et $M_n$. Il vérifie donc $m_n\le p_n\le M_n$. En outre, depuis le rang 0, la borne inférieure n'a pu que croître et la borne supérieure n'a pu que décroître. Pour tout entier $n\ge0$,

$$\boxed{m_0\le m_n\le p_n\le M_n\le M_0.}$$

On dispose ainsi de bornes **fixes**, calculables avec les quatre données initiales, pour les trois suites.

### Q5

**II.1.c — Existence et ordre des limites.**

> [!INDICATION]
> Pour chacune des deux suites monotones, chercher une borne du côté nécessaire au théorème de convergence.

#### Solution

La suite $(m_n)$ est croissante et admet $M_0$ pour majorant. Elle converge vers une limite finie $m$. De même, la suite $(M_n)$ est décroissante et minorée par $m_0$ ; notons $M$ sa limite. Pour tout $n$ on a $m_n\le M_n$. La conservation de l'ordre au passage à la limite donne

$$\boxed{m\le M.}$$

À ce stade, on sait seulement que les deux bords se stabilisent. Rien dans le seul théorème de convergence monotone n'oblige leurs limites à coïncider.

### Q6

**II.2.a — Majoration améliorée.**

> [!INDICATION]
> Remplacer les quatre termes par leur maximum est trop grossier. L'un des quatre a une valeur connue plus précisément.

> [!INDICATION]
> Pour estimer un maximum quatre rangs plus loin, il faut estimer chacun de ses quatre termes avec le même majorant. Bien distinguer l'indice de la moyenne et l'indice du maximum.

#### Solution

Un indice parmi $n,n+1,n+2,n+3$ réalise le minimum $m_n$. Gardons cette valeur exacte et majorons seulement les trois autres par $M_n$. La moyenne vérifie

$$p_{n+4}\le\frac34M_n+\frac14m_n.$$

La suite $(m_n)$ croît vers $m$, donc $m_n\le m$. On peut relâcher l'estimation en

$$p_{n+4}\le\frac34M_n+\frac14m.$$

L'intérêt est que le second terme du majorant ne dépend plus de $n$. Appliquons maintenant cette estimation au rang $n+j$, avec $0\le j\le3$ :

$$p_{n+j+4}\le\frac34M_{n+j}+\frac14m.$$

Comme les maxima décroissent, $M_{n+j}\le M_n$. Les quatre termes $p_{n+4},p_{n+5},p_{n+6},p_{n+7}$ ont donc tous pour majorant $(3M_n+m)/4$. Prendre leur maximum donne exactement

$$\boxed{M_{n+4}\le\frac34M_n+\frac14m.}$$

> [!PIEGE]
> Majorer $p_{n+4}$ ne suffit pas pour majorer $M_{n+4}$ : le premier n'est qu'un des quatre candidats au maximum.

### Q7

**II.2.b — Coïncidence des limites.**

> [!INDICATION]
> Une translation de quatre indices ne change pas la limite d'une suite convergente. Comparer ensuite l'inégalité obtenue avec celle de II.1.c.

#### Solution

Dans l'inégalité de Q6, $M_{n+4}$ tend vers $M$ et $M_n$ également. Il vient

$$M\le\frac{3M+m}{4}.$$

En multipliant par quatre, puis en retranchant $3M$, on trouve $M\le m$. Comme on avait déjà $m\le M$, on conclut que $\boxed{m=M}$.

C'est l'information apportée par le terme minimal conservé dans la moyenne : s'il subsistait un écart strict entre les limites, le majorant obtenu serait strictement inférieur à $M$.

### Q8

**II.2.c — Convergence des termes.**

> [!INDICATION]
> Revenir à l'encadrement de $p_n$. A-t-on besoin de connaître le signe de $p_{n+1}-p_n$ ?

#### Solution

Le terme $p_n$ se trouve entre $m_n$ et $M_n$. Le bord inférieur et le bord supérieur tendent désormais vers le même réel. Par le théorème d'encadrement,

$$\boxed{p_n\longrightarrow m=M.}$$

La preuve fonctionne pour quatre termes initiaux réels quelconques. Elle ne fait intervenir ni positivité des $p_n$, ni croissance des $p_n$.

### Q9

**II.3.a — Algorithme en français.**

> [!INDICATION]
> Au moment de calculer un nouveau terme, les quatre précédents doivent encore être disponibles. Prévoir aussi une demande portant sur moins de quatre termes.

#### Solution

On initialise avec $p_0=1$ et $p_1=1/4$. Les deux autres données se simplifient en $p_2=5/16$ et $p_3=25/64$. On peut garder une liste indexée à partir de zéro :

```text
Lire un entier naturel N.
Écrire, dans l'ordre, 1, 1/4, 5/16 et 25/64 dans une liste L.
Pour k allant de 4 à N inclus :
    Prendre les éléments de L d'indices k-4, k-3, k-2 et k-1.
    Calculer leur moyenne arithmétique.
    Ajouter cette moyenne à L, à l'indice k.
Fin pour.
Pour k allant de 0 à N inclus :
    Afficher k et l'élément de L d'indice k.
Fin pour.
```

Avant l'ajout d'indice $k$, la liste contient les valeurs exactes jusqu'à $p_{k-1}$ si les opérations sont exactes. La récurrence assure donc que la valeur ajoutée est bien $p_k$. Lorsque $N<4$, on n'ajoute rien et on affiche uniquement les termes demandés.

> [!METHODE]
> Si l'on affiche les termes au fur et à mesure, quatre mémoires suffisent. Calculer la moyenne avant d'effacer la plus ancienne valeur, puis décaler la fenêtre d'un cran.

### Q10

**II.3.b — Calcul et encadrement de la limite.**

> [!INDICATION]
> Le dernier terme affiché est une approximation, pas une borne garantie. Chercher plutôt le dernier intervalle dont on connaît les deux extrémités.

#### Solution

Le premier terme calculé, $p_4$, est la somme des quatre données divisée par quatre, soit $125/256$. Pour $p_5$, on retire $p_0$ de la fenêtre et on y fait entrer $p_4$. En poursuivant de la même manière, on trouve :

| Indice | Fraction exacte | Décimale, arrondie si nécessaire |
|---:|---:|---:|
| 0 | $1$ | $1$ |
| 1 | $1/4$ | $0{,}25$ |
| 2 | $5/16$ | $0{,}3125$ |
| 3 | $25/64$ | $0{,}390625$ |
| 4 | $125/256$ | $0{,}48828125$ |
| 5 | $369/1024$ | $0{,}3603515625$ |
| 6 | $1589/4096$ | $0{,}3879394531$ |
| 7 | $6665/16384$ | $0{,}4067993164$ |
| 8 | $26925/65536$ | $0{,}4108428955$ |
| 9 | $102625/262144$ | $0{,}3914833069$ |
| 10 | $418661/1048576$ | $0{,}3992662430$ |

Les indices 7 à 10 forment la dernière fenêtre entièrement connue. Son minimum est atteint à l'indice 9 et son maximum à l'indice 8. Toutes les fenêtres ultérieures sont contenues dans celle-ci au sens de leurs intervalles de valeurs. La limite $\ell$ appartient donc à $[p_9,p_8]$ :

$$\boxed{\frac{102625}{262144}\le\ell\le\frac{26925}{65536}.}$$

Un encadrement décimal arrondi **vers l'extérieur** est $0{,}39148<\ell<0{,}41085$.

**Contrôle exact.** La quantité $H_n=p_n+2p_{n+1}+3p_{n+2}+4p_{n+3}$ est conservée. En effet,

$$H_{n+1}-H_n=4p_{n+4}-(p_n+p_{n+1}+p_{n+2}+p_{n+3})=0.$$

Ici $H_0=4$. Comme les quatre termes décalés convergent vers $\ell$, on a $10\ell=4$. La valeur exacte $2/5$ est bien dans l'intervalle numérique demandé.

## Partie III — Positions et nombres de visites

On passe de la position à une date donnée au nombre de visites jusqu'à cette date. La première s'étudie par les probabilités totales ; le second, par les sommes d'indicatrices. La convention importante est que les probabilités de position sont rangées **en colonne**.

### Q11

**III.1.a — Matrice de transition.**

> [!INDICATION]
> Fixer la case de départ pendant un pas et inscrire les probabilités des quatre destinations. Dans quelle direction de la matrice doit-on les ranger pour multiplier $Q_n$ à gauche ?

#### Solution

Écrivons $Q_n=(q(n,1),q(n,2),q(n,3),q(n,4))^\top$. Pour obtenir la probabilité d'arrivée en $C_i$, on somme, sur les départs en $C_j$, la probabilité $q(n,j)$ multipliée par la probabilité de passer de $C_j$ à $C_i$. Cette dernière probabilité est donc le coefficient $A_{ij}$.

Depuis $C_1$, les quatre probabilités valent $1/4$ : c'est la première colonne. Depuis $C_2$, le jeton arrive nécessairement en $C_1$ : la deuxième colonne est $(1,0,0,0)^\top$. Les deux dernières colonnes traduisent de même $C_3\to C_2$ et $C_4\to C_3$. Ainsi

$$
A=\begin{pmatrix}
1/4&1&0&0\\
1/4&0&1&0\\
1/4&0&0&1\\
1/4&0&0&0
\end{pmatrix},
$$

et $\boxed{Q_{n+1}=AQ_n}$, à partir de $Q_0=(1,0,0,0)^\top$.

> [!PIEGE]
> Ce sont les **colonnes** qui somment à $1$. Un contrôle immédiat consiste à calculer $AQ_0$ : on doit retrouver le choix uniforme au premier pas.

### Q12

**III.1.b — Récurrence scalaire et limites de position.**

> [!INDICATION]
> Partir de la case pour laquelle il n'y a qu'une provenance possible. Remonter ensuite d'une ligne de la matrice en avançant d'un instant.

> [!INDICATION]
> Une fois la récurrence de la partie II reconnue, elle donne l'existence d'une limite. Pour identifier sa valeur, utiliser la somme des probabilités.

#### Solution

Posons $u_n=q(n,1)$. La dernière ligne donne immédiatement $q(n+1,4)=u_n/4$. À l'instant suivant, la masse en $C_3$ comprend un quart de la masse qui était en $C_1$, ainsi que toute celle qui était en $C_4$. D'où

$$
\begin{aligned}
q(n+2,3)&=\tfrac14 u_{n+1}+q(n+1,4)\\
&=\tfrac14(u_n+u_{n+1}).
\end{aligned}
$$

On répète le raisonnement pour l'arrivée en $C_2$, puis pour celle en $C_1$ :

$$
\begin{aligned}
q(n+3,2)&=\tfrac14u_{n+2}+q(n+2,3)\\
&=\tfrac14(u_n+u_{n+1}+u_{n+2}),\\
u_{n+4}&=\tfrac14u_{n+3}+q(n+3,2)\\
&=\tfrac14(u_n+u_{n+1}+u_{n+2}+u_{n+3}).
\end{aligned}
$$

La dernière identité est la récurrence de la partie II. Les quatre premières valeurs, $q(0,1)=1$, $q(1,1)=1/4$, $q(2,1)=5/16$ et $q(3,1)=25/64$, sont les $p_0,\dots,p_3$ de la partie II (on les obtient en itérant $A$ depuis $Q_0$). Les suites $(u_n)$ et $(p_n)$ vérifient donc la même relation d'ordre 4 avec les mêmes conditions initiales : $u_n=p_n$ pour tout $n$. Ainsi $(u_n)$ converge vers $L=\lim p_n$, et l'encadrement de II.3.b lui est applicable (**III.1.c**). Les trois autres identités donnent les limites des probabilités en $C_4,C_3,C_2$ : un décalage fixe d'indice ne modifie pas une limite. En rangeant cette fois les cases dans l'ordre $C_1,C_2,C_3,C_4$, on trouve le vecteur limite $(L,3L/4,L/2,L/4)^\top$, donc quatre suites convergentes.

**III.1.d)** Le jeton est toujours sur l'une de ces quatre cases. La somme des coordonnées vaut $1$ à tout rang, donc également à la limite. Il vient $5L/2=1$. En notant $\pi$ le vecteur limite,

$$\boxed{\pi=\frac1{10}(4,3,2,1)^\top.}$$

> [!METHODE]
> Résoudre l'équation $A\pi=\pi$ permettrait d'identifier un vecteur limite **s'il existe**. Ici, c'est la récurrence scalaire, et non cette équation seule, qui prouve la convergence.

### Q13

**III.2.a — Somme des nombres de passages.**

> [!INDICATION]
> Sur une trajectoire fixée, compter d'abord toutes les cases occupées à un même instant. Ne pas oublier l'instant initial.

#### Solution

Pour chaque $k$, exactement une des variables $Z(k,1),\ldots,Z(k,4)$ vaut 1. Les trois autres valent 0. On peut donc sommer dans l'ordre « instants, puis cases » :

$$
\begin{aligned}
\sum_{i=1}^4Y(n,i)
&=\sum_{k=0}^n\sum_{i=1}^4Z(k,i)\\
&=\sum_{k=0}^n1\\
&=n+1.
\end{aligned}
$$

C'est une **égalité sur chaque trajectoire**, avant toute prise d'espérance. En particulier, au rang $n=0$, on compte déjà une visite à $C_1$.

### Q14

**III.2.b — Des indicatrices au vecteur des espérances.**

> [!INDICATION]
> Calculer l'espérance d'une variable qui ne vaut que 0 ou 1, puis utiliser la linéarité sur les instants.

#### Solution

La variable $Z(n,i)$ vaut $1$ avec probabilité $q(n,i)$ et $0$ avec la probabilité complémentaire. Par définition de l'espérance,

$$\mathbb E[Z(n,i)]=q(n,i).$$

Le nombre de visites $Y(n,i)$ est la somme des indicatrices depuis $k=0$ jusqu'à $k=n$. Par conséquent

$$\mathbb E[Y(n,i)]=\sum_{k=0}^n q(k,i).$$

En rassemblant ces égalités dans l'ordre des cases, on obtient pour le vecteur colonne $E_n$ des espérances :

$$\boxed{E_n=Q_0+Q_1+\cdots+Q_n.}$$

> [!PIEGE]
> Les positions à deux instants successifs sont en général dépendantes. L'indépendance n'est pas une hypothèse de la linéarité de l'espérance.

### Q15

**III.2.c — Expressions exactes des quatre espérances.**

> [!INDICATION]
> Multiplier la somme de Q14 par $A$. En la comparant à la somme de départ, repérer les deux termes qui ne s'annulent pas.

> [!INDICATION]
> Identifier séparément la matrice, le second membre et la somme prescrite de la partie I. Le second membre fait intervenir un instant postérieur au dernier instant compté.

#### Solution

Multiplions $E_n$ par $A$. Chaque $Q_k$ est transformé en $Q_{k+1}$, donc $AE_n$ est la somme des vecteurs de $Q_1$ à $Q_{n+1}$. Dans la différence, il reste les deux extrémités :

$$\boxed{(I_4-A)E_n=Q_0-Q_{n+1}.}$$

Si l'on soustrait dans l'autre sens, on obtient $(A-I_4)E_n=Q_{n+1}-Q_0$. D'autre part, la somme des visites est certaine, d'après Q13. Son espérance est encore $n+1$ :

$$\sum_{i=1}^4\mathbb E[Y(n,i)]=n+1.$$

Nous sommes exactement dans la situation de I.2. En effet :

- la matrice $I_4-A$ est la matrice normalisée $B$ ;
- le second membre $Q_0-Q_{n+1}$ a une somme nulle, car chacun de ces deux vecteurs représente une loi de probabilité ;
- en posant $s_j=q(n+1,j)$, les composantes 2, 3, 4 de ce second membre sont $-s_2,-s_3,-s_4$ ;
- la contrainte de somme est $a=n+1$.

La formule de Q2 pour le paramètre devient ainsi

$$t_n=\frac{n+1+s_2+2s_3+3s_4}{10}.$$

Il reste à reporter, sans changer une deuxième fois le signe du second membre :

$$
\begin{aligned}
\mathbb E[Y(n,1)]&=4t_n,\\
\mathbb E[Y(n,2)]&=3t_n-s_2-s_3-s_4,\\
\mathbb E[Y(n,3)]&=2t_n-s_3-s_4,\\
\mathbb E[Y(n,4)]&=t_n-s_4.
\end{aligned}
$$

**Vérification au départ.** Pour $n=0$, les $s_j$ valent $1/4$, car ils concernent l'instant **1**. On trouve $t_0=1/4$, puis $E_0=(1,0,0,0)^\top$, comme il se doit.

> [!METHODE]
> La matrice $I_4-A$ est singulière : il ne faut pas écrire son inverse pour sommer les $Q_k$. La somme des composantes de $E_n$, connue par le comptage, remplace précisément l'équation manquante.

### Q16

**III.2.d — Terme linéaire et terme constant.**

> [!INDICATION]
> Évitez de diviser toute l'expression par $n$ : cela effacerait le terme constant recherché. Isoler plutôt la dépendance en $n$ dans $t_n$.

> [!INDICATION]
> Remplacer les trois probabilités terminales par « limite plus reste tendant vers zéro ». Dans une combinaison linéaire fixe, les restes auront encore cette propriété.

#### Solution

Dans l'ordre $2,3,4$, les $s_j$ tendent vers $3/10,2/10,1/10$. La combinaison pondérée dans $t_n$ tend donc vers

$$\frac3{10}+2\frac2{10}+3\frac1{10}=1.$$

Il y a **deux** unités à ajouter à $n$ dans le développement du numérateur de $t_n$ : celle de $n+1$ et celle de cette limite. Ainsi

$$t_n=\frac{n+2}{10}+o(1).$$

Par exemple, pour $C_2$, le terme constant apporté par $3t_n$ vaut $6/10$. On lui retranche la limite de $s_2+s_3+s_4$, qui vaut elle aussi $6/10$. Le terme constant pour cette case est donc nul. Les quatre substitutions donnent :

| Case | Coefficient $f_i$ de $n$ | Constante $g_i$ |
|---|---:|---:|
| $C_1$ | $4/10$ | $8/10$ |
| $C_2$ | $3/10$ | $0$ |
| $C_3$ | $2/10$ | $4/10-3/10=1/10$ |
| $C_4$ | $1/10$ | $2/10-1/10=1/10$ |

En posant $\varepsilon_i(n)=\mathbb E[Y(n,i)]-f_i n-g_i$, il ne reste que des combinaisons des $s_j-\pi_j$, donc $\varepsilon_i(n)\to0$. On vérifie que les $f_i$ ont pour somme $1$ et les $g_i$ également, en accord avec le total exact $n+1$.

## Partie IV — Temps de premier passage

On part toujours de $C_1$. Pour $U$, une fois connue la première sortie de $C_1$, le trajet jusqu'à $C_2$ est déterminé. Pour $V$, une sortie vers $C_2$ peut au contraire ramener le jeton au départ **sans** qu'il ait touché la cible $C_3$.

### Q17

**IV.1.a — Loi du premier passage en $C_2$.**

> [!INDICATION]
> Décrire tout le début d'une trajectoire par deux données : quand quitte-t-elle $C_1$ pour la première fois et vers quelle case ?

> [!INDICATION]
> Pour une date de visite imposée, remonter le trajet déterministe depuis chacune des trois cases de sortie possibles. Certaines dates de sortie ne sont pas admissibles quand $n$ est petit.

#### Solution

Supposons que la première sortie de $C_1$ se fasse à l'instant $k$ et ait pour destination $C_j$, où $2\le j\le4$. Il a fallu rester $k-1$ fois sur $C_1$, puis choisir cette destination précise. La probabilité de ce début de trajectoire vaut $4^{-(k-1)}(1/4)=4^{-k}$.

Une fois en $C_j$, il reste $j-2$ déplacements déterministes jusqu'à $C_2$. Pour que $U=n$, les possibilités sont donc :

| Destination à la première sortie | Instant de sortie nécessaire | Condition |
|---|---:|---:|
| $C_2$ | $n$ | $n\ge1$ |
| $C_3$ | $n-1$ | $n\ge2$ |
| $C_4$ | $n-2$ | $n\ge3$ |

Ces situations sont disjointes. À $n=1$, seule la première ligne contribue : $\mathbb P(U=1)=1/4$. À $n=2$, les deux premières donnent $1/16+1/4=5/16$. À partir de $n=3$, on trouve

$$
\begin{aligned}
\mathbb P(U=n)
&=4^{-n}+4^{-(n-1)}+4^{-(n-2)}\\
&=21\,4^{-n}.
\end{aligned}
$$

Le facteur $21$ ne compte pas des trajectoires équiprobables de sortie : il provient de la mise au même dénominateur de trois probabilités différentes.

### Q18

**IV.1.b — Vérification de la masse totale.**

> [!INDICATION]
> Séparer les deux premières probabilités. Dans la série restante, identifier le premier terme autant que la raison.

#### Solution

La suite $\mathbb P(U=n)$ est géométrique seulement à partir du rang 3. La somme de cette partie est

$$\sum_{n=3}^{\infty}21\,4^{-n}=\frac{21}{64}\frac{1}{1-1/4}=\frac7{16}.$$

Les rangs 1 et 2 apportent ensemble $1/4+5/16=9/16$. Ainsi

$$\boxed{\sum_{n=1}^{\infty}\mathbb P(U=n)=1.}$$

Probabilistement, le seul obstacle à la visite de $C_2$ serait de rester à jamais en $C_1$ : toute sortie conduit à $C_2$ en au plus deux pas supplémentaires. Or la probabilité de rester les $k$ premiers pas sur $C_1$ vaut $4^{-k}$, qui tend vers zéro.

### Q19

**IV.1.c — Espérance de $U$.**

> [!INDICATION]
> Plutôt que de sommer une loi avec deux cas particuliers, décomposer le temps total en durée d'attente de la première sortie et durée du trajet qui suit.

#### Solution

Soit $K$ l'instant de la première sortie de $C_1$ et $J$ l'indice de sa destination. La décomposition des trajectoires de Q17 donne $U=K+(J-2)$.

Tant que le jeton est en $C_1$, il en sort au pas suivant avec probabilité $3/4$. Ainsi $K$ suit la loi géométrique sur les entiers à partir de 1, de paramètre $3/4$. Son espérance vaut $4/3$. Pour chaque destination $j=2,3,4$, on peut sommer sur les dates de sortie :

$$\mathbb P(J=j)=\sum_{k=1}^{\infty}4^{-k}=\frac13.$$

Le délai $J-2$ prend donc les valeurs $0,1,2$ avec les mêmes probabilités. Son espérance est $1$. La linéarité de l'espérance donne

$$\boxed{\mathbb E[U]=\frac43+1=\frac73.}$$

Cette décomposition distingue le pas où l'on **sort** de $C_1$, déjà compté par $K$, des pas supplémentaires où l'on descend vers $C_2$.

### Q20

**IV.2.a — Probabilité d'être en $C_1$ sans avoir visité $C_3$.**

> [!INDICATION]
> Examiner les deux dernières positions possibles avant une arrivée en $C_1$. Si le jeton vient de $C_2$, quelle provenance de $C_2$ est désormais interdite ?

> [!INDICATION]
> Pour résoudre la récurrence, tester une suite de la forme $x^n$. Les deux valeurs initiales permettront de sélectionner une combinaison des deux suites obtenues.

#### Solution

Écrivons $a_n=r(n,1)$. L'événement pris en compte impose deux choses : être en $C_1$ à l'instant $n$ et n'avoir jamais visité $C_3$ jusqu'à cet instant. Au départ, c'est certain, donc $a_0=1$. Après un pas, il faut avoir choisi $C_1$ depuis $C_1$, donc $a_1=1/4$.

Pour $n\ge2$, il y a deux fins de trajectoire possibles :

- le jeton était en $C_1$ sans avoir touché la cible et y reste : contribution $a_{n-1}/4$ ;
- le jeton était en $C_2$ et retourne certainement en $C_1$. Il ne peut pas être venu de $C_3$ à l'instant précédent ; il a donc suivi $C_1\to C_2\to C_1$, de probabilité conditionnelle $1/4$ depuis $C_1$ : contribution $a_{n-2}/4$.

Cela prouve la relation

$$a_n=\frac14(a_{n-1}+a_{n-2}).$$

L'équation caractéristique est $4x^2-x-1=0$, de discriminant $17$. Ses racines distinctes sont

$$\lambda_\pm=\frac{1\pm\sqrt{17}}8.$$

Les puissances de chacune satisfont la récurrence. Pour ajuster les coefficients aux valeurs initiales, on peut remarquer que la différence $\lambda_+^{n+1}-\lambda_-^{n+1}$ vaut $\lambda_+-\lambda_-$ au rang 0. Au rang 1, elle vaut ce même facteur multiplié par $\lambda_++\lambda_-=1/4$. La formule normalisée possède donc les deux bonnes valeurs initiales :

$$\boxed{a_n=\frac{\lambda_+^{\,n+1}-\lambda_-^{\,n+1}}{\lambda_+-\lambda_-}.}$$

L'unicité de la suite définie à partir de $a_0,a_1$ prouve l'égalité pour tout $n$.

### Q21

**IV.2.b — Les deux autres positions avant la visite.**

> [!INDICATION]
> Dresser la liste des provenances possibles pour $C_2$, puis pour $C_4$, en supprimant les trajets qui sont déjà passés par $C_3$.

#### Solution

Pour $C_4$, le seul accès vient de $C_1$. Pour $C_2$, il y aurait normalement deux accès : par choix depuis $C_1$ ou par descente depuis $C_3$. Le second est interdit dans la définition de $r$. Aux deux destinations correspond donc la même quantité :

$$r(n,2)=r(n,4)=\frac14 a_{n-1}\qquad(n\ge1).$$

Au rang 0, ces deux probabilités sont nulles puisque le jeton est en $C_1$. Comme $\lambda_+-\lambda_-=\sqrt{17}/4$, on a une seule formule qui convient aussi au rang 0 :

$$\boxed{r(n,2)=r(n,4)=\frac{\lambda_+^{\,n}-\lambda_-^{\,n}}{\sqrt{17}}.}$$

> [!PIEGE]
> $r(n,2)$ n'est pas la probabilité conditionnelle d'être en $C_2$ sachant que la cible a été évitée. C'est la probabilité de l'**intersection** des deux événements : il n'y a aucun dénominateur de conditionnement à introduire.

### Q22

**IV.2.c — Loi et espérance du premier passage en $C_3$.**

> [!INDICATION]
> Pour la loi, prendre les trajectoires encore admissibles à l'instant $n-1$ et ne conserver au dernier pas que les transitions qui entrent dans la cible.

> [!INDICATION]
> Pour l'espérance, on peut sommer les probabilités d'être encore hors de la cible. Une autre possibilité, après avoir justifié la finitude, est de distinguer les quatre destinations du premier pas.

#### Solution

Juste avant d'entrer en $C_3$, le jeton est soit en $C_1$, soit en $C_4$. Le passage vers $C_3$ se fait respectivement avec probabilité $1/4$ ou $1$. Comme $r(n-1,1)$ et $r(n-1,4)$ excluent déjà toute visite antérieure de $C_3$, ce passage est le premier :

$$\mathbb P(V=n)=\tfrac14 a_{n-1}+r(n-1,4).$$

Au premier pas, $r(0,4)=0$ et la probabilité est $1/4$. Dès $n=2$, Q21 donne $r(n-1,4)=a_{n-2}/4$. On reconnaît donc la récurrence de $a_n$. L'identité $\mathbb P(V=n)=a_n$ vaut aussi pour $n=1$, d'où

$$\boxed{\mathbb P(V=n)=\frac{\lambda_+^{\,n+1}-\lambda_-^{\,n+1}}{\lambda_+-\lambda_-}\quad(n\ge1).}$$

Vérifions la finitude du temps de passage. Les racines $\lambda_+,\lambda_-$ étant toutes deux de module inférieur à $1$, les séries de termes $a_n$ et $na_n$ convergent absolument. Posons $S=\sum_{n\ge0}a_n$. Additionner la récurrence à partir de $n=2$ donne

$$
\begin{aligned}
S-a_0-a_1&=\tfrac14\big((S-a_0)+S\big),\\
S-\tfrac54&=\tfrac14(2S-1).
\end{aligned}
$$

On obtient $S=2$. La somme des probabilités de premier passage, qui commence à **1**, est donc $S-a_0=1$. Ainsi le passage a lieu presque sûrement et son espérance $h$ est finie.

Calculons $h$ par le premier pas. Si ce pas ramène en $C_1$, il reste en moyenne $h$ pas après le premier. S'il conduit en $C_2$, le jeton revient en $C_1$ à l'instant 2, sans avoir touché la cible : il reste alors en moyenne $h$ pas. Si le premier pas conduit en $C_3$ ou en $C_4$, la visite a lieu respectivement à l'instant 1 ou 2. En pondérant ces quatre cas équiprobables, on obtient

$$h=\frac{(1+h)+(2+h)+1+2}{4}.$$

La résolution donne $\boxed{\mathbb E[V]=3}$.

**Autre contrôle.** Pour $n\ge1$, la somme $r(n,1)+r(n,2)+r(n,4)$ est $\mathbb P(V>n)$. Elle vaut $a_n+a_{n-1}/2$. En incluant $\mathbb P(V>0)=1$, la somme des probabilités de queue donne $S+S/2=3$, sans conditionner sur le premier pas.

## Bilan

Trois distinctions permettent de refaire le problème sans mémoriser ses formules :

1. **Convergence et identification de la limite.** Les fenêtres emboîtées bornent les termes ; le poids d'au moins un minimum dans chaque moyenne force les deux bornes limites à coïncider. La conservation de la probabilité totale fixe ensuite la valeur de la limite pour la promenade.
2. **Position et cumul des visites.** $Q_n$ concerne un instant ; $E_n$ est une somme depuis l'instant 0. Multiplier cette somme par $A$ décale ses bornes, ce qui fait apparaître le terme $Q_{n+1}$ dans le système ; la somme prescrite $n+1$ vient, elle, du comptage des instants $0,\dots,n$.
3. **Occupation et premier passage.** Pour compter les visites, on garde toutes les trajectoires. Pour dater une première visite, on ne fait entrer dans la cible que les trajectoires qui l'ont évitée jusque-là. C'est cette restriction, et non un changement des règles de déplacement, qui produit la récurrence de la partie IV.
