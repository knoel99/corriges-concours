# HEC Option générale — Mathématiques II 1994 · Corrigé guidé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | GPT-6.2 Astra | max · vitesse non renseignée | non renseignée | — |

## Présentation du sujet

Un test collectif négatif dispense de tester séparément tous les membres du groupe. Faut-il pour autant constituer les groupes les plus grands possible ? Non : un grand groupe a aussi plus de chances d'être positif, auquel cas les tests individuels s'ajoutent au test collectif. Le sujet cherche la taille qui minimise **l'espérance du nombre de tests**, et non le nombre maximal de tests.

- **Partie I.** On étudie $f_a(x)=1/x-e^{-ax}$ pour $a>0$ et $x>0$. Deux fonctions auxiliaires répondent à deux questions différentes : *où $f_a$ est-elle négative ?* et *où décroît-elle ?* Il faut conserver les deux tableaux pour la suite.
- **Partie II.** L'indépendance des prélèvements conduit à une loi binomiale. Une fois l'espérance écrite, le problème probabiliste devient celui du minimum de $f_a$ sur les entiers positifs.

**Organisation du travail.** Les dérivées de I.1 et I.2 et le dénombrement des tests de II.1 sont des points d'entrée indépendants. On peut donc avancer en probabilités même si l'on bloque sur un équivalent de I.8. Réserver du temps à II.3 : savoir arrondir un minimum réel ne suffit pas, il faut prouver que les entiers éloignés ne peuvent pas faire mieux. La calculatrice est utile en II.5, où les deux coûts à départager sont très proches.

## Partie I — Étude de $f_a$

Les seuils en $a$ vont être obtenus comme des valeurs de maximum. **Rappel de cours :** pour une fonction continue strictement monotone sur un intervalle, toute valeur comprise strictement entre les limites aux bornes possède un unique antécédent sur cet intervalle.

### Q1
> [!INDICATION]
> **I.1.a)** Dériver le quotient. Pour le tracé, distinguer l'abscisse où la courbe coupe l'axe et celle où la tangente est horizontale.

#### Solution
Pour $x>0$,
$$
g'(x)=\frac{(1/x)x-\ln x}{x^2}=\frac{1-\ln x}{x^2}.
$$
Le dénominateur est positif. Le numérateur est positif avant $e$ et négatif après $e$. En $0^+$, on multiplie $\ln x$, qui tend vers $-\infty$, par $1/x$, qui tend vers $+\infty$. En $+\infty$, le logarithme croît moins vite que $x$. On peut donc compléter tout le tableau :
$$
\begin{array}{c|ccccc}
x&0^+&&e&&+\infty\\ \hline
g'(x)&&+&0&-&\\
g(x)&-\infty&\nearrow&1/e&\searrow&0
\end{array}
$$

Pour tracer, placer d'abord $(1,0)$, puis le sommet $(e,1/e)$. À gauche, la courbe longe l'asymptote verticale $x=0$ ; à droite, elle reste au-dessus de son asymptote horizontale $y=0$.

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
> [!INDICATION]
> **I.1.b)** Placer une droite horizontale à la hauteur $a$. Sur chaque branche rencontrée, traduire l'intersection graphique par un argument d'existence et d'unicité.

#### Solution
On suppose $0<a<1/e$. Sur $[1,e]$, la fonction est continue, strictement croissante, et ses valeurs aux extrémités encadrent strictement $a$. Il y a donc une solution $u$ dans $]1,e[$. Sur $[e,+\infty[$, la fonction est continue, strictement décroissante, et sa limite $0$ est strictement inférieure à $a$. Il y a une seconde solution $v$ dans $]e,+\infty[$.

Il ne reste aucun intervalle à explorer : sur $]0,1]$, le logarithme est négatif ou nul, de sorte que $g$ ne peut pas valoir $a$. Finalement,
$$
\boxed{1<u(a)<e<v(a)}.
$$

### Q3
> [!INDICATION]
> **I.1.c)** Faire monter le niveau $a$ jusqu'au sommet, puis au-dessus du sommet.

#### Solution
Le paramètre est strictement positif dans tout le problème. Pour les niveaux inférieurs au maximum $1/e$, on vient de compter deux solutions. Au niveau du maximum, les deux branches se rejoignent en un seul point, d'abscisse $e$. Au-dessus, il n'y a aucune intersection.

| Valeur de $a$ | Nombre de solutions de $g(x)=a$ |
|---|---|
| $0<a<1/e$ | $2$ |
| $a=1/e$ | $1$, à savoir $e$ |
| $a>1/e$ | $0$ |

### Q4
> [!INDICATION]
> **I.2.a)** Dériver par rapport à $x$ en traitant $a$ comme une constante. À l'infini, comparer le terme logarithmique au terme linéaire.

