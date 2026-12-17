# Bac technologique STL — Mathématiques (septembre) 2024 · Corrigé guidé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | DeepSeek V4.1 Flash via Fireworks Nexus | high · standard | non renseignée | — |
| Révision | GPT-6.3 Astra | max · standard | 12/12/2026 | [voir le diff](https://github.com/knoel99/corriges-concours/commit/e0f52cdc291f9b5e2ce7233948bd45f5e7812e4b#diff-093c434d4f685d75569eb3e9822ba79bff8d96049b8df9a73770786479648ccb) |

## Présentation du sujet

Épreuve d'enseignement de spécialité **Physique-Chimie et Mathématiques** de la filière Sciences et technologies de laboratoire (STL), session de septembre 2024 (mercredi 11 septembre 2024, durée **3 h**, calculatrice avec mode examen actif autorisée). Notation : **Physique-Chimie 14/20**, **Mathématiques 6/20** — mais les deux disciplines sont imbriquées : l'exercice 1 (5 points) est doublement étiqueté « physique-chimie et mathématiques », et les maths pures de l'exercice 3 ne pèsent que 4 points. Le sujet comporte quatre exercices, tous obligatoires, et un **document réponse DR1 (page 9) à rendre avec la copie** :

- **Exercice 1 — Le pentaoxyde de diazote** (5 points, 11 questions) : cinétique chimique d'une décomposition. On écarte l'ordre 0 par la forme des points expérimentaux, on vérifie la compatibilité de l'ordre 1 avec le quasi-alignement des points sur DR1, on détermine la constante de vitesse par le coefficient directeur de la droite, puis on relie résolution graphique et temps de demi-réaction ;
- **Exercice 2 — Vitesse de sédimentation d'une hématie** (6 points, 9 questions) : mécanique du point. Bilan de trois forces (poids, poussée d'Archimède, frottement linéaire), seconde loi de Newton, passage au régime permanent (accélération nulle), calcul de la vitesse limite et discussion de la durée du protocole de sédimentation, puis de l'ultracentrifugation ;
- **Exercice 3 — Questions indépendantes de mathématiques** (4 points, 4 questions) : image par une exponentielle, équation en logarithme, primitive d'un polynôme du second degré, intégrale définie ;
- **Exercice 4 — Les éthylotests** (5 points, 9 questions) : chimie de l'oxydoréduction. Rôle des ions $H^+$, couleurs des espèces, nombres d'oxydation, demi-équation électronique du dichromate, stœchiométrie et masse de réactif au seuil de 0,50 g·L⁻¹.

**Difficulté, longueur et gestion du temps** : épreuve très guidée, avec quatre questions indépendantes dans l'exercice 3 ; 3 h pour 33 questions, soit environ 5 minutes par question. Les questions de calcul direct (Ex1 Q1, Q3, Q10 ; Ex2 Q6, Q7 ; Ex3 en entier ; Ex4 Q3, Q7 à Q9) rapportent vite des points et doivent être traitées sans traîner. Le document réponse DR1 doit être annoté **pendant** l'épreuve : il est à rendre avec la copie. La question 8 de l'exercice 1 demande de laisser les traits de construction visibles. **Questions abordables à ne pas manquer** : Ex1 Q1 et Q3, Ex3 Q1 et Q4, Ex4 Q3 et Q7.

## Exercice 1 — Le pentaoxyde de diazote (5 points)

L'exercice suit la démarche expérimentale complète d'une cinétique : concentration initiale, test de l'ordre 0, modélisation par une équation différentielle d'ordre 1, confrontation du modèle aux mesures sur DR1, détermination de $k$ puis du temps de demi-réaction. **Rappels de cours** : la concentration molaire est $c = n/V$.

Pour une cinétique d'ordre 0 la vitesse de disparition est constante (décroissance linéaire), pour une cinétique d'ordre 1 elle est proportionnelle à la concentration ($v = k\,[A]$) et la solution de $y' + ky = 0$ est $y(t) = y_0\,e^{-kt}$.

Enfin, $\ln(e^a) = a$ et la fonction ln n'est définie que sur $(0\,;+\infty)$.

### Q1
> [!INDICATION]
> Passer de la masse à la quantité de matière par la masse molaire moléculaire, puis de la quantité de matière à la concentration par le volume du réacteur.

> [!INDICATION]
> Ne pas oublier d'abord la masse molaire de N₂O₅ : deux azotes et cinq oxygènes, à partir des masses molaires atomiques fournies.

