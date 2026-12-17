# DNB Générale — Mathématiques — Amérique du Nord 2025 · Corrigé guidé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | mistral-large-4 | high · vitesse non renseignée | non renseignée | — |
| Révision | GPT-6.3 Astra | max · standard | 12/12/2026 | [voir le diff](https://github.com/knoel99/corriges-concours/commit/28dd806377bf36780a714624d0a567f849383821#diff-e38c0fb98d5aa5625b496dd91eb266ea8050f58be19a692f5ab8c7167c179cc5) |

## Présentation du sujet

Épreuve de mathématiques du diplôme national du brevet (DNB), série générale, session 2025 — sujet d'Amérique du Nord (code 25GENMATAN1, durée 2 h 00, 100 points, 8 pages). Calculatrice autorisée avec mode examen activé (ou « type collège »), dictionnaire interdit. Le sujet comporte **cinq exercices indépendants de 20 points**, à traiter dans l'ordre de son choix.

**Découpage et notions mobilisées** :

- **Exercice 1** (cinq situations indépendantes) : probabilité sur un effectif, décomposition en produit de facteurs premiers, coefficient multiplicateur d'une augmentation en pourcentage, agrandissement (aires multipliées par $k^2$), moyenne et médiane d'une série statistique ;
- **Exercice 2** (géométrie) : théorème de Pythagore, angles alternes-internes et parallélisme, théorème de Thalès, trigonométrie (tangente) dans le triangle rectangle, aire d'un triangle (½ × base × hauteur) ;
- **Exercice 3** (programmes de calcul) : exécution d'un programme, expression littérale d'un résultat en fonction du nombre de départ, équation ;
- **Exercice 4** (proportionnalité et vitesses) : lecture graphique sur une courbe distance-temps, vitesse moyenne, durée = distance / vitesse à vitesse constante ;
- **Exercice 5** (programmation par blocs, type Scratch) : exécution pas à pas d'un script, tracé d'un losange, probabilité d'un tirage équiprobable, fréquence expérimentale et fluctuations.

**Difficulté et gestion du temps** : 2 h pour 5 exercices de 20 points, soit environ 24 minutes par exercice. L'exercice 1 est une suite de calculs directs : on enchaîne sans s'arrêter. Dans l'exercice 2, conserver les longueurs DE, AE et EM pour le calcul de l'aire. Dans l'exercice 4, les Q2 et Q3 demandent une simple lecture graphique, sans justification. **Questions abordables à ne pas laisser passer** : toutes les situations de l'exercice 1, les Q1 à Q3 de l'exercice 2, les Q1 à Q3 de l'exercice 3, les Q2, Q3 et Q5 de l'exercice 4, les Q5 et Q6 de l'exercice 5.

## Exercice 1 (20 points) — cinq situations indépendantes

**Rappel de cours** : dans une situation d'équiprobabilité, la probabilité d'un événement est $\frac{\text{effectif favorable}}{\text{effectif total}}$. Pour augmenter un prix de $t\,\%$, on multiplie par $1 + \frac{t}{100}$.

Lors d'un agrandissement de coefficient $k$, les aires sont multipliées par $k^2$.

La moyenne d'une série est $\frac{\text{somme des valeurs}}{\text{effectif total}}$.

La médiane d'une série de $n$ valeurs triées est la valeur de rang $\frac{n+1}{2}$ si $n$ est impair, la moyenne des deux valeurs centrales si $n$ est pair.

### Q1
> [!INDICATION]
> Quelle est la probabilité d'un événement dans une expérience équiprobable ?

> [!INDICATION]
> Compter les boules vertes et les boules au total, puis faire le quotient.

#### Solution

Situation 1. L'urne contient 40 boules, dont 20 vertes ; le tirage est équiprobable. La probabilité d'obtenir une boule verte est le quotient de l'effectif favorable par l'effectif total :

$$
\begin{aligned}
P(\text{boule verte}) &= \frac{20}{40}\\
&= \boxed{\frac{1}{2}}.
\end{aligned}
$$

**La probabilité d'obtenir une boule verte est $\frac{1}{2}$, soit 0,5, soit 50 %.**

> [!METHODE]
> Probabilité = $\frac{\text{favorable}}{\text{total}}$ quand tous les tirages sont équiprobables (ici : boules indiscernables au toucher).

### Q2
> [!INDICATION]
> Décomposer 1050 en produit de facteurs premiers : commencer par les petits facteurs premiers (2, 3, 5…).

#### Solution

Situation 2 :

$$
\begin{aligned}
1050 &= 105 \times 10\\
&= 3 \times 5 \times 7 \times 2 \times 5\\
&= \boxed{2 \times 3 \times 5^2 \times 7}.
\end{aligned}
$$

> [!PIEGE]
> Ne pas oublier le deuxième facteur 5. On peut regrouper les deux facteurs en $5^2$. Vérifier en développant le produit $2 \times 3 \times 25 \times 7 = 1050$.

### Q3
> [!INDICATION]
> Par quel nombre doit-on multiplier le prix initial pour l'augmenter de 14 % ?

#### Solution

Situation 3. Augmenter un prix de 14 % revient à le multiplier par $1 + \frac{14}{100} = 1{,}14$ :

$$
\begin{aligned}
25 \times 1{,}14 &= \boxed{28{,}50}.
\end{aligned}
$$

**Le prix de l'article après augmentation est 28,50 €.**

> [!METHODE]
> Coefficient multiplicateur d'une augmentation de $t\,\%$ : $1 + \frac{t}{100}$ (et d'une réduction : $1 - \frac{t}{100}$). Variante : calculer l'augmentation $25 \times 0{,}14 = 3{,}50$ €, puis ajouter : $25 + 3{,}50 = 28{,}50$ €.

