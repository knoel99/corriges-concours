# DNB Générale — Mathématiques — Amérique du Nord 2025 · Corrigé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | mistral-large-4 | high · vitesse non renseignée | non renseignée | — |
| Révision | GPT-6.3 Astra | max · standard | 12/12/2026 | [voir le diff](https://github.com/knoel99/corriges-concours/commit/28dd806377bf36780a714624d0a567f849383821#diff-f8d97e17f22ad15ceccd06dcc77dade02119664c25983bf1d2cc0207c7d64d68) |

## Présentation du sujet

Épreuve de mathématiques du diplôme national du brevet (DNB), série générale, session 2025 — sujet d'Amérique du Nord (code 25GENMATAN1, durée 2 h 00, 100 points, 8 pages). L'usage de la calculatrice avec le mode examen activé est autorisé (calculatrice « type collège » également), l'utilisation du dictionnaire est interdite. Le sujet comporte **cinq exercices indépendants de 20 points**, que le candidat peut traiter dans l'ordre de son choix :

- **Exercice 1** — cinq situations indépendantes : probabilité dans une urne, décomposition en produit de facteurs premiers, pourcentage d'augmentation, agrandissement et aires, statistiques (moyenne et médiane d'une série) ;
- **Exercice 2** — géométrie dans le plan : théorème de Pythagore, parallélisme (angles alternes-internes), théorème de Thalès, trigonométrie dans le triangle rectangle, aire d'un triangle ;
- **Exercice 3** — deux programmes de calcul : vérification sur des exemples, expression littérale, équation ;
- **Exercice 4** — proportionnalité, lecture graphique sur une courbe distance-temps, vitesse moyenne, durées et distances à vitesse constante ;
- **Exercice 5** — programmation par blocs (type Scratch) : association script/figure, tracé d'un losange, lecture de script, probabilité, fréquence expérimentale.

## Exercice 1 (20 points) — cinq situations indépendantes

### Q1
#### Solution

Situation 1. L'urne contient 40 boules, dont 20 vertes ; le tirage est équiprobable. La probabilité d'obtenir une boule verte est le quotient de l'effectif favorable par l'effectif total :

$$
\begin{aligned}
P(\text{boule verte}) &= \frac{20}{40}\\
&= \boxed{\frac{1}{2}}.
\end{aligned}
$$

**La probabilité d'obtenir une boule verte est $\frac{1}{2}$, soit 0,5, soit 50 %.**

### Q2
#### Solution

Situation 2. Décomposition en produit de facteurs premiers de 1050 :

$$
\begin{aligned}
1050 &= 105 \times 10\\
&= 3 \times 5 \times 7 \times 2 \times 5\\
&= \boxed{2 \times 3 \times 5^2 \times 7}.
\end{aligned}
$$

### Q3
#### Solution

Situation 3. Augmenter un prix de 14 % revient à le multiplier par le coefficient multiplicateur $1 + \frac{14}{100} = 1{,}14$ :

$$
\begin{aligned}
25 \times 1{,}14 &= \boxed{28{,}50}.
\end{aligned}
$$

**Le prix de l'article après augmentation est 28,50 €.**

### Q4
#### Solution

Situation 4. Lors d'un agrandissement de coefficient $k$, les longueurs sont multipliées par $k$ et les aires par $k^2$. Ici $k = 2{,}5$ et l'aire du polygone 1 vaut 7,5 cm² :

$$
\begin{aligned}
\mathcal{A}_2 &= k^2 \times \mathcal{A}_1\\
&= 2{,}5^2 \times 7{,}5\\
&= 6{,}25 \times 7{,}5\\
&= \boxed{46{,}875\ \text{cm}^2}.
\end{aligned}
$$

### Q5a
#### Solution

Situation 5, question a. L'effectif total de la classe est :

$$
n = 2+4+2+5+2+4+6+5 = 30.
$$

La somme des tailles (en cm) vaut :

