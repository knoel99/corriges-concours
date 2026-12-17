# DNB Générale — Mathématiques (septembre) 2023 · Corrigé guidé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | GPT-6.2 Sol | ultra · standard | non renseignée | — |
| Révision | GPT-6.3 Astra | ultra · standard | 15/12/2026 | [voir le diff](https://github.com/knoel99/corriges-concours/commit/cf393a4eee0deb7dcfd327b20a76e8521b70ff0e#diff-3dfe300c35c83c61d39b8010cc6a8461c6cf9636aabf06a75b4ab7cd657a575b) |

## Présentation du sujet

L’épreuve dure 2 heures et compte 100 points. Elle commence par un QCM sur les nombres et la géométrie, puis fait lire des scripts Scratch et reconnaître une transformation. Les deux problèmes suivants mobilisent les fonctions affines, les statistiques, les volumes, les pourcentages et la vitesse moyenne. Le dernier exercice combine Pythagore, trigonométrie, Thalès et calcul d’aire.

Les quatre premières questions du QCM et les calculs de tarifs permettent d’avancer rapidement. Dans le dernier exercice, on peut traiter la question de Thalès dès qu’on connaît $AB$, même si le calcul de l’angle ou de $HC$ bloque. Garder quelques minutes pour vérifier unités, arrondis et justifications. Pour utiliser ce corrigé, chercher d’abord, lire une indication en cas de blocage, puis reprendre le calcul avant d’ouvrir la solution.

## Exercice 1 (20 points)

Dans ce QCM, une seule réponse est exacte pour chaque question. La copie porte le numéro et la réponse choisie. Les raisonnements ci-dessous servent à vérifier ces choix.

### Q1

> [!INDICATION]
> Diviser 84 par chacun des trois nombres proposés dans une même réponse. Observer les restes.

#### Solution

Un entier positif est un diviseur de 84 lorsque la division de 84 par cet entier donne un reste nul. On obtient les quotients entiers suivants.

$$
84\div 2=42
$$

$$
84\div 3=28
$$

$$
84\div 4=21
$$

**Réponse B.** Les diviseurs proposés sont 2, 3 et 4.

### Q2

> [!INDICATION]
> Dans un agrandissement, réfléchir à la façon dont le coefficient agit sur les trois dimensions d’un volume.

#### Solution

Si les longueurs sont multipliées par un coefficient $k$, les volumes sont multipliés par $k^3$. Ici le facteur de volume vaut

$$
2^3=8
$$

**Réponse B.** Il faut multiplier le volume de $SA'B'C'D'$ par 8.

> [!METHODE]
> Associer la puissance du coefficient à la grandeur mesurée. Les longueurs sont multipliées par $k$, les aires par $k^2$ et les volumes par $k^3$.

### Q3

> [!INDICATION]
> Remplacer chaque $x$ par $(-2)$ et effectuer le carré et le produit avant les additions et soustractions.

#### Solution

Pour $x=-2$, on évalue $(-2)^2 + 3\times(-2)-5$. Le carré est positif et le produit par 3 vaut $-6$. L’expression devient donc

$$
4-6-5=-7
$$

**Réponse C.**

### Q4

> [!INDICATION]
> Compter les numéros pairs parmi les huit issues de même probabilité.

#### Solution

Les cas favorables sont les tirages des boules 2, 4, 6 et 8. Dans une situation d’équiprobabilité, on divise le nombre de cas favorables par le nombre total de cas.

$$
\frac48=\frac12
$$

**Réponse A.** La probabilité vaut $\dfrac12$.

### Q5

> [!INDICATION]
> Sur la droite qui relie un sommet à son image, repérer de quel côté du centre se situe chacun des deux points.

> [!INDICATION]
> Comparer la taille du triangle image à celle du triangle de départ pour choisir la valeur absolue du rapport.

#### Solution

Sur la figure, $B$ et son image $E$ sont de part et d’autre du centre $O$. Le rapport d’homothétie est donc négatif. Le triangle image $DEF$ est plus grand que $ABC$, donc la valeur absolue du rapport dépasse 1. Parmi les choix proposés, seul $-2$ remplit les deux conditions.

**Réponse A.** Le rapport d’homothétie vaut **$-2$**.

## Exercice 2 (14 points)

Le bloc « losange » trace un motif. Les scripts qui l’appellent règlent ensuite le départ du motif suivant, par déplacement ou par changement d’orientation.

### Q1

> [!INDICATION]
> Compter les côtés tracés lors d’un passage dans la boucle, puis utiliser la longueur commune des côtés du losange.

#### Solution

Un passage dans la boucle trace deux côtés, car elle comporte deux blocs « avancer ». Le losange en a quatre, donc on exécute cette boucle deux fois. Chaque avance correspond à un côté de 50 pas.

| Ligne | Bloc complété |
| --- | --- |
| 3 | **répéter 2 fois** |
| 6 | **avancer de 50 pas** |

Les rotations successives de $60^\circ$ et $120^\circ$ du script orientent le lutin pour tracer le côté suivant. Sur les deux répétitions, elles totalisent $360^\circ$. Le lutin termine ainsi le tracé dans son orientation de départ.

> [!METHODE]
> Pour compléter une boucle de tracé, isoler ce que réalise un seul passage, puis déterminer combien de passages produisent le motif complet.

### Q2

> [!INDICATION]
> Comparer les instructions qui suivent l’appel au bloc « losange ». Repérer la distance du déplacement horizontal et un éventuel changement d’ordonnée.

#### Solution

Après le tracé d’un losange, le lutin retrouve sa position et son orientation de départ. Son orientation est alors $90^\circ$ dans les trois scripts, ce qui correspond à la droite. Le stylo est relevé pour le déplacement vers le motif suivant.

| Script | Déplacement entre deux tracés | Figure |
| --- | --- | --- |
| 1 | Avance de 50 pas vers la droite. Les losanges se touchent. | **C** |
| 2 | Avance de 100 pas vers la droite. Les losanges sont plus espacés. | **A** |
| 3 | Avance de 50 pas vers la droite et augmente l’ordonnée de 30. Les losanges montent vers la droite. | **B** |

### Q3

> [!INDICATION]
> Repérer le sommet commun autour duquel le programme dessine ses six losanges.

> [!INDICATION]
> Lire le bloc « tourner » et suivre le déplacement d’un sommet pour vérifier le sens du passage entre les deux losanges.

#### Solution

Les losanges EDCF et ABCD se suivent dans le sens de la rotation du script. Le sommet commun C reste fixe. La demi-droite $[CE)$ est envoyée sur $[CA)$ en tournant de $60^\circ$ dans le sens des aiguilles d’une montre. La même rotation envoie D sur B et F sur D.

La transformation est donc **la rotation de centre $C$, d’angle $60^\circ$ dans le sens des aiguilles d’une montre**.

La symétrie axiale d’axe $(CD)$ convient également. Elle fixe C et D, échange E avec A et F avec B.

## Exercice 3 (22 points)

Le prix d’une sortie dépend du nombre d’entrées. Avec l’abonnement, le total ajoute un montant fixe à la part proportionnelle. Les questions sur la fréquentation et le volume utilisent leurs propres données.

### Q1

> [!INDICATION]
> Pour a, multiplier le prix d’une entrée par le nombre d’entrées.

> [!INDICATION]
> Pour b, calculer d’abord le coût des entrées au tarif réduit, puis ajouter la carte annuelle une seule fois.

#### Solution

**a.** Le montant à payer est $10\times 5{,}90$ euros, soit **59 €**.

**b.** Les dix entrées coûtent à elles seules 44 €. Avec la carte annuelle, le montant à payer est $30+10\times 4{,}40$ euros, soit **74 €**.

### Q2

> [!INDICATION]
> Remplacer le nombre d’entrées utilisé dans les calculs précédents par $x$. Identifier le montant qui reste fixe.

#### Solution

Pour le tarif A, le coût est proportionnel au nombre d’entrées. Le coefficient $5{,}90$ est le prix d’une entrée.

$$
\boxed{f(x)=5{,}90x}
$$

Pour le tarif B, le prix de chaque entrée vaut $4{,}40$ euros. Le montant de la carte est le terme constant de la fonction affine.

$$
\boxed{g(x)=4{,}40x+30}
$$

### Q3

> [!INDICATION]
> Pour a, ramener les termes en $x$ dans le même membre de l’équation, puis isoler $x$.

> [!INDICATION]
> Pour b, expliquer ce que représente la solution lorsque chaque membre est un prix total.

#### Solution

**a.** On soustrait $4{,}40x$ aux deux membres de l’équation.

$$
1{,}50x=30
$$

Le coefficient $1{,}50$ est non nul. On peut diviser les deux membres par ce nombre.

$$
x=\frac{30}{1{,}50}
$$

On obtient l’unique solution **$x=20$**.

**b.** Le membre de gauche représente le prix au tarif A et celui de droite le prix au tarif B. Les montants coïncident pour **20 entrées**. Par exemple, $20\times 5{,}90$ donne un prix commun de 118 €.

> [!METHODE]
> On retrouve le seuil en cherchant combien d’entrées sont nécessaires pour que l’économie de 1,50 € par entrée au tarif B couvre exactement le prix de la carte.

### Q4

> [!INDICATION]
> Pour a, traiter les douze mois comme douze valeurs d’une même série. Calculer leur somme avant de diviser.

> [!INDICATION]
> Pour b, repérer les deux valeurs extrêmes dans le tableau et calculer leur écart.

#### Solution

**a.** En additionnant les douze nombres d’entrées, on obtient un total annuel de $144\,600$ entrées. On divise cette somme par le nombre de valeurs, soit 12.

$$
m=\frac{144\,600}{12}
$$

La moyenne est de **12 050 entrées par mois**.

**b.** L’étendue est le maximum moins le minimum. Octobre a accueilli $13\,800$ entrées, et septembre $10\,200$.

$$
13\,800-10\,200=3\,600
$$

L’étendue est de **3 600 entrées**.

### Q5

> [!INDICATION]
> Calculer l’aire du fond rectangulaire de la piscine, puis utiliser sa profondeur.

#### Solution

Le volume d’un pavé droit se calcule en multipliant l’aire de sa base par sa hauteur. Ici la base est le fond de la piscine, dont l’aire vaut $50\times 25\ \mathrm{m}^2$. En multipliant cette aire par la profondeur de 3 m, on obtient

$$
V=50\times 25\times 3\ \mathrm{m}^3
$$

La piscine étant pleine, la vidange évacue **3 750 m³ d’eau**.

## Exercice 4 (20 points)

Le problème du funiculaire demande trois quotients à interpréter. La réduction se rapporte au prix initial, la vitesse à la durée du trajet et la pente à la distance horizontale.

### Q1

> [!INDICATION]
> Pour a, choisir les deux tarifs individuels d’un aller-retour. Calculer séparément le coût pour les adultes et celui pour les enfants.

> [!INDICATION]
> Pour b, vérifier que l’effectif total atteint le seuil du tarif de groupe, puis relever les prix de l’aller-retour pour ce tarif.

> [!INDICATION]
> Pour c, rapporter l’économie réalisée au montant initial payé au tarif individuel.

#### Solution

**a.** Les enfants ont entre 6 et 10 ans, dans la tranche d’âge de 5 à 11 ans du tarif enfant. Le montant $P_{\mathrm{ind}}$ est

$$
P_{\mathrm{ind}}=(12\times 10+8\times 8)\ \text{euros}
$$

Le groupe paie **184 €** au tarif individuel.

**b.** On compte 20 personnes en tout. Le tarif de groupe s’applique à partir de 20 personnes, adultes et enfants compris. Le montant $P_{\mathrm{groupe}}$ est

$$
P_{\mathrm{groupe}}=(12\times 8{,}50+8\times 7)\ \text{euros}
$$

Le groupe paie **158 €** à ce tarif.

**c.** La différence entre ces deux prix est de 26 €. Le taux de réduction $r$ vaut

$$
r=\frac{P_{\mathrm{ind}}-P_{\mathrm{groupe}}}{P_{\mathrm{ind}}}
$$

$$
r=\frac{26}{184}
$$

Ce taux correspond à une **réduction d’environ 14,13 %**.

### Q2

> [!INDICATION]
> Convertir toute la durée en secondes pour obtenir directement une vitesse en mètres par seconde.

#### Solution

Huit minutes représentent $8\times 60$ secondes. En ajoutant 45 secondes, on obtient une durée de $525\ \mathrm{s}$. On divise ensuite la distance par la durée.

$$
v_{\mathrm{moy}}=\frac{448{,}5}{525}\ \mathrm{m/s}
$$

Le quotient vaut environ $0{,}8543\ \mathrm{m/s}$. Le chiffre des millièmes est 4, donc la vitesse moyenne arrondie au centième est **0,85 m/s**.

### Q3

> [!INDICATION]
> Écrire le pourcentage sous forme décimale, puis isoler la distance du dénominateur dans la définition de la pente.

#### Solution

Le dénivelé est $BC$ et la distance horizontale cherchée est $AC$. On note $p$ la pente.

$$
p=\frac{BC}{AC}
$$

En multipliant par $AC$ puis en divisant par $p$, on obtient

$$
AC=\frac{BC}{p}
$$

Avec $BC$ de 50 m et une pente de $0{,}25$, le calcul est

$$
\boxed{AC=\frac{50}{0{,}25}\ \mathrm{m}}
$$

La longueur horizontale est de **200 m**. On retrouve le résultat en remarquant que 50 m représentent un quart de la distance horizontale.

## Exercice 5 (24 points)

Le carré au point H code un angle droit avec la droite $(BC)$. Il donne deux triangles rectangles, ABH et AHC, qui servent à calculer des longueurs et un angle. Le parallélisme de $(MN)$ et $(BC)$ fournit une relation utile pour calculer $AN$.

### Q1

> [!INDICATION]
> Utiliser la position de $M$ entre $A$ et $B$ pour combiner les deux longueurs du même segment.

#### Solution

Comme $M$ appartient à $[AB]$, les longueurs $AM$ et $MB$ s’additionnent.

$$
AB=AM+MB
$$

En ajoutant $2{,}7$ et $2{,}5$, on trouve **$AB=5{,}2\ \mathrm{cm}$**.

### Q2

> [!INDICATION]
> Repérer le triangle rectangle qui contient $AB$ et $BH$. Quel côté est son hypoténuse ?

#### Solution

Le codage de la figure donne $(AH)\perp(BC)$. Comme B et H appartiennent à la droite $(BC)$, le triangle ABH est rectangle en H. Son hypoténuse est $[AB]$. Le théorème de Pythagore donne

$$
AB^2=AH^2+BH^2
$$

$$
AH^2=5{,}2^2-2^2
$$

La différence est $23{,}04\ \mathrm{cm}^2$. Comme $AH$ est une longueur, on prend la racine carrée positive. On obtient **$AH=4{,}8\ \mathrm{cm}$**.

### Q3

> [!INDICATION]
> Depuis le sommet $C$, identifier le rôle de $AH$ et celui de $AC$ dans le triangle rectangle $AHC$.

> [!INDICATION]
> Choisir le rapport trigonométrique qui utilise ces deux côtés, puis utiliser la touche inverse correspondante en mode degrés.

#### Solution

Dans le triangle $AHC$ rectangle en $H$, $[AH]$ est opposé à l’angle $\widehat{ACH}$ et $[AC]$ est l’hypoténuse. On choisit donc le sinus.

$$
\sin\bigl(\widehat{ACH}\bigr)=\frac{AH}{AC}
$$

$$
\sin\bigl(\widehat{ACH}\bigr)=\frac{4{,}8}{8{,}5}
$$

La touche $\sin^{-1}$ de la calculatrice, en mode degrés, donne environ $34{,}38^\circ$. **Au degré près, $\widehat{ACH}\approx 34^\circ$.**

### Q4

> [!INDICATION]
> Les deux longueurs $AH$ et $AC$ sont connues. Utiliser le théorème qui relie les trois côtés du triangle rectangle.

#### Solution

Dans $AHC$ rectangle en $H$, on isole le carré de $HC$ dans la relation de Pythagore.

$$
HC^2=AC^2-AH^2
$$

$$
HC^2=8{,}5^2-4{,}8^2
$$

La différence vaut $49{,}21\ \mathrm{cm}^2$. La longueur exacte est $\sqrt{49{,}21}\ \mathrm{cm}$, soit environ $7{,}015\ \mathrm{cm}$. **Au centimètre près, $HC\approx 7\ \mathrm{cm}$.**

> [!METHODE]
> Les longueurs connues permettent ici de travailler jusqu’à la racine carrée sans arrondi. Conserver cette valeur exacte pour le calcul d’aire.

### Q5

> [!INDICATION]
> Utiliser le parallélisme de $(MN)$ et $(BC)$ pour relier les longueurs des triangles $AMN$ et $ABC$.

> [!INDICATION]
> Dans chaque rapport, mettre la longueur du petit triangle au numérateur et la longueur correspondante du grand triangle au dénominateur.

#### Solution

Les points A, M, B sont alignés et les points A, N, C le sont aussi. Puisque $(MN)$ est parallèle à $(BC)$, le théorème de Thalès donne

$$
\frac{AN}{AC}=\frac{AM}{AB}
$$

En multipliant les deux membres par $AC$, on obtient

$$
AN=\frac{AC\times AM}{AB}
$$

$$
AN=\frac{8{,}5\times 2{,}7}{5{,}2}\ \mathrm{cm}
$$

Cela donne environ $4{,}41\ \mathrm{cm}$. **L’affirmation est fausse, car $AN$ dépasse 4 cm.**

### Q6

> [!INDICATION]
> Prendre $HC$ comme base. Chercher la hauteur issue de $A$ qui lui est perpendiculaire.

#### Solution

Comme $(AH)$ est perpendiculaire à $(HC)$, la hauteur relative à la base $HC$ vaut $AH$. En gardant la valeur exacte de la base, on obtient

$$
\mathcal{A}=\frac{HC\times AH}{2}
$$

$$
\boxed{\mathcal{A}=2{,}4\sqrt{49{,}21}\ \mathrm{cm}^2}
$$

L’aire du triangle est d’environ **16,84 cm²**.

## Bilan

- Dans Scratch, suivre le lutin à la fin d’une boucle. Sa position et son orientation déterminent où et comment commence le prochain motif.
- Dans un problème de tarifs, distinguer le coût fixe du prix par unité. Pour calculer un taux de réduction, diviser l’économie par le prix initial.
- Avant une division, vérifier les unités et identifier la grandeur au dénominateur. Pour la pente, c’est la distance horizontale. Pour une vitesse en m/s, c’est la durée en secondes.
- En géométrie, relever les codages avant de choisir un théorème. Un angle droit permet d’utiliser Pythagore ou la trigonométrie selon la grandeur cherchée. Des droites parallèles avec les alignements voulus permettent d’appliquer Thalès. Garder les longueurs exactes jusqu’au dernier calcul.
