# CCINP TPC — Maths 2020 · Corrigé guidé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | mistral-large-4 | high · vitesse non renseignée | non renseignée | — |
| Révision | Claude Opus 5.5 | max · standard | 18/12/2026 | [voir le diff](https://github.com/knoel99/corriges-concours/commit/f37e500da973523a2abae753da6660df4bd38555#diff-4afc60431f18462d7207d9216a116209fc1db5ab8d367f4b7210c1a9b2bdaac1) |

## Présentation du sujet

Épreuve de Mathématiques du concours CCINP, filière TPC, session 2020 (épreuve TPC1M, lundi 4 mai, 8 h – 12 h, 4 h, calculatrices autorisées). Le sujet comporte **trois exercices indépendants et 25 questions**, d'inégale difficulté :

- **Exercice 1 (Q1–Q6)** — algèbre linéaire : une matrice $M_a\in M_3(\mathbb R)$ dépendant d'un paramètre $a$ (matrice « compagnon »). On y détermine l'inversibilité et le rang (Q1), un vecteur propre évident (Q2), le polynôme caractéristique et la diagonalisabilité (Q3), puis une base de Jordan pour $a=2$ (Q4) et pour $a\neq 2$ (Q5). La Q6 applique tout cela à une suite récurrente linéaire d'ordre 3.
- **Exercice 2 (Q7–Q15)** — probabilités : un professeur interroge au hasard des élèves, $X_n$ compte les élèves distincts interrogés après $n$ questions (problème du « collecteur de coupons »). Trois parties : loi de $X_2$ et son espérance (Q7–Q9), récurrence sur la loi de $X_n$ et matrice de transition $A_N$ (Q10–Q11), cas $N=5$ avec diagonalisation explicite et espérance de $X_n$ (Q12–Q15).
- **Exercice 3 (Q16–Q25)** — analyse : les séries de Gregory $G_\alpha=\sum_{n\geq0}(-1)^n\frac{\alpha^n}{2n+1}$. Convergence de $G_1$ par les suites adjacentes (Q16–Q17), puis série de Fourier de la fonction créneau impaire et théorème de Dirichlet pour calculer la somme de $G_1$ (Q18–Q21), enfin convergence absolue pour $\alpha\in]0,1[$ et expression de $G(\alpha)$ avec $\arctan$ via les séries entières (Q22–Q25).

**Notions mobilisées** : déterminant, polynôme caractéristique, réduction des endomorphismes (valeurs propres, sous-espaces propres, similitude, base de Jordan), suites récurrentes linéaires ; probabilités discrètes (univers fini, indépendance, loi, espérance, conditionnement) ; séries numériques (suites adjacentes, comparaison), séries de Fourier (coefficients, théorème de Dirichlet), séries entières (géométrique, intégration terme à terme, rayon).

**Difficulté et gestion du temps** : 4 h pour 25 questions, soit environ 9–10 minutes par question en moyenne. Les questions à ne pas manquer car elles rapportent vite : Q1, Q2, Q7–Q9, Q10c–d, Q11, Q16, Q22–Q25. Les questions plus techniques sont Q3c (diagonalisabilité, il faut distinguer les cas), Q4, Q5, Q13 (récurrence + vecteurs propres) et Q17 (suites adjacentes, bien justifier chaque monotonie). La Q18 demande un graphe : le décrire proprement (paliers, discontinuités, valeurs aux points de saut).

**Remarque sur l'énoncé** : l'intitulé de Q5 (« Étude du cas $a\neq-2$ ») contredit son texte, qui suppose $a\in\mathbb R\setminus\{2\}$. C'est cette seconde hypothèse, la seule cohérente avec la question, qui est retenue (voir Q5). Le tracé demandé en Q18 est donné par un tableau de valeurs et un schéma en texte.

On étudie dans l'exercice 1 la matrice :

$$M_a=\begin{pmatrix}0&1&0\\0&0&1\\-2a^2&-(a^2+4a)&-(2a+2)\end{pmatrix}$$

## Exercice 1 — Réduction de $M_a$ et suite récurrente (Q1–Q6)

Cette partie enchaîne l'étude spectrale de $M_a$ (Q1–Q3), la construction de bases de Jordan (Q4–Q5), puis une application à une suite récurrente (Q6). **Rappel de cours** : pour une matrice compagnon de dernière ligne $(c_0,c_1,c_2)$, le déterminant vaut $c_0$ et le polynôme caractéristique est $\chi(X)=X^3-c_2X^2-c_1X-c_0$ ; une matrice est diagonalisable si et seulement si chaque valeur propre a une dimension de sous-espace propre égale à sa multiplicité algébrique ; deux matrices $A$ et $B$ sont semblables ($A=PBP^{-1}$) si et seulement si elles représentent le même endomorphisme dans des bases différentes.

### Q1
> [!INDICATION]
> Développer le déterminant par rapport à la première ligne : elle ne contient qu'un seul coefficient non nul.

> [!INDICATION]
> Pour le rang quand $a=0$ : écrire la matrice $M_0$ et échelonner ses lignes à la main.

#### Solution
a) En développant par rapport à la première ligne :

$$\det M_a=-\det\begin{pmatrix}0&1\\-2a^2&-(2a+2)\end{pmatrix}$$

$$\det M_a=-2a^2$$

Donc :

$$\boxed{M_a\text{ inversible}\iff a\neq 0}$$

b) Pour $a=0$ :

$$M_0=\begin{pmatrix}0&1&0\\0&0&1\\0&0&-2\end{pmatrix}$$

La troisième ligne vaut $-2$ fois la deuxième, et les deux premières lignes sont indépendantes :

$$\boxed{\operatorname{rg} M_0=2}$$

> [!METHODE]
> Déterminant d'une matrice compagnon : développer par rapport à la première (ou la dernière) ligne/colonnes pour se ramener à un déterminant 2×2.

