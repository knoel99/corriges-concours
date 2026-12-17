# X-ENS PC — Mathématiques 2012 · Corrigé guidé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | GPT-6.2 Sol | ultra · standard | non renseignée | — |

## Présentation du sujet

En quatre heures et sans calculatrice, le sujet construit des outils pour décider si une trajectoire converge, reste à distance constante de l'origine ou devient non bornée en temps fini. Il alterne calculs explicites et preuves par estimations. Le théorème 1 du sujet donne l'existence et l'unicité d'une solution maximale. Son dernier énoncé garantit l'existence pour tout temps dans le cas linéaire.

- **Préliminaire et première partie (Q1–Q4).** La norme d'opérateur servira à passer d'une équation vectorielle à une inégalité scalaire. L'équation logistique fait travailler les équilibres, l'unicité, la séparation des variables et la maximalité.
- **Deuxième partie (Q5–Q11).** On construit $e_A(t)$ à partir des solutions, puis on établit les outils qui seront réemployés en Q14. Le calcul de Q7 et la variation des constantes de Q9 s'abordent avec le cours. En Q10, la difficulté est de passer de l'estimation d'une coordonnée à une estimation uniforme sur les données initiales de norme au plus $1$.
- **Troisième partie (Q12–Q14).** Q12 et Q13 s'abordent avec un produit scalaire et une dérivation. Q14 conjugue une estimation linéaire, un contrôle local du reste et un argument de premier contact. Prendre le temps d'identifier l'hypothèse qui autorise chaque majoration.

Une répartition possible consiste à consacrer environ 35 minutes à Q1–Q4, 1 h 45 à Q5–Q11 et 1 h 25 à Q12–Q14, puis 15 minutes à la relecture. Si Q10 bloque, passer à Q11–Q13 en gardant l'énoncé de Q10c pour reprendre Q14.

## Préliminaire

**Bornes atteintes et homogénéité.** En dimension finie, une fonction réelle continue atteint son maximum sur toute partie fermée, bornée et non vide. Le sujet applique cette idée à la boule unité pour définir la norme d'opérateur. Pour étendre un contrôle sur cette boule à un vecteur arbitraire, écrire tout vecteur non nul comme le produit de sa norme par un vecteur unitaire.

### Q1

> [!INDICATION]
> Commencer par justifier que le supremum est fini. Utiliser la continuité et le théorème des bornes atteintes sur la boule unité.

> [!INDICATION]
> Établir les inégalités sur un vecteur fixé avant de prendre le supremum. Pour la séparation, que deviennent les vecteurs de la base canonique si le supremum vaut zéro ?

#### Solution

Pour chaque $A$, l'application $x\mapsto\|Ax\|$ est continue sur la boule unité, qui est fermée et bornée en dimension finie. Par le théorème des bornes atteintes, le supremum qui définit $|||A|||$ est donc fini et atteint. L'homogénéité de la norme euclidienne donne $|||cA|||=|c|\,|||A|||$ pour tout réel $c$.

Pour $\|x\|\le 1$, l'inégalité triangulaire donne $\|(A+B)x\|\le\|Ax\|+\|Bx\|\le |||A|||+|||B|||$. En prenant le supremum, on obtient l'inégalité triangulaire pour $|||\cdot|||$.

Si $|||A|||=0$, alors $Ae_j=0$ pour chaque vecteur $e_j$ de la base canonique. Ainsi $A=0$. Réciproquement, $|||0|||=0$. **L'application $|||\cdot|||$ est une norme.**

### Q2

> [!INDICATION]
> Ramener chaque vecteur non nul de départ à un vecteur unitaire. Utiliser la borne obtenue successivement pour $Bx$ et pour $A(Bx)$.

#### Solution

Pour $x\ne 0$, on applique la définition au vecteur $x/\|x\|$. On obtient, avec aussi le cas $x=0$,

$$
\|Ax\|\le |||A|||\,\|x\|.
$$

Il en résulte que $\|ABx\|\le |||A|||\,\|Bx\|\le |||A|||\,|||B|||\,\|x\|$. En prenant le supremum sur la boule unité, on obtient

$$
\boxed{|||AB|||\le |||A|||\,|||B|||}.
$$

> [!METHODE]
> La norme $|||A|||$ est la plus petite constante $C$ telle que $\|Ax\|\le C\|x\|$ pour tous les vecteurs. Ce point de vue permet de retrouver directement le produit des deux constantes quand on compose les opérateurs.

## Première partie : un exemple en dimension 1

