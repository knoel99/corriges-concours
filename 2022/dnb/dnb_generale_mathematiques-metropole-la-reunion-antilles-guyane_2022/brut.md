# DNB Générale — Mathématiques — Métropole — La Réunion Antilles — Guyane 2022 · Corrigé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

**Rédaction** · DeepSeek V4.1 Flash via Fireworks Nexus High standard

## Présentation du sujet

Épreuve de mathématiques du diplôme national du brevet, série générale, session 2022 (centres Métropole, La Réunion, Antilles, Guyane ; code 22GENMATMEAG1). Durée 2 h, 100 points répartis en cinq exercices de 20 points ; calculatrice autorisée, rédaction et justifications exigées (les traces de recherche sont prises en compte). Les thèmes mobilisés sont : théorème de Thalès et mouvement (exercice 1), transformations, fonctions, statistiques (exercice 2, QCM), arithmétique et probabilités (exercice 3), calcul littéral et programmation Scratch (exercice 4), volumes et pourcentages (exercice 5).

**Limite de la source** : le sujet a été extrait en texte sans OCR ; le schéma de l'exercice 1, les figures du QCM et le script Scratch de l'exercice 4 sont des images non reproduites. Pour ces questions, la méthode est donnée et la réponse déductible du texte est indiquée, la limite étant signalée dans la revue.

## Exercice 1 — La largeur de la rivière

### Q1
#### Solution

Le schéma comporte les angles droits entre (AC) et (AB) en A, et entre (BD) et (AB) en B : les droites (AC) et (BD) sont donc toutes deux perpendiculaires à la droite (AB). Or deux droites perpendiculaires à une même troisième sont parallèles entre elles, donc :

$$\boxed{(AC) \parallel (BD)}$$

### Q2
#### Solution

Les points A, E, B d'une part et C, E, D d'autre part sont alignés, E est commun, et les droites (AC) et (BD) sont parallèles : le théorème de Thalès s'applique aux triangles AEC et EBD et donne :

$$\frac{AE}{BE} = \frac{AC}{BD} = \frac{CE}{DE}$$

Avec AE = 20 pas, BE = 5 pas et BD = 1 pas :

$$\frac{20}{5} = \frac{AC}{1} \quad \text{soit} \quad AC = 4$$

$$\boxed{AC = 4 \text{ pas}}$$

### Q3
#### Solution

Dans le triangle EBD, l'angle en B est droit (la droite (BD) est perpendiculaire à (AB) qui porte (EB)), donc, d'après le théorème de Pythagore :

$$DE^2 = EB^2 + BD^2 = 5^2 + 1^2 = 26$$

$$DE = \sqrt{26} \approx 5{,}099 \text{ pas}$$

D'après Thalès (Q2), $\dfrac{CE}{DE} = \dfrac{AE}{BE} = 4$, donc :

$$CE = 4 \times \sqrt{26} \approx 20{,}396 \text{ pas}$$

Un pas valant 65 cm = 0,65 m :

$$CE \approx 20{,}396 \times 0{,}65 \approx 13{,}26 \text{ m}$$

$$\boxed{CE \approx 13{,}3 \text{ m (arrondi au décimètre)}}$$

### Q4
#### Solution

**a.** Le bâton parcourt la distance CE = 13,3 m en 5 s, à vitesse constante ; sa vitesse moyenne vaut :

$$v = \frac{d}{t} = \frac{13{,}3}{5}$$

$$\boxed{v = 2{,}66 \text{ m/s}}$$

**b.** On convertit en km/h (1 h = 3 600 s, 1 km = 1 000 m) :

$$v = 2{,}66 \times \frac{3600}{1000} = 9{,}576 \text{ km/h}$$

Comme $9{,}576 < 10$, **l'affirmation est vraie** : le bâton se déplace à une vitesse moyenne d'environ 9,6 km/h, inférieure à 10 km/h.

## Exercice 2 — QCM

### Q1
#### Solution

Critère de choix entre les trois propositions :