#### Solution
La masse molaire moléculaire du pentaoxyde de diazote vaut :

$$
\begin{aligned}
M(N_2O_5) &= 2M(N) + 5M(O) \\
&= 2\times 14 + 5\times 16 \\
&= 108\ \text{g}\cdot\text{mol}^{-1}
\end{aligned}
$$

La quantité initiale de matière vaut donc :

$$
\begin{aligned}
n_0 &= \frac{m}{M(N_2O_5)} \\
&= \frac{4{,}4}{108}\ \text{mol} \\
&\approx 4{,}07\times 10^{-2}\ \text{mol} \\
&= 40{,}7\ \text{mmol}
\end{aligned}
$$

Le réacteur a un volume $V = 1{,}0$ L, donc la concentration initiale vaut :

$$[\mathrm{N_2O_5}]_0 = \frac{n_0}{V} \approx \frac{40{,}7\ \text{mmol}}{1{,}0\ \text{L}} \approx \boxed{41\ \text{mmol}\cdot\text{L}^{-1}}$$

> [!PIEGE]
> Avec une quantité en millimoles et un volume en litres, on obtient des mmol·L⁻¹. Ainsi, $41\ \text{mmol}\cdot\text{L}^{-1} = 0{,}041\ \text{mol}\cdot\text{L}^{-1}$.

### Q2
> [!INDICATION]
> Quelle serait la forme du graphique de la concentration en fonction du temps si la vitesse de disparition était constante ? Comparer les variations de concentration sur deux intervalles de même durée à la page 2.

#### Solution
Pour une cinétique d'ordre 0, la vitesse volumique de disparition est constante au cours du temps ; comme la vitesse de disparition est l'opposée de la dérivée de la concentration, celle-ci décroîtrait **linéairement** : les points expérimentaux seraient alignés sur une droite décroissante.

Or les points de la page 2 **ne sont pas alignés**. Sur deux intervalles de 16 min, la concentration passe d'environ 41 à 16 mmol·L⁻¹ entre 0 et 16 min, puis d'environ 7,5 à 2,8 mmol·L⁻¹ entre 28 et 44 min. La baisse est donc bien plus rapide au début.

**L'hypothèse d'une cinétique d'ordre 0 est donc écartée** : la vitesse de disparition du N₂O₅ n'est pas constante.

> [!METHODE]
> Tester un ordre de réaction, c'est d'abord regarder la forme de la courbe de concentration : linéaire → ordre 0 ; exponentielle décroissante (droite en coordonnées semi-log) → ordre 1. C'est le test le plus rapide avant tout calcul.

### Q3
> [!INDICATION]
> Dériver $f(t) = 41\,e^{-kt}$ et constater que l'on retrouve $-k$ fois $f(t)$ ; vérifier ensuite la condition initiale en remplaçant $t$ par 0.

#### Solution
La fonction $f$ est dérivable sur $[0\,;\,44]$ comme composée de la fonction exponentielle. Sa dérivée vaut :

$$
\begin{aligned}
f'(t) &= 41\times(-k)\,e^{-kt} \\
&= -k\times 41\,e^{-kt} \\
&= -k\,f(t)
\end{aligned}
$$

donc $f'(t) + k\,f(t) = 0$ pour tout $t$ de $[0\,;\,44]$ : **$f$ est bien solution de l'équation différentielle** $y' + ky = 0$.

De plus, avec $e^0 = 1$ :

$$f(0) = 41\times e^{0} = 41$$

**La condition initiale $f(0) = 41$ est vérifiée.**

> [!METHODE]
> Les solutions de $y' + ky = 0$ sont exactement les fonctions $y(t) = C\,e^{-kt}$ ($C$ réel quelconque) : la constante $C$ est fixée par la condition initiale, ici $C = f(0) = 41$.

### Q4
> [!INDICATION]
> Appliquer la propriété $\ln(a\times b) = \ln(a) + \ln(b)$ à $41\,e^{-kt}$, puis simplifier $\ln(e^{-kt})$. Justifier au passage que $f(t)$ est bien strictement positive.

#### Solution
Pour tout $t$ de $[0\,;\,44]$, on a $f(t) = 41\,e^{-kt} > 0$. On utilise la propriété du logarithme d'un produit de deux nombres strictement positifs, puis l'identité $\ln(e^a) = a$.

