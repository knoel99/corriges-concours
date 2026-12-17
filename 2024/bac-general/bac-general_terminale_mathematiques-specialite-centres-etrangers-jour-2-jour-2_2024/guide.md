# Bac général Terminale — Mathématiques (spécialité) — Centres étrangers, jour 2 2024 · Corrigé guidé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | GPT-6.2 Sol | max · standard | non renseignée | — |
| Révision | GPT-6.3 Astra | ultra · standard | 15/12/2026 | [voir le diff](https://github.com/knoel99/corriges-concours/commit/1af759ed4ed925e6de44c91b9f0d1a2fc607230d#diff-a7b65726398561eefd1e85d797295f9feba62bf3c0f3026896171a264123e779) |

## Présentation du sujet

L’épreuve dure quatre heures et comporte quatre exercices indépendants. La calculatrice en mode examen actif ou sans mémoire de type collège est autorisée.

- **Exercice 1 (5 points)** — Les tirages ordonnés avec remise conduisent d’abord à des calculs d’effectifs et d’espérances. Le dénombrement des tirages gagnants demande ensuite de trouver un classement exhaustif.
- **Exercice 2 (6 points)** — L’étude d’un quotient contenant l’exponentielle mobilise les limites, la dérivation et la convexité. On s’appuie ensuite sur les variations et la continuité de la fonction pour établir qu’une équation admet une unique solution, puis on encadre celle-ci à la calculatrice.
- **Exercice 3 (5 points)** — On repère des points d’un cube, puis on combine produit scalaire et équations pour calculer un projeté orthogonal. La fin de l’exercice consiste à exprimer le volume d’une même pyramide à partir de deux bases.
- **Exercice 4 (4 points)** — La partie A étudie une fonction à radical et son point fixe. La partie B s’appuie sur ce travail pour déterminer la limite d’une suite récurrente et interpréter un programme de recherche de seuil.

Les cinq premières questions de l’exercice 1, les limites de l’exercice 2 et les coordonnées initiales de l’exercice 3 permettent d’avancer rapidement. On peut prévoir environ 55 minutes pour chacun des exercices 1 et 3, 70 minutes pour l’exercice 2 et 45 minutes pour l’exercice 4, ce qui laisse 15 minutes de relecture.

## Exercice 1

**Rappel de cours.** Si, à chaque position, le nombre de choix possibles est le même quels que soient les choix précédents, on multiplie ces nombres pour obtenir le nombre de listes ordonnées. Quand toutes les issues ont la même probabilité, on peut diviser le nombre d’issues favorables par le nombre total d’issues. L’espérance d’une somme se calcule en additionnant les espérances des termes.

### Q1

> [!INDICATION]
> Penser à un triplet. Après avoir fixé le premier numéro, quels choix la remise laisse-t-elle pour le deuxième, puis pour le troisième ?

#### Solution

Les huit jetons sont dans le sac avant chacune des trois pioches. Chaque position du triplet offre donc huit choix, indépendamment des numéros déjà inscrits. Le nombre de tirages ordonnés vaut

$$
\boxed{8^3=512}.
$$

### Q2a

> [!INDICATION]
> Pour construire une liste sans répétition, distinguer les jetons présents dans le sac des numéros encore autorisés dans la liste.

#### Solution

On choisit le premier numéro parmi huit. La contrainte interdit ensuite le numéro déjà inscrit, ce qui laisse sept choix. Au troisième rang, les deux premiers numéros sont distincts et doivent tous les deux être écartés, ce qui laisse six choix. On compte ainsi

$$
\boxed{8\times 7\times 6=336}
$$

tirages sans répétition.

> [!PIEGE]
> L’ordre fait partie du tirage. Ainsi, $(1;2;3)$ et $(3;2;1)$ sont deux issues différentes.

### Q2b

> [!INDICATION]
> Reformuler « au moins une répétition » en repérant la seule catégorie de tirages exclue.

#### Solution

Tout triplet se trouve dans l’une des deux catégories suivantes.

- Ses trois numéros sont distincts.
- Au moins deux de ses numéros coïncident.

On soustrait donc le nombre de tirages de la première catégorie au nombre total. Le nombre de tirages contenant au moins une répétition vaut

$$
\boxed{512-336=176}.
$$

### Q3

> [!INDICATION]
> Lister les valeurs possibles de $X_1$ et examiner le rôle de l’indiscernabilité des jetons lors de la première pioche.

#### Solution

La variable $X_1$ prend les valeurs entières de 1 à 8. Chacune correspond à un seul jeton, et les huit jetons sont équiprobables. Ainsi, pour chaque entier $k$ entre 1 et 8, la probabilité de $X_1=k$ vaut **$\frac18$**. Cela définit la **loi uniforme sur $\{1,\ldots,8\}$**.

### Q4

> [!INDICATION]
> Former la moyenne pondérée des huit numéros. Pour calculer leur somme, regrouper les numéros par paires en partant des deux extrémités.

#### Solution

L’espérance est la somme des produits de chaque valeur par sa probabilité. Les probabilités étant égales, on a

$$
E(X_1)=\frac{1+2+3+4+5+6+7+8}{8}.
$$

Les paires $(1;8)$, $(2;7)$, $(3;6)$ et $(4;5)$ contribuent chacune pour $9$. Le numérateur vaut donc $36$, et

$$
\boxed{E(X_1)=\frac92}.
$$

### Q5

> [!INDICATION]
> Utiliser la linéarité de l’espérance. Chercher ensuite ce que la loi commune des trois variables permet de simplifier.

#### Solution

On applique la linéarité à la somme des trois numéros.

$$
E(S)=E(X_1)+E(X_2)+E(X_3).
$$

Les trois variables ont la même loi et donc la même espérance. En ajoutant trois fois $\frac92$, on obtient

$$
\boxed{E(S)=\frac{27}{2}}.
$$

> [!METHODE]
> La linéarité de l’espérance s’applique à toute somme de variables aléatoires qui ont une espérance. L’indépendance permet ici de multiplier les probabilités de résultats sur plusieurs pioches, comme à la question suivante.

### Q6

> [!INDICATION]
> Comparer $24$ à la somme maximale des trois numéros. Que devient cette somme si l’un des numéros baisse ?

#### Solution

La somme maximale est obtenue en prenant $8$ à chaque pioche. Si l’un des numéros est inférieur à $8$, les deux autres ne peuvent pas compenser cet écart. Ainsi, $S=24$ correspond exactement au triplet $(8;8;8)$. Par indépendance, sa probabilité est le produit des trois probabilités $\frac18$, donc **$\frac{1}{512}$**.

### Q7a

> [!INDICATION]
> Pour chaque jeton, compter combien il manque à son numéro pour atteindre le plus grand numéro possible.

> [!INDICATION]
> Classer les répartitions du déficit total pour les trois sommes gagnantes, puis compter les positions possibles du numéro différent.

#### Solution

Les trois écarts à $8$ sont des entiers positifs ou nuls. Leur somme vaut $24-S$ et doit donc être au plus égale à $2$.

- Un déficit total nul impose trois écarts nuls.
- Un déficit total de $1$ est concentré sur un seul numéro.
- Un déficit total de $2$ peut être concentré sur un seul numéro ou réparti en deux écarts de $1$.

$$
\begin{array}{c|c|c}
\text{Somme } S & \text{Triplet à l’ordre près} & \text{Effectif} \\
\hline
24 & (8;8;8) & 1 \\
23 & (7;8;8) & 3 \\
22 & (6;8;8) & 3 \\
22 & (7;7;8) & 3
\end{array}
$$

Dans les trois dernières lignes, chaque tirage est déterminé par la position du numéro qui apparaît une seule fois. En additionnant les quatre effectifs, on obtient **$10$ tirages gagnants**.

### Q7b

> [!INDICATION]
> Justifier que chaque triplet a la même probabilité, puis utiliser les deux effectifs déjà calculés.

#### Solution

Chaque triplet a pour probabilité $\left(\frac18\right)^3$, car les trois pioches sont indépendantes et chaque numéro a la même probabilité à chaque pioche. Les $10$ triplets gagnants fournissent donc une probabilité de gain de $\frac{10}{512}$, soit **$\frac{5}{256}$**.

## Exercice 2

**Rappel de cours.** Le signe de la dérivée première donne le sens de variation de la fonction. Le signe de la dérivée seconde renseigne sur sa convexité. Pour montrer qu’une équation a une unique solution, on peut établir l’existence par continuité et l’unicité par stricte monotonie.

### Q1a

> [!INDICATION]
> Identifier de quel côté de $1$ se trouvent les abscisses du domaine. Étudier ensuite la limite du numérateur et le signe du dénominateur.

#### Solution

La fonction est définie sur $]-\infty;1[$, donc $x$ s’approche de $1$ par la gauche. Par continuité de l’exponentielle, $e^x$ tend vers le nombre positif $e$.

Le dénominateur $x-1$ tend vers $0$ par valeurs négatives. Le quotient devient arbitrairement grand en valeur absolue tout en restant négatif. Ainsi,

$$
\boxed{\lim_{x\to 1^-} f(x)=-\infty}.
$$

### Q1b

> [!INDICATION]
> Reconnaître le type d’asymptote associé à une limite infinie lorsque l’abscisse tend vers une valeur finie.

#### Solution

La limite précédente montre que les points de la courbe se rapprochent de l’abscisse $1$ par la gauche pendant que leurs ordonnées tendent vers $-\infty$. **La droite d’équation $x=1$ est une asymptote verticale à $\mathcal C$.**

### Q2

> [!INDICATION]
> Écrire le quotient comme le produit de l’exponentielle et de l’inverse du dénominateur. Étudier chaque facteur en $-\infty$.

#### Solution

On a

$$
f(x)=e^x\cdot\frac{1}{x-1}.
$$

En $-\infty$, $e^x$ tend vers $0$. Le terme $\frac{1}{x-1}$ tend aussi vers $0$, puisque la valeur absolue de $x-1$ tend vers l’infini. Par produit,

$$
\boxed{\lim_{x\to -\infty} f(x)=0}.
$$

### Q3a

> [!INDICATION]
> Appliquer la formule de la dérivée d’un quotient, puis chercher un facteur commun dans le numérateur.

#### Solution

Dans le quotient, les dérivées du numérateur $e^x$ et du dénominateur $x-1$ sont respectivement $e^x$ et $1$. Le dénominateur est non nul sur tout le domaine. Pour tout $x<1$, la formule du quotient donne

$$
f'(x)=\frac{e^x(x-1)-e^x}{(x-1)^2}.
$$

Les deux termes du numérateur contiennent $e^x$. Après factorisation,

$$
\boxed{f'(x)=\frac{(x-2)e^x}{(x-1)^2}}.
$$

### Q3b

> [!INDICATION]
> Repérer le seul facteur de $f'(x)$ dont le signe dépend de la comparaison de $x$ à une constante. Reporter ensuite les limites aux extrémités du tableau.

#### Solution

Sur $]-\infty;1[$, le carré $(x-1)^2$ et l’exponentielle $e^x$ sont strictement positifs. Le signe de $f'(x)$ est donc celui de $x-2$, qui est strictement négatif sur cet intervalle.

On en déduit que **$f$ est strictement décroissante sur $]-\infty;1[$**. Les limites obtenues en Q1a et Q2 complètent le tableau.

$$
\begin{array}{c|ccc}
x & -\infty & & 1^- \\
\hline
\text{Signe de } f'(x) & & - & \\
\hline
\text{Variations de } f & 0 & \searrow & -\infty
\end{array}
$$

### Q4a

> [!INDICATION]
> Compléter le carré dans le polynôme du numérateur de $f''$. Étudier séparément le signe du cube au dénominateur.

#### Solution

Le numérateur de $f''$ est le produit de $e^x$ par le polynôme

$$
x^2-4x+5=(x-2)^2+1.
$$

Ce polynôme est supérieur ou égal à $1$, et l’exponentielle est strictement positive. Le dénominateur est une puissance impaire de $x-1$, donc il est négatif pour $x<1$. Ainsi, $f''$ est strictement négative sur tout le domaine et **$f$ est strictement concave sur $]-\infty;1[$**.

### Q4b

> [!INDICATION]
> La tangente est déterminée par un point et une pente. Les obtenir en évaluant $f$ et $f'$ à l’abscisse demandée.

#### Solution

Au point d’abscisse $0$, la courbe a pour ordonnée $f(0)=-1$. Le coefficient directeur de la tangente est

$$
f'(0)=\frac{(-2)e^0}{(-1)^2}.
$$

Il vaut donc $-2$. La tangente passe par $(0;-1)$, donc son ordonnée à l’origine vaut $-1$. Son équation réduite est

$$
\boxed{y=-2x-1}.
$$

### Q4c

> [!INDICATION]
> Utiliser la position de la courbe d’une fonction concave par rapport à une tangente.

> [!INDICATION]
> Pour faire apparaître $e^x$, multiplier par le dénominateur en tenant compte de son signe.

#### Solution

La concavité implique que la courbe $\mathcal C$ est sous la tangente au point d’abscisse $0$. On compare donc, à chaque abscisse $x<1$, les ordonnées de la courbe et de cette droite.

$$
\frac{e^x}{x-1}\leq -2x-1.
$$

La multiplication par $x-1$, strictement négatif, renverse le sens de l’inégalité. On en déduit

$$
\boxed{e^x\geq(-2x-1)(x-1)}.
$$

> [!PIEGE]
> La concavité fournit d’abord une majoration de $f(x)$. C’est le signe négatif du facteur $x-1$ qui transforme cette majoration en minoration de $e^x$.

### Q5a

> [!INDICATION]
> Choisir deux abscisses simples dont les images sont de part et d’autre de $-2$. Utiliser ensuite le sens de variation sur l’ensemble du domaine.

#### Solution

La fonction $f$ est continue sur $\left[0;\frac12\right]$ car elle est dérivable sur $]-\infty;1[$. On sait que $f(0)$ vaut $-1$, donc est strictement au-dessus de $-2$. À l’autre extrémité,

$$
f\left(\frac12\right)=-2e^{1/2}.
$$

Comme $e^{1/2}>1$, cette image est strictement inférieure à $-2$. Le théorème des valeurs intermédiaires assure donc l’existence d’une solution entre $0$ et $\frac12$.

La stricte décroissance établie en Q3b empêche deux abscisses du domaine d’avoir la même image. **L’équation $f(x)=-2$ admet donc une unique solution $\alpha$ sur $]-\infty;1[$.**

### Q5b

> [!INDICATION]
> Chercher, dans une table de valeurs, deux centièmes consécutifs dont les images sont séparées par le niveau $-2$.

#### Solution

En calculant les images pour un pas de $0{,}01$, on trouve

$$
f(0{,}31)\approx -1{,}976
$$

et

$$
f(0{,}32)\approx -2{,}025.
$$

La première image est supérieure à $-2$ et la seconde est inférieure à $-2$. La stricte décroissance place donc **$\alpha$ dans $]0{,}31;0{,}32[$**. La différence entre les deux bornes vaut bien $10^{-2}$.

## Exercice 3

**Rappel de cours.** Un vecteur non nul orthogonal à deux vecteurs non colinéaires d’un plan est normal à ce plan. Dans un repère orthonormé, le produit scalaire se calcule en additionnant les produits des coordonnées de même rang. Pour calculer un projeté orthogonal sur un plan, on coupe ce plan par la droite normale qui passe par le point à projeter.

### Q1

> [!INDICATION]
> Suivre les directions $\overrightarrow{AB}$, $\overrightarrow{AD}$ et $\overrightarrow{AE}$ pour placer les extrémités des segments. Moyenner ensuite les coordonnées deux à deux.

#### Solution

Les trois axes sont portés par les arêtes du cube partant de $A$. On a donc $A(0;0;0)$ et $B(1;0;0)$.

Le sommet $C(1;1;0)$ est atteint à partir de $A$ en longeant deux arêtes dans les directions des deux premiers axes. Le sommet $G(1;1;1)$ est au-dessus de $C$ dans la direction du troisième axe.

Le milieu de chaque segment a pour coordonnées les moyennes des coordonnées de ses extrémités. On obtient **$I\left(\frac12;0;0\right)$** et **$J\left(1;1;\frac12\right)$**.

### Q2

> [!INDICATION]
> Choisir deux vecteurs qui donnent des directions différentes dans le plan $(FHI)$.

> [!INDICATION]
> Vérifier par deux produits scalaires que ces directions sont perpendiculaires à $\overrightarrow{EJ}$.

#### Solution

Les sommets utiles sont $E(0;0;1)$, $F(1;0;1)$ et $H(0;1;1)$. Pour les coordonnées d’un vecteur, on soustrait celles de son origine à celles de son extrémité.

$$
\begin{array}{c|c}
\text{Vecteur} & \text{Coordonnées} \\
\hline
\overrightarrow{EJ} & \left(1;1;-\frac12\right) \\
\overrightarrow{FH} & (-1;1;0) \\
\overrightarrow{FI} & \left(-\frac12;0;-1\right)
\end{array}
$$

Le vecteur $\overrightarrow{FH}$ est non nul et sa troisième coordonnée vaut $0$. Celle de $\overrightarrow{FI}$ vaut $-1$, ce qui établit leur non-colinéarité. Le calcul des produits scalaires donne

$$
\overrightarrow{EJ}\cdot\overrightarrow{FH}=-1+1+0
$$

et

$$
\overrightarrow{EJ}\cdot\overrightarrow{FI}=-\frac12+0+\frac12.
$$

Les deux produits scalaires sont nuls. Le vecteur $\overrightarrow{EJ}$ est non nul et orthogonal à deux directions non colinéaires du plan. **Il est donc normal à $(FHI)$.**

### Q3

> [!INDICATION]
> Choisir un multiple de $\overrightarrow{EJ}$ à coordonnées entières. Les coefficients de $x$, $y$ et $z$ sont alors connus. Utiliser l’un des trois points du plan pour calculer la constante.

#### Solution

Un plan de vecteur normal $(a;b;c)$ a une équation de la forme $ax+by+cz+d=0$. Comme $-2\overrightarrow{EJ}$ est normal à $(FHI)$, on peut choisir les coefficients $(-2;-2;1)$.

Il reste à fixer $d$. L’appartenance du point $F(1;0;1)$ au plan donne

$$
-2+1+d=0.
$$

Ainsi $d$ vaut $1$, et l’équation cherchée est

$$
\boxed{-2x-2y+z+1=0}.
$$

### Q4

> [!INDICATION]
> Partir des coordonnées de $E$ et ajouter un multiple du vecteur allant de $E$ à $J$.

#### Solution

Un point $M(x;y;z)$ est sur $(EJ)$ si et seulement s’il existe un réel $t$ tel que

$$
\overrightarrow{EM}=t\overrightarrow{EJ}.
$$

Avec $E(0;0;1)$, on ajoute aux coordonnées de $E$ celles de $t\overrightarrow{EJ}$. Pour $t\in\mathbb R$, on obtient la représentation paramétrique

$$
\boxed{\begin{cases}
x=t\\
y=t\\
z=1-\dfrac{t}{2}
\end{cases}}.
$$

### Q5a

> [!INDICATION]
> Repérer la droite qui passe par $E$ et qui possède la direction normale à $(FHI)$.

> [!INDICATION]
> Introduire le paramètre de cette droite dans l’équation du plan.

#### Solution

Le point $K$ est dans le plan $(FHI)$ et la droite passant par $E$ qui est perpendiculaire à ce plan est $(EJ)$. On cherche donc le point de $(EJ)$ dont les coordonnées vérifient l’équation du plan. La substitution donne

$$
-2t-2t+1-\frac t2+1=0.
$$

Cela se simplifie en

$$
2-\frac92t=0.
$$

On trouve $t=\frac49$. Le paramètre donne directement les deux premières coordonnées, et la troisième est $1-\frac29$, soit $\frac79$. Ainsi, **$K\left(\frac49;\frac49;\frac79\right)$**.

### Q5b

> [!INDICATION]
> Choisir comme base une face triangulaire dont les deux côtés perpendiculaires sont des arêtes du cube.

> [!INDICATION]
> Avec $I$ comme sommet de la pyramide, utiliser le projeté $L$ donné par l’énoncé pour trouver la hauteur.

#### Solution

On choisit la base $EFH$. Les côtés $[EF]$ et $[EH]$ sont deux arêtes perpendiculaires de la face supérieure. Ils mesurent chacun $1\ \mathrm{cm}$, donc le triangle $EFH$ a pour aire $\frac12\ \mathrm{cm}^2$.

Le sommet associé à cette base est $I$. Son projeté orthogonal sur le plan de la base est $L$, comme l’indique l’énoncé. Les points $I\left(\frac12;0;0\right)$ et $L\left(\frac12;0;1\right)$ ne diffèrent que par la troisième coordonnée, donc la hauteur $IL$ mesure $1\ \mathrm{cm}$. Le volume vaut

$$
V=\frac13\,\mathcal A(EFH)\,IL.
$$

On obtient **$\frac16\ \mathrm{cm}^3$**.

### Q5c

> [!INDICATION]
> Reprendre le volume avec le triangle $FHI$ comme base. Retrouver la hauteur en utilisant les coordonnées calculées pour $K$.

#### Solution

La base est maintenant $FHI$ et le sommet correspondant est $E$. La hauteur est $EK$, puisque $K$ est le projeté orthogonal de $E$ sur le plan de la base.

Avec $E(0;0;1)$ et les coordonnées de $K$, on calcule

$$
EK=\sqrt{\left(\frac49\right)^2+\left(\frac49\right)^2+\left(-\frac29\right)^2}\ \mathrm{cm}.
$$

La somme sous la racine vaut $\frac{36}{81}$, donc $EK$ mesure $\frac23\ \mathrm{cm}$. En isolant l’aire de la base $FHI$ dans la formule du volume, on trouve

$$
\mathcal A(FHI)=\frac{3V}{EK}.
$$

En remplaçant le volume et la hauteur par leurs valeurs,

$$
\boxed{\mathcal A(FHI)=\frac34\ \mathrm{cm}^2}.
$$

> [!METHODE]
> Pour calculer l’aire d’une face d’une pyramide à base triangulaire, on peut partir d’une autre face dont l’aire est immédiate. Chaque choix de base utilise la hauteur menée depuis le sommet opposé.

## Exercice 4 · Partie A

**Rappel de cours.** L’expression conjuguée transforme une différence de deux termes dont l’un contient une racine en une différence de carrés. Pour résoudre une équation issue de cette transformation, on vérifie que le dénominateur est non nul, puis on conserve les solutions appartenant au domaine.

### Q1

> [!INDICATION]
> Dériver la composée de la fonction racine carrée avec $x\mapsto x+1$. Exploiter ensuite le signe de la dérivée.

#### Solution

Sur $[0;+\infty[$, le radicande $x+1$ est strictement positif et a pour dérivée $1$. En dérivant la racine carrée composée avec $x\mapsto x+1$, on trouve

$$
f'(x)=\frac{1}{2\sqrt{x+1}}.
$$

Le dénominateur est strictement positif, donc $f'(x)>0$ sur tout l’intervalle. Ainsi, **$f$ est strictement croissante sur $[0;+\infty[$**.

### Q2

> [!INDICATION]
> Introduire le conjugué de $\sqrt{x+1}-x$. Vérifier son signe avant de l’utiliser comme dénominateur.

#### Solution

Le conjugué est $\sqrt{x+1}+x$. Pour $x\geq 0$, la racine est au moins égale à $1$ et $x$ est positif ou nul. On peut donc multiplier le numérateur et le dénominateur de $f(x)-x$ par cette même expression non nulle.

$$
f(x)-x=\frac{(\sqrt{x+1}-x)(\sqrt{x+1}+x)}{\sqrt{x+1}+x}.
$$

L’identité du produit d’une somme par une différence fait apparaître $(x+1)-x^2$ au numérateur. On obtient alors

$$
\boxed{f(x)-x=\frac{-x^2+x+1}{\sqrt{x+1}+x}}.
$$

### Q3

> [!INDICATION]
> Utiliser le quotient obtenu en Q2 pour savoir quand $f(x)-x$ s’annule. Appliquer ensuite la contrainte de domaine aux racines du trinôme.

#### Solution

Sur $[0;+\infty[$, la fraction de Q2 est nulle exactement lorsque son numérateur est nul. Après avoir changé le signe de ce numérateur, l’équation à résoudre est

$$
x^2-x-1=0.
$$

Le discriminant vaut $5$. Parmi les deux racines, $\frac{1-\sqrt5}{2}$ est strictement négative car $\sqrt5>1$. L’autre est positive. **L’unique solution sur $[0;+\infty[$** est donc

$$
\boxed{\ell=\frac{1+\sqrt5}{2}}.
$$

## Exercice 4 · Partie B

**Rappel de cours.** Une suite décroissante et minorée converge. Pour une suite définie par $u_{n+1}=f(u_n)$, la continuité de $f$ à la limite permet ensuite de montrer que cette limite est un point fixe de $f$.

### Q1

> [!INDICATION]
> Calculer le premier terme obtenu par itération. Pour l’hérédité, appliquer la croissance de $f$ à la comparaison entre deux termes consécutifs.

> [!INDICATION]
> Pour conserver la borne inférieure, comparer l’image de $u_{n+1}$ à celle de $1$.

#### Solution

Pour chaque entier $n$, la propriété à établir est que $u_{n+1}$ est compris entre $1$ et $u_n$.

**Initialisation.** Le premier terme après $u_0$ vaut

$$
u_1=f(5).
$$

C’est $\sqrt6$, compris entre $1$ et $5$. La propriété est donc vraie au rang $0$.

**Hérédité.** Supposons la propriété vraie au rang $n$. On a $u_{n+1}\leq u_n$. La croissance de $f$ donne

$$
f(u_{n+1})\leq f(u_n).
$$

Cette inégalité est exactement $u_{n+2}\leq u_{n+1}$ par définition de la suite. Par ailleurs $u_{n+1}\geq 1$, donc

$$
f(u_{n+1})\geq f(1).
$$

Or $f(1)=\sqrt2$ est supérieur à $1$, ce qui donne $u_{n+2}\geq 1$. La propriété est vraie au rang $n+1$.

**Conclusion.** Par récurrence, **pour tout entier naturel $n$, $u_{n+1}$ est compris entre $1$ et $u_n$**.

### Q2

> [!INDICATION]
> Lire séparément, dans la propriété obtenue en Q1, le sens de variation et la borne commune à tous les termes.

#### Solution

La comparaison $u_{n+1}\leq u_n$ montre que la suite est décroissante. L’autre inégalité donne le minorant $1$ à partir du rang $1$, et $u_0=5$ vérifie aussi cette borne. Le théorème de convergence des suites monotones s’applique. **La suite $(u_n)$ converge.**

### Q3

> [!INDICATION]
> Donner un nom à la limite et utiliser la relation de récurrence ainsi que la continuité de $f$. Relier l’équation obtenue à la partie A.

#### Solution

Soit $m$ la limite de $(u_n)$. Comme tous les termes sont au moins égaux à $1$, la limite vérifie $m\geq 1$.

Décaler l’indice d’un rang laisse la limite inchangée, donc $u_{n+1}$ tend aussi vers $m$. Par continuité de $f$, $f(u_n)$ tend vers $f(m)$. En passant à la limite dans la relation de récurrence, on obtient

$$
m=f(m).
$$

La partie A établit l’unicité du point fixe sur $[0;+\infty[$. On conclut

$$
\boxed{\lim_{n\to+\infty}u_n=\frac{1+\sqrt5}{2}}.
$$

### Q4a

> [!INDICATION]
> Faire correspondre le compteur `i` au rang du terme stocké dans `u`. Pour l’appel demandé, comparer l’écart à la limite à chaque passage devant le test de la boucle.

#### Solution

Au départ, `i` vaut $0$ et `u` contient $u_0$. À chaque tour, le calcul de la racine remplace le terme courant par le suivant et le compteur augmente de $1$. Après $i$ tours, on teste donc l’écart absolu $\lvert u_i-\ell\rvert$.

Pour `seuil(2)`, la boucle se poursuit tant que cet écart est supérieur ou égal à $0{,}01$. Voici les écarts arrondis à $10^{-5}$.

$$
\begin{array}{c|c}
\text{Rang } i & \lvert u_i-\ell\rvert \\
\hline
0 & 3{,}38197 \\
1 & 0{,}83146 \\
2 & 0{,}23925 \\
3 & 0{,}07232 \\
4 & 0{,}02219 \\
5 & 0{,}00684
\end{array}
$$

Le test est vrai aux rangs $0$ à $4$. Il devient faux au rang $5$, donc **`seuil(2)` renvoie $5$**.

### Q4b

> [!INDICATION]
> Traduire le test du `while` au moment de l’arrêt et aux rangs précédents. Distinguer l’argument $n$, le seuil $10^{-n}$ et le rang renvoyé.

#### Solution

L’appel `seuil(4)` fixe la précision à $10^{-4}$. Comme le compteur vaut $9$ à la sortie de la boucle, **$u_9$ est le premier terme dont la distance à $\ell$ est strictement inférieure à $10^{-4}$**. Cela signifie

$$
\lvert u_9-\ell\rvert<10^{-4}
$$

et, pour tout entier $i$ de $0$ à $8$,

$$
\lvert u_i-\ell\rvert\geq 10^{-4}.
$$

La suite décroît vers $\ell$, donc ses termes restent supérieurs ou égaux à cette limite. Les écarts $\lvert u_i-\ell\rvert$ décroissent ainsi à leur tour, ce qui garantit la même précision à tous les rangs suivants.

> [!PIEGE]
> Une égalité avec le seuil satisfait encore le test de boucle. La condition obtenue à la sortie est donc stricte.

## Bilan

- **Tirages ordonnés.** Construire les triplets par choix successifs, utiliser le complémentaire pour « au moins une répétition » et classer les cas gagnants selon le déficit par rapport au maximum. Les questions 2b et 7a illustrent ces deux techniques de dénombrement.
- **Étude de fonction.** Revoir la limite d’un quotient dont le dénominateur tend vers zéro, la distinction entre les signes de $f'$ et de $f''$, et les hypothèses du théorème des valeurs intermédiaires. Les questions 4c et 5 montrent comment réutiliser l’étude pour prouver une inégalité puis encadrer une solution.
- **Géométrie dans l’espace.** Partir de deux directions du plan pour établir une orthogonalité. La question 5 associe le calcul d’un projeté par intersection à un changement de base dans la formule du volume.
- **Suite récurrente.** Séparer l’existence de la limite, obtenue par monotonie et minoration, de son calcul par continuité. Dans un programme de seuil, repérer dès l’initialisation quel rang représente le compteur et traduire précisément la condition de sortie.
