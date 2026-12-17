# DNB Générale — Mathématiques — Nouvelle-Calédonie février 2022 · Corrigé guidé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | GPT-6.2 Sol | max · standard | non renseignée | — |
| Révision | GPT-6.3 Astra | ultra · standard | 15/12/2026 | [voir le diff](https://github.com/knoel99/corriges-concours/commit/1b5690d75ef430474f3d83505777fd6d260aa8cc#diff-63dab758f64185131829051522929edd6374841577d6c86d7ae74717bbdad5a3) |

## Présentation du sujet

Cette épreuve de 2 heures sur 100 points comporte sept exercices indépendants. Les trois premiers évaluent le calcul numérique et littéral, le tableur, la géométrie de la sphère et les statistiques. La construction géométrique et l'étude des tarifs concentrent les raisonnements en plusieurs étapes. Les deux derniers exercices portent sur des lancers de dé et sur un tracé programmé dans Scratch.

Les affirmations, le QCM, les relevés de vent et les lancers de dé offrent plusieurs questions courtes. Prévoir du temps pour la figure de géométrie, les tracés sur le graphique et les deux boucles Scratch. Les pages 7 et 8 de l'annexe sont à rendre avec la copie. La calculatrice en mode examen ou sans mémoire de type collège est autorisée.

## Exercice 1 — VRAI ou FAUX (12 points)

On doit justifier chacune des trois réponses. Une comparaison de grandeurs demande une unité commune. Pour réfuter une affirmation donnée pour tout nombre, un seul contre-exemple suffit.

### Q1

> [!INDICATION]
> Exprime les deux vitesses dans la même unité avant de les comparer.

> [!INDICATION]
> À vitesse constante, combien de mètres sont parcourus en une heure ? Convertis ensuite cette distance en kilomètres.

#### Solution

Une heure compte $3\,600$ secondes. On multiplie donc la vitesse en mètres par seconde par $3\,600$ pour l'obtenir en mètres par heure, puis on divise par $1\,000$ pour l'exprimer en kilomètres par heure.

$$
\frac{3\,600}{1\,000} = 3{,}6
$$

La vitesse du son en kilomètres par heure est alors donnée par

$$
340{,}29 \times 3{,}6 = 1\,225{,}044.
$$

L'avion vole à $1\,200$ km/h. **L'affirmation est fausse**, car l'avion est moins rapide que le son.

### Q2

> [!INDICATION]
> Distribue le facteur $4$ à chacun des deux termes entre parenthèses, puis réduis l'expression.

> [!INDICATION]
> Après avoir simplifié le membre de gauche, cherche une valeur de $x$ pour laquelle les deux membres diffèrent.

#### Solution

Par distributivité,

$$
4(4x-4)+16 = 16x-16+16.
$$

Les termes constants se compensent. Le membre de gauche se réduit à $16x$. Pour $x=2$, les deux membres donnent respectivement

$$
16\times 2 = 32
$$

et

$$
16\times 2^2 = 64.
$$

**L'affirmation est fausse.**

> [!PIEGE]
> Pour réfuter « pour tout $x$ », il faut une valeur qui donne des résultats différents. Un essai qui vérifie l'égalité renseigne seulement sur la valeur testée.

### Q3

> [!INDICATION]
> Pour qu'une décomposition soit en facteurs premiers, examine chaque facteur proposé. Utilise un critère de divisibilité pour l'un d'entre eux.

#### Solution

Un nombre premier a exactement deux diviseurs positifs, 1 et lui-même. La somme des chiffres de 33 vaut 6, donc 33 est divisible par 3.

$$
33 = 3\times 11
$$

Le produit proposé vaut bien $429$. En remplaçant $33$ par son produit, on obtient

$$
429 = 3\times 11\times 13.
$$

Les nombres 3, 11 et 13 sont premiers. **L'affirmation est fausse** puisque le facteur 33 est composé.

## Exercice 2 — QCM (12 points)

Sur la copie, il suffit d'indiquer le numéro de chaque question et la lettre choisie. Les calculs et rappels ci-dessous permettent de contrôler chaque choix.

### Q1

> [!INDICATION]
> Repère les propositions qui commencent par le signe égal. Laquelle additionne les valeurs des trois cellules de la plage ?

#### Solution

Une formule commence par le signe égal. Le caractère « deux-points » relie la première à la dernière cellule de la plage. La plage de A1 à C1 comprend donc les trois cellules demandées et la fonction « somme » additionne leur contenu.

**Réponse A** · `=somme(A1:C1)`

### Q2

> [!INDICATION]
> Retrouve la somme des six valeurs à partir de la moyenne, puis retranche la somme des cinq valeurs connues.

#### Solution

La moyenne est la somme des valeurs divisée par leur nombre. On multiplie donc la moyenne par l'effectif total.

$$
11\times 6 = 66
$$

Les valeurs déjà connues ont pour somme

$$
15+10+13+9+10 = 57.
$$

Il manque $66-57$, soit $9$. **Réponse A.**

### Q3

> [!INDICATION]
> Pense à la grandeur qui reste constante lorsqu'on se déplace le long de l'équateur.

#### Solution

Un parallèle est un cercle de latitude constante sur le globe. L'équateur est le cercle de latitude $0^\circ$. Les méridiens relient les deux pôles.

**Réponse C** · Un parallèle

### Q4

> [!INDICATION]
> Avant d'appliquer la formule du volume, calcule le rayon à partir du diamètre. Garde $\pi$ dans le résultat exact.

#### Solution

Le rayon est la moitié du diamètre. En centimètres, on a

$$
R = \frac{6}{2}.
$$

Le rayon vaut donc $3$ cm. Le volume $V$ d'une boule de rayon $R$ est donné par

$$
V = \frac{4\pi R^3}{3}.
$$

$$
V = \frac{4\pi\times 27}{3}\ \mathrm{cm}^3
$$

**Réponse A** · $36\pi\ \mathrm{cm}^3$. La réponse B donne une approximation décimale.

## Exercice 3 — Le vent (12 points)

L'effectif d'une valeur est son nombre d'apparitions. La fréquence est le quotient de cet effectif par l'effectif total. La médiane se détermine à partir des rangs dans la série ordonnée.

### Q1

> [!INDICATION]
> Compte séparément les occurrences de chaque vitesse et vérifie que tous les jours ont été comptés. Divise ensuite chaque effectif par le nombre total de jours.

#### Solution

Les cinq relevés à $15$ nœuds correspondent aux jours 2, 5, 9, 14 et 15. On compte de la même façon pour les autres vitesses. Les quatre effectifs ont pour somme $15$.

Pour remplir la dernière ligne de l'annexe, on multiplie chaque fréquence par 100 et on arrondit à l'unité. Par exemple, le quotient $\frac{4}{15}$ représente environ $26{,}67\,\%$, soit **$27\,\%$ à l'unité près**.

```text
Vitesse du vent (en nœuds)     10   15   20   25
Nombre de jours                 3    5    4    3
Fréquence arrondie (en %)      20   33   27   20
```

### Q2

> [!INDICATION]
> Dans l'expression « supérieure ou égale à », le seuil est inclus. Additionne les effectifs des vitesses concernées avant de calculer le pourcentage.

#### Solution

On retient les relevés à $15$, $20$ et $25$ nœuds. Le nombre de jours concernés est

$$
5+4+3 = 12.
$$

La proportion de jours concernés est donc

$$
\frac{12}{15} = 80\,\%.
$$

**À 13 heures, le vent atteignait au moins 15 nœuds lors de 80 % des jours observés.**

> [!METHODE]
> Pour regrouper des catégories, les effectifs donnent le calcul exact. Une somme de pourcentages déjà arrondis peut accumuler des écarts d'arrondi.

### Q3

> [!INDICATION]
> Détermine le rang du relevé central. Dans le tableau de la Q1, cumule les effectifs de la plus petite à la plus grande vitesse jusqu'à atteindre ce rang.

#### Solution

L'effectif total est impair. Dans une série ordonnée de $15$ valeurs, la médiane occupe le rang

$$
\frac{15+1}{2} = 8.
$$

Les trois premiers rangs correspondent à $10$ nœuds. Les cinq rangs suivants, du quatrième au huitième inclus, correspondent à $15$ nœuds. La huitième valeur laisse sept relevés de chaque côté d'elle dans la liste. **La vitesse médiane est de 15 nœuds.**

## Exercice 4 — Construction (20 points)

La première question utilise les trois longueurs données. La suite s'appuie sur la réciproque du théorème de Pythagore, la trigonométrie dans un triangle rectangle et le théorème de Thalès.

### Q1

> [!INDICATION]
> Trace d'abord un côté connu. Pour trouver le troisième sommet, représente au compas les points situés à la bonne distance de chaque extrémité.

#### Solution

1. Tracer à la règle le segment $[MW]$ de $6$ cm.
2. Tracer un arc de centre $M$ et de rayon $7{,}5$ cm. Les points de cet arc sont tous à la distance demandée de $M$.
3. Tracer un arc de centre W et de rayon 4,5 cm du même côté de $(MW)$. Placer B à la rencontre des deux arcs.
4. Tracer $[MB]$ et $[WB]$.

**Le point $B$ vérifie les deux distances imposées.** Les deux choix possibles de part et d'autre de $(MW)$ donnent des triangles symétriques.

### Q2

> [!INDICATION]
> Identifie le côté le plus long. Vérifie si son carré est égal à la somme des carrés des deux autres côtés.

#### Solution

Le plus long côté du triangle $MWB$ est $[MB]$, de longueur $7{,}5$ cm. Avec les longueurs exprimées en centimètres, on obtient

$$
7{,}5^2 = 56{,}25
$$

et

$$
6^2+4{,}5^2 = 56{,}25.
$$

Ainsi, $MB^2=MW^2+WB^2$. Par la **réciproque** du théorème de Pythagore, **le triangle $MWB$ est rectangle en $W$**, le sommet opposé à $[MB]$.

> [!METHODE]
> Le théorème de Pythagore part d'un triangle rectangle pour relier des longueurs. Sa réciproque part de l'égalité entre les carrés des longueurs pour prouver que le triangle est rectangle.

### Q3

> [!INDICATION]
> Repère d'abord le sommet de l'angle $\widehat{BMW}$. Parmi les côtés de l'angle droit, identifie le côté opposé et le côté adjacent à cet angle.

> [!INDICATION]
> Utilise le rapport trigonométrique qui fait intervenir ces deux côtés et règle la calculatrice en degrés.

#### Solution

La lettre centrale de $\widehat{BMW}$ désigne le sommet M. Dans le triangle rectangle en W, le côté opposé à cet angle est $[WB]$ et le côté adjacent est $[MW]$. On calcule la tangente par le quotient de leurs longueurs.

$$
\tan\left(\widehat{BMW}\right) = \frac{WB}{MW}
$$

$$
\tan\left(\widehat{BMW}\right) = \frac{4{,}5}{6}
$$

Le rapport vaut $0{,}75$. La fonction $\tan^{-1}$ de la calculatrice, réglée en degrés, donne la mesure de l'angle.

$$
\widehat{BMW} \approx 36{,}87^\circ
$$

**La mesure au degré près est $37^\circ$.**

### Q4

> [!INDICATION]
> Pour placer F, mesure à partir de W. Après avoir tracé la parallèle par F, repère les deux triangles de sommet commun W.

> [!INDICATION]
> Écris les rapports de Thalès en associant les côtés portés par la même droite. Le rapport qui contient $WE$ doit être comparé à celui dont on connaît les deux longueurs.

#### Solution

**a)** Reporter 3 cm à partir de W sur le segment $[WB]$. Comme $WB$ mesure 4,5 cm, le point F obtenu est entre W et B.

