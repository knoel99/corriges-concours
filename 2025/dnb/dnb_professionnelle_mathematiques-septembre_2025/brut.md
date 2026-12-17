# DNB Professionnelle — Mathématiques (septembre) 2025 · Corrigé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | mistral-large-4 | high · vitesse non renseignée | non renseignée | — |
| Révision | GPT-6.3 Astra | max · standard | 12/12/2026 | [voir le diff](https://github.com/knoel99/corriges-concours/commit/38f5d41c7a9c6ab13c34b0ca76c246022ffe75c3#diff-a3e78b61169d749984f9cc700aabe027ea30b92d5b5c808d430d0a992a8263fb) |

## Présentation du sujet

Épreuve de mathématiques du diplôme national du brevet (DNB), série professionnelle, session de septembre 2025 (code 25PROMATMEAG3, durée 2 h 00, 100 points, 10 pages dont les annexes 1, 2 et 3 sont à rendre avec la copie). L'utilisation de la calculatrice avec mode examen actif (ou d'une calculatrice sans mémoire « type collège ») est autorisée ; le dictionnaire est interdit. Le sujet comporte **cinq exercices indépendants**, à traiter dans l'ordre de son choix :

- **Exercice 1 (20 points)** — QCM de 5 questions à compléter sur l'annexe 1 : coordonnées dans un repère, probabilité, équation du premier degré, médiane, théorème de Thalès ;
- **Exercice 2 (22 points)** — statistiques sur les 10 premiers pays du classement des Jeux olympiques de Paris 2024 : deux classements, effectif total, moyenne, fréquences en pourcentage (annexe 2), diagramme en bâtons, proportion ;
- **Exercice 3 (20 points)** — estimation d'une distance sur une carte (échelle), puis consommation de carburant en fonction de la distance parcourue (proportionnalité, lecture graphique, autonomie) ;
- **Exercice 4 (23 points)** — installation de panneaux solaires : aire d'un rectangle, théorème de Pythagore, trigonométrie (tangente), pourcentages et double condition d'autorisation ;
- **Exercice 5 (15 points)** — facture de panneaux solaires chez deux fournisseurs et programme Scratch (lecture de blocs, adaptation à un second fournisseur, annexe 3).

## Exercice 1 (20 points) — QCM (annexe 1)

Pour chaque question, quatre réponses sont proposées et une seule est exacte ; une réponse correcte rapporte 4 points.

### Q1
#### Solution
Sur le repère de l'annexe 1, on lit 4 sur l'axe des abscisses et 3 sur l'axe des ordonnées.

$$\boxed{A(4\,;\,3) \text{ (troisième proposition)}}$$

### Q2
#### Solution
La probabilité de tirer une bille verte est le quotient de l'effectif favorable par l'effectif total :

$$
\begin{aligned}
P(\text{verte}) &= \frac{4}{32}\\
&= \frac{1}{8}
\end{aligned}
$$

$$\boxed{\text{Réponse : } \frac{1}{8} \text{ (deuxième proposition)}}$$

### Q3
#### Solution
$$
\begin{aligned}
5x - 4 &= 6\\
5x &= 10\\
x &= 2
\end{aligned}
$$

$$\boxed{\text{Réponse : } x = 2 \text{ (quatrième proposition)}}$$

### Q4
#### Solution
On ordonne la série : $5\,; 8\,; 9\,; 11\,; 13\,; 14\,; 15\,; 16\,; 17$. La série comporte 9 valeurs (effectif impair) : la médiane est la 5e valeur de la série ordonnée.

$$\boxed{\text{Médiane } = 13 \text{ (deuxième proposition)}}$$

### Q5
#### Solution
Les points A, D et E sont alignés, de même que les points A, B et C. Comme $(DB) \parallel (EC)$, on applique le **théorème de Thalès** aux triangles ADB et AEC.

$$
\begin{aligned}
\frac{AD}{AE} &= \frac{AB}{AC}\\
&= \frac{DB}{EC}
\end{aligned}
$$

Parmi les quatre propositions, seule la première est exacte.

