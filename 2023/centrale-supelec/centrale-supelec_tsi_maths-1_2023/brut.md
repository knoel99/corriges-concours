# Centrale-Supélec TSI — Maths 1 2023 · Corrigé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

**Rédaction** · GPT-6.2 Astra Max · vitesse non renseignée

## Présentation du sujet

L’épreuve dure 4 heures, calculatrice autorisée. L’espace $E$ est constitué des fonctions continues $f:\mathbb R_+\to\mathbb C$ telles que $t\mapsto |f(t)|e^{-pt}$ soit intégrable sur $\mathbb R_+$ pour tout $p>0$.

La partie I établit une intégration par parties sur $\mathbb R_+$. La partie II construit la transformation de Laplace sur $E$. La partie III démontre un résultat d’approximation polynomiale à l’aide de la loi binomiale. La partie IV utilise cette approximation pour prouver l’injectivité de la transformation, puis résout deux problèmes de Cauchy.

## Partie I — Question préliminaire

### Q1
#### Solution

Pour $R>0$, la formule de dérivation du produit, intégrée sur $[0,R]$, donne
$$
\int_0^R u'(t)v(t)\,dt+\int_0^R u(t)v'(t)\,dt=u(R)v(R)-u(0)v(0).
$$
Le membre de droite a une limite finie par hypothèse. Si l’une des deux intégrales tronquées a une limite finie, l’autre en a donc une, par différence. **Les intégrales généralisées sont de même nature.** En cas de convergence, le passage à la limite donne
$$
\boxed{\int_0^\infty u'(t)v(t)\,dt=[uv]_0^\infty-\int_0^\infty u(t)v'(t)\,dt}
$$
où $[uv]_0^\infty=\lim_{R\to\infty}u(R)v(R)-u(0)v(0)$.

## Partie II — Transformée de Laplace, généralités

### II.A — Définition et linéarité

### Q2
#### Solution

Soient $f\in E$ et $p>0$. Comme $|f(t)e^{-pt}|=|f(t)|e^{-pt}$, la définition de $E$ assure la convergence absolue de l’intégrale. Elle est donc **convergente dans $\mathbb C$** et définit
$$
F(p)=\int_0^\infty f(t)e^{-pt}\,dt.
$$

### Q3
#### Solution

Soient $f,g\in E$ et $\lambda,\mu\in\mathbb C$. Comme $E$ est un espace vectoriel, $\lambda f+\mu g\in E$. Pour tout $p>0$, la linéarité de l’intégrale convergente donne
$$
\mathcal L(\lambda f+\mu g)(p)=\lambda\mathcal L(f)(p)+\mu\mathcal L(g)(p).
$$
L’égalité ayant lieu en tout point du domaine, **$\mathcal L$ est $\mathbb C$-linéaire.**

### II.B — Quelques exemples

**II.B.1) Monômes**

### Q4
#### Solution

Soient $n\in\mathbb N$ et $p>0$. Par croissances comparées, $t^ne^{-pt/2}\to0$ en $+\infty$. Pour $t$ assez grand,
$$
0\le t^ne^{-pt}\le e^{-pt/2}.
$$
Le majorant est intégrable à l’infini et l’intégrande est continu sur tout segment de $\mathbb R_+$. Ainsi **$f_n:t\mapsto t^n$ appartient à $E$**.

### Q5
#### Solution

Pour $p>0$, une primitive de $e^{-pt}$ est $-e^{-pt}/p$, de limite nulle à l’infini. Ainsi
$$
\boxed{F_0(p)=\frac1p}.
$$

### Q6
#### Solution

Soient $n\ge1$ et $p>0$. On intègre $e^{-pt}$ et on dérive $t^n$. Le produit $-t^ne^{-pt}/p$ est nul en $0$ et tend vers $0$ en $+\infty$. D’après Q1,
$$
F_n(p)=\frac np\int_0^\infty t^{n-1}e^{-pt}\,dt.
$$
Ainsi
$$
\boxed{F_n(p)=\frac np F_{n-1}(p)}.
$$

### Q7
#### Solution

Fixons $p>0$. La formule est vraie au rang $0$ d’après Q5, car $0!=1$. Si $F_n(p)=n!/p^{n+1}$, alors Q6 au rang $n+1$ donne
$$
F_{n+1}(p)=\frac{n+1}{p}\frac{n!}{p^{n+1}}=\frac{(n+1)!}{p^{n+2}}.
$$
Par récurrence, pour tout $n\in\mathbb N$ et tout $p>0$,
$$
\boxed{F_n(p)=\frac{n!}{p^{n+1}}}.
$$

