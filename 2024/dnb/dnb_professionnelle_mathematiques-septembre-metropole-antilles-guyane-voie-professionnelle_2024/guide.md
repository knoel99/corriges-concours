# DNB Professionnelle — Mathématiques (septembre) — Métropole — Antilles-Guyane voie professionnelle 2024 · Corrigé guidé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | mistral-large-4 | high · vitesse non renseignée | non renseignée | — |
| Révision | GPT-6.3 Astra | ultra · standard | 15/12/2026 | [voir le diff](https://github.com/knoel99/corriges-concours/commit/f439f2ca6228506a446f2ddad3ea37474111f4f9#diff-e19a8c99a579040874e922f1168792661d52a56f361687567203c5de91ac31e4) |

## Présentation du sujet

Épreuve de mathématiques du diplôme national du brevet (DNB), **série professionnelle**, session de **septembre 2024**, groupement **Métropole — Antilles-Guyane voie professionnelle** (sujet 24PROMATMEAG3). Durée : **2 h 00**, sur **100 points**. Calculatrice avec mode examen actif autorisée, ou calculatrice « type collège » ; dictionnaire interdit. Les **annexes 1 (page 7/8) et 2 (page 8/8) sont à rendre avec la copie**. Consigne transversale : même si le travail n'est pas terminé, laisser une trace de recherche, elle est prise en compte dans la notation.

**Découpage et notions mobilisées** — cinq exercices indépendants :

- **Exercice 1 (20 points)** — QCM de 5 questions à 4 points (annexe 1) : probabilité (effectif favorable / effectif total), moyenne statistique, lecture de coordonnées dans un repère, équation du premier degré, effet d'un agrandissement (rapport k → volume × k³) ;
- **Exercice 2 (22 points)** — tableau de répartition des émissions de CO₂ de Gabin : compléter une case par différence, pourcentage arrondi au dixième, réduction de 50 %, nouveau total, comparaison à un objectif ;
- **Exercice 3 (20 points)** — coût du ramassage modélisé par f(x) = 5x + 115 : tableau de valeurs et droite (annexe 2), distinguer fonction affine et fonction linéaire, nombre maximal de ramassages pour 195 € ;
- **Exercice 4 (24 points)** — cuve (pavé droit ABCDIJGH) et toit incliné FKLE : reconnaître un prisme droit, théorème de Pythagore, théorème de Thalès, volume d'un pavé droit et conversion m³ → L ;
- **Exercice 5 (14 points)** — programme par blocs calculant l'aire d'un trapèze : formule de l'aire, application numérique, choix d'instructions pour l'aire d'un rectangle.

**Difficulté et gestion du temps** : 2 h pour 100 points, soit 24 minutes par exercice en moyenne. L'exercice 1 (QCM, 20 points) se traite vite et rapporte gros : ne pas s'y attarder. Les exercices 2 et 3 sont des calculs guidés ; l'exercice 4 enchaîne Pythagore puis Thalès (les résultats intermédiaires se réutilisent : garder les valeurs exactes, arrondir seulement à la fin quand demandé) ; l'exercice 5 demande de la lecture de programme, pas d'écriture. **Questions abordables à ne pas manquer** : tout le QCM, les questions 2 à 6 de l'exercice 2, la question 4 de l'exercice 3 (budget), Pythagore (Q2) et Thalès (Q4) de l'exercice 4.

## Exercice 1 — Questionnaire à choix multiple (20 points)

Sur l'annexe 1, il suffit de **cocher une seule réponse par question, sans justification**. Les calculs ci-dessous permettent de vérifier les choix.

**Rappel de cours** : probabilité d'un événement = effectif de l'événement / effectif total (équiprobabilité) ; moyenne = somme des valeurs / nombre de valeurs ; dans un repère, un point M a pour coordonnées (x ; y) avec x l'abscisse (horizontal) et y l'ordonnée (vertical) ; pour résoudre une équation, on isole l'inconnue en faisant passer les termes d'un côté ; si les dimensions d'un solide sont multipliées par k, les aires sont multipliées par k² et les volumes par k³.

### Q1
> [!INDICATION]
> Combien de boules l'urne contient-elle au total ? Combien sont jaunes ?

> [!INDICATION]
> Lorsque toutes les boules ont la même chance d'être tirées, on divise le nombre de boules favorables par le nombre total de boules.

#### Solution
L'urne contient 8 + 8 + 8 + 8 = 32 boules, dont 8 jaunes :

$$
\begin{aligned}
P(\text{jaune}) &= \frac{8}{32} \\
  &= \boxed{\frac{1}{4}}
\end{aligned}
$$

**Réponse : 1/4.**

> [!PIEGE]
> Les 8 boules jaunes sont les cas favorables. Pour le dénominateur, compter les 32 boules de l'urne, toutes couleurs confondues.

### Q2
> [!INDICATION]
> Le prix moyen est la somme des prix des 5 magasins divisée par 5.

#### Solution
$$
\begin{aligned}
\bar{x} &= \frac{40 + 45 + 25 + 30 + 60}{5} \\
  &= \frac{200}{5} \\
  &= \boxed{40\ \text{euros}}
\end{aligned}
$$

**Réponse : 40 €.**

> [!PIEGE]
> Dans la liste des prix rangés par ordre croissant, le prix du milieu est la médiane. Ici, elle vaut aussi 40 €, mais pour calculer la moyenne, on utilise les cinq prix.

### Q3
> [!INDICATION]
> Sur le repère, lire pour chaque point son abscisse (déplacement horizontal) puis son ordonnée (déplacement vertical), en partant de l'origine.

#### Solution
À partir de l'origine, on se déplace de 2 unités vers la droite et de 3 vers le haut pour atteindre A. Pour B, on se déplace de 3 unités vers la gauche et de 1 vers le haut.

On lit donc $A(2\,;3)$ et $B(-3\,;1)$. **Cocher la deuxième proposition.**

### Q4
> [!INDICATION]
> Isoler x : passer les termes en x d'un côté, les nombres de l'autre, puis diviser par le coefficient de x.

#### Solution
On résout l'équation de l'annexe 1.

$$
4x - 3 = x - 2
$$

$$
4x - x = -2 + 3
$$

$$
3x = 1
$$

$$
x = \boxed{\frac{1}{3}}
$$

**Cocher la quatrième proposition** $\displaystyle x = \frac{1}{3}$.

> [!METHODE]
> Pour vérifier une proposition, on peut aussi remplacer x par chaque valeur proposée dans le membre de gauche et le membre de droite : la bonne réponse rend l'égalité vraie.

### Q5
> [!INDICATION]
> Penser au volume d'un pavé droit, et à l'effet d'une multiplication des trois dimensions par le même nombre.

> [!INDICATION]
> Le volume est le produit des trois dimensions ; si chacune est multipliée par 2, que devient le produit ?

#### Solution
Volume initial : V = 10 × 3 × 2 = 60 m³. Dimensions multipliées par 2 : V′ = 20 × 6 × 4 = 480 m³, donc :

$$
\begin{aligned}
\frac{V'}{V} &= 2 \times 2 \times 2 \\
  &= \boxed{8}
\end{aligned}
$$

**Réponse : 8.**

> [!METHODE]
> Règle générale : un agrandissement de rapport k multiplie les longueurs par k, les aires par k² et les volumes par k³.

## Exercice 2 — Émissions de CO₂ de Gabin (22 points)

**Rappel de cours** : dans un tableau de répartition, la somme des valeurs d'un domaine à l'autre redonne le total ; pourcentage = (partie / total) × 100, et on arrondit au dixième en gardant un chiffre après la virgule ; une réduction de 50 % signifie qu'il reste 50 % de la valeur initiale (on multiplie par 0,50).

### Q1
> [!INDICATION]
> Lire la ligne « Total » du tableau et la reformuler en une phrase.

#### Solution
**En une année, Gabin émet 12,1 tonnes de CO₂.**

### Q2
> [!INDICATION]
> Le total est égal à la somme des masses des cinq domaines : la masse manquante s'obtient par une différence.

> [!INDICATION]
> Calculer d'abord la somme des quatre masses connues, puis soustraire cette somme du total de 12,1 t.

#### Solution
$$
m_{\text{alim}} = 12{,}1 - (3{,}6 + 2{,}2 + 1{,}4 + 2{,}9)
$$

$$
\begin{aligned}
m_{\text{alim}} &= 12{,}1 - 10{,}1 \\
  &= \boxed{2{,}0\ \text{t}}
\end{aligned}
$$

### Q3
> [!INDICATION]
> Pourcentage = (masse alimentation / masse totale) × 100. Arrondir au dixième : un chiffre après la virgule.

#### Solution
$$
\frac{2{,}0}{12{,}1} \times 100 \approx 16{,}5289
$$

$$
\boxed{p \approx 16{,}5\ \%}
$$

### Q4
> [!INDICATION]
> Diminuer de 50 %, c'est garder 50 % de la valeur : multiplier 2,2 par 0,50.

#### Solution
$$
\begin{aligned}
m_{\text{logement}} &= 2{,}2 \times 0{,}50 \\
  &= \boxed{1{,}1\ \text{t}}
\end{aligned}
$$

### Q5
> [!INDICATION]
> Le logement passe de 2,2 t à 1,1 t : de combien le total diminue-t-il ? Soustraire cette baisse de 12,1.

#### Solution
$$
\begin{aligned}
m_{\text{totale}} &= 12{,}1 - (2{,}2 - 1{,}1) \\
  &= 12{,}1 - 1{,}1 \\
  &= \boxed{11{,}0\ \text{t}}
\end{aligned}
$$

(On peut aussi sommer les cinq domaines avec la nouvelle valeur du logement : 3,6 + 1,1 + 1,4 + 2,0 + 2,9 = 11,0.)

### Q6
> [!INDICATION]
> « Moins de 10 tonnes » se traduit par une comparaison de 11,0 avec 10.

#### Solution
$$
11{,}0 > 10
$$

**L'objectif n'est pas atteint** : Gabin émet 11,0 t, ce qui dépasse les 10 t visées.

> [!PIEGE]
> « Moins de 10 t » est strict : même 10,0 t exactement ne conviendrait pas. Ici 11,0 > 10, la conclusion est nette.

## Exercice 3 — Coût du ramassage des bacs à ordures (20 points)

**Rappel de cours** : le coût annuel est fixe (115 €) + variable (5 € par ramassage), d'où f(x) = 5x + 115. Une fonction **linéaire** est de la forme x ↦ ax (son image de 0 est 0, sa droite passe par l'origine) ; une fonction **affine** est de la forme x ↦ ax + b. Toute fonction affine non linéaire a une représentation graphique qui est une droite ne passant pas par l'origine. Ici, seul le coût variable est proportionnel au nombre de ramassages. Le coût total inclut aussi les 115 € fixes.

### Q1
> [!INDICATION]
> Le coût pour x ramassages est 115 + 5x. Calculer cette expression pour x = 14.

> [!INDICATION]
> Les deux cases grisées correspondent à x = 14. Quel nombre doit-on reporter comme coût puis comme ordonnée de C ?

#### Solution
$$
\begin{aligned}
f(14) &= 115 + 5 \times 14 \\
  &= 115 + 70 \\
  &= \boxed{185\ \text{euros}}
\end{aligned}
$$

Gabin paie bien 185 € pour 14 ramassages. On inscrit **185** dans chacune des deux cases grisées, celle du coût et celle de l'ordonnée de **C(14 ; 185)**.

### Q2
> [!INDICATION]
> Repérer les graduations de l'annexe 2. Un carreau représente un ramassage horizontalement et 5 € verticalement. Utiliser les coordonnées du tableau pour placer les deux points manquants.

#### Solution
On place C(14 ; 185) et D(20 ; 215) sur le repère de l'annexe 2 et l'on trace la droite passant par A(4 ; 135), B(10 ; 165), C(14 ; 185) et D(20 ; 215) : les quatre points sont alignés car chacun vérifie y = 5x + 115. La droite passe par (0 ; 115) et (24 ; 235), aux deux extrémités de la grille graduée.

```text
Coût annuel (€)
235 |                       /
230 |                      /
225 |                     /
220 |                    /
215 |                   + D
210 |                  /
205 |                 /
200 |                /
195 |               /
190 |              /
185 |             + C
180 |            /
175 |           /
170 |          /
165 |         + B
160 |        /
155 |       /
150 |      /
145 |     /
140 |    /
135 |   + A
130 |  /
125 | /
120 |/
115 +
110 |
105 |
    +---+-----+---+-----+---+--
    0   4     10  14    20  24   Ramassages
```

> [!METHODE]
> Pour vérifier que les quatre points sont sur la droite du tarif, remplacer $x$ par chaque abscisse dans $5x + 115$ et comparer le résultat à l'ordonnée correspondante.

### Q3
> [!INDICATION]
> Une fonction linéaire est de la forme x ↦ ax : que vaut f(0) dans ce cas ?

> [!INDICATION]
> Ici f(0) = 115 : la fonction est-elle de la forme x ↦ ax ?

#### Solution
f(x) = 5x + 115 est de la forme ax + b avec b = 115 ≠ 0 : c'est une **fonction affine, pas une fonction linéaire**. Justification :

$$
f(0) = 115 \neq 0
$$

Or une fonction linéaire vérifie toujours $f(0) = 0$. La droite représentant la fonction de l'énoncé ne passe donc pas par l'origine.

> [!PIEGE]
> « La courbe est une droite » ne suffit pas : une fonction affine a aussi une droite comme représentation, mais une fonction linéaire, elle, passe par l'origine.

### Q4
> [!INDICATION]
> Sur les 195 € disponibles, retirer d'abord la part fixe. Combien de ramassages à 5 € peut-on payer avec le reste ?

> [!INDICATION]
> Sur le graphique, lire l'abscisse du point de la droite d'ordonnée 195 (traits de lecture apparents).

#### Solution
Après paiement de la part fixe, il reste au maximum $195 - 115 = 80$ € pour les ramassages. À 5 € par ramassage, cela permet de payer $80 \div 5 = 16$ ramassages.

**Nombre maximal de ramassages : 16** (pour 16 ramassages, le coût est exactement 5 × 16 + 115 = 195 €). Un ramassage de plus porterait le coût à 200 €.

## Exercice 4 — La cuve de récupération d'eau (24 points)

**Rappel de cours** : un **prisme droit** a deux bases superposables (polygones parallèles) et des faces latérales rectangulaires. **Théorème de Pythagore** : dans un triangle rectangle, le carré de l'hypoténuse égale la somme des carrés des deux autres côtés. **Théorème de Thalès** : dans un triangle, si une droite est parallèle à un côté et coupe les deux autres, les rapports des longueurs sont conservés (petit triangle / grand triangle). Volume d'un pavé droit : V = L × l × h ; conversion : 1 m³ = 1000 L.

D'après la figure 2 (vue de côté) : DE = 2,5 m, EF = 4,6 m, AF = 1,6 m ; les points D, A, F sont alignés (verticalement) et les points E, B, F sont alignés (pente du toit).

### Q1
> [!INDICATION]
> Compter les sommets du solide EDFKLI et repérer ses faces : combien de faces triangulaires, combien de faces rectangulaires ?

#### Solution
Le solide EDFKLI a 6 sommets, deux bases triangulaires parallèles et superposables (triangles EDF et KLI) et des faces latérales rectangulaires (dont le toit FKLE) : c'est un **prisme droit** à base triangulaire.

**Réponse : prisme droit.**

### Q2
> [!INDICATION]
> Le triangle EDF est rectangle en D : quel côté est l'hypoténuse ? Écrire Pythagore.

> [!INDICATION]
> Exprimer DF² en fonction d'EF² et de DE², puis calculer avec DE = 2,5 m et EF = 4,6 m, et conclure avec la racine carrée arrondie au dixième.

#### Solution
Le triangle EDF est rectangle en D et son hypoténuse est EF. Le théorème de Pythagore donne

$$
EF^2 = DE^2 + DF^2
$$

$$
DF^2 = EF^2 - DE^2
$$

$$
\begin{aligned}
DF^2 &= 4{,}6^2 - 2{,}5^2 \\
  &= 21{,}16 - 6{,}25 \\
  &= 14{,}91
\end{aligned}
$$

$$
\begin{aligned}
DF &= \sqrt{14{,}91} \\
  &\approx 3{,}861
\end{aligned}
$$

**DF ≈ 3,9 m** (arrondi au dixième), comme annoncé.

> [!METHODE]
> Dans un triangle rectangle, toujours commencer par repérer l'hypoténuse, le côté opposé à l'angle droit, puis écrire le théorème de Pythagore.

### Q3
> [!INDICATION]
> Les points D, A, F sont alignés, avec A entre D et F : comment exprimer AD à partir de DF et AF ?

#### Solution
$$
AD = DF - AF
$$

$$
\begin{aligned}
AD &= \sqrt{14{,}91} - 1{,}6 \\
  &\approx 2{,}261 \\
  &\approx \boxed{2{,}3\ \text{m}}
\end{aligned}
$$

### Q4
> [!INDICATION]
> Deux droites sécantes en F portent les points D, A et E, B ; avec (AB) parallèle à (DC) portée par la droite (DE), penser au théorème de Thalès dans le triangle FDE.

> [!INDICATION]
> Écrire le rapport FA/FD = AB/DE, puis isoler AB et calculer avec DE = 2,5, FA = 1,6 et FD = DF de la Q2.

#### Solution
Dans le triangle FDE, A est sur [FD], B est sur [FE], et (AB) est parallèle à (DE) (car (AB) ∥ (DC) et C est sur la droite (DE)) : d'après le théorème de Thalès :

$$
\frac{FA}{FD} = \frac{AB}{DE}
$$

$$
\begin{aligned}
AB &= DE \times \frac{FA}{FD} \\
  &= 2{,}5 \times \frac{1{,}6}{\sqrt{14{,}91}} \\
  &\approx 1{,}036
\end{aligned}
$$

**AB ≈ 1 m** (arrondi à l'unité), comme annoncé.

> [!PIEGE]
> Ne pas inverser le rapport : c'est FA/FD (petit triangle FAB sur grand triangle FDE), donc AB = DE × FA/FD, et le résultat doit être inférieur à DE.

### Q5
> [!INDICATION]
> Le solide ABCDIJGH est un pavé droit : son volume est le produit de ses trois dimensions (L × l × h).

> [!INDICATION]
> Deux dimensions sont AB (Q4) et AD (Q3). Sur la figure 1, quelle arête de même longueur que [DI] porte une mesure ?

#### Solution
$$
V = L \times l \times h
$$

Sur la figure 1, $EL = 4{,}0\ \text{m}$. Comme $[DI]$ et $[EL]$ sont deux arêtes latérales du prisme droit EDFKLI, elles ont la même longueur. La profondeur de la cuve est donc $DI = 4{,}0\ \text{m}$.

On reprend les longueurs arrondies des questions 3 et 4, soit $AD \approx 2{,}3\ \text{m}$ et $AB \approx 1\ \text{m}$.

$$
\begin{aligned}
V &= DI \times AB \times AD \\
  &\approx 4{,}0 \times 1 \times 2{,}3 \\
  &\approx \boxed{9{,}2\ \text{m}^3}.
\end{aligned}
$$

Si l'on conserve les longueurs exactes jusqu'au calcul du volume, on obtient une valeur plus précise.

$$
\begin{aligned}
V &= 4{,}0 \times \frac{4}{\sqrt{14{,}91}} \times \left(\sqrt{14{,}91} - 1{,}6\right) \\
  &\approx 9{,}37\ \text{m}^3.
\end{aligned}
$$

### Q6
> [!INDICATION]
> L'indication donne la conversion : 1 m³ = 1000 L. Comment passe-t-on des m³ aux L ?

#### Solution
$$
V_{\text{L}} = 1000 \times V_{\text{m}^3}
$$

Avec les longueurs arrondies, la capacité de la cuve est donc d'environ **9 200 L** car $9{,}2 \times 1\,000 = 9\,200$.

Sans arrondi intermédiaire sur les longueurs, on trouve environ **9 370 L**.

## Exercice 5 — Programme par blocs et aires (14 points)

**Rappel de cours** — Dans ce programme Scratch, le bloc « demander … et attendre » place la dernière saisie dans « réponse ». Le bloc « mettre … à réponse » la conserve dans la variable choisie. Le bloc « dire » affiche le résultat.

### Q1
> [!INDICATION]
> Repérer le calcul le plus à l'intérieur du dernier bloc. Quelles longueurs sont additionnées en premier ?

> [!INDICATION]
> Suivre les opérations de l'intérieur vers l'extérieur. Quelle expression est multipliée par la hauteur avant la division par 2 ?

#### Solution
Le programme additionne les deux bases, multiplie leur somme par la hauteur puis divise le produit par 2.

$$
\boxed{\text{b) } \frac{(B + b) \times h}{2}}
$$

Dans la formule c), seule la petite base est multipliée par la hauteur. Dans la formule a), la grande base est ajoutée après la division.

