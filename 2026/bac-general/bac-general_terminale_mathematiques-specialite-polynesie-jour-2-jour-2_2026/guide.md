# Bac général Terminale — Mathématiques (spécialité) — Polynésie, jour 2, session 2026 · Corrigé guidé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | GPT-6.2 Sol | max · standard | non renseignée | — |
| Révision | GPT-6.3 Astra | max · standard | 12/12/2026 | [voir le diff](https://github.com/knoel99/corriges-concours/commit/9a418113d0a3b73d82ad29418bbaca3dfd6d3790#diff-c6fba30c4178f0d86a03d1baa7c6c37816c1f0e57fa1a6c802f79338527cb01b) |

## Présentation du sujet

L’épreuve dure quatre heures. Les quatre exercices valent chacun cinq points. La calculatrice avec mode examen actif ou de type collège sans mémoire est autorisée. Chaque réponse doit être justifiée, y compris les verdicts du vrai-faux.

- **Exercice 1.** L’arbre pondéré traduit les données d’orientation. La suite de l’exercice mobilise la loi binomiale, puis une inégalité de concentration appliquée à la somme de dix variables aléatoires.
- **Exercice 2.** L’étude d’une fonction logarithmique donne les outils pour prouver la convergence d’une suite et en trouver la limite. Un programme Python cherche ensuite le premier franchissement d’un seuil.
- **Exercice 3.** Les coordonnées et le produit scalaire servent à établir une équation de plan, à calculer une intersection et à exploiter un projeté orthogonal.
- **Exercice 4.** Cinq affirmations indépendantes font intervenir la concavité, le dénombrement, une équation différentielle, le théorème des gendarmes et le calcul intégral.

Les calculs d’arbre, la première dérivée de l’exercice 2 et les coordonnées des vecteurs de l’exercice 3 offrent des entrées directes. La concentration et la récurrence demandent davantage de temps de rédaction. Sur les quatre heures, un repère est de consacrer environ 55 minutes à chaque exercice et de garder 20 minutes pour reprendre les questions laissées de côté et vérifier les signes, les arrondis et les unités.

## Exercice 1 — Partie A

La population étudiée est celle des élèves de terminale qui ont choisi la spécialité mathématiques.

**Rappel de cours.** Dans un arbre pondéré, on multiplie les probabilités le long d’un chemin. On additionne les probabilités des chemins disjoints qui réalisent le même événement.

### Q1

> [!INDICATION]
> Placez au premier niveau la caractéristique dont la répartition est donnée pour toute la population. Utilisez ensuite le complément à 1 à chaque nœud.

#### Solution

On conserve les événements de l’énoncé. $F$ signifie que l’élève est une fille et $I$ qu’il envisage des études d’ingénieur. Les proportions données « parmi les filles » et « parmi les garçons » sont des probabilités du second niveau, car la branche du premier niveau fixe déjà le groupe interrogé. Les probabilités des deux branches issues d’un même nœud ont pour somme 1. On obtient l’**arbre pondéré** suivant.

```text
Élève interrogé
├── F (0,40)
│   ├── I (0,3375)
│   └── I contraire (0,6625)
└── F contraire (0,60)
    ├── I (0,5425)
    └── I contraire (0,4575)
```

### Q2

> [!INDICATION]
> Repérez le chemin qui impose à la fois le groupe de l’élève et son choix d’orientation.

#### Solution

Être une fille **et** envisager des études d’ingénieur correspond à $F\cap I$. On suit la branche $F$, puis la branche $I$ à partir de ce nœud. Le produit des poids de ces deux branches donne

$$
\begin{aligned}
P(F\cap I)&=P(F)P_F(I)\\
&=0{,}40\times 0{,}3375\\
&=0{,}135.
\end{aligned}
$$

**La probabilité cherchée est $0{,}135$.**

### Q3

> [!INDICATION]
> Suivez tous les chemins de l’arbre qui aboutissent à $I$. Quel lien y a-t-il entre les événements correspondant à ces chemins ?

#### Solution

Un élève qui envisage des études d’ingénieur se trouve soit dans le groupe $F$, soit dans le groupe $\overline F$. Les événements $F\cap I$ et $\overline F\cap I$ sont disjoints et leur réunion est $I$. La formule des probabilités totales donne alors

$$
\begin{aligned}
P(I)&=P(F)P_F(I)+P(\overline F)P_{\overline F}(I)\\
&=0{,}135+0{,}60\times 0{,}5425\\
&=0{,}4605.
\end{aligned}
$$

**La probabilité d’envisager des études d’ingénieur est $0{,}4605$.**

### Q4

> [!INDICATION]
> Identifiez la caractéristique déjà connue chez l’élève interrogé. Elle fixe l’événement par lequel on conditionne.

> [!INDICATION]
> Dans le quotient de probabilités, placez au dénominateur la probabilité de l’événement connu.

#### Solution

On sait que $I$ est réalisé et on cherche la probabilité d’obtenir $F$ dans ce groupe. Comme $P(I)>0$, on a

$$
\begin{aligned}
P_I(F)&=\frac{P(F\cap I)}{P(I)}\\
&=\frac{0{,}135}{0{,}4605}\\
&\approx 0{,}293.
\end{aligned}
$$

**La probabilité qu’il s’agisse d’une fille sachant que l’élève envisage des études d’ingénieur est $0{,}293$ à $10^{-3}$ près.**

> [!PIEGE]
> Dans « quelle est la probabilité d’être une fille sachant que l’élève envisage des études d’ingénieur ? », le groupe de référence est l’ensemble des élèves qui envisagent ces études. Dans « parmi les filles », c’est le groupe des filles qui sert de référence.

## Exercice 1 — Partie B

On interroge maintenant des lycéennes de terminale de l’académie, quel que soit leur choix de spécialité. Une épreuve de Bernoulli a deux issues et, dans un schéma de Bernoulli, la probabilité de succès est la même à chaque épreuve indépendante.

### Q1.a

> [!INDICATION]
> Définissez le succès pour une seule interrogation, puis reliez le modèle de prélèvement aux hypothèses d’un schéma de Bernoulli.

#### Solution

Pour une interrogation, le succès est « la lycéenne souhaite devenir ingénieure » et l’échec est l’événement contraire. La probabilité de succès est $0{,}15$ pour chaque interrogation. La modélisation par des tirages avec remise rend les $n$ interrogations indépendantes. La variable $X$ compte les succès de ce schéma de Bernoulli.

**$X$ suit la loi binomiale $\mathcal B(n\,;0{,}15)$.**

### Q1.b

> [!INDICATION]
> Rappelez la formule de l’espérance d’une loi binomiale en fonction de ses deux paramètres.

#### Solution

Pour la loi $\mathcal B(n\,;p)$, l’espérance du nombre de succès est $np$. On applique la formule avec $p=0{,}15$.

$$
\boxed{\mathbb E(X)=0{,}15n}
$$

Sur un grand nombre de prélèvements indépendants de taille $n$, la moyenne des nombres de succès se rapproche de cette espérance.

### Q2

> [!INDICATION]
> Reformulez « au moins une » en passant par l’événement contraire et calculez la probabilité de cet événement.

> [!INDICATION]
> Une fois la puissance isolée, appliquez le logarithme puis examinez le signe du facteur devant $n$.

#### Solution

L’événement « au moins une lycéenne souhaite devenir ingénieure » s’écrit $X\ge 1$. Son contraire est $X=0$. Dans ce cas, les $n$ interrogations se soldent chacune par un échec, de probabilité $0{,}85$. L’indépendance permet de multiplier ces probabilités.

$$
P(X=0)=0{,}85^n.
$$

La condition sur la probabilité d’au moins un succès s’écrit donc

$$
1-0{,}85^n\ge 0{,}99.
$$

En isolant la puissance, on obtient l’inéquation équivalente

$$
0{,}85^n\le 0{,}01.
$$

Le logarithme népérien est strictement croissant sur les réels strictement positifs. L’inégalité se conserve lorsqu’on l’applique aux deux membres.

$$
n\ln(0{,}85)\le \ln(0{,}01).
$$

Comme $\ln(0{,}85)<0$, la division par ce nombre inverse le sens de l’inégalité.

$$
n\ge \frac{\ln(0{,}01)}{\ln(0{,}85)}.
$$

Le quotient vaut environ $28{,}3362$. L’inéquation impose un entier au moins égal à ce seuil. **Il faut interroger au minimum 29 lycéennes.**

> [!METHODE]
> L’événement « aucun succès » a une probabilité égale à une seule puissance. Après résolution de l’inéquation sur l’effectif, choisissez le premier entier qui la vérifie.

### Q3

> [!INDICATION]
> Calculez le quart de l’effectif et cherchez le premier entier qui atteint ou dépasse ce seuil.

#### Solution

Le quart de 29 vaut $7{,}25$. Comme $X$ est entier, l’événement demandé $E$ s’écrit $X\ge 8$. Avec la loi $\mathcal B(29\,;0{,}15)$,

$$
P(E)=\sum_{k=8}^{29}\binom{29}{k}(0{,}15)^k(0{,}85)^{29-k}.
$$

La calculatrice permet d’évaluer la somme ou de calculer la probabilité cumulée jusqu’à 7 et de prendre son complément.

$$
\begin{aligned}
P(E)&=1-P(X\le 7)\\
&\approx 0{,}058583.
\end{aligned}
$$

**À $10^{-3}$ près, la probabilité cherchée vaut $0{,}059$.**

## Exercice 1 — Partie C

Les données de cette partie portent sur dix échantillons. Les espérances et les variances des dix variables aléatoires $X_i$, ainsi que leur indépendance, permettent d’étudier la concentration du total autour de son espérance.

### Q1

> [!INDICATION]
> Associez chacun des dix termes de la somme à l’échantillon qu’il décrit.

#### Solution

Chaque $X_i$ compte les lycéennes de l’échantillon de l’académie $i$ qui envisagent de devenir ingénieures. La somme rassemble une fois le décompte de chacune des dix académies. **$S$ donne le nombre total de lycéennes envisageant cette orientation parmi les 15 000 interrogées.**

### Q2

> [!INDICATION]
> Rappelez les règles de calcul de l’espérance et de la variance d’une somme. Pour laquelle faut-il utiliser l’indépendance fournie ?

#### Solution

L’espérance d’une somme est toujours la somme des espérances. Les dix variables ont chacune une espérance de 225.

$$
\begin{aligned}
\mathbb E(S)&=\sum_{i=1}^{10}\mathbb E(X_i)\\
&=10\times 225\\
&=2\,250.
\end{aligned}
$$

L’indépendance des dix variables permet d’additionner leurs variances.

$$
\begin{aligned}
\operatorname{Var}(S)&=\sum_{i=1}^{10}\operatorname{Var}(X_i)\\
&=10\times 191{,}25\\
&=1\,912{,}5.
\end{aligned}
$$

**L’espérance de $S$ vaut $2\,250$ et sa variance vaut $1\,912{,}5$.**

### Q3

> [!INDICATION]
> Exprimez l’appartenance à l’intervalle à l’aide de l’écart entre $S$ et son espérance.

> [!INDICATION]
> Appliquez l’inégalité de Bienaymé-Tchebychev à l’événement complémentaire, puis revenez à la probabilité demandée.

#### Solution

Les bornes 2 000 et 2 500 sont à 250 de l’espérance de $S$, qui vaut 2 250. L’appartenance à l’intervalle ouvert équivaut à $|S-2\,250|<250$. L’événement contraire inclut les deux bornes et s’écrit $|S-2\,250|\ge 250$.

Pour une variable aléatoire $Y$ de variance finie et un réel $t>0$, l’inégalité de Bienaymé-Tchebychev donne

$$
P\bigl(|Y-\mathbb E(Y)|\ge t\bigr)\le \frac{\operatorname{Var}(Y)}{t^2}.
$$

On l’applique à $S$ avec $t=250$.

$$
P\bigl(|S-2\,250|\ge 250\bigr)\le\frac{1\,912{,}5}{250^2}.
$$

Ce quotient vaut $0{,}0306$. Par passage à l’événement contraire,

$$
P\bigl(S\in ]2\,000\,;2\,500[\bigr)\ge 0{,}9694.
$$

Cette borne inférieure est strictement supérieure à $0{,}95$. **L’affirmation est vraie.**

> [!METHODE]
> Pour décider si une probabilité dépasse un seuil, une borne inférieure suffit dès qu’elle dépasse elle-même ce seuil.

## Exercice 2 — Partie A

La dérivée de $f$ permet de comparer ses valeurs aux bornes de l’intervalle. La fonction $g$ transforme ensuite la recherche d’un point fixe de $f$ en une recherche de zéro.

### Q1

> [!INDICATION]
> Dérivez une composée avec le logarithme puis reconnaissez une différence de cubes dans le dénominateur.

#### Solution

Pour $x\in[4\,;10]$, on a $8x^3-1\ge 511>0$. On peut appliquer la formule $(\ln u)'=u'/u$ à $u(x)=8x^3-1$. La dérivée de $u$ vaut $24x^2$, donc

$$
f'(x)=\frac{24x^2}{8x^3-1}.
$$

Le dénominateur est la différence des cubes de $2x$ et de 1. L’identité $(a^3-b^3)=(a-b)(a^2+ab+b^2)$ donne

$$
8x^3-1=(2x-1)(4x^2+2x+1).
$$

Ainsi, pour tout $x\in[4\,;10]$,

$$
\boxed{f'(x)=\frac{24x^2}{(2x-1)(4x^2+2x+1)}}.
$$

### Q2.a

> [!INDICATION]
> Étudiez le signe des facteurs de la dérivée pour les abscisses autorisées.

#### Solution

Pour $x\in[4\,;10]$, le numérateur $24x^2$ est strictement positif. Les deux facteurs du dénominateur sont également strictement positifs, car $x\ge 4$. On a donc $f'(x)>0$ sur cet intervalle. **La fonction $f$ est strictement croissante sur $[4\,;10]$.**

### Q2.b

> [!INDICATION]
> Utilisez la monotonie pour localiser le minimum et le maximum de $f$ sur l’intervalle. Évaluez ensuite ces deux images.

#### Solution

La plus petite valeur de $f$ est $f(4)$ et la plus grande est $f(10)$. Les calculs aux bornes donnent

$$
\begin{aligned}
f(4)&=\ln(511)\\
&\approx 6{,}236.
\end{aligned}
$$

$$
\begin{aligned}
f(10)&=\ln(7\,999)\\
&\approx 8{,}987.
\end{aligned}
$$

Ainsi $f(4)>4$ et $f(10)<10$. Par croissance, $f(x)$ reste entre ces deux images. **Pour tout $x\in[4\,;10]$, on a donc $f(x)\in[4\,;10]$.**

> [!METHODE]
> Pour montrer qu’une fonction croissante envoie un intervalle fermé dans lui-même, il suffit de comparer l’image de chaque extrémité à l’extrémité correspondante. Cette propriété permet d’itérer la fonction en restant dans son domaine.

### Q3.a

> [!INDICATION]
> Distinguez le théorème qui donnera l’existence d’un zéro et la propriété qui en garantira l’unicité.

> [!INDICATION]
> Pour le signe aux deux extrémités, réutilisez la comparaison de $f(4)$ à 4 et de $f(10)$ à 10.

#### Solution

$f$ est dérivable sur l’intervalle, donc continue. La fonction $g$, différence de $f$ et de la fonction identité, y est aussi continue. La comparaison des images aux bornes donne

$$
\begin{aligned}
g(4)&=f(4)-4\\
&>0.
\end{aligned}
$$

$$
\begin{aligned}
g(10)&=f(10)-10\\
&<0.
\end{aligned}
$$

Le théorème des valeurs intermédiaires assure que $g$ prend la valeur 0 entre 4 et 10. La stricte décroissance admise garantit que deux points distincts ne peuvent avoir la même image. **Il existe donc un unique réel $\alpha$ dans $[4\,;10]$ tel que $g(\alpha)=0$.**

### Q3.b

> [!INDICATION]
> À la calculatrice, resserrez l’intervalle où $g$ change de signe. Choisissez deux bornes espacées de $10^{-3}$ et vérifiez les signes.

#### Solution

La calculatrice permet de repérer deux millièmes consécutifs où $g$ prend des valeurs de signes opposés.

$$
g(8{,}499)\approx 8{,}34\times 10^{-5}.
$$

$$
g(8{,}500)\approx -5{,}64\times 10^{-4}.
$$

La continuité donne un zéro entre ces deux bornes. Par unicité, il s’agit de $\alpha$. Les bornes diffèrent de $10^{-3}$, donc l’encadrement demandé est

$$
\boxed{\alpha\in ]8{,}499\,;8{,}500[}.
$$

> [!PIEGE]
> L’arrondi au millième de la valeur positive de $g$ ici vaut zéro. Gardez assez de chiffres dans les valeurs de $g$ pour établir leurs signes.

## Exercice 2 — Partie B

La relation de récurrence applique à chaque terme la même fonction. Comme $f$ conserve l’ordre, la comparaison des deux premiers termes peut se transmettre de proche en proche.

### Q1

> [!INDICATION]
> Remplacez $u_0$ par sa valeur dans la relation de récurrence, puis évaluez le logarithme.

#### Solution

Puisque $u_0=5$, le terme suivant vaut

$$
\begin{aligned}
u_1&=f(5)\\
&=\ln(8\times 5^3-1)\\
&=\ln(999)\\
&\approx 6{,}90675.
\end{aligned}
$$

**À $10^{-1}$ près, on a $u_1\approx 6{,}9$.**

### Q2.a

> [!INDICATION]
> Pour la récurrence, prenez comme propriété à la fois l’appartenance des deux termes à l’intervalle et leur ordre.

> [!INDICATION]
> Pour l’hérédité, appliquez $f$ aux deux termes comparés et utilisez aussi le fait que l’image de l’intervalle y reste contenue.

#### Solution

Pour chaque $n\in\mathbb N$, notons $\mathcal P(n)$ la propriété demandée. Elle réunit l’appartenance des deux termes à $[4\,;10]$ et l’inégalité $u_n\le u_{n+1}$.

**Initialisation.** On a $u_0=5$ et $u_1=\ln(999)$. Comme $u_1$ vaut environ 6,907, ces deux termes sont dans $[4\,;10]$ et $u_0<u_1$. La propriété $\mathcal P(0)$ est vérifiée.

**Hérédité.** Supposons $\mathcal P(n)$ vraie pour un entier naturel $n$. Les deux termes appartiennent à $[4\,;10]$ par hypothèse. On peut donc utiliser la croissance de $f$ sur cet intervalle.

$$
f(u_n)\le f(u_{n+1}).
$$

Par définition de la suite, cette inégalité s’écrit

$$
u_{n+1}\le u_{n+2}.
$$

De plus, $u_{n+1}$ appartient à $[4\,;10]$ par hypothèse. Son image $u_{n+2}$ y appartient aussi d’après la partie A, Q2.b. Cela établit $\mathcal P(n+1)$.

**Conclusion.** Par récurrence, **$\mathcal P(n)$ est vraie pour tout entier naturel $n$.**

### Q2.b

> [!INDICATION]
> Utilisez les deux informations fournies par la récurrence dans un théorème de convergence.

#### Solution

La comparaison de $u_n$ et $u_{n+1}$ à tout rang montre que la suite est croissante. L’appartenance de tous les termes à $[4\,;10]$ montre qu’elle est majorée par 10. Le théorème de convergence des suites monotones affirme qu’une suite croissante et majorée converge. **La suite $(u_n)$ est donc convergente.**

### Q3

> [!INDICATION]
> Nommez la limite de la suite et cherchez une équation qu’elle doit vérifier en utilisant la continuité de $f$.

> [!INDICATION]
> Situez cette limite dans l’intervalle où la partie A établit l’unicité du zéro de $g$.

#### Solution

Soit $\ell$ la limite. Tous les termes étant compris entre 4 et 10, on a $\ell\in[4\,;10]$. La suite décalée $(u_{n+1})$ tend elle aussi vers $\ell$. D’autre part, la continuité de $f$ en $\ell$ permet de calculer la limite du membre droit de la relation de récurrence.

$$
\lim_{n\to+\infty} f(u_n)=f(\ell).
$$

Le passage à la limite dans $u_{n+1}=f(u_n)$ donne alors

$$
\ell=f(\ell).
$$

On a donc $g(\ell)=0$. Comme $\ell$ appartient à l’intervalle où cette équation a une unique solution, **la limite de $(u_n)$ est $\alpha$.**

> [!METHODE]
> Pour une suite définie par itération, établissez d’abord la convergence. La continuité transforme ensuite la relation de récurrence en une équation vérifiée par la limite.

## Exercice 2 — Partie C

La boucle met à jour un terme de la suite et son rang. Il faut suivre le sens de la comparaison au moment du test et au moment de la sortie.

### Q1

> [!INDICATION]
> Identifiez la valeur représentée par `u` pour un compteur `n` donné. Écrivez la négation de la condition de boucle.

#### Solution

Avant le premier test, `n` vaut 0 et `u` contient $u_0$. À chaque itération, `u = f(u)` calcule le terme suivant et `n = n + 1` met le rang à jour. Après $n$ itérations, `u` contient donc $u_n$.

Le test `u < a` laisse la boucle se poursuivre pour les termes strictement inférieurs au seuil $a$. Elle sort au premier rang où le terme vaut au moins $a$.

**Le rang 11 est le premier rang où $u_n$ atteint ou dépasse $8{,}499$.** En particulier, on a $u_{10}<8{,}499$ et $u_{11}\ge 8{,}499$.

### Q2

> [!INDICATION]
> Reliez la croissance de la suite à la position de chacun de ses termes par rapport à la limite. Comparez celle-ci au seuil demandé.

#### Solution

Chaque terme de $(u_n)$ est inférieur ou égal à $\alpha$. En effet, si un terme dépassait $\alpha$, il minorerait tous les suivants par croissance et donc aussi leur limite.

Or $\alpha\le 8{,}5$ et le seuil vaut $8{,}6$. Pour tout $n$,

$$
u_n<8{,}6.
$$

La condition du `while` reste donc vérifiée à chaque test. **La boucle se poursuit indéfiniment et aucune valeur n’est renvoyée.**

## Exercice 3

Le repère est orthonormal. On peut donc calculer les normes et les produits scalaires à partir des coordonnées. Pour établir un projeté orthogonal, il faut vérifier à la fois l’appartenance au support et la perpendicularité.

### Q1.a

> [!INDICATION]
> Formez deux vecteurs issus de $A$ et comparez leurs coordonnées pour tester la colinéarité.

#### Solution

On calcule les coordonnées de chaque vecteur en retranchant celles de l’origine à celles de l’extrémité.

$$
\begin{aligned}
\overrightarrow{AB}&=\begin{pmatrix}1-(-1)\\-6-1\\-1-1\end{pmatrix}\\
&=\begin{pmatrix}2\\-7\\-2\end{pmatrix}.
\end{aligned}
$$

$$
\begin{aligned}
\overrightarrow{AC}&=\begin{pmatrix}-5-(-1)\\2-1\\3-1\end{pmatrix}\\
&=\begin{pmatrix}-4\\1\\2\end{pmatrix}.
\end{aligned}
$$

Pour obtenir $\overrightarrow{AC}$ à partir de $\overrightarrow{AB}$, la première coordonnée impose un facteur $-2$. La deuxième coordonnée de $-2\overrightarrow{AB}$ vaut 14, alors que celle de $\overrightarrow{AC}$ vaut 1.

Les vecteurs sont donc non colinéaires. **Les points $A$, $B$ et $C$ ne sont pas alignés.**

### Q1.b

> [!INDICATION]
> Testez l’orthogonalité de $\vec n$ à deux directions non colinéaires du plan.

#### Solution

Dans un repère orthonormal, le produit scalaire est la somme des produits des coordonnées correspondantes. Avec le vecteur $\vec n$ de l’énoncé, on obtient

$$
\begin{aligned}
\vec n\cdot\overrightarrow{AB}&=6\times 2+(-2)\times(-7)+13\times(-2)\\
&=0.
\end{aligned}
$$

$$
\begin{aligned}
\vec n\cdot\overrightarrow{AC}&=6\times(-4)+(-2)\times 1+13\times 2\\
&=0.
\end{aligned}
$$

Les deux directions sont non colinéaires d’après la Q1.a. Puisque $\vec n$ est non nul et orthogonal à chacune, **$\vec n$ est normal au plan $(ABC)$.**

### Q1.c

> [!INDICATION]
> Utilisez les coordonnées du vecteur normal pour les coefficients de l’équation. Déterminez la constante avec un point du plan.

#### Solution

Si un plan a pour vecteur normal un vecteur de coordonnées $(a\,;b\,;c)$, il admet une équation de la forme $ax+by+cz+d=0$. Ici, on peut écrire l’équation sous la forme $6x-2y+13z+k=0$. Puisque $A$ appartient au plan, ses coordonnées vérifient cette équation.

$$
6(-1)-2(1)+13(1)+k=0.
$$

Cela donne $k=-5$. Une équation cartésienne du plan $(ABC)$ est donc

$$
\boxed{6x-2y+13z-5=0}.
$$

### Q2

> [!INDICATION]
> Lisez un vecteur normal à $(P)$ dans son équation et calculez son produit scalaire avec $\vec n$.

#### Solution

Dans l’équation de $(P)$, les coefficients des inconnues donnent le vecteur normal $\vec m$ de coordonnées $(8\,;-2\,;-4)$. Le produit scalaire des deux vecteurs normaux vaut

$$
\begin{aligned}
\vec n\cdot\vec m&=6\times 8+(-2)\times(-2)+13\times(-4)\\
&=48+4-52\\
&=0.
\end{aligned}
$$

D’après le critère donné dans l’énoncé, **$(ABC)$ et $(P)$ sont perpendiculaires.**

### Q3

> [!INDICATION]
> Exprimez les trois coordonnées d’un point de $(d)$ à l’aide de $t$, puis imposez l’équation du plan.

> [!INDICATION]
> Pour prouver l’unicité du point, déterminez le nombre de valeurs du paramètre qui satisfont l’équation obtenue.

#### Solution

Écrivons les coordonnées d’un point de $(d)$ comme $(-4+t\,;-11+6t\,;2-t)$, avec $t\in\mathbb R$. Ce point appartient au plan $(ABC)$ exactement lorsque ses coordonnées satisfont l’équation trouvée en Q1.c.

$$
6(-4+t)-2(-11+6t)+13(2-t)-5=0.
$$

Les termes constants donnent 19 et le coefficient de $t$ vaut $-19$. On obtient l’équation équivalente

$$
19-19t=0.
$$

Comme le coefficient de $t$ est non nul, cette équation admet l’unique solution $t=1$. Les coordonnées deviennent alors $(-3\,;-5\,;1)$. **Le point $E(-3\,;-5\,;1)$ est l’unique point d’intersection de $(d)$ et de $(ABC)$.**

### Q4.a

> [!INDICATION]
> Cherchez le paramètre correspondant à $H$. Vérifiez ensuite l’orthogonalité de $\overrightarrow{AH}$ à un vecteur directeur de $(d)$.

#### Solution

Pour $t=2$, la représentation paramétrique donne le point de coordonnées $(-2\,;1\,;0)$. Ainsi $H\in(d)$.

Les coefficients du paramètre donnent les coordonnées $(1\,;6\,;-1)$ d’un vecteur directeur $\vec v$. Le vecteur $\overrightarrow{AH}$ a pour coordonnées $(-1\,;0\,;-1)$. On calcule

$$
\begin{aligned}
\overrightarrow{AH}\cdot\vec v&=(-1)\times 1+0\times 6+(-1)\times(-1)\\
&=0.
\end{aligned}
$$

La droite $(AH)$ est donc perpendiculaire à $(d)$ et la rencontre en $H$. **$H$ est le projeté orthogonal de $A$ sur $(d)$.**

### Q4.b

> [!INDICATION]
> Quel point de la droite réalise la distance minimale à $A$ ? Calculez la norme du vecteur correspondant.

#### Solution

Soit $M$ un point de la droite distinct de $H$. Le triangle $AHM$ est rectangle en $H$. Le théorème de Pythagore donne $AM^2=AH^2+HM^2$, d’où $AM>AH$.

La distance de $A$ à $(d)$ est donc $AH$.

$$
\begin{aligned}
AH&=\sqrt{(-1)^2+0^2+(-1)^2}\\
&=\sqrt 2.
\end{aligned}
$$

**La distance vaut $\sqrt 2$ unités de longueur.**

### Q4.c

> [!INDICATION]
> Repérez deux côtés perpendiculaires du triangle et calculez la longueur qu’il vous manque.

#### Solution

$E$ et $H$ sont deux points distincts de $(d)$. On a donc $(HE)=(d)$.

Comme $(AH)$ est perpendiculaire à cette droite, **le triangle $AHE$ est rectangle en $H$.**

On connaît déjà $AH$. Le vecteur $\overrightarrow{HE}$ a pour coordonnées $(-1\,;-6\,;1)$, donc

$$
\begin{aligned}
HE&=\sqrt{(-1)^2+(-6)^2+1^2}\\
&=\sqrt{38}.
\end{aligned}
$$

En prenant $HE$ comme base, la hauteur correspondante est $AH$. L’aire est

$$
\begin{aligned}
\mathcal A_{AHE}&=\frac{HE\times AH}{2}\\
&=\frac{\sqrt{38}\sqrt 2}{2}\\
&=\sqrt{19}.
\end{aligned}
$$

**L’aire vaut $\sqrt{19}$ unités d’aire.**

## Exercice 4

Chaque affirmation se traite indépendamment. La conclusion doit suivre le calcul ou le théorème qui permet de décider.

### Q1

> [!INDICATION]
> Calculez les deux premières dérivées, puis factorisez la dérivée seconde pour étudier son signe.

#### Solution

On dérive le produit de $x$ et de $e^{x^2}$. Par dérivation de l’exponentielle composée, la dérivée de $e^{x^2}$ vaut $2xe^{x^2}$. On obtient

$$
\begin{aligned}
f'(x)&=e^{x^2}+x\bigl(2xe^{x^2}\bigr)\\
&=(1+2x^2)e^{x^2}.
\end{aligned}
$$

Une nouvelle dérivation du produit donne

$$
\begin{aligned}
f''(x)&=4xe^{x^2}+(1+2x^2)2xe^{x^2}\\
&=2x(3+2x^2)e^{x^2}.
\end{aligned}
$$

Les facteurs $3+2x^2$ et $e^{x^2}$ sont strictement positifs. Sur $]-\infty\,;0]$, le facteur $2x$ est négatif ou nul. La dérivée seconde est donc négative ou nulle sur cet intervalle, ce qui établit la concavité. **L’affirmation 1 est vraie.**

