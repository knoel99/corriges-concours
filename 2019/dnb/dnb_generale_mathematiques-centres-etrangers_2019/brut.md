# DNB Générale — Mathématiques — Centres étrangers 2019 · Corrigé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | GPT-6.2 Sol | max · standard | non renseignée | — |
| Révision | Claude Haiku 5.5 | max · standard | 20/12/2026 | [voir le diff](https://github.com/knoel99/corriges-concours/commit/d3ea983c48ce8d47edf51a055061a678ff59f165#diff-a5b6cad2b14f076695d4cb399e2f6cb86bf287cb733ec1cea311b34c993418ba) |

## Présentation du sujet

L’épreuve dure 2 h, vaut 100 points et comporte sept exercices. La calculatrice est autorisée. L’annexe 1, qui contient le tableau de l’exercice 4, est à rendre avec la copie.

Le QCM est suivi d’un programme de calcul, d’une étude de périmètres avec Scratch, d’un exercice de probabilités, d’une étude géométrique, d’une lecture de graphique et d’un calcul de budget. Le QCM et la question 2 de l’exercice 6 ne demandent pas de justification.

## Exercice 1 (15 points)

### Q1

#### Solution

**Réponse C · $2^2\times 7$.**

### Q2

#### Solution

**Réponse B · 46,40 €.**

### Q3

#### Solution

**Réponse B · 6,7 m.**

### Q4

#### Solution

**Réponse A · 5,5.**

### Q5

#### Solution

**Réponse A · −0,5**, le centre étant le sommet commun des carrés. L'énoncé ne fixe pas ce centre : avec un centre extérieur aux carrés, un rapport positif de 0,5 conviendrait aussi.

## Exercice 2 (14 points)

### Q1

#### Solution

Le programme appliqué à 1 donne

$$\boxed{1^2+3\times 1+2=6}$$

### Q2

#### Solution

Le programme appliqué à $-5$ donne

$$(-5)^2+3\times(-5)+2=25-15+2$$

$$\boxed{25-15+2=12}$$

### Q3

#### Solution

On ajoute au carré de $x$ le triple de $x$, puis 2. Le résultat $R(x)$ est donc donné par

$$\boxed{R(x)=x^2+3x+2}$$

### Q4

#### Solution

Par double distributivité,

$$(x+2)(x+1)=x^2+x+2x+2$$

En regroupant les termes en $x$, on obtient $x^2+3x+2$, soit $R(x)$. Pour tout $x$,

$$\boxed{R(x)=(x+2)(x+1)}$$

### Q5

#### Solution

**a.** On peut saisir **`=(B1+2)*(B1+1)`** dans B2. La recopie vers la droite adapte la référence à la cellule supérieure de chaque colonne.

**b.** Les deux zéros de la ligne 2 figurent en D2 et E2. Le produit $(x+2)(x+1)$ est nul si et seulement si $x+2=0$ ou $x+1=0$. Les seules valeurs de départ sont donc **$-2$ et $-1$**.

## Exercice 3 (16 points) — Partie I

### Q1

#### Solution

Pour $x=2$, le côté du triangle mesure **9 cm** puisque $4\times 2+1=9$.

Tracer un segment $[EF]$ de 9 cm. Tracer deux arcs de cercle de rayon 9 cm, l’un de centre $E$ et l’autre de centre $F$.

Choisir un point $G$ à leur intersection et tracer $[EG]$ et $[FG]$. **Le triangle $EFG$ a trois côtés de 9 cm.**

### Q2

#### Solution

**a.** Le rectangle a pour longueur $4x+1{,}5$ et pour largeur $2x$, en centimètres. Son périmètre $P_R$, exprimé en centimètres, vaut

$$P_R=2\big((4x+1{,}5)+2x\big)$$

$$\boxed{P_R=12x+3}$$

**b.** Pour obtenir un périmètre de 18 cm, on résout

$$12x+3=18$$

$$12x=15$$

$$\boxed{x=1{,}25}$$

### Q3

#### Solution

Le périmètre $P_T$ du triangle équilatéral, en centimètres, est donné par

$$P_T=3(4x+1)$$

$$P_T=12x+3$$

Cette expression est celle du périmètre du rectangle. **Les deux figures ont le même périmètre pour toute valeur de $x$ admise par l’énoncé.**

## Exercice 3 — Partie II

### Q1

#### Solution

**Le script 1 trace le rectangle.** Chaque répétition trace une longueur et une largeur. Il faut deux répétitions, avec un virage de 90° après chaque côté.

$$\boxed{A=2}$$

$$\boxed{B=90}$$

**Le script 2 trace le triangle équilatéral.** Chaque répétition trace un côté. Il faut trois répétitions. L’angle intérieur vaut 60°, donc le changement de direction vaut 120°, dans le même sens que les virages du script 1.

$$\boxed{C=3}$$

$$\boxed{D=120}$$

## Exercice 4 (13 points)

### Q1

#### Solution

Pour la ville, il y a $20-5$ modèles noirs, soit 15. Il y a donc $27-15-7$ modèles marron, soit 5. Pour le sport, il y a $45-27$ modèles au total, soit 18, dont $18-5-3$ modèles blancs, soit 10.

**Tableau complété de l’annexe 1**

| Modèle | Pour la ville | Pour le sport | Total |
| --- | ---: | ---: | ---: |
| Noir | 15 | 5 | 20 |
| Blanc | 7 | 10 | 17 |
| Marron | 5 | 3 | 8 |
| Total | 27 | 18 | 45 |

### Q2

#### Solution

Les 45 modèles ont la même probabilité d’être choisis.

**a.** Parmi les 45 modèles, 20 sont noirs. On réduit la fraction $\frac{20}{45}$.

$$\boxed{p(\text{noir})=\frac{4}{9}}$$

**b.** Parmi les 45 modèles, 18 sont destinés au sport. On réduit la fraction $\frac{18}{45}$.

$$\boxed{p(\text{sport})=\frac{2}{5}}$$

**c.** Parmi les 45 modèles, 5 sont marron et destinés à la ville. On réduit la fraction $\frac{5}{45}$.

$$\boxed{p(\text{marron et ville})=\frac{1}{9}}$$

### Q3

#### Solution

Dans le magasin A, la probabilité d’obtenir un modèle noir est $\frac{4}{9}$. Pour le magasin B, on calcule

$$\frac{30}{54}=\frac{5}{9}$$

Comme $\frac{5}{9}>\frac{4}{9}$, **le magasin B offre la plus grande probabilité de choisir un modèle noir.**

## Exercice 5 (14 points)

### Q1

#### Solution

D’après la figure 2, les points $A$, $O$ et $D$ sont alignés dans cet ordre. Les points $B$, $O$ et $C$ le sont aussi. On calcule

$$\frac{OA}{OD}=\frac{36}{64}$$

$$\frac{OB}{OC}=\frac{27}{48}$$

Les deux rapports valent $\frac{9}{16}$. D’après la réciproque du théorème de Thalès, **les droites $(AB)$ et $(CD)$ sont parallèles**.

### Q2

#### Solution

Le parallélisme établi et les alignements de la figure 2 permettent d’appliquer le théorème de Thalès.

$$\frac{AB}{CD}=\frac{OA}{OD}$$

$$AB=80\times\frac{9}{16}\,\text{cm}$$

$$\boxed{AB=45\,\text{cm}}$$

### Q3

#### Solution

La figure 2 donne $O$ entre $A$ et $D$. La diagonale $AD$ mesure $OA+OD$, soit 100 cm.

La hauteur d’un étage est $AC$. Le triangle $ACD$ est rectangle en $C$, donc le théorème de Pythagore donne

$$AC^2=AD^2-CD^2$$

En exprimant les longueurs en centimètres,

$$AC^2=100^2-80^2$$

$$AC^2=3\,600$$

Un étage mesure donc 60 cm de haut. La figure 1 montre quatre étages métalliques et cinq plateaux de bois de 2 cm chacun. La hauteur totale $H$ est donnée par

$$H=(4\times 60+5\times 2)\,\text{cm}$$

$$\boxed{H=250\,\text{cm}}$$

**Le meuble mesure 2,50 m de haut.**

## Exercice 6 (14 points)

### Q1

#### Solution

**Non.** Le tracé change de pente. Pour une situation de proportionnalité, les points du graphique sont alignés sur une droite passant par l’origine.

### Q2

#### Solution

- **a.** La randonnée a duré **7 h**.
- **b.** La famille a parcouru **20 km** au total.
- **c.** Au bout de 6 h, elle a parcouru **18 km**.
- **d.** La famille a parcouru les 8 premiers kilomètres en **3 h**.
- **e.** La famille a fait **une pause d’une heure**. La distance est restée à 15 km entre la quatrième et la cinquième heure.

### Q3

#### Solution

La durée totale est de 7 h et la distance totale de 20 km. La vitesse moyenne $v$ vaut

$$v=\frac{20}{7}\,\text{km/h}$$

$$v\approx 2{,}86\,\text{km/h}$$

Cette vitesse est inférieure à 4 km/h. **La famille ne satisfait donc pas le critère retenu pour un randonneur expérimenté.**

## Exercice 7 (14 points)

### Q1

#### Solution

On compte un remplissage et le fonctionnement quotidien de la pompe sur les quatre mois. Les coûts sont exprimés en euros.

Le diamètre de la piscine est de 260 cm et la hauteur de l’eau de 65 cm. Le rayon $r$ vaut 1,30 m et la hauteur d’eau $h$ vaut 0,65 m. Le volume d’eau $V$ vérifie

$$V=\pi r^2 h$$

$$V=(\pi\times 1{,}30^2\times 0{,}65)\,\text{m}^3$$

$$V=1{,}0985\pi\,\text{m}^3$$

Soit $V\approx 3{,}451\,\text{m}^3$.

Le coût de l’eau est donné par

$$C_{\text{eau}}=2{,}03\times 1{,}0985\pi$$

Soit $C_{\text{eau}}\approx 7{,}006$ €.

De juin à septembre inclus, le nombre de jours $N$ vérifie

$$N=30+31+31+30$$

$$N=122$$

L’énergie consommée par la pompe est obtenue en multipliant la consommation journalière par $N$.

$$E=(3{,}42\times 122)\,\text{kWh}$$

$$E=417{,}24\,\text{kWh}$$

Le coût de l’électricité est donné par

$$C_{\text{électricité}}=0{,}15\times 417{,}24$$

Soit $C_{\text{électricité}}=62{,}586$ €.

Le coût total $T$ de l’achat et du fonctionnement vaut

$$T=80+C_{\text{eau}}+C_{\text{électricité}}$$

$$T\approx 80+7{,}006+62{,}586$$

$$\boxed{T\approx 149{,}59}$$

**Le budget de 200 € est suffisant.**

## Bilan

Une même expression réduite établit l’égalité des deux périmètres pour tout $x$ et la forme factorisée du programme donne tous ses zéros. Dans les problèmes de mesure, les unités des données déterminent celles du résultat avant l’arrondi final.
