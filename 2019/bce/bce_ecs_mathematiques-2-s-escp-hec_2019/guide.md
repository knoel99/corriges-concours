# BCE ECS — Mathématiques 2 S (ESCP-HEC) 2019 · Corrigé guidé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | GPT-6.2 Astra | max · vitesse non renseignée | non renseignée | — |

## Présentation du sujet

On observe des réponses qui valent $0$ ou $1$. Leur moyenne estime une probabilité de succès, mais ce n'est pas nécessairement cette probabilité que l'on cherche : on veut mesurer l'influence des facteurs qui la déterminent. Le sujet construit la méthode en quatre étapes.

| Partie | Questions | Objectif et outils |
|---|---|---|
| I. Fonction logistique et lois logistiques | Q1 à Q5 | Passer d'un réel à une probabilité, puis en sens inverse ; étudier une densité et la simuler en Scilab. |
| II. Variance de la loi logistique standard | Q6 à Q10 | Évaluer une série par les racines d'un polynôme trigonométrique, puis une intégrale par cette série. |
| III. Estimation à partir de données binaires | Q11 à Q14 | Inverser une proportion empirique ; prouver la convergence puis la normalité asymptotique de l'estimateur. |
| IV. Régression logistique | Q15 et Q16 | Retrouver plusieurs paramètres à partir de produits scalaires estimés ; utiliser le rang et les moindres carrés. |

**Gestion des quatre heures.** Une répartition possible est de consacrer 50 minutes à la partie I, 75 à la partie II, 65 à la partie III, 35 à la partie IV et 15 à la relecture. La difficulté de la partie II tient à l'enchaînement Q6–Q9 : si la détermination des racines bloque, la somme demandée en Q7.c permet de reprendre en Q8. Les questions sur le théorème central limite (Q12) et la matrice de Gram (Q15.a) peuvent se traiter sans avoir achevé les calculs de variance.

## Partie I — Fonction logistique et lois logistiques

La même fonction $\Lambda$ joue deux rôles : elle transforme un réel en probabilité et elle est la fonction de répartition d'une loi à densité. Sa dérivée servira aussi bien à la dichotomie qu'à l'étude de cette loi.

### Q1
> [!INDICATION]
> Pour la bijection, fixer une probabilité $u$ strictement comprise entre $0$ et $1$. Chercher tous ses antécédents en isolant l'exponentielle.

> [!INDICATION]
> Pour le point fixe, étudier la différence entre la fonction et la première bissectrice. Réécrire la dérivée à l'aide de $\Lambda(x)$ permet d'en contrôler la taille sans étudier un quotient d'exponentielles.

#### Solution

**a)** En écrivant $\Lambda(x)=e^x/(1+e^x)$, on voit que ses valeurs sont strictement comprises entre $0$ et $1$. Pour un $u$ de cet intervalle, on peut multiplier par $1+e^x$, puis diviser par $1-u$, sans jamais diviser par zéro. On obtient les équivalences

$$\begin{aligned}
\Lambda(x)=u&\iff (1-u)e^x=u\\
&\iff x=\ln\!\left(\frac{u}{1-u}\right).
\end{aligned}$$

La dernière expression est définie pour tout $u\in]0,1[$ et fournit exactement un antécédent. Cela prouve à la fois la bijectivité et la formule de la réciproque $L$.

**b)** La règle de dérivation d'un inverse donne

$$\Lambda'(x)=\frac{e^{-x}}{(1+e^{-x})^2}.$$

Le premier facteur $1/(1+e^{-x})$ est $\Lambda(x)$ ; l'autre facteur $e^{-x}/(1+e^{-x})$ est son complément à $1$. Ainsi,

$$\boxed{\Lambda'(x)=\Lambda(x)(1-\Lambda(x))}$$

Le produit est positif. Comme $u(1-u)=1/4-(u-1/2)^2$, il est majoré par $1/4$.

**c)** Posons $g(x)=\Lambda(x)-x$. Sa dérivée est comprise entre $-1$ et $-3/4$, donc $g$ est strictement décroissante sur toute la droite. En $0$, elle vaut $1/2$ ; en $1$, elle est négative, car $\Lambda(1)<1$. Le théorème des valeurs intermédiaires fournit un zéro dans $]0,1[$ ; la stricte décroissance exclut tout autre zéro, même hors de cet intervalle. On note ce zéro $x_0$.

**d)** Il faut contrôler la variation de $g$, et non seulement celle de $\Lambda$. Puisque $|g'|\le1$, l'inégalité des accroissements finis donne $|g(x)-g(x_0)|\le|x-x_0|$. Or $g(x_0)=0$, donc

$$\boxed{|\Lambda(x)-x|\le |x-x_0|}$$

> [!METHODE]
> L'erreur $|x-x_0|$ est inconnue quand on ignore la racine, tandis que le résidu $|g(x)|$ est calculable. Ici on peut même les comparer dans les deux sens : le théorème des accroissements finis et $|g'|\ge3/4$ donnent aussi $|g(x)|\ge 3|x-x_0|/4$.

### Q2
> [!INDICATION]
> Chercher l'invariant de la boucle : que doivent encore encadrer les deux bornes après avoir testé le milieu ? Utiliser le sens de variation du résidu.

> [!INDICATION]
> La sortie est-elle une extrémité ou le centre du dernier intervalle ? Distinguer ensuite ce que contiennent la variable informatique `x0` et le symbole mathématique $x_0$.

#### Solution

**a)** L'invariant est $a\le x_0\le b$. Il est vrai initialement avec $a=0$ et $b=1$ d'après Q1.c. Si $\Lambda(c)>c$, le résidu $g(c)$ est positif ; pour la fonction décroissante $g$, son zéro se trouve donc à droite de $c$. Il faut remplacer $a$ par $c$. Dans l'autre cas, le zéro est à gauche de $c$ ou en $c$ : on remplace $b$ par $c$. Même en cas d'égalité, l'invariant est conservé.

