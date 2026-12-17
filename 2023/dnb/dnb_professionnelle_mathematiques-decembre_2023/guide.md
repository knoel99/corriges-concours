# DNB Professionnelle — Mathématiques (décembre) 2023 · Corrigé guidé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | GPT-6.2 Sol | ultra · standard | non renseignée | — |
| Révision | GPT-6.3 Astra | ultra · standard | 15/12/2026 | [voir le diff](https://github.com/knoel99/corriges-concours/commit/5d68709b90c73d86e3a072648d935ec0761dcb05#diff-161e5e7f37293c4837117a1e0251ec539d09aa58b5a52200ca4a0f83f44db679) |

## Présentation du sujet

Cette épreuve de 2 heures est notée sur 100 points. Les réponses s’écrivent directement sur le sujet. La calculatrice avec mode examen actif ou de type collège sans mémoire est autorisée.

- **Exercice 1 (26 points)** — Proportionnalité, frais fixes et remise dans trois devis.
- **Exercice 2 (18 points)** — Lecture d’heures et de puissances sur la courbe de production.
- **Exercice 3 (20 points)** — Probabilités sur une roue et fréquences dans un relevé de tirages.
- **Exercice 4 (18 points)** — Lecture d’un tableau de rendement, aire, Pythagore et trigonométrie.
- **Exercice 5 (18 points)** — Boucles, déplacements et rotations dans Scratch.

Les calculs de tarif, les fréquences et l’aire du panneau sont accessibles dès la première lecture. Le triangle et le « S » demandent davantage de repérage. Garder quelques minutes pour relire les unités et les arrondis.

## Exercice 1 — Devis d’une installation solaire

**Rappel de cours.** Dans un tableau de proportionnalité, on choisit une colonne où la valeur de départ est non nulle. Le coefficient est le quotient de la valeur d’arrivée par la valeur de départ de cette colonne.

### Partie 1

### Q1

> [!INDICATION]
> Relire les deux premières phrases de l’exercice. Repérer le changement qui pousse Olivier à agir et ce qu’il veut obtenir.

#### Solution

**Olivier souhaite investir dans des panneaux solaires pour réduire ses factures d’électricité**, car le prix de l’électricité a augmenté.

### Q2

> [!INDICATION]
> Choisir une colonne du tableau et chercher le nombre par lequel il faut multiplier la puissance pour retrouver le coût.

#### Solution

Si $C$ est le coût et $P$ la puissance, le coefficient se calcule ainsi.

$$
k = \frac{C}{P}.
$$

La première colonne donne 500 000 francs CFP pour 3 kW.

$$
k = \frac{500\,000}{3}
$$

$$
k \approx 166\,666{,}67.
$$

Le 6 des dixièmes fait arrondir à **166 667 francs CFP par kW**.

> [!PIEGE]
> Utiliser les coûts du tableau pour tracer les points. Un calcul avec le coefficient arrondi les modifierait légèrement.

### Q3

> [!INDICATION]
> Lire les noms des axes. Pour chaque colonne du tableau, partir de la puissance sur l’axe horizontal et monter jusqu’au coût correspondant.

#### Solution

Le premier point est à trois petites divisions à droite de l’origine (3 kW) et une au-dessus (500 000 francs CFP). Placer de la même façon les quatre points du tableau.

| Abscisse, en kW | 3 | 6 | 9 | 36 |
| --- | ---: | ---: | ---: | ---: |
| Ordonnée, en francs CFP | 500 000 | 1 000 000 | 1 500 000 | 6 000 000 |

```text
Coût (francs CFP)
6 000 000 │  ·  ·  ·  ·  ·  ·  ·  ·  ·  ·  ·  ●
5 500 000 │  ·  ·  ·  ·  ·  ·  ·  ·  ·  ·  ·  ·
5 000 000 │  ·  ·  ·  ·  ·  ·  ·  ·  ·  ·  ·  ·
4 500 000 │  ·  ·  ·  ·  ·  ·  ·  ·  ·  ·  ·  ·
4 000 000 │  ·  ·  ·  ·  ·  ·  ·  ·  ·  ·  ·  ·
3 500 000 │  ·  ·  ·  ·  ·  ·  ·  ·  ·  ·  ·  ·
3 000 000 │  ·  ·  ·  ·  ·  ·  ·  ·  ·  ·  ·  ·
2 500 000 │  ·  ·  ·  ·  ·  ·  ·  ·  ·  ·  ·  ·
2 000 000 │  ·  ·  ·  ·  ·  ·  ·  ·  ·  ·  ·  ·
1 500 000 │  ·  ·  ●  ·  ·  ·  ·  ·  ·  ·  ·  ·
1 000 000 │  ·  ●  ·  ·  ·  ·  ·  ·  ·  ·  ·  ·
  500 000 │  ●  ·  ·  ·  ·  ·  ·  ·  ·  ·  ·  ·
        0 └┬┬┼┬┬┼┬┬┼┬┬┼┬┬┼┬┬┼┬┬┼┬┬┼┬┬┼┬┬┼┬┬┼┬┬┤
          0  3  6  9 12 15 18 21 24 27 30 33 36
                                 Puissance (kW)
```

> [!METHODE]
> La représentation d’un tableau de proportionnalité donne des points alignés avec l’origine.

### Partie 2

### Q4

> [!INDICATION]
> Parmi les deux montants donnés, identifier celui qui dépend de la puissance et celui qui est payé une seule fois.

#### Solution

Le matériel coûte $140\,000x$ francs CFP pour $x$ kW. Les 100 000 francs CFP de pose sont fixes. On entoure

$$
\boxed{140\,000x + 100\,000}.
$$

### Q5

> [!INDICATION]
> Remplacer la variable par la puissance demandée. Calculer d’abord le coût de l’installation seule.

#### Solution

Pour 6 kW, le prix de l’installation seule, en francs CFP, est

$$
140\,000 \times 6 = 840\,000.
$$

On y ajoute les 100 000 francs CFP de pose.

$$
840\,000 + 100\,000 = 940\,000.
$$

**Le prix total est de 940 000 francs CFP.**

### Partie 3

### Q6

> [!INDICATION]
> Pour les panneaux et les câbles, le montant est le produit du prix unitaire par la quantité. Choisir par quelle donnée diviser pour compléter chacune des deux premières cases.

> [!INDICATION]
> Additionner tous les montants de l’installation et de la main-d’œuvre avant d’appliquer le pourcentage de remise à ce total.

#### Solution

Les 18 panneaux coûtent ensemble 450 000 francs CFP. Le calcul du prix d’un panneau est

$$
450\,000 \div 18 = 25\,000.
$$

Chaque câble de 6 m coûte 10 000 francs CFP. Le nombre de câbles est

$$
50\,000 \div 10\,000 = 5.
$$

On additionne les montants des six lignes facturées, en francs CFP.

$$
150\,000 + 450\,000 + 270\,000 + 50\,000 + 140\,000 + 25\,000 = 1\,085\,000.
$$

Prendre 10 % d’une somme revient à la multiplier par $10/100$. Le montant de la remise, en francs CFP, est

$$
1\,085\,000 \times \frac{10}{100} = 108\,500.
$$

| Case à compléter | Réponse |
| --- | ---: |
| Prix unitaire d’un panneau photovoltaïque | **25 000 francs CFP** |
| Quantité de câbles de 6 m | **5** |
| Total avant remise | **1 085 000 francs CFP** |
| Remise de 10 % | **108 500 francs CFP** |

On vérifie les cases en retrouvant le prix à payer imprimé sur le devis.

$$
1\,085\,000 - 108\,500 = 976\,500.
$$

### Q7

> [!INDICATION]
> Relever pour chaque commerçant le prix à payer pour la même puissance, pose comprise et après une éventuelle remise.

#### Solution

| Commerçant | Prix à payer pour 6 kW, en francs CFP |
| --- | ---: |
| Premier, d’après le tableau | 1 000 000 |
| Deuxième, d’après le calcul de Q5 | 940 000 |
| Troisième, d’après le devis après remise | 976 500 |

**Olivier devrait choisir le deuxième commerçant**, dont le prix de 940 000 francs CFP est le plus bas.

## Exercice 2 — Production solaire

**Rappel de cours.** Lire l’heure en abscisse et la puissance en ordonnée. Sur la partie graduée du graphique, les petits intervalles valent 30 minutes horizontalement et 200 W verticalement.

### Q1

> [!INDICATION]
> Repérer où la courbe se sépare de l’axe horizontal, puis où elle le rejoint.

#### Solution

La courbe reste au-dessus de l’axe horizontal entre 5 h et 18 h et vaut zéro aux deux bornes. **On observe une production de 5 h à 18 h.**

### Q2

> [!INDICATION]
> Pour chaque heure, suivre une verticale jusqu’à la courbe, puis une horizontale jusqu’à l’axe des puissances. Où se situe 16 h 30 entre 16 h et 17 h ?

#### Solution

- **a)** À 7 h, la courbe est à trois petites divisions au-dessus de 1 000 W, soit environ **1 600 W**.
- **b)** À la graduation entre 16 h et 17 h, on lit environ **1 000 W**.

