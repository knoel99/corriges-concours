# Bac général Terminale — Mathématiques (spécialité) — Amérique du Nord sujet 2, jour 2 2022 · Corrigé guidé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | GPT-6.2 Sol | max · standard | non renseignée | — |
| Révision | GPT-6.3 Astra | ultra · standard | 15/12/2026 | [voir le diff](https://github.com/knoel99/corriges-concours/commit/0ee227522bdef8b4104152e817ce2f371192d33e#diff-9cc8038b405a2ec213bf577463af0a6059b7038c9941658fb81d3be9c523241f) |

## Présentation du sujet

L’épreuve 22-MATJ2AN1 dure quatre heures. Le candidat choisit trois des quatre exercices, chacun sur 7 points. Le total est ramené sur 20. La calculatrice en mode examen et la calculatrice sans mémoire de type collège sont autorisées.

- **Exercice 1** — L’arbre de probabilités modélise le passage d’un matin au suivant. Il sert à établir une récurrence, à étudier la limite et à trouver le rang où un seuil est atteint.
- **Exercice 2** — La partie A établit le signe d’un polynôme. La partie B l’utilise pour étudier la convexité d’un profil défini à l’aide de l’exponentielle.
- **Exercice 3** — Le produit scalaire permet de calculer un angle, de vérifier un vecteur normal et de déterminer si deux rayons sont perpendiculaires.
- **Exercice 4** — Six questions à choix multiples mobilisent les règles du logarithme, la dérivation et les calculs binomiaux.

L’arbre des deux premiers matins, la dérivation du polynôme et les premiers calculs de coordonnées sont des entrées directes. Gardez du temps pour justifier le rang du seuil, les inflexions et la position sur le rail. En cas de blocage, lisez une indication et reprenez la recherche avant de consulter la solution.

## Exercice 1

Dans un arbre pondéré, les poids des branches qui partent d’un même nœud ont pour somme $1$. Le produit des poids d’un chemin donne la probabilité de l’intersection des événements rencontrés sur ce chemin. Pour calculer la probabilité d’un événement final, on additionne les probabilités des chemins distincts qui y aboutissent.

### Q1

> [!INDICATION]
> Traduisez la répartition du premier matin sur les branches qui partent de la racine. Repérez ensuite, à chaque nœud, la branche dont le poids se calcule par complément.

#### Solution

Le premier matin, les deux points ont chacun la moitié des vélos. Les branches qui mènent à $A_1$ et à $B_1$ ont donc pour poids $0{,}5$.

Depuis $A_1$, la probabilité de passer en B vaut $1-0{,}84$, soit $0{,}16$. Depuis $B_1$, la probabilité de passer en A vaut $1-0{,}76$, soit $0{,}24$.

```text
Départ
├── 0,5 → A_1
│   ├── 0,84 → A_2
│   └── 0,16 → B_2
└── 0,5 → B_1
    ├── 0,24 → A_2
    └── 0,76 → B_2
```

### Q2.a

> [!INDICATION]
> Repérez toutes les branches qui aboutissent à $A_2$ et remontez chacune jusqu’à la racine.

> [!INDICATION]
> Calculez la probabilité de chaque chemin en multipliant ses deux poids.

#### Solution

Les deux chemins vers $A_2$ correspondent aux événements incompatibles $A_1\cap A_2$ et $B_1\cap A_2$. On applique la formule des probabilités totales à la partition formée par les deux positions du premier matin.

$$
\begin{aligned}
a_2 &= \mathbb P(A_1)\mathbb P(A_2\mid A_1)+\mathbb P(B_1)\mathbb P(A_2\mid B_1) \\
    &= 0{,}5\times0{,}84+0{,}5\times0{,}24 \\
    &= 0{,}42+0{,}12 \\
    &= \boxed{0{,}54}.
\end{aligned}
$$

### Q2.b

> [!INDICATION]
> Repérez l’événement que l’on sait réalisé. Dans la formule de probabilité conditionnelle, placez sa probabilité au dénominateur.

#### Solution

Parmi les vélos présents en A le deuxième matin, on cherche la proportion qui se trouvait en B la veille. Au numérateur, on prend la probabilité du chemin passant par $B_1$ puis $A_2$. Au dénominateur, on additionne les probabilités des deux chemins qui aboutissent à $A_2$.

$$
\begin{aligned}
\mathbb P(B_1\mid A_2) &= \frac{\mathbb P(B_1\cap A_2)}{\mathbb P(A_2)} \\
                      &= \frac{\mathbb P(B_1)\mathbb P(A_2\mid B_1)}{a_2} \\
                      &= \frac{0{,}5\times0{,}24}{0{,}54} \\
                      &= \frac29 \\
                      &\approx \boxed{0{,}222}.
\end{aligned}
$$

> [!PIEGE]
> Dans une probabilité conditionnelle, l’événement placé à droite de la barre fixe la population de référence. Le poids $0{,}24$ de l’arbre suppose connu le lieu du premier matin.

### Q3.a

> [!INDICATION]
> Réutilisez les probabilités de transition du premier arbre. Au premier niveau, exprimez le poids vers $B_n$ à partir du poids vers $A_n$.

#### Solution

Les événements $A_n$ et $B_n$ sont complémentaires, donc $b_n=1-a_n$. Les poids du deuxième niveau gardent les valeurs de transition données par l’énoncé.

```text
Départ
├── a_n → A_n
│   ├── 0,84 → A_(n+1)
│   └── 0,16 → B_(n+1)
└── 1 − a_n → B_n
    ├── 0,24 → A_(n+1)
    └── 0,76 → B_(n+1)
```

### Q3.b

> [!INDICATION]
> Appliquez le calcul de Q2.a à l’arbre du rang $n$. Éliminez $b_n$ pour obtenir une expression qui dépend seulement de $a_n$.

#### Solution

Les deux chemins vers $A_{n+1}$ passent respectivement par $A_n$ et $B_n$. La formule des probabilités totales et la relation de complément donnent, pour tout entier $n\geqslant1$,

$$
\begin{aligned}
a_{n+1} &= \mathbb P(A_n)\mathbb P(A_{n+1}\mid A_n)+\mathbb P(B_n)\mathbb P(A_{n+1}\mid B_n) \\
        &= 0{,}84a_n+0{,}24b_n \\
        &= 0{,}84a_n+0{,}24(1-a_n) \\
        &= \boxed{0{,}6a_n+0{,}24}.
\end{aligned}
$$

### Q4

> [!INDICATION]
> Commencez la récurrence au rang du premier matin. Comparez le terme donné par l’énoncé et celui que donne la formule à établir.

> [!INDICATION]
> Pour l’hérédité, exprimez $a_{n+1}$ à l’aide de Q3.b, puis remplacez $a_n$ par l’expression de l’hypothèse de récurrence.

#### Solution

**Initialisation.** Le premier terme est $a_1=0{,}5$. Au rang $1$, la formule proposée donne

$$
0{,}6-0{,}1\times 0{,}6^0=0{,}5.
$$

**Hérédité.** Pour un entier $n\geqslant1$, supposons que $a_n=0{,}6-0{,}1\times 0{,}6^{n-1}$. D’après Q3.b,

$$
\begin{aligned}
a_{n+1} &= 0{,}6a_n+0{,}24 \\
        &= 0{,}6\left(0{,}6-0{,}1\times 0{,}6^{n-1}\right)+0{,}24 \\
        &= 0{,}36+0{,}24-0{,}1\times 0{,}6^n \\
        &= 0{,}6-0{,}1\times 0{,}6^n.
\end{aligned}
$$

L’exposant $n$ correspond bien à $(n+1)-1$. La propriété est donc héréditaire.

**Conclusion.** La récurrence donne, pour tout entier $n\geqslant1$,

$$
\boxed{a_n=0{,}6-0{,}1\times0{,}6^{n-1}}.
$$

### Q5

> [!INDICATION]
> Isolez dans l’expression de $a_n$ le terme qui dépend du rang. Utilisez le résultat de cours sur les puissances d’une raison comprise entre $0$ et $1$.

#### Solution

La raison $0{,}6$ appartient à $]0\,;1[$. La puissance $0{,}6^{n-1}$ tend donc vers zéro, d’où

$$
\boxed{\lim_{n\to+\infty}a_n=0{,}6}.
$$

Dans le modèle, **la probabilité que le vélo choisi au hasard se trouve en A le matin se rapproche de 60 %** lorsque le service fonctionne depuis longtemps.

### Q6

> [!INDICATION]
> Remplacez $a_n$ par la formule obtenue par récurrence. Isolez ensuite la puissance de $0{,}6$.

> [!INDICATION]
> Appliquez le logarithme aux deux membres positifs. Regardez le signe du coefficient de $n-1$ avant de diviser.

#### Solution

On cherche le plus petit entier $n\geqslant1$ pour lequel $a_n\geqslant0{,}599$. En transposant le terme contenant la puissance, on obtient

$$
0{,}1\times0{,}6^{n-1}\leqslant0{,}001.
$$

La division par $0{,}1$ donne $0{,}6^{n-1}\leqslant0{,}01$. Le logarithme est croissant sur $]0\,;+\infty[$, d’où

$$
(n-1)\ln(0{,}6)\leqslant\ln(0{,}01).
$$

Comme $\ln(0{,}6)$ est négatif, la division inverse le sens de l’inégalité. La condition est donc

$$
n-1\geqslant \frac{\ln(0{,}01)}{\ln(0{,}6)}.
$$

Le quotient vaut environ $9{,}015$. Le plus petit entier possible pour $n-1$ est donc $10$, ce qui donne $\boxed{n=11}$. **Dès le onzième matin**, la probabilité de présence du vélo en A est au moins égale à 59,9 %.

> [!PIEGE]
> Au dixième matin, on a exactement $a_{10}=0{,}5989922304$. L’arrondi au millième donne précisément $0{,}599$. Pour choisir le rang, comparez le seuil à la valeur avant arrondi.

## Exercice 2 — Partie A

Le signe d’une dérivée permet de déterminer le sens de variation de la fonction. Une fonction continue sur un intervalle prend toutes les valeurs intermédiaires entre deux de ses valeurs. Si elle est strictement monotone, chaque valeur est prise au plus une fois.

### Q1

> [!INDICATION]
> Dérivez le polynôme terme à terme. Pour étudier le signe du trinôme obtenu, essayez de l’écrire comme la somme d’un carré multiplié par un coefficient positif et d’une constante.

#### Solution

Le polynôme $p(x)=x^3-3x^2+5x+1$ est dérivable sur l’intervalle de l’énoncé. Sa dérivée s’écrit

$$
\begin{aligned}
p'(x) &= 3x^2-6x+5 \\
      &= 3(x^2-2x+1)+2 \\
      &= 3(x-1)^2+2.
\end{aligned}
$$

Le terme $3(x-1)^2$ est positif ou nul et la constante $2$ est strictement positive. La dérivée est donc strictement positive. **La fonction $p$ est strictement croissante sur $[-3\,;4]$.**

### Q2

> [!INDICATION]
> Comparez les images des deux bornes à zéro. Quel théorème permet d’en déduire qu’une valeur intermédiaire est atteinte ?

> [!INDICATION]
> Utilisez le sens de variation établi en Q1 pour compter le nombre de fois où cette valeur peut être atteinte.

#### Solution

Le polynôme $p$ est continu sur $[-3\,;4]$. Comme $p(-3)=-68$ et $p(4)=37$, le théorème des valeurs intermédiaires donne au moins une solution dans $]-3\,;4[$.

La croissance stricte de $p$ donne au plus une solution. **On obtient donc une unique racine $\alpha$.**

### Q3

> [!INDICATION]
> À la calculatrice, cherchez deux abscisses proches où $p$ prend des signes opposés. Resserrer l’intervalle jusqu’à ce que les deux bornes aient le même arrondi au dixième suffit pour conclure.

#### Solution

Les valeurs en $-0{,}2$ et en $-0{,}1$ sont de signes opposés. En affinant le balayage au centième, on trouve

$$
p(-0{,}18)=-0{,}003032.
$$

$$
p(-0{,}17)=0{,}058387.
$$

Comme $p$ est strictement croissante et s’annule en $\alpha$, ce dernier est compris entre $-0{,}18$ et $-0{,}17$. Les deux bornes s’arrondissent à $-0{,}2$. Au dixième près,

$$
\boxed{\alpha\approx -0{,}2}.
$$

### Q4

> [!INDICATION]
> Comparez $p(x)$ à $p(\alpha)$ selon que $x$ se trouve à gauche ou à droite de $\alpha$.

#### Solution

La croissance stricte de $p$ donne des valeurs inférieures à $p(\alpha)=0$ à gauche de la racine, et supérieures à droite.

| $x$ | $[-3\,;\alpha[$ | $\alpha$ | $]\alpha\,;4]$ |
| --- | --- | --- | --- |
| Signe de $p(x)$ | $-$ | $0$ | $+$ |

## Exercice 2 — Partie B

La dérivée première donne la pente de la tangente. Sur un intervalle où la dérivée seconde est positive, les pentes augmentent et la courbe est convexe. Quand la dérivée seconde est négative, les pentes diminuent et la courbe est concave. Une transition entre ces deux comportements donne un point d’inflexion.

### Q1.a

> [!INDICATION]
> Repérez le numérateur et le dénominateur. Utilisez la formule de dérivation d’un quotient, puis factorisez le numérateur de la dérivée.

#### Solution

Pour dériver $f$, posons $u(x)=\mathrm e^x$ et $v(x)=1+x^2$. On a $u'(x)=\mathrm e^x$ et $v'(x)=2x$.

Comme $v$ est strictement positif, on applique la formule $(u/v)'=(u'v-uv')/v^2$.

$$
\begin{aligned}
f'(x) &= \frac{\mathrm e^x(1+x^2)-2x\mathrm e^x}{(1+x^2)^2} \\
      &= \frac{\mathrm e^x(x^2-2x+1)}{(1+x^2)^2} \\
      &= \boxed{\frac{\mathrm e^x(x-1)^2}{(1+x^2)^2}}.
\end{aligned}
$$

### Q1.b

> [!INDICATION]
> Une tangente horizontale a une pente nulle. Évaluez le coefficient directeur de la tangente à l’abscisse demandée.

#### Solution

Le facteur $(x-1)^2$ donne $f'(1)=0$. La tangente est horizontale et passe par le point d’ordonnée $f(1)=\mathrm e/2$. Son équation est

$$
\boxed{y=\frac{\mathrm e}{2}}.
$$

### Q2.a

> [!INDICATION]
> Suivez la courbe de gauche à droite en imaginant la tangente qui se déplace. Repérez où sa pente semble passer d’une augmentation à une diminution, ou l’inverse.

#### Solution

De gauche à droite, la pente semble augmenter jusqu’aux environs de l’origine. Elle diminue ensuite à l’approche du replat, puis augmente après celui-ci. Ces observations suggèrent un passage de convexe à concave, puis un retour à la convexité.

**Le profil semble présenter les deux points d’inflexion requis pour que le toboggan assure de bonnes sensations.**

> [!PIEGE]
> Une tangente horizontale décrit la pente à une abscisse. Pour repérer une inflexion, comparez l’évolution de la pente de part et d’autre de cette abscisse.

### Q2.b

> [!INDICATION]
> Dans l’expression donnée de $f''$, repérez les facteurs strictement positifs. Combinez ensuite les signes des facteurs restants à l’aide de la partie A.

> [!INDICATION]
> Pour chaque zéro de $f''$, lisez le signe de la dérivée seconde à sa gauche puis à sa droite.

#### Solution

La dérivée seconde donnée dans le sujet est

$$
f''(x)=\frac{p(x)(x-1)\mathrm e^x}{(1+x^2)^3}.
$$

Les facteurs $\mathrm e^x$ et $(1+x^2)^3$ sont strictement positifs. On combine donc le signe de $p(x)$, connu d’après la partie A, avec celui de $x-1$. L’encadrement de $\alpha$ montre qu’il est inférieur à $1$.

| $x$ | $[-3\,;\alpha[$ | $\alpha$ | $]\alpha\,;1[$ | $1$ | $]1\,;4]$ |
| --- | --- | --- | --- | --- | --- |
| Signe de $p(x)$ | $-$ | $0$ | $+$ | $+$ | $+$ |
| Signe de $x-1$ | $-$ | $-$ | $-$ | $0$ | $+$ |
| Signe de $f''(x)$ | $+$ | $0$ | $-$ | $0$ | $+$ |

La courbe passe de convexe à concave à l’abscisse $\alpha$, puis de concave à convexe à l’abscisse $1$. **Le profil possède exactement deux points d’inflexion, donc le toboggan satisfait le critère des concepteurs.**

## Exercice 3

Dans un repère orthonormé, le carré de la norme d’un vecteur est la somme des carrés de ses coordonnées. Le produit scalaire se calcule en multipliant les coordonnées de même rang puis en additionnant les produits. Un vecteur non nul orthogonal à deux directions non colinéaires d’un plan est normal à ce plan.

### Q1.a

> [!INDICATION]
> Comparez les longueurs des deux côtés issus de $A$. Pour éviter les racines pendant le calcul, comparez d’abord leurs carrés.

#### Solution

On soustrait les coordonnées de $A$ à celles de $R$, puis à celles de $T$.

$$
\overrightarrow{AR}=\begin{pmatrix}0\\3\\2\end{pmatrix}.
$$

$$
\overrightarrow{AT}=\begin{pmatrix}-3\\0\\2\end{pmatrix}.
$$

Dans le repère orthonormé, en prenant le mètre comme unité de longueur,

$$
\begin{aligned}
AR^2 &= 0^2+3^2+2^2 \\
     &= 13,
\end{aligned}
$$

et

$$
\begin{aligned}
AT^2 &= (-3)^2+0^2+2^2 \\
     &= 13.
\end{aligned}
$$

Les deux côtés mesurent $\sqrt{13}\,\mathrm m$. **Le triangle $ART$ est isocèle en $A$.**

### Q1.b

> [!INDICATION]
> Utilisez les coordonnées des deux vecteurs calculées en Q1.a. Associez les premières coordonnées, les deuxièmes, puis les troisièmes.

#### Solution

Le repère est orthonormé, donc

$$
\begin{aligned}
\overrightarrow{AR}\cdot\overrightarrow{AT} &= 0\times(-3)+3\times 0+2\times 2 \\
                                           &= \boxed{4}.
\end{aligned}
$$

### Q1.c

> [!INDICATION]
> Exprimez le produit scalaire à l’aide des deux longueurs et du cosinus de l’angle en $A$. Utilisez ensuite la calculatrice en mode degrés.

#### Solution

La formule du produit scalaire appliquée aux deux côtés issus de $A$ donne

$$
\begin{aligned}
\cos\bigl(\widehat{RAT}\bigr) &= \frac{\overrightarrow{AR}\cdot\overrightarrow{AT}}{AR\times AT} \\
                             &= \frac{4}{\sqrt{13}\times\sqrt{13}} \\
                             &= \frac4{13}.
\end{aligned}
$$

L’angle géométrique appartient à $[0^\circ\,;180^\circ]$, où cette valeur du cosinus le détermine. On calcule $\arccos(4/13)$ en degrés. Au dixième de degré près, **$\widehat{RAT}\approx 72{,}1^\circ$**.

### Q2.a

> [!INDICATION]
> Réutilisez les deux directions issues de $A$. Vérifiez qu’elles sont non colinéaires, puis testez l’orthogonalité du vecteur donné avec chacune d’elles.

#### Solution

Tout multiple de $\overrightarrow{AR}$ a une première coordonnée nulle. Comme $\overrightarrow{AR}$ est non nul et que $\overrightarrow{AT}$ a pour première coordonnée $-3$, ces vecteurs sont non colinéaires.

On utilise $\vec n=\begin{pmatrix}2\\-2\\3\end{pmatrix}$.

$$
\begin{aligned}
\vec n\cdot\overrightarrow{AR} &= 2\times0+(-2)\times3+3\times2 \\
                               &= 0.
\end{aligned}
$$

$$
\begin{aligned}
\vec n\cdot\overrightarrow{AT} &= 2\times(-3)+(-2)\times0+3\times2 \\
                               &= 0.
\end{aligned}
$$

Le vecteur $\vec n$ est non nul et orthogonal à deux directions non colinéaires du plan. **C’est un vecteur normal à $(ART)$.**

### Q2.b

> [!INDICATION]
> Dans une équation cartésienne de plan, les coefficients de $x$, $y$ et $z$ sont les coordonnées d’un vecteur normal. Choisissez un point connu du plan pour déterminer le terme constant.

#### Solution

Avec le vecteur normal de Q2.a, le plan a une équation de la forme

$$
2x-2y+3z+d=0.
$$

Le point $A(6,0,2)$ appartient au plan. Ses coordonnées vérifient donc $2\times6-2\times0+3\times2+d=0$. On en déduit $d=-18$. Une équation cartésienne du plan $(ART)$ est

$$
\boxed{2x-2y+3z-18=0}.
$$

### Q3.a

> [!INDICATION]
> Cherchez un vecteur directeur de $\Delta$ à partir de la propriété d’orthogonalité. Écrivez ensuite le vecteur allant de $S$ à un point quelconque de la droite comme un multiple de ce vecteur.

#### Solution

La droite $\Delta$ passe par $S(3,\frac52,0)$ et est dirigée par $\vec n$, normal au plan. Un point $M$ lui appartient exactement quand $\overrightarrow{SM}=k\vec n$ pour un réel $k$.

L’identification des coordonnées donne le système de l’énoncé.

$$
\begin{cases}
x=3+2k \\
y=\dfrac52-2k \\
z=3k
\end{cases}
$$

### Q3.b

> [!INDICATION]
> Un point d’intersection vérifie le système de la droite et l’équation du plan. Remplacez $x$, $y$ et $z$ dans l’équation du plan par les expressions de Q3.a.

#### Solution

Le point de $\Delta$ correspondant à $k$ est dans $(ART)$ lorsque

$$
2(3+2k)-2\left(\frac52-2k\right)+3(3k)-18=0.
$$

Après réduction, l’équation $17k-17=0$ admet l’unique solution $k=1$. On reporte cette valeur dans la représentation de $\Delta$ pour obtenir l’intersection.

$$
\boxed{L\left(5,\frac12,3\right)}.
$$

### Q4.a

> [!INDICATION]
> Retrouvez les coordonnées de $D$, $E$ et $H$ dans le pavé, puis celles du milieu $K$. Comparez $\overrightarrow{DN}$ à $\overrightarrow{DK}$.

#### Solution

Les arêtes du pavé donnent $D(0,8,0)$, $E(0,0,4)$ et $H(0,8,4)$. Le milieu $K$ de $[EH]$ a donc pour coordonnées $(0,4,4)$.

$$
\overrightarrow{DK}=\begin{pmatrix}0\\-4\\4\end{pmatrix}.
$$

Pour le point proposé, on obtient en soustrayant les coordonnées de $D$

$$
\begin{aligned}
\overrightarrow{DN} &= \begin{pmatrix}0\\-4t\\4t\end{pmatrix} \\
                    &= t\overrightarrow{DK}.
\end{aligned}
$$

Les paramètres $0$ et $1$ donnent les deux extrémités. **Lorsque $t$ parcourt $[0\,;1]$, le point $N$ parcourt le segment $[DK]$.**

### Q4.b

> [!INDICATION]
> Donnez aux vecteurs des deux rayons la même origine $S$. Traduisez la perpendicularité avec un produit scalaire.

> [!INDICATION]
> Résolvez l’équation obtenue en $t$. Pensez à vérifier que sa solution correspond bien à un point du segment.

#### Solution

Avec les coordonnées de $S$ et de $L$, on obtient

$$
\overrightarrow{SL}=\begin{pmatrix}2\\-2\\3\end{pmatrix}.
$$

On exprime le second vecteur à l’aide de $t$. En particulier, son ordonnée s’obtient en soustrayant $5/2$ à $8-4t$.

$$
\overrightarrow{SN}=\begin{pmatrix}-3\\\frac{11}{2}-4t\\4t\end{pmatrix}.
$$

Ces vecteurs sont non nuls. Les segments sont perpendiculaires si et seulement si le produit scalaire des deux vecteurs est nul.

$$
\begin{aligned}
\overrightarrow{SL}\cdot\overrightarrow{SN} &= 2\times(-3)+(-2)\left(\frac{11}{2}-4t\right)+3\times4t \\
                                           &= 20t-17.
\end{aligned}
$$

L’équation $20t-17=0$ donne $t=\frac{17}{20}$. Ce réel appartient à $[0\,;1]$, donc le point est bien sur le rail. Son ordonnée est $8-4\times\frac{17}{20}$ et sa cote est $4\times\frac{17}{20}$. Les coordonnées exactes sont

$$
\boxed{N\left(0,\frac{23}{5},\frac{17}{5}\right)}.
$$

## Exercice 4

Une seule lettre est attendue pour chacune des six questions. Pour choisir, vérifiez le domaine des expressions logarithmiques et identifiez la variable aléatoire avant d’appliquer une formule de probabilité. Les trois dernières questions utilisent la même expérience de cinq tirages avec remise.

### Q1

> [!INDICATION]
> Repérez deux logarithmes dont les arguments sont inverses. Écrivez ensuite l’argument restant comme une puissance de $3$.

#### Solution

Les arguments des trois logarithmes sont positifs. La somme $\ln(9)+\ln(1/9)$ est le logarithme de leur produit $1$ et vaut donc zéro. Pour le terme restant, le quotient $\sqrt 3/3$ s’écrit $3^{-1/2}$. En appliquant la règle du logarithme d’une puissance, on obtient

$$
\begin{aligned}
a &= \ln(3^{-1/2}) \\
  &= -\frac12\ln(3).
\end{aligned}
$$

**Réponse d).**

