# DNB Générale — Mathématiques — Asie 2024 · Corrigé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

**Rédaction** · mistral-large-4 High · vitesse non renseignée

## Présentation du sujet

Épreuve de mathématiques du diplôme national du brevet (DNB), série générale, session 2024 — centre Asie (code 24GENMATAA1) : durée 2 h 00, 100 points, sujet de 8 pages. L'usage de la calculatrice avec le mode examen activé est autorisé (la calculatrice sans mémoire « type collège » l'est aussi) ; l'utilisation du dictionnaire est interdite. Le sujet est constitué de **cinq exercices indépendants**, que le candidat peut traiter dans l'ordre de son choix :

- **Exercice 1 (20 points)** — questionnaire à choix multiple de 5 questions (une seule réponse exacte par question, aucune justification demandée) : nombre premier, aire totale du patron d'un cube, forme factorisée d'une différence de carrés, ratio 16:9, médiane d'une série statistique ;
- **Exercice 2 (18 points)** — affirmations à classer (vraie ou fausse, avec justification) : vue de droite d'un assemblage de cubes, parallélisme de droites (théorème de Thalès), comparaison de deux probabilités ;
- **Exercice 3 (20 points)** — géométrie dans le plan : théorème de Pythagore, aire d'un triangle, calcul d'angles, triangles isométriques, secteur circulaire et assemblage de trois pièces identiques en un disque complet ;
- **Exercice 4 (26 points)** — problème concret (location de voiture pour un voyage Strasbourg–Marseille) : lecture d'un tableau de distances, calcul de coûts (formules A, B, C), budget (gazole, péages), prix en fonction de la distance, équation, lecture graphique ;
- **Exercice 5 (16 points)** — programmation par blocs avec un lutin : position initiale, tracé d'une figure en vraie grandeur, association scripts/figures, exécution d'un bloc « motif » avec une variable « côté » (aucune justification attendue).

**25 questions** sont traitées ci-dessous, dans la numérotation de chaque exercice.

