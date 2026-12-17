# Bac général Terminale — Mathématiques (spécialité) — Asie jour 1 2024 · Corrigé guidé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | GPT-6.2 Sol | max · standard | non renseignée | — |
| Révision | GPT-6.3 Astra | ultra · standard | 15/12/2026 | [voir le diff](https://github.com/knoel99/corriges-concours/commit/30bcb76c6a7e4dc0817af209daa225483eac4e8b#diff-d8b1db33012a307fbc7aa4c9aeaa1579c7d5d433c190aef587d8d28d5c6d6db9) |

## Présentation du sujet

L’épreuve dure quatre heures, avec un coefficient de 16. Elle comporte quatre exercices indépendants et obligatoires, chacun sur cinq points. La calculatrice est autorisée en mode examen actif ou sans mémoire, de type collège.

- **Exercice 1.** Lire les variations et la convexité d’une fonction, les justifier par le calcul, puis évaluer l’aire d’un mur avec une primitive.
- **Exercice 2.** Utiliser les vecteurs et le produit scalaire pour étudier une base trapézoïdale, puis calculer les hauteurs et le volume d’une pyramide.
- **Exercice 3.** Appliquer la loi binomiale à un échantillon et les probabilités conditionnelles aux résultats d’un test.
- **Exercice 4.** Justifier cinq réponses vrai ou faux sur les suites, Python et les intégrales.

La lecture graphique, les premiers calculs de vecteurs et la reconnaissance de la loi binomiale donnent des points d’entrée directs. Compter environ une heure par exercice et garder quelques minutes pour vérifier les unités, les arrondis et les justifications.

## Exercice 1 — Partie A

**Rappel de cours.** Quand la courbe de $f$ monte, sa dérivée est positive ou nulle. La variation de $f'$ renseigne sur la convexité de $f$. Une primitive $F$ a pour dérivée $f$, donc le signe de $f$ donne le sens de variation de $F$.

### Q1

> [!INDICATION]
> Parcourir la courbe de gauche à droite, de l’abscisse $0$ à l’abscisse $5$. Repérer l’abscisse où le sens de variation change, puis lire les ordonnées aux trois abscisses utiles.

#### Solution

La courbe monte jusqu’à l’abscisse $\frac32$, puis descend. Les trois ordonnées du tableau sont lues sur le graphique.

$$
\begin{array}{c|ccccc}
x & 0 & & \frac32 & & 5 \\ \hline
f(x) & \approx -5{,}4 & \nearrow & \approx 2{,}4 & \searrow & \approx 0{,}3
\end{array}
$$

> [!METHODE]
> Placer les abscisses en haut du tableau. Sur la seconde ligne, écrire les ordonnées aux bornes et aux changements de sens, reliées par les flèches de variation.

### Q2

> [!INDICATION]
> Examiner la courbure de part et d’autre de $A$. Comparer aussi la position de $C$ et de sa tangente $T$ aux abords de ce point.

#### Solution

Au voisinage de $A$, la courbe paraît concave à gauche, sous $T$, puis convexe à droite, au-dessus de $T$. **$A$ semble être un point d’inflexion.**

### Q3

> [!INDICATION]
> Déduire le signe de $f'$ des variations de $f$. Chercher laquelle des deux courbes proposées a le même ordre de signes et s’annule à l’abscisse du sommet.

> [!INDICATION]
> Une fois la courbe de $f'$ identifiée, lire où elle descend puis où elle monte. Sa dérivée doit avoir les signes correspondants.

#### Solution

Sur l’intervalle représenté, $f$ croît avant $\frac32$, puis décroît. La courbe **$C_2$ représente $f'$** puisque ses ordonnées passent du positif au négatif à cette abscisse.

Cette courbe $C_2$ descend jusqu’à l’abscisse $\frac52$, puis remonte. On cherche donc une courbe à ordonnée négative avant $\frac52$ et positive après. **$C_1$ représente $f''$**, la dérivée de $f'$, et présente ce changement de signe.

### Q4

> [!INDICATION]
> Choisir un intervalle sur lequel le signe de $f$ est facile à lire. En déduire le sens de variation que devrait avoir toute primitive sur cet intervalle.

#### Solution

La courbe $C$ est sous l’axe des abscisses sur $\left[0\,;\,\frac12\right[$. Une primitive de $f$ y aurait pour dérivée la fonction $f$, qui est négative, et serait donc décroissante. La courbe $C_3$ monte sur cet intervalle. **$C_3$ ne représente pas une primitive de $f$.**

## Exercice 1 — Partie B

**Rappel de cours.** La dérivée d’un produit $uv$ est $u'v+uv'$. La dérivée de $\mathrm e^u$ est $u'\mathrm e^u$, et une exponentielle est toujours strictement positive. Pour calculer une intégrale entre deux bornes, on soustrait la valeur de la primitive en la borne inférieure à sa valeur en la borne supérieure.

### Q1

> [!INDICATION]
> Dériver séparément $4x-2$ et $\mathrm e^{1-x}$. Appliquer la règle du produit, puis mettre en facteur le terme commun.

> [!INDICATION]
> Pour le tableau de variations, chercher le zéro du facteur affine de $f'$. Calculer les ordonnées au début de l’intervalle et à ce zéro.

> [!INDICATION]
> Adopter la même démarche pour $f''$. Chercher un changement de signe pour repérer l’inflexion.

#### Solution

**a)** Les dérivées des facteurs sont $4$ et $-\mathrm e^{1-x}$, le signe moins provenant de la dérivée de l’exposant. La règle du produit donne

$$
f'(x)=4\mathrm e^{1-x}-(4x-2)\mathrm e^{1-x}
$$

En regroupant les termes,

$$
\boxed{f'(x)=(6-4x)\mathrm e^{1-x}}
$$

**b)** Le signe dépend de l’expression $6-4x$. Elle est positive avant $\frac32$, nulle à cette abscisse et négative ensuite. En évaluant la fonction aux deux abscisses utiles, on obtient

$$
f(0)=-2\mathrm e
$$

$$
f\!\left(\frac32\right)=4\mathrm e^{-1/2}
$$

La limite en $+\infty$ vaut $0$ d’après l’énoncé. Le tableau complet est donc

$$
\begin{array}{c|ccccc}
x & 0 & & \frac32 & & +\infty \\ \hline
f'(x) & & + & 0 & - & \\ \hline
f(x) & -2\mathrm e & \nearrow & 4\mathrm e^{-1/2} & \searrow & 0
\end{array}
$$

**c)** On applique encore la dérivation d’un produit, cette fois à $f'$.

$$
f''(x)=-4\mathrm e^{1-x}-(6-4x)\mathrm e^{1-x}
$$

$$
f''(x)=(4x-10)\mathrm e^{1-x}
$$

Le facteur $4x-10$ est négatif avant $\frac52$, nul en $\frac52$ et positif au-delà. **$f$ est donc concave sur $\left[0\,;\,\frac52\right]$ et convexe sur $\left[\frac52\,;\,+\infty\right[$.** Le changement de signe de $f''$ donne **un point d’inflexion à l’abscisse $\frac52$**.

> [!PIEGE]
> Préciser le changement de signe de $f''$ en plus de son annulation. C’est ce changement qui justifie le passage d’une concavité à une convexité.

### Q2

> [!INDICATION]
> Pour déterminer $a$ et $b$, commencer par dériver $F$. Comparer l’expression obtenue à $f$ après avoir simplifié par leur facteur commun.

> [!INDICATION]
> Pour l’intégrale, écrire les deux évaluations de la primitive séparément et conserver les exponentielles jusqu’au calcul de la valeur exacte.

#### Solution

**a)** Dans la forme proposée, $a$ et $b$ sont constants. En dérivant, on obtient

$$
F'(x)=a\mathrm e^{1-x}-(ax+b)\mathrm e^{1-x}
$$

$$
F'(x)=(-ax+a-b)\mathrm e^{1-x}
$$

On divise l’égalité $F'(x)=f(x)$ par $\mathrm e^{1-x}$ pour identifier les coefficients. Devant $x$, on a

$$
-a=4
$$

Les termes constants imposent

$$
a-b=-2
$$

En reportant la valeur de $a$ dans la seconde équation, on obtient les deux paramètres.

$$
\boxed{a=-4}
$$

$$
\boxed{b=-2}
$$

**b)** Par le théorème fondamental,

$$
I=F(8)-F\!\left(\frac32\right)
$$

Les évaluations aux bornes sont

$$
F(8)=-34\mathrm e^{-7}
$$

$$
F\!\left(\frac32\right)=-8\mathrm e^{-1/2}
$$

On soustrait la valeur en $\frac32$ à celle en $8$.

$$
\boxed{I=8\mathrm e^{-1/2}-34\mathrm e^{-7}}
$$

Le calcul donne environ $4{,}82124$, d’où au centième

$$
\boxed{I\approx4{,}82}
$$

### Q3

> [!INDICATION]
> Repérer de quel côté de l’intervalle se situe le départ $D$. Traduire sa hauteur en une valeur de la fonction.

> [!INDICATION]
> Utiliser l’intégrale pour l’aire du mur. Appliquer ensuite le pourcentage à peindre et comparer cette surface à ce qu’une bombe peut couvrir.

#### Solution

**a)** Le départ $D$ a pour abscisse $\frac32$. Sa hauteur est donnée en mètres par l’ordonnée.

