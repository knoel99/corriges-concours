# CCINP TPC — Maths 2019 · Corrigé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | mistral-large-4 | high · vitesse non renseignée | non renseignée | — |

## Présentation du sujet

Épreuve de Mathématiques du concours CCINP, filière TPC, session 2019 (lundi 29 avril, 14 h – 18 h, calculatrices autorisées). Le sujet comporte **cinq exercices indépendants** et **28 questions** :

- **Exercice 1** (Q1–Q6) : algèbre linéaire dans $\mathbb{R}_2[X]$ — endomorphisme de matrice paramétrée, recherche de vecteur propre, diagonalisation, produit scalaire $\phi(p,q)=p_0q_0+p_1q_1+2p_2q_2$, orthogonalité de sous-espaces propres, orthogonalisation de Gram-Schmidt, projection vectorielle ;
- **Exercice 2** (Q7–Q14) : étude de $f(x)=\dfrac{3}{1+x^2}$ sur $\mathbb{R}_+$ et de la suite $u_{n+1}=f(u_n)$ — point fixe $\alpha$, racines de $h=f\circ f-\mathrm{id}$, signe de $h$, monotonie des suites extraites paires et impaires, convergence selon $u_0$ ;
- **Exercice 3** (Q15–Q17) : calcul de l'intégrale de Gauss $I=\int_0^{+\infty}e^{-x^2}\,dx$ par l'encadrement $u_n\le I_n\le v_n$ et les intégrales de Wallis $a_n$ ;
- **Exercice 4** (Q18–Q24) : probabilités — deux dés choisissent une source $S_A$ ou $S_B$ qui répartit aléatoirement les 16 parties de $I=\{i_1,i_2,i_3,i_4\}$ ; lois binomiales conditionnelles et formule de Bayes ;
- **Exercice 5** (Q25–Q28) : probabilités et séries entières — longueur de liste de loi $a\,p^n$, tirages de 0/1 de probabilité $\lambda$, probabilité conditionnelle $P(S_k\mid T_k)$ obtenue par dérivation terme à terme.

**Limite de la source** : le sujet a été extrait en texte brut et quelques symboles de formules ont été perdus (un « 2 » d'exposant, une racine, un « X »). Les formules retenues sont celles qu'impose la cohérence avec les questions lisibles (l'équivalence $f(x)=x\Leftrightarrow x^3+x-3=0$, la factorisation de $h$, l'encadrement $u_n\le I_n\le v_n$) ; elles sont listées dans la revue.

## Exercice 1 — Endomorphisme de $\mathbb{R}_2[X]$, produit scalaire et projection

### Q1
#### Solution

**a)** Les coordonnées de $f(P_1)$ dans $B_0$ sont $A\begin{pmatrix}1\\1\\1\end{pmatrix}$ :

$$A\begin{pmatrix}1\\1\\1\end{pmatrix}=\begin{pmatrix}a-3\\ b\\ 1\end{pmatrix}$$

$P_1$ est vecteur propre de $f$ ssi $(a-3,b,1)=\lambda(1,1,1)$ pour un réel $\lambda$, c'est-à-dire $\lambda=1$, $a-3=1$ et $b=1$. Il existe donc un unique couple, et la valeur propre associée est 1 :

$$\boxed{(a,b)=(4,1)}$$

$$\boxed{\text{valeur propre } \lambda=1}$$

**b)** Pour $(a,b)=(4,1)$ :

$$A+I_3=\begin{pmatrix}5&-1&-2\\-4&2&4\\5&-1&-2\end{pmatrix}$$

Les première et troisième lignes sont égales, donc $\det(A+I_3)=0$ : $-1$ est valeur propre de $f$.

$\ker(f+\mathrm{Id})$ est l'ensemble des $X=(x,y,z)$ tels que $(A+I_3)X=0$, soit $5x-y-2z=0$ et $-4x+2y+4z=0$. La seconde équation donne $y=2x-2z$, qui reportée dans la première donne $3x=0$, d'où $x=0$ et $y=-2z$ :

$$\boxed{\ker(f+\mathrm{Id})=\mathrm{Vect}(X^2-2X)}$$

### Q2
#### Solution

Le polynôme caractéristique de $f$ (développé selon la première ligne) est :

$$\chi_f(X)=\det(XI_3-A)=(X+1)(X-1)(X-2)$$

Les trois valeurs propres $-1$, $1$, $2$ sont simples et $\dim E=3$ : $f$ est diagonalisable. Les sous-espaces propres se lisent sur les noyaux de $A+I_3$, $A-I_3$, $A-2I_3$ :

$$E_{-1}=\mathrm{Vect}(X^2-2X)$$

$$E_1=\mathrm{Vect}(1+X+X^2)$$

$$E_2=\mathrm{Vect}(1+X^2)$$

