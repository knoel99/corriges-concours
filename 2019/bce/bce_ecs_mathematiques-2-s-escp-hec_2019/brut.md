# BCE ECS — Mathématiques 2 S (ESCP-HEC) 2019 · Corrigé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | GPT-6.2 Astra | max · vitesse non renseignée | non renseignée | — |

## Présentation du sujet

L'épreuve dure quatre heures, sans calculatrice. Les seize questions conduisent de l'étude de la fonction logistique au calcul exact de la variance de la loi associée, puis à l'estimation d'un paramètre à partir de réponses binaires. La dernière partie combine cette estimation avec un problème de moindres carrés.

## Partie I — Fonction logistique et lois logistiques

### Q1
#### Solution

**a)** Pour tout réel $x$, le nombre $\Lambda(x)=e^x/(1+e^x)$ appartient à $]0,1[$. Pour $u\in]0,1[$, l'équation $\Lambda(x)=u$ équivaut à $e^x=u/(1-u)$ et admet donc une unique solution. Ainsi, $\Lambda$ est bijective de $\mathbb R$ sur $]0,1[$ et

$$\boxed{L(u)=\ln\!\left(\frac{u}{1-u}\right)}$$

**b)** Par dérivation,

$$\begin{aligned}
\Lambda'(x)&=\frac{e^{-x}}{(1+e^{-x})^2}\\
&=\Lambda(x)(1-\Lambda(x)).
\end{aligned}$$

En particulier, $0<\Lambda'(x)\le 1/4$, car $u(1-u)=1/4-(u-1/2)^2$.

**c)** Posons $g(x)=\Lambda(x)-x$. La fonction $g$ est strictement décroissante puisque $g'\le-3/4$. De plus, $g(0)=1/2>0$ et $g(1)<0$. Par continuité, **il existe un unique point fixe $x_0$, et il appartient à $]0,1[$**.

**d)** Comme $|g'|\le1$, l'inégalité des accroissements finis appliquée entre $x$ et $x_0$, avec $g(x_0)=0$, donne

$$\boxed{|\Lambda(x)-x|\le |x-x_0|}$$

### Q2
#### Solution

**a)** L'intervalle initial $[0,1]$ contient $x_0$. Comme $g$ est strictement décroissante, $\Lambda(c)>c$ implique $c<x_0$ ; sinon $x_0\le c$. La ligne (7) qui conserve l'encadrement est :

```scilab
if Lambda(c)>c then a=c; else b=c; end;
```

**b)** À la sortie, $x_0\in[a,b]$ et $b-a\le\mathrm{eps}$. Le milieu $\widehat x$ vérifie donc

$$|\widehat x-x_0|\le\frac{b-a}{2}\le\frac{\mathrm{eps}}{2}.$$

La **valeur maximale déduite de la majoration par $\mathrm{eps}/2$** est :

```scilab
eps=2e-4;
```

Pour ce départ précis, les longueurs sont dyadiques : toutes les tolérances de $[2^{-13},2^{-12}[$ donnent les mêmes treize itérations. Le maximum ci-dessus est celui du réglage par la borne générale, non un seuil strict de l'erreur réelle.

**c)** La variable `x0` du script contient $\widehat x$, non la racine exacte. D'après Q1.d, la ligne (10) fournit un résidu vérifiant

$$\boxed{|\Lambda(\widehat x)-\widehat x|\le 10^{-4}}$$

### Q3
#### Solution

**a)** La fonction $\lambda=\Lambda'$ est continue et positive. Son intégrale sur $\mathbb R$ est la différence des limites de $\Lambda$ en $+\infty$ et en $-\infty$, soit $1-0=1$. **C'est une densité, de fonction de répartition $\Lambda$.**

**b)** L'expression $\lambda(x)=1/(2+e^x+e^{-x})$ montre que $\lambda$ est paire et tend vers $0$ en chaque infini. En dérivant l'expression de Q1.b, on obtient

$$\begin{aligned}
\lambda'(x)&=\lambda(x)(1-2\Lambda(x)),\\
\lambda''(x)&=\lambda(x)\big((1-2\Lambda(x))^2-2\lambda(x)\big)\\
&=\lambda(x)(1-6\lambda(x)).
\end{aligned}$$

