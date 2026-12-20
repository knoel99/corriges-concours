# DNB Générale — Mathématiques (septembre) — Centres étrangers 2020 · Corrigé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | GPT-6.2 Sol | max · standard | non renseignée | — |
| Révision | Claude Haiku 5.5 | max · standard | 20/12/2026 | [voir le diff](https://github.com/knoel99/corriges-concours/commit/6aefa7f2bd911feb64a30a20a24775016065a824#diff-7c7281f1fc390c6926181a845d5d99a6957bf0b893249291bf4fee7e34829622) |

## Présentation du sujet

L’épreuve dure deux heures et comporte cinq exercices indépendants sur 100 points. Elle couvre les
calculs numériques et les probabilités, les statistiques, le calcul littéral et les fonctions,
la géométrie appliquée au téléphérique de Grenoble, puis la programmation avec Scratch.
La calculatrice est autorisée dans les conditions indiquées par l’énoncé.

## Exercice 1 — 22 points

### Q1
#### Solution

La multiplication est prioritaire.

$$\frac{5}{8}\times\frac{1}{3}=\frac{5}{24}$$

On met les deux fractions au même dénominateur.

$$\frac{7}{8}-\frac{5}{24}=\frac{21-5}{24}$$

$$\frac{21-5}{24}=\frac{16}{24}$$

On simplifie par 8.

$$\boxed{\frac{16}{24}=\frac{2}{3}}$$

Les entiers 2 et 3 sont premiers entre eux, donc la fraction est irréductible.

### Q2
#### Solution

Les facteurs premiers communs à 342 et à 380 sont 2 et 19. Le plus petit exposant de chacun
de ces facteurs dans les deux décompositions est 1. Le plus grand diviseur commun est donc
le produit $2\times19$.

$$\boxed{\operatorname{PGCD}(342,380)=38}$$

### Q3
#### Solution

On exprime les deux longueurs avec la même puissance de dix.

$$0{,}9\times10^{-5}\,\mathrm{m}=900\times10^{-8}\,\mathrm{m}$$

Comme $11<900$, on obtient

$$\boxed{11\times10^{-8}\,\mathrm{m}<0{,}9\times10^{-5}\,\mathrm{m}}$$

### Q4
#### Solution

Le rayon est la moitié du diamètre, donc $r=3\,\mathrm{cm}$. Le volume $V$ de la boule vaut

$$V=\frac{4}{3}\pi r^3$$

$$V=\frac{4}{3}\pi\times 3^3\,\mathrm{cm}^3$$

$$V=36\pi\,\mathrm{cm}^3$$

Au centimètre cube près, on obtient **113 cm³**.

### Q5
#### Solution

Si le triangle était rectangle, son plus grand côté, de longueur 6,4 cm,
serait l’hypoténuse.

$$6{,}4^2=40{,}96$$

$$3{,}9^2+5{,}2^2=42{,}25$$

Les deux valeurs sont différentes. D’après le théorème de Pythagore, **le triangle n’est pas
rectangle**.

### Q6
#### Solution

Si $n$ désigne le nombre de boules jaunes, l’équiprobabilité du tirage donne

$$\frac{n}{20}=\frac{1}{5}$$

Le nombre de boules jaunes est $\frac{20}{5}$, soit **4 boules**.

### Q7
#### Solution

La roue comporte 12 secteurs équiprobables. Sur les secteurs gris, les nombres 2, 5, 13
et 23 sont premiers. Les deux autres nombres sur fond gris, 8 et 15, sont composés.
La probabilité cherchée vaut donc

$$\boxed{\frac{4}{12}=\frac{1}{3}}$$

## Exercice 2 — 13 points

### Q1
#### Solution

Le tableau contient des diamètres de 8,2 cm et aucun diamètre ne dépasse cette valeur.
Le diamètre maximal est donc 8,2 cm. L’étendue est la différence entre les diamètres maximal
et minimal, et elle vaut 12 mm, soit 1,2 cm.

$$d_{\min}=8{,}2\,\mathrm{cm}-1{,}2\,\mathrm{cm}$$

$$d_{\min}=7\,\mathrm{cm}$$

Tous les diamètres renseignés dans le tableau sont au moins égaux à 7,05 cm. Le diamètre
de **7 cm** est donc celui de la boule de **620 g**, seule boule dont le diamètre est à compléter.

### Q2a
#### Solution

La masse totale s’obtient en multipliant chaque masse par son effectif puis en additionnant
les produits.

| Masses considérées (g) | Calcul en grammes | Sous-total (g) |
|---|---|---:|
| De 620 à 678 | $620+2\times626+4\times633+5\times655+2\times678$ | 9 035 |
| De 725 à 775 | $3\times725+4\times758+767+775$ | 6 749 |
| De 790 à 813 | $2\times790+2\times800+2\times805+813$ | 5 603 |

On divise la masse totale par le nombre de boules, soit $10\times 3$.

$$\overline m=\frac{9\,035+6\,749+5\,603}{30}\,\mathrm g$$

$$\boxed{\overline m=712{,}9\,\mathrm g}$$

La masse moyenne est bien **supérieure à 626 g**.

### Q2b
#### Solution

Les deux valeurs centrales des 30 masses rangées dans l’ordre croissant occupent les
15ᵉ et 16ᵉ rangs. Il y a $1+2+4+5+2$, soit 14 boules de masse inférieure à 725 g et
3 boules de masse 725 g. Les rangs 15 à 17 correspondent donc à 725 g.
La masse médiane est **725 g**.

### Q3
#### Solution

Toutes les boules sont en acier. Les masses de 620 g, 626 g et 633 g sont inférieures à
650 g et concernent $1+2+4$, soit 7 boules. Les diamètres de 8,1 cm ou de 8,2 cm sont
supérieurs à 8 cm et concernent $2+2+1$, soit 5 autres boules, de masses 800 g, 805 g
ou 813 g. Le premier groupe comprend la boule de diamètre 7 cm, et le second les boules
de diamètre supérieur à 8 cm. Les autres boules respectent les limites de masse et de diamètre.

Il y a donc 12 boules non conformes. Un tiers de l’effectif total vaut $\frac{30}{3}$,
soit 10 boules. **Oui, au moins un tiers des boules seraient refusées.**

## Exercice 3 — 25 points

### Q1a
#### Solution

Avec 3 comme nombre de départ, on obtient 5 après l’ajout de 2, puis 25 après la mise
au carré. L’étape finale donne

$$\boxed{25-9=16}$$

### Q1b
#### Solution

En partant de $-6$, l’ajout de 2 donne $-4$. Son carré vaut 16. L’étape finale donne

$$\boxed{16-9=7}$$

### Q2
#### Solution

L’ajout de 2 donne $x+2$. Le programme élève cette somme au carré, puis retranche 9.
En notant $R(x)$ le résultat du programme, on a

$$\boxed{R(x)=(x+2)^2-9}$$

### Q3a
#### Solution

On reconnaît une différence de carrés puisque $9=3^2$. On applique l’identité
$a^2-b^2=(a+b)(a-b)$.

$$R(x)=(x+2+3)(x+2-3)$$

$$\boxed{R(x)=(x+5)(x-1)}$$

### Q3b
#### Solution

Un produit est nul si et seulement si l’un de ses facteurs est nul. Le premier facteur
$x+5$ s’annule pour $x=-5$. Le second, $x-1$, s’annule pour $x=1$.
Les nombres de départ qui donnent zéro sont **−5 et 1**.

### Q3c
#### Solution

Si on choisit **−2** comme nombre de départ, l’ajout de 2 donne zéro et son carré vaut zéro.

$$R(-2)=0-9$$

Le résultat est **−9**, qui est négatif.

### Q4
#### Solution

On développe le carré en appliquant l’identité $(a+b)^2=a^2+2ab+b^2$.

$$R(x)=x^2+2\times x\times 2+2^2-9$$

$$\boxed{R(x)=x^2+4x-5}$$

### Q5a
#### Solution

La fonction $f$ s’annule en $-5$ et en 1 d’après la Q3b. Si $f$ était affine, ces deux
valeurs égales pour des nombres distincts imposeraient un coefficient directeur nul.
Elle serait donc constante, de valeur zéro. Or $f(-2)=-9$ d’après la Q3c.
**La fonction $f$ n’est pas affine.**

### Q5b
#### Solution

Pour chercher les antécédents de $-5$, on résout

$$x^2+4x-5=-5$$

On ajoute 5 aux deux membres et on factorise le membre de gauche.

$$x(x+4)=0$$

Le premier facteur est nul pour $x=0$ et le second pour $x=-4$.
Les antécédents de $-5$ sont **0 et −4**.

## Exercice 4 — 20 points

### Q1
#### Solution

Le point $H$ est à la même altitude que $D$, à 213 m. Le point $A$ est à 475 m
d’altitude. Le dénivelé est la différence de ces altitudes.

$$AH=475\,\mathrm m-213\,\mathrm m$$

$$\boxed{AH=262\,\mathrm m}$$

### Q2
#### Solution

Le triangle $ADH$ est rectangle en $H$. Le côté opposé à l’angle $\widehat{ADH}$
est $[AH]$ et l’hypoténuse est $[AD]$.

$$\sin\bigl(\widehat{ADH}\bigr)=\frac{AH}{AD}$$

$$\sin\bigl(\widehat{ADH}\bigr)=\frac{262}{673}$$

La calculatrice en mode degrés donne, au dixième de degré près,

$$\boxed{\widehat{ADH}\approx 22{,}9^\circ}$$

### Q3
#### Solution

Dans le triangle $ADH$ rectangle en $H$, le théorème de Pythagore donne

$$DH=\sqrt{AD^2-AH^2}$$

$$DH=\sqrt{673^2-262^2}\,\mathrm m$$

La pente $p$ est le quotient de $AH$ par $DH$.

$$p=\frac{262}{\sqrt{673^2-262^2}}$$

$$p\approx42{,}3\,\%$$

**La pente est inférieure à 50 %.**

### Q4a
#### Solution

Le trajet dure 4 minutes, soit 240 secondes. Si $t$ désigne cette durée, la vitesse vaut

$$v=\frac{AD}{t}$$

$$v=\frac{673}{240}\,\mathrm{m/s}$$

$$\boxed{v\approx2{,}8\,\mathrm{m/s}}$$

### Q4b
#### Solution

Soit $P$ le point d’attache après 3 minutes et $K$ son projeté orthogonal sur $(DH)$.
À vitesse constante, la proportion du trajet parcourue est celle du temps écoulé.

$$\frac{DP}{DA}=\frac{3}{4}$$

Les droites $(PK)$ et $(AH)$ sont parallèles car elles sont perpendiculaires à $(DH)$.
Avec $P$ sur $[DA]$ et $K$ sur $[DH]$, le théorème de Thalès donne

$$\frac{PK}{AH}=\frac{DP}{DA}$$

$$PK=\frac{3}{4}\times262\,\mathrm m$$

La cabine s’est élevée de 196,5 m. En ajoutant les 213 m d’altitude du départ, le
point d’attache est à **409,5 m d’altitude**.

### Q5
#### Solution

Soit $x$ le nombre d’enfants de moins de 15 ans. Les $5-x$ autres enfants ont
au moins 15 ans. L’aller simple coûte 5,60 € pour chacun des deux adultes,
3,20 € pour les moins de 15 ans et 4,20 € pour les autres enfants.
Le coût total, exprimé en euros, donne l’équation

$$2\times5{,}60+3{,}20x+4{,}20(5-x)=30{,}20$$

$$32{,}20-x=30{,}20$$

$$x=2$$

**Deux enfants ont moins de 15 ans.**

## Exercice 5 — 20 points

### Q1a
#### Solution

On compte cinq triangles sur la figure 1, un par côté oblique descendant vers la droite.
Chaque passage dans la boucle du script principal appelle une fois le bloc « Triangle équilatéral ».
La valeur à inscrire à la ligne 8 est **5**.

### Q1b
#### Solution

Les angles intérieurs d’un triangle équilatéral mesurent $60^\circ$. Pour tracer le
côté suivant, le lutin tourne de l’angle supplémentaire à l’angle intérieur.

$$\boxed{180^\circ-60^\circ=120^\circ}$$

La valeur à inscrire à la ligne 4 du bloc est **120**.

### Q2
#### Solution

La variable « côté » vaut initialement 125 pixels. Après le tracé du premier triangle,
elle est multipliée par $k$, qui vaut $0{,}8$.

$$\boxed{125\,\mathrm{pixels}\times0{,}8=100\,\mathrm{pixels}}$$

### Q3
#### Solution

**Affirmation 1 vraie.** Chaque nouveau côté mesure 80 % du précédent.

$$100\,\%-80\,\%=20\,\%$$

**Affirmation 2 vraie.** La base et la hauteur du triangle sont chacune multipliées
par $0{,}8$. L’aire, égale à la moitié du produit de la base par la hauteur,
est donc multipliée par le carré du coefficient.

$$\boxed{0{,}8^2=0{,}64}$$

### Q4a
#### Solution

Après chaque triangle, le lutin revient à son point de départ $O$ et retrouve son
orientation initiale, grâce aux trois rotations de $120^\circ$. Les deux autres
sommets restent sur les mêmes demi-droites issues de $O$ et leurs distances à $O$ sont
multipliées par $0{,}8$.

La transformation est **l’homothétie de centre $O$ et de rapport 0,8**.

### Q4b
#### Solution

Pour que le côté augmente à chaque tracé, le coefficient multiplicateur $k$ doit
être supérieur à 1. Une valeur possible est **$k=1{,}2$**.

## Bilan

Les résultats principaux sont une probabilité de $\frac13$ pour la roue, une masse
médiane de 725 g et 12 boules de pétanque refusées. Le programme de calcul s’annule
pour −5 et 1. La pente du téléphérique est d’environ 42,3 % et la cabine atteint
409,5 m d’altitude après trois minutes. Dans Scratch, les triangles successifs sont
liés par une homothétie de rapport 0,8.
