# DNB Professionnelle — Mathématiques 2019 · Corrigé guidé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | DeepSeek V4.1 Flash via Fireworks Nexus | high · standard | non renseignée | — |
| Révision | GPT-6.3 Astra | max · standard | 12/12/2026 | [voir le diff](https://github.com/knoel99/corriges-concours/commit/885c5992bc4689e1c6d99d3acb99f14f7a056440#diff-b9b060695ca26546933e34b70a4ed680296899ec6b5ecc168dff22a58c8399c2) |

## Présentation du sujet

L’épreuve dure 2 heures, vaut 100 points et autorise la calculatrice. Sur le thème du cinéma, les exercices 1, 3 et 5 étudient la projection et le confort visuel. L’exercice 2 porte sur un tirage de bonbon, l’exercice 4 sur des fréquentations et l’exercice 6 sur le programme Scratch d’une borne.

Les calculs de probabilité et de cadence sont courts. Le choix d’un rapport trigonométrique et la lecture du programme demandent plus de soin. Garder dix minutes pour vérifier les unités et les annexes des pages 7 et 8, à rendre avec la copie. L’énoncé demande de laisser une trace des recherches, même en cas de blocage.

Chercher d’abord seul. Lire une indication en cas de blocage et reprendre la recherche avant d’ouvrir la solution.

## Exercice 1 (18 points)

**Rappel de cours.** L’aire d’un rectangle est le produit de sa longueur par sa hauteur. Pour obtenir le pourcentage de surface couverte, on divise l’aire couverte par l’aire totale, puis on multiplie le quotient par 100.

### Q1

> [!INDICATION]
> Se servir du repère « 1 m » pour reconnaître quelles mailles compter entre les bords de l’écran.

#### Solution

Dans l’annexe de la page 7, le repère indique 1 m de côté par grand carreau. On compte 18 grands carreaux horizontalement et 10 verticalement. **L’écran mesure 18 m de long et 10 m de haut.**

### Q2

> [!INDICATION]
> Les marges à gauche et à droite sont égales, tout comme celles en haut et en bas.

> [!INDICATION]
> Calculer la différence entre les longueurs, puis entre les hauteurs. Partager chaque différence en deux.

#### Solution

On partage en deux l’espace libre dans chaque direction.

$$
\begin{aligned}
m_{\text{latérale}} &= \frac{18-15}{2}\,\mathrm{m}\\
&= 1{,}5\,\mathrm{m}\\
m_{\text{verticale}} &= \frac{10-9}{2}\,\mathrm{m}\\
&= 0{,}5\,\mathrm{m}.
\end{aligned}
$$

Depuis le coin supérieur gauche de l’écran, aller de **1,5 grand carreau à droite** et de **0,5 grand carreau vers le bas**. Depuis ce point, tracer un rectangle de **15 grands carreaux de long et 9 de haut**, parallèle aux bords de l’écran. Vérifier les marges opposées.

### Q3

> [!INDICATION]
> Prendre les dimensions du rectangle projeté et appliquer la formule de l’aire d’un rectangle.

#### Solution

Le produit des deux longueurs en mètres donne une aire en mètres carrés.

$$
\begin{aligned}
A_{\text{image}} &= 15\,\mathrm{m}\times 9\,\mathrm{m}\\
&= \boxed{135\,\mathrm{m}^2}.
\end{aligned}
$$

### Q4

> [!INDICATION]
> Quelle surface représente 100 % ? Calculer son aire avant de former le quotient.

#### Solution

Avec les dimensions de Q1, on obtient l’aire totale.

$$
\begin{aligned}
A_{\text{écran}} &= 18\,\mathrm{m}\times 10\,\mathrm{m}\\
&= 180\,\mathrm{m}^2.
\end{aligned}
$$

On divise les aires exprimées dans la même unité.

$$
\begin{aligned}
\frac{A_{\text{image}}}{A_{\text{écran}}} &= \frac{135}{180}\\
&= 0{,}75.
\end{aligned}
$$

L’image couvre **75 % de l’écran**. La consigne impose au moins 85 %. **La couverture est insuffisante pour le confort attendu.**

> [!METHODE]
> On peut aussi calculer l’aire minimale à couvrir en multipliant l’aire totale par le seuil écrit sous forme décimale. On compare alors deux aires exprimées en mètres carrés.

## Exercice 2 (16 points)

**Rappel de cours.** Au moment d’un tirage, chaque bonbon restant compte pour une issue et a la même chance d’être tiré. On divise le nombre d’issues favorables par le nombre total d’issues.

### Q1

> [!INDICATION]
> Compter les couleurs et calculer le nombre total de bonbons. Pour réduire la fraction, chercher un diviseur commun aux deux nombres.

#### Solution

Les six couleurs donnent $6\times 7$ bonbons, soit 42, dont sept verts. On simplifie la fraction par 7.

$$
\begin{aligned}
P(\text{vert}) &= \frac{7}{42}\\
&= \boxed{\frac16}.
\end{aligned}
$$

### Q2

> [!INDICATION]
> Quels bonbons sont effectivement retirés du paquet entre les deux tirages ?

> [!INDICATION]
> Soustraire à l’effectif de départ la somme des quantités mangées.

#### Solution

Emma a mangé $3+2+2+3+4=14$ bonbons. Il en reste donc $42-14$, soit 28, dont sept verts puisqu’elle remet chaque vert tiré dans le paquet. On simplifie par 7.

$$
\begin{aligned}
P(\text{vert}) &= \frac{7}{28}\\
&= \boxed{\frac14}.
\end{aligned}
$$

> [!METHODE]
> Dans un problème de tirages successifs, refaire le compte des issues au moment précis du tirage demandé. Chaque bonbon mangé réduit ici le total d’une unité.

### Q3

> [!INDICATION]
> Imaginer la composition du paquet une fois que tous les bonbons qu’Emma peut manger ont été retirés. Que peut donner un tirage à ce stade ?

#### Solution

Une fois les bonbons des cinq autres couleurs mangés, seules les sept issues favorables restent. Tirer vert devient certain.

$$
\begin{aligned}
P(\text{vert}) &= \frac77\\
&= \boxed{1}.
\end{aligned}
$$

## Exercice 3 (15 points)

**Rappel de cours.** Dans un triangle rectangle, le carré de l’hypoténuse est la somme des carrés des deux autres côtés. L’hypoténuse est en face de l’angle droit.

### Q1

> [!INDICATION]
> La limite est donnée en images par seconde. Dans quelle unité faut-il convertir les deux heures et les cinquante minutes ?

#### Solution

On convertit les heures et les minutes en secondes avant de les additionner.

$$
\begin{aligned}
t &= (2\times 3\,600+50\times60)\,\mathrm{s}\\
&= 10\,200\,\mathrm{s}.
\end{aligned}
$$

La cadence vaut le nombre d’images divisé par la durée en secondes.

$$
\begin{aligned}
\text{Cadence} &= \frac{489\,600}{10\,200}\,\text{images/s}\\
&= 48\,\text{images/s}.
\end{aligned}
$$

Le mot « maximum » autorise l’égalité avec la limite de 48 images par seconde. **Le projecteur est adapté au film.**

### Q2

> [!INDICATION]
> Pour a, repérer le petit carré d’angle droit sur le schéma. Identifier le côté de 34,7 m et écrire la relation de Pythagore.

> [!INDICATION]
> Pour b, comparer la hauteur calculée à la hauteur disponible sur l’écran.

#### Solution

**a.** Le rayon horizontal est perpendiculaire à l’écran. L’hypoténuse mesure 34,7 m. Le théorème de Pythagore donne

$$
h^2+(33\,\mathrm{m})^2=(34{,}7\,\mathrm{m})^2.
$$

En isolant $h^2$, on obtient

$$
\begin{aligned}
h^2 &= (34{,}7^2-33^2)\,\mathrm{m}^2\\
&=115{,}09\,\mathrm{m}^2.
\end{aligned}
$$

On prend la racine carrée positive. **La hauteur de l’image est d’environ 10,7 m.**

On retrouve cette valeur avec la calculatrice en degrés. La hauteur est le côté opposé à l’angle de $18^\circ$ et le rayon horizontal est le côté adjacent.

$$
h=33\,\mathrm{m}\times\tan(18^\circ).
$$

**b.** L’écran a une hauteur de 10 m. **L’image est trop haute**, avec un dépassement d’environ 0,7 m.

## Exercice 4 (18 points)

**Rappel de cours.** La moyenne mensuelle est la somme des effectifs des mois concernés divisée par le nombre de mois de la période.

### Q1

> [!INDICATION]
> Repérer les deux cases vides du tableau du centre-ville. Pour chaque mois, partir du sommet du bâton et reporter sa hauteur sur l’axe vertical.

> [!INDICATION]
> Entre deux grandes graduations, compter les intervalles pour déterminer la valeur d’une petite division.

#### Solution

L’axe vertical présente cinq petites divisions pour 1 000 entrées. Une petite division vaut donc 200 entrées.

| Mois | Lecture sur le diagramme du centre-ville |
| --- | --- |
| Janvier | Le sommet est légèrement au-dessus de 10 200. On lit **environ 10 250 entrées**. |
| Mars | Le sommet est voisin de la première division au-dessus de 9 000. On lit **environ 9 200 entrées**. |

### Q2

> [!INDICATION]
> Identifier les mois sans bâton dans le diagramme de la zone commerciale, puis lire les effectifs de ces mois dans son tableau.

#### Solution

Placer chaque bâton à la verticale du mois correspondant en partant de la graduation 0.

- Pour **juin**, le sommet est à **11 400 entrées**, deux petites divisions au-dessus de 11 000.
- Pour **septembre**, le sommet est à **12 000 entrées**, sur la graduation principale correspondante.

Donner à ces deux bâtons la même largeur que les autres.

### Q3

> [!INDICATION]
> Compter les mois de mai à décembre, bornes incluses. Calculer la moyenne à partir du tableau de la zone commerciale, puis la comparer au seuil.

#### Solution

On additionne les effectifs des huit mois d’ouverture, de mai à décembre.

$$
\begin{aligned}
T_{\text{zone}} &= 15\,850+11\,400+8\,320+9\,015+12\,000+10\,548+12\,987+8\,000\\
&=88\,120.
\end{aligned}
$$

On divise le total par huit pour obtenir la moyenne.

$$
\begin{aligned}
\text{Moyenne} &= \frac{88\,120}{8}\\
&=11\,015.
\end{aligned}
$$

Le premier objectif exige une moyenne strictement supérieure à 10 000. **Il est atteint avec 11 015 entrées par mois.**

### Q4

> [!INDICATION]
> Pour comparer les fréquentations totales, utiliser les mêmes mois pour les deux cinémas. Pour la condition sur chaque mois, chercher le plus petit effectif.

#### Solution

On calcule le total du centre-ville de mai à décembre.

$$
\begin{aligned}
T_{\text{centre}} &= 11\,255+11\,054+8\,600+9\,251+13\,134+10\,622+12\,942+10\,578\\
&=87\,436.
\end{aligned}
$$

La zone commerciale totalise 88 120 entrées. L’écart sur la période vaut

$$
88\,120-87\,436=684.
$$

Le nouveau cinéma a reçu davantage d’entrées. **Le deuxième objectif est atteint.**

Le plus petit effectif du nouveau cinéma est de 8 000 entrées en décembre, au-dessus de 7 000. **Le troisième objectif est atteint.**

> [!METHODE]
> Pour un objectif de fréquentation minimale, il suffit de comparer le plus petit effectif au seuil. L’expression « aucune fréquentation inférieure à » autorise l’égalité avec ce seuil.

## Exercice 5 (15 points)

**Rappel de cours.** Dans un triangle rectangle, le cosinus d’un angle aigu est le quotient de la longueur du côté adjacent par celle de l’hypoténuse.

### Q1

> [!INDICATION]
> Comparer les longueurs des deux côtés qui joignent le siège D aux extrémités de l’image.

#### Solution

L’énoncé donne $DB=DC$. **Le triangle $BDC$ est isocèle en $D$** avec pour base $[BC]$.

### Q2

> [!INDICATION]
> La lettre centrale indique le sommet de l’angle. Repérer son côté adjacent et l’hypoténuse du triangle.

> [!INDICATION]
> Associer ces côtés au bon rapport. Utiliser ensuite la touche cosinus inverse en mode degrés.

#### Solution

Le carré du schéma indique que $BDH$ est rectangle en $H$. Pour l’angle en $D$, le côté adjacent est $[DH]$ et l’hypoténuse est $[DB]$.

$$
\begin{aligned}
\cos(\widehat{BDH}) &= \frac{DH}{DB}\\
&= \frac{7}{10{,}26}.
\end{aligned}
$$

La touche $\cos^{-1}$ donne l’angle aigu correspondant.

$$
\begin{aligned}
\widehat{BDH} &= \arccos\left(\frac{7}{10{,}26}\right)\\
&\approx 46{,}98^\circ.
\end{aligned}
$$

**À l’unité, l’angle $\widehat{BDH}$ mesure $47^\circ$.**

### Q3

> [!INDICATION]
> Quelle propriété de la hauteur issue du sommet principal d’un triangle isocèle relie les deux angles situés de part et d’autre de $[DH]$ ?

#### Solution

La hauteur issue du sommet principal du triangle isocèle est aussi la bissectrice de $\widehat{BDC}$. Elle partage donc cet angle en deux angles de même mesure.

$$
\widehat{BDC}=2\,\widehat{BDH}.
$$

On double l’angle calculé en Q2. **L’angle de vision à la place D mesure environ $94^\circ$.**

### Q4

> [!INDICATION]
> Appliquer le seuil annoncé par le sujet à chacun des deux angles de vision. L’angle depuis A figure dans l’énoncé.

#### Solution

L’angle à la place D dépasse $90^\circ$ avec environ $94^\circ$. La personne n’a donc pas fait le bon choix. À la place A, $\widehat{BAC}$ vaut $37^\circ$, en dessous du seuil. **La place A respecte la condition de confort.**

## Exercice 6 (18 points)

**Rappel de cours.** Dans Scratch, « mettre » affecte une valeur à une variable. « Demander et attendre » recueille une saisie dans « réponse ». La boucle « répéter jusqu’à » exécute les blocs qu’elle contient tant que sa condition de sortie est fausse.

### Q1

> [!INDICATION]
> Lire le bloc placé juste sous le drapeau vert. Il donne sa valeur de départ au compteur.

#### Solution

Le premier bloc met « places restantes » à 150 avant tout achat. **La salle compte initialement 150 places.**

### Q2

> [!INDICATION]
> Associer chaque tarif au bon groupe. Lire les deux produits dans chaque bloc proposé.

> [!INDICATION]
> Examiner le signe testé par chaque bloc. Une valeur positive du compteur indique qu’il reste des places dans la salle.

#### Solution

Soit $a$ le nombre de billets avec achat de lunettes et $s$ celui des billets sans achat de lunettes. La somme en euros doit suivre la formule

$$
P=12a+11s.
$$

Le calcul de B inverse ces tarifs. A et B déclenchent l’alerte quand le compteur est positif. C utilise les bons tarifs et réserve l’alerte à un compteur négatif, qui signale un dépassement si l’achat a déjà été décompté. **Le bloc attendu est la proposition C.**

Pour contrôler une commande avant le paiement, il faudrait comparer le nombre de billets demandés au stock disponible.

### Q3

> [!INDICATION]
> Pour a, isoler le terme en $x$ en retirant le coût fixe des trois places avec lunettes. Diviser ensuite par le prix d’une place sans lunettes.

> [!INDICATION]
> Pour b, compter tous les billets de la famille, qui se répartissent en deux groupes.

> [!INDICATION]
> Pour c, commencer par l’annonce du stock avant l’achat. Suivre de haut en bas les deux demandes du bloc « lunettes », puis le traitement du paiement.

#### Solution

**a.** Les trois places avec lunettes coûtent 36 €. Les $x$ places sans lunettes coûtent 11 € chacune. On soustrait 36 aux deux membres, puis on les divise par 11.

$$
\begin{aligned}
11x+36 &= 80\\
11x &= 44\\
x &= \boxed{4}.
\end{aligned}
$$

**Quatre personnes ont déjà leurs lunettes.** On vérifie le prix.

$$
3\times 12+4\times 11=80.
$$

**b.** On retire du compteur les sept places achetées, soit trois avec lunettes et quatre sans.

$$
86-7=79.
$$

**Il reste 79 places après l’achat.**

**c.** On suit les deux demandes du bloc « lunettes » avant le prix et le nouveau solde.

| Numéro | Affichage ou saisie | Position sur la page 7 |
| --- | --- | --- |
| **1** | Il reste 86 places dans la salle. | Haut, milieu |
| **2** | Demande du nombre de personnes avec achat de lunettes 3D. Saisie de 3. | Bas, milieu |
| **3** | Demande du nombre de personnes sans achat de lunettes 3D. Saisie de 4. | Bas, gauche |
| **4** | Le prix à payer est de 80 €. | Haut, droite |
| **5** | Il reste 79 places dans la salle. | Haut, gauche |

Le script imprimé place la soustraction après la boucle. Avec un compteur positif à 86, la condition de sortie reste donc fausse et la boucle recommence avec 86. Pour obtenir le dernier message de l’annexe, il faut mettre à jour le compteur dans la boucle après l’achat. Les 79 places s’affichent alors au tour suivant.

## Bilan

- Pour une proportion, identifier le total de référence et le recalculer lorsqu’il évolue, par exemple après un retrait.
- Sur un schéma, partir des angles droits et des longueurs marquées. Choisir Pythagore pour relier des longueurs ou un rapport trigonométrique pour relier angle et côtés. Arrondir à la fin.
- Pour comparer des fréquentations, choisir les mêmes mois. Pour suivre un programme, noter les valeurs des variables après chaque bloc qui les modifie.