### Q3

> [!INDICATION]
> Partir de 4 600 W sur l’axe des puissances et suivre la ligne horizontale jusqu’à la courbe. Chercher le premier franchissement en avançant dans la journée.

#### Solution

Le niveau 4 600 W est à trois petites divisions au-dessus de 4 000 W. La courbe montante atteint ce niveau vers 10 h. Le premier dépassement a donc lieu **juste après 10 h environ**.

### Q4

> [!INDICATION]
> Repérer la partie la plus haute de la courbe. Lire d’abord son niveau, puis les deux heures qui délimitent cette partie.

#### Solution

Le sommet forme un palier autour de 5 000 W. En projetant le début et la fin de ce palier sur l’axe horizontal, on lit 11 h et 12 h. **La puissance maximale est d’environ 5 000 W, atteinte de 11 h à 12 h environ.**

### Q5

> [!INDICATION]
> Encadrer la baisse brutale puis la remontée de puissance. La durée correspond à l’écart entre les deux heures qui bornent le creux.

#### Solution

Le creux commence vers 13 h. À 14 h 30 environ, la remontée s’arrête et la baisse régulière reprend.

$$
14\,\text{h}\,30 - 13\,\text{h} = 1\,\text{h}\,30.
$$

**Le passage nuageux dure environ 1 h 30.**

