# Mines-Ponts PSI — Maths 2 2015 · Corrigé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | mistral-large-4 | high · vitesse non renseignée | non renseignée | — |

## Présentation du sujet

Seconde épreuve de mathématiques du concours Mines-Ponts, filière PSI, session 2015 (durée 3 h, calculatrice et ordinateur interdits). Le problème, « Matrices symplectiques », comporte trois parties et 19 questions.

Pour $n \in \mathbb{N}^*$, on pose $J = \begin{pmatrix} 0_n & -I_n \\ I_n & 0_n \end{pmatrix} \in M_{2n}(\mathbb{R})$ et $\mathrm{Sp}_{2n} = \{ M \in M_{2n}(\mathbb{R}) \mid {}^t M J M = J \}$.

- **Partie I (Q1–Q8)** : propriétés élémentaires de $J$, exemples de matrices symplectiques ($J$, $K(\lambda)$, $L_U$), $\mathrm{Sp}_{2n}$ est un groupe, $\det M = \pm 1$, puis caractérisation par blocs de la condition ${}^t M J M = J$.
- **Partie II (Q9–Q12)** : le centre de $\mathrm{Sp}_{2n}$ est réduit à $\{ \pm I_{2n} \}$ ; on sonde ce centre en faisant commuter une matrice $M$ du centre avec des symplectiques bien choisies ($L$, $L_U$).
- **Partie III (Q13–Q19)** : toute matrice symplectique est de déterminant $1$ ; cas où le bloc $D$ est inversible (factorisation de Q13), puis cas général grâce à la perturbation $D - \lambda B$ (Q16–Q18).

