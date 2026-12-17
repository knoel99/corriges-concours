# DNB Professionnelle — Mathématiques (septembre) — Polynésie voie professionnelle 2024 · Corrigé guidé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | mistral-large-4 | high · vitesse non renseignée | non renseignée | — |
| Révision | GPT-6.3 Astra | ultra · standard | 15/12/2026 | [voir le diff](https://github.com/knoel99/corriges-concours/commit/ed4b1e99c89d439d17be6b0664e6ca2f4de889f0#diff-f2fbbd921db2aff35e4043bd308cbdb4c3a3962e458a52763be0f49c52b22a61) |

## Présentation du sujet

Diplôme national du brevet (DNB), série professionnelle, épreuve de mathématiques, session de septembre 2024, Polynésie (code 24PROMATPO3). Durée 2 h 00, barème sur 100 points, sujet de 8 pages composé de **cinq exercices indépendants** : le candidat peut les traiter dans l'ordre de son choix. L'usage de la calculatrice avec mode examen actif est autorisé (calculatrice sans mémoire « type collège » également). Dans tout le sujet, le symbole F désigne le franc CFP. Le thème général est le **surf à Teahupo’o** (compétition Tahiti Pro, surfboard de Mathis), avec un exercice de géométrie sur un circuit de course à pied.

**Découpage et notions mobilisées** — 22 questions au total :

- **Exercice 1 (18 points)** — QCM de 6 questions, une seule réponse exacte à recopier sans justifier : représentation graphique d'une fonction affine et image (Q1–Q2), probabilité (Q3), pourcentage de réduction (Q4), équation du premier degré (Q5), vitesse moyenne (Q6).
- **Exercice 2 (20 points)** — géométrie : théorème de Pythagore dans un triangle rectangle (Q1), théorème de Thalès et choix de méthode (Q2), longueur d'un parcours (Q3).
- **Exercice 3 (18 points)** — statistiques : moyenne après élimination des notes extrêmes (Q1), somme des deux meilleurs scores (Q2.1) et comparaison (Q2.2).
- **Exercice 4 (26 points)** — conversions pieds/pouces/cm (Q1–Q4), calcul d'un volume et conversion en litres (Q5–Q6), lecture d'un tableau à double entrée masse/niveau (Q7).
- **Exercice 5 (18 points)** — Scratch : nombre de répétitions pour tracer un triangle équilatéral (Q1), association programmes/motifs (Q2), motif à cinq triangles (Q3).

**Difficulté et gestion du temps** : 2 h pour 100 points, soit 24 minutes par exercice en moyenne. Commencer par l'exercice 1 (QCM rapide, ~15 min, aucune justification demandée), puis enchaîner par les exercices 3 et 4 (calculs directs et rapides) avant les exercices 2 (géométrie, avec une figure fournie) et 5 (Scratch). **Questions abordables à ne pas laisser passer** : tout le QCM, Q1 de l'exercice 2 (Pythagore direct), Q3 de l'exercice 2, tout l'exercice 3, Q3–Q7 de l'exercice 4. **Questions plus délicates** : Q2 de l'exercice 2 (justifier le choix de la méthode), Q1 de l'exercice 5 (repérer ce que la boucle répète).

**Mode d'emploi de ce corrigé** : chercher chaque question seul, lire l'indication en cas de blocage, réessayer, puis seulement ouvrir la solution.

## Exercice 1 — Questionnaire à choix multiples (18 points)

**Rappel de cours.** Une fonction affine est de la forme $f(x) = ax + b$. Pour calculer $f(x_0)$, on remplace $x$ par $x_0$.

Sa représentation graphique est une **droite** de coefficient directeur $a$ (croissante si $a > 0$, décroissante si $a < 0$), qui coupe l'axe des ordonnées en $(0\,;\,b)$. Si $a \ne 0$, elle coupe l'axe des abscisses en $(-b/a\,;\,0)$.

Si toutes les issues sont équiprobables, $P = \frac{\text{effectif favorable}}{\text{effectif total}}$. Pourcentage : $t\,\%$ de $N$ vaut $N \times \frac{t}{100}$. Équation du premier degré : isoler l'inconnue. Vitesse moyenne : $v = \frac{d}{t}$.

### Q1
> [!INDICATION]
> Reconnaître le type de fonction : $f(x) = -3x - 4$ est de la forme $ax + b$. Quelle est la représentation graphique d'une telle fonction ?

> [!INDICATION]
> Pour distinguer les trois droites proposées, utiliser le signe du coefficient directeur $a$ et la valeur de l'ordonnée à l'origine $b$.

> [!INDICATION]
> Ici $a = -3$ et $b = -4$ : calculer aussi l'abscisse à l'origine $-b/a$ pour identifier la bonne droite.

#### Solution
$f$ est affine, de coefficient directeur $a = -3 < 0$ : la droite est **décroissante**. Elle coupe l'axe des ordonnées en $(0\,;\,-4)$ et l'axe des abscisses en $(-(-4)/(-3)\,;\,0)$, soit $x = -\frac{4}{3}$, environ $-1{,}33$.

$$\boxed{\text{Réponse C}}$$

> [!METHODE]
> Deux points distincts suffisent pour identifier une droite. Pour $f(x) = ax + b$, on peut prendre $(0\,;\,b)$ et $(1\,;\,a+b)$.

### Q2
> [!INDICATION]
> L'image de 1 par $f$ est $f(1)$ : remplacer $x$ par 1 dans l'expression de $f(x)$.

#### Solution
$$f(1) = 3 \times 1 + 4$$

$$f(1) = 7$$

$$\boxed{\text{Réponse C}}$$

> [!PIEGE]
> Ne pas confondre image de 1 ($f(1)$) et antécédent de 1 (solution de $f(x) = 1$). Ici on demande l'image.

### Q3
> [!INDICATION]
> Chacune des 52 cartes a la même chance d'être tirée. Combien de cartes sont des trèfles ?

> [!INDICATION]
> Simplifier la fraction obtenue.

#### Solution
$$P(\text{tirer un trèfle}) = \frac{13}{52}$$

$$P(\text{tirer un trèfle}) = \frac{1}{4}$$

$$\boxed{\text{Réponse A}}$$

> [!PIEGE]
> $\frac{1}{13}$ serait la probabilité de tirer une carte précise parmi les 13 trèfles ; $\frac{1}{52}$ celle d'une carte précise du jeu. Ici on tire « un trèfle », parmi 13 favorables sur 52.

### Q4
> [!INDICATION]
> Le montant de la réduction de 20 % vaut 20 % de 3 000 F : calculer $\frac{20}{100} \times 3\,000$.

> [!INDICATION]
> Attention : la question demande le montant de la réduction, pas le prix après réduction.

#### Solution
$$\text{Réduction} = \frac{20}{100} \times 3\,000$$

$$\text{Réduction} = 0{,}20 \times 3\,000$$

$$\text{Réduction} = 600$$

$$\boxed{\text{Réponse A : } 600 \text{ F}}$$

### Q5
> [!INDICATION]
> Résoudre $2x + 6 = 0$ en isolant $x$ : soustraire 6 des deux côtés, puis diviser par 2.

#### Solution
$$2x + 6 = 0$$

$$2x = -6$$

$$x = -3$$

$$\boxed{\text{Réponse A}}$$

> [!METHODE]
> Si $a \ne 0$, l'équation $ax + b = 0$ a pour solution $x = -b/a$. On peut aussi vérifier en remplaçant : $2 \times (-3) + 6 = 0$.

### Q6
> [!INDICATION]
> La vitesse moyenne est $v = \frac{d}{t}$ : distance 71 km, durée 2 h.

> [!INDICATION]
> Vérifier la cohérence des unités : des km et des h donnent des km/h.

#### Solution
$$v = \frac{d}{t} = \frac{71 \text{ km}}{2 \text{ h}}$$

$$v = 35{,}5 \text{ km/h}$$

$$\boxed{\text{Réponse C}}$$

> [!PIEGE]
> On obtient $142$ en multipliant $71$ par $2$ au lieu de diviser. Répondre $71$ km/h reviendrait à compter une seule heure de trajet.

## Exercice 2 — Circuit de course à pied (20 points)

**Rappel de cours.** Théorème de Pythagore : dans un triangle rectangle, le carré de l'hypoténuse (côté opposé à l'angle droit, le plus grand côté) égale la somme des carrés des deux autres côtés : $c^2 = a^2 + b^2$. Théorème de Thalès : si les droites (BE) et (CD) se coupent en A et si (BC) et (DE) sont parallèles, alors $\frac{AE}{AB} = \frac{AD}{AC} = \frac{DE}{BC}$. Longueur d'un parcours polygonal = somme des longueurs de ses côtés.

