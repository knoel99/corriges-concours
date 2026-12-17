# Centrale-Supélec TSI — Maths 2 2019 · Corrigé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | GPT-6.2 Astra | max · vitesse non renseignée | non renseignée | — |

## Présentation du sujet

L'épreuve dure 4 heures, calculatrices autorisées. Les 48 questions portent sur les matrices compagnons, les matrices symétriques positives, le produit de Kronecker et son application aux états de Werner. On prend pour convention $\chi_A(X)=\det(XI-A)$. Pour une matrice symétrique, « positive » est entendu au sens large : sa forme quadratique peut s'annuler sur un vecteur non nul.

## Partie I — Matrices compagnons

**I.A — Étude d’un premier exemple**

### Q1
#### Solution

En développant suivant la première ligne,
$$
\begin{aligned}
\chi_A(X)&=\det\begin{pmatrix}X&0&2\\-1&X&-1\\0&-1&X-2\end{pmatrix}\\
&=X\bigl(X(X-2)-1\bigr)+2\\
&=X^3-2X^2-X+2.
\end{aligned}
$$
Ainsi,
$$\boxed{\chi_A(X)=(X+1)(X-1)(X-2)}$$

### Q2
#### Solution

Les trois racines $-1,1,2$ sont réelles et distinctes : **$A$ est diagonalisable sur $\mathbb R$**. Pour chercher un vecteur propre $(x,y,1)^\top$ associé à $\lambda$, les deux dernières lignes imposent $y=\lambda-2$ et $x=\lambda y-1$. Les trois colonnes ainsi obtenues vérifient aussi la première ligne. Prenons
$$D=\operatorname{diag}(-1,1,2),$$
$$P=\begin{pmatrix}2&-2&-1\\-3&-1&0\\1&1&1\end{pmatrix}.$$
Les colonnes de $P$, associées à des valeurs propres distinctes, sont indépendantes. Comme $AP=PD$, on a **$A=PDP^{-1}$**.

**I.B — Étude d’un second exemple**

### Q3
#### Solution

Le développement de $\det(XI_3-B)$ suivant la première ligne donne
$$
\begin{aligned}
\chi_B(X)&=X\bigl(X(X-3)+3\bigr)-1\\
&=(X-1)^3.
\end{aligned}
$$
La seule valeur propre est $1$. L'équation $(B-I_3)(x,y,z)^\top=0$ impose $x=z$ et $y=-2z$, ce qui satisfait aussi l'équation de la deuxième ligne. **Une base de l'unique espace propre est $(v_1)$**, avec $v_1=(1,-2,1)^\top$.

### Q4
#### Solution

L'unique espace propre est de dimension $1<3$ : **$B$ n'est pas diagonalisable**. En revanche, son polynôme caractéristique étant scindé sur $\mathbb R$, **$B$ est trigonalisable sur $\mathbb R$**.

### Q5
#### Solution

L'image de $(x,y,0)^\top$ par $B-I_3$ est $(-x,x-y,y)^\top$. Pour obtenir $v_1$, il faut $x=-1$ et $y=1$, qui donnent bien $x-y=-2$. Ainsi
$$\boxed{v_2=(-1,1,0)^\top}$$

### Q6
#### Solution

Il faut maintenant $(-z,z-t,t)^\top=v_2$. La première et la dernière coordonnées donnent $z=1$ et $t=0$ ; la deuxième vaut bien $1$. Donc
$$\boxed{v_3=(1,0,0)^\top}$$

### Q7
#### Solution

Prenons pour colonnes $v_1,v_2,v_3$ :
$$R=\begin{pmatrix}1&-1&1\\-2&1&0\\1&0&0\end{pmatrix}.$$
Son déterminant vaut $-1$. Les relations $Bv_1=v_1$, $Bv_2=v_1+v_2$ et $Bv_3=v_2+v_3$ donnent $BR=RT$. Par conséquent,
$$\boxed{B=RTR^{-1}}$$

**I.C — Cas général**

### Q8
#### Solution

Notons $F(a_1,\ldots,a_p)$ le polynôme caractéristique de $C(a_1,\ldots,a_p)$. Pour $p=1$, il vaut $X-a_1$. Pour $p\ge2$, développons $\det(XI_p-C)$ suivant la première ligne. Le mineur du terme $X$ est $F(a_2,\ldots,a_p)$. Celui du terme $-a_1$ est triangulaire supérieur de diagonale $-1$ ; son déterminant $(-1)^{p-1}$ compense le signe $(-1)^{1+p}$ du cofacteur. Ainsi
$$F(a_1,\ldots,a_p)=X F(a_2,\ldots,a_p)-a_1.$$
En appliquant l'hypothèse de récurrence au $(p-1)$-uplet $(a_2,\ldots,a_p)$, on obtient la formule au rang $p$ :
$$\boxed{\chi_C(X)=X^p-\sum_{j=1}^p a_j X^{j-1}}$$