**b)** À chaque itération la largeur est divisée par deux, donc la boucle s'arrête pour toute tolérance positive. Au dernier intervalle, le point le plus éloigné du milieu est une extrémité. En notant $\widehat x$ la sortie, on a

$$|\widehat x-x_0|\le\frac{b-a}{2}\le\frac{\mathrm{eps}}2.$$

Pour que **cette borne** ne dépasse pas $10^{-4}$, la plus grande valeur à choisir est $2\cdot10^{-4}$. Voici le script complété :

```scilab
deff('y=Lambda(x)','y=1/(1+exp(-x))');
a=0;
b=1;
eps=2e-4;
while b-a>eps
    c=(a+b)/2;
    if Lambda(c)>c then
        a=c;
    else
        b=c;
    end
end
x0=(a+b)/2;
Lambda(x0)-x0
```

**Précision sur « maximale ».** La borne en fonction de `eps` ne tient pas compte des valeurs effectivement prises par la largeur. Ici la largeur après $m$ tours est exactement $2^{-m}$. Comme $2^{-13}\le 2\cdot10^{-4}<2^{-12}$, le script fait treize tours. On pourrait augmenter légèrement `eps` sans changer un seul calcul. Si l'on utilise la demi-largeur dyadique comme certificat, toute tolérance strictement positive et strictement inférieure à $2^{-12}$ convient ; cet ensemble n'a pas de maximum.

**c)** La dernière instruction évalue $g(\widehat x)$. Par Q1.d, sa valeur absolue ne dépasse pas l'erreur sur le point fixe : **elle est donc au plus $10^{-4}$**, et même au plus $2^{-14}$ avec les treize tours ci-dessus. Il n'y a pas de raison qu'elle soit exactement nulle.

### Q3
> [!INDICATION]
> La fonction à intégrer est déjà donnée comme une dérivée. Pour la symétrie, transformer sa formule jusqu'à ce que le remplacement de $x$ par $-x$ soit visible.

> [!INDICATION]
> Partir de l'écriture de $\lambda$ comme produit faisant intervenir $\Lambda$. La dériver deux fois en remplaçant à chaque fois $\Lambda'$ par $\lambda$.

#### Solution

**a)** La fonction $\lambda$ est continue et positive par Q1.b. Sur $[a,b]$, son intégrale vaut $\Lambda(b)-\Lambda(a)$. Lorsque les bornes tendent respectivement vers $-\infty$ et $+\infty$, cette différence tend vers $1$. Ce sont les conditions requises pour une densité. En gardant au contraire la borne supérieure $x$ fixe, on obtient $\int_{-\infty}^x\lambda(t)\,dt=\Lambda(x)$ : **la répartition est $\Lambda$**.

**b)** En divisant le numérateur et le dénominateur de l'expression de Q1.b par $e^{-x}$, on trouve

$$\lambda(x)=\frac{1}{e^x+2+e^{-x}}.$$

La densité est **paire**, tend vers zéro aux deux infinis et vaut $1/4$ en $0$. Pour connaître les variations, dérivons $\lambda=\Lambda(1-\Lambda)$ :

$$\lambda'=\lambda(1-2\Lambda).$$

Comme $\Lambda$ est strictement croissante et $\Lambda(0)=1/2$, le signe de $\lambda'$ est positif à gauche de $0$ et négatif à droite. Pour la courbure, une seconde dérivation donne

$$\begin{aligned}
\lambda''&=\lambda(1-2\Lambda)^2-2\lambda^2\\
&=\lambda\big(1-4\Lambda(1-\Lambda)-2\lambda\big)\\
&=\lambda(1-6\lambda).
\end{aligned}$$

Ainsi $\lambda''$ change de signe lorsque la densité franchit le niveau $1/6$. Pour trouver les abscisses, posons $t=e^x$. L'équation $t+1/t=4$ équivaut à $t^2-4t+1=0$. Ses racines $2+\sqrt3$ et $2-\sqrt3$ sont inverses l'une de l'autre. Posons $a=\ln(2+\sqrt3)$.

| Intervalle | Variation | Courbure |
|---|---|---|
| $]-\infty,-a[$ | croissante | convexe |
| $]-a,0[$ | croissante | concave |
| $]0,a[$ | décroissante | concave |
| $]a,+\infty[$ | décroissante | convexe |

Pour tracer la cloche, placer le sommet $(0,1/4)$ à tangente horizontale et les deux **points d'inflexion $(-a,1/6)$ et $(a,1/6)$**. Les deux branches rejoignent asymptotiquement l'axe des abscisses par-dessus.

### Q4
> [!INDICATION]
> Pour les moments, chercher sur la demi-droite positive une majoration qui reste intégrable après multiplication par une puissance de $x$. Exploiter ensuite la symétrie.

> [!INDICATION]
> Quelle transformation d'une uniforme utilise la réciproque d'une fonction de répartition ? Pour approcher la variance, choisir une moyenne empirique en tenant compte de l'espérance déjà connue.

#### Solution

**a)** Sur $[0,+\infty[$, le dénominateur $(1+e^{-x})^2$ est au moins $1$, d'où $\lambda(x)\le e^{-x}$. Sur l'autre demi-droite, on utilise la parité plutôt que la même majoration, qui y serait inutile. On a ainsi, pour tout entier $m\ge0$,

$$\mathbb E(|Z|^m)\le 2\int_0^\infty x^m e^{-x}\,dx<\infty.$$

La convergence à l'infini résulte par exemple de $x^m e^{-x}=o(e^{-x/2})$. En particulier, $x\lambda(x)$ est intégrable et impair ; son intégrale vaut zéro. Pour la loi $\mathcal L(r,s)$, on revient à $Y=r+sZ$. Le développement de $(|r|+s|Z|)^m$ majore $|Y|^m$ par une somme de termes d'espérance finie. Finalement,

$$\boxed{\mathbb E(Y)=r}$$

**b)** Soit $U$ uniforme sur $]0,1[$. La réciproque $L$ est croissante, donc

$$\begin{aligned}
\mathbb P(L(U)\le z)&=\mathbb P(U\le\Lambda(z))\\
&=\Lambda(z).
\end{aligned}$$

Chaque case de $U$ peut ainsi être transformée en une logistique standard, puis décalée de $r$ après multiplication par $s$. L'indépendance est conservée puisque chaque transformation utilise seulement la case correspondante.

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

`./` effectue la division case par case. La boucle ne concerne que les éventuelles valeurs de bord d'un générateur numérique : dans le modèle continu, les bornes ont une probabilité nulle.

**c)** On pourrait calculer la variance empirique, mais la moyenne théorique est déjà connue : elle vaut zéro. La variance cherchée est donc le second moment. Une colonne de $N$ valeurs indépendantes suffit :

