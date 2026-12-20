# DNB Générale — Mathématiques — Amérique du Nord 2019 · Corrigé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | GPT-6.2 Sol | max · standard | non renseignée | — |
| Révision | Claude Haiku 5.5 | max · standard | 20/12/2026 | [voir le diff](https://github.com/knoel99/corriges-concours/commit/7e495f9701156005f029c2ac64323fa5d45b1412#diff-df22676da778958b0c018bd8ee2720171b41e0719fc9132f5ad1d16fd3e0412e) |

## Présentation du sujet

L’épreuve comporte huit exercices sur 100 points à traiter en deux heures, avec calculatrice autorisée. Elle mobilise la géométrie, les fractions, les fonctions, les probabilités, la lecture de données, Scratch, les conversions et les statistiques. Les réponses sont à justifier, sauf à l’exercice 5.

Les repères Q1 à Q27 suivent l’ordre du sujet. Les numéros et lettres d’origine figurent dans les solutions.

## Exercice 1 (14 points)

### Q1

#### Solution

**1)** Le plus long côté du triangle $AEF$ est $[AF]$. Les longueurs sont exprimées en centimètres. La somme $8^2+6^2$ et le carré $10^2$ valent tous deux 100, donc

$$
AE^2+EF^2=AF^2
$$

Par la réciproque du théorème de Pythagore, **le triangle $AEF$ est rectangle en $E$**.

### Q2

#### Solution

**2)** Dans le triangle $AEF$ rectangle en $E$, on a

$$
\cos\widehat{EAF}=\frac{AE}{AF}
$$

Ce rapport vaut $8/10$. La calculatrice donne un angle d’environ $36{,}87^\circ$, d’où la mesure au degré près.

$$
\boxed{\widehat{EAF}\approx 37^\circ}
$$

### Q3

#### Solution

**3)** Les points E et F appartiennent respectivement aux segments $[AR]$ et $[AT]$. Si les droites (EF) et (RT) étaient parallèles, le théorème de Thalès donnerait l’égalité des rapports $AE/AR$ et $AF/AT$. Or, en simplifiant les quotients $8/12$ et $10/14$, on obtient

$$
\frac{AE}{AR}=\frac{2}{3}
$$

$$
\frac{AF}{AT}=\frac{5}{7}
$$

Les produits en croix valent 14 et 15. Les rapports sont différents, donc **les droites $(EF)$ et $(RT)$ ne sont pas parallèles**.

## Exercice 2 (17 points)

### Q4

#### Solution

**1)** On réduit les fractions au dénominateur 10.

$$
\frac{3}{5}+\frac{1}{2}=\frac{6+5}{10}
$$

La somme vaut donc $11/10$, alors que le quotient proposé vaut $4/7$. **L’affirmation 1 est fausse.**

### Q5

#### Solution

**2)** Pour $f(x)=5-3x$, on calcule

$$
f(-1)=5-3\times(-1)
$$

L’image de $-1$ vaut **8**, alors que l’affirmation annonce $-2$. **L’affirmation 2 est fausse.**

### Q6

#### Solution

**3)** Les entiers premiers entre 1 et 11 sont 2, 3, 5, 7 et 11. La probabilité d’en choisir un est $5/11$. Les faces paires du dé sont 2, 4 et 6. La probabilité d’obtenir une face paire est $3/6$, soit $1/2$.

$$
\frac{5}{11}<\frac{1}{2}
$$

Choisir un nombre premier est moins probable qu’obtenir une face paire. **L’affirmation 3 est fausse.**

### Q7

#### Solution

**4)** Pour tout nombre $x$, l’identité de la différence de deux carrés donne

$$
(2x+1)^2-4=\bigl((2x+1)-2\bigr)\bigl((2x+1)+2\bigr)
$$

$$
(2x+1)^2-4=(2x+3)(2x-1)
$$

**L’affirmation 4 est vraie.**

## Exercice 3 (12 points)

### Q8

#### Solution

**1)** La barre du pays D monte un peu en dessous de la graduation 140 kg. Un habitant de ce pays a gaspillé **environ 135 kg** de nourriture en 2010.

### Q9

#### Solution

**2)** Le diagramme donne environ 540 kg par habitant pour le pays A et 110 kg pour le pays F.

$$
\frac{540\ \mathrm{kg}}{5}=108\ \mathrm{kg}
$$

Comme 110 kg est proche de 108 kg, **oui, le gaspillage par habitant du pays F représente environ un cinquième de celui du pays A**.

### Q10

#### Solution

**3 a)** La cellule D2 indique que les habitants du pays X ont gaspillé **3 760 500 tonnes** de nourriture en 2010.

### Q11

#### Solution

**3 b)** On multiplie B2 par C2 puis par 1 000 000 pour obtenir le total en kilogrammes. On divise ensuite par 1 000 pour le convertir en tonnes. Le facteur global appliqué au produit B2 par C2 vaut donc 1 000. Il faut choisir **la proposition 3**, `=B2*C2*1000`.

## Exercice 4 (10 points)

### Q12

#### Solution

**1)** Le bloc de départ fixe les coordonnées à $(-180\,;\,-120)$. Le bloc à compléter est le suivant.

