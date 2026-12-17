# Mines-Ponts PC — Maths 2 2015 · Corrigé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | mistral-large-4 | high · vitesse non renseignée | non renseignée | — |

## Présentation du sujet

Seconde épreuve de mathématiques du concours Mines-Ponts 2015, filière PC (durée 3 h, ordinateur et calculatrice interdits). Le problème, intitulé « Suites de Lucas », se donne un paramètre $\lambda \in \mathcal{C} = \{\lambda \in \mathbb{R} : \lambda^2+\lambda-1 \neq 0\}$ (on note $\widetilde{\lambda} = \lambda^2+\lambda-1$) et définit deux suites généralisées, de Fibonacci $F_n(\lambda)$ et de Lucas $L_n(\lambda)$, par la récurrence linéaire d'ordre 2 $u_{n+1} = (1+2\lambda)u_n + (1-\lambda-\lambda^2)u_{n-1}$. Il introduit une matrice $J \in M_2(\mathbb{R})$, non multiple de $I$, telle que $J^2 = \frac{5}{4}I$, puis $R(\lambda) = J + \left(\lambda+\frac{1}{2}\right)I$, et admet la « formule de Moivre » $R(\lambda)^n = F_n(\lambda)J + \frac{L_n(\lambda)}{2}I$. L'objectif est de déduire des propriétés des matrices $R(\lambda)$ des identités sur les suites.

Quatre parties, 17 questions :

- **Partie I — Préliminaires (Q1–Q3)** : premiers termes, infinité de matrices $J$, indépendance de $I$ et $J$ ;
- **Partie II — Formule de Moivre généralisée (Q4–Q8)** : division euclidienne, équation vérifiée par $R(\lambda)$, inverse de $R(\lambda)$, formules croisées, extension aux entiers négatifs ;
- **Partie III — Quelques identités remarquables (Q9–Q16)** : identités matricielles, somme télescopique, déterminant de Cassini généralisé, spécialisation $\lambda = 0$ et formules de duplication ;
- **Partie IV — Une touche de probabilités (Q17)** : loi de probabilité construite sur les nombres de Lucas.

Notions mobilisées : matrices 2×2 et polynômes de matrices, division euclidienne, sommes géométriques, suites récurrentes linéaires, déterminants, indépendance linéaire, probabilités.

**Limite de la source** : le fichier sujet est une extraction OCR fortement dégradée (symboles déplacés ou remplacés). Toutes les formules ont été reconstituées à partir du texte, puis vérifiées par cohérence interne et contre-calculs (voir la revue). Le sujet ne comporte aucune figure.

## Partie I — Préliminaires

### Q1
#### Solution
D'après (1) avec $n = 1$, $F_0(\lambda) = 0$ et $F_1(\lambda) = 1$ :

$$F_2(\lambda) = (1+2\lambda)F_1(\lambda) + (1-\lambda-\lambda^2)F_0(\lambda)$$

$$\boxed{F_2(\lambda) = 1+2\lambda}$$

D'après (2) avec $n = 1$, $L_0(\lambda) = 2$ et $L_1(\lambda) = 1+2\lambda$ :

$$L_2(\lambda) = (1+2\lambda)L_1(\lambda) + (1-\lambda-\lambda^2)L_0(\lambda)$$

$$\boxed{L_2(\lambda) = 3+2\lambda+2\lambda^2}$$

### Q2
#### Solution
Soit $J = \begin{pmatrix} a & b \\ c & -a \end{pmatrix}$ une matrice de trace nulle. Le calcul direct donne :

$$J^2 = (a^2+bc)I$$

La condition $J^2 = \frac{5}{4}I$ équivaut donc à $a^2+bc = \frac{5}{4}$, et $J$ n'est un multiple de $I$ que si $b = c = 0$. Par exemple, pour tout $t \in \mathbb{R}^*$ :

$$J_t = \begin{pmatrix} 0 & \frac{5t}{4} \\ \frac{1}{t} & 0 \end{pmatrix}$$

