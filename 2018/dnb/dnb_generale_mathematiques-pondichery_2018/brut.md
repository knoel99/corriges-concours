# DNB Générale — Mathématiques — Pondichéry 2018 · Corrigé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | GPT-6.3 Astra | max · standard | non renseignée | — |
| Révision | Claude Haiku 5.5 | max · standard | 20/12/2026 | [voir le diff](https://github.com/knoel99/corriges-concours/commit/d9e32421e560bbdc76333bad432701ad16f85545#diff-7d75bca1a08b07cb5505be34a99dde110dc956704d78f5aaf4532711a868e63f) |

## Présentation du sujet

L’épreuve dure **2 h** et vaut **100 points**. La calculatrice est autorisée. Les sept exercices indépendants portent sur les probabilités, un pavage, un QCM, deux programmes de calcul, une simulation de lancers, une course à VTT et les triangles semblables.

Les repères Q1 à Q32 suivent l’ordre du sujet. Les numéros en gras reprennent la numérotation de chaque exercice.

## Exercice 1 (13 points)

### Q1
#### Solution
**1.** Les 13 cases numérotées de 0 à 12 sont équiprobables. Une seule porte le numéro 8.

$$\boxed{P(8)=\frac{1}{13}}$$

### Q2
#### Solution
**2.** Les numéros impairs sont 1, 3, 5, 7, 9 et 11. Il y a donc six cases favorables.

$$\boxed{P(\text{numéro impair})=\frac{6}{13}}$$

### Q3
#### Solution
**3.** Un nombre premier possède exactement deux diviseurs positifs. Le nombre 0 en a une infinité, 1 en a un seul et 9 en a trois. En écartant aussi les nombres pairs supérieurs à 2, on obtient les cinq numéros premiers 2, 3, 5, 7 et 11.

$$\boxed{P(\text{numéro premier})=\frac{5}{13}}$$

### Q4
#### Solution
**4.** On suppose les lancers indépendants. Après les deux arrêts sur le 9, chaque case garde donc sa probabilité au prochain lancer.

$$
\begin{aligned}
P(9)&=\frac{1}{13}\\
P(7)&=\frac{1}{13}
\end{aligned}
$$

**Non, les deux numéros ont autant de chances de sortir.**

## Exercice 2 (9 points)

### Q5
#### Solution
**1.** Tous les sommets du motif 1 se déplacent de la même distance, dans la même direction et le même sens, vers la droite et vers le haut. On obtient le motif 2 par **une translation**.

### Q6
#### Solution
**2.** Sur la figure 2, $[AB]$ correspond à un côté de carreau. Comme $AB=1$ cm, chaque carreau a une aire de 1 cm². Le carré central $AEHK$ contient quatre carreaux entiers. On compte trois demi-carreaux dans $LMNK$, trois dans $BCDE$ et un demi-carreau dans chacun des triangles $JHI$ et $HGF$.

$$
\begin{aligned}
\mathcal A&=\left(4+8\times\frac{1}{2}\right)\,\text{cm}^2\\
&=\boxed{8\,\text{cm}^2}
\end{aligned}
$$

### Q7
#### Solution
**3.** Une réduction de rapport $\frac{1}{2}$ multiplie les aires par le carré de ce rapport.

$$\left(\frac{1}{2}\right)^2=\frac{1}{4}$$

**Marie a tort. L’aire est divisée par 4** et passe ici de 8 cm² à 2 cm².

## Exercice 3 (9 points)

### Q8
#### Solution
**1. b** — La virgule se décale de quinze rangs vers la droite.

$$2{,}53\times 10^{15}=2\,530\,000\,000\,000\,000$$

### Q9
#### Solution
**2. a** — L’équateur est le parallèle de latitude $0^\circ$.

### Q10
#### Solution
**3. a** — La barre de fraction principale porte sur la somme entière.

$$
\begin{aligned}
\frac{\frac{2}{3}+\frac{5}{6}}{7}&=\left(\frac{4}{6}+\frac{5}{6}\right)\times\frac{1}{7}\\
&=\frac{9}{6}\times\frac{1}{7}\\
&=\boxed{\frac{3}{14}}
\end{aligned}
$$

## Exercice 4 (18 points)

### Q11
#### Solution
**1.** Corinne soustrait 3 à 1 puis élève la différence au carré.

$$
\begin{aligned}
1-3&=-2\\
(-2)^2&=(-2)\times(-2)\\
&=\boxed{4}
\end{aligned}
$$

### Q12
#### Solution
**2.** Le carré de $-5$ vaut 25 et son triple vaut $-15$. Tidjane obtient donc

$$
\begin{aligned}
B(-5)&=(-5)^2+3\times(-5)+7\\
&=25-15+7\\
&=\boxed{17}
\end{aligned}
$$

### Q13
#### Solution
**3.** Le nombre de départ est en B1. Pour le programme B, Lina saisit en B3 la formule **`=B1^2+3*B1+7`**. Avec $-3$ en B1, elle obtient bien 7 en B3. La recopie vers la droite remplace B1 par C1, puis D1, jusqu’à H1.

### Q14
#### Solution
**4. a.** On élève au carré la différence entre le nombre choisi et 3. Par double distributivité,

$$
\begin{aligned}
A(x)&=(x-3)^2\\
&=(x-3)(x-3)\\
&=x^2-3x-3x+9\\
&=\boxed{x^2-6x+9}
\end{aligned}
$$

### Q15
#### Solution
**4. b.** On ajoute au carré du nombre de départ le triple de ce nombre, puis 7.

$$\boxed{B(x)=x^2+3x+7}$$

### Q16
#### Solution
**4. c.** Les programmes donnent le même résultat lorsque leurs deux expressions sont égales. En retranchant $x^2$ aux deux membres, puis en regroupant les termes, on obtient successivement

$$
\begin{aligned}
x^2-6x+9&=x^2+3x+7\\
-6x+9&=3x+7\\
2&=9x\\
x&=\frac{2}{9}
\end{aligned}
$$

**Oui, l’unique nombre de départ est $\dfrac{2}{9}$.** Les deux programmes donnent alors le même résultat.

$$
\begin{aligned}
A\left(\frac{2}{9}\right)&=\left(-\frac{25}{9}\right)^2\\
&=\frac{625}{81}\\
B\left(\frac{2}{9}\right)&=\frac{4}{81}+\frac{2}{3}+7\\
&=\frac{625}{81}
\end{aligned}
$$

## Exercice 5 (20 points)

### Q17
#### Solution
**1.** La verticale passant par $F$ coupe l’axe des abscisses en $H$. Les coordonnées de $F$ donnent $OH=72$ mm et $HF=54$ mm. On applique le théorème de Pythagore dans le triangle $OHF$ rectangle en $H$, en exprimant les longueurs en millimètres.

$$
\begin{aligned}
OF^2&=OH^2+HF^2\\
&=72^2+54^2\\
&=5\,184+2\,916\\
&=8\,100
\end{aligned}
$$

La distance est positive, donc $\boxed{OF=90\,\text{mm}}$.

### Q18
#### Solution
**2.** La cible a pour centre $O$ et pour rayon 100 mm. Un point du bord est exclu. La condition est donc

$$\boxed{OF<100\,\text{mm}}$$

Le nombre cherché est donc **100 mm**, le rayon de la cible.

### Q19
#### Solution
**3. a.** La boucle de la ligne 3 répète 120 fois le choix d’une position aléatoire. Le programme simule **120 lancers**.

### Q20
#### Solution
**3. b.** La variable `score` est initialisée à 0 et augmente de 1 chaque fois que la cible est atteinte. Elle donne **le nombre de lancers réussis**.

### Q21
#### Solution
**3. c.**

```text
5  mettre [carré de OF] à (abscisse x × abscisse x) + (ordonnée y × ordonnée y)
6  mettre [distance] à (racine de [carré de OF])
7  si (distance < 100) alors
```

### Q22
#### Solution
**3. d.** Il y a 102 réussites sur 120 lancers. En divisant les deux termes par 6, on obtient la fréquence

$$
\begin{aligned}
f&=\frac{102}{120}\\
&=\boxed{\frac{17}{20}}
\end{aligned}
$$

La fraction est irréductible car 17 et 20 n’ont aucun diviseur commun autre que 1.

### Q23
#### Solution
**4.** Pour un disque de rayon $r$ et une plaque carrée de côté $c$, le quotient des aires admis dans le sujet donne

$$
\begin{aligned}
p&=\frac{\pi r^2}{c^2}\\
&=\frac{\pi\times100^2}{200^2}\\
&=\frac{10\,000\pi}{40\,000}\\
&=\frac{\pi}{4}\\
&\approx\boxed{0{,}79}
\end{aligned}
$$

## Exercice 6 (15 points)

### Q24
#### Solution
**1.** Au départ, à 0 min, la courbe coupe l’axe vertical un peu au-dessus de 50. On lit **environ 52 battements par minute**.

### Q25
#### Solution
**2.** Le point le plus haut de la courbe, vers la 29e minute, indique un maximum de **160 battements par minute**.

### Q26
#### Solution
**3.** De 9 h 33 à 10 h, il s’écoule 27 min, puis 26 min jusqu’à 10 h 26. La course a duré **53 min**.

### Q27
#### Solution
**4.** Pour une distance $d$ de 11 km et une durée $t$ de $\frac{53}{60}$ h, la vitesse moyenne vaut

$$
\begin{aligned}
v&=\frac{d}{t}\\
&=\frac{11}{53/60}\,\text{km/h}\\
&=\frac{660}{53}\,\text{km/h}\\
&\approx\boxed{12{,}5\,\text{km/h}}
\end{aligned}
$$

### Q28
#### Solution
**5.** L’effort soutenu correspond à une fréquence comprise entre 70 % et 85 % de la FCM de Chris, qui vaut 190 battements par minute. On obtient les deux limites suivantes en battements par minute.

$$
\begin{aligned}
0{,}70\times190&=133\\
0{,}85\times190&=161{,}5
\end{aligned}
$$

Le maximum observé de 160 est inférieur à 161,5. La courbe franchit le niveau 133 à la montée vers 8,5 min, puis à la descente vers 40,5 min. Elle reste entre les deux limites dans l’intervalle. Comme $40{,}5-8{,}5=32$, l’effort soutenu a duré **environ 32 min**.

## Exercice 7 (16 points)

### Q29
#### Solution
**1.** Construction en vraie grandeur, en conservant les traits de construction sur la copie.

1. Tracer le segment $[AB]$ horizontal de longueur **7 cm**, avec $B$ à droite de $A$.
2. Tracer en $A$ la perpendiculaire à $(AB)$.
3. En $B$, tracer au-dessus de $(AB)$ la demi-droite formant un angle de **30°** avec $[BA)$. Son intersection avec la perpendiculaire en $A$ est $C$.
4. Tracer la perpendiculaire à $(BC)$ passant par $A$. Elle coupe $[BC]$ en **$H$**. Coder les angles droits en $A$ et en $H$.

### Q30
#### Solution
**2.** Comme $H$ appartient à $[BC]$, l’angle $\widehat{ABH}$ mesure 30°. Dans le triangle $ABH$ rectangle en $H$, l’hypoténuse est $[AB]$. On a donc

$$
\begin{aligned}
\sin 30^\circ&=\frac{AH}{AB}\\
AH&=AB\times\sin 30^\circ\\
&=7\times\frac{1}{2}\,\text{cm}\\
&=\boxed{3{,}5\,\text{cm}}
\end{aligned}
$$

### Q31
#### Solution
**3.** L’angle $\widehat{BAC}$ est droit par hypothèse. L’angle $\widehat{AHC}$ est droit puisque $[AH]$ est la hauteur issue de $A$. De plus, les demi-droites $[CH)$ et $[CB)$ se confondent, donc $\widehat{HCA}=\widehat{BCA}$. Avec ces deux paires d’angles égaux, **les triangles $ABC$ et $HAC$ sont semblables.**

### Q32
#### Solution
**4.** L’angle droit en $A$ du grand triangle correspond à l’angle droit en $H$ du petit. Le sommet $C$ est commun aux deux triangles. Le sommet $B$ du grand triangle correspond donc à $A$ dans le petit. Le côté $[AB]$ a pour correspondant $[HA]$. Le coefficient de réduction vaut

$$
\begin{aligned}
k&=\frac{HA}{AB}\\
&=\frac{3{,}5}{7}\\
&=\boxed{\frac{1}{2}}
\end{aligned}
$$

## Bilan

- **Exercices 1 à 3.** Les probabilités demandées sont successivement $\frac{1}{13}$, $\frac{6}{13}$ et $\frac{5}{13}$. Les numéros 9 et 7 restent équiprobables. Le motif de 8 cm² se répète par translation et sa réduction a une aire de 2 cm². Les réponses du QCM sont **1. b, 2. a, 3. a**.
- **Exercices 4 et 5.** Les deux programmes coïncident pour $\frac{2}{9}$. La cible est atteinte 102 fois en 120 lancers, soit une fréquence de $\frac{17}{20}$. La probabilité déduite des aires vaut environ 0,79.
- **Exercices 6 et 7.** Chris parcourt 11 km en 53 min, dont environ 32 min d’effort soutenu. Sa vitesse moyenne est d’environ 12,5 km/h. La hauteur $AH$ mesure 3,5 cm et le coefficient de réduction vaut $\frac{1}{2}$.