$$
\begin{aligned}
\ln\bigl(f(t)\bigr) &= \ln\bigl(41\,e^{-kt}\bigr) \\
&= \ln(41) + \ln\bigl(e^{-kt}\bigr) \\
&= \ln(41) - kt
\end{aligned}
$$

$$\boxed{\ln\bigl(f(t)\bigr) = -kt + \ln(41)}$$

### Q5
> [!INDICATION]
> Combiner le résultat de la question 4 avec la question posée : si la cinétique est d'ordre 1, $\ln([\mathrm{N_2O_5}]_t)$ est une fonction affine de $t$. Que doivent alors faire les points du document DR1 ?

#### Solution
D'après la question 4, si la cinétique est d'ordre 1 (modèle $[\mathrm{N_2O_5}]_t = 41\,e^{-kt}$), alors :

$$\ln\bigl([\mathrm{N_2O_5}]_t\bigr) = -kt + \ln(41)$$

le logarithme de la concentration est une **fonction affine du temps** : sa représentation graphique est une droite de coefficient directeur $-k$ et d'ordonnée à l'origine $\ln(41) \approx 3{,}71$.

Sur le document réponse DR1, les six points $(t\,;\,\ln[\mathrm{N_2O_5}]_t)$ sont **presque alignés** sur la droite décroissante tracée, d'ordonnée à l'origine voisine de $3{,}71$. **L'hypothèse d'une cinétique d'ordre 1 par rapport au N₂O₅ est donc compatible avec les données expérimentales.**

> [!METHODE]
> Passer en coordonnées semi-logarithmiques (tracer $\ln(y)$ et non $y$) transforme une exponentielle en droite : c'est le test graphique standard d'une cinétique d'ordre 1. Le coefficient directeur de la droite vaut alors $-k$, l'ordonnée à l'origine $\ln(y_0)$.

### Q6
> [!INDICATION]
> Choisir deux points de la droite (par exemple près de deux croisements du quadrillage) et calculer $\frac{\Delta(\ln[\mathrm{N_2O_5}])}{\Delta t}$.

> [!INDICATION]
> Vérifier le signe en observant le sens de variation de la droite lorsque le temps augmente.

#### Solution
Sur la droite de DR1, on choisit les points $A$ et $B$ d'abscisses respectives 12 et 28 min. À l'aide du quadrillage, on lit $y_A \approx 3{,}0$ et $y_B \approx 2{,}0$. On en déduit le coefficient directeur

$$
\begin{aligned}
a &= \frac{y_B-y_A}{t_B-t_A} \\
&\approx \frac{2{,}0-3{,}0}{28-12} \\
&= -0{,}0625\ \text{min}^{-1}.
\end{aligned}
$$

### Q7
> [!INDICATION]
> Identifier le coefficient directeur de la droite de DR1 avec un terme de la formule $\ln(f(t)) = -kt + \ln(41)$ établie à la question 4.

#### Solution
D'après la question 4, le coefficient directeur vaut $-k$. On prend donc l'opposé de la pente lue à la question 6 et on arrondit à deux chiffres significatifs.

$$k = -a \approx 0{,}0625\ \text{min}^{-1}$$

$$\boxed{k \approx 0{,}063\ \text{min}^{-1}}$$

La lecture est approchée. En utilisant les extrémités de la droite, d'ordonnées voisines de $3{,}72$ et $1{,}03$, on trouverait environ $0{,}061\ \text{min}^{-1}$. Cet écart tient à la précision de lecture du graphique.

### Q8
> [!INDICATION]
> Diviser par deux la valeur initiale de la concentration exprimée en mmol·L⁻¹ avant de prendre son logarithme.

> [!INDICATION]
> Sur DR1, tracer l'horizontale à l'ordonnée calculée. À partir de son intersection avec la droite, descendre verticalement jusqu'à l'axe des temps.

#### Solution
La concentration initiale est exprimée en mmol·L⁻¹. L'ordonnée cherchée sur DR1 est donc

$$
\begin{aligned}
\ln\left(\frac{[\mathrm{N_2O_5}]_0}{2}\right)
&= \ln\left(\frac{41}{2}\right) \\
&= \ln(20{,}5) \\
&\approx 3{,}02.
\end{aligned}
$$

**Résolution graphique de $f(t) = 20{,}5$ sur DR1.** On trace l'horizontale d'ordonnée $3{,}02$, juste au-dessus de la graduation $3{,}00$, jusqu'à la droite. De ce point, on abaisse la verticale sur l'axe des temps. On lit, un peu avant la graduation 12,

