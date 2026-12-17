# Agro-Véto TB — Méthodes de calcul et raisonnement 2024 · Corrigé guidé

*Corrigé rédigé par IA, non officiel.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | modèle exact non renseigné (famille GPT-6) | effort non renseigné · vitesse non renseignée | 05/12/2026 | — |

L’épreuve dure deux heures et comporte trois exercices indépendants. Les indications ouvrent chaque exercice. Pour vous entraîner, essayez de résoudre les premières questions avant de lire les calculs.

## Algèbre — Diagonalisation et matrices fixées à gauche
> [!INDICATION]
> Pour 1 à 4, multipliez la matrice par les vecteurs proposés. Pour 5 à 8, écrivez ensuite chaque colonne d’une matrice dans la base propre.

### 1. Premier vecteur propre
Le vecteur $U=(1,2,0)^T$ est non nul et $AU=(-1,-2,0)^T=-U$. La valeur propre associée est $-1$.

### 2. Un vecteur du noyau
Écrivons $V=(1,y,z)^T$. Les deux premières lignes de $AV=0$ donnent $-1+z=0$ et $-y=0$. La dernière équation devient $-2+0+2=0$. Ainsi $V=(1,0,1)^T$ convient.

### 3. Vecteur propre pour 1
Le produit $AW$ vaut $(-1+\alpha,0,-2+2\alpha)^T$. L’égalité de la première coordonnée à 1 impose $\alpha=2$. La troisième vaut alors 2, comme demandé. Ainsi $W=(1,0,2)^T$.

### 4. Changement de base
Trois vecteurs propres associés à trois valeurs propres distinctes sont indépendants. Les colonnes $U,V,W$ constituent donc une base de $\mathbb R^3$. Dans l’ordre croissant des valeurs propres, on obtient

$$P=\begin{pmatrix}1&1&1\\2&0&0\\0&1&2\end{pmatrix},\qquad D=\operatorname{diag}(-1,0,1).$$

Les colonnes de $AP$ sont respectivement $-U,0,W$, d’où $AP=PD$ et $A=PDP^{-1}$.

### 5a. Matrice nulle
$AO_3=O_3$ par multiplication. La définition de $F_A$ donne $O_3\in F_A$.

### 5b. Matrice identité
$AI_3=A\ne I_3$. Par exemple, leurs coefficients en première ligne, première colonne, sont différents. Ainsi $I_3\notin F_A$.

### 6. Équivalence
$N=P^{-1}M$ signifie $M=PN$. Par conséquent $AM=M\iff APN=PN\iff PDN=PN\iff DN=N$. La dernière étape est réversible car $P$ est inversible.

### 7a. Produit avec la matrice diagonale
La multiplication à gauche par $D$ multiplie successivement les lignes de $N$ par $-1$, 0 et 1. Ainsi

$$DN=\begin{pmatrix}-a&-b&-c\\0&0&0\\g&h&i\end{pmatrix}.$$

### 7b. Condition nécessaire
Si $DN=N$, l’égalité de la première ligne à son opposée impose $a=b=c=0$. Dans la deuxième ligne, $d=e=f=0$. Aucune égalité supplémentaire ne porte sur $g,h,i$.

### 7c. Réciproque
Oui. Prenons une matrice dont les deux premières lignes sont nulles. La règle de la question 7a conserve chacune de ses lignes, donc $DN=N$ pour toute troisième ligne.

### 8. Toutes les matrices solutions
Il reste à revenir à $M=PN$. Lorsque seule la troisième ligne de $N$ est éventuellement non nulle, les colonnes de $PN$ sont $gW,hW,iW$. Donc

$$F_A=\left\{\begin{pmatrix}g&h&i\\0&0&0\\2g&2h&2i\end{pmatrix}\;:\;(g,h,i)\in\mathbb R^3\right\}.$$

> [!JURY]
> Le rapport distingue les deux sens du raisonnement en 7b et 7c. En 7b on part d’une matrice qui satisfait l’équation. En 7c on part de la forme obtenue et on vérifie l’équation. On peut contrôler le résultat final colonne par colonne puisque $AW=W$.

## Analyse — Fonction et suite implicite
> [!INDICATION]
> La relation qui définit la suite donne directement les images de deux termes successifs. Utilisez ensuite la monotonie de la fonction pour comparer leurs antécédents.

### A1. Valeur en 1
$f(1)=1+\ln 1=1$.

### A2a. Dérivée et signe
Pour $x>0$, $f'(x)=1+1/x>0$.

