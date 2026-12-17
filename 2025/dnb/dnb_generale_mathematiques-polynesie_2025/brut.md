# DNB Générale — Mathématiques — Polynésie 2025 · Corrigé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | mistral-large-4 | high · vitesse non renseignée | non renseignée | — |
| Révision | GPT-6.3 Astra | max · standard | 12/12/2026 | [voir le diff](https://github.com/knoel99/corriges-concours/commit/34cbba534bcd91cfbfc07af0f574c439af3d8008#diff-9ab62f52b446015a2ec461e5a9368c90233aaac60a0980771fc9cde55294dc7e) |

## Présentation du sujet

Épreuve de mathématiques du diplôme national du brevet (DNB), série générale, session 2025 — sujet de Polynésie (code 25GENMATPO1, durée 2 h 00, 100 points, 6 pages). L'usage de la calculatrice avec mode examen activé (ou de la calculatrice sans mémoire « type collège ») est autorisé ; l'utilisation du dictionnaire est interdite. Le sujet est constitué de **cinq exercices indépendants**, que le candidat peut traiter dans l'ordre de son choix :

- **Exercice 1 (20 points)** — statistiques et tableur : lecture d'une feuille de calcul (répartition par âge), formule de somme, proportion, moyenne, augmentation en pourcentage ;
- **Exercice 2 (22 points)** — géométrie dans le plan : longueurs, théorème de Pythagore, trigonométrie (sinus), parallélisme, théorème de Thalès, périmètre et durée d'un parcours ;
- **Exercice 3 (20 points)** — questionnaire à choix multiple (QCM, une seule réponse exacte) : calcul numérique, décomposition en produit de facteurs premiers, aire d'un rectangle, lecture de figure, translation ;
- **Exercice 4 (20 points)** — programme de calcul et fonction affine : vérification sur un exemple, expression littérale, développement, représentation graphique, image, équation ;
- **Exercice 5 (18 points)** — probabilités puis algorithmique (blocs de type Scratch) : équiprobabilité, événements, simulation de deux lancers.

## Exercice 1 (20 points) — statistiques et tableur

L'association sportive d'un collège propose une activité escalade. La feuille de calcul obtenue avec un tableur indique la répartition par âge des élèves inscrits : les effectifs par âge figurent en ligne 2 et la cellule H2 doit recevoir le nombre total d'inscrits.

### Q1
#### Solution

L'âge de 12 ans figure en D1. On lit en D2 que **8 élèves** de 12 ans sont inscrits à l'escalade.

### Q2
#### Solution

Le nombre total d'inscrits est la somme de tous les effectifs du tableau :

$$
\begin{aligned}
N &= 1 + 3 + 8 + 12 + 4 + 2\\
&= \boxed{30}.
\end{aligned}
$$

### Q3
#### Solution

La cellule H2 est située en ligne 2, juste après les cellules contenant les effectifs : on y saisit la somme de la plage des effectifs de la ligne 2, soit :

```text
=SOMME(B2:G2)
```

(la plage recouvre toutes les cellules d'effectifs de la ligne 2 ; la formule attendue est de la forme `=SOMME(...)`).

### Q4
#### Solution

Il y a 4 élèves de 14 ans et 2 de 15 ans, soit $4 + 2 = 6$ élèves de 14 ans ou plus. Leur proportion est $\frac{6}{30} = \frac{1}{5}$.

**Oui, le professeur a raison.**

### Q5
#### Solution

On multiplie chaque âge par l'effectif correspondant, puis on divise la somme de ces produits par le nombre total d'inscrits.

$$
\begin{aligned}
\bar{a} &= \frac{10 \times 1 + 11 \times 3 + 12 \times 8 + 13 \times 12 + 14 \times 4 + 15 \times 2}{30}\\
&= \frac{381}{30}\\
&= \boxed{12{,}7 \text{ ans}}.
\end{aligned}
$$

**Non, la moyenne a diminué**, puisqu'elle était de 13 ans l'an dernier.

### Q6
#### Solution

Une hausse de 10 % revient à multiplier le nombre total d'inscrits par le coefficient multiplicateur $1 + \frac{10}{100} = 1{,}10$ :

$$
\begin{aligned}
N' &= 1{,}10 \times N\\
&= 1{,}10 \times 30\\
&= \boxed{33}.
\end{aligned}
$$

L'association prévoit donc **33 inscrits** l'année prochaine.

## Exercice 2 (22 points) — le jardin botanique

Le jardin botanique est représenté par le quadrilatère ABCD. Données de l'énoncé : $AB = 500$ m, $BE = 250$ m, $DE = 750$ m ; les segments [AC] et [BD] se coupent au point E. Les angles droits sont codés en A, en D et en E sur la figure.

### Q1
#### Solution

Le point E appartient au segment [BD], donc :

$$
\begin{aligned}
DB &= DE + EB\\
&= 750 + 250\\
&= \boxed{1\,000 \text{ m}}.
\end{aligned}
$$

### Q2
#### Solution

Le triangle ABD est rectangle en A : d'après le **théorème de Pythagore**, le carré de l'hypoténuse [DB] égale la somme des carrés des deux autres côtés.

$$
\begin{aligned}
AD^2 + AB^2 &= DB^2\\
AD^2 &= DB^2 - AB^2\\
&= 1\,000^2 - 500^2\\
&= 1\,000\,000 - 250\,000\\
&= 750\,000.
\end{aligned}
$$

$$
\begin{aligned}
AD &= \sqrt{750\,000}\\
&\approx 866{,}03 \text{ m}.
\end{aligned}
$$

**La longueur AD, arrondie au mètre, est $\boxed{866 \text{ m}}$.**

### Q3a
#### Solution

Dans le triangle ABE rectangle en E (angle droit codé sur la figure), par rapport à l'angle $\widehat{EAB}$, le côté [BE] est le côté opposé et [AB] est l'hypoténuse :

$$
\begin{aligned}
\sin\left(\widehat{EAB}\right) &= \frac{BE}{AB}\\
&= \frac{250}{500}\\
&= \boxed{\frac{1}{2} = 0{,}5}.
\end{aligned}
$$

### Q3b
#### Solution

Dans le triangle ABE rectangle en E, l'angle $\widehat{EAB}$ est aigu. Son sinus vaut $0{,}5$ d'après la question 3a. Avec la calculatrice en mode degrés, on obtient

$$
\begin{aligned}
\widehat{EAB} &= \sin^{-1}(0{,}5)\\
&= \boxed{30^\circ}.
\end{aligned}
$$

### Q4a
#### Solution

Les angles droits codés en A et en D indiquent que $(AB) \perp (AD)$ et $(DC) \perp (AD)$. Deux droites perpendiculaires à une même droite sont parallèles. On en déduit que

$$
\boxed{(AB) \parallel (DC)}.
$$

### Q4b
#### Solution

Les points A, E, C sont alignés, les points B, E, D sont alignés, et (AB) ∥ (DC) d'après la question 4a. D'après le **théorème de Thalès** dans la configuration de sommet E :

$$
\begin{aligned}
\frac{CD}{AB} &= \frac{DE}{BE}\\
CD &= AB \times \frac{DE}{BE}\\
&= 500 \times \frac{750}{250}\\
&= 500 \times 3\\
&= \boxed{1\,500 \text{ m}}.
\end{aligned}
$$

### Q5
#### Solution

Le piéton fait le tour du jardin botanique, donc il parcourt le périmètre du quadrilatère ABCD :

$$
\begin{aligned}
P &= AB + BC + CD + DA\\
&\approx 500 + 1\,323 + 1\,500 + 866\\
&\approx 4\,189 \text{ m}.
\end{aligned}
$$

La durée du parcours vaut la distance divisée par la vitesse moyenne :

$$
\begin{aligned}
t &= \frac{P}{v}\\
&\approx \frac{4\,189}{1{,}1}\\
&\approx 3\,808 \text{ s}.
\end{aligned}
$$

Une heure vaut $3\,600$ s. Comme $3\,808 > 3\,600$, **le tour du jardin prend plus d'une heure**, environ 1 h 3 min 28 s.

## Exercice 3 (20 points) — questionnaire à choix multiple

Pour chaque question, quatre réponses sont proposées et une seule est exacte ; on recopie le numéro de la question et la réponse choisie. Aucune justification n'est demandée.

### Q1
#### Solution

$(-3)^2 = (-3) \times (-3) = 9$ (le carré d'un nombre négatif est positif).

$$
\boxed{(-3)^2 = 9 \text{ : réponse D.}}
$$

### Q2
#### Solution

$$
\begin{aligned}
360 &= 36 \times 10\\
&= (2^2 \times 3^2) \times (2 \times 5)\\
&= \boxed{2^3 \times 3^2 \times 5}.
\end{aligned}
$$

**Réponse D.** Les produits A et B valent aussi 360, mais 9 dans A et 8 dans B ne sont pas premiers. Le produit C vaut 504.

### Q3
#### Solution

L'aire d'un rectangle vaut longueur × largeur, donc la longueur vaut :

$$
\begin{aligned}
L &= \frac{\mathcal{A}}{l}\\
&= \frac{135}{3}\\
&= 45 \text{ cm}.
\end{aligned}
$$

$$
\boxed{\text{Réponse B : 45 cm.}}
$$

### Q4
#### Solution

Les marques indiquent que $DE = BD = x$. On lit aussi $EG = 3$. Ainsi,

$$
\begin{aligned}
BG &= BD + DE + EG\\
&= x + x + 3\\
&= \boxed{2x + 3}.
\end{aligned}
$$

**Réponse D.**

### Q5
#### Solution

Pour aller de D à M, on se déplace d'une colonne vers la gauche et de deux lignes vers le bas. Par ce même déplacement, G devient K, F devient B, H devient O et I devient L.

**Réponse C.** L'image de GFHI est le rectangle **KBOL**.

## Exercice 4 (20 points) — programme de calcul et fonction affine

À partir du même nombre de départ, on ajoute 4 d'un côté et on soustrait 2 de l'autre. On multiplie les deux résultats, puis on soustrait le carré du nombre de départ.

### Q1
#### Solution

Avec 5 comme nombre de départ : $5 + 4 = 9$ et $5 - 2 = 3$ ; on multiplie les deux résultats : $9 \times 3 = 27$ ; on soustrait le carré du nombre de départ : $27 - 5^2 = 27 - 25$.

$$
\begin{aligned}
(5 + 4) \times (5 - 2) - 5^2 &= 9 \times 3 - 25\\
&= 27 - 25\\
&= \boxed{2}.
\end{aligned}
$$

### Q2a
#### Solution

Le programme calcule $(x + 4) \times (x - 2)$, puis soustrait $x^2$ :

$$
\boxed{\text{Expression C : } (x + 4) \times (x - 2) - x^2.}
$$

### Q2b
#### Solution

En développant :

$$
\begin{aligned}
(x + 4)(x - 2) - x^2 &= x^2 - 2x + 4x - 8 - x^2\\
&= \boxed{2x - 8}.
\end{aligned}
$$

### Q3a
#### Solution

$f(x) = 2x - 8$ est une fonction **affine** : sa représentation graphique est une **droite**, de coefficient directeur $2$ et d'ordonnée à l'origine $-8$.

Elle passe par les points $(0 ; -8)$ (car $f(0) = -8$) et $(4 ; 0)$ (car $f(4) = 0$).

- La représentation n°1 n'est pas une droite (c'est une courbe) : ce ne peut pas être la courbe de $f$, qui est une droite.
- La droite n°2 coupe l'axe des abscisses en $(-4\,; 0)$, alors que la droite représentant $f$ le coupe en $(4\,; 0)$.

C'est donc bien la représentation n°3.

### Q3b
#### Solution

$$
f(4) = 2 \times 4 - 8 = \boxed{0}
$$

### Q4
#### Solution

On cherche le nombre de départ $x$ tel que le résultat du programme vaut 100, c'est-à-dire tel que $f(x) = 100$ :

$$
\begin{aligned}
2x - 8 &= 100\\
2x &= 108\\
x &= \boxed{54}.
\end{aligned}
$$

**Il faut choisir 54 comme nombre de départ.**

## Exercice 5 (18 points) — probabilités et simulation

**Partie A — Tom lance un dé équilibré à 12 faces numérotées de 1 à 12 (questions 1 à 3).** La photo du dé (image) montre le résultat 3 ; le dé est équilibré.

### Q1 — Partie A
#### Solution

Le dé est équilibré et comporte 12 faces numérotées de 1 à 12 : les 12 issues sont **équiprobables**. Une seule face porte le numéro 4. On obtient donc

$$
\boxed{P(\text{obtenir 4}) = \frac{1}{12}.}
$$

### Q2 — Partie A
#### Solution

Les résultats pairs sont 2, 4, 6, 8, 10 et 12 : il y en a 6 sur 12.

$$
\begin{aligned}
P(\text{nombre pair}) &= \frac{6}{12}\\
&= \boxed{\frac{1}{2}}.
\end{aligned}
$$

### Q3 — Partie A
#### Solution

Les multiples de 3 entre 1 et 12 sont 3, 6, 9 et 12 : il y en a 4 sur 12.

$$
\begin{aligned}
P(\text{multiple de 3}) &= \frac{4}{12}\\
&= \frac{1}{3}\\
&\approx 0{,}333.
\end{aligned}
$$

Comme $\frac{1}{3} = \frac{10}{30}$ et $0{,}3 = \frac{9}{30}$, la probabilité d'obtenir un multiple de 3 est strictement supérieure à $0{,}3$. **Oui, Tom a raison.**

**Partie B — Simulation du lancer de deux dés à 12 faces (bloc « Lancer »).** Le bloc « Lancer » du programme de Tom simule le lancer des deux dés et calcule la somme obtenue. On rappelle que l'instruction « nombre aléatoire entre 1 et 12 » renvoie au hasard un entier parmi 1, 2, …, 12.

### Q1 — Partie B (compléter le bloc « Lancer »)
#### Solution

Les lignes 2 et 3 simulent chacune le lancer d'un dé à 12 faces. La ligne 4 enregistre la somme des deux valeurs obtenues.

```text
2  mettre Dé 1 à (nombre aléatoire entre 1 et 12)
3  mettre Dé 2 à (nombre aléatoire entre 1 et 12)
4  mettre Résultat à (Dé 1 + Dé 2)
```

### Q2 — Partie B (lecture du programme)
#### Solution

Si le résultat du dé n°1 vaut 8 et celui du dé n°2 vaut 3, le programme calcule la somme :

$$
8 + 3 = \boxed{11}
$$

La variable « Résultat » vaut 11. Comme $11 > 6$, la condition est vraie. Le programme affiche **« Gagné ! » pendant 2 secondes**.

## Bilan

- **Exercice 1** — On lit 8 élèves de 12 ans en D2. La formule `=SOMME(B2:G2)` en H2 donne 30 inscrits. Les 6 élèves de 14 ans ou plus représentent un cinquième du total. La moyenne passe de 13 à 12,7 ans. La hausse prévue de 10 % porterait l'effectif à 33 élèves.
- **Exercice 2** — Le triangle ABD est rectangle en A. Avec $DB = 1\,000$ m, on obtient $AD \approx 866$ m par le théorème de Pythagore. Dans ABE rectangle en E, le sinus de l'angle $\widehat{EAB}$ vaut $\frac{1}{2}$, d'où un angle de $30^\circ$. Les droites (AB) et (DC) sont toutes deux perpendiculaires à (AD), donc parallèles. Le théorème de Thalès donne $CD = 1\,500$ m. Pour un périmètre d'environ 4 189 m, le trajet dure environ 3 808 s, soit plus d'une heure.
- **Exercice 3 (QCM)** — Q1 D ($9$), Q2 D ($2^3 \times 3^2 \times 5$), Q3 B ($45$ cm), Q4 D ($2x + 3$), Q5 C (KBOL).
- **Exercice 4** : le programme calcule $(x + 4)(x - 2) - x^2$ (expression C), qui se développe en $2x - 8$.
  $f$ est affine, sa courbe est la droite passant par $(0 ; -8)$ et $(4 ; 0)$ : c'est la représentation n°3 ; $f(4) = 0$ ; l'équation $2x - 8 = 100$ donne $x = 54$.
- **Exercice 5** : dé équilibré à 12 faces → équiprobabilité : $P(4) = \frac{1}{12}$, $P(\text{pair}) = \frac{6}{12} = \frac{1}{2}$, $P(\text{multiple de 3}) = \frac{4}{12} = \frac{1}{3} \approx 0{,}33 > 0{,}3$ (Tom a raison). Le bloc « Lancer » additionne les deux tirages. La somme de 8 et 3 dépasse 6, donc le programme affiche « Gagné ! » pendant 2 secondes.