```scilab
N=100000;
Z=grandlogis(N,1,0,1);
v=mean(Z.^2);
```

Les carrés sont de même loi et ont même un moment d'ordre deux fini par a). La loi des grands nombres assure que leur moyenne converge en probabilité vers $V(Z)$. Il s'agit d'une **approximation aléatoire**, non d'un calcul exact.

> [!PIEGE]
> « Standard » signifie ici que les paramètres de position et d'échelle sont $0$ et $1$. Cela n'impose pas que la variance soit égale à $1$.

### Q5
> [!INDICATION]
> Partir de l'événement qui définit la fonction de répartition du logarithme. Dans le quadrant où les deux exponentielles sont positives, fixer la valeur de la seconde pour trouver les bornes d'intégration de la première.

#### Solution

**a)** Pour un seuil réel $x$, puisque $U_2>0$ presque sûrement, l'inégalité $\ln(U_1/U_2)\le x$ équivaut à $U_1\le e^x U_2$. À valeur $v$ donnée pour $U_2$, on doit intégrer la densité de $U_1$ entre $0$ et $e^x v$. L'indépendance autorise le produit des densités :

$$\begin{aligned}
\mathbb P(Z\le x)
&=\int_0^\infty \left(\int_0^{e^xv} e^{-u}\,du\right)e^{-v}\,dv\\
&=\int_0^\infty e^{-v}\,dv-\int_0^\infty e^{-(1+e^x)v}\,dv\\
&=1-\frac1{1+e^x}\\
&=\frac{e^x}{1+e^x}.
\end{aligned}$$

C'est $\Lambda(x)$ pour tout réel $x$, donc **$Z$ est logistique standard**. Le calcul de la répartition évite d'avoir à déterminer d'abord une densité du quotient.

**b)** La fonction `grand` fournit directement deux tirages indépendants exponentiels. Pour une exponentielle de paramètre $1$, la moyenne à transmettre est également $1$.

```scilab
U=grand(2,1,"exp",1);
Z=log(U(1)/U(2));
```

> [!METHODE]
> L'identité en loi obtenue ici a deux usages distincts : fabriquer des simulations, mais aussi transférer un calcul de variance à une différence de deux logarithmes indépendants. C'est ce second usage qui intervient en Q10.

## Partie II — Variance de la loi logistique standard

La première étape paraît éloignée des probabilités : il s'agit de calculer une somme de racines de polynôme. Une identité trigonométrique transformera cette somme en encadrement des sommes partielles de $\sum 1/k^2$, exactement la série dont on aura besoin en Q9.

### Q6
> [!INDICATION]
> Ne pas développer tout le polynôme. Pour chacun des deux plus hauts degrés, chercher quels indices de la somme peuvent encore y contribuer.

> [!INDICATION]
> Dans la forme factorisée d'un polynôme, comment obtient-on un terme dont le degré est inférieur d'une unité au degré maximal ?

#### Solution

**a)** Pour $n=0$, la somme ne contient que $\binom11(X-1)^0=1$. Pour $n=1$, les deux termes sont $3(X-1)$ et $-1$. Ainsi **$P_0=1$ et $P_1=3X-4$**.

**b)** Le terme de rang $k$ est de degré $n-k$. Le seul terme de degré $n$ est donc $(2n+1)(X-1)^n$ ; son coefficient dominant ne s'annule pas. On en déduit $\deg P_n=n$ et $a_n=2n+1$.

Pour obtenir $X^{n-1}$, deux contributions sont possibles. Dans le terme d'indice zéro, on choisit une fois $-1$ parmi les $n$ facteurs $X-1$, ce qui donne $-n(2n+1)$. Dans le terme d'indice un, on prend directement le coefficient dominant de $(X-1)^{n-1}$, avec le facteur $-\binom{2n+1}{3}$. On obtient

$$\begin{aligned}
a_{n-1}
&=-n(2n+1)-\binom{2n+1}{3}\\
&=-(2n+1)\left(n+\frac{2n(2n-1)}6\right)\\
&=-\frac{2n(n+1)(2n+1)}3.
\end{aligned}$$

**c)** Notons $z_1,\ldots,z_n$ les racines avec leurs multiplicités. Dans $a_n\prod_j(X-z_j)$, on obtient $X^{n-1}$ en retenant une fois un $-z_j$ et partout ailleurs un $X$. D'où $a_{n-1}=-a_n\sum_j z_j$, puis

$$\boxed{\sum_{j=1}^n z_j=\frac{2n(n+1)}3}$$

