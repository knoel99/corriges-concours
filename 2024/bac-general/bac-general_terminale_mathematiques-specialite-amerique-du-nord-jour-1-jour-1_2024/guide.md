# Bac général Terminale — Mathématiques (spécialité) — Amérique du Nord, jour 1 2024 · Corrigé guidé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | GPT-6.2 Sol | max · standard | non renseignée | — |
| Révision | GPT-6.3 Astra | ultra · standard | 15/12/2026 | [voir le diff](https://github.com/knoel99/corriges-concours/commit/f934a3d68d87485d20d702463ed7ab264dda9928#diff-748c80bd173153f20f8eccc9ef9cbffd81fc40dc36f7614ecbb4b99ce4973721) |

## Présentation du sujet

L’épreuve 24-MATJ1AN1 dure quatre heures. Elle comporte quatre exercices indépendants. La calculatrice avec mode examen actif ou la calculatrice sans mémoire de type collège est autorisée.

- **Exercice 1 (5 points).** Un tirage isolé mobilise l’arbre pondéré et les probabilités conditionnelles. Les tirages répétés font intervenir la loi binomiale, une probabilité de dépassement et une inégalité à résoudre avec le logarithme.
- **Exercice 2 (4 points).** Les quatre items du QCM portent sur les représentations paramétriques, la position relative de deux droites et l’équation cartésienne d’un plan.
- **Exercice 3 (5 points).** La tangente et la convexité sont d’abord lues sur une figure. Les dérivées et les limites permettent ensuite de justifier les variations et de localiser un zéro.
- **Exercice 4 (6 points).** On établit la convergence d’une suite d’intégrales, puis on calcule sa limite et son terme général. Le dernier item traduit un seuil strict en condition de boucle Python.

L’arbre pondéré, les premiers items du QCM, l’équation de la tangente et le calcul de $I_0$ offrent des points d’entrée courts. Gardez du temps pour rédiger les deux intégrations par parties et les justifications de seuil. Cherchez chaque question avant de consulter ses indications.

## Exercice 1 · Partie A

L’arbre distingue la rareté de l’objet, puis sa nature. La probabilité d’un chemin complet s’obtient en multipliant les poids des branches de ce chemin.

### Q1

> [!INDICATION]
> Choisissez d’abord les branches qui décrivent la rareté. Les probabilités de tirer une épée dépendent de cette première étape.

> [!INDICATION]
> Complétez chaque embranchement avec la probabilité de l’événement contraire, puis repérez le chemin correspondant à une épée rare.

#### Solution

Le premier embranchement oppose un objet rare à un objet commun. À partir de chacune de ces branches, on distingue épée et bouclier. Les deux poids qui partent d’un même nœud ont pour somme 1.

```text
Tirage
├── Rare (0,07)
│   ├── Épée (0,80)
│   └── Bouclier (0,20)
└── Commun (0,93)
    ├── Épée (0,40)
    └── Bouclier (0,60)
```

Le chemin « rare puis épée » représente $R\cap E$. Son second poids est la probabilité conditionnelle $P_R(E)$.

$$
P(R\cap E)=P(R)P_R(E)
$$

En multipliant $0{,}07$ par $0{,}80$, on trouve

$$
\boxed{P(R\cap E)=0{,}056}
$$

### Q2

> [!INDICATION]
> Recensez tous les chemins qui se terminent par une épée. Ces chemins peuvent-ils se produire lors du même tirage ?

#### Solution

L’événement $E$ réunit deux événements disjoints, $R\cap E$ et $\overline R\cap E$. On applique la formule des probabilités totales.

$$
P(E)=P(R\cap E)+P(\overline R\cap E)
$$

Le premier chemin a pour poids $0{,}056$. Le second a pour poids le produit de $0{,}93$ et de $0{,}40$.

$$
P(\overline R\cap E)=0{,}372
$$

La somme donne

$$
\boxed{P(E)=0{,}428}
$$

### Q3

> [!INDICATION]
> Identifiez l’événement qui est déjà réalisé dans la question. Il détermine l’ensemble des tirages parmi lesquels on cherche la proportion d’objets rares.

> [!INDICATION]
> Dans la formule de la probabilité conditionnelle, utilisez le résultat de Q1 au numérateur et celui de Q2 au dénominateur.

#### Solution

La condition est que le joueur a tiré une épée. Comme $P(E)$ est strictement positive, la probabilité demandée est

$$
P_E(R)=\frac{P(R\cap E)}{P(E)}
$$

$$
P_E(R)=\frac{0{,}056}{0{,}428}
$$

Le quotient vaut environ $0{,}130841$. **Au millième, la probabilité cherchée vaut $0{,}131$.**

> [!PIEGE]
> Le poids de $0{,}80$ est calculé parmi les objets rares. La question restreint les tirages aux épées. En lisant une probabilité conditionnelle, commencez par repérer la population sur laquelle porte la condition.

## Exercice 1 · Partie B

Le succès d’une épreuve de Bernoulli est l’issue qu’on a choisi de compter. Pour un nombre de succès, on cherche si les répétitions sont indépendantes et si la probabilité de succès reste constante.

### Q1

> [!INDICATION]
> Précisez le succès, sa probabilité et le nombre de tirages indépendants. Quelle loi décrit le nombre de succès et comment calcule-t-on son espérance ?

#### Solution

Il y a 30 tirages indépendants. Chaque tirage est une épreuve de Bernoulli dont le succès, « obtenir un objet rare », a la probabilité $0{,}07$. Le nombre $X$ de succès **suit la loi binomiale $\mathcal B(30\,;0{,}07)$.**

L’espérance d’une loi binomiale est le produit du nombre d’essais par la probabilité de succès.

$$
\mathbb E(X)=30\times 0{,}07
$$

$$
\boxed{\mathbb E(X)=2{,}1}
$$

Sur un grand nombre de séries de 30 tirages, le joueur obtient en moyenne 2,1 objets rares par série.

### Q2

> [!INDICATION]
> Repérez la plus grande valeur entière autorisée par l’inégalité stricte. Additionnez ensuite les probabilités depuis zéro jusqu’à cette valeur ou utilisez la fonction binomiale cumulée de la calculatrice.

#### Solution

Comme $X$ est entier, $X<6$ signifie que $X$ prend l’une des valeurs de 0 à 5.

Pour $j$ succès, le coefficient $\binom{30}{j}$ compte les façons de placer les succès parmi les 30 tirages. Pour chaque placement, l’indépendance donne une probabilité de $(0{,}07)^j(0{,}93)^{30-j}$. On additionne les probabilités pour les valeurs admises de $j$.

$$
P(X<6)=\sum_{j=0}^{5}\binom{30}{j}(0{,}07)^j(0{,}93)^{30-j}
$$

La somme vaut environ $0{,}983768$. Ainsi,

$$
\boxed{P(X<6)\approx 0{,}984}
$$

### Q3

> [!INDICATION]
> Quand le nombre minimal d’objets rares exigé augmente, comment évolue la probabilité de l’atteindre ?

> [!INDICATION]
> Pour tester un petit seuil, trouvez les valeurs de $X$ qui le font échouer. Ces valeurs permettent de calculer rapidement la probabilité par complément.

#### Solution

Lorsque $k$ augmente, les événements « obtenir au moins $k$ objets rares » sont emboîtés. Leurs probabilités décroissent donc. Cherchons deux seuils entiers consécutifs, avec une probabilité d’au moins $0{,}5$ pour le premier et une probabilité inférieure à $0{,}5$ pour le second.

Le contraire de $X\geq 2$ regroupe les cas de 0 et de 1 succès. On soustrait leurs probabilités à 1, ce qui donne $P(X\geq 2)$ par le calcul suivant.

$$
1-0{,}93^{30}-30\times 0{,}07\times 0{,}93^{29}\approx 0{,}631
$$

Pour passer au seuil de 3, on enlève aussi la probabilité d’avoir exactement deux succès. En reprenant le calcul exact du seuil de 2, on obtient pour $P(X\geq 3)$

$$
1-0{,}93^{30}-30\times 0{,}07\times 0{,}93^{29}-\binom{30}{2}(0{,}07)^2(0{,}93)^{28}\approx 0{,}351
$$

Le seuil de 2 satisfait la condition et tout seuil entier supérieur a une probabilité au plus égale à celle du seuil de 3. **La valeur maximale est donc $k=2$. Le joueur a au moins une chance sur deux de recevoir au moins deux objets rares en 30 tirages.**

### Q4

> [!INDICATION]
> Décrivez l’événement contraire de « obtenir au moins un objet rare », puis calculez sa probabilité à l’aide de l’indépendance.

> [!INDICATION]
> Isolez la puissance de $0{,}93$. Appliquez le logarithme et examinez le signe du coefficient de $N$ avant de diviser.

#### Solution

On conserve le modèle des tirages indépendants. Obtenir zéro objet rare signifie obtenir un objet commun à chacun des $N$ tirages. La probabilité de cet événement est $0{,}93^N$. La probabilité d’avoir au moins un objet rare vaut $1-0{,}93^N$.

Exiger que cette dernière probabilité atteigne au moins $0{,}95$ revient à exiger que la probabilité de zéro objet rare soit au plus $0{,}05$.

$$
0{,}93^N\leq 0{,}05
$$

Le logarithme est strictement croissant sur $]0\,;+\infty[$. On obtient l’inégalité équivalente

$$
N\ln(0{,}93)\leq\ln(0{,}05)
$$

Puisque $\ln(0{,}93)$ est strictement négatif, la division inverse le sens de l’inégalité.

$$
N\geq\frac{\ln(0{,}05)}{\ln(0{,}93)}
$$

Le quotient vaut environ $41{,}28$. Le plus petit entier supérieur ou égal à ce quotient est 42. On peut contrôler les deux entiers qui l’encadrent par retour à la probabilité d’obtenir au moins un objet rare.

$$
1-0{,}93^{41}\approx 0{,}948973
$$

$$
1-0{,}93^{42}\approx 0{,}952545
$$

**Il faut que le ticket permette de tirer au minimum 42 objets.**

## Exercice 2

Sur la copie, indiquez le numéro de chaque question et la lettre choisie. Aucune justification n’est demandée. Les solutions expliquent comment reconnaître la proposition exacte.

### Q1

> [!INDICATION]
> Choisissez l’un des deux points comme point de départ. Calculez les trois composantes d’un vecteur directeur avec les coordonnées de l’autre point.

#### Solution

On part de $A(1\,;0\,;3)$. Pour obtenir un vecteur directeur, on soustrait les coordonnées de $A$ à celles de $B(4\,;1\,;0)$.

$$
\overrightarrow{AB}=(3\,;1\,;-3)
$$

Les points de la droite s’obtiennent en ajoutant à $A$ un multiple $t\overrightarrow{AB}$, avec $t$ réel. Les composantes du vecteur directeur sont donc les coefficients de $t$ dans le système suivant.

$$
\begin{cases}
x=1+3t\\
y=t\\
z=3-3t
\end{cases}
$$

On retrouve $A$ pour $t=0$ et $B$ pour $t=1$. **Réponse c.**

### Q2

> [!INDICATION]
> Utilisez l’ordonnée d’un point proposé pour déterminer son paramètre éventuel. Vérifiez ensuite les deux autres coordonnées avec ce même paramètre.

#### Solution

Sur $(d)$, la relation $y=6t$ fixe le paramètre à partir de l’ordonnée.

Les points $M$, $N$ et $P$ ont tous pour ordonnée 6. Le paramètre imposé est donc $t=1$. Avec cette valeur, la droite donne le point $(7\,;6\,;2)$, qui est distinct des trois points proposés.

Pour $R(-3\,;-9\,;7)$, le paramètre imposé est $t=-3/2$. Il donne

$$
3+4\left(-\frac32\right)=-3
$$

$$
4-2\left(-\frac32\right)=7
$$

Les trois coordonnées concordent pour ce paramètre. **Le point $R$ appartient à $(d)$. Réponse d.**

### Q3

> [!INDICATION]
> Comparez d’abord les vecteurs directeurs. Si les directions diffèrent, la question se ramène à chercher un point commun.

> [!INDICATION]
> Pour un point commun, les paramètres des deux droites doivent donner les mêmes trois coordonnées. Déterminez-les avec deux coordonnées et contrôlez la troisième.

#### Solution

Les vecteurs directeurs sont $(4\,;6\,;-2)$ pour $(d)$ et $(3\,;-2\,;1)$ pour $(d')$. Pour passer du premier au second par multiplication, les premières composantes imposeraient un coefficient positif. Les deuxièmes composantes sont de signes opposés. Les vecteurs sont donc non colinéaires.

S’il existait un point commun, l’égalité des coordonnées $z$ imposerait

$$
4-2t=1+k
$$

On en déduit $k=3-2t$. En remplaçant dans l’égalité des coordonnées $y$, on obtient

$$
6t=-1-2(3-2t)
$$

Cette équation impose $t=-7/2$, puis $k=10$. On trouve alors l’abscisse $-11$ sur $(d)$ et l’abscisse $28$ sur $(d')$.

Deux droites d’un même plan qui ont des directions différentes se coupent. Ici, les directions diffèrent et l’incompatibilité des abscisses exclut tout point commun. **Les deux droites sont non coplanaires. Réponse b.**

### Q4

> [!INDICATION]
> Reliez la direction d’une droite perpendiculaire à un plan aux coefficients de l’équation du plan. Puis utilisez le point imposé pour trouver le terme constant.

#### Solution

Puisque $(d)$ est perpendiculaire à $(P)$, un vecteur directeur de $(d)$ est normal à $(P)$. On peut prendre le vecteur $(2\,;3\,;-1)$, obtenu en divisant $(4\,;6\,;-2)$ par 2. Une équation du plan s’écrit donc

$$
2x+3y-z+c=0
$$

Le plan contient $I(2\,;1\,;0)$. En remplaçant les coordonnées, on obtient

$$
4+3+c=0
$$

Ainsi, $c=-7$. **Réponse a.** L’équation est

$$
\boxed{2x+3y-z-7=0}
$$

> [!METHODE]
> Pour vérifier une équation cartésienne de plan, contrôlez séparément son vecteur normal et l’appartenance du point imposé. La direction du vecteur normal fixe l’orientation et le point fixe le terme constant.

## Exercice 3 · Partie A — Lectures graphiques

Le nombre dérivé se lit sur la pente de la tangente. Les variations apparentes des pentes le long de la courbe donnent une conjecture sur la convexité.

### Q1

> [!INDICATION]
> Calculez le coefficient directeur de $(T)$ avec les deux points fournis. Repérez ensuite lequel donne directement l’ordonnée à l’origine.

#### Solution

Le nombre dérivé $f'(1)$ est le coefficient directeur de la tangente à la courbe au point d’abscisse 1. En allant de $B(0\,;-4)$ à $A(1\,;-1)$, l’abscisse augmente de 1 et l’ordonnée augmente de 3. Ainsi,

$$
f'(1)=\frac{-1-(-4)}{1-0}
$$

$$
\boxed{f'(1)=3}
$$

Le point $B$ a pour abscisse 0. La tangente coupe donc l’axe des ordonnées à la hauteur $-4$. Son équation réduite est

$$
\boxed{y=3x-4}
$$

### Q2

> [!INDICATION]
> Parcourez la courbe de gauche à droite en imaginant ses tangentes successives. Repérez là où leur pente paraît changer de sens de variation.

> [!INDICATION]
> Comparez la position de la courbe par rapport à $(T)$ au voisinage de $A$, de part et d’autre du point de contact.

#### Solution

Sur la portion visible à gauche de $A$, les pentes semblent diminuer. À droite de $A$, elles semblent augmenter. La courbe passe du dessous au-dessus de sa tangente en $A$. Ces observations conduisent à la conjecture suivante sur le domaine de $f$.

- **$f$ semble concave sur $]0\,;1]$ et convexe sur $[1\,;+\infty[$.**
- **$A$ semble être un point d’inflexion.**

> [!METHODE]
> Pour une fonction dérivable, des pentes décroissantes correspondent à la concavité et des pentes croissantes à la convexité. Un point où la courbe change de convexité est un point d’inflexion. La partie B établit ces propriétés sur les intervalles entiers.

## Exercice 3 · Partie B — Étude analytique

La simplification du logarithme donne une expression plus pratique pour les limites et les dérivées. Le signe de $f''$ permettra d’étudier la convexité et de trouver le minimum de $f'$.

### Q1

> [!INDICATION]
> Réécrivez $\ln(x^2)$ sur le domaine. À chaque borne, examinez séparément le produit qui contient le logarithme et le terme inverse.

> [!INDICATION]
> Au voisinage de zéro, utilisez le résultat de croissance comparée sur le produit de $x$ par $\ln x$.

#### Solution

Puisque $x$ est strictement positif, $\ln(x^2)=2\ln x$. On a donc

$$
f(x)=2x\ln x-\frac1x
$$

En $+\infty$, les facteurs $x$ et $\ln x$ tendent tous deux vers $+\infty$, tandis que $1/x$ tend vers 0. Par produit puis par somme,

$$
\boxed{\lim_{x\to+\infty} f(x)=+\infty}
$$

En $0^+$, la croissance comparée donne

$$
\lim_{x\to0^+} x\ln x=0
$$

On peut retrouver cette limite en posant $t=1/x$. Alors $t$ tend vers $+\infty$ et le produit devient $-\ln t/t$, qui tend vers 0. Comme $-1/x$ tend vers $-\infty$, on obtient

$$
\boxed{\lim_{x\to0^+} f(x)=-\infty}
$$

### Q2

> [!INDICATION]
> Pour a, appliquez la règle de dérivation d’un produit à $2x\ln x$. Dérivez séparément le terme en $x^{-1}$ avec son signe.

> [!INDICATION]
> Pour b, dérivez l’expression obtenue, puis réduisez les deux termes au dénominateur $x^3$. Cherchez une identité remarquable au numérateur.

#### Solution

**a.** Dans la dérivée du produit, le terme provenant de la dérivée de $\ln x$ vaut $2x\cdot(1/x)$, donc 2. La dérivée de $-x^{-1}$ est $x^{-2}$. Pour tout $x>0$, il vient

$$
\boxed{f'(x)=2\ln x+2+\frac1{x^2}}
$$

**b.** La dérivation de $2\ln x$ donne $2/x$. Celle de $x^{-2}$ donne $-2/x^3$.

$$
f''(x)=\frac2x-\frac2{x^3}
$$

$$
f''(x)=\frac{2(x^2-1)}{x^3}
$$

En factorisant la différence de deux carrés, on obtient

$$
\boxed{f''(x)=\frac{2(x+1)(x-1)}{x^3}}
$$

### Q3

> [!INDICATION]
> Pour a, isolez le facteur de $f''(x)$ dont le signe varie sur le domaine. Utilisez le lien entre dérivée seconde et convexité.

> [!INDICATION]
> Pour b, lisez les variations de $f'$ à partir du même signe. Cherchez la plus petite valeur de $f'$ et calculez-la.

#### Solution

**a.** Le dénominateur $x^3$ et le facteur $x+1$ sont strictement positifs sur le domaine. Le signe de $f''(x)$ est celui de $x-1$.

$$
\begin{array}{c|ccc}
x & ]0\,;1[ & 1 & ]1\,;+\infty[ \\
\hline
\text{Signe de } f''(x) & - & 0 & +
\end{array}
$$

La fonction **$f$ est concave sur $]0\,;1]$ et convexe sur $[1\,;+\infty[$**. Comme $f''$ change de signe en 1, le point $A(1\,;-1)$ est un point d’inflexion.

**b.** La dérivée de $f'$ est $f''$. Le signe trouvé en a entraîne que $f'$ est strictement décroissante sur $]0\,;1]$, puis strictement croissante sur $[1\,;+\infty[$. Son minimum est sa valeur en 1.

$$
f'(1)=2\ln 1+2+\frac1{1^2}
$$

$$
f'(1)=3
$$

Toutes les valeurs de $f'$ sont donc supérieures ou égales à 3. **Comme $f'$ est strictement positive, $f$ est strictement croissante sur $]0\,;+\infty[$.**

> [!PIEGE]
> Le signe de $f''$ renseigne sur les variations de $f'$. Pour établir les variations de $f$, déterminez ensuite le signe de $f'$.

### Q4

> [!INDICATION]
> Pour a, cherchez deux valeurs de signes opposés et utilisez la continuité. Quelle propriété démontrée en Q3 permet de garantir qu’il y a un seul zéro ?

> [!INDICATION]
> Pour l’arrondi en b, repérez un centième possible avec la calculatrice, puis testez les deux bornes à un demi-centième de cette valeur.

> [!INDICATION]
> Remplacez $x$ par $\alpha$ dans la définition de $f$. Isolez le logarithme, puis utilisez sa fonction réciproque.

#### Solution

**a.** La fonction $f$ est continue sur $[1\,;2]$. On a $f(1)=-1$ et $f(2)=2\ln 4-1/2$, qui vaut environ $2{,}273$. Par le théorème des valeurs intermédiaires, il existe un zéro entre 1 et 2.

Puisque $f$ est strictement croissante sur tout son domaine, elle atteint la valeur zéro une seule fois. **L’équation $f(x)=0$ a donc une unique solution $\alpha$ sur $]0\,;+\infty[$.**

**b.** À la calculatrice, on obtient les valeurs suivantes.

$$
f(1{,}325)\approx -0{,}00897
$$

$$
f(1{,}335)\approx 0{,}02238
$$

Comme $f$ est strictement croissante et s’annule en $\alpha$, ce dernier est strictement compris entre $1{,}325$ et $1{,}335$. **Il s’arrondit à $1{,}33$ au centième.**

La relation $f(\alpha)=0$ s’écrit

$$
\alpha\ln(\alpha^2)=\frac1\alpha
$$

On divise par $\alpha$, strictement positif.

$$
\ln(\alpha^2)=\frac1{\alpha^2}
$$

L’exponentielle est la réciproque du logarithme népérien. En l’appliquant aux deux membres de l’égalité, on obtient

$$
\boxed{\alpha^2=\exp\!\left(\frac1{\alpha^2}\right)}
$$

## Exercice 4

La positivité et la comparaison des intégrales permettent d’établir la convergence et la limite à partir des intégrandes. Les deux intégrations par parties calculent ensuite le terme général, que le script évalue aux rangs successifs.

### Q1

> [!INDICATION]
> Simplifiez le facteur exponentiel lorsque $n$ vaut zéro et cherchez une primitive de la fonction restante.

#### Solution

Quand $n=0$, l’exponentielle est égale à 1 sur tout l’intervalle. Une primitive de $\sin x$ est $-\cos x$.

$$
I_0=\int_0^\pi\sin x\,\mathrm dx
$$

$$
I_0=[-\cos x]_0^\pi
$$

Comme $\cos\pi=-1$ et $\cos 0=1$, le calcul de la différence des valeurs de la primitive donne

$$
\boxed{I_0=2}
$$

### Q2

> [!INDICATION]
> Pour a, déterminez le signe de chacun des facteurs de l’intégrande sur $[0\,;\pi]$.

> [!INDICATION]
> Pour b, écrivez la différence sous une seule intégrale et factorisez l’exponentielle commune.

> [!INDICATION]
> Pour c, traduisez les deux inégalités en propriétés de la suite. Quel théorème s’applique ?

#### Solution

**a.** Sur $[0\,;\pi]$, l’exponentielle $e^{-nx}$ est strictement positive et le sinus est positif ou nul. Leur produit est donc positif ou nul. Une fonction continue positive ou nulle sur l’intervalle d’intégration a une intégrale positive ou nulle. Ainsi, **$I_n\geq 0$ pour tout entier naturel $n$.**

**b.** Les deux intégrales ont les mêmes bornes. Par linéarité,

$$
I_{n+1}-I_n=\int_0^\pi \bigl(e^{-(n+1)x}-e^{-nx}\bigr)\sin x\,\mathrm dx
$$

$$
I_{n+1}-I_n=\int_0^\pi e^{-nx}(e^{-x}-1)\sin x\,\mathrm dx
$$

Puisque $x$ est positif ou nul sur cet intervalle, $e^{-x}\leq 1$. Le facteur $e^{-x}-1$ est donc négatif ou nul. Les autres facteurs étant positifs ou nuls, l’intégrande est négatif ou nul. **On a $I_{n+1}-I_n\leq 0$ pour tout $n$ naturel.**

**c.** Par a et b, $(I_n)$ est décroissante et minorée par 0. Le théorème de convergence des suites monotones assure que **la suite $(I_n)$ converge.**

### Q3

> [!INDICATION]
> Pour a, majorez le sinus par une constante et conservez l’exponentielle comme facteur.

> [!INDICATION]
> Pour b, pensez au coefficient qui apparaît en dérivant $e^{-nx}$. Ajustez la primitive pour compenser ce coefficient.

> [!INDICATION]
> Pour c, cherchez un majorant simple qui tend vers zéro. Utilisez aussi le minorant de la question précédente.

#### Solution

**a.** Sur $[0\,;\pi]$, $\sin x\leq 1$. La multiplication par $e^{-nx}$ conserve le sens de cette inégalité. L’intégration sur $[0\,;\pi]$ conserve à son tour l’inégalité, d’où

$$
\boxed{I_n\leq\int_0^\pi e^{-nx}\,\mathrm dx}
$$

**b.** Pour $n\geq 1$, la dérivée de $e^{-nx}$ est le produit de $-n$ par $e^{-nx}$. Une primitive de l’intégrande est donc $-e^{-nx}/n$.

$$
\int_0^\pi e^{-nx}\,\mathrm dx=\left[-\frac{e^{-nx}}n\right]_0^\pi
$$

En prenant la valeur en $\pi$ et en soustrayant celle en 0, on trouve

$$
\boxed{\int_0^\pi e^{-nx}\,\mathrm dx=\frac{1-e^{-n\pi}}n}
$$

**c.** Puisque $e^{-n\pi}>0$, le numérateur $1-e^{-n\pi}$ est inférieur à 1. En combinant la majoration de a et b avec le minorant de Q2.a, on obtient pour $n\geq 1$

$$
0\leq I_n
$$

$$
I_n\leq\frac1n
$$

La suite constante 0 et la suite $(1/n)$ ont la même limite 0. Par le théorème des gendarmes,

$$
\boxed{\lim_{n\to+\infty} I_n=0}
$$

### Q4

> [!INDICATION]
> Pour a, appliquez deux fois l’intégration par parties au même produit. Échangez les rôles des facteurs à dériver et à intégrer.

> [!INDICATION]
> Comparez les termes évalués aux bornes pour les deux choix. Quelles sont les valeurs du sinus et du cosinus en 0 et en $\pi$ ?

> [!INDICATION]
> Pour b, exprimez $J_n$ en fonction de $I_n$ dans l’une des relations, puis éliminez $J_n$ dans l’autre.

#### Solution

**a.** Pour des fonctions dérivables à dérivées continues $u$ et $v$, la formule d’intégration par parties sur $[0\,;\pi]$ est

$$
\int_0^\pi u(x)v'(x)\,\mathrm dx=[uv]_0^\pi-\int_0^\pi u'(x)v(x)\,\mathrm dx
$$

Dans la première intégration, on pose $u(x)=e^{-nx}$ et $v(x)=-\cos x$. Le produit $u'v$ vaut $ne^{-nx}\cos x$.

$$
I_n=\bigl[-e^{-nx}\cos x\bigr]_0^\pi-nJ_n
$$

Le produit évalué en $\pi$ vaut $e^{-n\pi}$ et celui évalué en 0 vaut $-1$. Leur différence donne

$$
\boxed{I_n=1+e^{-n\pi}-nJ_n}
$$

Dans la seconde intégration, on prend $u(x)=\sin x$ et $v(x)=-e^{-nx}/n$, possible pour $n\geq 1$. Cette fois, le produit $u'v$ vaut $-e^{-nx}\cos x/n$.

$$
I_n=\left[-\frac{e^{-nx}\sin x}{n}\right]_0^\pi+\frac{J_n}{n}
$$

Le terme évalué aux bornes est nul car le sinus s’annule aux deux extrémités. On trouve

$$
\boxed{I_n=\frac{J_n}{n}}
$$

**b.** À partir de la seconde relation, on obtient $J_n=nI_n$. En substituant dans la première, il vient

$$
I_n=1+e^{-n\pi}-n^2 I_n
$$

Après regroupement des termes contenant $I_n$, on a

$$
(1+n^2)I_n=1+e^{-n\pi}
$$

Le coefficient $1+n^2$ est strictement positif. Ainsi, pour tout entier $n\geq 1$,

$$
\boxed{I_n=\frac{1+e^{-n\pi}}{n^2+1}}
$$

### Q5

> [!INDICATION]
> Formulez d’abord la condition d’arrêt. La condition écrite après `while` doit être vraie tant que le seuil strict reste à franchir.

> [!INDICATION]
> Vérifiez ce que représentent les variables `n` et `I` au premier test et après un tour de boucle.

#### Solution

La variable `I` contient le terme de rang `n`. Cela vaut à l’initialisation car $I_0=2$, puis chaque itération calcule le terme correspondant au rang augmenté de 1. On doit continuer tant que le terme courant est supérieur ou égal à $0{,}1$. Le script complété est

```python
from math import *
def seuil():
    n = 0
    I = 2
    while I >= 0.1:
        n = n + 1
        I = (1 + exp(-n * pi)) / (n * n + 1)
    return n
```

La suite tend vers 0, donc la boucle s’arrête. Elle teste les rangs dans l’ordre. La décroissance assure qu’après le premier rang retenu, les termes restent inférieurs au seuil.

$$
I_3=\frac{1+e^{-3\pi}}{10}
$$

L’exponentielle est strictement positive, donc $I_3$ dépasse encore $0{,}1$. Le terme suivant vérifie

$$
I_4\approx 0{,}058824
$$

**Le script renvoie 4.**

> [!PIEGE]
> Au rang 3, un affichage arrondi peut donner $0{,}1$. L’expression exacte de $I_3$ permet de voir que le seuil strict reste à franchir.

## Bilan

- Dans un arbre, multipliez les poids d’un chemin et additionnez les poids de chemins disjoints. Pour un seuil binomial, traduisez l’inégalité en valeurs entières avant de calculer le cumul ou son complément.
- Dans l’espace, associez une droite à un point et à un vecteur directeur, puis un plan à un point et à un vecteur normal. Pour tester une intersection de droites, vérifiez les trois coordonnées avec les mêmes paramètres.
- Dans une étude de fonction, le signe de $f''$ donne la convexité et les variations de $f'$. Le minimum de $f'$ peut alors fournir son signe. Pour justifier l’arrondi d’un zéro, utilisez des bornes où les valeurs de la fonction ont des signes opposés.
- Pour une suite d’intégrales, comparez d’abord les intégrandes et appliquez le théorème adapté à l’encadrement. Lors de deux intégrations par parties sur le même produit, calculez chaque terme de bord avant d’éliminer l’intégrale auxiliaire. Pour un seuil strict en Python, vérifiez la condition de continuation à l’égalité.