$$
\boxed{\mathcal{B}'=(X^2-2X,\ 1+X+X^2,\ 1+X^2)}
$$

### Q3
#### Solution

L'application $\phi$ est bilinéaire et symétrique (formule explicite en les coordonnées). Pour $P=p_0+p_1X+p_2X^2$ :

$$\phi(P,P)=p_0^2+p_1^2+2p_2^2\ge 0$$

avec égalité si et seulement si $p_0=p_1=p_2=0$, c'est-à-dire $P=0$. $\phi$ est donc définie positive : **c'est un produit scalaire sur $E$** (qui pondère le coefficient de $X^2$ par 2).

### Q4
#### Solution

**a)** $E_{-1}=\mathrm{Vect}(P_{-1})$ avec $P_{-1}=X^2-2X$, de coordonnées $(0,-2,1)$ dans $B_0$. Pour $Q=q_0+q_1X+q_2X^2$ quelconque :

$$\phi(P_{-1},Q)=0\cdot q_0+(-2)q_1+2\cdot 1\cdot q_2=-2q_1+2q_2$$

s'annule ssi $q_1=q_2$. Parmi les vecteurs propres de $f$, ceux de $E_1$ (coordonnées $(1,1,1)$) vérifient $q_1=q_2$, ceux de $E_2$ (coordonnées $(1,0,1)$) non. Ainsi $E_{-1}\perp E_1$ pour $\phi$ :

$$\boxed{\mu=1}$$

**b)** Non. La base $\mathcal{B}'$ de Q2 n'est pas orthogonale pour $\phi$ : par exemple

$$\phi(X^2-2X,\ 1+X^2)=2\ne 0$$

(les premier et troisième vecteurs de $\mathcal{B}'$ ne sont pas orthogonaux).

### Q5
#### Solution

**a)** La matrice des coordonnées de $C=(1+X+X^2,\ 2X-X^2,\ 1+X^2)$ dans $B_0$ est de déterminant non nul :

$$\det\begin{pmatrix}1&0&1\\1&2&0\\1&-1&1\end{pmatrix}=-1\ne 0$$

Comme $\dim E=3$, la famille $C$ est une base de $E$.

**b)** On applique à $C=(C_1,C_2,C_3)$ un procédé de Gram-Schmidt pour $\phi$. On pose $Q_1=C_1=1+X+X^2$. Ensuite :

$$\phi(C_2,Q_1)=\phi(2X-X^2,\ 1+X+X^2)=0\cdot1+2\cdot1+2(-1)\cdot1=0$$

donc $Q_2=C_2=2X-X^2$. Enfin, avec $\phi(Q_1,Q_1)=4$, $\phi(Q_2,Q_2)=6$, $\phi(C_3,Q_1)=3$ et $\phi(C_3,Q_2)=-2$ :

$$Q_3=C_3-\frac{\phi(C_3,Q_1)}{\phi(Q_1,Q_1)}Q_1-\frac{\phi(C_3,Q_2)}{\phi(Q_2,Q_2)}Q_2=1+X^2-\frac34(1+X+X^2)+\frac13(2X-X^2)$$

soit, après réduction :

$$\boxed{(Q_1,Q_2,Q_3)=\bigl(1+X+X^2,\ 2X-X^2,\ 3-X-X^2\bigr)}$$

On vérifie $\phi(Q_1,Q_3)=3-1-2=0$ et $\phi(Q_2,Q_3)=-2+2=0$ : la famille est orthogonale pour $\phi$, donc libre ; comme elle comporte 3 vecteurs en dimension 3, c'est une base de $E$. Les conditions $\mathrm{Vect}(Q_1)=\mathrm{Vect}(1+X+X^2)$ et $\mathrm{Vect}(Q_1,Q_2)=\mathrm{Vect}(1+X+X^2,\ 2X-X^2)$ sont satisfaites.

**c)** Les normes sont les racines carrées des $\phi(Q_i,Q_i)$ :

$$\boxed{\|Q_1\|=\sqrt{4}=2}$$

$$\boxed{\|Q_2\|=\sqrt{6}}$$

$$\boxed{\|Q_3\|=\sqrt{12}=2\sqrt3}$$

### Q6
#### Solution

**a)** Si $P=\alpha Q_1+\beta Q_2+\gamma Q_3$, l'orthogonalité de la base donne, en prenant le produit scalaire avec $Q_i$ :

$$\alpha=\frac{\phi(P,Q_1)}{4}$$

$$\beta=\frac{\phi(P,Q_2)}{6}$$

$$\gamma=\frac{\phi(P,Q_3)}{12}$$

