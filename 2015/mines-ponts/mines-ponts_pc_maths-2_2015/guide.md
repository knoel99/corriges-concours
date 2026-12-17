# Mines-Ponts PC — Maths 2 2015 · Corrigé guidé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | mistral-large-4 | high · vitesse non renseignée | non renseignée | — |

## Présentation du sujet

Seconde épreuve de mathématiques du concours Mines-Ponts 2015, filière PC (durée 3 h, ordinateur et calculatrice interdits). Le problème, « Suites de Lucas », paramètre les suites de Fibonacci et de Lucas par un réel $\lambda$ tel que $\widetilde{\lambda} = \lambda^2+\lambda-1 \neq 0$, et les fait apparaître comme coefficients de la « formule de Moivre » $R(\lambda)^n = F_n(\lambda)J + \frac{L_n(\lambda)}{2}I$, où $R(\lambda) = J+(\lambda+\frac12)I$ et $J^2 = \frac54 I$. Toute la difficulté consiste à manipuler des puissances de $R(\lambda)$ comme des scalaires grâce à la relation $J^2 = \frac54 I$, puis à en tirer des identités sur les suites.

**Découpage et notions mobilisées** — quatre parties, 17 questions :

- **Partie I — Préliminaires (Q1–Q3)** : calcul direct de termes, construction explicite de matrices $J$ (matrices 2×2, trace, polynôme annulateur), indépendance linéaire dans $M_2(\mathbb{R})$ ;
- **Partie II — Formule de Moivre généralisée (Q4–Q8)** : division euclidienne d'un polynôme, évaluation en une matrice, équation polynomiale de degré 2 satisfaite par $R(\lambda)$, inverse d'une matrice, produit de deux écritures de Moivre, récurrence sur les entiers négatifs ;
- **Partie III — Identités remarquables (Q9–Q16)** : identités matricielles directes, somme géométrique de matrices (télescopage), déterminant 2×2 et multilinéarité (identité de Cassini), spécialisation $\lambda = L_{k-1}/L_k$ à $\lambda = 0$ et formules de duplication ;
- **Partie IV — Une touche de probabilités (Q17)** : construction d'une loi de probabilité sur $\{0,\dots,2n\}$ à partir des nombres de Lucas, normalisation par Q12 et (13)–(14).

**Difficulté et gestion du temps** : 3 h pour 17 questions bien enchaînées — compter environ 8–10 min par question en restant sur la chaîne logique (chaque question sert à la suivante). **Questions abordables à ne pas manquer** : Q1, Q2, Q3 (calculs immédiats), Q4–Q6 (division euclidienne et inverse), Q9 (calcul direct), Q13–Q14 (déterminant). Les questions charnières à soigner sont Q8 (récurrence descendante), Q11 (somme télescopique) et Q17 (normalisation), car elles irriguent la fin du problème.

**Limite de la source** : le fichier sujet est une extraction OCR fortement dégradée ; les formules ont été reconstituées et vérifiées par cohérence interne et contre-calculs (voir la revue). Aucune figure dans ce sujet.

## Partie I — Préliminaires

Cette partie fait chauffer le moteur : un calcul de termes (Q1), la construction explicite de matrices $J$ (Q2), et la liberté de $(I, J)$ (Q3) qui servira d'outil d'identification dans toute la suite. **Rappel de cours** : une matrice 2×2 de trace nulle $J = \begin{pmatrix} a & b \\ c & -a \end{pmatrix}$ vérifie $J^2 = (a^2+bc)I$ (c'est aussi le théorème de Cayley-Hamilton) ; deux matrices sont libres si aucune n'est multiple scalaire de l'autre.

### Q1
> [!INDICATION]
> Appliquer les récurrences (1) et (2) avec $n = 1$ ; les conditions initiales $F_0 = 0$, $F_1 = 1$, $L_0 = 2$, $L_1 = 1+2\lambda$ sont données.

> [!INDICATION]
> Développer $(1+2\lambda)^2 + 2(1-\lambda-\lambda^2)$ et simplifier.

#### Solution
D'après (1) avec $n = 1$ :

$$F_2(\lambda) = (1+2\lambda)F_1(\lambda) + (1-\lambda-\lambda^2)F_0(\lambda)$$

$$\boxed{F_2(\lambda) = 1+2\lambda}$$

D'après (2) avec $n = 1$ :

$$L_2(\lambda) = (1+2\lambda)L_1(\lambda) + (1-\lambda-\lambda^2)L_0(\lambda)$$

$$\boxed{L_2(\lambda) = 3+2\lambda+2\lambda^2}$$

### Q2
> [!INDICATION]
> Chercher $J$ sous la forme la plus simple possible : une matrice de trace nulle, par exemple avec $a = 0$. Que doit valoir le produit des coefficients hors diagonale ?

> [!INDICATION]
> Pour obtenir une infinité de matrices, introduire un paramètre réel non nul et vérifier que deux valeurs différentes du paramètre donnent des matrices distinctes.

#### Solution
Toute matrice de trace nulle $J = \begin{pmatrix} a & b \\ c & -a \end{pmatrix}$ vérifie :

$$J^2 = (a^2+bc)I$$

La condition $J^2 = \frac54 I$ équivaut à $a^2+bc = \frac54$ ; de plus $J$ est un multiple de $I$ seulement si $b = c = 0$. Prenons $a = 0$ : pour tout $t \in \mathbb{R}^*$,

$$J_t = \begin{pmatrix} 0 & \frac{5t}{4} \\ \frac{1}{t} & 0 \end{pmatrix}$$

vérifie $J_t^2 = \frac54 I$, et $J_t$ n'est pas un multiple de $I$ (coefficients hors diagonale non nuls). Comme $t \mapsto J_t$ est injective sur $\mathbb{R}^*$, **la famille $(J_t)_{t\in\mathbb{R}^*}$ est une infinité de matrices convenables**.

> [!METHODE]
> Pour exhiber des matrices vérifiant $J^2 = cI$ : penser « matrice de trace nulle avec $a^2+bc = c$ » — c'est toute une famille à un (voire deux) paramètre(s).

### Q3
> [!INDICATION]
> Écrire la définition de la liberté : $\alpha I + \beta J = 0 \Rightarrow \alpha = \beta = 0$. Que se passe-t-il si $\beta \neq 0$ ?

#### Solution
Soient $\alpha, \beta \in \mathbb{R}$ tels que $\alpha I + \beta J = 0$. Si $\beta \neq 0$, alors $J = -\frac{\alpha}{\beta}I$ est un multiple de $I$, ce qui contredit c). Donc $\beta = 0$, puis $\alpha I = 0$ entraîne $\alpha = 0$.

