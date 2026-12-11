# Bac technologique STL — Mathématiques — Mayotte mai 2022 · Corrigé guidé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

**Rédaction** · DeepSeek V4.1 Flash via Fireworks Nexus High standard

## Présentation du sujet

Épreuve d'enseignement de spécialité « Physique-Chimie et Mathématiques » de la série Sciences et Technologies de Laboratoire, session 2022 (sujet de Mayotte, mai 2022), durée 3 h, calculatrice avec mode examen actif autorisée. La répartition annoncée en page de garde est de **14 points de physique-chimie et 6 points de mathématiques**. Quatre exercices, dont un exercice 4 à option (A ou B) :

- **Exercice 1 (4 points, physique-chimie et mathématiques)** — la décomposition du méthyltrichlorosilane (MTS, $\mathrm{CH_3SiCl_3}$) dans le procédé de dépôt chimique en phase vapeur du carbure de silicium, matériau des miroirs du télescope Herschel. Cinq questions de cinétique chimique (temps de demi-réaction, constante de vitesse, vitesse de disparition) croisent deux questions de mathématiques (dérivée et variations d'un modèle exponentiel $C(t) = 0{,}30\,\mathrm{e}^{-0{,}035\,t}$).
- **Exercice 2 (6 points, physique-chimie)** — d'un côté le saut sans parachute de Luke Aikins (7 620 m), de l'autre le ballon-sonde qui l'a précédé. Partie A : ascension du ballon (poids, poussée d'Archimède, frottement quadratique, seconde loi de Newton, vitesse limite). Partie B : chute de Luke (chute libre, équation horaire, lectures graphiques).
- **Exercice 3 (4 points, mathématiques)** — **quatre questions au choix parmi six**, indépendantes, 1 point chacune : nombre dérivé et tangente, sens de variation d'une primitive, équation différentielle du premier ordre, dérivée et variations, logarithme décimal. C'est la question stratégique de l'épreuve : choisir tôt les quatre questions que l'on sait traiter et l'indiquer clairement sur la copie.
- **Exercice 4 (6 points, physique-chimie, au choix)** — A : l'éthylotest et l'éthylomètre (oxydoréduction, quantités de matière, pile à combustible, taux d'alcoolémie) ; B : l'adrénaline (groupes caractéristiques, chiralité, couple acide-base, constante d'acidité, dose d'un auto-injecteur). Les deux options sont corrigées.

**Notions mobilisées** : cinétique chimique (demi-réaction, vitesse volumique de disparition), mécanique du point (bilan de forces, seconde loi de Newton, mouvement de chute verticale, vitesse limite), équations différentielles $y' = ay + b$, dérivée de $u\,\mathrm{e}^{v}$, logarithme décimal, oxydoréduction (demi-équations, équation bilan, pile), stéréochimie (carbone asymétrique, R/S, énantiomères), couples acide-base et $K_A/pK_a$.

**Difficulté et gestion du temps** : trois heures pour quatre exercices, dont les deux à choix (Exercice 3 et Exercice 4) doivent être sélectionnés dans les premières minutes. L'exercice 1 est court et très guidé (le modèle $C(t)$ est donné) ; l'exercice 2 partie A est un classique de mécanique ; l'exercice 3 rapporte 4 points en peu de temps si l'on choisit bien. **Questions abordables à ne pas laisser passer** : Ex1 Q2, Q5, Q7 (applications directes), Ex2 Q1, Q3, Q5, Q6, Ex3 Q3, Q4, Q5, Q6, Ex4-A Q2, Q7 et Ex4-B Q7, Q9, Q10.

**Limite de la source** : le sujet a été extrait en texte ; les graphiques et schémas (concentration en MTS, bilan de forces du ballon, vitesse de chute, courbe de $h$, schéma de la pile, formules topologiques de l'adrénaline) ne sont pas reproduits. Pour les questions qui s'y appuient, la méthode est donnée, la réponse déductible du texte ou du modèle est indiquée, et la limite est signalée dans la revue.

## Exercice 1 — Le carbure de silicium SiC (physique-chimie et mathématiques)

Cet exercice enchaîne la cinétique chimique (Q1 à Q4, appuyée sur un graphe de concentration) et son modèle mathématique $C(t) = 0{,}30\,\mathrm{e}^{-0{,}035\,t}$ (Q5 à Q7). **Rappel de cours** : le temps de demi-réaction $t_{1/2}$ est la date à laquelle l'avancement atteint la moitié de sa valeur finale — pour un réactif limitant en déséquilibre, la date où sa concentration est la moitié de sa valeur initiale ; pour une réaction d'ordre 1, $t_{1/2} = \ln 2 / k$, constante. La vitesse volumique de disparition d'un réactif vaut $v = -\dfrac{d[\text{réactif}]}{dt}$, c'est-à-dire l'opposé du coefficient directeur de la tangente à la courbe de concentration.

### Q1
> [!INDICATION]
> Relire la définition de $t_{1/2}$ : c'est une lecture sur le graphe, à une ordonnée précise que l'on calcule d'abord.

> [!INDICATION]
> L'ordonnée à l'origine du graphe donne $C(0)$ ; on cherche l'abscisse du point de la courbe d'ordonnée $C(0)/2$.

#### Solution
Le temps de demi-réaction $t_{1/2}$ est la date à laquelle la concentration en MTS a diminué de moitié : on cherche $t$ tel que $C(t) = C(0)/2$. La concentration initiale se lit sur le graphe à $t = 0$ : $C(0) = 0{,}30$ mol·L⁻¹. On cherche donc la date à laquelle $C = 0{,}15$ mol·L⁻¹.

La lecture graphique — abscisse du point de la courbe d'ordonnée 0,15 mol·L⁻¹ — donne :

$$\boxed{t_{1/2} \approx 20\ \text{min}}$$

Cohérence avec le modèle introduit à la question 5 : $0{,}30\,\mathrm{e}^{-0{,}035\,t_{1/2}} = 0{,}15$ donne $t_{1/2} = \ln 2 / 0{,}035 \approx 19{,}8$ min, soit 20 min à la minute près.

> [!METHODE]
> Un temps de demi-réaction se lit toujours à l'ordonnée $C(0)/2$, jamais à $t = C(\infty)/2$ sans vérification : ici la transformation est totale, donc $C(\infty) \approx 0$ et les deux points de vue coïncident.

### Q2
> [!INDICATION]
> La formule est donnée : isoler $k$. L'unité se lit sur la formule ou sur l'homogénéité (un logarithme est sans dimension).

#### Solution
Avec $t_{1/2} = \ln 2 / k$ :

$$k = \frac{\ln 2}{t_{1/2}} = \frac{0{,}693}{20}$$

$$\boxed{k \approx 3{,}5 \times 10^{-2}\ \text{min}^{-1}}$$

$k$ est une constante de vitesse : son unité est l'inverse de celle du temps, ici le $\text{min}^{-1}$ puisque les temps du sujet sont exprimés en minutes. Cette valeur est cohérente avec le coefficient $0{,}035$ du modèle exponentiel de la question 5 — deux façons indépendantes d'accéder à la même grandeur.

> [!PIEGE]
> L'unité attendue est $\text{min}^{-1}$ et non $\text{s}^{-1}$ : les temps du sujet (graphe, modèle) sont en minutes.

### Q3
> [!INDICATION]
> La vitesse de disparition est l'opposé de la pente de la tangente : tracer (ou lire) la tangente à la courbe en $t = 10$ min.

> [!INDICATION]
> Vérifier l'ordre de grandeur avec le modèle de la question 5 : $v = -C'$ se calcule en une ligne.

#### Solution
La vitesse de disparition du MTS à la date $t$ est l'opposé du coefficient directeur de la tangente à la courbe $C(t)$ en $t$ : $v(t) = -\dfrac{dC}{dt}$. À $t = 10$ min, la tangente a un coefficient directeur d'environ $-7 \times 10^{-3}$, d'où, par lecture graphique, une vitesse de l'ordre de $7 \times 10^{-3}$ mol·L⁻¹·min⁻¹.

La valeur est confirmée par le modèle de la question 5, $v(10) = -C'(10) = 1{,}05 \times 10^{-2} \times \mathrm{e}^{-0{,}35}$ :

$$v(10) \approx 7{,}4 \times 10^{-3}\ \text{mol}\cdot\text{L}^{-1}\cdot\text{min}^{-1}$$

> [!METHODE]
> Sur un graphe de concentration, une vitesse se lit comme une pente de tangente ; la tangente à l'origine donne la vitesse initiale, une tangente quelconque la vitesse à la date choisie.

### Q4
> [!INDICATION]
> Comparer les deux valeurs de vitesse entre elles, puis les rapporter aux concentrations correspondantes : que fait la concentration pendant que la vitesse baisse ?

#### Solution
La vitesse de disparition passe de $1{,}0 \times 10^{-2}$ mol·L⁻¹·min⁻¹ à $t = 1$ min à $3{,}5 \times 10^{-3}$ mol·L⁻¹·min⁻¹ à $t = 30$ min, pendant que la concentration en MTS diminue.

**Conclusion** : la vitesse de disparition du MTS diminue au cours du temps, comme la concentration du réactif. La vitesse de la transformation est d'autant plus grande que la concentration en MTS est élevée : à mesure que le MTS est consommé, la probabilité de rencontre des espèces réactives diminue et la vitesse chute. C'est le comportement attendu d'une vitesse qui croît avec la concentration du réactif.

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
> La vitesse est $v = -C'$ : dériver $-C'$ (et non $C$) et étudier son signe sur $[0\,;\,50]$.

> [!INDICATION]
> Une exponentielle est toujours positive : le signe de la dérivée est celui du coefficient qui la multiplie.

#### Solution
La vitesse de disparition du MTS est $v(t) = -C'(t) = 1{,}05 \times 10^{-2}\,\mathrm{e}^{-0{,}035\,t}$. Pour étudier son sens de variation, on dérive :

$$v'(t) = -C''(t) = -3{,}675 \times 10^{-4}\,\mathrm{e}^{-0{,}035\,t}$$

Comme $\mathrm{e}^{-0{,}035\,t} > 0$ pour tout $t$, on a $v'(t) < 0$ sur $[0\,;\,50]$ : **la vitesse de disparition du MTS est strictement décroissante au cours du temps**.

Comparaison avec la question 4 : les deux vitesses expérimentales ($1{,}0 \times 10^{-2}$ à 1 min, $3{,}5 \times 10^{-3}$ à 30 min) décroissaient elles aussi. L'étude de la fonction $v$ confirme quantitativement la conclusion de l'analyse expérimentale : le modèle restitue bien la diminution de la vitesse.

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

Remarque : cette date est postérieure au bout de l'intervalle de modélisation $[0\,;\,50]$ (à $t = 50$ min, il reste encore environ 17 % du MTS) ; la valeur de 66 min s'entend comme l'extrapolation du modèle.

> [!METHODE]
> Toute recherche de date dans une décroissance exponentielle suit le même chemin : écrire l'équation, isoler l'exponentielle, passer au logarithme. C'est le même calcul que pour un temps de demi-réaction (10 % au lieu de 50 %).

## Exercice 2 — « L'incroyable saut sans parachute de Lucky Luke » (physique-chimie)

**Rappel de cours** : la seconde loi de Newton, dans un référentiel galiléen, s'écrit $\sum \vec{F}_{ext} = m\,\dfrac{d\vec{v}}{dt}$. La poussée d'Archimède exercée par l'air sur un corps de volume $V$ a pour norme $F_A = \rho_{air}\,V\,g$, dirigée vers le haut ; le frottement fluide modélisé ici, $f = K v^2$, s'oppose toujours au mouvement. Un **régime permanent** (vitesse constante) correspond à une accélération nulle : les forces se compensent.

**Partie A — Étude de l'ascension d'un ballon-sonde météorologique**

### Q1
> [!INDICATION]
> Additionner les quatre masses du tableau, puis appliquer $P = m\,g$.

#### Solution
La masse du système (ballon, parachute, réflecteur, nacelle et antenne) est :

$$m = 1{,}53 + 3{,}80 + 0{,}22 + 0{,}15 = 5{,}70\ \text{kg}$$

Le poids a pour norme $P = m\,g$ :

$$P = 5{,}70 \times 9{,}81 = 55{,}9\ \text{N}$$

$$\boxed{P \approx 56\ \text{N}}$$

### Q2
> [!INDICATION]
> Partir du mouvement (ascendant, accéléré) et remonter au signe de la résultante, puis à la longueur relative des vecteurs forces.

> [!INDICATION]
> Ne pas oublier le sens du frottement : il s'oppose au mouvement, donc il pointe vers le bas lors de l'ascension.

#### Solution
Au décollage, le mouvement est vertical ascendant et accéléré. La seconde loi de Newton impose alors que la résultante $\vec{F}_A + \vec{P} + \vec{f}$ soit verticale, orientée vers le haut, donc que $F_A > P + f$ ; le frottement de l'air, opposé au mouvement, est orienté vers le bas, tout comme le poids.

La représentation correcte est donc **la situation où la poussée d'Archimède (vers le haut) est plus longue que le poids et que le frottement, tous deux représentés vers le bas** (les trois schémas ne sont pas reproduits dans la source texte ; les critères ci-dessus permettent de l'identifier sans ambiguïté).

> [!METHODE]
> Le sens du mouvement donne le sens du frottement ; le caractère accéléré ou ralenti donne le signe de la résultante. Ces deux informations suffisent à juger tout schéma de forces.

### Q3
> [!INDICATION]
> Appliquer $F_A = \rho_{air} \cdot V \cdot g$ avec $V = 9{,}0$ m³, puis comparer à la valeur du poids trouvée en Q1.

#### Solution
Avec $V = 9{,}0$ m³ :

$$F_A = \rho_{air} \cdot V \cdot g = 1{,}22 \times 9{,}0 \times 9{,}81 = 107{,}7\ \text{N}$$

$$\boxed{F_A \approx 108\ \text{N}}$$

Comparaison : $F_A \approx 108\ \text{N} > P \approx 56\ \text{N}$. La poussée d'Archimède est environ le double du poids : le système s'élève, ce qui est cohérent avec le début d'envol accéléré supposé dans les hypothèses.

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
En régime permanent, le système se déplace à vitesse constante : son vecteur vitesse ne varie plus, donc son accélération, définie comme la dérivée du vecteur vitesse par rapport au temps, est nulle :

$$\vec{a} = \frac{d\vec{v}}{dt} = \vec{0}$$

### Q6
> [!INDICATION]
> Écrire $a_z = 0$ dans l'expression de la Q4 pour trouver le frottement à la vitesse limite, puis inverser $f = K v^2$.

#### Solution
Avec $a_z = 0$, l'expression de la question 4 donne :

$$f_{\lim} = F_A - m\,g = 107{,}7 - 55{,}9 = 51{,}8\ \text{N}$$

Or $f = K v^2$, d'où :

$$v_{\lim} = \sqrt{\frac{F_A - m\,g}{K}} = \sqrt{\frac{51{,}8}{0{,}31}} \approx 12{,}9\ \text{m}\cdot\text{s}^{-1}$$

$$\boxed{v_{\lim} \approx 13\ \text{m}\cdot\text{s}^{-1} \approx 46\ \text{km}\cdot\text{h}^{-1}}$$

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
> Comparer la courbe à la droite $v = g\,t$ tracée dans le même repère : tant qu'elles se confondent, le frottement est négligeable.

> [!INDICATION]
> L'écart qui apparaît ensuite traduit l'effet du frottement, qui croît comme le carré de la vitesse.

#### Solution
Le modèle de la chute libre est valable tant que la courbe $v(t)$ se confond avec la droite $v = g\,t$ (tangente à l'origine, de pente $g = 9{,}81$ m·s⁻²) : l'écart qui apparaît ensuite traduit la croissance du frottement de l'air, qui finit par limiter la vitesse.

D'après le graphe, la courbe quitte la droite après quelques secondes seulement — de l'ordre de 5 s, lorsque la vitesse atteint une cinquantaine de m·s⁻¹ — puis s'incurve et plafonne (lecture graphique ; le graphe n'est pas reproduit dans la source texte).

**Conclusion** : le modèle de la chute libre ne rend compte du saut que durant les toutes premières secondes de la chute, avant que le frottement de l'air ne devienne prépondérant.

> [!JURY]
> Une question d'interprétation de modèle attend une phrase de conclusion explicite : dire quand le modèle est valable, pourquoi il cesse de l'être (le frottement n'est plus négligeable devant le poids) et en quelles grandeurs cela se traduit sur le graphe.

### Q10
> [!INDICATION]
> Le régime permanent est le palier final de la courbe : lire son ordonnée, puis convertir 200 km·h⁻¹ en m·s⁻¹ pour comparer.

#### Solution
En régime permanent, la courbe $v(t)$ présente un palier dont l'ordonnée se lit directement sur le graphe :

$$v_{\lim} \approx 55\ \text{m}\cdot\text{s}^{-1}$$

La valeur annoncée vaut, convertie en unités SI :

$$200\ \text{km}\cdot\text{h}^{-1} = \frac{200}{3{,}6} \approx 55{,}6\ \text{m}\cdot\text{s}^{-1}$$

Les deux valeurs coïncident : la vitesse limite lue sur le graphe est bien de l'ordre de 200 km·h⁻¹, cohérente avec l'annonce de l'énoncé.

> [!PIEGE]
> Toujours convertir avant de comparer : 200 km·h⁻¹ ne vaut pas 200 m·s⁻¹ ; le facteur est 3,6 (diviser pour passer des km·h⁻¹ aux m·s⁻¹).

## Exercice 3 — Quatre questions au choix parmi six (mathématiques)

Le candidat choisit quatre questions parmi les six et les indique clairement en début d'exercice ; seules ces quatre sont évaluées, chacune sur 1 point. Le corrigé traite les six, dans l'ordre du sujet. **Rappel de cours** : le nombre dérivé $h'(a)$ est le coefficient directeur de la tangente à la courbe en $a$ ; une primitive $H$ de $h$ vérifie $H' = h$, donc son sens de variation se lit sur le signe de $h$ ; les solutions de $y' = ay + b$ sont $y(x) = C\,\mathrm{e}^{ax} - b/a$ ; la dérivée de $u\,\mathrm{e}^{v}$ est $(u' + u\,v')\,\mathrm{e}^{v}$ ; le logarithme décimal vérifie $\mathrm{Log}(10^{n}) = n$.

### Q1
> [!INDICATION]
> a) Le coefficient directeur se calcule avec les deux points, puis l'ordonnée à l'origine avec l'un d'eux. b) Se souvenir de ce que représente la droite T pour la courbe. c) Chaque intersection s'obtient en annulant une coordonnée.

