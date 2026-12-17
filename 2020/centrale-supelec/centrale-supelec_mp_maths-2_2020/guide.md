# Centrale-Supélec MP — Maths 2 2020 · Corrigé guidé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | GPT-6.2 Astra | max · vitesse non renseignée | non renseignée | — |

## Présentation du sujet

**Peut-on retrouver $f(x)$ en prenant le produit scalaire de $f$ avec une fonction qui ne dépend que de $x$ ?** L’épreuve montre pourquoi la réponse dépend du produit scalaire choisi. Une petite norme intégrale de $f$ n’empêche pas une grande valeur en un point ; une petite norme intégrale de $f'$ contrôle au contraire les variations de $f$ depuis un point où sa valeur est fixée.

- **I, Q1 à Q5.** Un maximum sur une sphère permet de reconnaître un vecteur propre. On travaille dans un plan pour ne supposer ni dimension finie ni continuité de l’endomorphisme.
- **II, Q6 à Q22.** Une intégrale à noyau conduit à une équation différentielle avec deux conditions au bord. Ses solutions expliquent l’apparition des sinus, puis une question de convergence permet de revenir à l’opérateur.
- **III, Q23 à Q34.** On cherche des fonctions représentantes : leurs dérivées ou leurs coefficients sont dictés par la formule d’évaluation. Le contre-exemple Q28 permet de cerner le rôle de la norme.
- **IV, Q35 à Q38.** On raisonne directement sur les sections $k_x$ d’un noyau, puis on en fabrique à l’aide d’un opérateur intégral.

**Organisation possible des 4 heures** : 20 min pour I, 85 min pour II, 75 min pour III, 40 min pour IV et 20 min de relecture. La calculatrice est autorisée, mais la difficulté tient surtout aux justifications. Q6, Q11, Q24, Q28 et Q29 sont des points d’entrée courts. Si le développement en série de la fin de II pose problème, la partie III.A peut être abordée avec les seules propriétés de $T$ obtenues en Q11–Q14.

## Partie I — Préliminaires

La symétrie de $u$ permet de le déplacer d’une entrée du produit scalaire à l’autre. Pour exploiter un maximum sur la sphère de $F$, on cherchera des variations qui restent **dans** cette sphère.

### Q1
> [!INDICATION]
> Partir d’un vecteur de $F^\perp$. Avec quels vecteurs faut-il tester son image pour établir la stabilité demandée ?

#### Solution

Soit $z\in F^\perp$. Il faut tester $u(z)$ contre un vecteur $v$ quelconque de $F$. Par symétrie,
$$
\langle u(z),v\rangle=\langle z,u(v)\rangle.
$$
Le second membre est nul : en effet, $u(v)\in F$ par stabilité et $z$ est orthogonal à tout $F$. Cela prouve que $u(z)\in F^\perp$, donc que **$F^\perp$ est stable**.

### Q2
> [!INDICATION]
> Développer la fonction scalaire $\varphi$ dans le plan engendré par $x_0$ et $y$, avant de chercher à la dériver.

#### Solution

En utilisant la linéarité de $u$ puis la bilinéarité du produit scalaire, on obtient deux termes carrés et deux termes croisés. Ces derniers ont le même coefficient puisque $\langle u(y),x_0\rangle=\langle u(x_0),y\rangle$. Ainsi
$$
\varphi(t)=\langle u(x_0),x_0\rangle\cos^2t
+2\langle u(x_0),y\rangle\sin t\cos t
+\langle u(y),y\rangle\sin^2t.
$$
Les trois coefficients sont des réels constants. Cette expression trigonométrique est $\mathcal C^\infty$, donc **$\mathcal C^1$ sur $\mathbb R$**.

> [!PIEGE]
> Rien ne permet d’affirmer a priori que $u$ est continu sur $E$. Le développement précédent ne fait appel qu’à sa linéarité.

### Q3
> [!INDICATION]
> Situer $\gamma(t)$ par rapport à l’ensemble sur lequel porte le supremum. À quel paramètre correspond le maximiseur donné ?

#### Solution

Les deux vecteurs $x_0$ et $y$ sont unitaires et orthogonaux. Par Pythagore,
$$
\|\gamma(t)\|^2=\cos^2 t+\sin^2 t=1.
$$
Comme $F$ est un sous-espace, $\gamma(t)$ est donc un vecteur unitaire de $F$ pour tout $t$. Sa valeur en $0$ est précisément $x_0$. Il en résulte que $\varphi(t)\le\varphi(0)$ pour tout $t$. Un maximum intérieur d’une fonction dérivable d’une variable réelle annule sa dérivée : **$\varphi'(0)=0$**.

### Q4
> [!INDICATION]
> Dans le développement de Q2, repérer quel terme contribue à la dérivée en zéro.

#### Solution

Les dérivées de $\cos^2t$ et de $\sin^2t$ sont nulles en $0$. Celle de $\sin t\cos t$ vaut $1$ en $0$. L’égalité de Q3 devient donc $2\langle u(x_0),y\rangle=0$. On a bien **$u(x_0)\perp y$**.

### Q5
> [!INDICATION]
> Enlever à $u(x_0)$ sa projection sur la droite $\mathbb R x_0$. Dans quel sous-espace se trouve le reste ?

> [!INDICATION]
> Si ce reste est non nul, le normaliser pour choisir judicieusement le vecteur $y$ de Q4.

#### Solution

Notons $\lambda=\langle u(x_0),x_0\rangle$ et $z=u(x_0)-\lambda x_0$. La projection a été choisie de sorte que $\langle z,x_0\rangle=0$. De plus, **$z\in F$** : c’est ici que la stabilité de $F$ par $u$ intervient.

