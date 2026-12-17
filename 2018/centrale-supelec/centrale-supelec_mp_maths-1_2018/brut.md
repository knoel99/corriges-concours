# Centrale-Supélec MP — Maths 1 2018 · Corrigé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | mistral-large-4 | high · vitesse non renseignée | non renseignée | — |

## Présentation du sujet

Épreuve de Mathématiques 1 du concours Centrale-Supélec, filière MP, session 2018 (durée 4 h, calculatrices autorisées). Intitulé « Aplatissement aléatoire d'un ensemble de points en grande dimension », le sujet propose la démonstration probabiliste du théorème de Johnson-Lindenstrauss (1984) : étant donnés $N$ points distincts $v_1,\dots,v_N$ dans $\mathbb{R}^d$, une application linéaire aléatoire de $\mathbb{R}^d$ dans $\mathbb{R}^k$, avec $k$ de l'ordre de $\ln(N)/\epsilon^2$, conserve toutes les distances mutuelles à un facteur $(1\pm\epsilon)$ près.

Le problème comporte trois parties et 47 questions :

- **Partie I — Préliminaires (Q1–Q13)** : loi du parallélogramme et existence/unicité de la projection sur un convexe fermé (I.A) ; inégalité de Hölder pour l'espérance (I.B) ; formule des espérances totales (I.C) ; moment d'ordre 2 des variables à queue sous-gaussienne (I.D) ;
- **Partie II — Inégalité de concentration de Talagrand (Q14–Q33)** : pour $X=\sum_{i=1}^n \varepsilon_i e_i$ à coefficients de Rademacher indépendants, preuve par récurrence sur $n$ de $\mathbb{P}(X\in C)\,\mathbb{E}(\exp(d(X,C)^2/8))\le 1$ pour tout convexe fermé non vide $C$, puis inégalité de Talagrand $\mathbb{P}(X\in C)\,\mathbb{P}(d(X,C)\ge t)\le \exp(-t^2/8)$ ;
- **Partie III — Démonstration du théorème de Johnson-Lindenstrauss (Q34–Q47)** : application de l'inégalité de Talagrand à $g(M)=\|Mu\|$ sur $\mathcal{M}_{k,d}(\mathbb{R})$ muni du produit scalaire de Frobenius, concentration de $g(X)$ autour de sa médiane puis de $\sqrt{k}$, lemme clé sur $A_k = X/\sqrt{k}$, et conclusion par union bound.

Toutes les questions sont traitées ci-dessous, dans la numérotation du sujet.

## Partie I — Préliminaires

**I.A — Projection sur un convexe fermé.** Soit $E$ un espace euclidien.

### Q1
#### Solution
En développant les produits scalaires :

$$\|a+b\|^2 = \|a\|^2 + 2\langle a\mid b\rangle + \|b\|^2$$

$$\|a-b\|^2 = \|a\|^2 - 2\langle a\mid b\rangle + \|b\|^2$$

d'où, en sommant :

$$\boxed{\|a+b\|^2 + \|a-b\|^2 = 2\left(\|a\|^2+\|b\|^2\right)}$$

**Interprétation géométrique** : dans le parallélogramme construit sur $a$ et $b$, la somme des carrés des longueurs des deux diagonales ($a+b$ et $a-b$) égale la somme des carrés des longueurs des quatre côtés (loi du parallélogramme).

