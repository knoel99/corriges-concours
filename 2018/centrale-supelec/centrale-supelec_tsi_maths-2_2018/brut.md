# Centrale-Supélec TSI — Maths 2 2018 · Corrigé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | GPT-6.2 Astra | max · vitesse non renseignée | non renseignée | — |

## Présentation du sujet

L’épreuve dure 4 heures, calculatrices autorisées. Les 46 questions portent sur la résolution exacte et l’approximation numérique d’équations différentielles linéaires à coefficients constants. La partie I étudie la tension et l’énergie d’un condensateur ; la partie II examine la convergence, la consistance et la stabilité du schéma d’Euler explicite ; la partie III étudie un schéma d’Euler implicite pour un système à deux composantes.

## Partie I — Décharge et charge d’un condensateur

**I.A — Décharge**

### Q1
#### Solution

L’équation (I.1) équivaut à $(e^{t/\tau}u(t))'=0$. Ses solutions sur $\mathbb R_+$ sont donc les fonctions

$$\boxed{u(t)=k e^{-t/\tau},\qquad k\in\mathbb R.}$$

La condition initiale impose $k=u_0$.

### Q2
#### Solution

En régime de décharge, puisque $u_0>0$ et $\tau>0$, l’inégalité $u(t)<u_0/10$ équivaut à $t>\tau\ln 10$. L’instant de franchissement est donc

$$\boxed{t_1=\tau\ln 10.}$$

À cet instant il y a égalité ; l’inégalité serait stricte après $t_1$ si la décharge se poursuivait.

**I.B — Commutation à l’instant $t_1$**

### Q3
#### Solution

Posons $b=u_0/10$. L’écart $u-U$ vérifie l’équation homogène (I.1) et prend la valeur $b-U$ en $t_1$. Ainsi,

$$\boxed{u(t)=U+(b-U)e^{-(t-t_1)/\tau}\qquad (t\ge t_1).}$$

### Q4
#### Solution

Sur $[0,t_1]$, $u$ décroît strictement de $u_0$ à $b$. Pour $t>t_1$, sa dérivée vaut $(U-b)e^{-(t-t_1)/\tau}/\tau$. La tension est continue en $t_1$ et ses dérivées unilatérales sont

$$\begin{aligned}
u'_-(t_1)&=-\frac{b}{\tau},\\
u'_+(t_1)&=\frac{U-b}{\tau}.
\end{aligned}$$

