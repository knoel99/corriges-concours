# Bac général Terminale — Mathématiques (spécialité) — Amérique du Nord, jour 2 — 2026 · Corrigé guidé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | GPT-6.2 Sol | max · standard | non renseignée | — |
| Révision | GPT-6.3 Astra | max · standard | 12/12/2026 | [voir le diff](https://github.com/knoel99/corriges-concours/commit/9b37145bfc6a75a13a226b98722e0711a4e58372#diff-f88d0615c42131dfd6f12cd69d940bec9a35422a1646281459bd03f18473f49c) |

## Présentation du sujet

Cette épreuve de quatre heures comporte quatre exercices indépendants, notés respectivement sur 4, 6, 5 et 5 points. Les calculatrices en mode examen actif et les calculatrices sans mémoire de type collège sont autorisées. Le sujet invite à laisser sur la copie les étapes de recherche, y compris lorsqu’une démarche reste incomplète.

- **Exercice 1.** L’arbre permet de passer des proportions relatives à un fournisseur à des probabilités sur l’ensemble du stock. La partie B passe du nombre de tomates non commercialisables à leur fréquence et à sa concentration autour de l’espérance.
- **Exercice 2.** Les points fixes et les variations d’une fonction servent à étudier une suite récurrente. Une suite auxiliaire permet ensuite de retrouver la limite par une formule explicite. La dernière partie étudie les sommes de carrés, avec un script à compléter.
- **Exercice 3.** On détermine des appartenances et des projections avec des coordonnées et des produits scalaires. Le calcul du volume avec deux bases différentes permet d’accéder à une distance dans l’espace.
- **Exercice 4.** L’étude du logarithme combine croissance comparée, dérivée, théorème des valeurs intermédiaires et deux intégrations par parties. Les signes des facteurs et l’ordre des bornes demandent une attention particulière.

Les premiers calculs de probabilités et les tests d’appartenance à une droite ou à un plan sont des points d’entrée rapides. La récurrence, l’étude de la suite auxiliaire et les intégrations par parties demandent davantage de rédaction. Une répartition possible est de consacrer environ 45, 65, 55 et 60 minutes aux quatre exercices, puis de garder 15 minutes pour la relecture. En cas de blocage, lire une indication à la fois et reprendre le calcul avant d’ouvrir la solution.

## Exercice 1 — Partie A

**Rappel de cours.** Dans un arbre, la probabilité du chemin qui mène à l’intersection $E\cap G$ vaut $P(E)P_E(G)$ lorsque $P(E)>0$. On additionne les probabilités des chemins disjoints qui mènent à un même événement. Pour une probabilité conditionnelle, on divise la probabilité de l’intersection par celle de l’événement sur lequel on conditionne.

### Q1

> [!INDICATION]
> Placer sur les branches les deux proportions qui concernent la provenance de la tomate et sa commercialisation chez le fournisseur A.

> [!INDICATION]
> La somme des probabilités des branches issues d’un même nœud vaut un. Utiliser cette règle à la racine, puis après la branche qui mène à A.

#### Solution

La branche vers $A$ porte $0{,}60$. Depuis $A$, la branche vers $C$ porte $0{,}95$. À chacun de ces deux nœuds, on complète l’autre branche en prenant la probabilité complémentaire.

```text
Départ
├── A (0,60)
│   ├── C (0,95)
│   └── non C (0,05)
└── B (0,40)
    ├── C
    └── non C
```

### Q2.a

> [!INDICATION]
> Repérer le chemin qui réalise simultanément $A$ et $C$. Appliquer la règle de multiplication des probabilités d’un chemin.

#### Solution

On multiplie les probabilités le long du chemin qui passe par $A$ puis $C$.

$$
\begin{aligned}
P(A\cap C) &= 0{,}60\times 0{,}95 \\
&= \boxed{0{,}57}
\end{aligned}
$$

### Q2.b

> [!INDICATION]
> Identifier les deux chemins de l’arbre qui se terminent par $C$.

> [!INDICATION]
> Additionner leurs probabilités pour retrouver la proportion globale de tomates commercialisables. Dans l’égalité obtenue, isoler la probabilité conditionnelle cherchée.

#### Solution

Les événements $A$ et $B$ forment une partition. La formule des probabilités totales donne

$$
0{,}91 = 0{,}57 + 0{,}40\,P_B(C).
$$

On en déduit

$$
\begin{aligned}
P_B(C) &= \frac{0{,}91-0{,}57}{0{,}40} \\
&= \boxed{0{,}85}.
\end{aligned}
$$

> [!METHODE]
> Une proportion globale est une moyenne des proportions dans les sous-populations, pondérée par les parts de ces sous-populations dans le stock. Ici les poids sont les probabilités de provenance.

### Q2.c

> [!INDICATION]
> La tomate est déjà supposée non commercialisable. Quel événement doit donc servir de condition dans les deux probabilités à comparer ?

> [!INDICATION]
> Calculer les probabilités des chemins qui se terminent par $\overline C$. Les deux probabilités conditionnelles recherchées se déduisent de ces chemins avec le même dénominateur.

#### Solution

Comme $P_B(\overline C)=0{,}15$, les deux chemins menant à $\overline C$ donnent

$$
\begin{aligned}
P(A\cap\overline C) &= 0{,}60\times 0{,}05 \\
&= 0{,}03, \\
P(B\cap\overline C) &= 0{,}40\times 0{,}15 \\
&= 0{,}06.
\end{aligned}
$$

Ces deux événements disjoints réunissent toutes les tomates non commercialisables. On retrouve bien la proportion totale $0{,}09$ en additionnant $0{,}03$ et $0{,}06$. Pour rapporter chacun des deux événements à ce sous-ensemble, on divise sa probabilité par $P(\overline C)=0{,}09$.

$$
\begin{aligned}
P_{\overline C}(A) &= \frac{0{,}03}{0{,}09} \\
&= \frac13, \\
P_{\overline C}(B) &= \frac{0{,}06}{0{,}09} \\
&= \frac23.
\end{aligned}
$$

**Oui, le responsable a raison.** Parmi les tomates non commercialisables, la probabilité d’une provenance de $A$ vaut la moitié de celle d’une provenance de $B$.

> [!PIEGE]
> Dans $P_{\overline C}(A)$, le sous-indice restreint la population aux tomates non commercialisables. On cherche quelle part des tomates de cette population provient de $A$.

## Exercice 1 — Partie B

**Rappel de cours.** Une loi binomiale modélise le nombre de succès lors de répétitions indépendantes d’une même épreuve de Bernoulli. Pour $n$ essais et une probabilité de succès $p$, l’espérance vaut $np$. La variance vaut $np(1-p)$. Passer d’un effectif à une fréquence revient à multiplier la variable par $1/n$. Multiplier une variable aléatoire par une constante multiplie sa variance par le carré de cette constante.

### Q1.a

> [!INDICATION]
> Le « succès » correspond à l’événement compté par la variable aléatoire. Relever sa probabilité et le nombre d’épreuves indépendantes.

#### Solution

Chaque tirage est une épreuve de Bernoulli dont le succès est d’obtenir une tomate non commercialisable. On répète cette épreuve 15 fois indépendamment, avec la même probabilité de succès $0{,}09$. Ainsi,

$$
\boxed{X\sim\mathcal B(15\,;0{,}09)}.
$$

### Q1.b

> [!INDICATION]
> Choisir les deux positions des tomates non commercialisables parmi les quinze, puis attribuer à chaque position la probabilité adaptée.

#### Solution

Il existe $\binom{15}{2}$ choix des deux positions occupées par les tomates non commercialisables. Pour un choix donné, l’indépendance des tirages permet de multiplier les deux facteurs $0{,}09$ et les treize facteurs $0{,}91$. Les configurations sont disjointes, d’où

$$
\begin{aligned}
P(X=2) &= \binom{15}{2}(0{,}09)^2(0{,}91)^{13} \\
&\approx \boxed{0{,}250}.
\end{aligned}
$$

### Q1.c

> [!INDICATION]
> Lister les valeurs entières de $X$ compatibles avec « au plus deux », puis additionner les probabilités associées.

#### Solution

On additionne les probabilités des trois valeurs possibles $0$, $1$ et $2$.

$$
\begin{aligned}
P(X\le 2) &= \sum_{k=0}^{2}\binom{15}{k}(0{,}09)^k(0{,}91)^{15-k} \\
&\approx \boxed{0{,}853}.
\end{aligned}
$$

> [!PIEGE]
> Effectuer l’arrondi après l’addition. Les arrondis intermédiaires des trois probabilités peuvent modifier le millième du total.

### Q2.a

> [!INDICATION]
> Relier l’espérance et la variance de $F_n$ à celles de $X_n$. Quel facteur intervient dans chacun des deux calculs ?

#### Solution

La loi binomiale de $X_n$ donne $E(X_n)=0{,}09n$ et $V(X_n)=n\times 0{,}09\times 0{,}91$. Comme $F_n=X_n/n$, on obtient

$$
\begin{aligned}
E(F_n) &= \frac{0{,}09n}{n} \\
&= \boxed{0{,}09}, \\
V(F_n) &= \frac{n\times 0{,}09\times 0{,}91}{n^2} \\
&= \boxed{\frac{0{,}0819}{n}}.
\end{aligned}
$$

### Q2.b

> [!INDICATION]
> Repérer le milieu et la demi-largeur de l’intervalle, puis traduire l’écart de $F_n$ à ce milieu en valeur absolue.

> [!INDICATION]
> Écrire l’événement complémentaire de l’encadrement strict. Appliquer l’inégalité de Bienaymé–Tchebychev à cet écart, en utilisant la variance calculée.

#### Solution

L’intervalle $]0{,}04\,;0{,}14[$ est centré en $0{,}09$ et a pour demi-largeur $0{,}05$. L’inégalité de Bienaymé–Tchebychev donne

$$
\begin{aligned}
P(|F_n-0{,}09|\ge 0{,}05) &\le \frac{V(F_n)}{(0{,}05)^2} \\
&= \frac{32{,}76}{n}.
\end{aligned}
$$

En passant à l’événement complémentaire, on en déduit

$$
\boxed{P(F_n\in ]0{,}04\,;0{,}14[)\ge 1-\frac{32{,}76}{n}}.
$$

> [!METHODE]
> Pour un seuil $r>0$, l’inégalité majore la probabilité de l’événement $|F_n-E(F_n)|\ge r$. En prenant le complémentaire, on minore la probabilité d’un écart strictement inférieur à $r$. Les points situés exactement aux bornes appartiennent à l’événement majoré.

### Q2.c

> [!INDICATION]
> Calculer la fréquence observée. Utiliser la taille réelle de l’échantillon pour évaluer la probabilité minimale annoncée par la question précédente, puis situer l’observation dans l’intervalle.

#### Solution

La fréquence observée vaut $55/500$, soit $0{,}11$. Elle appartient à $]0{,}04\,;0{,}14[$. D’après la question précédente,

$$
\begin{aligned}
P(F_{500}\in ]0{,}04\,;0{,}14[) &\ge 1-\frac{32{,}76}{500} \\
&= 0{,}93448.
\end{aligned}
$$

**L’observation est conforme à ce que le responsable pouvait attendre** selon cet encadrement, qui contient la fréquence observée et auquel le modèle attribue une probabilité d’au moins $93{,}448\,\%$.

> [!METHODE]
> La minoration concerne l’intervalle dans son ensemble. L’appartenance de la fréquence observée à cet intervalle permet de conclure à sa compatibilité avec les fluctuations attendues dans le modèle.

## Exercice 2 — Partie A — Étude du sens de variation d’une fonction

**Rappel de cours.** Un point fixe est une solution de $f(x)=x$. Si $w$ est dérivable et strictement positive, la dérivée de $\sqrt{w(x)}$ vaut $w'(x)/(2\sqrt{w(x)})$. Une dérivée strictement positive sur un intervalle entraîne la croissance stricte de la fonction sur cet intervalle.

### Q1

> [!INDICATION]
> Ramener l’équation à un membre de droite nul et chercher un facteur commun à gauche.

> [!INDICATION]
> Dans le cas où ce facteur est non nul, isoler la racine carrée. Vérifier les signes avant de passer aux carrés.

#### Solution

L’équation $f(x)=x$ se réécrit

$$
x\left(\frac{2}{\sqrt{1+x^2}}-1\right)=0.
$$

Le premier facteur s’annule pour $x=0$. Le second s’annule si $\sqrt{1+x^2}=2$. Comme les deux membres sont positifs, cette dernière égalité équivaut à $x^2=3$.

$$
\boxed{\mathcal S=\{-\sqrt{3}\,;0\,;\sqrt{3}\}}.
$$

> [!PIEGE]
> Traiter le cas $x=0$ avant toute division par $x$. La factorisation garde ce cas visible dès la première étape.

### Q2.a

> [!INDICATION]
> Dériver le dénominateur, puis appliquer la formule du quotient.

> [!INDICATION]
> Mettre les deux termes du numérateur au même dénominateur. Observer ensuite les termes en carré qui se compensent.

#### Solution

La dérivée de $x\mapsto\sqrt{1+x^2}$ vaut $x/\sqrt{1+x^2}$. En dérivant le quotient, on obtient, pour tout réel $x$,

$$
\begin{aligned}
f'(x) &= \frac{2\sqrt{1+x^2}-2x\cdot\frac{x}{\sqrt{1+x^2}}}{1+x^2} \\
&= \frac{2(1+x^2)-2x^2}{(1+x^2)\sqrt{1+x^2}} \\
&= \boxed{\frac{2}{(1+x^2)\sqrt{1+x^2}}}.
\end{aligned}
$$

### Q2.b

> [!INDICATION]
> Utiliser l’expression simplifiée de la dérivée et examiner le signe de chacun de ses facteurs sur tout le domaine.

#### Solution

Le numérateur et le dénominateur de $f'(x)$ sont strictement positifs pour tout réel $x$. Donc **$f$ est strictement croissante sur $\mathbb R$**.

## Exercice 2 — Partie B — Étude de la convergence d’une suite récurrente

**Rappel de cours.** Appliquer une fonction croissante conserve l’ordre. Une suite croissante et majorée converge. Pour une suite récurrente convergente, la continuité de la fonction d’itération permet de passer à la limite dans la relation de récurrence.

Pour une suite géométrique de raison $q$ qui commence au rang zéro, le facteur qui donne le rang $n$ est $q^n$.

### Q1

> [!INDICATION]
> La propriété à démontrer compare deux termes successifs. Calculer les deux premiers pour l’initialisation et conserver les trois inégalités dans l’hypothèse de récurrence.

> [!INDICATION]
> Dans l’hérédité, appliquer $f$ aux comparaisons comportant les termes successifs. Retrouver dans la partie A l’image de la borne supérieure.

#### Solution

On prouve par récurrence les trois inégalités demandées.

**Initialisation.** On a $u_0=1$. Le calcul de $f(1)$ donne

$$
\begin{aligned}
u_1 &= \frac{2}{\sqrt{2}} \\
&= \sqrt{2}.
\end{aligned}
$$

Ces deux valeurs vérifient les trois inégalités au rang zéro.

**Hérédité.** Supposons la propriété vraie au rang $n$. En combinant les deux premières inégalités de l’hypothèse, on dispose déjà de la borne $1\le u_{n+1}$. La croissance stricte de $f$ assure que

$$
\begin{aligned}
f(u_n) &\le f(u_{n+1}) \\
f(u_{n+1}) &< f(\sqrt{3}).
\end{aligned}
$$

La relation de récurrence traduit la première comparaison en $u_{n+1}\le u_{n+2}$. Comme $\sqrt{3}$ est un point fixe de $f$, la seconde donne $u_{n+2}<\sqrt{3}$. La propriété est vraie au rang suivant.

**Conclusion.** Pour tout $n\in\mathbb N$, on a

$$
\begin{aligned}
1 &\le u_n \\
u_n &\le u_{n+1} \\
u_{n+1} &< \sqrt{3}.
\end{aligned}
$$

> [!METHODE]
> Pour garder une borne stricte lors d’une itération, utiliser la croissance stricte de la fonction et calculer son image à la borne. Si la borne est un point fixe, la comparaison obtenue porte sur la même borne au rang suivant.

### Q2

> [!INDICATION]
> Vérifier les deux hypothèses du théorème de convergence des suites monotones à partir de la récurrence.

> [!INDICATION]
> Une fois la convergence établie, utiliser la continuité dans la relation de récurrence. Garder l’encadrement pour trier les solutions de l’équation obtenue.

#### Solution

La suite est croissante et majorée par $\sqrt{3}$. Elle converge donc vers une limite $\ell$ dans $[1\,;\sqrt{3}]$.

La continuité de $f$ permet de passer à la limite dans $u_{n+1}=f(u_n)$, ce qui donne $\ell=f(\ell)$. D’après la partie A, le seul point fixe de l’intervalle est $\sqrt{3}$.

$$
\boxed{\lim_{n\to+\infty}u_n=\sqrt{3}}.
$$

> [!METHODE]
> La limite peut être égale à une borne supérieure que tous les termes respectent strictement. Au passage à la limite, employer l’intervalle fermé déduit des bornes.

### Q3.a

> [!INDICATION]
> Élever au carré la relation entre $u_{n+1}$ et $u_n$, puisque la définition de la suite auxiliaire n’utilise que des carrés.

> [!INDICATION]
> Écrire $3-u_{n+1}^2$ avec le même dénominateur que $u_{n+1}^2$, puis simplifier le quotient qui définit $v_{n+1}$.

#### Solution

La relation de récurrence donne

$$
u_{n+1}^2=\frac{4u_n^2}{1+u_n^2}.
$$

En mettant au même dénominateur, on trouve

$$
3-u_{n+1}^2=\frac{3-u_n^2}{1+u_n^2}.
$$

Le quotient de ces deux expressions donne

$$
\begin{aligned}
v_{n+1} &= \frac{4u_n^2}{3-u_n^2} \\
&= 4v_n.
\end{aligned}
$$

Comme $u_0=1$, le premier terme vaut $v_0=1/2$. **La suite $(v_n)$ est géométrique de raison $4$ et de premier terme $1/2$.**

### Q3.b

> [!INDICATION]
> Écrire le terme général de la suite géométrique en repérant l’indice de son premier terme.

> [!INDICATION]
> Dans la relation qui définit $v_n$, regrouper les termes qui contiennent $u_n^2$. Utiliser le signe de $u_n$ au moment de prendre une racine carrée.

#### Solution

La formule du terme général d’une suite géométrique donne

$$
\boxed{v_n=0{,}5\times 4^n}.
$$

En multipliant la relation qui définit $v_n$ par $3-u_n^2$, puis en regroupant les termes contenant $u_n^2$, on obtient

$$
u_n^2(1+v_n)=3v_n.
$$

Comme $u_n$ est positif d’après la partie B, Q1, il vient

$$
\boxed{u_n=\sqrt{\frac{1{,}5\times 4^n}{1+0{,}5\times 4^n}}}.
$$

### Q3.c

> [!INDICATION]
> Dans le quotient sous la racine carrée, factoriser la plus grande puissance de $4$ en haut et en bas pour obtenir un dénominateur qui admet une limite finie non nulle.

#### Solution

On divise le numérateur et le dénominateur sous la racine par $4^n$.

$$
u_n=\sqrt{\frac{1{,}5}{4^{-n}+0{,}5}}.
$$

Comme $4^{-n}$ tend vers $0$, le quotient tend vers $3$. Par continuité de la racine carrée,

$$
\boxed{\lim_{n\to+\infty}u_n=\sqrt{3}}.
$$

## Exercice 2 — Partie C — Étude de la convergence de la somme de termes

À chaque tour de boucle, l’accumulateur doit représenter exactement la somme des carrés des termes déjà traités. Pour les questions de limite, une inégalité peut être sommée terme à terme. Pour prouver qu’une suite tend vers $+\infty$, on la minore par une suite qui tend vers $+\infty$. Pour appliquer le théorème des gendarmes, on l’encadre entre deux suites de même limite.

### Q1

> [!INDICATION]
> Identifier ce que doit contenir la liste après la première itération. Quel terme de la suite faut-il utiliser en premier ?

> [!INDICATION]
> Au début du passage d’indice $i$, la valeur disponible est $u_i$. L’utiliser pour mettre à jour l’accumulateur, puis préparer le terme suivant avant de passer au tour d’après.

#### Solution

Au début du passage d’indice `i`, la variable `u` contient $u_i$ et `S` contient la somme des carrés des termes précédents. On ajoute le carré de $u_i$ avant de calculer $u_{i+1}$. La liste contient ainsi $S_1,\ldots,S_p$.

```python
from math import *

def termes(p):
    u = 1
    S = 0
    L = []
    for i in range(p):
        S = S + u**2
        u = 2 * u / sqrt(1 + u**2)
        L.append(S)
    return L
```

Au premier passage, la somme vaut $S_1=u_0^2$. Au passage suivant, on lui ajoute $u_1^2$ pour obtenir $S_2$. Ce contrôle des deux premières itérations permet de vérifier le décalage entre l’indice de boucle et l’indice de la somme ajoutée à la liste.

> [!PIEGE]
> Dans cette boucle, l’ajout porte sur le carré du terme courant. Si l’on calcule d’abord le terme suivant, la première somme commence au rang $1$ et le rang $0$ est sauté.

### Q2

> [!INDICATION]
> Faire passer l’encadrement au carré en tenant compte du signe des termes. Compter les indices de la somme, en incluant celui de départ.

#### Solution

Comme $u_k\in [1\,;\sqrt{3}]$, la croissance de la fonction carré sur les réels positifs donne $u_k^2\in[1\,;3]$. La somme a $n$ termes, du rang zéro au rang $n-1$. En additionnant les encadrements, on trouve

$$
\begin{aligned}
n &\le S_n \\
S_n &\le 3n.
\end{aligned}
$$

### Q3

> [!INDICATION]
> Pour $S_n$, examiner le minorant. Pour le quotient, diviser les deux bornes de l’encadrement par le même nombre positif et étudier leur limite.

#### Solution

Comme $S_n\ge n$, le théorème de comparaison donne

$$
\boxed{\lim_{n\to+\infty} S_n=+\infty}.
$$

En divisant l’encadrement par $n^2$, qui est strictement positif, on trouve

$$
\frac{S_n}{n^2}\in\left[\frac1n\,;\frac3n\right].
$$

Les deux bornes tendent vers zéro. Le théorème des gendarmes donne

$$
\boxed{\lim_{n\to+\infty}\frac{S_n}{n^2}=0}.
$$

## Exercice 3

**Rappel de cours.** Dans un repère orthonormé, deux vecteurs non nuls sont orthogonaux lorsque leur produit scalaire est nul. Un vecteur directeur d’une droite perpendiculaire à un plan est un vecteur normal de ce plan. Pour vérifier un projeté orthogonal, établir l’appartenance du point proposé au support et la perpendicularité de la droite de projection.

### Q1

> [!INDICATION]
> Chercher une valeur de $t$ qui donne les trois coordonnées de $C$. Pour $A$, comparer deux équations paramétriques qui ont la même expression.

#### Solution

Le paramètre $t=0$ donne le point $C(1\,;1\,;1)$. Donc **$C$ appartient à $\Delta$**.

Sur $\Delta$, l’abscisse et la cote sont égales. Comme $A$ a pour abscisse $4$ et pour cote $2$, **ce point n’appartient pas à la droite**.

### Q2.a

> [!INDICATION]
> Lire un vecteur directeur de $\Delta$ à partir des coefficients du paramètre, puis utiliser la perpendicularité avec le plan.

> [!INDICATION]
> Pour un point variable $M$, écrire la condition d’appartenance à l’aide de $\overrightarrow{AM}$ et de ce vecteur normal.

#### Solution

Le vecteur directeur $\vec n=(2\,;1\,;2)$ de $\Delta$ est un vecteur normal de $\mathcal P$. Un point $M(x\,;y\,;z)$ appartient au plan si et seulement si le produit scalaire $\vec n\cdot\overrightarrow{AM}$ est nul, ce qui équivaut à

$$
2(x-4)+(y-2)+2(z-2)=0.
$$

Une équation cartésienne de $\mathcal P$ est donc

$$
\boxed{2x+y+2z-14=0}.
$$

### Q2.b

> [!INDICATION]
> Remplacer successivement $x$, $y$ et $z$ par les coordonnées de chacun des deux points. Relever avec attention le signe de l’ordonnée de $B$.

#### Solution

En substituant les coordonnées de $B(5\,;-2\,;3)$ dans le membre de gauche de l’équation, on obtient

$$
2\times 5-2+2\times 3-14=0.
$$

Avec les coordonnées de $C$, on obtient

$$
2\times 1+1+2\times 1-14=-9.
$$

Ainsi **$B$ appartient à $\mathcal P$ et $C$ n’y appartient pas**.

### Q3.a

> [!INDICATION]
> Repérer la droite passant par $C$ et perpendiculaire au plan. Montrer que $D$ est sur cette droite et satisfait aussi l’équation du plan.

#### Solution

Le point $D(3\,;2\,;3)$ appartient à $\Delta$ pour $t=1$. Il appartient aussi à $\mathcal P$, car

$$
2\times 3+2+2\times 3-14=0.
$$

La droite $\Delta$ passe par $C$ et est perpendiculaire à $\mathcal P$. Le point $D$ est donc **le projeté orthogonal de $C$ sur $\mathcal P$**.

### Q3.b

> [!INDICATION]
> Vérifier que $A$, $B$ et $D$ déterminent un plan. Comparer deux vecteurs issus du même point, puis utiliser le test d’appartenance déjà effectué pour $C$.

#### Solution

Les vecteurs $\overrightarrow{AB}=(1\,;-4\,;1)$ et $\overrightarrow{AD}=(-1\,;0\,;1)$ sont non nuls et non colinéaires, comme le montrent leurs deuxièmes coordonnées. Les points $A$, $B$ et $D$ déterminent donc un seul plan.

Ce plan est $\mathcal P$. Puisque $C$ n’y appartient pas, **les quatre points ne sont pas coplanaires**.

> [!PIEGE]
> Pour conclure à partir de trois points d’un plan, établir qu’ils sont non alignés. Des points alignés peuvent appartenir à plusieurs plans.

### Q3.c

> [!INDICATION]
> Soustraire les coordonnées de l’origine à celles de l’extrémité de chaque vecteur. Appliquer ensuite la formule du produit scalaire dans le repère orthonormé.

#### Solution

Dans le repère orthonormé, le produit scalaire se calcule à partir des coordonnées.

$$
\begin{aligned}
\overrightarrow{AB}\cdot\overrightarrow{AD} &= 1\times(-1)+(-4)\times 0+1\times 1 \\
&= \boxed{0}.
\end{aligned}
$$

### Q3.d

> [!INDICATION]
> Choisir la base dont le plan contient le pied de la hauteur issue de $C$.

> [!INDICATION]
> Le produit scalaire déjà calculé renseigne sur un angle de cette base. Exploiter cet angle pour calculer son aire avec deux longueurs.

#### Solution

Le triangle $ABD$ est rectangle en $A$ d’après le produit scalaire. Avec $AB=3\sqrt{2}$ et $AD=\sqrt{2}$, son aire vaut

$$
\begin{aligned}
\mathcal A_{ABD} &= \frac{AB\times AD}{2} \\
&= 3.
\end{aligned}
$$

D’après Q3.a, la hauteur issue de $C$ relative à la base $ABD$ est $CD$. Le vecteur $\overrightarrow{CD}$ a pour coordonnées $(2\,;1\,;2)$, d’où $CD=3$. On en déduit

$$
\begin{aligned}
V_{ABCD} &= \frac13\mathcal A_{ABD}\,CD \\
&= \boxed{3\ \text{unités de volume}}.
\end{aligned}
$$

> [!METHODE]
> Pour appliquer la formule du volume, associer à la face choisie la distance de son sommet opposé au plan de cette face. Une projection déjà connue fournit cette hauteur directement.

### Q4.a

> [!INDICATION]
> Un projeté orthogonal sur $(BC)$ doit satisfaire deux conditions géométriques. Les traduire avec des vecteurs.

> [!INDICATION]
> Comparer à $\overrightarrow{BC}$ le vecteur qui part de $B$ pour l’appartenance, puis celui qui part de $A$ pour la perpendicularité.

#### Solution

Le point $H_0$ de coordonnées $\left(\frac{73}{29}\,;-\frac4{29}\,;\frac{51}{29}\right)$ vérifie

$$
\overrightarrow{BH_0}=\frac{18}{29}\overrightarrow{BC}.
$$

Cette relation se vérifie avec $\overrightarrow{BC}=(-4\,;3\,;-2)$ et $\overrightarrow{BH_0}=\frac1{29}(-72\,;54\,;-36)$. Donc $H_0$ appartient à $(BC)$.

D’autre part, $\overrightarrow{AH_0}=\frac1{29}(-43\,;-62\,;-7)$, d’où

$$
\begin{aligned}
\overrightarrow{AH_0}\cdot\overrightarrow{BC} &= \frac{172-186+14}{29} \\
&=0.
\end{aligned}
$$

On a donc $H_0=H$, par unicité du projeté orthogonal de $A$ sur $(BC)$.

$$
\boxed{H\left(\frac{73}{29}\,;-\frac4{29}\,;\frac{51}{29}\right)}.
$$

> [!METHODE]
> Pour trouver le projeté quand ses coordonnées sont inconnues, écrire $\overrightarrow{BH}=t\overrightarrow{BC}$. En annulant le produit scalaire de $\overrightarrow{AB}+t\overrightarrow{BC}$ par $\overrightarrow{BC}$, on obtient une équation du premier degré en $t$.

### Q4.b

> [!INDICATION]
> Prendre $[BC]$ comme base du triangle. Identifier la longueur qui joue le rôle de hauteur.

> [!INDICATION]
> Calculer $BH$ avec la relation vectorielle vérifiée en Q4.a. Dans le triangle $ABH$, utiliser cette longueur et $AB$ pour obtenir la hauteur.

#### Solution

On a $BC=\sqrt{29}$. La relation entre $\overrightarrow{BH}$ et $\overrightarrow{BC}$ donne $BH=18/\sqrt{29}$. Dans le triangle $ABH$ rectangle en $H$, le théorème de Pythagore donne

$$
\begin{aligned}
AH^2 &= AB^2-BH^2 \\
&= 18-\frac{324}{29} \\
&= \frac{198}{29}.
\end{aligned}
$$

La hauteur relative à la base $[BC]$ vaut donc $3\sqrt{22}/\sqrt{29}$. On en déduit

$$
\begin{aligned}
\mathcal A_{ABC} &= \frac{BC\times AH}{2} \\
&= \boxed{\frac{3\sqrt{22}}{2}}.
\end{aligned}
$$

### Q4.c

> [!INDICATION]
> Reprendre la formule du volume avec la base $ABC$ et se demander à quelle longueur correspond maintenant la hauteur. Le volume a déjà été calculé.

#### Solution

On reprend le volume du tétraèdre avec le triangle $ABC$ pour base. La hauteur relative à cette base est la distance $d$ de $D$ au plan $(ABC)$. La formule du volume donne

$$
\begin{aligned}
d &= \frac{3V_{ABCD}}{\mathcal A_{ABC}} \\
&= \boxed{\frac{6}{\sqrt{22}}}.
\end{aligned}
$$

> [!METHODE]
> Changer de base conserve le volume. Lorsque l’aire de la nouvelle base est connue, on peut isoler la hauteur en multipliant le volume par trois, puis en divisant par cette aire.

## Exercice 4

**Rappel de cours.** La fonction logarithme est strictement croissante sur $]0\,;+\infty[$ et vérifie $(\ln x)'=1/x$. On utilise la croissance comparée pour les produits avec une puissance positive de $x$ près de zéro. Une intégration par parties convient lorsqu’un facteur se dérive en une expression plus simple et que l’autre admet une primitive facile à calculer.

### Q1

> [!INDICATION]
> Examiner séparément le comportement de $x$ et celui du carré du logarithme quand $x$ devient grand.

#### Solution

Le logarithme tend vers $+\infty$ lorsque $x$ tend vers $+\infty$. Son carré et le facteur $x$ tendent donc tous deux vers $+\infty$. Par produit,

$$
\boxed{\lim_{x\to+\infty}f(x)=+\infty}.
$$

### Q2.a

> [!INDICATION]
> Remplacer l’argument de $g$ par $\sqrt{x}$, puis appliquer la règle du logarithme d’une puissance. Examiner le carré de l’expression obtenue.

#### Solution

Pour $x>0$, on a $\ln(\sqrt{x})=\frac12\ln x$. Comme le carré de $\sqrt{x}$ vaut $x$, on obtient

$$
\left(g(\sqrt{x})\right)^2=\frac{x}{4}(\ln x)^2.
$$

Donc

$$
\boxed{f(x)=4\left(g(\sqrt{x})\right)^2}.
$$

### Q2.b

> [!INDICATION]
> Déterminer de quel côté $\sqrt{x}$ s’approche de zéro. Appliquer la limite de croissance comparée à la fonction $g$, puis utiliser la relation de Q2.a.

#### Solution

Par croissance comparée, $t\ln t$ tend vers zéro lorsque $t$ tend vers $0^+$. Comme $\sqrt{x}$ tend vers zéro par valeurs positives dans la limite considérée, l’identité de Q2.a donne

$$
\boxed{\lim_{x\to0^+}f(x)=0}.
$$

> [!METHODE]
> Poser $s=1/t$ avec $t\to0^+$. Le produit $t\ln t$ devient $-\ln s/s$, qui tend vers zéro car $s$ tend vers l’infini.

### Q3.a

> [!INDICATION]
> Utiliser la règle de dérivation d’un produit. Pour dériver le facteur logarithmique au carré, appliquer la règle de dérivation d’une composée.

#### Solution

On dérive le produit de $x$ par $(\ln x)^2$. Pour $x>0$,

$$
\begin{aligned}
f'(x) &= (\ln x)^2+x\cdot 2\ln x\cdot\frac1x \\
&= \boxed{(\ln x)(2+\ln x)}.
\end{aligned}
$$

### Q3.b

> [!INDICATION]
> Trouver séparément les zéros des deux facteurs de la dérivée, puis classer ces deux valeurs.

> [!INDICATION]
> Chercher le signe de chaque facteur sur chaque intervalle à l’aide de la croissance du logarithme. Multiplier les signes avant de conclure sur les variations.

#### Solution

Le facteur $\ln x$ s’annule en $1$. Le facteur $2+\ln x$ s’annule en $e^{-2}$. Chacun est strictement croissant et change de signe en son zéro.

$$
\begin{array}{c|ccc}
\text{Intervalle} & ]0\,;e^{-2}[ & ]e^{-2}\,;1[ & ]1\,;+\infty[ \\
\hline
\text{Signe de }\ln x & - & - & + \\
\text{Signe de }2+\ln x & - & + & + \\
\hline
\text{Signe de }f'(x) & + & - & +
\end{array}
$$

**La fonction est strictement croissante sur $]0\,;e^{-2}]$, strictement décroissante sur $[e^{-2}\,;1]$, puis strictement croissante sur $[1\,;+\infty[$.**

### Q3.c

> [!INDICATION]
> Sur $]0\,;1]$, repérer le point où la croissance s’arrête, puis calculer l’image de ce point. La question demande la valeur du maximum.

