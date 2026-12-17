# BCE ECS — Mathématiques S (HEC) 2017 · Corrigé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | GPT-6.2 Astra | max · vitesse non renseignée | non renseignée | — |

## Présentation du sujet

L’épreuve, d’une durée de quatre heures, étudie deux procédés d’approximation polynomiale. La partie I établit des propriétés algébriques et probabilistes des polynômes de Bernstein. La partie II construit l’interpolant de Lagrange et donne son reste. La partie III applique ces résultats à une famille de fonctions rationnelles pour mettre en évidence le phénomène de Runge. Les parties II et III sont indépendantes de la partie I.

## Partie I — Quelques propriétés des polynômes de Bernstein

On note $A_k=X^k$ et $\mathcal C_n=(A_0,\ldots,A_n)$. Les polynômes et l’opérateur étudiés sont définis par
$$
\begin{aligned}
B_{n,k}(X)&=\binom nk X^k(1-X)^{n-k},\\
T_n(P)&=\sum_{k=0}^n P(k/n)B_{n,k}.
\end{aligned}
$$

### Q1
#### Solution

**a)** Les trois polynômes sont $(1-X)^2$, $2X(1-X)$ et $X^2$. Leurs coordonnées en colonnes donnent
$$
K_2=\begin{pmatrix}
1&0&0\\
-2&2&0\\
1&-2&1
\end{pmatrix}.
$$

**b)** La matrice $K_2$ est triangulaire à diagonale non nulle, donc inversible. **La famille est une base de $\mathbb R_2[X]$.**

**c)** En sommant les trois polynômes, puis en les pondérant par les valeurs de $X$ et de $X^2$ en $0,1/2,1$, on obtient
$$
\begin{aligned}
T_2(A_0)&=1,\\
T_2(A_1)&=X,\\
T_2(A_2)&=\tfrac14 B_{2,1}+B_{2,2}\\
&=\tfrac12 X+\tfrac12 X^2.
\end{aligned}
$$
Ainsi,
$$
H_2=\begin{pmatrix}
1&0&0\\
0&1&1/2\\
0&0&1/2
\end{pmatrix}.
$$
Ses valeurs propres sont $1$ et $1/2$. Pour $P=a+bX+cX^2$, l’équation $T_2(P)=P$ impose seulement $c=0$ ; l’équation $T_2(P)=P/2$ impose $a=0$ et $b=-c$. Ainsi,
$$
\begin{aligned}
E_1&=\operatorname{Vect}(1,X),\\
E_{1/2}&=\operatorname{Vect}(X^2-X).
\end{aligned}
$$

### Q2
#### Solution

**a)** La plus petite puissance de $X$ dans $B_{n,k}$ est $X^k$, de coefficient $\binom nk\ne0$. La matrice des $B_{n,k}$ dans $\mathcal C_n$ est donc triangulaire inférieure à diagonale non nulle. **La famille est libre et, de cardinal $n+1$, forme une base de $\mathbb R_n[X]$.**

**b)** $T_n$ est linéaire par linéarité des évaluations, et à valeurs dans $\mathbb R_n[X]$. Si $T_n(P)=0$, la liberté précédente impose $P(k/n)=0$ pour $0\le k\le n$. Ayant $n+1$ racines distinctes et étant de degré au plus $n$, $P$ est nul. Cet endomorphisme injectif en dimension finie est donc **un automorphisme**.

**c)** Par la formule du binôme, $T_n(A_0)=(X+(1-X))^n=1$. L’identité $k\binom nk=n\binom{n-1}{k-1}$ pour $k\ge1$ donne
$$
\begin{aligned}
T_n(A_1)
&=X\sum_{j=0}^{n-1}\binom{n-1}{j}X^j(1-X)^{n-1-j}\\
&=X.
\end{aligned}
$$

