# CCINP MP — Mathématiques 1 2016 · Corrigé guidé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | mistral-large-4 | high · vitesse non renseignée | non renseignée | — |

## Présentation du sujet

Deux exercices et un problème, 26 questions. **Exercice I** : l'ED $x^2y''+(x^2-x)y'+2y=0$ n'a pas de solution non nulle développable en série entière (injection, récurrence). **Exercice II** : famille sommable $2^{-(i+j)}$ (somme $4$), loi conjointe géométrique, lois marginales et indépendance. **Problème** : fonction Digamma $\psi=\Gamma'/\Gamma$ — intégrabilité de $e^{-t}t^{x-1}$, convergence dominée avec $f_n=(1-t/n)^n$, formule de Gauss, formule de Weierstrass, série de $\psi$, $\psi(1)=-\gamma$, caractérisation par trois conditions, et urne de Pólya (loi de $Y$, espérance via Digamma). Questions les plus accessibles : II.1, II.2, III.1, III.2, III.4, III.7.a. Durée : 40 min par exercice, le reste pour le problème.

*Remarque sur l'énoncé* : l'extraction donne $P(X=i,Y=j)=2^{-(i+j+3)}$ en II.2 (somme $1/2$) ; la loi cohérente est $2^{-(i+j+2)}$ (somme $1$). Coquille d'énoncé signalée comme invité par le N.B.

---

# EXERCICE I — Équation différentielle et série entière

### I.1

> [!INDICATION]
> Injecter $y=\sum a_nx^n$ dans (E), identifier les coefficients : $a_0=0$, $a_1=0$, puis une récurrence pour $n\ge2$.

> [!METHODE]
> Pour une ED linéaire à coefficients polynomiaux, l'injection d'une série entière donne une récurrence sur les $a_n$ ; les conditions initiales $a_0=a_1=0$ entraînent ici tous les coefficients nuls.

> [!PIEGE]
> Bien réécrire $x^2y'=\sum_{n\ge2}(n-1)a_{n-1}x^n$ (décalage d'indice) avant d'identifier.

#### Solution

$(n^2-2n+2)a_n+(n-1)a_{n-1}=0$ pour $n\ge2$, avec $a_1=0$ : tous les $a_n$ sont nuls. Seule la fonction nulle est développable en série entière.

---

# EXERCICE II — Famille sommable et loi conjointe

### II.1

> [!INDICATION]
> Famille positive factorisée : théorème de Fubini discret avec deux séries géométriques.

> [!METHODE]
> Pour une famille double positive, $\sum_{(i,j)}u_iv_j=\left(\sum_i u_i\right)\left(\sum_j v_j\right)$ ; ici $u_i=v_i=2^{-i}$, somme $2$ chacune.

#### Solution

$\sum_{(i,j)}2^{-(i+j)}=\left(\sum 2^{-i}\right)^2=2^2=4$.

### II.2.a