- **Si $U<b$**, $u$ est strictement décroissante sur $\mathbb R_+$.
- **Si $U=b$**, $u$ est constante sur $[t_1,+\infty[$ après la décroissance initiale.
- **Si $U>b$**, $u$ est strictement croissante sur $[t_1,+\infty[$ ; son minimum vaut $b$.

Dans les trois cas, l’exponentielle de Q3 tend vers zéro, donc $\boxed{\lim_{t\to+\infty}u(t)=U}$.

### Q5
#### Solution

Les trois graphes ont le même arc initial, décroissant et convexe, de $(0,u_0)$ à $(t_1,b)$. Esquisses sans échelle, les pointillés indiquant le niveau limite :

```text
     U < b                    U = b                   U > b
 u₀ ●                     u₀ ●                    u₀ ●
     ╲                        ╲                       ╲       ····· U
      ╲__                      ╲__                     ╲       ___·
  b      ●╲__              b      ●──────────       b   ╲___●╱
             ──··· U
    0    t₁       → t        0    t₁       → t       0      t₁    → t
```

En effet, après $t_1$, $u''(t)=(b-U)e^{-(t-t_1)/\tau}/\tau^2$. **Le second arc est convexe au-dessus de l’asymptote $u=U$ si $U<b$, horizontal si $U=b$, concave au-dessous de l’asymptote si $U>b$.** Les pentes au raccord sont celles de Q4. Dans le troisième dessin, la hauteur de $U$ par rapport à $u_0$ n’est pas imposée.

**I.C — Énergie emmagasinée**

### Q6
#### Solution

Sur la phase de décharge, $Cuu'$ est la dérivée de $Cu^2/2$. Comme $E(0)=Cu_0^2/2$, l’intégration donne $E(t_1)=Cb^2/2$, soit

$$\boxed{E(t_1)=\frac{Cu_0^2}{200}.}$$

### Q7
#### Solution

Pour $t\ge t_1$, l’intégrale de $Cuu'$ vaut $C(u(t)^2-b^2)/2$. En ajoutant $E(t_1)$, on obtient

$$\boxed{E(t)=\frac{C}{2}u(t)^2.}$$

### Q8
#### Solution

Par Q4 et par continuité de la fonction carré, l’énergie admet la limite finie

$$\boxed{\lim_{t\to+\infty}E(t)=\frac{CU^2}{2}.}$$

## Partie II — La méthode d’Euler

**II.A — Résultats préliminaires**

**II.A.1)**

### Q9
#### Solution

La fonction $g:x\mapsto e^{-x}-1+x$ a pour dérivée $g'(x)=1-e^{-x}$. Celle-ci est négative sur $]-\infty,0[$ et positive sur $]0,+\infty[$. Le minimum de $g$ est donc $g(0)=0$. Ainsi,

$$\boxed{e^{-x}\ge 1-x\qquad (x\in\mathbb R),}$$

avec égalité seulement pour $x=0$.

### Q10
#### Solution

La courbe $c$ d’équation $y=e^{-x}$ a pour tangente en $(0,1)$ la droite $d$ d’équation $y=1-x$. **La courbe est au-dessus de la droite, avec pour seul point commun $(0,1)$.** La droite passe par $(1,0)$ ; la courbe a pour asymptote l’axe des abscisses en $+\infty$.

```text
 2,5  d     c        │
 2,0       d  c      │
 1,5            dc   │
 1,0                 ●
 0,5                 │    d c
0,25                 │       d     c
   0  ───────────────┼─────────d────────────→ x
−0,5                 │              d
                     0         1
```

**II.A.2)**

### Q11
#### Solution

Le quotient est le taux d’accroissement de $\ln$ entre $1$ et $1+\varepsilon$. La dérivabilité du logarithme en $1$ donne

$$\boxed{\lim_{\varepsilon\to0}\frac{\ln(1+\varepsilon)}{\varepsilon}=1.}$$

### Q12
#### Solution

Choisissons $N=\max(1,\lceil 2|x|\rceil)$. Pour tout $n\ge N$, on a $n>0$ et $|x|/n\le 1/2$, d’où

$$\boxed{-\frac12\le\frac{x}{n}\le\frac12.}$$

### Q13
#### Solution

Pour $n\ge N$, l’argument du logarithme est au moins $1/2$ et le dénominateur $1/n$ est non nul. Si $x=0$, le terme général est nul. Sinon,

$$\frac{\ln(1+x/n)}{1/n}=x\frac{\ln(1+x/n)}{x/n}.$$

Comme $x/n\to0$, Q11 donne, dans tous les cas,

$$\boxed{\lim_{n\to\infty}n\ln(1+x/n)=x.}$$

### Q14
#### Solution

Pour $n\ge N$, la base est positive et $(1+x/n)^n=\exp(n\ln(1+x/n))$. Par Q13 et par continuité de l’exponentielle,

$$\boxed{\lim_{n\to\infty}\left(1+\frac{x}{n}\right)^n=e^x.}$$

**II.A.3)**

### Q15
#### Solution

Pour $x\ne0$,

$$\frac{e^{-x}-1+x}{1-e^{-x}}=\frac{x}{1-e^{-x}}-1.$$

La dérivabilité de l’exponentielle en zéro donne $1-e^{-x}\sim x$. **La limite existe et vaut $0$.**

**II.B — Schéma d’approximation par la méthode d’Euler**

### Q16
#### Solution

La solution générale est un multiple de $e^{-\lambda t}$. La condition en zéro donne

$$\boxed{f(t)=c e^{-\lambda t}\qquad (0\le t\le T).}$$

### Q17
#### Solution

La droite de pente $-\lambda y_n$ passant par $(t_n,y_n)$ a pour équation

$$\boxed{D_n:\ y-y_n=-\lambda y_n(t-t_n).}$$

### Q18
#### Solution

L’abscisse augmente de $h$ entre $t_n$ et $t_{n+1}$. L’ordonnée sur $D_n$ augmente donc de $-\lambda h y_n$, ce qui donne

$$\boxed{y_{n+1}=(1-\lambda h)y_n.}$$

### Q19
#### Solution

Ici $f(t)=e^{-t}$ et chaque pas multiplie l’ordonnée numérique par $0{,}9$. Les trois droites de Q17 deviennent

$$\begin{aligned}
D_0 &: y=1-t,\\
D_1 &: y=0{,}990-0{,}900t,\\
D_2 &: y=0{,}972-0{,}810t.
\end{aligned}$$

**Points à placer**, avec la même abscisse pour les deux points de chaque ligne :

| $n$ | $t_n$ | $y_n$ | $f(t_n)$ à $10^{-3}$ près |
|---:|---:|---:|---:|
| 0 | 0,000 | 1,000 | 1,000 |
| 1 | 0,100 | 0,900 | 0,905 |
| 2 | 0,200 | 0,810 | 0,819 |
| 3 | 0,300 | 0,729 | 0,741 |

Graphique sur $[0,1]$ : `f` désigne l’exponentielle, `0`, `1`, `2` les droites correspondantes, `*` plusieurs tracés dans la même maille. `B` situe les deux points du tableau à l’abscisse considérée : seul le premier couple est exactement superposé.

```text
   y
1,00 │B
0,95 │2 *
0,90 │    B
0,85 │      *
0,80 │        B f
0,75 │          * B
0,70 │            * *
0,65 │              0 * f
0,60 │                0 * f f
0,55 │                  0 * 2 f
0,50 │                    0 1 2 f f
0,45 │                      0 1 2   f f f
0,40 │                        0 1 2       f f
0,35 │                          0 1 2         f
0,30 │                            0 1 2 2
0,25 │                              0 1 1 2
0,20 │                                0   1 2
0,15 │                                  0   1 2
0,10 │                                    0   1
0,05 │                                      0
0,00 └────────────────────────────────────────0 → t
      0       0,2     0,4     0,6     0,8     1
```

### Q20
#### Solution

La suite est géométrique de premier terme $c$ et de raison $1-\lambda h$. Ainsi,

$$\boxed{y_n=c(1-\lambda h)^n\qquad (0\le n\le N).}$$

### Q21
#### Solution

Avec $h=T/N$, on a $y_N=c(1-\lambda T/N)^N$. La Q14 appliquée à $x=-\lambda T$ donne

$$\boxed{\lim_{N\to\infty}y_N=c e^{-\lambda T}=f(T).}$$

**II.C — Étude de l’erreur de consistance du schéma d’approximation**

### Q22
#### Solution

Comme $t_n=t_{n-1}+h$, on a $f(t_n)=c e^{-\lambda t_{n-1}}e^{-\lambda h}$. La définition du défaut donne, pour $1\le n\le N$,

$$\boxed{\varepsilon_n(h)=c e^{-\lambda t_{n-1}}\bigl(e^{-\lambda h}-1+\lambda h\bigr).}$$

### Q23
#### Solution

D’après Q9, l’écart $e^{-\lambda h}-1+\lambda h$ est strictement positif car $\lambda h>0$. L’exponentielle $e^{-\lambda t_{n-1}}$ étant positive, **le produit demandé est strictement positif**.

### Q24
#### Solution

D’après Q22–Q23, on peut sortir de la somme le facteur $|c|(e^{-\lambda h}-1+\lambda h)$. Il reste une somme géométrique de raison $q=e^{-\lambda h}\ne1$ :

$$\sum_{n=1}^N e^{-\lambda t_{n-1}}=\frac{1-q^N}{1-q}.$$

Puisque $Nh=T$, il vient

$$\boxed{\varepsilon(h)=|c|\bigl(e^{-\lambda h}-1+\lambda h\bigr)\frac{1-e^{-\lambda T}}{1-e^{-\lambda h}}.}$$

### Q25
#### Solution

Dans Q24, le facteur $|c|(1-e^{-\lambda T})$ est indépendant de $h$. Le quotient restant tend vers zéro d’après Q15 avec $x=\lambda h$. Ainsi, pour $h=T/N\to0$,

$$\boxed{\varepsilon(h)\longrightarrow0.}$$

**Le schéma est consistant.**

**II.D — Étude de la stabilité du schéma d’approximation**

**II.D.1)**

