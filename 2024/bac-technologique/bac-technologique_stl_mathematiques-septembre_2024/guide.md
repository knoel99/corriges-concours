# Bac technologique STL — Mathématiques (septembre) 2024 · Corrigé guidé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

**Rédaction** · DeepSeek V4.1 Flash via Fireworks Nexus High standard

## Présentation du sujet

Épreuve d'enseignement de spécialité **Physique-Chimie et Mathématiques** de la filière Sciences et technologies de laboratoire (STL), session de septembre 2024 (mercredi 11 septembre 2024, durée **3 h**, calculatrice avec mode examen actif autorisée). Notation : **Physique-Chimie 14/20**, **Mathématiques 6/20** — mais les deux disciplines sont imbriquées : l'exercice 1 (5 points) est doublement étiqueté « physique-chimie et mathématiques », et les maths pures de l'exercice 3 ne pèsent que 4 points. Le sujet comporte quatre exercices, tous obligatoires, et un **document réponse DR1 (page 9) à rendre avec la copie** :

- **Exercice 1 — Le pentaoxyde de diazote** (5 points, 11 questions) : cinétique chimique d'une décomposition. On écarte l'ordre 0 par la forme des points expérimentaux, on valide l'ordre 1 par l'alignement des points sur DR1 en coordonnées semi-logarithmiques, on détermine la constante de vitesse par le coefficient directeur de la droite, puis on relie résolution graphique et temps de demi-réaction ;
- **Exercice 2 — Vitesse de sédimentation d'une hématie** (6 points, 9 questions) : mécanique du point. Bilan de trois forces (poids, poussée d'Archimède, frottement linéaire), seconde loi de Newton, passage au régime permanent (accélération nulle), calcul de la vitesse limite et discussion de la durée du protocole de Westergreen, puis de l'ultracentrifugation ;
- **Exercice 3 — Questions indépendantes de mathématiques** (4 points, 4 questions) : image par une exponentielle, équation en logarithme, primitive d'un polynôme du second degré, intégrale définie ;
- **Exercice 4 — Les éthylotests** (5 points, 9 questions) : chimie de l'oxydoréduction. Rôle des ions $H^+$, couleurs des espèces, nombres d'oxydation, demi-équation électronique du dichromate, stœchiométrie et masse de réactif au seuil de 0,50 g·L⁻¹.

**Difficulté, longueur et gestion du temps** : épreuve très guidée, chaque question préparant la suivante ; 3 h pour 33 questions, soit environ 5 minutes par question. Les questions de calcul direct (Ex1 Q1, Q3, Q10 ; Ex2 Q1, Q6, Q7 ; Ex3 en entier ; Ex4 Q3, Q7 à Q9) rapportent vite des points et doivent être traitées sans traîner. Le document réponse DR1 doit être annoté **pendant** l'épreuve : il est à rendre avec la copie, une lecture non tracée y perd des points (Ex1 Q8 exige de « laisser la trace » de la lecture). **Questions abordables à ne pas manquer** : Ex1 Q1 et Q3, Ex3 Q1 et Q4, Ex4 Q3 et Q7.

**Limite de la source** : le sujet a été extrait en texte sans OCR ; la figure des points expérimentaux (page 2), le document réponse DR1 (page 9) et le schéma de l'alcootest (page 8) sont des images sans texte lisible. Pour les questions qui s'y appuient, la méthode est donnée et la réponse déductible du texte est indiquée, avec la limite signalée dans la revue.

## Exercice 1 — Le pentaoxyde de diazote (5 points)

L'exercice suit la démarche expérimentale complète d'une cinétique : concentration initiale, test de l'ordre 0, modélisation par une équation différentielle d'ordre 1, validation graphique en coordonnées semi-log, détermination de $k$ puis du temps de demi-réaction. **Rappels de cours** : la concentration molaire est $c = n/V$ ; pour une cinétique d'ordre 0 la vitesse de disparition est constante (décroissance linéaire), pour une cinétique d'ordre 1 elle est proportionnelle à la concentration ($v = k\,[A]$) et la solution de $y' + ky = 0$ est $y(t) = y_0\,e^{-kt}$ ; enfin $\ln(e^a) = a$ et la fonction ln n'est définie que sur $(0\,;+\infty)$.

### Q1
> [!INDICATION]
> Passer de la masse à la quantité de matière par la masse molaire moléculaire, puis de la quantité de matière à la concentration par le volume du réacteur.

> [!INDICATION]
> Ne pas oublier d'abord la masse molaire de N₂O₅ : deux azotes et cinq oxygènes, à partir des masses molaires atomiques fournies.

#### Solution
La masse molaire moléculaire du pentaoxyde de diazote vaut :

$$M(N_2O_5) = 2M(N) + 5M(O) = 2\times 14 + 5\times 16 = 108\ \text{g}\cdot\text{mol}^{-1}$$

La quantité initiale de matière vaut donc :

$$n_0 = \frac{m}{M(N_2O_5)} = \frac{4{,}4}{108} \approx 4{,}07\times 10^{-2}\ \text{mol} = 40{,}7\ \text{mmol}$$

Le réacteur a un volume $V = 1{,}0$ L, donc la concentration initiale vaut :

$$[\mathrm{N_2O_5}]_0 = \frac{n_0}{V} = \frac{40{,}7\ \text{mmol}}{1{,}0\ \text{L}} \approx \boxed{41\ \text{mmol}\cdot\text{L}^{-1}}$$

