# Bac général Terminale — Mathématiques (spécialité) — Métropole, Antilles-Guyane jour 1 2024 · Corrigé guidé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | GPT-6.2 Sol | max · standard | non renseignée | — |
| Révision | GPT-6.3 Astra | ultra · standard | 15/12/2026 | [voir le diff](https://github.com/knoel99/corriges-concours/commit/7aa371962c8cd0af9e21185b5aed8b0ee6e9732f#diff-f35dad4f384f2cf5cc466d3fc3d6a9c4a9bde29493a32c219569ec3199620754) |

## Présentation du sujet

L’épreuve du 19 juin 2024 dure quatre heures. La calculatrice en mode examen et la calculatrice sans mémoire de type collège sont autorisées. Les quatre exercices indépendants sont obligatoires.

- **Exercice 1 (4 points)** — Quatre affirmations à justifier sur l’exponentielle, la dérivation d’un produit et la convergence ou la monotonie de suites.
- **Exercice 2 (5 points)** — L’arbre de probabilités fournit le paramètre de la loi binomiale. Le caractère entier du délai est déterminant dans la dernière question.
- **Exercice 3 (5 points)** — Les calculs sur les plans et les projections orthogonales préparent l’utilisation de deux bases du même tétraèdre.
- **Exercice 4 (6 points)** — Le signe d’une fonction éclaire les variations d’une autre. Le calcul d’aire demande une intégration par parties.

Les affirmations de l’exercice 1, l’arbre et les dérivées de l’exercice 4 offrent des entrées rapides. Garder un temps de relecture pour les arrondis, le sens des inégalités et les bornes d’intégration.

## Exercice 1

Pour établir qu’une affirmation générale est vraie, il faut la démontrer à partir des hypothèses. Pour établir qu’elle est fausse, il suffit d’un contre-exemple qui respecte ces hypothèses.

### Q1 — Affirmation 1

> [!INDICATION]
> Réécrire l’exponentielle d’exposant négatif sous forme de quotient, puis utiliser les croissances comparées.

#### Solution

Par croissance comparée de l’exponentielle et de la fonction identité,

$$\lim_{x\to+\infty}\frac{x}{\mathrm e^x}=0$$

Comme $f(x)=5x/\mathrm e^x$, il vient

$$\lim_{x\to+\infty}f(x)=0$$

**Affirmation 1 vraie.** La courbe $C_f$ a pour asymptote horizontale en $+\infty$ l’axe des abscisses, d’équation $y=0$.

> [!METHODE]
> Une limite finie $\ell$ dans l’une des directions de l’infini suffit à obtenir une asymptote horizontale d’équation $y=\ell$ dans cette direction.

### Q1 — Affirmation 2

> [!INDICATION]
> Calculer la dérivée de $f$ avec la règle du produit, puis remplacer $y'$ et $y$ par les expressions correspondantes dans l’équation.

#### Solution

La règle du produit $(uv)'=u'v+uv'$ et la dérivée de $x\mapsto\mathrm e^{-x}$, qui vaut $-\mathrm e^{-x}$, donnent pour tout réel $x$

$$f'(x)=5\mathrm e^{-x}-5x\mathrm e^{-x}$$

En ajoutant $f(x)$, les termes en $x\mathrm e^{-x}$ s’annulent.

$$f'(x)+f(x)=5\mathrm e^{-x}$$

**Affirmation 2 vraie.** L’égalité est vérifiée pour tout $x$ dans le domaine indiqué.

### Q2 — Affirmation 3

> [!INDICATION]
> Vérifier si les hypothèses du théorème des gendarmes sont réunies.

> [!INDICATION]
> Pour chercher un contre-exemple, prendre des bornes constantes et faire alterner deux valeurs pour la suite intermédiaire.

#### Solution

Pour tout $n$, fixons $u_n=-1$, $w_n=1$ et $v_n=(-1)^n$. Les deux bornes ont les limites prescrites et l’encadrement est vérifié. Les termes de rang pair valent $1$ et ceux de rang impair valent $-1$. Une suite convergente aurait la même limite le long de ces deux suites de rangs.

**Affirmation 3 fausse.**

> [!METHODE]
> Dans le théorème des gendarmes, les deux suites qui encadrent la troisième doivent converger vers une même limite. Vérifier cette égalité avant d’appliquer le théorème.

### Q2 — Affirmation 4

> [!INDICATION]
> Comparer chaque terme de $(u_n)$ et de $(w_n)$ au premier terme de sa suite, puis utiliser l’encadrement de $(v_n)$.

#### Solution

La croissance de $(u_n)$ donne $u_0\le u_n$. On combine avec $u_n\le v_n$.

$$u_0\le v_n$$

La décroissance de $(w_n)$ donne $w_n\le w_0$. On combine avec $v_n\le w_n$.

$$v_n\le w_0$$

**Affirmation 4 vraie.** Ces deux inégalités valent pour tout entier naturel $n$.

## Exercice 2

Les six premières questions portent sur la satisfaction des clients, les deux dernières sur les délais de livraison des achats sur internet. **Rappel de cours.** Dans un arbre, on multiplie les probabilités sur un chemin et on additionne celles des chemins qui réalisent l’événement étudié.

### Q1

> [!INDICATION]
> Placer les parts de vente sur le premier niveau. Au second niveau, compléter chaque paire de branches pour que la somme de ses probabilités vaille $1$.

#### Solution

Après chaque canal, les deux branches ont pour poids les probabilités conditionnelles de $S$ et de $\overline S$. Par exemple, après $I$, on retranche $0{,}75$ à $1$ pour obtenir le poids de la branche « non S ».

~~~text
Client choisi
├─ 0,60 → I
│  ├─ 0,75 → S
│  └─ 0,25 → non S
├─ 0,30 → M
│  ├─ 0,90 → S
│  └─ 0,10 → non S
└─ 0,10 → G
   ├─ 0,80 → S
   └─ 0,20 → non S
~~~

### Q2

> [!INDICATION]
> Suivre le chemin qui réalise simultanément les deux événements et relever le poids de chacune de ses branches.

#### Solution

Le chemin qui réalise $I\cap S$ passe par $I$ puis par $S$.

$$P(I\cap S)=P(I)\,P(S\mid I)$$

Le produit des poids $0{,}60$ et $0{,}75$ donne

$$\boxed{P(I\cap S)=0{,}45}$$

### Q3

> [!INDICATION]
> Relever tous les chemins qui se terminent en $S$ et appliquer la formule des probabilités totales.

#### Solution

Les événements $I$, $M$ et $G$ forment une partition. La formule des probabilités totales donne

$$P(S)=P(I\cap S)+P(M\cap S)+P(G\cap S)$$

Chaque probabilité d’intersection est le produit des poids sur le chemin correspondant.

$$P(S)=0{,}60\times0{,}75+0{,}30\times0{,}90+0{,}10\times0{,}80$$

Les trois contributions valent $0{,}45$, $0{,}27$ et $0{,}08$.

$$\boxed{P(S)=0{,}8}$$

### Q4

> [!INDICATION]
> Repérer l’information déjà acquise sur le client. Elle désigne l’événement qui conditionne la probabilité demandée.

> [!INDICATION]
> Exprimer la probabilité conditionnelle à l’aide des probabilités calculées aux deux questions précédentes.

#### Solution

Le client est choisi parmi les clients satisfaits. Comme $P(S)>0$, la définition de la probabilité conditionnelle donne

$$P(I\mid S)=\frac{P(I\cap S)}{P(S)}$$

$$P(I\mid S)=\frac{0{,}45}{0{,}8}$$

La valeur exacte est $0{,}5625$. Avec l’arrondi usuel au millième,

$$\boxed{P(I\mid S)\approx 0{,}563}$$

> [!PIEGE]
> $P(S\mid I)$ concerne les clients qui ont acheté sur internet. Dans $P(I\mid S)$, le groupe de référence est celui des clients satisfaits.

### Q5.a

> [!INDICATION]
> Identifier un succès lors d’un appel, puis examiner les effets de la remise sur la répétition des appels.

#### Solution

Un appel a deux issues selon que le client est satisfait ou insatisfait. La probabilité du succès « client satisfait » est $P(S)=0{,}8$. L’assimilation à des tirages avec remise garantit que les épreuves ont toutes cette même probabilité de succès et sont indépendantes. Comme $X$ compte les succès parmi les 30 épreuves de Bernoulli,

$$\boxed{X\sim\mathcal B(30\,;0{,}8)}$$

### Q5.b

> [!INDICATION]
> Traduire « au moins » en valeurs possibles de $X$. En cas d’utilisation de la fonction binomiale cumulée de la calculatrice, repérer la dernière valeur exclue.

#### Solution

Soit $A$ l’événement « au moins 25 clients sont satisfaits ». Les valeurs qui réalisent $A$ vont de 25 à 30, bornes incluses.

Le coefficient $\binom{30}{k}$ compte les choix des $k$ succès. Chaque configuration de $k$ succès a une probabilité $(0{,}8)^k(0{,}2)^{30-k}$.

$$P(A)=\sum_{k=25}^{30}\binom{30}{k}(0{,}8)^k(0{,}2)^{30-k}$$

On peut calculer cette somme ou prendre le complément de la probabilité cumulée jusqu’à $24$. La valeur obtenue est d’environ $0{,}427512$.

$$\boxed{P(A)\approx 0{,}428}$$

### Q6

> [!INDICATION]
> Écrire l’événement contraire de « au moins un client est insatisfait ».

> [!INDICATION]
> Une fois l’inéquation ramenée à une puissance, utiliser le logarithme et contrôler le signe du coefficient de $n$.

#### Solution

Dans un échantillon de $n$ clients, l’événement contraire est « tous les clients sont satisfaits ». Par indépendance, il a pour probabilité $(0{,}8)^n$. La condition demandée est donc

$$1-(0{,}8)^n>0{,}99$$

$$(0{,}8)^n<0{,}01$$

Le logarithme est strictement croissant sur les réels strictement positifs et $\ln((0{,}8)^n)=n\ln(0{,}8)$. On obtient

$$n\ln(0{,}8)<\ln(0{,}01)$$

Puisque $\ln(0{,}8)<0$, diviser par ce nombre inverse le sens de l’inégalité.

$$n>\frac{\ln(0{,}01)}{\ln(0{,}8)}$$

Le quotient vaut environ $20{,}638$, donc **21 clients** constituent le plus petit échantillon admissible.

### Q7.a

> [!INDICATION]
> Rappeler les règles d’espérance et de variance d’une somme. Repérer celle qui utilise l’indépendance donnée dans l’énoncé.

#### Solution

Comme $T=T_1+T_2$, la linéarité de l’espérance donne

$$E(T)=E(T_1)+E(T_2)$$

$$\boxed{E(T)=7\ \mathrm{j}}$$

L’indépendance de $T_1$ et $T_2$ permet d’additionner leurs variances.

$$V(T)=V(T_1)+V(T_2)$$

$$\boxed{V(T)=3\ \mathrm{j}^2}$$

### Q7.b

> [!INDICATION]
> Avec la moyenne comme centre, décrire les délais entiers qui se trouvent en dehors de l’intervalle demandé.

> [!INDICATION]
> Appliquer l’inégalité de Bienaymé–Tchebychev au plus petit écart à la moyenne qui place le délai en dehors de cet intervalle.

#### Solution

Soit $A$ l’événement « le délai est de 5 à 9 jours, bornes incluses ». Le délai est entier et sa moyenne vaut $7$ jours. L’écart à la moyenne est donc au plus $2$ dans $A$ et au moins $3$ dans $\overline A$.

Pour tout $a>0$, l’inégalité de Bienaymé–Tchebychev majore la probabilité d’un écart d’au moins $a$ à l’espérance par la variance divisée par $a^2$. En choisissant $a=3$,

$$P(\overline A)\le\frac{V(T)}{3^2}$$

$$P(\overline A)\le\frac13$$

La probabilité cherchée vaut $1-P(\overline A)$. On en déduit

$$\boxed{P(A)\ge\frac23}$$

> [!METHODE]
> Pour une variable à valeurs entières, traduire exactement les bornes de l’événement avant d’appliquer l’inégalité. Ici, les premières durées exclues sont $4$ et $10$ jours, à trois jours de la moyenne.

## Exercice 3

La projection orthogonale de $B$ sur $(CAD)$ donne l’angle droit nécessaire au calcul de l’aire de $ABH$. Avec deux bases du tétraèdre, on relie son volume à deux hauteurs.

### Q1.a

> [!INDICATION]
> Construire deux vecteurs non colinéaires du plan $(CAD)$ et calculer leur produit scalaire avec $\vec n_1$.

#### Solution

Les vecteurs du plan $\overrightarrow{CA}$ et $\overrightarrow{CD}$ ont respectivement pour coordonnées $(5\,;5\,;-10)$ et $(0\,;0\,;-\frac{25}{2})$. Le second est vertical et non nul. Le premier a une coordonnée horizontale non nulle. Ils sont donc non colinéaires. Avec les coordonnées $(1\,;-1\,;0)$ de $\vec n_1$, on calcule

$$\vec n_1\cdot\overrightarrow{CA}=5-5$$

$$\vec n_1\cdot\overrightarrow{CD}=0$$

Les deux produits scalaires sont nuls. **Le vecteur $\vec n_1$ est normal au plan $(CAD)$.**

> [!METHODE]
> Pour démontrer qu’un vecteur non nul est normal à un plan, il suffit de prouver son orthogonalité à deux vecteurs non colinéaires de ce plan.

### Q1.b

> [!INDICATION]
> Utiliser les coordonnées du vecteur normal comme coefficients de $x$, $y$ et $z$, puis déterminer le terme constant grâce à un point du plan.

#### Solution

Pour un plan de vecteur normal $(a\,;b\,;c)$, une équation cartésienne s’écrit $ax+by+cz+d=0$. Ici, $\vec n_1$ donne $x-y+d=0$. Le point $C(0\,;0\,;10)$ appartient au plan. En substituant ses coordonnées, on trouve $d=0$.

$$\boxed{(CAD)\colon x-y=0}$$

### Q2.a

> [!INDICATION]
> Remplacer les coordonnées dans l’équation du plan par celles de la représentation paramétrique de la droite.

#### Solution

Pour que le point de paramètre $t$ de $\mathcal D$ appartienne à $(CAD)$, ses deux premières coordonnées doivent coïncider.

$$\frac52t=5-\frac52t$$

En regroupant les termes en $t$, on obtient $5t=5$. On reporte $t=1$ dans la représentation paramétrique et on trouve **$H(\frac52\,;\frac52\,;0)$**.

### Q2.b

> [!INDICATION]
> Comparer le vecteur $\overrightarrow{BH}$ à un vecteur normal au plan qui contient $H$.

#### Solution

On soustrait les coordonnées de $B$ à celles de $H$.

$$\overrightarrow{BH}=\begin{pmatrix}\frac52\\-\frac52\\0\end{pmatrix}$$

On reconnaît le vecteur normal établi en Q1.a, multiplié par $\frac52$.

$$\overrightarrow{BH}=\frac52\vec n_1$$

Le point $H$ appartient au plan $(CAD)$ et la droite $(BH)$ est perpendiculaire à ce plan. Ces deux propriétés établissent que **$H$ est le projeté orthogonal de $B$ sur $(CAD)$.**

### Q3.a

> [!INDICATION]
> Repérer quel côté du triangle est porté par la perpendiculaire au plan $(CAD)$ et quel côté est contenu dans ce plan.

#### Solution

Les deux points $A$ et $H$ sont dans $(CAD)$. La droite $(AH)$ est donc contenue dans ce plan.

D’après Q2.b, $(BH)$ est perpendiculaire à ce plan et coupe $(AH)$ en $H$.

**Le triangle $ABH$ est rectangle en $H$.**

### Q3.b

> [!INDICATION]
> Calculer les longueurs des deux côtés qui forment l’angle droit à l’aide des coordonnées.

#### Solution

Les vecteurs $\overrightarrow{HA}$ et $\overrightarrow{BH}$ ont une cote nulle et deux coordonnées horizontales de valeur absolue $\frac52$. La norme en repère orthonormé donne une même longueur $\frac{5\sqrt2}{2}$ pour les deux côtés. L’aire est la moitié du produit de ces longueurs.

$$\mathcal A_{ABH}=\frac12\left(\frac{5\sqrt2}{2}\right)^2$$

$$\boxed{\mathcal A_{ABH}=\frac{25}{4}}$$

Le résultat est exprimé en unités d’aire.

### Q4.a

> [!INDICATION]
> Identifier le plan de la face opposée au sommet $C$ à l’aide de la cote de ses trois sommets.

#### Solution

Les points $A$, $B$ et $H$ sont non alignés et de cote nulle. Le plan $(ABH)$ est donc d’équation $z=0$.

La droite $(CO)$ est dirigée par $\vec k$, vecteur normal à ce plan, et le rencontre en $O$.

**La droite $(CO)$ est la hauteur du tétraèdre issue de $C$.**

> [!METHODE]
> La hauteur perpendiculaire à une face est définie à l’aide du plan de cette face. Son pied peut se trouver en dehors du triangle.

### Q4.b

> [!INDICATION]
> Associer l’aire trouvée pour $ABH$ à la longueur de la hauteur issue de $C$.

#### Solution

La base $ABH$ a pour aire $\frac{25}{4}$. La longueur de la hauteur est $CO=10$, d’après la cote de $C$. La formule du volume du tétraèdre donne

$$V=\frac13\mathcal A_{ABH}\cdot CO$$

$$\boxed{V=\frac{125}{6}}$$

Le résultat est exprimé en unités de volume.

### Q5

> [!INDICATION]
> Choisir la face dont le plan intervient dans la distance demandée et écrire le volume avec cette face pour base.

> [!INDICATION]
> Calculer l’aire de cette nouvelle base à l’aide de l’angle droit admis dans l’énoncé.

#### Solution

Pour la base $ABC$, la hauteur a pour longueur la distance $d$ de $H$ au plan $(ABC)$. L’angle droit en $B$ permet d’utiliser les longueurs $AB=5$ et

$$BC=\sqrt{5^2+10^2}$$

La base a pour aire

$$\mathcal A_{ABC}=\frac{AB\cdot BC}{2}$$

$$\mathcal A_{ABC}=\frac{25\sqrt5}{2}$$

On reprend le volume $V$ déjà établi avec la base $ABH$.

$$d=\frac{3V}{\mathcal A_{ABC}}$$

$$d=\frac{5}{\sqrt5}$$

$$\boxed{d=\sqrt5}$$

## Exercice 4 — Partie A — Étude de la fonction $f$

On étudie $f$ sur les réels strictement positifs. Le signe de la dérivée première renseigne sur la monotonie et celui de la dérivée seconde sur la convexité.

### Q1.a

> [!INDICATION]
> Examiner séparément le terme affine et le logarithme à chaque borne du domaine.

#### Solution

À l’approche de $0$ par valeurs positives, $x-2$ tend vers $-2$ et $\frac12\ln x$ tend vers $-\infty$.

$$\boxed{\lim_{x\to0^+}f(x)=-\infty}$$

En $+\infty$, le terme $x-2$ et la moitié du logarithme tendent tous deux vers $+\infty$.

$$\boxed{\lim_{x\to+\infty}f(x)=+\infty}$$

### Q1.b

> [!INDICATION]
> Dériver les termes de $f$ puis mettre la somme au dénominateur $2x$.

#### Solution

Sur $]0\,;+\infty[$, la dérivée de $x-2$ vaut $1$ et celle de $\ln x$ vaut $1/x$. Par linéarité de la dérivation,

$$f'(x)=1+\frac{1}{2x}$$

En écrivant $1$ sous la forme $\frac{2x}{2x}$, on obtient

$$\boxed{f'(x)=\frac{2x+1}{2x}}$$

### Q1.c

> [!INDICATION]
> Étudier le signe du numérateur et du dénominateur de $f'$ sur le domaine de $f$.

#### Solution

Pour $x>0$, le numérateur et le dénominateur de $f'(x)$ sont strictement positifs. La dérivée est strictement positive, donc **$f$ est strictement croissante sur $]0\,;+\infty[$.**

### Q1.d

> [!INDICATION]
> Reprendre la forme de $f'$ avec le terme en $1/x$, puis appliquer le critère de convexité lié à la dérivée seconde.

#### Solution

En dérivant $f'(x)=1+\frac{1}{2x}$, on obtient

$$f''(x)=-\frac{1}{2x^2}$$

Comme $x^2>0$ sur le domaine, $f''$ est strictement négative. La dérivée première est donc strictement décroissante, ce qui établit que **$f$ est strictement concave sur $]0\,;+\infty[$.**

### Q2.a

> [!INDICATION]
> Évaluer la fonction aux extrémités de l’intervalle proposé. Utiliser la continuité pour l’existence, puis les variations sur le domaine pour l’unicité.

#### Solution

La fonction $f$ est continue sur $[1\,;2]$ puisqu’elle est dérivable sur $]0\,;+\infty[$. Comme $\ln 1=0$, on a

$$f(1)=-1$$

$$f(2)=\frac12\ln 2$$

Le signe change entre $1$ et $2$. Le théorème des valeurs intermédiaires donne un zéro $\alpha$ dans $]1\,;2[$ et la stricte croissance établie en Q1.c assure son unicité sur le domaine.

**L’équation $f(x)=0$ a une unique solution sur $]0\,;+\infty[$, et celle-ci appartient à $]1\,;2[$.**

### Q2.b

> [!INDICATION]
> Comparer $f(x)$ à $f(\alpha)$ en utilisant la stricte croissance.

#### Solution

À gauche de $\alpha$, la stricte croissance donne $f(x)<f(\alpha)$. À droite de $\alpha$, elle donne $f(x)>f(\alpha)$. La valeur de référence $f(\alpha)$ est nulle.

$$
\begin{array}{c|ccc}
x & ]0\,;\alpha[ & \alpha & ]\alpha\,;+\infty[ \\
\hline
\text{Signe de } f(x) & - & 0 & +
\end{array}
$$

### Q2.c

> [!INDICATION]
> Écrire l’équation vérifiée par $\alpha$ en remplaçant $f$ par son expression, puis isoler le terme logarithmique.

#### Solution

Par définition, $f(\alpha)=0$. En transposant le terme affine, on obtient

$$\frac12\ln\alpha=2-\alpha$$

La multiplication par $2$ fournit

$$\boxed{\ln\alpha=2(2-\alpha)}$$

## Exercice 4 — Partie B — Étude de la fonction $g$

La dérivée de $g$ fait intervenir $f$ calculée à l’inverse de $x$. Le signe de $f$ établi en partie A peut ainsi être exploité sur l’intervalle $]0\,;1]$.