La courbe est en cloche, croissante jusqu'à son maximum $(0,1/4)$, puis décroissante, avec asymptote horizontale $y=0$. La dérivée seconde s'annule pour $\lambda(x)=1/6$, soit $e^x+e^{-x}=4$. Les valeurs de $e^x$ sont $2-\sqrt3$ et $2+\sqrt3$. La courbe est concave entre les deux abscisses obtenues et convexe à l'extérieur. Ses **deux points d'inflexion** sont

$$\boxed{\left(-\ln(2+\sqrt3),\frac16\right)\quad\text{et}\quad\left(\ln(2+\sqrt3),\frac16\right)}$$

### Q4
#### Solution

**a)** Pour $x\ge0$, on a $\lambda(x)\le e^{-x}$. Par parité, $\lambda(x)\le e^{-|x|}$ sur $\mathbb R$. Pour tout entier $m\ge0$, la fonction $x\mapsto |x|^m e^{-|x|}$ est intégrable, par décroissance exponentielle. La variable standard $Z$ admet donc des moments absolus de tout ordre et $\mathbb E(Z)=0$ par symétrie. Il en est de même pour l'existence des moments de $Y=r+sZ$, puisque $|Y|^m\le(|r|+s|Z|)^m$. Ainsi,

$$\boxed{\mathbb E(Y)=r}$$

**b)** Si $U$ est uniforme sur $]0,1[$, alors $\mathbb P(L(U)\le x)=\mathbb P(U\le\Lambda(x))=\Lambda(x)$. On applique la transformation $u\mapsto r+sL(u)$ à chaque uniforme indépendant. Le test sur les bornes protège le logarithme en arithmétique machine.

```scilab
function S=grandlogis(n,p,r,s)
    U=grand(n,p,"unf",0,1);
    ind=find((U<=0) | (U>=1));
    while size(ind,"*")>0
        U(ind)=grand(1,size(ind,"*"),"unf",0,1);
        ind=find((U<=0) | (U>=1));
    end
    S=r+s*log(U ./ (1-U));
endfunction
```

**c)** Comme $Z$ est centrée, $V(Z)=\mathbb E(Z^2)$. Pour un grand $N$, la loi des grands nombres appliquée aux carrés des simulations indépendantes justifie l'approximation suivante :

```scilab
N=100000;
Z=grandlogis(N,1,0,1);
v=mean(Z.^2);
```

### Q5
#### Solution

**a)** Les exponentielles sont strictement positives presque sûrement. Pour $x\in\mathbb R$, l'indépendance donne

$$\begin{aligned}
\mathbb P\!\left(\ln(U_1/U_2)\le x\right)
&=\int_0^\infty\left(\int_0^{e^x v}e^{-u}\,du\right)e^{-v}\,dv\\
&=\int_0^\infty(1-e^{-e^x v})e^{-v}\,dv\\
&=1-\frac{1}{1+e^x}\\
&=\Lambda(x).
\end{aligned}$$

Ainsi, **$\ln(U_1/U_2)$ suit la loi logistique standard**.

**b)** Les deux composantes du tirage suivant sont des exponentielles indépendantes de moyenne $1$ :

```scilab
U=grand(2,1,"exp",1);
Z=log(U(1)/U(2));
```

## Partie II — Variance de la loi logistique standard

### Q6
#### Solution

**a)** La définition donne $P_0=1$ et $P_1=3(X-1)-1$, soit

$$\boxed{P_1=3X-4}$$

**b)** Pour $n\ge1$, seul le terme d'indice $0$ contribue au coefficient de $X^n$, qui vaut $2n+1$. Le degré est donc $n$. Seuls les termes d'indices $0$ et $1$ contribuent au coefficient de $X^{n-1}$, qui vaut

$$\begin{aligned}
a_{n-1}&=-n(2n+1)-\binom{2n+1}{3}\\
&=-\frac{2n(n+1)(2n+1)}{3}.
\end{aligned}$$

**c)** Dans le produit $a_n\prod_{j=1}^n(X-z_j)$, le coefficient de $X^{n-1}$ est $-a_n\sum_{j=1}^n z_j$. Par suite,

$$\boxed{\sum_{j=1}^n z_j=\frac{2n(n+1)}{3}}$$

### Q7
#### Solution

**a)** Par la formule de Moivre, $\sin((2n+1)x)$ est la partie imaginaire de $(\cos x+i\sin x)^{2n+1}$. Dans le développement binomial, seules les puissances impaires de $i$ contribuent à cette partie, avec $i^{2k+1}=i(-1)^k$. Il vient