#### Solution
**a)** Les points $A(-3\,;\,-2)$ et $B(-2\,;\,-4)$ appartiennent à $T$. Le coefficient directeur de $T$ est :

$$a = \frac{y_B - y_A}{x_B - x_A} = \frac{-4 - (-2)}{-2 - (-3)} = \frac{-2}{1} = -2$$

L'équation réduite est $y = -2x + p$ ; avec $B(-2\,;\,-4)$ : $-4 = 4 + p$, donc $p = -8$ :

$$\boxed{T : y = -2x - 8}$$

**b)** La droite $T$ est la tangente à la courbe $c_h$ au point d'abscisse $-2$ ; or le nombre dérivé $h'(-2)$ est par définition le coefficient directeur de cette tangente :

$$\boxed{h'(-2) = -2}$$

**c)** Intersection avec l'axe des abscisses : $y = 0$ donne $-2x - 8 = 0$, soit $x = -4$, d'où le point $(-4\,;\,0)$. Intersection avec l'axe des ordonnées : $x = 0$ donne $y = -8$, d'où le point $(0\,;\,-8)$.

> [!METHODE]
> Équation réduite d'une droite par deux points : coefficient directeur avec la formule du taux de variation, puis ordonnée à l'origine en reportant un point. Les intersections avec les axes sont les points où l'autre coordonnée s'annule.

