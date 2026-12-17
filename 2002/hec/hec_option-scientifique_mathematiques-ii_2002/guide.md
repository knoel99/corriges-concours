# HEC Option scientifique — Mathématiques II 2002 · Corrigé guidé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | GPT-6.2 Astra | max · vitesse non renseignée | non renseignée | — |

## Présentation du sujet

Comment reconnaître la loi d’une durée à partir d’une équation intégrale sur sa fonction de répartition ? Le sujet construit l’outil dont il a besoin : la **transformée de Laplace**, qui associe à $f$ les intégrales de $f(t)$ contre les poids $e^{-xt}$, pour $x>0$.

- **Parties I et II (Q1 à Q10).** On apprend à transformer une exponentielle, un produit par une exponentielle, puis une dérivée. On établit aussi comment dériver la transformée elle-même. Ce sont deux opérations différentes.
- **Partie III (Q11 à Q20).** Une moyenne de variables exponentielles se concentre au voisinage d’un point $x$ choisi à l’avance. L’espérance de $f$ appliquée à cette moyenne peut se lire de deux façons : comme une approximation de $f(x)$ et comme une expression faisant intervenir $L(f)$. C’est le principe de l’inversion.
- **Partie IV (Q21 à Q36).** Il faut distinguer l’attente avant le guichet de la présence totale dans la poste. Deux relations entre fonctions de répartition deviennent deux équations algébriques entre transformées. Il reste à identifier les fonctions et à fixer une constante.

**Organisation possible des quatre heures.** Réserver environ 50 minutes aux deux premières parties, une heure à la troisième et 1 h 45 à la quatrième, ce qui laisse 25 minutes de relecture. Les premières opérations sur $L$, les calculs de densité et la relation entre les instants d’arrivée et de départ sont abordables indépendamment des questions les plus techniques. En cas de blocage sur le découpage en intervalles de IV.3, utiliser l’identité proposée en IV.4 pour poursuivre.

## Partie I — Définition de l’application $L$

Dans cette partie, $t$ est la variable intégrée, tandis que $x$ est fixé, strictement positif. L’appartenance à $E$ exige une convergence **absolue pour chaque** $x>0$, pas une majoration uniforme par rapport à $x$.

### Q1
> [!INDICATION]
> Placer $E$ dans l’espace des fonctions continues, puis examiner la fonction nulle et une combinaison linéaire. Quelle inégalité conserve le contrôle de la valeur absolue ?

#### Solution