$$
h_D=f\!\left(\frac32\right)\ \mathrm m
$$

$$
h_D=4\mathrm e^{-1/2}\ \mathrm m
$$

Au centimètre près, soit au centième de mètre,

$$
\boxed{h_D\approx2{,}43\ \mathrm m}
$$

**b)** Sur l’intervalle du profil, $4x-2$ est positif et l’exponentielle aussi. L’aire comprise entre la courbe, l’axe et les deux verticales de bord vaut donc $I$ en mètres carrés. L’artiste prévoit de peindre $75\,\%$ de cette aire, soit

$$
\mathcal A_{\text{peinte}}=0{,}75 I\ \mathrm{m}^2
$$

Avec $N$ bombes, la surface couverte doit atteindre la surface à peindre. Puisque chaque bombe couvre $0{,}8\ \mathrm{m}^2$, il faut

$$
N\ge\frac{0{,}75 I}{0{,}8}
$$

Ce quotient vaut environ $4{,}52$. Quatre bombes couvrent $3{,}2\ \mathrm{m}^2$ et cinq en couvrent $4\ \mathrm{m}^2$. La surface prévue est d’environ $3{,}62\ \mathrm{m}^2$. **Il faut donc cinq bombes.**

> [!METHODE]
> Quand le matériel s’achète à l’unité, traduire le besoin par une inégalité. L’arrondi à l’entier supérieur donne la plus petite quantité suffisante.