Données de l'exercice : AE = 6 m, AB = 10 m, BC = 24 m, AD = 15,6 m ; (DC) et (BE) sécantes en A ; (BC) // (DE) ; ABC rectangle en B.

### Q1
> [!INDICATION]
> ABC est rectangle en B : quel côté est l'hypoténuse ? Appliquer alors le théorème de Pythagore.

#### Solution
Dans le triangle ABC rectangle en B, l'hypoténuse est [AC] :

$$AC^2 = AB^2 + BC^2$$

$$AC^2 = 10^2 + 24^2$$

$$AC^2 = 100 + 576$$

$$AC^2 = 676$$

$$AC = 26$$

$$\boxed{AC = 26 \text{ m}}$$

> [!METHODE]
> Pythagore s'écrit toujours « carré de l'hypoténuse = somme des carrés des deux autres côtés ». Ici, [AC] est l'hypoténuse. Il serait donc faux d'écrire $AC^2 = AB^2 - BC^2$.

### Q2
> [!INDICATION]
> Les droites (DC) et (BE) se coupent en A et (BC) // (DE) : reconnaître la configuration de Thalès et écrire la proportion correspondante.

> [!INDICATION]
> Pour juger la méthode n°2, se demander quel côté du triangle ADE est l'hypoténuse (ADE est-il rectangle, et en quel point ?).