> [!INDICATION]
> Calculer la valeur au point critique et la mettre sous la forme d'un seul logarithme : son signe sera nécessaire à la question suivante.

#### Solution
Pour $h_a(x)=2\ln x+\ln a-ax$, on trouve
$$
h_a'(x)=\frac2x-a.
$$
La dérivée change de signe en $2/a$, du positif au négatif. À gauche, $2\ln x$ impose la limite $-\infty$. À droite, on peut diviser $h_a(x)$ par $x$ : le quotient tend vers $-a<0$, donc $h_a(x)\to-\infty$.

Au sommet :
$$
\begin{aligned}
h_a(2/a)&=2\ln(2/a)+\ln a-2\\
&=\ln\left(\frac{4}{ae^2}\right).
\end{aligned}
$$
Le tableau demandé est donc
$$
\begin{array}{c|ccccc}
x&0^+&&2/a&&+\infty\\ \hline
h_a'(x)&&+&0&-&\\
h_a(x)&-\infty&\nearrow&\ln(4/(ae^2))&\searrow&-\infty
\end{array}
$$

### Q5
> [!INDICATION]
> **I.2.b)** La courbe part et finit sous l'axe. Examiner la position du sommet par rapport à l'axe avant d'appliquer le théorème des valeurs intermédiaires.

#### Solution
Quand $0<a<4/e^2$, le nombre $4/(ae^2)$ dépasse $1$, donc son logarithme est positif. Sur la branche de gauche, $h_a$ augmente continûment de $-\infty$ jusqu'à cette valeur strictement positive : il y a une racine $r$. Sur la branche de droite, $h_a$ redescend strictement de cette valeur vers $-\infty$ : il y a une racine $s$. La stricte monotonie assure l'unicité sur chaque branche. Ainsi
$$
\boxed{0<r(a)<\frac2a<s(a)}.
$$

> [!METHODE]
> Conserver l'encadrement, pas seulement le nombre de racines. La borne sur $r(a)$ servira à contrôler un exposant en I.8.

### Q6
> [!INDICATION]
> **I.2.c)** Lorsque le maximum cesse d'être positif, distinguer soigneusement le cas où il est nul du cas où il est négatif.

#### Solution
Le signe du maximum suffit puisque les deux limites de $h_a$ sont négatives infinies.

| Paramètre | Signe du maximum | Solutions de $h_a(x)=0$ |
|---|---|---|
| $0<a<4/e^2$ | Positif | Deux, $r(a)$ et $s(a)$ |
| $a=4/e^2$ | Nul | Une, $2/a$ |
| $a>4/e^2$ | Négatif | Aucune |

Au seuil, le point de maximum appartient au domaine : la valeur $0$ n'est pas seulement approchée, elle est atteinte.

### Q7
> [!INDICATION]
> **I.3)** Fixer $x$. Ordonner d'abord les deux exponentielles entre $0$ et $1$, puis tenir compte du signe avec lequel elles interviennent dans $f_a$.

#### Solution
Pour $0<a<b$, on a $-bx<-ax<0$. Par croissance stricte de l'exponentielle,
$$
0<e^{-bx}<e^{-ax}<1.
$$
Quand on retranche chacun de ces termes au même nombre $1/x$, l'ordre s'inverse. On a bien
$$
\boxed{\frac1x-1<f_a(x)<f_b(x)<\frac1x}.
$$
Cela décrit la variation par rapport au **paramètre** : à abscisse fixée, une augmentation de $a$ fait monter la courbe.

### Q8
> [!INDICATION]
> **I.4.a)** Repérer lequel des deux termes de $f_a$ reste borné au voisinage de $0$.

#### Solution
À droite de $0$, le terme $1/x$ tend vers $+\infty$ alors que $e^{-ax}$ tend vers $1$. On soustrait donc un terme borné à un terme qui tend vers $+\infty$ :
$$
\boxed{\lim_{x\to0^+}f_a(x)=+\infty}.
$$
Plus précisément, $f_a(x)-1/x$ tend vers $-1$. En particulier, la droite $x=0$ est une asymptote verticale, quel que soit $a>0$.

### Q9
> [!INDICATION]
> **I.4.b)** La limite se lit terme à terme. Pour savoir de quel côté elle est approchée, multiplier la fonction par $x$.

#### Solution
Les deux termes $1/x$ et $e^{-ax}$ tendent vers $0$, donc leur différence tend vers $0$. Pour préciser ce résultat, écrivons
$$
xf_a(x)=1-xe^{-ax}.
$$
L'exponentielle $e^{ax}$ l'emporte sur $x$, donc le membre de droite tend vers $1$. Ainsi
$$
\boxed{f_a(x)\sim\frac1x\quad(x\to+\infty)}.
$$
La branche infinie approche donc l'asymptote $y=0$ **par-dessus**. Cette précision importera lorsqu'on cherchera un minimum négatif.