**b)** $F=\mathrm{Vect}(Q_1)$ et $G=\mathrm{Vect}(Q_2,Q_3)$. La base $(Q_1,Q_2,Q_3)$ étant orthogonale, $F\perp G$ ; en particulier $F\cap G=\{0\}$ (si $X\in F\cap G$, alors $\phi(X,X)=0$ donc $X=0$) et $\dim F+\dim G=1+2=3=\dim E$ :

$$\boxed{E=F\oplus G}$$

**c)** La projection vectorielle $p$ sur $F$ parallèlement à $G$ est l'endomorphisme défini par : pour tout $P\in E$, $p(P)\in F$ et $P-p(P)\in G$. Avec la base orthogonale :

$$p(P)=\frac{\phi(P,Q_1)}{\phi(Q_1,Q_1)}\,Q_1=\frac{p_0+p_1+2p_2}{4}\,(1+X+X^2)$$

pour $P=p_0+p_1X+p_2X^2$. En lisant les images de $1$, $X$, $X^2$ (colonnes) :

$$
\boxed{\mathrm{Mat}_{B_0}(p)=\begin{pmatrix}1/4&1/4&1/2\\1/4&1/4&1/2\\1/4&1/4&1/2\end{pmatrix}}
$$

## Exercice 2 — Suite récurrente $u_{n+1}=f(u_n)$, $f(x)=\dfrac{3}{1+x^2}$

### Q7
#### Solution

**a)** $f$ est dérivable sur $\mathbb{R}_+$ et :

$$f'(x)=-\frac{6x}{(1+x^2)^2}\le 0$$

avec égalité seulement en $x=0$ : $f$ est strictement décroissante sur $\mathbb{R}_+$, de $f(0)=3$ vers $\lim_{x\to+\infty}f(x)=0$. Tableau de variations : $f$ décroît de 3 (en 0) à 0 (à l'infini).

**b)** Pour $x\in\mathbb{R}_+$, comme $1+x^2>0$ :

$$f(x)=x\iff 3=x(1+x^2)\iff x^3+x-3=0$$

Posons $g(x)=x^3+x-3$ sur $\mathbb{R}$ : $g$ est continue, strictement croissante car $g'(x)=3x^2+1>0$, et $g(1)=-1<0<7=g(2)$. Elle s'annule donc une unique fois, en un réel $\alpha\in\,]1,2[$. Comme $\alpha>0$, c'est l'unique solution dans $\mathbb{R}_+$ :

L'équation admet donc une unique solution dans $\mathbb{R}_+$, notée $\alpha$ :

$$\boxed{1<\alpha<2}$$

$$\boxed{\alpha^3+\alpha=3}$$

### Q8
#### Solution

**a)** Le dénominateur $(1+x^2)^2+9$ est strictement positif, donc $h(x)=0$ équivaut à $(x^2-3x+1)(x^3+x-3)=0$. Le second facteur ne s'annule que pour $x=\alpha$ (Q7b) ; le premier a pour racines $\beta=\frac{3-\sqrt5}{2}$ et $\beta'=\frac{3+\sqrt5}{2}$. On a $0<\beta<1<\alpha<2<\beta'$ (car $\sqrt5<3$ et $\alpha\in\,]1,2[$), d'où exactement trois solutions distinctes :

