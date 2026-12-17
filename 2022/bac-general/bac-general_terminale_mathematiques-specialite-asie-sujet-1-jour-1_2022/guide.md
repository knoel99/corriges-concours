# Bac général Terminale — Mathématiques (spécialité) — Asie sujet 1, jour 1 2022 · Corrigé guidé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | GPT-6.2 Sol | max · standard | non renseignée | — |
| Révision | GPT-6.3 Astra | ultra · standard | 15/12/2026 | [voir le diff](https://github.com/knoel99/corriges-concours/commit/8c3642bfe91a7a449cc67bb27abf49bbef4a5bbf#diff-64c9cb365498fd7be3059c7f60cf524be0526f50141eb307fd3975b180b70b79) |

## Présentation du sujet

L’épreuve dure quatre heures. Le candidat choisit trois exercices parmi quatre. Chaque exercice vaut 7 points et le total obtenu est ramené sur 20. Le sujet autorise les calculatrices en mode examen actif et les calculatrices sans mémoire de type collège. L’annexe de la page 9 est à rendre avec la copie. L’énoncé valorise les traces de recherche, même incomplètes.

- **Exercice 1.** Un arbre modélise une partie de kermesse. On passe ensuite du gain sur une partie au nombre de gains sur des parties répétées. La dernière question demande le franchissement d’un seuil de probabilité.
- **Exercice 2.** La quantité présente à la fin de chaque demi-heure est décrite par une suite. Une fonction exponentielle permet ensuite de chercher le premier instant d’efficacité en temps continu. La récurrence et le logarithme sont les deux points techniques.
- **Exercice 3.** Les coordonnées dans un cube donnent des longueurs, une équation de plan et un projeté orthogonal. Les dernières questions demandent de calculer le volume d’un tétraèdre, puis d’utiliser ce volume avec une autre base.
- **Exercice 4.** Une tangente permet d’identifier les paramètres d’une fonction logarithmique. Les parties suivantes étudient ses variations puis sa convexité. Les trois parties peuvent être traitées indépendamment.

On peut consacrer une quinzaine de minutes au choix des exercices, puis environ 1 h 10 à chacun. Les premières questions de chaque exercice se prêtent à des calculs courts. Dans l’exercice 3, remplir l’annexe dès la première question aide à visualiser les deux bases utilisées ensuite. Il reste du temps à la fin pour la relecture, en particulier les arrondis et les inégalités de seuil.

## Exercice 1 (7 points)

On établit d’abord les probabilités d’une partie, puis on les utilise pour plusieurs parties.

**Rappel de cours.** Dans un arbre, on multiplie les probabilités le long d’un chemin pour trouver la probabilité de l’intersection correspondante. On additionne les probabilités des chemins disjoints qui conduisent au même événement. Pour une condition $A$ de probabilité strictement positive, la probabilité conditionnelle de $C$ s’écrit

$$P_A(C)=\frac{P(A\cap C)}{P(A)}$$

### Q1a

> [!INDICATION]
> Fixe la couleur blanche, puis dénombre les jetons favorables et les jetons possibles pour le tirage qui suit.

#### Solution

Quand la roue tombe sur une case blanche, le joueur tire un seul jeton. Les numéros impairs du sac sont 1, 3 et 5. Le rapport du nombre de cas favorables au nombre de cas équiprobables donne

$$\boxed{P_B(G)=\frac35}$$

### Q1b

> [!INDICATION]
> Remplis le premier niveau à l’aide des cases de la roue. Pour le second niveau, raisonne séparément à partir de chaque couleur.

> [!INDICATION]
> Depuis un même nœud, les probabilités de gain et de perte se complètent à 1.

#### Solution

Parmi les douze cases équiprobables, quatre sont blanches et huit rouges. On place donc $P(B)=\frac13$ et $P(R)=\frac23$ au premier niveau. À partir de $B$, la probabilité de gain issue de Q1a vaut $0{,}6$. À partir de $R$, on utilise $0{,}3$, valeur admise par l’énoncé.

On complète les deux branches de perte en retranchant à 1 la probabilité du gain depuis la même couleur. L’arbre pondéré est le suivant.

```text
Départ
├── 1/3 → B
│   ├── 0,6 → G
│   └── 0,4 → non G
└── 2/3 → R
    ├── 0,3 → G
    └── 0,7 → non G
```

> [!METHODE]
> Si la probabilité donnée sur la branche rouge devait être calculée, on écrirait d’abord la probabilité de tirer un numéro impair au premier tirage. Une fois ce tirage réussi, deux jetons impairs restent parmi quatre jetons. Le produit $\frac35\times\frac24$ donne bien $0{,}3$.

### Q2a

> [!INDICATION]
> Repère les chemins de l’arbre qui conduisent au gain. Applique la formule des probabilités totales.

#### Solution

Le gain peut avoir lieu sur une case blanche ou sur une case rouge. Les deux événements $B\cap G$ et $R\cap G$ sont disjoints et leur réunion est $G$. On obtient

$$P(G)=P(B)P_B(G)+P(R)P_R(G)$$

$$P(G)=\frac13\times0{,}6+\frac23\times0{,}3$$

Chaque produit vaut $0{,}2$. Leur somme donne

$$\boxed{P(G)=0{,}4}$$

### Q2b

> [!INDICATION]
> Dans « sachant que le joueur gagne », le gain est l’événement conditionnant. Écris d’abord la probabilité demandée avec cet événement en indice.

> [!INDICATION]
> Pour le numérateur du quotient, prends le chemin sur lequel les deux événements ont lieu.

#### Solution

On cherche $P_G(B)$. Le gain a une probabilité positive, donc on peut écrire

$$P_G(B)=\frac{P(B\cap G)}{P(G)}$$

Le chemin blanc gagnant a pour probabilité $P(B)P_B(G)$. En reprenant la probabilité totale de gain,

$$P_G(B)=\frac{\frac13\times0{,}6}{0{,}4}$$

$$\boxed{P_G(B)=\frac12}$$

### Q3

> [!INDICATION]
> Compare la probabilité de gagner sur la branche blanche à la probabilité de gagner sur l’ensemble de l’arbre.

#### Solution

Si $B$ et $G$ étaient indépendants, apprendre que $B$ a eu lieu laisserait inchangée la probabilité de gain. Comme $P(B)>0$, cela se traduirait par $P_B(G)=P(G)$.

Or $P_B(G)=0{,}6$ et $P(G)=0{,}4$. **Les événements $B$ et $G$ sont dépendants.**

### Q4a

> [!INDICATION]
> Identifie l’épreuve élémentaire, son succès et le nombre de répétitions. Explique en quoi la remise des jetons après une partie permet de recommencer dans les mêmes conditions.

#### Solution

Une partie a deux issues au regard de $X$, le gain et la perte. C’est une épreuve de Bernoulli dont le succès est le gain et dont la probabilité de succès vaut $0{,}4$. Le sac est remis dans son état initial après chaque partie. Dans le modèle, les lancers et les tirages de parties différentes sont indépendants. Ainsi, les dix parties forment un schéma de Bernoulli et $X$ compte ses succès.

$$\boxed{X\sim\mathcal B(10;0{,}4)}$$

> [!PIEGE]
> La remise des jetons entre deux parties et l’absence de remise entre les deux tirages d’une même partie rouge interviennent à deux échelles différentes. Les essais de la loi binomiale sont les parties entières.

### Q4b

> [!INDICATION]
> Compte les façons de choisir les places des parties gagnées parmi les dix. Pour un tel choix, multiplie les probabilités des gains et des pertes.

#### Solution

Pour un choix de trois positions de gain, les trois facteurs de gain valent $0{,}4$ chacun et les sept facteurs de perte valent $0{,}6$ chacun. Il y a $\binom{10}{3}$ choix de ces positions. La formule de la loi binomiale donne

$$P(X=3)=\binom{10}{3}(0{,}4)^3(0{,}6)^7$$

$$P(X=3)=0{,}214990848$$

$$\boxed{P(X=3)\approx0{,}215}$$

### Q4c

> [!INDICATION]
> Passe par l’événement complémentaire. Détermine la dernière valeur entière de $X$ qui figure dans cet événement.

#### Solution

L’événement $X\ge4$ comprend la valeur 4. Les seules valeurs entières en dehors de cet événement sont 0, 1, 2 et 3.

$$P(X\ge4)=1-P(X\le3)$$

$$P(X\ge4)=1-\sum_{k=0}^{3}\binom{10}{k}(0{,}4)^k(0{,}6)^{10-k}$$

$$\boxed{P(X\ge4)\approx0{,}618}$$

**La probabilité que le joueur gagne au moins quatre de ses dix parties est d’environ 61,8 %.**

> [!METHODE]
> La fonction de calcul d’une probabilité binomiale cumulée jusqu’à un entier inclut cet entier. Vérifie donc la borne du complémentaire sur une liste de valeurs avant de saisir le calcul.

### Q5a

> [!INDICATION]
> Décris exactement ce qui se produit si le joueur échoue à gagner au moins une partie. Utilise l’indépendance pour calculer la probabilité de ce scénario.

#### Solution

Pour que le joueur ne gagne aucune partie, il doit perdre à chacune des $n$ répétitions. La probabilité de perdre une partie vaut $1-0{,}4$, soit $0{,}6$. Par indépendance, la probabilité de perdre les $n$ parties vaut $0{,}6^n$. L’événement contraire donne

$$\boxed{p_n=1-0{,}6^n}$$

### Q5b

> [!INDICATION]
> Isole la puissance dans l’inégalité de seuil, puis applique le logarithme.

> [!INDICATION]
> Vérifie le signe de $\ln(0{,}6)$ avant d’isoler $n$. Cherche ensuite le premier entier dans l’ensemble obtenu.

#### Solution

Le seuil $p_n\ge0{,}99$ équivaut à

$$0{,}6^n\le0{,}01$$

Le logarithme est strictement croissant sur les réels strictement positifs, donc

$$n\ln(0{,}6)\le\ln(0{,}01)$$

Comme $\ln(0{,}6)<0$, on change le sens de l’inégalité en divisant.

$$n\ge\frac{\ln(0{,}01)}{\ln(0{,}6)}$$

Le quotient vaut environ $9{,}015$. **Le premier entier admissible est 10.** En effet, $p_9=0{,}989922304$ est encore sous le seuil, tandis que $p_{10}=0{,}9939533824$ le dépasse.

> [!PIEGE]
> L’arrondi de $p_9$ au millième vaut $0{,}990$. Pour une comparaison de seuil, conserve la valeur exacte ou assez de décimales pour déterminer de quel côté elle se trouve.

## Exercice 2 (7 points)

## Partie A — Modèle discret de la quantité médicamenteuse

Le rang $n$ compte des périodes de trente minutes. La suite est définie par un état initial puis par la transformation appliquée sur chaque période.

**Rappel de cours.** Une baisse de 10 % correspond à un coefficient multiplicateur de $0{,}9$. Une suite donnée par une relation de récurrence se programme en mémorisant le terme courant et son rang. Enfin, toute suite croissante et majorée converge.

### Q1

> [!INDICATION]
> Calcule d’abord la quantité qui reste du premier milligramme après l’élimination, puis prends en compte l’apport.

#### Solution

Il reste $1-0{,}10$ du milligramme initial, soit 90 %. À cette quantité conservée s’ajoute une dose de $0{,}25$ mg.

$$u_1=0{,}9\times1+0{,}25$$

$$\boxed{u_1=1{,}15\ \mathrm{mg}}$$

### Q2

> [!INDICATION]
> Reprends le calcul d’une demi-heure en remplaçant la quantité de départ par celle au rang $n$.

#### Solution

Le stock au début de la période est de $u_n$ mg. Après élimination, il reste $0{,}9u_n$ mg. L’apport de $0{,}25$ mg porte la quantité à celle du rang suivant. Pour tout entier naturel $n$,

$$\boxed{u_{n+1}=0{,}9u_n+0{,}25}$$

### Q3a

> [!INDICATION]
> Vérifie les deux inégalités pour le premier couple de termes. Pour l’hérédité, identifie la fonction qui fait passer d’un terme au suivant.

> [!INDICATION]
> Applique cette fonction à la comparaison des deux termes, puis à leur comparaison avec 5. Compare l’image de 5 avec 5.

#### Solution

Au rang 0, les valeurs sont $u_0=1$ et $u_1=1{,}15$. On a bien $u_0\le u_1<5$.

Soit $n$ un entier naturel tel que $u_n\le u_{n+1}<5$. La fonction $g$ définie par $g(x)=0{,}9x+0{,}25$ est strictement croissante, car son coefficient directeur est positif. L’inégalité $u_n\le u_{n+1}$ entraîne donc

$$g(u_n)\le g(u_{n+1})$$

$$u_{n+1}\le u_{n+2}$$

De plus, en appliquant $g$ à $u_{n+1}<5$, on obtient

$$u_{n+2}<g(5)$$

$$g(5)=4{,}75$$

Comme $4{,}75<5$, la propriété est vérifiée au rang $n+1$. **Par récurrence, pour tout entier naturel $n$, on a $u_n\le u_{n+1}<5$.**

> [!METHODE]
> Pour réutiliser l’hypothèse de récurrence, écris les indices visés avant le calcul. Ici, les deux objectifs sont de comparer $u_{n+1}$ à $u_{n+2}$ et de majorer $u_{n+2}$. La même fonction croissante permet de traiter ces deux objectifs.

### Q3b

> [!INDICATION]
> Repère quelle inégalité de Q3a donne la monotonie et laquelle fournit une borne indépendante de $n$.

#### Solution

La comparaison de chaque terme avec le suivant montre que la suite $(u_n)$ est croissante. Tous les termes à partir de $u_1$ sont inférieurs à 5 et $u_0=1$ vérifie aussi cette borne. **La suite est croissante et majorée, donc elle converge.**

### Q4a

> [!INDICATION]
> Écris la condition qui signifie « le seuil reste à atteindre ». À l’intérieur de la boucle, utilise la relation de Q2.

#### Solution

Au début, `u` et `n` contiennent respectivement le terme de rang 0 et son rang. Tant que la valeur courante reste sous le seuil, on calcule le terme suivant et on incrémente le compteur.

```python
def efficace():
    u = 1
    n = 0
    while u < 1.8:
        u = 0.9 * u + 0.25
        n = n + 1
    return n
```

Chaque passage conserve le lien entre la valeur `u` et son rang `n`. Le test étant fait avant chaque passage, le rang renvoyé est celui du premier terme qui atteint ou dépasse $1{,}8$ mg.

### Q4b

> [!INDICATION]
> Calcule les termes successifs jusqu’à encadrer le seuil par deux valeurs consécutives. Convertis le rang trouvé en heures.

#### Solution

En itérant la relation à partir de $u_0=1$, les derniers termes utiles sont les suivants.

$$
\begin{array}{c|c}
\text{Rang } n & u_n \text{ en mg, au millième} \\ \hline
6 & 1{,}703 \\
7 & 1{,}783 \\
8 & 1{,}854
\end{array}
$$

Comme $u_7<1{,}8$ et que la suite est croissante, tous les rangs jusqu’à 7 laissent la quantité sous le seuil. Au rang 8, la quantité dépasse $1{,}8$ mg. **La fonction renvoie 8. Le médicament devient efficace au bout de huit demi-heures, soit 4 heures.**

### Q5a

> [!INDICATION]
> Pars de la définition de $v_{n+1}$ et substitue la relation de récurrence de $u_{n+1}$.

> [!INDICATION]
> Factorise pour retrouver l’expression de $v_n$ sans la développer.

#### Solution

Pour tout entier naturel $n$, la définition de $v_{n+1}$ et la relation de récurrence donnent

$$v_{n+1}=2{,}5-(0{,}9u_n+0{,}25)$$

$$v_{n+1}=2{,}25-0{,}9u_n$$

$$v_{n+1}=0{,}9(2{,}5-u_n)$$

$$\boxed{v_{n+1}=0{,}9v_n}$$

Le premier terme s’obtient en substituant $u_0=1$ dans la définition.

$$v_0=2{,}5-1$$

**La suite $(v_n)$ est géométrique de raison $0{,}9$ et de premier terme $1{,}5$.**

> [!METHODE]
> Dans une récurrence affine, cherche la valeur que l’application laisse fixe. Ici, appliquer $g$ à $2{,}5$ redonne $2{,}5$. La différence entre cette valeur fixe et le terme courant est multipliée par le coefficient directeur de $g$ à chaque étape.

### Q5b

> [!INDICATION]
> Écris le terme général de la suite géométrique avec son rang. Isole ensuite $u_n$ dans la définition de $v_n$.

#### Solution

Pour une suite géométrique de premier terme $v_0$ et de raison $q$, le terme de rang $n$ vaut $v_0q^n$. Ici,

$$v_n=1{,}5\times0{,}9^n$$

En reportant cette expression dans $u_n=2{,}5-v_n$, on obtient pour tout entier naturel $n$

$$\boxed{u_n=2{,}5-1{,}5\times0{,}9^n}$$

### Q5c

> [!INDICATION]
> Utilise le signe du terme retranché à $2{,}5$ pour obtenir une borne valable à chaque rang.

#### Solution

Le nombre $1{,}5\times0{,}9^n$ est strictement positif pour tout $n\in\mathbb N$. En conséquence, $u_n<2{,}5$. La borne $2{,}5$ mg est elle-même inférieure au seuil toxique. **La quantité reste sous 3 mg à toutes les dates du modèle discret.**

## Partie B — Modèle continu de la quantité médicamenteuse

Le temps $t$ est exprimé en heures et peut prendre toute valeur réelle positive ou nulle.

**Rappel de cours.** Le logarithme est strictement croissant sur $]0;+\infty[$ et $\ln(\mathrm e^a)=a$ pour tout réel $a$. Pour résoudre une inégalité avec une exponentielle, on isole d’abord celle-ci, puis on applique le logarithme aux deux membres s’ils sont strictement positifs.

### Q1

> [!INDICATION]
> Transforme les 45 minutes en fraction d’heure, puis évalue $f$ à la durée décimale obtenue.

#### Solution

Une heure compte 60 minutes. On peut donc exprimer la durée de 3 h 45 min par $3+\frac{45}{60}$ heures, soit $3{,}75$ h. Le calcul donne

$$f(3{,}75)=2{,}5-1{,}5\mathrm e^{-0{,}75}$$

$$f(3{,}75)\approx1{,}791\ \mathrm{mg}$$

**Au bout de 3 h 45 min, la quantité de médicament est encore inférieure au seuil d’efficacité de $1{,}8$ mg.**

> [!PIEGE]
> Dans une durée exprimée en heures décimales, les chiffres après la virgule représentent une fraction d’heure. Le nombre $3{,}45$ h correspond à 3 h 27 min.

### Q2

> [!INDICATION]
> Traduis l’efficacité par une inégalité large. Fais passer le terme exponentiel de l’autre côté pour lui donner un coefficient positif.

> [!INDICATION]
> Après le passage au logarithme, vérifie le signe du coefficient de $t$ avant de diviser.

#### Solution

Le médicament est efficace quand $f(t)\ge1{,}8$. Pour $t\ge0$, cette inégalité équivaut à

$$1{,}5\mathrm e^{-0{,}2t}\le0{,}7$$

En divisant par $1{,}5>0$, on obtient une condition équivalente.

$$\mathrm e^{-0{,}2t}\le\frac{7}{15}$$

Les deux membres sont strictement positifs. La croissance du logarithme donne l’inégalité équivalente

$$-0{,}2t\le\ln\left(\frac{7}{15}\right)$$

On divise par $-0{,}2$, ce qui inverse le sens de l’inégalité. Comme $\ln(7/15)=-\ln(15/7)$, on trouve

$$t\ge5\ln\left(\frac{15}{7}\right)$$

L’égalité est admise dans la condition d’efficacité. **Le premier instant est donc $5\ln\left(\frac{15}{7}\right)$ heures**, soit environ $3{,}8107$ h. La fraction $0{,}8107$ d’heure correspond à environ $48{,}64$ min. Cela donne **3 h 49 min à la minute près**.

### Q3

> [!INDICATION]
> Exprime les deux durées dans la même unité. Fais la différence avant d’arrondir en minutes.

#### Solution

Les huit demi-heures de la partie A représentent 4 h. Dans la partie B, l’instant calculé est $5\ln\left(\frac{15}{7}\right)$ heures. En minutes, l’écart vaut

$$60\left(4-5\ln\left(\frac{15}{7}\right)\right)\approx11{,}36$$

**Le seuil est atteint environ 11 minutes plus tôt dans le modèle continu.** Le temps continu permet de situer le franchissement entre 3 h 30 et 4 h. Dans le modèle discret, 4 h est la première date d’observation où la quantité calculée suffit.

## Exercice 3 (7 points)

Les coordonnées du cube permettent de relier un dessin en perspective à des calculs dans un repère orthonormé.

**Rappel de cours.** Les coordonnées de $\overrightarrow{UV}$ s’obtiennent en soustrayant celles de $U$ de celles de $V$. La longueur $UV$ est la racine carrée de la somme des carrés des coordonnées du vecteur. Un vecteur non nul est normal à un plan s’il est orthogonal à deux vecteurs non colinéaires de ce plan.

### Q1

> [!INDICATION]
> Pour chaque point, repère les deux coordonnées qui restent fixes le long d’une arête et la coordonnée qui donne la position sur cette arête.

> [!INDICATION]
> La coordonnée 3 en hauteur place un point sur la face du haut. Reporte ensuite les longueurs données comme des fractions d’une arête entière.

#### Solution

Les axes sont dirigés selon $\overrightarrow{AB}$, $\overrightarrow{AD}$ et $\overrightarrow{AE}$. La longueur d’une arête vaut 3.

- **$P$ se place sur $[AE]$, au tiers de l’arête depuis $A$.** Les deux coordonnées horizontales sont nulles et la cote vaut 1.
- **$Q$ se place sur $[EH]$, aux deux tiers de l’arête depuis $E$.** Sa cote vaut 3 et son abscisse est nulle. Sur $[EH]$, l’ordonnée varie de 0 à 3 en partant de $E$.
- **$R$ se place sur $[EF]$, au tiers de l’arête depuis $E$.** Sa cote vaut 3 et son ordonnée est nulle. Sur $[EF]$, l’abscisse varie de 0 à 3 en partant de $E$.

Pour annoter la figure en perspective, reporte ces fractions le long de chacune des arêtes représentées.

### Q2

> [!INDICATION]
> Identifie les deux côtés qui se rejoignent en $R$. Compare leurs longueurs au carré à l’aide du repère orthonormé.

#### Solution

Être isocèle en $R$ signifie que les deux côtés issus de $R$ ont la même longueur. Dans le repère orthonormé,

$$RP^2=(0-1)^2+(0-0)^2+(1-3)^2$$

$$RQ^2=(0-1)^2+(2-0)^2+(3-3)^2$$

Dans les deux cas, la somme vaut 5. Comme les longueurs sont positives, cette égalité donne $RP=RQ$. **Le triangle $PQR$ est isocèle en $R$.**

### Q3

> [!INDICATION]
> Choisis deux vecteurs de même origine parmi les trois points. Compare leurs coordonnées pour décider s’ils peuvent être proportionnels.

#### Solution

On prend les vecteurs issus de $P$.

$$\overrightarrow{PQ}=\begin{pmatrix}0\\2\\2\end{pmatrix}$$

$$\overrightarrow{PR}=\begin{pmatrix}1\\0\\2\end{pmatrix}$$

Le vecteur $\overrightarrow{PQ}$ est non nul et tout multiple de ce vecteur a sa première coordonnée nulle. La première coordonnée de $\overrightarrow{PR}$ vaut 1. Les deux vecteurs sont donc non colinéaires, ce qui montre que $P$, $Q$ et $R$ sont non alignés. **Ils définissent un unique plan.**

### Q4a

> [!INDICATION]
> Réutilise les deux directions du plan trouvées en Q3 et calcule leurs produits scalaires avec le vecteur proposé.

#### Solution

Dans un repère orthonormé, le produit scalaire est la somme des produits des coordonnées de même rang.

$$\vec u\cdot\overrightarrow{PQ}=2\times0+1\times2-1\times2$$

$$\vec u\cdot\overrightarrow{PR}=2\times1+1\times0-1\times2$$

Ces deux produits valent 0. Comme $\vec u$ est non nul et orthogonal aux deux directions non colinéaires $\overrightarrow{PQ}$ et $\overrightarrow{PR}$, **il est normal au plan $(PQR)$.**

### Q4b

> [!INDICATION]
> Les coordonnées d’un vecteur normal fixent les coefficients de $x$, $y$ et $z$. Pour trouver la constante, impose que l’équation soit vérifiée par un point du plan.

#### Solution

Avec $\vec u$ pour vecteur normal, une équation de $(PQR)$ s’écrit $2x+y-z+c=0$. Le point $P(0;0;1)$ appartient au plan. Ses deux premières coordonnées nulles simplifient le calcul de la constante.

$$-1+c=0$$

Donc $c=1$ et une équation cartésienne du plan est

$$\boxed{2x+y-z+1=0}$$

### Q4c

> [!INDICATION]
> Trouve le vecteur directeur de la perpendiculaire au plan, puis écris le déplacement à partir de $E$ comme un multiple réel de ce vecteur.

#### Solution

La droite $(d)$ a pour vecteur directeur $\vec u$, qui est normal au plan. Un point $M(x;y;z)$ appartient à cette droite quand $\overrightarrow{EM}=t\vec u$ pour un réel $t$. À partir de $E(0;0;3)$, on obtient

$$\boxed{\begin{cases}
x=2t\\
y=t\\
z=3-t
\end{cases}}$$

Le paramètre $t=0$ redonne le point $E$.

### Q4d

> [!INDICATION]
> Pour déterminer l’intersection de la droite et du plan, remplace les trois coordonnées de l’équation du plan par les expressions de Q4c.

#### Solution

Le projeté orthogonal se trouve sur la droite $(d)$ et sur le plan $(PQR)$. En injectant les coordonnées paramétriques dans l’équation du plan,

$$2(2t)+t-(3-t)+1=0$$

$$6t-2=0$$

$$t=\frac13$$

Pour ce paramètre, le point de $(d)$ est $L\left(\frac23;\frac13;\frac83\right)$. Le calcul donne un unique point commun et $(d)$ est perpendiculaire au plan. **Le point $L$ est bien le projeté orthogonal de $E$ sur $(PQR)$.**

### Q4e

> [!INDICATION]
> La distance à un plan se mesure le long de sa perpendiculaire. Calcule la distance de $E$ au point trouvé à la question précédente.

#### Solution

La distance du point $E$ au plan est la longueur $EL$. On applique la formule de la distance dans un repère orthonormé.

$$EL=\sqrt{\left(\frac23\right)^2+\left(\frac13\right)^2+\left(\frac83-3\right)^2}$$

La somme sous la racine vaut $\frac69$, d’où

$$\boxed{EL=\frac{\sqrt6}{3}\ \text{unité de longueur}}$$

> [!METHODE]
> Pour tout autre point $M$ du plan, le triangle $ELM$ est rectangle en $L$. Le théorème de Pythagore donne $EM^2=EL^2+LM^2$ et explique pourquoi $EL$ est la plus courte distance.

### Q5

> [!INDICATION]
> Observe la cote des trois sommets de la base. Repère des côtés perpendiculaires dans ce plan et la direction de la hauteur issue de $P$.

> [!INDICATION]
> La hauteur joint $P$ à un point de la base ayant les mêmes coordonnées horizontales que lui.

#### Solution

Comme $E$, $Q$ et $R$ ont pour cote 3, le plan de la base est le plan horizontal d’équation $z=3$.

Les côtés $EQ$ et $ER$ sont portés par les directions des ordonnées et des abscisses. Ils sont donc perpendiculaires et mesurent respectivement 2 et 1. L’aire du triangle rectangle en $E$ est

$$\mathcal A(EQR)=\frac{2\times1}{2}$$

Le segment $[PE]$ est vertical. Comme $E$ est dans le plan de la base, c’est le pied de la hauteur issue de $P$. On a $EP=2$, par différence des cotes. La formule du volume donne

$$V=\frac13\times\mathcal A(EQR)\times EP$$

$$\boxed{V=\frac23\ \text{unité de volume}}$$

### Q6

> [!INDICATION]
> Conserve le volume précédent en choisissant $PQR$ comme base. Quelle longueur représente désormais la hauteur correspondante ?

#### Solution

Le sommet opposé à la base $PQR$ est $E$. La hauteur vaut donc la distance de $E$ à $(PQR)$, déterminée en Q4e. Le volume est celui du même tétraèdre, calculé en Q5. On isole l’aire dans la formule.

$$\mathcal A(PQR)=\frac{3V}{EL}$$

$$\mathcal A(PQR)=\frac{3\times\frac23}{\frac{\sqrt6}{3}}$$

La dernière fraction vaut $\frac6{\sqrt6}$, donc

$$\boxed{\mathcal A(PQR)=\sqrt6\ \text{unités d’aire}}$$

> [!METHODE]
> Calcule le volume avec la base la plus simple à mesurer. En changeant de base, identifie à nouveau le sommet opposé et la distance de ce sommet au plan de la base.

## Exercice 4 (7 points)

## Partie A

On identifie les paramètres de $f$ grâce à une ordonnée et à un coefficient directeur.

**Rappel de cours.** Le nombre dérivé au point d’abscisse $x_0$ est le coefficient directeur de la tangente en ce point. Si $u$ est strictement positive et dérivable, la dérivée de $\ln(u)$ est $\frac{u'}{u}$.

### Q1

> [!INDICATION]
> Lis l’ordonnée du point de contact. Pour obtenir la dérivée, calcule un rapport de différences à l’aide des deux points de la tangente.

#### Solution

Le point de contact $A$ appartient à la courbe et son abscisse vaut 1. Son ordonnée est 3.

$$\boxed{f(1)=3}$$

La tangente passe par $A(1;3)$ et $B(3;5)$. La différence d’ordonnées de $A$ à $B$ est de deux unités pour une différence d’abscisses de deux unités. On obtient

$$f'(1)=\frac{5-3}{3-1}$$

$$\boxed{f'(1)=1}$$

> [!PIEGE]
> Pour lire une pente dans un repère orthogonal, utilise les coordonnées et les échelles des axes. Sur ce graphique, $B$ sert à mesurer la pente de la tangente. Les données sur la courbe en $x=1$ viennent de $A$.

### Q2a

> [!INDICATION]
> Identifie la fonction à l’intérieur du logarithme et dérive-la séparément.

#### Solution

Posons $u(x)=ax^2+1$. Comme $a$ est positif, $u(x)\ge1$ pour tout réel $x$. Sa dérivée vaut $2ax$. Le logarithme composé est donc dérivable partout et la dérivée de la constante $b$ vaut zéro.

$$\boxed{f'(x)=\frac{2ax}{ax^2+1}}$$

### Q2b

> [!INDICATION]
> L’information sur la dérivée en 1 fournit une équation pour $a$. Utilise ensuite celle sur l’ordonnée au point de contact.

#### Solution

On traduit d’abord le coefficient directeur par $f'(1)=1$. En substituant $x=1$ dans la dérivée,

$$\frac{2a}{a+1}=1$$

Le dénominateur $a+1$ est positif. La multiplication donne $2a=a+1$ et donc $a=1$. On reporte cette valeur dans $f(1)=3$.

$$\ln(2)+b=3$$

**Les deux paramètres sont $a=1$ et $b=3-\ln(2)$.**

## Partie B

La formule de $f$ est donnée dans cette partie. Le tableau des variations permettra de compter les solutions de $f(x)=k$ selon la hauteur $k$.

**Rappel de cours.** La parité se vérifie sur un domaine symétrique en comparant $f(-x)$ et $f(x)$. Sur un intervalle, la continuité assure que toutes les valeurs entre deux valeurs prises sont atteintes. La stricte monotonie assure l’unicité pour chaque valeur atteinte.

### Q1

> [!INDICATION]
> Remplace $x$ par son opposé et observe ce qui arrive au carré sous le logarithme.

#### Solution

Le domaine de définition est $\mathbb R$, qui est symétrique par rapport à 0. Pour tout réel $x$,

$$f(-x)=\ln\bigl((-x)^2+1\bigr)+3-\ln(2)$$

Le carré de $-x$ vaut $x^2$, donc $f(-x)=f(x)$. **La fonction $f$ est paire.** Sa courbe est symétrique par rapport à l’axe des ordonnées.

### Q2

> [!INDICATION]
> Commence par la limite de $x^2+1$ à chaque extrémité du domaine, puis utilise la limite du logarithme.

#### Solution

Le carré $x^2$ tend vers $+\infty$ que $x$ tende vers $+\infty$ ou vers $-\infty$.

Dans les deux cas, $x^2+1$ tend vers $+\infty$.

Comme $\ln(s)$ tend vers $+\infty$ lorsque $s$ tend vers $+\infty$, on obtient par composition et addition de la constante

$$\boxed{\lim_{x\to-\infty}f(x)=+\infty}$$

$$\boxed{\lim_{x\to+\infty}f(x)=+\infty}$$

### Q3

> [!INDICATION]
> Calcule d’abord la dérivée du logarithme composé. Repère ensuite quel facteur commande le signe de la dérivée.

> [!INDICATION]
> Ajoute les limites de Q2 aux extrémités du tableau et calcule la valeur de $f$ au point où son sens de variation change.

#### Solution

L’argument $x^2+1$ est strictement positif. Sa dérivée vaut $2x$ et la dérivée de la partie constante vaut zéro. Pour tout réel $x$,

$$\boxed{f'(x)=\frac{2x}{x^2+1}}$$

Le dénominateur reste strictement positif. Le numérateur est négatif sur $]-\infty;0[$, nul en 0 et positif sur $]0;+\infty[$. La fonction décroît donc strictement jusqu’à 0 puis croît strictement après 0. Comme $\ln(1)=0$, elle admet le minimum exact $3-\ln(2)$ atteint en 0.

$$
\begin{array}{c|ccccc}
x & -\infty & & 0 & & +\infty \\ \hline
f'(x) & & - & 0 & + & \\ \hline
f(x) & +\infty & \searrow & 3-\ln(2) & \nearrow & +\infty
\end{array}
$$

### Q4

> [!INDICATION]
> Imagine une droite horizontale de hauteur $k$ qui se déplace. Sur chaque intervalle de stricte monotonie, combien de fois peut-elle couper la courbe ?

> [!INDICATION]
> Étudie séparément le niveau du minimum et les niveaux qui se trouvent de chaque côté.

#### Solution

Au-dessus du minimum $3-\ln(2)$, la continuité et les limites infinies donnent une solution de chaque côté de 0, par le théorème des valeurs intermédiaires. La stricte monotonie de $f$ sur chacun de ces intervalles donne l’unicité de la solution de ce côté. À la hauteur du minimum, seul $x=0$ est solution. En dessous de ce minimum, l’ensemble des solutions est vide.

**L’équation admet exactement deux solutions pour**

$$\boxed{k>3-\ln(2)}$$

### Q5

> [!INDICATION]
> Isole le logarithme en $x$, transforme la somme de logarithmes constants en un seul logarithme et utilise l’injectivité.

#### Solution

On part de l’équation $f(x)=3+\ln(2)$. En isolant le logarithme qui dépend de $x$, on obtient

$$\ln(x^2+1)=2\ln(2)$$

Comme $2\ln(2)=\ln(4)$ et que $x^2+1>0$, l’injectivité de $\ln$ donne l’équation équivalente

$$x^2+1=4$$

$$x^2=3$$

Les deux racines réelles donnent

$$\boxed{\mathcal S=\{-\sqrt3;\sqrt3\}}$$

## Partie C

On passe du sens de variation à la convexité, en dérivant une seconde fois.

**Rappel de cours.** Pour une fonction deux fois dérivable, la dérivée seconde positive ou nulle sur un intervalle caractérise la convexité sur cet intervalle. Un changement de signe de $f''$ au voisinage d’un point indique un changement de convexité et donne un point d’inflexion.

### Q1

> [!INDICATION]
> Repère les endroits où la courbe passe d’un arc tourné vers le haut à un arc tourné vers le bas, ou inversement.

> [!INDICATION]
> Observe la position de la courbe par rapport à la tangente tracée de part et d’autre de $A$. Utilise aussi la symétrie visible de la courbe.

#### Solution

Sur le graphique de la page 7, la courbe passe du dessus de la tangente $(AB)$ au-dessous en traversant $A$. L’arc central est tourné vers le haut et l’arc à sa droite vers le bas. Par symétrie, on observe à gauche un changement en sens inverse. **On conjecture deux points d’inflexion, d’abscisses $-1$ et $1$.** Ces valeurs sont aussi déductibles du changement de signe de $1-x^2$ dans la formule de Q2.

### Q2

> [!INDICATION]
> Reprends la dérivée première et identifie le numérateur et le dénominateur avant d’appliquer la règle de dérivation d’un quotient.

#### Solution

La dérivée première est $f'(x)=\frac{2x}{x^2+1}$. Le numérateur $2x$ a pour dérivée 2. Le dénominateur $x^2+1$, toujours strictement positif, a pour dérivée $2x$. On applique la formule de dérivation d’un quotient.

$$f''(x)=\frac{2(x^2+1)-(2x)(2x)}{(x^2+1)^2}$$

En simplifiant le numérateur pour tout réel $x$, on obtient

$$\boxed{f''(x)=\frac{2(1-x^2)}{(x^2+1)^2}}$$

### Q3

> [!INDICATION]
> Détermine le signe du numérateur sur les intervalles délimités par ses racines. Pour la convexité, recherche le signe positif ou nul.

#### Solution

Le dénominateur $(x^2+1)^2$ est strictement positif pour tout réel $x$. Le signe de $f''(x)$ est donc celui de $1-x^2$. Cette expression est strictement positive sur $]-1;1[$, nulle aux deux bornes et strictement négative de part et d’autre.

La convexité s’étend sur tout l’intervalle fermé. Tout intervalle qui le prolonge contient une portion où $f''$ est strictement négative, donc où $f$ est strictement concave.

$$\boxed{\text{Le plus grand intervalle de convexité est }[-1;1].}$$

Les changements de signe aux deux bornes confirment les points d’inflexion conjecturés en Q1.

## Bilan

- **Probabilités.** Dans l’exercice 1, Q2b entraîne à reconnaître l’événement conditionnant. Q4c et Q5a illustrent deux usages de l’événement complémentaire. En Q5b, le signe du logarithme fixe le sens de l’inégalité avant le passage au plus petit entier.
- **Suites et fonctions.** Refaire la récurrence de l’exercice 2, partie A, Q3a, en établissant séparément l’ordre des termes et la majoration. Le changement de suite de Q5a se réutilise chaque fois qu’un écart à une valeur fixe suit une progression géométrique. Dans la partie B, convertir une fraction d’heure en minutes après avoir déterminé le temps exact.
- **Géométrie.** Dans l’exercice 3, Q4a à Q4e relient vecteur normal, droite perpendiculaire, intersection et distance. Les deux dernières questions réutilisent la formule du volume avec deux bases distinctes. Pour chacune, associer la hauteur au sommet opposé.
- **Analyse.** Dans l’exercice 4, la partie A distingue l’ordonnée d’un point et la pente de la tangente en ce point. La partie B utilise le tableau de variations pour compter les antécédents d’un niveau. La partie C demande le signe de la dérivée seconde pour justifier la convexité et les inflexions.