### Q2
> [!INDICATION]
> Calculer directement $M_aU$ : la troisième composante se simplifie beaucoup (les termes en $a$ s'éliminent).

> [!INDICATION]
> Pour $E_\lambda$ : résoudre $(M_a+2I)X=0$ et constater que la troisième équation est conséquence des deux premières.

#### Solution
$$M_aU=\begin{pmatrix}-2\\4\\-2a^2+2(a^2+4a)-4(2a+2)\end{pmatrix}$$

$$M_aU=\begin{pmatrix}-2\\4\\-8\end{pmatrix}$$

$$\boxed{M_aU=-2U}$$

$U$ est vecteur propre de $M_a$ pour la valeur propre :

$$\boxed{\lambda=-2}$$

Le sous-espace propre $E_{-2}=\ker(M_a+2I)$ est donné par :

$$\begin{pmatrix}2&1&0\\0&2&1\\-2a^2&-(a^2+4a)&-2a\end{pmatrix}\begin{pmatrix}x\\y\\z\end{pmatrix}=\begin{pmatrix}0\\0\\0\end{pmatrix}$$

Les deux premières équations donnent $x=-y/2$ et $z=-2y$ ; la troisième est alors automatiquement satisfaite. Ainsi :

$$\boxed{E_{-2}=\operatorname{Vect}\begin{pmatrix}1\\-2\\4\end{pmatrix}}$$

> [!PIEGE]
> Ne pas confondre valeur propre et vecteur propre : on demande d'abord la valeur propre $\lambda$ telle que $M_aU=\lambda U$, puis le sous-espace propre associé.

### Q3
> [!INDICATION]
> Le polynôme caractéristique se calcule par $\det(XI_3-M_a)$ (éviter la lettre $\lambda$, déjà prise par la valeur propre $-2$) ; pour ce type de matrice, développer par rapport à la première colonne.

> [!INDICATION]
> Pour montrer que $-a$ est racine multiple : factoriser le polynôme caractéristique (chercher une racine évidente, par exemple en évaluant en $-a$ ou en reconnaissant un produit).

> [!INDICATION]
> Pour la diagonalisabilité : comparer la dimension de chaque sous-espace propre à la multiplicité de la valeur propre ; distinguer $a=2$ (les deux valeurs propres coïncident) et $a\neq 2$. Pour $a\neq 2$, calculer le rang de $M_a+aI$.

#### Solution
a) Avec $\chi_{M_a}(X)=\det(XI_3-M_a)$, en développant par rapport à la première colonne :

$$\chi_{M_a}(X)=\begin{vmatrix}X&-1&0\\0&X&-1\\2a^2&a^2+4a&X+2a+2\end{vmatrix}$$

$$\chi_{M_a}(X)=X\begin{vmatrix}X&-1\\a^2+4a&X+2a+2\end{vmatrix}+2a^2\begin{vmatrix}-1&0\\X&-1\end{vmatrix}$$

$$\chi_{M_a}(X)=X\bigl(X^2+(2a+2)X+a^2+4a\bigr)+2a^2$$

$$\boxed{\chi_{M_a}(X)=X^3+(2a+2)X^2+(a^2+4a)X+2a^2}$$

b) Sachant que $-2$ est racine (Q2), on vérifie en développant :

$$\begin{aligned}(X+2)(X+a)^2&=(X+2)(X^2+2aX+a^2)\\&=X^3+(2a+2)X^2+(a^2+4a)X+2a^2\end{aligned}$$

$$\chi_{M_a}(X)=(X+2)(X+a)^2$$

Ainsi $-a$ est racine de $\chi_{M_a}$ de multiplicité au moins 2 (exactement 2 si $a\neq2$, 3 si $a=2$) :

$$\boxed{-a\text{ est une valeur propre multiple de }M_a}$$

c) D'après Q2, $\dim E_{-2}=1$.

- Si $a=2$ : $-a=-2=\lambda$, unique valeur propre $-2$, de multiplicité 3, et $\dim E_{-2}=1<3$ : $M_2$ n'est pas diagonalisable.
- Si $a\neq 2$ : les valeurs propres sont $-2$ (simple) et $-a$ (double). Pour $a\neq 0$, les deux premières lignes de $M_a+aI$ sont indépendantes et la troisième est combinaison linéaire des deux premières, donc $\operatorname{rg}(M_a+aI)=2$ et $\dim E_{-a}=1<2$. Pour $a=0$, $E_0=\ker M_0=\operatorname{Vect}(e_1)$ est de dimension 1, inférieure à la multiplicité 2.

Dans tous les cas :

$$\boxed{M_a\text{ n'est pas diagonalisable}}$$

> [!METHODE]
> Critère de diagonalisabilité en dimension 3 : le polynôme caractéristique est scindé (toujours le cas ici), il suffit de vérifier que chaque valeur propre multiple a un sous-espace propre de la bonne dimension, c'est-à-dire que le rang de $M_a-\mu I$ vaut $3-$multiplicité.

### Q4
> [!INDICATION]
> Q4a : la condition $f(\varepsilon_2)=-2\varepsilon_2+\varepsilon_1$ se traduit par $(M_2+2I)\varepsilon_2=\varepsilon_1$ ; résoudre ce système linéaire (il admet une infinité de solutions, on en choisit une).

> [!INDICATION]
> Q4b : même démarche avec $(M_2+2I)\varepsilon_3=\varepsilon_2$ ; pour conclure que $B$ est une base, calculer le déterminant de la matrice des coordonnées ; pour la matrice de $f$ dans $B$, exprimer $f(\varepsilon_i)$ sur la base $B$.

#### Solution
a) Avec

$$M_2=\begin{pmatrix}0&1&0\\0&0&1\\-8&-12&-6\end{pmatrix}$$

on résout $(M_2+2I)X=\varepsilon_1$, soit $2x+y=1$, $2y+z=-2$, $-8x-12y-4z=4$ ; la troisième équation est conséquence des deux premières. En prenant $x=0$ :

$$\boxed{\varepsilon_2=\begin{pmatrix}0\\1\\-4\end{pmatrix}}$$

Vérification : $f(\varepsilon_2)=M_2\varepsilon_2=(1,-4,12)^T=-2\varepsilon_2+\varepsilon_1$.

b) On résout $(M_2+2I)X=\varepsilon_2$, soit $2x+y=0$, $2y+z=1$ ; en prenant $x=0$ :

$$\varepsilon_3=\begin{pmatrix}0\\0\\1\end{pmatrix}$$

La matrice de la famille $B=(\varepsilon_1,\varepsilon_2,\varepsilon_3)$ est

$$\begin{pmatrix}1&0&0\\-2&1&0\\4&-4&1\end{pmatrix}$$

de déterminant $1\neq 0$ : $B$ est une base de $\mathbb R^3$. Comme $f(\varepsilon_1)=-2\varepsilon_1$, $f(\varepsilon_2)=\varepsilon_1-2\varepsilon_2$, $f(\varepsilon_3)=\varepsilon_2-2\varepsilon_3$, la matrice de $f$ dans $B$ est :

$$\boxed{\begin{pmatrix}-2&1&0\\0&-2&1\\0&0&-2\end{pmatrix}=T}$$

