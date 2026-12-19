# CCINP PSI — Maths 2019 · Corrigé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | mistral-large-4 | high · vitesse non renseignée | non renseignée | — |
| Révision | Claude Opus 5.5 | max · standard | 19/12/2026 | [voir le diff](https://github.com/knoel99/corriges-concours/commit/31db69122e31918290cb72b718d5c4d8b600eb65#diff-3ad97e8e532767d6597ac3ee5049e74afb09eccd49a67cc0118d2141c3e4d645) |

## Présentation du sujet

Épreuve de Mathématiques du concours CCINP, filière PSI, session 2019 (lundi 29 avril, 14 h – 18 h, durée 4 h, calculatrices interdites). Le sujet comporte **deux problèmes indépendants**, soit **44 questions** :

- **Problème 1 (Q1–Q19) — « Fonctions indéfiniment dérivables et théorème de Borel »** : deux exemples de fonctions $C^\infty$ sur $\mathbb R$ non développables en série entière au voisinage de 0 (l'intégrale $f$ de la partie I, la série $g$), puis construction, pour toute suite réelle $(b_p)_{p\in\mathbb N}$, d'une fonction $C^\infty$ sur $\mathbb R$ prescrivant ses dérivées successives en 0 (partie II, théorème de Borel) ;
- **Problème 2 (Q20–Q44) — « Matrice tridiagonale et système différentiel »** : localisation (Q20–Q23) puis calcul exact (Q24–Q32) des éléments propres de la matrice tridiagonale symétrique réelle $A_n(\alpha,\beta)$ ; déterminants et spectres de matrices par blocs (Q33–Q39) ; application à la résolution d'un système différentiel linéaire du second ordre pour $n=2$ (Q40–Q44).

**Notions mobilisées** : intégrales impropres dépendant d'un paramètre, dérivation sous le signe intégral ; séries entières (rayon de convergence), séries de fonctions et convergence normale, dérivation terme à terme ; formule de Leibniz ; suites récurrentes linéaires d'ordre 2 ; valeurs propres, vecteurs propres, matrices symétriques réelles, polynôme caractéristique ; déterminants par blocs ; théorème de Cauchy linéaire et systèmes différentiels à coefficients constants.

**Gestion du temps** : 4 h pour 44 questions, soit environ 5 à 6 minutes par question en moyenne ; enchaîner sans s'arrêter les questions courtes et directes (Q2–Q3, Q9–Q10, Q20–Q24, Q33–Q35, Q37–Q38, Q43) et réserver du temps aux raisonnements plus longs (Q4–Q8, Q17–Q19, Q25–Q27, Q36, Q42–Q44).

**Source** : énoncé officiel en PDF (8 pages), formules vérifiées sur le PDF ; l'énoncé ne comporte aucune figure.

## Problème 1, partie I — Deux exemples de fonctions indéfiniment dérivables

On considère $f:\mathbb R\to\mathbb C$ définie par $f(x)=\int_0^{+\infty}e^{-t(1-itx)}\,dt$, et pour $p\in\mathbb N$, $\Gamma_p=\int_0^{+\infty}t^p e^{-t}\,dt$.

### Q1
#### Solution
Pour $x\in\mathbb R$ fixé, $t\mapsto e^{-t(1-itx)}=e^{-t}\,e^{it^2x}$ est continue sur $[0,+\infty[$. Comme $t^2x$ est réel, $|e^{it^2x}|=1$, donc

$$\left|e^{-t(1-itx)}\right|=e^{-t}$$

et $t\mapsto e^{-t}$ est intégrable sur $[0,+\infty[$. Par comparaison, l'intégrale converge absolument : **$f$ est bien définie sur $\mathbb R$**.

### Q2
#### Solution
La fonction $t\mapsto t^p e^{-t}$ est continue sur $[0,+\infty[$, et par croissances comparées $t^p e^{-t}=o(e^{-t/2})$ en $+\infty$, avec $e^{-t/2}$ intégrable : **$\Gamma_p$ existe** pour tout $p\in\mathbb N$.

Une intégration par parties ($u=t^{p+1}$, $dv=e^{-t}dt$) donne, les termes de bord étant nuls (en 0 car $p+1\ge 1$, en $+\infty$ par croissances comparées) :

$$\boxed{\Gamma_{p+1}=(p+1)\,\Gamma_p}$$

### Q3
#### Solution
On a $\Gamma_0=\int_0^{+\infty}e^{-t}\,dt=1$. La relation $\Gamma_{p+1}=(p+1)\Gamma_p$ donne par récurrence immédiate :

$$\boxed{\Gamma_p=p!}$$

### Q4
#### Solution
Posons $h(x,t)=e^{-t(1-itx)}=e^{-t}e^{it^2x}$ pour $x\in\mathbb R$ et $t\in[0,+\infty[$. Pour tout $p\in\mathbb N$, la dérivée partielle $p$-ième de $h$ par rapport à $x$ existe et vaut

$$\frac{\partial^p h}{\partial x^p}(x,t)=(it^2)^p\,e^{-t(1-itx)}$$

Elle est continue par rapport à $x$ et par rapport à $t$, et pour tout $x\in\mathbb R$ :

$$\left|\frac{\partial^p h}{\partial x^p}(x,t)\right|=t^{2p}e^{-t}$$

fonction intégrable sur $[0,+\infty[$ (Q2) et indépendante de $x$. L'hypothèse de domination est donc vérifiée sur $\mathbb R$ tout entier à tout ordre : par le théorème de dérivation sous le signe intégral (classe $C^k$ pour tout $k$), $f$ est indéfiniment dérivable sur $\mathbb R$ et :

$$\boxed{f^{(p)}(x)=i^p\int_0^{+\infty}t^{2p}\,e^{-t(1-itx)}\,dt}$$

### Q5
#### Solution
En $x=0$ : $f^{(p)}(0)=i^p\int_0^{+\infty}t^{2p}e^{-t}\,dt=i^p\,\Gamma_{2p}$, donc par Q3

$$\boxed{f^{(p)}(0)=i^p\,(2p)!}$$

La série entière $\sum_{p\ge 0}\frac{f^{(p)}(0)}{p!}x^p=\sum_{p\ge 0}i^p\frac{(2p)!}{p!}x^p$ a tous ses coefficients non nuls. Pour $x\ne 0$ fixé, posons $v_p=\frac{(2p)!}{p!}|x|^p>0$, module du terme général :

$$\frac{v_{p+1}}{v_p}=\frac{(2p+2)(2p+1)}{p+1}\,|x|=2(2p+1)\,|x|\xrightarrow[p\to\infty]{}+\infty$$

Par la règle de d'Alembert, $v_p\to+\infty$ : le terme général ne tend pas vers 0 et la série diverge pour tout $x\ne 0$. Son rayon de convergence est donc :

$$\boxed{R=0}$$

Si $f$ était développable en série entière au voisinage de 0, il existerait $r>0$ et une suite $(c_p)$ tels que $f(x)=\sum_{p\ge 0}c_px^p$ pour $|x|<r$ ; la somme d'une série entière étant $C^\infty$ sur son intervalle ouvert de convergence avec $c_p=\frac{f^{(p)}(0)}{p!}$, la série ci-dessus aurait un rayon au moins égal à $r>0$, ce qui contredit $R=0$. **$f$ n'est pas développable en série entière au voisinage de 0**, bien que $f$ soit $C^\infty$ sur $\mathbb R$.

On considère maintenant $g:\mathbb R\to\mathbb C$ définie par $g(x)=\sum_{k=0}^{+\infty}e^{-k(1-ikx)}$.

### Q6
#### Solution
Posons $g_k(x)=e^{-k(1-ikx)}=e^{-k}e^{ik^2x}$. Chaque $g_k$ est $C^\infty$ sur $\mathbb R$ et, pour tout $p\in\mathbb N$ (avec la convention $0^0=1$) :

$$g_k^{(p)}(x)=(ik^2)^p\,e^{-k(1-ikx)}$$

donc $\sup_{x\in\mathbb R}\left|g_k^{(p)}(x)\right|=k^{2p}e^{-k}$. Par croissances comparées, $k^{2p}e^{-k}=o\left(\frac{1}{k^2}\right)$, donc $\sum_k k^{2p}e^{-k}$ converge : pour tout $p\in\mathbb N$, la série $\sum_k g_k^{(p)}$ converge normalement sur $\mathbb R$ (pour $p=0$, $g$ est donc bien définie). Par le théorème de dérivation terme à terme (classe $C^\infty$), $g$ est indéfiniment dérivable sur $\mathbb R$ et

$$\boxed{g^{(p)}(x)=i^p\sum_{k=0}^{+\infty}k^{2p}\,e^{-k(1-ikx)}}$$

### Q7
#### Solution
En $x=0$, d'après Q6 :

$$g^{(p)}(0)=i^p\sum_{k=0}^{+\infty}k^{2p}e^{-k}$$

Comme $|i^p|=1$ et que les termes de la somme sont positifs, $|g^{(p)}(0)|=\sum_{k=0}^{+\infty}k^{2p}e^{-k}$ est minoré par son terme d'indice $k=p$ :

$$\boxed{|g^{(p)}(0)|\ge p^{2p}e^{-p}}$$

(pour $p=0$, avec $0^0=1$, l'inégalité se lit $g(0)\ge 1$).

### Q8
#### Solution
Posons $a_p=\frac{g^{(p)}(0)}{p!}$. Pour $p\ge 1$, $p!\le p^p$ (produit de $p$ facteurs majorés par $p$), donc d'après Q7 :

$$|a_p|\ge\frac{p^{2p}e^{-p}}{p!}\ge p^pe^{-p}$$

Pour tout $x\ne 0$ :

$$|a_p x^p|\ge\left(\frac{p|x|}{e}\right)^p\xrightarrow[p\to\infty]{}+\infty$$

car $\frac{p|x|}{e}\ge 2$ pour $p$ assez grand. Le terme général de la série $\sum_{p\ge 0}a_p x^p$ ne tend pas vers 0 : elle diverge pour tout $x\ne 0$. Son rayon de convergence est donc

$$\boxed{R=0}$$

et, comme en Q5 (un développement en série entière en 0 aurait pour coefficients les $\frac{g^{(p)}(0)}{p!}$), **$g$ n'est pas développable en série entière au voisinage de 0**.

## Problème 1, partie II — Le théorème de Borel

### Q9
#### Solution
On veut $\frac{1}{1+x^2}=\frac{a}{x-i}+\frac{b}{x+i}$, soit $1=a(x+i)+b(x-i)=(a+b)x+i(a-b)$. Par identification :

$$a+b=0$$

$$i(a-b)=1$$

ce qui donne :

$$a=-\frac{i}{2}$$

$$b=\frac{i}{2}$$

Vérification : $\frac{-i/2}{x-i}+\frac{i/2}{x+i}=\frac{(-i/2)(x+i)+(i/2)(x-i)}{x^2+1}=\frac{1}{1+x^2}$.

### Q10
#### Solution
Récurrence sur $p$. Initialisation ($p=0$) : $\psi(x)=\frac{1}{x-i}$, conforme à la formule. Hérédité : si $\psi^{(p)}(x)=\frac{(-1)^p p!}{(x-i)^{p+1}}$, alors en dérivant :

$$
\psi^{(p+1)}(x)=\frac{(-1)^p p!\cdot(-(p+1))}{(x-i)^{p+2}}=\frac{(-1)^{p+1}(p+1)!}{(x-i)^{p+2}}$$

Conclusion :

$$\boxed{\psi^{(p)}(x)=\frac{(-1)^p p!}{(x-i)^{p+1}}}$$

### Q11
#### Solution
D'après Q9, $\phi_1(x)=\frac{1}{1+x^2}=\frac{-i/2}{x-i}+\frac{i/2}{x+i}$. La dérivée $p$-ième de $\frac{1}{x+i}$ est $\frac{(-1)^p p!}{(x+i)^{p+1}}$ (même récurrence que Q10). Donc :

$$\phi_1^{(p)}(x)=\frac{(-1)^p p!}{2}\left(\frac{-i}{(x-i)^{p+1}}+\frac{i}{(x+i)^{p+1}}\right)$$

soit, en réduisant au même dénominateur $(x-i)^{p+1}(x+i)^{p+1}=(1+x^2)^{p+1}$ :

$$\boxed{\phi_1^{(p)}(x)=\frac{(-1)^p p!}{2i}\,\frac{(x+i)^{p+1}-(x-i)^{p+1}}{(1+x^2)^{p+1}}}$$

### Q12
#### Solution
On a $|x+i|=|x-i|=\sqrt{1+x^2}$. Par l'inégalité triangulaire :

$$\left|(x+i)^{p+1}-(x-i)^{p+1}\right|\le |x+i|^{p+1}+|x-i|^{p+1}=2(1+x^2)^{\frac{p+1}{2}}$$

En reportant dans Q11 :

$$\left|\phi_1^{(p)}(x)\right|\le\frac{p!}{2}\cdot\frac{2(1+x^2)^{\frac{p+1}{2}}}{(1+x^2)^{p+1}}=\frac{p!}{(1+x^2)^{\frac{p+1}{2}}}$$

Enfin, pour $x\ne 0$, $(1+x^2)^{\frac{p+1}{2}}\ge |x|^{p+1}$, d'où :

$$\boxed{\left|\phi_1^{(p)}(x)\right|\le\frac{p!}{|x|^{p+1}}\qquad(x\in\mathbb R^*)}$$

### Q13
#### Solution
On a $\phi_\alpha(x)=\frac{1}{1+\alpha^2x^2}=\phi_1(\alpha x)$. Par récurrence (ou chaîne composée), $\phi_\alpha^{(p)}(x)=\alpha^p\phi_1^{(p)}(\alpha x)$. Pour $x\ne 0$, en appliquant Q12 au point $\alpha x$ :

$$|\alpha|\cdot\left|\phi_\alpha^{(p)}(x)\right|=|\alpha|^{p+1}\left|\phi_1^{(p)}(\alpha x)\right|\le |\alpha|^{p+1}\frac{p!}{|\alpha x|^{p+1}}$$

d'où :

$$\boxed{|\alpha|\cdot\left|\phi_\alpha^{(p)}(x)\right|\le\frac{p!}{|x|^{p+1}}\qquad(x\in\mathbb R^*)}$$

(Cas $\alpha=0$ trivial : $\phi_0=1$.)

On fixe une suite réelle $(a_n)_{n\in\mathbb N}$ et on pose $u_n(x)=\frac{a_n x^n}{1+n!a_n^2x^2}$, $\alpha_n=\sqrt{n!}\,a_n$.

### Q14
#### Solution
On a $1+n!a_n^2x^2=1+\alpha_n^2x^2$, donc $u_n(x)=a_n x^n\phi_{\alpha_n}(x)$. Par la formule de Leibniz :

$$u_n^{(p)}(x)=a_n\sum_{k=0}^{p}\binom{p}{k}\,(x^n)^{(k)}(x)\,\phi_{\alpha_n}^{(p-k)}(x)$$

Comme $n\ge p$, tout $k\in[\![0,p]\!]$ vérifie $k\le n$, donc $(x^n)^{(k)}(x)=\frac{n!}{(n-k)!}x^{n-k}$, d'où :

$$\boxed{u_n^{(p)}(x)=a_n\sum_{k=0}^{p}\binom{p}{k}\,\frac{n!}{(n-k)!}\,x^{n-k}\,\phi_{\alpha_n}^{(p-k)}(x)}$$

### Q15
#### Solution
En $x=0$, $(x^n)^{(k)}(0)=0$ sauf si $k=n$, auquel cas $(x^n)^{(n)}(0)=n!$. Pour $p\in[\![0,n-1]\!]$, tous les $k\le p$ vérifient $k<n$, donc tous les termes de la somme de Q14 sont nuls :

$$\boxed{u_n^{(p)}(0)=0\qquad(p\in[\![0,n-1]\!])}$$

Pour $p=n$, il ne reste que le terme $k=n$, et $\phi_{\alpha_n}(0)=1$ :

$$\boxed{u_n^{(n)}(0)=a_n\,n!}$$

### Q16
#### Solution
Soit $n\ge 1$ et $p\in[\![0,n-1]\!]$. Si $x=0$, c'est Q15 ($u_n^{(p)}(0)=0$). Si $x\ne 0$, appliquons Q13 à $\phi_{\alpha_n}$ à l'ordre $p-k$ :

$$\left|\phi_{\alpha_n}^{(p-k)}(x)\right|\le\frac{(p-k)!}{|\alpha_n|\,|x|^{p-k+1}}$$

En reportant dans Q14 et avec $\frac{|a_n|}{|\alpha_n|}=\frac{1}{\sqrt{n!}}$ (cas $a_n=0$ trivial) :

$$\left|u_n^{(p)}(x)\right|\le\frac{1}{\sqrt{n!}}\sum_{k=0}^{p}\frac{p!}{k!(p-k)!}\,\frac{n!}{(n-k)!}\,(p-k)!\,|x|^{n-p-1}$$

Or $\frac{p!\,n!}{k!(n-k)!}=p!\binom{n}{k}$, donc $\sum_{k=0}^{p}p!\binom{n}{k}\le p!\sum_{k=0}^{n}\binom{n}{k}=p!\,2^n$. D'où :

$$\boxed{\left|u_n^{(p)}(x)\right|\le\frac{p!\,2^n}{\sqrt{n!}}\,|x|^{n-p-1}}$$

### Q17
#### Solution
Soit $p\ge 0$ fixé et $R>0$. Pour $n\ge p+1$ et $|x|\le R$, Q16 donne

$$\left|u_n^{(p)}(x)\right|\le\frac{p!\,2^n}{\sqrt{n!}}R^{n-p-1}\le C(p,R)\,\frac{(2R)^n}{\sqrt{n!}}$$

et la série $\sum_n \frac{(2R)^n}{\sqrt{n!}}$ converge (règle de d'Alembert : le quotient tend vers 0). La série $\sum_n u_n^{(p)}$ converge donc normalement sur $[-R,R]$. Les $u_n$ d'indice $n\le p$ sont $C^\infty$ (produit d'un polynôme et de $\frac{1}{1+\alpha_n^2x^2}$, de dénominateur $\ge 1$). Par le théorème de dérivation terme à terme, $U=\sum_{n=0}^{+\infty}u_n$ est de classe $C^\infty$ sur $[-R,R]$ pour tout $R$, donc sur $\mathbb R$, avec $U^{(p)}=\sum_n u_n^{(p)}$. Pour $p=0$, ceci montre que **$U$ est bien définie et $C^\infty$ sur $\mathbb R$**.

### Q18
#### Solution
Par Q17, $U^{(p)}(0)=\sum_{n=0}^{+\infty}u_n^{(p)}(0)$. D'après Q15, $u_n^{(p)}(0)=0$ pour $n\ge p+1$, donc :

$$\boxed{U^{(p)}(0)=\sum_{n=0}^{p-1}u_n^{(p)}(0)+u_p^{(p)}(0)=\sum_{n=0}^{p-1}u_n^{(p)}(0)+p!\,a_p\qquad(p\ge 1)}$$

et $U(0)=u_0(0)=a_0$ (car $u_n(0)=0$ pour $n\ge 1$) :

$$\boxed{U(0)=a_0}$$

### Q19
#### Solution
Soit $(b_p)_{p\in\mathbb N}$ une suite réelle. On définit la suite $(a_n)$ par récurrence : $a_0=b_0$, et pour $p\ge 1$ :

$$a_p=\frac{1}{p!}\left(b_p-\sum_{n=0}^{p-1}u_n^{(p)}(0)\right)$$

ce qui est légitime car chaque $u_n$ de la somme ($n\le p-1$) ne dépend que de $a_n$, déjà connu. Pour cette suite, Q18 donne $U(0)=a_0=b_0$ et, pour $p\ge 1$, $U^{(p)}(0)=\sum_{n=0}^{p-1}u_n^{(p)}(0)+p!a_p=b_p$. Ainsi **$f=U$ est $C^\infty$ sur $\mathbb R$ et vérifie $f^{(p)}(0)=b_p$ pour tout $p$** : c'est le théorème de Borel.

## Problème 2, partie I — Éléments propres d'une matrice tridiagonale

**I.1 — Localisation des valeurs propres.** On considère $A=(a_{i,j})\in M_n(\mathbb C)$, $\lambda\in\mathrm{Sp}(A)$ et $x\in M_{n,1}(\mathbb C)\setminus\{0\}$ vecteur propre associé.

### Q20
#### Solution
L'égalité $Ax=\lambda x$ se lit ligne par ligne : pour tout $i\in[\![1,n]\!]$ :

$$\boxed{\lambda x_i=\sum_{j=1}^{n}a_{i,j}x_j}$$

### Q21
#### Solution
Comme $x\ne 0$, $|x_{i_0}|=\max_j|x_j|>0$. Alors :

$$|\lambda|\,|x_{i_0}|=\left|\sum_{j=1}^{n}a_{i_0,j}x_j\right|\le\sum_{j=1}^{n}|a_{i_0,j}|\,|x_j|\le|x_{i_0}|\sum_{j=1}^{n}|a_{i_0,j}|$$

En simplifiant par $|x_{i_0}|$ et en majorant sur $i_0$ :

$$\boxed{|\lambda|\le\max_{i\in[\![1,n]\!]}\sum_{j=1}^{n}|a_{i,j}|}$$

### Q22
#### Solution
$A_n(\alpha,\beta)$ est à coefficients réels et symétrique ($a_{i,j}=a_{j,i}$ : diagonale $\alpha$, sur- et sous-diagonale $\beta$). D'après le théorème spectral, il existe $\Omega\in O_n(\mathbb R)$ et une matrice diagonale réelle $\Delta$ telles que $A_n(\alpha,\beta)=\Omega\Delta\Omega^{\top}$. Les deux matrices sont semblables, donc $\chi_{A_n(\alpha,\beta)}=\chi_\Delta$ est scindé sur $\mathbb R$ : **les valeurs propres complexes de $A_n(\alpha,\beta)$ sont réelles**.

### Q23
#### Solution
La ligne $i$ de $A_n(\alpha,\beta)$ comporte le coefficient diagonal $\alpha$ et au plus deux coefficients $\beta$ hors diagonale. Par Q21 :

$$\boxed{|\lambda|\le|\alpha|+2|\beta|}$$

**I.2 — Calcul des valeurs propres de $A_n(\alpha,\beta)$.**

### Q24
#### Solution
Pour $A_n(0,1)$ : $\lambda$ est réelle (Q22) et $|\lambda|\le 2$ (Q23), donc $\frac{\lambda}{2}\in[-1,1]$. Il existe $\theta\in[0,\pi]$ tel que $\frac{\lambda}{2}=\cos\theta$ :

$$\boxed{\lambda=2\cos\theta}$$

### Q25
#### Solution
Notons $\chi_n=\chi_{A_n(0,1)}$. Développons le déterminant de $XI_n-A_n(0,1)$ (diagonale $X$, sur- et sous-diagonale $-1$) le long de sa dernière ligne, dont les seuls coefficients non nuls sont $-1$ en colonne $n-1$ et $X$ en colonne $n$. Le second terme vaut $X\chi_{n-1}(X)$. Le premier vaut $(-1)^{2n-1}\cdot(-1)\cdot\Delta=\Delta$, où $\Delta$ est le mineur obtenu en supprimant la ligne $n$ et la colonne $n-1$ ; la dernière colonne de ce mineur n'a qu'un coefficient non nul, $-1$, en dernière position, donc $\Delta=-\chi_{n-2}(X)$. D'où, pour $n\ge 3$ (et $n=2$ avec la convention $\chi_0=1$) :

$$\chi_n(X)=X\chi_{n-1}(X)-\chi_{n-2}(X)$$

Avec $U_n(X)=\chi_n(2X)$, en substituant $X\mapsto 2X$ :

$$\boxed{U_n(X)=2X\,U_{n-1}(X)-U_{n-2}(X)}$$

avec $U_0=1$ et $U_1=2X$.

### Q26
#### Solution
Récurrence double sur $n$. Initialisations : $U_0(\cos\theta)=1=\frac{\sin\theta}{\sin\theta}$ et $U_1(\cos\theta)=2\cos\theta=\frac{\sin 2\theta}{\sin\theta}$. Hérédité : si la formule est vraie aux rangs $n-1$ et $n-2$, alors par Q25 :

$$U_n(\cos\theta)=\frac{2\cos\theta\sin(n\theta)-\sin((n-1)\theta)}{\sin\theta}$$

et la formule de Simpson $2\cos\theta\sin(n\theta)=\sin((n+1)\theta)+\sin((n-1)\theta)$ conclut :

$$\boxed{U_n(\cos\theta)=\frac{\sin((n+1)\theta)}{\sin\theta}\qquad(\theta\in\,]0,\pi[)}$$

### Q27
#### Solution
Pour $j\in[\![1,n]\!]$, $\theta_j=\frac{j\pi}{n+1}\in\,]0,\pi[$ et, d'après Q26, $\chi_n(2\cos\theta_j)=U_n(\cos\theta_j)=\frac{\sin(j\pi)}{\sin\theta_j}=0$. Les $n$ réels $2\cos\theta_j$ sont donc racines de $\chi_n$, et ils sont deux à deux distincts car $\cos$ est strictement décroissante sur $[0,\pi]$. Comme $\chi_n$ est unitaire de degré $n$, il n'a pas d'autre racine : $\chi_n=\prod_{j=1}^{n}(X-2\cos\theta_j)$. D'où :

$$\boxed{\mathrm{Sp}(A_n(0,1))=\left\{2\cos\frac{j\pi}{n+1}\ ;\ j\in[\![1,n]\!]\right\}}$$

Chaque valeur propre est racine simple de $\chi_n$ : elle est de multiplicité 1. La dimension d'un espace propre étant comprise entre 1 et la multiplicité, chaque espace propre est de dimension 1.

### Q28
#### Solution
Soit $x$ vecteur propre associé à $\lambda_j=2\cos\theta_j$. Les lignes de $A_n(0,1)x=\lambda_j x$ donnent :

- $-2\cos\theta_j\,x_1+x_2=0$
- $x_{k-1}-2\cos\theta_j\,x_k+x_{k+1}=0$ pour tout $k\in[\![2,n-1]\!]$
- $x_{n-1}-2\cos\theta_j\,x_n=0$

### Q29
#### Solution
$E$ est l'ensemble des suites réelles vérifiant une relation de récurrence linéaire homogène d'ordre 2 à coefficients constants : c'est un **sous-espace vectoriel** de $\mathbb R^{\mathbb N}$. L'application $(u_k)_{k\in\mathbb N}\mapsto(u_0,u_1)$ est linéaire, injective (la récurrence détermine toute la suite) et surjective, c'est donc un isomorphisme de $E$ sur $\mathbb R^2$ :

$$\boxed{\dim E=2}$$

### Q30
#### Solution
L'équation caractéristique $r^2-2\cos\theta_j\,r+1=0$ a pour discriminant $-4\sin^2\theta_j<0$ (car $\theta_j\in\,]0,\pi[$) et pour racines $e^{\pm i\theta_j}$. Le terme général est $u_k=A\cos(k\theta_j)+B\sin(k\theta_j)$. La condition $u_0=0$ donne $A=0$, et $u_{n+1}=B\sin((n+1)\theta_j)=B\sin(j\pi)=0$ est automatique. Donc :

$$\boxed{E\cap\{u_0=u_{n+1}=0\}=\{k\mapsto B\sin(k\theta_j)\ ;\ B\in\mathbb R\}}$$

espace de dimension 1.

### Q31
#### Solution
D'après Q28, $x=(x_1,\dots,x_n)$ est vecteur propre pour $2\cos\theta_j$ si et seulement si la suite $(x_k)$ prolongée par $x_0=0$ et $x_{n+1}=0$ appartient à $E$ avec ces conditions aux limites. Par Q30, $x_k=B\sin(k\theta_j)$ :

$$\boxed{\ker\bigl(A_n(0,1)-2\cos\theta_j I_n\bigr)=\mathrm{Vect}\Bigl(\bigl(\sin(k\theta_j)\bigr)_{1\le k\le n}\Bigr)}$$

Chaque espace propre est de dimension 1.

### Q32
#### Solution
On a $A_n(\alpha,\beta)=\alpha I_n+\beta A_n(0,1)$. **Si $\beta\ne 0$** : les valeurs propres sont translatées et mises à l'échelle :

$$\boxed{\mathrm{Sp}(A_n(\alpha,\beta))=\left\{\alpha+2\beta\cos\frac{j\pi}{n+1}\ ;\ j\in[\![1,n]\!]\right\}}$$

chacune simple, avec les mêmes espaces propres qu'en Q31. **Si $\beta=0$** : $A_n(\alpha,0)=\alpha I_n$, unique valeur propre $\alpha$ (multiplicité $n$), espace propre $\mathbb R^n$ tout entier.

## Problème 2, partie II — Matrices par blocs et système différentiel

**II.1 — Matrices par blocs.** Soient $A,B,C,D\in M_n(\mathbb C)$ avec $C$ et $D$ qui commutent.

### Q33
#### Solution
Par produit par blocs (et $CD=DC$) :

$$\begin{pmatrix}A&B\\C&D\end{pmatrix}\begin{pmatrix}D&0_n\\-C&I_n\end{pmatrix}=\begin{pmatrix}AD-BC&B\\CD-DC&D\end{pmatrix}$$

$$\boxed{\begin{pmatrix}A&B\\C&D\end{pmatrix}\begin{pmatrix}D&0_n\\-C&I_n\end{pmatrix}=\begin{pmatrix}AD-BC&B\\0_n&D\end{pmatrix}}$$

### Q34
#### Solution
Supposons $D$ inversible. Le déterminant du second facteur, triangulaire par blocs, vaut $\det(D)\det(I_n)=\det D\ne 0$. Celui du produit, triangulaire par blocs, vaut $\det(AD-BC)\det D$. Par multiplicativité du déterminant :

$$\det\begin{pmatrix}A&B\\C&D\end{pmatrix}\det D=\det(AD-BC)\det D$$

d'où, en simplifiant par $\det D\ne 0$ :

$$\boxed{\det\begin{pmatrix}A&B\\C&D\end{pmatrix}=\det(AD-BC)}$$

### Q35
#### Solution
$X\mapsto\det(D+XI_n)$ est un polynôme en $X$ de degré $n$ et de coefficient dominant $1$. Il admet au plus $n$ racines, donc il existe $p_0\in\mathbb N^*$ tel que pour tout $p\ge p_0$, $\frac1p$ ne soit pas racine :

$$\boxed{\forall p\ge p_0,\quad \det\left(D+\frac1p I_n\right)\ne 0}$$

c'est-à-dire $D+\frac1p I_n$ inversible.

### Q36
#### Solution
Pour $p\ge p_0$, appliquons Q34 à la matrice $\begin{pmatrix}A&B\\C&D+\frac1p I_n\end{pmatrix}$ : les blocs $C$ et $D+\frac1p I_n$ commutent (car $C$ commute avec $D$ et $I_n$), donc :

$$\det\begin{pmatrix}A&B\\C&D+\frac1p I_n\end{pmatrix}=\det\left(A\left(D+\tfrac1p I_n\right)-BC\right)$$

Les deux membres sont des polynômes en $X=\frac1p$, égaux pour tout $X=\frac1p$ avec $p\ge p_0$ (ensemble qui accumule en 0), donc égaux en $X=0$ :

$$\boxed{\det\begin{pmatrix}A&B\\C&D\end{pmatrix}=\det(AD-BC)}$$

### Q37
#### Solution
On a $N^2=\begin{pmatrix}M&0_n\\0_n&M\end{pmatrix}$. Si $\mu\in\mathrm{Sp}(N)$ et $v=(x,y)\ne 0$ vérifie $Nv=\mu v$, alors $N^2v=\mu^2v$, donc $Mx=\mu^2x$ et $My=\mu^2y$ ; comme $v\ne 0$, $\mu^2\in\mathrm{Sp}(M)$. Réciproquement, soit $\mu\in\mathbb C$ tel que $\lambda=\mu^2\in\mathrm{Sp}(M)$, et $x\ne 0$ tel que $Mx=\lambda x$ ; alors $N\begin{pmatrix}x\\\mu x\end{pmatrix}=\begin{pmatrix}\mu x\\Mx\end{pmatrix}=\mu\begin{pmatrix}x\\\mu x\end{pmatrix}$ avec $\begin{pmatrix}x\\\mu x\end{pmatrix}\ne 0$, donc $\mu\in\mathrm{Sp}(N)$. D'où :

$$\boxed{\mathrm{Sp}(N)=\{\mu\in\mathbb C\ ;\ \mu^2\in\mathrm{Sp}(M)\}}$$

### Q38
#### Solution
Par définition de $N$ et avec $Mx=\mu^2x$ :

$$N\begin{pmatrix}x\\\mu x\end{pmatrix}=\begin{pmatrix}\mu x\\Mx\end{pmatrix}=\begin{pmatrix}\mu x\\\mu^2x\end{pmatrix}=\mu\begin{pmatrix}x\\\mu x\end{pmatrix}$$

Le vecteur $\begin{pmatrix}x\\\mu x\end{pmatrix}$, non nul car $x\ne 0$, est donc vecteur propre de $N$ associé à $\mu$.

### Q39
#### Solution
$M$ diagonalisable et inversible : il existe une base $(x_i)_{1\le i\le n}$ de $\mathbb C^n$ et des $\lambda_i\ne 0$ tels que $Mx_i=\lambda_i x_i$. Pour chaque $i$, soit $\mu_i$ une racine carrée de $\lambda_i$. Les $2n$ vecteurs $\begin{pmatrix}x_i\\\mu_i x_i\end{pmatrix}$ et $\begin{pmatrix}x_i\\-\mu_i x_i\end{pmatrix}$ sont vecteurs propres de $N$ (Q38). Ils forment une base de $\mathbb C^{2n}$ : si $\sum_i\left(\alpha_i\begin{pmatrix}x_i\\\mu_i x_i\end{pmatrix}+\beta_i\begin{pmatrix}x_i\\-\mu_i x_i\end{pmatrix}\right)=0$, alors $\sum_i(\alpha_i+\beta_i)x_i=0$ et $\sum_i\mu_i(\alpha_i-\beta_i)x_i=0$, d'où $\alpha_i+\beta_i=0$ et $\mu_i(\alpha_i-\beta_i)=0$, soit $\alpha_i=\beta_i=0$ puisque $\mu_i\ne 0$ (car $\lambda_i\ne 0$). Donc **$N$ est diagonalisable**. Enfin $0\notin\mathrm{Sp}(N)$ d'après Q37 (car $0\notin\mathrm{Sp}(M)$), donc **$N$ est inversible**.

**II.2 — Application à un système différentiel, cas $n=2$.**

### Q40
#### Solution
Posons $X=\begin{pmatrix}x_1\\x_2\\x_1'\\x_2'\end{pmatrix}$. Le système (2) s'écrit $X'=BX$ avec

$$B=\begin{pmatrix}0_2&I_2\\A_2(\alpha,\beta)&0_2\end{pmatrix},\qquad (\alpha,\beta)=(-2,1)$$

car $x_1''=-2x_1+x_2$ et $x_2''=x_1-2x_2$, c'est-à-dire $A_2(-2,1)=\begin{pmatrix}-2&1\\1&-2\end{pmatrix}$. Par le théorème de Cauchy linéaire à coefficients constants, les solutions sont définies sur $\mathbb R$ tout entier et forment un **espace vectoriel de dimension 4** (l'application $X\mapsto X(0)$ est un isomorphisme sur $\mathbb R^4$).

### Q41
#### Solution
Par Q37 appliquée à $M=A_2(-2,1)$ : $\mathrm{Sp}(B)=\{\mu\ ;\ \mu^2\in\mathrm{Sp}(A_2(-2,1))\}$. D'après Q32, $\mathrm{Sp}(A_2(-2,1))=\{-2+2\cos\frac{j\pi}{3}\ ;\ j=1,2\}=\{-1,-3\}$. Donc :

$$\boxed{\mathrm{Sp}(B)=\{\pm i,\ \pm i\sqrt3\}}$$

Quatre valeurs propres distinctes dans $\mathbb C$ : **$B$ est diagonalisable** dans $M_4(\mathbb C)$.

### Q42
#### Solution
Vecteurs propres de $A_2(-2,1)$ : pour $-3$, $x=\begin{pmatrix}1\\-1\end{pmatrix}$ ; pour $-1$, $x=\begin{pmatrix}1\\1\end{pmatrix}$. D'après Q38, pour $\mu$ tel que $\mu^2=\lambda$, $\begin{pmatrix}x\\\mu x\end{pmatrix}$ est vecteur propre de $B$. En choisissant les colonnes de sorte que la première ligne ne comporte que des 1 :

$$P=\begin{pmatrix}1&1&1&1\\-1&-1&1&1\\-i\sqrt3&i\sqrt3&-i&i\\i\sqrt3&-i\sqrt3&-i&i\end{pmatrix}$$

$$D=\begin{pmatrix}-i\sqrt3&0&0&0\\0&i\sqrt3&0&0\\0&0&-i&0\\0&0&0&i\end{pmatrix}$$

Les colonnes de $P$ sont des vecteurs propres associés à des valeurs propres distinctes, donc $P$ est inversible et :

$$\boxed{B=PDP^{-1}}$$

### Q43
#### Solution
Le système $Y'=DY$ se découple : $y_k'=d_k y_k$ pour $k=1,\dots,4$. D'où :

$$\boxed{Y(t)=\begin{pmatrix}C_1e^{-i\sqrt3\,t}\\C_2e^{i\sqrt3\,t}\\C_3e^{-it}\\C_4e^{it}\end{pmatrix},\qquad (C_1,C_2,C_3,C_4)\in\mathbb C^4}$$

### Q44
#### Solution
On a $X=PY$, donc $Y(0)=P^{-1}X(0)$ avec $X(0)=\begin{pmatrix}1\\0\\0\\0\end{pmatrix}$. La résolution de $P\,Y(0)=X(0)$ (somme et différence des deux premières équations, etc.) donne :

$$Y(0)=\begin{pmatrix}1/4\\1/4\\1/4\\1/4\end{pmatrix}$$

Alors $x_1(t)$ et $x_2(t)$ sont les deux premières composantes de $PY(t)$ :

$$x_1(t)=\frac{e^{-i\sqrt3 t}+e^{i\sqrt3 t}+e^{-it}+e^{it}}{4}$$

$$x_2(t)=\frac{-e^{-i\sqrt3 t}-e^{i\sqrt3 t}+e^{-it}+e^{it}}{4}$$

c'est-à-dire :

$$\boxed{x_1(t)=\frac{\cos t+\cos(\sqrt3\,t)}{2}}$$

$$\boxed{x_2(t)=\frac{\cos t-\cos(\sqrt3\,t)}{2}}$$

Vérification des conditions initiales : $x_1(0)=1$, $x_2(0)=0$, $x_1'(0)=x_2'(0)=0$.

## Bilan

- **Problème 1** : pour dériver sous une intégrale/série dépendant d'un paramètre, majorer la dérivée $p$-ième par une fonction intégrable/sommable indépendante de $x$ ($|e^{i\theta}|=1$ pour $\theta$ réel, d'où les dominations $t^{2p}e^{-t}$ et $k^{2p}e^{-k}$) ; rayon de convergence de $\sum \frac{f^{(p)}(0)}{p!}x^p$ par la règle de d'Alembert ($f^{(p)}(0)=i^p(2p)!$) ou par minoration du terme général ($|a_px^p|\ge(p|x|/e)^p$) : $R=0$, fonctions $C^\infty$ non développables en série entière en 0. Théorème de Borel : Leibniz (Q14), dérivées en 0 nulles jusqu'au rang $n-1$ (Q15), borne de dérivation (Q16), convergence normale des séries de dérivées (Q17), puis construction récursive des $a_p$ (Q19). Formules utiles : $\phi_1^{(p)}$ par décomposition en éléments simples (Q9–Q11) et inégalité de Q12–Q13.
- **Problème 2** : localisation des valeurs propres par la norme ligne (Q21, type Gershgorin) ; matrice tridiagonale $A_n(0,1)$ : récurrence sur le polynôme caractéristique (Q25), polynômes de Tchebychev de seconde espèce $U_n(\cos\theta)=\frac{\sin((n+1)\theta)}{\sin\theta}$ (Q26), spectre $\{2\cos\frac{j\pi}{n+1}\}$ simple (Q27), vecteurs propres $(\sin(k\theta_j))_k$ via les suites récurrentes linéaires d'ordre 2 (Q28–Q31) ; $A_n(\alpha,\beta)=\alpha I_n+\beta A_n(0,1)$ (Q32). Matrices par blocs : astuce $\begin{pmatrix}A&B\\C&D\end{pmatrix}\begin{pmatrix}D&0\\-C&I\end{pmatrix}$ (Q33), régularisation $D+\frac1p I$ (Q35–Q36), $N^2=\mathrm{diag}(M,M)$ et $\mathrm{Sp}(N)=\{\mu:\mu^2\in\mathrm{Sp}(M)\}$ (Q37), vecteurs propres $\binom{x}{\mu x}$ (Q38–Q39). Application : système du second ordre mis sous la forme $X'=BX$ (Q40), diagonalisation (Q41–Q42), résolution (Q43–Q44).
- **Pré-requis à revoir** : théorèmes de dérivation (intégrales à paramètre, séries de fonctions), séries entières et rayon de convergence, formules de Leibniz et de dérivation composée, récurrences linéaires d'ordre 2, réduction des matrices (symétriques réelles, diagonalisabilité), déterminants par blocs, théorème de Cauchy linéaire.
- **Limites de la source** : pas de rapport du jury dans le dossier ; l'énoncé, lu sur le PDF officiel, ne comporte aucune figure.
