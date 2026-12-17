# Bac général Terminale — Mathématiques (spécialité) — Asie, jour 1 2025 · Corrigé guidé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | GPT-6.2 Sol | max · standard | non renseignée | — |
| Révision | GPT-6.3 Astra | max · standard | 12/12/2026 | [voir le diff](https://github.com/knoel99/corriges-concours/commit/2aa70159daf01fb08702bb3b84ee016f1f7eda95#diff-8b75359a2da0827a42deac53b9227843cb7876cf230a0b1cf7e7771d59b908a5) |

## Présentation du sujet

L’épreuve dure quatre heures et a pour coefficient 16. Ses quatre exercices indépendants sont obligatoires et valent chacun cinq points. La calculatrice est autorisée en mode examen actif ou sans mémoire, de type collège.

- **Exercice 1**. Cinq affirmations à vérifier à l’aide des coordonnées, du produit scalaire et d’une représentation paramétrique.
- **Exercice 2**. Un arbre pondéré pour croiser les résultats de deux tests, puis une loi binomiale pour étudier les résultats dans un lot. La dernière question demande de transformer une borne de probabilité en condition sur la taille du lot.
- **Exercice 3**. Une suite récurrente décrit la quantité relevée après chaque prise. Une seconde suite décrit la moyenne de ces relevés et permet d’interpréter une boucle Python.
- **Exercice 4**. L’étude d’une fonction relie les limites, la dérivée, une primitive et la dérivée seconde à des propriétés de sa courbe.

Un repère de temps est de consacrer environ 55 minutes à chaque exercice et de garder une vingtaine de minutes pour la relecture. On peut commencer par les calculs de coordonnées, les premières questions sur l’arbre ou le calcul de $u_2$. Dans les questions à seuil, écrire d’abord l’évènement ou l’inéquation et préciser si la borne est incluse.

## Exercice 1 — Géométrie dans l’espace

**Rappel de cours.** Les coordonnées de $\overrightarrow{AB}$ s’obtiennent en retranchant celles de $A$ à celles de $B$. Deux vecteurs non colinéaires donnent deux directions d’un plan. Un vecteur normal non nul est orthogonal à chacune de ces directions.

### Q1

> [!INDICATION]
> Les trois points définissent-ils un plan pour tout $\alpha$ ? Si oui, le vecteur proposé est-il orthogonal à ce plan ?

> [!INDICATION]
> Prenez les vecteurs $\overrightarrow{AB}$ et $\overrightarrow{AC}$. Comparez leurs deuxièmes coordonnées, puis calculez le produit scalaire de $\vec{\jmath}$ avec chacun d’eux.

#### Solution

Pour étudier les directions issues de $A$, on calcule

$$\overrightarrow{AB}=\begin{pmatrix}1\\0\\0\end{pmatrix}$$

$$\overrightarrow{AC}=\begin{pmatrix}\alpha-1\\2\\\alpha\end{pmatrix}$$

Le vecteur $\overrightarrow{AB}$ est non nul et tous ses multiples ont une deuxième coordonnée nulle. Or celle de $\overrightarrow{AC}$ vaut toujours $2$. Les deux vecteurs sont donc non colinéaires pour tout $\alpha$, et le plan $(ABC)$ est bien défini.

Le produit scalaire avec $\vec{\jmath}$ donne la deuxième coordonnée du vecteur testé. En particulier,

$$\vec{\jmath}\cdot\overrightarrow{AC}=2$$

Cette direction du plan n’est pas orthogonale à $\vec{\jmath}$. **L’affirmation 1 est fausse.**

### Q2

> [!INDICATION]
> Lisez un vecteur directeur de $d$ dans les coefficients de $t$, puis traduisez le parallélisme par une colinéarité.

> [!INDICATION]
> Dans l’égalité entre les vecteurs, commencez par la coordonnée qui ne dépend pas de $\alpha$.

#### Solution

La représentation paramétrique de $d$ donne le vecteur directeur

$$\vec v=\begin{pmatrix}1\\2\\-1\end{pmatrix}$$

Le vecteur $\overrightarrow{AC}$ est non nul puisque sa deuxième coordonnée vaut $2$. Si $(AC)$ et $d$ étaient parallèles, on aurait $\overrightarrow{AC}=\lambda\vec v$ pour un réel $\lambda$. La deuxième coordonnée donne $2=2\lambda$, donc $\lambda=1$. La première impose alors $\alpha-1=1$, soit $\alpha=2$. La troisième impose $\alpha=-1$.

Aucun réel $\alpha$ ne satisfait ces deux conditions. **L’affirmation 2 est fausse.**

### Q3

> [!INDICATION]
> Repérez le sommet de l’angle et écrivez les deux vecteurs qui en partent.

> [!INDICATION]
> Reliez le cosinus de l’angle au produit scalaire et aux normes de ces deux vecteurs.

#### Solution

Le sommet de $\widehat{OAB}$ est $A$. On utilise donc $\overrightarrow{AO}$ et $\overrightarrow{AB}$. Leurs coordonnées donnent

$$\overrightarrow{AO}=\begin{pmatrix}-1\\-1\\0\end{pmatrix}$$

$$\overrightarrow{AO}\cdot\overrightarrow{AB}=-1$$

$$\lVert\overrightarrow{AO}\rVert=\sqrt{2}$$

$$\lVert\overrightarrow{AB}\rVert=1$$

En divisant le produit scalaire par le produit des normes, on trouve

$$\cos\bigl(\widehat{OAB}\bigr)=-\frac{\sqrt{2}}{2}$$

Entre $0^\circ$ et $180^\circ$, ce cosinus correspond à $135^\circ$. **L’affirmation 3 est vraie.**

> [!METHODE]
> La lettre centrale désigne le sommet. Placez l’origine des deux vecteurs à ce sommet pour obtenir le signe correct du cosinus.

### Q4

> [!INDICATION]
> Vérifiez d’abord si les trois coordonnées de $H$ correspondent à une même valeur du paramètre $t$.

#### Solution

Le projeté sur $d$ doit appartenir à $d$. Avec l’abscisse de $H$, l’équation $1+t=1$ impose $t=0$. À ce paramètre, on obtient le point $(1,0,0)$. L’ordonnée de $H$ vaut $2$, donc $H\notin d$. **L’affirmation 4 est fausse.**

Pour construire le projeté, on peut prendre un point $M(t)$ de $d$ et imposer que $\overrightarrow{AM(t)}$ soit orthogonal au vecteur directeur $\vec v$. On obtient

$$\overrightarrow{AM(t)}\cdot\vec v=6t-2$$

L’annulation de ce produit donne $t=\frac13$. Le projeté a pour coordonnées $\left(\frac43,\frac23,-\frac13\right)$.

### Q5

> [!INDICATION]
> Écrivez la condition d’appartenance à la sphère pour le point de paramètre $t$.

> [!INDICATION]
> Utilisez le carré de la distance à $O$, puis cherchez un facteur commun après développement.

#### Solution

Soit $M(t)$ de coordonnées $(1+t,2t,-t)$. Comme la distance est positive ou nulle, $OM=1$ équivaut à $OM^2=1$. Dans le repère orthonormé,

$$OM(t)^2=(1+t)^2+(2t)^2+(-t)^2$$

En développant, le terme constant vaut $1$. La condition d’appartenance à la sphère devient

$$6t^2+2t=0$$

$$2t(3t+1)=0$$

Le produit est nul pour $t=0$ ou $t=-\frac13$. Cela donne les points $(1,0,0)$ et $\left(\frac23,-\frac23,\frac13\right)$, qui ont des abscisses différentes. **L’affirmation 5 est vraie.**

## Exercice 2 · Partie A — Tests de conformité

**Rappel de cours.** Pour $P(A)>0$, la probabilité conditionnelle $P_A(B)$ mesure la part de $B$ parmi les issues de $A$. Un chemin de l’arbre correspond à une intersection, de probabilité $P(A)P_A(B)$. Les probabilités des branches qui partent d’un même nœud s’additionnent à $1$.

### Q1

> [!INDICATION]
> Repérez quelle donnée concerne toute la production et quelle donnée concerne seulement les jouets ayant réussi le test de fabrication.

#### Solution

Le premier pourcentage a pour référence tous les jouets produits. Il donne

$$\boxed{P(F)=0{,}95}$$

Le deuxième pourcentage a pour référence les jouets qui ont réussi le test de fabrication. Il donne

$$\boxed{P_F(S)=0{,}98}$$

### Q2

> [!INDICATION]
> **a)** Faites apparaître la fabrication au premier niveau, puis la sécurité au second. Pour chaque nœud, complétez le poids connu en utilisant le complément à $1$.

