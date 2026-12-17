# CCINP PSI — Maths 2022 · Corrigé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | mistral-large-4 | high · vitesse non renseignée | non renseignée | — |
| Révision | GPT-6.3 Astra | ultra · standard | 15/12/2026 | [voir le diff](https://github.com/knoel99/corriges-concours/commit/62220db093037db67df20358cea74c499ce6e493#diff-8a45a200ec09774106c20ac868e9a1e025e6c318218463135348654a78601d79) |

## Présentation du sujet

Épreuve spécifique de Mathématiques du concours CCINP, filière PSI, session 2022 (durée 4 h, calculatrices interdites). Le sujet comporte **deux problèmes indépendants**, pour 38 questions au total :

- **Problème 1 — Intégrales de Gauss et théorème de Moivre-Laplace (Q1–Q17)** : intégrales de Wallis $I_m=\int_0^1(1-t^2)^{m/2}\,dt$ et récurrence d'intégration par parties (Q1–Q5), calcul de l'intégrale de Gauss $K=\int_{-\infty}^{+\infty}\frac{e^{-t^2/2}}{\sqrt{2\pi}}\,dt$ par convergence dominée (Q6–Q9), majoration d’un reste par intégration (Q10–Q12), puis convergence simple d'une suite de fonctions en escalier $h_n$ vers la densité gaussienne (Q13–Q17). Le problème se conclut par l'énoncé du théorème de Moivre-Laplace : pour $a<b$,
$$\lim_{n\to+\infty}P(a\le Z_n\le b)=\int_a^b\frac{e^{-t^2/2}}{\sqrt{2\pi}}\,dt$$
- **Problème 2 — Factorisation QR (Q18–Q38)** : caractérisation des matrices de rang 1 ($A=XY^T$, $A^2=\operatorname{tr}(A)A$, Q18–Q23), exemple de matrice de Householder en dimension 3 (Q24–Q28), propriétés générales des projecteurs et symétries de Householder (Q29–Q32), puis existence d'une factorisation QR pour toute matrice carrée, par récurrence (Q33–Q38).

**Notations du sujet.** Pour $n\in\mathbb N^*$ et $k\in\llbracket 0,2n\rrbracket$, on pose
$$a_{k,n}=\frac{\sqrt{2n}}{2^{2n+1}}\binom{2n}{k}$$
On pose $I_m=\int_0^1(1-t^2)^{m/2}\,dt$, $X_n\sim\mathcal B(2n,\frac12)$, $Z_n=\frac{2X_n-2n}{\sqrt{2n}}$, $t_{k,n}=\frac{2k-2n}{\sqrt{2n}}$. Les intervalles sont de la forme
$$J_{k,n}=\left[t_{k,n}-\frac{1}{\sqrt{2n}};t_{k,n}+\frac{1}{\sqrt{2n}}\right[$$
On a $h_n(t)=\frac{\sqrt{2n}}{2}P(X_n=k)$ si $t\in J_{k,n}$, $h_n(t)=0$ sinon.

## Problème 1 — Partie I : Convergence d'une suite (Q1–Q5)

### Q1
#### Solution
Pour tout $t\in[0,1]$, on a $0\le 1-t^2\le 1$, donc $(1-t^2)^{(m+1)/2}\le(1-t^2)^{m/2}$. Par positivité de l'intégrale,
$$I_{m+1}\le I_m$$
La suite $(I_m)_{m\in\mathbb N}$ est décroissante.

### Q2
#### Solution
Par intégration par parties avec $u=(1-t^2)^{(m+2)/2}$ et $dv=dt$ :
$$I_{m+2}=\Big[t(1-t^2)^{(m+2)/2}\Big]_0^1+(m+2)\int_0^1 t^2(1-t^2)^{m/2}\,dt$$
Le terme de bord est nul, et $t^2=1-(1-t^2)$, donc
$$\int_0^1 t^2(1-t^2)^{m/2}\,dt=I_m-I_{m+2}$$
D'où $I_{m+2}=(m+2)(I_m-I_{m+2})$, soit
$$\boxed{I_{m+2}=\frac{m+2}{m+3}\,I_m}$$

### Q3
#### Solution
Par le changement de variable $t=\sin\theta$,
$$I_m=\int_0^{\pi/2}\cos^{m+1}\theta\,d\theta$$
On a $I_0=1$ et $I_1=\int_0^{\pi/2}\cos^2\theta\,d\theta=\frac{\pi}{4}$. En itérant Q2 à partir de ces deux valeurs, on obtient
$$\begin{aligned}
I_{2n}&=\int_0^{\pi/2}\cos^{2n+1}\theta\,d\theta\\
&=\prod_{j=1}^n\frac{2j}{2j+1}\\
&=\frac{2^{2n}(n!)^2}{(2n+1)!}
\end{aligned}$$
$$\begin{aligned}
I_{2n-1}&=\int_0^{\pi/2}\cos^{2n}\theta\,d\theta\\
&=\frac{\pi}{4}\prod_{j=2}^n\frac{2j-1}{2j}\\
&=\frac{\pi}{2}\cdot\frac{\binom{2n}{n}}{2^{2n}}
\end{aligned}$$
Comme $a_{n,n}=\frac{\sqrt{2n}}{2^{2n+1}}\binom{2n}{n}=\frac{\sqrt{2n}}{2}\cdot\frac{\binom{2n}{n}}{2^{2n}}$, on obtient
$$\boxed{I_{2n}=\frac{\sqrt{2n}}{2(2n+1)a_{n,n}}}$$
$$\boxed{I_{2n-1}=\frac{\pi}{\sqrt{2n}}\,a_{n,n}}$$

### Q4
#### Solution
La suite $(I_m)$ étant décroissante et les $I_m$ strictement positifs, $I_{2n}\le I_{2n-1}\le I_{2n-2}$, donc en divisant par $I_{2n}$ :
$$1\le\frac{I_{2n-1}}{I_{2n}}\le\frac{I_{2n-2}}{I_{2n}}$$
Or
$$\begin{aligned}
\frac{I_{2n-1}}{I_{2n}}&=\frac{\pi(2n+1)}{2}\left(\frac{\binom{2n}{n}}{2^{2n}}\right)^2\\
&=\frac{\pi(2n+1)}{n}\,a_{n,n}^2
\end{aligned}$$
$$\frac{I_{2n-2}}{I_{2n}}=\frac{2n+1}{2n}$$
L'encadrement devient $1\le\frac{\pi(2n+1)}{n}a_{n,n}^2\le\frac{2n+1}{2n}$, d'où
$$\boxed{\frac{1}{1+\frac{1}{2n}}\le 2\pi a_{n,n}^2\le 1}$$

### Q5
#### Solution
Par encadrement, $2\pi a_{n,n}^2\to 1$, donc (les $a_{n,n}$ sont positifs)
$$\boxed{a_{n,n}\underset{n\to+\infty}{\longrightarrow}\frac{1}{\sqrt{2\pi}}}$$
En reportant dans Q3 :
$$I_{2n}=\frac{\sqrt{2n}}{2(2n+1)a_{n,n}}\sim\frac{\sqrt{2n}}{4n}\cdot\sqrt{2\pi}$$
$$\boxed{I_{2n}\sim\frac{1}{2}\sqrt{\frac{\pi}{n}}}$$

## Problème 1 — Partie II : Calcul d'une intégrale de Gauss (Q6–Q9)

### Q6
#### Solution
Avec le changement de variable $t=\sqrt n\,s$, on obtient
$$\begin{aligned}
J_n&=\int_0^{\sqrt n}\left(1-\frac{t^2}{n}\right)^n\,dt\\
&=\sqrt n\int_0^1(1-s^2)^n\,ds\\
&=\sqrt n\,I_{2n}.
\end{aligned}$$
L'équivalent de Q5 donne donc
$$\boxed{\lim_{n\to+\infty}J_n=\frac{\sqrt{\pi}}{2}}$$

### Q7
#### Solution
Soit $t\ge0$ fixé. Pour $n>t^2$, on a $u_n(t)=\left(1-\frac{t^2}{n}\right)^n$. Comme $\ln(1-x)=-x+O(x^2)$ au voisinage de 0,
$$\ln u_n(t)=n\ln\left(1-\frac{t^2}{n}\right)=-t^2+O\left(\frac1n\right).$$
Par continuité de l'exponentielle, $(u_n)$ converge simplement sur $\mathbb R_+$ vers
$$\boxed{u:t\mapsto e^{-t^2}}$$

### Q8
#### Solution
Par convexité de l'exponentielle (tangente en 0), $e^x\ge 1+x$ pour tout $x\in\mathbb R$. Pour $0\le t\le\sqrt n$, on peut élever les membres de $0\le 1-\frac{t^2}{n}\le e^{-t^2/n}$ à la puissance $n$, d'où
$$u_n(t)=\left(1-\frac{t^2}{n}\right)^n\le e^{-t^2}.$$
Pour $t>\sqrt n$, $u_n(t)=0$. Ainsi, pour tout $t\in\mathbb R_+$,
$$\boxed{0\le u_n(t)\le e^{-t^2}}$$

### Q9
#### Solution
La fonction $t\mapsto e^{-t^2/2}$ est continue et intégrable sur $\mathbb R$ (par exemple $e^{-t^2/2}\le e^{-|t|/2}$ pour $|t|\ge2$), donc $K$ converge.

Sur $[0,+\infty[$, les $u_n$ sont continues, y compris en $\sqrt n$ où elles s'annulent. Par Q7 et Q8, elles convergent simplement vers $t\mapsto e^{-t^2}$ et sont dominées par cette fonction continue, intégrable car $e^{-t^2}\le e^{-t^2/2}$. Comme $J_n=\int_0^{+\infty}u_n(t)\,dt$, la convergence dominée et Q6 donnent
$$\int_0^{+\infty}e^{-t^2}\,dt=\lim_{n\to+\infty}J_n=\frac{\sqrt{\pi}}{2}.$$
Par parité, puis en posant $t=\sqrt2\,s$,
$$\begin{aligned}
K&=\frac{2}{\sqrt{2\pi}}\int_0^{+\infty}e^{-t^2/2}\,dt\\
&=\frac{2\sqrt2}{\sqrt{2\pi}}\int_0^{+\infty}e^{-s^2}\,ds.
\end{aligned}$$
$$\boxed{K=1}$$

## Problème 1 — Partie III : Calcul d'une majoration (Q10–Q12)

### Q10
#### Solution
On pose $g(x)=\ln\frac{1-x}{1+x}+2x=\ln(1-x)-\ln(1+x)+2x$ pour $x\in\left[0;\frac12\right]$. Alors $g(0)=0$ et
$$g'(x)=-\frac{1}{1-x}-\frac{1}{1+x}+2=-\frac{2x^2}{1-x^2}$$
D'où, sous forme intégrale,
$$g(x)=-\int_0^x\frac{2s^2}{1-s^2}\,ds$$
Pour $0\le s\le x\le\frac12$, on a $1-s^2\ge\frac34$, donc $\frac{2s^2}{1-s^2}\le\frac{8s^2}{3}$, et
$$|g(x)|\le\frac{8}{3}\int_0^x s^2\,ds=\frac{8}{9}x^3$$
Ainsi, avec $M=\frac89$, pour tout $x\in\left[0;\tfrac12\right]$ :
$$\boxed{\frac{1-x}{1+x}=e^{-2x+g(x)}}$$
$$\boxed{|g(x)|\le Mx^3}$$

### Q11
#### Solution
Pour $k\in\llbracket n+1,2n\rrbracket$, comme $a_{k,n}$ est proportionnel à $\binom{2n}{k}$ :
$$\frac{a_{k,n}}{a_{n,n}}=\frac{\binom{2n}{k}}{\binom{2n}{n}}$$
Le produit des quotients de deux coefficients binomiaux consécutifs se télescope, d'où
$$\begin{aligned}
\frac{a_{k,n}}{a_{n,n}}&=\prod_{i=1}^{k-n}\frac{\binom{2n}{n+i}}{\binom{2n}{n+i-1}}\\
&=\prod_{i=1}^{k-n}\frac{n+1-i}{n+i}.
\end{aligned}$$
En isolant le premier facteur $n$ du numérateur et le dernier facteur $k$ du dénominateur, on obtient
$$\frac{a_{k,n}}{a_{n,n}}=\frac{n}{k}\prod_{i=1}^{k-n-1}\frac{n-i}{n+i}$$
Finalement :
$$\boxed{\frac{a_{k,n}}{a_{n,n}}=\frac{n}{k}\prod_{i=1}^{k-n-1}\frac{1-\frac{i}{n}}{1+\frac{i}{n}}}$$

### Q12
#### Solution
Soit $n+1\le k\le\frac{3n}{2}+1$ et posons $m=k-n-1\ge0$. Alors $\frac{i}{n}\le\frac{m}{n}\le\frac12$ pour $i\le m$, donc Q10 s'applique à chaque facteur de Q11 :
$$\frac{1-\frac{i}{n}}{1+\frac{i}{n}}=e^{-\frac{2i}{n}+g(i/n)}$$
avec $|g(i/n)|\le M\frac{i^3}{n^3}$. Il vient
$$\begin{aligned}
\frac{a_{k,n}}{a_{n,n}}&=\frac{n}{k}\prod_{i=1}^{m}e^{-\frac{2i}{n}+g(i/n)}\\
&=\frac{n}{k}\,e^{b_{k,n}}\,e^{-\frac{2}{n}\sum_{i=1}^{m}i}
\end{aligned}$$
où $b_{k,n}=\sum_{i=1}^{m}g(i/n)$. Comme $\sum_{i=1}^m i=\frac{m(m+1)}{2}=\frac{(k-n-1)(k-n)}{2}$ et $\sum_{i=1}^m i^3\le m^4$, on obtient
$$\boxed{\frac{a_{k,n}}{a_{n,n}}=\frac{n}{k}\,e^{b_{k,n}}\,e^{-\frac{1}{n}(k-n-1)(k-n)}}$$
$$\boxed{|b_{k,n}|\le\frac{M}{n^3}(k-n-1)^4}$$

## Problème 1 — Partie IV : Vers le théorème de Moivre-Laplace (Q13–Q17)

### Q13
#### Solution
$X_n\sim\mathcal B(2n,\frac12)$ : la variable $Z_n=\frac{2X_n-2n}{\sqrt{2n}}$ prend les valeurs $t_{k,n}=\frac{2k-2n}{\sqrt{2n}}$ pour $k\in\llbracket0,2n\rrbracket$, avec
$$\begin{aligned}
P(Z_n=t_{k,n})&=P(X_n=k)\\
&=\binom{2n}{k}2^{-2n}
\end{aligned}$$
De plus $\mathbb E[X_n]=n$ et $\operatorname{Var}(X_n)=2n\cdot\frac12\cdot\frac12=\frac n2$, donc
$$\begin{aligned}
\mathbb E[Z_n]&=\frac{2}{\sqrt{2n}}(\mathbb E[X_n]-n)\\
&=0
\end{aligned}$$
$$\begin{aligned}
\operatorname{Var}(Z_n)&=\frac{4}{2n}\operatorname{Var}(X_n)\\
&=\frac{2}{n}\cdot\frac n2
\end{aligned}$$
$$\boxed{\operatorname{Var}(Z_n)=1}$$

### Q14
#### Solution
Pour $n=2$, on a $t_{k,2}=k-2$ et $J_{k,2}=\left[k-\frac52;k-\frac32\right[$ pour $0\le k\le4$. Sur chaque intervalle, $h_2$ vaut $P(X_2=k)=\binom4k/16$.

De gauche à droite, les hauteurs sont $\frac1{16},\frac14,\frac38,\frac14,\frac1{16}$. La fonction est nulle ailleurs. Le point plein indique une borne incluse et le point creux une borne exclue.

```text
                              h₂(t)
                                ↑
 3/8                        ●───┼───○
                                │
 1/4                ●───────○   │   ●───────○
                                │
                                │
1/16        ●───────○           │           ●───────○
   0  ←─────○                   ┼                   ●─────→ t
          -2,5    -1,5    -0,5  0  0,5     1,5     2,5
```

### Q15
#### Solution
La fonction $h_n$ prend un nombre fini de valeurs, à savoir 0 et les $a_{k,n}$ sur les intervalles $J_{k,n}$. Elle atteint donc son maximum. Pour $0\le k<2n$,
$$\frac{a_{k+1,n}}{a_{k,n}}=\frac{2n-k}{k+1}.$$
Ce quotient est strictement supérieur à 1 si $k<n$ et strictement inférieur à 1 si $k\ge n$. Ainsi
$$\boxed{\max_{\mathbb R}h_n=a_{n,n}}$$
et ce maximum est atteint exactement sur
$$J_{n,n}=\left[-\frac{1}{\sqrt{2n}};\frac{1}{\sqrt{2n}}\right[.$$

### Q16
#### Solution
Les $J_{k,n}$ sont disjoints deux à deux et leur réunion est $\left[-\sqrt{2n}-\frac{1}{\sqrt{2n}};\sqrt{2n}+\frac{1}{\sqrt{2n}}\right[$. Pour $x>0$ fixé, choisissons $n_0$ tel que $\sqrt{2n_0}>x$.

Pour $n\ge n_0$, $x$ appartient à cette réunion, donc il existe un unique $k_n\in\llbracket0,2n\rrbracket$ tel que $x\in J_{k_n,n}$. Alors $|x-t_{k_n,n}|\le \frac{1}{\sqrt{2n}}$, donc
$$t_{k_n,n}\to x$$
Comme $t_{k,n}=\frac{2(k-n)}{\sqrt{2n}}$, on a $k_n-n=\frac{\sqrt{2n}}{2}t_{k_n,n}$, d'où
$$\boxed{k_n-n\sim\frac{x\sqrt{2n}}{2}}$$
$$\boxed{t_{k_n,n}\sim x}$$
$$\boxed{k_n\sim n}$$

### Q17
#### Solution
D'abord, sur $J_{k,n}$, $h_n$ vaut $\frac{\sqrt{2n}}{2}P(X_n=k)$, donc en $t_{k,n}\in J_{k,n}$ :
$$\begin{aligned}
h_n(t_{k,n})&=\frac{\sqrt{2n}}{2}\binom{2n}{k}2^{-2n}\\
&=a_{k,n}
\end{aligned}$$
Pour $x=0$, on a $h_n(0)=a_{n,n}\to1/\sqrt{2\pi}$ d'après Q5.

Fixons $x\ne0$. La réunion des $J_{k,n}$ contient $x$ dès que $\sqrt{2n}>|x|$. Pour l'unique indice $k_n$ tel que $x\in J_{k_n,n}$, on a, comme en Q16,
$$|t_{k_n,n}-x|\le\frac{1}{\sqrt{2n}}.$$
Posons $j_n=n+|k_n-n|$. Par symétrie des coefficients binomiaux, $h_n(x)=a_{k_n,n}=a_{j_n,n}$. Or
$$j_n-n=\frac{\sqrt{2n}}2|t_{k_n,n}|\sim\frac{|x|\sqrt{2n}}2.$$
Ainsi $j_n\sim n$ et $1\le j_n-n\le n/2+1$ pour $n$ assez grand. Q12 donne alors
$$h_n(x)=a_{n,n}\cdot\frac{n}{j_n}\cdot e^{b_{j_n,n}}\cdot e^{-\frac{1}{n}(j_n-n-1)(j_n-n)}$$
D'après Q5, $a_{n,n}\to 1/\sqrt{2\pi}$ et, d'après l'équivalent précédent, $n/j_n\to1$. De plus,
$$|b_{j_n,n}|\le\frac{M}{n^3}(j_n-n-1)^4=O(n^{-1})$$
et
$$\frac{(j_n-n-1)(j_n-n)}{n}=\frac{(j_n-n)^2}{n}-\frac{j_n-n}{n}\longrightarrow\frac{x^2}{2}.$$
Par continuité de l'exponentielle, on obtient donc pour tout $x\in\mathbb R$
$$\boxed{h_n(x)\underset{n\to+\infty}{\longrightarrow}\frac{1}{\sqrt{2\pi}}e^{-x^2/2}}$$
La suite $(h_n)$ converge simplement sur $\mathbb R$ vers la densité de la loi normale centrée réduite.

## Problème 2 — Partie I : Matrices de rang 1 (Q18–Q23)

### Q18
#### Solution
Soit $A\in M_n(\mathbb R)$ de rang 1. Ses colonnes engendrent un sous-espace de dimension 1 ; soit $X\in M_{n,1}(\mathbb R)\setminus\{0\}$ un vecteur non nul de ce sous-espace (par exemple une colonne non nulle de $A$).

Chaque colonne $A_j$ de $A$ s'écrit $A_j=y_jX$, donc $A=XY^T$ avec $Y=(y_1,\dots,y_n)^T\in M_{n,1}(\mathbb R)\setminus\{0\}$ (car $A\ne0$).
$$\boxed{A=XY^T}$$

### Q19
#### Solution
Si $X,Y\ne0$, il existe $i,j$ avec $x_iy_j\ne0$, donc $XY^T\ne0$.

Toutes les colonnes de $XY^T$ sont proportionnelles à $X$, donc $\operatorname{rg}(XY^T)\le1$. Finalement
$$\boxed{\operatorname{rg}(XY^T)=1}$$

### Q20
#### Solution
Avec $A=XY^T$ :
$$\begin{aligned}
A^2&=XY^TXY^T\\
&=X(Y^TX)Y^T\\
&=(Y^TX)\,XY^T
\end{aligned}$$
Or $\operatorname{tr}(A)=\operatorname{tr}(XY^T)=Y^TX$, donc
$$\boxed{A^2=\operatorname{tr}(A)\,A}$$

### Q21
#### Solution
Montrons par récurrence sur $k\ge1$ que $A^k=(\operatorname{tr}A)^{k-1}A$. C'est vrai au rang 1. Si $A^k=(\operatorname{tr}A)^{k-1}A$, alors par Q20 :
$$\begin{aligned}
A^{k+1}&=A^kA\\
&=(\operatorname{tr}A)^{k-1}A^2\\
&=(\operatorname{tr}A)^{k}A
\end{aligned}$$
$$\boxed{\forall k\in\mathbb N^*,\ A^k=(\operatorname{tr}A)^{k-1}A}$$

### Q22
#### Solution
Si $\operatorname{tr}A=0$, Q20 donne $A^2=0$ : $A$ est nilpotente.

Réciproquement, si $\operatorname{tr}A\ne0$, Q21 donne $A^k=(\operatorname{tr}A)^{k-1}A\ne0$ pour tout $k$ : $A$ n'est pas nilpotente.
$$\boxed{A\text{ nilpotente}\iff\operatorname{tr}A=0}$$

### Q23
#### Solution
D'après Q20, le polynôme $X(X-\operatorname{tr}A)$ annule $A$. Si $\operatorname{tr}A\ne0$, ce polynôme est scindé à racines simples, donc $A$ est diagonalisable.

Si $\operatorname{tr}A=0$, alors $A^2=0$. Si $A$ était diagonalisable, elle serait semblable à une matrice diagonale de carré nul, donc nulle, ce qui contredirait $\operatorname{rg}A=1$.
$$\boxed{A\text{ diagonalisable}\iff\operatorname{tr}A\ne0}$$

## Problème 2 — Partie II : Matrices de Householder (Q24–Q32)

### Q24
#### Solution
$A=\frac13B$ avec $B=\begin{pmatrix}1&-2&2\\-2&1&2\\2&2&1\end{pmatrix}$. On calcule $B^2=9I_3$ (par exemple $(B^2)_{11}=1+4+4=9$, $(B^2)_{12}=-2-2+4=0$, etc.), donc
$$A^2=I_3$$
Un polynôme annulateur de $A$ est
$$\boxed{X^2-1}$$

### Q25
#### Solution
D'après Q24, $X^2-1$ annule $A$ et est scindé à racines simples. Ainsi $A$ est diagonalisable et ses valeurs propres appartiennent à $\{-1,1\}$.

Leur somme avec multiplicité vaut $\operatorname{tr}A=1$. Le spectre est donc $\{-1,1\}$, avec $1$ double et $-1$ simple.

Pour $W=(1,1,-1)^T$, on lit sur la matrice que $A-I_3=-\frac23WW^T$. Ainsi $AX=X$ équivaut à $W^TX=0$ et $AW=-W$ puisque $W^TW=3$. On obtient
$$\begin{aligned}
E_1&=\ker(A-I)\\
&=\{(x,y,z)^T\in\mathbb R^3\mid z=x+y\}\\
&=\operatorname{Vect}\big((1,0,1)^T,(0,1,1)^T\big)
\end{aligned}$$
$$E_{-1}=\ker(A+I)=\operatorname{Vect}\big((1,1,-1)^T\big)$$
Les vecteurs propres sont les vecteurs non nuls de ces deux espaces.

### Q26
#### Solution
$A$ est symétrique, donc ses sous-espaces propres correspondant à des valeurs propres distinctes sont orthogonaux. Vérification directe :
$$(1,0,1)\cdot(1,1,-1)=0$$
$$(0,1,1)\cdot(1,1,-1)=0$$
$$\boxed{E_1\perp E_{-1}}$$

### Q27
#### Solution
On orthonormalise la base $( (1,0,1)^T,(0,1,1)^T )$ de $E_1$ (Gram-Schmidt) et on normalise le vecteur de $E_{-1}$ :
$$e_1=\frac{1}{\sqrt2}\begin{pmatrix}1\\0\\1\end{pmatrix}$$
$$e_2=\frac{1}{\sqrt6}\begin{pmatrix}-1\\2\\1\end{pmatrix}$$
$$e_3=\frac{1}{\sqrt3}\begin{pmatrix}1\\1\\-1\end{pmatrix}$$
En posant $P=(e_1\ e_2\ e_3)$ et $D=\operatorname{diag}(1,1,-1)$ :
$$P=\begin{pmatrix}\frac{1}{\sqrt2}&-\frac{1}{\sqrt6}&\frac{1}{\sqrt3}\\0&\frac{2}{\sqrt6}&\frac{1}{\sqrt3}\\\frac{1}{\sqrt2}&\frac{1}{\sqrt6}&-\frac{1}{\sqrt3}\end{pmatrix}\in O_3(\mathbb R)$$
$$P^TAP=D$$
avec
$$D=\begin{pmatrix}1&0&0\\0&1&0\\0&0&-1\end{pmatrix}$$

### Q28
#### Solution
$A$ a pour valeurs propres 1 sur le plan $E_1:\ x+y-z=0$ et $-1$ sur la droite $E_{-1}=\operatorname{Vect}((1,1,-1)^T)$, orthogonale au plan. C'est donc la **symétrie orthogonale par rapport au plan** $x+y-z=0$ (réflexion de vecteur normal $(1,1,-1)$).

### Q29
#### Solution
$P_V=\frac{VV^T}{\|V\|^2}$. Pour tout $X$, $P_VX=\frac{V^TX}{\|V\|^2}V\in\operatorname{Vect}(V)$, et $P_VV=V$, donc
$$\boxed{\operatorname{Im}P_V=\operatorname{Vect}(V)}$$
De plus $P_VX=0\iff V^TX=0\iff X\in\operatorname{Vect}(V)^\perp$, donc
$$\boxed{\ker P_V=\operatorname{Vect}(V)^\perp}$$

### Q30
#### Solution
On a $P_V^2=\frac{VV^TVV^T}{\|V\|^4}=\frac{\|V\|^2VV^T}{\|V\|^4}=P_V$ et $P_V^T=P_V$ : $P_V$ est le **projecteur orthogonal sur la droite** $\operatorname{Vect}(V)$. Son rang vaut $\dim\operatorname{Im}P_V=1$ et sa trace vaut
$$\begin{aligned}
\operatorname{tr}P_V&=\frac{\operatorname{tr}(VV^T)}{\|V\|^2}\\
&=\frac{\|V\|^2}{\|V\|^2}\\
&=1
\end{aligned}$$
$$\boxed{\operatorname{rg}P_V=1}$$
$$\boxed{\operatorname{tr}P_V=1}$$

### Q31
#### Solution
$Q_V=I-2P_V$. Symétrie : $Q_V^T=I-2P_V^T=I-2P_V=Q_V$. Orthogonalité :
$$\begin{aligned}
Q_V^TQ_V&=(I-2P_V)^2\\
&=I-4P_V+4P_V^2\\
&=I
\end{aligned}$$
$$\boxed{Q_V\text{ symétrique et orthogonale}}$$

### Q32
#### Solution
Pour $X\in\operatorname{Vect}(V)^\perp$, $P_VX=0$ donc $Q_VX=X$ ; et $Q_VV=V-2V=-V$.

Ainsi $Q_V$ fixe point par point l'hyperplan $\operatorname{Vect}(V)^\perp$ et envoie $V$ sur $-V$ :
$$\boxed{Q_V\text{ est la symétrie orthogonale par rapport à }\operatorname{Vect}(V)^\perp}$$

## Problème 2 — Partie III : Factorisation QR (Q33–Q38)

### Q33
#### Solution
Pour $X\in M_{n,1}(\mathbb R)$, avec $\|U\|=\|V\|$ :
$$\|X-U\|^2=\|X\|^2-2\langle X,U\rangle+\|U\|^2$$
$$\|X-V\|^2=\|X\|^2-2\langle X,V\rangle+\|V\|^2$$
Les deux normes sont égales si et seulement si $\langle X,U\rangle=\langle X,V\rangle$, c'est-à-dire $\langle X,U-V\rangle=0$, soit $X\in D^\perp$ :
$$\boxed{D^\perp=\{X\in M_{n,1}(\mathbb R):\|X-U\|=\|X-V\|\}}$$

### Q34
#### Solution
Puisque $M_{n,1}(\mathbb R)=D\oplus D^\perp$, on décompose
$$U=\frac{U-V}{2}+\frac{U+V}{2}$$
Le premier terme est dans $D$ ; le second est dans $D^\perp$ car
$$\begin{aligned}
\langle U+V,U-V\rangle&=\|U\|^2-\|V\|^2\\
&=0
\end{aligned}$$
$$\boxed{U=\underbrace{\frac{U-V}{2}}_{\in D}+\underbrace{\frac{U+V}{2}}_{\in D^\perp}}$$

### Q35
#### Solution
$U$ et $V$ non colinéaires, donc $U\ne V$ et $D\ne\{0\}$.

D'après Q34, la projection de $U$ sur $D$ vaut $\frac{U-V}{2}$, donc
$$P_{U-V}U=\frac{U-V}{2}$$
Alors
$$\begin{aligned}
Q_{U-V}U&=U-2P_{U-V}U\\
&=U-(U-V)
\end{aligned}$$
$$\boxed{Q_{U-V}U=V}$$

### Q36
#### Solution
Si $\widetilde U$ et $\widetilde V$ sont colinéaires, $Q=I_n$ convient. Cela inclut le cas où l'un des vecteurs est nul, car la famille est alors liée.

Sinon, les deux vecteurs sont non nuls. Posons $U=\widetilde U$ et
$$V=\frac{\|\widetilde U\|}{\|\widetilde V\|}\widetilde V.$$
Les vecteurs $U$ et $V$ sont non colinéaires et de même norme. La matrice $Q=Q_{U-V}$ est orthogonale par Q31 et vérifie $Q\widetilde U=V$ par Q35. Ce vecteur est colinéaire à $\widetilde V$. Ainsi
$$\boxed{\forall \widetilde U,\widetilde V\in M_{n,1}(\mathbb R),\ \exists Q\in O_n(\mathbb R),\ Q\widetilde U\text{ et }\widetilde V\text{ sont colinéaires}}$$

### Q37
#### Solution
Notons $A_1$ la première colonne de $A$ et $e_1$ le premier vecteur de la base canonique de $\mathbb R^n$.

Si $A_1\ne0$, Q36 appliquée à $\widetilde U=A_1$ et $\widetilde V=\|A_1\|e_1$ fournit $Q_1\in O_n(\mathbb R)$ telle que $Q_1A_1$ soit colinéaire à $e_1$.

Comme $Q_1$ conserve la norme, $Q_1A_1=\alpha e_1$ avec $|\alpha|=\|A_1\|$.

Si $A_1=0$, on prend $Q_1=I_n$ et $\alpha=0$. Dans les deux cas, la première colonne de $Q_1A$ est $(\alpha,0,\dots,0)^T$. On obtient donc
$$Q_1A=\begin{pmatrix}\alpha & * \\ \mathbf{0} & C\end{pmatrix}$$
avec $\alpha\in\mathbb R$ et $C\in M_{n-1}(\mathbb R)$.

### Q38
#### Solution
Montrons par récurrence sur $n\ge1$ que pour tout $A\in M_n(\mathbb R)$, il existe $Q\in O_n(\mathbb R)$ telle que $QA$ soit triangulaire supérieure. Pour $n=1$, $Q=(1)$ convient.

Soit $n\ge2$ : Q37 fournit $Q_1\in O_n(\mathbb R)$ avec $Q_1A=\begin{pmatrix}\alpha&*\\\mathbf0&C\end{pmatrix}$. Par hypothèse de récurrence appliquée à $C\in M_{n-1}(\mathbb R)$, il existe $\tilde Q\in O_{n-1}(\mathbb R)$ telle que $\tilde QC$ soit triangulaire supérieure.

En posant $Q_2=\begin{pmatrix}1&0\\0&\tilde Q\end{pmatrix}\in O_n(\mathbb R)$ et $Q=Q_2Q_1$, la matrice
$$QA=\begin{pmatrix}\alpha & * \\ \mathbf{0} & \tilde QC\end{pmatrix}$$
est triangulaire supérieure. Conclusion : pour toute matrice carrée $A$, il existe $Q$ orthogonale et $R=QA$ triangulaire supérieure telles que
$$\boxed{A=Q^TR}$$
(factorisation QR).

## Bilan

- **Problème 1 (Wallis, Gauss, Moivre-Laplace)** : la récurrence $I_{m+2}=\frac{m+2}{m+3}I_m$ s'obtient par IPP astucieuse (Q2) ; l'encadrement $1\le\frac{I_{2n-1}}{I_{2n}}\le\frac{I_{2n-2}}{I_{2n}}$ fait apparaître $2\pi a_{n,n}^2$ et donne la limite $a_{n,n}\to\frac{1}{\sqrt{2\pi}}$ (Q4–Q5).
  Le changement de variable $t=\sqrt n\,s$ donne $J_n=\sqrt n\,I_{2n}\to\sqrt\pi/2$ (Q6). La limite simple et la majorante de $u_n$ sont toutes deux $t\mapsto e^{-t^2}$. On en déduit $K=1$ par convergence dominée et changement d'échelle (Q7–Q9).
  La majoration intégrale de Q10 fournit $\frac{1-x}{1+x}=e^{-2x+O(x^3)}$. Appliquée aux facteurs du produit de Q11, elle donne Q12. Enfin, tout réel fixé appartient à un palier de $h_n$ pour $n$ assez grand (Q16–Q17). Q12 et Q5 donnent alors la convergence simple vers la densité de $\mathcal N(0,1)$.
- **Problème 2 (Householder, QR)** : une matrice de rang 1 s'écrit $XY^T$, d'où $A^2=\operatorname{tr}(A)A$ et $A^k=(\operatorname{tr}A)^{k-1}A$ (Q18–Q21) ; nilpotente $\iff\operatorname{tr}A=0$, diagonalisable $\iff\operatorname{tr}A\ne0$ (Q22–Q23).
  Les matrices de Householder $Q_V=I-2P_V$ sont des symétries orthogonales (Q29–Q32) ; si $U\ne V$ et $\|U\|=\|V\|$, $Q_{U-V}U=V$ (Q33–Q36), ce qui permet d'envoyer une colonne sur un multiple de $e_1$ (Q37) et d'obtenir la factorisation QR par récurrence (Q38).
- **Questions classiques transposables** : Q2 (récurrence de Wallis), Q4–Q5 (équivalent de Wallis), Q6–Q9 (intégrale de Gauss par convergence dominée), Q10 (majoration intégrale d'un reste), Q17 (convergence vers la gaussienne), Q20–Q23 (rang 1), Q24–Q28 (exemple de réflexion), Q35–Q38 (Householder et QR).