> [!METHODE]
> Construire une base de Jordan : partir d'un vecteur propre, puis « remonter la chaîne » en résolvant $(A-\lambda I)\varepsilon_{k+1}=\varepsilon_k$. La compatibilité du système se vérifie à chaque étape (ici, la dernière équation découle des deux premières) ; une telle chaîne n'existe jamais pour une matrice diagonalisable.

### Q5
> [!INDICATION]
> Q5a : relire le polynôme caractéristique factorisé de Q3 ; deux racines distinctes dès que $a\neq 2$.

> [!INDICATION]
> Q5b : chercher $V$ de première composante 1 sous la forme $(1,y,z)^T$ et écrire $(M_a+aI)V=0$.

> [!INDICATION]
> Q5c : chercher $W$ tel que $(M_a+aI)W=V$, avec la première composante nulle imposée par l'énoncé.

> [!INDICATION]
> Q5d : poser $P=(U\mid V\mid W)$, calculer son déterminant, et lire les colonnes de $M_aP$ grâce à Q2, Q5b, Q5c.

#### Solution
*Remarque sur l'énoncé* : l'intitulé « Étude du cas $a\neq-2$ » est une coquille. L'hypothèse utile est celle du texte, $a\in\mathbb R\setminus\{2\}$ : c'est elle qui garantit $-a\neq-2$ et $\det P\neq0$.

a) $\chi_{M_a}=(X+2)(X+a)^2$ : les valeurs propres réelles sont $-2$ et $-a$. Comme $a\neq 2$, $-a\neq-2=\lambda$ : ce sont exactement deux valeurs propres distinctes.

b) Avec $V=(1,y,z)^T$, $(M_a+aI)V=0$ donne $a+y=0$ et $ay+z=0$, soit $y=-a$, $z=a^2$ :

$$\boxed{V=\begin{pmatrix}1\\-a\\a^2\end{pmatrix}}$$

c) La condition $(M_a+aI)W=V$ donne $ax+y=1$ et $ay+z=-a$ ; avec $x=0$, comme l'impose l'énoncé :

$$\boxed{W=\begin{pmatrix}0\\1\\-2a\end{pmatrix}}$$

d) Posons $P=(U\mid V\mid W)$ :

$$P=\begin{pmatrix}1&1&0\\-2&-a&1\\4&a^2&-2a\end{pmatrix}$$

$$\det P=(a-2)^2\neq 0$$

car $a\neq 2$. Comme $M_aU=\lambda U$, $M_aV=-aV$, $M_aW=V-aW$, on a $M_aP=PT_a$ avec

$$T_a=\begin{pmatrix}\lambda&0&0\\0&-a&1\\0&0&-a\end{pmatrix}$$

Donc :

$$\boxed{M_a=PT_aP^{-1}}$$

> [!PIEGE]
> Le déterminant de $P$ vaut $(a-2)^2$ : c'est précisément la condition $a\neq 2$ qui rend la famille libre. Ne pas oublier de le calculer.

### Q6
> [!INDICATION]
> Q6a : écrire $X_{n+1}$ en fonction de $X_n$ ligne par ligne ; reconnaître une matrice $M_a$ et identifier $a$.

> [!INDICATION]
> Q6b : réutiliser Q5 avec la valeur de $a$ trouvée (vérifier que $a\neq 2$).

> [!INDICATION]
> Q6c : si $T=D+N$ avec $D$ diagonale et $N$ nilpotente, vérifier que $D$ et $N$ commutent, puis appliquer la formule du binôme ($N^2=0$).

> [!INDICATION]
> Q6d : écrire $X_n=A^nX_0$ et conclure par la similitude $A=PTP^{-1}$.

#### Solution
a)

$$X_{n+1}=\begin{pmatrix}u_{n+1}\\u_{n+2}\\u_{n+3}\end{pmatrix}$$

$$X_{n+1}=\begin{pmatrix}0&1&0\\0&0&1\\-18&3&4\end{pmatrix}X_n$$

Donc $A=\begin{pmatrix}0&1&0\\0&0&1\\-18&3&4\end{pmatrix}$. Par identification de la dernière ligne, $-(2a+2)=4$ impose $a=-3$, et l'on vérifie $-2a^2=-18$ et $-(a^2+4a)=3$ :

$$\boxed{A=M_{-3}}$$

b) Avec $a=-3$ ($\lambda=-2$, $U=(1,-2,4)^T$, $V=(1,3,9)^T$, $W=(0,1,6)^T$) :

$$T=\begin{pmatrix}-2&0&0\\0&3&1\\0&0&3\end{pmatrix}$$

$$P=\begin{pmatrix}1&1&0\\-2&3&1\\4&9&6\end{pmatrix}$$

avec $\det P=25\neq 0$, et :

$$\boxed{A=PTP^{-1}}$$

c) Posons $D=\mathrm{diag}(-2,3,3)$ et $N=E_{2,3}$ (matrice avec un 1 en position (2,3)), de sorte que $T=D+N$. On a $N^2=0$ et $DN=ND=3N$, car les coefficients diagonaux de $D$ en positions 2 et 3 sont égaux. Par le binôme de Newton :

$$T^n=D^n+nD^{n-1}N$$

$$\boxed{T^n=\begin{pmatrix}(-2)^n&0&0\\0&3^n&n\,3^{n-1}\\0&0&3^n\end{pmatrix}}$$

d)

$$X_n=A^nX_0$$

$$\boxed{X_n=PT^nP^{-1}X_0}$$

> [!METHODE]
> Suite récurrente linéaire d'ordre 3 $u_{n+3}=\alpha u_n+\beta u_{n+1}+\gamma u_{n+2}$ : poser $X_n=(u_n,u_{n+1},u_{n+2})^T$, alors $X_{n+1}=AX_n$ avec $A$ compagnon de dernière ligne $(\alpha,\beta,\gamma)$ ; réduire $A$ et élever $T^n$ (bloc de Jordan = diagonale + nilpotente qui commutent).

#### Compléments de cours — Exercice 1 (réduction et suites récurrentes)

**Matrice compagnon et spectre.** Pour $A=\begin{pmatrix}0&1&0\\0&0&1\\c_0&c_1&c_2\end{pmatrix}$, on a $\det A=c_0$ et $\chi_A(X)=X^3-c_2X^2-c_1X-c_0$ (Q1, Q3a). Les valeurs propres sont les racines de $\chi_A$ (Q3b).

**Diagonalisabilité.** $A$ diagonalisable $\iff$ $\chi_A$ scindé et pour chaque racine $\mu$ de multiplicité $m$, $\dim\ker(A-\mu I)=m$, c'est-à-dire $\operatorname{rg}(A-\mu I)=n-m$ (Q3c).