**b)** À la règle et à l'équerre, mener par F la parallèle à $(MB)$. Elle rencontre $[WM]$ au point E.

**c)** Les points W, E et M sont alignés dans cet ordre. Les points W, F et B le sont aussi. Les droites $(EF)$ et $(MB)$ étant parallèles, le théorème de Thalès donne

$$
\frac{WE}{WM} = \frac{WF}{WB}.
$$

On multiplie les deux membres par $WM$ pour isoler la longueur recherchée.

$$
WE = \frac{WM\times WF}{WB}
$$

$$
WE = \frac{6\times 3}{4{,}5}\ \mathrm{cm}
$$

**On obtient $WE=4$ cm.**

> [!METHODE]
> Dans cette configuration, lire chaque rapport du petit triangle vers le grand. L'ordre doit rester le même d'un rapport à l'autre.

### Q5

> [!INDICATION]
> L'origine de la demi-droite est $M$. Compare la distance demandée à la longueur déjà tracée depuis cette origine pour savoir où placer $T$.

#### Solution

**a)** Sur la demi-droite $[MW)$, mesurer 10 cm à partir de M. Comme $MW$ mesure 6 cm, **T se place au-delà de W**. Prolonger le trait en conséquence.

**b)** À la règle, tracer le segment dont les extrémités sont $T$ et $B$.

