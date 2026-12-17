# CCINP TSI — Maths 2015 · Corrigé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | mistral-large-4 | high · vitesse non renseignée | non renseignée | — |

## Présentation du sujet

Épreuve spécifique de mathématiques du concours CCINP, filière TSI, session 2015 (TSIMA02, durée 4 heures, calculatrices autorisées). L'énoncé comporte **deux problèmes indépendants** (35 questions au total), à traiter dans l'ordre quelconque :

- **Problème I — Des approximations de π** (Q1 à Q15) : étude de la série alternée $\sum_{n\ge0}\frac{(-1)^n}{2n+1}$ (convergence et somme $\frac{\pi}{4}$, obtenues en écrivant $\frac{1}{2k+1}$ comme une intégrale et en sommant une série géométrique finie), puis deux procédés d'approximation de $\pi$ — le premier lent (erreur en $O(1/n)$ : il faut $N=1\,999\,999$ pour une erreur $\le 10^{-6}$), le second beaucoup plus rapide (série entière de Arctan évaluée en $\frac{\sqrt3}{3}$, erreur géométrique en $3^{-n}$ : $N'=10$ suffit) ;
- **Problème II — Localisation des valeurs propres** (Q16 à Q35) : dans $\mathcal{M}_3(\mathbb{C})$, démonstration du théorème d'Hadamard (diagonale strictement dominante $\Rightarrow$ matrice inversible), application à trois matrices concrètes, puis démonstration du théorème de Gerschgorin (toute valeur propre appartient à l'union des trois disques de Gerschgorin) et vérification sur deux exemples.

Notions du programme mobilisées : séries numériques (Riemann, comparaison, séries alternées), calcul intégral, séries entières et intégration terme à terme, nombres complexes et module, matrices $3\times3$, déterminant, inversibilité, valeurs propres, inégalité triangulaire.

## Problème I — Des approximations de π · Partie A — Questions préliminaires

### Q1 (I.A.1)
#### Solution
Pour $q\neq 1$, la somme est géométrique :
$$\sum_{k=0}^{n}q^k=\frac{1-q^{n+1}}{1-q}$$
Pour $q=1$ :
$$\sum_{k=0}^{n}1^k=n+1$$

### Q2 (I.A.2)
#### Solution
La série de Riemann $\sum_{n\ge1}\frac{1}{n^{\alpha}}$ converge si et seulement si :
$$\boxed{\alpha>1}$$

### Q3 (I.A.3)
#### Solution
La fonction Arctan est définie sur $\mathbb{R}$ tout entier et dérivable sur $\mathbb{R}$, avec :
$$\text{Arctan}'(x)=\frac{1}{1+x^2}>0$$
Son tableau de variation (avec les limites) est :

| $x$ | $-\infty$ | | $0$ | | $+\infty$ |
|---|---|---|---|---|---|
| $\text{Arctan}'(x)$ | | $+$ | | $+$ | |
| $\text{Arctan}(x)$ | $-\dfrac{\pi}{2}$ | $\nearrow$ | $0$ | $\nearrow$ | $+\dfrac{\pi}{2}$ |

Arctan est strictement croissante sur $\mathbb{R}$, et $\lim\limits_{x\to-\infty}\text{Arctan}(x)=-\frac{\pi}{2}$, $\lim\limits_{x\to+\infty}\text{Arctan}(x)=+\frac{\pi}{2}$.

## Problème I · Partie B — Étude de la série $\sum_{n\ge0}\frac{(-1)^n}{2n+1}$

### Q4 (I.B.1)
#### Solution
La série des valeurs absolues est $\sum_{n\ge0}\frac{1}{2n+1}$. Or :
$$\frac{1/(2n+1)}{1/n}=\frac{n}{2n+1}\xrightarrow[n\to\infty]{}\frac{1}{2}>0$$
Par comparaison (équivalent) à la série harmonique $\sum\frac1n$, qui diverge (Riemann, $\alpha=1$), la série $\sum\frac{1}{2n+1}$ diverge. **La série $\sum\frac{(-1)^n}{2n+1}$ n'est donc pas absolument convergente.** (Elle est toutefois convergente, par le critère des séries alternées, mais ce n'est pas la question posée.)

