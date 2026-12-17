# Centrale-Supélec MP-PC-PSI-TSI — Informatique commune 2022 · Corrigé guidé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | GPT-6.2 Astra | max · vitesse non renseignée | non renseignée | — |
| Révision | GPT-6.2 Sol | ultra · standard | 15/12/2026 | [voir le diff](https://github.com/knoel99/corriges-concours/commit/03583965d992003055bccab882f7f1a78257f746#diff-e4454ae384612dd0a36ff84f1ea16ce12340371f95af5b5ebda3983bf0993f27) |

## Présentation du sujet

Le sujet « Modélisations autour de la Formule 1 » demande de passer d’une description d’un circuit à trois résultats différents : son tracé, le temps minimal pour le parcourir et les statistiques que l’on peut tirer des courses effectivement disputées. Il comporte **29 questions en 3 heures**, calculatrice autorisée.

- **I — Circuit sur quadrillage (Q1 à Q7).** Suivre un état discret et reconnaître une trajectoire fermée sans croisement.
- **II — Circuit avec arcs (Q8 à Q12).** Valider des données et passer de la géométrie locale d’un virage aux coordonnées écran.
- **III — Parcours d’une voiture (Q13 à Q24).** Transformer des formules de cinématique en un algorithme tenant compte des contraintes futures.
- **IV — Résultats (Q25 à Q29).** Lire les clés, joindre les tables et agréger à la bonne échelle.

**Organisation possible.** Consacrer 35 minutes à I, 30 à II, 75 à III, 30 à IV et garder 10 minutes pour relire. Les questions Q1 à Q3, Q7 à Q10, Q13 à Q16 et Q25 à Q27 abordent des techniques directement identifiables. Les difficultés se concentrent en Q6, Q12 et Q20 à Q22 : avant de coder, préciser ce que représentent les variables à l’entrée d’une itération. On peut utiliser une fonction antérieure selon sa spécification sans avoir réussi à l’écrire.

Les imports `import math, numpy as np, turtle` sont ceux du sujet. Pour travailler avec les indications, essayer d’abord de trouver l’état à mémoriser ou l’équation à utiliser, puis vérifier la solution.

## Partie I — Modélisation sommaire d’un circuit

Une voiture qui tourne sur place change de cap, pas de position. Cette distinction sert successivement à compter les mètres, à réduire une liste d’instructions et à détecter les passages multiples par un même point.

**I.A – Validité de la représentation d’un circuit**

### Q1
> [!INDICATION]
> Parmi les trois instructions possibles, lesquelles font avancer le point représentant la voiture ?

#### Solution

La longueur est la somme des distances parcourues et non la distance entre le départ et l’arrivée. Chaque `"A"` ajoute `d` mètres ; une rotation sur place n’ajoute rien.

```python
def longueur1(c, d):
    return d * c.count("A")
```

En particulier, la longueur d’un trajet fermé n’est pas nulle : c’est son **déplacement total** qui est nul.

### Q2
> [!INDICATION]
> Repérer les instructions auxquelles le compteur est remis à zéro. Faire une trace du bloc compris entre les deux dernières avancées.

#### Solution

Les deux premiers `"A"` sont recopiés sans rotation. Après chacune des instructions `"G"`, `"D"`, `"G"`, `"G"`, `"G"`, `nbg` prend successivement les valeurs 1, 0, 1, 2 et 3.

Le compteur décrit la rotation **en attente** depuis la dernière avancée : on compte les rotations à gauche positivement et celles à droite négativement, modulo 4. Avant la première avancée, le décompte part du début de la liste. `nbg` n’est donc pas le cap absolu de la voiture.

Lors du dernier `"A"`, `res.extend(virages[3])` ajoute `"D"`, puis `res.append("A")` ajoute l’avancée. Le résultat est **`["A", "A", "D", "A"]`**.

### Q3
> [!INDICATION]
> Pour juger si deux blocs de rotations sont interchangeables, se demander ce qu’observe la voiture au début de l’avancée suivante.

#### Solution

Pendant un bloc ne contenant que des rotations, le point du circuit ne change pas. Seule compte, pour l’avancée suivante, l’orientation obtenue à la fin du bloc. Les entrées de `virages` correspondent au nombre de quarts de tour à gauche modulo 4.

- Le reste 0 donne `[]` (pas de rotation).
- Le reste 1 donne `["G"]`.
- Le reste 2 donne `["G", "G"]`.
- Le reste 3 donne `["D"]`.

Chacun a la longueur minimale : un demi-tour nécessite deux quarts de tour tandis que trois quarts à gauche se font en un quart à droite. Pour le demi-tour, deux rotations à droite auraient la même longueur. Le dernier `extend`, après la boucle, traite le bloc terminal même s’il n’est suivi d’aucune avancée. **La fonction conserve le trajet orienté et le cap final, en supprimant les rotations inutiles.**

### Q4
> [!INDICATION]
> Distinguer le changement de cap du trajet et la manière, éventuellement redondante, dont les rotations ont été écrites.

> [!INDICATION]
> Après application de la figure 2, inspecter les blocs de rotations qui ont encore besoin de deux instructions.

> [!INDICATION]
> Dans un circuit fermé, quelles rotations la voiture enchaîne-t-elle en repassant par la ligne de départ ?

#### Solution

Pour reconnaître un demi-tour géométrique, on examine la rotation nette de chaque bloc. Dans la liste minimale, un demi-tour à l’intérieur de la liste est écrit avec deux `"G"` consécutifs. Comparer une case à la précédente à partir de l’indice 1 convient aussi pour les listes de longueur zéro ou un.

Dans un circuit fermé, le bloc final et le bloc initial se suivent d’un tour à l’autre. Une fois les demi-tours intérieurs écartés, il reste au plus un quart de tour à chaque bord. Leur somme fait un demi-tour s’ils sont tous deux à gauche ou tous deux à droite. On vérifie la fermeture à l’aide d’une fonction auxiliaire qui fait avancer d’un segment ou tourner d’un quart de tour.

```python
PAS = ((1, 0), (0, 1), (-1, 0), (0, -1))

def étape1(x, y, cap, e):
    """État après e, en unités de segment et en quarts de tour depuis l'est."""
    if e == "G":
        return x, y, (cap + 1) % 4
    if e == "D":
        return x, y, (cap - 1) % 4
    dx, dy = PAS[cap]
    return x + dx, y + dy, cap

def contient_demi_tour1(c):
    m = représentation_minimale(c)
    for i in range(1, len(m)):
        if m[i - 1] == m[i] == "G":
            return True
    if len(m) < 2 or m[0] == "A" or m[0] != m[-1]:
        return False
    x = y = cap = 0
    for e in m:
        x, y, cap = étape1(x, y, cap, e)
    return (x, y, cap) == (0, 0, 0)
```

Trois `"G"` consécutifs contiennent littéralement une paire de `"G"`, mais leur effet global est un virage à droite. Si l’on cherche une paire **dans les instructions écrites**, le test linéaire est `any(c[i - 1] == c[i] != "A" for i in range(1, len(c)))`.

### Q5
> [!INDICATION]
> Choisir librement une origine et une direction initiale. Quelles informations faut-il retrouver, en plus des coordonnées, à la fin du parcours ?

#### Solution

On fixe le départ en $(0,0)$, orienté vers l’axe horizontal positif. Une translation ou une rotation de tout le circuit ne changerait pas son caractère fermé. La longueur commune des segments peut être prise comme unité.

Dans `étape1` (Q4), les caps sont numérotés dans le sens trigonométrique : est, nord, ouest, sud. Cette numérotation permet de traiter les deux changements de cap par une opération modulo 4.

```python
def est_fermé1(c):
    x = y = cap = 0
    for e in c:
        x, y, cap = étape1(x, y, cap, e)
    return (x, y, cap) == (0, 0, 0)
```

Après chaque itération, le triplet est l’état réel au terme du préfixe déjà lu. La comparaison finale est donc exactement le critère demandé.

> [!PIEGE]
> Obtenir une rotation totale multiple de $360^\circ$ ne suffit pas : une voiture peut finir parallèle à son orientation initiale, mais ailleurs sur le quadrillage. Inversement, le seul test de position oublie le cap.

### Q6
> [!INDICATION]
> Placer les extrémités des segments dans le quadrillage de pas un. Quelles coordonnées peut avoir le point où une arête verticale rencontre une arête horizontale ?

> [!INDICATION]
> Il faut autoriser la dernière arrivée au départ, sans autoriser un nouveau tour avant la fin de la liste. Choisir quand enregistrer un sommet : lors d’une rotation, d’une arrivée ou d’un départ de segment ?

#### Solution

Une arête horizontale est située à une ordonnée entière ; une verticale, à une abscisse entière. Leur intersection éventuelle a donc deux coordonnées entières. Or les seuls points entiers d’un segment horizontal ou vertical **de longueur un** sont ses deux extrémités. Dans le cas colinéaire, il n’y a de recouvrement de longueur non nulle que si les arêtes sont identiques.

Pour une marche fermée, écrivons les sommets successifs $P_0,P_1,\ldots,P_k$ avec $P_k=P_0$. On teste que les **départs** $P_0,\ldots,P_{k-1}$ sont distincts. Cela autorise le raccordement de deux segments consécutifs et le retour final. Cela exclut un carrefour visité deux fois. Reprendre une arête en la parcourant en sens inverse imposerait un sommet répété ou un aller-retour immédiat, ce dernier étant exclu par Q4.

On trie la liste des départs par abscisse, puis par ordonnée. Les éventuelles occurrences d’un même sommet se retrouvent ainsi côte à côte.

```python
def circuit_convenable1(c):
    if contient_demi_tour1(c):
        return False
    départs = []
    x = y = cap = 0
    for e in c:
        if e == "A":
            départs.append((x, y))
        x, y, cap = étape1(x, y, cap, e)
    if (x, y, cap) != (0, 0, 0):
        return False
    départs.sort()
    for i in range(1, len(départs)):
        if départs[i - 1] == départs[i]:
            return False
    return True
```

> [!METHODE]
> Choisir ce qu’on enregistre permet de supprimer un cas particulier. Ici, aucun besoin de repérer l’indice du dernier `"A"`, qui n’est pas forcément le dernier indice de la liste : l’arrivée n’est enregistrée que si une autre avancée en repart.

**I.B – Tracé d’un circuit**

### Q7
> [!INDICATION]
> La bibliothèque graphique mémorise déjà une position et un cap. Quelles mises à jour de Q5 peut-on lui déléguer ?

#### Solution

La tortue part du centre, crayon baissé, orientée vers la droite. Son cap est ici exprimé en degrés et l’unité d’avancée est le pixel.

```python
def dessine_circuit1(c, d):
    for e in c:
        if e == "A":
            turtle.forward(d)
        elif e == "G":
            turtle.left(90)
        else:
            turtle.right(90)
```

Il n’est pas nécessaire de contrôler à nouveau le circuit : la question donne sa convenance comme précondition.

## Partie II — Modélisation plus réaliste d’un circuit

Un entier décrit maintenant une vraie longueur, et un couple décrit un arc. Le point essentiel du tracé est de distinguer le **cap de la tangente**, qui indique où avancer, du **rayon**, qui indique où se trouve le centre du virage.

**II.A – Validation**

### Q8
> [!INDICATION]
> L’argument est un objet quelconque. Dans quel ordre tester son type, sa taille et ses valeurs pour ne jamais tenter une opération inadaptée ?

#### Solution

Un entier est valide s’il est strictement positif. Sinon, il faut établir qu’on dispose d’un tuple de longueur deux **avant** de le décomposer. Le rayon doit être un entier strictement positif et l’angle un entier strictement compris entre $-360$ et $360$.

```python
def élément_valide2(e):
    if type(e) is int:
        return e > 0
    if not isinstance(e, tuple) or len(e) != 2:
        return False
    r, alpha = e
    return (type(r) is int and type(alpha) is int
            and r > 0 and -360 < alpha < 360)
```

Le `or` court-circuite l’évaluation : si `e` n’est pas un tuple, `len(e)` n’est pas appelé. De même, les comparaisons numériques ne sont faites qu’après les tests de type.

> [!PIEGE]
> `True` est une instance de `int` en Python ; `type(e) is int` évite d’en faire une droite d’un mètre. Par ailleurs, la condition d’angle de l’énoncé autorise zéro : ne pas ajouter une exclusion absente de la spécification.

**II.B – Première méthode de tracé à l’écran**

### Q9
> [!INDICATION]
> Dans la documentation de `circle`, repérer quel argument choisit le côté du centre et quel signe commande un parcours en marche arrière.

#### Solution

Une droite de `e` mètres se trace en avançant de `échelle * e` pixels. Dans un virage, on doit **continuer en marche avant**, même quand la voiture tourne à droite. On fournit donc l’amplitude positive de l’angle à `circle`. Pour obtenir un virage à droite, c’est le rayon transmis à la tortue qui est négatif.

```python
def dessine_circuit2(c, échelle):
    for e in c:
        if isinstance(e, int):
            turtle.forward(échelle * e)
        else:
            r, alpha = e
            if alpha != 0:
                rayon = échelle * r if alpha > 0 else -échelle * r
                turtle.circle(rayon, abs(alpha))
```

> [!PIEGE]
> `turtle.circle(échelle*r, alpha)` avec `alpha < 0` placerait toujours le centre à gauche et parcourrait l’arc en reculant. Ce n’est pas un virage à droite en marche avant.

**II.C – Tracé pixel par pixel**

### Q10
> [!INDICATION]
> Les colonnes d’une matrice sont les images des vecteurs de base. Où est envoyé le vecteur horizontal par une rotation dans le sens trigonométrique ?

#### Solution

Posons $\theta=\pi t/180$. Le premier vecteur de base est envoyé sur $(\cos\theta,\sin\theta)$ ; l’image du second est le vecteur perpendiculaire obtenu par un quart de tour supplémentaire. D’où

$$R(t)=\begin{pmatrix}\cos\theta&-\sin\theta\\ \sin\theta&\cos\theta\end{pmatrix}.$$

```python
def matrot(t):
    theta = math.radians(t)
    c, s = math.cos(theta), math.sin(theta)
    return np.array([[c, -s], [s, c]])
```

Un contrôle de signe consiste à prendre $t=90$ degrés : le vecteur orienté vers la droite doit être envoyé vers le haut, non vers le bas. L’écran du sujet a précisément son origine **en bas** à gauche.

### Q11
> [!INDICATION]
> Interpréter d’abord `[0., signe(alpha) * r]` quand la voiture roule vers la droite. Que font ensuite la multiplication matricielle et l’addition ?

#### Solution

- `pos` est le vecteur NumPy de taille 2 qui donne la position de la voiture au début de l’arc dans le repère fixe.
- `dir` est l’angle entier du cap initial, en degrés, mesuré depuis l’axe des abscisses dans le sens trigonométrique.
- `r` est le rayon, un réel strictement positif exprimé dans la même unité que les coordonnées de `pos`.
- `alpha` est l’angle entier du virage, en degrés. Son signe indique le côté du virage.

Dans le repère local où la voiture va vers la droite, les deux positions possibles du centre sont les suivantes :

```text
             centre si alpha > 0
                    |
                    | r
                  départ -----> tangente
                    | r
                    |
             centre si alpha < 0
```

Le vecteur local du départ au centre n’a pas de composante longitudinale. `matrot(dir) @ ...` l’exprime dans le repère fixe sans changer sa longueur. Ajouter `pos` transforme ce **déplacement** en une **position**. `cc` renvoie donc le vecteur NumPy à deux composantes des coordonnées du centre.

La valeur absolue de l’angle n’intervient pas : elle indique jusqu’où parcourir le cercle, pas où se trouve son centre. Dans le cas dégénéré `alpha == 0`, le code renvoie `pos`, sans signification de centre à utiliser pour un tracé.

### Q12
> [!INDICATION]
> Conserver une position et un cap indépendants des pixels déjà coloriés. Pour une droite, porter sa longueur dans le repère de la voiture avant de changer de repère.

> [!INDICATION]
> Pour un arc de centre $C$, quelle différence de deux positions faut-il faire tourner autour de l’origine ? Quelle translation faut-il effectuer ensuite ?

#### Solution

On choisit un pixel central comme point initial et l’axe horizontal positif comme cap initial. Pour avancer en ligne droite, on transforme le vecteur local de composantes `(longueur_en_pixels, 0)` par la rotation du cap.

Pour le virage, `cc` donne $C$. Si $P$ est le point de départ et $P'$ le point d’arrivée de l’arc, les deux rayons vérifient

$$P'-C=R(\alpha)(P-C).$$

La tangente a tourné du même angle que le rayon. Il faut donc actualiser **à la fois la position et le cap**.

L’arrondi du point de départ déplace légèrement l’arc dessiné. On translate son centre du même vecteur pour conserver le rayon et la direction. L’arrivée de l’arc dessiné subit alors la même translation. Son pixel peut différer du pixel de l’arrivée géométrique d’au plus une unité par axe. Dans ce cas, on relie ces deux pixels pour raccorder le tracé à la primitive suivante.

```python
def pixel(p):
    """Convertit un point géométrique en indices du pixel le plus proche."""
    return np.around(p).astype(int)

def dessine_circuit3(s, c, échelle):
    nx, ny = s.shape
    pos = np.array([nx // 2, ny // 2], dtype=float)
    cap = 0
    for e in c:
        if isinstance(e, int):
            fin = pos + matrot(cap) @ np.array([échelle * e, 0.0])
            ligne(s, pixel(pos), pixel(fin))
            pos = fin
        else:
            r, alpha = e
            if alpha != 0:
                centre = cc(pos, cap, échelle * r, alpha)
                fin = centre + matrot(alpha) @ (pos - centre)
                début = pixel(pos)
                décalage = début - pos
                arc(s, début, centre + décalage, alpha)
                fin_arc, arrivée = pixel(fin + décalage), pixel(fin)
                if tuple(fin_arc) != tuple(arrivée):
                    ligne(s, fin_arc, arrivée)
                pos = fin
                cap = (cap + alpha) % 360
```

Les deux primitives modifient `s` sur place et traitent elles-mêmes les sorties d’écran. Le centre de l’arc est fourni comme **point** en unités de pixel ; les arguments désignant des pixels sont convertis en indices entiers.

> [!METHODE]
> Séparer l’état du calcul de sa représentation graphique. Si l’on stocke `pixel(fin)` au lieu de `fin` comme nouvelle position, l’erreur d’arrondi est réinjectée dans le segment suivant et peut s’accumuler tout au long du circuit.

## Partie III — Le parcours d’une voiture

**III.A – Formules de calcul des vitesses et temps de parcours**

**III.A.1)** On travaille en mètres, secondes et mètres par seconde. On pose $a=a_{\max}$, $b=-f_{\max}$ et $V=v_{\max}$. Ainsi $a$ et $b$ sont des nombres positifs ; dans les programmes, en revanche, `FMAX` sera bien **négatif**.

