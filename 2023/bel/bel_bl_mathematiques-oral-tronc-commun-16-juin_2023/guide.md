# B/L · Mathématiques · 16 juin 2023 · Corrigé guidé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | GPT-6.2 Astra | ultra · vitesse non renseignée | 02/12/2026 | — |

## Préparation à l’oral

Le feuillet comporte deux exercices indépendants. Pendant les 90 minutes de préparation, écrire les poids des deux tirages sur une même ligne, puis dessiner la boîte ouverte. Pour la présentation, le jury recommande de viser 10 à 13 minutes sur les 15 disponibles. Deux calculs à garder au tableau pour la reprise sont l’écart entre les espérances et la minoration de l’aire sur tout le quadrant.

## Exercice 1 · De quelle classe vient l’élève choisi ?

Notons $n_i$ l’effectif de la classe $i$ et $N=n_1+n_2+n_3+n_4>0$.

### Question 1.1

> [!INDICATION]
> Écrire les quatre issues du tirage avant de regrouper les effectifs de même valeur.

#### Solution

Appelons $I$ le numéro tiré. Les valeurs de $I$ ont toutes probabilité $1/4$. L’effectif observé est $X=n_I$, d’où
$$
\mathbb E(X)=\frac{n_1+n_2+n_3+n_4}{4}=\frac N4.
$$
Deux classes comptant autant d’élèves contribuent chacune une fois à cette somme.

### Question 1.2

> [!INDICATION]
> Pour chaque classe, compter combien d’élèves peuvent amener à observer son effectif.

#### Solution

Appelons $J$ le numéro de classe obtenu cette fois. Chacun des $N$ élèves a la même chance, et $n_i$ d’entre eux appartiennent à la classe $i$. Sur l’événement $J=i$, de probabilité $n_i/N$, on observe $Y=n_i$. Ainsi
$$
\mathbb E(Y)=\sum_{i=1}^4\frac{n_i}{N}\,n_i
=\frac{n_1^2+n_2^2+n_3^2+n_4^2}{N}.
$$
Si plusieurs classes ont le même effectif $k$, additionner leurs poids donne $\mathbb P(Y=k)=k\,m_k/N$, où $m_k$ désigne le nombre de ces classes. La somme écrite par classe incorpore déjà ce regroupement. Une classe vide reçoit un poids nul dans ce tirage.

### Question 1.3

> [!INDICATION]
> Multiplier la comparaison cherchée par $N$ et reconnaître le carré de la moyenne des effectifs.

#### Solution

Notons $\bar n=N/4$. En développant les carrés et en utilisant $\sum_i n_i=4\bar n$, on trouve
$$
\mathbb E(Y)-\mathbb E(X)
=\frac{\sum_i n_i^2-N^2/4}{N}
=\frac1N\sum_{i=1}^4(n_i-\bar n)^2\ge 0.
$$
La différence s’annule exactement quand toutes les classes ont le même effectif. On pouvait également majorer $N^2$ par $4\sum_i n_i^2$ par Cauchy–Schwarz. Pour l’intuition, imaginons des classes de 10, 10, 30 et 30 élèves. Une moitié des classes compte 30 élèves, mais trois quarts des élèves appartiennent à ces classes. Le choix par élève fait donc davantage compter les grandes classes.

## Exercice 2 · Une boîte de volume imposé

### Question 2.1

> [!INDICATION]
> Exprimer la troisième dimension à partir des deux premières, puis compter les faces en suivant le patron.

#### Solution

Pour une base de côtés $x,y>0$ et une hauteur $h>0$, le volume est $xyh$. La condition $xyh=1$ détermine $h=1/(xy)$. Au fond d’aire $xy$ s’ajoutent deux rectangles d’aire $xh$ chacun et deux d’aire $yh$ chacun. Après substitution, leur somme devient
$$
f(x,y)=xy+2xh+2yh=xy+\frac2y+\frac2x .
$$
Réciproquement, tous les $x,y>0$ définissent ainsi une boîte de volume un. Les valeurs de $f$ sur le quadrant ouvert sont exactement les aires possibles en mètres carrés.