### Q10
> [!INDICATION]
> **I.5.a)** Multiplier $f_a(x)$ par un facteur positif pour comparer $e^{ax}$ à $x$. Peut-on comparer plutôt les logarithmes de ces deux nombres ?

#### Solution
Multiplier par $xe^{ax}>0$ conserve le signe et donne $e^{ax}-x$. Les deux termes sont positifs : le premier dépasse le second si et seulement si son logarithme dépasse celui du second. L'égalité est elle aussi conservée. Or
$$
ax-\ln x=x\bigl(a-g(x)\bigr).
$$
Comme $x>0$, on conclut que
$$
\boxed{\operatorname{sgn}(f_a(x))=\operatorname{sgn}(a-g(x))}.
$$

> [!PIEGE]
> On compare les logarithmes de deux nombres positifs ; on ne prend pas le logarithme de leur différence, qui pourrait être négative.

### Q11
> [!INDICATION]
> **I.5.b)** Reprendre la courbe de $g$ : là où elle passe au-dessus du niveau $a$, quel est le signe de $a-g(x)$ ?

#### Solution
Pour $0<a<1/e$, la courbe de $g$ est au-dessus de la droite $y=a$ uniquement entre les deux points d'intersection. Au seuil $a=1/e$, elle est toujours en dessous, sauf au sommet où il y a égalité. Pour $a>1/e$, elle est strictement en dessous partout. En appliquant I.5.a, on obtient :

| Paramètre | $f_a(x)>0$ | $f_a(x)=0$ | $f_a(x)<0$ |
|---|---|---|---|
| $0<a<1/e$ | $]0,u[\,\cup\,]v,+\infty[$ | $u$, $v$ | $]u,v[$ |
| $a=1/e$ | $]0,e[\,\cup\,]e,+\infty[$ | $e$ | Nulle part |
| $a>1/e$ | $]0,+\infty[$ | Nulle part | Nulle part |

Les signes aux extrémités sont cohérents avec I.4 : $f_a$ est positive au voisinage de $0$ et pour $x$ suffisamment grand.

### Q12
> [!INDICATION]
> **I.6.a)** Dans la dérivée, éliminer le dénominateur $x^2$. Reconnaître un produit dont le logarithme est précisément $h_a(x)$.

#### Solution
Dériver $-e^{-ax}$ donne un terme **positif** $ae^{-ax}$. Ainsi
$$
f_a'(x)=ae^{-ax}-\frac1{x^2}.
$$
Le signe recherché est celui de $ax^2e^{-ax}-1$. Or
$$
\ln(ax^2e^{-ax})=\ln a+2\ln x-ax=h_a(x).
$$
Un nombre positif dépasse $1$ si et seulement si son logarithme dépasse $0$. On obtient bien **le même signe pour $f_a'(x)$ et $h_a(x)$**, y compris l'annulation simultanée.

### Q13
> [!INDICATION]
> **I.6.b)** Sur chaque branche du tableau de $h_a$, repérer les intervalles où $h_a$ est au-dessus de zéro. Ajouter les limites de $f_a$, non celles de $h_a$, sur la dernière ligne.

#### Solution
Si $a>4/e^2$, on a $h_a<0$, donc $f_a'<0$ partout. Si $a=4/e^2$, la dérivée est strictement négative de part et d'autre de $2/a$ et nulle en ce seul point. Dans les deux cas, $f_a$ est **strictement décroissante** sur tout le domaine :
$$
\begin{array}{c|ccc}
x&0^+&&+\infty\\ \hline
f_a(x)&+\infty&\searrow&0
\end{array}
$$

Si $0<a<4/e^2$, on connaît le signe de $h_a$ de part et d'autre de ses zéros. En le reportant sur la ligne de $f_a'$, on trouve :
$$
\begin{array}{c|ccccccc}
x&0^+&&r&&s&&+\infty\\ \hline
f_a'(x)&&-&0&+&0&-&\\
f_a(x)&+\infty&\searrow&f_a(r)&\nearrow&f_a(s)&\searrow&0
\end{array}
$$
Ce tableau identifie un minimum local en $r$ et un maximum local en $s$, sans exiger le calcul de leurs ordonnées.

> [!PIEGE]
> Les seuils $1/e$ et $4/e^2$ n'ont pas le même rôle. Le premier concerne les zéros de la **fonction**, le second ceux de sa **dérivée**.

### Q14
> [!INDICATION]
> **I.7.a)** Pour savoir sur quelle branche se trouve un zéro $z$ de $f_a$, chercher le signe de la pente en $z$.

> [!INDICATION]
> Dans l'expression de $f_a'(z)$, éliminer l'exponentielle grâce à la relation $f_a(z)=0$. Utiliser ensuite la position de $z$ par rapport à $e$.

