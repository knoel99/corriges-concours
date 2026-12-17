# Mines-Ponts PSI — Maths 2 2015 · Corrigé guidé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | mistral-large-4 | high · vitesse non renseignée | non renseignée | — |

## Présentation du sujet

Seconde épreuve de mathématiques du concours Mines-Ponts, filière PSI, session 2015 (durée 3 h, **calculatrice et ordinateur interdits**). Le problème, « Matrices symplectiques », comporte **trois parties et 19 questions**.

Pour $n \in \mathbb{N}^*$, on pose $J = \begin{pmatrix} 0_n & -I_n \\ I_n & 0_n \end{pmatrix} \in M_{2n}(\mathbb{R})$ et $\mathrm{Sp}_{2n} = \{ M \in M_{2n}(\mathbb{R}) \mid {}^t M J M = J \}$. L'énoncé rappelle les formules du calcul par blocs (produit de deux matrices par blocs, déterminant d'une matrice triangulaire par blocs), qu'il faut utiliser sans modération.

**Découpage et notions mobilisées** :

- **Partie I — Le groupe symplectique (Q1–Q8)** : propriétés de $J$ ($J^2$, inverse, transposée), exemples de symplectiques ($J$, $K(\lambda)$, $L_U$), stabilité par produit/inverse/transposée, $\det M = \pm 1$, et caractérisation par blocs de ${}^t M J M = J$. Notions : calcul par blocs, déterminant, transposée d'un produit ${}^t(AB) = {}^t B\,{}^t A$.
- **Partie II — Centre de $\mathrm{Sp}_{2n}$ (Q9–Q12)** : montrer que le centre $Z$ est réduit à $\{\pm I_{2n}\}$. Méthode : faire commuter une matrice $M$ du centre avec des symplectiques bien choisies ($L$, $L_U$), puis avec les $I_n + E_{ij}$. Notions : centre d'un groupe, base canonique $(E_{ij})$ de $M_n$, coefficients d'une matrice.
- **Partie III — Déterminant d'une matrice symplectique (Q13–Q19)** : montrer que $\det M = 1$ pour toute matrice symplectique. Cas $D$ inversible (factorisation par blocs de Q13), puis cas général par la perturbation $D - \lambda B$ (Q16–Q18). Notions : produit scalaire $(U \mid V) = {}^t U V$, orthogonalité, familles libres, polynôme $\lambda \mapsto \det(D - \lambda B)$.

