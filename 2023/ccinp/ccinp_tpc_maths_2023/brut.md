# CCINP TPC — Maths 2023 · Corrigé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

**Rédaction** · mistral-large-4 High · vitesse non renseignée

## Présentation du sujet

Épreuve spécifique de mathématiques du concours CCINP, filière TPC, session 2023 (durée 4 h, calculatrices autorisées). Le sujet comporte **deux problèmes indépendants**, soit **28 questions** au total.

- **Problème 1** : autour de la famille $f_a(x)=\dfrac{\sin(\pi x)}{x^a}$ sur $\mathbb{R}_+^*$ — convergence des intégrales généralisées $I_a=\int_0^1 f_a$ et $J_a=\int_1^{+\infty} f_a$ (Q1–Q4), étude de la série alternée $u_n=(-1)^n\int_0^1 \frac{\sin(\pi x)}{x+n}\,dx$ (Q5–Q8), résolution de l'équation différentielle $(E): y''+\pi^2 y=\dfrac{\pi}{x}$ (Q9–Q10), puis calcul de l'intégrale de Dirichlet $\int_0^{+\infty}\frac{\sin(\pi t)}{t}\,dt=\frac{\pi}{2}$ à l'aide de $H(x)=\int_0^{+\infty}\frac{e^{-\pi x t}}{1+t^2}\,dt$ (Q11–Q15).
- **Problème 2** : algèbre linéaire — symétrie vectorielle associée à $A$ et inverse de $B$ (Q16–Q17), sous-espaces supplémentaires (Q18–Q20), étude d'un endomorphisme $\varphi$ construit par blocs sur $E=F\oplus G$ (Q21–Q23), puis application à la matrice $6\times 6$ $M=\begin{pmatrix}A&B^{-1}\\ B&0\end{pmatrix}$ (Q24–Q28) ; les valeurs propres de $\varphi$ sont les $\frac{\varepsilon_1+\varepsilon_2\sqrt{5}}{2}$.

**Notions mobilisées** : équivalents et critère de Riemann pour les intégrales généralisées, intégration par parties, séries alternées, équations différentielles linéaires d'ordre 2 à coefficients constants, variation de la constante, dérivation sous le signe somme, réduction des endomorphismes, sommes directes de sous-espaces.

**Limite de la source** : le texte extrait comporte quelques glyphes illisibles (signe d'inégalité en Q2, exposant de $\varphi$ en partie IV du problème 1, constante de bord en Q3a, parenthèses de Q10a). Les lectures retenues sont les seules cohérentes avec la suite de l'énoncé ; elles sont détaillées dans la revue.

## Problème 1 — Partie I : nature d'intégrales généralisées

Rappel : pour $a\ge 0$, $f_a(t)=\dfrac{\sin(\pi t)}{t^a}$ sur $\mathbb{R}_+^*$, $I_a=\int_0^1 f_a(t)\,dt$, $J_a=\int_1^{+\infty} f_a(t)\,dt$.

### Q1
#### Solution
Au voisinage de $0$ ($t\to 0^+$), $\sin(\pi t)\sim \pi t$, donc :
$$f_a(t)\sim \pi\,t^{1-a}.$$
Or $\int_0^1 t^{1-a}\,dt$ converge si et seulement si $1-a>-1$, c'est-à-dire $a<2$ (critère de Riemann). La fonction $f_a$ étant continue sur tout segment $[\varepsilon,1]$, on en déduit :

$$\boxed{I_a \text{ converge pour } a<2.}$$

Pour $a\ge 2$ : $f_a\ge 0$ sur $]0,1)$ et $f_a(t)\sim \pi t^{1-a}$ avec $1-a\le -1$, donc par comparaison $I_a$ diverge :

Pour $a\ge 2$ :
$$\boxed{I_a=+\infty.}$$

(En particulier $f_2(t)\sim \pi/t$ au voisinage de $0$.)

### Q2
#### Solution
On lit la question avec $a>1$ (seule lecture cohérente avec « absolument convergente », cf. revue). Pour $t\ge 1$ :
$$|f_a(t)|\le \frac{1}{t^a}$$
Comme $a>1$, l'intégrale $\int_1^{+\infty} t^{-a}\,dt$ converge (critère de Riemann). Par comparaison, $J_a$ est absolument convergente :

$$\boxed{a>1 \ \Longrightarrow\ J_a \text{ absolument convergente}.}$$

### Q3
#### Solution
a) Pour $X\ge 1$, intégration par parties avec $u(t)=t^{-a}$ et $v'(t)=\sin(\pi t)$, donc $v(t)=-\frac{\cos(\pi t)}{\pi}$ :
$$\int_1^X \frac{\sin(\pi t)}{t^a}\,dt=\left[-\frac{\cos(\pi t)}{\pi t^a}\right]_1^X-\frac{a}{\pi}\int_1^X \frac{\cos(\pi t)}{t^{a+1}}\,dt,$$
soit, en explicitant le crochet (le terme en $t=1$ vaut $-1/\pi$) :