**Équilibre et unicité.** Pour une équation autonome $y'=f(y)$, toute racine $u_*$ du champ donne la solution constante $t\mapsto u_*$. Si deux solutions maximales ont la même valeur au même instant, le théorème 1 les identifie en prenant cet instant comme origine de la donnée de Cauchy. Dans une séparation des variables, le choix de l'intervalle sur lequel le champ garde un signe et ne s'annule pas précède la division par ce champ.

### Q3

> [!INDICATION]
> Vérifier la régularité du champ sur tout $\mathbb R$, puis appliquer le théorème 1 avec l'instant initial et la donnée du problème.

#### Solution

Le champ $u\mapsto au(1-u/b)$ est polynomial, donc de classe $\mathcal C^1$ sur $\mathbb R$. Le théorème 1 appliqué à la donnée $(0,y_0)$ donne **une unique solution maximale** sur un intervalle ouvert $I$ contenant $0$.

### Q4

> [!INDICATION]
> Repérer les solutions constantes aux extrémités de l'intervalle des données initiales. Si la trajectoire rencontre l'une d'elles, poser le problème de Cauchy à l'instant de la rencontre.

> [!INDICATION]
> Composer $y$ avec une primitive du réciproque du champ sur l'intervalle invariant. Décomposer la fraction en éléments simples, puis examiner pour quels temps la formule obtenue définit effectivement une solution.

#### Solution

**a)** Les fonctions constantes de valeurs $0$ et $b$ sont des solutions globales. Si la trajectoire atteignait l'une de ces valeurs à un instant $t_*\in I$, l'unicité de la solution maximale pour la donnée en $t_*$ s'appliquerait. La trajectoire serait constante, alors que $y_0$ est strictement entre les deux équilibres.

Par continuité sur l'intervalle $I$, **$y(t)\in ]0,b[$ pour tout $t\in I$.**

**b)** Sur $]0,b[$, posons $F(v)=\int_{y_0}^{v}\frac{\mathrm du}{u(1-u/b)}$. Par la règle de dérivation d'une composée et l'équation différentielle, $(F\circ y)'=a$. Comme $F(y(0))=0$, on obtient

$$
\boxed{\int_{y_0}^{y(t)}\frac{\mathrm du}{u(1-u/b)}=at}.
$$

**c)** L'intégrande vaut $1/u+1/(b-u)$. La primitive $\log\bigl(u/(b-u)\bigr)$ donne

$$
\log\frac{y(t)}{b-y(t)}-\log\frac{y_0}{b-y_0}=at.
$$

En isolant $y(t)$, on trouve sur $I$

$$
\boxed{y(t)=\frac{b}{1+\dfrac{b-y_0}{y_0}e^{-at}}}.
$$

Le dénominateur est strictement positif sur $\mathbb R$. Le membre de droite y définit une fonction $\widehat y$ à valeurs dans $]0,b[$ qui satisfait $F(\widehat y(t))=at$.

En dérivant cette identité, on retrouve l'équation différentielle. Cette solution prolonge $y$, donc **$I=\mathbb R$** par maximalité.

**d)** Le coefficient $(b-y_0)/y_0$ est positif et $a>0$. Dans la formule précédente, $e^{-at}$ tend vers $0$ à droite et vers $+\infty$ à gauche. Ainsi

$$
\boxed{\lim_{t\to+\infty}y(t)=b}.
$$

$$
\boxed{\lim_{t\to-\infty}y(t)=0}.
$$

> [!PIEGE]
> La séparation des variables utilise que $y(t)$ reste strictement entre les équilibres. Une formule calculée sur $I$ prouve l'existence globale une fois qu'on a vérifié qu'elle définit sur $\mathbb R$ une solution qui prolonge la première.

## Deuxième partie : le cas linéaire

**Systèmes linéaires en dimension finie.** Les combinaisons linéaires de solutions de $Y'=AY$ sont des solutions. Les images des vecteurs de base permettent donc de représenter à l'instant $t$ l'effet de toutes les données initiales. Un changement de base se traduit par une similitude. Dans une base de trigonalisation, les équations coordonnées s'enchaînent à partir de celle qui ne dépend que d'elle-même.

Pour une équation scalaire avec second membre, multiplier par un facteur intégrant fait apparaître la dérivée d'un produit. La fonction matricielle construite en Q5–Q6 jouera le même rôle pour un système en Q9.

### Q5

> [!INDICATION]
> Comparer une combinaison de solutions et la solution issue de la combinaison des données initiales.

> [!INDICATION]
> Pour étudier le noyau de l'application au temps $t$, prendre cet instant comme temps de la donnée de Cauchy.