## Exercice 3 — Loterie

**Rappel de cours.** Quand les secteurs sont équiprobables, on divise le nombre de secteurs favorables par le nombre total de secteurs. Une fréquence est un effectif observé divisé par l’effectif total.

### Partie 1 — La roue de la fortune

### Q1

> [!INDICATION]
> Faire le tour de la roue. Relever une seule fois chaque libellé qui permet de recevoir un lot.

#### Solution

Les issues gagnantes sont **un porte-clé, un panneau, deux panneaux, une remise de 5 % et une remise de 10 %**.

### Q2

> [!INDICATION]
> Compter les secteurs portant le bon libellé, puis compter tous les secteurs de la roue, y compris ceux où l’on perd.

#### Solution

La roue comporte seize secteurs de même taille. Parmi eux, deux portent la mention « 2 panneaux ». On obtient donc la probabilité

$$
\frac{2}{16} = \frac{1}{8}
$$

$$
\frac{1}{8} = 12{,}5\,\%.
$$

**La probabilité de gagner deux panneaux est de 12,5 %.**

### Q3

> [!INDICATION]
> Exprimer 25 % sous forme de fraction. À combien de secteurs de la roue cela correspond-il ?

#### Solution

Une probabilité de 25 % correspond au quart de la roue. Le nombre de secteurs à chercher pour un même libellé est

