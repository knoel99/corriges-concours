# Bac général Terminale — Mathématiques (spécialité) — Asie 2025, jour 2 · Corrigé guidé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | GPT-6.2 Sol | max · standard | non renseignée | — |
| Révision | GPT-6.3 Astra | max · standard | 12/12/2026 | [voir le diff](https://github.com/knoel99/corriges-concours/commit/2f09e6538ee6873e788c8de26cf8af21c7074a02#diff-467e5c77dd7ea9003d048b8462478468344886c736a22cb5354dc9643d6f712f) |

## Présentation du sujet

L’épreuve 25-MATJ2JA1 dure quatre heures. Les quatre exercices sont indépendants, obligatoires et valent chacun 5 points. Les calculatrices en mode examen actif et les calculatrices sans mémoire de type collège sont autorisées.

- **Exercice 1.** Un arbre pondéré permet de passer des caractéristiques d’un test de dépistage à sa fiabilité dans une population donnée. La dernière partie utilise une loi binomiale et le logarithme pour déterminer un effectif minimal.
- **Exercice 2.** Une suite auxiliaire fait apparaître une raison géométrique. Pour la seconde suite, on vérifie l’ordre des mises à jour dans une boucle Python, on établit une formule par récurrence et on en déduit une limite.
- **Exercice 3.** Chaque affirmation appelle un calcul précis en géométrie dans l’espace. Les vecteurs directeurs et normaux donnent les directions, tandis que le produit scalaire sert à mesurer un angle et à justifier un projeté orthogonal.
- **Exercice 4.** On identifie un modèle de température à partir de la condition initiale et d’une équation différentielle. Les variations justifient l’existence d’un instant de retour à la température initiale. Une intégration par parties donne ensuite une température moyenne.

Les premières questions de probabilités et de suites, ainsi que les vérifications de coordonnées, sont des points d’entrée accessibles. Réserver davantage de temps à l’inéquation de l’exercice 1, à la preuve par récurrence et à la rédaction du théorème des valeurs intermédiaires. Une répartition possible est de consacrer environ 55 minutes par exercice et de garder 20 minutes pour la relecture. En cas de blocage, lire une indication, reprendre la recherche, puis consulter la solution.

Les titres Q1 à Q34 suivent l’ordre de l’épreuve. Le repère de l’énoncé figure au début de chaque solution.

## Exercice 1 — Partie A — Étude d’un exemple

**Rappel de cours.** Pour $P(E)>0$, la probabilité de $F$ sachant $E$ s’écrit $P_E(F)$. Dans un arbre, on multiplie les poids des branches d’un chemin pour obtenir la probabilité de l’intersection correspondante. On additionne les probabilités des chemins disjoints qui conduisent au même événement.

### Q1

> [!INDICATION]
> Dans chacune des deux phrases du laboratoire, repérer le groupe sur lequel on se place et l’événement dont la probabilité est donnée.

#### Solution

*A.1.* La première caractéristique s’applique aux personnes atteintes, donc elle donne la probabilité de $T$ sachant $M$.

$$
\boxed{P_M(T)=0{,}999}
$$

La seconde caractéristique s’applique aux personnes non atteintes.

$$
\boxed{P_{\overline M}(T)=0{,}005}
$$

> [!METHODE]
> En lisant $P_E(F)$, commencer par l’indice $E$ pour identifier la sous-population, puis lire $F$ pour savoir ce que l’on compte dans cette sous-population.

### Q2

> [!INDICATION]
> Le choix est uniforme. Prendre le rapport entre l’effectif de l’événement $M$ et l’effectif total.

#### Solution

*A.2.* L’événement $M$ est réalisé pour $270\,000$ des $750\,000$ habitants. On divise ces deux effectifs.

$$
P(M)=\frac{270\,000}{750\,000}
$$

$$
\boxed{P(M)=0{,}36}
$$

La valeur décimale est exacte, comme le demande la question.

### Q3

> [!INDICATION]
> Placer d’abord les probabilités trouvées en A.1 et en A.2 sur les branches correspondantes.

> [!INDICATION]
> À chaque bifurcation, utiliser la somme des poids des branches issues du même nœud pour obtenir la probabilité manquante.

#### Solution

*A.3.* Les branches de départ correspondent aux événements $M$ et $\overline M$. La somme de leurs poids vaut $1$, donc la branche vers $\overline M$ porte $0{,}64$.

Dans chacun des deux groupes, le test est soit positif, soit négatif. On complète chaque paire de branches en retranchant à $1$ la probabilité du test positif.

```text
Départ
├── 0,36 → M
│   ├── 0,999 → T
│   └── 0,001 → non T
└── 0,64 → non M
    ├── 0,005 → T
    └── 0,995 → non T
```

> [!PIEGE]
> Vérifier les sommes de probabilités nœud par nœud. Le complément de $P_M(T)$ est $P_M(\overline T)$, qui correspond au même groupe de personnes.

### Q4

> [!INDICATION]
> Repérer le seul chemin où la personne est à la fois atteinte et positive au test.

#### Solution

*A.4.* Le chemin passe par $M$ puis par $T$. Le premier poids sélectionne le groupe des personnes atteintes et le second donne la proportion de tests positifs dans ce groupe.

$$
P(M\cap T)=P(M)P_M(T)
$$

$$
P(M\cap T)=0{,}36\times 0{,}999
$$

$$
P(M\cap T)=0{,}35964
$$

On arrondit au millième pour répondre à la question.

$$
\boxed{P(M\cap T)\approx 0{,}360}
$$

### Q5

> [!INDICATION]
> Repérer toutes les branches terminales qui portent $T$. Pour chacune, calculer le poids du chemin complet qui y mène.

#### Solution

*A.5.* Un individu ayant un test positif est soit atteint, soit non atteint. Les deux événements $M\cap T$ et $\overline M\cap T$ sont disjoints et leur réunion est $T$. La formule des probabilités totales donne

$$
P(T)=P(M)P_M(T)+P(\overline M)P_{\overline M}(T)
$$

$$
P(T)=0{,}35964+0{,}64\times 0{,}005
$$

$$
P(T)=0{,}36284
$$

$$
\boxed{P(T)\approx 0{,}363}
$$

> [!METHODE]
> Conserver les valeurs exactes dans les calculs intermédiaires et arrondir les réponses affichées à la précision demandée. Ici le résultat de A.5 sert de dénominateur en A.6.

### Q6

> [!INDICATION]
> L’individu a déjà reçu un résultat positif. Placer la probabilité de cet événement au dénominateur et déterminer quels individus de ce groupe sont atteints.

#### Solution

*A.6.* On se restreint aux individus dont le test est positif. Parmi eux, les personnes atteintes réalisent $M\cap T$. Comme $P(T)>0$, on a

$$
P_T(M)=\frac{P(M\cap T)}{P(T)}
$$

$$
P_T(M)=\frac{0{,}35964}{0{,}36284}
$$

$$
\boxed{P_T(M)\approx 0{,}991}
$$

Environ $99{,}1\,\%$ des personnes positives au test sont donc atteintes dans cet exemple.

### Q7

> [!INDICATION]
> Relire la phrase qui définit la fiabilité et comparer la probabilité qu’elle désigne au seuil indiqué.

#### Solution

*A.7.* Le critère de l’énoncé porte sur la probabilité d’être atteint sachant que le test est positif. La valeur obtenue en A.6, environ $0{,}991$, dépasse strictement $0{,}95$. **Le test est fiable selon ce critère dans la population de La Réunion étudiée ici.**

## Exercice 1 — Partie B — Dépistage sur une population cible

La proportion de personnes atteintes change avec la population cible. Les probabilités de résultat positif pour chacun des deux groupes sont les caractéristiques du test fournies par l’énoncé.

### Q8

> [!INDICATION]
> Dans l’arbre de A.3, identifier les probabilités qui dépendent de la population choisie.

#### Solution

*B.1.* La proportion d’individus atteints vaut maintenant $p$, donc $P(M)=p$. Comme $\overline M$ est l’événement contraire, la branche vers $\overline M$ porte $1-p$. Les deux paires de branches du second niveau portent les probabilités de résultat positif et négatif propres à chaque groupe.

```text
Départ
├── p     → M
│   ├── 0,999 → T
│   └── 0,001 → non T
└── 1 − p → non M
    ├── 0,005 → T
    └── 0,995 → non T
```

### Q9

> [!INDICATION]
> Appliquer le même calcul qu’en A.5 avec les nouveaux poids de départ. Développer ensuite pour obtenir une expression affine en $p$.

#### Solution

*B.2.* Il y a deux chemins menant à $T$. Celui qui passe par $M$ contribue pour $0{,}999p$, et celui qui passe par $\overline M$ contribue pour $0{,}005(1-p)$. D’après la formule des probabilités totales,

$$
P(T)=0{,}999p+0{,}005(1-p)
$$

$$
\boxed{P(T)=0{,}994p+0{,}005}
$$

Aux valeurs $p=0$ et $p=1$, le chemin passant par le groupe absent a un poids nul, conformément à cette formule.

### Q10

> [!INDICATION]
> Écrire la probabilité conditionnelle comme un quotient. Le numérateur se lit sur un chemin de l’arbre et le dénominateur a été calculé en B.2.

> [!INDICATION]
> Pour mettre en évidence des coefficients entiers, multiplier les deux termes du quotient par une même puissance de dix.

#### Solution

*B.3.* Pour $p\in[0\,;\,1]$, on a $P(T)\geq 0{,}005>0$. Le quotient est donc défini. Le produit des poids du chemin passant par $M$ puis $T$ donne

$$
P(M\cap T)=0{,}999p
$$

Par définition de la probabilité conditionnelle,

$$
P_T(M)=\frac{P(M\cap T)}{P(T)}
$$

$$
P_T(M)=\frac{0{,}999p}{0{,}994p+0{,}005}
$$

On multiplie le numérateur et le dénominateur par $1\,000$.

$$
\boxed{P_T(M)=\frac{999p}{994p+5}}
$$

### Q11

> [!INDICATION]
> Traduire le critère de fiabilité par une inéquation en $p$. Justifier le signe du dénominateur avant de l’éliminer.

> [!INDICATION]
> Réunir les termes en $p$ d’un côté. Tenir compte de la nature stricte de l’inégalité et de l’intervalle des valeurs possibles d’une proportion.

#### Solution

*B.4.* Le nombre $p$ appartient à $[0\,;\,1]$. Le seuil de fiabilité $0{,}95$ vaut $\frac{19}{20}$, donc il faut résoudre

$$
\frac{999p}{994p+5}>\frac{19}{20}
$$

Le facteur $20(994p+5)$ est strictement positif, donc sa multiplication conserve le sens de l’inégalité.

$$
19\,980p>18\,886p+95
$$

On regroupe les termes en $p$.

$$
1\,094p>95
$$

On divise par $1\,094$ et on intersecte avec $[0\,;\,1]$.

$$
\boxed{p\in\left]\frac{95}{1\,094}\,;\,1\right]}
$$