$$\boxed{h(x)=0\iff x\in\{\beta,\alpha,\beta'\}}$$

$$\boxed{0<\beta<\alpha<\beta'}$$

**b)** Comme le dénominateur est positif, $\mathrm{signe}(h)=-\mathrm{signe}(x^2-3x+1)\times\mathrm{signe}(x^3+x-3)$. Le trinôme est positif sur $[0,\beta[\cup\,]\beta',+\infty[$, négatif sur $]\beta,\beta'[$, et $x^3+x-3$ est négatif sur $[0,\alpha[$, positif sur $]\alpha,+\infty[$. D'où :

$$h>0 \text{ sur } [0,\beta[\cup\,]\alpha,\beta'[$$

$$h<0 \text{ sur } ]\beta,\alpha[\cup\,]\beta',+\infty[$$

$$h(\beta)=h(\alpha)=h(\beta')=0$$

**c)** $\beta$ et $\beta'$ sont les racines de $X^2-3X+1$, donc $\beta+\beta'=3$ et $\beta\beta'=1$. Alors $\beta^2=3\beta-1$, d'où $1+\beta^2=3\beta$ :

$$f(\beta)=\frac{3}{1+\beta^2}=\frac{3}{3\beta}=\frac1\beta=\beta'$$

et de même $f(\beta')=3/(3\beta')=1/\beta'=\beta$ :

$$\boxed{f(\beta)=\frac1\beta=\beta'}$$

$$\boxed{f(\beta')=\frac1{\beta'}=\beta}$$

### Q9
#### Solution

On a $u_0\ge 0$ et, pour tout $x\ge 0$, $f(x)=\dfrac{3}{1+x^2}>0$. Par une récurrence immédiate, $u_n>0$ pour tout $n\ge 1$ : **la suite $(u_n)$ est à termes positifs** (strictement positifs à partir du rang 1 ; elle est de plus bornée par 3 puisque $f(\mathbb{R}_+)\subset\,]0,3]$).

### Q10
#### Solution

**a)** Pour $u_0=1$ :

$$u_1=f(1)=\frac32$$

$$u_2=f\!\left(\frac32\right)=\frac{3}{1+9/4}=\frac{12}{13}$$

On a $u_0<u_1$ mais $u_1>u_2$ ($\frac32>\frac{12}{13}$) : **la suite n'est pas monotone**.

**b)** Pour $u_0=2$ :

$$u_1=f(2)=\frac35$$

$$u_2=f\!\left(\frac35\right)=\frac{3}{1+9/25}=\frac{75}{34}$$

On a $u_0>u_1$ mais $u_1<u_2$ ($\frac{75}{34}>2>\frac35$) : **la suite n'est pas monotone**.

### Q11
#### Solution

**a)** $f$ est strictement décroissante sur $\mathbb{R}_+$ (Q7a) ; la composée de deux fonctions décroissantes est croissante :

$$\boxed{f\circ f \text{ est croissante sur } \mathbb{R}_+}$$

(On peut aussi écrire $(f\circ f)'(x)=f'(f(x))\,f'(x)\ge 0$ car les deux facteurs sont négatifs.)

**b)** Posons $g=f\circ f$ (croissante sur $\mathbb{R}_+$). Alors $u_{2n+2}=g(u_{2n})$ et $u_{2n+2}-u_{2n}=h(u_{2n})$. Si $u_0\in[0,\beta]$ : comme $g(0)=f(3)=\frac{3}{10}$ et $g(\beta)=\beta$, la croissance de $g$ donne $g([0,\beta])=[\frac{3}{10},\beta]\subset[0,\beta]$, donc par récurrence $u_{2n}\in[0,\beta]$ pour tout $n$. Or $h\ge 0$ sur $[0,\beta]$ (Q8b), d'où $u_{2n+2}\ge u_{2n}$ : **$(u_{2n})$ est croissante**. De même $u_1=f(u_0)\in[f(\beta),f(0)]=[\beta',3]$ et $g([\beta',3])=[\beta',g(3)]\subset[\beta',3]$ (car $g(3)=f(\frac{3}{10})=\frac{300}{109}<3$), donc $u_{2n+1}\in[\beta',3]$ ; comme $h\le 0$ sur $[\beta',+\infty[$, on obtient $u_{2n+3}\le u_{2n+1}$ : **$(u_{2n+1})$ est décroissante**.

**c)** Pour $u_0=1\in\,]\beta,\alpha[$ (on a $h(1)=-\frac{1}{13}<0$) : $(u_{2n})$ est décroissante. De plus $u_1=\frac32\in\,]\alpha,\beta'[$ (car $h(\frac32)>0$) : $(u_{2n+1})$ est croissante.
Pour $u_0=2\in\,]\alpha,\beta'[$ (on a $h(2)=\frac{7}{34}>0$) : $(u_{2n})$ est croissante. De plus $u_1=\frac35\in\,]\beta,\alpha[$ (car $h(\frac35)<0$) : $(u_{2n+1})$ est décroissante.

**d)** La suite $(u_{2n})$ est monotone (admis) et bornée (les $u_n$ restent dans $[0,3]$), donc elle converge vers un réel $\ell$. Par continuité de $g$, en passant à la limite dans $u_{2n+2}=g(u_{2n})$ : $\ell=g(\ell)$, c'est-à-dire $h(\ell)=0$ (Q8a) :

$$\boxed{\ell\in\{\alpha,\beta,\beta'\}}$$

**e)** Même raisonnement sur $(u_{2n+1})$ (monotone bornée, relation $u_{2n+3}=g(u_{2n+1})$) :

$$\boxed{\ell'\in\{\alpha,\beta,\beta'\}}$$

### Q12
#### Solution

$f(\alpha)=\alpha$ (Q7b), donc par récurrence $u_n=\alpha$ pour tout $n$ : la suite est **constante** (égale à $\alpha$). Elle est convergente, de limite $\alpha$.

### Q13
#### Solution

Si $u_0=\beta$, alors $u_1=f(\beta)=\beta'$ (Q8c) puis $u_2=f(\beta')=\beta$, etc. : $u_{2n}=\beta$ et $u_{2n+1}=\beta'$ pour tout $n$ (si $u_0=\beta'$, les rôles sont échangés). Les deux suites extraites sont constantes, donc convergentes ; mais leurs limites $\beta$ et $\beta'$ sont distinctes : **la suite $(u_n)$ diverge** (elle oscille entre $\beta$ et $\beta'$).

