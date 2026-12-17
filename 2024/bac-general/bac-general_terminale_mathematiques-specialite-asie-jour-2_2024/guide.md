# Bac général Terminale — Mathématiques (spécialité) — Asie jour 2 2024 · Corrigé guidé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | GPT-6.2 Sol | max · standard | non renseignée | — |
| Révision | GPT-6.3 Astra | ultra · standard | 15/12/2026 | [voir le diff](https://github.com/knoel99/corriges-concours/commit/3f74af933b597ebeb1c640e406b5571127ec203d#diff-4dbdf08a88641e8630cb47482931a2d038077689fa98d31f06eef81898af9d1c) |

## Présentation du sujet

L’épreuve dure 4 heures et compte quatre exercices indépendants, tous obligatoires. La calculatrice est autorisée dans les conditions de l’énoncé.

- L’exercice 1 (5,5 points) fait intervenir les limites usuelles du logarithme, la dérivation et les variations. L’étude d’une fonction auxiliaire prépare la recherche de la limite d’une suite définie par récurrence.
- L’exercice 2 (5,5 points) part d’un arbre de probabilités. La formule des probabilités totales fournit une récurrence, que l’on ramène à une suite géométrique pour étudier la limite et chercher un seuil par le calcul puis en Python.
- L’exercice 3 (4 points) est un vrai-faux à justifier. Les quatre affirmations mobilisent respectivement le théorème des gendarmes, les variations d’une dérivée, le dénombrement par complémentaire et la vérification d’une solution d’équation différentielle.
- L’exercice 4 (5 points) combine équation de plan, représentation paramétrique et produit scalaire. Il aboutit au rapport entre l’aire d’un triangle et celle de son projeté orthogonal.

Les dérivations de l’exercice 1, les premiers arbres de l’exercice 2 et la vérification d’appartenance au plan de l’exercice 4 se traitent rapidement. Dans les quatre heures, réserver du temps à la récurrence de l’exercice 1, au seuil de l’exercice 2 et à une relecture des justifications du vrai-faux.

## Exercice 1 — Partie A — Étude de la fonction $f$

Au voisinage de zéro, les croissances comparées donnent une limite pour $x\ln x$. En $+\infty$, elles permettent d’étudier le quotient $\frac{\ln x}{x}$. Pour étudier les variations d’une fonction dérivable, on examine le signe de sa dérivée sur les intervalles pertinents. Ce principe s’applique à $f'$ quand on dispose de $f''$.

### Q1

> [!INDICATION]
> À gauche, repérer le produit contenant le logarithme. À droite, chercher quel terme domine.

> [!INDICATION]
> Factoriser par $x^2$ pour faire apparaître un quotient dont on connaît la limite.

#### Solution

Quand $x$ tend vers zéro par valeurs positives, $x^2$ tend vers zéro. Il en est de même de $x\ln x$ par croissance comparée. Par différence,

$$
\boxed{\lim_{x\to 0^+}f(x)=0}
$$

Pour $x>0$, on écrit

$$
f(x)=x^2\left(1-\frac{\ln x}{x}\right)
$$

En $+\infty$, le quotient $\frac{\ln x}{x}$ tend vers $0$. Le facteur entre parenthèses tend donc vers $1$, tandis que $x^2$ tend vers $+\infty$. Par produit,

$$
\boxed{\lim_{x\to+\infty}f(x)=+\infty}
$$

> [!METHODE]
> Dans une différence de termes qui tendent vers l’infini, extraire le terme dominant. Ici, le second facteur tend vers un nombre strictement positif, ce qui fixe le signe de la limite du produit.

### Q2

> [!INDICATION]
> Dériver le produit $x\ln x$ en faisant apparaître les deux termes de la règle du produit.

#### Solution

Pour $x>0$, la dérivée de $x\ln x$ est $\ln x+1$ par la règle du produit. On obtient

$$
\boxed{f'(x)=2x-\ln x-1}
$$

### Q3

> [!INDICATION]
> Dériver l’expression trouvée pour $f'$ puis mettre au même dénominateur pour préparer l’étude du signe.

#### Solution

En dérivant $f'$ sur $]0\,;\,+\infty[$, on obtient $2-\frac1x$. La réduction au même dénominateur donne

$$
\boxed{f''(x)=\frac{2x-1}{x}}
$$

### Q4

> [!INDICATION]
> Quelle fonction faut-il étudier pour obtenir les variations de $f'$ ?

> [!INDICATION]
> Repérer où le numérateur de $f''(x)$ change de signe, puis évaluer $f'$ à cette abscisse.

#### Solution

Comme le dénominateur $x$ est positif, le signe de $f''(x)$ est celui de $2x-1$. Ainsi $f'$ décroît strictement jusqu’à $\frac12$, puis croît strictement.

À l’abscisse $\frac12$, les termes $2x$ et $-1$ se compensent. Comme $\ln(\frac12)=-\ln 2$, le minimum vaut

$$
\boxed{f'\left(\tfrac12\right)=\ln 2}
$$

$$
\begin{array}{c|ccccc}
x & 0 & & \tfrac12 & & +\infty \\
\hline
\text{Signe de } f''(x) & & - & 0 & + & \\
\hline
\text{Variations de } f' & & \searrow & \ln 2 & \nearrow &
\end{array}
$$

> [!PIEGE]
> Le tableau porte sur $f'$. La ligne de signe est donc celle de $f''$ et l’extremum est une valeur de $f'$. Pour calculer cette valeur, utiliser $\ln(1/a)=-\ln a$ pour $a>0$.

### Q5

> [!INDICATION]
> Comparer $f'(x)$ à son minimum pour tout $x$ du domaine, puis en déduire les variations de $f$.

#### Solution

Le minimum de $f'$ est $\ln 2$, strictement positif. Ainsi $f'(x)>0$ pour tout $x>0$. **La fonction $f$ est strictement croissante sur $]0\,;\,+\infty[$.**

## Exercice 1 — Partie B — Étude d’une fonction auxiliaire pour la résolution de l’équation $f(x)=x$

Le signe d’un quotient dont le dénominateur est strictement positif est celui de son numérateur. Une fois les variations établies, la valeur d’un minimum global permet de comparer toute image à ce minimum.

### Q1

> [!INDICATION]
> Mettre $g'(x)$ sous forme d’un quotient à dénominateur positif et étudier son numérateur.

#### Solution

Pour $x>0$,

$$
\boxed{g'(x)=\frac{x-1}{x}}
$$

Le signe de $g'(x)$ est celui de $x-1$. La fonction $g$ décroît strictement jusqu’à $1$, puis croît strictement. Son minimum est $g(1)=1$, car $\ln 1=0$.

$$
\begin{array}{c|ccccc}
x & 0 & & 1 & & +\infty \\
\hline
\text{Signe de } g'(x) & & - & 0 & + & \\
\hline
\text{Variations de } g & & \searrow & 1 & \nearrow &
\end{array}
$$

### Q2

> [!INDICATION]
> Mettre $x$ en facteur dans $f(x)$. Sur quel domaine peut-on diviser pour utiliser l’équation sur $g$ ?

#### Solution

Pour $x>0$, on a $f(x)=xg(x)$. On peut donc diviser l’équation $f(x)=x$ par $x$ et obtenir l’équation équivalente $g(x)=1$. D’après l’unicité admise dans l’énoncé, **la seule solution est $x=1$.**

> [!METHODE]
> Vérifier le domaine avant toute division par une expression variable. Ici, l’abscisse $0$ est exclue dès la définition de $f$.

## Exercice 1 — Partie C — Étude d’une suite récurrente

Une récurrence comporte une initialisation et un passage d’un rang au suivant. Pour une suite définie par $u_{n+1}=f(u_n)$, une fonction $f$ croissante conserve les comparaisons entre termes quand on l’applique à leurs deux membres.

### Q1

> [!INDICATION]
> La propriété compare deux termes successifs. Vérifier dès l’initialisation les comparaisons qui font intervenir $u_1$.

> [!INDICATION]
> Pour situer $u_1$ par rapport à $u_0$, factoriser leur différence et utiliser le minimum de $g$. Pour l’hérédité, appliquer $f$ aux comparaisons utiles.

#### Solution

On prouve par récurrence les trois inégalités demandées.

**Initialisation.** On a $u_0=\frac12$. D’après la factorisation $f(x)=xg(x)$ (partie B, Q2), on obtient

$$
u_1-u_0=u_0\bigl(g(u_0)-1\bigr)
$$

Ce produit est positif ou nul, car $u_0>0$ et $g(u_0)\ge 1$ (partie B, Q1).

De plus, $f$ est croissante et $u_0\le 1$, d’où $u_1\le f(1)$. Or $f(1)=1$. Les trois inégalités sont donc vérifiées au rang $0$.

**Hérédité.** Supposons les inégalités vraies au rang $n$. On a alors $\frac12\le u_{n+1}$ par transitivité. La croissance de $f$ appliquée à $u_n\le u_{n+1}$ donne

$$
u_{n+1}\le u_{n+2}
$$

Appliquée à $u_{n+1}\le1$, elle donne $u_{n+2}\le f(1)$, donc $u_{n+2}\le 1$. La propriété est vraie au rang suivant.

**Conclusion.** Les trois inégalités $\frac12\le u_n$, $u_n\le u_{n+1}$ et $u_{n+1}\le1$ sont vraies pour tout entier naturel.

> [!METHODE]
> Pour montrer qu’un segment est stable par une fonction croissante, encadrer l’image d’un point du segment par les images de ses extrémités. La comparaison des images de deux termes successifs donne ensuite la monotonie.

### Q2

> [!INDICATION]
> Relever dans la propriété démontrée le sens de variation et la borne qui permettent d’appliquer le théorème de convergence monotone.

#### Solution

La suite $(u_n)$ est croissante et majorée par $1$. Par le théorème de convergence monotone, **elle converge**.

### Q3

> [!INDICATION]
> Vérifier que la limite appartient au domaine étudié en partie B avant d’exploiter l’équation qu’elle vérifie.

#### Solution

La limite $l$ appartient à $[\frac12\,;\,1]$, par passage à la limite dans l’encadrement. Elle vérifie $f(l)=l$ d’après l’énoncé. La partie B donne l’unique solution positive de cette équation, donc

$$
\boxed{l=1}
$$

> [!PIEGE]
> L’équation de point fixe sert à identifier la limite une fois la convergence établie. Ici, la question précédente établit la convergence et l’encadrement garantit que le point fixe recherché est strictement positif.

## Exercice 2

Dans un arbre pondéré, les probabilités des branches issues d’un même nœud ont pour somme $1$. La probabilité d’un chemin est le produit des poids de ses branches. La formule des probabilités totales additionne les probabilités des chemins qui réalisent le même événement.

Pour une suite géométrique de raison $q$ et de premier terme $v_1$, le terme général s’écrit

$$
v_n=v_1q^{n-1}
$$

Ce terme tend vers $0$ quand $|q|<1$.

### Q1

> [!INDICATION]
> Quels sont les deux résultats complémentaires pour la deuxième partie, sachant que la première est gagnée ?

#### Solution

Après une victoire, perdre la partie suivante est le complémentaire de la gagner. Ainsi,

$$
P_{G_1}(D_2)=1-P_{G_1}(G_2)
$$

$$
\boxed{P_{G_1}(D_2)=0{,}3}
$$

### Q2

> [!INDICATION]
> Placer d’abord les probabilités de la première partie, puis utiliser les probabilités conditionnelles au deuxième niveau.

#### Solution

L’arbre complété est le suivant.

```text
Départ
├─ 0,5 → G₁
│  ├─ 0,7 → G₂
│  └─ 0,3 → D₂
└─ 0,5 → D₁
   ├─ 0,2 → G₂
   └─ 0,8 → D₂
```

> [!METHODE]
> Au deuxième niveau, lire chaque étiquette en commençant par « sachant que ». Le poids de la branche de $G_1$ vers $D_2$ est donc conditionné par une victoire à la première partie.

### Q3

> [!INDICATION]
> Repérer les chemins qui se terminent par $G_2$. Quel poids attribuer à chacun avant de les réunir ?

#### Solution

Les événements $G_1$ et $D_1$ forment une partition. D’après la formule des probabilités totales,

$$
g_2=P(G_1)P_{G_1}(G_2)+P(D_1)P_{D_1}(G_2)
$$

$$
g_2=0{,}5\times 0{,}7+0{,}5\times 0{,}2
$$

$$
\boxed{g_2=0{,}45}
$$

### Q4

> [!INDICATION]
> **a.** Partir des deux issues possibles au rang $n$. Parmi les poids, lesquels dépendent du rang ?

> [!INDICATION]
> **b.** Appliquer la formule des probabilités totales avec $G_n$ et $D_n$, puis développer.

#### Solution

**a.** L’arbre complété pour les parties $n$ et $n+1$ est le suivant.

```text
Départ
├─ g_n     → G_n
│  ├─ 0,7 → G_(n+1)
│  └─ 0,3 → D_(n+1)
└─ 1 - g_n → D_n
   ├─ 0,2 → G_(n+1)
   └─ 0,8 → D_(n+1)
```

**b.** Les événements $G_n$ et $D_n$ forment une partition. La formule des probabilités totales appliquée à $G_{n+1}$ donne

$$
g_{n+1}=0{,}7g_n+0{,}2(1-g_n)
$$

En développant,

$$
\boxed{g_{n+1}=0{,}5g_n+0{,}2}
$$

### Q5

> [!INDICATION]
> **a.** Exprimer $v_{n+1}$ à partir de la récurrence sur $g_n$ et chercher à y reconnaître $v_n$.

> [!INDICATION]
> **b.** Compter le nombre de multiplications par la raison à partir du premier rang, puis revenir de $v_n$ à $g_n$.

#### Solution

**a.** Pour tout entier $n\ge 1$, la relation précédente donne

$$
v_{n+1}=0{,}5g_n+0{,}2-0{,}4
$$

$$
v_{n+1}=0{,}5(g_n-0{,}4)
$$

Donc $v_{n+1}=0{,}5v_n$. De plus, $v_1$ est la différence entre $0{,}5$ et $0{,}4$.

**La suite $(v_n)$ est géométrique de premier terme $v_1=0{,}1$ et de raison $0{,}5$.**

**b.** Le terme général de la suite géométrique est

$$
v_n=0{,}1\times 0{,}5^{n-1}
$$

En revenant à $g_n=v_n+0{,}4$, on obtient

$$
\boxed{g_n=0{,}1\times 0{,}5^{n-1}+0{,}4}
$$

> [!METHODE]
> Pour une récurrence affine $a_{n+1}=qa_n+b$ avec $q\ne 1$, chercher le point fixe $L$. Il vérifie $L=qL+b$. En soustrayant cette égalité à la relation de récurrence, on obtient une suite géométrique de terme général $a_n-L$.

### Q6

> [!INDICATION]
> Soustraire deux termes consécutifs et mettre en facteur la puissance commune pour déterminer le signe.

#### Solution

Pour tout $n\ge 1$, on a

$$
g_{n+1}-g_n=0{,}1\times 0{,}5^{n-1}(0{,}5-1)
$$

Le produit est strictement négatif, donc **la suite $(g_n)$ est strictement décroissante**.

### Q7

> [!INDICATION]
> Isoler la puissance dans le terme général. Dans l’interprétation, préciser ce que représente le rang $n$ pour Léa.

#### Solution

Comme $0{,}5$ est strictement compris entre zéro et un, la puissance $0{,}5^{n-1}$ tend vers zéro. Ainsi,

$$
\boxed{\lim_{n\to+\infty}g_n=0{,}4}
$$

**Selon le modèle de Léa, la probabilité de gagner la $n$-ième partie se rapproche de $40\,\%$ lorsque $n$ augmente.**

### Q8

> [!INDICATION]
> Isoler la puissance avant de prendre le logarithme.

> [!INDICATION]
> Observer le signe du coefficient devant $n-1$ avant de diviser. Il reste à convertir la borne obtenue en un premier rang entier.

#### Solution

En remplaçant $g_n$ par son expression et en divisant par $0{,}1$, la condition demandée s’écrit

$$
0{,}5^{n-1}\le 0{,}01
$$

Le logarithme est strictement croissant, donc cette inégalité équivaut à

$$
(n-1)\ln(0{,}5)\le \ln(0{,}01)
$$

Comme $\ln(0{,}5)$ est négatif, la division inverse le sens de l’inégalité.

$$
n\ge 1+\frac{\ln(0{,}01)}{\ln(0{,}5)}
$$

Le membre de droite vaut environ $7{,}644$. **Le plus petit rang est donc $8$.**

> [!METHODE]
> On peut vérifier le rang exact en écrivant la condition sous la forme $2^{n-1}\ge100$. Les puissances consécutives $2^6=64$ et $2^7=128$ encadrent strictement $100$. Le rang $7$ échoue et le rang $8$ satisfait le seuil.

### Q9

> [!INDICATION]
> Faire avancer ensemble le rang et la probabilité mémorisée dans la variable g.

> [!INDICATION]
> Écrire la condition d’arrêt d’après l’énoncé. Le test de poursuite est sa négation, en tenant compte du cas d’égalité.

#### Solution

```python
def seuil(e):
    g = 0.5
    n = 1
    while g > 0.4 + e:
        g = 0.5 * g + 0.2
        n = n + 1
    return n
```

En calcul exact, la variable `g` contient $g_n$ à chaque test. La boucle s’arrête puisque $g_n$ tend vers $0{,}4$ et que $e>0$. Elle s’arrête au premier rang où $g_n\le 0{,}4+e$. Par décroissance, tous les termes suivants satisfont aussi cette inégalité.

En Python, les arrondis peuvent modifier le rang renvoyé pour de très petites valeurs de `e`.

> [!PIEGE]
> La condition de poursuite doit être stricte puisque l’égalité satisfait le seuil. Le test dès l’entrée dans la boucle permet aussi de renvoyer le rang $1$ si la probabilité initiale satisfait déjà la condition.

## Exercice 3

Chaque affirmation demande une justification. Un théorème avec ses hypothèses, un contre-exemple lu sur le graphique, un dénombrement ou une substitution dans une équation peuvent suffire selon le cas.

### Q1

> [!INDICATION]
> Chercher la limite de chaque borne. Dans le quotient, mettre en évidence la plus grande puissance de $n$.

#### Solution

Pour $n\ge 1$, on divise le numérateur et le dénominateur de la borne supérieure par $n^2$.

$$
\frac{3n^2+4n+7}{6n^2+1}=\frac{3+4/n+7/n^2}{6+1/n^2}
$$

Le quotient tend vers $\frac{3}{6}$, soit $\frac12$. Comme $u_n$ est encadré par $\frac12$ et ce quotient, le théorème des gendarmes donne

$$
\boxed{\lim_{n\to+\infty}u_n=\tfrac12}
$$

**L’affirmation 1 est vraie.**

### Q2

> [!INDICATION]
> Le graphique représente $h'$. Quelle propriété de cette fonction doit découler de la convexité de $h$ ?

> [!INDICATION]
> Sur l’intervalle demandé, comparer les ordonnées de deux points aux abscisses ordonnées. Quel sens de comparaison une dérivée croissante impose-t-elle ?

#### Solution

Une fonction dérivable convexe sur un intervalle a une dérivée croissante sur cet intervalle. Sur le graphique du sujet PDF (page 5), le point d’abscisse $1$ est plus haut que le point d’abscisse $3$. On a donc $h'(1)>h'(3)$, ce qui contredit la croissance de la dérivée sur $[-1\,;\,3]$. **L’affirmation 2 est fausse.**

> [!PIEGE]
> Comparer les ordonnées de la courbe dans l’ordre des abscisses pour étudier la convexité. La position de la courbe de $h'$ au-dessus ou au-dessous de l’axe renseigne sur le sens de variation de $h$.

### Q3

> [!INDICATION]
> Compter les suites de chiffres qui ne contiennent aucun zéro pour passer par le complémentaire. Distinguer ensuite le choix de la première lettre de celui de la seconde.

#### Solution

Le premier chiffre peut être $0$, comme les trois autres. Il y a $10^4$ suites de quatre chiffres, dont $9^4$ sans aucun zéro. Pour chaque suite de chiffres, il y a $3$ choix pour la première lettre et $2$ pour la seconde, qui doit être distincte. Le nombre $N$ de codes recherchés vaut donc

$$
N=(10^4-9^4)\times 3\times 2
$$

$$
\boxed{N=20\,634}
$$

**L’affirmation 3 est vraie.**

> [!METHODE]
> Le complémentaire remplace « au moins un zéro » par l’exigence de choisir un chiffre non nul à chacune des quatre places. Pour les lettres, les paires AB et BA donnent deux codes différents avec la même suite de chiffres.

### Q4

> [!INDICATION]
> Calculer la dérivée du produit et remplacer $y$ et $y'$ par les expressions correspondantes dans l’équation.

#### Solution

Pour $x>0$, la règle du produit donne $f'(x)=\ln x+1$. En remplaçant $f$ et $f'$,

$$
xf'(x)-f(x)=x(\ln x+1)-x\ln x
$$

Après simplification, $xf'(x)-f(x)=x$ pour tout $x>0$. **L’affirmation 4 est vraie.**

## Exercice 4 — Partie A

Dans un repère orthonormé, pour un plan d’équation $ax+by+cz+d=0$, un vecteur normal a pour coordonnées $(a\,;\,b\,;\,c)$. Deux vecteurs non nuls sont orthogonaux si et seulement si leur produit scalaire est nul.

### Q1

> [!INDICATION]
> Remplacer $x$, $y$ et $z$ par les coordonnées de chacun des points dans le membre de gauche de l’équation du plan.

#### Solution

Notons $F(x,y,z)$ l’expression $2x+2y-3z+1$. En substituant les coordonnées des trois points, on obtient

$$
F(1,0,1)=0
$$

$$
F(2,-1,1)=0
$$

$$
F(-4,-6,5)=-34
$$

**Les points $A$ et $B$ appartiennent au plan. Le point $C$ est hors du plan.**

### Q2

> [!INDICATION]
> Le projeté doit appartenir au plan. Pour contrôler la direction de projection, comparer le vecteur allant de $C$ à $C'$ à un vecteur normal.

#### Solution

En substituant les coordonnées de $C'$, on trouve $F(0,-2,-1)=0$. Le point $C'$ appartient donc à $(P)$. Un vecteur normal $\vec n$ au plan a pour coordonnées $(2\,;\,2\,;\,-3)$. Or

$$
\overrightarrow{CC'}=\begin{pmatrix}4\\4\\-6\end{pmatrix}
$$

$$
\overrightarrow{CC'}=2\vec n
$$

La droite $(CC')$ est perpendiculaire à $(P)$ et le rencontre en $C'$. **Le point $C'$ est le projeté orthogonal de $C$ sur $(P)$.**

> [!METHODE]
> Pour calculer un projeté dont on ignore les coordonnées, on peut paramétrer la droite passant par $C$ et dirigée par $\vec n$. La substitution de ces coordonnées dans l’équation du plan donne le paramètre du projeté.

### Q3

> [!INDICATION]
> Construire une direction à l’aide des deux points, puis ajouter un multiple de ce vecteur aux coordonnées de $A$.

#### Solution

La droite $(AB)$ passe par $A(1\,;\,0\,;\,1)$. Un vecteur directeur est $\overrightarrow{AB}$, de coordonnées $(1\,;\,-1\,;\,0)$. Une représentation paramétrique, avec $t$ réel, est

$$
\boxed{\begin{pmatrix}x\\y\\z\end{pmatrix}=\begin{pmatrix}1\\0\\1\end{pmatrix}+t\begin{pmatrix}1\\-1\\0\end{pmatrix}}
$$

### Q4

> [!INDICATION]
> Utiliser la représentation paramétrique pour écrire les coordonnées de $H$ à l’aide d’un seul réel.

> [!INDICATION]
> Calculer les coordonnées de $\overrightarrow{HC}$ avec ce paramètre, puis écrire l’équation qui traduit l’orthogonalité.

#### Solution

Puisque $H$ appartient à $(AB)$, on l’écrit $H(1+t\,;\,-t\,;\,1)$. Le vecteur $\overrightarrow{HC}$ a alors pour coordonnées $(-5-t\,;\,-6+t\,;\,4)$. Son produit scalaire avec $\overrightarrow{AB}$ est

$$
\overrightarrow{HC}\cdot\overrightarrow{AB}=(-5-t)-(-6+t)
$$

L’orthogonalité impose $1-2t=0$, donc $t=\frac12$. Ainsi,

$$
\boxed{H\left(\tfrac32\,;\,-\tfrac12\,;\,1\right)}
$$

> [!METHODE]
> Le paramètre trouvé se situe ici entre $0$ et $1$. Le point tombe donc sur le segment $[AB]$. La même équation de produit scalaire donne le pied sur la droite $(AB)$ quand le paramètre est extérieur à cet intervalle.

## Exercice 4 — Partie B

La norme d’un vecteur dans un repère orthonormé est la racine carrée de la somme des carrés de ses coordonnées. Pour l’aire d’un triangle, toute base doit être associée à la hauteur perpendiculaire à sa droite support.

### Q1

> [!INDICATION]
> Calculer d’abord le carré de la norme. Simplifier ensuite le radical en cherchant un facteur carré.

#### Solution

Dans le repère orthonormé, on additionne les carrés des trois coordonnées de $\overrightarrow{HC}$.

$$
\|\overrightarrow{HC}\|^2=2\left(\tfrac{11}{2}\right)^2+4^2
$$

$$
\|\overrightarrow{HC}\|^2=\frac{153}{2}
$$

Puisque $153=9\times 17$, on obtient

$$
\boxed{\|\overrightarrow{HC}\|=3\sqrt{\frac{17}{2}}}
$$

### Q2

> [!INDICATION]
> Choisir la base correspondant à la hauteur qui vient d’être calculée, puis calculer la longueur de cette base.

#### Solution

Le point $H$ est le pied de la hauteur issue de $C$ sur $(AB)$.

Les coordonnées de $\overrightarrow{AB}$ sont $(1\,;\,-1\,;\,0)$. La longueur $AB$ vaut donc $\sqrt{2}$. En prenant $[AB]$ comme base,

$$
S=\frac{AB\times HC}{2}
$$

$$
\boxed{S=\frac{3\sqrt{17}}{2}}
$$

## Exercice 4 — Partie C

Dans un triangle rectangle, le cosinus d’un angle aigu est le quotient de la longueur du côté adjacent par celle de l’hypoténuse. Sur un dessin en perspective, les incidences et l’orthogonalité se justifient à partir des données de l’énoncé.

### Q1

> [!INDICATION]
> Dans le triangle $HCC'$, utiliser la position de la droite de projection par rapport au plan contenant $H$ et $C'$.

> [!INDICATION]
> À partir du sommet de l’angle $\alpha$, repérer le côté adjacent et l’hypoténuse.

#### Solution

Comme $H$ et $C'$ appartiennent à $(P)$, la droite qui les relie est contenue dans ce plan. Elle est donc perpendiculaire à $(CC')$, la droite de projection. Le triangle $HCC'$ est rectangle en $C'$.

Pour l’angle $\alpha=\widehat{CHC'}$, le côté adjacent est $[HC']$ et l’hypoténuse est $[HC]$. Il vient

$$
\cos(\alpha)=\frac{HC'}{HC}
$$

En utilisant $HC'=\sqrt{\frac{17}{2}}$ et la longueur calculée en partie B,

$$
\boxed{\cos(\alpha)=\frac13}
$$

### Q2

> [!INDICATION]
> **a.** Décomposer le vecteur de $H$ à $C'$ en passant par $C$. Quelles orthogonalités peut-on utiliser ?

> [!INDICATION]
> **b.** Garder la même base qu’en partie B et choisir la hauteur en utilisant la perpendicularité démontrée.

> [!INDICATION]
> **c.** Former le rapport des aires avec les longueurs sous forme littérale. Après simplification, reconnaître un quotient du triangle rectangle.

#### Solution

**a.** Le vecteur $\overrightarrow{CC'}$ est orthogonal à $\overrightarrow{AB}$, puisque la droite $(AB)$ est contenue dans le plan de projection. Le vecteur $\overrightarrow{HC}$ est lui aussi orthogonal à $\overrightarrow{AB}$ par définition de $H$. Par la relation de Chasles,

$$
\overrightarrow{HC'}=\overrightarrow{HC}+\overrightarrow{CC'}
$$

Par distributivité, $\overrightarrow{AB}\cdot\overrightarrow{HC'}=0$. Les droites $(C'H)$ et $(AB)$ se coupent en $H$. **Elles sont perpendiculaires.**

**b.** Le triangle $ABC'$ a pour base $[AB]$ et pour hauteur associée $HC'$.

$$
S'=\frac{AB\times HC'}{2}
$$

En utilisant les longueurs $AB=\sqrt{2}$ et $HC'=\sqrt{\frac{17}{2}}$, on obtient

$$
\boxed{S'=\frac{\sqrt{17}}2}
$$

**c.** Les deux triangles ont la même base $[AB]$. Le rapport de leurs aires est donc le rapport $\frac{HC'}{HC}$ de leurs hauteurs, qui vaut $\cos(\alpha)$ d’après la Q1.

$$
\boxed{S'=S\cos(\alpha)}
$$

> [!METHODE]
> Conserver les aires sous la forme « demi-produit de la base et de la hauteur » jusqu’au calcul de leur rapport. Cela fait apparaître la relation géométrique indépendamment des coordonnées.

## Bilan

- Pour une suite récurrente définie par une fonction croissante, s’entraîner à prouver simultanément la stabilité d’un intervalle et la monotonie. Le théorème de convergence monotone s’applique avant la recherche du point fixe.
- Pour un modèle à deux issues, construire l’arbre au rang $n$ et au rang suivant, puis écrire les probabilités totales. Ici, on étudie l’écart entre $g_n$ et le point fixe de la récurrence. Refaire le calcul du seuil et vérifier le premier rang avec deux termes consécutifs.
- Pour exploiter une représentation de dérivée, distinguer ses variations, qui renseignent sur la convexité de la fonction, et son signe, qui renseigne sur la monotonie de la fonction.
- En géométrie, revoir le lien entre vecteur normal, produit scalaire et projection. Les questions sur le pied d’une hauteur et sur le rapport d’aires se réutilisent avec d’autres coordonnées.
