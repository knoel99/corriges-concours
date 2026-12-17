# Bac général Terminale — Mathématiques (spécialité) — Polynésie, jour 1 2024 · Corrigé guidé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | GPT-6.2 Sol | max · standard | non renseignée | — |
| Révision | GPT-6.3 Astra | ultra · standard | 15/12/2026 | [voir le diff](https://github.com/knoel99/corriges-concours/commit/9c55cf06d5b2291a5028cd93414c0454d70d12d9#diff-5b6bd9f158e894aa35e3e03ad48225cc3e8e202dbe63944fb5b8ff8a92f2ab12) |

## Présentation du sujet

L’épreuve dure quatre heures et comporte quatre exercices indépendants. La calculatrice en mode examen actif ou la calculatrice sans mémoire de type collège est autorisée. Sauf mention contraire, les réponses doivent être justifiées. L’énoncé invite à faire figurer les traces de recherche, y compris lorsqu’une démarche reste incomplète.

- **Exercice 1 (4 points)**. Quatre affirmations testent le produit scalaire, les représentations de droites et de plans et le plan médiateur d’un segment. Chaque affirmation offre une entrée indépendante.
- **Exercice 2 (5 points)**. Une équation différentielle modélise un refroidissement. Le modèle sert ensuite à déterminer un temps de démoulage et une température moyenne.
- **Exercice 3 (5 points)**. La loi binomiale décrit le premier lancer des trois pièces. Un arbre permet de traiter les relances, le conditionnement et la répétition de parties.
- **Exercice 4 (6 points)**. Un programme Python aide à conjecturer le comportement d’une suite. La preuve combine dérivation, récurrence et passage à la limite.

Les affirmations de géométrie et la loi des trois lancers donnent des points d’entrée courts. Prévoir davantage de temps pour rédiger la récurrence et contrôler le sens des inégalités dans les deux calculs de seuil. En cas de blocage, lire une indication, reprendre la recherche, puis consulter la solution.

## Exercice 1 (4 points)

**Rappel de cours.** Un vecteur normal à un plan est orthogonal à tous les vecteurs du plan. Dans un repère orthonormé, on calcule un produit scalaire en additionnant les produits des coordonnées correspondantes. Les coefficients de $x$, $y$ et $z$ d’une équation du plan donnent les coordonnées d’un vecteur normal.

### Q1

> [!INDICATION]
> Chercher un vecteur du plan dont les coordonnées se calculent à partir d’un seul des points $A$ ou $C$ et de l’origine.

> [!INDICATION]
> Calculer le produit scalaire de ce vecteur avec $\vec n$. Une seule direction suffit pour écarter une normalité si le produit obtenu est non nul.

#### Solution

Le plan $(OAC)$ contient les directions de $\overrightarrow{OA}$ et de $\overrightarrow{OC}$. Avec les coordonnées données, on trouve

$$
\vec n\cdot\overrightarrow{OA}=1\times 2+0\times 1+2\times(-1).
$$

Ce produit est nul. Pour l’autre direction, on obtient

$$
\vec n\cdot\overrightarrow{OC}=1\times 5+0\times 0+2\times(-3).
$$

Ce produit vaut $-1$, ce qui suffit à écarter la normalité de $\vec n$. **L’affirmation 1 est fausse.**

> [!METHODE]
> Pour établir une normalité, tester deux directions non colinéaires du plan. Pour la réfuter, exhiber une direction qui donne un produit scalaire non nul.

### Q2

> [!INDICATION]
> Vérifier si $C$ appartient aux deux droites. Si elles ont ce point en commun, comment savoir si elles sont distinctes ?

> [!INDICATION]
> Partir de la coordonnée $y$ de $C$ pour trouver le paramètre. Comparer $\overrightarrow{AC}$ et $\overrightarrow{AB}$ pour tester l’appartenance à $(AB)$.

#### Solution

Sur $\mathcal D$, on résout $t+2=0$ pour que l’ordonnée soit nulle. Le paramètre $t=-2$ donne aussi $x=5$ et $z=-3$. Le point $C$ appartient donc à la droite.

Pour tester l’alignement, on calcule les deux vecteurs d’origine $A$.

$$
\overrightarrow{AB}=\begin{pmatrix}-3\\1\\2\end{pmatrix}.
$$

$$
\overrightarrow{AC}=\begin{pmatrix}3\\-1\\-2\end{pmatrix}.
$$

Comme $\overrightarrow{AC}=-\overrightarrow{AB}$, les trois points sont alignés. Par conséquent, $C$ appartient aussi à $(AB)$.

Un vecteur directeur de $\mathcal D$ est obtenu en lisant les coefficients de $t$.

$$
\vec d=\begin{pmatrix}-1\\1\\2\end{pmatrix}.
$$

Si $\vec d$ était proportionnel à $\overrightarrow{AB}$, la deuxième coordonnée imposerait un rapport égal à $1$. La première coordonnée contredit ce rapport. Les directions sont donc distinctes. **L’affirmation 2 est vraie. Les deux droites se coupent en $C$.**

> [!PIEGE]
> Vérifier les trois coordonnées avec la même valeur du paramètre. La présence d’un point commun doit ensuite être complétée par une preuve que les droites sont distinctes.

### Q3

> [!INDICATION]
> Comparer la direction de la droite à celle de la normale au plan à l’aide d’un produit scalaire.

> [!INDICATION]
> Pour départager le parallélisme strict et l’inclusion, tester le point de la droite obtenu avec $t=0$.

#### Solution

Les coefficients de $t$ donnent $\vec d(-1\,;1\,;2)$ comme vecteur directeur de $\mathcal D$. Les coefficients de l’équation du plan donnent la normale $\vec n_{\mathcal P}(1\,;5\,;-2)$. Leur produit scalaire est nul, car

$$
-1\times 1+1\times 5+2\times(-2)=0.
$$

Le déplacement le long de $\mathcal D$ est donc parallèle au plan. Il reste à situer la droite. Le point correspondant à $t=0$ a pour coordonnées $(3\,;2\,;1)$. Dans le membre de gauche de l’équation de $\mathcal P$, on obtient

$$
3+5\times 2-2\times 1+3=14.
$$

Ce point est extérieur à $\mathcal P$. La droite est donc strictement parallèle au plan. **L’affirmation 3 est vraie.**

### Q4

> [!INDICATION]
> Traduire la définition du plan médiateur en deux données géométriques, un point du plan et un vecteur normal.

> [!INDICATION]
> Pour une équation cartésienne, utiliser une normale proportionnelle à $\overrightarrow{BC}$ et imposer le passage par le milieu de $[BC]$.

#### Solution

Le milieu $I$ de $[BC]$ s’obtient en moyennant les coordonnées des extrémités.

$$
I=\left(\frac{-1+5}{2}\,;\frac{2+0}{2}\,;\frac{1-3}{2}\right).
$$

C’est donc le point $A(2\,;1\,;-1)$. Le vecteur $\overrightarrow{BC}$ a pour coordonnées $(6\,;-2\,;-4)$. Le plan médiateur étant perpendiculaire au segment, on peut prendre pour normale le vecteur $\vec n_Q(3\,;-1\,;-2)$, moitié de $\overrightarrow{BC}$.

Pour un point $M(x\,;y\,;z)$, l’appartenance au plan s’écrit $\overrightarrow{IM}\cdot\vec n_Q=0$. Avec les coordonnées de $I$, cela donne

$$
3(x-2)-(y-1)-2(z+1)=0.
$$

Les termes constants ont pour somme $-6+1-2$, soit $-7$. L’équation est $3x-y-2z-7=0$. **L’affirmation 4 est vraie.**

## Exercice 2 (5 points)

## Partie A

Le terme constant de l’équation différentielle détermine la température d’équilibre. La condition initiale fixe ensuite l’amplitude de l’écart à cet équilibre.

### Q1

> [!INDICATION]
> Reconnaître une équation différentielle linéaire du premier ordre à coefficients constants. Chercher d’abord une solution constante.

> [!INDICATION]
> Soustraire cette solution constante à $y$ pour obtenir une équation homogène dont les solutions sont des multiples d’une exponentielle.

#### Solution

Une fonction constante de valeur $c$ a une dérivée nulle. C’est une solution de $(E)$ lorsque

$$
0{,}02c=m.
$$

On obtient $c=50m$. Pour une solution quelconque $y$, posons $v(t)=y(t)-50m$. Comme $v'$ coïncide avec $y'$, la substitution donne

$$
v'(t)=-0{,}02v(t).
$$

Le cours donne les solutions de $v'=av$ sous la forme $v(t)=k\mathrm e^{at}$, avec $k$ réel. Ici, la température s’écrit donc

$$
\boxed{y(t)=k\mathrm e^{-0{,}02t}+50m}.
$$

Réciproquement, ajouter $50m$ à une solution de l’équation homogène redonne une solution de $(E)$. Cette famille est bien celle affichée par le logiciel.

### Q2

> [!INDICATION]
> Repérer quel terme de l’expression obtenue en Q1 survit lorsque le temps devient très grand.

#### Solution

Le coefficient de $t$ dans l’exposant est négatif. Ainsi, l’argument de l’exponentielle tend vers $-\infty$ et

$$
\lim_{t\to+\infty}\mathrm e^{-0{,}02t}=0.
$$

Le terme portant le paramètre $k$ s’annule à la limite. La température tend vers $50m$, que le modèle identifie à la température de l’atelier. On a donc $50m=30$, puis

$$
\boxed{m=0{,}6}.
$$

> [!METHODE]
> Dans un modèle de la forme $f(t)=a\mathrm e^{-bt}+c$, avec $b>0$, identifier $c$ à l’aide de la limite. L’écart initial à cette limite détermine ensuite $a$.

### Q3

> [!INDICATION]
> Remplacer $t$ par $0$ dans l’expression générale et utiliser la valeur de l’exponentielle en zéro.

#### Solution

Avec la valeur de $m$ obtenue en Q2, on a $f(t)=k\mathrm e^{-0{,}02t}+30$. À l’instant $0$, l’exponentielle vaut $1$. La condition initiale donne

$$
k+30=210.
$$

Ainsi, $k=180$, soit la différence entre la température initiale et celle de l’atelier. Pour $t\ge 0$, on obtient

$$
\boxed{f(t)=180\mathrm e^{-0{,}02t}+30}.
$$

## Partie B

### Q1a

> [!INDICATION]
> Partir du seuil de température sur l’axe vertical. Rejoindre la courbe horizontalement, puis descendre jusqu’à l’axe des temps.

#### Solution

L’horizontale d’ordonnée $50$ coupe la courbe entre les graduations $100$ et $120$ de l’axe des temps, près du milieu. La projection du point d’intersection sur cet axe donne **environ 110 secondes**. La courbe se trouve sous l’horizontale après cette intersection.

### Q1b

> [!INDICATION]
> Le temps seuil correspond à l’instant où la température atteint $50$ °C. Justifier par le sens de variation ce qui se passe après cet instant.

> [!INDICATION]
> Isoler l’exponentielle dans l’équation au seuil, puis appliquer le logarithme népérien aux deux membres positifs.

#### Solution

On dérive la fonction sur les temps positifs.

$$
f'(t)=-3{,}6\mathrm e^{-0{,}02t}.
$$

La dérivée est strictement négative, donc la température diminue strictement. Pour résoudre $f(T)=50$, on soustrait la température de l’atelier puis on divise par l’amplitude.

$$
\mathrm e^{-0{,}02T}=\frac{50-30}{180}.
$$

Le second membre vaut $\frac19$. On applique le logarithme, qui vérifie $\ln(\mathrm e^x)=x$.

$$
-0{,}02T=\ln\left(\frac19\right).
$$

Or $\ln(\frac19)=-\ln 9$. En divisant par $-0{,}02$, on obtient

$$
\boxed{T=50\ln 9}.
$$

Le temps seuil vaut environ $109{,}86$ s. La condition $f(t)<50$ est vérifiée pour $t>T$. À la seconde entière, **le premier instant possible est 110 s**.

### Q2

> [!INDICATION]
> Rappeler la formule de la valeur moyenne d’une fonction continue sur un intervalle. Identifier ici la longueur de l’intervalle de temps.

> [!INDICATION]
> Pour trouver une primitive de l’exponentielle composée, repérer le facteur produit par la dérivation de l’exposant.

#### Solution

La valeur moyenne sur un intervalle s’obtient en divisant l’intégrale par la longueur de l’intervalle. Pour les $100$ premières secondes,

$$
\overline f=\frac{1}{100}\int_0^{100}f(t)\,\mathrm dt.
$$

En dérivant $\mathrm e^{-0{,}02t}$, on fait apparaître le facteur $-0{,}02$. On prend donc comme coefficient de l’exponentielle dans la primitive le quotient de $180$ par $-0{,}02$, qui vaut $-9000$. Une primitive est

$$
F(t)=-9000\mathrm e^{-0{,}02t}+30t.
$$

On évalue $F$ aux deux bornes. À $t=100$, l’exposant vaut $-2$. À $t=0$, l’exponentielle vaut $1$.

$$
\overline f=\frac{(-9000\mathrm e^{-2}+3000)-(-9000)}{100}.
$$

$$
\boxed{\overline f=30+90(1-\mathrm e^{-2})}.
$$

La température moyenne est d’environ **107,8 °C**.

> [!METHODE]
> Contrôler l’unité en fin de calcul. L’intégrale s’exprime en degrés Celsius multipliés par des secondes. La division par la durée en secondes donne une moyenne en degrés Celsius.

## Exercice 3 (5 points)

## Partie A

### Q1

> [!INDICATION]
> Identifier le succès élémentaire. Examiner le nombre d’épreuves, leur indépendance et la constance de la probabilité du succès.

#### Solution

À chaque lancer, le succès est l’obtention de Face, qui a une probabilité $\frac12$ car la pièce est équilibrée. Les trois lancers sont indépendants. La répétition de trois épreuves de Bernoulli de même paramètre forme un schéma de Bernoulli. Le nombre $X$ de succès suit donc la loi

$$
\boxed{X\sim\mathcal B\left(3,\frac12\right)}.
$$

### Q2

> [!INDICATION]
> Pour une valeur de $k$ fixée, compter les façons de choisir les lancers donnant Face, puis calculer la probabilité de chacune de ces issues.

#### Solution

Notons $p_k$ la probabilité d’obtenir exactement $k$ fois Face. Les $\binom{3}{k}$ issues correspondantes ont chacune la même probabilité, $(\frac12)^3$, car Face et Pile sont équiprobables. Il vient

$$
p_k=\binom{3}{k}\left(\frac12\right)^3.
$$

Pour $k=0$ ou $k=3$, il y a une seule issue. Pour $k=1$, on choisit lequel des trois lancers donne Face. Pour $k=2$, on choisit lequel donne Pile. La loi de $X$ est donc la suivante.

$$
\begin{array}{c|cccc}
k & 0 & 1 & 2 & 3 \\
\hline
P(X=k) & \frac18 & \frac38 & \frac38 & \frac18
\end{array}
$$

La somme des quatre probabilités vaut $1$.

## Partie B

Au premier lancer, on compte les faces obtenues. On en déduit combien de pièces il reste à relancer. Le second niveau de l’arbre contient donc des probabilités conditionnelles.

### Q1

> [!INDICATION]
> Sachant que le premier lancer a donné une seule Face, combien de pièces sont relancées et quelle condition chacune doit-elle remplir ?

#### Solution

Sur $A_1$, on garde la pièce tombée sur Face et on relance les deux autres. Pour gagner, ces deux relances doivent chacune donner Face. En raison de l’indépendance des deux résultats,

$$
P_{A_1}(G)=\frac12\times\frac12.
$$

$$
\boxed{P_{A_1}(G)=\frac14}.
$$

### Q2

> [!INDICATION]
> Les poids du premier niveau se lisent dans la loi de la partie A. Sur une branche du second niveau, le nombre de pièces à relancer est fixé par l’événement atteint.

> [!INDICATION]
> Pour chaque branche issue d’un $A_k$, raisonner sur la probabilité d’obtenir Face à toutes les relances. Utiliser ensuite la somme des poids sortants.

#### Solution

Les premiers poids correspondent au nombre de faces obtenues au premier lancer. À partir de $A_k$, les $3-k$ pièces qui étaient du côté Pile sont relancées indépendamment. Le chemin vers $G$ impose qu’elles donnent toutes Face. Ainsi,

$$
P_{A_k}(G)=\left(\frac12\right)^{3-k}.
$$

Sur $A_3$, la partie est déjà gagnée et le poids vers $G$ est $1$. Dans les autres cas, le poids de la branche vers $\overline G$ s’obtient par complément à $1$.

Voici l’arbre complété, où « non G » représente $\overline G$.

```text
Racine
|-- 1/8 --> A0
|           |-- 1/8 --> G
|           `-- 7/8 --> non G
|-- 3/8 --> A1
|           |-- 1/4 --> G
|           `-- 3/4 --> non G
|-- 3/8 --> A2
|           |-- 1/2 --> G
|           `-- 1/2 --> non G
`-- 1/8 --> A3
            `-- 1 --> G
```

### Q3

> [!INDICATION]
> Repérer tous les chemins qui se terminent en $G$. Multiplier les poids le long de chacun, puis additionner les probabilités correspondantes.

#### Solution

Les quatre événements $A_k$ sont disjoints et couvrent tous les résultats du premier lancer. Le chemin de la racine à $G$ en passant par $A_k$ a pour probabilité le produit $P(A_k)P_{A_k}(G)$. Il représente l’événement $A_k\cap G$. D’après la formule des probabilités totales,

$$
p=\sum_{k=0}^3 P(A_k)P_{A_k}(G).
$$

$$
p=\frac18\times\frac18+\frac38\times\frac14+\frac38\times\frac12+\frac18\times 1.
$$

En mettant au dénominateur $64$,

$$
p=\frac{1+6+12+8}{64}.
$$

$$
\boxed{p=\frac{27}{64}}.
$$

### Q4

> [!INDICATION]
> La victoire est l’information connue. Quelle probabilité du calcul précédent sert alors de dénominateur ?

> [!INDICATION]
> Lire sur l’arbre la probabilité du chemin qui passe par $A_1$ et se termine en $G$.

#### Solution

On cherche $P_G(A_1)$. Par définition d’une probabilité conditionnelle,

$$
P_G(A_1)=\frac{P(A_1\cap G)}{P(G)}.
$$

L’intersection correspond au chemin dont les poids sont $\frac38$ et $\frac14$. Leur produit vaut $\frac{3}{32}$. La Q3 fournit la probabilité de la condition $G$, soit $\frac{27}{64}$. On obtient

$$
P_G(A_1)=\frac{\frac{3}{32}}{\frac{27}{64}}.
$$

$$
\boxed{P_G(A_1)=\frac29}.
$$

> [!METHODE]
> Dans la notation $P_G(A_1)$, le sous-indice désigne l’événement supposé réalisé. Repérer dans la phrase ce qui est déjà acquis avant d’écrire le quotient.

### Q5

> [!INDICATION]
> Pour « au moins une victoire », partir de l’événement contraire. Trouver sa probabilité pour $n$ parties indépendantes.

> [!INDICATION]
> Passer au logarithme pour isoler $n$. Déterminer le signe du logarithme de la probabilité d’une défaite avant de diviser.

#### Solution

Soit $E_n$ l’événement « gagner au moins une des $n$ parties ». L’événement contraire est de perdre chacune des $n$ parties. La probabilité de perdre une partie vaut $1-\frac{27}{64}$, soit $\frac{37}{64}$. Comme les parties sont supposées indépendantes,

$$
P(E_n)=1-\left(\frac{37}{64}\right)^n.
$$

Demander $P(E_n)>0{,}95$ revient à demander

$$
\left(\frac{37}{64}\right)^n<0{,}05.
$$

Le logarithme est strictement croissant sur $]0\,;+\infty[$ et transforme la puissance en produit.

$$
n\ln\left(\frac{37}{64}\right)<\ln(0{,}05).
$$

Comme $\frac{37}{64}$ est inférieur à $1$, son logarithme est négatif. La division inverse donc le sens de l’inégalité.

$$
n>\frac{\ln(0{,}05)}{\ln(\frac{37}{64})}.
$$

Le quotient est d’environ $5{,}467$. Le plus petit entier qui le dépasse est $6$. On peut le contrôler à la calculatrice en évaluant $P(E_5)\approx 0{,}9354$ et $P(E_6)\approx 0{,}9627$. **Il faut jouer au minimum six parties.**

## Exercice 4 (6 points)

## Partie A

### Q1

> [!INDICATION]
> Préciser ce que contient la variable `u` avant la boucle, puis traduire en Python le passage d’un terme au suivant.

#### Solution

Le programme initialise `u` au terme de rang $0$. Chaque passage dans la boucle calcule le terme suivant à partir de la valeur courante.

```python
def suite(n):
    u = 3
    for i in range(n):
        u = 4 / (5 - u)
    return u
```

Après $j$ passages, la variable `u` contient $u_j$ aux erreurs d’arrondi près. Pour `suite(0)`, la boucle effectue zéro passage et la fonction renvoie le terme initial. Pour `suite(n)`, elle renvoie la valeur ainsi calculée de $u_n$ au terme des $n$ passages.

> [!PIEGE]
> Placer `return u` au même niveau que `for`. Une instruction `return` indentée dans la boucle arrêterait la fonction lors de la première itération.

### Q2

> [!INDICATION]
> Appliquer deux fois la relation de récurrence à partir du terme initial. Examiner ensuite le développement décimal de la fraction obtenue.

#### Solution

Le premier passage donne

$$
u_1=\frac4{5-3}.
$$

Ce terme vaut $2$. En utilisant cette nouvelle valeur au second passage,

$$
u_2=\frac4{5-2}.
$$

On obtient **$u_2=\frac43$**. La fraction a pour développement décimal $1{,}333\ldots$, avec une infinité de chiffres $3$. L’opérateur `/` calcule un flottant, dont Python affiche la valeur approchée `1.3333333333333333`.

### Q3

> [!INDICATION]
> Comparer les résultats affichés lorsque le rang augmente, puis repérer le nombre dont ils semblent se rapprocher.

#### Solution

Aux rangs 2, 5, 10 et 20, les valeurs diminuent et se rapprochent de $1$ par valeurs supérieures. On conjecture que **la suite est décroissante et converge vers $1$**.

## Partie B

La relation $u_{n+1}=f(u_n)$ permet de transporter des inégalités entre termes en utilisant la croissance de $f$. Une limite éventuelle doit ensuite satisfaire une équation de point fixe, à condition que le passage à la limite soit justifié.

### Q1

> [!INDICATION]
> Dériver le quotient en gardant le dénominateur sous forme de carré pour en lire le signe.

#### Solution

La fonction est de la forme $4/v$ avec $v(x)=5-x$. La dérivée de $1/v$ est $-v'/v^2$. Comme $v'(x)=-1$, pour tout $x<5$ on a

$$
f'(x)=\frac{4}{(5-x)^2}.
$$

Le carré au dénominateur est strictement positif sur l’intervalle étudié. Ainsi, **$f$ est strictement croissante sur $]-\infty\,;5[$**.

### Q2

> [!INDICATION]
> Au rang $0$, calculer $u_1$ et contrôler l’ordre entre les quatre nombres de l’encadrement.

> [!INDICATION]
> Au rang suivant, appliquer $f$ aux termes de la comparaison qui commence à $1$. Examiner la valeur de $f(1)$ et réutiliser la borne supérieure déjà acquise.

#### Solution

Notons $\mathcal P_n$ la propriété $1\le u_{n+1}\le u_n\le 4$.

**Initialisation.** Le terme initial vaut $3$ et $u_1=4/(5-3)$ vaut $2$. Les trois inégalités de $\mathcal P_0$ sont vérifiées.

**Hérédité.** Supposons $\mathcal P_n$ vraie. Les arguments $1$, $u_{n+1}$ et $u_n$ sont dans le domaine. Par croissance de $f$, leurs images restent dans le même ordre. On a donc les deux inégalités suivantes.

$$
f(1)\le f(u_{n+1}).
$$

$$
f(u_{n+1})\le f(u_n).
$$

On remplace $f(1)$ par $1$ et les deux autres images par les termes de rang suivant. La dernière borne, $u_{n+1}\le 4$, est fournie par l’hypothèse de récurrence. On obtient

$$
\begin{aligned}
1&\le u_{n+2}\\
u_{n+2}&\le u_{n+1}\\
u_{n+1}&\le 4
\end{aligned}
$$

C’est $\mathcal P_{n+1}$. **La propriété est donc vraie pour tout entier naturel $n$ par récurrence.**

> [!METHODE]
> Pour une suite définie par itération, appliquer la fonction de récurrence aux deux termes consécutifs propage leur ordre si la fonction est croissante. Une borne qui est aussi un point fixe, comme ici $1$, se propage de la même façon.

### Q3a

> [!INDICATION]
> Examiner le dénominateur sur le domaine annoncé, puis chasser la fraction de l’équation de départ.

#### Solution

Sur $]-\infty\,;5[$, le nombre $5-x$ est strictement positif. En multipliant l’équation $f(x)=x$ par $5-x$, on obtient

$$
4=x(5-x).
$$

On développe le produit et on regroupe les termes dans le membre de gauche.

$$
x^2-5x+4=0.
$$

Chaque transformation est réversible sur le domaine étudié, puisqu’on peut notamment diviser par $5-x$. **L’équivalence demandée est établie.**

### Q3b

> [!INDICATION]
> Pour factoriser le trinôme, chercher deux nombres de somme $5$ et de produit $4$, puis contrôler le domaine des solutions obtenues.

#### Solution

Le trinôme se factorise sous la forme

$$
x^2-5x+4=(x-1)(x-4).
$$

Chacun des facteurs donne une racine et les deux sont dans le domaine. **L’équation $f(x)=x$ a pour solutions $1$ et $4$.**

### Q4

> [!INDICATION]
> Utiliser la partie B, Q2, pour reconnaître les hypothèses du théorème de convergence des suites monotones.

> [!INDICATION]
> Passer à la limite dans la relation de récurrence. Pour choisir entre les points fixes trouvés, exploiter la décroissance à partir du terme initial.

#### Solution

L’encadrement de la Q2 montre que $(u_n)$ est décroissante et minorée par $1$. Le théorème de convergence des suites monotones assure donc l’existence d’une limite réelle $\ell$. Puisque le premier terme vaut $3$ et que la suite décroît, tout terme est inférieur ou égal à $3$. On en déduit $1\le\ell\le 3$.

La fonction $f$ est continue sur $[1\,;3]$. Ainsi, $f(u_n)$ tend vers $f(\ell)$. La suite décalée $(u_{n+1})$ tend elle aussi vers $\ell$.

La relation $u_{n+1}=f(u_n)$ donne donc

$$
\ell=f(\ell).
$$

D’après la Q3b, cette équation donne les deux possibilités $1$ et $4$. Seul $1$ appartient à $[1\,;3]$. Finalement,

$$
\boxed{\lim_{n\to+\infty}u_n=1}.
$$

> [!PIEGE]
> La relation de point fixe s’obtient une fois la convergence établie. Pour choisir un point fixe parmi plusieurs, chercher des bornes valables à tout rang.

### Q5

> [!INDICATION]
> Calculer l’image du nouveau terme initial par $f$. Examiner ce que le même calcul donnera au rang suivant.

#### Solution

Avec $u_0=4$, on part d’un point fixe de $f$.

$$
f(4)=\frac{4}{5-4}.
$$

Ce calcul donne $f(4)=4$. Un terme égal à $4$ est donc suivi de $4$. Par récurrence, **la suite est constante et converge vers $4$**. Le choix initial $u_0=3$ donnait une limite égale à $1$.

## Bilan

- En géométrie, identifier ce que représentent les coordonnées utilisées. Le vecteur directeur décrit un déplacement le long de la droite. Le vecteur normal sert à écrire l’équation du plan et à tester l’orthogonalité.
- Pour un modèle de refroidissement, distinguer le seuil de température, la limite à long terme et la moyenne sur un intervalle. Les calculs correspondants mobilisent respectivement le logarithme, la limite de l’exponentielle et une intégrale.
- Pour un arbre pondéré, lire un produit sur un chemin et une somme sur plusieurs chemins disjoints. Quand la question impose une information connue, la placer en condition. Face à « au moins une fois », examiner l’événement contraire.
- Pour une suite définie par récurrence, organiser la preuve dans cet ordre. Établir un encadrement et un sens de variation, appliquer le théorème de convergence, puis utiliser la continuité pour déterminer le point fixe compatible avec les bornes.