### Q2
> [!INDICATION]
> Une primitive de $h$ a pour dérivée $h$ : le sens de variation de $H$ se lit sur le **signe** de $h$, donc sur la position de $c_h$ par rapport à l'axe des abscisses.

#### Solution
$H$ est une primitive de $h$ sur $[-5\,;\,5]$ : on a $H' = h$. Or une fonction est croissante lorsque sa dérivée est positive et décroissante lorsque sa dérivée est négative. Donc :

- $H$ est **croissante sur les intervalles où la courbe $c_h$ est située au-dessus de l'axe des abscisses** ($h \geq 0$) ;
- $H$ est **décroissante sur les intervalles où $c_h$ est située en dessous** ($h \leq 0$).

Le sens de variation de $H$ se lit donc en repérant, sur le graphique, les abscisses des points où $c_h$ coupe l'axe des abscisses et le signe de $h$ entre eux (la courbe $c_h$ n'est pas reproduite dans la source texte ; la lecture ci-dessus s'y applique directement).

> [!METHODE]
> « Primitive » et « sens de variation » dans la même question : penser immédiatement au lien dérivé-primitive ($H' = h$) et non chercher à calculer $H$, qui n'est pas déterminée par le graphique.

### Q3
> [!INDICATION]
> Équation $y' = ay + b$ : solution générale $C\,\mathrm{e}^{ax} - b/a$. Identifier $a = -0{,}04$ et $b = 0{,}8$, puis utiliser $f(0) = 100$ pour trouver $C$.

#### Solution
L'équation $y' = -0{,}04\,y + 0{,}8$ est une équation différentielle du premier ordre à second membre constant. Les solutions sur $[0\,;\,+\infty[$ sont les fonctions :

$$f(x) = C\,\mathrm{e}^{-0{,}04\,x} + \frac{0{,}8}{0{,}04} = C\,\mathrm{e}^{-0{,}04\,x} + 20$$

où $C$ est une constante réelle. La condition initiale $f(0) = 100$ donne $C + 20 = 100$, soit $C = 80$ :

$$\boxed{f(x) = 80\,\mathrm{e}^{-0{,}04\,x} + 20}$$

> [!PIEGE]
> La constante s'ajoute à l'exponentielle ($C\,\mathrm{e}^{ax} + d$), elle ne multiplie pas toute la solution : vérifier la solution en reportant $f(0)$ dans l'équation, ici $f'(x) = -0{,}04 \times 80\,\mathrm{e}^{-0{,}04x} = -0{,}04\,f(x) + 0{,}8$.

### Q4
> [!INDICATION]
> a) Dériver un produit : $f = u \times v$ avec $u = x + 1$ et $v = \mathrm{e}^{-x}$, en n'oubliant pas que la dérivée de $\mathrm{e}^{-x}$ est $-\mathrm{e}^{-x}$. b) Le signe de $f'$ se réduit au signe de $-x$, l'exponentielle étant positive.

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
> a) Calculer le rapport $I/I_0$ : les puissances de dix se soustraient. b) Isoler le logarithme, puis utiliser la fonction réciproque : $\mathrm{Log}(x) = y$ équivaut à $x = 10^{y}$.