> [!INDICATION]
> **b)** Suivez le chemin sur lequel les deux tests échouent. Exprimez la probabilité de ce chemin comme un produit de deux poids.

#### Solution

**a)** Au premier nœud, $P(\overline F)=1-0{,}95$. Sous $F$, la branche vers $\overline S$ porte $P_F(\overline S)=1-0{,}98$. Sous $\overline F$, on note $p=P_{\overline F}(\overline S)$. Le poids de l’autre branche de ce nœud vaut $1-p$.

```text
Racine
|-- 0,95 --> F
|   |-- 0,98 --> S
|   \-- 0,02 --> non S
\-- 0,05 --> non F
    |-- 1 - p --> S
    \-- p -----> non S
```

Le dernier chemin correspond à l’évènement $\overline F\cap\overline S$, de probabilité $0{,}01$ d’après l’énoncé.

**b)** La probabilité du dernier chemin est le produit des poids de ses deux branches.

$$P(\overline F\cap\overline S)=P(\overline F)P_{\overline F}(\overline S)$$

On divise par $P(\overline F)$, qui est non nulle.

$$P_{\overline F}(\overline S)=\frac{0{,}01}{0{,}05}$$

$$\boxed{P_{\overline F}(\overline S)=0{,}2}$$

Le poids de la branche de $\overline F$ vers $S$ vaut donc $0{,}8$.