**Les matrices $I$ et $J$ sont libres dans $M_2(\mathbb{R})$** ; toute écriture d'une combinaison de $I$ et $J$ est unique, ce qui permettra d'identifier coefficients de $I$ et de $J$ dans Q7, Q12 et Q16.

> [!PIEGE]
> Ne pas oublier que la liberté de $(I, J)$ repose précisément sur le fait que $J$ n'est pas un multiple de $I$ : c'est la condition c) qui fait marcher tout le problème.

#### Compléments de cours — Partie I (matrices 2×2 et liberté)

**Polynôme annulateur d'une matrice 2×2 de trace nulle.** Si $\operatorname{tr} J = 0$, le théorème de Cayley-Hamilton s'écrit $J^2 = -\det(J)\,I$ ; réciproquement, si $J^2 = cI$ avec $c > 0$ et $J$ non scalaire, alors $\operatorname{tr} J = 0$ et $\det J = -c$. Les matrices cherchées en Q2 sont donc exactement les matrices de trace nulle de déterminant $-\frac54$ non scalaires.

**Liberté et identification.** Dans un espace vectoriel, dire que $(I, J)$ est libre, c'est dire que l'application $(\alpha, \beta) \mapsto \alpha I + \beta J$ est injective : deux écritures égales ont les mêmes coefficients. C'est ce qui permet de « lire » les formules de récurrence sur les coefficients de $I$ et de $J$ (Q7, Q12, Q16).

## Partie II — Formule de Moivre généralisée

Cette partie établit les règles de calcul sur $R(\lambda)$ : une équation du second degré (Q4–Q5), l'inverse (Q6), les formules croisées (Q7), puis l'extension aux entiers négatifs (Q8) qui servira en Q11. **Rappel de cours** : la division euclidienne dans $\mathbb{R}[X]$ s'écrit $A = BQ + T$ avec $\deg T < \deg B$ ; on peut évaluer en une matrice $M$ : $A(M) = B(M)Q(M) + T(M)$ car les polynômes en $M$ commutent. Si $B(M) = 0$, alors $A(M) = T(M)$.

### Q4
> [!INDICATION]
> Développer $(X+\lambda+\frac12)^2$, puis diviser par $X^2-\frac54$ : le quotient est le coefficient de $X^2$ du dividende.

> [!INDICATION]
> Le reste s'obtient en ajoutant $\frac54$ au terme constant du dividende.

#### Solution
$$\left(X+\lambda+\tfrac{1}{2}\right)^2 = X^2 + (1+2\lambda)X + \left(\lambda+\tfrac{1}{2}\right)^2$$

La division euclidienne par $X^2-\frac54$ donne quotient $Q = 1$ et reste $T(X) = (1+2\lambda)X + \left(\lambda+\tfrac12\right)^2 + \frac54$ :

$$\boxed{Q(X) = 1}$$

$$\boxed{T(X) = (1+2\lambda)X + \lambda^2+\lambda+\frac{3}{2}}$$

### Q5
> [!INDICATION]
> Évaluer l'identité de Q4 en $X = J$ : que vaut $J^2-\frac54 I$ ?

> [!INDICATION]
> Exprimer le résultat en fonction de $R(\lambda) = J+(\lambda+\frac12)I$ plutôt qu'en fonction de $J$.

#### Solution
En substituant $X = J$ et comme $J^2 = \frac54 I$ :

$$R(\lambda)^2 = \left(J+\left(\lambda+\tfrac{1}{2}\right)I\right)^2$$

$$R(\lambda)^2 = \left(J^2-\tfrac{5}{4}I\right)Q(J) + T(J)$$

