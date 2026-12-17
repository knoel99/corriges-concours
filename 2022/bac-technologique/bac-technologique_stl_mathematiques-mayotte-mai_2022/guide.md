# Bac technologique STL — Mathématiques — Mayotte mai 2022 · Corrigé guidé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | DeepSeek V4.1 Flash via Fireworks Nexus | high · standard | non renseignée | — |
| Révision | GPT-6.3 Astra | max · standard | 12/12/2026 | [voir le diff](https://github.com/knoel99/corriges-concours/commit/011d6b5feb3fcea241ec2b613812fa7489250f01#diff-3359f39ccc8c3819c1bfc64893902203af860cb7eeb0dfa8680ebb5c7098227b) |

## Présentation du sujet

Épreuve d'enseignement de spécialité « Physique-Chimie et Mathématiques » de la série Sciences et Technologies de Laboratoire, session 2022 (sujet de Mayotte, mai 2022), durée 3 h, calculatrice avec mode examen actif autorisée. La répartition annoncée en page de garde est de **14 points de physique-chimie et 6 points de mathématiques**. Quatre exercices, dont un exercice 4 à option (A ou B) :

- **Exercice 1 (4 points, physique-chimie et mathématiques)** — la décomposition du méthyltrichlorosilane (MTS, $\mathrm{CH_3SiCl_3}$) dans le procédé de dépôt chimique en phase vapeur du carbure de silicium, matériau des miroirs du télescope Herschel. Quatre questions de cinétique chimique (temps de demi-réaction, constante de vitesse, vitesse de disparition) précèdent trois questions de mathématiques (dérivation, variations de la vitesse et recherche d'un seuil à l'aide du modèle $C(t) = 0{,}30\,\mathrm{e}^{-0{,}035\,t}$).
- **Exercice 2 (6 points, physique-chimie)** — d'un côté le saut sans parachute de Luke Aikins (7 620 m), de l'autre le ballon-sonde qui l'a précédé. Partie A : ascension du ballon (poids, poussée d'Archimède, frottement quadratique, seconde loi de Newton, vitesse limite). Partie B : chute de Luke (chute libre, équation horaire, lectures graphiques).
- **Exercice 3 (4 points, mathématiques)** — **quatre questions au choix parmi six**, indépendantes, 1 point chacune : nombre dérivé et tangente, sens de variation d'une primitive, équation différentielle du premier ordre, dérivée et variations, logarithme décimal. C'est la question stratégique de l'épreuve : choisir tôt les quatre questions que l'on sait traiter et l'indiquer clairement sur la copie.
- **Exercice 4 (6 points, physique-chimie, au choix)** — A : l'éthylotest et l'éthylomètre (oxydoréduction, quantités de matière, pile à combustible, taux d'alcoolémie) ; B : l'adrénaline (groupes caractéristiques, chiralité, couple acide-base, constante d'acidité, dose d'un auto-injecteur). Les deux options sont corrigées.

**Notions mobilisées** : cinétique chimique (demi-réaction, vitesse volumique de disparition), mécanique du point (bilan de forces, seconde loi de Newton, mouvement de chute verticale, vitesse limite), équations différentielles $y' = ay + b$, dérivée de $u\,\mathrm{e}^{v}$, logarithme décimal, oxydoréduction (demi-équations, équation bilan, pile), stéréochimie (carbone asymétrique, R/S, énantiomères), couples acide-base et $K_A/pK_a$.

**Difficulté et gestion du temps** : trois heures pour quatre exercices, dont les deux à choix (Exercice 3 et Exercice 4) doivent être sélectionnés dans les premières minutes. L'exercice 1 est court et très guidé (le modèle $C(t)$ est donné) ; l'exercice 2 partie A est un classique de mécanique ; l'exercice 3 rapporte 4 points en peu de temps si l'on choisit bien. **Questions abordables à ne pas laisser passer** : Ex1 Q2, Q5, Q7 (applications directes), Ex2 Q1, Q3, Q5, Q6, Ex3 Q3, Q4, Q5, Q6, Ex4-A Q2, Q7 et Ex4-B Q7, Q9, Q10.

## Exercice 1 — Le carbure de silicium SiC (physique-chimie et mathématiques)

Cet exercice enchaîne la cinétique chimique (Q1 à Q4, appuyée sur un graphe de concentration) et son modèle mathématique $C(t) = 0{,}30\,\mathrm{e}^{-0{,}035\,t}$ (Q5 à Q7). **Rappel de cours** : le temps de demi-réaction $t_{1/2}$ est la date à laquelle l'avancement atteint la moitié de sa valeur finale. Pour une réaction d'ordre 1, $t_{1/2} = \ln 2 / k$. La vitesse volumique de disparition d'un réactif vaut $v = -\dfrac{d[\text{réactif}]}{dt}$, c'est-à-dire l'opposé du coefficient directeur de la tangente à la courbe de concentration.

### Q1
> [!INDICATION]
> Relire la définition de $t_{1/2}$ : c'est une lecture sur le graphe, à une ordonnée précise que l'on calcule d'abord.

> [!INDICATION]
> L'ordonnée à l'origine du graphe donne $C(0)$ ; on cherche l'abscisse du point de la courbe d'ordonnée $C(0)/2$.

#### Solution
La transformation est totale et le volume constant. À mi-réaction, la moitié du MTS initial a donc disparu. On cherche $t$ tel que $C(t) = C(0)/2$.

La concentration initiale se lit sur le graphe à $t = 0$ : $C(0) = 0{,}30$ mol·L⁻¹. On cherche donc la date à laquelle $C = 0{,}15$ mol·L⁻¹.

La lecture graphique — abscisse du point de la courbe d'ordonnée 0,15 mol·L⁻¹ — donne :

$$\boxed{t_{1/2} \approx 20\ \text{min}}$$

Cohérence avec le modèle introduit à la question 5 : $0{,}30\,\mathrm{e}^{-0{,}035\,t_{1/2}} = 0{,}15$ donne $t_{1/2} = \ln 2 / 0{,}035 \approx 19{,}8$ min, soit 20 min à la minute près.

> [!METHODE]
> À volume constant, on lit le temps de demi-réaction à l'ordonnée $\bigl(C(0)+C_{\mathrm{finale}}\bigr)/2$. Elle se réduit à $C(0)/2$ lorsque le réactif suivi est entièrement consommé.

### Q2
> [!INDICATION]
> La formule est donnée : isoler $k$. L'unité se lit sur la formule ou sur l'homogénéité (un logarithme est sans dimension).

#### Solution
Avec $t_{1/2} = \ln 2 / k$ :

$$k = \frac{\ln 2}{t_{1/2}} \approx \frac{0{,}693}{20}\ \text{min}^{-1}$$

$$\boxed{k \approx 3{,}5 \times 10^{-2}\ \text{min}^{-1}}$$

Dans la relation donnée, $\ln 2$ est sans dimension. L'unité de $k$ est donc l'inverse de celle du temps, ici le $\text{min}^{-1}$ puisque les temps du sujet sont exprimés en minutes. Cette valeur est cohérente avec le coefficient $0{,}035$ du modèle exponentiel de la question 5.

> [!PIEGE]
> L'unité attendue est $\text{min}^{-1}$ et non $\text{s}^{-1}$ : les temps du sujet (graphe, modèle) sont en minutes.

### Q3
> [!INDICATION]
> La vitesse de disparition est l'opposé de la pente de la tangente : tracer (ou lire) la tangente à la courbe en $t = 10$ min.

> [!INDICATION]
> Vérifier l'ordre de grandeur avec le modèle de la question 5 : $v = -C'$ se calcule en une ligne.

#### Solution
La vitesse de disparition du MTS à la date $t$ est l'opposé du coefficient directeur de la tangente à la courbe $C(t)$ en $t$ : $v(t) = -\dfrac{dC}{dt}$.

On trace la tangente au point d'abscisse $10$ min sur le graphe de la page 2. Sur cette droite, on lit par exemple les points de coordonnées approchées $(2\,;\,0{,}27)$ et $(29\,;\,0{,}07)$, en minutes et en mol·L⁻¹. On obtient

$$v(10) \approx -\frac{0{,}07-0{,}27}{29-2} \approx 7{,}4 \times 10^{-3}\ \text{mol}\cdot\text{L}^{-1}\cdot\text{min}^{-1}.$$

La valeur est confirmée par le modèle de la question 5, $v(10) = -C'(10) = 1{,}05 \times 10^{-2} \times \mathrm{e}^{-0{,}35}$ :

$$v(10) \approx 7{,}4 \times 10^{-3}\ \text{mol}\cdot\text{L}^{-1}\cdot\text{min}^{-1}$$

> [!METHODE]
> Pour calculer une pente, choisir deux points éloignés sur la tangente. Pour une vitesse de disparition, prendre l'opposé de cette pente.

### Q4
> [!INDICATION]
> Comparer les vitesses aux trois dates disponibles en utilisant aussi la question 3. Comment évolue la concentration sur la même durée ?

#### Solution
La vitesse de disparition passe de $1{,}0 \times 10^{-2}$ mol·L⁻¹·min⁻¹ à $t = 1$ min à $3{,}5 \times 10^{-3}$ mol·L⁻¹·min⁻¹ à $t = 30$ min, pendant que la concentration en MTS diminue.

**Conclusion** : la vitesse de disparition du MTS diminue au cours du temps, comme la concentration du réactif. La vitesse de la transformation est d'autant plus grande que la concentration en MTS est élevée.

### Q5
> [!INDICATION]
> Dérivée d'une fonction de la forme $a\,\mathrm{e}^{bt}$ : $a\,b\,\mathrm{e}^{bt}$. Ici $a = 0{,}30$ et $b = -0{,}035$.

#### Solution
$C$ est de la forme $C(t) = a\,\mathrm{e}^{bt}$ avec $a = 0{,}30$ et $b = -0{,}035$ ; sa dérivée vaut $C'(t) = a\,b\,\mathrm{e}^{bt}$ :

$$C'(t) = 0{,}30 \times (-0{,}035)\,\mathrm{e}^{-0{,}035\,t}$$

$$\boxed{C'(t) = -1{,}05 \times 10^{-2}\,\mathrm{e}^{-0{,}035\,t}}$$

pour $t$ appartenant à $[0\,;\,50]$. Le signe négatif est cohérent avec la décroissance de la concentration.

### Q6
> [!INDICATION]
> Dériver la fonction $v = -C'$ et étudier le signe de $v'$ sur $[0\,;\,50]$.

> [!INDICATION]
> Une exponentielle est toujours positive : le signe de la dérivée est celui du coefficient qui la multiplie.

#### Solution
La vitesse de disparition du MTS est $v(t) = -C'(t) = 1{,}05 \times 10^{-2}\,\mathrm{e}^{-0{,}035\,t}$. Pour étudier son sens de variation, on dérive :

$$v'(t) = -C''(t) = -3{,}675 \times 10^{-4}\,\mathrm{e}^{-0{,}035\,t}$$

Comme $\mathrm{e}^{-0{,}035\,t} > 0$ pour tout $t$, on a $v'(t) < 0$ sur $[0\,;\,50]$ : **la vitesse de disparition du MTS est strictement décroissante au cours du temps**.

Comme à la question 4, la vitesse diminue quand la concentration en MTS baisse. Le modèle confirme ainsi le sens de variation observé.

> [!PIEGE]
> Ne pas conclure « la vitesse est croissante car $C''(t) > 0$ » : $C''$ est la dérivée de $C'$, pas celle de la vitesse. La vitesse est $-C'$, sa dérivée est $-C''$, qui est négative.

### Q7
> [!INDICATION]
> Traduire « il ne reste que 10 % » par une équation en $C(t)$, puis isoler $t$ : la décroissance exponentielle s'inverse par le logarithme.

#### Solution
Il reste 10 % de la concentration initiale lorsque $C(t) = 0{,}10 \times C(0) = 0{,}030$ mol·L⁻¹ :

$$0{,}30\,\mathrm{e}^{-0{,}035\,t} = 0{,}030$$

$$\mathrm{e}^{-0{,}035\,t} = 0{,}1$$

$$-0{,}035\,t = \ln 0{,}1 = -\ln 10$$

$$t = \frac{\ln 10}{0{,}035} \approx 65{,}8\ \text{min}$$

$$\boxed{t = \frac{\ln 10}{0{,}035}\ \text{min} \approx 66\ \text{min}}$$

Sur $[0\,;\,50]$, la concentration décroît et $C(50)/C(0) = \mathrm{e}^{-1{,}75} \approx 0{,}174$. **Le seuil n'est donc pas atteint sur l'intervalle de l'énoncé.** Si l'on prolonge le modèle, la proportion restante est au plus égale à 10 % à partir de l'instant calculé, soit environ 66 min.

> [!METHODE]
> Toute recherche de date dans une décroissance exponentielle suit le même chemin : écrire l'équation, isoler l'exponentielle, passer au logarithme. C'est le même calcul que pour un temps de demi-réaction (10 % au lieu de 50 %).

## Exercice 2 — « L'incroyable saut sans parachute de Lucky Luke » (physique-chimie)

**Rappel de cours** : la seconde loi de Newton, dans un référentiel galiléen, s'écrit $\sum \vec{F}_{ext} = m\,\dfrac{d\vec{v}}{dt}$. La poussée d'Archimède exercée par l'air sur un corps de volume $V$ a pour norme $F_A = \rho_{air}\,V\,g$, dirigée vers le haut ; le frottement fluide modélisé ici, $f = K v^2$, s'oppose toujours au mouvement. Dans ce mouvement rectiligne, un **régime permanent** (vitesse constante) correspond à une accélération nulle : les forces se compensent.

**Partie A — Étude de l'ascension d'un ballon-sonde météorologique**

### Q1
> [!INDICATION]
> Additionner les quatre masses du tableau, puis appliquer $P = m\,g$.

#### Solution
La masse du système (ballon, parachute, réflecteur, nacelle et antenne) est :

$$m = 1{,}53 + 3{,}80 + 0{,}22 + 0{,}15 = 5{,}70\ \text{kg}$$

Le poids a pour norme $P = m\,g$ :

$$P = 5{,}70 \times 9{,}81 \approx 55{,}9\ \text{N}$$

$$\boxed{P \approx 56\ \text{N}}$$

### Q2
> [!INDICATION]
> Partir du mouvement (ascendant, accéléré) et remonter au signe de la résultante, puis à la longueur relative des vecteurs forces.

> [!INDICATION]
> Ne pas oublier le sens du frottement : il s'oppose au mouvement, donc il pointe vers le bas lors de l'ascension.

#### Solution
Au décollage, le mouvement est vertical ascendant et accéléré. La seconde loi de Newton impose alors que la résultante $\vec{F}_A + \vec{P} + \vec{f}$ soit verticale, orientée vers le haut, donc que $F_A > P + f$ ; le frottement de l'air, opposé au mouvement, est orienté vers le bas, tout comme le poids.

C'est la **situation C**. La situation A omet le poids. Dans la situation B, la somme des deux forces dirigées vers le bas l'emporte sur la poussée d'Archimède.

> [!METHODE]
> Pour un mouvement rectiligne accéléré, la résultante des forces est dans le sens du mouvement. Ici, il faut comparer la longueur de la flèche de poussée à la somme des longueurs des deux flèches vers le bas.

### Q3
> [!INDICATION]
> Appliquer $F_A = \rho_{air} \cdot V \cdot g$ avec $V = 9{,}0$ m³, puis comparer à la valeur du poids trouvée en Q1.

#### Solution
Avec $V = 9{,}0$ m³ :

$$
\begin{aligned}
F_A &= \rho_{air} \cdot V \cdot g \\
    &= 1{,}22 \times 9{,}0 \times 9{,}81\ \text{N} \\
    &\approx 107{,}7\ \text{N}
\end{aligned}
$$

$$\boxed{F_A \approx 108\ \text{N}}$$

Comparaison : $F_A \approx 108\ \text{N} > P \approx 56\ \text{N}$. La poussée d'Archimède est environ le double du poids. Au départ, $v = 0$ et le frottement est nul. La résultante est donc dirigée vers le haut, ce qui explique le décollage.

### Q4
> [!INDICATION]
> Écrire la seconde loi de Newton avec les trois forces, puis projeter sur l'axe $(Oz)$ ascendant en repérant le sens de chaque projection.

#### Solution
Le système est soumis à son poids $\vec{P}$ (vers le bas), à la poussée d'Archimède $\vec{F}_A$ (vers le haut) et au frottement $\vec{f}$ (vers le bas, mouvement ascendant). La seconde loi de Newton, dans le référentiel terrestre galiléen, s'écrit :

$$\vec{F}_A + \vec{P} + \vec{f} = m\,\vec{a}$$

En projection sur l'axe $(Oz)$ ascendant, avec $P = mg$ et $f = K v^2$ :

$$F_A - mg - f = m\,a_z$$

En divisant par $m$ :

$$\boxed{a_z = -g + \frac{1}{m}\,(F_A - f)}$$

On retrouve la forme demandée par l'énoncé.

> [!PIEGE]
> Le poids apparaît déjà via le produit $m\,g$ : après division par $m$, c'est le terme $-g$ tout seul. Diviser par $m$ deux fois (oublier que $P = mg$ contient déjà $m$) est l'erreur classique de ce type de démonstration.

### Q5
> [!INDICATION]
> Relier « vitesse constante » et accélération : quelle est la définition de l'accélération ?

#### Solution
En régime permanent, le système se déplace verticalement vers le haut à vitesse constante : son vecteur vitesse ne varie plus, donc son accélération, définie comme la dérivée du vecteur vitesse par rapport au temps, est nulle :

$$\vec{a} = \frac{d\vec{v}}{dt} = \vec{0}$$

### Q6
> [!INDICATION]
> Écrire $a_z = 0$ dans l'expression de la Q4 pour trouver le frottement à la vitesse limite, puis inverser $f = K v^2$.

#### Solution
Avec $a_z = 0$, l'expression de la question 4 donne :

$$
\begin{aligned}
f_{\lim} &= F_A - m\,g \\
         &= (107{,}7138 - 55{,}917)\ \text{N} \\
         &= 51{,}7968\ \text{N}
\end{aligned}
$$

Or $f = K v^2$, d'où :

$$
\begin{aligned}
v_{\lim} &= \sqrt{\frac{F_A - m\,g}{K}} \\
         &= \sqrt{\frac{51{,}7968}{0{,}31}}\ \text{m}\cdot\text{s}^{-1} \\
         &\approx 12{,}926\ \text{m}\cdot\text{s}^{-1}
\end{aligned}
$$

$$\boxed{v_{\lim} \approx 13\ \text{m}\cdot\text{s}^{-1} \approx 47\ \text{km}\cdot\text{h}^{-1}}$$

> [!METHODE]
> Vitesse limite par le calcul : écrire l'annulation de l'accélération (forces se compensent), en déduire la force de frottement à l'équilibre, puis inverser la loi de frottement. C'est la version analytique de la lecture du palier sur un graphe de vitesse.

**Partie B — Étude du mouvement de Luke Aikins**

### Q7
> [!INDICATION]
> « Chute libre » : une seule force dans le bilan. Écrire la seconde loi de Newton avec ce bilan réduit.

#### Solution
En chute libre, la seule force extérieure est le poids $\vec{P}$. La seconde loi de Newton appliquée au système {Luke Aikins}, de masse $m$, dans le référentiel terrestre galiléen, se réduit à :

$$\boxed{\vec{P} = m\,\frac{d\vec{v}}{dt}}$$

### Q8
> [!INDICATION]
> Projeter sur $(Oz)$, orienté vers le bas : le poids a une composante positive. Puis intégrer en tenant compte de la condition initiale $v_z(0) = 0$.

#### Solution
On choisit l'axe $(Oz)$ vertical orienté vers le bas, origine au point de départ. En projection sur cet axe, la relation de la question 7 donne :

$$m\,\frac{dv_z}{dt} = m\,g$$

soit $\dfrac{dv_z}{dt} = g$. En intégrant : $v_z(t) = g\,t + C$ où $C$ est une constante. À $t = 0$ s, la vitesse est nulle ($v_z(0) = 0$), donc $C = 0$ :

$$\boxed{v_z = g \cdot t}$$

### Q9
> [!INDICATION]
> Tracer la droite $v = g\,t$ sur le graphique. Jusqu'à quel instant la courbe reste-t-elle proche de cette droite ?

> [!INDICATION]
> L'écart qui apparaît ensuite traduit l'effet du frottement, qui croît comme le carré de la vitesse.

#### Solution
Le modèle de la chute libre est valable tant que la courbe $v(t)$ se confond avec la droite $v = g\,t$ (tangente à l'origine, de pente $g = 9{,}81$ m·s⁻²) : l'écart qui apparaît ensuite traduit la croissance du frottement de l'air, qui finit par limiter la vitesse.

À 2 s, on lit environ 19 m·s⁻¹ sur le graphe de la page 7, pour $gt \approx 19{,}6$ m·s⁻¹. À 3 s, on lit environ 27 m·s⁻¹, pour 29,4 m·s⁻¹ en chute libre. À 5 s, l'écart est net, avec environ 39 m·s⁻¹ au lieu de 49 m·s⁻¹.

**Le modèle de chute libre convient donc pendant environ les deux premières secondes**, à la précision de la lecture graphique. Ensuite, le frottement de l'air n'est plus négligeable devant le poids.

> [!JURY]
> Une question d'interprétation de modèle attend une phrase de conclusion explicite : dire quand le modèle est valable, pourquoi il cesse de l'être (le frottement n'est plus négligeable devant le poids) et en quelles grandeurs cela se traduit sur le graphe.

### Q10
> [!INDICATION]
> Le régime permanent est le palier final de la courbe : lire son ordonnée, puis convertir 200 km·h⁻¹ en m·s⁻¹ pour comparer.

#### Solution
En régime permanent, la courbe $v(t)$ présente un palier dont l'ordonnée se lit directement sur le graphe :

$$v_{\lim} \approx 53{,}5\ \text{m}\cdot\text{s}^{-1}$$

La valeur annoncée vaut, convertie en unités SI :

$$200\ \text{km}\cdot\text{h}^{-1} = \frac{200}{3{,}6}\ \text{m}\cdot\text{s}^{-1} \approx 55{,}6\ \text{m}\cdot\text{s}^{-1}$$

Le palier correspond à environ $53{,}5 \times 3{,}6 \approx 193$ km·h⁻¹, soit environ 4 % de moins que la valeur annoncée. La vitesse limite est donc bien de l'ordre de 200 km·h⁻¹.

> [!PIEGE]
> Toujours convertir avant de comparer : 200 km·h⁻¹ ne vaut pas 200 m·s⁻¹ ; le facteur est 3,6 (diviser pour passer des km·h⁻¹ aux m·s⁻¹).

## Exercice 3 — Quatre questions au choix parmi six (mathématiques)

Le candidat choisit quatre questions parmi les six et les indique clairement en début d'exercice ; seules ces quatre sont évaluées, chacune sur 1 point. Le corrigé traite les six, dans l'ordre du sujet. **Rappel de cours** : le nombre dérivé $h'(a)$ est le coefficient directeur de la tangente à la courbe en $a$ ; une primitive $H$ de $h$ vérifie $H' = h$, donc son sens de variation se lit sur le signe de $h$.

Pour $a \ne 0$, les solutions de $y' = ay + b$ sont $y(x) = C\,\mathrm{e}^{ax} - b/a$.

La dérivée de $u\,\mathrm{e}^{v}$ est $(u' + u\,v')\,\mathrm{e}^{v}$ ; le logarithme décimal vérifie $\mathrm{Log}(10^{n}) = n$.

### Q1
> [!INDICATION]
> a) Le coefficient directeur se calcule avec les deux points, puis l'ordonnée à l'origine avec l'un d'eux. b) Se souvenir de ce que représente la droite T pour la courbe. c) Chaque intersection s'obtient en annulant une coordonnée.

#### Solution
**a)** Les points $A(-3\,;\,-2)$ et $B(-2\,;\,-4)$ appartiennent à $T$. Le coefficient directeur de $T$ est :

