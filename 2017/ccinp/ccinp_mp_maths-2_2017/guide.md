# CCINP MP — Maths 2 2017 · Corrigé guidé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | mistral-large-4 | high · vitesse non renseignée | non renseignée | — |

## Présentation du sujet

Épreuve spécifique de Mathématiques 2 du concours CCINP, filière MP, session 2017 (jeudi 4 mai, 8 h – 12 h, 4 h, **calculatrices autorisées**). Le sujet comporte **un seul problème, en cinq parties et 33 questions**, consacré aux **matrices stochastiques** et aux **chaînes de Markov** — un classique de MP : spectre, itérées, probabilité invariante, plus une partie informatique en Python.

**Découpage et notions mobilisées** :

- **Partie I (Q1–Q7)**, indépendante : exemple à deux états de chaîne de Markov homogène, matrice de transition $A = \begin{pmatrix} 1/2 & 1/2 \\ 1/4 & 3/4 \end{pmatrix}$. Probabilités totales, relation $\mu_{n+1} = \mu_n A$, temps de premier accès, diagonalisation, continuité en dimension finie, convergence de $(A^n)$ et $(\mu_n)$ ;
- **Partie II (Q8–Q15)** : spectre d'une matrice stochastique. Norme infinie, inégalité triangulaire, valeurs propres de module $\le 1$, localisation par disques (Q12–Q13), simplicité de la valeur propre 1 si $A > 0$ (Q14–Q15, par blocs) ;
- **Partie III (Q16–Q21)** : convergence de $(A^n)$ si $A$ stochastique strictement positive. Contre-exemple de la symétrie, nilpotence ($N^p = 0$ par Cayley-Hamilton), croissance comparée, blocs de Jordan ;
- **Partie IV (Q22–Q28)**, qui réutilise II et III : probabilité invariante — fermé de $\mathbb{R}^p$, passage à la limite, rang de la transposée, unicité ;
- **Partie V (Q29–Q33)**, informatique en Python, traitable indépendamment : listes, `len`, produit ligne × matrice, boucle `while`, calcul itératif de la probabilité invariante.

**Difficulté et gestion du temps** : 4 h pour un seul problème de 33 questions, très liées à l'intérieur de chaque partie — il faut enchaîner sans bloquer. Les questions rapides et sûres : Q1–Q3, Q6, Q8–Q11, Q16, Q18, Q24, Q26, Q29–Q32. Les questions plus techniques : Q12, Q14–Q15 (blocs), Q19–Q21 (croissance comparée et blocs), Q28 (unicité), Q33 (code à vérifier sur l'exemple de l'énoncé). **Questions à ne pas manquer** : Q9–Q10 (inégalité fondamentale), Q17 (contre-exemple), Q22 (fermé), Q27–Q28 (unicité).

**Limite de la source** : en Q13, la « représentation » des disques est donnée en texte et en tableau (centres et rayons) ; en Q3, le calcul demandé « à l'aide de la calculatrice » est mené en valeur exacte, puis arrondi au centième.

## Partie I — Un exemple de chaîne de Markov

Cette partie met en place le vocabulaire des chaînes de Markov homogènes et fait converger, sur un exemple explicite à deux états, la suite des lois $(\mu_n)$ et celle des puissances $(A^n)$. **Rappel de cours** : si $(X_n)_{n \in \mathbb{N}}$ est une chaîne de Markov homogène à valeurs dans $\{1, \dots, p\}$ de matrice de transition $A$ (stochastique, $a_{ij} = P(X_{n+1} = j \mid X_n = i)$), alors la loi de $X_{n+1}$ se déduit de celle de $X_n$ par $\mu_{n+1} = \mu_n A$ (formule des probabilités totales). Autres rappels utiles : toute application linéaire en dimension finie est continue ; une matrice à $p$ valeurs propres distinctes est diagonalisable ; $q^n \to 0$ si $|q| < 1$.

### Q1
> [!INDICATION]
> Quelles sont les probabilités de transition depuis chacun des deux états ? Attention : « passer à l'état 2 avec probabilité 1/2 » depuis l'état 1 signifie rester à l'état 1 avec probabilité 1/2.

> [!INDICATION]
> Appliquer la formule des probabilités totales avec le système complet d'événements formé par les deux valeurs possibles de $X_0$.

#### Solution
Depuis l'état 1, la particule passe à l'état 2 avec probabilité $\frac12$, donc reste à l'état 1 avec probabilité $1 - \frac12 = \frac12$. Depuis l'état 2, elle passe à l'état 1 avec probabilité $\frac14$. Par la formule des probabilités totales appliquée au système complet d'événements $\{X_0 = 1\}, \{X_0 = 2\}$ :
$$P(X_1 = 1) = P(X_1 = 1 \mid X_0 = 1)\,P(X_0 = 1) + P(X_1 = 1 \mid X_0 = 2)\,P(X_0 = 2)$$
$$P(X_1 = 1) = \frac12 \times \frac12 + \frac14 \times \frac12 = \frac38$$
$$
\boxed{P(X_1 = 2) = 1 - P(X_1 = 1) = \frac58}
$$
La loi de $X_1$ est $\left(\frac38, \frac58\right)$.

> [!PIEGE]
> Ne pas confondre « passer à l'état 2 avec probabilité 1/2 » et « rester à l'état 1 avec probabilité 1/2 » : la probabilité de rester est le complémentaire.

### Q2
> [!INDICATION]
> Exprimer $P(X_{n+1} = j)$ par la formule des probabilités totales conditionnée par la valeur de $X_n$ (propriété de Markov).

> [!INDICATION]
> Identifier $a_{ij}$ à la probabilité de transition $P(X_{n+1} = j \mid X_n = i)$ ; reconnaître le produit d'un vecteur ligne par une matrice.

