# X P prime — Première composition de mathématiques 1994 · Corrigé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | GPT-6.2 Sol | ultra · standard | non renseignée | — |

## Présentation du sujet

Cette épreuve de quatre heures comporte quatorze questions. Elle cherche, pour $N=1$ puis $N=3$, à majorer la norme uniforme d'une dérivée première en fonction de celles de la fonction et de sa dérivée d'ordre $N+1$. La partie I utilise la formule de Taylor. Les parties II et III étudient les matrices que la partie IV applique au raccord de polynômes, puis à une identité intégrale.

On note $\|\varphi\|$ la norme uniforme sur $\mathbb R$.

## Partie I

### Q1

#### Solution

Soient $\varphi\in F_1$, $x\in\mathbb R$ et $h>0$. La formule de Taylor avec reste intégral donne, pour les deux signes,

$$\varphi(x\pm h)=\varphi(x)\pm h\varphi'(x)+R_\pm(x)$$

avec

$$R_\pm(x)=\int_0^h(h-t)\varphi''(x\pm t)\,dt$$

et donc

$$|R_\pm(x)|\leq \frac{h^2}{2}\|\varphi''\|$$

On soustrait les deux développements, on divise par $2h$ et on prend la borne supérieure en $x$. Il vient

$$\boxed{\|\varphi'\|\leq \frac{1}{h}\|\varphi\|+\frac h2\|\varphi''\|}$$

Le choix $h=1$ donne les constantes $1$ et $1/2$.

## Partie II

### Q2

#### Solution

La multiplication par $X(x)^{-1}$ à gauche multiplie la ligne $i$ par $x^{-i}$. La multiplication par $X(x)$ à droite multiplie la colonne $j$ par $x^j$.

Le coefficient $(i,j)$ de $xX(x)^{-1}AX(x)$ est ainsi $x^{j-i+1}a_{i,j}$, d'où

$$\boxed{T(x)=xX(x)^{-1}AX(x)}$$

Par multiplicativité du déterminant,

$$\boxed{\det T(x)=x^N\det A}$$

### Q3

#### Solution

Le produit des racines, comptées avec leurs multiplicités, est le déterminant de la matrice. Par Q2,

$$\det\bigl(T(x)^{-1}T(y)\bigr)=\frac{\det T(y)}{\det T(x)}$$

$$\boxed{\det\bigl(T(x)^{-1}T(y)\bigr)=\left(\frac{y}{x}\right)^N}$$

### Q4

#### Solution

Comme $X(-x)=J_NX(x)$, la formule de Q2 appliquée aux deux signes donne

$$T(-x)^{-1}T(x)=-X(x)^{-1}J_N^{-1}A^{-1}J_NAX(x)$$

Cette matrice est semblable à $-J_N^{-1}A^{-1}J_NA$. On en déduit pour tout $\lambda\in\mathbb C$

$$\boxed{\det\bigl(\lambda I_N-T(-x)^{-1}T(x)\bigr)=\det\bigl(\lambda I_N+J_N^{-1}A^{-1}J_NA\bigr)}$$

## Partie III

### Q5

#### Solution

Les deux matrices sont

$$A_2=\begin{pmatrix}1&1\\1&2\end{pmatrix}$$

$$A_3=\begin{pmatrix}1&1&1\\1&2&3\\0&2&6\end{pmatrix}$$

Pour $A_2$, on soustrait la première colonne à la seconde et on obtient

$$\boxed{\det A_2=1}$$

Pour $A_3$, on soustrait la première colonne aux deux autres et on développe suivant la première ligne.

$$\det A_3=1\cdot 6-2\cdot 2$$

$$\boxed{\det A_3=2}$$

### Q6

#### Solution

Soit $V$ l'espace des polynômes complexes de degré au plus $N$ qui s'annulent en $0$. Dans la base des monômes de $V$ et la base canonique à l'arrivée, $A_N$ représente l'application

$$L\colon p\longmapsto \bigl(p(1),p'(1),\ldots,p^{(N-1)}(1)\bigr)$$

Posons $q_j(u)=u(u-1)^{j-1}$ pour $1\leq j\leq N$. La matrice de changement de base a pour colonnes les coordonnées des $q_j$ dans la base des monômes. Elle est triangulaire supérieure à diagonale unité puisque $q_j$ est unitaire de degré $j$.

La matrice de $L$ dans la base $(q_1,\ldots,q_N)$ a donc le même déterminant que $A_N$.

Dans cette nouvelle base, on utilise l'identité

$$q_j(u)=(u-1)^{j-1}+(u-1)^j$$

Dans la colonne $j$, les dérivées en 1 d'ordre strictement inférieur à $j-1$ sont donc nulles. La dérivée d'ordre $j-1$ vaut $(j-1)!$. La matrice est triangulaire inférieure et

$$\boxed{\det A_N=\prod_{j=1}^{N-1}j!}$$

Ce déterminant est non nul, donc **$A_N$ est inversible**.

### Q7

#### Solution

Notons $M_N=T_N(-1)^{-1}T_N(1)$. On a $T_2(1)=A_2$ et

$$T_2(-1)=\begin{pmatrix}-1&1\\1&-2\end{pmatrix}$$

En inversant cette matrice et en multipliant par $A_2$, on obtient

$$M_2=\begin{pmatrix}-3&-4\\-2&-3\end{pmatrix}$$

Le calcul du déterminant de $\lambda I_2-M_2$ donne

$$\boxed{P_2(\lambda)=\lambda^2+6\lambda+1}$$

### Q8

#### Solution

Par Q4 appliquée à $A_N$, le polynôme caractéristique de $T_N(-x)^{-1}T_N(x)$ est indépendant de $x\neq 0$. En changeant le signe de $x$, on passe à l'inverse. Ainsi $M_N$ et $M_N^{-1}$ ont le même polynôme caractéristique.

Par Q3, $\det M_N=(-1)^N$, donc $\det(-M_N)=1$. Soit $\lambda\neq 0$. En factorisant $\lambda$ puis $-M_N$ dans les déterminants, on trouve

$$\lambda^NP_N(1/\lambda)=\det(I_N-\lambda M_N)$$

$$\det(I_N-\lambda M_N)=\det(-M_N)\det(\lambda I_N-M_N^{-1})$$

Il en résulte

$$\boxed{P_N(\lambda)=\lambda^N P_N(1/\lambda)}$$

Pour $N$ impair, l'évaluation en $\lambda=-1$ donne $P_N(-1)=-P_N(-1)$. Ainsi **$-1$ est racine de $P_N$**.

### Q9

#### Solution

**a)** Les coefficients de $T_3(-1)$ donnent

$$T_3(-1)=\begin{pmatrix}-1&1&-1\\1&-2&3\\0&2&-6\end{pmatrix}$$

On vérifie par multiplication que son inverse est

$$\boxed{T_3(-1)^{-1}=-\frac12\begin{pmatrix}6&4&1\\6&6&2\\2&2&1\end{pmatrix}}$$

En multipliant cet inverse par $A_3$, on trouve les trois coefficients diagonaux de $M_3$. Ils valent $-5$, $-11$ et $-7$. D'où

$$\boxed{\operatorname{tr}M_3=-23}$$

**b)** Le polynôme est unitaire et le coefficient de $\lambda^2$ est $-\operatorname{tr}M_3$. La réciprocité de Q8 identifie les coefficients symétriques. Ainsi

