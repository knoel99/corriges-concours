# Agro-Véto TB — Méthodes de calcul et raisonnement 2023 · Corrigé guidé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | modèle exact non renseigné (famille GPT-6) | effort non renseigné · vitesse non renseignée | 05/12/2026 | — |

Épreuve A TB–0523. Deux heures, sans calculatrice. Les trois exercices sont indépendants.

En algèbre, choisir les colonnes de la matrice de passage dans l’ordre des coefficients diagonaux. En analyse, garder la primitive sous forme symbolique. En probabilités, distinguer la règle de transition pour un état donné et la probabilité d’occuper effectivement cet état le premier jour.

## Algèbre — Diagonalisation et suite récurrente

### 1. Valeurs propres

> [!INDICATION]
> Calculer le déterminant de $A-\lambda I_2$.

#### Solution

Pour $A=\begin{pmatrix}-1&2\\1&0\end{pmatrix}$, un réel $\lambda$ est valeur propre si et seulement si $A-\lambda I_2$ a un noyau non réduit à zéro. Cela équivaut à

$$\det(A-\lambda I_2)=(-1-\lambda)(-\lambda)-2=(\lambda-1)(\lambda+2)=0.$$

Les valeurs propres sont donc $1$ et $-2$.

### 2. Vecteurs propres

> [!INDICATION]
> La deuxième ligne de $AX=\lambda X$ impose la première coordonnée en fonction de la seconde.

#### Solution

On choisit $v=(1,1)^{\mathsf T}$ et $w=(-2,1)^{\mathsf T}$. Ils sont non nuls. On vérifie $Av=(1,1)^{\mathsf T}=v$ et $Aw=(4,-2)^{\mathsf T}=-2w$.

### 3. Matrice de passage

> [!INDICATION]
> La première colonne doit correspondre au premier coefficient diagonal de $D$.

#### Solution

Prenons $P=(v\;w)=\begin{pmatrix}1&-2\\1&1\end{pmatrix}$. Son déterminant vaut 3, donc elle est inversible. Comme $AP=(v\;-2w)=PD$ avec $D=\operatorname{diag}(1,-2)$, on obtient $D=P^{-1}AP$.

### 4. Inverse

> [!INDICATION]
> Appliquer la formule pour une matrice carrée de taille deux.

#### Solution

$P^{-1}=\dfrac13\begin{pmatrix}1&2\\-1&1\end{pmatrix}$. Le produit avec $P$ vaut $I_2$.

### 5. Puissance de $A$

> [!INDICATION]
> Initialiser à zéro, puis insérer $P^{-1}P$ dans le produit qui traite le rang suivant.

#### Solution

Au rang zéro, $PD^0P^{-1}=PP^{-1}=I_2=A^0$. Si $A^n=PD^nP^{-1}$, l’identité $A=PDP^{-1}$ entraîne

$$A^{n+1}=A^nA=PD^n(P^{-1}P)DP^{-1}=PD^{n+1}P^{-1}.$$

Ainsi $A^n=PD^nP^{-1}$ pour tout $n\in\mathbb N$.

### 6. Coefficients de $A^n$

> [!INDICATION]
> Calculer $PD^n$ en multipliant la deuxième colonne par $(-2)^n$.

#### Solution

Posons $r=(-2)^n$. Puisque $D^n=\operatorname{diag}(1,r)$,

$$A^n=\frac13\begin{pmatrix}1&-2r\\1&r\end{pmatrix}\begin{pmatrix}1&2\\-1&1\end{pmatrix}=\frac13\begin{pmatrix}1+2r&2-2r\\1-r&2+r\end{pmatrix}.$$

Pour $n=1$, on retrouve bien $A$.

### 7. Deux premiers termes à calculer

> [!INDICATION]
> Appliquer la relation une fois avec $n=0$, puis avec $n=1$.

#### Solution

À partir de $u_0=2$ et $u_1=1$, $u_2=-1+2\times2=3$, puis $u_3=-3+2\times1=-1$.

### 8. Passage de $X_n$ à $X_{n+1}$

> [!INDICATION]
> Multiplier $A$ par le vecteur en respectant l’ordre de ses coordonnées.

#### Solution

Pour $X_n=(u_{n+1},u_n)^{\mathsf T}$, on a $AX_n=(-u_{n+1}+2u_n,u_{n+1})^{\mathsf T}=(u_{n+2},u_{n+1})^{\mathsf T}=X_{n+1}$.

### 9. Vecteur au rang $n$

> [!INDICATION]
> La même matrice intervient à chaque passage au rang suivant.

#### Solution

$X_n=A^nX_0$. En effet, au rang zéro, $A^0X_0=X_0$. Si la formule est vraie au rang $n$, alors $X_{n+1}=AX_n=AA^nX_0=A^{n+1}X_0$.

### 10. Expression de $u_n$

> [!INDICATION]
> Prendre la seconde coordonnée du produit, avec $X_0=(1,2)^{\mathsf T}$.

#### Solution

La deuxième ligne de $A^n$ donne $u_n=\big((1-r)\times1+(2+r)\times2\big)/3$. Ainsi, pour tout $n\ge0$,

$$u_n=\frac{5+(-2)^n}{3}.$$

On retrouve successivement $2,1,3,-1$.

## Analyse — Une intégrale à bornes variables

### 1. Encadrement

> [!INDICATION]
> Comparer d’abord $-2x$ et $-x$, puis utiliser deux propriétés distinctes de l’exponentielle.

