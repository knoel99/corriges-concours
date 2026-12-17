# DNB Générale — Mathématiques — Asie 2024 · Corrigé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | mistral-large-4 | high · vitesse non renseignée | non renseignée | — |
| Révision | GPT-6.3 Astra | ultra · standard | 15/12/2026 | [voir le diff](https://github.com/knoel99/corriges-concours/commit/46ece8d736ea3f79c8a7e238bf5ae1200a946d23#diff-4d880eea0a31b9b89d6ba6c92a7ad9e24f21f7f764976bb5c7212df58e710cfe) |

## Présentation du sujet

Épreuve de mathématiques du diplôme national du brevet (DNB), série générale, session 2024 — centre Asie (code 24GENMATAA1) : durée 2 h 00, 100 points, sujet de 8 pages. L'usage de la calculatrice avec le mode examen activé est autorisé (la calculatrice sans mémoire « type collège » l'est aussi) ; l'utilisation du dictionnaire est interdite. Le sujet est constitué de **cinq exercices indépendants**, que le candidat peut traiter dans l'ordre de son choix :

- **Exercice 1 (20 points)** — questionnaire à choix multiple de 5 questions (une seule réponse exacte par question, aucune justification demandée) : nombre premier, aire totale du patron d'un cube, forme factorisée d'une différence de carrés, ratio 16:9, médiane d'une série statistique ;
- **Exercice 2 (18 points)** — affirmations à classer (vraie ou fausse, avec justification) : vue de droite d'un assemblage de cubes, parallélisme de droites (théorème de Thalès), comparaison de deux probabilités ;
- **Exercice 3 (20 points)** — géométrie dans le plan : théorème de Pythagore, aire d'un triangle, calcul d'angles, triangles isométriques, secteur circulaire et assemblage de trois pièces identiques en un disque complet ;
- **Exercice 4 (26 points)** — problème concret (location de voiture pour un voyage Strasbourg–Marseille) : lecture d'un tableau de distances, calcul de coûts (formules A, B, C), budget (gazole, péages), prix en fonction de la distance, équation, lecture graphique ;
- **Exercice 5 (16 points)** — programmation par blocs avec un lutin : position initiale, tracé d'une figure en vraie grandeur, association scripts/figures, exécution d'un bloc « motif » avec une variable « côté » (aucune justification attendue).

**25 questions** sont traitées ci-dessous, dans la numérotation de chaque exercice.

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

Le sujet annonce quatre affirmations, mais la page 3 n'en présente que trois.

### Q1 (affirmation n°1)
#### Solution
L'affirmation est **fausse**. Vue de droite, la rangée avant montre deux carrés superposés, car le cube du haut reste visible. À l'arrière, on ne voit qu'un carré au sol. La vue forme donc un L de trois carrés, alors que le dessin proposé ne montre que deux carrés côte à côte.

### Q2 (affirmation n°2)
#### Solution
Dans le triangle SOD, N appartient à $[SO]$ et U à $[SD]$. Le codage indique que $SN = ON = 6$ cm. Ainsi, $SO = 12$ cm et $SD = 5 + 6 = 11$ cm.

Si $(NU)$ et $(OD)$ étaient parallèles, le théorème de Thalès donnerait $\frac{SN}{SO} = \frac{SU}{SD}$. Or les deux rapports sont différents.

$$
\begin{aligned}
\frac{SN}{SO} &= \frac{6}{12} \\
&= \frac{1}{2} \\
\frac{SU}{SD} &= \frac{5}{11}
\end{aligned}
$$

Les droites $(NU)$ et $(OD)$ ne sont donc pas parallèles. L'affirmation est **fausse**.

### Q3 (affirmation n°3)
#### Solution
Urne : 4 boules rouges + 6 boules bleues = 10 boules, indiscernables au toucher donc équiprobables :