## Exercice 2

**Rappel de cours.** Deux vecteurs directeurs non colinéaires déterminent les directions d’un plan. Dans un repère orthonormé, le produit scalaire se calcule en additionnant les produits des coordonnées de même rang. Un vecteur non nul orthogonal à ces deux directions est normal au plan.

### Q1

> [!INDICATION]
> Former deux vecteurs de même origine à partir de $A$, $B$ et $C$. Comparer leurs deuxièmes coordonnées pour décider s’ils peuvent être proportionnels.

#### Solution

On soustrait les coordonnées du point d’origine à celles du point d’arrivée.

$$
\overrightarrow{AB}=\begin{pmatrix}1\\0\\-1\end{pmatrix}
$$

$$
\overrightarrow{AC}=\begin{pmatrix}-3\\4\\1\end{pmatrix}
$$

Le vecteur $\overrightarrow{AB}$ est non nul. Tout multiple de $\overrightarrow{AB}$ a une deuxième coordonnée nulle, alors que $\overrightarrow{AC}$ a une deuxième coordonnée égale à $4$. Les vecteurs sont donc non colinéaires. **Les trois points $A$, $B$ et $C$ ne sont pas alignés.** Ils définissent le plan $(ABC)$ utilisé ensuite.

### Q2

> [!INDICATION]
> Comparer $\overrightarrow{CD}$ et $\overrightarrow{AB}$. Utiliser le passage de $A$ à $D$ en deux étapes, par $C$.

