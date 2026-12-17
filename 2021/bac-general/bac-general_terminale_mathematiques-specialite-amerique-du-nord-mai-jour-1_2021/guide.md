# Bac général Terminale — Mathématiques (spécialité) — Amérique du Nord mai, jour 1 2021 · Corrigé guidé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | GPT-6.2 Sol | max · standard | non renseignée | — |
| Révision | GPT-6.3 Astra | ultra · standard | 15/12/2026 | [voir le diff](https://github.com/knoel99/corriges-concours/commit/49a076924b67a001b510c7fedc12773de45f7356#diff-2147df0bf28987df701e07f7fcd5773301d9b89e4754155042cfde46357aeebd) |

## Présentation du sujet

L’épreuve dure quatre heures. Les exercices 1, 2 et 3 sont obligatoires. Il faut y ajouter un seul exercice parmi A et B et signaler son choix sur la copie. Chacun des quatre exercices traités vaut 5 points. Sont autorisées les calculatrices en mode examen actif et les calculatrices sans mémoire de type collège. L’énoncé invite à faire figurer sur la copie les traces de recherche, même incomplètes.

- **Exercice 1.** Un test de dépistage conduit à distinguer la sensibilité du test de la probabilité qu’un sportif testé positif soit dopé. Plusieurs tests permettent ensuite de travailler la loi binomiale et la recherche d’un seuil.
- **Exercice 2.** Une suite récurrente modélise une population. Les variations d’une fonction permettent de prouver la décroissance de cette suite. La limite et une boucle Python répondent à deux questions différentes sur le franchissement d’un seuil.
- **Exercice 3.** Cinq questions indépendantes mobilisent les milieux, les vecteurs, le parallélisme et la projection orthogonale. Les coordonnées et les produits scalaires se calculent rapidement dès que les points et les vecteurs ont été identifiés.
- **Exercice A.** Cinq affirmations à justifier sur l’exponentielle, la tangente, les limites, l’existence d’une solution et la convexité.
- **Exercice B.** Une étude progressive de fonction, où les conditions imposées par une tangente déterminent les paramètres, puis les dérivées donnent les variations et le point d’inflexion.

Parcourez les deux options avant de choisir. Les calculs de probabilité et de coordonnées offrent des points d’entrée rapides. Gardez du temps pour rédiger la récurrence et les justifications de seuil ou d’unicité. Les deux options figurent ci-dessous, avec le repère original sous chaque titre numéroté. Cherchez d’abord la question, puis consultez une indication avant d’ouvrir sa solution.

## Exercice 1 commun à tous les candidats (5 points)

Les probabilités demandées sont arrondies à $10^{-3}$. Gardez les valeurs exactes pendant les calculs intermédiaires.

## Partie A

Dans un arbre pondéré, le produit des poids le long d’un chemin donne la probabilité de l’intersection correspondante. Quand plusieurs chemins disjoints mènent au même événement, on additionne leurs probabilités.

### Q1

**Question 1**

> [!INDICATION]
> Séparez d’abord les athlètes selon qu’ils sont dopés ou non. Sur chaque branche, distinguez ensuite les deux issues du test. À chaque bifurcation, complétez le poids manquant pour arriver à une somme de $1$.

#### Solution

La première bifurcation porte sur le statut de l’athlète. La probabilité de l’événement contraire de $D$ vaut $1-0{,}08$. La sensibilité donne le poids de la branche vers $T$ après $D$. La spécificité donne le poids de la branche vers le contraire de $T$ après le contraire de $D$.

Dans l’arbre, « non D » et « non T » représentent les événements contraires.

```text
Départ
├── 0,080 → D
│   ├── 0,980 → T
│   └── 0,020 → non T
└── 0,920 → non D
    ├── 0,005 → T
    └── 0,995 → non T
```

### Q2

**Question 2**

> [!INDICATION]
> Repérez tous les chemins de l’arbre qui aboutissent à un test positif. Calculez leur probabilité avant de les regrouper.

#### Solution

Un test positif peut provenir d’un athlète dopé ou d’un athlète non dopé. Les deux événements $D\cap T$ et $\overline D\cap T$ sont disjoints et leur réunion est $T$. On applique la formule des probabilités totales.

$$
P(T)=P(D)P(T\mid D)+P(\overline D)P(T\mid\overline D)
$$

Les deux produits valent respectivement $0{,}0784$ et $0{,}0046$.

$$
\boxed{P(T)=0{,}083}
$$

### Q3

**Question 3.a**

> [!INDICATION]
> Repérez l’événement qui suit le mot « sachant ». C’est lui qui détermine la population de référence.

> [!INDICATION]
> Au numérateur du quotient qui définit la probabilité conditionnelle, placez la probabilité du chemin où l’athlète est dopé et le test positif.

#### Solution

L’événement dont on connaît la réalisation est $T$. On cherche donc, parmi les athlètes testés positifs, la proportion d’athlètes dopés.

$$
P(D\mid T)=\frac{P(D\cap T)}{P(T)}
$$

Le chemin passant par $D$ puis par $T$ a pour probabilité $0{,}08\times0{,}98$. En utilisant le résultat de la question 2, on obtient

$$
P(D\mid T)=\frac{0{,}0784}{0{,}083}
$$

$$
\boxed{P(D\mid T)\approx 0{,}945}
$$

> [!PIEGE]
> Pour distinguer $P(D\mid T)$ de $P(T\mid D)$, lisez la condition avant de choisir le dénominateur. La sensibilité concerne les athlètes dont on sait déjà qu’ils sont dopés.

### Q4

**Question 3.b**

> [!INDICATION]
> Comparez au seuil la probabilité calculée juste avant. Vous pouvez faire la comparaison avec le quotient exact.

#### Solution

Comme $P(T)$ est strictement positive, on peut comparer le numérateur de $P(D\mid T)$ à $0{,}95P(T)$.

$$
0{,}95P(T)=0{,}07885
$$

Le numérateur vaut $0{,}0784$, donc $P(D\mid T)<0{,}95$. **Le laboratoire ne commercialisera pas le test selon la règle fixée.**

## Partie B

Dans cette partie, la probabilité d’un test positif est $0{,}103$. Quand on répète des épreuves de Bernoulli indépendantes de même probabilité de succès, le nombre de succès suit une loi binomiale.

### Q5

**Question 1.a**

> [!INDICATION]
> Identifiez le succès et le nombre d’épreuves. Quelle loi décrit le nombre de succès quand les épreuves sont indépendantes et la probabilité de succès est constante ?

#### Solution

Un contrôle constitue une épreuve à deux issues. Le succès est défini comme l’obtention d’un test positif. Les cinq contrôles sont modélisés par des épreuves indépendantes, chacune de probabilité de succès $0{,}103$. Puisque $X$ compte les succès, le premier paramètre est le nombre de contrôles et le second la probabilité de succès à un contrôle.

$$
\boxed{X\sim\mathcal B(5\,;0{,}103)}
$$

### Q6

**Question 1.b**

> [!INDICATION]
> Rappelez la formule de l’espérance binomiale. Pour l’interpréter, imaginez que l’on répète un grand nombre de fois le contrôle de cinq athlètes.

#### Solution

Chaque contrôle contribue pour $1$ au nombre total de tests positifs en cas de succès et pour $0$ sinon. Sa contribution moyenne est donc $0{,}103$. Par la formule $E(X)=np$ pour une loi binomiale, on obtient

$$
E(X)=5\times 0{,}103
$$

$$
\boxed{E(X)=0{,}515}
$$

Si l’on répète l’expérience sur de nombreux groupes de cinq athlètes, le nombre moyen de tests positifs par groupe est proche de $0{,}515$.

### Q7

**Question 1.c**

> [!INDICATION]
> Formulez l’événement contraire à « au moins un test positif ». Combien de tests doivent alors être négatifs ?

#### Solution

L’événement contraire de $X\ge 1$ est $X=0$. La probabilité qu’un contrôle soit négatif vaut $0{,}897$. En multipliant les cinq probabilités par indépendance des contrôles, on obtient

$$
P(X=0)=0{,}897^5
$$

On prend le complément à $1$.

$$
P(X\ge 1)=1-0{,}897^5
$$

$$
\boxed{P(X\ge 1)\approx 0{,}419}
$$

### Q8

**Question 2**

> [!INDICATION]
> Reprenez le raisonnement sur l’événement contraire avec $n$ contrôles. Isolez la puissance qui apparaît.

> [!INDICATION]
> Prenez le logarithme. Examinez le signe du nombre par lequel vous devez diviser pour isoler $n$.

#### Solution

Avec $n$ contrôles indépendants, la probabilité qu’ils soient tous négatifs vaut $0{,}897^n$. On cherche les entiers $n$ pour lesquels

$$
1-0{,}897^n\ge 0{,}75
$$

Cela revient à demander

$$
0{,}897^n\le 0{,}25
$$

Les deux membres étant strictement positifs, on peut appliquer le logarithme. Comme il est croissant, l’inégalité conserve son sens.

$$
n\ln(0{,}897)\le \ln(0{,}25)
$$

Le nombre $\ln(0{,}897)$ est négatif. La division inverse donc le sens de l’inégalité.

$$
n\ge \frac{\ln(0{,}25)}{\ln(0{,}897)}
$$

La borne vaut environ $12{,}753$. Le plus petit entier qui la vérifie est $13$. On obtient environ $0{,}729$ avec 12 contrôles et $0{,}757$ avec 13 contrôles. **Il faut donc contrôler au minimum 13 athlètes.**

## Exercice 2 commun à tous les candidats (5 points)

Le terme $u_n$ est exprimé en milliers d’individus au début de l’année $2020+n$. Une suite décroissante et minorée converge. Pour une suite donnée par $u_{n+1}=f(u_n)$, la continuité de $f$ permet ensuite de relier la limite à un point fixe de $f$.

### Q9

**Question 1**

> [!INDICATION]
> À quels indices correspondent 2021 et 2022, sachant que le rang zéro correspond à 2020 ? Appliquez deux fois la relation de récurrence, puis convertissez en individus.

#### Solution

Le début de 2021 correspond à $u_1$ et le début de 2022 à $u_2$. Avec $u_0=0{,}6$, on calcule

$$
u_1=0{,}75\times 0{,}6(1-0{,}15\times0{,}6)
$$

$$
u_1=0{,}4095
$$

On injecte cette valeur dans la relation pour obtenir le terme suivant.

$$
u_2=0{,}75\times0{,}4095(1-0{,}15\times0{,}4095)
$$

$$
u_2=0{,}288259846875
$$

Chaque terme doit être multiplié par $1\,000$ pour obtenir un effectif. Arrondis à l’unité, ces effectifs sont d’environ **410 individus au début de 2021 et 288 au début de 2022**.

### Q10

**Question 2**

> [!INDICATION]
> Dérivez $f$. Encadrez le facteur qui dépend de $x$ à l’aide des bornes de $[0\,;1]$. Calculez ensuite les deux valeurs à inscrire dans le tableau.

#### Solution

En développant $f(x)=0{,}75x(1-0{,}15x)$, on obtient $f(x)=0{,}75x-0{,}1125x^2$. On en déduit

$$
f'(x)=0{,}75(1-0{,}30x)
$$

Sur $[0\,;1]$, le facteur $1-0{,}30x$ est au moins égal à $0{,}70$. La dérivée est donc strictement positive sur l’intervalle. La fonction est strictement croissante, avec $f(0)=0$ et $f(1)=0{,}6375$.

$$
\begin{array}{c|ccc}
x & 0 & & 1 \\ \hline
\text{Signe de } f'(x) & & + & \\ \hline
f(x) & 0 & \nearrow & 0{,}6375
\end{array}
$$

### Q11

**Question 3**

> [!INDICATION]
> Faites apparaître un produit nul en ramenant les deux membres du même côté, puis en mettant $x$ en facteur.

#### Solution

L’équation à résoudre est équivalente à $f(x)-x=0$. Le terme provenant de $-x$ s’additionne au terme linéaire de $f$. Après factorisation, on obtient

$$
f(x)-x=-x(0{,}25+0{,}1125x)
$$

Sur l’intervalle demandé, $0{,}25+0{,}1125x$ vaut au moins $0{,}25$. Le produit s’annule donc seulement si $x=0$, valeur qui appartient bien à l’intervalle. **Le seul point fixe sur $[0\,;1]$ est $0$.**

### Q12

**Question 4.a**

> [!INDICATION]
> Au rang zéro, vérifiez la propriété à partir des deux premiers termes. Pour l’hérédité, partez de l’ordre des termes au rang $n$.

> [!INDICATION]
> Encadrez $u_{n+1}$ entre $0$ et $u_n$. Appliquez la fonction croissante $f$ et traduisez les images obtenues en termes de la suite.

#### Solution

**Initialisation.** On a $u_0=0{,}6$ et $u_1=0{,}4095$. On en déduit $u_1\in[0\,;u_0]$ et $u_0\in[0\,;1]$.

**Hérédité.** Supposons, pour un certain entier naturel $n$, que $u_{n+1}\in[0\,;u_n]$ et que $u_n\in[0\,;1]$.

Les deux termes sont donc dans l’intervalle sur lequel $f$ est croissante. En appliquant $f$ à l’encadrement de $u_{n+1}$, on obtient

$$
f(u_{n+1})\in[f(0)\,;f(u_n)]
$$

La borne de gauche vaut $0$. La borne de droite est $u_{n+1}$ et le terme encadré est $u_{n+2}$. Ainsi

$$
u_{n+2}\in[0\,;u_{n+1}]
$$

De plus, $u_{n+1}$ appartient à $[0\,;1]$ d’après l’hypothèse de récurrence. Les deux conditions sont donc vérifiées au rang suivant.

**Conclusion.** Pour tout entier naturel $n$, on a $u_{n+1}\in[0\,;u_n]$ et $u_n\in[0\,;1]$.

### Q13

**Question 4.b**

> [!INDICATION]
> Identifiez dans l’encadrement précédent ce qui donne le sens de variation et ce qui fournit une borne.

#### Solution

L’inégalité $u_{n+1}\le u_n$ montre que la suite est décroissante. L’encadrement montre aussi qu’elle est minorée par $0$. Par le théorème de convergence des suites monotones, **la suite $(u_n)$ converge vers une limite $\ell$**.

### Q14

**Question 4.c**

> [!INDICATION]
> Passez à la limite dans la relation de récurrence. Quelle propriété de $f$ autorise ce passage dans le membre de droite ?

> [!INDICATION]
> L’équation obtenue a déjà été résolue. Vérifiez que la limite appartient à l’intervalle sur lequel vous l’avez étudiée.

#### Solution

Comme tous les termes appartiennent à $[0\,;1]$, leur limite $\ell$ appartient à cet intervalle. La suite décalée $(u_{n+1})$ a la même limite.

La fonction $f$ est polynomiale, donc continue. Ainsi $f(u_n)$ tend vers $f(\ell)$. En passant à la limite dans la relation de récurrence, on trouve

$$
\ell=f(\ell)
$$

La question 3 donne la seule solution de cette équation sur $[0\,;1]$. On conclut que **$\ell=0$**.

> [!METHODE]
> Pour une suite définie par itération, commencez par établir la convergence. Situez ensuite la limite, puis utilisez la continuité pour résoudre l’équation de point fixe sur le bon intervalle.

### Q15

**Question 5.a**

> [!INDICATION]
> Exprimez le seuil de menace dans l’unité de la suite. Comparez-le à la limite trouvée.

#### Solution

Les 20 individus du seuil correspondent à $0{,}02$ millier. La suite tend vers $0$. Par définition de la limite, $|u_n|<0{,}02$ pour tous les rangs assez grands. L’effectif passe donc sous le seuil. **Le biologiste a raison selon ce modèle.**

### Q16

**Question 5.b**

> [!INDICATION]
> Lisez la condition de la boucle. Associez les variables à un terme de la suite et à son rang.

> [!INDICATION]
> Suivez les valeurs successives jusqu’au premier terme qui fait échouer la condition. Convertissez ensuite le rang obtenu en année.

#### Solution

Dans le sujet, il manque les deux-points à la fin de la ligne `while u > 0.02`. Sans eux, Python signale une erreur de syntaxe. On les rétablit ci-dessous.

```python
def menace():
    u = 0.6
    n = 0
    while u > 0.02:
        u = 0.75 * u * (1 - 0.15 * u)
        n = n + 1
    return n
```

Au départ, `u` contient $u_0$ et `n` vaut $0$. Chaque passage calcule le terme suivant puis augmente son indice de $1$. À chaque évaluation de la condition, `u` contient donc le terme d’indice `n`. La boucle se poursuit tant que le terme courant est strictement supérieur à $0{,}02$.

Les calculs successifs donnent les valeurs suivantes, en milliers.

$$
\begin{array}{c|ccc}
\text{Rang }n & 9 & 10 & 11 \\ \hline
u_n\text{ approché} & 0{,}03334 & 0{,}02488 & 0{,}01859
\end{array}
$$

La décroissance de la suite assure que tous les termes avant $u_{10}$ sont aussi au-dessus du seuil. La condition échoue pour la première fois avec $u_{11}$.

**La fonction renvoie 11. Selon le modèle, l’espèce est menacée d’extinction pour la première fois au début de 2031.**

> [!PIEGE]
> Le rang compte les années écoulées depuis le début de 2020. Ajoutez-le à 2020 pour obtenir l’année civile. Comparez les termes au seuil dans l’unité de la suite avant d’arrondir les effectifs.

## Exercice 3 commun à tous les candidats (5 points)

Le repère du cube utilise les trois arêtes issues de $A$. Une droite est déterminée par un point et un vecteur directeur. Pour un plan d’équation cartésienne, les coefficients de $x$, de $y$ et de $z$ donnent les coordonnées d’un vecteur normal. Les cinq questions principales peuvent se traiter indépendamment.

### Q17

**Question 1**

> [!INDICATION]
> Supposez que les droites sont parallèles. Quelle propriété géométrique doivent-elles alors partager ?

> [!INDICATION]
> Déterminez le plan qui contiendrait $A$, $K$ et $I$. Utilisez la position de $H$ dans le cube.

#### Solution

Deux droites parallèles sont coplanaires. Supposons qu’un plan contienne $(AI)$ et $(KH)$. Il contient alors $A$ et $K$, donc la droite $(AE)$. Il contient aussi $I$.

Les points $A$, $E$ et $I$ sont non alignés. Ils déterminent le plan de la face $ABFE$. Or $H$ appartient à la face opposée $DCGH$. L’hypothèse d’un plan commun est donc impossible. **Les deux droites ne sont pas parallèles.**

### Q18

**Question 2.a**

> [!INDICATION]
> Repérez les extrémités de chaque segment dans le repère donné. Pour chaque milieu, calculez séparément la moyenne des abscisses, des ordonnées et des cotes.

#### Solution

Le point $E(0\,;0\,;1)$ est obtenu par un déplacement unitaire suivant $\overrightarrow{AE}$. Le point $F(1\,;0\,;1)$ se déduit de $E$ en ajoutant $\overrightarrow{AB}$. Leur milieu a donc pour coordonnées **$I(\tfrac12\,;0\,;1)$**.

Sur la face du bas, $B(1\,;0\,;0)$ et $C(1\,;1\,;0)$ diffèrent d’une unité sur la deuxième coordonnée. Leur milieu a pour coordonnées **$J(1\,;\tfrac12\,;0)$**.

### Q19

**Question 2.b**

> [!INDICATION]
> Calculez les coordonnées du vecteur $\overrightarrow{IJ}$. Cherchez à l’écrire comme combinaison des deux autres vecteurs en comparant d’abord les coordonnées horizontales, puis la hauteur.

#### Solution

On soustrait les coordonnées de $I$ à celles de $J$. On obtient $(\tfrac12\,;\tfrac12\,;-1)$ pour $\overrightarrow{IJ}$.

Les coordonnées de $\overrightarrow{AC}$ sont $(1\,;1\,;0)$. Celles de $\overrightarrow{AE}$ sont $(0\,;0\,;1)$.

La moitié de $\overrightarrow{AC}$ donne les deux premières coordonnées de $\overrightarrow{IJ}$. En retranchant $\overrightarrow{AE}$, on obtient sa dernière coordonnée.

$$
\overrightarrow{IJ}=\tfrac12\overrightarrow{AC}-\overrightarrow{AE}
$$

Ainsi $\overrightarrow{IJ}$ appartient au plan vectoriel engendré par $\overrightarrow{AC}$ et $\overrightarrow{AE}$. **Les trois vecteurs sont coplanaires.**

### Q20

**Question 3**

> [!INDICATION]
> Lisez les coefficients de $t$ dans les deux représentations paramétriques. Testez si le même facteur peut faire passer d’un vecteur directeur à l’autre.

#### Solution

Le paramètre $t$ détermine le déplacement par rapport au point obtenu quand $t=0$. Ses coefficients donnent le vecteur directeur $\vec u_1(1\,;-2\,;3)$ pour $d_1$. Pour $d_2$, ils donnent $\vec u_2(1\,;1\,;2)$.

Pour que les deux vecteurs soient colinéaires, leurs premières coordonnées, toutes deux égales à $1$, imposeraient un facteur de proportionnalité égal à $1$. Leurs deuxièmes coordonnées sont différentes, ce qui exclut ce facteur. **Les droites $d_1$ et $d_2$ ne sont pas parallèles.**

### Q21

**Question 4**

> [!INDICATION]
> Tirez un vecteur normal de l’équation de $P$. Quel produit scalaire faut-il calculer pour comparer cette normale et la direction de la droite ?

> [!INDICATION]
> Prenez aussi le point de $d_2$ obtenu pour $t=0$ et testez son appartenance au plan.

#### Solution

D’après l’équation de $P$, un vecteur normal est $\vec n(1\,;3\,;-2)$. On teste son orthogonalité avec le vecteur directeur $\vec u_2(1\,;1\,;2)$.

$$
\vec u_2\cdot\vec n=1+3-4
$$

Le produit scalaire est nul. La direction de $d_2$ est donc parallèle au plan. Pour préciser la position de la droite, on prend son point de coordonnées $(4\,;1\,;8)$ à $t=0$. La substitution dans le membre de gauche de l’équation du plan donne

$$
4+3\times1-2\times8+2=-7
$$

Le point est extérieur au plan. On conclut que **$d_2$ est strictement parallèle à $P$**.

### Q22

**Question 5**

> [!INDICATION]
> Pour prouver que $L$ est le pied de la perpendiculaire issue de $M$, cherchez deux conditions. L’une porte sur le point et l’autre sur la direction de $(LM)$.

#### Solution

Le premier test porte sur l’appartenance de $L(4\,;0\,;3)$ à $P$.

$$
4+3\times0-2\times3+2=0
$$

Le deuxième porte sur la direction de la droite $(LM)$. En retranchant les coordonnées de $L$ à celles de $M$, on trouve $(1\,;3\,;-2)$. Ce sont les coordonnées d’un vecteur normal à $P$.

La droite $(LM)$ est donc perpendiculaire à $P$ et le coupe en $L$. **Le point $L$ est le projeté orthogonal de $M$ sur $P$.**

> [!METHODE]
> Pour vérifier un projeté annoncé, substituez d’abord ses coordonnées dans l’équation du plan. Comparez ensuite le vecteur qui relie les deux points à un vecteur normal.

## Exercice au choix du candidat (5 points)

Le jour de l’épreuve, traitez un seul des exercices A et B.

## Exercice A

Pour réfuter une affirmation universelle, un seul contre-exemple suffit. Pour une affirmation vraie, appliquez le résultat de cours au cas général et vérifiez ses hypothèses.

### Q23

**Affirmation 1**

> [!INDICATION]
> Testez l’égalité avec des exposants simples. Rappelez ensuite la règle de l’exponentielle d’une somme.

#### Solution

Choisissons les deux réels nuls. L’expression de gauche vaut $1$ et celle de droite vaut $2$. Ce contre-exemple suffit pour conclure que **l’affirmation est fausse**.

En général, une exponentielle transforme une somme d’exposants en produit. La règle applicable donne

$$
(\mathrm e^{a+b})^2=\mathrm e^{2a}\mathrm e^{2b}
$$

### Q24

**Affirmation 2**

> [!INDICATION]
> Dérivez le produit de la fonction affine et de l’exponentielle. Calculez la pente de la tangente en $0$ et l’ordonnée de son point de contact.

#### Solution

La fonction donnée est $f(x)=-2+(3-x)\mathrm e^x$. La dérivée du produit contient un terme dû à la dérivée de chaque facteur.

$$
f'(x)=-\mathrm e^x+(3-x)\mathrm e^x
$$

$$
f'(x)=(2-x)\mathrm e^x
$$

À l’abscisse $0$, l’ordonnée du point de contact est $f(0)=1$ et la pente est $f'(0)=2$. La tangente d’une fonction dérivable en une abscisse $a$ a pour équation $y=f'(a)(x-a)+f(a)$. Ici, on obtient

$$
\boxed{y=2x+1}
$$

**L’affirmation est vraie.**

### Q25

**Affirmation 3**

> [!INDICATION]
> La différence de deux exponentielles tendant vers $+\infty$ demande une transformation. Cherchez un facteur commun.

> [!INDICATION]
> Mettez $\mathrm e^x$ en facteur dans la différence des exponentielles et étudiez séparément le terme fractionnaire.

#### Solution

On factorise les deux premiers termes.

$$
\mathrm e^{2x}-\mathrm e^x=\mathrm e^x(\mathrm e^x-1)
$$

Quand $x$ tend vers $+\infty$, chacun des facteurs tend vers $+\infty$. Leur produit tend donc vers $+\infty$.

Le dernier terme $3/x$ tend vers $0$. Ainsi

$$
\boxed{\lim_{x\to+\infty}\left(\mathrm e^{2x}-\mathrm e^x+\frac3x\right)=+\infty}
$$

**L’affirmation est fausse.**

### Q26

**Affirmation 4**

> [!INDICATION]
> La fonction s’annule-t-elle sur l’intervalle ? Peut-elle s’y annuler plus d’une fois ?

> [!INDICATION]
> Étudiez les signes aux deux bornes de l’intervalle, puis le signe de la dérivée sur l’intervalle.

#### Solution

Soit $h(x)=1-x+\mathrm e^{-x}$. C’est une fonction continue sur $[0\,;2]$. À gauche, on a

$$
h(0)=2
$$

À droite, on obtient

$$
h(2)=-1+\mathrm e^{-2}
$$

Cette valeur est strictement négative puisque $\mathrm e^{-2}<1$. Le théorème des valeurs intermédiaires fournit au moins un zéro dans $]0\,;2[$.

$$
h'(x)=-1-\mathrm e^{-x}
$$

La dérivée est strictement négative sur $[0\,;2]$. La stricte décroissance montre que $h$ prend la valeur $0$ au plus une fois sur cet intervalle. **L’affirmation est vraie.**

### Q27

**Affirmation 5**

> [!INDICATION]
> Quelle dérivée faut-il étudier pour appliquer un critère de convexité ? Utilisez le signe de l’exponentielle.

#### Solution

La fonction $g(x)=x^2-5x+\mathrm e^x$ est deux fois dérivable sur $\mathbb R$. On calcule successivement

$$
g'(x)=2x-5+\mathrm e^x
$$

$$
g''(x)=2+\mathrm e^x
$$

La dérivée seconde est strictement positive sur $\mathbb R$. Une fonction deux fois dérivable dont la dérivée seconde est positive est convexe. **L’affirmation est vraie.**

## Exercice B

Sur $]0\,;+\infty[$, le logarithme népérien est strictement croissant et sa dérivée est $1/x$. Sa valeur en $1$ est nulle. Le signe de la dérivée première commande les variations, tandis qu’un changement de signe de la dérivée seconde permet de repérer une inflexion.

### Q28

**Question 1**

> [!INDICATION]
> Reliez l’ordonnée de $A$ à la valeur de la fonction. Quel est le coefficient directeur d’une droite horizontale ?

#### Solution

Puisque $A(1\,;4)$ appartient à la courbe représentative de $f$, son ordonnée vaut $f(1)$.

$$
\boxed{f(1)=4}
$$

La dérivée $f'(1)$ est le coefficient directeur de la tangente en $A$. La tangente est horizontale, donc

$$
\boxed{f'(1)=0}
$$

### Q29

**Question 2**

> [!INDICATION]
> Appliquez la règle de dérivation d’un quotient. Pour simplifier le numérateur, utilisez le facteur $x$ du dénominateur initial.

#### Solution

On pose $u(x)=a+b\ln x$ et $v(x)=x$ pour $x>0$. On trouve $u'(x)=b/x$ et $v'(x)=1$. Comme $v(x)$ est strictement positif, on utilise la règle

$$
\left(\frac uv\right)'=\frac{u'v-uv'}{v^2}
$$

En remplaçant les fonctions par leurs expressions, il vient

$$
f'(x)=\frac{(b/x)x-(a+b\ln x)}{x^2}
$$

On simplifie le premier produit et on distribue le signe moins.

$$
\boxed{f'(x)=\frac{b-a-b\ln x}{x^2}}
$$

### Q30

**Question 3**

> [!INDICATION]
> Évaluez la fonction et sa dérivée en $1$. Combinez ces expressions avec les renseignements tirés du point $A$ et de sa tangente.

#### Solution

Comme $\ln 1=0$, l’expression de la fonction en $1$ donne $f(1)=a$. La valeur de l’ordonnée de $A$ fixe donc le premier paramètre.

$$
\boxed{a=4}
$$

La dérivée en $1$ vaut $b-a$. Puisque la tangente est horizontale, on obtient $b-a=0$. Le second paramètre coïncide avec le premier.

$$
\boxed{b=4}
$$

### Q31

**Question 4**

> [!INDICATION]
> En zéro, étudiez le numérateur et le facteur $1/x$. À l’infini, isolez le quotient $\ln x/x$ et rappelez le résultat de croissance comparée.

#### Solution

En zéro à droite, le numérateur $4+4\ln x$ tend vers $-\infty$. Le facteur $1/x$ tend vers $+\infty$. Le produit de ces deux termes donne

$$
\boxed{\lim_{x\to0^+}f(x)=-\infty}
$$

Lorsque $x$ tend vers $+\infty$, on écrit

$$
f(x)=\frac4x+4\frac{\ln x}{x}
$$

Le terme $4/x$ tend vers $0$. Par croissance comparée du logarithme et de la fonction $x\mapsto x$, le quotient $\ln x/x$ tend aussi vers $0$. Finalement

$$
\boxed{\lim_{x\to+\infty}f(x)=0}
$$

### Q32

**Question 5**

> [!INDICATION]
> Remplacez $a$ et $b$ dans la dérivée. Pour déterminer son signe, utilisez la valeur de $\ln 1$ et la croissance du logarithme.

#### Solution

Avec les paramètres trouvés, la dérivée se réduit à

$$
f'(x)=-\frac{4\ln x}{x^2}
$$

Le dénominateur est positif. Sur $]0\,;1[$, le logarithme est négatif, donc $f'(x)>0$. En $1$, la dérivée s’annule. Sur $]1\,;+\infty[$, le logarithme est positif, donc $f'(x)<0$. On reporte aussi la valeur $f(1)=4$ et les limites aux deux extrémités.

$$
\begin{array}{c|ccccc}
x & 0^+ & & 1 & & +\infty \\ \hline
\text{Signe de } f'(x) & & + & 0 & - & \\ \hline
f(x) & -\infty & \nearrow & 4 & \searrow & 0
\end{array}
$$

La fonction atteint donc son maximum de $4$ en $1$.

### Q33

**Question 6**

> [!INDICATION]
> Écrivez $f'$ comme produit d’un logarithme et d’une puissance de $x$. Dérivez chacun des facteurs et mettez les termes au même dénominateur.

#### Solution

On part de $f'(x)=-4x^{-2}\ln x$. Le facteur $-4x^{-2}$ a pour dérivée $8x^{-3}$. La règle du produit donne, pour $x>0$,

$$
f''(x)=8x^{-3}\ln x-4x^{-2}\frac1x
$$

On met $x^{-3}$ en facteur, puis on utilise $x^{-3}=1/x^3$.

$$
\boxed{f''(x)=\frac{-4+8\ln x}{x^3}}
$$

### Q34

**Question 7**

> [!INDICATION]
> Repérez l’unique zéro possible de la dérivée seconde. Étudiez ensuite le signe de part et d’autre.

> [!INDICATION]
> Utilisez l’exponentielle pour obtenir l’abscisse. Pour l’ordonnée, remplacez directement le logarithme de cette abscisse par la valeur que vous avez trouvée.

#### Solution

Pour $x>0$, le dénominateur $x^3$ est positif. Résoudre $f''(x)=0$ revient donc à résoudre

$$
\ln x=\frac12
$$

Cette équation a une unique solution $x_B=\sqrt{\mathrm e}$. Le logarithme étant strictement croissant, $-4+8\ln x$ est strictement négatif sur $]0\,;\sqrt{\mathrm e}[$ et strictement positif sur $]\sqrt{\mathrm e}\,;+\infty[$. La courbe passe de la concavité à la convexité en cette abscisse. Ce changement de signe se produit une seule fois.

Pour calculer l’ordonnée, on remplace $\ln(\sqrt{\mathrm e})$ par $1/2$ dans l’expression de $f$.

$$
f(\sqrt{\mathrm e})=\frac{4+4\times \tfrac12}{\sqrt{\mathrm e}}
$$

**L’unique point d’inflexion est $B(\sqrt{\mathrm e}\,;\tfrac{6}{\sqrt{\mathrm e}})$.**

> [!PIEGE]
> Pour conclure à un point d’inflexion, vérifiez le changement de signe de la dérivée seconde autour de son zéro.

## Bilan

- **Probabilités.** S’exercer à lire l’ordre des événements dans une probabilité conditionnelle. Dans une répétition indépendante, passer par le complément de « au moins un » ramène le calcul à une puissance. Pour résoudre une inégalité sur l’exposant, justifier le sens de l’inégalité après chaque opération.
- **Suites.** Utiliser la croissance de la fonction d’itération pour transmettre un encadrement. Établir la convergence avant de passer à l’équation de point fixe. Dans un algorithme de seuil, suivre à la fois le terme calculé et l’indice renvoyé.
- **Géométrie.** Revoir les coordonnées du milieu et les combinaisons linéaires de vecteurs. Pour une projection, rédiger les deux vérifications d’appartenance et d’orthogonalité.
- **Analyse.** Reprendre les dérivées de produits et de quotients, la croissance comparée du logarithme et les hypothèses du théorème des valeurs intermédiaires. Pour une étude de courbe, utiliser la dérivée première pour les variations et la dérivée seconde pour les changements de convexité.