### Q13
> [!INDICATION]
> Représenter la vitesse en fonction du temps lors d’une accélération constante. Quelle est la pente de la droite ?

#### Solution

À partir de l’arrêt, la plus grande vitesse que l’on puisse avoir au temps $t$, avant d’atteindre le plafond, est $at$. Pour atteindre $V$ le plus tôt possible, on maintient l’accélération maximale. On trouve

$$\boxed{T=\frac{V}{a}}$$

L’application numérique donne **$T=10\ \mathrm{s}$**, en divisant $100\ \mathrm{m\,s^{-1}}$ par $10\ \mathrm{m\,s^{-2}}$.

### Q14
> [!INDICATION]
> Choisir la pente du graphe vitesse-temps selon que la vitesse doit augmenter ou diminuer. Vérifier que le temps calculé est positif.

#### Solution

Sous accélération constante, la variation de vitesse est l’accélération multipliée par la durée. Pour raccourcir cette durée, on utilise $a$ pour augmenter la vitesse et $-b$ pour la diminuer :

$$T_{12}=\begin{cases}
(v_2-v_1)/a & \text{si } v_2>v_1,\\
(v_1-v_2)/b & \text{si } v_2<v_1,\\
0 & \text{si } v_2=v_1.
\end{cases}$$

Dans l’exemple, il faut freiner. La perte de vitesse vaut $(300-120)/3{,}6$ en mètres par seconde, soit $50\ \mathrm{m\,s^{-1}}$. Au freinage maximal, on obtient **$T_{12}=2{,}5\ \mathrm{s}$**.

