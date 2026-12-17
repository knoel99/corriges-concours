# Bac général Terminale — Mathématiques (spécialité) — Métropole Antilles-Guyane sujet 1 2022 · Corrigé guidé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | GPT-6.2 Sol | max · standard | non renseignée | — |
| Révision | GPT-6.3 Astra | ultra · standard | 15/12/2026 | [voir le diff](https://github.com/knoel99/corriges-concours/commit/0e83e39a986fde5d5b0a8dc138beee520392e268#diff-0625a62377c07f4f01e453a83c0b896acb0b3d6d33777e9b6ba24bdc5f7a0c4a) |

## Présentation du sujet

Cette épreuve de quatre heures demande de choisir trois exercices parmi quatre. Chacun est noté sur 7 points et le total est ramené sur 20. Le corrigé traite les quatre exercices. Les repères Q1 à Q39 suivent l’ordre des sous-questions et chaque titre est suivi du numéro d’origine dans l’exercice ou la partie.

- **Exercice 1.** Les deux protocoles se traitent séparément. Le premier mobilise l’exponentielle, la dérivation et le théorème des valeurs intermédiaires. Le second mène d’une récurrence affine à une suite géométrique, puis à un calcul de seuil avec le logarithme.
- **Exercice 2.** Le fil conducteur est le projeté orthogonal d’un point sur une droite. On le détermine par une intersection droite-plan, puis par un produit scalaire, avant de l’utiliser dans un calcul d’aire.
- **Exercice 3.** On passe de la lecture de pourcentages à un arbre conditionnel, puis à la loi binomiale et au calcul de probabilités cumulées. Le taux moyen d’augmentation des salaires se calcule directement à partir des proportions de salariés.
- **Exercice 4.** Six questions indépendantes testent les limites, les primitives, la convexité et les équations exponentielles. Sur la copie d’examen, le numéro de la question et la lettre choisie suffisent.

On peut consacrer dix minutes au choix des exercices, environ soixante-dix minutes à chacun et vingt minutes à la relecture. Les questions de mise en place, comme trouver le vecteur directeur ou compléter l’arbre, se traitent rapidement. Les arguments à détailler concernent surtout l’unicité du seuil, l’hérédité de la récurrence et le choix de la hauteur du tétraèdre. En entraînement, chercher chaque question avant d’ouvrir une indication, puis reprendre le raisonnement avant de lire la solution.

## Exercice 1 — Fonction exponentielle, suites

Les parties A et B sont indépendantes.

## Partie A — Étude du premier protocole

**Rappels de cours.** La dérivée d’un produit $uv$ est $u'v+uv'$. La dérivée de $\mathrm e^u$ est $u'\mathrm e^u$. Comme l’exponentielle reste strictement positive, le signe d’un produit qui contient ce facteur se lit sur les autres facteurs.

Le théorème des valeurs intermédiaires fournit un antécédent d’une valeur comprise entre celles prises aux bornes d’un intervalle, à condition que la fonction soit continue. La stricte monotonie assure l’unicité de cet antécédent.

### Q1

**1.a — Dérivée de $f$**

> [!INDICATION]
> Repérez les deux facteurs et appliquez la formule de dérivation d’un produit.

> [!INDICATION]
> Dans le facteur exponentiel, dérivez d’abord l’exposant. Mettez ensuite en facteur ce qui est commun aux deux termes.

#### Solution

Sur $[0\,;10]$, on dérive le produit de $3t$ par $\mathrm e^{1-0{,}5t}$. La dérivée de l’exposant vaut $-0{,}5$, d’où

$$
f'(t)=3\mathrm e^{1-0{,}5t}-1{,}5t\,\mathrm e^{1-0{,}5t}
$$

$$
\boxed{f'(t)=3(-0{,}5t+1)\mathrm e^{1-0{,}5t}}
$$

### Q2

**1.b — Tableau de variations**

> [!INDICATION]
> Quel facteur du résultat précédent peut changer de signe ? Servez-vous de son zéro pour construire le tableau.

#### Solution

Comme l’exponentielle est strictement positive, le signe de $f'(t)$ est celui de $1-0{,}5t$. Cette expression s’annule en $2$, est positive avant $2$ et négative après. On obtient le tableau suivant.

$$
\begin{array}{c|ccccc}
t & 0 & & 2 & & 10 \\
\hline
f'(t) & & + & 0 & - & \\
\hline
f(t) & 0 & \nearrow & 6 & \searrow & 30\mathrm e^{-4}
\end{array}
$$

> [!METHODE]
> Placez le zéro de la dérivée dans la ligne des abscisses avant de poser les signes. Calculez ensuite les images aux bornes et au point critique pour renseigner la ligne de $f$.

### Q3

**1.c — Quantité maximale**

> [!INDICATION]
> Repérez dans le tableau l’abscisse où la fonction atteint son maximum, puis lisez l’image correspondante.

#### Solution

Le tableau donne le maximum de $f$ en $t=2$.

$$
\boxed{f(2)=6\ \mathrm{mg}}
$$

La quantité est donc **maximale deux heures après la prise**.

### Q4

**2.a — Seuil sur l’intervalle $[0\,;2]$**

> [!INDICATION]
> Vérifiez la continuité et la monotonie de $f$ sur l’intervalle demandé. Comparez la valeur cible aux images des bornes.

> [!INDICATION]
> Pour approcher l’antécédent, resserrez un intervalle sur lequel les images des deux bornes encadrent la valeur cible.

#### Solution

La fonction $f$ est continue et strictement croissante sur $[0\,;2]$. Ses valeurs aux bornes sont $0$ et $6$. Le théorème des valeurs intermédiaires donne l’existence d’un antécédent de $5$, et la stricte croissance garantit son unicité.

À la calculatrice, $f(1{,}022)<5$ et $f(1{,}023)>5$. Ainsi $\alpha$ est compris entre $1{,}022$ et $1{,}023$.

$$
\boxed{\alpha\approx 1{,}02}
$$

> [!METHODE]
> Pour justifier un arrondi par encadrement, choisissez deux bornes qui s’arrondissent au même centième. Ici, comparer leurs images à $5$ suffit à situer $\alpha$, grâce à la stricte croissance.

### Q5

**2.b — Durée d’efficacité**

> [!INDICATION]
> Cherchez quand la quantité atteint ou dépasse le seuil en utilisant le sens de variation de part et d’autre du maximum.

> [!INDICATION]
> Calculez le temps écoulé entre les deux passages au seuil, puis convertissez-le en minutes.

#### Solution

La fonction croît jusqu’à $t=2$, puis décroît. À la montée, la quantité atteint $5$ mg au temps $\alpha$. À la descente, elle repasse sous le seuil après $\beta$. Le traitement est donc efficace sur $[\alpha\,;\beta]$.

La durée $d$ en minutes s’écrit

$$
d=60(\beta-\alpha)
$$

À la calculatrice, $f(3{,}462)>5$ et $f(3{,}463)<5$. Par décroissance, $\beta$ est compris entre $3{,}462$ et $3{,}463$. Avec l’encadrement de $\alpha$, on obtient

$$
d\in]146{,}34\,;146{,}46[
$$

**La durée d’efficacité, à la minute près, est de 146 minutes, soit 2 h 26 min.**

> [!PIEGE]
> Une différence d’heures décimales se convertit en minutes par multiplication par $60$. Pour obtenir la borne inférieure de la différence, soustrayez la borne haute de $\alpha$ à la borne basse de $\beta$. Utilisez les deux autres bornes pour obtenir la borne supérieure.

## Partie B — Étude du deuxième protocole

**Rappels de cours.** Une diminution de taux $p$ se traduit par une multiplication par $1-p$. Dans une récurrence affine, une même étape peut combiner cette multiplication et une addition, dans l’ordre des événements.

Une suite croissante et majorée converge. Pour une suite géométrique de premier terme $v_0$ et de raison $q$, l’expression au rang $n$ est $v_0q^n$.

### Q6

**1 — Quantité après l’injection de la première heure**

> [!INDICATION]
> Calculez d’abord la quantité qui subsiste à la fin de la première heure. Ajoutez ensuite la quantité de la réinjection.

#### Solution

Il reste $70\,\%$ de la dose initiale de $2$ mg avant l’injection de $1{,}8$ mg.

$$
u_1=0{,}7\times 2+1{,}8
$$

$$
\boxed{u_1=3{,}2\ \mathrm{mg}}
$$

### Q7

**2 — Relation de récurrence**

> [!INDICATION]
> À partir de $u_n$, suivez dans l’ordre l’élimination pendant une heure, puis l’injection suivante.

#### Solution

Il reste $0{,}7u_n$ mg à l’issue de l’heure qui suit l’injection de rang $n$. La dose suivante ajoute $1{,}8$ mg. Pour tout entier naturel $n$, on a donc

$$
\boxed{u_{n+1}=0{,}7u_n+1{,}8}
$$

> [!METHODE]
> Un axe des temps aide à placer les opérations. Le coefficient de conservation porte sur la quantité déjà présente et l’addition représente la dose reçue à la fin de l’heure.

### Q8

**3.a — Croissance et majoration par récurrence**

> [!INDICATION]
> Réunissez les deux comparaisons dans une même propriété de récurrence. Pour l’initialisation, exploitez les deux premiers termes.

> [!INDICATION]
> Appliquez la même transformation affine aux membres des deux inégalités de l’hypothèse. Calculez aussi l’image du majorant par cette transformation.

#### Solution

Au rang $0$, on a $u_0=2$ et $u_1=3{,}2$. Ainsi $u_0\le u_1$ et $u_1<6$.

Supposons qu’au rang $n$ on ait $u_n\le u_{n+1}$ et $u_{n+1}<6$. En multipliant ces deux inégalités par $0{,}7$, puis en ajoutant $1{,}8$, on obtient

$$
0{,}7u_n+1{,}8\le 0{,}7u_{n+1}+1{,}8
$$

$$
0{,}7u_{n+1}+1{,}8<0{,}7\times 6+1{,}8
$$

Le membre de droite de la seconde inégalité vaut $6$. La relation de récurrence donne donc $u_{n+1}\le u_{n+2}$ et $u_{n+2}<6$. **La propriété est établie par récurrence pour tout entier naturel $n$.**

> [!METHODE]
> Dans une récurrence de la forme $u_{n+1}=g(u_n)$, une fonction $g$ croissante transmet l’ordre entre deux termes successifs. Si $g$ est strictement croissante et fixe une borne $M$, elle transmet aussi l’inégalité stricte d’un terme avec cette borne.

### Q9

**3.b — Convergence**

> [!INDICATION]
> Associez les deux propriétés de la suite, établies à la question précédente, à un théorème de convergence.

#### Solution

La suite $(u_n)$ est croissante et majorée par $6$ d’après la question précédente. **Elle converge** d’après le théorème de convergence des suites monotones.

### Q10

**3.c — Limite et interprétation**

> [!INDICATION]
> Une suite convergente et sa suite décalée d’un rang ont la même limite. Utilisez ce fait dans la relation de récurrence.

#### Solution

Les suites $(u_n)$ et $(u_{n+1})$ ont la même limite $\ell$. Par passage à la limite dans la relation de récurrence, on a

$$
\ell=0{,}7\ell+1{,}8
$$

On en déduit $0{,}3\ell=1{,}8$, puis

$$
\boxed{\ell=6}
$$

Si l’on poursuit les injections, **la quantité présente immédiatement après une injection tend vers 6 mg**.

> [!METHODE]
> Établissez la convergence avant d’utiliser l’équation de la limite. Pour interpréter celle-ci, reprenez la définition du terme de la suite, qui correspond ici à une mesure prise juste après une injection.

### Q11

**4.a — Suite géométrique**

> [!INDICATION]
> Remplacez $u_{n+1}$ dans la définition de $v_{n+1}$ et cherchez à faire apparaître $6-u_n$.

#### Solution

Pour tout entier naturel $n$, la relation de récurrence donne

$$
v_{n+1}=6-(0{,}7u_n+1{,}8)
$$

$$
v_{n+1}=0{,}7(6-u_n)
$$

Ainsi, **$(v_n)$ est géométrique de raison $0{,}7$**. Comme $v_0=6-u_0$, son premier terme est

$$
\boxed{v_0=4}
$$

> [!METHODE]
> Pour une récurrence affine $u_{n+1}=au_n+b$ avec $a\ne 1$, cherchez une valeur $L$ vérifiant $L=aL+b$. La différence des deux relations donne $u_{n+1}-L=a(u_n-L)$. L’écart à $L$ évolue géométriquement.

### Q12

**4.b — Expressions de $v_n$ et de $u_n$**

> [!INDICATION]
> Utilisez le terme initial et la raison pour appliquer la formule du terme général d’une suite géométrique, puis revenez à la définition de $v_n$.

#### Solution

La formule du terme général d’une suite géométrique donne, pour tout entier naturel $n$,

$$
\boxed{v_n=4\times 0{,}7^n}
$$

Comme $u_n=6-v_n$, il vient

$$
\boxed{u_n=6-4\times 0{,}7^n}
$$

### Q13

**4.c — Nombre d’injections**

> [!INDICATION]
> Isolez la puissance de $0{,}7$ dans l’inégalité, puis utilisez le logarithme. Quel est le signe du nombre par lequel vous divisez ?

> [!INDICATION]
> Prenez le premier rang entier qui convient, puis comptez toutes les injections depuis l’heure zéro.

#### Solution

On cherche le plus petit entier naturel $n$ tel que

$$
6-4\times 0{,}7^n\ge 5{,}5
$$

Cette inégalité équivaut à

$$
0{,}7^n\le \frac18
$$

Par croissance du logarithme, elle équivaut à

$$
n\ln(0{,}7)\le \ln(1/8)
$$

Comme $\ln(0{,}7)$ est négatif, la division donne

$$
n\ge \frac{\ln(1/8)}{\ln(0{,}7)}
$$

Le quotient vaut environ $5{,}83$. Le seuil est donc atteint pour la première fois au rang $6$. En comptant l’injection initiale et celles des heures $1$ à $6$, **sept injections sont réalisées**.

Le calcul direct donne $u_5=5{,}32772$ mg et $u_6=5{,}529404$ mg. Ces deux valeurs situent le premier franchissement du seuil, puisque la suite est croissante.

> [!PIEGE]
> Le rang compte les heures écoulées depuis le début du protocole. Le nombre de doses reçues inclut celle de l’heure zéro.

## Exercice 2 — Géométrie dans l’espace

La représentation paramétrique décrit les points d’une droite au moyen d’un seul paramètre. L’équation cartésienne d’un plan permet ensuite de tester lesquels de ces points se trouvent dans le plan.

**Rappels de cours.** Un vecteur normal à un plan est orthogonal à tous les vecteurs du plan. Dans un repère orthonormé, on calcule le produit scalaire en additionnant les produits des coordonnées de même rang. Pour obtenir une distance, on prend la racine carrée de la somme des carrés des coordonnées du vecteur reliant les deux points.

### Q14

**1.a — Vecteur directeur de $\mathcal D$**

> [!INDICATION]
> Quels coefficients décrivent le déplacement lorsque le paramètre augmente d’une unité ?

#### Solution

Les coefficients de $t$ dans la représentation paramétrique donnent le vecteur directeur

$$
\boxed{\vec u=\begin{pmatrix}2\\-1\\2\end{pmatrix}}
$$

### Q15

**1.b — Appartenance de $B$ à la droite**

> [!INDICATION]
> Utilisez une coordonnée de $B$ pour trouver un paramètre candidat. Testez ce même paramètre pour les deux autres coordonnées.

#### Solution

La première coordonnée de $B$ impose $1+2t=-1$. On obtient $t=-1$.

Les deux autres coordonnées donnent $2-(-1)=3$ et $2+2(-1)=0$. Le même paramètre convient aux trois coordonnées, donc **$B$ appartient à $\mathcal D$**.

### Q16

**1.c — Produit scalaire**

> [!INDICATION]
> Écrivez le déplacement de $A$ vers $B$, puis appliquez la formule du produit scalaire dans un repère orthonormé.

#### Solution

On soustrait les coordonnées de $A$ à celles de $B$.

$$
\overrightarrow{AB}=\begin{pmatrix}0\\2\\-3\end{pmatrix}
$$

Le repère étant orthonormé, on a

$$
\overrightarrow{AB}\cdot\vec u=0\times 2+2\times(-1)+(-3)\times 2
$$

$$
\boxed{\overrightarrow{AB}\cdot\vec u=-8}
$$

### Q17

**2.a — Équation cartésienne de $\mathcal P$**

> [!INDICATION]
> Cherchez un vecteur normal au plan parmi les vecteurs déjà connus. Utilisez ensuite le point par lequel le plan passe.

#### Solution

Par orthogonalité de la droite et du plan, $\vec u$ est normal à $\mathcal P$. Une équation du plan est de la forme $2x-y+2z+d=0$.

Puisque $A$ appartient au plan, ses coordonnées vérifient

$$
2(-1)-1+2\times 3+d=0
$$

On trouve $d=-3$. L’équation du plan est donc

$$
\boxed{2x-y+2z-3=0}
$$

> [!METHODE]
> Si vous connaissez un point $A$ d’un plan et un vecteur normal $\vec u$, écrivez $\overrightarrow{AM}\cdot\vec u=0$ pour un point générique $M$ du plan. La forme cartésienne s’obtient en développant le produit scalaire.

### Q18

**2.b — Coordonnées du projeté $H$**

> [!INDICATION]
> Un point de la droite possède trois coordonnées qui dépendent du même paramètre. Quelle équation supplémentaire doit respecter $H$ ?

#### Solution

En substituant les coordonnées paramétrées dans l’équation de $\mathcal P$, on obtient

$$
2(1+2t)-(2-t)+2(2+2t)-3=0
$$

Cette équation se réduit à $9t+1=0$, donc $t=-1/9$. En reportant ce paramètre dans les trois coordonnées, on trouve **$H\left(\frac79\,;\frac{19}9\,;\frac{16}9\right)$**.

> [!METHODE]
> À l’intersection d’une droite donnée sous forme paramétrique et d’un plan donné par une équation cartésienne, substituer les trois coordonnées ramène la recherche à une seule équation en $t$.

### Q19

**2.c — Distance $AH$**

> [!INDICATION]
> Calculez d’abord les coordonnées du vecteur $\overrightarrow{AH}$, puis sa norme.

#### Solution

On calcule d’abord les coordonnées du vecteur $\overrightarrow{AH}$.

$$
\overrightarrow{AH}=\frac19\begin{pmatrix}16\\10\\-11\end{pmatrix}
$$

Dans le repère orthonormé, sa norme vaut

$$
AH=\frac{\sqrt{16^2+10^2+(-11)^2}}9
$$

Le radicand vaut $9\times 53$, d’où

$$
\boxed{AH=\frac{\sqrt{53}}3}
$$

### Q20

**3.a — Colinéarité de $\overrightarrow{HB}$ et de $\vec u$**

> [!INDICATION]
> Situez les deux extrémités du vecteur $\overrightarrow{HB}$ par rapport à $\mathcal D$.

#### Solution

Les points $H$ et $B$ appartiennent à $\mathcal D$, qui est dirigée par le vecteur non nul $\vec u$. Ainsi, **il existe un réel $k$** tel que

$$
\boxed{\overrightarrow{HB}=k\vec u}
$$

### Q21

**3.b — Expression de $k$**

> [!INDICATION]
> Décomposez le déplacement de $A$ à $B$ en passant par $H$.

> [!INDICATION]
> Prenez ensuite le produit scalaire avec $\vec u$. Quel terme disparaît par définition du projeté orthogonal ?

#### Solution

Par la relation de Chasles,

$$
\overrightarrow{AB}=\overrightarrow{AH}+\overrightarrow{HB}
$$

Comme $\overrightarrow{AH}$ est orthogonal à $\vec u$, le produit scalaire avec $\vec u$ donne

$$
\overrightarrow{AB}\cdot\vec u=k\lVert\vec u\rVert^2
$$

La norme de $\vec u$ est non nulle. On obtient donc

$$
\boxed{k=\frac{\overrightarrow{AB}\cdot\vec u}{\lVert\vec u\rVert^2}}
$$

> [!METHODE]
> La décomposition de $\overrightarrow{AB}$ a une composante perpendiculaire à la droite et une composante parallèle à celle-ci. Le produit scalaire avec $\vec u$ élimine la première et donne $k\lVert\vec u\rVert^2$ pour la seconde.

### Q22

**3.c — Calcul de $k$ et de $H$**

> [!INDICATION]
> Réutilisez le produit scalaire de la question 1.c. Pour trouver les coordonnées de $H$ à partir de celles de $B$, partez d’un vecteur ayant pour origine $B$.

#### Solution

On a $\lVert\vec u\rVert^2=2^2+(-1)^2+2^2$. Le dénominateur vaut donc $9$ et le numérateur vaut $-8$ d’après la question 1.c.

$$
\boxed{k=-\frac89}
$$

En retournant le vecteur $\overrightarrow{HB}$, on obtient $\overrightarrow{BH}=\frac89\vec u$. On ajoute ses coordonnées à celles de $B$.

$$
\begin{pmatrix}x_H\\y_H\\z_H\end{pmatrix}=\begin{pmatrix}-1\\3\\0\end{pmatrix}+\frac89\begin{pmatrix}2\\-1\\2\end{pmatrix}
$$

On retrouve **$H\left(\frac79\,;\frac{19}9\,;\frac{16}9\right)$**.

> [!PIEGE]
> Pour partir de $B$, utilisez $\overrightarrow{BH}=-\overrightarrow{HB}$. Le signe de $k$ renseigne sur le sens de $\overrightarrow{HB}$ par rapport à $\vec u$.

### Q23

**4 — Aire du triangle $ACH$**

> [!INDICATION]
> Choisissez pour base la face dont les trois sommets appartiennent à $\mathcal P$.

> [!INDICATION]
> Cherchez le pied de la hauteur issue du sommet restant, puis exprimez l’aire à partir du volume.

#### Solution

Le volume est strictement positif, donc les trois sommets de la face $ACH$ définissent le plan $\mathcal P$. On prend cette face pour base.

La droite $\mathcal D$ est perpendiculaire à la base en $H$. La hauteur issue de $B$ vaut donc $BH$.

$$
BH=|k|\lVert\vec u\rVert
$$

$$
BH=\frac89\times 3
$$

La hauteur vaut donc $8/3$. En notant $\mathcal A_{ACH}$ l’aire de la base et $V$ le volume, on a

$$
\mathcal A_{ACH}=\frac{3V}{BH}
$$

$$
\mathcal A_{ACH}=\frac{3\times \frac89}{\frac83}
$$

**L’aire du triangle $ACH$ vaut une unité d’aire.**

> [!METHODE]
> Les faces sont toutes utilisables comme base dans la formule du volume. Choisissez une face pour laquelle vous connaissez la distance du sommet opposé au plan qui la contient. Ici, la droite orthogonale au plan de la base fournit cette distance.

## Exercice 3 — Probabilités

La population de référence change au fil de l’exercice. Dans les cinq premières questions, on décrit un salarié tiré au hasard. Le modèle binomial concerne ensuite le nombre de salariés formés dans un échantillon.

**Rappels de cours.** Le poids d’une branche issue de $A$ est une probabilité conditionnelle sachant $A$. Si $P(A)>0$, la formule du produit est

$$
P(A\cap B)=P(A)P_A(B)
$$

Dans un arbre pondéré, les poids d’un même chemin se multiplient et les probabilités des chemins disjoints qui constituent un événement s’additionnent.

### Q24

**1.a — Probabilité de $S$**

> [!INDICATION]
> Repérez le pourcentage donné pour l’ensemble des salariés.

#### Solution

Le stage a été suivi par $25\,\%$ des salariés, donc

$$
\boxed{P(S)=0{,}25}
$$

### Q25

**1.b — Arbre pondéré**

> [!INDICATION]
> Identifiez le pourcentage de femmes dans l’entreprise et celui des personnes formées parmi les femmes. Complétez les poids aux deux nœuds concernés.

#### Solution

Les données donnent $P(F)=0{,}52$ et $P_F(S)=0{,}40$. On calcule les poids des deux branches complémentaires par différence avec $1$. L’arbre complété aux quatre emplacements demandés est le suivant.

```text
Départ
├── 0,52 → F
│   ├── 0,40 → S
│   └── 0,60 → S̄
└── 0,48 → F̄
    ├────────→ S
    └────────→ S̄
```

> [!METHODE]
> À chaque nœud, la somme des poids des branches sortantes vaut $1$. Les poids écrits après la première bifurcation sont calculés au sein de la population désignée par la branche d’arrivée.

### Q26

**1.c — Probabilité de l’intersection**

> [!INDICATION]
> Suivez le chemin qui impose à la fois les événements $F$ et $S$.

#### Solution

On multiplie les probabilités sur le chemin qui passe par $F$ puis par $S$.

$$
P(F\cap S)=P(F)P_F(S)
$$

$$
P(F\cap S)=0{,}52\times 0{,}40
$$

$$
\boxed{P(F\cap S)=0{,}208}
$$

### Q27

**1.d — Probabilité conditionnelle sachant $S$**

> [!INDICATION]
> Identifiez l’événement donné par les mots « on sait que ». Sa probabilité intervient au dénominateur.

#### Solution

Comme $P(S)>0$, on peut écrire

$$
P_S(F)=\frac{P(F\cap S)}{P(S)}
$$

$$
P_S(F)=\frac{0{,}208}{0{,}25}
$$

$$
\boxed{P_S(F)=0{,}832}
$$

> [!PIEGE]
> « Parmi les salariés formés » fixe $S$ comme condition. Le poids $P_F(S)$ de l’arbre répond à une autre question du sujet, celle de la proportion de salariés formés parmi les femmes.

### Q28

**1.e — Proportion d’hommes ayant suivi le stage**

> [!INDICATION]
> Répartissez les salariés formés selon les deux branches qui partent de la racine de l’arbre.

> [!INDICATION]
> Après avoir isolé les hommes formés, précisez le groupe qui sert de référence au calcul de la proportion.

#### Solution

Les événements $F\cap S$ et $\overline F\cap S$ forment une partition de $S$. On obtient

$$
P(\overline F\cap S)=P(S)-P(F\cap S)
$$

Cette différence vaut $0{,}042$. Comme $P(\overline F)=0{,}48$, il vient

$$
P_{\overline F}(S)=\frac{P(\overline F\cap S)}{P(\overline F)}
$$

$$
P_{\overline F}(S)=\frac{0{,}042}{0{,}48}
$$

$$
\boxed{P_{\overline F}(S)=0{,}0875}
$$

Cela représente $8{,}75\,\%$ des hommes, ce qui est inférieur à $10\,\%$. **L’affirmation du directeur est justifiée.**

On peut aussi poser $r=P_{\overline F}(S)$ et écrire la formule des probabilités totales sous la forme suivante.

$$
0{,}25=0{,}52\times0{,}40+0{,}48r
$$

En isolant $r$, on obtient directement la proportion recherchée.

### Q29

**2.a — Loi de $X$**

> [!INDICATION]
> Identifiez une épreuve de Bernoulli. Justifiez que les épreuves sont indépendantes et ont la même probabilité de succès.

#### Solution

On assimile la constitution de l’échantillon à $20$ tirages avec remise. Les tirages sont donc indépendants et le succès « le salarié a suivi le stage » a, à chaque tirage, la probabilité $0{,}25$. La variable $X$ compte le nombre de succès.

$$
\boxed{X\sim\mathcal B(20\,;0{,}25)}
$$

### Q30

**2.b — Probabilité que cinq salariés aient suivi le stage**

> [!INDICATION]
> Comptez les manières de placer cinq succès parmi les vingt tirages. Déterminez ensuite la probabilité d’une suite particulière de tirages qui présente ce nombre de succès.

#### Solution

Pour exactement cinq succès, la loi binomiale donne

$$
P(X=5)=\binom{20}{5}(0{,}25)^5(0{,}75)^{15}
$$

À $10^{-3}$ près, on obtient

$$
\boxed{P(X=5)\approx 0{,}202}
$$

> [!METHODE]
> Le coefficient $\binom{20}{5}$ compte les choix des cinq positions des succès. Chaque arrangement a la même probabilité, obtenue en multipliant cinq facteurs $0{,}25$ et quinze facteurs $0{,}75$ par indépendance.

### Q31

**2.c — Valeur renvoyée par `proba(5)`**

> [!INDICATION]
> Repérez les indices parcourus par la boucle, puis traduisez la somme par un événement portant sur $X$.

#### Solution

La boucle additionne les probabilités des valeurs de $X$ de zéro à cinq inclus. Elle calcule ainsi $P(X\le 5)$. À $10^{-3}$ près, on obtient

$$
\boxed{\sum_{i=0}^{5}\binom{20}{i}(0{,}25)^i(0{,}75)^{20-i}\approx 0{,}617}
$$

C’est la probabilité qu’au plus cinq salariés de l’échantillon aient suivi le stage.

> [!PIEGE]
> En Python, la borne de droite de `range` est exclue. L’écriture `range(0, k+1)` inclut donc le terme d’indice `k` dans le cumul.

### Q32

**2.d — Probabilité d’au moins six salariés formés**

> [!INDICATION]
> Décrivez l’événement contraire de « au moins six » en tenant compte des valeurs entières de $X$.

#### Solution

Comme $X$ est à valeurs entières, les événements $\{X\ge 6\}$ et $\{X\le 5\}$ sont contraires. On soustrait donc la probabilité cumulée précédente à $1$, avant de procéder à l’arrondi à $10^{-3}$ près.

$$
\boxed{P(X\ge 6)\approx 0{,}383}
$$

> [!METHODE]
> Pour une variable entière, le contraire de « au moins $k$ » s’écrit « au plus $k-1$ ». Ce passage donne accès à la probabilité cumulée de la calculatrice.

### Q33

**3 — Taux moyen d’augmentation**

> [!INDICATION]
> Pondérez chaque taux d’augmentation par la part des salariés à laquelle il s’applique. La proportion de salariés formés figure dès l’introduction de l’exercice.

#### Solution

On pondère les deux taux d’augmentation par les proportions de salariés concernés.

$$
\overline r=0{,}25\times 5\,\%+0{,}75\times 2\,\%
$$

$$
\boxed{\overline r=2{,}75\,\%}
$$

La moyenne doit se situer entre $2\,\%$ et $5\,\%$. Les salariés bénéficiant de $2\,\%$ sont trois fois plus nombreux, ce qui explique que la moyenne soit plus proche de ce taux.

## Exercice 4 — Fonctions numériques

Pour chaque question du QCM, l’énoncé demande d’indiquer son numéro et la lettre de la réponse choisie. Les solutions expliquent comment établir chaque choix.

**Rappels de cours.** Un quotient de polynômes se simplifie à l’infini en divisant ses deux termes par la puissance dominante. Une limite finie en l’infini donne une asymptote horizontale. Pour relier une primitive à sa fonction, on dérive la primitive. Pour reconnaître une fonction convexe, on étudie les variations de sa dérivée.

### Q34

**1 — Asymptote**

> [!INDICATION]
> Comparez les degrés du numérateur et du dénominateur. Calculez une limite à l’infini pour identifier la droite.

#### Solution

En divisant le numérateur et le dénominateur par $x^2$ pour $x\ne 0$, on obtient

$$
f(x)=\frac{-2+3/x-1/x^2}{1+1/x^2}
$$

Cette expression tend vers $-2$ quand $x$ tend vers $+\infty$. **Réponse c.** La droite $y=-2$ est une asymptote horizontale.

### Q35

**2 — Primitive vérifiant $F(0)=1$**

> [!INDICATION]
> Reconnaissez une expression de la forme $u'\mathrm e^u$ à un facteur constant près. Utilisez ensuite la valeur demandée en zéro.

#### Solution

En dérivant $\tfrac12\mathrm e^{x^2}$, on obtient $x\mathrm e^{x^2}$. L’ajout de $\tfrac12$ à cette primitive impose la valeur $1$ en $0$. **Réponse d.**

$$
\boxed{F(x)=\tfrac12\mathrm e^{x^2}+\tfrac12}
$$

> [!METHODE]
> Deux primitives d’une même fonction sur un intervalle diffèrent d’une constante. Une fois la dérivée vérifiée, utilisez la valeur de la primitive en l’abscisse imposée pour fixer cette constante.

### Q36

**3 — Convexité déduite du graphe de $f'$**

> [!INDICATION]
> Pour étudier la convexité de $f$, suivez les variations de la courbe de sa dérivée sur les intervalles proposés.

> [!INDICATION]
> Comparez le sens de variation de part et d’autre du maximum visible sur la courbe.

#### Solution

Sur le graphique de la page 5, $f'$ est croissante entre les abscisses $0$ et $2$. La croissance de la dérivée implique la convexité de $f$ sur cet intervalle. **Réponse c. La fonction $f$ est convexe sur $[0\,;2]$.**

> [!PIEGE]
> Pour connaître les variations de $f$, lisez le signe de $f'$ en repérant la position de sa courbe par rapport à l’axe des abscisses. Pour la convexité, suivez les montées et les descentes de la courbe de $f'$.

### Q37

**4 — Sens de variation des primitives**

> [!INDICATION]
> Exprimez la dérivée d’une primitive quelconque. Étudiez son signe à l’aide de la positivité de l’exponentielle.

#### Solution

Pour toute primitive $F$, on a $F'(x)=3\mathrm e^{-x^2}+2$ pour tout réel $x$. Cette expression est strictement positive. **Réponse a. Toutes les primitives sont croissantes sur $\mathbb R$.**

### Q38

**5 — Limite en $+\infty$**

> [!INDICATION]
> Faites apparaître le quotient du logarithme par une puissance de $x$. Puis utilisez les croissances comparées.

#### Solution

Pour $x>0$, on écrit

$$
f(x)=\frac{2}{3+1/x^2}\cdot\frac{\ln x}{x^2}
$$

Le premier facteur tend vers $2/3$. Par croissance comparée des puissances et du logarithme, le second tend vers $0$. **Réponse d. La limite vaut $0$.**

On peut déduire la limite utilisée en écrivant

$$
\frac{\ln x}{x^2}=\frac{\ln x}{x}\cdot\frac1x
$$

Le premier facteur tend vers zéro par croissance comparée, et le second tend également vers zéro.

### Q39

**6 — Nombre de solutions de l’équation exponentielle**

> [!INDICATION]
> Quel changement d’inconnue permet de réécrire $\mathrm e^{2x}$ comme un carré ? Tenez compte de l’ensemble des valeurs possibles pour la nouvelle inconnue.

#### Solution

Posons $y=\mathrm e^x$, qui est strictement positif. Comme $\mathrm e^{2x}=(\mathrm e^x)^2$, l’équation devient

$$
y^2+y-12=0
$$

$$
(y-3)(y+4)=0
$$

Seule la racine $3$ est strictement positive. L’équation $\mathrm e^x=3$ donne $x=\ln 3$. **Réponse c. L’équation a une seule solution.**

> [!METHODE]
> Avec un changement d’inconnue, précisez le domaine de la nouvelle variable avant la résolution. Ici, l’exponentielle prend toutes les valeurs strictement positives, et l’unique antécédent d’une telle valeur s’obtient par le logarithme.

## Bilan

- **Analyse.** Pour dater le franchissement d’un seuil, établissez les variations, justifiez chaque passage au niveau demandé et gardez assez de précision pour le dernier arrondi. Dans le QCM, distinguez les variations d’une fonction, celles de sa dérivée et le signe de cette dérivée.
- **Suites.** Préparez une récurrence à partir de ce que la transformation conserve. Pour obtenir une formule explicite, l’écart à la valeur fixée par la transformation constitue un bon choix de suite auxiliaire. Revoir aussi le sens des inégalités quand on divise par un logarithme négatif.
- **Géométrie.** Pour trouver un projeté, on peut combiner une équation de droite et une équation de plan, ou décomposer un vecteur en deux composantes orthogonales. Refaire ensuite le calcul d’aire en justifiant pourquoi $BH$ est la hauteur relative à la base $ACH$.
- **Probabilités.** Identifier d’abord la population de référence pour chaque pourcentage. Avec une loi binomiale, traduire précisément « exactement », « au plus » et « au moins » avant de calculer ou de choisir une fonction de la calculatrice.