### Q6

> [!INDICATION]
> Repère l'ordre des quatre points alignés. Calcule la distance entre W et T, puis utilise la position de W par rapport à E et T.

#### Solution

Les points sont alignés dans l'ordre M, E, W, T. Comme W est entre M et T, on retranche $MW$ de $MT$.

$$
WT = MT-MW
$$

$$
WT = (10-6)\ \mathrm{cm}
$$

La longueur $WT$ vaut 4 cm. Le trajet de E à T sur la droite passe par W, ce qui permet d'additionner deux longueurs.

$$
TE = TW+WE
$$

$$
TE = (4+4)\ \mathrm{cm}
$$

**La longueur $TE$ vaut 8 cm.**

## Exercice 5 — Le club (20 points)

Le tarif découverte est proportionnel au temps de cours. Le tarif personnalisé combine une somme fixe et une somme proportionnelle au nombre d'heures. Le tarif renforcé est constant. Sur le graphique, on lit le nombre d'heures en abscisse et le prix en francs en ordonnée.

### Q1

> [!INDICATION]
> Le tarif découverte indique le prix d'une heure. Comment obtenir celui de quatre heures au même prix unitaire ?

#### Solution

Le prix total est le produit du nombre d'heures par le prix d'une heure. En francs, cela donne

$$
4\times 1\,600 = 6\,400.
$$

