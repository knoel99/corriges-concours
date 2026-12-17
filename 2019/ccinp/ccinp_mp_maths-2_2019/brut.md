# CCINP MP — Mathématiques 2 2019 · Corrigé brut

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | mistral-large-4 | high · vitesse non renseignée | non renseignée | — |

Épreuve de 4 heures, calculatrice interdite. Deux exercices (Python : décomposition en facteurs premiers ; adjoint d’un endomorphisme) et un problème (matrices semblables).

---

# EXERCICE I — Décomposition en facteurs premiers

### Q1

```python
def estPremier(n):
    if n < 2:
        return False
    d = 2
    while d * d <= n:
        if n % d == 0:
            return False
        d += 1
    return True
```

### Q2

```python
def liste_premiers(n):
    return [p for p in range(2, n + 1) if estPremier(p)]
```

### Q3

```python
def valuation_p_adique(n, p):
    k = 0
    while n % p == 0:
        n = n // p
        k += 1
    return k
```

### Q4

```python
def val(n, p):
    if n % p != 0:
        return 0
    return 1 + val(n // p, p)
```

### Q5

```python
def decomposition_facteurs_premiers(n):
    res = []
    for p in liste_premiers(n):
        v = val(n, p)
        if v > 0:
            res.append([p, v])
    return res
```

(`decomposition_facteurs_premiers(40)` renvoie `[[2, 3], [5, 1]]`.)

---

# EXERCICE II — Adjoint

### Q6

**Non** : dans $\mathbb R^2$ euclidien, la rotation d’angle $\dfrac\pi2$ vérifie $\langle u(x),x\rangle=0$ pour tout $x$ (forme alternée), mais $u\neq0$.

### Q7

$v$ est l’**adjoint** de $u$ : $\langle u(x),y\rangle=\langle x,v(y)\rangle$.

- **i ⇒ ii** : si $u\circ v=v\circ u$, alors $\langle u(x),u(y)\rangle=\langle x,v(u(y))\rangle=\langle x,u(v(y))\rangle=\langle v(x),v(y)\rangle$.
- **ii ⇒ iii** : ii avec $y=x$ donne $\|u(x)\|^2=\|v(x)\|^2$ pour tout $x$.
- **iii ⇒ ii** : par polarisation, iii (égalité des normes) équivaut à ii (égalité des produits scalaires).
- **ii ⇒ i** : ii s’écrit $\langle x,v(u(y))\rangle=\langle u(x),u(y)\rangle=\langle v(x),v(y)\rangle=\langle u(v(x)),y\rangle=\langle x,v(u(y))\rangle$... plus directement : $\langle u(x),u(y)\rangle=\langle x,v(u(y))\rangle$ et $\langle v(x),v(y)\rangle=\langle u(v(x)),y\rangle=\langle x,v(u(y))\rangle$... On conclut : pour tous $x,y$, $\langle x, v(u(y))\rangle = \langle u(v(x)), y\rangle = \langle x, u(v(y))\rangle$ (car $\langle u(v(x)),y\rangle=\langle v(x),v(y)\rangle$ et $\langle x,u(v(y))\rangle=\langle v(x),u(y)\rangle=\langle u(v(x)),y\rangle$). Donc $\langle x,(v\circ u-u\circ v)(y)\rangle=0$ pour tout $x$, d’où $v\circ u=u\circ v$.

---

# PROBLÈME — Matrices semblables

## Partie I

### Q8

Si $B=P^{-1}AP$ : $\mathrm{tr}(B)=\mathrm{tr}(A)$, $\det B=\det A$, $\mathrm{rg}(B)=\mathrm{rg}(A)$, et $\chi_B(X)=\det(XI-B)=\det(P^{-1}(XI-A)P)=\chi_A(X)$.

### Q9

