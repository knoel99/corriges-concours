# DNB Générale — Mathématiques — Polynésie 2022 · Corrigé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | GPT-6.2 Sol | max · standard | non renseignée | — |
| Révision | GPT-6.3 Astra | ultra · standard | 15/12/2026 | [voir le diff](https://github.com/knoel99/corriges-concours/commit/c42157b6940b49da033952fc26b1055236f6c8ec#diff-32a99acf30d543dea9cb9535c846deb099946183ee7ef5fc6b772810017cba0a) |

## Présentation du sujet

L’épreuve dure 2 h et compte 100 points. Les cinq exercices indépendants portent sur des affirmations à justifier, des tarifs à lire sur un graphique, des briques de jus, un programme de calcul et la « chenille » du centre Pompidou. La calculatrice est autorisée dans les conditions indiquées sur le sujet. L’annexe Scratch est à rendre avec la copie.

Les repères Q1 à Q25 suivent l’ordre du sujet. La numérotation de chaque exercice est reprise dans les solutions.

## Exercice 1 (20 points)

### Q1

#### Solution

**1)** La multiplication $\frac{6}{5}\times\frac{4}{7}$ est prioritaire et donne $\frac{24}{35}$. On écrit $-\frac{7}{5}$ sous la forme $-\frac{49}{35}$.

$$
-\frac{49}{35}+\frac{24}{35}=-\frac{25}{35}
$$

En simplifiant par 5, on obtient la fraction irréductible $-\frac{5}{7}$. **L’affirmation 1 est fausse.**

### Q2

#### Solution

**2)** Sur la figure, $A$ est situé entre $G$ et $R$ sur une droite, et entre $E$ et $M$ sur l’autre. On calcule les rapports à partir de $A$.

$$
\frac{AG}{AR}=\frac{9{,}8}{7}
$$

$$
\frac{AE}{AM}=\frac{4{,}2}{3}
$$

Les deux rapports valent $1{,}4$. D’après la réciproque du théorème de Thalès, les droites $(GE)$ et $(MR)$ sont parallèles. **L’affirmation 2 est vraie.**

### Q3

#### Solution

**3)** Le facteur 9 vaut $3\times 3$. Les nombres 2, 3 et 7 sont premiers.

$$
\boxed{126=2\times 3^2\times 7}
$$

**L’affirmation 3 est fausse.**

### Q4

#### Solution

**4)** La recette compte $1+3+7$ parts, soit 11 parts. Une part représente $\frac{330}{11}$ mL, soit 30 mL.

$$
7\times 30=210
$$

Il faut **210 mL d’huile**. **L’affirmation 4 est vraie.**

## Exercice 2 (16 points)

### Q5

#### Solution

**1)** La représentation graphique du tarif « liberté » est la droite $(d_1)$, qui passe par l’origine du repère. **Le prix est donc proportionnel au nombre d’heures.**

### Q6

#### Solution

**2 a)** Le point d’abscisse 5 sur $(d_1)$ a pour ordonnée 25. **L’image de 5 par $f$ est 25**, soit 25 € pour 5 h.

### Q7

#### Solution

**2 b)** Le point d’ordonnée 10 sur $(d_2)$ a pour abscisse 1. **L’antécédent de 10 par $g$ est 1**, soit 1 h pour un prix de 10 €.

### Q8

#### Solution

**3)** Les droites se coupent au point de coordonnées $(3\,;15)$. Pour une durée inférieure à 3 h, $(d_1)$ est en dessous de $(d_2)$. Au-delà de 3 h, $(d_2)$ est en dessous de $(d_1)$.

| Durée | Tarif le plus avantageux |
| --- | --- |
| Moins de 3 h | **« liberté »** |
| 3 h | **Même prix pour les deux tarifs, 15 €** |
| Plus de 3 h | **« abonné »** |

### Q9

#### Solution

**4)** Le tarif « liberté » est proportionnel à la durée et coûte 25 € pour 5 h. Comme 15 h représentent trois fois cette durée, le prix vaut trois fois 25 €.

$$
\boxed{f(15)=75}
$$

Le prix pour 15 h est **75 €**.

## Exercice 3 (23 points) — Partie A — Briques de jus de pomme

### Q10

#### Solution

**1)** L’effectif total est 24. La médiane est la moyenne des valeurs de rangs 12 et 13 dans la série ordonnée. On compte $1+2+4+4$ briques sous 350 mL, soit 11 briques. Les deux suivantes contiennent chacune 350 mL.

**La médiane est de 350 mL.** Au moins la moitié des briques contrôlées contiennent au plus 350 mL, et au moins la moitié en contiennent au moins 350 mL.

### Q11

#### Solution

**2)** L’étendue est la différence entre le plus grand et le plus petit volume.

