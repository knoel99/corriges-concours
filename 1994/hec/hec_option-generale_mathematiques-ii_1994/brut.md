# HEC Option générale — Mathématiques II 1994 · Corrigé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | GPT-6.2 Astra | max · vitesse non renseignée | non renseignée | — |

## Présentation du sujet

Pour $a>0$, on étudie sur $]0,+\infty[$ la fonction
$$
f_a(x)=\frac1x-e^{-ax}.
$$
La partie I détermine ses zéros, ses variations et le comportement de son minimum lorsque $a$ tend vers $0$. La partie II montre que $f_a(\ell)$ représente, en proportion du nombre d'individus, le surcoût moyen du poolage par groupes de taille $\ell$ par rapport aux tests individuels. Il s'agit alors de minimiser cette quantité sur les entiers.

## Partie I — Étude de $f_a$

### Q1
#### Solution
**I.1.a)** Pour $g(x)=\ln(x)/x$, la dérivée est
$$
g'(x)=\frac{1-\ln x}{x^2}.
$$
En $0^+$, $g$ tend vers $-\infty$ ; en $+\infty$, elle tend vers $0$ par croissances comparées. D'où le tableau :
$$
\begin{array}{c|ccccc}
x&0^+&&e&&+\infty\\ \hline
g'(x)&&+&0&-&\\
g(x)&-\infty&\nearrow&1/e&\searrow&0
\end{array}
$$
La courbe coupe l'axe des abscisses en $1$, admet une tangente horizontale en son sommet et a pour asymptotes $x=0$ et, en $+\infty$, $y=0$. Tracé sans échelle :

```text
      y
      ↑
  1/e │           ●
      │        ╭─╯ ╰────╮
      │      ╱           ╰──────── …
    0 ┼────●──────────────────────────→ x
      │   ╱1      e
      │  ╱
      │ ↓
```

### Q2
#### Solution
**I.1.b)** Soit $0<a<1/e$. Sur $[1,e]$, $g$ est continue et strictement croissante de $0$ à $1/e$. Sur $[e,+\infty[$, elle est continue et strictement décroissante de $1/e$ vers $0$. Enfin $g\le 0$ sur $]0,1]$. L'équation $g(x)=a$ a donc **exactement deux solutions**, avec
$$
\boxed{1<u(a)<e<v(a)}.
$$

### Q3
#### Solution
**I.1.c)** Le maximum de $g$ est $1/e$, atteint seulement en $e$. Pour $a>0$, le nombre de solutions de $(E_a)$ est donc **deux** si $a<1/e$, **une** si $a=1/e$ (la solution est $e$), **zéro** si $a>1/e$.

### Q4
#### Solution
**I.2.a)** La fonction $h_a(x)=2\ln x+\ln a-ax$ a pour dérivée $h_a'(x)=2/x-a$. Elle tend vers $-\infty$ en $0^+$ et en $+\infty$ ; en cette dernière borne, $\ln x=o(x)$. Son maximum vaut
$$
h_a(2/a)=\ln\left(\frac{4}{ae^2}\right).
$$
Ainsi :
$$
\begin{array}{c|ccccc}
x&0^+&&2/a&&+\infty\\ \hline
h_a'(x)&&+&0&-&\\
h_a(x)&-\infty&\nearrow&\ln(4/(ae^2))&\searrow&-\infty
\end{array}
$$

### Q5
#### Solution
**I.2.b)** Si $0<a<4/e^2$, le maximum de $h_a$ est strictement positif. Par continuité et stricte monotonie sur chacune des deux branches, $h_a$ s'annule exactement deux fois, avec
$$
\boxed{0<r(a)<\frac2a<s(a)}.
$$

### Q6
#### Solution
**I.2.c)** Si $a=4/e^2$, le maximum est nul : $2/a$ est l'unique solution de $(F_a)$. Si $a>4/e^2$, le maximum est négatif : il n'y a aucune solution. Avec la question précédente, les nombres de solutions sont donc **deux, une, zéro** selon que $a$ est inférieur, égal ou supérieur à $4/e^2$.

### Q7
#### Solution
**I.3)** Pour $0<a<b$ et $x>0$, on a $0<e^{-bx}<e^{-ax}<1$. En retranchant ces termes à $1/x$, on obtient
$$
\boxed{\frac1x-1<f_a(x)<f_b(x)<\frac1x}.
$$

### Q8
#### Solution
**I.4.a)** Lorsque $x\to0^+$, $e^{-ax}\to1$ tandis que $1/x\to+\infty$. Ainsi
$$
\boxed{\lim_{x\to0^+}f_a(x)=+\infty}.
$$

