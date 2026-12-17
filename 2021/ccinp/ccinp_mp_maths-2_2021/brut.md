# CCINP MP — Mathématiques 2 2021 · Corrigé brut

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | mistral-large-4 | high · vitesse non renseignée | non renseignée | — |

Épreuve de 4 heures, calculatrice interdite. Un exercice et un problème sur la décomposition de Dunford.

---

# EXERCICE

### Q1

Pour $A=(a_{ij})$ et $D=\mathrm{diag}(d_1,\dots,d_n)$ : $\langle A,D\rangle=\mathrm{tr}({}^tAD)=\sum_{i=1}^n a_{ii}d_i$. Ceci est nul pour tout $D\in D_n(\mathbb R)$ si et seulement si $a_{ii}=0$ pour tout $i$ :
$$\boxed{D_n(\mathbb R)^\perp=\{A\in M_n(\mathbb R)\;:\;\forall i,\ a_{ii}=0\}\quad\text{(matrices à diagonale nulle)},\qquad \dim D_n(\mathbb R)^\perp=n^2-n.}$$

---

# PROBLÈME — Décomposition de Dunford

## Partie I — Exemples

### Q2

- Si $A$ est diagonalisable : $\boxed{(D,N)=(A,0)}$.
- Si $A$ est nilpotente : $\boxed{(D,N)=(0,A)}$.
- Si $A$ est trigonalisable, $\chi_A$ est scindé sur $\mathbb K$, donc le théorème s’applique : $A$ admet une décomposition de Dunford.

Pour $A=\begin{pmatrix}1&1\\0&2\end{pmatrix}$ et le couple proposé $D=\begin{pmatrix}1&0\\0&2\end{pmatrix}$, $N=\begin{pmatrix}0&1\\0&0\end{pmatrix}$ : on a bien $A=D+N$, $D$ diagonalisable, $N$ nilpotente, **mais $DN\neq ND$** ($DN=\begin{pmatrix}0&1\\0&0\end{pmatrix}$, $ND=\begin{pmatrix}0&2\\0&0\end{pmatrix}$). De plus $\chi_A=(X-1)(X-2)$ est scindé simple, donc $A$ est diagonalisable et sa décomposition est $(A,0)$. **Le couple proposé n’est pas la décomposition de Dunford de $A$.**

### Q3

Toute matrice de $M_2(\mathbb R)$ dont le polynôme caractéristique n’est pas scindé sur $\mathbb R$ ne admet pas de décomposition de Dunford dans $M_2(\mathbb R)$. Exemple : la rotation $\boxed{A=\begin{pmatrix}0&-1\\1&0\end{pmatrix}}$, de polynôme caractéristique $X^2+1$.

### Q4

$$A=\begin{pmatrix}3&0&8\\3&-1&6\\-2&0&-5\end{pmatrix}.$$
En développant par rapport à la deuxième colonne :
$$\chi_A(X)=(X+1)\bigl[(X-3)(X+5)+16\bigr]=(X+1)(X+1)^2=\boxed{(X+1)^3}.$$
Comme $\chi_D=\chi_A$, la seule valeur propre de $D$ est $-1$, et $D$ diagonalisable force $D=-I_3$. Alors $N=A-D=A+I_3$ :
$$\boxed{(D,N)=\Bigl(-I_3,\;\begin{pmatrix}4&0&8\\3&0&6\\-2&0&-4\end{pmatrix}\Bigr).}$$
On vérifie que $N^2=0$ (nilpotente) et que $D=-I_3$ commute avec $N$.

### Q5

$D$ et $N$ commutent, donc $\exp(A)=\exp(D+N)=\exp(D)\exp(N)$. Avec $D=-I_3$ : $\exp(D)=e^{-1}I_3$. Avec $N^2=0$ : $\exp(N)=I_3+N$. Donc
$$\boxed{\exp(A)=e^{-1}(I_3+N)=e^{-1}\begin{pmatrix}5&0&8\\3&1&6\\-2&0&-3\end{pmatrix}.}$$

### Q6

$A^2(A-I_n)=0$ donc $X(X-1)$ est annulateur de $A^2$ : $A^2$ est diagonalisable. Posons $D=A^2$, $N=A-A^2$.

- $A=D+N$ ;
- $D$ diagonalisable (polynôme annulateur $X(X-1)$ scindé à racines simples) ;
- $N^2=(A-A^2)^2=A^2-2A^3+A^4$. Comme $A^3=A^2$ (car $A^2(A-I)=0$), on a $A^4=A^3=A^2$, donc $N^2=A^2-2A^2+A^2=0$ : $N$ est nilpotente ;
- $DN=A^2(A-A^2)=A^3-A^4=0=ND$.