$$
357-344=13
$$

**L’étendue est de 13 mL.**

### Q12

#### Solution

**3)** Chacune des 24 briques a la même chance d’être tirée, et 2 contiennent exactement 350 mL. La probabilité cherchée vaut $\frac{2}{24}$, soit **$\frac{1}{12}$**.

### Q13

#### Solution

**4)** Les volumes de 344, 356 et 357 mL sortent de l’intervalle de vente, à raison d’une brique pour chacun de ces volumes. Il reste donc 21 briques vendables sur 24.

$$
\boxed{\frac{21}{24}=87{,}5\,\%}
$$

## Exercice 3 (suite) — Partie B — Briques de jus de raisin

### Q14

#### Solution

**1)** L’aire de la base rectangulaire est le produit de sa longueur par sa largeur.

$$
6{,}4\times 5=32
$$

**L’aire de la base est de 32 cm².**

### Q15

#### Solution

**2)** Le volume d’un pavé droit est le produit de l’aire de sa base par sa hauteur. On divise donc le volume par l’aire de la base.

$$
\frac{400}{32}=12{,}5
$$

**La brique doit mesurer 12,5 cm de haut.**

## Exercice 4 (18 points)

### Q16

#### Solution

**1 a)** À partir de 7, les deux branches donnent 12 et 2. On multiplie ces résultats, puis on ajoute 25.

$$
\boxed{12\times 2+25=49}
$$

### Q17

#### Solution

**1 b)** À partir de $-4$, les deux branches donnent 1 et $-9$. Le résultat final est **16**.

$$
1\times(-9)+25=16
$$

### Q18

#### Solution

**2 a)** Les deux branches donnent $x+5$ et $x-5$. Le programme multiplie ces deux valeurs, puis ajoute 25. Le résultat en fonction de $x$ est **$(x+5)(x-5)+25$**.

### Q19

#### Solution

**2 b)** On applique la double distributivité.

$$
(x+5)(x-5)=x^2-5x+5x-25
$$

Les deux termes de degré 1 s’annulent.

$$
\boxed{(x+5)(x-5)=x^2-25}
$$

### Q20

#### Solution

**2 c)** On remplace le produit par son expression développée, valable pour tout $x$.

$$
(x^2-25)+25=x^2
$$

**Sarah a raison. Le résultat est toujours le carré du nombre de départ.**

## Exercice 5 (23 points)

### Q21

#### Solution

**1 a)** D’après la figure, la profondeur totale de 135 m comprend six longueurs de passerelles de 12,5 m et cinq profondeurs d’escalators. On exprime toutes les longueurs en mètres.

$$
135=6\times 12{,}5+5p
$$

Les passerelles occupent 75 m et il reste 60 m à répartir entre les cinq escalators. **Chaque escalator a donc une profondeur $p$ de 12 m.**

### Q22

#### Solution

**1 b)** Les passerelles sont horizontales. On divise donc le dénivelé total de 32 m par le nombre d’escalators, soit 5.

$$
\boxed{h=6{,}4\,\mathrm{m}}
$$

### Q23

#### Solution

**2 a)** On applique le théorème de Pythagore dans le triangle $RST$ rectangle en $R$, avec les longueurs exprimées en mètres.

$$
ST^2=12^2+6{,}4^2
$$

La somme vaut $184{,}96$. Sa racine carrée positive est $13{,}6$. **Un escalator mesure 13,6 m de long.**

### Q24

#### Solution

**2 b)** Dans le triangle rectangle $RST$, le côté opposé à l’angle $\widehat{RST}$ est $RT$ et le côté adjacent est $RS$.

$$
\tan\bigl(\widehat{RST}\bigr)=\frac{6{,}4}{12}
$$

La calculatrice en mode degrés donne environ $28{,}07^\circ$. **L’angle mesure 28° au degré près.**

### Q25

#### Solution

**3)** Avec 1 pas pour 1 m, chaque répétition trace une passerelle de 12,5 pas, puis un escalator de 13,6 pas après le virage de 28° vers la gauche déjà donné à la ligne 8. La rotation inverse remet le lutin à l’horizontale. Après les cinq répétitions, la ligne 12 trace la sixième passerelle.

| Ligne de l’annexe | Bloc complété |
| --- | --- |
| 6 | Répéter **5** fois |
| 7 | Avancer de **12,5** pas |
| 9 | Avancer de **13,6** pas |
| 10 | Tourner de **28°** dans le sens horaire |

## Bilan

La proportionnalité permet de calculer un prix au-delà du graphique. Le calcul littéral établit une propriété valable pour toute entrée du programme. Les mesures obtenues dans le dernier exercice fixent la longueur et l’inclinaison des déplacements du lutin.
