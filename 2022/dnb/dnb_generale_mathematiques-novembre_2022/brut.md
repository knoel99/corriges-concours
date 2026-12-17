# DNB Générale — Mathématiques (novembre) 2022 · Corrigé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | GPT-6.2 Sol | max · standard | non renseignée | — |
| Révision | GPT-6.3 Astra | ultra · standard | 15/12/2026 | [voir le diff](https://github.com/knoel99/corriges-concours/commit/889724d5bfbf67eaaf3e6a1655c7f110081c4458#diff-fb14771d30bfc03fca556bfbac4593c28aac90ba8a5ea219b7678f40f5177c87) |

## Présentation du sujet

L’épreuve de mathématiques du DNB, série générale, session de novembre 2022 (22GENMATAS1), dure 2 h et vaut 100 points. La calculatrice en mode examen ou sans mémoire est autorisée.

Les cinq exercices indépendants portent sur des affirmations à vérifier, la production électrique, la géométrie du triangle, un logo à tracer avec Scratch et la construction d’un carré potager. Les réponses sont à justifier, à l’exception de celles de l’exercice 4. Les repères Q1 à Q22 suivent l’ordre du sujet. Le numéro d’origine est indiqué sous chaque repère.

## Exercice 1 (25 points)

### Q1

*1) Urnes A et B*

#### Solution

Les boules de chaque urne sont équiprobables au tirage. Dans l’urne A, la probabilité de tirer une boule bleue est $\frac{8}{20}$, soit $0{,}40$. Dans l’urne B, il y a 25 boules, dont 11 bleues. La probabilité correspondante est $\frac{11}{25}$, soit $0{,}44$.

Comme $0{,}44>0{,}40$, **l’affirmation 1 est vraie**.

### Q2

*2) Médiane*

#### Solution

La série rangée par ordre croissant est $3,\,7,\,7,\,11,\,12,\,12,\,14,\,14,\,14$. Il y a neuf valeurs, donc la médiane est la cinquième, soit 12. **L’affirmation 2 est fausse.**

### Q3

*3) Vitesse moyenne*

#### Solution

La course dure 200 minutes, soit $\frac{10}{3}$ d’heure. La vitesse moyenne $v$ est la distance parcourue divisée par la durée de la course exprimée en heures.

$$v=\frac{36}{10/3}\,\mathrm{km/h}$$

$$v=10{,}8\,\mathrm{km/h}$$

**L’affirmation 3 est fausse.**

### Q4

*4) Images de −1 par les fonctions*

#### Solution

$$f(-1)=-4\times(-1)-5$$

$$f(-1)=-1$$

Sur la courbe, le point d’abscisse $-1$ a pour ordonnée $-2$. On lit donc $g(-1)=-2$. Comme $f(-1)>g(-1)$, **l’affirmation 4 est fausse**.

### Q5

*5) Égalité littérale*

#### Solution

Pour $x=0$, on obtient les deux valeurs suivantes.

$$(0+5)^2-4=21$$

$$(0+1)(0+9)=9$$

Les valeurs sont différentes pour ce choix de $x$. **L’affirmation 5 est fausse.**

### Q6

*6) Diagonales du carré*

#### Solution

Chaque diagonale est l’hypoténuse d’un triangle rectangle dont les deux autres côtés mesurent 6 m. D’après le théorème de Pythagore, le carré de sa longueur $d$ est la somme des carrés de ces deux longueurs.

$$d^2=(6^2+6^2)\,\mathrm{m}^2$$

$$d=\sqrt{72}\,\mathrm{m}$$

**L’affirmation 6 est vraie.**

## Exercice 2 (20 points)

### Q7

*1) Production du pays E*

#### Solution

Le haut de la barre du pays E se situe à peu près à mi-hauteur entre les graduations 9 et 10. La production du pays E est d’**environ 9,5 TWh**.

### Q8

*2 a) Part des pays A et B*

#### Solution

On divise la production cumulée des pays A et B par la production totale des 28 pays. La part $p$ vaut donc

$$p=\frac{47{,}5+23{,}7}{131{,}8}$$

$$\boxed{p\approx54\,\%}$$

### Q9

*2 b) Pourcentage d’augmentation*

#### Solution

Le taux d’augmentation $t$ est le quotient du gain de production par la production de l’année de départ, 2018.

$$t=\frac{131{,}8-122{,}3}{122{,}3}$$

$$\boxed{t\approx7{,}8\,\%}$$

### Q10

*3 a) Productions en hausse chaque année*

#### Solution

Les lignes suivantes du tableau présentent une hausse entre 2017 et 2018, puis entre 2018 et 2019.

$$
\begin{array}{lrrr}
\text{Production (TWh)} & 2017 & 2018 & 2019 \\
\hline
\textbf{Éolien} & 24{,}1 & 27{,}8 & 34{,}1 \\
\textbf{Solaire} & 9{,}2 & 10{,}2 & 11{,}6 \\
\textbf{Bioénergies} & 9{,}5 & 9{,}7 & 9{,}9
\end{array}
$$