**Pour quatre heures au tarif découverte, Juliette paie 6 400 F.**

### Q2

> [!INDICATION]
> Isole le coût de la carte et le coût des heures. Pour chacun des nombres d'heures demandés, détermine quelle composante du prix varie.

#### Solution

**a)** La carte d'adhérent revient à $4\,800$ F. Quatre heures à $600$ F de l'heure reviennent à $2\,400$ F. En ajoutant ces montants, on obtient

$$
4\,800+2\,400 = 7\,200.
$$

**Quatre heures au tarif personnalisé reviennent bien à 7 200 F.**

**b)** Dix heures représentent $6\,000$ F de cours. La carte est payée une fois, donc

$$
4\,800+6\,000 = 10\,800.
$$

**Pour dix heures, le tarif personnalisé coûte 10 800 F.**

**c)** Pour $x$ heures, les heures coûtent $600x$ francs. En ajoutant la carte, on trouve le prix en francs.

$$
\boxed{P(x) = 600x+4\,800}
$$

### Q3

> [!INDICATION]
> Pour trouver quand les coûts sont égaux, cherche l'intersection des deux droites déjà tracées et projette ce point sur l'axe des heures.

> [!INDICATION]
> Pour tracer une fonction affine, deux points suffisent. Choisis deux abscisses faciles à placer et calcule les ordonnées correspondantes.

> [!INDICATION]
> Pour comparer les trois tarifs, fixe la durée à $7$ heures. Lis ou calcule le prix des trois offres à cette même durée.

#### Solution

**a)** La droite montante représente le tarif découverte et l'horizontale représente le tarif renforcé. Leur intersection se situe au-dessus de l'abscisse $6$. Pour contrôler cette lecture, on peut diviser le forfait par le prix d'une heure au tarif découverte.

$$
\frac{9\,600}{1\,600} = 6
$$

**Le tarif découverte et le tarif renforcé sont égaux pour 6 heures de cours.**

**b)** L'ordonnée à l'origine est le prix de la carte. On peut prendre comme deuxième point celui d'abscisse $8$. Les deux images sont

$$
P(0) = 4\,800
$$

et

$$
P(8) = 9\,600.
$$

Sur l'annexe, placer le point $(0\,;\,4\,800)$ sur l'axe des ordonnées. Placer $(8\,;\,9\,600)$ sur la droite horizontale du forfait. **Tracer à la règle la droite passant par ces deux points** et la prolonger dans la partie du repère consacrée aux durées positives.

**c)** On remplace le nombre d'heures par $7$ dans les tarifs qui dépendent de la durée. Le forfait conserve son prix.

- Découverte · $1\,600\times 7 = 11\,200$ F.
- Personnalisé · $600\times 7+4\,800 = 9\,000$ F.
- Renforcé · 9 600 F pour le forfait mensuel.