**Bases de Jordan.** La réduction de Jordan n'est pas au programme : l'énoncé guide ici la construction pas à pas. On construit une chaîne : $\varepsilon_1$ vecteur propre pour $\lambda$, puis $\varepsilon_2$ tel que $(A-\lambda I)\varepsilon_2=\varepsilon_1$, puis $\varepsilon_3$ tel que $(A-\lambda I)\varepsilon_3=\varepsilon_2$ (Q4) ; dans la base $(\varepsilon_1,\varepsilon_2,\varepsilon_3)$, la matrice de l'endomorphisme est $\begin{pmatrix}\lambda&1&0\\0&\lambda&1\\0&0&\lambda\end{pmatrix}$. Pour $a\neq 2$, la matrice de Q5d a la même forme par blocs (Q5).

**Puissance d'un bloc de Jordan.** On écrit $T=D+N$ avec $D=\mathrm{diag}(\lambda,\mu,\mu)$ et $N=E_{2,3}$, nilpotente ($N^2=0$).
Les deux derniers coefficients diagonaux de $D$ étant égaux, $DN=ND=\mu N$ : le binôme donne $T^n=D^n+nD^{n-1}N$ (Q6c), d'où le bloc $\begin{pmatrix}\mu^n&n\mu^{n-1}\\0&\mu^n\end{pmatrix}$.

**Suites récurrentes linéaires.** La récurrence $u_{n+3}=-18u_n+3u_{n+1}+4u_{n+2}$ se vectorise en $X_{n+1}=AX_n$ avec $A$ compagnon (Q6a) ; on a $X_n=A^nX_0=PT^nP^{-1}X_0$ (Q6d).

## Exercice 2 — Nombre d'élèves distincts interrogés (Q7–Q15)

**Rappel de cours** : univers $\Omega=E^{\mathbb N^*}$ des suites de désignations, probabilité uniforme sur chaque question (chaque élève a probabilité $1/N$), indépendance des désignations. Pour une variable aléatoire discrète $X$ à valeurs dans un ensemble fini, $E(X)=\sum_i i\,P(X=i)$. Conditionnement : si les événements $B_j$ forment une partition, $P(A)=\sum_j P(A\cap B_j)$.

**Partie I — Étude de $X_2$ (Q7–Q9).**

### Q7
> [!INDICATION]
> Quelles valeurs peut prendre le nombre d'élèves distincts après exactement deux questions ?

#### Solution
Après deux questions, on a interrogé 1 ou 2 élèves distincts. Si $N\geq2$, les deux valeurs sont atteintes (même élève deux fois, ou deux élèves différents) :

$$\boxed{X_2(\Omega)=\{1,2\}\text{ si }N\geq2}$$

Si $N=1$, on a $X_2(\Omega)=\{1\}$ ; les formules de Q8 restent valables, avec $P(X_2=2)=0$.

### Q8
> [!INDICATION]
> $X_2=1$ signifie que le même élève a été désigné deux fois : compter les tirages favorables sur $N^2$ tirages équiprobables.

#### Solution
L'événement $\{X_2=1\}$ est la réunion disjointe des $Q_{i,1}\cap Q_{i,2}$, chacun de probabilité $\frac{1}{N^2}$ par indépendance :

$$P(X_2=1)=N\times\frac{1}{N^2}$$

$$\boxed{P(X_2=1)=\frac1N}$$

Comme $X_2$ ne prend que les valeurs 1 et 2, $P(X_2=2)=1-P(X_2=1)$ :

$$\boxed{P(X_2=2)=\frac{N-1}{N}}$$

### Q9
> [!INDICATION]
> Formule $E(X)=\sum_i i\,P(X=i)$ avec la loi de Q8.

#### Solution
$$E(X_2)=1\times\frac1N+2\times\frac{N-1}{N}$$

$$E(X_2)=\frac{2N-1}{N}$$

$$\boxed{E(X_2)=2-\frac1N}$$

**Partie II — Modélisation dans le cas général (Q10–Q11).**

### Q10
> [!INDICATION]
> Q10a : $X_n$ est bornée inférieurement par 1 et supérieurement par le nombre de questions et par $N$. Q10b : si $n<N$, impossible d'avoir vu $i>n$ élèves. Q10c : $X_n=1$ si et seulement si un seul élève a été désigné $n$ fois.

> [!INDICATION]
> Q10d : conditionner par la valeur de $X_{n-1}$ ; si $X_{n-1}=i$, la $n$-ième question garde $X_n=i$ avec probabilité $i/N$ (indépendance) ; si $X_{n-1}=i-1$, elle passe à $i$ avec probabilité $(N-i+1)/N$.

#### Solution
a) On a $1\leq X_n\leq\min(n,N)$, et chaque entier $k\in[\![1,\min(n,N)]\!]$ est atteint : interroger $E_1,\dots,E_k$, puis $E_k$ pour les questions restantes.

$$\boxed{X_n(\Omega)=[\![1,\min(n,N)]\!]}$$

b) Si $n<N$ et $i\in[\![n+1,N]\!]$ :

$$\boxed{P(X_n=i)=0}$$

c)

$$P(X_n=1)=N\times\left(\frac1N\right)^n$$

$$P(X_n=1)=\frac{1}{N^{\,n-1}}$$

$$\boxed{P(X_n=1)=\frac{1}{N^{\,n-1}}}$$

d) Une question ajoute au plus un nouvel élève : $X_n-X_{n-1}\in\{0,1\}$. On décompose donc $\{X_n=i\}$ selon que $X_{n-1}=i$ ou $X_{n-1}=i-1$ :

- sachant $X_{n-1}=i$, on a $X_n=i$ si la $n$-ième question désigne l'un des $i$ élèves déjà interrogés : probabilité $\frac iN$, cette désignation étant indépendante des précédentes ;
- sachant $X_{n-1}=i-1$, on a $X_n=i$ si elle désigne l'un des $N-i+1$ élèves jamais interrogés : probabilité $\frac{N-i+1}{N}$.

La formule des probabilités totales donne :

$$\boxed{P(X_n=i)=\frac{i}{N}P(X_{n-1}=i)+\frac{N-i+1}{N}P(X_{n-1}=i-1)}$$

> [!METHODE]
> Pour la loi d'un « nombre de succès nouveaux », conditionner sur l'état précédent : la probabilité de tirer un élève déjà vu est $X_{n-1}/N$, celle d'un élève nouveau est $1-X_{n-1}/N$. C'est le mécanisme du collecteur de coupons.