**d)** Posons $R_k=T_n(A_k)$. On a $R_0=1$. Si $R_k$ est de degré $k$ et de coefficient dominant $\alpha_k$, la relation admise
$$
R_{k+1}=\tfrac1n X(1-X)R_k'+XR_k
$$
donne un degré au plus $k+1$ et un coefficient de $X^{k+1}$ égal à $(1-k/n)\alpha_k$. Ce coefficient ne s’annule pas pour $k<n$. Par récurrence,
$$\boxed{\deg T_n(A_k)=k\qquad(0\le k\le n).}$$

**e)** Comme $\alpha_0=1$, la récurrence précédente donne, produit vide compris,
$$\boxed{\alpha_k=\frac{n!}{(n-k)!\,n^k}.}$$
La matrice de $T_n$ dans $\mathcal C_n$ est triangulaire supérieure, de diagonale $(\alpha_0,\ldots,\alpha_n)$. On a $\alpha_0=\alpha_1=1$ ; à partir de $k=1$, chaque passage de $\alpha_k$ à $\alpha_{k+1}$, lorsqu’il existe, multiplie par un réel strictement compris entre $0$ et $1$. Les $n-1$ valeurs $\alpha_2,\ldots,\alpha_n$ sont donc simples. Pour la valeur double $1$, les polynômes $1$ et $X$ sont deux vecteurs propres indépendants. On obtient ainsi $n+1$ vecteurs propres indépendants : **$T_n$ est diagonalisable**, y compris pour $n=1$, où c’est l’identité.

### Q3
#### Solution

**a)** Pour $Z_n$ de loi binomiale $\mathcal B(n,z)$, la variable $\overline Z_n=Z_n/n$ a pour espérance $z$ et pour variance $z(1-z)/n$. Pour tout $\eta>0$, l’inégalité de Bienaymé-Tchebychev donne
$$
\mathbb P(|\overline Z_n-z|\ge\eta)\le\frac{z(1-z)}{n\eta^2}.
$$
Le majorant tend vers zéro : **$\overline Z_n$ converge en probabilité vers $z$.**

**b)** $|f|$ est continue sur le compact $[0,1]$. Elle y atteint un maximum fini $M$.

**c)** Sur $U_n$, l’inégalité triangulaire donne $|f(\overline Z_n)-f(z)|\le 2M$. Sur $U_n^c$, cette différence absolue est au plus $\varepsilon$ par définition. D’où
$$
\boxed{|f(\overline Z_n)-f(z)|\le 2M\mathbf 1_{U_n}+\varepsilon\mathbf 1_{U_n^c}.}
$$

**d)** Par continuité de $f$ en $z$, il existe $\eta>0$ tel que $|u-z|<\eta$ entraîne $|f(u)-f(z)|\le\varepsilon$ pour $u\in[0,1]$. Ainsi $\mathbb P(U_n)\le\mathbb P(|\overline Z_n-z|\ge\eta)\to0$. En prenant l’espérance dans c), on obtient
$$
\left|\mathbb E[f(\overline Z_n)]-f(z)\right|\le 2M\mathbb P(U_n)+\varepsilon.
$$
Comme $\varepsilon$ est arbitraire, l’espérance tend vers $f(z)$. Or, par la loi de $Z_n$,
$$
\begin{aligned}
\mathbb E[f(\overline Z_n)]&=\sum_{k=0}^n f(k/n)B_{n,k}(z)\\
&=f_n(z).
\end{aligned}
$$
Ainsi **$f_n(z)\to f(z)$ pour tout $z\in[0,1]$.**

### Q4
#### Solution

**a)** Un tirage binomial en Scilab s’obtient par :

```scilab
function Z=binom(n,z)
    Z=grand(1,1,"bin",n,z);
endfunction
```

**b)** Pour $n=100$ et $z=0{,}4$, l’affichage est une moyenne de $N=1000$ réalisations indépendantes de $f(Z_n/n)$. C’est une **estimation de Monte-Carlo de $f_{100}(0{,}4)$**, justifiée par la loi des grands nombres. Cette espérance approche elle-même, par le procédé de Bernstein, la valeur
$$\boxed{f(0{,}4)=-0{,}4\ln(0{,}4).}$$
La fonction donnée est bien continue en zéro puisque $x\ln x\to0$ lorsque $x\to0^+$.