La borne basse représente environ $8{,}68\,\%$ de personnes atteintes. Pour décider de la fiabilité au voisinage de cette borne, on utilise la fraction exacte et l’inégalité stricte.

> [!PIEGE]
> Vérifier la valeur du quotient à la borne obtenue. Lorsqu’elle coïncide avec le seuil, le mot « supérieure » impose un crochet ouvert.

## Exercice 1 — Partie C — Étude sur un échantillon

**Rappel de cours.** Pour une loi binomiale de paramètres $n$ et $p$, la probabilité de zéro succès vaut $(1-p)^n$. Le logarithme népérien est strictement croissant sur les réels strictement positifs. Il transforme une puissance en produit.

### Q12

> [!INDICATION]
> Passer à l’événement contraire de « au moins un individu atteint ». Sa probabilité se calcule avec un seul terme de la loi binomiale.

> [!INDICATION]
> Isoler la puissance dans l’inéquation. Après avoir pris le logarithme, vérifier le signe du nombre par lequel diviser pour isoler $n$.

#### Solution

*Question unique de la partie C.* Avec le tirage assimilé à un tirage avec remise, $X$ compte les succès de $n$ essais indépendants de probabilité de succès $0{,}36$.

On note $E$ l’événement $\{X\geq 1\}$. Son contraire, $\{X=0\}$, exige $n$ échecs, de probabilité individuelle $0{,}64$.

