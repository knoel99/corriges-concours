# DNB Professionnelle — Mathématiques — Polynésie 2025 · Corrigé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | mistral-large-4 | high · vitesse non renseignée | non renseignée | — |
| Révision | GPT-6.3 Astra | max · standard | 12/12/2026 | [voir le diff](https://github.com/knoel99/corriges-concours/commit/fa2c8e9a61ec8b62f971a618225ad143ba749f83#diff-be2b0a629d35c7293d5bef79ce88d22645a69ad62a40f6d0289532c7c065d1c7) |

## Présentation du sujet

Épreuve de mathématiques du diplôme national du brevet (DNB), série professionnelle, session 2025 — sujet de Polynésie (code 25PROMATPO1, durée 2 h 00, 100 points, 8 pages, deux annexes pages 7/8 et 8/8 à rendre avec la copie). L'usage de la calculatrice avec mode examen actif (ou sans mémoire « type collège ») est autorisé. Dans tout le sujet, le symbole F représente l'unité franc CFP. Les cinq exercices sont indépendants :

- **Exercice 1 (20 points)** — questionnaire à choix multiples (3 propositions, une seule exacte, 4 points par bonne réponse) : image par une fonction affine, volume d'un cube, addition de fractions de même dénominateur, équation du premier degré, moyenne d'une série statistique ;
- **Exercice 2 (20 points)** — tableur et facture : montant d'une ligne, formule de cellule, total HT, TVA et TTC, quantité totale, revente à 1 400 F l'unité, bénéfice ;
- **Exercice 3 (16 points)** — programme de dessin par blocs (type Scratch) : tracé d'une figure, programme à compléter, longueur totale convertie de pas en cm ;
- **Exercice 4 (33 points)** — géométrie du plan : aire d'un triangle rectangle, théorème de Thalès, théorème de Pythagore, périmètre, deux tarifs de clôture et lecture graphique ;
- **Exercice 5 (11 points)** — probabilités : sondage sur le port de l'uniforme dans un collège de 800 élèves.

## Exercice 1 (20 points) — questionnaire à choix multiples

Pour chaque question, trois réponses sont proposées et une seule est exacte ; on recopie la lettre choisie, sans justifier.

### Q1
#### Solution

L'image de 1 par la fonction $f$ est $f(1)$ :

$$
\begin{aligned}
f(1) &= 5 \times 1 + 3\\
&= 8
\end{aligned}
$$

$$\boxed{\text{Réponse B : } 8}$$

### Q2
#### Solution

Le volume d'un cube de côté $c$ vaut $V = c^3$ ; ici $c = 4$ cm :

$$
\begin{aligned}
V &= 4^3\\
&= 4 \times 4 \times 4\\
&= 64
\end{aligned}
$$

$$\boxed{\text{Réponse C : } 64 \text{ cm}^3}$$

### Q3
#### Solution

Les deux fractions ont le même dénominateur 5, on additionne les numérateurs :

$$
\begin{aligned}
\frac{7}{5} + \frac{2}{5} &= \frac{7 + 2}{5}\\
&= \frac{9}{5}
\end{aligned}
$$

$$\boxed{\text{Réponse B : } \frac{9}{5}}$$

### Q4
#### Solution

On isole $x$ :

$$
\begin{aligned}
8x - 5 &= 19\\
8x &= 19 + 5\\
8x &= 24\\
x &= \frac{24}{8}\\
&= 3
\end{aligned}
$$

$$\boxed{\text{Réponse C : } x = 3}$$

### Q5
#### Solution

La moyenne vaut la somme des notes divisée par l'effectif (6 notes) :

$$
\begin{aligned}
\bar{x} &= \frac{12 + 9 + 14 + 15 + 19 + 15}{6}\\
&= \frac{84}{6}\\
&= 14
\end{aligned}
$$

$$\boxed{\text{Réponse B : } 14}$$

## Exercice 2 (20 points) — facture et revente de gâteaux

Une association achète des gâteaux à un commerçant (facture donnée dans le sujet, certaines données manquent) et les revend à 1 400 F l'unité. La colonne B donne le prix unitaire en F, la colonne C la quantité et la colonne D le montant de chaque ligne.

### Q1
#### Solution

La ligne 3 indique 22 gâteaux à la banane à 900 F l'unité. Le montant en D3 vaut donc

$$22 \times 900 = \boxed{19\,800\ \text{F}}$$

### Q2
#### Solution

Pour les gâteaux au chocolat, on multiplie le prix unitaire (B5) par la quantité (C5). La formule à saisir en D5 est **`=B5*C5`**.

### Q3.1
#### Solution

Pour les gâteaux au chocolat, on obtient en D5 le montant $1\,200 \times 28 = 33\,600$ F. Pour trouver le montant des gâteaux au beurre (D2), on retire du total HT les montants des gâteaux à la banane, à la vanille et au chocolat. On divise ensuite le résultat par 35 pour obtenir le prix d'un gâteau au beurre (B2).

$$
\begin{aligned}
\text{D2} &= 104\,900 - (19\,800 + 16\,500 + 33\,600)\\
&= 35\,000\ \text{F}\\
\text{B2} &= \frac{35\,000}{35}\\
&= 1\,000\ \text{F}
\end{aligned}
$$

On ajoute au total HT la TVA de 5 245 F (D8, calcul en Q3.2). Le total TTC en D9 vaut $104\,900 + 5\,245 = 110\,145$ F.

**Annexe 1 complétée** — les cinq valeurs à inscrire sont en gras.

$$
\begin{array}{c|lrrr}
 & \text{A} & \text{B} & \text{C} & \text{D}\\
1 & \text{Gâteau} & \text{Prix unitaire (F)} & \text{Quantité} & \text{Total (F)}\\
\hline
2 & \text{Au beurre} & \mathbf{1\,000} & 35 & \mathbf{35\,000}\\
3 & \text{À la banane} & 900 & 22 & 19\,800\\
4 & \text{À la vanille} & 1\,100 & 15 & 16\,500\\
5 & \text{Au chocolat} & 1\,200 & 28 & \mathbf{33\,600}\\
\hline
7 & & \text{Total HT} & & 104\,900\\
8 & & \text{TVA } (5\,\%) & & \mathbf{5\,245}\\
9 & & \text{Total TTC} & & \mathbf{110\,145}
\end{array}
$$

### Q3.2
#### Solution

Le taux de TVA est de 5 % et le montant total HT est de 104 900 F. On calcule donc

$$
\begin{aligned}
\text{TVA} &= 104\,900 \times \frac{5}{100}\\
&= \boxed{5\,245\ \text{F}}
\end{aligned}
$$

### Q4
#### Solution

On additionne les quantités de la colonne C, de C2 à C5 (formule `=SOMME(C2:C5)`).

$$35 + 22 + 15 + 28 = \boxed{100\ \text{gâteaux}}$$

### Q5
#### Solution

Tous les gâteaux sont revendus à 1 400 F l'unité, donc :

$$1\,400 \times 100 = \boxed{140\,000\ \text{F}}$$

### Q6
#### Solution

D'après la donnée de l'énoncé, bénéfice = montant total de la revente − montant total TTC de la facture :

$$140\,000 - 110\,145 = \boxed{29\,855\ \text{F}}$$

### Q7
#### Solution

**Non, l'objectif n'est pas atteint.** Le bénéfice de 29 855 F est inférieur à 30 000 F. Il manque $30\,000 - 29\,855 = 145$ F.

## Exercice 3 (16 points) — programme de dessin

Heimana a conçu un programme constitué d'un script principal et d'un bloc « Motif » (rappels : s'orienter vers la droite, le haut, la gauche, le bas).

### Q1
#### Solution

Sur l'annexe 1, un carreau représente 10 pas. Depuis la croix de départ, on monte de 12 carreaux, on va de 2 carreaux vers la droite, puis on descend de 4 carreaux. Le stylo est alors orienté vers la droite.

On trace **deux fois** la même suite de déplacements en carreaux, sans lever le stylo.

**3 à droite, 2 vers le bas, 3 à gauche, 2 vers le bas.**

Le bloc remet le stylo vers la droite à la fin de chaque tour. Voici la figure 1, graduée en carreaux à partir du départ.

```text
12  ┌───┐ · · ·
11  │ · │ · · ·
10  │ · │ · · ·
 9  │ · │ · · ·
 8  │ · └─────┐
 7  │ · · · · │
 6  │ · ┌─────┘
 5  │ · │ · · ·
 4  │ · └─────┐
 3  │ · · · · │
 2  │ · ┌─────┘
 1  │ · │ · · ·
 0  × · ● · · ·
    0 1 2 3 4 5
```

Le point d'arrivée (●) est deux carreaux à droite du départ (×).

### Q2
#### Solution

La figure 2 comporte trois motifs identiques. Pour chacun, on monte, on avance vers la droite, on descend, puis on avance encore vers la droite. Chaque déplacement mesure 40 pas.

Dans les trois cases vides de l'annexe 1, on inscrit de haut en bas **3, 40 et 90**. On obtient la boucle suivante.

```text
répéter 3 fois
    s'orienter à 0°
    avancer de 40 pas
    s'orienter à 90°
    avancer de 40 pas
    s'orienter à 180°
    avancer de 40 pas
    s'orienter à 90°
    avancer de 40 pas
```

### Q3
#### Solution

Chaque motif comporte 4 segments, y compris le dernier segment horizontal en bas. Les 3 répétitions donnent donc $3 \times 4 = 12$ segments de 40 pas.

$$12 \times 40 = 480\ \text{pas}$$

Comme 10 pas correspondent à 1 cm, la longueur totale de la figure 2 est

$$\frac{480}{10} = \boxed{48\ \text{cm}}$$

## Exercice 4 (33 points) — Partie A : aires des deux parcelles

Données de l'énoncé : $DC = 10$ m, $AC = 25$ m, $DE = 22$ m, $(AB) \parallel (DE)$. Le terrain est le triangle ABC, constitué des parcelles 1 et 2 ; la parcelle 1 est le triangle CDE (D appartient à [AC], E appartient à [BC]). D'après la figure, le triangle CDE est rectangle en D — ce qui est cohérent avec l'aire 110 m² demandée en Q1.1, puisque $\frac{10 \times 22}{2} = 110$.

### Q1.1
#### Solution

Le triangle CDE est rectangle en D : son aire vaut la moitié du produit des deux côtés de l'angle droit :

$$
\begin{aligned}
\mathcal{A}_{CDE} &= \frac{DC \times DE}{2}\\
&= \frac{10 \times 22}{2}\\
&= 110
\end{aligned}
$$

$$\boxed{\mathcal{A}_{\text{parcelle 1}} = 110 \text{ m}^2}$$

### Q1.2
#### Solution

Teiki a besoin de 90 m² pour planter ses arbres. Or :

$$110 > 90$$

**Oui, Teiki peut planter ses arbres sur la parcelle 1** (il reste $110 - 90 = 20$ m²).

### Q2.1
#### Solution

Les points C, D, A sont alignés, les points C, E, B sont alignés, et $(DE) \parallel (AB)$ : d'après le **théorème de Thalès** dans le triangle ABC :

$$
\begin{aligned}
\frac{CD}{CA} &= \frac{DE}{AB}\\
\frac{10}{25} &= \frac{22}{AB}\\
AB &= 22 \times \frac{25}{10}\\
&= 55
\end{aligned}
$$

$$\boxed{AB = 55 \text{ m}}$$

### Q2.2
#### Solution

Le triangle CDE est rectangle en D, donc $(DE) \perp (AC)$ ; comme $(AB) \parallel (DE)$, on a $(AB) \perp (AC)$ : le triangle ABC est rectangle en A. Son aire vaut :

$$
\begin{aligned}
\mathcal{A}_{ABC} &= \frac{AB \times AC}{2}\\
&= \frac{55 \times 25}{2}\\
&= 687{,}5
\end{aligned}
$$

$$\boxed{\mathcal{A}_{ABC} = 687{,}5 \text{ m}^2}$$

### Q2.3
#### Solution

La parcelle 2 est la partie du triangle ABC située hors du triangle CDE :

$$
\begin{aligned}
\mathcal{A}_{\text{parcelle 2}} &= \mathcal{A}_{ABC} - \mathcal{A}_{CDE}\\
&= 687{,}5 - 110\\
&= 577{,}5
\end{aligned}
$$

$$\boxed{\mathcal{A}_{\text{parcelle 2}} = 577{,}5 \text{ m}^2}$$

### Q2.4
#### Solution

Construire une maison exige au minimum 550 m². Or :

$$577{,}5 \geq 550$$

**Oui, Teiki peut construire sa maison sur la parcelle 2** (avec une marge de $577{,}5 - 550 = 27{,}5$ m²).

## Exercice 4 (33 points) — Partie B : la clôture du terrain

### Q1
#### Solution

Le triangle ABC est rectangle en A : d'après le **théorème de Pythagore**, le carré de l'hypoténuse [BC] égale la somme des carrés des deux autres côtés :

$$
\begin{aligned}
BC^2 &= AB^2 + AC^2\\
&= 55^2 + 25^2\\
&= 3025 + 625\\
&= 3650
\end{aligned}
$$

$$
\begin{aligned}
BC &= \sqrt{3650}\\
&\approx 60{,}4
\end{aligned}
$$

$$\boxed{BC \approx 60 \text{ m (arrondi à l'unité)}}$$

### Q2
#### Solution

Le périmètre du terrain ABC vaut la somme des trois côtés :

$$
\begin{aligned}
P &= AB + AC + BC\\
&= 55 + 25 + \sqrt{3650}\\
&\approx 140{,}4
\end{aligned}
$$

$$\boxed{P \approx 140 \text{ m (arrondi à l'unité)}}$$

### Q3
#### Solution

Sur l'annexe 2, on inscrit **« type A » dans le cadre rouge**. La droite rouge passe par l'origine puisque la livraison est gratuite. Le prix augmente de 2 200 F par mètre.

On inscrit **« type B » dans le cadre bleu**. La droite bleue coupe l'axe des prix au-dessus de l'origine à cause du forfait de livraison. Le prix augmente de 1 920 F par mètre.

### Q4
#### Solution

Le forfait de livraison est le prix du type B pour une longueur nulle. À 0 m, la droite bleue coupe l'axe des prix à la première grande graduation au-dessus de 0. **Le forfait est de 20 000 F.**

### Q5
#### Solution

Sur l'annexe 2, on place l'axe des longueurs à l'horizontale. On trace la verticale passant par 140 m, puis les horizontales reliant ses points d'intersection avec les deux droites à l'axe des prix. On laisse les traits de lecture apparents, comme sur ce schéma sans échelle.

```text
 Prix (F)
        ↑
308 000 ├··············●  type A
        │              ┊
289 000 ├··············●  type B
        │              ┊
        ⋮              ⋮
      0 └──────────────┴────→ Longueur (m)
                      140
```

À 140 m, la droite bleue est sous la droite rouge. On lit environ 289 000 F pour le type B contre 308 000 F pour le type A. **La clôture de type B est la moins chère.**

Le calcul confirme la lecture pour le type A.

$$
\begin{aligned}
p_A(140) &= 2\,200 \times 140\\
&= 308\,000 \text{ F}
\end{aligned}
$$

Pour le type B, on ajoute le forfait de la Q4.

$$
\begin{aligned}
p_B(140) &= 1\,920 \times 140 + 20\,000\\
&= 288\,800 \text{ F}
\end{aligned}
$$

L'économie est de $308\,000 - 288\,800 = 19\,200$ F.

## Exercice 5 (11 points) — sondage sur le port de l'uniforme

Sur 800 élèves du collège : 540 sont d'accord pour le port de l'uniforme, 180 ne sont pas d'accord, le reste n'a donné aucune réponse. On interroge un élève au hasard.

### Q1
#### Solution

Les 800 élèves sont les issues possibles, équiprobables. La probabilité que l'élève soit d'accord vaut :

$$
\begin{aligned}
P(\text{d'accord}) &= \frac{540}{800}\\
&= \frac{27}{40}\\
&= 0{,}675
\end{aligned}
$$

$$\boxed{P(\text{d'accord}) = 0{,}675}$$

### Q2
#### Solution

Les élèves donnant un avis positif ou négatif sont les 540 « d'accord » plus les 180 « pas d'accord », soit 720 élèves :

$$
\begin{aligned}
P(\text{avis positif ou négatif}) &= \frac{540 + 180}{800}\\
&= \frac{720}{800}\\
&= 0{,}9
\end{aligned}
$$

$$\boxed{P(\text{avis positif ou négatif}) = 0{,}9 \text{ : la valeur annoncée est justifiée.}}$$

### Q3
#### Solution

Le nombre d'élèves n'ayant donné aucune réponse est le reste :

$$
\begin{aligned}
800 - 540 - 180 &= 80
\end{aligned}
$$

Donc :

$$
\begin{aligned}
P(\text{sans avis}) &= \frac{80}{800}\\
&= \frac{1}{10}\\
&= 0{,}1
\end{aligned}
$$

$$\boxed{P(\text{sans avis}) = 0{,}1}$$

(Vérification : $1 - 0{,}9 = 0{,}1$.)

## Bilan

- **Exercice 1 (QCM)** : $f(1) = 8$ (B) ; $V = 4^3 = 64$ cm³ (C) ; $\frac{7}{5} + \frac{2}{5} = \frac{9}{5}$ (B) ; $8x - 5 = 19 \Rightarrow x = 3$ (C) ; moyenne $\frac{84}{6} = 14$ (B).
- **Exercice 2 (tableur et facture)** — La formule `=B5*C5` multiplie le prix unitaire par la quantité. Les 100 gâteaux (colonne C) coûtent 104 900 F HT, soit 110 145 F TTC avec 5 245 F de TVA. La revente rapporte 140 000 F. Le bénéfice de 29 855 F est inférieur de 145 F à l'objectif.
- **Exercice 3 (programme de dessin)** — La figure 1 se termine deux carreaux à droite du départ. Les cases à compléter pour la figure 2 sont 3, 40 et 90. Ses 12 segments de 40 pas mesurent au total 48 cm.
- **Exercice 4 (géométrie)** : aire de CDE rectangle en D = $\frac{10 \times 22}{2} = 110$ m² ≥ 90 m² (oui) ; Thalès $\frac{CD}{CA} = \frac{DE}{AB}$ → AB = 55 m ; ABC rectangle en A, aire 687,5 m² ; parcelle 2 = 577,5 m² ≥ 550 m² (oui) ; Pythagore : $BC = \sqrt{55^2 + 25^2} = \sqrt{3650} \approx 60$ m ; périmètre ≈ 140 m. La droite rouge représente le type A et la bleue le type B (forfait de 20 000 F). Pour 140 m, le type B coûte 288 800 F contre 308 000 F pour le type A.
- **Exercice 5 (probabilités)** : $P(\text{accord}) = \frac{540}{800} = 0{,}675$ ; $P(\text{avis positif ou négatif}) = \frac{720}{800} = 0{,}9$ ; $P(\text{sans avis}) = \frac{80}{800} = 0{,}1$.