## Partie II — Les polynômes d’interpolation de Lagrange

### Q5
#### Solution

**a)** L’application $\Phi:P\mapsto(P(x_0),\ldots,P(x_n))$ est linéaire. Un polynôme de son noyau a les $n+1$ racines distinctes $x_0,\ldots,x_n$ ; comme son degré est au plus $n$, il est nul. Les espaces de départ et d’arrivée ont même dimension $n+1$. **$\Phi$ est un isomorphisme.**

**b)** Le produit ci-dessous est de degré $n$, vaut $1$ en $x_i$ et $0$ aux autres nœuds. Par unicité de l’antécédent de $e_i$,
$$\boxed{L_i(X)=\prod_{\substack{0\le k\le n\\k\ne i}}\frac{X-x_k}{x_i-x_k}.}$$

**c)** $\Psi(P,Q)$ est le produit scalaire euclidien de $\Phi(P)$ et $\Phi(Q)$. La forme est donc bilinéaire, symétrique et positive ; elle est définie positive par injectivité de $\Phi$. Les $L_i$ sont les images réciproques d’une base et $\Psi(L_i,L_j)=\delta_{ij}$. **Ils forment une base orthonormée.**

**d)** Notons $\mathcal L=(L_0,\ldots,L_n)$. Les coordonnées d’un polynôme $P$ dans $\mathcal L$ sont les $P(x_i)$, en appliquant $\Phi$. La colonne d’indice $j$ de la matrice de passage de $\mathcal L$ à $\mathcal C_n$ donne les coordonnées de $X^j$ dans $\mathcal L$. Ainsi
$$
A=\begin{pmatrix}
1&x_0&\cdots&x_0^n\\
1&x_1&\cdots&x_1^n\\
\vdots&\vdots&&\vdots\\
1&x_n&\cdots&x_n^n
\end{pmatrix}.
$$
La convention est donc $[P]_{\mathcal L}=A[P]_{\mathcal C_n}$ ; la conversion de coordonnées en sens inverse utilise $A^{-1}$.

**e)** Le vecteur $(f(x_0),\ldots,f(x_n))$ possède un unique antécédent par $\Phi$, qui est l’interpolant cherché :
$$\boxed{P_f=\sum_{i=0}^n f(x_i)L_i.}$$

### Q6
#### Solution

**a)** $Q_f-P_f$ s’annule aux $n+1$ nœuds $x_k$. Il est divisible par $w=\prod_{k=0}^n(X-x_k)$. Son degré étant au plus $n+1$, **$Q_f-P_f=\delta w$ pour un réel $\delta$**, éventuellement nul.

**b)** $Q_f$ interpole $f$ aux $x_k$ et en $\bar x$. La fonction $h=f-Q_f$, de classe $C^{n+1}$, possède donc $n+2$ zéros distincts. En les ordonnant et en appliquant le théorème de Rolle entre zéros consécutifs, on obtient au moins $n+1$ zéros de $h'$. En itérant, **il existe $\theta\in{}]a,b[$ tel que $h^{(n+1)}(\theta)=0$.**

**c)** $P_f^{(n+1)}=0$ et $w^{(n+1)}=(n+1)!$, car $w$ est unitaire. Ainsi $f^{(n+1)}(\theta)=(n+1)!\delta$. En évaluant l’identité du a) en $\bar x$, on obtient
$$\boxed{f(\bar x)-P_f(\bar x)=\frac{f^{(n+1)}(\theta)}{(n+1)!}w(\bar x).}$$

**d)** Hors des nœuds, on applique c) avec $\bar x=t$ et on majore la dérivée par sa norme uniforme, finie par continuité. Aux nœuds les deux membres sont nuls. Ainsi, pour tout $t\in[a,b]$,
$$\boxed{|f(t)-P_f(t)|\le\frac{|w(t)|}{(n+1)!}\sup_{s\in[a,b]}|f^{(n+1)}(s)|.}$$

## Partie III — Exemple d’interpolation et phénomène de Runge