$$R(\lambda)^2 = T(J)$$

$$R(\lambda)^2 = (1+2\lambda)J + \left(\lambda^2+\lambda+\tfrac{3}{2}\right)I$$

Or :

$$(1+2\lambda)R(\lambda)+(1-\lambda-\lambda^2)I = (1+2\lambda)J + \left[(1+2\lambda)(\lambda+\tfrac12)+1-\lambda-\lambda^2\right]I$$

et le crochet vaut $\lambda^2+\lambda+\frac32$. D'où :

$$\boxed{R(\lambda)^2 = (1+2\lambda)R(\lambda) + (1-\lambda-\lambda^2)I} \qquad (8)$$

> [!METHODE]
> Une matrice qui vérifie une équation polynomiale de degré 2 se comporte comme un « scalaire » de ce polynôme : c'est l'analogue matriciel de la récurrence des suites, et c'est ce qui fonde la formule de Moivre.

### Q6
> [!INDICATION]
> Factoriser $R(\lambda)$ dans l'équation (8) pour faire apparaître un produit égal à un multiple de $I$.

> [!INDICATION]
> Le scalaire obtenu est $\widetilde{\lambda} = \lambda^2+\lambda-1$, non nul par définition de $\mathcal{C}$ : conclure à l'inversibilité, puis remplacer $R(\lambda)$ par $J+(\lambda+\frac12)I$.

#### Solution
D'après (8) :

$$R(\lambda)\left(R(\lambda)-(1+2\lambda)I\right) = -\widetilde{\lambda}I$$

Comme $\widetilde{\lambda} \neq 0$, $R(\lambda)$ est inversible et :

$$R(\lambda)^{-1} = -\frac{1}{\widetilde{\lambda}}\left(R(\lambda)-(1+2\lambda)I\right)$$

Or $R(\lambda)-(1+2\lambda)I = J-(\lambda+\frac12)I$, d'où :

$$\boxed{R(\lambda)^{-1} = -\frac{1}{\widetilde{\lambda}}J + \frac{1+2\lambda}{2\widetilde{\lambda}}I} \qquad (9)$$

> [!PIEGE]
> Le piège serait de croire $R(\lambda)$ non inversible à cause du signe $-\widetilde{\lambda}$ : l'inversibilité vient précisément de $\widetilde{\lambda} \neq 0$, c'est-à-dire de $\lambda \in \mathcal{C}$.

### Q7
> [!INDICATION]
> Écrire $R(\lambda)^{n+1} = R(\lambda)^n R(\lambda)$, remplacer $R(\lambda)^n$ par la formule de Moivre, et développer avec $J^2 = \frac54 I$.

> [!INDICATION]
> Identifier les coefficients de $J$ et de $I$ grâce à la liberté de $(I, J)$ (Q3), et reconnaître $F_1(\lambda) = 1$, $L_1(\lambda) = 1+2\lambda$.

#### Solution
Pour $n \geq 1$ :

$$R(\lambda)^{n+1} = \left(F_n(\lambda)J+\frac{L_n(\lambda)}{2}I\right)\left(J+\left(\lambda+\tfrac12\right)I\right)$$

$$R(\lambda)^{n+1} = \frac{5}{4}F_n(\lambda)I + \frac{(1+2\lambda)F_n(\lambda)+L_n(\lambda)}{2}J + \frac{(1+2\lambda)L_n(\lambda)}{4}I$$

Par unicité de l'écriture sur $(J, I)$ et la formule de Moivre au rang $n+1$ :

$$F_{n+1}(\lambda) = \frac{(1+2\lambda)F_n(\lambda)+L_n(\lambda)}{2}$$

$$\frac{L_{n+1}(\lambda)}{2} = \frac{5F_n(\lambda)+(1+2\lambda)L_n(\lambda)}{4}$$

Avec $F_1(\lambda) = 1$ et $L_1(\lambda) = 1+2\lambda$ :

$$\boxed{2F_{n+1}(\lambda) = L_n(\lambda)F_1(\lambda) + L_1(\lambda)F_n(\lambda)} \qquad (10)$$

$$\boxed{2L_{n+1}(\lambda) = 5F_n(\lambda)F_1(\lambda) + L_n(\lambda)L_1(\lambda)}$$

> [!METHODE]
> Multiplier deux formules de Moivre fait apparaître les formules croisées $2F_{a+b} = L_aF_b + L_bF_a$ et $2L_{a+b} = 5F_aF_b + L_aL_b$ : c'est le « produit » des suites de Lucas, analogue à $\cos(a+b)$.

### Q8
> [!INDICATION]
> Montrer d'abord le cas $n = -1$ en comparant Q6 avec (3), (4) pour $n = 1$.

> [!INDICATION]
> Pour l'hérédité, écrire $R^{-(m+1)} = R^{-m}R^{-1}$, développer le produit, et utiliser (3), (4) pour exprimer les termes négatifs, puis (5), (6) et (1), (2) pour conclure.