Notions mobilisées : calcul matriciel par blocs (formules rappelées dans l'énoncé), déterminant, produit scalaire $(U \mid V) = {}^t U V$ et orthogonalité dans $E_n$, familles libres, polynôme $\lambda \mapsto \det(D - \lambda B)$.

La source est une extraction de texte : les symboles mathématiques dégradés par l'OCR ont été restitués dans leur lecture standard (transposée ${}^t$, appartenance $\in$, intersection $\cap$, signe $-$, etc.) ; le sujet ne contient aucune figure.

## Partie I — Le groupe symplectique

### Q1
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

### Q2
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

### Q3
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

### Q4
#### Solution

Si $M \in \mathrm{Sp}_{2n}$, alors ${}^t M J M = J$. En prenant le déterminant des deux membres :

$$\det({}^t M)\, \det J\, \det M = \det J$$

soit $(\det M)^2 \det J = \det J$. Comme $J$ est inversible (Q1), $\det J \neq 0$, donc

$$(\det M)^2 = 1$$

$$
\boxed{\det M \in \{-1, +1\}}
$$

### Q5
#### Solution

Soient $M, N \in \mathrm{Sp}_{2n}$. Alors

$$\begin{aligned}
{}^t(MN)\, J\, (MN) &= {}^t N\, ({}^t M J M)\, N \\
&= {}^t N J N \\
&= J
\end{aligned}$$

donc $MN \in \mathrm{Sp}_{2n}$ : le produit de deux éléments de $\mathrm{Sp}_{2n}$ est dans $\mathrm{Sp}_{2n}$.

### Q6
#### Solution

D'après Q4, $\det M = \pm 1 \neq 0$ : $M$ est inversible. En inversant les deux membres de ${}^t M J M = J$ :

$$M^{-1} J^{-1} ({}^t M)^{-1} = J^{-1}$$

avec $J^{-1} = -J$ (Q1), donc $-M^{-1} J ({}^t M)^{-1} = -J$, soit

$$M^{-1} J ({}^t M)^{-1} = J$$

Comme $({}^t M)^{-1} = {}^t(M^{-1})$, on obtient ${}^t(M^{-1}) J M^{-1} = J$, c'est-à-dire

$$\boxed{M^{-1} \in \mathrm{Sp}_{2n}}$$

### Q7
#### Solution

D'après Q6, $M^{-1} \in \mathrm{Sp}_{2n}$, donc ${}^t(M^{-1}) J M^{-1} = J$. En inversant cette relation et avec $J^{-1} = -J$ :

$$M J^{-1} {}^t M = J^{-1}$$

$$-M J {}^t M = -J$$

$$M J {}^t M = J$$

Or $M = {}^t({}^t M)$, donc ${}^t({}^t M)\, J\, ({}^t M) = J$, ce qui prouve

$$\boxed{{}^t M \in \mathrm{Sp}_{2n}}$$

### Q8
#### Solution

Avec $M = \egin{pmatrix} A & B \\ C & D \end{pmatrix}$, on a ${}^t M = \begin{pmatrix} {}^t A & {}^t C \\ {}^t B & {}^t D \end{pmatrix}$ et

$$J M = \begin{pmatrix} -C & -D \\ A & B \end{pmatrix}$$

donc

$${}^t M J M = \begin{pmatrix} {}^t C A - {}^t A C & {}^t C B - {}^t A D \\ {}^t D A - {}^t B C & {}^t D B - {}^t B D \end{pmatrix}$$

La condition $M \in \mathrm{Sp}_{2n}$ équivaut à ${}^t M J M = J = \egin{pmatrix} 0_n & -I_n \\ I_n & 0_n \end{pmatrix}$, soit, bloc par bloc :

$${}^t A C = {}^t C A$$

$${}^t B D = {}^t D B$$

$${}^t A D - {}^t C B = I_n$$

les deux premières relations signifiant que ${}^t A C$ et ${}^t B D$ sont symétriques (la quatrième équation ${}^t D A - {}^t B C = I_n$ est la transposée de la troisième). Ainsi :

$$\boxed{M \in \mathrm{Sp}_{2n} \iff \begin{cases} {}^t A C \text{ et } {}^t B D \text{ symétriques} \\ {}^t A D - {}^t C B = I_n \end{cases}}$$

### Q9
#### Solution

Pour $M = \pm I_{2n}$ : ${}^t M J M = (\pm 1)^2 J = J$, donc $\pm I_{2n} \in \mathrm{Sp}_{2n}$. Ces matrices commutent avec toute matrice, donc en particulier avec tout $N \in \mathrm{Sp}_{2n}$. Ainsi

$$\boxed{\{-I_{2n}, I_{2n}\} \subset Z}$$

## Partie II — Centre de $\mathrm{Sp}_{2n}$

### Q10
#### Solution

La matrice $L = \egin{pmatrix} I_n & I_n \\ 0_n & I_n \end{pmatrix}$ est la transposée de $K(-1)$ (Q2), donc $L \in \mathrm{Sp}_{2n}$ (Q7) ; sa transposée ${}^t L = K(-1)$ est aussi dans $\mathrm{Sp}_{2n}$ (Q2). Comme $M \in Z$, on a $M L = L M$ :

$$M L = \begin{pmatrix} A & A+B \\ C & C+D \end{pmatrix}$$

$$L M = \begin{pmatrix} A+C & B+D \\ C & D \end{pmatrix}$$

L'égalité donne $C = 0_n$ et $D = A$. De même, $M\,{}^t L = {}^t L\, M$ :

$$M\,{}^t L = \begin{pmatrix} A+B & B \\ A & A \end{pmatrix}$$

$${}^t L\, M = \begin{pmatrix} A & B \\ A & A+B \end{pmatrix}$$

d'où $B = 0_n$. Ainsi, avec $C = 0_n$ et $D = A$ :

$$M = \begin{pmatrix} A & 0_n \\ 0_n & A \end{pmatrix}$$

Enfin, la relation de Q8 ${}^t A D - {}^t C B = I_n$ se réduit à ${}^t A A = I_n$, donc $\det A = \pm 1 \neq 0$ :

$$\boxed{A \in G_n}$$

### Q11
#### Solution

Pour $U \in G_n$, la matrice $L_U = \begin{pmatrix} U & 0_n \\ 0_n & {}^t U^{-1} \end{pmatrix}$ appartient à $\mathrm{Sp}_{2n}$ (Q3). Comme $M \in Z$ et $M = \begin{pmatrix} A & 0_n \\ 0_n & A \end{pmatrix}$ (Q10), l'égalité $M L_U = L_U M$ s'écrit :

$$\begin{pmatrix} A U & 0_n \\ 0_n & A\, {}^t U^{-1} \end{pmatrix} = \begin{pmatrix} U A & 0_n \\ 0_n & {}^t U^{-1} A \end{pmatrix}$$

d'où, pour tout $U \in G_n$ :

$$\boxed{A U = U A}$$

### Q12
#### Solution

Pour tous $i, j \in \{1, \dots, n\}$, la matrice $I_n + E_{ij}$ est inversible de déterminant $1$ (triangulaire inférieure ou supérieure de diagonale $1$), donc $I_n + E_{ij} \in G_n$. D'après Q11, $A$ commute avec $I_n + E_{ij}$, d'où, pour tous $i, j$ :

$$A E_{ij} = E_{ij} A$$

Or $(A E_{ij})_{kl} = A_{ki} \delta_{lj}$ et $(E_{ij} A)_{kl} = \delta_{ki} A_{jl}$. L'égalité au coefficient $(k, l) = (i, j)$ donne $A_{ii} = A_{jj}$ ; au coefficient $(k, j)$ avec $k \neq i$, elle donne $A_{ki} = 0$ (pour $n = 1$, il n'y a pas de coefficient hors diagonale). Donc $A = \lambda I_n$ avec $\lambda = A_{11}$. La relation ${}^t A A = I_n$ (Q10) donne $\lambda^2 = 1$, soit $\lambda = \pm 1$. Ainsi $M = \pm I_{2n}$, et avec Q9 :

