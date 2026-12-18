# CCINP TPC — Maths 2020 · Corrigé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | mistral-large-4 | high · vitesse non renseignée | non renseignée | — |
| Révision | Claude Opus 5.5 | max · standard | 18/12/2026 | [voir le diff](https://github.com/knoel99/corriges-concours/commit/f37e500da973523a2abae753da6660df4bd38555#diff-fbe707fa06b3bb184d1043dd4b6510a75b5c88e4921ce39adfa90fe05cabc9ba) |

## Présentation du sujet

Épreuve de Mathématiques du concours CCINP, filière TPC, session 2020 (épreuve TPC1M, lundi 4 mai, 8 h – 12 h, calculatrices autorisées). Le sujet comporte **trois exercices indépendants et 25 questions** :

- **Exercice 1 (Q1–Q6)** — algèbre linéaire : étude d'une matrice $M_a\in M_3(\mathbb R)$ dépendant d'un paramètre réel $a$ (inversibilité, rang, vecteur propre, polynôme caractéristique, diagonalisabilité), construction d'une base de Jordan dans les cas $a=2$ et $a\neq 2$, puis application à une suite récurrente linéaire d'ordre 3.
- **Exercice 2 (Q7–Q15)** — probabilités : nombre $X_n$ d'élèves distincts interrogés au hasard après $n$ questions parmi $N$ élèves (problème du « collecteur de coupons ») ; loi de $X_2$, relation de récurrence sur la loi de $X_n$, matrice de transition $A_N$, cas $N=5$, espérance $E(X_n)$.
- **Exercice 3 (Q16–Q25)** — analyse : séries de Gregory $G_\alpha=\sum_{n\geq 0}(-1)^n\frac{\alpha^n}{2n+1}$ ; convergence de $G_1$ par les suites adjacentes, série de Fourier de la fonction créneau impaire et théorème de Dirichlet (somme de $G_1$ : formule de Leibniz), convergence absolue pour $\alpha\in]0,1[$ et expression de $G(\alpha)$ à l'aide de $\arctan$ via les séries entières.

**Remarque sur l'énoncé** : l'intitulé de Q5 (« Étude du cas $a\neq-2$ ») contredit son texte, qui suppose $a\in\mathbb R\setminus\{2\}$. C'est cette seconde hypothèse, la seule cohérente avec la question, qui est retenue (voir Q5). Le tracé demandé en Q18 est donné par un tableau de valeurs et un schéma en texte.

On étudie dans l'exercice 1 la matrice :

$$M_a=\begin{pmatrix}0&1&0\\0&0&1\\-2a^2&-(a^2+4a)&-(2a+2)\end{pmatrix}$$

## Exercice 1 — Réduction de $M_a$ et suite récurrente (Q1–Q6)

### Q1
#### Solution
a) En développant le déterminant par rapport à la première ligne :

$$\det M_a=-\det\begin{pmatrix}0&1\\-2a^2&-(2a+2)\end{pmatrix}$$

$$\det M_a=-2a^2$$

Donc :

$$\boxed{M_a\text{ inversible}\iff a\neq 0}$$

b) Pour $a=0$ :

$$M_0=\begin{pmatrix}0&1&0\\0&0&1\\0&0&-2\end{pmatrix}$$

La troisième ligne vaut $-2$ fois la deuxième, et les deux premières lignes sont indépendantes :

$$\boxed{\operatorname{rg} M_0=2}$$

### Q2
#### Solution
$$M_aU=\begin{pmatrix}-2\\4\\-2a^2+2(a^2+4a)-4(2a+2)\end{pmatrix}$$

La troisième composante vaut $-2a^2+2a^2+8a-8a-8=-8$, donc :

$$M_aU=\begin{pmatrix}-2\\4\\-8\end{pmatrix}$$

$$\boxed{M_aU=-2U}$$

$U$ est vecteur propre de $M_a$ pour la valeur propre :

$$\boxed{\lambda=-2}$$

Le sous-espace propre $E_{-2}=\ker(M_a+2I)$ est donné par le système :

$$\begin{pmatrix}2&1&0\\0&2&1\\-2a^2&-(a^2+4a)&-2a\end{pmatrix}\begin{pmatrix}x\\y\\z\end{pmatrix}=\begin{pmatrix}0\\0\\0\end{pmatrix}$$

