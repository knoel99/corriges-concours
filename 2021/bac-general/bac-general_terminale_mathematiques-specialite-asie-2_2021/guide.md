# Bac général Terminale — Mathématiques (spécialité) — Asie (2) 2021 · Corrigé guidé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | GPT-6.2 Sol | max · standard | non renseignée | — |
| Révision | GPT-6.3 Astra | ultra · standard | 15/12/2026 | [voir le diff](https://github.com/knoel99/corriges-concours/commit/f3f46a3c5e4523c77c2cffc583a79e64297d9723#diff-2949733d518286ba650cf0764215d0a6d663a7d6d6cd2ee08283adc8c9be3689) |

## Présentation du sujet

L’épreuve dure quatre heures. Le candidat traite les exercices 1, 2 et 3, puis choisit entre les options A et B. Chaque exercice vaut cinq points. Les deux options sont corrigées ici.

Le QCM porte sur les limites, la convexité et les suites. Les exercices suivants enchaînent les calculs de projection et de volume, puis le dénombrement, l’espérance et la loi binomiale. L’option A étudie successivement deux modèles de croissance du bambou, l’un défini par une récurrence et l’autre par une équation différentielle. L’option B étudie la convergence d’une suite définie avec le logarithme.

Les premières questions des exercices 2 et 3 sont rapides. La projection et l’étude de la suite en B mobilisent plusieurs résultats successifs. Prévoir 55 minutes par exercice laisse 20 minutes pour la relecture.

## Exercice 1 — QCM

L’énoncé demande d’indiquer le numéro de chaque question et la lettre choisie, sans justification. La question 5 présente une anomalie.

### Q1

> [!INDICATION]
> Dériver le produit entier pour examiner les deux premières propositions. Pour la limite, ramener l’étude à un quotient en posant $t=-x$.

#### Solution

**Réponse C.** Avec $t=-x$, l’expression de la fonction devient

$$
f(-t)=\frac{t^2+2t-1}{e^t}
$$

En $+\infty$, la croissance comparée donne $\frac{t}{e^t}\to 0$. Pour le terme du second degré, on peut appliquer le même résultat à $t/2$, car

$$
\frac{t^2}{e^t}=4\left(\frac{t/2}{e^{t/2}}\right)^2
$$

Ce terme tend donc vers zéro, comme $1/e^t$. Il en résulte

$$
\boxed{\lim_{x\to-\infty}f(x)=0}
$$

La règle $(uv)'=u'v+uv'$ donne

$$
f'(x)=\bigl((2x-2)+(x^2-2x-1)\bigr)e^x
$$

$$
f'(x)=(x^2-3)e^x
$$

La proposition A omet le terme issu de la dérivation de l’exponentielle. La dérivée en $-2$ vaut $e^{-2}$, qui est positif, ce qui écarte B.

### Q2

> [!INDICATION]
> Étudier séparément le dénominateur en $-\infty$ et en $+\infty$. Pour une éventuelle asymptote verticale, examiner où la fonction est définie et continue.

#### Solution

**Réponse C.** En $-\infty$, $e^x$ tend vers zéro et le dénominateur tend vers $5$. En $+\infty$, le dénominateur tend vers $+\infty$ et le numérateur reste constant. On a donc

$$
\lim_{x\to-\infty} f(x)=\frac35
$$

$$
\lim_{x\to+\infty} f(x)=0
$$

Les deux limites étant finies et distinctes, la courbe admet **deux asymptotes horizontales**, d’équations $y=\frac35$ et $y=0$. Le dénominateur reste strictement positif sur $\mathbb R$, ce qui assure la continuité de $f$ en toute abscisse réelle et exclut une asymptote verticale.

> [!METHODE]
> Une limite finie $\ell$ en $+\infty$ ou en $-\infty$ donne une asymptote horizontale d’équation $y=\ell$.

### Q3

> [!INDICATION]
> La courbe représente $f''$. Repérer ses portions au-dessus et au-dessous de l’axe des abscisses.

> [!INDICATION]
> Pour les points d’inflexion, relever les passages d’un côté de l’axe à l’autre. Pour les variations de $f'$, utiliser le signe de sa dérivée.

#### Solution

**Réponse B.** Sur le graphique du sujet, la courbe de la dérivée seconde coupe l’axe en $-3$, $2$ et $5$. De gauche à droite, son signe est négatif, puis positif, puis négatif, puis positif.

Le signe positif de $f''$ correspond à la convexité de $f$, le signe négatif à sa concavité. Ces changements de signe donnent **trois points d’inflexion** de la courbe de $f$.

La concavité sur $[2\,;\,3]$ écarte A. Sur $[0\,;\,2[$, $f''$ est strictement positive. La fonction $f'$ est donc croissante sur $[0\,;\,2]$, ce qui écarte C.

> [!PIEGE]
> Quand la courbe de $f''$ touche l’axe et repart du même côté, $f$ conserve sa convexité ou sa concavité. Pour repérer une inflexion, chercher un changement de signe.

### Q4

> [!INDICATION]
> Étudier le signe de $u_{n+1}-u_n$. Pour la valeur $2021$, encadrer cette valeur par deux termes consécutifs dans la partie croissante de la suite.

#### Solution

**Réponse A.** Développons la différence.

$$
u_{n+1}-u_n=(n+1)^2-n^2-17
$$

$$
u_{n+1}-u_n=2n-16
$$

La différence est négative pour $n<8$, nulle pour $n=8$ et positive pour $n>8$. Le minimum vaut **$-52$**, atteint aux rangs 8 et 9. La suite est minorée et finit par croître, ce qui écarte B.

Pour tester C, les calculs donnent

$$
u_{54}=2018
$$

$$
u_{55}=2110
$$

Avant le rang 9, les termes sont au plus égaux à 20. À partir du rang 9, la suite croît et franchit la valeur 2021 entre les rangs consécutifs 54 et 55. La proposition C est donc fausse.

### Q5

> [!INDICATION]
> Identifier ce que représentent les variables `u` et `n` à chaque passage. Vérifier ensuite si le test de la boucle peut devenir faux.

> [!INDICATION]
> Chercher le nombre $a$ laissé inchangé par la mise à jour. Étudier l’écart $a-u_n$ pour savoir de quel côté de $a$ les termes restent.

#### Solution

**Aucune proposition n’est exacte.** La variable `u` contient le terme de rang `n`. Chaque tour applique la relation de récurrence et avance d’un rang.

La valeur d’équilibre vérifie $a=0{,}75a+5$, ce qui donne $a=20$. Étudions l’écart à cette valeur.

$$
20-u_{n+1}=0{,}75(20-u_n)
$$

L’écart initial vaut $18$ et il est multiplié par $0{,}75$ à chaque tour. Ainsi, pour tout $n$,

$$
u_n=20-18\times0{,}75^n
$$

L’écart reste strictement positif. Tous les termes restent donc inférieurs à $20$. **Le test `u < 45` reste vrai et la fonction n’atteint jamais `return n`.**

> [!METHODE]
> Une boucle de seuil renvoie le premier rang où son test devient faux, à condition qu’un tel rang existe. Une borne valable à tout rang permet de vérifier si le seuil est atteignable.

## Exercice 2 — Géométrie dans l’espace

Dans un repère orthonormé, le produit scalaire est la somme des produits des coordonnées correspondantes. La norme est la racine carrée de la somme des carrés des coordonnées.

### Q1

> [!INDICATION]
> Écrire les coordonnées de $D$ et de $C$ à l’aide des arêtes du pavé, puis utiliser la formule du milieu. Tenir compte du fait que $A$ est l’origine.

#### Solution

La direction de $\overrightarrow{AD}$ donne $D(0\,;\,1\,;\,0)$. On ajoute $\overrightarrow{AB}$ pour obtenir $C(1\,;\,1\,;\,0)$. La moyenne des coordonnées respectives donne le milieu $K(\frac12\,;\,1\,;\,0)$.

Pour un vecteur issu de l’origine $A$, les coordonnées sont celles du point d’arrivée. En utilisant aussi les coordonnées de $L$ données dans l’énoncé, on trouve

$$
\boxed{\overrightarrow{AK}=\begin{pmatrix}\tfrac12\\1\\0\end{pmatrix}}
$$

$$
\boxed{\overrightarrow{AL}=\begin{pmatrix}0\\1\\\tfrac32\end{pmatrix}}
$$

### Q2.a

> [!INDICATION]
> Choisir deux directions non colinéaires du plan. Tester l’orthogonalité de $\vec n$ à chacune avec le produit scalaire.

#### Solution

Les vecteurs $\overrightarrow{AK}$ et $\overrightarrow{AL}$ dirigent le plan. Ils sont non colinéaires, car $\overrightarrow{AK}$ a une abscisse non nulle et $\overrightarrow{AL}$ est un vecteur non nul d’abscisse nulle. Calculons les deux produits scalaires.

$$
\vec n\cdot\overrightarrow{AK}=6\times\tfrac12-3\times1+2\times0
$$

$$
\vec n\cdot\overrightarrow{AL}=6\times0-3\times1+2\times\tfrac32
$$

Les deux produits sont nuls. Comme $\vec n$ est non nul et orthogonal à deux directions non colinéaires du plan, **$\vec n$ est normal à $(AKL)$**.

### Q2.b

> [!INDICATION]
> Utiliser les coordonnées du vecteur normal comme coefficients de $x$, $y$ et $z$. Choisir un point du plan qui permet de déterminer facilement le terme constant.

#### Solution

Une équation cartésienne de $(AKL)$ est de la forme

$$
6x-3y+2z+d=0
$$

Le point $A(0\,;\,0\,;\,0)$ vérifie cette équation. La substitution donne $d=0$, d’où

$$
\boxed{6x-3y+2z=0}
$$

### Q2.c

> [!INDICATION]
> Une droite se décrit à l’aide d’un point et d’un vecteur directeur. Utiliser le résultat de Q2.a pour choisir sa direction.

#### Solution

On choisit $\vec n$ comme vecteur directeur puisque $\Delta$ est perpendiculaire à $(AKL)$.

Un point $M$ de la droite vérifie $\overrightarrow{DM}=t\vec n$, avec $t\in\mathbb R$. On ajoute les coordonnées de $D(0\,;\,1\,;\,0)$ à celles de $t\vec n$.

$$
\boxed{\begin{cases}
x=6t\\
y=1-3t\\
z=2t
\end{cases}}
$$

> [!METHODE]
> Les coefficients de l’équation cartésienne donnent une direction normale au plan. Cette direction fournit le vecteur directeur de toute droite perpendiculaire à ce plan.

### Q2.d

> [!INDICATION]
> Le pied de la perpendiculaire appartient à la droite et au plan. Introduire les trois coordonnées paramétrées dans l’équation cartésienne.

#### Solution

Le projeté orthogonal est l’intersection de $\Delta$ avec $(AKL)$. Un point de $\Delta$ appartient au plan si

$$
6(6t)-3(1-3t)+2(2t)=0
$$

$$
49t-3=0
$$

Cette équation a pour unique solution $t=\frac3{49}$. Pour ce paramètre, $x=\frac{18}{49}$, $y=1-\frac9{49}$ et $z=\frac6{49}$. Le point d’intersection est donc **$N(\frac{18}{49}\,;\,\frac{40}{49}\,;\,\frac6{49})$**.

### Q3.a

> [!INDICATION]
> Repérer l’angle droit dans $ADK$. Pour la hauteur, chercher le projeté orthogonal de $L$ sur la face de base du pavé.

#### Solution

Les droites $(DC)$ et $(AD)$ sont perpendiculaires, donc $ADK$ est rectangle en $D$. Son aire est

$$
\mathcal A_{ADK}=\frac{AD\times DK}{2}
$$

Comme $AD=1$ et $DK=\frac12$, l’aire vaut $\frac14$.

Le vecteur $\overrightarrow{DL}$ suit l’axe des cotes, perpendiculaire au plan de base. La hauteur issue de $L$ vaut donc $DL$, soit $\frac32$.

$$
V_{ADKL}=\frac13\times\frac14\times\frac32
$$

**Le volume vaut $\frac18$ d’unité de volume.**

### Q3.b

> [!INDICATION]
> Identifier la longueur du segment qui mesure la distance. Réutiliser le paramètre trouvé en Q2.d pour calculer cette longueur.

#### Solution

La distance d’un point à un plan est la distance à son projeté orthogonal. Le paramètre trouvé pour $N$ donne

$$
\overrightarrow{DN}=\frac3{49}\vec n
$$

La norme de $\vec n$ vaut $\sqrt{6^2+(-3)^2+2^2}$, soit $7$. On multiplie cette norme par $\frac3{49}$ pour obtenir **la distance $DN=\frac37$**.

### Q3.c

> [!INDICATION]
> Écrire de nouveau la formule du volume en choisissant $AKL$ pour base. Quel sommet donne la hauteur associée ?

#### Solution

Pour la base $AKL$, le sommet opposé est $D$ et la hauteur est $DN$. Le volume s’écrit

$$
V_{ADKL}=\frac13\mathcal A_{AKL}\times DN
$$

$$
\mathcal A_{AKL}=\frac{3V_{ADKL}}{DN}
$$

$$
\mathcal A_{AKL}=\frac{3\times\frac18}{\frac37}
$$

**L’aire de $AKL$ vaut $\frac78$ d’unité d’aire.**

## Exercice 3 — Tickets cœurs

Le dénombrement donne la probabilité de succès sur un ticket. Elle sert ensuite à calculer un gain moyen et à identifier la loi du nombre de succès.

### Q1

> [!INDICATION]
> Imaginer que les trois cases sont choisies l’une après l’autre. Combien de fois la même grille apparaît-elle si l’on retient l’ordre des choix ?

#### Solution

On a neuf choix pour la première case, huit pour la deuxième et sept pour la troisième. Chaque ensemble de trois cases est alors compté $3!$ fois, une fois par ordre de sélection. Le nombre de tickets distincts est donc

$$
\binom93=\frac{9\times8\times7}{3\times2\times1}
$$

On trouve **84 placements possibles**.

### Q2

> [!INDICATION]
> Faire le compte séparément pour les alignements horizontaux, verticaux et diagonaux. Chaque alignement doit occuper trois cases.

#### Solution

Sur une grille de côté trois, un alignement de trois cœurs remplit une ligne entière, une colonne entière ou l’une des deux diagonales d’un coin au coin opposé. Il y a trois lignes, trois colonnes et deux diagonales. Ces huit configurations sont distinctes.

Les placements sont équiprobables. En notant $G$ l’événement « le ticket est gagnant », on divise le nombre de cas favorables par le nombre total de cas.

$$
\mathbb P(G)=\frac8{84}
$$

$$
\boxed{\mathbb P(G)=\frac2{21}}
$$

### Q3

> [!INDICATION]
> Calculer la variation du compte du joueur dans les deux cas. Pondérer chaque variation par la probabilité du cas correspondant.

#### Solution

Soit $Y$ le gain net en euros. Un ticket gagnant rapporte $5-1$, soit $4$ euros. Un ticket perdant coûte $1$ euro, donc $Y=-1$ avec une probabilité de $\frac{19}{21}$.

L’espérance d’une variable à valeurs finies est la somme de ses valeurs pondérées par leurs probabilités. Ici,

$$
\mathbb E(Y)=4\times\frac2{21}+(-1)\times\frac{19}{21}
$$

$$
\boxed{\mathbb E(Y)=-\frac{11}{21}}
$$

Le gain moyen est négatif, avec une perte d’environ $0{,}52$ euro par ticket. **Le jeu est donc défavorable au joueur en moyenne.**

### Q4.a

> [!INDICATION]
> Identifier l’épreuve élémentaire, son succès et le nombre de répétitions. Vérifier la condition sur les liens entre les répétitions.

#### Solution

Chaque ticket est une épreuve de Bernoulli de probabilité de succès $\frac2{21}$. Les vingt générations sont indépendantes et $X$ compte les succès. Ainsi,

$$
\boxed{X\sim\mathcal B\left(20\,;\,\frac2{21}\right)}
$$

### Q4.b

> [!INDICATION]
> Fixer d’abord cinq positions pour les tickets gagnants. Calculer la probabilité de cette configuration, puis compter les choix possibles de ces positions.

#### Solution

Pour cinq positions gagnantes fixées, l’indépendance donne un produit de cinq facteurs $\frac2{21}$ et de quinze facteurs $\frac{19}{21}$. On additionne les probabilités des $\binom{20}{5}$ choix possibles de ces positions.

$$
\mathbb P(X=5)=\binom{20}{5}\left(\frac2{21}\right)^5\left(\frac{19}{21}\right)^{15}
$$

Arrondie au millième, elle vaut

$$
\boxed{\mathbb P(X=5)\approx 0{,}027}
$$

### Q4.c

> [!INDICATION]
> Chercher l’événement contraire de « au moins un ticket gagnant ». Exprimer sa probabilité à partir d’une seule configuration de vingt tickets.

#### Solution

L’événement $X=0$ exige vingt échecs indépendants. Ainsi,

$$
\mathbb P(X=0)=\left(\frac{19}{21}\right)^{20}
$$

L’événement demandé est le contraire de celui-ci, d’où

$$
\mathbb P(X\ge 1)=1-\left(\frac{19}{21}\right)^{20}
$$

$$
\boxed{\mathbb P(X\ge 1)\approx 0{,}865}
$$

**Sur un lot de vingt tickets, la probabilité d’en obtenir au moins un gagnant est d’environ $86{,}5\,\%$.**

## Exercice A — Partie I — Modèle discret

Le modèle donne l’évolution d’un jour au suivant. Pour obtenir une formule à tout rang, étudier l’écart à la taille maximale.

### Q1

> [!INDICATION]
> Calculer d’abord l’écart à la taille maximale au jour zéro. Appliquer le coefficient de croissance à cet écart pour obtenir le gain du premier jour.

#### Solution

L’écart initial vaut $19$ m. Le modèle ajoute $0{,}05$ fois cet écart à la taille initiale.

$$
u_1=1+0{,}05(20-1)
$$

$$
\boxed{u_1=1{,}95}
$$

Le bambou a grandi de $0{,}95$ m en un jour.

### Q2.a

> [!INDICATION]
> Distribuer le coefficient $0{,}05$ dans la parenthèse, puis regrouper les termes contenant $u_n$.

#### Solution

En développant la relation donnée, on trouve

$$
u_{n+1}=u_n+0{,}05\times20-0{,}05u_n
$$

Le coefficient de $u_n$ vaut $1-0{,}05$ et le terme constant vaut $0{,}05\times20$. Ainsi, pour tout entier naturel $n$,

$$
\boxed{u_{n+1}=0{,}95u_n+1}
$$

### Q2.b

> [!INDICATION]
> Remplacer $u_{n+1}$ par son expression dans $20-u_{n+1}$. Mettre l’expression obtenue sous la forme d’un multiple de $20-u_n$.

#### Solution

Pour tout entier naturel $n$,

$$
v_{n+1}=20-(0{,}95u_n+1)
$$

$$
v_{n+1}=19-0{,}95u_n
$$

Puisque $19=0{,}95\times20$, on peut factoriser le membre de droite en $0{,}95(20-u_n)$. Par définition de $v_n$,

$$
v_{n+1}=0{,}95v_n
$$

Par ailleurs, $v_0=20-1$. **La suite $(v_n)$ est géométrique de terme initial $19$ et de raison $0{,}95$.**

> [!METHODE]
> Dans une suite vérifiant $u_{n+1}=au_n+b$, une valeur d’équilibre $s$ vérifie $s=as+b$. L’écart à $s$ évolue alors par multiplication par $a$, ce qui donne une suite géométrique.

### Q2.c

> [!INDICATION]
> Utiliser le terme général d’une suite géométrique dont le premier terme est au rang zéro. Revenir ensuite de $v_n$ à $u_n$.

#### Solution

Pour une suite géométrique de raison $q$ et de terme initial $v_0$, le terme au rang $n$ est $v_0q^n$. Ici,

$$
v_n=19\times0{,}95^n
$$

Pour retrouver la taille, on retranche cet écart à $20$. Ainsi, pour tout $n$,

$$
\boxed{u_n=20-19\times0{,}95^n}
$$

### Q3

> [!INDICATION]
> Appliquer le résultat de cours sur la limite des puissances d’un nombre compris strictement entre zéro et un.

#### Solution

Puisque $0<0{,}95<1$, les puissances $0{,}95^n$ tendent vers zéro. Il en est de même de l’écart $19\times0{,}95^n$. Par différence,

$$
\boxed{\lim_{n\to+\infty}u_n=20}
$$

Le bambou se rapproche de **20 m**. L’écart reste positif à chaque rang fini, ce qui donne une approche par valeurs inférieures.

## Exercice A — Partie II — Modèle continu

Dans le modèle continu, la dérivée de la taille donne la vitesse instantanée, en mètres par jour.

### Q1

> [!INDICATION]
> Dériver l’exponentielle en tenant compte du coefficient de $t$. Calculer séparément le membre de droite de $(E)$ avec $y=L$, puis vérifier la valeur initiale.

#### Solution

La fonction $L$ est dérivable sur $[0\,;\,+\infty[$. La dérivée de $e^{at}$ est $ae^{at}$, donc

$$
L'(t)=-19(-0{,}05)e^{-0{,}05t}
$$

$$
L'(t)=0{,}95e^{-0{,}05t}
$$

D’autre part, en substituant $L$ dans le membre de droite de l’équation,

$$
0{,}05(20-L(t))=0{,}05\times19e^{-0{,}05t}
$$

Cette expression coïncide avec $L'(t)$ pour tout $t\ge 0$. **La fonction $L$ est bien solution de $(E)$.**

À l’instant initial, $e^0=1$ et la taille vaut $20-19$ mètres.

$$
\boxed{L(0)=1}
$$

### Q2.a

> [!INDICATION]
> Comparer les valeurs de la dérivée aux instants zéro et cinq. Pour comparer les deux exponentielles, utiliser la croissance de la fonction exponentielle.

#### Solution

Les vitesses, en mètres par jour, sont données par

$$
L'(0)=0{,}95
$$

$$
L'(5)=0{,}95e^{-0{,}25}
$$

Comme $-0{,}25<0$ et que l’exponentielle est croissante, $e^{-0{,}25}<e^0$. Donc **$L'(5)<L'(0)$**. La vitesse a diminué de $0{,}95$ m/jour à environ $0{,}740$ m/jour entre ces deux instants.

### Q2.b

> [!INDICATION]
> Étudier la limite de l’exponentielle intervenant dans $L'(t)$. Relier la vitesse à l’écart $20-L(t)$.

#### Solution

Quand $t$ tend vers $+\infty$, l’exposant $-0{,}05t$ tend vers $-\infty$. L’exponentielle tend donc vers zéro, d’où

$$
\boxed{\lim_{t\to+\infty}L'(t)=0}
$$

**Cette limite est cohérente avec le modèle.** L’écart à la taille maximale vaut $19e^{-0{,}05t}$ et tend aussi vers zéro. La vitesse de croissance est proportionnelle à cet écart. Elle devient donc de plus en plus faible à mesure que la taille se rapproche de $20$ m.

## Exercice B — Partie I

Les premières valeurs du tableur permettent de formuler une conjecture.

### Q1

> [!INDICATION]
> Repérer la cellule qui contient le terme précédent. Reporter sa référence à la place de $x$ dans l’expression de $f(x)$.

#### Solution

B2 contient le terme initial $u_0$, et B3 doit contenir $u_1=f(u_0)$. Dans le tableur, `LN` désigne le logarithme népérien. On saisit en B3

**`=B2-LN(B2-1)`**

La référence B2 est relative. Une recopie en B4 la décale d’une ligne, et la formule prend alors B3 comme terme précédent.

### Q2

> [!INDICATION]
> Observer l’ordre des valeurs successives. Chercher le nombre dont les dernières valeurs affichées semblent se rapprocher.

#### Solution

Chaque valeur affichée est inférieure à la précédente. À partir de $10$, les dernières valeurs se rapprochent de $2$ par valeurs supérieures. On conjecture que **la suite $(u_n)$ est décroissante et tend vers $2$**.

> [!METHODE]
> Des valeurs approchées à quelques rangs suggèrent un comportement. Pour le démontrer, établir une propriété valable à chaque rang à partir de la relation de récurrence.

## Exercice B — Partie II

L’étude des variations de $f$ permet de minorer toutes les valeurs prises par la fonction.

### Q1

> [!INDICATION]
> Préciser de quel côté $x$ approche $1$. Utiliser la limite du logarithme au voisinage de zéro par valeurs positives.

#### Solution

Sur le domaine, $x$ approche $1$ par la droite. Alors $x-1$ tend vers $0^+$ et son logarithme vers $-\infty$.

L’opposé du logarithme tend donc vers $+\infty$ tandis que $x$ a une limite finie. Ainsi,

$$
\boxed{\lim_{x\to1^+} f(x)=+\infty}
$$

### Q2.a

> [!INDICATION]
> Appliquer la règle de dérivation de $\ln g$ avec $g(x)=x-1$. Réduire ensuite les deux termes de la dérivée au même dénominateur.

#### Solution

La dérivée de $\ln g$ est $g'/g$ lorsque $g$ est dérivable et strictement positive. Ici, $g(x)=x-1$ est positive sur le domaine et sa dérivée vaut $1$. Pour tout $x>1$,

$$
f'(x)=1-\frac1{x-1}
$$

Le numérateur après mise au même dénominateur est $(x-1)-1$. On trouve

$$
\boxed{f'(x)=\frac{x-2}{x-1}}
$$

### Q2.b

> [!INDICATION]
> Le signe du dénominateur est fixé sur le domaine. Étudier celui du numérateur et calculer $f$ à l’abscisse où $f'$ s’annule.

#### Solution

Sur le domaine, $x-1>0$. Le signe de $f'$ est donc celui de $x-2$. La fonction décroît strictement sur $]1\,;\,2]$ puis croît strictement sur $[2\,;\,+\infty[$. Au point de changement de variation,

$$
f(2)=2-\ln(1)
$$

Comme $\ln(1)=0$, le minimum vaut $2$. La limite à droite de $1$ a été calculée en Q1. La limite en $+\infty$ est admise dans l’énoncé. Le tableau est donc

$$
\begin{array}{c|ccccc}
x & 1 & & 2 & & +\infty \\
\hline
f'(x) & & - & 0 & + & \\
\hline
f(x) & +\infty & \searrow & 2 & \nearrow & +\infty
\end{array}
$$

### Q2.c

> [!INDICATION]
> Lire dans le tableau le plus petit niveau atteint sur la branche qui commence en $2$.

#### Solution

Sur la branche croissante, l’image de $2$ est le minimum. Comme $f(2)=2$, on a pour tout $x\ge 2$

$$
\boxed{f(x)\ge 2}
$$

## Exercice B — Partie III

La minoration de $f$ fournit une borne pour la suite et aide à comparer deux termes consécutifs.

### Q1

> [!INDICATION]
> Vérifier la propriété au rang zéro. Pour l’hérédité, appliquer à $x=u_n$ le résultat obtenu à la fin de la partie II.

#### Solution

**Initialisation.** Le terme $u_0=10$ est défini et vérifie $u_0\ge 2$.

**Hérédité.** Supposons $u_n$ défini et supérieur ou égal à $2$. Il appartient au domaine de $f$, donc $u_{n+1}=f(u_n)$ est défini. En outre, la Q2.c de la partie II donne $f(u_n)\ge 2$. Le terme suivant vérifie donc la propriété.

**Conclusion.** Par récurrence, pour tout entier naturel $n$,

$$
\boxed{u_n\ge 2}
$$

> [!METHODE]
> Pour une suite obtenue en itérant une fonction, montrer que l’image d’un intervalle reste dans cet intervalle suffit à prouver par récurrence que tous les termes y appartiennent, dès que le premier y est.

### Q2

> [!INDICATION]
> Calculer $u_{n+1}-u_n$. Utiliser la minoration précédente pour situer l’argument du logarithme par rapport à $1$.

#### Solution

Par définition de la suite,

$$
u_{n+1}-u_n=-\ln(u_n-1)
$$

La minoration $u_n\ge 2$ donne $u_n-1\ge 1$. Le logarithme népérien est croissant et vaut zéro en $1$. Le logarithme de $u_n-1$ est donc positif ou nul, et son opposé est négatif ou nul. **La suite $(u_n)$ est décroissante.**

La stricte croissance de $f$ au-delà de 2 donne aussi $f(u_n)>f(2)$ dès que $u_n>2$. Comme $u_0=10$, une récurrence donne $u_n>2$ à tout rang. La décroissance est donc stricte.

### Q3

> [!INDICATION]
> Rassembler le sens de variation et la borne adaptés au théorème de convergence des suites monotones.

#### Solution

Une suite décroissante et minorée converge. Les Q1 et Q2 établissent ces deux conditions. **La suite converge donc vers une limite finie $L$.** L’inégalité $u_n\ge 2$ donne $L\ge 2$ par passage à la limite.

### Q4

> [!INDICATION]
> Écrire l’équation admise en remplaçant $f$ par son expression. Utiliser la valeur du logarithme en $1$ et sa stricte croissance.

#### Solution

Comme $L\ge 2$, $L$ appartient au domaine de $f$. L’égalité admise $f(L)=L$ s’écrit

$$
L-\ln(L-1)=L
$$

$$
\ln(L-1)=0
$$

Le logarithme s’annule uniquement en $1$. On en déduit $L-1=1$, soit

$$
\boxed{L=2}
$$

> [!METHODE]
> Établir d’abord la convergence de la suite. L’équation de point fixe sert ensuite à identifier sa limite.

## Bilan

- En analyse, lire le signe de la dérivée seconde pour identifier les changements de convexité. Pour les limites qui associent une exponentielle et un polynôme, placer l’exponentielle au dénominateur afin d’appliquer la croissance comparée.
- En géométrie, partir de deux directions du plan pour vérifier un vecteur normal. Écrire ensuite la droite perpendiculaire et l’intersecter avec le plan. Le choix de la base du tétraèdre permet de passer du volume à une aire en utilisant le projeté orthogonal.
- En probabilités, compter des choix de cases sans ordre, puis expliciter l’équiprobabilité avant de diviser. Pour des essais indépendants répétés, identifier les paramètres de la loi binomiale et penser à l’événement contraire pour « au moins un succès ».
- Pour une récurrence affine, suivre l’écart à l’équilibre. Pour une itération de fonction, établir une borne par récurrence, étudier le signe de la différence de deux termes, puis utiliser la convergence monotone avant de résoudre l’équation de point fixe.