#### Solution

Le théorème 1 donne des solutions maximales globales. Toute combinaison linéaire de deux solutions est une solution globale avec la combinaison correspondante pour donnée initiale. Par unicité, $Y_0\mapsto\varphi_A(t;Y_0)$ est donc linéaire.

Si une solution vaut zéro à un instant $t$, l'unicité pour la donnée $(t,0)$ l'identifie à la solution nulle. On en déduit $Y_0=0$ et l'application est injective et, en dimension finie, bijective. Notons $e_A(t)$ sa matrice dans la base canonique. On obtient alors

$$
\boxed{\varphi_A(t;Y_0)=e_A(t)Y_0},
$$

avec $e_A(t)\in GL_n(\mathbb R)$ pour tout $t$.

### Q6

> [!INDICATION]
> Pour obtenir la régularité de la matrice, suivre séparément ses colonnes et reconnaître une trajectoire dans chacune.

> [!INDICATION]
> À partir d'une trajectoire déjà connue, utiliser sa valeur au temps $s$ comme nouvelle donnée initiale et comparer deux problèmes de Cauchy. Choisir ensuite des temps opposés.

#### Solution

**a)** Chaque colonne de $e_A(t)$ est la valeur en $t$ de la solution issue du vecteur correspondant de la base canonique. Ces colonnes sont de classe $\mathcal C^1$ et vérifient l'équation différentielle. Donc $e_A$ est de classe $\mathcal C^1$ et

$$
\boxed{e_A'(t)=Ae_A(t)}.
$$

**b)** La condition initiale donne $e_A(0)=I_n$. Fixons un temps $s$ et un vecteur $x$. Les trajectoires $t\mapsto e_A(t+s)x$ et $t\mapsto e_A(t)e_A(s)x$ résolvent la même équation. Elles ont la même valeur $e_A(s)x$ à l'instant zéro. L'unicité donne

$$
\boxed{e_A(t+s)=e_A(t)e_A(s)}.
$$

L'échange de $t$ et $s$ donne également $e_A(t+s)=e_A(s)e_A(t)$.

**c)** Avec $s=-t$, le produit vaut $I_n$. Par conséquent,

$$
\boxed{e_A(-t)=e_A(t)^{-1}}.
$$

> [!METHODE]
> Pour redémontrer la loi du flot d'un système autonome, définir une trajectoire par translation du temps. Vérifier ensuite l'équation et la valeur initiale de cette trajectoire. Le caractère autonome explique pourquoi la translation préserve l'équation.

### Q7

> [!INDICATION]
> Poser $Y=PX$ pour lire la matrice du système dans les nouvelles coordonnées. Dans le cas diagonal, isoler l'équation différentielle de chaque coordonnée.

> [!INDICATION]
> Pour la matrice donnée, calculer le polynôme caractéristique puis un vecteur dans chacun des espaces propres. Garder le même ordre pour les vecteurs et les valeurs propres.

#### Solution

**a)** Posons $B=P^{-1}AP$. La fonction $t\mapsto P^{-1}e_A(t)Px$ vérifie $X'=BX$ et a pour donnée initiale $x$. L'unicité donne

$$
\boxed{e_B(t)=P^{-1}e_A(t)P}.
$$

**b)** Pour $A=\operatorname{diag}(\lambda_1,\ldots,\lambda_n)$, chaque coordonnée vérifie $Y_i'=\lambda_i Y_i$. On a donc $Y_i(t)=e^{\lambda_i t}Y_i(0)$, d'où

$$
\boxed{e_A(t)=\operatorname{diag}(e^{t\lambda_1},\ldots,e^{t\lambda_n})}.
$$

**c)** Le polynôme caractéristique $X^2-5X+6$ a pour racines $2$ et $3$. Des vecteurs propres associés, dans cet ordre, ont pour coordonnées $(1,1)$ et $(2,1)$.

En les prenant pour colonnes de $P$, on a $P^{-1}AP=\operatorname{diag}(2,3)$ avec

$$
P=\begin{pmatrix}1&2\\1&1\end{pmatrix}.
$$

$$
P^{-1}=\begin{pmatrix}-1&2\\1&-1\end{pmatrix}.
$$

Le produit $P\operatorname{diag}(e^{2t},e^{3t})P^{-1}$ donne

$$
\boxed{e_A(t)=\begin{pmatrix}
2e^{3t}-e^{2t}&2e^{2t}-2e^{3t}\\
e^{3t}-e^{2t}&2e^{2t}-e^{3t}
\end{pmatrix}}.
$$