### Q4
> [!INDICATION]
> Quel est le lien entre le coefficient d'agrandissement et les aires ?

#### Solution

Situation 4. Lors d'un agrandissement de coefficient $k$, les longueurs sont multipliées par $k$ et les aires par $k^2$. Ici $k = 2{,}5$ :

$$
\begin{aligned}
\mathcal{A}_2 &= k^2 \times \mathcal{A}_1\\
&= 2{,}5^2 \times 7{,}5\\
&= 6{,}25 \times 7{,}5\\
&= \boxed{46{,}875\ \text{cm}^2}.
\end{aligned}
$$

> [!PIEGE]
> C'est $k^2$ (et non $k$) qui multiplie les aires : erreur classique que de répondre $2{,}5 \times 7{,}5 = 18{,}75$ cm².

### Q5a
> [!INDICATION]
> La moyenne d'une série statistique pondérée : quelle formule ?

> [!INDICATION]
> Calculer d'abord l'effectif total, puis additionner les produits de chaque taille par son effectif.

#### Solution

Situation 5, question a. L'effectif total est :

$$
n = 2+4+2+5+2+4+6+5 = 30.
$$

La somme des tailles vaut :

$$
\begin{aligned}
S &= 152\times 2 + 157\times 4 + 160\times 2 + 162\times 5 + 165\times 2 + 170\times 4 + 174\times 6 + 180\times 5\\
&= 5\,016.
\end{aligned}
$$

La moyenne est :

$$
\begin{aligned}
\bar{x} &= \frac{S}{n}\\
&= \frac{5\,016}{30}\\
&= \boxed{167{,}2\ \text{cm}}.
\end{aligned}
$$

> [!METHODE]
> Pour calculer la moyenne pondérée, diviser la somme des produits par l'effectif total de la classe.

### Q5b
> [!INDICATION]
> Comment se lit la médiane d'une série de 30 valeurs ?

> [!INDICATION]
> Trier les valeurs par ordre croissant (avec leurs effectifs cumulés) et repérer les 15e et 16e valeurs.

#### Solution

Situation 5, question b. L'effectif total $n = 30$ est pair : la médiane est la moyenne des 15e et 16e valeurs de la série triée par ordre croissant. Les effectifs cumulés sont 2, 6, 8, 13, 15, 19, 25, 30 : la 15e valeur vaut 165 cm et la 16e valeur vaut 170 cm.