### Q11
> [!INDICATION]
> Écrire chaque composante de $U_n$ en fonction de celles de $U_{n-1}$ grâce à Q10c et Q10d ; la matrice est bidiagonale inférieure.

#### Solution
D'après Q10c, $P(X_n=1)=\frac1N P(X_{n-1}=1)$, et d'après Q10d pour $i\geq 2$ :

$$P(X_n=i)=\frac{N-i+1}{N}P(X_{n-1}=i-1)+\frac{i}{N}P(X_{n-1}=i)$$

D'où $U_n=A_NU_{n-1}$ pour $n\geq 2$, avec $a_{ii}=i/N$, $a_{i,i-1}=(N-i+1)/N$ ($i\geq 2$), autres coefficients nuls :

$$A_N=\begin{pmatrix}\frac1N&0&0&\cdots&0\\ \frac{N-1}{N}&\frac2N&0&\ddots&\vdots\\ 0&\frac{N-2}{N}&\frac3N&\ddots&0\\ \vdots&\ddots&\ddots&\ddots&0\\ 0&\cdots&0&\frac1N&1\end{pmatrix}$$

**Partie III — Cas particulier $N=5$ (Q12–Q15).**

### Q12
> [!INDICATION]
> Appliquer Q11 avec $N=5$ : $a_{ii}=i/5$, $a_{i,i-1}=(6-i)/5$ ; ou bien recalculer directement chaque $P(X_n=i)$ pour $n\geq 2$.

#### Solution
$$A_5=\begin{pmatrix}\frac15&0&0&0&0\\ \frac45&\frac25&0&0&0\\ 0&\frac35&\frac35&0&0\\ 0&0&\frac25&\frac45&0\\ 0&0&0&\frac15&1\end{pmatrix}$$

C'est la matrice de l'énoncé (dénominateur commun 5), donc pour tout $n\geq 2$ :

$$\boxed{U_n=A_5U_{n-1}}$$

### Q13
> [!INDICATION]
> Commencer par vérifier que chaque $V_k$ proposé est vecteur propre de $A_5$ — pour quelle valeur propre ?

> [!INDICATION]
> Pour l'initialisation, exprimer le vecteur $U_1=(1,0,0,0,0)^T$ comme combinaison linéaire des $V_k$ (résoudre composante par composante, de haut en bas).

> [!INDICATION]
> Pour l'hérédité : appliquer $A_5$ à la formule au rang $n$ et utiliser $A_5V_k=\frac{k}{5}V_k$.

#### Solution
On vérifie d'abord, par le calcul direct, que chaque $V_k$ est vecteur propre de $A_5$ pour la valeur propre $k/5$.

Pour $Y=(y_1,\dots,y_5)^T$, la $i$-ème composante de $5A_5Y$ vaut $(6-i)\,y_{i-1}+i\,y_i$, avec $y_0=0$. D'où :

| $k$ | composantes de $5A_5V_k$ | conclusion |
|---|---|---|
| 1 | $(1,\ 4-8,\ -12+18,\ 12-16,\ -4+5)=(1,-4,6,-4,1)$ | $A_5V_1=\frac15V_1$ |
| 2 | $(0,\ 2,\ 3-9,\ -6+12,\ 3-5)=(0,2,-6,6,-2)$ | $A_5V_2=\frac25V_2$ |
| 3 | $(0,\ 0,\ 3,\ 2-8,\ -2+5)=(0,0,3,-6,3)$ | $A_5V_3=\frac35V_3$ |
| 4 | $(0,\ 0,\ 0,\ 4,\ 1-5)=(0,0,0,4,-4)$ | $A_5V_4=\frac45V_4$ |
| 5 | $(0,0,0,0,5)$ | $A_5V_5=V_5$ |

Ainsi, pour tout $k\in[\![1,5]\!]$ :

$$A_5V_k=\frac{k}{5}V_k$$

**Initialisation** ($n=1$) : $U_1=(1,0,0,0,0)^T$ car $X_1=1$ toujours. Composante par composante :

$$V_1+4V_2+6V_3+4V_4+V_5=\begin{pmatrix}1\\-4+4\\6-12+6\\-4+12-12+4\\1-4+6-4+1\end{pmatrix}$$

Toutes les composantes sont nulles sauf la première, égale à 1, donc :

$$U_1=V_1+4V_2+6V_3+4V_4+V_5$$

**Hérédité** : si $U_n=\sum_{k=1}^{5}c_k\left(\frac{k}{5}\right)^{n-1}V_k$ avec $(c_1,\dots,c_5)=(1,4,6,4,1)$, alors

$$U_{n+1}=A_5U_n$$

$$U_{n+1}=\sum_{k=1}^{5}c_k\left(\frac{k}{5}\right)^{n}V_k$$

La récurrence est démontrée :

$$\boxed{U_n=\frac{1}{5^{n-1}}V_1+\frac{4\cdot2^{n-1}}{5^{n-1}}V_2+\frac{6\cdot3^{n-1}}{5^{n-1}}V_3+\frac{4\cdot4^{n-1}}{5^{n-1}}V_4+V_5}$$

> [!PIEGE]
> Les coefficients $(1,4,6,4,1)$ sont ceux du développement de $(1+1)^4$ : ils servent à exprimer $U_1=e_1$ sur la base des $V_k$ ; ne pas les confondre avec les valeurs propres $k/5$.

### Q14
> [!INDICATION]
> La loi de $X_n$ est le vecteur $U_n$ : lire chaque composante de la formule de Q13.

#### Solution
$$P(X_n=1)=\frac{1}{5^{n-1}}$$

$$P(X_n=2)=\frac{4(2^{n-1}-1)}{5^{n-1}}$$

$$P(X_n=3)=\frac{6(3^{n-1}-2^n+1)}{5^{n-1}}$$

$$P(X_n=4)=\frac{4(4^{n-1}-3^n+3\cdot2^{n-1}-1)}{5^{n-1}}$$

$$P(X_n=5)=1+\frac{1-4\cdot2^{n-1}+6\cdot3^{n-1}-4^{n}}{5^{n-1}}$$

> [!PIEGE]
> Vérifier la cohérence : en $n=1$, seule $P(X_1=1)=1$ est non nulle ; en $n=2$, on doit retrouver $P(X_2=1)=1/5$ et $P(X_2=2)=4/5$ (Q8).

### Q15
> [!INDICATION]
> Q15a : $X_n$ est à valeurs dans un ensemble fini, donc bornée.

> [!INDICATION]
> Q15b : une suite constante $\lambda$ vérifiant la récurrence est un point fixe de $x\mapsto\frac45x+1$.