> [!METHODE]
> Contrôler le calcul de $e_A(t)$ en évaluant la matrice et sa dérivée en $0$. On doit retrouver respectivement $I_n$ et $A$. Ces deux contrôles repèrent souvent une transposition ou une inversion de l'ordre de la base propre.

### Q8

> [!INDICATION]
> Dans la fonction suggérée par l'énoncé, dériver le produit du facteur exponentiel par le membre de droite de l'inégalité. Montrer sa monotonie.

> [!INDICATION]
> Intégrer l'équation satisfaite par $e_A(t)x$ avant de prendre les normes. Pour les temps négatifs, réécrire l'équation de la trajectoire observée à rebours.

#### Solution

**a)** Posons $H(t)=\alpha+\beta\int_0^t\phi(s)\,\mathrm ds$ et $F(t)=e^{-\beta t}H(t)$. La fonction $F$ est de classe $\mathcal C^1$ et

$$
F'(t)=\beta e^{-\beta t}\bigl(\phi(t)-H(t)\bigr).
$$

Par hypothèse $\phi(t)\le H(t)$, donc $F'(t)\le 0$. Il suit que $F(t)\le F(0)=\alpha$, puis

$$
\boxed{\phi(t)\le\alpha e^{\beta t}}.
$$

**b)** Si $A=0$, alors $e_0(t)=I_n$ et la borne est immédiate. Supposons $A\ne 0$, fixons $x\ne 0$ et posons $Y(t)=e_A(t)x$.

Pour $t\ge 0$, intégrons $Y'=AY$ et utilisons la majoration vectorielle de Q2. On obtient

$$
\|Y(t)\|\le\|x\|+|||A|||\int_0^t\|Y(s)\|\,\mathrm ds.
$$

Q8a donne $\|Y(t)\|\le\|x\|e^{|||A|||t}$, également vrai pour $x=0$. Pour les temps négatifs, la trajectoire $u\mapsto e_A(-u)x$ résout $Y'=-AY$ et vaut $x$ à l'instant zéro.

Ainsi $e_A(-u)=e_{-A}(u)$ et $|||-A|||=|||A|||$. En prenant le supremum sur la boule unité, on obtient dans les deux sens du temps

$$
\boxed{|||e_A(t)|||\le e^{|||A|||\,|t|}}.
$$

> [!METHODE]
> Dans la preuve de Grönwall, le membre de droite $H$ est dérivable dès que $\phi$ est continue. C'est l'inégalité $H'\le\beta H$ qu'on intègre. La même preuve fonctionne sur un segment $[0,T]$, ce qui servira en Q14c.

### Q9

> [!INDICATION]
> Appliquer le théorème fondamental de l'analyse à l'intégrale, puis dériver le produit. Utiliser la relation entre $e_A(t)$ et $e_A(-t)$.

> [!INDICATION]
> Soustraire deux solutions, puis chercher un facteur matriciel qui annule la dérivée du produit. Pour faire commuter $A$ avec le flot, dériver l'identité de Q6b en l'une des variables au temps zéro.

#### Solution

**a)** L'intégrande $s\mapsto e_A(-s)g(s)$ est continu sur $\mathbb R$. L'intégrale orientée existe pour tout $t$ et dépend de $t$ de façon $\mathcal C^1$. Posons

$$
Z(t)=e_A(t)\left(Z_0+\int_0^t e_A(-s)g(s)\,\mathrm ds\right).
$$

On a $Z(0)=Z_0$. En dérivant le produit, Q6 donne

$$
Z'(t)=AZ(t)+e_A(t)e_A(-t)g(t).
$$

D'où $Z'=AZ+g$, comme voulu.

**b)** Soit $\widetilde Z$ une autre solution sur $I$. La différence $D=\widetilde Z-Z$ vérifie $D'=AD$ et $D(0)=0$.

En dérivant en $s=0$ l'identité $e_A(t)e_A(s)=e_A(s)e_A(t)$, on obtient $e_A(t)A=Ae_A(t)$. Ainsi

$$
\frac{\mathrm d}{\mathrm dt}\bigl(e_A(-t)D(t)\bigr)
=-Ae_A(-t)D(t)+e_A(-t)AD(t).
$$

Ce membre est nul par commutation. Le produit est constant sur $I$ et vaut $0$ en $0$. L'inversibilité de $e_A(-t)$ donne **$\widetilde Z=Z$ sur $I$.**