$A=\begin{pmatrix}1&1&1\\0&2&0\\0&0&2\end{pmatrix}$, $B=\begin{pmatrix}1&0&0\\0&2&1\\0&0&2\end{pmatrix}$ : même trace 5, même det 4, même rang 3, même $\chi=(X-1)(X-2)^2$. $A$ est diagonalisable (triangulaire à valeurs propres 1, 2, 2 avec $\dim\ker(A-2I)=2$), $B$ ne l’est pas ($\mathrm{rg}(B-2I)=2$, donc $\dim\ker(B-2I)=1<2$) : **elles ne sont pas semblables**. Polynômes minimaux : $\pi_A=(X-1)(X-2)$, $\pi_B=(X-1)(X-2)^2$ : différents.

### Q10

$A=\begin{pmatrix}0&1&1\\1&0&0\\2&1&0\end{pmatrix}$, $B=\begin{pmatrix}0&1&0\\1&0&1\\1&2&0\end{pmatrix}$. On vérifie $\chi_A=\chi_B=X^3-3X-1$. Le discriminant de $X^3+pX+q$ vaut $-4p^3-27q^2=108-27=81>0$ : **$X^3-3X-1$ a trois racines réelles distinctes** $\alpha,\beta,\gamma$. Ainsi $A$ et $B$ sont diagonalisables dans $\mathbb R_3$ avec le même polynôme caractéristique scindé à racines simples : **elles sont semblables** (même matrice diagonale $\mathrm{diag}(\alpha,\beta,\gamma)$ dans des bases de vecteurs propres). Première méthode : dans la base $(e_1,e_2,e_3)$ associée à $A$, chercher une base $(f_1,f_2,f_3)$ telle que la matrice de $u$ soit $B$ (par exemple $f_1=e_2$, etc.).

### Q11

$u$ canoniquement associé à $A$, de rang 1 : il existe $a,b$ tels que $u(x)=\langle a,x\rangle\,b$. $\mathrm{Im}\,u=\mathrm{Vect}(b)$ et $\ker u=a^\perp$. Si $b\neq0$, on complète une base de $\ker u$ par $b$ : dans cette base, la matrice de $u$ est $U$ avec $a_n=\langle a,b\rangle=\mathrm{tr}(A)$ et $a_i=0$ pour $i<n$. Donc
$$\boxed{A\text{ est semblable à }U=\begin{pmatrix}0&\cdots&0&a_1\\\vdots&&\vdots&a_2\\\vdots&&\vdots&\vdots\\0&\cdots&0&a_n\end{pmatrix}\text{ avec }(a_1,\dots,a_n)=(0,\dots,0,\mathrm{tr}A).}$$

### Q12

$u$ rang 1, $u\circ u\neq0$. D’après Q11, $u$ est semblable à $U$ avec $a_n=\lambda=\mathrm{tr}(u)\neq0$ (car $u^2\neq0$ implique $\lambda\neq0$ : $U^2$ a pour seul coefficient non nul $\lambda^2$ en $(n,n)$). Alors $U^2=\lambda U$, donc $u^2=\lambda u$ avec $\lambda\neq0$ : le polynôme $X(X-\lambda)$ est annulateur, scindé à racines simples : **$u$ est diagonalisable**.

### Q13

Une matrice symétrique à coefficients **complexes** n’est pas nécessairement diagonalisable (le théorème spectral exige la matrice hermitienne). Contre-exemple : $A=\begin{pmatrix}2i&1\\1&0\end{pmatrix}$ est symétrique ($A^T=A$), de polynôme caractéristique $X^2-2iX-1=(X-i)^2$, et $\mathrm{rg}(A-iI)=1$ donc $\dim\ker(A-iI)=1<2$ : non diagonalisable.

### Q14