> [!PIEGE]
> Une vitesse en km/h se **divise** par $3{,}6$ pour entrer dans ces formules. On peut convertir la différence des vitesses ici, mais il faudra convertir les vitesses avant de les élever au carré en Q16.

### Q15
> [!INDICATION]
> Sous accélération constante, calculer la distance comme l’aire sous le graphe de vitesse. Pour prouver la minimalité, utiliser la borne sur l’accélération.

#### Solution

Lors de l’accélération maximale, la vitesse varie linéairement. La vitesse moyenne est donc $(v_1+v_2)/2$. En la multipliant par le temps de Q14, on obtient

$$d=\frac{v_1+v_2}{2}\,\frac{v_2-v_1}{a}.$$

Cette distance est effectivement minimale, et pas seulement celle d’une stratégie particulière : pour toute stratégie, $2v\dot v\le 2av$ puisque $v\ge0$. L’intégrale du membre de gauche donne la variation du carré de la vitesse ; celle du membre de droite vaut $2ad$. Aucun trajet plus court ne peut donc produire la variation demandée. D’où

$$\boxed{d=\frac{v_2^2-v_1^2}{2a_{\max}}}$$

à l’accélération maximale.

### Q16
> [!INDICATION]
> Reprendre la démonstration avec une variation de vitesse négative. Le signe de la variation du carré de la vitesse doit être celui de l’accélération.

