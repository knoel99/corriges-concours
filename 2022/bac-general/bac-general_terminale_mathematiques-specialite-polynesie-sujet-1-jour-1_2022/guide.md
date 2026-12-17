# Bac général Terminale — Mathématiques (spécialité) — Polynésie sujet 1, jour 1 2022 · Corrigé guidé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | GPT-6.2 Sol | max · standard | non renseignée | — |
| Révision | GPT-6.3 Astra | ultra · standard | 15/12/2026 | [voir le diff](https://github.com/knoel99/corriges-concours/commit/b015b93629f7740d3bf14e1c432e2b38dab4f66d#diff-d80ee96388897e9b120c30dab9b8a5155223c6d2c05f6a231ee8419a5ad2b649) |

## Présentation du sujet

L’épreuve dure quatre heures et propose quatre exercices indépendants. Le candidat en choisit trois. Chaque exercice est noté sur 7 points et le total est ramené sur 20. La calculatrice en mode examen ou sans mémoire est autorisée. Les deux corrigés traitent les quatre exercices.

- **Exercice 1.** Six questions à choix multiples sur le logarithme, les suites géométriques, la dérivation et un programme de recherche de seuil. Sur la copie, indiquer le numéro de chaque question et la lettre choisie. Aucune justification n’est demandée.
- **Exercice 2.** Un test de dépistage sert à étudier les probabilités conditionnelles, la loi binomiale et la probabilité d’obtenir au moins un succès.
- **Exercice 3.** Quelques termes et un script Python préparent l’étude d’une suite récurrente. L’exercice distingue l’existence de la limite, le calcul de cette limite et la recherche d’une formule explicite.
- **Exercice 4.** Le produit scalaire donne successivement un angle droit, un angle aigu et un vecteur normal. La projection orthogonale fournit la hauteur d’une pyramide.

Le calcul des premiers termes de la suite et les premiers produits scalaires offrent des points d’entrée directs. Une répartition possible est de consacrer 10 minutes au choix, 70 minutes à chaque exercice et 20 minutes à la relecture. En entraînement, chercher d’abord chaque question, puis reprendre la recherche après avoir lu une indication.

## Exercice 1 — Fonctions, suites

Le QCM alterne calculs, lectures de figures et lecture de code. Pour les questions de dérivation, repérer l’opération qui combine les fonctions, puis choisir la formule adaptée au produit ou à la composition.

### Q1

> [!INDICATION]
> Poser $u(x)=x^2+x+1$. Quelle formule relie la dérivée de $\ln(u)$ à $u$ et $u'$ ?

#### Solution

Pour $x>0$, $u(x)=x^2+x+1$ est strictement positif. On peut donc appliquer la formule

$$\bigl(\ln(u)\bigr)'=\frac{u'}{u}.$$

Comme $u'(x)=2x+1$, on trouve

