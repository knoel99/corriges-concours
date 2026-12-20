# BTS CIM — e51 bts cim juin — corrige e51 2021 2021 · Corrigé guidé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | GPT-6.3 Astra | max · standard | non renseignée | — |
| Révision | Claude Haiku 5.5 | max · standard | 20/12/2026 | [voir le diff](https://github.com/knoel99/corriges-concours/commit/23e5cc5290430c2208f4e9f55ccf7ca3ad8661c6#diff-14199e3fd32b2c1450e770c2e050730e6f4128c08c1b4603314ef3157925cda2) |

## Présentation du sujet

L’imprimante étudiée dépose des pigments sur une carte en plastique. Pour conserver une légère tension dans le ruban, il faut freiner le tambour de ruban neuf. Pour imprimer le verso, il faut retourner la carte sans la décaler. Ces deux fonctions relient les **sept activités de l’épreuve E51** de conception détaillée et de pré-industrialisation (4 h, coefficient 2).

| Activité | Questions | Travail à produire |
|---|---|---|
| 1 | Q1 | Une coupe du frein et une vue de l’axe de maintien |
| 2 | Q2 à Q6 | Un tableau de coûts, trois droites et une décision d’investissement |
| 3 | Q7 | Un choix de polymère justifié sur trois graphiques |
| 4 | Q8 à Q10 | Une chaîne de cotes et la vérification du jeu axial |
| 5 | Q11 à Q15 | Des modifications du palier et une solution de moule |
| 6 | Q16 et Q17 | Le volume de la moulée, l’effort de fermeture et la validation de la presse |
| 7 | Q18 et Q19 | Le coût de production d’un palier |

**Gestion du temps.** Sur les 80 points proposés, Q15 en représente 10. Réserver environ 30 minutes à cette seule question, en plus du travail sur les formes. Les calculs directs de Q2 et Q16 peuvent se traiter indépendamment des croquis. En fin d’épreuve, garder quelques minutes pour relire les unités et contrôler l’ordre de grandeur des résultats.

Les documents techniques sont repérés DT et les documents réponses DR. Les croquis indiquent les formes à reporter sur les vues du dossier. Les difficultés principales concernent les cotes extrêmes en Q9, le partage des faces du moule en Q14 et la répartition des frais en Q19.

## Activité 1 — Concevoir le dispositif de freinage du ruban

Le tambour de ruban neuf engrène avec une roue. La roue doit tourner pendant le déroulement, tout en opposant un couple résistant à cette rotation.

**Rappel de cours.** Dans une liaison pivot, le guidage radial centre la pièce en rotation et l’arrêt axial l’empêche de sortir. Un frein à friction ajoute un effort normal sur des surfaces en mouvement relatif. Plus cet effort est grand, plus le couple résistant disponible est élevé.

### Q1

> [!INDICATION]
> Sur la coupe de DT3, repérer ce qui tourne et ce qui reste solidaire du châssis. Placer ensuite les deux contacts de frottement et suivre l’effort du ressort d’une extrémité à l’autre.

> [!INDICATION]
> L’arrière du châssis est inaccessible. Imaginer une extrémité d’axe qui puisse traverser la paroi dans une orientation et prendre appui derrière elle après une rotation.

#### Solution

**On guide le moyeu de la roue sur un bossage creux du châssis et on retient l’ensemble par un axe épaulé à quart de tour.** L’axe traverse le bossage. La roue peut ainsi tourner même quand l’axe est verrouillé.

```text
Coupe B-B de principe                       Tambour de ruban
                                              ↕ engrènement
Côté accessible                                      Châssis
  Tête    Ressort   Presseur   F1     Roue     F2       │
   ║      /\/\/\       ║       ▒   ┌────────┐  ▒        │
   ║                   ║       ▒   └────────┘  ▒        │
   ║                   ║           ╔══ bossage fixe ════╡┌─┐
   ╠══════════════════ axe traversant ════════════════════╡ │
   ║                   ║           ╚════════════════════╡└─┘
   ║                   ║       ▒   ┌────────┐  ▒        │ Tenons
   ║      \/\/\/       ║       ▒   └────────┘  ▒        │ en appui
```

**Lecture de la coupe B-B.** En partant de la tête, le ressort porte sur un presseur qui coulisse suivant l’axe. Les nervures longitudinales de l’axe empêchent le presseur de tourner avec la roue. Le presseur charge la première feutrine F1. L’effort traverse le moyeu, puis la seconde feutrine F2, qui porte sur le châssis.

Les deux faces du moyeu frottent donc contre des garnitures maintenues du côté fixe. L’engrènement transmet au tambour le couple qui tend le ruban. La précharge du ressort permet de conserver le contact malgré les petites variations d’épaisseur de l’empilage.

```text
Axe seul, vue oblique de principe
                                   __
                          tenon → /_/|
                                 / / |__
                                / / /__/
                               / / /   ↑ second tenon
                     nervures / / /
                         ↘  /| / /
                       ___ / |/ /
                     /    \  / /
                    (  △   )__/
                     \____/     tête épaulée avec prise
```

**Montage depuis l’extérieur**

1. Placer F2 autour du bossage, engager la roue, puis placer F1 et le presseur. Enfiler le ressort sur l’axe et guider les nervures dans le presseur.
2. Présenter les deux tenons opposés en face des encoches traversantes du châssis. Appuyer sur la tête pour comprimer le ressort et faire dépasser les tenons.
3. Tourner la tête de 90° et relâcher. Les tenons s’appuient sur les parties pleines à l’arrière du châssis. On peut y ménager deux logements peu profonds, ouverts vers l’arrière, pour éviter que le couple de freinage ne ramène les tenons en face des encoches. Pour déposer l’axe, le repousser avant d’effectuer la rotation inverse.

Toutes les pièces sont en plastique, sauf le ressort et les feutrines. La prise sur la tête permet le montage à la main. Le bossage moulé avec le châssis évite une bague séparée. Le plan de joint longitudinal de l’axe passe par les deux tenons. Les encoches traversantes du bossage et les nervures dépouillées permettent une réalisation sans tiroir. On évide les zones épaisses en conservant les portées.

> [!METHODE]
> Sur la coupe, suivre deux trajets. Le premier relie le ressort au châssis par les faces comprimées. Le second transmet le couple depuis la denture jusqu’au châssis par frottement. Si le presseur peut tourner librement avec la roue, le second trajet est interrompu de son côté.

## Activité 2 — Estimer le coût de la fonction « Arrêt en translation de la roue de traction du film »

On étudie l’arrêt axial de la roue de traction du film. S1 utilise une vis autotaraudeuse et une rondelle, S2 un rivet sapin déformable et S3 un clip intégré au châssis.

**Rappel de cours.** Sur un graphique de coût global en fonction de l’effectif, l’ordonnée à l’origine est la dépense fixe. La pente mesure ce que coûte un assemblage supplémentaire. Ces deux grandeurs ne s’expriment pas dans la même unité.

### Q2

> [!INDICATION]
> Trier les dépenses de DT4 selon leur fréquence. Repérer ce que l’on achète une fois, ce que l’on consomme pour chaque roue et le temps passé par l’opérateur.

> [!INDICATION]
> Les fournitures sont facturées au millier. Le montage est chronométré en minutes, alors que le taux de main-d’œuvre est horaire.

#### Solution

Pour une fourniture vendue $P$ euros le millier, le coût unitaire est $P/1\,000$. Ainsi, la vis revient à 0,042 €, la rondelle à 0,005 € et le rivet à 0,024 €. Le clip de S3 est moulé avec le châssis.

Pour un temps $t_i$ en minutes par roue et un taux $T_h$ en euros par heure, le coût de main-d’œuvre s’écrit

$$
M_i=T_h\frac{t_i}{60}
$$

Avec les temps du DR1, les montants en euros par roue sont

$$
\begin{aligned}
M_1&=25\times\frac{0{,}33}{60} \\
&=0{,}1375 \\
M_2&=25\times\frac{0{,}22}{60} \\
&\simeq 0{,}0917 \\
M_3&=25\times\frac{0{,}11}{60} \\
&\simeq 0{,}0458
\end{aligned}
$$

Pour obtenir la dernière ligne, ajouter au montage la vis et la rondelle dans S1, le seul rivet dans S2. Dans S3, le montage représente la totalité du coût variable de la fonction.

| Poste | S1 · Vis et rondelle | S2 · Rivet sapin | S3 · Clip du châssis |
|---|---:|---:|---:|
| Vis par roue | 0,042 € | 0 € | 0 € |
| Rondelle par roue | 0,005 € | 0 € | 0 € |
| Rivet par roue | 0 € | 0,024 € | 0 € |
| Surcoût fixe | 660 € | 0 € | 6 000 € |
| Taux horaire | 25 €/h | 25 €/h | 25 €/h |
| Temps par roue | 0,33 min | 0,22 min | 0,11 min |
| Main-d’œuvre par roue | 0,1375 € | 0,0917 € | 0,0458 € |
| **Pièces et main-d’œuvre par roue** | **0,1845 €** | **0,1157 €** | **0,0458 €** |

> [!PIEGE]
> Le châssis existe dans les trois solutions. Pour S3, seule la modification du moule, chiffrée à 6 000 €, constitue une dépense fixe supplémentaire. Inclure les 48 100 € du moule initial fausserait la comparaison.

### Q3

> [!INDICATION]
> Écrire le coût pour zéro roue, puis pour une roue. La différence entre les deux donne le coefficient à multiplier par l’effectif.

#### Solution

Soit $n$ le nombre d’assemblages. Avec $F_i$ en euros et $c_i$ en euros par roue, le modèle affine est

$$
C_i(n)=F_i+c_i n
$$

Pour S1, ajouter au coût unitaire de la vis et de la rondelle le temps de pose valorisé. La visseuse est achetée une fois. En euros,

$$
\begin{aligned}
C_1(n)&=660+\left(0{,}042+0{,}005+25\times\frac{0{,}33}{60}\right)n \\
&=\boxed{660+0{,}1845\,n}
\end{aligned}
$$

S2 ne demande aucun investissement. S3 nécessite la modification du moule. Pour les deux solutions, il est utile de conserver les fractions exactes jusqu’au calcul des seuils.

$$
\begin{aligned}
C_2(n)&=\left(0{,}024+25\times\frac{0{,}22}{60}\right)n \\
&=\frac{347}{3\,000}n \\
&\simeq\boxed{0{,}1157\,n} \\
C_3(n)&=6\,000+25\times\frac{0{,}11}{60}n \\
&=6\,000+\frac{11}{240}n \\
&\simeq\boxed{6\,000+0{,}0458\,n}
\end{aligned}
$$

### Q4

> [!INDICATION]
> Repérer pour chaque droite le point d’abscisse nulle. Pour le second point, choisir une abscisse éloignée de zéro dont l’ordonnée reste dans le cadre du DR2.

#### Solution

L’axe horizontal donne le nombre de roues assemblées. L’axe vertical donne le coût cumulé en euros. Pour S1, le point à 50 000 roues est encore dans le cadre. Pour S2 et S3, on peut aller jusqu’à 100 000 roues. Le tableau donne aussi les ordonnées hors cadre pour contrôler le prolongement.

| Roues assemblées | S1 (€) | S2 (€) | S3 (€) |
|---:|---:|---:|---:|
| 0 | 660 | 0 | 6 000 |
| 50 000 | 9 885 | 5 783,33 | 8 291,67 |
| 100 000 | 19 110 | 11 566,67 | 10 583,33 |
| 150 000 | 28 335 | 17 350 | 12 875 |

```text
Coût global (€)                S1               S2           S3
12 500 │                   ┊    ⡰⠁             ┊ ⡠⠊⠁        ⢀⣀⠤⠔⠊⠉ ┊
       │                   ┊  ⢀⠎               ⡠⠊      ⣀⡠⠤⠒⠉⠁      ┊
       │                   ┊ ⡠⠃              ⡠⠊┊ ⢀⣀⠤⠔⠒⠉            ┊
       │                   ┊⡔⠁            ⢀⠔⣊⡠⠤⠒⠊⠁                 ┊
10 000 │··················⢀⠎···········⣀⢤B⠓⠉···┊···················┊
       │                 ⡠⠃┊     ⢀⡠⠤⠒⠊⢉⠔⠁      ┊                   ┊
       │                ⡔⠁ ┊⣀⠤⠔⠒⠉⠁  ⡠⠒⠁        ┊                   ┊
       │              A⣎⠤⠒⠊⠉      ⡠⠊           ┊                   ┊
 7 500 │·········⣀⡠⠔⠒⡹⠁····┊····⡠⠊·············┊···················┊
       │   ⢀⣀⠤⠒⠊⠉  ⢀⠜      ┊ ⢀⠤⠊               ┊                   ┊
       ⡠⠤⠒⠉⠁      ⢠⠊       ⢀⠔⠁                 ┊                   ┊
       │         ⡰⠁      ⢀⠔⠁                   ┊                   ┊
 5 000 │·······⢀⠜······⡠⠔⠁·┊···················┊···················┊
       │      ⢠⠊     ⡠⠊    ┊                   ┊                   ┊
       │     ⡰⠁    ⡠⠊      ┊                   ┊                   ┊
       │   ⢀⠜   ⢀⠤⠊        ┊                   ┊                   ┊
 2 500 │··⡠⠃··⢀⠔⠁··········┊···················┊···················┊
       │ ⡔⠁ ⢀⠔⠁            ┊                   ┊                   ┊
       ⢀⠎ ⣀⠔⠁              ┊                   ┊                   ┊
       ⠃⡠⠊                 ┊                   ┊                   ┊
     0 ⠊────────────────────────────────────────────────────────────
       0                50 000              100 000             150 000
                         Nombre de roues assemblées
```

La droite de S1 part de 660 € et monte le plus vite. S2 passe par l’origine. S3 part de 6 000 € et monte le moins vite. **Le croisement A concerne S1 et S3, le croisement B concerne S2 et S3.**

> [!METHODE]
> Vérifier l’ordre des droites de part et d’autre de chaque croisement. À 50 000 roues, S3 est déjà moins chère que S1 mais reste au-dessus de S2. À 100 000 roues, elle est passée sous les deux autres.

### Q5

> [!INDICATION]
> Résoudre deux égalités de coûts globaux. Pour chaque comparaison, calculer séparément le supplément d’investissement et l’économie réalisée à chaque nouvelle roue.

> [!INDICATION]
> Une fois les deux seuils obtenus, examiner la droite la plus basse à l’effectif de la série complète. Un changement de classement entre deux solutions peut laisser la troisième en tête.

#### Solution

Le seuil entre S3 et une autre solution $i$ est le nombre d’assemblages qui permet de récupérer la différence des frais fixes. On part de l’égalité des coûts.

$$
\begin{aligned}
F_3+c_3n&=F_i+c_i n \\
(c_i-c_3)n&=F_3-F_i \\
n_{3/i}&=\frac{F_3-F_i}{c_i-c_3}
\end{aligned}
$$

**S3 face à S1.** Le supplément à récupérer est diminué du prix de la visseuse nécessaire à S1.

$$
\begin{aligned}
n_{3/1}&=\frac{6\,000-660}{0{,}1845-11/240} \\
&\simeq 38\,509{,}62
\end{aligned}
$$

**S3 face à S2.** Aucun achat initial n’est nécessaire pour poser le rivet. La totalité de la modification du moule doit être récupérée.

$$
\begin{aligned}
n_{3/2}&=\frac{6\,000}{347/3\,000-11/240} \\
&\simeq 85\,918{,}85
\end{aligned}
$$

Les égalités tombent entre deux effectifs entiers. **Les premières quantités pour lesquelles S3 donne une économie stricte sont 38 510 roues face à S1 et 85 919 roues face à S2.**

Le document fourni emploie plusieurs précisions d’affichage. Voici les abscisses des deux intersections, arrondies à l’unité la plus proche.

| Coefficients utilisés | A · S3 avec S1 | B · S3 avec S2 |
|---|---:|---:|
| Temps du DR1 sans arrondi intermédiaire | 38 510 | 85 919 |
| Tableau à quatre décimales de Q2 | 38 500 | 85 837 |
| Graphique du barème à trois décimales | 38 696 | 85 714 |

La dernière ligne se retrouve avec les pentes imprimées sur le graphique.

$$
\begin{aligned}
n_{A,\mathrm{graphe}}&=\frac{5\,340}{0{,}184-0{,}046} \\
&\simeq 38\,696 \\
n_{B,\mathrm{graphe}}&=\frac{6\,000}{0{,}116-0{,}046} \\
&\simeq 85\,714
\end{aligned}
$$

La série comporte 500 000 imprimantes et donc 500 000 arrêts de roue étudiés. En reprenant les prix non arrondis, on obtient environ 92 910 € pour S1, 57 833 € pour S2 et 28 917 € pour S3. **Le clip intégré S3 est le choix le moins coûteux sur les dix ans.**

> [!PIEGE]
> L’intersection A ne marque pas le moment où S3 devient la moins chère des trois. À cette abscisse, S2 reste en dessous. Les coûts fixe et variable de S1 dépassent tous deux ceux de S2.

### Q6

> [!INDICATION]
> Remplacer la série complète par le nombre de roues assemblées pendant les douze premiers mois. Quel investissement supplémentaire l’économie de montage de cette première année peut-elle financer ?

#### Solution

La production est de 50 000 imprimantes par an. À cette cadence, le gain annuel de S3 par rapport à S2, avant amortissement de la modification du moule, vaut

$$
\begin{aligned}
G&=50\,000(c_2-c_3) \\
&=50\,000\left(\frac{347}{3\,000}-\frac{11}{240}\right) \\
&\simeq 3\,491{,}67\ \mathrm{EUR/an}
\end{aligned}
$$

Le délai de récupération à cadence constante vaut

$$
\begin{aligned}
D&=\frac{F_3-F_2}{G} \\
&\simeq\frac{6\,000}{3\,491{,}67}\ \mathrm{an} \\
&\simeq 1{,}72\ \mathrm{an}
\end{aligned}
$$

Après un an, S3 coûte encore environ 2 508 € de plus que S2. Le clip moulé présente en outre un risque de fragilité. **Le rivet sapin S2 assure le coût le plus faible la première année sans investissement particulier.** Ce choix respecte la contrainte de retour rapide.

## Activité 3 — Définir l’association Produit – Matériau – Procédé pour la fonction « Clipsage des roues dentées »

Le constructeur cherche à limiter le nombre de matières pour faciliter le tri en fin de vie. Il faut donc vérifier les exigences du clip au montage et celles de la roue qui pivote en service.

**Rappel de cours.** Le module d’Young mesure la rigidité du matériau dans le domaine élastique. La limite élastique est la contrainte au-delà de laquelle une déformation permanente apparaît. Une matière très raide peut céder au montage si son domaine élastique est trop limité.

### Q7

> [!INDICATION]
> Sur le premier graphe, tracer la limite de raideur. Puis comparer pour chaque matière la contrainte simulée au montage à la plage de limite élastique qui lui correspond.

> [!INDICATION]
> Appliquer les deux plafonds sur le deuxième graphe. Sur le dernier, comparer l’énergie et l’empreinte carbone uniquement entre les candidats encore possibles.

#### Solution

**Résistance et rigidité sur le premier graphe.** Le clip s’écarte pour passer sur l’axe métallique puis doit revenir en position. La simulation fournit une contrainte de von Mises différente pour chaque matière. Le critère de résistance est

$$
\sigma_{\mathrm{VM,max}}\leq R_e
$$

Sur le graphe gradué en GPa, tracer une verticale à 2 GPa et conserver les points situés sur la limite ou à droite. Le tableau de DT4 complète cette lecture.

| Matière | Plage de $R_e$ en MPa | Maximum simulé en MPa | Décision |
|---|---:|---:|---|
| POM | 44 à 68 | 60 | Une nuance de limite au moins égale à 60 MPa est nécessaire |
| ABS | 27 à 51 | 48 | Garder la partie assez rigide qui résiste à 48 MPa |
| PA | 138 à 140 | 64 | Résistance et rigidité suffisantes |
| PC | 64 à 76 | 59 | Résistance et rigidité suffisantes |
| PET | 50 à 55 | 74 | Même la limite la plus élevée est inférieure à la contrainte |
| PP | 19 à 22 | 21 | Module inférieur à 2 GPa |

**Stabilité et prix sur le deuxième graphe.** Une reprise d’eau importante peut modifier le diamètre et réduire le jeu d’une roue en pivot. Tracer l’horizontale à 0,5 % d’eau absorbée en 24 h et la verticale à 6 €/kg. La zone admise est en bas à gauche. Le PA dépasse les deux limites, le PC est trop cher. Le POM et certaines nuances d’ABS restent envisageables.

**Impact environnemental sur le troisième graphe.** On cherche à réduire à la fois l’énergie de mise en forme et l’empreinte carbone de production. Pour le moulage, on lit environ 15 à 16 MJ/kg pour le POM et autour de 19 MJ/kg pour l’ABS. Le centre de la plage du POM est également un peu plus bas pour l’empreinte carbone. **Le choix est un POM (polyoxyméthylène) dont la limite élastique atteint au moins 60 MPa.**

> [!METHODE]
> Une plage chevauchant une limite impose de vérifier la nuance retenue. Par exemple, une limite de 44 MPa appartient bien à la plage du POM, mais elle ne suffit pas ici. La décision au niveau de la famille et la validation d’une nuance sont deux étapes distinctes.

## Activité 4 — Vérifier la validité du guidage en rotation du tambour du poste de retournement (Flip) avec le procédé retenu

Pour imprimer le verso, le poste de retournement fait pivoter la carte. Les deux paliers sont solidaires du châssis après verrouillage. La position du tambour le long de son axe dépend de leurs appuis.

**Rappel de cours.** Une chaîne de cotes relie les deux faces qui bornent une condition fonctionnelle. Chaque maillon est porté par une pièce. Son signe dépend du sens du parcours par rapport au sens choisi pour la condition.

### Q8

> [!INDICATION]
> Placer le tambour contre l’un des paliers pour faire apparaître tout le jeu du côté opposé. Repérer les deux faces qui délimitent cet espace sur la coupe A-A.

> [!INDICATION]
> Pour aller de l’une à l’autre sans traverser le jeu, passer par les contacts entre le palier gauche, le châssis, le palier droit et le tambour. Chercher sur DT7 la distance axiale entre les deux portées utiles d’un palier.

#### Solution

Sur le DR4, le tambour est en butée contre le palier droit. Le jeu correspond à l’espace entre la butée du palier gauche et la face gauche du tambour. On adopte le sens positif de gauche à droite.

```text
Châssis G                                      Châssis D
    │─────────────────── J0 ──────────────────────►│
    │       │     │                        │       │
    │◄─J2a──│──J─►│◄───────── J1 ──────────│◄─J2b──│
    │ palier│ jeu │         tambour        │palier │
```

Le parcours part de la butée qui borde le jeu à gauche.

| Trajet | Pièce suivie | Sens | Contribution |
|---|---|---|---|
| Butée gauche vers appui du palier sur le châssis | Palier 2a | Gauche | $-J_{2a}$ |
| Appui gauche vers appui droit | Châssis 0 | Droite | $+J_0$ |
| Appui droit vers butée droite | Palier 2b | Gauche | $-J_{2b}$ |
| Face droite vers face gauche du tambour | Tambour 1 | Gauche | $-J_1$ |

On arrive à la face qui borde le jeu à droite. La somme algébrique des maillons donne

$$
\boxed{J=J_0-J_{2a}-J_{2b}-J_1}
$$

La cote utile d’un palier est 5,55 mm entre appuis. La longueur du tourillon ne détermine pas cette butée. Les deux paliers ont la même cote nominale.

$$
\begin{aligned}
J_{\mathrm{nom}}&=J_{0,\mathrm{nom}}-J_{1,\mathrm{nom}}-2J_{2,\mathrm{nom}} \\
&=104{,}7-93{,}2-2\times5{,}55 \\
&=\boxed{0{,}40\ \mathrm{mm}}
\end{aligned}
$$

> [!METHODE]
> Vérifier les signes sans refaire le tracé. Élargir le logement augmente le jeu. Allonger le tambour ou épaissir une butée le diminue. Les deux paliers sont montés en opposition, mais chacun consomme une partie de la place disponible.

### Q9

> [!INDICATION]
> Dans la table de DT6, lire les écarts de la classe réduite pour les deux grandes cotes et pour la cote du palier. Former quatre intervalles, un pour chaque pièce.

> [!INDICATION]
> Pour le jeu le plus faible, imaginer le logement le plus étroit et remplir cet espace avec les pièces les plus encombrantes. Inverser les choix pour obtenir le jeu le plus grand.

#### Solution

Dans la table NF T 58 000 du DT6, la colonne de la classe réduite donne ±0,41 mm pour les deux dimensions de plus de 90 mm et d’au plus 115 mm. Pour 5,55 mm, dans la tranche de plus de 3 mm et d’au plus 6 mm, l’écart vaut ±0,10 mm.

| Maillon | Nominal (mm) | Écart (mm) | Minimum (mm) | Maximum (mm) |
|---|---:|---:|---:|---:|
| $J_0$ | 104,70 | ±0,41 | 104,29 | 105,11 |
| $J_1$ | 93,20 | ±0,41 | 92,79 | 93,61 |
| $J_{2a}$ | 5,55 | ±0,10 | 5,45 | 5,65 |
| $J_{2b}$ | 5,55 | ±0,10 | 5,45 | 5,65 |

Pour des pièces interchangeables, rien n’exclut qu’un petit châssis reçoive un grand tambour. On combine les bornes de chaque maillon en fonction de son signe.

$$
\begin{aligned}
J_{\min}&=J_{0,\min}-J_{1,\max}-J_{2a,\max}-J_{2b,\max} \\
&=104{,}29-93{,}61-5{,}65-5{,}65 \\
&=\boxed{-0{,}62\ \mathrm{mm}}
\end{aligned}
$$

$$
\begin{aligned}
J_{\max}&=J_{0,\max}-J_{1,\min}-J_{2a,\min}-J_{2b,\min} \\
&=105{,}11-92{,}79-5{,}45-5{,}45 \\
&=\boxed{1{,}42\ \mathrm{mm}}
\end{aligned}
$$

**Vérification par les dispersions.** Avec des tolérances symétriques, l’écart maximal du jeu s’obtient en additionnant les écarts maximaux des quatre cotes.

$$
\begin{aligned}
\Delta J&=0{,}41+0{,}41+0{,}10+0{,}10 \\
&=1{,}02\ \mathrm{mm}
\end{aligned}
$$

Le résultat est bien centré sur le jeu nominal de 0,40 mm.

**Origine des valeurs du barème.** Les substitutions numériques du document de correction associent les deux grandes cotes à leur maximum dans un cas et à leur minimum dans l’autre. Leur différence reste alors de 11,50 mm. Sous cette condition particulière, les calculs en millimètres deviennent

$$
\begin{aligned}
J_{\min,\mathrm{app}}&=11{,}50-2\times5{,}65 \\
&=0{,}20 \\
J_{\max,\mathrm{app}}&=11{,}50-2\times5{,}45 \\
&=0{,}60
\end{aligned}
$$

La même tolérance sur deux pièces distinctes ne suffit pas à assurer cette compensation.

> [!PIEGE]
> Le signe moins devant la cote du tambour porte aussi sur son écart. Pour maximiser le jeu, soustraire le plus petit tambour revient à calculer $-(93{,}2-0{,}41)$. L’écart de 0,41 mm du tambour augmente alors le jeu à son tour.

### Q10

> [!INDICATION]
> Former les deux limites admissibles. Pour certifier l’assemblage de toute la série, faut-il qu’un seul jeu possible convienne ou que toutes les valeurs possibles conviennent ?

#### Solution

La valeur centrale de la spécification vaut 0,5 mm et l’écart autorisé vaut 0,3 mm. On en déduit les deux limites.

$$
\begin{aligned}
J_{\mathrm{admis,min}}&=0{,}5-0{,}3 \\
&=0{,}20\ \mathrm{mm} \\
J_{\mathrm{admis,max}}&=0{,}5+0{,}3 \\
&=0{,}80\ \mathrm{mm}
\end{aligned}
$$

Le nominal de 0,40 mm se trouve dans cette plage. Un jeu calculé de −0,62 mm traduit un serrage susceptible d’empêcher la rotation. À l’autre extrême, 1,42 mm laisse au tambour un débattement axial excessif et la carte risque d’être désalignée.

**Les tolérances générales ne garantissent donc pas la fonction pour des pièces interchangeables.** L’intervalle de 0,20 à 0,60 mm retenu par le barème serait conforme si la différence des deux grandes cotes restait égale à 11,50 mm.

> [!METHODE]
> Pour préciser ce qu’il faudrait contrôler, garder les paliers de 5,45 à 5,65 mm. Même avec les deux plus épais, il faut au moins 0,20 mm de jeu, donc une différence châssis moins tambour d’au moins 11,50 mm. Avec les deux plus minces, il faut au plus 0,80 mm de jeu, donc une différence d’au plus 11,70 mm. Ce calcul fournit un critère d’appairage éventuel.

## Activité 5 — Industrialiser la production d’un palier de guidage du poste de retournement (Flip)

Un des deux paliers porte aussi le circuit imprimé du capteur. Les modifications doivent conserver les surfaces d’appui, les ergots de verrouillage et le débattement du clip de ce circuit.

**Rappel de cours.** La mise en position (MIP) utilise des contacts géométriques pour placer une pièce. Le maintien en position (MAP) conserve ces contacts sous les efforts de service. Dans un moule d’injection, la *dépouille* est la légère inclinaison qui facilite le dégagement d’une face. Une *contre-dépouille* retient au contraire la pièce lors de l’ouverture dans la direction choisie.

### Q11

> [!INDICATION]
> Reporter mentalement le seuil repéré sur la carte de remplissage de DT8 parmi les surfaces grisées de DT7. Après séparation de la grappe, examiner ce que toucherait en premier la paroi du châssis.

> [!INDICATION]
> Conserver la zone d’alimentation retenue. Chercher comment modifier seulement le voisinage immédiat du seuil pour préserver les appuis de la bride.

#### Solution

Le seuil 2 se trouve sur une face de la bride qui doit s’appliquer contre le châssis. Lors de la séparation du canal, une petite excroissance peut subsister. Le châssis s’appuierait d’abord sur ce résidu. Le palier pourrait basculer, perdre son appui plan ou s’engager incomplètement dans la baïonnette.

**On place le seuil au fond d’une cuvette locale.** Les deux portées de la coupe restent dans le même plan. Les pointillés représentent le prolongement de ce plan au-dessus du retrait.

```text
    Portée       Plan d’appui       Portée
───────────────┐· · · · · · · ┌───────────────
               │      /\      │
               └─────/  \─────┘
             Cuvette   ↑ résidu du seuil
```

Si $h$ est la hauteur maximale de la trace de seuil après dégrappage et $p$ la profondeur de la cuvette, la condition d’absence de dépassement est

$$
h\leq p
$$

On conserve assez de portée autour de la cuvette pour asseoir le palier. La vérification après dégrappage consiste à contrôler qu’aucune saillie ne dépasse le plan d’appui.

### Q12

> [!INDICATION]
> Comparer, au même endroit sur les trois vues de DT8, l’épaisseur de matière, le temps nécessaire pour atteindre la température d’éjection et la qualité prévue. Lire la légende de chaque carte séparément.

> [!INDICATION]
> Si le cœur finit de refroidir après la peau, prévoir l’effet de sa contraction. Chercher ensuite par quelle face on peut enlever de la matière sans supprimer les surfaces de contact.

#### Solution

**a) Lecture des simulations.** Les trois ergots d’ancrage présentent des zones rouges sur la carte d’épaisseur, au-delà de 150 % de l’épaisseur nominale. Les mêmes zones sont parmi les dernières à atteindre la température d’éjection, avec des temps proches de 12 s. Les plages de qualité moyenne se concentrent sur ces ergots, même si 94,7 % de la pièce est classée de qualité élevée.