Pour $n=1$, la formule rend bien $4/3$, l'unique racine de $3X-4$.

### Q7
> [!INDICATION]
> Écrire le sinus comme partie imaginaire d'une exponentielle complexe. Dans la formule du binôme, trier les puissances de $i$ selon leur parité.

> [!INDICATION]
> Pour retrouver les racines, chercher d'abord des zéros du numérateur du quotient trigonométrique. Ne conserver que des angles dont on peut prouver que les images par le sinus sont distinctes.

#### Solution

**a)** D'après la formule de Moivre, $(\cos x+i\sin x)^{2n+1}$ a pour partie imaginaire $\sin((2n+1)x)$. Un terme binomial ayant un nombre pair de facteurs $i\sin x$ est réel. Si ce nombre est $2k+1$, la puissance de $i$ vaut $i(-1)^k$, et il reste $2n+1-(2k+1)=2(n-k)$ facteurs $\cos x$. Il en résulte

$$\sin((2n+1)x)=\sum_{k=0}^n(-1)^k\binom{2n+1}{2k+1}\cos^{2(n-k)}(x)\sin^{2k+1}(x).$$

**b)** Sur $]0,\pi[$, le sinus ne s'annule pas. En divisant le terme d'indice $k$ par $\sin^{2n+1}(x)$, on fait apparaître

$$\begin{aligned}
\frac{\cos^{2(n-k)}(x)\sin^{2k+1}(x)}{\sin^{2n+1}(x)}
&=\left(\frac{\cos^2(x)}{\sin^2(x)}\right)^{n-k}\\
&=\left(\frac1{\sin^2(x)}-1\right)^{n-k}.
\end{aligned}$$

C'est la puissance $n-k$ de $X-1$ évaluée en $X=1/\sin^2(x)$. Les coefficients binomiaux et les signes sont déjà ceux de $P_n$. D'où

$$\boxed{\frac{\sin((2n+1)x)}{\sin^{2n+1}(x)}=P_n\!\left(\frac1{\sin^2(x)}\right)}$$

**c)** Prenons $x_k=k\pi/(2n+1)$ pour $1\le k\le n$. Le numérateur est $\sin(k\pi)=0$ alors que le dénominateur est non nul. Ainsi $z_k=1/\sin^2(x_k)$ est une racine. Les angles choisis sont strictement croissants et tous inférieurs à $\pi/2$ ; leurs sinus sont positifs et strictement croissants. Les $z_k$ sont donc distincts. On dispose de $n$ racines différentes pour un polynôme de degré $n$ : il n'en manque aucune et chacune est simple. Q6.c s'applique :

$$\boxed{\sum_{k=1}^n\frac1{\sin^2(k\pi/(2n+1))}=\frac{2n(n+1)}3}$$

> [!PIEGE]
> Utiliser aussi les angles compris entre $\pi/2$ et $\pi$ ne fournirait pas de nouvelles racines : les angles $x$ et $\pi-x$ ont le même sinus. C'est la distinction des valeurs $z_k$, pas celle des seuls angles, qu'il faut prouver.

### Q8
> [!INDICATION]
> Comparer les dérivées du sinus, de l'identité et de la tangente à partir de $0$. Vérifier le sens de l'ordre à chaque passage aux inverses.

> [!INDICATION]
> Introduire les angles de Q7.c dans l'encadrement avant de passer à la limite. Isoler la somme partielle des inverses des carrés.

#### Solution

**a)** Pour $0\le t\le x<\pi/2$, on a $\cos t\le1$ et $1\le1/\cos^2 t$. Les trois primitives qui s'annulent en zéro sont respectivement $\sin$, l'identité et $\tan$. Par intégration,

$$\sin x\le x\le\tan x.$$

Pour $x>0$, tous les termes sont strictement positifs. Le passage aux inverses des carrés renverse donc les inégalités. À gauche, $\cos^2 x/\sin^2 x=(1-\sin^2 x)/\sin^2 x$, ce qui donne

$$\boxed{\frac1{\sin^2 x}-1\le\frac1{x^2}\le\frac1{\sin^2 x}}$$

**b)** Posons $S_n=\sum_{k=1}^n 1/k^2$. Aux angles $x_k=k\pi/(2n+1)$, la somme des termes du milieu vaut $(2n+1)^2 S_n/\pi^2$. La somme à droite est celle de Q7.c. La somme à gauche lui est inférieure d'exactement $n$, puisqu'on retranche $1$ à chaque rang. Après simplification,

$$\boxed{\frac{n(2n-1)}3\le\frac{(2n+1)^2}{\pi^2}S_n\le\frac{2n(n+1)}3}$$

**c)** Pour lire les limites, il faut encadrer $S_n$ elle-même :

$$\frac{\pi^2 n(2n-1)}{3(2n+1)^2}\le S_n\le\frac{2\pi^2 n(n+1)}{3(2n+1)^2}.$$

Les deux quotients ont même limite, obtenue en divisant numérateurs et dénominateurs par $n^2$. La suite des sommes partielles converge et

$$\boxed{\sum_{k=1}^{+\infty}\frac1{k^2}=\frac{\pi^2}{6}}$$

> [!PIEGE]
> L'équivalent $\sin x\sim x$ en zéro ne permet pas, seul, de sommer des équivalents ici : pour $k$ voisin de $n$, l'angle n'est pas petit. L'encadrement de a) est valable pour **tous** les angles de la somme.

### Q9
> [!INDICATION]
> Pour intégrer par parties sur la demi-droite, choisir une primitive de la densité qui tende vers zéro à l'infini. Les primitives diffèrent d'une constante : ce choix change les termes de bord.

> [!INDICATION]
> Développer l'inverse du dénominateur par une somme géométrique **finie**. Pour le reste, une majoration du numérateur après suppression du dénominateur suffit.