vérifie $J_t^2 = \frac{5}{4}I$ et n'est pas un multiple de $I$ (coefficients hors diagonale non nuls). La famille $(J_t)_{t \in \mathbb{R}^*}$ est infinie : **il existe une infinité de matrices $J$ convenables**.

### Q3
#### Solution
Soient $\alpha, \beta \in \mathbb{R}$ tels que $\alpha I + \beta J = 0$. Si $\beta \neq 0$, alors $J = -\frac{\alpha}{\beta}I$ serait un multiple de $I$, ce qui contredit la condition c). Donc $\beta = 0$, puis $\alpha I = 0$ donne $\alpha = 0$.

**Les matrices $I$ et $J$ sont linéairement indépendantes dans $M_2(\mathbb{R})$** ; elles forment une base du plan vectoriel qu'elles engendrent.

## Partie II — Formule de Moivre généralisée

### Q4
#### Solution
On développe :

$$\left(X+\lambda+\tfrac{1}{2}\right)^2 = X^2 + (1+2\lambda)X + \left(\lambda+\tfrac{1}{2}\right)^2$$

La division euclidienne par $X^2-\frac{5}{4}$ a pour quotient $Q = 1$ et pour reste $T(X) = (1+2\lambda)X + \left(\lambda+\tfrac{1}{2}\right)^2 + \frac{5}{4}$ :

$$\boxed{Q(X) = 1}$$

$$\boxed{T(X) = (1+2\lambda)X + \lambda^2+\lambda+\frac{3}{2}}$$

### Q5
#### Solution
En substituant $X = J$ dans l'identité de Q4 et comme $J^2 = \frac{5}{4}I$ :

$$R(\lambda)^2 = \left(J+\left(\lambda+\tfrac{1}{2}\right)I\right)^2$$

$$R(\lambda)^2 = \left(J^2-\tfrac{5}{4}I\right)Q(J) + T(J)$$

$$R(\lambda)^2 = T(J)$$

$$R(\lambda)^2 = (1+2\lambda)J + \left(\lambda^2+\lambda+\tfrac{3}{2}\right)I$$

Par ailleurs :

$$(1+2\lambda)R(\lambda) + (1-\lambda-\lambda^2)I = (1+2\lambda)J + \left[\left(1+2\lambda\right)\left(\lambda+\tfrac{1}{2}\right) + 1-\lambda-\lambda^2\right]I$$

et le crochet vaut $\lambda^2+\lambda+\frac{3}{2}$. On conclut :

$$\boxed{R(\lambda)^2 = (1+2\lambda)R(\lambda) + (1-\lambda-\lambda^2)I} \qquad (8)$$

### Q6
#### Solution
D'après (8), en factorisant par $R(\lambda)$ :

$$R(\lambda)\left(R(\lambda)-(1+2\lambda)I\right) = -\widetilde{\lambda}I$$

Comme $\lambda \in \mathcal{C}$, on a $\widetilde{\lambda} \neq 0$ : $R(\lambda)$ est inversible et

$$R(\lambda)^{-1} = -\frac{1}{\widetilde{\lambda}}\left(R(\lambda)-(1+2\lambda)I\right)$$

Or $R(\lambda)-(1+2\lambda)I = J-\left(\lambda+\frac{1}{2}\right)I$, d'où :

$$\boxed{R(\lambda)^{-1} = -\frac{1}{\widetilde{\lambda}}J + \frac{1+2\lambda}{2\widetilde{\lambda}}I} \qquad (9)$$

### Q7
#### Solution
Pour $n \geq 1$, écrivons $R(\lambda)^{n+1} = R(\lambda)^n R(\lambda)$ avec la formule de Moivre (7) et $J^2 = \frac{5}{4}I$ :

$$R(\lambda)^{n+1} = \left(F_n(\lambda)J + \frac{L_n(\lambda)}{2}I\right)\left(J+\left(\lambda+\tfrac{1}{2}\right)I\right)$$

