# Bac général Terminale — Mathématiques (spécialité) (mars) — La Réunion sujet 1, jour 1 2023 · Corrigé guidé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | GPT-6.2 Sol | max · standard | non renseignée | — |
| Révision | GPT-6.3 Astra | ultra · standard | 15/12/2026 | [voir le diff](https://github.com/knoel99/corriges-concours/commit/c37806c408f28da408921c58e0c5ad6746f68724#diff-36e46cd6366a4a83b785776bf33daf92a9b15b337b54ef9ae42b3daef9c825e4) |

## Présentation du sujet

L’épreuve dure quatre heures. Une calculatrice avec mode examen actif ou une calculatrice sans mémoire de type collège est autorisée. Les quatre exercices sont indépendants et valent chacun 5 points.

- **Exercice 1.** Le premier et le second appel sont modélisés par un arbre pondéré. Une loi binomiale sert ensuite à calculer la probabilité d’un nombre d’achats et à déterminer une taille minimale d’échantillon.
- **Exercice 2.** Les limites et la dérivée donnent les variations de $f$. Le signe de $f$ permet d’étudier une primitive. La concavité fournit une inégalité sur le logarithme.
- **Exercice 3.** Un QCM porte sur les premiers termes d’une suite, une suite auxiliaire et une boucle Python. Une récurrence fournit ensuite un encadrement qui donne deux limites.
- **Exercice 4.** Le repère du cube permet de calculer des coordonnées, de déterminer un plan et un projeté orthogonal, puis de calculer le volume d’un tétraèdre.

L’arbre, le QCM et les premières coordonnées se traitent rapidement. Réservez du temps aux justifications de l’unicité du zéro, de la récurrence et du choix de la hauteur du tétraèdre. Un repère de 50 minutes par exercice laisse environ 40 minutes pour reprendre les questions difficiles et relire. Pour vous entraîner, cherchez chaque question, ouvrez une indication en cas de blocage, puis réessayez avant de lire la solution.

## Exercice 1 — Partie A

**Rappel de cours.** Les poids des branches partant d’un même nœud ont pour somme 1. La probabilité d’un chemin est le produit de ses poids. Pour calculer la probabilité d’un événement qui apparaît à plusieurs feuilles, on additionne les probabilités des chemins disjoints qui y conduisent.

### Q1

> [!INDICATION]
> Repérez la condition qui déclenche le second appel. Complétez ensuite les branches encore inconnues en utilisant la somme des poids à chaque nœud.

#### Solution

Le premier appel est décroché avec probabilité $1-0{,}6$, soit $0{,}4$. Sur la branche $D_1$, la probabilité de refus vaut $1-0{,}3$, soit $0{,}7$.

Le second appel suit la branche $\overline{D_1}$. Sur cette branche, la probabilité de décrocher est $1-0{,}3$, soit $0{,}7$. Une fois ce second appel décroché, la probabilité de refus vaut $1-0{,}2$, soit $0{,}8$. Voici l’arbre complété.

```text
Départ
├── D₁ (0,4)
│   ├── A (0,3)
│   └── non A (0,7)
└── non D₁ (0,6)
    ├── D₂ (0,7)
    │   ├── A (0,2)
    │   └── non A (0,8)
    └── non D₂ (0,3)
```

La branche finale « non $D_2$ » correspond à l’arrêt des appels sans achat.

### Q2

> [!INDICATION]
> Partez des feuilles marquées $A$ et remontez vers la racine pour repérer quelles conditions doivent être réunies dans chaque cas.

> [!INDICATION]
> Multipliez les poids à l’intérieur de chaque chemin, puis réunissez les cas d’achat par addition.

#### Solution

Un achat peut suivre un premier appel décroché. Il peut aussi suivre un premier appel sans réponse puis un second appel décroché. On obtient ainsi les deux événements disjoints $D_1\cap A$ et $\overline{D_1}\cap D_2\cap A$.

$$
P(D_1\cap A)=0{,}4\times 0{,}3.
$$

$$
P(\overline{D_1}\cap D_2\cap A)=0{,}6\times 0{,}7\times 0{,}2.
$$

On additionne ces probabilités.

$$
\begin{aligned}
P(A)&=P(D_1\cap A)+P(\overline{D_1}\cap D_2\cap A)\\
&=0{,}120+0{,}084
\end{aligned}
$$

$$
\boxed{P(A)=0{,}204}
$$

### Q3

> [!INDICATION]
> Identifiez l’événement déjà réalisé dans la phrase « On sait que la personne a acheté ». C’est sa probabilité qui sert de dénominateur.

#### Solution

On se restreint aux personnes qui ont acheté. Parmi ces personnes, on cherche celles qui ont décroché au premier appel. Comme $P(A)>0$, la définition de la probabilité conditionnelle donne

$$
\begin{aligned}
P_A(D_1)&=\frac{P(A\cap D_1)}{P(A)}\\
&=\frac{0{,}120}{0{,}204}
\end{aligned}
$$

$$
\boxed{P_A(D_1)=\frac{10}{17}}
$$

Cela correspond à environ $58{,}8\,\%$ des acheteurs.

> [!METHODE]
> Reformulez la question avec « parmi » pour lire le conditionnement. Ici, « parmi les acheteurs » indique que l’univers de référence est l’événement $A$.

## Exercice 1 — Partie B

**Rappel de cours.** Une loi binomiale décrit le nombre de succès dans une répétition d’essais de Bernoulli indépendants ayant la même probabilité de succès. Ici, le succès est l’achat par une personne, de probabilité $0{,}204$.

### Q1.a

> [!INDICATION]
> Relevez le nombre de personnes et la probabilité d’achat pour une personne.

#### Solution

Il y a 30 essais et l’achat a pour probabilité $0{,}204$ à chaque essai. **Les paramètres sont $n=30$ et $p=0{,}204$.**

### Q1.b

> [!INDICATION]
> Dans la formule binomiale, choisissez le nombre de succès demandé par « exactement ». Déterminez combien d’essais sont alors des échecs.

#### Solution

Pour une loi binomiale de paramètres $n$ et $p$, notons $p_k$ la probabilité de $k$ succès. On a

$$
p_k=\binom{n}{k} p^k(1-p)^{n-k}.
$$

Ici les 6 achats laissent 24 personnes sans achat. Le coefficient $\binom{30}{6}$ compte les choix possibles des six positions d’acheteurs.

$$
p_6=\binom{30}{6}\,0{,}204^6\,0{,}796^{24}.
$$

La calculatrice donne environ $0{,}179191$. L’arrondi au millième est

$$
\boxed{p_6\approx 0{,}179}
$$

### Q1.c

> [!INDICATION]
> Rappelez la formule de l’espérance d’une loi binomiale. Pour l’interpréter, imaginez que le même échantillonnage soit répété un grand nombre de fois.

#### Solution

L’espérance d’une loi binomiale est le produit du nombre d’essais par la probabilité de succès d’un essai.

$$
\begin{aligned}
\mathbb E(X)&=30\times 0{,}204\\
&=6{,}12
\end{aligned}
$$

**Sur de nombreux échantillons de 30 personnes, le nombre moyen d’acheteurs par échantillon est proche de $6{,}12$.** Une moyenne de nombres entiers peut prendre une valeur décimale.

### Q2

> [!INDICATION]
> Décrivez l’événement contraire de « au moins une personne achète ». Sa probabilité se calcule avec un seul produit.

> [!INDICATION]
> Une fois l’inéquation écrite, appliquez le logarithme pour faire apparaître $n$. Regardez le signe du coefficient devant $n$ avant de diviser.

#### Solution

La probabilité qu’une personne n’achète pas est $0{,}796$. L’indépendance des essais donne $0{,}796^n$ pour la probabilité qu’aucune des $n$ personnes n’achète. La probabilité d’au moins un achat vaut donc $1-0{,}796^n$.

Pour qu’elle soit supérieure ou égale à $0{,}99$, il faut et il suffit que

$$
0{,}796^n\le 0{,}01.
$$

Le logarithme est strictement croissant sur $]0\,;+\infty[$. On obtient l’inéquation équivalente

$$
n\ln(0{,}796)\le \ln(0{,}01).
$$

Comme $\ln(0{,}796)$ est négatif, la division inverse le sens de l’inégalité.

$$
n\ge \frac{\ln(0{,}01)}{\ln(0{,}796)}.
$$

Le quotient est compris entre 20 et 21, avec une valeur approchée de $20{,}184$. **Le plus petit effectif possible est de 21 personnes.** La probabilité vaut environ $0{,}98957$ pour 20 personnes et $0{,}99170$ pour 21 personnes.

## Exercice 2

La fonction est définie pour $x>0$ par

$$
f(x)=3x+1-2x\ln(x).
$$

**Rappel de cours.** Le signe de la dérivée gouverne les variations. La continuité et deux valeurs de signes opposés donnent l’existence d’un zéro par le théorème des valeurs intermédiaires. Une fois les variations établies, la monotonie stricte permet d’en prouver l’unicité sur l’intervalle concerné.

### Q1

> [!INDICATION]
> En $0$, utilisez la limite du produit $x\ln(x)$. À l’infini, mettez $x$ en facteur pour isoler les termes qui déterminent le signe et la limite.

#### Solution

Quand $x$ tend vers $0$ par valeurs positives, son inverse tend vers $+\infty$. Le quotient $\ln(t)/t$ tend vers $0$ quand $t$ tend vers l’infini.

On en déduit que $x\ln(x)$ tend vers $0$ puisque

$$
x\ln(x)=-\frac{\ln(1/x)}{1/x}.
$$

Le terme $3x$ tend lui aussi vers $0$. Il reste le terme constant.

$$
\boxed{\lim_{x\to 0^+}f(x)=1}
$$

Pour la seconde limite, on factorise.

$$
f(x)=x\left(3+\frac1x-2\ln(x)\right).
$$

Le terme $1/x$ tend vers zéro tandis que $-2\ln(x)$ tend vers $-\infty$. La parenthèse tend donc vers $-\infty$. Le facteur $x$ est positif et tend vers $+\infty$.

$$
\boxed{\lim_{x\to+\infty}f(x)=-\infty}
$$

### Q2.a

> [!INDICATION]
> Appliquez la formule de dérivation d’un produit au terme $x\ln(x)$.

#### Solution

On choisit $u(x)=x$ et $v(x)=\ln(x)$ pour $x>0$. La règle $(uv)'=u'v+uv'$ donne

$$
\begin{aligned}
\bigl(x\ln(x)\bigr)'&=\ln(x)+x\frac1x\\
&=\ln(x)+1
\end{aligned}
$$

Le terme $3x$ a pour dérivée $3$ et le terme constant a une dérivée nulle.

$$
f'(x)=3-2\bigl(\ln(x)+1\bigr).
$$

$$
\boxed{f'(x)=1-2\ln(x)}
$$

### Q2.b

> [!INDICATION]
> Trouvez où $f'$ s’annule. Utilisez la croissance du logarithme pour connaître le signe de $f'$ de chaque côté de cette abscisse.

> [!INDICATION]
> Pour la valeur exacte de l’extremum, remplacez le logarithme de l’abscisse par la valeur obtenue en résolvant l’équation.

#### Solution

La dérivée s’annule lorsque $\ln(x)=\frac12$, soit pour $x=m$ avec $m=\mathrm e^{1/2}$.

La croissance du logarithme donne une valeur inférieure à $\frac12$ avant $m$ et supérieure à $\frac12$ après. La dérivée est donc strictement positive avant cette abscisse et strictement négative après.

$$
\begin{aligned}
f(m)&=3m+1-2m\times\frac12\\
&=2m+1
\end{aligned}
$$

En reportant les deux limites de la question 1, on obtient le tableau suivant.

$$
\begin{array}{c|ccccc}
x & 0^+ & & \mathrm e^{1/2} & & +\infty\\
\hline
f'(x) & & + & 0 & - & \\
\hline
f(x) & 1 & \nearrow & 2\mathrm e^{1/2}+1 & \searrow & -\infty
\end{array}
$$

**Le maximum est $2\mathrm e^{1/2}+1$, atteint en $\mathrm e^{1/2}$.**

### Q3.a

> [!INDICATION]
> Servez-vous des variations pour déterminer sur quel intervalle la courbe peut couper l’axe des abscisses.

> [!INDICATION]
> Choisissez une borne où $f$ est négative. Une puissance de $\mathrm e$ rend le calcul du logarithme immédiat. Justifiez ensuite l’unicité sur l’intervalle retenu.

#### Solution

Sur $]0\,;m]$, $f$ est croissante et sa limite à droite en $0$ vaut $1$. Toutes ses valeurs sur cette branche sont donc supérieures ou égales à $1$. Un zéro se trouverait nécessairement sur la branche décroissante.

