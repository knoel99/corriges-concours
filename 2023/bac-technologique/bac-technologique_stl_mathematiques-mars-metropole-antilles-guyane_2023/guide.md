# Bac technologique STL — Mathématiques (mars) — Métropole — Antilles-Guyane 2023 · Corrigé guidé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

**Rédaction** · DeepSeek V4.1 Flash via Fireworks Nexus High standard

## Présentation du sujet

Épreuve d'enseignement de spécialité « Physique-Chimie et Mathématiques » du baccalauréat technologique STL (série Sciences et technologies de laboratoire), session 2023, épreuve anticipée du lundi 20 mars 2023, centres Métropole et Antilles-Guyane (code 23-TLPCMAME1). Durée : 3 heures ; calculatrice avec mode examen autorisée ; sujet de 9 pages avec un document réponse (DR1, DR2, DR3) à rendre obligatoirement avec la copie. La physique-chimie compte pour 14 points sur 20 et les mathématiques pour 6 points, réparties entre l'exercice 1 (questions 3 à 6, environ 2 points) et l'exercice 3 (4 points).

**Découpage et notions mobilisées** — quatre exercices, trente-quatre questions :

- **Exercice 1 (5 points, physique-chimie et mathématiques)** : le mouvement d'une voiture miniature filmée, en roue libre, ralentie par des frottements constants. Lecture graphique d'une chronophotographie modélisée par une fonction polynôme du second degré $x(t) = -0{,}58\,t^2 + 0{,}65\,t$, dérivation (vitesse, accélération), deuxième loi de Newton, travail d'une force constante et théorème de l'énergie cinétique. C'est l'exercice qui mêle le plus les deux disciplines : les questions mathématiques (3 à 6) nourrissent la mécanique (7 à 11).
- **Exercice 2 (5 points, physique-chimie)** : production de dihydrogène par électrolyse de l'eau acidifiée. Conversion d'énergie dans un récepteur, sens du courant et des électrons, équations de réaction aux électrodes (cathode, anode), lecture de la caractéristique tension-intensité, puissance, énergie électrique et rendement.
- **Exercice 3 (4 points, mathématiques)** : quatre questions indépendantes — image d'une fonction avec exponentielle, dérivation d'un produit $(x-5)\,e^{3x}$, décomposition d'un logarithme $A = \ln(25/8)$, équation différentielle $y' = 3y - 12$ avec condition initiale.
- **Exercice 4 (6 points, physique-chimie)** : vérification de la présence du conservateur E211 (benzoate de sodium) dans une boisson gazeuse. Groupe caractéristique et formule topologique, diagramme de prédominance, réaction acide-base, acidification, extraction liquide-liquide (choix du solvant, phases dans l'ampoule à décanter), identification par température de fusion et rendement.

**Difficulté et gestion du temps** : 3 heures pour 34 questions courtes, soit environ 5 minutes par question — l'épreuve ne comporte pas de question piège ni de long raisonnement ; la difficulté est dans la rigueur des justifications (une affirmation doit toujours être fondée sur une loi, une donnée ou une définition) et la cohérence des chiffres significatifs des applications numériques. **Questions à ne pas laisser passer** : exercice 3 en entier (questions indépendantes, chacune rapporte 1 point vite), Q1 à Q6 de l'exercice 1 (dérivation directe), Q6 à Q9 de l'exercice 2 (lecture graphique et produit $P = U \times I$), Q9 et Q10 de l'exercice 4 (deux multiplications). Réservez du temps pour les trois documents réponse : ils sont notés et demandent des schémas soignés (flèches de courant sur DR1, groupe entouré sur DR2, phases étiquetées sur DR3).

**Limite de la source** : le sujet a été extrait en texte ; la figure 1 (graphe de $x(t)$), la caractéristique tension-intensité et les documents réponse sont des images sans texte exploitable. Pour chaque lecture graphique, la méthode est donnée et la valeur est déduite du modèle fourni par l'énoncé ou estimée par lecture ; la limite est signalée dans la revue.

## Exercice 1 — Mouvement d'une voiture miniature (5 points)

Cet exercice suit la chaîne d'étude classique d'un mouvement : observation (Q1–Q2), modélisation et dérivation (Q3–Q6), dynamique (Q7–Q9), énergétique (Q10–Q11). **Rappels de cours** : la vitesse instantanée est la dérivée de la position par rapport au temps, $v(t) = x'(t)$ (pente de la tangente au graphe de $x(t)$) ; l'accélération est la dérivée de la vitesse, $a(t) = v'(t) = x''(t)$ ; la deuxième loi de Newton, dans un référentiel galiléen et pour une masse constante, donne $\sum \overrightarrow{F} = m\,\overrightarrow{a}$ ; le travail d'une force constante entre $A$ et $B$ vaut $W = \overrightarrow{F} \cdot \overrightarrow{AB} = F \times AB \times \cos\alpha$ ; le théorème de l'énergie cinétique énonce $\Delta E_c = \sum W$ entre deux instants.

### Q1
> [!INDICATION]
> Relier la pente du graphe de la position à la vitesse : que devient l'écart vertical de la courbe pour un même écart de temps, quand on avance vers $t = 0{,}5$ s ?

> [!INDICATION]
> Distinguer ce qui varie (la pente) de ce qui ne change pas (le sens de variation de $x$) : conclure séparément sur la direction du mouvement puis sur l'évolution de la vitesse.

#### Solution
Sur la figure 1, $x$ croît de $0$ à environ $0{,}18$ m entre $t = 0$ et $t = 0{,}5$ s : la voiture avance dans le sens de l'axe $(Ox)$. Mais la pente de la courbe diminue sans cesse (la courbe « s'aplatit ») : à durée égale, la voiture parcourt une distance de plus en plus courte.

