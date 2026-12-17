# Bac général Terminale — Physique-chimie (spécialité) — jour 2 2022 · Corrigé guidé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | GPT-6.2 Sol | max · standard | non renseignée | — |
| Révision | GPT-6.3 Astra | ultra · standard | 15/12/2026 | [voir le diff](https://github.com/knoel99/corriges-concours/commit/364244aa856bfae4f9aff473b353909d7fce5a1c#diff-5a3c28ad0e8e145c45ecf672d1987ae95668096a93e7daf907e37e2f53c99886) |

## Présentation du sujet

L'épreuve du 12 mai 2022 dure 3 h 30. L'exercice I est obligatoire et vaut 10 points. Les candidats traitent ensuite deux exercices à 5 points parmi A, B et C. Les trois options sont corrigées ici. Les tracés à rendre concernent la lunette de l'exercice I et la cellule Volta de l'exercice C.

- **Exercice I — Observation de la planète Mars.** Il faut construire deux faisceaux dans une lunette afocale, exploiter des diamètres apparents, puis déterminer la masse de Mars à partir du mouvement de Phobos. La construction optique et la mise en équation de l'orbite prennent plus de temps que les questions de grossissement.
- **Exercice A — L'arôme de vanille.** La première partie mobilise la représentation des molécules, l'extraction et la chromatographie. La seconde demande d'interpréter deux équivalences, puis de rapporter la masse de vanilline dosée à celle du produit.
- **Exercice B — Encre et effaceur.** La dilution et la spectrophotométrie donnent la quantité de colorant d'une cartouche. Un titrage d'oxydoréduction donne la quantité de sulfite à comparer à celle du colorant.
- **Exercice C — Des piles historiques.** La pile Volta sert à relier les transformations chimiques, le sens des déplacements de charge et la tension d'un empilement. La pile Daniell amène à passer de la quantité de réactif limitant à une durée de fonctionnement.

Une répartition possible est de consacrer environ 1 h 40 à l'exercice I et 45 min à chacune des deux options. Il reste 20 min pour choisir, relire et vérifier les annexes. Les questions d'identification, de verrerie ou de prédominance peuvent être rédigées rapidement. En cas de blocage, lire une indication, reprendre le calcul ou le tracé, puis ouvrir la solution.

## Exercice I — Observation de la planète Mars

### 1. Observation de Mars avec une lunette astronomique

**Rappel de cours.** Pour une lentille mince convergente, un rayon passant par le centre optique poursuit sa route en ligne droite. Un faisceau de rayons parallèles converge en un point du plan focal image. Réciproquement, un faisceau issu d'un point du plan focal objet ressort sous forme de rayons parallèles.

### Q1

> [!INDICATION]
> Suivre le trajet de la lumière depuis Mars jusqu'à l'œil. Associer chaque lentille à sa fonction sur ce trajet.

#### Solution

**$L_1$ est l'objectif et $L_2$ est l'oculaire.** La lumière venant de Mars traverse d'abord l'objectif, puis l'oculaire placé du côté de l'œil.

### Q2

> [!INDICATION]
> Que devient un faisceau de rayons parallèles après avoir traversé une lunette afocale ? Que peut-on en déduire sur la position de l'image finale ?

> [!INDICATION]
> Repérer le plan où l'objectif fait converger ces rayons, puis celui d'où l'oculaire doit les recevoir.

#### Solution

Une lunette afocale donne d'un objet à l'infini une **image à l'infini**. Les rayons venant d'un point à l'infini arrivent parallèles entre eux sur $L_1$. Ils convergent dans son plan focal image et ressortent parallèles entre eux après $L_2$ si ce plan est aussi le plan focal objet de l'oculaire.

$$
\boxed{F'_1=F_2}
$$

Sur l'annexe, ces deux foyers se placent au même repère, à l'intersection de la verticale pointillée et de l'axe optique. Ce repère est à gauche de $O_2$, symétrique de $F'_2$ par rapport à $O_2$.

La coïncidence donne aussi la distance entre les centres, dans le modèle des lentilles minces.

$$
O_1O_2=f'_1+f'_2
$$

La somme des distances focales vaut ici 920 mm.

### Q3

> [!INDICATION]
> Commencer par les deux rayons passant par $O_1$. Repérer sur l'annexe la verticale qui porte l'image intermédiaire.

> [!INDICATION]
> Pour chaque image intermédiaire, construire le rayon qui traverse $O_2$. Se servir de ce rayon pour orienter les autres rayons du même faisceau à la sortie.

#### Solution

1. Prolonger sans les dévier les deux rayons qui passent par $O_1$. Ils coupent le plan focal image de $L_1$ en $P'_1$ sous l'axe et en $P'_2$ au-dessus de l'axe. Après $L_1$, le second rayon issu de chaque point passe aussi par l'image intermédiaire correspondante.
2. Prolonger chaque rayon jusqu'à son point d'incidence sur $L_2$. Pour chaque image intermédiaire $P'_i$, tracer la droite $P'_iO_2$ qui donne la direction de sortie. À partir des deux points d'incidence du faisceau correspondant, tracer les rayons émergents parallèles à cette droite.
3. **Indiquer $\theta'$ entre les directions des deux faisceaux émergents**, par exemple entre les prolongements vers la droite de $P'_1O_2$ et de $P'_2O_2$.

> [!PIEGE]
> Marquer $\theta'$ entre les deux directions de sortie sans mesurer sa valeur sur le schéma, qui n'est pas à l'échelle. Avec la construction symétrique de l'annexe, l'angle entre un seul faisceau et l'axe représente un demi-angle.

### Q4

> [!INDICATION]
> Former le rapport des focales en vérifiant que les deux longueurs sont dans la même unité.

#### Solution

$$
G_{\mathrm{lunette}}=\frac{f'_1}{f'_2}
$$

Le rapport de 900 mm à 20 mm donne **un grossissement de 45**, sans unité.

### Q5

> [!INDICATION]
> Comparer l'écart angulaire entre les bords de Mars et le plus petit écart que l'œil sait distinguer.

#### Solution

L'angle sous lequel Mars est vue est inférieur au pouvoir séparateur de l'œil.

$$
4{,}9\times10^{-5}\,\mathrm{rad}<2{,}9\times10^{-4}\,\mathrm{rad}
$$

**L'œil ne distingue pas les deux points diamétralement opposés.** Mars apparaît comme un point lumineux.

### Q6

> [!INDICATION]
> Appliquer le grossissement à l'angle obtenu à l'œil nu. Reprendre ensuite le critère de séparation de la question précédente.

#### Solution

$$
\theta'=G_{\mathrm{lunette}}\theta
$$

Avec le grossissement 45, on obtient l'angle apparent suivant.

$$
\theta'\simeq 2{,}2\times10^{-3}\,\mathrm{rad}
$$

Cet angle est supérieur à $\varepsilon$. **L'observateur distingue les deux bords opposés de Mars et voit un petit disque.**

> [!METHODE]
> Procéder dans l'ordre des deux effets physiques. L'instrument augmente l'écart angulaire des directions reçues par l'œil. Le pouvoir séparateur de l'œil fournit ensuite le seuil à comparer à cet écart.

### 2. Détermination du diamètre de Mars

**Rappel de cours.** Pour un objet de diamètre fixé, le diamètre apparent diminue quand la distance augmente. Dans l'approximation des petits angles, on peut utiliser $\theta\simeq d_{\mathrm M}/D$ avec $\theta$ en radians. Le diamètre et la distance doivent être exprimés dans la même unité.

### Q7

> [!INDICATION]
> Comparer les distances sur la figure 2. Se demander comment l'angle apparent varie lorsque la planète se rapproche.

> [!INDICATION]
> Reporter sur l'axe vertical la position des points A et B en utilisant les subdivisions du quadrillage.

#### Solution

Pour un même diamètre, l'angle apparent est d'autant plus grand que la distance est petite. Sur la figure 2, $D_1<D_2$. Le point A, d'ordonnée maximale, correspond donc à $\theta_1$ et le point B, d'ordonnée minimale, à $\theta_2$. La lecture de la figure 1 donne les valeurs approchées suivantes.

$$
\boxed{\theta_1\simeq 1{,}18\times10^{-4}\,\mathrm{rad}}
$$

$$
\boxed{\theta_2\simeq 1{,}7\times10^{-5}\,\mathrm{rad}}
$$

### Q8

> [!INDICATION]
> Repérer sur la même droite les deux segments qui composent la distance entre les positions extrêmes de Mars.

> [!INDICATION]
> Exprimer chaque distance Terre-Mars en fonction du diamètre et de l'angle apparent correspondant, puis factoriser.

#### Solution

La Terre est située entre les deux positions extrêmes de Mars. Leur séparation vaut deux fois le rayon de l'orbite martienne.

$$
D_1+D_2=2r_{\mathrm{SM}}
$$

Dans l'approximation des petits angles, la distance à chaque position $i$ vérifie la relation suivante.

$$
D_i=\frac{d_{\mathrm M}}{\theta_i}
$$

En reportant les deux distances dans leur somme, on obtient l'expression recherchée.

$$
\boxed{d_{\mathrm M}=\frac{2r_{\mathrm{SM}}}{1/\theta_1+1/\theta_2}}
$$

On peut contrôler cette géométrie en appelant $r_{\mathrm{ST}}$ la distance Soleil-Terre sur la figure. Du même côté du Soleil, on a $D_1=r_{\mathrm{SM}}-r_{\mathrm{ST}}$. De part et d'autre du Soleil, on a $D_2=r_{\mathrm{SM}}+r_{\mathrm{ST}}$. Le terme dû à la position de la Terre s'élimine quand on additionne les deux distances.

### Q9

> [!INDICATION]
> Utiliser les deux angles lus sur la figure 1 et le rayon orbital en kilomètres. Comparer le résultat au diamètre de référence.

#### Solution

On applique l'expression de Q8 avec $r_{\mathrm{SM}}$ en kilomètres.

$$
d_{\mathrm M}\simeq\frac{2\times 2{,}28\times10^8}{1/(1{,}18\times10^{-4})+1/(1{,}7\times10^{-5})}\,\mathrm{km}
$$

$$
\boxed{d_{\mathrm M}\simeq 6{,}8\times10^3\,\mathrm{km}}
$$

Cette valeur est **compatible avec le diamètre de référence de $6{,}78\times10^3\,\mathrm{km}$**, compte tenu de la précision de la lecture graphique.

> [!METHODE]
> Conserver les valeurs approchées des angles jusqu'au calcul final. Ici, $1/\theta_2$ apporte la contribution dominante au dénominateur. La précision sur la lecture du minimum est donc importante pour estimer le diamètre.

### 3. Détermination de la masse de Mars

**Rappel de cours.** Dans un mouvement circulaire, la composante tangentielle de l'accélération décrit les variations de la norme de la vitesse. La composante normale est dirigée vers le centre et a pour norme $v^2/r$. Pour exploiter la gravitation avec les unités données par $G$, on exprime la distance en mètres et la période en secondes.

### Q10

> [!INDICATION]
> Faire le bilan des forces sur Phobos et orienter un vecteur unitaire suivant la force exercée par Mars.

> [!INDICATION]
> Projeter la deuxième loi de Newton vers le centre de l'orbite. Utiliser l'expression de l'accélération normale pour faire apparaître la vitesse.

#### Solution

Dans le référentiel centré sur Mars, supposé galiléen, on note $m_{\mathrm P}$ la masse de Phobos et $\vec n$ le vecteur unitaire dirigé de Phobos vers Mars. La seule force exercée sur Phobos est l'attraction de Mars.

$$
\vec F_{\mathrm{M}\to\mathrm{P}}=\frac{G M_{\mathrm M}m_{\mathrm P}}{r_{\mathrm{MP}}^2}\vec n
$$

La deuxième loi de Newton s'écrit

$$
m_{\mathrm P}\vec a=\vec F_{\mathrm{M}\to\mathrm{P}}.
$$

Après simplification par $m_{\mathrm P}$, on obtient l'accélération.

$$
\vec a=\frac{G M_{\mathrm M}}{r_{\mathrm{MP}}^2}\vec n.
$$

L'accélération étant purement radiale, la vitesse a une norme constante. Pour le mouvement circulaire de Phobos, la projection sur $\vec n$ donne

$$
\frac{v^2}{r_{\mathrm{MP}}}=\frac{G M_{\mathrm M}}{r_{\mathrm{MP}}^2}.
$$

On en déduit la norme de la vitesse.

$$
\boxed{v=\sqrt{\frac{G M_{\mathrm M}}{r_{\mathrm{MP}}}}}
$$

### Q11

> [!INDICATION]
> Quelle distance Phobos parcourt-il en une période de révolution ?

> [!INDICATION]
> Substituer la vitesse obtenue dans la relation de Q10. Utiliser les unités du Système international avant le calcul.

#### Solution

Phobos parcourt la circonférence de son orbite en une période $T$.

$$
v=\frac{2\pi r_{\mathrm{MP}}}{T}
$$

En reportant cette vitesse dans la relation de Q10, on obtient la masse de Mars.

$$
M_{\mathrm M}=\frac{4\pi^2 r_{\mathrm{MP}}^3}{G T^2}
$$

La période de 7 h 39 min vaut $27\,540\,\mathrm{s}$ et le rayon orbital vaut $9{,}38\times10^6\,\mathrm m$. L'application numérique donne

$$
\boxed{M_{\mathrm M}\simeq 6{,}44\times10^{23}\,\mathrm{kg}}.
$$

Le rapport à la masse de la Terre vaut environ $0{,}108$. **La masse de Mars est bien voisine du dixième de celle de la Terre.**

> [!PIEGE]
> Convertir les heures et les minutes séparément en secondes. Ainsi 39 min représentent $39/60$ d'heure. L'expression de la masse contient aussi le cube du rayon, ce qui amplifie une erreur de conversion de kilomètres en mètres.

## Exercice A — L'arôme de vanille

### 1. Étude de produits commerciaux « vanillés »

**Rappel de cours.** Une formule brute donne le nombre d'atomes de chaque élément. Une formule topologique donne aussi leurs enchaînements. Dans une extraction liquide-liquide, on combine les informations de miscibilité, de densité et de solubilité pour savoir combien de phases se forment, où chacune se trouve et où se répartit le soluté.

### Q1

> [!INDICATION]
> Compter les atomes en distinguant le cycle et ses substituants. Comparer les formules brutes obtenues.

#### Solution

La formule brute de la vanilline est $\mathrm{C_8H_8O_3}$ et celle de l'éthylvanilline est $\mathrm{C_9H_{10}O_3}$. Le remplacement du groupe méthoxy par un groupe éthoxy ajoute un carbone et deux hydrogènes. **Ces molécules ne sont pas isomères de constitution**, car leurs formules brutes diffèrent.

Pour vérifier les formules, le cycle trisubstitué fournit $\mathrm{C_6H_3}$. On ajoute dans les deux cas les groupes $-\mathrm{OH}$ et $-\mathrm{CHO}$. Le substituant qui varie est $-\mathrm{OCH_3}$ pour la vanilline et $-\mathrm{OCH_2CH_3}$ pour l'éthylvanilline.

### Q2

> [!INDICATION]
> Représenter le noyau aromatique par un hexagone. Reporter les trois substituants en respectant leurs positions et leurs points d'attache.

> [!INDICATION]
> Examiner quels carbones et hydrogènes deviennent implicites dans une formule topologique. Garder les oxygènes apparents.

#### Solution

```text
                          O──
                          │
                ╭─────────╮
  ╭┄┄┄╮        ╱           ╲
  ┊ O ┊       ╱             ╲
  ┊ ║ ┊      ╱               ╲  ╭┄┄┄┄╮
  ┊ ╰───────<        ○        >───OH ┊
  ╰┄┄┄╯      ╲               ╱  ╰┄┄┄┄╯
              ╲             ╱
               ╲           ╱
                ╰─────────╯
```

**La vanilline est le 4-hydroxy-3-méthoxybenzaldéhyde.** Le cercle représente le noyau aromatique. En numérotant 1 le sommet lié au groupe aldéhyde, le groupe méthoxy est en 3 et le groupe hydroxyle en 4. L'extrémité libre de la liaison à droite de l'oxygène du méthoxy représente le carbone du groupe méthyle.

> [!METHODE]
> Compter comme carbones les sommets et extrémités dépourvus de symbole. Les hydrogènes portés par les carbones complètent implicitement leur valence à quatre. L'oxygène et l'hydrogène du groupe hydroxyle sont représentés.

### Q3

> [!INDICATION]
> Identifier les motifs contenant une liaison carbone-oxygène double et une liaison oxygène-hydrogène. Repérer le type de carbone auquel chacun est rattaché.

#### Solution

Sur la formule de Q2, le cadre en pointillés à gauche du cycle entoure le groupe terminal $-\mathrm{C(=O)H}$, caractéristique des **aldéhydes**. Celui de droite entoure le groupe hydroxyle $-\mathrm{OH}$. Lié directement au cycle aromatique, il caractérise ici la famille des **phénols**.

Le pont oxygène entre le cycle et le groupe méthyle correspond aussi à une fonction éther. Les deux groupes entourés dans cette proposition sont l'aldéhyde et l'hydroxyle phénolique.

### Q4

> [!INDICATION]
> Vérifier si deux phases se forment, puis comparer leurs densités pour les placer dans l'ampoule.

> [!INDICATION]
> Comparer la solubilité du soluté recherché dans les deux liquides.

#### Solution

```text
                 bouchon
                    │
          ╭─────────┴─────────╮
         ╱   phase organique   ╲
        │ acétate d'éthyle      │
        │ avec la vanilline     │
        ├───────────────────────┤
        │ phase aqueuse salée   │
         ╲   sucre dissous     ╱
          ╰─────────┬─────────╯
                    │ robinet
```

Les liquides sont non miscibles. L'acétate d'éthyle, de densité $0{,}897$, est moins dense que la solution aqueuse salée, de densité supérieure à 1. **La phase organique surnage et contient l'essentiel de la vanilline**, plus soluble dans l'acétate d'éthyle que dans l'eau salée.

> [!PIEGE]
> Utiliser la densité pour placer les couches et la solubilité pour localiser le soluté. La position de la phase organique dépend du solvant choisi.

### Q5

> [!INDICATION]
> Suivre mentalement une horizontale depuis la tache du dépôt V. Chercher quelles pistes possèdent une tache au même niveau.

#### Solution

Sur la figure 3, les dépôts P1 et P2 présentent une tache à la même hauteur que la tache de vanilline de référence V. Le rapport frontal de ces taches est donc le même. Cette tache est absente pour P3. **La vanilline est détectée dans les produits 1 et 2.**

Sur une plaque donnée, si $h_{\mathrm{tache}}$ et $h_{\mathrm{front}}$ sont mesurés à partir de la ligne de dépôt, le rapport frontal est donné par

$$
R_f=\frac{h_{\mathrm{tache}}}{h_{\mathrm{front}}}.
$$

La migration du front est commune aux quatre pistes. On peut donc comparer directement les hauteurs des taches sans mesurer les distances en millimètres.

### 2. Titrage de la vanilline contenue dans le produit 1

**Rappel de cours.** Pour un couple acide-base, la forme acide prédomine quand le pH est inférieur au $\mathrm{p}K_{\mathrm A}$, et la forme basique quand il est supérieur. Lors d'un titrage pH-métrique, un point d'inflexion de la courbe du pH correspond à un extremum local de sa dérivée. L'extremum est un minimum quand le pH décroît au voisinage de l'équivalence.

### Q6

> [!INDICATION]
> Comparer le pH au début de la courbe au $\mathrm{p}K_{\mathrm A}$ du couple. Placer mentalement ce pH sur un diagramme de prédominance.

#### Solution

La solution S a été préparée en présence d'hydroxyde de sodium et son pH initial, voisin de 10 sur la figure 4, est supérieur au $\mathrm{p}K_{\mathrm A}$ du couple, qui vaut $7{,}4$. **La forme basique $\mathrm{A^-}$, l'ion vanillinate, prédomine au début du titrage.**

La relation d'équilibre du couple permet d'estimer l'écart entre les concentrations.

$$
\frac{[\mathrm{A^-}]}{[\mathrm{AH}]}=10^{\mathrm{pH}-\mathrm{p}K_{\mathrm A}}
$$

Au début du titrage, la différence dépasse deux unités de pH, ce qui correspond à une concentration en vanillinate plus de cent fois supérieure à celle de la vanilline sous forme acide.

### Q7

> [!INDICATION]
> Repérer l'espèce qui cède un proton dans la solution titrante et celle qui le capte dans la prise d'essai.

#### Solution

L'ion vanillinate capte un proton apporté par l'ion oxonium de la solution titrante.

$$
\boxed{\mathrm{A^-(aq)}+\mathrm{H_3O^+(aq)}\longrightarrow\mathrm{AH(aq)}+\mathrm{H_2O(l)}}
$$

Le chlorure apporté par l'acide chlorhydrique et le sodium présent depuis la préparation de S sont des ions spectateurs. La charge totale de l'équation écrite est nulle dans chacun des deux membres.

### Q8

> [!INDICATION]
> Lire les abscisses des deux équivalences sur la courbe de la dérivée. Isoler le volume utilisé pour la seule réaction avec le vanillinate.

> [!INDICATION]
> En déduire la quantité dosée dans le prélèvement, puis remonter à la masse de vanilline de l'échantillon initial et à la teneur par kilogramme.

#### Solution

Les deux minima de la courbe de la dérivée du pH donnent $V_{\mathrm{E1}}\simeq 2{,}4\,\mathrm{mL}$ et $V_{\mathrm{E2}}\simeq 12{,}6\,\mathrm{mL}$. Le volume consacré au titrage du vanillinate vaut

$$
\Delta V=V_{\mathrm{E2}}-V_{\mathrm{E1}}.
$$

Il est donc d'environ $10{,}2\,\mathrm{mL}$. D'après les coefficients de l'équation de Q7, la prise d'essai de $50{,}0\,\mathrm{mL}$ contient la quantité de vanillinate suivante, où $C_{\mathrm a}$ désigne la concentration de l'acide.

$$
n_{\mathrm{essai}}=C_{\mathrm a}\Delta V
$$

$$
n_{\mathrm{essai}}\simeq 4{,}18\times10^{-5}\,\mathrm{mol}
$$

Le volume total $V_{\mathrm S}$ de solution S est de $100{,}0\,\mathrm{mL}$. La masse de vanilline de l'échantillon initial est ainsi donnée par

$$
m_{\mathrm{van}}=M n_{\mathrm{essai}}\frac{V_{\mathrm S}}{V_{\mathrm{essai}}}.
$$

$$
m_{\mathrm{van}}\simeq 1{,}27\times10^{-2}\,\mathrm g
$$

Pour une masse d'échantillon $m_{\mathrm{prod}}$ de $0{,}31\,\mathrm g$, la fraction massique vaut

$$
w=\frac{m_{\mathrm{van}}}{m_{\mathrm{prod}}}.
$$

La teneur est d'environ **41 g de vanilline par kilogramme de produit**. Elle dépasse le seuil de $2\,\mathrm{g\cdot kg^{-1}}$ fixé dans l'énoncé. **Le produit peut porter l'appellation « extrait de vanille » selon ce critère.**

> [!PIEGE]
> Le deuxième volume d'équivalence inclut l'acide versé pour neutraliser l'excès d'ions $\mathrm{OH^-}$. La soustraction isole le volume consacré au vanillinate. Garder ensuite les chiffres intermédiaires pour convertir la fraction massique en grammes par kilogramme.

## Exercice B — Encre et effaceur

### 1. Encre des stylos plume

**Rappel de cours.** À longueur d'onde et épaisseur de cuve fixées, la loi de Beer-Lambert rend l'absorbance proportionnelle à la concentration dans son domaine de validité. Lors d'une dilution, le soluté présent dans le volume prélevé se retrouve dans tout le volume de solution fille. Le facteur de dilution est le rapport du volume de la solution fille au volume prélevé.

### Q1

> [!INDICATION]
> Repérer la longueur d'onde du maximum. Sur le cercle fourni, comparer sa couleur à la couleur située en face.

#### Solution

Le maximum d'absorption se trouve vers 580 nm, dans l'orange selon le cercle chromatique du sujet. **L'encre paraît bleue**, car le bleu est la couleur complémentaire de l'orange.

### Q2

> [!INDICATION]
> Calculer le volume de solution mère imposé par le facteur de dilution. Choisir la verrerie qui mesure précisément le prélèvement et le volume final.

#### Solution

Le facteur de dilution est 20. Pour préparer le volume $V_2$ de solution fille, il faut prélever dans $\mathrm S_1$ le volume suivant.

$$
V_{\text{prélevé}}=\frac{V_2}{20}
$$

Avec $V_2$ de 100 mL, on utilise **une pipette jaugée de 5,0 mL et une fiole jaugée de 100 mL**.

Prélever les 5,0 mL avec la pipette munie d'une propipette, les verser dans la fiole et compléter à l'eau distillée jusqu'au trait de jauge. Boucher puis homogénéiser la solution.

### Q3

> [!INDICATION]
> Lire l'absorbance à la longueur d'onde pour laquelle le coefficient est donné, puis isoler la concentration dans la loi de Beer-Lambert.

#### Solution

La figure 1 donne une absorbance d'environ $0{,}75$ à 580 nm. À cette longueur d'onde, la loi de Beer-Lambert donne

$$
C_2=\frac{A}{\varepsilon\ell}.
$$

Avec $\ell$ de $1{,}0\,\mathrm{cm}$ et le coefficient d'absorption molaire fourni par l'énoncé, on obtient

$$
\boxed{C_2\simeq 1{,}5\times10^{-5}\,\mathrm{mol\cdot L^{-1}}}.
$$

> [!METHODE]
> Pour appliquer la loi de Beer-Lambert, utiliser $A$ et $\varepsilon$ à la même longueur d'onde. La mesure au maximum d'absorption rend le dosage plus sensible aux variations de concentration.

### Q4

> [!INDICATION]
> Identifier la fiole qui contient tout le colorant de la cartouche. Retrouver sa concentration en remontant la dilution.

#### Solution

La solution $\mathrm S_1$ est 20 fois plus concentrée que $\mathrm S_2$. Toute la quantité de bleu d'aniline de la cartouche est contenue dans le volume $V_1$ de $\mathrm S_1$.

$$
n_{\mathrm{cart}}=20 C_2 V_1
$$

Avec $V_1$ de $0{,}100\,\mathrm L$, on trouve

$$
\boxed{n_{\mathrm{cart}}\simeq 3{,}0\times10^{-5}\,\mathrm{mol}}.
$$

> [!PIEGE]
> Les deux fioles ont le même volume final par choix du protocole. La fiole $\mathrm S_2$ reçoit seulement le contenu du prélèvement de 5,0 mL. Le produit $C_2 V_2$ donne donc la quantité de colorant de ce prélèvement.

### Q5

> [!INDICATION]
> Calculer séparément la masse du colorant et la masse totale d'encre. Diviser les deux masses dans le bon ordre.

#### Solution

La masse de colorant vaut $n_{\mathrm{cart}}M_{\mathrm{bleu}}$ et celle d'encre vaut $\rho_{\mathrm{encre}}V_{\mathrm{cartouche}}$. Le titre massique est leur rapport.

$$
w_{\mathrm{bleu}}=\frac{n_{\mathrm{cart}}M_{\mathrm{bleu}}}{\rho_{\mathrm{encre}}V_{\mathrm{cartouche}}}
$$

Avec une masse de colorant de $0{,}022131\,\mathrm g$ avant arrondi et une masse d'encre de $0{,}66\,\mathrm g$, on obtient

$$
\boxed{w_{\mathrm{bleu}}\simeq 3{,}4\,\%}.
$$

**Cette valeur appartient bien à l'intervalle de 3 à 5 % indiqué dans l'énoncé.**

### 2. Effaceur d'encre

**Rappel de cours.** Les formes d'un couple acide-base diffèrent d'un proton et celles d'un couple oxydant-réducteur sont reliées par un échange d'électrons. En titrage, les coefficients de l'équation bilan fixent les proportions entre la quantité initiale du réactif dosé et la quantité de titrant apportée à l'équivalence.

### Q6

> [!INDICATION]
> Placer les deux $\mathrm{p}K_{\mathrm A}$ sur un axe croissant. Ranger les formes de la plus protonée à la plus déprotonée, puis reporter le pH mesuré.

#### Solution

Les frontières du diagramme de prédominance sont les $\mathrm{p}K_{\mathrm A}$ des deux couples.

```text
       SO₂,H₂O        HSO₃⁻           SO₃²⁻
   ──────────────┬──────────────┬───────────────→ pH
                1,8            7,0        11,0
```

Le pH de la solution S est supérieur à $7{,}0$. **L'ion sulfite $\mathrm{SO_3^{2-}}$ est l'espèce prédominante.**

Le pH dépasse de quatre unités le $\mathrm{p}K_{\mathrm A}$ du couple $\mathrm{HSO_3^-}/\mathrm{SO_3^{2-}}$. Le rapport des concentrations en sulfite et en hydrogénosulfite vaut donc $10^4$. La forme $\mathrm{SO_2,H_2O}$ prédomine seulement dans le domaine le plus acide du diagramme.

### Q7

> [!INDICATION]
> Choisir le sens de chaque demi-équation en identifiant l'oxydant et le réducteur mis en présence. Les électrons doivent disparaître du bilan.

#### Solution

Le sulfite est oxydé en sulfate en milieu basique.

$$
\mathrm{SO_3^{2-}}+2\,\mathrm{OH^-}\longrightarrow\mathrm{SO_4^{2-}}+\mathrm{H_2O}+2\,\mathrm e^-
$$

Le diiode est réduit en ions iodure.

$$
\mathrm{I_2}+2\,\mathrm e^-\longrightarrow 2\,\mathrm{I^-}
$$

Par addition des demi-équations, les électrons s'éliminent.

$$
\boxed{\mathrm{SO_3^{2-}}+\mathrm{I_2}+2\,\mathrm{OH^-}\longrightarrow\mathrm{SO_4^{2-}}+2\,\mathrm{I^-}+\mathrm{H_2O}}
$$

> [!METHODE]
> Après addition des demi-équations, vérifier chaque élément et la charge électrique. Ici, la charge totale vaut quatre charges élémentaires négatives à gauche comme à droite.

### Q8

> [!INDICATION]
> Comparer les coefficients stœchiométriques du titrant et du sulfite. Convertir le volume d'équivalence avant de calculer la quantité de titrant versée.

#### Solution

Les coefficients stœchiométriques du sulfite et du diiode valent 1. À l'équivalence, la quantité de diiode versée est donc égale à la quantité de sulfite extraite de l'effaceur.

$$
n_{\mathrm{SO_3^{2-}}}=C_{\mathrm{I_2}}V_{\mathrm E}
$$

Avec $V_{\mathrm E}$ de $8{,}2\times10^{-3}\,\mathrm L$, on obtient

$$
\boxed{n_{\mathrm{SO_3^{2-}}}=8{,}2\times10^{-5}\,\mathrm{mol}}.
$$

> [!METHODE]
> L'eau ajoutée pour extraire la solution de l'effaceur change sa concentration dans le bécher. Si l'extraction est complète, la quantité de sulfite dosée reste celle contenue initialement dans l'effaceur.

### Q9

> [!INDICATION]
> Faire correspondre une quantité de sulfite à la quantité de colorant d'une cartouche, puis distinguer la capacité calculée et le nombre de cartouches effaçables en entier.

#### Solution

Pour une mole de colorant, il faut une mole d'ions sulfite. Le quotient des quantités de matière donne le nombre de volumes d'encre d'une cartouche que l'effaceur peut décolorer.

$$
N_{\text{équiv}}=\frac{n_{\mathrm{SO_3^{2-}}}}{n_{\mathrm{cart}}}
$$

$$
N_{\text{équiv}}\simeq 2{,}7
$$

**L'effaceur peut effacer intégralement l'encre de deux cartouches et une partie de la troisième.**

On peut contrôler le verdict en calculant la quantité nécessaire pour trois cartouches entières.

$$
n_{\mathrm{trois}}=3n_{\mathrm{cart}}
$$

Il faudrait $9{,}0\times10^{-5}\,\mathrm{mol}$ de sulfite. La quantité disponible dans l'effaceur est inférieure à cette valeur.

## Exercice C — Des piles historiques

### 1. Étude de la pile Volta

**Rappel de cours.** L'oxydation a lieu à l'anode et la réduction à la cathode. Dans une pile qui débite, l'anode fournit les électrons au circuit extérieur et la cathode les reçoit. Les ions assurent le transport de charge dans l'électrolyte.

### Q1

> [!INDICATION]
> Identifier, à l'aide des couples fournis, qui cède les électrons et qui les capte. Écrire les deux demi-équations et les additionner.

#### Solution

Le zinc est le réducteur et s'oxyde en ions zinc.

$$
\mathrm{Zn(s)}\longrightarrow\mathrm{Zn^{2+}(aq)}+2\,\mathrm e^-
$$

Les ions hydrogène sont réduits et forment le dihydrogène observé sous forme de gaz.

$$
2\,\mathrm{H^+(aq)}+2\,\mathrm e^-\longrightarrow\mathrm{H_2(g)}
$$

L'addition des demi-équations donne le bilan.

$$
\boxed{\mathrm{Zn(s)}+2\,\mathrm{H^+(aq)}\longrightarrow\mathrm{Zn^{2+}(aq)}+\mathrm{H_2(g)}}
$$

### Q2

> [!INDICATION]
> Retrouver l'électrode où s'effectue la réduction et appliquer la définition de la cathode.

#### Solution

La cathode est le siège de la réduction. Les ions $\mathrm{H^+}$ captent les électrons à la surface de la rondelle de cuivre inerte, où se dégage le dihydrogène. **L'électrode en cuivre est la cathode.**

### Q3

> [!INDICATION]
> Partir du donneur d'électrons pour tracer leur flèche dans le fil. En déduire le sens du courant conventionnel.

> [!INDICATION]
> Repérer de quel côté du feutre des cations sont produits et de quel côté ils sont consommés. Chercher les déplacements d'ions qui préservent l'électroneutralité.

#### Solution

**Le zinc est le pôle négatif, le cuivre le pôle positif.** Dans le circuit extérieur, les électrons vont du zinc au cuivre et le courant conventionnel va du cuivre au zinc. Dans le feutre, les cations se déplacent vers le cuivre et les anions vers le zinc.

```text
    ┌─────────────────┐
    │ Zinc (−)        ├────────┐
    ├─────────────────┤        │ ↓ électrons
    │ Feutre          │        R
    │ ↑ anions        │        │ ↑ courant I
    │ ↓ cations       │        │
    ├─────────────────┤        │
    │ Cuivre (+)      ├────────┘
    └─────────────────┘
```

L'arrivée des anions du côté zinc compense l'apparition d'ions $\mathrm{Zn^{2+}}$ dans le feutre. Les cations se déplacent vers le cuivre, où la réduction consomme des ions $\mathrm{H^+}$.

### Q4

> [!INDICATION]
> Dans quel ordre le voltmètre soustrait-il les potentiels des bornes V et COM ? Associer les bornes aux métaux concernés.

#### Solution

Le voltmètre affiche le potentiel de la borne V diminué de celui de la borne COM.

$$
U=V_{\mathrm{Cu}}-V_{\mathrm{Zn}}
$$

Le cuivre, pôle positif, est à un potentiel supérieur à celui du zinc. **Le signe positif de la mesure $U=0{,}82\,\mathrm V$ est cohérent.**

### Q5

> [!INDICATION]
> Vérifier l'allure du nuage de points. Estimer la pente à partir d'une valeur lue aussi loin que possible de l'origine.

#### Solution

Les points de la figure 4 sont presque alignés sur une droite passant par l'origine. Pour 16 cellules, on lit environ $13{,}6\,\mathrm V$, soit une pente d'environ $0{,}85\,\mathrm V$ par cellule. On propose donc la relation suivante pour $U$ exprimée en volts.

$$
\boxed{U\simeq (0{,}85\,\mathrm V)\,N}
$$

> [!METHODE]
> Le modèle de proportionnalité correspond à l'addition des tensions de cellules semblables montées dans le même sens. La valeur $0{,}85\,\mathrm V$ provient de la pente sur le montage en béchers. La mesure de Q4, obtenue pour une cellule à feutre, donne une valeur voisine.

### Q6

> [!INDICATION]
> Isoler le nombre de cellules dans le modèle précédent. Exprimer ensuite l'échelle de ce nombre par une puissance de dix.

#### Solution

Avec $a$ égal à la pente déterminée en Q5, le nombre de cellules est

$$
N\simeq\frac{U}{a}.
$$

Pour 100 V, on trouve environ 120 cellules. **L'ordre de grandeur est de $10^2$ cellules.**

> [!PIEGE]
> L'estimation extrapole le modèle au-delà des 16 cellules mesurées. La question autorise cette extrapolation et demande une puissance de dix, la centaine.

### 2. La pile Daniell

**Rappel de cours.** L'avancement maximal est le plus petit rapport de la quantité initiale d'un réactif à son coefficient stœchiométrique. Dans une pile, les demi-équations relient cet avancement à la quantité d'électrons échangée. Pour un courant constant, la charge débitée est le produit de l'intensité par la durée.

### Q7

> [!INDICATION]
> Calculer une quantité initiale à partir de la concentration et du volume, et l'autre à partir de la masse. Comparer en tenant compte de l'équation bilan.

#### Solution

Les quantités initiales sont calculées séparément pour les deux réactifs.

$$
n_0(\mathrm{Cu^{2+}})=C V
$$

$$
n_0(\mathrm{Cu^{2+}})=1{,}00\times10^{-2}\,\mathrm{mol}
$$

$$
n_0(\mathrm{Zn})=\frac{m}{M_{\mathrm{Zn}}}
$$

$$
n_0(\mathrm{Zn})\simeq 1{,}5\,\mathrm{mol}
$$

Les coefficients stœchiométriques valent tous deux 1. **Les ions $\mathrm{Cu^{2+}}$, en plus faible quantité, sont limitants.**

> [!METHODE]
> Une mole de sulfate de cuivre dissous fournit une mole d'ions cuivre(II). La concentration et le volume donnés suffisent pour obtenir la quantité de $\mathrm{Cu^{2+}}$ en solution. La masse molaire du sulfate de cuivre servirait si l'on partait d'une masse de sel dissous.

### Q8

> [!INDICATION]
> Écrire la demi-équation de réduction du réactif limitant pour compter les électrons échangés.

> [!INDICATION]
> Passer des moles d'électrons à la charge totale, puis exploiter la définition de l'intensité du courant.

#### Solution

La réduction d'une mole d'ions $\mathrm{Cu^{2+}}$ consomme deux moles d'électrons. En notant $F$ la charge par mole d'électrons, la charge maximale fournie est

$$
Q_{\max}=2n_0(\mathrm{Cu^{2+}})F.
$$

Avec $F$ de $9{,}65\times10^4\,\mathrm{C\cdot mol^{-1}}$, on obtient

$$
Q_{\max}=1{,}93\times10^3\,\mathrm C.
$$

L'intensité étant supposée constante, la durée maximale se déduit du quotient suivant.

$$
t_{\max}=\frac{Q_{\max}}{I}
$$

Pour $I$ de $0{,}020\,\mathrm A$, on trouve environ $9{,}7\times10^4\,\mathrm s$.

$$
\boxed{t_{\max}\simeq 27\,\mathrm h}
$$

Pour retrouver le facteur deux du calcul, écrire la demi-équation au cuivre.

$$
\mathrm{Cu^{2+}(aq)}+2\,\mathrm e^-\longrightarrow\mathrm{Cu(s)}
$$

La consommation du réactif limitant correspond donc à $2{,}00\times10^{-2}\,\mathrm{mol}$ d'électrons transférés. La durée calculée suppose que la pile peut maintenir l'intensité demandée jusqu'à l'épuisement des ions cuivre(II).

## Bilan

- **Construction optique et lecture d'un angle apparent.** Pour retrouver un faisceau dans une lunette, construire d'abord l'image intermédiaire au plan focal commun, puis fixer la direction du faisceau émergent avec le centre de l'oculaire. Dans une étude par petits angles, repérer quelle distance géométrique correspond à chaque angle mesuré.
- **Mouvement orbital.** Repartir du bilan des forces et projeter vers le centre pour relier la vitesse à la gravitation. Lorsqu'une période est donnée, exprimer la vitesse à partir de la longueur parcourue en un tour.
- **Dosage d'une espèce en solution.** Distinguer la grandeur effectivement mesurée, la quantité de matière dans la prise d'essai et la quantité de matière dans l'échantillon initial. Le rapport des volumes intervient après un prélèvement et le facteur de dilution permet de retrouver la concentration de la solution mère.
- **Oxydoréduction et électricité.** Écrire les demi-équations pour fixer le sens des électrons et leurs coefficients. Dans un titrage, utiliser l'équation bilan à l'équivalence. Dans une pile, partir du réactif limitant et convertir les moles d'électrons en charge avant de calculer une durée.

Pour refaire le sujet, les tracés des faisceaux de l'exercice I, le calcul de teneur de l'exercice A et la durée de la pile Daniell permettent de retravailler les questions à plusieurs étapes. La lecture d'un spectre et d'un diagramme de prédominance se transpose directement à d'autres dosages.
