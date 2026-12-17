# X-ENS M prime — Deuxième composition de mathématiques 1990 · Corrigé guidé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | GPT-6.3 Astra | ultra · standard | non renseignée | — |

## Présentation du sujet

Un groupe de matrices peut-il être infini si toutes ses matrices élevées à une même puissance entière strictement positive donnent l’identité ? Que reste-t-il si l’on impose seulement que leurs valeurs propres soient de module un ? Ces deux questions donnent son unité à la composition de quatre heures. L’option M′ traite la question préliminaire, repérée ici par Q0, puis les trois parties.

- **Partie I, Q1 à Q5.** On étudie les sous-algèbres irréductibles de l’algèbre des endomorphismes. La principale difficulté consiste à passer d’un sous-espace d’endomorphismes à un sous-espace de vecteurs en évaluant les applications en un point.
- **Partie II, Q6 à Q8.** La trace donne des coordonnées adaptées au groupe. Une récurrence sur la dimension permet de traiter les groupes qui admettent un sous-espace stable non trivial.
- **Partie III, Q9 à Q12.** On rapproche le spectre des éléments du groupe et la distance des orbites à l’origine. Le dernier exemple oblige à préciser de quoi dépend un minorant.

**Gestion du temps.** On peut consacrer 1 h 40 à la question préliminaire et à la partie I, 1 h à la partie II, 1 h 10 à la partie III et garder 10 minutes pour relire. Si Q2 ou Q3 résiste, l’énoncé autorise à repartir de la conclusion de Q5. Q6.a, Q9 et Q12.a sont de bons points d’entrée pour reprendre le fil.

Dans tout le sujet, $E$ est un espace vectoriel complexe de dimension $n\ge 2$. On écrit $\mathcal L=\mathcal L(E)$ et $I$ désigne l’identité. Le produit $ab$ représente la composition de droite à gauche.

## Question préliminaire

**Rappel de cours.** Un sous-espace $F$ est stable par une famille d’endomorphismes si chacun envoie $F$ dans $F$. La famille est irréductible lorsque les seuls sous-espaces ainsi conservés sont $\{0\}$ et $E$.

### Q0

> [!INDICATION]
> Tester une droite pour la première famille. Pour la seconde, partir d’un vecteur non nul de l’espace stable et chercher quelles images on peut lui donner en choisissant librement un endomorphisme.

#### Solution

L’endomorphisme nul envoie tout vecteur d’une droite sur l’origine, qui appartient à cette droite. Puisque $n\ge 2$, la droite est un sous-espace stable non nul et propre. **La famille $\{0\}$ est donc réductible.**

Considérons maintenant un sous-espace non nul $F$ stable par tous les endomorphismes. Choisissons $x\ne 0$ dans $F$. Donnons-nous un vecteur $y$ quelconque de $E$.

Complétons $x$ en une base de $E$. En prescrivant l’image $y$ pour $x$ et une image nulle pour les autres vecteurs de la base, on définit un endomorphisme $a$.

La stabilité de $F$ impose $a(x)\in F$. Ainsi $y$ appartient à $F$ quel que soit son choix, d’où $F=E$. **La famille $\mathcal L$ est irréductible.**

## Partie I — Sous-algèbres irréductibles

Fixons une sous-algèbre irréductible $\mathcal A$ de $\mathcal L$. Elle est stable par produit. On ne suppose pas qu’elle contient l’identité.

Pour tout $x\in E$, on considère l’évaluation $\widehat x$ définie sur $\mathcal A$ par

$$
\widehat x(a)=a(x).
$$

**Rappel de cours.** Le noyau d’une application linéaire est un sous-espace de son espace de départ. Son image est un sous-espace de son espace d’arrivée. Ici, la multiplication à gauche agit sur les endomorphismes, tandis que l’irréductibilité porte sur les sous-espaces de $E$.

### Q1

> [!INDICATION]
> Pour amorcer le choix de $\mathcal M$, chercher un premier sous-espace admissible en utilisant seulement Q0 et la définition d’une sous-algèbre.

> [!INDICATION]
> Écrire l’action de $a$ sur le vecteur $m(e)$ à l’aide d’un produit d’endomorphismes. Examiner séparément l’image de l’évaluation et son noyau dans $\mathcal M$.

> [!INDICATION]
> Pour le noyau, repérer l’élément du sujet qui prouve que l’intersection est stricte. Quelle hypothèse porte sur les dimensions des sous-espaces stables à gauche ?

#### Solution

**a. Existence d’un sous-espace minimal.** D’après Q0, l’irréductibilité exclut $\mathcal A=\{0\}$. Pour $a,m\in\mathcal A$, le produit $am$ appartient à $\mathcal A$. Ainsi $\mathcal A$ elle-même est un premier candidat.

Les dimensions des sous-espaces non nuls de $\mathcal A$ stables par toutes les multiplications à gauche forment donc une partie non vide de $\{1,\ldots,n^2\}$. Son plus petit élément est atteint par au moins un sous-espace $\mathcal M$, que l’on fixe.

**b. Image de l’évaluation.** Un endomorphisme $m_0\ne 0$ de $\mathcal M$ ne s’annule pas en tout point. On peut donc choisir $e$ tel que $m_0(e)\ne 0$. L’application $\widehat e$ est linéaire et son image sur $\mathcal M$ contient ce vecteur non nul.