$$
\begin{aligned}
P(\text{boule bleue}) &= \frac{6}{10} \\
&= \frac{3}{5} \\
&= 0{,}6
\end{aligned}
$$

Dé non truqué à 6 faces : les issues « nombre pair » sont 2, 4 et 6 :

$$
\begin{aligned}
P(\text{nombre pair}) &= \frac{3}{6} \\
&= \frac{1}{2} \\
&= 0{,}5
\end{aligned}
$$

$$0{,}6 > 0{,}5$$

L'affirmation est **vraie**.

## Exercice 3 (20 points) — géométrie

Données de l'énoncé : les droites (AB) et (CG) sont perpendiculaires ; A, C et B sont alignés avec $AC = CB$ ; l'arc de cercle reliant A à B a pour centre G ; $CG = 10$ cm et $BG = 20$ cm.

### Q1
#### Solution
Les droites (AB) et (CG) sont perpendiculaires et C appartient à (AB) : le triangle BCG est rectangle en C, d'hypoténuse [BG].

D'après le théorème de Pythagore :

$$BC^2 + CG^2 = BG^2$$

$$
\begin{aligned}
BC^2 &= BG^2 - CG^2 \\
&= 20^2 - 10^2 \\
&= 400 - 100 \\
&= 300
\end{aligned}
$$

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

$$
\begin{aligned}
\cos(\widehat{CGB}) &= \frac{CG}{BG} \\
&= \frac{10}{20} \\
&= \frac{1}{2}
\end{aligned}
$$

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

$$= \boxed{701{,}50 \text{ euros}}$$

### Q3
#### Solution
Pour 1 606 km, les trois formules coûtent :

- formule A : $0{,}50 \times 1606 = 803{,}00$ € ;
- formule B : $701{,}50$ € ;
- formule C : $900{,}00$ € (forfait, kilométrage illimité).

**La formule B est la plus avantageuse avec un coût de 701,50 €.**

### Q4
#### Solution
Coût total du voyage, avec la formule la plus avantageuse (B) :

- location : 701,50 € ;
- gazole : la voiture consomme 5,6 L pour 100 km, donc pour 1 606 km :

$$\frac{1606 \times 5{,}6}{100} = 89{,}936 \text{ L}$$

$$89{,}936 \times 1{,}87 \approx 168{,}18 \text{ euros}$$

- péages : 115,80 €.

Total :

$$701{,}50 + 168{,}18 + 115{,}80$$

$$= \boxed{985{,}48 \text{ euros}}$$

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
- **Courbe 1 — formule C**
- **Courbe 2 — formule B**
- **Courbe 3 — formule A**

### Q7
#### Solution
$$0{,}25x + 300 = 0{,}50x$$

$$300 = 0{,}25x$$

$$x = \boxed{1200}$$

Interprétation : pour 1 200 km parcourus, les formules A et B coûtent la même somme (600 € chacune) ; en dessous de 1 200 km, la formule A est la moins chère ; au-delà, c'est la formule B (jusqu'à 2 400 km).

### Q8
#### Solution
a. Pour 2 500 km, **la formule C**.

b. Par exemple, **1 000 km**.

c. On suit sur le graphique la courbe la plus basse. La courbe 3 rejoint la courbe 2 à 1 200 km, puis la courbe 2 rejoint la courbe 1 à 2 400 km. Pour une distance $x$ inférieure à 2 600 km, la formule la moins chère dépend donc de l'intervalle.

- **formule A** pour $0 \leq x < 1200$ km
- **formule B** pour $1200 < x < 2400$ km
- **formule C** pour $2400 < x < 2600$ km

(À $x = 1200$, A et B coûtent pareil ; à $x = 2400$, B et C coûtent pareil.)

## Exercice 5 (16 points) — programmation par blocs

### Q1
#### Solution
Le lutin se place au point de coordonnées $\boxed{(-100\,;\,0)}$.