#### Solution

**a)** Le second moment est la variance, car $\mathbb E(Z)=0$. L'intégrande $x^2\lambda(x)$ est pair : il suffit d'intégrer sur la demi-droite positive et de doubler le résultat. Prenons comme primitive de $\lambda$ la fonction $\Lambda-1$. En posant $Q=1-\Lambda$, on a

$$Q(x)=\frac{e^{-x}}{1+e^{-x}}.$$

Sur $[0,R]$, l'intégration par parties donne

$$2\int_0^R x^2\lambda(x)\,dx=-2R^2Q(R)+4\int_0^R xQ(x)\,dx.$$

Le terme de bord en zéro est nul, et celui en $R$ tend vers zéro car $R^2Q(R)\le R^2e^{-R}$. L'intégrale restante converge par comparaison avec celle de $xe^{-x}$. Ainsi,

$$\boxed{V(Z)=4\int_0^\infty\frac{xe^{-x}}{1+e^{-x}}\,dx}$$

**b)** Notons $K$ l'intégrale sans son facteur $4$. Pour $q=e^{-x}$, la formule géométrique avec reste exact donne

$$\frac{1}{1+q}=\sum_{k=0}^n(-q)^k+\frac{(-q)^{n+1}}{1+q}.$$

Elle est valable même pour $x=0$ car il s'agit d'une identité finie. Multiplions-la par $xe^{-x}$, puis intégrons. Chaque terme est intégrable par décroissance exponentielle. On trouve

$$K=\sum_{k=0}^n(-1)^k\int_0^\infty xe^{-(k+1)x}\,dx+I_n,$$

avec

$$I_n=(-1)^{n+1}\int_0^\infty\frac{xe^{-(n+2)x}}{1+e^{-x}}\,dx.$$

L'exposant $n+2$ vient du premier facteur $e^{-x}$ en plus de la puissance $n+1$ dans le reste.

**c)** Pour $a>0$, le calcul commun aux termes et à la majoration du reste est

$$\begin{aligned}
\int_0^\infty xe^{-ax}\,dx
&=\left[-\frac{x}{a}e^{-ax}\right]_0^\infty+\frac1a\int_0^\infty e^{-ax}\,dx\\
&=\frac1{a^2}.
\end{aligned}$$

Comme $1+e^{-x}\ge1$, on obtient $|I_n|\le 1/(n+2)^2$. Le reste tend vers zéro, ce qui justifie le passage de la formule finie à la série :

$$\boxed{K=\sum_{k=0}^{+\infty}\frac{(-1)^k}{(k+1)^2}}$$

**d)** Réindexons à partir de $m=1$ : le terme est positif pour $m$ impair, négatif pour $m$ pair. La série est absolument convergente d'après Q8.c. Partant de la somme $S=\pi^2/6$ où tous les termes sont positifs, il faut retrancher **deux fois** les termes pairs pour changer leur signe. On a ainsi

$$\begin{aligned}
K&=S-2\sum_{j=1}^\infty\frac1{(2j)^2}\\
&=S-\frac{2}{4}S\\
&=\frac{\pi^2}{12}.
\end{aligned}$$

En rétablissant le facteur $4$ de a), il vient

$$\boxed{V(Z)=\frac{\pi^2}{3}}$$

> [!METHODE]
> Une décomposition finie suivie d'une estimation du reste permet d'intégrer une série sans supposer d'emblée que somme infinie et intégrale sont échangeables. Ici la même intégrale élémentaire calcule chaque coefficient et contrôle l'erreur.

### Q10
> [!INDICATION]
> Séparer le voisinage de zéro de celui de l'infini. Pour la seconde question, chercher des variables dont $I$ et $J$ sont les deux premiers moments plutôt que des primitives explicites.

#### Solution

**a)** Prenons $m=1$ ou $m=2$ et considérons la valeur absolue de l'intégrande. Sur $]0,1]$, on peut majorer $e^{-x}$ par $1$. Le changement de variable $x=e^{-t}$ donne

$$\int_0^1|\ln x|^m\,dx=\int_0^\infty t^m e^{-t}\,dt<\infty.$$

