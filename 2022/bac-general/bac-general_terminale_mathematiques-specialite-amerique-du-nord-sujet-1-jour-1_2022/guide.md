# Bac général Terminale — Mathématiques (spécialité) — Amérique du Nord sujet 1, jour 1 2022 · Corrigé guidé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | GPT-6.2 Sol | max · standard | non renseignée | — |
| Révision | GPT-6.3 Astra | ultra · standard | 15/12/2026 | [voir le diff](https://github.com/knoel99/corriges-concours/commit/6ea6e50dbd024a963970811065e74d2dee00c1b0#diff-8a7e007ec73c976b0a174dcebb4dc95cd94e59ad6777afa7457069769c4da06b) |

## Présentation du sujet

L’épreuve dure quatre heures. La calculatrice avec mode examen actif ou la calculatrice sans mémoire de type collège est autorisée. Les quatre exercices sont indépendants et valent chacun 7 points. Le candidat en choisit trois, puis le total est ramené sur 20. Les quatre sont traités ici.

- **Exercice 1.** Le trajet de Paul à la gare fournit un cadre pour les probabilités conditionnelles, la loi binomiale et le calcul d’une moyenne à partir d’une loi.
- **Exercice 2.** Une même suite est étudiée par récurrence, par une formule explicite, puis par une boucle qui donne un temps de refroidissement.
- **Exercice 3.** Les produits scalaires donnent les angles droits, puis les équations d’une droite et d’un plan conduisent au calcul d’une hauteur.
- **Exercice 4.** Six affirmations indépendantes portent sur l’algèbre des exponentielles, la tangence, la convexité et les limites.

On peut consacrer une dizaine de minutes à choisir les exercices, puis environ 70 minutes par exercice et 20 minutes à la relecture. Les premiers calculs de probabilités et de géométrie ainsi que les affirmations algébriques sont des points d’entrée courts. Le seuil de la suite et la convexité demandent une étude de signe.

## Exercice 1 — Probabilités

L’arbre décrit le trajet d’une journée. On multiplie les probabilités le long d’un chemin et on additionne les probabilités de chemins disjoints qui réalisent le même événement.

### Q1.a

> [!INDICATION]
> Placer d’abord le choix du moyen de transport. Pour chaque moyen, le train est soit raté, soit pris. Retrouver le poids d’une branche manquante à partir de l’autre branche issue du même nœud.

#### Solution

On note $V$ l’événement « Paul prend son vélo » et $R$ l’événement « Paul rate son train ». La branche $\overline{V}$ correspond à la voiture et son poids complète celui de $V$ à $1$. Au deuxième niveau, on conditionne par le mode de transport. Avec le vélo, la probabilité de prendre le train complète $\frac1{50}$ à $1$.

```text
Départ
├── 2/3 → V
│   ├── 1/50  → R
│   └── 49/50 → contraire de R
└── 1/3 → contraire de V
    ├── 1/10 → R
    └── 9/10 → contraire de R
```

### Q1.b

> [!INDICATION]
> Repérer toutes les feuilles qui correspondent à un train raté.

> [!INDICATION]
> Calculer le poids de chacun des chemins qui y mènent. On peut additionner ces poids puisque les moyens de transport s’excluent.

#### Solution

Les deux chemins vers $R$ correspondent aux événements disjoints $V\cap R$ et $\overline{V}\cap R$. Leur réunion est $R$. La formule des probabilités totales donne

$$
P(R)=P(V)P(R\mid V)+P(\overline{V})P(R\mid\overline{V})
$$

$$
P(R)=\frac23\times\frac1{50}+\frac13\times\frac1{10}
$$

Le premier produit vaut $\frac2{150}$ et le second $\frac5{150}$. D’où

$$
\boxed{P(R)=\frac7{150}}
$$

### Q1.c

> [!INDICATION]
> La question suppose que le train est déjà raté. Identifier l’événement qui conditionne la probabilité, puis repérer dans l’arbre le chemin où les deux événements ont lieu.

#### Solution

On cherche la proportion de trajets à vélo parmi les jours où le train est raté. L’arbre donne

$$
P(V\cap R)=\frac23\times\frac1{50}
$$

Puisque $P(R)$ est strictement positive, on peut conditionner par $R$.

$$
P(V\mid R)=\frac{P(V\cap R)}{P(R)}
$$

$$
P(V\mid R)=\frac{2/150}{7/150}
$$

$$
\boxed{P(V\mid R)=\frac27}
$$

> [!METHODE]
> Après « sachant que », repérer l’événement dont la probabilité figure au dénominateur. Le numérateur est la probabilité de l’intersection.

### Q2.a

> [!INDICATION]
> Isoler une journée, définir le succès, puis repérer l’hypothèse qui permet de répéter l’épreuve dans les mêmes conditions.

#### Solution

Le choix du vélo est un succès de probabilité $\frac23$ chaque jour. Les 20 journées forment donc 20 épreuves de Bernoulli de même paramètre. Leur indépendance est donnée par l’énoncé. Puisque $X$ compte les succès, **$X$ suit la loi binomiale de paramètres $20$ et $\frac23$.**

### Q2.b

> [!INDICATION]
> Choisir les jours de vélo parmi les 20 jours. Toutes les répartitions qui comportent exactement 10 jours de vélo ont la même probabilité.

#### Solution

Pour une répartition fixée, l’indépendance donne 10 facteurs $\frac23$ pour le vélo et 10 facteurs $\frac13$ pour la voiture. On compte $\binom{20}{10}$ répartitions. D’où

$$
P(X=10)=\binom{20}{10}\left(\frac23\right)^{10}\left(\frac13\right)^{10}
$$

La calculatrice donne environ $0{,}054259$. Au millième,

$$
\boxed{P(X=10)\approx 0{,}054}
$$

### Q2.c

> [!INDICATION]
> Décrire l’événement contraire en précisant le nombre maximal de jours à vélo qu’il contient.

> [!INDICATION]
> Utiliser le cumul de la loi binomiale jusqu’à cette borne, puis le complément à $1$.

#### Solution

Le contraire de « au moins 10 jours » est « au plus 9 jours ». On utilise alors le cumul jusqu’à 9.

$$
P(X\geq 10)=1-P(X\leq 9)
$$

$$
P(X\leq 9)=\sum_{k=0}^{9}\binom{20}{k}\left(\frac23\right)^k\left(\frac13\right)^{20-k}
$$

Le cumul vaut environ $0{,}037637$. En effectuant la soustraction avant d’arrondir au millième, on trouve

$$
\boxed{P(X\geq 10)\approx 0{,}962}
$$

### Q2.d

> [!INDICATION]
> Traduire « en moyenne » par une caractéristique de la loi binomiale. Le nombre d’épreuves et la probabilité de succès suffisent pour la calculer.

#### Solution

En loi binomiale, l’espérance vaut le produit du nombre d’épreuves par la probabilité de succès.

$$
\mathbb E(X)=20\times\frac23
$$

$$
\mathbb E(X)=\frac{40}{3}
$$

L’arrondi demandé donne **environ 13 jours de vélo sur 20 en moyenne**.

### Q3

> [!INDICATION]
> Associer chaque durée à la probabilité de sa colonne. Calculer une moyenne pondérée avec ces probabilités.

#### Solution

Pour une variable aléatoire discrète, l’espérance est la somme des valeurs possibles multipliées par leurs probabilités.

$$
\mathbb E(T)=\sum_{k=10}^{18}k\,P(T=k)
$$

On peut regrouper les contributions en deux sommes.

$$
\sum_{k=10}^{14} k\,P(T=k)=10(0{,}14)+11(0{,}13)+12(0{,}13)+13(0{,}12)+14(0{,}12)
$$

$$
\sum_{k=15}^{18} k\,P(T=k)=15(0{,}11)+16(0{,}10)+17(0{,}08)+18(0{,}07)
$$

Elles valent respectivement $7{,}63$ et $5{,}87$ minutes. D’où

$$
\boxed{\mathbb E(T)=13{,}5\,\mathrm{min}}
$$

**Lorsqu’il prend sa voiture, Paul met en moyenne 13 minutes et 30 secondes pour rejoindre la gare**, d’après les durées arrondies à la minute utilisées dans le modèle.

## Exercice 2 — Suites

Pour une récurrence de la forme $T_{n+1}=aT_n+b$, un niveau d’équilibre $c$ vérifie $ac+b=c$. La suite des écarts à ce niveau permet de calculer le terme général et d’étudier le seuil.

### Q1.a

> [!INDICATION]
> Faire apparaître l’écart à $20$ dans la relation entre deux termes consécutifs. Pour l’hérédité, examiner ce que devient le signe de cet écart.

#### Solution

On établit la propriété $T_n>20$ par récurrence, ce qui donnera aussi l’inégalité demandée.

**Initialisation.** On a $T_0=180$, donc la propriété est vraie au rang $0$.

**Hérédité.** On suppose $T_n>20$ à un rang $n$ fixé. L’expression de $T_{n+1}$ donne

$$
T_{n+1}-20=0{,}955T_n+0{,}9-20
$$

Or $0{,}9-20$ vaut $-0{,}955\times 20$. On peut donc factoriser.

$$
T_{n+1}-20=0{,}955(T_n-20)
$$

D’après l’hypothèse de récurrence, le membre de droite est un produit de deux facteurs strictement positifs. Ainsi $T_{n+1}>20$ et la propriété est héréditaire.

**Conclusion.** La récurrence donne $T_n>20$ pour tout entier naturel $n$. En particulier,

$$
\boxed{T_n\geq 20}
$$

### Q1.b

> [!INDICATION]
> Soustraire le terme courant dans la relation de récurrence, puis utiliser la question précédente pour signer la différence.

#### Solution

$$
T_{n+1}-T_n=(0{,}955-1)T_n+0{,}9
$$

Le coefficient de $T_n$ vaut $-0{,}045$ et $0{,}9$ vaut $0{,}045\times 20$. Il vient

$$
\boxed{T_{n+1}-T_n=-0{,}045(T_n-20)}
$$

L’écart $T_n-20$ est strictement positif par Q1.a. On le multiplie par un nombre négatif, donc $T_{n+1}<T_n$. **La suite $(T_n)$ est strictement décroissante.**

### Q1.c

> [!INDICATION]
> Rassembler le sens de variation et la borne obtenus. Choisir le théorème qui combine ces deux informations.

#### Solution

Une suite décroissante et minorée converge vers une limite réelle. Q1.b donne la décroissance et Q1.a fournit le minorant $20$. **La suite $(T_n)$ converge.**

### Q2.a

> [!INDICATION]
> Exprimer $u_{n+1}$ en fonction de $T_{n+1}$, puis réutiliser l’écriture de l’écart à $20$.

#### Solution

En appliquant Q1.a à l’écart $u_{n+1}$, on a

$$
u_{n+1}=0{,}955(T_n-20)
$$

Le terme entre parenthèses est précisément $u_n$. On trouve donc

$$
\boxed{u_{n+1}=0{,}955u_n}
$$

**La suite $(u_n)$ est géométrique de raison $0{,}955$.**

### Q2.b

> [!INDICATION]
> Calculer le premier terme de la suite auxiliaire, appliquer la formule du terme général d’une suite géométrique, puis revenir à la suite demandée.

#### Solution

Le premier terme $u_0$ vaut $180-20$, soit $160$. On le multiplie par la raison élevée à la puissance $n$.

$$
u_n=160\times 0{,}955^n
$$

On revient à la température en ajoutant $20$. Pour tout entier naturel $n$,

$$
\boxed{T_n=20+160\times 0{,}955^n}
$$

### Q2.c

> [!INDICATION]
> Dans l’expression explicite, isoler le terme qui dépend de $n$. Comparer la raison de la suite géométrique à $0$ et à $1$.

#### Solution

La raison $0{,}955$ est strictement comprise entre $0$ et $1$. Ses puissances tendent vers $0$, d’où

$$
\lim_{n\to+\infty}160\times 0{,}955^n=0
$$

Le terme constant donne alors

$$
\boxed{\lim_{n\to+\infty}T_n=20}
$$

### Q2.d

> [!INDICATION]
> Utiliser l’expression explicite pour isoler la puissance. À ce stade, les deux membres sont positifs.

> [!INDICATION]
> Appliquer le logarithme et contrôler le signe du coefficient de $n$ avant de diviser. Chercher ensuite le premier entier admissible.

#### Solution

Le seuil $120$ correspond à un écart maximal de $100$ au-dessus de $20$. Comme $160$ est positif, l’inéquation étudiée équivaut à

$$
0{,}955^n\leq \frac58
$$

Le logarithme est strictement croissant sur les réels strictement positifs. Il transforme la puissance en un produit et donne l’inéquation équivalente

$$
n\ln(0{,}955)\leq\ln\left(\frac58\right)
$$

Le nombre $0{,}955$ est inférieur à $1$, donc son logarithme est négatif. En divisant par ce logarithme, on inverse le sens de l’inégalité.

$$
n\geq \frac{\ln(5/8)}{\ln(0{,}955)}
$$

La borne est d’environ $10{,}20772$. Le premier entier naturel admissible est $11$. L’ensemble des solutions est donc donné par

$$
\boxed{n\geq 11}
$$

### Q3.a

> [!INDICATION]
> Identifier la grandeur qui reste constante autour du gâteau et l’état vers lequel tend le système lorsque le refroidissement se poursuit.

#### Solution

Le gâteau, initialement plus chaud que l’air, lui cède de la chaleur. En poursuivant le refroidissement, on se rapproche de l’équilibre thermique avec l’air ambiant. **La limite est donc la température ambiante de $20\,^\circ\mathrm{C}$.**

### Q3.b

> [!INDICATION]
> Suivre ensemble le compteur et la température. Traduire la condition qui fait sortir de la boucle, puis faire le lien avec la question de seuil.

#### Solution

La fonction de l’énoncé procède par mises à jour successives.

```python
def temp(x):
    T = 180
    n = 0
    while T > x:
        T = 0.955 * T + 0.9
        n = n + 1
    return n
```

Au début, `T` contient $T_0$. À chaque passage, `T` prend la valeur du terme suivant et le compteur augmente d’une unité. Ainsi `T` contient toujours le terme au rang indiqué par le compteur.

Pour l’appel demandé, la boucle s’arrête dès qu’un terme est inférieur ou égal à $120$. D’après Q2.d, le premier rang correspondant est $11$. On peut le contrôler par les deux termes qui entourent le seuil.

$$
T_{10}\approx 120{,}96\,^\circ\mathrm{C}
$$

$$
T_{11}\approx 116{,}42\,^\circ\mathrm{C}
$$

**`temp(120)` renvoie `11`.** La onzième minute est le premier instant, parmi les relevés à la minute, où la température au centre du gâteau est au plus égale à $120\,^\circ\mathrm{C}$.

> [!METHODE]
> Dans une boucle de seuil, préciser ce que contient chaque variable à un rang donné. La condition d’arrêt est le contraire de la condition de poursuite.

## Exercice 3 — Géométrie dans l’espace

Dans un repère orthonormé, un produit scalaire se calcule en multipliant les coordonnées de même rang et en additionnant les produits. Le même calcul permet de tester l’angle droit entre deux côtés, puis de reconnaître un vecteur normal au plan.

### Q1.a

> [!INDICATION]
> Partir du sommet où l’angle droit est annoncé. Calculer le produit scalaire des deux vecteurs qui dirigent les côtés issus de ce sommet.

#### Solution

Les deux vecteurs ont pour origine $J(2,0,1)$ et pour extrémités $K(1,2,1)$ et $L(-2,-2,-2)$. On retranche les coordonnées de $J$ à celles de chaque point d’arrivée.

$$
\overrightarrow{JK}=\begin{pmatrix}-1\\2\\0\end{pmatrix}
$$

$$
\overrightarrow{JL}=\begin{pmatrix}-4\\-2\\-3\end{pmatrix}
$$

On obtient

$$
\overrightarrow{JK}\cdot\overrightarrow{JL}=(-1)(-4)+2(-2)+0(-3)
$$

Le résultat vaut $0$. Les deux vecteurs sont non nuls et orthogonaux, donc **le triangle $JKL$ est rectangle en $J$.**

### Q1.b

> [!INDICATION]
> Dans un triangle rectangle, les deux côtés de l’angle droit peuvent servir de base et de hauteur. Utiliser les normes des vecteurs déjà calculés.

#### Solution

L’unité du repère est le centimètre. La norme se calcule par la racine carrée de la somme des carrés des coordonnées.

$$
JK=\sqrt{(-1)^2+2^2+0^2}\,\mathrm{cm}
$$

$$
JL=\sqrt{(-4)^2+(-2)^2+(-3)^2}\,\mathrm{cm}
$$

Les deux racines se simplifient en $\sqrt5$ et $\sqrt{29}$. Comme ces côtés sont perpendiculaires, $JK$ peut servir de base et $JL$ de hauteur.

$$
\mathcal A_{JKL}=\frac12\,JK\times JL
$$

$$
\boxed{\mathcal A_{JKL}=\frac{\sqrt{145}}2\,\mathrm{cm}^2}
$$

### Q1.c

> [!INDICATION]
> La lettre du milieu désigne le sommet de l’angle. Une fois placé à ce sommet, choisir le rapport trigonométrique qui utilise deux longueurs déjà calculées.

#### Solution

À partir de $K$, le côté opposé est $JL$ et le côté adjacent est $JK$. Leur rapport donne la tangente.

$$
\tan\bigl(\widehat{JKL}\bigr)=\frac{\sqrt{29}}{\sqrt5}
$$

L’angle est aigu. La fonction arctangente sur la calculatrice réglée en degrés donne environ $67{,}4504^\circ$. En arrondissant directement au dixième,

$$
\boxed{\widehat{JKL}\approx 67{,}5^\circ}
$$

### Q2.a

> [!INDICATION]
> Chercher deux directions non colinéaires du plan parmi les vecteurs déjà calculés. Tester leur orthogonalité avec le vecteur proposé.

#### Solution

Les vecteurs $\overrightarrow{JK}$ et $\overrightarrow{JL}$ sont deux vecteurs non colinéaires du plan. Avec $\vec n$ de coordonnées $(6,3,-10)$, on calcule

$$
\vec n\cdot\overrightarrow{JK}=-6+6+0
$$

$$
\vec n\cdot\overrightarrow{JL}=-24-6+30
$$

Tous deux valent $0$. Le vecteur $\vec n$ est non nul et orthogonal à ces deux directions, donc **$\vec n$ est normal au plan $(JKL)$.**

### Q2.b

> [!INDICATION]
> Le vecteur normal donne les coefficients de $x$, $y$ et $z$. Utiliser les coordonnées d’un point connu du plan pour obtenir le terme constant.

#### Solution

Le plan est l’ensemble des points $M(x,y,z)$ pour lesquels $\overrightarrow{JM}$ est orthogonal à sa normale. Avec les coordonnées connues de $J$ et de $\vec n$, la condition s’écrit

$$
6(x-2)+3(y-0)-10(z-1)=0
$$

En développant, le terme constant vaut $-12+10$, soit $-2$. Une équation du plan est

$$
\boxed{6x+3y-10z-2=0}
$$

### Q3.a

> [!INDICATION]
> Pour écrire une représentation paramétrique, identifier un point fixe de la droite et un vecteur parallèle à cette droite. La condition d’orthogonalité au plan donne sa direction.

#### Solution

Un point de $\Delta$ s’obtient en partant de $T(10,9,-6)$ et en ajoutant un déplacement de vecteur $t\vec n$, où $t$ parcourt $\mathbb R$. Le choix de $\vec n$ assure que la droite est orthogonale au plan.

$$
\boxed{\begin{cases}
x=10+6t\\
y=9+3t\\
z=-6-10t
\end{cases}}
$$

Pour $t$ égal à $0$, les coordonnées sont bien celles de $T$.

### Q3.b

> [!INDICATION]
> Le projeté est à la fois sur la droite précédente et sur le plan. Remplacer les coordonnées du point courant de la droite dans l’équation du plan.

#### Solution

Le projeté orthogonal $H$ est à l’intersection de $\Delta$ et de $(JKL)$. On remplace les coordonnées dans l’équation du plan.

$$
6(10+6t)+3(9+3t)-10(-6-10t)-2=0
$$

Le coefficient de $t$ vaut $36+9+100$, et la partie constante vaut $60+27+60-2$. L’équation devient

$$
145+145t=0
$$

L’unique solution est $t=-1$. En reportant cette valeur dans les trois expressions de Q3.a, on obtient **$H(4,6,4)$**.

Comme contrôle, la substitution de $H$ dans le premier membre de l’équation du plan donne $24+18-40-2$, qui vaut bien $0$.

### Q3.c

> [!INDICATION]
> Choisir pour base le triangle dont l’aire est connue. La hauteur correspondante est la distance du quatrième sommet au plan de cette base.

#### Solution

Pour la base $JKL$, la hauteur est $TH$. Les coordonnées de $\overrightarrow{TH}$ sont $(-6,-3,10)$, d’où

$$
TH=\sqrt{36+9+100}\,\mathrm{cm}
$$

On utilise cette hauteur et l’aire obtenue en Q1.b.

$$
V_{JKLT}=\frac13\,\mathcal A_{JKL}\times TH
$$

$$
V_{JKLT}=\frac13\times\frac{\sqrt{145}}{2}\times\sqrt{145}\,\mathrm{cm}^3
$$

$$
\boxed{V_{JKLT}=\frac{145}{6}\,\mathrm{cm}^3}
$$

## Exercice 4 — Fonction exponentielle

L’exponentielle est strictement positive. On peut diviser par $e^x$ et déterminer le signe d’un produit par $e^x$ en examinant le facteur qui l’accompagne.

### Q1

> [!INDICATION]
> Mettre le membre de gauche au même dénominateur. Chercher ensuite comment faire apparaître $e^{-x}$ à l’aide de $e^x$.

#### Solution

Le dénominateur $1+e^x$ est positif. On écrit l’unité avec ce dénominateur et on soustrait.

$$
1-\frac{1-e^x}{1+e^x}=\frac{(1+e^x)-(1-e^x)}{1+e^x}
$$

Le numérateur donne $2e^x$. La division du numérateur et du dénominateur par $e^x$ est permise car ce terme est strictement positif.

$$
\frac{2e^x}{1+e^x}=\frac{2}{1+e^{-x}}
$$

**L’affirmation 1 est vraie.**

### Q2

> [!INDICATION]
> Vérifier le signe du dénominateur et ramener l’équation à une égalité simple portant sur $e^x$. Utiliser ensuite une propriété de l’exponentielle.

#### Solution

L’équation $g(x)=\frac12$ s’écrit

$$
\frac{e^x}{e^x+1}=\frac12
$$

Le dénominateur $e^x+1$ est strictement positif. La multiplication par $2(e^x+1)$ donne une équation équivalente.

$$
2e^x=e^x+1
$$

Après soustraction de $e^x$, il reste

$$
e^x=1
$$

L’exponentielle est strictement croissante et prend la valeur $1$ en $0$. **L’affirmation 2 est vraie et l’unique solution est $x=0$.**

### Q3

> [!INDICATION]
> Chercher d’abord les points communs à la courbe et à l’axe des abscisses. La dérivée au point considéré permet ensuite de vérifier si cet axe est tangent.

#### Solution

Au point d’abscisse $a$, la tangente à la courbe a pour pente $f'(a)$ et passe par $(a,f(a))$. Pour qu’elle coïncide avec l’axe des abscisses, il faut une ordonnée et une pente nulles.

Comme $e^{-x}$ est strictement positif, $f$ s’annule seulement en $0$. On calcule donc la pente à l’origine à l’aide de la règle du produit.

$$
f'(x)=(2x-x^2)e^{-x}
$$

$$
f'(0)=0
$$

La tangente à l’unique point commun est donc la droite d’équation $y=0$. **L’affirmation 3 est vraie.**

> [!PIEGE]
> Une dérivée nulle donne une tangente horizontale à la hauteur du point de contact. Pour obtenir l’axe des abscisses, il faut aussi que cette hauteur soit nulle.

### Q4

> [!INDICATION]
> Traduire un changement de convexité en une condition sur le signe de la dérivée seconde.

> [!INDICATION]
> Dériver le produit deux fois, puis étudier le facteur polynomial. Sa forme canonique facilite la recherche des changements de signe.

#### Solution

En appliquant la règle du produit et en conservant le facteur $e^x$, on obtient

$$
h'(x)=e^x(1-2x-x^2)
$$

La dérivée du polynôme entre parenthèses vaut $-2-2x$. En appliquant une seconde fois la règle du produit,

$$
h''(x)=e^x(-x^2-4x-1)
$$

$$
h''(x)=e^x\bigl(3-(x+2)^2\bigr)
$$

Le signe est celui de $3-(x+2)^2$. La dérivée seconde est positive lorsque $\lvert x+2\rvert<\sqrt3$ et négative lorsque $\lvert x+2\rvert>\sqrt3$. Les deux changements de signe donnent deux points d’inflexion, d’abscisses $-2-\sqrt3$ et $-2+\sqrt3$. **L’affirmation 4 est fausse.**

### Q5

> [!INDICATION]
> Mettre en évidence au dénominateur le terme qui croît le plus vite. Un quotient classique de croissance comparée apparaît après simplification.

#### Solution

Pour $x$ positif ou nul, le dénominateur est strictement positif. On divise le numérateur et le dénominateur par $e^x$.

$$
\frac{e^x}{e^x+x}=\frac{1}{1+\frac{x}{e^x}}
$$

La croissance comparée de l’exponentielle et de la fonction identité donne

$$
\lim_{x\to+\infty}\frac{x}{e^x}=0
$$

Le dénominateur tend vers $1$, donc son inverse tend aussi vers $1$.

$$
\boxed{\lim_{x\to+\infty}\frac{e^x}{e^x+x}=1}
$$

**L’affirmation 5 est fausse.**

### Q6

> [!INDICATION]
> Ramener tous les termes du même côté de l’inégalité. Écrire $e^{2x}$ comme le carré de $e^x$ et reconnaître une identité remarquable.

#### Solution

Comme $e^{2x}=(e^x)^2$, l’écart entre les deux membres se factorise.

$$
1+e^{2x}-2e^x=(e^x-1)^2
$$

Ce carré est positif ou nul pour tout réel $x$. **L’affirmation 6 est vraie.** L’égalité a lieu quand $e^x$ vaut $1$, donc pour $x=0$.

## Bilan

- **Probabilités.** Suivre un chemin en multipliant ses poids, puis additionner les chemins disjoints pour obtenir une probabilité totale. En loi binomiale, traduire la borne exacte de l’événement avant de calculer un cumul.
- **Suites.** Retrancher le niveau d’équilibre pour faire apparaître une suite géométrique. Pour un seuil discret, relier le premier entier admissible à la condition d’arrêt d’une boucle.
- **Géométrie.** Vérifier l’orthogonalité à deux directions non colinéaires pour obtenir une normale. Un projeté orthogonal se calcule ensuite par substitution des coordonnées paramétriques dans l’équation du plan.
- **Exponentielle.** Utiliser la positivité de $e^x$ pour simplifier les équations et les études de signe. Pour une tangente imposée, vérifier la position et la pente. Pour un point d’inflexion, vérifier le changement de signe de la dérivée seconde.