#### Solution

Avec le freinage le plus intense, l’accélération vaut $-b$. La variation $v_2^2-v_1^2$ vaut alors $-2bd$. On ne peut pas perdre davantage de vitesse sur la même distance, puisque $-\dot v\le b$. La distance minimale est

$$\boxed{d=\frac{v_1^2-v_2^2}{2b}}$$

L’application numérique, avec $b=20\ \mathrm{m\,s^{-2}}$, est

$$d=\frac{(300/3{,}6)^2-(120/3{,}6)^2}{2\times20}\ \mathrm{m}.$$

On obtient **environ $146\ \mathrm{m}$**. On peut contrôler ce résultat en multipliant la vitesse moyenne pendant le freinage par les $2{,}5$ secondes de Q14.

**III.A.2)**

### Q17
> [!INDICATION]
> Imaginer une droite juste assez longue pour que le compteur de vitesse atteigne son plafond un instant. Quelles distances doit-on pouvoir y loger ?

#### Solution

Il faut d’abord passer de $v_1$ à $V$. Q15 donne la distance minimale de cette première phase. Il faut ensuite pouvoir passer de $V$ à $v_2$ avant d’entrer dans le virage suivant ; Q16 donne la seconde distance. Les portions ne se recouvrent pas, et on peut les enchaîner sans intervalle entre accélération et freinage. Le seuil exact est donc

