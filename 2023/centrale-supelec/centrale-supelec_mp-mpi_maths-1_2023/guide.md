# Centrale-Supélec MP-MPI — Maths 1 2023 · Corrigé guidé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | GPT-6.2 Astra | max · vitesse non renseignée | non renseignée | — |
| Révision | GPT-6.2 Sol | ultra · standard | 15/12/2026 | [voir le diff](https://github.com/knoel99/corriges-concours/commit/44fa059800cdd924a8d75af7d1d07259ad13ced8#diff-9f61afbe03469aa63f211e0d7eff4927b6395014fe9b81525432c2d6ccbe5deb) |

## Présentation du sujet

**Sur le calcul ombral** — Comment remplacer une opération sur l’indice d’un polynôme par un calcul d’opérateurs ? Le modèle est la dérivation : pour $n\geq1$, elle fait passer $X^n/n!$ à $X^{n-1}/(n-1)!$. Le problème identifie d’autres opérateurs qui jouent le même rôle, à condition de choisir la bonne base. La dernière question en tire une identité sur les polynômes de Laguerre.

- **I, Q1 à Q5.** Trois exemples concrets : une translation, une moyenne sur un intervalle, une intégrale à poids exponentiel. Outils : binôme, primitives, intégration par parties.
- **II, Q6 à Q24.** La commutation aux translations donne une représentation en puissances de $D$. Le premier coefficient non nul détermine le degré des images, le noyau et l’inversibilité.
- **III, Q25 à Q34.** Construction d’une base adaptée, identité d’addition et deux formules de Taylor : l’une décompose un polynôme, l’autre un opérateur. Application au calcul exact d’une dérivée à partir de valeurs translatées.
- **IV, Q35 à Q49.** La dérivée de Pincherle mesure le défaut de commutation avec la multiplication par $X$. Elle fournit une formule explicite pour les polynômes de la base ; deux conjugaisons conduisent ensuite à la duplication.

**Organisation possible des 4 heures** (calculatrice autorisée) : 20 minutes pour I, 75 pour II, 60 pour III, 75 pour IV et 10 pour relire. Les Q1 à Q4, Q8 à Q10, Q28 à Q31 et Q42 à Q44 ont des preuves courtes. Les passages qui méritent du temps sont la caractérisation de Q11, sa généralisation Q33 et le couple Q39–Q40. Si une preuve bloque, noter précisément son résultat pour pouvoir l’utiliser dans la suite.

**Notations de travail.** On pose $F_n=\mathbb K_n[X]$, $F_{-1}=\{0\}$ et $e_n=X^n/n!$. La lettre $e_n$ évite de confondre les monômes normalisés de II.B avec les $q_n$ associés à un opérateur quelconque. Un produit d’opérateurs est une composition, celui de droite agissant en premier. Tout au long du problème, $\deg 0=-1$.

## Partie I — Étude d’endomorphismes de $\mathbb K[X]$

Il faut distinguer deux vérifications : l’image est-elle encore un polynôme, et l’application est-elle linéaire ? Pour l’inversibilité, le comportement sur les espaces de degré borné sera plus utile qu’une formule explicite de l’inverse.

**I.A — Translation**

### Q1
> [!INDICATION]
> Composer deux substitutions de la forme proposée. Quel paramètre faut-il choisir pour revenir au polynôme de départ ?

#### Solution

En remplaçant $X$ par $X+a$ dans un polynôme, on obtient encore un polynôme. La substitution se distribue sur les combinaisons linéaires : $E_a$ est donc un endomorphisme. Pour le composer avec $E_b$, suivons l’argument de $p$ :
$$(E_aE_bp)(X)=p((X+a)+b).$$
L’opérateur composé est $E_{a+b}$. En prenant $b=-a$, dans un ordre comme dans l’autre, on obtient $E_0=I$. Ainsi **$E_a$ est inversible, d’inverse $E_{-a}$.**

**I.B — Intégration sur un intervalle translaté**

### Q2
> [!INDICATION]
> Les deux bornes dépendent de $x$, mais on peut utiliser la même primitive pour toutes les valeurs de $x$.

#### Solution

Choisissons une primitive polynomiale $A$ de $p$ ; elle existe en intégrant les monômes. Pour chaque $x$, le théorème fondamental de l’analyse donne
$$(Jp)(x)=A(x+1)-A(x).$$
Le membre de droite est une fonction polynomiale de $x$. Le choix d’une autre constante de primitive ne change pas la différence. Enfin, par linéarité de l’intégrale sur chaque intervalle $[x,x+1]$, $J$ respecte les combinaisons linéaires. **C’est un endomorphisme de $\mathbb R[X]$.**

### Q3
> [!INDICATION]
> Déterminer le premier terme qui ne disparaît pas dans la différence de deux primitives d’un monôme.

> [!INDICATION]
> Pour la surjectivité, fixer d’abord une borne sur le degré du polynôme dont on cherche un antécédent.

#### Solution

Sur le monôme $X^k$, Q2 donne
$$J(X^k)=\frac{(X+1)^{k+1}-X^{k+1}}{k+1}.$$
Le terme de degré $k+1$ disparaît et celui de degré $k$ est $X^k$, y compris pour $k=0$. Si le terme dominant de $p$ est $cX^d$, aucune image des monômes de degré inférieur à $d$ ne peut modifier le terme $cX^d$ de $Jp$. **Le degré est conservé** ; il l’est aussi pour $p=0$.

Ainsi un polynôme non nul n’a jamais pour image zéro, donc $J$ est injectif. Prenons maintenant un polynôme cible de degré au plus $n$. L’espace $\mathbb R_n[X]$ est stable par $J$ et la restriction de $J$ y est injective. En dimension finie, cette restriction est surjective : la cible a un antécédent dans le même espace. C’est vrai pour tout $n$, donc **$J$ est bijectif**.

> [!PIEGE]
> L’injectivité seule ne suffit pas en dimension infinie : la multiplication par $X$ est injective mais n’atteint pas $1$. Ici, c’est la stabilité des espaces de degré borné qui permet le passage par la dimension finie.

**I.C — Opérateur intégral $L$**

### Q4
> [!INDICATION]
> Séparer la justification de l’existence et le calcul. Pour ce dernier, chercher une relation entre deux indices consécutifs.

#### Solution

Sur tout segment de $[0,+\infty[$, l’intégrande est continu. À l’infini, $t^ke^{-t/2}$ est borné, donc $t^ke^{-t}$ est majoré par une constante fois $e^{-t/2}$, qui est intégrable. Cela justifie l’existence de l’intégrale $I_k$.

On calcule d’abord $I_0=1$. Pour $k\geq1$, dérivons $t^k$ dans une intégration par parties :
$$\int_0^R t^ke^{-t}\,dt=-R^ke^{-R}+k\int_0^R t^{k-1}e^{-t}\,dt.$$
La contribution en zéro est nulle car $k\geq1$. Celle en $R$ tend vers zéro. On obtient $I_k=kI_{k-1}$ et donc, par récurrence,
$$\boxed{I_k=k!}$$

### Q5
> [!INDICATION]
> Traiter d’abord un monôme. Quelle variable faut-il intégrer et laquelle doit rester dans le polynôme résultat ?

> [!INDICATION]
> Pour tester l’injectivité, examiner les polynômes de plus petit degré.

#### Solution

Dans l’intégrale de $L(X^m)$, la dérivée évaluée en $x+t$ est $m(x+t)^{m-1}$ si $m\geq1$. Développons en puissances de **$t$**. Chaque terme est absolument intégrable par Q4, même quand $x$ est complexe :
$$L(X^m)=-m\sum_{j=0}^{m-1}\binom{m-1}{j}j!\,X^{m-1-j}.$$
Pour un polynôme quelconque, il n’y a qu’un nombre fini de monômes à traiter ; par linéarité de la dérivation et de l’intégrale, l’image est un polynôme et l’application est linéaire. Cela prouve que **$L$ est un endomorphisme**. La dérivée d’une constante étant nulle, $L1=0$ : **il n’est pas inversible**.

## Partie II — Formule de Taylor pour les endomorphismes shift-invariants de $\mathbb K[X]$

Un opérateur shift-invariant commute à **toutes** les translations. Le point central est qu’on peut alors retrouver $(Tp)(x)$ à partir de valeurs prises en zéro. Pour les séries en $D$, aucun théorème de convergence n’est nécessaire : il suffit de fixer le polynôme sur lequel on agit.

**II.A — Stabilité par translation**

### Q6
> [!INDICATION]
> Pour $J$, rendre les bornes indépendantes de $x$. Pour $L$, comparer les intégrandes avant et après translation.

> [!INDICATION]
> Une fois la commutation vérifiée, la deuxième condition de la définition « delta » se teste sur un seul polynôme.

#### Solution

$I$ commute par définition avec $E_b$. Pour $D$, les deux ordres de composition donnent $p'(X+b)$. Pour $E_a$, la somme des paramètres est la même dans les deux ordres.

Par changement de variable, $(Jp)(x)=\int_0^1p(x+t)\,dt$. Remplacer $x$ par $x+b$ dans cette expression ou remplacer $p$ par $E_bp$ donne la même intégrale. Pour $L$, les deux ordres de composition donnent l’intégrande $-e^{-t}p'(x+b+t)$. Ainsi **tous les opérateurs cités sont shift-invariants** ; pour $J$, la vérification porte sur les translations réelles.

- $IX=X$. L’identité n’est pas delta.
- $DX=1$. La dérivation est delta.
- $E_aX=X+a$. La translation n’est pas delta.
- $JX=X+\tfrac12$. L’opérateur $J$ n’est pas delta.
- $LX=-1$. L’opérateur $L$ est delta.

La définition exige que l’image de $X$ soit une **constante non nulle**. Par exemple, le terme constant de $JX$ est non nul, mais ce polynôme est de degré $1$.

### Q7
> [!INDICATION]
> Vérifier séparément combinaison linéaire, composition et présence de l’identité. Pour les opérateurs delta, tester les opérations à partir de $D$.

#### Solution

Si $S$ et $T$ commutent avec $E_a$, toute combinaison linéaire de $S,T$ commute avec $E_a$ par distributivité. Pour le produit, on déplace $E_a$ successivement à travers les deux facteurs :
$$\begin{aligned}
E_aST&=SE_aT\\
&=STE_a.
\end{aligned}$$
Comme cela vaut pour tout $a$ et que $I$ a aussi la propriété, on obtient une **sous-algèbre unitaire de $\mathcal L(\mathbb K[X])$**.

Les opérateurs $D$ et $-D$ sont tous deux delta, mais leur somme n’envoie pas $X$ sur une constante non nulle. D’autre part $D$ composé avec lui-même envoie $X$ sur zéro. **Aucune des deux stabilités n’est vérifiée pour les opérateurs delta.**

**II.B — Développement en puissances de $D$**

### Q8
> [!INDICATION]
> Fixer $p$ avant de regarder la somme. Que deviennent ses dérivées d’ordre élevé ?

#### Solution

Pour un polynôme de degré $d\geq0$, toute dérivée d’ordre strictement supérieur à $d$ est nulle. La somme écrite jusqu’à l’infini a donc la même valeur que $\sum_{k=0}^d a_kD^kp$. Si $p=0$, elle vaut zéro. Dans les deux cas, **le résultat est un polynôme**.

> [!METHODE]
> La troncature dépend de l’entrée. On ne prétend pas que $D^k$ est l’opérateur nul à partir d’un rang fixé : $D^k(X^k)=k!$ pour tout $k$.

### Q9
> [!INDICATION]
> Pour une combinaison linéaire de deux polynômes, choisir un même espace de degré borné contenant les deux.

#### Solution

Sur $F_n$, les termes au-delà de $n$ ne servent jamais. L’opérateur est donc donné sur cet espace par une somme finie d’applications linéaires, à valeurs dans $F_n$. Comme deux polynômes quelconques appartiennent à un même $F_n$, la linéarité est valable sur tout $\mathbb K[X]$.

Pour la commutation, $E_a$ préserve $F_n$ et chaque $D^k$ commute avec $E_a$ par Q6. La somme finie vérifie donc la même relation sur $F_n$. En faisant varier $n$, on obtient que **$\sum_{k\geq0}a_kD^k$ est shift-invariant**.

### Q10
> [!INDICATION]
> Chercher un polynôme test et un point d’évaluation qui éliminent tous les coefficients sauf celui d’un rang donné.

#### Solution

Fixons $m$ et appliquons les deux sommes au monôme normalisé $e_m=X^m/m!$. Pour $k<m$, $D^ke_m$ est encore un monôme de degré positif, donc sa valeur en zéro est nulle. Pour $k>m$, le polynôme dérivé est nul. Pour $k=m$, il vaut $1$.

On évalue donc l’égalité en zéro et on lit **$a_m=b_m$**. Comme $m$ est arbitraire, la représentation en puissances de $D$, quand elle existe, est unique.

### Q11
> [!INDICATION]
> Évaluer en zéro après une translation permet de lire la valeur d’un polynôme en n’importe quel point.

> [!INDICATION]
> Travailler sur $e_m$. Développer son translaté par le binôme avant d’appliquer $T$.

#### Solution

Si $T$ commute aux translations, on connaît la valeur en $x$ de $Te_m$ en calculant la valeur en zéro de $TE_xe_m$. Le binôme, avec la normalisation par $m!$, prend la forme
$$E_xe_m=\sum_{k=0}^m e_{m-k}(x)e_k.$$
Ici $e_{m-k}(x)$ est un **scalaire**, donc il peut sortir de $T$. On obtient
$$\begin{aligned}
(Te_m)(x)&=(E_xTe_m)(0)\\
&=(TE_xe_m)(0)\\
&=\sum_{k=0}^m(Te_k)(0)e_{m-k}(x).
\end{aligned}$$
Or précisément $e_{m-k}=D^ke_m$. Le calcul dit que $T$ et la série proposée ont la même action sur $e_m$. Les monômes normalisés formant une base, on obtient l’égalité des opérateurs. Dans l’autre sens, Q9 assure la shift-invariance de toute série ainsi construite. Finalement,
$$\boxed{T\text{ shift-invariant}\ \Longleftrightarrow\ T=\sum_{k\geq0}(Te_k)(0)D^k}$$

> [!METHODE]
> Retenir le passage $(Tp)(x)=(TE_xp)(0)$. Il sépare le point d’évaluation $x$, porté par la translation, des coefficients de l’opérateur, lus à l’origine. On le réutilisera en Q33 dans une autre base.

### Q12
> [!INDICATION]
> Sur un espace de degré borné, de quel opérateur unique les deux restrictions sont-elles des polynômes ?

#### Solution

Fixons $n$. Par Q11, les deux endomorphismes préservent $F_n$ et, d’après Q8, leurs restrictions y sont des polynômes en $D_{|F_n}$. Les puissances d’un même endomorphisme commutent : par distributivité, il en va de même de ces deux polynômes.

Tout $p$ appartient à un $F_n$, donc **les opérateurs commutent sur tout $\mathbb K[X]$**. Cette preuve n’a pas à intervertir deux sommes infinies.

**II.C — Applications**

### Q13
> [!INDICATION]
> Dans la caractérisation de Q11, calculer le coefficient associé à la translation en revenant à la définition de $e_k$.

#### Solution

Q6 permet d’appliquer Q11 à $E_a$. Translater $e_k$ puis évaluer en zéro revient à évaluer $e_k$ en $a$. Le coefficient de $D^k$ est donc $a^k/k!$. En appliquant l’opérateur à $p$, on s’arrête à son degré :
$$\boxed{p(X+a)=\sum_{k=0}^{\deg p}\frac{a^k}{k!}p^{(k)}(X)}$$
C’est la **formule de Taylor polynomiale**, écrite au point $X$ avec accroissement $a$. Il n’y a pas de reste.

### Q14
> [!INDICATION]
> Garder la même formule d’opérateur ; cette fois le coefficient se calcule par une intégrale sur un intervalle fixe.

#### Solution

Si $\mathbb K=\mathbb C$, on prolonge $J$ par $Jp=\int_0^1 p(X+t)\,dt$, en intégrant coefficient par coefficient. Le calcul de Q6 montre que ce prolongement commute aussi avec les translations complexes.

Pour $J$, le point de départ de l’intervalle d’intégration est zéro lors du calcul des coefficients. On trouve
$$\begin{aligned}
(Je_k)(0)&=\int_0^1\frac{t^k}{k!}\,dt\\
&=\frac{1}{(k+1)!}.
\end{aligned}$$
La caractérisation Q11 donne alors, pour tout $p\in\mathbb K[X]$,
$$\boxed{Jp=\sum_{k\geq0}\frac{p^{(k)}}{(k+1)!}}$$
Le terme d’ordre zéro est $p$. Si $p\neq0$, les termes d’ordre positif non nuls ont tous un degré inférieur à celui de $p$. On retrouve ainsi la conservation du terme dominant de Q3.

### Q15
> [!INDICATION]
> Se servir de l’identité de la somme géométrique sur chaque $F_n$, où une puissance assez élevée de $D$ est nulle.

> [!INDICATION]
> Pour identifier $L$, calculer séparément son coefficient d’indice zéro et ceux d’indice positif à l’aide de Q4.

#### Solution

Posons $S=\sum_{k\geq0}D^k$. Sur $F_n$ on peut arrêter la somme à $n$. Son produit par $I-D$, dans les deux ordres, donne $I-D^{n+1}$ et le dernier terme est nul sur $F_n$. Ainsi $S$ est l’inverse de $I-D$ sur tout l’espace. En particulier,
$$(D-I)^{-1}=-S.$$

Pour $k\geq1$, la dérivée de $e_k$ est $e_{k-1}$. Q4 donne donc
$$(Le_k)(0)=-\int_0^\infty e^{-t}\frac{t^{k-1}}{(k-1)!}\,dt=-1.$$
Le coefficient d’indice zéro est nul car $L1=0$. La formule Q11 donne $L=-\sum_{k\geq1}D^k$. C’est $-DS$, soit
$$\boxed{L=D(D-I)^{-1}}$$
En séparant $D$ en $D-I$ et $I$ dans ce produit, on obtient aussi
$$\boxed{L=I+(D-I)^{-1}}$$

> [!PIEGE]
> L’inverse de $D-I$ a un signe moins devant la somme géométrique. On peut le vérifier sur $1$ : l’inverse doit envoyer $1$ sur $-1$.

**II.D — Degré et inversibilité**

### Q16
> [!INDICATION]
> Dans le développement en dérivées, chercher le terme qui laisse subsister le degré le plus élevé.

#### Solution

Par Q11, écrivons $T=\sum a_kD^k$. L’opérateur n’est pas nul, donc au moins un coefficient est non nul. Notons $m$ l’indice du premier.

Si $p$ est de degré $d\geq m$, $a_mD^mp$ a degré $d-m$ avec un coefficient dominant non nul, car on travaille sur $\mathbb R$ ou $\mathbb C$. Les dérivées suivantes ont un degré inférieur ou sont nulles. Le premier terme non nul ne peut donc pas être compensé. Si $d<m$, toutes les dérivées présentes sont nulles. Le même résultat vaut pour $p=0$.

Avec $n(T)=m$, les deux cas s’écrivent en une seule formule :
$$\boxed{\deg(Tp)=\max\{-1,\deg p-n(T)\}}$$

### Q17
> [!INDICATION]
> Traduire « appartenir au noyau » en utilisant la convention de degré de l’énoncé.

#### Solution

L’égalité $Tp=0$ équivaut à $\deg(Tp)=-1$. Par Q16, cela revient à $\deg p-n(T)\leq-1$, soit $\deg p<n(T)$. Pour $n(T)\geq1$, le noyau est donc exactement l’espace des polynômes de degré au plus $n(T)-1$. Pour $n(T)=0$, seul le polynôme nul convient. Dans notre notation,
$$\boxed{\ker T=F_{n(T)-1}}$$

### Q18
> [!INDICATION]
> Relier l’image de $1$ au premier coefficient de la série. Pour revenir à l’inversibilité, reprendre l’argument de Q3.

#### Solution

**De (1) à (2).** Un endomorphisme bijectif ne peut annuler le polynôme non nul $1$.

**De (2) à (3).** Sur $1$, toutes les dérivées d’ordre positif disparaissent. Donc $T1=a_0$. Si ce scalaire est non nul, $n(T)=0$ et la formule de Q16 est exactement la conservation du degré.

**De (3) à (1).** Si $T$ conserve le degré, il n’annule aucun polynôme non nul et laisse stable chaque $F_n$. Sur $F_n$, sa restriction est un endomorphisme injectif d’un espace de dimension $n+1$, donc une bijection. Tout polynôme cible a ainsi un antécédent. Cela termine le cycle d’implications.

> [!METHODE]
> Pour un opérateur shift-invariant, le test d’inversibilité se réduit désormais au calcul de $T1$. Il évite de construire l’inverse, notamment dans les dernières questions.

### Q19
> [!INDICATION]
> Partir de la relation de commutation de $T$ avec une translation et multiplier du bon côté par l’inverse.

#### Solution

Pour tout $a$, on a $TE_a=E_aT$. En multipliant à gauche par $T^{-1}$ puis à droite par $T^{-1}$, on trouve
$$E_aT^{-1}=T^{-1}E_a.$$
C’est la propriété requise pour toute translation, donc **$T^{-1}$ est shift-invariant**.

**II.E — Opérateurs delta**

### Q20
> [!INDICATION]
> Appliquer le développement de Q11 à un polynôme de degré un. Combien de termes peuvent intervenir ?

#### Solution

L’opérateur est shift-invariant, donc il se développe d’une manière unique sous la forme $\sum_{k\geq0}\alpha_kD^k$. Sur $X$, seuls les deux premiers termes agissent :
$$TX=\alpha_0X+\alpha_1.$$
Pour que ce polynôme soit constant, son coefficient de $X$ doit s’annuler. La constante restante doit être non nulle. On a donc
$$\boxed{T=\sum_{k\geq1}\alpha_kD^k,\qquad \alpha_1=TX\neq0}$$
avec $\alpha_0=0$. En particulier, un opérateur delta annule les constantes.

### Q21
> [!INDICATION]
> Retirer un facteur $D$ dans la série de Q20. Tester le facteur obtenu sur $1$.

> [!INDICATION]
> Pour l’unicité, comparer des coefficients plutôt que de simplifier une égalité de compositions par $D$.

#### Solution

Pour écrire $T=DU$, posons
$$U=\sum_{j\geq0}\alpha_{j+1}D^j.$$
Par Q9, c’est un endomorphisme shift-invariant. Son application à $1$ donne $\alpha_1$, non nul. Q18 assure son inversibilité.

Pour chaque polynôme $p$, la somme définissant $Up$ est finie. On peut donc appliquer $D$ à chacun de ses termes, puis réindexer la somme pour retrouver $Tp$. Cela donne $DU=T$.

Si un autre facteur shift-invariant $V$ a des coefficients $v_j$, le même calcul sur chaque polynôme montre que le coefficient de $D^{j+1}$ dans $DV$ est $v_j$. Q10 impose alors $v_j=\alpha_{j+1}$ à chaque rang. Cela prouve l’unicité.

Pour $D$ lui-même, le facteur est **$I$**. Pour $L$, Q15 fournit **$(D-I)^{-1}$**, shift-invariant par Q19.

> [!PIEGE]
> De $DU=DV$ on ne déduit pas $U=V$ par injectivité de $D$ : $D$ n’est pas injectif. C’est la structure des facteurs shift-invariants qui donne ici l’unicité.

### Q22
> [!INDICATION]
> Utiliser le premier coefficient non nul repéré en Q20. Pour le spectre, examiner aussi l’inversibilité de l’opérateur décalé d’un scalaire non nul.

#### Solution

Le premier indice non nul vaut $1$. Q16 donne, pour $p\neq0$,
$$\boxed{\deg(Tp)=\deg p-1}$$
Si $p$ est une constante non nulle, le résultat $-1$ signifie précisément $Tp=0$. Pour tout degré positif, l’image n’est pas nulle. Ainsi **$\ker T=\mathbb K$**, l’espace des constantes.

Zéro est une valeur propre, de vecteur propre $1$. Pour $\lambda\neq0$, l’opérateur $T-\lambda I$ reste shift-invariant et son image de $1$ est $-\lambda$. Q18 assure qu’il est bijectif. Ainsi **le spectre est $\{0\}$**, même si on définit le spectre, en dimension infinie, par le défaut d’inversibilité et non simplement par l’existence d’un vecteur propre.

### Q23
> [!INDICATION]
> Itérer la baisse du degré sur $F_n$. Que peut être la diagonale d’une matrice à la fois diagonale et nilpotente ?

#### Solution

Par Q22, $T$ préserve $F_n$, ce qui justifie de voir sa restriction $T_n$ comme un endomorphisme de $F_n$. Après $n+1$ applications, tout polynôme de cet espace est annulé. Donc $T_n$ est nilpotent.

Un endomorphisme nilpotent n’a aucune valeur propre non nulle. S’il est diagonalisable, sa matrice dans une base de diagonalisation est alors la matrice nulle. Pour $n\geq1$, ce n’est pas possible ici : $X$ appartient à $F_n$ et a une image non nulle. En revanche $T_0$ est l’endomorphisme nul de la droite des constantes. **La réponse est oui pour $n=0$ et non pour $n\geq1$.**

### Q24
> [!INDICATION]
> Pour passer d’une inclusion de l’image dans un espace à une égalité, comparer les dimensions avec le théorème du rang.

#### Solution

La baisse du degré implique $\operatorname{Im}T_n\subset F_{n-1}$. Le noyau de la restriction est exactement la droite des constantes. Sur un espace de dimension $n+1$, le théorème du rang donne donc un rang égal à $n$. Or $F_{n-1}$ est de dimension $n$, avec $F_{-1}=\{0\}$ dans le cas $n=0$. L’inclusion est une égalité :
$$\boxed{\operatorname{Im}T_n=F_{n-1}}$$
Pour atteindre un polynôme de degré $m$, travaillons dans l’espace de départ $F_{m+1}$. L’égalité précédente garantit un antécédent. **$T$ est surjectif sur $\mathbb K[X]$**, alors que sa restriction à chaque $F_n$ n’est pas surjective sur $F_n$.

## Partie III — Suite de polynômes associée à un endomorphisme delta

La suite cherchée doit reproduire la relation $De_n=e_{n-1}$ pour $n\geq1$. Le point de normalisation $0$ a deux fonctions : choisir un antécédent parmi une infinité en Q25, puis extraire les coordonnées d’un polynôme en Q32.

**III.A — Construction et identité d’addition**

### Q25
> [!INDICATION]
> Construire les polynômes dans l’ordre des indices, en cherchant un antécédent du dernier polynôme construit.

> [!INDICATION]
> De quelle liberté dispose-t-on sur cet antécédent ? Utiliser la condition à l’origine pour la supprimer.

#### Solution

On part de $q_0=1$. Si $q_{n-1}$ est construit et de degré $n-1$, la surjectivité de $Q$ fournit $h$ tel que $Qh=q_{n-1}$. Comme l’image a exactement degré $n-1$, Q22 impose $\deg h=n$. Tous les antécédents de $q_{n-1}$ sont les $h+c$ avec $c\in\mathbb K$, car le noyau de $Q$ est l’espace des constantes.

Il y a donc un seul antécédent nul à l’origine : $q_n=h-h(0)$. Il reste de degré $n$ puisque $n\geq1$. **L’existence et l’unicité sont prouvées à chaque étape**, donc pour la suite entière.

### Q26
> [!INDICATION]
> Fixer $y$ et considérer les deux membres comme des polynômes en $X$. Comparer leurs images par $Q$.

> [!INDICATION]
> Si deux polynômes ont même image, quelle vérification ponctuelle suffit pour les identifier ?

#### Solution

Pour $y$ fixé, appelons $H_n$ la différence des deux membres :
$$H_n=E_yq_n-\sum_{k=0}^n q_{n-k}(y)q_k.$$
Au rang zéro, les deux membres valent $1$. Pour $n\geq1$, $Q$ traverse la translation dans le premier terme. Dans la somme, il annule $q_0$ et remplace $q_k$ par $q_{k-1}$ pour les autres indices. On a donc
$$\begin{aligned}
QH_n&=E_yq_{n-1}-\sum_{k=1}^n q_{n-k}(y)q_{k-1}\\
&=H_{n-1}.
\end{aligned}$$
Si l’identité est vraie au rang $n-1$, alors $H_n$ appartient au noyau de $Q$, donc est constant. En zéro, il vaut $q_n(y)-q_n(y)$ car seul le terme $k=0$ de la somme subsiste. Cette constante est nulle. Par récurrence, pour tout $x,y$,
$$\boxed{q_n(x+y)=\sum_{k=0}^n q_k(x)q_{n-k}(y)}$$

### Q27
> [!INDICATION]
> Retrouver d’abord les normalisations qui ne figurent pas dans les hypothèses : regarder le rang zéro, puis poser $y=0$.

> [!INDICATION]
> Une famille de degrés successifs permet de définir un endomorphisme par ses valeurs sur cette famille. Vérifier ensuite la commutation sur les mêmes polynômes.

#### Solution

**Normalisations.** Le polynôme $q_0$ est une constante non nulle et l’égalité d’addition au rang zéro donne $q_0=q_0^2$. Donc $q_0=1$. Les degrés successifs rendent $(q_0,\ldots,q_n)$ libre ; son cardinal montre que c’est une base de $F_n$. Pour $n\geq1$, posons $y=0$ :
$$q_n=\sum_{k=0}^n q_{n-k}(0)q_k.$$
Le coefficient de $q_0$ au membre de gauche est nul. Celui de droite vaut $q_n(0)$. On a ainsi retrouvé la condition à l’origine à tous les rangs positifs.

**Construction.** Les bases précédentes donnent une base de tout $\mathbb K[X]$. Définissons $Qq_0=0$ et $Qq_n=q_{n-1}$ pour $n\geq1$, puis prolongeons par linéarité. Pour $a$ fixé, la formule d’addition donne
$$\begin{aligned}
QE_aq_n&=\sum_{k=1}^n q_{n-k}(a)q_{k-1}\\
&=E_aq_{n-1}\\
&=E_aQq_n .
\end{aligned}$$
Au rang zéro, les deux images sont nulles. Les opérateurs commutent donc sur la base entière. Enfin $q_1=cX$ avec $c\neq0$, d’où $QX=1/c$ : **$Q$ est delta**. Toutes les conditions de suite associée sont vérifiées.

**Unicité.** Un opérateur delta doit annuler $1$. Ses valeurs sur les $q_n$ d’indice positif sont prescrites par la relation de descente. Il est donc entièrement déterminé.

**III.C — Matrice dans la base associée**

### Q28
> [!INDICATION]
> Dans une relation linéaire, examiner le polynôme du plus grand indice affecté d’un coefficient non nul.

#### Solution

Si $j$ est le plus grand indice de coefficient non nul dans une combinaison des $q_0,\ldots,q_n$, le terme en $X^j$ de cette combinaison vient uniquement de $q_j$. Il ne peut s’annuler. On a prouvé la liberté. Les $n+1$ polynômes appartiennent à $F_n$, de dimension $n+1$ ; **ils en constituent une base**.

### Q29
> [!INDICATION]
> La colonne d’une matrice représente l’image d’un vecteur de base. Dessiner mentalement les deux premières colonnes avant de placer les autres.

#### Solution

Indexons les lignes et les colonnes de $0$ à $n$. La première colonne est nulle car $Qq_0=0$. Pour $j\geq1$, l’image du vecteur d’indice $j$ est le vecteur d’indice $j-1$ : l’entrée $1$ est à la ligne $j-1$, donc **au-dessus** de la diagonale. La matrice de taille $n+1$ est
$$B=\begin{pmatrix}
0&1&&0\\
 &\ddots&\ddots&\\
 &&\ddots&1\\
0&&&0
\end{pmatrix}.$$
Pour $n=0$ on lit simplement $B=\begin{pmatrix}0\end{pmatrix}$. La trace, somme des entrées diagonales, vaut zéro. Comme $B$ est triangulaire, le déterminant est aussi nul. La diagonale de $ZI-B$ étant remplie de $Z$, on trouve
$$\boxed{\chi_{Q_n}(Z)=Z^{n+1}}$$

**III.D — Deux exemples**

### Q30
> [!INDICATION]
> Pour vérifier une suite proposée, tester les conditions initiales et la relation entre deux indices consécutifs.

#### Solution

Pour $e_n=X^n/n!$, le degré vaut $n$, le premier polynôme est $1$ et les suivants s’annulent en zéro. Si $n\geq1$, le facteur $n$ provenant de la dérivation transforme $1/n!$ en $1/(n-1)!$. Ainsi $De_n=e_{n-1}$. Comme $D$ est delta, Q25 identifie sa suite :
$$\boxed{q_n=X^n/n!}$$

### Q31
> [!INDICATION]
> Écrire côte à côte les produits évalués en $X+1$ et en $X$. Ne pas les développer : repérer les facteurs communs.

#### Solution

$\Delta=E_1-I$ est shift-invariant et $\Delta X=1$. C’est donc bien un opérateur delta. Notons $h_0=1$ et $h_n=X(X-1)\cdots(X-n+1)/n!$ pour $n\geq1$. Le degré et la valeur en zéro sont immédiats.

Les numérateurs de $h_n(X+1)$ et $h_n(X)$ ont les $n-1$ facteurs de $X$ à $X-n+2$ en commun. Le facteur restant passe de $X-n+1$ à $X+1$. Leur différence vaut donc
$$\begin{aligned}
\Delta h_n&=\frac{\prod_{j=0}^{n-2}(X-j)}{n!}\big[(X+1)-(X-n+1)\big]\\
&=\frac{\prod_{j=0}^{n-2}(X-j)}{(n-1)!}.
\end{aligned}$$
C’est $h_{n-1}$, même pour $n=1$ par convention du produit vide. Par unicité, **$q_n=h_n$ pour tout $n$**.

**III.E — Formule de Taylor généralisée**

### Q32
> [!INDICATION]
> Décomposer $p$ dans la base associée. Pour lire un coefficient précis, chercher l’effet d’une puissance de $Q$ suivie de l’évaluation en zéro.

#### Solution

L’opérateur $Q$ abaisse le degré d’une unité tant que le polynôme n’est pas nul. Pour un polynôme de degré $d$, on peut donc tronquer la somme au rang $d$, et pour le polynôme nul le résultat est nul.

Par Q28, écrivons maintenant $p=\sum_{j=0}^d c_jq_j$. Fixons $k\in\{0,\ldots,d\}$. Si $j<k$, $Q^kq_j=0$. Si $j\geq k$, on a $Q^kq_j=q_{j-k}$.

Dans ce dernier cas, sa valeur en zéro est $1$ si $j=k$, et $0$ si $j>k$. L’évaluation de $Q^kp$ en zéro extrait donc exactement $c_k$. On obtient
$$\boxed{p=\sum_{k\geq0}(Q^kp)(0)q_k}$$

> [!METHODE]
> Pour obtenir des coordonnées sans résoudre de système, chercher des formes linéaires qui valent $1$ sur un vecteur de base et $0$ sur tous les autres. Ici, ce sont les applications $p\mapsto(Q^kp)(0)$.

### Q33
> [!INDICATION]
> Q32 donne une décomposition d’un polynôme à l’origine. Comment choisir ce polynôme pour calculer ensuite $(Tp)(x)$ ?

> [!INDICATION]
> Utiliser la commutation aux translations à deux endroits : d’abord pour $T$, puis pour les puissances de $Q$.

#### Solution

Fixons $x$ et appliquons Q32 non à $p$, mais à son translaté $E_xp$. Dans la décomposition ainsi obtenue, le coefficient de $q_k$ est $(Q^kE_xp)(0)$. Comme $Q$ commute avec $E_x$, ce coefficient n’est autre que $(Q^kp)(x)$.

Appliquons maintenant $T$ à la décomposition puis évaluons en zéro. Par shift-invariance de $T$,
$$\begin{aligned}
(Tp)(x)&=(TE_xp)(0)\\
&=\sum_{k\geq0}(Q^kp)(x)(Tq_k)(0).
\end{aligned}$$
L’égalité est vraie pour tout point $x$ et pour toute entrée $p$. C’est l’identité d’opérateurs
$$\boxed{T=\sum_{k\geq0}(Tq_k)(0)Q^k}$$
Pour $Q=D$, Q30 redonne les monômes normalisés : on retrouve exactement Q11.

**III.F — Dérivation numérique**

### Q34
> [!INDICATION]
> Choisir dans Q33 l’opérateur à développer et l’opérateur delta dont les puissances produisent des translations entières.

> [!INDICATION]
> Pour le coefficient, dériver à l’origine le produit de Q31 : un seul terme de la dérivation du produit y survit.

#### Solution

Développons $T=D$ en puissances de $Q=\Delta$. Le coefficient d’indice zéro est $D(1)=0$. Pour $k\geq1$, dans $X(X-1)\cdots(X-k+1)$, c’est le facteur $X$ qu’il faut dériver pour obtenir un terme non nul à l’origine. D’où
$$q_k'(0)=\frac{(-1)(-2)\cdots(-(k-1))}{k!}=\frac{(-1)^{k-1}}{k}.$$
Pour développer $\Delta^k$, on applique le binôme à $E_1-I$ et on utilise $E_1^j=E_j$ :
$$\Delta^k=\sum_{j=0}^k(-1)^{k-j}\binom{k}{j}E_j.$$
Le produit des deux signes vaut $(-1)^{j+1}$. Appliquée à un polynôme de degré $d\geq1$, la formule Q33 s’arrête à $k=d$. Elle donne
$$\boxed{p'(X)=\sum_{k=1}^{d}\frac1k\sum_{j=0}^k(-1)^{j+1}\binom{k}{j}p(X+j)}$$

> [!PIEGE]
> Il s’agit d’une égalité exacte, pas d’une approximation par accroissements finis. Par exemple, pour $p=X$, seul $k=1$ subsiste et la différence donne bien $1$.

## Partie IV — Un peu de calcul ombral

Dans cette partie, $T'$ ne désigne pas la dérivée ordinaire d’un polynôme. C’est le commutateur $TM-MT$, où $M$ multiplie par $X$. En revanche, $\ell_n'$ désigne bien la dérivée du polynôme $\ell_n$. Distinguer les deux notations est essentiel en Q41.

**IV.A — Dérivée de Pincherle**

### Q35
> [!INDICATION]
> Calculer d’abord le défaut de commutation entre $D^k$ et la multiplication par $X$ avec la formule de Leibniz.

#### Solution

Pour $k\geq1$, dérivons $k$ fois le produit $Xp$. Les termes où deux dérivations ou davantage portent sur $X$ sont nuls. Il reste
$$D^k(Xp)=XD^kp+kD^{k-1}p.$$
Le terme $XD^kp$ disparaît dans la différence définissant la dérivée de Pincherle. Pour $k=0$, la différence est entièrement nulle. On multiplie par $a_k$ puis on somme ; pour $p$ fixé, même la somme appliquée à $Xp$ est finie. On trouve
$$\boxed{T'=\sum_{k\geq1}ka_kD^{k-1}}$$
L’effet sur la série en $D$ est donc celui de la dérivation usuelle sur les puissances d’une variable.

### Q36
> [!INDICATION]
> Enchaîner la caractérisation des opérateurs shift-invariants et le calcul précédent.

#### Solution

Si $T$ est shift-invariant, Q11 l’écrit comme une série en $D$. Q35 écrit alors $T'$ sous la même forme, avec de nouveaux coefficients. Or le sens direct utile ici est celui de Q9 : toute telle série commute aux translations. Donc **$T'$ est shift-invariant**.

### Q37
> [!INDICATION]
> La shift-invariance étant acquise, utiliser le test d’inversibilité le plus court de la partie II.

#### Solution

Q36 s’applique à $T$, qui est delta, donc shift-invariant. Pour utiliser Q18 sur $T'$, calculons
$$T'1=TX-XT1.$$
Le second terme est nul, tandis que $TX$ est une constante non nulle par définition. Ainsi $T'1\neq0$. **$T'$ est à la fois shift-invariant et inversible**.

### Q38
> [!INDICATION]
> Dans le commutateur du produit, ajouter puis retrancher un terme où la multiplication par $X$ est située entre $S$ et $T$.

#### Solution

En notant toujours $M(p)=Xp$, développons avec l’ordre des facteurs indiqué :
$$\begin{aligned}
(ST)'&=STM-MST\\
&=STM-SMT+SMT-MST\\
&=S(TM-MT)+(SM-MS)T.
\end{aligned}$$
On reconnaît
$$\boxed{(ST)'=S'T+ST'}$$
La preuve n’utilise **aucune commutation de $S$ et $T$**. Elle est donc valable pour les deux endomorphismes quelconques de la question.

**IV.B — Formules pour la suite associée**

### Q39
> [!INDICATION]
> Dériver d’abord $Q=DU$ au sens de Pincherle. Identifier les facteurs qui commutent avant de les regrouper.

> [!INDICATION]
> Pour faire apparaître la multiplication par $X$ à gauche, calculer la dérivée de Pincherle de $U^{-n}$ à partir de $U^nU^{-n}$.

#### Solution

Puisque $D(Xp)-XDp=p$, on a $D'=I$. La règle du produit donne ainsi
$$Q'=U+DU'.$$
D’après Q19 et Q36, $U^{-1}$ et $U'$ sont shift-invariants. Ils commutent donc entre eux ainsi qu’avec $D$ et $U$ par Q12. Dans ces conditions, la règle du produit répétée donne $(U^n)'=nU^{n-1}U'$. Dérivons ensuite l’identité $U^nU^{-n}=I$ :
$$\begin{aligned}
0&=(U^n)'U^{-n}+U^n(U^{-n})',\\
(U^{-n})'&=-nU^{-n-1}U'.
\end{aligned}$$

Appliquons $Q'U^{-n-1}$ à $X^n$. Le terme venant de $U$ donne $U^{-n}(X^n)$. Dans celui qui vient de $DU'$, faisons passer $D$ à droite pour dériver le monôme :
$$\begin{aligned}
Q'U^{-n-1}(X^n)&=U^{-n}(X^n)+nU^{-n-1}U'(X^{n-1})\\
&=U^{-n}(X^n)-(U^{-n})'(X^{n-1}).
\end{aligned}$$
Par définition, $(U^{-n})'(X^{n-1})$ est la différence entre $U^{-n}(X^n)$ et $X\,U^{-n}(X^{n-1})$. D’où l’identité cherchée :
$$\boxed{Q'U^{-n-1}(X^n)=X\,U^{-n}(X^{n-1})}$$

> [!PIEGE]
> La commutativité de Q12 autorise à déplacer $D$, mais pas à déplacer la multiplication par $X$. C’est précisément le terme $(U^{-n})'$ qui corrige ce dernier déplacement.

### Q40
> [!INDICATION]
> Plutôt que de transformer directement $q_n$, fabriquer une suite candidate avec le membre de gauche de Q39, normalisé par une factorielle.

> [!INDICATION]
> Utiliser les deux écritures de Q39 pour deux tâches différentes : vérifier la valeur à l’origine et calculer l’image par $Q$. Traiter l’indice zéro à part.

#### Solution

Posons, y compris pour $n=0$,
$$b_n=\frac{1}{n!}Q'U^{-n-1}(X^n).$$
Vérifions qu’il s’agit de la suite associée.

- **Au rang zéro**, $Q'U^{-1}=I+DU'U^{-1}$. Le dernier terme s’annule sur $1$, car $D$ peut être placé à droite. Donc $b_0=1$.
- **Degré et valeur en zéro.** Le produit $Q'U^{-n-1}$ est shift-invariant et inversible par Q19 et Q37 ; il conserve le degré par Q18. Ainsi $b_n$ est de degré $n$. Pour $n\geq1$, le membre de droite de Q39 est divisible par $X$, donc $b_n(0)=0$.
- **Descente.** Dans $Qb_n$, remplaçons $Q$ par $DU$ et regroupons les facteurs shift-invariants. Pour $n\geq1$,
$$\begin{aligned}
Qb_n&=\frac{1}{n!}Q'U^{-n}D(X^n)\\
&=\frac{1}{(n-1)!}Q'U^{-n}(X^{n-1})\\
&=b_{n-1}.
\end{aligned}$$

L’unicité de Q25 permet maintenant de conclure $b_n=q_n$. Q39 donne la **formule explicite en $U$**
$$\boxed{n!q_n=X\,U^{-n}(X^{n-1})\quad(n\geq1)}$$
Pour la seconde identité, utilisons $q_{n-1}=b_{n-1}$ **dans sa définition**, qui comporte le facteur $Q'$. En lui appliquant $(Q')^{-1}$, il reste $U^{-n}(X^{n-1})/(n-1)!$. La formule précédente devient
$$\boxed{nq_n=X\,(Q')^{-1}(q_{n-1})\quad(n\geq1)}$$

**IV.C — Polynômes associés à $L$**

### Q41
> [!INDICATION]
> Pour la première relation, partir de $L\ell_n=\ell_{n-1}$ et éliminer l’inverse présent dans $L$.

> [!INDICATION]
> Les deux formules de Q40 ont des rôles distincts : l’une permet de développer un binôme d’opérateurs, l’autre fait intervenir $L'$ et fournit une relation différentielle.

#### Solution

**Relation entre deux indices.** Par Q15, $(D-I)L=D$. Appliquons cette identité à $\ell_n$ pour $n\geq1$. On obtient $D\ell_n=(D-I)\ell_{n-1}$, autrement dit
$$\boxed{\ell_n'=\ell_{n-1}'-\ell_{n-1}}$$

**Équation différentielle.** Il faut calculer la dérivée de Pincherle de $L$. On sait que $L=I+(D-I)^{-1}$. Pour $A=D-I$, on a $A'=I$. La règle du produit appliquée à $AA^{-1}=I$ donne $(A^{-1})'=-A^{-1}A'A^{-1}$. Par conséquent
$$L'=-(D-I)^{-2}.$$
La seconde formule de Q40 fait donc intervenir $(L')^{-1}=-(D-I)^2$. Utilisons ensuite la première relation de cette question :
$$\begin{aligned}
n\ell_n&=-X(D-I)^2\ell_{n-1}\\
&=-X(D-I)D\ell_n\\
&=-X\ell_n''+X\ell_n'.
\end{aligned}$$
L’équation voulue s’écrit
$$\boxed{X\ell_n''-X\ell_n'+n\ell_n=0}$$

**Coefficients.** Pour $L$, le facteur $U$ est $(D-I)^{-1}$. La première formule de Q40 donne
$$n!\ell_n=X(D-I)^n(X^{n-1}).$$
Le terme qui dérive $j$ fois porte le signe $(-1)^{n-j}$ ; il est nul pour $j=n$. Posons $k=n-j$ pour les termes restants. Après la multiplication extérieure par $X$, le degré est $k$. Après division par $n!$, le coefficient correspondant est
$$\frac{(-1)^k}{n(k-1)!}\binom nk.$$
Comme $\binom nk/n=\binom{n-1}{k-1}/k$, la somme devient
$$\boxed{\ell_n(X)=\sum_{k=1}^n(-1)^k\binom{n-1}{k-1}\frac{X^k}{k!}}$$

> [!METHODE]
> Un contrôle rapide est fourni par $\ell_1=-X$ : on a bien $L\ell_1=1$ puisque $LX=-1$. Il permet de détecter un signe global erroné avant la duplication.

**IV.D — Conjugaison à la dérivation**

### Q42
> [!INDICATION]
> Reconnaître les deux bases qui interviennent. En dimension infinie aussi, un polynôme n’utilise qu’un nombre fini de vecteurs de base.

#### Solution

D’après Q28, tout polynôme se décompose de façon unique en une combinaison linéaire finie des $q_n$. Prescrire $Tq_n=e_n$ définit donc un unique endomorphisme, en appliquant la prescription à chaque terme de la décomposition. Les $e_n$ forment eux aussi une base. La prescription inverse, qui envoie $e_n$ sur $q_n$, définit l’inverse des deux côtés. **L’endomorphisme obtenu est un automorphisme.**

### Q43
> [!INDICATION]
> Sur quelle base l’application de $T^{-1}$ est-elle connue sans aucun calcul ?

#### Solution

Évaluons $TQT^{-1}$ sur $e_n$. Pour $n\geq1$, $T^{-1}$ rend $q_n$, puis $Q$ rend $q_{n-1}$ et $T$ rend $e_{n-1}$. Ce dernier polynôme est $De_n$. Pour $n=0$, $Q$ annule $q_0$ comme $D$ annule $e_0$. Les deux endomorphismes coïncident donc sur une base :
$$\boxed{D=TQT^{-1}}$$

> [!METHODE]
> Une conjugaison transporte une action connue sur une base vers la même action sur la base image. Ici, l’action commune est la descente d’un indice, avec annulation au rang zéro.

**IV.E — Dilatation et duplication**

### Q44
> [!INDICATION]
> Chercher la substitution qui défait le changement d’échelle sur la variable.

#### Solution

La substitution $p\mapsto p(\alpha X)$ conserve le caractère polynomial et est linéaire. Comme $\alpha>0$, il est possible de diviser par $\alpha$. Composée avec $p\mapsto p(X/\alpha)$, dans l’un ou l’autre ordre, elle redonne $p$. Ainsi **$W$ est un automorphisme**, avec
$$\boxed{(W^{-1}p)(X)=p(X/\alpha)}$$

### Q45
> [!INDICATION]
> Avant de conjuguer l’expression de $L$, calculer la conjugaison de $D$ en suivant un polynôme dans les trois opérations.

#### Solution

Partons de $p$. Après $W^{-1}$, on a $p(X/\alpha)$ ; après dérivation, on a $\alpha^{-1}p'(X/\alpha)$. Enfin $W$ remplace $X$ par $\alpha X$ et donne $\alpha^{-1}p'(X)$. C’est donc **$D/\alpha$**, et non $\alpha D$, qui remplace $D$.

La conjugaison par un automorphisme commute aux sommes et aux produits. Elle envoie aussi l’inverse d’un opérateur inversible sur l’inverse de son image, ce qui se vérifie en conjuguant le produit égal à $I$. Appliquée à $L=D(D-I)^{-1}$, elle donne
$$\boxed{P=\frac1\alpha D\left(\frac1\alpha D-I\right)^{-1}}$$

### Q46
> [!INDICATION]
> Justifier la shift-invariance par l’expression en $D$, puis calculer l’image de $X$ avec la définition par conjugaison.

> [!INDICATION]
> Pour la suite associée, vérifier ce que la dilatation fait au degré et à la valeur à l’origine, pas seulement à la relation de descente.

#### Solution

Les deux facteurs de Q45 sont shift-invariants : c’est clair pour $D/\alpha$, et Q19 le garantit pour l’inverse de $D/\alpha-I$. Donc $P$ commute aux translations. Sur $X$, on a
$$\begin{aligned}
PX&=WL(X/\alpha)\\
&=-1/\alpha.
\end{aligned}$$
C’est une constante non nulle : **$P$ est delta**.

Considérons $W\ell_n$. Le changement d’échelle préserve le degré car $\alpha\neq0$. La valeur à l’origine ne change pas et $W\ell_0=1$. Pour $n\geq1$, la relation $PW=WL$ donne $P(W\ell_n)=W\ell_{n-1}$. Toutes les conditions sont réunies, donc Q25 donne
$$\boxed{p_n=W\ell_n=\ell_n(\alpha X)}$$

### Q47
> [!INDICATION]
> Dans la seconde expression de $L$ en Q15, isoler l’inverse de $D-I$.

> [!INDICATION]
> Simplifier d’abord les facteurs scalaires dans Q45. Pour remplacer ensuite $D$ par une expression en $L$, factoriser le dénominateur opératoriel à droite.

#### Solution

La relation $L=I+(D-I)^{-1}$ montre que $L-I$ est inversible, d’inverse $D-I$. Comme $L(D-I)=D$, on a bien
$$\boxed{D=L(L-I)^{-1}}$$
Dans Q45, le facteur scalaire $1/\alpha$ se simplifie et $P=D(D-\alpha I)^{-1}$. Pour y introduire $L$, écrivons
$$\begin{aligned}
D-\alpha I&=\big[L-\alpha(L-I)\big](L-I)^{-1}\\
&=\big[\alpha I+(1-\alpha)L\big](L-I)^{-1}.
\end{aligned}$$
Notons $B$ l’opérateur entre crochets. Il est inversible : $B=(D-\alpha I)(L-I)$ et $D-\alpha I$ est inversible par Q18 puisque son image de $1$ est $-\alpha$. On peut maintenant inverser le produit, dans l’ordre approprié :
$$\begin{aligned}
P&=L(L-I)^{-1}(L-I)B^{-1}\\
&=LB^{-1}.
\end{aligned}$$
On obtient la formule en laquelle la conjugaison de la question suivante sera immédiate :
$$\boxed{P=L\big[\alpha I+(1-\alpha)L\big]^{-1}}$$

### Q48
> [!INDICATION]
> Identifier l’opérateur que la conjugaison par $T$ substitue à $L$. Puis repérer le facteur $U$ de la décomposition delta.

> [!INDICATION]
> Employer la formule de Q40 qui évite de calculer l’inverse explicitement. Pour lire le coefficient de $X^k$, chercher combien de dérivations doivent porter sur $X^{n-1}$.

#### Solution

Pour le $T$ qui envoie $\ell_n$ sur $e_n$, Q43 donne $TLT^{-1}=D$. Conjuguons la formule finale de Q47 :
$$\boxed{Q=D\big[\alpha I+(1-\alpha)D\big]^{-1}}$$
Posons $A=\alpha I+(1-\alpha)D$. C’est un opérateur shift-invariant, inversible car $A1=\alpha\neq0$. Son inverse est shift-invariant et envoie $1$ sur $1/\alpha$. Par commutation avec $D$, l’image de $X$ par $Q$ est $A^{-1}DX=1/\alpha$. Ainsi **$Q$ est delta**, avec $U=A^{-1}$.

Pour $n\geq1$, la première formule de Q40 supprime l’inverse :
$$n!r_n=XA^n(X^{n-1}).$$
Dans $A^n$, le terme de dérivation d’ordre $j$ a pour coefficient $\binom nj\alpha^{n-j}(1-\alpha)^j$. L’ordre $j=n$ ne contribue pas. Pour $j=n-k$, la dérivation apporte le facteur $(n-1)!/(k-1)!$ et laisse $X^{k-1}$, qui devient $X^k$ par la multiplication extérieure. On utilise alors
$$\frac{1}{n!}\binom nk\frac{(n-1)!}{(k-1)!}=\frac{1}{k!}\binom{n-1}{k-1}.$$
Finalement, $r_0=1$ et
$$\boxed{r_n=\sum_{k=1}^n\binom{n-1}{k-1}\alpha^k(1-\alpha)^{n-k}\frac{X^k}{k!}\quad(n\geq1)}$$
Pour $\alpha=1$, seul $k=n$ subsiste : on retrouve la suite de $D$, conformément à la formule d’opérateur.

### Q49
> [!INDICATION]
> Q48 donne des coordonnées dans la base des monômes normalisés. Quel opérateur les transporte dans la base des $\ell_k$ ?

> [!INDICATION]
> Justifier l’identification des suites transportées : outre la relation de descente, comparer le degré et l’évaluation en zéro sur les deux bases.

#### Solution

La conjugaison $Q=TPT^{-1}$ donne la descente $Q(Tp_n)=Tp_{n-1}$ pour $n\geq1$. Vérifions que $Tp_n$ est bien le polynôme **normalisé** $r_n$. D’abord $T1=1$. Ensuite $T$ envoie une base de $F_m$ sur une base de $F_m$ pour tout $m$ : il préserve le degré, car le coefficient du dernier vecteur de base non nul reste le même. Enfin, si $f=\sum c_k\ell_k$, alors $f(0)=c_0$, et $Tf=\sum c_ke_k$ a la même valeur en zéro. Ainsi $T$ conserve l’évaluation à l’origine. La suite $(Tp_n)$ satisfait donc toutes les conditions de Q25 et $Tp_n=r_n$.

Appliquons $T^{-1}$ à Q48. Il envoie $X^k/k!$ sur $\ell_k$ et laisse les coefficients scalaires dans la combinaison linéaire. Comme $p_n=\ell_n(\alpha X)$, on obtient la **formule de duplication**
$$\boxed{\ell_n(\alpha X)=\sum_{k=1}^n\binom{n-1}{k-1}\alpha^k(1-\alpha)^{n-k}\ell_k(X)\quad(n\geq1)}$$

> [!METHODE]
> Au rang $2$, Q41 donne $\ell_2=-X+X^2/2$. La combinaison $\alpha(1-\alpha)\ell_1+\alpha^2\ell_2$ vaut bien $-\alpha X+\alpha^2X^2/2$. Ce test contrôle simultanément le poids du premier terme et celui du terme dominant.

## Bilan

- **Se placer au bon niveau de dimension.** Sur $F_n$, les séries d’opérateurs se tronquent et l’injectivité d’un endomorphisme implique sa surjectivité. Revenir ensuite à $\mathbb K[X]$ en considérant un polynôme à la fois.
- **Lire un opérateur à l’origine.** Pour un opérateur shift-invariant, calculer $(Te_k)(0)$ donne les coefficients en puissances de $D$. Dans une base associée à $Q$, calculer $(Tq_k)(0)$ donne ceux en puissances de $Q$.
- **Reconnaître une suite plutôt que deviner ses coefficients.** L’abaissement de l’indice ne suffit pas : il faut aussi assurer le degré, le premier polynôme et la valeur à l’origine. Cette vérification sert aussi bien en Q25 qu’après les conjugaisons finales.
- **Distinguer les commutations licites.** Les opérateurs shift-invariants commutent entre eux. La multiplication par $X$, elle, donne lieu à un terme correctif : la dérivée de Pincherle. C’est ce terme qui permet, en Q39–Q40, de passer d’une identité d’opérateurs à une formule pour les polynômes.

Pour refaire le sujet sans le guide, prendre comme jalons Q11, Q32 et Q40 : retrouver comment on extrait un coefficient, puis comment on reconstruit un polynôme, permet de refaire la duplication sans mémoriser son développement.