#### Solution
L'hypothèse est $0<a<1/e$. Comme $e<4$, on a aussi $a<4/e^2$ : les quatre points $u,v,r,s$ sont définis. À un zéro $z$ de $f_a$, l'exponentielle $e^{-az}$ vaut $1/z$. En prenant les logarithmes, on a aussi $az=\ln z$. Par conséquent,
$$
\begin{aligned}
f_a'(z)&=\frac{az-1}{z^2}\\
&=\frac{\ln z-1}{z^2}.
\end{aligned}
$$
En $v>e$, la pente est positive : $v$ est donc entre $r$ et $s$, seul intervalle où la fonction croît. En $u<e$, la pente est négative. Comme $u$ est déjà à gauche de $v$, il ne peut pas être sur la branche décroissante située après $s$ ; il est donc avant $r$. Cela établit
$$
\boxed{u<r<v<s}.
$$

Sur $]u,v[$, la fonction est négative et passe par son point le plus bas en $r$. Partout ailleurs elle est positive ou nulle. **Aucun point de l'autre branche décroissante ne peut donc concurrencer $r$ : le minimum est global et unique.**

### Q15
> [!INDICATION]
> **I.7.b)** Placer les quatre abscisses dans l'ordre obtenu. Indiquer séparément les intersections avec l'axe, les tangentes horizontales et les deux asymptotes.

#### Solution
Le tracé part de l'asymptote $x=0$, à hauteur arbitrairement grande. Il descend à travers l'axe en $u$ et atteint un fond de vallée négatif en $r$. Il remonte à travers l'axe en $v$, puis atteint un sommet positif en $s$. La dernière branche redescend en restant positive.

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

Le dessin n'est pas à l'échelle. Les points en $r$ et $s$ ont une tangente horizontale, ceux en $u$ et $v$ n'en ont pas ; la dernière branche admet $y=0$ pour asymptote.

### Q16
> [!INDICATION]
> **I.8.a)** Partir de l'équation qui définit $r(a)$, regrouper les logarithmes et exponentier. Vérifier le signe avant toute extraction de racine.

#### Solution
Le point $r=r(a)$ est la petite racine de $h_a(r)=0$. Cette équation s'écrit
$$
\ln(ar^2)=ar.
$$
On a donc $ar^2=e^{ar}$. Comme $r$ et $a$ sont positifs, l'extraction de la racine carrée donne
$$
\boxed{r(a)=\frac{e^{a r(a)/2}}{\sqrt a}}.
$$
Ce n'est pas une formule explicite pour $r$, puisqu'il figure encore à droite. Elle permet en revanche d'en déterminer l'ordre de grandeur.

### Q17
> [!INDICATION]
> **I.8.b)** Avant de chercher la limite de $\sqrt a\,r(a)$, contrôler le produit $ar(a)$. Pour cela, borner l'exponentielle à l'aide de I.2.b.

#### Solution
Le point important est de travailler avec la **petite** racine : pour elle, $r<2/a$. Posons $t=ar$ ; on sait déjà que $0<t<2$. L'identité de I.8.a donne alors
$$
t=\sqrt a\,e^{t/2}.
$$
Le facteur exponentiel est inférieur à $e$, d'où $0<t<e\sqrt a$. Par encadrement, $t\to0$ lorsque $a\to0^+$. On peut maintenant réutiliser l'identité de I.8.a, cette fois sous la forme $\sqrt a\,r=e^{t/2}$. On conclut :
$$
\boxed{\lim_{a\to0^+}\sqrt a\,r(a)=1}.
$$
En particulier, $r(a)\sim a^{-1/2}$ alors que le produit $ar(a)$ est équivalent à $\sqrt a$.

> [!METHODE]
> Dans une équation implicite comportant une exponentielle, obtenir d'abord une borne sur l'exposant peut suffire à lever l'indétermination. Ici, supposer directement que $ar$ tend vers zéro aurait été circulaire.

### Q18
> [!INDICATION]
> **I.8.c)** Évaluer les deux termes de $f_a(r(a))$ en distinguant le comportement de $r(a)$ de celui de $ar(a)$.

#### Solution
Comme $r(a)\sim1/\sqrt a$, l'abscisse du minimum s'éloigne vers $+\infty$ et son inverse tend vers $0$. Mais l'exposant $-ar(a)$, lui, tend vers $0$. Il vient donc
$$
\boxed{m(a)=\frac1{r(a)}-e^{-a r(a)}\longrightarrow-1}.
$$
Il n'y a pas de contradiction avec la limite $f_a(x)\to0$ de I.4.b : cette dernière avait été obtenue pour **$a$ fixé**, alors qu'ici le paramètre varie avec l'abscisse.