### Q2

> [!INDICATION]
> Écrivez d’abord les conditions de positivité des arguments. Sur le domaine obtenu, regroupez la somme des logarithmes dans chaque membre.

> [!INDICATION]
> Après avoir résolu l’équation du second degré, vérifiez chaque racine dans le domaine de départ.

#### Solution

Les logarithmes $\ln x$ et $\ln(x-10)$ existent simultanément pour $x>10$. Sur cet intervalle, on peut écrire le membre de gauche sous la forme $\ln(x(x-10))$ et le membre de droite sous la forme $\ln(21)$. Le logarithme étant strictement croissant, l’égalité des logarithmes équivaut à celle de leurs arguments.

$$
x(x-10)=21.
$$

Après ajout de $25$ aux deux membres de l’équation développée, on a

$$
(x-5)^2=46.
$$

Les racines du trinôme sont $5-\sqrt{46}$ et $5+\sqrt{46}$. Comme $\sqrt{46}>5$, la première est négative et la seconde est supérieure à $10$. L’équation logarithmique a donc exactement une solution réelle, $5+\sqrt{46}$. **Réponse c).**

### Q3

> [!INDICATION]
> Dérivez le produit avec la formule $(uv)'=u'v+uv'$. Pour examiner la tangente proposée, calculez sa pente et l’ordonnée du point de contact.

