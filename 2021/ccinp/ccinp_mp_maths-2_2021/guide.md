# CCINP MP — Mathématiques 2 2021 · Corrigé guidé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | mistral-large-4 | high · vitesse non renseignée | non renseignée | — |

## Présentation du sujet

Un exercice d’orthogonalité et un problème centré sur la **décomposition de Dunford** : exemples de calcul (Q4–Q6, Q9, Q12), preuve de l’unicité par les questions de commutation (Q13–Q17), et non-continuité de $A\mapsto D$ par densité (Q18–Q20). Questions abordables : Q1, Q2, Q3, Q6, Q16. La difficulté principale est le calcul explicite de Q4/Q9/Q12.

---

# EXERCICE

### Q1

> [!INDICATION]
> Calculer $\mathrm{tr}({}^tAD)$ pour $D$ diagonale ; conclure sur les coefficients diagonaux de $A$.

#### Solution

$\langle A,D\rangle=\sum_i a_{ii}d_i$, nul pour tout $D$ ssi tous les $a_{ii}$ sont nuls : $D_n(\mathbb R)^\perp$ = matrices à diagonale nulle, de dimension $n^2-n$.

> [!PIEGE]
> Ne pas confondre avec les matrices de trace nulle (orthogonal de $I_n$ seul).

---

# PROBLÈME — Décomposition de Dunford

## Partie I

### Q2

> [!INDICATION]
> Cas diagonalisable / nilpotente. Pour le couple proposé, tester la commutation $DN=ND$.

#### Solution

$(A,0)$ si $A$ diagonalisable ; $(0,A)$ si $A$ nilpotente. Trigonalisable $\Rightarrow$ $\chi_A$ scindé. Le couple proposé pour $\begin{pmatrix}1&1\\0&2\end{pmatrix}$ ne convient pas : $DN\neq ND$ (et $A$ est ici diagonalisable, donc $(A,0)$).

### Q3

> [!INDICATION]
> Prendre une matrice dont $\chi_A$ n’est pas scindé sur $\mathbb R$.

#### Solution

La rotation $\begin{pmatrix}0&-1\\1&0\end{pmatrix}$ ($\chi=X^2+1$).

### Q4

> [!INDICATION]
> Développer $\det(XI-A)$ par la 2ᵉ colonne ; utiliser $\chi_D=\chi_A$ et $D$ diagonalisable.

#### Solution

$\chi_A=(X+1)^3$, donc $D=-I_3$ et $N=A+I_3=\begin{pmatrix}4&0&8\\3&0&6\\-2&0&-4\end{pmatrix}$ (vérifier $N^2=0$).

### Q5

> [!INDICATION]
> $\exp(D+N)=\exp(D)\exp(N)$ car $DN=ND$ ; $N^2=0$ donne $\exp(N)=I+N$.

#### Solution

$\exp(A)=e^{-1}(I_3+N)=e^{-1}\begin{pmatrix}5&0&8\\3&1&6\\-2&0&-3\end{pmatrix}$.

### Q6

> [!INDICATION]
> $X(X-1)$ annulateur de $A^2$ ; poser $D=A^2$, $N=A-A^2$ et vérifier les 4 propriétés ; conclure par unicité.

#### Solution

$N^2=0$ car $A^3=A^4=A^2$ ; $DN=ND=0$ ; donc $(D,N)=(A^2,A-A^2)$.

## Partie II

### Q7

> [!INDICATION]
> Calculer $\chi_A$ ; comparer $\dim\ker(u-2\mathrm{id})$ à la multiplicité de 2.

#### Solution

$\chi_A=(X-1)(X-2)^2$ ; $\dim\ker(u-2\mathrm{id})=1<2$ : non diagonalisable. $\mathbb R^3=\ker(u-\mathrm{id})\oplus\ker(u-2\mathrm{id})^2$ (dimensions).

### Q8

> [!INDICATION]
> Résoudre les noyaux ; choisir $e_3$ tel que $(A-2I)e_3=e_2$.

#### Solution