$$
\begin{aligned}
\text{Médiane} &= \frac{165 + 170}{2}\\
&= \boxed{167{,}5\ \text{cm}}.
\end{aligned}
$$

> [!PIEGE]
> Pour la médiane (167,5 cm), seules les deux valeurs centrales de la série ordonnée interviennent ici. Pour la moyenne (167,2 cm), toutes les tailles comptent.

## Exercice 2 (20 points) — géométrie

Données de l'énoncé : A, B, E, M alignés ; A, C, D alignés ; ADE rectangle en E ; ABC rectangle en B ; AD = 70 m ; BC = 30 m ; AC = 50 m ; $\widehat{DME} = 60^\circ$. Sur la figure, les points E, M, A, B sont alignés dans cet ordre, de même que les points D, A, C.

**Rappel de cours**

Dans le triangle ABC rectangle en B, le théorème de Pythagore donne $AC^2 = AB^2 + BC^2$. Deux angles alternes-internes égaux formés par une même sécante caractérisent des droites parallèles.

Si $B \in (AE)$, $C \in (AD)$ et $(BC) \parallel (DE)$, le théorème de Thalès donne $\frac{AB}{AE} = \frac{AC}{AD} = \frac{BC}{DE}$.

Dans un triangle rectangle, la tangente d'un angle aigu est le quotient de la longueur du côté opposé par celle du côté adjacent. L'aire d'un triangle vaut $\frac{1}{2} \times \text{base} \times \text{hauteur}$.

### Q1
> [!INDICATION]
> Dans quel triangle rectangle sont connus deux côtés ? Quelle est l'hypoténuse ?

> [!INDICATION]
> Appliquer le théorème de Pythagore pour exprimer AB², puis conclure avec une racine carrée.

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

> [!METHODE]
> Dans un triangle rectangle, si l'on connaît l'hypoténuse et un côté, le côté manquant s'obtient par différence de carrés, puis racine carrée.

### Q2
> [!INDICATION]
> Quels angles opposés par le sommet A peut-on repérer sur la figure ? Quels angles sont droits ?

> [!INDICATION]
> Montrer que $\widehat{ACB} = \widehat{ADE}$, puis reconnaître des angles alternes-internes avec la sécante (AD).

#### Solution

Sur la figure, A appartient aux segments [BE] et [CD]. Les angles $\widehat{BAC}$ et $\widehat{EAD}$ sont donc opposés par le sommet A et sont égaux. De plus $\widehat{ABC} = \widehat{AED} = 90^\circ$. En utilisant le fait que la somme des angles de chaque triangle vaut 180°, on obtient

$$
\begin{aligned}
\widehat{ACB} &= 180^\circ - 90^\circ - \widehat{BAC}\\
&= 90^\circ - \widehat{EAD}\\
&= \widehat{ADE}.
\end{aligned}
$$

Les angles $\widehat{ACB}$ et $\widehat{ADE}$, égaux, sont des **angles alternes-internes** formés par les droites (BC) et (DE) avec la sécante (AD). Deux droites qui forment des angles alternes-internes égaux sont parallèles :

$$
\boxed{\text{Les droites (BC) et (DE) sont parallèles.}}
$$

> [!METHODE]
> Pour montrer que deux droites sont parallèles : chercher deux angles alternes-internes (ou correspondants) égaux, souvent via la somme des angles d'un triangle = 180°.

### Q3
> [!INDICATION]
> Quelle configuration reconnaît-on (deux points alignés avec A de chaque côté, droites parallèles) ?

> [!INDICATION]
> Écrire le rapport de Thalès contenant DE, BC, AD et AC, puis isoler DE.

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

> [!PIEGE]
> Garder le même ordre dans les deux rapports. On peut aussi inverser les deux à la fois et écrire $\frac{DE}{BC} = \frac{AD}{AC}$.

### Q4
> [!INDICATION]
> On connaît AD et DE : que vaut AE (Pythagore dans ADE) ? Le triangle DME est-il rectangle ?

> [!INDICATION]
> Dans le triangle DME rectangle en E, exprimer tan(60°) avec DE et EM, puis isoler EM.

#### Solution

