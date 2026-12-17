# DNB Professionnelle — Sciences 2021 · Corrigé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | GPT-6.2 Sol | max · standard | non renseignée | — |
| Révision | GPT-6.3 Astra | ultra · standard | 15/12/2026 | [voir le diff](https://github.com/knoel99/corriges-concours/commit/d9b2505c3c48db3138a391a2216143e6b2aebeaa#diff-79ee200996bcbad15fc34dfcad9009e8f3d978cdd3d2d0870f19c587c442fa64) |

## Présentation du sujet

L’épreuve 21PROSCMEAG1 dure une heure et vaut 50 points. La physique-chimie et la technologie disposent chacune de 30 minutes et valent chacune 25 points. Les deux disciplines se traitent sur une même copie. Les documents réponses n°1 et n°2 de technologie sont à joindre à la copie.

L’exercice d’aquariophilie porte sur le choix d’une pompe à air et sur le pH de l’eau. L’exercice de technologie étudie la production d’électricité par une éolienne, son multiplicateur et sa mise en sécurité.

## Physique-chimie — Aquariophilie · Partie 1 — Choisir la pompe à air

### Q1
#### Solution

La tension électrique $U$ aux bornes de la pompe vaut **12 V**.

### Q2
#### Solution

Il faut choisir le **montage 1**. Le voltmètre est branché en dérivation aux bornes de la pompe pour mesurer la tension. L’ampèremètre est inséré en série dans la branche principale pour mesurer l’intensité du courant qui traverse la pompe, le courant dans le voltmètre étant négligeable.

### Q3
#### Solution

La puissance électrique consommée par la pompe est donnée par la relation suivante.

$$
P = U \times I
$$

Avec les valeurs mesurées, on obtient

$$
P = 12\ \mathrm{V} \times 0{,}15\ \mathrm{A}
$$

$$
\boxed{P = 1{,}8\ \mathrm{W}}
$$

### Q4
#### Solution

L’aquarium de 300 L appartient à la catégorie des volumes supérieurs à 200 L. Le tableau recommande alors une pompe de 4 W. Avec une puissance électrique consommée de 1,8 W, la pompe étudiée est **trop peu puissante pour cet aquarium**.

## Physique-chimie — Aquariophilie · Partie 2 — Le contrôle du pH de l’eau

### Q5
#### Solution

On peut utiliser du **papier pH avec son nuancier**.

### Q6
#### Solution

Il faut un bécher propre, une pipette, une coupelle propre et sèche, du papier pH et son nuancier.

1. Prélever un peu d’eau de l’aquarium dans le bécher.
2. Poser une bandelette de papier pH sur la coupelle et y déposer une goutte de l’échantillon avec la pipette.
3. Au moment indiqué dans le mode d’emploi du papier, comparer la couleur obtenue aux teintes du nuancier. **Relever la valeur de pH associée à la teinte la plus proche.**

### Q7
#### Solution

Le pH mesuré est de 7,8. Il est supérieur à 7, donc **l’eau est basique**.

### Q8
#### Solution

D’après le tableau, **Molly et Platys** conviennent à cet aquarium. L’intervalle de pH recommandé pour ces deux espèces va de 7 à 8 et contient 7,8.

## Technologie — L’éolienne

### Q1
#### Solution

Le vent fait tourner les pales, qui entraînent l’alternateur par l’intermédiaire du multiplicateur. L’alternateur convertit l’énergie mécanique en énergie électrique. Le vent se renouvelle naturellement à l’échelle humaine. **L’éolienne produit donc de l’électricité à partir d’une source renouvelable.**

### Q2
#### Solution

Cocher les deux premières affirmations du document réponse n°1.

- **Le vent est irrégulier, parfois insuffisant ou trop fort.** La production d’électricité dépend donc des conditions de vent.
- **Les éoliennes ne peuvent pas être installées partout.** Leur installation demande notamment des sites suffisamment ventés.

### Q3
#### Solution

Sur le document réponse n°1, cocher **« Sens opposé »** et **« Plus vite »**. Les deux pignons à denture extérieure sont directement en prise, ce qui inverse le sens de rotation. Le pignon 2 a moins de dents que le pignon 1. Il effectue donc plus de tours pendant le passage du même nombre de dents au point de contact.

### Q4
#### Solution

Reporter **30 tr/min en entrée** pour l’axe lent et **1 500 tr/min en sortie** pour l’axe rapide.

$$
r = \frac{f_{\text{sortie}}}{f_{\text{entrée}}}
$$

$$
r = \frac{1\,500\ \mathrm{tr/min}}{30\ \mathrm{tr/min}}
$$

$$
\boxed{r = 50}
$$

Le rapport de multiplication est sans unité.

### Q5
#### Solution

Après « Mesurer la vitesse du vent », inscrire **« Vitesse du vent > 90 km/h ? »** dans le losange.

- Branche **oui**, en dessous du losange → **« Mettre en sécurité l’éolienne »**.
- Branche **non**, à droite du losange → **« Autoriser le fonctionnement normal »**.

Les deux branches rejoignent « Fin ». À 90 km/h exactement, le test est faux et le programme suit la branche « non ».

## Bilan

Les deux exercices associent une grandeur à une décision. La puissance et le pH se comparent à des recommandations de choix, tandis que la vitesse du vent se compare au seuil qui commande la mise en sécurité.