### Q26
#### Solution

On a $1-a=\lambda h>0$. Ainsi **$r=\eta/(1-a)$ est bien défini**.

### Q27
#### Solution

En soustrayant $y_{n+1}=ay_n$ de $z_{n+1}=az_n+\eta$, on obtient

$$\boxed{u_{n+1}=a u_n+\eta,\qquad u_0=z_0-y_0.}$$

### Q28
#### Solution

La définition de $r$ donne $ar+\eta=r$. En soustrayant cette égalité de la récurrence de Q27, on obtient $v_{n+1}=a v_n$. Par conséquent,

$$\boxed{v_n=a^n\left(z_0-y_0-\frac{\eta}{1-a}\right).}$$

Comme $u_n=r+v_n$,

$$\boxed{u_n=\frac{\eta}{1-a}+a^n\left(z_0-y_0-\frac{\eta}{1-a}\right).}$$

**II.D.2)**

### Q29
#### Solution

Si $|a|\le1$, la formule de Q28 donne $|u_n|\le |r|+|u_0-r|$. Si $|a|>1$, elle donne

$$|u_n|\ge |a|^n|u_0-r|-|r|.$$

Ce minorant tend vers $+\infty$ puisque $u_0\ne r$. **La suite est donc bornée si et seulement si $|a|\le1$.**