Pour $a\in\mathcal A$ et $m\in\mathcal M$, on a

$$
a\big(\widehat e(m)\big)=\widehat e(am).
$$

Le produit $am$ appartient encore à $\mathcal M$. L’image est donc stable par tous les éléments de $\mathcal A$. L’irréductibilité impose

$$
\boxed{\widehat e(\mathcal M)=E}.
$$

La restriction de l’évaluation à $\mathcal M$ a donc pour rang $n$. Comme le rang ne peut dépasser la dimension de l’espace de départ, $\dim\mathcal M\ge n$.

**c. Noyau de l’évaluation.** Soit $b\in\ker\widehat e$. Pour tout $a\in\mathcal A$, le produit $ab$ est dans $\mathcal A$ et

$$
\begin{aligned}
(ab)(e)&=a(b(e))\\
&=a(0)\\
&=0.
\end{aligned}
$$

Il en résulte que $\ker\widehat e$ est stable à gauche. Son intersection avec $\mathcal M$ hérite de cette propriété. Elle est strictement incluse dans $\mathcal M$ puisque $m_0$ ne lui appartient pas.

Si cette intersection était non nulle, elle serait admissible en Q1.a, avec une dimension strictement plus petite. C’est impossible. Ainsi

$$
\boxed{\dim(\mathcal M\cap\ker\widehat e)=0}.
$$

**d. Restriction.** Notons $T_e$ la restriction de $\widehat e$ à $\mathcal M$. Son noyau est précisément l’intersection étudiée en c. L’injectivité qui en résulte et la surjectivité de Q1.b montrent que **$T_e$ est un isomorphisme de $\mathcal M$ sur $E$**. En particulier,

$$
\boxed{\dim\mathcal M=n}.
$$

> [!PIEGE]
> Le noyau de l’évaluation sur toute l’algèbre peut être non nul. La bijection permet de retrouver un unique élément de $\mathcal M$ à partir de sa valeur en $e$. Cette précision sera décisive en Q3.

### Q2

> [!INDICATION]
> Un vecteur de $E$ peut maintenant être décrit par un élément de $\mathcal M$. Utiliser cette identification pour passer de la valeur d’un endomorphisme en $e$ à sa valeur en $x$.

> [!INDICATION]
> Comparer les deux compositions sur les vecteurs $m(e)$. Pour étudier ensuite $h$, choisir une valeur propre et suivre un vecteur propre sous l’action de $a$.

> [!INDICATION]
> Dans la dernière sous-question, séparer les deux sens de la caractérisation. Pour le retour, sur quelles parties de $E$ suffit-il de comparer deux endomorphismes qui annulent un même hyperplan ?

#### Solution

**a. Construction.** Notons $T_x$ la restriction de $\widehat x$ à $\mathcal M$.

Pour un vecteur $y\in E$, il existe un unique $m\in\mathcal M$ tel que $m(e)=y$. La relation voulue oblige à donner à $h(y)$ la valeur $m(x)$. On pose donc

$$
\boxed{h_x=T_x\circ T_e^{-1}}.
$$

Cette composition est linéaire de $E$ dans lui-même. Par construction,

$$
h_x(m(e))=m(x).
$$

Si $T_x$ est nulle, $h_x$ l’est aussi. Sinon, l’image de $T_x$ est un sous-espace non nul stable par $\mathcal A$, puisque $a(m(x))=(am)(x)$. Elle est égale à $E$ par irréductibilité.

Dans ce second cas, $T_x$ est surjective entre espaces de même dimension par Q1.d. Elle est donc bijective et **$h_x$ est alors un automorphisme**.

**b. Commutation.** Pour $a\in\mathcal A$, l’endomorphisme $am$ est lui aussi dans $\mathcal M$. On peut donc utiliser la relation de Q2.a une première fois avec $m$ et une deuxième fois avec $am$,

$$
\begin{aligned}
ah_xm(e)&=a(m(x))\\
&=(am)(x)\\
&=h_x\big((am)(e)\big)\\
&=h_xam(e).
\end{aligned}
$$

Q1.b assure que les vecteurs $m(e)$ remplissent $E$. Les endomorphismes coïncident sur tout l’espace, donc **$ah_x=h_xa$**.

**c. Une homothétie et son rapport.** Un endomorphisme d’un espace complexe non nul de dimension finie admet une valeur propre, car son polynôme caractéristique possède une racine. Choisissons-en une, notée $\mu$, et posons $F_\mu=\ker(h_x-\mu I)$.

Pour $y\in F_\mu$ et $a\in\mathcal A$,

$$
\begin{aligned}
h_x(a(y))&=a(h_x(y))\\
&=\mu a(y).
\end{aligned}
$$

Il en résulte $a(F_\mu)\subseteq F_\mu$, même quand $a(y)$ est nul. Cet espace propre non nul est donc égal à $E$ par irréductibilité. Tous les vecteurs vérifient la même équation, ce qui donne

$$
\boxed{h_x=\lambda(x)I}.
$$

Pour voir comment varie le rapport, reprenons l’endomorphisme $m_0$ de Q1. Comme $m_0(e)\ne 0$, il existe une forme linéaire $f$ prenant la valeur $1$ sur ce vecteur. On peut prendre la première coordonnée dans une base commençant par $m_0(e)$. Or

