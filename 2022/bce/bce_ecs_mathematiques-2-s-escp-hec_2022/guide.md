# BCE ECS — Mathématiques 2 S (ESCP-HEC) 2022 · Corrigé guidé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | mistral-large-4 | high · vitesse non renseignée | non renseignée | — |
| Révision | GPT-6.3 Astra | ultra · standard | 15/12/2026 | [voir le diff](https://github.com/knoel99/corriges-concours/commit/5162c7e1d83d3c03dc31b237ad7e0d86b6c55a1e#diff-1045ab7dbcf30294d57f2470e812dd96be5c5b2866f85a544347ba8e7b78a584) |

## Présentation du sujet

Épreuve « Mathématiques 2 S (ESCP-HEC) » de la Banque commune d'épreuves (BCE), filière ECS, session 2022. Le sujet 283, à traiter en quatre heures sans calculatrice, porte sur le **collectionneur de vignettes**. On modélise les achats successifs par des tirages indépendants, uniformes sur les $n$ types de vignettes. L'indépendance des tirages est implicite dans ce modèle. L'énoncé donne en outre celle des temps d'attente $X_i$.

Le premier achat qui achève la collection a pour rang $C_n$. Le problème étudie les fluctuations de $V_n=C_n/n-\ln n$ et établit par deux méthodes sa convergence en loi vers la loi de Gumbel.

La partie I détermine la moyenne et la variance du temps de collecte. La partie II compare les temps d'attente à des variables exponentielles. La partie III change de point de vue en comptant les exemplaires de chaque type pour un nombre d'achats d'abord fixé, puis aléatoire.

Les sommes des Q2 et Q3 et la simulation de la Q11 se traitent directement. Garder du temps pour les Q14 et Q20, où il faut passer d'un modèle auxiliaire à la collection initiale. On peut aborder la partie III même si la comparaison de la Q14 reste inachevée.

## Questions préliminaires

Chaque découverte termine une période d’attente et marque le début de la suivante.

### Q1

> [!INDICATION]
> Remplacer chaque temps d'attente par la différence entre les rangs de deux découvertes consécutives.

> [!INDICATION]
> Fixer les types déjà trouvés. Tant qu'on tire des doublons, comment évolue le nombre de types encore absents ?

#### Solution

**(a)** Comme $X_i=C_i-C_{i-1}$ et $C_0=0$, la somme se télescope et donne

$$
\boxed{C_n=\sum_{i=1}^n X_i}.
$$

**(b)** Après la découverte de $i-1$ types, il en reste $n-i+1$ à découvrir. Quelle que soit l'histoire des achats jusqu'à cet instant, chaque tirage suivant a, tant qu'aucun nouveau type n'est apparu, la même probabilité de succès $p_i=(n-i+1)/n$.

Pour $i\ge 2$, attendre exactement $k\ge 1$ achats impose $k-1$ doublons puis un succès. Par indépendance des tirages, la probabilité conditionnelle vaut $(1-p_i)^{k-1}p_i$. Comme elle ne dépend pas de l'histoire, c'est aussi la probabilité de $[X_i=k]$. Ainsi

$$
\boxed{X_i\sim\mathcal G\!\left(\frac{n-i+1}{n}\right)}.
$$

Cette formule inclut $i=1$ puisque $X_1=1$ presque sûrement.

> [!PIEGE]
> La loi géométrique compte ici l'achat qui donne le nouveau type. Sa plus petite valeur est donc $1$, y compris lorsqu'il ne reste qu'un seul type à découvrir.

## Partie I

Deux sommes interviennent dans les moments de $C_n$. Pour la première, on estime un reste de série. Pour la seconde, on mesure l'écart à un logarithme.

### Q2

> [!INDICATION]
> Réduire chaque différence au même dénominateur, puis écrire les deux premiers et le dernier terme de chaque somme.

> [!INDICATION]
> Pour encadrer le reste, partir du premier terme omis et s'arrêter provisoirement à un rang fini.

> [!INDICATION]
> Pour le programme, chercher une correction de $S_n$ qui minimise la plus grande erreur possible aux deux extrémités de l'encadrement.

#### Solution

**(a)** Pour $k\ge 2$, les deux différences de l'énoncé valent respectivement $1/[k(k+1)]$ et $1/[k(k-1)]$. La comparaison des dénominateurs positifs donne

$$
\boxed{\frac1k-\frac1{k+1}\le\frac1{k^2}\le\frac1{k-1}-\frac1k}.
$$

**(b)** En sommant de $2$ à $n$, les deux sommes extrêmes se télescopent. On obtient

$$
\frac12-\frac1{n+1}\le S_n-1\le 1-\frac1n,
$$

d'où

$$
\boxed{\frac32-\frac1{n+1}\le S_n\le 2-\frac1n}.
$$

**(c)** Les termes ajoutés sont positifs, donc $(S_n)$ est croissante. Majorée par $2$, elle converge vers un réel $S$. Le passage à la limite en (b) donne **$3/2\le S\le 2$**.

**(d)** Pour $m>n\ge 1$, la sommation de (a) de $n+1$ à $m$ donne

$$
\frac1{n+1}-\frac1{m+1}\le S_m-S_n\le\frac1n-\frac1m.
$$

En faisant tendre $m$ vers l'infini à $n$ fixé, on trouve

$$
\boxed{\frac1{n+1}\le S-S_n\le\frac1n}.
$$

**(e)** On ajoute à $S_n$ le milieu de l'intervalle obtenu en (d). L'erreur est au plus égale à sa demi-longueur $1/[2n(n+1)]$. Pour $n=2500$, elle est inférieure à $8\cdot10^{-8}$. L'arrondi à huit décimales ajoute au plus $5\cdot10^{-9}$.

```scilab
n = 2500;
s = 0;
for k = 1:n
    s = s + 1/(k*k);
end
s = s + (1/n + 1/(n+1))/2;
mprintf("%.8f\n", s);
```

On obtient **$S\simeq 1{,}64493407$ à $10^{-7}$ près**.

> [!METHODE]
> La majoration seule du reste conduirait à sommer dix millions de termes. Exploiter aussi la minoration ramène l'erreur de l'ordre de $1/n$ à l'ordre de $1/n^2$.

### Q3

> [!INDICATION]
> Écrire la différence de deux logarithmes comme une intégrale et comparer l'aire aux rectangles inscrits et circonscrits.

> [!INDICATION]
> Pour encadrer la suite, sommer. Pour déterminer son sens de variation, revenir à un seul intervalle.

#### Solution

**(a)** Sur $[n,n+1]$, la fonction $t\mapsto 1/t$ décroît de $1/n$ à $1/(n+1)$. En intégrant l'encadrement par ces deux valeurs sur cet intervalle de longueur $1$, on obtient

$$
\boxed{\frac1{n+1}\le\ln\!\left(\frac{n+1}{n}\right)\le\frac1n}.
$$

**(b)** Pour $n\ge 2$, on somme (a) en remplaçant $n$ par $k$ de $1$ à $n-1$. Les logarithmes se télescopent, d'où

$$
H_n-1\le\ln n\le H_n-\frac1n.
$$

Ainsi $1/n\le u_n\le 1$, ce qui reste vrai pour $u_1=1$. En particulier, **$0\le u_n\le 1$**.

**(c)** La borne inférieure de (a) donne

$$
u_{n+1}-u_n=\frac1{n+1}-\ln\!\left(\frac{n+1}{n}\right)\le 0.
$$

Décroissante et minorée, **la suite $(u_n)$ converge vers un réel $\gamma\in[0,1]$**.

> [!PIEGE]
> La somme des $\ln(k+1)-\ln k$ s'arrête à $k=n-1$ pour obtenir $\ln n$. À droite, la somme harmonique s'arrête donc elle aussi à $n-1$.

### Q4

> [!INDICATION]
> Exprimer la durée moyenne de chaque attente à l'aide du nombre de types manquants, puis parcourir ces nombres dans l'ordre inverse.

#### Solution

Chaque loi géométrique de paramètre $p_i>0$ admet une espérance $1/p_i$. La somme finie de Q1(a) admet donc une espérance. Par linéarité, en posant $k=n-i+1$, on trouve

$$
\begin{aligned}
\mathbb E(C_n)&=\sum_{i=1}^n\frac n{n-i+1}\\
&=n\sum_{k=1}^n\frac1k\\
&=\boxed{nH_n}.
\end{aligned}
$$

### Q5

> [!INDICATION]
> Vérifier la condition qui permet de sommer les variances. Séparer ensuite les deux termes du numérateur dans la formule de la variance géométrique.

#### Solution

Les $X_i$ admettent un moment d'ordre deux, donc leur somme aussi. Par indépendance, les variances s'additionnent. La formule de la variance géométrique et le même changement d'indice qu'en Q4 donnent

$$
\begin{aligned}
\operatorname{Var}(C_n)&=\sum_{i=1}^n\frac{1-p_i}{p_i^2}\\
&=\sum_{k=1}^n\left(\frac{n^2}{k^2}-\frac nk\right)\\
&=\boxed{n^2S_n-nH_n}.
\end{aligned}
$$

> [!METHODE]
> La linéarité de l'espérance utilisée en Q4 vaut même pour des variables dépendantes. En Q5, l'indépendance annule toutes les covariances entre deux termes distincts.

### Q6

> [!INDICATION]
> Centrer d'abord le nombre d'achats autour de son espérance. Quel résultat de la Q3 contrôle la différence entre les deux centres après division par $n$ ?

> [!INDICATION]
> Chercher un rayon entier qui assure la probabilité voulue avec la seule borne supérieure de Q2(c). Puis vérifier l'inclusion des intervalles.

#### Solution

**(a)** Pour $a>0$, on applique l'inégalité de Bienaymé-Tchebychev à $C_n$ avec les moments des Q4 et Q5. Comme $S_n\le S$, on obtient

$$
\begin{aligned}
\mathbb P(|C_n-nH_n|\ge an)
&\le \frac{n^2S_n-nH_n}{a^2n^2}\\
&\le \boxed{\frac S{a^2}}.
\end{aligned}
$$

**(b)** On a $V_n=(C_n-nH_n)/n+u_n$. D'après Q3(b) et l'inégalité triangulaire, si $|V_n|\ge c$, alors $|C_n-nH_n|/n\ge c-1$. Pour $c>1$, on peut donc prendre $a=c-1$ dans (a), d'où

$$
\boxed{\mathbb P\!\left(\left|\frac{C_n}{n}-\ln n\right|\ge c\right)
\le\frac S{(c-1)^2}}.
$$

**(c)** Pour $n=10^6$, la valeur fournie donne $13{,}81<\ln n<13{,}82$. L'intervalle de centre $\ln n$ et de rayon $6$ est donc inclus dans $[7{,}81\,;\,19{,}92]$. Par (b) avec $c=6$ et par Q2(c),

$$
\begin{aligned}
\mathbb P\!\left(\frac{C_n}{n}\in[7{,}81\,;\,19{,}92]\right)
&\ge \mathbb P(|V_n|<6)\\
&\ge 1-\frac2{25}\\
&=\boxed{0{,}92}.
\end{aligned}
$$

> [!PIEGE]
> Pour minorer la probabilité de l'intervalle demandé, il faut trouver à l'intérieur un intervalle dont la probabilité est déjà minorée. Une inclusion inverse ne permettrait pas de conclure.

## Partie II

Le maximum de plusieurs exponentielles a une fonction de répartition simple. On va reconnaître sa loi dans une somme, puis rapprocher celle-ci du temps de collecte.

### Q7

> [!INDICATION]
> Traduire l'événement qui majore le maximum par une condition sur chacune des variables. Calculer la fonction de répartition avant de chercher une densité.

#### Solution

Pour $x>0$, l'événement $[M_n\le x]$ impose que toutes les $T_i$ soient inférieures ou égales à $x$. Par indépendance,

$$
\begin{aligned}
F_{M_n}(x)&=\prod_{i=1}^n\mathbb P(T_i\le x)\\
&=(1-e^{-x})^n.
\end{aligned}
$$

Cette fonction de répartition est nulle pour $x\le 0$, continue sur $\mathbb R$ et de classe $\mathcal C^1$ de part et d'autre de $0$. En dérivant sur ces deux intervalles et en choisissant la valeur $0$ à l'origine, on obtient pour densité

$$
\boxed{f_n(x)=
\begin{cases}
ne^{-x}(1-e^{-x})^{n-1} & \text{si }x>0,\\
0 & \text{si }x\le 0.
\end{cases}}
$$

> [!PIEGE]
> Vérifier la continuité de la fonction de répartition à l'origine. Sa dérivabilité en ce point n'est pas requise, ce qui importe notamment pour $n=1$.

### Q8

> [!INDICATION]
> Faire apparaître une puissance de $e^t-1$ dans le produit des deux densités. Chercher une primitive par dérivation d'une puissance.

> [!INDICATION]
> Pour passer de $n$ à $n+1$, isoler le dernier terme de la somme. À quelles conditions sur $t$ les deux densités sont-elles simultanément non nulles ?

#### Solution

**(a)** Pour $0<t<x$, on a $g(x-t)=(n+1)e^{-(n+1)(x-t)}$. En utilisant $1-e^{-t}=e^{-t}(e^t-1)$ dans Q7, on obtient

$$
\begin{aligned}
f_n(t)g(x-t)
&=ne^{-nt}(e^t-1)^{n-1}(n+1)e^{-(n+1)(x-t)}\\
&=\boxed{(n+1)e^{-(n+1)x}ne^t(e^t-1)^{n-1}}.
\end{aligned}
$$

**(b)** Posons $R_n=\sum_{i=1}^n Z_i$. La variable $R_1=Z_1$ a pour densité $f_1$.

Supposons que $R_n$ ait pour densité $f_n$. Par indépendance mutuelle des $Z_i$, la somme partielle est indépendante de $Z_{n+1}$, de densité $g$.

Par convolution, une densité de leur somme est l'intégrale de $f_n(t)g(x-t)$ sur $\mathbb R$. Le produit est nul sauf si $0<t<x$. L'intégrale est donc nulle pour $x\le 0$ et, pour $x>0$, elle vaut d'après (a)

$$
\begin{aligned}
\int_0^x f_n(t)g(x-t)\,dt
&=(n+1)e^{-(n+1)x}\left[(e^t-1)^n\right]_0^x\\
&=(n+1)e^{-x}(1-e^{-x})^n\\
&=f_{n+1}(x).
\end{aligned}
$$

La récurrence établit que **$R_n$ a pour densité $f_n$ et a donc même loi que $M_n$**.

> [!METHODE]
> Le calcul de (a) sert à toute somme de deux variables indépendantes de densités $f_n$ et $g$. Dans la récurrence, c'est la somme partielle qui joue le rôle du maximum grâce à l'égalité des lois.

### Q9

> [!INDICATION]
> Repérer dans le produit un facteur proportionnel à la dérivée de l'exposant de l'autre facteur. Examiner les deux limites de la primitive.

#### Solution

La fonction $f$ est continue et positive sur $\mathbb R$. Elle est la dérivée de $F(x)=e^{-e^{-x}}$. Les limites de $F$ en $-\infty$ et $+\infty$ valent respectivement zéro et un.

Par conséquent, l'intégrale de $f$ sur $\mathbb R$ converge et vaut $1$.

Ainsi **$f$ est une densité** et la fonction de répartition de la loi de Gumbel est

$$
\boxed{F(x)=e^{-e^{-x}}}.
$$

### Q10

> [!INDICATION]
> Reporter le décalage par le logarithme sur le seuil de la fonction de répartition de Q7.

> [!INDICATION]
> Fixer le seuil avant de faire varier $n$. Dans la branche applicable pour les grands indices, prendre le logarithme de la puissance.

#### Solution

**(a)** D'après Q8(b), $\mathbb P(W_n\le x)=\mathbb P(M_n\le x+\ln n)$. En appliquant Q7 avec $e^{-(x+\ln n)}=e^{-x}/n$, on trouve

$$
\boxed{
F_{W_n}(x)=
\begin{cases}
\left(1-\dfrac{e^{-x}}n\right)^n & \text{si }x>-\ln n,\\
0 & \text{si }x\le-\ln n.
\end{cases}}
$$

**(b)** Pour tout réel $x$ fixé, on a $x>-\ln n$ dès que $n$ est assez grand. Comme $\ln(1-u)\sim-u$ lorsque $u$ tend vers $0$,

$$
n\ln\!\left(1-\frac{e^{-x}}n\right)\longrightarrow -e^{-x}.
$$

Par continuité de l'exponentielle, $F_{W_n}(x)$ tend vers $F(x)$ de Q9. Cette fonction étant continue sur $\mathbb R$, **$(W_n)$ converge en loi vers la loi de Gumbel**.

> [!PIEGE]
> Le calcul porte pour l'instant sur les exponentielles. Les temps du collectionneur sont géométriques. Il reste à relier les deux sommes.

### Q11

> [!INDICATION]
> Simuler directement les durées entre deux découvertes. Traiter la première à part, puis appliquer la transformation définissant $V_n$.

> [!INDICATION]
> Comparer la hauteur des barres près du sommet et la forme de la queue droite pour les trois valeurs de $n$.

#### Solution

**(a)** D'après Q1, le premier achat est certain, puis on cumule les attentes géométriques indépendantes.

```scilab
function y=simulV(n)
    achats = 1;
    for i = 2:n
        achats = achats + grand(1,1,'geom',(n-i+1)/n);
    end
    y = achats/n - log(n);
endfunction
```

Pour $n=1$, la boucle est vide et la fonction renvoie bien $1$.

**(b)** Chaque appel utilise de nouveaux tirages. Le tableau comporte une ligne et mille colonnes.

```scilab
n = input("Nombre de types de vignettes ? ");
V = zeros(1,1000);
for j = 1:1000
    V(j) = simulV(n);
end
```

**(c)** Pour $n=5$, les deux barres centrales dépassent nettement la courbe de $f$. Pour $n=10$, les hauteurs sont encore irrégulières. Pour $n=50$, l'histogramme épouse mieux la courbe, avec un maximum près de zéro et une longue queue à droite. Ces observations suggèrent que **$(V_n)$ converge en loi vers la loi de Gumbel**.

> [!PIEGE]
> Pour $n\ge 2$ fixé, $V_n$ prend des valeurs espacées de $1/n$. L'histogramme regroupe ces valeurs en classes. Sa ressemblance avec une courbe continue suggère une loi limite sans la démontrer.

### Q12

> [!INDICATION]
> Pour un seuil entier, traduire une inégalité large sur la partie entière en une inégalité portant directement sur $U$.

#### Solution

Comme $0<p<1$, on a $\ln(1-p)<0$ et $\alpha>0$. La variable $V=\lfloor\alpha U\rfloor+1$ prend ses valeurs dans $\mathbb N^*$. Pour tout entier $k\ge 1$,

$$
\begin{aligned}
\mathbb P(V\ge k)
&=\mathbb P(\alpha U\ge k-1)\\
&=e^{-p(k-1)/\alpha}\\
&=(1-p)^{k-1},
\end{aligned}
$$

car $-p/\alpha=\ln(1-p)$. En retranchant la probabilité au rang $k+1$, on obtient $\mathbb P(V=k)=p(1-p)^{k-1}$. Ainsi **$V\sim\mathcal G(p)$**.

> [!METHODE]
> Pour une variable à valeurs entières, les probabilités de dépasser des seuils consécutifs donnent par différence la probabilité de chaque valeur.

### Q13

> [!INDICATION]
> Encadrer d'abord l'erreur commise en prenant la partie entière. Comparer ensuite la variance au moment d'ordre deux.

> [!INDICATION]
> Pour justifier l'existence de la covariance, majorer la valeur absolue du produit à l'aide des carrés. Développer les variances de la somme et de la différence.

> [!INDICATION]
> En (c), ajouter et retrancher $\alpha U$ pour faire apparaître l'erreur déjà contrôlée en (a).

#### Solution

**(a)** La définition de la partie entière donne $\lfloor\alpha U\rfloor\le\alpha U<\lfloor\alpha U\rfloor+1$. Ainsi **$0<V-\alpha U\le 1$**. Cette différence est bornée et

$$
\begin{aligned}
\operatorname{Var}(V-\alpha U)
&\le\mathbb E\big[(V-\alpha U)^2\big]\\
&\le\boxed{1}.
\end{aligned}
$$

**(b)** Puisque $2|XY|\le X^2+Y^2$, le produit est intégrable. Les espérances de $X$ et $Y$ existent aussi, donc leur covariance est définie. Les variables $X+Y$ et $X-Y$ ont un moment d'ordre deux. En développant leurs variances, les termes en covariance s'annulent dans la somme, d'où

$$
\operatorname{Var}(X+Y)+\operatorname{Var}(X-Y)
=2\big(\operatorname{Var}(X)+\operatorname{Var}(Y)\big).
$$

La seconde variance étant positive ou nulle, on a bien

$$
\boxed{\operatorname{Var}(X+Y)\le 2\big(\operatorname{Var}(X)+\operatorname{Var}(Y)\big)}.
$$

**(c)** Décomposons $V-U=(V-\alpha U)+(\alpha-1)U$. Le premier terme est borné et $U$ a pour variance $1/p^2$. En appliquant (b) puis (a), on obtient

$$
\begin{aligned}
\operatorname{Var}(V-U)
&\le 2\operatorname{Var}(V-\alpha U)+2(\alpha-1)^2\operatorname{Var}(U)\\
&\le \boxed{2+2\frac{(1-\alpha)^2}{p^2}}.
\end{aligned}
$$

> [!PIEGE]
> Les deux termes de la décomposition en (c) dépendent du même tirage de $U$. L'intérêt de (b) est de s'appliquer sans hypothèse d'indépendance.

### Q14

> [!INDICATION]
> Pour (a) et (c), regrouper les termes par indice avant de calculer la variance. Isoler le cas où le paramètre vaut $1$ et vérifier séparément l'espérance de chaque différence.

> [!INDICATION]
> Dans (b), écrire $z=1-h$ près de $1$ et développer le logarithme jusqu'au premier terme qui ne se simplifie pas. Quel point de la subdivision donne $1-z=p_i$ ?

> [!INDICATION]
> Pour (d), calculer la probabilité que $Y_i/n$ dépasse un seuil positif. Comparer ensuite les deux variables sur l'événement où leur différence en valeur absolue est petite. Pour (e), revenir à l'échelle de la Q6.

#### Solution

**(a)** Pour $n\ge 2$, reprenons $p_i=(n-i+1)/n$ et posons $B_i=X'_i-Y_i$. Les $B_i$ sont indépendantes, car chacune est une fonction de la seule variable $Y_i$ et les $Y_i$ sont indépendantes.

La première différence $B_1=1-Y_1$ a pour variance $1$.

Pour $i\ge 2$, on a $0<p_i<1$ et $\alpha_i=-p_i/\ln(1-p_i)$. La Q13(c) s'applique donc avec $U=Y_i$. Comme les logarithmes se compensent dans $\Delta_n=V'_n-W'_n$, il vient

$$
\begin{aligned}
\operatorname{Var}(\Delta_n)
&=\frac1{n^2}\sum_{i=1}^n\operatorname{Var}(B_i)\\
&\le \frac1{n^2}+\frac2{n^2}\sum_{i=2}^n
\left[\left(\frac n{n-i+1}\right)^2(1-\alpha_i)^2+1\right].
\end{aligned}
$$

**(b) i.** Quand $z$ tend vers zéro par valeurs positives, son logarithme tend vers $-\infty$, donc $\phi(z)\to 1$.

À l'autre extrémité, posons $h=1-z$. Comme $\ln(1-h)=-h-h^2/2+o(h^2)$,

$$
\begin{aligned}
\phi(1-h)
&=\left(\frac{\ln(1-h)+h}{h\ln(1-h)}\right)^2\\
&=\left(\frac{-h^2/2+o(h^2)}{-h^2+o(h^2)}\right)^2\\
&\longrightarrow \frac14.
\end{aligned}
$$

La fonction est continue sur $]0,1[$. On obtient un **prolongement continu sur $[0,1]$** en posant $\phi(0)=1$ et $\phi(1)=1/4$.

**(b) ii.** Pour $z=(i-1)/n$, on a $1-z=p_i$ et $1-\alpha_i=1+(1-z)/\ln z$. Par le changement d'indice $j=i-1$,

$$
\begin{aligned}
L_n&=\frac1n\sum_{i=2}^n\left(\frac n{n-i+1}\right)^2(1-\alpha_i)^2\\
&=\frac1n\sum_{j=1}^{n-1}\phi(j/n).
\end{aligned}
$$

En ajoutant $\phi(0)/n$, qui tend vers zéro, on obtient une somme de Riemann de la fonction continue prolongée. Ainsi

$$
\boxed{L_n\longrightarrow A=\int_0^1\phi(z)\,dz>0}.
$$

En effet, $\phi$ est positive ou nulle et, par continuité en zéro, strictement positive sur un intervalle de longueur non nulle.

**(c)** Par Q12, $X'_i$ suit la loi géométrique de paramètre $p_i$ pour $i\ge 2$. Les deux variables $X'_i$ et $Y_i$ ont donc la même espérance $1/p_i$.

Pour $i=1$, leurs espérances valent toutes deux $1$. Chaque différence est donc centrée, d'où $\mathbb E(\Delta_n)=0$.

La borne de (a) s'écrit

$$
0\le\operatorname{Var}(\Delta_n)
\le\frac1{n^2}+\frac{2L_n}{n}+\frac{2(n-1)}{n^2}.
$$

Elle tend vers zéro d'après (b). Pour tout $\varepsilon>0$, l'inégalité de Bienaymé-Tchebychev donne

$$
\mathbb P(|\Delta_n|\ge\varepsilon)
\le\frac{\operatorname{Var}(\Delta_n)}{\varepsilon^2}\longrightarrow 0.
$$

Donc **$V'_n-W'_n$ converge en probabilité vers zéro**.

**(d)** Pour $t\ge 0$, on a

$$
\mathbb P(Y_i/n>t)=e^{-np_i t}=e^{-(n-i+1)t}.
$$

Les $Y_i/n$ sont indépendantes et leurs paramètres sont ceux des $Z_i$ dans l'ordre inverse. Ainsi $W'_n$ a même loi que $W_n$ et sa fonction de répartition converge vers $F$ d'après Q10.

Fixons $x\in\mathbb R$ et $\varepsilon>0$. Sur l'événement $[|\Delta_n|\le\varepsilon]$, on dispose des deux implications

$$
\begin{aligned}
W'_n\le x-\varepsilon &\Longrightarrow V'_n\le x,\\
V'_n\le x &\Longrightarrow W'_n\le x+\varepsilon.
\end{aligned}
$$

La probabilité de l'événement complémentaire vaut $r_n=\mathbb P(|\Delta_n|>\varepsilon)$. On en déduit

$$
F_{W'_n}(x-\varepsilon)-r_n
\le F_{V'_n}(x)
\le F_{W'_n}(x+\varepsilon)+r_n.
$$

Par (c), les deux bornes tendent respectivement vers $F(x-\varepsilon)$ et $F(x+\varepsilon)$. Par continuité de $F$, on peut les rendre arbitrairement proches de $F(x)$.

Il suffit de choisir $\varepsilon$ assez petit puis $n$ assez grand. Donc **$(V'_n)$ converge en loi vers la loi de Gumbel**.

Les $X'_i$, fonctions des $Y_i$ prises séparément, sont indépendantes et ont les mêmes lois respectives que les $X_i$ de Q1. Par conséquent $V_n$ et $V'_n$ ont même loi pour chaque $n$, ce qui établit aussi la conjecture de Q11(c).

**(e)** Pour $n=10^6$, en retranchant $\ln n\simeq 13{,}816$ aux bornes $12{,}65$ et $17{,}02$, on trouve environ $-1{,}17$ et $3{,}20$ au centième. La loi limite étant continue aux deux bornes, on utilise l'approximation

$$
\begin{aligned}
\mathbb P\!\left(\frac{C_n}{n}\in[12{,}65\,;\,17{,}02]\right)
&\simeq F(3{,}20)-F(-1{,}17)\\
&\simeq 0{,}96-0{,}04\\
&=\boxed{0{,}92}.
\end{aligned}
$$

La largeur de l'intervalle passe de $12{,}11$ en Q6(c) à $4{,}37$. **La Q6(c) garantit une probabilité d'au moins $0{,}92$**. Ici la convergence en loi donne une estimation, sans borne sur l'erreur pour ce $n$ fixé.

> [!METHODE]
> Le choix de $X'_i$ et $Y_i$ sur un même tirage permet de contrôler leur différence. Pour revenir à $V_n$ et $W_n$, on compare les lois des deux sommes séparément. Rien n'impose que $V_n-W_n$ ait la même loi que $V'_n-W'_n$.

> [!PIEGE]
> Une variance qui tend vers zéro contrôle les écarts à la moyenne. Oublier de calculer cette moyenne en (c) laisserait la limite indéterminée.

## Partie III

On suppose $n\ge 2$. Pour étudier la probabilité d'avoir tous les types, on cherche quels compteurs sont encore nuls. L'indépendance de ces compteurs dépend du choix du nombre d'achats.

### Q15

> [!INDICATION]
> Distinguer deux points de vue. Pour un type fixé, regarder les achats successifs. Pour un nombre d'achats fixé, additionner les effectifs de tous les types.

> [!INDICATION]
> Sous l'hypothèse d'indépendance mutuelle, que vaudrait la covariance du premier compteur avec la somme de tous les autres ?

#### Solution

**(a)** Pour un type $i$ fixé, chacun des $m$ achats fournit une vignette de ce type avec probabilité $1/n$, indépendamment des autres achats. Le nombre de succès suit donc la loi

$$
\boxed{A_{i,m}\sim\mathcal B(m,1/n)}.
$$

**(b)** Par bilinéarité de la covariance et puisque $m$ est constant,

$$
\begin{aligned}
\operatorname{Cov}(A_{1,m},m-A_{1,m})
&=-\operatorname{Var}(A_{1,m})\\
&=\boxed{-\frac{m(n-1)}{n^2}}.
\end{aligned}
$$

**(c)** Si les $A_{i,m}$ étaient mutuellement indépendantes, $A_{1,m}$ serait indépendante de la somme des autres compteurs. Or chaque paquet contient exactement une vignette, donc cette somme vaut $m-A_{1,m}$. La covariance de (b) devrait alors être nulle, alors qu'elle est strictement négative pour $m\ge 1$ et $n\ge 2$. **Les compteurs ne sont donc pas mutuellement indépendants.**

### Q16

> [!INDICATION]
> Comparer des indicatrices, puis traduire le retard de la collection par une réunion d'événements portant sur les compteurs.

> [!INDICATION]
> En (c), quelle valeur entière faut-il substituer à un seuil réel dans une inégalité stricte ? Tester l'énoncé avec deux types et un seuil juste inférieur à deux achats.

> [!INDICATION]
> Pour (d), exprimer le seuil en nombre de paquets et vérifier si la difficulté rencontrée en (c) subsiste.

#### Solution

**(a)** En chaque issue, l'indicatrice de la réunion est majorée par la somme des indicatrices. En prenant les espérances, on obtient pour tout $r\ge 1$

$$
\begin{aligned}
\mathbb P\!\left(\bigcup_{i=1}^r E_i\right)
&\le\mathbb E\!\left(\sum_{i=1}^r\mathbf 1_{E_i}\right)\\
&=\boxed{\sum_{i=1}^r\mathbb P(E_i)}.
\end{aligned}
$$

**(b)** La collection est incomplète après $m$ achats si et seulement si au moins un type est absent. Pour tout entier $m\ge 1$, la question (a), la loi binomiale de Q15(a) et l'inégalité $1+u\le e^u$ donnent

$$
\begin{aligned}
\mathbb P(C_n>m)
&\le\sum_{i=1}^n\mathbb P(A_{i,m}=0)\\
&=n\left(1-\frac1n\right)^m\\
&\le ne^{-m/n}.
\end{aligned}
$$

**(c)** **L'inégalité demandée est fausse en général.** Prenons $n=2$ et $c=3/(4\ln 2)$. Le seuil $cn\ln n$ vaut $3/2$. La probabilité de le dépasser vaut $1$ puisqu'il faut au moins deux achats.

Or la borne proposée vaut $2^{1-c}=2e^{-3/4}<1$. En effet, l'intégration de $e^u\ge 1+u$ entre zéro et $3/4$ donne $e^{3/4}\ge 1+3/4+9/32>2$.

Pour tout réel $t>0$, comme $C_n$ est entier, on a rigoureusement

$$
\begin{aligned}
\mathbb P(C_n>t)
&=\mathbb P(C_n>\lfloor t\rfloor)\\
&\le ne^{-\lfloor t\rfloor/n}\\
&\le e^{1/n}ne^{-t/n}.
\end{aligned}
$$

La première majoration vient de (b) si $\lfloor t\rfloor\ge 1$ et de $1\le n$ sinon. En prenant $t=cn\ln n$, on obtient pour tout $c>0$ la borne corrigée

$$
\boxed{\mathbb P(C_n>cn\ln n)\le e^{1/n}n^{1-c}}.
$$

Lorsque le seuil est entier, (b) donne directement $n^{1-c}$ comme demandé.

**(d)** Pour $x>-\ln n$, l'événement $[V_n>x]$ s'écrit $[C_n>n(\ln n+x)]$.

En prenant $n=2$ et $x=3/4-\ln 2$, on retrouve le seuil $3/2$ de (c), alors que $e^{-x}=2e^{-3/4}<1$. **La seconde borne est donc fausse elle aussi.**

En appliquant la majoration de (c) à $t=n(\ln n+x)>0$, on trouve

$$
\boxed{\mathbb P(V_n>x)\le e^{1/n-x}}.
$$

Si $n(\ln n+x)$ est entier, (b) donne bien la borne $e^{-x}$.

> [!PIEGE]
> La fonction $t\mapsto e^{-t/n}$ décroît. Remplacer la partie entière par $t$ dans le majorant le diminue, ce qui ne préserve pas automatiquement l'inégalité.

### Q17

> [!INDICATION]
> Commencer par fixer le nombre de paquets. Pour la loi d'un seul compteur, sommer ensuite sur toutes les valeurs possibles de ce nombre.

> [!INDICATION]
> Pour la loi du vecteur, dénombrer les suites de types qui donnent les effectifs imposés. Une fois tous les effectifs donnés, combien de valeurs de $N$ sont encore possibles ?

> [!INDICATION]
> Pour tester l'indépendance, répartir le facteur exponentiel du calcul de (c) entre les $n$ termes du produit.

#### Solution

**(a)** Dans le nouveau modèle, on suppose implicitement que le nombre $N$ d'achats est indépendant des tirages. **La loi binomiale mentionnée dans l'énoncé concerne la première coordonnée du couple.**

Conditionnellement à $[N=p]$, la seconde coordonnée vaut $p$. La première compte les succès de $p$ essais indépendants de probabilité $1/n$. D'après Q15(a), sa loi est $\mathcal B(p,1/n)$. Pour $p=0$, tous les compteurs sont nuls.

Pour tout $k\in\mathbb N$, la formule des probabilités totales puis le changement d'indice $j=p-k$ donnent

$$
\begin{aligned}
\mathbb P(\widetilde A_i=k)
&=\sum_{p=k}^\infty e^{-\lambda}\frac{\lambda^p}{p!}
\binom pk\frac1{n^k}\left(1-\frac1n\right)^{p-k}\\
&=e^{-\lambda}\frac{(\lambda/n)^k}{k!}
\sum_{j=0}^\infty\frac{[\lambda(1-1/n)]^j}{j!}\\
&=e^{-\lambda/n}\frac{(\lambda/n)^k}{k!}.
\end{aligned}
$$

Ainsi **$\widetilde A_i\sim\mathcal P(\lambda/n)$**.

**(b)** Conditionnellement à $[N=p]$, les $n^p$ suites ordonnées de types sont équiprobables. Supposons les entiers naturels $k_i$ de somme $p$.

On choisit les $k_1$ places du premier type, puis les $k_2$ places du deuxième parmi celles qui restent, et ainsi de suite. En multipliant les nombres de choix et en divisant par le nombre total de suites, on obtient

$$
\begin{aligned}
\mathbb P\!\left(\bigcap_{i=1}^n[\widetilde A_i=k_i]\,\middle|\,N=p\right)
&=\frac1{n^p}\binom{p}{k_1}\binom{p-k_1}{k_2}\cdots\binom{k_n}{k_n}\\
&=\boxed{\frac{p!}{k_1!\cdots k_n!}\frac1{n^p}}.
\end{aligned}
$$

La formule vaut aussi pour $p=0$ avec l'unique suite vide.

**(c)** Pour un $n$-uplet quelconque d'entiers naturels, posons $p=\sum_{i=1}^n k_i$. Comme $\sum_i\widetilde A_i=N$, seule la valeur $N=p$ peut contribuer. En multipliant (b) par $\mathbb P(N=p)$, on obtient

$$
\begin{aligned}
\mathbb P\!\left(\bigcap_{i=1}^n[\widetilde A_i=k_i]\right)
&=e^{-\lambda}\frac{\lambda^p}{p!}\frac{p!}{n^p\prod_{i=1}^n k_i!}\\
&=\boxed{\prod_{i=1}^n e^{-\lambda/n}\frac{(\lambda/n)^{k_i}}{k_i!}}.
\end{aligned}
$$

**(d)** D'après (a), le produit de (c) est celui des probabilités marginales pour tout $n$-uplet. Les compteurs discrets $\widetilde A_1,\ldots,\widetilde A_n$ sont donc **mutuellement indépendants**. En Q15(c), leur somme était fixée. Ici elle suit une loi de Poisson. Si l'on fixe de nouveau cette somme par conditionnement à $[N=p]$ avec $p\ge 1$, on retrouve la dépendance de Q15(c).

> [!METHODE]
> La loi d'un seul compteur nécessite une somme infinie. Pour la loi jointe, l'identité entre le nombre d'achats et la somme des compteurs élimine tous les termes sauf un.

### Q18

> [!INDICATION]
> Traduire « collection complète » en une condition portant séparément sur chacun des compteurs. Quelle probabilité élémentaire suffit-il de calculer pour un type ?

#### Solution

L'événement $D_n$ se réalise si et seulement si chacun des $n$ compteurs est strictement positif. Par l'indépendance de Q17(d) et la loi de Q17(a),

$$
\begin{aligned}
\mathbb P(D_n)&=\prod_{i=1}^n\big(1-\mathbb P(\widetilde A_i=0)\big)\\
&=\boxed{\left(1-e^{-\lambda/n}\right)^n}.
\end{aligned}
$$

### Q19

> [!INDICATION]
> Reprendre le conditionnement de Q17 par le nombre d'achats. Vérifier séparément le cas où aucun paquet n'est acheté.

> [!INDICATION]
> Comparer l'intervalle entier de (b) avec l'intervalle centré en la moyenne de la loi de Poisson et de rayon $a$.

> [!INDICATION]
> Dans la somme de (a), séparer les indices intérieurs et extérieurs à cet intervalle. À l'intérieur, utiliser la monotonie d'une fonction de répartition.

#### Solution

**(a)** Les événements $[N=p]$, pour $p\in\mathbb N$, forment un système complet d'événements de probabilités strictement positives. Le résultat admis donne la probabilité conditionnelle de compléter la collection pour $p\ge 1$. Il s'étend à $p=0$, les deux probabilités étant alors nulles.

Par la formule des probabilités totales,

$$
\begin{aligned}
\mathbb P(D_n)
&=\sum_{p=0}^\infty\mathbb P(D_n\mid N=p)\mathbb P(N=p)\\
&=\boxed{\sum_{p=0}^\infty\mathbb P(C_n\le p)\mathbb P(N=p)}.
\end{aligned}
$$

**(b)** Pour $\lambda>1$ et $\sqrt\lambda<a<\lambda$, prenons $I=[k_1,k_2]$. Ses bornes sont $k_1=\lfloor\lambda-a\rfloor$ et $k_2=\lfloor\lambda+a\rfloor+1$.

L'événement $[|N-\lambda|<a]$ est inclus dans $[N\in I]$. L'espérance et la variance de $N$ valent $\lambda$. Par Bienaymé-Tchebychev,

$$
\begin{aligned}
\sum_{p=k_1}^{k_2}\mathbb P(N=p)
&\ge 1-\mathbb P(|N-\lambda|\ge a)\\
&\ge \boxed{1-\frac{\lambda}{a^2}}.
\end{aligned}
$$

**(c)** Posons $G(p)=\mathbb P(C_n\le p)$. Cette fonction est croissante et comprise entre $0$ et $1$. Dans (a), conserver seulement les indices de $I$ donne

$$
\begin{aligned}
\mathbb P(D_n)&\ge G(k_1)\mathbb P(N\in I)\\
&\ge \boxed{\mathbb P(C_n\le k_1)\left(1-\frac{\lambda}{a^2}\right)}.
\end{aligned}
$$

En majorant $G(p)$ par $G(k_2)$ sur $I$ et par $1$ hors de $I$, on trouve de même

$$
\begin{aligned}
\mathbb P(D_n)&\le G(k_2)\mathbb P(N\in I)+\mathbb P(N\notin I)\\
&\le \boxed{\mathbb P(C_n\le k_2)+\frac{\lambda}{a^2}}.
\end{aligned}
$$

> [!PIEGE]
> Pour une minoration, on peut abandonner les termes positifs de la somme hors de l'intervalle. Pour une majoration, il faut tenir compte de leur contribution.

### Q20

> [!INDICATION]
> Pour appliquer Q19, comparer $a$ à $\lambda$ et $a^2$ à $\lambda$. Quelle erreur d'arrondi reste-t-il après division d'un nombre d'achats par $n$ ?

> [!INDICATION]
> En (b), fixer $x$ et chercher séparément la valeur de $c_n$ qui fait apparaître ce seuil à gauche de l'encadrement, puis celle qui le fait apparaître à droite.

> [!INDICATION]
> Appliquer le calcul logarithmique de Q10(b) en vérifiant qu'il reste valable lorsque son argument dépend de $n$ et converge.

#### Solution

**(a)** Posons $\lambda=n(\ln n+c_n)$ et $a=n^{2/3}$. Comme $(c_n)$ est bornée, $\lambda\sim n\ln n$ et $a/\lambda$ tend vers zéro. Pour $r_n(t)=(\ln n+t)/n^{1/3}$, on a

$$
\frac{\lambda}{a^2}=r_n(c_n)\longrightarrow 0.
$$

Pour $n$ assez grand, $\lambda>1$ et $\sqrt\lambda<a<\lambda$. On peut donc appliquer Q19(c). Par Q18, avec $e^{-\lambda/n}=e^{-c_n}/n$, on obtient

$$
\mathbb P(D_n)=\left(1-\frac{e^{-c_n}}n\right)^n.
$$

Posons $d_n=n^{-1/3}+1/n$. Comme $k_1\ge\lambda-a-1$ et $k_2\le\lambda+a+1$, on a

$$
\begin{aligned}
\frac{k_1}n-\ln n&\ge c_n-d_n,\\
\frac{k_2}n-\ln n&\le c_n+d_n.
\end{aligned}
$$

Or $[C_n\le k]=[V_n\le k/n-\ln n]$. Par croissance de la fonction de répartition de $V_n$, l'encadrement de Q19(c) donne bien

$$
\boxed{
\begin{aligned}
\mathbb P(V_n\le c_n-d_n)\big(1-r_n(c_n)\big)
&\le\left(1-\frac{e^{-c_n}}n\right)^n\\
&\le\mathbb P(V_n\le c_n+d_n)+r_n(c_n).
\end{aligned}}
$$

**(b)** Notons $J_n(t)=(1-e^{-t}/n)^n$. Pour tout réel $x$, on applique la borne de droite de (a) à $c_n=x-d_n$, puis la borne de gauche à $c_n=x+d_n$. Ces deux suites tendent vers $x$. Comme $1-r_n(x+d_n)>0$ à partir d'un certain rang,

$$
\begin{aligned}
J_n(x-d_n)-r_n(x-d_n)
&\le\mathbb P(V_n\le x)\\
&\le\frac{J_n(x+d_n)}{1-r_n(x+d_n)}.
\end{aligned}
$$

Pour toute suite $t_n\to x$, on a $r_n(t_n)\to 0$ et, par l'équivalent du logarithme en Q10(b),

$$
n\ln\!\left(1-\frac{e^{-t_n}}n\right)\longrightarrow -e^{-x}.
$$

Les deux bornes convergent donc vers $F(x)=e^{-e^{-x}}$. Par encadrement,

$$
\boxed{\mathbb P(V_n\le x)\longrightarrow e^{-e^{-x}}}.
$$

La continuité de $F$ sur $\mathbb R$ établit de nouveau **la convergence en loi de $(V_n)$ vers la loi de Gumbel**.

> [!METHODE]
> En (a), la quantité dont on connaît la limite est au milieu. Les deux décalages opposés de (b) permettent d'encadrer à son tour la probabilité cherchée, avec le même seuil fixe dans les deux inégalités.

## Bilan

La collection demande en moyenne $nH_n$ achats, soit $n\ln n+\gamma n+o(n)$. Les deux démonstrations conduisent à la même limite, pour tout réel $x$,

$$
\mathbb P\big(C_n\le n\ln n+nx\big)\longrightarrow e^{-e^{-x}}.
$$

- **Estimer une somme.** L'encadrement du reste en Q2 permet de choisir le nombre de termes avant le calcul. En Q3, la comparaison à une intégrale explique le terme logarithmique.
- **Comparer deux variables.** En Q14, on construit à partir des mêmes tirages une attente discrète et une attente continue. Le contrôle de leur différence permet de transférer une convergence en loi.
- **Revenir à un nombre d'achats fixé.** En Q17, un nombre d'achats de loi de Poisson rend indépendants les effectifs des différents types. Les Q19 et Q20 exploitent sa concentration autour de sa moyenne pour revenir au problème initial.