**I.1.a.** L’intégrale qui correspond à la fonction nulle vaut zéro pour tout $x>0$. Prenons maintenant $f,g\in E$, deux réels $a,b$, et fixons $x>0$. L’inégalité triangulaire donne
$$e^{-xt}|af(t)+bg(t)|\le |a|e^{-xt}|f(t)|+|b|e^{-xt}|g(t)|.$$
Les deux termes de droite ont une intégrale finie par définition de $E$. Leur somme en a donc une, ce qui assure la convergence absolue pour $af+bg$. La continuité est conservée par combinaison linéaire. **$E$ est un sous-espace vectoriel de l’espace des fonctions continues sur $[0,+\infty[$.**

### Q2
> [!INDICATION]
> Remplacer $|f(t)|$ par une borne indépendante de $t$ avant d’intégrer.

#### Solution

**I.1.b.** Si $f$ est continue bornée, choisissons $M$ tel que $|f(t)|\le M$ pour tout $t\ge0$. Pour $x>0$, le poids exponentiel donne
$$\int_0^\infty e^{-xt}|f(t)|\,dt\le M\int_0^\infty e^{-xt}\,dt.$$
L’intégrale du membre de droite, sans le facteur $M$, vaut $1/x$. Elle est finie pour chaque paramètre autorisé, ce qui établit **$f\in E$**.

> [!PIEGE]
> On ne demande pas que $f$ elle-même soit intégrable. La fonction constante $1$ est un exemple utile : son intégrale sur la demi-droite diverge, mais elle appartient à $E$.

### Q3
> [!INDICATION]
> Distinguer les deux vérifications : la valeur de l’image existe-t-elle en chaque point ? Comment cette valeur dépend-elle d’une combinaison linéaire ?

#### Solution

**I.2.a.** La définition de $E$ assure que l’intégrale
$$L(f)(x)=\int_0^\infty e^{-xt}f(t)\,dt$$
définit un réel pour chaque $x>0$. Pour $f,g\in E$, la combinaison $af+bg$ est encore dans $E$ par I.1.a. La linéarité de l’intégrale donne, point par point,
$$L(af+bg)(x)=aL(f)(x)+bL(g)(x).$$
Il s’agit donc d’une **égalité de fonctions**, qui prouve la linéarité de $L$ vers l’espace annoncé. Aucune propriété de dérivabilité n’est encore nécessaire.

### Q4
> [!INDICATION]
> Pour l’appartenance à $E$, utiliser la question sur les fonctions bornées. Pour le calcul, regrouper les deux exponentielles avant de chercher une primitive.

#### Solution

**I.2.b.** Sur la demi-droite, $\varepsilon_\lambda(t)=e^{-\lambda t}$ est comprise entre $0$ et $1$ lorsque $\lambda\ge0$. Elle est continue, donc dans $E$. Le produit du poids et de $\varepsilon_\lambda(t)$ est $e^{-(x+\lambda)t}$. Le nombre $x+\lambda$ est strictement positif ; la primitive $-e^{-(x+\lambda)t}/(x+\lambda)$ tend donc vers zéro en $+\infty$. D’où
$$\boxed{L(\varepsilon_\lambda)(x)=\frac{1}{x+\lambda}.}$$
En particulier, $L(1)(x)=1/x$. Cette paire de formules permettra de revenir des fractions rationnelles aux fonctions dans la partie IV.

### Q5
> [!INDICATION]
> Écrire d’abord l’intégrale avec une valeur absolue. À quel paramètre de la définition de $E$ correspond le nouveau poids ?

#### Solution

**I.2.c.** Le produit $\varepsilon_\lambda f$ est continu. Pour sa convergence absolue, on a exactement
$$\int_0^\infty e^{-xt}|\varepsilon_\lambda(t) f(t)|\,dt
=\int_0^\infty e^{-(x+\lambda)t}|f(t)|\,dt.$$
Le membre de droite est fini puisque $f\in E$ et que $x+\lambda>0$. Le produit appartient donc à $E$. La même identité, sans valeur absolue sur $f$, donne
$$\boxed{L(\varepsilon_\lambda f)(x)=L(f)(x+\lambda).}$$

> [!METHODE]
> Le signe de la translation se vérifie en recomposant le poids : multiplier par une exponentielle décroissante renforce la décroissance, donc augmente le paramètre du poids.

### Q6
> [!INDICATION]
> Commencer sur un segment pour intégrer par parties. À quelle borne la valeur de $H$ subsiste-t-elle ?

> [!INDICATION]
> La croissance de $H$ renseigne sur le signe de $H'$, non sur l’existence d’une borne supérieure de $H'$.

#### Solution

**I.3.** Pour $R>0$, intégrons par parties en dérivant $t\mapsto e^{-xt}$ :
$$\int_0^R e^{-xt}H'(t)\,dt
=e^{-xR}H(R)-H(0)+x\int_0^R e^{-xt}H(t)\,dt.$$
Le produit $e^{-xR}H(R)$ tend vers zéro car $H$ est bornée. La dernière intégrale a une limite finie puisque $H\in E$. Cela donne une limite finie au membre de gauche. Comme $H$ est croissante et dérivable, $H'\ge0$ ; la même limite concerne donc l’intégrale avec $|H'|$. Enfin $H'$ est continue puisque $H$ est de classe $\mathcal C^1$. On a bien $H'\in E$ et
$$\boxed{L(H')(x)=xL(H)(x)-H(0).}$$

> [!PIEGE]
> Le terme en zéro est indispensable. Pour $H=1$, le membre de gauche est nul : c’est précisément la soustraction de $H(0)$ qui fait disparaître $xL(1)(x)$.

## Partie II — Dérivabilité de la fonction $L(f)$

On fixe $x>0$. La dérivation formelle de $e^{-xt}$ par rapport à $x$ est immédiate. La question est de justifier qu’après intégration sur un intervalle infini, le quotient de différences tend encore vers l’expression prévue. On contrôle ici directement l’erreur.

### Q7
> [!INDICATION]
> Réserver une partie de la décroissance exponentielle : $h$ peut être négatif, mais il peut être choisi petit par rapport à $x$.

> [!INDICATION]
> Appliquer la formule de Taylor à l’exponentielle entre $0$ et $-ht$. Majorer sa dérivée seconde sur tout le segment, quel que soit le signe de $h$.

#### Solution

**II.1.a — Contrôle de l’exponentielle.** Il suffit, pour la dérivée en $x$, de considérer $0<|h|<x/2$. Pour $t>0$, on a
$$e^{-xt}e^{|h|t}=e^{-(x-|h|)t}\le e^{-xt/2}.$$
En particulier, $e^{-(x+h)t}\le e^{-xt/2}$. Pour un réel $v$, le reste de Taylor dans $e^v=1+v+R$ est de la forme $R=v^2e^\theta/2$ avec $\theta$ entre $0$ et $v$. Il est positif ou nul et au plus égal à $v^2e^{|v|}/2$. Avec $v=-ht$,
$$0\le e^{-ht}-1+ht\le \frac{h^2t^2}{2}e^{|h|t}.$$
En multipliant par $e^{-xt}$, on en déduit
$$\boxed{0\le e^{-(x+h)t}-e^{-xt}+ht e^{-xt}\le \frac{h^2t^2}{2}e^{-xt/2}.}$$
L’intérêt de cette dernière borne est de garder un poids exponentiel **indépendant de $h$**.

### Q8
> [!INDICATION]
> Soustraire du quotient de différences sa limite pressentie. Le reste de Taylor de la question précédente est alors divisé par un facteur de taille $|h|$.

#### Solution

**II.1.b — Quotient de différences.** Posons
$$D_h(t)=\frac{e^{-(x+h)t}-e^{-xt}}{h}.$$
Le terme linéaire en $h$ dans le développement du numérateur est $-ht e^{-xt}$. La différence entre le quotient et $-te^{-xt}$ vérifie donc
$$\boxed{|D_h(t)+te^{-xt}|\le\frac{|h|}{2}t^2e^{-xt/2}.}$$
Le quotient lui-même se contrôle par les accroissements finis : $D_h(t)=-te^{-\xi t}$ pour un $\xi$ entre $x$ et $x+h$. Puisque $\xi\ge x/2$, on a $|D_h(t)|\le te^{-xt/2}$.

Pour tout $T>0$, la multiplication de l’estimation de l’erreur par $|f(t)|$ et l’intégration donnent
$$\left|\int_0^T \bigl(D_h(t)+te^{-xt}\bigr)f(t)\,dt\right|
\le \frac{|h|}{2}\int_0^T t^2e^{-xt/2}|f(t)|\,dt.$$
Il reste à vérifier que le membre de droite garde une borne utile pour des $T$ arbitrairement grands.

### Q9
> [!INDICATION]
> Comparer un poids polynomial fois une exponentielle à une exponentielle de décroissance plus lente.

> [!INDICATION]
> Dans l’erreur intégrée, isoler un facteur qui tend vers zéro avec $h$ et une intégrale finie qui ne dépend plus de $h$.

#### Solution

**II — Passage à la dérivée première.** Fixons $a>0$ et un entier $m\ge0$. La fonction $t\mapsto t^m e^{-at/2}$ est bornée : elle est continue sur la demi-droite et tend vers zéro à l’infini. En notant $C_{m,a}$ une borne, il vient
$$t^m e^{-at}|f(t)|\le C_{m,a}e^{-at/2}|f(t)|.$$
Le membre de droite est intégrable par définition de $E$, appliquée au paramètre $a/2$. La continuité de $f_m:t\mapsto t^m f(t)$ donne donc $f_m\in E$. En particulier, la constante
$$C_x=\frac12\int_0^\infty t^2e^{-xt/2}|f(t)|\,dt$$
est finie. L’intégrale de $te^{-xt}f(t)$ est elle aussi absolument convergente.

Faisons tendre $T$ vers l’infini dans l’estimation de II.1.b. Par linéarité, l’intégrale de $D_h f$ devient le quotient de différences de $L(f)$. Ainsi
$$\left|\frac{L(f)(x+h)-L(f)(x)}{h}+\int_0^\infty te^{-xt}f(t)\,dt\right|\le C_x|h|.$$
Cette fois, on peut faire tendre $h$ vers zéro, d’où
$$\boxed{(L(f))'(x)=-\int_0^\infty te^{-xt}f(t)\,dt.}$$

> [!METHODE]
> Lorsque le paramètre de décroissance est strictement positif, on peut en utiliser une partie pour absorber un facteur polynomial et conserver le reste pour l’intégrabilité. Cette preuve ne suppose pas $f$ bornée.

### Q10
> [!INDICATION]
> Appliquer le résultat sur la première dérivée non plus à $f$ seulement, mais aux fonctions $t\mapsto t^m f(t)$.

#### Solution

**II.d — Dérivées successives.** On vient d’établir deux faits pour chaque entier $m\ge0$ : $f_m$ appartient à $E$, et la dérivée de $L(f_m)$ est $-L(f_{m+1})$. Au rang zéro, $L(f)=L(f_0)$. Si au rang $k$ on a $(L(f))^{(k)}=(-1)^kL(f_k)$, on peut dériver le membre de droite et obtenir $(-1)^{k+1}L(f_{k+1})$. Cela prouve par récurrence
$$\boxed{(L(f))^{(k)}(x)=(-1)^k\int_0^\infty t^k e^{-xt}f(t)\,dt.}$$
Toutes les dérivées existent sur $]0,+\infty[$ et sont elles-mêmes dérivables, donc continues. C’est la régularité $\mathcal C^\infty$ annoncée.

> [!PIEGE]
> La partie I transformait $H'$, dérivée par rapport au temps. Ici on dérive $L(f)$ par rapport au paramètre du poids. Le facteur $-t$ provient du poids et il n’est pas nécessaire que $f$ soit dérivable.

## Partie III — Injectivité de l’application $L:f\mapsto L(f)$

On cherche désormais à retrouver $f(x)$ pour $x>0$ fixé et $f$ continue bornée. **Rappel de cours :** une exponentielle de paramètre $r$ a pour moyenne $1/r$ et pour variance $1/r^2$. Le choix $r=1/x$ centre donc les moyennes empiriques au point où l’on veut connaître $f$.

### Q11
> [!INDICATION]
> Partir du cas d’une exponentielle. Pour passer d’une somme de $n$ termes à une somme de $n+1$ termes, utiliser l’indépendance et les supports des densités.

#### Solution

**III.1.a.** La densité d’un $X_k$ sur la demi-droite est $e^{-u/x}/x$. Elle est nulle pour $u<0$. Montrons que, pour $u>0$, celle de $S_n$ vaut
$$q_n(u)=\frac{u^{n-1}e^{-u/x}}{(n-1)!\,x^n}.$$
C’est bien la densité voulue pour $n=1$. Si la formule est vraie pour $S_n$, la densité de $S_n+X_{n+1}$ est le produit de convolution des deux densités. Pour une valeur $u>0$, seuls les $v$ tels que $v\ge0$ et $u-v\ge0$ contribuent :
$$\begin{aligned}
q_{n+1}(u)
&=\int_0^u \frac{v^{n-1}e^{-v/x}}{(n-1)!\,x^n}\frac{e^{-(u-v)/x}}{x}\,dv\\
&=\frac{e^{-u/x}}{(n-1)!\,x^{n+1}}\int_0^u v^{n-1}\,dv\\
&=\frac{u^ne^{-u/x}}{n!\,x^{n+1}}.
\end{aligned}$$
La récurrence est établie. La densité est nulle à gauche de zéro ; sa valeur en zéro peut être choisie par continuité à droite.

### Q12
> [!INDICATION]
> Écrire l’événement $S_n/n\le u$ en fonction de $S_n$, puis dériver la fonction de répartition obtenue.

#### Solution

**III.1.b.** Notons $Y_n=S_n/n$. Comme $n>0$, on a $P(Y_n\le u)=P(S_n\le nu)$. La dérivée de cette fonction en $u>0$ est $nq_n(nu)$. Dans la puissance de $nu$, il y a déjà un facteur $n^{n-1}$ ; la dérivation apporte le dernier facteur $n$. Ainsi
$$\boxed{p_n(u)=\frac{(n/x)^n}{(n-1)!}u^{n-1}e^{-nu/x}\qquad(u>0).}$$
Cette densité est nulle pour $u<0$ et on lui donne sa valeur limite à droite en $0$. C’est la puissance $u^{n-1}$ qui permettra plus loin d’utiliser une dérivée d’ordre $n-1$.

### Q13
> [!INDICATION]
> Calculer la variance de la moyenne, puis utiliser une inégalité qui majore la probabilité d’un écart à l’espérance.

#### Solution

**III.2.a.** Par linéarité de l’espérance, $E(Y_n)=x$. L’indépendance donne $\operatorname{Var}(S_n)=nx^2$. Le facteur $1/n$ dans la moyenne agit au carré sur la variance :
$$\operatorname{Var}(Y_n)=\frac{x^2}{n}.$$
Pour chaque $a>0$ fixé, l’inégalité de Bienaymé-Tchebychev donne
$$P(|Y_n-x|\ge a)\le\frac{x^2}{na^2}.$$
Le majorant tend vers zéro. Ainsi **$Y_n$ converge en probabilité vers $x$** ; de façon équivalente, la probabilité d’appartenir à $]x-a,x+a[$ tend vers $1$.

### Q14
> [!INDICATION]
> Une précision est imposée sur les valeurs de $f$. La continuité fournit une précision suffisante sur les arguments. Prendre ensuite la contraposée.

#### Solution

**III.2.b.** Fixons $\varepsilon>0$. La continuité de $f$ en $x$ donne un nombre $a>0$ tel que, pour $u\ge0$,
$$|u-x|<a\ \Longrightarrow\ |f(u)-f(x)|<\varepsilon.$$
Appliquons cette implication à $u=Y_n$. Si l’écart sur les valeurs de $f$ est au moins $\varepsilon$, l’écart sur les arguments ne peut pas être inférieur à $a$. On obtient l’inclusion
$$\{|f(Y_n)-f(x)|\ge\varepsilon\}\subset\{|Y_n-x|\ge a\}.$$
En prenant les probabilités, on obtient l’inégalité voulue, **avec le même $a$ pour tout $n$**.

> [!PIEGE]
> L’inclusion n’est généralement pas une égalité : deux arguments éloignés peuvent avoir la même image par $f$. On n’utilise ni injectivité ni continuité uniforme de $f$.

### Q15
> [!INDICATION]
> Dans le majorant de la question précédente, quel paramètre faut-il garder fixe quand $n$ tend vers l’infini ?

#### Solution

**III.2.c.** Après le choix de $\varepsilon$, fixons le $a$ de continuité. Les deux questions précédentes donnent
$$P(|f(Y_n)-f(x)|\ge\varepsilon)\le\frac{x^2}{na^2}.$$
Ainsi
$$\boxed{\lim_{n\to\infty}P(|f(Y_n)-f(x)|\ge\varepsilon)=0.}$$
L’événement défini avec $>\varepsilon$ étant contenu dans celui défini avec $\ge\varepsilon$, la conclusion vaut également pour lui.

### Q16
> [!INDICATION]
> Sur l’événement favorable, utiliser le seuil de précision. Sur l’autre événement, utiliser une borne valable pour toutes les valeurs possibles de $Y_n$.

#### Solution

**III.3.a.** Notons $Z_n=|f(Y_n)-f(x)|$ et $A_n=\{Z_n<\varepsilon\}$. Sur $A_n$, on peut majorer $Z_n$ par $\varepsilon$. En dehors de $A_n$, le seuil ne fournit plus de majorant, mais la bornitude de $f$ donne
$$Z_n\le |f(Y_n)|+|f(x)|\le2M.$$
Comme les deux indicatrices $\mathbf 1_{A_n}$ et $\mathbf 1_{A_n^c}$ sélectionnent les deux cas complémentaires, on a l’inégalité entre variables aléatoires
$$\boxed{Z_n\le\varepsilon\mathbf 1_{A_n}+2M\mathbf 1_{A_n^c}.}$$

### Q17
> [!INDICATION]
> L’espérance d’une indicatrice est une probabilité. Faire tendre $n$ vers l’infini avant de faire varier le seuil $\varepsilon$.

#### Solution

**III.3.b.** Toutes les variables de l’inégalité précédente sont bornées. En passant aux espérances et en utilisant $P(A_n)\le1$, on trouve
$$0\le E(Z_n)\le\varepsilon+2M P(A_n^c).$$
Pour l’$\varepsilon$ fixé, $P(A_n^c)$ tend vers zéro d’après III.2.c. La limite supérieure de $E(Z_n)$ est donc au plus $\varepsilon$. Comme c’est vrai pour tout $\varepsilon>0$ et que $E(Z_n)\ge0$, on a $E(Z_n)\to0$.

Enfin l’inégalité triangulaire pour l’espérance donne
$$|E(f(Y_n))-f(x)|\le E(Z_n).$$
On en déduit $\boxed{E(f(Y_n))\longrightarrow f(x)}$.

> [!METHODE]
> Pour obtenir une convergence en moyenne, on a séparé une erreur petite d’une erreur éventuellement grande mais bornée et rare. La convergence en probabilité seule ne justifierait pas le passage aux espérances.

### Q18
> [!INDICATION]
> Écrire l’espérance sous forme intégrale et remplacer la densité par sa formule. Comparer la puissance de la variable d’intégration et le paramètre exponentiel avec la formule de la partie II.

#### Solution

**III.4.a.** Par la formule de transfert, $E(f(Y_n))=\int_0^\infty f(u)p_n(u)\,du$. Elle s’applique puisque $|f|p_n\le Mp_n$ et que $p_n$ est de masse $1$. On a donc une première expression de la valeur cherchée :
$$f(x)=\lim_{n\to\infty}\int_0^\infty f(u)p_n(u)\,du.$$
En développant l’intégrale, on trouve
$$E(f(Y_n))=\frac{(n/x)^n}{(n-1)!}\int_0^\infty u^{n-1}e^{-(n/x)u}f(u)\,du.$$
L’ordre de dérivation se lit sur $u^{n-1}$ et le point d’évaluation sur $e^{-(n/x)u}$. La partie II transforme donc cette convergence en la formule d’inversion
$$\boxed{f(x)=\lim_{n\to\infty}\frac{(-1)^{n-1}}{(n-1)!}
\left(\frac n x\right)^n (L(f))^{(n-1)}\left(\frac n x\right).}$$

> [!METHODE]
> Pour vérifier les indices, essayer $f=1$. La dérivée d’ordre $n-1$ de $p\mapsto1/p$ vaut $(-1)^{n-1}(n-1)!/p^n$. Dans la formule, tous les facteurs se compensent exactement, même avant le passage à la limite.

### Q19
> [!INDICATION]
> Que peut-on dire des dérivées de fonctions égales sur un intervalle ouvert ? Traiter séparément l’extrémité zéro.

#### Solution

**III.4.b.** Si $L(f)=L(g)$ sur $]0,+\infty[$, ces deux fonctions indéfiniment dérivables y ont les mêmes dérivées de chaque ordre. Fixons $x>0$. Pour chaque $n$, les expressions de III.4.a pour $f$ et $g$ sont égales. Leurs limites sont donc égales : $f(x)=g(x)$. Il ne faut pas substituer $x=0$ dans la formule d’inversion ; on fait plutôt tendre $x$ vers zéro par valeurs positives et on utilise la continuité des deux fonctions. On a ainsi **$f=g$ sur tout $[0,+\infty[$**.

### Q20
> [!INDICATION]
> Pour un $x>0$ fixé, suivre les points où la formule d’inversion évalue les dérivées. L’égalité est-elle nécessaire dès le premier terme de la suite ?

#### Solution

**III.4.c.** Les transformées et leurs dérivées sont égales en tout point de $]a,+\infty[$. Fixons $x>0$. Dès que $n>ax$, le point $n/x$ appartient à cet intervalle. Les deux suites de III.4.a coïncident donc à partir d’un certain rang, ce qui suffit pour leur donner la même limite. On obtient encore $f(x)=g(x)$, puis $f(0)=g(0)$ par continuité à droite.

**Autre démonstration.** Par I.2.c, la transformée de $t\mapsto e^{-at}(f(t)-g(t))$ est nulle sur tout $]0,+\infty[$. Cette fonction est continue bornée. Par III.4.b, elle est identiquement nulle ; le facteur $e^{-at}$ ne s’annulant pas, $f=g$.

## Partie IV — Étude du régime permanent d’une file d’attente

La notation $S_n$ désigne maintenant le **service du client $n$**, et non plus une somme. On note $U_n$ son attente et $W_n=U_n+S_n$ sa présence totale. $F_n$ décrit $U_n$, $G_n$ décrit $W_n$. On emploie $z$ pour une durée et $p$ pour l’argument d’une transformée. Les taux d’arrivée et de service sont respectivement $\lambda$ et $\mu$, avec $0<\lambda<\mu$.

### Q21
> [!INDICATION]
> Écrire sur la même échelle de temps la date de départ du client précédent et la date d’arrivée du nouveau client.

#### Solution

**IV.1.** Le client $n-1$ part à la date $T_{n-1}+W_{n-1}$. Le suivant arrive à la date $T_n=T_{n-1}+A_n$. Avec un guichet unique et un service dans l’ordre d’arrivée, aucun client antérieur au client $n$ ne reste à servir après le départ du client $n-1$.

Si $W_{n-1}<A_n$, le guichet s’est donc libéré avant l’arrivée et $U_n=0$. Si $W_{n-1}\ge A_n$, la durée restant à attendre est $W_{n-1}-A_n$, ce qui donne aussi zéro en cas d’égalité. En réunissant ces cas,
$$\boxed{U_n=(W_{n-1}-A_n)^+,}$$
où $y^+=\max(y,0)$.

### Q22
> [!INDICATION]
> Identifier les arrivées et les services nécessaires pour calculer la date de départ du client $n-1$. L’interarrivée suivante fait-elle partie de ces données ?

#### Solution

**IV.2.** Par exemple, si la file part vide, $W_1=S_1$. La récurrence
$$W_j=S_j+(W_{j-1}-A_j)^+$$
exprime ensuite $W_{n-1}$ comme une fonction des arrivées et services d’indices au plus $n-1$. La famille de ces variables est indépendante de $A_n$ par l’hypothèse d’indépendance mutuelle. Toute fonction de cette famille, en particulier **$W_{n-1}$, est indépendante de $A_n$**.

Avec une charge initiale aléatoire, le même argument incorpore l’état initial au passé de la file, pris indépendant des données futures. C’est ce caractère non anticipatif qui importe ; ce n’est pas la forme exponentielle des lois qui justifie l’indépendance.

### Q23
> [!INDICATION]
> Découper les valeurs de $A_n$ en intervalles de longueur $h$. Dans chacun, remplacer le seuil aléatoire imposé à $W_{n-1}$ par l’une des extrémités.

> [!INDICATION]
> Pour transformer la majoration en intégrale, comparer la masse d’un intervalle à celle de l’intervalle immédiatement à sa droite.

#### Solution

**IV.3.a.** Fixons $z\ge0$ et $h>0$. Pour $k\ge0$, posons
$$I_k=[kh,(k+1)h[,\qquad B_k=\{A_n\in I_k,\ U_n\le z\}.$$
La masse $b_k=P(A_n\in I_k)$ est l’intégrale de $\lambda e^{-\lambda s}$ sur $I_k$, soit
$$b_k=e^{-\lambda kh}(1-e^{-\lambda h}).$$
Comme $z\ge0$, prendre la partie positive de $W_{n-1}-A_n$ ne change pas la condition d’être inférieur ou égal à $z$. Sur $\{A_n\in I_k\}$, il suffit donc que $W_{n-1}\le z+kh$ pour que $U_n\le z$. Réciproquement, si $U_n\le z$, on a nécessairement $W_{n-1}\le z+(k+1)h$. L’indépendance de IV.2 permet de multiplier les probabilités aux deux bornes :
$$b_kG_{n-1}(z+kh)\le P(B_k)\le b_kG_{n-1}(z+(k+1)h).$$

Pour la seconde majoration, posons $K(s)=\lambda e^{-\lambda s}G_{n-1}(z+s)$. Sur l’intervalle **suivant** $I_{k+1}$, la fonction de répartition est au moins égale à $G_{n-1}(z+(k+1)h)$. Par conséquent,
$$\int_{(k+1)h}^{(k+2)h}K(s)\,ds\ge b_{k+1}G_{n-1}(z+(k+1)h).$$
Or $b_{k+1}=e^{-\lambda h}b_k$. On en déduit
$$\boxed{P(B_k)\le e^{\lambda h}\int_{(k+1)h}^{(k+2)h}K(s)\,ds.}$$

### Q24
> [!INDICATION]
> Reprendre cette fois la borne inférieure sur $P(B_k)$ et utiliser l’intervalle situé à gauche de $I_k$.

#### Solution

**IV.3.b.** Pour $k\ge1$, l’intervalle $I_{k-1}$ existe. Sur celui-ci, $s\le kh$ et, par croissance de la fonction de répartition,
$$\int_{(k-1)h}^{kh}K(s)\,ds\le b_{k-1}G_{n-1}(z+kh).$$
Pour obtenir à droite le produit $b_kG_{n-1}(z+kh)$, on multiplie par $e^{-\lambda h}$. Ce produit minore $P(B_k)$ par IV.3.a ; ainsi
$$\boxed{e^{-\lambda h}\int_{(k-1)h}^{kh}K(s)\,ds\le P(B_k).}$$

> [!PIEGE]
> Les facteurs exponentiels corrigent le décalage des **masses** des intervalles. Les masses décroissent vers la droite. Ce constat permet de retrouver les signes des exposants sans les mémoriser.

### Q25
> [!INDICATION]
> Additionner sur la partition. Vérifier quel est le premier intervalle effectivement intégré pour chacune des deux bornes.

#### Solution

**IV.3.c.** Les $I_k$, pour $k\ge0$, recouvrent les valeurs possibles de $A_n$ et sont disjoints. Par conséquent,
$$F_n(z)=\sum_{k=0}^{\infty}P(B_k).$$
En sommant les majorations de IV.3.a, les intervalles intégrés vont de $I_1$ à l’infini : l’intégrale commence en $h$. En sommant les minorations de IV.3.b à partir de $k=1$, les intervalles intégrés commencent par $I_0$ ; négliger $P(B_0)\ge0$ est permis pour une borne inférieure. Cela donne
$$\boxed{e^{-\lambda h}\int_0^\infty K(s)\,ds\le F_n(z)\le e^{\lambda h}\int_h^\infty K(s)\,ds.}$$

### Q26
> [!INDICATION]
> Faire tendre la largeur des intervalles vers zéro. Pour le morceau d’intégrale manquant, utiliser le fait qu’une fonction de répartition est comprise entre zéro et un.

#### Solution

**IV.4.** Le noyau $K$ est positif ou nul et majoré par $\lambda e^{-\lambda s}$. En particulier,
$$0\le\int_0^h K(s)\,ds\le 1-e^{-\lambda h}.$$
Ce majorant tend vers zéro avec $h$. Les facteurs $e^{\lambda h}$ et $e^{-\lambda h}$ tendent tous deux vers $1$. Le théorème d’encadrement donne, pour tout $z\ge0$,
$$\boxed{F_n(z)=\int_0^\infty\lambda e^{-\lambda s}G_{n-1}(z+s)\,ds.}$$

**Sens de la seconde relation.** Pour le service, si $S_n=s$, une présence d’au plus $z$ exige une attente d’au plus $z-s$. Il n’y a donc de contribution que pour $0\le s\le z$. Comme l’attente du client $n$ ne dépend pas de sa propre durée de service, l’addition $W_n=U_n+S_n$ donne, avec les définitions des indices,
$$G_n(z)=\int_0^z\mu e^{-\mu s}F_n(z-s)\,ds.$$
Dans la relation admise, l’extrait semble porter $F_{n-1}$ ; la relation utilisée ci-après est la même dans les deux lectures, puisque l’on passe à $F_n=F_{n-1}=F$.

### Q27
> [!INDICATION]
> Une fois l’indice $n$ supprimé, choisir une nouvelle variable qui soit directement l’argument de $G$.

#### Solution

**IV.5.a.** En régime permanent, la première relation de IV.4 devient
$$F(z)=\int_0^\infty \lambda e^{-\lambda s}G(z+s)\,ds.$$
Avec $t=z+s$, la borne inférieure devient $z$, et le poids est $e^{-\lambda(t-z)}$. On peut sortir de l’intégrale le facteur indépendant de $t$ :
$$F(z)=\lambda e^{\lambda z}\int_z^\infty e^{-\lambda t}G(t)\,dt.$$
L’intégrale sur toute la demi-droite converge car $G\le1$. En en retranchant la partie de $0$ à $z$, on trouve
$$\boxed{F(z)=\lambda e^{\lambda z}\left(\int_0^\infty e^{-\lambda t}G(t)\,dt-\int_0^z e^{-\lambda t}G(t)\,dt\right).}$$

> [!METHODE]
> Le régime permanent est ici une hypothèse sur les **lois**. On cherche des fonctions $F,G$ qui se reproduisent d’un client au suivant ; on n’affirme pas que deux clients successifs ont le même temps d’attente, ni qu’une file partie vide est déjà stationnaire.

### Q28
> [!INDICATION]
> Pour identifier le terme de la formule qui ne dépend pas de $z$, évaluer d’abord la relation en zéro.

#### Solution

**IV.5.b.** Avec $z=0$, l’intégrale sur le segment s’annule et on trouve
$$F(0)=\lambda\int_0^\infty e^{-\lambda t}G(t)\,dt.$$
Repartons de IV.5.a : multiplions les deux membres par $e^{-\lambda z}$, puis substituons $F(0)$ au terme constant. On obtient
$$\boxed{e^{-\lambda z}F(z)=F(0)-\lambda\int_0^z e^{-\lambda t}G(t)\,dt.}$$
Comme l’attente est positive ou nulle, $F(0)$ est la probabilité de ne pas attendre. On ne connaît pas encore sa valeur.

### Q29
> [!INDICATION]
> Calculer la dérivée de l’intégrale à borne variable. Pour borner sa primitive, majorer $G$ avant d’intégrer.

> [!INDICATION]
> Deux règles de la partie I s’enchaînent : l’une porte sur une dérivée, l’autre sur un produit par une exponentielle.

#### Solution

**IV.6.a.** Notons
$$H(z)=\int_0^z e^{-\lambda t}G(t)\,dt.$$
L’intégrande est continu sur $[0,+\infty[$. Le théorème fondamental de l’analyse donne $H'(z)=e^{-\lambda z}G(z)$, avec dérivée à droite à l’origine. Cette dérivée est continue et positive ou nulle. Ainsi $H$ est de classe $\mathcal C^1$ et croissante. Puisque $G(t)\le1$, on a de plus
$$0\le H(z)\le\int_0^\infty e^{-\lambda t}\,dt=\frac1\lambda.$$
Les hypothèses de I.3 sont vérifiées, avec $H(0)=0$. On a donc $pL(H)(p)=L(H')(p)$. Comme $H'=\varepsilon_\lambda G$, la translation de I.2.c donne
$$\boxed{pL(H)(p)=L(G)(p+\lambda)\qquad(p>0).}$$

### Q30
> [!INDICATION]
> Transformer en un paramètre strictement positif provisoire. Ne renommer le paramètre qu’après avoir pris en compte la translation.

#### Solution

**IV.6.b.** Transformons IV.5.b au point $s>0$. À gauche, la multiplication de $F$ par $\varepsilon_\lambda$ décale le paramètre en $s+\lambda$. À droite, la constante $F(0)$ a pour transformée $F(0)/s$. Il vient
$$L(F)(s+\lambda)=\frac{F(0)}s-\lambda L(H)(s).$$
D’après IV.6.a, $L(H)(s)=L(G)(s+\lambda)/s$. On pose maintenant $p=s+\lambda$, d’où
$$\boxed{L(F)(p)=\frac{F(0)}{p-\lambda}-\frac{\lambda}{p-\lambda}L(G)(p)\qquad(p>\lambda).}$$

> [!PIEGE]
> On ne vient pas de prouver cette relation pour tout $p>0$. Le paramètre initial $s=p-\lambda$ devait être strictement positif. C’est pour cette raison que la forme renforcée de l’injectivité sera utile.

### Q31
> [!INDICATION]
> Dans la relation donnant $G$, changer de variable avant de dériver : il vaut mieux déplacer la dépendance en $z$ sur une exponentielle et sur une borne, plutôt que dériver $F$.

#### Solution

**IV.7.** La seconde relation de IV.4, en régime permanent, s’écrit
$$G(z)=\int_0^z\mu e^{-\mu s}F(z-s)\,ds.$$
En posant $t=z-s$, on obtient
$$G(z)=\mu e^{-\mu z}\int_0^z e^{\mu t}F(t)\,dt.$$
Ainsi $G(0)=0$. La fonction sous l’intégrale est continue sur $[0,+\infty[$, de sorte que le membre de droite est de classe $\mathcal C^1$ sur cette demi-droite. En dérivant le produit, on obtient un terme venant du facteur exponentiel et un terme venant de la borne :
$$\boxed{G'(z)=-\mu G(z)+\mu F(z).}$$
Par ailleurs, $G$ est croissante et bornée entre $0$ et $1$ comme toute fonction de répartition. La règle de I.3 s’applique donc, et son terme au bord est nul car $G(0)=0$. L’équation transformée est
$$pL(G)(p)=-\mu L(G)(p)+\mu L(F)(p).$$
En regroupant les termes en $L(G)(p)$,
$$\boxed{L(G)(p)=\frac{\mu}{p+\mu}L(F)(p)\qquad(p>0).}$$

> [!PIEGE]
> On a montré $G(0)=0$, pas $F(0)=0$. Une personne servie immédiatement passe malgré tout une durée de service strictement positive dans la poste.

### Q32
> [!INDICATION]
> Éliminer $L(G)$ entre les deux équations. Dans le dénominateur obtenu, développer avant de chercher les éléments simples.

#### Solution

**IV.8.a.** Pour $p>\lambda$, IV.6.b donne $(p-\lambda)L(F)(p)=F(0)-\lambda L(G)(p)$. En substituant l’expression de $L(G)(p)$ de IV.7 puis en multipliant par $p+\mu$, il vient
$$\bigl((p-\lambda)(p+\mu)+\lambda\mu\bigr)L(F)(p)=(p+\mu)F(0).$$
Le terme constant $-\lambda\mu$ du produit est annulé par $+\lambda\mu$. Le coefficient qui reste se factorise en $p(p+\mu-\lambda)$, d’où
$$L(F)(p)=F(0)\frac{p+\mu}{p(p+\mu-\lambda)}.$$
Pour décomposer la fraction, posons $d=\mu-\lambda>0$. Dans $A/p+B/(p+d)$, le numérateur réduit au même dénominateur est $(A+B)p+Ad$. L’identification avec $p+\mu$ impose $A=\mu/d$ puis $B=-\lambda/d$. Finalement,
$$\boxed{L(F)(p)=\frac{F(0)}{\mu-\lambda}\left(\frac{\mu}{p}-\frac{\lambda}{p+\mu-\lambda}\right).}$$

### Q33
> [!INDICATION]
> Identifier séparément les fonctions dont les transformées sont les deux fractions simples. Vérifier ensuite les hypothèses du résultat d’unicité à employer.

#### Solution

**IV.8.b.** Sur $[0,+\infty[$, la fonction constante $1$ a pour transformée $1/p$, et l’exponentielle $z\mapsto e^{-(\mu-\lambda)z}$ a pour transformée $1/(p+\mu-\lambda)$. Par linéarité, la fonction
$$\Phi(z)=\frac{F(0)}{\mu-\lambda}\left(\mu-\lambda e^{-(\mu-\lambda)z}\right)$$
a donc la même transformée que $F$ pour $p>\lambda$. Il reste un argument d’unicité : $\Phi$ est continue bornée puisque $\mu-\lambda>0$, et $F$ est aussi continue bornée sur la demi-droite du sujet. On peut appliquer III.4.c avec $a=\lambda$. Ainsi
$$\boxed{F(z)=\frac{F(0)}{\mu-\lambda}\left(\mu-\lambda e^{-(\mu-\lambda)z}\right)\qquad(z\ge0).}$$

### Q34
> [!INDICATION]
> La dernière constante se détermine grâce à une condition qui vaut pour la fonction de répartition de toute variable réelle, à l’extrémité droite de son domaine.

#### Solution

**IV.8.c.** Pour un client en régime permanent, $U_n$ est réelle et les événements $\{U_n\le m\}$, avec $m$ entier positif, croissent vers l’événement certain. Par continuité croissante de la probabilité, $F(m)\to1$. La monotonie de $F$ donne la même limite pour $z$ réel tendant vers $+\infty$.

Dans l’expression de IV.8.b, l’exponentielle tend vers zéro. On obtient donc $1=F(0)\mu/(\mu-\lambda)$, ce qui détermine $F(0)=1-\lambda/\mu$. La fonction de répartition cherchée est nulle pour $z<0$ et vaut
$$\boxed{F(z)=1-\frac{\lambda}{\mu}e^{-(\mu-\lambda)z}\qquad(z\ge0).}$$

> [!METHODE]
> Contrôler une loi ainsi identifiée aux deux extrémités. À l’infini, toute la masse a été comptée. En zéro, le saut entre la valeur à gauche et $F(0)$ représente la probabilité d’accès immédiat au guichet. La continuité sur $[0,+\infty[$ n’exclut pas ce saut.

### Q35
> [!INDICATION]
> On connaît maintenant $F$ et $F(0)$. Utiliser soit l’équation sur les transformées, soit la relation intégrale de service ; dans les deux cas, il faut déterminer la fonction de répartition de la présence, non de l’attente.

#### Solution

**IV.9.a.** Avec la forme factorisée de $L(F)$ obtenue en IV.8.a, la multiplication par $\mu/(p+\mu)$ simplifie le numérateur. Pour $p>\lambda$, on trouve
$$\begin{aligned}
L(G)(p)
&=\frac{\mu F(0)}{p(p+\mu-\lambda)}\\
&=\frac{\mu-\lambda}{p(p+\mu-\lambda)}\\
&=\frac1p-\frac1{p+\mu-\lambda}.
\end{aligned}$$
Par III.4.c, $G(z)=1-e^{-(\mu-\lambda)z}$ pour $z\ge0$. À gauche de zéro, $G$ est nulle puisque le temps de présence est positif ou nul. C’est bien **la fonction de répartition de la loi exponentielle de paramètre $\mu-\lambda$**.

On peut contrôler l’identification sans nouvelle inversion. En remplaçant $F(t)$ dans l’expression intégrale de IV.7, il vient
$$G(z)=e^{-\mu z}\int_0^z\bigl(\mu e^{\mu t}-\lambda e^{\lambda t}\bigr)\,dt.$$
Les deux constantes provenant des primitives se compensent : on retrouve $e^{-\mu z}(e^{\mu z}-e^{\lambda z})$, comme prévu.

### Q36
> [!INDICATION]
> Traduire les deux changements en termes de **taux**. Examiner séparément la différence des taux et leur rapport.

#### Solution

**IV.9.b.** Deux fois plus d’arrivées par unité de temps correspondent à un taux $2\lambda$. Un service deux fois plus rapide a une durée moyenne divisée par deux, donc son taux devient $2\mu$. Le nouveau taux exponentiel du temps de présence est $2\mu-2\lambda$. La moyenne, inverse de ce taux, devient
$$\boxed{E(W_n)_{\mathrm{nouveau}}=\frac{1}{2(\mu-\lambda)}.}$$
Elle est **divisée par deux**.

Être servi tout de suite signifie $U_n=0$. La nouvelle probabilité s’obtient par la formule de IV.8.c, où seul intervient le rapport des taux :
$$P_{\mathrm{nouveau}}(U_n=0)=1-\frac{2\lambda}{2\mu}.$$
Elle est donc **inchangée**, égale à $1-\lambda/\mu$. Le changement d’échelle accélère la file sans changer la proportion de clients qui doivent attendre.

## Bilan

Trois raisonnements sont à retenir :

1. **Dériver une transformée.** Contrôler l’erreur du quotient de différences, puis vérifier l’intégrabilité du majorant. Une exponentielle de taux strictement positif permet d’absorber toute puissance fixée de $t$.
2. **Identifier une fonction par concentration.** La moyenne aléatoire $S_n/n$ est proche du point $x$ ; la continuité de $f$ transporte cette proximité et sa bornitude permet le passage à l’espérance. La densité explicite de la moyenne relie alors $f(x)$ aux dérivées de $L(f)$.
3. **Résoudre une équation sur des lois.** Partir de la chronologie, distinguer attente et service, transformer les relations intégrales, puis justifier le retour aux fonctions par injectivité. La normalisation à l’infini fixe la constante que les équations seules laissaient libre.

Le contrôle final tient dans deux quantités de nature différente : $1/(\mu-\lambda)$ est une **durée moyenne de présence**, tandis que $1-\lambda/\mu$ est une **probabilité d’attente nulle**.
