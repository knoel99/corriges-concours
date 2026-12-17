# CCINP MP — Maths 2 2017 · Corrigé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | mistral-large-4 | high · vitesse non renseignée | non renseignée | — |

## Présentation du sujet

Épreuve spécifique de Mathématiques 2 du concours CCINP, filière MP, session 2017 (jeudi 4 mai, 8 h – 12 h, calculatrices autorisées). Le sujet comporte **un seul problème, en cinq parties et 33 questions**, consacré aux **matrices stochastiques** et aux **chaînes de Markov** :

- **Partie I (Q1–Q7)**, indépendante des autres : exemple à deux états de chaîne de Markov, de matrice de transition $A = \begin{pmatrix} 1/2 & 1/2 \\ 1/4 & 3/4 \end{pmatrix}$ ; loi de $X_1$, relation $\mu_{n+1} = \mu_n A$, loi de $X_5$, temps de premier accès $T$, diagonalisation de $A$, continuité, convergence de $(A^n)$ et de $(\mu_n)$ ;
- **Partie II (Q8–Q15)** : spectre d'une matrice stochastique — 1 est valeur propre, les valeurs propres sont de module $\le 1$, localisation par disques, simplicité de la valeur propre 1 lorsque $A > 0$ ;
- **Partie III (Q16–Q21)** : convergence de la suite $(A^n)$ lorsque $A$ est stochastique strictement positive (contre-exemple, nilpotence, blocs) ;
- **Partie IV (Q22–Q28)**, qui utilise les résultats des parties II et III : probabilité invariante par $A$ — existence, unicité ;
- **Partie V (Q29–Q33)**, partie informatique en Python, indépendante : calcul effectif de la probabilité invariante par itérations.

Notions mobilisées : norme infinie, spectre et réduction, continuité des applications linéaires en dimension finie, suites de matrices, croissance comparée, algorithmique Python sur les listes.

**Limite de la source** : en Q13, la « représentation » des disques est donnée en texte et en tableau (centres et rayons) ; en Q3, le calcul demandé « à l'aide de la calculatrice » est mené en valeur exacte, puis arrondi au centième.

## Partie I — Un exemple de chaîne de Markov

### Q1
#### Solution
Depuis l'état 1, la particule passe à l'état 2 avec probabilité $\frac12$, donc reste à l'état 1 avec probabilité $1 - \frac12 = \frac12$. Depuis l'état 2, elle passe à l'état 1 avec probabilité $\frac14$. Par la formule des probabilités totales appliquée au système complet d'événements $\{X_0 = 1\}, \{X_0 = 2\}$ :
$$P(X_1 = 1) = P(X_1 = 1 \mid X_0 = 1)\,P(X_0 = 1) + P(X_1 = 1 \mid X_0 = 2)\,P(X_0 = 2)$$
$$P(X_1 = 1) = \frac12 \times \frac12 + \frac14 \times \frac12 = \frac38$$
$$
\boxed{P(X_1 = 2) = 1 - P(X_1 = 1) = \frac58}
$$
La loi de $X_1$ est $\left(\frac38, \frac58\right)$.

### Q2
#### Solution
Soit $n \in \mathbb{N}$. En conditionnant par la valeur de $X_n$ (formule des probabilités totales), pour tout $j \in \{1,2\}$ :
$$\mu_{n+1}(j) = P(X_{n+1} = j) = \sum_{i=1}^{2} P(X_n = i)\,P(X_{n+1} = j \mid X_n = i)$$
Les probabilités de transition sont $a_{11} = \frac12$, $a_{12} = \frac12$, $a_{21} = \frac14$, $a_{22} = \frac34$, donc
$$\mu_{n+1}(j) = \sum_{i=1}^{2} \mu_n(i)\,a_{ij} = (\mu_n A)_j$$
avec
$$A = \begin{pmatrix} \frac12 & \frac12 \\ \frac14 & \frac34 \end{pmatrix}$$
ce qui établit, pour tout $n \in \mathbb{N}$ :
$$\boxed{\mu_{n+1} = \mu_n A}$$