### Q9
#### Solution

Pour $p\ge2$, dans $C-\lambda I_p$, les lignes $2$ à $p$ et les colonnes $1$ à $p-1$ forment une matrice triangulaire supérieure de diagonale $1$. Son déterminant vaut $1$, donc **$\operatorname{rg}(C-\lambda I_p)\ge p-1$**. Cette borne est immédiate pour $p=1$. Si $\lambda$ est valeur propre, la matrice n'est pas inversible : son rang vaut exactement $p-1$. Par le théorème du rang, **l'espace propre est de dimension $1$**.

### Q10
#### Solution

Si $C$ est diagonalisable sur $\mathbb R$, ses espaces propres ont pour somme directe $\mathbb R^p$. Chacun étant une droite, il faut $p$ valeurs propres réelles distinctes. Réciproquement, si $\chi_C$ a $p$ racines réelles distinctes, un vecteur propre par racine donne une base propre. Ainsi **$C$ est diagonalisable sur $\mathbb R$ si et seulement si $\chi_C$ est scindé à racines simples sur $\mathbb R$**.

**I.D — Réalisation d’un polynôme caractéristique**

### Q11
#### Solution

Écrivons $P(X)=X^p+\sum_{j=1}^p c_j X^{j-1}$. D'après Q8, l'égalité $P=\chi_C$ équivaut, par identification des coefficients, à
$$\boxed{a_j=-c_j\quad(1\le j\le p)}$$
Cette prescription donne l'existence et l'unicité du $p$-uplet.

### Q12
#### Solution

Le déterminant $\det(XI_p-A)$ est unitaire de degré $p$, avec $p\ge1$ selon les conventions du sujet. Réciproquement, Q11 réalise tout tel polynôme par une matrice compagnon. La condition nécessaire et suffisante est : **$Q$ est unitaire de degré au moins $1$**.

## Partie II — Matrices symétriques positives

**II.A — Combinaisons positives et transposition**

### Q13
#### Solution

La matrice $\lambda A+\mu B$ est symétrique. Pour toute colonne réelle $X$,
$$X^\top(\lambda A+\mu B)X=\lambda X^\top A X+\mu X^\top B X.$$
Les deux termes sont positifs ou nuls puisque les poids le sont. **$\lambda A+\mu B$ est symétrique positive.**

### Q14
#### Solution

Puisque $A$ est symétrique, $A^\top=A$. **Sa transposée est donc symétrique positive.**

**II.B — Valeurs propres d’une matrice symétrique positive**

### Q15
#### Solution

Par le théorème spectral réel, $A$ admet une base orthonormée de vecteurs propres. La matrice $P$ de ces colonnes est orthogonale et, en notant $\lambda_i$ les valeurs propres correspondantes,
$$\boxed{A=P\operatorname{diag}(\lambda_1,\ldots,\lambda_n)P^\top}$$

### Q16
#### Solution

En multipliant $AX_i=\lambda_i X_i$ à gauche par $X_i^\top$, on obtient $X_i^\top A X_i=\lambda_i X_i^\top X_i$, soit
$$\boxed{\lambda_i\lVert X_i\rVert^2=X_i^\top A X_i}$$

### Q17
#### Solution

Le second membre de Q16 est positif ou nul par positivité de $A$. Comme $X_i\ne0$, sa norme au carré est strictement positive. Ainsi **$\lambda_i\ge0$ pour tout $i$**.

### Q18
#### Solution

L'invariance de la trace et du déterminant par similitude donne $a+c=\lambda_1+\lambda_2$ et $ac-b^2=\lambda_1\lambda_2$. Les deux valeurs propres étant positives ou nulles, **$a+c\ge0$ et $ac-b^2\ge0$**.

**II.C — Réciproque**

### Q19
#### Solution