Le triangle ADE est rectangle en E, donc (Pythagore) :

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

Les points A, E, M sont alignés et $\widehat{AED} = 90^\circ$ : le triangle DME est rectangle en E. Par rapport à l'angle $\widehat{DME} = 60^\circ$, le côté [DE] est opposé et [EM] adjacent, donc :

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

> [!METHODE]
> La tangente d'un angle aigu relie les deux côtés de l'angle droit. Garder le résultat non arrondi en mémoire pour la Q5.
>
> On peut aussi retrouver la valeur exacte en construisant le symétrique $M'$ de M par rapport à E. La droite (DE) est la médiatrice de $[MM']$, donc $DMM'$ est isocèle en D. Son angle en M mesure 60°, donc il est équilatéral.
>
> Ainsi $DM=2EM$. Dans DME, le théorème de Pythagore donne $4EM^2=EM^2+42^2$, d'où $EM^2=588$ et $EM=14\sqrt{3}$ m.

### Q5
> [!INDICATION]
> Quelle est la base et quelle est la hauteur du triangle AMD ? Exprimer AM avec AE et EM.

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

> [!METHODE]
> Aire d'un triangle = ½ × base × hauteur ; ici la hauteur relative à [AM] est [DE] car (DE) ⊥ (AM).

## Exercice 3 (20 points) — programmes de calcul

Programme A : choisir un nombre $x$ ; multiplier par 3 ; ajouter 15 ; diviser par 3 ; soustraire le nombre de départ. **Rappel de cours** : exécuter un programme de calcul, c'est enchaîner les opérations dans l'ordre sur le nombre choisi ; pour une valeur littérale $x$, on obtient une expression que l'on simplifie (développer, réduire). Pour résoudre une équation dont un membre est un produit et l'autre zéro, on cherche séparément les valeurs qui annulent chacun des facteurs.

### Q1
> [!INDICATION]
> Exécuter le programme A étape par étape avec le nombre 4, dans l'ordre des opérations.

#### Solution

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
> [!INDICATION]
> Même exécution avec −2 ; attention au signe de « soustraire le nombre de départ » quand le départ est négatif.

#### Solution

$$
\begin{aligned}
R(-2) &= \frac{(-2) \times 3 + 15}{3} - (-2)\\
&= \frac{-6 + 15}{3} + 2\\
&= \frac{9}{3} + 2\\
&= 3 + 2\\
&= \boxed{5}.
\end{aligned}
$$

> [!PIEGE]
> « Soustraire −2 » fait « ajouter 2 » : $-(-2) = +2$.

### Q3
> [!INDICATION]
> Exécuter le programme A avec un nombre quelconque $x$ : quel résultat obtient-on, simplifié ?

> [!INDICATION]
> $\frac{3x+15}{3}$ se simplifie en $x+5$ ; conclure.

#### Solution

Soit $x$ le nombre choisi :

$$
\begin{aligned}
R(x) &= \frac{3x + 15}{3} - x\\
&= x + 5 - x\\
&= \boxed{5}.
\end{aligned}
$$

Le résultat ne dépend pas de $x$ : **le programme A donne toujours le même résultat, 5** ; l'affirmation est vraie.

> [!METHODE]
> Pour montrer qu'un programme donne toujours le même résultat, l'exécuter avec une lettre $x$ et simplifier : les termes en $x$ doivent disparaître.

### Q4
> [!INDICATION]
> Écrire le résultat du programme B en fonction du nombre choisi $x$, puis remplacer $x$ par 10.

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
> [!INDICATION]
> D'après la Q3, que vaut le résultat du programme A ? Quelles solutions cherche-t-on alors ?

> [!INDICATION]
> Après avoir soustrait 5 aux deux membres de l'équation $B(x)=5$, quelle propriété d'un produit peut-on utiliser ?

#### Solution

D'après la Q3, le programme A donne toujours 5. Les deux nombres pour lesquels A et B donnent des résultats identiques sont donc les solutions de :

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

> [!METHODE]
> Deux programmes donnent le même résultat ⇔ leurs expressions en fonction de $x$ sont égales : on est ramené à résoudre une équation.