$$
16 \times \frac{1}{4} = 4.
$$

Le lot « 1 porte-clé » apparaît sur quatre secteurs. **Le porte-clé est le seul gain de probabilité 25 %.** L’issue « PERDU » apparaît également sur quatre secteurs. Elle a la même probabilité et ne donne droit à aucun lot.

### Partie 2 — Résultats des tirages du salon de l’habitat

### Q4

> [!INDICATION]
> Parcourir l’encadré ligne par ligne et faire un bâton par résultat. Utiliser la fréquence déjà inscrite pour vérifier le dénominateur.

#### Solution

Les cinq lignes de cinq résultats donnent 25 tirages. Le porte-clé apparaît six fois, donc sa fréquence est $6/25$. On applique le même calcul aux autres issues.

| Gain | PERDU | Porte-clé | 1 panneau | 2 panneaux | Remise 5 % | Remise 10 % | Total |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| **Effectif** | **10** | **6** | **3** | **2** | **2** | **2** | **25** |
| **Fréquence** | 10/25 | 6/25 | 3/25 | 2/25 | 2/25 | 2/25 | 25/25 |

Pour vérifier le comptage, la somme des effectifs doit donner 25 et celle des fréquences doit donner 1.

> [!PIEGE]
> Le dénominateur est 16 pour les probabilités sur la roue et 25 pour les fréquences des tirages consignés dans l’encadré.

## Exercice 4 — Vrai ou faux : fixation de panneaux solaires

Le document 1 situe les panneaux sur le toit plat. Le document 2 fournit les rendements et le document 3 donne les longueurs utiles au calcul.

### Q1

> [!INDICATION]
> Croiser la ligne de l’orientation proposée et la colonne de l’inclinaison proposée, puis comparer cette case au maximum du tableau.

#### Solution

À l’intersection de la ligne « SUD-OUEST » et de la colonne 35°, le document 2 donne 95 %. La plus grande valeur de tout le tableau est 100 %, dans la même colonne et sur la ligne « SUD ». **L’affirmation n° 1 est fausse. L’orientation optimale indiquée par le document est le sud, avec une inclinaison de 35°.**

### Q2

> [!INDICATION]
> Rappeler la formule de l’aire du rectangle. Quelle unité d’aire obtient-on en multipliant deux longueurs en centimètres ?

#### Solution

Pour une longueur $L$ et une largeur $\ell$, l’aire vaut

$$
A = L \times \ell.
$$

Les dimensions du panneau sont 200 cm et 100 cm.

$$
A = 20\,000\,\mathrm{cm}^2.
$$

**L’affirmation n° 2 est fausse.** Les 600 de l’affirmation correspondent numériquement au périmètre, exprimé en centimètres.

### Q3

> [!INDICATION]
> Relever les trois longueurs du triangle dans le document 3. Identifier le plus long côté et le sommet situé en face.

> [!INDICATION]
> Comparer le carré de la longueur de ce côté à la somme des carrés des longueurs des deux autres côtés.

#### Solution

Le plus long côté est $[AC]$, qui mesure 200 cm. Avec $AB = 160\,\mathrm{cm}$ et $BC = 120\,\mathrm{cm}$, les calculs donnent

$$
AB^2 + BC^2 = 160^2 + 120^2
$$

$$
160^2 + 120^2 = 40\,000
$$

$$
AC^2 = 200^2
$$

$$
200^2 = 40\,000.
$$

Les deux calculs donnent le même résultat. D’après la **réciproque du théorème de Pythagore**, le triangle est rectangle au sommet opposé à $[AC]$, donc en $B$. **L’affirmation n° 3 est vraie.**

> [!METHODE]
> Si l’angle droit est à démontrer et que les trois longueurs sont connues, on utilise la réciproque. On s’appuie ici sur les mesures indiquées, puisque le dessin est donné sans échelle.