$$R(\lambda)^{n+1} = \frac{5}{4}F_n(\lambda)I + \frac{(1+2\lambda)F_n(\lambda)+L_n(\lambda)}{2}J + \frac{(1+2\lambda)L_n(\lambda)}{4}I$$

Par unicité de l'écriture dans la base $(J, I)$ (Q3) et la formule de Moivre au rang $n+1$ :

$$F_{n+1}(\lambda) = \frac{(1+2\lambda)F_n(\lambda)+L_n(\lambda)}{2}$$

$$\frac{L_{n+1}(\lambda)}{2} = \frac{5F_n(\lambda)+(1+2\lambda)L_n(\lambda)}{4}$$

Avec $F_1(\lambda) = 1$ et $L_1(\lambda) = 1+2\lambda$, on obtient exactement :

$$\boxed{2F_{n+1}(\lambda) = L_n(\lambda)F_1(\lambda) + L_1(\lambda)F_n(\lambda)} \qquad (10)$$

$$\boxed{2L_{n+1}(\lambda) = 5F_n(\lambda)F_1(\lambda) + L_n(\lambda)L_1(\lambda)}$$

### Q8
#### Solution
Montrons par récurrence sur $m \geq 1$ que $R(\lambda)^{-m} = F_{-m}(\lambda)J + \frac{L_{-m}(\lambda)}{2}I$.

**Initialisation.** D'après Q6 et (3), (4) pour $n=1$ ($F_{-1}(\lambda) = -\frac{1}{\widetilde{\lambda}}$, $L_{-1}(\lambda) = \frac{1+2\lambda}{\widetilde{\lambda}}$) :

$$R(\lambda)^{-1} = F_{-1}(\lambda)J + \frac{L_{-1}(\lambda)}{2}I$$

**Hérédité.** Si la formule vaut au rang $m$ :

$$R(\lambda)^{-(m+1)} = \left(F_{-m}(\lambda)J + \frac{L_{-m}(\lambda)}{2}I\right)\left(F_{-1}(\lambda)J + \frac{L_{-1}(\lambda)}{2}I\right)$$

$$R(\lambda)^{-(m+1)} = \frac{5}{4}F_{-m}(\lambda)F_{-1}(\lambda)I + \frac{F_{-m}(\lambda)L_{-1}(\lambda)+L_{-m}(\lambda)F_{-1}(\lambda)}{2}J + \frac{L_{-m}(\lambda)L_{-1}(\lambda)}{4}I$$

Le coefficient de $J$ vaut, avec (3) et (4) :

$$\frac{1}{2\widetilde{\lambda}^{m+1}}\left(-(1+2\lambda)F_m(\lambda)-L_m(\lambda)\right)$$

Or (5) et (1) donnent $L_m(\lambda) = F_{m+1}(\lambda)+(1-\lambda-\lambda^2)F_{m-1}(\lambda)$ et $F_{m+1}(\lambda) = (1+2\lambda)F_m(\lambda)+(1-\lambda-\lambda^2)F_{m-1}(\lambda)$, donc $(1+2\lambda)F_m(\lambda)+L_m(\lambda) = 2F_{m+1}(\lambda)$, d'où le coefficient de $J$ vaut $-\frac{F_{m+1}(\lambda)}{\widetilde{\lambda}^{m+1}} = F_{-(m+1)}(\lambda)$.

Le coefficient de $I$ vaut, avec (3) et (4) :

$$\frac{1}{4\widetilde{\lambda}^{m+1}}\left(5F_m(\lambda)+(1+2\lambda)L_m(\lambda)\right)$$