Les nœuds sont $x_{k,n}=-1+2k/n$. On note $w_n=\prod_{k=0}^n(X-x_{k,n})$ et, pour $\rho>0$, $P_n=P_{f_\rho,n}$, où $f_\rho(x)=1/(x^2+\rho^2)$.

### Q7
#### Solution

**a)** Le dénominateur $x^2+\rho^2$ ne s’annule pas sur $\mathbb R$. Le quotient est donc **de classe $C^\infty$ sur $\mathbb R$**.

**b)** En dérivant $n$ fois l’identité de parité $f_\rho(-x)=f_\rho(x)$, on trouve $f_\rho^{(n)}(-x)=(-1)^n f_\rho^{(n)}(x)$. Les valeurs absolues sont donc égales.

**c)** Pour $|x|<\rho$, la série géométrique de raison $-x^2/\rho^2$ converge. Après multiplication par $1/\rho^2$, elle donne
$$\boxed{f_\rho(x)=\sum_{k=0}^{+\infty}\frac{(-1)^k}{\rho^{2k+2}}x^{2k}.}$$

### Q8
#### Solution

**a)** En réduisant au même dénominateur, le numérateur est $\rho(p+q)+(p-q)x$. L’identification à $\rho^2$ donne **$p=q=\rho/2$.**

**b)** La fonction $v$ est paire. Par dérivation comme en Q7b, **$|v^{(n)}(x)|=|v^{(n)}(-x)|$.**

**c)** Sur $]-\rho,\rho[$, on a $v(x)=\sum_{k\ge0}x^{2k}/\rho^{2k}$. En dérivant terme à terme cette série et celle de Q7c, pour $0\le x<\rho$, on obtient
$$
\begin{aligned}
|f_\rho^{(n)}(x)|
&\le \frac1{\rho^2}\sum_{2k\ge n}\frac{(2k)!}{(2k-n)!}\frac{x^{2k-n}}{\rho^{2k}}\\
&=\frac1{\rho^2}v^{(n)}(x).
\end{aligned}
$$
Les symétries de Q7b et Q8b donnent sur l’intervalle entier
$$\boxed{|f_\rho^{(n)}(x)|\le \rho^{-2}|v^{(n)}(x)|.}$$

**d)** La décomposition du a) donne
$$
v^{(n)}(x)=\frac{\rho n!}{2}\left(\frac1{(\rho-x)^{n+1}}+\frac{(-1)^n}{(\rho+x)^{n+1}}\right).
$$
Pour $\rho>1$ et $|x|\le1$, les deux quantités $\rho\pm x$ sont au moins égales à $\rho-1>0$. D’après c),
$$\boxed{|f_\rho^{(n)}(x)|\le\frac{n!}{\rho(\rho-1)^{n+1}}.}$$

### Q9
#### Solution

**a)** Posons $d=2/n$. Si $x_{k,n}<x<x_{k+1,n}$, pour $j\le k$ la distance de $x$ à $x_{j,n}$ est majorée par $(k+1-j)d$ ; pour $j\ge k+1$, elle est majorée par $(j-k)d$. En multipliant,
$$
|w_n(x)|\le d^{n+1}(k+1)!(n-k)!.
$$
Comme $n-k\ge1$, on a $\prod_{j=1}^k(n-k+j)\ge\prod_{j=1}^k(1+j)$. Cela donne $(k+1)!(n-k)!\le n!$ et donc **$|w_n(x)|\le(2/n)^{n+1}n!$.**

**b)** Par Stirling,
$$
\frac{(2/n)^{n+1}n!}{(2/e)^{n+1}}\sim e\sqrt{\frac{2\pi}{n}}.
$$
Ce rapport tend vers zéro, donc est au plus égal à $1$ à partir d’un rang indépendant de $x$. Aux nœuds $w_n$ est nul. Ainsi **$|w_n(x)|\le(2/e)^{n+1}$ pour tout $x\in[-1,1]$ et tout $n$ assez grand.**