> [!PIEGE]
> Le $1\,\%$ concerne tous les jouets. Pour obtenir une probabilité au sein du groupe qui échoue au test de fabrication, il faut diviser par la proportion de ce groupe.

### Q3

> [!INDICATION]
> Identifiez le chemin qui correspond à une réussite aux deux tests.

#### Solution

Le jouet doit passer par $F$ au premier niveau et par $S$ au second. La probabilité est le produit des poids rencontrés sur ce chemin.

$$P(F\cap S)=P(F)P_F(S)$$

$$P(F\cap S)=0{,}95\times0{,}98$$

$$\boxed{P(F\cap S)=0{,}931}$$

### Q4

> [!INDICATION]
> Recensez toutes les feuilles qui correspondent à une réussite au test de sécurité. Que pouvez-vous dire de l’intersection des deux chemins associés ?

#### Solution

Un jouet qui réussit le test de sécurité a soit réussi, soit échoué au test de fabrication. Les deux chemins aboutissant à $S$ sont disjoints, donc leurs probabilités s’ajoutent.

$$P(S)=P(F)P_F(S)+P(\overline F)P_{\overline F}(S)$$

Le premier terme vaut $0{,}931$ d’après Q3. Le second est obtenu avec la branche de $\overline F$ vers $S$.

$$P(S)=0{,}931+0{,}05\times0{,}8$$

$$P(S)=0{,}971$$

**L’arrondi au centième est $0{,}97$.**

### Q5

> [!INDICATION]
> Réduisez la population de référence aux jouets qui ont réussi le test de sécurité, puis repérez la part de ce groupe qui vérifie aussi $F$.

#### Solution

La condition porte sur $S$. Au numérateur, on compte la proportion de jouets qui satisfont à la fois $S$ et $F$. Au dénominateur, on prend la proportion de tous les jouets qui satisfont $S$.

$$P_S(F)=\frac{P(F\cap S)}{P(S)}$$

$$P_S(F)=\frac{0{,}931}{0{,}971}$$

Le quotient vaut environ $0{,}9588$. **La probabilité demandée vaut $0{,}96$ au centième.**

> [!METHODE]
> Dans une question formulée « sachant que », repérez d’abord l’évènement qui suit ces mots. Sa probabilité est le dénominateur. Gardez la valeur exacte de ce dénominateur jusqu’au dernier calcul.

## Exercice 2 · Partie B — Loi binomiale

**Rappel de cours.** Le nombre de succès sur $n$ épreuves de Bernoulli indépendantes de même probabilité de succès $p$ suit la loi binomiale $\mathcal B(n,p)$. L’inégalité de Bienaymé-Tchebychev utilise la variance pour majorer la probabilité que l’écart à l’espérance atteigne ou dépasse un seuil donné.

### Q1

> [!INDICATION]
> Écrivez l’espérance et la variance d’une loi binomiale en fonction de ses deux paramètres, puis utilisez la probabilité de réussite du test de fabrication.

#### Solution

Pour $\mathcal B(n,p)$, la formule de l’espérance est $E(S_n)=np$. Avec $p=0{,}95$, on obtient

$$\boxed{E(S_n)=0{,}95n}$$

La formule de la variance est $V(S_n)=np(1-p)$. La probabilité d’un échec étant $0{,}05$, on a

$$V(S_n)=n\times0{,}95\times0{,}05$$

$$\boxed{V(S_n)=0{,}0475n}$$