et (6) et (2) donnent $5F_m(\lambda) = L_{m+1}(\lambda)+(1-\lambda-\lambda^2)L_{m-1}(\lambda)$ et $L_{m+1}(\lambda) = (1+2\lambda)L_m(\lambda)+(1-\lambda-\lambda^2)L_{m-1}(\lambda)$, donc $5F_m(\lambda)+(1+2\lambda)L_m(\lambda) = 2L_{m+1}(\lambda)$, d'où le coefficient de $I$ vaut $\frac{L_{m+1}(\lambda)}{2\widetilde{\lambda}^{m+1}} = \frac{L_{-(m+1)}(\lambda)}{2}$.

**Conclusion** : la formule de Moivre est valable pour tout entier relatif :

$$\boxed{R(\lambda)^n = F_n(\lambda)J + \frac{L_n(\lambda)}{2}I \qquad (n \in \mathbb{Z})}$$

## Partie III — Quelques identités remarquables

### Q9
#### Solution
Par calcul direct, avec $J^2 = \frac54 I$ :

$$R(\lambda)^2 = (1+2\lambda)J + \left(\lambda^2+\lambda+\tfrac{3}{2}\right)I$$

Donc :

$$R(\lambda)^2 + (1-\lambda-\lambda^2)I = (1+2\lambda)J + \frac{5}{2}I$$

et d'autre part :

$$2JR(\lambda) = \frac{5}{2}I + (1+2\lambda)J$$

$$\boxed{R(\lambda)^2 + (1-\lambda-\lambda^2)I = 2JR(\lambda)} \qquad (11)$$

### Q10
#### Solution
Soit $W(\lambda) = \widetilde{\lambda}R(\lambda)^{-2}$. En multipliant (11) à droite par $R(\lambda)^{-2}$ :

$$I + (1-\lambda-\lambda^2)R(\lambda)^{-2} = 2JR(\lambda)^{-1}$$

Comme $1-\lambda-\lambda^2 = -\widetilde{\lambda}$ :

$$\boxed{I - W(\lambda) = 2JR(\lambda)^{-1}}$$

La matrice $J$ est inversible, d'inverse $J^{-1} = \frac{4}{5}J$ (car $J^2 = \frac54 I$) ; il en est de même de $R(\lambda)$ (Q6), donc de $I-W(\lambda) = 2JR(\lambda)^{-1}$, et :

$$(I-W(\lambda))^{-1} = \frac{1}{2}R(\lambda)J^{-1}$$

$R(\lambda)$ étant un polynôme en $J$, elle commute avec $J$ :

$$\boxed{(I-W(\lambda))^{-1} = \frac{2}{5}JR(\lambda)}$$

### Q11
#### Solution
Soit $n \geq 0$ et $S_n = \sum_{k=0}^{n}\widetilde{\lambda}^k R(\lambda)^{n-2k}$. Alors :

$$S_n = R(\lambda)^n \sum_{k=0}^{n} W(\lambda)^k$$

Somme géométrique de matrices (licite car $I-W(\lambda)$ est inversible et commute avec $W(\lambda)$) :

$$\sum_{k=0}^{n} W(\lambda)^k = \left(I-W(\lambda)^{n+1}\right)(I-W(\lambda))^{-1}$$

Avec Q10 :

$$S_n = R(\lambda)^n\left(I-\widetilde{\lambda}^{n+1}R(\lambda)^{-2n-2}\right)\frac{2}{5}JR(\lambda)$$

$$S_n = \frac{2}{5}J\left(R(\lambda)^{n+1}-\widetilde{\lambda}^{n+1}R(\lambda)^{-n-1}\right)$$

D'après Q8, (3) et (4) :

$$\widetilde{\lambda}^{n+1}R(\lambda)^{-n-1} = -F_{n+1}(\lambda)J+\frac{L_{n+1}(\lambda)}{2}I$$

Donc :

$$R(\lambda)^{n+1}-\widetilde{\lambda}^{n+1}R(\lambda)^{-n-1} = 2F_{n+1}(\lambda)J$$

Enfin, comme $J^2 = \frac54 I$ :

$$S_n = \frac{4}{5}F_{n+1}(\lambda)J^2$$