$$A=\begin{pmatrix}\alpha&\beta&\alpha&\beta\\\beta&\alpha&\beta&\alpha\\\alpha&\beta&\alpha&\beta\\\beta&\alpha&\beta&\alpha\end{pmatrix}.$$
Les lignes 1 et 3 sont égales, les lignes 2 et 4 sont égales, et $L_2=\dfrac\beta\alpha L_1$ : **rang 1**, donc $0$ est valeur propre (det nul). $v_1=(1,1,1,1)^T$ : $Av_1=2(\alpha+\beta)v_1$. $v_2=(1,-1,1,-1)^T$ : $Av_2=2(\alpha-\beta)v_2$. Comme $\alpha\neq\pm\beta$, $2(\alpha+\beta)\neq0$ et $2(\alpha-\beta)\neq0$, distincts de 0. Une base de vecteurs propres : $v_1$, $v_2$, complétée par deux vecteurs de $\ker A$ (de dimension 3−1=2... $\dim\ker A=4-1=3$, dont $v_1,v_2$... non : $v_1,v_2\notin\ker A$. $\ker A$ est de dimension 3 et contient par exemple $(1,0,-1,0)^T$ et $(0,1,0,-1)^T$). Base : $(v_1, v_2, (1,0,-1,0)^T, (0,1,0,-1)^T)$.

### Q15

$A=\begin{pmatrix}\lambda&a\\0&\lambda\end{pmatrix}$, $B=\begin{pmatrix}\lambda&b\\0&\lambda\end{pmatrix}$ avec $a,b\neq0$. Posons $P=\begin{pmatrix}b/a&0\\0&1\end{pmatrix}$ (inversible) : $PAP^{-1}=\begin{pmatrix}\lambda&b\\0&\lambda\end{pmatrix}=B$. Donc **$A$ et $B$ sont semblables**.

## Partie II

### Q16

$B=P^{-1}AP$ avec $P=R+iS$ : $BP=(R+iS)B$... de $B=R^{-1}...$ : $AP=PB$ → $A(R+iS)=(R+iS)B$ → en prenant parties réelle et imaginaire : $AR=RB$ et $AS=SB$.

### Q17

$x\mapsto\det(R+xS)$ est un polynôme en $x$ (développement du déterminant). En $x=i$ : $\det(R+iS)=\det P\neq0$, donc ce polynôme n’est pas identiquement nul : il existe $x_0\in\mathbb R$ tel que $\det(R+x_0S)\neq0$, c’est-à-dire $R+x_0S$ **inversible réelle**.

### Q18

Pour ce $x_0$ : $(R+x_0S)B=RB+x_0SB=AR+x_0AS=A(R+x_0S)$, donc $B=(R+x_0S)^{-1}A(R+x_0S)$ avec $R+x_0S\in GL_n(\mathbb R)$ : **$A$ et $B$ sont semblables dans $M_n(\mathbb R)$**.

### Q19

$\chi_A=X^3+X=X(X-i)(X+i)$ scindé à racines simples sur $\mathbb C$ : $A$ est diagonalisable dans $M_3(\mathbb C)$, semblable à $\mathrm{diag}(0,i,-i)$. La matrice $B$ (matrice compagne de $X^3+X$) a même polynôme caractéristique scindé simple, donc est aussi semblable à $\mathrm{diag}(0,i,-i)$ sur $\mathbb C$. Par Q18, $A$ et $B$ sont **semblables dans $M_3(\mathbb R)$**.

## Partie III

### Q20

$n=2$. Si $\chi=\pi=(X-\lambda)^2$ : $A$ non diagonalisable, semblable au bloc de Jordan $\begin{pmatrix}\lambda&1\\0&\lambda\end{pmatrix}$ (unique à similitude près). Si $\chi=(X-\lambda)(X-\mu)$, $\lambda\neq\mu$ : diagonalisable, semblable à $\mathrm{diag}(\lambda,\mu)$. Si $\pi=X-\lambda$ : $A=\lambda I$. Dans tous les cas, $\chi$ et $\pi$ déterminent la classe de similitude : **$P_2$ est vraie**.

### Q21

$n=4$. Contre-exemple avec des matrices 0/1 :
$$C_1=\begin{pmatrix}0&1&0&0\\0&0&0&0\\0&0&0&1\\0&0&0&0\end{pmatrix}=J_2\oplus J_2,\qquad C_2=\begin{pmatrix}0&1&0&0\\0&0&0&0\\0&0&0&0\\0&0&0&0\end{pmatrix}=J_2\oplus0\oplus0.$$
Toutes deux ont $\chi=X^4$ et $\pi=X^2$, mais des rangs différents (2 et 1) : **elles ne sont pas semblables**. $P_4$ est fausse.