### Q2

> [!INDICATION]
> **a)** Utilisez la formule binomiale pour un nombre fixé de succès. Comptez aussi les échecs dans le lot.

> [!INDICATION]
> **b)** Convertissez le pourcentage demandé en un nombre de jouets. Repérez le premier entier inclus dans le calcul de la probabilité.

#### Solution

**a)** Un résultat avec exactement $145$ réussites comporte $5$ échecs. Le coefficient binomial compte les choix des positions des réussites. Par indépendance des tirages,

$$P(S_{150}=145)=\binom{150}{145}(0{,}95)^{145}(0{,}05)^5$$

$$\boxed{P(S_{150}=145)\approx0{,}109}$$

Dans le modèle de prélèvement, un lot de $150$ jouets a donc environ **$10{,}9\,\%$ de chances de compter exactement $145$ réussites** au test de fabrication.

**b)** La proportion de succès est $\frac{S_{150}}{150}$. Exiger qu’elle vaille au moins $0{,}94$ revient à demander au moins $150\times0{,}94$ réussites. Ce produit vaut $141$, un entier qui doit être inclus. On somme les probabilités correspondantes.

$$P(S_{150}\ge141)=\sum_{k=141}^{150}\binom{150}{k}(0{,}95)^k(0{,}05)^{150-k}$$

Si la calculatrice donne une probabilité cumulée jusqu’à un entier, on peut utiliser

$$P(S_{150}\ge141)=1-P(S_{150}\le140)$$

$$\boxed{P(S_{150}\ge141)\approx0{,}781}$$

### Q3

> [!INDICATION]
> **a)** Pour passer du nombre de réussites à leur proportion, multipliez la variable aléatoire par une constante. Quel effet cette multiplication a-t-elle sur l’espérance et la variance ?

> [!INDICATION]
> **b)** Comparez les deux bornes de l’intervalle à l’espérance. Écrivez ensuite l’évènement contraire en termes de distance à l’espérance.

> [!INDICATION]
> **b)** Appliquez Bienaymé-Tchebychev à cet évènement contraire et cherchez une condition sur $n$ pour que le majorant soit assez petit.

#### Solution

**a)** On multiplie $S_n$ par $\frac1n$. L’espérance est multipliée par ce facteur.

$$E(F_n)=\frac{E(S_n)}{n}$$

$$\boxed{E(F_n)=0{,}95}$$

La variance est multipliée par le carré du facteur, car c’est une moyenne de carrés d’écarts à l’espérance.

$$V(F_n)=\frac{V(S_n)}{n^2}$$

$$\boxed{V(F_n)=\frac{0{,}0475}{n}}$$

**b)** Les bornes $0{,}93$ et $0{,}97$ sont à distance $0{,}02$ de l’espérance $0{,}95$. L’évènement $I$ exige que l’écart soit strictement inférieur à cette distance. Son contraire est donc

$$\overline I=\bigl\{\lvert F_n-0{,}95\rvert\ge0{,}02\bigr\}$$

Par l’inégalité de Bienaymé-Tchebychev,

$$P(\overline I)\le\frac{V(F_n)}{(0{,}02)^2}$$

On obtient la minoration

$$P(I)\ge1-\frac{0{,}0475}{n(0{,}02)^2}$$

Pour garantir $P(I)\ge0{,}96$, il suffit que la fraction soit inférieure ou égale à $1-0{,}96$, soit $0{,}04$. Tous les facteurs par lesquels on multiplie ou divise sont positifs. On obtient

$$n\ge\frac{0{,}0475}{(0{,}02)^2\times0{,}04}$$

Le membre de droite vaut $2\,968{,}75$. Le premier entier qui satisfait cette condition est $2\,969$. **À partir de $2\,969$ jouets, la probabilité de $I$ est d’au moins $0{,}96$ d’après cette borne.**

> [!PIEGE]
> Les fréquences égales à $0{,}93$ ou à $0{,}97$ sont exclues de $I$. Elles correspondent bien à l’égalité dans le signe $\ge$ de l’évènement contraire.

## Exercice 3 · Partie A — Quantité après une prise

**Rappel de cours.** Pour une preuve par récurrence, on vérifie le premier rang, puis on démontre que la propriété à un rang quelconque entraîne celle au rang suivant. Les puissances d’une raison comprise strictement entre $0$ et $1$ tendent vers $0$.

### Q1

> [!INDICATION]
> Appliquez la relation de récurrence au rang de la première prise.

#### Solution