$$\boxed{\int_1^X \frac{\sin(\pi t)}{t^a}\,dt=-\frac{\cos(\pi X)}{\pi X^a}-\frac{1}{\pi}-\frac{a}{\pi}\int_1^X \frac{\cos(\pi t)}{t^{a+1}}\,dt.}$$

b) Soit $a\in\,]0,1]$. Quand $X\to+\infty$ : $\frac{\cos(\pi X)}{\pi X^a}\to 0$ car $a>0$, et $\int_1^X \frac{\cos(\pi t)}{t^{a+1}}\,dt$ converge absolument car $\left|\frac{\cos(\pi t)}{t^{a+1}}\right|\le t^{-(a+1)}$ avec $a+1>1$. Donc $J_a$ converge. Elle n'est pas absolument convergente : en découpant sur les intervalles $[k,k+1]$,
$$\int_1^{+\infty}|f_a(t)|\,dt\ \ge\ \sum_{k=1}^{+\infty}\frac{1}{(k+1)^a}\int_k^{k+1}|\sin(\pi t)|\,dt$$
$$=\frac{2}{\pi}\sum_{k=1}^{+\infty}\frac{1}{(k+1)^a}$$
$$=+\infty$$
car $a\le 1$ (série de Riemann divergente). Conclusion :

$$\boxed{\text{Pour } a\in\,]0,1],\ J_a \text{ converge mais n'est pas absolument convergente.}}$$

### Q4
#### Solution
L'intégrale $\int_0^{+\infty} f_a$ converge si et seulement si $\int_0^1 f_a$ et $\int_1^{+\infty} f_a$ convergent toutes deux. D'après Q1, la première converge si et seulement si $a<2$. D'après Q3b (valable pour tout $a>0$), la seconde converge pour tout $a>0$ ; pour $a=0$, $\int_1^X \sin(\pi t)\,dt=\frac{-\cos(\pi X)-1}{\pi}$ n'a pas de limite quand $X\to+\infty$, donc $J_0$ diverge. Finalement :

$$\boxed{\int_0^{+\infty} f_a(t)\,dt \text{ converge si et seulement si } a\in\,]0,2[.}$$

## Problème 1 — Partie II : étude d'une série numérique

On pose $u_n=(-1)^n\int_0^1 \frac{\sin(\pi x)}{x+n}\,dx$ et $v_n=\int_0^1 \frac{\sin(\pi x)}{x+n}\,dx$.

### Q5
#### Solution
a) La fonction $x\mapsto \frac{\sin(\pi x)}{x}$ admet en $0$ la limite $\pi$ (car $\sin(\pi x)\sim \pi x$), donc elle se prolonge par continuité sur $[0,1]$ : elle y est intégrable et $u_0$ existe.

b) Sur $[0,1]$, $\sin(\pi x)\ge 0$, donc $0\le \frac{\sin(\pi x)}{x+n+1}\le \frac{\sin(\pi x)}{x+n}$ : la suite $(v_n)$ est décroissante. Elle est minorée par $0$, donc convergente. De plus, comme $\int_0^1 \sin(\pi x)\,dx=\frac{2}{\pi}$ :
$$0\le v_n\le \frac{2}{\pi n}$$
$$\frac{2}{\pi n}\xrightarrow[n\to\infty]{}0$$
donc $v_n\to 0$.

c) On a $u_n=(-1)^n v_n$ avec $(v_n)$ décroissante de limite nulle : d'après le critère des séries alternées, la série $\sum u_n$ converge. On note $\ell=\sum_{n\ge 0}u_n$.

### Q6
#### Solution
Pour une série alternée, le reste est majoré par la valeur absolue du premier terme négligé :
$$|S_N-\ell|\le |u_{N+1}|=v_{N+1}.$$
Comme $0\le \sin(\pi x)\le 1$ sur $[0,1]$, on a $v_{N+1}\le \int_0^1\frac{dx}{x+N+1}$, et :
$$v_{N+1}=\int_0^1\frac{\sin(\pi x)}{x+N+1}\,dx$$
$$\int_0^1\frac{dx}{x+N+1}=\ln\frac{N+2}{N+1}$$
$$\ln\frac{N+2}{N+1}=\ln\left(1+\frac{1}{N+1}\right).$$
D'où :

$$\boxed{|S_N-\ell|\le \ln\left(1+\frac{1}{N+1}\right).}$$

### Q7
#### Solution
Dans l'intégrale définissant $u_n$, posons $t=x+n$. Comme $\sin(\pi(t-n))=(-1)^n\sin(\pi t)$ :
$$u_n=(-1)^n\int_n^{n+1}\frac{(-1)^n\sin(\pi t)}{t}\,dt$$
$$=\int_n^{n+1}\frac{\sin(\pi t)}{t}\,dt.$$

Pour tout $n\in\mathbb{N}$ :
$$\boxed{u_n=\int_n^{n+1}\frac{\sin(\pi t)}{t}\,dt.}$$