#### Solution

Sur $]0\,;+\infty[$, on utilise la dérivée $1/x$ de $\ln x$. Pour $f(x)=x^2(-1+\ln x)$, on obtient

$$
\begin{aligned}
f'(x) &= 2x(-1+\ln x)+x^2\frac{1}{x} \\
      &= x(2\ln x-1).
\end{aligned}
$$

Comme $\sqrt{\mathrm e}=\mathrm e^{1/2}$, on a $\ln(\sqrt{\mathrm e})=\frac12$. La dérivée y est donc nulle. L’ordonnée du point de contact vaut

$$
\begin{aligned}
f(\sqrt{\mathrm e}) &= \mathrm e\left(-1+\frac12\right) \\
                    &= -\frac{\mathrm e}{2}.
\end{aligned}
$$

La tangente est la droite horizontale d’équation $y=-\mathrm e/2$. **Réponse d).**

### Q4

> [!INDICATION]
> Prenez « tirer un jeton jaune » pour succès. Identifiez les paramètres de la loi du nombre de succès et appliquez la formule à la valeur demandée.

#### Solution

On note $X$ le nombre de jetons jaunes en cinq tirages. Grâce à la remise, les tirages sont indépendants et la probabilité du succès reste constante.

$$
\begin{aligned}
p &= \frac{20}{20+30} \\
  &= 0{,}4.