$$
\begin{aligned}
a &= \frac{y_B - y_A}{x_B - x_A} \\
  &= \frac{-4 - (-2)}{-2 - (-3)} \\
  &= \frac{-2}{1} \\
  &= -2
\end{aligned}
$$

L'équation réduite est $y = -2x + p$ ; avec $B(-2\,;\,-4)$ : $-4 = 4 + p$, donc $p = -8$ :

$$\boxed{T : y = -2x - 8}$$

**b)** La droite $T$ est la tangente à la courbe $c_h$ au point d'abscisse $-2$ ; or le nombre dérivé $h'(-2)$ est par définition le coefficient directeur de cette tangente :

$$\boxed{h'(-2) = -2}$$

**c)** Intersection avec l'axe des abscisses : $y = 0$ donne $-2x - 8 = 0$, soit $x = -4$, d'où le point $(-4\,;\,0)$.

Intersection avec l'axe des ordonnées : $x = 0$ donne $y = -8$, d'où le point $(0\,;\,-8)$.

> [!METHODE]
> Équation réduite d'une droite par deux points : coefficient directeur avec la formule du taux de variation, puis ordonnée à l'origine en reportant un point. Les intersections avec les axes sont les points où l'autre coordonnée s'annule.

### Q2
> [!INDICATION]
> Une primitive de $h$ a pour dérivée $h$ : le sens de variation de $H$ se lit sur le **signe** de $h$, donc sur la position de $c_h$ par rapport à l'axe des abscisses.