$$
P(\overline E)=0{,}64^n
$$

$$
P(E)=1-0{,}64^n
$$

La condition $P(E)>0{,}99$ équivaut à

$$
0{,}64^n<0{,}01
$$

Par croissance stricte du logarithme,

$$
n\ln(0{,}64)<\ln(0{,}01)
$$

Le logarithme de $0{,}64$ est négatif. Diviser par ce nombre inverse donc le sens de l’inégalité.

$$
n>\frac{\ln(0{,}01)}{\ln(0{,}64)}
$$

$$
\frac{\ln(0{,}01)}{\ln(0{,}64)}\approx 10{,}319
$$

Pour $n=10$, la probabilité cherchée vaut environ $0{,}988$. Pour $n=11$, elle vaut environ $0{,}993$. **Il faut au moins 11 individus.**

> [!METHODE]
> Lorsqu’un seuil impose un entier minimal, contrôler les deux entiers de part et d’autre du seuil dans la condition initiale. Ici $0{,}64^n$ décroît avec $n$, si bien que la probabilité cherchée croît avec l’effectif.

## Exercice 2 — Partie A

**Rappel de cours.** Une suite géométrique de raison $q$ et de premier terme $v_0$ s’écrit $v_n=v_0q^n$. Pour une récurrence affine $u_{n+1}=qu_n+b$, retrancher une valeur $\ell$ telle que $\ell=q\ell+b$ fait disparaître le terme constant de la récurrence.

### Q13

> [!INDICATION]
> Écrire la relation de récurrence au rang $0$, puis au rang $1$ en réutilisant le terme que l’on vient de calculer.

#### Solution

*A.1.* Au rang $0$, on introduit $u_0=30$ dans la récurrence.

$$
u_1=\frac12\times 30+10
$$

$$
\boxed{u_1=25}
$$

Au rang $1$, on utilise la nouvelle valeur $u_1$.

$$
u_2=\frac12\times 25+10
$$

$$
\boxed{u_2=\frac{45}{2}}
$$

### Q14

> [!INDICATION]
> Partir de l’expression de $v_{n+1}$ et remplacer $u_{n+1}$ par la relation donnée au rang $n$.

> [!INDICATION]
> Factoriser de façon à retrouver l’expression de $v_n$ entre parenthèses.

#### Solution