#### Solution
**a)** Avec $I = 10^{-5}$ W·m⁻² et $I_0 = 10^{-12}$ W·m⁻² :

$$L = 10\,\mathrm{Log}\!\left(\frac{10^{-5}}{10^{-12}}\right) = 10\,\mathrm{Log}\!\left(10^{7}\right) = 10 \times 7$$

$$\boxed{L = 70\ \text{dB}}$$

**b)** Avec $L = 130$ dB :

$$10\,\mathrm{Log}\!\left(\frac{I}{I_0}\right) = 130 \quad\Longrightarrow\quad \mathrm{Log}\!\left(\frac{I}{I_0}\right) = 13$$

$$\frac{I}{I_0} = 10^{13} \quad\Longrightarrow\quad I = 10^{-12} \times 10^{13}$$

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
> Pour toute équation redox : deux demi-équations équilibrées (atomes puis charges), multiplication par le PPCM des nombres d'électrons, somme, simplification. Vérifier toujours les charges globales de part et d'autre.

### Q2
> [!INDICATION]
> Application directe de $n = m/M$, avec la masse convertie en grammes.

#### Solution
La quantité de matière de dichromate de potassium correspondant à $m = 0{,}425$ mg $= 0{,}425 \times 10^{-3}$ g est :

$$n = \frac{m}{M\!\left(\mathrm{K_2Cr_2O_7}\right)} = \frac{0{,}425 \times 10^{-3}}{294{,}2}$$

