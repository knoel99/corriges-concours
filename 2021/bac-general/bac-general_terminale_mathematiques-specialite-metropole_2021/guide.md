# Bac général Terminale — Mathématiques (spécialité) — Métropole 2021 · Corrigé guidé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | GPT-6.2 Sol | max · standard | non renseignée | — |
| Révision | GPT-6.3 Astra | ultra · standard | 15/12/2026 | [voir le diff](https://github.com/knoel99/corriges-concours/commit/cc2d73702ae630c3a4c6fe9f9e6bc4a9a1e8deee#diff-14c397a92800c5ba93cf123218816e3a4315d1e1d117688e016fabfd36d7599a) |

## Présentation du sujet

Le sujet du 7 juin 2021 dure quatre heures. L’énoncé autorise les calculatrices avec mode examen actif et les modèles de type collège sans mémoire. Le candidat traite les exercices 1, 2 et 3 et indique sur sa copie lequel des exercices A ou B il a choisi. Le corrigé traite les deux options.

- **Exercice 1 (4 points).** QCM sur les dérivées, la convexité et la croissance comparée. Le numéro et la lettre de chaque réponse suffisent sur la copie.
- **Exercice 2 (5 points).** Deux parties indépendantes sur les probabilités conditionnelles et la loi binomiale.
- **Exercice 3 (6 points).** Comparaison de deux modèles de décongélation, étude d’une suite et seuil en Python.
- **Exercice au choix (5 points).** Géométrie de l’espace dans l’option A, équation différentielle et étude de fonction dans l’option B.

La dérivée du QCM, les premières questions de probabilités et les premiers termes de la suite sont accessibles dès la première lecture. On peut viser environ 25 minutes pour le QCM, une heure pour les probabilités, une heure et quart pour la modélisation et une heure pour l’option. Cela laisse vingt minutes pour relire les justifications et contrôler les arrondis.

## Exercice 1 — QCM

**Rappel de cours.** Sur un intervalle, le signe de la dérivée première détermine le sens de variation. Une dérivée seconde positive sur tout l’intervalle suffit à établir la convexité.

### Q1

> [!INDICATION]
> Identifier le numérateur et le dénominateur, puis appliquer la règle de dérivation du quotient. Penser à la dérivée de l’exposant.

#### Solution

La dérivée de $x\mapsto\mathrm{e}^{2x}$ est $x\mapsto 2\mathrm{e}^{2x}$. Pour $x>0$, la règle du quotient donne

$$f'(x)=\frac{2x\mathrm{e}^{2x}-\mathrm{e}^{2x}}{x^2}.$$

Après factorisation, on obtient la **réponse c**.

$$\boxed{f'(x)=\frac{\mathrm{e}^{2x}(2x-1)}{x^2}}$$

### Q2

> [!INDICATION]
> Repérer dans la dérivée le seul facteur qui peut changer de signe. Déterminer de quel côté de son zéro ce facteur est négatif.

#### Solution

Pour $x>0$, l’exponentielle et le dénominateur sont strictement positifs, donc $f'(x)$ a le signe de $2x-1$. La dérivée est négative sur $]0;\frac12[$, nulle en $\frac12$ et positive sur $]\frac12;+\infty[$.

La fonction décroît strictement jusqu’à $\frac12$, puis croît strictement sur le reste du domaine.

**Réponse c. La fonction $f$ admet un minimum en $\frac12$.**

### Q3

> [!INDICATION]
> Mettre le quotient sous une forme à laquelle s’applique directement une limite de croissance comparée. On peut utiliser comme nouvelle variable l’exposant de l’exponentielle.

#### Solution

Posons $t=2x$. Le dénominateur $x$ s’écrit alors $t/2$, d’où

$$f(x)=2\,\frac{\mathrm{e}^t}{t}.$$

Le théorème de croissance comparée donne

$$\lim_{t\to+\infty}\frac{\mathrm{e}^t}{t}=+\infty.$$

Puisque $t$ tend vers $+\infty$ avec $x$ et que le facteur 2 est positif, on retient la **réponse a**.

$$\boxed{\lim_{x\to+\infty}f(x)=+\infty}$$

### Q4

> [!INDICATION]
> Mettre le trinôme de l’expression fournie pour $f''$ sous forme canonique. Examiner ensuite le signe des autres facteurs sur le domaine.

#### Solution

Le trinôme se récrit

$$2x^2-2x+1=2\left(x-\frac12\right)^2+\frac12.$$

Le carré est positif ou nul et la constante est positive. Les autres facteurs de $f''(x)$ sont strictement positifs pour $x>0$. La dérivée seconde est donc strictement positive sur tout l’intervalle.

**Réponse b. La fonction $f$ est convexe sur $]0;+\infty[$.**

> [!METHODE]
> Dans la forme canonique, on déduit le signe du trinôme lorsque le terme au carré, coefficient compris, et la constante ont le même signe.

## Exercice 2 — Partie I

**Rappel de cours.** On note $p_A(B)$ la probabilité de $B$ sachant $A$. Dans un arbre pondéré, la probabilité d’un chemin est le produit de ses poids. Lorsqu’un événement peut se produire par plusieurs chemins incompatibles, sa probabilité est la somme de leurs probabilités.

### Q1

> [!INDICATION]
> Faire partir de la racine les deux états possibles de la pièce. Ajouter à chacun les deux résultats possibles du test.

> [!INDICATION]
> Pour placer un nombre donné, repérer sur l’arbre l’événement qui suit le mot « sachant ». Compléter ensuite les branches par somme à 1.

#### Solution

On place $0{,}98$ sur la branche du test positif pour une pièce défectueuse et $0{,}97$ sur celle du test négatif pour une pièce non défectueuse. Dans chaque paire de branches, l’autre poids se déduit par complément à 1.

```text
Pièce choisie au hasard
├── Pièce défectueuse (0,05)
│   ├── Test positif (0,98)
│   └── Test négatif (0,02)
└── Pièce non défectueuse (0,95)
    ├── Test positif (0,03)
    └── Test négatif (0,97)
```

### Q2

> [!INDICATION]
> **a.** Suivre le chemin qui satisfait les deux conditions de l’événement demandé.

> [!INDICATION]
> **b.** Repérer tous les chemins qui aboutissent à un résultat positif, puis utiliser la formule des probabilités totales.

#### Solution

**a.** Sur le chemin recherché, on passe par $D$ puis par $T$. On multiplie les deux poids.

$$p(D\cap T)=p(D)\,p_D(T).$$

$$p(D\cap T)=0{,}05\times0{,}98.$$

$$\boxed{p(D\cap T)=0{,}049}$$

**b.** La partition en $D$ et $\overline D$ permet d’additionner les probabilités d’un vrai positif et d’un faux positif.

$$p(T)=p(D\cap T)+p(\overline D\cap T).$$

$$p(\overline D\cap T)=0{,}95\times0{,}03.$$

$$p(T)=0{,}049+0{,}0285.$$

$$\boxed{p(T)=0{,}0775}$$

### Q3

> [!INDICATION]
> Identifier le groupe de pièces parmi lequel on calcule la proportion de pièces défectueuses. En déduire le dénominateur et le numérateur du quotient, puis comparer au seuil de l’énoncé.

#### Solution

La valeur prédictive positive est la proportion de pièces défectueuses parmi les tests positifs. Comme $p(T)>0$, on peut écrire

$$p_T(D)=\frac{p(D\cap T)}{p(T)}.$$

$$p_T(D)=\frac{0{,}049}{0{,}0775}.$$

$$\boxed{p_T(D)\approx 0{,}6323}$$

Cela représente environ $63{,}23\,\%$ des pièces dont le test est positif. La valeur est inférieure à $0{,}95$. **Le test échoue au critère d’efficacité fixé.**

> [!PIEGE]
> Le passage de $p_D(T)$ à $p_T(D)$ change la population de référence. Dans le premier cas, on se place parmi les pièces défectueuses. Dans le second, on se place parmi les pièces dont le test est positif, y compris les faux positifs.

## Exercice 2 — Partie II

**Rappel de cours.** La loi binomiale est la loi du nombre de succès dans une série d’épreuves de Bernoulli indépendantes, avec une probabilité de succès constante.

### Q1

> [!INDICATION]
> Choisir ce qui constitue un succès. Expliquer ce que l’assimilation à un tirage avec remise implique pour les répétitions.

#### Solution

Un succès est l’obtention d’une pièce défectueuse, avec probabilité $0{,}05$ à chaque tirage. La remise rend les 20 épreuves indépendantes. Puisque $X$ compte les succès,

$$\boxed{X\sim\mathcal{B}(20\,;0{,}05)}$$

### Q2

> [!INDICATION]
> Commencer par traduire « au moins une » en événement portant sur $X$. Chercher un événement contraire qui se ramène à une seule valeur de $X$.

#### Solution

Notons $B$ l’événement « au moins une pièce défectueuse ». Son contraire correspond à $X=0$. Sa probabilité est le produit des 20 probabilités de tirer une pièce non défectueuse, puisque les tirages sont indépendants.

$$p(B)=1-p(\overline B).$$

$$p(B)=1-0{,}95^{20}.$$

Le calcul fournit environ $0{,}6415$. Au centième près,

$$\boxed{p(B)\approx 0{,}64}$$

### Q3

> [!INDICATION]
> Utiliser les deux paramètres de la loi pour calculer son espérance. Traduire ensuite ce nombre dans le contexte d’échantillons répétés.

#### Solution

Pour une loi binomiale de paramètres $n$ et $p$, l’espérance est $np$.

$$\mathrm{E}(X)=20\times0{,}05.$$

$$\boxed{\mathrm{E}(X)=1}$$

**Sur un grand nombre d’échantillons de 20 pièces, on s’attend à une pièce défectueuse en moyenne par échantillon.** Un échantillon donné peut par exemple n’en contenir aucune, comme l’illustre le calcul de la question précédente.

## Exercice 3 — I. Premier modèle

**Rappel de cours.** Dans un modèle affine, le coefficient directeur mesure l’accroissement de la grandeur par unité de temps. On le calcule en divisant l’écart entre deux mesures par le temps écoulé entre elles.

### Q1

> [!INDICATION]
> Déterminer l’augmentation par minute à partir de l’écart entre les deux températures données.

> [!INDICATION]
> Une fois la température à 25 minutes calculée, la comparer à celle du milieu dans lequel les gâteaux se réchauffent.

#### Solution

Notons $\theta(t)$ la température au bout de $t$ minutes. Le coefficient directeur $a$ est la hausse des dix premières minutes rapportée à leur durée.

$$a=\frac{1{,}3-(-19)}{10}.$$

L’augmentation est de $2{,}03$ degrés par minute et la température à l’instant initial est de $-19\,{}^\circ\mathrm{C}$. On obtient

$$\theta(t)=-19+2{,}03t.$$

$$\theta(25)=-19+2{,}03\times25.$$

$$\boxed{\theta(25)=31{,}75\,{}^\circ\mathrm{C}}$$

Le modèle prévoit un dépassement de la température ambiante de $25\,{}^\circ\mathrm{C}$, alors que l’échange thermique se fait avec l’air de la terrasse. **Le modèle affine est inadapté à 25 minutes.**

> [!METHODE]
> Pour juger une extrapolation, on confronte le résultat aux contraintes physiques, ici la température du milieu.

## Exercice 3 — II. Second modèle

La variation par minute dépend de l’écart à la température ambiante. On étudie la suite par récurrence, puis on calcule l’écart à un rang donné grâce à une suite géométrique.

### Q1

> [!INDICATION]
> Isoler $T_{n+1}$, puis regrouper les termes qui multiplient $T_n$.

#### Solution

Pour un entier naturel $n$, on ajoute $T_n$ aux deux membres.

$$T_{n+1}=T_n-0{,}06(T_n-25).$$

On distribue le facteur $-0{,}06$ et on regroupe.

$$T_{n+1}=(1-0{,}06)T_n+0{,}06\times25.$$

$$\boxed{T_{n+1}=0{,}94T_n+1{,}5}$$

### Q2

> [!INDICATION]
> Appliquer deux fois la relation de récurrence en partant de la température initiale. Garder la valeur exacte de $T_1$ pour calculer $T_2$.

#### Solution

À la sortie du congélateur, $T_0=-19$. La relation de récurrence donne

$$T_1=0{,}94\times(-19)+1{,}5.$$

$$T_1=-16{,}36.$$

Au rang suivant, on conserve la valeur exacte.

$$T_2=0{,}94\times(-16{,}36)+1{,}5.$$

$$T_2=-13{,}8784.$$

Au dixième de degré près,

$$\boxed{T_1\approx-16{,}4\,{}^\circ\mathrm{C}}$$

$$\boxed{T_2\approx-13{,}9\,{}^\circ\mathrm{C}}$$

### Q3

> [!INDICATION]
> Vérifier la borne au rang 0, puis supposer qu’elle est vérifiée à un rang $n$ quelconque. Utiliser la relation de récurrence pour tester la même borne au rang $n+1$.

> [!INDICATION]
> Comparer la température suivante avec la valeur que la relation de récurrence donnerait si le terme précédent valait exactement la température ambiante. Examiner le signe du coefficient de $T_n$.

#### Solution

On démontre par récurrence la propriété stricte $T_n<25$, qui entraîne la borne demandée. À l’initialisation, $T_0=-19$ est bien inférieur à 25.

Pour l’hérédité, supposons $T_n<25$ à un rang $n$. On multiplie par $0{,}94$, qui est positif, puis on ajoute $1{,}5$.

$$T_{n+1}<0{,}94\times25+1{,}5.$$

$$0{,}94\times25+1{,}5=25.$$

On a donc $T_{n+1}<25$. Par récurrence, la propriété stricte est vraie à tout rang. Pour tout entier naturel $n$,

$$\boxed{T_n\le25}$$

Le résultat était prévisible. La chaleur échangée avec l’air de la terrasse fait monter la température des gâteaux vers $25\,{}^\circ\mathrm{C}$.

### Q4

> [!INDICATION]
> Étudier $T_{n+1}-T_n$ en repartant de la relation donnée dans l’énoncé. Utiliser l’inégalité prouvée par récurrence.

#### Solution

La variation entre deux rangs consécutifs est

$$T_{n+1}-T_n=0{,}06(25-T_n).$$

La récurrence donne un écart $25-T_n$ strictement positif. Ainsi, $T_{n+1}>T_n$ pour tout $n\in\mathbb{N}$. **La suite $(T_n)$ est strictement croissante.**

> [!METHODE]
> Quand la relation initiale donne déjà la différence entre deux termes consécutifs, son étude de signe permet d’obtenir les variations avant même de calculer le terme général.

### Q5

> [!INDICATION]
> Combiner les résultats des deux questions précédentes. Quel théorème permet de conclure à l’existence d’une limite finie ?

#### Solution

Les questions 3 et 4 montrent que $(T_n)$ est majorée par 25 et croissante. Le théorème de convergence des suites monotones donne **la convergence de $(T_n)$**. Sa limite est au plus égale à 25.

### Q6

> [!INDICATION]
> **a.** Remplacer $T_{n+1}$ par son expression dans la définition de $U_{n+1}$. Factoriser pour faire apparaître l’écart $T_n-25$.

> [!INDICATION]
> **b.** Écrire le terme général d’une suite géométrique à partir de son terme de rang 0, puis revenir à la température.

> [!INDICATION]
> **c.** Examiner la place de la raison par rapport à 1. Que devient sa puissance lorsque le rang grandit ?

#### Solution

**a.** On retranche 25 dans la relation de récurrence.

$$U_{n+1}=0{,}94T_n+1{,}5-25.$$

Le terme constant $1{,}5-25$ vaut $0{,}94$ fois $-25$.

$$U_{n+1}=0{,}94(T_n-25).$$

$$U_{n+1}=0{,}94U_n.$$

**La suite $(U_n)$ est géométrique de raison $0{,}94$.** Le premier terme se calcule par $U_0=T_0-25$.

$$\boxed{U_0=-44}$$

**b.** La formule du terme général d’une suite géométrique donne

$$U_n=-44\times0{,}94^n.$$

La température s’obtient en ajoutant 25 à l’écart. Pour tout entier naturel $n$,

$$\boxed{T_n=-44\times0{,}94^n+25}$$

**c.** La raison $0{,}94$ appartient à $]0;1[$, donc $0{,}94^n$ tend vers 0.

$$\boxed{\lim_{n\to+\infty}T_n=25}$$

**La température des gâteaux s’approche par valeurs inférieures des $25\,{}^\circ\mathrm{C}$ de la terrasse.**

> [!METHODE]
> Pour une récurrence affine $v_{n+1}=av_n+b$ avec $a\ne1$, résoudre $L=aL+b$. En retranchant cette égalité à la relation de récurrence, on obtient une relation géométrique pour les écarts $v_n-L$.

### Q7

> [!INDICATION]
> **a.** Convertir la durée donnée en rang de la suite. Utiliser l’expression explicite et effectuer l’arrondi en fin de calcul.

> [!INDICATION]
> **b.** Isoler la puissance dans la condition $T_n\ge10$. Un logarithme ou une table de valeurs de la suite permettent de repérer les deux minutes qui encadrent le seuil.

> [!INDICATION]
> **c.** Faire correspondre la variable $T$ à la température du rang courant. Déterminer la condition qui doit être vraie tant qu’on a besoin de passer au rang suivant.

#### Solution

**a.** Une demi-heure correspond au rang 30.

$$T_{30}=25-44\times0{,}94^{30}.$$

$$T_{30}\approx18{,}12\,{}^\circ\mathrm{C}.$$

**La température après une demi-heure est de $18\,{}^\circ\mathrm{C}$ à l’entier le plus proche.**

**b.** Dans la condition $T_n\ge10$, on isole la puissance en divisant par 44. On obtient l’inégalité équivalente

$$0{,}94^n\le\frac{15}{44}.$$

Le logarithme naturel est croissant. Comme $\ln(0{,}94)$ est négatif, la division par ce nombre inverse le sens de l’inégalité.

$$n\ge\frac{\ln(15/44)}{\ln(0{,}94)}.$$

Le quotient vaut environ $17{,}392$. Vérifions les températures aux deux rangs voisins.

$$T_{17}\approx9{,}63\,{}^\circ\mathrm{C}.$$

$$T_{18}\approx10{,}55\,{}^\circ\mathrm{C}.$$

Si l’on suppose que la température augmente de façon continue entre les relevés, **le seuil de $10\,{}^\circ\mathrm{C}$ se situe entre 17 et 18 minutes après la sortie du congélateur.** La première minute entière où la température atteint ou dépasse le seuil est la 18e.

**c.** On initialise les variables au rang 0. Chaque tour calcule la température suivante puis augmente le rang d’une unité.

```python
def seuil():
    n = 0
    T = -19
    while T < 10:
        T = 0.94 * T + 1.5
        n = n + 1
    return n
```

Au moment du test, $T$ contient $T_n$. Les rangs sont testés dans l’ordre, jusqu’à ce que $T_n\ge10$. Les valeurs de la question b garantissent que la boucle s’arrête. **Le programme renvoie 18.**

> [!PIEGE]
> L’égalité au seuil satisfait déjà la condition demandée. La boucle doit continuer uniquement tant que la température est strictement inférieure à 10.

## Exercice A — Géométrie de l’espace

**Rappels de cours.** Dans un repère orthonormé, le carré de la norme d’un vecteur est la somme des carrés de ses coordonnées. Le produit scalaire est la somme des produits des coordonnées correspondantes.

### Q1

> [!INDICATION]
> Exprimer $\overrightarrow{OM}$ comme un multiple quelconque du vecteur directeur, puis lire ses coordonnées.

#### Solution

Un point $M$ appartient à la droite $d$ si et seulement si $\overrightarrow{OM}$ est un multiple de $\vec u$. Pour un réel $t$, on peut écrire

$$\overrightarrow{OM}=t\begin{pmatrix}1\\1\\0\end{pmatrix}.$$

Comme le point de départ est $O$, les coordonnées de $\overrightarrow{OM}$ sont celles de $M$. On obtient, pour $t\in\mathbb R$,

$$
\boxed{\begin{cases}
x=t\\
y=t\\
z=0
\end{cases}}
$$

### Q2

> [!INDICATION]
> **a.** Soustraire les coordonnées de $A$ à celles de $M$. Utiliser le fait que le repère est orthonormé pour calculer le carré de la distance.

> [!INDICATION]
> **b.** Écrire le trinôme sous forme canonique, puis déterminer quand le terme au carré atteint sa plus petite valeur.

#### Solution

**a.** En soustrayant les coordonnées de $A$ à celles de $M$, on obtient $(t-1;t-3;-2)$, d’où

$$AM^2=(t-1)^2+(t-3)^2+(-2)^2.$$

Les deux carrés en $t$ donnent ensemble $2t^2-8t+10$. Les trois termes constants ont pour somme 14.

$$\boxed{AM^2=2t^2-8t+14}$$

**b.** Les termes en $t$ sont ceux de $2(t-2)^2$. On ajuste le terme constant.

$$AM^2=2(t-2)^2+6.$$

Le carré s’annule uniquement pour $t=2$, qui minimise aussi la distance. **Le point cherché est $M_0(2;2;0)$.**

### Q3

> [!INDICATION]
> Prendre un vecteur directeur de chacune des deux droites. Quel résultat du produit scalaire établit leur orthogonalité ?

#### Solution

Les vecteurs directeurs $\overrightarrow{AM_0}$ et $\vec u$ ont pour coordonnées $(1;-1;-2)$ et $(1;1;0)$. Leur produit scalaire est donné par

$$\overrightarrow{AM_0}\cdot\vec u=1\times1+(-1)\times1+(-2)\times0.$$

$$\overrightarrow{AM_0}\cdot\vec u=0.$$

**Les droites $(AM_0)$ et $d$ sont orthogonales.**

### Q4

> [!INDICATION]
> Pour établir que $M_0$ est le point du plan le plus proche de $O$, chercher à identifier un projeté orthogonal.

> [!INDICATION]
> Réutiliser l’orthogonalité de la question 3 et examiner la direction de $(AA')$. Repérer deux droites sécantes du plan auxquelles appliquer le critère d’orthogonalité.

#### Solution

Les points $A$ et $A'$ ont les mêmes deux premières coordonnées. On en déduit

$$\overrightarrow{AA'}=\begin{pmatrix}0\\0\\-2\end{pmatrix}.$$

Ce vecteur a un produit scalaire nul avec $\vec u$, dont la troisième coordonnée est 0. La droite $d$ est donc orthogonale à $(AA')$. D’après la question 3, elle est aussi orthogonale à $(AM_0)$. Ces deux droites sont distinctes et se coupent en $A$ dans le plan $(AA'M_0)$.

Une droite orthogonale à deux droites sécantes d’un plan est orthogonale à ce plan. Ici, $d$ contient $O$ et rencontre le plan en $M_0$, qui est donc le projeté orthogonal de $O$ sur le plan.

Pour tout point $P$ du plan distinct de $M_0$, le triangle $OM_0P$ est rectangle en $M_0$. Par Pythagore,

$$OP^2=OM_0^2+M_0P^2.$$

Pour un tel point, $M_0P^2$ est strictement positif. **Le point $M_0$ est donc l’unique point du plan le plus proche de $O$.**

> [!METHODE]
> Deux directions non colinéaires suffisent pour établir la perpendicularité à un plan. Pythagore permet ensuite de comparer les distances au pied de la perpendiculaire et aux autres points du plan.

### Q5

> [!INDICATION]
> Choisir une face du tétraèdre dont la hauteur issue du quatrième sommet se déduit de la projection précédente. Repérer un angle droit dans cette face pour calculer son aire.

#### Solution

On choisit la face $AA'M_0$ pour base. La droite $(AA')$ est perpendiculaire au plan d’équation $z=0$, qui contient $(A'M_0)$. Le triangle est donc rectangle en $A'$.

Le point $A$ est à deux unités de longueur de $A'$. Les différences de coordonnées entre $A'$ et $M_0$ donnent

$$A'M_0=\sqrt{1^2+(-1)^2}.$$

L’aire de la base est la moitié du produit des côtés de l’angle droit.

$$\mathcal B=\frac{AA'\times A'M_0}{2}.$$

$$\mathcal B=\sqrt{2}.$$

Le sommet est $O$. Son projeté sur le plan de la base est $M_0$, donc la hauteur vaut $OM_0$. Avec les coordonnées de $M_0$,

$$OM_0=\sqrt{2^2+2^2}.$$

$$V=\frac13\,\mathcal B\times OM_0.$$

$$V=\frac13\times\sqrt{2}\times2\sqrt{2}.$$

$$\boxed{V=\frac43\ \text{unités de volume}}$$

## Exercice B — Équations différentielles

On déduit la famille des solutions d’une équation homogène et d’une solution particulière. L’étude finale de $u$ réutilise les critères sur les dérivées première et seconde.

### Q1

> [!INDICATION]
> Dériver le produit définissant $u$. Repérer dans la somme obtenue les termes du second membre de l’équation.

#### Solution

Les dérivées des deux facteurs sont $2x$ et $\mathrm{e}^x$. La règle du produit donne

$$u'(x)=2x\mathrm{e}^x+x^2\mathrm{e}^x.$$

Le deuxième terme est $u(x)$. Pour tout réel $x$, on a donc

$$u'(x)=u(x)+2x\mathrm{e}^x.$$

**La fonction $u$ est une solution particulière de $(E)$ sur $\mathbb R$.**

### Q2

> [!INDICATION]
> **a.** Dériver $g=f-u$. Remplacer chacune des dérivées par ce que donne l’équation $(E)$.

> [!INDICATION]
> **b.** Reconnaître une équation différentielle du cours pour $g$. Utiliser la réciproque admise pour revenir à $f$ et justifier que toutes les fonctions obtenues conviennent.

#### Solution

**a.** Si $f$ est solution de $(E)$, $f$ et $u$ vérifient la même équation. On dérive la différence.

$$g'(x)=f'(x)-u'(x).$$

$$g'(x)=\bigl(f(x)+2x\mathrm{e}^x\bigr)-\bigl(u(x)+2x\mathrm{e}^x\bigr).$$

Le terme $2x\mathrm{e}^x$ disparaît par soustraction et il reste $f(x)-u(x)$.

$$\boxed{g'(x)=g(x)}$$

**b.** Le théorème de résolution de $y'=ay$ donne les fonctions $x\mapsto C\mathrm{e}^{ax}$, où $C$ est une constante réelle. Ici $a=1$, donc

$$g(x)=C\mathrm{e}^x.$$

Toute solution de $(E)$ s’écrit $u+g$ avec une fonction $g$ de cette forme. La réciproque admise assure que la fonction obtenue convient pour tout $C\in\mathbb R$. On trouve donc exactement les solutions suivantes sur $\mathbb R$.

$$\boxed{f(x)=(x^2+C)\mathrm{e}^x}$$

### Q3

> [!INDICATION]
> **a.** Factoriser $u'$. Repérer les facteurs qui peuvent s’annuler et rechercher leur signe entre leurs zéros.

> [!INDICATION]
> **b.** Associer chaque signe de $u'$ au sens de variation correspondant. Calculer $u$ aux deux valeurs où la dérivée s’annule.

> [!INDICATION]
> **c.** Dériver de nouveau et étudier le signe du trinôme obtenu après factorisation par l’exponentielle. Vérifier que l’intervalle de concavité ne peut être prolongé.

#### Solution

**a.** On factorise l’expression de la question 1.

$$u'(x)=x(x+2)\mathrm{e}^x.$$

L’exponentielle est positive. Les deux facteurs affines sont négatifs pour $x<-2$, de signes opposés entre $-2$ et 0, puis positifs pour $x>0$.

**La dérivée est positive sur $]-\infty;-2[$ et $]0;+\infty[$, négative sur $]-2;0[$, et nulle en $-2$ et en $0$.**

**b.** On calcule les valeurs de la fonction aux changements de signe de sa dérivée.

$$u(-2)=4\mathrm{e}^{-2}.$$

$$u(0)=0.$$

Le signe de $u'$ donne alors le tableau de variations.

$$
\begin{array}{c|ccccccc}
x & -\infty & & -2 & & 0 & & +\infty \\
\hline
u'(x) & & + & 0 & - & 0 & + & \\
\hline
u(x) & & \nearrow & 4\mathrm{e}^{-2} & \searrow & 0 & \nearrow &
\end{array}
$$

**c.** La dérivée de $x(x+2)$ est $2x+2$. En dérivant le produit de ce trinôme et de l’exponentielle dans l’expression de $u'$, on obtient

$$u''(x)=(2x+2)\mathrm{e}^x+x(x+2)\mathrm{e}^x.$$

$$u''(x)=(x^2+4x+2)\mathrm{e}^x.$$

Sur un intervalle, $u$ est concave si et seulement si $u''$ y est négative ou nulle. Comme l’exponentielle est positive, on étudie la forme canonique du trinôme.

$$x^2+4x+2=(x+2)^2-2.$$

L’inégalité $(x+2)^2\le2$ signifie que $x$ est à distance au plus $\sqrt2$ de $-2$. La dérivée seconde est nulle aux bornes et strictement positive à l’extérieur. **Le plus grand intervalle de concavité est donc**

$$\boxed{[-2-\sqrt{2}\,;-2+\sqrt{2}]}$$

## Bilan

- Dans un arbre à deux niveaux, écrire d’abord l’événement conditionnant permet de placer chaque poids au bon embranchement. Pour un seuil du type « au moins un » sous une loi binomiale, chercher d’abord le scénario complémentaire.
- Pour une suite définie par une récurrence affine, savoir distinguer trois tâches. L’initialisation et l’hérédité donnent une borne, le signe de la différence donne les variations, puis le terme général permet de calculer une limite ou un rang seuil.
- Pour une distance minimale dans l’espace, le pied d’une perpendiculaire donne le candidat. Un produit scalaire permet de vérifier une orthogonalité et Pythagore permet d’établir l’unicité du minimum.
- Pour une équation différentielle avec un terme supplémentaire, vérifier la solution particulière par substitution, puis justifier les deux sens du passage à l’équation homogène. Dans l’étude de la fonction, associer les variations au signe de la dérivée première et la concavité à celui de la dérivée seconde.