La matière au contact du moule se fige en premier. Le cœur plus chaud continue ensuite à se contracter. Si l’apport de matière ne compense plus ce retrait, la peau est entraînée vers l’intérieur. **Le défaut probable est une retassure au droit de chacun des trois ergots.**

**b) Correction de forme.** Une alvéole ouverte au dos de chaque ergot réduit la masse chaude et rapproche les épaisseurs des valeurs de la paroi voisine. La coupe représente un ergot, à répéter aux trois emplacements.

```text
Ergot en coupe          Avant            Après
Face d’appui           ┌───────┐       ┌───────┐
                       │███████│       │███████│
                       │███████│       │█┌───┐█│
                       │███████│       │█│   │█│
Dos de l’ergot         └───────┘       └─┘ ↑ └─┘
                                      alvéole ouverte
```

Le fond conserve la face d’appui qui reprend l’effort de maintien. Les deux flancs raidissent la section et les congés évitent un angle vif à la racine. Les flancs de l’alvéole reçoivent une dépouille dans la direction de sortie du noyau. La géométrie extérieure de verrouillage reste inchangée.

> [!PIEGE]
> La carte de temps de remplissage renseigne sur l’arrivée de matière. Pour diagnostiquer une retassure, il faut aussi localiser les concentrations de matière qui refroidissent lentement. La couleur rouge n’a pas la même signification sur les deux cartes.