$$\boxed{P_3(\lambda)=\lambda^3+23\lambda^2+23\lambda+1}$$

La division par $\lambda+1$ donne

$$P_3(\lambda)=(\lambda+1)(\lambda^2+22\lambda+1)$$

Les trois racines distinctes sont **$-1$, $-11+2\sqrt{30}$ et $-11-2\sqrt{30}$**.

Comme $10<2\sqrt{30}<11$, la racine dans $]-1,0[$ est $\alpha=-11+2\sqrt{30}$. L'autre racine du facteur quadratique est $\alpha^{-1}$, car le produit des deux racines vaut $1$.

## Partie IV

### Q10

#### Solution

Pour $f\in E_N$, notons $p_k$ le polynôme du morceau d'indice $k$.

$$p_k(u)=\sum_{j=1}^N c_{j,k}u^j$$

Pour $k\geq 1$, on a $f(k+u)=p_k(u)$ sur $[-1/2,1/2]$. Pour $k=0$, la même égalité vaut sur $[0,1/2]$.

Dans le cas $N=1$, on prolonge la notation de la partie III par $T_1(u)=\begin{pmatrix}u\end{pmatrix}$.

Pour $u\neq 0$, la composante $i$ du vecteur $T_N(u)v_k$ est donnée par

$$\bigl(T_N(u)v_k\bigr)_i=p_k^{(i-1)}(u)$$

Au point $k+1/2$, les expressions issues des deux morceaux utilisent respectivement $u=1/2$ et $u=-1/2$.

Comme $f$ est de classe $C^{N-1}$, les valeurs et les dérivées coïncident jusqu'à cet ordre. Donc pour tout $k\geq 0$

$$\boxed{T_N(1/2)v_k=T_N(-1/2)v_{k+1}}$$

### Q11

#### Solution

Posons

$$B_N=T_N(-1/2)^{-1}T_N(1/2)$$

Les matrices sont inversibles par Q2 et Q6 pour $N\geq 2$ et par leur définition pour $N=1$. La relation de raccord entraîne

$$v_k=B_N^k v_0$$

Réciproquement, pour tout $v\in\mathbb C^N$, on définit les polynômes des morceaux avec les vecteurs de coefficients $B_N^k v$. La relation de Q10 est satisfaite. Elle assure le raccord des polynômes et de leurs dérivées jusqu'à l'ordre $N-1$, si bien que la fonction recollée appartient à $E_N$.

L'application qui à $v$ associe cette fonction est linéaire. La restriction à $[0,1/2]$ détermine le polynôme initial et donc $v$, ce qui donne l'injectivité. Q10 donne la surjectivité. **On obtient un isomorphisme de $\mathbb C^N$ sur $E_N$.**

### Q12

#### Solution

Pour une fonction de $E_3$, si $v_k\to 0$, la majoration

$$|f(k+u)|\leq \frac{|c_{1,k}|}{2}+\frac{|c_{2,k}|}{4}+\frac{|c_{3,k}|}{8}$$

sur tout morceau donne $f(t)\to 0$ quand $t\to+\infty$.

Réciproquement, fixons trois points distincts $u_1,u_2,u_3$ de $]0,1/2[$. Si $f(t)\to 0$, les trois valeurs $p_k(u_i)=f(k+u_i)$ tendent vers zéro. L'application d'évaluation en ces points sur les cubiques sans terme constant est inversible. En effet, un élément de son noyau s'annulerait en ces trois points et en $0$, donc serait nul. En appliquant l'inverse à ces valeurs, on obtient $v_k\to 0$.

Par Q4, $B_3$ a pour polynôme caractéristique $P_3$. Il admet une base propre associée aux valeurs propres distinctes $\alpha$, $-1$ et $\alpha^{-1}$.

Dans cette base, l'itération multiplie les trois coordonnées par $\alpha^k$, $(-1)^k$ et $\alpha^{-k}$ respectivement. Comme $0<|\alpha|<1$, la convergence vers zéro équivaut à l'annulation des coordonnées associées à $-1$ et $\alpha^{-1}$.

Ainsi **$\dim E_3^0=1$** et l'élément associé à $w\neq 0$ est donné sur les morceaux de Q10 par

$$\boxed{f_0(k+u)=\alpha^k\bigl(w_1u+w_2u^2+w_3u^3\bigr)}$$

### Q13

#### Solution

Le polynôme $p(u)=w_1u+w_2u^2+w_3u^3$ est borné en module par une constante $K$ sur $[-1/2,1/2]$. Ainsi $|f_0|\leq K|\alpha|^k$ sur le morceau $k$, de longueur au plus $1$.

La série géométrique et le prolongement impair donnent $\int_{\mathbb R}|f(x)|\,dx<\infty$. Puisque $\varphi^{(4)}$ est bornée, $I$ converge absolument.

Posons $\psi(t)=\varphi(t)-\varphi(-t)$. Le changement de variable $x=-t$ dans la partie négative de l'intégrale donne

$$I=\int_0^{+\infty}\psi^{(4)}(t)f_0(t)\,dt$$

Sur chaque morceau, une primitive de $\psi^{(4)}f_0$ est

$$H=\psi'''f_0-\psi''f_0'+\psi'f_0''-\psi f_0'''$$

En effet, la dérivée de cette expression se réduit à $\psi^{(4)}f_0$ puisque le polynôme est de degré au plus trois.

Sur $[0,m]$, avec $m$ entier positif, on somme les termes de bord des morceaux. À chaque raccord $t_k=k+1/2$, pour $0\leq k<m$, la contribution est $H(t_k^-)-H(t_k^+)$.

La continuité de $f_0$, $f_0'$ et $f_0''$ donne

$$H(t_k^-)-H(t_k^+)=\psi(t_k)\bigl(f_0'''(t_k^+)-f_0'''(t_k^-)\bigr)$$

La dérivée troisième vaut $6w_3\alpha^k$ sur le morceau $k$, d'où

$$H(t_k^-)-H(t_k^+)=6w_3(\alpha-1)\alpha^k\psi(t_k)$$

Comme $\psi$ est impaire, $\psi(0)$ et $\psi''(0)$ sont nulles. Avec $f_0(0)=0$, seul le produit $\psi'(0)f_0''(0^+)$ subsiste dans $H(0^+)$.

Or $\psi'(0)=2\varphi'(0)$ et $f_0''(0^+)=2w_2$. Le terme de borne basse est donc

$$-H(0^+)=-4w_2\varphi'(0)$$

En $m$, la formule de Q12 donne, pour $0\leq r\leq 3$,

$$f_0^{(r)}(m)=\alpha^m p^{(r)}(0)$$

Comme les dérivées de $\psi$ jusqu'à l'ordre trois sont bornées, $H(m)\to 0$. La série des contributions aux raccords converge absolument par bornitude de $\psi$ et parce que $|\alpha|<1$. À la limite,

$$\boxed{I=\lambda\varphi'(0)+\mu\sum_{k=0}^{\infty}\alpha^k\bigl(\varphi(k+1/2)-\varphi(-k-1/2)\bigr)}$$

Les constantes sont

$$\boxed{\lambda=-4w_2}$$

$$\boxed{\mu=6(\alpha-1)w_3}$$

### Q14

#### Solution

Au raccord $1/2$, la continuité de la dérivée seconde de $f_0$ donne

$$2(1-\alpha)w_2+3(1+\alpha)w_3=0$$

Comme $\alpha\in]-1,0[$, la nullité de l'une des composantes $w_2,w_3$ entraînerait celle de l'autre. La continuité de la dérivée première donnerait alors $w_1=\alpha w_1$, donc $w=0$, ce qui est impossible. Ainsi $\lambda$ et $\mu$ sont non nuls.

Pour tout $a\in\mathbb R$, on applique Q13 à la fonction $t\mapsto\varphi(a+t)$, qui appartient à $F_3$ avec les mêmes normes uniformes des dérivées. Le terme intégral est majoré en module par $\|f\|_{L^1(\mathbb R)}\|\varphi^{(4)}\|$. Chaque différence de valeurs de $\varphi$ est majorée en module par $2\|\varphi\|$. En sommant la série géométrique des modules, on trouve

$$|\lambda|\,|\varphi'(a)|\leq \|f\|_{L^1(\mathbb R)}\|\varphi^{(4)}\|+\frac{2|\mu|}{1-|\alpha|}\|\varphi\|$$

On divise par $|\lambda|$ et on prend la borne supérieure en $a$. On obtient l'inégalité (1).

$$\boxed{\|\varphi'\|\leq C_1\|\varphi\|+C_2\|\varphi^{(4)}\|}$$

Les constantes peuvent être choisies comme suit.

$$\boxed{C_1=\frac{2|\mu|}{|\lambda|(1-|\alpha|)}}$$

$$\boxed{C_2=\frac{\|f\|_{L^1(\mathbb R)}}{|\lambda|}}$$

Elles sont strictement positives, puisque $\lambda\mu\neq 0$ et que $f$ est continue et non nulle.

## Bilan

L'inégalité (1) est établie pour $N=1$ par Taylor et pour $N=3$ par l'identité intégrale de Q13 appliquée aux translatées de $\varphi$. Dans le second cas, la décroissance issue de la valeur propre $\alpha$ garantit la convergence de l'intégrale et de la série de raccords.