> [!INDICATION]
> Calculer DE avec la bonne proportion : $\frac{AE}{AB} = \frac{DE}{BC}$.

#### Solution
La méthode correcte est la **méthode n°1** : configuration de Thalès, donc

$$\frac{AE}{AB} = \frac{AD}{AC} = \frac{DE}{BC}$$

d'où

$$\frac{6}{10} = \frac{DE}{24}$$

$$DE = 24 \times \frac{6}{10}$$

$$DE = 14{,}4$$

La méthode n°2 est fausse : dans le triangle ADE, rectangle en E (car (DE) // (BC) et (BC) ⊥ (AB), donc (DE) ⊥ (AE)), c'est [AD] l'hypoténuse, pas [DE] ; le calcul proposé $DE^2 = AD^2 + AE^2$ inverse les rôles et donnerait $DE \approx 16{,}7$ m, incompatible avec Thalès. On a en réalité $DE^2 = AD^2 - AE^2$.

$$\boxed{\text{Méthode n°1 ; } DE = 14{,}4 \text{ m}}$$

Cohérence : $AD^2 = 15{,}6^2 = 243{,}36$ et $AE^2 + DE^2 = 6^2 + 14{,}4^2 = 36 + 207{,}36 = 243{,}36$.

> [!PIEGE]
> Dans un triangle rectangle, l'hypoténuse est le côté **opposé à l'angle droit** — toujours le plus grand. Ici dans ADE rectangle en E, c'est [AD].

### Q3
> [!INDICATION]
> Le parcours EBCDE est le polygone E → B → C → D → E : sa longueur est EB + BC + CD + DE.

> [!INDICATION]
> A appartient à [EB] et à [CD] : exprimer EB et CD avec EA, AB, CA, AD. Utiliser Q1 (AC) et Q2 (DE).

#### Solution
$$
\begin{aligned}
EB &= EA + AB \\
   &= 6 + 10 \\
   &= 16 \text{ m}
\end{aligned}
$$

$$
\begin{aligned}
CD &= CA + AD \\
   &= 26 + 15{,}6 \\
   &= 41{,}6 \text{ m}
\end{aligned}
$$

$$DE = 14{,}4 \text{ m} \quad \text{(Q2)}$$

$$EB + BC + CD + DE = 16 + 24 + 41{,}6 + 14{,}4$$

$$EB + BC + CD + DE = 96$$

$$\boxed{\text{La longueur du parcours EBCDE est } 96 \text{ m}}$$

> [!METHODE]
> Pour une longueur de parcours avec des points alignés intermédiaires : découper en segments dont on connaît les longueurs (ici grâce à A).

## Exercice 3 — Scores de surf (18 points)

**Rappel de cours.** Moyenne d'une série = somme des valeurs / effectif total. Pour arrondir une note au dixième, on regarde le chiffre des centièmes. S'il vaut au moins 5, on passe au dixième supérieur. Sinon, on conserve le chiffre des dixièmes. « Les deux meilleurs scores » d'une liste = les deux plus grandes valeurs de la liste.

### Q1
> [!INDICATION]
> Repérer la plus grande note et la plus petite note parmi les cinq : ce sont celles qu'on élimine.

> [!INDICATION]
> Calculer la moyenne des trois notes restantes, puis l'arrondir au dixième.

#### Solution
Notes : 6,7 ; 5,4 ; 7,5 ; 8,2 ; 7,7. On élimine 8,2 (max) et 5,4 (min) ; il reste 6,7 ; 7,5 ; 7,7 :

$$\text{score} = \frac{6{,}7 + 7{,}5 + 7{,}7}{3}$$

$$\text{score} = \frac{21{,}9}{3}$$

$$\text{score} = 7{,}3$$

$$\boxed{\text{Score de la 4e vague : } 7{,}3}$$

> [!PIEGE]
> Ne pas faire la moyenne des cinq notes (ce serait $\frac{35{,}5}{5} = 7{,}1$) : l'énoncé élimine toujours la plus grande et la plus petite note.

### Q2.1
> [!INDICATION]
> Ranger les cinq scores de la surfeuse 1 par ordre décroissant : les deux premiers sont les « deux meilleurs ».

> [!INDICATION]
> Le résultat est la somme de ces deux meilleurs scores.

#### Solution
Scores : 6,8 ; 8,5 ; 8,8 ; 6,7 ; 7,4. Les deux meilleurs sont 8,8 et 8,5 :

$$8{,}8 + 8{,}5 = 17{,}3$$

$$\boxed{\text{Résultat de la surfeuse 1 : } 17{,}3}$$

### Q2.2
> [!INDICATION]
> Comparer le résultat de la surfeuse 1 (Q2.1) à celui de la surfeuse 2 (14,6) : le plus grand résultat désigne la gagnante.

#### Solution
$$17{,}3 > 14{,}6$$

$$\boxed{\text{La surfeuse 1 a remporté la finale}}$$

## Exercice 4 — Le surfboard de Mathis (26 points)

**Rappel de cours.** Conversions données par l'énoncé : 1 pied = 30,5 cm ; 1 pouce = 2,5 cm. Une longueur de « n pieds et p pouces » vaut $n \times 30{,}5 + p \times 2{,}5$ cm (exemple de l'énoncé : 3 pieds et 5 pouces = 104 cm). Conversion volume : 1 L = 1 000 cm³. Tableau à double entrée : on lit la valeur à l'intersection de la ligne (masse) et de la colonne (niveau).