Les deux premières équations donnent $x=-y/2$ et $z=-2y$, et la troisième est alors automatiquement satisfaite. Ainsi (c'est la droite engendrée par $U$) :

$$\boxed{E_{-2}=\operatorname{Vect}\begin{pmatrix}1\\-2\\4\end{pmatrix}}$$

### Q3
#### Solution
a) On note $X$ l'indéterminée ($\lambda$ désigne déjà la valeur propre $-2$) et $\chi_{M_a}(X)=\det(XI_3-M_a)$. En développant par rapport à la première colonne :

$$\chi_{M_a}(X)=\begin{vmatrix}X&-1&0\\0&X&-1\\2a^2&a^2+4a&X+2a+2\end{vmatrix}$$

$$\chi_{M_a}(X)=X\begin{vmatrix}X&-1\\a^2+4a&X+2a+2\end{vmatrix}+2a^2\begin{vmatrix}-1&0\\X&-1\end{vmatrix}$$

$$\chi_{M_a}(X)=X\bigl(X^2+(2a+2)X+a^2+4a\bigr)+2a^2$$

$$\boxed{\chi_{M_a}(X)=X^3+(2a+2)X^2+(a^2+4a)X+2a^2}$$

b) Sachant que $-2$ est racine (Q2), on vérifie en développant :

$$\begin{aligned}(X+2)(X+a)^2&=(X+2)(X^2+2aX+a^2)\\&=X^3+(2a+2)X^2+(a^2+4a)X+2a^2\end{aligned}$$

$$\chi_{M_a}(X)=(X+2)(X+a)^2$$

Ainsi $-a$ est racine de $\chi_{M_a}$ de multiplicité au moins 2 (exactement 2 si $a\neq2$, 3 si $a=2$) :

$$\boxed{-a\text{ est une valeur propre multiple de }M_a}$$

c) Le polynôme $\chi_{M_a}$ étant scindé sur $\mathbb R$, $M_a$ est diagonalisable si et seulement si, pour chaque valeur propre, la dimension du sous-espace propre égale sa multiplicité algébrique. D'après Q2, $\dim E_{-2}=1$.

- Si $a=2$ : $-a=-2=\lambda$, unique valeur propre $-2$, de multiplicité 3, et $\dim E_{-2}=1<3$.
- Si $a\neq 2$ : les valeurs propres sont $-2$ (simple) et $-a$ (double). Pour $a\neq 0$, les deux premières lignes de $M_a+aI$ sont indépendantes et la troisième est combinaison linéaire des deux premières, donc $\operatorname{rg}(M_a+aI)=2$ et $\dim E_{-a}=1<2$. Pour $a=0$, $E_0=\ker M_0=\operatorname{Vect}(e_1)$ est de dimension 1, inférieure à la multiplicité 2.

Dans tous les cas :

$$\boxed{M_a\text{ n'est pas diagonalisable}}$$

### Q4
#### Solution
a) On cherche $\varepsilon_2$ tel que $(M_2+2I)\varepsilon_2=\varepsilon_1$, avec

$$M_2=\begin{pmatrix}0&1&0\\0&0&1\\-8&-12&-6\end{pmatrix}$$

Le système s'écrit $2x+y=1$, $2y+z=-2$, $-8x-12y-4z=4$ ; la troisième équation est conséquence des deux premières. En prenant $x=0$, on obtient :

$$\boxed{\varepsilon_2=\begin{pmatrix}0\\1\\-4\end{pmatrix}}$$

Vérification : $f(\varepsilon_2)=M_2\varepsilon_2=(1,-4,12)^T$ et $-2\varepsilon_2+\varepsilon_1=(1,-4,12)^T$.

b) On cherche $\varepsilon_3$ tel que $(M_2+2I)\varepsilon_3=\varepsilon_2$, soit $2x+y=0$, $2y+z=1$ (la troisième équation est ici encore conséquence des deux premières). En prenant $x=0$ :

$$\varepsilon_3=\begin{pmatrix}0\\0\\1\end{pmatrix}$$

La matrice de la famille $B=(\varepsilon_1,\varepsilon_2,\varepsilon_3)$ dans la base canonique est

$$\begin{pmatrix}1&0&0\\-2&1&0\\4&-4&1\end{pmatrix}$$

de déterminant $1\neq 0$ : $B$ est une base de $\mathbb R^3$. On a $f(\varepsilon_1)=-2\varepsilon_1$, $f(\varepsilon_2)=\varepsilon_1-2\varepsilon_2$ et $f(\varepsilon_3)=\varepsilon_2-2\varepsilon_3$, donc la matrice de $f$ dans $B$ est :

$$\boxed{\begin{pmatrix}-2&1&0\\0&-2&1\\0&0&-2\end{pmatrix}=T}$$

