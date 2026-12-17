# HEC Option générale — Mathématiques I 1990 · Corrigé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | GPT-6.2 Astra | max · vitesse non renseignée | non renseignée | — |

## Présentation du sujet

On cherche à interpoler des valeurs prescrites aux points $\theta_p=p\pi/(n+1)$, pour $1\le p\le n$, par une combinaison linéaire de $\sin t,\ldots,\sin(nt)$. La partie I étudie une fonction qui permettra de contrôler les coefficients. La partie II, indépendante de la première, construit et inverse la matrice d’interpolation. La partie III établit l’existence et l’unicité de l’interpolant, puis sa convergence en moyenne quadratique pour la donnée constante égale à $1$.

## Partie I — Étude de la fonction $f$

On a $f(0)=0$ et, pour $0<x\le\pi/2$,
$$f(x)=\frac1x-\frac{\cos x}{\sin x}.$$

### Q1
#### Solution

**I.1.** Les dénominateurs ne s’annulent pas sur $]0,\pi/2]$, où $f$ est donc continue. En zéro, les développements limités du sinus et du cosinus donnent
$$\begin{aligned}
\sin x-x\cos x
&=x-\frac{x^3}{6}-x\left(1-\frac{x^2}{2}\right)+o(x^3)\\
&=\frac{x^3}{3}+o(x^3).
\end{aligned}$$
En divisant par $x\sin x\sim x^2$, on obtient
$$f(x)=\frac{x}{3}+o(x).$$
La limite à droite est $f(0)$. Ainsi **$f$ est continue sur $[0,\pi/2]$.**

### Q2
#### Solution

**I.2.** La dérivée de $\cos x/\sin x$ vaut $-1/\sin^2 x$, par la formule du quotient. Il vient, pour $0<x\le\pi/2$,
$$\boxed{f'(x)=\frac{1}{\sin^2 x}-\frac{1}{x^2}}.$$

### Q3
#### Solution

**I.3.** D’après I.1, le taux d’accroissement $f(x)/x$ tend vers $1/3$ en zéro. Donc $f'(0)=1/3$ à droite. Pour $x>0$,
$$f'(x)=\frac{x^2-\sin^2 x}{x^2\sin^2 x}.$$
Or $\sin^2 x=x^2-x^4/3+o(x^4)$, et le dénominateur est équivalent à $x^4$. Ainsi $f'(x)$ tend vers $1/3$ en zéro. La dérivée étant continue ailleurs, **$f$ est de classe $C^1$ sur $[0,\pi/2]$.**

### Q4
#### Solution

**I.4.** La fonction $x\mapsto x-\sin x$ s’annule en zéro et a pour dérivée $1-\cos x>0$ sur $]0,\pi/2]$. Donc $0<\sin x<x$ sur cet intervalle, puis $f'(x)>0$. Ainsi **$f$ croît strictement de $0$ à $2/\pi$.**

Pour construire la courbe, on dispose des points suivants :

| $x$ | $0$ | $\pi/6$ | $\pi/4$ | $\pi/3$ | $\pi/2$ |
|---|---:|---:|---:|---:|---:|
| $f(x)$ | $0$ | $6/\pi-\sqrt{3}$ | $4/\pi-1$ | $3/\pi-1/\sqrt{3}$ | $2/\pi$ |

La courbe part de l’origine suivant la tangente $y=x/3$. Elle passe par les points indiqués en restant croissante et arrive en $(\pi/2,2/\pi)$ avec pour tangente
$$y=\frac{2}{\pi}+\left(1-\frac{4}{\pi^2}\right)\left(x-\frac{\pi}{2}\right).$$

## Partie II — Étude des matrices $A_n$ et $M_n$

On note $\|X\|^2=X^{\mathsf T}X$. La matrice $A_n$ a des $1$ immédiatement au-dessus et au-dessous de la diagonale, et des $0$ ailleurs.

### Q5
#### Solution

**II.1.** En posant $x_0=x_{n+1}=0$, le produit est entièrement décrit par
$$\boxed{(A_nX)_i=x_{i-1}+x_{i+1}\qquad(1\le i\le n)}.$$
Ses première et dernière composantes valent donc $x_2$ et $x_{n-1}$. En regroupant les termes de même produit,
$$\begin{aligned}
q_n(X)&=\sum_{i=1}^n x_i(x_{i-1}+x_{i+1})\\
&=2\sum_{i=1}^{n-1}x_i x_{i+1}.
\end{aligned}$$

### Q6
#### Solution

**II.2(a).** Comme $q_2(X)=2x_1x_2$, on a $\|X\|^2\pm q_2(X)=(x_1\pm x_2)^2\ge0$. D’où
$$\boxed{-\|X\|^2\le q_2(X)\le\|X\|^2}.$$

### Q7
#### Solution

