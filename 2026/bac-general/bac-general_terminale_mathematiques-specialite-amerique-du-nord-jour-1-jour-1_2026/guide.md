# Bac général Terminale — Mathématiques (spécialité) — Amérique du Nord, jour 1, session 2026 · Corrigé guidé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | GPT-6.2 Sol | max · standard | non renseignée | — |
| Révision | GPT-6.3 Astra | max · standard | 12/12/2026 | [voir le diff](https://github.com/knoel99/corriges-concours/commit/1be9738ea17e5f3d6b83d7843d972f823c143c1c#diff-77f5b10065912586ae44249ebff38f877c9e9fa2d9fb80924bc4a85a907160ce) |

## Présentation du sujet

L’épreuve 26-MATJ1AN1 comporte quatre exercices indépendants sur quatre heures. La calculatrice en mode examen actif ou sans mémoire est autorisée. L’énoncé invite à faire figurer sur la copie les démarches engagées, même incomplètes.

- **Exercice 1, 6 points.** Probabilités conditionnelles et totales, répétition de tirages indépendants, loi d’un prix, puis estimation d’une probabilité à partir de l’espérance et de la variance.
- **Exercice 2, 4 points.** Étude d’une suite définie par récurrence et programmation d’un seuil, puis résolution d’une équation différentielle.
- **Exercice 3, 5 points.** Coordonnées, produit scalaire et mesure d’angle. La distance à un plan est calculée deux fois, par projection orthogonale et par un calcul de volume.
- **Exercice 4, 5 points.** Limites, variations et convexité d’une fonction logarithmique. Une tangente fournit une inégalité.

Les premières questions sur l’arbre, l’effectif en 2026 et les coordonnées permettent de démarrer rapidement. Le seuil binomial, la récurrence et le changement de base du tétraèdre demandent plus d’attention. Une répartition possible est de consacrer 60 minutes au premier exercice, 45 au deuxième et 55 à chacun des deux derniers. Cela laisse 25 minutes pour reprendre des questions et relire la copie.

## Exercice 1 (6 points)

L’arbre pondéré sert à calculer la probabilité d’activation de l’option et à établir la loi du prix payé. La loi binomiale et l’inégalité de Bienaymé-Tchebychev répondent ensuite à deux questions sur des seuils de probabilité.

## Partie A

**Rappel de cours.** Sur un chemin de l’arbre, on multiplie les poids des branches. Quand plusieurs chemins disjoints mènent au même événement, on additionne leurs probabilités. Les branches qui partent d’un même nœud ont des poids de somme $1$.

### Q1

> [!INDICATION]
> Repérer les pourcentages calculés sur tous les abonnés et ceux calculés à l’intérieur d’une formule d’abonnement. Ils interviennent à des niveaux différents de l’arbre.

> [!INDICATION]
> Pour le chemin qui passe par $F$ puis par $H$, exprimer la probabilité de la feuille comme le produit de deux poids de branche. Utiliser aussi la somme des poids issus d’un même nœud.

#### Solution

Les trois abonnements forment une partition. La probabilité de la branche « Classique » vaut donc

$$
\begin{aligned}
P(C)&=1-0{,}25-0{,}15\\
    &=0{,}60.
\end{aligned}
$$

Pour la branche de $F$ vers $H$, on obtient

$$
\begin{aligned}
P_F(H) &= \frac{P(F\cap H)}{P(F)}\\
       &= \frac{0{,}12}{0{,}15}\\
       &= 0{,}80.
\end{aligned}
$$

Voici **l’arbre complété**, où « non H » désigne $\overline{H}$.

```text
Départ
├─ 0,25 → E
│  ├─ 0,45 → H
│  └─ 0,55 → non H
├─ 0,60 → C
│  ├─ 0,30 → H
│  └─ 0,70 → non H
└─ 0,15 → F
   ├─ 0,80 → H
   └─ 0,20 → non H
```

> [!PIEGE]
> Parmi tous les abonnés, $12\,\%$ vérifient simultanément $F$ et $H$. Après le nœud $F$, la référence est l’ensemble des seuls abonnés « Famille », qui constitue $15\,\%$ de l’effectif total.

### Q2

> [!INDICATION]
> Suivre l’unique chemin qui réalise à la fois $E$ et $H$. Quelle opération effectue-t-on sur les probabilités inscrites le long d’un chemin ?

#### Solution

La probabilité du chemin qui passe par $E$ puis $H$ est

$$
\begin{aligned}
P(E\cap H) &= P(E)P_E(H)\\
            &= 0{,}25\times0{,}45\\
            &= \boxed{0{,}1125}.
\end{aligned}
$$

### Q3

> [!INDICATION]
> Repérer toutes les feuilles où l’option est activée. Classer les abonnés concernés selon leur type d’abonnement.

#### Solution

D’après la formule des probabilités totales appliquée à la partition formée par $E$, $C$ et $F$,

$$
\begin{aligned}
P(H) &= P(E)P_E(H)+P(C)P_C(H)+P(F\cap H)\\
     &= 0{,}1125+0{,}60\times0{,}30+0{,}12\\
     &= \boxed{0{,}4125}.
\end{aligned}
$$

### Q4

> [!INDICATION]
> Nommer l’événement connu avant d’écrire la probabilité conditionnelle. Le dénominateur doit représenter le groupe dans lequel on cherche.

#### Solution

La probabilité demandée, sachant que l’option est activée, est

$$
\begin{aligned}
P_H(E) &= \frac{P(E\cap H)}{P(H)}\\
       &= \frac{0{,}1125}{0{,}4125}\\
       &= \frac{3}{11}.
\end{aligned}
$$

Elle vaut **$0{,}273$ au millième**.

> [!METHODE]
> Le numérateur $P(E\cap H)$ est commun à $P_E(H)$ et $P_H(E)$. Pour choisir le bon dénominateur, réécrire « sachant que » avant l’événement donné.

## Partie B

**Rappel de cours.** La loi binomiale décrit le nombre de succès dans une répétition indépendante d’épreuves de Bernoulli de même probabilité de succès. Pour « au moins un succès », le calcul du complément évite de sommer toutes les probabilités correspondant à un nombre de succès strictement positif.

### Q1

> [!INDICATION]
> Pour lire les deux paramètres de la loi binomiale, compter les tirages et repérer ce que le mot « succès » désigne dans l’exercice.

#### Solution

Il y a huit tirages indépendants. Le succès, qui consiste à choisir un abonné ayant activé l’option, a la probabilité $0{,}4125$ à chaque tirage. Ainsi,

$$
\boxed{X\sim\mathcal{B}(8\,;\,0{,}4125)}.
$$

### Q2

> [!INDICATION]
> Traduire « aucun » en nombre de succès. On peut aussi écrire l’événement comme une succession d’échecs indépendants.

#### Solution

Aucun des huit abonnés n’a activé l’option si les huit tirages donnent un échec. Par indépendance,

$$
\begin{aligned}
P(X=0) &= (1-0{,}4125)^8\\
       &= 0{,}5875^8\\
       &\approx \boxed{0{,}014}.
\end{aligned}
$$

### Q3a

> [!INDICATION]
> Passer à l’événement contraire, pour lequel la succession des résultats de tirage est entièrement déterminée.

#### Solution

L’événement contraire de « au moins un abonné a activé l’option » est « aucun abonné n’a activé l’option ». Chaque tirage donne un échec avec la probabilité $0{,}5875$. Par indépendance, la probabilité de $n$ échecs est $0{,}5875^n$. Pour tout entier naturel non nul $n$,

$$
\boxed{q_n=1-0{,}5875^n}.
$$

> [!METHODE]
> Écrire le contraire avec ses quantificateurs. Le contraire d’« au moins un a activé l’option » est « tous l’ont laissée désactivée ». Cette lecture s’applique pour n’importe quelle taille d’échantillon.

### Q3b

> [!INDICATION]
> Exprimer la condition sur la probabilité d’une suite d’échecs, puis chercher une opération qui fait descendre l’exposant.

> [!INDICATION]
> Avant de diviser, vérifier le signe du logarithme de la base. L’entier cherché doit satisfaire l’inégalité obtenue.

#### Solution

La condition $q_n\ge 0{,}999$ équivaut à

$$
0{,}5875^n\le 0{,}001.
$$

Le logarithme est croissant, d’où

$$
n\ln(0{,}5875)\le\ln(0{,}001).
$$

Comme $\ln(0{,}5875)$ est négatif, on obtient

$$
n\ge\frac{\ln(0{,}001)}{\ln(0{,}5875)}.
$$

Le quotient vaut environ $12{,}98746$. Le plus petit entier qui convient est donc **$n=13$**.

On peut contrôler le franchissement directement en comparant les deux rangs voisins.

$$
\begin{aligned}
q_{12}&\approx 0{,}998309\\
q_{13}&\approx 0{,}999007.
\end{aligned}
$$

Ainsi, douze tirages restent en dessous du seuil de $0{,}999$ et treize suffisent.

> [!PIEGE]
> Au voisinage d’un seuil fixé, comparer les probabilités avant de les arrondir. À trois décimales, une valeur inférieure au seuil peut sembler l’atteindre.

## Partie C

**Rappel de cours.** L’espérance est la moyenne des valeurs pondérées par leurs probabilités. La variance mesure la dispersion autour de cette moyenne. Si l’on connaît seulement l’espérance et la variance, l’inégalité de Bienaymé-Tchebychev donne une borne supérieure de la probabilité d’un grand écart.

### Q1

> [!INDICATION]
> Considérer pour chaque abonnement les deux situations possibles vis-à-vis de l’option.

#### Solution

Chaque tarif de base peut être payé seul ou majoré de $2$ euros. Les six valeurs de $Y$ sont **5, 7, 10, 12, 16 et 18 euros**.

### Q2

> [!INDICATION]
> Pour chaque prix, identifier l’abonnement et l’état de l’option. Revenir à la feuille correspondante de l’arbre.

#### Solution

Chaque tarif correspond à un chemin de l’arbre. Par exemple, le tarif de $5$ euros correspond à l’abonnement « Étudiant » sans l’option.

$$
\begin{aligned}
P(Y=5) &= P(E)P_E(\overline{H})\\
       &= 0{,}25\times0{,}55\\
       &= 0{,}1375.
\end{aligned}
$$

On obtient ainsi **la loi de $Y$**.

$$
\begin{array}{c|cccccc}
y\ \text{(en euros)} & 5 & 7 & 10 & 12 & 16 & 18\\
\hline
P(Y=y) & 0{,}1375 & 0{,}1125 & 0{,}42 & 0{,}18 & 0{,}03 & 0{,}12
\end{array}
$$

> [!METHODE]
> Les six chemins décrivent des cas disjoints et couvrent tous les abonnés. La somme des six probabilités doit donc être $1$.

### Q3

> [!INDICATION]
> Pour calculer la moyenne, attribuer à chaque montant le poids de la feuille qui le produit.

#### Solution

On pondère chaque montant par sa probabilité.

$$
\begin{aligned}
\mathbb{E}(Y) &= 5\times0{,}1375+7\times0{,}1125+10\times0{,}42\\
              &+12\times0{,}18+16\times0{,}03+18\times0{,}12\\
              &= 10{,}475.
\end{aligned}
$$

**Le montant mensuel moyen par abonné est de $10{,}475$ euros.**

> [!METHODE]
> Pour vérifier la moyenne, on peut compter séparément le prix de base moyen et le supplément moyen. Ce dernier est de deux euros multipliés par la proportion d’abonnés ayant activé l’option.

### Q4

> [!INDICATION]
> Dans le calcul de la variance, différencier la moyenne des carrés et le carré de la moyenne. Si la calculatrice donne un écart-type, quelle opération reste-t-il à effectuer ?

#### Solution

Avec les valeurs et les probabilités de la loi de $Y$, la calculatrice donne $\mathbb{E}(Y^2)=123{,}43$. On en déduit

$$
\begin{aligned}
\operatorname{Var}(Y) &= \mathbb{E}(Y^2)-\bigl(\mathbb{E}(Y)\bigr)^2\\
                      &= 123{,}43-10{,}475^2\\
                      &\approx \boxed{13{,}70\ \mathrm{EUR}^2}.
\end{aligned}
$$

> [!PIEGE]
> Si la calculatrice affiche deux écarts-types pour les six montants pondérés, retenir celui de la population, généralement noté $\sigma_x$. Le carré de cette valeur donne la variance.

### Q5a

> [!INDICATION]
> Repartir de la définition de l’écart-type en fonction de la variance.

#### Solution

La variance est le carré de l’écart-type.

$$
\begin{aligned}
\operatorname{Var}(Z) &= \sigma(Z)^2\\
                      &= 2^2\\
                      &= \boxed{4\ \mathrm{EUR}^2}.
\end{aligned}
$$

### Q5b

> [!INDICATION]
> Repérer le centre de l’intervalle et exprimer l’événement à l’aide de l’écart à ce centre.

> [!INDICATION]
> Appliquer l’inégalité de Bienaymé-Tchebychev à l’événement contraire. Vérifier de quel côté se trouvent les deux bornes de l’intervalle.

#### Solution

La condition « $Z$ est strictement compris entre 6 et 12 » s’écrit $|Z-9|<3$. L’inégalité de Bienaymé-Tchebychev appliquée avec un écart de $3$ euros donne

$$
P(|Z-9|\ge 3)\le\frac{\operatorname{Var}(Z)}{3^2}.
$$

On obtient ainsi $P(|Z-9|\ge 3)\le 4/9$. En passant à l’événement contraire,

$$
P(Z\in]6\,;\,12[)\ge \frac{5}{9}.
$$

Comme $5/9>1/2$, **l’affirmation est justifiée**.

> [!METHODE]
> Identifier l’événement situé à l’extérieur de l’intervalle avant d’appliquer l’inégalité. Les montants de 6 et 12 euros font partie de cet événement extérieur.

## Exercice 2 (4 points)

Les deux modèles partent de la même population. Le premier prédit les effectifs aux 1ers janvier successifs. Le second permet de les estimer à tout instant à partir de l’équation différentielle.

## Partie A — Étude d’un modèle discret

**Rappel de cours.** Si $u_{n+1}=h(u_n)$ et que $h$ est croissante sur un intervalle contenant les termes, elle préserve leur ordre. Cette propriété permet de propager une comparaison de proche en proche. Une suite décroissante et minorée converge.

### Q1

> [!INDICATION]
> Compter les années écoulées depuis la date de référence et appliquer la relation de récurrence. Vérifier l’unité de la suite avant la conclusion.

#### Solution

Le 1er janvier 2026 correspond au rang $1$.

$$
\begin{aligned}
u_1 &= 4-\frac{4}{u_0}\\
    &= 4-\frac{4}{4}\\
    &= 3.
\end{aligned}
$$

Le modèle donne **$3\,000$ perches-soleil** à cette date.

### Q2a

> [!INDICATION]
> Dériver $h$ sur son domaine, puis utiliser le signe de la dérivée.

#### Solution

Pour tout $x$ strictement positif,

$$
h'(x)=\frac{4}{x^2}.
$$

Cette dérivée est strictement positive, donc **$h$ est strictement croissante sur $]0\,;\,+\infty[$**.

### Q2b

> [!INDICATION]
> Formuler une récurrence sur l’ensemble des inégalités. L’initialisation utilise les deux premiers termes.

> [!INDICATION]
> À l’étape d’hérédité, faire intervenir $h$ sur les bornes et les termes consécutifs. Calculer l’image de la borne inférieure.

#### Solution

Au rang $0$, les trois inégalités sont vérifiées puisque $u_1=3$ et $u_0=4$.

Supposons-les vraies à un rang $n$. En appliquant $h$, croissante, aux deux premières inégalités, il vient

$$
\begin{aligned}
h(2)&\le h(u_{n+1})\\
h(u_{n+1})&\le h(u_n).
\end{aligned}
$$

Or $h(2)=2$ et $h(u_k)=u_{k+1}$ pour tout entier $k$. La majoration $u_{n+1}\le4$ découle aussi de l’hypothèse. Les inégalités sont donc vraies au rang $n+1$.

Ainsi, pour tout entier naturel $n$,

$$
\boxed{
\begin{aligned}
2&\le u_{n+1}\\
u_{n+1}&\le u_n\\
u_n&\le4.
\end{aligned}
}
$$

> [!METHODE]
> Repérer précisément les termes à comparer au rang suivant. Les images de $u_n$ et de $u_{n+1}$ sont ces termes. Une borne fixe se propage directement si elle est égale à son image.

### Q2c

> [!INDICATION]
> Tirer des inégalités précédentes une information sur le sens de variation et une information sur une borne de la suite.

#### Solution

La suite $(u_n)$ est décroissante et minorée par $2$. D’après le théorème de convergence des suites monotones, **elle converge vers une limite $\ell$ telle que $\ell\ge 2$**.

### Q2d

> [!INDICATION]
> Écrire la relation entre deux termes consécutifs avec $h$. Quel rôle joue la continuité au point vers lequel ils tendent ?

> [!INDICATION]
> Utiliser le fait que la limite est positive pour transformer l’équation obtenue en équation polynomiale.

#### Solution

La limite appartient à $[2\,;\,4]$, intervalle sur lequel $h$ est continue. En passant à la limite dans la relation $u_{n+1}=h(u_n)$, on obtient

$$
\ell=4-\frac{4}{\ell}.
$$

En multipliant par $\ell$, puis en regroupant les termes, on obtient

$$
\begin{aligned}
\ell^2-4\ell+4&=0\\
(\ell-2)^2&=0.
\end{aligned}
$$

Ainsi, **$\ell=2$**.

> [!PIEGE]
> L’équation $\ell=h(\ell)$ identifie une limite dont l’existence a déjà été prouvée. La convergence vient ici de la décroissance et de la minoration.

### Q2e

> [!INDICATION]
> Traduire la limite en nombre d’individus. Quel nombre correspondrait à l’élimination de l’espèce ?

#### Solution

**Le modèle prévoit que la population tend vers $2\,000$ individus.** L’espèce est donc encore présente à long terme.

### Q3a

> [!INDICATION]
> Conserver dans `u` l’estimation au rang `n`. Pour écrire le test du `while`, considérer le cas d’un terme exactement égal au seuil.

#### Solution

Le script complété est le suivant.

```python
def population(s):
    u = 4
    n = 0
    while u >= s:
        u = 4 - 4 / u
        n = n + 1
    return n
```

En calcul exact, `u` vaut $u_n$ à chaque test. La boucle avance tant que $u_n\ge s$. Elle s’arrête par convergence de la suite vers $2$, strictement inférieur à $s$. Le rang renvoyé est **le premier pour lequel $u_n<s$**.

> [!METHODE]
> Pour une boucle de recherche de seuil, vérifier l’initialisation, la correspondance entre chaque rang et la valeur stockée, puis la condition d’arrêt. Avec une inégalité stricte à la sortie, un terme égal au seuil oblige à avancer.

### Q3b

> [!INDICATION]
> Tester les rangs proches du franchissement. Si une valeur affichée par la calculatrice semble égale au seuil, employer une fraction pour vérifier.

> [!INDICATION]
> Pour obtenir une expression exacte des termes, on peut chercher comment évolue l’inverse de $u_n-2$.

#### Solution

En itérant la relation de récurrence avec des fractions, on obtient

$$
\begin{aligned}
u_9&=\frac{11}{5}\\
u_{10}&=\frac{24}{11}.
\end{aligned}
$$

Le terme $u_9$ vaut exactement $2{,}2$. En Python aussi, le test `u >= s` reste vrai à ce rang et devient faux au suivant. Comme la suite est décroissante et que $u_{10}<2{,}2$, **`population(2.2)` renvoie $10$**. Le seuil est franchi pour la première fois **au 1er janvier 2035**, avec strictement moins de $2\,200$ perches-soleil.

Pour vérifier exactement ces termes, on déduit de la récurrence que

$$
u_{n+1}-2=\frac{2(u_n-2)}{u_n}.
$$

Comme $u_0>2$ et que les $u_n$ sont positifs, on a $u_n>2$ à tout rang. On peut donc prendre les inverses.

$$
\begin{aligned}
\frac{1}{u_{n+1}-2}&=\frac{u_n}{2(u_n-2)}\\
                  &=\frac{1}{u_n-2}+\frac12.
\end{aligned}
$$

La suite d’inverses est arithmétique, de premier terme $1/2$ et de raison $1/2$. Son terme général est $(n+1)/2$. D’où la formule qui permet de calculer les rangs proches du seuil.

$$
u_n=2+\frac{2}{n+1}.
$$

Les arrondis de Python peuvent modifier le résultat pour d’autres seuils. Par exemple, $u_{199}=2{,}01$ exactement, mais la boucle calcule `2.009999999999999` à ce rang. L’appel `population(2.01)` renvoie $199$ alors que $u_{200}$ est le premier terme strictement inférieur au seuil.

## Partie B — Étude d’un modèle continu

**Rappel de cours.** Pour $a$ non nul, les solutions de $y'=ay+b$ sont de la forme $y(t)=c\mathrm e^{at}-b/a$. La condition initiale fixe la constante $c$.

### Q1

> [!INDICATION]
> Chercher d’abord une solution constante, puis retrancher cette constante à une solution quelconque pour retrouver une équation homogène.

#### Solution

Poser $g=y-2$ transforme l’équation $y'+y=2$ en $g'=-g$. Les solutions de cette dernière équation sont les fonctions $t\mapsto c\mathrm e^{-t}$, avec $c$ réel. Ainsi, pour **tout $c\in\mathbb R$**, on obtient une solution, et toutes sont de la forme

$$
\boxed{y(t)=2+c\mathrm e^{-t}}.
$$

### Q2

> [!INDICATION]
> Remplacer le temps par celui du début de l’observation dans la solution générale. Utiliser la population initiale pour fixer la constante.

#### Solution

La condition initiale s’écrit $2+c=4$, donc $c=2$. Pour tout $t\ge0$,

$$
\boxed{p(t)=2\mathrm e^{-t}+2}.
$$

> [!METHODE]
> Vérifier l’expression trouvée sur les deux données du modèle. À l’instant initial, elle vaut $4$. Sa dérivée vaut $-2\mathrm e^{-t}$, ce qui laisse $2$ quand on l’additionne à la fonction.

### Q3

> [!INDICATION]
> Étudier le terme exponentiel aux temps grands, puis convertir la limite en nombre de poissons.

#### Solution

Lorsque $t$ tend vers $+\infty$, le terme exponentiel $\mathrm e^{-t}$ tend vers zéro. Par conséquent,

$$
\lim_{t\to+\infty}p(t)=2.
$$

**Le modèle continu prévoit une population limite de $2\,000$ individus.** L’espèce est donc encore présente à long terme.

## Exercice 3 (5 points)

Le repère orthonormé relie les propriétés de la pyramide aux coordonnées. Les parties A et B peuvent être traitées indépendamment. La partie C retrouve la distance obtenue en B en changeant de base dans le calcul du volume.

## Partie A (exercice 3)

**Rappel de cours.** Dans un repère orthonormé, le produit scalaire de deux vecteurs s’obtient en additionnant les produits de leurs coordonnées de même rang. Il s’exprime aussi comme le produit de leurs normes par le cosinus de l’angle qu’ils forment.

### Q1

> [!INDICATION]
> Lire les coordonnées de $I$ dans le repère choisi, puis utiliser sa définition comme milieu. Exploiter ensuite le parallélogramme $ABCD$.

#### Solution

Le point $I$ a pour coordonnées $(1\,;\,0\,;\,0)$ et est le milieu de $[CD]$. Avec $C(1\,;\,1\,;\,0)$, la formule du milieu donne **$D(1\,;\,-1\,;\,0)$**.

Comme $ABCD$ est un carré, $\overrightarrow{DA}=\overrightarrow{CB}$. Avec $B(-1\,;\,1\,;\,0)$, on en déduit **$A(-1\,;\,-1\,;\,0)$**.

### Q2

> [!INDICATION]
> Pour chaque vecteur, soustraire les coordonnées de son origine à celles de son extrémité. Calculer ensuite le produit scalaire dans le repère orthonormé.

#### Solution

On calcule les coordonnées des vecteurs à partir de $S$, $B$ et $C$.

$$
\begin{aligned}
\overrightarrow{SC}&=\begin{pmatrix}1\\1\\-2\end{pmatrix}\\
\overrightarrow{SB}&=\begin{pmatrix}-1\\1\\-2\end{pmatrix}.
\end{aligned}
$$

Le repère étant orthonormé,

$$
\begin{aligned}
\overrightarrow{SC}\cdot\overrightarrow{SB}
    &=1\times(-1)+1\times1+(-2)\times(-2)\\
    &=\boxed{4}.
\end{aligned}
$$

### Q3

> [!INDICATION]
> Utiliser la formule du produit scalaire qui fait intervenir l’angle. Il faut d’abord calculer les deux longueurs au dénominateur.

#### Solution

Les deux vecteurs $\overrightarrow{SB}$ et $\overrightarrow{SC}$ ont pour norme $\sqrt{6}$. La formule du produit scalaire donne

$$
\begin{aligned}
\cos(\widehat{BSC})&=\frac{\overrightarrow{SC}\cdot\overrightarrow{SB}}{SC\times SB}\\
                   &=\frac{4}{\sqrt{6}\times\sqrt{6}}\\
                   &=\frac{2}{3}.
\end{aligned}
$$

Au dixième de degré, **$\widehat{BSC}\approx 48{,}2^\circ$**.

> [!PIEGE]
> La précision est demandée en degrés. Régler la calculatrice en conséquence et conserver le cosinus exact jusqu’au calcul de l’angle.

## Partie B (exercice 3)

**Rappel de cours.** Un vecteur normal au plan est orthogonal à toutes ses directions. Pour le vérifier, deux vecteurs non colinéaires du plan suffisent. La distance d’un point au plan se mesure le long de la perpendiculaire à ce plan.

### Q1a

> [!INDICATION]
> Choisir deux vecteurs non colinéaires du plan et tester l’orthogonalité à chacun d’eux par un produit scalaire.

#### Solution

On considère les vecteurs $\overrightarrow{BC}$ et $\overrightarrow{BS}$ du plan $(SBC)$. Ils ont pour coordonnées respectives $(2\,;\,0\,;\,0)$ et $(1\,;\,-1\,;\,2)$. Ils sont non colinéaires.

Avec le vecteur $\vec n$ de coordonnées $(0\,;\,2\,;\,1)$, on calcule

$$
\begin{aligned}
\vec n\cdot\overrightarrow{BC}&=0\\
\vec n\cdot\overrightarrow{BS}&=2\times(-1)+1\times2\\
                              &=0.
\end{aligned}
$$

Le vecteur $\vec n$ est non nul et orthogonal à deux vecteurs non colinéaires du plan. Il est donc **normal au plan $(SBC)$**.

### Q1b

> [!INDICATION]
> Lire les coefficients de l’équation dans le vecteur normal. Faire passer le plan par l’un des trois points de la face pour déterminer le terme constant.

#### Solution

Une équation du plan est de la forme $2y+z+d=0$. Comme le point $S(0\,;\,0\,;\,2)$ appartient au plan, $2+d=0$. D’où

$$
\boxed{2y+z-2=0}.
$$

> [!METHODE]
> Pour contrôler l’équation trouvée, y substituer les coordonnées des deux autres points de la face. Le membre de gauche doit valoir zéro pour chacun des deux points.

### Q2a

> [!INDICATION]
> Le segment qui joint un point à son projeté orthogonal indique la direction de la perpendiculaire au plan. Utiliser aussi le point de départ de cette droite.

#### Solution

Le projeté $H$ appartient à la perpendiculaire au plan $(SBC)$ menée par $O$. La droite $(OH)$ passe donc par l’origine et est dirigée par $\vec n$. Une représentation paramétrique, pour $t\in\mathbb R$, est

$$
\boxed{
\begin{cases}
x=0\\
y=2t\\
z=t.
\end{cases}
}
$$

### Q2b

> [!INDICATION]
> Le pied de la perpendiculaire vérifie à la fois les conditions de la droite et celle du plan. Éliminer les coordonnées pour obtenir une équation sur le paramètre.

#### Solution

Pour déterminer $H$, on remplace les coordonnées du point courant de $(OH)$ dans l’équation de $(SBC)$.

$$
2(2t)+t-2=0.
$$

On obtient $t=2/5$, d’où **$H(0\,;\,4/5\,;\,2/5)$**.

> [!METHODE]
> Après avoir trouvé le paramètre, le remplacer dans les trois lignes de la représentation paramétrique. Vérifier ensuite que le point calculé appartient au plan.

### Q2c

> [!INDICATION]
> Identifier la longueur qui réalise la distance au plan et calculer la norme du vecteur allant de $O$ à son projeté.

#### Solution

Par définition de la distance d’un point à un plan, la distance de $O$ à $(SBC)$ vaut $OH$.

$$
\begin{aligned}
OH&=\sqrt{\left(\frac45\right)^2+\left(\frac25\right)^2}\\
  &=\boxed{\frac{2\sqrt{5}}{5}\ \mathrm{cm}}.
\end{aligned}
$$

## Partie C (exercice 3)

**Rappel de cours.** Le volume d’une pyramide est le tiers du produit de l’aire de la base par la hauteur associée. Pour un tétraèdre, toute face peut servir de base. Il faut alors prendre comme sommet le point qui reste.

### Q1a

> [!INDICATION]
> Prendre le carré pour base et identifier la perpendiculaire issue du sommet à partir des axes du repère.

#### Solution

Le carré $ABCD$ a pour côté $2$ cm. Le segment $[OS]$ est perpendiculaire au plan de la base, qui est le plan $(OIJ)$ du repère. La hauteur de la pyramide est donc $OS$.

$$
\begin{aligned}
V_{SABCD}&=\frac13\mathcal{A}(ABCD)\times OS\\
         &=\frac13\times 2^2\times2\\
         &=\boxed{\frac83\ \mathrm{cm}^3}.
\end{aligned}
$$

### Q1b

> [!INDICATION]
> Décomposer la base carrée en triangles autour de $O$. Comparer les aires des bases et les hauteurs des petites pyramides.

#### Solution

Les quatre triangles formés par le centre $O$ et les côtés du carré ont la même aire. Les pyramides qui ont ces triangles pour bases et $S$ pour sommet ont toutes la hauteur $OS$. D’où

$$
\begin{aligned}
V_{OCBS}&=\frac14 V_{SABCD}\\
        &=\frac14\times\frac83\\
        &=\boxed{\frac23\ \mathrm{cm}^3}.
\end{aligned}
$$

### Q2

> [!INDICATION]
> Prendre $[BC]$ comme base du triangle. Justifier que la hauteur correspondante passe par le milieu $J$.

> [!INDICATION]
> Repérer ensuite un triangle rectangle qui permet de calculer $SJ$ avec deux longueurs connues.

#### Solution

Le point $J(0\,;\,1\,;\,0)$ appartient à $[BC]$. Le vecteur $\overrightarrow{JS}$ a une composante nulle selon $\overrightarrow{OI}$, direction de $(BC)$.

Ainsi, $[SJ]$ est la hauteur issue de $S$ dans $SBC$. Le théorème de Pythagore dans $SOJ$, rectangle en $O$, donne

$$
\begin{aligned}
SJ&=\sqrt{OS^2+OJ^2}\\
  &=\sqrt{5}.
\end{aligned}
$$

L’aire cherchée est donc

$$
\begin{aligned}
\mathcal{A}(SBC)&=\frac12 BC\times SJ\\
              &=\frac12\times 2\times\sqrt5\\
              &=\boxed{\sqrt{5}\ \mathrm{cm}^2}.
\end{aligned}
$$

Le calcul de l’aire fait intervenir deux triangles. Dans $SOJ$, $SJ$ est l’hypoténuse qui se calcule à partir des longueurs du repère. Dans $SBC$, ce même segment donne la hauteur relative au côté $[BC]$.

### Q3

> [!INDICATION]
> Considérer le même solide avec la face $SBC$ comme base. Quelle grandeur géométrique représente alors sa hauteur ?

#### Solution

On prend $SBC$ comme base de la pyramide $OCBS$. Sa hauteur est la distance $d$ de $O$ au plan $(SBC)$. La formule du volume donne

$$
V_{OCBS}=\frac13\mathcal{A}(SBC)\times d.
$$

On en déduit

$$
\begin{aligned}
d&=\frac{3V_{OCBS}}{\mathcal{A}(SBC)}\\
 &=\frac{2}{\sqrt{5}}\\
 &=\boxed{\frac{2\sqrt{5}}{5}\ \mathrm{cm}}.
\end{aligned}
$$

> [!METHODE]
> Le volume varie avec les dimensions à la puissance trois et l’aire à la puissance deux. Le rapport du volume par l’aire a donc bien l’unité d’une longueur.

## Exercice 4 (5 points)

La formule de $f$ combine un logarithme et un terme affine. La dérivée première donne les variations, puis la dérivée seconde détermine la convexité. La dernière question exploite l’inégalité entre une fonction concave et sa tangente.

### Q1

> [!INDICATION]
> En parcourant la partie visible de la courbe de gauche à droite, observer si les pentes des tangentes augmentent ou diminuent. Le changement de courbure se lit indépendamment des changements de sens de variation.

#### Solution

Sur la courbe du sujet, les pentes semblent augmenter jusqu’à l’abscisse $1$, puis diminuer. On conjecture que **$f$ est convexe sur $[-1\,;\,1]$ et concave sur $[1\,;\,+\infty[$**. Le tracé sort du cadre à gauche au voisinage de $-1$, ce qui limite la lecture de ce côté.

L’ajout de $3x$ augmente toutes les pentes de $3$ sans changer leur sens de variation. La fonction $x\mapsto f(x)+3x$ étant paire, on conjecture par symétrie que **$f$ est aussi concave sur $]-\infty\,;\,-1]$**.

### Q2

> [!INDICATION]
> Chercher le signe du terme logarithmique sur tout le domaine. Il suffit alors de comparer la fonction à l’autre terme.

#### Solution

Pour tout réel $x$, on a $x^2+1\ge1$ donc $\ln(x^2+1)\ge0$. Ainsi,

$$
f(x)\ge-3x.
$$

Lorsque $x\to-\infty$, le minorant $-3x$ tend vers $+\infty$. Le théorème de comparaison donne

$$
\boxed{\lim_{x\to-\infty}f(x)=+\infty}.
$$

> [!METHODE]
> Pour établir une limite égale à $+\infty$, une fonction qui tend vers $+\infty$ et minore la fonction étudiée suffit. Une majoration joue le rôle symétrique pour une limite égale à $-\infty$.

### Q3a

> [!INDICATION]
> Dans l’argument du logarithme, faire apparaître un produit dont le premier facteur est $x^2$. Utiliser ensuite les règles sur le logarithme.

#### Solution

Pour $x>0$, on factorise $x^2+1$ par $x^2$ et on applique la propriété du logarithme d’un produit.

$$
\begin{aligned}
\ln(x^2+1)&=\ln(x^2)+\ln\left(1+\frac1{x^2}\right)\\
          &=2\ln x+\ln\left(1+\frac1{x^2}\right).
\end{aligned}
$$

En multipliant par $5$ et en regroupant $10\ln x$ avec $-3x$, on trouve

$$
\boxed{f(x)=x\left(10\frac{\ln x}{x}-3\right)+5\ln\left(1+\frac1{x^2}\right)}.
$$

### Q3b

> [!INDICATION]
> Distinguer le produit et le terme logarithmique restant. Dans le produit, appliquer une limite de croissance comparée au quotient.

#### Solution

Lorsque $x\to+\infty$, le quotient $\frac{\ln x}{x}$ tend vers $0$ par croissance comparée. La parenthèse qui multiplie $x$ tend donc vers $-3$, et leur produit tend vers $-\infty$.

Le terme $5\ln(1+1/x^2)$ tend vers $0$ par continuité du logarithme en $1$. Par somme,

$$
\boxed{\lim_{x\to+\infty}f(x)=-\infty}.
$$

> [!PIEGE]
> Dans l’expression initiale, les deux termes sont de signes opposés pour $x$ grand. La factorisation permet de mesurer la contribution du logarithme à l’échelle de $x$.

### Q4a

> [!INDICATION]
> Dériver le logarithme comme une composée, puis ramener les deux termes de la dérivée au même dénominateur.

#### Solution

Comme $x^2+1>0$ pour tout réel $x$, la dérivation de la composée avec le logarithme donne

$$
\begin{aligned}
f'(x)&=5\frac{2x}{x^2+1}-3\\
     &=\boxed{\frac{-3x^2+10x-3}{x^2+1}}.
\end{aligned}
$$

### Q4b

> [!INDICATION]
> Le signe se lit sur le numérateur de la dérivée. Chercher les racines de ce trinôme et ordonner les intervalles du tableau.

#### Solution

Le dénominateur de $f'$ est strictement positif. Son numérateur se factorise selon

$$
-3x^2+10x-3=-(3x-1)(x-3).
$$

Le signe du produit et les limites déjà calculées donnent le tableau suivant.

$$
\begin{array}{c|ccccccc}
x & -\infty & & \frac13 & & 3 & & +\infty\\
\hline
f'(x) & & - & 0 & + & 0 & - & \\
\hline
f(x) & +\infty & \searrow & 5\ln(10/9)-1 & \nearrow & 5\ln(10)-9 & \searrow & -\infty
\end{array}
$$

Ainsi, **la fonction décroît sur $]-\infty\,;\,\frac13]$, croît sur $[\frac13\,;\,3]$ et décroît sur $[3\,;\,+\infty[$**.

### Q5a

> [!INDICATION]
> Étudier le signe de la dérivée seconde. Comparer les intervalles obtenus avec les portions visibles du tracé.

#### Solution

Le dénominateur de $f''$ est strictement positif et son numérateur vaut $10(1-x^2)$. La dérivée seconde est positive entre $-1$ et $1$, négative à l’extérieur et nulle aux deux bornes.

**La fonction est convexe sur $[-1\,;\,1]$ et concave sur $]-\infty\,;\,-1]$ ainsi que sur $[1\,;\,+\infty[$.** Ce résultat confirme la conjecture de Q1 et complète la lecture à gauche du cadre.

> [!METHODE]
> Pour repérer un changement de convexité, vérifier le changement de signe de la dérivée seconde. Ici, les deux changements donnent des points d’inflexion d’abscisses $-1$ et $1$.

### Q5b

> [!INDICATION]
> Pour une tangente, il faut une pente et un point de passage. Traduire ces deux informations en valeurs de $f$ et de sa dérivée.

#### Solution

L’équation de la tangente en $A$ est $y=f'(1)(x-1)+f(1)$. Or $f'(1)=2$ et $f(1)=5\ln(2)-3$. Donc

$$
\begin{aligned}
y&=2(x-1)+5\ln(2)-3\\
 &=\boxed{2x+5\ln(2)-5}.
\end{aligned}
$$

### Q5c

> [!INDICATION]
> Utiliser la position de la courbe par rapport à sa tangente sur un intervalle de concavité.

> [!INDICATION]
> Écrire cette comparaison pour l’abscisse demandée, puis isoler le terme logarithmique.

#### Solution

Sur $[1\,;\,+\infty[$, la courbe de $f$, concave, est située sous sa tangente en $A$. Pour tout $x\ge1$,

$$
5\ln(x^2+1)-3x\le 2x+5\ln(2)-5.
$$

En ajoutant $3x$ aux deux membres puis en divisant par $5$, on obtient

$$
\boxed{\ln(x^2+1)\le x+\ln(2)-1}.
$$

On peut justifier le sens de l’inégalité au bord de l’intervalle à l’aide de la dérivée. Pour $x\ge1$, la décroissance de $f'$ donne $f'(x)\le f'(1)$. La différence entre $f$ et l’expression de sa tangente est donc décroissante sur cet intervalle et vaut zéro en $1$.

## Bilan

- En probabilités, traduire d’abord l’événement. « Sachant que » fixe le dénominateur, « au moins un » invite à passer au complément, et « strictement entre » place les deux bornes dans l’événement contraire. Les situations se distinguent avant même le calcul.
- Pour une suite récurrente, établir la monotonie et une borne avant de chercher la limite. Dans un programme de seuil, faire correspondre le sens du test à la précision de l’énoncé, notamment au cas d’égalité.
- En géométrie, chercher deux directions non colinéaires pour justifier une normale. Pour une distance par un calcul de volume, choisir comme base la face dont le plan intervient dans la question.
- En analyse, utiliser les croissances comparées pour les limites, le signe de la première dérivée pour les variations et celui de la seconde pour la convexité. La position par rapport à une tangente transforme une propriété de la courbe en une inégalité.