\end{aligned}
$$

$X$ suit donc la loi binomiale $\mathcal B(5,0{,}4)$. Pour obtenir exactement deux jaunes, on choisit leurs deux positions parmi cinq, d’où le coefficient $\binom52$. Chaque ordre ainsi obtenu a deux succès et trois échecs.

$$
\begin{aligned}
\mathbb P(X=2) &= \binom52(0{,}4)^2(0{,}6)^3 \\
               &= 0{,}3456 \\
               &\approx 0{,}346.
\end{aligned}
$$

**Réponse b).**

### Q5

> [!INDICATION]
> Décrivez l’événement contraire de « au moins un jeton jaune ». Pour ce contraire, cherchez combien de couleurs différentes peuvent apparaître dans la série.

#### Solution

L’événement contraire est « aucun jeton jaune », donc les cinq tirages doivent donner un bleu. Un bleu a pour probabilité $30/50$, soit $0{,}6$. La remise permet de multiplier cinq fois ce même poids. En notant $X$ le nombre de jaunes en cinq tirages,

$$
\begin{aligned}
\mathbb P(X\geqslant1) &= 1-\mathbb P(X=0) \\
                      &= 1-(0{,}6)^5 \\
                      &= 0{,}92224 \\
                      &\approx 0{,}922.