### Q5
#### Solution
*Remarque sur l'énoncé* : l'intitulé « Étude du cas $a\neq-2$ » est une coquille. L'hypothèse utile est celle du texte, $a\in\mathbb R\setminus\{2\}$ : c'est elle qui garantit $-a\neq-2$ et $\det P\neq0$.

a) D'après Q3, $\chi_{M_a}=(X+2)(X+a)^2$ : les valeurs propres réelles de $M_a$ sont $-2$ et $-a$. Comme $a\neq 2$, on a $-a\neq-2=\lambda$ : ce sont exactement deux valeurs propres distinctes, $\lambda=-2$ et $-a$.

b) Posons $V=(1,y,z)^T$. La condition $(M_a+aI)V=0$ donne $a+y=0$ et $ay+z=0$, soit $y=-a$ et $z=a^2$ (la troisième équation est alors satisfaite). Donc :

$$\boxed{V=\begin{pmatrix}1\\-a\\a^2\end{pmatrix}}$$

c) On cherche $W=(x,y,z)^T$ tel que $(M_a+aI)W=V$, c'est-à-dire $M_aW=V-aW$. Cela donne $ax+y=1$ et $ay+z=-a$, la troisième équation étant conséquence des deux premières. Avec $x=0$, comme l'impose l'énoncé :

$$\boxed{W=\begin{pmatrix}0\\1\\-2a\end{pmatrix}}$$

d) Posons $P=(U\mid V\mid W)$ :

$$P=\begin{pmatrix}1&1&0\\-2&-a&1\\4&a^2&-2a\end{pmatrix}$$

$$\det P=(a-2)^2\neq 0$$

puisque $a\neq 2$ : $P$ est inversible. Comme $M_aU=\lambda U$, $M_aV=-aV$ et $M_aW=V-aW$, on a $M_aP=PT_a$ avec

$$T_a=\begin{pmatrix}\lambda&0&0\\0&-a&1\\0&0&-a\end{pmatrix}$$

Donc :

$$\boxed{M_a=PT_aP^{-1}}$$

### Q6
#### Solution
a) Par définition de la suite :

$$X_{n+1}=\begin{pmatrix}u_{n+1}\\u_{n+2}\\u_{n+3}\end{pmatrix}$$

$$X_{n+1}=\begin{pmatrix}0&1&0\\0&0&1\\-18&3&4\end{pmatrix}X_n$$

Donc $A=\begin{pmatrix}0&1&0\\0&0&1\\-18&3&4\end{pmatrix}$. C'est $M_a$ pour $a=-3$ (car $-2a^2=-18$, $-(a^2+4a)=3$ et $-(2a+2)=4$) :

$$\boxed{A=M_{-3}}$$

b) D'après Q5 avec $a=-3\neq 2$ ($\lambda=-2$, $U=(1,-2,4)^T$, $V=(1,3,9)^T$, $W=(0,1,6)^T$) :

$$T=\begin{pmatrix}-2&0&0\\0&3&1\\0&0&3\end{pmatrix}$$

$$P=\begin{pmatrix}1&1&0\\-2&3&1\\4&9&6\end{pmatrix}$$

avec $\det P=(-3-2)^2=25\neq 0$, et :

$$\boxed{A=PTP^{-1}}$$

c) Posons $D=\begin{pmatrix}-2&0&0\\0&3&0\\0&0&3\end{pmatrix}$ et $N=\begin{pmatrix}0&0&0\\0&0&1\\0&0&0\end{pmatrix}$, de sorte que $T=D+N$. On a $N^2=0$ et $DN=ND=3N$, car les coefficients diagonaux de $D$ en positions 2 et 3 sont égaux. Par la formule du binôme de Newton :

$$T^n=D^n+nD^{n-1}N$$

Ce qui donne, pour tout $n\in\mathbb N$ :

$$\boxed{T^n=\begin{pmatrix}(-2)^n&0&0\\0&3^n&n\,3^{n-1}\\0&0&3^n\end{pmatrix}}$$

d) Comme $X_n=A^nX_0$ et $A=PTP^{-1}$ :

$$\boxed{X_n=PT^nP^{-1}X_0}$$

## Exercice 2 — Nombre d'élèves distincts interrogés (Q7–Q15)

Rappel du cadre : $N$ élèves $E_1,\dots,E_N$ ; à chaque question, un élève est désigné uniformément au hasard, indépendamment des désignations précédentes ; $X_n$ est le nombre d'élèves distincts interrogés sur l'ensemble des $n$ premières questions ; $U_n=\bigl(P(X_n=1),\dots,P(X_n=N)\bigr)^T$.