$$\boxed{d_{\min}=\frac{V^2-v_1^2}{2a}+\frac{V^2-v_2^2}{2b}}$$

Ce seuil n’est pas la distance minimale pour passer directement de $v_1$ à $v_2$ : il exige en plus de **passer par $V$**.

### Q18
> [!INDICATION]
> Une fois réservées les distances incompressibles de Q17, comment employer la distance restante sans allonger inutilement le temps ?

#### Solution

Le profil optimal comporte trois phases.

- L’accélération maximale couvre $(V^2-v_1^2)/(2a)$ en $(V-v_1)/a$ secondes.
- Le palier à vitesse maximale couvre $d-d_{\min}$ en $(d-d_{\min})/V$ secondes.
- Le freinage maximal couvre $(V^2-v_2^2)/(2b)$ en $(V-v_2)/b$ secondes.

Accélérer moins fort ou freiner plus tôt remplacerait une partie du parcours rapide par un parcours à plus petite vitesse. La somme des durées donne

$$\boxed{T=\frac{V-v_1}{a}+\frac{d-d_{\min}}{V}+\frac{V-v_2}{b}}$$

À l’égalité $d=d_{\min}$, la formule reste valable : la phase intermédiaire dure zéro seconde.

### Q19
> [!INDICATION]
> Prendre comme frontière entre les deux phases l’endroit où la vitesse atteint son maximum local. Quelles sont les vitesses aux bornes de chaque phase ?

#### Solution

Le plafond $V$ n’est pas atteint. Tant que la distance restant à parcourir permet encore de freiner, on accélère ; dès qu’elle est juste suffisante pour le freinage, on freine. La vitesse de raccordement est $v_3$. On applique deux fois le calcul d’une durée de changement de vitesse :

$$\boxed{T=\frac{v_3-v_1}{a}+\frac{v_3-v_2}{b}}$$

Cette réponse suppose que les vitesses **imposées** aux extrémités sont compatibles avec la longueur. À la limite de faisabilité, l’une des deux phases peut être de durée nulle. En Q21, la donnée de sortie changera de nature : elle deviendra un **plafond**, ce qui permettra de sortir moins vite que la valeur demandée.

**III.B – Implantation en Python**

**III.B.1) Temps pour un tour**

### Q20
> [!INDICATION]
> Une vitesse d’entrée peut être interdite par un virage qui n’est pas le suivant immédiat. De quelle extrémité du circuit faut-il partir pour déjà connaître la contrainte située après l’élément étudié ?

> [!INDICATION]
> Pour une droite, inverser la relation de distance de freinage. Pour un virage, se demander si la vitesse peut diminuer entre son entrée et sa sortie.

#### Solution

Notons $B_i$ la borne à l’entrée de l’élément d’indice $i$. Pour $m$ éléments, on part de $B_m=\min(v_f,V)$, à la fin du parcours.

- **Droite de longueur $d$.** Si la vitesse d’entrée excède $B_{i+1}$, il faut pouvoir la ramener à cette valeur en au plus $d$ mètres. À la limite de freinage, le carré de la vitesse peut diminuer de $2bd$. D’où $B_i=\min(V,\sqrt{B_{i+1}^2+2bd})$.
- **Virage de rayon $r$.** La vitesse est constante. Elle doit satisfaire à la fois la recommandation du rayon et la contrainte de sortie : $B_i=\min(v_r(r),B_{i+1})$, où $v_r$ est la fonction `vr`.

Ces bornes sont maximales lorsque le parcours est réalisable. Sur une droite, la distance suffit pour respecter la borne suivante si un freinage est nécessaire. Sur un arc de longueur positive, une vitesse constante strictement positive est nécessaire pour passer en temps fini. Si sa borne vaut zéro, Q22 signale l’impossibilité. On écrit directement à l’indice `i` pour restituer le résultat **dans l’ordre du parcours**.