Supposons $z\ne0$. Le vecteur $y=z/\|z\|$ vérifie les hypothèses de Q4. Il s’ensuit que $\langle u(x_0),z\rangle=0$. Mais en remplaçant $u(x_0)$ par $\lambda x_0+z$, ce produit devient $\|z\|^2$. Cette contradiction montre que $z=0$. Ainsi
$$
\boxed{u(x_0)=\langle u(x_0),x_0\rangle x_0.}
$$
Comme $x_0$ est non nul, il s’agit d’un vecteur propre. L’argument couvre aussi le cas où $F$ est une droite : le reste $z$ y est nécessairement nul.

## Partie II — Étude d’un opérateur

La norme est désormais la norme quadratique des fonctions continues sur $[0,1]$, notée $\|\cdot\|$. On notera $\|\cdot\|_\infty$ la norme uniforme. Les deux ne jouent pas le même rôle : la seconde aidera à prouver la convergence de la série, la première est celle dans laquelle $T$ doit être continu.

### Q6
> [!INDICATION]
> Pour la variable $t$, identifier les deux intervalles où la formule est affine. Trois ordonnées suffisent pour tracer la courbe.

#### Solution

À $s$ fixé dans $]0,1[$, on part du point $A=(0,0)$. Tant que $t<s$, l’ordonnée vaut $t(1-s)$ : on monte avec la pente $1-s$ jusqu’à l’abscisse $s$. Les deux expressions y donnent la même ordonnée $s(1-s)$. À partir du sommet $B=(s,s(1-s))$, on descend avec la pente $-s$ jusqu’à $C=(1,0)$.

```text
k_s(t)
  ^
  |      B
  |    /   \
  |  /       \
  A------------C----> t
```

Le tracé, sans échelle ci-dessus, consiste exactement en les deux segments $[A,B]$ et $[B,C]$. L’abscisse du sommet est $s$, pas nécessairement le milieu du segment unité.

### Q7
> [!INDICATION]
> Comparer les deux expressions après développement. Quelle opération sur $s$ et $t$ permet de les écrire sans distinguer les cas ?

#### Solution

Pour $t<s$, l’expression est $t-st$ ; pour $t\ge s$, c’est $s-st$. La formule commune est donc
$$
K(s,t)=\min(s,t)-st.
$$
Le minimum dépend continûment des deux variables, comme le montre l’identité $\min(s,t)=(s+t-|s-t|)/2$. Ainsi **$K$ est continue sur tout le carré**, y compris sur sa diagonale. On lit aussi sur cette formule que $K(s,t)=K(t,s)$.

### Q8
> [!INDICATION]
> Distinguer deux continuités : celle de la fonction $Tf$ en sa variable, et celle de l’application $f\mapsto Tf$ pour la norme du sujet.

> [!INDICATION]
> Pour la seconde, interpréter $(Tf)(s)$ comme un produit scalaire et chercher une borne de $\|k_s\|$ indépendante de $s$.

#### Solution

Pour $f\in E$, la fonction $(s,t)\mapsto K(s,t)f(t)$ est continue sur $[0,1]^2$ compact, donc uniformément continue. Lorsque $r\to s$, l’intégrande à l’abscisse $r$ converge donc vers celui à l’abscisse $s$ uniformément en $t$. L’intégration préserve cette limite : $Tf$ est continue. L’intégrale étant linéaire en $f$, $T$ est un endomorphisme de $E$.

Reste à contrôler sa norme. D’après le tracé, la hauteur maximale de $k_s$ est $s(1-s)$, au plus $1/4$ ; la même borne est valable pour les deux sections nulles aux extrémités. L’intervalle ayant longueur $1$, on a $\|k_s\|\le1/4$. Cauchy-Schwarz appliquée à $(Tf)(s)=\langle k_s,f\rangle$ donne
$$
|(Tf)(s)|\le \tfrac14\|f\|.
$$
Cette borne uniforme entraîne $\|Tf\|\le\|Tf\|_\infty\le\frac14\|f\|$. **$T$ est donc continu pour la norme prescrite.** Il n’est pas nécessaire de déterminer sa meilleure constante de continuité.

### Q9
> [!INDICATION]
> Couper l’intégrale au changement d’expression du noyau ; dans chaque intégrale, distinguer le paramètre $s$ de la variable $t$.

#### Solution

Pour le monôme $p_k$, on obtient
$$
(Tp_k)(s)=(1-s)\int_0^s t^{k+1}\,dt+s\int_s^1(t^k-t^{k+1})\,dt.
$$
La première intégrale vaut $s^{k+2}/(k+2)$. Dans la seconde, une primitive est $t^{k+1}/(k+1)-t^{k+2}/(k+2)$. En regroupant après évaluation aux bornes,
$$
\begin{aligned}
(Tp_k)(s)
&=\frac{s^{k+2}}{k+2}-\frac{s^{k+2}}{k+1}
  +\frac{s}{k+1}-\frac{s}{k+2}\\
&=\frac{s-s^{k+2}}{(k+1)(k+2)}.
\end{aligned}
$$
L’image de chaque monôme est polynomiale. Un polynôme étant une combinaison linéaire **finie** de monômes, **$T(F)\subset F$**.

> [!METHODE]
> Pour contrôler le calcul, prendre $k=0$. L’intégrale de $k_s$ doit être l’aire du triangle de Q6, soit $s(1-s)/2$, ce que redonne la formule.

### Q10
> [!INDICATION]
> Effectuer les deux dérivations sur un monôme avant de revenir à un polynôme quelconque.

#### Solution

Dans l’expression de Q9, le terme de degré un disparaît après deux dérivations. Le facteur obtenu en dérivant $s^{k+2}$ deux fois est $(k+2)(k+1)$ : il compense le dénominateur. D’où $(Tp_k)''=-p_k$. Par linéarité,
$$
\boxed{(Tp)''=-p\quad(p\in F).}
$$

### Q11
> [!INDICATION]
> Fixer le premier argument de $K$ à une extrémité avant d’intégrer.

#### Solution

D’après Q7, $K(0,t)=0$ et $K(1,t)=t-t=0$ pour tout $t\in[0,1]$. L’intégrande est donc nul dans les deux cas :
$$
\boxed{(Tf)(0)=(Tf)(1)=0.}
$$
Ces conditions concernent $Tf$, même lorsque $f$ ne s’annule à aucune extrémité.

### Q12
> [!INDICATION]
> Reprendre le découpage de Q9, cette fois avec $f$ continue. Les intégrales à borne mobile peuvent être dérivées à l’aide du théorème fondamental de l’analyse.

> [!INDICATION]
> Garder les deux intégrales sous forme abrégée pour voir les termes de bord qui apparaissent à la première dérivation.

#### Solution

Écrivons
$$
\begin{aligned}
A(s)&=\int_0^s t f(t)\,dt,\\
B(s)&=\int_s^1(1-t)f(t)\,dt.
\end{aligned}
$$
Les intégrandes sont continus ; $A$ et $B$ sont $\mathcal C^1$ avec $A'(s)=s f(s)$ et $B'(s)=-(1-s)f(s)$. Le signe négatif vient de la borne inférieure dans $B$. Par la définition de $T$,
$$
(Tf)(s)=(1-s)A(s)+sB(s).
$$
Dans la dérivée, $(1-s)A'(s)$ et $sB'(s)$ se compensent. Il reste $(Tf)'(s)=B(s)-A(s)$, expression de classe $\mathcal C^1$. Dérivons une dernière fois :
$$
\begin{aligned}
(Tf)''(s)
&=-(1-s)f(s)-s f(s)\\
&=-f(s).
\end{aligned}
$$
Ainsi **$Tf$ est $\mathcal C^2$ sur le segment** ; aux extrémités, les dérivées se lisent d’un seul côté.

> [!PIEGE]
> Le noyau présente un changement de pente sur la diagonale. Le dériver deux fois comme si une seule formule lisse valait sur tout le carré ferait perdre la contribution responsable du terme $-f(s)$.

### Q13
> [!INDICATION]
> Si une fonction a une image nulle, que dit Q12 de cette fonction ?

#### Solution

Si $Tf$ est la fonction nulle, sa dérivée seconde est nulle. Puisque $(Tf)''=-f$, cela impose $f=0$. Le noyau de l’endomorphisme est réduit à $\{0\}$ : **$T$ est injectif**.

### Q14
> [!INDICATION]
> Q11 et Q12 donnent une inclusion. Pour l’autre, partir d’une fonction $h$ ayant les propriétés attendues et identifier son seul antécédent possible.

> [!INDICATION]
> Comparer $h$ et l’image du candidat : quelle information supplémentaire, en plus de la dérivée seconde, détermine leur différence ?

#### Solution

Toute fonction $Tf$ est $\mathcal C^2$ et s’annule en $0$ et en $1$. Inversement, soit $h$ une telle fonction. Si $h=Tf$, alors nécessairement $f=-h''$. Essayons donc cet antécédent, qui appartient bien à $E$ par continuité de $h''$.

Les deux fonctions $T(-h'')$ et $h$ ont même dérivée seconde et mêmes valeurs aux deux extrémités. Leur différence est affine et s’annule en deux points distincts : elle est identiquement nulle. On a démontré
$$
\boxed{\operatorname{Im}T=\{h\in\mathcal C^2([0,1],\mathbb R):h(0)=h(1)=0\}.}
$$

> [!METHODE]
> Pour la suite, on peut reconnaître $Tf$ sans recalculer son intégrale : c’est l’unique fonction $v$ nulle aux deux extrémités qui satisfait $-v''=f$.

### Q15
> [!INDICATION]
> Avant de dériver l’équation propre, vérifier que le vecteur propre a la régularité nécessaire.

#### Solution

Un vecteur propre $f$ est a priori seulement continu. Mais $Tf=\lambda f$ et $\lambda\ne0$ donnent $f=\lambda^{-1}Tf$. Q11 et Q12 assurent donc que $f$ est $\mathcal C^2$ et que $f(0)=f(1)=0$. On peut maintenant dériver deux fois l’équation propre pour obtenir
$$
\boxed{\lambda f''=-f.}
$$

### Q16
> [!INDICATION]
> Pour déterminer le signe de $\lambda$ sans multiplier les cas d’équations différentielles, multiplier l’équation par $f$ et intégrer par parties.

> [!INDICATION]
> Imposer les deux conditions au bord aux solutions de l’équation. Vérifier ensuite que chaque candidat redonne bien une équation propre pour l’opérateur intégral.

#### Solution

$0$ n’est pas valeur propre grâce à Q13. Si $f$ est un vecteur propre associé à $\lambda$, alors l’équation de Q15, intégrée contre $f$, donne
$$
\int_0^1 f(t)^2\,dt=\lambda\int_0^1 f'(t)^2\,dt,
$$
car le terme de bord $[f'f]_0^1$ est nul. Le membre de gauche est strictement positif. Puisque l’intégrale du membre de droite est positive ou nulle, cela impose $\lambda>0$.

Posons $\omega=\lambda^{-1/2}$. La solution générale de $f''+\omega^2f=0$ est $f(x)=b\sin(\omega x)+c\cos(\omega x)$. La condition en $0$ impose $c=0$, puis $b\ne0$ car un vecteur propre est non nul. La condition en $1$ se réduit à $\sin\omega=0$. Comme $\omega>0$, il existe un entier $k\ge1$ tel que $\omega=k\pi$.

Il reste la **réciproque**. Pour $h_k(x)=\sin(k\pi x)$, la fonction $\lambda_k h_k$, avec $\lambda_k=(k\pi)^{-2}$, s’annule aux extrémités et sa dérivée seconde est $-h_k$. L’unicité établie en Q14 donne $Th_k=\lambda_k h_k$. Finalement,
$$
\boxed{\lambda_k=(k\pi)^{-2}\quad(k\ge1).}
$$
Le calcul de l’équation différentielle montre que chaque espace propre est exactement la droite $\mathbb R h_k$, **de dimension $1$**.

### Q17
> [!INDICATION]
> Introduire les deux fonctions régularisées $Tf$ et $Tg$. Sur lesquelles peut-on intégrer par parties, et quels termes de bord disparaissent ?

#### Solution

Notons $v=Tf$ et $w=Tg$. À l’aide de $g=-w''$, on écrit
$$
\begin{aligned}
\langle Tf,g\rangle
&=-\int_0^1 v(t)w''(t)\,dt\\
&=\int_0^1 v'(t)w'(t)\,dt.
\end{aligned}
$$
Le terme de bord est nul car $v(0)=v(1)=0$. La dernière expression est symétrique en $v$ et $w$. En échangeant leurs rôles, elle vaut donc également $\langle Tg,f\rangle$. Par symétrie du produit scalaire,
$$
\boxed{\langle Tf,g\rangle=\langle f,Tg\rangle.}
$$
En particulier, pour $g=f$, le calcul donne $\langle Tf,f\rangle=\int_0^1 ((Tf)')^2$ sans jamais dériver $f$.

### Q18
> [!INDICATION]
> Chercher à appliquer Q5 au sous-espace où l’énoncé admet l’existence d’un maximum. Il faut d’abord en vérifier la stabilité.

> [!INDICATION]
> La liste de Q16 laisse-t-elle une place pour un vecteur propre non nul dans ce sous-espace ?

#### Solution

Chaque $g_k$ est vecteur propre, donc l’espace $G$ de leurs combinaisons linéaires finies est stable par $T$. Par symétrie de $T$ et Q1, $H=G^\perp$ est stable lui aussi.

Supposons $H\ne\{0\}$. L’hypothèse admise fournit un vecteur unitaire $f\in H$ qui maximise $\langle Th,h\rangle$ sur la sphère unité de $H$. Toutes les hypothèses de la partie I sont alors réunies avec $F=H$. D’après Q5, $f$ serait vecteur propre de $T$. Mais Q16 situe tout vecteur propre sur l’une des droites engendrées par les $g_k$. On aurait à la fois $f\in G$ et $f\perp G$, donc $\|f\|^2=0$, ce qui contredit la normalisation. Ainsi **$H=\{0\}$.**

> [!PIEGE]
> L’existence du maximiseur est admise ; la sphère unité n’est pas en général compacte en dimension infinie. La totalité des sinus, utilisée plus loin, est une autre donnée admise : il n’est pas nécessaire de la déduire de Q18 dans l’espace préhilbertien considéré.

### Q19
> [!INDICATION]
> Pour deux indices distincts, utiliser soit une identité trigonométrique, soit le lien entre symétrie et espaces propres. Traiter séparément la norme.

#### Solution

Soient $j\ne k$. En calculant $\langle Tg_j,g_k\rangle$ à l’aide de Q17 puis des équations propres, on obtient
$$
(\lambda_j-\lambda_k)\langle g_j,g_k\rangle=0.
$$
Les valeurs propres étant distinctes, $\langle g_j,g_k\rangle=0$. Pour la normalisation, la formule $2\sin^2 u=1-\cos(2u)$ donne
$$
\begin{aligned}
\|g_k\|^2
&=\int_0^1 (1-\cos(2k\pi x))\,dx\\
&=1.
\end{aligned}
$$
La famille est donc **orthonormale**.

### Q20
> [!INDICATION]
> Pour obtenir la continuité d’une somme de fonctions continues, chercher une convergence uniforme. Peut-on majorer les coefficients de $f$ indépendamment de l’indice ?

#### Solution

La normalisation de Q19 et Cauchy-Schwarz donnent $|\langle f,g_k\rangle|\le\|f\|$. D’autre part, $\|g_k\|_\infty=\sqrt2$. Le terme général de la série satisfait donc
$$
\left\|\frac{\langle f,g_k\rangle}{k^2\pi^2}g_k\right\|_\infty
\le \frac{\sqrt2\|f\|}{\pi^2 k^2}.
$$
Le membre de droite est le terme général d’une série convergente. On a convergence normale, donc uniforme, sur tout le segment. Chaque terme étant continu, **la somme $\Phi$ est continue**. Le facteur $1/k^2$ est essentiel à cette majoration sommable.

### Q21
> [!INDICATION]
> Appliquer $T$ à la somme finie définissant $f_N$. Reconnaître la suite de fonctions dont Q20 donne déjà la convergence.

#### Solution

Le passage de $T$ sous une somme finie relève de la seule linéarité. En utilisant $Tg_k=\lambda_k g_k$, on obtient
$$
Tf_N=\sum_{k=1}^N\frac{\langle f,g_k\rangle}{k^2\pi^2}g_k.
$$
C’est la somme partielle d’ordre $N$ de la série définissant $\Phi$. Pour tout $h\in E$, l’intégration de $|h(t)|^2\le\|h\|_\infty^2$ sur le segment unité donne $\|h\|\le\|h\|_\infty$. On peut donc majorer jusqu’au reste numérique de Q20 :
$$
\|Tf_N-\Phi\|\le \frac{\sqrt2\|f\|}{\pi^2}\sum_{k>N}\frac1{k^2}.
$$
Le reste tend vers zéro ; **la convergence demandée est établie**.

### Q22
> [!INDICATION]
> Identifier $f_N$ comme un projeté orthogonal. Quelle convergence vient de la totalité, et quel opérateur continu peut-on lui appliquer ?

#### Solution

Soit $G_N=\operatorname{Vect}(g_1,\ldots,g_N)$. Par orthonormalité, la formule de $f_N$ est celle du projeté orthogonal de $f$ sur $G_N$. Ainsi $\|f-f_N\|\le\|f-v\|$ pour chaque $v\in G_N$.

Fixons $\varepsilon>0$. Par totalité de la famille, il existe une combinaison linéaire finie $v$ telle que $\|f-v\|<\varepsilon$. Pour $N$ assez grand, $v\in G_N$ et donc $\|f-f_N\|<\varepsilon$. La continuité de $T$, prouvée en Q8, implique $Tf_N\to Tf$ en norme. Or Q21 donne $Tf_N\to\Phi$ dans la même norme. Par unicité,
$$
\boxed{(Tf)(x)=\sum_{k=1}^{\infty}\frac{\langle f,g_k\rangle}{k^2\pi^2}\,g_k(x)\quad(0\le x\le1).}
$$
Il s’agit d’une égalité en chaque point : une fonction continue de norme quadratique nulle est identiquement nulle.

> [!PIEGE]
> Ne pas affirmer que $f_N\to f$ uniformément. Toutes les $f_N$ s’annulent aux extrémités, contrairement à une fonction $f$ quelconque. La convergence uniforme démontrée est celle des **images** $Tf_N$.

## Partie III — Exemples d’espaces à noyau reproduisant

Pour vérifier la définition, il faut trouver, à $x$ fixé, une fonction de l’espace qui représente $f\mapsto f(x)$ pour **toute** $f$. La continuité de l’évaluation découle alors de Cauchy-Schwarz. La recherche de la représentante dépend du produit scalaire.

### III.A – Un exemple

### Q23
> [!INDICATION]
> Examiner ce qu’implique une intégrale de $(f')^2$ nulle sur chaque morceau. Pourquoi les constantes ainsi obtenues sont-elles les mêmes ?

#### Solution

Prenons une subdivision commune adaptée aux fonctions intervenant dans le produit. Sur chaque intervalle ouvert, les dérivées sont continues et admettent des limites finies aux extrémités. Le produit des dérivées est donc intégrable ; ses valeurs en un nombre fini de points sont sans effet. La bilinéarité vient de la dérivation et de l’intégration, la symétrie du produit réel, et la positivité de $(f')^2\ge0$.

Si $(f\mid f)=0$, l’intégrale de $(f')^2$ est nulle sur chaque morceau. Par continuité dans l’intervalle ouvert, $f'$ y est identiquement nulle. Ainsi $f$ est constante sur chaque morceau. La continuité de $f$ aux raccords rend égales deux constantes successives ; enfin $f(0)=0$ fixe la constante commune. On a bien **un produit scalaire**.

> [!METHODE]
> Une intégrale de produits de dérivées ne distingue pas deux fonctions qui diffèrent d’une constante. Ici, une seule valeur au bord suffit à éliminer cette ambiguïté ; l’autre condition au bord interviendra dans la forme du noyau.

### Q24
> [!INDICATION]
> Écrire la valeur de $f$ comme un accroissement depuis $0$, puis appliquer une inégalité intégrale sur $[0,x]$, et non sur tout $[0,1]$.

#### Solution

La condition $f(0)=0$ et le théorème fondamental de l’analyse donnent $f(x)=\int_0^x 1\cdot f'(t)\,dt$. Cauchy-Schwarz conduit à
$$
\begin{aligned}
|f(x)|^2
&\le\left(\int_0^x 1^2\,dt\right)\left(\int_0^x (f'(t))^2\,dt\right)\\
&=x\int_0^x (f'(t))^2\,dt.
\end{aligned}
$$
En prenant la racine carrée, on obtient **$|f(x)|\le\sqrt{x\int_0^x (f')^2}$**, y compris pour $x=0$. Pour une fonction continue et $\mathcal C^1$ par morceaux, la formule des accroissements utilisée ici reste valable en sommant les intégrales sur les morceaux.

### Q25
> [!INDICATION]
> Pour faire apparaître $T$, il faut transférer la dérivée de $k_s$ vers $f'$. Où convient-il de couper l’intégration ?

> [!INDICATION]
> Une fois la relation entre $U$ et $T$ établie, penser à la caractérisation d’un élément de l’image de $T$ par sa dérivée seconde et ses valeurs au bord.

#### Solution

Pour $0<s<1$, intégrons par parties sur chacun des deux intervalles de régularité de $k_s$. Comme $f$ est $\mathcal C^2$, cela donne
$$
U(f)(s)=[k_s f']_0^s+[k_s f']_s^1-\int_0^1 k_s(t)f''(t)\,dt.
$$
Les deux valeurs en $s$ s’éliminent : ce sont celles de $k_s f'$, qui est continue, et non celles de $k_s'f'$. Les valeurs en $0$ et en $1$ sont nulles. Il reste $U(f)(s)=-T(f'')(s)$. Cela vaut encore pour $s=0$ et $s=1$ car les sections correspondantes sont nulles.

Par Q12, la dérivée seconde de $-T(f'')$ est $f''$. Par Q11, cette fonction s’annule en $0$ et $1$, comme $f$. Leur différence est donc une fonction affine nulle aux deux extrémités. D’où
$$
\boxed{U(f)=-T(f'')=f.}
$$

### Q26
> [!INDICATION]
> Pour une fonction qui n’est plus $\mathcal C^2$, revenir à la définition de $U$. Quelle est la particularité de $k_s'$ de chaque côté de $s$ ?

#### Solution

À gauche de $s$, la pente de $k_s$ vaut $1-s$. À droite, elle vaut $-s$. Dans les deux intégrales qui en résultent, on peut ajouter à la subdivision tous les points de raccord de $f$. Les accroissements de $f$ se somment par continuité :
$$
\begin{aligned}
U(f)(s)
&=(1-s)\int_0^s f'(t)\,dt-s\int_s^1 f'(t)\,dt\\
&=(1-s)(f(s)-f(0))-s(f(1)-f(s)).
\end{aligned}
$$
Les deux conditions $f(0)=f(1)=0$ transforment l’expression en $(1-s)f(s)+s f(s)$, soit $f(s)$. Aux extrémités, l’identité reste vraie. Ainsi **$U$ est l’identité de $E_1$**, sans qu’on ait besoin d’approcher $f$ par des fonctions $\mathcal C^2$.

### Q27
> [!INDICATION]
> Relire les trois conditions de la définition : appartenance des sections à l’espace, formule de reproduction et contrôle de l’évaluation.

#### Solution

$E_1$ est un espace vectoriel de fonctions sur $[0,1]$, muni du produit scalaire de Q23. Chaque section $k_s$ est continue, affine par morceaux et nulle aux deux extrémités, donc elle appartient à $E_1$. La définition de $U$ et Q26 se lisent
$$
(k_s\mid f)=f(s)\qquad(f\in E_1).
$$
Avec $f=k_s$, cela donne $N(k_s)^2=k_s(s)=s(1-s)$. Par Cauchy-Schwarz, pour tout $f\in E_1$,
$$
|f(s)|\le\sqrt{s(1-s)}\,N(f).
$$
Cela établit la continuité de chaque évaluation, y compris les évaluations nulles en $0$ et $1$. **Le noyau reproduisant est $K(s,t)=\min(s,t)-st$.**

> [!METHODE]
> Pour $0<s<1$, la borne obtenue est la meilleure possible : avec $f=k_s/N(k_s)$, on a égalité. Connaître la représentante donne donc plus que la seule continuité de l’évaluation.

### III.B – Un contre-exemple

### Q28
> [!INDICATION]
> Pour contredire la continuité d’une évaluation, chercher des fonctions de petite norme quadratique qui gardent une valeur fixe à une extrémité.

> [!INDICATION]
> Examiner les monômes déjà utilisés en Q9 lorsque leur degré augmente.

#### Solution

Prenons $f_n(t)=t^n$. Leur valeur en $1$ est toujours $1$, alors que
$$
\|f_n\|^2=\int_0^1 t^{2n}\,dt=\frac1{2n+1}.
$$
Cette suite tend vers $0$ dans l’espace normé $E$, mais son image par $V_1$ ne tend pas vers $V_1(0)=0$. L’évaluation $V_1$ n’est donc pas continue. Une seule évaluation discontinue suffit pour conclure que **$E$ n’est pas à noyau reproduisant**.

> [!PIEGE]
> Chaque $f_n$ est continue en tant que fonction de $t$. C’est la continuité de l’application **qui prend une fonction comme argument** et renvoie sa valeur en $1$ qui est en défaut.

### III.C – Fonctions développables en série entière

### Q29
> [!INDICATION]
> À $t$ fixé avec $|t|<1$, comparer les sommes partielles de valeurs absolues à l’aide de Cauchy-Schwarz et d’une série géométrique.

#### Solution

Pour tout entier $N\ge0$, Cauchy-Schwarz dans $\mathbb R^{N+1}$ donne
$$
\sum_{n=0}^N|a_n t^n|
\le\left(\sum_{n=0}^N a_n^2\right)^{1/2}
   \left(\sum_{n=0}^N |t|^{2n}\right)^{1/2}.
$$
Pour $|t|<1$, le membre de droite est borné, indépendamment de $N$, par $(\sum_{n\ge0}a_n^2)^{1/2}/\sqrt{1-t^2}$. Il y a convergence absolue en tout point de $]-1,1[$. Ainsi **le rayon de convergence vaut au moins $1$**. On n’en déduit pas la convergence au bord : par exemple, $a_n=1/(n+1)$ est de carré sommable, mais la série diverge pour $t=1$.

### Q30
> [!INDICATION]
> Avant de vérifier les axiomes d’un produit scalaire, se demander si le nombre proposé dépend seulement des deux fonctions, et non d’un choix d’écriture.

#### Solution

Les coefficients sont déterminés par la fonction : pour une série entière de somme $f$ sur $]-1,1[$, on a $a_n=f^{(n)}(0)/n!$. On peut donc identifier chaque fonction de $E_2$ à sa suite de coefficients. Réciproquement, Q29 assure qu’à toute suite réelle de carré sommable correspond bien une fonction de $E_2$.

Ces suites sont stables par somme, grâce à $(a_n+b_n)^2\le2a_n^2+2b_n^2$, et par multiplication par un scalaire. Les mêmes opérations sur les fonctions se font coefficient par coefficient. Il s’agit donc d’un espace vectoriel réel. Par Cauchy-Schwarz sur les sommes partielles,
$$
\sum_{n\ge0}|a_n b_n|
\le\left(\sum_{n\ge0}a_n^2\right)^{1/2}
   \left(\sum_{n\ge0}b_n^2\right)^{1/2}.
$$
Le produit proposé existe ; il est symétrique et bilinéaire. Enfin $\langle f,f\rangle=\sum_{n\ge0}a_n^2$ est positif ou nul, et sa nullité annule tous les coefficients, donc $f$. **$E_2$ est préhilbertien réel.**

### Q31
> [!INDICATION]
> Pour trouver la fonction inconnue, tester l’identité sur les fonctions qui n’ont qu’un seul coefficient non nul.

> [!INDICATION]
> Une fois les coefficients imposés, vérifier leur carré-sommabilité avant de sommer la série obtenue.

#### Solution

Écrivons $g_x(t)=\sum_{n\ge0}c_n t^n$ et prenons comme fonction test $f:t\mapsto t^m$. Alors $\langle g_x,f\rangle=c_m$, tandis que $f(x)=x^m$. Nécessairement, $c_m=x^m$ pour chaque $m\ge0$.

Comme $|x|<1$, la série $\sum_{m\ge0}x^{2m}$ converge : ces coefficients définissent bien une fonction de $E_2$. Puisque $|xt|<1$ sur le domaine considéré, la série géométrique donne
$$
\boxed{g_x(t)=\frac1{1-xt}.}
$$
Pour une fonction quelconque de coefficients $a_n$, son produit scalaire avec $g_x$ est bien $\sum_{n\ge0}a_n x^n=f(x)$. Cela prouve l’existence, et le test sur les monômes a déjà prouvé l’unicité.

### Q32
> [!INDICATION]
> Utiliser la norme de la représentante de Q31 pour contrôler l’évaluation. Distinguer le point d’évaluation de la variable de la représentante.

#### Solution

À $x$ fixé, la norme au carré de $g_x$ est la somme géométrique de raison $x^2$, soit $1/(1-x^2)$. Par Q31 et Cauchy-Schwarz,
$$
|f(x)|\le\frac{\|f\|}{\sqrt{1-x^2}}.
$$
Pour chaque $x\in]-1,1[$, c’est une borne finie : $V_x$ est continue. Avec Q30 et la représentation de Q31, toutes les conditions sont vérifiées. En évaluant la représentante en $t$, on obtient **le noyau**
$$
\boxed{K_2(x,t)=\frac1{1-xt}.}
$$
Il n’est pas demandé que la borne des évaluations reste uniforme lorsque $x$ s’approche de $1$ ou de $-1$.

### III.D – Autre exemple parmi les fonctions de classe $\mathcal C^1$ par morceaux

### Q33
> [!INDICATION]
> Fixer $x$, puis examiner la pente de la section proposée en tant que fonction de la seconde variable. De quel point du segment connaît-on la valeur de $f$ ?

#### Solution

Posons $h_x(t)=\min(x,t)$. Cette fonction vaut $t$ sur $[0,x]$ et $x$ sur $[x,a]$ ; elle est continue, affine par morceaux et vérifie $h_x(0)=0$. C’est une section admissible dans $E_3$.

Dans le produit scalaire, seule la pente intervient. Celle-ci vaut $1$ sur $]0,x[$ et $0$ sur $]x,a[$. Pour $f\in E_3$, en sommant au besoin sur ses morceaux de régularité,
$$
\begin{aligned}
(h_x\mid f)
&=\int_0^x f'(t)\,dt\\
&=f(x)-f(0)\\
&=f(x).
\end{aligned}
$$
La norme de $h_x$ est $\sqrt{x}$, d’où la continuité de l’évaluation par Cauchy-Schwarz. L’argument inclut $x=0$ et $x=a$. **Le minimum est bien le noyau reproduisant.**

> [!METHODE]
> Comparer avec Q27 pour $a=1$. Ici, seule la valeur en $0$ est imposée. Dans $E_1$, le terme supplémentaire $-xt$ assure que la section s’annule aussi en $1$.

### Q34
> [!INDICATION]
> La fonction $\varphi$ est décroissante. Sur quelle partie du segment la section du noyau varie-t-elle ? Comparer avec l’endroit où la valeur de $f$ est imposée.

> [!INDICATION]
> Chercher un produit de dérivées avec un poids positif. Ajuster ce poids pour que l’intégrale restante soit un accroissement de $f$ avec la bonne orientation.

#### Solution

À $x$ fixé, la section $h_x(t)=\min(\varphi(x),\varphi(t))$ vaut $\varphi(x)$ pour $t\le x$, puis $\varphi(t)$ pour $t\ge x$. Elle est continue, $\mathcal C^1$ par morceaux et s’annule en $a$ : c’est un élément de $E_4$. Sa dérivée utile dans une intégrale est $\varphi'(t)$ sur $]x,a[$ et $0$ sur $]0,x[$.

Or l’évaluation que nous cherchons est $f(x)=-\int_x^a f'(t)\,dt$, car $f(a)=0$. Dans un produit de dérivées avec poids $w$, il faut donc obtenir $w(t)\varphi'(t)=-1$ sur la partie qui contribue. Cela suggère
$$
\boxed{(f\mid g)_4=\int_0^a\frac{f'(t)g'(t)}{-\varphi'(t)}\,dt.}
$$
Le poids est continu et strictement positif sur le segment. La forme est bilinéaire, symétrique et positive ; si la norme au carré est nulle, $f'$ est nulle sur chaque morceau. Par continuité, $f$ est constante, puis nulle à cause de $f(a)=0$. C’est donc un produit scalaire.

Par construction, $(h_x\mid f)_4=-\int_x^a f'(t)\,dt=f(x)$. En particulier, $(h_x\mid h_x)_4=h_x(x)=\varphi(x)$ ; Cauchy-Schwarz assure la continuité de l’évaluation. **Le noyau est bien celui prescrit.**

> [!PIEGE]
> Le signe du poids a deux raisons concordantes : on intègre depuis $x$ vers le point d’ancrage $a$, et le poids d’un produit scalaire de ce type doit être positif. Le choix $1/\varphi'$ échouerait aux deux vérifications.

## Partie IV — Quelques résultats sur les espaces à noyau reproduisant

Dans IV.A, aucun produit scalaire intégral n’est donné : toute l’information passe par la formule de reproduction. Dans IV.B, on choisira au contraire un produit scalaire pour que cette formule apparaisse sur une image.

### IV.A – Continuité

### Q35
> [!INDICATION]
> Une majoration de la norme d’une forme linéaire vient de Cauchy-Schwarz. Pour prouver l’égalité, en examiner le cas d’égalité.

#### Solution

Pour tout vecteur unitaire $f$ de $E$,
$$
|f(x)|=|\langle k_x,f\rangle|\le\|k_x\|.
$$
Le supremum est donc au plus $\|k_x\|$. Si $k_x\ne0$, choisissons $f=k_x/\|k_x\|$ : ce vecteur est unitaire et sa valeur en $x$ est exactement $\|k_x\|$. La borne supérieure est atteinte.

Si $k_x=0$, alors toutes les fonctions de $E$ s’annulent en $x$ ; la forme linéaire est nulle. Sa norme est donc nulle également, avec la convention usuelle si $E=\{0\}$. On conclut :
$$
\boxed{N(V_x)=\sqrt{\langle k_x,k_x\rangle}=\sqrt{K(x,x)}.}
$$
La dernière égalité s’obtient par reproduction appliquée à $k_x$ elle-même.

### Q36
> [!INDICATION]
> Exprimer un produit scalaire de deux sections à l’aide de $K$. Quelle quantité mesure la variation de la représentante quand le point d’évaluation change ?

> [!INDICATION]
> Comparer les valeurs de la même fonction en deux points en utilisant une seule fois Cauchy-Schwarz sur leur différence.

#### Solution

La reproduction donne $\langle k_x,k_y\rangle=k_y(x)=K(y,x)$. En échangeant $x$ et $y$, la symétrie du produit scalaire donne aussi $K(x,y)=K(y,x)$. Développons alors le carré de la distance :
$$
\|k_y-k_x\|^2=K(y,y)+K(x,x)-2K(x,y).
$$
Lorsque $y\to x$, la continuité de $K$ sur $I^2$ fait tendre chacun des termes $K(y,y)$ et $K(x,y)$ vers $K(x,x)$. Ainsi $k_y\to k_x$ **en norme dans $E$**.

Pour toute $f\in E$, la différence $f(y)-f(x)$ est le produit scalaire de $k_y-k_x$ avec $f$. Par conséquent,
$$
|f(y)-f(x)|\le\|k_y-k_x\|\|f\|\longrightarrow0.
$$
C’est la continuité de $f$ en tout $x\in I$, avec une limite relative à $I$ aux éventuelles extrémités.

### IV.B – Construction d’un espace à noyau reproduisant

### Q37
> [!INDICATION]
> Pour obtenir un antécédent orthogonal au noyau, partir d’un antécédent quelconque et en soustraire un vecteur qui ne change pas son image.

> [!INDICATION]
> La dimension finie porte seulement sur le noyau. Quelle projection est alors définie sur tout $E$ ?

#### Solution

L’intégrale définissant $Th$ est continue en $x$ par continuité de $(x,t)\mapsto A(x,t)h(t)$ sur le carré compact, et elle est linéaire en $h$. Notons $M=\ker T$ et choisissons une base orthonormale $(e_1,\ldots,e_d)$ de $M$. Pour $h\in E$,
$$
P_M h=\sum_{i=1}^d\langle h,e_i\rangle e_i
$$
appartient à $M$, et $h-P_M h$ est orthogonal à chaque $e_i$, donc à $M$. Si $d=0$, la somme est simplement nulle. Cette construction établit $E=M\oplus M^\perp$, sans hypothèse de complétude.

Tout élément $Th$ de l’image admet l’antécédent $h-P_M h\in M^\perp$, donc la restriction à $M^\perp$ est surjective sur $\operatorname{Im}T$. Elle est injective car un élément de son noyau appartient à la fois à $M$ et à $M^\perp$. **Cette restriction est bien un isomorphisme linéaire.**

> [!METHODE]
> $S$ choisit, parmi tous les antécédents, l’unique antécédent orthogonal au noyau. Il ne faut donc pas écrire $S(Th)=h$ pour $h$ quelconque : cette identité exige $h\in M^\perp$.

### Q38
> [!INDICATION]
> À $x$ fixé, isoler la fonction $t\mapsto A(x,t)$. Quel produit scalaire permet de calculer la valeur en $x$ de $Th$ ?

> [!INDICATION]
> Identifier la section $K(x,\cdot)$ comme une image par $T$. Pour passer ensuite de cette section à son antécédent par $S$, exploiter la caractérisation de Q37.

#### Solution

Notons $a_x$ la fonction continue $t\mapsto A(x,t)$. Pour toute $h\in E$, l’évaluation d’une image s’écrit
$$
(Th)(x)=\langle a_x,h\rangle.
$$
En particulier, si $h\in\ker T$, ce produit est nul. Ainsi **$a_x\in(\ker T)^\perp$**. C’est cette appartenance qui va permettre d’utiliser $S$.

En effet, pour chaque $y$,
$$
(Ta_x)(y)=\int_0^1 A(y,t)A(x,t)\,dt=K(x,y).
$$
La section $k_x=K(x,\cdot)$ est donc dans $\operatorname{Im}T$, et son antécédent par $S$ est exactement $a_x$. Par ailleurs, $\varphi$ est un produit scalaire puisque $S$ est linéaire injective et que $\varphi(f,f)=\|Sf\|^2$. Pour $f$ dans l’image,
$$
\begin{aligned}
\varphi(k_x,f)
&=\langle Sk_x,Sf\rangle\\
&=\langle a_x,Sf\rangle\\
&=(T(Sf))(x)\\
&=f(x).
\end{aligned}
$$
Enfin, par Cauchy-Schwarz,
$$
|f(x)|\le\sqrt{K(x,x)}\,\sqrt{\varphi(f,f)}.
$$
L’image est un espace vectoriel de fonctions sur $[0,1]$, ses évaluations sont continues pour la norme de $\varphi$ et elles y sont représentées par les $k_x$. **Son noyau reproduisant est donc $K$.** Aucune symétrie de $A$ n’était nécessaire : c’est le produit scalaire des deux fonctions $a_x$ et $a_y$ qui rend $K$ symétrique.

## Bilan

| Situation | Réflexe à retenir |
|---|---|
| Maximum d’une forme quadratique sur une sphère | Faire varier le maximiseur sur un cercle de la sphère et dériver en un paramètre réel. |
| Équation propre d’un opérateur intégral | Identifier d’abord l’équation différentielle **et** ses conditions au bord ; vérifier ensuite la réciproque. |
| Série de fonctions propres | Distinguer la convergence en norme des projections et la convergence uniforme de la série après application de l’opérateur. |
| Recherche d’un noyau | Fixer $x$ et construire la section dans l’espace : par ses pentes si le produit porte sur les dérivées, par ses coefficients s’il porte sur les coefficients. |
| Évaluation sur une image | Écrire la valeur comme produit scalaire en amont de $T$, puis identifier l’antécédent sélectionné par $S$. |

La comparaison la plus utile à refaire sans aide est celle de Q27 et Q28 : sur le même intervalle, une même valeur ponctuelle est contrôlée par la norme des dérivées avec ancrage au bord, mais pas par la seule norme quadratique des fonctions continues. Les deux calculs courts qui l’expliquent sont l’intégration de $f'$ depuis le bord et l’exemple $t\mapsto t^n$.