### Q3
#### Solution
En itérant la relation de Q2 (à la calculatrice, ou au moyen de la forme close de $A^n$ établie en Q5), on obtient $\mu_5 = \mu_0 A^5$ avec $\mu_0 = \left(\frac12, \frac12\right)$ :
$$\mu_5(1) = \frac13 + \frac16\left(\frac14\right)^5 = \frac13 + \frac{1}{6144} = \frac{683}{2048}$$
$$\mu_5(2) = 1 - \frac{683}{2048} = \frac{1365}{2048}$$
Valeurs approchées : $\mu_5(1) \approx 0{,}3335$ et $\mu_5(2) \approx 0{,}6665$. Arrondies au centième :
$$\boxed{\mu_5 \approx (0{,}33,\ 0{,}67)}$$

### Q4
#### Solution
L'événement $\{T = 1\}$ est $\{X_1 = 1\}$, donc d'après Q1 :
$$\boxed{P(T = 1) = P(X_1 = 1) = \frac38}$$
Pour $k \ge 2$, $\{T = k\} = \{X_1 = 2,\ X_2 = 2,\ \dots,\ X_{k-1} = 2,\ X_k = 1\}$. Par la propriété de Markov, les transitions s'enchaînent : une transition $2 \to 1$ au rang $k$ (probabilité $\frac14$), précédée de $k-2$ transitions $2 \to 2$ (probabilité $\frac34$ chacune), sachant $X_1 = 2$ (probabilité $\frac58$ d'après Q1), pour tout $k \ge 2$ :
$$P(T = k) = P(X_1 = 2)\left(\frac34\right)^{k-2}\frac14$$
$$
\boxed{P(T = k) = \frac{5}{32}\left(\frac34\right)^{k-2}}
$$
On vérifie que $\sum_{k \ge 1} P(T = k) = \frac38 + \frac{5/32}{1 - 3/4} = \frac38 + \frac58 = 1$ : $T$ est presque sûrement fini.

### Q5
#### Solution
Le polynôme caractéristique de $A$ est
$$\chi_A(X) = \left(\frac12 - X\right)\left(\frac34 - X\right) - \frac12 \times \frac14 = X^2 - \frac54 X + \frac14 = (X - 1)\left(X - \frac14\right)$$
Les valeurs propres $1$ et $\frac14$ sont distinctes, donc $A$ est diagonalisable. Un vecteur propre pour $1$ est $u_1 = (1, 1)^T$ ; un vecteur propre pour $\frac14$ est $u_2 = (2, -1)^T$ (on vérifie $A u_2 = \frac14 u_2$). En posant
$$Q = \begin{pmatrix} 1 & 2 \\ 1 & -1 \end{pmatrix}$$
($\det Q = -3 \ne 0$, coefficients entiers), on a bien
$$\boxed{A = Q \begin{pmatrix} 1 & 0 \\ 0 & \frac14 \end{pmatrix} Q^{-1}}$$

### Q6
#### Solution
Les applications $M \mapsto Q M Q^{-1}$ et $M \mapsto \mu_0 M$ sont **linéaires** sur $M_2(\mathbb{R})$, espace vectoriel de dimension finie. Toute application linéaire d'un espace vectoriel normé de dimension finie dans un espace vectoriel normé est continue (elle est bornée pour une norme quelconque, toutes les normes étant équivalentes en dimension finie) :
$$\boxed{M \mapsto QMQ^{-1} \text{ et } M \mapsto \mu_0 M \text{ sont continues}}$$

### Q7
#### Solution
De Q5, $A^n = Q \operatorname{diag}\left(1, \left(\frac14\right)^n\right) Q^{-1}$. Comme $\left|\frac14\right| < 1$, on a $\left(\frac14\right)^n \to 0$, donc par continuité de $M \mapsto QMQ^{-1}$ (Q6) :
$$\lim_{n \to +\infty} A^n = Q \begin{pmatrix} 1 & 0 \\ 0 & 0 \end{pmatrix} Q^{-1} = \begin{pmatrix} \frac13 & \frac23 \\ \frac13 & \frac23 \end{pmatrix}$$
Puis, par continuité de $M \mapsto \mu_0 M$ (Q6), avec $\mu_0 = \left(\frac12, \frac12\right)$ :
$$\lim_{n \to +\infty} \mu_n = \mu_0 \begin{pmatrix} \frac13 & \frac23 \\ \frac13 & \frac23 \end{pmatrix} = \left(\frac13,\ \frac23\right)$$
$$
\boxed{\lim_{n \to +\infty} A^n = \begin{pmatrix} \frac13 & \frac23 \\ \frac13 & \frac23 \end{pmatrix}}
$$
$$
\boxed{\lim_{n \to +\infty} \mu_n = \left(\frac13,\ \frac23\right)}
$$