*A.2.* Le nombre $20$ est la valeur que la récurrence affine laisse fixe puisqu’on a $20=\frac12\times20+10$. Pour tout $n\in\mathbb N$,

$$
v_{n+1}=u_{n+1}-20
$$

$$
v_{n+1}=\frac12u_n+10-20
$$

$$
v_{n+1}=\frac12(u_n-20)
$$

$$
v_{n+1}=\frac12v_n
$$

On multiplie chaque terme de $(v_n)$ par $\frac12$ pour obtenir le suivant. **La suite est géométrique de raison $\frac12$.**

### Q15

> [!INDICATION]
> Calculer le terme d’indice $0$ de $(v_n)$, puis appliquer la formule du terme général d’une suite géométrique.

#### Solution

*A.3.* La définition de $v_n$ donne

$$
v_0=30-20
$$

$$
v_0=10
$$

Pour atteindre le rang $n$ depuis le terme initial, on multiplie $n$ fois par la raison $\frac12$. Ainsi,

$$
\boxed{v_n=10\left(\frac12\right)^n}
$$

### Q16

> [!INDICATION]
> Isoler $u_n$ dans la définition de $v_n$ et utiliser l’expression obtenue en A.3.

#### Solution

*A.4.* La relation $v_n=u_n-20$ équivaut à $u_n=v_n+20$. En remplaçant $v_n$ par son terme général, on obtient

$$
\boxed{u_n=20+10\left(\frac12\right)^n}
$$

La formule est valable dès $n=0$, où elle redonne $u_0=30$.

### Q17

> [!INDICATION]
> Comparer la raison $\frac12$ à $1$ et utiliser le théorème sur la limite d’une suite géométrique.

#### Solution