### Q2
> [!INDICATION]
> Remplacer B, b et h par 12, 8 et 6 dans la formule de la Q1, et calculer.

#### Solution
$$
\begin{aligned}
A &= \frac{(12 + 8) \times 6}{2} \\
  &= \frac{20 \times 6}{2} \\
  &= \boxed{60}
\end{aligned}
$$

**Réponse : c) 60.**

> [!PIEGE]
> Le produit 12 × 8 × 6 donne 576. Pour l'aire du trapèze, il faut d'abord additionner les deux bases, puis multiplier par la hauteur et diviser par 2.

### Q3
> [!INDICATION]
> L'aire d'un rectangle est L × l : quelles instructions servent à définir L et l, et laquelle calcule le produit ?

> [!INDICATION]
> La longueur vient d'être saisie. Comment la conserver avant de demander la largeur ? Écarter les blocs qui utilisent une hauteur ou divisent le produit par 2.

#### Solution
Le programme a déjà demandé la longueur. La prochaine question remplacera le contenu de « réponse ». Il faut donc enregistrer la longueur avant de demander la largeur.

- Bloc 5 — mettre « longueur » à « réponse ».
- Bloc 4 — demander la largeur et attendre.
- Bloc 6 — mettre « largeur » à « réponse ».
- Bloc 3 — afficher le produit longueur × largeur.