$e_1=(0,1,1)$, $e_2=(1,1,0)$, $e_3=(0,0,1)$ ; $B=\begin{pmatrix}1&0&0\\0&2&1\\0&0&2\end{pmatrix}$.

### Q9

> [!INDICATION]
> Dunford de $B$ évidente ; revenir à $A$ par $P$: $D=P\,\mathrm{diag}(1,2,2)\,P^{-1}$.

#### Solution

$D=\begin{pmatrix}2&0&0\\1&1&0\\1&-1&2\end{pmatrix}$, $N=\begin{pmatrix}1&-1&1\\1&-1&1\\0&0&0\end{pmatrix}$.

### Q10

> [!INDICATION]
> Décomposition en éléments simples de $\frac{1}{(X-1)(X-2)^2}$, puis identification.

#### Solution

$U=3-X$, $V=1$.

### Q11

> [!INDICATION]
> Bézout : $(X-1)U+(X-2)^2V=1$ donne $p+q=\mathrm{id}$ ; tester sur les deux sous-espaces.

#### Solution

$p=(u-2\mathrm{id})^2$, $q=(3\mathrm{id}-u)(u-\mathrm{id})$ ; $p$ projecteur sur $\ker(u-\mathrm{id})$ parallèlement à $\ker(u-2\mathrm{id})^2$, $q$ l’autre.

### Q12

> [!INDICATION]
> $d=p+2q$ s’exprime comme polynôme en $u$ ; développer.

#### Solution

$D=-A^2+4A-2I_3$, $N=A^2-3A+2I_3$.

## Partie III — Unicité

### Q13

> [!INDICATION]
> $u(v(x))=v(u(x))$ ; la restriction de $v$ à chaque $E_\lambda$ reste diagonalisable.

#### Solution

Base commune de diagonalisation en réunissant les bases des $E_{\lambda_i}(u)$.

### Q14

> [!INDICATION]
> Diagonalisables commutantes = simultanément diagonalisables.

#### Solution

$A-B$ diagonalisable dans la base commune.

### Q15

> [!INDICATION]
> Formule de Newton pour $(A-B)^{2n-1}$.

#### Solution

Chaque terme comporte $A^n$ ou $B^n$ : $A-B$ nilpotente.

### Q16

> [!INDICATION]
> Nilpotente = seule valeur propre 0 ; diagonalisable alors semblable à 0.

#### Solution

Seule la matrice nulle.

### Q17

> [!INDICATION]
> $D-D'=N'-N$ ; appliquer Q14, Q15, Q16.

#### Solution

$D-D'$ diagonalisable et nilpotente, donc nulle : unicité.

## Partie IV — Non-continuité

### Q18

> [!INDICATION]
> Contre-exemple à la stabilité par somme ; linéarité de $M\mapsto PMP^{-1}$.

#### Solution

$D$ n’est pas un sev (ex. $\begin{pmatrix}1&1\\0&0\end{pmatrix}+\begin{pmatrix}0&1\\0&1\end{pmatrix}$). La conjugaison est linéaire donc continue en dimension finie.

### Q19

> [!INDICATION]
> Les matrices à valeurs propres distinctes (discriminant non nul) forment un ouvert dense.

#### Solution

Elles sont diagonalisables : $D$ dense dans $M_n(\mathbb C)$.

### Q20

> [!INDICATION]
> $\phi=\mathrm{id}$ sur $D$ ; si $\phi$ continue, densité donne $\phi=\mathrm{id}$ partout — contredit par une matrice non diagonalisable.

#### Solution

$\phi$ n’est pas continue.

---

## Bilan

- **Dunford** : $A=D+N$, $D$ diagonalisable, $N$ nilpotente, $DN=ND$ ; $D,N$ polynômes en $A$ et $\chi_D=\chi_A$ — ces deux dernières propriétés permettent le calcul effectif (Q4).
- **Unicité** : repose sur « diagonalisables commutantes ⇒ différence diagonalisable » et « nilpotentes commutantes ⇒ différence nilpotente », et « diagonalisable + nilpotente = nulle ».
- **Topologie** : $D$ dense mais $\phi:A\mapsto D$ non continue (identité sur un dense, différente ailleurs).