*A.5.* Le nombre $\frac12$ appartient à $]0\,;\,1[$, d’où

$$
\lim_{n\to+\infty}\left(\frac12\right)^n=0
$$

Le produit par $10$ tend encore vers $0$. En ajoutant le terme constant,

$$
\boxed{\lim_{n\to+\infty}u_n=20}
$$

## Exercice 2 — Partie B

La récurrence est couplée à la suite $(u_n)$ puisque $w_{n+1}$ dépend de $u_n$. En Python, chaque affectation prend effet immédiatement. Dans la preuve par récurrence, on réutilise la formule de $u_n$ établie pour tous les rangs en partie A.

### Q18

> [!INDICATION]
> Quel indice faut-il prendre dans la relation définissant $w_{n+1}$ pour calculer $w_1$ ? Remplacer les deux termes de cet indice par leurs valeurs.

#### Solution

*B.1.* Avec $n=0$, la relation fait intervenir $w_0=45$ et $u_0=30$.

$$
w_1=\frac12w_0+\frac12u_0+7
$$

$$
w_1=\frac{45}{2}+\frac{30}{2}+7
$$

$$
\boxed{w_1=44{,}5}
$$

### Q19

> [!INDICATION]
> Suivre la première itération à la main. Quel terme de $(u_n)$ se trouve dans la variable `U` au moment où le code proposé calcule `W` ?

> [!INDICATION]
> Quelle instruction doit encore avoir accès à l’ancienne valeur de `U` ? Faire en sorte qu’elle s’exécute tant que cette valeur est disponible.

#### Solution

*B.2.* Dans le code proposé, au moment de calculer `W` à la première itération, `U` contient déjà $u_1=25$. Le calcul donne

$$
\frac{45}{2}+\frac{25}{2}+7=42
$$

La relation qui définit $w_1$ utilise $u_0=30$. **On intervertit les deux affectations dans la boucle**, pour calculer `W` tant que `U` contient encore le terme du rang précédent.

```python
def suite(n):
    U = 30
    W = 45
    for i in range(1, n + 1):
        W = W / 2 + U / 2 + 7
        U = U / 2 + 10
    return W
```

À l’entrée de l’itération $i$, `U` contient $u_{i-1}$ et `W` contient $w_{i-1}$. La première affectation calcule $w_i$ avec ces deux valeurs. La seconde calcule $u_i$ à partir de $u_{i-1}$.

Les deux variables représentent donc le rang $i$ à la fin du tour. La boucle réalise $n$ tours et la fonction renvoie $w_n$. Pour $n=0$, elle renvoie $45$ directement.

> [!METHODE]
> Sur une boucle de suites récurrentes, donner un sens précis aux variables au début et à la fin d’un tour. Tester ensuite le rang $0$ et le premier rang avec les valeurs calculées à la main.

### Q20

> [!INDICATION]
> Poser $q=\frac12$ et regrouper les termes en $q^n$ dans la formule proposée. Vérifier la propriété au rang $0$.

> [!INDICATION]
> Pour passer au rang suivant, remplacer $w_n$ par l’hypothèse de récurrence et $u_n$ par sa formule. Regrouper les constantes puis exprimer la puissance obtenue en fonction de $q^{n+1}$.

#### Solution

*B.3(a).* Posons $q=\frac12$. La formule à établir s’écrit $w_n=34+(10n+11)q^n$.

**Initialisation.** Au rang zéro, $q^0=1$. L’expression proposée vaut donc $34+11$, ce qui donne bien $w_0=45$.

**Hérédité.** Supposons que la formule soit vraie pour un entier naturel $n$. La partie A donne $u_n=20+10q^n$. En utilisant la relation de récurrence de $(w_n)$,

$$
w_{n+1}=\frac12\bigl(34+(10n+11)q^n\bigr)+\frac12\bigl(20+10q^n\bigr)+7
$$

Les constantes donnent $17+10+7$, soit $34$. On regroupe les termes en $q^n$.

$$
w_{n+1}=34+\frac{10n+11+10}{2}q^n
$$

Comme $\frac12q^n=q^{n+1}$,

$$
w_{n+1}=34+(10n+21)q^{n+1}
$$

Enfin $10n+21=10(n+1)+11$, ce qui donne exactement l’expression attendue au rang $n+1$.

**Conclusion.** Par récurrence, pour tout $n\in\mathbb N$,

$$
\boxed{w_n=10n\left(\frac12\right)^n+11\left(\frac12\right)^n+34}
$$

### Q21

> [!INDICATION]
> Utiliser les deux bornes de l’encadrement fourni pour le terme qui contient le facteur $n$. Traiter ensuite le terme géométrique seul.

#### Solution

*B.3(b).* L’encadrement fourni est valable à partir du rang $4$, ce qui suffit pour étudier la limite. Sa borne inférieure est $0$ et sa borne supérieure est $\frac{10}{n}$, qui tend vers $0$. Par le théorème des gendarmes,

$$
\lim_{n\to+\infty}10n\left(\frac12\right)^n=0
$$

La raison $\frac12$ appartient à $]0\,;\,1[$, donc

$$
\lim_{n\to+\infty}11\left(\frac12\right)^n=0
$$

La formule de B.3(a) donne alors **la convergence de $(w_n)$** et

$$
\boxed{\lim_{n\to+\infty}w_n=34}
$$

> [!PIEGE]
> Le terme $n\left(\frac12\right)^n$ combine un facteur qui croît et un facteur qui tend vers zéro. C’est l’encadrement qui justifie ici la limite du produit.

## Exercice 3 — Géométrie dans l’espace

**Rappel de cours.** Dans un repère orthonormé, le triplet $(a\,;\,b\,;\,c)$ donne un vecteur normal au plan d’équation $ax+by+cz+d=0$. Dans une représentation paramétrique d’une droite, les coefficients du paramètre donnent un vecteur directeur de la droite. En repère orthonormé, le produit scalaire se calcule en sommant les produits des coordonnées de même rang.

### Q22

> [!INDICATION]
> Comparer un vecteur directeur de $(d)$ à un vecteur normal à $P$.

> [!INDICATION]
> Utiliser la cote de $H$ pour trouver la valeur éventuelle de $t$ qui donne ce point sur $(d)$. Vérifier ensuite l’équation cartésienne de $P$.

#### Solution

*Affirmation 1.* Dans la représentation de $(d)$, le vecteur des coefficients de $t$ est

$$
\vec u=\begin{pmatrix}1/3\\1/2\\1\end{pmatrix}
$$

Un vecteur normal à $P$ est $\vec n=(2\,;\,3\,;\,6)$. On constate

$$
\vec u=\frac16\vec n
$$

Les deux vecteurs sont colinéaires. La droite $(d)$ est donc orthogonale au plan $P$ et le coupe en un seul point.

La cote $2$ de $H$ impose $t=6$. Pour ce paramètre, la représentation donne le point $(-6\,;\,2\,;\,2)$, c’est-à-dire $H$. Enfin,

$$
2(-6)+3\times 2+6\times 2-6=0
$$

Ainsi $H$ est aussi dans $P$, ce qui identifie le point d’intersection. **L’affirmation est vraie.**

### Q23

> [!INDICATION]
> Identifier le sommet de l’angle et former les deux vecteurs qui partent de ce sommet.

> [!INDICATION]
> Exprimer le cosinus de l’angle à l’aide du produit scalaire et des deux normes. Utiliser le mode degrés pour retrouver l’angle.

#### Solution

*Affirmation 2.* Le sommet de $\widehat{DCH}$ est $C$. Les vecteurs qui donnent les deux côtés de l’angle sont

$$
\overrightarrow{CD}=\begin{pmatrix}-3\\2\\0\end{pmatrix}
$$

$$
\overrightarrow{CH}=\begin{pmatrix}-9\\2\\2\end{pmatrix}
$$

Le produit scalaire et les normes s’obtiennent à partir des coordonnées.

$$
\overrightarrow{CD}\cdot\overrightarrow{CH}=(-3)(-9)+2\times 2+0\times 2
$$

$$
\overrightarrow{CD}\cdot\overrightarrow{CH}=31
$$

$$
\lVert\overrightarrow{CD}\rVert=\sqrt{13}
$$

$$
\lVert\overrightarrow{CH}\rVert=\sqrt{89}
$$

On divise le produit scalaire par le produit des deux normes.

$$
\cos\widehat{DCH}=\frac{31}{\sqrt{13}\sqrt{89}}
$$

En prenant l’arccosinus, on obtient environ $24{,}3045^\circ$, soit

$$
\boxed{\widehat{DCH}\approx 24{,}3^\circ}
$$

**L’affirmation est fausse.**

> [!PIEGE]
> Partir de $C$ pour les deux vecteurs. Si un seul vecteur est inversé, le cosinus change de signe et l’angle calculé devient supplémentaire de l’angle demandé.

### Q24

> [!INDICATION]
> Un point de l’intersection vérifie les deux équations. Chercher un multiple de l’une qui permette d’éliminer simultanément les termes en $x$ et en $z$ par soustraction.

> [!INDICATION]
> Après simplification du système, choisir une coordonnée libre comme paramètre et exprimer les deux autres en fonction d’elle.

#### Solution

*Affirmation 3.* On soustrait deux fois l’équation de $P'$ à celle de $P$. Les coefficients de $x$ et de $z$, ainsi que les termes constants, se compensent. L’équation restante est

$$
7y=0
$$

En remplaçant $y$ par $0$, l’équation de $P'$ devient

$$
x+3z=3
$$

Réciproquement, $y=0$ et $x+3z=3$ impliquent les deux équations initiales. Le système simplifié décrit donc exactement les points de $P\cap P'$. En posant $t=z$ pour $t\in\mathbb R$, on obtient

$$
\begin{pmatrix}x\\y\\z\end{pmatrix}=\begin{pmatrix}3\\0\\0\end{pmatrix}+t\begin{pmatrix}-3\\0\\1\end{pmatrix}
$$

Cette représentation est celle de la droite $\Delta$. **L’affirmation est vraie.**

### Q25

> [!INDICATION]
> Écrire un point quelconque $K$ de la droite $(CD)$ à l’aide d’un multiple de $\overrightarrow{CD}$ en partant de $C$.

> [!INDICATION]
> Pour que $K$ soit le projeté de $H$, imposer l’annulation du produit scalaire de $\overrightarrow{HK}$ avec un vecteur directeur de la droite. Utiliser les calculs de l’affirmation 2.

#### Solution

*Affirmation 4.* Soit $K$ un point de la droite $(CD)$. Pour un certain réel $s$,

$$
\overrightarrow{CK}=s\overrightarrow{CD}
$$

Il est le projeté orthogonal de $H$ lorsque $\overrightarrow{HK}$ est orthogonal à $\overrightarrow{CD}$. Par la relation de Chasles,

$$
\overrightarrow{HK}=s\overrightarrow{CD}-\overrightarrow{CH}
$$

$$
\overrightarrow{HK}\cdot\overrightarrow{CD}=s\lVert\overrightarrow{CD}\rVert^2-\overrightarrow{CH}\cdot\overrightarrow{CD}
$$

Les valeurs calculées pour l’angle donnent

$$
\overrightarrow{HK}\cdot\overrightarrow{CD}=13s-31
$$

Ce produit est nul exactement lorsque $s=\frac{31}{13}$. Les coordonnées du point correspondant s’obtiennent en ajoutant à celles de $C$ le vecteur $\frac{31}{13}(-3\,;\,2\,;\,0)$.

$$
\overrightarrow{OK}=\begin{pmatrix}3-93/13\\62/13\\0\end{pmatrix}
$$

$$
\overrightarrow{OK}=\begin{pmatrix}-54/13\\62/13\\0\end{pmatrix}
$$

On retrouve le point $J$. **L’affirmation est vraie.**

> [!METHODE]
> Pour vérifier directement un projeté donné, contrôler l’appartenance à la droite puis l’orthogonalité avec son vecteur directeur. La mise en équation avec un paramètre permet aussi de retrouver le projeté lorsque ses coordonnées sont inconnues.

## Exercice 4 — Partie A

La courbe représente la température en degrés Celsius en fonction du temps en minutes. La valeur initiale fixe l’ordonnée à l’origine. L’équation différentielle fournit ensuite une relation entre la fonction et sa dérivée.

### Q26

> [!INDICATION]
> Tracer l’horizontale passant par $A$. À quelle intersection avec la courbe correspond le mot « redescend » ?

#### Solution

*A.1.* Le point $A$ a pour coordonnées $(0\,;\,40)$. Il faut lire l’abscisse de la seconde intersection avec l’horizontale d’ordonnée $40$, sur la portion décroissante de la courbe. En reportant ce point sur l’axe des temps, on lit environ $3{,}8$ minutes.

**La température redescend à $40\ ^\circ\mathrm C$ au bout d’environ $3{,}8$ minutes.** L’étude de la partie B permet de préciser cette lecture par le calcul.

### Q27

> [!INDICATION]
> Remplacer $t$ par $0$ dans l’expression de $f$ et utiliser la valeur de l’exponentielle en zéro.

#### Solution

*A.2.* L’expression de $f$ donne

$$
f(0)=(a\times 0+b)\mathrm e^0
$$

Comme $\mathrm e^0=1$, on a $f(0)=b$. Avec la condition initiale $f(0)=40$, on obtient

$$
\boxed{b=40}
$$

### Q28

> [!INDICATION]
> Appliquer la formule de dérivation d’un produit à $(at+b)\mathrm e^{-t/2}$.

> [!INDICATION]
> Ajouter $\frac12f(t)$ à l’expression de $f'(t)$. Comparer la simplification obtenue au membre de droite de l’équation différentielle.

#### Solution

*A.3.* Pour dériver $\mathrm e^{-t/2}$, on multiplie l’exponentielle par la dérivée de son exposant, qui vaut $-\frac12$. La dérivée du facteur $at+b$ vaut $a$. La dérivation du produit donne

$$
f'(t)=a\mathrm e^{-t/2}-\frac12(at+b)\mathrm e^{-t/2}
$$

Le second terme de cette expression vaut $-\frac12 f(t)$. Ainsi

$$
f'(t)+\frac12 f(t)=a\mathrm e^{-t/2}
$$

L’équation différentielle impose alors

$$
a\mathrm e^{-t/2}=60\mathrm e^{-t/2}
$$

L’exponentielle est strictement positive. On divise par $\mathrm e^{-t/2}$ pour obtenir

$$
\boxed{a=60}
$$

## Exercice 4 — Partie B — Étude de la fonction f

**Rappel de cours.** Le signe de $f'$ sur un intervalle donne le sens de variation de $f$. Une fonction continue prend toutes les valeurs comprises entre les images des extrémités de l’intervalle. Si elle est strictement monotone sur cet intervalle, elle ne prend chacune de ces valeurs qu’une fois.

### Q29

> [!INDICATION]
> Dériver séparément les deux facteurs. Mettre ensuite en facteur l’exponentielle commune aux deux termes de la dérivée.

#### Solution

*B.1.* La dérivée de $60t+40$ vaut $60$. Celle de $\mathrm e^{-t/2}$ vaut $-\frac12\mathrm e^{-t/2}$. La formule de dérivation du produit donne

$$
f'(t)=60\mathrm e^{-t/2}-\frac12(60t+40)\mathrm e^{-t/2}
$$

$$
f'(t)=\left(60-\frac12(60t+40)\right)\mathrm e^{-t/2}
$$

$$
\boxed{f'(t)=(40-30t)\mathrm e^{-t/2}}
$$

### Q30

> [!INDICATION]
> Repérer le facteur qui détermine le signe de $f'(t)$, puis résoudre l’équation qui annule ce facteur.

> [!INDICATION]
> Dans le tableau, penser aux valeurs de $f$ aux deux extrémités et au point où la dérivée change de signe.

#### Solution

*B.2(a).* Le facteur $\mathrm e^{-t/2}$ est strictement positif. Le signe de $f'$ est donc celui de $40-30t$. Cette fonction affine décroissante s’annule en $\frac43$. Elle est positive à gauche de $\frac43$ et négative à droite.

La fonction $f$ est **strictement croissante** sur $\left[0\,;\,\frac43\right]$ et **strictement décroissante** sur $\left[\frac43\,;\,10\right]$.

On calcule les trois images qui figurent dans le tableau.

$$
f(0)=40
$$

$$
f\left(\frac43\right)=\left(60\times\frac43+40\right)\mathrm e^{-2/3}
$$

$$
f\left(\frac43\right)=120\mathrm e^{-2/3}
$$

$$
f(10)=640\mathrm e^{-5}
$$

```text
t        │ 0  │   │      4/3      │   │ 10
signe f′ │    │ + │       0       │ − │
f(t)     │ 40 │ ↗ │ 120 exp(−2/3) │ ↘ │ 640 exp(−5)
```

### Q31

> [!INDICATION]
> Traiter chacun des deux intervalles de variation. Sur le premier, comparer chaque image à celle de l’instant initial.

> [!INDICATION]
> Sur le second, comparer les images aux bornes à la valeur $40$. Identifier séparément ce qui garantit l’existence d’une solution et ce qui garantit son unicité.

#### Solution

*B.2(b).* À l’instant initial, $f(0)=40$. La stricte croissance sur $\left[0\,;\,\frac43\right]$ implique $f(t)>40$ pour tout $t\in\left]0\,;\,\frac43\right]$. En particulier, $f(\frac43)>40$.