### II.B.2) Exponentielles complexes et fonctions trigonométriques

### Q8
#### Solution

La fonction $f_{a,b}$ est continue. Pour $a\ge0$ et $p>0$, le module de l’intégrande est $e^{-(p+a)t}$, intégrable puisque $p+a>0$. Ainsi $f_{a,b}\in E$. Posons $z=p+a-ib$. Comme $\Re z>0$, l’exponentielle $e^{-zt}$ tend vers $0$ à l’infini. En utilisant sa primitive $-e^{-zt}/z$, on obtient
$$
\boxed{F_{a,b}(p)=\frac1{p+a-ib}}.
$$

### Q9
#### Solution

Les fonctions $g_{a,b}$ et $h_{a,b}$ sont les parties réelle et imaginaire de $f_{a,b}$. Elles sont continues et leur module est majoré par $|f_{a,b}|$, donc elles appartiennent à $E$. Le poids $e^{-pt}$ étant réel, leurs transformées sont les parties réelle et imaginaire de $F_{a,b}(p)$. En multipliant par le conjugué du dénominateur, il vient
$$
\boxed{G_{a,b}(p)=\frac{p+a}{(p+a)^2+b^2}}
$$
et
$$
\boxed{H_{a,b}(p)=\frac{b}{(p+a)^2+b^2}}.
$$

### II.B.3) Fonctions bornées et contre-exemple

### Q10
#### Solution

Soit $f$ continue sur $\mathbb R_+$, avec $|f|\le M$. Pour tout $p>0$,
$$
\int_0^\infty |f(t)|e^{-pt}\,dt\le\frac Mp.
$$
Ainsi **$f\in E$**.

### Q11
#### Solution

La fonction **$t\mapsto e^t$** est continue sur $\mathbb R_+$. Pour $p=1$, l’intégrande pondéré vaut constamment $1$ et son intégrale diverge. Cette fonction n’appartient donc pas à $E$.

### II.C — Transformées de Laplace d’une dérivée et d’une dérivée seconde

### Q12
#### Solution