On part de $u_1=2$. Le modèle fait intervenir la quantité restante avant la deuxième prise et la nouvelle dose. Il donne

$$u_2=2+0{,}8u_1$$

$$u_2=2+0{,}8\times2$$

$$\boxed{u_2=3{,}6\ \mathrm{mL}}$$

### Q2

> [!INDICATION]
> Vérifiez l’expression proposée au rang $1$, puis injectez-la au rang $n$ dans la formule donnant $u_{n+1}$.

> [!INDICATION]
> Dans le calcul de $u_{n+1}$, traitez séparément les termes constants et le terme qui contient une puissance.

#### Solution

Au rang $1$, la formule annoncée donne

$$10-8(0{,}8)^0=2$$

Cette valeur est bien $u_1$. Pour l’hérédité, supposons $u_n=10-8(0{,}8)^{n-1}$ à un rang $n\ge1$. En substituant dans la relation de récurrence,

$$u_{n+1}=2+0{,}8\bigl(10-8(0{,}8)^{n-1}\bigr)$$

La partie constante vaut $2+0{,}8\times10$, soit $10$. La multiplication de la puissance par $0{,}8$ augmente son exposant d’une unité. Ainsi,

$$u_{n+1}=10-8(0{,}8)^n$$

C’est l’expression voulue au rang $n+1$. Par récurrence, pour tout $n\ge1$,

$$\boxed{u_n=10-8(0{,}8)^{n-1}}$$

### Q3

> [!INDICATION]
> Dans la formule de Q2, identifiez le seul terme qui dépend de $n$. Que devient sa puissance lorsque $n$ grandit ?

#### Solution