Sur $\left[\frac43\,;\,10\right]$, la fonction est continue comme produit de fonctions continues. On a $f(10)=640\mathrm e^{-5}$, soit environ $4{,}31$, donc $f(10)<40$.

Le théorème des valeurs intermédiaires donne une solution de $f(t)=40$ entre $\frac43$ et $10$. La stricte décroissance garantit son unicité sur cet intervalle.

**L’équation admet donc une unique solution $\alpha$ dans $]0\,;\,10]$.**

### Q32

> [!INDICATION]
> Utiliser la calculatrice pour encadrer l’abscisse de la solution sur la branche décroissante. Chercher deux bornes assez proches pour décider de son arrondi au dixième.

#### Solution

*B.2(c).* Sur la branche décroissante, on calcule

$$
f(3{,}80)\approx 40{,}084
$$

$$
f(3{,}81)\approx 39{,}974
$$

La première image est au-dessus de $40$ et la seconde au-dessous. L’unique solution est donc encadrée par

$$
\alpha\in]3{,}80\,;\,3{,}81[
$$

Les deux bornes ont le même arrondi au dixième.

$$
\boxed{\alpha\approx 3{,}8\ \mathrm{min}}
$$

**Environ $3{,}8$ minutes après le début, la température de la réaction revient à sa valeur initiale de $40\ ^\circ\mathrm C$.**

### Q33

> [!INDICATION]
> Dans l’intégration par parties, dériver le facteur affine et chercher une primitive du facteur exponentiel.

> [!INDICATION]
> Vérifier cette primitive par dérivation, puis évaluer le crochet à la borne supérieure et à la borne inférieure avant de simplifier.

#### Solution

*B.3(a).* La formule d’intégration par parties est

$$
\int_a^b u(t)v'(t)\,\mathrm dt=[u(t)v(t)]_a^b-\int_a^b u'(t)v(t)\,\mathrm dt
$$

On prend $u(t)=60t+40$, dont la dérivée est $60$. On pose $v'(t)=\mathrm e^{-t/2}$ et on choisit $v(t)=-2\mathrm e^{-t/2}$.

Le coefficient $-2$ compense le facteur $-\frac12$ qui apparaît quand on dérive l’exponentielle. Sur $[0\,;\,4]$, on obtient

$$
\int_0^4 f(t)\,\mathrm dt=\left[-2(60t+40)\mathrm e^{-t/2}\right]_0^4+120\int_0^4 \mathrm e^{-t/2}\,\mathrm dt
$$

Le crochet se calcule par différence entre ses valeurs en $4$ et en $0$.

$$
\left[-2(60t+40)\mathrm e^{-t/2}\right]_0^4=-560\mathrm e^{-2}+80
$$

Le second terme se calcule avec la même primitive exponentielle.

$$
120\int_0^4 \mathrm e^{-t/2}\,\mathrm dt=120\left[-2\mathrm e^{-t/2}\right]_0^4
$$

$$
120\int_0^4 \mathrm e^{-t/2}\,\mathrm dt=240-240\mathrm e^{-2}
$$

Les termes constants donnent $320$ et les coefficients de $\mathrm e^{-2}$ donnent $-800$. Ainsi

$$
\boxed{\int_0^4 f(t)\,\mathrm dt=320-\frac{800}{\mathrm e^2}}
$$

> [!METHODE]
> Dans une intégration par parties avec un facteur affine et une exponentielle, dériver le facteur affine le rend constant. L’intégrale restante se calcule alors avec la primitive exponentielle déjà trouvée.

### Q34

> [!INDICATION]
> La valeur moyenne se déduit de l’intégrale précédente en la ramenant à une unité de temps. Quelle est la durée totale de l’intervalle ?

#### Solution

*B.3(b).* La durée est de $4$ minutes. On divise l’intégrale, exprimée en degrés Celsius multipliés par des minutes, par cette durée.

$$
\overline T=\frac{1}{4-0}\int_0^4 f(t)\,\mathrm dt
$$

$$
\overline T=\frac14\left(320-\frac{800}{\mathrm e^2}\right)
$$

$$
\overline T=80-\frac{200}{\mathrm e^2}
$$

La calculatrice donne environ $52{,}93\ ^\circ\mathrm C$. **La température moyenne au cours des quatre premières minutes est d’environ $53\ ^\circ\mathrm C$ au degré près.**

## Bilan

- En probabilités, s’entraîner à reconnaître l’événement placé en condition, puis à construire le quotient à partir de l’arbre. Pour « au moins un », commencer par calculer la probabilité de zéro succès.
- Pour une récurrence affine, chercher une valeur fixe et mesurer l’écart à cette valeur. Quand deux suites interviennent dans un programme, vérifier quels indices sont stockés avant et après chaque tour de boucle.
- En géométrie, choisir les vecteurs d’après la question. Un vecteur normal sert à reconnaître la direction orthogonale à un plan. Le produit scalaire permet de calculer un angle ou de caractériser un projeté.
- En analyse, pour établir l’existence d’une solution, vérifier la continuité sur l’intervalle et encadrer la valeur visée par les images des bornes. La stricte monotonie sur cet intervalle garantit l’unicité. Pour une valeur moyenne, revoir le calcul d’une intégrale définie et la division par la longueur de l’intervalle.