```python
def vitesses_entrée_max(c, vf):
    bornes = [0.0] * len(c)
    w = min(vf, VMAX)
    for i in range(len(c) - 1, -1, -1):
        e = c[i]
        if isinstance(e, int):
            w = min(VMAX, math.sqrt(w**2 - 2 * FMAX * e))
        else:
            w = min(w, vr(e[0]))
        bornes[i] = w
    return bornes
```

> [!METHODE]
> Donner un sens à la variable avant et après l’itération : avant de traiter `c[i]`, `w` est le plafond **en sortie** ; juste après, c’est le plafond **en entrée**. Deux virages directement consécutifs propagent ainsi la contrainte du plus lent vers l’amont, sans traitement spécial.

### Q21
> [!INDICATION]
> Une borne de sortie très basse et une borne de sortie très haute posent-elles le même problème ? Distinguer obligation de freiner et possibilité d’accélérer.

> [!INDICATION]
> Déterminer une vitesse de sortie réalisable avant d’appeler `vmax_droite`. Se rappeler ce qui est garanti sur les arguments et le résultat de cette fonction.

#### Solution

On écrête la borne demandée au plafond physique : $L=\min(v_2,V)$.

**1. Peut-on respecter la borne ?** Une borne négative est impossible à respecter. Pour $L\ge 0$, si la voiture entre à plus de $\sqrt{L^2+2bd}$, même un freinage maximal sur toute la distance ne suffit pas. À l’égalité, le freinage occupe toute la droite.

**2. À quelle vitesse sortir ?** On ne peut pas dépasser $L$, ni ce que permet une accélération maximale depuis l’entrée. La plus grande vitesse de sortie réalisable vaut donc

$$w=\min\!\left(L,\sqrt{v_1^2+2ad}\right).$$

Pourquoi la choisir ? À l’abscisse $x$ sur la droite, le profil pour une sortie fixée à $w$ est limité par le plafond de la voiture, la possibilité d’accélérer depuis l’entrée et la possibilité de freiner avant la sortie :

$$v(x)\le\min\!\left(V,\sqrt{v_1^2+2ax},\sqrt{w^2+2b(d-x)}\right).$$

Le profil accélération–palier éventuel–freinage atteint cette enveloppe. Abaisser $w$ ne peut la relever nulle part : cela ne pourrait donc pas faire gagner du temps.

**3. Combien de temps dure le parcours ?** Si la vitesse de sortie sans freinage respecte la borne, on accélère au maximum jusqu’à la sortie ou jusqu’au plafond $V$. Il peut alors rester un palier à $V$. On calcule directement ce profil et le cas limite du freinage sur toute la droite, ce qui évite de soumettre des vitesses limites arrondies à `vmax_droite`. Sinon, `vmax_droite(d, v1, w)` fournit le pic pour des extrémités compatibles, puis le seuil de Q17 indique s’il faut ajouter un palier.

```python
def temps_droite(d, v1, v2):
    limite = min(v2, VMAX)
    if limite < 0:
        raise ValueError("borne de sortie négative")
    entrée_max = math.sqrt(limite**2 - 2 * FMAX * d)
    if v1 > entrée_max:
        raise ValueError("freinage insuffisant")
    if v1 == entrée_max:
        return (limite - v1) / FMAX, limite
    sortie_libre = min(VMAX, math.sqrt(v1**2 + 2 * AMAX * d))
    distance_acc = (VMAX**2 - v1**2) / (2 * AMAX)
    if sortie_libre <= limite:
        temps = (sortie_libre - v1) / AMAX + max(0.0, d - distance_acc) / VMAX
        return temps, sortie_libre
    sortie = limite
    pic = vmax_droite(d, v1, sortie)
    seuil = distance_acc + (sortie**2 - VMAX**2) / (2 * FMAX)
    temps = ((pic - v1) / AMAX + (sortie - pic) / FMAX
             + max(0.0, d - seuil) / VMAX)
    return temps, sortie
```

> [!PIEGE]
> Ne pas lever `ValueError` quand la droite est trop courte pour **accélérer jusqu’à** `v2`. Dans ce cas, arriver moins vite respecte la consigne. L’erreur correspond à l’impossibilité de **redescendre sous** le plafond.

### Q22
> [!INDICATION]
> Associer deux variables différentes au même point du circuit : la vitesse maximale admissible et la vitesse effectivement atteinte. Laquelle sert à calculer le temps dans un virage ?

> [!INDICATION]
> Ajouter une borne après le dernier élément pour donner à toutes les droites, y compris la dernière, la même règle d’accès à leur plafond de sortie.

#### Solution

La première passe calcule les bornes de Q20. Elle ne fait pas avancer la voiture. La deuxième passe part de la vitesse imposée `v0`, qui doit être compatible avec la première borne.

Sur une droite, on utilise `temps_droite` avec la borne **suivante** et on récupère la vitesse effectivement atteinte. Sur un arc, on conserve `v` : aucune accélération n’est possible dans ce modèle. Pour calculer sa longueur, il faut prendre la valeur absolue de l’angle et le convertir en radians :

$$\ell=r\frac{\pi|\alpha|}{180}.$$

```python
def temps_tour(c, v0, vf):
    bornes = vitesses_entrée_max(c, vf) + [min(vf, VMAX)]
    if not 0 <= v0 <= bornes[0]:
        raise ValueError("vitesse initiale incompatible")
    temps = 0.0
    v = v0
    for i, e in enumerate(c):
        if isinstance(e, int):
            dt, v = temps_droite(e, v, bornes[i + 1])
            temps += dt
        else:
            r, alpha = e
            if alpha != 0:
                if v == 0:
                    raise ValueError("virage non parcourable à vitesse nulle")
                temps += r * math.radians(abs(alpha)) / v
    return temps
```