La raison $0{,}8$ appartient à $]0,1[$, donc $(0{,}8)^{n-1}$ tend vers $0$. En multipliant par $-8$ puis en ajoutant $10$, on obtient

$$\boxed{\lim_{n\to+\infty}u_n=10}$$

Cela signifie que **la quantité présente immédiatement après une prise se rapproche de $10\ \mathrm{mL}$** quand le nombre de prises augmente.

### Q4

> [!INDICATION]
> Étudiez le signe de $u_N-10$ pour un rang fini quelconque.

#### Solution

D’après la formule explicite,

$$u_N-10=-8(0{,}8)^{N-1}$$

La puissance reste strictement positive à chaque rang $N\ge1$. Cette différence est donc strictement négative. **L’inéquation $u_N\ge10$ n’a aucune solution.** Dans le modèle, la quantité mesurée après chaque prise est strictement inférieure à $10\ \mathrm{mL}$.

> [!METHODE]
> Pour décider si un seuil égal à la limite est atteint, examinez le signe de la différence au seuil à chaque rang.

### Q5

> [!INDICATION]
> Isolez la puissance de $0{,}8$ dans l’inéquation $u_N>9$.

> [!INDICATION]
> Prenez le logarithme des deux membres strictement positifs, puis vérifiez le signe du nombre par lequel vous allez diviser.

#### Solution

En utilisant l’expression de $u_N$, dépasser $9$ revient à demander que $8(0{,}8)^{N-1}$ soit strictement inférieur à $1$. Après division par $8$,

$$(0{,}8)^{N-1}<\frac18$$

Le logarithme est strictement croissant sur $]0,+\infty[$, donc cette condition équivaut à

$$(N-1)\ln(0{,}8)<\ln(1/8)$$

La division par $\ln(0{,}8)$, un nombre négatif, inverse le sens de l’inégalité. On obtient

$$N>1+\frac{\ln(1/8)}{\ln(0{,}8)}$$

Le seuil réel vaut environ $10{,}319$. Le premier entier admissible est donc $11$ et tous les entiers suivants conviennent. **La quantité dépasse $9\ \mathrm{mL}$ dès la onzième prise.**

On peut contrôler l’encadrement directement avec la formule de Q2.

$$u_{10}\approx8{,}926\ \mathrm{mL}$$

$$u_{11}\approx9{,}141\ \mathrm{mL}$$

## Exercice 3 · Partie B — Moyenne après les prises

**Rappel de cours.** Une moyenne arithmétique est la somme des valeurs divisée par leur nombre. Pour une somme géométrique commençant à la puissance $0$, comptez les termes en incluant cette première puissance.

### Q1

> [!INDICATION]
> Identifiez les deux quantités à moyenner et reprenez la valeur calculée en partie A.

#### Solution

Les deux relevés sont $u_1$ et $u_2$, exprimés en millilitres. Leur moyenne vaut

$$S_2=\frac{u_1+u_2}{2}$$

$$S_2=\frac{2+3{,}6}{2}$$

$$\boxed{S_2=2{,}8\ \mathrm{mL}}$$

### Q2

> [!INDICATION]
> Remplacez chaque $u_k$ par son expression explicite. Regroupez les constantes d’un côté et les puissances de l’autre.

> [!INDICATION]
> Relevez le premier exposant et le dernier pour appliquer la formule de somme géométrique.

#### Solution

Chaque terme apporte une constante $10$ et une puissance de $0{,}8$ multipliée par $-8$. En regroupant les deux contributions, on a

$$\sum_{k=1}^{n}u_k=10n-8\sum_{k=0}^{n-1}(0{,}8)^k$$

La somme de droite comporte $n$ termes. En la multipliant par $1-0{,}8$, tous les termes intermédiaires se compensent. Il reste $1-(0{,}8)^n$, donc

$$\sum_{k=0}^{n-1}(0{,}8)^k=\frac{1-(0{,}8)^n}{1-0{,}8}$$

Comme le dénominateur vaut $0{,}2$, on obtient

$$\boxed{\sum_{k=1}^{n}u_k=10n-40+40(0{,}8)^n}$$

### Q3

> [!INDICATION]
> Divisez la somme trouvée en Q2 par $n$. Isolez le terme constant et étudiez le quotient qui reste.

#### Solution

$$S_n=10-\frac{40\bigl(1-(0{,}8)^n\bigr)}{n}$$

Le numérateur de la fraction tend vers $40$, puisque $(0{,}8)^n$ tend vers $0$. Le dénominateur tend vers $+\infty$. Le quotient tend ainsi vers $0$ et

$$\boxed{\lim_{n\to+\infty}S_n=10}$$

La moyenne des quantités relevées après les prises se rapproche donc elle aussi de $10\ \mathrm{mL}$.

### Q4

> [!INDICATION]
> Comparez l’expression affectée à `s` avec celle de $S_n$. À quel moment le programme vérifie-t-il si une nouvelle itération est nécessaire ?

> [!INDICATION]
> Traduisez l’arrêt de la boucle en une inégalité sur la moyenne des quantités relevées.

#### Solution

La fonction de l’énoncé s’écrit en Python

```python
def mystere(k):
    n = 1
    s = 2
    while s < k:
        n = n + 1
        s = 10 - 40 / n + (40 * 0.8 ** n) / n
    return n
```

Initialement, `n` vaut $1$ et `s` vaut $2$, valeur de $S_1$. Ensuite, chaque tour augmente le rang d’une unité et recalcule la moyenne $S_n$. Les rangs sont examinés dans l’ordre, tant que $S_n<k$. Pour $k=9$, la limite $10$ de la suite garantit qu’un rang vérifie $S_n\ge9$ et que la boucle s’arrête.

**La saisie `mystere(9)` renvoie le plus petit nombre de prises pour lequel la moyenne des quantités relevées immédiatement après chacune de ces prises atteint ou dépasse $9\ \mathrm{mL}$.**

### Q5

> [!INDICATION]
> Utilisez la croissance de la suite pour trouver le seul rang à tester parmi les dix premiers.

#### Solution

Comme la suite est croissante, sa plus grande valeur pour $1\le n\le10$ est $S_{10}$. La formule de Q3 donne

$$S_{10}=6+4(0{,}8)^{10}$$

$$S_{10}\approx6{,}4295\ \mathrm{mL}$$

Ainsi, même au rang $10$, la moyenne est strictement inférieure à $9\ \mathrm{mL}$. **La valeur renvoyée par `mystere(9)` est donc strictement supérieure à $10$.**

> [!METHODE]
> Pour obtenir le rang précis après avoir prouvé la croissance, on peut encadrer le seuil par deux termes consécutifs. Ici, $S_{39}\approx8{,}974529$ et $S_{40}\approx9{,}000133$, donc le premier rang qui convient est $40$.

## Exercice 4 — Étude d’une fonction

**Rappel de cours.** La dérivée d’une exponentielle composée $\mathrm e^u$ est $u'\mathrm e^u$. Sur un intervalle, le signe de la dérivée première donne le sens de variation. Lorsqu’une dérivée seconde existe, son signe permet d’étudier la convexité.

### Q1

> [!INDICATION]
> **a)** Identifiez la fonction à l’intérieur de l’exponentielle et dérivez la composée sur son domaine.