#### Solution
**Initialisation.** Par Q6 et (3), (4) au rang $n = 1$ ($F_{-1}(\lambda) = -\frac{1}{\widetilde{\lambda}}$, $L_{-1}(\lambda) = \frac{1+2\lambda}{\widetilde{\lambda}}$) :

$$R(\lambda)^{-1} = F_{-1}(\lambda)J + \frac{L_{-1}(\lambda)}{2}I$$

**Hérédité.** Supposons $R(\lambda)^{-m} = F_{-m}(\lambda)J+\frac{L_{-m}(\lambda)}{2}I$. Alors :

$$R(\lambda)^{-(m+1)} = \left(F_{-m}(\lambda)J + \frac{L_{-m}(\lambda)}{2}I\right)\left(F_{-1}(\lambda)J + \frac{L_{-1}(\lambda)}{2}I\right)$$

$$R(\lambda)^{-(m+1)} = \frac{5}{4}F_{-m}(\lambda)F_{-1}(\lambda)I + \frac{F_{-m}(\lambda)L_{-1}(\lambda)+L_{-m}(\lambda)F_{-1}(\lambda)}{2}J + \frac{L_{-m}(\lambda)L_{-1}(\lambda)}{4}I$$

Avec (3) et (4), le coefficient de $J$ vaut :

$$\frac{1}{2\widetilde{\lambda}^{m+1}}\left(-(1+2\lambda)F_m(\lambda)-L_m(\lambda)\right)$$

Or (5) et (1) donnent $(1+2\lambda)F_m(\lambda)+L_m(\lambda) = 2F_{m+1}(\lambda)$, donc ce coefficient vaut $-\frac{F_{m+1}(\lambda)}{\widetilde{\lambda}^{m+1}} = F_{-(m+1)}(\lambda)$. Le coefficient de $I$ vaut :

$$\frac{1}{4\widetilde{\lambda}^{m+1}}\left(5F_m(\lambda)+(1+2\lambda)L_m(\lambda)\right)$$

et (6) et (2) donnent $5F_m(\lambda)+(1+2\lambda)L_m(\lambda) = 2L_{m+1}(\lambda)$, donc ce coefficient vaut $\frac{L_{-(m+1)}(\lambda)}{2}$.

**Conclusion** :

$$\boxed{R(\lambda)^n = F_n(\lambda)J + \frac{L_n(\lambda)}{2}I \quad \text{pour tout } n \in \mathbb{Z}}$$

> [!PIEGE]
> On ne peut pas appliquer la formule de Moivre admise (qui ne vaut a priori que pour $n \geq 0$) aux entiers négatifs : il faut le démontrer, typiquement par récurrence descendante en utilisant l'inverse explicite de Q6.

#### Compléments de cours — Partie II (polynômes de matrices, inverse, entiers négatifs)

**Évaluation d'un polynôme en une matrice.** Si $A = BQ + T$ dans $\mathbb{R}[X]$, alors $A(M) = B(M)Q(M)+T(M)$ pour toute matrice $M$ car les polynômes en $M$ commutent ; si $B(M) = 0$, il reste $A(M) = T(M)$. C'est le ressort de Q4–Q5 : $X^2-\frac54$ est un polynôme annulateur de $J$, donc de « presque » $R(\lambda)$.

**Inverse d'une matrice vérifiant une équation du second degré.** Si $M^2 = aM+bI$ avec $b \neq 0$, alors $M(M-aI) = bI$, donc $M^{-1} = \frac{1}{b}(M-aI)$. Ici $b = 1-\lambda-\lambda^2 = -\widetilde{\lambda}$ (Q6).

**Suites étendues aux entiers négatifs.** Les formules (3) et (4) prolongent $F(\lambda)$ et $L(\lambda)$ à $\mathbb{Z}$ ; la récurrence (1), (2) reste valable pour tout entier, ce qui se voit en la lisant « à l'envers » : $u_{n-1} = \frac{u_{n+1}-(1+2\lambda)u_n}{1-\lambda-\lambda^2}$. C'est ce qui permet la récurrence descendante de Q8.

## Partie III — Quelques identités remarquables

Cette partie enchaîne les identités matricielles (Q9–Q10), une somme télescopique (Q11–Q12), puis le déterminant de Cassini généralisé (Q13–Q14), et se termine par la spécialisation $\lambda = 0$ qui relie $R(L_{k-1}/L_k)$ à une puissance de $R(0)$ (Q15–Q16). **Rappel de cours** : somme géométrique de matrices $I + A + \dots + A^n = (I-A^{n+1})(I-A)^{-1}$ dès que $I-A$ est inversible ; déterminant multilinéaire alterné (linéaire par rapport à chaque colonne, nul si deux colonnes sont égales).

### Q9
> [!INDICATION]
> Développer $R(\lambda)^2 = (J+(\lambda+\frac12)I)^2$ avec $J^2 = \frac54 I$, et ajouter $(1-\lambda-\lambda^2)I$.

> [!INDICATION]
> Calculer aussi $2JR(\lambda)$ et comparer.

#### Solution
$$R(\lambda)^2 = (1+2\lambda)J+\left(\lambda^2+\lambda+\tfrac32\right)I$$

$$R(\lambda)^2+(1-\lambda-\lambda^2)I = (1+2\lambda)J+\frac52 I$$