### Q19
> [!INDICATION]
> **I.8.d)** Regrouper $1$ avec le terme exponentiel. Pour l'écart entre une exponentielle et sa valeur en zéro, utiliser son développement au premier ordre.

#### Solution
On cherche un équivalent d'une quantité qui tend vers $0$ : connaître seulement $m(a)\to-1$ ne donne pas la vitesse de convergence. Isolons deux termes positifs :
$$
m(a)+1=\frac1{r(a)}+\bigl(1-e^{-a r(a)}\bigr).
$$
Pour le premier, I.8.b donne $1/r(a)\sim\sqrt a$. Pour le second, on utilise $1-e^{-t}\sim t$ en $0$, applicable puisque $ar(a)\to0$. Comme $ar(a)\sim\sqrt a$, le second terme est lui aussi équivalent à $\sqrt a$. Après division de la somme par $\sqrt a$, la limite vaut donc $1+1$ :
$$
\boxed{m(a)+1\sim2\sqrt a}.
$$

## Partie II — Étude du poolage

La taille des groupes est maintenant un entier $\ell\ge1$, avec $N=n\ell$. Il faut distinguer trois objets : le nombre d'individus porteurs, le nombre $X$ de **groupes** positifs et le nombre $T$ de **tests**. Ce sont les deux derniers que le sujet fait intervenir.

### Q20
> [!INDICATION]
> **II.1.a)** Séparer les tests systématiques de ceux qui ne sont déclenchés que par un résultat positif.

#### Solution
Chacun des $n$ groupes subit un test collectif, indépendamment du résultat. Ensuite, pour chaque groupe positif, on effectue les $\ell$ tests individuels du groupe ; on ne soustrait pas le test collectif, qui a déjà été fait. Ainsi
$$
\boxed{T=n+\ell X}.
$$
Par exemple, si tous les groupes sont négatifs, $X=0$ et il reste exactement $n$ tests, ce qui contrôle le terme constant.

### Q21
> [!INDICATION]
> **II.1.b)** Traduire un test collectif négatif par une condition sur chacun des membres du groupe, puis utiliser l'hypothèse de tirages indépendants.

#### Solution
Le test est certain : un groupe est négatif si et seulement si **tous** ses membres sont non porteurs. Pour chacun, la probabilité de ne pas être porteur est $q=1-p$. L'intersection des $\ell$ événements indépendants a pour probabilité
$$
\boxed{\mathbb P(H_i\text{ négatif})=(1-p)^\ell=q^\ell}.
$$
On obtient donc par complément la probabilité d'un groupe positif, sans avoir à compter séparément les cas d'un, deux ou plusieurs porteurs.

### Q22
> [!INDICATION]
> **II.1.c)** Écrire $X$ comme une somme d'indicatrices. Quelle hypothèse assure l'indépendance de ces indicatrices d'un groupe à l'autre ?

#### Solution
Posons $I_i=1$ si le groupe $G_i$ est positif, et $I_i=0$ sinon. Chaque $I_i$ suit une loi de Bernoulli de paramètre $\theta=1-q^\ell$. Les groupes étant disjoints et les statuts des individus indépendants, les variables $I_i$ sont indépendantes. Leur somme $X$ suit donc la loi
$$
\boxed{X\sim\mathcal B(n,1-q^\ell)}.
$$
Explicitement, pour $k\in\{0,\ldots,n\}$,
$$
\mathbb P(X=k)=\binom nk(1-q^\ell)^k(q^\ell)^{n-k}.
$$
La probabilité est nulle en dehors de ces entiers. La somme des espérances des $n$ indicatrices donne
$$
\boxed{\mathbb E(X)=n(1-q^\ell)}.
$$

> [!PIEGE]
> Le paramètre d'effectif de la binomiale est $n$, non $N$ : un groupe contenant plusieurs porteurs ne compte que pour une unité dans $X$.

### Q23
> [!INDICATION]
> **II.1.d)** Utiliser la linéarité de l'espérance, puis diviser par le nombre d'individus. Le changement de paramètre transforme une puissance en exponentielle.

#### Solution
On a $a=-\ln q$, donc $q^\ell=e^{-a\ell}$. En prenant l'espérance dans $T=n+\ell X$ et en utilisant $n=N/\ell$, on obtient
$$
\begin{aligned}
\mathbb E(T)&=n+\ell n(1-q^\ell)\\
&=\frac{N}{\ell}+N(1-e^{-a\ell})\\
&=N(1+f_a(\ell)).
\end{aligned}
$$
**Interprétation :** par individu, le test collectif coûte $1/\ell$ test. Le coût moyen des tests supplémentaires est $1-q^\ell$, probabilité que le groupe de cet individu soit positif. Leur somme est le rapport $\mathbb E(T)/N$.