**II.2(b).** La matrice
$$A_2=\begin{pmatrix}0&1\\1&0\end{pmatrix}$$
échange les deux composantes. Elle fixe $v_+=\begin{pmatrix}1\\1\end{pmatrix}$ et envoie $v_-=\begin{pmatrix}1\\-1\end{pmatrix}$ sur $-v_-$. Ces vecteurs étant indépendants, **les valeurs propres sont $1$ et $-1$, et $(v_+,v_-)$ est une base propre.**

### Q8
#### Solution

**II.2(c).** L’égalité avec la borne supérieure de II.2(a) équivaut à $x_1=x_2$, et celle avec la borne inférieure à $x_1=-x_2$. Ainsi
$$\boxed{|q_2(X)|=\|X\|^2\ \Longleftrightarrow\ X\in\mathbb R v_+\cup\mathbb R v_-}.$$
Le vecteur nul est inclus.

### Q9
#### Solution

**II.3(a).** Les carrés $(x_i\pm x_{i+1})^2$ étant positifs ou nuls,
$$-(x_i^2+x_{i+1}^2)\le 2x_ix_{i+1}\le x_i^2+x_{i+1}^2.$$
En sommant de $1$ à $n-1$ et en utilisant II.1, on obtient
$$\boxed{-\sum_{i=1}^{n-1}(x_i^2+x_{i+1}^2)\le q_n(X)\le\sum_{i=1}^{n-1}(x_i^2+x_{i+1}^2)}.$$

### Q10
#### Solution

**II.3(b).** La somme majorante vaut $2\|X\|^2-x_1^2-x_n^2$, d’où
$$\boxed{-2\|X\|^2\le q_n(X)\le2\|X\|^2}.$$
Pour $\varepsilon\in\{-1,1\}$, on a plus précisément
$$2\|X\|^2-\varepsilon q_n(X)
=x_1^2+x_n^2+\sum_{i=1}^{n-1}(x_i-\varepsilon x_{i+1})^2.$$
Si l’un des deux écarts est nul, alors $x_1=0$ et $x_{i+1}=\varepsilon x_i$ pour tout $i<n$. Il en résulte $X=0$. La réciproque est immédiate :
$$\boxed{|q_n(X)|=2\|X\|^2\ \Longleftrightarrow\ X=0}.$$

### Q11
#### Solution

**II.3(c).** La matrice $A_n$ est réelle symétrique. Pour une valeur propre $\lambda$ et un vecteur propre réel associé $X$,
$$\boxed{q_n(X)=X^{\mathsf T}(\lambda X)=\lambda\|X\|^2}.$$
Comme $X\ne0$, l’encadrement de II.3(b) est strict. En divisant par $\|X\|^2$, on obtient $\boxed{-2<\lambda<2}$.

### Q12
#### Solution

**II.4(a).** Écrivons $\lambda=2\cos t$ avec $0<t<\pi$. Par les formules d’addition, les suites de termes généraux $\cos(kt)$ et $\sin(kt)$ vérifient la récurrence $u_{k+2}=\lambda u_{k+1}-u_k$. Comme $\sin t\ne0$, on peut ajuster une combinaison linéaire de ces suites aux deux valeurs initiales $u_0,u_1$. La récurrence déterminant tous les termes suivants, on obtient
$$\boxed{u_k=u_0\cos(kt)+\frac{u_1-u_0\cos t}{\sin t}\sin(kt)}.$$

### Q13
#### Solution

**II.4(b).** La condition $u_0=0$ laisse les suites $u_k=C\sin(kt)$. La seconde condition devient $C\sin((n+1)t)=0$.

- Si $t$ n’est pas de la forme $p\pi/(n+1)$, pour $1\le p\le n$, alors **$F_\lambda(n)=\{0\}$.**
- Si $t=p\pi/(n+1)$ pour l’un de ces entiers, alors **$F_\lambda(n)$ est la droite des suites $(C\sin(kt))_{k\ge0}$, avec $C\in\mathbb R$.**

Ce sont tous les cas puisque $0<t<\pi$.

### Q14
#### Solution