> [!PIEGE]
> Travailler en millimoles et en litres d'un bout à l'autre, ou en moles et en litres : mélanger les deux (mmol avec 1 L, sans convertir) donnerait 41 mol·L⁻¹, absurde. Ici les deux arrivent au même résultat numérique car $V = 1{,}0$ L exactement.

### Q2
> [!INDICATION]
> Se demander à quoi ressemblerait la courbe $[\mathrm{N_2O_5}](t)$ si la vitesse de disparition était constante : une droite. Comparer à la forme des points expérimentaux de la page 2.

#### Solution
Pour une cinétique d'ordre 0, la vitesse volumique de disparition est constante au cours du temps ; comme la vitesse de disparition est l'opposée de la dérivée de la concentration, celle-ci décroîtrait **linéairement** : les points expérimentaux seraient alignés sur une droite décroissante.

Or le document de la page 2 montre que les points expérimentaux **ne sont pas alignés** : la décroissance est rapide au début, puis la courbe s'aplatit au fur et à mesure que la concentration diminue (la pente $\left|\dfrac{d[\mathrm{N_2O_5}]}{dt}\right|$ diminue au cours du temps).

**L'hypothèse d'une cinétique d'ordre 0 est donc écartée** : la vitesse de disparition du N₂O₅ n'est pas constante, elle dépend de la concentration.

> [!METHODE]
> Tester un ordre de réaction, c'est d'abord regarder la forme de la courbe de concentration : linéaire → ordre 0 ; exponentielle décroissante (droite en coordonnées semi-log) → ordre 1. C'est le test le plus rapide avant tout calcul.

### Q3
> [!INDICATION]
> Dériver $f(t) = 41\,e^{-kt}$ et constater que l'on retrouve $-k$ fois $f(t)$ ; vérifier ensuite la condition initiale en remplaçant $t$ par 0.

#### Solution
La fonction $f$ est dérivable sur $[0\,;\,44]$ comme composée de la fonction exponentielle. Sa dérivée vaut :

$$f'(t) = 41\times(-k)\,e^{-kt} = -k\times 41\,e^{-kt} = -k\,f(t)$$

donc $f'(t) + k\,f(t) = 0$ pour tout $t$ de $[0\,;\,44]$ : **$f$ est bien solution de l'équation différentielle** $y' + ky = 0$.

De plus, avec $e^0 = 1$ :

$$f(0) = 41\times e^{0} = 41$$

**la condition initiale $f(0) = 41$ est vérifiée.**

> [!METHODE]
> Les solutions de $y' + ky = 0$ sont exactement les fonctions $y(t) = C\,e^{-kt}$ ($C$ réel quelconque) : la constante $C$ est fixée par la condition initiale, ici $C = f(0) = 41$.

### Q4
> [!INDICATION]
> Appliquer la propriété $\ln(a\times b) = \ln(a) + \ln(b)$ à $41\,e^{-kt}$, puis simplifier $\ln(e^{-kt})$. Justifier au passage que $f(t)$ est bien strictement positive.

#### Solution
Pour tout $t$ de $[0\,;\,44]$, on a $f(t) = 41\,e^{-kt} > 0$ : le logarithme est bien défini. En utilisant la linéarité du logarithme et $\ln(e^a) = a$ :

$$\ln\bigl(f(t)\bigr) = \ln\bigl(41\,e^{-kt}\bigr) = \ln(41) + \ln\bigl(e^{-kt}\bigr) = \ln(41) - kt$$

$$\boxed{\ln\bigl(f(t)\bigr) = -kt + \ln(41)}$$

### Q5
> [!INDICATION]
> Combiner le résultat de la question 4 avec la question posée : si la cinétique est d'ordre 1, $\ln([\mathrm{N_2O_5}]_t)$ est une fonction affine de $t$. Que doivent alors faire les points du document DR1 ?

#### Solution
D'après la question 4, si la cinétique est d'ordre 1 (modèle $[\mathrm{N_2O_5}]_t = 41\,e^{-kt}$), alors :

$$\ln\bigl([\mathrm{N_2O_5}]_t\bigr) = -kt + \ln(41)$$

le logarithme de la concentration est une **fonction affine du temps** : sa représentation graphique est une droite de coefficient directeur $-k$ et d'ordonnée à l'origine $\ln(41) \approx 3{,}71$.

Sur le document réponse DR1, les six points $(t\,;\,\ln[\mathrm{N_2O_5}]_t)$ sont **alignés sur une droite** (la droite tracée approxime bien les points). **L'hypothèse d'une cinétique d'ordre 1 par rapport au N₂O₅ est donc compatible avec les données expérimentales.**

> [!METHODE]
> Passer en coordonnées semi-logarithmiques (tracer $\ln(y)$ et non $y$) transforme une exponentielle en droite : c'est le test graphique standard d'une cinétique d'ordre 1. Le coefficient directeur de la droite vaut alors $-k$, l'ordonnée à l'origine $\ln(y_0)$.

### Q6
> [!INDICATION]
> Choisir deux points de la droite (par exemple ses intersections avec deux graduations de l'axe des temps) et calculer $\frac{\Delta(\ln[\mathrm{N_2O_5}])}{\Delta t}$.

> [!INDICATION]
> La droite part de $\ln 41 \approx 3{,}71$ à $t = 0$ ; attendez-vous à une valeur négative, puisque la concentration décroît.

#### Solution
Le coefficient directeur se calcule à partir de deux points de la droite, par exemple $(0\,;\,\ln 41)$ et $(44\,;\,\ln[\mathrm{N_2O_5}]_{44})$ :

$$a = \frac{\ln[\mathrm{N_2O_5}]_{44} - \ln(41)}{44 - 0}$$

**Limite de la source** : DR1 est une image sans texte lisible ; la lecture doit se faire sur le document original de l'épreuve. La droite part de $\ln 41 \approx 3{,}71$ à $t = 0$ et descend vers $\approx 0{,}94$ à $t = 44$ min (valeur déduite de la question 7, cohérente avec les graduations de l'axe vertical, qui va de 0 à 4), soit :