**Ordre à recopier — 5 → 4 → 6 → 3.**

> [!METHODE]
> Pour choisir des instructions dans un programme : les lire dans l'ordre d'exécution, garder seulement celles qui mènent au résultat voulu, et vérifier que chaque variable utilisée a bien été définie avant.

## Bilan

**Méthodes à retenir** :

- **Probabilités / statistiques (Exercice 1)** : en cas d'équiprobabilité, probabilité = effectif favorable / effectif total ; moyenne = somme / effectif ; coordonnées = (abscisse ; ordonnée) ; équation : isoler x ; agrandissement de rapport k → volume × k³ (Q5 : ×8).
- **Tableau et pourcentages (Exercice 2)** : case manquante = total − somme des autres ; pourcentage = partie/total × 100 arrondi au dixième (16,5 %) ; réduction de 50 % → on garde 50 % (× 0,50) ; comparer le nouveau total (11,0 t) à l'objectif (10 t).
- **Fonctions (Exercice 3)** : f(x) = 5x + 115 est **affine**, pas linéaire (f(0) = 115 ≠ 0, droite ne passant pas par l'origine). Les points du tableau sont alignés sur la droite d'équation $y = 5x + 115$. Le budget de 195 € laisse 80 € après paiement de la part fixe, soit 16 ramassages au maximum.
- **Géométrie dans l'espace (Exercice 4)** : prisme droit à base triangulaire = deux bases triangulaires parallèles et superposables + faces rectangulaires ; Pythagore (rectangle en D, hypoténuse EF) : DF² = EF² − DE² = 14,91 → DF ≈ 3,9 m ; A entre D et F → AD = DF − AF ≈ 2,3 m ; Thalès dans FDE (A ∈ [FD], B ∈ [FE], (AB) ∥ (DE)) : AB = DE × FA/FD ≈ 1 m ; volume du pavé V = L × l × h ; 1 m³ = 1000 L.
- **Algorithmique (Exercice 5)** : aire du trapèze = (B + b) × h / 2 ; calcul avec B = 12, b = 8, h = 6 → 60 ; aire du rectangle = L × l ; ne garder que les instructions utiles, dans l'ordre.

**Prérequis à revoir** : probabilité et moyenne ; pourcentage et réduction en pourcentage ; fonction linéaire vs affine ; théorème de Pythagore (repérage de l'hypoténuse) ; théorème de Thalès (configuration des deux sécantes) ; volumes et conversion m³/L ; lecture d'un programme par blocs.

**Questions classiques transposables** : QCM probabilité/moyenne (Exercice 1, Q1–Q2) ; pourcentage d'une répartition (Exercice 2, Q3) ; réduction puis nouveau total (Exercice 2, Q4–Q6) ; affine vs linéaire (Exercice 3, Q3) ; calcul du nombre maximal de ramassages (Exercice 3, Q4) ; Pythagore dans un triangle rectangle d'une figure de côté (Exercice 4, Q2) ; Thalès avec points alignés (Exercice 4, Q4) ; volume et conversion (Exercice 4, Q5–Q6) ; aire d'un trapèze par programme (Exercice 5, Q1–Q2).