**Le tarif personnalisé est le moins cher pour 7 heures. Il coûte 9 000 F.**

> [!METHODE]
> La comparaison graphique se fait sur une verticale. Pour une même durée, le prix le plus bas correspond au point d'ordonnée la plus petite.

### Q4

> [!INDICATION]
> Écris une équation qui traduit l'égalité entre le prix personnalisé et le forfait. Isole la part payée pour les heures de cours, puis le nombre d'heures.

#### Solution

À l'égalité des tarifs, le prix personnalisé est égal au prix du forfait.

$$
600x+4\,800 = 9\,600
$$

On soustrait le prix de la carte des deux côtés.

$$
600x = 9\,600-4\,800
$$

La part qui reste pour les cours est de $4\,800$ F. On divise par le tarif horaire.

$$
x = \frac{4\,800}{600}
$$

**Le tarif personnalisé et le tarif renforcé sont égaux pour 8 heures de cours.**

## Exercice 6 — Les dés (13 points)

Une issue est ici un couple ordonné. Un événement est un ensemble d'issues, par exemple celles dont les deux numéros ont une somme donnée.

### Q1

> [!INDICATION]
> Reprends la convention de l'exemple $(2\,;\,4)$. À quel lancer correspond chaque place dans le couple ?

#### Solution

**a)** Le nombre écrit à gauche dans $(3\,;\,2)$ correspond au premier lancer. Gabriel a obtenu **3**.

**b)** Le nombre écrit à droite correspond au second lancer. Gabriel a obtenu **2**.

### Q2

> [!INDICATION]
> Fixe d'abord la valeur du premier lancer et fais varier le second. Reprends ce procédé pour chacune des valeurs possibles du premier lancer.

#### Solution

On choisit l'une des quatre valeurs possibles pour le premier lancer. Pour chacun de ces choix, il y a quatre valeurs possibles pour le second. On peut ranger les résultats par premier lancer en ligne et second lancer en colonne.

```text
1er lancer / 2d lancer           1         2         3         4
1                          (1 ; 1)   (1 ; 2)   (1 ; 3)   (1 ; 4)
2                          (2 ; 1)   (2 ; 2)   (2 ; 3)   (2 ; 4)
3                          (3 ; 1)   (3 ; 2)   (3 ; 3)   (3 ; 4)
4                          (4 ; 1)   (4 ; 2)   (4 ; 3)   (4 ; 4)
```

Le tableau recense les **16 issues**, une par case.

> [!PIEGE]
> Échanger les deux numéros d'un couple change l'ordre des résultats lorsque les numéros diffèrent. Les cases symétriques du tableau comptent alors pour deux issues.

### Q3

> [!INDICATION]
> Cherche la plus petite valeur obtenue lors de chaque lancer, puis la plus petite somme possible.

#### Solution

Le plus petit résultat possible à chaque lancer est 1. La somme minimale est obtenue avec le couple $(1\,;\,1)$ et vaut 2. **L'événement $A$ est impossible**, puisque la somme ne peut pas descendre jusqu'à 1.

### Q4

> [!INDICATION]
> Pour chaque premier numéro de $1$ à $4$, cherche ce qu'il faut ajouter pour atteindre $5$. Vérifie que le second numéro appartient aux faces du dé.

#### Solution

Les seconds numéros sont les compléments à 5 des premiers. Pour les premiers numéros 1 et 2, on obtient **$(1\,;\,4)$** et **$(2\,;\,3)$**.

Pour les premiers numéros 3 et 4, les couples sont **$(3\,;\,2)$** et **$(4\,;\,1)$**. Les quatre seconds numéros figurent sur le dé.

### Q5

> [!INDICATION]
> Justifie que toutes les cases du tableau ont la même chance d'être obtenues. Rapporte ensuite le nombre de cases qui réalisent $C$ au nombre total de cases.

#### Solution

Le dé est équilibré et le second lancer est indépendant du premier. Chaque couple de résultats a donc la même probabilité. En situation d'équiprobabilité, la probabilité d'un événement est le quotient du nombre d'issues favorables par le nombre total d'issues.

Ici, $C$ regroupe quatre des seize issues.

$$
P(C) = \frac{4}{16}
$$

$$
\boxed{P(C) = \frac{1}{4}}
$$