### Q13

> [!INDICATION]
> Sur la vue arrière, repérer l’espace réservé au circuit imprimé et à son clip. Où placer les doigts pour exercer un couple suffisant sans s’appuyer sur cette languette flexible ?

> [!INDICATION]
> Éloigner les points d’application des efforts de l’axe. Pour résister en flexion, chercher une section rigide qui reste facile à injecter et à démouler.

#### Solution

**On forme deux oreilles de préhension diamétralement opposées sur la face accessible, comme sur un écrou papillon.** Elles se situent de part et d’autre du logement du circuit imprimé, à l’opposé du tourillon.

```text
Face extérieure                       Profil d’une oreille
      ↑ effort                          │
  ┌───┴───┐    axe    ┌───────┐         ├──────────┐
  │   ════╪─────○─────╪════   │   bride ├──────┬───┘
  └───────┘           └───┬───┘         │    /   nervure
                   effort ↓             │  /
                                        │/
```

Si chaque doigt exerce un effort tangentiel de norme $F$ à la distance $r$ de l’axe, les moments sont de même sens. Leur somme vaut

$$
C=2Fr
$$

L’écartement des oreilles augmente le bras de levier. Chaque oreille est une paroi mince, raccordée à la bride par un congé et renforcée par une nervure longitudinale. La nervure limite la flexion au pied. On dépouille les flancs dans l’axe d’ouverture du moule et on évite les retours qui emprisonneraient l’empreinte. Les deux oreilles laissent libres les trois ergots et le crochet de fixation du circuit.