$$2JR(\lambda) = \frac52 I+(1+2\lambda)J$$

$$\boxed{R(\lambda)^2+(1-\lambda-\lambda^2)I = 2JR(\lambda)} \qquad (11)$$

### Q10
> [!INDICATION]
> Multiplier (11) à droite par $R(\lambda)^{-2}$ (inversible d'après Q6) et remplacer $1-\lambda-\lambda^2$ par $-\widetilde{\lambda}$.

> [!INDICATION]
> Pour l'inverse de $I-W(\lambda)$, remarquer que $J$ est inversible d'inverse $\frac45 J$, puis que $R(\lambda)$ commute avec $J$.

#### Solution
En multipliant (11) à droite par $R(\lambda)^{-2}$ :

$$I+(1-\lambda-\lambda^2)R(\lambda)^{-2} = 2JR(\lambda)^{-1}$$

Comme $1-\lambda-\lambda^2 = -\widetilde{\lambda}$ et $W(\lambda) = \widetilde{\lambda}R(\lambda)^{-2}$ :

$$\boxed{I-W(\lambda) = 2JR(\lambda)^{-1}}$$

Puisque $J^2 = \frac54 I$, on a $J^{-1} = \frac45 J$ ; donc $I-W(\lambda)$ est inversible et :

$$(I-W(\lambda))^{-1} = \frac12 R(\lambda)J^{-1}$$

$R(\lambda)$ étant un polynôme en $J$, elle commute avec $J$ :

$$\boxed{(I-W(\lambda))^{-1} = \frac{2}{5}JR(\lambda)}$$

> [!METHODE]
> Dès qu'une matrice $W$ s'écrit « scalaire × puissance négative de $R$ », penser somme géométrique et inverse de $I-W$ : c'est le ressort de Q11.

### Q11
> [!INDICATION]
> Factoriser $R(\lambda)^n$ dans la somme pour faire apparaître $\sum W(\lambda)^k$, puis utiliser la somme géométrique avec Q10.

> [!INDICATION]
> Il reste $R^{n+1}-\widetilde{\lambda}^{n+1}R^{-n-1}$ : utiliser la formule de Moivre étendue aux entiers négatifs (Q8) avec (3), (4) pour la simplifier, puis $J^2 = \frac54 I$.

#### Solution
Soit $n \geq 0$ et $S_n = \sum_{k=0}^{n}\widetilde{\lambda}^k R(\lambda)^{n-2k}$. Alors :

$$S_n = R(\lambda)^n\sum_{k=0}^{n}W(\lambda)^k$$

$$\sum_{k=0}^{n}W(\lambda)^k = \left(I-W(\lambda)^{n+1}\right)(I-W(\lambda))^{-1}$$

$$S_n = R(\lambda)^n\left(I-\widetilde{\lambda}^{n+1}R(\lambda)^{-2n-2}\right)\frac25 JR(\lambda)$$

$$S_n = \frac25 J\left(R(\lambda)^{n+1}-\widetilde{\lambda}^{n+1}R(\lambda)^{-n-1}\right)$$

D'après Q8, (3), (4) :

$$\widetilde{\lambda}^{n+1}R(\lambda)^{-n-1} = -F_{n+1}(\lambda)J+\frac{L_{n+1}(\lambda)}{2}I$$

$$R(\lambda)^{n+1}-\widetilde{\lambda}^{n+1}R(\lambda)^{-n-1} = 2F_{n+1}(\lambda)J$$

$$S_n = \frac45 F_{n+1}(\lambda)J^2$$

$$\boxed{\sum_{k=0}^{n}\widetilde{\lambda}^k R(\lambda)^{n-2k} = F_{n+1}(\lambda)I \qquad (n \geq 0)}$$

> [!PIEGE]
> La somme va jusqu'à $n$ (les puissances $R^{n-2k}$ deviennent négatives, c'est licite car $R$ est inversible) : s'arrêter à $\lfloor n/2 \rfloor$ ferait perdre le télescopage.

### Q12
> [!INDICATION]
> Remplacer chaque $R(\lambda)^{n-2k}$ par la formule de Moivre dans le résultat de Q11.

> [!INDICATION]
> Identifier les coefficients de $J$ et de $I$ grâce à la liberté (Q3).

#### Solution
$$S_n = \left(\sum_{k=0}^{n}\widetilde{\lambda}^k F_{n-2k}(\lambda)\right)J + \frac12\left(\sum_{k=0}^{n}\widetilde{\lambda}^k L_{n-2k}(\lambda)\right)I$$

$$S_n = F_{n+1}(\lambda)I$$

D'où, par liberté de $(I, J)$ :

$$\boxed{\sum_{k=0}^{n}\widetilde{\lambda}^k F_{n-2k}(\lambda) = 0 \qquad (n \geq 0)}$$

$$\boxed{\sum_{k=0}^{n}\widetilde{\lambda}^k L_{n-2k}(\lambda) = 2F_{n+1}(\lambda) \qquad (n \geq 0)}$$

> [!METHODE]
> C'est le passage obligé « identité matricielle → identités scalaires » : dès qu'on a une égalité dans le plan engendré par $(I, J)$, la liberté de la base donne deux égalités de suites.

