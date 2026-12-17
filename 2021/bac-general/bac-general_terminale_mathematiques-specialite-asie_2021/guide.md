# Bac général Terminale — Mathématiques (spécialité) — Asie 2021 · Corrigé guidé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | GPT-6.2 Sol | max · standard | non renseignée | — |
| Révision | GPT-6.3 Astra | ultra · standard | 15/12/2026 | [voir le diff](https://github.com/knoel99/corriges-concours/commit/ec4cf592a702a300bf3b31e04b76dcf97867015f#diff-2383387b985acc47d7fa6142f28de1944d1e2ddcb9d09a8127deedf6eba1a3e5) |

## Présentation du sujet

Le sujet compte six pages. L'épreuve dure quatre heures et demande de traiter les exercices 1, 2 et 3, puis de choisir **un seul** exercice parmi A et B. Chaque exercice vaut cinq points. L'énoncé autorise la calculatrice en mode examen actif ainsi que la calculatrice sans mémoire de type collège.

- **Exercice 1.** Une suite modélise l'évolution d'une audience. La récurrence donne une borne, puis un changement de suite permet d'obtenir une formule explicite et d'étudier un seuil.
- **Exercice 2.** La première partie détermine l'équation d'un plan à l'aide d'un vecteur normal. La seconde construit un projeté orthogonal et en déduit une distance.
- **Exercice 3.** Le dénombrement d'un tirage de lettres mène au calcul de l'espérance d'un gain, puis à une loi binomiale pour dix parties.
- **Exercice A.** Une lecture graphique de la dérivée précède une étude du logarithme d'un trinôme. La dérivée seconde permet de localiser les points d'inflexion.
- **Exercice B.** Une équation différentielle du premier ordre fournit une fonction dont l'inverse modélise l'accès à Internet dans les écoles.

Les premières questions de chaque exercice s'appuient sur des calculs courts. La récurrence, la perpendicularité au plan et l'existence et l'unicité d'une solution demandent des justifications plus détaillées. Avec environ 55 minutes par exercice, il reste une vingtaine de minutes pour vérifier les seuils, les arrondis et la numérotation. Pour travailler avec ce corrigé, essayer chaque question avant d'ouvrir une indication, puis reprendre le calcul avant de consulter la solution.

## Exercice 1 — Suites

Une baisse de $r$ en proportion multiplie la quantité par $1-r$. Quand on ajoute ensuite un effectif fixe, on obtient une relation de récurrence affine. Pour étudier cette suite, on cherchera une valeur qui reste inchangée après une mise à jour.

### Q1

> [!INDICATION]
> Calculer le nombre d'abonnés conservés après la baisse, puis tenir compte des nouvelles inscriptions.

#### Solution

En 2020, l'effectif initial est de 1 000 abonnés. Une baisse de 10 % en laisse 90 %, soit 900. Avec l'arrivée des 250 nouveaux abonnés,

$$
u_1=900+250
$$

**Le modèle prévoit 1 150 abonnés en 2021.**

### Q2

> [!INDICATION]
> Reprendre le calcul précédent en remplaçant l'effectif de départ par celui de l'année $2020+n$.

#### Solution

Si l'effectif est $u_n$ au début de la mise à jour, la perte vaut $0{,}10u_n$. Le nombre restant est donc $0{,}90u_n$. Les 250 nouveaux abonnés s'ajoutent à ce nombre. Pour tout entier naturel $n$,

$$
\boxed{u_{n+1}=0{,}9u_n+250}
$$

### Q3

> [!INDICATION]
> Identifier la valeur de la variable $u$ avant la boucle, puis après un tour. Relier le nombre de tours à une année.

#### Solution

La variable vaut $u_0$ au départ. Chaque passage dans la boucle applique la relation de Q2. Après un passage, la variable vaut donc $u_1$, et après dix passages, elle vaut $u_{10}$. Le rang 10 correspond à l'année $2020+10$.

**La valeur renvoyée par `suite(10)` est le nombre d'abonnés que le modèle prévoit pour 2030.**

### Q4 (a)

> [!INDICATION]
> Pour l'initialisation, vérifier la borne au rang zéro. Pour l'hérédité, supposer que le terme de rang $n$ vérifie la borne.

> [!INDICATION]
> Multiplier l'inégalité de l'hypothèse par $0{,}9$, puis ajouter $250$ aux deux membres.

#### Solution

Au rang zéro, $u_0=1\,000$, donc la borne $u_0\leq 2\,500$ est vérifiée.

Supposons que $u_n\leq 2\,500$ pour un entier naturel $n$. La multiplication par le nombre positif $0{,}9$ conserve le sens de l'inégalité. En ajoutant 250 et en utilisant la relation de récurrence, on obtient

$$
u_{n+1}\leq 0{,}9\times 2\,500+250
$$

Le membre de droite vaut $2\,500$, donc la borne est encore vérifiée au rang suivant. **Par récurrence, $u_n\leq 2\,500$ pour tout entier naturel $n$.**

### Q4 (b)

> [!INDICATION]
> Calculer la différence entre deux termes consécutifs. Faire apparaître la différence entre $2\,500$ et $u_n$.

#### Solution

En soustrayant $u_n$ à la relation de récurrence,

$$
u_{n+1}-u_n=250-0{,}1u_n
$$

$$
u_{n+1}-u_n=0{,}1(2\,500-u_n)
$$

La borne de Q4 (a) assure que $2\,500-u_n$ est positif ou nul. On a ainsi $u_{n+1}\geq u_n$ à chaque rang, donc **la suite $(u_n)$ est croissante**.

### Q4 (c)

> [!INDICATION]
> Quel théorème combine les deux propriétés démontrées dans Q4 (a) et Q4 (b) ?

#### Solution

La suite $(u_n)$ est croissante et elle est majorée par $2\,500$. Toute suite croissante et majorée converge. **La suite $(u_n)$ est donc convergente.**

### Q5 (a)

> [!INDICATION]
> Exprimer $v_{n+1}$ à partir de la définition de $v_n$ et de la récurrence de $(u_n)$.

> [!INDICATION]
> Factoriser par $0{,}9$ pour faire apparaître $u_n-2\,500$.

#### Solution

Le terme initial est

$$
v_0=1\,000-2\,500
$$

La récurrence de $(u_n)$ donne

$$
v_{n+1}=0{,}9u_n+250-2\,500
$$

Or $250-2\,500=0{,}9\times(-2\,500)$. On peut donc factoriser.

$$
v_{n+1}=0{,}9(u_n-2\,500)
$$

Cela donne $v_{n+1}=0{,}9v_n$. **La suite $(v_n)$ est géométrique de raison $0{,}9$ et de terme initial $-1\,500$.**

> [!METHODE]
> Pour une suite de la forme $u_{n+1}=au_n+b$ avec $a\ne 1$, chercher une valeur $\ell$ satisfaisant $\ell=a\ell+b$. En soustrayant cette égalité à la récurrence, on obtient la relation géométrique vérifiée par les écarts à $\ell$.

### Q5 (b)

> [!INDICATION]
> Appliquer la formule du terme général d'une suite géométrique qui commence au rang zéro, puis revenir à $u_n$.

#### Solution

Pour atteindre le rang $n$ à partir du rang zéro, on multiplie le terme initial par la raison à $n$ reprises. On a alors

$$
\boxed{v_n=-1\,500\times 0{,}9^n}
$$

On ajoute $2\,500$ pour retrouver $u_n$.

$$
\boxed{u_n=-1\,500\times 0{,}9^n+2\,500}
$$

### Q5 (c)

> [!INDICATION]
> Examiner le devenir de la puissance $0{,}9^n$ quand le rang grandit, puis traduire la limite en nombre d'abonnés.

#### Solution

Les puissances d'un nombre strictement compris entre 0 et 1 tendent vers 0. Dans la formule de Q5 (b), le terme $-1\,500\times 0{,}9^n$ tend donc vers 0.

$$
\boxed{\lim_{n\to+\infty}u_n=2\,500}
$$

**Selon le modèle, le nombre d'abonnés s'approche à long terme de 2 500.** La formule explicite montre qu'il s'en approche par valeurs inférieures.

### Q6

> [!INDICATION]
> Dans une boucle, mettre à jour ensemble le rang et le terme de la suite. Déterminer à partir de quel test il faut sortir.

> [!INDICATION]
> Si le nombre calculé était exactement égal au seuil, faudrait-il procéder à une nouvelle mise à jour ?

#### Solution

La variable `n` est le rang du terme stocké dans `u`. On part de la situation de 2020 et on poursuit tant que le nombre d'abonnés est inférieur ou égal au seuil.

```python
n = 0
u = 1000
while u <= 2200:
    u = 0.9 * u + 250
    n += 1
print(2020 + n)
```

La limite $2\,500$ est supérieure à $2\,200$, donc un terme finit par dépasser le seuil. À la sortie, `n` est le premier rang où cela arrive. En exécutant la boucle, ou en calculant les deux termes avec Q5 (b), on trouve

$$
u_{15}\approx 2\,191{,}16
$$

$$
u_{16}\approx 2\,222{,}05
$$

Par croissance de la suite, le rang 16 est le premier qui convient. **L'année cherchée est 2036.**

## Exercice 2 — Partie I

Dans un repère orthonormé, on calcule un produit scalaire en additionnant les produits des coordonnées de même rang. Un vecteur non nul est normal à un plan s'il est orthogonal à deux vecteurs non colinéaires de ce plan.

### Q1

> [!INDICATION]
> Exprimer les vecteurs $\overrightarrow{AB}$ et $\overrightarrow{AE}$ à l'aide des vecteurs unitaires du repère. Utiliser ensuite les relations qui définissent $P$ et $Q$.

#### Solution

Le point $A$ est l'origine. On a $\overrightarrow{AB}=8\vec i$ et $\overrightarrow{AE}=8\vec k$ d'après la définition du repère. On multiplie chacun de ces deux vecteurs par $\frac34$.

$$
\overrightarrow{AP}=6\vec i
$$

$$
\overrightarrow{AQ}=6\vec k
$$

D'où

$$
\boxed{P(6\,;\,0\,;\,0)}
$$

$$
\boxed{Q(0\,;\,0\,;\,6)}
$$

### Q2

> [!INDICATION]
> Choisir deux vecteurs de direction du plan formés avec $P$, $Q$ et $R$.

> [!INDICATION]
> Vérifier leur non-colinéarité et calculer le produit scalaire de chacun d'eux avec $\vec n$.

#### Solution

On soustrait les coordonnées de $P$ à celles de $Q$, puis à celles de $R$.

$$
\overrightarrow{PQ}=\begin{pmatrix}-6\\0\\6\end{pmatrix}
$$

$$
\overrightarrow{PR}=\begin{pmatrix}2\\2\\8\end{pmatrix}
$$

Le vecteur $\overrightarrow{PQ}$ est non nul et sa deuxième coordonnée est nulle. Comme celle de $\overrightarrow{PR}$ vaut 2, les deux vecteurs sont non colinéaires.

$$
\vec n\cdot\overrightarrow{PQ}=-6+0+6
$$

$$
\vec n\cdot\overrightarrow{PR}=2-10+8
$$

Les deux produits scalaires sont nuls. Comme $\vec n$ est non nul, **c'est bien un vecteur normal au plan $(PQR)$**.

### Q3

> [!INDICATION]
> Lire les coefficients de $x$, $y$ et $z$ sur le vecteur normal, puis déterminer le terme constant avec un point du plan.

#### Solution

Avec le vecteur normal obtenu en Q2, on peut écrire l'équation sous la forme

$$
x-5y+z+c=0
$$

Le plan contient $P(6\,;\,0\,;\,0)$, donc les coordonnées de $P$ satisfont cette équation. On obtient $6+c=0$, d'où $c=-6$.

$$
\boxed{x-5y+z-6=0}
$$

## Exercice 2 — Partie II

Pour projeter un point sur un plan, on utilise la droite passant par ce point et dirigée par un vecteur normal au plan. Le projeté s'obtient en calculant l'intersection de cette droite et du plan.

### Q1

> [!INDICATION]
> Repérer la grande diagonale du cube qui part de $A$. Exprimer les coordonnées de son autre extrémité dans le repère.

#### Solution

Le sommet $G$ s'obtient à partir de $A$ en parcourant une arête dans chacune des trois directions du repère.

$$
\overrightarrow{AG}=\overrightarrow{AB}+\overrightarrow{AD}+\overrightarrow{AE}
$$

On en déduit $G(8\,;\,8\,;\,8)$. Le centre du cube est le milieu de la diagonale $[AG]$. Chacune de ses coordonnées est la moyenne de 0 et de 8.

$$
\boxed{\Omega(4\,;\,4\,;\,4)}
$$

### Q2

> [!INDICATION]
> Pour écrire une représentation paramétrique, il suffit d'un point de la droite et d'un vecteur directeur. Quelle direction impose la perpendicularité au plan ?

#### Solution

Le vecteur $\vec n(1\,;\,-5\,;\,1)$ est normal au plan, donc il dirige la droite $d$. Tout point $M$ de cette droite vérifie la relation suivante pour un réel $t$.

$$
\overrightarrow{\Omega M}=t\vec n
$$

On ajoute les coordonnées de $t\vec n$ à celles de $\Omega$.

$$
\boxed{\begin{cases}
x=4+t\\
y=4-5t\\
z=4+t
\end{cases}}
$$

Le paramètre $t$ parcourt $\mathbb R$.

### Q3

> [!INDICATION]
> Écrire les deux conditions d'appartenance qui caractérisent le projeté $L$.

> [!INDICATION]
> Remplacer $x$, $y$ et $z$ par les expressions obtenues en Q2 dans l'équation du plan.

#### Solution

Le point $L$ est sur $d$, donc ses coordonnées dépendent d'un paramètre $t$. Il est aussi sur $(PQR)$, donc ses coordonnées vérifient l'équation du plan.

$$
(4+t)-5(4-5t)+(4+t)-6=0
$$

$$
27t-18=0
$$

On trouve $t=\frac23$. Les première et troisième coordonnées valent $4+\frac23$, et la deuxième vaut $4-\frac{10}{3}$. Ainsi,

$$
\boxed{L\left(\frac{14}{3}\,;\,\frac23\,;\,\frac{14}{3}\right)}
$$

### Q4

> [!INDICATION]
> La distance au plan est la longueur du segment qui joint le point à son projeté. Utiliser la valeur du paramètre pour exprimer le vecteur de ce segment.

#### Solution

La distance cherchée vaut $\Omega L$, puisque $L$ est le projeté orthogonal. La représentation de $d$ et le paramètre de Q3 donnent

$$
\overrightarrow{\Omega L}=\frac23\vec n
$$

La norme de $\vec n$ se calcule dans le repère orthonormé.

$$
\lVert\vec n\rVert=\sqrt{1^2+(-5)^2+1^2}
$$

La racine vaut $3\sqrt3$. En multipliant la norme par $\frac23$, on en déduit

$$
\boxed{\Omega L=2\sqrt3\ \text{cm}}
$$

## Exercice 3 — Probabilités

Lorsqu'on choisit $k$ objets distincts parmi $n$ sans tenir compte de l'ordre, le nombre de choix est $\binom nk$. Une fois les issues équiprobables identifiées, on divise le nombre de cas favorables par le nombre total de cas.

### Q1 (a)

> [!INDICATION]
> Dans un tirage simultané, identifier ce qui distingue deux résultats. Si l'on comptait avec un ordre, combien de fois compterait-on chaque paire ?

#### Solution

Chaque résultat est une paire de lettres distinctes. On peut choisir la première lettre de huit façons puis la seconde de sept façons, ce qui compte deux fois chaque paire. On divise donc le produit $8\times 7$ par deux.

$$
\boxed{\binom82=28}
$$

### Q1 (b)

> [!INDICATION]
> Pour construire une paire gagnante, faire un choix dans chacune des deux catégories de lettres. Puis ramener le résultat au total de Q1 (a).

#### Solution

Pour chaque choix d'une voyelle parmi A et E, il y a six choix possibles de consonne. On obtient ainsi $2\times 6$ paires gagnantes, et la voyelle et la consonne de la paire déterminent à elles seules le tirage. Les 28 paires sont équiprobables, donc

$$
P(\text{gagner})=\frac{12}{28}
$$

$$
\boxed{P(\text{gagner})=\frac37}
$$

### Q2 (a)

> [!INDICATION]
> Dans chacun des deux cas, partir de ce que le joueur reçoit et tenir compte de la mise déjà versée.

#### Solution

En cas de succès, le joueur reçoit 10 euros et a payé $k$ euros. Son gain algébrique est donc $10-k$. En cas d'échec, il reçoit 0 euro et a payé $k$ euros. Son gain algébrique vaut alors $-k$. La probabilité d'échec est le complément à 1 de celle du succès.

$$
\begin{array}{c|cc}
\text{Gain }g\text{ (en euros)} & 10-k & -k\\
\hline
P(G=g) & \frac37 & \frac47
\end{array}
$$

### Q2 (b)

> [!INDICATION]
> Calculer le gain moyen théorique en pondérant les deux gains possibles par leurs probabilités.

> [!INDICATION]
> Chercher les mises pour lesquelles l'espérance est strictement positive, puis utiliser le fait que $k$ est entier.

#### Solution

L'espérance de $G$ est la somme des valeurs pondérées par leurs probabilités.

$$
\mathbb E(G)=\frac37(10-k)+\frac47(-k)
$$

$$
\mathbb E(G)=\frac{30}{7}-k
$$

Le jeu est favorable au joueur si $\mathbb E(G)>0$. Il faut donc $k<\frac{30}{7}$. Comme $\frac{30}{7}$ est compris entre 4 et 5, **la mise entière maximale est de 4 euros**.

> [!METHODE]
> Une mise fixe $k$ est soustraite dans tous les cas. On peut donc soustraire $k$ à l'espérance de la somme reçue pour obtenir l'espérance du gain algébrique.

### Q3 (a)

> [!INDICATION]
> Considérer une partie comme une épreuve à deux issues. Examiner l'effet de la remise des lettres sur les parties suivantes.

#### Solution

Chaque partie est une épreuve de Bernoulli dont le succès est « le joueur gagne ». La probabilité du succès est $\frac37$. Après chaque partie, la remise rétablit la composition du sac et les tirages au hasard des différentes parties sont indépendants. Les dix parties forment donc un schéma de Bernoulli. Puisque $X$ compte les succès,

$$
\boxed{X\sim\mathcal B\left(10\,;\,\frac37\right)}
$$

### Q3 (b)

> [!INDICATION]
> Choisir les places des gagnants parmi les dix joueurs. Pour chaque choix, multiplier les probabilités des succès et des échecs correspondants.

#### Solution

Notons $p_j$ la probabilité que $j$ joueurs exactement gagnent. Pour quatre gagnants, il y a $\binom{10}{4}$ façons de choisir leurs places. Pour chacune de ces répartitions, l'indépendance donne le produit de quatre probabilités de succès et de six probabilités d'échec.

$$
p_4=\binom{10}{4}\left(\frac37\right)^4\left(\frac47\right)^6
$$

$$
\boxed{p_4\approx 0{,}247}
$$

### Q3 (c)

> [!INDICATION]
> Écrire l'événement contraire de « au moins cinq gagnants », puis calculer la probabilité cumulée correspondante.

#### Solution

Le contraire de « au moins cinq gagnants » est « zéro, un, deux, trois ou quatre gagnants ». Notons $F(n)$ la probabilité d'avoir au plus $n$ gagnants. Pour calculer $F(4)$, on applique la formule binomiale à chacun des cinq effectifs possibles.

$$
p_j=\binom{10}{j}\left(\frac37\right)^j\left(\frac47\right)^{10-j}
$$

$$
F(4)=p_0+p_1+p_2+p_3+p_4
$$

$$
F(4)\approx 0{,}560092
$$

Par complément à 1, la probabilité cherchée, arrondie au millième, est

$$
\boxed{1-F(4)\approx 0{,}440}
$$

**Pour un groupe de dix joueurs, il y a environ 44 % de chances qu'au moins cinq gagnent leur partie.**

### Q3 (d)

> [!INDICATION]
> Utiliser le calcul cumulé de la loi binomiale. Chercher deux entiers consécutifs où le seuil de $0{,}9$ est encadré.

#### Solution

La fonction $F$ est croissante au sens large. En augmentant $n$, on inclut davantage d'issues dans l'événement « au plus $n$ gagnants ». À la calculatrice, avec 10 épreuves et une probabilité de succès de $\frac37$, on trouve

$$
F(5)\approx 0{,}782078
$$

$$
F(6)\approx 0{,}920820
$$

La première valeur est inférieure à $0{,}9$, donc tous les entiers jusqu'à 5 échouent. La seconde dépasse $0{,}9$. **Le plus petit entier qui convient est 6.**

## Exercice A — Partie I · Lectures graphiques

Le tracé représente la dérivée $f'$. Pour une fonction dérivable sur un intervalle, la convexité équivaut à la croissance de sa dérivée sur cet intervalle. La position de la courbe par rapport à l'axe horizontal, elle, détermine le signe de $f'$ et renseigne sur les variations de $f$.

### Q1

> [!INDICATION]
> Relier la pente d'une tangente à un nombre dérivé. Déterminer ensuite quelle ordonnée lire sur le graphique fourni.

#### Solution

La pente de la tangente cherchée est $f'(0)$. Sur la courbe de $f'$, l'abscisse zéro correspond à l'intersection avec l'axe vertical. La graduation de cette intersection donne

$$
\boxed{f'(0)\approx 0{,}4}
$$

### Q2 (a)

> [!INDICATION]
> Parcourir la courbe de gauche à droite et relever les abscisses où le tracé change de sens.

#### Solution

Le tracé descend d'abord jusqu'à un minimum vers $x=-2$, puis monte jusqu'à un maximum vers $x=1$ et redescend. Sur la fenêtre représentée et à la précision des graduations,

- **$f'$ décroît sur $[-7\,;\,-2]$.**
- **$f'$ croît sur $[-2\,;\,1]$.**
- **$f'$ décroît sur $[1\,;\,7]$.**

Le signe de $f''$ établi en partie II, Q5, prolonge la décroissance sur $]-\infty\,;\,-2]$ et sur $[1\,;\,+\infty[$.

### Q2 (b)

> [!INDICATION]
> Parmi les intervalles de Q2 (a), repérer celui où la dérivée a le sens de variation qui caractérise la convexité.

#### Solution

Le tracé de $f'$ monte de l'abscisse $-2$ à l'abscisse 1. Sur cet intervalle, les pentes des tangentes à la courbe de $f$ augmentent, ce qui caractérise la convexité de $f$. **Un intervalle de convexité de $f$ est $[-2\,;\,1]$.**

## Exercice A — Partie II · Étude de fonction

Pour étudier $\ln h$, on commence par contrôler que $h$ est strictement positive. La dérivée $h'/h$ a alors le même signe que $h'$. Pour la convexité, on examine le signe de la dérivée seconde de $\ln h$.

### Q1

> [!INDICATION]
> Écrire le trinôme sous forme canonique pour déterminer son signe et son comportement aux deux extrémités.

> [!INDICATION]
> Reporter la limite du trinôme dans la fonction logarithme.

#### Solution

Posons $h(x)=x^2+x+\frac52$, l'argument du logarithme. En complétant le carré, on obtient

$$
h(x)=\left(x+\frac12\right)^2+\frac94
$$

Cette expression est au moins égale à $\frac94$, donc le logarithme est défini sur $\mathbb R$. Le carré tend vers $+\infty$ aux deux extrémités. Comme $\ln$ tend vers $+\infty$ quand son argument tend vers $+\infty$,

$$
\boxed{\lim_{x\to+\infty} f(x)=+\infty}
$$

$$
\boxed{\lim_{x\to-\infty} f(x)=+\infty}
$$

### Q2

> [!INDICATION]
> Utiliser la formule de dérivation d'un logarithme composé avec une fonction positive.

#### Solution

La fonction $h$ est dérivable et strictement positive sur $\mathbb R$. Pour tout réel $x$, la formule de dérivation d'une composée donne

$$
f'(x)=\frac{h'(x)}{h(x)}
$$

Puisque $h'(x)=2x+1$, on obtient

$$
\boxed{f'(x)=\frac{2x+1}{x^2+x+\frac52}}
$$

### Q3

> [!INDICATION]
> Étudier le signe du numérateur de $f'$ en tenant compte du signe du dénominateur. Calculer $f$ au point où la dérivée s'annule.

#### Solution

Le dénominateur est strictement positif. Le terme $2x+1$ est négatif avant $-\frac12$, nul en $-\frac12$ et positif après. La valeur de $f$ à cette abscisse se calcule en utilisant la forme canonique.

$$
f\left(-\frac12\right)=\ln\left(\frac94\right)
$$

En reportant les limites de Q1, on obtient le tableau suivant.

$$
\begin{array}{c|ccccc}
x & -\infty & & -\frac12 & & +\infty\\
\hline
f'(x) & & - & 0 & + & \\
\hline
f(x) & +\infty & \searrow & \ln(\frac94) & \nearrow & +\infty
\end{array}
$$

### Q4 (a)

> [!INDICATION]
> Comparer $2$ à la valeur de $f$ à l'extrémité gauche de l'intervalle et à sa limite à droite.

> [!INDICATION]
> Associer la continuité et l'encadrement à l'existence d'une solution, puis identifier ce qui garantit l'unicité.

#### Solution

Sur $\left[-\frac12\,;\,+\infty\right[$, $f$ est continue et strictement croissante. On a $f(-\frac12)\approx 0{,}811$, valeur inférieure à 2. La limite $+\infty$ permet de choisir un réel $b$ dans l'intervalle tel que $f(b)>2$.

Le théorème des valeurs intermédiaires appliqué sur $\left[-\frac12\,;\,b\right]$ assure l'existence d'une solution. La stricte croissance assure qu'il y en a au plus une sur l'intervalle demandé.

**Il existe une unique solution $\alpha$ dans $\left[-\frac12\,;\,+\infty\right[$.**

### Q4 (b)

> [!INDICATION]
> Appliquer l'exponentielle pour retrouver une équation sur le trinôme. Avec la forme canonique, utiliser l'intervalle de recherche pour choisir le signe devant la racine carrée.

#### Solution

L'égalité $\ln h(\alpha)=2$ équivaut à $h(\alpha)=e^2$. La forme canonique donne

$$
\left(\alpha+\frac12\right)^2=e^2-\frac94
$$

Comme $\alpha\geq -\frac12$, le membre de gauche est le carré d'un nombre positif ou nul. On prend donc la racine carrée positive pour $\alpha+\frac12$.

$$
\alpha=-\frac12+\sqrt{e^2-\frac94}
$$

La calculatrice donne environ $1{,}76695$, donc au dixième près,

$$
\boxed{\alpha\approx 1{,}8}
$$

### Q5

> [!INDICATION]
> Factoriser le trinôme qui apparaît au numérateur de $f''$ et déterminer son signe entre ses racines et de part et d'autre.

> [!INDICATION]
> Repérer les abscisses où ce signe change, puis relier ces changements à la convexité.

#### Solution

Le numérateur de $f''$ est $-2(x+2)(x-1)$. Le dénominateur est le carré de $h(x)$, donc il est strictement positif.

Pour $x<-2$ ou $x>1$, les deux facteurs ont le même signe. La dérivée seconde est donc négative sur ces deux intervalles. Pour $-2<x<1$, les facteurs ont des signes opposés et la dérivée seconde est positive.

La courbe passe ainsi d'une portion concave à une portion convexe en $x=-2$, puis d'une portion convexe à une portion concave en $x=1$. **Elle possède exactement deux points d'inflexion, d'abscisses $-2$ et $1$.**

> [!PIEGE]
> Pour conclure à un point d'inflexion, vérifiez le changement de convexité de part et d'autre de l'abscisse. Le tableau de signe de $f''$ permet ici de le faire.

## Exercice B — Partie I

Les solutions de $z'=az$ sont les fonctions $z(t)=Ce^{at}$ pour $C$ réel. Dans une équation $y'=ay+b$ avec $a\ne 0$, soustraire une solution particulière constante permet de se ramener à cette forme.

### Q1 (a)

> [!INDICATION]
> Remplacer $y$ par une constante inconnue dans l'équation. Que devient sa dérivée ?

#### Solution

Si $y$ vaut constamment $c$, alors sa dérivée est nulle. Il faut donc

$$
-0{,}4c+0{,}4=0
$$

On trouve $c=1$. Cette constante annule bien le membre de droite, donc **la fonction constante égale à 1 est une solution particulière**.

### Q1 (b)

> [!INDICATION]
> Soustraire à $y$ la solution constante. Écrire l'équation différentielle vérifiée par l'écart.

#### Solution

Posons $z=y-1$. Alors $z'=y'$ et $y=z+1$. En remplaçant dans le membre de droite, les termes constants s'annulent et l'équation devient

$$
z'=-0{,}4z
$$

Les solutions de cette équation sont $z(t)=Ce^{-0{,}4t}$, où $C$ est un réel. Réciproquement, ajouter 1 à chacune de ces fonctions redonne une solution de l'équation initiale, puisque le changement de fonction est réversible. L'ensemble des solutions est donc donné par

$$
\boxed{y(t)=1+Ce^{-0{,}4t}}
$$

où $C$ est réel et $t\in[0\,;\,+\infty[$.

### Q2

> [!INDICATION]
> Évaluer la famille de solutions à l'instant zéro et utiliser la condition imposée à $g$.

#### Solution

Pour la solution de la forme obtenue en Q1 (b), l'exponentielle vaut 1 lorsque $t=0$. La condition $g(0)=10$ donne donc $1+C=10$. Elle fixe de façon unique $C=9$.

$$
\boxed{g(t)=1+9e^{-0{,}4t}}
$$

## Exercice B — Partie II

On étudie à présent l'inverse $1/g$. Pour une fonction dérivable $d$ qui garde des valeurs non nulles, la dérivée de $1/d$ vaut $-d'/d^2$. Le signe obtenu permet d'étudier si le seuil fixé par l'énoncé peut être atteint plusieurs fois.

### Q1

> [!INDICATION]
> Donner la limite de l'exponentielle du dénominateur, puis déterminer la limite de l'inverse.

#### Solution

Lorsque $t$ tend vers $+\infty$, l'exposant tend vers $-\infty$. L'exponentielle $e^{-0{,}4t}$ tend donc vers zéro. Le dénominateur $1+9e^{-0{,}4t}$ tend vers 1. L'inverse est continu en 1, d'où

$$
\boxed{\lim_{t\to+\infty}p(t)=1}
$$

### Q2

> [!INDICATION]
> Dériver d'abord le dénominateur en tenant compte du coefficient de $t$ dans l'exposant, puis appliquer la formule de la dérivée d'un inverse.

#### Solution

Posons $d(t)=1+9e^{-0{,}4t}$. L'exponentielle étant strictement positive, le dénominateur est strictement positif sur l'intervalle étudié. Sa dérivée est

$$
d'(t)=-3{,}6e^{-0{,}4t}
$$

On applique la formule de dérivation à $p=1/d$. Pour tout $t\geq 0$,

$$
p'(t)=-\frac{d'(t)}{d(t)^2}
$$

$$
\boxed{p'(t)=\frac{3{,}6e^{-0{,}4t}}{(1+9e^{-0{,}4t})^2}}
$$

### Q3 (a)

> [!INDICATION]
> Déduire du signe de $p'$ le sens de variation de $p$.

> [!INDICATION]
> Comparer $\frac12$ à $p(0)$ et à la limite de $p$. Appliquer le théorème des valeurs intermédiaires sur un intervalle fini choisi en conséquence.

#### Solution

Le numérateur et le dénominateur de $p'$ sont strictement positifs. La fonction $p$ est donc strictement croissante sur $[0\,;\,+\infty[$. Comme elle est dérivable, elle est aussi continue. De plus,

$$
p(0)=\frac{1}{10}
$$

Cette valeur est inférieure à $\frac12$. La limite de $p$ valant 1, il existe un $b>0$ tel que $p(b)>\frac12$. La continuité sur $[0\,;\,b]$ donne une solution et la stricte croissance assure son unicité sur $[0\,;\,+\infty[$.

**L'équation admet une unique solution $\alpha$.**

### Q3 (b)

> [!INDICATION]
> Dans l'équation du seuil, isoler le terme exponentiel avant d'appliquer le logarithme. Arrondir la valeur finale au dixième.

#### Solution

Le dénominateur de $p(\alpha)$ est strictement positif, et $p(\alpha)=\frac12$ signifie qu'il vaut 2. Après avoir isolé l'exponentielle, on trouve

$$
e^{-0{,}4\alpha}=\frac19
$$

On applique le logarithme puis on divise par $-0{,}4$.

$$
\alpha=\frac{\ln 9}{0{,}4}
$$

À la calculatrice, on trouve environ $5{,}49306$. Au dixième près,

$$
\boxed{\alpha\approx 5{,}5}
$$

## Exercice B — Partie III

Il s'agit de vérifier une solution proposée en comparant sa dérivée avec le membre de droite de l'équation différentielle, puis en contrôlant la condition initiale. Le modèle se lit ensuite en années pour $t$ et en proportion pour $p(t)$.

### Q1

> [!INDICATION]
> Écrire $1-p(t)$ avec le même dénominateur que $p(t)$, puis calculer le produit demandé.

> [!INDICATION]
> Comparer l'expression obtenue à la dérivée de la partie II et évaluer aussi $p$ en zéro.

#### Solution

En mettant 1 et $p(t)$ au même dénominateur, on obtient, pour tout $t$ de $[0\,;\,+\infty[$,

$$
1-p(t)=\frac{9e^{-0{,}4t}}{1+9e^{-0{,}4t}}
$$

$$
0{,}4p(t)(1-p(t))=\frac{3{,}6e^{-0{,}4t}}{(1+9e^{-0{,}4t})^2}
$$

D'après la partie II, Q2, le membre de droite est $p'(t)$. Comme $e^0=1$, on a aussi

$$
p(0)=\frac{1}{10}
$$

**La fonction $p$ vérifie l'équation différentielle et prend la valeur initiale imposée.**

### Q2

> [!INDICATION]
> Convertir les proportions obtenues en pourcentages. Pour $\alpha$, identifier la proportion atteinte et la durée écoulée à partir de 2020.

#### Solution

Comme $p(t)$ tend vers 1, **la proportion des écoles ayant accès à Internet se rapproche de 100 %** à long terme selon le modèle.

Le temps $\alpha$ vérifie $p(\alpha)=\frac12$. **Environ cinq ans et demi après la date de référence de 2020, 50 % des écoles ont accès à Internet.** Si l'origine du temps est le début de 2020, cela situe le seuil vers le milieu de 2025.

Enfin, $p(0)=\frac{1}{10}$, donc **au début du suivi, en 2020, 10 % des écoles ont accès à Internet**.

## Bilan

- Pour une récurrence affine $u_{n+1}=au_n+b$ avec $a\ne 1$, calculer la valeur qui reste stable, puis étudier l'écart à cette valeur. Dans un programme de seuil, relier la condition de boucle à la formulation « dépasse » ou « atteint ».
- Pour une distance d'un point à un plan, déterminer un vecteur normal et écrire la droite perpendiculaire. Remplacer les coordonnées dans l'équation du plan pour obtenir le paramètre d'intersection, puis calculer la norme du vecteur qui joint le point à son projeté.
- Pour une loi binomiale, expliciter la répétition et l'indépendance. Un seuil cumulé se justifie en comparant les probabilités pour deux entiers consécutifs et en utilisant leur croissance.
- Pour une étude de fonction, distinguer les deux lectures de la courbe de $f'$. Son signe renseigne sur les variations de $f$ et son sens de variation sur la convexité. Pour prouver qu'un niveau est atteint une seule fois, utiliser la continuité et la stricte monotonie.
- Pour une équation différentielle $y'=ay+b$ avec $a\ne 0$, utiliser une solution constante pour obtenir une équation homogène, puis déterminer la constante libre avec la condition initiale. Pour interpréter un seuil, convertir la valeur de la fonction en pourcentage et l'abscisse en durée.