$$\boxed{t \approx 11{,}5\ \text{min}}$$

Les deux traits de construction doivent rester visibles sur DR1.

### Q9
> [!INDICATION]
> Écrire la définition du temps de demi-réaction : $f(t_{1/2}) = [\mathrm{N_2O_5}]_0/2$. Remplacer $f$ par son expression, simplifier par $[\mathrm{N_2O_5}]_0$, puis appliquer ln à $e^{-kt_{1/2}} = \frac{1}{2}$.

#### Solution
Le temps de demi-réaction $t_{1/2}$ est la durée au bout de laquelle l'avancement atteint la moitié de sa valeur finale, c'est-à-dire ici :

$$
\begin{aligned}
f(t_{1/2}) &= \frac{[\mathrm{N_2O_5}]_0}{2} \\
&= \frac{41}{2} \\
&= 20{,}5
\end{aligned}
$$

Avec $f(t) = [\mathrm{N_2O_5}]_0\times e^{-kt}$ :

$$[\mathrm{N_2O_5}]_0\times e^{-k\,t_{1/2}} = \frac{[\mathrm{N_2O_5}]_0}{2}$$

En divisant les deux membres par $[\mathrm{N_2O_5}]_0 > 0$ :

$$e^{-k\,t_{1/2}} = \frac{1}{2}$$

Les deux membres sont strictement positifs. On peut donc prendre leur logarithme népérien.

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
> Comparer le temps lu graphiquement à la question 8 et le $t_{1/2}$ calculé à la question 10 — puis remarquer que $20{,}5 = 41/2$ : quelle durée cherchait-on à la question 8 ?

#### Solution
À la question 8, la résolution graphique de $f(t) = 20{,}5$ sur DR1 donne $t \approx 11{,}5$ min. À la question 10, le calcul $t_{1/2} = \ln(2)/k$ avec $k \approx 0{,}063\ \text{min}^{-1}$ donne $t_{1/2} \approx 11$ min.

Or $20{,}5 = \dfrac{41}{2} = \dfrac{[\mathrm{N_2O_5}]_0}{2}$ : l'équation résolue graphiquement à la question 8 **est** exactement celle qui définit le temps de demi-réaction.

**Les deux résultats sont compatibles.** Le léger écart, de l'ordre d'une demi-minute, s'explique par la précision de la lecture graphique et par l'emploi de la valeur approchée de $k$ à la question 10.

> [!PIEGE]
> Ne pas traiter la question 11 par un simple « ils sont proches » : l'attendu est de relier la question 8 à la **définition** du temps de demi-réaction ($20{,}5$ est la moitié de $41$), ce qui explique que les deux durées soient proches.

## Exercice 2 — Vitesse de sédimentation d'une hématie (6 points)

L'exercice modélise la chute d'une hématie dans le plasma comme celle d'un point matériel soumis à trois forces, jusqu'à la vitesse limite, puis en tire un ordre de grandeur de la durée du protocole de sédimentation et l'intérêt de l'ultracentrifugation. **Rappels de cours** : le poids vaut $\vec{P} = m\,\vec{g}$ ; la poussée d'Archimède est dirigée verticalement vers le haut et sa norme est égale à celle du poids du fluide déplacé ; le frottement fluide linéaire s'écrit $\vec{F_f} = -k\,\vec{v}$ ; la seconde loi de Newton donne $m\,\vec{a} = \sum \vec{F}$ dans un référentiel galiléen ; en régime permanent, les forces se compensent.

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
> Repérer le sens de chaque force par rapport à $\vec{k}$ (axe vertical **dirigé vers le bas**). Quel signe donner à la coordonnée d'une force opposée à ce vecteur ?

#### Solution
L'axe $(O,\vec{k})$ étant vertical dirigé vers le bas et la chute ayant lieu vers le bas, $\vec{v} = v\,\vec{k}$ avec $v > 0$.

- **Poids** $\vec{P} = m\,g\,\vec{k}$ : dirigé vers le bas, dans le sens de $\vec{k}$ ; coordonnée $+m\,g$ ;
- **Poussée d'Archimède** $\vec{P_A} = -\dfrac{4}{3}\pi r^3\,\mu_P\, g\,\vec{k}$ : dirigée vers le haut ; coordonnée $-\dfrac{4}{3}\pi r^3\,\mu_P\, g$ ;
- **Frottement fluide** $\vec{F_f} = -k\,\vec{v} = -k\,v\,\vec{k}$ : opposé au mouvement de chute, donc vers le haut ; coordonnée $-k\,v$, soit $-k\,v_{lim}$ en régime permanent.