> [!METHODE]
> Pour retrouver la formule sans la connaître, poser $Z(t)=e_A(t)U(t)$. La dérivation crée un terme $Ae_A(t)U(t)$ qui se simplifie avec $AZ(t)$. Il reste une équation pour $U'$ qu'on intègre à partir de $0$.

### Q10

> [!INDICATION]
> En a), le petit $o$ se teste en multipliant par $e^{at}$. Écrire l'équation satisfaite par la fonction ainsi pondérée.

> [!INDICATION]
> Intégrer à partir d'un temps au-delà duquel le second membre pondéré est petit. Dans le système triangulaire, repérer ensuite la coordonnée qui joue le rôle d'une équation sans second membre.

> [!INDICATION]
> En c), appliquer le résultat dans une base de trigonalisation. Pour contrôler le supremum sur la boule unité, décomposer le vecteur d'entrée dans la base canonique et borner chaque coefficient.

#### Solution

**a)** Posons $w(t)=e^{at}y(t)$, $h(t)=e^{at}g(t)$ et $\mu=-\lambda-a>0$. On a $w'=-\mu w+h$ et $h(t)\to 0$ à $+\infty$.

Pour $\varepsilon>0$, choisissons $M$ au-delà duquel $|h(s)|\le\varepsilon$.

En intégrant $(e^{\mu s}w(s))'=e^{\mu s}h(s)$ de $M$ à $t\ge M$, on obtient

$$
w(t)=e^{-\mu(t-M)}w(M)+\int_M^t e^{-\mu(t-s)}h(s)\,\mathrm ds.
$$

L'intégrale du noyau positif vaut $(1-e^{-\mu(t-M)})/\mu$, donc

$$
|w(t)|\le e^{-\mu(t-M)}|w(M)|+\frac{\varepsilon}{\mu}.
$$

La limite supérieure de $|w(t)|$ à l'infini est donc au plus $\varepsilon/\mu$, pour tout $\varepsilon>0$. On en déduit $w(t)\to 0$, soit **$y(t)=o_{+\infty}(e^{-at})$.**

**b)** La dernière coordonnée vérifie $Y_n'=\lambda_nY_n$ et $Y_n(t)=e^{\lambda_n t}Y_n(0)$. Elle est donc $o_{+\infty}(e^{-at})$ puisque $\lambda_n<-a$.

Supposons la propriété acquise pour toutes les coordonnées d'indice strictement supérieur à $i$. Le terme $g_i(t)=\sum_{j=i+1}^n A_{ij}Y_j(t)$ est de classe $\mathcal C^1$ et est lui aussi $o_{+\infty}(e^{-at})$. Comme

$$
Y_i'=\lambda_iY_i+g_i,
$$

Q10a donne la propriété pour $Y_i$. La récurrence descendante et l'inégalité $\|Y(t)\|\le\sum_{i=1}^n|Y_i(t)|$ donnent **$\|Y(t)\|=o_{+\infty}(e^{-at})$.**

**c)** Le polynôme caractéristique de $A$ est scindé sur $\mathbb R$, donc $A$ est trigonalisable sur ce corps. Il existe ainsi une matrice inversible $P$ telle que $T=P^{-1}AP$ soit triangulaire supérieure.

Choisissons $0<a<-\max_i\lambda_i$, où les $\lambda_i$ sont les coefficients diagonaux de $T$.

Par Q10b, chacune des colonnes $e_T(t)e_j$ est de norme $o_{+\infty}(e^{-at})$. Pour $\|x\|\le 1$, chaque coordonnée est de valeur absolue au plus $1$. En exprimant $e_T(t)x$ comme combinaison linéaire des colonnes de $e_T(t)$, on obtient

$$
\|e_T(t)x\|\le \sum_j\|e_T(t)e_j\|.
$$

Cette borne indépendante de $x$ donne $|||e_T(t)|||=o_{+\infty}(e^{-at})$. Puis $e_A(t)=Pe_T(t)P^{-1}$ par Q7a, de sorte que Q2 donne

$$
\boxed{|||e_A(t)|||=o_{+\infty}(e^{-at})}.
$$

> [!PIEGE]
> La convergence pour chaque donnée initiale n'autorise pas à passer directement au supremum sur toutes les données initiales unitaires. L'estimation par les $n$ colonnes isole une borne indépendante de ces données. La stricte inégalité $\lambda_i<-a$ laisse aussi une marge de décroissance pour les termes transmis entre coordonnées.

### Q11

> [!INDICATION]
> Appliquer le polynôme annulateur à un vecteur propre complexe. Utiliser ensuite la conjugaison des racines d'un polynôme réel.

