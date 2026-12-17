# BEL BL — Mathématiques (oral, tronc commun) — 12 juin 2024 · Corrigé guidé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | GPT-6.2 Sol | max · standard | non renseignée | — |
| Révision | GPT-6.3 Astra | ultra · standard | 15/12/2026 | [voir le diff](https://github.com/knoel99/corriges-concours/commit/f848c5a6d3f0c87310dc01f7be710615243c4324#diff-18416cbc964d30558cbf64118a6a1d5774fe7bc149578daa4074eac717648692) |

## Présentation du sujet

La planche de l’ENS Paris, voie B/L, réunit deux exercices à présenter dans l’ordre de son choix. Le premier relie la loi binomiale à la loi faible des grands nombres. Le second combine un modèle de populations et la diagonalisation de matrices.

La préparation dure 90 minutes et l’interrogation environ 30 minutes. L’énoncé recommande un exposé initial de 10 à 15 minutes sans intervention du jury et autorise un exposé plus court. Traitez rapidement les questions directes Q1, Q2 et Q4. Gardez du temps pour écrire les inclusions d’événements de Q3, vérifier les coordonnées de Q6 et ordonner les vecteurs propres en Q7 et Q8. À l’oral, privilégiez ces étapes du raisonnement.

## Exercice 1

Les deux premières questions exploitent le caractère entier du nombre de succès. La dernière ramène le seuil à $1/2$ en passant à la moyenne.

**Rappel de cours.** La somme de $n$ variables de Bernoulli indépendantes de même paramètre $p$ suit la loi binomiale $\mathcal B(n,p)$. Le coefficient binomial compte les choix des positions des succès. Dans la probabilité d’une configuration, l’exposant de $p$ est le nombre de succès et celui de $1-p$ le nombre d’échecs.

### Q1

> [!INDICATION]
> Identifier la loi du nombre de succès. Dans chacun des quatre cas, lister les nombres entiers qui satisfont le seuil de l’énoncé.

#### Solution

Posons $S_n=X_1+\cdots+X_n$. Sa loi est $\mathcal B(n,p)$. Pour $n=1$, seul zéro succès convient. Pour $n=2$ ou $n=3$, on retient zéro ou un succès. Pour $n=4$, on ajoute le cas de deux succès. Les cas admissibles sont disjoints, donc leurs probabilités s’additionnent.

$$
\boxed{f_1(p)=1-p}
$$

$$
\boxed{f_2(p)=(1-p)^2+2p(1-p)}
$$

$$
\boxed{f_3(p)=(1-p)^3+3p(1-p)^2}
$$

$$
\boxed{f_4(p)=(1-p)^4+4p(1-p)^3+6p^2(1-p)^2}
$$

> [!PIEGE]
> Pour un seuil entier, le nombre de succès égal au seuil est admissible. Pour un seuil demi-entier, le plus grand entier admissible est sa partie entière.

### Q2

> [!INDICATION]
> Écrire la somme binomiale avec une borne entière. Pour compter le degré, regarder les deux facteurs de chaque terme.

#### Solution

La condition sur la somme sélectionne tous les entiers de 0 à $\lfloor n/2\rfloor$. L’expression générale est

$$
f_n(p)=\sum_{k=0}^{\lfloor n/2\rfloor}\binom nk p^k(1-p)^{n-k}
$$

Les deux facteurs variables ont pour degrés $k$ et $n-k$. Le coefficient binomial est constant. Chaque terme est donc de degré au plus $n$, d’où le même majorant pour la somme. **La fonction $f_n$ est polynomiale de degré au plus $n$.**

> [!METHODE]
> Pour majorer le degré d’une somme de produits, additionner les degrés dans chaque produit et prendre le maximum sur les termes. Cette borne se lit avant tout développement.

### Q3

> [!INDICATION]
> Passer de la somme à la moyenne et situer l’espérance d’un essai par rapport au seuil fixe obtenu.

> [!INDICATION]
> Prendre la distance entre $p$ et le seuil comme écart dans la loi faible des grands nombres. Suivant le côté où se trouve $p$, considérer l’événement demandé ou son complémentaire.

#### Solution

En divisant la somme et le seuil par $n$, on passe à la moyenne $\overline X_n=S_n/n$.

$$
f_n(p)=\mathbb P(\overline X_n\le\tfrac12)
$$

Les variables $X_i$ sont indépendantes, de même loi, d’espérance $p$ et de variance $p(1-p)$. La loi faible des grands nombres donne la convergence en probabilité de $\overline X_n$ vers $p$.

Pour $p\ne 1/2$, fixons $\delta=|p-1/2|$, qui est strictement positif. L’événement d’un écart d’au moins $\delta$ entre la moyenne et $p$ a une probabilité qui tend vers zéro.

Si $p<1/2$, une moyenne supérieure au seuil s’écarte de $p$ d’au moins $\delta$.

$$
\{\overline X_n>\tfrac12\}\subseteq\{|\overline X_n-p|\ge\delta\}
$$

Le membre de gauche est l’événement complémentaire de celui qui définit $f_n(p)$. Sa probabilité $1-f_n(p)$ tend vers zéro.

$$
\boxed{\lim_{n\to+\infty} f_n(p)=1}
$$

Si $p>1/2$, une moyenne inférieure ou égale au seuil s’écarte de $p$ d’au moins $\delta$.

$$
\{\overline X_n\le\tfrac12\}\subseteq\{|\overline X_n-p|\ge\delta\}
$$

La probabilité du membre de gauche tend vers zéro.

$$
\boxed{\lim_{n\to+\infty} f_n(p)=0}
$$

> [!METHODE]
> L’inégalité de Bienaymé–Tchebychev fournit aussi une borne quantitative. L’indépendance donne à la moyenne une variance de $p(1-p)/n$. Pour tout écart fixé $\delta>0$, on a
>
> $$
> \mathbb P\bigl(|\overline X_n-p|\ge\delta\bigr)\le\frac{p(1-p)}{n\delta^2}
> $$
>
> L’argument s’applique dès que la distance entre la limite de la moyenne et le seuil est strictement positive.

## Exercice 2

Les repères Q4 à Q8 correspondent, dans l’ordre, aux questions (1), (2), (3), (4a) et (4b) de l’exercice. Les facteurs d’évolution donnent les premières valeurs propres. Dans la question (4), la structure des matrices ramène les calculs à la dimension 2.

**Rappel de cours.** Un vecteur propre est un vecteur non nul dont l’image est un multiple scalaire. Des vecteurs propres associés à des valeurs propres deux à deux distinctes forment une famille libre. Dans une diagonalisation, la $j$-ième valeur sur la diagonale est celle du vecteur propre placé en $j$-ième colonne de la matrice de passage.

### Q4

> [!INDICATION]
> Traduire chaque facteur de croissance en une équation entre le vecteur du lendemain et le vecteur de départ. Quels résultats du cours s’appliquent à ces trois équations dans un espace de dimension 4 ?

#### Solution

Chaque facteur d’évolution multiplie simultanément toutes les coordonnées du vecteur de population.

$$
Au=2u
$$

$$
Av=3v
$$

$$
Aw=\tfrac12 w
$$

Les trois vecteurs sont non nuls par définition et les trois valeurs propres sont distinctes. **La famille $(u,v,w)$ est libre.** L’espace qu’elle engendre a donc pour dimension 3. **Elle n’est ni génératrice ni une base de $\mathbb R^4$.**

> [!METHODE]
> Pour retrouver le résultat de liberté, appliquer à une relation linéaire des matrices de la forme $A-\lambda I_4$ choisies pour annuler tous les termes sauf un. Le coefficient de ce dernier terme doit être nul.

### Q5

> [!INDICATION]
> Chercher des populations initiales concentrées chacune sur un seul type. Que représente alors l’image d’un vecteur de la base canonique ?

#### Solution

Notons $(e_1,e_2,e_3,e_4)$ la base canonique. Prenons **$u=e_1$, $v=e_2$ et $w=e_3$**.

La $i$-ième colonne de $A$ est l’image de $e_i$. On impose les trois premières colonnes et on choisit le dernier coefficient diagonal égal à 1.

$$
\boxed{A=\begin{pmatrix}
2 & 0 & 0 & 0\\
0 & 3 & 0 & 0\\
0 & 0 & \tfrac12 & 0\\
0 & 0 & 0 & 1
\end{pmatrix}}
$$

Cette matrice a des coefficients positifs ou nuls. Les trois premières colonnes sont respectivement $2u$, $3v$ et $\tfrac12 w$, ce qui vérifie les trois règles d’évolution.

### Q6

> [!INDICATION]
> Exprimer la masse totale comme une somme de coordonnées. Chercher un vecteur dans l’espace engendré par $u$ et $v$.

> [!INDICATION]
> Écrire la masse de la combinaison linéaire le jour même et le lendemain. Une fois les deux coefficients trouvés, vérifier que les coordonnées du vecteur obtenu sont admissibles.

#### Solution

La somme $m(y)$ des coordonnées est une application linéaire sur $\mathbb R^4$. Elle donne la masse d’un vecteur de population. Les données du sujet sont

$$
u=\begin{pmatrix}1\\0\\0\\2\end{pmatrix}
$$

$$
v=\begin{pmatrix}2\\1\\1\\2\end{pmatrix}
$$

On a $m(u)=3$ et $m(v)=6$, en grammes. Cherchons $x=\alpha u+\beta v$. Par linéarité, son image est $2\alpha u+3\beta v$. En appliquant $m$ à chacun des deux états, on obtient les conditions

$$
3\alpha+6\beta=1
$$

$$
6\alpha+18\beta=4
$$

En retranchant deux fois la première équation à la seconde, on obtient $6\beta=2$, puis $\beta=\tfrac13$. La première équation donne alors $\alpha=-\tfrac13$. Ainsi $x=\tfrac13(v-u)$, ce qui donne

$$
\boxed{x=\frac13\begin{pmatrix}1\\1\\1\\0\end{pmatrix}}
$$

Les coordonnées de $x$ sont positives ou nulles et somment à 1. On peut vérifier directement la masse du lendemain à partir des images de $u$ et $v$.

$$
Ax=\frac13\begin{pmatrix}4\\3\\3\\2\end{pmatrix}
$$

Les coordonnées de $Ax$ somment bien à 4 grammes.

> [!METHODE]
> Avec des coefficients $\alpha$ et $\beta$ positifs ou nuls, le facteur de croissance total serait une moyenne des facteurs 2 et 3 pondérée par les deux masses initiales. Pour atteindre 4 dans cet espace, il faut donc autoriser un coefficient négatif et contrôler la positivité du vecteur résultant.

### Q7

> [!INDICATION]
> Pour chaque matrice, chercher deux vecteurs propres dont on pourra faire les colonnes de la matrice de passage.

> [!INDICATION]
> Pour $B$, isoler la seconde coordonnée dans la première ligne de l’équation propre. Pour $C$, exploiter la forme triangulaire.

#### Solution

Pour $B$, notons $(a,b)$ les coordonnées d’un vecteur propre associé à $\lambda$. La première ligne donne

$$
b=(\lambda-3)a
$$

Le premier coefficient $a$ est non nul, car son annulation entraînerait aussi celle de $b$. La seconde ligne donne $2a=(\lambda-4)b$. En remplaçant $b$ et en divisant par $a$, il vient

$$
(\lambda-4)(\lambda-3)=2
$$

Après réarrangement et factorisation,

$$
(\lambda-2)(\lambda-5)=0
$$

Pour $\lambda=2$, le choix $a=1$ donne $b=-1$. Pour $\lambda=5$, le même choix donne $b=2$. Ces valeurs vérifient les deux lignes dans chaque cas.

On place ces deux vecteurs dans les colonnes de $P_B$ et les deux valeurs propres dans le même ordre sur la diagonale de $D_B$.

$$
P_B=\begin{pmatrix}1 & 1\\-1 & 2\end{pmatrix}
$$

$$
D_B=\begin{pmatrix}2 & 0\\0 & 5\end{pmatrix}
$$

Pour $C$, la forme triangulaire donne ses valeurs propres $\tfrac12$ et $4$ sur la diagonale.

Pour $\lambda=\tfrac12$, la première ligne est vérifiée pour tout $a$ et la seconde donne $\tfrac72 a+\tfrac72 b=0$. On peut choisir $a=1$ et $b=-1$.

Pour $\lambda=4$, la première ligne impose $a=0$. La seconde étant alors vérifiée, on choisit $b=1$.

$$
P_C=\begin{pmatrix}1 & 0\\-1 & 1\end{pmatrix}
$$

$$
D_C=\begin{pmatrix}\tfrac12 & 0\\0 & 4\end{pmatrix}
$$

Les deux valeurs propres sont distinctes pour chacune des matrices. Les colonnes de $P_B$ et de $P_C$ forment donc des bases de $\mathbb R^2$, ce qui donne

$$
\boxed{B=P_BD_BP_B^{-1}}
$$

$$
\boxed{C=P_CD_CP_C^{-1}}
$$

> [!PIEGE]
> Les coefficients diagonaux donnent les valeurs propres de $C$ grâce à sa structure triangulaire. Dans $B$, les deux coefficients hors diagonale interviennent dans l’équation sur $\lambda$.

### Q8

> [!INDICATION]
> Lire l’action de $A$ sur les deux couples de coordonnées et réutiliser les vecteurs propres de la question précédente.

> [!INDICATION]
> Comparer les positions des coefficients de $A$ et de $A'$. Chercher un même échange d’indices pour les lignes et les colonnes.

#### Solution

Écrivons un vecteur de $\mathbb R^4$ en deux blocs $y$ et $z$ de dimension 2. L’action de $A$ se décompose selon ces blocs.

$$
A\begin{pmatrix}y\\z\end{pmatrix}=\begin{pmatrix}By\\Cz\end{pmatrix}
$$

On place les vecteurs propres de $B$ dans le bloc du haut et ceux de $C$ dans celui du bas, en complétant chaque fois l’autre bloc par des zéros. On réunit les quatre vecteurs obtenus en colonnes.

$$
\boxed{P_A=\begin{pmatrix}
1 & 1 & 0 & 0\\
-1 & 2 & 0 & 0\\
0 & 0 & 1 & 0\\
0 & 0 & -1 & 1
\end{pmatrix}}
$$

Leurs valeurs propres sont $(2,5,\tfrac12,4)$, dans cet ordre. Elles sont distinctes, donc ces quatre colonnes forment une base de $\mathbb R^4$.

Cette base montre que $3$ n’est pas une valeur propre de $A$. La matrice de la question (4) ne peut donc vérifier $Av=3v$ pour un vecteur non nul $v$. On traite ainsi la question (4) indépendamment des hypothèses initiales sur les populations.

Dans $A'$, le bloc $B$ agit sur les coordonnées 1 et 3, et le bloc $C$ sur les coordonnées 2 et 4. Soit $T$ la matrice qui échange les coordonnées 2 et 3. L’échange des lignes puis des colonnes 2 et 3 de $A$ donne

$$
A'=TAT^{-1}
$$

Soit $r$ un vecteur propre de $A$ associé à $\lambda$. Le changement de base donne

$$
A'(Tr)=T(Ar)
$$

Par linéarité, $T(Ar)=\lambda Tr$. L’application inversible $T$ transporte ainsi la base propre de $A$ en celle de $A'$. Les colonnes cherchées s’obtiennent en échangeant deux lignes de $P_A$.

$$
\boxed{P_{A'}=\begin{pmatrix}
1 & 1 & 0 & 0\\
0 & 0 & 1 & 0\\
-1 & 2 & 0 & 0\\
0 & 0 & -1 & 1
\end{pmatrix}}
$$

L’ordre des valeurs propres associées à ces colonnes est $(2,5,\tfrac12,4)$.

## Bilan

- Pour une probabilité binomiale, traduire d’abord le seuil en une liste d’entiers. Pour étudier la limite, ramener la somme à une moyenne et écrire l’inclusion qui compare l’événement rare à un écart fixé.
- Pour une évolution matricielle, appliquer la somme des coordonnées à l’état de départ et à son image. Une combinaison linéaire calculée à partir de ces deux contraintes fournit une population dès que ses coordonnées sont positives ou nulles et sa masse est strictement positive.
- Pour une diagonalisation par blocs, construire les vecteurs propres dans les petits espaces puis les replacer dans les coordonnées du grand espace. Pour contrôler le résultat, multiplier une colonne de la matrice de passage par la matrice de départ et vérifier la valeur propre inscrite sur la diagonale au même rang.