## Exercice 4 (20 points) — la course de Malo

Malo court 13,5 km. La courbe représente la distance parcourue en kilomètres en fonction du temps écoulé en minutes. **Rappel de cours** : deux grandeurs sont proportionnelles si le rapport de l'une sur l'autre est constant, ce qui se lit graphiquement : la courbe est une droite passant par l'origine. La vitesse moyenne vaut $v = \frac{d}{t}$ ; à vitesse constante, la durée vaut $t = \frac{d}{v}$ et la distance parcourue $d = v \times t$.

### Q1
> [!INDICATION]
> À quelle condition une courbe distance-temps traduit-elle une proportionnalité ?

#### Solution

Deux grandeurs sont proportionnelles si et seulement si la courbe est une **droite passant par l'origine**. Ici la courbe n'est pas une droite (entre 30 et 40 min, la distance reste égale à 6,5 km alors qu’elle augmente avant et après cette pause), donc le rapport $\frac{\text{distance}}{\text{temps}}$ n'est pas constant :

$$
\boxed{\text{Non, le temps et la distance parcourue par Malo ne sont pas proportionnels.}}
$$

> [!METHODE]
> Proportionnalité graphique : droite passant par l'origine (et seulement alors). Une courbe qui « courbe » traduit une vitesse variable.

### Q2
> [!INDICATION]
> Lecture graphique : comment lit-on la distance parcourue à un instant donné ?

#### Solution

**Méthode de lecture graphique** : on repère 20 min sur l'axe des abscisses, on monte verticalement jusqu'à la courbe, puis on lit horizontalement l'ordonnée (distance en km) sur l'axe des ordonnées. Au bout de 20 min, Malo a parcouru **4,5 km**.

### Q3
> [!INDICATION]
> Lecture graphique « inverse » : on connaît la distance (9 km), que lit-on ?

#### Solution

**Méthode de lecture graphique** : on repère 9 km sur l'axe des ordonnées, on avance horizontalement jusqu'à la courbe, puis on lit l'abscisse (temps en minutes) sur l'axe des abscisses. Malo a mis **50 min** pour parcourir les 9 premiers kilomètres.

> [!METHODE]
> Lecture graphique : abscisse 20 → ordonnée (Q2) ; ordonnée 9 → abscisse (Q3). Toujours partir de l'axe de la grandeur connue.

### Q4
> [!INDICATION]
> Vitesse moyenne = distance totale / durée totale : quelle durée lit-on sur la courbe ?

> [!INDICATION]
> Convertir le résultat en km/h (multiplication par 60 si la durée est en minutes), arrondi au dixième.

#### Solution

La vitesse moyenne est le quotient de la distance totale par la durée totale. Le dernier point de la courbe indique que Malo a parcouru 13,5 km en 80 min. On note $t$ la durée en minutes.

$$
v = \frac{13{,}5}{t}\ \text{km/min}.
$$

En km/h :

$$
\begin{aligned}
v &= \frac{13{,}5}{t} \times 60\\
&= \frac{810}{80}\\
&= 10{,}125\ \text{km/h}\\
&\approx \boxed{10{,}1\ \text{km/h}}.
\end{aligned}
$$

### Q5a
> [!INDICATION]
> À vitesse constante, durée = distance / vitesse : calculer la durée de Louise (12 km/h) et celle de Hillal (10 km/h) sur 13,5 km.

#### Solution

Pour Louise ($v = 12$ km/h) :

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

> [!METHODE]
> Même distance, vitesses constantes : le plus rapide est celui de plus grande vitesse, et sa durée se calcule par $t = \frac{d}{v}$ (penser à convertir en minutes pour comparer).

### Q5b
> [!INDICATION]
> À l'instant où Louise arrive, quelle distance Hillal a-t-il parcourue (d = v × t) ? Quelle distance le sépare alors de l'arrivée ?

#### Solution

Lorsque Louise franchit la ligne d'arrivée, à l'instant $t_L = 1{,}125$ h, Hillal a parcouru :

$$
\begin{aligned}
d_H &= 10 \times 1{,}125\\
&= 11{,}25\ \text{km}.
\end{aligned}
$$