### Q1
> [!INDICATION]
> Lire sur le schéma les deux cotes exprimées en pieds et pouces (la largeur en pouces, la longueur en pieds et pouces).

#### Solution
$$\boxed{\text{Longueur } = 5 \text{ pieds et } 11 \text{ pouces}}$$

$$\boxed{\text{Largeur } = 19 \text{ pouces}}$$

### Q2
> [!INDICATION]
> Lire sur le schéma l'épaisseur, déjà convertie en cm.

#### Solution
$$\boxed{\text{Épaisseur } = 6{,}5 \text{ cm}}$$

### Q3
> [!INDICATION]
> La largeur est 19 pouces ; convertir en cm avec 1 pouce = 2,5 cm.

#### Solution
$$\text{Largeur} = 19 \times 2{,}5$$

$$\text{Largeur} = 47{,}5$$

$$\boxed{\text{Largeur du surfboard } = 47{,}5 \text{ cm}}$$

### Q4
> [!INDICATION]
> La longueur est 5 pieds et 11 pouces : appliquer la formule de conversion $n \times 30{,}5 + p \times 2{,}5$ avec $n = 5$ et $p = 11$ (les pouces se convertissent avec 2,5, pas avec 30,5).

#### Solution
$$\text{Longueur} = 5 \times 30{,}5 + 11 \times 2{,}5$$

$$\text{Longueur} = 152{,}5 + 27{,}5$$

$$\text{Longueur} = 180$$

$$\boxed{\text{Longueur du surfboard } = 180 \text{ cm}}$$