> [!INDICATION]
> Exprimer la transposée de $A$ à l'aide de l'orthogonalité. Dériver le carré de la norme d'une solution et examiner le produit scalaire qui apparaît.

#### Solution

**a)** Toute valeur propre complexe $\lambda$ vérifie $\lambda^2=-1$, car $A^2=-I_n$. Le polynôme caractéristique est réel, donc ses racines non réelles viennent par paires conjuguées de même multiplicité.

**Les valeurs propres sont $i$ et $-i$. Chacune a pour multiplicité algébrique $n/2$, et $n$ est pair.**

**b)** L'orthogonalité donne $A^{\mathsf T}=A^{-1}$. Puis $A^2=-I_n$ donne $A^{-1}=-A$. Pour $Y(t)=e_A(t)x$, on a donc $\langle Y(t),AY(t)\rangle=0$. Il vient

$$
\frac{\mathrm d}{\mathrm dt}\|Y(t)\|^2=2\langle Y(t),AY(t)\rangle.
$$

La dérivée est nulle et $\|e_A(t)x\|=\|x\|$ pour tout $x$. En prenant le supremum sur la boule unité, on obtient

$$
\boxed{|||e_A(t)|||=1}.
$$

> [!PIEGE]
> La conservation de la norme du flot vient de l'antisymétrie du générateur. L'orthogonalité de $A$ sert ici à identifier sa transposée à son inverse, qui vaut $-A$ grâce à l'autre hypothèse.

## Troisième partie : linéarisation

**Différentiel et reste.** Le développement à l'ordre un d'un champ $\mathcal C^1$ en un équilibre s'écrit comme la somme de sa partie linéaire et d'un reste dont la norme est négligeable devant celle de l'écart à l'équilibre. Ce contrôle est uniforme sur une boule assez petite. Pour vérifier que la trajectoire reste assez proche pour l'utiliser, on cherchera une estimation valable jusqu'à un éventuel premier contact avec le bord.

Le produit scalaire donne aussi une information sans résoudre tout le système. On peut projeter la vitesse sur un vecteur fixe ou obtenir l'évolution de la distance à l'origine en dérivant son carré.

### Q12

> [!INDICATION]
> Utiliser la continuité de $f$ pour passer à la limite dans la vitesse, puis projeter sur $f(\ell)$. Intégrer une minoration de cette projection et comparer avec la convergence supposée de la trajectoire.

#### Solution

**a)** Par continuité de $f$ et puisque $Y'=f(Y)$, on a

$$
\lim_{t\to+\infty}\langle Y'(t),f(\ell)\rangle=\|f(\ell)\|^2.
$$

Sous l'hypothèse $f(\ell)\ne 0$, cette limite est positive. Il existe donc $M>0$ tel que pour tout $t\ge M$,

$$
\langle Y'(t),f(\ell)\rangle\ge\frac12\|f(\ell)\|^2.
$$

**b)** En intégrant de $M$ à $t$, on obtient

$$
\langle Y(t),f(\ell)\rangle\ge\langle Y(M),f(\ell)\rangle+\frac{t-M}{2}\|f(\ell)\|^2.
$$

**c)** Le membre de droite tend vers $+\infty$, tandis que celui de gauche tend vers $\langle\ell,f(\ell)\rangle$. Cette contradiction impose **$f(\ell)=0$.**

> [!METHODE]
> Une vitesse ayant une projection uniformément positive finit par produire un déplacement arbitrairement grand dans cette direction. L'équation et la continuité de $f$ donnent ici la limite de la vitesse, ce qui justifie la minoration intégrée.

### Q13

> [!INDICATION]
> Isoler la partie linéaire, dont la matrice représente un quart de tour. Chercher une solution matricielle à l'aide des fonctions trigonométriques.

> [!INDICATION]
> Calculer la dérivée de la norme au carré en distinguant la contribution de la rotation de celle du terme radial. Si la norme ne s'annule pas, chercher une puissance du carré de la norme dont la dérivée soit constante.

#### Solution

**a)** Posons

$$
J=\begin{pmatrix}0&1\\-1&0\end{pmatrix}.
$$

Pour $\alpha=0$, le système est linéaire et le théorème 1 donne $I=\mathbb R$. La matrice $R(t)=\cos(t)I_2+\sin(t)J$ vérifie $R'(t)=JR(t)$ car $J^2=-I_2$. Comme $R(0)=I_2$, l'unicité donne

