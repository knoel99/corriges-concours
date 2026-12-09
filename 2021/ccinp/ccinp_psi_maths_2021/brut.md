# CCINP PSI — Maths 2021 · Corrigé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

**Rédaction** · mistral-large-4 High · vitesse non renseignée

## Présentation du sujet

Épreuve de Mathématiques du concours CCINP, filière PSI, session 2021 (durée 4 h, calculatrices interdites). Le sujet comporte **un exercice et deux problèmes indépendants**, soit **38 questions** :

- **Exercice (Q1–Q5) — « Étude d'extremums »** : points critiques de $f(x,y)=x^3+y^3-3xy$, comportement de $f$ au voisinage de $(0,0)$, étude de $g(u,v)=f(1+u,1+v)-f(1,1)$ en coordonnées polaires, minoration de $g$ et minimum local en $(1,1)$, existence d'extremums globaux ;
- **Problème 1 (Q6–Q24) — « Étude d'une famille de séries entières »** : pour $\alpha\in\mathbb R$, $f_\alpha(x)=\sum_{n\ge 1}\frac{x^n}{n^\alpha}$ (rayon de convergence, domaine $D_\alpha$, signe, continuité, limite en $1^-$, loi de probabilité de fonction génératrice $\lambda f_\alpha$) ; construction d'un logarithme complexe $S$ (Q14–Q19) ; équivalent de $f_\alpha(x)$ quand $x\to 1^-$ pour $\alpha\in\,]0,1[$, par comparaison série/intégrale et fonction $\Gamma$ d'Euler (Q20–Q24) ;
- **Problème 2 (Q25–Q38) — « Pour tout $C\in M_n(\mathbb C)$, $\det(I_n+C\overline C)\in\mathbb R_+$ »** : cas d'une matrice diagonale, symétrique réelle, réelle (Q25–Q28), puis cas général par produit de matrices par blocs, similitudes, polynôme caractéristique à coefficients réels et structure anti-linéaire $\Omega$ (Q29–Q38).

**Notions mobilisées** : dérivées partielles, points critiques, extremums locaux ; séries entières (règle de d'Alembert, convergence normale, dérivation terme à terme), séries de Riemann et séries alternées ; probabilités discrètes (fonction génératrice, espérance) ; intégrales impropres, fonction $\Gamma$, changement de variable ; comparaison série/intégrale, équivalents ; réduction des endomorphismes symétriques réels ; déterminants par blocs, matrices semblables, polynôme caractéristique ; applications semi-linéaires.

**Gestion du temps** : 4 h pour 38 questions, soit environ 6 minutes par question en moyenne ; les questions courtes et directes (Q1, Q6, Q9, Q14, Q25, Q27, Q30) doivent être enchaînées sans s'arrêter.

**Source** : extraction texte de l'énoncé ; quelques formules mal extraites (barres de conjugaison, exposants, intégrandes) ont été restituées à partir du contexte mathématique, sans ambiguïté (voir la revue) ; l'énoncé ne comporte aucune figure.

## Exercice — Étude d'extremums

On considère la fonction $f:\mathbb R^2\to\mathbb R$ définie par $f(x,y)=x^3+y^3-3xy$.

### Q1
#### Solution
$f$ est de classe $C^1$ sur $\mathbb R^2$ et son gradient est :

$$\nabla f(x,y)=\bigl(3x^2-3y,\;3y^2-3x\bigr)$$

Les points critiques vérifient $\nabla f(x,y)=(0,0)$, ce qui équivaut au système :

$$y=x^2$$
$$x=y^2$$

En substituant : $x=x^4$, soit $x(x^3-1)=0$, donc $x=0$ ou $x=1$ (les racines réelles de $x^3=1$). Les points critiques sont donc :

$$\boxed{(0,0)\quad\text{et}\quad(1,1)}$$

### Q2
#### Solution
Le long de l'axe des abscisses, pour $\varepsilon>0$ :

$$f(-\varepsilon,0)=(-\varepsilon)^3=-\varepsilon^3<0=f(0,0)$$

Le long de la deuxième bissectrice, pour $\varepsilon>0$ :

$$f(\varepsilon,-\varepsilon)=\varepsilon^3-\varepsilon^3+3\varepsilon^2=3\varepsilon^2>0=f(0,0)$$

Ainsi, dans tout voisinage de $(0,0)$, $f$ prend des valeurs strictement inférieures et strictement supérieures à $f(0,0)=0$. Conclusion :

$$\boxed{\text{En }(0,0)\text{, }f\text{ n'admet ni maximum local ni minimum local.}}$$

### Q3
#### Solution
On a $f(1,1)=1+1-3=-1$. Pour tout $(u,v)\in\mathbb R^2$ :

$$f(1+u,1+v)=(1+u)^3+(1+v)^3-3(1+u)(1+v)$$

En développant, les termes constants et linéaires se compensent avec $-f(1,1)=1$ :

$$g(u,v)=3u^2+3v^2-3uv+u^3+v^3$$

$$\boxed{g(u,v)=3u^2+3v^2-3uv+u^3+v^3}$$

En coordonnées polaires $u=r\cos\theta$, $v=r\sin\theta$ :

$$g(r\cos\theta,r\sin\theta)=3r^2\bigl(\cos^2\theta+\sin^2\theta-\cos\theta\sin\theta\bigr)+r^3\bigl(\cos^3\theta+\sin^3\theta\bigr)$$

$$\boxed{g(r\cos\theta,r\sin\theta)=3r^2\bigl(1-\sin\theta\cos\theta\bigr)+r^3\bigl(\cos^3\theta+\sin^3\theta\bigr)}$$

### Q4
#### Solution
Pour tout $\theta\in\mathbb R$, $\sin\theta\cos\theta=\frac12\sin(2\theta)\le\frac12$, donc :

$$1-\sin\theta\cos\theta\ge\frac12$$

D'autre part $\cos^3\theta\ge-1$ et $\sin^3\theta\ge-1$, donc :

$$\cos^3\theta+\sin^3\theta\ge-2$$

Par conséquent, pour tout $(r,\theta)\in\mathbb R_+\times\mathbb R$ :

$$\boxed{g(r\cos\theta,r\sin\theta)\ge\frac{3}{2}r^2-2r^3}$$

Or :

$$\frac{3}{2}r^2-2r^3=r^2\Bigl(\frac32-2r\Bigr)$$

qui est strictement positif dès que $0<r<\frac34$. Ainsi, pour tout $(u,v)$ tel que $0<\sqrt{u^2+v^2}<\frac34$, on a $g(u,v)>0$, c'est-à-dire $f(1+u,1+v)>f(1,1)$. Conclusion :

$$\boxed{\text{La fonction }f\text{ admet en }(1,1)\text{ un minimum local strict, et }f(1,1)=-1.}$$

### Q5
#### Solution
Le long de la première bissectrice :

$$f(t,t)=2t^3-3t^2\xrightarrow[t\to-\infty]{}-\infty$$

Le long de la deuxième bissectrice :

$$f(t,-t)=3t^2\xrightarrow[t\to+\infty]{}+\infty$$

La fonction $f$ n'est donc ni majorée ni minorée sur $\mathbb R^2$ :

$$\boxed{f\text{ n'admet aucun extremum global (ni maximum global ni minimum global).}}$$

(Elle admet seulement un minimum local en $(1,1)$, d'après Q4.)

## Problème 1 — Étude d'une famille de séries entières

Dans tout le problème, $\alpha$ désigne un réel. $D_\alpha$ est l'ensemble des $x\in\mathbb R$ pour lesquels $\sum_{n\ge1}\frac{x^n}{n^\alpha}$ converge, et $f_\alpha(x)=\sum_{n\ge1}\frac{x^n}{n^\alpha}$ sur $D_\alpha$.

## Partie I — Quelques propriétés des fonctions $f_\alpha$

### Q6
#### Solution
Posons $a_n=\frac{1}{n^\alpha}$. La règle de d'Alembert donne :

$$\left|\frac{a_{n+1}x^{n+1}}{a_nx^n}\right|=|x|\left(\frac{n}{n+1}\right)^{\alpha}\xrightarrow[n\to+\infty]{}|x|$$

La série converge absolument si $|x|<1$ et diverge grossièrement si $|x|>1$. Le rayon de convergence est donc :

$$\boxed{R=1\quad\text{pour tout }\alpha\in\mathbb R}$$

### Q7
#### Solution
- Si $|x|<1$ : $\left|\frac{x^n}{n^\alpha}\right|\le|x|^n$ et la série géométrique converge, donc convergence absolue.
- Si $|x|>1$ : $\left|\frac{x^n}{n^\alpha}\right|\to+\infty$, donc divergence grossière.
- En $x=1$ : série de Riemann $\sum\frac{1}{n^\alpha}$, convergente si et seulement si $\alpha>1$.
- En $x=-1$ : série $\sum\frac{(-1)^n}{n^\alpha}$. Si $\alpha\le0$, le terme général ne tend pas vers $0$ (divergence grossière). Si $\alpha>0$, le critère des séries alternées s'applique ($\frac{1}{n^\alpha}$ décroît vers $0$) : convergence.

$$\boxed{D_\alpha=\;]-1,1[\quad\text{si }\alpha\le0}$$
$$\boxed{D_\alpha=[-1,1[\quad\text{si }0<\alpha\le1}$$
$$\boxed{D_\alpha=[-1,1]\quad\text{si }\alpha>1}$$

### Q8
#### Solution
Soit $\alpha>0$ et $x\in D_\alpha$.

Si $x\in\,]0,1[$ : tous les termes $\frac{x^n}{n^\alpha}$ sont positifs et le premier vaut $x>0$, donc :

$$f_\alpha(x)>0$$

Si $x=0$ : $f_\alpha(0)=0$.

Si $x\in[-1,0[$ : posons $t=-x\in\,]0,1]$. Alors $f_\alpha(x)=\sum_{n\ge1}(-1)^n\frac{t^n}{n^\alpha}$ ; la suite $\frac{t^n}{n^\alpha}$ est positive, décroissante (car $t\le1\le\left(\frac{n+1}{n}\right)^\alpha$) et tend vers $0$, donc par le critère des séries alternées la somme est du signe du premier terme $-t<0$ :

$$f_\alpha(x)<0$$

Ainsi, sur $D_\alpha$, $f_\alpha(x)$ est du signe de $x$ :

$$\boxed{f_\alpha(x)>0\quad\text{sur }\,]0,1[}$$
$$\boxed{f_\alpha(0)=0}$$
$$\boxed{f_\alpha(x)<0\quad\text{sur }[-1,0[}$$

### Q9
#### Solution
Sur $]-1,1[$ (série géométrique et ses dérivées) :

$$\boxed{f_0(x)=\sum_{n\ge1}x^n=\frac{x}{1-x}}$$

$$\boxed{f_{-1}(x)=\sum_{n\ge1}nx^n=x\sum_{n\ge1}nx^{n-1}=\frac{x}{(1-x)^2}}$$

$$\boxed{f_1(x)=\sum_{n\ge1}\frac{x^n}{n}=-\ln(1-x)\quad\text{sur }[-1,1[}$$

(pour $f_1$ : primitive de $\sum_{n\ge1}x^{n-1}=\frac{1}{1-x}$ qui s'annule en $0$ ; en $x=-1$, convergence par le critère des séries alternées, avec $f_1(-1)=-\ln 2$).

### Q10
#### Solution
Si $\alpha>1$, $D_\alpha=[-1,1]$ (Q7). Pour $x\in[-1,1]$ :

$$\left|\frac{x^n}{n^\alpha}\right|\le\frac{1}{n^\alpha}$$

et $\sum\frac{1}{n^\alpha}$ converge (Riemann, $\alpha>1$) : la série de fonctions $\sum\frac{x^n}{n^\alpha}$ converge **normalement** sur $[-1,1]$. Ses termes sont continus, donc :

$$\boxed{f_\alpha\text{ est continue sur }D_\alpha=[-1,1].}$$

### Q11
#### Solution
Soit $\alpha\le1$. Pour $x\in\,[0,1[$ et $n\ge1$, $n^\alpha\le n$, donc $\frac{1}{n^\alpha}\ge\frac{1}{n}$, d'où terme à terme :

$$f_\alpha(x)\ge f_1(x)=-\ln(1-x)$$

Comme $-\ln(1-x)\to+\infty$ quand $x\to1^-$, on conclut :

$$\boxed{\lim_{x\to1^-}f_\alpha(x)=+\infty}$$

### Q12
#### Solution
$G_\alpha=\lambda f_\alpha$ est la fonction génératrice d'une variable aléatoire $X_\alpha$ à valeurs dans $\mathbb N^*$, donc $G_\alpha(1)=\sum_{k\ge1}\mathbb P(X_\alpha=k)=1$. Ainsi $\lambda f_\alpha(1)=1$, ce qui exige que $f_\alpha(1)$ soit fini : d'après Q7 et Q11, c'est le cas si et seulement si $\alpha>1$. Dans ce cas :

$$\boxed{\alpha>1}$$
$$\boxed{\lambda=\frac{1}{f_\alpha(1)}}$$

(Les coefficients $\frac{\lambda}{n^\alpha}=\frac{1}{f_\alpha(1)\,n^\alpha}$ sont bien positifs et de somme $1$ : ils définissent une loi de probabilité sur $\mathbb N^*$.)

### Q13
#### Solution
$X_\alpha$ admet une espérance si et seulement si $\sum_{k\ge1}k\,\mathbb P(X_\alpha=k)<+\infty$, c'est-à-dire si et seulement si $G_\alpha'(1^-)$ est finie. Or, pour $x\in\,]0,1[$ :

$$G_\alpha'(x)=\lambda\sum_{n\ge1}\frac{nx^{n-1}}{n^\alpha}=\frac{\lambda}{x}\sum_{n\ge1}\frac{x^n}{n^{\alpha-1}}=\frac{\lambda}{x}f_{\alpha-1}(x)$$

Quand $x\to1^-$ : si $\alpha-1>1$ (soit $\alpha>2$), $f_{\alpha-1}(x)\to f_{\alpha-1}(1)$ fini ; si $1<\alpha\le2$, alors $\alpha-1\le1$ et Q11 donne $f_{\alpha-1}(x)\to+\infty$. Donc :

$$\boxed{X_\alpha\text{ admet une espérance si et seulement si }\alpha>2}$$

Comme $\mathbb E(X_\alpha)=G_\alpha'(1)=\lambda f_{\alpha-1}(1)$ :

$$\boxed{\mathbb E(X_\alpha)=\frac{f_{\alpha-1}(1)}{f_\alpha(1)}}$$

## Partie II — Un logarithme complexe

### Q14
#### Solution
Le développement en série entière de $\ln(1+x)$ au voisinage de $0$, valable pour $x\in\,]-1,1[$, est :

$$\boxed{\ln(1+x)=\sum_{n\ge1}(-1)^{n+1}\frac{x^n}{n}}$$

On définit $S(z)=-\sum_{n\ge1}\frac{(-z)^n}{n}$ lorsque la série converge.

### Q15
#### Solution
$S(z)=\sum_{n\ge1}(-1)^{n+1}\frac{z^n}{n}$ : règle de d'Alembert sur les coefficients $\frac{1}{n}$, comme en Q6 :

$$\boxed{R=1}$$

Pour $x\in\,]-1,1[$ réel, d'après Q14 :

$$S(x)=\sum_{n\ge1}(-1)^{n+1}\frac{x^n}{n}=\ln(1+x)$$

donc :

$$\boxed{\exp(S(x))=1+x\quad\text{pour tout }x\in\,]-1,1[}$$

### Q16
#### Solution
$g(t)=S(tz_0)=\sum_{n\ge1}(-1)^{n-1}\frac{z_0^n}{n}t^n$ est une série entière en $t$, de coefficients $b_n=(-1)^{n-1}\frac{z_0^n}{n}$. Si $z_0=0$, $g=0$ (rayon $+\infty$). Sinon :

$$\frac{|b_n|}{|b_{n+1}|}=\frac{|z_0|^n}{n}\cdot\frac{n+1}{|z_0|^{n+1}}=\frac{1}{|z_0|}\cdot\frac{n+1}{n}\xrightarrow[n\to+\infty]{}\frac{1}{|z_0|}$$

$$\boxed{\text{Le rayon de convergence de }g\text{ est }\frac{1}{|z_0|}>1\ \left(|z_0|<1\right)}$$

### Q17
#### Solution
Le rayon de convergence de $g$ étant strictement supérieur à $1$, $g$ est définie et de classe $C^\infty$ sur $]-\frac{1}{|z_0|},\frac{1}{|z_0|}[$, donc en particulier sur $[0,1]$. La série dérivée converge normalement sur $[0,1]$ (car $|z_0t|\le|z_0|<1$), donc on peut dériver terme à terme :

$$g'(t)=\sum_{n\ge1}(-1)^{n-1}z_0^n t^{n-1}=z_0\sum_{m\ge0}(-z_0t)^m$$

$$\boxed{g'(t)=\frac{z_0}{1+tz_0}\quad\text{pour tout }t\in[0,1]}$$

### Q18
#### Solution
$h=\exp\circ g$ est $C^\infty$ sur $[0,1]$ comme composée de fonctions $C^\infty$. Par dérivation d'une composée, pour tout $t\in[0,1]$ :

$$h'(t)=g'(t)\,e^{g(t)}=g'(t)\,h(t)$$

$$\boxed{h'(t)=\frac{z_0}{1+tz_0}\,h(t)\quad\text{pour tout }t\in[0,1]}$$

### Q19
#### Solution
$h$ vérifie l'équation différentielle linéaire $h'(t)=\frac{z_0}{1+tz_0}h(t)$ sur $[0,1]$, avec $h(0)=\exp(g(0))=\exp(0)=1$. Ses solutions sont $h(t)=C\exp\left(\int_0^t\frac{z_0}{1+sz_0}\,\mathrm{d}s\right)$. Or $\frac{z_0}{1+sz_0}=\frac{\mathrm{d}}{\mathrm{d}s}\ln(1+sz_0)$ et $1+sz_0\ne0$ sur $[0,1]$ (car $|z_0|<1$), donc :

$$h(t)=C\,(1+tz_0)$$

La condition $h(0)=1$ donne $C=1$, d'où $h(t)=1+tz_0$ (unicité par le théorème de Cauchy-Lipschitz). En $t=1$ :

$$\exp(g(1))=h(1)=1+z_0$$

$$\boxed{\exp(S(z_0))=z_0+1}$$

## Partie III — Un équivalent de $f_\alpha(x)$ quand $x\to1^-$, dans le cas $\alpha\in\,]0,1[$

Dans toute cette partie, $\alpha\in\,]0,1[$ et $I(x)=\int_0^{+\infty}\frac{x^t}{t^\alpha}\,\mathrm{d}t$ pour $x\in\,]0,1[$.

### Q20
#### Solution
On coupe l'intégrale en $\int_0^1+\int_1^{+\infty}$.

Au voisinage de $0$ : pour $t\in\,]0,1]$, $0<x^t\le1$, donc $\frac{x^t}{t^\alpha}\le\frac{1}{t^\alpha}$ et $\int_0^1\frac{\mathrm{d}t}{t^\alpha}=\frac{1}{1-\alpha}<+\infty$ car $\alpha<1$ : convergence.

Au voisinage de $+\infty$ : $x^t=e^{t\ln x}$ avec $\ln x<0$, donc $x^t$ décroît exponentiellement et $\frac{x^t}{t^\alpha}=o\left(\frac{1}{t^2}\right)$ : convergence.

$$\boxed{\text{Pour tout }x\in\,]0,1[\text{, l'intégrale }I(x)\text{ converge.}}$$

### Q21
#### Solution
Changement de variable $u=-t\ln x$ (donc $t=\frac{u}{-\ln x}$, $\mathrm{d}t=\frac{\mathrm{d}u}{-\ln x}$, $x^t=e^{-u}$) :

$$I(x)=\int_0^{+\infty}e^{-u}\left(\frac{u}{-\ln x}\right)^{-\alpha}\frac{\mathrm{d}u}{-\ln x}=(-\ln x)^{\alpha-1}\int_0^{+\infty}u^{-\alpha}e^{-u}\,\mathrm{d}u$$

L'intégrale restante est $\Gamma(1-\alpha)$ (définition de la fonction $\Gamma$ en $s=1-\alpha>0$) :

$$\boxed{I(x)=\Gamma(1-\alpha)\,(-\ln x)^{\alpha-1}}$$

c'est-à-dire $I(x)=\frac{\Gamma(1-\alpha)}{(-\ln x)^{1-\alpha}}$ (écriture équivalente).

### Q22
#### Solution
Posons $\varphi(t)=\frac{x^t}{t^\alpha}$ sur $\mathbb R_+^*$ (avec $x\in\,]0,1[$ fixé). Alors :

$$\varphi'(t)=\frac{x^t\ln x\cdot t^\alpha-\alpha t^{\alpha-1}x^t}{t^{2\alpha}}=x^t t^{-\alpha-1}\bigl(t\ln x-\alpha\bigr)$$

Comme $x<1$ ($\ln x<0$), $t>0$ et $\alpha>0$, on a $t\ln x-\alpha<0$, donc $\varphi'(t)<0$ :

$$\boxed{\varphi\text{ est strictement décroissante sur }\mathbb R_+^*.}$$

### Q23
#### Solution
$\varphi:t\mapsto\frac{x^t}{t^\alpha}$ est positive et décroissante sur $\mathbb R_+^*$. Pour $n\ge1$ et $t\in[n,n+1]$ : $\varphi(n+1)\le\varphi(t)\le\varphi(n)$, donc par croissance de l'intégrale :

$$\int_n^{n+1}\varphi(t)\,\mathrm{d}t\le\varphi(n)$$

et pour $t\in[n-1,n]$ : $\varphi(n)\le\varphi(t)$, donc :

$$\varphi(n)\le\int_{n-1}^{n}\varphi(t)\,\mathrm{d}t$$

En sommant pour $n=1,\dots,N$ et en faisant tendre $N\to+\infty$ (tous les termes sont positifs) :

$$\int_1^{+\infty}\frac{x^t}{t^\alpha}\,\mathrm{d}t\le\sum_{n\ge1}\frac{x^n}{n^\alpha}\le\int_0^{+\infty}\frac{x^t}{t^\alpha}\,\mathrm{d}t$$

$$\int_1^{+\infty}\frac{x^t}{t^\alpha}\,\mathrm{d}t\le f_\alpha(x)$$

$$\boxed{f_\alpha(x)\le I(x)}$$

### Q24
#### Solution
D'après Q23 et Q21, pour $x\in\,]0,1[$ :

$$f_\alpha(x)\le I(x)=\Gamma(1-\alpha)(-\ln x)^{\alpha-1}$$

et, en minorant l'intégrale de gauche par $I(x)$ moins l'intégrale sur $[0,1]$ :

$$f_\alpha(x)\ge I(x)-\int_0^1\frac{x^t}{t^\alpha}\,\mathrm{d}t\ge I(x)-\int_0^1\frac{\mathrm{d}t}{t^\alpha}=I(x)-\frac{1}{1-\alpha}$$

Quand $x\to1^-$, $-\ln x\to0^+$ et $\alpha-1<0$, donc $I(x)\to+\infty$ ; le terme $\frac{1}{1-\alpha}$ est négligeable devant $I(x)$, d'où $f_\alpha(x)\sim I(x)$. Enfin $-\ln x\sim1-x$ quand $x\to1$. Conclusion :

$$\boxed{f_\alpha(x)\sim\Gamma(1-\alpha)\,(1-x)^{\alpha-1}\quad\text{quand }x\to1^-}$$

c'est-à-dire $f_\alpha(x)\sim\frac{\Gamma(1-\alpha)}{(1-x)^{1-\alpha}}$ (écriture équivalente).

## Problème 2 — Pour tout $C\in M_n(\mathbb C)$, $\det(I_n+C\overline C)\in\mathbb R_+$

Dans ce problème, $n\ge1$ est fixé. $\chi_M=\det(XI_n-M)$ désigne le polynôme caractéristique, $\mathrm{Sp}(M)$ l'ensemble des valeurs propres complexes. Les produits matriciels par blocs sont autorisés.

## Partie I — Trois cas particuliers

### Q25
#### Solution
Si $C=\mathrm{diag}(c_1,\dots,c_n)$, alors $\overline C=\mathrm{diag}(\overline{c_1},\dots,\overline{c_n})$ et $C\overline C=\mathrm{diag}(|c_1|^2,\dots,|c_n|^2)$. Donc $I_n+C\overline C=\mathrm{diag}(1+|c_1|^2,\dots,1+|c_n|^2)$, d'où :

$$\det(I_n+C\overline C)=\prod_{k=1}^n(1+|c_k|^2)$$

Chaque facteur est réel et $\ge1$, donc :

$$\boxed{\det(I_n+C\overline C)\in\mathbb R}$$

$$\boxed{\det(I_n+C\overline C)\ge1}$$

avec égalité si et seulement si $C=0_{n,n}$.

### Q26
#### Solution
$C\in M_n(\mathbb R)$ symétrique, donc diagonalisable dans une base orthonormée : il existe $P\in O_n(\mathbb R)$ et $D=\mathrm{diag}(\lambda_1,\dots,\lambda_n)$ avec $\lambda_k\in\mathbb R$ tels que $C=PDP^{-1}$. Alors $C^2=PD^2P^{-1}$ et :

$$I_n+C^2=P\,(I_n+D^2)\,P^{-1}\quad\text{avec}\quad I_n+D^2=\mathrm{diag}(1+\lambda_1^2,\dots,1+\lambda_n^2)$$

Donc :

$$\det(I_n+C^2)=\prod_{k=1}^n(1+\lambda_k^2)$$

$$\boxed{\det(I_n+C^2)\ge1}$$

avec égalité si et seulement si tous les $\lambda_k$ sont nuls, c'est-à-dire $C=0_{n,n}$.

### Q27
#### Solution
Montrons par récurrence sur $n$ que $\det(\overline A)=\overline{\det A}$ pour tout $A\in M_n(\mathbb C)$.

Initialisation ($n=1$) : $\det([a])=a$ et $\det([\overline a])=\overline a$.

Hérédité : en développant $\det(\overline A)$ par rapport à la première ligne :

$$\det(\overline A)=\sum_{j=1}^{n}(-1)^{1+j}\overline{a_{1j}}\det\bigl((\overline A)_{1j}\bigr)$$

Par hypothèse de récurrence, $\det((\overline A)_{1j})=\det(\overline{A_{1j}})=\overline{\det(A_{1j})}$, donc :

$$\det(\overline A)=\sum_{j=1}^{n}(-1)^{1+j}\overline{a_{1j}\det(A_{1j})}$$

$$\sum_{j=1}^{n}(-1)^{1+j}\overline{a_{1j}\det(A_{1j})}=\overline{\sum_{j=1}^{n}(-1)^{1+j}a_{1j}\det(A_{1j})}$$

$$\boxed{\det(\overline A)=\overline{\det A}}$$

### Q28
#### Solution
$C$ réelle. Les matrices $C-iI_n$ et $C+iI_n$ commutent et :

$$(C-iI_n)(C+iI_n)=C^2+I_n$$

donc $\det(I_n+C^2)=\det(C-iI_n)\,\det(C+iI_n)$. Comme $C$ est réelle, $C+iI_n=\overline{C-iI_n}$, et Q27 donne $\det(C+iI_n)=\overline{\det(C-iI_n)}$. Ainsi :

$$\det(I_n+C^2)=\det(C-iI_n)\,\det(C+iI_n)$$

$$\det(C+iI_n)=\overline{\det(C-iI_n)}$$

$$\boxed{\det(I_n+C^2)=\bigl|\det(C-iI_n)\bigr|^2}$$

qui est bien un élément de $\mathbb R_+$.

Ce déterminant est nul si et seulement si $\det(C-iI_n)=0$, c'est-à-dire si et seulement si $i$ est valeur propre de $C$ (car $\chi_C(i)=\det(iI_n-C)=(-1)^n\det(C-iI_n)$) :

$$\boxed{\det(I_n+C^2)=0\iff i\in\mathrm{Sp}(C)}$$

## Partie II — Le cas général

### Q29
#### Solution
Par produit par blocs (les blocs commutent assez pour que le produit soit licite) :

$$\begin{pmatrix}I_n & -C\\ \overline C & I_n\end{pmatrix}\begin{pmatrix}I_n & 0\\ -\overline C & I_n\end{pmatrix}=\begin{pmatrix}I_n+C\overline C & -C\\ 0 & I_n\end{pmatrix}$$

Le déterminant du produit vaut le produit des déterminants. Le second facteur est triangulaire par blocs de diagonale $I_n,I_n$, donc de déterminant $1$. Le produit est triangulaire par blocs de diagonale $I_n+C\overline C$, $I_n$, donc de déterminant $\det(I_n+C\overline C)$. Avec $C_0=\begin{pmatrix}I_n & -C\\ \overline C & I_n\end{pmatrix}$ :

$$\boxed{\det(I_n+C\overline C)=\det(C_0)}$$

### Q30
#### Solution
$\phi(e_1)=re_1+te_2$ et $\phi(e_2)=se_1+ue_2$. Dans la base $(e_2,e_1)$, les coordonnées de $\phi(e_2)=ue_2+se_1$ sont $(u,s)$ et celles de $\phi(e_1)=te_2+re_1$ sont $(t,r)$. La matrice de $\phi$ dans la base $(e_2,e_1)$ est donc :

$$\boxed{\begin{pmatrix}u & t\\ s & r\end{pmatrix}}$$

### Q31
#### Solution
Soit $P=\begin{pmatrix}0 & I_n\\ I_n & 0\end{pmatrix}$ (matrice de permutation par blocs, $P^2=I_{2n}$). Alors :

$$P\begin{pmatrix}R & S\\ T & U\end{pmatrix}P^{-1}=\begin{pmatrix}U & T\\ S & R\end{pmatrix}$$

ce qui prouve la première similitude. Soit $Q=\begin{pmatrix}I_n & 0\\ 0 & -I_n\end{pmatrix}$ ($Q^2=I_{2n}$). Alors :

$$Q\begin{pmatrix}R & S\\ T & U\end{pmatrix}Q^{-1}=\begin{pmatrix}R & -S\\ -T & U\end{pmatrix}$$

ce qui prouve la seconde similitude :

$$\boxed{\begin{pmatrix}R & S\\ T & U\end{pmatrix}\sim\begin{pmatrix}U & T\\ S & R\end{pmatrix}}$$

$$\boxed{\begin{pmatrix}R & S\\ T & U\end{pmatrix}\sim\begin{pmatrix}R & -S\\ -T & U\end{pmatrix}}$$

### Q32
#### Solution
Par définition $\chi_{C_0}(X)=\det(XI_{2n}-C_0)$. En passant au conjugué (Q27) :

$$\overline{\chi_{C_0}(X)}=\det\bigl(XI_{2n}-\overline{C_0}\bigr)=\chi_{\overline{C_0}}(X)$$

Or $\overline{C_0}=\begin{pmatrix}I_n & -\overline C\\ C & I_n\end{pmatrix}$. D'après Q31, $C_0=\begin{pmatrix}I_n & -C\\ \overline C & I_n\end{pmatrix}$ est semblable à $\begin{pmatrix}I_n & \overline C\\ -C & I_n\end{pmatrix}$ (échange des blocs), elle-même semblable à $\begin{pmatrix}I_n & -\overline C\\ C & I_n\end{pmatrix}=\overline{C_0}$ (changement de signe des blocs hors diagonale). Donc $C_0$ et $\overline{C_0}$ sont semblables, d'où $\chi_{C_0}=\chi_{\overline{C_0}}=\overline{\chi_{C_0}}$ :

$$\boxed{\chi_{C_0}\text{ est à coefficients réels.}}$$

On écrit désormais les vecteurs de $M_{2n,1}(\mathbb C)$ sous la forme $\begin{pmatrix}X\\ Y\end{pmatrix}$ avec $X,Y\in M_{n,1}(\mathbb C)$, et on considère $\Omega:M_{2n,1}(\mathbb C)\to M_{2n,1}(\mathbb C)$ définie par :

$$\Omega\begin{pmatrix}X\\ Y\end{pmatrix}=\begin{pmatrix}-\overline Y\\ \overline X\end{pmatrix}$$

### Q33
#### Solution
Soient $\begin{pmatrix}X\\ Y\end{pmatrix}\in M_{2n,1}(\mathbb C)$ et $\lambda\in\mathbb C$.

**a)** D'une part :

$$C_0\,\Omega\begin{pmatrix}X\\ Y\end{pmatrix}=\begin{pmatrix}I_n & -C\\ \overline C & I_n\end{pmatrix}\begin{pmatrix}-\overline Y\\ \overline X\end{pmatrix}=\begin{pmatrix}-\overline Y-C\overline X\\ -\overline C\,\overline Y+\overline X\end{pmatrix}$$

D'autre part :

$$\Omega\,C_0\begin{pmatrix}X\\ Y\end{pmatrix}=\Omega\begin{pmatrix}X-CY\\ \overline C X+Y\end{pmatrix}=\begin{pmatrix}-\overline{\overline C X+Y}\\ \overline{X-CY}\end{pmatrix}=\begin{pmatrix}-C\overline X-\overline Y\\ \overline X-\overline C\,\overline Y\end{pmatrix}$$

Les deux expressions sont égales :

$$C_0\circ\Omega=\Omega\circ C_0$$

**b)** :

$$\Omega\bigl(\Omega\begin{pmatrix}X\\ Y\end{pmatrix}\bigr)=\Omega\begin{pmatrix}-\overline Y\\ \overline X\end{pmatrix}=\begin{pmatrix}-X\\ -Y\end{pmatrix}$$

$$\boxed{\Omega\circ\Omega=-\mathrm{id}_{M_{2n,1}(\mathbb C)}}$$

**c)** :

$$\Omega\Bigl(\lambda\begin{pmatrix}X\\ Y\end{pmatrix}\Bigr)=\Omega\begin{pmatrix}\lambda X\\ \lambda Y\end{pmatrix}=\begin{pmatrix}-\overline{\lambda Y}\\ \overline{\lambda X}\end{pmatrix}=\overline\lambda\begin{pmatrix}-\overline Y\\ \overline X\end{pmatrix}$$

$$\boxed{\Omega\bigl(\lambda v\bigr)=\overline\lambda\,\Omega(v)}$$

### Q34
#### Solution
Soit $v=\begin{pmatrix}X\\ Y\end{pmatrix}\ne0$. Supposons $av+b\,\Omega(v)=0$ avec $a,b\in\mathbb C$. En appliquant $\Omega$ et en utilisant Q33b,c :

$$\overline a\,\Omega(v)-\overline b\,v=0$$

Le système $\begin{cases}av+b\,\Omega(v)=0\\ -\overline b\,v+\overline a\,\Omega(v)=0\end{cases}$ a pour déterminant (en $v,\Omega(v)$) $a\overline a+b\overline b=|a|^2+|b|^2$. S'il était non nul, on pourrait exprimer $v$ combinaison de $av+b\Omega(v)$ et $-\overline b v+\overline a\Omega(v)$, donc $v=0$, contradiction. Donc $a=b=0$ :

$$\boxed{\text{La famille }(v,\Omega(v))\text{ est libre.}}$$

De plus $\Omega(v)\in\mathrm{Vect}(v,\Omega(v))$ et $\Omega(\Omega(v))=-v\in\mathrm{Vect}(v,\Omega(v))$, donc :

$$\boxed{\mathrm{Vect}(v,\Omega(v))\text{ est stable par }\Omega.}$$

### Q35
#### Solution
Soit $E$ stable par $\Omega$ et $v\notin E$. Soit $w\in E\cap\mathrm{Vect}(v,\Omega(v))$ : $w=av+b\,\Omega(v)$. Comme $E$ est stable par $\Omega$ et $\Omega$ est anti-linéaire (Q33c) avec $\Omega^2=-\mathrm{id}$ :

$$\Omega(w)=\overline a\,\Omega(v)-\overline b\,v\in E$$

Les vecteurs $w$ et $\Omega(w)$ de $E$ s'écrivent dans la base libre $(v,\Omega(v))$ (Q34) avec le déterminant $|a|^2+|b|^2$. Si $(a,b)\ne(0,0)$, on en déduit $v\in E$, contradiction avec $v\notin E$. Donc $a=b=0$ et $w=0$ :

$$\boxed{E\cap\mathrm{Vect}(v,\Omega(v))=\{0\}}$$

### Q36
#### Solution
Soit $\lambda\in\mathrm{Sp}(C_0)$ et $v\in F_\lambda=\ker\bigl((\lambda I_{2n}-C_0)^{\alpha_\lambda}\bigr)$. Montrons par récurrence sur $k$ que $(\lambda I_{2n}-C_0)^k\Omega(v)=\Omega\bigl((\overline\lambda I_{2n}-C_0)^k v\bigr)$. Pour $k=1$, avec Q33a,c :

$$(\lambda I_{2n}-C_0)\Omega(v)=\Omega\bigl((\overline\lambda I_{2n}-C_0)v\bigr)$$

ce qui se propage aux puissances. Pour $k=\alpha_\lambda$, comme $v\in F_\lambda$ :

$$(\overline\lambda I_{2n}-C_0)^{\alpha_\lambda}\Omega(v)=\Omega\bigl((\lambda I_{2n}-C_0)^{\alpha_\lambda}v\bigr)=0$$

donc $\Omega(v)\in F_{\overline\lambda}$. Comme $\Omega$ est bijective ($\Omega^2=-\mathrm{id}$), $\Omega(F_\lambda)=F_{\overline\lambda}$. En particulier, si $\lambda\in\mathbb R$ :

$$\boxed{\Omega(F_\lambda)=F_{\overline\lambda}}$$

En particulier, si $\lambda\in\mathbb R$ :

$$\boxed{\Omega(F_\lambda)=F_\lambda}$$

### Q37
#### Solution
Soit $\lambda\in\mathrm{Sp}(C_0)\cap\mathbb R$. D'après Q36, $F_\lambda$ est stable par $\Omega$, et la restriction de $\Omega$ à $F_\lambda$ vérifie encore $\Omega^2=-\mathrm{id}$ et $\Omega(\mu v)=\overline\mu\,\Omega(v)$. Montrons que $\dim F_\lambda$ est pair, par récurrence sur $d=\dim F_\lambda$.

Si $d=1$, soit $e$ une base de $F_\lambda$ : $\Omega(e)=\mu e$ avec $\mu\in\mathbb C$, et $\Omega^2(e)=\Omega(\mu e)=|\mu|^2e=-e$, impossible. Donc $d\ne1$. Si $d\ge2$, prenons $v\ne0$ dans $F_\lambda$ : d'après Q34, $W=\mathrm{Vect}(v,\Omega(v))$ est de dimension $2$ et stable par $\Omega$. Le quotient $F_\lambda/W$ hérite d'une application anti-linéaire $\overline\Omega$ vérifiant $\overline\Omega^2=-\mathrm{id}$, donc par hypothèse de récurrence $\dim(F_\lambda/W)$ est pair, et :

$$\boxed{\dim F_\lambda=2+\dim(F_\lambda/W)\ \text{est pair.}}$$

### Q38
#### Solution
On écrit $\chi_{C_0}=\prod_{\lambda\in\mathrm{Sp}(C_0)}(X-\lambda)^{\alpha_\lambda}$. Comme $\chi_{C_0}$ est à coefficients réels (Q32), ses racines non réelles vont par paires conjuguées avec la même multiplicité : $\alpha_{\overline\lambda}=\alpha_\lambda$. De plus, pour $\lambda\in\mathbb R$, $\alpha_\lambda$ est pair (Q37, sachant que l'énoncé admet $\dim F_\lambda=\alpha_\lambda$).

Le degré de $\chi_{C_0}$ est $2n$ (pair), donc $\det(C_0)=(-1)^{2n}\chi_{C_0}(0)=\chi_{C_0}(0)$.

$$\det(C_0)=\prod_{\lambda\in\mathrm{Sp}(C_0)}(-\lambda)^{\alpha_\lambda}$$

- si $\lambda\notin\mathbb R$, le couple $(\lambda,\overline\lambda)$ contribue $(-\lambda)^{\alpha_\lambda}(-\overline\lambda)^{\alpha_\lambda}=|\lambda|^{2\alpha_\lambda}>0$ ;
- si $\lambda\in\mathbb R$, $\alpha_\lambda$ est pair donc $(-\lambda)^{\alpha_\lambda}=\lambda^{\alpha_\lambda}\ge0$.

Ainsi :

$$\boxed{\det(C_0)\in\mathbb R_+}$$

et, d'après Q29 :

$$\boxed{\det(I_n+C\overline C)\in\mathbb R_+\quad\text{pour tout }C\in M_n(\mathbb C)}$$

## Bilan

- **Exercice** : points critiques de $f(x,y)=x^3+y^3-3xy$ : $(0,0)$ et $(1,1)$ ; en $(0,0)$, $f(-\varepsilon,0)<0$ et $f(\varepsilon,-\varepsilon)>0$ : ni max ni min local. En $(1,1)$, $g(u,v)=3u^2+3v^2-3uv+u^3+v^3$ et en polaires $g\ge\frac32r^2-2r^3=r^2(\frac32-2r)>0$ pour $0<r<\frac34$ : minimum local strict en $(1,1)$. $f$ n'est ni majorée ($f(t,-t)=3t^2$) ni minorée ($f(t,t)\to-\infty$) : pas d'extremum global.
- **Problème 1, partie I** : rayon commun $R=1$ (d'Alembert) ; $D_\alpha=\,]-1,1[$ ($\alpha\le0$), $[-1,1[$ ($0<\alpha\le1$), $[-1,1]$ ($\alpha>1$) ; signe de $f_\alpha$ = signe de $x$ ; $f_0=\frac{x}{1-x}$, $f_{-1}=\frac{x}{(1-x)^2}$, $f_1=-\ln(1-x)$ ; convergence normale sur $[-1,1]$ si $\alpha>1$ (continuité) ; $\lim_{x\to1^-}f_\alpha=+\infty$ si $\alpha\le1$ (comparaison à $f_1$) ; $G_\alpha=\lambda f_\alpha$ fonction génératrice impose $\alpha>1$, $\lambda=1/f_\alpha(1)$ ; espérance finie ssi $\alpha>2$, et $\mathbb E(X_\alpha)=f_{\alpha-1}(1)/f_\alpha(1)$.
- **Problème 1, partie II** : $S(z)=-\sum\frac{(-z)^n}{n}$ a pour rayon $1$ et $\exp(S(x))=1+x$ sur $\,]-1,1[$ ; pour $|z_0|<1$, $g(t)=S(tz_0)$ a un rayon $>1$, est $C^\infty$ sur $[0,1]$, avec $g'(t)=\frac{z_0}{1+tz_0}$ ; $h=\exp\circ g$ vérifie $h'=\frac{z_0}{1+tz_0}h$, $h(0)=1$, donc $h(t)=1+tz_0$ et $\exp(S(z_0))=1+z_0$.
- **Problème 1, partie III** : $I(x)=\int_0^{+\infty}\frac{x^t}{t^\alpha}\mathrm{d}t$ converge pour $\alpha\in\,]0,1[$ et vaut $\Gamma(1-\alpha)(-\ln x)^{\alpha-1}$ ; $\varphi:t\mapsto\frac{x^t}{t^\alpha}$ est décroissante, d'où $\int_1^{+\infty}\frac{x^t}{t^\alpha}\mathrm{d}t\le f_\alpha(x)\le I(x)$ ; d'où $f_\alpha(x)\sim\frac{\Gamma(1-\alpha)}{(1-x)^{1-\alpha}}$ quand $x\to1^-$.
- **Problème 2** : cas diagonal $\det(I+C\overline C)=\prod(1+|c_k|^2)\ge1$ ; cas symétrique réel par réduction orthogonale ; $\det\overline A=\overline{\det A}$ (récurrence) ; cas réel : $\det(I+C^2)=|\det(C-iI_n)|^2$ ; cas général par blocs : $\det(I_n+C\overline C)=\det(C_0)$ avec $C_0=\begin{pmatrix}I_n & -C\\ \overline C & I_n\end{pmatrix}$, similitudes de Q31 donnant $\chi_{C_0}\in\mathbb R[X]$, et $\Omega\begin{pmatrix}X\\ Y\end{pmatrix}=\begin{pmatrix}-\overline Y\\ \overline X\end{pmatrix}$ anti-linéaire, $\Omega^2=-\mathrm{id}$, commutant à $C_0$, d'où $\Omega(F_\lambda)=F_{\overline\lambda}$, $\dim F_\lambda$ pair pour $\lambda$ réel, et finalement $\det(C_0)=\prod(-\lambda)^{\alpha_\lambda}\in\mathbb R_+$.
- **Limites** : l'extraction texte de l'énoncé comportait quelques formules dégradées (barres de conjugaison, exposants, intégrandes) ; elles ont été restituées par le contexte (voir la revue). Aucune figure dans l'énoncé ; aucune valeur numérique hors énoncé n'a été inventée.