![Patron de la boîte ouverte. Un fond de côtés x et y porte quatre parois de hauteur h.](figures/patron-boite.svg)

### Question 2.2

> [!INDICATION]
> Chercher une famille de boîtes dont le fond, à lui seul, possède une aire arbitrairement grande.

#### Solution

Choisissons la base carrée de côté $t$. Sa hauteur est $1/t^2$ et son aire totale est $f(t,t)=t^2+4/t$. Quand $t\to+\infty$, ce nombre tend vers $+\infty$. Une seule famille admissible suffit à établir que l’ensemble des aires n’est pas majoré.

### Question 2.3

> [!INDICATION]
> Ramener les deux équations du gradient à deux produits égaux au même nombre. Simplifier leur facteur commun.

#### Solution

La dérivée par rapport à $x$ vaut $y-2/x^2$ et celle par rapport à $y$ vaut $x-2/y^2$. Leur annulation simultanée donne $x^2y=2$ et $xy^2=2$. Ces deux quantités ont le même facteur strictement positif $xy$, donc $x=y$. Il reste $x^3=2$, qui possède une seule solution positive $a=\sqrt[3]{2}$. Les deux dérivées s’annulent effectivement en $(a,a)$.

### Question 2.4

> [!INDICATION]
> Recalculer les dérivées secondes avant de remplacer $x$ et $y$ par $a$.

#### Solution

Les coefficients diagonaux de la hessienne de $f$ sont $4/x^3$ et $4/y^3$. Les deux dérivées mixtes valent $1$. Comme $a^3=2$, la hessienne au point critique est
$$
\begin{pmatrix}2&1\\1&2\end{pmatrix}.
$$
Son déterminant vaut $3>0$ et son premier coefficient diagonal est positif. Elle est définie positive. Le critère du second ordre pour cette fonction de classe $C^2$ donne un minimum local strict en $(a,a)$.

### Question 2.5

> [!INDICATION]
> La différence entre l’inverse et sa tangente contient un carré. Pour la boîte, fixer $xy$ et comparer le rectangle à un carré de même aire.

#### Solution

Soient $a>0$ et $t>-a$. Le dénominateur $a^2(a+t)$ est strictement positif. Au même dénominateur, le numérateur de la différence demandée est $a^2-a(a+t)+t(a+t)=t^2$. Ainsi
$$
\frac1{a+t}\ge\frac1a-\frac{t}{a^2},
$$
avec égalité exactement si $t=0$.

Posons $s=\sqrt{xy}$. L’inégalité $(\sqrt{x}-\sqrt{y})^2\ge 0$ donne $x+y\ge 2s$. Pour une aire de fond fixée à $s^2$, on a donc
$$
f(x,y)=s^2+\frac{2(x+y)}{s^2}\ge s^2+\frac4s,
$$
avec égalité exactement quand $x=y$. Dès lors, il suffit d’étudier une seule longueur. Reprenons $a=\sqrt[3]{2}$ et choisissons $t=s-a$ dans la première inégalité, ce qui est permis puisque $s>0$. En utilisant $4/a=2a^2$ et $4/a^2=2a$, on trouve
$$
s^2+\frac4s\ge s^2+2a^2-2a(s-a)
=3a^2+(s-a)^2.
$$
La borne $3a^2=3\cdot 2^{2/3}$ est atteinte par la base carrée de côté $a$ et par elle seule. La hauteur optimale est $1/a^2=a/2$. Enfin, sur les bases carrées de côté $s\ge a$, l’aire varie continûment du minimum vers $+\infty$. Toute valeur dans $[3\cdot 2^{2/3},+\infty[$ est donc atteinte, par continuité.

## Bilan

En reprise, le choix de l’unité tirée explique les poids du premier exercice. Pour la boîte, la hessienne fournit une information locale. La comparaison avec le carré de même aire et l’inégalité sur l’inverse permettent ensuite de traiter toutes les dimensions positives.