### Q8
#### Solution
D'après Q7, $S_N=\sum_{n=0}^N u_n=\int_0^{N+1}\frac{\sin(\pi t)}{t}\,dt$ (les intervalles $[n,n+1]$ se recollent). L'intégrale généralisée $\int_0^{+\infty}\frac{\sin(\pi t)}{t}\,dt$ converge (Q4 avec $a=1\in\,]0,2[$), donc :

$$\ell=\sum_{n\ge 0}u_n$$
$$\boxed{\ell=\int_0^{+\infty}\frac{\sin(\pi t)}{t}\,dt.}$$

## Problème 1 — Partie III : résolution d'une équation différentielle

On résout sur $\mathbb{R}_+^*$ les équations $(E): y''+\pi^2 y=\dfrac{\pi}{x}$ et $(H): y''+\pi^2 y=0$.

### Q9
#### Solution
a) $(H)$ est une équation linéaire homogène d'ordre 2 à coefficients constants ; son équation caractéristique $r^2+\pi^2=0$ a pour racines $\pm i\pi$, donc :
$$\boxed{y(x)=A\cos(\pi x)+B\sin(\pi x)}$$
avec $(A,B)\in\mathbb{R}^2$.

b) Si $y_P$ est une solution particulière de $(E)$ et $y$ une solution quelconque de $(E)$, alors $h=y-y_P$ vérifie $h''+\pi^2 h=(y''+\pi^2 y)-(y_P''+\pi^2 y_P)=\frac{\pi}{x}-\frac{\pi}{x}=0$ : $h$ est solution de $(H)$, et $y=y_P+h$. Réciproquement, si $h$ est solution de $(H)$, alors $y_P+h$ est solution de $(E)$ (linéarité).

### Q10
#### Solution
On note $S(x)=\int_1^x \frac{\sin(\pi t)}{t}\,dt$ et $C(x)=\int_1^x \frac{\cos(\pi t)}{t}\,dt$, et on pose $U(x)=A_1-S(x)$, $W(x)=B_1-C(x)$, de sorte que $y_0=\cos(\pi x)\,U(x)-\sin(\pi x)\,W(x)$. On a :
$$U(x)=\int_x^{+\infty}\frac{\sin(\pi t)}{t}\,dt$$
$$W(x)=\int_x^{+\infty}\frac{\cos(\pi t)}{t}\,dt$$ Les intégrales étant convergentes (admis), $U$ et $W$ sont de classe $C^1$ sur $\mathbb{R}_+^*$ avec $U'(x)=-\frac{\sin(\pi x)}{x}$ et $W'(x)=-\frac{\cos(\pi x)}{x}$.

a) En dérivant ($A_1$ et $B_1$ sont des constantes) :
$$y_0'=-\pi\sin(\pi x)U+\cos(\pi x)U'-\pi\cos(\pi x)W-\sin(\pi x)W'$$
$$=-\pi\sin(\pi x)\,U(x)-\pi\cos(\pi x)\,W(x)$$
(les deux termes en $\frac{\sin(\pi x)\cos(\pi x)}{x}$ se compensent), puis :
$$y_0''=-\pi^2\cos(\pi x)U-\pi\sin(\pi x)U'+\pi^2\sin(\pi x)W-\pi\cos(\pi x)W'$$
$$=-\pi^2 y_0+\frac{\pi}{x}.$$
Donc $y_0''+\pi^2 y_0=\frac{\pi}{x}$ : $y_0$ est une solution particulière de $(E)$.

b) Pour tout $x>0$, en écrivant $\int_x^{+\infty}=\int_x^1+\int_1^{+\infty}$ si $x<1$ (et $\int_x^{+\infty}=A_1-\int_1^x$ si $x\ge 1$) :
$$\boxed{y_0(x)=\cos(\pi x)\int_x^{+\infty}\frac{\sin(\pi t)}{t}\,dt-\sin(\pi x)\int_x^{+\infty}\frac{\cos(\pi t)}{t}\,dt.}$$

c) i) Pour $0<x<1$, intégration par parties avec $u=\cos(\pi t)$ et $dv=\frac{dt}{t}$ (donc $v=\ln t$) :
$$\int_x^1\frac{\cos(\pi t)}{t}\,dt=\Big[\cos(\pi t)\ln t\Big]_x^1+\pi\int_x^1\sin(\pi t)\ln t\,dt,$$
et comme $\cos(\pi)\ln 1=0$ :
$$\boxed{\int_x^1\frac{\cos(\pi t)}{t}\,dt=-\cos(\pi x)\ln x+\pi\int_x^1\sin(\pi t)\ln t\,dt.}$$

ii) $|\sin(\pi x)\cos(\pi x)\ln x|\le \pi x|\ln x|\to 0$ quand $x\to 0^+$ (croissances comparées), donc :
$$\lim_{x\to 0^+}\sin(\pi x)\cos(\pi x)\ln x=0.$$

iii) Au voisinage de $0$, $|\sin(\pi t)\ln t|\le \pi t|\ln t|\to 0$ : l'intégrande se prolonge par continuité en $0$, donc $\int_0^1 \sin(\pi t)\ln t\,dt$ converge.