#### Solution

Sur $]0\,;1]$, les variations montrent que le maximum est atteint en $e^{-2}$. Sa valeur est

$$
\begin{aligned}
f(e^{-2}) &= e^{-2}(-2)^2 \\
&= \boxed{4e^{-2}}.
\end{aligned}
$$

### Q4.a

> [!INDICATION]
> Découper le domaine en $]0\,;1]$ et $[1\,;+\infty[$. Exploiter une borne sur le premier intervalle et les variations sur le second.

> [!INDICATION]
> Pour appliquer le théorème des valeurs intermédiaires, choisir une borne de droite finie dont l’image dépasse le niveau cherché.

#### Solution

Sur $]0\,;1]$, le maximum $4e^{-2}$ est strictement inférieur à $2$. Sur $[1\,;+\infty[$, $f$ est continue et strictement croissante. Sa valeur en $1$ est nulle.

La limite de $f$ à l’infini vaut $+\infty$. On peut donc choisir un réel $M>1$ tel que $f(M)>2$. Le théorème des valeurs intermédiaires sur $[1\,;M]$ donne une solution. La stricte croissance assure son unicité.

**L’unique solution $\alpha$ appartient à $]1\,;+\infty[$.**

> [!METHODE]
> Le théorème des valeurs intermédiaires garantit l’existence d’une solution si la fonction est continue sur un segment et si ses valeurs aux extrémités encadrent le niveau cherché. Pour l’unicité, justifier la stricte monotonie là où une solution peut se trouver.

### Q4.b

> [!INDICATION]
> Calculer les images de dixièmes consécutifs et chercher un couple dont les images sont de part et d’autre de $2$. Exploiter le sens de variation pour comparer leurs antécédents.

#### Solution

La calculatrice donne les valeurs suivantes.

$$
\begin{aligned}
f(2{,}4) &\approx 1{,}839 \\
f(2{,}5) &\approx 2{,}099.
\end{aligned}
$$

Le niveau $2$ se situe entre ces deux valeurs. Par stricte croissance, on obtient l’encadrement d’amplitude $0{,}1$ suivant.

$$
\boxed{\alpha\in ]2{,}4\,;2{,}5[}.
$$

### Q5.a

> [!INDICATION]
> Regarder le signe de $f$ sur $[a\,;1]$. Identifier ce qui délimite le domaine associé à l’intégrale.

#### Solution

La fonction $f$ est continue et positive ou nulle sur $[a\,;1]$. L’intégrale demandée représente **l’aire, en unités d’aire, comprise entre la courbe, l’axe des abscisses et les droites d’équations $x=a$ et $x=1$**. Cette aire est nulle si $a=1$.

### Q5.b

> [!INDICATION]
> Dans le produit à intégrer, dériver le facteur dont la dérivée contient une puissance plus faible du logarithme. Prendre une primitive de l’autre facteur.

> [!INDICATION]
> Évaluer le crochet aux deux bornes en conservant les bornes de départ dans l’intégrale restante. Si on choisit de les permuter ensuite, appliquer la règle de changement de signe.

#### Solution

On intègre par parties en dérivant $(\ln x)^2$ et en prenant $x^2/2$ comme primitive de $x$. On obtient

$$
\begin{aligned}
\int_a^1 f(x)\,\mathrm{d}x &= \left[\frac{x^2}{2}(\ln x)^2\right]_a^1-\int_a^1 x\ln x\,\mathrm{d}x \\
&= -\frac{a^2}{2}(\ln a)^2-\int_a^1 x\ln x\,\mathrm{d}x.
\end{aligned}
$$

En inversant les bornes de la dernière intégrale, on trouve

$$
\boxed{\int_a^1 f(x)\,\mathrm{d}x=-\frac{a^2}{2}(\ln a)^2+\int_1^a x\ln x\,\mathrm{d}x}.
$$

**Le signe imprimé devant $\int_1^a x\ln x\,\mathrm{d}x$ est une coquille.** Pour $a\in ]0\,;1[$, l’intégrande $x\ln x$ est strictement négatif à l’intérieur de l’intervalle. L’intégration depuis la borne supérieure donne donc une valeur positive.

Le signe imprimé donne alors un membre de droite négatif. Or l’intégrale de $f$ de $a$ à $1$ est strictement positive.

> [!PIEGE]
> Le signe qui précède l’intégrale vient à la fois de la formule d’intégration par parties et de l’ordre des bornes. On peut contrôler la cohérence de la formule finale en comparant les signes de ses termes pour $a$ strictement compris entre zéro et un.

### Q5.c

> [!INDICATION]
> Dans l’intégrale restante, dériver le logarithme et reprendre la primitive de la fonction qui le multiplie.

> [!INDICATION]
> Calculer le crochet et l’intégrale élémentaire avec la même orientation, puis remplacer ce résultat dans l’identité de la question précédente.

#### Solution

On intègre à nouveau par parties en dérivant $\ln x$ et en prenant $x^2/2$ comme primitive de $x$.

$$
\begin{aligned}
\int_1^a x\ln x\,\mathrm{d}x &= \left[\frac{x^2}{2}\ln x\right]_1^a-\frac12\int_1^a x\,\mathrm{d}x \\
&= \frac{a^2}{2}\ln a-\frac{a^2-1}{4}.
\end{aligned}
$$

En reportant dans l’identité corrigée de Q5.b, on obtient

$$
\boxed{\int_a^1 f(x)\,\mathrm{d}x=-\frac{a^2}{2}(\ln a)^2+\frac{a^2}{2}\ln a+\frac14-\frac{a^2}{4}}.
$$

### Q5.d

> [!INDICATION]
> Faire apparaître $a\ln a$ dans chacun des termes contenant le logarithme. Utiliser sa limite puis isoler le terme constant.

#### Solution

Par croissance comparée, $a\ln a$ tend vers zéro lorsque $a$ tend vers $0^+$. On écrit alors

$$
\begin{aligned}
a^2(\ln a)^2 &= (a\ln a)^2 \\
a^2\ln a &= a(a\ln a).
\end{aligned}
$$

Les deux termes ainsi que $a^2$ tendent vers zéro. Il reste

$$
\boxed{\lim_{a\to0^+}\int_a^1 f(x)\,\mathrm{d}x=\frac14}.
$$

## Bilan

- **Probabilités.** Identifier la population imposée par le conditionnement, utiliser une somme de chemins pour une probabilité totale et traduire « exactement » ou « au plus » en événements avant de calculer. Pour une fréquence, repérer l’espérance, calculer la variance avec le carré du facteur d’échelle et passer à l’événement complémentaire centré pour appliquer Bienaymé–Tchebychev.
- **Suites.** L’exercice 2, partie B, illustre deux démarches réutilisables. La croissance et la majoration de la suite établissent sa convergence avant le passage à la limite. Le changement de suite fournit une expression au rang $n$ dont on peut lire le comportement. Pour une somme, compter les termes avant de sommer les encadrements, puis adapter l’encadrement obtenu à chaque grandeur dont on cherche la limite.
- **Géométrie.** Les deux contrôles d’un projeté orthogonal sont son appartenance au support et la perpendicularité du segment de projection. Quand un volume est déjà connu, reprendre sa formule en changeant de base permet de calculer une hauteur, comme à l’exercice 3, Q4.c.
- **Analyse.** Revoir les limites de croissance comparée, la continuité et le théorème des valeurs intermédiaires. Les deux intégrations par parties de l’exercice 4 illustrent la baisse du degré du logarithme à chaque étape. Garder la même orientation pour les intégrales jusqu’à l’évaluation des crochets rend le signe plus facile à contrôler.