### Q9
#### Solution
**I.4.b)** Comme $xe^{-ax}\to0$ en $+\infty$, le produit $xf_a(x)=1-xe^{-ax}$ tend vers $1$. Ainsi $f_a(x)\sim 1/x$ et
$$
\boxed{\lim_{x\to+\infty}f_a(x)=0}
$$
par valeurs positives.

### Q10
#### Solution
**I.5.a)** Le produit $xe^{ax}f_a(x)=e^{ax}-x$ a le signe de $ax-\ln x$, par stricte croissance du logarithme. Or $ax-\ln x=x(a-g(x))$. Les facteurs retirés étant positifs,
$$
\boxed{\operatorname{sgn}(f_a(x))=\operatorname{sgn}(a-g(x))}.
$$

### Q11
#### Solution
**I.5.b)** Le tableau de variation de $g$ donne le tableau de signes suivant, où $u=u(a)$ et $v=v(a)$ lorsqu'ils existent :

| Paramètre | $f_a(x)>0$ | $f_a(x)=0$ | $f_a(x)<0$ |
|---|---|---|---|
| $0<a<1/e$ | $]0,u[\,\cup\,]v,+\infty[$ | $u$, $v$ | $]u,v[$ |
| $a=1/e$ | $]0,e[\,\cup\,]e,+\infty[$ | $e$ | Nulle part |
| $a>1/e$ | $]0,+\infty[$ | Nulle part | Nulle part |

### Q12
#### Solution
**I.6.a)** La dérivation donne
$$
\begin{aligned}
x^2 f_a'(x)&=ax^2e^{-ax}-1\\
&=e^{h_a(x)}-1.
\end{aligned}
$$
Comme $x^2>0$ et que l'exponentielle est strictement croissante, **$f_a'(x)$ et $h_a(x)$ ont le même signe**.

### Q13
#### Solution
**I.6.b)** Si $a\ge 4/e^2$, la dérivée est négative, sauf en $2/a$ où elle s'annule dans le cas d'égalité. La fonction est strictement décroissante dans les deux cas :
$$
\begin{array}{c|ccc}
x&0^+&&+\infty\\ \hline
f_a(x)&+\infty&\searrow&0
\end{array}
$$

Si $0<a<4/e^2$, la dérivée est strictement positive entre $r=r(a)$ et $s=s(a)$, strictement négative à l'extérieur. D'où :
$$
\begin{array}{c|ccccccc}
x&0^+&&r&&s&&+\infty\\ \hline
f_a'(x)&&-&0&+&0&-&\\
f_a(x)&+\infty&\searrow&f_a(r)&\nearrow&f_a(s)&\searrow&0
\end{array}
$$

### Q14
#### Solution
**I.7.a)** Soit $0<a<1/e$. Comme $1/e<4/e^2$, les deux points critiques existent. En un zéro $z$ de $f_a$, on a $e^{-az}=1/z$ et $az=\ln z$. Il vient
$$
f_a'(z)=\frac{\ln z-1}{z^2}.
$$
Ainsi $f_a'(u)<0$ et $f_a'(v)>0$, puisque $u<e<v$. Le tableau de la dérivée impose $r<v<s$, puis $u<r$. Donc
$$
\boxed{u(a)<r(a)<v(a)<s(a)}.
$$
Sur $]u,v[$, $f_a$ décroît jusqu'à $r$ puis croît, et elle est non négative hors de cet intervalle. **Le minimum en $r(a)$ est strict, négatif et global.**

### Q15
#### Solution
**I.7.b)** La courbe descend de $+\infty$, coupe l'axe en $u$, atteint son minimum en $r$, recoupe l'axe en $v$ et atteint un maximum local positif en $s$. Elle redescend ensuite vers l'asymptote $y=0$. Les tangentes en $r$ et $s$ sont horizontales. Allure sans échelle :

```text
       y
       ↑╲
       │ ╲                       ╭─●─╮
       │  ╲                    ╱       ╰──────── …
     0 ┼───●─────────────────●─────────────────────→ x
       │    ╲              ╱
       │     ╰─────●─────╯
           u       r         v     s
```

### Q16
#### Solution
**I.8.a)** Écrivons $r=r(a)$. La relation $h_a(r)=0$ équivaut à $ar^2=e^{ar}$. En prenant la racine carrée positive :
$$
\boxed{r(a)=\frac{e^{a r(a)/2}}{\sqrt a}}.
$$

### Q17
#### Solution
**I.8.b)** Comme $ar<2$, l'identité $ar=\sqrt a\,e^{ar/2}$ donne $0<ar<e\sqrt a$. Ainsi $ar\to0$ lorsque $a\to0^+$. En revenant à $\sqrt a\,r=e^{ar/2}$, on obtient
$$
\boxed{\lim_{a\to0^+}\sqrt a\,r(a)=1}.
$$