iv) D'après b), pour $0<x<1$ :
$$y_0(x)=\cos(\pi x)\int_x^{+\infty}\frac{\sin(\pi t)}{t}\,dt-\sin(\pi x)\left[B_1+\int_x^1\frac{\cos(\pi t)}{t}\,dt\right].$$
D'après i), :
$$\sin(\pi x)\int_x^1\frac{\cos(\pi t)}{t}\,dt=-\sin(\pi x)\cos(\pi x)\ln x+\pi\sin(\pi x)\int_x^1\sin(\pi t)\ln t\,dt$$
qui tend vers $0$ d'après ii) et iii) ; de plus $\sin(\pi x)B_1\to 0$ et $\cos(\pi x)\int_x^{+\infty}\frac{\sin(\pi t)}{t}\,dt\to\int_0^{+\infty}\frac{\sin(\pi t)}{t}\,dt$. Ainsi :
$$\boxed{y_0(x)\xrightarrow[x\to 0^+]{}\int_0^{+\infty}\frac{\sin(\pi t)}{t}\,dt}$$
$$y_0(0):=\int_0^{+\infty}\frac{\sin(\pi t)}{t}\,dt.$$
$y_0$ est prolongeable par continuité en $0$.

## Problème 1 — Partie IV : calcul de $\int_0^{+\infty}\frac{\sin(\pi t)}{t}\,dt$

On pose $\varphi(t,x)=\dfrac{e^{-\pi x t}}{1+t^2}$ sur $\mathbb{R}\times\mathbb{R}$ et $H(x)=\int_0^{+\infty}\varphi(t,x)\,dt$ pour $x\in\mathbb{R}_+$.

### Q11
#### Solution
Pour $x\ge 0$ et $t\ge 0$ : $0\le \varphi(t,x)\le \frac{1}{1+t^2}$. Or $\int_0^{+\infty}\frac{dt}{1+t^2}=\frac{\pi}{2}<+\infty$. Par comparaison, l'intégrale converge pour tout $x\in\mathbb{R}_+$ :

Pour tout $x\in\mathbb{R}_+$ :
$$\boxed{\int_0^{+\infty}\frac{e^{-\pi x t}}{1+t^2}\,dt \text{ converge}.}$$

### Q12
#### Solution
En dérivant sous le signe somme (résultats admis dans l'énoncé) :
$$H'(x)=-\pi\int_0^{+\infty}\frac{t\,e^{-\pi x t}}{1+t^2}\,dt$$
$$H''(x)=\pi^2\int_0^{+\infty}\frac{t^2 e^{-\pi x t}}{1+t^2}\,dt.$$

### Q13
#### Solution
Pour $x>0$ :
$$H''(x)+\pi^2 H(x)=\pi^2\int_0^{+\infty}\frac{(t^2+1)e^{-\pi x t}}{1+t^2}\,dt$$
$$=\pi^2\int_0^{+\infty}e^{-\pi x t}\,dt$$
$$=\frac{\pi}{x}.$$
Donc $H$ est solution de $(E)$ sur $\mathbb{R}_+^*$.

### Q14
#### Solution
D'après Q13, $H$ est solution de $(E)$ sur $\mathbb{R}_+^*$ ; d'après Q10a, $y_0$ aussi. D'après Q9b, $H-y_0$ est solution de $(H)$, donc il existe $(A,B)\in\mathbb{R}^2$ tels que, pour tout $x>0$ :
$$\boxed{H(x)=\cos(\pi x)\int_x^{+\infty}\frac{\sin(\pi t)}{t}\,dt-\sin(\pi x)\int_x^{+\infty}\frac{\cos(\pi t)}{t}\,dt+A\cos(\pi x)+B\sin(\pi x).}$$

### Q15
#### Solution
a) Pour $x>0$, comme $\frac{1}{1+t^2}\le 1$ :
$$0\le H(x)\le \int_0^{+\infty}e^{-\pi x t}\,dt$$
$$\int_0^{+\infty}e^{-\pi x t}\,dt=\frac{1}{\pi x}.$$
Par encadrement, $\lim_{x\to+\infty}H(x)=0$.

b) D'après Q14, $A\cos(\pi x)+B\sin(\pi x)=H(x)-y_0(x)$. Quand $x\to+\infty$, $H(x)\to 0$ d'après a), et $y_0(x)\to 0$ car les deux intégrales de Q10b sont les restes d'intégrales convergentes et $\cos,\sin$ sont bornées. Donc $\lim_{x\to+\infty}[A\cos(\pi x)+B\sin(\pi x)]=0$. En prenant la suite $x_k=2k$ ($k\to\infty$) : $A=\lim_k[A\cos(2k\pi)+B\sin(2k\pi)]=0$. En prenant $x_k=2k+\frac12$ : $B=\lim_k[A\cos(\pi x_k)+B\sin(\pi x_k)]=0$. Donc $A=B=0$.