### Q14

> [!INDICATION]
> Orienter les deux perspectives grâce au tourillon et au crochet. Sur la vue de profil du DR5, tracer la direction d’ouverture perpendiculairement au plan de joint. Suivre ensuite le trajet des parties du moule qui peuvent pénétrer dans les ouvertures.

> [!INDICATION]
> Vérifier spécialement l’intérieur du petit trou axial et la face abritée par le bec du crochet. Une face visible d’un côté peut être formée par un élément venu de l’autre côté.

#### Solution

Sur la coupe A-A, le tourillon est dirigé vers la droite. La buse est de ce côté. L’éjection est à gauche, du côté creux. **On choisit l’orange pour la partie mobile PM à gauche et le bleu pour la partie fixe PF à droite.** Le plan de joint principal passe par la face d’appui de la bride, côté tourillon.

| Zone à colorier | Orange · PM | Bleu · PF |
|---|---|---|
| Première perspective, bride | Grande face arrière de la bride, chant extérieur et flancs des encoches dégagés vers la PM | Parties du corps côté tourillon visibles au-delà de la bride |
| Première perspective, creux et clip | Fond, nervures internes, dessous de la languette et extérieur du bec | Face supérieure de la languette protégée par le bec, formée à travers la fenêtre |
| Seconde perspective, tourillon | Paroi intérieure du trou axial de diamètre 4 mm | Cylindre extérieur de diamètre 7 mm, chanfrein, face annulaire d’extrémité et épaulement |
| Seconde perspective, ancrages | Chant de la bride et faces arrière des ergots atteintes par les encoches | Face d’appui de la bride, faces extérieures et faces des ergots orientées vers le tourillon |