$$\boxed{\sum_{k=0}^{n}\widetilde{\lambda}^k R(\lambda)^{n-2k} = F_{n+1}(\lambda)I \qquad (n \geq 0)}$$

### Q12
#### Solution
En remplaçant chaque $R(\lambda)^{n-2k}$ par la formule de Moivre dans l'identité de Q11 :

$$S_n = \left(\sum_{k=0}^{n}\widetilde{\lambda}^k F_{n-2k}(\lambda)\right)J + \frac{1}{2}\left(\sum_{k=0}^{n}\widetilde{\lambda}^k L_{n-2k}(\lambda)\right)I$$

$$S_n = F_{n+1}(\lambda)I$$

Comme $I$ et $J$ sont libres (Q3), l'identification terme à terme donne :

$$\boxed{\sum_{k=0}^{n}\widetilde{\lambda}^k F_{n-2k}(\lambda) = 0 \qquad (n \geq 0)}$$

$$\boxed{\sum_{k=0}^{n}\widetilde{\lambda}^k L_{n-2k}(\lambda) = 2F_{n+1}(\lambda) \qquad (n \geq 0)}$$

### Q13
#### Solution
$$\delta_k(\lambda) = \det\begin{pmatrix} L_{k-1}(\lambda) & L_k(\lambda) \\ L_k(\lambda) & L_{k+1}(\lambda) \end{pmatrix}$$

$$\delta_k(\lambda) = L_{k-1}(\lambda)L_{k+1}(\lambda)-L_k(\lambda)^2$$

Posons $C_1 = \begin{pmatrix} L_{k-1}(\lambda) \\ L_k(\lambda) \end{pmatrix}$ et $C_2 = \begin{pmatrix} L_k(\lambda) \\ L_{k+1}(\lambda) \end{pmatrix}$. D'après la récurrence (2) :

$$\begin{pmatrix} L_{k+1}(\lambda) \\ L_{k+2}(\lambda) \end{pmatrix} = (1+2\lambda)C_2 + (1-\lambda-\lambda^2)C_1$$

Par linéarité du déterminant par rapport à sa seconde colonne :

$$\delta_{k+1}(\lambda) = (1-\lambda-\lambda^2)\det(C_2, C_1)$$

$$\delta_{k+1}(\lambda) = \widetilde{\lambda}\,\delta_k(\lambda)$$

Premier terme, avec Q1 :

$$\delta_1(\lambda) = L_0(\lambda)L_2(\lambda)-L_1(\lambda)^2$$

$$\boxed{\delta_1(\lambda) = 5}$$

**La suite $(\delta_k(\lambda))_{k \geq 1}$ est géométrique de premier terme $5$ et de raison $\widetilde{\lambda} = \lambda^2+\lambda-1$** :

$$\boxed{\delta_k(\lambda) = 5\widetilde{\lambda}^{k-1} \qquad (k \geq 1)}$$

### Q14
#### Solution
Par définition de $P$ :

$$L_k(\lambda)^2 P\left(\frac{L_{k-1}(\lambda)}{L_k(\lambda)}\right) = (1-\lambda-\lambda^2)L_{k-1}(\lambda)^2 + (1+2\lambda)L_{k-1}(\lambda)L_k(\lambda) - L_k(\lambda)^2$$

D'après (2), $L_{k+1}(\lambda) = (1+2\lambda)L_k(\lambda)+(1-\lambda-\lambda^2)L_{k-1}(\lambda)$, donc :

$$L_k(\lambda)^2 P\left(\frac{L_{k-1}(\lambda)}{L_k(\lambda)}\right) = L_{k-1}(\lambda)L_{k+1}(\lambda)-L_k(\lambda)^2$$

$$\boxed{L_k(\lambda)^2 P\left(\frac{L_{k-1}(\lambda)}{L_k(\lambda)}\right) = 5\widetilde{\lambda}^{k-1} \qquad (k \geq 1)}$$