c) Il reste $H(x)=y_0(x)$ pour tout $x>0$. Les deux fonctions sont continues sur $\mathbb{R}_+$ ($H$ car $|\varphi(t,x)|\le\frac{1}{1+t^2}$ intégrable, $y_0$ d'après Q10c iv)), donc $H(0)=y_0(0)$, et :
Pour tout $x\in\mathbb{R}_+$ :
$$\boxed{H(x)=y_0(x).}$$

d) $H(0)=\int_0^{+\infty}\frac{dt}{1+t^2}=[\arctan t]_0^{+\infty}=\frac{\pi}{2}$, et $y_0(0)=\int_0^{+\infty}\frac{\sin(\pi t)}{t}\,dt$ d'après Q10c iv. D'où :
$$\boxed{\int_0^{+\infty}\frac{\sin(\pi t)}{t}\,dt=\frac{\pi}{2}.}$$

## Problème 2 — Partie I : étude de deux applications linéaires

$$A=\begin{pmatrix}-1&2&0\\0&1&0\\-2&2&1\end{pmatrix}$$
$$B=\begin{pmatrix}1&0&-1\\2&1&-3\\-1&0&2\end{pmatrix}$$
$f$ et $g$ sont les endomorphismes de $\mathbb{R}^3$ canoniquement associés à $A$ et $B$.

### Q16
#### Solution
a) $A-I=\begin{pmatrix}-2&2&0\\0&0&0\\-2&2&0\end{pmatrix}$ : $(A-I)X=0$ équivaut à $y=x$, $z$ libre, donc :
$$\ker(f-\mathrm{id})=\mathrm{Vect}\big((1,1,0),(0,0,1)\big).$$
$A+I=\begin{pmatrix}0&2&0\\0&2&0\\-2&2&2\end{pmatrix}$ : $y=0$ et $-2x+2y+2z=0$, c'est-à-dire $z=x$, donc :
$$\ker(f+\mathrm{id})=\mathrm{Vect}\big((1,0,1)\big).$$

b) Calcul direct :
$$A^2=\begin{pmatrix}1&0&0\\0&1&0\\0&0&1\end{pmatrix}$$
$$A^2=I_3.$$

c) $f^2=\mathrm{id}$, et tout $X$ s'écrit $X=\frac{X+f(X)}{2}+\frac{X-f(X)}{2}$ avec $\frac{X+f(X)}{2}\in\ker(f-\mathrm{id})$ et $\frac{X-f(X)}{2}\in\ker(f+\mathrm{id})$. Les deux noyaux sont donc en somme directe, et comme leurs dimensions sommées valent $3$, $\mathbb{R}^3=\ker(f-\mathrm{id})\oplus\ker(f+\mathrm{id})$. Ainsi :
$$\boxed{f \text{ est la symétrie vectorielle par rapport à } \ker(f-\mathrm{id}) \text{ parallèlement à } \ker(f+\mathrm{id})}$$
où $\ker(f-\mathrm{id})=\mathrm{Vect}((1,1,0),(0,0,1))$ et $\ker(f+\mathrm{id})=\mathrm{Vect}((1,0,1))$.

### Q17
#### Solution
a) En développant par rapport à la deuxième colonne, $\det B=1\cdot(2-1)=1\neq 0$, donc $g$ est bijective.

b) Par la comatrice ($\det B=1$) :
$$B^{-1}=\begin{pmatrix}2&0&1\\-1&1&1\\1&0&1\end{pmatrix}.$$
(Vérification : $BB^{-1}=I_3$.)

## Problème 2 — Partie II : questions de cours

### Q18
#### Solution
$E_1$ et $E_2$ sont supplémentaires dans $E$ si et seulement si :
$$E_1\cap E_2=\{0_E\}$$
$$E_1+E_2=E,$$
c'est-à-dire si tout vecteur de $E$ s'écrit de manière unique $x=x_1+x_2$ avec $x_1\in E_1$ et $x_2\in E_2$. On note alors $E=E_1\oplus E_2$.

### Q19
#### Solution
En dimension finie, d'après la formule de Grassmann $\dim(E_1+E_2)=\dim E_1+\dim E_2-\dim(E_1\cap E_2)$, on a $E=E_1\oplus E_2$ si et seulement si :
$$\dim E_1+\dim E_2=\dim E.$$

### Q20
#### Solution
Génération : tout $x\in E$ s'écrit $x=x_1+x_2$ avec $x_1\in E_1$, $x_2\in E_2$ ; $x_1$ est combinaison des $e_i$, $x_2$ combinaison des $e'_j$, donc la famille $B$ engendre $E$.
Liberté : si $\sum_i\lambda_i e_i+\sum_j\mu_j e'_j=0$, alors $\sum_i\lambda_i e_i=-\sum_j\mu_j e'_j\in E_1\cap E_2=\{0\}$, donc les deux sommes sont nulles, et la liberté de $B_1$ et $B_2$ donne tous les coefficients nuls.
La famille $B$ est donc libre et génératrice : c'est une base de $E$.

## Problème 2 — Partie III : étude d'un endomorphisme