Les limites de couleur s’expliquent par la forme des éléments du moule. La broche du côté mobile entre jusqu’à l’extrémité du trou axial. Une lame du côté fixe traverse la fenêtre rectangulaire pour former le dessous du bec. Lorsque le moule s’ouvre, cette lame se retire par la même fenêtre.

> [!METHODE]
> Pour contrôler le coloriage, imaginer qu’on retire séparément chaque moitié du moule. Une face située derrière un obstacle ne peut être attribuée à cette moitié que si un passage permet d’y amener puis d’en retirer l’élément moulant.

### Q15

> [!INDICATION]
> Commencer par la coupe A-A et le plan de joint imposé. Placer les éléments qui forment le trou axial, le creux du palier, l’arrière des ergots et la face cachée du clip. Vérifier leur retrait avant de placer les éjecteurs.

> [!INDICATION]
> Suivre ensuite le trajet de la matière depuis l’axe d’injection indiqué sous la pièce. À l’ouverture, déterminer quel côté doit entraîner la grappe pour pouvoir l’éjecter.

#### Solution

**La solution proposée comporte deux demi-moules, une alimentation au plan de joint et une éjection du côté mobile.** On reprend le partage des faces de Q14. La coupe du DR5 est locale. Elle permet de définir une empreinte avant de la répéter autour de l’arrivée centrale.