Sur $[1,+\infty[$, l'inégalité $0\le\ln x\le x$ fournit le majorant intégrable $x^m e^{-x}$. Les intégrales $I$ et $J$ sont donc toutes deux absolument convergentes.

**b)** Reprenons les exponentielles indépendantes de Q5. Le théorème de transfert appliqué à $W_i=\ln U_i$ montre que $I$ est son espérance et $J$ son moment d'ordre deux. Ainsi $V(W_i)=J-I^2$. D'autre part, $W_1-W_2$ suit la loi logistique standard. Comme les variables $W_i$ sont indépendantes, leur covariance est nulle et

$$\begin{aligned}
\frac{\pi^2}{3}&=V(W_1-W_2)\\
&=V(W_1)+V(W_2)\\
&=2(J-I^2).
\end{aligned}$$

On a donc **$J-I^2=\pi^2/6$**, sans avoir eu à calculer $I$.

## Partie III — Estimation à partir de données binaires

On note $q=F(\theta)$ la probabilité de succès. La fréquence empirique vise $q$ ; pour estimer $\theta$, il faudra inverser $F$. La difficulté vient des fréquences $0$ et $1$, qui peuvent se produire dans un échantillon fini, alors que la réciproque n'y est pas définie.

### Q11
> [!INDICATION]
> Une fonction de répartition est croissante au sens large. Quelle hypothèse assure ici la stricte croissance ? Utiliser les limites pour déterminer l'image exacte.

#### Solution

La densité $f$ est continue, donc la fonction $F(x)=\int_{-\infty}^x f(t)\,dt$ est de classe $C^1$ sur $\mathbb R$, de dérivée $f$. Cette dérivée est partout strictement positive. La fonction $F$ est donc continue et strictement croissante. Ses limites sont $0$ à gauche et $1$ à droite, car $f$ est une densité. Par continuité toute valeur intermédiaire est atteinte, et par stricte croissance elle l'est une seule fois. Les deux limites ne sont pas atteintes sur $\mathbb R$. **$F$ est bijective de $\mathbb R$ sur $]0,1[$** ; $F^{-1}$ est également strictement croissante.

### Q12
> [!INDICATION]
> Écrire l'espérance et la variance d'une seule observation. Dans le théorème central limite, repérer si l'expression de l'énoncé est seulement centrée ou aussi réduite.

#### Solution

Chaque observation vaut $1$ avec probabilité $q$, d'où $\mathbb E_\theta(Y_j)=q$. Comme $Y_j^2=Y_j$, la variance est $q-q^2$. Elle est finie et non nulle par Q11. Les observations étant indépendantes et de même loi, le théorème central limite s'écrit

$$\frac{\sqrt n(\overline Y_n-q)}{\sqrt{q(1-q)}}\xrightarrow{\mathcal L}\mathcal N(0,1).$$

La variable proposée dans l'énoncé n'a pas été divisée par l'écart-type. On obtient donc

$$\boxed{\sqrt n(\overline Y_n-F(\theta))\xrightarrow{\mathcal L}\mathcal N\big(0,F(\theta)(1-F(\theta))\big)}$$

La moyenne $\overline Y_n$ elle-même converge en probabilité vers $q$ par la loi des grands nombres. Ce dernier résultat, qui ne donne pas l'échelle des fluctuations, suffira pour Q13.

### Q13
> [!INDICATION]
> Pour compter les fréquences extrêmes, décrire les suites de zéros et de uns qui les réalisent. Pour la mesurabilité, séparer ce qui se passe sur $E_n$ et sur son complément.

> [!INDICATION]
> Si $x\ne\theta$, la distance entre $F(x)$ et la limite de la fréquence est strictement positive. Que dit la loi des grands nombres sur la probabilité de franchir un seuil situé à cette distance ?

#### Solution

**a)** On a $E_n=[0<\overline Y_n<1]$. Son complément correspond exactement à deux échantillons : celui ne contenant que des échecs et celui ne contenant que des succès. Par indépendance, leurs probabilités respectives sont $(1-q)^n$ et $q^n$. Comme $0<q<1$, on trouve

$$\boxed{\mathbb P_\theta(E_n)=1-(1-q)^n-q^n\longrightarrow1}$$

**b) (i)** Sur $E_n$, l'estimateur est $F^{-1}(\overline Y_n)$ et $F$ préserve l'ordre. On a donc exactement

$$\{\omega\in E_n:T_n(\omega)\le x\}=[\overline Y_n\le F(x)]\cap E_n.$$

Appelons $D_n(x)$ l'événement de droite. La moyenne étant mesurable, $D_n(x)$ et $E_n$ appartiennent à $\mathcal A$. Sur $E_n^c$, l'estimateur vaut zéro : il faut donc décider si $0$ vérifie l'inégalité $0\le x$. Cela donne

$$[T_n\le x]=
\begin{cases}
D_n(x) & \text{si }x<0,\\
D_n(x)\cup E_n^c & \text{si }x\ge0.
\end{cases}$$

Dans les deux cas, $[T_n\le x]$ appartient à $\mathcal A$, ce qui établit la mesurabilité de $T_n$.

**(ii)** Dans la seconde branche, la réunion est disjointe. Ainsi la probabilité cherchée est toujours comprise entre la probabilité de $D_n(x)$ et la même quantité augmentée de celle de $E_n^c$ :

$$\mathbb P_\theta(D_n(x))\le\mathbb P_\theta(T_n\le x)\le\mathbb P_\theta(D_n(x))+1-\mathbb P_\theta(E_n).$$

**c)** Étudions d'abord la fréquence, sans son inverse. Si $x<\theta$, la quantité $\delta=q-F(x)$ est positive. Sur $[\overline Y_n\le F(x)]$, l'écart à $q$ est au moins $\delta$, d'où

$$\mathbb P_\theta(\overline Y_n\le F(x))\le\mathbb P_\theta(|\overline Y_n-q|\ge\delta)\longrightarrow0.$$

Si $x>\theta$, on choisit au contraire $\delta=F(x)-q>0$ et on majore de la même façon la probabilité de $[\overline Y_n>F(x)]$. Celle-ci tend vers zéro, donc la probabilité de $[\overline Y_n\le F(x)]$ tend vers un.

Pour revenir à $T_n$, les événements $[T_n\le x]$ et $[\overline Y_n\le F(x)]$ ne peuvent différer que sur $E_n^c$. L'écart de leurs probabilités est donc au plus $\mathbb P_\theta(E_n^c)$, qui tend vers zéro. Finalement,

$$\lim_{n\to\infty}\mathbb P_\theta(T_n\le x)=
\begin{cases}
0 & \text{si } x<\theta,\\
1 & \text{si } x>\theta.
\end{cases}$$

**d)** Fixons $\varepsilon>0$. Une erreur de plus de $\varepsilon$ suppose de passer sous $\theta-\varepsilon$ ou au-dessus de $\theta+\varepsilon$. Ainsi,

$$\mathbb P_\theta(|T_n-\theta|>\varepsilon)\le\mathbb P_\theta(T_n\le\theta-\varepsilon)+1-\mathbb P_\theta(T_n\le\theta+\varepsilon).$$

La première probabilité tend vers zéro, la seconde probabilité soustraite à $1$ tend vers un. On a bien $T_n\to\theta$ en probabilité pour tout $\theta$. L'estimateur est calculable à partir des seules observations et de $F$ : **on a démontré sa consistance**.