$$
\begin{aligned}
S &= 152\times 2 + 157\times 4 + 160\times 2 + 162\times 5 + 165\times 2 + 170\times 4 + 174\times 6 + 180\times 5\\
&= 5\,016.
\end{aligned}
$$

La moyenne des tailles est :

$$
\begin{aligned}
\bar{x} &= \frac{S}{n}\\
&= \frac{5\,016}{30}\\
&= \boxed{167{,}2\ \text{cm}}.
\end{aligned}
$$

### Q5b
#### Solution

Situation 5, question b. L'effectif total $n = 30$ est pair : après tri par ordre croissant, la médiane est la moyenne des 15e et 16e valeurs. Les effectifs cumulés sont 2, 6, 8, 13, 15, 19, 25, 30 : la 15e valeur vaut 165 cm et la 16e valeur vaut 170 cm.

$$
\begin{aligned}
\text{Médiane} &= \frac{165 + 170}{2}\\
&= \boxed{167{,}5\ \text{cm}}.
\end{aligned}
$$

## Exercice 2 (20 points) — géométrie

Données de l'énoncé : les points A, B, E et M sont alignés ; les points A, C et D sont alignés ; le triangle ADE est rectangle en E ; le triangle ABC est rectangle en B ; AD = 70 m ; BC = 30 m ; AC = 50 m ; $\widehat{DME} = 60^\circ$. Sur la figure, les points E, M, A, B sont alignés dans cet ordre, de même que les points D, A, C.

### Q1
#### Solution

Le triangle ABC est rectangle en B : d'après le **théorème de Pythagore**, le carré de l'hypoténuse [AC] est la somme des carrés des deux autres côtés.

$$
\begin{aligned}
AB^2 + BC^2 &= AC^2\\
AB^2 &= AC^2 - BC^2\\
&= 50^2 - 30^2\\
&= 2\,500 - 900\\
&= 1\,600.
\end{aligned}
$$

$$
AB = \sqrt{1\,600} = \boxed{40\ \text{m}}.
$$

### Q2
#### Solution

Sur la figure, A appartient aux segments [BE] et [CD]. Les angles $\widehat{BAC}$ et $\widehat{EAD}$ sont donc opposés par le sommet A et sont égaux. De plus $\widehat{ABC} = \widehat{AED} = 90^\circ$ (triangles rectangles). En utilisant le fait que la somme des angles de chaque triangle vaut 180°, on obtient

$$
\begin{aligned}
\widehat{ACB} &= 180^\circ - 90^\circ - \widehat{BAC}\\
&= 90^\circ - \widehat{EAD}\\
&= \widehat{ADE}.
\end{aligned}
$$

Les angles $\widehat{ACB}$ et $\widehat{ADE}$, égaux, sont des **angles alternes-internes** formés par les droites (BC) et (DE) avec la sécante (AD) (les points C, A, D sont alignés). Deux droites coupées par une sécante qui forment des angles alternes-internes égaux sont parallèles :

$$
\boxed{\text{Les droites (BC) et (DE) sont parallèles.}}
$$

### Q3
#### Solution

Les points B, A, E sont alignés, les points C, A, D sont alignés, et (BC) ∥ (DE) d'après la Q2. D'après le **théorème de Thalès** appliqué au triangle AED :

$$
\frac{BC}{DE} = \frac{AC}{AD}.
$$

Donc :

$$
\begin{aligned}
DE &= BC \times \frac{AD}{AC}\\
&= 30 \times \frac{70}{50}\\
&= 30 \times 1{,}4\\
&= \boxed{42\ \text{m}}.
\end{aligned}
$$

### Q4
#### Solution

Le triangle ADE est rectangle en E, donc d'après le théorème de Pythagore :

$$
\begin{aligned}
AE^2 + DE^2 &= AD^2\\
AE^2 &= 70^2 - 42^2\\
&= 4\,900 - 1\,764\\
&= 3\,136.
\end{aligned}
$$

$$
AE = \sqrt{3\,136} = 56\ \text{m}.
$$