> [!INDICATION]
> Q15c : poser $v_n=u_n-\lambda$ et substituer dans la récurrence pour faire apparaître $v_{n+1}=\frac45v_n$ ; calculer $v_1$ grâce à $E(X_1)=1$.

> [!INDICATION]
> Q15d : $u_n=v_n+\lambda$ ; contrôler avec $E(X_2)$ de Q9 ($N=5$). Q15e : faire tendre $n\to+\infty$ dans l'expression de $u_n$.

#### Solution
a) $X_n\in[\![1,N]\!]$, donc $X_n$ est bornée et admet une espérance $E(X_n)=\sum_{i=1}^N i\,P(X_n=i)$.

b) $\lambda=\frac45\lambda+1$ donne :

$$\boxed{\lambda=5}$$

c) Avec $v_n=u_n-5$ :

$$v_{n+1}=u_{n+1}-5$$

$$v_{n+1}=\frac45u_n+1-5$$

$$\boxed{v_{n+1}=\frac45\,v_n}$$

$(v_n)$ est géométrique de raison $\frac45$, et $v_1=u_1-5=1-5=-4$, donc :

$$\boxed{v_n=-4\left(\frac45\right)^{n-1}}$$

d)

$$\boxed{u_n=5-4\left(\frac45\right)^{n-1}}$$

Pour $n=2$ : $u_2=5-\frac{16}{5}=\frac95=E(X_2)$ (Q9 avec $N=5$) : compatible.

e)

$$\boxed{\lim_{n\to+\infty}E(X_n)=5}$$

**Interprétation** : le nombre moyen d'élèves distincts interrogés tend vers l'effectif $N=5$ de la classe. Après un grand nombre de questions, on s'attend à ce que tous les élèves aient été interrogés ; d'ailleurs $P(X_n=5)\to1$ d'après Q14.

> [!METHODE]
> Suite arithmético-géométrique $u_{n+1}=qu_n+r$ ($q\neq1$) : chercher le point fixe $\lambda=r/(1-q)$, poser $v_n=u_n-\lambda$, alors $(v_n)$ est géométrique de raison $q$.

#### Compléments de cours — Exercice 2 (probabilités discrètes)

**Loi et espérance discrètes.** Une variable aléatoire discrète $X$ admet une espérance si $\sum_i |i|P(X=i)<+\infty$ ; en particulier toute variable à valeurs dans un ensemble fini en admet une (Q15a). Ici l'univers $\Omega=E^{\mathbb N^*}$ n'est pas dénombrable, mais chaque $X_n$ ne prend qu'un nombre fini de valeurs.

**Indépendance et conditionnement.** Les désignations des élèves sont indépendantes et uniformes ; conditionnellement aux $n-1$ premières questions, la $n$-ième désigne un élève déjà vu avec probabilité $X_{n-1}/N$ et un élève nouveau avec probabilité $1-X_{n-1}/N$ (Q10d).

**Matrice de transition.** La récurrence sur la loi $U_n=A_NU_{n-1}$ définit une matrice bidiagonale inférieure $A_N$ (Q11) ; dans le cas $N=5$, ses valeurs propres sont les $k/5$ (diagonale), et les $V_k$ de l'énoncé en sont les vecteurs propres (Q13) : $A_5$ est diagonalisable car 5 valeurs propres distinctes.

**Espérance du collecteur de coupons.** La récurrence admise en Q15 se déduit des relations de Q10c et Q10d (au rang $n+1$) : on multiplie par $i$, on somme, puis on regroupe les termes en $P(X_n=j)$, ce qui donne

$$E(X_{n+1})=\sum_{j=1}^{N}\Bigl(\frac{N-1}{N}\,j+1\Bigr)P(X_n=j)$$

$$E(X_{n+1})=\frac{N-1}{N}E(X_n)+1$$

soit $u_{n+1}=\frac45u_n+1$ pour $N=5$. Le point fixe vaut $N$, d'où $u_n=N-(N-1)\bigl(\frac{N-1}{N}\bigr)^{n-1}$ et $\lim u_n=N$ (Q15).

## Exercice 3 — Séries de Gregory (Q16–Q25)

**Rappel de cours** : série alternée $\sum(-1)^n a_n$ avec $a_n\geq0$ décroissante vers 0 : convergente (critère spécial), et les sommes partielles d'ordre pair/impair sont adjacentes. Suites adjacentes : si $(u_n)$ décroissante, $(v_n)$ croissante et $u_n-v_n\to0$, alors elles convergent vers la même limite. Série de Fourier d'une fonction $2\pi$-périodique $C^1$ par morceaux : théorème de Dirichlet, convergence en tout $x$ vers $\frac{f(x^+)+f(x^-)}{2}$. Séries entières : la série géométrique $\sum t^n$ a pour rayon 1 ; on peut intégrer terme à terme une série entière sur $]-R,R[$ (la primitive a même rayon).

**Partie I — Convergence de $G_1$ (Q16–Q17).**

### Q16
> [!INDICATION]
> Étudier la série des valeurs absolues $\sum\frac{1}{2k+1}$ et la comparer à la série harmonique (équivalent).

#### Solution
Au voisinage de $+\infty$ :

$$\frac{1}{2k+1}\sim\frac{1}{2k}$$

Or $\sum\frac{1}{k}$ diverge, donc, par comparaison de séries à termes positifs, $\sum\frac{1}{2k+1}$ diverge :

$$\boxed{G_1\text{ n'est pas absolument convergente}}$$

### Q17
> [!INDICATION]
> Q17a : exprimer $v_n-u_n$ avec un seul terme $g_k$. Q17b et c : écrire $u_{n+1}-u_n=g_{2n+1}+g_{2n+2}$ et $v_{n+1}-v_n=g_{2n+2}+g_{2n+3}$, puis mettre au même dénominateur.

> [!INDICATION]
> Q17d–e : utiliser a) et b) pour majorer $v_n$ par $u_0$ ; pour minorer $u_n$, utiliser $u_n\geq v_n\geq v_0$. Q17f : $u_n-v_n$ tend vers 0, donc les deux limites sont égales ; en déduire la convergence de $(S_n)$.

#### Solution
a)

$$v_n-u_n=g_{2n+1}$$

$$v_n-u_n=\frac{-1}{4n+3}\leq 0$$

$$\boxed{v_n\leq u_n}$$

b)

$$u_{n+1}-u_n=\frac{-1}{4n+3}+\frac{1}{4n+5}$$

$$u_{n+1}-u_n=\frac{-2}{(4n+3)(4n+5)}\leq 0$$

$$\boxed{(u_n)\text{ décroissante}}$$