### Q14
#### Solution

On suppose $u_0\in[0,\beta[$.

**a)** Par récurrence comme en Q11b : $u_0<\beta$ et $g$ strictement croissante donnent $u_{2n+2}=g(u_{2n})<g(\beta)=\beta$, avec $u_{2n}\ge 0$ :

$$\boxed{\forall n\in\mathbb{N},\quad u_{2n}\in[0,\beta[}$$

**b)** $u_1=f(u_0)\in\,]f(\beta),f(0)]=\,]\beta',3]$ et $g$ envoie $[\beta',3]$ dans $[\beta',3]$ (Q11b), donc par récurrence :

$$\boxed{\forall n\in\mathbb{N},\quad u_{2n+1}\in[\beta',3]}$$

**c)** D'après Q11b, $(u_{2n})$ est croissante ; majorée par $\beta$ (Q14a), elle converge vers $\ell\in\{\alpha,\beta,\beta'\}$ (Q11d) avec $\ell\le\beta$. Or $\alpha>1>\beta$ et $\beta'>\beta$, donc :

$$\boxed{u_{2n}\longrightarrow \beta}$$

$(u_{2n+1})$ est décroissante et minorée par $\beta'$ (Q14b), donc converge vers $\ell'\in\{\alpha,\beta,\beta'\}$ avec $\ell'\ge\beta'$, ce qui force :

$$\boxed{u_{2n+1}\longrightarrow \beta'}$$

**d)** **Non** : les deux suites extraites convergent vers des limites différentes ($\beta\ne\beta'$), donc la suite $(u_n)$ diverge.

## Exercice 3 — Intégrale de Gauss $I=\int_0^{+\infty}e^{-x^2}\,dx$

### Q15
#### Solution

**a)** Pour $x\ge 1$ : $x^2\ge x$ donc $0\le e^{-x^2}\le e^{-x}$, et $\int_1^{+\infty}e^{-x}\,dx=e^{-1}$ converge. Par comparaison de fonctions positives :

$$\boxed{\int_1^{+\infty}e^{-x^2}\,dx \text{ converge}}$$

**b)** La fonction $x\mapsto e^{-x^2}$ est continue sur le segment $[0,1]$, donc $\int_0^1 e^{-x^2}\,dx$ existe (intégrale propre). Avec Q15a :

$$\boxed{I=\int_0^{+\infty}e^{-x^2}\,dx \text{ converge}}$$

### Q16
#### Solution

**a)** Posons $\psi(x)=x-\ln(1+x)$ pour $x>-1$. Alors $\psi'(x)=1-\frac{1}{1+x}=\frac{x}{1+x}$ : $\psi$ décroît sur $]-1,0]$ et croît sur $[0,+\infty[$, donc atteint son minimum en 0, avec $\psi(0)=0$. Ainsi :

$$\boxed{\forall x\in\,]-1,+\infty[,\quad \ln(1+x)\le x}$$

**b) i)** Soit $n\in\mathbb{N}^*$ et $t\in[0,\sqrt n]$ ; posons $u=\frac{t^2}{n}\in[0,1]$. En appliquant a) à $-u\in\,]-1,0]$ : $\ln(1-u)\le -u$, donc $1-u\le e^{-u}$, et comme les deux membres sont positifs, $\sqrt{1-u}\le e^{-u/2}$ :

$$\boxed{\forall n\in\mathbb{N}^*,\ \forall t\in[0,\sqrt n],\quad \sqrt{1-\frac{t^2}{n}}\le \exp\!\left(-\frac{t^2}{2n}\right)}$$

**ii)** En appliquant a) à $u=\frac{t^2}{n}\ge 0$ : $\ln(1+u)\le u$, donc $1+u\le e^{u}$ :

$$\boxed{\forall n\in\mathbb{N}^*,\ \forall t\in[0,\sqrt n],\quad \exp\!\left(-\frac{t^2}{n}\right)\le \frac{1}{1+\frac{t^2}{n}}}$$

**c) i)** Pour $t\ge 1$ et $n\ge 1$ : $\left(1+\frac{t^2}{n}\right)^n\ge\left(\frac{t^2}{n}\right)^n=\frac{t^{2n}}{n^n}$, donc $\frac{1}{(1+t^2/n)^n}\le\frac{n^n}{t^{2n}}$. Or $\int_1^{+\infty}\frac{dt}{t^{2n}}$ converge car $2n\ge 2>1$ ; par comparaison :

$$\boxed{\forall n\in\mathbb{N}^*,\quad v_n=\int_0^{+\infty}\frac{dt}{(1+t^2/n)^n} \text{ converge}}$$