### Q2

> [!INDICATION]
> Constituez les groupes numérotés dans l’ordre et notez après chaque choix le nombre de rapaces encore disponibles.

#### Solution

On choisit d’abord un ensemble de 8 rapaces parmi 24 pour le groupe 1. Ce choix donne $\binom{24}{8}$ possibilités. Pour le groupe 2, on choisit un ensemble de 8 rapaces parmi les 16 restants, soit $\binom{16}{8}$ possibilités pour chaque choix du premier groupe. Les 8 rapaces restants forment alors le groupe 3.

Chaque paire de choix donne exactement une répartition dans les groupes numérotés. En multipliant les nombres de possibilités, on obtient

$$
\begin{aligned}
N&=\binom{24}{8}\binom{16}{8}\\
&=\frac{24!}{8!\,16!}\times\frac{16!}{8!\,8!}\\
&=\frac{24!}{(8!)^3}.
\end{aligned}
$$

**L’affirmation 2 est vraie.**

### Q3

> [!INDICATION]
> Dérivez $g$ et remplacez la dérivée de $f$ par l’expression fournie par son équation différentielle.

#### Solution

Dériver $g=f-1$ donne la même dérivée que celle de $f$, puisque 1 est constant. Comme $f$ est solution de l’équation différentielle donnée, pour tout réel $x$,