$$\boxed{Z = \{-I_{2n}, I_{2n}\}}$$

## Partie III — Déterminant d'une matrice symplectique

On écrit $M = \begin{pmatrix} A & B \\ C & D \end{pmatrix} \in \mathrm{Sp}_{2n}$.

### Q13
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

### Q14
#### Solution

D'après Q8, ${}^t B D$ est symétrique : ${}^t B D = {}^t D B$. En multipliant à droite par $D^{-1}$ : ${}^t B = {}^t D B D^{-1}$. Alors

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

Comme ${}^t Q = Q$ (symétrie de $B D^{-1}$) :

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

### Q15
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

### Q16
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
#### Solution

On a $D V_i = s_i B V_i$. Si $D V_i = 0$, alors $B V_i = 0$ car $s_i \neq 0$, donc $V_i \in \ker B \cap \ker D = \{0\}$ (Q16), ce qui contredit $V_i \neq 0$. Donc, pour tout $i \in \{1, \dots, m\}$ :

$$D V_i \neq 0$$

Pour $i \neq k$, appliquons Q15 avec $P = B$, $Q = D$ (la matrice ${}^t B D$ est symétrique d'après Q8), les deux réels distincts $s_i, s_k$ et les vecteurs non nuls $V_i, V_k$, on a pour tous $i \neq k$ :

$$(D V_i \mid D V_k) = 0$$

La famille $(D V_1, \dots, D V_m)$ est donc orthogonale et formée de vecteurs non nuls : elle est libre.

### Q18
#### Solution

Posons $p(\lambda) = \det(D - \lambda B) \in \mathbb{R}[\lambda]$ ; c'est un polynôme de degré au plus $n$. Montrons que $p$ n'est pas le polynôme nul. Sinon, pour tout réel $\lambda \neq 0$, la matrice $D - \lambda B$ est singulière : il existe $V_\lambda \neq 0$ tel que $(D - \lambda B) V_\lambda = 0$. Prenons alors $n+1$ réels non nuls deux à deux distincts $s_1, \dots, s_{n+1}$ et des vecteurs non nuls $V_1, \dots, V_{n+1}$ associés. D'après Q17, la famille $(D V_1, \dots, D V_{n+1})$ serait libre dans $E_n$, de dimension $n$ : c'est impossible. Donc $p \neq 0$.

Un polynôme non nul de degré au plus $n$ admet au plus $n$ racines réelles ; il existe donc un réel $\lambda$ tel que $p(\lambda) \neq 0$, c'est-à-dire tel que

$$\boxed{D - \lambda B \text{ soit inversible}}$$

### Q19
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

## Bilan

- **Partie I** : $J^2 = -I_{2n}$, ${}^t J = J^{-1} = -J$ ; exemples fondamentaux $J$, $K(\lambda) = \begin{pmatrix} I_n & 0_n \\ -\lambda I_n & I_n \end{pmatrix}$, $L_U = \begin{pmatrix} U & 0_n \\ 0_n & {}^t U^{-1} \end{pmatrix}$ ; $\mathrm{Sp}_{2n}$ est stable par produit, inverse et transposée (c'est un sous-groupe de $G_{2n}$) ; $\det M = \pm 1$ ; caractérisation par blocs : ${}^t A C$ et ${}^t B D$ symétriques, ${}^t A D - {}^t C B = I_n$.
- **Partie II** : pour déterminer le centre, on fait commuter $M$ avec des symplectiques simples ($L = {}^t K(-1)$ et ${}^t L$, puis les $L_U$) ; on obtient $M = \begin{pmatrix} A & 0_n \\ 0_n & A \end{pmatrix}$ avec $A$ commutant avec tout $G_n$, donc avec les $I_n + E_{ij}$, d'où $A = \pm I_n$ et $Z = \{\pm I_{2n}\}$.
- **Partie III** : si $D$ inversible, la factorisation de Q13 donne $\det M = \det({}^t A D - {}^t C B) = 1$ ; sinon, l'astuce d'orthogonalité de Q15 appliquée à $P = B$, $Q = D$ montre que les $(D V_i)$ sont orthogonaux donc libres, ce qui borne à $n$ le nombre de racines non nulles de $\det(D - \lambda B)$ ; ce polynôme n'est donc pas nul et on choisit $\lambda$ tel que $D - \lambda B$ inversible, puis on applique le cas inversible à $K(\lambda) M$.
- **Méthodes à retenir** : calcul direct par blocs avec $J$ ; passer au déterminant dans ${}^t M J M = J$ ; sonder un centre par des éléments simples du groupe ; astuce $(P u \mid Q v) = (Q u \mid P v)$ dès que ${}^t P Q$ est symétrique ; perturbation $D - \lambda B$ et polynôme de déterminant pour se ramener au cas d'un bloc inversible.