> [!INDICATION]
> Relire l’ordre des sommets dans le nom du quadrilatère. Repérer quels côtés sont opposés et vérifier leur parallélisme.

#### Solution

**a)** Les coordonnées de $\overrightarrow{CD}$ sont $(4\,;\,0\,;\,-4)$. On en déduit

$$
\overrightarrow{CD}=4\overrightarrow{AB}
$$

La relation de Chasles permet d’écrire

$$
\overrightarrow{AD}=\overrightarrow{AC}+\overrightarrow{CD}
$$

Après substitution,

$$
\overrightarrow{AD}=\overrightarrow{AC}+4\overrightarrow{AB}
$$

La combinaison des deux directions du plan montre que $D\in(ABC)$. **Les quatre points sont coplanaires.**

**b)** Les vecteurs $\overrightarrow{AB}$ et $\overrightarrow{CD}$ sont colinéaires et non nuls. Les droites $(AB)$ et $(CD)$ sont parallèles, avec $C$ hors de $(AB)$. En suivant les sommets dans l’ordre $A$, $B$, $D$, $C$, les segments $[AB]$ et $[CD]$ apparaissent comme côtés opposés. **$ABDC$ est un trapèze de bases $[AB]$ et $[CD]$.**

### Q3

> [!INDICATION]
> Calculer les produits scalaires de $\vec n$ avec les deux vecteurs trouvés en Q1. Pour écrire l’équation du plan, utiliser leurs résultats et la présence du point $A$.

> [!INDICATION]
> Pour paramétrer $\Delta$, choisir un point de départ et un vecteur directeur en tenant compte de l’orthogonalité au plan.

> [!INDICATION]
> Remplacer $x$, $y$ et $z$ dans l’équation du plan par les expressions paramétriques. La valeur du paramètre donne à la fois les coordonnées de $I$ et le multiple de $\vec n$ qui mène de $S$ à $I$.

#### Solution

**a)** On vérifie l’orthogonalité aux deux directions du plan.

$$
\vec n\cdot\overrightarrow{AB}=2\times1+1\times0+2\times(-1)
$$

$$
\vec n\cdot\overrightarrow{AC}=2\times(-3)+1\times4+2\times1
$$

Ces deux calculs donnent $0$. Comme les vecteurs $\overrightarrow{AB}$ et $\overrightarrow{AC}$ sont non colinéaires et que $\vec n$ est non nul, **$\vec n$ est normal au plan $(ABC)$**.

**b)** Pour tout point $M(x\,;\,y\,;\,z)$ du plan, $\overrightarrow{AM}$ est orthogonal à $\vec n$. La condition s’écrit

$$
2(x-3)+(y+1)+2(z-1)=0
$$

L’équation cartésienne est donc

$$
\boxed{2x+y+2z=7}
$$

**c)** Les points de $\Delta$ s’obtiennent en partant de $S$ et en ajoutant un multiple de $\vec n$. Pour $t\in\mathbb R$, on obtient

$$
\boxed{\begin{pmatrix}x\\y\\z\end{pmatrix}=\begin{pmatrix}2+2t\\1+t\\4+2t\end{pmatrix}}
$$

**d)** Le paramètre de $I$ satisfait l’équation du plan.

$$
2(2+2t)+(1+t)+2(4+2t)=7
$$

En regroupant les termes,

$$
9t+6=0
$$

On trouve $t=-\frac23$. On reporte dans la représentation paramétrique.

$$
\boxed{I\left(\frac23\,;\,\frac13\,;\,\frac83\right)}
$$

Puisque $\overrightarrow{SI}=-\frac23\vec n$, sa norme est $\frac23$ fois celle de $\vec n$. Cette dernière vaut $\sqrt{2^2+1^2+2^2}$, soit $3$. Avec l’unité du repère,

$$
\boxed{SI=2\ \mathrm{cm}}
$$

> [!METHODE]
> Le projeté orthogonal sur un plan est à l’intersection de ce plan et de la droite normale passant par le point à projeter. Le paramètre peut être négatif. La longueur se calcule avec sa valeur absolue.

### Q4