## Partie II — Spectre d'une matrice stochastique

### Q8
#### Solution
Soit $u = (1, \dots, 1)^T \in \mathbb{R}^p$. Pour tout $i \in \{1, \dots, p\}$, comme $A$ est stochastique :
$$(Au)_i = \sum_{j=1}^{p} a_{ij} \times 1 = 1$$
donc $Au = u$ avec $u \ne 0$ :
$$\boxed{1 \text{ est valeur propre de } A \text{, de vecteur propre } u = (1,\dots,1)^T}$$

### Q9
#### Solution
Soit $x = (x_1, \dots, x_p)^T \in \mathbb{C}^p$. Pour tout $i$, par inégalité triangulaire et positivité des $a_{ij}$ :
$$|(Ax)_i| = \left|\sum_{j=1}^{p} a_{ij} x_j\right| \le \sum_{j=1}^{p} a_{ij} |x_j|$$
Comme $|x_j| \le \|x\|_\infty$ pour tout $j$ et $\sum_{j=1}^{p} a_{ij} = 1$ :
$$|(Ax)_i| \le \sum_{j=1}^{p} a_{ij} \|x\|_\infty = \|x\|_\infty$$
En passant au maximum sur $i$ :
$$\boxed{\|Ax\|_\infty \le \|x\|_\infty}$$

### Q10
#### Solution
Soit $\lambda \in \mathbb{C}$ une valeur propre de $A$ et $x \ne 0$ un vecteur propre associé : $Ax = \lambda x$. D'après Q9 :
$$|\lambda|\,\|x\|_\infty = \|\lambda x\|_\infty = \|Ax\|_\infty \le \|x\|_\infty$$
Comme $x \ne 0$, on a $\|x\|_\infty > 0$, donc :
$$\boxed{|\lambda| \le 1}$$

### Q11
#### Solution
Soit $x \ne 0$ tel que $Ax = \lambda x$. En posant $y = \dfrac{x}{\|x\|_\infty}$, on a $Ay = \lambda y$ par linéarité, et
$$\boxed{\|y\|_\infty = 1}$$

### Q12
#### Solution
Soit $i \in \{1, \dots, p\}$ tel que $|x_i| = 1$. La $i$-ème ligne de $Ax = \lambda x$ s'écrit $\lambda x_i = \sum_{j=1}^{p} a_{ij} x_j$, d'où en isolant le terme $j = i$ :
$$(\lambda - a_{ii})\,x_i = \sum_{j \ne i} a_{ij} x_j$$
En passant aux modules, avec $|x_i| = 1$ et $|x_j| \le 1$ pour tout $j$ :
$$|\lambda - a_{ii}| \le \sum_{j \ne i} a_{ij} |x_j| \le \sum_{j \ne i} a_{ij} = 1 - a_{ii}$$
$$\boxed{|\lambda - a_{ii}| \le 1 - a_{ii}}$$

### Q13
#### Solution
D'après Q12, pour chaque $i \in \{1, 2, 3\}$, toute valeur propre $\lambda$ de $A$ appartient au disque fermé de centre $a_{ii}$ et de rayon $1 - a_{ii}$ :

| $i$ | centre $a_{ii}$ | rayon $1 - a_{ii}$ |
|---|---|---|
| 1 | $\frac12$ | $\frac12$ |
| 2 | $\frac16$ | $\frac56$ |
| 3 | $\frac13$ | $\frac23$ |

**Représentation** (plan complexe, axe réel horizontal) : les trois centres sont sur l'axe réel, en $\frac16$, $\frac13$, $\frac12$ ; chaque disque a le point $1$ sur son bord, car $|1 - a_{ii}| = 1 - a_{ii}$. De plus $D\left(\frac12, \frac12\right) \subset D\left(\frac16, \frac56\right)$ et $D\left(\frac13, \frac23\right) \subset D\left(\frac16, \frac56\right)$ (tangence intérieure en $1$, puisque $\frac16 + \frac56 = 1$), donc la réunion des trois disques est le disque $D\left(\frac16, \frac56\right)$. Conclusion :
$$
\boxed{\operatorname{Sp}(A) \subset D\left(\frac12, \frac12\right) \cup D\left(\frac16, \frac56\right) \cup D\left(\frac13, \frac23\right) = D\left(\frac16, \frac56\right)}
$$

