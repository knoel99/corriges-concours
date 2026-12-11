# DNB Générale — Mathématiques — Asie 2022 · Corrigé guidé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

**Rédaction** · DeepSeek V4.1 Flash via Fireworks Nexus High standard

## Présentation du sujet

Épreuve de mathématiques du diplôme national du brevet, série générale, session 2022, sujet d'Asie (référence 22GENMATAA1). Durée 2 h, 100 points. Calculatrice autorisée (mode examen activé, ou calculatrice sans mémoire « type collège ») ; dictionnaire interdit. Consigne valable pour tout le sujet : toutes les réponses doivent être justifiées sauf indication contraire, et une trace de recherche est prise en compte pour une question non aboutie.

**Découpage et notions mobilisées** — cinq exercices indépendants, à traiter dans l'ordre souhaité :

- **Exercice 1** (20 points) — trois situations indépendantes : programme de calcul et expression littérale ; fonction linéaire (lecture graphique et expression) ; volume d'une pyramide à base rectangulaire avec conversion cm³ → L.
- **Exercice 2** (20 points) — configuration de Thalès, réciproque du théorème de Pythagore, transformation du plan (homothétie), effet d'une homothétie sur les aires.
- **Exercice 3** (20 points) — lecture d'un tableau de données, formule de tableur, pourcentage d'une partie et médiane d'une série statistique.
- **Exercice 4** (25 points) — tarifs par tranches, lecture et complétion d'un programme Scratch (instruction conditionnelle `si … sinon`), pourcentage de réduction.
- **Exercice 5** (15 points) — coordonnées géographiques sur un planisphère, périmètre d'un cercle, vitesse moyenne et conversion de durées.

**Difficulté et gestion du temps.** Le sujet est un sujet de brevet classique, sans question piège : il récompense la régularité et la justification. Les exercices 4 (25 points) et 5 (15 points) sont les plus rentables — ils se traitent en une vingtaine de minutes et rapportent 40 points. L'exercice 3 exige de la méthode (lire une cellule, trier pour la médiane) plus que du calcul. Les questions rédigées « montrer que » ou « démontrer que » (Q5, Q6, Q22, Q23) demandent une rédaction structurée : c'est là que se gagnent les points de justification.

**Questions abordables à ne pas manquer** : Q1–Q4 (mécanismes directs), Q10–Q12 (lecture de tableau), Q15–Q17 (tarifs), Q19 (réduction), Q22–Q24 (périmètre, vitesse). **Questions à rédiger avec soin** : Q5 (volume + conversion), Q6–Q7 (Thalès et Pythagore), Q9 (aires et homothétie), Q13 (médiane).

## Exercice 1 — Trois situations indépendantes

**Rappel de cours.** Un programme de calcul se traduit par une expression littérale en respectant l'ordre des opérations et les parenthèses. Une fonction linéaire est une fonction de la forme $f(x) = ax$ : sa représentation graphique est une droite passant par l'origine du repère, et le coefficient $a$ se détermine avec les coordonnées d'un point de la droite. Le volume d'une pyramide vaut $V = \frac{1}{3} \times \mathcal{A}_{\text{base}} \times h$, où $h$ est la hauteur ; on convertit ensuite les cm³ en litres avec $1\ \text{L} = 1\,000\ \text{cm}^3$.

### Q1
> [!INDICATION]
> Appliquer les trois étapes du programme dans l'ordre, en partant de 10, et ne pas oublier que le « double du nombre de départ » vaut ici $2 \times 10$.

#### Solution

Le programme soustrait 7 au nombre de départ, multiplie le résultat par 5, puis soustrait le double du nombre de départ. Pour 10 :

$$10 - 7 = 3$$

$$3 \times 5 = 15$$

$$15 - 2 \times 10 = -5$$

Le résultat obtenu est bien $-5$.

> [!METHODE]
> Écrire chaque étape sur une ligne séparée, avec l'opération effectuée : c'est la rédaction attendue pour un programme de calcul, et elle permet de retrouver facilement une erreur de calcul.

### Q2
> [!INDICATION]
> Traduire les trois étapes en une seule expression : le résultat de la soustraction doit être multiplié par 5 en entier, donc mis entre parenthèses, et le « double » de $x$ s'écrit $2x$.

> [!INDICATION]
> Pour départager les expressions, tester une valeur simple (par exemple $x = 10$) et vérifier laquelle redonne $-5$.

