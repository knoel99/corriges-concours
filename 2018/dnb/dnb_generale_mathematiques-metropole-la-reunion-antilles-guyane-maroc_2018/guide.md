# DNB Générale — Mathématiques — Métropole, La Réunion Antilles-Guyane, Maroc 2018 · Corrigé guidé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | GPT-6.3 Astra | max · standard | non renseignée | — |
| Révision | Claude Haiku 5.5 | max · standard | 20/12/2026 | [voir le diff](https://github.com/knoel99/corriges-concours/commit/fbbdd032418755f2c094026838b56f269e79d86b#diff-8b528ee08426bd03082093163d2480c70a77507308193a73bdd85f28451b2660) |

## Présentation du sujet

L’épreuve dure **2 h** et compte **100 points**. La calculatrice est autorisée. On peut traiter les **sept exercices indépendants** dans l’ordre de son choix. Chaque solution rappelle en gras le numéro de la question dans son exercice.

| Exercice | Repères | Travail demandé |
|---|---|---|
| 1 | Q1 à Q3 | Situer une ville sur une carte et calculer la part d’une boule dans le volume d’un trophée. |
| 2 | Q4 à Q6 | Comparer deux séries de relevés de pollution. |
| 3 | Q7 à Q9 | Passer d’un nombre de morceaux de musique à une probabilité et inversement. |
| 4 | Q10 à Q13 | Comparer des triangles et décider si deux angles sont droits. |
| 5 | Q14 à Q18 | Exécuter un programme de calcul et prouver des propriétés du résultat. |
| 6 | Q19 à Q23 | Suivre le stylo dans Scratch et étudier une réduction. |
| 7 | Q24 à Q30 | Lire un graphique et modéliser la durée de rotation d’une toupie. |

Les exercices 2, 3 et 5 commencent par des calculs directs. Prévoir davantage de temps pour les preuves générales et le suivi des boucles de Scratch.

On peut consacrer 5 minutes à la lecture, 40 aux exercices 1 à 3, 30 aux exercices 4 et 5, 35 aux deux derniers et 10 à la relecture. En cas de blocage, écrire la relation trouvée. L’évaluation tient compte des démarches inachevées.

## Exercice 1 (11 points)

On passe de la lecture du planisphère à celle du dessin coté du trophée.

**Rappel de cours.** La latitude mesure la position au nord ou au sud de l’équateur. La longitude mesure la position à l’est ou à l’ouest du méridien de Greenwich. Pour lire une graduation, on suit la courbure de la ligne sur la carte.

### Q1
> [!INDICATION]
> Partir du point noir. Repérer les deux parallèles rouges qui l’entourent et suivre les deux méridiens bleus voisins jusqu’au bas de la carte.

> [!INDICATION]
> Compter les intervalles entre deux longitudes numérotées. Un méridien intermédiaire n’a pas de nombre imprimé.

#### Solution

**1.** Le point se trouve entre les parallèles de $30^\circ$ et $40^\circ$ nord, plus près de $40^\circ$. On lit une latitude d’environ **37° nord**.

Entre $120^\circ$ et $150^\circ$ est, le méridien intermédiaire marque $135^\circ$. Pyeongchang se situe à peu près à mi-chemin entre $120^\circ$ et $135^\circ$ est, soit une longitude d’environ **128° est**.

### Q2
> [!INDICATION]
> La cote verticale de la boule relie son point le plus bas à son point le plus haut. Quelle longueur faut-il introduire dans la formule du volume ?

#### Solution

**2.** Les 23 cm correspondent au diamètre de la boule. On divise par deux pour obtenir le rayon de $11{,}5$ cm utilisé dans la formule.

$$
\begin{aligned}
V_{\mathrm{boule}} &= \frac{4}{3}\pi R^3 \\
&= \frac{4}{3}\pi\times 11{,}5^3 \\
&\approx 6\,370{,}63\ \mathrm{cm}^3.
\end{aligned}
$$

L’arrondi au centimètre cube près est bien **6 371 cm³**.

> [!PIEGE]
> Prendre le diamètre à la place du rayon double R. Comme R est élevé au cube, le volume serait donc huit fois trop grand.

### Q3
> [!INDICATION]
> Quel volume représente 100 % du trophée ? Distinguer la hauteur du cylindre et le diamètre de sa base.

> [!INDICATION]
> Calculer le volume du pied, puis écrire une fraction dont le numérateur est le volume de la boule.

#### Solution

**3.** La base du cylindre est un disque de diamètre 6 cm, donc de rayon 3 cm. On multiplie l’aire de ce disque par la hauteur de 23 cm.

$$
\begin{aligned}
V_{\mathrm{cylindre}} &= \pi r^2h \\
&= \pi\times 3^2\times 23 \\
&= 207\pi\ \mathrm{cm}^3 \\
&\approx 650{,}31\ \mathrm{cm}^3.
\end{aligned}
$$

Les deux solides réunis ont pour volume

$$
\begin{aligned}
V_{\mathrm{total}} &= V_{\mathrm{boule}}+V_{\mathrm{cylindre}} \\
&\approx 7\,020{,}94\ \mathrm{cm}^3.
\end{aligned}
$$

Les valeurs ci-dessus sont arrondies à 0,01 cm³ près ; cet arrondi ne change pas le résultat affiché.

$$
\begin{aligned}
p &= \frac{V_{\mathrm{boule}}}{V_{\mathrm{total}}} \\
&\approx 0{,}9074.
\end{aligned}
$$

On multiplie ce quotient par 100 pour obtenir environ **90,7 %**. **Marie a raison** de parler d’environ 90 %.

> [!METHODE]
> Le pied occupe un peu moins du dixième du volume total. Il reste bien un peu plus de neuf dixièmes pour la boule.

## Exercice 2 (14 points)

On compare les indicateurs de Lyon aux relevés quotidiens de Grenoble.

**Rappel de cours.** La moyenne est la somme des valeurs divisée par leur effectif. L’étendue est l’écart entre les extrêmes. Au moins la moitié des valeurs atteignent ou dépassent la médiane et au moins la moitié lui sont inférieures ou égales.

### Q4
> [!INDICATION]
> Une seule moyenne manque. Compter dans les relevés le premier et le dernier jour.

#### Solution

**1.** Du 16 au 25 janvier inclus, il y a dix relevés. À Grenoble, la somme des concentrations, exprimées en $\mu\mathrm{g}/\mathrm{m}^3$, vaut

$$
32+39+52+57+78+63+60+82+82+89=634.
$$

La moyenne journalière est donc

$$
\begin{aligned}
m_G &= \frac{634}{10} \\
&= 63{,}4\ \mu\mathrm{g}/\mathrm{m}^3.
\end{aligned}
$$

La moyenne à Lyon vaut $72{,}5\ \mu\mathrm{g}/\mathrm{m}^3$. **C’est Lyon qui a la plus forte concentration moyenne** sur ces dix jours.

### Q5
> [!INDICATION]
> Parcourir toute la colonne des relevés de Grenoble. Le tableau est ordonné par date et les concentrations peuvent monter ou descendre.

#### Solution

**2.** On relève les extrêmes de Grenoble et on applique aux deux villes la formule $E=\text{maximum}-\text{minimum}$.

| Ville | Différence | Étendue en $\mu\mathrm{g}/\mathrm{m}^3$ |
|---|---|---|
| Lyon | $107-22$ | **85** |
| Grenoble | $89-32$ | **57** |

**Lyon présente la plus grande étendue.** Sur la période étudiée, l’écart entre la concentration la plus forte et la plus faible dépasse de $28\ \mu\mathrm{g}/\mathrm{m}^3$ celui de Grenoble. Les concentrations de Lyon sont donc plus dispersées que celles de Grenoble.

> [!PIEGE]
> Deux valeurs suffisent au calcul de l’étendue. On ne peut en déduire les variations d’un jour au suivant.

### Q6
> [!INDICATION]
> Quelle fraction de la période représentent cinq jours ? Quel indicateur de Lyon renseigne sur cette fraction ?

> [!INDICATION]
> Imaginer les dix mesures rangées dans l’ordre croissant. Comparer la sixième mesure à la médiane, puis au seuil.

#### Solution

**3.** Sur les dix mesures rangées par ordre croissant, la médiane est comprise entre la cinquième et la sixième. La sixième atteint donc au moins $83{,}5\ \mu\mathrm{g}/\mathrm{m}^3$.

Les valeurs de rangs 6, 7, 8, 9 et 10 sont toutes strictement supérieures au seuil de $80\ \mu\mathrm{g}/\mathrm{m}^3$. **L’affirmation est exacte. Il y a eu au moins cinq dépassements à Lyon.**

> [!METHODE]
> « Au moins cinq » laisse ouverte la possibilité que la cinquième valeur dépasse aussi 80.

## Exercice 3 (12 points)

La lecture aléatoire donne à chaque morceau d’un même lecteur la même chance d’être choisi.

**Rappel de cours.** En situation d’équiprobabilité, la probabilité d’un événement est une proportion.

$$
P(\text{événement})=\frac{\text{nombre de cas favorables}}{\text{nombre de cas possibles}}.
$$

### Q7
> [!INDICATION]
> Quels morceaux compter au numérateur ? Dans quel ensemble le tirage se fait-il ?

#### Solution

**1.** Sur les 375 morceaux, 125 sont du rap. On divise le numérateur et le dénominateur par 125.

$$
\begin{aligned}
P(\text{rap}) &= \frac{125}{375} \\
&= \boxed{\frac{1}{3}}.
\end{aligned}
$$

### Q8
> [!INDICATION]
> Cette fois, la proportion est connue. Combien de morceaux représente un quinzième du contenu du lecteur ?

#### Solution

**2.** Un quinzième des morceaux représente $375\div 15$, soit 25 morceaux. Le rock occupe sept de ces parts.

$$
\begin{aligned}
N_{\mathrm{rock}} &= 375\times \frac{7}{15} \\
&= 25\times 7 \\
&= 175.
\end{aligned}
$$

Théo possède **175 morceaux de rock**.

### Q9
> [!INDICATION]
> Simplifier la fraction qui correspond à 40 % puis chercher un dénominateur commun avec la probabilité de Théo.

#### Solution

**3.** La probabilité qu’Alice écoute du rock est

$$
\begin{aligned}
P_{\mathrm{Alice}}(\text{rock}) &= \frac{40}{100} \\
&= \frac{2}{5} \\
&= \frac{6}{15}.
\end{aligned}
$$

À dénominateur égal, on compare les numérateurs. Avec $\frac{7}{15}$ contre $\frac{6}{15}$, **Théo a le plus de chances d’écouter du rock**.

> [!METHODE]
> Comparer les proportions permet de conclure même si on ignore combien de morceaux possède Alice.

## Exercice 4 (14 points)

La figure n’est pas en vraie grandeur. On s’appuie sur les angles droits et les longueurs indiqués.

**Rappel de cours.** Dans un triangle rectangle, le théorème de Pythagore donne le carré de l’hypoténuse en additionnant les carrés des deux autres côtés. Deux triangles dont les côtés sont proportionnels sont semblables. Leurs angles correspondants ont la même mesure.

### Q10
> [!INDICATION]
> Dans le triangle $BDC$, repérer le côté opposé à l’angle droit. Écrire d’abord le théorème de Pythagore avec les lettres de la figure.

#### Solution

**1.** Le triangle $BDC$ est rectangle en $B$. Son hypoténuse est donc $[CD]$. D’après le théorème de Pythagore,

$$
CD^2=CB^2+BD^2.
$$

On retranche $CB^2$ aux deux membres pour isoler $BD^2$. Avec les longueurs en centimètres,

$$
\begin{aligned}
BD^2 &= CD^2-CB^2 \\
&= 8{,}5^2-7{,}5^2 \\
&= 72{,}25-56{,}25 \\
&= 16.
\end{aligned}
$$

Une longueur étant positive, on retient la racine carrée positive de 16. Ainsi, **$BD=4\ \mathrm{cm}$**.

### Q11
> [!INDICATION]
> Ranger les côtés de chaque triangle du plus petit au plus grand. Associer les deux plus petits, puis les deux plus grands.

> [!INDICATION]
> Calculer les trois quotients de longueurs en plaçant toujours au numérateur le côté du même triangle.

#### Solution

**2.** On associe les côtés par longueur croissante et on divise chaque longueur de $BFE$ par celle de $CBD$ qui lui correspond.

| Côté de $CBD$ | Côté de $BFE$ | Rapport des longueurs |
|---|---|---|
| $BD$ | $FE$ | $\dfrac{3{,}2}{4}=0{,}8$ |
| $CB$ | $BF$ | $\dfrac{6}{7{,}5}=0{,}8$ |
| $CD$ | $BE$ | $\dfrac{6{,}8}{8{,}5}=0{,}8$ |

Les trois rapports sont égaux. **Les triangles $CBD$ et $BFE$ sont donc semblables.**

> [!METHODE]
> Pour trouver les sommets correspondants, repérer le sommet commun à deux côtés d’un même triangle : $B$ dans $CBD$ (côtés $[CB]$ et $[BD]$), $F$ dans $BFE$ (côtés $[BF]$ et $[FE]$). $B$ et $F$ se correspondent.

### Q12
> [!INDICATION]
> Chercher quel angle du triangle $CBD$ est formé par les côtés qui correspondent à $[FB]$ et $[FE]$.

#### Solution

**3.** Les côtés $[FB]$ et $[FE]$ se rencontrent en $F$. Les côtés associés $[BC]$ et $[BD]$ forment en $B$ un angle droit.

Les triangles étant semblables, ces angles ont la même mesure. **Sophie a raison, l’angle $\widehat{BFE}$ mesure 90°.**

### Q13
> [!INDICATION]
> La demi-droite $[CB)$ partage l’angle demandé en deux angles. La figure donne la mesure de l’un d’eux.

> [!INDICATION]
> Dans le triangle rectangle $CBD$, identifier le côté opposé et le côté adjacent à l’angle de sommet $C$. Quel rapport trigonométrique les relie ?

#### Solution

**4.** La figure donne $\widehat{ACB}=61^\circ$. Pour que $\widehat{ACD}$ soit droit, il manque donc $29^\circ$.

Dans $CBD$ rectangle en $B$, on cherche l’angle $\widehat{BCD}$. On divise la longueur du côté opposé $[BD]$ par celle du côté adjacent $[BC]$.

$$
\begin{aligned}
\tan(\widehat{BCD}) &= \frac{BD}{BC} \\
&= \frac{4}{7{,}5}.
\end{aligned}
$$

En mode degrés, la touche $\tan^{-1}$ de la calculatrice donne

$$
\begin{aligned}
\widehat{BCD} &= \arctan\left(\frac{4}{7{,}5}\right) \\
&\approx 28{,}07^\circ.
\end{aligned}
$$

Cet angle est inférieur à $29^\circ$. En additionnant les deux angles adjacents, on obtient

$$
\begin{aligned}
\widehat{ACD} &= \widehat{ACB}+\widehat{BCD} \\
&\approx 89{,}07^\circ.
\end{aligned}
$$

**Max a tort. L’angle $\widehat{ACD}$ est aigu.**

> [!PIEGE]
> Un écart de moins d’un degré se voit mal sur un dessin. Garder le quotient exact pour calculer l’angle.

## Exercice 5 (16 points)

Après deux calculs numériques, on étudie le programme pour un nombre de départ quelconque.

**Rappel de cours.** Développer, c’est distribuer un facteur sur les termes d’une somme. Factoriser, c’est faire apparaître un produit.

### Q14
> [!INDICATION]
> Partir de $-1$ et noter le résultat de chaque opération avant de passer à la suivante.

#### Solution

**1.** On multiplie d’abord par 4, on ajoute 8 au résultat, puis on double la somme.

$$
\begin{aligned}
4\times(-1) &= -4 \\
-4+8 &= 4 \\
4\times 2 &= 8.
\end{aligned}
$$

Le programme donne bien **8**.

### Q15
> [!INDICATION]
> Partir de 30 et lire le programme de bas en haut. Quelle opération annule la multiplication par 2 ?

#### Solution

**2.** On annule les opérations dans l’ordre inverse de leur exécution.

| Opération à annuler | Calcul inverse |
|---|---|
| Multiplier par 2 | $30\div 2=15$ |
| Ajouter 8 | $15-8=7$ |
| Multiplier par 4 | $7\div 4=1{,}75$ |

Le nombre choisi était **1,75**. On le vérifie directement.

$$
2(4\times 1{,}75+8)=30.
$$

### Q16
> [!INDICATION]
> Développer $A$. Pour $B$, écrire le carré de la somme comme un produit de deux facteurs identiques.

#### Solution

**3.** On distribue le facteur 2 dans $A$.

$$
\begin{aligned}
A &= 2(4x+8) \\
&= 8x+16.
\end{aligned}
$$

Dans $B$, on applique la double distributivité.

$$
\begin{aligned}
B &= (4+x)(4+x)-x^2 \\
&= 16+4x+4x+x^2-x^2 \\
&= 8x+16.
\end{aligned}
$$

Les expressions se réduisent à la même somme, donc **$A=B$ pour tout $x$**.

> [!PIEGE]
> Écrire seulement $16+x^2$ pour le carré de $4+x$ ferait disparaître les deux produits $4x$.

### Q17
> [!INDICATION]
> Tester des valeurs de $x$ de plus en plus négatives. Quel signe prend le résultat ?

#### Solution

**4. Affirmation 1 — Fausse.** On peut choisir $x=-3$. La forme développée donne

$$
\begin{aligned}
A &= 8\times(-3)+16 \\
&= -8.
\end{aligned}
$$

Ce résultat est strictement négatif. **Un seul contre-exemple** suffit pour réfuter une affirmation portant sur toutes les valeurs de $x$.

### Q18
> [!INDICATION]
> Quelle forme doit avoir un nombre pour être un multiple de 8 ? Chercher un facteur commun aux deux termes du résultat développé.

#### Solution

**4. Affirmation 2 — Vraie.** On met 8 en facteur.

$$
\begin{aligned}
A &= 8x+16 \\
&= 8(x+2).
\end{aligned}
$$

Quand $x$ est entier, $x+2$ est aussi entier. Le résultat est donc **un multiple de 8 pour tout entier $x$**.

> [!METHODE]
> Pour prouver une propriété de tous les entiers, garder la lettre $x$ et préciser où intervient l’hypothèse « $x$ est entier ».

## Exercice 6 (16 points)

Le programme trace deux motifs successifs. La position du stylo au début du second motif permet d’en déterminer la taille.

**Rappel de cours.** Un tour de $360^\circ$ rétablit la direction initiale. Pour retrouver la position, il faut aussi suivre les déplacements.

### Q19
> [!INDICATION]
> Convertir `Longueur` en centimètres. Suivre la boucle `Carré` depuis l’origine en tournant chaque fois vers la gauche.

> [!INDICATION]
> Où le bloc `Triangle` trace-t-il son premier côté ? Distinguer l’angle de rotation et l’angle intérieur du triangle.

#### Solution

**1. a.** La ligne 5 fixe `Longueur` à 300 pixels. À l’échelle de 1 cm pour 50 pixels, chaque côté mesure

$$
\frac{300}{50}=6\ \mathrm{cm}.
$$

Le stylo part de l’origine $O$ et avance vers la droite jusqu’en $A$. Il fait le tour du carré dans le sens inverse des aiguilles d’une montre. Après quatre quarts de tour, il revient en $O$, orienté vers la droite.

Le premier côté du triangle recouvre $[OA]$. Chaque rotation de $120^\circ$ donne un angle intérieur de $60^\circ$. Les trois côtés sont de même longueur.

**Le carré $OABC$ et le triangle équilatéral $OAS$ ont pour base commune le segment $[OA]$ de 6 cm.**

```text
C───────────────B
│       S       │
│      / \      │
│     /   \     │
│    /     \    │
│   /       \   │
│  /         \  │
│ /           \ │
│/             \│
O───────────────A
      6 cm
```

Pour tracer la figure à l’échelle, construire le carré de 6 cm de côté au-dessus de $[OA]$. Avec une ouverture de compas de 6 cm, tracer deux arcs de centres $O$ et $A$. Nommer $S$ leur point d’intersection situé dans le carré. Relier $S$ à $O$ et à $A$.

### Q20
> [!INDICATION]
> Après la troisième répétition de `Triangle`, tenir compte de la dernière rotation. La ligne 8 demande un déplacement en pixels.

#### Solution

**1. b.** Le triangle se ferme en $O$. Les trois rotations de $120^\circ$ totalisent $360^\circ$. Le stylo repart donc de $(0\,;\,0)$ vers la droite.

À la ligne 8, le stylo avance de $300\div 6$ pixels. Seule l’abscisse augmente de 50. Les coordonnées sont **$(50\,;\,0)$**.

### Q21
> [!INDICATION]
> La marge de gauche est connue. Que dit l’axe de symétrie vertical sur la marge de droite ?

#### Solution

**2.** Le petit carré commence à l’abscisse 50. Sur les 300 pixels de la base, on retire donc 50 pixels à chaque extrémité par symétrie.

$$
300-50-50=200.
$$

**Ligne 9** — `mettre Longueur à 200`.

> [!PIEGE]
> L’abscisse 250 indique la position du bord droit du petit carré. Sa largeur se mesure à partir de l’abscisse 50.

### Q22
> [!INDICATION]
> Écarter les transformations qui conservent les longueurs. Pour le rapport, placer la longueur réduite au numérateur.

#### Solution

**3. a.** Une translation, une rotation et une symétrie axiale conservent les longueurs. Ici, le côté passe de 300 à 200 pixels. Le rapport de réduction est

$$
\begin{aligned}
k &= \frac{\text{côté du petit carré}}{\text{côté du grand carré}} \\
&= \frac{200}{300} \\
&= \boxed{\frac{2}{3}}.
\end{aligned}
$$

Les deux bases ont le même milieu $I(150\,;\,0)$. L’**homothétie de centre $I$ et de rapport $2/3$** ramène chaque demi-base de 150 à 100 pixels et la hauteur de 300 à 200 pixels. On retrouve ainsi le petit carré.

### Q23
> [!INDICATION]
> Écrire l’aire de chaque carré comme le produit de son côté par lui-même. Combien de fois le rapport de réduction intervient-il ?

#### Solution

**3. b.** On divise l’aire du petit carré par celle du grand. Chaque aire est le carré de la longueur du côté.

$$
\begin{aligned}
\frac{\mathcal A_{\mathrm{petit}}}{\mathcal A_{\mathrm{grand}}} &= \frac{200^2}{300^2} \\
&= \left(\frac{2}{3}\right)^2 \\
&= \boxed{\frac{4}{9}}.
\end{aligned}
$$

> [!METHODE]
> Quand toutes les longueurs d’une figure sont multipliées par $k$, son périmètre est multiplié par $k$ et son aire par $k^2$.

## Exercice 7 (17 points)

On lit d’abord la vitesse sur le graphique. On utilise ensuite la formule donnée à la question 3.

**Rappel de cours.** Une situation de proportionnalité se représente par des points alignés avec l’origine du repère. Pour une fonction affine $V(t)=at+b$, le terme $b$ est la valeur de la fonction en zéro.

### Q24
> [!INDICATION]
> Que devrait valoir la vitesse au temps zéro si elle était proportionnelle au temps écoulé ?

#### Solution

**1.** Au temps zéro, la toupie tourne déjà. La droite passe par $(0\,;\,20)$ et coupe donc l’axe vertical au-dessus de l’origine. **Le temps et la vitesse de rotation ne sont pas proportionnels.**

### Q25
> [!INDICATION]
> Repérer le début de l’expérience sur l’axe horizontal, puis lire la hauteur du point de départ du segment.

#### Solution

**2. a.** À l’abscisse zéro, le segment coupe l’axe vertical à la graduation 20. La vitesse initiale est de **20 tours par seconde**.

### Q26
> [!INDICATION]
> Convertir la durée dans l’unité de l’axe horizontal. Monter verticalement jusqu’au segment, puis lire l’ordonnée du point atteint.

#### Solution

**2. b.** Une minute et vingt secondes font 80 s. À cette abscisse, le segment passe trois petits carreaux au-dessus de l’axe horizontal. Chaque carreau vaut un tour par seconde. On lit donc environ **3 tours par seconde**.

### Q27
> [!INDICATION]
> À l’arrêt, quelle est l’ordonnée du point cherché ? Compter les petits intervalles entre les graduations 80 et 100 pour lire son abscisse.

#### Solution

**2. c.** La vitesse s’annule à l’intersection du segment avec l’axe horizontal. Entre 80 et 100 s, les cinq intervalles ont la même durée. Pour un intervalle, on trouve

$$
\frac{100-80}{5}=4\ \mathrm{s}.
$$

Le point d’arrêt se situe environ à mi-chemin entre les graduations 92 et 96. La lecture graphique donne **environ 94 s**, soit 1 min 34 s.

### Q28
> [!INDICATION]
> Le temps est connu. Remplacer la lettre $t$ par sa valeur en secondes et commencer par la multiplication.

#### Solution

**3. a.** On remplace $t$ par 30 dans la formule $V(t)=-0{,}214t+20$.

$$
\begin{aligned}
V(30) &= -0{,}214\times30+20 \\
&= -6{,}42+20 \\
&= 13{,}58.
\end{aligned}
$$

Au bout de 30 s, la vitesse est de **13,58 tours par seconde**.

### Q29
> [!INDICATION]
> Cette fois, on connaît la vitesse à atteindre et on cherche le temps correspondant. Traduire l’arrêt par une équation.

#### Solution

**3. b.** À l’arrêt, le temps $T$ en secondes vérifie $V(T)=0$. On ajoute $0{,}214T$ aux deux membres puis on divise par $0{,}214$.

$$
\begin{aligned}
-0{,}214T+20 &= 0 \\
20 &= 0{,}214T \\
T &= \frac{20}{0{,}214} \\
&= \frac{10\,000}{107} \\
&\approx 93{,}46.
\end{aligned}
$$

La toupie s’arrête au bout d’environ **93,46 s** selon le modèle.

> [!METHODE]
> La durée calculée tombe entre 92 et 96 s, dans le carreau où on avait lu l’arrêt. La précision de la lecture est limitée par la graduation de 4 s.

### Q30
> [!INDICATION]
> Reprendre l’équation précédente en remplaçant 20 par une vitesse initiale quelconque $v$. Garder le même coefficient de ralentissement.

> [!INDICATION]
> Écrire la durée obtenue pour une vitesse initiale $2v$ et la comparer à la durée obtenue pour $v$.

#### Solution

**3. c.** Notons $T(v)$ la durée de rotation en secondes pour une vitesse initiale de $v$ tours par seconde. À l’arrêt,

$$
\begin{aligned}
-0{,}214\,T(v)+v &= 0 \\
T(v) &= \frac{v}{0{,}214}.
\end{aligned}
$$

Pour une vitesse initiale doublée, la durée devient

$$
\begin{aligned}
T(2v) &= \frac{2v}{0{,}214} \\
&= 2T(v).
\end{aligned}
$$

**Oui, à ralentissement identique, la toupie tourne deux fois plus longtemps si on double sa vitesse initiale.**

> [!PIEGE]
> En Q24, on suit la vitesse au cours d’un seul lancer. Ici, on compare les durées de plusieurs lancers selon leur vitesse initiale.

## Bilan

- **Choisir la grandeur de référence.** Pour le trophée, la part de la boule se calcule par rapport au volume total. Pour le rock, la probabilité se calcule sur l’ensemble des morceaux de chaque lecteur.
- **Adapter la justification à la question.** Un contre-exemple suffit à réfuter une affirmation générale. Pour prouver qu’une expression donne toujours un multiple de 8, on cherche à mettre 8 en facteur.
- **Exploiter la figure.** En géométrie, identifier les côtés correspondants avant de comparer des angles. Dans Scratch, noter la position et la direction du stylo à la sortie de chaque boucle.
- **Contrôler un résultat.** Sur le graphique de la toupie, lire d’abord la valeur d’un carreau. Après le calcul, vérifier que la durée trouvée se place dans l’intervalle lu.
