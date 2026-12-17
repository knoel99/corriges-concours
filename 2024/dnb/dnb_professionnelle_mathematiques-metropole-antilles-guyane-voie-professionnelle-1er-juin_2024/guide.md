# DNB Professionnelle — Mathématiques — Métropole — Antilles-Guyane voie professionnelle 1er juillet 2024 · Corrigé guidé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | GPT-6.3 Astra | max · standard | non renseignée | — |
| Révision | GPT-6.2 Sol | ultra · standard | 15/12/2026 | [voir le diff](https://github.com/knoel99/corriges-concours/commit/dc7f4b5d5fb92ccb4bf5d99d4b8e75d0291ca7c0#diff-8181ab9fb7f376f88c2870e9ee8081cc46bac5f9dcc6bd2de67f6613d492fc90) |

## Présentation du sujet

L’épreuve dure **2 heures** et vaut **100 points**. On peut utiliser une calculatrice en mode examen actif ou une calculatrice sans mémoire de type collège. Il faut rendre l’annexe de la page 7 avec la copie. Hors QCM, justifier chaque réponse et laisser une trace des recherches même en cas de difficulté.

Voici une répartition possible du temps, avec **10 minutes de relecture** à la fin.

| Exercice | Travail demandé | Temps conseillé |
|---|---|---|
| 1 | Cocher les cinq réponses du QCM sur l’annexe | 15 min |
| 2 | Comparer deux piscines, puis des vitesses et des durées | 25 min |
| 3 | Calculer les statistiques d’Arthur et choisir un joueur | 20 min |
| 4 | Vérifier les dimensions d’une voile et d’une latte | 35 min |
| 5 | Lire un programme et retrouver la valeur à saisir | 15 min |

Le total des tirs et la durée d’affichage du programme se trouvent rapidement. La voile demande plus de temps. Si le calcul de $BC$ pose problème, on peut utiliser la valeur arrondie fournie pour calculer l’aire et traiter séparément la question des lattes.

## Exercice 1 — QCM (20 points)

Chaque bonne réponse vaut 4 points. Sur l’annexe, il suffit de cocher une case par question.

### Q1
> [!INDICATION]
> Écrire un million en chiffres et compter les zéros qui suivent le 1.

#### Solution

Un million s’écrit avec un 1 suivi de six zéros. Ce nombre de zéros donne l’exposant de 10.

$$
1\,000\,000=\boxed{10^6}.
$$

Il faut cocher la **troisième case**.

### Q2
> [!INDICATION]
> Chercher la longueur réelle représentée par un centimètre sur le plan. L’exprimer en mètres.

#### Solution

À l’échelle $1/100$, 1 cm sur le plan représente 100 cm en réalité. Pour la largeur de la chambre, on obtient

$$
\begin{aligned}
\ell_{\text{réelle}} &= 3{,}4\times 100\,\mathrm{cm} \\
                     &= 340\,\mathrm{cm} \\
                     &= \boxed{3{,}4\,\mathrm{m}}.
\end{aligned}
$$

Il faut cocher la **troisième case**.

### Q3
> [!INDICATION]
> Compter les faces favorables parmi toutes les faces du dé.

#### Solution

Les six faces ont la même chance de sortir. Une seule porte le 6.

$$
P(\text{obtenir un }6)=\boxed{\frac{1}{6}}.
$$

Il faut cocher la **quatrième case**.

### Q4
> [!INDICATION]
> Écrire le pourcentage de sucre sous forme d’une fraction de dénominateur 100.

#### Solution

**Rappel de cours.** Prendre $p\,\%$ d’une quantité revient à la multiplier par $\frac{p}{100}$. Pour la barre de 80 g, la masse de sucre est

$$
\begin{aligned}
m &= 80\times\frac{70}{100}\,\mathrm{g} \\
  &= \boxed{56\,\mathrm{g}}.
\end{aligned}
$$

Il faut cocher la **quatrième case**.

### Q5
> [!INDICATION]
> Lire la mesure d’une arête, puis la doubler. Combien de dimensions interviennent dans le volume ?

#### Solution

Sur l’annexe, chaque arête mesure 1 cm. Après agrandissement, elle mesure 2 cm. Pour calculer le volume, on élève la longueur de l’arête au cube.

$$
\begin{aligned}
V &= a^3 \\
  &= (2\,\mathrm{cm})^3 \\
  &= \boxed{8\,\mathrm{cm}^3}.
\end{aligned}
$$

Il faut cocher la **troisième case**.

> [!METHODE]
> On peut aussi compter deux couches de quatre petits cubes d’un centimètre d’arête.

## Exercice 2 — La nage papillon aux Jeux Olympiques (JO) (24 points)

**Rappel de cours.** Le volume d’un pavé droit est l’aire de sa base multipliée par sa hauteur. Une vitesse en m/s indique combien de mètres on parcourt en une seconde.

### Q1
> [!INDICATION]
> **a.** Calculer l’aire du fond, puis utiliser la hauteur d’eau et la conversion donnée.

> [!INDICATION]
> **b.** Quelles dimensions changent d’un bassin à l’autre ? Dans quelle proportion ?

#### Solution

**a.** Les trois dimensions sont en mètres. Leur produit donne le volume en mètres cubes.

$$
\begin{aligned}
V &= L\times\ell\times h \\
  &= (50\times 25\times 3)\,\mathrm{m}^3 \\
  &= \boxed{3\,750\,\mathrm{m}^3}.
\end{aligned}
$$

Chaque mètre cube contient $1\,000$ litres. On obtient donc

$$
\begin{aligned}
V &= (3\,750\times 1\,000)\,\mathrm{L} \\
  &= \boxed{3\,750\,000\,\mathrm{L}}.
\end{aligned}
$$

**b.** La longueur et la largeur sont chacune divisées par deux. La hauteur reste de 3 m. Le volume est donc divisé deux fois par deux.

$$
\begin{aligned}
V_{\mathrm{mun}} &= (25\times 12{,}5\times 3)\,\mathrm{m}^3 \\
                 &= 937{,}5\,\mathrm{m}^3.
\end{aligned}
$$

On vérifie que $4\times 937{,}5=3\,750$. **Lucas a raison. La piscine municipale contient le quart du volume d’eau de la piscine olympique.**

### Q2
> [!INDICATION]
> On connaît la distance parcourue en 56 secondes. Comment ramener cette distance à une seconde ?

#### Solution

Margaret MacNeil parcourt 100 m en 56 s. On divise la distance par la durée.

$$
\begin{aligned}
v &= \frac{d}{t} \\
  &= \frac{100}{56}\,\mathrm{m/s} \\
  &\approx 1{,}7857\,\mathrm{m/s}.
\end{aligned}
$$

Le 5 des millièmes fait passer le chiffre des centièmes de 8 à 9. On retient **1,79 m/s**.

### Q3
> [!INDICATION]
> Utiliser la conversion donnée en partant du quotient exact de la question précédente.

#### Solution

À 1 m/s, on parcourt 3 600 m en une heure, soit 3,6 km. Pour passer des m/s aux km/h, on multiplie donc par 3,6.

$$
\begin{aligned}
v &= \frac{100}{56}\times 3{,}6\,\mathrm{km/h} \\
  &\approx 6{,}4286\,\mathrm{km/h} \\
  &\approx \boxed{6{,}43\,\mathrm{km/h}}.
\end{aligned}
$$

> [!PIEGE]
> Partir de 1,79 m/s donne $1{,}79\times 3{,}6=6{,}444$, soit 6,44 km/h au centième. Pour éviter cet écart, saisir $100\div 56\times 3{,}6$ en une seule fois.

### Q4
> [!INDICATION]
> **a.** La distance est le produit de la vitesse par le temps. Quelle opération permet de retrouver le temps ?

> [!INDICATION]
> **b.** Mettre les deux vitesses dans la même unité avant de les comparer.

#### Solution

**a.** Emma MacKeon parcourt en moyenne 1,92 m chaque seconde. On divise les deux membres de $d=v\times t$ par la vitesse.

$$
\begin{aligned}
t &= \frac{d}{v} \\
  &= \frac{100}{1{,}92}\,\mathrm{s} \\
  &\approx \boxed{52{,}08\,\mathrm{s}}.
\end{aligned}
$$

**b.** On convertit la vitesse d’Emma MacKeon en km/h.

$$
\begin{aligned}
v_{\text{crawl}} &= (1{,}92\times 3{,}6)\,\mathrm{km/h} \\
                 &= 6{,}912\,\mathrm{km/h}.
\end{aligned}
$$

Comme $6{,}912<7$, la personne qui marche à 7 km/h est plus rapide. **L’affirmation est vraie pour Emma MacKeon.**

> [!METHODE]
> Autre vérification possible avec les durées. À 7 km/h, on parcourt 70 fois 100 m en 3 600 s. Pour 100 m, on met donc $3\,600\div 70$ secondes, soit environ 51,43 s.

## Exercice 3 — Handball (20 points)

**Rappel de cours.** La moyenne se calcule en divisant la somme des valeurs par leur nombre. L’étendue mesure l’écart entre les deux valeurs extrêmes.

### Q1
> [!INDICATION]
> **a. et b.** Quelle colonne compte les buts marqués ? Quel total représente 100 % des tentatives ?

> [!INDICATION]
> **c.** En combien de parts égales faut-il répartir les réussites pour obtenir une moyenne par match ?

> [!INDICATION]
> **d.** Relever le plus grand et le plus petit nombre de tirs réussis.

#### Solution

**a.** Dans la colonne « Tirs réussis », on additionne les neuf valeurs.

$$
5+4+6+2+2+7+2+3+4=\boxed{35}.
$$

**b.** Les 35 tirs réussis font partie des 56 tirs tentés. La proportion de réussites est donc

$$
\begin{aligned}
p &= \frac{35}{56} \\
  &= 0{,}625.
\end{aligned}
$$

Le taux de réussite est de **62,5 %** car $0{,}625=\dfrac{62{,}5}{100}$.

**c.** Les 35 réussites se répartissent sur 9 matchs. La moyenne vaut

$$
\begin{aligned}
\overline{x} &= \frac{\text{nombre de tirs réussis}}{\text{nombre de matchs}} \\
             &= \frac{35}{9} \\
             &\approx 3{,}89.
\end{aligned}
$$

À l’unité près, Arthur réussit bien **4 tirs par match** en moyenne.

**d.** Arthur réussit au maximum 7 tirs, au match 6. Il réussit au minimum 2 tirs, aux matchs 4, 5 et 7. L’étendue vaut

$$
\begin{aligned}
E &= \text{maximum}-\text{minimum} \\
  &= 7-2 \\
  &= \boxed{5}.
\end{aligned}
$$

**L’entraîneur a raison.**

### Q2
> [!INDICATION]
> Quel indicateur diminue quand les résultats des matchs se resserrent ?

#### Solution

On rassemble les résultats des deux joueurs sur la saison.

| Indicateur | Arthur | Kevin |
|---|---:|---:|
| Pourcentage de tirs réussis | 62,5 % | 62,5 % |
| Moyenne par match à l’unité près | 4 | 4 |
| Étendue en nombre de tirs réussis | 5 | 2 |

Les deux premières lignes ne départagent pas les joueurs. Avec une étendue de 2 tirs contre 5 pour Arthur, Kevin a les résultats les plus réguliers. **L’entraîneur choisit Kevin.**

## Exercice 4 — Course en bateau aux JO (24 points)

Sur la figure de la page 5, on étudie d’abord la voile entière, puis les deux triangles de sommet $C$ qui ont les lattes pour bases.

### Q1
> [!INDICATION]
> Suivre le bord incliné de la voile. Quels segments parcourt-on de A à C ?

#### Solution

En allant de A à C, on passe par $F$ puis par $D$. On additionne les trois longueurs.

$$
\begin{aligned}
AC &= AF+FD+DC \\
   &= (2{,}9+1{,}5+2{,}4)\,\mathrm{m} \\
   &= \boxed{6{,}8\,\mathrm{m}}.
\end{aligned}
$$

### Q2
> [!INDICATION]
> Repérer le petit carré sur la figure. Quel côté se trouve en face de cet angle droit ?

> [!INDICATION]
> Écrire l’égalité de Pythagore et isoler le carré de la longueur cherchée.

#### Solution

**Rappel de cours.** Dans un triangle rectangle, le carré de la longueur de l’hypoténuse est la somme des carrés des longueurs des deux autres côtés.

Le triangle $ABC$ est rectangle en $B$. Son hypoténuse est donc $[AC]$. D’après le théorème de Pythagore,

$$
AC^2=AB^2+BC^2.
$$

On soustrait $AB^2$ de chaque côté, en exprimant les longueurs en mètres.

$$
\begin{aligned}
BC^2 &= AC^2-AB^2 \\
     &= 6{,}8^2-2{,}8^2 \\
     &= 46{,}24-7{,}84 \\
     &= 38{,}4.
\end{aligned}
$$

La longueur est positive. On prend la racine carrée, puis on arrondit au dixième.

$$
\begin{aligned}
BC &= \sqrt{38{,}4}\,\mathrm{m} \\
   &\approx 6{,}1968\,\mathrm{m} \\
   &\approx \boxed{6{,}2\,\mathrm{m}}.
\end{aligned}
$$

> [!METHODE]
> L’hypoténuse est le plus long côté. Une valeur de $BC$ supérieure à $AC$ signalerait une erreur dans le calcul.

### Q3
> [!INDICATION]
> Choisir $[AB]$ comme base du triangle. Quel segment issu de $C$ est perpendiculaire à cette base ?

#### Solution

La voile occupe la moitié d’un rectangle de dimensions $AB$ et $BC$. On garde la valeur exacte de la hauteur pour calculer l’aire.

$$
\begin{aligned}
\mathcal A &= \frac{AB\times BC}{2} \\
           &= \frac{2{,}8\times\sqrt{38{,}4}}{2}\,\mathrm{m}^2 \\
           &\approx 8{,}6755\,\mathrm{m}^2.
\end{aligned}
$$

L’aire de la grand-voile, arrondie au dixième, est **8,7 m²**.

### Q4
> [!INDICATION]
> Que signifie « aire maximale » dans le tableau ?

#### Solution

L’aire doit être inférieure ou égale à $8{,}75\,\mathrm{m}^2$. On compare les valeurs en mètres carrés avant arrondi.

$$
\frac{2{,}8\times\sqrt{38{,}4}}{2}<8{,}75.
$$

**La grand-voile respecte la condition d’aire.**

### Q5
> [!INDICATION]
> Repérer les deux triangles de sommet $C$ dont les bases sont parallèles. Quels côtés se correspondent ?

> [!INDICATION]
> Pour trouver le coefficient d’agrandissement, comparer les longueurs mesurées sur le bord incliné depuis $C$ jusqu’aux extrémités des lattes.

#### Solution

On calcule la longueur du côté $[CF]$.

$$
\begin{aligned}
CF &= CD+DF \\
   &= (2{,}4+1{,}5)\,\mathrm{m} \\
   &= 3{,}9\,\mathrm{m}.
\end{aligned}
$$

Dans le triangle $CFG$, on a $D\in[CF]$ et $E\in[CG]$. Les droites $(DE)$ et $(FG)$ sont parallèles.

On applique le théorème de Thalès aux triangles $CDE$ et $CFG$, en plaçant les longueurs du grand triangle au numérateur.

$$
\frac{FG}{DE}=\frac{CF}{CD}.
$$

On multiplie les deux membres par $DE$.

$$
\begin{aligned}
FG &= DE\times\frac{CF}{CD} \\
   &= 1{,}1\times\frac{3{,}9}{2{,}4}\,\mathrm{m} \\
   &= 1{,}7875\,\mathrm{m} \\
   &\approx \boxed{1{,}8\,\mathrm{m}}.
\end{aligned}
$$

> [!PIEGE]
> $DF$ mesure seulement une portion du bord entre les deux lattes. Les longueurs à comparer partent du sommet commun $C$.

### Q6
> [!INDICATION]
> Vérifier séparément le maximum autorisé et le minimum exigé.

#### Solution

| Caractéristique | Valeur calculée | Condition à respecter |
|---|---:|---:|
| Aire de la voile | Environ 8,6755 m² | Au plus 8,75 m² |
| Longueur de la grande latte | 1,7875 m | Au moins 1,7 m |

L’aire est inférieure au maximum et la longueur dépasse le minimum. **Le bateau peut participer aux JO.**

## Exercice 5 (12 points)

**Rappel de cours.** Les blocs s’exécutent de haut en bas. Quand plusieurs opérations sont imbriquées, le calcul commence par le bloc intérieur.

### Q1
> [!INDICATION]
> Dans le calcul de « résultat », quelle opération porte directement sur $x$ ? Que fait ensuite le bloc extérieur ?

#### Solution

Le programme demande un nombre et le conserve dans $x$. Il multiplie ce nombre par 5, puis ajoute 2 au produit. Il affiche donc le résultat de $5x+2$.

**La réponse est A.** L’algorithme B calculerait $2x+5$ et l’algorithme C calculerait $5x+5$.

### Q2
> [!INDICATION]
> Repérer le nombre placé entre « pendant » et « secondes » dans le dernier bloc.

#### Solution

Le bloc « dire » affiche le résultat pendant **2 secondes**. Les 5 secondes de la question suivante concernent le message « gagné ».

### Q3
> [!INDICATION]
> Partir du résultat attendu et remonter les opérations en sens inverse.

> [!INDICATION]
> Quelle opération annule l’addition ? Laquelle annule ensuite la multiplication ?

#### Solution

Le résultat voulu est 97. On soustrait 2 aux deux membres de l’équation, puis on les divise par 5.

$$
\begin{aligned}
5x+2 &= 97 \\
5x &= 97-2 \\
5x &= 95 \\
x &= \frac{95}{5} \\
x &= \boxed{19}.
\end{aligned}
$$

On vérifie en reprenant les opérations dans l’ordre du programme.

$$
5\times 19+2=97.
$$

**Il faut saisir 19 pour que le programme modifié affiche « gagné » pendant 5 secondes.**

## Bilan

- **Volumes.** Repérer les dimensions qui changent. Il y en a trois pour le cube et deux pour les piscines.
- **Vitesses.** Convertir dans la même unité et arrondir à la fin du calcul.
- **Statistiques.** Diviser les réussites par le nombre de tentatives pour la proportion, par le nombre de matchs pour la moyenne. Comparer les étendues pour la régularité.
- **Géométrie.** L’angle droit permet d’utiliser Pythagore et de choisir la hauteur du triangle. Les lattes parallèles permettent d’appliquer Thalès.
- **Programme de calcul.** Remonter les opérations pour trouver l’entrée, puis tester cette entrée dans le programme pour vérifier la sortie.