> [!INDICATION]
> Vérifier que $H$ appartient à la droite $(CD)$, puis que le vecteur reliant $B$ à $H$ est orthogonal à la direction de $(CD)$.

> [!INDICATION]
> Repérer sur quelles droites se trouvent $B$ et $H$. Calculer aussi les longueurs des bases à partir des vecteurs déjà obtenus.

#### Solution

**a)** Le vecteur $\overrightarrow{CH}$ a pour coordonnées $(3\,;\,0\,;\,-3)$. Il vérifie

$$
\overrightarrow{CH}=\frac34\overrightarrow{CD}
$$

Donc $H$ appartient à $(CD)$. À partir du vecteur $\overrightarrow{BH}$, de coordonnées $(-1\,;\,4\,;\,-1)$, on calcule

$$
\overrightarrow{BH}\cdot\overrightarrow{CD}=(-1)\times4+4\times0+(-1)\times(-4)
$$

La somme vaut $0$. La droite $(BH)$ est donc perpendiculaire à $(CD)$ en $H$. **$H$ est le projeté orthogonal de $B$ sur $(CD)$.** La formule de la norme donne

$$
HB=\sqrt{(-1)^2+4^2+(-1)^2}\ \mathrm{cm}
$$

$$
\boxed{HB=3\sqrt2\ \mathrm{cm}}
$$

**b)** Le segment $[BH]$ joint les deux droites parallèles $(AB)$ et $(CD)$ et leur est perpendiculaire. Il donne la hauteur du trapèze. La norme de $\overrightarrow{AB}$ vaut $\sqrt2$, d’où $AB=\sqrt2\ \mathrm{cm}$. La proportion entre $\overrightarrow{AB}$ et $\overrightarrow{CD}$ donne $CD=4\sqrt2\ \mathrm{cm}$. On applique la formule du trapèze.

$$
\mathcal A_{ABDC}=\frac{AB+CD}{2}\times HB
$$

$$
\mathcal A_{ABDC}=\frac{\sqrt2+4\sqrt2}{2}\times3\sqrt2\ \mathrm{cm}^2
$$

$$
\boxed{\mathcal A_{ABDC}=15\ \mathrm{cm}^2}
$$

### Q5

> [!INDICATION]
> Identifier la distance de $S$ au plan de la base et reprendre l’aire calculée en Q4. Utiliser la formule du volume fournie.

#### Solution

Comme $I$ est le projeté de $S$ sur $(ABC)$, la longueur $SI$ est la hauteur de la pyramide.

$$
\mathcal V_{SABDC}=\frac13\mathcal A_{ABDC}\times SI
$$

$$
\mathcal V_{SABDC}=\frac13\times15\times2\ \mathrm{cm}^3
$$

$$
\boxed{\mathcal V_{SABDC}=10\ \mathrm{cm}^3}
$$

> [!METHODE]
> Dans le trapèze, la hauteur $HB$ joint les supports des bases parallèles. Pour la pyramide, la hauteur $SI$ joint le sommet au plan de la base. Identifier la figure concernée avant de substituer les longueurs.

## Exercice 3 — Partie A

**Rappel de cours.** Si $X$ compte les succès parmi $N$ épreuves de Bernoulli indépendantes de même paramètre $p$, alors $X$ suit la loi binomiale $\mathcal B(N\,;\,p)$. Son espérance est $Np$. Pour obtenir la probabilité d’un événement, on peut retrancher de $1$ la probabilité de son complémentaire.

### Q1

> [!INDICATION]
> Relier l’événement $I$ à la proportion donnée au début de l’exercice. Convertir le pourcentage en nombre décimal.

#### Solution

La donnée de $5{,}7\,\%$ correspond à $5{,}7$ sur $100$.

$$
\boxed{P(I)=0{,}057}
$$

### Q2

> [!INDICATION]
> Identifier une épreuve, son succès et la répétition de cette épreuve. Une fois les paramètres trouvés, utiliser la formule de l’espérance de la loi binomiale.

> [!INDICATION]
> Pour « aucune », imaginer toutes les issues qui doivent se produire simultanément. Pour « au moins deux », identifier les valeurs de $X$ dans l’événement complémentaire.