```text
Coupe A-A de principe         joint
PM                              │            PF
            insert d’ergot ────►│  empreinte extérieure
Éjecteur ── à travers le noyau ►│  ┌── tourillon ─────┐
            broche axiale ──────┼──┼──── Ø 4 ────────►│
            noyau du creux      │  └──────────────────┘
        dessus de la languette ◄┼── insert par la fenêtre
Éjecteur →               bride  │
                              ▲ │
              seuil capillaire  │
                              ↑ │
                          canal │
Arrache-carotte ──────────────► ● ◄── carotte ◄── buse
                                │
```

**Coupe A-A.** Prolonger le trait du plan de joint entre les deux losanges du DR5. Inscrire PM à gauche et PF à droite. Les deux empreintes ferment sur la bride. Leurs éléments rapportés ont les fonctions suivantes.

| Élément | Implantation et fonction |
|---|---|
| Noyau principal | Dans la PM, il occupe le creux arrière et forme les dégagements entre les nervures. |
| Broche axiale | Solidaire de la PM, elle forme le trou traversant de diamètre 4 mm. Son extrémité vient fermer contre la PF. |
| Trois inserts périphériques | Ils avancent depuis la PM par les encoches de la bride et forment le dos des ergots de baïonnette. |
| Empreinte du tourillon | Dans la PF, elle définit le cylindre extérieur et l’épaulement. |
| Lame rapportée | Elle vient de la PF par la fenêtre rectangulaire et dégage la contre-dépouille du crochet à l’ouverture. |

**Vue de face.** La lettre I situe chaque insert périphérique et B la broche. Les repères E et e donnent les points d’éjection. Les quatre numéros du second schéma représentent les quatre paliers de la grappe.

```text
Vue de face, côté PM         Plan de la grappe
            I
      E     e     E             (1)       (2)
         e  B  e                   \     /
     I            I                 \   /
            E                         ●
            ↑                       /   \
          seuil                    /     \
            │                   (3)       (4)
            ●
```