### Q13
> [!INDICATION]
> Écrire la récurrence (2) sous forme vectorielle pour les colonnes $\begin{pmatrix} L_k \\ L_{k+1} \end{pmatrix}$ : la colonne suivante s'exprime en fonction des deux précédentes.

> [!INDICATION]
> Utiliser la linéarité du déterminant par rapport à sa seconde colonne pour relier $\delta_{k+1}$ à $\delta_k$ ; calculer $\delta_1$ avec Q1.

#### Solution
$$\delta_k(\lambda) = \det\begin{pmatrix} L_{k-1}(\lambda) & L_k(\lambda) \\ L_k(\lambda) & L_{k+1}(\lambda) \end{pmatrix}$$

$$\delta_k(\lambda) = L_{k-1}(\lambda)L_{k+1}(\lambda)-L_k(\lambda)^2$$

Posons $C_1 = \begin{pmatrix} L_{k-1}(\lambda) \\ L_k(\lambda) \end{pmatrix}$, $C_2 = \begin{pmatrix} L_k(\lambda) \\ L_{k+1}(\lambda) \end{pmatrix}$. D'après (2) :

$$\begin{pmatrix} L_{k+1}(\lambda) \\ L_{k+2}(\lambda) \end{pmatrix} = (1+2\lambda)C_2+(1-\lambda-\lambda^2)C_1$$

Par linéarité du déterminant par rapport à sa seconde colonne :

$$\delta_{k+1}(\lambda) = (1-\lambda-\lambda^2)\det(C_2,C_1)$$

$$\delta_{k+1}(\lambda) = \widetilde{\lambda}\,\delta_k(\lambda)$$

Premier terme : $\delta_1(\lambda) = L_0(\lambda)L_2(\lambda)-L_1(\lambda)^2$, et avec Q1 :

$$\boxed{\delta_1(\lambda) = 5}$$

**$ (\delta_k(\lambda))_{k\geq 1}$ est géométrique de premier terme $\delta_1 = 5$ et de raison $\widetilde{\lambda}$** :

$$\boxed{\delta_k(\lambda) = 5\widetilde{\lambda}^{k-1} \qquad (k \geq 1)}$$

> [!METHODE]
> Identité de Cassini généralisée : le déterminant « de Hankel » $L_{k-1}L_{k+1}-L_k^2$ d'une suite récurrente linéaire d'ordre 2 est toujours géométrique, de raison $-\det$ de la matrice compagnon — ici $\widetilde{\lambda}$.

### Q14
> [!INDICATION]
> Développer $L_k^2 P(L_{k-1}/L_k)$ : que vaut $(1-\lambda-\lambda^2)L_{k-1}^2+(1+2\lambda)L_{k-1}L_k$ d'après la récurrence (2) ?

#### Solution
$$L_k(\lambda)^2 P\left(\frac{L_{k-1}(\lambda)}{L_k(\lambda)}\right) = (1-\lambda-\lambda^2)L_{k-1}(\lambda)^2+(1+2\lambda)L_{k-1}(\lambda)L_k(\lambda)-L_k(\lambda)^2$$

D'après (2), $L_{k+1}(\lambda) = (1+2\lambda)L_k(\lambda)+(1-\lambda-\lambda^2)L_{k-1}(\lambda)$, donc :

$$L_k(\lambda)^2 P\left(\frac{L_{k-1}(\lambda)}{L_k(\lambda)}\right) = L_{k-1}(\lambda)L_{k+1}(\lambda)-L_k(\lambda)^2$$

$$\boxed{L_k(\lambda)^2 P\left(\frac{L_{k-1}(\lambda)}{L_k(\lambda)}\right) = 5\widetilde{\lambda}^{k-1} \qquad (k \geq 1)}$$

### Q15
> [!INDICATION]
> Calculer $\frac{2}{L_k}JR(0)^k$ avec la formule de Moivre à $\lambda = 0$ et $J^2 = \frac54 I$ : il reste à identifier le coefficient de $I$.

> [!INDICATION]
> Montrer l'identité scalaire $2L_{k-1}+L_k = 5F_k$ à $\lambda = 0$, en utilisant l'identité admise $L_n = F_{n+1}+F_{n-1}$ et la récurrence de Fibonacci.

#### Solution
À $\lambda = 0$, $R(0)^k = F_kJ+\frac{L_k}{2}I$, donc :

$$\frac{2}{L_k}JR(0)^k = \frac{2}{L_k}\left(F_kJ^2+\frac{L_k}{2}J\right)$$

$$\frac{2}{L_k}JR(0)^k = J+\frac{5F_k}{2L_k}I$$

D'autre part :

$$R\left(\frac{L_{k-1}}{L_k}\right) = J+\left(\frac{L_{k-1}}{L_k}+\frac12\right)I$$

L'égalité des deux membres équivaut à $2L_{k-1}+L_k = 5F_k$. Or, avec $L_n = F_{n+1}+F_{n-1}$ :

$$2L_{k-1}+L_k = 2(F_k+F_{k-2})+F_{k+1}+F_{k-1}$$