#### Solution

L'expression qui correspond au programme est l'**expression B** : $5(x-7)-2x$. Développée, elle vaut $3x-35$ ; pour $x=10$, elle redonne bien $-5$. L'expression A ne respecte pas l'ordre des opérations, l'expression C confond « double » et « carré », l'expression D oublie les parenthèses autour de $x-7$.

> [!PIEGE]
> L'expression A, $x - 7 \times 5 - 2x$, est fausse à cause de la priorité de la multiplication : elle calcule $x - 35 - 2x$. C'est l'erreur classique de cette question, que la calculatrice ne rattrape pas.

### Q3
> [!INDICATION]
> Sur le graphique, repérer le point de la droite dont l'abscisse est $-2$ et lire son ordonnée. On peut aussi vérifier par le calcul, puisque la fonction est linéaire et passe par $A(3\,;\,6)$.

#### Solution

La droite $(d)$ représente une fonction linéaire, donc son équation est de la forme $f(x)=ax$ et elle passe par l'origine du repère. Le point $A(3\,;\,6)$ appartient à $(d)$, donc $f(3)=6$, d'où $a=2$. Ainsi $f(x)=2x$, et :

$$f(-2) = -4$$

Sur le graphique, le point de $(d)$ d'abscisse $-2$ a bien pour ordonnée $-4$.

### Q4
> [!INDICATION]
> Une fonction linéaire s'écrit $f(x) = ax$. Trouver $a$ grâce au point $A$, dont on connaît les deux coordonnées.

#### Solution

La fonction $f$ est linéaire et vérifie $f(3)=6$, donc son coefficient est $2$ :

$$f(x) = 2x$$

> [!METHODE]
> Pour une fonction linéaire, un seul point suffit : $a = \frac{y_A}{x_A}$ (avec $x_A \neq 0$). Ici $a = \frac{6}{3} = 2$.

### Q5
> [!INDICATION]
> Identifier la base et la hauteur de la pyramide : la base est le rectangle $CDEF$, dont deux côtés consécutifs sont donnés, et la hauteur est $GH$.

> [!INDICATION]
> Calculer l'aire de la base, appliquer la formule du volume, puis convertir le résultat en litres en se souvenant que $1\ \text{dm}^3 = 1\ \text{L}$ et $1\ \text{dm}^3 = 1\,000\ \text{cm}^3$.

#### Solution

La base $CDEF$ est un rectangle de côtés $ED = 30$ cm et $DC = 40$ cm, donc son aire vaut :

$$\begin{aligned} \mathcal{A}_{CDEF} &= 30 \times 40 \\ &= 1\,200\ \text{cm}^2 \end{aligned}$$

Le volume de la pyramide est le tiers du produit de l'aire de la base par la hauteur $GH = 55$ cm :

$$\begin{aligned} V &= \frac{1}{3} \times 1\,200 \times 55 \\ &= 22\,000\ \text{cm}^3 \end{aligned}$$

Comme $1\ \text{L} = 1\,000\ \text{cm}^3$, on a $V = 22$ L. Or $22 > 20$ : **le volume de la pyramide est supérieur à 20 L**.

> [!PIEGE]
> Deux erreurs fréquentes : oublier le facteur $\frac{1}{3}$ (on obtient alors 66 000 cm³) et confondre cm³ et L. Un volume de 22 000 cm³ vaut 22 dm³, donc 22 L — pas 2,2 L.

> [!JURY]
> La question demande explicitement une comparaison : conclure par une phrase (« le volume est supérieur à 20 L ») et non par un simple nombre.

## Exercice 2 — Triangles, transformations et aires