$$\boxed{\sin((2n+1)x)=\sum_{k=0}^{n}(-1)^k\binom{2n+1}{2k+1}\cos^{2(n-k)}(x)\sin^{2k+1}(x)}$$

**b)** Sur $]0,\pi[$, la division par $\sin^{2n+1}(x)$ transforme le facteur trigonométrique de rang $k$ en $(\cos^2(x)/\sin^2(x))^{n-k}$. Comme $\cos^2(x)/\sin^2(x)=1/\sin^2(x)-1$, on reconnaît

$$\boxed{\frac{\sin((2n+1)x)}{\sin^{2n+1}(x)}=P_n\!\left(\frac1{\sin^2(x)}\right)}$$

**c)** Pour $1\le k\le n$, posons $x_k=k\pi/(2n+1)$. Le numérateur précédent est nul en $x_k$. Les $n$ réels $1/\sin^2(x_k)$ sont distincts, car les $x_k$ sont strictement croissants dans $]0,\pi/2[$, où le sinus est strictement croissant. Ce sont donc toutes les racines de $P_n$, de degré $n$. Q6.c donne

$$\boxed{\sum_{k=1}^n\frac1{\sin^2(k\pi/(2n+1))}=\frac{2n(n+1)}3}$$

### Q8
#### Solution

**a)** Sur $[0,x]$, pour $0<x<\pi/2$, on a $\cos t\le1\le1/\cos^2 t$. Par intégration, $\sin x\le x\le\tan x$. Les trois quantités étant positives, le passage aux inverses des carrés et l'identité $1/\tan^2 x=1/\sin^2 x-1$ donnent

$$\boxed{\frac1{\sin^2 x}-1\le\frac1{x^2}\le\frac1{\sin^2 x}}$$

**b)** Appliquons cet encadrement aux $x_k$ de Q7.c et sommons. Le majorant est la somme calculée en Q7.c ; le minorant vaut cette somme diminuée de $n$. Ainsi,

$$\boxed{\frac{n(2n-1)}3\le\frac{(2n+1)^2}{\pi^2}\sum_{k=1}^n\frac1{k^2}\le\frac{2n(n+1)}3}$$

**c)** Après multiplication par $\pi^2/(2n+1)^2$, les deux bornes tendent vers $\pi^2/6$. Par encadrement,

$$\boxed{\sum_{k=1}^{+\infty}\frac1{k^2}=\frac{\pi^2}{6}}$$

### Q9
#### Solution

**a)** La parité de $\lambda$ et le centrage donnent $V(Z)=2\int_0^\infty x^2\lambda(x)\,dx$. Posons $Q(x)=1-\Lambda(x)$. Alors $Q'=-\lambda$ et $0<Q(x)\le e^{-x}$ pour $x\ge0$. Le terme de bord $x^2Q(x)$ est nul en $0$ et tend vers $0$ en $+\infty$. Une intégration par parties sur $[0,R]$, puis le passage à la limite, donnent

$$\boxed{V(Z)=4\int_0^\infty\frac{xe^{-x}}{1+e^{-x}}\,dx}$$

**b)** Pour $q=e^{-x}$, l'identité géométrique finie est

$$\frac1{1+q}=\sum_{k=0}^n(-q)^k+\frac{(-q)^{n+1}}{1+q}.$$

En multipliant par $xe^{-x}$ et en intégrant des termes tous intégrables, on obtient

$$\int_0^\infty\frac{xe^{-x}}{1+e^{-x}}\,dx=\sum_{k=0}^n(-1)^k\int_0^\infty xe^{-(k+1)x}\,dx+I_n,$$

où

$$I_n=(-1)^{n+1}\int_0^\infty\frac{xe^{-(n+2)x}}{1+e^{-x}}\,dx.$$

**c)** Pour $a>0$, une intégration par parties donne $\int_0^\infty xe^{-ax}\,dx=1/a^2$. Le dénominateur du reste étant au moins $1$, on a $|I_n|\le 1/(n+2)^2$, donc $I_n\to0$. Par conséquent,

$$\boxed{\int_0^\infty\frac{xe^{-x}}{1+e^{-x}}\,dx=\sum_{k=0}^{+\infty}\frac{(-1)^k}{(k+1)^2}}$$

**d)** Notons $S=\sum_{m\ge1}1/m^2$. La série alternée précédente, absolument convergente, s'obtient en retranchant deux fois les termes d'indices pairs à $S$. Elle vaut $S-2S/4=S/2$. D'après Q8.c, l'intégrale vaut donc $\pi^2/12$, d'où