**Partie I — Étude de $X_2$ (Q7–Q9).**

### Q7
#### Solution
Après deux questions, on a interrogé 1 ou 2 élèves distincts. Si $N\geq2$, les deux valeurs sont atteintes (même élève deux fois, ou deux élèves différents) :

$$\boxed{X_2(\Omega)=\{1,2\}\text{ si }N\geq2}$$

Si $N=1$, on a $X_2(\Omega)=\{1\}$ ; les formules de Q8 restent valables, avec $P(X_2=2)=0$.

### Q8
#### Solution
$X_2=1$ si et seulement si le même élève a été désigné aux deux questions. Il y a $N$ tels tirages sur $N^2$ tirages équiprobables :

$$P(X_2=1)=N\times\frac{1}{N^2}$$

$$\boxed{P(X_2=1)=\frac1N}$$

$$P(X_2=2)=1-\frac1N$$

$$\boxed{P(X_2=2)=\frac{N-1}{N}}$$

### Q9
#### Solution
$$E(X_2)=1\times\frac1N+2\times\frac{N-1}{N}$$

$$\boxed{E(X_2)=2-\frac1N}$$

**Partie II — Modélisation dans le cas général (Q10–Q11).**

### Q10
#### Solution
a) On ne peut pas interroger plus d'élèves distincts que de questions posées, ni plus que $N$. Inversement, chaque entier $k\in[\![1,\min(n,N)]\!]$ est atteint : interroger $E_1,\dots,E_k$, puis $E_k$ pour les questions restantes.

$$\boxed{X_n(\Omega)=[\![1,\min(n,N)]\!]}$$

b) Si $n<N$, avoir interrogé $i\geq n+1$ élèves distincts en $n$ questions est impossible ; pour $i\in[\![n+1,N]\!]$ :

$$\boxed{P(X_n=i)=0}$$

c) $X_n=1$ si et seulement si les $n$ questions ont désigné le même élève, soit $N$ tirages sur $N^n$ :

$$P(X_n=1)=N\times\left(\frac1N\right)^n$$

$$\boxed{P(X_n=1)=\frac{1}{N^{\,n-1}}}$$

d) Soit $i\in[\![2,N]\!]$. Une question ajoute au plus un nouvel élève, donc $X_n-X_{n-1}\in\{0,1\}$, et l'événement $\{X_n=i\}$ se décompose suivant la valeur de $X_{n-1}$ :

$$\{X_n=i\}=\bigl(\{X_n=i\}\cap\{X_{n-1}=i\}\bigr)\cup\bigl(\{X_n=i\}\cap\{X_{n-1}=i-1\}\bigr)$$

Si $X_{n-1}=i$, on a $X_n=i$ exactement lorsque la $n$-ième question désigne l'un des $i$ élèves déjà interrogés, événement de probabilité $i/N$, indépendant des $n-1$ premières questions. Si $X_{n-1}=i-1$, on a $X_n=i$ exactement lorsque la $n$-ième question désigne un élève nouveau, événement de probabilité $(N-i+1)/N$. Par la formule des probabilités totales :

$$\boxed{P(X_n=i)=\frac{i}{N}P(X_{n-1}=i)+\frac{N-i+1}{N}P(X_{n-1}=i-1)}$$

### Q11
#### Solution
D'après Q10c, $P(X_n=1)=\frac1N P(X_{n-1}=1)$, et d'après Q10d, pour $i\geq 2$ :

$$P(X_n=i)=\frac{N-i+1}{N}P(X_{n-1}=i-1)+\frac{i}{N}P(X_{n-1}=i)$$

Il existe donc $A_N=(a_{ij})\in M_N(\mathbb R)$ telle que $U_n=A_NU_{n-1}$ pour tout $n\geq 2$, avec $a_{ii}=i/N$, $a_{i,i-1}=(N-i+1)/N$ pour $i\geq 2$, et $a_{ij}=0$ sinon. $A_N$ est bidiagonale inférieure :

$$A_N=\begin{pmatrix}\frac1N&0&0&\cdots&0\\ \frac{N-1}{N}&\frac2N&0&\ddots&\vdots\\ 0&\frac{N-2}{N}&\frac3N&\ddots&0\\ \vdots&\ddots&\ddots&\ddots&0\\ 0&\cdots&0&\frac1N&1\end{pmatrix}$$

**Partie III — Cas particulier $N=5$ (Q12–Q15).**