### Q24
> [!INDICATION]
> **II.2.a)** Transformer la borne supérieure sur $p$ en une borne inférieure sur $(1-p)^3$. Comparer ensuite les nombres de tests sur la même population.

#### Solution
L'hypothèse pour la suite est $0<p<1-3^{-1/3}$. Il vient $q>3^{-1/3}$, donc $q^3>1/3$. À la taille $\ell=3$, cela donne
$$
f_a(3)=\frac13-q^3<0.
$$
Par la formule de II.1.d, $\mathbb E(T)<N$ si l'on constitue des groupes de trois. Les deux méthodes identifient les porteurs avec certitude dans le modèle du sujet, mais **le poolage par trois est meilleur en nombre moyen de tests**, pour $N$ multiple de trois.

> [!PIEGE]
> Une inégalité entre les espérances n'est pas une garantie pour chaque réalisation. Si tous les groupes sont positifs, on effectue tous les tests individuels en plus des tests collectifs.

### Q25
> [!INDICATION]
> **II.2.b)** Après passage au logarithme dans l'hypothèse sur $1-p$, reconnaître une valeur de la fonction $g$. Où se situe-t-elle par rapport au sommet de cette fonction ?

#### Solution
De $\ln q>-(\ln 3)/3$, on tire $a<(\ln 3)/3$. La borne de droite est précisément $g(3)$. Or $g$ atteint son maximum en $e$ et décroît strictement après ce point ; comme $3>e$, l'inégalité entre $g(3)$ et le maximum est stricte. Ainsi
$$
\boxed{0<a<g(3)<\frac1e}.
$$
C'est la raison pour laquelle on peut utiliser le graphe à deux zéros de I.7. On sait même que $3$ se trouve entre $u$ et $v$, puisque $f_a(3)<0$.

### Q26
> [!INDICATION]
> **II.3.a)** Pour établir l'existence d'un minimum sur un ensemble infini d'entiers, chercher d'abord une valeur strictement meilleure que celles de toute la branche de droite.

> [!INDICATION]
> Sur l'intervalle restant, considérer un entier situé à plus d'un pas de $r$. Peut-on améliorer son coût en se rapprochant de $r$ sans le franchir ?

#### Solution
La taille $3$ fournit un coût négatif. Or la partie I montre que les seuls points de coût négatif sont dans $]u,v[$. Il existe donc un minimum parmi les entiers de cet intervalle, puisqu'ils sont en nombre fini et comprennent $3$. C'est aussi un minimum sur **tous** les entiers positifs : les valeurs écartées sont non négatives.

Posons $k=\lfloor r(a)\rfloor$. On a $k\ge1$ car $r>u>1$. Éliminons les candidats autres que $k$ et $k+1$ :

- Si $\ell<k$, alors $\ell<k\le r$. La fonction est strictement décroissante jusqu'à $r$ : l'entier $k$ fait mieux que $\ell$.
- Si $\ell>k+1$ était minimisant, on aurait nécessairement $\ell<v$. Or $r<k+1<\ell<v<s$. Sur cet intervalle $f_a$ est strictement croissante : l'entier $k+1$ fait mieux que $\ell$.

Ainsi
$$
\boxed{\ell_0\in\{\lfloor r(a)\rfloor,\ \lfloor r(a)\rfloor+1\}}.
$$
Si $r$ est entier, il réalise lui-même l'unique minimum. Sinon, il faut comparer les **valeurs de la fonction** aux deux entiers adjacents, pas seulement leurs distances à $r$.

> [!PIEGE]
> La fonction ne croît pas sur tout $]r,+\infty[$ : après $s$, elle redescend. C'est le **signe** du coût sur cette dernière branche qui autorise son exclusion.

### Q27
> [!INDICATION]
> **II.3.b)** Comparer le coût minimal au coût déjà connu en $3$, puis calculer le coût en $1$. Distinguer ce que ces deux comparaisons prouvent de ce qui reste à vérifier pour la taille $2$.

#### Solution
La définition de $\ell_0$ implique
$$
f_a(\ell_0)\le f_a(3)<0.
$$
La taille $1$ donne $f_a(1)=1-q=p>0$ : elle ne peut donc convenir. On a ainsi $\ell_0\ge2$.

Pour obtenir la borne stricte $\ell_0>2$, il faut encore exclure un minimum négatif en $2$. Si $f_a(2)<0$, ce nombre est non nul et
$$
f_a(4)=f_a(2)-f_a(2)^2<f_a(2).
$$
L'identité s'obtient en développant le carré de $1/2-q^2$. Si $f_a(2)\ge0$, il n'y a même pas besoin de cette comparaison puisque le minimum est négatif. Dans les deux cas **$\ell_0$ est au moins égal à $3$**.