**c)** Dans Q6d, appliquons Q8d à l’ordre $n+1$, puis Q9b. Pour $\rho>1$ et $n$ assez grand,
$$
\sup_{x\in[-1,1]}|f_\rho(x)-P_n(x)|
\le \frac1{\rho(\rho-1)}\left(\frac{2}{e(\rho-1)}\right)^{n+1}.
$$
Sous la condition **$\rho>1+2/e$**, la base de la puissance est inférieure à $1$. La convergence demandée est même uniforme.

### Q10
#### Solution

**a)** Par parité puis intégration par parties,
$$
\begin{aligned}
H(\rho)&=\tfrac12\int_0^1\ln(t^2+\rho^2)\,dt\\
&=\tfrac12\ln(1+\rho^2)-\int_0^1\frac{t^2}{t^2+\rho^2}\,dt.
\end{aligned}
$$
En écrivant $t^2/(t^2+\rho^2)=1-\rho^2/(t^2+\rho^2)$, on trouve
$$\boxed{H(\rho)=\tfrac12\ln(1+\rho^2)-1+\rho\arctan(1/\rho).}$$
L’arctangente étant bornée, la limite en zéro est $-1$. On pose **$H(0)=-1$.**

**b)** Pour $\rho>0$, la dérivation donne $H'(\rho)=\arctan(1/\rho)>0$. D’autre part, l’intégrale initiale donne $H(\rho)\ge\ln\rho$. Avec la continuité en zéro, cela établit une **bijection strictement croissante de $[0,+\infty[$ sur $[-1,+\infty[$**.

**c)** Comme $\ln2-1>-1$, cette valeur a un unique antécédent $\rho_0>0$. De plus $H(1)>0$, par l’intégrale de $\ln(1+t^2)$, alors que $\ln2-1<0$. Par croissance, **$0<\rho_0<1$.**

**d)** Chaque facteur $i\rho-x_{k,n}$ est non nul puisque sa partie imaginaire vaut $\rho>0$. Posons $g(t)=\tfrac12\ln(t^2+\rho^2)$. Alors
$$
\frac1n\ln|w_n(i\rho)|=\frac1n\sum_{k=0}^n g(x_{k,n}).
$$
À $g(1)/n$ près, le membre de droite est la moitié d’une somme de Riemann de pas $2/n$. La continuité de $g$ donne
$$\boxed{\lim_{n\to\infty}\frac1n\ln|w_n(i\rho)|=\tfrac12\int_{-1}^1g(t)\,dt=H(\rho).}$$

### Q11
#### Solution

**a)** C’est une **dichotomie** appliquée à la fonction strictement croissante $G(x)=H(x)-(\ln2-1)$. On a $G(1)>0$. Le prolongement vérifie $G(0)=-\ln2$ et, comme $G'(x)<\pi/2$ pour $x>0$, on a $G(1/4)\le-\ln2+\pi/8<0$. Les tests conservent un encadrement du zéro. Le réel approché vérifie
$$\boxed{\tfrac12\ln\!\left(\frac{1+s_0^2}{4}\right)+s_0\arctan(1/s_0)=0.}$$

**b)** Cette équation équivaut à $H(s_0)=\ln2-1$. Par l’unicité de Q10c, **$s_0=\rho_0$** ; seul l’affichage est approché.

### Q12
#### Solution

**a)** Pour chaque $k$, $P_n(x_{k,n})=1/(x_{k,n}^2+\rho^2)$, donc $S_n(x_{k,n})=0$. Les racines étant distinctes, **$w_n$ divise $S_n$.**

**b)** Comme $-x_{k,n}=x_{n-k,n}$ et que $f_\rho$ est paire, $P_n(-X)$ interpole les mêmes valeurs que $P_n$ aux mêmes nœuds. Par unicité, **$P_n$ est pair.**

**c)** Pour $y_n=1-1/n$, on a $y_n-x_{k,n}=(2(n-k)-1)/n$. En valeur absolue le produit des numérateurs est celui des entiers impairs de $1$ à $2n-1$, avec un facteur supplémentaire égal à $1$. D’où
$$\boxed{|w_n(y_n)|=\frac{(2n)!}{2^n n!\,n^{n+1}}.}$$
La formule de Stirling appliquée à $(2n)!$ et à $n!$ donne
$$\boxed{|w_n(y_n)|\sim\frac{\sqrt2}{n}\left(\frac2e\right)^n.}$$
Ainsi $\tau=\sqrt2$ et $\sigma=2/e$.