$$
\boxed{Y(t)=
\begin{pmatrix}\cos t&\sin t\\-\sin t&\cos t\end{pmatrix}Y_0}.
$$

Si $Y_0\ne 0$, la trajectoire est **le cercle de centre $0$ et de rayon $\|Y_0\|$, parcouru dans le sens horaire**. Si $Y_0=0$, elle se réduit à l'origine.

**b)** Pour tout $\alpha$, écrivons $Y'=JY+\alpha\|Y\|^2Y$. Le produit scalaire de $2Y$ avec cette expression de $Y'$ donne la dérivée de $r(t)=\|Y(t)\|^2$. Comme $J$ est antisymétrique,

$$
r'(t)=2\alpha r(t)^2.
$$

Si $Y_0=0$, la solution est nulle. Sinon, $Y$ ne peut atteindre l'origine sur $I$, par unicité au temps d'un éventuel contact avec l'équilibre.

On peut donc dériver $1/r$ sur $I$. Sa dérivée vaut $-2\alpha$, d'où

$$
\frac{1}{r(t)}=\frac{1}{\|Y_0\|^2}-2\alpha t.
$$

Pour $\alpha<0$, la solution est définie sur $[0,+\infty[$ par l'hypothèse admise. Le membre de droite tend vers $+\infty$, donc $r(t)\to 0$ et **$Y(t)\to 0$**.

**c)** Avec $\alpha>0$ et $Y_0\ne 0$, reprenons la formule pour le réciproque de $r$. Son membre de droite vaut $2\alpha(T-t)$, où $T=1/(2\alpha\|Y_0\|^2)$. Si $[0,T[\subset I$, on a

$$
\|Y(t)\|=\frac{1}{\sqrt{2\alpha(T-t)}}.
$$

Ainsi **$\|Y(t)\|\to +\infty$ lorsque $t\to T^-$**. Pour tout $t\in I$, $1/r(t)$ est strictement positif, ce qui entraîne **$I\subset ]-\infty,T[$**.

> [!METHODE]
> Pour $Y\ne 0$, les vecteurs $JY$ et $Y$ sont orthogonaux. Le premier est tangent au cercle passant par $Y$ et le second est radial. Pour étudier la distance à l'origine, le produit scalaire avec $Y$ élimine donc la contribution tangentielle.

### Q14

> [!INDICATION]
> Retrouver la valeur de $f(0)$ par continuité. Soustraire ensuite la partie linéaire du champ et traiter le reste évalué le long de la trajectoire comme un second membre.

> [!INDICATION]
> Combiner la variation des constantes avec Q10c. Multiplier l'inégalité obtenue par une exponentielle pour se ramener à Q8a et choisir une taille du reste compatible avec la décroissance.

> [!INDICATION]
> Appliquer cette estimation jusqu'à un éventuel premier temps d'atteinte du bord de la boule. Si l'intervalle maximal avait une borne supérieure finie, examiner ce qu'implique le confinement pour la dérivée. En d), déplacer l'équilibre à l'origine.

#### Solution

**a)** L'hypothèse sur le reste et la continuité de $f$ donnent $f(0)=0$. On a donc $\|f(x)-f(0)-Ax\|=o(\|x\|)$. C'est la caractérisation du différentiel en $0$, dont **la matrice jacobienne est $A$**.

**b)** Par Q10c et par continuité sur les segments, il existe $a>0$ et $K\ge 1$ tels que pour tout $u\ge 0$,

$$
|||e_A(u)|||\le Ke^{-au}.
$$

Écrivons $R(x)=f(x)-Ax$. Sur $I$, la dérivée de $e_A(-s)Y(s)$ vaut $e_A(-s)R(Y(s))$ par la commutation établie en Q9b. En intégrant puis en utilisant Q6b, on obtient pour $t\in I$

$$
Y(t)=e_A(t)Y_0+\int_0^t e_A(t-s)R(Y(s))\,\mathrm ds.
$$

Pour $t>0$ et sous la condition demandée $\|R(Y(s))\|\le\varepsilon\|Y(s)\|$ sur $[0,t]$, il vient

$$
\boxed{\|Y(t)\|\le Ke^{-at}\left(\|Y_0\|+\int_0^t e^{as}\varepsilon\|Y(s)\|\,\mathrm ds\right)}.
$$

Le calcul s'applique à tout $t>0$ appartenant à $I$.

**c)** Prenons $\varepsilon=a/(2K)$ et $b=a/2$. Il existe $\rho>0$ tel que $\|R(x)\|\le\varepsilon\|x\|$ pour $\|x\|\le\rho$.