Par unicité, $\boxed{(D,N)=(A^2,\;A-A^2)}$.

## Partie II — Un exemple par deux méthodes

$$A=\begin{pmatrix}3&-1&1\\2&0&1\\1&-1&2\end{pmatrix}.$$

### Q7

$$\chi_A(X)=\det(XI-A)=(X-1)(X-2)^2.$$
Les valeurs propres sont $1$ (simple) et $2$ (double). $\dim\ker(u-\mathrm{id})=1$ (valeur propre simple). Pour $2$ : $A-2I=\begin{pmatrix}1&-1&1\\2&-2&1\\1&-1&0\end{pmatrix}$ est de rang 2, donc $\dim\ker(u-2\mathrm{id})=1<2$ : **$A$ n’est pas diagonalisable**. Les espaces caractéristiques de valeurs propres distinctes sont en somme directe et $\dim\ker(u-\mathrm{id})+\dim\ker(u-2\mathrm{id})^2=1+2=3$, donc
$$\boxed{\mathbb R^3=\ker(u-\mathrm{id})\oplus\ker(u-2\mathrm{id})^2.}$$

### Q8

- $\ker(u-\mathrm{id})$ : $2x-y+z=0$ et $x-y+z=0$ donnent $x=0$, $z=y$ : $e_1=(0,1,1)$.
- $\ker(u-2\mathrm{id})$ : $x-y+z=0$, $2x-2y+z=0$ donnent $z=0$, $x=y$ : $e_2=(1,1,0)$.
- $\ker(u-2\mathrm{id})^2$ : $(A-2I)^2=\begin{pmatrix}0&0&0\\-1&1&0\\-1&1&0\end{pmatrix}$, donc $y=x$. On prend $e_3=(0,0,1)$, et $(A-2I)e_3=(1,1,0)=e_2$.

Dans la base $(e_1,e_2,e_3)$ : $u(e_1)=e_1$, $u(e_2)=2e_2$, $u(e_3)=2e_3+e_2$, donc
$$\boxed{B=\begin{pmatrix}1&0&0\\0&2&1\\0&0&2\end{pmatrix}.}$$

### Q9

$B=\mathrm{diag}(1,2,2)+N_B$ avec $N_B=\begin{pmatrix}0&0&0\\0&0&1\\0&0&0\end{pmatrix}$ nilpotente et commutant avec $\mathrm{diag}(1,2,2)$ : le couple de Dunford de $B$ est $(\mathrm{diag}(1,2,2),N_B)$.

Avec $P=(e_1\,e_2\,e_3)=\begin{pmatrix}0&1&0\\1&1&0\\1&0&1\end{pmatrix}$ et $P^{-1}=\begin{pmatrix}-1&1&0\\1&0&0\\1&-1&1\end{pmatrix}$ :
$$D=P\,\mathrm{diag}(1,2,2)\,P^{-1}=\boxed{\begin{pmatrix}2&0&0\\1&1&0\\1&-1&2\end{pmatrix}},\qquad N=P N_B P^{-1}=\boxed{\begin{pmatrix}1&-1&1\\1&-1&1\\0&0&0\end{pmatrix}}.$$

### Q10

$$\frac{1}{(X-1)(X-2)^2}=\frac{A}{X-1}+\frac{B}{X-2}+\frac{C}{(X-2)^2}.$$
$X=1$ donne $A=1$ ; $X=2$ donne $C=1$ ; puis $X=0$ donne $1=4+2B-1$, donc $B=-1$.

On cherche $U=aX+b$, $V=c$ tels que $(X-1)U+(X-2)^2V=1$ :
$$(a+c)X^2+(b-a-4c)X+(-b+4c)=1,$$
d’où $a=-1$, $b=3$, $c=1$ :
$$\boxed{U=3-X,\qquad V=1.}$$

### Q11

$p=V(u)\circ(u-2\mathrm{id})^2=(u-2\mathrm{id})^2$ et $q=U(u)\circ(u-\mathrm{id})=(3\mathrm{id}-u)\circ(u-\mathrm{id})$. Comme $(X-1)U+(X-2)^2V=1$ et que les polynômes en $u$ commutent :
$$\boxed{p(x)+q(x)=x\quad\text{pour tout }x.}$$

Si $x\in\ker(u-\mathrm{id})$ : $p(x)=(u-2\mathrm{id})^2(x)=(-1)^2x=x$ et $q(x)=0$. Si $x\in\ker(u-2\mathrm{id})^2$ : $p(x)=0$. Donc $p$ est le projecteur sur $\ker(u-\mathrm{id})$ parallèlement à $\ker(u-2\mathrm{id})^2$, et $q=\mathrm{id}-p$ est le projecteur sur $\ker(u-2\mathrm{id})^2$ parallèlement à $\ker(u-\mathrm{id})$.