**L'événement $C$ a une probabilité de $25\,\%$.**

## Exercice 7 — Le drapeau (11 points)

Un bloc « avancer » déplace le lutin dans sa direction courante et trace un segment lorsque le stylo est en position d'écriture. Un bloc « tourner » modifie la direction sur place. La grande figure est obtenue en appelant plusieurs fois le bloc « motif de base ».

### Q1

> [!INDICATION]
> Sépare l'avance placée avant la boucle des commandes qui se répètent. Convertis les longueurs à l'aide de l'échelle du sujet.

> [!INDICATION]
> Regarde la direction du lutin à l'entrée de la boucle. Repère le sens et l'amplitude du virage après chaque avance.

#### Solution

À l'échelle de 1 cm pour 10 pas, l'avance de 60 pas donne 6 cm et chaque avance de 40 pas donne 4 cm. On peut choisir un départ en A, vers la droite.

1. L'avance hors de la boucle trace $[AB]$ sur $6$ cm.
2. La première avance dans la boucle prolonge le trait de $B$ à $C$ sur $4$ cm. Le quart de tour horaire oriente ensuite le lutin vers le bas.
3. Les trois avances suivantes tracent $[CD]$ vers le bas, $[DE]$ vers la gauche puis $[EB]$ vers le haut. Ces segments mesurent chacun 4 cm.
4. Le dernier quart de tour oriente de nouveau le lutin vers la droite. Chaque attente marque une pause sur place.

Le motif comporte **un segment de 6 cm dans le prolongement d'un côté d'un carré de 4 cm de côté**.

```text
A───────────B───────C
            │       │
            E───────D
```

> [!PIEGE]
> Le premier segment est placé avant le bloc « répéter ». Chaque passage dans la boucle commence directement par l'avance de $40$ pas.

### Q2

> [!INDICATION]
> Compte les copies du motif dans la figure et repère leur point de départ commun. Compare ce point aux coordonnées du premier bloc « aller à ».

> [!INDICATION]
> Les directions sont régulièrement espacées sur un tour complet. Déduis la rotation à effectuer entre deux appels au motif.

#### Solution

On compte **huit motifs**. Ils partent tous du centre, où le script place le stylo aux coordonnées **$(0\,;\,0)$**. Après le carré, le stylo est de nouveau au point $B$ du motif et a récupéré sa direction de départ. La commande « aller à » le ramène au centre en retraçant le segment initial, tout en gardant cette direction.

Un tour complet mesure $360^\circ$. La rotation entre deux motifs successifs, dans le sens horaire indiqué dans le bloc, vaut

$$
\frac{360^\circ}{8} = 45^\circ.
$$

Les quatre cases sont donc **8, 0, 0 et 45** dans l'ordre. Le script complété est le suivant.

```text
quand le drapeau vert est cliqué
effacer tout
stylo en position d'écriture
aller à x : 0  y : 0
répéter 8 fois
    motif de base
    aller à x : 0  y : 0
    tourner de 45 degrés dans le sens horaire
    attendre 0.5 secondes
```

> [!METHODE]
> Pour lire une boucle qui appelle un autre bloc, note la position et l'orientation du lutin à la fin d'un appel. Tu peux alors suivre les déplacements et rotations de la boucle principale.

## Bilan

- Pour reprendre le calcul numérique, refaire l'exercice 1 en utilisant l'autre sens de conversion pour les vitesses et un autre contre-exemple pour l'égalité annoncée.
- Pour travailler la géométrie, reprendre l'exercice 4 en justifiant le choix de chaque théorème avant d'écrire le calcul. Redessiner la figure dans une autre orientation pour vérifier le repérage des côtés et l'ordre des points.
- Pour relier graphique et calcul, retrouver dans l'exercice 5 les coordonnées des intersections à partir des expressions des trois tarifs. Revoir l'ordonnée à l'origine d'une droite et la résolution d'une équation du premier degré.
- Pour les tableaux, comparer le rôle des effectifs de l'exercice 3 à celui des issues équiprobables de l'exercice 6. Dans le premier, la fréquence vient des observations. Dans le second, la probabilité vient du modèle des lancers.
- Pour relire un script Scratch, suivre séparément les changements de position et de direction. L'exercice 7 montre comment un motif dessiné dans une boucle peut être réutilisé à l'intérieur d'une autre boucle.