#### Solution

Pour $x\ge0$, $-2x\le -x$, donc $e^{-2x}\le e^{-x}$ par croissance. De plus $e^{-2x}>0$. En soustrayant, $0\le e^{-x}-e^{-2x}\le e^{-x}$.

### 2. Signe de $f$

> [!INDICATION]
> Examiner le signe de l’intégrande et l’ordre des bornes.

#### Solution

Pour $x\ge1$, $x<2x$ et $e^{-t}/t$ est continue et strictement positive sur $[x,2x]$. Son intégrale $f(x)$ est donc strictement positive.

### 3. Dérivée de $g$

> [!INDICATION]
> La dérivée de l’argument $2x$ intervient dans la dérivée de la composée.

#### Solution

$U$ étant une primitive de $t\mapsto e^{-t}/t$, elle est dérivable. L’application $x\mapsto2x$ est dérivable et reste dans son domaine pour $x\ge1$. Ainsi $g'(x)=2U'(2x)=2e^{-2x}/(2x)=e^{-2x}/x$. À la borne 1, on peut lire la dérivée à droite.

### 4. Dérivée de $f$

> [!INDICATION]
> Exprimer l’intégrale comme différence de deux valeurs de $U$.

#### Solution

Le théorème fondamental donne $f(x)=U(2x)-U(x)=g(x)-U(x)$. Les deux termes sont dérivables et, pour $x\ge1$,

$$f'(x)=\frac{e^{-2x}-e^{-x}}{x}.$$

### 5. Variations

> [!INDICATION]
> L’inégalité de la première question devient stricte lorsque $x>0$.

#### Solution

Comme $-2x<-x$ pour $x\ge1$, le numérateur est strictement négatif. Le dénominateur est positif, donc $f'(x)<0$. La fonction est strictement décroissante sur $[1,+\infty[$.

## Probabilités — Une chaîne à deux états

### 1. Relation entre les probabilités

> [!INDICATION]
> Le chat passe sa journée dans exactement un des deux lieux.

#### Solution

Chaque jour $B_n=\overline{A_n}$. Donc $a_n+b_n=1$.

### 2. Égalités traduisant les données

> [!INDICATION]
> Le lieu connu est celui du jour $n$ et la réponse porte sur le jour $n+1$.

#### Solution

Les règles de transition sont $P_{A_n}(A_{n+1})=p$ et $P_{B_n}(A_{n+1})=q$. Au jour 1, $a_1=0$ : la première règle décrit alors la transition prévue depuis l’état intérieur, jamais occupé ce jour-là ; elle ne se calcule pas comme un quotient de probabilités au jour 1. Dès le jour 2, les deux états ont une probabilité strictement positive.

### 3. Conditions portant sur le chat dehors

> [!INDICATION]
> Sous la condition $B_n$, distinguer le jour déjà observé du lendemain.

#### Solution

$P_{B_n}(B_n)=1$. Le lendemain, l’événement $B_{n+1}$ est complémentaire de $A_{n+1}$, d’où $P_{B_n}(B_{n+1})=1-q$. La condition $B_n$ a une probabilité positive à tout rang.

### 4. Récurrence des probabilités

> [!INDICATION]
> Décomposer suivant les deux états de la veille. Traiter le premier jour directement si nécessaire.

#### Solution

Pour $n\ge2$, la formule des probabilités totales donne $a_{n+1}=pa_n+qb_n=pa_n+q(1-a_n)$. Pour $n=1$, le chat était dehors avec certitude, donc $a_2=q$, ce qui coïncide avec la formule puisque $a_1=0$. Finalement $a_{n+1}=(p-q)a_n+q$ pour tout $n\ge1$.

### 5.a. Dénominateur de $\ell$

> [!INDICATION]
> Faire apparaître deux termes strictement positifs.

#### Solution

Le dénominateur s’écrit $(1-p)+q>0$ puisque $p<1$ et $q>0$. Ainsi $\ell=q/(1+q-p)$ est bien défini.

### 5.b. Valeur du point fixe

> [!INDICATION]
> Multiplier la définition de $\ell$ par son dénominateur.

#### Solution

L’égalité $(1+q-p)\ell=q$ équivaut à $(p-q)\ell+q=\ell$.

### 5.c. Expression de $a_n$

> [!INDICATION]
> Poser $r=p-q$ et exploiter le calcul du point fixe au moment de l’hérédité.

#### Solution

Posons $r=p-q$. Au rang 1, $-\ell r^0+\ell=0=a_1$. Si $a_n=-\ell r^{n-1}+\ell$, alors

$$a_{n+1}=r(-\ell r^{n-1}+\ell)+q=-\ell r^n+(r\ell+q)=-\ell r^n+\ell.$$

Par récurrence, $a_n=\ell(1-(p-q)^{n-1})$ pour tout $n\ge1$, avec la convention $r^0=1$, y compris lorsque $p=q$.

### 6. Loi de la variable indicatrice

> [!INDICATION]
> Décrire la probabilité de chacune des deux valeurs de $X_n$.

#### Solution

$P(X_n=1)=a_n$ et $P(X_n=0)=1-a_n$. Il s’agit d’une loi de Bernoulli de paramètre $a_n$. Son espérance vaut $a_n$. Comme $X_n^2=X_n$, sa variance vaut $a_n-a_n^2=a_n(1-a_n)$. Ces expressions valent aussi le premier jour, lorsque la variable est nulle avec certitude.
