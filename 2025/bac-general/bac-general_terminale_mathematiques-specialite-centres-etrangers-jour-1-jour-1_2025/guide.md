# Bac général Terminale — Mathématiques (spécialité) — Centres étrangers, jour 1 2025 · Corrigé guidé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | GPT-6.2 Sol | max · standard | non renseignée | — |
| Révision | GPT-6.3 Astra | max · standard | 12/12/2026 | [voir le diff](https://github.com/knoel99/corriges-concours/commit/641cb62c4fff504658676a39a7badfbd7e8da152#diff-970bd0269358a6e71566421ce7ed971e7c59e49fd1c2a45b1b8c40b46b4cfdf8) |

## Présentation du sujet

L'épreuve dure quatre heures. Elle autorise une calculatrice avec le mode examen activé ou une calculatrice sans mémoire de type collège. Les quatre exercices sont indépendants.

- **Exercice 1 (6 points).** Un arbre de probabilités modélise le contrôle des caisses, une loi binomiale permet de calculer des probabilités quotidiennes et l'inégalité de Bienaymé-Tchebychev donne une minoration à partir de la variance.
- **Exercice 2 (4 points).** Quatre questions à choix multiple font intervenir les coordonnées de vecteurs, les positions relatives des droites et des plans, et le produit scalaire.
- **Exercice 3 (6 points).** Le signe d'une dérivée donne les variations de $f$. On localise ensuite un point fixe par un balayage en Python, puis on montre que ce point fixe est la limite d'une suite.
- **Exercice 4 (4 points).** On résout une équation différentielle linéaire. Un passage à l'inverse permet de l'utiliser pour étudier l'évolution d'une population.

Le QCM et les calculs directs de probabilités sont abordables dès le premier passage. Gardez du temps pour rédiger la preuve d'unicité et la récurrence de l'exercice 3. Pour travailler avec le guidé, cherchez d'abord chaque question, puis réessayez après avoir ouvert une indication.

## Exercice 1 — Partie A

Dans un arbre pondéré, les probabilités des branches issues d'un même nœud totalisent $1$. Le produit des probabilités le long d'un chemin donne celle de l'intersection des événements rencontrés.

### Q1

> [!INDICATION]
> Commencez par les deux types de contrôle. À chacun des deux nœuds, placez la probabilité de détecter une erreur et celle de l'événement contraire.

> [!INDICATION]
> Pour l'intersection demandée, repérez le chemin qui réunit les deux conditions. Appliquez la règle du produit.

#### Solution

Par complément, on obtient $0{,}90$ pour un contrôle partiel. Pour les branches issues de $T$, on complète $0{,}30$ par $0{,}70$. Pour le contrôle partiel, on complète $0{,}85$ par $0{,}15$.

```text
Contrôle
├── T (0,10)
│   ├── E (0,30)
│   └── non E (0,70)
└── non T (0,90)
    ├── E (0,15)
    └── non E (0,85)
```

Le chemin qui passe par $\overline{T}$ (contrôle partiel) puis par $E$ a pour probabilité le produit $0{,}90\times0{,}15$.

$$
\boxed{P(\overline{T}\cap E)=0{,}135}
$$

### Q2

> [!INDICATION]
> Repérez tous les chemins de l'arbre qui aboutissent à $E$. Lequel a déjà été calculé à la question précédente ?

#### Solution

Les événements $T\cap E$ et $\overline T\cap E$ sont disjoints et leur réunion est $E$. La formule des probabilités totales donne

$$
P(E)=P(T\cap E)+P(\overline T\cap E).
$$

Le premier terme vaut $0{,}10\times0{,}30$, soit $0{,}03$. Le deuxième vaut $0{,}135$ d'après la question précédente.

$$
\boxed{P(E)=0{,}165}
$$

### Q3

> [!INDICATION]
> Le mot « sachant » fixe l'événement de référence. Dans la définition d'une probabilité conditionnelle, placez la probabilité de cet événement au dénominateur.

#### Solution

Parmi les contrôles qui ont détecté une erreur, on cherche la part des contrôles totaux. Comme $P(E)$ est strictement positive,

$$
P(T\mid E)=\frac{P(T\cap E)}{P(E)}.
$$

Avec les deux valeurs obtenues précédemment, le quotient $0{,}03/0{,}165$ vaut $2/11$.

$$
\boxed{P(T\mid E)\simeq 0{,}18}
$$

## Exercice 1 — Partie B

Une variable de loi binomiale compte les succès d'un nombre fixé d'épreuves de Bernoulli indépendantes et de même probabilité de succès. Ici, « succès » désigne une détection d'erreur.

### Q1

> [!INDICATION]
> Identifiez le nombre d'épreuves et la probabilité d'un succès au cours d'une épreuve.

#### Solution

$X$ compte les détections au cours de $15$ contrôles indépendants, de même probabilité de détection $0{,}165$.

$$
\boxed{X\sim\mathcal B(15\,;0{,}165)}
$$

### Q2

> [!INDICATION]
> Comptez les façons de choisir les positions des cinq détections, puis calculez la probabilité d'un ordre fixé des résultats.

#### Solution

Pour chacun des $\binom{15}{5}$ choix des positions des détections, l'indépendance donne un produit de cinq facteurs $0{,}165$ et dix facteurs $0{,}835$.

$$
P(X=5)=\binom{15}{5}(0{,}165)^5(0{,}835)^{10}
$$

Le calcul donne environ $0{,}06051$. **La probabilité arrondie au centième est $0{,}06$.**

### Q3

> [!INDICATION]
> Cherchez un événement contraire qui impose la même issue à chacun des contrôles.

#### Solution

L'événement contraire, $X=0$, exige quinze absences de détection. Par indépendance,

$$
P(X=0)=(0{,}835)^{15}.
$$

Par complément,

$$
P(X\ge 1)=1-(0{,}835)^{15}.
$$

La probabilité vaut environ $0{,}93312$. **Au centième, elle vaut $0{,}93$.**

### Q4

> [!INDICATION]
> Reprenez le calcul par l'événement contraire avec un nombre de contrôles inconnu.

> [!INDICATION]
> Une fois la puissance isolée, utilisez le logarithme. Déterminez le signe du coefficient de l'inconnue avant de diviser.

#### Solution

Pour $n$ contrôles indépendants, la probabilité d'au moins une détection vaut $1-(0{,}835)^n$. La contrainte se traduit par

$$
(0{,}835)^n<0{,}01.
$$

La stricte croissance du logarithme permet d'écrire l'inégalité équivalente

$$
n\ln(0{,}835)<\ln(0{,}01).
$$

Comme $0{,}835$ appartient à $]0\,;1[$, son logarithme est négatif. La division inverse donc le sens de l'inégalité.

$$
n>\frac{\ln(0{,}01)}{\ln(0{,}835)}
$$

Le quotient est d'environ $25{,}538$. **Le plus petit nombre entier de contrôles est $26$ par jour.**

> [!METHODE]
> On peut vérifier le passage du seuil en évaluant la probabilité aux deux entiers voisins. Elle vaut environ $0{,}98898$ pour 25 contrôles et $0{,}99080$ pour 26 contrôles.

## Exercice 1 — Partie C

La linéarité de l'espérance permet d'additionner les espérances d'une somme de variables. L'indépendance donnée dans cette partie permet aussi d'additionner leurs variances.

### Q1

> [!INDICATION]
> Pour une loi binomiale, exprimez l'espérance et la variance en utilisant la probabilité de succès et celle de l'échec.

#### Solution

L'espérance d'une variable binomiale vaut $np$ et sa variance $np(1-p)$. On calcule $20\times0{,}165$ pour l'espérance et $20\times0{,}165\times0{,}835$ pour la variance.

$$
\boxed{\mathbb E(X_1)=3{,}3}
$$

$$
\boxed{V(X_1)=2{,}7555}
$$

### Q2

> [!INDICATION]
> Les trois variables ont la même loi. Relevez l'hypothèse qui justifie l'addition des variances.

#### Solution

Par linéarité de l'espérance, on calcule $3\times3{,}3$.

$$
\boxed{\mathbb E(S)=9{,}9}
$$

Les variables $X_1$, $X_2$ et $X_3$ sont indépendantes. On additionne donc les trois variances, ce qui donne $3\times2{,}7555$.

$$
\boxed{V(S)=8{,}2665}
$$

### Q3

> [!INDICATION]
> Exprimez l'intervalle ouvert en fonction de la distance à son milieu. Quel est l'événement contraire ?

> [!INDICATION]
> Sur l'événement contraire, minorez le carré de cette distance. Pour calculer l'espérance du carré au centre demandé, développez autour de la moyenne exacte.

#### Solution

Être strictement entre 6 et 14 revient à être à une distance de 10 strictement inférieure à 4. Appelons $F$ l'événement contraire, donné par $|S-10|\ge 4$. Si on prend $10$ comme moyenne dans l'inégalité de Bienaymé-Tchebychev, le calcul demandé conduit au minorant $1-8{,}2665/16$, soit $0{,}48334375$.

Pour garder l'espérance exacte, on utilise que $(S-10)^2$ est au moins égal à $16$ sur $F$ et positif ou nul ailleurs. En pondérant par les probabilités, comme dans la preuve de l'inégalité de Bienaymé-Tchebychev, on obtient

$$
16\,P(F)\le \mathbb E\big[(S-10)^2\big].
$$

On décompose $S-10$ en $S-\mathbb E(S)$ et $\mathbb E(S)-10$. Le produit croisé disparaît à l'espérance puisque la première différence est d'espérance nulle.

$$
\mathbb E\big[(S-10)^2\big]=V(S)+(\mathbb E(S)-10)^2
$$

Cette espérance vaut $8{,}2665+(9{,}9-10)^2$, soit $8{,}2765$. En passant à l'événement contraire de $F$, on a donc

$$
P(\overline F)\ge 1-\frac{8{,}2765}{16}.
$$

Le minorant exact ainsi obtenu est $0{,}48271875$. **La probabilité demandée est strictement supérieure à $0{,}48$.**

> [!PIEGE]
> L'intervalle demandé est ouvert. Les valeurs 6 et 14 appartiennent à $F$, d'où l'inégalité large dans $|S-10|\ge 4$.

## Exercice 2

Chaque question du QCM a une seule réponse exacte. Sur la copie, il suffit d'indiquer le numéro et la réponse choisie.

### Q1

> [!INDICATION]
> Cherchez si la représentation paramétrique de $(d)$ permet d'obtenir le point $A$.

> [!INDICATION]
> Comparez les vecteurs directeurs pour distinguer les directions, puis calculez leur produit scalaire.

#### Solution

Pour $t=1$, la droite $(d)$ passe par $A(-3\,;1\,;4)$. Ce point appartient aussi à $(AB)$.

Les coordonnées de $\overrightarrow{AB}$ sont $(4\,;4\,;-2)$. Les coefficients du paramètre donnent le vecteur directeur $\vec v(3\,;0\,;-5)$ de $(d)$. Leurs deuxièmes coordonnées établissent la non-colinéarité. On calcule

$$
\overrightarrow{AB}\cdot\vec v=4\times3+4\times0+(-2)\times(-5).
$$

Il est égal à $22$, donc non nul. **Réponse a. Les droites sont sécantes non perpendiculaires.**

### Q2

> [!INDICATION]
> Lisez les coordonnées d'un vecteur normal à $\mathcal P$ dans son équation. Comparez-le au vecteur directeur de $(AB)$.

#### Solution

Les coefficients des variables dans l'équation de $\mathcal P$ donnent un vecteur normal de coordonnées $(4\,;4\,;-2)$. Il s'agit de $\overrightarrow{AB}$. Une droite dirigée par un vecteur normal au plan lui est orthogonale.

**Réponse d. La droite $(AB)$ est orthogonale au plan $\mathcal P$.**

### Q3

> [!INDICATION]
> Traduisez la position relative de deux plans par celle de leurs vecteurs normaux.

#### Solution

Le plan $\mathcal P$ a pour vecteur normal $\vec n(4\,;4\,;-2)$. Pour $\mathcal P'$, on prend $\vec n'(2\,;1\,;6)$.

$$
\vec n\cdot\vec n'=4\times2+4\times1+(-2)\times6
$$

Le résultat est nul. Les vecteurs normaux sont orthogonaux, ce qui caractérise deux plans perpendiculaires.

**Réponse b. Les plans sont perpendiculaires.**

### Q4

> [!INDICATION]
> Choisissez deux vecteurs issus du sommet de l'angle. Reliez leur produit scalaire au cosinus.

#### Solution

Les deux vecteurs issus du sommet $A$ sont $\overrightarrow{AB}(4\,;4\,;-2)$ et $\overrightarrow{AC}(3\,;0\,;-5)$. Leur produit scalaire vaut $22$ et le calcul des normes donne $6$ et $\sqrt{34}$.

La formule du produit scalaire donne

$$
\cos\big(\widehat{BAC}\big)=\frac{22}{6\sqrt{34}}.
$$

La calculatrice en mode degrés donne environ $51{,}04^\circ$. **Réponse b. L'angle mesure $51^\circ$ au degré près.**

> [!PIEGE]
> Les deux vecteurs doivent partir de $A$. En utilisant $\overrightarrow{BA}$ à la place de $\overrightarrow{AB}$, on change le signe du produit scalaire et on obtient l'angle supplémentaire.

## Exercice 3 — Partie A

Le signe de la dérivée donne le sens de variation d'une fonction. Sur un intervalle, la continuité et un changement de signe donnent l'existence d'un zéro. La stricte monotonie donne l'unicité.

### Q1

> [!INDICATION]
> Suivez séparément les limites de l'argument du logarithme et du terme quadratique.

#### Solution

Quand $x\to-1^+$, l'argument $x+1$ tend vers $0^+$. Le logarithme tend donc vers $-\infty$ et le facteur $4$ conserve le signe de cette limite.

Le terme quadratique $-x^2/25$ tend vers $-1/25$.

$$
\boxed{\lim_{x\to-1^+}f(x)=-\infty}
$$

### Q2

> [!INDICATION]
> Utilisez la formule de dérivation du logarithme d'une fonction strictement positive, puis réduisez au même dénominateur.

#### Solution

Pour une fonction $v$ dérivable et strictement positive, la dérivée de $\ln v$ est $v'/v$. Avec $v(x)=x+1$, le numérateur de ce quotient vaut $1$. En dérivant aussi $-x^2/25$, on obtient

$$
f'(x)=\frac{4}{x+1}-\frac{2x}{25}.
$$

Au dénominateur commun $25(x+1)$, le numérateur est $100-2x(x+1)$. En développant, pour tout $x>-1$,

$$
\boxed{f'(x)=\frac{100-2x-2x^2}{25(x+1)}}.
$$

### Q3

> [!INDICATION]
> Isolez le signe du numérateur de $f'$. Cherchez ses racines et comparez-les aux bornes du domaine.

> [!INDICATION]
> Pour l'intervalle demandé à la fin, comparez exactement la racine positive à $6{,}5$ en comparant des carrés.

#### Solution

Sur $]-1\,;+\infty[$, $25(x+1)$ est positif. Le numérateur a le signe de $-2(x^2+x-50)$.

Le discriminant de $x^2+x-50$ vaut $201$. Les racines sont $\frac{-1-\sqrt{201}}2$ et $r=\frac{-1+\sqrt{201}}2$. La première est inférieure à $-1$. Le coefficient dominant du numérateur est négatif, donc son signe est positif entre ses racines et négatif au-delà de $r$.

Le quotient $\ln(x+1)/x^2$ est le produit de $\ln(x+1)/(x+1)$ et de $(x+1)/x^2$. Les deux facteurs tendent vers zéro à l'infini, le premier par croissance comparée. Ainsi, $f(x)/x^2\to-1/25$, ce qui donne $f(x)\to-\infty$.

$$
\begin{array}{c|ccccc}
x & -1 & & r & & +\infty \\
\hline
f'(x) & \Vert & + & 0 & - & \\
\hline
f(x) & -\infty & \nearrow & f(r) & \searrow & -\infty
\end{array}
$$

Enfin, $201>14^2$, donc $\sqrt{201}>14$ et $r>6{,}5$. **L'intervalle $[2\,;6{,}5]$ est inclus dans la zone où $f$ est strictement croissante.**

### Q4

> [!INDICATION]
> Étudiez les deux intervalles séparés par $m$. Calculez les signes de $h(2)$ et de $h(6{,}5)$.

> [!INDICATION]
> Pour retrouver les sens de variation, écrivez $h'$ en fonction de $f'$ et étudiez le signe de son numérateur.

#### Solution

La fonction $h$ est continue sur $[2\,;6{,}5]$. En retranchant $1$ à l'expression de $f'(x)$ puis en réduisant au même dénominateur, on obtient

$$
h'(x)=\frac{75-27x-2x^2}{25(x+1)}.
$$

Sur $[2\,;6{,}5]$, le dénominateur est positif et le numérateur décroît strictement, puisque sa dérivée est $-27-4x$. La résolution de l'équation du second degré donne pour seule racine dans l'intervalle $m=\frac{\sqrt{1329}-27}{4}$, soit environ $2{,}364$.

La dérivée est positive à gauche de $m$ et négative à droite. La fonction $h$ est donc strictement croissante sur $[2\,;m]$ et strictement décroissante sur $[m\,;6{,}5]$.

$$
h(2)\simeq 2{,}234
$$

$$
h(6{,}5)\simeq -0{,}130
$$

Sur $[2\,;m]$, la croissance assure que $h(x)$ reste au moins égale à $h(2)$ et donc strictement positive.

Sur $[m\,;6{,}5]$, on a $h(m)>0$ et $h(6{,}5)<0$. Le théorème des valeurs intermédiaires garantit un zéro sur ce second intervalle. La stricte décroissance y garantit l'unicité. **Il existe exactement une solution $\alpha$ sur $[2\,;6{,}5]$.**

### Q5.a

> [!INDICATION]
> Remplacez le paramètre `n` par $2$ pour obtenir le pas. Repérez aussi la première abscisse testée.

> [!INDICATION]
> La boucle s'interrompt au premier test faux. Évaluez $h$ sur la grille des centièmes près de son changement de signe.

#### Solution

Le programme part de $6$ et avance d'un pas de $0{,}01$ tant que $h(x)>0$. Par décroissance de $h$ sur $[6\,;6{,}5]$, deux évaluations consécutives de signes opposés repèrent le premier test faux.

$$
\begin{array}{c|r|l}
x & h(x)\text{ arrondi} & \text{Effet du test} \\
\hline
6{,}36 & 0{,}00626 & \text{La boucle continue.} \\
6{,}37 & -0{,}00341 & \text{La boucle s'arrête.}
\end{array}
$$

À l'arrêt, `x` correspond à $6{,}37$ et `x-p` est l'abscisse précédente. **La commande `bornes(2)` renvoie $6{,}36$ et $6{,}37$ au centième.**

### Q5.b

> [!INDICATION]
> Reliez les signes aux deux abscisses à l'existence d'un zéro entre elles, puis utilisez l'unicité établie à la Q4.

#### Solution

On a $h(6{,}36)>0$ et $h(6{,}37)<0$. Par continuité, il existe un zéro de $h$ strictement entre les deux. L'unicité permet de l'identifier à $\alpha$, la solution de $f(x)=x$ sur l'intervalle étudié.

**Le programme donne l'encadrement $6{,}36<\alpha<6{,}37$, d'amplitude $0{,}01$.**

## Exercice 3 — Partie B

Les bornes permettent d'utiliser la croissance de $f$ à chaque étape de la récurrence, puis de situer la limite dans l'intervalle où le point fixe est unique.

### Q1

> [!INDICATION]
> Lisez les signes de $h$ aux deux bornes pour comparer chacune de ces bornes à son image par $f$.

> [!INDICATION]
> Pour passer d'un rang au suivant, appliquez $f$ à l'inégalité entre les deux termes. L'hypothèse de récurrence les place dans l'intervalle où $f$ croît.

#### Solution

Au rang $0$, on a $u_0=2$ et $u_1=f(2)$. Le signe de $h(2)$ donne $f(2)>2$.

Par croissance de $f$ sur l'intervalle, $f(2)\le f(6{,}5)$. Le signe de $h(6{,}5)$ donne $f(6{,}5)<6{,}5$. La propriété est donc vraie au rang $0$.

Supposons $2\le u_n\le u_{n+1}\le 6{,}5$ pour un entier naturel $n$. L'ordre des deux termes se conserve par application de $f$ sur l'intervalle.

$$
f(u_n)\le f(u_{n+1})
$$

Cela donne $u_{n+1}\le u_{n+2}$. En appliquant $f$ à $u_{n+1}\le 6{,}5$, on obtient également $u_{n+2}\le f(6{,}5)$. Cette borne est inférieure à $6{,}5$. L'hypothèse fournit enfin $2\le u_{n+1}$, ce qui achève l'hérédité.

Par récurrence, **$2\le u_n\le u_{n+1}\le 6{,}5$ pour tout entier naturel $n$**.

### Q2

> [!INDICATION]
> Dans l'encadrement précédent, isolez une inégalité de monotonie et une inégalité qui fournit un majorant constant.

#### Solution

La suite est croissante d'après $u_n\le u_{n+1}$ et majorée par $6{,}5$. Le théorème de convergence monotone donne **la convergence de $(u_n)$ vers une limite finie $\ell$**. L'encadrement des termes place aussi $\ell$ dans l'intervalle fermé $[2\,;6{,}5]$.

### Q3

> [!INDICATION]
> Faites tendre $n$ vers l'infini dans la relation de récurrence. Identifiez la propriété de $f$ qui permet de passer à la limite dans $f(u_n)$.

#### Solution

La suite décalée $(u_{n+1})$ a la même limite $\ell$ que $(u_n)$.

La fonction $f$ est continue sur $[2\,;6{,}5]$. Comme $\ell$ appartient à cet intervalle, $(f(u_n))$ converge vers $f(\ell)$. La relation $u_{n+1}=f(u_n)$ implique

$$
f(\ell)=\ell.
$$

Ainsi, $h(\ell)=0$. La solution de cette équation est unique sur $[2\,;6{,}5]$. **La suite converge vers $\alpha$**, encadrée par les deux centièmes trouvés avec le programme.

## Exercice 4 — Partie A

Pour une équation $y'+ay=b$ à coefficients constants, une solution particulière suffit à ramener la recherche des autres solutions à l'équation homogène $y'+ay=0$.

### Q1

> [!INDICATION]
> Dérivez la fonction constante $h$, puis évaluez le membre de gauche de l'équation.

#### Solution

Comme $h$ est constante, sa dérivée est nulle. Pour tout $t\ge 0$,

$$
h'(t)+0{,}48h(t)=\frac{0{,}48}{120}
$$

Comme $120=250\times0{,}48$, ce quotient vaut $1/250$ pour tout $t\ge 0$. **La fonction $h$ est solution de $(E_1)$.**

### Q2

> [!INDICATION]
> Isolez la dérivée pour reconnaître l'équation du cours $y'=ay$.

#### Solution

L'équation homogène s'écrit $y'=-0{,}48y$. Les solutions de $y'=ay$ sont de la forme $t\mapsto C\mathrm e^{at}$. Ici, avec $a=-0{,}48$ et $C$ parcourant $\mathbb R$,

$$
\boxed{y(t)=C\mathrm e^{-0{,}48t}}
$$

### Q3

> [!INDICATION]
> Soustrayez à l'équation vérifiée par $y$ celle que vérifie $h$. Quelle équation obtient-on pour leur différence ?

#### Solution

Si $y$ vérifie $(E_1)$, les seconds membres de son équation et de celle de $h$ se compensent quand on les soustrait. La différence $g=y-h$ vérifie donc $g'+0{,}48g=0$.

Réciproquement, si $g$ vérifie cette équation homogène, $h+g$ vérifie $(E_1)$. Les solutions sont donc, pour $C\in\mathbb R$,

$$
\boxed{y(t)=\frac{1}{120}+C\mathrm e^{-0{,}48t}}
$$

## Exercice 4 — Partie B

La stricte positivité de $p$ permet de définir et de dériver son inverse. À la fin, on retrouve la population en individus en multipliant les valeurs de $p$ par $1\,000$.

### Q1

> [!INDICATION]
> Écrivez $y$ en fonction de $p$ et appliquez la formule de dérivation d'un inverse.

> [!INDICATION]
> Remplacez $p'$ par l'expression donnée dans $(E_2)$, puis faites apparaître $1/p$.

#### Solution

La fonction $p$ est dérivable et strictement positive, donc $y=1/p$ est dérivable. La formule de dérivation donne

$$
y'(t)=-\frac{p'(t)}{p(t)^2}.
$$

En substituant le membre de droite de $(E_2)$ et en simplifiant par $p(t)$, on trouve

$$
y'(t)=-\frac{120-p(t)}{250p(t)}.
$$

En séparant les deux termes du numérateur et en utilisant $1/p(t)=y(t)$, on trouve $y'(t)=-0{,}48y(t)+1/250$. On retrouve $(E_1)$.

$$
\boxed{y'(t)+0{,}48y(t)=\frac1{250}}
$$

### Q2

> [!INDICATION]
> Prenez l'inverse de la solution générale trouvée en partie A. Pour faire apparaître $120$ au numérateur, réduisez d'abord l'expression de $y(t)$ au même dénominateur.

#### Solution

La solution générale issue de la partie A, mise au dénominateur $120$, donne

$$
y(t)=\frac{1+120C\mathrm e^{-0{,}48t}}{120}.
$$

On prend l'inverse, permis par la stricte positivité de $y$. La constante $K$ est définie par $K=120C$. On a, pour tout $t\ge 0$,

$$
\boxed{p(t)=\frac{120}{1+K\mathrm e^{-0{,}48t}}}.
$$

### Q3

> [!INDICATION]
> Évaluez l'exponentielle en $t=0$. Utilisez la population initiale dans l'unité de $p$.

#### Solution

La population initiale de $30\,000$ individus donne $p(0)=30$ en milliers. Comme $\mathrm e^0=1$, la formule précédente conduit à

$$
30=\frac{120}{1+K}.
$$

Le dénominateur vaut donc $120/30$, soit $4$.

$$
\boxed{K=3}
$$

### Q4

> [!INDICATION]
> Déterminez la limite de l'exponentielle, puis revenez à une population en individus.

#### Solution

Le terme $3\mathrm e^{-0{,}48t}$ tend vers zéro à l'infini, donc le dénominateur de $p(t)$ tend vers $1$.

$$
\boxed{\lim_{t\to+\infty}p(t)=120}
$$

**La population se rapproche de 120 000 bactéries à long terme.** Le dénominateur reste supérieur à $1$ à chaque instant fini, donc l'approche se fait par valeurs inférieures.

### Q5

> [!INDICATION]
> Traduisez le passage au-dessus de 60 000 bactéries en une inégalité sur $p(t)$. Vérifiez le signe du dénominateur avant de le multiplier.

> [!INDICATION]
> Isolez l'exponentielle avant de prendre le logarithme. Une fois le seuil trouvé, convertissez la partie décimale de l'heure en minutes.

#### Solution

En milliers d'individus, le seuil à dépasser est $60$. Le dénominateur $1+3\mathrm e^{-0{,}48t}$ est strictement positif. On peut donc multiplier l'inégalité $p(t)>60$ par ce dénominateur puis diviser par $60$ pour obtenir

$$
1+3\mathrm e^{-0{,}48t}<2.
$$

En retranchant $1$ puis en divisant par $3$, l'inégalité devient

$$
\mathrm e^{-0{,}48t}<\frac13.
$$

Le logarithme étant strictement croissant, on trouve

$$
-0{,}48t<-\ln 3.
$$

La division par $-0{,}48$ renverse le sens de l'inégalité. **Le dépassement se produit pour $t>t_0$**, avec $t_0=\ln(3)/0{,}48$. À $t_0$, la population est égale à 60 000.

Le seuil vaut environ $2{,}2888$ heures. La fraction d'heure correspond à environ $17{,}33$ minutes. **Le seuil, arrondi à la minute, vaut 2 h 17 min.**

## Bilan

- Pour traiter « au moins une fois » dans un schéma de Bernoulli, calculez la probabilité de zéro succès. Dans une inégalité de concentration, écrivez explicitement l'événement contraire avant de choisir l'écart à la moyenne.
- En géométrie, identifiez le rôle de chaque vecteur. Un vecteur directeur se lit dans les coefficients du paramètre d'une droite. Un vecteur normal se lit dans les coefficients des coordonnées dans l'équation d'un plan.
- Pour une suite définie par $u_{n+1}=f(u_n)$, établissez d'abord la convergence et situez sa limite. La continuité fournit ensuite l'équation du point fixe, et l'unicité identifie la limite.
- Dans un modèle issu d'une équation différentielle, utilisez la condition initiale pour déterminer la constante. Gardez l'unité de la variable pendant le calcul, puis convertissez la valeur finale demandée.