### Q15
#### Solution
On pose désormais $F_n = F_n(0)$ et $L_n = L_n(0)$ (suites ordinaires). Par la formule de Moivre à $\lambda = 0$, $R(0)^k = F_kJ+\frac{L_k}{2}I$, donc :

$$\frac{2}{L_k}JR(0)^k = \frac{2}{L_k}\left(F_kJ^2+\frac{L_k}{2}J\right)$$

$$\frac{2}{L_k}JR(0)^k = J+\frac{5F_k}{2L_k}I$$

D'autre part :

$$R\left(\frac{L_{k-1}}{L_k}\right) = J+\left(\frac{L_{k-1}}{L_k}+\frac{1}{2}\right)I$$

Il suffit donc de prouver que $2L_{k-1}+L_k = 5F_k$. Or, avec l'identité admise $L_n = F_{n+1}+F_{n-1}$ à $\lambda = 0$ et la récurrence de Fibonacci :

$$2L_{k-1}+L_k = 2(F_k+F_{k-2}) + F_{k+1}+F_{k-1}$$

$$2L_{k-1}+L_k = 5F_k$$

ce qui établit :

$$\boxed{R\left(\frac{L_{k-1}}{L_k}\right) = \frac{2}{L_k}JR(0)^k} \qquad (12)$$