#### Solution
Soit $n \in \mathbb{N}$. En conditionnant par la valeur de $X_n$, pour tout $j \in \{1,2\}$ :
$$\mu_{n+1}(j) = P(X_{n+1} = j) = \sum_{i=1}^{2} P(X_n = i)\,P(X_{n+1} = j \mid X_n = i)$$
Les probabilités de transition sont $a_{11} = \frac12$, $a_{12} = \frac12$, $a_{21} = \frac14$, $a_{22} = \frac34$, donc
$$\mu_{n+1}(j) = \sum_{i=1}^{2} \mu_n(i)\,a_{ij} = (\mu_n A)_j$$
avec
$$A = \begin{pmatrix} \frac12 & \frac12 \\ \frac14 & \frac34 \end{pmatrix}$$
ce qui établit, pour tout $n \in \mathbb{N}$ :
$$\boxed{\mu_{n+1} = \mu_n A}$$

> [!METHODE]
> Pour une chaîne de Markov homogène, la loi évolue par multiplication à droite par la matrice de transition : $\mu_{n+1} = \mu_n A$, donc $\mu_n = \mu_0 A^n$. C'est le réflexe de toute la partie I.

### Q3
> [!INDICATION]
> Itérer cinq fois la relation de Q2 (calculatrice), ou utiliser la forme close de $A^n$ obtenue en Q5.

> [!INDICATION]
> Vérifier que le résultat est bien un vecteur stochastique, puis arrondir chaque coordonnée au centième.

#### Solution
En itérant la relation de Q2 (à la calculatrice, ou au moyen de la forme close de $A^n$ établie en Q5), on obtient $\mu_5 = \mu_0 A^5$ avec $\mu_0 = \left(\frac12, \frac12\right)$ :
$$\mu_5(1) = \frac13 + \frac16\left(\frac14\right)^5 = \frac13 + \frac{1}{6144} = \frac{683}{2048}$$
$$\mu_5(2) = 1 - \frac{683}{2048} = \frac{1365}{2048}$$
Valeurs approchées : $\mu_5(1) \approx 0{,}3335$ et $\mu_5(2) \approx 0{,}6665$. Arrondies au centième :
$$\boxed{\mu_5 \approx (0{,}33,\ 0{,}67)}$$

### Q4
> [!INDICATION]
> $T = k$ s'exprime comme un événement portant sur $X_1, \dots, X_k$ : lequel ?

> [!INDICATION]
> Pour $k \ge 2$, utiliser la propriété de Markov : les transitions se factorisent (une transition $2 \to 1$ précédée de transitions $2 \to 2$).