**Rappel de cours.** Dans une configuration de Thalès (deux droites sécantes en un point, deux droites parallèles qui coupent ces sécantes), les triangles formés ont des longueurs proportionnelles. La réciproque du théorème de Pythagore permet de prouver qu'un triangle est rectangle : si le carré du plus grand côté est égal à la somme des carrés des deux autres, le triangle est rectangle. Une homothétie de centre $O$ et de rapport $k$ transforme un point $M$ en $M'$ tel que $\overrightarrow{OM'} = k\,\overrightarrow{OM}$ ; elle multiplie les longueurs par $|k|$ et les aires par $k^2$.

### Q6
> [!INDICATION]
> Reconnaître la configuration de Thalès : les droites $(AD)$ et $(BC)$ se coupent en $E$, et $(AB)$ est parallèle à $(CD)$. Écrire les rapports de longueurs qui en découlent, puis isoler $EC$.

#### Solution

Les droites $(AD)$ et $(BC)$ sont sécantes en $E$, les points $E$, $A$, $D$ sont alignés, les points $E$, $B$, $C$ sont alignés, et les droites $(AB)$ et $(CD)$ sont parallèles. Les triangles $EAB$ et $EDC$ sont donc en configuration de Thalès :

$$\frac{EA}{ED} = \frac{EB}{EC}$$

$$\frac{EB}{EC} = \frac{AB}{CD}$$

On en déduit :

$$\begin{aligned} EC &= \frac{EB \times CD}{AB} \\ &= \frac{7{,}2 \times 6}{9} \\ &= 4{,}8\ \text{cm} \end{aligned}$$

Le segment $[EC]$ mesure bien **4,8 cm**. (On a de même $EA = \frac{3{,}6 \times 9}{6} = 5{,}4$ cm.)

> [!METHODE]
> Avant d'écrire les rapports, vérifier la correspondance des sommets : $E$ correspond à $E$, $A$ à $D$ (car $A$ et $D$ sont sur la même sécante), $B$ à $C$. Écrire les rapports dans le bon ordre évite l'erreur la plus coûteuse de cette question.

### Q7
> [!INDICATION]
> On connaît les trois côtés du triangle $ECD$ : $EC = 4{,}8$ cm (question précédente), $ED = 3{,}6$ cm et $CD = 6$ cm. Calculer séparément le carré du plus grand côté et la somme des carrés des deux autres.

#### Solution

Dans le triangle $ECD$, on a $EC = 4{,}8$ cm, $ED = 3{,}6$ cm et $CD = 6$ cm. Calculons :

$$\begin{aligned} EC^2 + ED^2 &= 4{,}8^2 + 3{,}6^2 \\ &= 23{,}04 + 12{,}96 \\ &= 36 \end{aligned}$$

$$\begin{aligned} CD^2 &= 6^2 \\ &= 36 \end{aligned}$$

Comme $EC^2 + ED^2 = CD^2$, la réciproque du théorème de Pythagore permet de conclure : **le triangle $ECD$ est rectangle en $E$**.

> [!PIEGE]
> Il s'agit de la **réciproque** de Pythagore, pas du théorème direct : on part des trois longueurs pour prouver l'angle droit. Et le plus grand côté est $CD$, donc l'angle droit est en $E$, le sommet opposé à $CD$ — le préciser est attendu.

### Q8
> [!INDICATION]
> Comparer les longueurs deux à deux : les rapports $\frac{EA}{ED}$ et $\frac{EB}{EC}$ sont-ils égaux ? Les points images sont-ils du même côté de $E$ ou de part et d'autre ? Le signe du rapport dépend de la réponse.

#### Solution

La transformation qui permet d'obtenir le triangle $ABE$ à partir du triangle $ECD$ est une **homothétie**. Elle a pour centre $E$ et pour rapport $-1{,}5$ : les points $A$ et $D$ sont de part et d'autre de $E$ avec $\frac{EA}{ED} = \frac{5{,}4}{3{,}6} = 1{,}5$, et de même $\frac{EB}{EC} = \frac{7{,}2}{4{,}8} = 1{,}5$.

### Q9
> [!INDICATION]
> Utiliser le rapport de l'homothétie trouvée à la question précédente. Attention : pour les aires, le facteur n'est pas le rapport lui-même.

> [!INDICATION]
> Calculer les deux aires avec la formule de l'aire d'un triangle rectangle et comparer leur quotient, pour vérifier la réponse.

#### Solution

L'homothétie de rapport $k = -1{,}5$ qui transforme le triangle $ECD$ en $EAB$ multiplie les aires par $k^2 = 2{,}25$ :

$$\mathcal{A}_{ABE} = 2{,}25 \times \mathcal{A}_{ECD}$$

Vérification numérique : $\mathcal{A}_{ECD} = \frac{1}{2} \times 3{,}6 \times 4{,}8 = 8{,}64\ \text{cm}^2$ et $\mathcal{A}_{ABE} = \frac{1}{2} \times 5{,}4 \times 7{,}2 = 19{,}44\ \text{cm}^2$, avec $19{,}44 = 2{,}25 \times 8{,}64$.

**L'affirmation est fausse** : l'aire du triangle $ABE$ est 2,25 fois plus grande que celle du triangle $ECD$, et non 1,5 fois.

> [!PIEGE]
> C'est le piège central de l'exercice : une homothétie de rapport 1,5 multiplie les **longueurs** par 1,5, mais les **aires** par $1{,}5^2 = 2{,}25$. Répondre « vraie » parce que $BE = 1{,}5 \times EC$ est l'erreur attendue.

> [!METHODE]
> Retenir la règle générale : agrandissement ou réduction de rapport $k$ → longueurs $\times |k|$, aires $\times k^2$, volumes $\times |k|^3$.

## Exercice 3 — Tableau des médailles paralympiques

**Rappel de cours.** Dans un tableur, une formule commence par `=` et les plages se notent `C2:E2` (de la cellule C2 à la cellule E2). Un pourcentage d'une partie se calcule par $\frac{\text{partie}}{\text{total}} \times 100$. La médiane d'une série statistique est la valeur qui partage la série triée en deux groupes de même effectif : pour un nombre impair $n$ de valeurs, c'est la valeur de rang $\frac{n+1}{2}$.

### Q10
> [!INDICATION]
> Repérer la ligne correspondant à l'Australie, puis lire la cellule de la colonne « Argent ».

#### Solution

Dans le tableau, à la ligne « Australie », la colonne « Argent » indique **29**. L'Australie a obtenu **29 médailles d'argent**.

### Q11
> [!INDICATION]
> La cellule « Bronze » de l'Italie est vide, mais sa cellule « Total » est remplie. Le total est la somme des médailles d'or, d'argent et de bronze : en déduire le bronze par différence.

#### Solution

Pour l'Italie, le total est de 69 médailles, dont 14 en or et 29 en argent. Le nombre de médailles de bronze s'obtient par différence :

$$69 - 14 - 29 = 26$$

L'Italie a obtenu **26 médailles de bronze**.

> [!METHODE]
> Quand une donnée manque dans un tableau mais que le total est connu, c'est presque toujours par différence qu'on la retrouve. Vérifier ensuite en recalculant la somme : $14 + 29 + 26 = 69$.

### Q12
> [!INDICATION]
> La colonne F s'appelle « Total » : elle doit contenir la somme des trois colonnes de médailles de la même ligne. Repérer les lettres de ces trois colonnes et écrire une formule qui utilise la plage correspondante.

#### Solution

La colonne F contient le total des médailles de chaque pays, c'est-à-dire la somme des colonnes C (Or), D (Argent) et E (Bronze). La formule saisie en F2 puis étirée vers le bas est :

$$=SOMME(C2:E2)$$

(on peut aussi écrire `=C2+D2+E2`). Vérification pour la Chine : $96 + 60 + 51 = 207$.

> [!PIEGE]
> Deux erreurs classiques : écrire la somme des cellules de la ligne 1 (les en-têtes) au lieu de la ligne 2, et oublier que l'étirement vers le bas décale les références. Ici, les références doivent être **relatives** (C2:E2, et non \$C\$2:\$E\$2).

### Q13
> [!INDICATION]
> **Affirmation 1** : repérer la ligne de la France, lire ses médailles d'or et son total, puis calculer la proportion d'or. **Affirmation 2** : commencer par extraire les quinze valeurs de la colonne « Argent », les trier, puis repérer la valeur médiane.

> [!INDICATION]
> Pour l'affirmation 1, comparer le quotient à 0,20 (et non à 20). Pour l'affirmation 2, se souvenir qu'avec 15 valeurs la médiane est la 8ᵉ valeur de la liste triée.

#### Solution

**Affirmation 1.** La France a obtenu 11 médailles d'or sur un total de 54 médailles :

$$\begin{aligned} \frac{11}{54} &\approx 0{,}204 \\ &\approx 20{,}4\ \% \end{aligned}$$

soit environ 20 % : l'affirmation est **vraie** (au pourcentage près).

**Affirmation 2.** Les quinze nombres de médailles d'argent, rangés dans l'ordre croissant, sont :

$$1\,;\,12\,;\,12\,;\,15\,;\,15\,;\,15\,;\,17\,;\,20\,;\,29\,;\,29\,;\,33\,;\,36\,;\,38\,;\,47\,;\,60$$

La série compte 15 valeurs : la médiane est la 8ᵉ valeur, soit 20. L'affirmation est **fausse** (la médiane est 20, et non 29).

> [!METHODE]
> Médiane d'une série de $n$ valeurs : trier les valeurs, puis prendre la valeur de rang $\frac{n+1}{2}$ si $n$ est impair (ici $n = 15$, rang 8). Ne jamais confondre avec la moyenne, et ne pas oublier le tri : dans l'ordre du tableau, la 8ᵉ valeur n'est pas la médiane.

> [!PIEGE]
> L'affirmation 2 est construite pour piéger : 29 apparaît deux fois dans la série (Australie et Italie) et pourrait sembler « au milieu ». C'est faux : la médiane se lit après tri, et vaut 20.

### Q14
> [!INDICATION]
> Calculer la différence entre les deux primes, puis la rapporter à la prime de départ (celle de 2016), et exprimer le résultat en pourcentage.

#### Solution

Le pourcentage d'augmentation de la prime est :

$$\begin{aligned} \frac{65\,000 - 50\,000}{50\,000} &= \frac{15\,000}{50\,000} \\ &= 0{,}3 \end{aligned}$$

La prime a augmenté de **30 %** entre 2016 et 2021.

> [!PIEGE]
> Rapporter la différence à 65 000 (la prime d'arrivée) au lieu de 50 000 (la prime de départ) donnerait $\frac{15\,000}{65\,000} \approx 23\ \%$, qui est faux : une augmentation se rapporte toujours à la valeur initiale.

## Exercice 4 — Tarifs et programme de calcul

**Rappel de cours.** Pour un tarif par tranches, on identifie d'abord la tranche du nombre demandé, puis on applique le prix de cette tranche (forfait éventuel + prix unitaire des unités supplémentaires). En Scratch, `si … alors … sinon …` exécute l'un ou l'autre des deux blocs selon la condition ; `mettre … à …` affecte une valeur à une variable. Réduire de $t\,\%$ revient à multiplier par $1 - \frac{t}{100}$.

### Q15
> [!INDICATION]
> 35 photos : dans quelle tranche se trouve-t-on ? Appliquer alors le prix unitaire de cette tranche.

#### Solution

Pour 35 photos, on se trouve dans la tranche « de 1 à 100 photos », à 0,17 € par photo :

$$35 \times 0{,}17 = 5{,}95$$

Le prix à payer est **5,95 €**.

### Q16
> [!INDICATION]
> 150 photos : on dépasse 100. Décomposer le prix en un forfait pour les 100 premières photos et un prix unitaire pour les 50 photos restantes.

#### Solution

Pour 150 photos, on paie 17 € pour les 100 premières photos, puis 0,13 € pour chacune des 50 photos supplémentaires :

$$\begin{aligned} 17 + 50 \times 0{,}13 &= 17 + 6{,}50 \\ &= 23{,}50 \end{aligned}$$

Le prix à payer pour 150 photos est bien **23,50 €**.

### Q17
> [!INDICATION]
> Avec 10 €, la commande reste-t-elle dans la première tranche ? Diviser le budget par le prix d'une photo, puis prendre le plus grand nombre entier de photos dont le prix ne dépasse pas 10 €.

#### Solution

Avec un budget de 10 €, on reste dans la première tranche (moins de 100 photos), à 0,17 € par photo :

$$\frac{10}{0{,}17} \approx 58{,}8$$

On vérifie : $58 \times 0{,}17 = 9{,}86 \le 10$, tandis que $59 \times 0{,}17 = 10{,}03 > 10$. On peut donc commander au maximum **58 photos**.

> [!PIEGE]
> Arrondir 58,8 à 59 est l'erreur classique : 59 photos coûtent 10,03 €, soit plus que le budget. Il faut arrondir **à l'entier inférieur** et vérifier le prix obtenu.

### Q18
> [!INDICATION]
> Lire le programme : la ligne 3 teste si le nombre de photos est inférieur à la limite de la première tranche ; la ligne 4 calcule le prix dans cette première tranche ; la ligne 7 calcule le prix dans la seconde tranche, à partir du forfait des 100 premières photos.

#### Solution

- ligne 3 : **100** (condition « Nb photos < 100 ») ;
- ligne 4 : **0,17** (prix d'une photo dans la première tranche) ;
- ligne 7 : **17** (forfait des 100 premières photos).

> [!METHODE]
> Pour compléter un programme, suivre le trajet des variables : ici `Nb photos` vient de la réponse, `Nb photos supplémentaires` vaut `Nb photos − 100`, et `Prix` est calculé dans l'une ou l'autre branche du `si … sinon`.

### Q19
> [!INDICATION]
> Vérifier d'abord que la commande dépasse 20 € (la réduction ne s'applique qu'à cette condition), puis appliquer la réduction de 30 % au prix de la question 2.b.

#### Solution

Le prix de 150 photos hors soldes est 23,50 €, supérieur à 20 € : la réduction de 30 % s'applique. Réduire de 30 %, c'est multiplier par $1 - 0{,}30 = 0{,}70$ :

$$23{,}50 \times 0{,}70 = 16{,}45$$

Le prix à payer en période de soldes est **16,45 €**.

### Q20
> [!INDICATION]
> Le bloc inséré teste si le prix dépasse 20 €, puis remplace le prix par une expression. Chercher, parmi les propositions, celle qui traduit une baisse de 30 % (et non un calcul de 30 % du prix).

> [!INDICATION]
> Comparer les propositions deux à deux : l'une d'elles calcule 30 % du prix, une autre soustrait 30 €, une autre encore multiplie par le bon coefficient. Une proposition peut aussi être équivalente à la bonne sans en avoir l'air.

#### Solution

La proposition qui convient est la **proposition 4** : `prix × 0,7`. La proposition 2 (`prix − prix × 0,3`) donne le même résultat, puisqu'elle revient elle aussi à multiplier le prix par 0,7.

> [!PIEGE]
> La proposition 3 (`prix × 30 / 100`) calcule 30 % du prix, pas le prix réduit : elle donnerait 7,05 € pour 23,50 €. La proposition 1 soustrait 30 €, ce qui n'a rien à voir avec un pourcentage.

## Exercice 5 — L'ISS autour de la Terre

**Rappel de cours.** Sur un planisphère, la latitude se lit sur les parallèles (0° à l'équateur, positive vers le nord, négative vers le sud) et la longitude sur les méridiens (0° au méridien de Greenwich, est ou ouest). Le périmètre d'un cercle de rayon $R$ vaut $P = 2\pi R$. La vitesse moyenne est $v = \frac{d}{t}$, donc $t = \frac{d}{v}$ ; pour convertir une durée décimale, on sépare la partie entière (heures) et multiplie la partie décimale par 60 (minutes).

### Q21
> [!INDICATION]
> Pour chaque ville, lire la position entre deux parallèles (axe vertical) et entre deux méridiens (axe horizontal). Préciser l'hémisphère : nord ou sud pour la latitude, est ou ouest pour la longitude.

#### Solution

Avec la précision permise par le graphique (parallèles et méridiens tous les 10°) :

- **Miami** : environ **26° de latitude Nord** et **80° de longitude Ouest** ;
- **Canberra** : environ **35° de latitude Sud** et **150° de longitude Est**.

> [!METHODE]
> Donner les coordonnées dans l'ordre (latitude, longitude), chacune avec son hémisphère. La précision du graphique (grille de 10°) autorise une tolérance de quelques degrés.

### Q22
> [!INDICATION]
> L'orbite est un cercle centré sur la Terre : son rayon est la distance du centre de la Terre à l'ISS, donc rayon terrestre + altitude. Calculer ensuite le périmètre de ce cercle.

#### Solution

Le rayon de l'orbite de l'ISS est la somme du rayon de la Terre et de l'altitude de la station :

$$\begin{aligned} R &= 6\,371 + 380 \\ &= 6\,751\ \text{km} \end{aligned}$$

Un tour complet correspond au périmètre du cercle de rayon $R$ :

$$\begin{aligned} P &= 2\pi R \\ &= 2 \times \pi \times 6\,751 \\ &\approx 42\,418\ \text{km} \end{aligned}$$

L'ISS parcourt donc environ **42 400 km** pour un tour complet de la Terre.

> [!PIEGE]
> Utiliser le rayon de la Terre seul (6 371 km) au lieu du rayon de l'orbite (6 751 km) donne environ 40 000 km : c'est l'erreur attendue. L'ISS est à 380 km d'altitude, il faut l'ajouter.

### Q23
> [!INDICATION]
> Utiliser la relation $t = \frac{d}{v}$ avec la distance d'un tour trouvée à la question précédente et la vitesse moyenne donnée. Convertir ensuite la durée en heures et minutes.

#### Solution

À la vitesse moyenne de 27 600 km/h, la durée d'un tour est :

$$\begin{aligned} t &= \frac{42\,400}{27\,600} \\ &\approx 1{,}536\ \text{h} \end{aligned}$$

Or $0{,}536\ \text{h} \approx 32$ min, donc :

$$t \approx 1\ \text{h}\ 32\ \text{min}$$

> [!METHODE]
> Conversion d'une durée décimale : $1{,}536$ h $= 1$ h $+ 0{,}536 \times 60$ min $\approx 1$ h $32$ min. Vérifier la cohérence : $1{,}536 \times 27\,600 \approx 42\,400$ km.

### Q24
> [!INDICATION]
> Calculer la durée totale de la sortie en heures et minutes, la convertir en heures décimales, puis diviser par la durée d'un tour. La question porte sur les tours **complets** : distinguer le nombre de tours entamés du nombre de tours achevés.

#### Solution

La sortie extravéhiculaire a duré de 14 h 30 à 21 h 45, soit :

$$7\ \text{h}\ 15\ \text{min} = 7{,}25\ \text{h}$$

Le nombre de tours effectués est le quotient de cette durée par la durée d'un tour :

$$\frac{7{,}25}{1{,}536} \approx 4{,}7$$

Thomas Pesquet a donc effectué environ 4,7 tours de la Terre, c'est-à-dire **4 tours complets** (et un peu moins d'un tour entamé).

> [!PIEGE]
> Répondre « 4,7 fois » sans préciser la distinction, ou arrondir à 5 : la question demande le nombre de tours **complets**, donc la réponse est 4 (le cinquième tour n'est pas terminé).

## Bilan

**Méthodes à retenir.**

- **Calcul littéral** : traduire un programme de calcul en expression en respectant les parenthèses et l'ordre des opérations ; tester une expression avec une valeur numérique pour la contrôler (Q1–Q2).
- **Fonctions linéaires** : $f(x) = ax$, droite passant par l'origine, $a = \frac{y_A}{x_A}$ ; image lue sur le graphique ou calculée (Q3–Q4).
- **Géométrie** : Thalès pour calculer une longueur dans une configuration de droites parallèles ; réciproque de Pythagore pour prouver un angle droit ; homothétie (centre, rapport, signe) et effet sur les aires (facteur $k^2$) (Q6–Q9).
- **Statistiques et tableur** : lecture de cellules, différence pour retrouver une donnée manquante, `=SOMME(C2:E2)` avec références relatives ; pourcentage d'une partie ; médiane = valeur de rang $\frac{n+1}{2}$ après tri (Q10–Q14).
- **Tarifs et proportionnalité** : identification de la tranche, forfait + prix unitaire, coefficient multiplicateur d'une réduction, arrondi à l'entier inférieur sous contrainte de budget (Q15–Q20).
- **Grandeurs et mesures** : conversion cm³ → L, périmètre $2\pi R$, relation $v = d/t$, conversion heures décimales → heures et minutes (Q5, Q22–Q24).

**Prérequis à revoir** : priorités opératoires et distributivité ; théorème de Thalès et sa réciproque ; théorème de Pythagore et sa réciproque ; transformations du plan (en particulier l'homothétie) ; vocabulaire des statistiques (effectif, médiane, moyenne) ; formules d'aire et de volume ; conversions d'unités de volume ; proportionnalité et pourcentages.

**Questions classiques transposables** : programme de calcul et choix d'expression (Q2), lecture graphique d'une fonction linéaire (Q3–Q4), volume d'une pyramide (Q5), Thalès avec calcul d'une longueur (Q6), réciproque de Pythagore (Q7), effet d'un agrandissement sur les aires (Q9), formule de tableur et médiane (Q12–Q13), tarifs par tranches et budget (Q15–Q17), programme Scratch conditionnel (Q18), périmètre et vitesse (Q22–Q24).

**Limites de la source** : le texte extrait du sujet ne contient pas les figures (tableau des médailles, programme Scratch, graphique, planisphère). Le PDF officiel a été lu intégralement ; toutes les réponses s'appuient sur les documents visibles, et les seules lectures graphiques (Q3, Q21) sont données à la précision du graphique.