Sous les hypothèses de II.C, on applique Q1 à $u=f$ et $v:t\mapsto e^{-pt}$. Le terme de bord à l’infini est nul par hypothèse et celui en $0$ vaut $f(0)$. Comme $v'=-pv$, on obtient
$$
\boxed{\mathcal L(f')(p)=p\mathcal L(f)(p)-f(0)}.
$$

### Q13
#### Solution

Les hypothèses supplémentaires permettent d’appliquer Q12 à $f'$. On a donc $\mathcal L(f'')(p)=p\mathcal L(f')(p)-f'(0)$. En appliquant Q12 à $f$ dans le membre de droite, on trouve
$$
\boxed{\mathcal L(f'')(p)=p^2\mathcal L(f)(p)-pf(0)-f'(0)}.
$$

## Partie III — Approximation de fonctions de classe $\mathcal C^1$ sur un segment par des fonctions polynomiales

### III.A — Une famille des fonctions polynomiales

### Q14
#### Solution

Dans $B_{nk}(t)=\binom nk t^k(1-t)^{n-k}$, le coefficient de $t^n$ est $\binom nk(-1)^{n-k}\ne0$ et aucune puissance supérieure n’apparaît. Ainsi
$$
\boxed{\deg B_{nk}=n},
$$
y compris pour $n=0$, où $B_{00}=1$.

### Q15
#### Solution

Par la formule du binôme de Newton appliquée à $(t+(1-t))^n$,
$$
\boxed{\sum_{k=0}^n B_{nk}(t)=1}.
$$

### III.B — Deux résultats généraux

### Q16
#### Solution

Pour une variable aléatoire finie $Z$ à valeurs positives ou nulles,
$$
\mathbb E(Z)=\sum_{z\in Z(\Omega)}z\,\mathbb P(Z=z)\ge0
$$
car chaque terme est positif ou nul. Si $X\le Y$, la variable $Y-X$ est positive ou nulle. Par linéarité, $\mathbb E(Y)-\mathbb E(X)=\mathbb E(Y-X)\ge0$. Ainsi **l’espérance est croissante**.

### Q17
#### Solution

Posons $m=\mathbb E(X)$. La variance est par définition $\mathbb V(X)=\mathbb E((X-m)^2)$. Par développement du carré et linéarité,
$$
\mathbb V(X)=\mathbb E(X^2)-2m\mathbb E(X)+m^2.
$$
Il vient
$$
\boxed{\mathbb V(X)=\mathbb E(X^2)-(\mathbb E(X))^2}.
$$

### Q18
#### Solution

La variance est l’espérance d’un carré réel, donc elle est positive ou nulle d’après Q16. Par Q17, $(\mathbb E(X))^2\le\mathbb E(X^2)$. En prenant les racines carrées,
$$
\boxed{|\mathbb E(X)|\le\sqrt{\mathbb E(X^2)}}.
$$

### III.C — Approximation à l’aide de la loi binomiale

### Q19
#### Solution

Pour $S_n$ de loi binomiale de paramètres $(n,t)$, les formules d’espérance et de variance sont
$$
\boxed{(\mathbb E(S_n),\mathbb V(S_n))=(nt,nt(1-t))}.
$$

### Q20
#### Solution

Posons $D_n=S_n/n-t$. Par linéarité et Q19, $\mathbb E(D_n)=nt/n-t=0$. Sa variance est $\mathbb V(S_n)/n^2$. Comme $D_n$ est centrée, son moment d’ordre deux est sa variance, d’où
$$
\boxed{\mathbb E(D_n)=0}
$$
et
$$
\boxed{\mathbb E(D_n^2)=\frac{t(1-t)}{n}}.
$$

### Q21
#### Solution

La dérivée de $\varphi$ est continue sur $[0,1]$. Par le **théorème des bornes atteintes**, $|\varphi'|$ y admet un maximum $M_\varphi$. Si $a<b$, le **théorème des accroissements finis** donne $c\in(a,b)$ tel que $\varphi(b)-\varphi(a)=\varphi'(c)(b-a)$. Le cas $a>b$ suit par symétrie et le cas $a=b$ est immédiat. Ainsi
$$
\boxed{|\varphi(b)-\varphi(a)|\le M_\varphi|b-a|}.
$$

### Q22
#### Solution

D’après Q21, puisque $S_n/n$ prend ses valeurs dans $[0,1]$, on a $X_n^2\le M_\varphi^2 D_n^2$. En appliquant Q18 puis la croissance de l’espérance (Q16), on obtient
$$
\begin{aligned}
|\mathbb E(X_n)|&\le\sqrt{\mathbb E(X_n^2)}\\
&\le M_\varphi\sqrt{\mathbb E(D_n^2)}.
\end{aligned}
$$
La valeur calculée en Q20 donne
$$
\boxed{|\mathbb E(X_n)|\le M_\varphi\sqrt{\frac{t(1-t)}n}}.
$$

### Q23
#### Solution

Par le **théorème de transfert** appliqué à $S_n$, dont la probabilité de prendre la valeur $k$ est $B_{nk}(t)$,
$$
\mathbb E(X_n)=\sum_{k=0}^n\varphi(k/n)B_{nk}(t)-\varphi(t).
$$
Q22 donne donc, pour tout $t\in[0,1]$,
$$
\boxed{\left|\varphi(t)-\sum_{k=0}^n\varphi(k/n)B_{nk}(t)\right|\le M_\varphi\sqrt{\frac{t(1-t)}n}}.
$$

### Q24
#### Solution

La fonction $w$ est continue sur le segment $[0,1]$ ; elle y atteint son maximum. L’écriture $w(t)=\tfrac14-(t-\tfrac12)^2$ montre que
$$
\boxed{\max_{[0,1]}w=\frac14},
$$
valeur atteinte en $t=1/2$.

### Q25
#### Solution

Pour $n\ge1$, définissons le polynôme
$$
P_n(T)=\sum_{k=0}^n\varphi(k/n)B_{nk}(T).
$$
C’est une combinaison linéaire de polynômes de degré $n$. Par Q23 et Q24,
$$
0\le\sup_{t\in[0,1]}|\varphi(t)-P_n(t)|\le\frac{M_\varphi}{2\sqrt n}.
$$
Le majorant tend vers $0$, donc **$P_n$ converge uniformément vers $\varphi$ sur $[0,1]$**.

## Partie IV — Injectivité de la transformation de Laplace et applications

### IV.A — Injectivité de la transformation de Laplace

On fixe $f\in E$ telle que $\mathcal L(f)=0$.

### Q26
#### Solution

L’intégrande $s\mapsto f(s)e^{-s}$ est continu. Par le théorème fondamental de l’analyse, sa primitive $g$ nulle en $0$ est de classe $\mathcal C^1$ sur $\mathbb R_+$ et
$$
\boxed{g'(t)=f(t)e^{-t}}.
$$

### Q27
#### Solution

Pour tout $t\ge0$, l’inégalité triangulaire donne
$$
|g(t)|\le\int_0^\infty |f(s)|e^{-s}\,ds.
$$
Le membre de droite est fini par définition de $E$ avec $p=1$. **La fonction $g$ est bornée.**

### Q28
#### Solution

Par Q10, $g$, continue et bornée, appartient à $E$. Pour $p>0$, $g(t)e^{-pt}\to0$ à l’infini. De plus $g'\in E$, car l’intégrale du module de $g'(t)e^{-pt}$ est celle de $|f(t)|e^{-(p+1)t}$. Q12, avec $g(0)=0$, donne $p\mathcal L(g)(p)=\mathcal L(g')(p)$. Par Q26,
$$
\boxed{\mathcal L(g)(p)=\frac1p\mathcal L(f)(p+1)}.
$$

### Q29
#### Solution

Sur $(0,1]$, $\varphi:u\mapsto g(-\ln u)$ est continue par composition. Lorsque $u\to0^+$, l’argument $-\ln u$ tend vers $+\infty$. Par définition de l’intégrale généralisée,
$$
\lim_{u\to0^+}g(-\ln u)=\int_0^\infty f(t)e^{-t}\,dt.
$$
Cette valeur est précisément $\varphi(0)$. **La fonction $\varphi$ est continue sur $[0,1]$.**

### Q30
#### Solution

Le **théorème de changement de variable dans une intégrale généralisée** assure que, pour un changement de variable bijectif, monotone, de classe $\mathcal C^1$ et de dérivée non nulle à l’intérieur des intervalles, les intégrales de $h$ et de $(h\circ\theta)|\theta'|$, prises dans le sens croissant sur leurs intervalles respectifs, sont de même nature et égales en cas de convergence, pour $h$ continue à l’intérieur et aux bornes régulières.

Ici $\theta(u)=-\ln u$ envoie $(0,1]$ sur $[0,\infty)$ en décroissant, avec $\theta(1)=0$ et $\theta(0^+)=+\infty$. Pour $h(t)=g(t)e^{-pt}$, on a
$$
(h\circ\theta)(u)|\theta'(u)|=\varphi(u)u^{p-1}.
$$
L’intégrale initiale converge par Q28. Par conséquent
$$
\boxed{\int_0^\infty g(t)e^{-pt}\,dt=\int_0^1\varphi(u)u^{p-1}\,du}.
$$

### Q31
#### Solution

Prenons $p=n+1$ dans Q30, pour $n\in\mathbb N$. Par Q28, l’intégrale obtenue vaut $\mathcal L(f)(n+2)/(n+1)$, quantité nulle par hypothèse. Ainsi
$$
\boxed{\int_0^1\varphi(u)u^n\,du=0}.
$$
Par linéarité et décomposition d’un polynôme en monômes, pour tout polynôme $P$ à coefficients réels ou complexes,
$$
\boxed{\int_0^1 P(u)\varphi(u)\,du=0}.
$$

### Q32
#### Solution

Les parties réelle et imaginaire de $\varphi$ sont continues sur $[0,1]$. Par le résultat admis après Q25, elles sont limites uniformes de polynômes réels $A_n$ et $B_n$, respectivement. Les polynômes $P_n=A_n+iB_n$ convergent donc uniformément vers $\varphi$. En notant $\|\cdot\|_\infty$ la norme uniforme sur $[0,1]$, on a
$$
\left|\int_0^1 P_n(t)\varphi(t)\,dt-\int_0^1\varphi(t)^2\,dt\right|
\le\|\varphi\|_\infty\|P_n-\varphi\|_\infty.
$$
Le majorant tend vers zéro, ce qui établit **la limite demandée**.

### Q33
#### Solution

Comme $\varphi$ peut être complexe, la nullité de l’intégrale de $\varphi^2$ ne suffit pas à conclure. Sur l’axe réel, $t\mapsto\overline{P_n(t)}$ est le polynôme dont les coefficients sont les conjugués de ceux de $P_n$. Son intégrale contre $\varphi$ est donc nulle par Q31. Puisque $\overline{P_n}$ converge uniformément vers $\overline\varphi$, le même majorant qu’en Q32 donne
$$
\int_0^1|\varphi(t)|^2\,dt=0.
$$
La fonction $|\varphi|^2$ est continue, positive ou nulle, donc identiquement nulle. Pour $t\ge0$, on en déduit $g(t)=\varphi(e^{-t})=0$. Sa dérivée est nulle ; par Q26 et la stricte positivité de $e^{-t}$, **$f=0$**.

### Q34
#### Solution

Si $y_1,y_2\in E$ ont la même transformée, alors $\mathcal L(y_1-y_2)=0$ par Q3. La différence appartient à $E$, donc Q33 donne $y_1-y_2=0$. Ainsi **$\mathcal L$ est injective sur $E$**.

### IV.B — Problème de Cauchy (IV.1)

**IV.B.1) Résolution classique**

### Q35
#### Solution

Pour $y(t)=at+b$, on a
$$
y''(t)+2y'(t)+2y(t)=2at+2a+2b.
$$
L’identification à $t+1$ impose $2a=1$ et $2a+2b=1$. D’où $(a,b)=(1/2,0)$ et la solution particulière
$$
\boxed{y_p(t)=t/2}.
$$

### Q36
#### Solution

L’équation caractéristique de l’équation homogène est $r^2+2r+2=0$, de racines $-1\pm i$. La solution générale de l’équation avec second membre s’écrit
$$
y(t)=t/2+e^{-t}(C\cos t+D\sin t).
$$
La condition $y(0)=0$ donne $C=0$. Puis $y'(0)=1/2-C+D=1$ impose $D=1/2$. L’unique solution est
$$
\boxed{y(t)=\frac{t+e^{-t}\sin t}{2}}.
$$

### IV.B.2) Résolution utilisant la transformation de Laplace

### Q37
#### Solution

Notons $Y(p)=\mathcal L(y)(p)$. Par Q12 et Q13, les conditions initiales donnent comme transformées de $y'$ et de $y''$ respectivement $pY(p)$ et $p^2Y(p)-1$. Le second membre $t+1$ a pour transformée $1/p^2+1/p$ par Q7. En regroupant les termes,
$$
\boxed{(p^2+2p+2)Y(p)=\frac{1+p+p^2}{p^2}}.
$$

### Q38
#### Solution

Après multiplication par $p^2(p^2+2p+2)$, l’identité à vérifier est
$$
1+p+p^2=(a+b)p^2+2ap+2a.
$$
L’identification donne $2a=1$ et $a+b=1$, ce qui assure l’égalité de tous les coefficients. Ainsi
$$
\boxed{(a,b)=(1/2,1/2)}.
$$

### Q39
#### Solution

Par Q37 et Q38,
$$
\boxed{\mathcal L(y)(p)=\frac1{2p^2}+\frac1{2((p+1)^2+1)}}.
$$
D’après Q7 et Q9, c’est la transformée de la demi-somme des fonctions $t\mapsto t$ et $t\mapsto e^{-t}\sin t$. Cette demi-somme appartient à $E$. Par injectivité,
$$
\boxed{y(t)=\frac{t+e^{-t}\sin t}{2}}.
$$

### Q40
#### Solution

Pour cette fonction,
$$
\begin{aligned}
y'(t)&=\tfrac12+\tfrac12e^{-t}(\cos t-\sin t),\\
y''(t)&=-e^{-t}\cos t.
\end{aligned}
$$
On lit $y(0)=0$ et $y'(0)=1$. Dans $y''+2y'+2y$, les termes exponentiels se compensent et il reste $t+1$. De plus, $y$ croît au plus linéairement et ses deux dérivées sont bornées, ce qui assure les hypothèses de II.C. **La fonction obtenue est bien solution de (IV.1)**, et Q36 en assure l’unicité.

### IV.C — Système différentiel (IV.2)

**IV.C.1) Résolution classique**

### Q41
#### Solution

Le polynôme caractéristique de $A$ est $(\lambda+1)(\lambda+4)$, car sa trace vaut $-5$ et son déterminant vaut $4$. Pour $\lambda=-1$, l’équation propre impose $y=x$ ; pour $\lambda=-4$, elle impose $y=2x$. Prenons les vecteurs propres correspondants pour colonnes de
$$
P=\begin{pmatrix}1&1\\1&2\end{pmatrix}.
$$
Son déterminant vaut $1$, donc $P$ est inversible. En posant $D=\begin{pmatrix}-1&0\\0&-4\end{pmatrix}$, les deux relations propres s’écrivent $AP=PD$, d’où
$$
\boxed{A=PDP^{-1}}.
$$

### Q42
#### Solution

Puisque $P$ est constante, $U'=DU$. Or
$$
P^{-1}=\begin{pmatrix}2&-1\\-1&1\end{pmatrix},
$$
d’où $u(0)=-1$ et $v(0)=1$ en appliquant $P^{-1}$ à $X(0)$. Les équations $u'=-u$ et $v'=-4v$ donnent
$$
\boxed{(u(t),v(t))=(-e^{-t},e^{-4t})}.
$$
Le retour par $X=PU$ donne $x=u+v$ et $y=u+2v$. Ainsi
$$
\boxed{(x(t),y(t))=(e^{-4t}-e^{-t},\,2e^{-4t}-e^{-t})}.
$$

### IV.C.2) Résolution en utilisant la transformation de Laplace

### Q43
#### Solution

Pour $p>0$, posons $L_x=\mathcal L(x)(p)$ et $L_y=\mathcal L(y)(p)$. Par Q12 et les conditions initiales, le système transformé s’écrit
$$
\begin{pmatrix}p-2&3\\-6&p+7\end{pmatrix}
\begin{pmatrix}L_x\\L_y\end{pmatrix}
=\begin{pmatrix}0\\1\end{pmatrix}.
$$
Son déterminant est $(p-2)(p+7)+18=(p+1)(p+4)>0$. Les déterminants obtenus en remplaçant la première, puis la seconde colonne par le second membre valent $-3$ et $p-2$. Ainsi
$$
\boxed{\mathcal L(x)(p)=\frac{-3}{(p+1)(p+4)}}
$$
et
$$
\boxed{\mathcal L(y)(p)=\frac{p-2}{(p+1)(p+4)}}.
$$

### Q44
#### Solution

Pour $L_x$, l’identification du numérateur impose $a+b=0$ et $4a+b=-3$. Pour $L_y$, elle impose $c+d=1$ et $4c+d=-2$. En résolvant ces deux systèmes, on trouve
$$
\boxed{(a,b,c,d)=(-1,1,-1,2)}.
$$

### Q45
#### Solution

D’après Q8 avec $b=0$, la fonction $t\mapsto e^{-at}$ a pour transformée $p\mapsto1/(p+a)$ pour $a\ge0$. Par Q44, linéarité et injectivité de $\mathcal L$ sur $E$,
$$
\boxed{x(t)=-e^{-t}+e^{-4t}}
$$
et
$$
\boxed{y(t)=-e^{-t}+2e^{-4t}}.
$$

### Q46
#### Solution

Les fonctions trouvées sont de classe $\mathcal C^\infty$ et valent respectivement $0$ et $1$ en $0$. Par dérivation et substitution,
$$
\begin{aligned}
x'(t)&=e^{-t}-4e^{-4t}=2x(t)-3y(t),\\
y'(t)&=e^{-t}-8e^{-4t}=6x(t)-7y(t).
\end{aligned}
$$
Elles satisfont aussi aux conditions de II.C car elles sont, comme leurs dérivées, des combinaisons d’exponentielles décroissantes. **C’est l’unique couple solution du problème de Cauchy**, l’unicité parmi les couples de classe $\mathcal C^1$ résultant de Q42.

## Bilan

Sur $E$, la transformation de Laplace est linéaire et injective. Sous les hypothèses de II.C, elle traduit la dérivation en multiplication par $p$ avec un terme correctif dépendant des données initiales. L’injectivité repose ici sur la nullité de tous les moments d’une fonction continue sur $[0,1]$ et sur l’approximation uniforme par des polynômes. Les deux résolutions par transformation redonnent les solutions obtenues par l’équation caractéristique et par diagonalisation.