> [!INDICATION]
> **b)** Écrivez $f$ comme le produit de $g$ par l’inverse de $2\sqrt{x}$. Utilisez a) pour dériver le premier facteur.

#### Solution

**a)** Sur $]0,+\infty[$, la dérivée de la racine carrée vaut $\frac{1}{2\sqrt{x}}$. La règle de dérivation d’une composée donne

$$g'(x)=\mathrm e^{\sqrt{x}}\frac{1}{2\sqrt{x}}$$

$$\boxed{g'(x)=f(x)}$$

**b)** Posons $v(x)=\frac{1}{2\sqrt{x}}$ pour $x>0$. Alors $f=g v$, d’où

$$f'(x)=g'(x)v(x)+g(x)v'(x)$$

La dérivée de $x\mapsto 2\sqrt{x}$ vaut $\frac{1}{\sqrt{x}}$. La règle de dérivation de l’inverse donne

$$v'(x)=-\frac{1/\sqrt{x}}{(2\sqrt{x})^2}$$

$$v'(x)=-\frac{1}{4x\sqrt{x}}$$

Le premier produit vaut $\frac{\mathrm e^{\sqrt{x}}}{4x}$. Le second apporte le terme négatif. En réunissant les deux,

$$f'(x)=\frac{\mathrm e^{\sqrt{x}}}{4x}-\frac{\mathrm e^{\sqrt{x}}}{4x\sqrt{x}}$$

On met au même dénominateur et on factorise l’exponentielle.

$$\boxed{f'(x)=\frac{\mathrm e^{\sqrt{x}}(\sqrt{x}-1)}{4x\sqrt{x}}}$$

### Q2

> [!INDICATION]
> **a)** Étudiez séparément le numérateur et le dénominateur du quotient, en approchant $0$ du côté autorisé par le domaine.

> [!INDICATION]
> **b)** Quel type de droite est associé à une limite infinie en une abscisse finie ?

#### Solution

**a)** Quand $x$ tend vers $0^+$, $\sqrt{x}$ tend vers $0$. Par continuité de l’exponentielle, le numérateur $\mathrm e^{\sqrt{x}}$ tend vers $1$. Le dénominateur $2\sqrt{x}$ tend vers $0$ tout en restant strictement positif. Le quotient diverge donc vers $+\infty$.

$$\boxed{\lim_{x\to0^+}f(x)=+\infty}$$

**b)** Les ordonnées de la courbe deviennent arbitrairement grandes quand son abscisse approche $0$ par valeurs positives. **L’axe des ordonnées, d’équation $x=0$, est une asymptote verticale à $\mathcal C_f$.**

### Q3

> [!INDICATION]
> **a)** Posez $t=\sqrt{x}$ pour reconnaître une limite de croissance comparée.

> [!INDICATION]
> **b)** Dans la dérivée obtenue en Q1, repérez le seul facteur susceptible de changer de signe. Ajoutez au tableau les deux limites et la valeur au point critique.

> [!INDICATION]
> **c)** Comparez $2$ à la valeur au bord gauche et aux valeurs prises à grande abscisse. Quelles propriétés de $f$ donnent l’existence et l’unicité ?

#### Solution

**a)** Avec $t=\sqrt{x}$, on a

$$f(x)=\frac12\frac{\mathrm e^t}{t}$$

Quand $x$ tend vers $+\infty$, $t$ tend aussi vers $+\infty$. Par croissance comparée,

$$\lim_{t\to+\infty}\frac{\mathrm e^t}{t}=+\infty$$

En multipliant par $\frac12$, on obtient

$$\boxed{\lim_{x\to+\infty}f(x)=+\infty}$$

**b)** Pour $x>0$, $\mathrm e^{\sqrt{x}}$ et $4x\sqrt{x}$ sont strictement positifs. Le signe de $f'(x)$ est donc celui de $\sqrt{x}-1$. Comme la racine est croissante et vaut $1$ en $1$, la dérivée est négative sur $]0,1[$, nulle en $1$ et positive sur $]1,+\infty[$. En remplaçant $x$ par $1$, on trouve $f(1)=\frac{\mathrm e}{2}$.

$$
\begin{array}{c|ccccc}
x & 0^+ & & 1 & & +\infty \\
\hline
f'(x) & & - & 0 & + & \\
\hline
f(x) & +\infty & \searrow & \dfrac{\mathrm e}{2} & \nearrow & +\infty
\end{array}
$$