```text
aller à x: (-180) y: (-120)
```

### Q13

#### Solution

**2)** Du départ à la sortie, l’abscisse passe de $-180$ à $210$, ce qui impose au moins 13 pas horizontaux de 30 unités. Dans le labyrinthe, les passages obligés sont successivement $(-150\,;\,-30)$, $(-90\,;\,-120)$ et $(-30\,;\,0)$. Le départ et la sortie sont tous deux à l’ordonnée $-120$. Il faut donc au moins 3 pas vers le haut, 3 vers le bas, 4 vers le haut et 4 vers le bas entre le départ, ces passages et la sortie, soit 14 pas verticaux.

Un trajet sans collision effectue 3 pas vers le haut, 2 vers la droite, 3 vers le bas, 2 vers la droite, 4 vers le haut, 8 vers la droite, 4 vers le bas, puis 1 vers la droite. Il atteint les deux minima, soit 27 pas de 30 unités.

$$
d_{\min}=27\times 30\ \text{unités}
$$

$$
\boxed{d_{\min}=810\ \text{unités}}
$$

### Q14

#### Solution

**3)** Au clic sur le drapeau, le lutin va en $(-180\,;\,-120)$. La flèche haut l’amène en $(-180\,;\,-90)$, sur un point libre. La flèche droite l’amène ensuite en $(-150\,;\,-90)$, sur un mur. Chaque script de déplacement prévoit une attente de 0,1 s après le déplacement.

Lors du contact avec le mur, **le lutin dit « perdu » pendant 2 secondes, puis revient en $(-180\,;\,-120)$**.

## Exercice 5 (10 points)

### Q15

#### Solution

**1) Proposition 1, le quadrilatère $FABO$.**

### Q16

#### Solution

**2) Le segment $[EO]$.**

### Q17

#### Solution

**3) Le triangle $DOE$.**

### Q18

#### Solution

**4) L’hexagone 19.**

## Exercice 6 (12 points)

### Partie A — Absorption du principe actif d’un médicament

### Q19

#### Solution

**a)** Trente minutes représentent $0{,}5$ h. La lecture de l’ordonnée de la courbe à cette abscisse donne **environ 10 mg/L**.

### Q20

#### Solution

**b)** L’abscisse du point le plus haut de la courbe donne le temps recherché. La quantité de principe actif est maximale **environ 2 h après la prise**.

### Partie B — Comparaison de masses d’alcool dans deux boissons

### Q21

#### Solution

La contenance de 125 mL correspond à 12,5 cL. Avec la formule $m=V\times d\times 7{,}9$, on obtient les masses d’alcool suivantes.

$$
m_1=33\times0{,}05\times7{,}9\ \mathrm{g}
$$

$$
m_1=13{,}035\ \mathrm{g}
$$

$$
m_2=12{,}5\times0{,}12\times7{,}9\ \mathrm{g}
$$

$$
m_2=11{,}85\ \mathrm{g}
$$

Comme $13{,}035>11{,}85$, **la boisson ① contient une masse d’alcool supérieure à celle de la boisson ②**.

## Exercice 7 (15 points)

### Q22

#### Solution

**1)** La base carrée compte $2^2$ boulets. Avec un boulet au sommet, le total est de **5 boulets**.

### Q23

#### Solution

**2)** Les trois couches carrées contiennent respectivement $3^2$, $2^2$ et $1^2$ boulets de la base au sommet.

$$
\boxed{3^2+2^2+1^2=14}
$$

### Q24

#### Solution

**3)** On additionne le nombre de boulets de chaque couche depuis le sommet.

$$
1^2+2^2+3^2+4^2=30
$$

$$
1^2+2^2+3^2+4^2+5^2=55
$$

Les 55 boulets remplissent exactement **5 niveaux**.

### Q25

#### Solution

**4)** Le rayon $r$ vaut $0{,}06$ m. Si $\rho$ désigne la masse volumique, la masse $M$ des 14 boulets est obtenue à partir du volume $V$ d’un boulet.

$$
V=\frac{4}{3}\pi r^3
$$

$$
M=14\rho V
$$

$$
M=14\times7\,300\times\frac{4}{3}\pi(0{,}06)^3\ \mathrm{kg}
$$

$$
M\approx 92{,}47\ \mathrm{kg}
$$

L’empilement pèse **92 kg au kilogramme près**.

## Exercice 8 (10 points)

### Q26

#### Solution

**1)** La note 6 figure dans la série. Si l’une des notes inconnues valait 16, l’étendue serait au moins égale à l’écart entre 16 et 6, soit 10. L’étendue donnée vaut 9. **Aucune des deux notes inconnues ne peut valoir 16.**

### Q27

#### Solution

**2)** Avec les notes proposées, après rangement dans l’ordre croissant, la quatrième note vaut 12,5 et la cinquième vaut 13. La médiane serait

$$
\frac{12{,}5+13}{2}=12{,}75
$$

La médiane donnée est 12. **Il est donc impossible que les deux notes soient 12,5 et 13,5.**

## Bilan

Les comparaisons s’appuient sur des rapports pris dans le même ordre, des unités communes ou des positions dans une série triée. Les résultats lus sur les graphiques gardent la précision des graduations.