### Q28
> [!INDICATION]
> **II.3.c)** Pour comparer $4$ et $2$, chercher un carré en $q^2$. Pour comparer $3$ et $2$, il suffit de majorer sur $[0,1]$ un polynôme de degré trois en $q$.

#### Solution
Explicitons la première différence :
$$
\begin{aligned}
f_a(4)-f_a(2)&=-\tfrac14+q^2-q^4\\
&=-\left(q^2-\tfrac12\right)^2.
\end{aligned}
$$
La taille $4$ est donc au moins aussi bonne que la taille $2$. Attention au cas $q^2=1/2$, où il y a égalité : les deux coûts sont alors nuls, donc supérieurs au coût en $3$.

On peut comparer directement $3$ et $2$, cette fois sans cas d'égalité :
$$
f_a(3)-f_a(2)=q^2(1-q)-\frac16.
$$
La fonction $q\mapsto q^2(1-q)$ a pour dérivée $q(2-3q)$. Elle croît puis décroît sur $[0,1]$, avec un maximum de $4/27$ en $2/3$. Ce maximum est strictement inférieur à $1/6$. Par suite,
$$
\boxed{f_a(3)<f_a(2)}.
$$
La conséquence algorithmique de ces comparaisons est qu'on peut **commencer la recherche à $3$**.

### Q29
> [!INDICATION]
> **II.4)** Est-il nécessaire de calculer $r(a)$ ? Examiner plutôt le changement de coût quand on augmente la taille d'une unité.

> [!INDICATION]
> Partir d'un entier dont le coût est négatif. Justifier l'arrêt à la première absence d'amélioration en utilisant les variations sur l'intervalle des coûts négatifs.

#### Solution
Calculons la différence exacte :
$$
\begin{aligned}
f_a(k+1)-f_a(k)
&=\frac1{k+1}-\frac1k+q^k-q^{k+1}\\
&=p q^k-\frac1{k(k+1)}.
\end{aligned}
$$
On avance tant que ce nombre est strictement négatif. La puissance $q^k$ peut être mise à jour par une seule multiplication à chaque passage. Voici le pseudo-code, avec des comparaisons en arithmétique exacte :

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

**Pourquoi la boucle termine-t-elle ?** Les coûts visités décroissent strictement à partir de $f_a(3)<0$. Tout indice visité appartient donc à $]u,v[$. Or ce dernier intervalle contient seulement un nombre fini d'entiers.

**Pourquoi le premier arrêt est-il le bon ?** À l'arrêt, $f_a(k+1)\ge f_a(k)$. Nécessairement $k+1>r$, car jusqu'à $r$ la décroissance est stricte. Les éventuels indices suivants encore dans $]u,v[$ appartiennent donc à la branche croissante ; une fois $v$ atteint ou dépassé, le coût est non négatif. Aucun entier ultérieur ne bat $k$. Les entiers déjà visités avaient des coûts strictement plus élevés, et $1,2$ ont été exclus. En cas d'égalité avec $k+1$, on renvoie bien le **plus petit** indice.

> [!METHODE]
> Une autre recherche correcte consiste à balayer jusqu'à $\lceil 2/a\rceil$ en mémorisant le premier meilleur indice : I.2.b et II.3.a garantissent qu'on a alors examiné tous les candidats utiles. La comparaison des coûts consécutifs évite de parcourir cette borne entière.

### Q30
> [!INDICATION]
> **II.5.a)** Utiliser l'algorithme ou encadrer la petite racine de $h_a$ entre deux entiers. Pour la seconde méthode, I.8.b donne un ordre de grandeur auquel commencer les essais.

> [!INDICATION]
> Conserver assez de décimales pour la comparaison finale : deux coûts arrondis au millième peuvent sembler égaux sans l'être.

#### Solution
Pour $p=0{,}01$, le paramètre vaut $a=-\ln(0{,}99)\simeq0{,}0100503$. L'ordre de grandeur $1/\sqrt a$ suggère de chercher autour de $10$. Pour déterminer le signe de $h_a(k)$, on peut comparer $D(k)=ak^2(0{,}99)^k$ à $1$, puisque $h_a(k)=\ln D(k)$.

| $k$ | $D(k)$, environ | Signe de $h_a(k)$ |
|---|---|---|
| $10$ | $0{,}909$ | $-$ |
| $11$ | $1{,}089$ | $+$ |

Les deux entiers sont inférieurs à $2/a$, donc sur la branche croissante de $h_a$. C'est bien **$r$**, et non $s$, qui est entre $10$ et $11$. Il ne reste que ces deux tailles à tester :
$$
\begin{aligned}
f_a(10)&=\frac1{10}-0{,}99^{10}\simeq-0{,}804382,\\
f_a(11)&=\frac1{11}-0{,}99^{11}\simeq-0{,}804429.
\end{aligned}
$$
Le coût en $11$ est inférieur à celui en $10$, d'environ $0{,}000047$. On retient $\boxed{\ell_0=11}$.