La production thermique baisse entre 2017 et 2018. Les productions nucléaire et hydraulique baissent entre 2018 et 2019.

### Q11

*3 b) Formule à saisir en B9*

#### Solution

La cellule B9 additionne les six productions de 2017, en B3 à B8. On peut saisir **`=SOMME(B3:B8)`**.

## Exercice 3 (20 points)

### Q12

*1) Mesure de l’angle $\widehat{DBC}$*

#### Solution

Comme B appartient au segment $[AC]$, l’angle $\widehat{BCD}$ mesure $30^\circ$. Le triangle $DBC$ est isocèle en B puisque $DB=CB$. L’angle $\widehat{BDC}$ mesure donc aussi $30^\circ$.

D’après la somme des angles d’un triangle,

$$\widehat{DBC}=180^\circ-30^\circ-30^\circ$$

$$\boxed{\widehat{DBC}=120^\circ}$$

### Q13

*2) Longueur AD*

#### Solution

Dans le triangle $ADC$ rectangle en D, $AD$ est le côté opposé à l’angle en C et l’hypoténuse $AC$ mesure 10 cm. On utilise le sinus.

$$AD=AC\sin(30^\circ)$$

Comme $\sin(30^\circ)=0{,}5$,

$$\boxed{AD=5\,\mathrm{cm}}$$

### Q14

*3) Longueur DC au millimètre près*

#### Solution

D’après le théorème de Pythagore dans le triangle $ADC$ rectangle en D,

$$DC^2=AC^2-AD^2$$

$$DC^2=(10^2-5^2)\,\mathrm{cm}^2$$

$$DC=\sqrt{75}\,\mathrm{cm}$$

Au millimètre près, **DC mesure 87 mm**, soit 8,7 cm.

### Q15

*4) Nature du triangle ABD*

#### Solution

Comme A, B et C sont alignés dans cet ordre, les angles $\widehat{DBA}$ et $\widehat{DBC}$ sont supplémentaires.

$$\widehat{DBA}=180^\circ-120^\circ$$

$$\widehat{DBA}=60^\circ$$

Dans le triangle $ADC$ rectangle en D, l’angle en A mesure $90^\circ-30^\circ$, soit $60^\circ$. C’est aussi la mesure de $\widehat{DAB}$. Le troisième angle du triangle $ABD$ mesure à son tour $60^\circ$ par la somme des angles.

**Le triangle ABD est équilatéral.**

## Exercice 4 (18 points)

### Q16

*1) Transformation géométrique*

#### Solution

**Une rotation** autour du point de départ commun aux motifs.

### Q17

*2) Choix du bloc Motif*

#### Solution

**Proposition 2.**

### Q18

*3) Boucle du script principal*

#### Solution

```text
répéter 5 fois
    Motif
    aller à x : 0 y : 0
    tourner ↻ de 72 degrés
```

### Q19

*4) Changement de couleur*

#### Solution

**Après l’instruction 6**, dans la boucle.

## Exercice 5 (17 points)

### Q20

*1 a) Nombre de planches à acheter*

#### Solution

Les quatre côtés comportent chacun deux pièces de 1,20 m superposées. Il faut donc huit pièces. Une planche de 2,50 m fournit deux pièces de 1,20 m et une chute de 0,10 m.

Le nombre de planches à acheter est $\frac{8}{2}$. **Il faut acheter quatre planches.**

### Q21

*1 b) Budget hors terre*

#### Solution

Il faut quatre planches, une équerre à chacun des quatre angles et huit vis par angle. Les 32 vis nécessaires sont couvertes par un lot de 100. Le coût total $C$ est

$$C=(4\times5{,}60+4\times2{,}90+5{,}70)\,\text{euros}$$

$$\boxed{C=39{,}70\,\text{euros}}$$

### Q22

*2) Quantité de terre*

#### Solution

La hauteur minimale de terre est

$$h=\frac{2}{3}\times30\,\mathrm{cm}$$

$$h=20\,\mathrm{cm}$$

Le volume de terre correspondant est le produit de l’aire de la base carrée de côté 118 cm par cette hauteur.

$$V=(118^2\times20)\,\mathrm{cm}^3$$

$$V=278\,480\,\mathrm{cm}^3$$

Comme $1\,\mathrm{L}$ correspond à $1\,000\,\mathrm{cm}^3$, il faut au moins 278,48 L de terre. Les sept sacs contiennent 280 L, puisque chacun contient 40 L. **Sept sacs suffisent**, car $280>278{,}48$.

## Bilan

L’épreuve combine des vérifications courtes et des problèmes en plusieurs étapes. Les calculs de pourcentage demandent d’identifier la grandeur de référence. En géométrie, la position des côtés et des angles détermine le calcul à effectuer. Le nombre de pièces à découper et la conversion en litres permettent de conclure sur les achats du dernier exercice.