> [!PIEGE]
> La définition par morceaux n'est pas facultative pour un échantillon fini : $F^{-1}(0)$ et $F^{-1}(1)$ ne sont pas des réels. En revanche, c'est la probabilité de cette branche exceptionnelle, et non la valeur particulière $0$ qu'on y a choisie, qui importe pour la limite.

### Q14
> [!INDICATION]
> Sur l'événement où l'inverse est utilisé, lire le quotient définissant $U_n$ comme l'inverse d'une pente entre deux points du graphe de $F$. Traiter séparément le cas où les deux points coïncident.

> [!INDICATION]
> Pour exploiter l'inclusion demandée, passer aux complémentaires. Pour la dernière limite, factoriser la fluctuation de $T_n$ en une pente et une fluctuation déjà étudiée.

#### Solution

**a) (i)** Le réel $f(\theta)$ est strictement positif et $f$ est continue. La fonction $h=1/f$ est donc continue en $\theta$. Pour $\varepsilon>0$, on peut choisir $\delta>0$ tel que $|x-\theta|<\delta$ entraîne $|h(x)-h(\theta)|<\varepsilon$. En prenant par exemple $\alpha=\delta/2$, on obtient bien l'inégalité large demandée sur l'intervalle **fermé** $[\theta-\alpha,\theta+\alpha]$.

**(ii)** Plaçons-nous sur $E_n$ avec $|T_n-\theta|\le\alpha$. Sur cet événement $F(T_n)=\overline Y_n$. Si $\overline Y_n=q$, la définition de $U_n$ donne directement la valeur $1/f(\theta)$. Sinon $T_n\ne\theta$, et le théorème des accroissements finis donne, pour un $\xi$ entre $\theta$ et $T_n$,

$$F(T_n)-F(\theta)=f(\xi)(T_n-\theta).$$

La pente $f(\xi)$ n'est pas nulle. Après division, il vient $U_n=1/f(\xi)$. Comme $|\xi-\theta|\le\alpha$, le résultat de (i) donne $|U_n-1/f(\theta)|\le\varepsilon$. Dans les deux cas,

$$\boxed{[|T_n-\theta|\le\alpha]\cap E_n\subset B_n(\varepsilon)}$$

**b)** Si l'écart de $U_n$ à $1/f(\theta)$ dépasse $\varepsilon$, l'une au moins des deux conditions à gauche de l'inclusion a échoué. Par conséquent,

$$\mathbb P_\theta\!\left(\left|U_n-\frac1{f(\theta)}\right|>\varepsilon\right)
\le\mathbb P_\theta(|T_n-\theta|>\alpha)+\mathbb P_\theta(E_n^c).$$

Le premier terme tend vers zéro par la consistance de Q13.d, et le second par Q13.a. On a montré la convergence en probabilité de $U_n$ vers la constante $1/f(\theta)$.

**c)** L'identité $T_n-\theta=U_n(\overline Y_n-q)$ est vraie par définition lorsque $\overline Y_n\ne q$. Elle subsiste en cas d'égalité : en effet, $q\in]0,1[$, si bien que $T_n=F^{-1}(q)=\theta$, et les deux côtés sont nuls. On peut donc multiplier l'identité par $\sqrt n$ sur tout l'espace des observations.

La fluctuation de la moyenne converge en loi par Q12 et son facteur $U_n$ converge en probabilité vers une constante par b). Le théorème de Slutsky autorise à multiplier la limite normale de Q12 par cette constante, sans hypothèse d'indépendance. La variance est multipliée par son carré :

$$\boxed{\sqrt n\,(T_n-\theta)\xrightarrow{\mathcal L}\mathcal N\!\left(0,\frac{F(\theta)(1-F(\theta))}{f(\theta)^2}\right)}$$

> [!METHODE]
> L'inversion amplifie les fluctuations lorsque $F$ est peu pentue. Pour $F=\Lambda$ et $q=\Lambda(\theta)$, la pente est $q(1-q)$ : la variance de la limite devient $1/[q(1-q)]$. Une proportion proche de $0$ ou de $1$ renseigne donc moins précisément sur le paramètre logistique qu'une proportion proche de $1/2$, à taille d'échantillon égale dans cette approximation.

## Partie IV — Régression logistique

Chaque groupe $i$ correspond à un vecteur de facteurs $x^{(i)}$. La partie III permet d'estimer le paramètre réel propre à ce groupe. Reste à savoir si l'on peut retrouver le vecteur commun $\alpha$ à partir de tous ces paramètres réels.

### Q15
> [!INDICATION]
> Les vecteurs d'expérience sont les colonnes de $M$. Quelle application envoie une colonne de paramètres sur la liste des produits scalaires avec ces vecteurs ? Examiner son noyau.

> [!INDICATION]
> Pour établir un minimum global, décomposer le résidu en celui du candidat proposé et une variation. Vérifier que les deux termes sont orthogonaux.

#### Solution

**a)** La matrice $M$ est de taille $p\times k$ et de rang $p$. Ses colonnes engendrent donc $\mathbb R^p$ ; en particulier $k\ge p$. Si $M^\top v=0$, le vecteur $v$ est orthogonal à toutes ces colonnes, donc à tout $\mathbb R^p$, et doit être nul. Ainsi $M^\top$ est injective. Or

$$v^\top(MM^\top)v=(M^\top v)^\top(M^\top v).$$

Pour un $v$ non nul, le membre de droite est le carré de la norme d'un vecteur non nul, donc est strictement positif. **$MM^\top$ est définie positive et inversible.**