### Q12
#### Solution
D'après Q11, $A_5$ a pour coefficients $a_{ii}=i/5$ et $a_{i,i-1}=(6-i)/5$ :

$$A_5=\begin{pmatrix}\frac15&0&0&0&0\\ \frac45&\frac25&0&0&0\\ 0&\frac35&\frac35&0&0\\ 0&0&\frac25&\frac45&0\\ 0&0&0&\frac15&1\end{pmatrix}$$

C'est bien la matrice de l'énoncé, écrite avec le dénominateur commun 5. Ainsi, pour tout $n\geq 2$ :

$$\boxed{U_n=A_5U_{n-1}}$$

### Q13
#### Solution
Montrons d'abord que, pour tout $k\in[\![1,5]\!]$, $V_k$ est vecteur propre de $A_5$ pour la valeur propre $k/5$.

Pour $Y=(y_1,\dots,y_5)^T$, la $i$-ème composante de $5A_5Y$ vaut $(6-i)\,y_{i-1}+i\,y_i$, avec $y_0=0$. D'où :

| $k$ | composantes de $5A_5V_k$ | conclusion |
|---|---|---|
| 1 | $(1,\ 4-8,\ -12+18,\ 12-16,\ -4+5)=(1,-4,6,-4,1)$ | $A_5V_1=\frac15V_1$ |
| 2 | $(0,\ 2,\ 3-9,\ -6+12,\ 3-5)=(0,2,-6,6,-2)$ | $A_5V_2=\frac25V_2$ |
| 3 | $(0,\ 0,\ 3,\ 2-8,\ -2+5)=(0,0,3,-6,3)$ | $A_5V_3=\frac35V_3$ |
| 4 | $(0,\ 0,\ 0,\ 4,\ 1-5)=(0,0,0,4,-4)$ | $A_5V_4=\frac45V_4$ |
| 5 | $(0,0,0,0,5)$ | $A_5V_5=V_5$ |

Ainsi, pour tout $k$ :

$$A_5V_k=\frac{k}{5}V_k$$

**Initialisation** ($n=1$) : $U_1=(1,0,0,0,0)^T$ (on a toujours $X_1=1$). Composante par composante :

$$V_1+4V_2+6V_3+4V_4+V_5=\begin{pmatrix}1\\-4+4\\6-12+6\\-4+12-12+4\\1-4+6-4+1\end{pmatrix}$$

Toutes les composantes sont nulles sauf la première, égale à 1, donc :

$$U_1=V_1+4V_2+6V_3+4V_4+V_5$$

**Hérédité** : supposons $U_n=\sum_{k=1}^{5}c_k\left(\frac{k}{5}\right)^{n-1}V_k$ avec $(c_1,c_2,c_3,c_4,c_5)=(1,4,6,4,1)$. Alors, par linéarité et puisque $A_5V_k=\frac{k}{5}V_k$ :

$$U_{n+1}=A_5U_n$$

$$U_{n+1}=\sum_{k=1}^{5}c_k\left(\frac{k}{5}\right)^{n}V_k$$

ce qui est la formule au rang $n+1$. La récurrence est établie :

$$\boxed{U_n=\frac{1}{5^{n-1}}V_1+\frac{4\cdot2^{n-1}}{5^{n-1}}V_2+\frac{6\cdot3^{n-1}}{5^{n-1}}V_3+\frac{4\cdot4^{n-1}}{5^{n-1}}V_4+V_5}$$

### Q14
#### Solution
La loi de $X_n$ se lit sur les composantes de $U_n$ ; en notant $(V_k)_i$ la $i$-ème composante de $V_k$ :

$$P(X_n=1)=\frac{1}{5^{n-1}}$$

$$P(X_n=2)=\frac{4(2^{n-1}-1)}{5^{n-1}}$$

$$P(X_n=3)=\frac{6(3^{n-1}-2^n+1)}{5^{n-1}}$$

$$P(X_n=4)=\frac{4(4^{n-1}-3^n+3\cdot2^{n-1}-1)}{5^{n-1}}$$

$$P(X_n=5)=1+\frac{1-4\cdot2^{n-1}+6\cdot3^{n-1}-4^{n}}{5^{n-1}}$$

### Q15
#### Solution
a) $X_n$ prend ses valeurs dans l'ensemble fini $[\![1,N]\!]$ : c'est une variable aléatoire bornée, qui admet donc une espérance, $E(X_n)=\sum_{i=1}^{N}i\,P(X_n=i)$.

