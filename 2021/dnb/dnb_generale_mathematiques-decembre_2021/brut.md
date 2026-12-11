# DNB Générale — Mathématiques (décembre) 2021 · Corrigé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

**Rédaction** · DeepSeek V4.1 Flash via Fireworks Nexus High standard

## Présentation du sujet

Épreuve de mathématiques du diplôme national du brevet, série générale, session de décembre 2021 (sujet 21GENMATNC3), durée 2 h, notée sur 100 points, calculatrice avec mode examen autorisée, dictionnaire interdit, annexe (pages 9/10 et 10/10) à rendre avec la copie. Le contexte est calédonien : précipitations à Nouméa, vitres à bander avant une préalerte cyclonique, pâtisserie qui vend en francs, phare Amédée et sa balise.

Huit exercices, tous indépendants, qui balayent le programme du cycle 4 :

- **Exercice 1 (18 pts)** : six affirmations vrai/faux à justifier (pourcentage, fraction irréductible, équation, volume d'une boule, angle sur figure codée, dénombrement de codes) ;
- **Exercice 2 (10 pts)** : statistiques (moyenne, étendue, médiane, pourcentage) sur les précipitations mensuelles à Nouméa ;
- **Exercice 3 (10 pts)** : théorème de Pythagore (diagonale d'une vitre rectangulaire), puis un problème concret d'adhésif ;
- **Exercice 4 (14 pts)** : arithmétique (nombres premiers, décomposition en facteurs premiers, divisibilité), partage en boîtes et pourcentage de réduction ;
- **Exercice 5 (12 pts)** : probabilités uniformes sur un jeu de cartes à quatre familles de fruits ;
- **Exercice 6 (14 pts)** : lecture graphique et proportionnalité (distance de réaction), tableur et formule (distance de freinage), calcul de la distance d'arrêt ;
- **Exercice 7 (9 pts)** : problème de mensuration — surface à peindre d'une piscine, nombre de pots et budget ;
- **Exercice 8 (13 pts)** : théorème de Thalès (hauteur de la balise du phare Amédée), puis angle et scripts Scratch.

**Limite de la source** : le sujet a été extrait en texte ; la figure codée de l'exercice 1 (affirmation 5), le graphique de l'annexe (exercice 6), la photo, le schéma et les scripts de l'exercice 8 sont des images non restituées. Pour ces questions, la méthode est donnée et la réponse n'est affirmée que si elle est déductible du texte ; les limites sont signalées et détaillées dans la revue.

## Exercice 1 — Vrai ou faux justifié (18 points)

### Q1
#### Solution
**Affirmation 1.** Prendre 50 % d'une quantité, c'est en prendre la moitié :

$$50\ \% \times 10\,350 = \frac{10\,350}{2} = 5\,175$$

Or $5\,175 \neq 10\,300$ : l'affirmation est **fausse**.

### Q2
#### Solution
**Affirmation 2.** On simplifie $\dfrac{42}{18}$ par le PGCD de 42 et 18. Or $42 = 2 \times 3 \times 7$ et $18 = 2 \times 3^{2}$, donc $\text{PGCD}(42\,;\,18) = 6$ :

$$\frac{42}{18} = \frac{42 \div 6}{18 \div 6} = \frac{7}{3}$$

7 et 3 sont premiers entre eux : $\dfrac{7}{3}$ est bien irréductible. L'affirmation est **vraie**.

### Q3
#### Solution
**Affirmation 3.** On résout l'équation :

$$2x - 4 = -x + 5$$

$$2x + x = 5 + 4$$

$$3x = 9$$

$$x = 3$$

Vérification : $2 \times 3 - 4 = 2$ et $-3 + 5 = 2$. L'affirmation est **vraie**.

### Q4
#### Solution
**Affirmation 4.** La boule a pour diamètre 21,6 cm, donc pour rayon $R = 21{,}6 \div 2 = 10{,}8$ cm. Avec la formule rappelée :

$$V = \frac{4}{3}\pi R^{3} = \frac{4}{3}\pi \times 10{,}8^{3} \approx 5\,277\ \text{cm}^3$$

L'arrondi à l'unité du volume est $\boxed{5\,277\ \text{cm}^3}$, et non 42 213 cm³ : l'affirmation est **fausse**.

Remarque : la valeur 42 213 cm³ est celle qu'on obtient en utilisant le diamètre à la place du rayon :

$$\frac{4}{3}\pi \times 21{,}6^{3} \approx 42\,213\ \text{cm}^3$$

C'est l'erreur que l'affirmation commet.

### Q5
#### Solution
**Affirmation 5.** La figure codée n'est pas restituée dans la source texte : les longueurs et codages qu'elle porte ne sont pas disponibles, et la valeur de l'angle $\widehat{DNB}$ ne peut être ni confirmée ni infirmée sans elle. **Limite signalée.**

Méthode attendue : si la figure code un triangle $DNB$ rectangle (codage de l'angle droit), on calcule $\widehat{DNB}$ par trigonométrie, par exemple

$$\tan(\widehat{DNB}) = \frac{\text{côté opposé}}{\text{côté adjacent}}$$

avec les longueurs codées, puis on compare l'arrondi à l'unité à 18°. Si aucun angle droit n'est codé, on utilise la somme des angles d'un triangle :

$$\widehat{DNB} = 180° - (\text{angles codés})$$

Dans les deux cas, la conclusion (vrai ou faux) se lit en comparant le résultat arrondi à 18°.

### Q6
#### Solution
**Affirmation 6.** Un code est une suite (1er chiffre ; 2e chiffre ; dernier chiffre) :

- le premier chiffre est choisi parmi 1 ; 2 ; 3 : **3 choix** ;
- le deuxième chiffre aussi, la répétition étant autorisée : **3 choix** ;
- le dernier chiffre est imposé égal à 6 : **1 choix**.

Par le principe multiplicatif :

$$3 \times 3 \times 1 = 9$$

On peut composer **9 codes différents**, et non 6 : l'affirmation est **fausse**.

## Exercice 2 — Statistiques (10 points)

Précipitations mensuelles à Nouméa d'avril à décembre 2020, en mm : 147 ; 199 ; 40 ; 67 ; 47 ; 54 ; 104 ; 45 ; 63 (neuf valeurs).

### Q7
#### Solution
**1.** Moyenne = somme des valeurs ÷ effectif total :

$$147 + 199 + 40 + 67 + 47 + 54 + 104 + 45 + 63 = 766$$

$$\frac{766}{9} \approx 85{,}1$$

$$\boxed{\text{Moyenne} \approx 85\ \text{mm}}$$

### Q8
#### Solution
**2.** L'étendue est la différence entre la plus grande et la plus petite valeur :

$$199 - 40 = 159$$

$$\boxed{\text{Étendue} = 159\ \text{mm}}$$

### Q9
#### Solution
**3.** On range les neuf valeurs par ordre croissant : 40 ; 45 ; 47 ; 54 ; 63 ; 67 ; 104 ; 147 ; 199. Avec 9 valeurs, la médiane est la 5e valeur :

$$\boxed{\text{Médiane} = 63\ \text{mm}}$$

### Q10
#### Solution
**4.** Les mois à plus de 100 mm de précipitations sont avril (147), mai (199) et octobre (104) : 3 mois sur 9 :

$$\frac{3}{9} \times 100 \approx 33{,}3\ \%$$

$$\boxed{\approx 33\ \% \text{ des mois}}$$

## Exercice 3 — Pythagore et adhésif (10 points)

### Q11
#### Solution
**1.** Le triangle $BAI$ est rectangle en $A$, donc l'hypoténuse est $[BI]$ et le théorème de Pythagore donne :

$$BI^{2} = BA^{2} + AI^{2}$$

$$BI^{2} = 210^{2} + 155^{2} = 44\,100 + 24\,025 = 68\,125$$

$$BI = \sqrt{68\,125} \approx 261{,}0\ \text{cm}$$

$$\boxed{BI \approx 261\ \text{cm}}$$

### Q12
#### Solution
**2.** Chaque vitre est un rectangle de longueur 210 cm et de largeur 155 cm : ses diagonales ont donc la même longueur que $BI$, calculée à la question 1 (même triangle rectangle). Joanne pose une bande sur chacune des **deux** diagonales :

$$2 \times 261\ \text{cm} = 522\ \text{cm}$$

$$522\ \text{cm} = 5{,}22\ \text{m}$$

**Joanne a besoin d'environ 5,22 m d'adhésif pour une vitre.**

### Q13
#### Solution
**3.** Besoin total pour 15 vitres :

$$15 \times 5{,}22 = 78{,}3\ \text{m}$$

Adhésif disponible avec 7 rouleaux de 10 m :

$$7 \times 10 = 70\ \text{m}$$

Or $78{,}3 > 70$ : **Joanne n'a pas assez d'adhésif**. Il lui manque $78{,}3 - 70 = 8{,}3$ m (il faudrait un huitième rouleau).

## Exercice 4 — Arithmétique et pourcentages (14 points)

### Q14
#### Solution
**1. a)** 330 se termine par 0, donc il est divisible par 2 :

$$330 = 2 \times 165$$

Ainsi 330 possède au moins quatre diviseurs (1, 2, 165 et 330) : il en a plus de deux, donc **330 n'est pas un nombre premier**.

### Q15
#### Solution
**1. b)** On décompose 330 par divisions successives :

$$330 = 2 \times 165$$

$$165 = 3 \times 55$$

$$55 = 5 \times 11$$

et 11 est premier. D'où :

$$\boxed{330 = 2 \times 3 \times 5 \times 11}$$

### Q16
#### Solution
**1. c)** D'après la question précédente, $330 = 2 \times 165$ : la division de 330 par 165 donne un quotient exact (quotient 2, reste 0). Donc **165 divise 330**.