**Vérification.** Avant l’élément `i`, la vitesse réelle ne dépasse pas `bornes[i]`. Q21 assure la propriété à l’indice suivant pour une droite. Pour un virage, la borne courante est au plus égale à la borne suivante et la vitesse reste inchangée. La propriété est donc vraie jusqu’à l’arrivée.

**Optimalité.** Sur une droite, la stratégie de Q21 minimise le temps et atteint la plus haute vitesse de sortie autorisée et accessible. Cela ne pénalise pas la suite : sur la prochaine droite, une vitesse initiale admissible plus élevée ne peut qu’augmenter l’enveloppe d’accélération ; sur un virage, elle réduit la durée à vitesse constante. On n’aurait donc rien à gagner en ralentissant davantage en amont.

> [!PIEGE]
> Mettre `v = vr(r)` au début du virage provoquerait un saut de vitesse si la droite précédente était trop courte. `vr(r)` limite la vitesse ; elle ne fournit pas l’énergie pour l’atteindre.

**III.B.2) Temps de course**

### Q23
> [!INDICATION]
> Chercher une représentation sur laquelle l’algorithme de Q22 verrait la ligne de départ d’un tour intermédiaire comme un point ordinaire du parcours.

#### Solution

Une fin de tour intermédiaire n’est ni un arrêt ni une arrivée libre : il faut tenir compte des éléments du tour suivant. On peut supprimer cette distinction en représentant **toute la course par une seule liste**. La passe arrière traverse alors chaque ligne de départ intermédiaire comme n’importe quelle jonction. La passe avant, elle, ne part du repos qu’une seule fois.

```python
def temps_course(c, n):
    return temps_tour(n * c, 0.0, VMAX)
```

Passer `VMAX` en fin de course n’impose aucun freinage supplémentaire : aucune vitesse supérieure n’était physiquement accessible. La répétition de liste convient ici parce que les fonctions lisent les éléments du circuit sans les modifier.

### Q24
> [!INDICATION]
> Compter la taille effective de l’argument reçu par `temps_tour`, puis le nombre de parcours de cet argument. Ne pas oublier le coût de sa construction.

#### Solution

Soit $m$ le nombre d’éléments du circuit d’un tour. La construction de `n * c` écrit $nm$ références. La liste des bornes s’obtient par un parcours arrière de cette même taille. Enfin, le calcul du temps examine chaque élément une fois, avec un nombre borné d’opérations : les deux fonctions numériques admises, `vr` et `vmax_droite`, ont un coût constant.

Pour des tailles positives, ces coûts s’additionnent et ne se multiplient pas. Le programme construit de toute façon la liste répétée ; sur une course réalisable il la parcourt intégralement. La complexité demandée est donc **$\Theta(nm)$ dans le pire cas**. Cette solution privilégie la simplicité et utilise aussi $\Theta(nm)$ emplacements auxiliaires.

## Partie IV — Gestion des résultats

Le point de départ est le sens d’**une ligne** dans chaque table. `GrandPrix` décrit une course ; `Participation` décrit un équipage engagé dans cette course ; `Tour` descend au niveau d’un tour de cet équipage. Passer d’un de ces niveaux au suivant multiplie en général les lignes.

### Q25
> [!INDICATION]
> Une colonne qui permet à un lecteur de reconnaître un pilote permet-elle nécessairement de désigner une seule ligne de la table ?

#### Solution

Une clé primaire doit identifier une ligne sans ambiguïté. Le modèle n’impose aucune unicité sur le nom : deux personnes peuvent avoir le même nom de famille. Déclarer `pi_nom` clé primaire empêcherait alors d’enregistrer correctement les deux pilotes. **`pi_id` donne un identifiant unique indépendant du nom** et peut servir de référence dans `Participation` même si l’affichage du nom est corrigé.

### Q26
> [!INDICATION]
> Repartir de l’unité d’une ligne de `Tour`. Combien de facteurs faut-il pour passer d’un tour d’un pilote à l’ensemble de l’historique ?

#### Solution

La clé `(pa_id, to_num)` indique qu’une ligne est rattachée à **un participant**, pas seulement à une course. On multiplie donc un nombre de saisons par un nombre de courses par saison, puis par un nombre de pilotes par course, puis par un nombre de tours effectués par pilote.

Pour les saisons entières de 1950 à 2021 inclus, cela fait 72 saisons. Les indications de l’énoncé conduisent à prendre environ 20 courses et 20 pilotes, puis 60 tours comme valeur centrale de l’intervalle 40 à 80. D’où :

$$N\simeq72\times20\times20\times60.$$

L’estimation est **$1{,}7$ million de lignes environ**. Il s’agit d’un ordre de grandeur, pas d’un comptage de la base. Les pilotes ne terminent pas tous la distance prévue, et les moyennes ont changé depuis 1950.

### Q27
> [!INDICATION]
> Localiser séparément le pays, le nom du circuit et la date de la course. Quel identifiant relie les deux tables utiles ?

#### Solution

La restriction porte sur `Circuit.ci_pays` et la date appartient à `GrandPrix`. La jointure par `ci_id` associe chaque course à son circuit ; il reste à ordonner les lignes, l’ordre d’enregistrement n’étant pas un ordre chronologique garanti.