Répartir trois éjecteurs E sur les secteurs pleins de la bride et trois éjecteurs e autour de la broche, sur le fond du palier. Les premiers appuient sur la périphérie, les seconds aident à dégager la pièce du noyau. Les extrémités affleurent l’empreinte fermée. Sur DR5, employer les disques à quadrants alternés pour les éjecteurs et les symboles à demi grisés pour les broches et inserts.

**Alimentation et ouverture.** Le point noir du schéma figure l’axe de l’arrivée de matière, sous le palier ; sur le DR5, cet axe est tracé en trait mixte (« Axe de l’injection et de l’arrache carotte »). La buse débouche dans la carotte conique de la PF. Au plan de joint, le canal rejoint la bride par une courte restriction, le seuil capillaire. Les quatre branches de même longueur de DT9 répartissent la matière vers les quatre empreintes.

Placer l’arrache-carotte dans la PM, face à la buse et sur son axe. À l’ouverture, il extrait la carotte de la PF pendant que les paliers restent sur les noyaux mobiles. La lame qui formait le crochet est alors dégagée. Les éjecteurs poussent les paliers parallèlement aux broches et l’éjection centrale libère le réseau d’alimentation.

> [!METHODE]
> Relire le dessin dans l’ordre du cycle. Moule fermé, la matière doit pouvoir rejoindre chaque empreinte. À l’ouverture, les inserts doivent se retirer sans arracher les ergots ni le crochet. En fin de course, les éjecteurs doivent pousser sur des zones rigides et libérer aussi le réseau d’alimentation.

## Activité 6 — Valider le choix du moyen de production

La presse doit fournir assez de matière pour remplir le moule et exercer une force suffisante pour le maintenir fermé pendant l’injection.

**Rappel de cours.** La poussée qui tend à ouvrir le moule se calcule avec l’aire projetée sur le plan de joint. Pour une pression supposée uniforme, cette poussée est le produit de la pression par cette aire. Les canaux remplis de polymère y contribuent aussi.

### Q16

> [!INDICATION]
> Séparer au brouillon la colonne des volumes de celle des surfaces. Commencer chaque fois par les quatre pièces seules, puis ajouter l’alimentation en appliquant le pourcentage approprié de DT10.

> [!INDICATION]
> La projection d’une pièce est un disque percé. Exprimer son aire à partir des deux diamètres, puis choisir des unités qui permettent de passer directement des millimètres carrés aux newtons.

#### Solution

**Volume injecté.** Une pièce occupe 1,73 cm³. Le réseau d’alimentation représente 25 % du volume des quatre pièces. En cm³,

$$
\begin{aligned}
V&=4V_p \\
&=4\times1{,}73 \\
&=6{,}92 \\
V_a&=0{,}25V \\
&=1{,}73 \\
V_{\mathrm{tm}}&=V+V_a \\
&=\boxed{8{,}65\ \mathrm{cm^3}}
\end{aligned}
$$

**Surface projetée.** Les diamètres extérieur et intérieur sont respectivement 27 et 4 mm. Le facteur quatre lié aux quatre empreintes compense le diviseur quatre provenant de la conversion des diamètres en rayons. Pour les surfaces en mm²,

$$
\begin{aligned}
S&=4\frac{\pi(D^2-d^2)}{4} \\
&=\pi(27^2-4^2) \\
&\simeq 2\,240 \\
S_a&=0{,}20 S \\
&\simeq 448 \\
S_t&=S+S_a \\
&\simeq 2\,688
\end{aligned}
$$

**Fermeture.** La pression de DT10 est de 85 MPa, soit 85 N/mm². En utilisant la surface totale arrondie au millimètre carré,

$$
\begin{aligned}
F_{\mathrm{fm}}&=P_{\mathrm{inj}} S_t \\
&\simeq 85\times2\,688\ \mathrm{N} \\
&\simeq\boxed{228{,}48\ \mathrm{kN}}
\end{aligned}
$$

On peut alors remplir les sept lignes de DR6.

| Poste | Expression | Valeur |
|---|---|---:|
| Quatre paliers | $V=4V_p$ | 6,92 cm³ |
| Alimentation | $V_a=0{,}25V$ | 1,73 cm³ |
| **Volume total** | $V_{\mathrm{tm}}=V+V_a$ | **8,65 cm³** |
| Surface projetée des quatre paliers | $S=4\pi(D^2-d^2)/4$ | 2 240 mm² |
| Surface projetée de l’alimentation | $S_a=0{,}20S$ | 448 mm² |
| **Surface totale** | $S_t=S+S_a$ | **2 688 mm²** |
| **Force minimale de fermeture** | $F_{\mathrm{fm}}=S_t P_{\mathrm{inj}}$ | **228 480 N** |

> [!PIEGE]
> Le réseau représente 25 % du volume des paliers et 20 % de leur surface projetée. Ces pourcentages s’appliquent aux pièces seules. Utiliser 25 % pour les deux calculs surestime l’effort demandé à la presse.

### Q17

> [!INDICATION]
> Comparer séparément les trois besoins de la grappe aux caractéristiques limites de DT9. Harmoniser les unités avant de classer les marges.

#### Solution

La fiche de réglage DT11 indique 850 bar pour la pression d’injection. C’est la valeur de 85 MPa retenue à la question précédente. La pression maximale de la presse indiquée par DT9 est 1 250 bar, soit 125 MPa.

| Critère | Besoin pour la grappe | Capacité de la presse | Écart disponible |
|---|---:|---:|---:|
| Volume injectable | 8,65 cm³ | 54 cm³ | 45,35 cm³ |
| Force de fermeture | 228,48 kN | 250 kN | 21,52 kN |
| Pression d’injection | 85 MPa | 125 MPa | 40 MPa |

Les trois écarts sont positifs. **L’Arburg 220S convient pour la moulée de quatre paliers d’après les trois critères demandés.** La force de fermeture mobilise environ 91,4 % de la capacité disponible. C’est donc la vérification la plus serrée.

> [!METHODE]
> Pour comparer des marges en cm³, en kN et en MPa, diviser chaque besoin par la capacité de même nature. Le rapport le plus proche de l’unité désigne le critère le plus contraignant.

## Activité 7 — Estimer les coûts de production

**Rappel de cours.** Une fermeture produit une grappe complète. Un lancement de série couvre plusieurs fermetures. Pour calculer le coût d’une pièce, chaque dépense doit être répartie entre toutes les pièces qu’elle concerne.

### Q18

> [!INDICATION]
> Passer successivement du nombre d’imprimantes au nombre de paliers, puis au nombre de cycles. Refaire le passage pour un seul lancement afin de connaître le nombre de lancements sur la série.

