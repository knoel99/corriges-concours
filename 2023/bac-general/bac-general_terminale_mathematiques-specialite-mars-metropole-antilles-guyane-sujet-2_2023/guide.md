# Bac général Terminale — Mathématiques (spécialité) (mars) — Métropole, Antilles-Guyane sujet 2 2023 · Corrigé guidé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | GPT-6.2 Sol | max · standard | non renseignée | — |
| Révision | GPT-6.3 Astra | ultra · standard | 15/12/2026 | [voir le diff](https://github.com/knoel99/corriges-concours/commit/fc8fd6a7ccdf7932cb3bfd76be8fc9c342a5f801#diff-132f2e02d0d0707e4e4926063764ec98cabd88b88984a829834d70729a5f8442) |

## Présentation du sujet

L’épreuve de spécialité du 21 mars 2023 dure quatre heures. Les quatre exercices sont obligatoires et valent cinq points chacun.

- **Exercice 1.** Le QCM commence par un calcul d’intersection et de probabilité conditionnelle, puis modélise une série de dix parties par une loi binomiale.
- **Exercice 2.** Deux suites modélisent une population d’insectes. Le premier modèle conduit à une inéquation logarithmique. Le second demande une récurrence, un calcul de limite et l’analyse d’une boucle Python.
- **Exercice 3.** Des équations de plans et des projections orthogonales permettent de calculer une distance, puis de démontrer qu’un quadrilatère est un rectangle.
- **Exercice 4.** L’étude d’une fonction logarithmique mêle limites, dérivation, convexité et comparaison de pentes.

Un repère pour répartir les quatre heures est de consacrer environ quarante minutes au QCM, une heure à chacun des trois exercices suivants et les vingt dernières minutes à la relecture. Les premières questions de chaque exercice mobilisent des calculs courts. La récurrence de l’exercice 2 et la démonstration du rectangle dans l’exercice 3 demandent davantage de rédaction.

Cherchez chaque question, puis utilisez l’indication si vous bloquez. Reprenez le calcul avant d’ouvrir la solution.

## Exercice 1 (5 points)

Le jour de l’épreuve, le numéro et la réponse choisie suffisent. Les solutions détaillent les calculs pour l’entraînement.

**Rappel de cours.** Dans un arbre pondéré, on multiplie les probabilités le long d’un chemin pour obtenir la probabilité de l’intersection. Lorsque des chemins incompatibles mènent au même événement, on additionne leurs probabilités. Pour des épreuves de Bernoulli indépendantes et de même probabilité de succès, le nombre de succès suit une loi binomiale.

### Q1

> [!INDICATION]
> Repérer dans un arbre le chemin où le joueur choisit $A$, puis gagne. Identifier les deux probabilités portées par ce chemin.

#### Solution

La probabilité de choisir $A$ est $P(A)=\frac25$. Une fois $A$ choisi, la probabilité de gagner est $P_A(G)=\frac7{10}$. La probabilité de réaliser les deux événements se calcule par le produit de ces deux probabilités.

$$
P(A\cap G)=\frac25\times\frac7{10}
$$

**Réponse c.** On obtient $\frac7{25}$.

### Q2

> [!INDICATION]
> Décomposer l’événement $G$ selon le monde choisi. Un des deux chemins a déjà été calculé.

> [!INDICATION]
> Une fois la probabilité du chemin passant par $B$ calculée, utiliser la définition d’une probabilité conditionnelle.

#### Solution

Les deux mondes forment une partition. Par la formule des probabilités totales, la probabilité de gagner en passant par $B$ est la différence entre la probabilité totale de gagner et celle de gagner en passant par $A$.

$$
P(B\cap G)=\frac{12}{25}-\frac7{25}
$$

Le monde $B$ est choisi avec la probabilité $1-\frac25$, soit $\frac35$. Pour conditionner par $B$, on divise la probabilité de l’intersection par celle de $B$.

$$
P_B(G)=\frac{\frac5{25}}{\frac35}
$$

**Réponse b.** On obtient $\frac13$.

> [!PIEGE]
> Retrancher à la probabilité totale de gain celle du chemin passant par $A$ donne la probabilité de choisir $B$ **et** de gagner. Pour obtenir la probabilité de gagner **sachant que** $B$ a été choisi, il reste à diviser par $P(B)$.

### Q3

> [!INDICATION]
> Calculer la probabilité d’une suite précise de six parties gagnées et quatre parties non gagnées. Compter ensuite les choix possibles des positions des six gains.

#### Solution

On note $X$ le nombre de parties gagnées. Le tirage avec remise autorise le modèle de dix épreuves indépendantes ayant chacune la même probabilité de succès, $\frac{12}{25}$. Ainsi $X$ suit la loi $\mathcal B\!\left(10,\frac{12}{25}\right)$.

Pour une disposition donnée des six gains, on multiplie six probabilités de gain et quatre probabilités de ne pas gagner. Le facteur $\binom{10}{6}$ compte les choix des six positions gagnantes parmi les dix parties.

$$
P(X=6)=\binom{10}{6}\left(\frac{12}{25}\right)^6\left(\frac{13}{25}\right)^4
$$

La valeur décimale est proche de $0{,}1877933$. **Réponse c.** L’arrondi au millième est $0{,}188$.

### Q4

> [!INDICATION]
> Quelles valeurs du nombre de gains faut-il prendre en compte dans « au plus $n$ » ? Effectuer le calcul pour les quatre propositions.

#### Solution

« Au plus $n$ » inclut toutes les valeurs de $0$ à $n$, bornes comprises. On calcule chaque probabilité de gain à l’aide de la même loi binomiale.

$$
P(X=k)=\binom{10}{k}\left(\frac{12}{25}\right)^k\left(\frac{13}{25}\right)^{10-k}
$$

Pour chaque proposition, on additionne ces probabilités du rang $0$ au rang $n$ avant d’arrondir le cumul.

| $n$ proposé | Valeur approchée de $P(X\le n)$ | Arrondi au millième |
| ---: | ---: | ---: |
| $2$ | $0{,}070216$ | $0{,}070$ |
| $3$ | $0{,}206652$ | $0{,}207$ |
| $4$ | $0{,}427048$ | $0{,}427$ |
| $5$ | $0{,}671180$ | $0{,}671$ |

**Réponse b.** La valeur cherchée correspond à $n=3$.

### Q5

> [!INDICATION]
> Chercher l’événement contraire de « gagner au moins une partie ». Combien d’issues de parties impose-t-il ?

#### Solution

L’événement contraire est « ne gagner aucune partie ». Par indépendance, sa probabilité est $\left(\frac{13}{25}\right)^{10}$. On la retranche de $1$.

$$
\boxed{P(X\ge 1)=1-\left(\frac{13}{25}\right)^{10}}
$$

**Réponse d.**

## Exercice 2 (5 points)

Les suites sont exprimées en millions d’insectes. Le niveau de départ est donc $0{,}1$ et le plafond est $0{,}4$.

## Partie A — Étude d’un premier modèle en laboratoire

**Rappel de cours.** Le terme général d’une suite géométrique vaut $u_0q^n$, où $q$ est la raison et $n$ le rang. Si $q>1$ et si le terme initial est strictement positif, la suite tend vers $+\infty$.

Si $q>0$ et $q\ne 1$, la formule $\ln(q^n)=n\ln q$ permet d’isoler l’indice.

### Q1

> [!INDICATION]
> Traduire la hausse mensuelle en coefficient multiplicateur. Reconnaître le type de suite obtenu.

#### Solution

Augmenter une quantité de $60\,\%$ revient à lui ajouter $0{,}6$ fois sa valeur. À chaque mois, le coefficient multiplicateur est donc $1{,}6$.

$$
u_{n+1}=1{,}6u_n
$$

La suite est géométrique de raison $1{,}6$. Avec le terme initial $u_0=0{,}1$, on obtient

$$
\boxed{u_n=0{,}1\times 1{,}6^n}
$$

### Q2

> [!INDICATION]
> Comparer la raison à $1$, puis tenir compte du signe du premier terme.

#### Solution

Comme $1{,}6>1$, la puissance $1{,}6^n$ tend vers $+\infty$. Le facteur constant $0{,}1$ étant strictement positif, on en déduit

$$
\boxed{\lim_{n\to+\infty}u_n=+\infty}
$$

### Q3

> [!INDICATION]
> Isoler la puissance qui contient $n$ dans l’inéquation.

> [!INDICATION]
> Appliquer le logarithme aux deux membres. Vérifier le signe du nombre par lequel il faut diviser pour isoler $n$.

#### Solution

En divisant l’inéquation $0{,}1\times 1{,}6^n>0{,}4$ par $0{,}1$, on obtient

$$
1{,}6^n>4
$$

Les deux membres sont strictement positifs et le logarithme est strictement croissant. L’inéquation est donc équivalente à

$$
n\ln(1{,}6)>\ln 4
$$

On divise par $\ln(1{,}6)$, qui est strictement positif puisque $1{,}6>1$. La condition devient

$$
n>\frac{\ln 4}{\ln(1{,}6)}
$$

Le quotient est compris entre $2$ et $3$ et vaut environ $2{,}950$. **Le plus petit entier qui convient est $3$.**

> [!METHODE]
> Une fois le seuil réel obtenu, revenir à la condition exacte sur l’entier $n$. Pour une inégalité stricte, si le seuil réel tombe sur un entier, le premier rang admissible est l’entier suivant.

### Q4

> [!INDICATION]
> Reprendre le premier rang trouvé et convertir la population en nombre d’insectes.

#### Solution

Le modèle prévoit $u_3=0{,}4096$ million, soit $409\,600$ insectes au bout de trois mois. Le plafond de $400\,000$ est franchi à ce moment, puis la population modélisée continue d’augmenter. **L’équilibre du milieu naturel serait rompu.**

## Partie B — Étude d’un second modèle

Dans le nouveau modèle, $f(v_n)$ donne la population du mois suivant. Le coefficient multiplicateur $1{,}6(1-v_n)$ dépend de la population du mois courant.

**Rappel de cours.** Une suite croissante et majorée converge. Pour une suite $(v_n)$ définie par $v_{n+1}=f(v_n)$ qui converge vers $\ell$, la continuité de $f$ en $\ell$ permet de conclure que $f(\ell)=\ell$. Cette dernière propriété est admise dans le sujet.

### Q1

> [!INDICATION]
> Appliquer une fois la formule de récurrence à la valeur initiale et convertir le résultat en insectes.

#### Solution

$$
v_1=1{,}6\times 0{,}1-1{,}6\times (0{,}1)^2
$$

Le premier terme du calcul vaut $0{,}16$ et le terme retranché vaut $0{,}016$. On obtient $0{,}144$ million, soit **$144\,000$ insectes au bout d’un mois**.

### Q2.a

> [!INDICATION]
> Soustraire $x$ aux deux membres de l’équation et chercher un facteur commun dans le polynôme.

#### Solution

Résoudre $f(x)=x$ revient à chercher les zéros de $f(x)-x$. On factorise par $x$.

$$
f(x)-x=x(0{,}6-1{,}6x)
$$

Un des deux facteurs doit s’annuler. Le premier donne $x=0$. Le second donne $x=\frac{0{,}6}{1{,}6}$, soit $\frac38$. Les deux valeurs sont dans l’intervalle de définition $\left[0\,;\,\frac12\right]$.

$$
\boxed{\mathcal S=\left\{0\,;\,\frac38\right\}}
$$

### Q2.b

> [!INDICATION]
> Calculer la dérivée et utiliser la borne supérieure de l’intervalle pour étudier son signe.

#### Solution

La fonction est polynomiale. Sa dérivée vaut

$$
f'(x)=1{,}6-3{,}2x
$$

Sur $\left[0\,;\,\frac12\right]$, le terme $3{,}2x$ est au plus égal à $1{,}6$. La dérivée est donc positive ou nulle sur l’intervalle. **La fonction $f$ est croissante sur $\left[0\,;\,\frac12\right]$.**

### Q3.a

> [!INDICATION]
> Vérifier d’abord l’ordre des quatre nombres au rang $0$, à l’aide de la valeur déjà obtenue pour $v_1$.

> [!INDICATION]
> Pour l’hérédité, appliquer $f$ aux termes et aux bornes de l’encadrement. Utiliser la question 2.b pour conserver l’ordre.

#### Solution

On démontre par récurrence la propriété $0\le v_n\le v_{n+1}\le\frac12$.

**Initialisation.** Les valeurs $v_0=0{,}1$ et $v_1=0{,}144$ vérifient bien cet ordre.

**Hérédité.** Supposons la propriété vraie pour un entier naturel $n$. Les quatre nombres appartiennent alors à $\left[0\,;\,\frac12\right]$. La croissance de $f$ sur cet intervalle permet d’écrire $f(0)\le f(v_n)\le f(v_{n+1})\le f(\frac12)$.

Les deux termes du milieu sont $v_{n+1}$ et $v_{n+2}$, par définition de la suite. Les bornes obtenues sont $f(0)=0$ et $f(\frac12)=0{,}4$. Comme $0{,}4\le\frac12$, on retrouve $0\le v_{n+1}\le v_{n+2}\le\frac12$. C’est la propriété au rang suivant.

**L’encadrement est donc vrai pour tout entier naturel $n$.**

> [!METHODE]
> L’encadrement a deux rôles. Il permet de rester sur un intervalle où l’on connaît les variations de $f$ et il conserve l’ordre entre deux termes consécutifs. Les deux éléments sont nécessaires pour réutiliser le même raisonnement au rang suivant.

### Q3.b

> [!INDICATION]
> Relever dans l’encadrement la comparaison entre les termes consécutifs et la borne commune à tous les termes.

#### Solution

Pour tout entier naturel $n$, on a $v_n\le v_{n+1}$, donc la suite est croissante. De plus, tous ses termes sont au plus égaux à $\frac12$. **La suite $(v_n)$ est convergente** d’après le théorème de convergence des suites croissantes majorées.

### Q3.c

> [!INDICATION]
> Reprendre les deux points fixes calculés. Comparer la limite au premier terme pour déterminer lequel convient.

#### Solution

L’énoncé donne $f(\ell)=\ell$, donc $\ell$ vaut $0$ ou $\frac38$.

Comme la suite est croissante, chaque terme est au moins égal à $v_0$. En passant à la limite dans cette inégalité, on obtient $\ell\ge 0{,}1$, ce qui exclut $0$.

$$
\boxed{\ell=\frac38}
$$

Chaque terme d’une suite croissante qui converge est au plus égal à sa limite. Ici $\frac38$ million représente $375\,000$ insectes. **L’équilibre est préservé**, car cette borne est inférieure au plafond de $400\,000$ insectes.

> [!PIEGE]
> L’équation de point fixe fournit des limites possibles. Pour choisir la bonne, on utilise ici la croissance de la suite à partir d’une valeur initiale strictement positive.

### Q4.a

> [!INDICATION]
> Identifier la valeur de la variable `v` lorsque `n` est le nombre d’itérations accomplies. Comparer ensuite cette valeur à la condition de la boucle.

#### Solution

On reprend la fonction donnée dans le sujet.

```python
def seuil(a):
    v = 0.1
    n = 0
    while v < a:
        v = 1.6 * v - 1.6 * v * v
        n = n + 1
    return n
```

Au départ, `v` contient $v_0$ et `n` vaut $0$. À chaque itération, la mise à jour de `v` applique la récurrence, puis `n` augmente de $1$. Après $n$ itérations, `v` représente donc $v_n$.

La suite est croissante de limite $0{,}375$. Tous ses termes restent inférieurs à $0{,}4$. Avec `a = 0.4`, la condition `v < a` reste vraie, donc le programme reste dans la boucle. **L’appel `seuil(0.4)` ne termine pas.**

### Q4.b

> [!INDICATION]
> Suivre la valeur de `v` après chaque itération et relever le rang du premier terme qui fait sortir de la boucle.

#### Solution

La condition de sortie est $v_n\ge 0{,}35$. En appliquant la récurrence aux valeurs successives, on obtient le tableau suivant. Les valeurs affichées sont arrondies au millionième.

| $n$ | $v_n$ (en millions) |
| ---: | ---: |
| $0$ | $0{,}100000$ |
| $1$ | $0{,}144000$ |
| $2$ | $0{,}197222$ |
| $3$ | $0{,}253321$ |
| $4$ | $0{,}302639$ |
| $5$ | $0{,}337678$ |
| $6$ | $0{,}357843$ |

Le test est encore vrai au rang $5$ et devient faux au rang $6$. **L’appel `seuil(0.35)` renvoie `6`. Au bout de six mois, la population atteint pour la première fois au moins $350\,000$ insectes.**

## Exercice 3 (5 points)

**Rappel de cours.** Dans un repère orthonormé, une équation cartésienne de plan $ax+by+cz+d=0$ a pour vecteur normal celui de coordonnées $(a\,;\,b\,;\,c)$. Si une droite est orthogonale au plan, ce vecteur peut servir de vecteur directeur. Un projeté orthogonal sur une droite ou un plan est le point de cet ensemble le plus proche du point projeté.

### Q1.a

> [!INDICATION]
> Identifier les trois coefficients des variables dans l’équation du plan.

#### Solution

Les coefficients de $x$, $y$ et $z$ dans $2x+y-z+2=0$ sont les trois coordonnées d’un vecteur normal à $\mathcal P_1$. On peut prendre

$$
\boxed{\vec n_1=\begin{pmatrix}2\\1\\-1\end{pmatrix}}
$$

### Q1.b

> [!INDICATION]
> Utiliser le critère d’orthogonalité rappelé dans le sujet et calculer le produit scalaire adapté.

#### Solution

Dans le repère orthonormé, on multiplie les coordonnées de même rang des deux vecteurs normaux, puis on additionne.

$$
\vec n_1\cdot\vec n_2=2\times 1+1\times(-1)+(-1)\times 1
$$

Le calcul donne $0$. Les vecteurs normaux sont donc orthogonaux. **Les plans $\mathcal P_1$ et $\mathcal P_2$ sont perpendiculaires.**

### Q2.a

> [!INDICATION]
> Écrire une équation cartésienne à partir du vecteur normal donné. Le passage par $B$ fixe la constante.

#### Solution

Le vecteur $\vec n_2$ a pour coordonnées $(1\,;\,-1\,;\,1)$. Une équation du plan s’écrit $x-y+z+d=0$.

En substituant les coordonnées du point $B(1\,;\,1\,;\,2)$, on obtient $1-1+2+d=0$, donc $d=-2$.

$$
\boxed{\mathcal P_2:\ x-y+z-2=0}
$$

### Q2.b

> [!INDICATION]
> Traiter simultanément les deux équations de plan. Les coefficients de $y$ et de $z$ suggèrent une opération qui élimine deux inconnues.

> [!INDICATION]
> Choisir la coordonnée libre comme paramètre, puis vérifier que tout point ainsi obtenu vérifie bien les deux équations.

#### Solution

Un point commun aux deux plans vérifie le système

$$
\begin{cases}
2x+y-z+2=0\\
x-y+z-2=0
\end{cases}
$$

En additionnant les équations, on obtient $3x=0$. Avec $x=0$, la première équation devient $y=z-2$. Posons $z=t$, avec $t\in\mathbb R$. Le point a alors pour coordonnées $(0\,;\,-2+t\,;\,t)$.

Réciproquement, en remplaçant $x$, $y$ et $z$ par ces coordonnées, les deux membres de gauche valent $0$. On a donc caractérisé tous les points communs. **L’intersection des plans est exactement $\Delta$.**

### Q3.a

> [!INDICATION]
> Soustraire les coordonnées de $A$ à celles de $M_t$. Appliquer ensuite la formule de la distance en repère orthonormé.

#### Solution

Les coordonnées de $M_t$ sont $(0\,;\,-2+t\,;\,t)$. On leur soustrait les coordonnées $(1\,;\,1\,;\,1)$ du point $A$.

$$
\overrightarrow{AM_t}=\begin{pmatrix}-1\\t-3\\t-1\end{pmatrix}
$$

Le carré de sa norme est la somme des carrés de ses coordonnées.

$$
AM_t^2=1+(t-3)^2+(t-1)^2
$$

En développant, on trouve $2t^2-8t+11$. Une distance est positive ou nulle, donc

$$
\boxed{AM_t=\sqrt{2t^2-8t+11}}
$$

### Q3.b

> [!INDICATION]
> Quel point de $\Delta$ minimise la distance à $A$ ? Mettre le trinôme sous forme canonique pour repérer ce minimum.

#### Solution

Pour un point $M_t$ de $\Delta$ distinct de $H$, le triangle $AHM_t$ est rectangle en $H$. Le théorème de Pythagore donne

$$
AM_t^2=AH^2+HM_t^2
$$

La formule reste vraie pour $M_t=H$, et montre que $AH^2$ est la valeur minimale de $AM_t^2$. Pour la calculer, on utilise la forme canonique.

$$
2t^2-8t+11=2(t-2)^2+3
$$

Le terme carré est positif ou nul et s’annule pour $t=2$. Ainsi le minimum vaut $3$, atteint en $H=M_2$.

$$
\boxed{AH=\sqrt3}
$$

### Q4.a

> [!INDICATION]
> Choisir comme vecteur directeur un vecteur normal à $\mathcal P_1$, puis partir du point $A$.

#### Solution

Le vecteur directeur de $\mathcal D_1$ peut être $\vec n_1$ puisque cette droite est orthogonale à $\mathcal P_1$. Les points $M$ de la droite vérifient $\overrightarrow{AM}=s\vec n_1$ pour un réel $s$.

On ajoute les trois composantes de $s\vec n_1$ aux coordonnées de $A$. La droite admet la représentation suivante, pour $s\in\mathbb R$.

$$
\begin{cases}
x=1+2s\\
y=1+s\\
z=1-s
\end{cases}
$$

### Q4.b

> [!INDICATION]
> Le projeté appartient à la droite et au plan. Injecter la représentation paramétrique dans l’équation du plan.

#### Solution

On cherche le point de $\mathcal D_1$ qui vérifie l’équation de $\mathcal P_1$. La substitution conduit à

$$
2(1+2s)+(1+s)-(1-s)+2=0
$$

On regroupe les termes en $s$ et les constantes. L’équation obtenue est $6s+4=0$, d’où $s=-\frac23$. En reportant ce paramètre dans les trois coordonnées, on trouve

$$
\boxed{H_1\left(-\frac13\,;\,\frac13\,;\,\frac53\right)}
$$

> [!METHODE]
> Pour projeter un point sur un plan, paramétrer d’abord la droite qui passe par le point et a pour direction la normale au plan. L’équation du plan sert à trouver le paramètre du projeté.

### Q5

> [!INDICATION]
> Pour établir le parallélogramme, comparer les vecteurs de deux côtés opposés en les orientant dans le même sens.

> [!INDICATION]
> Pour l’angle en $A$, utiliser la définition des projetés $H_1$ et $H_2$ et l’orthogonalité montrée en 1.b.

#### Solution

On utilise $H(0\,;\,0\,;\,2)$ et $H_2\left(\frac43\,;\,\frac23\,;\,\frac43\right)$, ainsi que les coordonnées de $A$ et de $H_1$. En calculant les différences de coordonnées dans le sens indiqué, on trouve

$$
\overrightarrow{AH_1}=\begin{pmatrix}-4/3\\-2/3\\2/3\end{pmatrix}
$$

$$
\overrightarrow{H_2H}=\begin{pmatrix}-4/3\\-2/3\\2/3\end{pmatrix}
$$

Les deux côtés issus de $A$ joignent ce point à ses projetés sur les deux plans. Ils ont pour directions respectives celles de $\vec n_1$ et $\vec n_2$. Leurs directions sont orthogonales, et les côtés sont de longueur non nulle puisque $A$ est extérieur aux deux plans.

L’égalité des vecteurs de côtés opposés établit que $AH_1HH_2$ est un parallélogramme. L’angle droit en $A$ permet de conclure. **Le quadrilatère $AH_1HH_2$ est un rectangle.**

## Exercice 4 (5 points)

**Rappel de cours.** Si $u$ est dérivable et strictement positive, la dérivée de $\ln u$ est $u'/u$. Le signe de $f'$ donne les variations et celui de $f''$ permet d’étudier la convexité. Si une fonction dérivable est convexe sur un intervalle, sa courbe se situe au-dessus de chacune de ses tangentes.

### Q1.a

> [!INDICATION]
> Suivre dans l’ordre les transformations de $x$ par le signe moins, l’exponentielle, l’addition de $1$ et le logarithme.

#### Solution

On étudie $f(x)=\ln(1+\mathrm e^{-x})$. Lorsque $x$ tend vers $-\infty$, son opposé tend vers $+\infty$. L’exponentielle de cet opposé tend donc vers $+\infty$.

L’ajout de $1$ conserve cette limite. Comme le logarithme tend vers $+\infty$ en $+\infty$, on obtient

$$
\boxed{\lim_{x\to-\infty}f(x)=+\infty}
$$

### Q1.b

> [!INDICATION]
> Déterminer vers quel nombre tend l’argument du logarithme. Quelle droite correspond à une limite finie en $+\infty$ ?

#### Solution

Lorsque $x$ tend vers $+\infty$, son opposé tend vers $-\infty$. Il s’ensuit que $\mathrm e^{-x}$ tend vers $0$.

L’argument $1+\mathrm e^{-x}$ tend donc vers $1$. Le logarithme est continu en $1$ et $\ln 1=0$.

$$
\boxed{\lim_{x\to+\infty}f(x)=0}
$$

**La droite d’équation $y=0$ est asymptote horizontale à la courbe $C$ en $+\infty$.**

### Q1.c

> [!INDICATION]
> Dériver en reconnaissant $\ln u$. Pour obtenir la forme demandée, chercher un facteur qui simplifie l’exponentielle au numérateur.

#### Solution

L’argument du logarithme est $u(x)=1+\mathrm e^{-x}$. Sa dérivée est $u'(x)=-\mathrm e^{-x}$, car la dérivée de $-x$ vaut $-1$. En appliquant la formule de dérivation de $\ln u$, on obtient

$$
f'(x)=\frac{-\mathrm e^{-x}}{1+\mathrm e^{-x}}
$$

En multipliant les deux parties de la fraction par $\mathrm e^x$, on utilise $\mathrm e^{-x}\mathrm e^x=1$. Il vient, pour tout réel $x$,

$$
\boxed{f'(x)=-\frac{1}{1+\mathrm e^x}}
$$

### Q1.d

> [!INDICATION]
> Déterminer le signe du dénominateur de $f'$. Reporter dans le tableau les deux limites obtenues en 1.a et 1.b.

#### Solution

L’exponentielle est strictement positive, donc $1+\mathrm e^x>0$ sur $\mathbb R$. La dérivée est strictement négative sur tout le domaine. **La fonction $f$ est strictement décroissante sur $\mathbb R$.**

| $x$ | $-\infty$ | | $+\infty$ |
| --- | ---: | :---: | :--- |
| Signe de $f'(x)$ | | $-$ | |
| $f(x)$ | $+\infty$ | $\searrow$ | $0$ |

### Q2.a

> [!INDICATION]
> Pour écrire la tangente au point d’abscisse $0$, calculer l’ordonnée du point et la pente.

#### Solution

La tangente à $C$ au point d’abscisse $0$ a pour pente $f'(0)$ et passe par $(0\,;\,f(0))$. On a $f(0)=\ln 2$ et, d’après la question 1.c, $f'(0)=-\frac12$.

$$
\boxed{T_0:\ y=-\frac12 x+\ln 2}
$$

### Q2.b

> [!INDICATION]
> Dériver la forme simplifiée de $f'$, puis justifier le signe du résultat sur tout $\mathbb R$.

#### Solution

On écrit $f'$ sous la forme $-1/u$ avec $u(x)=1+\mathrm e^x$. Sa dérivée est $u'/u^2$ et le dénominateur reste non nul. Ainsi, pour tout réel $x$,

$$
f''(x)=\frac{\mathrm e^x}{(1+\mathrm e^x)^2}
$$

Le numérateur et le dénominateur sont strictement positifs. **La fonction $f$ est donc convexe sur $\mathbb R$.**

### Q2.c

> [!INDICATION]
> Reconnaître dans le membre de droite l’ordonnée d’un point d’une droite déjà étudiée. Utiliser la propriété géométrique de la convexité.

#### Solution

Par convexité, l’ordonnée sur $C$ est au moins celle de $T_0$ à toute abscisse. En remplaçant l’ordonnée sur la tangente par son expression, on obtient l’inégalité suivante pour tout réel $x$.

$$
\boxed{f(x)\ge-\frac12x+\ln 2}
$$

### Q3.a

> [!INDICATION]
> Regrouper la différence de logarithmes en un seul logarithme. Factoriser le numérateur de la fraction pour faire apparaître le dénominateur.

#### Solution

On a $f(-x)=\ln(1+\mathrm e^x)$. Les deux arguments sont strictement positifs, donc

$$
f(x)-f(-x)=\ln\left(\frac{1+\mathrm e^{-x}}{1+\mathrm e^x}\right)
$$

Au numérateur, on factorise par $\mathrm e^{-x}$.

$$
1+\mathrm e^{-x}=\mathrm e^{-x}(1+\mathrm e^x)
$$

Le quotient se simplifie en $\mathrm e^{-x}$, dont le logarithme vaut $-x$. Cela donne, pour tout réel $x$,

$$
\boxed{f(x)-f(-x)=-x}
$$

### Q3.b

> [!INDICATION]
> Écrire la pente de la droite passant par les deux points d’abscisses opposées. Réutiliser l’identité de la question précédente.

#### Solution

De $M_a$ à $N_a$, la variation d’abscisse est $2a$ et la variation d’ordonnée est $f(a)-f(-a)$. Puisque $a\ne 0$, la pente est bien définie.

$$
m_{(M_aN_a)}=\frac{f(a)-f(-a)}{2a}
$$

La question 3.a donne $f(a)-f(-a)=-a$. Le coefficient directeur vaut donc $-\frac12$, y compris si $a$ est négatif. C’est aussi la pente de la tangente en $0$. **Les droites $(M_aN_a)$ et $T_0$ sont parallèles.**

## Bilan

- **Probabilités.** Traduire les mots de l’énoncé avant de calculer. Un gain « sachant que » demande un conditionnement, « exactement » une seule valeur de la loi binomiale et « au plus » un cumul.
- **Suites.** Identifier la nature du modèle avant de chercher un seuil. Pour une suite géométrique, isoler l’indice avec un logarithme. Pour une suite définie par itération, établir les bornes et la monotonie avant d’utiliser l’équation de point fixe. Dans une boucle de seuil, relier le compteur au rang de la suite.
- **Géométrie dans l’espace.** Vérifier les deux inclusions pour identifier une intersection. Pour calculer une distance à une droite, chercher le minimum du carré de la distance. Pour une projection sur un plan, utiliser la direction normale.
- **Analyse.** Revoir la dérivation des fonctions composées et le lien entre convexité et tangente. Une identité sur $f(a)-f(-a)$ peut donner directement la pente d’une corde joignant deux points d’abscisses opposées.