> [!INDICATION]
> Utiliser la fonction de probabilité binomiale cumulée de la calculatrice. Encadrer le seuil $0{,}9$ avec des cumuls à deux entiers consécutifs.

#### Solution

**a)** Pour un adulte prélevé, le succès est le fait d’avoir déjà été infecté. Sa probabilité est $0{,}057$. Le tirage assimilé à un tirage avec remise fournit $100$ épreuves indépendantes de même probabilité de succès. $X$ compte ces succès, donc

$$
\boxed{X\sim\mathcal B(100\,;\,0{,}057)}
$$

**b)** Avec ces paramètres,

$$
\mathbb E(X)=100\times0{,}057
$$

$$
\boxed{\mathbb E(X)=5{,}7}
$$

En répétant le prélèvement d’échantillons de taille $100$ dans les mêmes conditions, on trouverait en moyenne $5{,}7$ personnes ayant déjà été infectées par échantillon. Chaque comptage individuel reste un entier.

**c)** La probabilité d’un échec pour un adulte vaut $0{,}943$. Pour avoir $X=0$, les $100$ épreuves indépendantes doivent toutes avoir cette issue. Le produit des probabilités donne

$$
P(X=0)=0{,}943^{100}
$$

$$
\boxed{P(X=0)\approx0{,}0028}
$$

**d)** Le complément de « au moins deux » est « zéro ou un ». Pour obtenir exactement un succès, on a $100$ choix de sa position. Une position fixée impose un succès et $99$ échecs.

$$
P(X=1)=100\times0{,}057\times0{,}943^{99}
$$

On retranche les deux probabilités calculées à partir de leurs expressions exactes.

$$
P(X\ge2)=1-P(X=0)-P(X=1)
$$

$$
\boxed{P(X\ge2)\approx0{,}9801}
$$

**e)** Le cumul jusqu’à un entier $m$ est la somme des probabilités de $0$ à $m$ inclus.

$$
P(X\le m)=\sum_{k=0}^{m}\binom{100}{k}(0{,}057)^k(0{,}943)^{100-k}
$$

La calculatrice donne notamment

$$
P(X\le8)\approx0{,}8829
$$

$$
P(X\le9)\approx0{,}9408
$$

Le cumul en $8$ reste sous le seuil $0{,}9$. Celui en $9$ le dépasse. Quand $m$ augmente, l’événement « $X$ est au plus $m$ » s’agrandit et sa probabilité augmente ou reste égale. Ainsi tous les cumuls jusqu’à $8$ restent sous le seuil et **le plus petit entier qui convient est $9$**. La probabilité qu’un échantillon contienne au plus neuf personnes ayant déjà été infectées est d’environ $94{,}08\,\%$.

## Exercice 3 — Partie B

**Rappel de cours.** Dans un arbre, les probabilités des branches issues d’un même nœud s’additionnent à $1$. Pour calculer la probabilité d’un chemin complet, on multiplie ses poids. Les chemins distincts qui mènent au même événement terminal donnent des probabilités à additionner.

### Q1

> [!INDICATION]
> Placer en premier le statut d’infection. Pour chaque statut, associer la sensibilité ou la spécificité au bon résultat du test, puis compléter chaque paire de poids.

#### Solution

La branche vers $I$ a pour poids $0{,}057$, donc celle vers $\overline I$ a pour poids $0{,}943$. La sensibilité donne la probabilité d’un test positif chez une personne ayant déjà été infectée.

$$
P(T\mid I)=0{,}8
$$

La spécificité donne la probabilité d’un test négatif chez une personne qui n’a pas été infectée.

$$
P(\overline T\mid\overline I)=0{,}99
$$

La spécificité de $0{,}99$ implique que $1\,\%$ des personnes jamais infectées ont un test positif. On retient donc les données chiffrées du test, qui contredisent la phrase de l’énoncé selon laquelle un test positif prouve une infection passée.

On complète à $1$ à chaque nœud. L’arbre pondéré est

```text
Racine
|-- 0,057 --> I
|   |-- 0,80 --> T
|   \-- 0,20 --> non T
\-- 0,943 --> non I
    |-- 0,01 --> T
    \-- 0,99 --> non T
```