$E$ est de dimension $2n$, $E=F\oplus G$ avec $\dim F=\dim G=n$, et $f\in L(F)$ vérifie (P1) $f\neq\pm\mathrm{id}_F$, (P2) $f$ diagonalisable, (P3) $\mathrm{Sp}(f)\subset\{-1,1\}$. On définit $\varphi\in L(E)$ par $\varphi|_F=g+f$ et $\varphi|_G=g^{-1}$, où $g\in L(F,G)$ est bijective.

### Q21
#### Solution
a) Raisonnons par l'absurde : si $\ker(f-\mathrm{id}_F)=\{0_F\}$, alors $1\notin\mathrm{Sp}(f)$. Comme $f$ est diagonalisable, $F=\bigoplus_{\lambda\in\mathrm{Sp}(f)}\ker(f-\lambda\mathrm{id}_F)$ ; avec (P3), il vient $\mathrm{Sp}(f)\subset\{-1\}$. Comme $\dim F=n\ge 1$, on a $\mathrm{Sp}(f)=\{-1\}$ et $f=-\mathrm{id}_F$, ce qui contredit (P1). Donc :
$$\ker(f-\mathrm{id}_F)\neq\{0_F\}.$$

b) $\mathrm{Sp}(f)\subset\{-1,1\}$, donc $0\notin\mathrm{Sp}(f)$, c'est-à-dire $\ker f=\{0\}$ : en dimension finie, $f$ est bijectif.

c) Les deux noyaux $\ker(f-\mathrm{id}_F)$ et $\ker(f+\mathrm{id}_F)$ sont non nuls (a) et l'admis), et la diagonalisabilité avec (P3) donne $\mathrm{Sp}(f)=\{-1,1\}$ et $F=\ker(f-\mathrm{id}_F)\oplus\ker(f+\mathrm{id}_F)$. Donc $f$ est la symétrie par rapport à $\ker(f-\mathrm{id}_F)$ parallèlement à $\ker(f+\mathrm{id}_F)$ ; en particulier $f^2=\mathrm{id}_F$, donc :
$$\boxed{f^{-1}=f.}$$

### Q22
#### Solution
a) Par linéarité, avec $x=x_1+x_2$ :
$$\varphi(x)=g(x_1)+f(x_1)+g^{-1}(x_2).$$

b) Si $\varphi(x)=0$, l'unicité de la décomposition dans $E=F\oplus G$ donne, pour la composante dans $G$ : $g(x_1)=0$, donc $x_1=0$ car $g$ est bijective ; puis, pour la composante dans $F$ : $f(0)+g^{-1}(x_2)=0$, donc $x_2=0$. Ainsi $\ker\varphi=\{0_E\}$ ; en dimension finie $\varphi$ est bijectif, et $0$ n'est pas valeur propre de $\varphi$.

c) i) $\varphi(x)=\lambda x$ s'écrit, par unicité de la décomposition de $\varphi(x)$ et de $\lambda x=\lambda x_1+\lambda x_2$ :
$$g(x_1)=\lambda x_2$$
$$f(x_1)+g^{-1}(x_2)=\lambda x_1.$$

ii) Si $x_1=0$, la première équation donne $\lambda x_2=0$ ; comme $x\neq 0$, $x_2\neq 0$, donc $\lambda=0$, mais alors la seconde donne $g^{-1}(x_2)=0$, soit $x_2=0$, contradiction. Donc $x_1\neq 0_E$. Si $x_2=0$, la première équation donne $g(x_1)=0$, donc $x_1=0$ et $x=0$, contradiction. Donc $x_2\neq 0_E$.

iii) D'après b), $\lambda\neq 0$. De $g(x_1)=\lambda x_2$ on tire $g^{-1}(x_2)=\frac{1}{\lambda}x_1$. En reportant dans la seconde équation :
$$f(x_1)+\frac{1}{\lambda}x_1=\lambda x_1$$
d'où :
$$\boxed{f(x_1)=\left(\lambda-\frac{1}{\lambda}\right)x_1.}$$

c) d) $x_1\neq 0$ est donc vecteur propre de $f$ pour la valeur propre $\mu=\lambda-\frac{1}{\lambda}$, et $\mu\in\mathrm{Sp}(f)\subset\{-1,1\}$. Ainsi $\lambda-\frac{1}{\lambda}=\varepsilon$ avec $\varepsilon\in\{-1,1\}$, soit $\lambda^2-\varepsilon\lambda-1=0$, dont les racines sont $\frac{\varepsilon\pm\sqrt{5}}{2}$. Les valeurs propres possibles sont :
$$\boxed{\lambda=\frac{\varepsilon_1+\varepsilon_2\sqrt{5}}{2}}$$
avec $(\varepsilon_1,\varepsilon_2)\in\{-1,1\}^2$.
soit **4 valeurs propres possibles** au plus.

### Q23
#### Solution
On a $F=\ker(f-\mathrm{id}_F)\oplus\ker(f+\mathrm{id}_F)$, $B_1=(e_1,\dots,e_n)$ base de $F$ avec $(e_1,\dots,e_p)$ base de $\ker(f-\mathrm{id}_F)$ et $(e_{p+1},\dots,e_n)$ base de $\ker(f+\mathrm{id}_F)$.