c)

$$v_{n+1}-v_n=\frac{1}{4n+5}-\frac{1}{4n+7}$$

$$v_{n+1}-v_n=\frac{2}{(4n+5)(4n+7)}\geq 0$$

$$\boxed{(v_n)\text{ croissante}}$$

d) $v_n\leq u_n\leq u_0=1$ : $(v_n)$ croissante majorée, convergente vers $\ell_1$.

e) $(u_n)$ décroissante, minorée par $v_0=\frac23$ : convergente vers $\ell_2$.

f) $u_n-v_n=\frac{1}{4n+3}\to0$, donc $\ell_1=\ell_2$, et $(S_n)$ converge vers cette limite commune :

$$\sum_{n=0}^{+\infty}\frac{(-1)^n}{2n+1}=\ell_1$$

$$\boxed{\ell_1=\ell_2}$$

> [!METHODE]
> Suites adjacentes : pour une série alternée $\sum(-1)^n a_n$ avec $a_n$ décroissante vers 0, les sommes partielles paires et impaires sont adjacentes ; leur limite commune est la somme de la série.

**Partie II — Série de Fourier, calcul de la somme de $G_1$ (Q18–Q21).**

### Q18
> [!INDICATION]
> Utiliser la périodicité $2\pi$ et l'imparité pour déduire le graphe sur $[-2\pi,2\pi]$ à partir de $]0,\pi[$ ; placer les points de valeur nulle aux multiples de $\pi$.

#### Solution
Sur $[-2\pi,2\pi]$ :