$$
\begin{aligned}
g'(x)&=f'(x)\\
&=-f(x)+1\\
&=-\bigl(f(x)-1\bigr)\\
&=-g(x).
\end{aligned}
$$

**L’affirmation 3 est vraie.**

### Q4

> [!INDICATION]
> Encadrez le numérateur uniformément, puis divisez l’encadrement par $n$.

#### Solution

Le sinus est compris entre $-1$ et 1. Puisque $n>0$, la division par $n$ conserve le sens des inégalités.

$$
\begin{aligned}
-\frac1n &\le u_n\\
u_n &\le \frac1n.
\end{aligned}
$$

Les deux suites qui encadrent $(u_n)$ tendent vers 0. Le théorème des gendarmes donne donc

$$
\boxed{\lim_{n\to+\infty}u_n=0}.
$$

**L’affirmation 4 est fausse.**

### Q5

> [!INDICATION]
> Égalisez les deux ordonnées pour trouver où les courbes se rejoignent.

> [!INDICATION]
> Sur l’intervalle délimité par ces intersections, comparez les deux fonctions. Intégrez l’écart vertical en utilisant sa forme développée.

#### Solution

On note $p(x)=-x^2+4x+1$ l’ordonnée de la parabole et $\ell(x)=x+1$ celle de la droite. Leur différence vaut