Posons $\delta=\rho/(2K)$ et supposons $\|Y_0\|\le\delta$.

Considérons un segment $[0,t]\subset I$ sur lequel $\|Y(s)\|\le\rho$. Pour $u\in[0,t]$, posons $v(u)=e^{au}\|Y(u)\|$. L'estimation de Q14b devient

$$
v(u)\le K\|Y_0\|+K\varepsilon\int_0^u v(s)\,\mathrm ds.
$$

En appliquant l'argument de Q8a sur $[0,t]$, on obtient

$$
\|Y(t)\|\le K\|Y_0\|e^{-bt}.
$$

Si la trajectoire atteignait la sphère de rayon $\rho$, la continuité fournirait un premier temps de contact. L'estimation à cet instant donnerait $\|Y(t)\|\le K\delta=\rho/2$, contradiction. La trajectoire vérifie donc l'estimation sur $I\cap[0,+\infty[$.

Si $T_+=\sup I$ était fini, la trajectoire resterait dans la boule fermée de rayon $\rho$ jusqu'à cet instant. Le théorème des bornes atteintes donne une borne $M$ de $x\mapsto\|f(x)\|$ sur cette boule. Ainsi $\|Y'(t)\|\le M$.

Chaque coordonnée de $Y(t)$, augmentée de $Mt$, est donc croissante et bornée sur $[0,T_+[$. La trajectoire admet ainsi une limite $L$ en $T_+$.

Le théorème 1 fournit une solution issue de $L$ au temps $T_+$, que l'on raccorde à la trajectoire à droite de cet instant. À gauche, $Y'$ tend vers $f(L)$. Le théorème des accroissements finis appliqué aux coordonnées de la trajectoire prolongée par continuité donne la dérivée à gauche au raccord.

Cette dérivée et celle de la nouvelle solution valent toutes deux $f(L)$. Le prolongement est donc de classe $\mathcal C^1$ et contredit la maximalité. Ainsi $[0,+\infty[\subset I$ et, avec $C=K\delta>0$,

$$
\boxed{\|Y(t)\|\le Ce^{-bt}}
$$

pour tout $t\ge 0$ et toute donnée initiale de norme au plus $\delta$.

**d)** Posons $u=y-1$ et $v=z-1$. Le champ du système translaté est

$$
F(u,v)=\begin{pmatrix}-u(1+u)(1+v)\\u-v\end{pmatrix}.
$$

Sa jacobienne en l'origine est

$$
A=\begin{pmatrix}-1&0\\1&-1\end{pmatrix}.
$$

Les deux valeurs propres de $A$ sont égales à $-1$. Le reste $(-u^2-uv-u^2v,0)$ est d'ordre au moins deux en $(u,v)$.

La condition de l'énoncé est exactement $\|(u(0),v(0))\|\le\delta$. L'estimation de Q14c, obtenue par premier contact, s'applique à la solution translatée définie sur $[0,+\infty[$. Pour $\delta>0$ assez petit, elle tend vers l'origine. **On obtient $(y(t),z(t))\to (1,1)$ à $+\infty$.**

> [!PIEGE]
> La petite taille de $Y_0$ garantit la petitesse du reste seulement au voisinage de l'instant initial. Appliquer la majoration jusqu'au premier contact éventuel avec la sphère, puis montrer qu'à cet instant la norme serait strictement plus petite que le rayon. La marge entre les deux rayons rend cette étape possible.

## Bilan

- **Existence et unicité (Q3–Q6).** Revoir le rôle de l'instant initial dans un problème de Cauchy. L'unicité interdit une rencontre avec une solution d'équilibre et permet de décomposer une évolution en deux étapes de temps. La maximalité intervient quand on dispose d'une solution qui prolonge celle étudiée.
- **Réduction et estimations (Q7–Q11).** S'entraîner à calculer le flot en base propre, à retrouver la variation des constantes et à lire un système triangulaire de bas en haut. Le passage des colonnes à la norme d'opérateur et la preuve de Grönwall sur un segment sont réutilisables dès qu'un problème demande une borne uniforme.
- **Stabilité locale (Q12–Q14).** Pour contrôler une norme, essayer d'abord de dériver son carré. Pour un champ linéarisé, identifier le taux de décroissance de la partie linéaire, puis quantifier la petite taille du reste sur une boule. Enchaîner la borne jusqu'au premier contact, l'exclusion de ce contact et le prolongement obtenu en bornant la dérivée. En Q14d, la translation de l'équilibre et le calcul de la jacobienne suffisent à réutiliser cet argument.