**Difficulté et gestion du temps** : 3 h pour 19 questions, soit environ 9 minutes par question. La partie I est très guidée (Q1–Q3 sont des calculs directs, Q4–Q8 des vérifications) ; la partie II demande une idée (faire commuter avec des symplectiques simples) mais l'énoncé donne l'indication pour Q12 ; la partie III est la plus délicate : Q15 (astuce d'orthogonalité), Q17–Q18 (polynôme de déterminant et famille libre) préparent Q19. **Questions abordables à ne pas manquer** : Q1–Q6, Q9, Q13, Q16. Ne pas rester bloqué sur Q18 : l'argument clé est que Q17 borne le nombre de racines non nulles.

**Limite de la source** : extraction de texte sans OCR des formules ; les symboles dégradés (transposée, appartenance, signe $-$, etc.) ont été restitués dans leur lecture standard, unique cohérente avec la suite de l'énoncé. Le sujet ne contient **aucune figure**.

## Partie I — Le groupe symplectique

Cette partie établit que $\mathrm{Sp}_{2n}$ est un **sous-groupe** de $G_{2n}$ et caractérise ses éléments par blocs. **Rappels de cours** : pour montrer qu'une partie $H$ d'un groupe $G$ est un sous-groupe, on vérifie la stabilité par produit et par inverse (l'élément neutre en découle si $H$ est non vide) ; on rappelle ${}^t(AB) = {}^t B\,{}^t A$, $\det(AB) = \det A \det B$, $\det({}^t M) = \det M$, et ${}^t(M^{-1}) = ({}^t M)^{-1}$.

### Q1
> [!INDICATION]
> Calculer $J^2$ par blocs, puis exprimer ${}^t J$ à l'aide de $J$.

> [!INDICATION]
> Exhiber un inverse de $J$ à partir de $J^2$.

#### Solution

Par blocs :

$$\begin{aligned}
J^2 &= \begin{pmatrix} 0_n & -I_n \\ I_n & 0_n \end{pmatrix} \begin{pmatrix} 0_n & -I_n \\ I_n & 0_n \end{pmatrix} \\
&= \begin{pmatrix} -I_n & 0_n \\ 0_n & -I_n \end{pmatrix}
\end{aligned}$$

donc

$$\boxed{J^2 = -I_{2n}}$$

et

$$\begin{aligned}
{}^t J &= \begin{pmatrix} 0_n & I_n \\ -I_n & 0_n \end{pmatrix} \\
&= -J
\end{aligned}$$

Comme $J \times (-J) = I_{2n}$, la matrice $J$ est inversible, d'inverse $-J = {}^t J$ :

$$\boxed{J^{-1} = -J}$$

> [!METHODE]
> $J$ se comporte comme le nombre complexe $i$ (matrice de la rotation d'un quart de tour par blocs) : $J^2 = -I$, $J^{-1} = -J = {}^t J$. C'est le réflexe à avoir dans tout le problème.

### Q2
> [!INDICATION]
> Pour $J \in \mathrm{Sp}_{2n}$ : utiliser les résultats de Q1 pour évaluer ${}^t J J J$.

> [!INDICATION]
> Pour $K(\lambda)$ : développer le produit par blocs ${}^t K(\lambda)\, J K(\lambda)$ et conclure.

#### Solution

On a ${}^t J = -J$ d'après Q1, donc

$$\begin{aligned}
{}^t J J J &= (-J)\, J\, J \\
&= -(J^2)\, J \\
&= I_{2n}\, J \\
&= J
\end{aligned}$$

ce qui prouve que $J \in \mathrm{Sp}_{2n}$.

Pour $K(\lambda) = \begin{pmatrix} I_n & 0_n \\ -\lambda I_n & I_n \end{pmatrix}$, on a ${}^t K(\lambda) = \begin{pmatrix} I_n & -\lambda I_n \\ 0_n & I_n \end{pmatrix}$ et

$$J K(\lambda) = \begin{pmatrix} \lambda I_n & -I_n \\ I_n & 0_n \end{pmatrix}$$

puis

$$\begin{aligned}
{}^t K(\lambda)\, J K(\lambda) &= \begin{pmatrix} I_n & -\lambda I_n \\ 0_n & I_n \end{pmatrix} \begin{pmatrix} \lambda I_n & -I_n \\ I_n & 0_n \end{pmatrix} \\
&= \begin{pmatrix} 0_n & -I_n \\ I_n & 0_n \end{pmatrix} \\
&= J
\end{aligned}$$

Donc

$$\boxed{\forall \lambda \in \mathbb{R},\ K(\lambda) \in \mathrm{Sp}_{2n}}$$

> [!PIEGE]
> Dans le calcul par blocs, l'ordre des facteurs compte : on calcule d'abord $J K(\lambda)$, pas ${}^t K(\lambda) J$. Ne pas oublier non plus que ${}^t(\lambda I_n) = \lambda I_n$.

### Q3
> [!INDICATION]
> Même méthode que Q2 : calculer $J L_U$ puis ${}^t L_U\, J L_U$ par blocs.

> [!INDICATION]
> Pour conclure, utiliser ${}^t U\, {}^t U^{-1} = {}^t(U^{-1} U) = I_n$.

#### Solution

Pour $U \in G_n$, posons $L_U = \begin{pmatrix} U & 0_n \\ 0_n & {}^t U^{-1} \end{pmatrix}$. Alors ${}^t L_U = \begin{pmatrix} {}^t U & 0_n \\ 0_n & U^{-1} \end{pmatrix}$ et

$$J L_U = \begin{pmatrix} 0_n & -{}^t U^{-1} \\ U & 0_n \end{pmatrix}$$

d'où

$$\begin{aligned}
{}^t L_U\, J L_U &= \begin{pmatrix} {}^t U & 0_n \\ 0_n & U^{-1} \end{pmatrix} \begin{pmatrix} 0_n & -{}^t U^{-1} \\ U & 0_n \end{pmatrix} \\
&= \begin{pmatrix} 0_n & -{}^t U\, {}^t U^{-1} \\ U^{-1} U & 0_n \end{pmatrix}
\end{aligned}$$

Or ${}^t U\, {}^t U^{-1} = {}^t(U^{-1} U) = I_n$ et $U^{-1} U = I_n$, donc

$$\boxed{{}^t L_U\, J L_U = J}$$

c'est-à-dire $L_U \in \mathrm{Sp}_{2n}$ pour tout $U \in G_n$.

> [!METHODE]
> Les matrices $K(\lambda)$ et $L_U$ sont les « briques de base » du problème : elles serviront à sonder le centre (partie II) et à perturber le bloc $D$ (partie III).

### Q4
> [!INDICATION]
> Passer au déterminant dans la relation ${}^t M J M = J$.

> [!INDICATION]
> Conclure grâce à l'inversibilité de $J$ (Q1).

#### Solution

Si $M \in \mathrm{Sp}_{2n}$, alors ${}^t M J M = J$. En prenant le déterminant des deux membres :

$$\det({}^t M)\, \det J\, \det M = \det J$$

soit $(\det M)^2 \det J = \det J$. Comme $J$ est inversible (Q1), $\det J \neq 0$, donc

$$(\det M)^2 = 1$$

$$
\boxed{\det M \in \{-1, +1\}}
$$

> [!METHODE]
> Astuce classique : passer le déterminant dans une relation matricielle pour obtenir une contrainte scalaire sur $\det M$.

### Q5
> [!INDICATION]
> Écrire ${}^t(MN)\, J\, (MN)$ et faire apparaître ${}^t M J M$ grâce à ${}^t(MN) = {}^t N\,{}^t M$.

#### Solution

Soient $M, N \in \mathrm{Sp}_{2n}$. Alors

$$\begin{aligned}
{}^t(MN)\, J\, (MN) &= {}^t N\, ({}^t M J M)\, N \\
&= {}^t N J N \\
&= J
\end{aligned}$$

donc $MN \in \mathrm{Sp}_{2n}$ : le produit de deux éléments de $\mathrm{Sp}_{2n}$ est dans $\mathrm{Sp}_{2n}$.

### Q6
> [!INDICATION]
> L'inversibilité de $M$ vient de Q4 : $\det M = \pm 1 \neq 0$.

> [!INDICATION]
> Inverser membre à membre la relation ${}^t M J M = J$, en utilisant $J^{-1} = -J$ (Q1).

#### Solution

D'après Q4, $\det M = \pm 1 \neq 0$ : $M$ est inversible. En inversant les deux membres de ${}^t M J M = J$ :

$$M^{-1} J^{-1} ({}^t M)^{-1} = J^{-1}$$

avec $J^{-1} = -J$ (Q1), donc $-M^{-1} J ({}^t M)^{-1} = -J$, soit

$$M^{-1} J ({}^t M)^{-1} = J$$

Comme $({}^t M)^{-1} = {}^t(M^{-1})$, on obtient ${}^t(M^{-1}) J M^{-1} = J$, c'est-à-dire

$$\boxed{M^{-1} \in \mathrm{Sp}_{2n}}$$

### Q7
> [!INDICATION]
> Utiliser Q6 : $M^{-1}$ est symplectique, donc ${}^t(M^{-1}) J M^{-1} = J$. Inverser cette relation.

> [!INDICATION]
> Conclure en reconnaissant la définition appliquée à ${}^t M$.

#### Solution

D'après Q6, $M^{-1} \in \mathrm{Sp}_{2n}$, donc ${}^t(M^{-1}) J M^{-1} = J$. En inversant cette relation et avec $J^{-1} = -J$ :

$$M J^{-1} {}^t M = J^{-1}$$

$$-M J {}^t M = -J$$

$$M J {}^t M = J$$

Or $M = {}^t({}^t M)$, donc ${}^t({}^t M)\, J\, ({}^t M) = J$, ce qui prouve

$$\boxed{{}^t M \in \mathrm{Sp}_{2n}}$$

> [!METHODE]
> Q5 + Q6 + Q7 : $\mathrm{Sp}_{2n}$ est un sous-groupe de $G_{2n}$, stable aussi par transposée. On retiendra que $M \in \mathrm{Sp}_{2n} \iff M J {}^t M = J$ (mêmes relations « à droite »).

### Q8
> [!INDICATION]
> Calculer d'abord $J M$ par blocs, puis ${}^t M\, (J M)$.

> [!INDICATION]
> Identifier le résultat bloc à bloc avec $J = \begin{pmatrix} 0_n & -I_n \\ I_n & 0_n \end{pmatrix}$ ; remarquer que la quatrième équation est la transposée de la troisième.

#### Solution

Avec $M = \begin{pmatrix} A & B \\ C & D \end{pmatrix}$, on a ${}^t M = \begin{pmatrix} {}^t A & {}^t C \\ {}^t B & {}^t D \end{pmatrix}$ et

$$J M = \begin{pmatrix} -C & -D \\ A & B \end{pmatrix}$$

donc

$${}^t M J M = \begin{pmatrix} {}^t C A - {}^t A C & {}^t C B - {}^t A D \\ {}^t D A - {}^t B C & {}^t D B - {}^t B D \end{pmatrix}$$

La condition $M \in \mathrm{Sp}_{2n}$ équivaut à ${}^t M J M = J$, soit, bloc par bloc :

$${}^t A C = {}^t C A$$

$${}^t B D = {}^t D B$$

$${}^t A D - {}^t C B = I_n$$

les deux premières relations signifiant que ${}^t A C$ et ${}^t B D$ sont symétriques. Ainsi :

$$\boxed{M \in \mathrm{Sp}_{2n} \iff \begin{cases} {}^t A C \text{ et } {}^t B D \text{ symétriques} \\ {}^t A D - {}^t C B = I_n \end{cases}}$$

> [!METHODE]
> Cette caractérisation par blocs est le « moteur » de toute la suite : Q10, Q14, Q16 et Q17 l'utilisent toutes. Les symétries de ${}^t A C$ et ${}^t B D$ serviront d'astuces d'orthogonalité (Q15).

#### Compléments de cours — Partie I (groupes de matrices, calcul par blocs)

**Sous-groupe.** Une partie $H$ d'un groupe $G$ est un sous-groupe si elle est non vide et stable par produit et par inverse. Ici, Q5 (produit) et Q6 (inverse) montrent que $\mathrm{Sp}_{2n}$ est un sous-groupe de $G_{2n}$ ; Q7 ajoute la stabilité par transposée.

**Calcul par blocs.** Pour des matrices carrées de même taille découpées en $2 \times 2$ blocs, le produit se fait « comme pour les nombres » (formule rappelée dans l'énoncé), et le déterminant d'une matrice triangulaire par blocs vaut le produit des déterminants des blocs diagonaux : $\det \begin{pmatrix} A & B \\ 0 & D \end{pmatrix} = \det A \det D$.

**Transposée et inverse.** ${}^t(AB) = {}^t B\,{}^t A$, ${}^t(M^{-1}) = ({}^t M)^{-1}$, $\det({}^t M) = \det M$, $\det(M^{-1}) = 1/\det M$.

## Partie II — Centre de $\mathrm{Sp}_{2n}$

On cherche $Z = \{ M \in \mathrm{Sp}_{2n} \mid \forall N \in \mathrm{Sp}_{2n},\ MN = NM \}$. **Rappel de cours** : le centre d'un groupe est l'ensemble des éléments qui commutent avec **tout** le groupe ; pour montrer qu'un élément y appartient (ou en est exclu), il suffit souvent de le faire commuter avec quelques éléments bien choisis du groupe. On rappelle aussi que $(E_{ij})_{1 \leq i,j \leq n}$ est la base canonique de $M_n$, définie par $(E_{ij})_{kl} = \delta_{ik} \delta_{jl}$ : $A E_{ij}$ a pour $j$-ième colonne la $i$-ième colonne de $A$ (les autres nulles), et $E_{ij} A$ a pour $i$-ième ligne la $j$-ième ligne de $A$.

### Q9
> [!INDICATION]
> Vérifier d'abord que $\pm I_{2n} \in \mathrm{Sp}_{2n}$, puis qu'elles commutent avec tout $N \in \mathrm{Sp}_{2n}$.

#### Solution

Pour $M = \pm I_{2n}$ : ${}^t M J M = (\pm 1)^2 J = J$, donc $\pm I_{2n} \in \mathrm{Sp}_{2n}$. Ces matrices commutent avec toute matrice, donc en particulier avec tout $N \in \mathrm{Sp}_{2n}$. Ainsi

$$\boxed{\{-I_{2n}, I_{2n}\} \subset Z}$$

### Q10
> [!INDICATION]
> Remarquer que $L = \begin{pmatrix} I_n & I_n \\ 0_n & I_n \end{pmatrix}$ est la transposée d'un $K(\lambda)$ bien choisi : d'après Q2 et Q7, $L \in \mathrm{Sp}_{2n}$, et de même ${}^t L \in \mathrm{Sp}_{2n}$.

> [!INDICATION]
> Écrire $M L = L M$ et $M\,{}^t L = {}^t L\, M$ par blocs, et identifier les blocs.

> [!INDICATION]
> Pour l'inversibilité de $A$ : utiliser la caractérisation de Q8.

#### Solution

$L = {}^t K(-1)$ appartient à $\mathrm{Sp}_{2n}$ (Q2 et Q7) et ${}^t L = K(-1)$ aussi (Q2). Comme $M \in Z$, on a $M L = L M$ :

$$M L = \begin{pmatrix} A & A+B \\ C & C+D \end{pmatrix}$$

$$L M = \begin{pmatrix} A+C & B+D \\ C & D \end{pmatrix}$$

L'égalité donne $C = 0_n$ et $D = A$. De même, $M\,{}^t L = {}^t L\, M$ :

$$M\,{}^t L = \begin{pmatrix} A+B & B \\ A & A \end{pmatrix}$$

$${}^t L\, M = \begin{pmatrix} A & B \\ A & A+B \end{pmatrix}$$

d'où $B = 0_n$. Ainsi, avec $C = 0_n$ et $D = A$ :

$$M = \begin{pmatrix} A & 0_n \\ 0_n & A \end{pmatrix}$$

Enfin, la relation de Q8 ${}^t A D - {}^t C B = I_n$ se réduit à ${}^t A A = I_n$, donc $\det A = \pm 1 \neq 0$ :

$$\boxed{A \in G_n}$$

> [!METHODE]
> Pour aplatir une matrice du centre, on la fait commuter avec les symplectiques « triangulaires » $K(\lambda)$ et leurs transposées : les blocs non diagonaux s'annulent un par un.

### Q11
> [!INDICATION]
> $L_U \in \mathrm{Sp}_{2n}$ d'après Q3 ; écrire l'égalité $M L_U = L_U M$ avec $M = \begin{pmatrix} A & 0_n \\ 0_n & A \end{pmatrix}$ (Q10) et identifier les blocs diagonaux.

#### Solution

Pour $U \in G_n$, la matrice $L_U = \begin{pmatrix} U & 0_n \\ 0_n & {}^t U^{-1} \end{pmatrix}$ appartient à $\mathrm{Sp}_{2n}$ (Q3). Comme $M \in Z$, l'égalité $M L_U = L_U M$ s'écrit :

$$\begin{pmatrix} A U & 0_n \\ 0_n & A\, {}^t U^{-1} \end{pmatrix} = \begin{pmatrix} U A & 0_n \\ 0_n & {}^t U^{-1} A \end{pmatrix}$$

d'où, pour tout $U \in G_n$ :

$$\boxed{A U = U A}$$

### Q12
> [!INDICATION]
> Suivre l'indication de l'énoncé : pour tous $i, j$, la matrice $I_n + E_{ij}$ est inversible de déterminant $1$, donc appartient à $G_n$ et commute avec $A$ (Q11).

> [!INDICATION]
> En déduire $A E_{ij} = E_{ij} A$, puis comparer les coefficients $(k, l) = (i, j)$ et $(k, j)$ avec $k \neq i$.

> [!INDICATION]
> Conclure sur la valeur de $\lambda$ grâce à ${}^t A A = I_n$ (Q10, Q8).

#### Solution

Pour tous $i, j$, $I_n + E_{ij} \in G_n$ (déterminant $1$), donc par Q11 : $A E_{ij} = E_{ij} A$. Or $(A E_{ij})_{kl} = A_{ki} \delta_{lj}$ et $(E_{ij} A)_{kl} = \delta_{ki} A_{jl}$. L'égalité au coefficient $(i, j)$ donne $A_{ii} = A_{jj}$ ; au coefficient $(k, j)$ avec $k \neq i$, elle donne $A_{ki} = 0$ (pour $n = 1$, il n'y a pas de coefficient hors diagonale). Donc $A = \lambda I_n$. La relation ${}^t A A = I_n$ donne $\lambda^2 = 1$, soit $\lambda = \pm 1$. Ainsi $M = \pm I_{2n}$, et avec Q9 :

$$\boxed{Z = \{-I_{2n}, I_{2n}\}}$$

> [!PIEGE]
> « $A$ commute avec tout $G_n$ » ne saute pas aux yeux : c'est le passage par les $I_n + E_{ij}$ (inversibles, donc dans $G_n$) qui le rend calculable. Ne pas confondre « commute avec $I_n + E_{ij}$ » et « commute avec $E_{ij}$ » : c'est la première qui est donnée, la seconde s'en déduit.

#### Compléments de cours — Partie II (centre d'un groupe, base canonique)

**Centre.** $Z(G) = \{ g \in G \mid \forall h \in G,\ gh = hg \}$. Les scalaires $\pm I$ sont toujours dans le centre de $GL_n(\mathbb{R})$ ; la question est de montrer qu'aucune autre symplectique n'y est.

**Base canonique de $M_n$.** $(E_{ij})_{kl} = \delta_{ik}\delta_{jl}$ ; $A E_{ij}$ = matrice dont la $j$-ième colonne est la $i$-ième colonne de $A$ ; $E_{ij} A$ = matrice dont la $i$-ième ligne est la $j$-ième ligne de $A$. Comparer les coefficients de $A E_{ij} = E_{ij} A$ fait apparaître les diagonales égales et les hors-diagonales nulles.

**Matrices de transvection.** $I_n + E_{ij}$ ($i \neq j$) a déterminant $1$ : ce sont des transvections, inversibles, qui engendrent $SL_n(\mathbb{R})$.

## Partie III — Déterminant d'une matrice symplectique

On écrit $M = \begin{pmatrix} A & B \\ C & D \end{pmatrix} \in \mathrm{Sp}_{2n}$ et on veut $\det M = 1$ (Q4 a donné $\det M = \pm 1$). **Rappels de cours** : produit scalaire canonique de $E_n$ : $(U \mid V) = {}^t U V$ ; une matrice $S$ est symétrique si ${}^t S = S$, ce qui équivaut à $(S u \mid v) = (u \mid S v)$ ; une famille orthogonale de vecteurs non nuls est libre ; le déterminant d'une matrice triangulaire par blocs vaut le produit des déterminants des blocs diagonaux (rappelé dans l'énoncé) ; enfin $\lambda \mapsto \det(D - \lambda B)$ est un polynôme en $\lambda$ de degré au plus $n$, qui a au plus $n$ racines s'il n'est pas nul.

### Q13
> [!INDICATION]
> Calculer le produit $\begin{pmatrix} I_n & Q \\ 0_n & I_n \end{pmatrix} \begin{pmatrix} U & 0_n \\ V & W \end{pmatrix}$ par blocs, puis identifier bloc à bloc avec $\begin{pmatrix} A & B \\ C & D \end{pmatrix}$.

> [!INDICATION]
> Les deux blocs du bas s'identifient tout de suite ; l'inversibilité de $D$ permet ensuite de résoudre les deux blocs du haut.

#### Solution

Le produit par blocs vaut

$$\begin{pmatrix} I_n & Q \\ 0_n & I_n \end{pmatrix} \begin{pmatrix} U & 0_n \\ V & W \end{pmatrix} = \begin{pmatrix} U + QV & QW \\ V & W \end{pmatrix}$$

On choisit $V = C$ et $W = D$ ; comme $D$ est inversible, $Q = B D^{-1}$ réalise $QW = B$, puis $U = A - Q C = A - B D^{-1} C$ réalise $U + QV = A$. Ainsi :

$$Q = B D^{-1}$$

$$U = A - B D^{-1} C$$

$$V = C$$

$$W = D$$

et

$$M = \begin{pmatrix} I_n & B D^{-1} \\ 0_n & I_n \end{pmatrix} \begin{pmatrix} A - B D^{-1} C & 0_n \\ C & D \end{pmatrix}$$

> [!METHODE]
> C'est une décomposition « LU par blocs » : on factorise $M$ en un produit d'une triangulaire supérieure et d'une triangulaire inférieure par blocs, le pivot étant le bloc $D$.

### Q14
> [!INDICATION]
> D'après Q8, ${}^t B D$ est symétrique ; multiplier par $D^{-1}$ pour montrer que $B D^{-1}$ est symétrique.

> [!INDICATION]
> Par Q13 et le déterminant des matrices triangulaires par blocs : $\det M = \det U \det W$.

> [!INDICATION]
> Montrer que ${}^t U W = {}^t A D - {}^t C B$ (utiliser la symétrie de $B D^{-1}$), puis conclure avec Q8.

#### Solution

D'après Q8, ${}^t B D = {}^t D B$. En multipliant à droite par $D^{-1}$ : ${}^t B = {}^t D B D^{-1}$. Alors

$$\begin{aligned}
{}^t(B D^{-1}) &= ({}^t D)^{-1}\, {}^t B \\
&= B D^{-1}
\end{aligned}$$

donc $Q = B D^{-1}$ est symétrique.

D'après Q13 et le rappel sur le déterminant des matrices triangulaires par blocs :

$$\begin{aligned}
\det M &= \det\!\begin{pmatrix} I_n & Q \\ 0_n & I_n \end{pmatrix} \times \det\!\begin{pmatrix} U & 0_n \\ V & W \end{pmatrix} \\
&= 1 \times \det(U)\, \det(W)
\end{aligned}$$

Comme ${}^t Q = Q$ :

$$\begin{aligned}
{}^t U W &= {}^t\!\left(A - B D^{-1} C\right) D \\
&= \left({}^t A - {}^t C\, {}^t(B D^{-1})\right) D \\
&= {}^t A D - {}^t C B D^{-1} D
\end{aligned}$$

$$\begin{aligned}
{}^t U W &= {}^t A D - {}^t C B \\
&= I_n
\end{aligned}$$

d'après Q8. Par conséquent :

$$\begin{aligned}
\det M &= \det U \det D \\
&= \det({}^t U)\, \det W \\
&= \det({}^t U W) \\
&= \det({}^t A D - {}^t C B)
\end{aligned}$$

Or ${}^t A D - {}^t C B = I_n$ d'après Q8, donc :

$$\boxed{\det M = 1}$$

> [!METHODE]
> Le « complément de Schur » $U = A - B D^{-1} C$ vérifie ${}^t U D = {}^t A D - {}^t C B = I_n$ : c'est la relation de Q8 qui fait tout le travail.

### Q15
> [!INDICATION]
> De $(Q - s_i P) V_i = 0$, tirer $Q V_i = s_i P V_i$.

> [!INDICATION]
> Calculer $(P V_1 \mid Q V_2)$ de deux façons différentes en utilisant ${}^t P Q = {}^t Q P$, puis utiliser $s_1 \neq s_2$.

#### Solution

De $(Q - s_i P) V_i = 0$ vient $Q V_i = s_i P V_i$. Comme ${}^t P Q$ est symétrique, ${}^t P Q = {}^t Q P$, donc

$$\begin{aligned}
(P V_1 \mid Q V_2) &= {}^t(P V_1)\, Q V_2 \\
&= {}^t V_1\, {}^t P Q\, V_2 \\
&= {}^t V_1\, {}^t Q P\, V_2 \\
&= (Q V_1 \mid P V_2)
\end{aligned}$$

Or $(P V_1 \mid Q V_2) = s_2\, (P V_1 \mid P V_2)$ et $(Q V_1 \mid P V_2) = s_1\, (P V_1 \mid P V_2)$, d'où

$$(s_2 - s_1)\, (P V_1 \mid P V_2) = 0$$

Comme $s_1 \neq s_2$, on a $(P V_1 \mid P V_2) = 0$. Finalement :

$$(Q V_1 \mid Q V_2) = s_1 s_2\, (P V_1 \mid P V_2)$$

$$
\boxed{(Q V_1 \mid Q V_2) = 0}
$$

> [!METHODE]
> Astuce d'orthogonalité à retenir : si ${}^t P Q$ est symétrique, alors $(P u \mid Q v) = (Q u \mid P v)$ pour tous vecteurs $u, v$. Avec deux « valeurs propres » distinctes $s_1 \neq s_2$, elle force l'orthogonalité des images.

### Q16
> [!INDICATION]
> Évaluer la relation ${}^t A D - {}^t C B = I_n$ (Q8) en un vecteur $X$ de $\ker B \cap \ker D$.

#### Solution

Soit $X \in \ker B \cap \ker D$. D'après Q8, ${}^t A D - {}^t C B = I_n$, donc

$$\begin{aligned}
X &= I_n X \\
&= {}^t A (D X) - {}^t C (B X) \\
&= 0
\end{aligned}$$

$$
\boxed{\ker B \cap \ker D = \{0\}}
$$

### Q17
> [!INDICATION]
> De $(D - s_i B) V_i = 0$ vient $D V_i = s_i B V_i$ ; si $D V_i = 0$, utiliser $s_i \neq 0$ et Q16.

> [!INDICATION]
> Pour la liberté de $(D V_i)$ : appliquer Q15 deux à deux avec $P = B$ et $Q = D$ (vérifier que ${}^t B D$ est symétrique grâce à Q8).

#### Solution

On a $D V_i = s_i B V_i$. Si $D V_i = 0$, alors $B V_i = 0$ car $s_i \neq 0$, donc $V_i \in \ker B \cap \ker D = \{0\}$ (Q16), ce qui contredit $V_i \neq 0$. Donc, pour tout $i \in \{1, \dots, m\}$ :

$$D V_i \neq 0$$

Pour $i \neq k$, appliquons Q15 avec $P = B$, $Q = D$ (la matrice ${}^t B D$ est symétrique d'après Q8), les deux réels distincts $s_i, s_k$ et les vecteurs non nuls $V_i, V_k$, on a pour tous $i \neq k$ :

$$(D V_i \mid D V_k) = 0$$

La famille $(D V_1, \dots, D V_m)$ est donc orthogonale et formée de vecteurs non nuls : elle est libre.

> [!METHODE]
> Q15 est « faite pour » Q17 : les hypothèses $(D - s_i B) V_i = 0$ avec ${}^t B D$ symétrique donnent directement l'orthogonalité des $(D V_i)$. Une famille orthogonale de vecteurs non nuls est toujours libre.

### Q18
> [!INDICATION]
> Considérer le polynôme $p(\lambda) = \det(D - \lambda B)$, de degré au plus $n$. Que se passe-t-il si $p$ est le polynôme nul ?

> [!INDICATION]
> Si $p \equiv 0$, chaque réel $\lambda \neq 0$ fournit un vecteur non nul $V_\lambda$ tel que $(D - \lambda B) V_\lambda = 0$ ; en choisir $n+1$ distincts et appliquer Q17.

> [!INDICATION]
> Conclure : $p \neq 0$ admet au plus $n$ racines, donc il existe un réel $\lambda$ hors des racines.

#### Solution

Posons $p(\lambda) = \det(D - \lambda B) \in \mathbb{R}[\lambda]$ ; c'est un polynôme de degré au plus $n$. Montrons que $p$ n'est pas le polynôme nul. Sinon, pour tout réel $\lambda \neq 0$, la matrice $D - \lambda B$ est singulière : il existe $V_\lambda \neq 0$ tel que $(D - \lambda B) V_\lambda = 0$. Prenons alors $n+1$ réels non nuls deux à deux distincts $s_1, \dots, s_{n+1}$ et des vecteurs non nuls $V_1, \dots, V_{n+1}$ associés. D'après Q17, la famille $(D V_1, \dots, D V_{n+1})$ serait libre dans $E_n$, de dimension $n$ : c'est impossible. Donc $p \neq 0$.

Un polynôme non nul de degré au plus $n$ admet au plus $n$ racines réelles ; il existe donc un réel $\lambda$ tel que $p(\lambda) \neq 0$, c'est-à-dire tel que

$$\boxed{D - \lambda B \text{ soit inversible}}$$

> [!PIEGE]
> Ne pas oublier de justifier que $p$ n'est pas identiquement nul : c'est précisément Q17 qui borne à $n$ le nombre de « valeurs propres non nulles » possibles. Sans cette étape, on ne peut pas choisir $\lambda$.

### Q19
> [!INDICATION]
> Si $D$ est inversible, c'est Q14. Sinon, prendre $\lambda$ donné par Q18 et considérer $M' = K(\lambda) M$ : c'est encore une symplectique (Q2, Q5).

> [!INDICATION]
> Calculer les blocs de $M'$ : son bloc en bas à droite est $D - \lambda B$, inversible. Appliquer Q14 à $M'$ et conclure avec $\det K(\lambda) = 1$.

#### Solution

Si $D$ est inversible, Q14 donne $\det M = 1$. Sinon, soit $\lambda$ tel que $D - \lambda B$ soit inversible (Q18). La matrice $K(\lambda) = \begin{pmatrix} I_n & 0_n \\ -\lambda I_n & I_n \end{pmatrix}$ appartient à $\mathrm{Sp}_{2n}$ (Q2), donc $M' = K(\lambda) M \in \mathrm{Sp}_{2n}$ (Q5). Ses blocs sont

$$M' = \begin{pmatrix} A & B \\ C - \lambda A & D - \lambda B \end{pmatrix}$$

et son bloc en bas à droite, $D - \lambda B$, est inversible : Q14 appliquée à $M'$ donne $\det M' = 1$. Comme $\det K(\lambda) = 1$ (matrice triangulaire par blocs de diagonale $I_n, I_n$) :

$$
\det M = \det M'
$$

$$
\boxed{\forall M \in \mathrm{Sp}_{2n},\ \det M = 1}
$$

ce qui précise le résultat de Q4 (le déterminant vaut $+1$, pas seulement $\pm 1$).

> [!METHODE]
> Perturbation « à gauche » par $K(\lambda)$ : multiplier $M$ à gauche par $K(\lambda)$ remplace le bloc $C$ par $C - \lambda A$ et $D$ par $D - \lambda B$, sans changer $\det$ (car $\det K(\lambda) = 1$). C'est le ressort qui ramène le cas général au cas $D$ inversible.

#### Compléments de cours — Partie III (orthogonalité, familles libres, polynôme de déterminant)

**Produit scalaire et symétrie.** $(U \mid V) = {}^t U V$ sur $E_n$ ; $S$ symétrique $\iff$ $(S u \mid v) = (u \mid S v)$ pour tous $u, v$, ce qui se lit aussi ${}^t S = S$. L'astuce de Q15, $(P u \mid Q v) = (Q u \mid P v)$ dès que ${}^t P Q$ est symétrique, en découle par le calcul.

**Familles orthogonales.** Une famille de vecteurs deux à deux orthogonaux et tous non nuls est libre : si $\sum \lambda_i w_i = 0$, le produit scalaire avec $w_k$ donne $\lambda_k \lVert w_k \rVert^2 = 0$.

**Polynôme de déterminant.** Pour $B, D \in M_n$, $\lambda \mapsto \det(D - \lambda B)$ est un polynôme de degré $\leq n$ ; s'il n'est pas nul, il a au plus $n$ racines, et $D - \lambda B$ est inversible pour tout $\lambda$ hors de ces racines. Si $D - s B$ est singulière avec $s \neq 0$ et vecteur $V \neq 0$, on dit que $s$ est une « valeur propre » du couple $(D, B)$.

## Bilan

**Méthodes à retenir** :

- Calcul par blocs systématique avec $J$ : $J^2 = -I_{2n}$, ${}^t J = J^{-1} = -J$ ; vérification directe que $J$, $K(\lambda)$, $L_U$ sont symplectiques (Q1–Q3).
- Stabilité de $\mathrm{Sp}_{2n}$ : produit (Q5), inverse (Q6), transposée (Q7) ; c'est un sous-groupe de $G_{2n}$ ; $\det M = \pm 1$ par passage au déterminant (Q4).
- Caractérisation par blocs (Q8) : ${}^t A C$ et ${}^t B D$ symétriques, ${}^t A D - {}^t C B = I_n$. Cette relation sert dans toute la suite.
- Centre (Q9–Q12) : faire commuter $M$ avec des symplectiques simples ($L = {}^t K(-1)$, ${}^t L$, $L_U$) pour obtenir $M = \mathrm{diag}(A, A)$ avec $A$ central dans $G_n$ ; conclure avec les $I_n + E_{ij}$ et la base canonique : $A = \pm I_n$.
- Déterminant (Q13–Q19) : factorisation par blocs quand $D$ inversible, $\det M = \det({}^t A D - {}^t C B) = 1$ ; astuce d'orthogonalité de Q15 pour montrer que les $(D V_i)$ sont libres (Q17) ; polynôme $\det(D - \lambda B)$ non nul donc $\lambda$ tel que $D - \lambda B$ inversible (Q18) ; réduction au cas inversible par $M' = K(\lambda) M$ (Q19).

**Prérequis à revoir** : calcul matriciel par blocs (produit, transposée, déterminant triangulaire par blocs), sous-groupes et centre d'un groupe, base canonique de $M_n$ et lecture des coefficients, produit scalaire et familles orthogonales/libres, polynômes de déterminant et nombre de racines.

**Questions classiques transposables à d'autres sujets** : Q4 (contrainte de déterminant par passage au det), Q8 (caractérisation par blocs, utile en réduction), Q12 (matrices commutant avec tout $G_n$ : les scalaires), Q15 (astuce $(P u \mid Q v) = (Q u \mid P v)$), Q17–Q18 (orthogonalité des vecteurs propres de valeurs propres distinctes, borne par la dimension), Q19 (perturbation par une matrice de déterminant 1 pour se ramener à un cas inversible).

**Limites** : la source est une extraction de texte dont les symboles mathématiques ont été restitués (voir la revue) ; le sujet ne contient aucune figure ni application numérique, donc aucune valeur n'a été inventée.