### Q18
#### Solution
**I.8.c)** On a $r(a)\sim 1/\sqrt a$, donc $1/r(a)\to0$, tandis que $e^{-a r(a)}\to1$. Par différence,
$$
\boxed{\lim_{a\to0^+}m(a)=-1}.
$$

### Q19
#### Solution
**I.8.d)** L'écart à la limite s'écrit
$$
m(a)+1=\frac1{r(a)}+1-e^{-a r(a)}.
$$
Le premier terme est équivalent à $\sqrt a$. Comme $a r(a)\sim\sqrt a$ tend vers $0$, le terme $1-e^{-a r(a)}$ est lui aussi équivalent à $\sqrt a$. D'où
$$
\boxed{m(a)+1\sim 2\sqrt a}.
$$

## Partie II — Étude du poolage

### Q20
#### Solution
**II.1.a)** Les $n$ groupes sont tous testés une fois ; chacun des $X$ groupes positifs occasionne $\ell$ tests individuels supplémentaires. Donc
$$
\boxed{T=n+\ell X}.
$$

### Q21
#### Solution
**II.1.b)** Posons $q=1-p$. Le test de $H_i$ est négatif si et seulement si aucun des $\ell$ individus de $G_i$ n'est porteur. L'indépendance donne
$$
\boxed{\mathbb P(H_i\text{ négatif})=q^\ell}.
$$

### Q22
#### Solution
**II.1.c)** Les tests des groupes sont indépendants, car ils portent sur des ensembles disjoints d'individus indépendants. Chacun est positif avec la même probabilité $\theta=1-q^\ell$. Ainsi $X$ suit la **loi binomiale** $\mathcal B(n,\theta)$ :
$$
\mathbb P(X=k)=\binom nk(1-q^\ell)^k(q^\ell)^{n-k}
\qquad(0\le k\le n,\ k\in\mathbb Z).
$$
La probabilité est nulle pour les autres entiers, et
$$
\boxed{\mathbb E(X)=n(1-q^\ell)}.
$$

### Q23
#### Solution
**II.1.d)** Avec $a=-\ln(1-p)$, on a $q^\ell=e^{-a\ell}$. Comme $N=n\ell$,
$$
\begin{aligned}
\mathbb E(T)&=n+\ell n(1-e^{-a\ell})\\
&=N\left(1+\frac1\ell-e^{-a\ell}\right).
\end{aligned}
$$
Ainsi $\boxed{\mathbb E(T)=N(1+f_a(\ell))}$.

### Q24
#### Solution
**II.2.a)** L'hypothèse $0<p<1-3^{-1/3}$ donne $q^3>1/3$. Donc
$$
\boxed{f_a(3)=\tfrac13-q^3<0}.
$$
Pour $3\mid N$, on a $\mathbb E(T)<N$ : **le poolage par trois utilise moins de tests en moyenne** que la première méthode.

### Q25
#### Solution
**II.2.b)** En prenant le logarithme dans $q>3^{-1/3}$, il vient $a<(\ln 3)/3=g(3)$. Comme $3>e$, on a $g(3)<g(e)$. Ainsi
$$
\boxed{0<a<\frac{\ln 3}{3}<\frac1e}.
$$

### Q26
#### Solution
**II.3.a)** La propriété (MIN) signifie que $f_a(\ell)\le f_a(\ell')$ pour tout entier $\ell'\ge1$. Comme $f_a(3)<0$, il suffit de minimiser sur les entiers de $]u,v[$ : cet ensemble est fini, non vide, et hors de cet intervalle $f_a\ge0$. **Le minimum entier existe.**

Posons $k=\lfloor r\rfloor$, qui est positif puisque $r>u>1$. Un entier $\ell<k$ ne convient pas car $f_a$ décroît strictement jusqu'à $r$. Un entier minimisant tel que $\ell>k+1$ ne convient pas non plus : on aurait $r<k+1<\ell<v<s$, d'où $f_a(k+1)<f_a(\ell)$. Ainsi tout entier minimisant appartient à
$$
\boxed{\{\lfloor r(a)\rfloor,\ \lfloor r(a)\rfloor+1\}}.
$$

### Q27
#### Solution
**II.3.b)** Par minimalité, $f_a(\ell_0)\le f_a(3)<0$. Or $f_a(1)=p>0$, donc $\ell_0\ge2$. L'inégalité est même stricte : si $\ell_0=2$, alors $f_a(2)<0$ et l'identité $f_a(4)=f_a(2)-f_a(2)^2$ donnerait une valeur strictement plus petite en $4$. Donc **$\ell_0>2$**.