$$\boxed{V(Z)=\frac{\pi^2}{3}}$$

### Q10
#### Solution

**a)** Pour $m=1,2$, les croissances comparées donnent $|\ln x|^m e^{-x}=o(x^{-1/2})$ en $0^+$ et $|\ln x|^m e^{-x}=o(e^{-x/2})$ en $+\infty$. Les deux intégrales sont donc **absolument convergentes**.

**b)** Posons $W_i=\ln U_i$ avec les exponentielles de Q5. Par transfert, $\mathbb E(W_i)=I$ et $\mathbb E(W_i^2)=J$. Les $W_i$ étant indépendantes, $V(W_1-W_2)=2(J-I^2)$. Or $W_1-W_2$ suit la loi logistique standard d'après Q5.a. Q9.d donne donc

$$\boxed{J-I^2=\frac{\pi^2}{6}}$$

## Partie III — Estimation à partir de données binaires

### Q11
#### Solution

Puisque $f$ est continue, $F$ est dérivable et $F'=f$. La stricte positivité de $f$ entraîne la stricte croissance de $F$. Les limites de cette fonction de répartition sont $0$ en $-\infty$ et $1$ en $+\infty$. Le théorème de la bijection donne **une bijection de $\mathbb R$ sur $]0,1[$**.

### Q12
#### Solution

Notons $q=F(\theta)$. Les $Y_j$ sont indépendantes, de même loi, de moyenne $q$ et de variance $q(1-q)>0$. Le théorème central limite donne

$$\boxed{\sqrt n\,(\overline Y_n-q)\xrightarrow{\mathcal L}\mathcal N(0,q(1-q))}$$

### Q13
#### Solution

**a)** La moyenne est égale à $0$ si tous les $Y_j$ valent $0$, et égale à $1$ s'ils valent tous $1$. Ces deux événements sont disjoints ; par indépendance,

$$\boxed{\mathbb P_\theta(E_n)=1-(1-q)^n-q^n\longrightarrow1}$$

**b) (i)** Sur $E_n$, la stricte croissance de $F$ donne l'égalité

$$[T_n\le x]\cap E_n=[\overline Y_n\le F(x)]\cap E_n.$$

Notons $D_n(x)$ l'événement de droite. Il est mesurable puisque $\overline Y_n$ est une variable aléatoire. Hors de $E_n$, $T_n=0$ : ainsi $[T_n\le x]$ est $D_n(x)$ si $x<0$, et $D_n(x)\cup E_n^c$ si $x\ge0$. Il appartient donc à $\mathcal A$.

**(ii)** Les inclusions $D_n(x)\subset [T_n\le x]\subset D_n(x)\cup E_n^c$ et la disjonction de $D_n(x)$ et $E_n^c$ donnent

$$\boxed{\mathbb P_\theta(D_n(x))\le\mathbb P_\theta(T_n\le x)\le\mathbb P_\theta(D_n(x))+1-\mathbb P_\theta(E_n)}$$

**c)** Par la loi des grands nombres, $\overline Y_n\to q$ en probabilité. Si $x<\theta$, alors $F(x)<q$ et $\mathbb P_\theta(\overline Y_n\le F(x))\to0$. Si $x>\theta$, alors $F(x)>q$ et $\mathbb P_\theta(\overline Y_n>F(x))\to0$. Dans chaque cas, les événements $[T_n\le x]$ et $[\overline Y_n\le F(x)]$ coïncident sur $E_n$, dont la probabilité tend vers $1$. Ainsi,

$$\lim_{n\to\infty}\mathbb P_\theta(T_n\le x)=
\begin{cases}
0 & \text{si }x<\theta,\\
1 & \text{si }x>\theta.
\end{cases}$$

**d)** Pour $\varepsilon>0$,

$$\mathbb P_\theta(|T_n-\theta|>\varepsilon)\le\mathbb P_\theta(T_n\le\theta-\varepsilon)+1-\mathbb P_\theta(T_n\le\theta+\varepsilon).$$

Le majorant tend vers $0$ par c). Comme $T_n$ est une statistique des observations ne faisant pas intervenir $\theta$, **$(T_n)$ est une suite convergente d'estimateurs de $\theta$**.

### Q14
#### Solution

**a) (i)** La fonction $1/f$ est continue en $\theta$ puisque $f$ est continue et strictement positive. Il existe donc $\alpha>0$ assez petit pour que, sur $[\theta-\alpha,\theta+\alpha]$,