$$
m_0(x)=\lambda(x)m_0(e).
$$

En appliquant $f$, on trouve $\lambda(x)=f(m_0(x))$. Ainsi **$\lambda$ est une forme linéaire sur $E$**. En outre $h_e=I$ par construction, d’où $\lambda(e)=1$.

**d. Rang et noyau commun.** Pour tout $m\in\mathcal M$ et tout $x\in E$,

$$
\begin{aligned}
m(x-\lambda(x)e)&=m(x)-\lambda(x)m(e)\\
&=0.
\end{aligned}
$$

La forme $\lambda$ est non nulle, donc $H=\ker\lambda$ est un hyperplan. Si $m$ est non nul, l’injectivité de $T_e$ donne $m(e)\ne 0$. On lit alors dans la formule $m(x)=\lambda(x)m(e)$ que

$$
\begin{aligned}
\operatorname{Im}m&=\mathbb C m(e),\\
\ker m&=H.
\end{aligned}
$$

L’image est une droite, donc **le rang est un**. On peut décrire $H$ sans référence au choix de $e$,

$$
H=\bigcap_{m\in\mathcal M}\ker m.
$$

Réciproquement, soit $u$ un endomorphisme quelconque de $E$ de noyau $H$. La surjectivité de $T_e$ fournit $m\in\mathcal M$ tel que $m(e)=u(e)$.

Puisque $\lambda(e)=1$, le vecteur $x-\lambda(x)e$ appartient à $H$. Les deux endomorphismes annulent ce vecteur, d’où

$$
\begin{aligned}
u(x)&=\lambda(x)u(e)\\
&=\lambda(x)m(e)\\
&=m(x).
\end{aligned}
$$

Ainsi $u=m$. **Les éléments non nuls de $\mathcal M$ sont exactement les endomorphismes de noyau $H$.**

> [!METHODE]
> Pour montrer qu’un endomorphisme est scalaire, il peut suffire de regarder un seul espace propre. Ici la commutation le rend stable et l’irréductibilité détermine sa dimension. Aucune hypothèse de diagonalisabilité n’intervient.

### Q3

> [!INDICATION]
> Imaginer que le premier sous-espace construit épuise toute l’algèbre. Que deviendrait alors l’hyperplan de Q2.d sous l’action de chaque élément de l’algèbre ?

> [!INDICATION]
> Pour décomposer $a$, commencer par lui soustraire un élément bien choisi de $\mathcal M_1$. Chercher ensuite où il faut choisir le prochain sous-espace minimal pour préserver la somme directe.

#### Solution

**a. Inclusion stricte.** On appelle désormais $\mathcal M_1,e_1,H_1$ les objets des questions précédentes. Tout élément de $\mathcal M_1$, y compris l’endomorphisme nul, s’annule sur $H_1$.

Si $\mathcal M_1=\mathcal A$, cet hyperplan serait stable par $\mathcal A$. Or sa dimension $n-1$ est strictement comprise entre zéro et $n$. L’irréductibilité donne donc **$\mathcal M_1\subsetneq\mathcal A$**.

**b. Première décomposition.** Donnons-nous $a\in\mathcal A$. D’après Q1.d, il existe un unique $m\in\mathcal M_1$ tel que $m(e_1)=a(e_1)$. Écrivons

$$
a=m+(a-m).
$$

Le second terme s’annule en $e_1$. On a donc une somme, et celle-ci est directe puisque l’intersection de Q1.c est nulle. D’où

$$
\boxed{\mathcal A=\mathcal M_1\oplus\ker\widehat e_1}.
$$

**c. Deuxième sous-espace minimal.** L’inclusion stricte de Q3.a assure que $\ker\widehat e_1$ est non nul. D’après Q1.c, il est stable à gauche par tout élément de $\mathcal A$. Il est donc lui-même candidat au choix de $\mathcal M_2$ dans ce noyau. On peut prendre un candidat de dimension minimale.

La minimalité est ici relative au noyau. Elle suffit, car tout sous-espace de $\mathcal M_2$ est encore inclus dans ce noyau. En particulier, on peut choisir $e_2$ tel qu’un élément de $\mathcal M_2$ ne s’y annule pas et reprendre Q1.b et Q1.c. L’image est $E$ par irréductibilité, et le noyau dans $\mathcal M_2$ est nul par minimalité. Ainsi **$\dim\mathcal M_2=n$**.

**d. Itération.** Posons $R_0=\mathcal A$. Si le reste $R_{i-1}$ est non nul et stable à gauche, on y choisit $\mathcal M_i$ de la même façon. On dispose donc d’un $e_i$ pour lequel l’évaluation restreinte à $\mathcal M_i$ est bijective sur $E$. On définit

$$
R_i=R_{i-1}\cap\ker\widehat e_i.
$$

Soit $a\in R_{i-1}$. Soustrayons-lui l’unique $m\in\mathcal M_i$ qui coïncide avec lui en $e_i$. La différence appartient toujours à $R_{i-1}$ et s’annule aussi en $e_i$. L’unicité de $m$ donne

$$
R_{i-1}=\mathcal M_i\oplus R_i.
$$