**II.4(c).** Soit $X\ne0$. Pour la suite de l’énoncé, les conditions $u_0=u_{n+1}=0$ sont imposées et la récurrence est assurée par construction à partir du rang $n$. Les relations restant à vérifier s’écrivent
$$u_{i-1}+u_{i+1}=\lambda u_i\qquad(1\le i\le n).$$
D’après II.1, ce sont exactement les $n$ lignes de $A_nX=\lambda X$. Ainsi **la suite appartient à $F_\lambda(n)$ si et seulement si $X$ est vecteur propre de $A_n$ pour $\lambda$.** Dans ce cas, $\lambda$ est nécessairement dans $]-2,2[$ par II.3(c) : hors de cet intervalle, aucune suite ayant $X\ne0$ ne satisfait ces conditions.

### Q15
#### Solution

**II.4(d).** Posons $\theta_p=p\pi/(n+1)$ pour $1\le p\le n$. D’après II.4(b,c), les seules valeurs propres possibles sont
$$\boxed{\lambda_p=2\cos\theta_p\qquad(1\le p\le n)}.$$
Chacune convient : la suite $u_k=\sin(k\theta_p)$ vérifie les deux conditions de bord et donne le vecteur propre
$$X_p=\begin{pmatrix}\sin\theta_p\\\sin(2\theta_p)\\\vdots\\\sin(n\theta_p)\end{pmatrix},$$
non nul car $\sin\theta_p>0$. Les $\lambda_p$ sont distinctes par stricte décroissance du cosinus sur $]0,\pi[$. Les $n$ vecteurs $X_p$ forment donc une base propre. Avec $M_n$ la matrice de ces colonnes,
$$\boxed{A_n=M_n\operatorname{diag}(\lambda_1,\ldots,\lambda_n)M_n^{-1}}.$$

### Q16
#### Solution

**II.5(a).** Si $A_nX=\lambda X$ et $A_nY=\mu Y$, la symétrie de $A_n$ donne
$$\begin{aligned}
\lambda X^{\mathsf T}Y&=(A_nX)^{\mathsf T}Y\\
&=X^{\mathsf T}A_nY\\
&=\mu X^{\mathsf T}Y.
\end{aligned}$$
Ainsi $X^{\mathsf T}Y=0$ si $\lambda\ne\mu$. En particulier,
$$\boxed{\sum_{k=1}^n\sin(k\theta_p)\sin(k\theta_q)=0\qquad(p\ne q)}.$$

### Q17
#### Solution

**II.5(b).** Pour $z=e^{2\mathrm{i}\theta_p}$, on a $z^{n+1}=1$ et $z\ne1$. La somme géométrique $\sum_{k=0}^n z^k$ est donc nulle. En prenant la partie réelle et en retirant le terme d’indice zéro, on trouve
$$\boxed{\sum_{k=1}^n\cos(2k\theta_p)=-1}.$$
Par conséquent,
$$\begin{aligned}
X_p^{\mathsf T}X_p&=\frac12\sum_{k=1}^n(1-\cos(2k\theta_p))\\
&=\frac{n+1}{2}.
\end{aligned}$$

### Q18
#### Solution

**II.5(c).** L’entrée $(p,q)$ de $M_n^{\mathsf T}M_n$ est $X_p^{\mathsf T}X_q$. Par II.5(a,b), ce produit vaut $(n+1)I_n/2$. Or $M_n$ est symétrique puisque son entrée $(k,\ell)$ est $\sin(k\ell\pi/(n+1))$. Ainsi
$$\boxed{M_n^2=\frac{n+1}{2}I_n}.$$
Le scalaire est non nul, donc $M_n$ est inversible, avec
$$\boxed{M_n^{-1}=\frac{2}{n+1}M_n}.$$

## Partie III — Interpolation et convergence pour la constante $1$

### Q19
#### Solution

**III.1(a).** Notons $I_{k\ell}$ l’intégrale de $\sin(kt)\sin(\ell t)$ sur $[0,\pi]$. L’intégrale de $\cos(mt)$ sur ce segment est nulle pour tout entier $m\ne0$, et vaut $\pi$ pour $m=0$. La formule du produit de deux sinus donne donc
$$I_{k\ell}=\begin{cases}
\pi/2 & \text{si }k=\ell\ge1,\\
0 & \text{sinon}.
\end{cases}$$
En particulier, si l’un des indices est nul, l’intégrande est nul.

### Q20
#### Solution

**III.1(b).** En développant le carré de $g(t)=\sum_{k=1}^n a_k\sin(kt)$ et en intégrant la somme finie, il ne reste, d’après III.1(a), que les termes diagonaux :
$$\boxed{\int_0^\pi g(t)^2\,dt=\frac{\pi}{2}\sum_{k=1}^n a_k^2}.$$

### Q21
#### Solution

**III.1(c).** La composante d’indice $p$ de $M_nA$ est $\sum_{k=1}^n a_k\sin(k\theta_p)$, soit $g(\theta_p)$. Ainsi $M_nA$ est la colonne des $n$ valeurs de $g$. En multipliant cette colonne par $M_n^{-1}$, on obtient
$$\boxed{a_k=\frac{2}{n+1}\sum_{p=1}^n g(\theta_p)\sin(k\theta_p)\qquad(1\le k\le n)}.$$

### Q22
#### Solution

**III.1(d).** Les conditions $g(\theta_p)=b_p$ pour $1\le p\le n$ équivalent au système $M_nA=B$. Par II.5(c), il admet la solution unique
$$\boxed{A=\frac{2}{n+1}M_n B}.$$
Il existe donc une unique fonction de la forme prescrite interpolant les données.

### Q23
#### Solution

**III.2(a).** Pour la donnée constante $1$, posons $d=k\pi/(2(n+1))$, avec $1\le k\le n$. La formule de III.1(c) fait intervenir la somme des $\sin(2pd)$. La formule produit-somme donne le télescopage
$$\begin{aligned}
2\sin d\sum_{p=1}^n\sin(2pd)
&=\sum_{p=1}^n\big[\cos((2p-1)d)-\cos((2p+1)d)\big]\\
&=\cos d-\cos((2n+1)d)\\
&=(1-(-1)^k)\cos d,
\end{aligned}$$
car $(2n+1)d=k\pi-d$. Comme $\sin d\ne0$, on en déduit
$$a_k(n)=\begin{cases}
0 & \text{si }k\text{ est pair},\\
\displaystyle\frac{2}{n+1}\cot\!\left(\frac{k\pi}{2(n+1)}\right) & \text{si }k\text{ est impair}.
\end{cases}$$

### Q24
#### Solution

**III.2(b).** Pour $k$ impair, en gardant le même $d$, on a
$$\frac{4}{k\pi}-a_k(n)=\frac{2}{n+1}f(d).$$
Or $0<d<\pi/2$, et I.4 donne $0\le f(d)\le 2/\pi$. Ainsi
$$\boxed{0\le\frac{4}{k\pi}-a_k(n)\le\frac{4}{(n+1)\pi}}.$$

### Q25
#### Solution

**III.2(c).** Fixons $k\ge1$ et prenons $n\ge k$. Si $k$ est pair, le coefficient est toujours nul. Si $k$ est impair, la borne supérieure de III.2(b) tend vers zéro. Ainsi
$$\alpha_k=\lim_{n\to\infty}a_k(n)=\begin{cases}
0 & \text{si }k\text{ est pair},\\
4/(k\pi) & \text{si }k\text{ est impair}.
\end{cases}$$
L’indice $0$ ne figure pas dans la définition des coefficients.

### Q26
#### Solution

**III.3(a).** Les coefficients de $g_n-h_n$ sont $a_k(n)-\alpha_k$. Ils sont nuls pour $k$ pair et de valeur absolue au plus $4/((n+1)\pi)$ pour $k$ impair. Par III.1(b),
$$\begin{aligned}
\int_0^\pi[g_n(t)-h_n(t)]^2\,dt
&=\frac{\pi}{2}\sum_{k=1}^n(a_k(n)-\alpha_k)^2\\
&\le\frac{8n}{\pi(n+1)^2}.
\end{aligned}$$
L’intégrale, positive ou nulle, **tend donc vers zéro.**

### Q27
#### Solution

**III.3(b).** Pour $k\ge1$,
$$\int_0^\pi\sin(kt)\,dt=\frac{1-(-1)^k}{k}=\frac{\pi}{2}\alpha_k.$$
En développant le carré et en appliquant III.1(b) à $h_n$, on trouve
$$\begin{aligned}
\int_0^\pi[1-h_n(t)]^2\,dt
&=\pi-2\sum_{k=1}^n\alpha_k\int_0^\pi\sin(kt)\,dt
   +\frac{\pi}{2}\sum_{k=1}^n\alpha_k^2\\
&=\pi-\frac{\pi}{2}\sum_{k=1}^n\alpha_k^2\\
&=\pi-\frac{8}{\pi}\sum_{j=0}^{\lfloor(n-1)/2\rfloor}\frac{1}{(2j+1)^2}.
\end{aligned}$$
La somme partielle tend vers $\pi^2/8$ d’après l’identité admise. **La limite de l’intégrale est donc nulle.**

### Q28
#### Solution

**III.3(c).** Écrivons $1-g_n=(1-h_n)+(h_n-g_n)$. Par l’inégalité $(u+v)^2\le2u^2+2v^2$,
$$0\le J_n\le 2\int_0^\pi(1-h_n(t))^2\,dt+2\int_0^\pi(h_n(t)-g_n(t))^2\,dt.$$
Les deux intégrales tendent vers zéro par III.3(a,b). Ainsi
$$\boxed{\lim_{n\to\infty}J_n=0}.$$

## Bilan

La matrice des valeurs des sinus aux nœuds d’interpolation est symétrique et son carré vaut $(n+1)I_n/2$. Son inverse donne donc explicitement les coefficients de l’interpolant. Pour la donnée constante, le contrôle uniforme de l’écart des coefficients et l’orthogonalité intégrale des sinus établissent la convergence en moyenne quadratique. Il n’y a pas convergence uniforme vers $1$ sur $[0,\pi]$, puisque chaque $g_n$ s’annule aux extrémités.
