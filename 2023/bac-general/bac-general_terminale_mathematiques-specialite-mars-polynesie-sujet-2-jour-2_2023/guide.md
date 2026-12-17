# Bac général Terminale — Mathématiques (spécialité) (mars) — Polynésie sujet 2, jour 2 2023 · Corrigé guidé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | GPT-6.2 Sol | max · standard | non renseignée | — |
| Révision | GPT-6.3 Astra | ultra · standard | 15/12/2026 | [voir le diff](https://github.com/knoel99/corriges-concours/commit/5fc1a9198cdc9e1c8d8326fc3398a6aace573e00#diff-114cfe8c2798de057b86bdba87b2f606205845bc0a1e48c911f2aa4c7098af07) |

## Présentation du sujet

L’épreuve dure quatre heures et comporte quatre exercices de cinq points. La calculatrice en mode examen actif ou sans mémoire de type collège est autorisée. Sauf mention contraire, une justification est attendue. Les parties A et B des exercices 1 et 3 peuvent être traitées indépendamment.

- **Exercice 1.** Un arbre pondéré mène à une récurrence affine et à la limite d’une suite. La course de dix haies relève ensuite du schéma de Bernoulli.
- **Exercice 2.** On reconnaît une droite comme intersection de deux plans, puis on minimise la distance d’un point à cette droite.
- **Exercice 3.** La partie graphique relie pentes, dérivées et convexité. La partie calculatoire mobilise les limites de l’exponentielle, la dérivation d’un inverse et l’étude du signe d’une dérivée seconde.
- **Exercice 4.** Les affirmations appellent une preuve ou un contre-exemple. La dernière demande de suivre une variable dans une boucle Python.

Environ 50 à 55 minutes par exercice laissent du temps pour relire les justifications et contrôler les arrondis. L’arbre, les limites et la boucle sont des points d’entrée accessibles. Dans la partie graphique, repérez d’abord à quelle courbe appartient le point et sur quelle courbe se lit la pente.

## Exercice 1 — Partie A

Le poids d’une branche de second niveau est une probabilité conditionnelle. À chaque nœud, les poids des branches sortantes ont pour somme $1$. La probabilité d’un chemin complet est le produit de ses poids.

### Q1

> [!INDICATION]
> Placer les deux probabilités données par l’entraîneur. Compléter ensuite les branches qui partent du même nœud en utilisant la règle du complément.

#### Solution

La branche vers $R_n$ porte le poids $p_n$. Celle vers $\overline{R_n}$ porte le poids $1-p_n$.

Après une réussite, le poids de la branche « échec » vaut $1-0{,}90$, soit $0{,}10$. Après un échec, le poids de la branche « réussite » vaut $1-0{,}70$, soit $0{,}30$. On obtient l’arbre suivant.

```text
Départ
├─ p_n → R_n
│  ├─ 0,90 → R_{n+1}
│  └─ 0,10 → contraire de R_{n+1}
└─ 1 − p_n → contraire de R_n
   ├─ 0,30 → R_{n+1}
   └─ 0,70 → contraire de R_{n+1}
```

### Q2

> [!INDICATION]
> Repérer tous les chemins de l’arbre qui aboutissent à une réussite à la séance $n+1$.

> [!INDICATION]
> Pour chaque chemin retenu, multiplier le poids de la première branche par celui de la seconde. Réunir les contributions à l’aide de la formule des probabilités totales.

#### Solution

Une réussite à la séance $n+1$ peut suivre une réussite ou un échec à la séance $n$. Les deux cas sont disjoints et couvrent toutes les possibilités. À partir des poids de l’arbre, on trouve

$$
\mathbb P(R_n\cap R_{n+1})=p_n\times 0{,}90.
$$

$$
\mathbb P(\overline{R_n}\cap R_{n+1})=(1-p_n)\times 0{,}30.
$$

La formule des probabilités totales donne alors

$$
p_{n+1}=0{,}90p_n+0{,}30(1-p_n).
$$

En développant et en regroupant les termes en $p_n$, on obtient, pour tout entier naturel $n$,

$$
\boxed{p_{n+1}=0{,}6p_n+0{,}3}.
$$

### Q3

> [!INDICATION]
> **a.** Écrire $u_{n+1}$ à l’aide de la récurrence de la question 2, puis faire apparaître un multiple de $p_n-0{,}75$.

> [!INDICATION]
> **b.** Écrire le terme général de la suite géométrique, puis utiliser la relation qui relie les deux suites au rang $n$.

> [!INDICATION]
> **c. et d.** Étudier la limite de la puissance qui subsiste dans $p_n$. Pour l’interprétation, reprendre la définition de $p_n$ dans l’énoncé.

#### Solution

**a.** Le nombre $0{,}75$ vérifie

$$
0{,}6\times 0{,}75+0{,}3=0{,}75.
$$

En soustrayant cette égalité à la récurrence de la question 2, on obtient

$$
p_{n+1}-0{,}75=0{,}6(p_n-0{,}75).
$$

C’est la relation $u_{n+1}=0{,}6u_n$. Ainsi **$(u_n)$ est géométrique de raison $0{,}6$**. Son premier terme s’obtient en retranchant $0{,}75$ à $p_0$.

$$
\boxed{u_0=-0{,}15}.
$$

**b.** Une suite géométrique de premier terme $u_0$ et de raison $q$ vérifie $u_n=u_0q^n$. Ici, on a

$$
u_n=-0{,}15\times (0{,}6)^n.
$$

On revient à la probabilité en ajoutant $0{,}75$ au terme $u_n$. Pour tout entier naturel $n$,

$$
\boxed{p_n=0{,}75-0{,}15\times (0{,}6)^n}.
$$

**c.** Puisque $0{,}6$ appartient à $]0,1[$, ses puissances tendent vers $0$. Le terme $-0{,}15\times(0{,}6)^n$ disparaît donc à la limite. La suite $(p_n)$ converge et

$$
\boxed{\ell=0{,}75}.
$$

**d.** Pour un grand nombre de séances, **la probabilité de franchir la haie lors de la séance considérée est proche de $75\,\%$**.

> [!METHODE]
> Dans une récurrence de la forme $p_{n+1}=ap_n+b$, chercher une valeur $\ell$ qui vérifie $\ell=a\ell+b$. Soustraire cette égalité à la récurrence fait apparaître la suite géométrique des écarts à $\ell$.

## Exercice 1 — Partie B

Cette partie modélise une course. L’indépendance des franchissements permet de multiplier les probabilités d’une succession de résultats. Le coefficient binomial compte les façons de placer les succès parmi les essais.

### Q1

> [!INDICATION]
> Définir un succès pour une seule haie. Vérifier ensuite le nombre d’essais, la stabilité de la probabilité de succès et l’indépendance.

#### Solution

Pour une haie, il y a deux issues. Le succès est le franchissement, de probabilité $0{,}75$, et l’échec a pour probabilité $0{,}25$. C’est une épreuve de Bernoulli. La course comporte dix épreuves indépendantes ayant toutes le même paramètre. Puisque $X$ donne le nombre de succès, **$X$ suit la loi binomiale $\mathcal B(10,0{,}75)$**.

### Q2

> [!INDICATION]
> Imaginer la suite de résultats qui correspond à une course sans haie manquée. L’indépendance permet de calculer sa probabilité.

#### Solution

Le seul chemin correspondant à dix succès a pour probabilité le produit de dix facteurs égaux à $0{,}75$.

$$
(0{,}75)^{10}=0{,}0563135\ldots
$$

**La probabilité de franchir les dix haies vaut $0{,}056$ au millième.**

### Q3

> [!INDICATION]
> Énumérer les nombres de succès possibles dans l’événement « au moins neuf haies franchies ».

> [!INDICATION]
> Dans le cas d’une seule haie manquée, compter les positions possibles de cette haie. Calculer la probabilité d’une suite de résultats dont la position de l’échec est fixée.

#### Solution

Il faut additionner les probabilités de franchir exactement neuf haies et de franchir les dix, puisque ces deux événements sont disjoints.

Pour une position fixée de la haie manquée, on multiplie neuf probabilités de succès par une probabilité d’échec. On compte $\binom{10}{9}$ placements des neuf succès, un pour chaque position de la haie manquée. En ajoutant le cas des dix haies franchies, on trouve au millième

$$
\boxed{\binom{10}{9}(0{,}75)^9(0{,}25)+(0{,}75)^{10}\approx 0{,}244}.
$$

> [!METHODE]
> Pour une probabilité qui additionne plusieurs cas, garder les expressions exactes jusqu’à l’arrondi final.

## Exercice 2 — Géométrie dans l’espace

Une équation de plan $ax+by+cz=d$ fournit un vecteur normal de coordonnées $(a,b,c)$. Une représentation paramétrique de droite fournit un point en prenant le paramètre nul et un vecteur directeur en lisant les coefficients du paramètre.

### Q1

> [!INDICATION]
> Lire un vecteur normal à chaque plan dans son équation cartésienne, puis comparer les coordonnées pour tester la colinéarité.

#### Solution

On lit les vecteurs normaux $\vec n_1=(5,2,4)$ et $\vec n_2=(10,14,3)$ dans les équations respectives des plans.

Si le second vecteur était un multiple du premier, les premières coordonnées imposeraient le facteur $2$. Or le double de la deuxième coordonnée du premier vecteur vaut $4$, tandis que celle du second vaut $14$.

Les vecteurs normaux sont donc non colinéaires. **Les plans $\mathcal P_1$ et $\mathcal P_2$ ne sont pas parallèles.**

### Q2

> [!INDICATION]
> Utiliser la question 1 pour connaître la nature de l’intersection des plans.

> [!INDICATION]
> Prendre un point quelconque de $\mathcal D$ et substituer ses trois coordonnées dans les deux équations de plan.

#### Solution

D’après la question 1, $\mathcal P_1$ et $\mathcal P_2$ se coupent suivant une droite. Pour identifier cette droite, prenons un point $M$ quelconque de $\mathcal D$. Ses coordonnées sont $(1+2t,-t,3-2t)$ pour un réel $t$.

Dans la première équation, le premier membre devient

$$
5(1+2t)+2(-t)+4(3-2t)=17+(10-2-8)t.
$$

Dans la seconde, on obtient

$$
10(1+2t)+14(-t)+3(3-2t)=19+(20-14-6)t.
$$

Dans chaque expression, le coefficient de $t$ est nul. Les deux équations sont donc vérifiées pour tout $t$. L’intersection est une droite qui contient $\mathcal D$. **C’est donc $\mathcal D$.**

### Q3

> [!INDICATION]
> **a.** Tester l’équation de $\mathcal P_1$ avec les coordonnées de $A$.

> [!INDICATION]
> **b.** Utiliser l’inclusion obtenue à la question 2 pour savoir à quel plan appartiendrait $A$ s’il était sur $\mathcal D$.

#### Solution

**a.** Le premier membre de l’équation de $\mathcal P_1$ évalué en $A(1,-1,-1)$ donne

$$
5\times 1+2\times(-1)+4\times(-1)=-1.
$$

On obtient une valeur différente de $17$. Ainsi **$A\notin\mathcal P_1$**.

**b.** Si $A$ appartenait à $\mathcal D$, il appartiendrait à $\mathcal P_1$ puisque $\mathcal D$ est incluse dans ce plan. Cela contredirait le résultat de la question a. Ainsi **$A\notin\mathcal D$**.

### Q4

> [!INDICATION]
> **a.** Calculer les trois coordonnées de $\overrightarrow{AM}$, puis utiliser l’expression du carré de sa norme dans un repère orthonormé.

> [!INDICATION]
> **b.** Mettre le trinôme obtenu sous forme canonique. Une fois le paramètre optimal trouvé, revenir aux coordonnées du point $M$.

#### Solution

**a.** En soustrayant les coordonnées du départ $A$ à celles de l’arrivée $M$, on obtient

$$
\overrightarrow{AM}=(2t,1-t,4-2t).
$$

Dans le repère orthonormé, la norme au carré est la somme des carrés des coordonnées. Ainsi

$$
f(t)=4t^2+(1-t)^2+(4-2t)^2.
$$

En développant les deux derniers carrés, on a

$$
f(t)=4t^2+1-2t+t^2+16-16t+4t^2.
$$

En regroupant, on trouve

$$
\boxed{f(t)=9t^2-18t+17}.
$$

**b.** On a $9t^2-18t=9(t-1)^2-9$. La forme canonique est donc

$$
f(t)=9(t-1)^2+8.
$$

La quantité $9(t-1)^2$ est positive ou nulle et elle s’annule uniquement pour $t=1$. Le carré de la distance atteint donc son minimum, $8$, pour $t=1$. La racine carrée est strictement croissante sur $[0,+\infty[$, donc la distance elle-même est minimale au même paramètre.

On remplace $t$ par $1$ dans la représentation paramétrique. **Le point de $\mathcal D$ le plus proche de $A$ a pour coordonnées $(3,-1,1)$.**

### Q5

> [!INDICATION]
> Extraire un vecteur directeur de $\mathcal D$ et calculer son produit scalaire avec $\overrightarrow{AH}$. Utiliser aussi la position de $H$ obtenue à la question précédente.

#### Solution

Les coefficients de $t$ dans la représentation paramétrique donnent le vecteur directeur $\vec d=(2,-1,-2)$. Les coordonnées de $H$ et de $A$ donnent $\overrightarrow{AH}=(2,0,2)$. Le produit scalaire vaut

$$
\vec d\cdot\overrightarrow{AH}=2\times 2+(-1)\times 0+(-2)\times 2.
$$

$$
\vec d\cdot\overrightarrow{AH}=0.
$$

L’égalité à zéro établit l’orthogonalité des directions. Comme $H$ appartient à $\mathcal D$, les deux droites se coupent en $H$. **La droite $(AH)$ est donc perpendiculaire à $\mathcal D$.**

> [!METHODE]
> Dans l’espace, pour établir que deux droites sont perpendiculaires, justifier à la fois l’orthogonalité des directions et l’existence d’un point commun.

## Exercice 3 — Partie A

À une abscisse fixée, l’ordonnée de la courbe de la dérivée donne le coefficient directeur de la tangente sur la courbe de départ. Pour lire la convexité, suivre l’évolution de ces coefficients directeurs au fil des abscisses. Des pentes croissantes signalent une portion convexe et des pentes décroissantes une portion concave.

### Q1

> [!INDICATION]
> Comparer le sens de variation de chaque courbe au signe des ordonnées des deux autres, aux mêmes abscisses.

> [!INDICATION]
> Examiner la zone juste à droite de $4$. Chercher quel tracé pourrait servir de dérivée à chacune des courbes qui y descendent.

#### Solution

Juste à droite de l’abscisse 4, la courbe $C_1$ descend et se situe sous l’axe des abscisses. Si elle représentait $f$ ou $f'$, le tracé de sa dérivée devrait avoir des ordonnées négatives dans cette zone. Seule $C_1$ a cette propriété.

C’est donc le tracé de $f''$. Comme $f''$ est négative dans cette zone, la courbe de $f'$ doit y descendre. Des deux courbes restantes, $C_3$ descend et $C_2$ monte.

Le maximum de $C_3$ à l’abscisse 4 concorde avec le passage de $C_1$ par l’axe à cette abscisse.

**$C_2$ représente $f$. $C_3$ représente $f'$. $C_1$ représente $f''$.**

### Q2

> [!INDICATION]
> Une fois la courbe dérivée de $C_2$ identifiée, la pente demandée se lit comme une ordonnée sur cette courbe. Utiliser la verticale d’abscisse $4$.

#### Solution

Le nombre dérivé de la fonction représentée par $C_2$ en $4$ est le coefficient directeur demandé. D’après la question 1, la courbe de $f'$ est $C_3$. À la verticale d’abscisse $4$, son ordonnée se lit sur la graduation $3$ de l’axe vertical.

$$
\boxed{f'(4)\approx 3}.
$$

### Q3

> [!INDICATION]
> Se concentrer sur le seul tracé $C_1$. Faire glisser mentalement une tangente le long de la courbe et repérer les endroits où le sens d’évolution de sa pente s’inverse.

#### Solution

Les points d’inflexion correspondent aux changements de convexité. On en lit trois en parcourant $C_1$ de gauche à droite.

- **Vers $3{,}2$.** Les pentes augmentent avant ce point, puis diminuent.
- **Vers $4$.** Les pentes diminuent avant ce point, puis augmentent.
- **Vers $4{,}8$.** Les pentes augmentent avant ce point, puis diminuent.

## Exercice 3 — Partie B

Le signe de $k$ fixe le comportement de $-kx$ aux deux infinis. La dérivation repose sur la règle de l’inverse d’une fonction $u$ strictement positive. On utilise $\left(1/u\right)'=-u'/u^2$.

### Q1

> [!INDICATION]
> Étudier d’abord $-kx$ en chacun des deux infinis. Appliquer les limites usuelles de l’exponentielle, puis examiner le dénominateur.

#### Solution

Vers plus l’infini, le produit $-kx$ tend vers moins l’infini puisque $k>0$. Dès lors, $\mathrm e^{-kx}$ tend vers $0$ et le dénominateur tend vers $1$. Ainsi

$$
\boxed{\lim_{x\to+\infty}g(x)=4}.
$$

Pour $x$ tendant vers $-\infty$, l’argument $-kx$ tend vers $+\infty$. Le dénominateur tend alors vers $+\infty$, tandis que le numérateur vaut toujours $4$. Ainsi

$$
\boxed{\lim_{x\to-\infty}g(x)=0}.
$$

### Q2

> [!INDICATION]
> Dériver la fonction $x\mapsto 1+\mathrm e^{-kx}$, puis appliquer la règle de dérivation d’un inverse. Évaluer le résultat en $0$.

#### Solution

Posons $u(x)=1+\mathrm e^{-kx}$. Cette fonction est dérivable et strictement positive sur $\mathbb R$. La dérivation de l’exponentielle composée donne

$$
u'(x)=-k\mathrm e^{-kx}.
$$

En injectant ce résultat dans la formule de dérivation de l’inverse, on obtient

$$
g'(x)=\frac{4k\mathrm e^{-kx}}{(1+\mathrm e^{-kx})^2}.
$$

À l’abscisse $0$, l’exponentielle vaut $1$. Il vient

$$
g'(0)=\frac{4k}{(1+1)^2}.
$$

On en déduit

$$
\boxed{g'(0)=k}.
$$

### Q3

> [!INDICATION]
> Dans l’expression de $g''$ fournie par le calcul formel, repérer le facteur dont le signe peut changer et comparer l’exponentielle qu’il contient à $1$.

> [!INDICATION]
> Examiner la convexité sur chacun des deux intervalles qui bordent $0$. Formuler la conclusion en termes de changement de convexité.

#### Solution

Le logiciel donne

$$
g''(x)=-\frac{4k^2\mathrm e^{kx}(\mathrm e^{kx}-1)}{(\mathrm e^{kx}+1)^3}.
$$

Le facteur $-4k^2\mathrm e^{kx}/(\mathrm e^{kx}+1)^3$ est strictement négatif sur $\mathbb R$.

Puisque $k>0$, la fonction $x\mapsto\mathrm e^{kx}$ est strictement croissante et vaut $1$ en zéro. Ainsi la différence $\mathrm e^{kx}-1$ est négative à gauche de zéro, nulle en zéro et positive à droite. En tenant compte du facteur négatif, on obtient les signes suivants.

- Sur $]-\infty,0[$, $g''$ est positive et $g$ est convexe.
- En zéro, $g''$ s’annule.
- Sur $]0,+\infty[$, $g''$ est négative et $g$ est concave.

Ce changement de signe donne un point d’inflexion. Puisque $g(0)=2$, **le point d’inflexion a pour coordonnées $(0,2)$**.

> [!METHODE]
> Dans une preuve de point d’inflexion, vérifier le changement de signe de la dérivée seconde de part et d’autre de l’abscisse considérée.

## Exercice 4 — Suites, fonction logarithme, algorithmique

Pour valider une affirmation universelle, on raisonne sur un objet quelconque qui vérifie ses hypothèses. Pour la réfuter, il suffit d’un contre-exemple qui vérifie ces hypothèses et contredit la conclusion.

### Q1

> [!INDICATION]
> Prendre la valeur absolue de $u_n$, puis chercher une borne valable dès $n=0$.

#### Solution

Pour tout entier naturel $n$, la valeur absolue de $(-1)^n$ vaut $1$. Le dénominateur $n+1$ est au moins égal à $1$. Ainsi

$$
|u_n|=\frac{1}{n+1}.
$$

On a donc $|u_n|\leq 1$ pour tout $n$, ce qui borne la suite entre $-1$ et $1$. **L’affirmation est vraie.**

### Q2

> [!INDICATION]
> Chercher une suite qui oscille entre deux valeurs fixes. Vérifier d’abord qu’elle est bornée, puis utiliser la définition d’une limite finie.

#### Solution

Prenons la suite $v_n=(-1)^n$. Elle vaut $1$ aux rangs pairs et $-1$ aux rangs impairs. Elle est donc bornée.

Si elle avait une limite finie $\ell$, à partir d’un certain rang tous ses termes seraient à une distance de cette limite inférieure à $1/2$.

L’intervalle ainsi obtenu a pour longueur $1$. Il devrait contenir les valeurs $-1$ et $1$, qui apparaissent chacune à des rangs arbitrairement grands. Comme ces valeurs sont distantes de $2$, c’est impossible.

On a construit une suite bornée qui diverge. **L’affirmation est fausse.**

### Q3

> [!INDICATION]
> Construire une suite croissante qui reste sous une valeur fixe. On peut partir d’une suite positive qui décroît vers $0$ et soustraire ses termes à une constante.

#### Solution

Pour tout entier naturel $n$, considérons la suite

$$
w_n=1-\frac{1}{n+1}.
$$

Sa différence entre deux termes consécutifs est

$$
w_{n+1}-w_n=\frac{1}{(n+1)(n+2)}.
$$

Cette différence est positive pour tout $n$. La suite est donc strictement croissante. Comme $\frac{1}{n+1}$ tend vers $0$, la suite $(w_n)$ tend vers $1$. Elle fournit un contre-exemple. **L’affirmation est fausse.**

### Q4

> [!INDICATION]
> Passer par la forme canonique du trinôme sous le logarithme. Elle permet de vérifier le domaine et de simplifier les dérivées.

> [!INDICATION]
> Étudier le signe de $f''$ à l’intérieur de l’intervalle. Une portion où la dérivée seconde est strictement négative suffit à trancher.

#### Solution

Posons $h(x)=x^2+2x+2$. En complétant le carré,

$$
h(x)=(x+1)^2+1.
$$

Donc $h$ est strictement positive sur $\mathbb R$. La fonction $f=\ln h$ est deux fois dérivable. La règle $\left(\ln h\right)'=h'/h$ donne

$$
f'(x)=\frac{2(x+1)}{h(x)}.
$$

La dérivée du quotient est

$$
f''(x)=\frac{2h(x)-4(x+1)^2}{h(x)^2}.
$$

En remplaçant $h$ au numérateur par sa forme canonique, on obtient

$$
f''(x)=\frac{2\bigl(1-(x+1)^2\bigr)}{h(x)^2}.
$$

Le dénominateur est strictement positif. Pour $x$ dans $]-3,-2[$, on a $x+1<-1$, donc $(x+1)^2>1$. Le numérateur est alors strictement négatif. Sur ce sous-intervalle de $[-3,1]$, la fonction est strictement concave. **L’affirmation est fausse.**

### Q5

> [!INDICATION]
> Suivre la valeur de `M` au départ, puis après chaque comparaison. Repérer les indices qui déclenchent une affectation.

#### Solution

Au départ, `M` vaut $2$, le premier élément. Au rang `i`, le programme remplace `M` uniquement si l’élément `L[i]` lui est strictement supérieur.

```text
Indice i         0  1  2  3  4  5  6  7  8
L[i]             2  3  7  0  6  3  2  0  5
M après le tour  2  3  7  7  7  7  7  7  7
```

La dernière valeur de `M` est $7$, et l’instruction `return M` renvoie cette valeur. **L’affirmation est vraie.**

> [!METHODE]
> Après chaque tour de cette boucle, `M` contient le maximum de la partie parcourue. La comparaison avec l’élément suivant suffit à conserver cette propriété.

## Bilan

- Pour une suite donnée par une récurrence affine, commencer par chercher la valeur qui resterait fixe. L’écart à cette valeur ramène aux puissances d’une raison géométrique.
- Dans un problème de distance à une droite, le carré élimine la racine pendant le calcul. Vérifier la position du point qui réalise le minimum et l’orthogonalité donne une lecture géométrique du résultat.
- Avant d’ouvrir une solution sur les courbes, s’entraîner à associer à une même abscisse la hauteur d’un point, la pente de sa tangente et l’évolution de cette pente.
- Dans un vrai ou faux sur les suites, contrôler séparément les hypothèses de monotonie et de bornage. Pour un programme, suivre la quantité stockée après un tour de boucle et expliquer comment elle est mise à jour.
