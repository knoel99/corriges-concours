# Bac général Terminale — Mathématiques (spécialité) (septembre) 2021 · Corrigé guidé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | GPT-6.2 Sol | max · standard | non renseignée | — |
| Révision | GPT-6.3 Astra | ultra · standard | 15/12/2026 | [voir le diff](https://github.com/knoel99/corriges-concours/commit/ff1d16e23cf20148f01a503e4b14d2668d3af7b1#diff-e1ba9a7035534ecd1c79eacc46431165b01f9eef519ae1f85d0e6f5fe81c5b22) |

## Présentation du sujet

L’épreuve dure quatre heures. Les trois exercices communs totalisent 15 points. Sur la copie, indiquer et traiter une seule des deux options, qui vaut 5 points. Le corrigé couvre les deux options. Chaque repère Q1 à Q36 est suivi du numéro dans le sujet.

L’exercice 1 combine probabilités conditionnelles et loi binomiale. Le QCM de géométrie mobilise les vecteurs, les droites et les plans. Dans l’exercice 3, le tableau de signes relie l’étude de fonction au minimum d’une distance et au tracé sur l’annexe.

L’option A demande une récurrence et le calcul d’une limite commune. L’option B combine une équation logarithmique et un décompte de solutions à partir d’un tableau de variations.

Un découpage possible prévoit 40 minutes pour les probabilités, 35 pour le QCM, 70 pour l’exercice 3, 65 pour l’option et 30 pour la relecture. Prévoir le tracé au moment de l’exercice 3 et rendre l’annexe. En entraînement, ouvrir une indication en cas de blocage, puis réessayer avant de lire la solution.

## Exercice 1 — Commun à tous les candidats (4 points)

La première situation décrit le classement d’un seul courriel. Dans la seconde, la remise permet de répéter la même épreuve et d’étudier le nombre total de succès.

### Q1

**Question 1 du sujet**

> [!INDICATION]
> Séparer les résultats selon la nature du courriel. À chaque bifurcation, l’événement et son contraire forment deux branches dont les poids ont une somme égale à un.

#### Solution

On branche d’abord selon la nature du courriel, puis selon son classement. « non S » et « non I » désignent les événements contraires.

```text
Départ
├── 0,08 → S
│   ├── 0,9  → I
│   └── 0,1  → non I
└── 0,92 → non S
    ├── 0,01 → I
    └── 0,99 → non I
```

### Q2

**Question 2.a du sujet**

> [!INDICATION]
> Repérer le chemin qui passe par les deux événements de la question. Rappeler comment les poids des branches successives donnent la probabilité d’un chemin.

#### Solution

La probabilité de l’intersection est le produit des poids du chemin qui passe par $S$ puis par $I$.

$$
P(S\cap I)=P(S)P(I\mid S)
$$

$$
P(S\cap I)=0{,}08\times0{,}9
$$

$$
\boxed{P(S\cap I)=0{,}072}
$$

### Q3

**Question 2.b du sujet**

> [!INDICATION]
> Repérer toutes les feuilles qui correspondent au classement indésirable. Calculer les probabilités des chemins qui y conduisent et utiliser la formule des probabilités totales.

#### Solution

Les événements $S$ et $\overline S$ forment une partition. La formule des probabilités totales donne

$$
P(I)=P(S)P(I\mid S)+P(\overline S)P(I\mid\overline S)
$$

$$
P(I)=0{,}072+0{,}92\times0{,}01
$$

$$
\boxed{P(I)=0{,}0812}
$$

> [!METHODE]
> Dans un arbre pondéré, on multiplie les poids des branches pour calculer la probabilité d’un chemin. Lorsque des chemins distincts mènent au même événement, on additionne leurs probabilités.

### Q4

**Question 2.c du sujet**

> [!INDICATION]
> Placer à droite de la barre de conditionnement l’information déjà connue. Utiliser la définition de la probabilité conditionnelle et reprendre le résultat de la question précédente.

#### Solution

Puisque $P(I)$ est strictement positive, la définition de la probabilité conditionnelle donne

$$
P(S\mid I)=\frac{P(S\cap I)}{P(I)}
$$

$$
P(S\mid I)=\frac{0{,}072}{0{,}0812}
$$

$$
\boxed{P(S\mid I)\approx 0{,}89}
$$

> [!PIEGE]
> Dans $P(A\mid B)$, le dénominateur est $P(B)$. Ici la population de référence est celle des courriels déjà classés comme indésirables.

### Q5

**Question 3.a du sujet**

> [!INDICATION]
> Identifier le succès d’un tirage et le nombre de répétitions. Examiner ce que la remise permet d’affirmer sur l’indépendance des essais et leur probabilité de succès.

#### Solution

Le modèle avec remise donne 50 épreuves de Bernoulli indépendantes de même probabilité de succès $0{,}08$, le succès étant d’obtenir un spam. Comme $Z$ compte les succès, **$Z$ suit la loi binomiale de paramètres $50$ et $0{,}08$.**

### Q6

**Question 3.b du sujet**

> [!INDICATION]
> Traduire « au moins deux » en décrivant les valeurs possibles du compteur. Chercher un événement contraire qui comporte moins de valeurs à traiter.

> [!INDICATION]
> Pour chaque valeur retenue, appliquer la formule binomiale. Vérifier quel exposant correspond au nombre de succès et quel exposant correspond au nombre d’échecs.

#### Solution

L’événement contraire d’« obtenir au moins deux spams » est « obtenir zéro ou un spam ». Si $p_0$ et $p_1$ désignent respectivement les probabilités d’obtenir zéro et un spam, la loi binomiale donne

$$
p_0=0{,}92^{50}
$$

$$
p_1=50\times0{,}08\times0{,}92^{49}
$$

La probabilité demandée est $1-p_0-p_1$. Au centième, elle vaut **$0{,}92$**.

> [!METHODE]
> Dans une loi binomiale de paramètres $n$ et $p$, la probabilité de $k$ succès s’écrit $\binom{n}{k}p^k(1-p)^{n-k}$. Le coefficient $\binom{n}{k}$ compte les choix des positions des succès parmi les répétitions.

## Exercice 2 — Commun à tous les candidats (5 points)

Sur la copie du QCM, écrire le numéro et la lettre de chaque réponse choisie. Pour contrôler ces choix, tester le passage par un point, calculer un vecteur directeur ou identifier un vecteur normal selon la question.

### Q7

**Question 1 du sujet**

> [!INDICATION]
> Pour une proposition, déterminer $t$ à partir de la première coordonnée. Vérifier les deux autres coordonnées avec la même valeur du paramètre.

#### Solution

Pour $t=-2$, la représentation paramétrique de $\Delta$ donne

$$
(1+2(-2)\,;-2+(-2)\,;4-(-2))=(-3\,;-4\,;6)
$$

Le point $N$ appartient à $\Delta$. **Réponse B.**

### Q8

**Question 2 du sujet**

> [!INDICATION]
> Un déplacement se calcule coordonnée par coordonnée. Soustraire les coordonnées du point de départ à celles du point d’arrivée.

#### Solution

On soustrait les coordonnées de $A$ à celles de $B$, dans l’ordre des axes.

$$
\overrightarrow{AB}=\begin{pmatrix}2-1\\1-0\\0-2\end{pmatrix}
$$

$$
\boxed{\overrightarrow{AB}=\begin{pmatrix}1\\1\\-2\end{pmatrix}}
$$

**Réponse C.**

### Q9

**Question 3 du sujet**

> [!INDICATION]
> Une droite s’obtient à partir d’un point de départ et d’un vecteur directeur non nul. On peut aussi tester si deux points distincts de la droite appartiennent à la représentation proposée.

#### Solution

La représentation paramétrique proposée en B donne $B$ pour $t=0$. Elle donne $A$ pour $t=1$. Son vecteur directeur est $\overrightarrow{BA}$. Elle représente donc la droite $(AB)$. **Réponse B.**

> [!METHODE]
> On peut prendre n’importe quel point d’une droite comme point de départ. Tout multiple non nul d’un vecteur directeur donne aussi la même droite, puisque le paramètre peut prendre toutes les valeurs réelles.

### Q10

**Question 4 du sujet**

> [!INDICATION]
> Relever un vecteur directeur de $\Delta$. Utiliser l’orthogonalité demandée pour en déduire son rôle par rapport au plan.

> [!INDICATION]
> Les coefficients de $x$, $y$ et $z$ dans une équation cartésienne donnent un vecteur normal. Imposer ensuite le passage par $C$ pour déterminer le terme constant.

#### Solution

Un vecteur directeur de $\Delta$ a pour coordonnées $(2\,;1\,;-1)$. Il est normal au plan recherché, qui admet donc une équation de la forme $2x+y-z+d=0$. En remplaçant les coordonnées par celles de $C$, on obtient

$$
2\times0+1-2+d=0
$$

Ainsi, $d$ vaut $1$.

$$
\boxed{2x+y-z+1=0}
$$

**Réponse B.**

### Q11

**Question 5 du sujet**

> [!INDICATION]
> Utiliser la relation de Chasles pour réécrire $\overrightarrow{AD}$ à partir des déplacements issus de $O$. Regrouper ensuite les termes pour faire apparaître $\overrightarrow{AB}$ et $\overrightarrow{AC}$.

#### Solution

Par la relation de Chasles et la définition de $D$,

$$
\overrightarrow{AD}=\overrightarrow{OD}-\overrightarrow{OA}
$$

$$
\overrightarrow{AD}=2\overrightarrow{OA}-\overrightarrow{OB}-\overrightarrow{OC}
$$

$$
\overrightarrow{AD}=-\overrightarrow{AB}-\overrightarrow{AC}
$$

Le vecteur $\overrightarrow{AD}$ est une combinaison linéaire de $\overrightarrow{AB}$ et $\overrightarrow{AC}$. Les trois vecteurs sont coplanaires. **Réponse A.**

> [!METHODE]
> Pour établir que trois vecteurs sont coplanaires, il suffit d’en écrire un comme combinaison linéaire des deux autres. Ici, la relation de Chasles donne aux trois déplacements la même origine $A$.

## Exercice 3 — Partie I (exercice commun, 6 points)

Le tableau de variations donne accès à l’unique zéro de $f$. La comparaison à ce zéro fournira ensuite un signe valable sur tout $\mathbb R$.

### Q12

**Question 1 du sujet**

> [!INDICATION]
> Suivre séparément $x$ et $-2x$ quand $x$ tend vers chaque extrémité. Appliquer les limites de l’exponentielle, puis prendre en compte le signe placé devant cette fonction.

#### Solution

Quand $x$ tend vers $-\infty$, les termes $x$ et $-\mathrm e^{-2x}$ tendent tous deux vers $-\infty$.

$$
\boxed{\lim_{x\to-\infty}f(x)=-\infty}
$$

Quand $x$ tend vers $+\infty$, le terme $-\mathrm e^{-2x}$ tend vers zéro.

$$
\boxed{\lim_{x\to+\infty}f(x)=+\infty}
$$

### Q13

**Question 2 du sujet**

> [!INDICATION]
> Pour dériver le terme exponentiel, faire apparaître le facteur issu de l’exposant et conserver le signe devant l’exponentielle. Utiliser le signe de la dérivée pour dresser le tableau.

#### Solution

La fonction $f$ est dérivable sur $\mathbb R$ et, pour tout réel $x$,

$$
f'(x)=1+2\mathrm e^{-2x}
$$

L’exponentielle est strictement positive. La dérivée est donc strictement positive et **$f$ est strictement croissante sur $\mathbb R$**.

$$
\begin{array}{c|ccc}
x & -\infty & & +\infty \\
\hline
f'(x) & & + & \\
\hline
f(x) & -\infty & \nearrow & +\infty
\end{array}
$$

> [!PIEGE]
> La dérivée de $-\mathrm e^{ax}$ comporte le coefficient $-a$. Écrire le produit des deux facteurs de signe évite une erreur lorsque $a$ est négatif.

### Q14

**Question 3 du sujet**

> [!INDICATION]
> Séparer les arguments d’existence et d’unicité. Pour l’existence, chercher deux réels dont les images par $f$ ont des signes opposés.

> [!INDICATION]
> Une fois la solution unique établie, tester des abscisses décimales voisines. Un changement de signe permet d’encadrer la racine et de justifier l’arrondi.

#### Solution

La fonction $f$ est continue sur $\mathbb R$. Elle vérifie $f(0)=-1$. De plus, $f(1)=1-\mathrm e^{-2}$ est strictement positif.

Le théorème des valeurs intermédiaires assure l’existence d’une solution $\alpha$ dans $]0\,;1[$. La stricte croissance de $f$ assure son unicité sur $\mathbb R$.

À la calculatrice, $f(0{,}426)$ est négatif et $f(0{,}427)$ est positif. Par croissance,

$$
\alpha\in]0{,}426\,;0{,}427[
$$

$$
\boxed{\alpha\approx0{,}43}
$$

> [!METHODE]
> Le théorème des valeurs intermédiaires assure qu’une fonction continue prend toutes les valeurs comprises entre ses images aux bornes d’un intervalle fermé. Pour garantir l’unicité sur le domaine entier, établir la stricte monotonie sur tout ce domaine.

### Q15

**Question 4 du sujet**

> [!INDICATION]
> Comparer l’image de $x$ à celle de $\alpha$ à l’aide du sens de variation. Distinguer les abscisses situées avant et après $\alpha$.

#### Solution

Comme $f$ est strictement croissante et s’annule en $\alpha$, comparer $x$ à $\alpha$ donne le signe de $f(x)$.

$$
\begin{array}{c|ccccc}
x & -\infty & & \alpha & & +\infty \\
\hline
\text{Signe de }f(x) & & - & 0 & + &
\end{array}
$$

## Exercice 3 — Partie II

Le paramètre $t$ désigne l’abscisse du point mobile sur la courbe de $g$. La distance à l’origine est une fonction de $t$. On peut donc exploiter les outils de dérivation, puis reporter le résultat dans le repère de l’annexe.

### Q16

**Question 1.a du sujet**

> [!INDICATION]
> Vérifier le signe de l’expression sous le radical avant de dériver. Identifier la fonction intérieure et la fonction extérieure.

> [!INDICATION]
> Pour dériver une racine carrée composée, multiplier la dérivée de la racine évaluée en l’expression intérieure par la dérivée de cette expression. Simplifier ensuite le facteur commun au numérateur et au dénominateur.

#### Solution

Posons $r(t)=t^2+\mathrm e^{-2t}$. Cette fonction est dérivable et strictement positive sur $\mathbb R$. Ainsi $h=\sqrt r$ est dérivable sur $\mathbb R$, avec

$$
h'(t)=\frac{r'(t)}{2\sqrt{r(t)}}
$$