### Q1

> [!INDICATION]
> Appliquer la règle du produit à $x^2\ln x$ puis regrouper les termes proportionnels à $x$.

> [!INDICATION]
> Écrire séparément $x f(1/x)$ et utiliser la propriété logarithmique de l’inverse.

#### Solution

La dérivation terme à terme de $g$ donne, pour $x\in]0\,;1]$,

$$g'(x)=-\frac74x+1-\frac14\left(2x\ln x+x^2\frac1x\right)$$

Puisque $x^2/x$ vaut $x$, on a

$$g'(x)=1-2x-\frac12x\ln x$$

Par définition de $f$, on obtient aussi

$$x f(1/x)=x\left(\frac1x-2+\frac12\ln(1/x)\right)$$

Pour $x>0$, la propriété $\ln(1/x)=-\ln x$ donne

$$x f(1/x)=1-2x-\frac12x\ln x$$

Les deux expressions coïncident.

$$\boxed{g'(x)=x f(1/x)}$$

### Q2.a

> [!INDICATION]
> Comparer $1/x$ à $\alpha$ pour la valeur de $x$ indiquée, puis revenir au tableau de signes de $f$.

#### Solution

Pour $x\in]0\,;1/\alpha[$, on multiplie $x<1/\alpha$ par le nombre positif $\alpha$. On divise ensuite par $x$, qui est positif. Il vient

$$\frac1x>\alpha$$

D’après la partie A, $f$ est strictement positive pour tout argument supérieur à $\alpha$. Ainsi,

$$\boxed{f(1/x)>0}$$

### Q2.b

> [!INDICATION]
> Passer du signe donné dans le tableau au signe de $g'$ en tenant compte du facteur $x$.

#### Solution

Le facteur $x$ est strictement positif sur $]0\,;1]$. D’après la formule de Q1, $g'$ a le signe de $f(1/x)$, donné par l’énoncé. On en déduit le sens des flèches.