Le nouveau reste est stable à gauche comme intersection de deux sous-espaces stables à gauche. À chaque étape sa dimension baisse de $n$. Comme on peut continuer tant qu’il est non nul, le procédé s’arrête sur $R_r=\{0\}$. En reportant les décompositions successives, on trouve

$$
\boxed{\mathcal A=\mathcal M_1\oplus\cdots\oplus\mathcal M_r}.
$$

Chaque terme a la stabilité et la bijection demandées. La preuve de Q2 s’applique donc à chacun d’eux.

> [!PIEGE]
> À partir de la deuxième étape, prendre tout le noyau de la nouvelle évaluation risquerait de réintroduire des éléments déjà écartés. L’intersection avec le reste précédent conserve toutes les conditions d’annulation accumulées.

### Q4

> [!INDICATION]
> Suivre un vecteur de l’intersection des hyperplans à travers chacune des composantes de la somme directe de Q3.

> [!INDICATION]
> Regrouper les formes $\ell_i$ dans une seule application à valeurs dans $\mathbb C^r$. Pour comparer les dimensions, exploiter aussi l’inclusion de l’algèbre dans l’espace des endomorphismes.

#### Solution

**a. Intersection des hyperplans.** Pour chaque $i$, on désigne par $H_i$ le noyau commun des éléments non nuls de $\mathcal M_i$. On prend une forme $\ell_i$ de noyau $H_i$ et on pose $V=\bigcap_{i=1}^{r}H_i$.

Pour tout $x\in V$, écrivons $a\in\mathcal A$ sous la forme $a=\sum_i m_i$ donnée par Q3.d. Puisque $x\in H_i$, chaque terme $m_i(x)$ est nul. Il vient

$$
a(V)=\{0\}.
$$

En particulier $V$ est stable par $\mathcal A$. Il est propre car inclus dans $H_1$. L’irréductibilité impose **$V=\{0\}$**.

**b. Orthogonal dans le dual.** Ici $V^\perp$ désigne l’ensemble des formes linéaires qui s’annulent sur $V$. Chacune des $\ell_i$ en fait partie. Pour établir l’autre inclusion, introduisons l’application linéaire

$$
L(x)=(\ell_1(x),\ldots,\ell_r(x)).
$$

Son noyau est $V$. Pour $f\in V^\perp$, on peut définir sur l’image de $L$ une forme $F$ par

$$
F(L(x))=f(x).
$$

En effet, si $L(x)=L(y)$, alors $x-y\in V$, d’où $f(x)=f(y)$.

On complète une base de cette image en une base de $\mathbb C^r$, puis on donne la valeur zéro aux vecteurs ajoutés pour prolonger $F$. Toute forme sur $\mathbb C^r$ est combinaison des formes coordonnées. En évaluant ce prolongement en $L(x)$, on obtient des scalaires $c_i$ tels que

$$
f(x)=\sum_i c_i\ell_i(x).
$$

Finalement,

$$
\boxed{V^\perp=\operatorname{Vect}(\ell_1,\ldots,\ell_r)}.
$$

Comme $V$ est nul, cet espace est $E^*$ tout entier.

**c. Deux inégalités.** Il faut au moins $n$ formes pour engendrer le dual d’un espace de dimension $n$, donc $r\ge n$. D’autre part la somme est directe et chacun de ses termes a dimension $n$. Il vient

$$
\begin{aligned}
rn&=\dim\mathcal A\\
&\le \dim\mathcal L\\
&=n^2.
\end{aligned}
$$

Ainsi $r\le n$ et finalement **$r=n$**.

### Q5

> [!INDICATION]
> Comparer la dimension obtenue en Q4 à celle de l’espace ambiant. Pour l’existence, revenir à la question préliminaire.

#### Solution

La décomposition de Q3 compte désormais $n$ termes, chacun de dimension $n$. On en tire $\dim\mathcal A=n^2$. Une inclusion entre sous-espaces de même dimension finie est une égalité, donc

$$
\boxed{\mathcal A=\mathcal L}.
$$

Q0 montre que $\mathcal L$ est effectivement irréductible. **La sous-algèbre irréductible est unique.** En particulier, l’identité lui appartient, même si on n’avait pas fait cette hypothèse.

## Partie II — Groupes linéaires d’exposant fini

Soit $G$ un sous-groupe de $\mathrm{GL}(E)$. On note $\langle G\rangle$ le sous-espace engendré par ses éléments. La première étape consiste à retrouver un endomorphisme à partir de traces de produits.

**Rappel de cours.** La trace est linéaire et indépendante de la base. Sur $\mathbb C$, toute matrice carrée est trigonalisable. Sa trace est donc la somme de ses valeurs propres comptées avec leurs multiplicités algébriques.

### Q6

> [!INDICATION]
> Pour étudier le noyau de $a\mapsto t_a$, choisir une matrice $b$ dont tous les coefficients sauf un sont nuls. Quel coefficient de $a$ la trace du produit isole-t-elle ?

> [!INDICATION]
> Pour appliquer Q5, vérifier la stabilité de l’enveloppe vectorielle par produit et examiner les sous-espaces de $E$ qu’elle laisse stables.

#### Solution