### Q16
#### Solution
Soit $\mu_k = \frac{L_{k-1}}{L_k}$ (on a bien $\mu_k \in \mathcal{C}$ car $\widetilde{\mu_k} = \frac{5(-1)^{k-1}}{L_k^2} \neq 0$, d'après Q14 à $\lambda = 0$). D'après (12), pour tout $n \in \mathbb{Z}$ (toutes les matrices en jeu sont inversibles) :

$$R(\mu_k)^{2n} = \left(\frac{2}{L_k}\right)^{2n}J^{2n}R(0)^{2nk}$$

$$R(\mu_k)^{2n} = \frac{5^n}{L_k^{2n}}R(0)^{2nk}$$

En appliquant la formule de Moivre (Q8, valable pour tout entier) à $\lambda = \mu_k$ et à $\lambda = 0$, puis en identifiant sur la base $(J, I)$ (Q3) :

$$\boxed{F_{2n}\left(\frac{L_{k-1}}{L_k}\right) = \frac{5^n}{L_k^{2n}}F_{2nk}} \qquad (13)$$

$$\boxed{L_{2n}\left(\frac{L_{k-1}}{L_k}\right) = \frac{5^n}{L_k^{2n}}L_{2nk}}$$

Le cas des indices impairs, admis dans l'énoncé (14), s'obtient par le même calcul avec $J^{2n+1} = \left(\frac54\right)^n J$ :

$$F_{2n+1}\left(\frac{L_{k-1}}{L_k}\right) = \frac{5^n}{L_k^{2n+1}}L_{k(2n+1)}$$

$$L_{2n+1}\left(\frac{L_{k-1}}{L_k}\right) = \frac{5^{n+1}}{L_k^{2n+1}}F_{k(2n+1)}$$

## Partie IV — Une touche de probabilités

### Q17
#### Solution
Soit $i$ un entier impair et $n \geq 0$. Pour $k \in \{0,1,\dots,2n\}$ :

$$p_k = \frac{L_i\,L_{2i(n-k)}}{2L_{i(2n+1)}}$$

**Positivité.** À $\lambda = 0$, $\widetilde{0} = -1$ et (4) donne $L_{-m} = (-1)^mL_m$ ; comme $2i(n-k)$ est pair, $L_{2i(n-k)} = L_{|2i(n-k)|} \geq 2 > 0$ pour tout $k$, et $L_{i(2n+1)} > 0$. Donc $p_k > 0$.

**Somme égale à 1.** Appliquons Q12 à $\lambda = \mu_i = \frac{L_{i-1}}{L_i}$ et au rang $2n$ :

$$\sum_{k=0}^{2n}\widetilde{\mu_i}^{\,k}L_{2n-2k}(\mu_i) = 2F_{2n+1}(\mu_i)$$

D'après Q14 à $\lambda = 0$ : $L_i^2P\left(\frac{L_{i-1}}{L_i}\right) = 5(-1)^{i-1} = 5$ puisque $i$ est impair, et $P(X) = X^2+X-1$ à $\lambda = 0$, donc $\widetilde{\mu_i} = \frac{5}{L_i^2}$.

D'après (13), valable pour tout entier (Q16) : $L_{2(n-k)}(\mu_i) = \frac{5^{n-k}}{L_i^{2(n-k)}}L_{2i(n-k)}$, donc :

$$\widetilde{\mu_i}^{\,k}L_{2n-2k}(\mu_i) = \frac{5^nL_{2i(n-k)}}{L_i^{2n}}$$

et d'après (14) : $F_{2n+1}(\mu_i) = \frac{5^n}{L_i^{2n+1}}L_{i(2n+1)}$. L'égalité de Q12 se réécrit alors :

$$\frac{5^n}{L_i^{2n}}\sum_{k=0}^{2n}L_{2i(n-k)} = \frac{2\cdot 5^n}{L_i^{2n+1}}L_{i(2n+1)}$$

$$\sum_{k=0}^{2n}L_{2i(n-k)} = \frac{2L_{i(2n+1)}}{L_i}$$

Ainsi :

$$\sum_{k=0}^{2n}p_k = 1$$

$$\boxed{\text{La suite }(p_k,\ k\in\{0,1,\dots,2n\})\text{ définit bien une probabilité sur }\{0,1,\dots,2n\}}$$

## Bilan

- **Idée directrice** : la récurrence linéaire d'ordre 2 des suites $F_n(\lambda)$, $L_n(\lambda)$ se linéarise en dimension 2. La matrice $R(\lambda) = J+\left(\lambda+\frac12\right)I$, avec $J^2 = \frac54 I$, joue le rôle d'une matrice compagnon, et la formule de Moivre $R(\lambda)^n = F_n(\lambda)J+\frac{L_n(\lambda)}{2}I$ convertit les puissances matricielles en suites (Q7, Q8, Q11, Q16).
- **Division euclidienne en une matrice** : substituer $X = J$ dans Q4 fournit l'équation (8) satisfaite par $R(\lambda)$ (Q5), d'où l'inverse (9) (Q6) — la matrice $R(\lambda)$ est inversible exactement parce que $\widetilde{\lambda} \neq 0$.
- **Somme géométrique de matrices** : avec $W(\lambda) = \widetilde{\lambda}R(\lambda)^{-2}$, l'identité $I-W = 2JR^{-1}$ (Q10) télescope la somme $\sum_{k=0}^{n}\widetilde{\lambda}^k R^{n-2k}$ en $F_{n+1}(\lambda)I$ (Q11), ce qui livre les deux identités scalaires de Q12 par liberté de $I$ et $J$ (Q3).
- **Déterminant et linéarité par colonnes** : identité de Cassini généralisée $\delta_k(\lambda) = 5\widetilde{\lambda}^{k-1}$ (Q13–Q14), qui sert à la fois à $\lambda$ quelconque et, à $\lambda = 0$, au calcul de $\widetilde{\mu_k}$ (Q17).
- **Spécialisation $\lambda = L_{k-1}/L_k$** : elle fait de $R(\mu_k)$ une puissance de $R(0)$ (Q15), d'où les formules de duplication (13)–(14) ; appliquée à Q12, elle normalise la loi $(p_k)$ (Q17).
- **Pré-requis à revoir** : matrices 2×2 et polynômes de matrices, division euclidienne, sommes géométriques, suites récurrentes linéaires d'ordre 2, déterminants et multilinéarité, indépendance linéaire, définition d'une probabilité.
- **Limites** : sujet lu dans une extraction OCR dégradée ; formules reconstituées et vérifiées par le calcul (détails dans la revue).