### Q5
> [!INDICATION]
> Partir du point $G$ et utiliser les signes obtenus à la question 4 pour orienter les trois flèches. « Sans souci d'échelle » dispense de respecter les longueurs relatives. Légender chaque force.

#### Solution
Schéma sans souci d'échelle, en projection sur l'axe vertical (hématie modélisée par le point $G$, chute vers le bas) :

```text
        ↑  P_A  (poussée d'Archimède)
        │
        ↑  F_f  (frottement fluide)
        │
        ● G     (hématie)
        │
        ↓  P    (poids)
```

Légende : le poids $\vec{P}$ part du point $G$ vers le bas ; la poussée d'Archimède $\vec{P_A}$ et le frottement $\vec{F_f}$ partent de $G$ vers le haut. En régime permanent, d'après la question 3, le poids est opposé à la somme des deux autres forces.

$$\vec{P} = -\bigl(\vec{F_f} + \vec{P_A}\bigr)$$

### Q6
> [!INDICATION]
> L'expression est donnée : remplacer $r$, $g$, $\mu_H$, $\mu_P$ et $k$ par leurs valeurs en unités SI, calculer $\mu_H - \mu_P$ à part, et poser l'application numérique complète comme le demande l'énoncé.

> [!INDICATION]
> En élevant le rayon au cube, penser à élever aussi la puissance de dix et l'unité au cube.

#### Solution
On remplace chaque grandeur par sa valeur dans l'expression donnée :

$$v_{lim} = \frac{4\pi r^3\, g\,(\mu_H - \mu_P)}{3k}$$

$$v_{lim} = \frac{4\pi\times\left(2{,}0\times 10^{-6}\right)^3\times 9{,}8\times(1300 - 1060)}{3\times 4{,}9\times 10^{-8}}\ \text{m}\cdot\text{s}^{-1}$$

Avec $r^3 = \left(2{,}0\times 10^{-6}\ \text{m}\right)^3 = 8{,}0\times 10^{-18}\ \text{m}^3$ et $\mu_H - \mu_P = 240\ \text{kg}\cdot\text{m}^{-3}$ :

$$v_{lim} = \frac{4\pi\times 8{,}0\times 10^{-18}\times 9{,}8\times 240}{1{,}47\times 10^{-7}}\ \text{m}\cdot\text{s}^{-1}$$

$$v_{lim} \approx \frac{2{,}36\times 10^{-13}}{1{,}47\times 10^{-7}}\ \text{m}\cdot\text{s}^{-1}$$

$$\boxed{v_{lim} \approx 1{,}6\times 10^{-6}\ \text{m}\cdot\text{s}^{-1}}$$