> [!PIEGE]
> Erreur classique : calculer $5 \times 30{,}5 + 11 \times 30{,}5$ (tout en pieds) ou oublier que 11 pouces = 27,5 cm. Un pouce vaut 2,5 cm, un pied 30,5 cm.

### Q5
> [!INDICATION]
> Le volume vaut 4 523 × épaisseur ; l'épaisseur a été lue en Q2 (6,5 cm). Multiplier.

#### Solution
$$V = 4\,523 \times 6{,}5$$

$$V = 29\,399{,}5$$

$$\boxed{V = 29\,399{,}5 \text{ cm}^3}$$

### Q6
> [!INDICATION]
> Convertir des cm³ en L avec 1 L = 1 000 cm³ (diviser par 1 000), puis arrondir au dixième.

#### Solution
$$V = \frac{29\,399{,}5}{1\,000} \text{ L}$$

$$V = 29{,}3995 \text{ L}$$

Valeur arrondie au dixième :

$$\boxed{V \approx 29{,}4 \text{ L}}$$

> [!PIEGE]
> Dans 29,3995, le chiffre des centièmes est 9. Le chiffre des dixièmes passe donc de 3 à 4. On écrit 29,4 L au dixième.

### Q7
> [!INDICATION]
> Mathis pèse 70 kg et est de niveau intermédiaire : lire dans le tableau la case à l'intersection de la ligne « 70 » et de la colonne « Intermédiaire ».

> [!INDICATION]
> Comparer ce volume conseillé au volume du surfboard de Mathis, calculé en Q6.

#### Solution
Dans le tableau, pour 70 kg et le niveau Intermédiaire, le volume conseillé est 29,40 L. L'énoncé donne 29,40 L pour le surfboard de Mathis. C'est la même valeur que 29,4 L, l'arrondi au dixième obtenu en Q6.

$$\boxed{\text{Oui, le surfboard est adapté à Mathis (70 kg, intermédiaire : } 29{,}40 \text{ L)}}$$

> [!METHODE]
> Lecture d'un tableau à double entrée : la valeur cherchée est à l'intersection de la ligne et de la colonne indiquées, jamais la somme de deux cases.

## Exercice 5 — Motifs géométriques en Scratch (18 points)

**Rappel de cours.** Dans Scratch, « avancer de x pas » déplace le lutin de $x$ pas et trace un segment si le stylo est en position d'écriture. « Tourner de $a$ degrés » change sa direction. Pour tracer un polygone régulier à $n$ côtés, le lutin tourne du même angle à chaque sommet, soit $\frac{360^\circ}{n}$ pour un tour complet. « Répéter $n$ fois » exécute $n$ fois les instructions placées à l'intérieur de la boucle.

### Q1
> [!INDICATION]
> Repérer dans quel bloc se trouvent les pointillés. Quelle action le lutin effectue-t-il à chaque passage dans la boucle ?

> [!INDICATION]
> Combien de côtés le lutin trace-t-il en avançant de 100 pas ? Combien en faut-il pour fermer le triangle ?

#### Solution
Les pointillés se trouvent dans le bloc « répéter … fois ». À chaque passage, le lutin trace un côté de 100 pas et tourne de $120^\circ$. Il faut donc **trois passages** pour tracer les trois côtés du triangle.

Les trois côtés sont de même longueur et chaque angle intérieur mesure $180^\circ - 120^\circ = 60^\circ$. Le triangle est donc équilatéral. Le lutin retrouve sa direction initiale car $3 \times 120^\circ = 360^\circ$.

$$\boxed{\text{Répéter } 3 \text{ fois}}$$

> [!PIEGE]
> Le nombre 120 est déjà inscrit dans le bloc « tourner ». La case à compléter indique combien de fois le lutin doit exécuter les deux instructions.

### Q2
> [!INDICATION]
> Les trois programmes tracent chacun deux triangles identiques. Comparer les instructions placées entre les deux boucles.

> [!INDICATION]
> Comparer le déplacement entre les deux tracés à la longueur d'une base. Regarder aussi si le stylo est levé pendant ce déplacement.

#### Solution
Après le premier triangle, le lutin retrouve son point de départ et sa direction initiale. La base mesure 100 pas.