### Q30
#### Solution

Si $|a|\le1$, la borne précédente vaut pour toute valeur de $\eta$. Si $|a|>1$, il suffit de choisir $\eta\ne(1-a)u_0$ pour avoir $u_0\ne r$ et une suite non bornée. La condition cherchée est donc $|1-\lambda h|\le1$, soit, puisque $h,\lambda>0$,

$$\boxed{0<h\le\frac{2}{\lambda}.}$$

### Q31
#### Solution

Prenons $\boxed{h=3/100}$. Alors $a=-2$ et la solution exacte vérifie $f(t_n)=e^{-3n}$, donc $0<f(t_n)\le1$. En revanche, l’erreur initiale est nulle et $r=\eta/3\ne0$. Ainsi,

$$u_n=\frac{\eta}{3}\bigl(1-(-2)^n\bigr),$$

**suite non bornée**.

## Partie III — Étude de la stabilité d’un schéma numérique dans le cas d’un système différentiel

**III.A — Étude d’un système différentiel**

**III.A.1)**

### Q32
#### Solution

La première ligne donne les coefficients de $y_1,y_2$ dans $y'_1$, la seconde ceux dans $y'_2$. **La matrice du système est**

$$A=\frac12\begin{pmatrix}-3&1\\1&-3\end{pmatrix}.$$

### Q33
#### Solution

$A$ est réelle symétrique. **Elle est diagonalisable dans une base orthonormée** par le théorème spectral.

### Q34
#### Solution

Le polynôme caractéristique de $A$ est

$$\begin{aligned}
\det(sI_2-A)&=(s+3/2)^2-1/4\\
&=(s+1)(s+2).
\end{aligned}$$

Dans la base orthonormée de Q33, on ordonne les vecteurs propres suivant les valeurs propres $-1$ puis $-2$. La matrice $P$ ayant ces vecteurs pour colonnes est orthogonale et vérifie $\boxed{P^{-1}AP=D}$.

### Q35
#### Solution

Les équations sont $x'_1=-x_1$ et $x'_2=-2x_2$. **Les solutions sont exactement les fonctions**