En posant $X'=P^\top X$ et $D=\operatorname{diag}(\lambda_1,\ldots,\lambda_n)$, on obtient
$$
\begin{aligned}
X^\top A X&=(P^\top X)^\top D(P^\top X)\\
&=(X')^\top D X'\\
&=\sum_{i=1}^n\lambda_i(x'_i)^2.
\end{aligned}
$$

### Q20
#### Solution

Chaque terme de la somme de Q19 est positif ou nul. Ainsi $X^\top A X\ge0$ pour tout $X$. La symétrie étant supposée, **$A$ est symétrique positive**.

### Q21
#### Solution

Q17 donne la nécessité et Q20 la suffisance. **Une matrice symétrique réelle est positive si et seulement si toutes ses valeurs propres sont positives ou nulles.**

**II.D — Factorisation**

### Q22
#### Solution

La matrice $A=B^\top B$ est symétrique par transposition du produit. Pour tout $X$,
$$X^\top A X=\lVert BX\rVert^2\ge0.$$
Donc **$A$ est symétrique positive**, même si $B$ est rectangulaire.

### Q23
#### Solution

Écrivons $A=PDP^\top$ comme en Q15. Comme les $\lambda_i$ sont positifs ou nuls, on peut poser $S=\operatorname{diag}(\sqrt{\lambda_1},\ldots,\sqrt{\lambda_n})$. Alors $S^\top S=D$. En prenant **$B=SP^\top$**, matrice carrée d'ordre $n$, il vient
$$
\begin{aligned}
B^\top B&=PS^\top S P^\top\\
&=A.
\end{aligned}
$$

## Partie III — Produits de Kronecker

**III.A — Un exemple**

### Q24
#### Solution

Les quatre blocs de $A\otimes B$ sont, ligne par ligne, $B,2B,2B,4B$. Les deux blocs de la colonne $X\otimes Y$ sont $Y$ et $2Y$. On obtient
$$A\otimes B=\begin{pmatrix}1&-1&2&-2\\-1&1&-2&2\\2&-2&4&-4\\-2&2&-4&4\end{pmatrix},$$
$$X\otimes Y=\begin{pmatrix}1\\-1\\2\\-2\end{pmatrix}.$$

### Q25
#### Solution

Les blocs diagonaux sont symétriques et les deux blocs hors diagonale sont transposés l'un de l'autre, car ils valent tous deux $2B$ avec $B$ symétrique. Ainsi $A\otimes B$ est réelle symétrique et **diagonalisable par le théorème spectral**.

### Q26
#### Solution

On trouve $AX=(5,10)^\top=5X$ et $BY=(2,-2)^\top=2Y$. Pour $Z=X\otimes Y$, la matrice de Q24 donne
$$
\begin{aligned}
(A\otimes B)Z&=(10,-10,20,-20)^\top\\
&=10Z.
\end{aligned}
$$
Les trois colonnes sont non nulles : **les valeurs propres associées sont respectivement $5$, $2$ et $10$**.

**III.B — Propriétés du produit de Kronecker**

### Q27
#### Solution

En taille $2$, pour $i,j\in\{1,2\}$, le bloc $(i,j)$ du membre de gauche est $(\alpha a_{ij}+a'_{ij})B$. Il vaut $\alpha a_{ij}B+a'_{ij}B$, bloc de même position à droite. D'où
$$\boxed{(\alpha A+A')\otimes B=\alpha(A\otimes B)+A'\otimes B}$$

### Q28
#### Solution

Le bloc $(i,j)$ du produit transposé provient du bloc $(j,i)$ et vaut $(a_{ji}B)^\top=a_{ji}B^\top$. C'est le bloc $(i,j)$ de $A^\top\otimes B^\top$. Ainsi
$$\boxed{(A\otimes B)^\top=A^\top\otimes B^\top}$$
En particulier, **le produit de Kronecker de deux matrices symétriques est symétrique**.

### Q29
#### Solution

Les blocs diagonaux sont $a_{11}B$ et $a_{22}B$ en taille $2$. La trace est la somme de leurs traces, soit $(a_{11}+a_{22})\operatorname{tr}(B)$. Plus généralement, la somme porte sur tous les blocs $a_{ii}B$, d'où
$$\boxed{\operatorname{tr}(A\otimes B)=\operatorname{tr}(A)\operatorname{tr}(B)}$$

**III.C — Vecteurs propres et positivité**

### Q30
#### Solution

Par (III.3) et bilinéarité,
$$
\begin{aligned}
(A\otimes B)(X\otimes Y)&=(AX)\otimes(BY)\\
&=(\lambda\mu)(X\otimes Y).
\end{aligned}
$$
Comme $X$ et $Y$ ont chacun une composante non nulle, le produit de ces deux composantes est une composante non nulle de $X\otimes Y$. **$X\otimes Y$ est donc vecteur propre pour la valeur propre $\lambda\mu$.**

### Q31
#### Solution

Par Q23, écrivons $A=U^\top U$ et $B=V^\top V$. Alors, par (III.3) et Q28,
$$
\begin{aligned}
A\otimes B&=(U^\top\otimes V^\top)(U\otimes V)\\
&=(U\otimes V)^\top(U\otimes V).
\end{aligned}
$$
Q22 montre que **$A\otimes B$ est symétrique positive d'ordre $n^2$**.

**III.D — Base canonique et transposition partielle**

### Q32
#### Solution

Le seul bloc non nul est le bloc $(i,j)$, égal à $E_{k,l}^{(2)}$. En particulier, **$E_{1,2}^{(2)}\otimes E_{2,1}^{(2)}=E_{2,3}^{(4)}$**. En posant $F_{rs}=E_{r,s}^{(4)}$, les seize résultats sont :

| $(i,j)$ / $(k,l)$ | $(1,1)$ | $(1,2)$ | $(2,1)$ | $(2,2)$ |
|---|---|---|---|---|
| $(1,1)$ | $F_{11}$ | $F_{12}$ | $F_{21}$ | $F_{22}$ |
| $(1,2)$ | $F_{13}$ | $F_{14}$ | $F_{23}$ | $F_{24}$ |
| $(2,1)$ | $F_{31}$ | $F_{32}$ | $F_{41}$ | $F_{42}$ |
| $(2,2)$ | $F_{33}$ | $F_{34}$ | $F_{43}$ | $F_{44}$ |

### Q33
#### Solution

Pour $1\le i,j,k,l\le n$, le $1$ est en ligne $k$ et colonne $l$ du bloc $(i,j)$, tous les autres coefficients étant nuls. Donc
$$\boxed{E_{i,j}^{(n)}\otimes E_{k,l}^{(n)}=E_{n(i-1)+k,\,n(j-1)+l}^{(n^2)}}$$

### Q34
#### Solution

Notons $E_{ij}=E_{i,j}^{(n)}$. Développons $A=\sum_{i,j}a_{ij}E_{ij}$ et $B=\sum_{k,l}b_{kl}E_{kl}$. Par bilinéarité du produit, linéarité de $\tau_2$ et définition sur la base,
$$
\begin{aligned}
\tau_2(A\otimes B)&=\sum_{i,j,k,l}a_{ij}b_{kl}\,E_{ij}\otimes E_{lk}\\
&=A\otimes B^\top.
\end{aligned}
$$

**III.E — Application aux entiers algébriques**

### Q35
#### Solution

Pour $\alpha\in\mathbb Z$, le polynôme **$X-\alpha$** est unitaire, à coefficients entiers et s'annule en $\alpha$. Donc $\alpha$ est un entier algébrique.

### Q36
#### Solution

**$\mathrm i$ est racine de $X^2+1$ et $\sqrt2$ est racine de $X^2-2$.** Ces deux polynômes sont unitaires à coefficients entiers.

### Q37
#### Solution

Comme $(2\varphi-1)^2=5$, on obtient $\varphi^2-\varphi-1=0$. Le polynôme **$X^2-X-1$** étant unitaire à coefficients entiers, $\varphi$ est un entier algébrique.

### Q38
#### Solution

Soient $P,Q\in\mathbb Z[X]$ unitaires s'annulant respectivement en $\alpha,\beta$. Les matrices compagnons $U,V$ associées par Q11 ont des coefficients entiers. Sur $\mathbb C$, elles ont respectivement pour valeurs propres $\alpha,\beta$. Le calcul de Q30 reste valable pour des colonnes complexes, les identités de produit étant les mêmes sur $\mathbb C$. Ainsi $\alpha\beta$ est valeur propre de $U\otimes V$. Cette dernière matrice est à coefficients entiers ; son polynôme caractéristique est donc unitaire à coefficients entiers et s'annule en $\alpha\beta$. **Le produit $\alpha\beta$ est un entier algébrique.**

## Partie IV — États quantiques de Werner

On note $\mathcal Q_N$ l'ensemble des matrices symétriques positives d'ordre $N$ et de trace $1$.

### Q39
#### Solution

Pour $0\le t\le1$, les poids $t$ et $1-t$ sont positifs ou nuls. Par Q13, $tA+(1-t)B$ est symétrique positive. Par linéarité, sa trace vaut $t+(1-t)=1$. Ainsi **$\mathcal Q_N$ est convexe**.

### Q40
#### Solution

Chaque $A_i\otimes B_i$ est symétrique positive par Q31 et de trace $1$ par Q29. La somme pondérée est symétrique positive par Q13 appliquée successivement ; sa trace vaut $\sum_{i=1}^m p_i=1$. Par conséquent,
$$\boxed{\sum_{i=1}^m p_i A_i\otimes B_i\in\mathcal Q_{n^2}}$$

### Q41
#### Solution

Soit $C=\sum_i p_i A_i\otimes B_i$ une décomposition séparable. Par Q34 et par symétrie des $B_i$,
$$
\begin{aligned}
\tau_2(C)&=\sum_i p_i A_i\otimes B_i^\top\\
&=C.
\end{aligned}
$$
Comme $C$ est un état, **$\tau_2(C)$ est symétrique positive**.

### Q42
#### Solution

Posons $r_i=E_{1,i}^{(1,n)}$. En développant le produit de la colonne $\Psi^\top$ par la ligne $\Psi$ et en appliquant (III.3), on trouve
$$\Psi^\top\Psi=\frac1n\sum_{i,j=1}^n (r_i^\top r_j)\otimes(r_i^\top r_j).$$
Comme $r_i^\top r_j=E_{i,j}^{(n)}$, il vient
$$\boxed{\Psi^\top\Psi=\frac1n\sum_{i,j=1}^n E_{i,j}^{(n)}\otimes E_{i,j}^{(n)}}$$

### Q43
#### Solution

Q22 appliquée à la matrice ligne $\Psi$ donne la symétrie et la positivité. Par Q29 et Q42,
$$
\begin{aligned}
\operatorname{tr}(\Psi^\top\Psi)&=\frac1n\sum_{i,j=1}^n\bigl(\operatorname{tr} E_{i,j}^{(n)}\bigr)^2\\
&=1,
\end{aligned}
$$
puisque seuls les $n$ termes $i=j$ contribuent, chacun pour $1$ dans la somme. Donc **$\Psi^\top\Psi\in\mathcal Q_{n^2}$**.

### Q44
#### Solution

Pour $n=2$, on a $\Psi=\frac1{\sqrt2}\begin{pmatrix}1&0&0&1\end{pmatrix}$. D'où
$$\Psi^\top\Psi=\frac12\begin{pmatrix}1&0&0&1\\0&0&0&0\\0&0&0&0\\1&0&0&1\end{pmatrix}.$$

### Q45
#### Solution

La matrice $I_4/4$ est symétrique positive et de trace $1$. Comme $\Psi^\top\Psi$ est aussi un état, Q39 appliquée aux poids $p$ et $1-p$ montre que **$W_p\in\mathcal Q_4$**.

### Q46
#### Solution

En ajoutant $(1-p)/4$ aux coefficients diagonaux de $p\Psi^\top\Psi$ dans Q44, on obtient
$$W_p=\frac14\begin{pmatrix}1+p&0&0&2p\\0&1-p&0&0\\0&0&1-p&0\\2p&0&0&1+p\end{pmatrix}.$$

### Q47
#### Solution

D'après Q34, $\tau_2$ transpose chacun des quatre blocs de taille $2$ sans changer sa place. Ainsi
$$\tau_2(W_p)=\frac14\begin{pmatrix}1+p&0&0&0\\0&1-p&2p&0\\0&2p&1-p&0\\0&0&0&1+p\end{pmatrix}.$$
Dans la base canonique de $\mathbb R^4$, les vecteurs $e_1,e_4,e_2+e_3$ sont propres pour **$(1+p)/4$** et $e_2-e_3$ pour **$(1-3p)/4$**. Ces vecteurs forment une base. Les multiplicités sont donc respectivement $3$ et $1$ pour $p>0$ ; pour $p=0$, la seule valeur propre est $1/4$, de multiplicité $4$.

### Q48
#### Solution

Pour $p>1/3$, la valeur propre $(1-3p)/4$ est strictement négative. Q21 montre que $\tau_2(W_p)$ n'est pas positive. Par contraposée de Q41, $W_p$ n'est pas séparable. Un intervalle qui convient est donc
$$\boxed{I=\left]\frac13,1\right]}$$

## Bilan

Les matrices compagnons réalisent tous les polynômes unitaires de degré non nul. La factorisation $B^\top B$ caractérise la positivité symétrique et montre sa conservation par produit de Kronecker. En revanche, la transposition du seul second facteur peut faire apparaître une valeur propre négative : pour les états de Werner, elle détecte ainsi la non-séparabilité dès que $p>1/3$.