$$\boxed{g'(x)=\frac{2x+1}{x^2+x+1}}.$$

**Réponse d.**

### Q2

> [!INDICATION]
> Dériver les fonctions proposées et comparer chaque dérivée à $\ln(x)$. Selon le cas, utiliser la formule du produit ou celle du quotient.

#### Solution

Posons $F(x)=x\ln(x)-x$ pour $x>0$. Pour vérifier que $F$ est une primitive de $\ln$, on calcule sa dérivée avec la formule du produit.

$$F'(x)=\ln(x)+x\frac1x-1.$$

Le terme $x\frac1x$ vaut $1$. Il se simplifie avec la dérivée de $-x$.

$$\boxed{F'(x)=\ln(x)}.$$

**Réponse c.**

### Q3

> [!INDICATION]
> Repérer la puissance dominante dans le numérateur et celle dans le dénominateur.

> [!INDICATION]
> Factoriser chaque membre de la fraction par sa puissance dominante. Comparer ensuite la raison de la puissance extraite à $1$.

#### Solution

On met $3^n$ en facteur au numérateur et $2^n$ au dénominateur.

$$a_n=\left(\frac32\right)^n\frac{3^{-n}-1}{2^{-n}+1}.$$

Les puissances $3^{-n}$ et $2^{-n}$ tendent vers $0$. Leurs raisons sont strictement comprises entre $0$ et $1$. Le quotient tend donc vers $-1$.

Comme $\frac32>1$, la puissance $\left(\frac32\right)^n$ tend vers $+\infty$. Puisque le quotient tend vers une limite strictement négative,

$$\boxed{\lim_{n\to+\infty}a_n=-\infty}.$$

**Réponse a.**

### Q4

> [!INDICATION]
> Dans le tableau, repérer où les flèches de $f'$ descendent et où elles montent. Relier cette lecture au critère de concavité ou de convexité.

#### Solution

Une fonction dérivable est concave là où sa dérivée est décroissante. Elle est convexe là où sa dérivée est croissante.

Dans le tableau de la page 3 du sujet PDF, $f'$ décroît sur $[-2\,;\,0]$ et croît sur $[0\,;\,2]$. On en déduit que $f$ est concave sur $[-2\,;\,0]$ et convexe sur $[0\,;\,2]$.

**Réponse d.**

> [!METHODE]
> Pour une question de convexité, suivre le sens des flèches dans le tableau de $f'$. Pour les variations de $f$, lire le signe de $f'$ de part et d’autre de ses zéros.

### Q5

> [!INDICATION]
> Lire la position de la courbe de $f'$ par rapport à l’axe horizontal sur chacun des intervalles proposés.

> [!INDICATION]
> Pour savoir si une abscisse correspond à un maximum, examiner le signe de $f'$ à gauche et à droite.

#### Solution

Sur le graphique de la page 3 du sujet PDF, la courbe de $f'$ est au-dessus de l’axe des abscisses sur $[0\,;\,1[$ et en dessous sur $]1\,;\,2]$. Elle coupe l’axe en $1$.

Ainsi $f$ croît sur $[0\,;\,1]$ et décroît sur $[1\,;\,2]$. **Sur $[0\,;\,2]$, $f$ admet un maximum en $1$. Réponse c.**

Sur $[2\,;\,4]$, la courbe franchit l’axe de bas en haut en $3$. La fonction $f$ décroît, puis croît, ce qui donne un minimum en $3$ sur cet intervalle.

### Q6

> [!INDICATION]
> Vérifier, dans chaque script, la valeur de départ, la condition qui maintient la boucle et les deux quantités qui doivent être mises à jour chaque mois.

#### Solution

Une hausse de $3\,\%$ multiplie le montant par $1{,}03$. La proposition a applique cette hausse et compte un mois à chaque passage dans la boucle. Après $m$ itérations, `v` contient

$$v_m=57\times(1{,}03)^m.$$

```python
def seuil():
    m = 0
    v = 57
    while v < 200:
        m = m + 1
        v = v * 1.03
    return m
```

La suite des montants est strictement croissante. Au mois $42$, la valeur est d’environ $197{,}26$ euros. Au mois $43$, elle vaut environ $203{,}18$ euros. Le programme retourne donc **43 mois**, avec un dépassement strict du seuil. **Réponse a.**

> [!PIEGE]
> Le test `v < 200` arrête aussi la boucle si $v$ vaut exactement 200. Pour une recherche de dépassement strict avec d’autres données, la condition générale de poursuite est `v <= 200`.

## Exercice 2 — Probabilités

Dans un arbre pondéré, les probabilités des branches issues d’un même nœud ont pour somme $1$. On multiplie les probabilités le long d’un chemin et on additionne les probabilités de chemins incompatibles qui réalisent le même événement.

### Q1

> [!INDICATION]
> Suivre le chemin « malade, puis test positif ». Sur la deuxième branche, utiliser le complément de la probabilité donnée pour un malade.

#### Solution

Les $20\,\%$ de tests négatifs concernent les personnes malades. Pour cette population, les deux résultats du test se complètent.

$$P_M(T)=1-P_M(\overline T).$$

$$P_M(T)=0{,}80.$$

On multiplie les probabilités des deux branches du chemin qui aboutit à $M\cap T$.

$$P(M\cap T)=P(M)P_M(T).$$

$$P(M\cap T)=0{,}07\times0{,}80.$$

$$\boxed{P(M\cap T)=0{,}056}$$

### Q2

> [!INDICATION]
> Chercher tous les chemins de l’arbre qui aboutissent à un test positif. Le calcul de la question 1 donne déjà la probabilité de l’un de ces chemins.

#### Solution

Les événements $M\cap T$ et $\overline M\cap T$ sont disjoints et leur réunion est $T$. La probabilité d’être sain vaut $0{,}93$. Sachant que la personne est saine, la probabilité d’un test positif est $0{,}01$. Le second chemin a donc pour probabilité

$$P(\overline M\cap T)=0{,}93\times0{,}01.$$

$$P(\overline M\cap T)=0{,}0093.$$

La formule des probabilités totales donne

$$P(T)=P(M\cap T)+P(\overline M\cap T).$$

$$P(T)=0{,}056+0{,}0093.$$

$$\boxed{P(T)=0{,}0653}$$

### Q3

> [!INDICATION]
> Une personne vient de recevoir un résultat. Identifier la donnée connue au moment où l’on cherche à interpréter ce résultat.

#### Solution

Dans $P_A(B)$, l’événement $A$ est celui dont on sait qu’il s’est produit, et $B$ celui dont on cherche la probabilité. Pour interpréter un résultat positif, on connaît $T$ et on s’interroge sur $M$. **La probabilité pertinente est donc $P_T(M)$.**

$P_M(T)$ répond à une autre question. Elle indique la proportion de résultats positifs parmi les personnes dont on sait qu’elles sont malades.

### Q4

> [!INDICATION]
> Restreindre la population aux personnes testées positives. Parmi elles, identifier celles que l’on doit compter au numérateur.

#### Solution

Parmi les personnes dont le test est positif, on cherche la proportion de personnes qui sont également malades. Le dénominateur est donc $P(T)$ et le numérateur est $P(M\cap T)$. Puisque $P(T)>0$,

$$P_T(M)=\frac{P(M\cap T)}{P(T)}.$$

Les questions 1 et 2 donnent

$$P_T(M)=\frac{0{,}056}{0{,}0653}.$$

Le quotient vaut environ $0{,}85758$. L’arrondi au centième est

$$\boxed{P_T(M)\approx0{,}86}.$$

### Q5.a

> [!INDICATION]
> Définir le succès compté par $X$. Examiner ce que l’hypothèse des tirages avec remise garantit pour la probabilité du succès et l’indépendance des essais.

#### Solution

Le test est une épreuve de Bernoulli dont le succès est un résultat positif. La probabilité de succès est celle calculée en Q2.

$$p=0{,}0653.$$

Le modèle des tirages avec remise assure l’indépendance des dix épreuves. La variable $X$ compte les succès obtenus, donc

$$\boxed{X\sim\mathcal B(10\,;\,0{,}0653)}.$$

### Q5.b

> [!INDICATION]
> Pour un choix fixé de deux places parmi les dix, calculer la probabilité que seuls les tests à ces places soient positifs. Compter ensuite les choix de places.

#### Solution

Par indépendance, une configuration fixée de deux succès et huit échecs a pour probabilité $p^2(1-p)^8$. Il y a $\binom{10}{2}$ configurations incompatibles, une par choix des deux places.

$$P(X=2)=\binom{10}{2}p^2(1-p)^8.$$

Le nombre de choix des deux places vaut $45$. En remplaçant $p$ par sa valeur,

$$P(X=2)=45\times0{,}0653^2\times0{,}9347^8.$$

La calculatrice donne environ $0{,}11179$. Au centième,

$$\boxed{P(X=2)\approx0{,}11}.$$

### Q6

> [!INDICATION]
> Passer par l’événement complémentaire « aucun test positif ». Sa probabilité se calcule avec une puissance.

> [!INDICATION]
> Une fois la puissance isolée, prendre le logarithme. Contrôler le signe du nombre par lequel il faudra diviser.

#### Solution

On prolonge le modèle des tirages avec remise à $n$ personnes. Un test négatif a pour probabilité $q=0{,}9347$. Par indépendance, la probabilité que les $n$ tests soient négatifs est $q^n$. Par passage au complémentaire, on cherche donc

$$1-q^n>0{,}99.$$

Cette condition équivaut à

$$q^n<0{,}01.$$

La fonction logarithme étant croissante, on obtient

$$n\ln(q)<\ln(0{,}01).$$

Comme $0<q<1$, $\ln(q)$ est négatif. Diviser par ce nombre inverse le sens de l’inégalité.

$$n>\frac{\ln(0{,}01)}{\ln(0{,}9347)}.$$

Le quotient vaut environ $68{,}19478$. Un contrôle aux entiers voisins donne une probabilité d’environ $0{,}989868$ pour 68 tests et $0{,}990529$ pour 69 tests. **Le nombre minimal de personnes à tester est 69.**

## Exercice 3 — Suites

Une définition par récurrence fournit un terme de départ et une règle de passage au terme suivant. On s’en sert ici pour examiner l’écart entre deux termes consécutifs et, une fois la convergence établie, déterminer l’équation vérifiée par la limite.

### Q1.a

> [!INDICATION]
> Appliquer la relation au terme initial, puis remplacer $u_n$ par chaque nouveau terme. Simplifier le quotient à chaque étape.

#### Solution

À partir de $u_0=1$, la première application de la formule donne

$$u_1=\frac{1}{1+1}.$$

$$\boxed{u_1=\frac12}$$

Le dénominateur du quotient suivant est $1+\frac12$, soit $\frac32$.

$$u_2=\frac{\frac12}{\frac32}.$$

$$\boxed{u_2=\frac13}$$

Au rang suivant, le dénominateur vaut $1+\frac13$, soit $\frac43$.

$$u_3=\frac{\frac13}{\frac43}.$$

$$\boxed{u_3=\frac14}$$

### Q1.b

> [!INDICATION]
> Avant le premier ajout, la variable `u` doit contenir le terme de rang zéro. Après chaque ajout, calculer le terme destiné au passage suivant dans la boucle.

#### Solution

```python
def liste(k):
    L = []
    u = 1
    for i in range(0, k + 1):
        L.append(u)
        u = u / (1 + u)
    return L
```

Au début d’une itération d’indice $i$, `u` contient $u_i$ et `L` contient les $i$ premiers termes. On ajoute $u_i$ à la liste, puis la mise à jour prépare $u_{i+1}$.

Les indices parcourus vont de $0$ à $k$ inclus, ce qui donne $k+1$ termes. En particulier, `liste(0)` renvoie `[1]`.

### Q2

> [!INDICATION]
> Mettre $u_{n+1}-u_n$ au même dénominateur. Utiliser la positivité admise dans l’énoncé pour en déterminer le signe.

#### Solution

Pour tout $n\in\mathbb N$, la relation de récurrence donne

$$u_{n+1}-u_n=\frac{u_n-u_n(1+u_n)}{1+u_n}.$$

Après simplification,

$$u_{n+1}-u_n=-\frac{u_n^2}{1+u_n}.$$

Le numérateur est strictement négatif puisque $u_n>0$, et le dénominateur est strictement positif. On a donc $u_{n+1}<u_n$ pour tout $n$. **La suite $(u_n)$ est strictement décroissante.**

### Q3

> [!INDICATION]
> Chercher un minorant commun à tous les termes, puis l’associer au résultat sur les variations.

#### Solution

Une suite décroissante et minorée converge. Ici, $0$ est un minorant puisque chaque $u_n$ est strictement positif. La décroissance établie en Q2 permet de conclure. **La suite $(u_n)$ converge.**

### Q4

> [!INDICATION]
> Noter $\ell$ la limite. Déterminer la limite de $u_{n+1}$, puis passer à la limite dans le quotient en vérifiant son dénominateur.

#### Solution

Notons $\ell$ la limite de $(u_n)$ dont l’existence a été établie en Q3. Comme tous les termes sont positifs, $\ell\geq0$. Le décalage d’un rang conserve la limite, donc $u_{n+1}$ tend également vers $\ell$.

Le dénominateur $1+u_n$ tend vers $1+\ell$, qui est strictement positif. Le quotient a alors pour limite $\frac{\ell}{1+\ell}$. La relation de récurrence impose

$$\ell=\frac{\ell}{1+\ell}.$$

On multiplie par $1+\ell$.

$$\ell(1+\ell)=\ell.$$

Après développement et simplification,

$$\ell^2=0.$$

On en déduit

$$\boxed{\lim_{n\to+\infty}u_n=0}.$$

> [!PIEGE]
> La positivité stricte des termes donne une limite positive ou nulle. Dans l’équation, multiplier par $1+\ell$ permet de conserver le cas $\ell=0$.

### Q5.a

> [!INDICATION]
> Écrire aussi le terme de rang zéro sous forme de fraction. Comparer les quatre dénominateurs aux rangs correspondants.

#### Solution

On écrit d’abord $u_0$ sous la forme $\frac11$. Les termes suivants sont $\frac12$, $\frac13$ et $\frac14$. Chaque dénominateur est supérieur d’une unité à l’indice du terme.

On conjecture que, pour tout $n\in\mathbb N$,

$$\boxed{u_n=\frac1{n+1}}.$$

### Q5.b

> [!INDICATION]
> Vérifier la formule au rang initial. Pour l’hérédité, remplacer $u_n$ par la formule conjecturée dans le quotient qui définit $u_{n+1}$.

> [!INDICATION]
> Dans la fraction obtenue, multiplier le numérateur et le dénominateur par $n+1$.

#### Solution

Au rang $0$, la formule donne $\frac1{0+1}$, ce qui correspond à $u_0=1$.

Supposons, pour un entier naturel $n$, que $u_n=\frac1{n+1}$. On obtient

$$u_{n+1}=\frac{\frac1{n+1}}{1+\frac1{n+1}}.$$

Comme $n+1>0$, on peut multiplier le numérateur et le dénominateur par $n+1$. Il vient

$$u_{n+1}=\frac1{n+2}.$$

Cette expression est celle attendue au rang $n+1$. **Par le principe de récurrence, $u_n=\frac1{n+1}$ pour tout entier naturel $n$.**

> [!METHODE]
> Lorsque le numérateur de la récurrence est $u_n$ et que chaque terme est non nul, examiner la suite des inverses. Ici, inverser le quotient fait apparaître une suite arithmétique de raison $1$, ce qui explique la progression des dénominateurs.

## Exercice 4 — Géométrie dans le plan et dans l’espace

Dans un repère orthonormé, le produit scalaire se calcule en additionnant les produits des coordonnées correspondantes. Un vecteur non nul orthogonal à deux directions non colinéaires d’un plan est normal à ce plan.

### Q1.a

> [!INDICATION]
> Pour tester l’angle droit en $A$, choisir les deux vecteurs qui partent de $A$ et calculer leur produit scalaire.

#### Solution

On soustrait les coordonnées de $A$ à celles des deux extrémités.

$$\overrightarrow{AB}=(-1\,;\,1\,;\,-3).$$

$$\overrightarrow{AC}=(4\,;\,7\,;\,1).$$

Dans le repère orthonormé,

$$\overrightarrow{AB}\cdot\overrightarrow{AC}=(-1)\times4+1\times7+(-3)\times1.$$

La somme vaut $0$. Les vecteurs $\overrightarrow{AB}$ et $\overrightarrow{AC}$ sont non nuls et orthogonaux. **Le triangle $ABC$ est rectangle en $A$.**

### Q1.b

> [!INDICATION]
> Cette fois, les vecteurs partent de $B$. Réutiliser $\overrightarrow{AB}$ pour obtenir $\overrightarrow{BA}$, puis calculer les deux normes.

#### Solution

Le vecteur $\overrightarrow{BA}$ est l’opposé de $\overrightarrow{AB}$. Les coordonnées utiles sont

$$\overrightarrow{BA}=(1\,;\,-1\,;\,3).$$

$$\overrightarrow{BC}=(5\,;\,6\,;\,4).$$

Le produit scalaire est donné par

$$\overrightarrow{BA}\cdot\overrightarrow{BC}=1\times5+(-1)\times6+3\times4.$$

$$\boxed{\overrightarrow{BA}\cdot\overrightarrow{BC}=11}$$

Dans un repère orthonormé, la norme d’un vecteur est la racine carrée de la somme des carrés de ses coordonnées. Pour les longueurs demandées,

$$BA=\sqrt{1^2+(-1)^2+3^2}.$$

$$\boxed{BA=\sqrt{11}}$$

$$BC=\sqrt{5^2+6^2+4^2}.$$

$$\boxed{BC=\sqrt{77}}$$

### Q1.c

> [!INDICATION]
> Exprimer le cosinus de l’angle en $B$ à partir du produit scalaire et des longueurs de la question précédente.

#### Solution

L’angle $\widehat{ABC}$ est formé par $\overrightarrow{BA}$ et $\overrightarrow{BC}$. Les deux vecteurs ont pour origine $B$. La formule reliant le produit scalaire et l’angle donne

$$\cos(\widehat{ABC})=\frac{\overrightarrow{BA}\cdot\overrightarrow{BC}}{BA\times BC}.$$

En utilisant les résultats de Q1.b,

$$\cos(\widehat{ABC})=\frac{11}{\sqrt{11}\sqrt{77}}.$$

Comme $77=7\times11$, ce quotient vaut $\frac1{\sqrt7}$. La calculatrice en mode degré donne $\widehat{ABC}\approx67{,}79^\circ$. **Au degré près, l’angle mesure $68^\circ$.**

> [!PIEGE]
> La lettre centrale désigne le sommet de l’angle. Prendre les deux vecteurs issus de ce sommet fixe le signe du produit scalaire.

### Q2.a

> [!INDICATION]
> Lire un vecteur normal à $\mathcal P$ dans les coefficients de son équation. Vérifier son orthogonalité à deux directions non colinéaires de $(ABC)$.

#### Solution

Dans une équation de plan de la forme $ax+by+cz+d=0$, le triplet $(a\,;\,b\,;\,c)$ donne les coordonnées d’un vecteur normal. Pour $\mathcal P$, on prend donc

$$\vec n=(2\,;\,-1\,;\,-1).$$

On utilise les directions $\overrightarrow{AB}$ et $\overrightarrow{AC}$, non colinéaires d’après Q1.a.

$$\vec n\cdot\overrightarrow{AB}=-2-1+3.$$

$$\vec n\cdot\overrightarrow{AC}=8-7-1.$$

Les deux sommes sont nulles, si bien que $\vec n$ est aussi normal à $(ABC)$. Les plans ont donc un vecteur normal commun.

Au point $A$, le membre de gauche de l’équation de $\mathcal P$ vaut $9$. **Les plans sont parallèles et distincts.**

### Q2.b

> [!INDICATION]
> Fixer les coefficients de $x$, $y$ et $z$ à partir du vecteur normal commun. Utiliser un point du plan $(ABC)$ pour déterminer la constante.

#### Solution

Avec le vecteur normal $\vec n$, une équation de $(ABC)$ est de la forme

$$2x-y-z+d=0.$$

Le point $A(2\,;\,-1\,;\,0)$ est sur ce plan. En substituant ses coordonnées, on obtient

$$5+d=0.$$

Ainsi $d=-5$, d’où l’équation

$$\boxed{2x-y-z-5=0}.$$

### Q2.c

> [!INDICATION]
> Pour paramétrer une droite, partir d’un point connu et ajouter un multiple d’un vecteur directeur. Choisir la direction imposée par l’orthogonalité au plan.

#### Solution

La droite $\mathcal D$ passe par $E$ et suit la direction normale $\vec n$. Un point $S$ de cette droite vérifie, pour $t\in\mathbb R$,

$$\overrightarrow{ES}=t\vec n.$$

En coordonnées, on obtient

$$
\boxed{\begin{cases}
x=1+2t\\
y=2-t\\
z=4-t
\end{cases}}
$$

### Q2.d

> [!INDICATION]
> Le projeté appartient au plan et à la droite orthogonale passant par $E$. Imposer l’équation du plan aux coordonnées de la droite.

#### Solution

Un point de $\mathcal D$ appartient au plan lorsque ses coordonnées satisfont l’équation obtenue en Q2.b. Le paramètre doit donc vérifier

$$2(1+2t)-(2-t)-(4-t)-5=0.$$

On regroupe les termes en $t$.

$$6t-9=0.$$

L’équation a pour unique solution $t=\frac32$. En remplaçant $t$ dans chacune des trois coordonnées, on trouve

$$x_H=1+2\times\frac32.$$

$$y_H=2-\frac32.$$

$$z_H=4-\frac32.$$

Ce point est l’intersection du plan avec la droite perpendiculaire issue de $E$. C’est donc **le projeté orthogonal $H\left(4\,;\,\frac12\,;\,\frac52\right)$**.

> [!METHODE]
> Quand les coordonnées du projeté sont données, on peut aussi les vérifier directement. Il suffit d’établir que le point appartient au plan et que le vecteur qui le relie au point projeté est colinéaire au vecteur normal.

### Q3

> [!INDICATION]
> Prendre pour base le triangle rectangle $ABC$. Pour la hauteur, utiliser la distance du sommet $E$ au plan de cette base.

> [!INDICATION]
> Déduire la longueur $EH$ du déplacement de paramètre $t$ calculé à la question précédente.

#### Solution

Le triangle est rectangle en $A$, donc les deux côtés de l’angle droit fournissent la base et la hauteur du triangle. On connaît $AB=\sqrt{11}$. L’autre longueur se déduit des coordonnées de $\overrightarrow{AC}$.

$$AC=\sqrt{4^2+7^2+1^2}.$$

Ainsi $AC=\sqrt{66}$ et l’aire du triangle vaut

$$\mathcal A_{ABC}=\frac{AB\times AC}{2}.$$

$$\mathcal A_{ABC}=\frac{\sqrt{11}\sqrt{66}}{2}.$$

$$\boxed{\mathcal A_{ABC}=\frac{11\sqrt6}{2}\ \text{unités d’aire}}.$$

La hauteur de la pyramide de sommet $E$ et de base $ABC$ est la longueur $EH$. Le paramètre correspondant à $H$ est $\frac32$.

$$\overrightarrow{EH}=\frac32\vec n.$$

La norme de $\vec n$ vaut $\sqrt{2^2+(-1)^2+(-1)^2}$, soit $\sqrt6$. Il vient

$$EH=\frac{3\sqrt6}{2}.$$

L’aire de la base et la hauteur donnent

$$\mathcal V=\frac13\mathcal A_{ABC}\times EH.$$

$$\mathcal V=\frac13\times\frac{11\sqrt6}{2}\times\frac{3\sqrt6}{2}.$$

Les deux facteurs $\sqrt6$ donnent $6$, d’où

$$\boxed{\mathcal V=16{,}5\ \text{unités de volume}}.$$

## Bilan

- **Lire une dérivée.** Un tableau de $f'$ donne la convexité par le sens des flèches. La position de la courbe de $f'$ par rapport à l’axe des abscisses donne les variations de $f$. Un maximum se justifie par une croissance avant le point et une décroissance après.
- **Choisir les événements.** Écrire en mots ce qui est connu avant de conditionner. Pour un nombre de succès binomial, identifier la probabilité d’un succès, puis traduire « au moins un » par le complémentaire de « aucun ». Dans un calcul de seuil, vérifier les deux entiers voisins.
- **Étudier une suite récurrente.** Enchaîner comparaison de deux termes, minoration et passage à la limite. Pour démontrer une formule explicite, vérifier le rang initial puis retrouver la formule au rang suivant à partir de la relation de récurrence.
- **Projeter un point dans l’espace.** Établir un vecteur normal au plan, paramétrer la droite qui suit cette direction et imposer l’équation du plan. La longueur du déplacement jusqu’à l’intersection donne la hauteur, utile pour le volume.