Les points A, E, M sont alignés et $\widehat{AED} = 90^\circ$ : le triangle DME est rectangle en E. Dans ce triangle rectangle en E, par rapport à l'angle $\widehat{DME} = 60^\circ$, le côté [DE] est le côté opposé et [EM] le côté adjacent, donc :

$$
\tan(60^\circ) = \frac{DE}{EM}.
$$

$$
\begin{aligned}
EM &= \frac{DE}{\tan(60^\circ)}\\
&= \frac{42}{\sqrt{3}}\\
&= 14\sqrt{3}\\
&\approx \boxed{24{,}2\ \text{m}}.
\end{aligned}
$$

En calculant directement $\frac{42}{\tan(60^\circ)}$ en mode degrés, on obtient $EM \approx 24{,}2487$ m. Le chiffre des centièmes est 4, donc l'arrondi au dixième est bien 24,2 m.

### Q5
#### Solution

D'après la figure, M est entre E et A. On a donc $AM = AE - EM = 56 - 14\sqrt{3}$ m. La droite (DE) est perpendiculaire à (AM) car $\widehat{AED} = 90^\circ$. La hauteur issue de D relative à la base [AM] a pour longueur DE, même si son pied E se trouve sur le prolongement de [AM]. On conserve la valeur exacte de EM pour calculer l'aire.

$$
\begin{aligned}
\mathcal{A}_{AMD} &= \frac{1}{2} \times AM \times DE\\
&= \frac{1}{2} \times (56 - 14\sqrt{3}) \times 42\\
&= 1\,176 - 294\sqrt{3}\\
&\approx \boxed{666{,}8\ \text{m}^2}.
\end{aligned}
$$

Si l'on utilise dès la Q4 l'arrondi $EM \approx 24{,}2$ m, on obtient $AM \approx 31{,}8$ m et une aire approchée de $667{,}8$ m². L'écart vient de l'arrondi intermédiaire.

## Exercice 3 (20 points) — programmes de calcul

Programme A : choisir un nombre $x$ ; multiplier par 3 ; ajouter 15 ; diviser par 3 ; soustraire le nombre de départ.

### Q1
#### Solution

Avec le nombre choisi 4, le programme A calcule successivement :

$$
\begin{aligned}
R(4) &= \frac{4 \times 3 + 15}{3} - 4\\
&= \frac{12 + 15}{3} - 4\\
&= \frac{27}{3} - 4\\
&= 9 - 4\\
&= \boxed{5}.
\end{aligned}
$$

### Q2
#### Solution

Avec le nombre choisi $-2$ :

$$
\begin{aligned}
R(-2) &= \frac{(-2) \times 3 + 15}{3} - (-2)\\
&= \frac{-6 + 15}{3} + 2\\
&= \frac{9}{3} + 2\\
&= 3 + 2\\
&= \boxed{5}.
\end{aligned}
$$

### Q3
#### Solution

Soit $x$ le nombre choisi. Le programme A calcule $\frac{3x + 15}{3} - x$ :

$$
\begin{aligned}
R(x) &= \frac{3x + 15}{3} - x\\
&= x + 5 - x\\
&= \boxed{5}.
\end{aligned}
$$

Le résultat ne dépend pas du nombre $x$ : **le programme A donne toujours le même résultat, 5** ; l'affirmation est vraie.

### Q4
#### Solution

Le programme B soustrait séparément 1 et 6 au nombre choisi, multiplie les deux résultats puis ajoute 5. Il donne donc $B(x) = (x-1)(x-6)+5$. Pour 10, on obtient

$$
\begin{aligned}
B(10) &= (10-1)\times(10-6)+5\\
&= 9\times 4+5\\
&= \boxed{41}.
\end{aligned}
$$

### Q5
#### Solution

D'après la Q3, le programme A donne toujours 5. Les deux nombres pour lesquels les programmes A et B donnent des résultats identiques sont donc les solutions de l'équation :

$$
B(x) = 5.
$$

En remplaçant $B(x)$ par son expression puis en soustrayant 5 aux deux membres, on obtient

$$
\begin{aligned}
(x-1)(x-6)+5 &= 5\\
(x-1)(x-6) &= 0.
\end{aligned}
$$