**b)** La quantité à minimiser est $\|M^\top U-H\|^2$. Posons $G=MM^\top$. La colonne proposée $U_*=G^{-1}MH$ vérifie $GU_*=MH$. Cette équation signifie exactement que le résidu $R_*=M^\top U_*-H$ est annulé par $M$. En particulier, pour toute variation $V$ de $U$,

$$\langle M^\top V,R_*\rangle=V^\top MR_*=0.$$

Écrivons maintenant $U=U_*+V$. Le théorème de Pythagore donne

$$\|M^\top U-H\|^2=\|R_*\|^2+\|M^\top V\|^2.$$

On ne peut donc jamais faire mieux que $U_*$. De plus, l'égalité n'est possible que pour $M^\top V=0$, soit $V=0$ par a). L'unique minimiseur est

$$\boxed{U_*=(MM^\top)^{-1}MH}$$

**c)** Si le rang est strictement inférieur à $p$, l'application $M^\top$ a un noyau non nul. Choisissons-y une colonne $d\ne0$. Pour tout réel $t$, les colonnes $A+td$ et $A$ ont la même image par $M^\top$. Or cette image est la liste des produits scalaires qui, après application de $\Lambda$, déterminent les probabilités de succès. Toutes les lois de Bernoulli observées restent donc inchangées. **Une direction entière du paramètre serait indétectable.**

> [!PIEGE]
> Avec la convention de l'énoncé, c'est $MM^\top$ qui est inversible. Si $k>p$, l'autre produit, $M^\top M$, est une matrice de taille $k$ de rang au plus $p$ : on ne peut pas l'inverser.

### Q16
> [!INDICATION]
> Fixer un groupe $i$ et identifier le réel qui y joue le rôle de $\theta$ dans la partie III. Pour réunir les groupes, distinguer convergence en probabilité et indépendance.

> [!INDICATION]
> Appliquer la combinaison linéaire de a) aux coefficients d'une seule ligne de la matrice qui multiplie $H_n$. Avant tout calcul composante par composante, simplifier le produit matriciel obtenu à la limite.

#### Solution

**a)** À $i$ fixé, les $Y_{i,j}$ sont des observations indépendantes de Bernoulli de même paramètre $\Lambda(\theta_i)$, où $\theta_i=\langle\alpha,x^{(i)}\rangle$. Les hypothèses de la partie III sont satisfaites puisque $\lambda=\Lambda'$ est continue et strictement positive. La réciproque étant $L$, l'estimateur de Q13 est exactement $T_{i,n}$, y compris sa valeur de repli aux fréquences extrêmes. Ainsi $T_{i,n}\to\theta_i$ en probabilité.

Pour détailler le passage à la combinaison, posons $C=\sum_{i=1}^k |c_i|$. Si $C=0$, l'assertion est immédiate. Sinon, l'inégalité triangulaire donne

$$\left|\sum_{i=1}^k c_i(T_{i,n}-\theta_i)\right|\le C\max_{1\le i\le k}|T_{i,n}-\theta_i|.$$

Pour dépasser $\varepsilon$ à gauche, il faut donc qu'au moins un écart individuel dépasse $\varepsilon/C$. La probabilité que cela se produise est au plus la somme des $k$ probabilités correspondantes, chacune de limite nulle. Comme $k$ est fixé, cette somme tend vers zéro. La combinaison est une statistique des observations et

$$\boxed{\sum_{i=1}^k c_iT_{i,n}\xrightarrow{\mathbb P}\sum_{i=1}^k c_i\langle\alpha,x^{(i)}\rangle}$$

**b)** La matrice $B=(MM^\top)^{-1}M$ est déterministe, de taille $p\times k$. Pour estimer $\alpha_j$, la construction prend la ligne $j$ de $B$ et l'applique à la colonne des $T_{i,n}$. D'après a), la limite est donc la même ligne appliquée à la colonne des $\theta_i$. Or, dans la base canonique,

$$\begin{pmatrix}\theta_1\\ \vdots\\ \theta_k\end{pmatrix}=M^\top A.$$

Il reste à vérifier que ce calcul restitue bien la coordonnée voulue. C'est l'identité

$$BM^\top=(MM^\top)^{-1}(MM^\top)=I_p$$

qui l'assure. La colonne des limites est donc $A$ et, pour chaque $1\le j\le p$,

$$\boxed{A_{j,n}\xrightarrow{\mathbb P}\alpha_j}$$

> [!METHODE]
> Il n'a pas été nécessaire de supposer les différents groupes indépendants : l'indépendance **à l'intérieur** de chaque échantillon a servi en partie III, puis une réunion finie d'événements a suffi pour la consistance commune. Cela ne fournirait pas, sans analyse supplémentaire, une loi limite jointe des erreurs.

## Bilan

- **Analyse et simulation.** Une fois la réciproque de $\Lambda$ connue, la même formule sert à simuler une logistique et à transformer une fréquence en paramètre estimé. Pour une dichotomie, conserver un encadrement de la racine et distinguer largeur, erreur sur le milieu et résidu.
- **Polynômes et séries.** L'identification des racines exige un décompte de racines *distinctes*. Leur somme, accessible par deux coefficients seulement, fournit un encadrement valable pour tous les rangs ; c'est ce contrôle qui conduit à $\sum 1/k^2=\pi^2/6$.
- **Probabilités.** La représentation $\ln(U_1/U_2)$ et le calcul intégral de la variance se complètent : ensemble, ils donnent $J-I^2$ sans évaluer séparément les deux intégrales.
- **Statistique.** Pour inverser une fréquence, résoudre d'abord le problème de définition aux bornes, puis distinguer consistance et fluctuation à l'échelle $\sqrt n$. En dimension supérieure, vérifier le rang avant de vouloir reconstruire les paramètres : davantage d'observations aux mêmes niveaux de facteurs ne corrigerait pas un défaut d'identifiabilité.