$$\boxed{\text{Réponse : } \frac{AD}{AE} = \frac{AB}{AC} \text{ (première proposition)}}$$

## Exercice 2 (22 points) — les 10 premiers pays des Jeux olympiques 2024

Le classement est établi à partir du nombre de médailles d'or.

### Q1a
#### Solution
Nombre de médailles d'or : États-Unis 40, Chine 40, Japon 20, Australie 18, France 16. Quatre pays précèdent la France.

$$\boxed{\text{La France est 5e du classement.}}$$

### Q1b
#### Solution
Nombre total de médailles : États-Unis 126, Chine 91, Grande-Bretagne 65, France 64. Trois pays précèdent la France.

$$\boxed{\text{La France serait 4e du classement selon le nombre total de médailles.}}$$

### Q2a
#### Solution
$$
N = 40 + 40 + 20 + 18 + 16 + 15 + 14 + 13 + 12 + 12
$$

$$\boxed{N = 200 \text{ médailles d'or au total}}$$

### Q2b
#### Solution
$$
\begin{aligned}
\bar{n} &= \frac{N}{10}\\
&= \frac{200}{10}
\end{aligned}
$$

$$\boxed{\text{La moyenne est } 20 \text{ médailles d'or par pays.}}$$

### Q3
#### Solution
La fréquence en pourcentage des médailles d'or d'un pays vaut $\frac{\text{médailles d'or du pays}}{N} \times 100$, avec $N = 200$ :

```text
Pays             Médailles d'or  Fréquence (%)
---------------  --------------  -------------
États-Unis                   40             20
Chine                        40             20
Japon                        20             10
Australie                    18              9
France                       16              8
Pays-Bas                     15            7,5
Grande-Bretagne              14              7
Corée du Sud                 13            6,5
Italie                       12              6
Allemagne                    12              6
Total                       200            100
```

$$\boxed{\text{États-Unis : } 20\,\% \text{ ; France : } 8\,\% \text{ ; } N = 200}$$

### Q4
#### Solution
Le diagramme en bâtons comporte un bâton par pays, de hauteur égale à la fréquence (en %) calculée à la question 3, sur l'axe vertical gradué de 0 à 25 % :

```text
Pays             Hauteur du bâton (%)
---------------  --------------------
États-Unis                         20
Chine                              20
Japon                              10
Australie                           9
France                              8
Pays-Bas                          7,5
Grande-Bretagne                     7
Corée du Sud                      6,5
Italie                              6
Allemagne                           6
```

Sur l'annexe 2, il reste à tracer deux bâtons à partir de 0. Celui des **États-Unis** atteint **20 %**, comme celui de la Chine. Celui de la **France** atteint **8 %**, trois petites graduations au-dessus de 5 %.

### Q5
#### Solution
La proportion de médailles d'or parmi les médailles remportées par la France vaut :

$$
\begin{aligned}
\frac{16}{64} &= \frac{1}{4}\\
&= 0{,}25\\
&= 25\,\%
\end{aligned}
$$

Comme $25\,\% \neq 30\,\%$ :

$$\boxed{\text{L'affirmation du journaliste est fausse : 25 \% des médailles de la France sont des médailles d'or, pas 30 \%.}}$$

## Exercice 3 (20 points) — trajet Angoulême → Le Mont-Dore et consommation

### Q1
#### Solution
Le trajet en pointillés passe par Limoges (L) puis Tulle (T). Les segments [AL], [LT] et [TM] mesurent respectivement 5,9 cm, 5 cm et 6 cm sur la carte.

$$
\begin{aligned}
d_{\text{carte}} &= AL + LT + TM\\
&= 5{,}9 + 5 + 6\\
&= \boxed{16{,}9\ \text{cm}}
\end{aligned}
$$

### Q2
#### Solution
L'échelle indique que 2 cm sur la carte représentent $3\,000\,000$ cm en réalité, soit $30$ km ; donc 1 cm sur la carte représente 15 km en réalité. On multiplie les 16,9 cm du parcours par 15 pour obtenir la distance en kilomètres.

$$
\begin{aligned}
d_{\text{réelle}} &= 16{,}9 \times 15\\
&= \boxed{253{,}5\ \text{km}}
\end{aligned}
$$

### Q3a
#### Solution
Sur le graphique, les points sont alignés sur une **droite passant par l'origine** : la consommation est **proportionnelle** à la distance parcourue.

$$\boxed{\text{Oui, la consommation est proportionnelle à la distance parcourue.}}$$

(Cohérent avec la donnée de la question 3.c : 5 L pour 100 km, soit $0{,}05$ L/km.)

### Q3b
#### Solution
À partir de 800 km sur l'axe horizontal, on monte jusqu'à la droite, puis on lit la consommation sur l'axe vertical.

$$\boxed{40 \text{ L}}$$

($800 \times 0{,}05 = 40$ L.)

### Q3c
#### Solution
La voiture consomme 5 L pour 100 km. Avec un réservoir plein de 35 L, le nombre de kilomètres parcourables est :

$$
\begin{aligned}
d &= \frac{35}{5} \times 100\\
&= 700
\end{aligned}
$$

$$\boxed{\text{La voiture peut parcourir } 700 \text{ km avec un réservoir plein.}}$$

Comme $700 < 800$, **il faudra reprendre de l'essence**. Pour les 100 km restants, 5 L supplémentaires suffisent.

## Exercice 4 (23 points) — installation de panneaux solaires

### Q1a
#### Solution
Un panneau possède une longueur $L = 1{,}70$ m et une largeur $l = 1{,}10$ m, avec quatre angles droits : c'est un **rectangle**.

$$\boxed{\text{Un panneau solaire a la forme d'un rectangle.}}$$

### Q1b
#### Solution
L'aire d'un rectangle vaut longueur × largeur :

$$
\begin{aligned}
\mathcal{A} &= 1{,}70 \times 1{,}10\\
&= 1{,}87
\end{aligned}
$$

$$\boxed{\text{L'aire d'un panneau solaire est } 1{,}87 \text{ m}^2.}$$

### Q1c
#### Solution
$$
\begin{aligned}
\mathcal{A}_{10} &= 10 \times 1{,}87\\
&= 18{,}7
\end{aligned}
$$

$$\boxed{\text{Les 10 panneaux occupent } 18{,}7 \text{ m}^2 \text{ (environ 19 m}^2\text{).}}$$

### Q2a
#### Solution
Dans la vue de côté de la toiture, le triangle AIC a un angle droit en I (codé sur la figure) ; de plus $AI = 4$ m $\neq IC = 3$ m, donc il n'est pas isocèle.

$$\boxed{\text{Le triangle AIC est rectangle (en I).}}$$

### Q2b
#### Solution
Le triangle AIC étant rectangle en I, d'après le **théorème de Pythagore** :

$$
\begin{aligned}
AC^2 &= AI^2 + IC^2\\
&= 4^2 + 3^2\\
&= 16 + 9\\
&= 25
\end{aligned}
$$

$$
\begin{aligned}
AC &= \sqrt{25}\\
&= 5
\end{aligned}
$$

$$\boxed{AC = 5 \text{ m}}$$

### Q3a
#### Solution
Avec les 19 m² retenus dans l'énoncé, la proportion occupée est

$$
\frac{19}{50} = 0{,}38
$$

**Les panneaux occupent donc environ 38 % de la surface d'AEGC.** Avec l'aire exacte de 18,7 m², on obtient $18{,}7 / 50 = 0{,}374$, soit 37,4 %.

### Q3b
#### Solution
Dans le triangle AIC rectangle en I, par rapport à l'angle $\alpha$ situé en A, le côté [IC] est le côté **opposé** et le côté [AI] est le côté **adjacent** :

$$
\begin{aligned}
\tan\alpha &= \frac{\text{côté opposé}}{\text{côté adjacent}}\\
&= \frac{IC}{AI}
\end{aligned}
$$

$$\boxed{\text{Le rapport qui permet de calculer directement } \tan\alpha \text{ est } \frac{IC}{AI} \text{ (deuxième proposition).}}$$

### Q3c
#### Solution
$$
\begin{aligned}
\tan\alpha &= \frac{IC}{AI}\\
&= \frac{3}{4}\\
&= 0{,}75
\end{aligned}
$$

$$\boxed{\tan\alpha = 0{,}75}$$

### Q3d
#### Solution
- **Condition 1** : $38\,\% < 40\,\%$ (question 3a) → condition respectée.
- **Condition 2** : $\tan\alpha = 0{,}75 < 0{,}839$ (question 3.c) → condition respectée.

$$\boxed{\text{Oui, Léa peut installer les 10 panneaux solaires sur le toit : les deux conditions sont respectées.}}$$

## Exercice 5 (15 points) — deux fournisseurs et programme Scratch

### Q1
#### Solution
$$
\begin{aligned}
\text{Facture} &= 5 \times 110 + 5 \times 140\\
&= 550 + 700\\
&= 1\,250
\end{aligned}
$$

$$\boxed{\text{La facture s'élève à } 1\,250 \text{ euros.}}$$

### Q2
#### Solution
La ligne 6 du programme calcule le **montant total de la commande** chez le premier fournisseur, c'est-à-dire la somme du coût des panneaux de type A et du coût des panneaux de type B :

$$
\text{montant} = 110 \times n_A + 140 \times n_B
$$

où $n_A$ et $n_B$ sont les nombres de panneaux de chaque type demandés au début du programme.

### Q3
#### Solution
Les trois cases blanches se trouvent à la **ligne 6** de l'annexe 3. De gauche à droite, on inscrit **90**, **B** et **150**. La variable B contient le nombre de panneaux de type B.

```text
mettre [prix] à ((A × 90) + (B × 150))
```

### Q4
#### Solution
C'est la **ligne 7**. Le bloc « dire » affiche le texte « Le montant de la commande est », la valeur de la variable `prix` calculée à la ligne 6 et le mot « euros ».

$$\boxed{\text{Le montant de la commande s'affiche à la ligne 7.}}$$

## Bilan

- **QCM (exercice 1)** : $A(4\,;\,3)$, abscisse d'abord ; en cas d’équiprobabilité, probabilité = cas favorables / cas possibles ($\frac{4}{32} = \frac{1}{8}$) ; résolution de $5x - 4 = 6$ ($x = 2$) ; médiane d'une série ordonnée de 9 valeurs (5e valeur : 13) ; théorème de Thalès $\frac{AD}{AE} = \frac{AB}{AC} = \frac{DB}{EC}$.
- **Statistiques (exercice 2)** : classement selon un critère ; effectif total $N = 200$ ; moyenne $\bar{n} = 20$ ; fréquences en % (partie / total × 100 : États-Unis et Chine 20 %, France 8 %) ; diagramme en bâtons ; proportion $\frac{16}{64} = 25\,\%$ (l'affirmation « 30 % » est fausse).
- **Carte et proportionnalité (exercice 3)** : à l'échelle de la carte, 1 cm représente 15 km, donc 16,9 cm représentent 253,5 km ; graphique de consommation = droite passant par l'origine → proportionnalité, lecture 40 L pour 800 km ; autonomie $\frac{35}{5} \times 100 = 700$ km < 800 km → il faut ajouter au moins 5 L.
- **Géométrie et trigonométrie (exercice 4)** : aire du rectangle $1{,}70 \times 1{,}10 = 1{,}87$ m², 10 panneaux = 18,7 m² ; triangle AIC rectangle en I, Pythagore : $AC = 5$ m ; $\tan\alpha = \frac{IC}{AI} = 0{,}75 < 0{,}839$ ; proportion $\frac{19}{50} = 38\,\% < 40\,\%$ → les deux conditions sont remplies, l'installation est autorisée.
- **Calcul et algorithmique (exercice 5)** : facture $5 \times 110 + 5 \times 140 = 1\,250$ € ; la ligne 6 calcule le montant total, la ligne 7 l'affiche ; pour le second fournisseur, remplacer 110 par 90 et 140 par 150.