- **Motif 1 → programme 3**. Le lutin relève le stylo et avance de 140 pas. Les deux triangles sont séparés par un espace de 40 pas.
- **Motif 2 → programme 1**. Le lutin avance de 100 pas sur la base déjà tracée. Les deux triangles ont un sommet commun.
- **Motif 3 → programme 2**. Le lutin avance de 40 pas sur la base. Les deux bases se superposent sur 60 pas.

### Q3
> [!INDICATION]
> Le motif de Mathis comporte cinq triangles : chercher le programme qui répète **cinq fois** le tracé d'un triangle (boucle « répéter 5 fois » ou cinq blocs identiques).

> [!INDICATION]
> Repérer l'instruction qui décale le lutin vers le triangle suivant. Doit-elle s'exécuter après chaque côté ou après chaque triangle ?

#### Solution
Le **programme 2** convient. La boucle intérieure trace un triangle en trois répétitions. Le lutin avance ensuite de 100 pas sur la base qu'il vient de tracer. La boucle extérieure répète ces deux actions cinq fois, ce qui donne cinq triangles qui se touchent par leurs sommets.

Dans le programme 1, l'avance supplémentaire se trouve à l'intérieur de la boucle qui se répète trois fois. Le programme 3 trace un seul triangle, puis fait avancer le lutin cinq fois en ligne droite.

> [!METHODE]
> Dans des boucles imbriquées, suivre d'abord une exécution de la boucle intérieure, puis repérer les instructions qui restent dans la boucle extérieure.

## Bilan

**Méthodes à retenir** :

- **Fonctions** : l'image de $x_0$ est $f(x_0)$ ; la courbe d'une fonction affine $f(x) = ax + b$ est une droite de pente $a$ passant par $(0\,;\,b)$ et $(1\,;\,a+b)$ (Q1–Q2).
- **Probabilité et pourcentage** — En cas d'équiprobabilité, $P = \frac{\text{nombre d'issues favorables}}{\text{nombre total d'issues}}$. Pour calculer $t\,\%$ de $N$, on effectue $N \times \frac{t}{100}$. On distingue montant de la réduction et prix après réduction (Q3–Q4).
- **Équation et vitesse** : isoler l'inconnue ($2x + 6 = 0 \Rightarrow x = -3$) ; $v = \frac{d}{t}$ avec des unités cohérentes (Q5–Q6).
- **Géométrie** : Pythagore — carré de l'hypoténuse = somme des carrés des deux autres côtés (AC = 26 m) ; Thalès — avec (BC) // (DE) et les sécantes en A, $\frac{AE}{AB} = \frac{AD}{AC} = \frac{DE}{BC}$, donc DE = 14,4 m ; parcours = somme des côtés (96 m). Toujours vérifier quel côté est l'hypoténuse (Q1–Q3 de l'exercice 2).
- **Statistiques** : moyenne = somme / effectif, ici après élimination du min et du max, arrondie au dixième (7,3) ; résultat = somme des deux plus grandes valeurs (17,3 > 14,6) (exercice 3).
- **Conversions** : 1 pied = 30,5 cm, 1 pouce = 2,5 cm → « n pieds et p pouces » = $n \times 30{,}5 + p \times 2{,}5$ cm ; 1 L = 1 000 cm³ ; lecture d'un tableau à double entrée (exercice 4).
- **Scratch** — Pour tracer un polygone régulier à $n$ côtés, le lutin tourne de $\frac{360^\circ}{n}$ à chaque sommet. Ici, trois répétitions avec une rotation de $120^\circ$ tracent un triangle équilatéral. Pour en aligner plusieurs, il faut aussi décaler le lutin entre les tracés (exercice 5).

**Pré-requis à revoir** : fonctions affines (image, représentation graphique), probabilité et pourcentages, équations du premier degré, vitesse moyenne, Pythagore, Thalès, moyenne et arrondis, conversions d'unités, lecture de tableaux, bases de Scratch (avancer, tourner, répéter).

**Questions classiques transposables à d'autres sujets** : image d'une fonction affine et identification de sa droite (exercice 1, Q1–Q2) ; probabilité dans un jeu de cartes (Q3) ; montant d'une réduction en pourcentage (Q4) ; vitesse moyenne (Q6) ; Pythagore + Thalès dans une configuration de parallèles (exercice 2) ; moyenne élaguée et somme des deux meilleurs scores (exercice 3) ; conversion pieds/pouces et volume en litres (exercice 4) ; angle de rotation Scratch d'un polygone régulier (exercice 5).