#### Solution
$H$ est une primitive de $h$ sur $[-5\,;\,5]$, donc $H' = h$. Sur le graphique de la page 8, la courbe $c_h$ coupe l'axe des abscisses uniquement en $(2\,;\,0)$.

- Sur $[-5\,;\,2[$, la courbe est sous l'axe, donc $h < 0$. Ainsi, **$H$ est strictement décroissante sur $[-5\,;\,2]$**.
- Sur $]2\,;\,5]$, la courbe est au-dessus de l'axe, donc $h > 0$. Ainsi, **$H$ est strictement croissante sur $[2\,;\,5]$**.

$H$ atteint son minimum en $x = 2$.

> [!METHODE]
> « Primitive » et « sens de variation » dans la même question : penser immédiatement au lien dérivé-primitive ($H' = h$) et non chercher à calculer $H$, qui n'est pas déterminée par le graphique.

### Q3
> [!INDICATION]
> Identifier les coefficients de $y' = ay+b$, puis utiliser la formule du rappel de cours pour $a\ne 0$. Quelle constante reste à déterminer grâce à la condition initiale ?

#### Solution
L'équation $y' = -0{,}04\,y + 0{,}8$ est une équation différentielle du premier ordre à second membre constant. Les solutions sur $[0\,;\,+\infty[$ sont les fonctions :

$$f(x) = C\,\mathrm{e}^{-0{,}04\,x} + \frac{0{,}8}{0{,}04} = C\,\mathrm{e}^{-0{,}04\,x} + 20$$

où $C$ est une constante réelle. La condition initiale $f(0) = 100$ donne $C + 20 = 100$, soit $C = 80$ :

$$\boxed{f(x) = 80\,\mathrm{e}^{-0{,}04\,x} + 20}$$

> [!PIEGE]
> La condition $f(0)=100$ fixe le coefficient de l'exponentielle. Pour vérifier l'équation différentielle, il faut contrôler l'égalité pour tout $x$ de l'intervalle. Ici, $f'(x) = -0{,}04 \times 80\,\mathrm{e}^{-0{,}04x} = -0{,}04\,f(x) + 0{,}8$.

### Q4
> [!INDICATION]
> a) Dériver un produit : $f = u \times v$ avec $u = x + 1$ et $v = \mathrm{e}^{-x}$, en n'oubliant pas que la dérivée de $\mathrm{e}^{-x}$ est $-\mathrm{e}^{-x}$.
>
> b) Quel facteur de la dérivée peut changer de signe ?

#### Solution
**a)** $f(x) = (x + 1)\,\mathrm{e}^{-x}$ s'écrit $f = u \times v$ avec $u(x) = x + 1$, $v(x) = \mathrm{e}^{-x}$, $u'(x) = 1$ et $v'(x) = -\mathrm{e}^{-x}$. D'où :