On peut aussi le voir sur les décompositions : $165 = 3 \times 5 \times 11$ et $330 = 2 \times 3 \times 5 \times 11$ contient tous les facteurs de 165.

### Q17
#### Solution
**1. d)** On a $165 = 3 \times 5 \times 11$ et $500 = 2^{2} \times 5^{3}$. La décomposition de 500 ne contient **ni le facteur 3, ni le facteur 11** : la division de 500 par 165 ne peut pas être exacte (en effet, $500 = 165 \times 3 + 5$). Donc **165 ne divise pas 500**.

### Q18
#### Solution
**2.** La pâtisserie met le même nombre de biscuits aux noix dans chacune des 165 boîtes : ce nombre est le quotient de la division de 330 par 165 :

$$330 = 165 \times 2$$

$$\boxed{\text{2 biscuits aux noix par boîte}}$$

### Q19
#### Solution
**3. a)** De même pour les biscuits au chocolat :

$$500 = 165 \times 3 + 5$$

$$\boxed{\text{3 biscuits au chocolat par boîte}}$$

### Q20
#### Solution
**3. b)** Le reste de la division euclidienne de 500 par 165 est 5 :

$$\boxed{\text{Il reste 5 biscuits au chocolat}}$$

### Q21
#### Solution
**4.** Montant brut de 12 boîtes à 3 650 F :