### Q5 (I.B.2)
#### Solution
Pour tout entier naturel $k$ :
$$I_k=\int_0^1 t^{2k}\,dt=\left[\frac{t^{2k+1}}{2k+1}\right]_0^1=\boxed{\frac{1}{2k+1}}$$
Et, en reconnaissant la dérivée de Arctan (Q3) :
$$\int_0^1\frac{dt}{1+t^2}=\Big[\text{Arctan}(t)\Big]_0^1=\text{Arctan}(1)-\text{Arctan}(0)$$
$$\boxed{\int_0^1\frac{dt}{1+t^2}=\frac{\pi}{4}}$$

### Q6 (I.B.3)
#### Solution
D'après Q5, $\frac{(-1)^k}{2k+1}=(-1)^k I_k$. Par linéarité de l'intégrale appliquée à une somme finie :
$$S_n=\sum_{k=0}^{n}\frac{(-1)^k}{2k+1}=\sum_{k=0}^{n}(-1)^k I_k=\int_0^1\left(\sum_{k=0}^{n}(-t^2)^k\right)dt$$
La somme entre parenthèses est une somme géométrique finie de raison $-t^2$ (question I.A.1) :
$$\sum_{k=0}^{n}(-t^2)^k=\frac{1-(-t^2)^{n+1}}{1-(-t^2)}=\frac{1-(-1)^{n+1}t^{2n+2}}{1+t^2}$$
Ainsi :
$$S_n=\int_0^1\frac{dt}{1+t^2}-(-1)^{n+1}\int_0^1\frac{t^{2n+2}}{1+t^2}\,dt$$
Comme $-(-1)^{n+1}=(-1)^n$ et d'après Q5 :
$$\boxed{S_n=\frac{\pi}{4}+(-1)^n\int_0^1\frac{t^{2n+2}}{1+t^2}\,dt}$$

### Q7 (I.B.4)
#### Solution
Pour tout $t\in[0,1]$, on a $1+t^2\ge 1$, donc $\frac{1}{1+t^2}\le 1$, d'où :
$$0\le\frac{t^{2n+2}}{1+t^2}\le t^{2n+2}$$
Par croissance et positivité de l'intégrale sur $[0,1]$ :
$$0\le\int_0^1\frac{t^{2n+2}}{1+t^2}\,dt\le\int_0^1 t^{2n+2}\,dt$$
Or $\int_0^1 t^{2n+2}\,dt=\frac{1}{2n+3}$, donc :
$$\boxed{0\le\int_0^1\frac{t^{2n+2}}{1+t^2}\,dt\le\frac{1}{2n+3}}$$

### Q8 (I.B.5)
#### Solution
D'après Q6 :
$$\left|S_n-\frac{\pi}{4}\right|=\left|(-1)^n\int_0^1\frac{t^{2n+2}}{1+t^2}\,dt\right|=\int_0^1\frac{t^{2n+2}}{1+t^2}\,dt$$
D'après Q7, cette intégrale est encadrée par $0$ et $\frac{1}{2n+3}$, qui tend vers $0$ quand $n\to\infty$. Par encadrement, $S_n\to\frac{\pi}{4}$ : la série converge et
$$\boxed{\sum_{n=0}^{+\infty}\frac{(-1)^n}{2n+1}=\frac{\pi}{4}}$$

## Problème I · Partie C — Un procédé élémentaire d'approximation de π

### Q9 (I.C.1)
#### Solution
En multipliant par $4$ l'égalité encadrée de Q8 :
$$|4S_n-\pi|=4\left|S_n-\frac{\pi}{4}\right|$$
D'où, avec Q7 :
$$\boxed{|4S_n-\pi|\le\frac{4}{2n+3}}$$