### Q4

> [!INDICATION]
> Placer l’angle $\alpha$ en $A$ et reconnaître les côtés opposé et adjacent. Quel rapport utilise ces deux côtés dans un triangle rectangle ?

#### Solution

Dans le triangle $ABC$ rectangle en $B$, $[BC]$ est opposé à $\alpha$ et $[AB]$ est adjacent. La tangente est le rapport de ces deux longueurs.

$$
\tan(\alpha) = \frac{BC}{AB}
$$

$$
\tan(\alpha) = \frac{120}{160}
$$

$$
\tan(\alpha) = 0{,}75.
$$

En mode degrés, la touche de tangente inverse donne $\alpha \approx 36{,}87^\circ$. L’arrondi à l’unité est **37°**. **L’affirmation n° 4 est vraie.**

## Exercice 5 — Stickers auto

**Rappel de cours.** Dans Scratch, le bloc « répéter » exécute tous les blocs qu’il contient à chaque tour. Stylo baissé, « avancer » trace un segment et « tourner » modifie l’orientation du tracé suivant.

### Q1

> [!INDICATION]
> Partir de la branche entourée sur l’image et faire le tour de l’étoile en comptant les pointes qui lui ressemblent.

#### Solution

En prenant comme repère la pointe déjà entourée, on compte cinq pointes sur le contour du motif jaune. **L’étoile possède cinq branches.**

### Q2

> [!INDICATION]
> Dans chaque programme, repérer le motif que les deux blocs « avancer » construisent au cours d’un tour de boucle. Comparer ensuite les répétitions aux branches des dessins.

#### Solution

Les deux segments de chaque tour forment une branche. Le dernier bloc de rotation oriente le stylo pour commencer la suivante. On associe donc les motifs en comptant leurs branches.

| Programme | Répétitions | Dessin correspondant |
| --- | ---: | --- |
| A | 5 | **2**, étoile à cinq branches |
| B | 6 | **3**, étoile à six branches |
| C | 8 | **1**, étoile à huit branches |

### Q3

> [!INDICATION]
> Commencer au repère « DÉPART » et suivre le « S » jusqu’au changement de couleur. Compter les segments de chaque couleur en continuant jusqu’au drapeau.

> [!INDICATION]
> Dans la partie claire, comparer la direction d’un segment horizontal à celle de la diagonale qui le suit. Le bloc « tourner » indique un changement de direction.

#### Solution

Le stylo, orienté à 135° au départ, va vers le sud-est. Les cinq segments noirs suivent les directions sud-est, est, nord-est, nord et nord-ouest. Le premier bloc « tourner » pivote de 45° à gauche, y compris après le cinquième segment. Le stylo est alors orienté vers l’ouest.

Les six segments gris clair vont vers l’ouest, le nord-ouest, le nord, le nord-est, l’est et le sud-est. Le stylo tourne de 45° à droite à chaque tour.

| Lettre | Terme à inscrire |
| --- | --- |
| A | **noir** |
| B | **5** |
| C | **gris clair** |
| D | **6** |
| E | **45°** |

## Bilan

- Pour comparer des devis, relever la même prestation, appliquer les frais fixes et les remises, puis comparer les prix à payer.
- Pour lire un graphique, partir de l’axe de la grandeur connue et suivre une verticale ou une horizontale jusqu’à la courbe. Lire une durée en soustrayant les deux heures.
- Pour une probabilité ou une fréquence, repérer d’où vient le dénominateur. Ici, le nombre de secteurs et le nombre de tirages sont différents.
- En géométrie, établir d’abord l’existence de l’angle droit avant d’utiliser la trigonométrie. Vérifier le réglage en degrés lors du calcul d’un angle.
- Dans Scratch, suivre une boucle un tour à la fois. Repérer ce qui est tracé et la direction obtenue après le dernier bloc de rotation.
