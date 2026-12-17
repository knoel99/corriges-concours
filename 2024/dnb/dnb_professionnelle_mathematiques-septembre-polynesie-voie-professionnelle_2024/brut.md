# DNB Professionnelle — Mathématiques (septembre) — Polynésie voie professionnelle 2024 · Corrigé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | mistral-large-4 | high · vitesse non renseignée | non renseignée | — |
| Révision | GPT-6.3 Astra | ultra · standard | 15/12/2026 | [voir le diff](https://github.com/knoel99/corriges-concours/commit/ed4b1e99c89d439d17be6b0664e6ca2f4de889f0#diff-12080a6dfd3278cd68834a4288f1913a2d4d6ec9c84f739741d671f7f6493e03) |

## Présentation du sujet

Diplôme national du brevet (DNB), série professionnelle, épreuve de mathématiques, session de septembre 2024, Polynésie (code 24PROMATPO3). Durée 2 h 00, barème sur 100 points, sujet de 8 pages composé de **cinq exercices indépendants**, que le candidat peut traiter dans l'ordre de son choix. L'usage de la calculatrice avec mode examen actif est autorisé (calculatrice sans mémoire « type collège » également). Dans tout le sujet, le symbole F désigne le franc CFP. Thème général : le surf à Teahupo’o.

- **Exercice 1 (18 points)** — questionnaire à choix multiples de 6 questions (une seule réponse exacte, à recopier sans justifier) : représentation graphique et image d'une fonction affine, probabilité, pourcentage de réduction, équation du premier degré, vitesse moyenne.
- **Exercice 2 (20 points)** — géométrie dans le plan : théorème de Pythagore, théorème de Thalès, calcul de la longueur d'un parcours sportif.
- **Exercice 3 (18 points)** — statistiques : moyenne de notes après élimination des deux extrêmes, somme des deux meilleurs scores.
- **Exercice 4 (26 points)** — conversions d'unités (pieds, pouces, cm, litres), calcul d'un volume, lecture d'un tableau à double entrée.
- **Exercice 5 (18 points)** — programmation Scratch : tracé d'un triangle équilatéral, association de programmes à des motifs géométriques.

## Exercice 1 — Questionnaire à choix multiples (18 points)

### Q1
#### Solution
$f$ est la fonction affine définie par $f(x) = -3x - 4$. Sa représentation graphique est une **droite** :

- coefficient directeur $a = -3 < 0$ : la droite est **décroissante** ;
- ordonnée à l'origine $b = -4$ : la droite coupe l'axe des ordonnées au point $(0\,;\,-4)$ ;
- abscisse à l'origine : $f(x) = 0$ équivaut à $x = -\frac{4}{3}$, soit environ $-1{,}33$.

$$\boxed{\text{Réponse C}}$$

### Q2
#### Solution
L'image de 1 par $f$ est $f(1)$ :

$$f(1) = 3 \times 1 + 4$$

$$f(1) = 7$$

$$\boxed{\text{Réponse C}}$$

### Q3
#### Solution
Il y a 13 cartes trèfles dans un jeu de 52 cartes :

$$P(\text{tirer un trèfle}) = \frac{13}{52}$$

$$P(\text{tirer un trèfle}) = \frac{1}{4}$$

$$\boxed{\text{Réponse A}}$$

### Q4
#### Solution
Le montant de la réduction de 20 % sur 3 000 F est :

$$\text{Réduction} = \frac{20}{100} \times 3\,000$$

$$\text{Réduction} = 0{,}20 \times 3\,000$$

$$\text{Réduction} = 600$$

$$\boxed{\text{Réponse A : } 600 \text{ F}}$$

### Q5
#### Solution
$$2x + 6 = 0$$

$$2x = -6$$

$$x = -3$$

$$\boxed{\text{Réponse A}}$$

### Q6
#### Solution
La vitesse moyenne est le quotient de la distance par la durée :

$$v = \frac{d}{t} = \frac{71 \text{ km}}{2 \text{ h}}$$

$$v = 35{,}5 \text{ km/h}$$

$$\boxed{\text{Réponse C}}$$

## Exercice 2 — Circuit de course à pied (20 points)

Données : le départ se fait en E ; les droites (DC) et (BE) se coupent en A ; les droites (BC) et (DE) sont parallèles ; ABC est un triangle rectangle en B ; AE = 6 m, AB = 10 m, BC = 24 m et AD = 15,6 m.

### Q1
#### Solution
Le triangle ABC est rectangle en B, donc d'après le théorème de Pythagore, le carré de l'hypoténuse [AC] vaut la somme des carrés des deux autres côtés :

$$AC^2 = AB^2 + BC^2$$

$$AC^2 = 10^2 + 24^2$$

$$AC^2 = 100 + 576$$

$$AC^2 = 676$$

$$AC = 26$$

$$\boxed{AC = 26 \text{ m}}$$

### Q2
#### Solution
La méthode correcte est la **méthode n°1**.

Justification : les droites (DC) et (BE) se coupent en A et les droites (BC) et (DE) sont parallèles : on est dans la configuration du théorème de Thalès, qui donne :

$$\frac{AE}{AB} = \frac{AD}{AC} = \frac{DE}{BC}$$

La méthode n°2 est fausse : dans le triangle ADE, rectangle en E (car (DE) est parallèle à (BC) et (BC) est perpendiculaire à (AB), donc à (AE)), c'est le côté [AD] qui est l'hypoténuse, pas [DE] ; on aurait $DE^2 = AD^2 - AE^2$ et non $DE^2 = AD^2 + AE^2$.

Calcul de DE :

$$\frac{6}{10} = \frac{DE}{24}$$

$$DE = 24 \times \frac{6}{10}$$

$$DE = 14{,}4$$

$$\boxed{\text{Méthode n°1 ; } DE = 14{,}4 \text{ m}}$$

Cohérence : $AD^2 = 15{,}6^2 = 243{,}36$ et $AE^2 + DE^2 = 6^2 + 14{,}4^2 = 36 + 207{,}36 = 243{,}36$.

### Q3
#### Solution
Le parcours EBCDE a pour longueur EB + BC + CD + DE. Comme A appartient aux segments [EB] et [CD] :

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

## Exercice 3 — Scores de surf (18 points)

### Q1
#### Solution
Notes des cinq juges : 6,7 ; 5,4 ; 7,5 ; 8,2 ; 7,7. On élimine la plus grande note (8,2) et la plus petite (5,4) ; il reste 6,7 ; 7,5 et 7,7. Le score est la moyenne des trois notes restantes, arrondie au dixième :

$$\text{score} = \frac{6{,}7 + 7{,}5 + 7{,}7}{3}$$

$$\text{score} = \frac{21{,}9}{3}$$

$$\text{score} = 7{,}3$$

Le score de la 4e vague est bien 7,3 (ici la moyenne est exacte, l'arrondi au dixième ne change rien).

$$\boxed{\text{Score de la 4e vague : } 7{,}3}$$

### Q2.1
#### Solution
Scores de la surfeuse 1 : 6,8 ; 8,5 ; 8,8 ; 6,7 ; 7,4. Les deux meilleurs scores sont 8,8 et 8,5. Le résultat est leur somme :

$$8{,}8 + 8{,}5 = 17{,}3$$

$$\boxed{\text{Résultat de la surfeuse 1 : } 17{,}3}$$

### Q2.2
#### Solution
Résultat de la surfeuse 1 : 17,3 ; résultat de la surfeuse 2 : 14,6. Le plus grand résultat désigne la gagnante :

$$17{,}3 > 14{,}6$$

$$\boxed{\text{La surfeuse 1 a remporté la finale}}$$

## Exercice 4 — Le surfboard de Mathis (26 points)

### Q1
#### Solution
D'après le schéma du surfboard :

$$\boxed{\text{Longueur } = 5 \text{ pieds et } 11 \text{ pouces}}$$

$$\boxed{\text{Largeur } = 19 \text{ pouces}}$$

### Q2
#### Solution
D'après le schéma (2,6 pouces = 6,5 cm) :

$$\boxed{\text{Épaisseur } = 6{,}5 \text{ cm}}$$

### Q3
#### Solution
La largeur est de 19 pouces et 1 pouce = 2,5 cm :

$$\text{Largeur} = 19 \times 2{,}5$$

$$\text{Largeur} = 47{,}5$$

$$\boxed{\text{Largeur du surfboard } = 47{,}5 \text{ cm}}$$

### Q4
#### Solution
La longueur est de 5 pieds et 11 pouces, avec 1 pied = 30,5 cm et 1 pouce = 2,5 cm (exemple de calcul de l'énoncé : 3 pieds et 5 pouces = 3 × 30,5 + 5 × 2,5 = 104 cm) :

$$\text{Longueur} = 5 \times 30{,}5 + 11 \times 2{,}5$$

$$\text{Longueur} = 152{,}5 + 27{,}5$$

$$\text{Longueur} = 180$$

$$\boxed{\text{Longueur du surfboard } = 180 \text{ cm}}$$

### Q5
#### Solution
Le volume est donné par Volume = 4 523 × épaisseur, avec une épaisseur de 6,5 cm :

$$V = 4\,523 \times 6{,}5$$

$$V = 29\,399{,}5$$

$$\boxed{V = 29\,399{,}5 \text{ cm}^3}$$

### Q6
#### Solution
Avec 1 L = 1 000 cm³ :

$$V = \frac{29\,399{,}5}{1\,000} \text{ L}$$

$$V = 29{,}3995 \text{ L}$$

Valeur arrondie au dixième :

$$\boxed{V \approx 29{,}4 \text{ L}}$$

### Q7
#### Solution
Mathis pèse 70 kg et est de niveau intermédiaire. Dans le tableau, à l'intersection de la ligne « 70 kg » et de la colonne « Intermédiaire », le volume conseillé est 29,40 L. L'énoncé donne 29,40 L pour le surfboard de Mathis, ce qui correspond aux 29,4 L obtenus au dixième en Q6.

$$\boxed{\text{Oui, le surfboard est adapté à Mathis : } 70 \text{ kg, niveau intermédiaire} \Rightarrow 29{,}40 \text{ L}}$$

## Exercice 5 — Motifs géométriques en Scratch (18 points)

### Q1
#### Solution
Chaque répétition trace un côté de 100 pas, puis fait tourner le lutin de $120^\circ$. Il faut trois répétitions pour tracer les trois côtés de même longueur. À chaque sommet, l'angle intérieur vaut $180^\circ - 120^\circ = 60^\circ$.

$$\boxed{\text{Répéter } 3 \text{ fois}}$$

### Q2
#### Solution
Après le premier triangle, le lutin retrouve son point de départ et sa direction initiale. La base mesure 100 pas.

- **Motif 1 → programme 3**. Le lutin relève le stylo et avance de 140 pas. Les deux triangles sont séparés par un espace de 40 pas.
- **Motif 2 → programme 1**. Le lutin avance de 100 pas sur la base déjà tracée. Les deux triangles ont un sommet commun.
- **Motif 3 → programme 2**. Le lutin avance de 40 pas sur la base. Les deux bases se superposent sur 60 pas.

### Q3
#### Solution
Le **programme 2** convient. La boucle intérieure trace un triangle en trois répétitions. Le lutin avance ensuite de 100 pas sur la base qu'il vient de tracer. La boucle extérieure répète ces deux actions cinq fois, ce qui donne cinq triangles qui se touchent par leurs sommets.

## Bilan

- **Fonctions** — Pour calculer l'image d'un nombre, on remplace $x$ par ce nombre dans $f(x)$. La représentation graphique d'une fonction affine $f(x) = ax + b$ est une droite de coefficient directeur $a$ (décroissante si $a < 0$) et d'ordonnée à l'origine $b$.
- **Probabilité** — Si toutes les issues sont équiprobables, $P(\text{événement}) = \frac{\text{effectif favorable}}{\text{effectif total}}$ (ici $\frac{13}{52} = \frac{1}{4}$).
- **Pourcentage** : 20 % de 3 000 F = $\frac{20}{100} \times 3\,000 = 600$ F (montant de la réduction) ; le prix après réduction serait $3\,000 - 600 = 2\,400$ F (multiplier par 0,80).
- **Équation et vitesse** : $2x + 6 = 0 \Rightarrow x = -3$ ; vitesse moyenne $v = \frac{d}{t} = \frac{71}{2} = 35{,}5$ km/h.
- **Géométrie** : Pythagore dans ABC rectangle en B : $AC = \sqrt{AB^2 + BC^2} = \sqrt{676} = 26$ m ; Thalès avec (BC) // (DE) : $\frac{AE}{AB} = \frac{AD}{AC} = \frac{DE}{BC}$ donc $DE = 14{,}4$ m ; longueur du parcours EBCDE = 16 + 24 + 41,6 + 14,4 = 96 m.
- **Statistiques** : score d'une vague = moyenne des trois notes restantes après élimination du minimum et du maximum, arrondie au dixième (7,3) ; résultat final = somme des deux meilleurs scores (surfeuse 1 : 8,8 + 8,5 = 17,3 > 14,6, elle gagne).
- **Conversions et volume** : 1 pied = 30,5 cm, 1 pouce = 2,5 cm → largeur 19 × 2,5 = 47,5 cm, longueur 5 × 30,5 + 11 × 2,5 = 180 cm ; volume = 4 523 × 6,5 = 29 399,5 cm³ = 29,3995 L, soit 29,4 L au dixième ; lecture du tableau : 70 kg et niveau intermédiaire → 29,40 L, donc surfboard adapté.
- **Scratch** — Trois répétitions de « avancer de 100 pas » et « tourner de 120° » tracent un triangle équilatéral. Pour aligner cinq triangles comme dans le motif 2, on répète cinq fois le tracé suivi d'une avance de 100 pas sur la base.