$$
\begin{aligned}
p(x)-\ell(x)&=-x^2+3x\\
&=x(3-x).
\end{aligned}
$$

Elle s’annule pour $x=0$ et $x=3$, les abscisses des deux intersections. Sur la figure de la page 7, le domaine grisé est compris entre les deux courbes sur cet intervalle. Pour $x\in[0\,;3]$, les deux facteurs de $x(3-x)$ sont positifs ou nuls. La parabole est donc la courbe du haut et la droite celle du bas.

Dans le repère du dessin, l’aire entre les courbes s’obtient en intégrant l’écart vertical $p(x)-\ell(x)$ sur $[0\,;3]$.

$$
\begin{aligned}
\mathcal A&=\int_0^3(-x^2+3x)\,\mathrm dx\\
&=\left[-\frac{x^3}{3}+\frac{3x^2}{2}\right]_0^3\\
&=-9+\frac{27}{2}\\
&=\frac{9}{2}.
\end{aligned}
$$

L’aire vaut **$4{,}5$ unités d’aire**. **L’affirmation 5 est fausse.**

> [!METHODE]
> Pour calculer une aire entre deux courbes, déterminez les bornes et le signe de l’écart avant d’intégrer. Sur un intervalle où les courbes échangent leurs positions, calculez les aires de part et d’autre du croisement puis additionnez-les.

## Bilan

- **Probabilités.** Fixez le groupe de référence avant de conditionner. Pour un seuil binomial, traduisez l’événement en un ensemble de valeurs entières de la variable. Pour appliquer Bienaymé-Tchebychev, mesurez l’écart à l’espérance et identifiez les bornes incluses dans l’événement complémentaire.
- **Suites.** Pour réutiliser la croissance d’une fonction dans une récurrence, vérifiez que les termes restent sur l’intervalle étudié. Un passage à la limite exploite ensuite la continuité et l’unicité du point fixe.
- **Géométrie.** Le produit scalaire sert à vérifier une direction normale et la perpendicularité. Pour un projeté orthogonal, une vérification de coordonnées établit en plus que le pied appartient à la droite.
- **Analyse.** Le signe de la dérivée seconde donne la concavité. L’encadrement d’un numérateur borné permet de prouver la convergence de son quotient par $n$. Pour une aire, les intersections et la position relative des courbes fixent l’intégrande et les bornes.