### Q31
> [!INDICATION]
> **II.5.b)** Le rapport demandé est un nombre de tests par individu. Revenir à II.1.d plutôt que de prendre $f_a(\ell_0)$ seul.

#### Solution
Pour $N$ multiple de $11$, on peut constituer des groupes de taille optimale. La formule du coût par individu donne
$$
\begin{aligned}
\frac{\mathbb E(T)}N
&=\frac1{11}+1-(1-0{,}01)^{11}\\
&\simeq0{,}195571.
\end{aligned}
$$
Ainsi, **le nombre moyen de tests représente $19{,}56\,\%$ du nombre de tests individuels**. La proportion économisée est le complément, soit environ $80{,}44\,\%$, et non le rapport demandé lui-même.

### Q32
> [!INDICATION]
> **II.6.a)** L'arrondi discret produit une erreur absolue bornée. Pour savoir si elle compte dans un équivalent, la comparer à la taille de $r(a)$.

#### Solution
Quand $p\to0^+$, on a $a=-\ln(1-p)\sim p$, donc $a\to0^+$. La partie I a donné $r(a)\sim a^{-1/2}$ : en particulier, le minimum réel s'éloigne vers $+\infty$.

D'après II.3.a, $|\ell_0-r(a)|\le1$. Après division par $r(a)$, l'écart relatif tend donc vers zéro. On a $\ell_0\sim r(a)$, puis, en revenant au paramètre de proportion,
$$
\boxed{\ell_0\sim\frac1{\sqrt p}}.
$$

> [!METHODE]
> Une erreur d'au plus une unité devient négligeable dans l'équivalent d'une taille qui tend vers l'infini. Cela ne dispense pas de comparer les deux entiers pour une valeur précise de $p$.

### Q33
> [!INDICATION]
> **II.6.b)** Faire réapparaître les deux contributions au coût par individu. Avant d'approcher l'exponentielle, vérifier que son argument tend bien vers zéro malgré l'augmentation de $\ell_0$.

#### Solution
Par définition,
$$
\rho(p)=\frac1{\ell_0}+\bigl(1-e^{-a\ell_0}\bigr).
$$
Le premier terme est équivalent à $\sqrt p$ par II.6.a. Pour le second, le produit $a\ell_0$ est équivalent à $p/\sqrt p=\sqrt p$ et tend donc vers $0$. Le développement au premier ordre donne
$$
1-e^{-a\ell_0}\sim a\ell_0\sim\sqrt p.
$$
Les deux contributions positives ont le même poids au premier ordre. On obtient
$$
\boxed{\rho(p)\sim2\sqrt p}.
$$

> [!PIEGE]
> Savoir que $f_a(\ell_0)$ tend vers $-1$ donnerait seulement $\rho(p)\to0$. Pour obtenir son équivalent, il faut étudier l'écart à $-1$, comme en I.8.d.

### Q34
> [!INDICATION]
> **II.6.c)** Évaluer l'expression asymptotique à la proportion de l'exemple. Comparer les deux nombres dans la même unité.

#### Solution
Avec $p=0{,}01$, l'estimation au premier ordre vaut $2\sqrt{0{,}01}=0{,}20$ test par individu. La valeur obtenue pour le groupe de onze est d'environ $0{,}19557$ test par individu. Cela correspond à **$20\,\%$ estimés contre $19{,}56\,\%$ calculés** : les résultats sont bien conformes, à environ $0{,}44$ point de pourcentage près. L'équivalent décrit une limite lorsque $p\to0^+$, pas une égalité pour tout $p$.

## Bilan

Trois raisonnements sont à retenir :

1. **Séparer signe et variations.** La comparaison de $a$ à $g(x)$ dit où le poolage est avantageux ; le signe de $h_a(x)$ dit dans quel sens modifier la taille pour améliorer le coût. À un zéro de $f_a$, le calcul de la pente relie les deux tableaux.
2. **Justifier le minimum entier avant de programmer.** Le coût négatif obtenu en $3$ élimine toute la branche qui redescend vers zéro par valeurs positives. Il reste alors deux entiers adjacents à comparer, ou un parcours avec arrêt à la première non-amélioration. Pour un $N$ imposé, la mise en œuvre en groupes égaux demande en outre de vérifier la divisibilité.
3. **Identifier les deux termes du coût.** Pour les porteurs rares, l'optimum équilibre le coût du test collectif par individu et celui des tests supplémentaires : chacun est équivalent à $\sqrt p$. C'est pourquoi la taille est de l'ordre de $1/\sqrt p$ mais le coût par individu est de l'ordre de $2\sqrt p$.