On a $f(m)>0$. En prenant $x=\mathrm e^2$, on obtient

$$
\begin{aligned}
f(\mathrm e^2)&=3\mathrm e^2+1-4\mathrm e^2\\
&=1-\mathrm e^2
\end{aligned}
$$

Cette valeur est strictement négative. Comme $f$ est continue sur $[m\,;\mathrm e^2]$, le théorème des valeurs intermédiaires donne un zéro dans $]m\,;\mathrm e^2[$.

La décroissance stricte sur $[m\,;+\infty[$ assure l’unicité sur cette branche. **L’équation admet donc une unique solution $\alpha$ sur $]0\,;+\infty[$.**

### Q3.b

> [!INDICATION]
> Sur la branche décroissante, comparez $f(x)$ à $f(\alpha)$ selon la position de $x$. Reprenez ensuite le signe déjà établi sur la branche croissante.

#### Solution

Sur $]0\,;m]$, la fonction prend des valeurs positives. Sur la branche décroissante, elle atteint $0$ en $\alpha$. Elle est donc strictement positive avant $\alpha$ et strictement négative après.

$$
\begin{array}{c|ccc}
x & ]0\,;\alpha[ & \alpha & ]\alpha\,;+\infty[\\
\hline
f(x) & + & 0 & -
\end{array}
$$

### Q4

> [!INDICATION]
> Écrivez la relation qui définit une primitive, puis utilisez le tableau de signes de la question précédente.

#### Solution

Toute primitive $F$ de $f$ vérifie

$$
F'(x)=f(x)
$$

pour tout $x>0$. Sur $]m\,;\alpha[$, la dérivée de $F$ est strictement positive. Sur $]\alpha\,;+\infty[$, elle est strictement négative.

Par conséquent, **$F$ est strictement croissante sur $[m\,;\alpha]$, puis strictement décroissante sur $[\alpha\,;+\infty[$**. La réponse à la question est donc **non**, puisque $\alpha$ est strictement supérieur à $m$.

> [!METHODE]
> Pour établir les variations d’une primitive, utilisez directement le signe de la fonction intégrée.

### Q5.a

> [!INDICATION]
> Dérivez $f'$ et utilisez le signe de la dérivée seconde sur le domaine d’étude.

#### Solution

La dérivée de $\ln(x)$ est $1/x$ pour $x>0$. Ainsi

$$
f''(x)=-\frac2x.
$$

Cette dérivée seconde est strictement négative sur $]0\,;+\infty[$. **La fonction $f$ est strictement concave. Sa courbe reste au-dessous de toutes ses tangentes**, avec contact à l’abscisse où la tangente est tracée.

### Q5.b

> [!INDICATION]
> Calculez l’ordonnée de la courbe à l’abscisse $1$, puis la pente de la tangente à cette abscisse.

#### Solution

En utilisant $\ln(1)=0$, on obtient $f(1)=4$ et $f'(1)=1$. La tangente passe par $(1\,;4)$ et a pour coefficient directeur $1$.

$$
y=f(1)+f'(1)(x-1).
$$

$$
\boxed{T\colon y=x+3}
$$

### Q5.c

> [!INDICATION]
> Traduisez la position de la courbe par rapport à la tangente $T$ en comparant les deux ordonnées de même abscisse $x$.

> [!INDICATION]
> Regroupez les termes pour isoler $\ln(x)$. Contrôlez le signe de ce par quoi vous divisez.

#### Solution

Par concavité, $f(x)\le x+3$ pour tout $x>0$. En remplaçant $f(x)$ par son expression, on obtient

$$
3x+1-2x\ln(x)\le x+3.
$$

On ajoute $2x\ln(x)$ aux deux membres puis on retranche $x+3$.

$$
2x-2\le 2x\ln(x).
$$

Comme $2x$ est strictement positif, la division conserve l’ordre.

$$
\boxed{\ln(x)\ge 1-\frac1x}
$$

Pour $x=1$, les deux membres valent $0$, ce qui correspond au point de tangence choisi.

## Exercice 3 — Partie A

Le QCM demande la lettre de la réponse choisie. Les calculs ci-dessous expliquent comment la retrouver. La suite part de $u_0=3$ et vérifie

$$
u_{n+1}=\frac12u_n+\frac12n+1.
$$

### Q1

> [!INDICATION]
> Calculez d’abord $u_1$ en prenant $n=0$. Pour passer ensuite à $u_2$, identifiez la nouvelle valeur de $n$ à substituer dans le membre de droite.

#### Solution

Au rang $n=0$, on obtient

$$
\begin{aligned}
u_1&=\frac12\times 3+\frac12\times 0+1\\
&=\frac52
\end{aligned}
$$

Au rang suivant, on remplace $u_n$ par $u_1$ et $n$ par $1$.

$$
\begin{aligned}
u_2&=\frac12\times\frac52+\frac12\times 1+1\\
&=\frac{11}{4}
\end{aligned}
$$

**Réponse a.**

### Q2

> [!INDICATION]
> Écrivez $v_{n+1}$ en fonction de $u_{n+1}$ et de son indice. Utilisez la relation de récurrence pour faire apparaître $v_n$.

#### Solution

Par définition, $v_{n+1}=u_{n+1}-(n+1)$. Après substitution, on obtient

$$
\begin{aligned}
v_{n+1}&=\frac12 u_n+\frac12 n+1-(n+1)\\
&=\frac12(u_n-n)\\
&=\frac12 v_n
\end{aligned}
$$

**Réponse b. La suite $(v_n)$ est géométrique de raison $\frac12$.**

### Q3

> [!INDICATION]
> Avant la première itération, `U` contient $u_0$. Déterminez quel terme est stocké au début de l’itération d’indice `i`, puis quel terme doit être stocké à la fin.

#### Solution

Au début de l’itération `i`, la variable `U` vaut $u_i$. La mise à jour doit produire $u_{i+1}$ en appliquant la relation de récurrence au rang $i$. On utilise donc `i` dans le terme qui représente l’indice courant.

```python
def terme(n):
    U = 3
    for i in range(n):
        U = U / 2 + i / 2 + 1
    return U
```

La dernière itération a pour indice `n - 1` et produit $u_n$. **Réponse d.**

## Exercice 3 — Partie B

**Rappel de cours.** Une récurrence sur les entiers naturels demande une initialisation au rang $0$, puis une preuve que la propriété au rang $n$ entraîne celle au rang $n+1$. L’encadrement obtenu est ensuite utilisable dans une comparaison ou après division par un terme strictement positif.

### Q1

> [!INDICATION]
> Écrivez l’encadrement voulu au rang $0$, puis au rang $n+1$. Repérez l’écart à la borne inférieure dans les deux encadrements.

> [!INDICATION]
> Reprenez la relation obtenue en partie A pour exprimer $u_{n+1}-(n+1)$ à partir de $u_n-n$.

#### Solution

Au rang $0$, le terme vaut $3$. Il appartient à l’intervalle $[0\,;3]$, ce qui initialise la récurrence.

Supposons que $u_n$ appartienne à $[n\,;n+3]$ pour un entier naturel $n$. En retirant $n$, on obtient $u_n-n\in[0\,;3]$. La récurrence donne

$$
u_{n+1}-(n+1)=\frac12(u_n-n).
$$

La multiplication par $\frac12$ préserve l’ordre et ramène l’écart dans l’intervalle $[0\,;\frac32]$. Il appartient donc aussi à $[0\,;3]$. En ajoutant $n+1$ aux bornes, on obtient $u_{n+1}\in[n+1\,;n+4]$, la propriété au rang $n+1$.

Par récurrence, pour tout entier naturel $n$,

$$
\boxed{u_n\in[n\,;n+3]}
$$

### Q2

> [!INDICATION]
> Examinez la limite de la borne inférieure de l’encadrement.

#### Solution

Pour tout entier naturel $n$, $u_n\ge n$. La borne inférieure finit par dépasser tout réel fixé, donc $u_n$ le dépasse aussi. Par comparaison,

$$
\boxed{\lim_{n\to+\infty}u_n=+\infty}
$$

### Q3

> [!INDICATION]
> Transformez l’encadrement en divisant par $n$ aux rangs où cette division est possible. Comparez ensuite les limites des deux bornes.

#### Solution

On travaille à partir de $n=1$, de sorte que $n$ soit strictement positif. En divisant les trois termes de l’encadrement par $n$, on obtient

$$
\frac{u_n}{n}\in\left[1\,;1+\frac3n\right].
$$

La première borne vaut $1$ et la seconde tend vers $1$. Par le théorème des gendarmes,

$$
\boxed{\lim_{n\to+\infty}\frac{u_n}{n}=1}
$$

> [!METHODE]
> Deux suites qui tendent vers $+\infty$ peuvent avoir un quotient de limite finie. Ici, l’encadrement fait apparaître que l’écart absolu entre $u_n$ et $n$ est borné, puis la division par $n$ montre que l’écart relatif tend vers $0$.

## Exercice 4

**Rappel de cours.** Dans un repère orthonormé, les coordonnées d’un vecteur s’obtiennent en soustrayant celles de son origine à celles de son extrémité. Le produit scalaire se calcule en multipliant les coordonnées de même rang et en additionnant les produits.

### Q1

> [!INDICATION]
> Partez de $D$ et repérez l’ordre des trois directions du repère. Pour atteindre $F$, suivez des arêtes parallèles à ces directions.

#### Solution

Le point $C$ est l’extrémité du deuxième vecteur du repère, $\overrightarrow{DC}$. Pour atteindre $F$, on passe de D à H, de H à G, puis de G à F.

Sur le cube, $\overrightarrow{HG}$ est égal à $\overrightarrow{DC}$ et $\overrightarrow{GF}$ est égal à $\overrightarrow{DA}$. On obtient ainsi

$$
\overrightarrow{DF}=\overrightarrow{DH}+\overrightarrow{DC}+\overrightarrow{DA}.
$$

**Les coordonnées sont $F(1\,;1\,;1)$ et $C(0\,;1\,;0)$.**

### Q2

> [!INDICATION]
> Identifiez une diagonale de chaque face dont on cherche le centre. Vous pouvez choisir celles qui ont $F$ pour extrémité.

#### Solution

Le centre du carré $BCGF$ est le milieu de $[CF]$. Pour chaque coordonnée de $M$, on fait la moyenne des coordonnées correspondantes de $C$ et de $F$.

$$
\begin{aligned}
x_M&=\frac{0+1}{2}\\
y_M&=\frac{1+1}{2}\\
z_M&=\frac{0+1}{2}
\end{aligned}
$$

Le centre du carré $EFGH$ est le milieu de $[HF]$. Le point $H$ est à l’extrémité du premier vecteur du repère, donc $H(1\,;0\,;0)$. On applique de nouveau la formule du milieu.

$$
\begin{aligned}
x_N&=\frac{1+1}{2}\\
y_N&=\frac{0+1}{2}\\
z_N&=\frac{0+1}{2}
\end{aligned}
$$

**On trouve $M(\frac12\,;1\,;\frac12)$ et $N(1\,;\frac12\,;\frac12)$.**

### Q3.a

> [!INDICATION]
> Choisissez deux vecteurs non colinéaires dans le plan, par exemple deux qui partent de $H$. Calculez leurs produits scalaires avec $\overrightarrow{AG}$.

#### Solution

On part de $A(0\,;0\,;1)$ et $G(1\,;1\,;0)$, d’où $\overrightarrow{AG}=(1\,;1\,;-1)$. Dans le plan $(HFC)$, on utilise $\overrightarrow{HF}=(0\,;1\,;1)$ et $\overrightarrow{HC}=(-1\,;1\,;0)$.

Ces deux vecteurs sont non colinéaires, car le premier est non nul avec une première coordonnée nulle, tandis que la première coordonnée du second vaut $-1$.

$$
\begin{aligned}
\overrightarrow{AG}\cdot\overrightarrow{HF}&=1\times 0+1\times 1+(-1)\times 1\\
&=0
\end{aligned}
$$

$$
\begin{aligned}
\overrightarrow{AG}\cdot\overrightarrow{HC}&=1\times(-1)+1\times 1+(-1)\times 0\\
&=0
\end{aligned}
$$

Le vecteur $\overrightarrow{AG}$ est non nul et orthogonal à deux vecteurs non colinéaires du plan. **Il est donc normal à $(HFC)$.**

### Q3.b

> [!INDICATION]
> Les coordonnées du vecteur normal fournissent les coefficients de $x$, $y$ et $z$. Déterminez la constante à l’aide d’un point du plan.

#### Solution

Un plan de vecteur normal $(a\,;b\,;c)$ admet une équation de la forme $ax+by+cz+d=0$. Ici, le vecteur normal $\overrightarrow{AG}$ donne

$$
x+y-z+d=0.
$$

Comme $H(1\,;0\,;0)$ est dans le plan, on a $1+d=0$, puis $d=-1$. Il vient

$$
\boxed{(HFC)\colon x+y-z=1}
$$

### Q4

> [!INDICATION]
> Pour décrire un point de la droite, partez de $A$ et ajoutez un multiple réel du vecteur $\overrightarrow{AG}$.

#### Solution

Pour décrire toute la droite, on pose $\overrightarrow{AP}=s\overrightarrow{AG}$ avec $s$ réel. En partant des coordonnées de $A$, on ajoute $s$ fois chaque coordonnée de $\overrightarrow{AG}$. On trouve **la représentation paramétrique** suivante, avec $s\in\mathbb R$.

$$
\begin{cases}
x=s\\
y=s\\
z=1-s
\end{cases}
$$

Le paramètre $0$ donne $A$ et le paramètre $1$ donne $G$.

### Q5

> [!INDICATION]
> Identifiez la droite qui passe par $G$ et qui est perpendiculaire au plan. Un projeté se trouve à son intersection avec le plan.

> [!INDICATION]
> Utilisez l’abscisse de $R$ pour proposer une valeur du paramètre de la droite. Vérifiez ensuite les autres coordonnées et l’équation du plan.

#### Solution

La droite $(AG)$ passe par $G$ et son vecteur directeur est normal à $(HFC)$.

Avec $s=\frac23$ dans la représentation précédente, on obtient deux premières coordonnées égales à $\frac23$. La troisième vaut $1-\frac23$, soit $\frac13$. On retrouve les coordonnées de $R$.

On vérifie séparément l’appartenance au plan.

$$
\begin{aligned}
x_R+y_R-z_R&=\frac23+\frac23-\frac13\\
&=1
\end{aligned}
$$

Le point $R$ est à l’intersection de la droite perpendiculaire issue de $G$ et du plan. **C’est le projeté orthogonal de $G$ sur $(HFC)$.**

### Q6

> [!INDICATION]
> Écrivez les coordonnées d’un point quelconque de $(FG)$ avec le paramètre de l’énoncé.

> [!INDICATION]
> Exprimez la condition d’angle droit avec deux vecteurs issus du point cherché. Après calcul du produit scalaire, résolvez l’équation en $t$.

#### Solution

Un point quelconque de $(FG)$ s’écrit $K_t(1\,;1\,;t)$, avec $t\in\mathbb R$. Les deux vecteurs qui forment l’angle au sommet $K_t$ sont

$$
\overrightarrow{K_tM}=\left(-\frac12\,;0\,;\frac12-t\right).
$$

$$
\overrightarrow{K_tN}=\left(0\,;-\frac12\,;\frac12-t\right).
$$

Ils sont tous deux non nuls pour chaque valeur de $t$. L’angle est droit si et seulement si leur produit scalaire vaut zéro. Les deux premiers produits de coordonnées s’annulent et il reste

$$
\overrightarrow{K_tM}\cdot\overrightarrow{K_tN}=\left(\frac12-t\right)^2.
$$

L’unique valeur qui annule ce carré est $t=\frac12$. **Le seul point convenable est $K(1\,;1\,;\frac12)$**, milieu de $[FG]$.

### Q7

> [!INDICATION]
> Prenez pour base le triangle dont vous venez de prouver qu’il est rectangle. Calculez les longueurs des côtés de l’angle droit.

> [!INDICATION]
> Comparez les troisièmes coordonnées de $K$, $M$ et $N$ pour reconnaître le plan de base. Identifiez ensuite la perpendiculaire à cette base passant par $F$.

#### Solution

Dans le triangle rectangle $KMN$, chacun des deux vecteurs des côtés de l’angle droit a pour unique coordonnée non nulle $-\frac12$. Les longueurs $KM$ et $KN$ valent donc toutes deux $\frac12$ dans le repère orthonormé.

$$
\begin{aligned}
\mathcal A(KMN)&=\frac12\,KM\times KN\\
&=\frac18
\end{aligned}
$$

Les trois sommets de la base ont pour troisième coordonnée $\frac12$. Comme ils sont non alignés, le plan $(KMN)$ a pour équation $z=\frac12$.

Les deux premières coordonnées de $F$ et de $K$ coïncident. Le vecteur $\overrightarrow{FK}$ est donc dirigé selon le troisième axe et perpendiculaire au plan de base. La hauteur issue de $F$ vaut $FK=\frac12$.

Le volume d’un tétraèdre est le tiers du produit de l’aire de sa base par sa hauteur.

$$
\begin{aligned}
V_{FNKM}&=\frac13\times\frac18\times\frac12\\
&=\frac1{48}
\end{aligned}
$$

Le cube d’arête $1$ a un volume de $1$. **La fraction demandée est $\frac1{48}$.**

## Bilan

- **Probabilités.** Faites apparaître le conditionnement dans les branches de l’arbre. Pour « au moins un » dans une suite d’essais indépendants, calculez d’abord la probabilité de zéro succès et contrôlez l’arrondi lorsque la réponse est un entier minimal.
- **Analyse.** Reliez chaque question au signe approprié. Le signe de $f'$ donne les variations de $f$, celui de $f$ donne les variations d’une primitive et celui de $f''$ donne la position de la courbe par rapport à ses tangentes.
- **Suites.** Repérez l’écart à la borne inférieure pour préparer l’hérédité. Un écart borné se ramène à un écart relatif qui tend vers $0$ après division par $n$.
- **Géométrie.** Pour un projeté, vérifiez à la fois l’appartenance au plan et celle à la perpendiculaire. Pour un volume, choisissez une base dont l’aire et la hauteur se déduisent des coordonnées.