> [!INDICATION]
> Sur DT11, relever la durée du cycle complet. Pour la matière, calculer la masse injectée à partir du volume total de la moulée. Ramener ensuite la masse à une pièce.

#### Solution

**Quantités.** Le poste de retournement comporte deux paliers identiques. Pour 500 000 imprimantes, le nombre de pièces $Q$, le nombre de fermetures $N$ et le nombre de fermetures par lancement $N_l$ sont

$$
\begin{aligned}
Q&=2\times500\,000 \\
&=1\,000\,000 \\
N&=\frac{Q}{4} \\
&=250\,000 \\
N_l&=\frac{40\,000}{4} \\
&=10\,000
\end{aligned}
$$

Le rapport entre les deux nombres de fermetures donne **25 lancements**. Chacun fournit 40 000 paliers.

**Temps.** Les quatre pièces sont réalisées simultanément au cours du cycle de 14 s. Le temps de machine imputable à une pièce est le quart du cycle.

$$
\begin{aligned}
t&=\frac{14}{4}\ \mathrm{s} \\
&=3{,}5\ \mathrm{s} \\
&\simeq 0{,}00097222\ \mathrm{h}
\end{aligned}
$$

**Matière.** Pour le POM du palier, DT10 donne 1,420 g/cm³ et 6 000 € la tonne, soit 6 €/kg. La masse de la grappe s’obtient avec le volume total de Q16.

$$
\begin{aligned}
m_g&=\rho V_{\mathrm{tm}} \\
&=1{,}420\times8{,}65\ \mathrm{g} \\
&=12{,}283\ \mathrm{g} \\
&=0{,}012283\ \mathrm{kg}
\end{aligned}
$$

On répartit le coût de la matière entre les quatre paliers, en comptant la carotte et les canaux. Avec $p_{\mathrm{kg}}$ en euros par kilogramme,

$$
\begin{aligned}
C_m&=\frac{m_g p_{\mathrm{kg}}}{4} \\
&=\frac{0{,}012283\times6}{4}\ \mathrm{EUR} \\
&=0{,}0184245\ \mathrm{EUR}
\end{aligned}
$$

Le tableau conserve le résultat du produit avant arrondi. Les 0,01843 € du barème diffèrent de ce calcul de moins d’un cent-millième d’euro par palier.

| Donnée du DR6 | Valeur |
|---|---:|
| Investissement d’outillage $I_0$ | 14 300 € |
| Entretien $E$ | 1 500 € |
| Nombre total de fermetures $N$ | 250 000 |
| Frais par lancement $F_{\mathrm{la}}$ | 150 € |
| Fermetures par lancement $N_l$ | 10 000 |
| Temps machine imputé à un palier $t$ | 3,5 s |
| Taux horaire $T_H$ | 30 €/h |
| Masse injectée par grappe | 0,012283 kg |
| Prix de la matière | 6 €/kg |
| Coût matière par palier $C_m$ | 0,0184245 € |

> [!PIEGE]
> Les 2,45 g annoncés pour le palier décrivent la pièce finie. Multiplier cette masse par quatre négligerait la matière du réseau d’alimentation. De même, l’injection seule dure 0,70 s alors que la presse est mobilisée pendant 14 s.

### Q19

> [!INDICATION]
> Appliquer d’abord la relation imprimée dans DT10. Pour la vérifier, attribuer à chacun des quatre termes une unité complète, en distinguant les euros par fermeture et les euros par pièce.

> [!INDICATION]
> Faire un second calcul sur toute la commande. Combien de fois paie-t-on l’outillage, le lancement et le cycle machine ? Diviser le total par le nombre de paliers livrés.

#### Solution

**Calcul attendu avec la relation fournie.** Le taux machine est horaire. En conservant $t$ en secondes dans le tableau, on doit le diviser par 3 600 pour valoriser ce temps. La formule de DT10 donne

$$
\begin{aligned}
C_{\mathrm{DT}}&=\frac{I_0+E}{N}+\frac{F_{\mathrm{la}}}{N_l}+\frac{t}{3\,600}T_H+C_m \\
&=\frac{15\,800}{250\,000}+\frac{150}{10\,000}+\frac{3{,}5}{3\,600}\times30+0{,}0184245 \\
&\simeq 0{,}0632+0{,}015+0{,}029167+0{,}0184245 \\
&\simeq\boxed{0{,}1258\ \mathrm{EUR}}
\end{aligned}
$$

Ce montant est celui du barème. Il se situe sous le plafond de 0,20 €.

**Vérification des unités.** Dans le dossier, $N$ et $N_l$ comptent des fermetures. Ainsi, les 0,0632 € d’outillage et d’entretien et les 0,015 € de lancement correspondent chacun à quatre paliers. En revanche, les 3,5 s de machine et le coût matière ont déjà été divisés par quatre en Q18.

| Poste | Dépense pour la série | Coût pour un palier |
|---|---:|---:|
| Moule et entretien | 15 800 € | 0,01580 € |
| 25 lancements à 150 € | 3 750 € | 0,00375 € |
| 250 000 cycles de 14 s à 30 €/h | 29 166,67 € | 0,029167 € environ |
| 250 000 grappes de 0,012283 kg à 6 €/kg | 18 424,50 € | 0,0184245 € |
| **Total** | **67 141,17 € environ** | **0,06714 € environ** |

La même répartition peut s’écrire directement par pièce en modifiant seulement les deux dénominateurs qui comptent des fermetures.

$$
\begin{aligned}
C_{\mathrm{palier}}&=\frac{I_0+E}{4N}+\frac{F_{\mathrm{la}}}{4N_l}+\frac{t}{3\,600}T_H+C_m \\
&\simeq\boxed{0{,}06714\ \mathrm{EUR}}
\end{aligned}
$$

**Le plafond de 0,20 € par palier est respecté dans les deux calculs.**

## Bilan

- **Conception mécanique.** Pour tester un croquis de montage, suivre l’effort axial et le couple, puis vérifier que l’opérateur peut effectuer chaque geste depuis la face accessible.
- **Coûts.** Distinguer l’investissement, la dépense variable et le délai de récupération. Le choix de S2 se comprend dès que l’on ramène le calcul à la première année.
- **Matériaux et cotation.** Vérifier la nuance au sein de la famille de polymères. Pour une condition de jeu, comparer les deux extrêmes aux limites prescrites. Deux tolérances de même valeur peuvent cumuler leurs effets.
- **Injection.** Relier les défauts aux épaisseurs, conserver les surfaces fonctionnelles et prévoir le retrait de chaque élément du moule. Pour la presse, dissocier le volume à remplir de la surface sur laquelle agit la pression.
- **Vérification économique.** Refaire le coût sur la série entière permet de repérer une confusion entre pièce, grappe et lancement. Ce contrôle s’applique à tout moule à plusieurs empreintes.
