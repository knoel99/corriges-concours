# Bac général Terminale — Physique-chimie (spécialité) — jour 2 (2) 2025 · Corrigé guidé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | GPT-6.2 Sol | max · standard | non renseignée | — |
| Révision | GPT-6.3 Astra | max · standard | 12/12/2026 | [voir le diff](https://github.com/knoel99/corriges-concours/commit/a1c478a4640e02f0230e0a8a0315efc8286b0257#diff-8283de9a1200072ca764b1e6b8690f12380f8f16bab534bfcd5a403cb03d5491) |

## Présentation du sujet

L’épreuve 25-PYCJ2ME4 dure 3 h 30. La calculatrice en mode examen actif ou sans mémoire est autorisée. Les trois exercices sont indépendants.

- **Savon, 9 points.** Deux procédés de synthèse conduisent au même ester. L’exercice mobilise le titrage acide-base, la cinétique, les équilibres, la chromatographie et les mécanismes réactionnels. Il se termine par un titrage de l’eau et une propagation d’incertitudes.
- **Jeu de billes, 5 points.** L’expérience transforme des positions relevées sur une vidéo en vitesses et en énergies. Une modélisation permet de déterminer $g$, puis la moyenne de plusieurs mesures est comparée à la valeur de référence.
- **Technétium, 6 points.** La composition des noyaux, la loi de décroissance radioactive et la relation de Planck permettent d’expliquer la production et l’emploi d’un traceur pour l’imagerie médicale.

La partie sur le savon est la plus longue. Après 10 min de lecture, on peut lui accorder environ 1 h 25, puis réserver 45 min à la bille, 55 min au technétium et 15 min à la relecture. Les équations de réaction, les comparaisons de courbes et les relations de cours donnent des points d’appui pour reprendre un exercice après un calcul plus délicat.

## Exercice 1 — Savon : parfum, synthèse et utilisation (9 points)

## 1. Utilisation de l’acide éthanoïque pour la synthèse de l’éthanoate de linalyle

**Rappel de cours.** Un titrage relie une quantité de réactif à une autre par les coefficients stœchiométriques de la réaction support. En répétant le titrage de l’acide restant à différentes dates, on peut suivre l’avancement de l’estérification. L’équation donnée dans l’énoncé fait correspondre une mole d’acide consommée à une mole d’ester produite.

### Q1

> [!INDICATION]
> Remplacer chaque carbone par un sommet ou une extrémité de trait. Conserver les liaisons multiples et examiner l’environnement des deux oxygènes.

#### Solution

Chaque extrémité ou sommet sans symbole représente un carbone. Les hydrogènes liés aux carbones sont implicites. Les deux oxygènes et les trois liaisons doubles restent visibles dans le tracé à angles droits.

```text
    ┌┄┄┄┄┄┄┄┄┐
    ┊ O      ┊    │
    ┊ ║      ┊    │
──────╨────O──────┼────┐
    └┄┄┄┄┄┄┄┄┘    │    │
                  │    └─────╖
                  │          ║
                  ╘════  ────╨────
```

À gauche, un même carbone est lié à deux oxygènes, l’un par liaison double et l’autre par liaison simple. **Le cadre en pointillés entoure le motif $\mathrm{-C(=O)-O-}$, caractéristique de la famille des esters.** Le carbone du groupe est à la jonction sous l’oxygène du haut.

> [!METHODE]
> Sur une formule topologique, vérifier la continuité de la chaîne en suivant les traits de sommet en sommet. Le nombre de liaisons de chaque carbone permet de contrôler le nombre d’hydrogènes implicites.

### Q2

> [!INDICATION]
> Repérer le donneur de proton dans le couple fourni et le receveur de proton apporté par la solution titrante. Vérifier ensuite la conservation de la charge.

#### Solution

L’acide éthanoïque cède un proton et se transforme en son ion conjugué, l’ion éthanoate. L’ion hydroxyde capte ce proton pour former l’eau.

$$
\boxed{\mathrm{C_2H_4O_2(aq)}+\mathrm{OH^-(aq)}\longrightarrow\mathrm{C_2H_3O_2^-(aq)}+\mathrm{H_2O}(\ell)}
$$

Les ions sodium de la solution titrante sont spectateurs. Une charge négative figure de chaque côté de l’équation.

### Q3

> [!INDICATION]
> Relier le pH à la concentration en ions oxonium, puis employer le produit ionique de l’eau.

> [!INDICATION]
> Pour convertir la concentration finale en quantité de matière, prendre le volume dans lequel les ions restants sont répartis après le mélange.

#### Solution

La définition du pH conduit à

$$
[\mathrm{H_3O^+}]_\mathrm{f}=c^\circ 10^{-\mathrm{pH}}
$$

On utilise le produit ionique, expression valable dans le mélange aqueux à 25 °C.

$$
K_\mathrm{e}=\frac{[\mathrm{H_3O^+}]_\mathrm{f}[\mathrm{OH^-}]_\mathrm{f}}{(c^\circ)^2}
$$

En isolant la concentration recherchée, puis en appliquant les données du sujet,

$$
[\mathrm{OH^-}]_\mathrm{f}=K_\mathrm{e}c^\circ 10^{\mathrm{pH}}
$$

$$
[\mathrm{OH^-}]_\mathrm{f}\simeq 4{,}0\times10^{-10}\ \mathrm{mol\cdot L^{-1}}
$$

Les ions hydroxyde sont répartis dans le mélange de volume $V_A+V_B$, soit $55{,}0\times10^{-3}\ \mathrm{L}$.

$$
n_\mathrm{f}(\mathrm{OH^-})=[\mathrm{OH^-}]_\mathrm{f}(V_A+V_B)
$$

$$
\boxed{n_\mathrm{f}(\mathrm{OH^-})\simeq 2{,}2\times10^{-11}\ \mathrm{mol}}
$$

### Q4

> [!INDICATION]
> Calculer la quantité d’ions hydroxyde versée et prendre le rapport de la quantité finale à cette quantité initiale. Quel réactif fixe l’avancement maximal dans ce mélange ?

#### Solution

Avant le mélange, l’ion hydroxyde est apporté par les $5{,}0\ \mathrm{mL}$ de solution titrante.

$$
n_0(\mathrm{OH^-})=c_BV_B
$$

$$
n_0(\mathrm{OH^-})=5{,}0\times10^{-5}\ \mathrm{mol}
$$

La fraction restante est

$$
\frac{n_\mathrm{f}(\mathrm{OH^-})}{n_0(\mathrm{OH^-})}\simeq 4{,}4\times10^{-7}
$$

L’acide est en excès. Les ions hydroxyde étant consommés presque intégralement, l’avancement final est pratiquement égal à l’avancement maximal. **La réaction support du titrage est considérée comme totale dans ces conditions.**

### Q5

> [!INDICATION]
> Partir de la définition de la vitesse d’apparition en termes de concentration. Exprimer cette concentration à l’aide de la grandeur portée en ordonnée de la figure 1.

#### Solution

La vitesse volumique d’apparition d’un produit est la dérivée de sa concentration par rapport au temps.

$$
v_\mathrm{ester}=\frac{\mathrm{d}[\mathrm{ester}]}{\mathrm{d}t}
$$

Comme $V$ est constant, le facteur $1/V$ sort de la dérivée.

$$
\boxed{v_\mathrm{ester}=\frac{1}{V}\frac{\mathrm{d}n_\mathrm{ester}}{\mathrm{d}t}}
$$

Avec un volume en litres et un temps en minutes, la vitesse se lit en $\mathrm{mol\cdot L^{-1}\cdot min^{-1}}$.

### Q6

> [!INDICATION]
> Comparer les pentes au début du suivi et à proximité du palier. Relier ensuite la consommation des réactifs à un facteur cinétique du cours.

#### Solution

Sur la figure 1, la quantité d’ester augmente rapidement au début. Puis, sur des durées égales, elle augmente de moins en moins et atteint un palier voisin de $3{,}0\times10^{-3}\ \mathrm{mol}$. La pente de la tangente diminue et devient pratiquement nulle. Le facteur $1/V$ est constant et positif. **La vitesse volumique d’apparition décroît donc vers zéro.**

La concentration de chacun des réactifs est un facteur cinétique. Leur consommation réduit leur concentration et ralentit la réaction directe. Au palier, les réactions directe et inverse se compensent, de sorte que l’apparition nette d’ester cesse.

> [!PIEGE]
> L’ordonnée mesure la quantité produite. Pour une vitesse, c’est la pente de la tangente qu’il faut lire. Une courbe est compatible avec une vitesse qui diminue même si la quantité de produit continue d’augmenter.

### Q7

> [!INDICATION]
> Écrire le quotient réactionnel pour un état quelconque. Repérer la place de la quantité d’eau dans son expression.

> [!INDICATION]
> Partir d’un état à l’équilibre et comparer le quotient réactionnel à $K$ juste après le retrait d’eau.

#### Solution

Le quotient réactionnel est calculé sur les quantités présentes à un instant donné.

$$
Q_\mathrm{r}=\frac{n(\mathrm{C_{12}H_{20}O_2})\,n(\mathrm{H_2O})}{n(\mathrm{C_2H_4O_2})\,n(\mathrm{C_{10}H_{18}O})}
$$

Initialement, si le mélange est à l’équilibre, $Q_\mathrm{r}$ vaut $K$. Le retrait d’eau diminue alors le numérateur, avec les autres quantités momentanément inchangées. À température fixée, $K$ conserve sa valeur.

$$
Q_\mathrm{r}<K
$$

Le système évolue dans le sens direct, qui consomme les réactifs et forme de l’eau et de l’ester. **L’élimination de l’eau permet d’atteindre un avancement plus élevé et d’améliorer le rendement.**

## 2. Utilisation de l’anhydride éthanoïque pour la synthèse de l’éthanoate de linalyle

On suit le devenir du produit lors de la décantation et on compare des chromatogrammes réalisés avec des témoins. Pour calculer le rendement, il faut déterminer la quantité théorique dictée par l’équation de réaction et la quantité effectivement isolée.

### Q8

> [!INDICATION]
> Utiliser la solubilité dans l’eau pour identifier la phase qui contient principalement l’ester. Comparer ensuite les masses volumiques pour savoir où elle se place.

#### Solution

L’ester est très peu soluble dans l’eau. Il est majoritairement dans la phase organique. L’anhydride éthanoïque en excès a été hydrolysé, et l’acide éthanoïque est très soluble dans la phase aqueuse.

La phase organique contient surtout des espèces moins denses que l’eau. La masse volumique de l’ester vaut $0{,}89\ \mathrm{g\cdot mL^{-1}}$ et celle du linalol vaut $0{,}87\ \mathrm{g\cdot mL^{-1}}$. L’eau a une masse volumique de $1{,}00\ \mathrm{g\cdot mL^{-1}}$. **La phase organique riche en ester est la phase supérieure.**

### Q9

> [!INDICATION]
> Pour chaque tache du dépôt C, chercher si une tache de référence est montée à la même hauteur à partir de la ligne de dépôt.

#### Solution

Dans une chromatographie sur couche mince (CCM), deux dépôts analysés sur la même plaque peuvent être comparés par leur hauteur de migration. Les taches de deux dépôts à la même hauteur ont le même rapport frontal.

Sur la figure 2, une tache de C est à la hauteur de la tache A, référence du linalol. La seconde est à la hauteur de B, référence de l’éthanoate de linalyle. **On détecte donc à la fois l’ester et du linalol résiduel dans la phase organique.** La présence de l’ester montre que la synthèse a eu lieu. La présence du linalol indique qu’après 30 min le réactif était encore partiellement présent.

### Q10

> [!INDICATION]
> Comparer les taches de C avant et après ajout d’APTS. Repérer quel paramètre change entre les deux essais et comment cela éclaire l’avancement atteint au bout de 30 min.

#### Solution

Avec l’APTS, la piste C de la figure 3 révèle une unique tache alignée avec le témoin B. L’éthanoate de linalyle est détecté, et la quantité de linalol résiduel éventuel est sous le seuil de détection. Les quantités introduites, la durée et la température sont les mêmes dans les deux synthèses. **L’APTS agit comme catalyseur acide, ce qui permet d’atteindre en 30 min un avancement plus important.**

> [!METHODE]
> Un catalyseur accélère une transformation et se régénère au cours du mécanisme. La quantité maximale de produit fixée par la stœchiométrie se calcule à partir des quantités initiales des réactifs.

### Q11

> [!INDICATION]
> Convertir les volumes des deux réactifs en masses puis en quantités de matière. Comparer ces quantités en tenant compte des coefficients stœchiométriques.

> [!INDICATION]
> Distinguer la quantité d’ester que l’équation permet de former au maximum et celle que l’on déduit du volume recueilli. Pour cette dernière, s’appuyer sur la CCM.

#### Solution

Pour un liquide de volume $V_0$, la relation entre la quantité initiale, la masse volumique et la masse molaire donne

$$
n_0=\frac{\rho V_0}{M}
$$

Pour le linalol,

$$
n_{\mathrm{lin},0}=\frac{0{,}87\times 10}{154}\ \mathrm{mol}
$$

$$
n_{\mathrm{lin},0}\simeq 5{,}65\times10^{-2}\ \mathrm{mol}
$$

Pour l’anhydride éthanoïque,

$$
n_{\mathrm{anh},0}=\frac{1{,}08\times 10}{102}\ \mathrm{mol}
$$

$$
n_{\mathrm{anh},0}\simeq 1{,}06\times10^{-1}\ \mathrm{mol}
$$

Les coefficients des deux réactifs valent 1. **Le linalol est le réactif limitant** et le coefficient de l’ester vaut également 1. L’avancement maximal est donc égal à la quantité initiale de linalol, tout comme la quantité maximale d’ester formé.

$$
n_{\mathrm{ester},\max}=n_{\mathrm{lin},0}
$$

Le chromatogramme avec APTS autorise, pour ce calcul, à assimiler la phase recueillie à l’ester. Le volume de $9{,}4\ \mathrm{mL}$ donne alors

$$
n_{\mathrm{ester},\text{isolé}}=\frac{\rho_\mathrm{ester}V_\mathrm{org}}{M_\mathrm{ester}}
$$

$$
n_{\mathrm{ester},\text{isolé}}=\frac{0{,}89\times9{,}4}{196}\ \mathrm{mol}
$$

$$
n_{\mathrm{ester},\text{isolé}}\simeq 4{,}27\times10^{-2}\ \mathrm{mol}
$$

$$
\eta=\frac{n_{\mathrm{ester},\text{isolé}}}{n_{\mathrm{ester},\max}}
$$

$$
\boxed{\eta\simeq 76\ \%}
$$

> [!PIEGE]
> La quantité isolée est mesurée après les étapes de séparation et de traitement. Une transformation peut être totale et donner un rendement isolé inférieur à 100 % en raison de pertes lors de la récupération.

## 3. Synthèse et pouvoir moussant d’un savon - Dureté d’une eau

**Formation d’un savon**

**Rappel de cours.** Une liaison entre deux atomes d’électronégativités différentes est polarisée. Dans un mécanisme, une flèche courbe va d’un doublet d’électrons vers le site qui le reçoit. Son point de départ peut être un doublet non liant ou une liaison.

### Q12

> [!INDICATION]
> Comparer les électronégativités des deux atomes du carbonyle et placer les charges partielles. Rechercher le site qui peut accepter un doublet.

#### Solution

Dans la liaison $\mathrm{C=O}$, l’oxygène d’électronégativité $3{,}4$ attire davantage les électrons que le carbone d’électronégativité $2{,}6$. L’oxygène porte une charge partielle négative $\delta^-$. Le carbone, appauvri en électrons, porte une charge partielle positive $\delta^+$. **Le carbone du carbonyle est le site électrophile.**

### Q13

> [!INDICATION]
> Repérer, dans les réactifs, le donneur de doublet (nucléophile) et le site accepteur trouvé en Q12.

> [!INDICATION]
> Vérifier que le carbone respecte la règle de l’octet après formation de sa nouvelle liaison. Repérer sur quel oxygène apparaît la charge négative dans l’intermédiaire.

#### Solution

On recopie la première étape comme suit, avec les groupes carbonés $\mathrm{R_1}$ et $\mathrm{R_2}$ du sujet. Chaque paire de points représente un doublet non liant.

```text
       ··                         ··
  ╭──→ O:                        :O:⁻
  ╰────║  ╭─────────╮             │
       ║  │         ··            │  ··
  R₁───C ←╯    +  ⁻:O─H    ⇌ R₁───C──O──R₂
       │            ··            │  ··
      :O:                        :O:
       │                          │
       R₂                         H
```

Les **deux flèches courbes** montrent comment les doublets se déplacent.

1. La première flèche part d’un doublet non liant de l’oxygène de l’ion hydroxyde et pointe vers le carbone du carbonyle. Une liaison entre ces deux atomes est créée.
2. La seconde flèche part de l’un des deux doublets liants de $\mathrm{C=O}$ et pointe vers l’oxygène de cette liaison. La liaison devient simple et cet oxygène porte la charge négative de l’intermédiaire.

Le carbone central a ainsi quatre liaisons simples. La charge totale est $-1$ avant et après l’étape.

### Q14

> [!INDICATION]
> Décrire l’événement principal de chaque étape. Compter les fragments qui s’unissent ou se séparent et repérer le déplacement éventuel d’un proton.

#### Solution

1. **Addition nucléophile.** L’ion hydroxyde forme une liaison avec le carbone électrophile. On obtient un seul intermédiaire tétraédrique.
2. **Élimination.** Un doublet de l’oxygène chargé reforme la liaison double du carbonyle. L’intermédiaire libère l’ion alcoolate $\mathrm{R_2O^-}$ et donne un acide carboxylique.
3. **Réaction acide-base.** L’ion alcoolate capte le proton de l’acide carboxylique. Les deux produits sont l’alcool $\mathrm{R_2OH}$ et l’ion carboxylate $\mathrm{R_1COO^-}$.

## Dureté d’une eau et pouvoir moussant d’un savon

Chaque ion calcium ou magnésium est dosé par la même réaction avec l’EDTA. On mesure donc une quantité totale d’ions, que l’on rapporte au volume d’eau prélevé.

### Q15

> [!INDICATION]
> À l’équivalence, écrire la proportion entre les quantités des deux réactifs d’après l’équation donnée. Distinguer le volume d’eau prélevé du volume d’EDTA ajouté.

#### Solution

Les coefficients de $\mathrm{X^{2+}}$ et de $\mathrm{H_2Y^{2-}}$ valent 1. La quantité d’EDTA versée à l’équivalence est donc égale à la somme des quantités initiales de calcium et de magnésium dans le prélèvement. Avec les concentrations et volumes du sujet,

$$
[\mathrm{X^{2+}}]V_\mathrm{eau}=cV_E
$$

$$
\boxed{[\mathrm{X^{2+}}]=\frac{cV_E}{V_\mathrm{eau}}}
$$

> [!PIEGE]
> Le tampon règle le pH du mélange. Le volume au dénominateur est celui de l’échantillon d’eau, puisque la concentration cherchée est celle de l’eau avant le titrage.

### Q16

> [!INDICATION]
> Utiliser le résultat de Q15 dans la définition du titre hydrotimétrique. Employer la même unité pour les deux volumes.

> [!INDICATION]
> Calculer les trois incertitudes relatives de la formule. Vérifier séparément que les unités s’annulent dans chacun des rapports.

#### Solution

$$
[\mathrm{X^{2+}}]=\frac{cV_E}{V_\mathrm{eau}}
$$

$$
[\mathrm{X^{2+}}]=1{,}76\times10^{-3}\ \mathrm{mol\cdot L^{-1}}
$$

On multiplie la valeur numérique de la concentration, exprimée en $\mathrm{mol\cdot L^{-1}}$, par $10^4$.

$$
\boxed{\mathrm{TH}=17{,}6\ {}^\circ\mathrm{f}}
$$

Le volume équivalent et son incertitude sont tous deux en millilitres. On peut faire de même pour le volume d’eau, et prendre pour $u(c)$ et $c$ la même unité de concentration, y compris le facteur $10^{-3}$.

$$
u(\mathrm{TH})=\mathrm{TH}\sqrt{\left(\frac{u(V_E)}{V_E}\right)^2+\left(\frac{u(c)}{c}\right)^2+\left(\frac{u(V_\mathrm{eau})}{V_\mathrm{eau}}\right)^2}
$$

$$
u(\mathrm{TH})=(17{,}6\ {}^\circ\mathrm{f})\sqrt{\left(\frac{0{,}1}{17{,}6}\right)^2+\left(\frac{0{,}06}{5{,}00}\right)^2+\left(\frac{0{,}03}{50{,}00}\right)^2}
$$

$$
\boxed{u(\mathrm{TH})\simeq 0{,}23\ {}^\circ\mathrm{f}}
$$

Les rapports sous la racine sont sans unité. L’incertitude-type sur le titre s’exprime donc en degrés français, comme la mesure.

### Q17

> [!INDICATION]
> Remonter du titre hydrotimétrique à la concentration en ions calcium et magnésium, puis examiner leur effet sur les ions carboxylate du savon.

#### Solution

La valeur mesurée de $17{,}6\ {}^\circ\mathrm{f}$ classe l’eau titrée parmi les eaux moyennement dures. Elle correspond à une concentration totale en ions calcium et magnésium inférieure à celle de l’eau à $30\ {}^\circ\mathrm{f}$. Ceux-ci précipitent une partie des ions carboxylate. À volume d’eau et quantité de savon égaux, moins d’ions carboxylate précipitent dans l’eau titrée, et davantage restent disponibles pour le moussage. **Le pouvoir moussant est donc plus important dans l’eau titrée.**

## Exercice 2 — Jeu de billes et gravité (5 points)

**Rappel de cours.** L’énergie mécanique est la somme de l’énergie cinétique et de l’énergie potentielle de pesanteur. Pour une bille qui roule, l’énergie cinétique comporte aussi une contribution de rotation. Le sujet donne l’expression qui tient compte de cette contribution.

### Q1

> [!INDICATION]
> Calculer un rapport entre masse et volume avec des unités cohérentes avec le tableau. Pour convertir les centimètres cubes, appliquer la conversion de longueur à chacune des trois dimensions.

#### Solution

On exprime la masse en kilogrammes et le volume en mètres cubes. Un centimètre vaut $10^{-2}\ \mathrm{m}$, d’où

$$
1\ \mathrm{cm^3}=10^{-6}\ \mathrm{m^3}
$$

La masse volumique s’obtient par

$$
\rho=\frac{m}{V}
$$

$$
\rho=\frac{8{,}51\times10^{-3}}{1{,}07\times10^{-6}}\ \mathrm{kg\cdot m^{-3}}
$$

$$
\boxed{\rho\simeq 7{,}95\times10^3\ \mathrm{kg\cdot m^{-3}}}
$$

Parmi les valeurs du tableau, la plus proche est $7{,}9\times10^3\ \mathrm{kg\cdot m^{-3}}$. **Le matériau probable est l’acier.**

### Q2

> [!INDICATION]
> Examiner l’état initial de la bille et le sens de variation de son altitude. Les deux énergies recherchées partent-elles de la même valeur ?

#### Solution

La bille démarre au repos, donc son énergie cinétique est initialement nulle. Sa vitesse augmente pendant la descente. **La courbe 1**, repérée par des croix en forme de plus, représente l’énergie cinétique.

L’énergie potentielle de pesanteur est $mgz$ pour le choix d’origine du sujet. Elle commence à une valeur positive en A et diminue quand la bille se rapproche de B. **La courbe 2**, repérée par des points pleins, représente cette énergie.

### Q3

> [!INDICATION]
> Repérer la série de points dont les valeurs correspondent à la somme des deux énergies. Décrire sa tendance à l’échelle du graphique.

#### Solution

L’énergie mécanique correspond à la courbe 3, repérée par des croix obliques. Pendant les quelque $0{,}30\ \mathrm{s}$ représentées, elle se maintient autour de $1{,}4\times10^{-2}\ \mathrm{J}$. Sur la courbe, la baisse de l’énergie potentielle compense approximativement la hausse de l’énergie cinétique.

**Les observations sont compatibles avec une énergie mécanique conservée.** Les variations visibles sont faibles devant sa valeur et ne suffisent pas à établir une perte d’énergie mécanique systématique.

### Q4

> [!INDICATION]
> Repérer sur la figure 4 les indices utilisés pour estimer une composante de la vitesse. Tester ces indices pour la toute première et la toute dernière image.

> [!INDICATION]
> Traduire ensuite les deux bornes de la fonction `range` avec la règle donnée dans l’énoncé.

#### Solution

Pour calculer `vx[i]`, le programme emploie `x[i-1]` et `x[i+1]` ainsi que les deux dates correspondantes. Il procède de même avec `z` pour `vz[i]`. Ce calcul approche la pente par une différence centrée.

- Au premier point, A, d’indice $0$, il manque une image antérieure.
- Au dernier point, B, d’indice $N-1$, il manque une image postérieure.

La boucle `range(1, N-2)` calcule la vitesse de l’indice $1$ à l’indice $N-3$. La boucle des énergies, `range(0, N-2)`, inclut l’indice $0$, où aucune vitesse n’a été estimée, et finit à $N-3$. **Les deux énergies cinétiques aux extrémités échappent ainsi à la méthode de calcul utilisée.** La condition physique de lâcher sans vitesse donne, indépendamment du pointage, une énergie cinétique nulle en A.

### Q5

> [!INDICATION]
> Pour chaque indice, utiliser l’altitude du centre de masse stockée dans le tableau. Chercher à la ligne 82 le nom de la variable qui contient déjà l’énergie cinétique.

#### Solution

À l’indice `i`, le produit `m * g * z[i]` calcule $mgz$ en joules, puisque la masse, l’intensité de la pesanteur et l’altitude sont exprimées en unités SI. La ligne 82 calcule `Ec[i]` avec le coefficient de roulement fourni par le sujet. La ligne 84 additionne les deux énergies au même indice.

```python
# Ligne 81
Ep[i] = m * g * z[i]

# Ligne 84
Em[i] = Ec[i] + Ep[i]
```

### Q6

> [!INDICATION]
> Écrire l’énergie mécanique au départ, puis à la date $t$, en utilisant l’expression de l’énergie cinétique donnée après la question de Python.

> [!INDICATION]
> La diminution d’altitude du centre de masse fournit la hauteur de chute. Repérer cette différence une fois les deux énergies mécaniques égalées.

#### Solution

L’origine de l’énergie potentielle est à l’altitude de la bille en B. Initialement, l’altitude de son centre de masse vaut $H$ et sa vitesse est nulle.

$$
E_\mathrm{m}(0)=mgH
$$

À la date $t$, le terme d’énergie cinétique tient compte du roulement sans glissement.

$$
E_\mathrm{m}(t)=\frac{7}{10}mv(t)^2+mgz(t)
$$

La conservation de l’énergie mécanique donne, après avoir regroupé les énergies potentielles,

$$
\frac{7}{10}mv(t)^2=mg[H-z(t)]
$$

Le terme entre crochets est par définition $h(t)$, qui augmente à mesure que la bille descend. La masse se simplifie.

$$
v(t)^2=\frac{10}{7}gh(t)
$$

On prend la racine positive ou nulle, puisque $v(t)$ désigne la valeur de la vitesse.

$$
\boxed{v(t)=\sqrt{\frac{10}{7}gh(t)}}
$$

> [!METHODE]
> En introduisant directement la différence d’altitude entre le départ et l’instant étudié, on exprime l’énergie cinétique gagnée à partir de l’énergie potentielle perdue.

### Q7

> [!INDICATION]
> Transformer l’expression de Q6 pour isoler la grandeur placée en ordonnée sur la figure 5. Examiner la forme de la fonction obtenue.

#### Solution

Le graphique porte la vitesse au carré en ordonnée et la hauteur de chute en abscisse. En élevant au carré la relation précédente,

$$
v(t)^2=\frac{10}{7}g\,h(t)
$$

Le coefficient de $h(t)$ est constant pour un même lieu, et le carré de la vitesse s’annule pour une hauteur de chute nulle. **Une droite passant par l’origine est donc cohérente avec la relation de Q6.**

### Q8

> [!INDICATION]
> Mettre côte à côte les deux expressions de $v(t)^2$ en fonction de $h(t)$ et identifier le coefficient directeur.

#### Solution

La modélisation donne comme pente $k$, et l’expression théorique obtenue à la Q7 donne $\frac{10}{7}g$. L’identification des pentes conduit à

$$
k=\frac{10}{7}g
$$

$$
g=\frac{7}{10}k
$$

La pente est une vitesse au carré divisée par une longueur. Elle s’exprime donc en $\mathrm{m\cdot s^{-2}}$, comme $g$. La valeur fournie est $14{,}53\ \mathrm{m\cdot s^{-2}}$.

$$
\boxed{g\simeq 10{,}17\ \mathrm{m\cdot s^{-2}}}
$$

### Q9

> [!INDICATION]
> Faire la moyenne des huit valeurs. Exprimer ensuite la distance à la référence en nombre d’incertitudes-types sur la moyenne.

> [!INDICATION]
> Comparer l’écart normalisé obtenu au seuil usuel de compatibilité.

#### Solution

On calcule la moyenne arithmétique des résultats du tableau.

$$
g_\mathrm{moy}=\frac{1}{8}\sum_{j=1}^{8}g_j
$$

$$
g_\mathrm{moy}\simeq 9{,}98\ \mathrm{m\cdot s^{-2}}
$$

On utilise $g_\mathrm{ref}=9{,}81\ \mathrm{m\cdot s^{-2}}$ et l’incertitude-type sur la moyenne donnée dans l’énoncé, $u(g_\mathrm{moy})=0{,}11\ \mathrm{m\cdot s^{-2}}$.

$$
z_g=\frac{|g_\mathrm{moy}-g_\mathrm{ref}|}{u(g_\mathrm{moy})}
$$

$$
z_g\simeq 1{,}5
$$

Le quotient est sans unité, et inférieur à 2. **Le résultat est compatible avec la valeur de référence au regard de l’incertitude annoncée.** Le circuit permet d’estimer $g$ à environ $9{,}98\ \mathrm{m\cdot s^{-2}}$ avec la précision atteinte par cette série de mesures.

> [!METHODE]
> Garder les chiffres intermédiaires de la moyenne pour calculer l’écart normalisé. Le quotient mesure le décalage en unités d’incertitude-type et permet de juger sa taille à l’échelle de l’expérience.

## Exercice 3 — Utilisation médicale du technétium (6 points)

## 1. Production de technétium

**Rappel de cours.** Dans la notation ${}^A_Z\mathrm{X}$, $Z$ détermine l’élément et $A$ dénombre les nucléons. L’écriture d’une désintégration s’appuie sur la conservation du nombre de masse et de la charge électrique.

### Q1

> [!INDICATION]
> Relever le numéro atomique du molybdène sur le diagramme. Distinguer le nombre de nucléons du nombre de neutrons.

#### Solution

Le numéro atomique $Z=42$ donne le nombre de protons. Le nombre de masse $A=99$ est la somme des nombres de protons et de neutrons. Le nombre de neutrons vaut

$$
N=A-Z
$$

$$
N=57
$$

**Le molybdène 99 contient 42 protons et 57 neutrons.**

### Q2

> [!INDICATION]
> Déterminer quelle coordonnée doit être commune pour que deux noyaux correspondent au même élément. Utiliser ensuite la légende pour trouver les cases stables.

#### Solution

Des noyaux isotopes ont le même nombre de protons et des nombres de neutrons différents. Ils appartiennent donc à la même colonne du diagramme $(N,Z)$ et occupent des lignes différentes. On cherche dans la colonne $Z=42$ et on retient deux cases qui portent le gris associé aux noyaux stables. **Le molybdène 96 et le molybdène 98** répondent à la question, soit ${}^{96}_{42}\mathrm{Mo}$ et ${}^{98}_{42}\mathrm{Mo}$.

### Q3

> [!INDICATION]
> Comparer les nombres de masse et les numéros atomiques des noyaux père et fils. Déterminer le nombre de charge que la particule émise doit emporter.

#### Solution

Le noyau fils de technétium a un nombre de masse de 99 et un numéro atomique de 43. L’écart des nombres de masse est nul. La charge du noyau fils a augmenté d’une unité, donc la particule $\beta$ emporte une charge $-e$. Elle est caractérisée, dans l’écriture nucléaire, par un nombre de masse nul et un nombre de charge $-1$.

$$
\boxed{{}^{99}_{42}\mathrm{Mo}\longrightarrow{}^{99}_{43}\mathrm{Tc}^{*}+{}^{0}_{-1}\mathrm{e}}
$$

Il s’agit d’une **désintégration $\beta^-$ avec émission d’un électron**.

### Q4

> [!INDICATION]
> Exprimer les deux demi-vies dans des unités comparables. Se demander quel noyau constitue la réserve qui alimente la production de technétium.

#### Solution

Le temps de demi-vie est la durée au terme de laquelle le nombre de noyaux radioactifs initialement présents dans un échantillon a été divisé par deux par désintégration. En l’absence de renouvellement, une journée correspond à quatre demi-vies du technétium excité et il reste alors un seizième des noyaux.

Les noyaux de technétium se reforment grâce à la désintégration du molybdène. La demi-vie de celui-ci vaut 66 h, soit 2,75 jours. Le débit de production est proportionnel à l’activité du molybdène. Il est divisé par deux après 66 h et par quatre après 132 h. **La source reste exploitable à l’échelle de quelques jours.** La durée précise dépend de l’activité nécessaire à l’examen.

## 2. Utilisation médicale de technétium en scintigraphie

Pour identifier le rayonnement détecté, on passe de l’énergie d’un photon à sa fréquence. Pour prévoir l’activité au cours du temps, on applique une loi de décroissance au nombre de noyaux radioactifs, puis on utilise la proportionnalité entre ce nombre et l’activité.

### Q5

> [!INDICATION]
> Convertir l’énergie donnée en joules et utiliser la relation de Planck. Comparer ensuite la fréquence calculée à la frontière du domaine détecté par la caméra.

#### Solution

Le préfixe kilo multiplie l’unité électronvolt par $10^3$. La conversion en joules donne

$$
E_\mathrm{Tc}=(141\times10^3)(1{,}60\times10^{-19})\ \mathrm{J}
$$

$$
E_\mathrm{Tc}\simeq 2{,}26\times10^{-14}\ \mathrm{J}
$$

La relation de Planck s’écrit $E_\mathrm{Tc}=h\nu$. La fréquence vaut donc

$$
\nu=\frac{E_\mathrm{Tc}}{h}
$$

$$
\nu\simeq 3{,}40\times10^{19}\ \mathrm{Hz}
$$

Sur le diagramme de l’énoncé, le domaine gamma commence vers $3\times10^{19}\ \mathrm{Hz}$. **La fréquence calculée appartient au domaine gamma, que la gamma-caméra est conçue pour détecter.**

### Q6

> [!INDICATION]
> Identifier qui manipule la seringue, puis expliquer l’intérêt d’interposer une matière dense entre cette personne et la solution radioactive.

#### Solution

La solution émet des photons gamma pendant la manipulation. Le verre au plomb absorbe ou diffuse une partie de ces photons, ce qui réduit le rayonnement transmis. **Le protège-seringue limite l’exposition de la personne qui effectue l’injection.** Sa transparence permet de contrôler visuellement la seringue pendant le geste.

### Q7

> [!INDICATION]
> Reconnaître la forme de l’équation différentielle et utiliser le nombre de noyaux connu à la date initiale pour établir la solution particulière.

#### Solution

L’équation donnée se réécrit sous la forme

$$
N'(t)=-\lambda N(t)
$$

Pour une équation $y'=ay$ à coefficient constant, les solutions sont les multiples de $\mathrm{e}^{at}$. Ici, $a$ vaut $-\lambda$.

$$
N(t)=C\mathrm{e}^{-\lambda t}
$$

À la date initiale, l’exponentielle vaut 1. La condition $N(0)=N_0$ fixe donc $C$.

$$
\boxed{N(t)=N_0\mathrm{e}^{-\lambda t}}
$$

On peut vérifier que la dérivée est le produit de $N(t)$ par $-\lambda$. Pour $\lambda>0$, la solution décroît, comme attendu pour un échantillon radioactif isolé.

### Q8

> [!INDICATION]
> Remplacer $N(t)$ dans l’expression de l’activité. Évaluer la même relation à l’instant initial pour identifier le facteur constant.

#### Solution

L’activité est le nombre de désintégrations par unité de temps, exprimé en becquerels lorsque l’unité de temps est la seconde. À tout instant,

$$
A(t)=\lambda N(t)
$$

On insère le résultat de Q7.

$$
A(t)=\lambda N_0\mathrm{e}^{-\lambda t}
$$

À l’instant initial,

$$
A_0=\lambda N_0
$$

L’activité décroît donc selon la même loi que le nombre de noyaux.

$$
\boxed{A(t)=A_0\mathrm{e}^{-\lambda t}}
$$

### Q9

> [!INDICATION]
> Imposer la condition de demi-vie à la loi obtenue en Q7. Après simplification par le nombre initial de noyaux, employer le logarithme népérien.

#### Solution

Le temps de demi-vie vérifie

$$
N(t_{1/2})=\frac{N_0}{2}
$$

En utilisant la loi de décroissance et en divisant par $N_0$,

$$
\mathrm{e}^{-\lambda t_{1/2}}=\frac12
$$

Le logarithme de $1/2$ vaut $-\ln 2$. On en déduit

$$
\lambda t_{1/2}=\ln 2
$$

$$
\boxed{\lambda=\frac{\ln 2}{t_{1/2}}}
$$

Si on exprime la demi-vie en heures, $\lambda$ s’exprime en $\mathrm{h^{-1}}$. Le produit $\lambda t$ dans l’exponentielle est alors sans unité pour $t$ exprimé en heures.

### Q10

> [!INDICATION]
> Écrire le seuil en fonction de l’activité initiale. Déterminer la date où la fonction décroissante atteint exactement ce seuil.

> [!INDICATION]
> Simplifier par l’activité initiale, puis isoler le temps avec un logarithme. Utiliser des unités de temps cohérentes avec la demi-vie.

#### Solution

La décroissance radioactive est le seul mécanisme de diminution retenu dans la question. On note $t_*$ l’instant où l’activité devient égale à $3\ \%$ de sa valeur initiale.

$$
A(t_*)=0{,}03 A_0
$$

En divisant par $A_0$, on obtient

$$
\mathrm{e}^{-\lambda t_*}=0{,}03
$$

En prenant le logarithme,

$$
t_*=\frac{\ln(1/0{,}03)}{\lambda}
$$

$$
t_*=\frac{t_{1/2}}{\ln 2}\ln\left(\frac{1}{0{,}03}\right)
$$

Pour $t_{1/2}=6\ \mathrm{h}$,

$$
t_*\simeq 30{,}35\ \mathrm{h}
$$

L’activité est supérieure au seuil jusqu’à cet instant. **Dans le modèle du sujet, les précautions durent environ 30 h 20 min après l’injection.** On peut vérifier l’ordre de grandeur en cinq demi-vies. Après 30 h, il reste un trente-deuxième de l’activité initiale, soit un peu plus de $3\ \%$.

## 3. Pistes pratiques pour gérer les périodes de pénurie de technétium 99

### Q11

> [!INDICATION]
> Utiliser le tableau pour comparer un aspect pratique de l’examen et un aspect économique. Préciser l’unité de la donnée qui sert à la seconde comparaison.

#### Solution

**Avantage.** L’examen cardiaque au thallium 201 nécessite une seule injection, alors que celui au technétium 99 en nécessite deux.

**Inconvénient.** Le coût par unité d’activité est de 0,8267 €/MBq pour le thallium et de 0,0378 €/MBq pour le technétium. Il est donc environ 22 fois plus élevé pour le thallium. La comparaison porte sur une activité donnée, comme l’indique l’unité €/MBq.

## Bilan

- **Suivre une transformation chimique.** Partir des coefficients stœchiométriques pour déterminer la quantité de matière recherchée. Une mesure à une date donnée renseigne sur l’avancement atteint, et sa répétition permet de calculer une vitesse d’évolution.
- **Exploiter une droite expérimentale.** Choisir les grandeurs à porter sur les axes à partir du modèle physique. Identifier la pente et son unité avant d’en déduire un paramètre, puis exprimer l’écart à la référence en incertitudes-types.
- **Travailler avec une décroissance exponentielle.** Appliquer la condition initiale à la solution de l’équation différentielle. Rapporter le seuil à l’activité initiale et contrôler le temps obtenu en comptant le nombre de demi-vies.