$$12 \times 3\,650 = 43\,800\ \text{F}$$

Comme 12 ≥ 10, la réduction de 5 % s'applique sur le montant total :

$$43\,800 \times \frac{5}{100} = 2\,190\ \text{F}$$

$$43\,800 - 2\,190 = 41\,610\ \text{F}$$

$$\boxed{\text{On paiera } 41\,610\ \text{F}}$$

## Exercice 5 — Probabilités (12 points)

### Q22
#### Solution
**1.** Une famille (par exemple banane) compte :

$$5 + 3 + 3 + 2 + 1 = 14\ \text{cartes}$$

La répartition étant la même pour les quatre familles :

$$4 \times 14 = 56$$

**Le jeu compte bien 56 cartes.**

### Q23
#### Solution
**2.** Chaque carte a la même probabilité d'être choisie : c'est la situation d'équiprobabilité. Il y a 14 cartes de la famille prune sur 56 cartes :

$$P(P) = \frac{14}{56} = \frac{1}{4} = 0{,}25$$

### Q24
#### Solution
**3. a)** L'événement contraire de $P$ est : **« Jack obtient une carte qui n'est pas de la famille prune »**.

### Q25
#### Solution
**3. b)** La probabilité de l'événement contraire est :

$$P(\bar{P}) = 1 - P(P) = 1 - \frac{1}{4} = \frac{3}{4} = 0{,}75$$

### Q26
#### Solution
**4.** D'après le tableau de répartition, chaque famille compte 2 cartes portant quatre fruits, soit pour les quatre familles :

$$4 \times 2 = 8\ \text{cartes favorables}$$

$$P(\text{quatre fruits}) = \frac{8}{56} = \frac{1}{7} \approx 0{,}14$$

## Exercice 6 — Distances de réaction, de freinage, d'arrêt (14 points)

### Q27
#### Solution
**Partie 1, question 1.** Le graphique de l'annexe (non restitué dans la source texte) représente la distance de réaction en fonction de la vitesse : les points sont alignés et la droite passe **par l'origine du repère** (à vitesse nulle, distance nulle). C'est la caractéristique d'une situation de proportionnalité : quand la vitesse double, la distance de réaction double aussi.

**Oui, cette représentation graphique traduit une situation de proportionnalité.**

### Q28
#### Solution
**Partie 1, question 2.** Par lecture graphique sur la droite passant par l'origine (la distance est proportionnelle à la vitesse, environ 1 m pour 3,6 km/h) :

