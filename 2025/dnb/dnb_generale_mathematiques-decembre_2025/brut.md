# DNB Générale — Mathématiques (décembre) 2025 · Corrigé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | mistral-large-4 | high · vitesse non renseignée | non renseignée | — |
| Révision | GPT-6.3 Astra | max · standard | 12/12/2026 | [voir le diff](https://github.com/knoel99/corriges-concours/commit/3e1139b04b0c8100d8d60c7b3017d516f37542ee#diff-880cbd37312e1bce3b1bda2cc34b20b3b6536ec1ba910bf37f05f76890a9f87f) |

## Présentation du sujet

Épreuve de mathématiques du diplôme national du brevet (DNB), série générale, session 2025 — sujet de décembre 2025 (code 25GENMATNC1, durée 2 h 00, 100 points, 8 pages, annexes des pages 7 et 8 à rendre avec la copie). L'usage de la calculatrice avec mode examen activé est autorisé (calculatrice sans mémoire « type collège » également autorisée) ; l'utilisation du dictionnaire est interdite. Le sujet comporte **six exercices indépendants** :

- **Exercice 1 — QCM (15 points)** : cinq questions à choix multiples, sans justification demandée : nombre premier, aire d'une figure, fonction affine, vitesse moyenne arrondie à la centaine, pourcentage d'un effectif ;
- **Exercice 2 — Cerf-volant (20 points)** : trigonométrie dans un triangle rectangle (angle de 30°), altitude et théorème de Pythagore, conversion de vitesse (nœuds → m/s → km/h) et comparaison à un seuil ;
- **Exercice 3 — Programmes de calcul (16 points)** : vérification sur l'exemple 2, expressions littérales de deux fonctions, antécédent, équation ;
- **Exercice 4 — Jeu de hasard (13 points)** : probabilité de tirage d'une bille, comparaison de deux probabilités, dénombrement des issues d'une expérience à deux épreuves ;
- **Exercice 5 — Géométrie (20 points)** : triangles semblables et parallélisme, proportionnalité des côtés, agrandissement et aires, construction en vraie grandeur ;
- **Exercice 6 — Scratch (16 points)** : association de scripts à des figures, complétion d'un script de construction.

## Exercice 1 — QCM (15 points)

Pour chaque question, une seule des trois réponses proposées est exacte.

### Q1
#### Solution

- 687 : la somme de ses chiffres vaut 6 + 8 + 7 = 21, divisible par 3, donc 687 est divisible par 3 :

$$687 = 3 \times 229$$

687 n'est pas premier.
- 935 se termine par 5, donc 935 est divisible par 5 :

$$
\begin{aligned}
935 &= 5 \times 187 \\
&= 5 \times 11 \times 17
\end{aligned}
$$

935 n'est pas premier.
- 719 : on a $\sqrt{719} \approx 26{,}8$, donc il suffit de tester les nombres premiers inférieurs ou égaux à 26 : 2, 3, 5, 7, 11, 13, 17, 19, 23. 719 est impair (non divisible par 2), la somme de ses chiffres vaut 17 (non divisible par 3), il ne se termine ni par 0 ni par 5. Les divisions par les autres nombres premiers de la liste donnent toutes un reste non nul.

$$
\begin{aligned}
719 &= 7 \times 102 + 5 \\
719 &= 11 \times 65 + 4 \\
719 &= 13 \times 55 + 4 \\
719 &= 17 \times 42 + 5 \\
719 &= 19 \times 37 + 16 \\
719 &= 23 \times 31 + 6
\end{aligned}
$$

$$\boxed{719 \text{ est premier}}$$

**Réponse A.**

### Q2
#### Solution

Le grand rectangle mesure 7 cm sur 5 cm. Les deux segments marqués du même double trait ont la même longueur. Le rectangle manquant en bas à gauche a donc pour hauteur 2 cm et pour largeur $7-2=5$ cm.

$$
\begin{aligned}
\mathcal{A} &= 7 \times 5 - 5 \times 2 \\
&= \boxed{25\ \text{cm}^2}
\end{aligned}
$$

**Réponse C.**

### Q3
#### Solution

Une fonction affine est une fonction de la forme $x \mapsto ax + b$.

- $f(x) = 3(x+1) = 3x + 3$ : de la forme $ax + b$ avec $a = 3$ et $b = 3$, donc $f$ est affine ;
- $g(x) = \frac{5}{x} + 1$ : fait intervenir $\frac{1}{x}$, donc $g$ n'est pas affine ;
- $h(x) = x^2 + 1$ : fait intervenir $x^2$, donc $h$ n'est pas affine.

**Réponse A** ($f$).

### Q4
#### Solution

La vitesse moyenne est le quotient de la distance parcourue par la durée du trajet :

$$
\begin{aligned}
v &= \frac{6\,980}{9} \\
&\approx 775{,}6\ \text{km/h}
\end{aligned}
$$

Arrondie à la centaine de km/h la plus proche (775,6 est plus proche de 800 que de 700) :

$$\boxed{v \approx 800\ \text{km/h}}$$

**Réponse B.**

### Q5
#### Solution

60 % des 730 élèves sont des filles :

$$
\begin{aligned}
N &= \frac{60}{100} \times 730 \\
&= 0{,}6 \times 730 \\
&= \boxed{438}
\end{aligned}
$$

**Réponse A.**

## Exercice 2 — Cerf-volant (20 points)

D'après la figure, le point E appartient au segment [CD] ; comme ED = EC, E est le milieu de [CD]. Le triangle BED est rectangle en E ($\widehat{DEB} = 90°$) et $\widehat{EBD} = 30°$.

### Q1
#### Solution

Comme CD = 40 cm et ED = EC :

$$
\begin{aligned}
ED &= \frac{CD}{2} \\
&= \frac{40}{2}\ \text{cm} \\
&= 20\ \text{cm}
\end{aligned}
$$

Dans le triangle BED rectangle en E, par rapport à l'angle $\widehat{EBD} = 30°$, le côté [ED] est le côté opposé et le côté [BE] le côté adjacent, donc :

$$\tan(30°) = \frac{ED}{BE}$$

$$
\begin{aligned}
BE &= \frac{ED}{\tan(30^\circ)} \\
&= \frac{20}{\tan(30^\circ)}\ \text{cm} \\
&= 20\sqrt{3}\ \text{cm} \\
&\approx 34{,}64\ \text{cm}
\end{aligned}
$$

$$\boxed{BE \approx 346\ \text{mm}}$$

(20√3 cm ≈ 34,64 cm = 346,4 mm, soit 346 mm arrondi au millimètre.)

### Q2
#### Solution

Le schéma indique que le triangle SHT est rectangle en T, avec $SH = 20{,}50$ m et $ST = 7{,}60$ m. D'après le théorème de Pythagore,

$$SH^2 = ST^2 + HT^2$$

On en déduit, en mètres,

$$
\begin{aligned}
HT &= \sqrt{SH^2 - ST^2} \\
&= \sqrt{20{,}50^2 - 7{,}60^2} \\
&= \sqrt{362{,}49} \\
&\approx 19{,}04.
\end{aligned}
$$

L'altitude arrondie au mètre est donc $\boxed{HT \approx 19\ \text{m}}$.

### Q3
#### Solution

Convertissons la vitesse maximale annoncée, 15 nœuds, en m/s.

$$
\begin{aligned}
v_{\max} &= 15 \times 0{,}514 \\
&= 7{,}71\ \text{m/s}
\end{aligned}
$$

En km/h, on utilise $1\ \text{m/s} = 3{,}6\ \text{km/h}$.

$$
\begin{aligned}
v_{\max} &= 7{,}71 \times 3{,}6\ \text{km/h} \\
&= 27{,}756\ \text{km/h} \\
&\approx 27{,}8\ \text{km/h}
\end{aligned}
$$

Or il est conseillé de ne pas utiliser le cerf-volant lorsque le vent dépasse 20 km/h :

$$27{,}8 > 20$$

**Non, la prévision ne garantit pas un vol sans risque.** Le vent peut dépasser le seuil conseillé tout en restant inférieur à 15 nœuds.

## Exercice 3 — Programmes de calcul (16 points)

Programme A : choisir un nombre ; ajouter 4 ; multiplier par 3.
Programme B : choisir un nombre ; multiplier par 5 ; soustraire 3 ; soustraire le nombre de départ.

### Q1a
#### Solution

Avec le nombre 2, le programme A calcule successivement 2 + 4 = 6, puis 6 × 3 :

$$
\begin{aligned}
(2 + 4) \times 3 &= 6 \times 3 \\
&= \boxed{18}
\end{aligned}
$$

On obtient bien 18 avec le programme A.

### Q1b
#### Solution

Avec le nombre 2, le programme B calcule successivement :

$$2 \times 5 = 10$$

$$10 - 3 = 7$$

$$7 - 2 = \boxed{5}$$

On obtient bien 5 avec le programme B.

### Q2a
#### Solution

Soit $x$ le nombre choisi. Le programme A calcule $3(x + 4)$ :

$$
\begin{aligned}
f(x) &= 3(x + 4) \\
&= 3x + 12
\end{aligned}
$$

$$\boxed{f(x) = 3x + 12}$$

### Q2b
#### Solution

L'antécédent de 27 par $f$ est le nombre $x$ tel que $f(x) = 27$ :

$$3x + 12 = 27$$

$$3x = 15$$

$$x = \boxed{5}$$

Vérification : $f(5) = 3 \times 5 + 12 = 27$. **L'antécédent de 27 par $f$ est 5.**

### Q3a
#### Solution

Soit $x$ le nombre choisi. Le programme B calcule $5x - 3 - x$ :

$$
\begin{aligned}
g(x) &= 5x - 3 - x \\
&= \boxed{4x - 3}
\end{aligned}
$$

### Q3b
#### Solution

On cherche le nombre $x$ tel que $g(x) = 2$ :

$$4x - 3 = 2$$

$$4x = 5$$

$$
\begin{aligned}
x &= \frac{5}{4} \\
&= \boxed{1{,}25}
\end{aligned}
$$

**Il faut choisir 1,25 avec le programme B pour obtenir 2.**

### Q4
#### Solution

Hugo a trouvé le même résultat avec les deux programmes : on résout l'équation $f(x) = g(x)$ :

$$3x + 12 = 4x - 3$$

$$12 + 3 = 4x - 3x$$

$$x = \boxed{15}$$

Vérification : $f(15) = 3 \times 15 + 12 = 57$ et $g(15) = 4 \times 15 - 3 = 57$. **Hugo a choisi le nombre 15.**

## Exercice 4 — Jeu de hasard (13 points)

La boîte contient 15 billes rouges, 10 vertes et 5 bleues, soit 30 billes au total, indiscernables au toucher. Le dé rouge a 10 faces (0 à 9), le dé vert 6 faces (1 à 6), le dé bleu 4 faces (1 à 4). On gagne si le dé affiche 1.

### Q1
#### Solution

Chaque bille a la même probabilité d'être tirée. La probabilité de tirer une bille bleue est donc donnée par le quotient suivant.

$$
\begin{aligned}
P(\text{bille bleue}) &= \frac{5}{30} \\
&= \boxed{\frac{1}{6}}
\end{aligned}
$$

### Q2
#### Solution

On suppose les dés équilibrés. Chacun possède une seule face numérotée 1.

- Amandine a tiré une bille verte : elle lance le dé vert à 6 faces, donc la probabilité qu'il affiche 1 est :

$$P(\text{Amandine gagne}) = \frac{1}{6}$$

- Alexis a tiré une bille rouge : il lance le dé rouge à 10 faces, donc la probabilité qu'il affiche 1 est :

$$P(\text{Alexis gagne}) = \frac{1}{10}$$

Les deux fractions ont pour numérateur 1 et leurs dénominateurs sont positifs. La plus grande est celle dont le dénominateur est le plus petit.

$$\frac{1}{6} > \frac{1}{10}$$

$$\boxed{\text{C'est Amandine qui a le plus de chance de gagner.}}$$

### Q3
#### Solution

Une issue est un couple (couleur de la bille ; résultat du dé de cette couleur). L'univers comporte :

- 10 issues rouges : (R ; 0) à (R ; 9), car le dé rouge a 10 faces numérotées de 0 à 9 ;
- 6 issues vertes : (V ; 1) à (V ; 6), car le dé vert a 6 faces numérotées de 1 à 6 ;
- 4 issues bleues : (B ; 1) à (B ; 4), car le dé bleu a 4 faces numérotées de 1 à 4 ;

soit 20 issues au total :

$$
\boxed{
\mathcal{U} = \left\{
\begin{aligned}
&(R;0), (R;1), (R;2), (R;3), (R;4),\\
&(R;5), (R;6), (R;7), (R;8), (R;9),\\
&(V;1), (V;2), (V;3), (V;4), (V;5), (V;6),\\
&(B;1), (B;2), (B;3), (B;4)
\end{aligned}
\right\}
}
$$

## Exercice 5 — Géométrie (20 points)

Données de l'énoncé : AE = 6 cm, AD = 15 cm, BE = 4 cm, $\widehat{CDA} = \widehat{BEA} = 110°$ ; les points A, B et C sont alignés ; les points A, E et D sont alignés. La figure précise l'ordre des points sur les deux droites.

### Q1
#### Solution

D'après la figure, B est sur [AC] et E sur [AD]. Les angles $\widehat{BAE}$ et $\widehat{CAD}$ sont le même angle. De plus $\widehat{BEA} = \widehat{CDA} = 110°$. Les triangles ABE et ACD ont donc deux angles deux à deux égaux : ils sont semblables. En particulier, leurs troisièmes angles sont égaux :

$$\widehat{ABE} = \widehat{ACD}$$

Les angles $\widehat{ABE}$ et $\widehat{ACD}$, formés par les droites (BE) et (CD) avec la sécante (AC), sont des **angles correspondants** ; comme ils sont égaux, les droites (BE) et (CD) sont parallèles :

$$\boxed{(BE) \parallel (CD)}$$

### Q2
#### Solution

Les triangles ABE et ACD sont semblables (Q1), donc les longueurs de leurs côtés homologues sont proportionnelles :

$$\frac{BE}{CD} = \frac{AE}{AD}$$

$$
\begin{aligned}
CD &= BE \times \frac{AD}{AE} \\
&= 4 \times \frac{15}{6}\ \text{cm} \\
&= 4 \times 2{,}5\ \text{cm} \\
&= \boxed{10\ \text{cm}}
\end{aligned}
$$

### Q3
#### Solution

Le triangle ACD est un agrandissement du triangle ABE, de coefficient :

$$
\begin{aligned}
k &= \frac{AD}{AE} \\
&= \frac{15}{6} \\
&= 2{,}5
\end{aligned}
$$

Lors d'un agrandissement de coefficient $k$, les aires sont multipliées par $k^2$ :

$$\mathcal{A}_{ACD} = 6{,}25 \times \mathcal{A}_{ABE}$$

Avec l'aire de 11,3 cm² **déjà arrondie** dans l'énoncé, le calcul donne

$$6{,}25 \times 11{,}3 = 70{,}625.$$

On en déduit une **estimation de 70,6 cm²** au dixième.

L'arrondi intermédiaire change ici le chiffre des dixièmes. Pour calculer l'aire sans cet arrondi, on appelle H le pied de la hauteur issue de C sur (AD). Comme $\widehat{CDA} = 110^\circ$, H est au-delà de D sur la demi-droite [AD) et $\widehat{CDH} = 180^\circ - 110^\circ = 70^\circ$.

Dans le triangle CDH rectangle en H, $CH = CD \times \sin(70^\circ)$. Avec $CD = 10$ cm (Q2) et $AD = 15$ cm, on obtient

$$
\begin{aligned}
\mathcal{A}_{ACD} &= \frac{AD \times CH}{2} \\
&= \frac{15 \times 10 \times \sin(70^\circ)}{2}\ \text{cm}^2 \\
&\approx 70{,}477\ \text{cm}^2.
\end{aligned}
$$

L'aire de la figure, arrondie seulement à la fin, vaut donc **70,5 cm²**.

### Q4
#### Solution

Programme de construction en vraie grandeur sur l'annexe 1 :

1. Tracer un segment [AD] de 15 cm et placer le point E sur [AD] tel que AE = 6 cm (donc ED = 9 cm).
2. En E, construire un angle de 110° avec la demi-droite [EA) ; sur le deuxième côté de cet angle, placer le point B tel que EB = 4 cm.
3. Tracer la droite (AB).
4. Tracer la droite passant par D et parallèle à (BE) ; elle coupe la droite (AB) en C.

On obtient la figure en vraie grandeur : A, B, C alignés, A, E, D alignés, AE = 6 cm, AD = 15 cm, BE = 4 cm, $\widehat{BEA} = 110°$ ; le parallélisme (BE) ∥ (CD) entraîne $\widehat{CDA} = \widehat{BEA} = 110°$ (angles correspondants égaux pour la sécante (AD)).

## Exercice 6 — Scratch (16 points)

### Q1
#### Solution

Chaque script trace trois segments de 100 pas et fait tourner le lutin vers la droite après chaque segment.

- **Script 1 → figure C.** Le lutin tourne de 60° à chaque fois. Les deux angles du tracé ouvert mesurent chacun $180^\circ - 60^\circ = 120^\circ$.
- **Script 2 → figure A.** Les rotations de 90° font tracer trois côtés d'un carré.
- **Script 3 → figure B.** Les rotations de 120° donnent des angles intérieurs de 60°. Les trois segments forment un triangle équilatéral.

### Q2
#### Solution

Le script de la figure D fait avancer le lutin de 20, 40, 60 puis 80 pas. Pour la figure E, on commence donc à 20 pas et on ajoute 20 pas après chaque segment.

Du centre jusqu'au lutin, on compte trois groupes de quatre segments, puis un dernier segment horizontal vers la droite. Il faut donc $3 \times 4 + 1 = 13$ répétitions.

Sur l'annexe 2, les cinq cases à remplir de haut en bas sont **20**, **13**, **longueur**, **20** et **longueur**.

```text
quand le drapeau vert est cliqué
mettre longueur à 20
stylo en position d'écriture
répéter 13 fois
    avancer de longueur pas
    tourner à droite de 90 degrés
    ajouter 20 à longueur
```

## Bilan

- **Exercice 1 (QCM)** : 719 est premier (aucun diviseur premier ≤ √719 ≈ 26,8 ; 687 = 3 × 229 et 935 = 5 × 11 × 17 ne le sont pas) — réponse A. L'aire de la figure vaut $7 \times 5 - 5 \times 2 = 25$ cm² — réponse C. Seule $f(x) = 3(x+1) = 3x+3$ est affine — réponse A. Vitesse moyenne $v = \frac{6\,980}{9} \approx 775{,}6$ km/h, arrondie à la centaine : 800 km/h — réponse B. 60 % de 730 = 438 — réponse A.
- **Exercice 2 (cerf-volant)** : E milieu de [CD] donne ED = 20 cm ; dans le triangle BED rectangle en E, $\tan 30° = \frac{ED}{BE}$ donne $BE = 20\sqrt{3}\ \text{cm} \approx 346\ \text{mm}$. Le théorème de Pythagore donne $HT \approx 19$ m. La vitesse maximale annoncée de 15 nœuds, soit 27,756 km/h, dépasse le seuil de 20 km/h. Un vol sans risque n'est donc pas garanti.
- **Exercice 3 (programmes de calcul)** : programme A → $f(x) = 3x + 12$ ; programme B → $g(x) = 4x - 3$ ; vérifications f(2) = 18 et g(2) = 5 ; antécédent de 27 par $f$ : 5 ; $g(x) = 2$ pour $x = 1{,}25$. Les deux programmes donnent 57 pour $x = 15$.
- **Exercice 4 (jeu de hasard)** : $P(\text{bleue}) = \frac{5}{30} = \frac{1}{6}$ ; $\frac{1}{6} > \frac{1}{10}$ donc Amandine (bille verte, dé à 6 faces) est plus susceptible de gagner qu'Alexis (bille rouge, dé à 10 faces) ; l'univers compte 20 issues : 10 rouges (0 à 9), 6 vertes (1 à 6), 4 bleues (1 à 4).
- **Exercice 5 (géométrie)** : ordre des points sur les deux droites + angles de 110° → triangles ABE et ACD semblables → angles correspondants égaux → (BE) ∥ (CD) ; proportionnalité : $CD = BE \times \frac{AD}{AE} = 10$ cm ; aire de ACD estimée à 70,6 cm² avec la donnée arrondie, ou 70,5 cm² en arrondissant seulement à la fin ; construction en vraie grandeur décrite étape par étape (annexe 1).
- **Exercice 6 (Scratch)** — Les scripts 1, 2 et 3 tracent respectivement les figures C, A et B. Pour la figure E, initialiser la longueur à 20 pas, répéter 13 fois et augmenter la longueur de 20 pas après chaque tracé.
