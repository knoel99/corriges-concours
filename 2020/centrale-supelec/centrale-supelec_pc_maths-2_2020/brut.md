# Centrale-Supélec PC — Maths 2 2020 · Corrigé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | GPT-6.2 Astra | max · vitesse non renseignée | non renseignée | — |

## Présentation du sujet

L'épreuve dure 4 heures, calculatrice autorisée. Ses 40 questions étudient la fonction caractéristique $\phi_X(t)=\mathbb E(e^{itX})$ d'une variable aléatoire réelle discrète. La partie I établit ses premières propriétés. La partie II retrouve la loi de $X$ à partir de $\phi_X$. Les parties III et IV relient respectivement les moments de $X$ aux dérivées de $\phi_X$ et à son développement en série entière.

## Partie I — Fonction caractéristique d'une variable aléatoire réelle

**I.A — Premières propriétés**

### Q1
#### Solution

Pour $t\in\mathbb R$, on applique le théorème du transfert à la fonction $x\mapsto e^{itx}$ sur l'image finie de $X$. Il vient
$$\boxed{\phi_X(t)=\sum_{k=1}^{r}a_k e^{itx_k}.}$$

### Q2
#### Solution

Les événements $\{X=x_n\}$ forment une partition de $\Omega$, donc les $a_n$ sont positifs ou nuls et de somme 1. Pour tout $t\in\mathbb R$,
$$\sum_{n=0}^{\infty}\left|a_n e^{itx_n}\right|=1.$$
La convergence absolue permet d'appliquer le transfert dénombrable. Ainsi **$\phi_X$ est définie sur $\mathbb R$** et
$$\boxed{\phi_X(t)=\sum_{n=0}^{\infty}a_n e^{itx_n}.}$$

### Q3
#### Solution

Dans le cas fini, Q1 donne une somme finie de fonctions continues. Dans le cas dénombrable, le terme d'indice $n$ est continu et son module est majoré sur $\mathbb R$ par $a_n$. La série de Q2 converge donc normalement, en particulier uniformément, sur $\mathbb R$. Dans les deux cas, **$\phi_X$ est continue sur $\mathbb R$.**

### Q4
#### Solution

L'identité $e^{it(aX+b)}=e^{itb}e^{i(at)X}$ et la linéarité de l'espérance donnent
$$\boxed{\phi_Y(t)=e^{itb}\phi_X(at).}$$

### Q5
#### Solution

Puisque $X$ est réelle, $e^{-itX}$ est le conjugué de $e^{itX}$. L'espérance commute avec la conjugaison, d'où
$$\boxed{\phi_X(-t)=\overline{\phi_X(t)}.}$$
La parité équivaut donc à ce que chaque $\phi_X(t)$ soit égal à son conjugué, soit
$$\boxed{\phi_X\text{ est paire}\ \Longleftrightarrow\ \phi_X(\mathbb R)\subset\mathbb R.}$$

**I.B — Trois exemples**

### Q6
#### Solution

La masse de $k$ vaut $\binom nk p^k q^{n-k}$ pour $0\le k\le n$. En Q1, le terme d'indice $k$ s'écrit donc $\binom nk(pe^{it})^k q^{n-k}$. La formule du binôme donne
$$\boxed{\phi_X(t)=(q+pe^{it})^n.}$$

### Q7
#### Solution

Pour la loi géométrique sur $\mathbb N^*$, posons $q=1-p$. La masse de $k\ge1$ est $p q^{k-1}$. La série de Q2 est géométrique après extraction du facteur $pe^{it}$ ; sa raison $qe^{it}$ est de module $q<1$. Ainsi
$$\boxed{\phi_X(t)=\frac{pe^{it}}{1-qe^{it}}.}$$

### Q8
#### Solution

