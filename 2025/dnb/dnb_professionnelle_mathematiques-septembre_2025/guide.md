# DNB Professionnelle — Mathématiques (septembre) 2025 · Corrigé guidé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | mistral-large-4 | high · vitesse non renseignée | non renseignée | — |
| Révision | GPT-6.3 Astra | max · standard | 12/12/2026 | [voir le diff](https://github.com/knoel99/corriges-concours/commit/38f5d41c7a9c6ab13c34b0ca76c246022ffe75c3#diff-55a99aeb87d30bdc3702d62abe50c2fc05f27fa954b6eb5f043f5e8efb9be90b) |

## Présentation du sujet

Épreuve de mathématiques du diplôme national du brevet (DNB), série professionnelle, session de septembre 2025 (code 25PROMATMEAG3, durée 2 h 00, 100 points, 10 pages). Les annexes 1 (QCM de l'exercice 1), 2 (tableau et axes du diagramme de l'exercice 2) et 3 (script de l'exercice 5) sont à rendre avec la copie. Calculatrice avec mode examen actif (ou « type collège ») autorisée, dictionnaire interdit.

**Découpage et notions mobilisées** — cinq exercices indépendants, donc traitables dans n'importe quel ordre :

- **Exercice 1 (20 points, QCM, 5 questions × 4 points)** : lecture de coordonnées dans un repère, probabilité à une épreuve, équation du premier degré, médiane d'une série, théorème de Thalès ;
- **Exercice 2 (22 points)** : statistiques sur les 10 premiers pays des Jeux olympiques de Paris 2024 — deux classements, effectif total, moyenne, fréquences en pourcentage, diagramme en bâtons, proportion ;
- **Exercice 3 (20 points)** : lecture d'échelle sur une carte (conversions), puis graphique consommation / distance — proportionnalité, lecture graphique, calcul d'autonomie ;
- **Exercice 4 (23 points)** : panneaux solaires — aire d'un rectangle, théorème de Pythagore, tangente dans un triangle rectangle, pourcentage, double condition ;
- **Exercice 5 (15 points)** : calcul d'une facture, lecture d'un programme Scratch (séquence, variables, affichage) et adaptation à un second tarif.

**Difficulté et gestion du temps** : 2 h pour 5 exercices indépendants, soit environ 20–25 minutes par exercice. Aucun exercice ne bloque les autres. **Questions abordables à ne pas laisser passer** : le QCM (points rapides, 4 points par bonne réponse), les calculs chiffrés de l'exercice 2 (sommes, moyenne, pourcentages), Pythagore et la tangente de l'exercice 4, la facture de l'exercice 5. En cas de blocage sur une lecture graphique, laisser une trace de recherche et avancer.

## Exercice 1 (20 points) — QCM (annexe 1)

QCM sans justification : une seule réponse exacte par question, 4 points par bonne réponse. **Rappel de cours** : dans un repère du plan, les coordonnées d'un point s'écrivent $(x\,;\,y)$ entre parenthèses — abscisse $x$ sur l'axe horizontal, ordonnée $y$ sur l'axe vertical.

Si toutes les issues ont la même probabilité, celle d'un événement vaut $\frac{\text{nombre de cas favorables}}{\text{nombre de cas possibles}}$. Quand l'effectif $n$ est impair, la médiane est la valeur de rang $\frac{n+1}{2}$ dans la série ordonnée.

Le théorème de Thalès donne des rapports de longueurs égaux lorsque deux droites parallèles coupent deux droites sécantes.

### Q1
> [!INDICATION]
> Quelle est la notation usuelle des coordonnées d'un point du plan ? Quels symboles faut-il utiliser, et lesquels sont exclus d'emblée parmi les quatre propositions ?

> [!INDICATION]
> Dans quel ordre lit-on les deux nombres ? Comment le graphique permet-il de distinguer $(3\,;\,4)$ de $(4\,;\,3)$ ?

#### Solution
Les coordonnées d'un point se notent $(x\,;\,y)$ entre **parenthèses**, l'abscisse d'abord (axe horizontal), l'ordonnée ensuite (axe vertical). Les propositions $[3\,;\,4]$ et $\{4\,;\,3\}$ sont exclues par la notation. Sur le repère de l'annexe 1, on lit 4 sur l'axe des abscisses et 3 sur l'axe des ordonnées.

$$\boxed{A(4\,;\,3) \text{ (troisième proposition)}}$$

> [!PIEGE]
> Ne pas confondre crochets, accolades et parenthèses : seules les parenthèses servent pour des coordonnées ; ne pas inverser abscisse et ordonnée.

### Q2
> [!INDICATION]
> Chaque bille a la même chance d'être tirée. Quels sont ici l'effectif favorable et l'effectif total ?

#### Solution
Il y a 4 billes vertes dans un sac de 32 billes, donc :

$$
\begin{aligned}
P(\text{verte}) &= \frac{4}{32}\\
&= \frac{1}{8}
\end{aligned}
$$

$$\boxed{\text{Réponse : } \frac{1}{8} \text{ (deuxième proposition)}}$$

> [!METHODE]
> Toujours simplifier la fraction au maximum : $\frac{4}{32} = \frac{1}{8}$, ce qui permet de reconnaître la bonne proposition sans calcul approché.

### Q3
> [!INDICATION]
> On veut isoler $x$ dans $5x - 4 = 6$. Quelle opération fait-on des deux côtés pour éliminer le $-4$, puis pour éliminer le coefficient 5 ?

#### Solution
$$
\begin{aligned}
5x - 4 &= 6\\
5x &= 10\\
x &= 2
\end{aligned}
$$

$$\boxed{\text{Réponse : } x = 2 \text{ (quatrième proposition)}}$$

> [!PIEGE]
> L'erreur classique est de soustraire 4 au lieu d'ajouter 4, ou de diviser 6 par 5 au lieu de diviser 10 par 5.

### Q4
> [!INDICATION]
> Quelle définition de la médiane applique-t-on ? Faut-il d'abord ordonner la série ? Combien de valeurs comporte-t-elle, et laquelle est au centre ?

#### Solution
On ordonne la série : $5\,; 8\,; 9\,; 11\,; 13\,; 14\,; 15\,; 16\,; 17$. Elle comporte 9 valeurs (effectif impair) : la médiane est la 5e valeur.

$$\boxed{\text{Médiane } = 13 \text{ (deuxième proposition)}}$$

> [!PIEGE]
> Ne pas confondre médiane et moyenne : la médiane se lit sur la série **ordonnée**, la moyenne se calcule.

### Q5
> [!INDICATION]
> Quelle configuration reconnaît-on sur la figure ? (DB) est parallèle à (EC) : quel théorème s'applique, et entre quels points ?

> [!INDICATION]
> Quels sont les trois rapports de longueurs égaux écrits par ce théorème ? Laquelle des quatre égalités proposées compare deux de ces rapports ?

#### Solution
Les points A, D et E sont alignés, de même que les points A, B et C. Comme $(DB) \parallel (EC)$, on applique le **théorème de Thalès** aux triangles ADB et AEC.

$$
\begin{aligned}
\frac{AD}{AE} &= \frac{AB}{AC}\\
&= \frac{DB}{EC}
\end{aligned}
$$

Parmi les quatre propositions, seule la première, $\frac{AD}{AE} = \frac{AB}{AC}$, est exacte.

$$\boxed{\text{Réponse : } \frac{AD}{AE} = \frac{AB}{AC} \text{ (première proposition)}}$$

> [!METHODE]
> Thalès = « deux sécantes issues d'un même point, coupées par deux parallèles » → rapports égaux sur chaque sécante : $\frac{AD}{AE} = \frac{AB}{AC}$ (côtés du « petit » triangle sur côtés du « grand » triangle).

## Exercice 2 (22 points) — les 10 premiers pays des Jeux olympiques 2024

Exercice de statistiques sur le tableau du classement (or, argent, bronze, total). **Rappel de cours** : le classement selon un critère se fait en comparant les valeurs de ce critère. L'effectif total $N$ est la somme des effectifs. La moyenne vaut $\frac{\text{somme des valeurs}}{\text{effectif}}$. La fréquence en pourcentage d'une partie vaut $\frac{\text{partie}}{\text{total}} \times 100$. Dans un diagramme en bâtons, la hauteur de chaque bâton est proportionnelle à l'effectif (ou à la fréquence) représentée. Une proportion se compare à un pourcentage après conversion.

### Q1a
> [!INDICATION]
> Quel critère de classement est utilisé ici ? Combien de pays ont strictement plus de médailles d'or que la France ?

#### Solution
Par médailles d'or : États-Unis 40, Chine 40, Japon 20, Australie 18, France 16. Quatre pays précèdent la France.

$$\boxed{\text{La France est 5e du classement.}}$$

### Q1b
> [!INDICATION]
> Même question avec la colonne « nombre total de médailles » : quels pays ont un total supérieur à celui de la France ?

#### Solution
Par nombre total de médailles : États-Unis 126, Chine 91, Grande-Bretagne 65, France 64. Trois pays précèdent la France.

$$\boxed{\text{La France serait 4e.}}$$

### Q2a
> [!INDICATION]
> Que demande-t-on ? Quelle colonne faut-il additionner, et combien de pays comporte-t-elle ?

#### Solution
$$
N = 40 + 40 + 20 + 18 + 16 + 15 + 14 + 13 + 12 + 12
$$

$$\boxed{N = 200 \text{ médailles d'or au total}}$$

### Q2b
> [!INDICATION]
> Rappel : la moyenne se calcule à partir de la somme et de l'effectif. Quel est ici l'effectif (nombre de pays) ?

#### Solution
$$
\begin{aligned}
\bar{n} &= \frac{N}{10}\\
&= \frac{200}{10}
\end{aligned}
$$

$$\boxed{\text{La moyenne est } 20 \text{ médailles d'or par pays.}}$$

### Q3
> [!INDICATION]
> La fréquence en % d'un pays vaut $\frac{\text{ses médailles d'or}}{N} \times 100$. Quelle valeur de $N$ faut-il utiliser (question 2a) ?

> [!INDICATION]
> Quelles cases du tableau de l'annexe 2 faut-il compléter ? Vérifier que la somme des fréquences vaut 100 %.

#### Solution
On calcule les deux fréquences manquantes avec $N = 200$.

$$
\begin{aligned}
\text{États-Unis}\quad &\frac{40}{200}\times 100 = 20\\
\text{France}\quad &\frac{16}{200}\times 100 = 8
\end{aligned}
$$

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

> [!PIEGE]
> Le total $N$ est la somme des médailles d'or (200), pas le nombre de pays (10) : la fréquence de la Chine vaut $\frac{40}{200} = 20\,\%$, pas $\frac{40}{10}$.

### Q4
> [!INDICATION]
> Comment construit-on un diagramme en bâtons ? Quelle grandeur lit-on en hauteur de chaque bâton ?

#### Solution
Un bâton vertical par pays, de hauteur égale à la fréquence en % de la question 3, sur l'axe vertical gradué de 0 à 25 % :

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

> [!METHODE]
> Dans un diagramme en bâtons, les hauteurs sont proportionnelles aux valeurs représentées : ici, hauteur du bâton = fréquence en %.

### Q5
> [!INDICATION]
> « 30 % des médailles remportées par la France sont des médailles d'or » : quelle proportion faut-il calculer ? Quels nombres du tableau utiliser (médailles d'or de la France et total de la France) ?

#### Solution
$$
\begin{aligned}
\frac{16}{64} &= \frac{1}{4}\\
&= 0{,}25\\
&= 25\,\%
\end{aligned}
$$

Comme $25\,\% \neq 30\,\%$ :

$$\boxed{\text{L'affirmation du journaliste est fausse : 25 \% des médailles de la France sont des médailles d'or.}}$$

> [!PIEGE]
> Ne pas calculer $\frac{16}{200}$ (ce serait la part de la France dans le total des médailles d'or des dix pays du tableau) : ici on demande la part de l'or **parmi les médailles de la France**, donc au dénominateur le total de la France (64).

## Exercice 3 (20 points) — trajet Angoulême → Le Mont-Dore et consommation

Exercice en deux temps : lecture d'échelle sur une carte, puis étude graphique de la consommation de carburant. **Rappel de cours** : à l'échelle $1/n$, 1 cm sur la carte représente $n$ cm en réalité. Pour convertir, on utilise $100\,000\ \text{cm} = 1\ \text{km}$. Un graphique représente une situation de **proportionnalité** si et seulement si c'est une **droite passant par l'origine** ; dans ce cas, $y = kx$ et on peut lire ou calculer par produit en croix.

### Q1
> [!INDICATION]
> Que demande exactement la question : une longueur sur la carte, exprimée dans quelle unité ? Le parcours est composé de plusieurs segments : comment obtient-on la longueur totale ?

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
> [!INDICATION]
> Convertir d'abord : combien de kilomètres vaut $3\,000\,000$ cm ? En déduire ce que représente 1 cm sur la carte. Quelle opération finale ?

#### Solution
2 cm sur la carte représentent $3\,000\,000$ cm $= 30$ km en réalité, donc 1 cm sur la carte représente 15 km. On multiplie la longueur du parcours trouvée à la question 1 par 15 pour obtenir la distance en kilomètres.

$$
\begin{aligned}
d_{\text{réelle}} &= 16{,}9 \times 15\\
&= \boxed{253{,}5\ \text{km}}
\end{aligned}
$$

> [!METHODE]
> Échelle : toujours convertir dans la même unité avant de conclure — ici $3\,000\,000$ cm $= 30$ km, donc 1 cm ↔ 15 km.

### Q3a
> [!INDICATION]
> Rappel : dans un graphique, à quelle condition une grandeur est-elle proportionnelle à l'autre ? Que dire de la courbe obtenue ici ?

#### Solution
Sur le graphique, les points sont alignés sur une **droite passant par l'origine** : la consommation est **proportionnelle** à la distance parcourue.

$$\boxed{\text{Oui, la consommation est proportionnelle à la distance parcourue.}}$$

(Cohérent avec la donnée de la question 3.c : 5 L pour 100 km, soit $0{,}05$ L/km.)

> [!PIEGE]
> Il faut vérifier à la fois que les points sont alignés et que la droite passe par l'origine. Une courbe peut passer par l'origine sans être une droite.

### Q3b
> [!INDICATION]
> Lecture graphique : on se place à l'abscisse 800 km et on lit l'ordonnée correspondante sur la courbe.

#### Solution
À partir de 800 km sur l'axe horizontal, on monte jusqu'à la droite, puis on lit la consommation sur l'axe vertical.

$$\boxed{40 \text{ L}}$$

($800 \times 0{,}05 = 40$ L, cohérent avec la droite passant par l'origine.)

### Q3c
> [!INDICATION]
> La voiture consomme 5 L pour 100 km. Avec 35 L dans le réservoir, combien de fois « 100 km » peut-on faire ? (Produit en croix.)

> [!INDICATION]
> Comparer l'autonomie trouvée à la distance totale du week-end (800 km) pour conclure.

#### Solution
$$
\begin{aligned}
d &= \frac{35}{5} \times 100\\
&= 700
\end{aligned}
$$

$$\boxed{\text{La voiture peut parcourir } 700 \text{ km avec un réservoir plein.}}$$

Comme $700 < 800$, **il faudra reprendre de l'essence**. Pour les 100 km restants, 5 L supplémentaires suffisent.

> [!PIEGE]
> Ne pas écrire « 35 L pour 5 km » : la consommation est de 5 L **pour 100 km**, donc 35 L donnent $\frac{35}{5} \times 100 = 700$ km.

## Exercice 4 (23 points) — installation de panneaux solaires

Exercice de géométrie et de pourcentages sur une toiture. **Rappel de cours** : l'aire d'un rectangle vaut $L \times l$. Dans un triangle rectangle, le théorème de Pythagore relie les trois côtés, et la tangente d'un angle aigu vaut $\frac{\text{côté opposé}}{\text{côté adjacent}}$. Une proportion s'exprime en pourcentage par $\frac{\text{partie}}{\text{total}} \times 100$.

### Q1a
> [!INDICATION]
> Quelles sont les caractéristiques de la figure décrite (dimensions données, angles) ? Reconnaître la figure usuelle correspondante.

#### Solution
Un panneau possède une longueur $L = 1{,}70$ m et une largeur $l = 1{,}10$ m, avec quatre angles droits : c'est un **rectangle**.

$$\boxed{\text{Un panneau solaire a la forme d'un rectangle.}}$$

### Q1b
> [!INDICATION]
> Rappel : quelle formule donne l'aire d'un rectangle ?

#### Solution
$$
\begin{aligned}
\mathcal{A} &= 1{,}70 \times 1{,}10\\
&= 1{,}87
\end{aligned}
$$

$$\boxed{\text{L'aire d'un panneau solaire est } 1{,}87 \text{ m}^2.}$$

### Q1c
> [!INDICATION]
> L'énoncé donne la surface occupée par un panneau (1,87 m²). Que faut-il faire pour 10 panneaux ?

#### Solution
$$
\begin{aligned}
\mathcal{A}_{10} &= 10 \times 1{,}87\\
&= 18{,}7
\end{aligned}
$$

$$\boxed{\text{Les 10 panneaux occupent } 18{,}7 \text{ m}^2 \text{ (environ 19 m}^2\text{).}}$$

### Q2a
> [!INDICATION]
> Examiner le triangle AIC sur la vue de côté : où est codé l'angle droit ? Les deux côtés connus AI et IC sont-ils égaux ? Quelles propositions restent alors possibles ?

#### Solution
Le triangle AIC a un angle droit en I (codé sur la figure) ; de plus $AI = 4$ m $\neq IC = 3$ m, donc il n'est pas isocèle.

$$\boxed{\text{Le triangle AIC est rectangle (en I), mais pas isocèle rectangle.}}$$

### Q2b
> [!INDICATION]
> Dans un triangle rectangle, quel théorème donne le troisième côté à partir des deux autres ? Quels sont ici les deux côtés connus ?

#### Solution
D'après le **théorème de Pythagore** dans le triangle AIC rectangle en I :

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

> [!METHODE]
> Dans le triangle rectangle AIC, les côtés de l'angle droit mesurent $AI = 4$ m et $IC = 3$ m. On reconnaît le triangle 3-4-5, d'hypoténuse $AC = 5$ m.

### Q3a
> [!INDICATION]
> On demande un pourcentage : quelle formule ? Quels nombres utiliser (surface occupée par les panneaux, surface totale de AEGC) ?

#### Solution
Avec les 19 m² retenus dans l'énoncé, la proportion occupée est

$$
\frac{19}{50} = 0{,}38
$$

**Les panneaux occupent donc environ 38 % de la surface d'AEGC.** Avec l'aire exacte de 18,7 m², on obtient $18{,}7 / 50 = 0{,}374$, soit 37,4 %.

### Q3b
> [!INDICATION]
> Dans le triangle AIC rectangle en I, où se trouve l'angle $\alpha$ de la pente ? Par rapport à cet angle, que représentent [IC] et [AI] ? Quelle définition de la tangente s'applique ?

#### Solution
Par rapport à l'angle $\alpha$ en A, le côté [IC] est **opposé** et le côté [AI] est **adjacent**, donc :

$$
\begin{aligned}
\tan\alpha &= \frac{\text{côté opposé}}{\text{côté adjacent}}\\
&= \frac{IC}{AI}
\end{aligned}
$$

$$\boxed{\text{Le rapport demandé est } \frac{IC}{AI} \text{ (deuxième proposition).}}$$

> [!PIEGE]
> $\frac{IC}{AC}$ serait le sinus de $\alpha$ et $\frac{AI}{AC}$ le cosinus : ne pas confondre les trois rapports trigonométriques.

### Q3c
> [!INDICATION]
> Il suffit d'appliquer le rapport de la question 3.b avec les valeurs $IC = 3$ m et $AI = 4$ m.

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
> [!INDICATION]
> Relire les deux conditions de l'énoncé : comparer le pourcentage de la question 3a à 40 %, et la valeur de la question 3c à 0,839. Que conclut-on si les deux conditions sont remplies ?

#### Solution
- **Condition 1** : $38\,\% < 40\,\%$ → respectée.
- **Condition 2** : $\tan\alpha = 0{,}75 < 0{,}839$ → respectée.

$$\boxed{\text{Oui, Léa peut installer les 10 panneaux solaires : les deux conditions sont respectées.}}$$

## Exercice 5 (15 points) — deux fournisseurs et programme Scratch

Exercice de calcul puis de lecture d'un programme Scratch. Dans ce script, les blocs s'exécutent dans l'ordre à partir du clic sur le drapeau. Les blocs « demander » récupèrent une saisie, les blocs « mettre ... à ... » stockent une valeur dans une variable, et le bloc « dire ... » affiche une valeur à l'écran. Le coût total d'une commande est la somme des coûts de chaque type d'article (prix unitaire × quantité).

### Q1
> [!INDICATION]
> Quels sont les prix unitaires des deux types de panneaux chez le premier fournisseur ? Combien de panneaux de chaque type sont achetés ? Quelle opération finale ?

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
> [!INDICATION]
> Lire le programme de haut en bas : que font les premières lignes (saisies) ? Que doit calculer la ligne 6 pour que le montant de la commande soit ensuite affiché ?

#### Solution
La ligne 6 calcule le **montant total de la commande** chez le premier fournisseur :

$$
\text{montant} = 110 \times n_A + 140 \times n_B
$$

où $n_A$ et $n_B$ sont les nombres de panneaux de type A et de type B saisis au début du programme.

> [!METHODE]
> Pour comprendre un programme Scratch, repérer d'abord les entrées (blocs « demander »), puis les calculs (variables), puis la sortie (bloc « dire »).

### Q3
> [!INDICATION]
> Le second fournisseur a des tarifs différents : lesquels, d'après l'énoncé ? Quelles valeurs du script faut-il modifier en conséquence ?

> [!INDICATION]
> Comparer la ligne 6 de l'annexe 3 avec celle du premier programme. Quelle variable contient la quantité à multiplier par le prix d'un panneau de type B ?

#### Solution
Les trois cases blanches se trouvent à la **ligne 6** de l'annexe 3. De gauche à droite, on inscrit **90**, **B** et **150**. La variable B contient le nombre de panneaux de type B.

```text
mettre [prix] à ((A × 90) + (B × 150))
```

### Q4
> [!INDICATION]
> Quel bloc fait apparaître un message contenant la valeur de la variable `prix` ?

> [!INDICATION]
> Justification : pourquoi cette ligne affiche-t-elle bien le montant de la commande (et pas une quantité saisie) ?

#### Solution
C'est la **ligne 7**. Le bloc « dire » affiche le texte « Le montant de la commande est », la valeur de la variable `prix` calculée à la ligne 6 et le mot « euros ».

$$\boxed{\text{Le montant de la commande s'affiche à la ligne 7.}}$$

> [!PIEGE]
> Les blocs « demander » affichent les questions et attendent les réponses. La ligne 6 enregistre le montant dans la variable `prix`. Seule la ligne 7 affiche ce montant.

## Bilan

**Méthodes à retenir** :

- **QCM (exercice 1)** : coordonnées $(x\,;\,y)$ entre parenthèses, abscisse d'abord ; en cas d’équiprobabilité, probabilité = cas favorables / cas possibles ; isoler $x$ dans une équation du premier degré ; pour un effectif impair, médiane = valeur centrale de la série ordonnée ; théorème de Thalès $\frac{AD}{AE} = \frac{AB}{AC} = \frac{DB}{EC}$.
- **Statistiques (exercice 2)** : classement selon un critère ; effectif total $N$ = somme des effectifs ; moyenne = somme / effectif ; fréquence en % = partie / total × 100 ; diagramme en bâtons (hauteur = fréquence) ; proportion d'une partie (16/64 = 25 %).
- **Carte et proportionnalité (exercice 3)** : à l'échelle de la carte, 1 cm représente 15 km, donc 16,9 cm représentent 253,5 km ; proportionnalité ⇔ droite passant par l'origine ; lecture graphique (40 L pour 800 km) ; autonomie par produit en croix ($\frac{35}{5} \times 100 = 700$ km < 800 km → ajouter au moins 5 L).
- **Géométrie et trigonométrie (exercice 4)** : aire du rectangle ($L \times l$) ; Pythagore dans le triangle rectangle en I ($AC = 5$ m) ; $\tan\alpha = \frac{\text{opposé}}{\text{adjacent}} = \frac{IC}{AI} = 0{,}75$ ; pourcentage $\frac{19}{50} = 38\,\% < 40\,\%$ ; les deux conditions sont remplies.
- **Calcul et algorithmique (exercice 5)** : coût total = somme des prix unitaires × quantités (1 250 €) ; lecture d'un programme Scratch (entrées → calculs → affichage) ; ligne 6 = montant total, ligne 7 = affichage ; adaptation à un second tarif (90 € et 150 €).

**Pré-requis à revoir** : repérage dans le plan et notation des coordonnées ; probabilités et médiane ; théorème de Thalès ; statistiques (moyenne, fréquences, diagramme en bâtons) ; échelles et conversions d'unités ; proportionnalité et lecture graphique ; Pythagore et trigonométrie dans le triangle rectangle ; pourcentages ; bases de la programmation Scratch.

**Questions classiques transposables à d'autres sujets** : QCM 2 (probabilité d'un tirage), QCM 3 (équation), QCM 4 (médiane), QCM 5 (Thalès) ; exercice 2 Q3–Q4 (fréquences en % et diagramme en bâtons d'un tableau) ; exercice 3 Q2 (changement d'échelle) et Q3c (produit en croix) ; exercice 4 Q2b (Pythagore) et Q3b–Q3c (tangente) ; exercice 5 Q1 (calcul de facture) et Q2–Q4 (lecture de blocs Scratch).