a) $g:F\to G$ est un isomorphisme, donc l'image d'une base de $F$ est une base de $G$ :
$$B_2=(g(e_1),\dots,g(e_n)) \text{ est une base de } G.$$

b) On a $g(x_1)=\sum_i a_i g(e_i)$ et $\lambda x_2=\sum_i \lambda b_i g(e_i)$ ; comme $(g(e_i))$ est une base de $G$, on obtient $a_i=\lambda b_i$, c'est-à-dire $b_i=\frac{a_i}{\lambda}$ pour tout $i$. D'autre part $f(x_1)=\sum_{i\le p}a_i e_i-\sum_{i>p}a_i e_i$ et $g^{-1}(x_2)=\sum_i b_i e_i=\sum_i\frac{a_i}{\lambda}e_i$. L'équation $f(x_1)+g^{-1}(x_2)=\lambda x_1$ donne, composante par composante dans la base $B_1$ :
- pour $i\in[1,p]$ : $a_i+\frac{a_i}{\lambda}=\lambda a_i$, soit $a_i=\left(\lambda-\frac{1}{\lambda}\right)a_i$ ;
- pour $i\in[p+1,n]$ : $-a_i+\frac{a_i}{\lambda}=\lambda a_i$, soit $a_i=-\left(\lambda-\frac{1}{\lambda}\right)a_i$.

c) i) Si $\lambda-\frac{1}{\lambda}=1$, les conditions pour $i\le p$ ne contraignent pas $a_i$, et pour $i>p$ elles donnent $a_i=-a_i$, donc $a_i=0$. Ainsi :
$$x=\sum_{i=1}^{p}a_i\left(e_i+\frac{1}{\lambda}g(e_i)\right),$$
d'où :
$$E_\lambda=\mathrm{Vect}\left(e_i+\frac{1}{\lambda}g(e_i),\ 1\le i\le p\right).$$

ii) Cette famille est libre (ses composantes dans $F$ sont les $e_i$, $1\le i\le p$, qui forment une famille libre), donc :
$$\dim E_\lambda=p.$$

d) Si $\lambda-\frac{1}{\lambda}=-1$, le même raisonnement donne :
$$E_\lambda=\mathrm{Vect}\left(e_i+\frac{1}{\lambda}g(e_i),\ p+1\le i\le n\right)$$
$$\dim E_\lambda=n-p.$$
Les sous-espaces propres correspondant aux (quatre) valeurs propres possibles sont associés à des valeurs propres distinctes, donc en somme directe ; la somme de leurs dimensions vaut $2p+2(n-p)=2n=\dim E$. Ils engendrent donc $E$ : **$\varphi$ est diagonalisable**.

## Problème 2 — Partie IV : application

$E=\mathbb{R}^6$, $\varphi$ canoniquement associé à $M$ (par blocs $3\times 3$) :
$$M=\begin{pmatrix}-1&2&0&2&0&1\\0&1&0&-1&1&1\\-2&2&1&1&0&1\\1&0&-1&0&0&0\\2&1&-3&0&0&0\\-1&0&2&0&0&0\end{pmatrix}$$
soit, par blocs $3\times 3$, $M=\begin{pmatrix}A&B^{-1}\\ B&0\end{pmatrix}$.
$F=\mathrm{Vect}(e_1,e_2,e_3)$, $G=\mathrm{Vect}(e_4,e_5,e_6)$.

### Q24
#### Solution
$F\cap G=\{0\}$ (un vecteur de $F\cap G$ a ses trois dernières coordonnées nulles, donc aussi ses trois premières). Comme $\dim F+\dim G=3+3=6=\dim\mathbb{R}^6$, la propriété de Q19 donne :
$$\mathbb{R}^6=F\oplus G.$$

### Q25
#### Solution
Soit $x\in F$ de coordonnées $X$ dans $B_1=(e_1,e_2,e_3)$. Dans la base canonique, $\varphi(x)$ a pour coordonnées $M\begin{pmatrix}X\\0\end{pmatrix}=\begin{pmatrix}AX\\BX\end{pmatrix}$ : la composante dans $F$ a pour coordonnées $AX$ dans $B_1$, celle dans $G$ a pour coordonnées $BX$ dans $B_2=(e_4,e_5,e_6)$. En définissant $f\in L(F)$ et $g\in L(F,G)$ par $\mathrm{Mat}_{B_1}(f)=A$ et $\mathrm{Mat}_{B_1,B_2}(g)=B$, on a bien $\varphi|_F=f+g$ (via l'identification $E=F\oplus G$). De même, pour $x\in G$ de coordonnées $Y$ dans $B_2$, $M\begin{pmatrix}0\\Y\end{pmatrix}=\begin{pmatrix}B^{-1}Y\\0\end{pmatrix}$, donc $\varphi|_G=g^{-1}$.

### Q26
#### Solution
D'après Q16, $\ker(f-\mathrm{id})=\mathrm{Vect}((1,1,0),(0,0,1))$ et $\ker(f+\mathrm{id})=\mathrm{Vect}((1,0,1))$. Une base de $F$ formée de vecteurs propres de $f$ est donc :
$$\boxed{\big(e_1+e_2,\ e_3,\ e_1+e_3\big)}$$
avec $e_1+e_2$ et $e_3$ associés à la valeur propre $1$, et $e_1+e_3$ à la valeur propre $-1$.

### Q27
#### Solution
a) $\mathrm{Mat}_{B_1,B_2}(g)=B$ et $\det B=1\neq 0$ : $g$ est un isomorphisme de $F$ dans $G$.

