# DNB Générale — Mathématiques (septembre) — Polynésie septembre 2024 · Corrigé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | mistral-large-4 | high · vitesse non renseignée | non renseignée | — |
| Révision | GPT-6.3 Astra | ultra · standard | 15/12/2026 | [voir le diff](https://github.com/knoel99/corriges-concours/commit/1674d139b41170510e667a8a85ce56c594b50938#diff-8d3383a29e04f0992d74f2810fbb46de102ad66515de3f7e9e969a70c523efd4) |

## Présentation du sujet

Épreuve de mathématiques du diplôme national du brevet (DNB), série générale, session de septembre 2024 — sujet de Polynésie (code 24GENMATPO3, durée 2 h 00, 100 points, 7 pages dont l'annexe page 7 à rendre avec la copie). L'utilisation de la calculatrice avec mode examen actif est autorisée ; la calculatrice sans mémoire « type collège » l'est également. Le sujet comporte **cinq exercices indépendants**, que le candidat peut traiter dans l'ordre de son choix :

- **Exercice 1 (21 points)** — six questions indépendantes : divisibilité et décomposition en facteurs premiers, écriture scientifique, conversion de vitesse, équation produit nul, image par une fonction, théorème de Thalès ;
- **Exercice 2 (20 points)** — statistiques sur les températures maximales atteintes à Strasbourg le 25 juin de chaque année de 2010 à 2018 (formule de tableur, moyenne, médiane, étendue, probabilités) ;
- **Exercice 3 (17 points)** — trois triangles rectangles de sommet commun O : théorème de Pythagore, triangles égaux, agrandissement et aires ;
- **Exercice 4 (19 points)** — pentagone régulier et transformations du plan (angle, bloc de tracé, translation / symétrie centrale / rotation, homothétie) ; les réponses aux questions 2.a à 2.c sont à reporter sur l'annexe à rendre ;
- **Exercice 5 (23 points)** — vidange d'une piscine cylindrique par une pompe : volume d'un cylindre, débit, fonction affine du temps, lecture graphique.

## Exercice 1 (21 points)

### Q1
#### Solution
$21 = 3 \times 7$ : un nombre est divisible par 21 si et seulement si sa décomposition en facteurs premiers contient à la fois le facteur 3 et le facteur 7.

$$21 = 3 \times 7$$

- Nombre 1 : $2^2 \times 11 \times 23$ — ni 3 ni 7 : **non divisible** ;
- Nombre 2 : $2^4 \times 3^4 \times 11$ — 3 présent, 7 absent : **non divisible** ;
- Nombre 3 : $7^3 \times 13 \times 17$ — 7 présent, 3 absent : **non divisible** ;
- Nombre 4 : $2 \times 3 \times 5 \times 7$ — 3 et 7 présents : **divisible** ;
- Nombre 5 : $2^3 \times 3^2 \times 7$ — 3 et 7 présents : **divisible**.

$$\boxed{\text{Les nombres divisibles par 21 sont les nombres 4 et 5.}}$$

### Q2
#### Solution
$$\boxed{2{,}76 \times 10^{-6}}$$

### Q3
#### Solution
$1\ \text{km} = 1\,000\ \text{m}$ et $1\ \text{min} = 60\ \text{s}$, donc :

$$v = \frac{2\,640 \times 1\,000}{60}\ \text{m/s}$$

$$v = 44\,000\ \text{m/s}$$

$$\boxed{v = 44\,000\ \text{m/s}}$$

### Q4
#### Solution
Un produit de facteurs est nul si et seulement si l'un au moins des facteurs est nul :

- Si $2x - 7 = 0$, alors $x = \dfrac{7}{2}$.
- Si $3x + 1 = 0$, alors $x = -\dfrac{1}{3}$.

$$\boxed{S = \left\{-\dfrac{1}{3}\,;\,\dfrac{7}{2}\right\}}$$

### Q5
#### Solution
L'image de $-3$ par $f$ s'obtient en remplaçant $x$ par $-3$ dans $f(x) = 5x^2 + 2$ :

$$f(-3) = 5 \times (-3)^2 + 2$$

$$f(-3) = 5 \times 9 + 2$$

$$f(-3) = 47$$

$$\boxed{f(-3) = 47}$$

### Q6
#### Solution
Les points A, E, C sont alignés, les points B, D, C sont alignés, et les droites (AB) et (ED) sont parallèles : d'après le théorème de Thalès dans les triangles CAB et CED :

$$\frac{CA}{CE} = \frac{CB}{CD} = \frac{AB}{ED}$$

D est entre B et C, donc $CB = CD + DB = 3 + 1 = 4$ cm. On en déduit le rapport suivant.

$$\frac{AB}{DE} = \frac{CB}{CD}$$

$$DE = \frac{AB \times CD}{CB} = \frac{5 \times 3}{4}$$

$$\boxed{DE = \frac{15}{4} = 3{,}75\ \text{cm}}$$

## Exercice 2 (20 points)

De 2010 à 2018, les températures maximales relevées à Strasbourg le 25 juin sont, dans l'ordre, 29 °C, 23,1 °C, 22,6 °C, 17,4 °C, 23,4 °C, 25,7 °C, 25,2 °C, 26 °C et 24 °C.

### Q1
#### Solution
Les neuf températures occupent les cellules B2 à J2. Dans la cellule B4, on saisit **`=MOYENNE(B2:J2)`**.

### Q2
#### Solution
La moyenne des neuf températures, arrondie au degré près, est de **24 °C**.

### Q3
#### Solution
On trie les neuf températures par ordre croissant : la médiane est la 5e valeur de cette série triée.

La médiane indiquée en B5 est **24 °C**. Sur les neuf années, la température maximale du 25 juin a été strictement inférieure à 24 °C quatre fois, égale à 24 °C une fois et strictement supérieure à 24 °C quatre fois.

### Q4
#### Solution
De 2010 à 2018, le minimum est de 17,4 °C et le maximum de 29 °C. L'étendue passe de 11,6 °C à 18,5 °C avec la seule valeur de 2019. Celle-ci doit donc être un nouvel extrême.

- Si 2019 donne le nouveau maximum, on ajoute l'étendue à l'ancien minimum. On obtient $17{,}4 + 18{,}5 = 35{,}9$ °C.
- Si 2019 donne le nouveau minimum, on retranche l'étendue à l'ancien maximum. On obtient $29 - 18{,}5 = 10{,}5$ °C.

**Les deux valeurs, 35,9 °C et 10,5 °C, sont possibles.** L'énoncé ne permet pas de trancher.

### Q5a
#### Solution
Les 9 fiches ont la même probabilité d'être tirées. On note $T$ la température en degrés Celsius inscrite sur la fiche tirée. Seule la fiche de 2017 indique 26 °C.

$$\boxed{P(T = 26) = \frac{1}{9}}$$

### Q5b
#### Solution
Les fiches de 2011, 2012, 2013, 2014 et 2018 indiquent au plus 24 °C. On compte donc 5 fiches favorables sur 9.

$$\boxed{P(T \le 24) = \frac{5}{9}}$$

### Q5c
#### Solution
Les quatre fiches de 2010, 2015, 2016 et 2017 indiquent une température strictement supérieure à 25 °C.

$$P(T > 25) = \frac{4}{9} \approx 44{,}4\,\%$$

**Oui, cette probabilité dépasse 40 %.**

## Exercice 3 (17 points)

### Q1
#### Solution
Le triangle ONM est rectangle en N, donc dans ce triangle :

$$\tan(\widehat{MON}) = \frac{MN}{ON}$$

$$MN = ON \times \tan(32°) = 6 \times \tan(32°)$$

$$MN \approx 3{,}749\ \text{cm}$$

$$\boxed{MN \approx 3{,}7\ \text{cm}\ \text{(au millimètre près)}}$$

### Q2
#### Solution
Le triangle OPQ est rectangle en P, donc d'après le théorème de Pythagore :

$$OQ^2 = OP^2 + PQ^2$$

$$OP^2 = OQ^2 - PQ^2 = 6{,}5^2 - 2{,}5^2$$

$$OP^2 = 42{,}25 - 6{,}25 = 36$$

$$\boxed{OP = 6\ \text{cm}}$$

### Q3
#### Solution
Les deux triangles sont rectangles et $ON = OP = 6$ cm. S'ils étaient superposables, le second côté de l'angle droit aurait aussi la même longueur dans les deux triangles. Or, d'après la question 1, $MN \approx 3{,}7$ cm, tandis que $PQ = 2{,}5$ cm. On peut aussi comparer les hypoténuses.

$$OM = \frac{ON}{\cos(32^\circ)} \approx 7{,}1\ \text{cm}$$

Or $OQ = 6{,}5$ cm, donc $OM \neq OQ$.

$$\boxed{\text{Les triangles ONM et OPQ ne sont pas des triangles égaux.}}$$

### Q4
#### Solution
Le triangle OPQ est un agrandissement du triangle ORS : le rapport d'agrandissement est le quotient des longueurs homologues issues de O :

$$
\begin{aligned}
k &= \frac{OQ}{OS} \\
  &= \frac{6{,}5}{3{,}25} \\
  &= 2
\end{aligned}
$$

L'aire du triangle OPQ (rectangle en P) est :

$$
\begin{aligned}
\mathcal{A}_{OPQ} &= \frac{OP \times PQ}{2} \\
  &= \frac{6 \times 2{,}5}{2} \\
  &= 7{,}5\ \text{cm}^2
\end{aligned}
$$

Lors d'un agrandissement de rapport $k$, les aires sont multipliées par $k^2$ :

$$
\begin{aligned}
\mathcal{A}_{ORS} &= \frac{\mathcal{A}_{OPQ}}{k^2} \\
  &= \frac{7{,}5}{2^2} \\
  &= \frac{7{,}5}{4}
\end{aligned}
$$

$$\boxed{\mathcal{A}_{ORS} = 1{,}875\ \text{cm}^2}$$

## Exercice 4 (19 points)

### Q1
#### Solution
D'après l'énoncé, $\widehat{FED} = 108^\circ$. Comme E appartient à la demi-droite $[Dy)$, les demi-droites $[ED)$ et $[Ey)$ sont opposées. Les angles $\widehat{FED}$ et $\widehat{FEy}$ sont donc supplémentaires.

$$\widehat{FEy} = 180° - \widehat{FED}$$

$$\widehat{FEy} = 180° - 108°$$

$$\boxed{\widehat{FEy} = 72°}$$

### Q2a
#### Solution
Un pentagone régulier a 5 côtés égaux et la somme de ses angles extérieurs vaut 360°, donc chaque « tour » vaut $360°/5 = 72°$. Le bloc « pentagone » se complète ainsi :

```text
définir pentagone
  stylo en position d'écriture
  répéter 5 fois
    avancer de (longueur) pas
    tourner à gauche de 72 degrés
  relever le stylo
```

La variable « longueur » règle la longueur des côtés.

### Q2b
#### Solution
- **Camille — copie d'écran 3 — translation** de 120 pas vers la droite.
- **Lou — copie d'écran 1 — rotation** de 60° dans le sens inverse des aiguilles d'une montre autour du point de départ.
- **Zoé — copie d'écran 2 — symétrie centrale** dont le centre est le point de départ.

### Q2c
#### Solution
Un ordre possible pour le programme de Sofia est le suivant.

1. Quand le drapeau est cliqué
2. Effacer tout
3. Aller à $x = 0$, $y = 0$
4. S'orienter à 90°
5. Mettre « longueur » à 60
6. Pentagone
7. Mettre « longueur » à « longueur » × 1,5
8. Pentagone

De haut en bas, les rangs à inscrire dans le tableau de l'annexe sont **2, 4, 6, 1, 5, 3, 8, 7**.

## Exercice 5 (23 points)

### Q1
#### Solution
Le bassin est un cylindre de rayon $R = 3{,}60$ m et de hauteur $h = 1{,}50$ m. Son volume est :

$$V = \pi \times R^2 \times h = \pi \times 3{,}6^2 \times 1{,}5$$

$$V = 19{,}44\,\pi \approx 61{,}07\ \text{m}^3$$

$$\boxed{V \approx 61{,}1\ \text{m}^3\ \text{(arrondi au dixième de m}^3\text{)}}$$

### Q2
#### Solution
La pompe débite $14{,}1\ \text{m}^3/\text{h}$. En 2 heures, le volume pompé est :

$$14{,}1 \times 2 = 28{,}2\ \text{m}^3$$

On reprend le volume initial arrondi au dixième de m³ pour évaluer le volume restant à vider.

$$V_{\text{restant}} \approx 61{,}1 - 28{,}2$$

$$\boxed{V_{\text{restant}} \approx 32{,}9\ \text{m}^3}$$

### Q3a
#### Solution
Le débit de la pompe, exprimé en m³/min, est :

$$\frac{14{,}1}{60} = 0{,}235\ \text{m}^3/\text{min}$$

Au bout de $t$ minutes de pompage, le volume d'eau évacué est de $0{,}235\,t$ m³. Jusqu'à la vidange complète, il suffit de soustraire ce volume au volume initial arrondi à 61,1 m³.

$$V(t) = 61{,}1 - 0{,}235\,t$$

$$\boxed{V(t) = 61{,}1 - 0{,}235\,t\ \text{(en m}^3\text{, avec } t \text{ en minutes)}}$$

### Q3b
#### Solution
On cherche $t$ tel que $V(t) = 30$ :

$$61{,}1 - 0{,}235\,t = 30$$

$$0{,}235\,t = 31{,}1$$

$$t = \frac{31{,}1}{0{,}235} \approx 132{,}34$$

$$\boxed{t \approx 132\ \text{min}\ \text{(à la minute près)}}$$

### Q4a
#### Solution
Chaque carreau représente 10 minutes en abscisse et 10 m³ en ordonnée. L'horizontale d'ordonnée 40 coupe la droite environ un carreau avant la graduation 100. L'abscisse lue est l'antécédent de 40.

$$\boxed{t \approx 90\ \text{min}}$$

**Interprétation** : au bout d'environ 90 minutes (1 h 30 min) de fonctionnement de la pompe, il reste 40 m³ d'eau à vider dans le bassin.

### Q4b
#### Solution
Le bassin est vide lorsque $V(t) = 0$. La droite coupe l'axe des abscisses un carreau après la graduation 250. On lit une durée d'environ **260 minutes**, soit **4 h 20 min**.

## Bilan

- **Exercice 1** : les nombres 4 et 5 sont divisibles par 21 ; $0{,}000\,002\,76 = 2{,}76 \times 10^{-6}$ ; $2\,640\ \text{km/min} = 44\,000\ \text{m/s}$ ; solutions de $(2x-7)(3x+1)=0$ : $S = \{-1/3\,;\,7/2\}$ ; $f(-3) = 47$ ; Thalès : $DE = \dfrac{5 \times 3}{4} = 3{,}75$ cm.
- **Exercice 2** — `=MOYENNE(B2:J2)` donne une moyenne de 24 °C au degré près. La médiane est de 24 °C. Les deux températures possibles en 2019 sont 35,9 °C et 10,5 °C. Les probabilités demandées sont respectivement $1/9$, $5/9$ et $4/9$ (environ 44,4 %, donc plus de 40 %).
- **Exercice 3** : $MN = 6\tan 32° \approx 3{,}7$ cm ; Pythagore : $OP = \sqrt{6{,}5^2 - 2{,}5^2} = 6$ cm ; triangles non égaux car $MN \neq PQ$ (ou $OM \approx 7{,}1 \neq 6{,}5 = OQ$) ; agrandissement de rapport $k = 6{,}5/3{,}25 = 2$ → $\mathcal{A}_{ORS} = 7{,}5/4 = 1{,}875$ cm².
- **Exercice 4** : angle intérieur du pentagone régulier = 108°, donc $\widehat{FEy} = 180° - 108° = 72°$ ; bloc « pentagone » : répéter 5 fois (avancer de « longueur », tourner à gauche de 72°). Camille obtient la copie 3, Lou la copie 1 et Zoé la copie 2. Pour Sofia, les rangs de haut en bas sont 2, 4, 6, 1, 5, 3, 8, 7.
- **Exercice 5** : $V = \pi \times 3{,}6^2 \times 1{,}5 = 19{,}44\pi \approx 61{,}1$ m³ ; après 2 h il reste environ 32,9 m³ ; $V(t) = 61{,}1 - 0{,}235\,t$ ; $V(t) = 30$ pour $t \approx 132$ min ; antécédent de 40 : $t \approx 90$ min ; vidange complète : environ 260 min, soit 4 h 20 min.