#### Solution
L'événement $\{T = 1\}$ est $\{X_1 = 1\}$, donc d'après Q1 :
$$\boxed{P(T = 1) = P(X_1 = 1) = \frac38}$$
Pour $k \ge 2$, $\{T = k\} = \{X_1 = 2,\ X_2 = 2,\ \dots,\ X_{k-1} = 2,\ X_k = 1\}$. Par la propriété de Markov :
$$P(T = k) = P(X_1 = 2)\left(\frac34\right)^{k-2}\frac14$$
$$
\boxed{P(T = k) = \frac{5}{32}\left(\frac34\right)^{k-2}}
$$
(pour tout $k \ge 2$).
On vérifie que $\sum_{k \ge 1} P(T = k) = \frac38 + \frac{5/32}{1 - 3/4} = 1$ : $T$ est presque sûrement fini (somme d'une série géométrique).

> [!PIEGE]
> L'erreur classique est d'oublier la condition $X_1 = 2$ (et les $X_j = 2$ intermédiaires) dans $\{T = k\}$, ou d'oublier que la première transition est $X_0 \to X_1$ et non $X_1 \to X_1$. Ici $P(X_1 = 2) = \frac58$ vient de Q1.

### Q5
> [!INDICATION]
> Calculer le polynôme caractéristique de $A$ ; combien de valeurs propres distinctes ?

> [!INDICATION]
> Pour chaque valeur propre, déterminer un vecteur propre, puis assembler les colonnes dans une matrice $Q$ à coefficients entiers et de déterminant non nul.

#### Solution
Le polynôme caractéristique de $A$ est
$$\chi_A(X) = \left(\frac12 - X\right)\left(\frac34 - X\right) - \frac12 \times \frac14 = X^2 - \frac54 X + \frac14 = (X - 1)\left(X - \frac14\right)$$
Les valeurs propres $1$ et $\frac14$ sont distinctes, donc $A$ est diagonalisable. Un vecteur propre pour $1$ est $u_1 = (1, 1)^T$ ; un vecteur propre pour $\frac14$ est $u_2 = (2, -1)^T$ (on vérifie $A u_2 = \frac14 u_2$). En posant
$$Q = \begin{pmatrix} 1 & 2 \\ 1 & -1 \end{pmatrix}$$
($\det Q = -3 \ne 0$, coefficients entiers), on a bien
$$\boxed{A = Q \begin{pmatrix} 1 & 0 \\ 0 & \frac14 \end{pmatrix} Q^{-1}}$$

> [!METHODE]
> Deux valeurs propres distinctes en dimension 2 = diagonalisable. Pour la matrice de passage, chercher des vecteurs propres « simples » (petits coefficients entiers) : ici $(1,1)^T$ et $(2,-1)^T$.

### Q6
> [!INDICATION]
> Quelle est la nature des applications $M \mapsto QMQ^{-1}$ et $M \mapsto \mu_0 M$ sur $M_2(\mathbb{R})$ ?

> [!INDICATION]
> En dimension finie, que dire de la continuité d'une application linéaire ?

#### Solution
Les applications $M \mapsto Q M Q^{-1}$ et $M \mapsto \mu_0 M$ sont **linéaires** sur $M_2(\mathbb{R})$, espace vectoriel de dimension finie. Toute application linéaire d'un espace vectoriel normé de dimension finie dans un espace vectoriel normé est continue (bornée pour une norme quelconque, les normes étant équivalentes en dimension finie) :
$$\boxed{M \mapsto QMQ^{-1} \text{ et } M \mapsto \mu_0 M \text{ sont continues}}$$

> [!METHODE]
> Retenir : en dimension finie, « linéaire = continue ». C'est ce qui permet de passer à la limite dans les produits en Q7 et en Q23.

### Q7
> [!INDICATION]
> Exprimer $A^n$ à l'aide de $Q$ ; que devient $\left(\frac14\right)^n$ quand $n \to +\infty$ ?

> [!INDICATION]
> Conclure par continuité de $M \mapsto QMQ^{-1}$, puis de $M \mapsto \mu_0 M$ pour la suite $(\mu_n)$.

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
Le vecteur limite $(\frac13, \frac23)$ est la **probabilité invariante** de cet exemple (on le retrouvera en partie IV).

> [!METHODE]
> Limite de puissances : diagonaliser, faire tendre les $|\lambda|^n$ vers 0 (si $|\lambda| < 1$) ou 1 (si $\lambda = 1$), réassembler. La continuité de $M \mapsto PMQ^{-1}$ justifie le passage à la limite.

#### Compléments de cours — Partie I

**Chaîne de Markov homogène.** Si $a_{ij} = P(X_{n+1} = j \mid X_n = i)$, la matrice $A = (a_{ij})$ est stochastique (lignes de somme 1) et $\mu_{n+1} = \mu_n A$, d'où $\mu_n = \mu_0 A^n$ (Q2). La probabilité d'un chemin se factorise par la propriété de Markov (Q4). **Diagonalisation et limites.** Si $A = Q D Q^{-1}$, alors $A^n = Q D^n Q^{-1}$ ; les blocs diagonaux $\lambda^n$ tendent vers 0 si $|\lambda| < 1$. Toute application linéaire en dimension finie est continue, ce qui permet de passer à la limite dans $A^n$ puis dans $\mu_0 A^n$ (Q6–Q7).

## Partie II — Spectre d'une matrice stochastique

On localise le spectre d'une matrice stochastique quelconque, puis on montre que la stricte positivité rend la valeur propre 1 simple. **Rappel de cours** : norme infinie $\|x\|_\infty = \max_i |x_i|$ sur $\mathbb{K}^p$ et inégalité triangulaire ; si $Ax = \lambda x$ avec $x \ne 0$, alors $|\lambda| \le \|A\|$ pour toute norme subordonnée (ici on le redémontre directement) ; rang, noyau, transposée : $\operatorname{rg}({}^tM) = \operatorname{rg}(M)$ ; théorème du rang $\dim\ker M = p - \operatorname{rg} M$.

### Q8
> [!INDICATION]
> Tester le vecteur colonne dont toutes les coordonnées valent 1 (indiqué dans l'énoncé) ; que vaut la somme des coefficients de chaque ligne de $A$ ?

#### Solution
Soit $u = (1, \dots, 1)^T \in \mathbb{R}^p$. Pour tout $i \in \{1, \dots, p\}$, comme $A$ est stochastique :
$$(Au)_i = \sum_{j=1}^{p} a_{ij} \times 1 = 1$$
donc $Au = u$ avec $u \ne 0$ :
$$\boxed{1 \text{ est valeur propre de } A \text{, de vecteur propre } u = (1,\dots,1)^T}$$

### Q9
> [!INDICATION]
> Majorer $|(Ax)_i|$ par inégalité triangulaire ; utiliser $a_{ij} \ge 0$, $|x_j| \le \|x\|_\infty$ et la somme des $a_{ij}$ sur une ligne.

#### Solution
Soit $x = (x_1, \dots, x_p)^T \in \mathbb{C}^p$. Pour tout $i$, par inégalité triangulaire et positivité des $a_{ij}$ :
$$|(Ax)_i| = \left|\sum_{j=1}^{p} a_{ij} x_j\right| \le \sum_{j=1}^{p} a_{ij} |x_j|$$
Comme $|x_j| \le \|x\|_\infty$ pour tout $j$ et $\sum_{j=1}^{p} a_{ij} = 1$ :
$$|(Ax)_i| \le \sum_{j=1}^{p} a_{ij} \|x\|_\infty = \|x\|_\infty$$
En passant au maximum sur $i$ :
$$\boxed{\|Ax\|_\infty \le \|x\|_\infty}$$

> [!METHODE]
> C'est la « sous-multiplicativité » de la norme infinie matricielle associée : $\|A\|_\infty = \max_i \sum_j a_{ij} = 1$ pour une matrice stochastique. Retenir : $\|Ax\|_\infty \le \|A\|_\infty \|x\|_\infty$.

### Q10
> [!INDICATION]
> Appliquer Q9 au vecteur propre $x$ associé à $\lambda$.

#### Solution
Soit $\lambda \in \mathbb{C}$ une valeur propre de $A$ et $x \ne 0$ un vecteur propre associé : $Ax = \lambda x$. D'après Q9 :
$$|\lambda|\,\|x\|_\infty = \|\lambda x\|_\infty = \|Ax\|_\infty \le \|x\|_\infty$$
Comme $x \ne 0$, on a $\|x\|_\infty > 0$, donc :
$$\boxed{|\lambda| \le 1}$$

### Q11
> [!INDICATION]
> Normaliser un vecteur propre non nul : diviser par sa norme infinie.

#### Solution
Soit $x \ne 0$ tel que $Ax = \lambda x$. En posant $y = \dfrac{x}{\|x\|_\infty}$, on a $Ay = \lambda y$ par linéarité, et
$$\boxed{\|y\|_\infty = 1}$$

### Q12
> [!INDICATION]
> Écrire la $i$-ème ligne de $Ax = \lambda x$ ; isoler le terme diagonal $a_{ii}x_i$.

> [!INDICATION]
> Passer aux modules, utiliser $|x_i| = 1$, $|x_j| \le 1$, et $\sum_{j \ne i} a_{ij} = 1 - a_{ii}$.

#### Solution
Soit $i \in \{1, \dots, p\}$ tel que $|x_i| = 1$. La $i$-ème ligne de $Ax = \lambda x$ s'écrit $\lambda x_i = \sum_{j=1}^{p} a_{ij} x_j$, d'où en isolant le terme $j = i$ :
$$(\lambda - a_{ii})\,x_i = \sum_{j \ne i} a_{ij} x_j$$
En passant aux modules, avec $|x_i| = 1$ et $|x_j| \le 1$ pour tout $j$ :
$$|\lambda - a_{ii}| \le \sum_{j \ne i} a_{ij} |x_j| \le \sum_{j \ne i} a_{ij} = 1 - a_{ii}$$
$$\boxed{|\lambda - a_{ii}| \le 1 - a_{ii}}$$

> [!METHODE]
> C'est l'inégalité de localisation « à la Gershgorin » pour les matrices stochastiques : chaque valeur propre est dans au moins un disque de centre $a_{ii}$ et de rayon $1 - a_{ii}$ (le complémentaire de la diagonale dans la ligne). On la redémontre ici directement.

### Q13
> [!INDICATION]
> Appliquer Q12 pour $i = 1, 2, 3$ : trois disques du plan complexe, de centres $a_{ii}$ et rayons $1 - a_{ii}$.

> [!INDICATION]
> Représenter : où sont les centres (axe réel) ? Quel point commun ont les trois bords ?

#### Solution
D'après Q12, pour chaque $i \in \{1, 2, 3\}$, toute valeur propre $\lambda$ de $A$ appartient au disque fermé de centre $a_{ii}$ et de rayon $1 - a_{ii}$ :

| $i$ | centre $a_{ii}$ | rayon $1 - a_{ii}$ |
|---|---|---|
| 1 | $\frac12$ | $\frac12$ |
| 2 | $\frac16$ | $\frac56$ |
| 3 | $\frac13$ | $\frac23$ |

**Représentation** (plan complexe, axe réel horizontal) : les trois centres sont sur l'axe réel, en $\frac16$, $\frac13$, $\frac12$ ; chaque disque a le point $1$ sur son bord, car $|1 - a_{ii}| = 1 - a_{ii}$. De plus $D\left(\frac12, \frac12\right) \subset D\left(\frac16, \frac56\right)$ et $D\left(\frac13, \frac23\right) \subset D\left(\frac16, \frac56\right)$ (tangence intérieure en $1$), donc la réunion des trois disques est le disque $D\left(\frac16, \frac56\right)$. Conclusion :
$$
\boxed{\operatorname{Sp}(A) \subset D\left(\frac12, \frac12\right) \cup D\left(\frac16, \frac56\right) \cup D\left(\frac13, \frac23\right) = D\left(\frac16, \frac56\right)}
$$

> [!PIEGE]
> « Contenues dans la réunion de trois disques » ne signifie pas « trois zones disjointes » : ici deux disques sont inclus dans le troisième, tangents en 1. Le point 1, valeur propre, est sur le bord de chaque disque.

### Q14
> [!INDICATION]
> Raisonner par l'absurde : que se passe-t-il si $\lambda = 0$ dans l'inégalité admise ?

> [!INDICATION]
> Faire apparaître $a_{i,p}$ et utiliser la stricte positivité de $A$ ($a_{i,p} > 0$).

#### Solution
Soit $\lambda$ une valeur propre de $\widetilde{B}$. Montrons que $\lambda \ne 0$. Si $\lambda = 0$, l'inégalité admise fournit un $i \in \{1, \dots, p-1\}$ tel que
$$|0 - (a_{ii} - 1)| \le 1 - a_{ii} - a_{i,p}$$
c'est-à-dire, comme $a_{ii} \le 1$ :
$$1 - a_{ii} \le 1 - a_{ii} - a_{i,p}$$
donc $a_{i,p} \le 0$. Or $A$ est strictement positive, donc $a_{i,p} > 0$ : contradiction. Ainsi $0$ n'est pas valeur propre de $\widetilde{B}$ :
$$\boxed{\widetilde{B} \text{ est inversible}}$$

> [!METHODE]
> Pour montrer qu'une matrice est inversible, montrer que 0 n'est pas valeur propre. L'inégalité admise, avec $\lambda = 0$, fait précisément intervenir la colonne $p$ (terme $a_{i,p}$) que la stricte positivité rend strictement positive.

### Q15
> [!INDICATION]
> Écrire $B = A - I_p$ par blocs de tailles $p-1$ et 1 ; utiliser que $\widetilde{B}$ est inversible.

> [!INDICATION]
> Montrer que tout vecteur de $\ker B$ est déterminé par sa dernière coordonnée (injection dans $\mathbb{K}$), puis conclure avec Q8.

#### Solution
Posons $B = A - I_p$. Écrivons $B$ par blocs, avec $\widetilde{B}$ en haut à gauche (taille $p-1$) :
$$B = \begin{pmatrix} \widetilde{B} & c \\ \ell & d \end{pmatrix}$$
où $c = (a_{1,p}, \dots, a_{p-1,p})^T \in \mathbb{K}^{p-1}$. Soit $x \in \ker(A - I_p) = \ker B$, écrivons $x = \begin{pmatrix} y \\ x_p \end{pmatrix}$ avec $y \in \mathbb{K}^{p-1}$. Les $p-1$ premières lignes de $Bx = 0$ donnent
$$\widetilde{B}\,y + c\,x_p = 0$$
et comme $\widetilde{B}$ est inversible (Q14) :
$$y = -x_p\, \widetilde{B}^{-1} c$$
Le vecteur $x$ est donc entièrement déterminé par sa dernière coordonnée $x_p$ : l'application $x \mapsto x_p$ restreinte à $\ker B$ est injective, donc $\dim \ker B \le 1$. Par ailleurs $1$ est valeur propre de $A$ (Q8), donc $\dim \ker B \ge 1$. Finalement :
$$\boxed{\dim \ker(A - I_p) = 1}$$

> [!METHODE]
> Technique des blocs : pour étudier $\ker(A - I_p)$, éliminer les $p-1$ premières inconnues grâce à la sous-matrice inversible $\widetilde{B}$ ; il reste une liberté (la dernière coordonnée), d'où la dimension 1. C'est le cœur de la Proposition 1 (1 valeur propre simple si $A > 0$).

#### Compléments de cours — Partie II

**Spectre d'une matrice stochastique.** Toujours $1 \in \operatorname{Sp}(A)$ (Q8), et tout le spectre est dans le disque unité fermé (Q9–Q10). L'inégalité de Q12 localise chaque valeur propre dans au moins un disque de centre $a_{ii}$ et de rayon $1 - a_{ii}$ (Q13 en donne un exemple). Si $A > 0$, la matrice tronquée $\widetilde{B}$ de $B = A - I_p$ est inversible (Q14) et $\dim\ker(A - I_p) = 1$ (Q15) : la valeur propre 1 est simple, les autres sont de module $< 1$ (admis dans l'énoncé) — c'est la Proposition 1. **Rang et transposée** : $\operatorname{rg}({}^tM) = \operatorname{rg}(M)$, théorème du rang.

## Partie III — Itérées d'une matrice stochastique

On démontre la Proposition 2 : si $A$ est stochastique strictement positive, $(A^n)$ converge. **Rappel de cours** : matrice nilpotente (indice de nilpotence $\le p$, par Cayley-Hamilton puisque $\chi_N = X^p$) ; formule du binôme de Newton pour deux matrices qui commutent ; croissance comparée ($n^k \lambda^n \to 0$ si $|\lambda| < 1$) ; réduction par blocs (forme de Jordan) : une matrice dont les valeurs propres sont de module $<1$ « au bloc de Jordan près » a ses puissances qui tendent vers 0.

### Q16
> [!INDICATION]
> La symétrie par rapport à la droite $y = x$ échange les coordonnées de tout vecteur.

#### Solution
La symétrie orthogonale par rapport à la droite d'équation $y = x$ échange les deux coordonnées : $s(x, y) = (y, x)$. Sa matrice dans la base canonique de $\mathbb{R}^2$ est
$$\boxed{B = \begin{pmatrix} 0 & 1 \\ 1 & 0 \end{pmatrix}}$$

### Q17
> [!INDICATION]
> La matrice $B$ de Q16 est-elle stochastique ? Strictement positive ? Que vaut $B^2$ ?

> [!INDICATION]
> Si $B^2 = I_2$, quelles sont les valeurs d'adhérence de $(B^n)$ ?

#### Solution
**Non.** La matrice $B$ de Q16 est stochastique (coefficients positifs ou nuls, somme de chaque ligne égale à 1) mais n'est pas strictement positive (elle comporte des zéros). Or $B^2 = I_2$, donc $B^{2k} = I_2$ et $B^{2k+1} = B$ pour tout $k$ : la suite $(B^n)$ admet deux valeurs d'adhérence distinctes, elle ne converge pas. La stricte positivité est donc essentielle dans la Proposition 2.

> [!PIEGE]
> L'hypothèse « strictement positive » ne sert pas qu'au spectre : sans elle, une valeur propre de module 1 autre que 1 (ici $-1$) peut empêcher la convergence des itérées.

### Q18
> [!INDICATION]
> Quelles sont les valeurs propres d'une matrice nilpotente ? Quel est son polynôme caractéristique ?

> [!INDICATION]
> Conclure avec le théorème de Cayley-Hamilton.

#### Solution
Une matrice nilpotente n'a que des valeurs propres nulles, donc son polynôme caractéristique est $\chi_N(X) = X^p$. Par le théorème de Cayley-Hamilton :
$$\boxed{N^p = 0}$$

> [!METHODE]
> Retenir : nilpotente en dimension $p$ $\Rightarrow N^p = 0$ (l'indice de nilpotence est $\le p$). C'est ce qui tronque le binôme de Newton en Q20.

### Q19
> [!INDICATION]
> Écrire $\binom{n}{k} = \frac{n(n-1)\cdots(n-k+1)}{k!}$ ; chaque facteur est équivalent à $n$, donc $\binom{n}{k} \sim \frac{n^k}{k!}$.

> [!INDICATION]
> En déduire la limite de $\binom{n}{k}\lambda^{n-k}$ en utilisant la croissance comparée ($n^k \lambda^n \to 0$ si $|\lambda| < 1$).

#### Solution
Pour $n \ge k$, $\binom{n}{k} = \dfrac{n(n-1)\cdots(n-k+1)}{k!}$ et chaque facteur $n - j$ est équivalent à $n$ quand $n \to +\infty$, donc
$$\frac{\binom{n}{k}}{n^k} \longrightarrow \frac{1}{k!}$$
c'est-à-dire $\binom{n}{k} \sim \dfrac{n^k}{k!}$. Par croissance comparée, comme $|\lambda| < 1$, on a $n^k \lambda^n \to 0$ lorsque $n \to +\infty$. Par conséquent :
$$\binom{n}{k}\lambda^{n-k} = \frac{\binom{n}{k}}{n^k} \times \frac{n^k \lambda^n}{\lambda^k} \longrightarrow \frac{1}{k!} \times 0 = 0$$
$$\boxed{\lim_{n \to +\infty} \binom{n}{k} \lambda^{n-k} = 0}$$

> [!METHODE]
> Croissance comparée : pour $|\lambda| < 1$, l'exponentielle $n \mapsto \lambda^n$ l'emporte sur tout polynôme, donc $n^k \lambda^n \to 0$. C'est le ressort de toute la convergence des blocs de Jordan.

### Q20
> [!INDICATION]
> $I_p$ et $N$ commutent : appliquer le binôme de Newton ; à partir de quel rang $N^k$ est-elle nulle (Q18) ?

> [!INDICATION]
> Il reste une somme finie de termes, chacun tend vers 0 par Q19.

#### Solution
$I_p$ et $N$ commutent, donc la formule du binôme de Newton s'applique. Comme $N^k = 0$ pour $k \ge p$ (Q18), seuls les termes $k \le p-1$ subsistent :
$$(\lambda I_p + N)^n = \sum_{k=0}^{n} \binom{n}{k} \lambda^{n-k} N^k = \sum_{k=0}^{p-1} \binom{n}{k} \lambda^{n-k} N^k$$
Chaque terme de cette somme finie tend vers 0 d'après Q19, donc
$$\boxed{\lim_{n \to +\infty} (\lambda I_p + N)^n = 0}$$

### Q21
> [!INDICATION]
> Écrire $A = PDP^{-1}$ avec $D$ diagonale par blocs ; exprimer $D^n$ bloc par bloc.

> [!INDICATION]
> Appliquer Q20 à chaque bloc $\lambda_i I_{p_i} + N_i$ (rappel : $|\lambda_i| < 1$ par la Proposition 1), puis conclure par continuité du produit.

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
La suite $(A^n)_{n \in \mathbb{N}}$ converge dans $M_p(\mathbb{C})$ ; la limite est réelle car c'est la limite des matrices réelles $A^n$.

> [!METHODE]
> Schéma général de la Proposition 2 : la valeur propre 1 (simple) fournit le bloc constant 1 ; tous les autres blocs sont de la forme $\lambda I + N$ avec $|\lambda| < 1$, et Q20 montre que leurs puissances tendent vers 0. La limite de $(A^n)$ est donc le projecteur (à gauche et à droite) associé à la valeur propre 1.

#### Compléments de cours — Partie III

**Convergence des itérées.** Si $A$ est stochastique strictement positive, 1 est valeur propre simple et les autres valeurs propres sont de module $< 1$ (Proposition 1). Par réduction par blocs, $A^n = P D^n P^{-1}$ avec $D^n \to \operatorname{diag}(1, 0, \dots, 0)$ : la suite $(A^n)$ converge (Q21). **Contre-exemple** (Q16–Q17) : $B = \begin{pmatrix} 0 & 1 \\ 1 & 0 \end{pmatrix}$ est stochastique, de valeurs propres $\pm 1$, et $B^n$ oscille. **Outils** : Cayley-Hamilton ($N^p = 0$ pour $N$ nilpotente, Q18), binôme de Newton (Q20), croissance comparée $n^k \lambda^n \to 0$ si $|\lambda| < 1$ (Q19).

## Partie IV — Probabilité invariante par une matrice stochastique

On démontre la Proposition 3 : existence et unicité de la probabilité invariante. **Rappel de cours** : une partie de $\mathbb{R}^p$ est fermée si c'est une intersection finie d'images réciproques de fermés par des applications continues ; la limite d'une suite convergente d'éléments d'un fermé appartient au fermé ; $\operatorname{rg}({}^tM) = \operatorname{rg}(M)$ et théorème du rang ; transposition d'un produit : ${}^t(AB) = {}^tB\,{}^tA$.

### Q22
> [!INDICATION]
> Un vecteur stochastique, c'est « coordonnées $\ge 0$ » et « somme $= 1$ » : exprimer cet ensemble comme intersection de parties de $\mathbb{R}^p$ définies par des inégalités/égalités.

> [!INDICATION]
> Chaque contrainte est l'image réciproque d'un fermé par une application continue (coordonnée, somme) : conclure.

#### Solution
Notons $S$ l'ensemble des vecteurs stochastiques de $\mathbb{R}^p$ (l'énoncé écrit $\mathbb{R}^n$ ; il s'agit de $\mathbb{R}^p$, cohérent avec $\mu \in \mathbb{R}^p$). Alors
$$S = \bigcap_{i=1}^{p} \{x \in \mathbb{R}^p : x_i \ge 0\} \cap \left\{x \in \mathbb{R}^p : \sum_{i=1}^{p} x_i = 1\right\}$$
Chaque ensemble $\{x : x_i \ge 0\}$ est fermé, image réciproque du fermé $[0, +\infty[$ par la forme linéaire continue $x \mapsto x_i$ ; l'ensemble $\{x : \sum_i x_i = 1\}$ est fermé, image réciproque du fermé $\{1\}$ par la forme linéaire continue $x \mapsto \sum_i x_i$. $S$ est donc une intersection finie de fermés :
$$\boxed{S \text{ est une partie fermée de } \mathbb{R}^p}$$

> [!METHODE]
> « Fermé » en dimension finie : intersection finie de fermés, image réciproque d'un fermé par une application continue. Ici les formes coordonnées et la somme sont continues (linéaires en dimension finie).

### Q23
> [!INDICATION]
> D'après la Proposition 2, $A^n$ converge vers une matrice $L$ : passer à la limite dans $\mu_n = \mu_0 A^n$ (continuité du produit).

> [!INDICATION]
> Passer aussi à la limite dans la relation de récurrence $\mu_{n+1} = \mu_n A$ pour obtenir une équation fixe sur la limite.

#### Solution
D'après la Proposition 2 (partie III), la suite $(A^n)$ converge vers une matrice $L \in M_p(\mathbb{R})$. Par continuité du produit matriciel :
$$\mu_n = \mu_0 A^n \longrightarrow \mu_0 L =: \mu_\infty$$
De plus, $\mu_{n+1} = \mu_n A$ pour tout $n$ ; en passant à la limite dans cette égalité (continuité de la multiplication à droite par $A$) :
$$\boxed{\mu_\infty = \mu_\infty A}$$

### Q24
> [!INDICATION]
> Positivité des coefficients de $\mu A$ ; puis somme des coefficients de $\mu A$ en échangeant les sommations.

#### Solution
Soit $\mu = (m_1, \dots, m_p)$ un vecteur ligne stochastique. Pour tout $j$, comme $m_i \ge 0$ et $a_{ij} \ge 0$ :
$$(\mu A)_j = \sum_{i=1}^{p} m_i a_{ij} \ge 0$$
De plus, les sommations étant finies, on peut les échanger, et $\sum_{j=1}^{p} a_{ij} = 1$ :
$$\sum_{j=1}^{p} (\mu A)_j = \sum_{i=1}^{p} m_i \sum_{j=1}^{p} a_{ij} = \sum_{i=1}^{p} m_i \times 1 = 1$$
$$\boxed{\mu A \text{ est un vecteur stochastique}}$$

> [!METHODE]
> La stochastique est stable par multiplication à droite par une matrice stochastique : positivité évidente, somme des lignes conservée. C'est ce qui rend la récurrence $\mu_{n+1} = \mu_n A$ bien posée dans le simplexe.

### Q25
> [!INDICATION]
> Par récurrence avec Q24, tous les $\mu_n$ sont stochastiques ; utiliser que l'ensemble des vecteurs stochastiques est fermé (Q22).

#### Solution
$\mu_0$ est stochastique ; si $\mu_n$ est stochastique, alors $\mu_{n+1} = \mu_n A$ l'est encore d'après Q24. Par récurrence, $\mu_n$ est stochastique pour tout $n$. D'après Q22, l'ensemble $S$ des vecteurs stochastiques est fermé, et $\mu_n \to \mu_\infty$ (Q23), donc $\mu_\infty \in S$ : le vecteur $\mu_\infty$ est stochastique. Avec Q23 :
$$\boxed{\mu_\infty \text{ est une probabilité invariante par } A}$$

### Q26
> [!INDICATION]
> Transposer la relation $\mu A = \mu$ ; utiliser ${}^t(AB) = {}^tB\,{}^tA$.

#### Solution
La relation $\mu A = \mu$ équivaut, par transposition, à ${}^t(\mu A) = {}^t\mu$, soit ${}^tA\,{}^t\mu = {}^t\mu$. Donc
$$\boxed{\mu \text{ est une probabilité invariante} \iff {}^t\mu \text{ est vecteur propre de } {}^tA \text{ associé à la valeur propre } 1}$$

### Q27
> [!INDICATION]
> Relier $\ker({}^tA - I_p)$ et $\ker(A - I_p)$ par le rang de la transposée et le théorème du rang.

> [!INDICATION]
> Conclure avec Q15 (qui utilise la stricte positivité de $A$).

#### Solution
On a ${}^tA - I_p = {}^t(A - I_p)$, et $\operatorname{rg}({}^tM) = \operatorname{rg}(M)$ pour toute matrice $M$. Par le théorème du rang :
$$\dim \ker({}^tA - I_p) = p - \operatorname{rg}({}^tA - I_p) = p - \operatorname{rg}(A - I_p) = \dim \ker(A - I_p)$$
Or $A$ est strictement positive, donc d'après Q15, $\dim \ker(A - I_p) = 1$. Ainsi :
$$\boxed{\dim \ker({}^tA - I_p) = 1}$$

> [!METHODE]
> Les dimensions des noyaux de $M$ et ${}^tM$ sont égales (même rang, théorème du rang) : la simplicité de 1 pour $A$ (Q15) vaut aussi pour ${}^tA$. C'est le pont entre « vecteur propre de $A$ » et « probabilité invariante ».

### Q28
> [!INDICATION]
> D'après Q26 et Q27, les transposées des probabilités invariantes forment la droite $\ker({}^tA - I_p)$ ; combien de vecteurs d'une droite peuvent avoir une somme de coordonnées égale à 1 ?

#### Solution
D'après Q26, les probabilités invariantes par $A$ sont exactement les vecteurs $\mu$ tels que ${}^t\mu \in \ker({}^tA - I_p) \setminus \{0\}$. D'après Q27, $\ker({}^tA - I_p)$ est une droite vectorielle. On sait (Q23–Q25) que $\mu_\infty$ est une probabilité invariante, donc ${}^t\mu_\infty$ engendre cette droite : tout vecteur de la droite s'écrit $c\,{}^t\mu_\infty$ avec $c \in \mathbb{R}$. La somme des coordonnées de $c\,{}^t\mu_\infty$ vaut $c \times 1 = c$. Pour que $c\,{}^t\mu_\infty$ corresponde à un vecteur stochastique, il faut que cette somme vaille 1, donc $c = 1$ (et $c = 1$ convient). Il existe donc exactement une probabilité invariante :
$$\boxed{A \text{ admet une unique probabilité invariante par } A, \text{ à savoir } \mu_\infty}$$
Elle ne dépend pas du choix de $\mu_0$ stochastique.

> [!METHODE]
> Unicité d'un point fixe dans une droite : parmi tous les multiples d'un vecteur donné, un seul a pour somme des coordonnées 1. La contrainte « somme = 1 » sélectionne exactement un élément de la droite propre.

#### Compléments de cours — Partie IV

**Probabilité invariante.** C'est un point fixe de l'application $\mu \mapsto \mu A$ restreinte au simplexe des vecteurs stochastiques. Existence : la suite $\mu_n = \mu_0 A^n$ converge (Prop. 2) vers $\mu_\infty$, qui est stochastique (fermé, Q22) et vérifie $\mu_\infty = \mu_\infty A$ (Q23, Q25). Unicité : $\mu$ invariante $\iff {}^t\mu \in \ker({}^tA - I_p)$ (Q26), et ce noyau est de dimension 1 (Q27, via Q15) ; la contrainte de somme 1 sélectionne un unique vecteur (Q28). C'est la Proposition 3.

## Partie V — Informatique : calcul effectif de la probabilité invariante

Partie Python indépendante : on représente un vecteur par une liste de flottants et une matrice par une liste de lignes. **Rappel de cours** : en Python, l'indexation des listes commence à 0 ; `len(L)` renvoie la longueur ; `range(n)` énumère $0, \dots, n-1$ ; `sum` fait la somme d'un itérable ; `abs` renvoie la valeur absolue ; une boucle `while` s'exécute tant que sa condition est vraie (attention à l'indentation) ; le produit du vecteur ligne $x$ par la matrice $A$ a pour coefficients $(xA)_j = \sum_i x_i A[i][j]$.

### Q29
> [!INDICATION]
> `A` est une liste de 4 listes ; `len(A)` compte les éléments de la liste extérieure. L'indexation commence à 0.

#### Solution
$A = [[1,2,3], [4,5,6], [7,8,9], [10,11,12]]$ est une liste de 4 listes (les lignes). Donc :

- `len(A)` renvoie le nombre de lignes : **4** ;
- `A[1]` renvoie la deuxième ligne : **[4, 5, 6]** ;
- `A[2][1]` renvoie l'élément d'indice 1 de la troisième ligne : **8**.

> [!PIEGE]
> `A[1]` est la *deuxième* ligne (indice 1), pas la première ; `A[2][1]` enchaîne deux indexations : ligne d'indice 2, puis colonne d'indice 1.

### Q30
> [!INDICATION]
> Construire la liste des $x_i - y_i$ par compréhension de liste, en parcourant les indices communs avec `range(len(x))`.

#### Solution
```python
def difference(x, y):
    return [x[i] - y[i] for i in range(len(x))]
```
Vérification : `difference([5, 2], [3, 7])` renvoie `[2, -5]`.

### Q31
> [!INDICATION]
> Parcourir la liste en mémorisant le plus grand des $|x_i|$ rencontrés — sans appeler la fonction `max` (interdite).

#### Solution
```python
def norme(x):
    m = abs(x[0])
    for i in range(1, len(x)):
        if abs(x[i]) > m:
            m = abs(x[i])
    return m
```

> [!METHODE]
> Algorithme du maximum : initialiser avec le premier élément, puis mettre à jour en parcourant. Variante : `m = max(...)` est interdite ici, d'où la boucle.

### Q32
> [!INDICATION]
> Le $j$-ème coefficient du produit $xA$ est $\sum_i x_i a_{ij}$ ; construire la liste des $j$ par compréhension.

> [!INDICATION]
> Vérifier sur l'exemple de l'énoncé : $x = (1,1)$, $A = [[1,2],[4,5]]$, le résultat annoncé est $[5,7]$.

#### Solution
```python
def itere(x, A):
    p = len(x)
    return [sum(x[i] * A[i][j] for i in range(p)) for j in range(p)]
```
Vérification : `itere([1, 1], [[1, 2], [4, 5]])` renvoie `[5, 7]`.

> [!PIEGE]
> Ne pas confondre $xA$ et $Ax$ : ici $x$ est un vecteur **ligne**, donc on somme sur l'indice de ligne $i$ de $A$ : $(xA)_j = \sum_i x_i A[i][j]$.

### Q33
> [!INDICATION]
> Initialiser $\mu_0 = [1/p, \dots, 1/p]$ ; répéter `mu = itere(mu, A)` tant que `norme(difference(itere(mu, A), mu)) > eps` ; renvoyer `mu`.

> [!INDICATION]
> Vérifier le code sur l'exemple de l'énoncé ($A$ à deux états, $\varepsilon = 10^{-6}$) : la valeur imprimée dans l'énoncé doit être retrouvée.

#### Solution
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

> [!PIEGE]
> L'indentation du `while` et du `return` est cruciale en Python. Ici la boucle s'arrête dès que l'incrément *suivant* $\|\mu_{k+1} - \mu_k\|_\infty$ vaut au plus $\varepsilon$, ce qui reproduit exactement la valeur imprimée dans l'énoncé ($k = 9$) ; avec le critère strict $\|\mu_k - \mu_{k-1}\|_\infty \le \varepsilon$ décalé d'un cran, on obtiendrait $k = 10$. Le test sur l'exemple de l'énoncé tranche.

#### Compléments de cours — Partie V

**Représentation des données.** Vecteur de $\mathbb{R}^p$ = liste de $p$ flottants ; matrice de $M_p(\mathbb{R})$ = liste de $p$ lignes, élément $(i,j)$ = `A[i][j]` (Q29). **Produit ligne × matrice** : `itere` calcule $(xA)_j = \sum_i x_i A[i][j]$ (Q32). **Norme infinie sans `max`** : boucle de mise à jour (Q31). **Point fixe itéré** : la Proposition 3 garantit que $\mu_n = \mu_0 A^n$ converge vers l'unique probabilité invariante, indépendante de $\mu_0$ ; `probaInvariante` itère jusqu'à ce que deux termes consécutifs soient à $\varepsilon$ près en norme infinie (Q33). Sur l'exemple, $\|\mu_{k+1} - \mu_k\|_\infty = \frac18 4^{-k}$, d'où l'arrêt à $k = 9$ pour $\varepsilon = 10^{-6}$ et la valeur imprimée dans l'énoncé.

## Bilan

**Méthodes à retenir** :

- **Chaînes de Markov (I)** : $\mu_{n+1} = \mu_n A$, $\mu_n = \mu_0 A^n$ ; formule des probabilités totales et propriété de Markov pour les temps d'arrêt (Q4) ; diagonalisation pour les limites (Q5, Q7) ; continuité des applications linéaires en dimension finie (Q6).
- **Spectre d'une matrice stochastique (II)** : $1 \in \operatorname{Sp}(A)$ ; $\|Ax\|_\infty \le \|x\|_\infty$ donc $\operatorname{Sp}(A) \subset \overline{D}(0,1)$ ; localisation $|\lambda - a_{ii}| \le 1 - a_{ii}$ (Q12–Q13) ; si $A > 0$, $\widetilde{B}$ inversible (Q14) et $\dim\ker(A - I_p) = 1$ par blocs (Q15).
- **Itérées (III)** : contre-exemple de la symétrie (Q16–Q17) ; $N^p = 0$ par Cayley-Hamilton (Q18) ; $\binom{n}{k}\lambda^{n-k} \to 0$ si $|\lambda| < 1$ (Q19, croissance comparée) ; $(\lambda I + N)^n \to 0$ (Q20) ; d'où $A^n$ converge (Q21).
- **Probabilité invariante (IV)** : simplexe fermé (Q22) ; $\mu_n \to \mu_\infty$ avec $\mu_\infty = \mu_\infty A$ (Q23, Q25) ; $\mu$ invariante $\iff {}^t\mu \in \ker({}^tA - I_p)$ (Q26), noyau de dimension 1 (Q27 via Q15) : unicité (Q28).
- **Python (V)** : `len`, indexation à partir de 0 (Q29) ; `difference` en compréhension (Q30) ; `norme` par boucle sans `max` (Q31) ; `itere` = produit ligne × matrice (Q32) ; `probaInvariante` par boucle `while` (Q33), vérifiée sur l'exemple de l'énoncé.

**Pré-requis à revoir** : chaînes de Markov homogènes et matrice de transition ; norme infinie et inégalité triangulaire ; réduction, valeurs propres, Cayley-Hamilton ; continuité en dimension finie ; croissance comparée ; fermés de $\mathbb{R}^p$ et passage à la limite ; rang de la transposée ; bases de Python (listes, compréhensions, boucles).

**Questions classiques transposables à d'autres sujets** : Q9–Q10 (spectre dans le disque unité), Q12–Q13 (localisation de Gershgorin), Q15 (dimension du noyau par blocs), Q17 (contre-exemple), Q19–Q21 (blocs de Jordan et convergence des itérées), Q22 + Q25 (fermé et limite), Q26–Q28 (unicité du point fixe), Q33 (point fixe itéré en Python).

**Limites** : en Q13, la représentation demandée est donnée en texte et tableau (centres et rayons des trois disques, avec leur réunion égale à $D(\frac16, \frac56)$) — aucune figure n'a été inventée ; en Q3, le calcul « à la calculatrice » est mené en valeur exacte ($\frac{683}{2048}$, $\frac{1365}{2048}$) puis arrondi au centième ; en Q33, le code est vérifié sur l'exemple numérique imprimé dans l'énoncé (arrêt à $k = 9$ pour $\varepsilon = 10^{-6}$).