$$f'(x) = 1 \times \mathrm{e}^{-x} + (x+1) \times \left(-\mathrm{e}^{-x}\right)$$

$$f'(x) = \mathrm{e}^{-x} - (x+1)\,\mathrm{e}^{-x} = -x\,\mathrm{e}^{-x}$$

$$\boxed{f'(x) = -x\,\mathrm{e}^{-x}\ \text{pour tout } x \text{ réel}}$$

**b)** La fonction exponentielle étant strictement positive, $f'(x)$ a le signe de $-x$ :

- $f'(x) \geq 0$ pour $x \leq 0$ : $f$ est **croissante sur $]-\infty\,;\,0]$** ;
- $f'(x) \leq 0$ pour $x \geq 0$ : $f$ est **décroissante sur $[0\,;\,+\infty[$**.

$f$ admet donc un maximum en $0$, valant $f(0) = 1$.

> [!METHODE]
> Signe d'un produit avec exponentielle : l'exponentielle ne s'annule jamais et reste positive, elle ne porte donc aucune information de signe — le signe de $f'$ est celui du facteur restant.

### Q5
> [!INDICATION]
> a) Calculer le rapport $I/I_0$ : dans un quotient de puissances de dix, on soustrait les exposants. b) Isoler le logarithme, puis utiliser la fonction réciproque : $\mathrm{Log}(x) = y$ équivaut à $x = 10^{y}$.

