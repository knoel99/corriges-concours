# DNB Générale — Mathématiques — Centres étrangers 2026 · Corrigé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | mistral-large-4 | high · vitesse non renseignée | non renseignée | — |
| Révision | GPT-6.3 Astra | max · standard | 12/12/2026 | [voir le diff](https://github.com/knoel99/corriges-concours/commit/ffa336fef4c284e592768231b3732bb16c544db3#diff-e131f9b63c78730fc9dad9e06f9e75582512ecd5c1abebb6d4f57a556421d161) |

## Présentation du sujet

Épreuve de mathématiques du diplôme national du brevet (DNB), série générale, session 2026 — sujet des centres étrangers (code 26GENMATG11, durée 2 h, coefficient 2, 7 pages). Le sujet comporte deux parties :

- **Partie 1 — Automatismes** (6 points, 20 minutes, calculatrice interdite) : 9 questions sans justification demandée — médiane d'une série, image par une translation, probabilité, cosinus dans le triangle rectangle, notation scientifique, distance parcourue à partir de la vitesse moyenne, factorisation (QCM), pourcentage de réduction (QCM), lecture graphique d'une courbe de marée ;
- **Partie 2 — Raisonnement et résolution de problèmes** (14 points, 1 h 40, calculatrice autorisée, rédaction évaluée sur 2 points) : trois exercices — exercice 1 (4 points) : théorème de Pythagore, parallélisme, théorème de Thalès et comparaison de périmètres ; exercice 2 (3,5 points, deux parties indépendantes) : volume d'une gélule (cylindre et boule) et production journalière, puis choix du format d'achat le moins cher avec offre promotionnelle ; exercice 3 (4,5 points) : deux programmes de calcul, vérification, antécédents, programme Scratch, développement et équation.

## Partie 1 — Automatismes (6 points)

### Q1
#### Solution

On trie les cinq températures par ordre croissant :

$$-1\ ;\ 0\ ;\ 1\ ;\ 3\ ;\ 7$$

L'effectif est 5 (impair) : la médiane est la valeur de rang $\frac{5+1}{2}=3$ :

$$\boxed{\text{médiane} = 1\,^\circ\text{C}}$$

### Q2
#### Solution

Pour passer du motif n° 2 au motif n° 6, on va d'un motif vers la droite jusqu'au n° 3, puis on descend d'une rangée en suivant la colonne oblique.

Depuis le motif n° 4, le même déplacement mène au n° 5, puis au **motif n° 8**.

### Q3
#### Solution

Il y a $3+5=8$ boules, équiprobables et indiscernables au toucher, dont 3 rouges :

$$\boxed{P(\text{tirer une boule rouge}) = \frac{3}{8}}$$

### Q4
#### Solution

Le triangle JLK est rectangle en L. L'hypoténuse est donc $[KJ]$ et le côté adjacent à l'angle $\widehat{LKJ}$ est $[KL]$.

$$\boxed{\cos(\widehat{LKJ}) = \frac{KL}{KJ}}$$

### Q5
#### Solution

$$311\,200\,000 = 3{,}112 \times 10^{8}$$

$$\boxed{3{,}112 \times 10^{8}}$$

### Q6
#### Solution

$2\ \text{h}\ 30\ \text{min} = 2{,}5\ \text{h}$. Avec la vitesse moyenne $v$ et la durée $t$ du trajet, la distance vaut $d = v \times t$.

$$
\begin{aligned}
d &= 40 \times 2{,}5\\
&= \boxed{100\ \text{km}}.
\end{aligned}
$$

### Q7
#### Solution

$$5x + 5 = 5 \times x + 5 \times 1 = 5(x+1)$$

**Réponse : $5(x+1)$** (première proposition).

### Q8
#### Solution

Une baisse de 10 % signifie que l'on retranche 10 % de 80 € au prix initial, c'est-à-dire $\frac{10}{100} \times 80$ :

$$
\begin{aligned}
\text{prix final} &= 80 - \frac{10}{100} \times 80\\
&= 80 - 0{,}10 \times 80\\
&= 80 - 8\\
&= \boxed{72\ \text{euros}}.
\end{aligned}
$$

**Le bon calcul est $80 - \frac{10}{100}\times 80$** (troisième proposition).

### Q9
#### Solution

La courbe coupe l'horizontale de hauteur 4 m vers 14 h 30, puis vers 19 h. Entre ces deux instants, la hauteur d'eau dépasse 4 m pendant environ **4 h 30 min** (deuxième proposition).

## Partie 2 — Exercice 1 (4 points) : théorème de Pythagore, parallélisme et théorème de Thalès

Données : les points A, B et M sont alignés ; les points A, C et N sont alignés ; le triangle ABC est rectangle en B ; le triangle AMN est rectangle en M ; $AB = 6{,}4$ cm, $BM = 3{,}2$ cm et $AC = 8$ cm. La figure n'est pas en vraie grandeur.

### Q1
#### Solution

Construction en vraie grandeur du triangle ABC rectangle en B, traits de construction laissés visibles :

- tracer le segment $[AB]$ de longueur 6,4 cm ;
- en B, tracer la perpendiculaire à $(AB)$ (à l'équerre) ;
- tracer l'arc de cercle de centre A et de rayon 8 cm : il coupe la perpendiculaire en C ;
- relier A à C et B à C.

(On vérifie que l'angle en B est droit et que $AC = 8$ cm ; la mesure de BC donne environ 4,8 cm, valeur démontrée à la Q2.)

### Q2
#### Solution

Le triangle ABC est rectangle en B, donc d'après le théorème de Pythagore, $[AC]$ étant l'hypoténuse :

$$
\begin{aligned}
AC^2 &= AB^2 + BC^2\\
BC^2 &= AC^2 - AB^2\\
&= 8^2 - 6{,}4^2\\
&= 64 - 40{,}96\\
&= 23{,}04.
\end{aligned}
$$

$$\boxed{BC = \sqrt{23{,}04} = 4{,}8\ \text{cm}}$$

### Q3
#### Solution

- Le triangle ABC est rectangle en B, donc $(AB) \perp (BC)$ ;
- le triangle AMN est rectangle en M, donc $(AM) \perp (MN)$ ;
- les points A, B et M sont alignés, donc les droites $(AB)$ et $(AM)$ sont confondues.

Les droites $(BC)$ et $(MN)$ sont toutes deux perpendiculaires à la même droite $(AB)$ :

$$\boxed{\text{les droites } (BC) \text{ et } (MN) \text{ sont parallèles.}}$$

### Q4
#### Solution

Les points A, B, M sont alignés, les points A, C, N sont alignés, et $(BC) \parallel (MN)$ (Q3) : dans le triangle AMN, la droite $(BC)$ coupe les côtés $[AM]$ et $[AN]$. D'après le théorème de Thalès :

$$\frac{AM}{AB} = \frac{AN}{AC} = \frac{MN}{BC}$$

Or $AM = AB + BM = 6{,}4 + 3{,}2 = 9{,}6$ cm, donc le rapport d'agrandissement vaut :

$$
\begin{aligned}
k &= \frac{AM}{AB}\\
&= \frac{9{,}6}{6{,}4}\\
&= \frac{3}{2}.
\end{aligned}
$$

D'où :

$$
\begin{aligned}
MN &= \frac{3}{2} \times BC\\
&= \frac{3}{2} \times 4{,}8\\
&= \boxed{7{,}2\ \text{cm}}
\end{aligned}
$$

et :

$$
\begin{aligned}
AN &= \frac{3}{2} \times AC\\
&= \frac{3}{2} \times 8\\
&= \boxed{12\ \text{cm}}.
\end{aligned}
$$

### Q5
#### Solution

Périmètre du triangle ABC :

$$
\begin{aligned}
\mathcal{P}_{ABC} &= AB + BC + AC\\
&= 6{,}4 + 4{,}8 + 8\\
&= \boxed{19{,}2\ \text{cm}}.
\end{aligned}
$$

Périmètre du quadrilatère BMNC (côtés BM, MN, NC et CB), avec $NC = AN - AC = 12 - 8 = 4$ cm :

$$
\begin{aligned}
\mathcal{P}_{BMNC} &= BM + MN + NC + CB\\
&= 3{,}2 + 7{,}2 + 4 + 4{,}8\\
&= \boxed{19{,}2\ \text{cm}}.
\end{aligned}
$$

$$\boxed{\text{Oui, les deux périmètres sont égaux : } 19{,}2\ \text{cm chacun.}}$$

## Partie 2 — Exercice 2 (3,5 points) : volume d'une gélule et achat de bonbons

**Partie A** — un bonbon a la forme d'une gélule de longueur totale 15 mm, constituée d'un cylindre de hauteur $h$ et de deux demi-boules identiques de rayon $R = 2{,}5$ mm. Rappels du sujet : $V_{\text{cylindre}} = \pi R^2 h$ ; $V_{\text{boule}} = \frac{4}{3}\pi R^3$ ; $1\ \text{L} = 1\ \text{dm}^3$.

### Q1
#### Solution

La longueur totale de la gélule est la hauteur du cylindre augmentée des deux rayons des demi-boules :

$$
\begin{aligned}
h + 2R &= 15\\
h &= 15 - 2 \times 2{,}5\\
&= 15 - 5\\
&= \boxed{10\ \text{mm}}.
\end{aligned}
$$

### Q2a
#### Solution

$$
\begin{aligned}
V_{\text{cylindre}} &= \pi \times R^2 \times h\\
&= \pi \times 2{,}5^2 \times 10\\
&= 62{,}5\,\pi\\
&\approx \boxed{196\ \text{mm}^3}.
\end{aligned}
$$

### Q2b
#### Solution

Les deux demi-boules forment une boule entière de rayon $R = 2{,}5$ mm :

$$
\begin{aligned}
V_{\text{boule}} &= \frac{4}{3}\pi R^3\\
&= \frac{4}{3} \times \pi \times 2{,}5^3\\
&= \frac{62{,}5}{3}\pi\\
&\approx 65{,}4\ \text{mm}^3.
\end{aligned}
$$

Volume total du bonbon :

$$
\begin{aligned}
V_{\text{total}} &= V_{\text{cylindre}} + V_{\text{boule}}\\
&= 62{,}5\pi + \frac{62{,}5}{3}\pi\\
&= \frac{250}{3}\pi\\
&\approx 261{,}8\ \text{mm}^3.
\end{aligned}
$$

Or $260 < 261{,}8 < 262$ :

$$\boxed{\text{Oui, Léa a raison : le volume total est compris entre 260 et 262 mm}^3.}$$

### Q3
#### Solution

Conversion du volume de mélange : $83\ \text{L} = 83\ \text{dm}^3 = 83\,000\ \text{cm}^3 = 83\,000\,000\ \text{mm}^3 = 8{,}3 \times 10^7\ \text{mm}^3$.

Pour connaître le nombre de bonbons entiers, on divise le volume de mélange par le volume exact d'un bonbon.

$$
\begin{aligned}
\frac{8{,}3 \times 10^7}{V_{\text{total}}} &= \frac{8{,}3 \times 10^7}{\frac{250}{3}\pi}\\
&\approx 317\,036{,}65.
\end{aligned}
$$

On garde la partie entière du quotient. **Oui, la confiserie peut produire jusqu'à 317 036 bonbons par jour, soit plus de 300 000.**

### Partie B — Achat de 1 kg de bonbons

Le format A propose des sachets de 500 g à 7,90 € et le format B des sachets de 250 g à 4,30 €. L'offre du quatrième sachet à moitié prix concerne le format B.

#### Solution

**Format A** : il faut $1\,000 \div 500 = 2$ sachets.

$$
\begin{aligned}
\text{prix A} &= 2 \times 7{,}90\\
&= \boxed{15{,}80\ \text{euros}}.
\end{aligned}
$$

**Format B** : il faut $1\,000 \div 250 = 4$ sachets ; avec l'offre, le quatrième est à moitié prix :

$$
\begin{aligned}
\text{prix B} &= 3 \times 4{,}30 + \frac{4{,}30}{2}\\
&= 12{,}90 + 2{,}15\\
&= \boxed{15{,}05\ \text{euros}}.
\end{aligned}
$$

Comparaison : $15{,}05 < 15{,}80$ :

$$\boxed{\text{Léa doit choisir le format B, qui lui coûte } 15{,}05\ \text{euros.}}$$

## Partie 2 — Exercice 3 (4,5 points) : deux programmes de calcul

Le programme A ajoute 6 au nombre choisi d'un côté et lui soustrait 4 de l'autre, puis multiplie les deux résultats. Programme B : choisir un nombre, calculer son carré, soustraire 9.

### Q1
#### Solution

Avec le nombre de départ 1, le programme A donne :

$$
\begin{aligned}
(1 + 6) \times (1 - 4) &= 7 \times (-3)\\
&= \boxed{-21}.
\end{aligned}
$$

**Le résultat obtenu avec le programme A est bien $-21$.**

### Q2
#### Solution

Avec le nombre de départ 10, le programme B donne :

$$
\begin{aligned}
10^2 - 9 &= 100 - 9\\
&= \boxed{91}.
\end{aligned}
$$

### Q3
#### Solution

Résultat 16 avec le programme B, pour un nombre de départ $x$ :

$$
\begin{aligned}
x^2 - 9 &= 16\\
x^2 &= 25.
\end{aligned}
$$

Comme $25 = 5^2$, les deux nombres de départ possibles sont **$5$ et son opposé $-5$**.

### Q4
#### Solution

Les lignes 3 et 4 calculent les deux valeurs à partir de la même réponse. La ligne 5 enregistre leur produit dans la variable « Résultat », que la ligne 6 affiche.

```text
ligne 3 : mettre [Valeur 1] à (réponse + 6)
ligne 4 : mettre [Valeur 2] à (réponse − 4)
ligne 5 : mettre [Résultat] à ((Valeur 1) * (Valeur 2))
```

### Q5
#### Solution

Avec $x$ comme nombre de départ, le programme A donne $(x+6)(x-4)$. En développant par double distributivité :

$$
\begin{aligned}
(x+6)(x-4) &= x^2 - 4x + 6x - 24\\
&= \boxed{x^2 + 2x - 24}.
\end{aligned}
$$

### Q6
#### Solution

Les programmes A et B donnent le même résultat lorsque :

$$
\begin{aligned}
(x+6)(x-4) &= x^2 - 9\\
x^2 + 2x - 24 &= x^2 - 9\\
2x - 24 &= -9\\
2x &= 15\\
x &= \boxed{\frac{15}{2} = 7{,}5}.
\end{aligned}
$$

## Bilan

- **Partie 1 (automatismes)** : médiane d'une série de 5 valeurs (valeur triée de rang 3 → $1\,^\circ$C). La translation envoie le motif n° 4 sur le **motif n° 8**. La probabilité de tirer une boule rouge vaut $\frac{3}{8}$. Le cosinus est le rapport du côté adjacent à l'hypoténuse ($\cos(\widehat{LKJ}) = \frac{KL}{KJ}$).
  - Notation scientifique ($3{,}112 \times 10^8$), distance = vitesse moyenne × temps ($40 \times 2{,}5 = 100$ km).
  - Factorisation ($5x+5 = 5(x+1)$) ; réduction de 10 % (calcul $80 - \frac{10}{100}\times 80 = 72$ €). La hauteur d'eau dépasse 4 m pendant environ **4 h 30 min**.
- **Exercice 1** : théorème de Pythagore ($BC = \sqrt{8^2 - 6{,}4^2} = 4{,}8$ cm) ; parallélisme de $(BC)$ et $(MN)$ par double perpendicularité à $(AB)$.
  - Théorème de Thalès avec $k = \frac{AM}{AB} = \frac{9{,}6}{6{,}4} = \frac{3}{2}$, d'où $MN = 7{,}2$ cm et $AN = 12$ cm ; les périmètres de ABC et de BMNC sont égaux (19,2 cm chacun).
- **Exercice 2** : longueur d'une gélule $h + 2R = 15$ donc $h = 10$ mm ; volume du cylindre $62{,}5\pi \approx 196$ mm³ ; volume total $\frac{250}{3}\pi \approx 261{,}8$ mm³, compris entre 260 et 262 (Léa a raison) ; production maximale de 317 036 bonbons entiers par jour ; achat de 1 kg : format A 15,80 € contre format B 15,05 € avec l'offre « 3 sachets achetés, le 4ᵉ à moitié prix » → format B.
- **Exercice 3** : programme A = $(x+6)(x-4)$, programme B = $x^2 - 9$. Vérification pour $x = 1$ ($-21$) ; résultat 91 pour $x = 10$ dans B.
  - Antécédents de 16 par B : $-5$ et $5$. Avec Scratch, on stocke $x+6$ et $x-4$, puis leur produit dans « Résultat » avant de l’afficher.
  - Développement $x^2 + 2x - 24$ ; égalité des deux programmes pour $x = \frac{15}{2} = 7{,}5$.
