# DNB Générale — Mathématiques (décembre) 2021 · Corrigé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | DeepSeek V4.1 Flash via Fireworks Nexus | high · standard | non renseignée | — |
| Révision | GPT-6.3 Astra | max · standard | 12/12/2026 | [voir le diff](https://github.com/knoel99/corriges-concours/commit/1d769b973f0bbc8b05f32d6a9474e4f66fe213e2#diff-6b0dbcd0cd7a61afe1dc28961542a20647d2e877e157601cf47a79a9053275b6) |

## Présentation du sujet

Épreuve de mathématiques du diplôme national du brevet, série générale, session de décembre 2021 (sujet 21GENMATNC3), durée 2 h, notée sur 100 points, calculatrice en mode examen actif ou sans mémoire de type collège autorisée, dictionnaire interdit, annexe (pages 9/10 et 10/10) à rendre avec la copie. Le contexte est calédonien : précipitations à Nouméa, vitres à protéger lors d'une préalerte cyclonique, pâtisserie qui vend en francs, phare Amédée et sa balise.

Huit exercices, tous indépendants, qui balayent le programme du cycle 4 :

- **Exercice 1 (18 pts)** : six affirmations vrai/faux à justifier (pourcentage, fraction irréductible, équation, volume d'une boule, angle sur figure codée, dénombrement de codes) ;
- **Exercice 2 (10 pts)** : statistiques (moyenne, étendue, médiane, pourcentage) sur les précipitations mensuelles à Nouméa ;
- **Exercice 3 (10 pts)** : théorème de Pythagore (diagonale d'une vitre rectangulaire), puis un problème concret d'adhésif ;
- **Exercice 4 (14 pts)** : arithmétique (nombres premiers, décomposition en facteurs premiers, divisibilité), partage en boîtes et pourcentage de réduction ;
- **Exercice 5 (12 pts)** : probabilités uniformes sur un jeu de cartes à quatre familles de fruits ;
- **Exercice 6 (14 pts)** : lecture graphique et proportionnalité (distance de réaction), tableur et formule (distance de freinage), calcul de la distance d'arrêt ;
- **Exercice 7 (9 pts)** : problème de mensuration — surface à peindre d'une piscine, nombre de pots et budget ;
- **Exercice 8 (13 pts)** : théorème de Thalès (hauteur de la balise du phare Amédée), puis angle et scripts Scratch.

## Exercice 1 — Vrai ou faux justifié (18 points)

### Q1
#### Solution
**Affirmation 1.** Prendre 50 % d'une quantité, c'est en prendre la moitié :

$$
\begin{aligned}
50\ \% \times 10\,350 &= \frac{10\,350}{2} \\
&= 5\,175
\end{aligned}
$$

Or $5\,175 \neq 10\,300$ : l'affirmation est **fausse**.

### Q2
#### Solution
**Affirmation 2.** On simplifie $\dfrac{42}{18}$ par le plus grand diviseur commun (PGCD) de 42 et 18. Or $42 = 2 \times 3 \times 7$ et $18 = 2 \times 3^{2}$, donc $\text{PGCD}(42\,;\,18) = 6$ :

$$
\begin{aligned}
\frac{42}{18} &= \frac{42 \div 6}{18 \div 6} \\
&= \frac{7}{3}
\end{aligned}
$$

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

$$
\begin{aligned}
V &= \frac{4}{3}\pi R^{3} \\
&= \frac{4}{3}\pi \times 10{,}8^{3} \\
&\approx 5\,277\ \text{cm}^3
\end{aligned}
$$

L'arrondi à l'unité du volume est $\boxed{5\,277\ \text{cm}^3}$, et non 42 213 cm³ : l'affirmation est **fausse**.

Remarque : la valeur 42 213 cm³ est celle qu'on obtient en utilisant le diamètre à la place du rayon :

$$\frac{4}{3}\pi \times 21{,}6^{3} \approx 42\,213\ \text{cm}^3$$

C'est l'erreur que l'affirmation commet.

### Q5
#### Solution
**Affirmation 5.** Le triangle $DNB$ est rectangle en $B$. Pour l'angle $\widehat{DNB}$, le côté opposé mesure 4 cm et le côté adjacent mesure 12 cm.

$$
\begin{aligned}
\tan(\widehat{DNB}) &= \frac{DB}{BN} \\
&= \frac{4}{12} \\
&= \frac{1}{3}
\end{aligned}
$$

La calculatrice en mode degrés donne $\widehat{DNB} \approx 18{,}43^\circ$. L'arrondi à l'unité est **18°**. L'affirmation est **vraie**.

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

$$\frac{3}{9} \times 100 \approx 33{,}3$$

$$\boxed{\text{Environ } 33\ \% \text{ des mois}}$$

## Exercice 3 — Pythagore et adhésif (10 points)

### Q11
#### Solution
**1.** Le triangle $BAI$ est rectangle en $A$, donc l'hypoténuse est $[BI]$ et le théorème de Pythagore donne :

$$BI^{2} = BA^{2} + AI^{2}$$

$$
\begin{aligned}
BI^{2} &= 210^{2} + 155^{2} \\
&= 44\,100 + 24\,025 \\
&= 68\,125
\end{aligned}
$$

$$
\begin{aligned}
BI &= \sqrt{68\,125} \\
&\approx 261{,}0\ \text{cm}
\end{aligned}
$$

$$\boxed{BI \approx 261\ \text{cm}}$$

### Q12
#### Solution
**2.** Chaque vitre est un rectangle de longueur 210 cm et de largeur 155 cm : ses diagonales ont donc la même longueur que $BI$, calculée à la question 1 (même triangle rectangle). Joanne pose une bande sur chacune des **deux** diagonales :

$$2 \times 261\ \text{cm} = 522\ \text{cm}$$

$$522\ \text{cm} = 5{,}22\ \text{m}$$

**Joanne a besoin d'environ 5,22 m d'adhésif pour une vitre.**

### Q13
#### Solution
**3.** Besoin total estimé pour 15 vitres :

$$15 \times 5{,}22 = 78{,}3\ \text{m}$$

Adhésif disponible avec 7 rouleaux de 10 m :

$$7 \times 10 = 70\ \text{m}$$

Comme $78{,}3 > 70$, **Joanne n'a pas assez d'adhésif**. Il lui manque environ $78{,}3 - 70 = 8{,}3$ m au total.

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

$$
\begin{aligned}
p(P) &= \frac{14}{56} \\
&= \frac{1}{4} \\
&= 0{,}25
\end{aligned}
$$

### Q24
#### Solution
**3. a)** L'événement contraire de $P$ est : **« Jack obtient une carte qui n'est pas de la famille prune »**.

### Q25
#### Solution
**3. b)** La probabilité de l'événement contraire est :

$$
\begin{aligned}
p(\bar{P}) &= 1 - p(P) \\
&= 1 - \frac{1}{4} \\
&= \frac{3}{4} \\
&= 0{,}75
\end{aligned}
$$

### Q26
#### Solution
**4.** D'après le tableau de répartition, chaque famille compte 2 cartes portant quatre fruits, soit pour les quatre familles :

$$4 \times 2 = 8\ \text{cartes favorables}$$

$$
\begin{aligned}
p(\text{quatre fruits}) &= \frac{8}{56} \\
&= \frac{1}{7} \\
&\approx 0{,}14
\end{aligned}
$$

## Exercice 6 — Distances de réaction, de freinage, d'arrêt (14 points)

### Q27
#### Solution
**Partie 1, question 1.** Le graphique de l'annexe représente la distance de réaction en fonction de la vitesse : les points sont alignés et la droite passe **par l'origine du repère** (à vitesse nulle, distance nulle). C'est la caractéristique d'une situation de proportionnalité : quand la vitesse double, la distance de réaction double aussi.

**Oui, cette représentation graphique traduit une situation de proportionnalité.**

### Q28
#### Solution
**Partie 1, question 2.** Par lecture graphique sur la droite passant par l'origine (la distance est proportionnelle à la vitesse, environ 1 m pour 3,6 km/h) :

$$
\begin{array}{l|c|c|c}
\text{Vitesse (km/h)} & 0 & 54 & 90 \\
\hline
\text{Distance de réaction (m)} & 0 & 15 & 25
\end{array}
$$

- à 0 km/h, la distance de réaction est nulle : **0 m** ;
- la distance de 15 m correspond à **54 km/h** ;
- à 90 km/h, la distance de réaction vaut **25 m**.

### Q29
#### Solution
**Partie 2, question 1.** La formule à saisir est :

```text
=B1*B1/203.2
```

En effet, la distance de freinage est $d = \dfrac{v^{2}}{203{,}2}$. Il faut multiplier la vitesse par elle-même (`B1*B1`), puis diviser par 203,2.

Les deux autres formules sont fausses. La première, `=2*B1/203.2`, calcule $\dfrac{2v}{203{,}2}$ et la dernière, `=B1+B1/203.2`, calcule $v + \dfrac{v}{203{,}2}$. Étirée vers la droite, la formule recopiée remplace automatiquement `B1` par `C1`, `D1`, etc., ce qui calcule la distance de freinage pour chaque vitesse de la première ligne.

### Q30
#### Solution
**Partie 2, question 2.** Pour $v = 90$ km/h :

$$
\begin{aligned}
d &= \frac{v^{2}}{203{,}2} \\
&= \frac{90^{2}}{203{,}2} \\
&= \frac{8\,100}{203{,}2} \\
&\approx 39{,}9\ \text{m}
\end{aligned}
$$

**La distance de freinage d'un véhicule roulant à 90 km/h est bien d'environ 40 m.**

### Q31
#### Solution
**Partie 3.** La distance d'arrêt est la somme de la distance de réaction et de la distance de freinage. À 90 km/h :

$$25 + \frac{8\,100}{203{,}2} \approx 64{,}86$$

$$\boxed{\text{Distance d'arrêt} \approx 65\ \text{m}}$$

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

$$\frac{145{,}6}{35} = 4{,}16$$

Il faut donc **5 pots** (4 pots ne couvriraient que 140 m², il en manque ; on arrondit toujours le nombre de pots par excès).

**Budget.**

$$5 \times 12\,000 = 60\,000$$

$$\boxed{\text{Il faut prévoir } 60\,000\ \text{F pour les travaux de peinture}}$$

## Exercice 8 — Phare Amédée : Thalès et Scratch (13 points)

### Q33
#### Solution
**1.** La bouée O, le pied A de la balise et le pied H du phare sont alignés à la surface de l'eau, avec $A$ entre $O$ et $H$. La balise est à 260 m du phare et à 151 m de la bouée :

$$
\begin{aligned}
OH &= OA + AH \\
&= 151 + 260 \\
&= 411
\end{aligned}
$$

$$\boxed{OH = 411\ \text{m}}$$

### Q34
#### Solution
**2.** Dans la configuration des triangles $OAB$ et $OHP$ : le point B appartient au segment $[OP]$, le point A appartient au segment $[OH]$, et les droites $(AB)$ et $(HP)$ sont parallèles. Le théorème de Thalès donne donc :

$$
\begin{aligned}
\frac{AB}{HP} &= \frac{OA}{OH} \\
&= \frac{OB}{OP}
\end{aligned}
$$

On isole $AB$ :

$$
\begin{aligned}
AB &= \frac{HP \times OA}{OH} \\
&= \frac{56 \times 151}{411} \\
&= \frac{8\,456}{411} \\
&\approx 20{,}57
\end{aligned}
$$

$$\boxed{AB \approx 20{,}6\ \text{m}}$$

### Q35
#### Solution
**3.** L'angle $\hat{a}$ et l'angle de $72^\circ$ sont adjacents et forment un angle plat.

$$
\begin{aligned}
\hat{a} &= 180^\circ - 72^\circ \\
&= \boxed{108^\circ}
\end{aligned}
$$

### Q36
#### Solution
**4.** Le premier virage est un angle droit vers la droite. D'après les marques d'égalité, les deux segments du milieu mesurent chacun 28 pas et les deux segments extrêmes mesurent chacun 38 pas. Les cases à compléter dans l'ordre sont **90, 28 et 38**.

```text
définir motif
avancer de 38 pas
tourner à droite de 90 degrés
avancer de 28 pas
tourner à gauche de 108 degrés
avancer de 28 pas
tourner à droite de 90 degrés
avancer de 38 pas
```

### Q37
#### Solution
**5.** Le contour comporte **5 motifs**, un entre chaque paire de grandes pointes successives. En $B$, l'angle entre les deux segments mesure $36^\circ$. Pour suivre le segment suivant, le lutin doit tourner à gauche de $180^\circ - 36^\circ = 144^\circ$.

```text
quand le drapeau vert est cliqué
effacer tout
stylo en position d'écriture
répéter 5 fois
    motif
    tourner à gauche de 144 degrés
```

## Bilan

- **Exercice 1** : l'affirmation 1 est fausse car 50 % de 10 350 valent 5 175 ; $\frac{42}{18} = \frac{7}{3}$ irréductible (vrai) ; $2x-4=-x+5$ a pour solution 3 (vrai) ; boule de diamètre 21,6 cm : $V \approx 5\,277$ cm³, pas 42 213 (faux — erreur rayon/diamètre) ; $\widehat{DNB} \approx 18^\circ$ (vrai) ; codes du cadenas : $3 \times 3 \times 1 = 9$, pas 6 (faux).
- **Exercice 2** : moyenne ≈ 85 mm ; étendue 159 mm ; médiane 63 mm ; 33 % des mois au-dessus de 100 mm.
- **Exercice 3** : $BI = \sqrt{68\,125} \approx 261$ cm ; environ 5,22 m d'adhésif par vitre ; 78,3 m nécessaires contre 70 m disponibles : pas assez (il manque environ 8,3 m).
- **Exercice 4** : 330 pair donc non premier ; $330 = 2 \times 3 \times 5 \times 11$ ; 165 divise 330 mais pas 500 ; 2 biscuits aux noix et 3 au chocolat par boîte (reste 5) ; 12 boîtes : 41 610 F après réduction de 5 %.
- **Exercice 5** : $4 \times 14 = 56$ cartes ; $p(\text{prune}) = \frac{1}{4} = 0{,}25$ ; contraire $\frac{3}{4} = 0{,}75$ ; quatre fruits : $\frac{8}{56} = \frac{1}{7} \approx 0{,}14$.
- **Exercice 6** : proportionnalité (droite par l'origine) ; table 0 → 0, 54 → 15, 90 → 25 ; formule `=B1*B1/203.2` ; $\frac{8\,100}{203{,}2} \approx 40$ m ; distance d'arrêt d'environ 65 m.
- **Exercice 7** : 72,8 m² × 2 couches = 145,6 m² ; 5 pots ; budget 60 000 F.
- **Exercice 8** : $OH = 151 + 260 = 411$ m ; Thalès : $AB = \frac{56 \times 151}{411} \approx 20{,}6$ m ; $\hat{a} = 108^\circ$. Dans le script 1, compléter par 90, 28 et 38. Dans le script final, répéter 5 fois le motif suivi d'un virage de 144° à gauche.