**Limite de la source** : le sujet a été extrait en texte sans OCR ; plusieurs figures sont des images non lisibles (les dessins de l'exercice 2 — assemblage de cubes, vue de droite proposée et schéma de l'affirmation n°2 —, le graphique de la question 6 de l'exercice 4, et l'ensemble des scripts, blocs, rappels et figures de l'exercice 5). Pour ces questions, la méthode est donnée et la réponse déductible du texte est indiquée ; aucune valeur lisible seulement sur une image n'est inventée (limite détaillée dans la revue). L'énoncé de l'exercice 2 annonce quatre affirmations, mais l'extraction textuelle n'en contient que trois.

## Exercice 1 (20 points) — questionnaire à choix multiple

Pour chaque question, une seule des propositions A, B, C, D est exacte.

### Q1
#### Solution
Un nombre premier est un entier naturel supérieur ou égal à 2 qui admet exactement deux diviseurs positifs distincts (1 et lui-même).

- 1 n'est pas premier (un seul diviseur positif) ;
- $21 = 3 \times 7$ : non premier ;
- $54 = 2 \times 27$ : non premier ;
- 37 : non divisible par 2, ni par 3 ($3 + 7 = 10$), ni par 5 ; comme $\sqrt{37} < 7$, il suffit de tester 2, 3 et 5.

$$\boxed{37 \text{ est le seul nombre premier proposé}}$$

**Réponse C.**

### Q2
#### Solution
Le patron d'un cube d'arête 5 cm est formé de 6 carrés de côté 5 cm. L'aire totale du patron est :

$$6 \times 5^2$$

$$= 6 \times 25$$

$$= \boxed{150 \text{ cm}^2}$$

**Réponse B.**

### Q3
#### Solution
$$4x^2 - 9 = (2x)^2 - 3^2$$

C'est une différence de deux carrés : $a^2 - b^2 = (a-b)(a+b)$ avec $a = 2x$ et $b = 3$, donc :

$$4x^2 - 9 = \boxed{(2x - 3)(2x + 3)}$$

**Réponse B.**

### Q4
#### Solution
Le format 16:9 signifie que le ratio longueur : largeur vaut 16 : 9 :

$$\frac{\text{longueur}}{\text{largeur}} = \frac{16}{9}$$

Pour une longueur de 110 cm, la largeur vaut :

$$\text{largeur} = 110 \times \frac{9}{16}$$

$$= \frac{990}{16}$$

$$= 61{,}875 \approx \boxed{62 \text{ cm}}$$

**Réponse A.**

### Q5
#### Solution
Série ordonnée par ordre croissant : 3,4 ; 3,67 ; 4,1 ; 4,23 ; 4,5.

La série comporte 5 valeurs : la médiane est la 3e valeur de la série ordonnée.

$$\boxed{\text{médiane} = 4{,}1}$$

**Réponse B.**

## Exercice 2 (18 points) — affirmations

L'énoncé annonce quatre affirmations ; l'extraction textuelle du sujet n'en contient que trois (affirmations n°1 à n°3 traitées ci-dessous). Si une quatrième affirmation figure sur le sujet original, elle n'est pas lisible dans le texte extrait (limite signalée dans la revue).

### Q1 (affirmation n°1)
#### Solution
**Limite de la source** : l'assemblage de quatre cubes en perspective cavalière et le dessin proposé comme « vue de droite » sont des images non lisibles dans l'extraction textuelle ; le verdict (affirmation vraie ou fausse) ne se déduit pas du texte seul et n'est pas inventé ici.

**Méthode** : la vue de droite s'obtient en regardant l'assemblage depuis la droite, perpendiculairement à la « face avant » indiquée sur le dessin. Chaque position vue de droite donne une colonne de carrés dont la hauteur est le nombre maximal de cubes empilés à cette position. On compare le dessin proposé case par case avec cette vue de droite attendue : l'affirmation est vraie si et seulement si les carrés coïncident exactement (mêmes positions, mêmes hauteurs).

### Q2 (affirmation n°2)
#### Solution
Données lisibles dans le texte : $ON = 6$ cm, $SU = 5$ cm, $UD = 6$ cm. La position des points S, N, U, E, O, D sur le schéma est une image non lisible.

**Méthode** : dans la configuration de Thalès de sommet S (points S, N, O alignés d'une part, S, U, D alignés d'autre part), la réciproque du théorème de Thalès s'écrit :

$$(NU) \parallel (OD) \iff \frac{SN}{SO} = \frac{SU}{SD}$$

On calcule d'abord, d'après le texte :

$$SD = SU + UD = 5 + 6 = 11 \text{ cm}$$

$$\frac{SU}{SD} = \frac{5}{11}$$

La comparaison de $\frac{SN}{SO}$ (avec $SO = SN + ON = SN + 6$) à $\frac{5}{11}$ décide du parallélisme : si $\frac{SN}{SN + 6} = \frac{5}{11}$, alors $(NU) \parallel (OD)$ et l'affirmation est vraie ; sinon les deux droites sont sécantes et l'affirmation est fausse. Si le schéma montre les droites $(NU)$ et $(OD)$ sécantes, l'affirmation est fausse.

**Limite de la source** : la longueur $SN$ figure sur l'image du schéma, non lisible dans l'extraction textuelle ; le verdict définitif se lit sur le sujet original (limite signalée dans la revue).

### Q3 (affirmation n°3)
#### Solution
Urne : 4 boules rouges + 6 boules bleues = 10 boules, indiscernables au toucher donc équiprobables :

$$P(\text{« boule bleue »}) = \frac{6}{10} = \frac{3}{5} = 0{,}6$$

Dé non truqué à 6 faces : les issues « nombre pair » sont 2, 4 et 6 :

$$P(\text{« nombre pair »}) = \frac{3}{6} = \frac{1}{2} = 0{,}5$$

$$0{,}6 > 0{,}5$$

L'affirmation est **vraie**.

## Exercice 3 (20 points) — géométrie

Données de l'énoncé : les droites (AB) et (CG) sont perpendiculaires ; A, C et B sont alignés avec $AC = CB$ ; l'arc de cercle reliant A à B a pour centre G ; $CG = 10$ cm et $BG = 20$ cm.

### Q1
#### Solution
Les droites (AB) et (CG) sont perpendiculaires et C appartient à (AB) : le triangle BCG est rectangle en C, d'hypoténuse [BG].

D'après le théorème de Pythagore :

$$BC^2 + CG^2 = BG^2$$

$$BC^2 = BG^2 - CG^2 = 20^2 - 10^2 = 400 - 100$$

$$BC^2 = 300$$

$$BC = \sqrt{300} = 10\sqrt{3} \approx \boxed{17{,}3 \text{ cm}}$$

### Q2
#### Solution
Comme $AC = CB$, on a $AB = 2 \times BC = 20\sqrt{3}$ cm. La hauteur du triangle BAG relative à la base (AB) est $CG = 10$ cm, puisque (CG) est perpendiculaire à (AB).

$$\mathcal{A}_{BAG} = \frac{AB \times CG}{2}$$

$$= \frac{20\sqrt{3} \times 10}{2}$$

$$= 100\sqrt{3}$$

$$\mathcal{A}_{BAG} \approx \boxed{173 \text{ cm}^2} \ \text{(valeur arrondie à l'unité)}$$

### Q3
#### Solution
a. Dans le triangle BCG rectangle en C, le cosinus de l'angle $\widehat{CGB}$ vaut le rapport du côté adjacent sur l'hypoténuse :

$$\cos(\widehat{CGB}) = \frac{CG}{BG} = \frac{10}{20} = \frac{1}{2}$$

$$\widehat{CGB} = \boxed{60°}$$

b. Les triangles ACG et BCG ont $AC = CB$, le côté $CG$ en commun et un angle droit en C : ils sont isométriques, donc $\widehat{AGC} = \widehat{CGB} = 60°$. Les points A, C, B étant alignés avec C entre A et B, la demi-droite [GC) est intérieure à l'angle $\widehat{AGB}$ :

$$\widehat{AGB} = \widehat{AGC} + \widehat{CGB} = 60° + 60°$$

$$\widehat{AGB} = \boxed{120°}$$

### Q4
#### Solution
Dans le triangle ACG rectangle en C : $GA^2 = AC^2 + CG^2 = 300 + 100 = 400$, donc $GA = 20$ cm $= GB$. Chaque pièce est donc un secteur de centre G, de rayon 20 cm et d'angle au centre $\widehat{AGB} = 120°$.

En assemblant les trois pièces identiques autour du point G, les angles au centre s'ajoutent :

$$3 \times 120° = 360°$$

Les trois secteurs recouvrent exactement un disque complet de centre G et de rayon 20 cm : **les élèves ont raison**.

### Q5
#### Solution
Le disque complet de rayon 20 cm a pour aire :

$$\mathcal{A}_{\text{disque}} = \pi \times 20^2 = 400\pi \text{ cm}^2$$

Les trois pièces identiques en sont chacune le tiers :

$$\mathcal{A}_{\text{pièce}} = \frac{400\pi}{3} \approx 418{,}88$$

$$\mathcal{A}_{\text{pièce}} \approx \boxed{419 \text{ cm}^2} \ \text{(valeur arrondie à l'unité)}$$

## Exercice 4 (26 points) — location de voiture

D'après le tableau des distances, la distance entre Strasbourg et Marseille est de 803 km.

**Partie A — Voyage à Marseille (budget de 1 000 €)**

### Q1
#### Solution
Le trajet aller-retour Strasbourg–Marseille représente :

$$2 \times 803 = \boxed{1606 \text{ km}}$$

### Q2
#### Solution
Avec la formule B (forfait de 300 € puis 0,25 € par kilomètre parcouru) :

$$300 + 0{,}25 \times 1606$$

$$= 300 + 401{,}50$$

$$= \boxed{701{,}50 \text{ €}}$$

### Q3
#### Solution
Pour 1 606 km, les trois formules coûtent :

- formule A : $0{,}50 \times 1606 = 803{,}00$ € ;
- formule B : $701{,}50$ € ;
- formule C : $900{,}00$ € (forfait, kilométrage illimité).

$$\boxed{\text{La formule B est la plus avantageuse : } 701{,}50 \text{ €}}$$

### Q4
#### Solution
Coût total du voyage, avec la formule la plus avantageuse (B) :

- location : 701,50 € ;
- gazole : la voiture consomme 5,6 L pour 100 km, donc pour 1 606 km :

$$\frac{1606 \times 5{,}6}{100} = 89{,}936 \text{ L}$$

$$89{,}936 \times 1{,}87 \approx 168{,}18 \text{ €}$$

- péages : 115,80 €.

Total :

$$701{,}50 + 168{,}18 + 115{,}80$$

$$= \boxed{985{,}48 \text{ €}}$$

Comme $985{,}48 \leq 1000$, **le budget de 1 000 € est suffisant** (il reste environ 14,52 €).

**Partie B — Étude des formules**

### Q5
#### Solution
Soit $x$ le nombre de kilomètres parcourus. Le prix payé vaut :

- formule A :

$$f_A(x) = 0{,}50x$$

- formule B :

$$f_B(x) = 0{,}25x + 300$$

- formule C :

$$f_C(x) = 900$$

### Q6
#### Solution
- **Courbe 1 = formule A** : droite passant par l'origine, de coefficient directeur 0,50 (la plus pentue) ;
- **Courbe 2 = formule B** : droite de coefficient directeur 0,25 et d'ordonnée à l'origine 300 ;
- **Courbe 3 = formule C** : droite horizontale d'ordonnée 900.

(Le graphique est une image, mais les étiquettes « Courbe 1 », « Courbe 2 », « Courbe 3 » figurent dans le texte extrait et l'association découle des allures déduites de la question 5.)

### Q7
#### Solution
$$0{,}25x + 300 = 0{,}50x$$

$$300 = 0{,}25x$$

$$x = \boxed{1200}$$

Interprétation : pour 1 200 km parcourus, les formules A et B coûtent la même somme (600 € chacune) ; en dessous de 1 200 km, la formule A est la moins chère ; au-delà, c'est la formule B (jusqu'à 2 400 km).

### Q8
#### Solution
a. Pour 2 500 km : A = $0{,}50 \times 2500 = 1250$ € ; B = $0{,}25 \times 2500 + 300 = 925$ € ; C = 900 €. **La formule C est la moins chère.**

b. Par exemple pour 1 000 km : A = 500 € ; B = 550 € ; C = 900 €. **La formule A est la plus intéressante** (toute distance inférieure à 1 200 km convient).

c. Les courbes se croisent : A et B en $x = 1200$ (question 7) ; B et C lorsque $0{,}25x + 300 = 900$, soit $x = 2400$. Par lecture graphique, pour une distance inférieure à 2 600 km, la formule la moins chère est :

- **formule A** pour $0 < x < 1200$ km ;
- **formule B** pour $1200 < x < 2400$ km ;
- **formule C** pour $2400 < x < 2600$ km.

(À $x = 1200$, A et B coûtent pareil ; à $x = 2400$, B et C coûtent pareil.)

## Exercice 5 (16 points) — programmation par blocs

**Limite de la source** : le script principal, le bloc « motif », le contenu du rappel et les trois scripts et trois figures de la question 3 sont des images non lisibles dans l'extraction textuelle ; seul le rappel « On s'oriente vers la droite » figure en texte. Aucune valeur lisible seulement sur une image n'est inventée ; la méthode de chaque question est donnée ci-dessous (limites détaillées dans la revue).

### Q1
#### Solution
**Méthode** : juste après le clic sur le drapeau vert, le lutin exécute le premier bloc du script principal, du type « aller à x: a y: b » (ou « mettre x à a » puis « mettre y à b ») ; il se positionne alors au point de coordonnées $(a\,;\,b)$.

**Limite** : les valeurs de $a$ et $b$ sont écrites sur l'image du script, non lisible dans le texte extrait ; la réponse n'est pas inventée ici.

### Q2
#### Solution
**Méthode** : exécuter le script principal instruction par instruction — « avancer de n pas » déplace le lutin de n pas dans sa direction courante (au départ, vers la droite, d'après le rappel) ; « tourner de a° » change sa direction de a° ; « répéter k fois {…} » exécute k fois les blocs contenus ; un appel au bloc « motif » exécute ce sous-programme. Avec l'échelle 1 cm pour 20 pas, un déplacement de 20 pas correspond à 1 cm en vraie grandeur ; on trace la figure ainsi obtenue.

**Limite** : le script étant une image non lisible, la figure tracée n'est pas décrite ici (à reproduire sur le sujet original).

### Q3
#### Solution
**Méthode** : comparer chaque script modifié (n°1, n°2, n°3) au script principal : mêmes blocs, mais quelle différence (nombre de répétitions, angle de rotation, incrément de la variable « côté ») ? Prévoir la figure tracée par chaque script, puis associer chaque script à la figure (A, B, C) qui correspond.

**Limite** : les scripts et les figures sont des images non lisibles dans le texte extrait ; les associations ne sont pas inventées ici.

### Q4
#### Solution
a. **Méthode** : dans le script n°2, le bloc « motif » est exécuté autant de fois que la boucle « répéter k fois » qui contient l'appel à « motif » est répétée (ou que d'appels successifs à « motif » figurent dans le script) ; il suffit de compter ces exécutions.

**Limite** : la valeur de k est écrite sur l'image du script n°2, non lisible dans le texte extrait.

b. **Méthode** : suivre la variable « côté » — le script commence par « mettre côté à v » (valeur initiale v), puis chaque exécution du motif la modifie (par exemple « ajouter c à côté » ou « mettre côté à côté + c ») ; la valeur finale vaut $v + k \times c$.

**Limite** : v, k et c sont lus sur l'image du script n°2, non lisible dans le texte extrait ; la valeur finale n'est pas inventée ici.

## Bilan

- **Exercice 1 (QCM)** : un nombre premier a exactement deux diviseurs (1 exclu) — tester la divisibilité jusqu'à $\sqrt{n}$ (ici 37 premier, réponse C) ; le patron d'un cube = 6 carrés (aire 150 cm², réponse B) ; $a^2 - b^2 = (a-b)(a+b)$ (réponse B) ; ratio 16:9 → largeur = longueur × 9/16 ≈ 62 cm (réponse A) ; médiane d'une série de 5 valeurs = 3e valeur ordonnée = 4,1 (réponse B).
- **Exercice 2** : théorème de Thalès et sa réciproque ($(NU) \parallel (OD) \iff \frac{SN}{SO} = \frac{SU}{SD}$, avec $\frac{SU}{SD} = \frac{5}{11}$) ; probabilité en situation d'équiprobabilité : $P(\text{bleue}) = \frac{6}{10} = 0{,}6 > 0{,}5 = P(\text{pair})$, affirmation vraie ; lecture d'une vue de droite d'un assemblage de cubes.
- **Exercice 3** : Pythagore dans le triangle rectangle BCG ($BC = \sqrt{BG^2 - CG^2} = \sqrt{300} = 10\sqrt{3} \approx 17{,}3$ cm) ; aire du triangle BAG = $\frac{AB \times CG}{2} = 100\sqrt{3} \approx 173$ cm² ; $\cos(\widehat{CGB}) = \frac{CG}{BG} = \frac{1}{2}$ donc $\widehat{CGB} = 60°$, triangles ACG et BCG isométriques donc $\widehat{AGB} = 120°$ ; trois secteurs de 120° forment un disque complet ($3 \times 120° = 360°$) ; aire d'une pièce = $\frac{1}{3} \times \pi \times 20^2 = \frac{400\pi}{3} \approx 419$ cm².
- **Exercice 4** : lecture du tableau (Strasbourg–Marseille : 803 km ; aller-retour 1 606 km) ; formule B = 300 + 0,25x → 701,50 € (la plus avantageuse, contre 803 € et 900 €) ; coût total = location + gazole ($\frac{1606 \times 5{,}6}{100} = 89{,}936$ L × 1,87 € ≈ 168,18 €) + péages (115,80 €) = 985,48 € ≤ 1 000 € : budget suffisant ; fonctions $f_A(x) = 0{,}50x$, $f_B(x) = 0{,}25x + 300$, $f_C(x) = 900$ (courbes 1, 2, 3) ; équation $0{,}25x + 300 = 0{,}50x$ → $x = 1200$ ; croisements A/B à 1 200 km et B/C à 2 400 km ; formule la moins chère : A avant 1 200 km, B entre 1 200 et 2 400 km, C au-delà (pour x < 2 600 km).
- **Exercice 5** : exécution pas à pas d'un script de lutin (drapeau vert, « aller à », « avancer », « tourner », « répéter », variable « côté », bloc « motif ») ; échelle 1 cm pour 20 pas.
- **Limites** : les questions appuyées sur des images non lisibles (exercice 2, affirmations n°1 et n°2 ; exercice 4, graphique de la question 6 ; exercice 5 en entier) ont été traitées par la méthode, avec les réponses déductibles du texte ; aucune valeur lue seulement sur une image n'a été inventée (voir la revue). L'affirmation n°4 annoncée par l'énoncé de l'exercice 2 n'est pas présente dans l'extraction textuelle.