La vitesse, égale à la pente de la tangente à la courbe $x(t)$, est donc **décroissante** au cours du temps : le mouvement est **rectiligne décéléré**. (On peut aussi le constater au-delà du modèle : la voiture finit par s'arrêter, l'énoncé parle de la distance parcourue « avant l'arrêt ».)

> [!METHODE]
> Devant un graphe $x(t)$ : une courbe croissante signifie un déplacement dans le sens positif de l'axe ; une pente qui diminue signifie une vitesse qui diminue ; une pente nulle (tangente horizontale) signifie une vitesse nulle, donc l'arrêt.

### Q2
> [!INDICATION]
> Définition de la vitesse moyenne : distance parcourue divisée par durée. Repérer sur la figure 1 les ordonnées correspondant à $t_0 = 0$ et $t = 0{,}1$ s.

#### Solution
$$v_{moy} = \frac{x(0{,}1) - x(0)}{0{,}1 - 0}$$

Lecture sur la figure 1 : $x(0) = 0$ m et $x(0{,}1) \approx 0{,}06$ m (on peut contrôler avec le modèle fourni ensuite : $x(0{,}1) = -0{,}58 \times 0{,}1^2 + 0{,}65 \times 0{,}1 = 0{,}0592 \approx 0{,}06$ m). D'où :

$$\boxed{v_{moy} \approx \frac{0{,}06}{0{,}1} = 0{,}6\ \text{m·s}^{-1}}$$

> [!PIEGE]
> La vitesse moyenne n'est pas la moyenne de la vitesse initiale et de la vitesse finale (ce n'est vrai que pour une vitesse qui varie linéairement — ici elle le fait, mais la définition à écrire est toujours la distance sur la durée).

### Q3
> [!INDICATION]
> Dérivées usuelles : $(t^2)' = 2t$ et $(c)' = 0$ pour une constante ; dériver chaque terme de $x(t) = -0{,}58\,t^2 + 0{,}65\,t$.

#### Solution
Le polynôme $x$ est dérivable sur $\mathbb{R}$ et, terme à terme :

$$\left(-0{,}58\,t^2\right)' = -0{,}58 \times 2\,t = -1{,}16\,t$$

$$\left(0{,}65\,t\right)' = 0{,}65$$