**ii)** En élevant l'inégalité de b) i) à la puissance $2n$ (les deux membres sont positifs) : $\left(1-\frac{t^2}{n}\right)^n\le e^{-t^2}$ sur $[0,\sqrt n]$. Par positivité et intégration sur $[0,\sqrt n]$ :

$$\boxed{\forall n\ge 1,\quad u_n\le I_n}$$

**iii)** En élevant l'inégalité de b) ii) à la puissance $n$ : $e^{-t^2}\le\frac{1}{(1+t^2/n)^n}$ sur $[0,\sqrt n]$. Donc $I_n\le\int_0^{\sqrt n}\frac{dt}{(1+t^2/n)^n}\le v_n$ (l'intégrande est positif) :

$$\boxed{\forall n\in\mathbb{N}^*,\quad u_n\le I_n\le v_n}$$

### Q17
#### Solution

**a)** Dans $a_{2n+1}=\int_0^{\pi/2}\cos^{2n+1}x\,dx$, le changement de variable $t=\varphi_1(x)=\sqrt n\sin x$ donne $dt=\sqrt n\cos x\,dx$ et $\cos^{2n}x=\left(1-\frac{t^2}{n}\right)^n$, avec $t$ parcourant $[0,\sqrt n]$ quand $x$ parcourt $[0,\frac\pi2]$ :

$$\boxed{\forall n\ge 1,\quad u_n=\sqrt n\,a_{2n+1}}$$

**b)** Dans $v_n=\int_0^{+\infty}\frac{dt}{(1+t^2/n)^n}$, le changement de variable $t=\varphi_2(x)=\sqrt n\tan x$ donne $dt=\sqrt n\,\frac{dx}{\cos^2 x}$ et $1+\frac{t^2}{n}=1+\tan^2x=\frac{1}{\cos^2x}$, donc l'intégrande devient $\sqrt n\cos^{2n-2}x\,dx$, avec $x$ parcourant $[0,\frac\pi2[$ :

$$\boxed{\forall n\ge 1,\quad v_n=\sqrt n\,a_{2n-2}}$$

**c)** Par définition de l'intégrale généralisée (intégrande positif), $I_n=\int_0^{\sqrt n}e^{-t^2}\,dt\to I$. D'après a) et l'équivalent admis $a_m\sim\sqrt{\frac{\pi}{2m}}$ :

$$u_n=\sqrt n\,a_{2n+1}\sim\sqrt n\sqrt{\frac{\pi}{2(2n+1)}}\longrightarrow\frac{\sqrt\pi}{2}$$

et d'après b) :

$$v_n=\sqrt n\,a_{2n-2}\sim\sqrt n\sqrt{\frac{\pi}{2(2n-2)}}\longrightarrow\frac{\sqrt\pi}{2}$$

L'encadrement $u_n\le I_n\le v_n$ (Q16c iii), avec $u_n\to\frac{\sqrt\pi}{2}$ et $v_n\to\frac{\sqrt\pi}{2}$, conclut par le théorème des gendarmes :

$$\boxed{I=\int_0^{+\infty}e^{-x^2}\,dx=\frac{\sqrt\pi}{2}}$$

## Exercice 4 — Jeu d'énigme à deux sources d'information

### Q18
#### Solution

Il y a $36$ issues équiprobables pour le couple de dés. Pour $s\in\{2,3,4,5,6\}$, il y a $s-1$ couples de somme $s$, donc $15$ couples réalisent $S\le 6$ :

$$\boxed{P(A)=\frac{15}{36}=\frac{5}{12}}$$

$$\boxed{P(B)=\frac{21}{36}=\frac{7}{12}}$$

### Q19
#### Solution

Une information contenant $i_4$ s'écrit $\{i_4\}\cup J$ avec $J\subset\{i_1,i_2,i_3\}$ : il y en a $2^3=8$. Par cardinal : $1$ de cardinal 1, $\binom31=3$ de cardinal 2, $\binom32=3$ de cardinal 3, $\binom33=1$ de cardinal 4, soit $1+3+3+1$ :

$$\boxed{\text{8 informations contiennent } i_4}$$

### Q20
#### Solution

Chaque joueur tire, indépendamment des autres, une information choisie uniformément parmi les 8 informations de la source interrogée. $S_A$ en contient $k$ avec $i_4$, donc $S_B$ en contient $8-k$ :

$$\boxed{P(C_i)=\frac{k}{8}\quad (i\in\{1,2,3\})}$$