### Q14
#### Solution
Soit $\lambda$ une valeur propre de $\widetilde{B}$. Montrons que $\lambda \ne 0$. Si $\lambda = 0$, l'inégalité admise fournit un $i \in \{1, \dots, p-1\}$ tel que
$$|0 - (a_{ii} - 1)| \le 1 - a_{ii} - a_{i,p}$$
c'est-à-dire, comme $a_{ii} \le 1$ :
$$1 - a_{ii} \le 1 - a_{ii} - a_{i,p}$$
donc $a_{i,p} \le 0$. Or $A$ est strictement positive, donc $a_{i,p} > 0$ : contradiction. Ainsi $0$ n'est pas valeur propre de $\widetilde{B}$ :
$$\boxed{\widetilde{B} \text{ est inversible}}$$

### Q15
#### Solution
Posons $B = A - I_p$. Écrivons $B$ par blocs, avec $\widetilde{B}$ en haut à gauche (taille $p-1$) :
$$B = \begin{pmatrix} \widetilde{B} & c \\ \ell & d \end{pmatrix}$$
où $c = (a_{1,p}, \dots, a_{p-1,p})^T \in \mathbb{K}^{p-1}$. Soit $x \in \ker(A - I_p) = \ker B$, écrivons $x = \begin{pmatrix} y \\ x_p \end{pmatrix}$ avec $y \in \mathbb{K}^{p-1}$. Les $p-1$ premières lignes de $Bx = 0$ donnent
$$\widetilde{B}\,y + c\,x_p = 0$$
et comme $\widetilde{B}$ est inversible (Q14) :
$$y = -x_p\, \widetilde{B}^{-1} c$$
Le vecteur $x$ est donc entièrement déterminé par sa dernière coordonnée $x_p$ : l'application linéaire $x \mapsto x_p$ restreinte à $\ker B$ est injective, donc $\dim \ker B \le 1$. Par ailleurs $1$ est valeur propre de $A$ (Q8), donc $\dim \ker B \ge 1$. Finalement :
$$\boxed{\dim \ker(A - I_p) = 1}$$

## Partie III — Itérées d'une matrice stochastique

### Q16
#### Solution
La symétrie orthogonale par rapport à la droite d'équation $y = x$ échange les deux coordonnées : $s(x, y) = (y, x)$. Sa matrice dans la base canonique de $\mathbb{R}^2$ est
$$\boxed{B = \begin{pmatrix} 0 & 1 \\ 1 & 0 \end{pmatrix}}$$

### Q17
#### Solution
**Non.** La matrice $B$ de Q16 est stochastique (coefficients positifs ou nuls, somme de chaque ligne égale à 1) mais n'est pas strictement positive (elle comporte des zéros). Or $B^2 = I_2$, donc $B^{2k} = I_2$ et $B^{2k+1} = B$ pour tout $k$ : la suite $(B^n)$ admet deux valeurs d'adhérence distinctes, elle ne converge pas. La stricte positivité est donc essentielle dans la Proposition 2.

### Q18
#### Solution
Une matrice nilpotente n'a que des valeurs propres nulles, donc son polynôme caractéristique est $\chi_N(X) = X^p$. Par le théorème de Cayley-Hamilton :
$$\boxed{N^p = 0}$$

### Q19
#### Solution
Pour $n \ge k$, $\binom{n}{k} = \dfrac{n(n-1)\cdots(n-k+1)}{k!}$ et chaque facteur $n - j$ est équivalent à $n$ quand $n \to +\infty$, donc
$$\frac{\binom{n}{k}}{n^k} \longrightarrow \frac{1}{k!}$$
c'est-à-dire $\binom{n}{k} \sim \dfrac{n^k}{k!}$. Par croissance comparée, comme $|\lambda| < 1$, on a $n^k \lambda^n \to 0$ lorsque $n \to +\infty$. Par conséquent :
$$\binom{n}{k}\lambda^{n-k} = \frac{\binom{n}{k}}{n^k} \times \frac{n^k \lambda^n}{\lambda^k} \longrightarrow \frac{1}{k!} \times 0 = 0$$
$$\boxed{\lim_{n \to +\infty} \binom{n}{k} \lambda^{n-k} = 0}$$