b) Une suite constante $\lambda_n=\lambda$ vérifiant $\lambda_{n+1}=\frac45\lambda_n+1$ est solution de $\lambda=\frac45\lambda+1$, soit :

$$\boxed{\lambda=5}$$

c) Posons $v_n=u_n-\lambda=u_n-5$. Alors :

$$v_{n+1}=u_{n+1}-5$$

$$v_{n+1}=\frac45u_n+1-5$$

$$v_{n+1}=\frac45(u_n-5)$$

$$\boxed{v_{n+1}=\frac45\,v_n}$$

La suite $(v_n)$ est géométrique de raison $\frac45$. Comme $v_1=u_1-5=E(X_1)-5=1-5=-4$ :

$$\boxed{v_n=-4\left(\frac45\right)^{n-1}}$$

d)

$$\boxed{u_n=5-4\left(\frac45\right)^{n-1}}$$

Vérification : pour $n=2$, $u_2=5-4\times\frac45=5-\frac{16}{5}=\frac95$, ce qui coïncide avec $E(X_2)=2-\frac15=\frac95$ calculée en Q9 (avec $N=5$). Le résultat est compatible.

e) Puisque $\left|\frac45\right|<1$ :

$$\boxed{\lim_{n\to+\infty}E(X_n)=5}$$

**Interprétation** : le nombre moyen d'élèves distincts interrogés tend vers l'effectif $N=5$ de la classe. Après un grand nombre de questions, on s'attend à ce que tous les élèves aient été interrogés ; d'ailleurs $P(X_n=5)\to1$ d'après Q14.

## Exercice 3 — Séries de Gregory (Q16–Q25)

**Partie I — Convergence de $G_1$ (Q16–Q17).**

### Q16
#### Solution
La série des valeurs absolues a pour terme général $\frac{1}{2k+1}$, et $\frac{1}{2k+1}\sim\frac{1}{2k}$ au voisinage de $+\infty$ ; la série harmonique diverge, donc par équivalence :

$$\boxed{G_1=\sum_{k\geq0}\frac{(-1)^k}{2k+1}\text{ n'est pas absolument convergente}}$$

### Q17
#### Solution
a) $v_n-u_n=S_{2n+1}-S_{2n}=g_{2n+1}$, donc :

$$v_n-u_n=\frac{-1}{4n+3}\leq 0$$

$$\boxed{v_n\leq u_n}$$

b)

$$u_{n+1}-u_n=g_{2n+1}+g_{2n+2}$$

$$u_{n+1}-u_n=\frac{-1}{4n+3}+\frac{1}{4n+5}$$

$$u_{n+1}-u_n=\frac{-2}{(4n+3)(4n+5)}\leq 0$$

$$\boxed{(u_n)\text{ est décroissante}}$$

c)

$$v_{n+1}-v_n=g_{2n+2}+g_{2n+3}$$

$$v_{n+1}-v_n=\frac{1}{4n+5}-\frac{1}{4n+7}$$

$$v_{n+1}-v_n=\frac{2}{(4n+5)(4n+7)}\geq 0$$

$$\boxed{(v_n)\text{ est croissante}}$$

d) D'après a) et la décroissance de $(u_n)$ : $v_n\leq u_n\leq u_0=g_0=1$. La suite $(v_n)$, croissante et majorée par $u_0=1$, est convergente ; notons $\ell_1$ sa limite :

$$\boxed{(v_n)\text{ converge vers }\ell_1}$$

e) De même, $(u_n)$ est décroissante et minorée par $v_0=g_0+g_1=\frac23$ (car $u_n\geq v_n\geq v_0$), donc convergente ; notons $\ell_2$ sa limite.

f) $u_n-v_n=\frac{1}{4n+3}\to 0$, donc $\ell_1=\ell_2$. Les deux suites extraites $(S_{2n})$ et $(S_{2n+1})$ convergent vers la même limite, donc $(S_n)$ converge : la série $G_1$ converge, et sa somme est

$$\sum_{n=0}^{+\infty}\frac{(-1)^n}{2n+1}=\ell_1$$

$$\boxed{\ell_1=\ell_2}$$

**Partie II — Série de Fourier, calcul de la somme de $G_1$ (Q18–Q21).**