> [!PIEGE]
> La spécificité se place sur la branche vers un test négatif à partir de $\overline I$. Son complément pondère la branche des faux positifs.

### Q2

> [!INDICATION]
> Relever les deux chemins aboutissant à $T$. Calculer la probabilité de chacun et additionner les résultats.

#### Solution

Un test positif provient soit d’un adulte déjà infecté, soit d’un adulte qui ne l’a jamais été. Les deux chemins qui se terminent en $T$ ont pour probabilités

$$
P(I\cap T)=0{,}057\times0{,}8
$$

$$
P(\overline I\cap T)=0{,}943\times0{,}01
$$

En additionnant ces deux probabilités par la formule des probabilités totales, on obtient

$$
P(T)=0{,}0456+0{,}00943
$$

$$
\boxed{P(T)=0{,}05503}
$$

### Q3

> [!INDICATION]
> Dans « sachant que son test est positif », repérer l’événement qui définit le groupe de référence. Au numérateur, sélectionner les membres de ce groupe qui satisfont aussi l’événement recherché.

#### Solution

Les adultes dont le test est positif constituent le groupe de référence $T$. Ceux qui ont déjà été infectés parmi eux constituent $I\cap T$.

$$
P(I\mid T)=\frac{P(I\cap T)}{P(T)}
$$

$$
P(I\mid T)=\frac{0{,}0456}{0{,}05503}
$$

$$
\boxed{P(I\mid T)\approx0{,}8286}
$$

Cela représente environ $82{,}86\,\%$ des adultes de cette population dont le test est positif.

## Exercice 3 — Partie C

### Q1

> [!INDICATION]
> Donner un nom à la proportion d’individus déjà infectés dans le nouveau groupe. Reprendre la formule des probabilités totales en remplaçant les poids de la première bifurcation.

#### Solution

On appelle $p$ la probabilité qu’un individu de ce groupe ait déjà été infecté. La branche vers les personnes qui n’ont pas été infectées a alors un poids $1-p$. Le test a la même sensibilité et la même spécificité qu’en partie B. Les deux chemins vers un test positif donnent

$$
P(T)=0{,}8p+0{,}01(1-p)
$$

On remplace $P(T)$ par la proportion observée, $0{,}2944$.

$$
0{,}2944=0{,}01+0{,}79p
$$

$$
0{,}2844=0{,}79p
$$

Ainsi,

$$
\boxed{p=0{,}36}
$$

Dans ce groupe, un individu choisi au hasard a donc une probabilité de **$36\,\%$** d’avoir déjà été infecté.

## Exercice 4

**Rappel de cours.** Une suite décroissante et minorée converge vers une limite réelle. Pour étudier une suite donnée par une intégrale dont la borne varie avec $n$, la relation de Chasles permet de comparer deux termes consécutifs.

### Q1

> [!INDICATION]
> Chercher une suite strictement décroissante de limite positive. On peut partir d’une suite géométrique convergeant vers zéro et lui ajouter une constante.

#### Solution

Soit la suite définie sur $\mathbb N$ par

$$
w_n=1+\left(\frac12\right)^n
$$

La suite géométrique de terme général $(\frac12)^n$ est strictement décroissante et positive, donc $(w_n)$ est strictement décroissante et minorée par $1$. En particulier, $0$ est un minorant. Comme $(\frac12)^n$ tend vers $0$, on a

$$
\lim_{n\to+\infty}w_n=1
$$

**L’affirmation 1 est fausse.**

### Q2

> [!INDICATION]
> Diviser chaque terme du numérateur du majorant par $7^n$. Étudier la limite des deux puissances obtenues en tenant compte du signe devant chacune.

#### Solution

Le majorant se réécrit de la manière suivante.

$$
u_n\le-\left(\frac97\right)^n+\left(\frac37\right)^n
$$

Comme $\frac97>1$, la puissance $\left(\frac97\right)^n$ tend vers $+\infty$. Comme $0<\frac37<1$, la puissance $\left(\frac37\right)^n$ tend vers $0$. Le signe moins devant la première puissance entraîne donc que le majorant tend vers $-\infty$.