```sql
SELECT g.gp_date, c.ci_nom
FROM GrandPrix AS g
JOIN Circuit AS c ON c.ci_id = g.ci_id
WHERE c.ci_pays = 'France'
ORDER BY g.gp_date ASC;
```

Il ne faut pas regrouper par circuit : deux grands prix français sur le même circuit à des dates différentes doivent produire deux lignes.

### Q28
> [!INDICATION]
> Le classement et la durée ne sont pas stockés au même niveau. Repérer d’abord ce qui identifie la participation gagnante.

> [!INDICATION]
> Une jointure avec `Tour` donne plusieurs lignes pour cette participation. Quelle agrégation ramène à la durée d’une seule course ?

#### Solution

Le filtre sur l’année porte sur la date du grand prix. Le filtre `pa_cla = 1` sélectionne le vainqueur ; il ne faut pas le chercher en minimisant un temps au tour. Après la jointure sur `pa_id`, les temps des lignes retenues sont exactement les temps des tours de la participation gagnante. Leur somme est le temps de course demandé, en secondes.

```sql
SELECT c.ci_nom, p.pi_nom, SUM(t.to_temps) AS temps_course
FROM GrandPrix AS g
JOIN Circuit AS c ON c.ci_id = g.ci_id
JOIN Participation AS a ON a.gp_id = g.gp_id
JOIN Pilote AS p ON p.pi_id = a.pi_id
JOIN Tour AS t ON t.pa_id = a.pa_id
WHERE EXTRACT(YEAR FROM g.gp_date) = 2021
  AND a.pa_cla = 1
GROUP BY g.gp_id, a.pa_id, c.ci_nom, p.pi_nom;
```

> [!METHODE]
> Regrouper selon les **identités** que l’on veut distinguer. Ici, `gp_id` et `pa_id` empêchent de confondre deux résultats de courses distinctes, même si les noms affichés coïncident. Les colonnes de nom affichées sans agrégation figurent également dans le `GROUP BY`.

### Q29
> [!INDICATION]
> Lire la sous-requête isolément : vérifier les noms de colonnes et déterminer ce que représente une ligne de son résultat.

> [!INDICATION]
> Dans la seconde série de jointures, suivre à la fois l’identifiant de circuit et le temps minimal. Que se passe-t-il si deux tours du même circuit ont réalisé ce temps ?

#### Solution

Il faut distinguer **l’exécution littérale** de **l’intention**. Dans le texte fourni :

- `ci_id` dans la projection et le regroupement de la sous-requête est ambigu, puisque `Circuit` et `GrandPrix` possèdent tous deux cette colonne et que la jointure utilise `ON` ;
- `to_tmps` dans la dernière condition de jointure ne désigne aucune colonne du schéma. La colonne s’appelle `to_temps`.

En l’état, la requête ne fournit donc pas de table résultat. Voici la lecture avec ces noms corrigés et qualifiés :

```sql
SELECT r.ci_nom, p.pi_nom, g.gp_date, t.to_temps
FROM (
    SELECT c.ci_id, c.ci_nom, MIN(t0.to_temps) AS mtt
    FROM Circuit AS c
    JOIN GrandPrix AS g0 ON g0.ci_id = c.ci_id
    JOIN Participation AS a0 ON a0.gp_id = g0.gp_id
    JOIN Tour AS t0 ON t0.pa_id = a0.pa_id
    GROUP BY c.ci_id, c.ci_nom
) AS r
JOIN GrandPrix AS g ON g.ci_id = r.ci_id
JOIN Participation AS a ON a.gp_id = g.gp_id
JOIN Pilote AS p ON p.pi_id = a.pi_id
JOIN Tour AS t ON t.pa_id = a.pa_id AND t.to_temps = r.mtt
ORDER BY r.ci_nom;
```

**Premier niveau.** La sous-requête produit, pour chaque circuit ayant des temps au tour enregistrés, le minimum de ces temps sur toutes les courses de la base. La ligne contient la valeur du record, mais pas encore le pilote qui l’a réalisé.

**Second niveau.** Les jointures retrouvent les tours du **même circuit** dont le temps égale cette valeur. On obtient le circuit, le pilote, la date de course et le temps du record, par nom de circuit croissant. Il s’agit de records au **tour**, pas de victoires de grand prix.

Aucun `DISTINCT` ni départage chronologique n’est prévu. Si le record a été égalé, tous les tours correspondants ressortent ; des lignes affichées peuvent même être identiques si un pilote a réalisé deux fois le temps record dans la même course.

## Bilan

- **Valider un parcours :** choisir l’état minimal qui permet de décider. Le seul cap ne détecte pas une non-fermeture en position ; le seul ensemble des positions sans distinction des avancées et des rotations signale de faux croisements.
- **Tracer un arc :** placer le centre sur la normale du bon côté, faire tourner le rayon et mettre à jour la tangente. Les arrondis concernent l’affichage, non les équations géométriques.
- **Optimiser un mouvement :** distinguer trois vitesses sur une droite : l’entrée imposée, le pic, la sortie effective. Le calcul arrière répond à « quelle vitesse pourrai-je encore freiner à temps ? » ; le calcul avant répond à « quelle vitesse puis-je réellement atteindre ? ».
- **Interroger une base :** préciser d’abord ce que doit représenter une ligne du résultat. Une somme par participation donne un temps de course ; un minimum par circuit donne un record ; une jointure supplémentaire permet de retrouver les auteurs de ce record sans perdre les ex æquo.