> [!INDICATION]
> Vérifier que la somme sur $\mathbb N^2$ vaut $1$. (Coquille d'énoncé : avec $2^{-(i+j+3)}$ la somme vaut $1/2$ ; la loi cohérente est $2^{-(i+j+2)}$.)

> [!PIEGE]
> Une loi conjointe doit sommer à $1$ : c'est ce contrôle qui détecte la coquille d'énoncé (le N.B. du sujet invite à la signaler).

#### Solution

$\sum_{i,j}2^{-(i+j+2)}=2^{-2}\cdot4=1$ : c'est une loi.

### II.2.b

> [!INDICATION]
> Sommer la loi conjointe sur $j$ : série géométrique. Symétrie des rôles de $i$ et $j$.

#### Solution

$P(X=i)=2^{-i-2}\sum_j2^{-j}=2^{-(i+1)}$ ; idem pour $Y$. Même loi géométrique de paramètre $1/2$.

### II.2.c

> [!INDICATION]
> Comparer $P(X=i,Y=j)$ et $P(X=i)P(Y=j)$ : l'indépendance se lit directement sur la forme factorisée de la loi conjointe.

> [!METHODE]
> Deux variables discrètes sont indépendantes ssi $P(X=i,Y=j)=P(X=i)P(Y=j)$ pour tout $(i,j)$.

#### Solution

$2^{-(i+j+2)}=2^{-(i+1)}2^{-(j+1)}$ : X et Y sont indépendantes.

---

# PROBLÈME — Fonction Digamma

## Partie préliminaire

### III.1.a

> [!INDICATION]
> Équivalents en $0$ ($t^{x-1}$, intégrable car $x-1>-1$) et en $+\infty$ (l'exponentielle domine).

> [!METHODE]
> En $+\infty$, pour tout $\alpha$, $t^\alpha e^{-t}=O(e^{-t/2})$ : l'exponentielle l'emporte sur toute puissance.

#### Solution

Intégrable sur $]0,+\infty[$.

### III.1.b

> [!INDICATION]
> Intégrande strictement positive.

#### Solution

$\Gamma(x)>0$.

### III.1.c

> [!INDICATION]
> Dérivation sous le signe somme sur tout $[a,b]\subset\,]0,+\infty[$ ; dominer $e^{-t}t^{x-1}\ln t$.

> [!METHODE]
> Le logarithme est « absorbé » par les puissances : $|t^{x-1}\ln t|\le C_a t^{a/2}$ en $0$ et $\le C e^{t/2}$ en $+\infty$.

#### Solution

$\Gamma'(x)=\int_0^{+\infty}e^{-t}t^{x-1}\ln t\,dt$.

### III.2.a

> [!INDICATION]
> $u_n=\ln\frac{n}{n-1}-\frac1n$ ; développement limité de $\ln(1+u)$ pour obtenir $u_n=O(n^{-2})$.

> [!METHODE]
> $\ln(1+u)=u-\frac{u^2}2+O(u^3)$ avec $u=\frac1{n-1}$, et $\frac1n=\frac1{n-1}-\frac1{(n-1)^2}+O(n^{-3})$.

#### Solution

$u_n=\frac1{2(n-1)^2}+O(n^{-3})$ : $\sum u_n$ converge absolument (Riemann $\zeta(2)$).

### III.2.b

> [!INDICATION]
> Écrire $\frac1k-\ln\frac{k}{k-1}=-u_k$ et sommer de $2$ à $n$ : $H_n-\ln n=1-\sum_{k=2}^n u_k$.

#### Solution

$H_n-\ln n\to1-\sum_{k\ge2}u_k=\gamma$.

## Expression de la fonction Digamma à l'aide d'une série

### III.3.a

> [!INDICATION]
> Étudier $g(x)=\ln(1-x)+x$ (signe de $g'$), ou utiliser la concavité de $\ln$. Appliquer à $u=t/n$ : $(1-t/n)^n\le e^{-t}$.

#### Solution

$\ln(1-x)\le-x$ pour $x<1$ ; d'où $0\le f_n(t)\le e^{-t}t^{x-1}$ sur $]0,n]$.

### III.3.b

> [!INDICATION]
> Limite simple $(1-t/n)^n\to e^{-t}$ (par le logarithme, comme en III.3.a), domination par $e^{-t}t^{x-1}$ intégrable : convergence dominée.

> [!METHODE]
> $(1-\frac tn)^n=e^{n\ln(1-t/n)}$ et $n\ln(1-t/n)\to-t$ : c'est la limite classique de la suite $(1+t/n)^n$.

#### Solution

$\Gamma(x)=\lim\limits_{n\to+\infty}\int_0^n(1-\frac tn)^nt^{x-1}dt$.

### III.4.a

> [!INDICATION]
> Intégration par parties avec $u^{x-1}du=\frac{d(u^x)}x$.

#### Solution

$I_n(x)=\frac nx\,I_{n-1}(x+1)$.

### III.4.b

> [!INDICATION]
> Récurrence avec $I_0(x)=1/x$.

#### Solution

$I_n(x)=\frac{n!}{\prod\limits_{k=0}^n(x+k)}$.

### III.4.c

> [!INDICATION]
> Changement $u=t/n$ dans $I_n(x)$ pour relier $I_n$ à l'intégrale de III.3.b.

> [!METHODE]
> $I_n(x)=\int_0^1(1-u)^nu^{x-1}du=n^{-x}\int_0^n(1-t/n)^nt^{x-1}dt$ : c'est ce lien qui fait passer de $I_n$ à $\Gamma$.

#### Solution

$\Gamma(x)=\lim\limits_{n\to+\infty}\frac{n!\,n^x}{\prod_{k=0}^n(x+k)}$ (formule de Gauss).

### III.5

> [!INDICATION]
> Partir de III.4.c, écrire $n^{-x}=e^{-x\ln n}$, remplacer $\ln n$ par $H_n-\gamma+o(1)$ (III.2.b), et $e^{-xH_n}=\prod e^{-x/k}$.

> [!METHODE]
> C'est le passage « formule de Gauss → formule de Weierstrass » : $\frac1{\Gamma(x)}=xe^{\gamma x}\prod_{k\ge1}(1+\frac xk)e^{-x/k}$.

#### Solution

$\frac1{\Gamma(x)}=x e^{\gamma x}\lim\limits_{n\to+\infty}\prod_{k=1}^n(1+\frac xk)e^{-x/k}$.

### III.6.a

> [!INDICATION]
> Prendre le logarithme de la formule de Weierstrass ; le terme général est $\sim-\frac{x^2}{2k^2}$.

#### Solution

$\sum_k[\ln(1+\frac xk)-\frac xk]$ converge simplement sur $]0,+\infty[$.

### III.6.b

> [!INDICATION]
> Dérivation terme à terme : justifier par convergence normale des dérivées sur tout $[a,b]$. Majoration $\left|\frac1{k+x}-\frac1k\right|=\frac{x}{k(k+x)}\le\frac{b}{k^2}$.

> [!PIEGE]
> La convergence normale n'est pas sur $]0,+\infty[$ entier (problème en $x=0$), mais sur tout segment $[a,b]\subset\,]0,+\infty[$, ce qui suffit pour la classe $C^1$.

#### Solution

$g\in C^1$ et $g'(x)=\sum_{k\ge1}(\frac1{k+x}-\frac1k)$.

### III.6.c

> [!INDICATION]
> Dériver $\ln\Gamma=-\ln x-\gamma x-g(x)$ (Weierstrass) ; $\psi=(\ln\Gamma)'$.

#### Solution

$\psi(x)=-\frac1x-\gamma+\sum\limits_{k\ge1}(\frac1k-\frac1{k+x})$.

### III.7.a

> [!INDICATION]
> Évaluer III.6.c en $x=1$ (série télescopique) : $\psi(1)=-\gamma$. Avec $\Gamma(1)=1$ et III.1.c, $\psi(1)=\int_0^{+\infty}e^{-t}\ln t\,dt$.

#### Solution

$\int_0^{+\infty}e^{-t}\ln t\,dt=-\gamma$.

### III.7.b

> [!INDICATION]
> Dans III.6.c, la différence $\psi(x+1)-\psi(x)$ se télescope en $1/x$. Itérer de $1$ à $n$.

> [!METHODE]
> $\psi(x+1)-\psi(x)=\frac1x$ est la relation fonctionnelle fondamentale de la digamma ; elle redonne $\psi(n)=-\gamma+H_{n-1}$.

#### Solution

$\psi(x+1)-\psi(x)=\frac1x$ et $\psi(n)=-\gamma+H_{n-1}$ pour $n\ge2$.

### III.7.c

> [!INDICATION]
> Majorer $|j_k(y)|$ indépendamment de $y>0$ par $\frac{|x-1|}{k(k+1)}$ : convergence normale. Pour la limite, écrire $\psi(x+n)-\psi(1+n)$ avec la relation fonctionnelle.

#### Solution

Convergence uniforme sur $]0,+\infty[$ ; $\lim\limits_{n\to+\infty}(\psi(x+n)-\psi(1+n))=0$.

### III.8

> [!INDICATION]
> Poser $h=f-\psi$ : $h$ est 1-périodique, $h(1)=0$, et la limite donne $h(x)=0$.

> [!PIEGE]
> La limite porte sur $f(x+n)-f(1+n)$, pas sur $f$ seule : utiliser la périodicité de $h$.

#### Solution

$f=\psi$ : l'ensemble est $\{\psi\}$.

## Autour de la fonction Digamma — Urne de Pólya

### III.9.a

> [!INDICATION]
> Premier tirage uniforme dans l'urne initiale.

#### Solution

$P(X=k)=\frac1n$, $E(X)=\frac{n+1}2$.

### III.9.b

> [!INDICATION]
> Conditionner par $X=j$ : après tirage de $j$, l'urne contient $n+j$ boules dont $j+1$ de numéro $j$. Puis $P(Y=k)=\sum_j P(X=j)P(Y=k|X=j)$ ; utiliser $H_{2n}-H_n=\psi(2n+1)-\psi(n+1)$.

> [!METHODE]
> $P(Y=k|X=j)=\frac{j+1}{n+j}$ si $k=j$, $\frac1{n+j}$ sinon ; le regroupement fait apparaître $\sum_j\frac1{n+j}=H_{2n}-H_n$.

#### Solution

$P(Y=k)=\frac1n\left(\psi(2n+1)-\psi(n+1)+\frac{k}{n+k}\right)$.

### III.9.c

> [!INDICATION]
> $E(Y)=\sum kP(Y=k)$ ; utiliser l'indication donnée pour $\sum\frac{k^2}{n+k}$ et $\sum k=\frac{n(n+1)}2$.

#### Solution

$E(Y)=\frac12+\frac{3n+1}{2}\bigl(\psi(2n+1)-\psi(n+1)\bigr)$.

---

## Bilan

- Exercice I : injection d'une série entière dans (E) — seule la solution nulle existe (récurrence sur les coefficients).
- Exercice II : Fubini discret ($\sum 2^{-(i+j)}=4$) ; loi conjointe $2^{-(i+j+2)}$, marginales $2^{-(i+1)}$, indépendance. (Coquille d'énoncé $2^{-(i+j+3)}$ signalée.)
- Problème : $\Gamma(x)=\lim\int_0^n(1-t/n)^nt^{x-1}dt$ (convergence dominée), formule de Gauss $\Gamma(x)=\lim\frac{n!n^x}{\prod(x+k)}$, Weierstrass, $\psi(x)=-\frac1x-\gamma+\sum(\frac1k-\frac1{k+x})$, $\psi(1)=-\gamma$, $\psi(x+1)=\psi(x)+\frac1x$, caractérisation de $\psi$, urne de Pólya ($E(Y)=\frac12+\frac{3n+1}2(\psi(2n+1)-\psi(n+1))$).
- Pièges relevés par le jury : justifier la sommabilité (équivalents, Riemann), le décalage d'indice dans les séries entières, la domination dans la convergence dominée, et le passage $\ln n=H_n-\gamma+o(1)$.
- Formules à retenir : $\gamma=\lim(H_n-\ln n)$ ; formule de Gauss $\Gamma(x)=\lim\frac{n!n^x}{\prod_{k=0}^n(x+k)}$ ; formule de Weierstrass $\frac1{\Gamma(x)}=xe^{\gamma x}\prod(1+\frac xk)e^{-x/k}$ ; $\psi(x)=-\frac1x-\gamma+\sum\limits_{k\ge1}(\frac1k-\frac1{k+x})$ ; $\psi(x+1)=\psi(x)+\frac1x$ ; $\int_0^{+\infty}e^{-t}\ln t\,dt=-\gamma$ ; $E(Y)=\frac12+\frac{3n+1}{2}(\psi(2n+1)-\psi(n+1))$ dans l'urne de Pólya.
- Conseils de rédaction du jury : maîtriser les familles sommables (Fubini discret, regroupement par paquets), justifier chaque interversion (convergence dominée, dérivation terme à terme) en citant le théorème, et signaler sur la copie toute coquille d'énoncé comme invité par le N.B.