**d)** Posons $D_\rho=\ln2-1-H(\rho)$. **Sous l’admission imprimée**, l’exponentiation donne $|w_n(i\rho)|\sim e^{nH(\rho)}$. L’équivalent demandé sous cette hypothèse est donc
$$
\left|\frac{w_n(y_n)}{w_n(i\rho)}\right|\sim\frac{\sqrt2}{n}e^{nD_\rho}.
$$

**Rectification pour le produit défini dans le sujet.** L’admission omet une constante. Avec $g$ de Q10d et $d=2/n$, l’interpolation affine de $g$ sur chaque maille a une erreur intégrée $O(d^3)$ par Q6d, car $g''$ est bornée. En sommant les intégrales des interpolants affines, puis en divisant par $d$, on obtient
$$
nH(\rho)=\sum_{k=0}^n g(x_{k,n})-\frac{g(-1)+g(1)}2+O(1/n).
$$
La différence $\ln|w_n(i\rho)|-nH(\rho)$ tend donc à $\tfrac12\ln(1+\rho^2)$, non à zéro. **L’équivalent effectif** est
$$\boxed{\left|\frac{w_n(y_n)}{w_n(i\rho)}\right|\sim\frac{\sqrt2}{n\sqrt{1+\rho^2}}e^{nD_\rho}.}$$

### Q13
#### Solution

**a)** Désormais $n=2m+1$ est impair. En groupant les nœuds opposés,
$$
w_n(X)=\prod_{k=0}^{m}(X^2-x_{k,n}^2).
$$
En $i\rho$, chaque facteur est réel strictement négatif : **$w_n(i\rho)\in\mathbb R^*$.** Comme $P_n$ est pair et de degré au plus $n$, son degré est au plus $n-1$. Ainsi $\deg S_n\le n+1$. Par Q12a, $S_n$ est un multiple constant de $w_n$. L’évaluation $S_n(i\rho)=1$ détermine la constante :
$$\boxed{S_n(X)=\frac{w_n(X)}{w_n(i\rho)}.}$$

**b)** Par définition, $f_\rho(x)-P_n(x)=f_\rho(x)S_n(x)$. Puisque $f_\rho(x)>0$, on a en particulier sur $[-1,1]$
$$\boxed{|f_\rho(x)-P_n(x)|=f_\rho(x)\left|\frac{w_n(x)}{w_n(i\rho)}\right|.}$$

### Q14
#### Solution

**a)** Pour $0<\rho<\rho_0$, la croissance de $H$ donne $D_\rho>0$. Par Q12c et Q10d,
$$
\lim_{n\to\infty}\frac1n\ln\left|\frac{w_n(y_n)}{w_n(i\rho)}\right|=D_\rho.
$$
Le quotient des modules tend donc vers $+\infty$. Comme $f_\rho(y_n)\to1/(1+\rho^2)>0$, Q13b donne
$$\boxed{\lim_{\substack{n\to\infty\\n\ \mathrm{impair}}}|f_\rho(y_n)-P_n(y_n)|=+\infty.}$$

**b)** Le supremum de l’erreur sur $[-1,1]$ est au moins sa valeur en $y_n$. Ainsi
$$\boxed{\lim_{\substack{n\to\infty\\n\ \mathrm{impair}}}\sup_{x\in[-1,1]}|f_\rho(x)-P_n(x)|=+\infty.}$$

## Bilan

Les polynômes de Bernstein approchent en chaque point toute fonction continue de $[0,1]$. L’interpolation de Lagrange, bien qu’exacte aux nœuds, ne donne pas la même garantie entre ceux-ci. Pour les nœuds équidistants et la fonction $f_\rho$, on a obtenu une condition suffisante de convergence uniforme, $\rho>1+2/e$, et un domaine $0<\rho<\rho_0$ où l’erreur uniforme explose le long des degrés impairs.