Un produit est nul si et seulement si au moins un de ses facteurs est nul. Il faut donc que $x-1=0$ ou $x-6=0$. Les deux nombres cherchés sont **1 et 6**.

## Exercice 4 (20 points) — la course de Malo

Malo s'entraîne sur un parcours de 13,5 km. La courbe représente la distance parcourue en kilomètres en fonction du temps écoulé en minutes. Les questions 2 et 3 sont des lectures graphiques ; la question 4 dépend du point final de la courbe.

### Q1
#### Solution

Deux grandeurs sont proportionnelles si et seulement si la courbe qui représente l'une en fonction de l'autre est une **droite passant par l'origine**. Ici, la courbe n'est pas une droite (entre 30 et 40 min, la distance reste égale à 6,5 km alors qu’elle augmente avant et après cette pause), donc le rapport $\frac{\text{distance}}{\text{temps}}$ n'est pas constant :

$$
\boxed{\text{Non, le temps et la distance parcourue par Malo ne sont pas proportionnels.}}
$$

### Q2
#### Solution

**Méthode de lecture graphique** : on repère 20 min sur l'axe des abscisses, on monte verticalement jusqu'à la courbe, puis on lit horizontalement l'ordonnée correspondante (distance en km) sur l'axe des ordonnées. Au bout de 20 min, Malo a parcouru **4,5 km**.

### Q3
#### Solution

**Méthode de lecture graphique** : on repère 9 km sur l'axe des ordonnées, on avance horizontalement jusqu'à la courbe, puis on lit l'abscisse correspondante (temps en minutes) sur l'axe des abscisses. Malo a mis **50 min** pour parcourir les 9 premiers kilomètres.

### Q4
#### Solution

La vitesse moyenne est le quotient de la distance totale par la durée totale. Le dernier point de la courbe indique que Malo a parcouru 13,5 km en 80 min. On note $t$ la durée en minutes.

$$
v = \frac{13{,}5}{t}\ \text{km/min}.
$$

Pour exprimer le résultat en km/h, on multiplie par 60 :

$$
\begin{aligned}
v &= \frac{13{,}5}{t} \times 60\\
&= \frac{810}{80}\\
&= 10{,}125\ \text{km/h}\\
&\approx \boxed{10{,}1\ \text{km/h}}.
\end{aligned}
$$

### Q5a
#### Solution

À vitesse constante $v$, la durée pour parcourir 13,5 km est $t = \frac{13{,}5}{v}$ (en heures). Pour Louise ($v = 12$ km/h) :

$$
\begin{aligned}
t_L &= \frac{13{,}5}{12}\\
&= 1{,}125\ \text{h}\\
&= 67{,}5\ \text{min}.
\end{aligned}
$$

Pour Hillal ($v = 10$ km/h) :

$$
\begin{aligned}
t_H &= \frac{13{,}5}{10}\\
&= 1{,}35\ \text{h}\\
&= 81\ \text{min}.
\end{aligned}
$$

$$
\boxed{\text{C'est Louise qui franchit la ligne d'arrivée en premier (67,5 min contre 81 min).}}
$$

### Q5b
#### Solution

Lorsque Louise franchit la ligne d'arrivée, à l'instant $t_L = 1{,}125$ h, Hillal, qui court à 10 km/h, a parcouru :

$$
\begin{aligned}
d_H &= 10 \times 1{,}125\\
&= 11{,}25\ \text{km}.
\end{aligned}
$$

La distance qui sépare Louise (arrivée, 13,5 km) et Hillal est donc :

$$
\begin{aligned}
d &= 13{,}5 - 11{,}25\\
&= \boxed{2{,}25\ \text{km}}.
\end{aligned}
$$

## Exercice 5 (20 points) — programmation par blocs

Aucune justification n'est attendue. Partie 1 : les motifs (Q1–Q2) ; partie 2 : le script principal (Q3–Q6).

### Q1
#### Solution

Le **script 1** trace le triangle équilatéral du **dessin 2**. Le **script 2** trace l'hexagone régulier du **dessin 1**.