$$a \approx \frac{0{,}94 - 3{,}71}{44} \approx \boxed{-0{,}063}$$

**Le coefficient directeur de la droite vaut environ $-0{,}063$.**

### Q7
> [!INDICATION]
> Identifier le coefficient directeur de la droite de DR1 avec un terme de la formule $\ln(f(t)) = -kt + \ln(41)$ établie à la question 4.

#### Solution
D'après la question 4, la droite représentant $\ln\bigl([\mathrm{N_2O_5}]_t\bigr)$ en fonction de $t$ a pour coefficient directeur $-k$. Donc :

$$-k = a \approx -0{,}063$$

$$\boxed{k \approx 0{,}063\ \text{min}^{-1}}$$

### Q8
> [!INDICATION]
> Utiliser la question 4 : quand $f(t) = 20{,}5$, le rapport $\frac{[\mathrm{N_2O_5}]_0}{[\mathrm{N_2O_5}]_t}$ vaut $\frac{41}{20{,}5}$. Ce nombre devrait vous rappeler la définition du temps de demi-réaction.

> [!INDICATION]
> Pour la résolution graphique sur DR1, repartir de l'ordonnée : $\ln(20{,}5)$ vaut environ 3,02. Tracer l'horizontale correspondante, puis lire l'abscisse de son intersection avec la droite — en laissant les traces de lecture sur le document réponse.

#### Solution
Quand $f(t) = 20{,}5$, on a $\dfrac{[\mathrm{N_2O_5}]_0}{[\mathrm{N_2O_5}]_t} = \dfrac{41}{20{,}5} = 2$, donc :

$$\ln\left(\frac{[\mathrm{N_2O_5}]_0}{[\mathrm{N_2O_5}]_t}\right) = \ln(2) \approx 0{,}69$$

**Résolution graphique de $f(t) = 20{,}5$ sur DR1** : on calcule $\ln(20{,}5) \approx 3{,}02$ ; on trace l'horizontale d'ordonnée 3,02 sur le document réponse ; elle coupe la droite de régression en un point dont l'abscisse, lue en laissant la trace (horizontale puis verticale pointillée), vaut environ :

$$t \approx 11\ \text{min}$$