### Q20
#### Solution
$I_p$ et $N$ commutent, donc la formule du binôme de Newton s'applique. Comme $N^k = 0$ pour $k \ge p$ (Q18), seuls les termes $k \le p-1$ subsistent :
$$(\lambda I_p + N)^n = \sum_{k=0}^{n} \binom{n}{k} \lambda^{n-k} N^k = \sum_{k=0}^{p-1} \binom{n}{k} \lambda^{n-k} N^k$$
Chaque terme de cette somme finie tend vers 0 d'après Q19, donc
$$\boxed{\lim_{n \to +\infty} (\lambda I_p + N)^n = 0}$$

### Q21
#### Solution
Soit $P \in GL_p(\mathbb{C})$ telle que $A = P D P^{-1}$ avec
$$D = \operatorname{diag}\left(1,\ \lambda_1 I_{p_1} + N_1,\ \dots,\ \lambda_r I_{p_r} + N_r\right)$$
où les $N_i$ sont nilpotentes et, d'après la Proposition 1, $|\lambda_i| < 1$ pour tout $i$. Alors
$$A^n = P D^n P^{-1}$$
avec
$$D^n = \operatorname{diag}\left(1,\ (\lambda_1 I_{p_1} + N_1)^n,\ \dots,\ (\lambda_r I_{p_r} + N_r)^n\right)$$
D'après Q20, chaque bloc $(\lambda_i I_{p_i} + N_i)^n$ tend vers la matrice nulle, donc
$$D^n \longrightarrow \operatorname{diag}(1, 0, \dots, 0)$$
Par continuité du produit matriciel :
$$\boxed{\lim_{n \to +\infty} A^n = P \operatorname{diag}(1, 0, \dots, 0) P^{-1}}$$
La suite $(A^n)_{n \in \mathbb{N}}$ converge dans $M_p(\mathbb{C})$ ; la limite est réelle car c'est la limite des matrices réelles $A^n$ (ou parce que $A^n \in M_p(\mathbb{R})$ et $M_p(\mathbb{R})$ est fermé dans $M_p(\mathbb{C})$).

## Partie IV — Probabilité invariante par une matrice stochastique