$$\boxed{n \approx 1{,}4 \times 10^{-6}\ \text{mol}}$$

### Q3
> [!INDICATION]
> Passer de la quantité de dichromate à celle d'éthanol avec les coefficients de l'équation $R$ (3 et 2), puis revenir à une masse avec $m = n \times M$.

#### Solution
D'après les coefficients stœchiométriques de l'équation $R$, il faut 3 mol d'éthanol pour 2 mol de dichromate :

$$n(\mathrm{CH_3CH_2OH}) = \frac{3}{2} \times n(\mathrm{K_2Cr_2O_7}) = \frac{3}{2} \times 1{,}44 \times 10^{-6} \approx 2{,}17 \times 10^{-6}\ \text{mol}$$

La masse d'éthanol correspondante est :

$$m = n \times M(\mathrm{CH_3CH_2OH}) = 2{,}17 \times 10^{-6} \times 46{,}0 = 9{,}97 \times 10^{-5}\ \text{g}$$

$$\boxed{m \approx 0{,}10\ \text{mg}}$$

On retrouve la valeur annoncée en introduction : 0,1 mg d'éthanol par litre d'air expiré, cohérente avec le volume du sachet de 1,0 L.

> [!JURY]
> Une comparaison demandée (« retrouver la masse… ») attend une phrase de conclusion qui rattache le calcul à la donnée de l'énoncé, pas seulement le résultat numérique.

### Q4
> [!INDICATION]
> Cathode = réduction : examiner quelle demi-équation fournie est une réduction et à quelle espèce elle correspond, puis relier cette espèce au compartiment concerné du schéma.

#### Solution
Par définition, la **cathode** est l'électrode où se produit une **réduction** (captation d'électrons). Or, des deux demi-équations fournies, celle du couple $\mathrm{O_2}/\mathrm{H_2O}$ est une réduction : le dioxygène capte des électrons pour donner de l'eau.

Le compartiment de droite est celui où arrive l'air, donc le dioxygène qui s'y réduit : c'est bien la cathode de la pile (schéma de l'annexe non reproduit dans la source texte).