Pour tout réel fixé, le majorant est au-dessous de ce réel à partir d’un certain rang. Alors $u_n$ est lui aussi au-dessous, par l’inégalité de l’énoncé. Ainsi **l’affirmation 2 est vraie**.

$$
\boxed{\lim_{n\to+\infty}u_n=-\infty}
$$

### Q3

> [!INDICATION]
> Lister les valeurs parcourues par `i` dans la boucle avec `N` valant $4$. Écrire la valeur de `U` après chaque mise à jour.

#### Solution

Le programme de l’énoncé est le suivant.

```python
def terme(N):
    U = 1
    for i in range(N):
        U = U + i
    return U
```

Avec `N` valant $4$, `range(N)` fournit les quatre entiers de $0$ à $3$. La variable `U` démarre à $1$, puis elle est actualisée à chaque tour.

$$
\begin{array}{l|cccc}
\text{Indice }\mathtt{i} & 0 & 1 & 2 & 3 \\ \hline
\text{Valeur de }\mathtt{U}\text{ après l’ajout} & 1 & 2 & 4 & 7
\end{array}
$$

L’instruction `return U` s’exécute après la boucle. **`terme(4)` renvoie $7$ et l’affirmation 3 est vraie.**

### Q4

> [!INDICATION]
> Calculer la somme totale pour le prix A. Pour le prix B, écrire le montant du premier jour comme une puissance de $2$ et déterminer l’exposant au dernier jour.

#### Solution

Le prix A verse $1\,000$ euros chacun des $15$ jours. Son montant total est

$$
S_A=15\,000\ \text{euros}
$$

Pour le prix B, le premier versement est $2^0$ euro. Le quinzième est donc $2^{14}$ euros. On note $S$ la somme de ces puissances de $2$.

$$
S=1+2+2^2+\cdots+2^{14}
$$

Multiplier par $2$ donne

$$
2S=2+2^2+\cdots+2^{14}+2^{15}
$$

En soustrayant $S$ de $2S$, tous les termes intermédiaires se simplifient.

$$
S=2^{15}-1
$$

Le prix B totalise $32\,767$ euros. Il est donc plus élevé que le prix A. **L’affirmation 4 est fausse.**

### Q5

> [!INDICATION]
> Écrire $v_{n+1}-v_n$ et utiliser la relation de Chasles. Étudier ensuite le signe de $\ln x$ sur le nouvel intervalle.

#### Solution

Pour $n\ge1$, l’intégrale de $1$ à $n+1$ est la somme de l’intégrale de $1$ à $n$ et de celle de $n$ à $n+1$. La première se simplifie dans la différence.

$$
v_{n+1}-v_n=\int_n^{n+1}\ln x\,\mathrm dx
$$

Sur $[n\,;\,n+1]$, $x\ge1$ et $\ln x\ge0$. Comme les bornes sont dans l’ordre croissant, l’intégrale de cette fonction positive ou nulle est positive ou nulle.

$$
v_{n+1}-v_n\ge0
$$

Cette inégalité vaut pour tout $n\ge1$. **La suite $(v_n)$ est croissante et l’affirmation 5 est vraie.**

## Bilan

- **Relier deux courbes successives de dérivées** (exercice 1, partie A, Q3) — Faire correspondre les variations de l’une au signe de l’autre.
- **Exploiter un profil au-dessus de l’axe** (exercice 1, partie B, Q2 et Q3) — Contrôler le signe de la fonction, intégrer, puis traduire l’aire en quantité de matériel.
- **Trouver une distance par projection** (exercice 2, Q3 et Q4) — Vérifier l’appartenance du projeté au support et l’orthogonalité du segment qui y mène.
- **Déterminer un seuil binomial** (exercice 3, partie A, Q2 e) — Comparer les probabilités cumulées en deux entiers consécutifs.
- **Calculer une probabilité après un test** (exercice 3, partie B, Q2 et Q3) — Pondérer les chemins de l’arbre et diviser la probabilité de l’intersection par celle de l’événement qui conditionne.
- **Justifier la croissance d’une suite définie par une intégrale** (exercice 4, Q5) — Calculer la différence de deux termes voisins par la relation de Chasles, puis établir son signe.