(résultat à deux chiffres significatifs, en unité SI ; cohérent avec l'ordre de grandeur $2\times 10^{-6}\ \text{m}\cdot\text{s}^{-1}$ pris pour la suite).

> [!PIEGE]
> L'unité SI de vitesse est le mètre par seconde — ne pas répondre en mm·s⁻¹ ni en m·h⁻¹, et garder exactement deux chiffres significatifs comme demandé : 1,6 et non 1,61 ni 2.

### Q7
> [!INDICATION]
> À vitesse constante, la distance est le produit de la vitesse par la durée. Convertir 1 h en secondes, puis le résultat en millimètres.

#### Solution
À vitesse limite constante, le mouvement est rectiligne uniforme. Pour la suite, l'énoncé impose de prendre $v_{lim} = 2\times 10^{-6}\ \text{m}\cdot\text{s}^{-1}$.

$$d = v_{lim}\times\Delta t = 2\times 10^{-6}\times 3600\ \text{m}$$

$$\boxed{d = 7{,}2\times 10^{-3}\ \text{m} = 7{,}2\ \text{mm}}$$

(avec 1 h $= 3600$ s).

### Q8
> [!INDICATION]
> Comparer la distance obtenue à la question 7 à l'ordre de grandeur de 5 mm indiqué dans l'énoncé.

#### Solution
En 1 h, une hématie ayant atteint sa vitesse limite parcourt environ 7,2 mm. Cette distance est **du même ordre de grandeur que les 5 mm** indiqués pour une mesure avec une incertitude minimale.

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

$$
\begin{aligned}
f(0) &= 3\,e^{5\times 0} + 1 \\
&= 3\,e^{0} + 1 \\
&= 3\times 1 + 1
\end{aligned}
$$

$$\boxed{f(0) = 4}$$

### Q2
> [!INDICATION]
> Utiliser la propriété fondamentale : pour $a > 0$, $\ln(a) = b$ équivaut à $a = e^b$. Vérifier ensuite que la solution obtenue appartient bien à l'intervalle donné.

#### Solution
Sur l'intervalle $\left]-\dfrac{1}{2}\,;\,+\infty\right[$, on a $2x + 1 > 0$ : la fonction $x\mapsto \ln(2x+1)$ est bien définie et strictement croissante. Pour tout réel strictement positif $a$, $\ln(a) = 7$ équivaut à $a = e^{7}$, donc :

$$
\begin{aligned}
\ln(2x+1) = 7 &\iff 2x + 1 = e^{7} \\
&\iff 2x = e^{7} - 1 \\
&\iff x = \frac{e^{7} - 1}{2}
\end{aligned}
$$

Comme $e^{7} > e^0 = 1$, la solution $x = \dfrac{e^{7}-1}{2}$ est strictement positive : elle appartient bien à $\left]-\dfrac{1}{2}\,;\,+\infty\right[$. **L'équation admet une unique solution** :

$$\boxed{x = \frac{e^{7} - 1}{2} \approx 548}$$

> [!PIEGE]
> Pour vérifier le domaine, remplacer $x$ par la valeur obtenue dans l'argument du logarithme. On trouve $2x+1=e^7>0$.

### Q3
> [!INDICATION]
> Pour un entier naturel $n$, une primitive de $x^n$ est $\frac{x^{n+1}}{n+1}$. Traiter les deux termes de $g$ séparément, puis vérifier en dérivant.

#### Solution
On choisit pour primitives respectives de $x^2$ et de $x$ les fonctions $x\mapsto \dfrac{x^3}{3}$ et $x\mapsto \dfrac{x^2}{2}$. En multipliant la première par 9 et la seconde par 10, puis en les additionnant, on obtient la fonction $G$ définie sur $\mathbb{R}$ par

$$\boxed{G(x) = 3x^3 + 5x^2}$$

Elle est dérivable sur $\mathbb{R}$ et $G'(x) = 9x^2 + 10x = g(x)$ : **c'est une primitive de $g$ sur $\mathbb{R}$**. Les primitives générales de $g$ s'en déduisent en ajoutant une constante.

### Q4
> [!INDICATION]
> $F$ est donnée comme primitive de $f$ : appliquer le théorème fondamental de l'analyse $\int_a^b f = F(b) - F(a)$, puis calculer $F(1)$ et $F(0)$.

#### Solution
$F$ étant une primitive de $f$ sur $\mathbb{R}$, le théorème fondamental de l'analyse donne :

$$\int_0^1 f(x)\,dx = \bigl[F(x)\bigr]_0^1 = F(1) - F(0)$$

Avec $F(x) = x^3 + 7x$ :

$$
\begin{aligned}
F(1) &= 1^3 + 7\times 1 = 8 \\
F(0) &= 0^3 + 7\times 0 = 0
\end{aligned}
$$

$$\boxed{\int_0^1 f(x)\,dx = 8 - 0 = 8}$$

> [!METHODE]
> Quand l'énoncé fournit (ou fait construire) une primitive, l'intégrale se calcule par $F(b) - F(a)$ : pas besoin de repasser par une autre primitive ni par un calcul d'aire. Vérification possible à la calculatrice en mode examen.

## Exercice 4 — Les éthylotests (5 points)

L'exercice enchaîne deux dispositifs d'éthylotest : le prototype historique de Harger (permanganate), pour les questions 1 à 4, puis l'alcootest jetable actuel (dichromate), pour les questions 5 à 9. **Rappels de cours** : dans un couple oxydant/réducteur, l'oxydant capte des électrons (réduction, son nombre d'oxydation diminue) et le réducteur en cède (oxydation) ; le nombre d'oxydation d'un élément dans un ion monoatomique est égal à la charge de l'ion, et la somme des nombres d'oxydation (n.o.) des atomes d'une espèce est égale à sa charge globale exprimée en unités de charge élémentaire ; une demi-équation électronique équilibre les espèces, puis les charges avec les électrons ; enfin $n = m/M$ et les proportions stœchiométriques se lisent sur les coefficients de l'équation.

### Q1
> [!INDICATION]
> Repérer dans l'équation les ions réactifs que l'ajout d'acide sulfurique apporte en quantité suffisante.

#### Solution
L'équation de la transformation fait apparaître des **ions hydrogène $H^+(aq)$ parmi les réactifs** :

$$4\ \mathrm{MnO_4^-(aq)} + 12\ \mathrm{H^+(aq)} + 5\ \mathrm{CH_3CH_2OH(aq)} \rightarrow 4\ \mathrm{Mn^{2+}(aq)} + 11\ \mathrm{H_2O(l)} + 5\ \mathrm{CH_3COOH(aq)}$$

La réaction consomme 12 ions $H^+$ pour 4 ions permanganate. **L'acide sulfurique fournit les ions $H^+$ nécessaires** à l'oxydation de l'éthanol selon cette équation.

### Q2
> [!INDICATION]
> Utiliser les couleurs données dans l'énoncé : ions permanganate violets, ions manganèse et acide éthanoïque incolores. Que voit-on quand les ions permanganate sont totalement consommés ?

#### Solution
Les ions permanganate $\mathrm{MnO_4^-(aq)}$ sont **violets**. Lors d'un test positif, ils sont totalement consommés. Les ions manganèse $\mathrm{Mn^{2+}(aq)}$ et l'acide éthanoïque formés sont **incolores**.

**La teinte passe du violet à l'incolore** : la couleur violette de la solution disparaît quand le test est positif.

### Q3
> [!INDICATION]
> Pour un ion monoatomique, lire le nombre d'oxydation sur la charge. Pour un ion polyatomique, utiliser la somme des nombres d'oxydation des atomes de l'ion.

#### Solution
**Dans l'ion manganèse** $\mathrm{Mn^{2+}}$, ion monoatomique, le nombre d'oxydation du manganèse est égal à la charge de l'ion exprimée en unités de charge élémentaire.

$$\text{n.o.}(\mathrm{Mn}) = +2$$

**Dans l'ion permanganate** $\mathrm{MnO_4^-}$, en notant $x$ le nombre d'oxydation du manganèse et sachant que l'oxygène y est à $-2$, on écrit que la somme des nombres d'oxydation des atomes est égale à la charge de l'ion exprimée en unités de charge élémentaire.

$$x + 4\times(-2) = -1$$

$$x = -1 + 8 = +7$$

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
Les cristaux jaunes de dichromate de potassium contiennent les ions dichromate $\mathrm{Cr_2O_7^{2-}}$, **jaunes**, qui sont l'oxydant du couple $\mathrm{Cr_2O_7^{2-}(aq)}/\mathrm{Cr^{3+}(aq)}$.

Au contact de l'éthanol (le réducteur), les ions dichromate sont réduits en ions chrome(III) $\mathrm{Cr^{3+}(aq)}$, qui sont **verts**, selon l'équation de la transformation donnée page 8.

**Le changement de coloration du jaune au vert traduit donc la réduction des ions dichromate par l'éthanol de l'air expiré** : plus la coloration verte progresse dans le tube, plus la quantité d'éthanol — donc l'alcoolémie — est grande.

> [!METHODE]
> En oxydoréduction, les couleurs sont des indicateurs d'état : repérer les couleurs données (réactif et produit colorés), associer chacune à son espèce, puis raconter la transformation « l'oxydant de couleur A est réduit en l'espèce de couleur B ».

### Q6
> [!INDICATION]
> Équilibrer les atomes de chrome, puis ceux d'oxygène avec l'eau et ceux d'hydrogène avec les ions $H^+$. Comparer ensuite les charges pour déterminer le nombre d'électrons à ajouter.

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

$$n_1 = \frac{m_1}{M_1} = \frac{2{,}5\times 10^{-4}}{46{,}0}\ \text{mol}$$

$$\boxed{n_1 \approx 5{,}4\times 10^{-6}\ \text{mol}}$$

> [!PIEGE]
> Convertir les milligrammes en grammes avant de diviser par une masse molaire en g·mol⁻¹, sinon le résultat est décalé d'un facteur 1 000.

### Q8
> [!INDICATION]
> Repérer les coefficients stœchiométriques de l'ion dichromate et de l'éthanol. Dans quel rapport ces deux réactifs sont-ils consommés ?

#### Solution
D'après l'équation de la transformation :

$$2\ \mathrm{Cr_2O_7^{2-}(aq)} + 3\ \mathrm{CH_3CH_2OH(aq)} + 16\ \mathrm{H^+(aq)} \rightarrow 4\ \mathrm{Cr^{3+}(aq)} + 3\ \mathrm{CH_3COOH(aq)} + 11\ \mathrm{H_2O(l)}$$

les réactifs sont consommés dans la proportion $\dfrac{n_2}{n_1} = \dfrac{2}{3}$ (2 ions dichromate pour 3 molécules d'éthanol). Donc :

$$n_2 = \frac{2}{3}\times n_1 \approx \frac{2}{3}\times 5{,}4\times 10^{-6}\ \text{mol}$$

$$\boxed{n_2 \approx 3{,}6\times 10^{-6}\ \text{mol}}$$

### Q9
> [!INDICATION]
> Passer de la quantité de matière à la masse par $m = n\times M$, avec la masse molaire du dichromate de potassium $M_2 = 294\ \text{g}\cdot\text{mol}^{-1}$.

#### Solution
Une mole de dichromate de potassium $\mathrm{K_2Cr_2O_7}$ apporte une mole d'ions $\mathrm{Cr_2O_7^{2-}}$. La quantité minimale de sel est donc $n_2$.

$$m_2 = n_2\times M_2 \approx 3{,}6\times 10^{-6}\times 294\ \text{g}$$

$$m_2 \approx 1{,}1\times 10^{-3}\ \text{g} = 1{,}1\ \text{mg}$$

**Il faut environ 1,1 mg de dichromate de potassium** dans le tube pour détecter une alcoolémie située au seuil limite de 0,50 g·L⁻¹.

## Bilan

**Méthodes à retenir** :

- **Cinétique d'ordre 1 (Ex1)** : points de concentration non alignés → ordre 0 écarté ; points $(t\,;\ln[A]_t)$ presque alignés (coordonnées semi-log) → ordre 1 compatible avec les mesures, droite de coefficient directeur $-k$ et d'ordonnée $\ln[A]_0$ ; temps de demi-réaction $t_{1/2} = \ln(2)/k$, retrouvé graphiquement en résolvant $f(t) = [A]_0/2$. Toute la démarche tient en deux tests d'alignement et une lecture de pente.
- **Mécanique du point (Ex2)** : bilan des forces (poids, poussée d'Archimède, frottement fluide), seconde loi de Newton $m\vec{a} = \sum\vec{F}$ ; régime permanent = accélération nulle = forces qui se compensent ; calcul de la vitesse limite à partir de l'expression donnée, puis distance $d = v\,\Delta t$ et raisonnement en proportionnalité pour discuter un protocole.
- **Briques de maths (Ex3)** : $e^0 = 1$ ; $\ln(a) = b \iff a = e^b$ avec vérification du domaine ; pour $n$ entier naturel, une primitive de $x^n$ est $\frac{x^{n+1}}{n+1}$, à vérifier en dérivant ; intégrale $\int_a^b f = F(b) - F(a)$ dès qu'une primitive est disponible.
- **Oxydoréduction (Ex4)** : rôle des ions $H^+$ (d'où l'acidification), suivi de la transformation par la couleur (violet → incolore, jaune → vert), somme des n.o. égale à la charge globale de l'espèce en unités de charge élémentaire (oxygène à $-2$), baisse du n.o. = réduction, demi-équation équilibrée atome par atome puis en charges, stœchiométrie lue sur les coefficients, $n = m/M$ dans les deux sens.

**Prérequis à revoir** : solutions de $y' + ky = 0$ et propriétés de ln (exponentielle et logarithme sont les deux notions de maths les plus sollicitées de l'épreuve) ; seconde loi de Newton avec trois forces et poussée d'Archimède ; nombres d'oxydation et demi-équations électroniques ; calculs de quantité de matière avec puissance de dix.

**Questions classiques transposables** : test de l'ordre 1 par les coordonnées semi-logarithmiques (Ex1 Q5–Q7) ; détermination d'une vitesse limite par compensation des forces (Ex2 Q3–Q6) ; équation logarithmique sur un intervalle donné (Ex3 Q2) et intégrale par primitive donnée (Ex3 Q4) ; demi-équation du dichromate et stœchiométrie d'un test colorimétrique (Ex4 Q6–Q9).
