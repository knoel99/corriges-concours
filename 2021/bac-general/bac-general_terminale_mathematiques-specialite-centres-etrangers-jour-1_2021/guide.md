# Bac général Terminale — Mathématiques (spécialité) — Centres étrangers, jour 1 2021 · Corrigé guidé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | GPT-6.2 Sol | max · standard | non renseignée | — |
| Révision | Claude Haiku 5.5 | max · standard | 20/12/2026 | [voir le diff](https://github.com/knoel99/corriges-concours/commit/8d9cd1ddf0ca6851eed364229d2a165bef7a24d9#diff-bef0d64aeb4115c99253da82e5eb68322b72ad4e28071f371c7cdaa36c414378) |

## Présentation du sujet

L’épreuve dure quatre heures. Elle comprend trois exercices communs et un exercice à choisir entre A et B. Chaque exercice vaut cinq points. La calculatrice en mode examen ou sans mémoire est autorisée. Le corrigé couvre les deux options.

- L’exercice 1 est un QCM sur la dérivation, les variations, le dénombrement et les probabilités. Sur la copie, il suffit d’indiquer le numéro et la réponse. Une erreur ne retire aucun point.
- L’exercice 2 passe d’un arbre pondéré, où l’on suit une personne interrogée, à une loi binomiale, où l’on compte les utilisateurs réguliers dans un échantillon.
- L’exercice 3 étudie deux suites dont chaque terme se calcule à partir du précédent. La première conduit à un seuil à franchir. La seconde demande une récurrence, puis l’interprétation d’une limite.
- L’exercice A utilise le produit scalaire pour calculer un volume et un angle dans l’espace. L’exercice B relie une équation différentielle aux tangentes d’une exponentielle.

Les premières questions du QCM et de chaque partie des exercices 2 et 3 permettent d’avancer avec des calculs courts. Prévoir environ 40 minutes pour le QCM, 50 minutes pour les probabilités, une heure pour les suites et une heure pour l’option laisse une demi-heure pour parcourir les deux options et relire. Lire l’indication en cas de blocage, puis reprendre le calcul avant d’ouvrir la solution.

## Exercice 1 — QCM

Pour dériver un produit $uv$, on utilise $(uv)'=u'v+uv'$. Une courbe de dérivée se lit par rapport à l’axe des abscisses. Le signe de la dérivée permet ensuite de retrouver le sens de variation de la fonction.

### Q1

> [!INDICATION]
> Dérive d’abord le produit de $x$ par l’exponentielle, puis applique de nouveau la règle du produit.

> [!INDICATION]
> Dans les deux calculs, garde le facteur exponentiel visible. Il simplifie le regroupement des termes.

#### Solution

La dérivée de $x$ vaut $1$ et celle de $\mathrm e^{-2x}$ vaut $-2\mathrm e^{-2x}$. D’où

$$f'(x)=(1-2x)\mathrm e^{-2x}$$

Dans ce nouveau produit, la dérivée du premier facteur vaut $-2$. La dérivation du second apporte un autre facteur $-2$.

$$f''(x)=(-2)\mathrm e^{-2x}+(1-2x)(-2)\mathrm e^{-2x}$$

$$f''(x)=\bigl[-2-2(1-2x)\bigr]\mathrm e^{-2x}$$

$$\boxed{f''(x)=4(x-1)\mathrm e^{-2x}}$$

**Réponse b.** La réponse a correspond à la première dérivation.

### Q2

> [!INDICATION]
> Demande-toi si échanger les deux premières spécialités choisies donne une combinaison différente.

> [!INDICATION]
> Compte d’abord les choix successifs, puis cherche combien de fois une même combinaison a été comptée.

#### Solution

Pour des choix ordonnés, il y a 12 possibilités pour le premier rang, 11 pour le deuxième et 10 pour le troisième. Chaque ensemble de trois spécialités apparaît dans $3!$ ordres différents. Comme l’ordre est indifférent, le nombre de combinaisons est

$$N=\binom{12}{3}$$

$$N=\frac{12\times11\times10}{3\times2\times1}$$

$$\boxed{N=220}$$

**Réponse c.**

### Q3

> [!INDICATION]
> Sur le graphique, relève les abscisses où la courbe de $f'$ coupe l’axe horizontal. Repère ensuite de quel côté de l’axe elle se trouve entre ces points.

#### Solution

La courbe de la page 2 du sujet représente $f'$. Elle coupe l’axe des abscisses en $2$ et en $5$. On lit son signe sur les trois intervalles.

- Sur $[0\,;2[$, la courbe est sous l’axe. La dérivée est négative et $f$ décroît sur $[0\,;2]$.
- Sur $]2\,;5[$, la courbe est au-dessus de l’axe. La dérivée est positive et $f$ croît sur $[2\,;5]$.
- Sur $]5\,;7]$, la courbe est sous l’axe. La dérivée est négative et $f$ décroît sur $[5\,;7]$.

**Réponse b.**

> [!PIEGE]
> Pour lire les variations de $f$ sur la courbe de $f'$, regarde la position de la courbe par rapport à l’axe. Le sommet de la courbe de $f'$ n’est pas un extremum de $f$ : $f'$ y est maximale, mais $f$ reste croissante sur $]2\,;5[$, ce qui écarte la proposition a.

### Q4

> [!INDICATION]
> Traduis « aucun des deux défauts » par le complémentaire d’un événement. Écris ensuite la formule de la probabilité d’une réunion.

#### Solution

L’événement $A\cup B$ rassemble les puces ayant un défaut ou les deux. Son complémentaire est l’ensemble des puces sans défaut.

$$P(A\cup B)=1-0{,}954$$

$$P(A\cup B)=0{,}046$$

Dans la somme $P(A)+P(B)$, les puces qui ont les deux défauts sont comptées deux fois. L’écart entre cette somme et la probabilité de la réunion donne donc l’intersection.

$$P(A\cap B)=P(A)+P(B)-P(A\cup B)$$

$$P(A\cap B)=0{,}028+0{,}022-0{,}046$$

$$\boxed{P(A\cap B)=0{,}004}$$

**Réponse b.**

### Q5

> [!INDICATION]
> Observe le sens des flèches de part et d’autre du maximum. Utilise aussi la dérivabilité de $f$ au point où elle atteint ce maximum.

#### Solution

Sur le tableau de la page 3 du sujet, la flèche monte jusqu’à l’abscisse $-1$, puis descend. Sur l’intervalle ouvert à gauche de $-1$, $f$ est croissante, donc sa dérivée y est positive ou nulle. Sur l’intervalle ouvert à droite de $-1$, $f$ est décroissante, donc sa dérivée y est négative ou nulle.

À l’abscisse $-1$, $f$ atteint un maximum en un point intérieur de son domaine et elle est dérivable. Il vient

$$f'(-1)=0$$

**Réponse b.** Avec la convention usuelle, « positive » signifie ici « supérieure ou égale à zéro ». L’intervalle proposé peut donc inclure $-1$.

## Exercice 2 — Partie A

Dans un arbre, chaque branche issue d’un événement porte une probabilité calculée sous cette condition. Les probabilités des branches d’un même nœud ont pour somme $1$. Quand plusieurs chemins mènent à l’événement étudié, on calcule leurs probabilités puis on les additionne.

### Q1

> [!INDICATION]
> Dans « parmi ces utilisateurs réguliers », identifie le groupe qui sert de référence pour le pourcentage de jeunes.

#### Solution

Les 17 % portent sur toute la population. La branche qui mène à $R$ a donc pour poids $0{,}17$. On inscrit son complément, $0{,}83$, sur celle qui mène à $\overline R$.

Les 32 % portent sur le groupe $R$. Depuis ce nœud, on inscrit $0{,}32$ sur la branche vers $J$. La branche vers $\overline J$ porte son complément, $0{,}68$.

On note $p=P(J\mid\overline R)$. La branche restante issue de $\overline R$ porte le poids $1-p$. À ce stade, ces deux branches restent exprimées en fonction de $p$.

```text
Personne interrogée
+-- 0,17 --> R
|   +-- 0,32 --> J
|   +-- 0,68 --> complémentaire de J
+-- 0,83 --> complémentaire de R
    +-- p --> J
    +-- 1 - p --> complémentaire de J
```

### Q2

> [!INDICATION]
> Suis le chemin qui traduit les deux conditions de l’événement $R\cap J$. Quelle opération associe les poids situés le long d’un chemin ?

#### Solution

Une personne de $R\cap J$ utilise régulièrement les transports et a entre 18 et 24 ans. Le premier facteur correspond à la probabilité d’être dans $R$ et le second à la proportion de jeunes dans ce groupe.

$$P(R\cap J)=P(R)\,P(J\mid R)$$

$$P(R\cap J)=0{,}17\times0{,}32$$

$$P(R\cap J)=0{,}0544$$

$$\boxed{P(R\cap J)\approx0{,}054}$$

On conserve $0{,}0544$ pour les calculs qui suivent.

### Q3

> [!INDICATION]
> Repère les deux chemins qui se terminent en $J$. L’un des deux poids a déjà été calculé.

#### Solution

Les jeunes de 18 à 24 ans appartiennent soit à $R$, soit à $\overline R$. Ces deux cas sont disjoints et couvrent $J$. La formule des probabilités totales donne

$$P(J)=P(R\cap J)+P(\overline R\cap J)$$

$$P(\overline R\cap J)=0{,}11-0{,}0544$$

$$P(\overline R\cap J)=0{,}0556$$

$$\boxed{P(\overline R\cap J)\approx0{,}056}$$

### Q4

> [!INDICATION]
> Le mot « parmi » indique le groupe de référence. Identifie sa probabilité pour choisir le dénominateur.

#### Solution

On se place dans la population des utilisateurs non réguliers, qui représentent 83 % de la population totale. À l’intérieur de ce groupe, la proportion cherchée est le rapport de la probabilité de l’intersection à celle de $\overline R$.

$$P(J\mid\overline R)=\frac{P(\overline R\cap J)}{P(\overline R)}$$

$$P(J\mid\overline R)=\frac{0{,}0556}{0{,}83}$$

$$\boxed{P(J\mid\overline R)\approx0{,}067}$$

**Environ 6,7 % des utilisateurs non réguliers ont entre 18 et 24 ans.**

> [!METHODE]
> Dans une probabilité conditionnelle, le dénominateur représente l’ensemble auquel on se restreint. L’intersection au numérateur représente les personnes qui satisfont aussi la condition recherchée.

## Exercice 2 — Partie B

Une répétition indépendante de $n$ épreuves de Bernoulli de même probabilité de succès $p$ donne une loi binomiale pour le nombre de succès. Le coefficient $\binom nk$ compte les positions possibles des $k$ succès parmi les $n$ épreuves.

### Q1

> [!INDICATION]
> Nomme le succès d’une interrogation. Relève le nombre d’interrogations et explique le rôle de la remise dans le modèle.

#### Solution

Le succès est « la personne utilise régulièrement les transports en commun ». Sa probabilité vaut $0{,}17$ à chaque interrogation. Le modèle avec remise permet de considérer les cinquante interrogations comme indépendantes. Puisque $X$ compte les succès de ces cinquante épreuves,

$$\boxed{X\sim\mathcal B(50\,;0{,}17)}$$

### Q2

> [!INDICATION]
> Pour une suite de réponses précise avec cinq succès, combien de facteurs correspondent chacun à un échec ? Combien de suites différentes faut-il compter ?

#### Solution

La probabilité d’obtenir cinq succès à des positions fixées et des échecs aux autres positions vaut $(0{,}17)^5(0{,}83)^{45}$ par indépendance. Les cinq positions des succès peuvent être choisies de $\binom{50}{5}$ façons. En additionnant ces cas disjoints, on obtient

$$P(X=5)=\binom{50}{5}(0{,}17)^5(0{,}83)^{45}$$

$$\boxed{P(X=5)\approx0{,}069}$$

**La probabilité que le groupe contienne exactement cinq utilisateurs réguliers est d’environ 6,9 %.**

### Q3

> [!INDICATION]
> Cherche la plus grande valeur entière autorisée par « moins de 13 », puis utilise une probabilité cumulée.

#### Solution

Comme $X$ est un entier, le plus grand effectif strictement inférieur à 13 est 12. On additionne les probabilités pour les effectifs de 0 à 12.

$$P(X\leq12)=\sum_{k=0}^{12}\binom{50}{k}(0{,}17)^k(0{,}83)^{50-k}$$

La calculatrice, réglée sur la loi binomiale de paramètres $50$ et $0{,}17$, donne

$$P(X\leq12)\approx0{,}929$$

La probabilité vaut environ 92,9 %, ce qui est inférieur à 95 %. **L’affirmation du recenseur est fausse.**

> [!PIEGE]
> Traduis la phrase en inégalité avant de saisir le calcul. La borne 13 dans un calcul cumulatif inclurait le cas de 13 utilisateurs réguliers.

### Q4

> [!INDICATION]
> Relie « nombre moyen » à une caractéristique de la loi binomiale.

#### Solution

L’espérance d’une loi binomiale de paramètres $n$ et $p$ vaut $np$. Ici,

$$\mathbb E(X)=50\times0{,}17$$

$$\boxed{\mathbb E(X)=8{,}5}$$

**Si l’on répète le recensement sur des groupes de 50 personnes, le nombre moyen d’utilisateurs réguliers par groupe est 8,5.** Une moyenne d’effectifs peut être décimale.

## Exercice 3 — Partie A

Pour une récurrence de la forme $a_{n+1}=ra_n+b$, chercher un réel $L$ qui vérifie $L=rL+b$ permet d’étudier l’écart $a_n-L$. Si cet écart forme une suite géométrique de raison $r$, on dispose d’une expression directe de $a_n$ à tout rang.

### Q1

> [!INDICATION]
> Calcule combien de collaborateurs de mai continuent en juin, puis ajoute ceux qui commencent.

#### Solution

On retient 85 % des 200 télétravailleurs de mai. Ces $170$ personnes continuent en juin et $450$ collaborateurs les rejoignent.

$$a_1=0{,}85\times200+450$$

$$\boxed{a_1=620}$$

### Q2

> [!INDICATION]
> Reprends le calcul de la question précédente en partant de l’effectif $a_n$.

#### Solution

Au mois suivant le mois d’indice $n$, l’effectif se compose des $0{,}85a_n$ personnes qui continuent et des $450$ personnes qui optent pour le télétravail ce mois-là. La relation valable à tout rang $n\in\mathbb N$ est

$$\boxed{a_{n+1}=0{,}85a_n+450}$$

### Q3.a

> [!INDICATION]
> Écris $v_{n+1}$, puis remplace $a_{n+1}$ par son expression.

> [!INDICATION]
> Cherche comment faire apparaître le facteur $a_n-3\,000$.

#### Solution

Le nombre $3\,000$ est l’effectif qui serait conservé par la relation donnée. En effet,

$$0{,}85\times3\,000+450=3\,000$$

Pour tout entier naturel $n$, l’écart à cet effectif vérifie

$$v_{n+1}=0{,}85a_n+450-3\,000$$

$$v_{n+1}=0{,}85a_n-0{,}85\times3\,000$$

$$v_{n+1}=0{,}85(a_n-3\,000)$$

$$\boxed{v_{n+1}=0{,}85v_n}$$

**La suite $(v_n)$ est géométrique de raison $0{,}85$.**

### Q3.b

> [!INDICATION]
> Calcule le premier terme de $(v_n)$, puis utilise la formule du terme général d’une suite géométrique qui commence au rang zéro.

#### Solution

Le terme initial est donné par

$$v_0=200-3\,000$$

$$v_0=-2\,800$$

Une suite géométrique de premier terme $v_0$ et de raison $q$ vérifie $v_n=v_0q^n$. Le premier terme négatif traduit l’écart initial entre 200 et 3 000.

$$\boxed{v_n=-2\,800\times(0{,}85)^n}$$

### Q3.c

> [!INDICATION]
> Isole $a_n$ dans la définition de $v_n$.

#### Solution

On rétablit le niveau de référence en ajoutant $3\,000$ à l’écart $v_n$.

$$a_n=v_n+3\,000$$

$$\boxed{a_n=-2\,800\times(0{,}85)^n+3\,000}$$

Vérifier la formule au rang zéro permet de contrôler le signe du coefficient devant la puissance.

### Q4

> [!INDICATION]
> Écris le seuil à franchir comme une inégalité sur $a_n$, puis isole la puissance de $0{,}85$.

> [!INDICATION]
> Le logarithme permet de faire descendre $n$ de l’exposant. Vérifie le signe du nombre par lequel tu divises.

#### Solution

En remplaçant $a_n$ par son expression, la condition de dépassement s’écrit

$$-2\,800\times(0{,}85)^n+3\,000>2\,500$$

Après soustraction de $3\,000$, la division par $-2\,800$ inverse le sens de l’inégalité. La condition est équivalente à

$$(0{,}85)^n<\frac{5}{28}$$

Le logarithme est croissant sur $]0\,;+\infty[$, d’où la condition équivalente

$$n\ln(0{,}85)<\ln(5/28)$$

Puisque $\ln(0{,}85)<0$, on inverse de nouveau le sens en isolant $n$.

$$n>\frac{\ln(5/28)}{\ln(0{,}85)}$$

Le quotient vaut environ $10{,}60$. Le plus petit entier qui satisfait l’inégalité est $11$. On peut vérifier le changement de côté du seuil aux deux rangs voisins.

$$a_{10}\approx2\,448{,}75$$

$$a_{11}\approx2\,531{,}44$$

**Le seuil est franchi après 11 mois, soit en avril 2021.**

## Exercice 3 — Partie B

Pour une suite définie par $u_{n+1}=f(u_n)$, le sens de variation de $f$ permet de transmettre des inégalités d’un rang au suivant. La récurrence vérifie aussi que tous les termes restent dans un intervalle où l’on peut appliquer cette propriété.

### Q1

> [!INDICATION]
> Dérive le quotient, simplifie son numérateur et examine le signe du dénominateur sur le domaine demandé.

#### Solution

Sur $[0\,;+\infty[$, $x+2$ est strictement positif, donc la dérivée du quotient est définie. Le numérateur de la dérivée est la différence entre $5(x+2)$ et $5x+4$.

$$f'(x)=\frac{5(x+2)-(5x+4)}{(x+2)^2}$$

$$f'(x)=\frac{6}{(x+2)^2}$$

Le numérateur et le dénominateur sont strictement positifs. **La fonction $f$ est donc strictement croissante sur $[0\,;+\infty[$.**

### Q2.a

> [!INDICATION]
> Pour initialiser la récurrence, calcule $u_1$ et compare les deux premiers termes à chacune des bornes.

> [!INDICATION]
> Dans l’hérédité, applique $f$ aux inégalités supposées vraies. Calcule l’image de chacune des deux bornes.

#### Solution

**Initialisation.** Au rang $0$, on a $u_0=1$ et

$$u_1=\frac{5\times1+4}{1+2}$$

$$u_1=3$$

On a bien $0\leq u_0\leq u_1\leq4$.

**Hérédité.** Supposons $0\leq u_n\leq u_{n+1}\leq4$ à un certain rang $n$. Les quatre nombres sont dans le domaine où $f$ est croissante. On utilise les égalités $u_{n+1}=f(u_n)$ et $u_{n+2}=f(u_{n+1})$ pour transporter les trois inégalités.

$$u_{n+1}\geq f(0)$$

$$u_{n+1}\leq u_{n+2}$$

$$u_{n+2}\leq f(4)$$

On calcule

$$f(0)=2$$

$$f(4)=4$$

Comme $f(0)>0$, on a bien la propriété au rang $n+1$. **Par récurrence, $0\leq u_n\leq u_{n+1}\leq4$ pour tout entier naturel $n$.**

### Q2.b

> [!INDICATION]
> Dans la chaîne d’inégalités, identifie le sens de variation de la suite et une borne valable pour tous les termes.

#### Solution

La comparaison $u_n\leq u_{n+1}$ vaut pour chaque $n$, donc $(u_n)$ est croissante. La borne $4$ majore tous les termes. **D’après le théorème de convergence des suites monotones, $(u_n)$ converge.**

### Q3

> [!INDICATION]
> Étudie la limite de la puissance qui apparaît dans le majorant. Applique le théorème des gendarmes à l’écart $4-u_n$.

#### Solution

La suite géométrique de terme $(1/2)^n$ tend vers zéro, car sa raison est strictement comprise entre $0$ et $1$. Son triple tend donc aussi vers zéro. L’énoncé fournit les deux comparaisons

$$4-u_n\geq0$$

$$4-u_n\leq3\left(\frac12\right)^n$$

Le théorème des gendarmes donne

$$\lim_{n\to+\infty}(4-u_n)=0$$

$$\boxed{\lim_{n\to+\infty}u_n=4}$$

$u_n$ est exprimé en milliers. **À long terme, le modèle prévoit un nombre de collaborateurs satisfaits qui se rapproche de 4 000.**

## Exercice A — Géométrie dans l’espace

Dans un repère orthonormé, on calcule le produit scalaire en multipliant les coordonnées correspondantes puis en additionnant ces produits. Deux directions non colinéaires déterminent un plan. Un vecteur normal au plan est orthogonal à chacune de ces directions.

### Q1

> [!INDICATION]
> Pour tester l’angle au sommet $A$, calcule les deux vecteurs qui partent de $A$ et leur produit scalaire.

#### Solution

On soustrait les coordonnées du point de départ à celles du point d’arrivée. Les coordonnées de $\overrightarrow{AB}$ sont $(1\,;0\,;2)$ et celles de $\overrightarrow{AC}$ sont $(-2\,;5\,;1)$.

$$\overrightarrow{AB}\cdot\overrightarrow{AC}=1\times(-2)+0\times5+2\times1$$

$$\overrightarrow{AB}\cdot\overrightarrow{AC}=0$$

Les vecteurs sont non nuls, donc les droites $(AB)$ et $(AC)$ sont perpendiculaires. **Le triangle $ABC$ est rectangle en $A$.**

### Q2.a

> [!INDICATION]
> Reprends les deux directions du plan utilisées à la question précédente. Vérifie que chacune est orthogonale à $\vec n$.

#### Solution

On calcule les deux produits scalaires avec le vecteur proposé.

$$\vec n\cdot\overrightarrow{AB}=2\times1+1\times0-1\times2$$

$$\vec n\cdot\overrightarrow{AC}=2\times(-2)+1\times5-1\times1$$

Ils sont tous deux nuls. Les vecteurs $\overrightarrow{AB}$ et $\overrightarrow{AC}$ sont non colinéaires puisqu’ils sont non nuls et orthogonaux. **Le vecteur $\vec n$ est donc normal au plan $(ABC)$.**

### Q2.b

> [!INDICATION]
> Utilise les coordonnées du vecteur normal pour trouver les coefficients de $x$, $y$ et $z$. L’appartenance de $A$ au plan fixe le terme constant.

#### Solution

Un plan de vecteur normal de coordonnées $(2\,;1\,;-1)$ a une équation de la forme

$$2x+y-z+d=0$$

On substitue les coordonnées de $A$.

$$2\times2+(-1)-0+d=0$$

On en tire $d=-3$. Une équation cartésienne du plan est donc

$$\boxed{2x+y-z-3=0}$$

### Q2.c

> [!INDICATION]
> Puisque $A$, $B$ et $C$ déterminent un plan unique, teste si les coordonnées de $S$ vérifient son équation.

#### Solution

Les trois premiers points sont non alignés. Ainsi, tout plan qui les contient est $(ABC)$. Pour vérifier l’appartenance de $S$ à ce plan, on évalue le membre de gauche de son équation aux coordonnées de $S$. On obtient $2\times0+1-4-3$, soit $-6$. Il faudrait obtenir zéro pour que $S$ appartienne au plan. **Les quatre points ne sont donc pas coplanaires.**

### Q3.a

> [!INDICATION]
> Une droite est déterminée par un point et un vecteur directeur. Relie la direction de $(d)$ au vecteur normal étudié à la question 2.

#### Solution

Chaque point de la droite s’obtient en partant de $S$ et en ajoutant un multiple réel du vecteur $\vec n$. Le même paramètre $t$ détermine les trois coordonnées du déplacement. Pour $t\in\mathbb R$, on obtient

$$\boxed{\begin{pmatrix}x\\y\\z\end{pmatrix}=\begin{pmatrix}0\\1\\4\end{pmatrix}+t\begin{pmatrix}2\\1\\-1\end{pmatrix}}$$

> [!METHODE]
> Le vecteur normal du plan sert de vecteur directeur à toute droite orthogonale au plan. Les coordonnées du point donné fixent le terme constant de la représentation paramétrique.

### Q3.b

> [!INDICATION]
> Écris les coordonnées du point de paramètre $t$. Remplace $x$, $y$ et $z$ par ces expressions dans l’équation du plan.

#### Solution

L’intersection doit appartenir à la droite et au plan. Le point de paramètre $t$ sur la droite a pour coordonnées $(2t\,;1+t\,;4-t)$. Il appartient au plan si

$$2(2t)+(1+t)-(4-t)-3=0$$

$$6t-6=0$$

On trouve $t=1$. En le reportant dans les trois coordonnées, on obtient **$H(2\,;2\,;3)$**.

### Q4

> [!INDICATION]
> Prends $ABC$ pour base et utilise l’angle droit en $A$ pour calculer son aire.

> [!INDICATION]
> La hauteur issue de $S$ est mesurée perpendiculairement au plan de la base. Quel point déjà trouvé permet de calculer sa longueur ?

#### Solution

Les longueurs des côtés de l’angle droit se calculent à partir des coordonnées des vecteurs.

$$AB=\sqrt{1^2+0^2+2^2}$$

$$AC=\sqrt{(-2)^2+5^2+1^2}$$

On obtient $AB=\sqrt5$ et $AC=\sqrt{30}$. L’aire du triangle rectangle est la moitié du produit de ces longueurs.

$$\mathcal A_{ABC}=\frac{\sqrt5\times\sqrt{30}}{2}$$

Comme $H$ est le pied de la perpendiculaire à $(ABC)$ passant par $S$, on prend $SH$ pour hauteur. Le vecteur $\overrightarrow{SH}$ a pour coordonnées $(2\,;1\,;-1)$.

$$SH=\sqrt{2^2+1^2+(-1)^2}$$

$$SH=\sqrt6$$

La formule du volume du tétraèdre donne

$$V_{SABC}=\frac{\sqrt5\times\sqrt{30}\times\sqrt6}{6}$$

$$\boxed{V_{SABC}=5\ \text{unités de volume}}$$

### Q5.a

> [!INDICATION]
> Calcule les coordonnées du vecteur qui va de $S$ vers $A$, puis sa norme.

#### Solution

En soustrayant les coordonnées de $S$ à celles de $A$, on obtient $(2\,;-2\,;-4)$ pour $\overrightarrow{SA}$. Le repère étant orthonormé,

$$SA=\sqrt{2^2+(-2)^2+(-4)^2}$$

$$SA=\sqrt{24}$$

$$\boxed{SA=2\sqrt6}$$

### Q5.b

> [!INDICATION]
> Choisis les deux vecteurs qui partent du sommet de l’angle demandé. Exprime leur produit scalaire en fonction de leurs normes et du cosinus de l’angle.

#### Solution

Le vecteur $\overrightarrow{SB}$ a pour coordonnées $(3\,;-2\,;-2)$. Avec les coordonnées de $\overrightarrow{SA}$ obtenues en Q5.a, on trouve

$$\overrightarrow{SA}\cdot\overrightarrow{SB}=2\times3+(-2)\times(-2)+(-4)\times(-2)$$

$$\overrightarrow{SA}\cdot\overrightarrow{SB}=18$$

En divisant par $SA\times SB$, on calcule le cosinus.

$$\cos(\widehat{ASB})=\frac{18}{2\sqrt6\times\sqrt{17}}$$

L’angle est compris entre $0^\circ$ et $180^\circ$. On applique la fonction arccosinus à la calculatrice, en mode degrés.

$$\boxed{\widehat{ASB}\approx27{,}0^\circ}$$

## Exercice B — Équations différentielles · Partie A

La dérivée de l’exponentielle composée $x\mapsto\mathrm e^{u(x)}$ est $x\mapsto u'(x)\mathrm e^{u(x)}$. Comme l’exponentielle est strictement croissante et vaut $1$ en $0$, le signe de son exposant suffit pour comparer sa valeur à $1$.

### Q1

> [!INDICATION]
> Applique la dérivation d’une exponentielle composée au premier terme. Dérive ensuite la fonction affine qui lui est ajoutée.

#### Solution

Dans $2\mathrm e^{-x/3}$, la fonction intérieure a pour dérivée $-\tfrac13$. Le coefficient $2$ multiplie la dérivée de l’exponentielle composée. La dérivée du terme $\tfrac23x-2$ vaut $\tfrac23$. On obtient

$$\boxed{g'(x)=-\frac23\mathrm e^{-x/3}+\frac23}$$

### Q2

> [!INDICATION]
> Mets $\tfrac23$ en facteur dans la dérivée. Compare $\mathrm e^{-x/3}$ à $1$ selon le signe de son exposant.

#### Solution

$$g'(x)=\frac23\left(1-\mathrm e^{-x/3}\right)$$

Le facteur $\tfrac23$ est positif. Si $x<0$, l’exposant $-x/3$ est positif et l’exponentielle est supérieure à 1. Le signe de $g'(x)$ est alors négatif.

Si $x>0$, l’exposant est négatif et l’exponentielle est inférieure à 1. Le signe de $g'(x)$ est alors positif. En 0, l’exponentielle vaut 1 et $g'(0)=0$.

**La fonction $g$ est strictement décroissante sur $]-\infty\,;0]$, puis strictement croissante sur $[0\,;+\infty[$.**

### Q3

> [!INDICATION]
> Repère le minimum de $g$ dans ses variations, puis calcule la valeur de $g$ à cette abscisse.

#### Solution

Puisque $g$ décroît strictement jusqu’à $0$ et croît strictement après $0$, son plus petit niveau est $g(0)$ et il est atteint en un seul point.

$$g(0)=2\times1+\frac23\times0-2$$

$$g(0)=0$$

**On a $g(x)>0$ pour $x\ne0$ et $g(0)=0$.**

## Exercice B — Équations différentielles · Partie B

Une équation différentielle $y'=ay$ a pour solutions les fonctions $x\mapsto C\mathrm e^{ax}$, où $C$ est réel. Une condition sur la valeur de la fonction, donnée ici par un point de la courbe, fixe $C$.

### Q1

> [!INDICATION]
> Isole $y'$ pour reconnaître la forme d’équation différentielle du rappel de cours.

#### Solution

$$y'=-\frac13y$$

Le coefficient constant de $y$ est $-\tfrac13$. L’ensemble des solutions sur $\mathbb R$ est constitué des fonctions

$$\boxed{y(x)=C\mathrm e^{-x/3}}$$

avec $C\in\mathbb R$. La dérivée d’une telle fonction est bien son produit par $-\tfrac13$, ce qui vérifie l’équation.

### Q2

> [!INDICATION]
> Traduis l’appartenance de $M$ à la courbe par une condition sur $y(0)$.

#### Solution

Le passage par $M(0\,;2)$ fixe la valeur de $y(0)$ à 2. À l’origine, l’exponentielle vaut 1 et la solution générale donne $y(0)=C$. La constante vaut donc 2, d’où l’unique solution

$$\boxed{y(x)=2\mathrm e^{-x/3}}$$

### Q3.a

> [!INDICATION]
> Donne séparément l’ordonnée du point de tangence et la pente de la tangente. Utilise ensuite la formule de la tangente en $0$.

#### Solution

La tangente au point d’abscisse $a$ d’une courbe de fonction $f$ a pour équation

$$y=f(a)+f'(a)(x-a)$$

Ici, le point de tangence a pour abscisse $0$ et pour ordonnée $2$. On dérive pour déterminer la pente.

$$f'(x)=-\frac23\mathrm e^{-x/3}$$

$$f'(0)=-\frac23$$

En appliquant la formule avec $a=0$, on obtient l’équation de $(\Delta_0)$.

$$\boxed{y=-\frac23x+2}$$

### Q3.b

> [!INDICATION]
> À abscisse fixée, soustrais l’ordonnée de la tangente à celle de la courbe. Reconnais dans cet écart une fonction déjà étudiée.

#### Solution

L’écart entre l’ordonnée de la courbe $\mathcal C_f$ et celle de la tangente $(\Delta_0)$ est

$$f(x)-\left(-\frac23x+2\right)=2\mathrm e^{-x/3}+\frac23x-2$$

$$f(x)-\left(-\frac23x+2\right)=g(x)$$

Dans la partie A, on a établi que $g$ est strictement positive en dehors de $0$, où elle s’annule. Par conséquent, **$\mathcal C_f$ est strictement au-dessus de $(\Delta_0)$ pour toute abscisse non nulle. Les deux se rencontrent en $M(0\,;2)$.**

> [!METHODE]
> Pour comparer deux courbes, étudie le signe de la différence de leurs ordonnées à une même abscisse. Les zéros de la différence sont les abscisses des points communs.

## Exercice B — Équations différentielles · Partie C

On applique la formule de la tangente à une abscisse quelconque. Une fois l’intersection avec l’axe des abscisses trouvée, on dispose de deux points pour tracer la tangente.

### Q1

> [!INDICATION]
> Écris l’équation de la tangente en $a$, puis exprime $f'(a)$ à l’aide de $f(a)$.

> [!INDICATION]
> Sur l’axe des abscisses l’ordonnée s’annule. Vérifie que le facteur commun à toute l’expression peut être simplifié.

#### Solution

L’équation différentielle satisfaite par $f$ donne $f'(a)=-\tfrac13f(a)$. La tangente $(\Delta_a)$ a donc pour équation

$$y=f(a)-\frac{f(a)}{3}(x-a)$$

$$y=f(a)\left(1-\frac{x-a}{3}\right)$$

Comme $f(a)>0$ pour tout $a\in\mathbb R$, l’équation $y=0$ équivaut à

$$1-\frac{x-a}{3}=0$$

$$\boxed{x=a+3}$$

**La tangente coupe l’axe des abscisses au point $P(a+3\,;0)$.** L’intersection est située trois unités vers la droite à partir de l’abscisse de tangence.

### Q2

> [!INDICATION]
> Applique le résultat précédent à l’abscisse de $B$. Quels sont les deux points à placer pour tracer la tangente ?

#### Solution

Le point $B$ est l’intersection de $\mathcal C_f$ avec la verticale d’abscisse $-2$. Son ordonnée vaut $2\mathrm e^{2/3}$. Pour le point $P$ de l’axe des abscisses, on calcule

$$x_P=-2+3$$

$$x_P=1$$

On marque $P(1\,;0)$ et on trace **la droite $(BP)$, qui est la tangente $(\Delta_{-2})$**.

## Bilan

- **Variations.** Entraîne-toi à passer du signe de la dérivée aux variations et à faire le trajet inverse sur un tableau. Les questions 3 et 5 du QCM travaillent ces deux lectures.
- **Probabilités.** Associe « parmi » à un conditionnement, et conserve les valeurs non arrondies jusqu’au résultat demandé. Dans une loi binomiale, traduis le seuil en inégalité sur un entier avant de calculer une probabilité cumulée.
- **Suites.** Cherche un écart géométrique dans une récurrence affine. Quand une fonction transforme un terme en son successeur, vérifie que l’intervalle de travail est préservé. L’exercice 3 illustre l’usage du logarithme pour trouver le premier rang qui franchit un seuil, et celui du théorème des gendarmes pour déduire une limite d’un encadrement.
- **Géométrie.** Le produit scalaire sert à établir une perpendicularité, à trouver une équation de plan et à calculer le cosinus d’un angle. Revois la méthode de l’exercice A pour trouver le pied d’une hauteur par substitution.
- **Tangentes.** La formule de la tangente donne à la fois son ordonnée en tout point et sa position par rapport à la courbe via une différence. Dans l’exercice B, le fait que $f'$ soit proportionnelle à $f$ permet de localiser l’intersection avec l’axe horizontal.