### A2b. Variations
La dérivée est strictement positive sur l’intervalle de définition. La fonction est donc strictement croissante sur $]0,+\infty[$.

### A3a. Limites
Quand $x\to0^+$, le terme $x$ tend vers zéro et $\ln x\to-\infty$, donc $f(x)\to-\infty$. Quand $x\to+\infty$, les deux termes tendent vers $+\infty$, donc $f(x)\to+\infty$.

### A3b. Bijection
La continuité et les limites aux bornes assurent que $f$ prend toute valeur réelle. Sa stricte croissance assure que chaque valeur est prise au plus une fois. Ainsi $f$ est bijective de $]0,+\infty[$ sur $\mathbb R$.

### A4a. Existence et unicité
Chaque entier $n\ge1$ appartient à $\mathbb R$. La bijection précédente lui associe un unique antécédent $u_n>0$. C’est précisément l’unique solution de $x+\ln x=n$.

### A4b. Premier terme
On a déjà $f(1)=1$. Par unicité, $u_1=1$.

### B1. Comparaison
Par définition $f(u_n)=n<n+1=f(u_{n+1})$. Comme $f$ est strictement croissante, $u_n<u_{n+1}$. La suite est strictement croissante.

### B2a. Minoration
En appliquant $\ln x\leq x$ à $x=u_n>0$, on obtient $n=u_n+\ln u_n\leq 2u_n$. Ainsi $u_n\geq n/2$.

### B2b. Limite de la suite
Puisque $n/2\to+\infty$, la minoration entraîne $u_n\to+\infty$.

> [!METHODE]
> Pour prouver une limite infinie, il suffit ici d’une borne inférieure qui tend vers l’infini. La seule croissance de la suite ne suffirait pas.

## Probabilités — Une loi continue sur la demi-droite positive
> [!INDICATION]
> Séparez la normalisation, qui demande l’intégrale de la densité, du calcul d’une espérance, qui ajoute un facteur $t$. Pour la dernière question, traduisez l’événement portant sur l’inverse avant d’employer la fonction de répartition.

### 1a. Intégrale sur un segment
Pour $A>0$, $\int_0^A(1+t^2)^{-1}\,dt=[\arctan t]_0^A=\arctan A$.

### 1b. Intégrale sur la demi-droite
En faisant tendre $A$ vers $+\infty$, l’intégrale impropre vaut $\lim_{A\to+\infty}\arctan A=\pi/2$.

### 1c. Densité
La fonction proposée est positive ou nulle et continue par morceaux sur $\mathbb R$. Nulle sur les réels négatifs, elle a pour intégrale $(2/\pi)(\pi/2)=1$. C’est donc une densité.

### 2. Deux probabilités
Le singleton $\{1\}$ est de probabilité nulle. Ainsi $P(X\geq1)=1-(2/\pi)\arctan(1)=1/2$. L’intégrale de la densité sur $]-\infty,-2[$ est nulle, donc $P(X<-2)=0$.

### 3a. Fonction de répartition à gauche de zéro
Pour $a<0$, $F_X(a)=P(X\leq a)=0$ puisque $X$ est presque sûrement positive ou nulle.

### 3b. Fonction de répartition pour les valeurs positives ou nulles
Pour $a\geq0$, $F_X(a)=\int_0^a f(t)\,dt=(2/\pi)\arctan a$. On lit donc $k=2/\pi$. En particulier, $F_X(0)=0$ et $X>0$ presque sûrement.

### 4a. Intégrale tronquée
Comme la dérivée de $1+t^2$ est $2t$, on obtient $\int_0^A t/(1+t^2)\,dt=\tfrac12\ln(1+A^2)$.

### 4b. Étude de la convergence
Pour la densité du sujet, $\int_0^A t f(t)\,dt=(1/\pi)\ln(1+A^2)\to+\infty$. L’intégrale impropre diverge.

### 4c. Espérance
$X$ est positive presque sûrement et son premier moment diverge. Elle n’admet donc **pas d’espérance finie**. Au sens étendu, son espérance vaut $+\infty$.

### 5a. Événement portant sur l’inverse
Pour $a>0$, sur l’événement de probabilité 1 où $X>0$, $1/X\leq a$ équivaut à $X\geq1/a$. Comme $P(X=1/a)=0$, on a $F_Y(a)=P(X\geq1/a)=1-F_X(1/a)$.

### 5b. Calcul pour $a>0$
L’identité de l’énoncé donne $\arctan(1/a)=\pi/2-\arctan a$. En substituant dans la question précédente, on trouve

$$F_Y(a)=1-\frac2\pi\left(\frac\pi2-\arctan a\right)=\frac2\pi\arctan a=F_X(a).$$

### 5c. Loi de l’inverse
L’égalité vaut aussi pour $a\leq0$, où les deux fonctions de répartition sont nulles. Une fonction de répartition caractérise une loi. Donc $1/X$ et $X$ ont la même loi.

> [!PIEGE]
> Deux variables ayant même loi peuvent prendre des valeurs différentes lors d’une même réalisation. Ici $1/X=X$ exigerait $X=1$, événement de probabilité nulle.

## Références

[Sujet officiel](https://concours-agro-veto.fr/sites/default/files/media/2025-10/tb_0524_sp.pdf) · [Rapport du jury TB 2024](https://concours-agro-veto.fr/sites/default/files/media/2025-10/rapport_methodes_de_calcul-tb_2024_relu_le.pdf)