La masse de $k\in\mathbb N$ étant $e^{-\lambda}\lambda^k/k!$, on obtient
$$\phi_X(t)=e^{-\lambda}\sum_{k=0}^{\infty}\frac{(\lambda e^{it})^k}{k!}.$$
La série exponentielle donne
$$\boxed{\phi_X(t)=\exp\!\bigl(\lambda(e^{it}-1)\bigr).}$$

**I.C — Image de $\phi_X$**

### Q9
#### Solution

Dans la somme de Q1 ou de Q2, le module de chaque terme est la masse correspondante. L'inégalité triangulaire donne donc
$$\boxed{|\phi_X(t)|\le 1.}$$

### Q10
#### Solution

Si $x\in a+\frac{2\pi}{t_0}\mathbb Z$, alors $e^{it_0x}=e^{it_0a}$. Par l'hypothèse sur l'image de $X$, $e^{it_0X}$ est constante. Son espérance vaut $e^{it_0a}$, d'où **$|\phi_X(t_0)|=1$.**

### Q11
#### Solution

Comme $\phi_X(t_0)$ est de module 1, il existe $\theta\in\mathbb R$ tel que $\phi_X(t_0)=e^{i\theta}$. Prenons $a=\theta/t_0$, ce qui est possible car $t_0\ne0$. En multipliant la série de Q2 en $t_0$ par $e^{-it_0a}$, on obtient
$$\boxed{\sum_{n=0}^{\infty}a_n\exp\!\bigl(i(t_0x_n-t_0a)\bigr)=1.}$$

### Q12
#### Solution

Par convergence absolue, on peut prendre la partie réelle terme à terme en Q11. On obtient une somme de cosinus pondérés égale à 1. En la retranchant de $\sum_{n\ge0}a_n=1$, il vient
$$\boxed{\sum_{n=0}^{\infty}a_n\bigl(1-\cos(t_0x_n-t_0a)\bigr)=0.}$$

### Q13
#### Solution

Chaque terme de cette dernière série est positif ou nul, donc nul. Si $a_n\ne0$, il vient $\cos(t_0(x_n-a))=1$. L'argument appartient alors à $2\pi\mathbb Z$, d'où
$$\boxed{a_n\ne0\ \Longrightarrow\ x_n\in a+\frac{2\pi}{t_0}\mathbb Z.}$$

### Q14
#### Solution

Notons $L=a+\frac{2\pi}{t_0}\mathbb Z$. D'après Q13, toutes les masses associées à des $x_n\notin L$ sont nulles. Par additivité dénombrable, $\mathbb P(X\notin L)=0$, soit
$$\boxed{\mathbb P\!\left(X\in a+\frac{2\pi}{t_0}\mathbb Z\right)=1.}$$

## Partie II — Fonction caractéristique et loi d'une variable aléatoire

**II.A — Première méthode**

**II.A.1) Image finie**

### Q15
#### Solution

Pour $T>0$ et $d\ne0$, l'intégration de $t\mapsto e^{itd}$ donne
$$\frac{1}{2T}\int_{-T}^T e^{itd}\,\mathrm dt=\frac{\sin(Td)}{Td}.$$
Pour $d=0$, la moyenne vaut 1. Elle est donc égale à $\operatorname{sinc}(Td)$ dans les deux cas. En intégrant la somme finie de Q1 multipliée par $e^{-imt}$, on trouve
$$\boxed{V_m(T)=\sum_{n=1}^{r}a_n\operatorname{sinc}\!\bigl(T(x_n-m)\bigr).}$$

### Q16
#### Solution

Pour $x_n\ne m$, le sinus est borné et $|T(x_n-m)|$ tend vers l'infini : le sinus cardinal tend vers 0. Pour $x_n=m$, il vaut constamment 1. La somme étant finie, sa limite est la masse de $m$, nulle si $m\notin X(\Omega)$. Ainsi
$$\boxed{\lim_{T\to+\infty}V_m(T)=\mathbb P(X=m).}$$

**II.A.2) Image dénombrable**