$$
r'(t)=2t-2\mathrm e^{-2t}
$$

Comme le numérateur $r'(t)$ vaut $2f(t)$, on obtient, pour tout réel $t$,

$$
\boxed{h'(t)=\frac{f(t)}{\sqrt{t^2+\mathrm e^{-2t}}}}
$$

### Q17

**Question 1.b du sujet**

> [!INDICATION]
> Déduire le signe de $h'$ en réutilisant celui de $f$. Lire les variations de la distance de part et d’autre de son point critique.

> [!INDICATION]
> Une fois l’abscisse du minimum déterminée, obtenir l’ordonnée en utilisant la courbe de $g$. Sur l’annexe, utiliser les deux courbes pour placer le point à la verticale de l’abscisse obtenue.

#### Solution

Le dénominateur de $h'(t)$ est strictement positif. D’après le signe de $f$, la distance $h$ décroît strictement sur $]-\infty\,;\alpha]$. Elle croît strictement sur $[\alpha\,;+\infty[$.

Son minimum est atteint uniquement pour $t=\alpha$, au point **$A(\alpha\,;\mathrm e^{-\alpha})$** de la courbe $\mathcal C$.

Sur l’annexe, repérer le point où $\Gamma$ coupe l’axe des abscisses. À la verticale de ce point, placer $A$ sur la courbe $\mathcal C$. Son abscisse est proche de $0{,}43$ et son ordonnée de $0{,}65$.

> [!METHODE]
> Pour déduire le signe d’une dérivée écrite comme quotient, étudier d’abord le signe de son dénominateur sur tout le domaine. Dans cet exercice, sa positivité permet de réutiliser directement le tableau de signes de la partie I.

### Q18

**Question 2.a du sujet**

> [!INDICATION]
> Le coefficient directeur d’une tangente à un graphe est la valeur de la dérivée à l’abscisse du point de contact.

#### Solution

Le coefficient directeur de la tangente à la courbe de $g$ en $A$ est $g'(\alpha)$. Comme $g'(x)=-\mathrm e^{-x}$, on a

$$
\boxed{m_T=-\mathrm e^{-\alpha}}
$$

### Q19

**Question 2.b du sujet**

> [!INDICATION]
> Former le produit des deux coefficients directeurs. Pour simplifier l’expression obtenue, utiliser l’équation vérifiée par $\alpha$ dans la partie I.

> [!INDICATION]
> Pour dessiner la tangente, écrire son équation à partir du point de contact et du coefficient directeur. Chercher ensuite un second point facile à placer, par exemple sur un axe.

#### Solution

Puisque $f(\alpha)=0$, on a

$$
\mathrm e^{-2\alpha}=\alpha
$$

Comme $\alpha$ est strictement positif, $(OA)$ a bien le coefficient directeur $\mathrm e^{-\alpha}/\alpha$. Le produit des coefficients directeurs vaut

$$
m_{(OA)}m_T=-\frac{\mathrm e^{-2\alpha}}{\alpha}
$$

$$
m_{(OA)}m_T=-1
$$

Le repère étant orthonormé, **$(OA)$ et $T$ sont perpendiculaires.**

Sur l’annexe, tracer $(OA)$ en joignant $O$ à $A$. La tangente $T$ a pour équation

$$
y=\mathrm e^{-\alpha}(1+\alpha-x)
$$

Pour la tracer, joindre $A$ au point $(1+\alpha\,;0)$ de l’axe des abscisses, d’abscisse proche de $1{,}43$.

> [!METHODE]
> Pour une fonction $g$ dérivable en $a$, l’équation de la tangente est $y=g(a)+g'(a)(x-a)$. Pour obtenir un deuxième point, choisir une abscisse différente de $a$ et calculer l’ordonnée. Si $g'(a)\ne 0$, on peut aussi partir d’une ordonnée différente de $g(a)$.

## Exercice A — Au choix (5 points)

L’écart entre les suites aide à étudier leur ordre et leurs variations. La convergence demande ensuite un argument de minoration. Les informations réunies en fin d’exercice permettront de calculer la limite commune.

### Q20

**Question 1 du sujet**

> [!INDICATION]
> Appliquer les deux formules de récurrence au rang zéro. Utiliser dans les deux calculs les termes donnés à ce rang.

#### Solution

En appliquant les relations de récurrence au rang zéro, on obtient

$$
u_1=\frac{3\times16+2\times5}{5}
$$

$$
\boxed{u_1=11{,}6}
$$

$$
v_1=\frac{16+5}{2}
$$

$$
\boxed{v_1=10{,}5}
$$

### Q21

**Question 2.a du sujet**

> [!INDICATION]
> Soustraire les deux expressions au rang $n+1$ et réduire au même dénominateur. Chercher un facteur commun qui permet de reconnaître la différence au rang $n$.

#### Solution

Pour tout entier naturel $n$,

$$
w_{n+1}=\frac{3u_n+2v_n}{5}-\frac{u_n+v_n}{2}
$$

La réduction au dénominateur $10$ donne

$$
w_{n+1}=\frac{u_n-v_n}{10}
$$

Donc $w_{n+1}=0{,}1w_n$. La suite $(w_n)$ est géométrique de raison $0{,}1$ et de premier terme $w_0=16-5$, soit $11$. Pour tout entier naturel $n$,

$$
\boxed{w_n=11(0{,}1)^n}
$$

> [!METHODE]
> Pour une suite géométrique qui commence au rang zéro, l’exposant compte les multiplications par la raison. Substituer zéro à l’indice dans la formule explicite permet de vérifier le premier terme.

### Q22

**Question 2.b du sujet**

> [!INDICATION]
> Pour le signe, examiner le premier terme et les puissances de la raison. Pour la limite, situer la raison par rapport à zéro et à un.

#### Solution

Le coefficient $11$ et toutes les puissances de $0{,}1$ sont strictement positifs. Comme la raison appartient à $]0\,;1[$, ces puissances tendent vers zéro.

$$
\boxed{w_n>0}
$$

$$
\boxed{\lim_{n\to+\infty}w_n=0}
$$

### Q23

**Question 3.a du sujet**

> [!INDICATION]
> Remplacer $u_{n+1}$ par son expression. Mettre la différence au même dénominateur et factoriser pour reconnaître $w_n$.

#### Solution

Pour tout entier naturel $n$,

$$
u_{n+1}-u_n=\frac{3u_n+2v_n}{5}-u_n
$$

$$
u_{n+1}-u_n=\frac{-2(u_n-v_n)}5
$$

$$
\boxed{u_{n+1}-u_n=-0{,}4w_n}
$$

### Q24

**Question 3.b du sujet**

> [!INDICATION]
> Relier le signe de la différence de deux termes consécutifs à l’ordre entre ces termes. Utiliser le signe de $w_n$ établi plus haut.

#### Solution

Comme $w_n$ est strictement positif à tout rang, $-0{,}4w_n$ est strictement négatif. Il en résulte que **la suite $(u_n)$ est strictement décroissante**.

### Q25

**Question 3.c du sujet**

> [!INDICATION]
> Vérifier la propriété au rang zéro, puis la supposer vraie à un rang $n$. Dans la formule de $u_{n+1}$, exploiter la minoration de $v_n$ donnée dans le sujet et le signe des coefficients.

> [!INDICATION]
> Une fois la minoration obtenue à tout rang, la combiner avec le sens de variation au moyen du théorème de convergence des suites monotones.

#### Solution

Montrons par récurrence que $u_n\geq5$ pour tout entier naturel $n$. Au rang zéro, $u_0$ vaut $16$, donc $u_0\geq5$.

Supposons que $u_n\geq5$ à un rang $n$. Le sujet donne $v_n\geq5$. Les coefficients de $u_n$ et $v_n$ dans la formule de $u_{n+1}$ sont positifs. Ainsi,

$$
u_{n+1}\geq\frac{3\times5+2\times5}{5}
$$

Le membre de droite vaut $5$. La propriété est donc héréditaire. Par récurrence, **$u_n\geq5$ pour tout $n$**.

La suite $(u_n)$ étant décroissante et minorée par $5$, **elle converge vers une limite finie $\ell$**.

> [!METHODE]
> La récurrence établit une borne valable à tout rang. Le théorème des suites monotones assure ensuite qu’une suite décroissante et minorée converge vers un réel.

### Q26

**Question 4.a du sujet**

> [!INDICATION]
> Utiliser la règle de passage à la limite dans la différence de deux suites convergentes. Comparer avec la limite déjà calculée pour la suite auxiliaire.

#### Solution

La suite $(u_n)$ converge vers $\ell$. Le sujet admet que $(v_n)$ converge vers $\ell'$.

La suite $(w_n)$, leur différence, converge donc vers $\ell-\ell'$. Or sa limite est zéro. Par unicité de la limite, $\ell-\ell'=0$, ce qui donne

$$
\boxed{\ell=\ell'}
$$

### Q27

**Question 4.b du sujet**

> [!INDICATION]
> Remplacer les termes d’indice $n+1$ dans $c_{n+1}$. Regrouper les coefficients de $u_n$ et de $v_n$, puis utiliser les valeurs initiales.

#### Solution

Pour tout entier naturel $n$, la définition de $c_{n+1}$ et les relations de récurrence donnent

$$
c_{n+1}=5\times\frac{3u_n+2v_n}{5}+4\times\frac{u_n+v_n}{2}
$$

$$
c_{n+1}=5u_n+4v_n
$$

Ainsi $c_{n+1}=c_n$. Le premier terme $c_0$ vaut $5\times16+4\times5$, soit $100$. La suite $(c_n)$ est constante et, pour tout entier naturel $n$,

$$
\boxed{c_n=100}
$$

### Q28

**Question 4.c du sujet**

> [!INDICATION]
> Passer à la limite dans la relation constante. Utiliser le lien entre les deux limites pour obtenir une équation à une seule inconnue.

#### Solution

On passe à la limite dans l’égalité $5u_n+4v_n=100$.

$$
5\ell+4\ell'=100
$$

Comme $\ell'=\ell$, on obtient

$$
9\ell=100
$$

La valeur commune de $\ell$ et $\ell'$ est **$\dfrac{100}{9}$**.

> [!METHODE]
> L’écart fournit une relation entre les deux limites. La combinaison constante en fournit une deuxième, dont les coefficients permettent de déterminer la valeur commune.

## Exercice B — Partie I (exercice au choix, 5 points)

L’abscisse du zéro se calcule à partir du logarithme. Le graphique de la page 6 permet de lire les signes sur les portions visibles de chaque côté de ce zéro.

### Q29

**Question 1 du sujet**

> [!INDICATION]
> Sur le domaine, déterminer quelle partie de la fraction peut s’annuler. Isoler ensuite le logarithme et utiliser sa fonction réciproque.

#### Solution

Sur $]0\,;+\infty[$, le dénominateur $x$ est strictement positif. L’équation $f(x)=0$ équivaut donc à

$$
2\ln(x)-1=0
$$

$$
\ln(x)=\frac12
$$

La fonction exponentielle est la réciproque du logarithme. Il y a ainsi une unique solution.

$$
\boxed{\alpha=\mathrm e^{1/2}}
$$

$$
\boxed{\alpha\approx1{,}65}
$$

### Q30

**Question 2 du sujet**

> [!INDICATION]
> Lire la position de la courbe par rapport à l’axe horizontal. Associer son intersection avec cet axe à l’abscisse trouvée par le calcul.

#### Solution

Sur la figure, la courbe coupe l’axe des abscisses à l’abscisse $\alpha$. Sur la portion représentée, elle est sous l’axe à gauche de $\alpha$ et au-dessus à droite. Sur tout le domaine, cette lecture est confirmée par le signe du numérateur $2\ln(x)-1$, strictement croissant et nul en $\alpha$, puisque le dénominateur $x$ est positif.

$$
\begin{array}{c|ccccc}
x & 0 & & \alpha & & +\infty \\
\hline
\text{Signe de }f(x) & & - & 0 & + &
\end{array}
$$

## Exercice B — Partie II

Le signe de $f$ sert désormais à étudier les variations de $g$. Les limites aux bornes du domaine complètent le tableau et permettent de compter les intersections de la courbe de $g$ avec une droite horizontale.

### Q31

**Question 1.a du sujet**

> [!INDICATION]
> Utiliser la limite du logarithme à droite de zéro. Étudier séparément le carré du logarithme et l’opposé du logarithme.

#### Solution

Quand $x$ tend vers zéro par valeurs positives, $\ln(x)$ tend vers $-\infty$. Les deux termes $\bigl(\ln(x)\bigr)^2$ et $-\ln(x)$ tendent donc vers $+\infty$.

$$
\boxed{\lim_{x\to0^+}g(x)=+\infty}
$$

### Q32

**Question 1.b du sujet**

> [!INDICATION]
> Les limites prises terme à terme donnent une forme indéterminée. Chercher une écriture sous forme de produit dont chaque facteur a une limite simple.

#### Solution

Pour $x>0$,

$$
g(x)=\ln(x)\bigl(\ln(x)-1\bigr)
$$

Quand $x$ tend vers $+\infty$, chacun des facteurs tend vers $+\infty$.

$$
\boxed{\lim_{x\to+\infty}g(x)=+\infty}
$$

> [!PIEGE]
> Une différence de deux termes qui tendent vers $+\infty$ est une forme indéterminée. Transformer l’expression, ici par factorisation, permet d’appliquer une règle de calcul sur les limites.

### Q33

**Question 2 du sujet**

> [!INDICATION]
> Décomposer $g$ en un carré de fonction et un terme logarithmique. Dériver les deux termes, puis mettre le résultat au même dénominateur.

#### Solution

La fonction logarithme est dérivable sur $]0\,;+\infty[$, de dérivée $x\mapsto 1/x$. Par dérivation du carré et de la différence, on obtient, pour tout $x>0$,

$$
g'(x)=2\ln(x)\times\frac1x-\frac1x
$$

$$
g'(x)=\frac{2\ln(x)-1}{x}
$$

$$
\boxed{g'(x)=f(x)}
$$

### Q34

**Question 3 du sujet**

> [!INDICATION]
> Reprendre le tableau de signes de la partie I. Pour calculer l’ordonnée de l’extremum, utiliser la valeur exacte du logarithme au point où la dérivée s’annule.

#### Solution

Le signe de $g'$ est celui de $f$. Ainsi, $g$ est strictement décroissante jusqu’à $\alpha$, puis strictement croissante. Comme $\ln(\alpha)=1/2$,

$$
g(\alpha)=\left(\frac12\right)^2-\frac12
$$

Le minimum est atteint en $\alpha=\mathrm e^{1/2}$ et vaut **$-\dfrac14$**.

$$
\begin{array}{c|ccccc}
x & 0^+ & & \alpha & & +\infty \\
\hline
g'(x) & & - & 0 & + & \\
\hline
g(x) & +\infty & \searrow & -\dfrac14 & \nearrow & +\infty
\end{array}
$$

### Q35

**Question 4 du sujet**

> [!INDICATION]
> Partager le domaine à l’abscisse où $g$ atteint son minimum. Imaginer les intersections de la droite horizontale d’ordonnée $m$ avec chacun des deux arcs de la courbe.

> [!INDICATION]
> Sur chaque intervalle, appliquer le théorème des valeurs intermédiaires entre des points dont les images encadrent $m$. Mobiliser la stricte monotonie pour prouver l’unicité.

#### Solution

Soit $m>-1/4$. La limite de $g$ en zéro par valeurs positives est $+\infty$. On peut donc choisir $a$ dans $]0\,;\alpha[$ avec $g(a)>m$.

La limite en $+\infty$ permet de même de choisir $b>\alpha$ avec $g(b)>m$. Comme $g(\alpha)<m$, la continuité et le théorème des valeurs intermédiaires donnent une solution dans $]a\,;\alpha[$ et une dans $]\alpha\,;b[$.

La stricte monotonie de $g$ sur chacun des intervalles $]0\,;\alpha]$ et $[\alpha\,;+\infty[$ assure l’unicité sur chacun d’eux. Ainsi, **l’équation $g(x)=m$ admet exactement deux solutions**.

> [!METHODE]
> Pour appliquer le théorème des valeurs intermédiaires, prendre des bornes finies dans le domaine. Les limites à ses extrémités garantissent l’existence de points où la fonction dépasse le niveau choisi.

### Q36

**Question 5 du sujet**

> [!INDICATION]
> Chercher un facteur commun. Appliquer le théorème du produit nul, puis résoudre les équations logarithmiques obtenues.

#### Solution

On utilise la factorisation $g(x)=\ln(x)(\ln(x)-1)$. Le produit est nul si et seulement si $\ln(x)=0$ ou $\ln(x)=1$. En appliquant l’exponentielle, on obtient l’ensemble des solutions

$$
\boxed{\mathcal S=\{1,\mathrm e\}}
$$

## Bilan

- Pour les **probabilités**, lire les intersections le long des chemins et les probabilités totales en réunissant les chemins qui aboutissent à l’événement. Revoir la définition du conditionnement et le calcul par événement contraire sur une loi binomiale.
- En **géométrie dans l’espace**, savoir passer de deux points à un vecteur directeur, d’une représentation paramétrique à un test d’appartenance et d’un vecteur normal à une équation de plan. Vérifier une coordonnée ou une équation par substitution.
- Pour une **distance minimale**, repérer le paramètre qui décrit les points de la courbe, puis étudier le signe de la dérivée de la distance. Pour la construction sur l’annexe, placer le point à partir de ses coordonnées et obtenir la tangente à partir de son équation.
- Pour des **suites couplées**, rechercher une différence qui simplifie la récurrence et établir séparément la convergence. Une relation constante peut ensuite fournir l’équation qui manque pour identifier les limites.
- Pour **compter les solutions** d’une équation de niveau, associer à chaque intervalle de stricte monotonie l’ensemble des valeurs atteintes. La continuité règle l’existence et la stricte monotonie règle l’unicité sur chaque intervalle.