### Q12

$d=p+2q$. Dans la base $(e_1,e_2,e_3)$ : $d(e_1)=e_1$, $d(e_2)=2e_2$, $d(e_3)=2e_3$, donc $\mathrm{Mat}_{(e_1,e_2,e_3)}(d)=\mathrm{diag}(1,2,2)$.

Comme endomorphisme : $d=p+2q=(u-2\mathrm{id})^2+2(3\mathrm{id}-u)(u-\mathrm{id})=-u^2+4u-2\mathrm{id}$. Donc, en posant $D=\mathrm{Mat}(d)$ dans la base canonique :
$$\boxed{D=-A^2+4A-2I_3=\begin{pmatrix}2&0&0\\1&1&0\\1&-1&2\end{pmatrix},\qquad N=A-D=\boxed{A^2-3A+2I_3=\begin{pmatrix}1&-1&1\\1&-1&1\\0&0&0\end{pmatrix}}.}$$

## Partie III — Unicité

### Q13

Si $u(x)=\lambda x$, alors $u(v(x))=v(u(x))=\lambda v(x)$ : $v(x)\in E_\lambda(u)$. **Tout sous-espace propre de $u$ est stable par $v$.** La restriction $v_i$ de $v$ à $E_{\lambda_i}(u)$ est diagonalisable (son polynôme minimal divise celui de $v$, scindé simple). En réunissant des bases de vecteurs propres de chaque $v_i$, on obtient une **base commune de diagonalisation** de $u$ et $v$.

### Q14

$A$ et $B$ commutent et sont diagonalisables : d’après Q13, elles sont simultanément diagonalisables, donc $A-B$ est diagonalisable dans la même base.

### Q15

$A^n=B^n=0$. Par la formule de Newton, pour $k=2n-1$ :
$$(A-B)^{2n-1}=\sum_{i=0}^{2n-1}\binom{2n-1}{i}A^i(-B)^{2n-1-i}=0,$$
car chaque terme comporte $i\ge n$ ou $2n-1-i\ge n$. Donc $A-B$ est **nilpotente**.

### Q16

Une matrice nilpotente a pour seule valeur propre 0 ; si elle est aussi diagonalisable, elle est semblable à la matrice nulle, donc **nulle** :
$$\boxed{\{0\}.}$$

### Q17

Soient $(D,N)$ et $(D',N')$ deux couples valides, avec $D,D',N,N'$ polynômes en $A$. Alors $D-D'=N'-N$. Les matrices $D,D'$ sont diagonalisables et commutent (polynômes en $A$), donc $D-D'$ est diagonalisable (Q14). Les matrices $N,N'$ sont nilpotentes et commutent, donc $N'-N$ est nilpotente (Q15). Ainsi $D-D'$ est diagonalisable et nilpotente, donc nulle (Q16) : $D=D'$, puis $N=N'$. **Unicité.**

## Partie IV — Non-continuité de $A\mapsto D$

### Q18

$D$ **n’est pas un espace vectoriel** : $A=\begin{pmatrix}1&1\\0&0\end{pmatrix}$ et $B=\begin{pmatrix}0&1\\0&1\end{pmatrix}$ sont diagonalisables (valeurs propres 0 et 1), mais $A+B=\begin{pmatrix}1&2\\0&1\end{pmatrix}$ ne l’est pas (valeur propre 1 double, $\dim\ker(A+B-I)=1<2$).

L’application $M\mapsto PMP^{-1}$ est **linéaire** en $M$ ; sur l’espace de dimension finie $M_n(\mathbb C)$, toute application linéaire est continue.

### Q19

L’ensemble des matrices à valeurs propres deux à deux distinctes est dense dans $M_n(\mathbb C)$ (son complémentaire est l'annulation du discriminant de $\chi_A$, polynôme non identiquement nul). Ces matrices sont diagonalisables, donc $D$ est **dense** dans $M_n(\mathbb C)$.

### Q20

Si $A\in D$, sa décomposition de Dunford est $(A,0)$, donc $\phi(A)=A$ : $\phi$ est l’identité sur $D$. Si $\phi$ était continue, par densité de $D$ on aurait $\phi=\mathrm{id}$ sur $M_n(\mathbb C)$. Or une matrice non diagonalisable $A$ a $N\neq0$, donc $\phi(A)=D\neq A$. Contradiction : **$\phi$ n’est pas continue**.