La distance qui les sépare est donc :

$$
\begin{aligned}
d &= 13{,}5 - 11{,}25\\
&= \boxed{2{,}25\ \text{km}}.
\end{aligned}
$$

> [!METHODE]
> Distance séparant deux coureurs partis ensemble quand le premier arrive : $d_{\text{arrivée}} - v_{\text{second}} \times t_{\text{premier}}$.

## Exercice 5 (20 points) — programmation par blocs

Aucune justification n'est attendue. Partie 1 : les motifs (Q1–Q2) ; partie 2 : le script principal (Q3–Q6).

Le bloc « s'orienter à 90 » dirige le lutin horizontalement vers la droite. Le bloc « nombre aléatoire entre 1 et 3 » donne trois issues équiprobables. La fréquence d'un événement sur $n$ essais est $\frac{\text{nombre de réalisations de l'événement}}{n}$.

### Q1
> [!INDICATION]
> Comment détermine-t-on la figure tracée par un script ? Exécuter le script pas à pas et comparer aux dessins.

#### Solution

Le **script 1** fait avancer le lutin de 30 pas et tourner à gauche de 120° à trois reprises. Il trace le triangle équilatéral du **dessin 2**.

Le **script 2** répète six fois une avancée de 30 pas et un virage à gauche de 60°. Il trace l'hexagone régulier du **dessin 1**.

### Q2
> [!INDICATION]
> Quelles sont les longueurs des côtés et les angles du losange tracé ? Quels angles de rotation (angles extérieurs) faut-il alors enchaîner avec les « avancer » ?

#### Solution

Le losange tracé a des côtés de 30 pas et des angles de 60° et 120°. Pour le tracer, le script alterne « avancer de 30 pas » et des rotations égales aux **angles extérieurs** du losange, soit 120° aux sommets d'angle 60° et 60° aux sommets d'angle 120°, jusqu'à revenir au point de départ. Après la première avancée, on atteint le sommet en bas à droite, d'angle intérieur 60°.

Après le bloc « avancer de 30 pas » déjà présent dans la boucle, l'ordre est **B, C, A**.

1. **B** — tourner à gauche de 120°.
2. **C** — avancer de 30 pas.
3. **A** — tourner à gauche de 60°.

> [!METHODE]
> Pour tracer un polygone régulier ou un losange au lutin : avancer d'un côté, tourner de l'angle extérieur ($180^\circ - \text{angle intérieur}$), répéter jusqu'à fermeture.

### Q3
> [!INDICATION]
> Où se lisent les coordonnées de départ du lutin dans un script ? (Bloc « aller à », ou position initiale.)

#### Solution

Le bloc « aller à » fixe l'abscisse à $-200$ et l'ordonnée à $0$. Le point de départ a pour coordonnées $\boxed{(-200\,;\,0)}$.

### Q4
> [!INDICATION]
> Pour chacune des trois valeurs possibles du tirage, quelle branche du bloc « si… alors… sinon » est exécutée ? Repérer le nombre de répétitions et le déplacement entre deux motifs.

#### Solution

Le script efface le dessin précédent, puis teste si la variable « Motif » vaut 3.

- Si le tirage donne 3, le lutin trace six losanges. Après chaque losange, il retrouve son point de départ et son orientation, relève le stylo et avance de 60 pas vers la droite. Les losanges de côté 30 pas sont donc espacés. Le lutin dit « Voici le dessin ! ». C'est la **capture n° 2**.
- Si le tirage donne 1 ou 2, le lutin dit « Perdu ! » sans tracer de motif. C'est la **capture n° 3**.

### Q5
> [!INDICATION]
> Quelles sont les issues possibles du tirage au hasard parmi 1, 2 et 3 ? Combien conduisent au message « Voici le dessin ! » ?

#### Solution

Le nombre tiré est un entier au hasard parmi 1, 2 et 3 : les trois issues sont **équiprobables**. D'après le script principal, seul le tirage du nombre 3 conduit à l'affichage du message « Voici le dessin ! ». La probabilité cherchée est donc :

$$
\begin{aligned}
P(\text{Voici le dessin !}) &= \boxed{\frac{1}{3}}\\
&\approx 0{,}33.
\end{aligned}
$$

> [!METHODE]
> Quand les issues sont équiprobables, la probabilité d'un événement vaut $\frac{\text{nombre de cas favorables}}{\text{nombre de cas possibles}}$.

### Q6a
> [!INDICATION]
> Quel effectif faut-il diviser par le nombre total d'essais ?

#### Solution

Sur 100 essais, le message « Voici le dessin ! » s'est affiché 40 fois :

$$
\begin{aligned}
f &= \frac{40}{100}\\
&= \boxed{0{,}4}.
\end{aligned}
$$

**La fréquence d'affichage de « Voici le dessin ! » est 0,4, soit 40 %.**

### Q6b
> [!INDICATION]
> Si on relance le programme 100 fois, est-on certain d'obtenir les mêmes effectifs ?

#### Solution

La fréquence observée (0,4) est une **fréquence expérimentale** : elle dépend de l'échantillon des 100 essais et fluctue au hasard autour de la probabilité théorique ($\frac{1}{3} \approx 0{,}33$). Une autre série de 100 essais peut donner un autre effectif. Ici, la fréquence ne peut même pas valoir exactement $\frac{1}{3}$, car 100 n'est pas divisible par 3.

> [!METHODE]
> Ne jamais confondre fréquence (observée, sur un échantillon) et probabilité (théorique) : sur un petit nombre d'essais, l'écart au hasard est normal.

## Bilan

**Méthodes à retenir** :

- **Probabilités et pourcentages** (exercice 1) : probabilité = favorable/total ; coefficient multiplicateur d'augmentation $1 + \frac{t}{100}$ ; aires d'un agrandissement × $k^2$ ; moyenne pondérée = somme des produits de chaque taille par son effectif divisée par l'effectif total ; médiane = valeur centrale de la série triée (moyenne des deux centrales si l'effectif est pair).
- **Géométrie** (exercice 2) : Pythagore pour calculer deux longueurs (AB = 40 m, AE = 56 m) ; parallélisme par angles alternes-internes égaux ; Thalès $\frac{BC}{DE} = \frac{AC}{AD}$ (DE = 42 m) ; tangente dans le triangle rectangle (EM = 14√3 ≈ 24,2 m) ; aire = ½ × base × hauteur (≈ 666,8 m²).
- **Programmes de calcul** (exercice 3) : exécuter avec un nombre, puis avec une lettre $x$ ; le programme A se simplifie en une constante (5) ; la propriété du produit nul donne les deux solutions de $B(x) = 5$, 1 et 6.
- **Proportionnalité et vitesses** (exercice 4) : proportionnel ⇔ droite passant par l'origine ; lectures graphiques (abscisse → ordonnée et inversement) ; vitesse moyenne = distance/durée ; à vitesse constante, $t = \frac{d}{v}$ et $d = v \times t$ (Louise 67,5 min, Hillal 81 min, écart 2,25 km).
- **Programmation et fréquences** (exercice 5) : exécution pas à pas d'un script, tracé d'un losange (côtés 30 pas, rotations de 60°/120°) ; probabilité de tirer 3 ($\frac{1}{3}$) ; fréquence = $\frac{40}{100} = 0{,}4$, à distinguer de la probabilité.

**Pré-requis à revoir** : calcul fractionnaire et pourcentages, décomposition en facteurs premiers, statistiques (moyenne, médiane), Pythagore, Thalès et angles, trigonométrie dans le triangle rectangle, proportionnalité et lecture graphique, vitesses, probabilités et fréquences, bases de la programmation par blocs.

**Questions classiques transposables à d'autres sujets** : situation 1 (urne) et situation 3 (augmentation) ; exercice 2 en entier (Pythagore → parallélisme → Thalès → trigo → aire, chaîne classique du DNB) ; programme de calcul avec lettre (exercice 3) ; lecture de courbe et vitesses (exercice 4) ; probabilité $\frac{1}{3}$ et fréquence expérimentale (exercice 5).