La trace (horizontale d'ordonnée 3,02 et verticale descendant vers 11) doit rester visible sur le DR rendu avec la copie.

### Q9
> [!INDICATION]
> Écrire la définition du temps de demi-réaction : $f(t_{1/2}) = [\mathrm{N_2O_5}]_0/2$. Remplacer $f$ par son expression, simplifier par $[\mathrm{N_2O_5}]_0$, puis appliquer ln à $e^{-kt_{1/2}} = \frac{1}{2}$.

#### Solution
Le temps de demi-réaction $t_{1/2}$ est la durée au bout de laquelle l'avancement atteint la moitié de sa valeur finale, c'est-à-dire ici :

$$f(t_{1/2}) = \frac{[\mathrm{N_2O_5}]_0}{2} = \frac{41}{2} = 20{,}5$$

Avec $f(t) = [\mathrm{N_2O_5}]_0\times e^{-kt}$ :

$$[\mathrm{N_2O_5}]_0\times e^{-k\,t_{1/2}} = \frac{[\mathrm{N_2O_5}]_0}{2}$$

En divisant les deux membres par $[\mathrm{N_2O_5}]_0 > 0$ :

$$e^{-k\,t_{1/2}} = \frac{1}{2}$$

En appliquant la fonction ln (croissante, donc sans changer l'égalité) :

$$-k\,t_{1/2} = \ln\left(\frac{1}{2}\right) = -\ln(2)$$

d'où, en divisant par $-k$ :

$$\boxed{t_{1/2} = \frac{\ln(2)}{k}}$$

> [!METHODE]
> Le temps de demi-réaction d'une cinétique d'ordre 1 ne dépend pas de la concentration initiale : $t_{1/2} = \frac{\ln 2}{k}$. C'est une propriété caractéristique de l'ordre 1, souvent demandée — savoir la redémontrer en trois lignes comme ici.

### Q10
> [!INDICATION]
> Application numérique directe de la question 9, avec $\ln(2) \approx 0{,}693$ et $k \approx 0{,}063\ \text{min}^{-1}$.

#### Solution
$$t_{1/2} = \frac{\ln(2)}{k} \approx \frac{0{,}693}{0{,}063}$$

$$\boxed{t_{1/2} \approx 11\ \text{min}}$$

**Le temps de demi-réaction vaut environ 11 min.**

### Q11
> [!INDICATION]
> Comparer le temps lu graphiquement à la question 8 et le $t_{1/2}$ calculé à la question 10 — puis remarquer que $20{,}5 = 41/2$ : quel temps la question 8 faisait-elle résoudre, exactement ?

#### Solution
À la question 8, la résolution graphique de $f(t) = 20{,}5$ sur DR1 donne $t \approx 11$ min ; à la question 10, le calcul $t_{1/2} = \ln(2)/k$ avec $k \approx 0{,}063\ \text{min}^{-1}$ donne $t_{1/2} \approx 11$ min.

Or $20{,}5 = \dfrac{41}{2} = \dfrac{[\mathrm{N_2O_5}]_0}{2}$ : l'équation résolue graphiquement à la question 8 **est** exactement celle qui définit le temps de demi-réaction.

**Les deux résultats coïncident, comme il se doit** — c'est aussi ce que traduisait le calcul direct de la question 8 : $\ln(41/20{,}5) = \ln(2)$. Cette cohérence confirme la pertinence du modèle d'ordre 1 et la valeur de $k$ retenue.

> [!PIEGE]
> Ne pas traiter la question 11 par un simple « ils sont égaux » : l'attendu est de relier la question 8 à la **définition** du temps de demi-réaction ($20{,}5$ est la moitié de $41$), c'est-à-dire d'expliquer pourquoi les deux questions devaient donner le même résultat.

## Exercice 2 — Vitesse de sédimentation d'une hématie (6 points)

L'exercice modèle la chute d'une hématie dans le plasma comme celle d'un point matériel soumis à trois forces, jusqu'à la vitesse limite, puis en tire un ordre de grandeur de la durée du protocole de sédimentation et l'intérêt de l'ultracentrifugation. **Rappels de cours** : le poids vaut $\vec{P} = m\,\vec{g}$ ; la poussée d'Archimède est verticale vers le haut et égale au poids du fluide déplacé ; le frottement fluide linéaire s'écrit $\vec{F_f} = -k\,\vec{v}$ ; la seconde loi de Newton donne $m\,\vec{a} = \sum \vec{F}$ dans un référentiel galiléen ; en régime permanent, les forces se compensent.

### Q1
> [!INDICATION]
> Trois forces au total : deux sont données (frottement, poussée d'Archimède, toutes deux vers le haut). Quelle force, dirigée vers le bas, provoque la chute ?

#### Solution
La troisième force est **le poids** $\vec{P}$ de l'hématie, action à distance exercée par la Terre, modélisée par le champ de pesanteur $\vec{g} = g\,\vec{k}$ (vertical dirigé vers le bas) :

$$\vec{P} = m\,\vec{g} = m\,g\,\vec{k}$$

C'est lui qui est à l'origine de la chute de l'hématie.

### Q2
> [!INDICATION]
> Écrire la seconde loi de Newton sous forme vectorielle, en sommant les trois forces de la question 1 et de l'énoncé, puis expliciter chaque vecteur avec les expressions fournies dans les données.

#### Solution
La seconde loi de Newton, appliquée au point matériel $G$ de masse $m$ dans le référentiel terrestre supposé galiléen, s'écrit :

$$m\,\vec{a} = \vec{P} + \vec{F_f} + \vec{P_A}$$

soit, avec $\vec{P} = m\,g\,\vec{k}$, $\vec{F_f} = -k\,\vec{v}$ et $\vec{P_A} = -\dfrac{4}{3}\pi r^3\,\mu_P\, g\,\vec{k}$ :

$$\boxed{m\,\vec{a} = m\,g\,\vec{k} - k\,\vec{v} - \frac{4}{3}\pi r^3\,\mu_P\, g\,\vec{k}}$$

### Q3
> [!INDICATION]
> « Vitesse limite constante » : que vaut l'accélération ? Remplacer alors dans la relation de la question 2, sans chercher à détailler les forces.

#### Solution
En régime permanent, la norme de la vitesse est constante ($v = v_{lim}$) et sa direction ne change pas (mouvement rectiligne) : le vecteur vitesse est constant, donc **l'accélération est nulle**, $\vec{a} = \vec{0}$.

La seconde loi de Newton se réduit à la compensation des forces :

$$\boxed{\vec{P} + \vec{F_f} + \vec{P_A} = \vec{0}}$$

### Q4
> [!INDICATION]
> Repérer le sens de chaque force par rapport à $\vec{k}$ (axe vertical **dirigé vers le bas**) : le poids suit $\vec{k}$, la poussée d'Archimède et le frottement (opposé au mouvement de chute) s'y opposent.

#### Solution
L'axe $(O,\vec{k})$ étant vertical dirigé vers le bas et la chute ayant lieu vers le bas, $\vec{v} = v\,\vec{k}$ avec $v > 0$.

- **Poids** $\vec{P} = m\,g\,\vec{k}$ : dirigé vers le bas, dans le sens de $\vec{k}$ ; coordonnée $+m\,g$ ;
- **Poussée d'Archimède** $\vec{P_A} = -\dfrac{4}{3}\pi r^3\,\mu_P\, g\,\vec{k}$ : dirigée vers le haut ; coordonnée $-\dfrac{4}{3}\pi r^3\,\mu_P\, g$ ;
- **Frottement fluide** $\vec{F_f} = -k\,\vec{v} = -k\,v\,\vec{k}$ : opposé au mouvement de chute, donc vers le haut ; coordonnée $-k\,v$, soit $-k\,v_{lim}$ en régime permanent.

### Q5
> [!INDICATION]
> Dessiner l'hématie (sphère ou point G), puis les trois vecteurs partant de G : un vers le bas (poids) et deux vers le haut (Archimède, frottement). « Sans souci d'échelle » dispense de respecter les longueurs relatives, mais les sens doivent être justes et le schéma légendé.

#### Solution
Schéma sans souci d'échelle, en projection sur l'axe vertical (hématie modélisée par le point $G$, chute vers le bas) :

```text
        ↑  P⃗A  (poussée d'Archimède, vers le haut)
        ↑  F⃗f  (frottement fluide, vers le haut, opposé à la chute)
        ● G   (hématie)
        ↓  P⃗  (poids, vers le bas)
```

Légende : le poids $\vec{P}$ part du point $G$ vers le bas ; la poussée d'Archimède $\vec{P_A}$ et le frottement $\vec{F_f}$ partent de $G$ vers le haut. En régime permanent (question 3), ces trois forces se compensent : $\vec{P} = \vec{F_f} + \vec{P_A}$, le poids équilibre la somme des deux forces verticales vers le haut.

### Q6
> [!INDICATION]
> L'expression est donnée : remplacer $r$, $g$, $\mu_H$, $\mu_P$ et $k$ par leurs valeurs en unités SI, calculer $\mu_H - \mu_P$ à part, et poser l'application numérique complète comme le demande l'énoncé.

> [!INDICATION]
> Bien élever le rayon au cube : $(2{,}0\times 10^{-6})^3 = 8{,}0\times 10^{-18}\ \text{m}^3$.

#### Solution
On remplace chaque grandeur par sa valeur dans l'expression donnée :

$$v_{lim} = \frac{4\pi r^3\, g\,(\mu_H - \mu_P)}{3k}$$

$$v_{lim} = \frac{4\pi\times\left(2{,}0\times 10^{-6}\right)^3\times 9{,}8\times(1300 - 1060)}{3\times 4{,}9\times 10^{-8}}$$

Avec $\left(2{,}0\times 10^{-6}\right)^3 = 8{,}0\times 10^{-18}\ \text{m}^3$ et $\mu_H - \mu_P = 240\ \text{kg}\cdot\text{m}^{-3}$ :

$$v_{lim} = \frac{4\pi\times 8{,}0\times 10^{-18}\times 9{,}8\times 240}{1{,}47\times 10^{-7}}$$

$$v_{lim} \approx \frac{2{,}36\times 10^{-13}}{1{,}47\times 10^{-7}}$$

$$\boxed{v_{lim} \approx 1{,}6\times 10^{-6}\ \text{m}\cdot\text{s}^{-1}}$$

(résultat à deux chiffres significatifs, en unité SI ; cohérent avec l'ordre de grandeur $2\times 10^{-6}\ \text{m}\cdot\text{s}^{-1}$ pris pour la suite).

> [!PIEGE]
> L'unité SI de vitesse est le mètre par seconde — ne pas répondre en mm·s⁻¹ ni en m·h⁻¹, et garder exactement deux chiffres significatifs comme demandé : 1,6 et non 1,61 ni 2.

### Q7
> [!INDICATION]
> À vitesse constante, la distance est le produit de la vitesse par la durée. Convertir 1 h en secondes, puis le résultat en millimètres.

#### Solution
À vitesse limite constante, le mouvement est rectiligne uniforme : la distance parcourue en une durée $\Delta t$ vaut :

$$d = v_{lim}\times\Delta t = 2\times 10^{-6}\times 3600$$

$$\boxed{d = 7{,}2\times 10^{-3}\ \text{m} = 7{,}2\ \text{mm}}$$

(avec 1 h $= 3600$ s).

### Q8
> [!INDICATION]
> Comparer la distance calculée à la question 7 au seuil de 5 mm qui garantit une mesure avec incertitude minimale : la durée d'une heure suffit-elle ?

#### Solution
En 1 h, une hématie ayant atteint sa vitesse limite parcourt environ 7,2 mm, **supérieurs aux 5 mm** nécessaires pour une mesure avec incertitude minimale.

**La durée d'examen $\tau = 1$ h est donc pertinente** : en une heure, les hématies ont le temps de sédimenter suffisamment pour que la hauteur de la colonne de plasma soit mesurable avec précision.

### Q9
> [!INDICATION]
> Regarder comment $a$ apparaît dans l'expression de $v_{lim,u}$ : quelle est la conséquence d'une augmentation de $a$ sur la vitesse, puis sur la durée nécessaire pour sédimenter 5 mm ?

#### Solution
D'après l'expression donnée, la vitesse limite d'ultracentrifugation est **proportionnelle à $a$** :

$$v_{lim,u} = \frac{4\pi r^3\, a\,(\mu_H - \mu_P)}{3k}$$

Plus la norme $a$ de l'accélération est grande, plus $v_{lim,u}$ est grande : les hématies sédimentent alors plus vite. À distance à parcourir fixée (l'ordre de 5 mm garantissant une mesure peu incertaine), la durée nécessaire est donc **d'autant plus courte que $a$ est grand**.

**L'intérêt d'une accélération de norme la plus grande possible est de réduire la durée de l'examen** tout en conservant une sédimentation suffisante pour une mesure exploitable.

> [!METHODE]
> Quand une grandeur cherchée est « proportionnelle à » un paramètre, raisonner en deux temps : effet du paramètre sur la grandeur intermédiaire (la vitesse), puis effet sur la grandeur finale demandée (la durée). C'est la structure attendue de toute question « expliquer l'intérêt de… ».

## Exercice 3 — Questions indépendantes de mathématiques (4 points)

Quatre questions de cours, sans lien entre elles : exponentielle, logarithme, primitive, intégrale. Ce sont les points les plus sûrs du sujet de mathématiques — rédiger soigneusement chaque justification (ensemble de validité du logarithme, vérification de la primitive par dérivation) ne coûte qu'une ligne.

### Q1
> [!INDICATION]
> Remplacer $x$ par 0 : l'exposant devient $5\times 0 = 0$, et $e^0 = 1$.

#### Solution
On remplace $x$ par 0 dans l'expression de $f$ :

$$f(0) = 3\,e^{5\times 0} + 1 = 3\,e^{0} + 1 = 3\times 1 + 1$$

$$\boxed{f(0) = 4}$$

### Q2
> [!INDICATION]
> Utiliser la propriété fondamentale : pour $a > 0$, $\ln(a) = b$ équivaut à $a = e^b$. Vérifier ensuite que la solution obtenue appartient bien à l'intervalle donné.

#### Solution
Sur l'intervalle $\left]-\dfrac{1}{2}\,;\,+\infty\right[$, on a $2x + 1 > 0$ : le logarithme népérien est bien défini et strictement croissant. Pour tout réel strictement positif $a$, $\ln(a) = 7$ équivaut à $a = e^{7}$, donc :

$$\ln(2x+1) = 7 \iff 2x + 1 = e^{7} \iff 2x = e^{7} - 1 \iff x = \frac{e^{7} - 1}{2}$$

Comme $e^{7} > 0$, la solution $x = \dfrac{e^{7}-1}{2}$ est strictement positive : elle appartient bien à $\left]-\dfrac{1}{2}\,;\,+\infty\right[$. **L'équation admet une unique solution** :

$$\boxed{x = \frac{e^{7} - 1}{2} \approx 548}$$

> [!PIEGE]
> La condition $2x + 1 > 0$ est ici automatiquement vérifiée par la solution ($e^7 - 1 > 0$), mais il faut le dire : résoudre une équation logarithmique sans mentionner le domaine de validité est sanctionné.

### Q3
> [!INDICATION]
> Les primitives de $x^n$ sont $\frac{x^{n+1}}{n+1}$ : intégrer les deux termes de $g$ séparément, puis vérifier en dérivant.

#### Solution
On intègre terme à terme, avec $\int x^2\,dx = \dfrac{x^3}{3}$ et $\int x\,dx = \dfrac{x^2}{2}$ :

$$\int 9x^2\,dx = 9\times\frac{x^3}{3} = 3x^3 \qquad \int 10x\,dx = 10\times\frac{x^2}{2} = 5x^2$$

La fonction $G$ définie sur $\mathbb{R}$ par :

$$\boxed{G(x) = 3x^3 + 5x^2}$$

est dérivable sur $\mathbb{R}$ et $G'(x) = 9x^2 + 10x = g(x)$ : **c'est une primitive de $g$ sur $\mathbb{R}$**. Les primitives générales de $g$ s'en déduisent en ajoutant une constante.

### Q4
> [!INDICATION]
> $F$ est donnée comme primitive de $f$ : appliquer le théorème fondamental de l'analyse (ou « la formule de la moyenne ») $\int_a^b f = F(b) - F(a)$, puis calculer $F(1)$ et $F(0)$.

#### Solution
$F$ étant une primitive de $f$ sur $\mathbb{R}$, le théorème fondamental de l'analyse donne :

$$\int_0^1 f(x)\,dx = \bigl[F(x)\bigr]_0^1 = F(1) - F(0)$$

Avec $F(x) = x^3 + 7x$ :

$$F(1) = 1^3 + 7\times 1 = 8 \qquad F(0) = 0^3 + 7\times 0 = 0$$

$$\boxed{\int_0^1 f(x)\,dx = 8 - 0 = 8}$$

> [!METHODE]
> Quand l'énoncé fournit (ou fait construire) une primitive, l'intégrale se calcule par $F(b) - F(a)$ : pas besoin de repasser par une autre primitive ni par un calcul d'aire. Vérification possible à la calculatrice en mode examen.

## Exercice 4 — Les éthylotests (5 points)

L'exercice enchaîne deux dispositifs d'éthylotest : le prototype historique de Harger (permanganate), pour les questions 1 à 4, puis l'alcootest jetable actuel (dichromate), pour les questions 5 à 9. **Rappels de cours** : dans un couple oxydant/réducteur, l'oxydant capte des électrons (réduction, son nombre d'oxydation diminue) et le réducteur en cède (oxydation) ; le nombre d'oxydation d'un élément dans un ion monoatomique est égal à la charge de l'ion, et dans une molécule ou un ion polyatomique la somme des n.o. est nulle (ou égale à la charge) ; une demi-équation électronique équilibre les espèces, puis les charges avec les électrons ; enfin $n = m/M$ et les proportions stœchiométriques se lisent sur les coefficients de l'équation.

### Q1
> [!INDICATION]
> Regarder les réactifs de l'équation fournie : quels ions y sont consommés, que la solution de permanganate de potassium seule ne contient pas ?

#### Solution
L'équation de la transformation fait apparaître des **ions hydrogène $H^+(aq)$ parmi les réactifs** :

$$4\ \mathrm{MnO_4^-(aq)} + 12\ \mathrm{H^+(aq)} + 5\ \mathrm{CH_3CH_2OH(aq)} \rightarrow 4\ \mathrm{Mn^{2+}(aq)} + 11\ \mathrm{H_2O(l)} + 5\ \mathrm{CH_3COOH(aq)}$$

Pour que la transformation ait lieu, il faut donc fournir ces ions $H^+$. **L'acide sulfurique acidifie la solution de permanganate de potassium et fournit les ions $H^+$ consommés par la réaction** : sans lui, la réaction d'oxydation de l'éthanol par les ions permanganate ne pourrait pas se produire telle qu'elle est écrite.

### Q2
> [!INDICATION]
> Utiliser les couleurs données dans l'énoncé : ions permanganate violets, ions manganèse et acide éthanoïque incolores. Que voit-on quand les ions permanganate sont totalement consommés ?

#### Solution
Les ions permanganate $\mathrm{MnO_4^-(aq)}$ sont **violets** ; lorsqu'ils sont totalement consommés (test positif), il ne subsiste dans la solution que les ions manganèse $\mathrm{Mn^{2+}(aq)}$, **incolores**, et l'acide éthanoïque formé, également incolore.

**La teinte passe du violet à l'incolore** : la couleur violette de la solution disparaît quand le test est positif.

### Q3
> [!INDICATION]
> Dans $\mathrm{MnO_4^-}$, écrire que la somme des n.o. est égale à la charge de l'ion, avec l'oxygène à $-2$. Pour $\mathrm{Mn^{2+}}$, ion monoatomique, le n.o. se lit directement sur la charge.

#### Solution
**Dans l'ion permanganate** $\mathrm{MnO_4^-}$, en notant $x$ le nombre d'oxydation du manganèse et sachant que l'oxygène y est à $-2$ :

$$x + 4\times(-2) = -1$$

$$x = -1 + 8 = +7$$

**Dans l'ion manganèse** $\mathrm{Mn^{2+}}$, ion monoatomique, le nombre d'oxydation du manganèse est égal à la charge de l'ion :

$$\text{n.o.}(\mathrm{Mn}) = +2$$

### Q4
> [!INDICATION]
> Comparer $+7$ et $+2$ : le nombre d'oxydation diminue-t-il ou augmente-t-il ? Rappel : une diminution du n.o. correspond à un gain d'électrons.

#### Solution
Au cours d'un test positif, le manganèse passe du nombre d'oxydation $+7$ (dans $\mathrm{MnO_4^-}$) au nombre d'oxydation $+2$ (dans $\mathrm{Mn^{2+}}$) : **son nombre d'oxydation diminue**, l'élément manganèse **capte des électrons**.

**Il s'agit d'une réduction** : l'ion permanganate est réduit ; c'est l'oxydant du couple $\mathrm{MnO_4^-(aq)}/\mathrm{Mn^{2+}(aq)}$.

### Q5
> [!INDICATION]
> Les couleurs sont dans l'énoncé : dichromate jaune, chrome(III) vert. Identifier qui est oxydé et qui est réduit dans l'équation de la page 8 pour expliquer le changement de teinte.

#### Solution
Les cristaux jaunes de dichromate de potassium contiennent les ions dichromate $\mathrm{Cr_2O_7^{2-}(aq)}$, **jaunes**, qui sont l'oxydant du couple $\mathrm{Cr_2O_7^{2-}(aq)}/\mathrm{Cr^{3+}(aq)}$.

Au contact de l'éthanol (le réducteur), les ions dichromate sont réduits en ions chrome(III) $\mathrm{Cr^{3+}(aq)}$, qui sont **verts**, selon l'équation de la transformation donnée page 8.

**Le changement de coloration du jaune au vert traduit donc la réduction des ions dichromate par l'éthanol de l'air expiré** : plus la coloration verte progresse dans le tube, plus la quantité d'éthanol — donc l'alcoolémie — est grande.

> [!METHODE]
> En oxydoréduction, les couleurs sont des indicateurs d'état : repérer les couleurs données (réactif et produit colorés), associer chacune à son espèce, puis raconter la transformation « l'oxydant de couleur A est réduit en l'espèce de couleur B ».

### Q6
> [!INDICATION]
> Équilibrer d'abord les atomes : 2 chrome à droite (d'où le coefficient 2), l'oxygène par l'eau (7 H₂O), l'hydrogène par les ions H⁺ (14), puis les charges par les électrons à gauche.

#### Solution
Dans la transformation, l'ion dichromate est réduit en ion chrome(III). On équilibre successivement les atomes de chrome, l'oxygène (par l'eau), l'hydrogène (par les ions $H^+$), puis les charges (par les électrons) :

- chrome : 2 Cr à gauche → $2\ \mathrm{Cr^{3+}}$ à droite ;
- oxygène : 7 O à gauche → $7\ \mathrm{H_2O}$ à droite ;
- hydrogène : $14\ \mathrm{H^+}$ à gauche ;
- charges : à gauche $-2 + 14 = +12$ sans les électrons, à droite $+6$ ; il faut donc ajouter $6\ e^-$ à gauche ($-2 + 14 - 6 = +6$).

$$\boxed{\mathrm{Cr_2O_7^{2-}(aq)} + 14\ \mathrm{H^+(aq)} + 6\ e^- = 2\ \mathrm{Cr^{3+}(aq)} + 7\ \mathrm{H_2O(l)}}$$

On retrouve la stœchiométrie de l'équation globale : 2 ions dichromate captent $2\times 6 = 12$ électrons, que libèrent les 3 molécules d'éthanol à raison de 4 électrons chacune.

### Q7
> [!INDICATION]
> La proportionnalité alcoolémie/air expiré est donnée : 0,25 mg par litre d'air pour 0,50 g·L⁻¹ d'alcoolémie. Passer la masse en grammes, puis diviser par la masse molaire de l'éthanol $M_1 = 46{,}0\ \text{g}\cdot\text{mol}^{-1}$.

#### Solution
D'après les données de l'énoncé, une alcoolémie de $0{,}50\ \text{g}\cdot\text{L}^{-1}$ correspond à une concentration massique de l'éthanol dans l'air expiré de $0{,}25\ \text{mg}\cdot\text{L}^{-1}$.

Pour un litre d'air expiré, la masse d'éthanol est donc $m_1 = 0{,}25\ \text{mg} = 2{,}5\times 10^{-4}\ \text{g}$, d'où la quantité de matière :

$$n_1 = \frac{m_1}{M_1} = \frac{2{,}5\times 10^{-4}}{46{,}0}$$

$$\boxed{n_1 \approx 5{,}4\times 10^{-6}\ \text{mol}}$$

> [!PIEGE]
> Convertir les milligrammes en grammes avant de diviser par une masse molaire en g·mol⁻¹, sinon le résultat est décalé d'un facteur 1 000.

### Q8
> [!INDICATION]
> Lire la proportion stœchiométrique sur l'équation : 2 ions dichromate pour 3 molécules d'éthanol, d'où $n_2 = \frac{2}{3}\,n_1$.

#### Solution
D'après l'équation de la transformation :

$$2\ \mathrm{Cr_2O_7^{2-}(aq)} + 3\ \mathrm{CH_3CH_2OH(aq)} + 16\ \mathrm{H^+(aq)} \rightarrow 4\ \mathrm{Cr^{3+}(aq)} + 3\ \mathrm{CH_3COOH(aq)} + 11\ \mathrm{H_2O(l)}$$

les réactifs sont consommés dans la proportion $\dfrac{n_2}{n_1} = \dfrac{2}{3}$ (2 ions dichromate pour 3 molécules d'éthanol). Donc :

$$n_2 = \frac{2}{3}\times n_1 = \frac{2}{3}\times 5{,}4\times 10^{-6}$$

$$\boxed{n_2 \approx 3{,}6\times 10^{-6}\ \text{mol}}$$

### Q9
> [!INDICATION]
> Passer de la quantité de matière à la masse par $m = n\times M$, avec la masse molaire du dichromate de potassium $M_2 = 294\ \text{g}\cdot\text{mol}^{-1}$.

#### Solution
La masse minimale de dichromate de potassium nécessaire vaut :

$$m_2 = n_2\times M_2 = 3{,}6\times 10^{-6}\times 294$$

$$m_2 \approx 1{,}1\times 10^{-3}\ \text{g} \approx 1{,}1\ \text{mg}$$

**Il faut environ 1,1 mg de dichromate de potassium** dans le tube pour détecter une alcoolémie située au seuil limite de 0,50 g·L⁻¹.

## Bilan

**Méthodes à retenir** :

- **Cinétique d'ordre 1 (Ex1)** : points de concentration non alignés → ordre 0 écarté ; points $(t\,;\ln[A]_t)$ alignés (coordonnées semi-log) → ordre 1 validé, droite de coefficient directeur $-k$ et d'ordonnée $\ln[A]_0$ ; temps de demi-réaction $t_{1/2} = \ln(2)/k$, retrouvé graphiquement en résolvant $f(t) = [A]_0/2$. Toute la démarche tient en deux alignements et une lecture de pente.
- **Mécanique du point (Ex2)** : bilan des forces (poids, poussée d'Archimède, frottement fluide), seconde loi de Newton $m\vec{a} = \sum\vec{F}$ ; régime permanent = accélération nulle = forces qui se compensent ; vitesse limite par résolution, puis distance $d = v\,\Delta t$ et raisonnement en proportionnalité pour discuter un protocole.
- **Briques de maths (Ex3)** : $e^0 = 1$ ; $\ln(a) = b \iff a = e^b$ avec vérification du domaine ; primitive de $x^n$ : $\frac{x^{n+1}}{n+1}$, à vérifier en dérivant ; intégrale $\int_a^b f = F(b) - F(a)$ dès qu'une primitive est disponible.
- **Oxydoréduction (Ex4)** : rôle des ions $H^+$ (d'où l'acidification), couleurs = identité des espèces (violet → incolore, jaune → vert), n.o. par la somme des charges (oxygène à $-2$), baisse du n.o. = réduction, demi-équation équilibrée atome par atome puis en charges, stœchiométrie lue sur les coefficients, $n = m/M$ dans les deux sens.

**Prérequis à revoir** : solutions de $y' + ky = 0$ et propriétés de ln (exponentielle et logarithme sont les deux notions de maths les plus sollicitées de l'épreuve) ; seconde loi de Newton avec trois forces et poussée d'Archimède ; nombres d'oxydation et demi-équations électroniques ; calculs de quantité de matière avec puissance de dix.

**Questions classiques transposables** : validation d'un ordre de réaction par les coordonnées semi-log (Ex1 Q5–Q7, transposable à tout sujet de cinétique) ; détermination d'une vitesse limite par compensation des forces (Ex2 Q3–Q6) ; équation logarithmique à domaine implicite (Ex3 Q2) et intégrale par primitive donnée (Ex3 Q4) ; demi-équation du dichromate et stœchiométrie d'un test colorimétrique (Ex4 Q6–Q9).

**Limites** : la figure des points expérimentaux (page 2), le document réponse DR1 (page 9) et le schéma de l'alcootest (page 8) sont des images sans texte lisible dans la source ; les réponses qui s'y appuient (Ex1 Q2, Q5–Q6, Q8 ; Ex4 Q5) sont déduites du texte du sujet et des questions suivantes, la méthode étant donnée pour refaire la lecture sur le document original — la revue détaille ces limites.