**a. Les formes linéaires données par la trace.** Pour $a\in\mathcal L$, la formule $t_a(b)=\operatorname{tr}(ab)$ définit une forme linéaire en $b$. La bilinéarité du produit et la linéarité de la trace assurent que $a\mapsto t_a$ est linéaire de $\mathcal L$ dans $\mathcal L^*$.

Dans une base fixée, $E_{ji}$ désigne la matrice qui vaut un en ligne $j$ et colonne $i$, et zéro ailleurs.

Le produit $aE_{ji}$ a toutes ses colonnes nulles sauf éventuellement la colonne $i$. Celle-ci est la colonne $j$ de $a$. Par conséquent,

$$
\operatorname{tr}(aE_{ji})=a_{ij}.
$$

Si $t_a$ est nulle, tous les coefficients de $a$ sont donc nuls. L’application est injective et les deux espaces ont dimension $n^2$. **C’est un isomorphisme.**

**b. Enveloppe du groupe.** Pour deux combinaisons linéaires finies d’éléments de $G$, la distributivité donne

$$
\left(\sum_i\alpha_i g_i\right)\left(\sum_j\beta_j h_j\right)=\sum_{i,j}\alpha_i\beta_j g_i h_j.
$$

Tous les $g_i h_j$ appartiennent à $G$. Ainsi $\langle G\rangle$ est une sous-algèbre. Un sous-espace stable par cette algèbre est stable par chaque $g\in G$, et la réciproque résulte de la linéarité. L’irréductibilité de $G$ entraîne donc celle de $\langle G\rangle$.

Par Q5, $\langle G\rangle=\mathcal L$. L’isomorphisme de Q6.a transforme une famille génératrice en une famille génératrice. Ainsi

$$
\boxed{\operatorname{Vect}\big((t_g)_{g\in G}\big)=\mathcal L^*}.
$$

### Q7

> [!INDICATION]
> Appliquer l’hypothèse sur la puissance à un seul élément du groupe, choisi pour faire apparaître la trace demandée.

> [!INDICATION]
> Une trace isolée ne détermine en général pas une matrice. Chercher dans Q6 un moyen de sélectionner un nombre fini de formes qui, ensemble, distinguent deux matrices quelconques.

#### Solution

**a. Valeurs possibles des traces.** Fixons l’entier $s\ge 1$ tel que $g^s=I$ pour tout $g\in G$. Pour $g,g'\in G$, posons $u=gg'$.

Comme $u$ appartient au groupe, le polynôme $X^s-1$ l’annule. Toute valeur propre de $u$ appartient donc à l’ensemble $\mu_s$ des racines $s$-ièmes de l’unité.

La trace de $u$ est la somme de ses valeurs propres prises avec leurs multiplicités. En notant ces valeurs $\zeta_1,\ldots,\zeta_n$, il vient