$$X(t)=\begin{pmatrix}\alpha e^{-t}\\ \beta e^{-2t}\end{pmatrix},\qquad (\alpha,\beta)\in\mathbb R^2.$$

**III.A.2)**

### Q36
#### Solution

Dans la base propre de Q34,

$$P^{-1}(I_2-hA)P=\begin{pmatrix}1+h&0\\0&1+2h\end{pmatrix}.$$

Les deux coefficients diagonaux sont strictement positifs pour $h>0$. **La matrice $I_2-hA$ est donc inversible.**

### Q37
#### Solution

Dans la même base, l’inversion remplace chacun des coefficients diagonaux de Q36 par son inverse. En élevant ensuite à la puissance $n$, on obtient

$$P^{-1}B_h^nP=\begin{pmatrix}(1+h)^{-n}&0\\0&(1+2h)^{-n}\end{pmatrix}.$$

**C’est la similitude demandée**, y compris pour $n=0$.

### Q38
#### Solution

Posons $P^{-1}U=\begin{pmatrix}\xi_1\\\xi_2\end{pmatrix}$. D’après Q37,

$$B_h^nU=P\begin{pmatrix}(1+h)^{-n}\xi_1\\(1+2h)^{-n}\xi_2\end{pmatrix}.$$

Les deux coordonnées dans la base propre tendent vers zéro puisque $h>0$. Donc $\boxed{B_h^n U\to 0_{\mathbb R^2}}$.

**III.B — Méthode d’Euler**

### Q39
#### Solution

$F$ est solution du système, donc dérivable composante par composante. Le quotient proposé est son taux d’accroissement entre $t-h$ et $t$. Pour $t\in]0,T]$, avec $t-h$ dans le domaine de $F$ (dérivée à gauche en $T$),

$$\boxed{\lim_{h\to0}\frac{F(t)-F(t-h)}{h}=AF(t),}$$

car $F'(t)=AF(t)$.

### Q40
#### Solution

Au rang $n+1$, la relation du schéma s’écrit $(I_2-hA)Y_{n+1}=Y_n$. L’inversion est licite par Q36. Ainsi,

$$\boxed{Y_{n+1}=B_hY_n\qquad (0\le n<N).}$$

### Q41
#### Solution

L’itération de Q40 donne $\boxed{Y_N=B_h^N Y_0}$.

### Q42
#### Solution

Par soustraction des deux récurrences et par linéarité de $B_h$,

$$\boxed{U_{n+1}=B_hU_n+V.}$$

### Q43
#### Solution

Dans la base propre utilisée en Q37, les coefficients diagonaux de $I_2-B_h$ sont $h/(1+h)$ et $2h/(1+2h)$. Ils sont strictement positifs. **La matrice $I_2-B_h$ est donc inversible.**

### Q44
#### Solution

La définition de $U_\infty$ donne $U_\infty=B_hU_\infty+V$. En soustrayant cette égalité de celle de Q42, on obtient

$$\boxed{U_{n+1}-U_\infty=B_h(U_n-U_\infty).}$$

### Q45
#### Solution

Par itération, $U_n-U_\infty=B_h^n(U_0-U_\infty)$. En développant,

$$\boxed{U_n=(I_2-B_h^n)U_\infty+B_h^nU_0.}$$

### Q46
#### Solution

Par Q38 appliquée à $U_0-U_\infty$, l’écart $U_n-U_\infty$ tend vers zéro. **La suite $(U_n)$ converge vers $U_\infty$ et est donc bornée**, pour tout $V\in\mathbb R^2$ et tout pas fixé $h>0$.

## Bilan

La tension relaxe exponentiellement vers la tension d’équilibre de chaque phase. En temps discret, Euler explicite converge au temps fixé $T$ et est consistant ; face à une perturbation constante répétée, son facteur $1-\lambda h$ impose la condition $\lambda h\le2$ pour la bornitude à long terme. Pour le système de la partie III, les deux facteurs d’Euler implicite ont un module strictement inférieur à $1$ pour tout $h>0$ : l’erreur converge vers un point fixe.