b) $\mathrm{Mat}_{B_2,B_1}(g^{-1})=B^{-1}$, donc en lisant les colonnes de $B^{-1}$ :
$$g^{-1}(e_4)=2e_1-e_2+e_3$$
$$g^{-1}(e_5)=e_2$$
$$g^{-1}(e_6)=e_1+e_2+e_3.$$

### Q28
#### Solution
a) On applique la partie III avec $n=3$ et $p=2$ (Q26). D'après Q22d et Q23, les valeurs propres de $\varphi$ sont parmi les $\lambda=\frac{\varepsilon_1+\varepsilon_2\sqrt{5}}{2}$ ; pour $\lambda-\frac{1}{\lambda}=1$, c'est-à-dire $\lambda=\frac{1\pm\sqrt{5}}{2}$, on a $\dim E_\lambda=p=2$ ; pour $\lambda-\frac{1}{\lambda}=-1$, c'est-à-dire $\lambda=\frac{-1\pm\sqrt{5}}{2}$, on a $\dim E_\lambda=n-p=1$. Bilan :
$$\mathrm{Sp}(\varphi)=\left\{\frac{1+\sqrt{5}}{2},\ \frac{1-\sqrt{5}}{2},\ \frac{-1+\sqrt{5}}{2},\ \frac{-1-\sqrt{5}}{2}\right\}$$
avec des sous-espaces propres de dimensions respectives $2, 2, 1, 1$ (somme $6=\dim E$).

b) $\varphi$ étant diagonalisable, $M$ est semblable à la matrice diagonale :
$$D=\begin{pmatrix}\frac{1+\sqrt{5}}{2}&0&0&0&0&0\\0&\frac{1+\sqrt{5}}{2}&0&0&0&0\\0&0&\frac{1-\sqrt{5}}{2}&0&0&0\\0&0&0&\frac{1-\sqrt{5}}{2}&0&0\\0&0&0&0&\frac{-1+\sqrt{5}}{2}&0\\0&0&0&0&0&\frac{-1-\sqrt{5}}{2}\end{pmatrix}.$$

## Bilan

- **Problème 1** : convergence d'intégrales généralisées par équivalents et critère de Riemann ($I_a$ converge ssi $a<2$, $J_a$ absolument convergente ssi $a>1$, semi-convergente pour $a\in\,]0,1]$, $\int_0^{+\infty} f_a$ convergente ssi $a\in\,]0,2[$) ; série alternée $u_n=(-1)^n v_n$ avec reste majoré par $v_{N+1}\le \ln(1+\frac{1}{N+1})$ ; équation $(E): y''+\pi^2 y=\pi/x$, solution particulière par variation de la constante $y_0=\cos(\pi x)U-\sin(\pi x)W$, prolongeable en $0$ ; calcul de Dirichlet $\int_0^{+\infty}\frac{\sin(\pi t)}{t}\,dt=\frac{\pi}{2}$ via $H(x)=\int_0^{+\infty}\frac{e^{-\pi x t}}{1+t^2}\,dt$ (dérivation sous le signe somme, encadrement $0\le H\le \frac{1}{\pi x}$, identification $H=y_0$).
- **Problème 2** : $A^2=I_3$ donc $f$ est la symétrie par rapport à $\ker(f-\mathrm{id})$ parallèlement à $\ker(f+\mathrm{id})$ ; $\det B=1$ et $B^{-1}$ ; supplémentaires = intersection triviale + somme égale (ou formule des dimensions) ; $\varphi$ bijectif, valeurs propres $\frac{\varepsilon_1+\varepsilon_2\sqrt{5}}{2}$, diagonalisable avec $\dim E_\lambda=p$ si $\lambda-\frac{1}{\lambda}=1$ et $n-p$ sinon ; application : $M=\begin{pmatrix}A&B^{-1}\\B&0\end{pmatrix}$ sur $\mathbb{R}^6=F\oplus G$ a pour spectre $\frac{1\pm\sqrt{5}}{2}$ (dimensions 2) et $\frac{-1\pm\sqrt{5}}{2}$ (dimensions 1), et est semblable à la matrice diagonale $D$ de Q28b.
- **Limites de la source** : quelques glyphes illisibles dans l'extraction texte (Q2, Q3a, Q10a, définition de $\varphi$) ; lectures retenues détaillées dans la revue, aucune invention : toutes les réponses sont déductibles du texte lu.