$$\boxed{P(C_i')=\frac{8-k}{8}\quad (i\in\{1,2,3\})}$$

### Q21
#### Solution

Conditionnellement à la source interrogée, les trois tirages sont indépendants et le nombre de joueurs obtenant une information contenant $i_4$ suit une loi binomiale. Par les probabilités totales :

$$P=\frac{5}{12}\binom32\left(\frac{k}{8}\right)^2\frac{8-k}{8}+\frac{7}{12}\binom32\left(\frac{8-k}{8}\right)^2\frac{k}{8}$$

$$\boxed{P(\text{exactement deux informations avec } i_4)=\frac{k(8-k)(28-k)}{1024}}$$

### Q22
#### Solution

Par les probabilités totales :

$$P=\frac{5}{12}\left(\frac{k}{8}\right)^3+\frac{7}{12}\left(\frac{8-k}{8}\right)^3$$

$$\boxed{P(\text{chacun des trois joueurs obtient } i_4)=\frac{5k^3+7(8-k)^3}{6144}}$$

### Q23
#### Solution

Par la formule de Bayes, sachant que l'équipe a obtenu trois informations contenant $i_4$ :

$$P(A\mid \text{trois } i_4)=\frac{\frac{5}{12}\left(\frac{k}{8}\right)^3}{\frac{5k^3+7(8-k)^3}{6144}}$$

$$\boxed{P(A\mid \text{trois informations avec } i_4)=\frac{5k^3}{5k^3+7(8-k)^3}}$$

### Q24
#### Solution

On cherche $k\in\{0,\dots,8\}$ tel que $\frac{5k^3}{5k^3+7(8-k)^3}\ge 0{,}8$, c'est-à-dire $5k^3\ge\frac45\bigl(5k^3+7(8-k)^3\bigr)$, ou encore $k^3\ge 5{,}6\,(8-k)^3$, soit $\frac{k}{8-k}\ge\sqrt[3]{5{,}6}\approx 1{,}78$. Essais numériques : pour $k=5$, $\frac{625}{625+189}=\frac{625}{814}\approx 0{,}77<0{,}8$ ; pour $k=6$, $\frac{1080}{1080+56}=\frac{1080}{1136}\approx 0{,}95\ge 0{,}8$ ; $k=7$ et $k=8$ conviennent aussi.

$$\boxed{k\in\{6,7,8\}}$$

## Exercice 5 — Simulation de listes de 0 et 1

### Q25
#### Solution

La série $\sum_{n\ge1}p^n$ est géométrique de raison $p\in\,]0,1[$ :

$$\sum_{n\in\mathbb{N}^*}P(X=n)=a\sum_{n\ge1}p^n=a\,\frac{p}{1-p}=1$$

$$\boxed{a=\frac{1-p}{p}}$$

### Q26
#### Solution

$T_k$ est l'événement « la liste contient au moins $k$ valeurs », c'est-à-dire $\{n\ge k\}$ :

$$P(T_k)=\sum_{n\ge k}a\,p^n=a\,\frac{p^k}{1-p}$$

$$\boxed{P(T_k)=p^{k-1}}$$

### Q27
#### Solution

**a)** Sachant $L_j$ (liste de $j$ valeurs, $j\ge k$), chaque valeur vaut 1 indépendamment avec probabilité $\lambda$, donc le nombre de 1 suit la loi binomiale $\mathcal{B}(j,\lambda)$ :

$$\boxed{P(S_k\mid L_j)=\binom{j}{k}\lambda^k(1-\lambda)^{j-k}}$$

**b)** Les événements $L_j$, $j\ge1$, forment un système complet d'événements, donc :

$$P(S_k\cap T_k)=\sum_{j\ge k}P(S_k\mid L_j)\,P(L_j)=\sum_{j\ge k}\binom{j}{k}\lambda^k(1-\lambda)^{j-k}a\,p^j$$

et en écrivant $\binom{j}{k}=\frac{j(j-1)\cdots(j-k+1)}{k!}$ :

$$
\boxed{P(S_k\cap T_k)=\frac{a(\lambda p)^k}{k!}\sum_{j=k}^{+\infty}j(j-1)\cdots(j-k+1)\,(1-\lambda)^{j-k}p^{j-k}}
$$

### Q28
#### Solution

**a)** Au voisinage de 0 :

$$f(x)=\frac{1}{1-x}=\sum_{n\ge0}x^n$$

série entière de rayon de convergence $R=1$.