$$
t_g(g')=\zeta_1+\cdots+\zeta_n.
$$

Chacun des $n$ termes appartient à un ensemble de $s$ éléments. La somme prend donc **au plus $s^n$ valeurs**, quels que soient les deux éléments du groupe.

**b. Finitude dans le cas irréductible.** Posons $N=n^2$ et supposons $G$ irréductible. Par Q6.b on peut choisir dans le groupe des éléments $g_1,\ldots,g_N$ tels que $(t_{g_1},\ldots,t_{g_N})$ soit une base de $\mathcal L^*$.

Considérons l’application linéaire de $\mathcal L$ dans $\mathbb C^N$ donnée par

$$
\Phi(u)=\big(t_{g_1}(u),\ldots,t_{g_N}(u)\big).
$$

Si $\Phi(u)=0$, toutes les formes de cette base s’annulent en $u$. Toute forme linéaire s’y annule donc, en particulier chaque forme qui lit un coefficient matriciel. Ainsi $u=0$. L’application est injective, puis bijective par égalité des dimensions.

Notons $B_i$ l’antécédent du $i$-ième vecteur canonique par $\Phi$. La linéarité de $\Phi^{-1}$ donne la formule de reconstruction

$$
\boxed{u=\sum_i \operatorname{tr}(g_i u)B_i}.
$$

Quand $u$ parcourt $G$, chacun des $N$ coefficients appartient à l’ensemble fini de Q7.a. Il n’y a qu’un nombre fini de listes possibles et chacune détermine un seul endomorphisme. **Le groupe $G$ est fini.**

> [!PIEGE]
> On sait que $(gg')^s=I$ par appartenance de $gg'$ au groupe. Déplacer les facteurs pour regrouper toutes les puissances de $g$ exigerait une justification de commutation que l’énoncé ne fournit pas.

### Q8

> [!INDICATION]
> Choisir une base adaptée à $V$ et à un supplémentaire $W$. Identifier le bloc qui s’annule par stabilité de $V$, puis multiplier deux matrices de cette forme.

> [!INDICATION]
> Pour l’injectivité, étudier le noyau du morphisme qui retient les blocs diagonaux. Si ces blocs sont les identités, examiner l’image et le noyau de $g-I$ avant de calculer une puissance.

> [!INDICATION]
> Énoncer la propriété de récurrence pour un groupe quelconque vérifiant la condition sur les puissances. Vérifier que la condition se transmet aux deux groupes de Q8.a.

#### Solution

**a. Deux actions en dimension plus petite.** Supposons $G$ réductible. On dispose d’un sous-espace stable $V$ non nul et propre. Choisissons $W$ tel que $E=V\oplus W$. Notons $p$ et $q$ les projections sur les deux termes de cette somme, dans cet ordre.

Pour $v\in V$, le vecteur $g(v)$ reste dans $V$. On pose $g_V=g|_V$. Pour $w\in W$, il faut en général décomposer $g(w)$ en ses deux projections.

Désignons ces composantes par $c_g(w)=p(g(w))$ et $g_W(w)=q(g(w))$. L’écriture par blocs dans une base adaptée est alors

$$
g=\begin{pmatrix}g_V&c_g\\0&g_W\end{pmatrix}.
$$

Le produit de deux matrices de ce type est

$$
gh=\begin{pmatrix}g_Vh_V&g_Vc_h+c_gh_W\\0&g_Wh_W\end{pmatrix}.
$$

Par identification des blocs diagonaux,

$$
\begin{aligned}
(gh)_V&=g_Vh_V,\\
(gh)_W&=g_Wh_W.
\end{aligned}
$$

Les blocs diagonaux de l’identité sont les identités de $V$ et $W$. En appliquant ces formules aux deux produits de $g$ et $g^{-1}$, on vérifie l’inversibilité de chaque bloc diagonal et on obtient

$$
\begin{aligned}
(g^{-1})_V&=(g_V)^{-1},\\
(g^{-1})_W&=(g_W)^{-1}.
\end{aligned}
$$

Les ensembles $G_V=\{g_V\mid g\in G\}$ et $G_W=\{g_W\mid g\in G\}$ sont donc **des sous-groupes des groupes linéaires de leurs espaces respectifs**.

**b. Étude du noyau.** L’application $\rho$ qui à $g$ associe $(g_V,g_W)$ est un morphisme d’après Q8.a. Supposons que $g_V=I_V$ et $g_W=I_W$.

Sur $V$, l’application $g-I$ est alors nulle. Sur $W$, elle a pour valeur en $w$ le vecteur $p(g(w))$. Sur la somme directe, cela donne

$$
\boxed{g=I+pgq}.
$$

Posons $D=pgq$. Son image est dans $V$, sur lequel $q$ s’annule. Ainsi $D^2=0$. Comme $I$ et $D$ commutent, seuls les termes de degrés zéro et un subsistent dans le binôme,

$$
\boxed{g^s=I+s\,pgq}.
$$

Or $g^s=I$ par hypothèse. Le scalaire $s$ est non nul dans $\mathbb C$, donc $pgq=0$. On en déduit $g=I$.

Le noyau de $\rho$ est donc trivial. Si deux éléments ont même image, leur quotient appartient à ce noyau, donc ils sont égaux. **Le morphisme $\rho$ est injectif.**

**c. Récurrence forte.** Par compatibilité des blocs diagonaux avec le produit et par l’hypothèse sur $G$,

$$
\begin{aligned}
(g_V)^s&=(g^s)_V\\
&=I_V,\\
(g_W)^s&=(g^s)_W\\
&=I_W.
\end{aligned}
$$

Montrons, pour toute dimension positive, qu’un sous-groupe dont chaque élément a sa puissance $s$-ième égale à l’identité est fini. En dimension un, les éléments sont des multiplications par des scalaires de $\mu_s$. Il n’y en a donc qu’un nombre fini.

Supposons la propriété acquise en toute dimension strictement inférieure à $n$. Si le groupe est irréductible, Q7.b conclut. Sinon, les dimensions de $V$ et $W$ sont positives et strictement inférieures à $n$. Les égalités précédentes permettent d’appliquer la récurrence aux deux groupes images. Ils sont finis, de même que leur produit, dans lequel $G$ s’injecte par Q8.b. Ainsi **tout sous-groupe d’exposant fini est fini**.

> [!PIEGE]
> Un supplémentaire $W$ de $V$ peut ne pas être stable. Pour obtenir un endomorphisme de $W$, il faut projeter après l’action de $g$. Cette projection explique aussi le raisonnement de Q11.

## Partie III — Valeurs propres et orbites

On repart d’un sous-groupe $G$ de $\mathrm{GL}(E)$ sans hypothèse d’exposant fini. L’orbite d’un vecteur $x$ est l’ensemble de ses images par les éléments du groupe. On note sa distance à l’origine

$$
d_G(x)=\inf_{g\in G}\|g(x)\|.
$$

**Rappel de cours.** La norme d’opérateur $|a|$ est la borne supérieure des normes $\|a(y)\|$ pour les vecteurs unitaires. Elle est finie en dimension finie. Par homogénéité, elle donne pour tout $x\in E$ l’inégalité

$$
\|a(x)\|\le |a|\,\|x\|.
$$

### Q9

> [!INDICATION]
> Se placer sur une droite propre. Comme on travaille dans un groupe, on dispose des puissances d’un élément et aussi de celles de son inverse.

#### Solution

Supposons $d_G(x)>0$ pour tout vecteur non nul. Soit $g\in G$. Pour une valeur propre $\lambda$ de $g$, choisissons un vecteur propre $x$ associé.

L’inversibilité donne $\lambda\ne 0$ et $g^{-1}(x)=\lambda^{-1}x$. Ainsi, pour tout entier relatif $k$,

$$
\|g^k(x)\|=|\lambda|^k\|x\|.
$$

Les puissances $g^k$ appartiennent toutes à $G$, donc ces normes sont minorées par le même nombre strictement positif $d_G(x)$.

Si $|\lambda|<1$, la suite tend vers zéro lorsque $k$ tend vers $+\infty$. Si $|\lambda|>1$, elle tend vers zéro lorsque $k$ tend vers $-\infty$. Les deux possibilités étant exclues, on obtient

$$
\boxed{|\lambda|=1}.
$$

### Q10

> [!INDICATION]
> Revenir à la formule de reconstruction de Q7.b. Quelle hypothèse de cette question a servi à construire les coordonnées ? Laquelle a servi seulement à décrire leurs valeurs ?

> [!INDICATION]
> Pour transformer une majoration de norme d’opérateur en minoration de la norme d’un vecteur, écrire $x$ comme image de $g(x)$ par un autre élément du groupe.

#### Solution

**a. Une borne pour le groupe.** Supposons désormais que les valeurs propres de tout élément de $G$ soient de module un. Ici $G$ est en outre irréductible. Q6.b permet donc de choisir les formes $t_{g_i}$ comme en Q7.b. Les endomorphismes $B_i$ construits à partir de cette base sont fixés indépendamment de $g$.

La formule obtenue en Q7.b donne

$$
g=\sum_i\operatorname{tr}(g_i g)B_i.
$$

Le produit $g_i g$ appartient au groupe. Sa trace est une somme de $n$ nombres de module un, même si cet endomorphisme n’est pas diagonalisable. L’inégalité triangulaire dans $\mathbb C$ donne

$$
|\operatorname{tr}(g_i g)|\le n.
$$

Appliquons ensuite l’inégalité triangulaire dans l’espace des endomorphismes,

$$
\begin{aligned}
|g|&\le\sum_i|\operatorname{tr}(g_i g)|\,|B_i|\\
&\le n\sum_i|B_i|.
\end{aligned}
$$

Le dernier membre est une constante $C$ indépendante de $g$, donc **$G$ est borné**.

**b. Une borne pour les orbites.** La constante $C$ majore la norme de l’identité et est donc strictement positive. Puisque $g^{-1}$ appartient au même groupe, elle majore aussi $|g^{-1}|$. Il en résulte

$$
\begin{aligned}
\|x\|&=\|g^{-1}(g(x))\|\\
&\le |g^{-1}|\,\|g(x)\|\\
&\le C\|g(x)\|.
\end{aligned}
$$

Le minorant de $\|g(x)\|$ ainsi obtenu est indépendant de $g$. On peut donc passer à la borne inférieure,

$$
\boxed{d_G(x)\ge \frac{\|x\|}{C}}.
$$

Elle est strictement positive pour tout $x\ne 0$. Pour les vecteurs unitaires, le même minorant $1/C$ convient à tous.

> [!METHODE]
> Les coordonnées de Q7 et Q10 ont la même fonction. Un nombre fini de coordonnées, chacune à valeurs dans un ensemble fini, donne un ensemble fini de matrices. Lorsque chaque coordonnée reste bornée, la reconstruction donne une borne de norme.

### Q11

> [!INDICATION]
> Reprendre la matrice par blocs de Q8 et former son polynôme caractéristique. Identifier les deux groupes auxquels appliquer une récurrence sur la dimension.

> [!INDICATION]
> Pour un vecteur de $V$, la restriction suffit. Pour un vecteur hors de $V$, chercher une projection qui élimine le bloc non diagonal, puis utiliser sa norme d’opérateur.

#### Solution

**a. Valeurs propres des blocs.** On conserve l’hypothèse sur les valeurs propres mais $G$ est maintenant réductible. Reprenons les notations de Q8. La matrice de $XI-g$ a la forme

$$
XI-g=\begin{pmatrix}XI_V-g_V&-c_g\\0&XI_W-g_W\end{pmatrix}.
$$

Le déterminant d’une matrice triangulaire par blocs est le produit des déterminants des blocs diagonaux. Par conséquent,

$$
\boxed{\chi_g=\chi_{g_V}\chi_{g_W}}.
$$

Toute racine du second facteur est racine du produit. **Toute valeur propre de $g_W$ est donc valeur propre de $g$.** Le raisonnement vaut aussi pour $g_V$. Les deux groupes de Q8.a satisfont ainsi l’hypothèse spectrale.

**b. Récurrence sur la dimension.** La propriété à démontrer est la suivante. Pour tout groupe vérifiant l’hypothèse spectrale et tout vecteur non nul fixé, les normes de ses images ont un minorant strictement positif.

En dimension un, les éléments du groupe sont des homothéties de rapport de module un. La norme de chaque vecteur est donc conservée. Supposons maintenant le résultat acquis en toute dimension positive strictement inférieure à $n$. Le cas irréductible est traité en Q10.

Dans le cas réductible, munissons $V$ et $W$ des normes induites. D’après Q11.a et Q8.a, on peut appliquer l’hypothèse de récurrence aux groupes $G_V$ et $G_W$. Fixons $x\ne 0$.

**Premier cas.** Si $x\in V$, son orbite par le groupe entier coïncide avec son orbite par $G_V$. Ainsi $d_G(x)=d_{G_V}(x)$, quantité strictement positive par récurrence.

**Second cas.** Si $x\notin V$, le vecteur $w=q(x)$ est non nul. Écrivons $x=v+w$ avec $v\in V$.

Puisque $g(v)$ appartient à $V$, sa projection par $q$ est nulle. Il reste

$$
\begin{aligned}
q(g(x))&=q(g(v))+q(g(w))\\
&=g_W(w).
\end{aligned}
$$

La projection $q$ est continue en dimension finie et non nulle puisque $W$ est non nul. Par définition de sa norme,

$$
\|g_W(w)\|\le |q|\,\|g(x)\|.
$$

Par passage à la borne inférieure, on obtient

$$
d_G(x)\ge \frac{d_{G_W}(w)}{|q|}.
$$

Le numérateur est strictement positif par récurrence. Les deux cas établissent donc **$d_G(x)>0$ pour chaque vecteur non nul**.

> [!PIEGE]
> La norme donnée sur $E$ est quelconque. Une projection sur un supplémentaire peut augmenter les normes. Conserver le facteur $|q|$ évite de supposer que la décomposition est orthogonale.

### Q12

> [!INDICATION]
> Composer deux des applications de l’énoncé et écrire leur matrice dans la base canonique. Regarder ensuite quelle coordonnée reste inchangée.

> [!INDICATION]
> Pour comparer Q10 et Q11, commencer par fixer le vecteur et faire varier l’entier. Pour la norme d’opérateur, chercher un vecteur unitaire réalisant l’égalité dans l’inégalité triangulaire.

#### Solution

**a. Loi de groupe et spectre.** Dans cette question, $n$ est un indice entier relatif et l’espace est $\mathbb C^2$. L’application $g_n$ envoie $(\xi,\eta)$ sur $(\xi,n\xi+\eta)$. Sa matrice est

$$
g_n=\begin{pmatrix}1&0\\n&1\end{pmatrix}.
$$

En composant, la seconde coordonnée devient $m\xi+n\xi+\eta$. Ainsi

$$
g_mg_n=g_{m+n}.
$$

Comme $g_0=I$, chaque application est inversible, d’inverse $g_{-n}$. La famille forme donc un sous-groupe de $\mathrm{GL}_2(\mathbb C)$. La matrice est triangulaire, de polynôme caractéristique $(X-1)^2$. **Chaque $g_n$ a pour unique valeur propre $1$, de multiplicité deux.**

**b. Distance d’une orbite à zéro.** La droite des vecteurs $(0,\eta)$ est fixée point par point. Le groupe est donc réductible et relève de Q11. Pour la norme de l’énoncé,

$$
\|g_n(\xi,\eta)\|=|\xi|+|n\xi+\eta|.
$$

Si $\xi\ne 0$, le premier terme fournit à lui seul un minorant strictement positif indépendant de $n$. Si $\xi=0$, le vecteur est fixe et la norme vaut $|\eta|$. **L’orbite de chaque vecteur non nul reste à distance positive de zéro.**

**Normes des éléments du groupe.** Pour $x=(\xi,\eta)$, on a

$$
\begin{aligned}
\|g_n(x)\|&\le (1+|n|)|\xi|+|\eta|\\
&\le (1+|n|)\|x\|.
\end{aligned}
$$

L’image du vecteur unitaire $(1,0)$ est $(1,n)$, de norme $1+|n|$. La borne est donc atteinte et l’on a

$$
\boxed{|g_n|=1+|n|}.
$$

Le groupe n’est pas borné. On ne peut donc pas supprimer l’hypothèse d’irréductibilité de Q10.a.

**Absence de minorant uniforme.** Pour voir directement la différence avec la minoration obtenue en Q10.b, choisissons, pour chaque $n\ge 1$, un vecteur unitaire dont la seconde coordonnée sera annulée par $g_n$,

$$
x_n=\frac{(1,-n)}{1+n}.
$$

Son image a pour norme

$$
\|g_n(x_n)\|=\frac{1}{1+n}.
$$

Ce nombre tend vers zéro. **Aucun minorant strictement positif ne convient à tous les vecteurs unitaires à la fois.** Cela reste compatible avec Q11.b puisque le vecteur change avec $n$.

## Bilan

- **Q1 à Q5.** Pour exploiter deux stabilités dans des espaces différents, utiliser une application qui les relie. Ici l’évaluation transporte la multiplication à gauche sur l’action dans $E$. L’image se traite par irréductibilité, le noyau par minimalité.
- **Q6, Q7 et Q10.** Pour retrouver un endomorphisme, choisir une base de formes linéaires adaptées aux informations disponibles. Le choix du second facteur permet de lire un coefficient matriciel en Q6, tandis que les valeurs propres du produit contrôlent la trace en Q7 et Q10.
- **Q8 et Q11.** Un sous-espace stable permet de raisonner en dimension plus petite. La condition sur les puissances contrôle le bloc non diagonal en Q8.b. En Q11.b, la projection suffit pour estimer une orbite.
- **Q9 à Q12.** La condition spectrale équivaut à la stricte positivité de la distance à zéro de chaque orbite non nulle. Pour vérifier la portée de cette conclusion, distinguer un vecteur fixé d’une suite de vecteurs unitaires qui dépendent des éléments du groupe.