### Q28
#### Solution
**II.3.c)** La comparaison des tailles $4$ et $2$ s'écrit exactement
$$
f_a(4)-f_a(2)=-\left(q^2-\tfrac12\right)^2.
$$
Elle est stricte sauf si $q^2=1/2$, cas où $f_a(2)=0$ n'est pas minimal. La taille $3$ améliore aussi strictement la taille $2$, car
$$
f_a(3)-f_a(2)=q^2(1-q)-\tfrac16.
$$
Sur $[0,1]$, la dérivée de $q\mapsto q^2(1-q)$ est $q(2-3q)$ ; son maximum est $4/27<1/6$. Ainsi **$f_a(3)<f_a(2)$** et la recherche de $\ell_0$ peut commencer à **$3$**.

### Q29
#### Solution
**II.4)** La différence entre deux coûts consécutifs est
$$
f_a(k+1)-f_a(k)=p q^k-\frac1{k(k+1)}.
$$
D'où l'algorithme suivant :

```text
q ← 1 - p
k ← 3
z ← q^3
tant que p*z*k*(k+1) < 1 faire
    k ← k + 1
    z ← z*q
fin tant que
renvoyer k
```

À chaque passage, $z=q^k$ et le coût décroît strictement. Partant d'une valeur négative, la boucle reste dans l'intervalle borné $]u,v[$ : elle termine. À l'arrêt, $k+1>r$, sinon le coût décroîtrait encore. Parmi les entiers à partir de $k+1$, ceux qui sont inférieurs à $v$ sont sur la branche croissante, et les autres ont un coût non négatif. Aucun ne fait mieux que $k$. Le test strict conserve le plus petit indice en cas d'égalité : **l'entier renvoyé est $\ell_0$**.

### Q30
#### Solution
**II.5.a)** Pour $p=0{,}01$, on a $q=0{,}99$ et $a=-\ln(0{,}99)\simeq0{,}0100503$. Posons $D(k)=ak^2q^k=e^{h_a(k)}$. On trouve $D(10)\simeq0{,}909$ et $D(11)\simeq1{,}089$. Comme $11<2/a$, cela situe $r$ entre $10$ et $11$. Les deux coûts candidats sont
$$
\begin{aligned}
f_a(10)&=\tfrac1{10}-0{,}99^{10}\simeq-0{,}804382,\\
f_a(11)&=\tfrac1{11}-0{,}99^{11}\simeq-0{,}804429.
\end{aligned}
$$
Le second est le plus petit : $\boxed{\ell_0=11}$.

### Q31
#### Solution
**II.5.b)** Pour des groupes de onze, le rapport demandé est
$$
\boxed{\frac{\mathbb E(T)}{N}=1+\frac1{11}-0{,}99^{11}\simeq0{,}195571}.
$$
Le poolage utilise donc en moyenne **$19{,}56\,\%$** du nombre de tests individuels.

### Q32
#### Solution
**II.6.a)** L'écart entre $\ell_0$ et $r(a)$ est au plus $1$. Comme $r(a)\sim a^{-1/2}\to+\infty$ et $a=-\ln(1-p)\sim p$ lorsque $p\to0^+$, on obtient
$$
\boxed{\ell_0\sim\frac1{\sqrt p}}.
$$

### Q33
#### Solution
**II.6.b)** Au choix optimal,
$$
\rho(p)=\frac1{\ell_0}+1-e^{-a\ell_0}.
$$
On a $1/\ell_0\sim\sqrt p$ et $a\ell_0\sim\sqrt p\to0$. Ainsi $1-e^{-a\ell_0}\sim a\ell_0\sim\sqrt p$, d'où
$$
\boxed{\rho(p)\sim2\sqrt p}.
$$

### Q34
#### Solution
**II.6.c)** Pour $p=0{,}01$, l'équivalent donne $2\sqrt{0{,}01}=0{,}20$, contre $0{,}19557$ pour le rapport calculé. **Oui : $20\,\%$ et $19{,}56\,\%$ sont cohérents**, avec un écart d'environ $0{,}44$ point de pourcentage.

## Bilan

Le signe de $f_a$ détermine si le poolage économise des tests en moyenne ; le signe de $f_a'$ localise la meilleure taille réelle. La présence d'un entier de coût négatif permet ensuite de ramener le choix entier à deux candidats. Pour une proportion $p$ de porteurs faible, la taille optimale est équivalente à $1/\sqrt p$, et le nombre moyen de tests par individu à $2\sqrt p$. La définition de (MIN) porte sur tous les entiers positifs ; pour réaliser le protocole en groupes égaux, $N$ doit être multiple de la taille retenue.