### Q18
#### Solution
$f$ est $2\pi$-périodique, impaire, égale à 1 sur $]0,\pi[$, nulle en $0$ et $\pi$. Sur $[-2\pi,2\pi]$, par imparité et périodicité :

| intervalle | $]-2\pi,-\pi[$ | $]-\pi,0[$ | $]0,\pi[$ | $]\pi,2\pi[$ | $\{-2\pi,-\pi,0,\pi,2\pi\}$ |
|---|---|---|---|---|---|
| $f(x)$ | $1$ | $-1$ | $1$ | $-1$ | $0$ |

```text
 1   ○━━━━━━━━━○         ○━━━━━━━━━○
 0 ──●─────────●─────────●─────────●─────────●──→ x
    -2π       -π         0         π        2π
-1             ○━━━━━━━━━○         ○━━━━━━━━━○
```

C'est la fonction « créneau » impaire : les plateaux à $\pm1$ ont leurs extrémités exclues (○), et $f$ vaut 0 en chaque multiple de $\pi$ (points pleins ●, sur l'axe).

### Q19
#### Solution
$f$ étant impaire, $a_0=0$ et $a_n=0$ pour tout $n\geq 1$. Pour $n\geq 1$, comme $f=1$ sur $]0,\pi[$ :

$$b_n=\frac{2}{\pi}\int_0^{\pi}f(x)\sin(nx)\,dx$$

$$b_n=\frac{2}{\pi}\int_0^{\pi}\sin(nx)\,dx$$

$$b_n=\frac{2}{n\pi}\bigl(1-\cos(n\pi)\bigr)$$

$$b_n=\frac{2\,(1-(-1)^n)}{n\pi}$$

Donc $b_{2p}=0$ et $b_{2p+1}=\frac{4}{(2p+1)\pi}$. La série de Fourier de $f$ est :

$$\boxed{\sum_{n=1}^{+\infty}b_n\sin(nx)=\frac{4}{\pi}\sum_{p=0}^{+\infty}\frac{\sin\bigl((2p+1)x\bigr)}{2p+1}}$$

### Q20
#### Solution
$f$ est $2\pi$-périodique et $C^1$ par morceaux. Par le théorème de Dirichlet, sa série de Fourier converge en tout $x$ vers $\frac{f(x^+)+f(x^-)}{2}$. Aux points de continuité de $f$, cette valeur est $f(x)$ ; en $x=k\pi$, elle vaut $\frac{1+(-1)}{2}=0=f(k\pi)$. Donc :

$$\boxed{\text{La série de Fourier de }f\text{ converge vers }f(x)\text{ en tout }x\in\mathbb R}$$

La convergence n'est pas uniforme sur $\mathbb R$ : les sommes partielles sont continues, et une limite uniforme de fonctions continues serait continue, ce que $f$ n'est pas.

### Q21
#### Solution
En $x=\frac{\pi}{2}$, point de continuité où $f=1$, et où $\sin\bigl((2p+1)\frac{\pi}{2}\bigr)=(-1)^p$ :

$$1=\frac{4}{\pi}\sum_{p=0}^{+\infty}\frac{(-1)^p}{2p+1}$$

On reconnaît la somme de $G_1$ :

$$\boxed{\sum_{n=0}^{+\infty}\frac{(-1)^n}{2n+1}=\frac{\pi}{4}}$$

(formule de Leibniz).

**Partie III — Séries de Gregory pour $\alpha\in]0,1[$ (Q22–Q25).**

### Q22
#### Solution
Pour $\alpha\in]0,1[$ :

$$\left|(-1)^n\frac{\alpha^n}{2n+1}\right|\leq\alpha^n$$

Or $\sum\alpha^n$ est une série géométrique de raison $\alpha<1$, convergente. Par comparaison de séries à termes positifs, $G_\alpha$ est absolument convergente :

$$\boxed{G_\alpha\text{ est absolument convergente pour tout }\alpha\in]0,1[}$$

### Q23
#### Solution
Pour $|x|<1$, on a $|-x^2|<1$ et la série géométrique donne :

$$\frac{1}{1+x^2}=\frac{1}{1-(-x^2)}$$

$$\frac{1}{1+x^2}=\sum_{n=0}^{+\infty}(-x^2)^n$$

$$\boxed{\frac{1}{1+x^2}=\sum_{n=0}^{+\infty}(-1)^n x^{2n}}$$

C'est un développement en série entière, de rayon de convergence $R=1$.

### Q24
#### Solution
La fonction $\arctan$ est la primitive de $x\mapsto\frac{1}{1+x^2}$ qui s'annule en 0. Par intégration terme à terme d'une série entière sur $]-1,1[$ :

$$\arctan x=\sum_{n=0}^{+\infty}\frac{(-1)^n}{2n+1}x^{2n+1}$$

Le rayon de convergence de cette série entière est le même que celui de la série de départ :

$$\boxed{R=1}$$

### Q25
#### Solution
Pour $\alpha\in]0,1[$, on a $\sqrt\alpha\in]0,1[$ et $\alpha=(\sqrt\alpha)^2$, donc $\alpha^n=(\sqrt\alpha)^{2n}$ :

$$\frac{(-1)^n\alpha^n}{2n+1}=\frac{1}{\sqrt\alpha}\cdot\frac{(-1)^n(\sqrt\alpha)^{2n+1}}{2n+1}$$

La série $\sum\frac{(-1)^n(\sqrt\alpha)^{2n+1}}{2n+1}$ est la série entière de $\arctan$ évaluée en $\sqrt\alpha\in]0,1[$, donc :

$$G(\alpha)=\frac{1}{\sqrt\alpha}\arctan(\sqrt\alpha)$$

$$\boxed{G(\alpha)=\frac{\arctan\sqrt\alpha}{\sqrt\alpha}}$$

## Bilan

- **Exercice 1 (réduction)** : pour une matrice compagnon de dernière ligne $(c_0,c_1,c_2)$, $\det=c_0$ et $\chi(X)=X^3-c_2X^2-c_1X-c_0$. Ici $\chi_{M_a}=(X+2)(X+a)^2$ : $U=(1,-2,4)^T$ vecteur propre pour $\lambda=-2$, $E_{-2}$ droite ; $-a$ valeur propre double avec $\dim E_{-a}=1$, donc $M_a$ jamais diagonalisable. Pour $a=2$, la chaîne $\varepsilon_2,\varepsilon_3$ donne la base de Jordan $T$ ; pour $a\neq 2$, $P=(U\mid V\mid W)$ avec $V=(1,-a,a^2)^T$, $W=(0,1,-2a)^T$ ($\det P=(a-2)^2$) donne $M_a=PT_aP^{-1}$. Application : la suite $u_{n+3}=-18u_n+3u_{n+1}+4u_{n+2}$ a pour matrice $A=M_{-3}$, et $T^n$ se calcule en écrivant $T=D+N$ avec $DN=ND$, $N^2=0$ : bloc de Jordan $\begin{pmatrix}3^n&n3^{n-1}\\0&3^n\end{pmatrix}$.
- **Exercice 2 (probabilités)** : loi de $X_2$ ($P(X_2=1)=1/N$, $E(X_2)=2-1/N$) ; récurrence $P(X_n=i)=\frac{i}{N}P(X_{n-1}=i)+\frac{N-i+1}{N}P(X_{n-1}=i-1)$ obtenue en conditionnant sur les $n-1$ premières questions ; matrice bidiagonale $A_N$ ($a_{ii}=i/N$, $a_{i,i-1}=(N-i+1)/N$) ; pour $N=5$, les $V_k$ sont vecteurs propres de $A_5$ pour $k/5$ et $U_1=V_1+4V_2+6V_3+4V_4+V_5$, d'où la loi explicite de $X_n$ ; espérance via la récurrence arithmético-géométrique $u_{n+1}=\frac45u_n+1$, point fixe $\lambda=5$, $u_n=5-4(\frac45)^{n-1}$, limite 5 (tous les élèves finissent par être interrogés).
- **Exercice 3 (analyse)** : $G_1$ semi-convergente (suites adjacentes $u_n=S_{2n}$ décroissante, $v_n=S_{2n+1}$ croissante, $u_n-v_n\to0$) ; la série de Fourier du créneau impaire ne contient que les sinus impairs, $b_{2p+1}=\frac{4}{(2p+1)\pi}$, et converge vers $f$ partout (Dirichlet, valeurs 0 en $k\pi$) ; en $\pi/2$ on retrouve Leibniz $\sum\frac{(-1)^n}{2n+1}=\frac{\pi}{4}$ ; pour $\alpha<1$, convergence absolue par domination par la géométrique $\alpha^n$ ; DSE $\frac{1}{1+x^2}=\sum(-1)^nx^{2n}$ ($R=1$), primitive $\arctan x=\sum\frac{(-1)^n}{2n+1}x^{2n+1}$, d'où $G(\alpha)=\frac{\arctan\sqrt\alpha}{\sqrt\alpha}$.
- **Énoncé** : l'intitulé de Q5 annonce $a\neq-2$ alors que l'hypothèse utile, donnée dans le texte, est $a\neq2$ ; la coquille est signalée en Q5. Le graphe de Q18 est donné en tableau et en schéma texte.