### Q17
#### Solution

Pour $T>0$ fixé, la série de terme général $a_n e^{it(x_n-m)}$ converge normalement sur $[-T,T]$, par majoration par $a_n$. On peut donc l'intégrer terme à terme. Le calcul de Q15 donne
$$V_m(T)=\sum_{n=0}^{\infty}a_n\operatorname{sinc}\!\bigl(T(x_n-m)\bigr).$$
Par définition de $g_n$, on a bien
$$\boxed{V_m(T)=\sum_{n=0}^{\infty}g_n(1/T).}$$

### Q18
#### Solution

La fonction $g_n$ est continue pour $h>0$. Lorsque $x_n=m$, elle est constante égale à $a_n$. Sinon, son module est majoré par $a_n h/|x_n-m|$, qui tend vers 0 avec $h$. Le prolongement continu à $\mathbb R_+$ est donc obtenu en posant
$$\boxed{\widetilde g_n(0)=a_n\mathbf{1}_{\{x_n=m\}}.}$$

### Q19
#### Solution

La borne $|\operatorname{sinc}|\le1$ et la valeur en 0 donnent $|\widetilde g_n(h)|\le a_n$ sur $\mathbb R_+$. Comme les $a_n$ sont sommables, la série des $\widetilde g_n$ converge normalement sur $\mathbb R_+$. Ses termes étant continus, **$G$ est définie et continue sur $\mathbb R_+$.**

### Q20
#### Solution

Par Q17, $V_m(T)=G(1/T)$. La continuité de $G$ en 0 donne pour limite $G(0)$, somme des $a_n\mathbf{1}_{\{x_n=m\}}$. Par conséquent,
$$\boxed{\lim_{T\to+\infty}V_m(T)=\mathbb P(X=m).}$$

**II.A.3) Application**

### Q21
#### Solution

Pour tout réel $m$, les moyennes $V_m(T)$ calculées à partir de $\phi_X$ et de $\phi_Y$ sont identiques. Leurs limites, données par Q16 ou Q20 suivant l'image de chaque variable, vérifient
$$\boxed{\mathbb P(X=m)=\mathbb P(Y=m).}$$
Les deux lois sont concentrées sur l'ensemble au plus dénombrable $X(\Omega)\cup Y(\Omega)$. En sommant les masses sur toute partie de cet ensemble, on conclut que **$X$ et $Y$ ont la même loi.**

**II.B — Deuxième méthode**

### Q22
#### Solution

Pour $t\ne0$, on soustrait les séries entières des deux exponentielles, dont les termes constants s'annulent, puis on divise par $2it$. Il vient
$$K_{a,b}(t)=\frac12\sum_{j=0}^{\infty}\frac{i^j(b^{j+1}-a^{j+1})}{(j+1)!}\,t^j.$$
Le terme constant vaut $(b-a)/2$, en accord avec la valeur prescrite en 0. La série a un rayon infini par la convergence absolue des séries exponentielles. Ainsi **$K_{a,b}$ est de classe $C^\infty$ sur $\mathbb R$.**

### Q23
#### Solution