\end{aligned}
$$

**Réponse d).**

### Q6

> [!INDICATION]
> La moyenne sur un grand nombre de répétitions est liée à l’espérance de la variable qui compte les jaunes. Rappelez la formule de l’espérance pour une loi binomiale.

#### Solution

Sur une série de cinq tirages avec remise, $X$ compte les succès de cinq épreuves de Bernoulli indépendantes, chacune de probabilité de succès $20/50$. On a ainsi $X\sim\mathcal B(5,0{,}4)$. L’espérance d’une loi binomiale de paramètres $n$ et $p$ est $np$.

$$
\begin{aligned}
\mathbb E(X) &= 5\times0{,}4 \\
             &= 2.
\end{aligned}
$$

Sur un grand nombre de séries indépendantes, le nombre moyen de jaunes par série se rapproche donc de $2$. **Réponse c).**

## Bilan

- **Probabilités et suites.** Dans un arbre, distinguez le poids d’une branche, la probabilité d’un chemin et la somme des probabilités des chemins menant à un même événement. Pour un seuil portant sur une puissance, contrôlez le signe du logarithme avant de diviser et comparez les valeurs avant arrondi.
- **Étude de fonction.** Pour une équation $p(x)=0$, associez le théorème des valeurs intermédiaires à la stricte monotonie. Pour une inflexion, examinez les signes de la dérivée seconde de part et d’autre de chaque zéro.
- **Géométrie dans l’espace.** Un même vecteur normal donne les coefficients de l’équation d’un plan et une direction de droite orthogonale. Pour une intersection, reportez la représentation paramétrique dans l’équation cartésienne. Pour un segment, contrôlez les bornes du paramètre.
- **Logarithmes et loi binomiale.** Commencez une équation logarithmique par l’étude du domaine. Avec des tirages indépendants, reliez le nombre de succès demandé à une probabilité ponctuelle, à l’événement complémentaire ou à l’espérance selon la question.