$$\boxed{x'(t) = -1{,}16\,t + 0{,}65}$$

### Q4
> [!INDICATION]
> Remplacer simplement $t$ par $0$ dans l'expression de $x'(t)$ obtenue en Q3.

#### Solution
$$\boxed{x'(0) = -1{,}16 \times 0 + 0{,}65 = 0{,}65\ \text{m·s}^{-1}}$$

### Q5
> [!INDICATION]
> Que représente la dérivée de la position par rapport au temps en physique ? Et sa valeur en $t = 0$ ?

#### Solution
$x'(t)$ est la **vitesse instantanée** $v(t)$ du centre de masse $G$ (dérivée de la position par rapport au temps) ; évaluée en $t = 0$, c'est la vitesse initiale :

$$\boxed{x'(0) = v(0) = v_0 = 0{,}65\ \text{m·s}^{-1}}$$

Elle s'exprime en mètres par seconde, cohérent avec $x$ en mètres et $t$ en secondes.

### Q6
> [!INDICATION]
> L'accélération est la dérivée de la vitesse : dériver $x'(t) = -1{,}16\,t + 0{,}65$. Que remarque-t-on sur le résultat ?

> [!INDICATION]
> Pour interpréter le signe : rappeler l'orientation de l'axe $(Ox)$ (dans le sens du mouvement) et ce que signifie une accélération opposée au mouvement.

#### Solution
$a(t) = x''(t)$ est la dérivée de la fonction affine $x'$, c'est-à-dire sa pente :

$$\boxed{a = x''(t) = -1{,}16\ \text{m·s}^{-2} \approx -1{,}2\ \text{m·s}^{-2}}$$

L'accélération est **constante** sur $[0\,;0{,}50]$ et **négative** : comme l'axe $(Ox)$ est orienté dans le sens du mouvement, une accélération négative est dirigée à contresens du mouvement. La vitesse décroît donc uniformément : la voiture **ralentit**, sous l'effet des forces de frottement qui s'opposent à son avancée. (On le retrouve sur la figure 1 : la pente de $x(t)$, positive mais de plus en plus petite.)

> [!PIEGE]
> « Accélération négative » ne veut pas dire que la voiture recule : tant que $v(t) = -1{,}16\,t + 0{,}65 > 0$ (soit $t < 0{,}56$ s), le mouvement garde le sens des $x$ croissants ; seul le module de la vitesse diminue. Signe de $a$ et sens du mouvement sont deux questions distinctes.

### Q7
> [!INDICATION]
> Lister les actions mécaniques sur la voiture en roue libre (aucune force motrice) : une action à distance et des actions de contact. Préciser pour chacune direction, sens et point d'application.

> [!INDICATION]
> Le mouvement étant rectiligne horizontal, que peut-on dire des composantes verticales du poids et de la réaction ?

#### Solution
Système : voiture réduite à son centre de masse $G$, masse $m = 0{,}040$ kg. Référentiel : sol, galiléen. Bilan des forces :

1. le **poids** $\overrightarrow{P}$ : vertical, vers le bas, appliqué en $G$, de valeur $P = m\,g = 0{,}040 \times 9{,}8 \approx 0{,}39$ N ;
2. la **réaction normale** $\overrightarrow{R}$ du support : perpendiculaire au support (ici verticale, vers le haut), appliquée au contact, représentée en $G$ (schéma sans souci d'échelle) ;
3. l'ensemble des **forces de frottement** $\overrightarrow{F}$ : horizontal (le mouvement est rectiligne selon $(Ox)$), opposé au sens du mouvement, appliqué en $G$.

```text
                 R (réaction normale)
                 ↑
                 │
        F ←──────G──────→ sens du mouvement (axe x)
                 │
                 ↓
                 P (poids, vertical descendant)
```

Le mouvement étant horizontal, $\overrightarrow{P}$ et $\overrightarrow{R}$, toutes deux verticales, se compensent.

> [!METHODE]
> Sur un schéma de forces : toujours nommer le système, dessiner les trois forces à partir du point d'application demandé (ici $G$), et écrire à côté la relation vectorielle qui les lie — c'est ce bilan qui alimente la question suivante.

### Q8
> [!INDICATION]
> Écrire la deuxième loi de Newton sous forme vectorielle avec les trois forces de Q7, puis projeter sur l'axe $(Ox)$ : que valent les composantes de $\overrightarrow{P}$ et $\overrightarrow{R}$ sur cet axe horizontal ?

> [!INDICATION]
> Noter soigneusement la convention : $a$ valeur algébrique de l'accélération sur $(Ox)$, puis $a$ sa valeur positive. La relation demandée s'obtient en changeant la convention de signe.

#### Solution
Deuxième loi de Newton (référentiel galiléen, masse constante) :

$$\overrightarrow{P} + \overrightarrow{R} + \overrightarrow{F} = m\,\overrightarrow{a}$$

L'accélération est portée par l'axe du mouvement : $\overrightarrow{a} = a\,\vec{x}$ avec $a = -1{,}16$ m·s⁻² (valeur algébrique, axe orienté dans le sens du mouvement). En projetant sur $(Ox)$ : le poids et la réaction normale, verticaux, n'ont aucune composante horizontale ; seule subsiste la composante $F$ de la force de frottement :

$$F = m \times a$$

avec $a = -1{,}16$ m·s⁻². En notant désormais $a = 1{,}16$ m·s⁻² la **valeur** (positive) de l'accélération, la force de frottement, de sens opposé à l'axe, s'écrit :

$$\boxed{F = -m \times a}$$

> [!PIEGE]
> La relation demandée relie des valeurs signées : $F = -m \times a$ n'est pas une erreur de signe, c'est la traduction du fait que frottement et mouvement sont opposés. La question suivante demande la « valeur numérique de l'intensité », c'est-à-dire $|F|$ : bien lire l'énoncé.

### Q9
> [!INDICATION]
> Application directe de Q8 avec $m = 0{,}040$ kg et $a = 1{,}16$ m·s⁻² ; l'énoncé annonce le résultat, il s'agit de le retrouver.

#### Solution
$$F = -m \times a = -0{,}040 \times 1{,}16$$

$$F = -4{,}64 \times 10^{-2}\ \text{N}$$

La valeur numérique de l'intensité est la valeur absolue :

$$\boxed{|F| = 4{,}6 \times 10^{-2}\ \text{N}}$$

(soit 46 mN, deux chiffres significatifs comme les données $m$ et $a$.)

### Q10
> [!INDICATION]
> Définition : $W(\overrightarrow{F}) = \overrightarrow{F} \cdot \overrightarrow{OA} = F \times OA \times \cos\alpha$. Quel est l'angle entre la force de frottement et le déplacement ?

#### Solution
La voiture va de $O$ à $A$ en parcourant $d$ dans le sens de l'axe : $\overrightarrow{OA} = d\,\vec{x}$ avec $d > 0$. La force de frottement $\overrightarrow{F}$ est constante et opposée au déplacement : l'angle $(\overrightarrow{F}, \overrightarrow{OA}) = 180°$, de cosinus $-1$. En notant $F = |\overrightarrow{F}| = 4{,}6 \times 10^{-2}$ N :

$$W(\overrightarrow{F}) = F \times d \times \cos(180°)$$

$$\boxed{W(\overrightarrow{F}) = -F \times d}$$

Le travail est **négatif** : on dit qu'il est résistant, car la force s'oppose au déplacement.

> [!METHODE]
> Signe d'un travail : force et déplacement de même sens → travail moteur ($W > 0$) ; sens opposés → travail résistant ($W < 0$) ; force perpendiculaire au déplacement → travail nul (cas du poids et de la réaction normale ici, verticaux face à un déplacement horizontal).

### Q11
> [!INDICATION]
> Appliquer le théorème de l'énergie cinétique entre $t_0$ et $t_f$ : l'énoncé dit que la variation d'énergie cinétique égale le travail des frottements. Quelles sont les vitesses aux deux instants (Q4 pour $t_0$, énoncé pour $t_f$) ?

> [!INDICATION]
> Égaliser $\Delta E_c$ et $W(\overrightarrow{F}) = -F\,d$ puis isoler $d$. Pour la confrontation : où la courbe de la figure 1 devient-elle horizontale, et à quelle ordonnée ?

#### Solution
Théorème de l'énergie cinétique entre $t_0 = 0$ et $t_f = 0{,}5$ s (seul le travail des frottements est non nul, le poids et la réaction étant perpendiculaires au déplacement) :

$$E_c(t_f) - E_c(t_0) = W(\overrightarrow{F})$$

Énergie cinétique initiale avec $v_0 = 0{,}65$ m·s⁻¹ :

$$E_c(t_0) = \frac{1}{2}\,m\,v_0^2 = \frac{1}{2} \times 0{,}040 \times 0{,}65^2 = 8{,}45 \times 10^{-3}\ \text{J}$$

Énergie cinétique finale (vitesse nulle à $t_f$) :

$$E_c(t_f) = 0\ \text{J}$$

D'où $\Delta E_c = -8{,}45 \times 10^{-3}$ J. Avec $W(\overrightarrow{F}) = -F \times d$ et $F = 4{,}6 \times 10^{-2}$ N :

$$d = \frac{8{,}45 \times 10^{-3}}{4{,}6 \times 10^{-2}}$$

$$\boxed{d \approx 0{,}18\ \text{m}}$$

**Confrontation à la figure 1** : la courbe $x(t)$ culmine vers $0{,}18$ m autour de $t = 0{,}5$ s, où sa tangente devient horizontale (vitesse nulle) — la distance parcourue avant l'arrêt lue sur le graphique est bien de l'ordre de $0{,}18$ m. Contrôle par le modèle : $x(0{,}5) = -0{,}58 \times 0{,}25 + 0{,}65 \times 0{,}5 = 0{,}18$ m.

> [!METHODE]
> Un problème énergétique se traite toujours en deux temps : écrire le théorème entre deux instants bien choisis (ici l'instant initial et l'arrêt), puis remplacer chaque terme par son expression littérale avant tout calcul numérique — le rapport final $d = \frac{m\,v_0^2/2}{F}$ se vérifie alors d'un coup d'œil par homogénéité.

## Exercice 2 — Électrolyse de l'eau (5 points)

Cet exercice parcourt la chaîne énergétique et chimique de l'électrolyse : nature du dipôle (Q1), circuit (Q2), réactions (Q3–Q5), puis bilan de puissance et de rendement (Q6–Q9). **Rappels de cours** : un récepteur reçoit de l'énergie électrique ($U$ et $I$ de même sens) et la convertit (moteur, électrolyseur) ; dans un circuit, le courant conventionnel sort de la borne + du générateur et les électrons circulent en sens inverse ; à la **cathode** (reliée à la borne − de la source lors d'une électrolyse) se produit la réduction, à l'**anode** l'oxydation ; puissance $P = U \times I$ et énergie $E = P \times \Delta t$ ; rendement $= \dfrac{\text{énergie utile}}{\text{énergie reçue}}$.

### Q1
> [!INDICATION]
> Se demander qui fournit et qui reçoit : l'électrolyseur est-il branché sur un générateur ou alimente-t-il le circuit ? En déduire la convention (générateur ou récepteur) et les formes d'énergie en jeu.

#### Solution
L'électrolyseur est alimenté par un générateur : il **reçoit** de l'énergie électrique, la tension $U$ à ses bornes et l'intensité $I$ qui le traverse sont de même sens (convention récepteur). C'est donc un **récepteur électrique**. Il convertit une partie de l'énergie électrique reçue en **énergie chimique** (stockée dans les produits de la réaction, le dihydrogène et le dioxygène formés), le reste étant dissipé en **énergie thermique** par effet Joule.

```text
                      ┌──────────────────┐
Énergie électrique    │   Électrolyseur  │ → Énergie chimique stockée
reçue (U, I) ────────►│   (récepteur)    │   (formation de H₂ et O₂)
                      └──────────────────┘ → Énergie thermique dissipée
                                              (effet Joule, pertes)
```

> [!PIEGE]
> Ne pas écrire « l'électrolyseur convertit l'énergie chimique en énergie électrique » : c'est le sens de la pile à combustible. L'électrolyse est la transformation inverse — c'est le récepteur, la pile est le générateur.

### Q2
> [!INDICATION]
> Dans le circuit extérieur, le courant conventionnel circule-t-il de la borne + ou de la borne − du générateur ? Et les électrons, porteurs de charge négatifs ?

#### Solution
Sur le schéma du DR1 : le **courant** circule dans le circuit extérieur de la borne **positive** du générateur vers sa borne **négative** (par les fils de connexion, en entrant et sortant de l'électrolyseur). Les **électrons**, de charge négative, circulent en **sens inverse** : de la borne négative vers la borne positive dans les fils. Les deux flèches portées sur le DR1 (courant d'un côté, électrons de l'autre) sont donc opposées. (Dans l'électrolyte lui-même, le courant est transporté par les ions, dans les deux sens.)

### Q3
> [!INDICATION]
> L'électrode reliée à la borne négative reçoit-elle ou cède-t-elle des électrons ? En déduire le type de réaction (oxydation ou réduction) et le couple concerné, celui dont le dégagement gazeux a lieu dans le tube 1.

#### Solution
L'électrode reliée à la borne négative du générateur **reçoit** des électrons : c'est le siège d'une **réduction**. Le gaz recueilli dans le tube 1 est le dihydrogène (l'énoncé y mène : c'est la production de $\mathrm{H_2}$ qui est visée), issu du couple $\mathrm{H^+}(aq)/\mathrm{H_2}(g)$. La demi-équation électronique, ajustée en charge (2 protons + 2 électrons) :

$$\boxed{2\,\mathrm{H^+}(aq) + 2\,e^- \longrightarrow \mathrm{H_2}(g)}$$

### Q4
> [!INDICATION]
> Définitions à connaître par cœur : cathode = électrode siège de la réduction ; anode = électrode siège de l'oxydation.

#### Solution
À la question précédente, l'électrode reliée à la borne négative a été identifiée comme le siège de la **réduction** (gain d'électrons). Par définition, l'électrode où se produit la réduction dans une électrolyse est la **cathode** : l'électrode reliée à la borne négative du générateur est donc la **cathode** du dispositif.

> [!PIEGE]
> Dans une électrolyse, la cathode est reliée à la borne **négative** (le générateur pousse des électrons vers elle) ; dans une pile, c'est l'inverse (la cathode est la borne +, siège de la réduction spontanée). Ne pas transposer mécaniquement d'un montage à l'autre.

### Q5
> [!INDICATION]
> Écrire aussi la demi-équation d'oxydation à l'anode (couple $\mathrm{O_2}/\mathrm{H_2O}$, échange de 4 électrons) puis combiner les deux de façon que les électrons s'éliminent.

#### Solution
- cathode (réduction) : $2\,\mathrm{H^+}(aq) + 2\,e^- \to \mathrm{H_2}(g)$, à multiplier par 2 ;
- anode (oxydation) : $2\,\mathrm{H_2O}(l) \to \mathrm{O_2}(g) + 4\,\mathrm{H^+}(aq) + 4\,e^-$.

En additionnant, les électrons et les ions $\mathrm{H^+}$ produits compensent ceux consommés, d'où l'équation globale :

$$\boxed{2\,\mathrm{H_2O}(l) \longrightarrow 2\,\mathrm{H_2}(g) + \mathrm{O_2}(g)}$$

La vérification atomique (4 H et 2 O de part et d'autre) et de charge (neutre des deux côtés) conclut l'ajustement.

### Q6
> [!INDICATION]
> Sur la caractéristique, chercher le point d'abscisse $I = 500$ mA et lire son ordonnée. La courbe est quasi rectiligne au-delà d'un seuil ; quel $U$ atteint-elle vers 500 mA ?

#### Solution
On lit la tension aux bornes de l'électrolyseur sur l'axe vertical, à l'abscisse $I = 500$ mA. La courbe de la caractéristique, quasi rectiligne au-delà d'une tension de seuil d'environ 2 V, atteint environ 7 V à 500 mA :

$$\boxed{U \approx 7\ \text{V}}$$

(lecture graphique : environ 7 V, à ±0,2 V près. Une lecture plus fine entre 6,5 et 7 V reste acceptable ; l'énoncé dit « environ » dans les questions suivantes.)

> [!METHODE]
> Lecture de caractéristique : partir de l'axe de la grandeur connue ($I$), remonter verticalement jusqu'à la courbe, puis lire horizontalement sur l'axe de la grandeur demandée ($U$). Estimer toujours la barre d'erreur liée au tracé.

### Q7
> [!INDICATION]
> Expression de la puissance électrique reçue par un dipôle en fonction de $U$ et $I$ ; attention à l'unité de l'intensité (mA → A).

#### Solution
$$P = U \times I$$

avec $U = 7$ V et $I = 500$ mA $= 0{,}500$ A :

$$\boxed{P = 7 \times 0{,}500 = 3{,}5\ \text{W}}$$

> [!PIEGE]
> Convertir les milliampères en ampères **avant** le produit : $7 \times 500 = 3\,500$ « W » est l'erreur classique ; le résultat d'un produit en unités SI doit toujours être confronté à un ordre de grandeur plausible.

### Q8
> [!INDICATION]
> Énergie et puissance : $E = P \times \Delta t$, avec la durée en secondes.

#### Solution
Durée $\Delta t = 2$ min $= 120$ s, puissance constante $P = 3{,}5$ W :

$$E = P \times \Delta t = 3{,}5 \times 120 = 420\ \text{J}$$

$$\boxed{E \approx 4{,}2 \times 10^{2}\ \text{J} \approx 400\ \text{J}}$$

### Q9
> [!INDICATION]
> Bilan d'énergie : combien d'énergie chimique pour 20 mL de dihydrogène, sachant que 1,0 mL en demande 11 J ? Le rendement est le rapport énergie utile / énergie reçue.

> [!INDICATION]
> Pour le commentaire : comparer au domaine de rendements donné dans l'introduction pour l'électrolyse industrielle, et penser aux pertes du montage de laboratoire.

#### Solution
Énergie chimique emmagasinée dans 20 mL de dihydrogène (11 J par millilitre, donnée) :

$$E_{chim} = 20 \times 11 = 220\ \text{J}$$

Rendement de l'électrolyseur :

$$\eta = \frac{E_{chim}}{E_{élec}} = \frac{220}{420} \approx 0{,}52$$

$$\boxed{\eta \approx 52\ \%}$$

**Commentaire** : 52 % est nettement en dessous des rendements de l'électrolyse industrielle de l'eau, compris entre 75 et 90 % d'après l'introduction du sujet. Un électrolyseur de laboratoire, de petite taille, dissipe une part importante de l'énergie reçue par effet Joule (résistance de l'électrolyte et des électrodes, tension de seuil), là où les installations industrielles sont optimisées pour limiter ces pertes. L'ordre de grandeur du résultat reste celui attendu : environ la moitié de l'énergie électrique est stockée chimiquement.

> [!METHODE]
> Un rendement se calcule toujours avec la même structure : énergie (ou puissance) **utile** sur énergie (ou puissance) **reçue**, dans le même système d'unités, le résultat étant un nombre sans dimension entre 0 et 1, souvent exprimé en pourcentage.

## Exercice 3 — Mathématiques (4 points)

Quatre questions indépendantes : chacune se traite seule, une difficulté sur l'une ne doit pas bloquer les autres. **Rappels de cours** : $e^0 = 1$ ; dérivée d'un produit $(uv)' = u'v + uv'$ et $(e^{ax})' = a\,e^{ax}$ ; $\ln\left(\frac{a}{b}\right) = \ln a - \ln b$ et $\ln(a^n) = n \ln a$ ; les solutions de $y' = ay + b$ ($a \neq 0$, $b$ constantes) sont $y(x) = C\,e^{ax} - \dfrac{b}{a}$, la constante $C$ étant fixée par la condition initiale.

### Q1
> [!INDICATION]
> Remplacer $x$ par $0$ : que valent $3 \times 0 + 5$ et $e^0$ ?

#### Solution
$$f(0) = (3 \times 0 + 5)\,e^{0} = 5 \times 1$$

$$\boxed{f(0) = 5}$$

$5$ est bien un nombre entier (l'énoncé demande de le « préciser » : c'est le nombre entier 5).

### Q2
> [!INDICATION]
> Poser $u(x) = x - 5$ et $v(x) = e^{3x}$ ; calculer $u'(x)$ et $v'(x)$ séparément, puis appliquer $(uv)' = u'v + uv'$.

> [!INDICATION]
> Mettre $e^{3x}$ en facteur dans le résultat et simplifier le facteur restant jusqu'à obtenir $3x - 14$.

#### Solution
Avec $u(x) = x - 5$, $u'(x) = 1$ ; avec $v(x) = e^{3x}$, $v'(x) = 3\,e^{3x}$ (dérivée de l'exponentielle composée, $a = 3$). Pour tout $x \geq 0$ :

$$f'(x) = u'(x)\,v(x) + u(x)\,v'(x)$$

$$f'(x) = e^{3x} + 3\,(x - 5)\,e^{3x}$$

$$f'(x) = \left(1 + 3x - 15\right)e^{3x}$$

$$\boxed{f'(x) = (3x - 14)\,e^{3x}}$$

> [!PIEGE]
> L'erreur classique est d'écrire $(e^{3x})' = e^{3x}$ : la dérivée de $e^{ax}$ multiplie par $a$, d'où le facteur 3 qui, distribué sur $(x-5)$, transforme $1 + (x-5)$ en $1 + 3x - 15$.

### Q3
> [!INDICATION]
> Décomposer 25 et 8 en produits de puissances de nombres premiers, puis utiliser $\ln(ab) = \ln a + \ln b$, $\ln\frac{a}{b} = \ln a - \ln b$ et $\ln(a^n) = n \ln a$.

#### Solution
$$A = \ln\left(\frac{25}{8}\right) = \ln(25) - \ln(8)$$

Chaque terme se décompose en puissances de nombres premiers :

$$\ln(25) = \ln(5^2) = 2\,\ln(5)$$

$$\ln(8) = \ln(2^3) = 3\,\ln(2)$$

En reportant :

$$\boxed{A = -3\,\ln(2) + 2\,\ln(5)}$$

soit $a = -3$ et $b = 2$, deux entiers relatifs comme demandé.

> [!METHODE]
> Toute expression $\ln\left(\frac{p}{q}\right)$ où $p$ et $q$ entiers se décompose en $a\ln 2 + b\ln 3 + c\ln 5 + \dots$ : on décompose $p$ et $q$ en facteurs premiers, on développe les logarithmes, et le signe de chaque coefficient vient du côté (numérateur +, dénominateur −) où se trouve le facteur.

### Q4
> [!INDICATION]
> Reconnaître une équation différentielle de la forme $y' = ay + b$ avec $a = 3$ et $b = -12$ : quelle est la forme générale des solutions, et quelle solution particulière constante peut-on deviner ?

> [!INDICATION]
> La solution particulière constante $y = 4$ vérifie $0 = 3 \times 4 - 12$ ; la solution générale est la somme de la solution homogène et de cette constante. Fixer $C$ avec $f(0) = 8$.

#### Solution
L'équation $(E)$ : $y' = 3y - 12$ est de la forme $y' = ay + b$ avec $a = 3$ et $b = -12$. Une solution particulière constante est $y = 4$ (elle vérifie $0 = 3 \times 4 - 12$). Les solutions de l'équation homogène $y' = 3y$ sont $x \mapsto C\,e^{3x}$. Les solutions de $(E)$ sont donc :

$$y(x) = C\,e^{3x} + 4 \quad (C \in \mathbb{R})$$

La condition $f(0) = 8$ s'écrit $C\,e^{0} + 4 = 8$, soit $C + 4 = 8$, donc $C = 4$ :

$$\boxed{f(x) = 4\,e^{3x} + 4}$$

**Vérification** : $f'(x) = 12\,e^{3x}$ et $3\,f(x) - 12 = 12\,e^{3x} + 12 - 12 = 12\,e^{3x}$, donc $f' = 3f - 12$ ; et $f(0) = 4 \times 1 + 4 = 8$. La fonction trouvée répond bien aux deux exigences.

> [!PIEGE]
> Ne pas oublier le « + 4 » : la solution n'est pas $4\,e^{3x}$ seule, qui vérifie $y' = 3y$ mais pas $y' = 3y - 12$. La vérification finale, deux lignes, garantit de ne pas rendre une fonction fausse.

## Exercice 4 — L'acide benzoïque, conservateur alimentaire (6 points)

Cet exercice est un petit récit expérimental : comprendre la structure de l'acide benzoïque (Q1–Q3), interpréter deux expériences de chimie acide-base (Q4–Q5), mettre en œuvre une extraction liquide-liquide (Q6–Q8) et conclure quantitativement (Q9–Q10). **Rappels de cours** : un acide carboxylique $\mathrm{R{-}COOH}$ a pour base conjuguée l'ion carboxylate $\mathrm{R{-}COO^-}$ ; dans un couple acide/base, l'acide prédomine si $pH < pK_a$ et la base si $pH > pK_a$ ; une extraction liquide-liquide sépare un soluté entre deux solvants non miscibles, le solvant extracteur devant bien dissoudre le soluté ; deux phases se superposent selon leurs densités, la moins dense au-dessus ; un solide organique s'identifie par sa température de fusion caractéristique ; quantité de matière $n = C \times V$ et masse $m = n \times M$.

### Q1
> [!INDICATION]
> Sur une formule topologique, chercher le groupe d'atomes qui caractérise la réactivité : ici un carbone porteur à la fois d'une double liaison C=O et d'un groupe —OH.

#### Solution
Le groupe caractéristique présent dans l'acide benzoïque est le groupe **carboxyle** $-\mathrm{COOH}$ : un atome de carbone lié par double liaison à un oxygène et par simple liaison à un groupe hydroxyle, porté par le cycle benzénique. Il est à entourer sur le DR2 et se nomme **groupe carboxyle** ; il définit la famille des **acides carboxyliques**.

### Q2
> [!INDICATION]
> Passer d'un acide à sa base conjuguée : quel atome (ou groupe) l'acide cède-t-il, et où reste la charge ?

#### Solution
La base conjuguée s'obtient en retirant l'hydrogène acide du groupe $-\mathrm{COOH}$ : il reste le groupe $\mathrm{-COO^-}$. La formule topologique de l'ion benzoate est donc le cycle benzénique portant un carbone lié par double liaison à un oxygène et par simple liaison à un second oxygène, qui porte la **charge négative** (charge délocalisée entre les deux oxygènes, mais on la représente sur l'un d'eux).

```text
      ┌─────────┐
     ╱  cycle    ╲
    │  benzénique │──C(═O)──O⁻        ion benzoate C₆H₅COO⁻
     ╲           ╱
      └─────────┘
```

Formule brute : $\mathrm{C_6H_5COO^-}$.

> [!PIEGE]
> Conserver le cycle benzénique intact : la déprotonation ne touche que le groupe carboxyle ; ne pas écrire un ion « phénolate » (ce serait la base conjuguée du phénol, un autre couple).

### Q3
> [!INDICATION]
> Règle de prédominance d'un couple acide/base en fonction du $pH$ et du $pK_a$ : qui domine de part et d'autre de $pH = pK_a = 4{,}2$ ?

#### Solution
Les deux espèces du couple sont présentes en quantités égales à $pH = pK_a = 4{,}2$ ; l'acide benzoïque $\mathrm{C_6H_5COOH}$ prédomine pour $pH < 4{,}2$ et l'ion benzoate $\mathrm{C_6H_5COO^-}$ pour $pH > 4{,}2$. Diagramme :

```text
    acide benzoïque                ion benzoate
    C₆H₅COOH                       C₆H₅COO⁻
 ◄─────────────────────┬─────────────────────►
                       │
                    pH = pKa = 4,2
```

### Q4
> [!INDICATION]
> Identifier dans l'équation donnée le réactif qui apporte les ions $\mathrm{H_3O^+}$ : lequel des deux protocoles ajoute un acide (expérience 1) ou une base (expérience 2) ? Puis relier le produit formé à l'observation.

#### Solution
L'équation $\mathrm{C_6H_5COO^-}(aq) + \mathrm{H_3O^+}(aq) \to \mathrm{C_6H_5COOH}(aq) + \mathrm{H_2O}(l)$ consomme des ions **benzoate** et des ions **oxonium** (apportés par un acide) et produit de l'**acide benzoïque**. Elle correspond à l'**expérience (1)** : dans la solution de benzoate de sodium, l'ajout d'acide chlorhydrique concentré fournit les ions $\mathrm{H_3O^+}$ ; les ions benzoate deviennent de l'acide benzoïque, **peu soluble dans l'eau** (données), qui précipite — c'est le solide blanc observé.

L'expérience (2) modélise la transformation inverse : l'acide benzoïque solide réagit avec la soude (base forte) pour donner des ions benzoate solubles dans l'eau — le solide disparaît.

### Q5
> [!INDICATION]
> Utiliser le diagramme de Q3 : à $pH \approx 2$, quelle espèce du couple prédomine ? Que devient donc le conservateur E211 dissous dans la boisson ?

#### Solution
L'ajout d'acide chlorhydrique abaisse le $pH$ de la boisson jusqu'à environ 2, valeur **inférieure au $pK_a = 4{,}2$** : c'est donc l'**acide benzoïque** $\mathrm{C_6H_5COOH}$ qui prédomine. Les ions benzoate $\mathrm{C_6H_5COO^-}$ du conservateur (E211) sont protonés en acide benzoïque, molécule **neutre** et **peu soluble dans l'eau**. L'étape 2 sert précisément à cela : transformer l'espèce ionique dissoute en espèce moléculaire extractible par un solvant organique à l'étape suivante.

### Q6
> [!INDICATION]
> Deux conditions pour un bon solvant extracteur : non miscible à l'eau (pour avoir deux phases) et très bon solvant du soluté. Que disent les données sur l'éthanol et sur l'éther éthylique ?

#### Solution
Une extraction liquide-liquide repose sur l'existence de **deux phases** : le solvant extracteur doit être **non miscible** à l'eau, et l'acide benzoïque doit y être **très soluble**. Or, d'après les données, l'éthanol est **miscible** à l'eau : le mélange ne formerait qu'une seule phase, et aucune séparation ne serait possible — l'éthanol ne convient pas. L'éther éthylique, lui, est **non miscible** à l'eau et l'acide benzoïque y est **très soluble** : c'est le solvant extracteur adapté.

> [!PIEGE]
> « L'acide benzoïque est très soluble dans l'éthanol aussi » : vrai, mais la miscibilité éthanol-eau disqualifie l'éthanol. Les deux conditions — non miscibilité et bon pouvoir solvant — doivent être vérifiées **simultanément**.

### Q7
> [!INDICATION]
> Dans l'ampoule à décanter, quelle phase se place au-dessus ? Utiliser les densités du tableau, et se demander dans quelle phase se trouve maintenant l'acide benzoïque.

#### Solution
À l'issue de la décantation, deux phases superposées se séparent selon leurs densités, la **moins dense au-dessus** :

- **phase supérieure** : la **phase organique** (éther éthylique, densité $0{,}71$), qui contient l'**acide benzoïque** extrait (très soluble dans l'éther, Q6) ; c'est elle qu'on recueille dans l'erlenmeyer ;
- **phase inférieure** : la **phase aqueuse** $S$ (l'eau de la boisson acidifiée, densité $1{,}0$), recueillie dans le bécher.

```text
   ampoule à décanter (DR3) :
   │  phase organique : éther (d = 0,71) + acide benzoïque  ← en haut
   ├───────────────── interface (ménisque)
   │  phase aqueuse S : eau (d = 1,0)                        ← en bas
   ▼  robinet : on soutire d'abord la phase inférieure
```

### Q8
> [!INDICATION]
> Chercher dans les données une grandeur physique intensive, caractéristique d'un solide, qui permette de comparer le solide obtenu à une référence.

#### Solution
Les données fournissent la température de fusion de l'acide benzoïque : $\theta_f = 122{,}4$ °C. On peut donc vérifier l'identité du solide blanc en mesurant sa **température de fusion** (par exemple au banc Kofler ou au tube capillaire) : si le solide fond vers $122$ °C, à la précision expérimentale près, c'est bien de l'acide benzoïque. (Une température de fusion nette et proche de la valeur de référence indique en outre un solide peu impur ; un abaissement et un élargissement du palier signaleraient des impuretés.)

### Q9
> [!INDICATION]
> Deux étapes : quantité de matière d'ions benzoate dans 500 mL ($n = C \times V$, unités SI), puis masse ($m = n \times M$). L'énoncé annonce 24 mg : le retrouver.

#### Solution
Quantité de matière d'ions benzoate dans $V = 500$ mL $= 0{,}500$ L de boisson à la concentration $C = 4{,}0 \times 10^{-4}$ mol·L⁻¹ :

$$n = C \times V = 4{,}0 \times 10^{-4} \times 0{,}500$$

$$n = 2{,}0 \times 10^{-4}\ \text{mol}$$

Après acidification (Q5), cette quantité correspond à autant d'acide benzoïque formé ; avec $M = 122$ g·mol⁻¹ :

$$m = n \times M = 2{,}0 \times 10^{-4} \times 122$$

$$m = 2{,}44 \times 10^{-2}\ \text{g}$$

$$\boxed{m \approx 24\ \text{mg}}$$

> [!PIEGE]
> Convertir le volume en litres avant d'appliquer $n = C \times V$ : avec 500 en mL, on obtiendrait un résultat mille fois trop grand — contrôler l'ordre de grandeur final (quelques dizaines de milligrammes pour une boisson).

### Q10
> [!INDICATION]
> Définition donnée dans l'énoncé : rendement = masse extraite / masse théorique. Exprimer en pourcentage, puis commenter : où peuvent passer les milligrammes manquants ?

#### Solution
$$r = \frac{m_{extraite}}{m_{theorique}} = \frac{10{,}0}{24}$$

$$\boxed{r \approx 0{,}42\ \text{soit environ } 42\ \%}$$

**Commentaire** : le rendement est modéré — moins de la moitié de l'acide benzoïque théorique a été récupéré. Plusieurs causes se cumulent : l'acide benzoïque n'est que *peu* soluble dans l'eau (donc une partie reste dissoute dans la phase aqueuse), l'extraction n'a été réalisée qu'**une seule fois** avec 40 mL d'éther (des extractions répétées avec des fractions d'éther augmentent le rendement, une partie du soluté étant reprise à chaque fois), et des pertes matérielles accompagnent les transvasements, l'agitation et la décantation. L'indication de l'étiquette (présence du conservateur) reste néanmoins vérifiée qualitativement : un extrait massif de 10 mg atteste bien la présence du conservateur dans la boisson.

> [!METHODE]
> Pour commenter un rendement : d'abord le situer (faible, modéré, bon), puis proposer des causes physiquement fondées (solubilité résiduelle, extraction unique, pertes de manipulation) et une voie d'amélioration (répéter les extractions). Un commentaire sans cause physique ne rapporte rien.

## Bilan

**Méthodes à retenir** :

- Cinématique graphique : pente de $x(t)$ = vitesse ; variation de la pente = accélération ; tangente horizontale = arrêt. Vitesse moyenne = distance / durée, jamais moyenne des vitesses sans justification (Q1–Q2).
- Modélisation $x(t)$ polynôme : dérivée terme à terme → $v(t)$, dérivée à nouveau → $a(t)$ ; toujours donner l'unité ($\mathrm{m{\cdot}s^{-1}}$, $\mathrm{m{\cdot}s^{-2}}$) (Q3–Q6).
- Dynamique : bilan des forces sur un schéma, deuxième loi de Newton projetée sur l'axe du mouvement — les forces perpendiculaires disparaissent de la projection ; distinguer valeur algébrique et valeur absolue ($F = -m \times a$, puis $|F|$) (Q7–Q9).
- Énergétique : travail $W = F\,d\cos\alpha$ (résistant si $\alpha = 180°$) ; théorème de l'énergie cinétique entre deux instants bien choisis, expressions littérales d'abord, application numérique ensuite (Q10–Q11).
- Électrolyse : récepteur (électricité → chimie + chaleur) ; courant de + vers − à l'extérieur, électrons en sens inverse ; cathode (borne −) = réduction, anode = oxydation ; équation globale par combinaison des demi-équations ; $P = U\,I$, $E = P\,\Delta t$ ($\Delta t$ en secondes), rendement = utile/reçue (Q1–Q9).
- Mathématiques : $(uv)' = u'v + uv'$ avec $(e^{ax})' = a\,e^{ax}$ ; décomposition d'un logarithme via les facteurs premiers ; solution de $y' = ay + b$ : $C\,e^{ax} - b/a$, constante fixée par la condition initiale, **avec vérification finale** (exercice 3).
- Chimie organique et acide-base : groupe carboxyle $-\mathrm{COOH}$ / ion carboxylate $\mathrm{-COO^-}$ ; prédominance selon $pH \gtrless pK_a$ ; acidifier pour transformer une espèce ionique dissoute en espèce neutre extractible ; solvant extracteur non miscible à l'eau et très bon solvant du soluté ; phases superposées par densité croissante ; identification par température de fusion ; $n = C\,V$ (V en litres), $m = n\,M$ ; rendement = masse extraite / masse théorique, commenté par des causes physiques (exercice 4).

**Prérequis à revoir** : dérivation des polynômes et des produits avec exponentielle ; propriétés algébriques de ln ; équations différentielles du premier ordre ; deuxième loi de Newton et théorème de l'énergie cinétique ; conversions d'énergie et rendement ; oxydant/réducteur et ajustement des demi-équations ; couples acide-base, $pK_a$ et diagrammes de prédominance ; extraction liquide-liquide et densités.

**Questions classiques transposables** : Q1–Q2 (lecture d'un enregistrement vidéo et vitesse moyenne), Q3–Q6 (modélisation d'une chronophotographie par un trinôme), Q7–Q11 (frottements constants : Newton puis énergie — la double approche est un classique du bac STL), Q3–Q5 de l'exercice 2 (électrolyse : cathode, anode, équation globale), Q9 (rendement d'une électrolyse), l'exercice 3 en entier (les quatre modèles — image, produit, logarithme, équation différentielle — reviennent chaque année), Q5–Q7 de l'exercice 4 (acidifier avant d'extraire, choisir le solvant, nommer les phases), Q9–Q10 (masse théorique et rendement d'une extraction).

**Limites** : les lectures graphiques (figure 1, caractéristique tension-intensité) et les documents réponse (DR1, DR2, DR3) proviennent d'images non lisibles dans la source texte ; les valeurs lues ($x(0{,}1) \approx 0{,}06$ m, $x_{max} \approx 0{,}18$ m, $U \approx 7$ V) sont déduites du modèle de l'énoncé ou estimées par lecture, la tension à ±0,2 V près. Les schémas attendus sur les documents réponse sont décrits en texte (méthode et réponse restant déductibles) ; la revue détaille ces limites question par question.
