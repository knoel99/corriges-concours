# HEC Option générale — Mathématiques II 1988 · Corrigé guidé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | GPT-6.2 Astra | xhigh · ultrafast | 04/12/2026 | — |

## Présentation du sujet

Deux matrices décrivent des suites de jets de pièce équilibrée. La première compte la fin de chaque bloc de trois faces, la seconde enregistre définitivement le premier bloc obtenu. Entre ces deux modèles, une récurrence scalaire et ses racines permettent de prévoir la décroissance de la probabilité d’attendre exactement $n$ jets. Sur quatre heures, les matrices et les quatre valeurs initiales constituent des contrôles rapides pour éviter de confondre probabilité cumulée et probabilité ponctuelle.

## Partie I

Pour éviter la multiplication de petites fractions, on calcule d’abord avec les matrices entières $2M$ et $2N$.

### Question 1

> [!INDICATION]
> Multiplier par la matrice entière avant de rétablir les puissances de deux.

#### Solution

Par multiplication matricielle,

$$
4M^2=\begin{pmatrix}2&2&2&2\\1&1&2&1\\1&0&0&1\\0&1&0&0\end{pmatrix},
\quad8M^3=\begin{pmatrix}4&4&4&4\\2&3&2&2\\1&1&2&1\\1&0&0&1\end{pmatrix},
$$

$$
16M^4=\begin{pmatrix}8&8&8&8\\5&4&4&5\\2&3&2&2\\1&1&2&1\end{pmatrix}.
$$

En soustrayant au dernier tableau les tableaux $8M^3$, $4M^2$ et $4M$, on obtient la matrice nulle. Après division par 4, **$4M^4-2M^3-M^2-M=0$.**

### Question 2

> [!INDICATION]
> La dernière colonne est particulièrement simple. La conserver comme contrôle à chaque multiplication.

#### Solution

Le même calcul donne

$$
4N^2=\begin{pmatrix}2&2&1&0\\1&1&1&0\\1&0&0&0\\0&1&2&4\end{pmatrix},
\quad8N^3=\begin{pmatrix}4&3&2&0\\2&2&1&0\\1&1&1&0\\1&2&4&8\end{pmatrix},
$$

$$
16N^4=\begin{pmatrix}7&6&4&0\\4&3&2&0\\2&2&1&0\\3&5&9&16\end{pmatrix}.
$$

Entrée par entrée, $16N^4-3(8N^3)+4N^2+2N+2I_4=0$. En divisant par 2, **$8N^4-12N^3+2N^2+N+I_4=0$.**

## Partie II

Le polynôme caractéristique de la relation $8q_{n+3}=4q_{n+2}+2q_{n+1}+q_n$ est $g(x)=8x^3-4x^2-2x-1$. L’essentiel de l’étude est de comparer les modules de ses racines et de vérifier que la contribution de la racine dominante ne s’annule pas.

### Question 1.a

> [!INDICATION]
> Factoriser la dérivée et calculer la hauteur des deux extremums.

#### Solution

On a $g'(x)=24(x+1/6)(x-1/2)$. En allant de gauche à droite, **$g$ croît de $-\infty$ à $g(-1/6)=-22/27$, décroît jusqu’à $g(1/2)=-2$, puis croît vers $+\infty$**. La courbe passe par $(0,-1)$ et $(1,1)$, avec un point d’inflexion en $x=1/6$ puisque $g''(x)=48x-8$.

![Graphe du polynôme cubique et tangente en 1.](figures/cubique-1988.svg)

### Question 1.b

> [!INDICATION]
> Les deux extremums sont du même côté de l’axe des abscisses.

#### Solution

