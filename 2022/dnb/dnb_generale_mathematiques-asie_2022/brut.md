# DNB Générale — Mathématiques — Asie 2022 · Corrigé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | DeepSeek V4.1 Flash via Fireworks Nexus | high · standard | non renseignée | — |
| Révision | GPT-6.3 Astra | max · standard | 12/12/2026 | [voir le diff](https://github.com/knoel99/corriges-concours/commit/47a3b159a6cb97edf62c0702dc94799ac90954ac#diff-c0c80d86496734c487651e0ae40d44042f5c836e0e62c08722f4767adf86bad5) |

## Présentation du sujet

Épreuve de mathématiques du diplôme national du brevet, série générale, session 2022, sujet d'Asie (référence 22GENMATAA1). Durée 2 h, 100 points. Calculatrice autorisée (mode examen activé, ou calculatrice sans mémoire « type collège ») ; dictionnaire interdit. Le sujet comporte cinq exercices indépendants, que le candidat peut traiter dans l'ordre de son choix ; toutes les réponses doivent être justifiées sauf indication contraire, et une trace de recherche est prise en compte pour une question non aboutie.

- **Exercice 1** (20 points) — trois situations indépendantes : programme de calcul et expression littérale ; lecture graphique et expression d'une fonction linéaire ; volume d'une pyramide à base rectangulaire avec conversion cm³ → L.
- **Exercice 2** (20 points) — configuration de Thalès, réciproque du théorème de Pythagore, transformation du plan (homothétie) et effet d'une homothétie sur les aires.
- **Exercice 3** (20 points) — lecture et calculs sur un tableau de médailles, formule de tableur, pourcentages et médiane d'une série statistique.
- **Exercice 4** (25 points) — tarifs par tranches, complétion d'un programme Scratch, pourcentage de réduction.
- **Exercice 5** (15 points) — coordonnées géographiques sur un planisphère, périmètre d'un cercle, vitesse moyenne et conversion de durées.

Les exercices 4 (25 points) et 5 (15 points) sont courts et se traitent rapidement ; les exercices 1 et 2 reposent sur des mécanismes classiques du programme. L'exercice 3 demande de la méthode (lecture de tableau, tri pour la médiane) plus que du calcul.

## Exercice 1 — Trois situations indépendantes

**Situation 1 — programme de calcul**

### Q1 — Situation 1, question 1
#### Solution

Le programme soustrait 7 au nombre de départ, multiplie le résultat par 5, puis soustrait le double du nombre de départ. Pour 10 :

$$10 - 7 = 3$$

$$3 \times 5 = 15$$

$$15 - 2 \times 10 = -5$$

Le résultat obtenu est bien $-5$.

### Q2 — Situation 1, question 2
#### Solution

L'expression qui correspond au programme est l'**expression B** : $5(x-7)-2x$. Développée, elle vaut $3x-35$ ; pour $x=10$, elle redonne bien $-5$. L'expression A ne respecte pas l'ordre des opérations, l'expression C confond « double » et « carré », l'expression D oublie les parenthèses autour de $x-7$.

**Situation 2 — fonction linéaire**

### Q3 — Situation 2, question 1
#### Solution

Sur le graphique, le point de $(d)$ d'abscisse $-2$ a pour ordonnée $-4$. On lit donc

$$f(-2) = -4$$

### Q4 — Situation 2, question 2
#### Solution

La fonction $f$ est linéaire, donc $f(x)=ax$. Le point $A(3\,;\,6)$ appartient à la droite $(d)$, d'où $3a=6$. Le coefficient est donc $2$ et l'on obtient

$$f(x) = 2x$$

**Situation 3 — pyramide**

### Q5 — Situation 3
#### Solution

La base $CDEF$ est un rectangle de côtés $ED = 30$ cm et $DC = 40$ cm, donc son aire vaut :

$$\begin{aligned} \mathcal{A}_{CDEF} &= 30 \times 40 \\ &= 1\,200\ \text{cm}^2 \end{aligned}$$

Le volume de la pyramide est le tiers du produit de l'aire de la base par la hauteur $GH = 55$ cm :

$$\begin{aligned} V &= \frac{1}{3} \times 1\,200 \times 55 \\ &= 22\,000\ \text{cm}^3 \end{aligned}$$

Comme $1\ \text{L} = 1\,000\ \text{cm}^3$, on a $V = 22$ L. Or $22 > 20$ : **le volume de la pyramide est supérieur à 20 L**.

## Exercice 2 — Triangles, transformations et aires

### Q6 — Exercice 2, question 1
#### Solution

Les droites $(AD)$ et $(BC)$ sont sécantes en $E$. Les droites $(AB)$ et $(CD)$ sont parallèles.

On applique le théorème de Thalès aux triangles $EAB$ et $EDC$.

$$\frac{EA}{ED} = \frac{EB}{EC}$$

$$\frac{EB}{EC} = \frac{AB}{CD}$$

On en déduit :

$$\begin{aligned} EC &= \frac{EB \times CD}{AB} \\ &= \frac{7{,}2 \times 6}{9} \\ &= 4{,}8\ \text{cm} \end{aligned}$$

Le segment $[EC]$ mesure bien **4,8 cm**. (On a de même $EA = \frac{3{,}6 \times 9}{6} = 5{,}4$ cm.)

### Q7 — Exercice 2, question 2
#### Solution

Dans le triangle $ECD$, on a $EC = 4{,}8$ cm, $ED = 3{,}6$ cm et $CD = 6$ cm. Calculons :

$$\begin{aligned} EC^2 + ED^2 &= 4{,}8^2 + 3{,}6^2 \\ &= 23{,}04 + 12{,}96 \\ &= 36 \end{aligned}$$

$$\begin{aligned} CD^2 &= 6^2 \\ &= 36 \end{aligned}$$

Comme $EC^2 + ED^2 = CD^2$, la réciproque du théorème de Pythagore permet de conclure : **le triangle $ECD$ est rectangle en $E$**.

### Q8 — Exercice 2, question 3
#### Solution

La transformation qui permet d'obtenir le triangle $ABE$ à partir du triangle $ECD$ est une **homothétie** de centre $E$.

Les points $D$ et $A$ sont de part et d'autre de $E$. Il en est de même pour $C$ et $B$.

Les longueurs sont multipliées par $\frac{AB}{CD} = \frac{9}{6} = 1{,}5$. Le rapport de l'homothétie est donc $-1{,}5$.

### Q9 — Exercice 2, question 4
#### Solution

L'homothétie de rapport $k = -1{,}5$ qui transforme le triangle $ECD$ en $EAB$ multiplie les aires par $k^2 = 2{,}25$ :

$$\mathcal{A}_{ABE} = 2{,}25 \times \mathcal{A}_{ECD}$$

Vérification numérique : $\mathcal{A}_{ECD} = \frac{1}{2} \times 3{,}6 \times 4{,}8 = 8{,}64\ \text{cm}^2$ et $\mathcal{A}_{ABE} = \frac{1}{2} \times 5{,}4 \times 7{,}2 = 19{,}44\ \text{cm}^2$, avec $19{,}44 = 2{,}25 \times 8{,}64$.

**L'affirmation est fausse** : l'aire du triangle $ABE$ est 2,25 fois plus grande que celle du triangle $ECD$, et non 1,5 fois.

## Exercice 3 — Tableau des médailles paralympiques

### Q10 — Exercice 3, question 1
#### Solution

Dans le tableau, à la ligne « Australie », la colonne « Argent » indique **29**. L'Australie a obtenu **29 médailles d'argent**.

### Q11 — Exercice 3, question 2
#### Solution

Pour l'Italie, le total est de 69 médailles, dont 14 en or et 29 en argent. Le nombre de médailles de bronze s'obtient par différence :

$$69 - 14 - 29 = 26$$

L'Italie a obtenu **26 médailles de bronze**.

### Q12 — Exercice 3, question 3
#### Solution

La colonne F contient le total des médailles de chaque pays, c'est-à-dire la somme des colonnes C (Or), D (Argent) et E (Bronze). On peut saisir `=SOMME(C2:E2)` ou `=C2+D2+E2` en F2, puis étirer la formule vers le bas.

Pour la Chine, on vérifie que $96 + 60 + 51 = 207$.

### Q13 — Exercice 3, question 4
#### Solution

**Affirmation 1.** La France a obtenu 11 médailles d'or sur un total de 54 médailles :

$$\frac{11}{54} \approx 20{,}37\ \%$$

Or $20\ \%$ de 54 représentent $0{,}20 \times 54 = 10{,}8$ médailles. Comme $11 > 10{,}8$, la proportion dépasse 20 %. L'affirmation est **fausse**. L'énoncé ne demande aucun arrondi.

**Affirmation 2.** Les quinze nombres de médailles d'argent, rangés dans l'ordre croissant, sont :

$$1\,;\,11\,;\,12\,;\,15\,;\,15\,;\,15\,;\,17\,;\,20\,;\,29\,;\,29\,;\,33\,;\,36\,;\,38\,;\,47\,;\,60$$

La série compte 15 valeurs : la médiane est la 8ᵉ valeur, soit 20. L'affirmation est **fausse** (la médiane est 20, et non 29).

### Q14 — Exercice 3, question 5
#### Solution

Le pourcentage d'augmentation de la prime est :

$$\begin{aligned} \frac{65\,000 - 50\,000}{50\,000} &= \frac{15\,000}{50\,000} \\ &= 0{,}3 \end{aligned}$$

La prime a augmenté de **30 %** entre 2016 et 2021.

## Exercice 4 — Tarifs et programme de calcul

### Q15 — Exercice 4, question 1 a
#### Solution

Pour 35 photos, on se trouve dans la tranche « de 1 à 100 photos », à 0,17 € par photo :

$$35 \times 0{,}17 = 5{,}95$$

Le prix à payer est **5,95 €**.

### Q16 — Exercice 4, question 1 b
#### Solution

Pour 150 photos, on paie 17 € pour les 100 premières photos, puis 0,13 € pour chacune des 50 photos supplémentaires :

$$\begin{aligned} 17 + 50 \times 0{,}13 &= 17 + 6{,}50 \\ &= 23{,}50 \end{aligned}$$

Le prix à payer pour 150 photos est bien **23,50 €**.

### Q17 — Exercice 4, question 1 c
#### Solution

Comme 100 photos coûtent 17 €, un budget de 10 € impose de rester dans la première tranche, à 0,17 € par photo.

$$\frac{10}{0{,}17} \approx 58{,}8$$

On vérifie : $58 \times 0{,}17 = 9{,}86 \le 10$, tandis que $59 \times 0{,}17 = 10{,}03 > 10$. On peut donc commander au maximum **58 photos**.

### Q18 — Exercice 4, question 2
#### Solution

- ligne 3 : **100** (condition « Nb photos < 100 ») ;
- ligne 4 : `0.17` (0,17 € par photo dans la première tranche) ;
- ligne 7 : **17** (forfait des 100 premières photos).

Pour 100 photos, le test strict est faux. La branche `sinon` donne bien $17 + 0 \times 0{,}13 = 17$ euros. Le seuil **101** convient aussi à la ligne 3, car 100 photos coûtent également 17 € avec le premier tarif.

### Q19 — Exercice 4, question 3 a
#### Solution

Le prix de 150 photos hors soldes est 23,50 €, supérieur à 20 € : la réduction de 30 % s'applique. Réduire de 30 %, c'est multiplier par $1 - 0{,}30 = 0{,}70$ :

$$23{,}50 \times 0{,}70 = 16{,}45$$

Le prix à payer en période de soldes est **16,45 €**.

### Q20 — Exercice 4, question 3 b
#### Solution

La proposition qui convient est la **proposition 4** : `prix × 0,7`. La proposition 2 (`prix − prix × 0,3`) donne le même résultat, puisqu'elle revient elle aussi à multiplier le prix par 0,7.

## Exercice 5 — L'ISS autour de la Terre

### Q21 — Exercice 5, question 1
#### Solution

Avec la précision permise par le graphique (parallèles et méridiens tous les 10°) :

- **Miami** : environ **26° de latitude Nord** et **80° de longitude Ouest** ;
- **Canberra** : environ **35° de latitude Sud** et **150° de longitude Est**.

### Q22 — Exercice 5, question 2
#### Solution

Le rayon de l'orbite de l'ISS est la somme du rayon de la Terre et de l'altitude de la station :

$$\begin{aligned} R &= 6\,371 + 380 \\ &= 6\,751\ \text{km} \end{aligned}$$

Un tour complet correspond au périmètre du cercle de rayon $R$ :

$$\begin{aligned} P &= 2\pi R \\ &= 2 \times \pi \times 6\,751 \\ &\approx 42\,418\ \text{km} \end{aligned}$$

L'ISS parcourt donc environ **42 400 km** pour un tour complet de la Terre.

### Q23 — Exercice 5, question 3 a
#### Solution

À la vitesse moyenne de 27 600 km/h, la durée d'un tour est :

$$\begin{aligned} t &\approx \frac{42\,400}{27\,600} \\ &\approx 1{,}536\ \text{h} \end{aligned}$$

Or $0{,}536\ \text{h} \approx 32$ min, donc :

$$t \approx 1\ \text{h}\ 32\ \text{min}$$

### Q24 — Exercice 5, question 3 b
#### Solution

La sortie extravéhiculaire a duré de 14 h 30 à 21 h 45, soit :

$$7\ \text{h}\ 15\ \text{min} = 7{,}25\ \text{h}$$

Le nombre de tours effectués est le quotient de cette durée par la durée d'un tour :

$$\frac{7{,}25}{1{,}536} \approx 4{,}7$$

Thomas Pesquet a donc effectué environ 4,7 tours de la Terre, c'est-à-dire **4 tours complets** et une partie du cinquième.

## Bilan

- **Calcul littéral et fonctions** : traduire un programme de calcul par une expression (ordre des opérations, parenthèses) ; une fonction linéaire s'écrit $f(x)=ax$, son coefficient se calcule avec un point de la droite d'abscisse non nulle ; l'image se lit sur le graphique.
- **Géométrie** : configuration de Thalès pour calculer une longueur ; réciproque de Pythagore pour prouver qu'un triangle est rectangle ; si une homothétie multiplie les longueurs par un facteur positif $c$, elle multiplie les aires par $c^2$ — c'est ce qui rend fausse l'affirmation de l'exercice 2.
- **Statistiques et tableur** : lire une cellule, calculer une différence (bronze = total − or − argent), écrire `=SOMME(C2:E2)` ; un pourcentage d'une partie se calcule par un quotient ; la médiane d'une série de 15 valeurs est la 8ᵉ valeur après tri.
- **Tarifs par tranches** : identifier la tranche avant de calculer ; une réduction de 30 % correspond à un coefficient multiplicateur de 0,7 ; pour vérifier le maximum, comparer au budget les prix de la quantité retenue et de la quantité suivante.
- **Grandeurs et mesures** : conversions cm³ → L ($1\ \text{L} = 1\,000\ \text{cm}^3$), périmètre d'un cercle $P = 2\pi R$, vitesse moyenne $v = d/t$ et conversion heures décimales → heures et minutes.