$$
\begin{array}{c|ccccc}
x & 0\ \text{(exclu)} & & 1/\alpha & & 1 \\
\hline
\text{Signe de } g'(x) & & + & 0 & - & \\
\hline
\text{Variations de } g & & \nearrow & & \searrow &
\end{array}
$$

## Exercice 4 — Partie C — Un calcul d’aire

On compare les ordonnées de deux courbes à la même abscisse. L’écart vertical fournit la fonction à intégrer entre les deux droites délimitant le domaine.

### Q1.a

> [!INDICATION]
> Soustraire l’ordonnée de la parabole à celle de $C_g$ et utiliser le signe du logarithme sur l’intervalle étudié.

#### Solution

Soit $p$ la fonction représentée par la parabole $\mathcal P$. Les termes affines et quadratiques s’éliminent dans la différence.

$$g(x)-p(x)=-\frac14x^2\ln x$$

Les deux facteurs, $-\frac14 x^2$ et $\ln x$, sont négatifs sur $]0\,;1[$. En $1$, le logarithme est nul et les ordonnées sont égales.

**$C_g$ est au-dessus de $\mathcal P$ sur $]0\,;1[$ et les courbes se rejoignent à l’abscisse $1$.**

### Q1.b

> [!INDICATION]
> Dans le produit à intégrer, choisir le facteur à dériver pour que le logarithme disparaisse de l’intégrale restante.

> [!INDICATION]
> Évaluer les termes aux bornes à l’aide des propriétés du logarithme, puis utiliser l’identité obtenue en partie A.

#### Solution

Posons

$$J=\int_{1/\alpha}^{1}x^2\ln x\,\mathrm dx$$

Sur l’intervalle $[1/\alpha\,;1]$, le logarithme est dérivable et sa dérivée vaut $1/x$. Une primitive de $x^2$ est $x^3/3$. Par intégration par parties,

$$J=\left[\frac{x^3}{3}\ln x\right]_{1/\alpha}^{1}-\int_{1/\alpha}^{1}\frac{x^3}{3}\frac1x\,\mathrm dx$$

Le produit sous la seconde intégrale se réduit à $x^2/3$. On en tire

$$J=\left[\frac{x^3}{3}\ln x-\frac{x^3}{9}\right]_{1/\alpha}^{1}$$

La valeur du crochet en $1$ vaut $-\frac19$. À la borne $1/\alpha$, on utilise $\ln(1/\alpha)=-\ln\alpha$ avant de soustraire la valeur du crochet.

$$J=-\frac19+\frac{\ln\alpha}{3\alpha^3}+\frac{1}{9\alpha^3}$$

$$J=\frac{-\alpha^3+3\ln\alpha+1}{9\alpha^3}$$

L’identité $\ln\alpha=2(2-\alpha)$ donne alors

$$\boxed{J=\frac{-\alpha^3-6\alpha+13}{9\alpha^3}}$$

> [!METHODE]
> Dans une intégration par parties qui contient $\ln x$, dériver le logarithme peut simplifier le produit restant grâce au facteur $1/x$. Évaluer séparément la primitive à chacune des bornes aide à garder le signe de la soustraction.

### Q2

> [!INDICATION]
> Soustraire l’ordonnée de la courbe inférieure à celle de la courbe supérieure. Intégrer cette différence entre les abscisses qui délimitent le domaine hachuré, puis réutiliser l’intégrale de Q1.b.

#### Solution

Les courbes sont continues et $g(x)\ge p(x)$ sur $[1/\alpha\,;1]$. L’aire vaut

$$\mathcal A=\int_{1/\alpha}^{1}\bigl(g(x)-p(x)\bigr)\,\mathrm dx$$

L’expression obtenue en Q1.a donne

$$\mathcal A=-\frac14\int_{1/\alpha}^{1}x^2\ln x\,\mathrm dx$$

Le signe négatif de l’intégrale, multipliée par $-\frac14$, permet de vérifier que l’aire est positive.

$$\boxed{\mathcal A=\frac{\alpha^3+6\alpha-13}{36\alpha^3}}$$

L’aire est exprimée en unités d’aire.

## Bilan

- Pour tester une affirmation sur les suites, confronter ses hypothèses à celles du théorème envisagé. Les suites constantes et les suites alternées fournissent des contre-exemples simples.
- En probabilités, identifier le groupe de référence avant de conditionner. Pour un délai entier, placer le seuil de concentration à partir de la première valeur exclue de l’intervalle.
- Dans le tétraèdre, deux écritures du volume relient les hauteurs par le rapport inverse des aires de leurs bases.
- Entre deux courbes, commencer par signer la différence des ordonnées pour choisir l’intégrande.