Pour tout $t$, y compris $t=0$, on a
$$K_{a,x}(t)=\frac12\int_a^x e^{itu}\,\mathrm du.$$
La dérivée en $x$ de l'intégrande de $F_N$ est donc $\frac12e^{itx}$. Elle est continue en $(t,x)$ et majorée en module par $1/2$, intégrable sur $[-N,N]$. La dérivation sous le signe intégral montre que $F_N$ est de classe $C^1$. L'intégration de l'exponentielle, avec sa valeur en $x=0$, donne
$$\boxed{F_N'(x)=N\operatorname{sinc}(Nx).}$$
Pour $N=0$, les deux membres sont nuls.

### Q24
#### Solution

Puisque $F_N(a)=0$, on intègre $F_N'$ de $a$ à $b$. Pour $N>0$, le changement de variable $s=Nx$ donne
$$\boxed{\int_{-N}^N K_{a,b}(t)\,\mathrm dt=\int_{Na}^{Nb}\operatorname{sinc}(s)\,\mathrm ds.}$$
L'identité reste vraie pour $N=0$, avec deux intégrales nulles.

### Q25
#### Solution

Le sinus cardinal est continu sur $[0,1]$. Pour $A>1$, une intégration par parties donne
$$\int_1^A\frac{\sin s}{s}\,\mathrm ds
=\left[-\frac{\cos s}{s}\right]_1^A-\int_1^A\frac{\cos s}{s^2}\,\mathrm ds.$$
Le terme de bord a une limite finie et la dernière intégrale converge absolument par majoration par $1/s^2$. Ainsi **l'intégrale de $\operatorname{sinc}$ sur $[0,+\infty[$ converge.**

### Q26
#### Solution

Posons $S(u)=\int_0^u\operatorname{sinc}(s)\,\mathrm ds$. Le sinus cardinal étant pair, $S$ est impaire. Par la valeur admise, $S$ tend vers $\pi/2$ en $+\infty$, donc vers $-\pi/2$ en $-\infty$. D'après Q24, l'intégrale demandée vaut $S(Nb)-S(Na)$. Avec $\operatorname{sgn}(0)=0$, on obtient
$$\boxed{\lim_{N\to\infty}\int_{-N}^N K_{a,b}(t)\,\mathrm dt
=\frac{\pi}{2}\bigl(\operatorname{sgn}(b)-\operatorname{sgn}(a)\bigr).}$$
Pour $a<b$, cette limite vaut **$\pi$ si $a<0<b$, $\pi/2$ si l'une des bornes est nulle et 0 si les bornes sont de même signe strict.**

### Q27
#### Solution

On prend $a<b$ comme en Q26. Pour tout réel $x$, y compris au point $t=0$ du noyau, on a
$$e^{-itx}K_{a,b}(t)=K_{a-x,b-x}(t).$$
En développant $\phi_X(-t)$ selon Q1, l'intégrale se décompose en une somme finie d'intégrales de noyaux translatés, de poids $a_j$. Les bornes $a-x_j$ et $b-x_j$ sont non nulles. Par Q26, la limite de l'intégrale d'indice $j$, avant pondération, vaut $\pi$ si $a<x_j<b$, et 0 sinon. Ainsi
$$\boxed{\lim_{N\to\infty}\frac1\pi\int_{-N}^N\phi_X(-t)K_{a,b}(t)\,\mathrm dt
=\mathbb P(a<X<b).}$$
Sans l'ordre implicite des bornes, il faut orienter la formule : si $b<a$, le noyau change de signe par échange de $a,b$ et la limite est $-\mathbb P(b<X<a)$. Pour $a=b$, elle est nulle.

## Partie III — Régularité de $\phi_X$

**III.A — Hypothèse d'un moment d'ordre $k$**

### Q28
#### Solution

Si $|x|\le1$, alors $|x|^j\le1$. Si $|x|>1$, alors $|x|^j\le|x|^k$ puisque $j\le k$. Ainsi
$$\boxed{|x|^j\le 1+|x|^k.}$$
L'existence du moment d'ordre $k$ signifie que $\mathbb E(|X|^k)$ est finie. La majoration précédente, appliquée à $X$, assure que **$X$ admet un moment d'ordre $j$.**

### Q29
#### Solution

Le terme $u_n(t)=a_ne^{itx_n}$ est de classe $C^\infty$. Sa dérivée d'ordre $j$ est $a_n(ix_n)^je^{itx_n}$. Pour $1\le j\le k$, son module est majoré par $a_n|x_n|^j$, terme général d'une série convergente d'après Q28. La série initiale converge normalement par Q2, et il en va de même des séries dérivées jusqu'à l'ordre $k$. Par dérivations successives terme à terme, **$\phi_X$ est de classe $C^k$ sur $\mathbb R$** et
$$\phi_X^{(k)}(t)=\sum_{n=0}^{\infty}a_n(ix_n)^k e^{itx_n}.$$
Par transfert, cette expression s'écrit aussi
$$\boxed{\phi_X^{(k)}(t)=i^k\mathbb E\!\left(X^k e^{itX}\right).}$$

### Q30
#### Solution

En évaluant la dérivée de Q29 en 0, le facteur exponentiel vaut 1. Ainsi
$$\boxed{\mathbb E(X^k)=i^{-k}\phi_X^{(k)}(0).}$$

**III.B — Hypothèse $\phi_X\in C^2$**

### Q31
#### Solution

La formule de Taylor-Young à l'ordre 2 donne
$$\phi_X(\pm 2h)=\phi_X(0)\pm2h\phi_X'(0)+2h^2\phi_X''(0)+o(h^2).$$
Dans le numérateur de $f(h)$, les termes constants et linéaires s'annulent ; il reste $-4h^2\phi_X''(0)+o(h^2)$. Donc
$$\boxed{\lim_{h\to0^+}f(h)=-\phi_X''(0).}$$

### Q32
#### Solution

Les séries de Q2 aux points $0,2h,-2h$ sont absolument convergentes. Dans leur combinaison donnant le numérateur de $f$, le coefficient de $a_n$ est $2-e^{2ihx_n}-e^{-2ihx_n}$, soit $4\sin^2(hx_n)$. Par division,
$$\boxed{f(h)=\sum_{n=0}^{\infty}a_n\frac{\sin^2(hx_n)}{h^2}.}$$
L'égalité vaut pour $h>0$ et, par le prolongement pair donné par le même quotient, pour tout $h\ne0$.

### Q33
#### Solution

Les termes de Q32 sont positifs ou nuls. Pour tout entier $M\ge0$, leur somme jusqu'à $M$ est donc majorée par $f(h)$. À $M$ fixé, on fait tendre $h$ vers $0^+$ ; le quotient $\sin(hx_n)/h$ tend vers $x_n$. Par Q31,
$$\sum_{n=0}^M a_n x_n^2\le -\phi_X''(0).$$
Le majorant est réel et fini comme limite de $f$. Les sommes partielles sont croissantes et majorées, donc la série converge. Ainsi **$X$ admet un moment d'ordre 2.**

**III.C — Passage de l'ordre $2k$ à l'ordre $2k+2$**

### Q34
#### Solution

Si $k=0$, on a $X^0=1$ et $\alpha=1$. Si $k\ge1$ et $\alpha=0$, la série à termes positifs ou nuls $\sum_n a_n x_n^{2k}$ est de somme nulle. Chaque valeur de masse non nulle est donc égale à 0. Ainsi **$\alpha=0$ entraîne $X=0$ presque sûrement.**

### Q35
#### Solution

Pour $\alpha>0$, les poids $a_n x_n^{2k}/\alpha$ sont positifs ou nuls et de somme 1. La série de Q2 pour $Y$ est donc la série de Q29 à l'ordre $2k$ pour $X$, divisée par $\alpha i^{2k}$. Il vient
$$\boxed{\phi_Y(t)=\frac{(-1)^k}{\alpha}\,\phi_X^{(2k)}(t).}$$
Pour $k=0$, c'est l'égalité des fonctions caractéristiques de deux lois identiques. Comme $\phi_X$ est de classe $C^{2k+2}$, **$\phi_Y$ est de classe $C^2$ sur $\mathbb R$.**

### Q36
#### Solution

Par Q33 appliquée à la loi de Q35, son moment d'ordre 2 est fini. Par transfert,
$$\mathbb E(Y^2)=\frac1\alpha\sum_{n=0}^{\infty}a_n x_n^{2k+2}.$$
Ainsi **$X$ admet un moment d'ordre $2k+2$.** L'argument de Q31–Q33 s'applique directement à la série de poids $a_n x_n^{2k}/\alpha$ : la conclusion ne dépend pas de la réalisation de cette loi sur l'espace initial.

### Q37
#### Solution

Raisonnons par récurrence sur $k\ge1$. Pour $k=1$, le résultat est Q33. Supposons-le vrai au rang $k$ et supposons $\phi_X$ de classe $C^{2k+2}$. Elle est en particulier de classe $C^{2k}$, donc $X$ admet un moment d'ordre $2k$. Si ce moment est nul, Q34 donne $X=0$ presque sûrement. Sinon Q35–Q36 s'appliquent. Dans les deux cas, le moment d'ordre $2k+2$ existe. D'où
$$\boxed{\phi_X\in C^{2k}(\mathbb R)\ \Longrightarrow\ \mathbb E(|X|^{2k})<\infty.}$$

## Partie IV — Développement en série entière de $\phi_X$

**IV.A — Image finie**

### Q38
#### Solution

Dans Q1, on développe chaque $e^{itx_j}$ en série entière de rayon infini. La somme sur $j$ étant finie, on peut regrouper les coefficients de $t^n$. Par transfert, $\sum_{j=1}^r a_j x_j^n=\mathbb E(X^n)$. Ainsi, sur tout $\mathbb R$,
$$\boxed{\phi_X(t)=\sum_{n=0}^{\infty}\frac{(it)^n}{n!}\,\mathbb E(X^n).}$$

**IV.B — Image dénombrable**

### Q39
#### Solution

Appliquons la formule de Taylor avec reste intégral entre 0 et 1 à $u\mapsto e^{iuy}$. On obtient
$$e^{iy}-\sum_{k=0}^{n}\frac{(iy)^k}{k!}
=\frac{(iy)^{n+1}}{n!}\int_0^1(1-u)^n e^{iuy}\,\mathrm du.$$
Le module de l'exponentielle est 1 et l'intégrale de $(1-u)^n$ vaut $1/(n+1)$. Par conséquent,
$$\boxed{\left|e^{iy}-\sum_{k=0}^n\frac{(iy)^k}{k!}\right|\le\frac{|y|^{n+1}}{(n+1)!}.}$$

### Q40
#### Solution

Pour $m\ge1$, notons $P_{m-1}(t)$ la somme des termes d'indices 0 à $m-1$ du développement demandé. Appliquons Q39 à $y=tX$. Tous les moments utilisés sont finis ; par linéarité de l'espérance et inégalité triangulaire,
$$|\phi_X(t)-P_{m-1}(t)|\le \frac{|t|^m}{m!}\,\mathbb E(|X|^m).$$
Par l'hypothèse de croissance, le membre de droite est majoré pour $m$ assez grand par $C(|t|/R)^m m^m/m!$, avec $C$ indépendant de $t$ et de $m$. La formule de Stirling donne
$$\frac{m^m}{m!}\sim\frac{e^m}{\sqrt{2\pi m}}.$$
Pour $|t|\le R/e$, l'erreur est donc uniformément en $O(m^{-1/2})$ et tend vers 0, bornes comprises. Ainsi
$$\boxed{\forall t\in[-R/e,R/e],\qquad \phi_X(t)=\sum_{k=0}^{\infty}\frac{(it)^k}{k!}\,\mathbb E(X^k).}$$

## Bilan

La moyenne de $\phi_X(t)e^{-imt}$ sur $[-T,T]$ restitue à la limite la masse de $m$ : la fonction caractéristique détermine la loi. Un moment absolu d'ordre $k$ assure la régularité $C^k$, et la réciproque est établie aux ordres pairs. Enfin, sous la majoration des moments de IV.B, les polynômes de Taylor convergent vers $\phi_X$ sur l'intervalle fermé annoncé.