### Q2
#### Solution
Posons $w = \frac{v+v'}{2}$. On a $u-v = (u-w)+(w-v)$ et $u-v' = (u-w)-(w-v)$. La question Q1 donne :

$$\|u-v\|^2 + \|u-v'\|^2 = 2\|u-w\|^2 + 2\|w-v\|^2$$

Puisque $\|u-v\| = \|u-v'\|$ et $v\ne v'$ (donc $w\ne v$, soit $\|w-v\|>0$) :

$$2\|u-v\|^2 = 2\|u-w\|^2 + 2\|w-v\|^2$$

$$\boxed{\left\|u-\frac{v+v'}{2}\right\|^2 = \|u-v\|^2 - \left\|\frac{v-v'}{2}\right\|^2 < \|u-v\|^2}$$

**Interprétation** : si $u$ est équidistant de $v$ et $v'$, le milieu du segment $[v,v']$ est strictement plus proche de $u$ que les extrémités ; géométriquement, $u$ appartient au plan médiateur de $[v,v']$ et le milieu en est le point le plus proche (Pythagore).

### Q3
#### Solution
Fixons $w_0\in F$ (possible car $F\ne\varnothing$) et considérons

$$K = \left\{w\in F \mid \|u-w\|\le \|u-w_0\|\right\} = F\cap \bar B(u,\|u-w_0\|)$$

$K$ est fermé (intersection de fermés) et borné ; $E$ étant de dimension finie, $K$ est compact. La fonction $w\mapsto\|u-w\|$ est continue, donc elle atteint son minimum sur $K$ en un point $v\in K\subseteq F$. Pour tout $w\in F\setminus K$, on a $\|u-w\|>\|u-w_0\|\ge\|u-v\|$. Ainsi :

$$\boxed{\exists\,v\in F,\ \forall w\in F,\ \|u-v\|\le\|u-w\|}$$

### Q4
#### Solution
L'existence vient de Q3. Pour l'unicité, supposons $v,v'\in C$ tels que $\|u-v\|=\|u-v'\|=d(u,C)$ (minimum commun). Par convexité de $C$, $\frac{v+v'}{2}\in C$. Si $v\ne v'$, la question Q2 donnerait $\left\|u-\frac{v+v'}{2}\right\|<\|u-v\|=d(u,C)$, absurde puisque $\frac{v+v'}{2}\in C$. Donc $v=v'$ :

$$\boxed{\text{Il existe un unique } v\in C \text{ tel que } \forall w\in C,\ \|u-v\|\le\|u-w\|}$$

On note $v$ le projeté de $u$ sur $C$ et $d(u,C)=\|u-v\|$.

**I.B — Inégalité de Hölder pour l'espérance.** Soient $p,q>0$ avec $\frac1p+\frac1q=1$.

### Q5
#### Solution
Si $a=0$ ou $b=0$, l'inégalité est immédiate. Sinon, par concavité du logarithme :

$$\ln\left(\frac{a^p}{p}+\frac{b^q}{q}\right) \ge \frac1p\ln(a^p)+\frac1q\ln(b^q)$$

$$\ln\left(\frac{a^p}{p}+\frac{b^q}{q}\right) \ge \ln a + \ln b = \ln(ab)$$

d'où, par croissance de $\exp$ :

$$\boxed{ab \le \frac{a^p}{p}+\frac{b^q}{q}}$$

(inégalité de Young).

### Q6
#### Solution
Si $\mathbb{E}(|X|^p)=0$ ou $\mathbb{E}(|Y|^q)=0$, alors $X=0$ p.s. ou $Y=0$ p.s., donc $XY=0$ p.s. et l'inégalité est vraie. Sinon posons

$$\tilde X = \frac{X}{\mathbb{E}(|X|^p)^{1/p}}, \qquad \tilde Y = \frac{Y}{\mathbb{E}(|Y|^q)^{1/q}}$$

de sorte que $\mathbb{E}(|\tilde X|^p)=\mathbb{E}(|\tilde Y|^q)=1$. D'après Q5, point par point :

$$|\tilde X\tilde Y| \le \frac{|\tilde X|^p}{p}+\frac{|\tilde Y|^q}{q}$$

En prenant l'espérance et en utilisant $\frac1p+\frac1q=1$ :

$$\mathbb{E}(|\tilde X\tilde Y|) \le \frac1p+\frac1q = 1$$

ce qui, après multiplication par $\mathbb{E}(|X|^p)^{1/p}\,\mathbb{E}(|Y|^q)^{1/q}$, donne :

$$\boxed{\mathbb{E}(|XY|) \le \mathbb{E}(|X|^p)^{1/p}\,\mathbb{E}(|Y|^q)^{1/q}}$$

**I.C — Espérance conditionnelle.** Soit $X:\Omega\to\mathbb{R}$ une variable aléatoire réelle.

### Q7
#### Solution
Comme $(A_1,\dots,A_m)$ est un système complet d'événements, pour tout $x\in X(\Omega)$ :

$$\mathbb{P}(X=x) = \sum_{i=1}^m \mathbb{P}(A_i\cap\{X=x\}) = \sum_{i=1}^m \mathbb{P}(A_i)\,\mathbb{P}(X=x\mid A_i)$$

Alors :

$$\mathbb{E}(X) = \sum_{x\in X(\Omega)} x\,\mathbb{P}(X=x) = \sum_{i=1}^m \mathbb{P}(A_i)\sum_{x\in X(\Omega)} x\,\mathbb{P}_{A_i}(X=x)$$

$$\boxed{\mathbb{E}(X) = \sum_{i=1}^m \mathbb{P}(A_i)\,\mathbb{E}(X\mid A_i)}$$

(formule des espérances totales).

**I.D — Variables aléatoires à queue sous-gaussienne.** Soit $X:\Omega\to\mathbb{R}$ telle qu'il existe $a,b>0$ avec $\mathbb{P}(|X|\ge t)\le a\exp(-bt^2)$ pour tout $t\ge 0$.

### Q8
#### Solution
Notons $X^2(\Omega)=\{y_1,\dots,y_n\}$ avec $0\le y_1<y_2<\dots<y_n$, et posons $y_0=0$. Pour $t\in[\sqrt{y_{j-1}},\sqrt{y_j}[$, on a $\mathbb{P}(|X|\ge t)=\sum_{k=j}^n \mathbb{P}(X^2=y_k)$. Alors :

$$2\int_0^{+\infty} t\,\mathbb{P}(|X|\ge t)\,dt = \sum_{j=1}^n \left(\sum_{k=j}^n \mathbb{P}(X^2=y_k)\right)\int_{\sqrt{y_{j-1}}}^{\sqrt{y_j}} 2t\,dt$$

$$2\int_0^{+\infty} t\,\mathbb{P}(|X|\ge t)\,dt = \sum_{j=1}^n \left(\sum_{k=j}^n \mathbb{P}(X^2=y_k)\right)(y_j-y_{j-1})$$

En regroupant les termes (somme par paquets) :

$$2\int_0^{+\infty} t\,\mathbb{P}(|X|\ge t)\,dt = \sum_{k=1}^n y_k\,\mathbb{P}(X^2=y_k)$$

$$\boxed{\mathbb{E}(X^2) = 2\int_0^{+\infty} t\,\mathbb{P}(|X|\ge t)\,dt}$$

### Q9
#### Solution
D'après Q8 et l'hypothèse de queue :

$$\mathbb{E}(X^2) = 2\int_0^{+\infty} t\,\mathbb{P}(|X|\ge t)\,dt \le 2a\int_0^{+\infty} t\,e^{-bt^2}\,dt$$

Or $\int_0^{+\infty} t e^{-bt^2}\,dt = \frac{1}{2b}$, donc :

$$\boxed{\mathbb{E}(X^2) \le \frac{a}{b}}$$

### Q10
#### Solution
Par l'inégalité triangulaire, $|X+\delta|\le |X|+|\delta|$. Si $|X+\delta|\ge t$, alors $|X|\ge t-|\delta|$. L'événement $\{|X+\delta|\ge t\}$ est donc inclus dans $\{|X|\ge t-|\delta|\}$, d'où :

$$\boxed{\mathbb{P}(|X+\delta|\ge t) \le \mathbb{P}(|X|\ge t-|\delta|)}$$

(pour $t<|\delta|$, le membre de droite vaut $\mathbb{P}(|X|\ge \text{réel négatif})=1$ : l'inégalité reste vraie).

### Q11
#### Solution
Pour tout réel $t$ :

$$-b(t-|\delta|)^2 = -bt^2 + 2bt|\delta| - b\delta^2$$

Or $2bt|\delta| \le \frac{bt^2}{2}+2b\delta^2$ (car $\frac b2(t-2|\delta|)^2\ge 0$), donc :

$$-b(t-|\delta|)^2 \le -\frac{bt^2}{2}+b\delta^2$$

Comme $|\delta|\le\sqrt{a/b}$, c'est-à-dire $b\delta^2\le a$ :

$$\boxed{-b(t-|\delta|)^2 \le a-\frac{bt^2}{2}}$$

soit, après exponentiation, $e^{-b(t-|\delta|)^2}\le e^{a}\,e^{-bt^2/2}$ pour tout réel $t$.

### Q12
#### Solution
Soit $t\ge|\delta|$. Par Q10, puis l'hypothèse de queue, puis Q11 :

$$\mathbb{P}(|X+\delta|\ge t) \le \mathbb{P}(|X|\ge t-|\delta|)$$

$$\mathbb{P}(|X+\delta|\ge t) \le a\,e^{-b(t-|\delta|)^2}$$

$$\boxed{\mathbb{P}(|X+\delta|\ge t) \le a\,e^{a}\,e^{-bt^2/2}}$$

### Q13
#### Solution
Soit $0\le t<|\delta|$. Alors $bt^2<b\delta^2\le a$, donc $e^{-bt^2/2}>e^{-a/2}$, d'où :

$$a\,e^{a}\,e^{-bt^2/2} > a\,e^{a/2}\ge 1$$

(car $a\ge 1$, puisque $1=\mathbb{P}(|X|\ge 0)\le a$). Toute probabilité étant $\le 1$, l'inégalité de Q12 reste valable :

$$\boxed{\mathbb{P}(|X+\delta|\ge t)\le a\,e^{a}\,e^{-bt^2/2}\quad\text{pour }0\le t<|\delta|}$$

## Partie II — L'inégalité de concentration de Talagrand

Cadre : $E$ espace euclidien de dimension $n\ge 1$, base orthonormée $(e_1,\dots,e_n)$, $\varepsilon_1,\dots,\varepsilon_n$ variables de Rademacher indépendantes, $X=\sum_{i=1}^n\varepsilon_i e_i$. Objectif : montrer que pour tout convexe fermé non vide $C$ de $E$ (inégalité (II.1)) :

$$\mathbb{P}(X\in C)\,\mathbb{E}\left(\exp\left(\frac{d(X,C)^2}{8}\right)\right) \le 1$$

**II.A — Étude de deux cas particuliers.**

### Q14
#### Solution
Si $C\cap X(\Omega)=\varnothing$, alors $\mathbb{P}(X\in C)=0$, donc :

$$\boxed{\mathbb{P}(X\in C)\,\mathbb{E}\left(\exp\left(\frac{d(X,C)^2}{8}\right)\right)=0\le 1}$$

### Q15
#### Solution
On suppose que $C\cap X(\Omega)=\{u\}$. Puisque $u\in X(\Omega)$, écrivons $u=\sum_{i=1}^n u_i e_i$ avec $u_i\in\{-1,1\}$. Alors :

$$d(X,u)^2 = \sum_{i=1}^n(\varepsilon_i-u_i)^2 = 4\sum_{i=1}^n \mathbf 1_{\varepsilon_i\ne u_i}$$

Les événements $\{\varepsilon_i\ne u_i\}$ sont indépendants et de probabilité $\frac12$ (car $\varepsilon_i$ est uniforme sur $\{-1,1\}$), donc :

$$\boxed{\frac14\,d(X,u)^2 \sim \mathcal B\left(n,\frac12\right)}$$

### Q16
#### Solution
Avec $Z=\frac14 d(X,u)^2\sim\mathcal B(n,\frac12)$ :

$$\mathbb{E}\left(\exp\left(\frac{d(X,u)^2}{8}\right)\right) = \mathbb{E}(e^{Z/2}) = \sum_{k=0}^n \binom nk\left(\frac12\right)^n e^{k/2}$$

$$= \left(\frac{1+e^{1/2}}{2}\right)^n$$

Or $\frac{1+e^{1/2}}{2}\le\frac{1+2}{2}=\frac32\le 2$, donc :

$$\boxed{\mathbb{E}\left(\exp\left(\frac{d(X,u)^2}{8}\right)\right)\le 2^n}$$

### Q17
#### Solution
Puisque $u\in C$, on a $d(X,C)\le d(X,u)$, donc $\exp(d(X,C)^2/8)\le\exp(d(X,u)^2/8)$. De plus $C\cap X(\Omega)=\{u\}$, donc $\mathbb{P}(X\in C)=\mathbb{P}(X=u)=2^{-n}$ (les $2^n$ valeurs de $X$ sont équiprobables). D'après Q16 :

$$\mathbb{P}(X\in C)\,\mathbb{E}\left(\exp\left(\frac{d(X,C)^2}{8}\right)\right) \le 2^{-n}\cdot 2^n$$

$$\boxed{\mathbb{P}(X\in C)\,\mathbb{E}\left(\exp\left(\frac{d(X,C)^2}{8}\right)\right)\le 1}$$

**II.B — Initialisation.** On suppose désormais que $C\cap X(\Omega)$ contient au moins deux éléments ; quitte à permuter les vecteurs de la base, deux d'entre eux diffèrent par leur dernière coordonnée.

### Q18
#### Solution
Pour $n=1$, $X(\Omega)=\{-e_1,e_1\}$. Trois cas :

- si $C\cap X(\Omega)=\varnothing$ : Q14 conclut ;
- si $C\cap X(\Omega)$ est un singleton : Q15–Q17 concluent (elles n'utilisent pas $n\ge 2$) ;
- si $C$ contient $-e_1$ et $e_1$ : par convexité $[-e_1,e_1]\subseteq C$, donc $X\in C$ presque sûrement et $d(X,C)=0$ p.s., d'où $\mathbb{P}(X\in C)\,\mathbb{E}(e^{d(X,C)^2/8})=1\le 1$.

Dans tous les cas, (II.1) est vraie au rang $n=1$.

**II.C — Propriétés de $C_{+1}$ et $C_{-1}$.** Pour $n\ge 2$ : $E'=\mathrm{Vect}(e_1,\dots,e_{n-1})$, $\pi$ projection orthogonale sur $E'$, $X'=\pi\circ X=\sum_{i=1}^{n-1}\varepsilon_i e_i$, $H_t=E'+te_n$, $C_t=\pi(C\cap H_t)$, et $Y_t$ le projeté de $X'$ sur $C_t$.

### Q19
#### Solution
Soit $x'\in E'$ et $t\in\{-1,1\}$. Par définition, $x'\in C_t$ signifie qu'il existe $y\in C\cap H_t$ tel que $\pi(y)=x'$. Un tel $y$ s'écrit $y=x''+te_n$ avec $x''=\pi(y)\in E'$ ; la condition $\pi(y)=x'$ équivaut à $x''=x'$. Ainsi :

$$\boxed{x'\in C_t \iff x'+te_n\in C}$$

### Q20
#### Solution
**Convexité** : $C\cap H_t$ est convexe (intersection d'un convexe et d'un sous-espace affine), et $\pi$ est linéaire, donc $C_t=\pi(C\cap H_t)$ est convexe.

**Fermé** : la restriction de $\pi$ à $H_t$ est une isométrie sur $E'$ (c'est la translation $y=x''+te_n\mapsto x''$), donc $C_t=(C\cap H_t)-te_n$ est fermé comme translaté d'un fermé.

**Non vide** : par hypothèse, $C\cap X(\Omega)$ contient au moins deux éléments ; quitte à permuter la base, deux d'entre eux diffèrent par leur dernière coordonnée, donc il existe $x'\in E'$ tel que $x'+e_n\in C$ et $x'-e_n\in C$. D'après Q19, $x'\in C_{+1}$ et $x'\in C_{-1}$.

### Q21
#### Solution
On a $X=X'+\varepsilon_n e_n$. Conditionnellement à $\varepsilon_n=t$ : $X\in C\iff X'+te_n\in C\iff X'\in C_t$ (Q19). Comme $X'$ est indépendante de $\varepsilon_n$ et que $\mathbb{P}(\varepsilon_n=t)=\frac12$ :

$$\mathbb{P}(X\in C) = \sum_{t\in\{-1,1\}}\frac12\,\mathbb{P}(X'\in C_t)$$

$$\boxed{\mathbb{P}(X\in C)=\frac12\,\mathbb{P}(X'\in C_{+1})+\frac12\,\mathbb{P}(X'\in C_{-1})}$$

**II.D — Une inégalité cruciale.** Soit $\lambda\in[0,1]$.

### Q22
#### Solution
D'après Q19, $Y_{\varepsilon_n}+\varepsilon_n e_n\in C$ et $Y_{-\varepsilon_n}-\varepsilon_n e_n\in C$ (car $Y_t\in C_t$). Par convexité de $C$ :

$$z=(1-\lambda)(Y_{\varepsilon_n}+\varepsilon_n e_n)+\lambda(Y_{-\varepsilon_n}-\varepsilon_n e_n)\in C$$

Donc $d(X,C)\le\|X-z\|$, ce qui s'écrit :

$$\boxed{d(X,C)\le\left\|(1-\lambda)(Y_{\varepsilon_n}+\varepsilon_n e_n)+\lambda(Y_{-\varepsilon_n}-\varepsilon_n e_n)-X\right\|}$$

### Q23
#### Solution
Puisque $X=X'+\varepsilon_n e_n$ :

$$z-X=(1-\lambda)(Y_{\varepsilon_n}-X')+\lambda(Y_{-\varepsilon_n}-X')-2\lambda\varepsilon_n e_n$$

Le premier vecteur est dans $E'$ et le second est colinéaire à $e_n$, donc ils sont orthogonaux ; d'où :

$$d(X,C)^2\le\|z-X\|^2 = 4\lambda^2+\left\|(1-\lambda)(Y_{\varepsilon_n}-X')+\lambda(Y_{-\varepsilon_n}-X')\right\|^2$$

Par convexité de la norme au carré ($\|(1-\lambda)a+\lambda b\|^2\le(1-\lambda)\|a\|^2+\lambda\|b\|^2$) :

$$d(X,C)^2\le 4\lambda^2+(1-\lambda)\|Y_{\varepsilon_n}-X'\|^2+\lambda\|Y_{-\varepsilon_n}-X'\|^2$$

Comme $Y_t$ est le projeté de $X'$ sur $C_t$, $\|Y_t-X'\|=d(X',C_t)$, donc :

$$\boxed{d(X,C)^2\le 4\lambda^2+(1-\lambda)\,d(X',C_{\varepsilon_n})^2+\lambda\,d(X',C_{-\varepsilon_n})^2}$$

**II.E — Espérances conditionnelles.** On note $p_+=\mathbb{P}(X'\in C_{+1})$, $p_-=\mathbb{P}(X'\in C_{-1})$, et on suppose $p_+\ge p_-$.

### Q24
#### Solution
D'après Q20, il existe $x'\in C_{+1}\cap C_{-1}$. Les $2^{n-1}$ valeurs de $X'$ étant équiprobables :

$$p_-=\mathbb{P}(X'\in C_{-1})\ge\mathbb{P}(X'=x')=2^{-(n-1)}$$

$$\boxed{p_->0}$$

### Q25
#### Solution
Conditionnellement à $\varepsilon_n=-1$, l'inégalité de Q23 donne :

$$d(X,C)^2\le 4\lambda^2+(1-\lambda)d(X',C_{-1})^2+\lambda d(X',C_{+1})^2$$

En divisant par 8 et en passant à l'exponentielle :

$$\exp\left(\frac{d(X,C)^2}{8}\right)\le e^{\lambda^2/2}\left(\exp\frac{d(X',C_{-1})^2}{8}\right)^{1-\lambda}\left(\exp\frac{d(X',C_{+1})^2}{8}\right)^{\lambda}$$

En prenant l'espérance conditionnelle sachant $\varepsilon_n=-1$ (et en utilisant l'indépendance de $X'$ et $\varepsilon_n$) :

$$\boxed{\mathbb{E}\left[\exp\left(\frac{d(X,C)^2}{8}\right)\mid\varepsilon_n=-1\right]\le e^{\lambda^2/2}\,\mathbb{E}\left[\left(e^{d(X',C_{-1})^2/8}\right)^{1-\lambda}\left(e^{d(X',C_{+1})^2/8}\right)^{\lambda}\right]}$$

### Q26
#### Solution
Appliquons l'inégalité de Hölder (Q6) avec $p=\frac{1}{1-\lambda}$ et $q=\frac1\lambda$ (pour $\lambda\in\,]0,1[$ ; les cas $\lambda=0,1$ sont immédiats), avec $A=e^{d(X',C_{-1})^2/8}$ et $B=e^{d(X',C_{+1})^2/8}$ :

$$\mathbb{E}(A^{1-\lambda}B^{\lambda})\le\mathbb{E}(A)^{1-\lambda}\mathbb{E}(B)^{\lambda}$$

D'où, avec Q25 :

$$\boxed{\mathbb{E}\left[\exp\left(\frac{d(X,C)^2}{8}\right)\mid\varepsilon_n=-1\right]\le e^{\lambda^2/2}\,\mathbb{E}\left(e^{d(X',C_{-1})^2/8}\right)^{1-\lambda}\mathbb{E}\left(e^{d(X',C_{+1})^2/8}\right)^{\lambda}}$$

### Q27
#### Solution
Conditionnellement à $\varepsilon_n=1$ : $X\in C\iff X'\in C_{+1}$, et $d(X,C)\le d(X,C\cap H_1)=d(X',C_{+1})$ (car $\pi$ réalise une isométrie de $H_1$ sur $E'$). Donc :

$$\mathbb{E}\left(e^{d(X,C)^2/8}\mid\varepsilon_n=1\right)\le\mathbb{E}\left(e^{d(X',C_{+1})^2/8}\right)$$

L'hypothèse de récurrence au rang $n-1$, appliquée dans $E'$ au convexe fermé non vide $C_{+1}$, donne $p_+\,\mathbb{E}(e^{d(X',C_{+1})^2/8})\le 1$, soit $\mathbb{E}(e^{d(X',C_{+1})^2/8})\le\frac1{p_+}$ :

$$\boxed{\mathbb{E}\left(e^{d(X,C)^2/8}\mid\varepsilon_n=1\right)\le\frac1{p_+}}$$

### Q28
#### Solution
Par la formule des espérances totales (Q7) appliquée à la variable $\varepsilon_n$ :

$$\mathbb{E}\left(e^{d(X,C)^2/8}\right)=\frac12\,\mathbb{E}\left(e^{d(X,C)^2/8}\mid\varepsilon_n=1\right)+\frac12\,\mathbb{E}\left(e^{d(X,C)^2/8}\mid\varepsilon_n=-1\right)$$

D'après Q27, Q26 et l'hypothèse de récurrence ($\mathbb{E}(e^{d(X',C_t)^2/8})\le 1/p_t$ pour $t=\pm1$) :

$$\mathbb{E}\left(e^{d(X,C)^2/8}\right)\le\frac{1}{2p_+}+\frac12\,e^{\lambda^2/2}\left(\frac1{p_-}\right)^{1-\lambda}\left(\frac1{p_+}\right)^{\lambda}$$

$$\boxed{\mathbb{E}\left(e^{d(X,C)^2/8}\right)\le\frac12\left(\frac1{p_+}+e^{\lambda^2/2}\,\frac{1}{p_-^{\,1-\lambda}\,p_+^{\,\lambda}}\right)}$$

**II.F — Optimisation.**

### Q29
#### Solution
Posons $\lambda=1-\frac{p_-}{p_+}$, de sorte que $1-\lambda=\frac{p_-}{p_+}\in\,]0,1]$. En écrivant $p_-=(1-\lambda)p_+$ :

$$p_-^{-(1-\lambda)}p_+^{-\lambda}=\left((1-\lambda)p_+\right)^{-(1-\lambda)}p_+^{-\lambda}$$

$$=(1-\lambda)^{-(1-\lambda)}p_+^{-1}=\frac{(1-\lambda)^{\lambda-1}}{p_+}$$

En reportant dans Q28 :

$$\mathbb{E}\left(e^{d(X,C)^2/8}\right)\le\frac{1}{2p_+}\left(1+e^{\lambda^2/2}(1-\lambda)^{\lambda-1}\right)$$

$$\boxed{\mathbb{E}\left(e^{d(X,C)^2/8}\right)\le\frac{1}{2p_+}\left(1+\exp\left(\frac{\lambda^2}{2}\right)(1-\lambda)^{\lambda-1}\right)}$$

### Q30
#### Solution
Soit $\varphi(x)=\ln(2+x)-\ln(2-x)-\frac{x^2}{2}-(x-1)\ln(1-x)$ pour $x\in[0,1[$. On a $\varphi(0)=0$ et :

$$\varphi'(x)=\frac{1}{2+x}+\frac{1}{2-x}-x-\ln(1-x)-1=\frac{4}{4-x^2}-1-x-\ln(1-x)$$

Or $\frac{4}{4-x^2}\ge 1$ et $-\ln(1-x)\ge x$ sur $[0,1[$, donc :

$$\varphi'(x)\ge -x-\ln(1-x)\ge 0$$

Ainsi $\varphi$ est croissante sur $[0,1[$ ; comme $\varphi(0)=0$, on a $\varphi(x)\ge 0$, ce qui s'écrit :

$$\boxed{\frac{x^2}{2}+(x-1)\ln(1-x)\le\ln(2+x)-\ln(2-x)}$$

### Q31
#### Solution
En exponentiant l'inégalité de Q30 :

$$\exp\left(\frac{x^2}{2}\right)(1-x)^{x-1}\le\frac{2+x}{2-x}$$

En ajoutant 1 des deux côtés :

$$1+\exp\left(\frac{x^2}{2}\right)(1-x)^{x-1}\le 1+\frac{2+x}{2-x}$$

$$\boxed{1+\exp\left(\frac{x^2}{2}\right)(1-x)^{x-1}\le\frac{4}{2-x}}$$

### Q32
#### Solution
On a $\mathbb{P}(X\in C)=\frac{p_++p_-}{2}=\frac{p_+}{2}\left(1+\frac{p_-}{p_+}\right)=\frac{p_+}{2}(2-\lambda)$, avec $\lambda=1-\frac{p_-}{p_+}\in[0,1[$. D'après Q29, puis Q31 appliquée en $x=\lambda$ :

$$\mathbb{P}(X\in C)\,\mathbb{E}\left(e^{d(X,C)^2/8}\right)\le\frac{p_+(2-\lambda)}{2}\cdot\frac{1}{2p_+}\left(1+e^{\lambda^2/2}(1-\lambda)^{\lambda-1}\right)$$

$$\le\frac{2-\lambda}{4}\cdot\frac{4}{2-\lambda}$$

$$\boxed{\mathbb{P}(X\in C)\,\mathbb{E}\left(e^{d(X,C)^2/8}\right)\le 1}$$

L'inégalité (II.1) est donc vraie au rang $n$ (les cas de base Q14–Q18 ayant été traités), ce qui achève la récurrence.

**II.G — Inégalité de Talagrand.**

### Q33
#### Solution
Soit $t>0$. Par l'inégalité de Markov appliquée à la variable aléatoire positive $e^{d(X,C)^2/8}$ :

$$\mathbb{P}(d(X,C)\ge t)=\mathbb{P}\left(e^{d(X,C)^2/8}\ge e^{t^2/8}\right)\le e^{-t^2/8}\,\mathbb{E}\left(e^{d(X,C)^2/8}\right)$$

En multipliant par $\mathbb{P}(X\in C)$ et en appliquant (II.1) :

$$\boxed{\mathbb{P}(X\in C)\,\mathbb{P}(d(X,C)\ge t)\le\exp\left(-\frac{t^2}{8}\right)}$$

## Partie III — Démonstration du théorème de Johnson-Lindenstrauss

Cadre : $E=\mathcal{M}_{k,d}(\mathbb{R})$ muni de $\langle A\mid B\rangle=\mathrm{tr}(A^\top B)$ et de la norme de Frobenius $\|\cdot\|_F$ ; $u$ vecteur unitaire de $\mathbb{R}^d$ identifié à une matrice colonne ; $g:M\mapsto\|Mu\|$ ; $X=(\varepsilon_{ij})_{1\le i\le k,\,1\le j\le d}$ à coefficients de Rademacher indépendants.

**III.A — Une inégalité de concentration.**

### Q34
#### Solution
$C=\{M\in E\mid g(M)\le r\}=g^{-1}(]-\infty,r])$. L'application $M\mapsto Mu$ est linéaire et la norme est convexe, donc $g$ est convexe et son sous-niveau $C$ est convexe. De plus $g$ est continue (composée d'une application linéaire et de la norme), donc $C$ est fermé. Enfin $g(0)=0\le r$, donc $C\ne\varnothing$ :

$$\boxed{C\text{ est une partie convexe, fermée, non vide de }E}$$

### Q35
#### Solution
Par Cauchy-Schwarz dans $\mathbb{R}^d$, pour chaque ligne $i$ :

$$\left(\sum_{j=1}^d M_{ij}u_j\right)^2\le\left(\sum_{j=1}^d M_{ij}^2\right)\left(\sum_{j=1}^d u_j^2\right)=\sum_{j=1}^d M_{ij}^2$$

car $\|u\|=1$. En sommant sur $i$ :

$$\|Mu\|^2=\sum_{i=1}^k\left(\sum_{j=1}^d M_{ij}u_j\right)^2\le\sum_{i=1}^k\sum_{j=1}^d M_{ij}^2$$

$$\boxed{\|Mu\|\le\|M\|_F}$$

### Q36
#### Solution
Soit $M\in E$ tel que $d(M,C)<t$. Il existe $M'\in C$ avec $\|M-M'\|_F<t$. D'après Q35, $g$ est 1-lipschitzienne ($|g(A)-g(B)|\le g(A-B)\le\|A-B\|_F$), donc :

$$g(M)\le g(M')+g(M-M')<r+t$$

$$\boxed{d(M,C)<t \implies g(M)<r+t}$$

### Q37
#### Solution
Par contraposée de Q36 : $\{g(X)\ge r+t\}\subseteq\{d(X,C)\ge t\}$. Donc, puisque $\{g(X)\le r\}=\{X\in C\}$ :

$$\mathbb{P}(g(X)\le r)\,\mathbb{P}(g(X)\ge r+t)\le\mathbb{P}(X\in C)\,\mathbb{P}(d(X,C)\ge t)$$

Avec l'inégalité de Talagrand (Q33) :

$$\boxed{\mathbb{P}(g(X)\le r)\,\mathbb{P}(g(X)\ge r+t)\le\exp\left(-\frac{t^2}{8}\right)}$$

**III.B — Médianes.**

### Q38
#### Solution
Soit $G(t)=\mathbb{P}(g(X)\le t)$. $G$ est croissante, continue à droite, avec $\lim_{t\to-\infty}G(t)=0$ et $\lim_{t\to+\infty}G(t)=1$. L'ensemble $G^{-1}([1/2,1])=\{t\mid G(t)\ge 1/2\}$ est non vide et, par croissance de $G$, de la forme $[m,+\infty)$ ; posons $m=\inf\{t\mid G(t)\ge 1/2\}$. Par continuité à droite, $G(m)\ge 1/2$, donc $\mathbb{P}(g(X)\le m)\ge 1/2$. D'autre part, pour $t<m$ on a $G(t)<1/2$, donc $\mathbb{P}(g(X)<m)=\lim_{t\to m^-}G(t)\le 1/2$, d'où $\mathbb{P}(g(X)\ge m)\ge 1/2$ :

$$\boxed{g(X)\text{ admet au moins une médiane }m}$$

### Q39
#### Solution
Soit $t>0$. Appliquons Q37 avec $r=m$ : $\mathbb{P}(g(X)\le m)\,\mathbb{P}(g(X)\ge m+t)\le e^{-t^2/8}$. Comme $\mathbb{P}(g(X)\le m)\ge 1/2$ :

$$\mathbb{P}(g(X)\ge m+t)\le 2e^{-t^2/8}$$

Appliquons Q37 avec $r=m-t$ : $\mathbb{P}(g(X)\le m-t)\,\mathbb{P}(g(X)\ge m)\le e^{-t^2/8}$. Comme $\mathbb{P}(g(X)\ge m)\ge 1/2$ :

$$\mathbb{P}(g(X)\le m-t)\le 2e^{-t^2/8}$$

Les événements $\{g(X)-m\ge t\}$ et $\{m-g(X)\ge t\}$ étant disjoints et de réunion $\{|g(X)-m|\ge t\}$ :

$$\boxed{\mathbb{P}(|g(X)-m|\ge t)\le 4\exp\left(-\frac{t^2}{8}\right)}$$

### Q40
#### Solution
D'après Q8 appliquée à $Z=g(X)-m$, puis Q39 :

$$\mathbb{E}((g(X)-m)^2)=2\int_0^{+\infty}t\,\mathbb{P}(|g(X)-m|\ge t)\,dt\le 8\int_0^{+\infty}t\,e^{-t^2/8}\,dt$$

Or $\int_0^{+\infty}t e^{-t^2/8}dt=4$, donc :

$$\boxed{\mathbb{E}((g(X)-m)^2)\le 32}$$

### Q41
#### Solution
On a $g(X)^2=\|Xu\|^2=\sum_{i=1}^k\left(\sum_{j=1}^d\varepsilon_{ij}u_j\right)^2$. En développant et en prenant l'espérance :

$$\mathbb{E}(g(X)^2)=\sum_{i=1}^k\sum_{j,\ell=1}^d u_ju_\ell\,\mathbb{E}(\varepsilon_{ij}\varepsilon_{i\ell})$$

Pour $j\ne\ell$, $\mathbb{E}(\varepsilon_{ij}\varepsilon_{i\ell})=\mathbb{E}(\varepsilon_{ij})\mathbb{E}(\varepsilon_{i\ell})=0$ par indépendance ; pour $j=\ell$, $\mathbb{E}(\varepsilon_{ij}^2)=1$. Donc :

$$\mathbb{E}(g(X)^2)=\sum_{i=1}^k\sum_{j=1}^d u_j^2=k\|u\|^2$$

$$\boxed{\mathbb{E}(g(X)^2)=k}$$

Par concavité de la racine carrée (Jensen), $\mathbb{E}(g(X))\le\sqrt{\mathbb{E}(g(X)^2)}$, donc :

$$\boxed{\mathbb{E}(g(X))\le\sqrt k}$$

### Q42
#### Solution
On développe :

$$\mathbb{E}((g(X)-m)^2)=\mathbb{E}(g(X)^2)-2m\,\mathbb{E}(g(X))+m^2=k-2m\,\mathbb{E}(g(X))+m^2$$

La médiane $m$ vérifie $m\ge 0$ (car $g\ge 0$ et $\mathbb{P}(g(X)\le m)\ge 1/2>0$ interdit $m<0$). D'après Q41, $\mathbb{E}(g(X))\le\sqrt k$, et comme $m\ge 0$, $-2m\,\mathbb{E}(g(X))\ge-2m\sqrt k$. Donc :

$$\mathbb{E}((g(X)-m)^2)\ge k-2m\sqrt k+m^2$$

$$\boxed{(\sqrt k-m)^2\le\mathbb{E}((g(X)-m)^2)}$$

**III.C — Un lemme-clé.** On pose $A_k=\frac{X}{\sqrt k}$ ; soient $\epsilon\in\,]0,1[$ et $\delta\in\,]0,1/2[$, et supposons $k\ge 160\,\frac{\ln(1/\delta)}{\epsilon^2}$.

### Q43
#### Solution
Soit $m$ une médiane de $g(X)$. D'après Q40 et Q42, $(\sqrt k-m)^2\le 32$, donc $\delta_0:=|\sqrt k-m|\le 4\sqrt2$. L'inégalité triangulaire donne $|g(X)-\sqrt k|\le|g(X)-m|+\delta_0$, donc :

$$\{|g(X)-\sqrt k|\ge t\}\subseteq\{|g(X)-m|\ge t-\delta_0\}$$

Si $t>\delta_0$, Q39 puis le lemme de décalage de Q11 (appliqué avec $a=4$, $b=1/8$ ; on a bien $b\delta_0^2\le 32/8=4=a$) donnent :

$$\mathbb{P}(|g(X)-\sqrt k|\ge t)\le 4e^{-(t-\delta_0)^2/8}\le 4e^{4}\,e^{-t^2/16}$$

Si $0<t\le\delta_0\le 4\sqrt2$, alors $4e^{4}e^{-t^2/16}\ge 4e^4 e^{-2}=4e^2>1$, et l'inégalité est triviale. Dans tous les cas :

$$\boxed{\mathbb{P}(|g(X)-\sqrt k|\ge t)\le 4e^{4}\exp\left(-\frac{t^2}{16}\right)}$$

### Q44
#### Solution
On a $A_k=\frac{X}{\sqrt k}$, donc $\|A_k u\|=\frac{g(X)}{\sqrt k}$ et :

$$\mathbb{P}(|\|A_k u\|-1|>\epsilon)=\mathbb{P}(|g(X)-\sqrt k|>\epsilon\sqrt k)$$

D'après Q43 :

$$\mathbb{P}(|\|A_k u\|-1|>\epsilon)\le 4e^4\exp\left(-\frac{\epsilon^2 k}{16}\right)$$

Avec $k\ge 160\frac{\ln(1/\delta)}{\epsilon^2}$, on a $\frac{\epsilon^2 k}{16}\ge 10\ln(1/\delta)$, donc :

$$\mathbb{P}(|\|A_k u\|-1|>\epsilon)\le 4e^4\,\delta^{10}$$

Comme $\delta\in\,]0,1/2[$, on a $4e^4\delta^{10}<4e^4\cdot\frac{\delta}{2^{10}}=\frac{4e^4}{1024}\,\delta<\delta$ (car $4e^4<1024$). Ainsi, pour tout vecteur unitaire $u$ de $\mathbb{R}^d$ :

$$\boxed{\mathbb{P}(|\|A_k u\|-1|>\epsilon)<\delta}$$

**III.D — Conclusion.** Soient $v_1,\dots,v_N$ des vecteurs distincts dans $\mathbb{R}^d$, et pour $i<j$ :

$$E_{ij}=\left\{(1-\epsilon)\|v_i-v_j\|\le\|A_k v_i-A_k v_j\|\le(1+\epsilon)\|v_i-v_j\|\right\}$$

### Q45
#### Solution
Soit $i<j$. Posons $w=\frac{v_i-v_j}{\|v_i-v_j\|}$ (vecteur unitaire car $v_i\ne v_j$). Alors $\|A_k(v_i-v_j)\|=\|v_i-v_j\|\,\|A_k w\|$, donc :

$$\overline{E_{ij}}=\left\{|\|A_k w\|-1|>\epsilon\right\}$$

D'après Q44 :

$$\boxed{\mathbb{P}(\overline{E_{ij}})<\delta}$$

### Q46
#### Solution
Par le lemme de l'union appliqué aux $\binom N2=\frac{N(N-1)}{2}$ événements $\overline{E_{ij}}$ ($1\le i<j\le N$) :

$$\mathbb{P}\left(\bigcup_{1\le i<j\le N}\overline{E_{ij}}\right)\le\sum_{1\le i<j\le N}\mathbb{P}(\overline{E_{ij}})<\frac{N(N-1)}{2}\,\delta$$

$$\boxed{\mathbb{P}\left(\bigcap_{1\le i<j\le N}E_{ij}\right)\ge 1-\frac{N(N-1)}{2}\,\delta}$$

### Q47
#### Solution
Prenons $\delta=\frac{1}{N^2}$ (licite car $N\ge 2$ donne $\delta\le 1/4<1/2$). La condition de Q44 devient :

$$k\ge 160\,\frac{\ln(N^2)}{\epsilon^2}=320\,\frac{\ln N}{\epsilon^2}$$

et Q46 donne $\mathbb{P}(\bigcap E_{ij})\ge 1-\frac{N(N-1)}{2N^2}\ge 1-\frac12=\frac12>0$. Il existe donc au moins une réalisation de la matrice aléatoire $X$ telle que tous les $E_{ij}$ soient réalisés : l'application linéaire $f:\mathbb{R}^d\to\mathbb{R}^k$ définie par $f(x)=A_k x=\frac{1}{\sqrt k}Xx$ vérifie, pour tout $(i,j)\in\llbracket1,N\rrbracket^2$ (l'expression est symétrique en $i,j$) :

$$(1-\epsilon)\|v_i-v_j\|\le\|f(v_i)-f(v_j)\|\le(1+\epsilon)\|v_i-v_j\|$$

Ainsi $f$ est une $\epsilon$-isométrie pour $v_1,\dots,v_N$, avec $k\ge c\,\frac{\ln N}{\epsilon^2}$ et $c=320$ (constante absolue) :

$$\boxed{\text{Il suffit que } k\ge c\,\frac{\ln N}{\epsilon^2}\ (\text{ex. } c=320)\text{ pour qu'il existe une }\epsilon\text{-isométrie } f:\mathbb{R}^d\to\mathbb{R}^k}$$

C'est le théorème de Johnson-Lindenstrauss.

## Bilan

- **Partie I (outils)** : loi du parallélogramme, puis le milieu d'un segment est strictement plus proche d'un point équidistant des extrémités (Q1–Q2), d'où existence (compacité, Q3) et unicité (convexité, Q4) de la projection sur un convexe fermé ; inégalité de Young par concavité du logarithme (Q5), puis Hölder pour l'espérance par normalisation (Q6) ; formule des espérances totales (Q7) ; formule $\mathbb{E}(X^2)=2\int_0^{+\infty}t\,\mathbb{P}(|X|\ge t)dt$ (Q8) et moment $\mathbb{E}(X^2)\le a/b$ d'une variable à queue sous-gaussienne (Q9), propriété stable par translation à constantes près (Q10–Q13).
- **Partie II (Talagrand)** : pour $X=\sum\varepsilon_i e_i$, preuve par récurrence sur la dimension de $\mathbb{P}(X\in C)\,\mathbb{E}(e^{d(X,C)^2/8})\le 1$ : cas triviaux (Q14–Q18), coupe par les hyperplans $H_{\pm1}$ (Q19–Q21), inégalité géométrique $d(X,C)^2\le 4\lambda^2+(1-\lambda)d(X',C_{\varepsilon_n})^2+\lambda d(X',C_{-\varepsilon_n})^2$ (Q22–Q23), passage aux espérances conditionnelles puis Hölder (Q24–Q28), optimisation en $\lambda=1-p_-/p_+$ (Q29) et étude de fonction (Q30–Q31) pour conclure (Q32) ; puis inégalité de Markov pour obtenir $\mathbb{P}(X\in C)\,\mathbb{P}(d(X,C)\ge t)\le e^{-t^2/8}$ (Q33).
- **Partie III (Johnson-Lindenstrauss)** : Talagrand appliquée à $g(M)=\|Mu\|$ sur $\mathcal{M}_{k,d}(\mathbb{R})$ (Q34–Q37) ; concentration autour d'une médiane $m$ : $\mathbb{P}(|g(X)-m|\ge t)\le 4e^{-t^2/8}$ (Q39), d'où $\mathbb{E}((g(X)-m)^2)\le 32$ (Q40) ; avec $\mathbb{E}(g(X)^2)=k$ (Q41) et $(\sqrt k-m)^2\le 32$ (Q42), concentration autour de $\sqrt k$ : $\mathbb{P}(|g(X)-\sqrt k|\ge t)\le 4e^4 e^{-t^2/16}$ (Q43) ; lemme clé $\mathbb{P}(|\|A_k u\|-1|>\epsilon)<\delta$ dès que $k\ge 160\ln(1/\delta)/\epsilon^2$ (Q44) ; union bound sur les $\binom N2$ paires (Q45–Q46) et choix $\delta=1/N^2$ (Q47) : le théorème de Johnson-Lindenstrauss, avec $k\ge 320\ln N/\epsilon^2$.
- **Méthodes à retenir** : récurrence sur la dimension avec coupe par hyperplans et espérances conditionnelles ; inégalité de Markov exponentielle ; médiane comme point de concentration ; union bound. Pré-requis : convexité et projection, inégalité de Hölder, formules d'espérance et espérance conditionnelle, variables de Rademacher.