$$\left|\frac1{f(x)}-\frac1{f(\theta)}\right|\le\varepsilon.$$

**(ii)** Sur $E_n$, on a $F(T_n)=\overline Y_n$. Si $\overline Y_n=q$, alors $U_n=1/f(\theta)$ par définition. Sinon, le théorème des accroissements finis appliqué à $F$ entre $\theta$ et $T_n$ donne $U_n=1/f(\xi)$ pour un $\xi$ entre ces deux points. Si $|T_n-\theta|\le\alpha$, ce $\xi$ appartient à l'intervalle de (i). D'où

$$\boxed{[|T_n-\theta|\le\alpha]\cap E_n\subset B_n(\varepsilon)}$$

**b)** Par complémentation et majoration d'une probabilité de réunion,

$$\mathbb P_\theta(B_n(\varepsilon)^c)\le\mathbb P_\theta(|T_n-\theta|>\alpha)+\mathbb P_\theta(E_n^c).$$

Les deux termes tendent vers $0$ par Q13. Ainsi **$U_n\to 1/f(\theta)$ en probabilité**.

**c)** On a $T_n-\theta=U_n(\overline Y_n-q)$, y compris lorsque $\overline Y_n=q$, car alors $T_n=\theta$. Par Q12, Q14.b et le théorème de Slutsky,

$$\boxed{\sqrt n\,(T_n-\theta)\xrightarrow{\mathcal L}\mathcal N\!\left(0,\frac{F(\theta)(1-F(\theta))}{f(\theta)^2}\right)}$$

## Partie IV — Régression logistique

### Q15
#### Solution

**a)** Comme $M$ est de rang $p$, sa transposée $M^\top$ est injective sur $\mathbb R^p$. Pour toute colonne non nulle $v$ de taille $p$,

$$v^\top MM^\top v=\|M^\top v\|^2>0.$$

La matrice carrée **$MM^\top$ est donc inversible**.

**b)** Posons $U_*=(MM^\top)^{-1}MH$. Le résidu $R_*=M^\top U_*-H$ vérifie $MR_*=0$ et est donc orthogonal à toute colonne de la forme $M^\top V$. Par Pythagore,

$$\|M^\top U-H\|^2=\|R_*\|^2+\|M^\top(U-U_*)\|^2.$$

Le second terme est nul exactement pour $U=U_*$ par injectivité. L'unique minimiseur est ainsi

$$\boxed{U_*=(MM^\top)^{-1}MH}$$

**c)** Si le rang était inférieur à $p$, il existerait une colonne non nulle $d\in\ker M^\top$. Les colonnes $A$ et $A+d$ donneraient les mêmes produits scalaires avec chacun des $x^{(i)}$, donc les mêmes paramètres de Bernoulli. **Les lois observées ne détermineraient pas $\alpha$.**

### Q16
#### Solution

**a)** Pour chaque $i$, posons $\theta_i=\langle\alpha,x^{(i)}\rangle$. Le modèle de la partie III s'applique avec $F=\Lambda$, de réciproque $L$ : Q13.d donne $T_{i,n}\to\theta_i$ en probabilité. Une combinaison linéaire finie à coefficients fixés conserve cette convergence. Construite à partir des observations, elle est donc une suite convergente d'estimateurs :

$$\boxed{\sum_{i=1}^k c_iT_{i,n}\xrightarrow{\mathbb P}\sum_{i=1}^k c_i\langle\alpha,x^{(i)}\rangle}$$

**b)** Posons $B=(MM^\top)^{-1}M$. La ligne $j$ de $B$ fournit les coefficients de la combinaison $A_{j,n}=\sum_{i=1}^k B_{ji}T_{i,n}$. D'après a), sa limite en probabilité est la composante $j$ de $BM^\top A$, puisque les $\theta_i$ forment la colonne $M^\top A$. Or $BM^\top=I_p$. Ainsi, pour tout $j$ de $1$ à $p$,

$$\boxed{A_{j,n}\xrightarrow{\mathbb P}\alpha_j}$$

## Bilan

La loi logistique standard est centrée et de variance $\pi^2/3$. L'inversion de la fréquence empirique estime le paramètre d'un modèle binaire de probabilité $F(\theta)$ ; la pente $f(\theta)$ détermine la variance asymptotique. En régression logistique, le rang $p$ permet de reconstituer tous les coefficients à partir des estimations des produits scalaires.