| intervalle | $]-2\pi,-\pi[$ | $]-\pi,0[$ | $]0,\pi[$ | $]\pi,2\pi[$ | $\{-2\pi,-\pi,0,\pi,2\pi\}$ |
|---|---|---|---|---|---|
| $f(x)$ | $1$ | $-1$ | $1$ | $-1$ | $0$ |

```text
 1   ○━━━━━━━━━○         ○━━━━━━━━━○
 0 ──●─────────●─────────●─────────●─────────●──→ x
    -2π       -π         0         π        2π
-1             ○━━━━━━━━━○         ○━━━━━━━━━○
```

Fonction « créneau » impaire : plateaux à $\pm1$ aux extrémités exclues (○), valeur 0 en chaque multiple de $\pi$ (points pleins ●, sur l'axe).

### Q19
> [!INDICATION]
> La fonction est impaire : que valent les $a_n$ ? Pour les $b_n$, n'intégrer que sur $[0,\pi]$ où $f=1$, et calculer $\int_0^\pi\sin(nx)\,dx$.

#### Solution
$f$ impaire $\Rightarrow a_0=a_n=0$. Pour $n\geq1$ :

$$b_n=\frac{2}{\pi}\int_0^{\pi}\sin(nx)\,dx$$

$$b_n=\frac{2\,(1-(-1)^n)}{n\pi}$$

Donc $b_{2p}=0$, $b_{2p+1}=\frac{4}{(2p+1)\pi}$ :

$$\boxed{\sum_{n=1}^{+\infty}b_n\sin(nx)=\frac{4}{\pi}\sum_{p=0}^{+\infty}\frac{\sin((2p+1)x)}{2p+1}}$$

### Q20
> [!INDICATION]
> Appliquer le théorème de Dirichlet ($f$ est $2\pi$-périodique, $C^1$ par morceaux) ; discuter séparément les points de continuité et les points de discontinuité $x=k\pi$, où il faut comparer la limite à $f(k\pi)=0$.

#### Solution
$f$ est $2\pi$-périodique et $C^1$ par morceaux. Par le théorème de Dirichlet, en tout $x$, la série de Fourier converge vers $\frac{f(x^+)+f(x^-)}{2}$.

Aux points de continuité, c'est $f(x)$ ; en $x=k\pi$, c'est $\frac{1+(-1)}{2}=0=f(k\pi)$. Donc :

$$\boxed{\text{La série de Fourier de }f\text{ converge vers }f(x)\text{ en tout }x\in\mathbb R}$$

La convergence n'est pas uniforme sur $\mathbb R$ : les sommes partielles sont continues, et une limite uniforme de fonctions continues serait continue, ce que $f$ n'est pas.

### Q21
> [!INDICATION]
> Évaluer la série de Fourier en un point de continuité bien choisi où les sinus prennent les valeurs $\pm1$ alternées, par exemple $x=\pi/2$.

#### Solution
En $x=\frac{\pi}{2}$ : $f=1$ et $\sin((2p+1)\frac{\pi}{2})=(-1)^p$, donc :

$$1=\frac{4}{\pi}\sum_{p=0}^{+\infty}\frac{(-1)^p}{2p+1}$$

$$\boxed{\sum_{n=0}^{+\infty}\frac{(-1)^n}{2n+1}=\frac{\pi}{4}}$$

(formule de Leibniz).

**Partie III — Séries de Gregory pour $\alpha\in]0,1[$ (Q22–Q25).**

### Q22
> [!INDICATION]
> Majorer le terme général en valeur absolue par celui d'une série géométrique convergente (raison $\alpha<1$) ; conclure par comparaison.

#### Solution
$$\left|(-1)^n\frac{\alpha^n}{2n+1}\right|\leq\alpha^n$$

et $\sum\alpha^n$ converge (géométrique, $|\alpha|<1$), donc par comparaison :

$$\boxed{G_\alpha\text{ est absolument convergente pour tout }\alpha\in]0,1[}$$

### Q23
> [!INDICATION]
> Reconnaître une série géométrique de raison $-x^2$ : pour quelles valeurs de $x$ converge-t-elle ?

#### Solution
Pour $|x|<1$ :

$$\boxed{\frac{1}{1+x^2}=\sum_{n=0}^{+\infty}(-1)^n x^{2n}}$$

Développement en série entière de rayon $R=1$.

### Q24
> [!INDICATION]
> $\arctan$ est la primitive de $\frac{1}{1+x^2}$ nulle en 0 ; intégrer terme à terme la série entière de Q23 sur $]-1,1[$. Le rayon de la primitive est le même.

#### Solution
$$\arctan x=\sum_{n=0}^{+\infty}\frac{(-1)^n}{2n+1}x^{2n+1}$$

$$\boxed{R=1}$$

### Q25
> [!INDICATION]
> Écrire $\alpha^n=(\sqrt\alpha)^{2n}$ et faire apparaître $(\sqrt\alpha)^{2n+1}$ au numérateur (attention au facteur $\sqrt\alpha$) ; reconnaître la série de $\arctan$ évaluée en $\sqrt\alpha\in]0,1[$.

#### Solution
$$G(\alpha)=\sum_{n=0}^{+\infty}\frac{(-1)^n(\sqrt\alpha)^{2n}}{2n+1}$$

$$G(\alpha)=\frac{1}{\sqrt\alpha}\sum_{n=0}^{+\infty}\frac{(-1)^n(\sqrt\alpha)^{2n+1}}{2n+1}$$

Pour $\alpha\in]0,1[$ :

$$\boxed{G(\alpha)=\frac{\arctan\sqrt\alpha}{\sqrt\alpha}}$$

> [!PIEGE]
> Ne pas oublier le facteur $\frac{1}{\sqrt\alpha}$ : $\frac{\alpha^n}{2n+1}=\frac{(\sqrt\alpha)^{2n}}{2n+1}=\frac{1}{\sqrt\alpha}\frac{(\sqrt\alpha)^{2n+1}}{2n+1}$. Par continuité en $\alpha=1$, on retrouve $G(1)=\arctan 1=\frac{\pi}{4}$ (Q21).

#### Compléments de cours — Exercice 3 (séries et séries de Fourier)

**Suites adjacentes et séries alternées.** Si $(u_n)$ décroissante, $(v_n)$ croissante et $u_n-v_n\to0$, alors $u_n$ et $v_n$ convergent vers la même limite $\ell$, et toute suite extraite de l'une et de l'autre aussi (Q17). Le critère des séries alternées en découle : $\sum(-1)^n a_n$ converge si $a_n\geq0$ décroît vers 0.

**Série de Fourier d'une fonction impaire.** Si $f$ est impaire, $a_n=0$ pour tout $n$ et la série ne contient que des sinus ; ici $f=1$ sur $]0,\pi[$ donne $b_n=\frac{2}{n\pi}(1-(-1)^n)$, non nul seulement pour $n$ impair (Q19). Le théorème de Dirichlet (Q20) donne la convergence ponctuelle vers $\frac{f(x^+)+f(x^-)}{2}$ ; aux points de saut $k\pi$ de cette fonction créneau, cette moyenne vaut 0, qui est précisément la valeur prescrite de $f$. En évaluant en $\pi/2$ (Q21), on obtient la formule de Leibniz $\sum\frac{(-1)^n}{2n+1}=\frac{\pi}{4}$.

**Séries entières usuelles.** $\frac{1}{1-t}=\sum t^n$ pour $|t|<1$ (rayon 1) ; avec $t=-x^2$ : $\frac{1}{1+x^2}=\sum(-1)^nx^{2n}$ sur $]-1,1[$ (Q23). L'intégration terme à terme est licite sur $]-R,R[$ et conserve le rayon : $\arctan x=\sum\frac{(-1)^n}{2n+1}x^{2n+1}$, $R=1$ (Q24). Pour sommer $G_\alpha$, on ramène $\alpha^n$ à $(\sqrt\alpha)^{2n}$ et on fait apparaître la série de $\arctan$ en $\sqrt\alpha$ (Q25).

## Bilan

**Méthodes à retenir** :

- **Réduction (exercice 1)** : matrice compagnon $\Rightarrow$ déterminant et polynôme caractéristique par développement (Q1, Q3a) ; diagonalisabilité = dimension des sous-espaces propres = multiplicités (Q3c, distinguer $a=2$) ; base de Jordan par résolution en chaîne de $(A-\lambda I)\varepsilon_{k+1}=\varepsilon_k$ (Q4, Q5) ; similitude $M_a=PT_aP^{-1}$ avec $\det P=(a-2)^2$ (Q5d) ; suite récurrente d'ordre 3 vectorisée en $X_{n+1}=AX_n$, $A=M_{-3}$ (Q6a–b) ; puissance d'un bloc de Jordan par $T=D+N$, $DN=ND$, $N^2=0$ : $T^n=D^n+nD^{n-1}N$ (Q6c), d'où $X_n=PT^nP^{-1}X_0$ (Q6d).
- **Probabilités (exercice 2)** : loi de $X_2$ par dénombrement sur $N^2$ tirages (Q8), espérance $2-1/N$ (Q9) ; récurrence de la loi par conditionnement sur $X_{n-1}$ (Q10d), matrice bidiagonale $A_N$ (Q11, Q12) ; pour $N=5$, vecteurs propres $V_k$ de valeur propre $k/5$ et décomposition de $U_1$ sur cette base (coefficients $1,4,6,4,1$) (Q13), loi explicite (Q14) ; espérance par récurrence arithmético-géométrique, point fixe $\lambda=5$, $u_n=5-4(\frac45)^{n-1}\to5$ (Q15).
- **Analyse (exercice 3)** : non-convergence absolue de $G_1$ (comparaison à l'harmonique, Q16) ; suites adjacentes $u_n=S_{2n}$, $v_n=S_{2n+1}$ (Q17) ; série de Fourier du créneau impaire, $b_{2p+1}=\frac{4}{(2p+1)\pi}$ (Q19), convergence vers $f$ partout par Dirichlet (Q20), somme en $\pi/2$ : Leibniz $\frac{\pi}{4}$ (Q21) ; convergence absolue pour $\alpha<1$ par domination par $\alpha^n$ (Q22) ; DSE $\frac{1}{1+x^2}=\sum(-1)^nx^{2n}$ et $\arctan x=\sum\frac{(-1)^n}{2n+1}x^{2n+1}$, $R=1$ (Q23–Q24) ; $G(\alpha)=\frac{\arctan\sqrt\alpha}{\sqrt\alpha}$ (Q25).

**Pré-requis à revoir** : déterminant et polynôme caractéristique d'une matrice compagnon, réduction et bases de Jordan, suites récurrentes linéaires ; probabilités discrètes (indépendance, conditionnement, espérance), diagonalisation ; suites adjacentes, théorème de Dirichlet, séries entières (géométrique, intégration terme à terme).

**Questions classiques transposables** : Q1–Q3 (étude paramétrée d'une matrice compagnon), Q4–Q5 (base de Jordan), Q6 (suite récurrente d'ordre 3), Q8–Q11 (collecteur de coupons, matrice de transition), Q13–Q15 (diagonalisation $N=5$, espérance), Q17 (suites adjacentes), Q19–Q21 (série de Fourier du créneau, Leibniz), Q23–Q25 (DSE et arctan).

**Énoncé** : l'intitulé de Q5 annonce $a\neq-2$ alors que l'hypothèse utile, donnée dans le texte, est $a\neq2$ ; la coquille est signalée en Q5. Le graphe de Q18 est donné en tableau et en schéma texte.