### Q10 (I.C.2)
#### Solution
On cherche le plus petit entier naturel $N$ tel que $\frac{4}{2N+3}\le 10^{-6}$, c'est-à-dire :
$$2N+3\ge 4\times 10^6$$
soit :
$$N\ge\frac{4\times10^6-3}{2}=1\,999\,998{,}5$$
Le plus petit entier naturel convenant est donc :
$$\boxed{N=1\,999\,999}$$
(Vérification : $2\times1\,999\,999+3=4\,000\,001\ge 4\,000\,000$, tandis que $N=1\,999\,998$ donnerait $2N+3=3\,999\,999<4\,000\,000$.)

### Q11 (I.C.3)
#### Solution
On calcule la somme partielle $S_N=\sum_{k=0}^{N}\frac{(-1)^k}{2k+1}$ avec $N=1\,999\,999$ (somme de $2\,000\,000$ termes, par boucle sur calculatrice ou ordinateur ; sommer de préférence des petits termes vers les grands pour limiter les erreurs d'arrondi). D'après Q9 :
$$|4S_N-\pi|\le 10^{-6}$$
**$4S_N$ est donc une valeur approchée de $\pi$ à $10^{-6}$ près.**

## Problème I · Partie D — Un autre procédé d'approximation de π

### Q12 (I.D.1)
#### Solution
Pour tout réel $x$ :
$$\frac{1}{1+x^2}=\frac{1}{1-(-x^2)}$$
La série géométrique $\sum_{n\ge0}(-x^2)^n$ converge si et seulement si $|-x^2|<1$, c'est-à-dire $|x|<1$, et alors, pour $|x|<1$ :
$$\frac{1}{1+x^2}=\sum_{n=0}^{+\infty}(-1)^n x^{2n}$$
Le développement en série entière de $x\mapsto\frac{1}{1+x^2}$ est donc $\sum_{n\ge0}(-1)^n x^{2n}$, de rayon de convergence :
$$\boxed{R=1}$$
**Théorème utilisé** : théorème d'intégration terme à terme d'une série entière. *Hypothèses* : $f(x)=\sum a_n x^n$ a un rayon de convergence $R>0$ ; alors pour tout $x\in]-R,R[$, la série $\sum a_n\frac{x^{n+1}}{n+1}$ converge et vaut $\int_0^x f(t)\,dt$. Ici $f(x)=\frac{1}{1+x^2}=\text{Arctan}'(x)$ avec $R=1$, donc pour tout $x\in]-1,1[$ :
$$\text{Arctan}(x)=\int_0^x\frac{dt}{1+t^2}=\sum_{n=0}^{+\infty}(-1)^n\frac{x^{2n+1}}{2n+1}$$
$$\boxed{\text{Arctan}(x)=\sum_{n=0}^{+\infty}\frac{(-1)^n x^{2n+1}}{2n+1}}$$
(valable pour $x\in]-1,1[$)

### Q13 (I.D.2)
#### Solution
On sait que $\tan\left(\frac{\pi}{6}\right)=\frac{\sin(\pi/6)}{\cos(\pi/6)}=\frac{1/2}{\sqrt3/2}=\frac{1}{\sqrt3}=\frac{\sqrt3}{3}$, et $\frac{\pi}{6}\in]-\frac{\pi}{2},\frac{\pi}{2}[$, donc :
$$\boxed{\text{Arctan}\left(\frac{\sqrt3}{3}\right)=\frac{\pi}{6}}$$
En appliquant Q12 en $x=\frac{\sqrt3}{3}\in]-1,1[$ :
$$\frac{\pi}{6}=\sum_{n=0}^{+\infty}(-1)^n\frac{\left(\frac{\sqrt3}{3}\right)^{2n+1}}{2n+1}$$
Or $\frac{\sqrt3}{3}=3^{-1/2}$, donc $\left(\frac{\sqrt3}{3}\right)^{2n+1}=3^{-(n+1/2)}=\frac{1}{3^n\sqrt3}$, d'où :
$$\frac{\pi}{6}=\frac{1}{\sqrt3}\sum_{n=0}^{+\infty}\frac{(-1)^n}{(2n+1)3^n}$$
Comme $\frac{6}{\sqrt3}=2\sqrt3$, on en déduit :
$$\boxed{\pi=2\sqrt3\sum_{n=0}^{+\infty}\frac{(-1)^n}{(2n+1)3^n}}$$

### Q14 (I.D.3)
#### Solution
Il faut le plus petit entier naturel $N'$ tel que $\frac{2\sqrt3}{(2N'+3)3^{N'+1}}\le 10^{-6}$, c'est-à-dire :
$$(2N'+3)\,3^{N'+1}\ge 2\sqrt3\times10^6\approx 3\,464\,102$$
Pour $N'=9$ :
$$(2\times9+3)\,3^{10}=21\times59\,049=1\,240\,029<3\,464\,102$$
Pour $N'=10$ :
$$(2\times10+3)\,3^{11}=23\times177\,147=4\,074\,381\ge 3\,464\,102$$
Donc :
$$\boxed{N'=10}$$
**Constat** : il suffit de $N'+1=11$ termes dans ce second procédé, contre $N+1=2\,000\,000$ termes dans le procédé de la partie C. L'erreur du second procédé est géométrique (de l'ordre de $3^{-n}$), celle du premier est seulement en $\frac{2}{n}$ : **le procédé de la partie D est incomparablement plus efficace** pour approcher $\pi$ à $10^{-6}$ près.

### Q15 (I.D.4)
#### Solution
Avec $N'=10$ de Q14 :
$$T_{10}=2\sqrt3\sum_{k=0}^{10}\frac{(-1)^k}{(2k+1)3^k}$$
Le calcul des 11 termes donne :
$$\boxed{T_{10}\approx 3{,}1415933}$$
(sept décimales après la virgule ; cohérent avec $\pi\approx3{,}1415927$ et la majoration admise $|T_{10}-\pi|\le\frac{2\sqrt3}{23\times3^{11}}\approx 8{,}5\times10^{-7}\le10^{-6}$).

## Problème II — Localisation des valeurs propres · Partie A — Le théorème d'Hadamard dans M3(C)

### Q16 (II.A.1.a)
#### Solution
$$A=\begin{pmatrix}3&-1&-1\\0&-3&1\\1&0&-2\end{pmatrix}$$
$$B=\begin{pmatrix}1&0&1\\2&4&-1\\1&0&-2\end{pmatrix}$$
$$C=\begin{pmatrix}1+i&0&1\\i&2&0\\3i&1&3+4i\end{pmatrix}$$
On compare, pour chaque ligne $i$, le module du coefficient diagonal à la somme des modules des autres coefficients :

- $A$ : $|3|=3>2=|{-1}|+|{-1}|$, $|{-3}|=3>1=|0|+|1|$, $|{-2}|=2>1=|1|+|0|$ → **A est à diagonale strictement dominante** ;
- $B$ : première ligne, $|1|=1$ et $|0|+|1|=1$, donc $|m_{1,1}|\le|m_{1,2}|+|m_{1,3}|$ → **B n'est pas à diagonale strictement dominante** ;
- $C$ : $|1+i|=\sqrt2>1=|0|+|1|$, $|2|=2>1=|i|+|0|$, $|3+4i|=5>4=|3i|+|1|$ → **C est à diagonale strictement dominante**.

### Q17 (II.A.1.b)
#### Solution
Une matrice de $\mathcal{M}_3(\mathbb{C})$ est inversible si et seulement si son déterminant est non nul.

Pour $A$, en développant par rapport à la première ligne :
$$\det A=3\begin{vmatrix}-3&1\\0&-2\end{vmatrix}-(-1)\begin{vmatrix}0&1\\1&-2\end{vmatrix}+(-1)\begin{vmatrix}0&-3\\1&0\end{vmatrix}$$
$$\det A=3\times6+1\times(-1)+(-1)\times3=18-1-3$$
$$\boxed{\det A=14\neq0}$$
Pour $B$, en développant par rapport à la deuxième colonne, dont seul le coefficient $4$ est non nul :
$$\det B=4\begin{vmatrix}1&1\\1&-2\end{vmatrix}=4\times(-2-1)$$
$$\boxed{\det B=-12\neq0}$$
Pour $C$, en développant par rapport à la première ligne :
$$\det C=(1+i)\begin{vmatrix}2&0\\1&3+4i\end{vmatrix}+1\times\begin{vmatrix}i&2\\3i&1\end{vmatrix}$$
$$\det C=(1+i)(6+8i)+(i-6i)=(-2+14i)-5i$$
$$\boxed{\det C=-2+9i\neq0}$$
**Les trois matrices A, B et C sont inversibles.**

### Q18 (II.A.1.c)
#### Solution
**Non**, la réciproque du théorème d'Hadamard est fausse : la matrice $B$ est inversible ($\det B=-12\neq0$, Q17) mais n'est pas à diagonale strictement dominante (Q16).

### Q19 (II.A.2.a)
#### Solution
$M$ non inversible signifie que l'endomorphisme canoniquement associé n'est pas bijectif, donc son noyau n'est pas réduit à $\{0\}$ : il existe un vecteur colonne $X\in\mathbb{C}^3$ non nul tel que :
$$\boxed{MX=0}$$

### Q20 (II.A.2.b)
#### Solution
En écrivant $X=\begin{pmatrix}x_1\\x_2\\x_3\end{pmatrix}$, l'égalité $MX=0$ s'écrit ligne par ligne :
$$\boxed{m_{1,1}x_1=-m_{1,2}x_2-m_{1,3}x_3}$$
$$\boxed{m_{2,2}x_2=-m_{2,1}x_1-m_{2,3}x_3}$$
$$\boxed{m_{3,3}x_3=-m_{3,1}x_1-m_{3,2}x_2}$$

### Q21 (II.A.2.c)
#### Solution
$X\neq0$ signifie qu'au moins une des composantes $x_j$ est non nulle, donc $\max\{|x_1|,|x_2|,|x_3|\}>0$. Par définition de $k$, on a donc :
$$\boxed{x_k\neq0}$$

### Q22 (II.A.2.d)
#### Solution
Si $k=1$, on divise la première relation de Q20 par $x_1\neq0$ (Q21) :
$$m_{1,1}=-m_{1,2}\frac{x_2}{x_1}-m_{1,3}\frac{x_3}{x_1}$$
Par inégalité triangulaire sur les modules :
$$|m_{1,1}|\le|m_{1,2}|\frac{|x_2|}{|x_1|}+|m_{1,3}|\frac{|x_3|}{|x_1|}$$
Or $|x_2|\le|x_1|$ et $|x_3|\le|x_1|$ par définition du maximum, donc $\frac{|x_2|}{|x_1|}\le1$ et $\frac{|x_3|}{|x_1|}\le1$, d'où :
$$\boxed{|m_{1,1}|\le|m_{1,2}|+|m_{1,3}|}$$
Dans les deux autres cas, on obtient de même. Cas $k=2$ :
$$\boxed{|m_{2,2}|\le|m_{2,1}|+|m_{2,3}|}$$
Cas $k=3$ :
$$\boxed{|m_{3,3}|\le|m_{3,1}|+|m_{3,2}|}$$

### Q23 (II.A.2.e)
#### Solution
Si $M$ est non inversible, Q19–Q22 montrent qu'il existe $k\in\{1,2,3\}$ tel que $|m_{k,k}|\le\sum_{j\neq k}|m_{k,j}|$ : la matrice $M$ **n'est pas** à diagonale strictement dominante. Par contraposée : **si $M$ est à diagonale strictement dominante, alors $M$ est inversible** (théorème d'Hadamard).

## Problème II · Partie B — Localisation des valeurs propres

### Q24 (II.B.1.a)
#### Solution
Pour $E=\begin{pmatrix}0&0&-1\\0&1&1\\0&-2&0\end{pmatrix}$, les rayons sont $r_1=|0|+|{-1}|=1$, $r_2=|0|+|1|=1$, $r_3=|0|+|{-2}|=2$. Les trois disques de Gerschgorin sont donc :
$$D_1=D(0,1)$$
$$D_2=D(1,1)$$
$$D_3=D(0,2)$$
Représentation dans le plan complexe (schéma à tracer) :

```text
            Im
             |
        .····|····.      cercle extérieur : D3 = D(0,2), centre O, rayon 2
      ·   .  |  .   ·
     ·  D1 `.|.' D2 ·    D1 = D(0,1) : disque centre O (0,0), rayon 1
    ·   (O) | (1)   ·   D2 = D(1,1) : disque centre le point d'affixe 1, rayon 1
     ·      |      ·
      ·     |     ·
        ·····|····
  -----------O-----+-----> Re
             0     1
```

### Q25 (II.B.1.b)
#### Solution
Pour $z\in D(1,1)$, l'inégalité triangulaire donne $|z|\le|z-1|+|1|\le1+1=2$, donc $D_2\subset D(0,2)=D_3$. De plus $D_1=D(0,1)\subset D(0,2)$. D'où :
$$\boxed{D_1\cup D_2\cup D_3=D(0,2)}$$

### Q26 (II.B.1.c)
#### Solution
$$P_E(X)=\det(XI-E)=\det\begin{pmatrix}X&0&1\\0&X-1&-1\\0&2&X\end{pmatrix}$$
En développant par rapport à la première colonne (deux zéros) :
$$P_E(X)=X\begin{vmatrix}X-1&-1\\2&X\end{vmatrix}=X\big(X(X-1)+2\big)$$
$$P_E(X)=X(X^2-X+2)$$
Les valeurs propres sont les racines de $P_E$ : $\lambda_1=0$, et les racines de $X^2-X+2=0$, dont le discriminant est $\Delta=1-8=-7$ :
$$\boxed{\lambda_1=0}$$
$$\boxed{\lambda_2=\frac{1+i\sqrt7}{2}}$$
$$\boxed{\lambda_3=\frac{1-i\sqrt7}{2}}$$
Sur le schéma de Q24, on place les trois points d'affixes $0$, $\frac{1+i\sqrt7}{2}\approx0{,}5+1{,}32i$ et $\frac{1-i\sqrt7}{2}\approx0{,}5-1{,}32i$.

### Q27 (II.B.1.d)
#### Solution
$$|\lambda_1|=0\le2$$
$$|\lambda_2|=|\lambda_3|=\sqrt{\frac{1+7}{4}}=\sqrt2\le2$$
Les trois points d'affixes $\lambda_1,\lambda_2,\lambda_3$ appartiennent donc tous à $D(0,2)$, qui est égale à $D_1\cup D_2\cup D_3$ d'après Q25.

### Q28 (II.B.2.a)
#### Solution
Pour $F=\begin{pmatrix}-1+i&-1&-1+2i\\2&2+i&1-3i\\0&0&1\end{pmatrix}$ :
$$XI-F=\begin{pmatrix}X+1-i&1&1-2i\\-2&X-2-i&-1+3i\\0&0&X-1\end{pmatrix}$$
En développant par rapport à la troisième ligne (deux zéros) :
$$P_F(X)=(X-1)\begin{vmatrix}X+1-i&1\\-2&X-2-i\end{vmatrix}$$
$$P_F(X)=(X-1)\big[(X+1-i)(X-2-i)+2\big]$$
En développant le produit :
$$(X+1-i)(X-2-i)=X^2-(1+2i)X+(-3+i)$$
Donc :
$$P_F(X)=(X-1)\big[X^2-(1+2i)X+(-1+i)\big]$$
$$\boxed{P_F(X)=(X-1)\left(X^2-(1+2i)X-1+i\right)}$$

### Q29 (II.B.2.b)
#### Solution
D'après Q28, $\mu_1=1$ est valeur propre. Les deux autres sont les racines de $X^2-(1+2i)X-1+i=0$, dont le discriminant vaut :
$$\Delta=(1+2i)^2-4(-1+i)=(1+4i-4)+4-4i=1$$
Les racines sont $\frac{(1+2i)\pm\sqrt1}{2}$, soit :
$$\boxed{\mu_1=1}$$
$$\boxed{\mu_2=\frac{(1+2i)+1}{2}=1+i}$$
$$\boxed{\mu_3=\frac{(1+2i)-1}{2}=i}$$

### Q30 (II.B.2.c)
#### Solution
Les rayons sont $r_1=|{-1}|+|{-1+2i}|=1+\sqrt5$, $r_2=|2|+|1-3i|=2+\sqrt{10}$ et $r_3=|0|+|0|=0$. Les disques de Gerschgorin de $F$ sont donc :
$$D_1=D(-1+i,\,1+\sqrt5)$$
$$D_2=D(2+i,\,2+\sqrt{10})$$
$$D_3=D(1,0)=\{1\}$$
Schéma à tracer dans le plan complexe :

- $D_1$ : disque de centre le point d'affixe $-1+i$ (coordonnées $(-1,1)$) et de rayon $1+\sqrt5\approx3{,}24$ ;
- $D_2$ : disque de centre le point d'affixe $2+i$ (coordonnées $(2,1)$) et de rayon $2+\sqrt{10}\approx5{,}16$ ;
- $D_3$ : disque de rayon nul, c'est-à-dire le seul point d'affixe $1$ ;
- points des valeurs propres à placer : $\mu_1=1$, $\mu_2=1+i$ (coordonnées $(1,1)$), $\mu_3=i$ (coordonnées $(0,1)$).

### Q31 (II.B.2.d)
#### Solution
- $\mu_1=1\in D(1,0)=D_3$ ;
- $|\mu_2-(-1+i)|=|(1+i)-(-1+i)|=|2|=2\le1+\sqrt5$, donc $\mu_2\in D_1$ ;
- $|\mu_3-(-1+i)|=|i-(-1+i)|=|1|=1\le1+\sqrt5$, donc $\mu_3\in D_1$.

Les trois points d'affixes $\mu_1,\mu_2,\mu_3$ appartiennent bien à $D_1\cup D_2\cup D_3$.

### Q32 (II.B.3.a)
#### Solution
$\lambda$ est une valeur propre de $M$ si et seulement s'il existe un vecteur colonne $X\in\mathbb{C}^3$ **non nul** tel que :
$$\boxed{MX=\lambda X}$$

### Q33 (II.B.3.b)
#### Solution
La matrice $M-\lambda I$ s'obtient en retranchant $\lambda$ aux seuls coefficients diagonaux :
$$M-\lambda I=\begin{pmatrix}m_{1,1}-\lambda&m_{1,2}&m_{1,3}\\m_{2,1}&m_{2,2}-\lambda&m_{2,3}\\m_{3,1}&m_{3,2}&m_{3,3}-\lambda\end{pmatrix}$$

### Q34 (II.B.3.c)
#### Solution
Si $\lambda$ est valeur propre de $M$, il existe $X\neq0$ tel que $MX=\lambda X$, c'est-à-dire $(M-\lambda I)X=0$ : la matrice $M-\lambda I$ n'est pas inversible. Par contraposée du théorème d'Hadamard (Q23), $M-\lambda I$ n'est pas à diagonale strictement dominante, donc l'une au moins des trois inégalités strictes est fausse, c'est-à-dire que l'une des trois inégalités suivantes est vraie :
$$|m_{1,1}-\lambda|\le|m_{1,2}|+|m_{1,3}|$$
ou bien :
$$|m_{2,2}-\lambda|\le|m_{2,1}|+|m_{2,3}|$$
ou bien :
$$|m_{3,3}-\lambda|\le|m_{3,1}|+|m_{3,2}|$$

### Q35 (II.B.3.d)
#### Solution
Si $|m_{i,i}-\lambda|\le r_i$ avec $r_i=\sum_{j\neq i}|m_{i,j}|$, alors par définition de $D_i=D(m_{i,i},r_i)$ :
$$\lambda\in D_i$$
D'après Q34, toute valeur propre $\lambda$ de $M$ appartient à l'un au moins des trois disques $D_1,D_2,D_3$ :
$$\boxed{\lambda\in D_1\cup D_2\cup D_3}$$
C'est le **théorème de Gerschgorin**.

## Bilan

- **Problème I (approximations de π)** : la série de Leibniz $\sum\frac{(-1)^n}{2n+1}$ se traite en écrivant $\frac{1}{2k+1}=\int_0^1 t^{2k}dt$ ; la somme géométrique finie donne $S_n=\frac{\pi}{4}+(-1)^n\int_0^1\frac{t^{2n+2}}{1+t^2}dt$, et la minoration $1+t^2\ge1$ sur $[0,1]$ fournit l'encadrement de l'erreur par $\frac{1}{2n+3}$. On en déduit la somme $\frac{\pi}{4}$ et $|4S_n-\pi|\le\frac{4}{2n+3}$ : erreur en $O(1/n)$, d'où $N=1\,999\,999$ pour $10^{-6}$. Le second procédé exploite le DSE $\frac{1}{1+x^2}=\sum(-1)^n x^{2n}$ (rayon $1$) et le théorème d'intégration terme à terme : $\text{Arctan}(x)=\sum(-1)^n\frac{x^{2n+1}}{2n+1}$ sur $]-1,1[$ ; en $x=\frac{\sqrt3}{3}$ (Arctan $=\frac{\pi}{6}$), on obtient $\pi=2\sqrt3\sum\frac{(-1)^n}{(2n+1)3^n}$, erreur géométrique : $N'=10$ suffit, et $T_{10}\approx3{,}1415933$.
- **Problème II (localisation des valeurs propres)** : le théorème d'Hadamard se prouve par contraposée — si $MX=0$ avec $X\neq0$, on choisit l'indice $k$ réalisant le maximum des $|x_i|$, on divise la $k$-ième ligne par $x_k\neq0$ et on applique l'inégalité triangulaire, ce qui contredit la stricte dominance. Gerschgorin en découle aussitôt : si $\lambda$ est valeur propre, $M-\lambda I$ n'est pas inversible, donc pas à diagonale strictement dominante, donc $|m_{i,i}-\lambda|\le r_i$ pour un $i$, c'est-à-dire $\lambda\in D_i$. Sur les exemples : $E$ a pour valeurs propres $0,\frac{1\pm i\sqrt7}{2}$, toutes dans $D(0,2)=D_1\cup D_2\cup D_3$ ; $F$ a pour valeurs propres $1,1+i,i$, qui sont respectivement dans $D_3$, $D_1$ et $D_1$.
- **Méthodes à retenir** : écrire $\frac{1}{an+b}$ comme une intégrale de $t^{an+b-1}$ pour sommer une série alternée ; DSE géométrique puis primitive terme à terme pour Arctan ; pour localiser des valeurs propres, penser Gerschgorin, et Hadamard pour l'inversibilité (preuve par l'indice du max et l'inégalité triangulaire).
- **Limites de la source** : les questions Q24 et Q30 demandent un tracé dans le plan complexe ; le schéma est décrit en texte (centres, rayons, points à placer), aucune figure n'est produite et rien n'est inventé.