- une **translation** conserve la forme, la taille et l'orientation : la figure 2 est la figure 1 déplacée sans être retournée ni redimensionnée ;
- une **homothétie** change la taille (agrandissement ou réduction) ;
- une **symétrie axiale** donne l'effet miroir (orientation inversée par rapport à l'axe).

Les deux figures du sujet ne sont pas reproduites dans l'extraction texte : on lit la réponse sur la figure imprimée avec ce critère (même taille et même orientation que la figure 1 → translation ; taille modifiée → homothétie ; effet miroir → symétrie axiale).

### Q2
#### Solution

L'**antécédent** de 2 est l'abscisse du point de la courbe dont l'ordonnée vaut 2 : on lit graphiquement l'abscisse $x$ telle que $g(x) = 2$ (ne pas confondre avec l'image de 2, qui est l'ordonnée du point d'abscisse 2).

La représentation graphique n'est pas reproduite dans l'extraction texte : la réponse se lit sur la courbe imprimée avec ce critère (on part de 2 sur l'axe des ordonnées, on rejoint la courbe horizontalement puis on descend vers l'axe des abscisses).

### Q3
#### Solution

Avec $f(x) = 3x^2 - 7$ :

$$f(3) = 3 \times 3^2 - 7 = 3 \times 9 - 7 = 27 - 7 = 20$$

donc l'affirmation B est correcte. Vérification des autres : $f(2) = 3 \times 4 - 7 = 5 \neq 29$ (A fausse) ; $f$ est de degré 2, ce n'est pas une fonction affine (C fausse).

$$\boxed{\text{Réponse B : } f(3) = 20}$$

### Q4
#### Solution

On range les 13 valeurs dans l'ordre croissant :

3,41 ; 3,7 ; 4,01 ; 4,28 ; 4,3 ; 4,62 ; **4,91** ; 5,15 ; 5,25 ; 5,42 ; 5,82 ; 6,07 ; 6,11

La série compte 13 valeurs, nombre impair : la médiane est la 7ᵉ valeur de la liste ordonnée, c'est-à-dire 4,91 (la proposition A, 7, est le **rang** de la médiane, pas sa valeur).

$$\boxed{\text{Réponse B : la médiane vaut } 4{,}91 \text{ m}}$$

### Q5
#### Solution

Les triangles LAC et BUT sont semblables : leurs côtés correspondants sont proportionnels avec un rapport $k$, et leurs aires sont dans le rapport $k^2$. Un rapport d'aires est donc le **carré** d'un rapport de longueurs ; parmi les propositions, seule 9 est un carré parfait ($9 = 3^2$) : les longueurs du triangle BUT valent 3 fois celles du triangle LAC, et son aire vaut $3^2 = 9$ fois celle de LAC.

$$\boxed{\text{Réponse C : l'aire de LAC est multipliée par } 9}$$

## Exercice 3 — Cartes Pokémon

### Q1.a
#### Solution

Vérifions les trois propositions :

- Proposition 1 : $2^2 \times 9 \times 7 = 4 \times 9 \times 7 = 252$, mais 9 = 3 × 3 n'est **pas premier** ;
- Proposition 2 : $2 \times 2 \times 3 \times 21 = 252$, mais 21 = 3 × 7 n'est **pas premier** ;
- Proposition 3 : $2^2 \times 3^2 \times 7 = 4 \times 9 \times 7 = 252$, avec 2, 3 et 7 premiers.

$$\boxed{\text{Proposition 3 : } 252 = 2^2 \times 3^2 \times 7}$$

### Q1.b
#### Solution

$$156 = 2 \times 78 = 2 \times 2 \times 39 = 2 \times 2 \times 3 \times 13$$

$$\boxed{156 = 2^2 \times 3 \times 13}$$

### Q2.a
#### Solution

Des paquets identiques utilisant toutes les cartes exigent que le nombre de paquets divise à la fois 252 et 156. Or :

$$252 = 36 \times 7 \quad \text{mais} \quad 156 = 36 \times 4 + 12$$

36 ne divise pas 156 (la division laisse un reste de 12). **Elle ne peut donc pas faire 36 paquets** : il resterait 12 cartes « terre » sans paquet complet.

### Q2.b
#### Solution

Le nombre maximum de paquets est le plus grand diviseur commun de 252 et 156. Par l'algorithme d'Euclide :

$$252 = 1 \times 156 + 96$$
$$156 = 1 \times 96 + 60$$
$$96 = 1 \times 60 + 36$$
$$60 = 1 \times 36 + 24$$
$$36 = 1 \times 24 + 12$$
$$24 = 2 \times 12 + 0$$

Le dernier reste non nul est 12, donc $\mathrm{PGCD}(252 ; 156) = 12$.

$$\boxed{\text{Nombre maximum de paquets : } 12}$$

### Q2.c
#### Solution

Avec 12 paquets :

$$\frac{252}{12} = 21 \qquad \frac{156}{12} = 13$$

$$\boxed{\text{Chaque paquet contient 21 cartes « feu » et 13 cartes « terre ».}}$$

### Q3
#### Solution

Il y a 156 cartes « terre » parmi $252 + 156 = 408$ cartes au total, toutes indiscernables au toucher (équiprobabilité) :

$$P(\text{« terre »}) = \frac{156}{408} = \frac{13}{34}$$

(en simplifiant par 12, le PGCD calculé en Q2.b).

$$\boxed{P(\text{« terre »}) = \frac{13}{34} \approx 0{,}38}$$

## Exercice 4 — Rectangle, carré et Scratch

### Q1
#### Solution

L'aire d'un carré de côté $x$ est le carré du côté :

$$\boxed{\text{Aire du carré} = x^2 \quad \text{(troisième proposition)}}$$

### Q2
#### Solution

L'aire du rectangle vaut le produit de ses dimensions, développé par double distributivité :

$$\mathcal{A}_{\text{rect}} = (x - 3)(x + 7) = x^2 + 7x - 3x - 21$$

$$\boxed{\mathcal{A}_{\text{rect}} = x^2 + 4x - 21}$$

### Q3
#### Solution

Le programme doit renvoyer l'aire du rectangle, c'est-à-dire calculer $(x-3)(x+7)$ à partir de la valeur de $x$ saisie par l'utilisateur. Les trois cases vides contiennent donc les éléments de ce calcul :

- **ligne 5** : l'expression $x - 3$ ;
- **ligne 6** : l'expression $x + 7$ ;
- **ligne 7** : le produit des deux, c'est-à-dire $(x-3) \times (x+7)$.

(le script imprimé n'est pas reproduit dans l'extraction texte ; la mise en forme exacte des blocs Scratch — variables intermédiaires, opérateurs — doit être recopiée sur la copie d'après le script du sujet, les contenus mathématiques des cases restant ceux indiqués ci-dessus.)

### Q4
#### Solution

Pour $x = 8$ :

$$\mathcal{A}_{\text{rect}} = (8 - 3)(8 + 7) = 5 \times 15 = 75$$

(le script Scratch évalue de même $(8-3) \times (8+7)$.)

$$\boxed{\text{Le programme renvoie } 75}$$

### Q5
#### Solution

On cherche $x > 3$ tel que l'aire du rectangle égale l'aire du carré :

$$x^2 + 4x - 21 = x^2$$

Les $x^2$ se simplifient :

$$4x - 21 = 0 \quad \text{d'où} \quad 4x = 21 \quad \text{soit} \quad x = \frac{21}{4}$$

$$\boxed{x = \frac{21}{4} = 5{,}25}$$

Ce nombre est bien strictement supérieur à 3 : pour $x = 5{,}25$, le rectangle a pour dimensions 2,25 et 12,25, d'aire $27{,}5625 = 5{,}25^2$, celle du carré.

## Exercice 5 — La fuite d'eau

### Q1
#### Solution

Une journée complète compte :

$$24 \times 60 \times 60 = 86\,400 \text{ s}$$

À raison d'une goutte par seconde, il tombe donc une goutte à chaque seconde de la journée :

$$\boxed{86\,400 \text{ gouttes en une journée}}$$

### Q2
#### Solution

Volume quotidien : 20 gouttes correspondent à 1 mL, donc :

$$\frac{86\,400}{20} = 4\,320 \text{ mL par jour}$$

Sur une semaine (7 jours) :

$$4\,320 \times 7 = 30\,240 \text{ mL} = 30{,}24 \text{ L}$$

$$\boxed{30{,}24 \text{ litres en une semaine}}$$

### Q3
#### Solution

Le diamètre intérieur est 40 cm, donc le rayon vaut $r = 20$ cm $= 2$ dm ; la hauteur intérieure vaut $h = 15$ cm $= 1{,}5$ dm. Le volume du cylindre est :

$$V = \pi \times r^2 \times h = \pi \times 2^2 \times 1{,}5 = 6\pi \text{ dm}^3$$

Comme $1\ \text{dm}^3 = 1$ litre :

$$V = 6\pi \text{ L} \approx 18{,}8496 \text{ L}$$

$$\boxed{V \approx 18{,}85 \text{ litres (arrondi au centilitre)}}$$

### Q4
#### Solution

En une semaine, la fuite déverse 30,24 L dans la vasque (Q2), dont le volume est 18,85 L (Q3). Comme :

$$30{,}24 > 18{,}85$$

**l'eau débordera de la vasque** : la vasque est pleine au bout d'environ $\dfrac{18{,}85}{4{,}32} \approx 4{,}4$ jours, le reste de la semaine se déverse autour.

### Q5
#### Solution

La consommation passe de 165 L/jour (2004) à 148 L/jour (2018), soit une diminution de $165 - 148 = 17$ L/jour. Le pourcentage de diminution se calcule par rapport à la valeur de départ :

$$\frac{17}{165} \times 100 \approx 10{,}3 \%$$

$$\boxed{\text{Diminution d'environ } 10 \% \text{ entre 2004 et 2018}}$$

## Bilan

- **Exercice 1** : configuration de Thalès « en fleur » de sommet E — $\dfrac{AE}{BE} = \dfrac{AC}{BD} = \dfrac{CE}{DE}$ ; la petite longueur BD = 1 pas s'obtient par Pythagore dans le triangle EBD rectangle en B ($DE = \sqrt{26}$ pas), d'où $AC = 4$ pas et $CE = 4\sqrt{26}$ pas $\approx 13{,}3$ m ; vitesse $v = d/t = 2{,}66$ m/s $\approx 9{,}6$ km/h $< 10$ km/h.
- **Exercice 2 (QCM)** : B ($f(3) = 20$ avec $f(x) = 3x^2-7$), B (médiane = 7ᵉ valeur ordonnée = 4,91 m), C (rapport d'aires $= k^2 = 9$) ; les réponses aux questions 1 et 2 se lisent sur les figures, non reproduites dans l'extraction texte.
- **Exercice 3** : décompositions $252 = 2^2 \times 3^2 \times 7$ et $156 = 2^2 \times 3 \times 13$ ; paquets identiques → PGCD(252 ; 156) = 12 (Euclide), soit 12 paquets de 21 cartes « feu » et 13 « terre » ; probabilité $= \dfrac{156}{408} = \dfrac{13}{34}$.
- **Exercice 4** : aire du carré $x^2$ ; aire du rectangle $(x-3)(x+7) = x^2 + 4x - 21$ ; Scratch calcule ce produit (cases : $x-3$, $x+7$, produit) et renvoie 75 pour $x = 8$ ; égalité des aires $\Leftrightarrow 4x = 21 \Leftrightarrow x = 5{,}25$.
- **Exercice 5** : $24 \times 3\,600 = 86\,400$ gouttes/jour, soit 4,32 L/jour et 30,24 L/semaine ; vasque $V = \pi \times 2^2 \times 1{,}5 = 6\pi$ L $\approx 18{,}85$ L < 30,24 L → débordement ; diminution $\dfrac{17}{165} \approx 10\ \%$.