**b)** Théorème de dérivation terme à terme : si $\sum a_nx^n$ a un rayon de convergence $R>0$, alors sa somme est dérivable sur $]-R,R[$ et sa dérivée s'obtient en dérivant terme à terme, avec le même rayon $R$. Appliqué $k$ fois à $f$ avec $x=p(1-\lambda)\in\,]0,1[$ et le résultat admis $f^{(k)}(x)=\frac{k!}{(1-x)^{k+1}}$ :

$$\sum_{j\ge k}j(j-1)\cdots(j-k+1)\,x^{j-k}=f^{(k)}(x)=\frac{k!}{(1-x)^{k+1}}$$

Reporté dans Q27b avec $x=p(1-\lambda)$ (et $1-x=1-p+p\lambda$) : $P(S_k\cap T_k)=\dfrac{a(\lambda p)^k}{(1-p+p\lambda)^{k+1}}$. Enfin, comme $P(T_k)=p^{k-1}$ (Q26) :

$$P(S_k\mid T_k)=\frac{P(S_k\cap T_k)}{P(T_k)}=\frac{a(\lambda p)^k}{(1-p+p\lambda)^{k+1}\,p^{k-1}}$$

$$
\boxed{P(S_k\mid T_k)=\frac{(1-p)\,\lambda^k}{(1-p+p\lambda)^{k+1}}}
$$

## Bilan

- **Exercice 1** : vecteur propre = système $A(1,1,1)^T=\lambda(1,1,1)^T$ → $(a,b)=(4,1)$, $\lambda=1$ ; $\chi_f=(X+1)(X-1)(X-2)$, trois valeurs propres simples donc $f$ diagonalisable, $\mathcal{B}'=(X^2-2X,\,1+X+X^2,\,1+X^2)$ ; $\phi$ produit scalaire (pondération 2 sur $X^2$) ; $E_{-1}\perp E_1$ donc $\mu=1$, mais $\mathcal{B}'$ non orthogonale ($\phi(X^2-2X,1+X^2)=2$) ; Gram-Schmidt : $(Q_1,Q_2,Q_3)=(1+X+X^2,\,2X-X^2,\,3-X-X^2)$, normes $2,\sqrt6,2\sqrt3$ ; coordonnées dans une base orthogonale par produits scalaires ; $E=F\oplus G$ ; matrice de la projection sur $F$ parallèlement à $G$ : $\frac14\begin{pmatrix}1&1&2\\1&1&2\\1&1&2\end{pmatrix}$.
- **Exercice 2** : $f(x)=3/(1+x^2)$ strictement décroissante de 3 à 0 ; $f(x)=x\iff x^3+x-3=0$, unique solution $\alpha\in\,]1,2[$ ; racines de $h$ : $\beta=\frac{3-\sqrt5}{2}<\alpha<\beta'=\frac{3+\sqrt5}{2}$, avec $\beta\beta'=1$ et $f(\beta)=\beta'$, $f(\beta')=\beta$ ; $f\circ f$ croissante ; signe de $h$ par tableau ; $u_{2n+2}-u_{2n}=h(u_{2n})$ et $g([0,\beta])\subset[0,\beta]$, $g([\beta',3])\subset[\beta',3]$ ; limites possibles dans $\{\alpha,\beta,\beta'\}$ ; $u_0=\alpha$ : suite constante ; $u_0\in\{\beta,\beta'\}$ : 2-cycle, divergence ; $u_0\in[0,\beta[$ : $u_{2n}\uparrow\beta$, $u_{2n+1}\downarrow\beta'$, $(u_n)$ diverge.
- **Exercice 3** : convergence par $e^{-x^2}\le e^{-x}$ pour $x\ge1$ ; $\ln(1+x)\le x$ ; $\sqrt{1-u}\le e^{-u/2}$ et $e^{-u}\le\frac{1}{1+u}$ ; $u_n\le I_n\le v_n$ ; changements de variable $t=\sqrt n\sin x$ et $t=\sqrt n\tan x$ donnant $u_n=\sqrt n\,a_{2n+1}$ et $v_n=\sqrt n\,a_{2n-2}$ ; Wallis $a_n\sim\sqrt{\pi/(2n)}$ ; gendarmes → $I=\frac{\sqrt\pi}{2}$.
- **Exercice 4** : $P(A)=\frac{5}{12}$, $P(B)=\frac{7}{12}$ ; 8 informations contiennent $i_4$ ; $P(C_i)=\frac{k}{8}$, $P(C_i')=\frac{8-k}{8}$ ; exactement deux $i_4$ : $\frac{k(8-k)(28-k)}{1024}$ ; trois $i_4$ : $\frac{5k^3+7(8-k)^3}{6144}$ ; Bayes : $\frac{5k^3}{5k^3+7(8-k)^3}\ge0{,}8\iff k\in\{6,7,8\}$.
- **Exercice 5** : $a=\frac{1-p}{p}$ ; $P(T_k)=p^{k-1}$ ; $P(S_k\mid L_j)=\binom jk\lambda^k(1-\lambda)^{j-k}$ ; $P(S_k\cap T_k)=\frac{a(\lambda p)^k}{k!}\sum_{j\ge k}j\cdots(j-k+1)(1-\lambda)^{j-k}p^{j-k}$ ; dérivation de $\frac{1}{1-x}$ : $P(S_k\mid T_k)=\frac{(1-p)\lambda^k}{(1-p+p\lambda)^{k+1}}$.