$g$ est négative jusqu’à $1/2$ inclus. Sur $[1/2,+\infty[$, elle est continue strictement croissante et devient positive, en particulier en 1. **Elle possède une seule racine réelle $r$, avec $1/2<r<1$.**

### Question 2.a

> [!INDICATION]
> Écrire l’équation affine de la tangente à partir de la valeur et de la pente en 1.

#### Solution

Comme $g(1)=1$ et $g'(1)=14$, on a **$t(x)=1+14(x-1)=14x-13$**, d’où **$\rho=13/14$**.

### Question 2.b

> [!INDICATION]
> Contrôler le signe du polynôme aux deux abscisses avant d’invoquer sa monotonie.

#### Solution

On a $g(13/14)=34/343>0$ et $g(13/14-0{,}01)=g(643/700)=-501943/42875000<0$. Ces abscisses sont supérieures à $1/2$, donc

$$
\boxed{13/14-0{,}01<r<13/14}.
$$

### Question 3.a

> [!INDICATION]
> Comparer le coefficient quadratique dans le produit proposé. Utiliser ensuite l’équation en r.

#### Solution

Dans $(x-r)(8x^2+ax+1/r)$, le coefficient de $x^2$ est $a-8r$. Nécessairement **$a=8r-4$**. Le terme constant vaut déjà $-1$. Puisque $g(r)=0$, on a $1/r=8r^2-4r-2$, donc $1/r-ar=-2$. Ce choix réalise bien l’identité, et il est unique.

### Question 3.b

> [!INDICATION]
> Relier le produit des deux racines du facteur quadratique à son terme constant.

#### Solution

La racine réelle $r$ est simple car $g'(r)>0$. Les deux autres racines du cubique réel sont non réelles, conjuguées, et distinctes. Dans le facteur quadratique de 3.a leur produit vaut **$z\bar z=1/(8r)$**, d’où **$|z|=(8r)^{-1/2}<r$**, la dernière inégalité équivalant à $8r^3>1$, vraie car $r>1/2$.

### Question 4.a

> [!INDICATION]
> Substituer une suite géométrique dans la récurrence.

#### Solution

Pour toute racine $w\in\{r,z,\bar z\}$, $8w^{n+3}-4w^{n+2}-2w^{n+1}-w^n=w^n g(w)=0$. **Les trois suites $(r^n),(z^n),(\bar z^n)$ appartiennent à $E$.**

### Question 4.b

> [!INDICATION]
> Combiner les trois équations avec les coefficients d’un polynôme qui s’annule en z et en son conjugué.

> [!INDICATION]
> Conjuguer le système et utiliser son unicité.

#### Solution

Le déterminant du système est celui de Vandermonde en $r,z,\bar z$ multiplié par $rz\bar z$. Il est non nul, car les racines sont distinctes et non nulles. En faisant huit fois la troisième équation plus $a$ fois la deuxième plus $1/r$ fois la première, les contributions de $z,\bar z$ s’annulent par 3.a. Il reste $\alpha(8r^3+ar^2+1)=1$, soit

$$
\boxed{\alpha=(8r^3+ar^2+1)^{-1}.}
$$

Le dénominateur est positif car $r>1/2$ et $a=8r-4>0$. Le système conjugué, après échange des deux colonnes complexes, montre que $(\bar\alpha,\bar\gamma,\bar\beta)$ en est aussi solution. Par unicité, **$\gamma=\bar\beta$.**

### Question 4.c

> [!INDICATION]
> Vérifier les trois premières valeurs, puis utiliser la récurrence. Majorer le reste complexe par son module.

#### Solution

La combinaison $\alpha r^n+\beta z^n+\bar\beta\,\bar z^n$ vérifie la récurrence et prend les valeurs $0,0,1/8$ aux rangs 1, 2 et 3. Ces trois valeurs déterminent toute la suite. Ainsi

$$
\boxed{q_n=\alpha r^n+\beta z^n+\bar\beta\,\bar z^n,\qquad
|q_n-\alpha r^n|\le2|\beta|\,|z|^n=\frac{2|\beta|}{(8r)^{n/2}}.}
$$

### Question 4.d

> [!INDICATION]
> Diviser la majoration par le terme dominant et contrôler le rapport des modules.

#### Solution

Le rapport de l’erreur à $\alpha r^n$ est au plus $(2|\beta|/\alpha)(|z|/r)^n\to0$. On a donc **$q_n\sim\alpha r^n$** et, par quotient de deux équivalents de termes consécutifs, **$q_{n+1}/q_n\to r$**.

### Question 5.a

> [!INDICATION]
> Conserver la précision interne et arrondir uniquement les valeurs affichées.

#### Solution

On peut calculer les valeurs jusqu’au rang $n$ ainsi, avec la convention que l’indice 0 reste inutilisé.

```python
def termes_q(n):
    q = [0.0] * (n + 1)
    if n >= 3:
        q[3] = 1 / 8
    for k in range(4, n + 1):
        q[k] = (4 * q[k - 1] + 2 * q[k - 2] + q[k - 3]) / 8
    return q
```

Pour le dernier quotient, on calcule aussi $q_{16}$. Aux rangs 1 et 2, le quotient est indéfini.

| $k$ | $q_k$ | $q_{k+1}/q_k$ | $k$ | $q_k$ | $q_{k+1}/q_k$ |
|---:|---:|---:|---:|---:|---:|
| 1 | 0,000000 | — | 9 | 0,046875 | 0,9167 |
| 2 | 0,000000 | — | 10 | 0,042969 | 0,9205 |
| 3 | 0,125000 | 0,5000 | 11 | 0,039551 | 0,9198 |
| 4 | 0,062500 | 1,0000 | 12 | 0,036377 | 0,9195 |
| 5 | 0,062500 | 1,0000 | 13 | 0,033447 | 0,9197 |
| 6 | 0,062500 | 0,8750 | 14 | 0,030762 | 0,9196 |
| 7 | 0,054688 | 0,9286 | 15 | 0,028290 | 0,9196 |
| 8 | 0,050781 | 0,9231 | | | |

### Question 5.b

> [!INDICATION]
> Prendre le zéro de la tangente près de la première approximation, puis encadrer sa position par deux multiples consécutifs de la précision voulue.

#### Solution

En reprenant la tangente en $x=\rho$ puis en itérant $x\mapsto x-g(x)/g'(x)$ sur la branche croissante, on obtient une approximation près de $0{,}91964$. Le contrôle des signes donne $g(0{,}9196)\simeq-0{,}00047455$ et $g(0{,}9197)\simeq0{,}00061955$. Ainsi **$0{,}9196<r<0{,}9197$**. En reportant $r\simeq0{,}9196434$ dans la formule de 4.b avec $a=8r-4$, on trouve **$\alpha\simeq0{,}09939$**.

## Partie III.A

La variable $Y_n$ compte les faces depuis le dernier pile par cycles de trois. Un pile remet le compteur à zéro. Un face venant après l’état 3 commence un nouveau bloc.

### Question 1

> [!INDICATION]
> Lister les prédécesseurs possibles de chacun des quatre états, puis appliquer l’indépendance du prochain jet.

#### Solution

Notons $p_j=P(Y_n=j)$. Un pile vient de n’importe quel état et donne 0. Un face donne 1 depuis 0 ou 3, 2 depuis 1, et 3 depuis 2. Ainsi, dans l’ordre des états $0,1,2,3$, les probabilités au rang suivant sont

$$
\boxed{\tfrac12(p_0+p_1+p_2+p_3),\quad\tfrac12(p_0+p_3),\quad\tfrac12 p_1,\quad\tfrac12 p_2.}
$$

### Question 2.a

> [!INDICATION]
> Lire les coefficients des quatre équations précédentes comme des lignes de matrice.

#### Solution

En notant $V_n=(a_n,b_n,c_n,d_n)^\mathsf T$, les coefficients de III.A.1 sont exactement les quatre lignes de $M$. **$V_{n+1}=MV_n$ pour $n\ge1$.**

### Question 2.b

> [!INDICATION]
> Multiplier la première identité matricielle du problème par la colonne de probabilités du rang précédent.

#### Solution

Pour $n\ge2$, la relation (1) appliquée à $V_{n-1}$ donne **$4V_{n+3}=2V_{n+2}+V_{n+1}+V_n$**. En prenant la dernière coordonnée, **$4d_{n+3}=2d_{n+2}+d_{n+1}+d_n$**.

### Question 2.c

> [!INDICATION]
> Aux premiers rangs, nommer les seules suites de jets achevant un bloc exactement au rang indiqué.

#### Solution

Trois faces ne peuvent achever un bloc en un ou deux jets. Au troisième jet la seule possibilité est FFF. Au quatrième, c’est PFFF, car FFFF a achevé son premier bloc au rang 3. Ainsi **$d_1=d_2=0$, $d_3=1/8$, $d_4=1/16$.**

### Question 2.d

> [!INDICATION]
> Initialiser les quatre valeurs avant d’utiliser la récurrence obtenue pour n au moins égal à deux.

#### Solution

Pour $k=5,\ldots,n$, l’algorithme utilise $d_k=(2d_{k-1}+d_{k-2}+d_{k-3})/4$ à partir des quatre valeurs de 2.c. On obtient

| $k$ | $d_k$ | $k$ | $d_k$ | $k$ | $d_k$ |
|---:|---:|---:|---:|---:|---:|
| 1 | 0,000000 | 6 | 0,078125 | 11 | 0,071289 |
| 2 | 0,000000 | 7 | 0,070313 | 12 | 0,071533 |
| 3 | 0,125000 | 8 | 0,070313 | 13 | 0,071411 |
| 4 | 0,062500 | 9 | 0,072266 | 14 | 0,071411 |
| 5 | 0,062500 | 10 | 0,071289 | 15 | 0,071442 |

Les valeurs se rapprochent d’environ $0{,}07143$, au lieu de tendre vers zéro comme $q_n$. En effet les transitions donnent $d_{n+3}=(a_n+d_n)/8=1/16+d_n/8$ pour $n\ge1$, donc $d_{n+3}-1/14=(d_n-1/14)/8$. **La limite est $1/14$.**

## Partie III.B

Cette fois, $Z_n$ conserve l’état 3 une fois le premier bloc achevé. Il représente donc le fait qu’une série de trois faces est déjà apparue, quel que soit le résultat du jet courant.

### Question 1

> [!INDICATION]
> Examiner séparément la colonne de l’état absorbant et les trois colonnes qui correspondent à une attente encore en cours.

#### Solution

Notons $p'_j=P(Z_n=j)$. Un pile ramène à zéro depuis les états 0, 1, 2. Un face avance d’un cran dans ces mêmes états. Depuis 3, les deux résultats maintiennent l’état 3. Ainsi les quatre probabilités au rang suivant valent

$$
\boxed{\tfrac12(p'_0+p'_1+p'_2),\quad\tfrac12 p'_0,\quad\tfrac12 p'_1,\quad\tfrac12 p'_2+p'_3.}
$$

### Question 2.a

> [!INDICATION]
> Rassembler les nouvelles équations dans le même ordre de coordonnées qu’en III.A.

#### Solution

Pour $W_n=(a'_n,b'_n,c'_n,d'_n)^\mathsf T$, les relations de III.B.1 ont pour matrice $N$, avec une quatrième colonne $(0,0,0,1)^\mathsf T$. **$W_{n+1}=NW_n$.**

### Question 2.b

> [!INDICATION]
> La relation (2) comporte un terme en identité. Quelle colonne subsiste grâce à ce terme ?

#### Solution

En multipliant (2) à droite par $W_n$, on obtient **$8W_{n+4}=12W_{n+3}-2W_{n+2}-W_{n+1}-W_n$** pour $n\ge1$. Par dernière coordonnée, **$8d'_{n+4}=12d'_{n+3}-2d'_{n+2}-d'_{n+1}-d'_n$.**

### Question 2.c

> [!INDICATION]
> Interpréter la dernière coordonnée comme une fonction de répartition.

#### Solution

Le premier bloc nécessite au moins trois jets. Les événements donnant $X=3$ et $X=4$ sont respectivement FFF et PFFF, donc **$P(X=1)=P(X=2)=0$, $P(X=3)=1/8$, $P(X=4)=1/16$**. Comme l’état 3 est absorbant, $d'_n=P(X\le n)$ et **$P(X=n)=d'_n-d'_{n-1}$ pour $n\ge2$**. Le premier bloc finit par apparaître presque sûrement, car l’absence de FFF dans les $k$ premiers blocs disjoints de longueur 3 a probabilité $(7/8)^k\to0$.

### Question 2.d

> [!INDICATION]
> Faire apparaître les différences de termes consécutifs dans la récurrence du cumul.

> [!INDICATION]
> Vérifier le rang initial qui ne relève pas immédiatement de cette récurrence.

#### Solution

Posons $p_n=P(X=n)$. La récurrence de 2.b s’écrit
$8(d'_{n+4}-d'_{n+3})=4(d'_{n+3}-d'_{n+2})+2(d'_{n+2}-d'_{n+1})+(d'_{n+1}-d'_n)$.
Donc $8p_{j+3}=4p_{j+2}+2p_{j+1}+p_j$ pour $j=n+1\ge2$. Elle vaut aussi pour $j=1$ par les quatre valeurs de III.B.2.c. La suite $p$ possède par conséquent les mêmes données initiales et la même récurrence que $q$. **$P(X=n)=q_n$ pour tout $n\ge1$**, et II.4.d donne

$$
\boxed{P(X=n)\sim\alpha r^n,\qquad\lim_{n\to\infty}\frac{P(X=n+1)}{P(X=n)}=r.}
$$

## Bilan

Le choix de la quatrième colonne distingue le comptage répété d’un bloc et l’attente du premier bloc. Les récurrences héritées des matrices concernent d’abord les coordonnées de leurs vecteurs de probabilités. Pour la loi de la première occurrence, il faut encore prendre la différence des probabilités cumulées. Le module strictement inférieur des deux racines complexes explique alors la stabilité des quotients numériques.
