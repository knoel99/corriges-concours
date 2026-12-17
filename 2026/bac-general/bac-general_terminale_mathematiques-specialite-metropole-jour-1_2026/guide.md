# Bac général Terminale — Mathématiques (spécialité) — Métropole jour 1 2026 · Corrigé guidé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | GPT-6.2 Sol | max · standard | non renseignée | — |
| Révision | GPT-6.3 Astra | max · standard | 12/12/2026 | [voir le diff](https://github.com/knoel99/corriges-concours/commit/c290abfddbb7e5ec1a0e3e39061efa5a7fb4b74f#diff-c1764dc8446e599cf9b29dc1d9d6c77d911aee787657ecad9dd6ff8f9f560d6a) |

## Présentation du sujet

L’épreuve du 16 juin 2026 dure quatre heures. Les quatre exercices sont obligatoires et indépendants. L’énoncé autorise une calculatrice avec mode examen actif ou une calculatrice sans mémoire de type collège.

- **Exercice 1 (5 points).** La partie A exploite un arbre de probabilités. La partie B enchaîne espérance, variance, changement d’échelle et inégalité de Bienaymé-Tchebychev appliquée à une moyenne.
- **Exercice 2 (4 points).** Quatre affirmations sont à justifier. Les trois premières mobilisent les coordonnées, les vecteurs et le produit scalaire dans l’espace. La quatrième fait distinguer les choix ordonnés des choix sans ordre.
- **Exercice 3 (6 points).** Deux modèles se succèdent. L’équation différentielle décrit le chauffage en temps continu. Une suite récurrente décrit ensuite le refroidissement par pas de dix minutes.
- **Exercice 4 (5 points).** Une lecture graphique détermine les paramètres d’une fonction logarithmique. L’étude analytique conduit à ses variations, à une résolution numérique et à un calcul d’aire.

Les débuts des exercices 1, 3 et 4 offrent des questions courtes qui fournissent des résultats réutilisés. Le seuil de taille de l’échantillon dans l’exercice 1 et l’existence d’une solution dans l’exercice 4 demandent une rédaction plus détaillée. Sur les quatre heures, prévoir un peu plus de temps pour l’exercice 3, qui comporte deux modèles et un programme, puis garder une marge de relecture pour les quatre justifications de l’exercice 2 et les changements d’unité de temps.

## Exercice 1 — Partie A

L’arbre distingue la part de chaque groupe de familles et les proportions mesurées à l’intérieur de ces groupes. Sur un chemin, on multiplie les probabilités. Pour un événement accessible par plusieurs chemins distincts, on additionne les probabilités des chemins.

### Q1.a

> [!INDICATION]
> Repérer la proportion donnée pour l’ensemble des familles qui font la traversée.

#### Solution

L’événement $C$ désigne la réservation d’une cabine. Le pourcentage associé à cet événement sur l’ensemble des familles est 75 %.

$$\boxed{P(C)=0{,}75}$$

### Q1.b

> [!INDICATION]
> Pour chaque embranchement, chercher la proportion fournie et celle que l’on obtient par complément à 1.

#### Solution

D’après la proportion de familles qui réservent un emplacement, $P(V)=0{,}30$. Parmi ces familles, 80 % réservent une cabine, d’où $P_V(C)=0{,}80$. Au départ de l’arbre, les deux branches correspondent à $V$ et à son contraire. Au nœud $V$, les branches correspondent à $C$ et à son contraire, parmi les familles de ce groupe.

$$P(\overline V)=1-0{,}30$$

$$P_V(\overline C)=1-0{,}80$$

Les quatre pointillés sont ainsi complétés.

```text
Départ
├── 0,30 → V
│   ├── 0,80 → C
│   └── 0,20 → C contraire
└── 0,70 → V contraire
    ├───────→ C
    └───────→ C contraire
```

### Q2

> [!INDICATION]
> Repérer l’unique chemin de l’arbre qui réalise les deux réservations.

#### Solution

Les familles qui effectuent les deux réservations sont celles du sous-groupe $C$ dans le groupe $V$. D’après la définition de la probabilité conditionnelle,

$$P(V\cap C)=P(V)P_V(C)$$

$$P(V\cap C)=0{,}30\times0{,}80$$

$$\boxed{P(V\cap C)=0{,}24}$$

### Q3

> [!INDICATION]
> Déterminer quel sous-ensemble de familles sert de référence. Utiliser l’intersection calculée en Q2.

#### Solution

La phrase « Une famille a réservé une cabine » fixe l’événement de référence $C$. On rapporte la probabilité de la double réservation à celle d’une réservation de cabine.

$$P_C(V)=\frac{P(V\cap C)}{P(C)}$$

$$P_C(V)=\frac{0{,}24}{0{,}75}$$

$$\boxed{P_C(V)=0{,}32}$$

> [!METHODE]
> Pour traduire « parmi les familles qui ont réservé une cabine », placer $C$ en indice. Si l’arbre donne le conditionnement dans l’autre sens, le produit sur un chemin fournit l’intersection nécessaire au calcul.

### Q4

> [!INDICATION]
> Une famille ayant réservé une cabine peut avoir réservé un emplacement ou être dans le groupe contraire. Écrire la décomposition de $C$ en deux événements disjoints.

> [!INDICATION]
> Une fois l’intersection cherchée isolée, rapporter sa probabilité à celle du groupe des familles sans emplacement réservé.

#### Solution

On applique la formule des probabilités totales à l’événement $C$, selon que $V$ se réalise ou que $\overline V$ se réalise.

$$P(C)=P(V\cap C)+P(\overline V\cap C)$$

La probabilité du deuxième chemin vaut alors

$$P(\overline V\cap C)=0{,}75-0{,}24$$

$$P(\overline V\cap C)=0{,}51$$

Le calcul se termine par un conditionnement par $\overline V$, de probabilité $0{,}70$.

$$P_{\overline V}(C)=\frac{0{,}51}{0{,}70}$$

$$\boxed{P_{\overline V}(C)\approx0{,}73}$$

**Parmi les familles sans réservation d’emplacement pour un véhicule, environ 73 % réservent une cabine.**

## Exercice 1 — Partie B

La remise multiplie chaque montant par le même coefficient. L’espérance donne la moyenne des montants et la variance donne la moyenne des carrés des écarts à cette espérance.

### Q1

> [!INDICATION]
> Construire deux sommes pondérées à partir du tableau, l’une avec les montants et l’autre avec leurs carrés.

#### Solution

Pour des valeurs $x_i$ de probabilités $p_i$, l’espérance est la somme des produits $x_i p_i$. Ici,

$$E(X)=0\times0{,}19+70\times0{,}06+100\times0{,}51+170\times0{,}24$$

$$\boxed{E(X)=96}$$

Pour calculer $E(X^2)$, les probabilités restent les mêmes et on pondère les carrés des montants.

$$E(X^2)=0^2\times0{,}19+70^2\times0{,}06+100^2\times0{,}51+170^2\times0{,}24$$

$$E(X^2)=12\,330$$

Posons $m=E(X)$. Par définition, $V(X)=E((X-m)^2)$. En développant le carré puis en utilisant la linéarité de l’espérance, on obtient

$$V(X)=E(X^2)-2mE(X)+m^2$$

Comme $m=E(X)$, il reste

$$V(X)=E(X^2)-E(X)^2$$

Ainsi,

$$V(X)=12\,330-96^2$$

$$\boxed{V(X)=3\,114}$$

### Q2.a

> [!INDICATION]
> Exprimer d’abord le montant total avant remise, puis calculer la proportion qui reste à payer.

#### Solution

Les suppléments coûtent $X$ et les extras coûtent $Y$. La remise retire 40 % de leur somme. La proportion à payer est donc $1-0{,}40$, soit $0{,}60$.

$$\boxed{Z=0{,}6(X+Y)}$$

### Q2.b

> [!INDICATION]
> Appliquer les règles sur l’espérance et la variance d’un multiple d’une variable aléatoire.

> [!INDICATION]
> Repérer l’hypothèse qui permet d’additionner les deux variances.

#### Solution

La linéarité de l’espérance s’applique à la somme et à la multiplication par $0{,}6$.

$$E(Z)=0{,}6\bigl(E(X)+E(Y)\bigr)$$

$$E(Z)=0{,}6(96+104)$$

$$\boxed{E(Z)=120}$$

Pour la variance, la multiplication par un réel $a$ multiplie les écarts à l’espérance par $a$ et leurs carrés par $a^2$. Les variables $X$ et $Y$ sont indépendantes, ce qui donne $V(X+Y)=V(X)+V(Y)$. Ainsi,

$$V(Z)=0{,}6^2\bigl(V(X)+V(Y)\bigr)$$

$$V(Z)=0{,}36(3\,114+1\,686)$$

$$\boxed{V(Z)=1\,728}$$

### Q3.a

> [!INDICATION]
> Traiter d’abord la somme des montants des $n$ familles, puis tenir compte de la division par $n$.

#### Solution

Les $Z_k$ ont toutes la même espérance 120, car elles suivent la même loi que $Z$. En utilisant la linéarité,

$$E(M_n)=\frac{E(Z_1)+\dots+E(Z_n)}{n}$$

$$E(M_n)=\frac{n\times120}{n}$$

$$\boxed{E(M_n)=120}$$

Les $Z_k$ sont indépendantes et chacune a pour variance $1\,728$. Pour la moyenne, le facteur $1/n$ intervient au carré dans la variance.

$$V(M_n)=\frac{V(Z_1)+\dots+V(Z_n)}{n^2}$$

$$V(M_n)=\frac{n\times1\,728}{n^2}$$

$$\boxed{V(M_n)=\frac{1\,728}{n}}$$

> [!METHODE]
> Pour une moyenne de $n$ variables indépendantes de même loi, l’espérance est celle d’un tirage et la variance est divisée par $n$. Dans la preuve, le nombre de termes de la somme compense un des deux facteurs $n$ du dénominateur.

### Q3.b

> [!INDICATION]
> Écrire l’intervalle demandé comme un écart maximal à l’espérance. Repérer le seuil à utiliser dans l’inégalité de Bienaymé-Tchebychev.

> [!INDICATION]
> Passer à l’événement complémentaire. Déterminer à partir de quel entier le minorant obtenu atteint le niveau de garantie demandé.

#### Solution

Notons $A_n$ l’événement $114<M_n<126$. Les deux bornes sont à une distance de 6 de l’espérance 120. L’événement $\overline{A_n}$ s’écrit donc $|M_n-120|\ge6$, les bornes étant incluses dans ce complément. L’inégalité de Bienaymé-Tchebychev majore la probabilité d’un écart d’au moins 6 par la variance divisée par le carré de 6.

$$P(\overline{A_n})\le\frac{V(M_n)}{6^2}$$

$$P(\overline{A_n})\le\frac{48}{n}$$

Par complémentarité,

$$P(A_n)\ge 1-\frac{48}{n}$$

On veut que ce minorant soit supérieur ou égal à $0{,}85$. Cette condition se ramène à

$$\frac{48}{n}\le 0{,}15$$

Puisque $n$ est strictement positif, on obtient

$$n\ge\frac{48}{0{,}15}$$

$$\boxed{n\ge320}$$

À 320 familles, le minorant vaut exactement $0{,}85$. Pour les entiers plus petits, il est inférieur au niveau de garantie. **Dès 320 familles, l’inégalité garantit une probabilité d’au moins 85 % que le montant moyen payé après remise pour les suppléments et les extras soit strictement compris entre 114 € et 126 €.**

> [!PIEGE]
> Le calcul détermine le plus petit effectif que cette inégalité permet de certifier. Pour un effectif inférieur, le minorant devient insuffisant et la probabilité réelle reste indéterminée à partir de ce calcul.

## Exercice 2

Les coordonnées permettent de vérifier l’appartenance d’un point à un plan, de tester une intersection de droites et de calculer un angle. Chaque affirmation doit être justifiée, y compris lorsque le calcul tient en une ligne.

### Q1.a

> [!INDICATION]
> Vérifier séparément l’orthogonalité de la droite et l’appartenance du milieu au plan. Les coefficients de l’équation du plan fournissent un vecteur normal.

#### Solution

Pour un plan d’équation $ax+by+cz+d=0$, un vecteur normal a pour coordonnées $(a\,;b\,;c)$. Ici, on peut prendre $\vec n=(-1\,;1\,;-5)$. En soustrayant les coordonnées de $A$ à celles de $B$,

$$\overrightarrow{AB}=\begin{pmatrix}-1\\1\\-5\end{pmatrix}$$

Ce vecteur directeur de $(AB)$ est égal à $\vec n$. La droite est donc orthogonale au plan. Pour l’autre condition, on prend la moyenne des deux abscisses, des deux ordonnées et des deux cotes. On obtient le milieu $I(2{,}5\,;0{,}5\,;-0{,}5)$. Le premier membre de l’équation du plan évalué en $I$ vaut

$$-2{,}5+0{,}5-5(-0{,}5)-0{,}5=0$$

Ainsi $I$ appartient au plan. **L’affirmation 1 est vraie.**

### Q1.b

> [!INDICATION]
> Écrire les coordonnées d’un point quelconque de $(AB)$ à l’aide de $A$ et de $\overrightarrow{AB}$.

> [!INDICATION]
> Dans chacune des deux représentations paramétriques, chercher une somme de coordonnées qui élimine le paramètre.

#### Solution

Un point de $(AB)$ s’obtient à partir de $A$ en ajoutant un multiple de $\overrightarrow{AB}$. Ses coordonnées sont $(3-s\,;s\,;2-5s)$ pour un réel $s$. En additionnant l’abscisse et l’ordonnée, on élimine $s$ et on obtient, sur $(AB)$,

$$x+y=3$$

Dans la représentation paramétrique de $(d)$, la somme de l’abscisse et de l’ordonnée est $t+(-1{,}5-t)$. Sur $(d)$, on a donc

$$x+y=-1{,}5$$

Un point d’intersection devrait satisfaire les deux égalités, qui sont incompatibles. **L’affirmation 2 est fausse.**

### Q1.c

> [!INDICATION]
> Choisir deux vecteurs dont l’origine est le sommet de l’angle. Relier leur produit scalaire au cosinus.

#### Solution

La lettre centrale de $\widehat{ACB}$ désigne le sommet $C$. On utilise les vecteurs $\overrightarrow{CA}$ et $\overrightarrow{CB}$.

$$\overrightarrow{CA}=\begin{pmatrix}1{,}5\\3\\3\end{pmatrix}$$

$$\overrightarrow{CB}=\begin{pmatrix}0{,}5\\4\\-2\end{pmatrix}$$

Dans le repère orthonormé,

$$\overrightarrow{CA}\cdot\overrightarrow{CB}=1{,}5\times0{,}5+3\times4+3\times(-2)$$

$$\overrightarrow{CA}\cdot\overrightarrow{CB}=6{,}75$$

On calcule également les carrés des normes.

$$CA^2=1{,}5^2+3^2+3^2$$

$$CB^2=0{,}5^2+4^2+(-2)^2$$

Ces deux sommes valent $20{,}25$. Ainsi $CA$ et $CB$ valent chacun $4{,}5$. On divise le produit scalaire par le produit des normes.

$$\cos(\widehat{ACB})=\frac{6{,}75}{20{,}25}$$

$$\cos(\widehat{ACB})=\frac13$$

En mode degrés, la fonction réciproque du cosinus donne environ $70{,}5288^\circ$. **L’affirmation 3 est vraie puisque la mesure arrondie est $70{,}5^\circ$.**

### Q2

> [!INDICATION]
> Pour chaque porte, déterminer si permuter les mêmes symboles donne un autre code. L’équiprobabilité permet ensuite de comparer les chances de réussite.

#### Solution

Pour la porte A, les trois positions offrent successivement 8, 7 et 6 choix parce que les symboles doivent être distincts. Le nombre $N_A$ de codes possibles vaut

$$N_A=8\times7\times6$$

Il y en a donc 336. Pour la porte B, une combinaison de quatre symboles parmi huit définit un code. Le nombre de codes possibles vaut

$$N_B=\binom{8}{4}$$

On calcule le coefficient binomial en divisant le nombre de sélections ordonnées de quatre symboles par le nombre de permutations des quatre symboles sélectionnés.

$$\binom{8}{4}=\frac{8\times7\times6\times5}{4\times3\times2\times1}$$

Il y a donc 70 codes possibles pour B. Chaque joueur réussit en choisissant le seul code qui ouvre sa porte. L’équiprobabilité donne une chance sur 70 à Titouan et une chance sur 336 à Clotilde.

$$\frac{1}{70}>\frac{1}{336}$$

**L’affirmation 4 est vraie.**

## Exercice 3 — Partie A — Phase de chauffage

Le temps est exprimé en dizaines de minutes dans le modèle continu. On résout l’équation dans cette unité et on convertit la durée obtenue avant de l’arrondir.

### Q1

> [!INDICATION]
> Reconnaître une équation différentielle de la forme $y'=ay+b$. Chercher une fonction constante qui la vérifie.

> [!INDICATION]
> Soustraire cette solution constante pour retrouver une équation sans terme constant.

#### Solution

Notons $c$ la valeur d’une solution constante. Sa dérivée étant nulle, la valeur $c$ doit vérifier

$$0=-0{,}035c+0{,}91$$

Ainsi $c=26$. Posons $w=y-26$. Comme $w'=y'$, l’équation de départ équivaut à

$$w'=-0{,}035w$$

Les solutions de $w'=aw$ sont les fonctions $t\mapsto ke^{at}$, avec $k$ réel. En ajoutant la solution constante, on obtient toutes les solutions de $(E)$ sur $[0\,;+\infty[$, pour $k$ parcourant $\mathbb R$.

$$\boxed{y(t)=26+ke^{-0{,}035t}}$$

### Q2

> [!INDICATION]
> Évaluer l’expression trouvée en Q1 au début de l’étude et utiliser la température initiale.

#### Solution

À $t=0$, le facteur exponentiel est égal à 1. Il vient

$$T(0)=26+k$$

La valeur initiale 18 impose $26+k=18$, d’où $k=-8$. Pour tout $t$ de $[0\,;+\infty[$,

$$\boxed{T(t)=26-8e^{-0{,}035t}}$$

### Q3

> [!INDICATION]
> Isoler l’exponentielle dans l’équation $T(t)=20$, puis appliquer le logarithme népérien.

> [!INDICATION]
> Avant l’arrondi, convertir la valeur de $t$ en minutes.

#### Solution

L’équation $T(t)=20$ donne

$$8e^{-0{,}035t}=6$$

On divise par 8 et on prend le logarithme népérien des deux membres, qui sont positifs.

$$-0{,}035t=\ln\!\left(\frac34\right)$$

Chaque étape est réversible, donc la solution est unique. On utilise $\ln(3/4)=-\ln(4/3)$ pour écrire cette durée sous la forme

$$t=\frac{\ln(4/3)}{0{,}035}$$

On obtient $t\approx8{,}21949$ dizaines de minutes. La durée en minutes est $10t$, soit environ $82{,}19$ minutes. **La température atteint 20 °C après environ 1 h 22 min, à la minute près.**

### Q4

> [!INDICATION]
> Étudier le signe de l’exponentielle. Quelle borne en découle pour la température à tout instant ?

#### Solution

Pour tout $t\ge0$, le terme $8e^{-0{,}035t}$ est strictement positif. Comme il est retranché à 26,

$$T(t)<26$$

En outre, ce terme tend vers 0 quand $t$ tend vers $+\infty$. Si le chauffage fonctionnait en permanence, la température tendrait donc vers 26 °C en restant au-dessous de cette valeur. **Le seuil de 28 °C reste hors d’atteinte dans ce modèle.**

## Exercice 3 — Partie B — Phase de refroidissement

Le rang 0 correspond ici au moment où le chauffage s’éteint. Le temps avance par pas de dix minutes. La suite modélise le refroidissement jusqu’au seuil de redémarrage et peut être étudiée mathématiquement au-delà de ce seuil.

### Q1

> [!INDICATION]
> Utiliser la relation de récurrence au rang 0 et évaluer l’exponentielle correspondante.

#### Solution

Dans la formule de $u_{n+1}$, on remplace $n$ par 0 et $u_n$ par 20. L’exponentielle vaut $e^0$, soit 1.

$$u_1=0{,}965\times20+0{,}35+0{,}07$$

$$\boxed{u_1=19{,}72}$$

### Q2

> [!INDICATION]
> Initialiser au rang 0. Pour l’hérédité, supposer la propriété vraie au rang $n$.

> [!INDICATION]
> Réécrire $u_{n+1}-10$ en faisant apparaître $u_n-10$. Examiner le signe de chaque terme.

#### Solution

**Initialisation.** On a $u_0=20$, donc $u_0>10$.

**Hérédité.** Soit un entier naturel $n$ tel que $u_n>10$. Comme $0{,}965\times10+0{,}35=10$, on obtient

$$u_{n+1}-10=0{,}965(u_n-10)+0{,}07e^{-0{,}1n}$$

Le premier terme de droite est strictement positif par hypothèse. Le second l’est aussi puisque l’exponentielle est strictement positive. On a ainsi $u_{n+1}>10$.

**Conclusion.** Par récurrence, pour tout entier naturel $n$,

$$\boxed{u_n>10}$$

### Q3

> [!INDICATION]
> Associer la monotonie admise à la borne démontrée en Q2. Quel théorème s’applique ?

#### Solution

La suite est décroissante par l’énoncé. La Q2 donne le minorant 10. Le théorème de convergence des suites monotones garantit qu’une suite décroissante et minorée converge vers une limite réelle. **La suite $(u_n)$ est donc convergente.**

### Q4.a

> [!INDICATION]
> Passer à la limite dans la relation de récurrence. Examiner séparément la suite décalée et le terme dépendant de $n$.

#### Solution

L’existence de $\ell$ est établie en Q3. Le décalage d’un rang conserve la limite, donc $u_{n+1}$ tend aussi vers $\ell$. Puisque $-0{,}1n$ tend vers $-\infty$, on a

$$\lim_{n\to+\infty}e^{-0{,}1n}=0$$

Par les règles de calcul sur les limites, on obtient

$$\boxed{\ell=0{,}965\ell+0{,}35}$$

### Q4.b

> [!INDICATION]
> Isoler l’inconnue dans l’équation précédente et interpréter la valeur en supposant que le refroidissement se poursuit.

#### Solution

On rassemble les termes contenant $\ell$ dans le membre de gauche.

$$0{,}035\ell=0{,}35$$

On divise par $0{,}035$.

$$\boxed{\ell=10}$$

**Si le refroidissement se prolongeait indéfiniment, la température de la pièce se rapprocherait de 10 °C.** Le thermostat intervient dès que le seuil de 18 °C est atteint ou franchi.

### Q5.a

> [!INDICATION]
> Donner à la boucle la condition qui décrit une pièce encore au-dessus du seuil de redémarrage.

> [!INDICATION]
> Au début de chaque passage, `u` contient le terme d’indice `n`. Utiliser ce rang dans l’exponentielle avant de l’incrémenter.

#### Solution

Au départ, `n` vaut 0 et `u` vaut $u_0$. Tant que `u > 18`, on avance d’un pas de temps. On calcule d’abord le terme suivant avec l’ancienne valeur de `n`, puis on augmente `n` de 1 pour que `u` contienne à nouveau le terme d’indice `n` au test suivant. La fonction `exp` est fournie par le module `math`.

```python
from math import exp

def marche():
    n = 0
    u = 20
    while u > 18:
        u = 0.965 * u + 0.35 + 0.07 * exp(-0.1 * n)
        n = n + 1
    return n
```

La convergence vers 10 garantit que le test finit par échouer. Le premier échec du test correspond **au plus petit rang $n$ tel que $u_n\le18$**.

> [!PIEGE]
> Le cas d’une température égale à 18 °C déclenche déjà le chauffage. La condition qui prolonge le calcul doit être stricte.

### Q5.b

> [!INDICATION]
> Relever les deux valeurs successives de la suite de part et d’autre du seuil. Vérifier le rang renvoyé par le programme.

#### Solution

On itère à partir de $u_0$ en conservant la précision des valeurs intermédiaires. Près du seuil, on obtient

$$u_7\approx18{,}122$$

$$u_8\approx17{,}872$$

Comme la suite est décroissante, les termes jusqu’au rang 7 sont tous strictement supérieurs à 18. Au rang 8, le seuil est franchi et `marche()` renvoie 8. **Le chauffage redémarre après 8 dizaines de minutes de refroidissement, soit 80 minutes.**

## Exercice 4 — Partie A

L’ordonnée d’un point de la courbe renseigne sur $f$. La pente d’une tangente renseigne sur $f'$ et l’évolution locale des pentes renseigne sur $f''$.

### Q1

> [!INDICATION]
> Comparer l’ordonnée de $A$ et l’expression de $f$ évaluée à son abscisse.

#### Solution

Le point $A(0\,;1)$ appartient à la courbe, donc $f(0)=1$. À cette abscisse, $x+1$ vaut 1 et le logarithme s’annule. Il reste $f(0)=a$. On identifie ainsi

$$\boxed{a=1}$$

### Q2.a

> [!INDICATION]
> Choisir deux points de la droite $T_A$ aux intersections du quadrillage. Former un quotient d’accroissements.

#### Solution

La tangente $T_A$ touche la courbe au point d’abscisse 0. Le nombre dérivé $f'(0)$ est donc son coefficient directeur. Sur le graphique, on lit $A(0\,;1)$ et un second point de la tangente de coordonnées $(1\,;5)$. Quand on se déplace de 1 unité vers la droite sur la tangente, l’ordonnée augmente de 4 unités.

$$f'(0)=\frac{5-1}{1-0}$$

$$\boxed{f'(0)=4}$$

### Q2.b

> [!INDICATION]
> Observer l’évolution des pentes des tangentes autour de l’abscisse 1. Que traduit cette évolution pour la dérivée de $f'$ ?

#### Solution

Au voisinage de $x=1$, la courbe est concave. Elle monte en s’aplatissant, ce qui se traduit par des pentes de tangentes qui diminuent quand l’abscisse augmente. La fonction $f'$ est donc décroissante sur ce voisinage, d’où $f''(1)\le 0$.

Même une fonction strictement décroissante peut avoir une dérivée nulle en un point. Pour écarter cette possibilité ici, on peut vérifier le signe après la Q3. En dérivant l’expression de $f'$ obtenue en Q3.a avec la valeur de $b$ trouvée en Q3.b, on obtient

$$f''(x)=\frac{4(2\ln(x+1)-3)}{(x+1)^3}$$

En remplaçant $x$ par 1, on trouve $f''(1)=\ln 2-\frac32$. Comme $2<e$, on a $\ln 2<1$, donc

$$\boxed{f''(1)<0}$$

> [!METHODE]
> Pour une lecture de $f''$, suivre les pentes successives. Des tangentes de pente positive peuvent s’aplatir, comme au voisinage de 1 sur cette courbe.

### Q3.a

> [!INDICATION]
> Identifier le numérateur et le dénominateur du quotient, puis calculer leurs dérivées sur le domaine indiqué.

#### Solution

Pour $x>-1$, le dénominateur $x+1$ est strictement positif. On dérive le numérateur $b\ln(x+1)$ en utilisant la dérivation de la composée avec $x+1$. Sa dérivée vaut $b/(x+1)$. La constante $a$ a pour dérivée 0 et le dénominateur a pour dérivée 1. La règle du quotient donne

$$f'(x)=\frac{\dfrac{b}{x+1}(x+1)-b\ln(x+1)}{(x+1)^2}$$

Après simplification du premier terme du numérateur, on factorise $b$.

$$\boxed{f'(x)=\frac{b(1-\ln(x+1))}{(x+1)^2}}$$

### Q3.b

> [!INDICATION]
> Évaluer la formule de la dérivée en 0 et revenir au coefficient directeur donné par le quadrillage.

#### Solution

Comme $\ln 1=0$, la formule précédente donne $f'(0)=b$. La pente de $T_A$ lue en Q2.a donne $f'(0)=4$. On en déduit

$$\boxed{b=4}$$

## Exercice 4 — Partie B

Les paramètres sont désormais fixés. L’étude de la dérivée fournit les intervalles de monotonie. Les limites et la continuité permettent ensuite de localiser une intersection avec la droite horizontale de hauteur $1{,}5$.

### Q1

> [!INDICATION]
> Poser $u=x+1$ et reconnaître une limite de croissance comparée.

#### Solution

Quand $x$ tend vers $+\infty$, le réel $u=x+1$ tend aussi vers $+\infty$. Par croissance comparée du logarithme et de la fonction identité,

$$\lim_{u\to+\infty}\frac{\ln u}{u}=0$$

Dans l’expression de $f$, le terme $\frac{4\ln(x+1)}{x+1}$ tend donc vers 0.

$$\lim_{x\to+\infty}f(x)=1$$

Une limite finie en $+\infty$ donne une asymptote horizontale d’ordonnée égale à cette limite. **La droite d’équation $y=1$ est asymptote à la courbe en $+\infty$.**

### Q2

> [!INDICATION]
> Isoler le logarithme, appliquer l’exponentielle et garder la condition du domaine.

#### Solution

Pour $x>-1$, l’argument du logarithme $x+1$ est strictement positif. On commence par écrire l’inéquation sous la forme

$$\ln(x+1)<1$$

La fonction exponentielle est strictement croissante. L’inéquation équivaut ainsi à

$$x+1<e$$

En intersectant la condition $x<e-1$ avec le domaine, **on obtient l’intervalle solution $]-1\,;e-1[$**.

### Q3

> [!INDICATION]
> Repérer le facteur strictement positif dans $f'$. Réutiliser l’inéquation précédente et chercher le point où la dérivée s’annule.

> [!INDICATION]
> Dans le tableau, faire figurer les deux limites et calculer la valeur de $f$ au point où elle change de sens de variation.

#### Solution

Le facteur $4/(x+1)^2$ est strictement positif pour $x>-1$. Le signe de $f'(x)$ est donc celui de $1-\ln(x+1)$. Ce terme est positif sur $]-1\,;e-1[$ d’après Q2. Il est nul en $e-1$ puisque $\ln e=1$. La stricte croissance du logarithme le rend négatif sur $]e-1\,;+\infty[$.

La limite en $-1$ par la droite est admise et celle en $+\infty$ a été calculée en Q1. On obtient le tableau suivant.

$$
\begin{array}{c|ccccc}
x & -1 & & e-1 & & +\infty \\ \hline
f'(x) & & + & 0 & - & \\ \hline
f(x) & -\infty & \nearrow & 1+\dfrac{4}{e} & \searrow & 1
\end{array}
$$

La dérivée passe du signe positif au signe négatif. Le maximum est ainsi atteint en $e-1$. À cette abscisse, le dénominateur vaut $e$ et le logarithme vaut 1.

$$\boxed{f(e-1)=1+\frac4e}$$

### Q4

> [!INDICATION]
> Déterminer le sens de variation sur tout l’intervalle demandé. Comparer la valeur en 2 et la limite à la valeur cible.

> [!INDICATION]
> Choisir un intervalle fermé où le théorème des valeurs intermédiaires s’applique, puis resserrer l’encadrement à la calculatrice.

#### Solution

L’inégalité $e<3$ place $2$ à droite de $e-1$. La fonction $f$ est donc continue et strictement décroissante sur $[2\,;+\infty[$. À la borne de gauche,

$$f(2)=1+\frac43\ln 3$$

Comme $\ln 3>1$, on a $f(2)>1{,}5$. À droite, la limite est 1, donc il existe un réel $R>2$ tel que $f(R)<1{,}5$. Sur l’intervalle fermé $[2\,;R]$, la continuité et les deux valeurs de part et d’autre de $1{,}5$ permettent d’appliquer le théorème des valeurs intermédiaires. Il existe une solution, et la stricte décroissance sur $[2\,;+\infty[$ assure son unicité.

Notons $\alpha$ cette solution. À la calculatrice, on trouve

$$f(25{,}09)>1{,}5$$

$$f(25{,}10)<1{,}5$$

Par décroissance, $\alpha$ est strictement comprise entre $25{,}09$ et $25{,}10$. Tout cet intervalle est au-dessus du milieu $25{,}05$ entre les dixièmes $25{,}0$ et $25{,}1$. **L’arrondi au dixième de $\alpha$ est $25{,}1$.**

### Q5.a

> [!INDICATION]
> Repérer une fonction $g$ et sa dérivée dans le produit sous l’intégrale. Quelle est la dérivée de $\frac12g^2$ ?

#### Solution

Posons $g(x)=\ln(x+1)$. Pour $x>-1$,

$$g'(x)=\frac{1}{x+1}$$

L’intégrande est le produit $g(x)g'(x)$. Une primitive est donc

$$F(x)=\frac12\bigl(\ln(x+1)\bigr)^2$$

L’intégrale vaut $F(2)-F(0)$, avec $F(0)=0$ puisque $\ln 1=0$.

$$\boxed{\int_0^2\frac{\ln(x+1)}{x+1}\,dx=\frac12(\ln3)^2}$$

### Q5.b

> [!INDICATION]
> Vérifier la position de la courbe par rapport à l’axe des abscisses entre les deux droites verticales. Décomposer ensuite l’intégrale.

#### Solution

Les droites verticales qui bornent le domaine sont $x=0$ et $x=2$. Pour $x\in[0\,;2]$, on a $\ln(x+1)\ge0$ et $x+1>0$. Il en résulte que $f(x)\ge1$ sur cet intervalle. La courbe est au-dessus de l’axe des abscisses, donc l’aire cherchée est

$$\mathcal A=\int_0^2f(x)\,dx$$

Par linéarité et en intégrant la constante 1,

$$\mathcal A=2+4\int_0^2\frac{\ln(x+1)}{x+1}\,dx$$

La Q5.a donne la valeur du deuxième terme. **L’aire est de $2+2(\ln3)^2$ unités d’aire.**

## Bilan

- **Probabilités.** Dans un arbre, distinguer branche, chemin et somme de chemins. Pour appliquer Bienaymé-Tchebychev à une moyenne, calculer d’abord sa variance puis traduire les bornes en un écart à l’espérance.
- **Géométrie et dénombrement.** Un vecteur normal et l’équation d’un plan servent à vérifier deux conditions différentes. Pour un angle, partir du sommet commun. Pour un dénombrement, décider si une permutation change le résultat du choix.
- **Équation différentielle et suite.** Une solution constante simplifie une équation différentielle affine. Pour une suite récurrente, établir la convergence avant de passer à la limite. Dans un programme de franchissement de seuil, relier le rang à la valeur stockée et traduire avec soin le cas d’égalité.
- **Analyse.** Associer le signe de la dérivée au tableau de variation, puis la continuité et la stricte monotonie à l’existence et à l’unicité d’une solution. Avant d’identifier une intégrale à une aire, situer la courbe par rapport à l’axe.