### Q2
#### Solution
On obtient **deux triangles équilatéraux de côté 4 cm** de part et d'autre d'un même segment horizontal. Le schéma indique la disposition des sommets, sans respecter l’échelle.

```text
      C
     / \
    /   \
   /     \
  /       \
 /         \
A-----------B
 \         /
  \       /
   \     /
    \   /
     \ /
      D
```

Pour construire la figure en vraie grandeur, tracer un segment horizontal $[AB]$ de 4 cm. Au compas, marquer les deux intersections des cercles de centres A et B et de rayon 4 cm, C au-dessus de $[AB]$ et D au-dessous. Relier chacun des points C et D à A et à B. Conserver le segment $[AB]$.

### Q3
#### Solution
- **Script n° 1 — figure B**
- **Script n° 2 — figure A**
- **Script n° 3 — figure C**

### Q4
#### Solution
a. Le bloc « Motif » est exécuté **3 fois**.

b. La valeur finale de « côté » est **138,24**.

## Bilan

- **Exercice 1 (QCM)** : un nombre premier a exactement deux diviseurs positifs, 1 et lui-même — tester la divisibilité jusqu'à $\sqrt{n}$ (ici 37 premier, réponse C) ; le patron d'un cube = 6 carrés (aire 150 cm², réponse B) ; $a^2 - b^2 = (a-b)(a+b)$ (réponse B) ; ratio 16:9 → largeur = longueur × 9/16 ≈ 62 cm (réponse A) ; médiane d'une série de 5 valeurs = 3e valeur ordonnée = 4,1 (réponse B).
- **Exercice 2** — La vue de droite forme un L. Les rapports $\frac{1}{2}$ et $\frac{5}{11}$ sont différents, ce qui exclut le parallélisme par le théorème de Thalès. Enfin, la probabilité de tirer une boule bleue (0,6) dépasse celle d'obtenir un nombre pair (0,5). Les réponses sont **faux, faux, vrai**.
- **Exercice 3** : Pythagore dans le triangle rectangle BCG ($BC = \sqrt{BG^2 - CG^2} = \sqrt{300} = 10\sqrt{3} \approx 17{,}3$ cm) ; aire du triangle BAG = $\frac{AB \times CG}{2} = 100\sqrt{3} \approx 173$ cm² ; $\cos(\widehat{CGB}) = \frac{CG}{BG} = \frac{1}{2}$ donc $\widehat{CGB} = 60°$, triangles ACG et BCG isométriques donc $\widehat{AGB} = 120°$.
  Les trois secteurs de 120° forment un disque complet ($3 \times 120° = 360°$) ; aire d'une pièce = $\frac{1}{3} \times \pi \times 20^2 = \frac{400\pi}{3} \approx 419$ cm².
- **Exercice 4** : lecture du tableau (Strasbourg–Marseille : 803 km ; aller-retour 1 606 km) ; formule B = 300 + 0,25x → 701,50 € (la plus avantageuse, contre 803 € et 900 €) ; coût total = location + gazole ($\frac{1606 \times 5{,}6}{100} = 89{,}936$ L × 1,87 €/L ≈ 168,18 €) + péages (115,80 €) = 985,48 € ≤ 1 000 € : budget suffisant ; fonctions $f_A(x) = 0{,}50x$, $f_B(x) = 0{,}25x + 300$, $f_C(x) = 900$ (courbes 3, 2, 1 respectivement) ; équation $0{,}25x + 300 = 0{,}50x$ → $x = 1200$ ; croisements A/B à 1 200 km et B/C à 2 400 km ; formule la moins chère : A avant 1 200 km, B entre 1 200 et 2 400 km, C au-delà (pour x < 2 600 km).
- **Exercice 5** : exécution pas à pas d'un script de lutin (drapeau vert, « aller à », « avancer », « tourner », « répéter », variable « côté », bloc « motif ») ; échelle 1 cm pour 20 pas.
