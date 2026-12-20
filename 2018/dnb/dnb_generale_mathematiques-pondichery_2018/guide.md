# DNB Générale — Mathématiques — Pondichéry 2018 · Corrigé guidé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | GPT-6.3 Astra | max · standard | non renseignée | — |
| Révision | Claude Haiku 5.5 | max · standard | 20/12/2026 | [voir le diff](https://github.com/knoel99/corriges-concours/commit/d9e32421e560bbdc76333bad432701ad16f85545#diff-bb76a14ccd7c7f637ff9280c2ea0a6180273e881e0e0887752223a10364cc51c) |

## Présentation du sujet

L’épreuve dure **2 h** et vaut **100 points**. La calculatrice est autorisée. Les sept exercices sont indépendants. Les repères Q1 à Q32 distinguent les sous-questions et chaque solution reprend en gras le numéro du sujet.

| Exercice | Repères | Travail demandé |
|---|---|---|
| 1 | Q1 à Q4 | Dénombrer les cases favorables sur un plateau |
| 2 | Q5 à Q7 | Reconnaître une transformation et calculer une aire sur quadrillage |
| 3 | Q8 à Q10 | QCM sur les puissances de 10, la latitude et les fractions |
| 4 | Q11 à Q16 | Passer de deux programmes de calcul à une formule de tableur et à une équation |
| 5 | Q17 à Q23 | Calculer une distance, compléter un programme et comparer fréquence et probabilité |
| 6 | Q24 à Q28 | Lire une courbe, convertir une durée et calculer des pourcentages |
| 7 | Q29 à Q32 | Construire un triangle, utiliser le sinus et reconnaître des triangles semblables |

**Gestion du temps.** Prévoir 30 min pour les exercices 1 à 3, 45 min pour les exercices 4 et 5, puis 35 min pour les deux derniers. Garder 10 min pour la relecture. Les exercices 1, 4 et 6 commencent par des questions rapides. Réserver du temps pour l’équation de Q16 et le choix des côtés correspondants en Q32.

## Exercice 1 (13 points)

**Rappel de cours.** Des issues sont équiprobables si elles ont toutes la même chance de se produire. Dans ce cas, pour un événement $E$,

$$P(E)=\frac{\text{nombre d’issues favorables à }E}{\text{nombre total d’issues}}$$

### Q1
> [!INDICATION]
> Compter les cases en partant de 0. Combien d’entre elles portent le numéro recherché ?

#### Solution
**1.** Aux douze cases numérotées de 1 à 12 s’ajoute la case 0. Une seule des treize cases équiprobables porte le numéro 8.

$$\boxed{P(8)=\frac{1}{13}}$$

### Q2
> [!INDICATION]
> Parcourir les numéros du plateau de deux en deux à partir du premier impair.

#### Solution
**2.** Les numéros 1, 3, 5, 7, 9 et 11 donnent six issues favorables sur treize.

$$\boxed{P(\text{numéro impair})=\frac{6}{13}}$$

> [!METHODE]
> Vérifier en comptant les cases paires. Avec le zéro, il y en a sept, ce qui donne bien treize cases en tout.

### Q3
> [!INDICATION]
> Un nombre premier possède exactement deux diviseurs positifs distincts. Tester à part 0, 1 et 2, puis examiner les autres nombres.

#### Solution
**3.** Tout entier positif non nul divise 0, tandis que 1 n’a qu’un diviseur positif. On écarte donc 0 et 1.

Le seul nombre premier pair est 2, car tout nombre pair supérieur à 2 a au moins trois diviseurs positifs. Parmi les impairs supérieurs à 1 du plateau, seul 9 est à écarter car $9=3\times3$.

Il reste les cinq nombres premiers 2, 3, 5, 7 et 11. Ainsi,

$$\boxed{P(\text{numéro premier})=\frac{5}{13}}$$

### Q4
> [!INDICATION]
> Que changent les résultats précédents aux conditions du prochain lancer ?

#### Solution
**4.** On suppose les lancers indépendants. Même après deux arrêts sur le 9, le plateau offre treize cases équiprobables, dont une pour chaque numéro comparé.

$$
\begin{aligned}
P(9)&=\frac{1}{13}\\
P(7)&=\frac{1}{13}
\end{aligned}
$$

**Non, le 9 a exactement autant de chances de sortir que le 7.**

> [!PIEGE]
> Les deux premiers résultats sont déjà connus. Multiplier les probabilités des trois lancers reviendrait à calculer la probabilité d’une série entière, alors que la question ne porte que sur le prochain lancer.

## Exercice 2 (9 points)

La figure 1 sert à comparer deux motifs. La figure 2 fournit le quadrillage pour calculer l’aire d’un motif.

### Q5
> [!INDICATION]
> Comparer les déplacements de la pointe du haut et de la pointe du bas entre les deux motifs.

#### Solution
**1.** Tous les sommets se déplacent comme la pointe du haut, de la même distance vers la droite et de la même distance vers le haut. Le motif 2 s’obtient par **une translation**.

### Q6
> [!INDICATION]
> Repérer le carré central et compter les intervalles du quadrillage le long de son côté.

> [!INDICATION]
> Une diagonale partage un carreau en deux triangles de même aire. Compter les morceaux sur chacun des quatre côtés du carré central.

#### Solution
**2.** Puisque $AB=1$ cm, chaque carreau a une aire de 1 cm². Le carré central a deux carreaux de côté.

| Partie du motif | Décompte sur le quadrillage | Aire en cm² |
|---|---|---:|
| Carré central $AEHK$ | 4 carreaux entiers | 4 |
| Partie gauche $LMNK$ | 3 demi-carreaux | 1,5 |
| Partie basse $BCDE$ | 3 demi-carreaux | 1,5 |
| Triangle du haut $JHI$ | 1 demi-carreau | 0,5 |
| Triangle de droite $HGF$ | 1 demi-carreau | 0,5 |

Les huit demi-carreaux forment quatre carreaux de plus.

$$
\begin{aligned}
\mathcal A&=\left(4+8\times\frac{1}{2}\right)\,\text{cm}^2\\
&=\boxed{8\,\text{cm}^2}
\end{aligned}
$$

> [!METHODE]
> Pour vérifier l’aire de $LMNK$, partir du triangle rectangle $LAK$ d’aire 2 cm² et retirer le triangle $MAN$ d’aire 0,5 cm². On retrouve 1,5 cm².

### Q7
> [!INDICATION]
> Dessiner un carré de deux carreaux de côté et réduire son côté de moitié. Comparer les nombres de carreaux couverts.

#### Solution
**3.** Si les longueurs sont multipliées par $k$, les aires sont multipliées par $k^2$. Dans un rectangle, par exemple, la longueur et la largeur sont chacune multipliées par $k$.

Ici, le coefficient qui multiplie l’aire vaut

$$\left(\frac{1}{2}\right)^2=\frac{1}{4}$$

Le motif réduit a donc pour aire

$$8\,\text{cm}^2\times\frac{1}{4}=\boxed{2\,\text{cm}^2}$$

**Marie a tort. L’aire est divisée par 4.**

## Exercice 3 (9 points)

Sur la copie, il suffit d’indiquer le numéro de chaque question et la lettre choisie.

### Q8
> [!INDICATION]
> Dans quel sens déplacer la virgule ? Tenir compte des chiffres déjà écrits après elle.

#### Solution
**1. b** — Multiplier par $10^{15}$ décale la virgule de quinze rangs vers la droite. Deux rangs donnent 253. Il reste treize zéros à écrire.

$$\boxed{2{,}53\times10^{15}=2\,530\,000\,000\,000\,000}$$

### Q9
> [!INDICATION]
> D’où mesure-t-on les latitudes vers le nord et vers le sud ?

#### Solution
**2. a** — La latitude mesure un écart angulaire par rapport à l’équateur. Cet écart vaut **0°** à l’équateur et 90° aux pôles.

### Q10
> [!INDICATION]
> Repérer la grande barre de fraction. Réduire les fractions du numérateur au même dénominateur.

> [!INDICATION]
> Diviser par un entier non nul revient à multiplier par son inverse. Garder les fractions exactes.

#### Solution
**3. a** — On calcule le numérateur en écrivant les deux fractions en sixièmes.

$$
\begin{aligned}
\frac{2}{3}+\frac{5}{6}&=\frac{4}{6}+\frac{5}{6}\\
&=\frac{9}{6}\\
&=\frac{3}{2}
\end{aligned}
$$

On divise ensuite le résultat par 7.

$$
\begin{aligned}
\frac{\frac{2}{3}+\frac{5}{6}}{7}&=\frac{3}{2}\times\frac{1}{7}\\
&=\boxed{\frac{3}{14}}
\end{aligned}
$$

> [!PIEGE]
> La proposition c est une approximation. Multipliée par 14, elle donne 2,999 999 996. La fraction exacte donne 3.

## Exercice 4 (18 points)

Pour chaque programme, suivre ce qui arrive au nombre choisi. Le tableur permet de contrôler plusieurs essais. Le calcul littéral permet ensuite de comparer les résultats pour tout nombre de départ.

### Q11
> [!INDICATION]
> Mettre le résultat de la soustraction entre parenthèses avant de l’élever au carré.

#### Solution
**1.** Corinne part de 1, soustrait 3, puis multiplie la différence obtenue par elle-même.

$$
\begin{aligned}
1-3&=-2\\
(-2)^2&=(-2)\times(-2)\\
&=\boxed{4}
\end{aligned}
$$

### Q12
> [!INDICATION]
> Quels sont les signes du carré et du triple du nombre choisi par Tidjane ?

#### Solution
**2.** Les deux facteurs du carré sont négatifs. Dans le calcul du triple, un seul facteur est négatif.

$$
\begin{aligned}
(-5)^2&=25\\
3\times(-5)&=-15
\end{aligned}
$$

En ajoutant le triple au carré, puis 7, on obtient

$$25-15+7=\boxed{17}$$

### Q13
> [!INDICATION]
> Dans la colonne B, quelle cellule contient le nombre de départ ? Utiliser deux fois sa référence.

#### Solution
**3.** La cellule B1 contient le nombre choisi. Son carré s’écrit `B1^2` et son triple `3*B1`. On saisit en B3 **`=B1^2+3*B1+7`**.

À la recopie, la référence relative B1 devient C1 en C3, puis D1 en D3, jusqu’à H1 en H3.

> [!METHODE]
> Tester deux colonnes. Pour $-3$, la somme $9-9+7$ donne bien 7 en B3. Pour $-2$, la somme $4-6+7$ donne bien 5 en C3.

### Q14
> [!INDICATION]
> Réécrire le carré sous forme d’un produit et effectuer les quatre multiplications.

#### Solution
**4. a.** Si Zoé choisit $x$, le premier résultat est $x-3$. On applique la double distributivité.

$$
\begin{aligned}
A(x)&=(x-3)^2\\
&=(x-3)(x-3)\\
&=x^2-3x-3x+9\\
&=\boxed{x^2-6x+9}
\end{aligned}
$$

> [!PIEGE]
> Les deux produits de $x$ par $-3$ s’ajoutent. Oublier l’un d’eux change le coefficient de $x$.

### Q15
> [!INDICATION]
> Le triple porte-t-il sur le nombre de départ ou sur le résultat intermédiaire ?

#### Solution
**4. b.** Le carré du nombre de départ est $x^2$. On lui ajoute le triple $3x$, puis 7. On obtient

$$\boxed{B(x)=x^2+3x+7}$$

### Q16
> [!INDICATION]
> Égaler les expressions de Q14 et Q15. Quel terme peut-on soustraire des deux côtés ?

> [!INDICATION]
> Regrouper les termes en $x$ dans un membre et les nombres seuls dans l’autre. Les essais de Lina ne couvrent que sept entiers.

#### Solution
**4. c.** On cherche les nombres pour lesquels $A(x)=B(x)$. On soustrait $x^2$ aux deux membres, on ajoute $6x$, puis on retranche 7.

$$
\begin{aligned}
x^2-6x+9&=x^2+3x+7\\
-6x+9&=3x+7\\
9&=9x+7\\
2&=9x
\end{aligned}
$$

La division par 9 donne **une unique solution**.

$$\boxed{x=\frac{2}{9}}$$

On peut vérifier en reprenant les deux programmes de départ.

$$
\begin{aligned}
A\left(\frac{2}{9}\right)&=\left(-\frac{25}{9}\right)^2\\
&=\frac{625}{81}\\
B\left(\frac{2}{9}\right)&=\frac{4}{81}+\frac{2}{3}+7\\
&=\frac{4+54+567}{81}\\
&=\frac{625}{81}
\end{aligned}
$$

## Exercice 5 (20 points)

**Rappel de cours.** Dans un triangle rectangle, le carré de la longueur de l’hypoténuse est égal à la somme des carrés des longueurs des deux autres côtés. Le programme applique ce théorème à chaque position tirée au hasard.

### Q17
> [!INDICATION]
> Placer $H$ à la verticale de $F$ sur l’axe des abscisses. Lire les longueurs des côtés de l’angle droit.

#### Solution
**1.** L’abscisse de $F$ donne $OH=72$ mm. Son ordonnée donne $HF=54$ mm. Dans le triangle $OHF$ rectangle en $H$, on applique le théorème de Pythagore avec les longueurs en millimètres.

$$
\begin{aligned}
OF^2&=OH^2+HF^2\\
&=72^2+54^2\\
&=5\,184+2\,916\\
&=8\,100
\end{aligned}
$$

Une longueur est positive ou nulle. On prend donc la racine carrée de 8 100.

$$\boxed{OF=90\,\text{mm}}$$

### Q18
> [!INDICATION]
> Que dit l’énoncé d’un point situé exactement sur le cercle ?

#### Solution
**2.** Le rayon vaut 100 mm. Une pointe à cette distance du centre touche le bord et le lancer est manqué. L’inégalité doit donc être stricte.

$$\boxed{OF<100\,\text{mm}}$$

Le nombre cherché est donc **100 mm**, le rayon de la cible.

### Q19
> [!INDICATION]
> Quel bloc commande le nombre de passages à la ligne qui choisit les coordonnées ?

#### Solution
**3. a.** La ligne 3 indique `répéter 120 fois`. À chaque passage, les deux coordonnées choisies à la ligne 4 déterminent un seul point $F$. La simulation porte sur **120 lancers**.

### Q20
> [!INDICATION]
> Lire la valeur initiale de `score` et chercher quand la ligne 8 s’exécute.

#### Solution
**3. b.** Le programme initialise `score` à 0. Il lui ajoute 1 chaque fois que la pointe est à l’intérieur du disque et le laisse inchangé sinon. **`score` compte les réussites.**

### Q21
> [!INDICATION]
> Adapter le calcul de Q17 à toutes les positions. La ligne 5 calcule un carré. Quelle grandeur faut-il comparer au rayon ?

#### Solution
**3. c.** Les deux carrés sont $x^2$ et $y^2$, même si les coordonnées sont négatives. Leur somme donne $OF^2$. On en extrait la racine carrée avant le test. Seules ces trois lignes sont à recopier.

```text
5  mettre [carré de OF] à (abscisse x × abscisse x) + (ordonnée y × ordonnée y)
6  mettre [distance] à (racine de [carré de OF])
7  si (distance < 100) alors
```

> [!METHODE]
> Tester le point de Q17, à 90 mm du centre, puis le point d’abscisse 100 et d’ordonnée 0. Seul le premier doit faire augmenter le score.

### Q22
> [!INDICATION]
> Rapporter les réussites au nombre total de lancers. Chercher un diviseur commun.

#### Solution
**3. d.** La fréquence est le quotient du nombre de réussites par le nombre d’essais. On simplifie ici la fraction par 6.

$$
\begin{aligned}
f&=\frac{102}{120}\\
&=\frac{6\times17}{6\times20}\\
&=\boxed{\frac{17}{20}}
\end{aligned}
$$

Le nombre 17 est premier et ne divise pas 20. La fraction est donc irréductible.

### Q23
> [!INDICATION]
> Calculer l’aire de chaque figure. Conserver $\pi$ dans le quotient jusqu’au dernier calcul.

#### Solution
**4.** Un disque de rayon $r$ a pour aire $\pi r^2$. Un carré de côté $c$ a pour aire $c^2$. Les aires en mm² valent donc

$$
\begin{aligned}
\mathcal A_{\text{cible}}&=\pi\times100^2\\
&=10\,000\pi\\
\mathcal A_{\text{plaque}}&=200^2\\
&=40\,000
\end{aligned}
$$

On utilise le quotient admis par le sujet. Les unités d’aire se simplifient.

$$
\begin{aligned}
p&=\frac{10\,000\pi}{40\,000}\\
&=\frac{\pi}{4}\\
&\approx 0{,}7854
\end{aligned}
$$

Le chiffre des millièmes est 5. La probabilité arrondie au centième est **0,79**.

> [!PIEGE]
> La fréquence de 0,85 peut changer d’une simulation à l’autre. La probabilité déduite des aires reste la même.

## Exercice 6 (15 points)

Sur le quadrillage du graphique, un intervalle représente 5 min horizontalement et 10 battements par minute verticalement.

### Q24
> [!INDICATION]
> Lire l’ordonnée du point d’abscisse 0.

#### Solution
**1.** La courbe démarre juste au-dessus de 50, à peu près au cinquième de l’intervalle entre 50 et 60. On lit **environ 52 battements par minute**.

### Q25
> [!INDICATION]
> Du sommet le plus haut, suivre l’horizontale jusqu’à l’axe des ordonnées.

#### Solution
**2.** Vers 29 min, la courbe atteint son sommet le plus élevé. On lit **160 battements par minute**.

### Q26
> [!INDICATION]
> Compter séparément les minutes avant et après 10 h.

#### Solution
**3.** De 9 h 33 à 10 h, il s’écoule $60-33$ minutes, soit 27 min. Chris roule encore 26 min jusqu’à 10 h 26.

$$(27+26)\,\text{min}=\boxed{53\,\text{min}}$$

### Q27
> [!INDICATION]
> Quelle unité de durée faut-il pour obtenir une vitesse en kilomètres par heure ?

#### Solution
**4.** On divise la distance totale $d$ par la durée totale $t$. Une heure contient 60 min, donc les 53 min de course représentent $\frac{53}{60}$ h.

$$
\begin{aligned}
v&=\frac{d}{t}\\
&=\frac{11}{53/60}\,\text{km/h}\\
&=\frac{11\times60}{53}\,\text{km/h}\\
&\approx 12{,}453\,\text{km/h}
\end{aligned}
$$

La vitesse moyenne arrondie au dixième est bien **12,5 km/h**.

> [!PIEGE]
> Une durée de 0,53 h correspond à $0{,}53\times60$ minutes, soit 31,8 min. Garder la fraction $\frac{53}{60}$ jusqu’au bout du calcul.

### Q28
> [!INDICATION]
> Appliquer les deux pourcentages du tableau à la FCM donnée à la question 5.

> [!INDICATION]
> Tracer les deux horizontales obtenues. Repérer quand la courbe entre dans cette bande et quand elle en sort.

#### Solution
**5.** L’effort soutenu se situe entre 70 % et 85 % de la FCM de Chris. Avec une FCM de 190 battements par minute, on obtient les seuils suivants dans la même unité.

$$
\begin{aligned}
\frac{70}{100}\times190&=133\\
\frac{85}{100}\times190&=161{,}5
\end{aligned}
$$

Le maximum de 160 reste sous la limite haute. Il suffit donc de suivre l’horizontale de niveau 133, un peu au-dessus de la ligne 130.

- À la montée, la courbe franchit ce niveau entre 8 et 9 min, vers **8,5 min**.
- Elle reste au-dessus, même lors du creux vers 34 min.
- À la descente, elle le franchit entre 40 et 41 min, vers **40,5 min**.

On soustrait les instants lus sur l’axe horizontal, en minutes.

$$40{,}5-8{,}5=32$$

L’effort soutenu a donc duré **environ 32 min**.

## Exercice 7 (16 points)

La figure du sujet n’est pas à l’échelle. On utilise les mesures données dans le texte pour reconstruire le triangle.

### Q29
> [!INDICATION]
> Une fois le côté de longueur connue tracé, quelles contraintes en $A$ et en $B$ permettent de placer $C$ ?

> [!INDICATION]
> Par quel sommet passe la hauteur demandée ? À quel côté est-elle perpendiculaire ?

#### Solution
**1.** Construction en vraie grandeur à la règle, à l’équerre et au rapporteur.

1. Tracer $[AB]$ de **7 cm**, horizontalement, avec $A$ à gauche.
2. À l’équerre, tracer la perpendiculaire à $(AB)$ passant par $A$.
3. Centrer le rapporteur en $B$ avec le zéro sur $[BA)$. Marquer **30°** au-dessus du segment. La demi-droite issue de $B$ passant par cette marque coupe la perpendiculaire en $C$.
4. Faire glisser l’équerre le long de $(BC)$ pour tracer la perpendiculaire passant par $A$. Elle coupe $[BC]$ en $H$.

Coder les angles droits en $A$ et en $H$. **Laisser les traits de construction apparents.**

> [!METHODE]
> Pour contrôler le tracé, utiliser la tangente dans le triangle $ABC$ rectangle en $A$. La longueur $AC$ vaut $7\times\tan 30^\circ$ en centimètres. On doit donc mesurer environ 4,04 cm entre $A$ et $C$.

### Q30
> [!INDICATION]
> Chercher le triangle rectangle qui contient $[AH]$ et le segment de 7 cm.

> [!INDICATION]
> Repérer l’hypoténuse et le côté opposé à l’angle en $B$. Quel rapport trigonométrique les relie ?

#### Solution
**2.** Comme $H$ appartient à $[BC]$, l’angle $\widehat{ABH}$ mesure 30°.

**Rappel de cours.** Dans un triangle rectangle, le sinus d’un angle aigu est le quotient de la longueur du côté opposé par celle de l’hypoténuse.

Dans le triangle $ABH$, rectangle en $H$, le côté $[AH]$ est opposé à l’angle de 30°. L’hypoténuse est $[AB]$. On obtient

$$
\begin{aligned}
\sin 30^\circ&=\frac{AH}{AB}\\
AH&=AB\times\sin 30^\circ\\
&=7\times\frac{1}{2}\,\text{cm}\\
&=\boxed{3{,}5\,\text{cm}}
\end{aligned}
$$

> [!METHODE]
> L’hypoténuse est en face de l’angle droit. Dans $ABC$, c’est $[BC]$. Dans $ABH$, c’est $[AB]$.

### Q31
> [!INDICATION]
> Comparer les angles droits, puis les angles en $C$.

#### Solution
**3.** Le triangle $ABC$ est rectangle en $A$. Le triangle $HAC$ est rectangle en $H$ puisque $[AH]$ est une hauteur. Ainsi,

$$\widehat{BAC}=\widehat{AHC}$$

Les demi-droites $[CH)$ et $[CB)$ coïncident. Les deux triangles ont donc le même angle en $C$.

$$\widehat{BCA}=\widehat{HCA}$$

Les troisièmes angles sont alors égaux puisque la somme des angles d’un triangle vaut 180°. **Les triangles $ABC$ et $HAC$ sont semblables.**

### Q32
> [!INDICATION]
> Associer les sommets de même angle avant de choisir les longueurs à diviser. Pour une réduction, le quotient doit être inférieur à 1.

#### Solution
**4.** Les angles droits et l’angle commun en $C$ permettent d’associer les sommets.

| Triangle | Angle droit | Angle de 30° | Angle de 60° |
|---|---|---|---|
| Grand triangle $ABC$ | $A$ | $B$ | $C$ |
| Petit triangle $HAC$ | $H$ | $A$ | $C$ |

Au côté $[AB]$ du grand triangle correspond donc le côté $[HA]$ du petit. On divise la longueur réduite par la longueur initiale.

$$
\begin{aligned}
k&=\frac{HA}{AB}\\
&=\frac{3{,}5}{7}\\
&=\boxed{\frac{1}{2}}
\end{aligned}
$$

## Bilan

- **Choisir le bon quotient.** Comparer les nombres de cases pour le plateau, les aires pour la cible et les effectifs pour la simulation.
- **Contrôler un calcul littéral.** La référence B1 du tableur joue le même rôle que $x$. Tester une valeur connue permet de repérer une erreur de signe dans une formule.
- **Lire une durée.** Placer les seuils sur l’axe vertical et lire les temps de franchissement sur l’axe horizontal. Vérifier que la courbe reste entre les seuils pendant tout l’intervalle.
- **Relier les exercices 2 et 7.** Dans les deux réductions, les longueurs sont divisées par 2. L’aire du triangle $HAC$ vaut donc le quart de celle du triangle $ABC$.