**La fonction décroît strictement sur $]0,1]$ et croît strictement sur $[1,+\infty[$.**

**c)** La fonction $f$ est continue sur $[1,+\infty[$ comme quotient de fonctions continues dont le dénominateur est non nul. On a $f(1)=\frac{\mathrm e}{2}$, qui vaut environ $1{,}359$. La limite en $+\infty$ assure l’existence d’un réel $b>1$ pour lequel $f(b)>2$. Le théorème des valeurs intermédiaires appliqué sur $[1,b]$ donne un antécédent de $2$. La stricte croissance sur $[1,+\infty[$ empêche deux abscisses distinctes de donner la même image. La solution $x_*$ y est donc unique.

On évalue $f$ au dixième $4{,}6$, puis au milieu entre $4{,}6$ et $4{,}7$.

$$f(4{,}6)\approx1{,}9909$$

$$f(4{,}65)\approx2{,}0033$$

Ainsi $x_*$ est supérieur à $4{,}6$ et inférieur à $4{,}65$. **Son arrondi au dixième est $4{,}6$.**

> [!METHODE]
> Pour obtenir l’arrondi à un dixième à partir d’un encadrement entre deux dixièmes successifs, testez aussi leur milieu. Le sens de variation situe la solution par rapport à ce milieu.

### Q4

> [!INDICATION]
> **a)** Réutilisez la primitive identifiée en Q1 et évaluez-la aux deux bornes.

> [!INDICATION]
> **b)** Vérifiez le signe de $f$ sur l’intervalle d’intégration pour interpréter l’intégrale comme une aire.

#### Solution

**a)** La relation $g'=f$ sur l’intervalle de définition permet de calculer directement l’intégrale.

$$I=g(2)-g(1)$$

On a $g(2)=\mathrm e^{\sqrt 2}$ et $g(1)=\mathrm e$. Par conséquent,

$$\boxed{I=\mathrm e^{\sqrt 2}-\mathrm e}$$

**b)** Pour $x$ entre $1$ et $2$, $f(x)$ est strictement positive. La courbe est donc au-dessus de l’axe des abscisses sur cet intervalle. **$I$ représente l’aire, en unités d’aire, du domaine compris entre la courbe $\mathcal C_f$, l’axe des abscisses et les droites verticales $x=1$ et $x=2$.**

### Q5

> [!INDICATION]
> **a)** Après avoir posé $X=\sqrt{x}$, écrivez le trinôme sous forme canonique pour étudier son signe.

> [!INDICATION]
> **b)** Étudiez le signe de chaque facteur de la dérivée seconde donnée dans l’énoncé, puis appliquez le critère de convexité.

#### Solution

**a)** Le changement de variable donne $x=X^2$. En complétant le carré, on obtient

$$x-3\sqrt{x}+3=X^2-3X+3$$

$$X^2-3X+3=\left(X-\frac32\right)^2+\frac34$$

La somme est strictement positive puisque le carré est positif ou nul et que la constante est positive. Ainsi, pour tout $x>0$,

$$\boxed{x-3\sqrt{x}+3>0}$$

**b)** Dans la formule de $f''(x)$, le facteur $\mathrm e^{\sqrt{x}}$ et le dénominateur $8x^2\sqrt{x}$ sont strictement positifs pour $x>0$. Le trinôme en $\sqrt{x}$ est strictement positif d’après a). On a donc

$$f''(x)>0$$

Sur $]0,+\infty[$, la dérivée $f'$ est ainsi strictement croissante, ce qui entraîne que **$f$ est convexe sur $]0,+\infty[$**.

## Bilan

- Pour vérifier une propriété dans l’espace, traduisez-la d’abord en un test sur les coordonnées. L’appartenance se teste avec un même paramètre dans les trois équations, l’orthogonalité avec un produit scalaire. Dans un repère orthonormé, le carré de la distance est la somme des carrés des écarts de coordonnées.
- Pour exploiter un arbre, attachez chaque condition au nœud où elle s’applique. Dans les questions sur des lots, convertissez les proportions en effectifs et vérifiez l’inclusion des bornes avant de cumuler les probabilités.
- Dans la partie A de l’exercice 3, le logarithme permet d’isoler le rang car il figure dans l’exposant de $0{,}8$. Quand une suite est croissante, deux termes consécutifs de part et d’autre du seuil suffisent à localiser le premier rang.
- Pour étudier une courbe, faites figurer les limites et les valeurs critiques dans le tableau. La continuité sert à établir l’existence d’un antécédent, la stricte monotonie son unicité. Revoir la dérivation des fonctions composées, le calcul d’une intégrale à partir d’une primitive et le signe d’un trinôme sous forme canonique.