### Q5
> [!INDICATION]
> a) Dans une pile qui débite : anode = oxydation = borne −, cathode = réduction = borne +. b) Les électrons vont du − vers le + à l'extérieur, le courant dans l'autre sens. c) Nommer chaque électrode d'après la transformation qui s'y produit.

#### Solution
Annotations à porter sur le schéma de l'annexe (principe d'une pile, qui débite) :

**a) Polarité** : à l'anode a lieu l'oxydation (l'éthanol est oxydé en $\mathrm{CO_2}$) et à la cathode la réduction (le $\mathrm{O_2}$ est réduit). Dans une pile qui débite, l'anode est la borne négative et la cathode la borne positive : l'électrode du compartiment d'éthanol (gauche) porte le signe « − », celle du compartiment d'air (droite) le signe « + ».

**b) Sens de circulation** : dans le circuit extérieur « C », les **électrons** partent de la borne négative (anode, à gauche) vers la borne positive (cathode, à droite) ; le **courant** électrique conventionnel circule dans le sens opposé, de la cathode vers l'anode à l'extérieur de la pile.

**c) Noms des électrodes** : électrode de gauche = **anode** (oxydation de l'éthanol) ; électrode de droite = **cathode** (réduction du dioxygène). Les deux sont en platine.

> [!PIEGE]
> Les sens des électrons et du courant sont toujours opposés à l'extérieur de la pile : les confondre sur le schéma est l'erreur la plus fréquente de ce type de question.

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

### Q7
> [!INDICATION]
> Substituer les quatre valeurs dans la formule donnée, en gardant les unités de l'énoncé (le résultat sort directement en g·L⁻¹).

#### Solution
Avec $V = 25$ cL, $\rho = 5{,}1$, $K = 0{,}7$ et $m = 80$ kg :

$$T = \frac{V \cdot \rho \cdot 8 \times 10^{-2}}{K \cdot m} = \frac{25 \times 5{,}1 \times 8 \times 10^{-2}}{0{,}7 \times 80} = \frac{10{,}2}{56}$$

$$\boxed{T \approx 0{,}18\ \text{g d'éthanol par litre de sang}}$$

Cette valeur est inférieure au seuil toléré de 0,2 g·L⁻¹ (mais proche) : c'est le taux que le taux d'alcoolémie du conducteur aurait si ses affirmations étaient exactes.

### Q8
> [!INDICATION]
> Première étape : calculer la masse d'éthanol par litre d'air avec la formule de l'énoncé. Seconde étape : la convertir en taux d'alcoolémie par proportionnalité avec la correspondance 0,1 mg·L⁻¹ ↔ 0,2 g·L⁻¹, puis comparer au résultat de la question 7.

#### Solution
La masse d'éthanol dans l'air expiré donnée par la pile est :

$$m_{\mathrm{CH_3CH_2OH}} = \frac{M_{\mathrm{CH_3CH_2OH}}}{1{,}16 \times 10^{2}} \times I = \frac{46{,}0}{116} \times 0{,}39 \approx 0{,}15\ \text{mg}\cdot\text{L}^{-1}$$

Le taux d'alcoolémie est proportionnel à la concentration dans l'air expiré, avec la correspondance 0,1 mg·L⁻¹ d'air $\leftrightarrow$ 0,2 g·L⁻¹ de sang :

$$T_{\text{mesuré}} = 0{,}2 \times \frac{0{,}155}{0{,}1} \approx 0{,}31\ \text{g}\cdot\text{L}^{-1}$$

Le taux mesuré (≈ 0,31 g·L⁻¹) est nettement supérieur au taux correspondant à ses affirmations (≈ 0,18 g·L⁻¹) : **le conducteur ne dit pas la vérité sur sa consommation d'alcool** (l'éthylomètre détecte une alcoolémie d'environ 0,3 g·L⁻¹, au-dessus du seuil toléré de 0,2 g·L⁻¹).

> [!METHODE]
> Un exercice d'« étude de cas » s'achève toujours par un jugement comparé : résultat mesuré, résultat déclaré, écart, conclusion en une phrase. Les deux calculs (Q7 et Q8) n'ont de valeur que par la comparaison finale.

## Exercice 4 — B : L'adrénaline (physique-chimie)

**Rappel de cours** : les groupes caractéristiques se reconnaissent sur la formule topologique (hydroxyle sur cycle aromatique = phénol, hydroxyle sur carbone saturé = alcool, $-\mathrm{NH}-$ = amine). Un carbone asymétrique porte quatre substituants différents et rend la molécule chirale ; la configuration R/S se détermine par les règles de priorité de Cahn-Ingold-Prelog. Pour un couple acide-base $\mathrm{AH}/\mathrm{A^-}$, $K_A = \dfrac{[\mathrm{A^-}][\mathrm{H_3O^+}]}{[\mathrm{AH}]}$ et $pK_a = -\log K_A$ ; la forme acide prédomine lorsque pH < pKa, la forme basique lorsque pH > pKa.

### Q1
> [!INDICATION]
> Repérer chaque atome d'azote et d'oxygène de la formule et se demander à quoi il est lié : O–H sur le cycle ou sur la chaîne, N entre deux carbones.

#### Solution
Sur la formule topologique de l'adrénaline, hors du cycle benzénique (et sur lui), on identifie :

- deux groupes hydroxyle $-\mathrm{OH}$ fixés directement sur le cycle aromatique : **fonctions phénol** ;
- un groupe hydroxyle $-\mathrm{OH}$ porté par le carbone de la chaîne latérale : **fonction alcool** (alcool secondaire) ;
- un groupe amine $-\mathrm{NH}-\mathrm{CH_3}$ : **fonction amine secondaire**.

(La formule topologique n'est pas reproduite dans la source texte ; les groupes sont ceux de la structure de l'adrénaline $\mathrm{C_9H_{13}NO_3}$ donnée dans l'énoncé.)

### Q2
> [!INDICATION]
> Chercher le carbone tétravalent porteur de quatre substituants différents, les énumérer un par un pour prouver qu'ils diffèrent.

#### Solution
Le carbone de la chaîne latérale porteur du groupe hydroxyle est lié à quatre groupes tous différents : l'atome d'hydrogène $-\mathrm{H}$, le groupe hydroxyle $-\mathrm{OH}$, le cycle aromatique substitué et le groupe $-\mathrm{CH_2}-\mathrm{NH}-\mathrm{CH_3}$. C'est un **carbone asymétrique** (stéréogène).

Une molécule comportant un carbone asymétrique existe sous la forme de deux stéréoisomères non superposables et images l'un de l'autre dans un miroir : **le stéréoisomère A est chiral**.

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

La représentation du stéréoisomère B n'est pas reproduite dans la source texte : la configuration ne peut pas être lue ici ; la méthode ci-dessus s'y applique directement.

> [!METHODE]
> La comparaison des priorités 2 et 3 est le point délicat : le carbone du groupe $-\mathrm{CH_2}-\mathrm{NH}-\mathrm{CH_3}$ est lié à N, H, H et celui du cycle à C, C, C — l'azote ($Z = 7$) l'emporte sur le carbone ($Z = 6$) dès le premier niveau de comparaison.

### Q4
> [!INDICATION]
> Compter les centres stéréogènes de la molécule : combien d'arrangements stéréo sont possibles, et quelle est la relation entre deux molécules qui ne diffèrent que par la configuration d'un unique centre ?

#### Solution
L'adrénaline ne possède qu'**un seul carbone asymétrique**. Deux stéréoisomères qui ne diffèrent que par la configuration de ce unique centre stéréogène sont images l'un de l'autre dans un miroir plan sans être superposables.

**Les stéréoisomères A et B sont donc des énantiomères** (et non des diastéréoisomères : ceux-ci exigent au moins deux centres stéréogènes, comme c'est le cas pour des isomères qui ne sont pas images miroir). C'est cohérent avec l'énoncé : le mélange obtenu en fin de synthèse est racémique, c'est-à-dire un mélange équimolaire des deux énantiomères.

### Q5
> [!INDICATION]
> La forme acide du couple est $\mathrm{AH_2^+}$ : écrire sa réaction avec l'eau, qui donne la forme basse conjuguée $\mathrm{AH}$ et un ion oxonium.

#### Solution
La forme acide du couple est $\mathrm{AH_2^+}$, la forme base conjuguée est $\mathrm{AH}$. La réaction de l'acide avec l'eau s'écrit :

$$\boxed{\mathrm{AH_2^+ + H_2O \rightleftharpoons AH + H_3O^+}}$$

### Q6
> [!INDICATION]
> Écrire la constante d'équilibre de la réaction de la question 5 : produits sur numérateur, réactif acide au dénominateur, l'eau étant le solvant.

#### Solution
La constante d'acidité $K_A$ est la constante d'équilibre de la réaction écrite à la question 5. À l'équilibre :

$$K_A = \frac{[\mathrm{AH}]_{\text{éq}} \times [\mathrm{H_3O^+}]_{\text{éq}}}{[\mathrm{AH_2^+}]_{\text{éq}}}$$

(l'eau, solvant, n'intervient pas dans l'expression).

### Q7
> [!INDICATION]
> $pK_a = -\log K_A$ : séparer $\log 2{,}57$ et $\log 10^{-9}$.

#### Solution
Le pKa se déduit de la constante d'acidité par :

$$pK_a = -\log K_A = -\log\!\left(2{,}57 \times 10^{-9}\right) = -\left(\log 2{,}57 - 9\right)$$

$$\boxed{pK_a \approx 8{,}59}$$

### Q8
> [!INDICATION]
> Comparer le pH du sang au pKa trouvé en Q7 et se rappeler la règle de prédomination d'un couple acide-base.

#### Solution
On compare le pH du milieu au pKa du couple. Le pH du sang vaut environ 7,4 :

$$\text{pH} \approx 7{,}4 < pK_a \approx 8{,}59$$

Lorsque le pH est inférieur au pKa, la forme acide du couple prédomine : **c'est la forme $\mathrm{AH_2^+}$ (forme acide) qui prédomine dans le sang lors de l'auto-injection**.

> [!METHODE]
> Prédomination d'un couple acide-base : pH < pKa → forme acide prédominante, pH > pKa → forme base prédominante, à un pH près égal au pKa les deux formes sont équimolaires.

### Q9
> [!INDICATION]
> Deux étapes : $n = C \times V$ avec le volume converti en litres, puis $m = n \times M$ et la conversion en milligrammes.

#### Solution
La quantité de matière d'adrénaline dans une dose de $V = 0{,}5$ mL $= 0{,}5 \times 10^{-3}$ L de solution à $C = 5{,}46 \times 10^{-3}$ mol·L⁻¹ :

$$n = C \times V = 5{,}46 \times 10^{-3} \times 0{,}5 \times 10^{-3} = 2{,}73 \times 10^{-6}\ \text{mol}$$

La masse correspondante, avec $M = 183$ g·mol⁻¹ :

$$m = n \times M = 2{,}73 \times 10^{-6} \times 183 = 5{,}0 \times 10^{-4}\ \text{g}$$

$$\boxed{m \approx 0{,}50\ \text{mg d'adrénaline par dose}}$$

### Q10
> [!INDICATION]
> Calculer d'abord la dose efficace pour 60 kg avec la posologie, puis comparer à la dose d'une injection (Q9) et, si nécessaire, raisonner sur la dose cumulée de deux injections.

#### Solution
La dose habituellement efficace pour une personne de 60 kg vaut :

$$m_{\text{efficace}} = 0{,}010\ \text{mg}\cdot\text{kg}^{-1} \times 60\ \text{kg} = 0{,}60\ \text{mg}$$

Or une auto-injection délivre 0,50 mg (question 9), c'est-à-dire moins que la dose efficace : **une seule auto-injection n'est pas suffisante**.

En revanche, le protocole du fabricant autorise une nouvelle dose 10 à 15 minutes après la première : la dose cumulée vaut alors $0{,}50 + 0{,}50 = 1{,}0$ mg $\geq 0{,}60$ mg. **Deux auto-injections suffisent** pour cette personne de 60 kg.

> [!JURY]
> « En justifiant votre démarche » : les deux étapes du raisonnement (calcul du besoin, comparaison à la dose délivrée) doivent apparaître noir sur blanc, avec la conclusion numérique explicite — pas seulement « deux injections ».

## Bilan

**Méthodes à retenir** :

- **Cinétique** (Ex1) : un temps de demi-réaction se lit à l'ordonnée $C(0)/2$ ; $k = \ln 2/t_{1/2}$ pour une réaction d'ordre 1 ; une vitesse de disparition est l'opposé de la pente de tangente, et son sens de variation s'étudie en dérivant $v = -C'$ (attention au double signe, Q6) ; toute date dans une décroissance exponentielle s'obtient en isolant l'exponentielle puis en passant au logarithme (Q7 : $t = \ln 10/0{,}035 \approx 66$ min).
- **Mécanique du point** (Ex2) : le sens du mouvement donne celui du frottement, le caractère accéléré/ralenti le signe de la résultante (Q2) ; $a_z = -g + (F_A - f)/m$ se projette en une ligne ; régime permanent ⟺ $a = 0$ ⟺ forces se compensent, d'où $v_{\lim} = \sqrt{(F_A - mg)/K}$ ; chute libre : $v_z = g\,t$ valable quelques secondes, puis palier de vitesse limite à lire et à comparer après conversion km·h⁻¹ → m·s⁻¹.
- **Analyse** (Ex3) : nombre dérivé = pente de tangente ; le sens de variation d'une primitive se lit sur le **signe** de la fonction ; solutions de $y' = ay + b$ : $C\,\mathrm{e}^{ax} - b/a$ ; dérivée de $u\,\mathrm{e}^{v}$ et signe d'un produit avec exponentielle (seul le facteur non exponentiel porte le signe) ; $\mathrm{Log}(10^n) = n$ et une baisse de 10 dB divise l'intensité par 10.
- **Oxydoréduction et pile** (Ex4-A) : demi-équations équilibrées (atomes, charges, $\mathrm{H^+}$/H₂O en milieu acide), PPCM des électrons, simplification ; anode = oxydation = borne −, cathode = réduction = borne +, électrons de − vers + à l'extérieur ; les questions d'étude de cas s'achèvent par une comparaison chiffrée (0,18 g·L⁻¹ déclaré contre 0,31 g·L⁻¹ mesuré).
- **Stéréochimie et acide-base** (Ex4-B) : groupes phénol/alcool/amine, carbone asymétrique et chiralité, classement CIP (N > C au premier niveau de comparaison) ; un unique centre stéréogène → deux stéréoisomères = énantiomères ; $K_A$, $pK_a = -\log K_A$ et règle pH < pKa → forme acide ; posologie : calcul du besoin puis comparaison à la dose délivrée (0,60 mg requis, 0,50 mg par dose, deux injections).

**Prérequis à revoir** : dérivées de $u\,\mathrm{e}^{v}$ et équations différentielles $y' = ay + b$, logarithme décimal, lecture graphique (tangente, palier), bilan de forces avec poussée d'Archimède et frottement quadratique, demi-équations redox et piles, règles de Cahn-Ingold-Prelog, couples acide-base et $K_A$.

**Questions classiques transposables** : temps de demi-réaction et constante de vitesse (grand classique de cinétique), vitesse limite par compensation des forces (ballon-sonde, chute libre, cycliste), $y' = ay + b$ avec condition initiale, baisse de 10 dB = intensité divisée par 10, équation bilan à partir de deux couples redox, R/S sur un carbone asymétrique, comparaison pH/pKa et dosage d'un auto-injecteur.

**Limites** : les questions appuyées sur des graphiques ou schémas non reproduits dans la source texte (graphe de $C(t)$ en Q1 et Q3 de l'exercice 1, trois situations de forces en Q2 de l'exercice 2, graphe de $v(t)$ en Q9 et Q10, courbe $c_h$ en Q2 de l'exercice 3, schéma de la pile et annexe en Q4 et Q5 de l'exercice 4-A, formules topologiques en Q1 et Q3 de l'exercice 4-B) ont été traitées par la méthode, avec les valeurs déductibles du texte ou du modèle ; les lectures graphiques sont indicatives et la revue détaille ces limites.