### Q2
#### Solution

Après le bloc « avancer de 30 pas » déjà présent dans la boucle, l'ordre est **B, C, A**.

1. **B** — tourner à gauche de 120°.
2. **C** — avancer de 30 pas.
3. **A** — tourner à gauche de 60°.

### Q3
#### Solution

Le bloc « aller à » fixe l'abscisse à $-200$ et l'ordonnée à $0$. Le point de départ a pour coordonnées $\boxed{(-200\,;\,0)}$.

### Q4
#### Solution

Les deux captures possibles sont les **n° 2 et 3**.

### Q5
#### Solution

Le nombre tiré est un entier au hasard parmi 1, 2 et 3 : les trois issues sont **équiprobables**. D'après le script principal, seul le tirage du nombre 3 conduit à l'affichage du message « Voici le dessin ! ». La probabilité cherchée est donc :

$$
\begin{aligned}
P(\text{Voici le dessin !}) &= \boxed{\frac{1}{3}}\\
&\approx 0{,}33.
\end{aligned}
$$

### Q6a
#### Solution

Sur 100 essais, le message « Voici le dessin ! » s'est affiché 40 fois. La fréquence d'affichage est :

$$
\begin{aligned}
f &= \frac{40}{100}\\
&= \boxed{0{,}4}.
\end{aligned}
$$

**La fréquence d'affichage de « Voici le dessin ! » est 0,4, soit 40 %.**

### Q6b
#### Solution

La fréquence observée (0,4) est une **fréquence expérimentale** : elle est calculée sur un échantillon de 100 essais et fluctue au hasard autour de la probabilité théorique ($\frac{1}{3} \approx 0{,}33$). Une autre série de 100 essais peut donner un autre effectif. Ici, la fréquence ne peut même pas valoir exactement $\frac{1}{3}$, car 100 n'est pas divisible par 3.

## Bilan

- **Exercice 1** : probabilité = effectif favorable / effectif total ($\frac{20}{40} = \frac{1}{2}$) ; décomposition en produit de facteurs premiers ($1050 = 2 \times 3 \times 5^2 \times 7$) ; augmentation de 14 % = multiplication par 1,14 (28,50 €) ; agrandissement de coefficient $k$ : les aires sont multipliées par $k^2$ (46,875 cm²) ; moyenne = somme des valeurs / effectif total (167,2 cm) ; médiane : effectif pair de 30, moyenne des 15e et 16e valeurs triées (167,5 cm).
- **Exercice 2** : Pythagore ($AB = 40$ m, puis $AE = 56$ m), angles alternes-internes égaux → (BC) ∥ (DE), théorème de Thalès ($DE = BC \times \frac{AD}{AC} = 42$ m), trigonométrie dans le triangle DME rectangle en E ($EM = \frac{DE}{\tan 60^\circ} = 14\sqrt{3} \approx 24{,}2$ m), aire de AMD = $\frac{1}{2} \times AM \times DE \approx 666{,}8$ m².
- **Exercice 3** : le programme A calcule $R(x) = \frac{3x+15}{3} - x = 5$ pour tout nombre $x$. Le programme B donne $B(10) = 41$. L’équation $B(x) = 5$ a pour solutions **1 et 6**.
- **Exercice 4** : la proportionnalité se reconnaît graphiquement (droite passant par l'origine) ; 4,5 km en 20 min et 9 km en 50 min ; vitesse moyenne = distance totale / durée totale (13,5 km en 80 min, soit environ 10,1 km/h) ; à vitesse constante, durée = distance / vitesse (Louise : 67,5 min, première ; Hillal : 81 min ; écart à l'arrivée : 2,25 km).
- **Exercice 5** : exécution pas à pas d'un script de type Scratch, tracé d'un losange (côtés de 30 pas, rotations de 60° et 120°), probabilité de tirer 3 ($\frac{1}{3}$), fréquence expérimentale ($\frac{40}{100} = 0{,}4$) et fluctuations d'une série d'essais à l'autre.