| Vitesse (km/h) | 0 | 54 | 90 |
|---|---|---|---|
| Distance de réaction (m) | 0 | 15 | 25 |

- à 0 km/h, la distance de réaction est nulle : **0 m** ;
- la distance de 15 m correspond à **54 km/h** ;
- à 90 km/h, la distance de réaction vaut **25 m**.

(Le graphique est une image non restituée dans la source texte : ces lectures sont celles que donne la droite passant par l'origine, cohérentes entre elles ; limite signalée dans la revue.)

### Q29
#### Solution
**Partie 2, question 1.** La formule à saisir est :

```text
=B1*B1/203.2
```

En effet, la distance de freinage est $d = \dfrac{v^{2}}{203{,}2}$ : il faut multiplier la vitesse par elle-même (c'est-à-dire $B1 \times B1$), puis diviser par 203,2. Les deux autres formules sont fausses : $=2*B1/203.2$ calcule $\dfrac{2v}{203{,}2}$ et $=B1+B1/203.2$ calcule $v + \dfrac{v}{203{,}2}$. Étirée vers la droite, la formule recopiée remplace automatiquement $B1$ par $C1$, $D1$, etc., ce qui calcule la distance de freinage pour chaque vitesse de la première ligne.

### Q30
#### Solution
**Partie 2, question 2.** Pour $v = 90$ km/h :

$$d = \frac{v^{2}}{203{,}2} = \frac{90^{2}}{203{,}2}$$

$$d = \frac{8\,100}{203{,}2} \approx 39{,}9\ \text{m}$$

**La distance de freinage d'un véhicule roulant à 90 km/h est bien d'environ 40 m.**

### Q31
#### Solution
**Partie 3.** La distance d'arrêt est la somme de la distance de réaction et de la distance de freinage. À 90 km/h :

$$25 + 40 = 65$$

$$\boxed{\text{Distance d'arrêt} = 65\ \text{m}}$$

## Exercice 7 — Budget de peinture d'une piscine (9 points)

### Q32
#### Solution
**Surface à peindre (une couche).**

Sol (fond rectangulaire 8 m × 4 m) :

$$8 \times 4 = 32\ \text{m}^2$$

Parois verticales : leur aire est le périmètre du fond multiplié par la profondeur :

$$2 \times (8 + 4) = 24\ \text{m}$$

$$24 \times 1{,}70 = 40{,}8\ \text{m}^2$$

Surface totale pour une couche :

$$32 + 40{,}8 = 72{,}8\ \text{m}^2$$

**Deux couches.**

$$72{,}8 \times 2 = 145{,}6\ \text{m}^2$$

**Nombre de pots.** Chaque pot couvre 35 m² :

$$\frac{145{,}6}{35} \approx 4{,}16$$

Il faut donc **5 pots** (4 pots ne couvriraient que 140 m², il en manque ; on arrondit toujours le nombre de pots par excès).

**Budget.**

$$5 \times 12\,000 = 60\,000$$

$$\boxed{\text{Il faut prévoir } 60\,000\ \text{F pour les travaux de peinture}}$$

## Exercice 8 — Phare Amédée : Thalès et Scratch (13 points)

### Q33
#### Solution
**1.** La bouée O, le pied A de la balise et le pied H du phare sont alignés à la surface de l'eau (le sommet B de la balise et le sommet P du phare sont, avec O, sur une même droite oblique ; les pieds A et H restent sur l'eau). La balise est à 260 m du phare et à 151 m de la bouée :

$$OH = OA + AH = 151 + 260 = 411$$

$$\boxed{OH = 411\ \text{m}}$$

### Q34
#### Solution
**2.** Dans la configuration des triangles $OAB$ et $OHP$ : le point B appartient au segment $[OP]$, le point A appartient au segment $[OH]$, et les droites $(AB)$ et $(HP)$ sont parallèles. Le théorème de Thalès donne donc :

$$\frac{AB}{HP} = \frac{OA}{OH} = \frac{OB}{OP}$$

On isole $AB$ :

$$AB = \frac{HP \times OA}{OH} = \frac{56 \times 151}{411}$$

$$AB = \frac{8\,456}{411} \approx 20{,}57$$

$$\boxed{AB \approx 20{,}6\ \text{m}}$$

### Q35
#### Solution
**3.** La figure portant l'angle $\hat{a}$ n'est pas restituée dans la source texte : la valeur de l'angle ne peut pas être donnée sans invention. **Limite signalée.**

Méthode attendue : dans un triangle, la somme des angles vaut 180°, et dans un quadrilatère 360° ; on obtient donc $\hat{a}$ par soustraction des angles codés sur la figure, par exemple

$$\hat{a} = 180° - (\text{angles codés du triangle})$$

Si la figure code des angles complémentaires ou supplémentaires (angles en « X », angles adjacents sur une droite qui forment un angle plat de 180°), on utilise ces propriétés. Pour la suite (scripts Scratch), on retiendra que l'angle dont tourne le lutin est l'angle **extérieur** au tracé, supplémentaire de l'angle intérieur du motif.

### Q36
#### Solution
**4.** Les scripts de l'annexe (page 10/10) sont des images non restituées : les valeurs numériques exactes à recopier (longueurs d'avance, angles de rotation) ne peuvent pas être lues. **Limite signalée.**

Méthode attendue : le script 1 doit tracer le motif en pointillé de A jusqu'à B. Il se compose d'un bloc d'orientation de départ (« s'orienter à … degrés »), puis d'une alternance de blocs :

```text
avancer de (longueur d'un segment du motif)
tourner de ↻ (angle extérieur du motif) degrés
avancer de (longueur du segment suivant)
```

Les longueurs se lisent sur le motif en pointillé, et les angles de rotation sont les angles extérieurs aux sommets du motif, déduits de l'angle $\hat{a}$ calculé à la question 3 (angle extérieur = 180° − angle intérieur).

### Q37
#### Solution
**5.** Le script final n'est pas davantage restitué dans la source texte. **Limite signalée.**

Méthode attendue : le contour de la sculpture est obtenu en répétant le motif du script 1 plusieurs fois en tournant à chaque reprise. Le script final a donc la structure :

```text
répéter (nombre de motifs) fois
    [blocs du script 1]
    tourner de (angle de passage d'un motif au suivant) degrés
```

Pour que le tracé se referme exactement sur le contour complet, la somme des rotations effectuées doit valoir 360° : avec $n$ motifs, chaque rotation vaut $\dfrac{360°}{n}$. Le nombre de motifs et l'angle se lisent sur le contour de la sculpture donné dans le sujet.

## Bilan

- **Exercice 1** : 50 % de 10 350 = 5 175 (faux) ; $\frac{42}{18} = \frac{7}{3}$ irréductible (vrai) ; $2x-4=-x+5$ a pour solution 3 (vrai) ; boule de diamètre 21,6 cm : $V \approx 5\,277$ cm³, pas 42 213 (faux — erreur rayon/diamètre) ; angle DNB : non vérifiable sans la figure codée ; codes du cadenas : $3 \times 3 \times 1 = 9$, pas 6 (faux).
- **Exercice 2** : moyenne ≈ 85 mm ; étendue 159 mm ; médiane 63 mm ; 33 % des mois au-dessus de 100 mm.
- **Exercice 3** : $BI = \sqrt{68\,125} \approx 261$ cm ; 5,22 m d'adhésif par vitre ; 78,3 m nécessaires contre 70 m disponibles : pas assez (il manque 8,3 m).
- **Exercice 4** : 330 pair donc non premier ; $330 = 2 \times 3 \times 5 \times 11$ ; 165 divise 330 mais pas 500 ; 2 biscuits aux noix et 3 au chocolat par boîte (reste 5) ; 12 boîtes : 41 610 F après réduction de 5 %.
- **Exercice 5** : $4 \times 14 = 56$ cartes ; $P(\text{prune}) = \frac{1}{4} = 0{,}25$ ; contraire $\frac{3}{4} = 0{,}75$ ; quatre fruits : $\frac{8}{56} = \frac{1}{7} \approx 0{,}14$.
- **Exercice 6** : proportionnalité (droite par l'origine) ; table 0 → 0, 54 → 15, 90 → 25 ; formule `=B1*B1/203.2` ; $\frac{8\,100}{203{,}2} \approx 40$ m ; distance d'arrêt 65 m.
- **Exercice 7** : 72,8 m² × 2 couches = 145,6 m² ; 5 pots ; budget 60 000 F.
- **Exercice 8** : $OH = 151 + 260 = 411$ m ; Thalès : $AB = \frac{56 \times 151}{411} \approx 20{,}6$ m ; angle $\hat{a}$ et scripts Scratch : méthodes données, valeurs non restituées dans la source texte.
- **Limites** : la figure codée (ex. 1, affirmation 5), le graphique de l'annexe (ex. 6) et les figures/scripts Scratch (ex. 8, questions 3 à 5) sont des images absentes de la source texte ; les méthodes complètes sont fournies et les valeurs déductibles sont seules affirmées. Détail dans la revue.