#### Solution
**a)** Avec $I = 10^{-5}$ W·m⁻² et $I_0 = 10^{-12}$ W·m⁻² :

$$
\begin{aligned}
L &= 10\,\mathrm{Log}\!\left(\frac{10^{-5}}{10^{-12}}\right) \\
  &= 10\,\mathrm{Log}\!\left(10^{7}\right) \\
  &= 10 \times 7
\end{aligned}
$$

$$\boxed{L = 70\ \text{dB}}$$

**b)** Avec $L = 130$ dB :

$$
\begin{aligned}
10\,\mathrm{Log}\!\left(\frac{I}{I_0}\right) &= 130 \\
\mathrm{Log}\!\left(\frac{I}{I_0}\right) &= 13
\end{aligned}
$$

$$
\begin{aligned}
\frac{I}{I_0} &= 10^{13} \\
I &= 10^{-12} \times 10^{13}\ \text{W}\cdot\text{m}^{-2}
\end{aligned}
$$

$$\boxed{I = 10\ \text{W}\cdot\text{m}^{-2}}$$

### Q6
> [!INDICATION]
> Écrire les deux relations ($L'$ et $L$) avec la formule donnée, utiliser $L' = L - 10$, puis comparer les arguments des logarithmes avec la règle $\mathrm{Log}(10^{-1}) = -1$.

#### Solution
Par définition, $L' = 10\,\mathrm{Log}\!\left(\dfrac{I'}{I_0}\right)$ et $L' = L - 10$ :