$$2L_{k-1}+L_k = 5F_k$$

ce qui établit :

$$\boxed{R\left(\frac{L_{k-1}}{L_k}\right) = \frac{2}{L_k}JR(0)^k} \qquad (12)$$

### Q16
> [!INDICATION]
> Élever (12) à la puissance $2n$ : que vaut $J^{2n}$ ? Quelles puissances de $R(0)$ obtient-on ?

> [!INDICATION]
> Appliquer la formule de Moivre (valable pour tout entier, Q8) des deux côtés et identifier sur $(J, I)$ (Q3). Le cas impair se traite de même avec $J^{2n+1}$.

#### Solution
Soit $\mu_k = \frac{L_{k-1}}{L_k}$ (on a $\widetilde{\mu_k} = \frac{5(-1)^{k-1}}{L_k^2} \neq 0$ d'après Q14 à $\lambda=0$, donc $\mu_k \in \mathcal{C}$). D'après (12), pour tout $n \in \mathbb{Z}$ :

$$R(\mu_k)^{2n} = \left(\frac{2}{L_k}\right)^{2n}J^{2n}R(0)^{2nk}$$

$$R(\mu_k)^{2n} = \frac{5^n}{L_k^{2n}}R(0)^{2nk}$$

Par la formule de Moivre appliquée à $\lambda = \mu_k$ et à $\lambda = 0$, puis identification sur $(J, I)$ :

$$\boxed{F_{2n}\left(\frac{L_{k-1}}{L_k}\right) = \frac{5^n}{L_k^{2n}}F_{2nk}} \qquad (13)$$

$$\boxed{L_{2n}\left(\frac{L_{k-1}}{L_k}\right) = \frac{5^n}{L_k^{2n}}L_{2nk}}$$

Le cas impair (14), admis, vient du même calcul avec $J^{2n+1} = (\frac54)^n J$ :

$$F_{2n+1}\left(\frac{L_{k-1}}{L_k}\right) = \frac{5^n}{L_k^{2n+1}}L_{k(2n+1)}$$

$$L_{2n+1}\left(\frac{L_{k-1}}{L_k}\right) = \frac{5^{n+1}}{L_k^{2n+1}}F_{k(2n+1)}$$

> [!METHODE]
> Formules de duplication des suites de Lucas : évaluer les suites généralisées en $\lambda = L_{k-1}/L_k$ « dédouble » les indices. C'est le cœur du sujet : la matrice $R$ transporte les identités matricielles en identités sur les suites.

#### Compléments de cours — Partie III (sommes géométriques, déterminants, spécialisation)

**Somme géométrique de matrices.** Si $I-A$ est inversible, $\sum_{k=0}^{n}A^k = (I-A^{n+1})(I-A)^{-1}$ (multiplier par $I-A$, télescopage). Ici $A = W(\lambda) = \widetilde{\lambda}R^{-2}$ commute avec tout polynôme en $R$, ce qui rend le calcul de Q11 direct.

**Identité de Cassini.** Pour une suite récurrente d'ordre 2, $\det\begin{pmatrix} u_{k-1} & u_k \\ u_k & u_{k+1} \end{pmatrix}$ est une suite géométrique ; pour Fibonacci/Lucas usuels ($\lambda = 0$), $\delta_k = 5(-1)^{k-1}$ et on retrouve la classique $L_{k-1}L_{k+1}-L_k^2 = 5(-1)^{k-1}$.

**Changement de paramètre $\lambda = L_{k-1}/L_k$.** À $\lambda = 0$, Q14 donne $\widetilde{\mu_k} = \frac{5(-1)^{k-1}}{L_k^2}$, ce qui fait de $\mu_k$ un paramètre « propre » : les formules (13)–(14) relient alors $F(\mu_k)$ aux $F$ et $L$ ordinaires.

## Partie IV — Une touche de probabilités

Dernière partie, plus courte : on construit une loi de probabilité explicite sur les nombres de Lucas. **Rappel de cours** : $(p_k)$ définit une probabilité sur un ensemble fini $E$ si $p_k \geq 0$ pour tout $k \in E$ et $\sum_{k \in E} p_k = 1$.

### Q17
> [!INDICATION]
> Positivité : que vaut $L_{-m}$ à $\lambda = 0$ d'après (4) ? Que vaut alors $L_{2i(n-k)}$ (indice pair) ?

> [!INDICATION]
> Pour la somme, appliquer Q12 à $\lambda = \mu_i = L_{i-1}/L_i$ et au rang $2n$, comme l'indique l'énoncé.

> [!INDICATION]
> Exprimer $\widetilde{\mu_i}$ avec Q14 à $\lambda = 0$ (utiliser que $i$ est impair), $L_{2n-2k}(\mu_i)$ avec (13), et $F_{2n+1}(\mu_i)$ avec (14) ; conclure que $\sum_k L_{2i(n-k)} = \frac{2L_{i(2n+1)}}{L_i}$.

#### Solution
Soit $i$ impair, $n \geq 0$, et pour $k \in \{0,\dots,2n\}$ :

$$p_k = \frac{L_iL_{2i(n-k)}}{2L_{i(2n+1)}}$$

**Positivité.** À $\lambda = 0$, $\widetilde{0} = -1$ et (4) donnent $L_{-m} = (-1)^m L_m$. L'indice $2i(n-k)$ étant pair, $L_{2i(n-k)} = L_{|2i(n-k)|} \geq 2 > 0$, et $L_{i(2n+1)} > 0$ : donc $p_k > 0$.

**Normalisation.** Appliquons Q12 à $\lambda = \mu_i$ et au rang $2n$ :

$$\sum_{k=0}^{2n}\widetilde{\mu_i}^{\,k}L_{2n-2k}(\mu_i) = 2F_{2n+1}(\mu_i)$$

D'après Q14 à $\lambda = 0$ et comme $i$ est impair : $L_i^2P(L_{i-1}/L_i) = 5(-1)^{i-1} = 5$, avec $P(X) = X^2+X-1$, donc $\widetilde{\mu_i} = \frac{5}{L_i^2}$. D'après (13) (tout entier) : $L_{2(n-k)}(\mu_i) = \frac{5^{n-k}}{L_i^{2(n-k)}}L_{2i(n-k)}$, donc :

$$\widetilde{\mu_i}^{\,k}L_{2n-2k}(\mu_i) = \frac{5^nL_{2i(n-k)}}{L_i^{2n}}$$

et d'après (14) : $F_{2n+1}(\mu_i) = \frac{5^n}{L_i^{2n+1}}L_{i(2n+1)}$. Il vient :

$$\frac{5^n}{L_i^{2n}}\sum_{k=0}^{2n}L_{2i(n-k)} = \frac{2\cdot5^n}{L_i^{2n+1}}L_{i(2n+1)}$$

$$\sum_{k=0}^{2n}L_{2i(n-k)} = \frac{2L_{i(2n+1)}}{L_i}$$

Ainsi :

$$\sum_{k=0}^{2n}p_k = 1$$

$$\boxed{(p_k)_{k\in\{0,\dots,2n\}} \text{ est une probabilité sur } \{0,1,\dots,2n\}}$$

> [!PIEGE]
> L'hypothèse « $i$ impair » est essentielle : elle rend $\widetilde{\mu_i} = +\frac{5}{L_i^2}$ positif et la formule de normalisation valable ; pour $i$ pair, le signe $(-1)^{i-1}$ casserait l'égalité.

> [!METHODE]
> Pour montrer qu'une suite définit une probabilité sur un fini : vérifier positivité et somme égale à 1 — ici la somme est une identité de Lucas obtenue en spécialisant l'identité de Q12.

## Bilan

**Méthodes à retenir**

- **Linéarisation d'une récurrence d'ordre 2** : la matrice $R(\lambda) = J+(\lambda+\frac12)I$ avec $J^2 = \frac54 I$ vérifie $R^2 = (1+2\lambda)R+(1-\lambda-\lambda^2)I$ (Q4–Q5, par division euclidienne évaluée en $J$) ; la formule de Moivre $R^n = F_nJ+\frac{L_n}{2}I$ s'étend à tous les entiers (Q6, Q8).
- **Identification matricielle** : comme $(I, J)$ est libre (Q3), une égalité entre combinaisons de $I$ et $J$ fournit deux égalités scalaires (Q7, Q12, Q16).
- **Somme géométrique de matrices** : avec $W = \widetilde{\lambda}R^{-2}$, $I-W = 2JR^{-1}$ et $(I-W)^{-1} = \frac25 JR$ (Q10), d'où $\sum_{k=0}^{n}\widetilde{\lambda}^kR^{n-2k} = F_{n+1}I$ (Q11) et les identités de Q12.
- **Cassini généralisé** : par linéarité du déterminant en ses colonnes, $\delta_k = L_{k-1}L_{k+1}-L_k^2$ est géométrique de raison $\widetilde{\lambda}$ et de premier terme 5 (Q13–Q14).
- **Spécialisation $\lambda = L_{k-1}/L_k$** à $\lambda = 0$ : $R(L_{k-1}/L_k) = \frac{2}{L_k}JR(0)^k$ (Q15), d'où les formules de duplication (13)–(14), qui normalisent la loi $(p_k)$ de Q17.

**Pré-requis à revoir** : division euclidienne et évaluation d'un polynôme en une matrice, matrices 2×2 (trace, Cayley-Hamilton), sommes géométriques, déterminants et multilinéarité, suites récurrentes linéaires (y compris indices négatifs), liberté dans un espace vectoriel, définition d'une probabilité.

**Questions classiques transposables à d'autres sujets** : Q2 (matrices vérifiant $J^2 = cI$), Q4–Q6 (inverse d'une matrice polynomiale), Q8 (extension aux entiers négatifs d'une identité de récurrence), Q11 (somme télescopique géométrique), Q13 (identité de Cassini), Q15–Q16 (formules de duplication), Q17 (loi de probabilité et normalisation par une identité de sommes).

**Limites** : sujet lu dans une extraction OCR dégradée ; toutes les formules reconstituées ont été vérifiées par cohérence interne et contre-calculs (détails dans la revue).