### Q22
#### Solution
Notons $S$ l'ensemble des vecteurs stochastiques de $\mathbb{R}^p$ (l'énoncé écrit $\mathbb{R}^n$ ; il s'agit de $\mathbb{R}^p$, cohérent avec $\mu \in \mathbb{R}^p$). Alors
$$S = \bigcap_{i=1}^{p} \{x \in \mathbb{R}^p : x_i \ge 0\} \cap \left\{x \in \mathbb{R}^p : \sum_{i=1}^{p} x_i = 1\right\}$$
Chaque ensemble $\{x : x_i \ge 0\}$ est fermé, image réciproque du fermé $[0, +\infty[$ par la forme linéaire continue $x \mapsto x_i$ ; l'ensemble $\{x : \sum_i x_i = 1\}$ est fermé, image réciproque du fermé $\{1\}$ par la forme linéaire continue $x \mapsto \sum_i x_i$. $S$ est donc une intersection finie de fermés :
$$\boxed{S \text{ est une partie fermée de } \mathbb{R}^p}$$

### Q23
#### Solution
D'après la Proposition 2 (partie III), la suite $(A^n)$ converge vers une matrice $L \in M_p(\mathbb{R})$. Par continuité du produit matriciel :
$$\mu_n = \mu_0 A^n \longrightarrow \mu_0 L =: \mu_\infty$$
De plus, $\mu_{n+1} = \mu_n A$ pour tout $n$ ; en passant à la limite dans cette égalité (continuité de la multiplication à droite par la matrice $A$) :
$$\boxed{\mu_\infty = \mu_\infty A}$$

### Q24
#### Solution
Soit $\mu = (m_1, \dots, m_p)$ un vecteur ligne stochastique. Pour tout $j$, comme $m_i \ge 0$ et $a_{ij} \ge 0$ :
$$(\mu A)_j = \sum_{i=1}^{p} m_i a_{ij} \ge 0$$
De plus, les sommations étant finies, on peut les échanger, et $\sum_{j=1}^{p} a_{ij} = 1$ :
$$\sum_{j=1}^{p} (\mu A)_j = \sum_{i=1}^{p} m_i \sum_{j=1}^{p} a_{ij} = \sum_{i=1}^{p} m_i \times 1 = 1$$
$$\boxed{\mu A \text{ est un vecteur stochastique}}$$

### Q25
#### Solution
$\mu_0$ est stochastique ; si $\mu_n$ est stochastique, alors $\mu_{n+1} = \mu_n A$ l'est encore d'après Q24. Par récurrence, $\mu_n$ est stochastique pour tout $n$. D'après Q22, l'ensemble $S$ des vecteurs stochastiques est fermé, et $\mu_n \to \mu_\infty$ (Q23), donc $\mu_\infty \in S$ : le vecteur $\mu_\infty$ est stochastique. Avec Q23 :
$$\boxed{\mu_\infty \text{ est une probabilité invariante par } A}$$

### Q26
#### Solution
La relation $\mu A = \mu$ équivaut, par transposition, à ${}^t(\mu A) = {}^t\mu$, soit ${}^tA\,{}^t\mu = {}^t\mu$. Donc
$$\boxed{\mu \text{ est une probabilité invariante} \iff {}^t\mu \text{ est vecteur propre de } {}^tA \text{ associé à la valeur propre } 1}$$

### Q27
#### Solution
On a ${}^tA - I_p = {}^t(A - I_p)$, et $\operatorname{rg}({}^tM) = \operatorname{rg}(M)$ pour toute matrice $M$. Par le théorème du rang :
$$\dim \ker({}^tA - I_p) = p - \operatorname{rg}({}^tA - I_p) = p - \operatorname{rg}(A - I_p) = \dim \ker(A - I_p)$$
Or $A$ est strictement positive, donc d'après Q15, $\dim \ker(A - I_p) = 1$. Ainsi :
$$\boxed{\dim \ker({}^tA - I_p) = 1}$$

### Q28
#### Solution
D'après Q26, les probabilités invariantes par $A$ sont exactement les vecteurs $\mu$ tels que ${}^t\mu \in \ker({}^tA - I_p) \setminus \{0\}$. D'après Q27, $\ker({}^tA - I_p)$ est une droite vectorielle. On sait (Q23–Q25) que $\mu_\infty$ est une probabilité invariante, donc ${}^t\mu_\infty$ engendre cette droite : tout vecteur de la droite s'écrit $c\,{}^t\mu_\infty$ avec $c \in \mathbb{R}$. La somme des coordonnées de $c\,{}^t\mu_\infty$ vaut $c \times \sum_i (\mu_\infty)_i = c \times 1 = c$. Pour que $c\,{}^t\mu_\infty$ corresponde à un vecteur stochastique, il faut que cette somme vaille 1, donc $c = 1$ (et $c = 1$ convient bien, puisque $\mu_\infty$ est stochastique). Il existe donc exactement une probabilité invariante :
$$\boxed{A \text{ admet une unique probabilité invariante par } A, \text{ à savoir } \mu_\infty}$$

## Partie V — Informatique : calcul effectif de la probabilité invariante

### Q29
#### Solution
$A = [[1,2,3], [4,5,6], [7,8,9], [10,11,12]]$ est une liste de 4 listes (les lignes). L'indexation commence à 0. Donc :

- `len(A)` renvoie le nombre de lignes : **4** ;
- `A[1]` renvoie la deuxième ligne : **[4, 5, 6]** ;
- `A[2][1]` renvoie l'élément d'indice 1 de la troisième ligne : **8**.

### Q30
#### Solution
```python
def difference(x, y):
    return [x[i] - y[i] for i in range(len(x))]
```
Vérification : `difference([5, 2], [3, 7])` renvoie `[2, -5]`.

### Q31
#### Solution
On parcourt la liste en mémorisant le plus grand des $|x_i|$ rencontrés (sans utiliser `max`) :
```python
def norme(x):
    m = abs(x[0])
    for i in range(1, len(x)):
        if abs(x[i]) > m:
            m = abs(x[i])
    return m
```

### Q32
#### Solution
Le produit du vecteur ligne $x$ par la matrice $A$ a pour coefficients $(xA)_j = \sum_i x_i a_{ij}$ :
```python
def itere(x, A):
    p = len(x)
    return [sum(x[i] * A[i][j] for i in range(p)) for j in range(p)]
```
Vérification : `itere([1, 1], [[1, 2], [4, 5]])` renvoie `[5, 7]`.

### Q33
#### Solution
On part de $\mu_0 = \left(\frac1p, \dots, \frac1p\right)$, on itère avec `itere`, et on s'arrête dès que la norme infinie de la différence entre deux termes consécutifs est $\le \varepsilon$ :
```python
def probaInvariante(A, eps):
    p = len(A)
    mu = [1.0 / p] * p
    while norme(difference(itere(mu, A), mu)) > eps:
        mu = itere(mu, A)
    return mu
```
**Vérification sur l'exemple de l'énoncé** : pour $A = \begin{pmatrix} 1/2 & 1/2 \\ 1/4 & 3/4 \end{pmatrix}$ et $\varepsilon = 10^{-6}$, on a $\mu_k = \left(\frac13 + \frac16 4^{-k},\ \frac23 - \frac16 4^{-k}\right)$ et $\|\mu_{k+1} - \mu_k\|_\infty = \frac18 4^{-k}$, qui vaut au plus $10^{-6}$ pour la première fois pour $k = 9$ ; la fonction renvoie alors $\mu_9$ :
$$\texttt{probaInvariante}(A, 10^{-6}) = [0.33333396911621094,\ 0.6666660308837891]$$
conforme à la valeur annoncée dans l'énoncé.

## Bilan

- **Partie I** : chaîne de Markov homogène à deux états ; relation $\mu_{n+1} = \mu_n A$ ; loi de $X_5$ : $\mu_5 = (\frac{683}{2048}, \frac{1365}{2048}) \approx (0{,}33, 0{,}67)$ ; temps de premier accès : $P(T=1) = \frac38$ et $P(T=k) = \frac{5}{32}(\frac34)^{k-2}$ pour $k \ge 2$ ; diagonalisation $A = Q\operatorname{diag}(1, \frac14)Q^{-1}$ avec $Q = \begin{pmatrix} 1 & 2 \\ 1 & -1 \end{pmatrix}$ ; $A^n \to \begin{pmatrix} 1/3 & 2/3 \\ 1/3 & 2/3 \end{pmatrix}$ et $\mu_n \to (\frac13, \frac23)$.
- **Partie II** : pour $A$ stochastique, $1 \in \operatorname{Sp}(A)$ (vecteur $(1,\dots,1)^T$) ; $\|Ax\|_\infty \le \|x\|_\infty$ donc $\operatorname{Sp}(A) \subset \overline{D}(0,1)$ ; localisation $|\lambda - a_{ii}| \le 1 - a_{ii}$ ; si $A > 0$, $\widetilde{B}$ inversible et $\dim\ker(A - I_p) = 1$ : 1 est valeur propre simple.
- **Partie III** : contre-exemple $B = \begin{pmatrix} 0 & 1 \\ 1 & 0 \end{pmatrix}$ (stochastique non strictement positive, $B^n$ ne converge pas) ; $N$ nilpotente $\Rightarrow N^p = 0$ (Cayley-Hamilton) ; $\binom{n}{k}\lambda^{n-k} \to 0$ si $|\lambda| < 1$ (croissance comparée) ; d'où $(\lambda I + N)^n \to 0$ et $A^n$ converge pour $A$ stochastique strictement positive.
- **Partie IV** : l'ensemble des vecteurs stochastiques est un fermé de $\mathbb{R}^p$ ; $\mu_n \to \mu_\infty$ avec $\mu_\infty = \mu_\infty A$ ; $\mu$ invariante $\iff {}^t\mu \in \ker({}^tA - I_p)$, qui est de dimension 1 : **unique** probabilité invariante, indépendante de $\mu_0$.
- **Partie V** : Python — `difference` (listes en compréhension), `norme` (parcours sans `max`), `itere` (produit ligne × matrice), `probaInvariante` (boucle `while` sur $\|\mu_{k+1} - \mu_k\|_\infty \le \varepsilon$), vérifiée sur l'exemple de l'énoncé.
- **Méthodes à retenir** : norme infinie + inégalité triangulaire pour borner le spectre ; inégalité de localisation $|\lambda - a_{ii}| \le 1 - a_{ii}$ ; Cayley-Hamilton pour les nilpotentes ; croissance comparée polynôme × géométrique ; continuité en dimension finie pour passer à la limite dans les produits ; $\operatorname{rg}({}^tM) = \operatorname{rg}(M)$ et théorème du rang.