$$10\,\mathrm{Log}\!\left(\frac{I'}{I_0}\right) = 10\,\mathrm{Log}\!\left(\frac{I}{I_0}\right) - 10$$

En divisant par 10 :

$$\mathrm{Log}\!\left(\frac{I'}{I_0}\right) = \mathrm{Log}\!\left(\frac{I}{I_0}\right) - 1$$

Comme $\mathrm{Log}(10^{-1}) = -1$, on a $\mathrm{Log}\!\left(\dfrac{I'}{I_0}\right) = \mathrm{Log}\!\left(10^{-1} \times \dfrac{I}{I_0}\right)$, et la fonction Log étant strictement croissante donc injective :

$$\frac{I'}{I_0} = 10^{-1} \times \frac{I}{I_0}$$

$$\boxed{I' = \frac{I}{10}}$$

Diminuer le niveau sonore de 10 dB revient à diviser l'intensité sonore par 10.

> [!METHODE]
> « Baisser de 10 dB » divise l'intensité par 10, « baisser de 20 dB » par 100 : règle à retenir, et à savoir redémontrer avec le logarithme décimal comme ci-dessus.

## Exercice 4 — A : L'éthylotest (physique-chimie)

**Rappel de cours** : une demi-équation électronique s'équilibre en respectant les éléments, puis les charges, avec les ions $\mathrm{H^+}$ et l'eau en milieu acide ; l'oxydation est une perte d'électrons (écrite vers la droite : réducteur → oxydant), la réduction un gain. Pour l'équation bilan, on multiplie les demi-équations pour que le nombre d'électrons cédés égale le nombre d'électrons captés, puis on additionne et on simplifie. Dans une **pile**, l'anode est le siège de l'oxydation et constitue la borne négative, la cathode le siège de la réduction et la borne positive ; les électrons vont de l'anode à la cathode dans le circuit extérieur, le courant dans l'autre sens.

### Partie A — L'éthylotest à usage unique

### Q1
> [!INDICATION]
> Écrire d'abord chaque demi-équation dans le bon sens (perte d'électrons pour l'éthanol, gain pour le dichromate), en équilibrant O avec l'eau et H avec les ions $\mathrm{H^+}$.

> [!INDICATION]
> Compter les électrons de chaque demi-équation (4 et 6) et chercher le plus petit commun multiple pour les faire disparaître à l'addition.

#### Solution
**Oxydation de l'éthanol** (couple $\mathrm{CH_3COOH}/\mathrm{CH_3CH_2OH}$) : l'éthanol perd des électrons ; on équilibre les atomes d'oxygène avec l'eau puis les hydrogènes avec les ions $\mathrm{H^+}$ :

$$\mathrm{CH_3CH_2OH + H_2O \rightarrow CH_3COOH + 4\,H^+ + 4\,e^-}$$

**Réduction des ions dichromate** (couple $\mathrm{Cr_2O_7^{2-}}/\mathrm{Cr^{3+}}$) :

$$\mathrm{Cr_2O_7^{2-} + 14\,H^+ + 6\,e^- \rightarrow 2\,Cr^{3+} + 7\,H_2O}$$

**Équation bilan** : les électrons doivent s'éliminer, donc on multiplie l'oxydation par 3 (12 e⁻) et la réduction par 2 (12 e⁻), puis on additionne ; les espèces présentes des deux côtés ($12\,\mathrm{H^+}$ et $3\,\mathrm{H_2O}$) se simplifient :

$$\mathrm{3\,CH_3CH_2OH + 2\,Cr_2O_7^{2-} + 16\,H^+ \rightarrow 3\,CH_3COOH + 4\,Cr^{3+} + 11\,H_2O}$$

On retrouve l'équation $R$ donnée dans l'énoncé — ce contrôle a posteriori est la meilleure vérification des demi-équations.

> [!METHODE]
> Équilibrer chaque demi-équation, puis chercher le plus petit multiple commun des nombres d'électrons. Diviser ce multiple par le nombre d'électrons de chaque demi-équation pour obtenir son facteur multiplicatif. Ici, $12/4=3$ et $12/6=2$. Après addition et simplification, vérifier les charges des deux côtés.

### Q2
> [!INDICATION]
> Application directe de $n = m/M$, avec la masse convertie en grammes.

#### Solution
La quantité de matière de dichromate de potassium correspondant à $m = 0{,}425$ mg $= 0{,}425 \times 10^{-3}$ g est :

$$n = \frac{m}{M\!\left(\mathrm{K_2Cr_2O_7}\right)} = \frac{0{,}425 \times 10^{-3}}{294{,}2}$$

$$\boxed{n \approx 1{,}44 \times 10^{-6}\ \text{mol}}$$

### Q3
> [!INDICATION]
> Passer de la quantité de dichromate à celle d'éthanol avec les coefficients de l'équation $R$ (3 et 2), puis revenir à une masse avec $m = n \times M$.

#### Solution
D'après les coefficients stœchiométriques de l'équation $R$, il faut 3 mol d'éthanol pour 2 mol de dichromate :

$$
\begin{aligned}
n(\mathrm{CH_3CH_2OH}) &= \frac{3}{2}\,n(\mathrm{K_2Cr_2O_7}) \\
&= \frac{3}{2} \times \frac{0{,}425 \times 10^{-3}}{294{,}2}\ \text{mol} \\
&\approx 2{,}17 \times 10^{-6}\ \text{mol}
\end{aligned}
$$

En conservant la valeur non arrondie, on obtient la masse d'éthanol correspondante.

$$
\begin{aligned}
m &= n(\mathrm{CH_3CH_2OH}) \times M(\mathrm{CH_3CH_2OH}) \\
  &= \frac{3}{2} \times \frac{0{,}425 \times 10^{-3}}{294{,}2} \times 46{,}0\ \text{g} \\
  &\approx 9{,}97 \times 10^{-5}\ \text{g}
\end{aligned}
$$

$$\boxed{m \approx 0{,}10\ \text{mg}}$$

On retrouve la valeur annoncée en introduction : 0,1 mg d'éthanol par litre d'air expiré, cohérente avec le volume du sachet de 1,0 L.

> [!JURY]
> Une comparaison demandée (« retrouver la masse… ») attend une phrase de conclusion qui rattache le calcul à la donnée de l'énoncé, pas seulement le résultat numérique.

### Partie B — L'éthylomètre électronique

### Q4
> [!INDICATION]
> Repérer les espèces qui entrent et sortent à droite du schéma. Dans quel sens faut-il lire la demi-équation correspondante et de quel côté se trouvent alors les électrons ?

#### Solution
Par définition, la **cathode** est l'électrode où se produit une **réduction** (captation d'électrons). Les deux demi-équations du sujet sont écrites dans le sens de la réduction. Le schéma indique le sens réel des transformations.

À droite, le dioxygène entre et de l'eau sort. La demi-équation est donc $\mathrm{O_2 + 4\,H^+ + 4\,e^- \rightarrow 2\,H_2O}$. Le dioxygène capte des électrons à **l'électrode de droite, qui est la cathode**.

### Q5
> [!INDICATION]
> a) Repérer l'électrode qui libère des électrons. b) Suivre ces électrons dans le circuit extérieur et en déduire le sens du courant. c) Nommer chaque électrode d'après la transformation qui s'y produit.

#### Solution
Sur l'annexe de la page 15, on repère les électrodes et on place les deux flèches sur le circuit extérieur C.

```text
               électrons →
Anode (−) ───────── C ───────── Cathode (+)
   Pt           ← courant           Pt
éthanol                         dioxygène
```

**a) Polarité** : à l'anode a lieu l'oxydation (l'éthanol est oxydé en $\mathrm{CO_2}$) et à la cathode la réduction (le dioxygène est réduit). Dans une pile qui débite, l'anode est la borne négative et la cathode la borne positive : l'électrode du compartiment d'éthanol (gauche) porte le signe « − », celle du compartiment du dioxygène (droite) le signe « + ».

**b) Sens de circulation** : dans le circuit extérieur « C », les **électrons** partent de la borne négative (anode, à gauche) vers la borne positive (cathode, à droite) ; le **courant** électrique conventionnel circule dans le sens opposé, de la cathode vers l'anode à l'extérieur de la pile.

**c) Noms des électrodes** : électrode de gauche = **anode** (oxydation de l'éthanol) ; électrode de droite = **cathode** (réduction du dioxygène). Les deux sont en platine.

> [!PIEGE]
> Dans les fils du circuit extérieur, les électrons se déplacent dans le sens opposé au courant conventionnel. Vérifier que les deux flèches sont de sens contraires.

### Q6
> [!INDICATION]
> Renverser la demi-équation du couple $\mathrm{CO_2}/\mathrm{CH_3CH_2OH}$ (oxydation), multiplier celle du dioxygène par 3, puis additionner en simplifiant $\mathrm{H^+}$, électrons et eau.

#### Solution
**Oxydation de l'éthanol** (demi-équation du couple $\mathrm{CO_2}/\mathrm{CH_3CH_2OH}$ écrite dans le sens oxydation, c'est-à-dire renversée) :

$$\mathrm{CH_3CH_2OH + 3\,H_2O \rightarrow 2\,CO_2 + 12\,H^+ + 12\,e^-}$$

**Réduction du dioxygène** (demi-équation fournie multipliée par 3 pour échanger 12 électrons) :

$$\mathrm{3\,O_2 + 12\,H^+ + 12\,e^- \rightarrow 6\,H_2O}$$

En additionnant et en simplifiant ($12\,\mathrm{H^+}$, $12\,\mathrm{e^-}$, puis $3\,\mathrm{H_2O}$ de part et d'autre) :

$$\boxed{\mathrm{CH_3CH_2OH + 3\,O_2 \rightarrow 2\,CO_2 + 3\,H_2O}}$$

On reconnaît l'équation de la combustion de l'éthanol : la pile à combustible réalise électriquement cette oxydation totale.

### Partie C — Étude de cas

### Q7
> [!INDICATION]
> Substituer les quatre valeurs dans la formule donnée, en gardant les unités de l'énoncé (le résultat sort directement en g·L⁻¹).

#### Solution
Avec $V = 25$ cL, $\rho = 5{,}1$, $K = 0{,}7$ et $m = 80$ kg :

$$
\begin{aligned}
T &= \frac{V \cdot \rho \cdot 8 \times 10^{-2}}{K \cdot m} \\
  &= \frac{25 \times 5{,}1 \times 8 \times 10^{-2}}{0{,}7 \times 80}\ \text{g}\cdot\text{L}^{-1} \\
  &= \frac{10{,}2}{56}\ \text{g}\cdot\text{L}^{-1}
\end{aligned}
$$

$$\boxed{T \approx 0{,}18\ \text{g d'éthanol par litre de sang}}$$

Ce taux calculé d'après les déclarations du conducteur est inférieur au seuil de 0,2 g·L⁻¹ indiqué dans l'énoncé.

### Q8
> [!INDICATION]
> Première étape : calculer la masse d'éthanol par litre d'air avec la formule de l'énoncé. Seconde étape : la convertir en taux d'alcoolémie par proportionnalité avec la correspondance 0,1 mg·L⁻¹ ↔ 0,2 g·L⁻¹, puis comparer au résultat de la question 7.

#### Solution
La mesure de la pile donne la masse d'éthanol par litre d'air expiré.

$$
\begin{aligned}
m_{\mathrm{CH_3CH_2OH}} &= \frac{M_{\mathrm{CH_3CH_2OH}}}{1{,}16 \times 10^{2}} \times I \\
&= \frac{46{,}0}{116} \times 0{,}39\ \text{mg}\cdot\text{L}^{-1} \\
&\approx 0{,}155\ \text{mg}\cdot\text{L}^{-1}
\end{aligned}
$$

Le taux d'alcoolémie est proportionnel à la concentration dans l'air expiré, avec la correspondance 0,1 mg·L⁻¹ d'air $\leftrightarrow$ 0,2 g·L⁻¹ de sang :

$$T_{\text{mesuré}} \approx 0{,}2 \times \frac{0{,}155}{0{,}1} \approx 0{,}31\ \text{g}\cdot\text{L}^{-1}$$

Le taux déduit de la mesure (≈ 0,31 g·L⁻¹) dépasse le seuil de l'énoncé et le taux calculé à la question 7 (≈ 0,18 g·L⁻¹). **Dans le modèle du sujet, la mesure est incompatible avec la consommation déclarée par le conducteur.**

> [!METHODE]
> Pour tester la déclaration du conducteur, comparer la valeur calculée d'après sa déclaration à celle déduite de la mesure, dans la même unité.

## Exercice 4 — B : L'adrénaline (physique-chimie)

**Rappel de cours** : sur l'adrénaline, les groupes caractéristiques se reconnaissent sur la formule topologique (hydroxyle sur cycle aromatique = phénol, hydroxyle sur carbone saturé = alcool, $-\mathrm{NH}-$ = amine). Un carbone asymétrique porte quatre substituants différents. Sa configuration R/S se détermine par les règles de priorité de Cahn-Ingold-Prelog. Avec les concentrations à l'équilibre exprimées en mol·L⁻¹, pour un couple acide-base $\mathrm{AH}/\mathrm{A^-}$, $K_A = \dfrac{[\mathrm{A^-}][\mathrm{H_3O^+}]}{[\mathrm{AH}]}$ et $pK_a = -\log K_A$ ; la forme acide prédomine lorsque pH < pKa, la forme basique lorsque pH > pKa.

### Partie A — La molécule d'adrénaline et sa structure

### Q1
> [!INDICATION]
> Repérer chaque atome d'azote et d'oxygène de la formule et se demander à quoi il est lié : O–H sur le cycle ou sur la chaîne, N entre deux carbones.

#### Solution
Sur cette formule topologique de l'adrénaline, chaque point noir repère un atome de carbone. Les hydrogènes liés aux carbones sont implicites.

```text
        OH               OH
        │                │
        ●═══════●        │
       ╱         ╲       │
      ╱           ╲      │
HO───●             ●─────●
      ╲╲         ╱╱       ╲
       ╲╲       ╱╱         ╲
        ●───────●           ●────NH
                                  ╲
                                   ●
```

La chaîne latérale porte deux groupes caractéristiques.

- Le groupe hydroxyle $-\mathrm{OH}$ porté par le carbone lié au cycle caractérise un **alcool secondaire**.
- Le groupe $-\mathrm{NH}-$ relie un groupe $-\mathrm{CH_2}-$ et un groupe $-\mathrm{CH_3}$. C'est une **amine secondaire**.

Les deux autres groupes hydroxyle, fixés directement au cycle en positions 3 et 4 par rapport à la chaîne, correspondent à des **fonctions phénol**.

### Q2
> [!INDICATION]
> Chercher le carbone tétravalent porteur de quatre substituants différents, les énumérer un par un pour prouver qu'ils diffèrent.

#### Solution
Le carbone de la chaîne latérale porteur du groupe hydroxyle est lié à quatre groupes tous différents : l'atome d'hydrogène $-\mathrm{H}$, le groupe hydroxyle $-\mathrm{OH}$, le cycle aromatique substitué et le groupe $-\mathrm{CH_2}-\mathrm{NH}-\mathrm{CH_3}$. C'est un **carbone asymétrique** (stéréogène).

C'est le seul carbone asymétrique de l'adrénaline. L'image de A dans un miroir présente la configuration opposée à ce carbone et n'est donc pas superposable à A. **Le stéréoisomère A est chiral.**

### Q3
> [!INDICATION]
> Classer les quatre substituants par numéro atomique décroissant de l'atome directement lié au carbone asymétrique, puis, en cas d'égalité, des atomes suivants sur la chaîne.

> [!INDICATION]
> Une fois les priorités 1 à 4 fixées, orienter le groupe 4 vers l'arrière et lire le sens de rotation 1 → 2 → 3 : horaire = R, antihoraire = S.

#### Solution
La configuration absolue se détermine en classant les quatre groupes du carbone asymétrique selon les règles de priorité de Cahn-Ingold-Prelog, par numéro atomique décroissant des atomes directement liés, puis des atomes suivants :

1. $-\mathrm{OH}$ (oxygène, $Z = 8$) ;
2. $-\mathrm{CH_2}-\mathrm{NH}-\mathrm{CH_3}$ (carbone lié à l'azote $Z = 7$) ;
3. le cycle aromatique (carbone lié à des carbones, $Z = 6$) ;
4. $-\mathrm{H}$ (hydrogène, $Z = 1$).

On oriente alors le groupe de priorité 4 vers l'arrière de la molécule : si la suite 1 → 2 → 3 tourne dans le sens horaire, la configuration est $R$ ; dans le sens antihoraire, elle est $S$.

Sur le dessin de B (page 13), la liaison hachurée place le groupe $-\mathrm{OH}$ à l'arrière et l'hydrogène, de priorité 4, vers l'observateur. Sur la feuille, le trajet $1 \to 2 \to 3$ (haut, bas à droite, bas à gauche) est horaire. Comme l'hydrogène est à l'avant, on inverse le sens lu. **Le carbone asymétrique de B est de configuration $S$.**

> [!METHODE]
> La comparaison des priorités 2 et 3 est le point délicat : le carbone du groupe $-\mathrm{CH_2}-\mathrm{NH}-\mathrm{CH_3}$ est lié à N, H, H et celui du cycle à C, C, C (la double liaison compte deux fois). L'azote ($Z = 7$) l'emporte sur le carbone ($Z = 6$) dès la comparaison des voisins de ces deux carbones.

### Q4
> [!INDICATION]
> Compter les centres stéréogènes de la molécule : combien d'arrangements stéréo sont possibles, et quelle est la relation entre deux molécules qui ne diffèrent que par la configuration d'un unique centre ?

#### Solution
L'adrénaline ne possède qu'**un seul carbone asymétrique**. La liaison vers le groupe $-\mathrm{OH}$ est en coin plein dans A et en coin hachuré dans B. Les configurations sont donc opposées ($R$ pour A, $S$ pour B). A et B sont images l'un de l'autre dans un miroir et ne sont pas superposables.

**Les stéréoisomères A et B sont donc des énantiomères**. C'est cohérent avec l'énoncé : le mélange obtenu en fin de synthèse est racémique, c'est-à-dire un mélange équimolaire des deux énantiomères.

### Partie B — L'auto-injection de l'adrénaline

### Q5
> [!INDICATION]
> La forme acide du couple est $\mathrm{AH_2^+}$. Identifier sa base conjuguée et l'espèce formée lorsque l'eau capte un proton.

#### Solution
La forme acide du couple est $\mathrm{AH_2^+}$, sa base conjuguée est $\mathrm{AH}$. La réaction de l'acide avec l'eau s'écrit :

$$\boxed{\mathrm{AH_2^+ + H_2O \rightleftharpoons AH + H_3O^+}}$$

### Q6
> [!INDICATION]
> Partir de l'équation de la question 5 et distinguer les solutés du solvant. Quelles concentrations à l'équilibre faut-il placer au numérateur ?

#### Solution
La constante d'acidité $K_A$ est la constante d'équilibre de la réaction écrite à la question 5. En prenant les valeurs numériques des concentrations à l'équilibre en mol·L⁻¹, on obtient

$$K_A = \frac{[\mathrm{AH}]_{\text{éq}} \times [\mathrm{H_3O^+}]_{\text{éq}}}{[\mathrm{AH_2^+}]_{\text{éq}}}$$

L'eau, qui est le solvant, n'intervient pas dans cette expression.

### Q7
> [!INDICATION]
> $pK_a = -\log K_A$ : séparer $\log 2{,}57$ et $\log 10^{-9}$.

#### Solution
Le pKa se déduit de la constante d'acidité par :

$$
\begin{aligned}
pK_a &= -\log K_A \\
     &= -\log\!\left(2{,}57 \times 10^{-9}\right) \\
     &= -\left(\log 2{,}57 - 9\right)
\end{aligned}
$$

$$\boxed{pK_a \approx 8{,}59}$$

### Q8
> [!INDICATION]
> Comparer le pH du sang au pKa trouvé en Q7 et se rappeler la règle de prédomination d'un couple acide-base.

#### Solution
On compare le pH du milieu au pKa du couple. Le pH du sang vaut environ 7,4 :

$$\text{pH} \approx 7{,}4 < pK_a \approx 8{,}59$$

Lorsque le pH est inférieur au pKa, la forme acide du couple prédomine : **c'est la forme $\mathrm{AH_2^+}$ (forme acide) qui prédomine dans le sang lors de l'auto-injection**.

> [!METHODE]
> La forme acide prédomine si $\mathrm{pH}<pK_a$ et la forme basique si $\mathrm{pH}>pK_a$. Les deux formes sont en concentrations égales lorsque $\mathrm{pH}=pK_a$.

### Q9
> [!INDICATION]
> Deux étapes : $n = C \times V$ avec le volume converti en litres, puis $m = n \times M$ et la conversion en milligrammes.

#### Solution
La quantité de matière d'adrénaline dans une dose de $V = 0{,}5$ mL $= 0{,}5 \times 10^{-3}$ L de solution à $C = 5{,}46 \times 10^{-3}$ mol·L⁻¹ :

$$
\begin{aligned}
n &= C \times V \\
  &= 5{,}46 \times 10^{-3} \times 0{,}5 \times 10^{-3}\ \text{mol} \\
  &= 2{,}73 \times 10^{-6}\ \text{mol}
\end{aligned}
$$

La masse correspondante, avec $M = 183$ g·mol⁻¹ :

$$
\begin{aligned}
m &= n \times M \\
  &= 2{,}73 \times 10^{-6} \times 183\ \text{g} \\
  &\approx 5{,}0 \times 10^{-4}\ \text{g}
\end{aligned}
$$

$$\boxed{m \approx 0{,}50\ \text{mg d'adrénaline par dose}}$$

### Q10
> [!INDICATION]
> Convertir la masse par kilogramme donnée par l'énoncé en une masse pour 60 kg. La comparer ensuite à la masse contenue dans un nombre entier de doses.

#### Solution
Pour 60 kg, la masse de référence donnée à titre indicatif dans l'énoncé est

$$m_{\text{référence}} = 0{,}010\ \text{mg}\cdot\text{kg}^{-1} \times 60\ \text{kg} = 0{,}60\ \text{mg}$$

Une dose apporte environ $0{,}50$ mg (question 9), soit moins que $0{,}60$ mg. Deux doses représentent au total environ $1{,}0$ mg, soit plus que $0{,}60$ mg.

**Dans le calcul proposé, il faut donc deux doses entières pour atteindre ou dépasser la masse de référence.** Cette comparaison ne permet pas de prédire l'efficacité d'une injection pour cette personne. L'énoncé ne prévoit la possibilité d'une seconde injection après 10 à 15 minutes que chez certains patients.

> [!JURY]
> Justifier le résultat en comparant les masses. Distinguer la valeur indicative utilisée dans l'exercice de l'efficacité réelle du traitement.

## Bilan

**Méthodes à retenir** :

- **Cinétique** (Ex1) : pour le MTS entièrement consommé à volume constant, le temps de demi-réaction se lit à l'ordonnée $C(0)/2$ ; $k = \ln 2/t_{1/2}$ pour une réaction d'ordre 1 ; une vitesse de disparition est l'opposé de la pente de tangente, et son sens de variation s'étudie en dérivant $v = -C'$ (attention au double signe, Q6) ; toute date dans une décroissance exponentielle s'obtient en isolant l'exponentielle puis en passant au logarithme (Q7, par extrapolation au-delà de 50 min, $t = \ln 10/0{,}035 \approx 66$ min).
- **Mécanique du point** (Ex2) : au décollage, le frottement s'oppose au mouvement et la résultante est dirigée vers le haut (Q2, situation C) ; $a_z = -g + (F_A - f)/m$ se projette en une ligne ; régime permanent ⟺ $a = 0$ ⟺ forces se compensent, d'où $v_{\lim} = \sqrt{(F_A - mg)/K}$ ; chute libre : $v_z = g\,t$ valable environ 2 s, puis palier de vitesse limite à lire et à comparer après conversion km·h⁻¹ → m·s⁻¹.
- **Analyse** (Ex3) : nombre dérivé = pente de tangente ; le sens de variation d'une primitive se lit sur le **signe** de la fonction ; solutions de $y' = ay + b$ pour $a \ne 0$ : $C\,\mathrm{e}^{ax} - b/a$ ; dérivée de $u\,\mathrm{e}^{v}$ et signe d'un produit avec exponentielle (seul le facteur non exponentiel porte le signe) ; $\mathrm{Log}(10^n) = n$ et une baisse de 10 dB divise l'intensité par 10.
- **Oxydoréduction et pile** (Ex4-A) : demi-équations équilibrées (atomes, charges, $\mathrm{H^+}$/H₂O en milieu acide), égalisation des nombres d'électrons échangés, simplification ; anode = oxydation = borne −, cathode = réduction = borne +, électrons de − vers + à l'extérieur ; les questions d'étude de cas s'achèvent par une comparaison chiffrée (0,18 g·L⁻¹ calculé contre 0,31 g·L⁻¹ mesuré).
- **Stéréochimie et acide-base** (Ex4-B) : groupes phénol/alcool/amine, carbone asymétrique et chiralité, classement CIP (N prioritaire sur C pour départager les deux carbones) ; A ($R$) et B ($S$) sont énantiomères ; $K_A$, $pK_a = -\log K_A$ et règle pH < pKa → forme acide ; comparaison des masses dans l'exercice (0,60 mg de référence, dépassés avec deux doses de 0,50 mg).

**Prérequis à revoir** : dérivées de $u\,\mathrm{e}^{v}$ et équations différentielles $y' = ay + b$, logarithme décimal, lecture graphique (tangente, palier), bilan de forces avec poussée d'Archimède et frottement quadratique, demi-équations redox et piles, règles de Cahn-Ingold-Prelog, couples acide-base et $K_A$.

**Questions classiques transposables** : temps de demi-réaction et constante de vitesse (grand classique de cinétique), vitesse limite par compensation des forces (ballon-sonde, chute avec frottements, cycliste), $y' = ay + b$ avec condition initiale, baisse de 10 dB = intensité divisée par 10, équation bilan à partir de deux couples redox, R/S sur un carbone asymétrique, comparaison pH/pKa et calcul de la masse de soluté dans une dose.
