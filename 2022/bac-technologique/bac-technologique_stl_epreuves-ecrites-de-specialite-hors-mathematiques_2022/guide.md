# Bac technologique STL — Épreuves écrites de spécialité hors mathématiques 2022 · Corrigé guidé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | GPT-6.2 Sol | max · standard | non renseignée | — |
| Révision | GPT-6.3 Astra | ultra · standard | 15/12/2026 | [voir le diff](https://github.com/knoel99/corriges-concours/commit/0847e4b0cddb2b8129b38b3052d0d03e05d76ff8#diff-72db58ae5bdb1d16f52ff32f15959af1f590d7eaf0e9c84675d9d8cfa77fcfc9) |

## Présentation du sujet

Cette épreuve de sciences physiques et chimiques en laboratoire, intitulée « À propos du jus d’orange », dure 3 heures. La calculatrice en mode examen ou sans mémoire est autorisée. La partie 1, sur 10 points, est obligatoire. Il faut indiquer sur la copie les deux parties choisies parmi A, B et C, sur 5 points chacune. La page 15, qui porte la construction de réfraction, est à rendre.

Les quatre parties mobilisent des méthodes différentes. La partie 1 associe la synthèse et la stéréochimie de la vitamine C à l’étude de la lumière. La partie A articule deux réactions pour doser la vitamine C. La partie B combine bilan énergétique et lecture d’un programme de régulation. La partie C compare deux méthodes de mesure du niveau dans une cuve. Les 45 questions sont couvertes ci-dessous avec leurs repères d’origine sous les titres Q1 à Q45.

Sur trois heures, on peut réserver environ 1 h 25 à la partie commune, 40 min à chacune des options retenues et 15 min à la relecture. L’identification des groupes chimiques, le calcul de la puissance thermique et le placement du capteur de pression sont des points d’entrée directs. Le titrage en retour et la comparaison de mesures demandent de garder les résultats intermédiaires et leurs unités. Chercher d’abord chaque question, puis ouvrir une indication pour reprendre le raisonnement.

## Partie 1 — La molécule d’acide ascorbique

On suit la transformation du D-glucose en acide ascorbique, puis on compare deux stéréoisomères selon leur structure et leurs propriétés optiques.

**Rappels de cours**

- Un ester contient un groupe carbonyle lié à un oxygène qui est lui-même lié à un autre carbone. Lorsque le motif est inclus dans un cycle, l’ester est une lactone.
- Un carbone tétraédrique portant quatre groupes différents est asymétrique. Des énantiomères sont deux molécules images l’une de l’autre dans un miroir et non superposables.
- À une interface, les angles de la loi de Snell-Descartes sont mesurés depuis la normale. Dans un milieu optiquement actif, le plan de polarisation d’une lumière rectilignement polarisée peut tourner.

### Q1

**1.1**

> [!INDICATION]
> Regarder les deux oxygènes du motif entouré et distinguer leurs liaisons au carbone du carbonyle.

#### Solution

Le carbone entouré est doublement lié à un oxygène et simplement lié à un second oxygène. Celui-ci est attaché à un autre carbone du cycle. Le motif $\mathrm{-C(=O)-O-}$ est celui d’un **ester**. Dans cette molécule, il se trouve dans un cycle à cinq atomes et constitue une lactone.

### Q2

**1.2**

> [!INDICATION]
> Suivre le carbone terminal qui porte une double liaison à l’oxygène dans la première structure du document 1. Identifier le groupe qu’il porte dans la deuxième.

#### Solution

Dans la forme du D-glucose dessinée, le carbone terminal doublement lié à l’oxygène fait partie du groupe $\mathrm{-CHO}$, caractéristique d’un **aldéhyde**. L’hydrogénation de l’étape 1 transforme ce groupe en $\mathrm{-CH_2OH}$. La fonction qui apparaît dans le D-sorbitol est un **alcool primaire**, puisque le carbone portant le groupe hydroxyle est relié à un seul autre carbone.

### Q3

**1.3**

> [!INDICATION]
> Associer les fonctions des réactifs à la fonction formée. Vérifier où se trouvent les deux groupes qui réagissent.

#### Solution

Le groupe carboxyle réagit avec un hydroxyle d’une fonction alcool du même intermédiaire. La liaison créée entre le carbone du carboxyle et l’oxygène issu de l’alcool ferme le cycle et forme une fonction ester. On choisit donc **estérification**. Elle est **intramoléculaire**.

### Q4

**1.4**

> [!INDICATION]
> Faire le bilan des atomes éliminés lorsque l’acide et l’alcool forment la liaison ester.

#### Solution

Dans le bilan de l’estérification, un groupe $\mathrm{OH}$ de la fonction acide et un hydrogène de la fonction alcool forment une molécule de $\mathrm{H_2O}$. L’acide ascorbique et **l’eau** sont les produits demandés.

### Q5

**1.5**

> [!INDICATION]
> Convertir la masse annuelle dans l’unité qui correspond à la masse molaire. Écrire ensuite la relation entre masse et quantité de matière.

#### Solution

Une tonne représente un million de grammes. Pour la masse d’acide ascorbique produite, la conversion donne

$$
m_a = 8{,}0\times10^{10}\ \mathrm{g}
$$

La masse molaire $M_a$ vaut $176\ \mathrm{g\,mol^{-1}}$.

$$
n_a = \frac{m_a}{M_a}
$$

$$
n_a = \frac{8{,}0\times10^{10}\ \mathrm{g}}{176\ \mathrm{g\,mol^{-1}}}
$$

$$
\boxed{n_a \simeq 4{,}55\times10^8\ \mathrm{mol}}
$$

### Q6

**1.6**

> [!INDICATION]
> Écrire le rendement comme le rapport d’une quantité réellement obtenue à la quantité maximale prévue par la stœchiométrie.

> [!INDICATION]
> Relier la quantité maximale d’acide ascorbique à la quantité de glucose engagée. Passer à la masse à la fin du raisonnement.

#### Solution

Le rapport stœchiométrique donné est de un pour un. Pour une quantité $n_G$ de glucose, la quantité maximale d’acide ascorbique est donc $n_G$. Avec $\eta=0{,}60$, on a

$$
\eta = \frac{n_a}{n_G}
$$

$$
n_G = \frac{n_a}{\eta}
$$

En multipliant par la masse molaire du glucose, on obtient

$$
m_G = \frac{M_Gm_a}{M_a\eta}
$$

Le quotient des masses molaires est sans unité, si bien qu’on peut garder $m_a$ en tonnes dans cette expression.

$$
m_G = \frac{180\times 80\,000}{176\times0{,}60}\ \mathrm{t}
$$

$$
\boxed{m_G \simeq 1{,}36\times10^5\ \mathrm{t}}
$$

> [!METHODE]
> Pour dimensionner un réactif à partir d’une quantité de produit visée, remonter d’abord au produit théorique en divisant par le rendement. Appliquer ensuite le rapport stœchiométrique.

### Q7

**1.7**

> [!INDICATION]
> Repérer les carbones qui portent quatre liaisons simples. Examiner séparément les quatre groupes attachés à chacun, y compris les hydrogènes.

> [!INDICATION]
> Compter les choix de configuration sur chaque centre, puis regarder si une symétrie pourrait rendre deux des combinaisons identiques.

#### Solution

La représentation ci-dessous montre l’enchaînement des groupes de la formule donnée. Le trait supérieur relie l’oxygène au premier carbone étoilé pour fermer le cycle.

```text
┌───────────────────┐
│                   │
O—C(=O)—C(OH)=C(OH)—C*H—C*H(OH)—CH2—OH
```

- Le $\mathrm{C^{*}H}$ du cycle est lié à un hydrogène, à l’oxygène de l’ester, au carbone voisin du cycle et au carbone hydroxylé de la chaîne latérale.
- Le $\mathrm{C^{*}H(OH)}$ de la chaîne latérale est lié à un hydrogène, au groupe $\mathrm{OH}$, au groupe $\mathrm{CH_2OH}$ et au carbone asymétrique du cycle.

On peut choisir deux configurations pour chacun des deux centres. Leurs environnements sont différents, donc aucune symétrie n’identifie les combinaisons. Le petit cycle fixe la géométrie de sa double liaison.

$$
N = 2^2
$$

$$
\boxed{N = 4}
$$

> [!PIEGE]
> Sur le $\mathrm{CH_2OH}$ terminal, deux des groupes attachés au même carbone sont deux hydrogènes identiques. Les carbones de la liaison double et du carbonyle sont trigonaux.

### Q8

**1.8**

> [!INDICATION]
> Comparer le sens des liaisons en avant et en arrière du plan pour chacun des centres asymétriques dans le document 2.

#### Solution

Les deux molécules ont le même enchaînement d’atomes. Le document 2 représente en arrière du plan l’hydrogène du carbone cyclique et le groupe hydroxyle du carbone latéral dans la structure L. Ces deux groupes pointent vers l’avant dans la structure D. La configuration est inversée aux deux centres. On obtient des **images miroir non superposables**, donc des **énantiomères**.

### Q9

**1.9**

> [!INDICATION]
> Rappeler l’origine des bandes d’un spectre infrarouge. Examiner l’effet d’une réflexion de la molécule sur ses liaisons et ses vibrations.

#### Solution

Les bandes infrarouges correspondent à l’absorption par les vibrations de la molécule. Les deux énantiomères ont les mêmes types de liaisons et leurs mouvements de vibration se correspondent par réflexion. En spectroscopie infrarouge usuelle, dans les mêmes conditions, les bandes se trouvent donc aux mêmes nombres d’onde. **Les deux spectres sont identiques.**

### Q10

**1.10**

> [!INDICATION]
> Utiliser la célérité dans le vide comme référence. Demander quel rapport augmente quand la lumière se propage plus lentement dans le milieu.

#### Solution

L’indice de réfraction d’un milieu est le rapport de la célérité $c$ de la lumière dans le vide à la célérité $v$ de cette lumière dans le milieu.

$$
\boxed{n = \frac{c}{v}}
$$

Les deux célérités sont dans la même unité, donc l’indice est sans dimension. La précision sur la température et le doublet D fixe les conditions de la mesure.

### Q11

**1.11**

> [!INDICATION]
> Lire l’abscisse du trait indiqué par la flèche au document 3 et comparer à la bande des longueurs d’onde visibles.

#### Solution

Sur l’axe des longueurs d’onde du document 3, le trait du doublet D est juste en deçà de $600\ \mathrm{nm}$, **vers $590\ \mathrm{nm}$**. Le visible s’étend approximativement de $380$ à $780\ \mathrm{nm}$. Le doublet du sodium est **visible**, dans le jaune.

### Q12

**1.12**

> [!INDICATION]
> Identifier le point d’incidence et le trait perpendiculaire à la séparation des milieux. Pour lire l’angle d’incidence, partir de ce trait du côté de l’air.

> [!INDICATION]
> Employer la loi de Snell-Descartes et la fonction arcsinus en mode degrés. Comparer les indices pour anticiper le sens de déviation.

#### Solution

Le rayon incident arrive de l’air sur l’interface horizontale au point $I$. On centre l’arc en $I$, entre la demi-normale ascendante et le rayon incident en haut à gauche. Le cercle gradué de la page 15 donne

$$
i \simeq 40^\circ
$$

Le second milieu du schéma est l’acide ascorbique, d’indice $1{,}51$. La loi de la réfraction et son inversion donnent

$$
n_{\mathrm{air}}\sin i = n_{\mathrm{acide}}\sin r
$$

$$
\sin r = \frac{1{,}00}{1{,}51}\sin(40^\circ)
$$

$$
\sin r \simeq 0{,}426
$$

$$
\boxed{r \simeq 25{,}2^\circ}
$$

Sur le document-réponse, compter environ $25^\circ$ depuis la demi-normale du bas, vers la droite. Tracer le rayon de $I$ vers la graduation obtenue et le flécher vers le milieu réfractant. Dessiner le second arc, centré en $I$, entre la demi-normale descendante et ce rayon.

Schéma de la construction (angles indiqués, tracé non à l’échelle)

```text
Rayon incident      Normale
        ╲              ┆
          ↘            ┆
           ╲   i ≈ 40° ┆
             ╲         ┆        Air
               ╲       ┆
                ╲  ╭───┤
                  ╲    ┆
                    ╲  ┆
                     ╲ ┆
───────────────────────I───────────────────────
                       ┆╲
                       ┆ ╲
                       ┆  ╲
                       ├──╯╲
  Acide ascorbique     ┆    ╲  r ≈ 25,2°
                       ┆     ╲
                       ┆      ↘
                       ┆       ╲
                       ┆        ╲  Rayon réfracté
```

> [!METHODE]
> Quand le rayon entre dans le milieu d’indice plus grand, son angle avec la normale diminue. Ici, $25^\circ$ est bien inférieur à $40^\circ$.

### Q13

**1.13**

> [!INDICATION]
> Lire la ligne de l’indice de réfraction du document 2 et vérifier les conditions de mesure des deux valeurs.

#### Solution

Les deux formes ont un indice de réfraction de **$1{,}5101$ à $25\,^\circ\mathrm C$ pour le doublet D**. L’appareil donne la même valeur pour les deux énantiomères dans les conditions considérées. La mesure de l’indice ne permet donc pas de les identifier séparément.

### Q14

**1.14**

> [!INDICATION]
> Rappeler les grandeurs physiques qui oscillent dans une onde lumineuse et leur orientation par rapport au sens de propagation.

#### Solution

La lumière est une **onde électromagnétique**. Les champs électrique et magnétique d’une onde plane lumineuse oscillent perpendiculairement à la direction de propagation, d’où le caractère transversal de l’onde. La lumière peut se propager dans le vide.

### Q15

**1.15**

> [!INDICATION]
> Placer l’étape b par rapport au polariseur et à la cuve. Déterminer la composante du champ électrique sélectionnée jusque-là.

#### Solution

À l’étape b, la lumière a traversé le polariseur et entre dans la cuve. Le polariseur sélectionne la composante du champ électrique parallèle à son axe de transmission. La lumière est **polarisée rectilignement suivant cet axe**.

### Q16

**1.16**

> [!INDICATION]
> Additionner les rotations des deux constituants de la cuve en tenant compte de leurs concentrations et des données du document 2.

> [!INDICATION]
> Comparer ensuite la direction de polarisation à la sortie de la cuve avec l’axe de transmission de l’analyseur.

#### Solution

Dans le mélange racémique, les deux énantiomères sont présents à parts égales et leur masse molaire est la même. Ils ont donc la même concentration massique. Dans une même cuve, chaque rotation est proportionnelle au pouvoir rotatoire spécifique et à la concentration massique de l’espèce. Les deux pouvoirs rotatoires valent respectivement $+21$ et $-21$ dans les mêmes unités. Les rotations se compensent exactement.

Le champ électrique à l’étape c est toujours polarisé selon l’axe du premier polariseur. L’analyseur croisé a un axe de transmission perpendiculaire, de sorte que **l’observateur voit l’extinction à l’étape d**.

> [!METHODE]
> La lettre L ou D indique la configuration conventionnelle. Pour connaître le sens de la rotation, lire le signe du pouvoir rotatoire dans le document.

## Partie A — Teneur en vitamine C d’un jus d’orange

Un titrage à la soude met en évidence le manque de sélectivité du dosage acido-basique dans le jus. Le titrage en retour exploite ensuite la quantité de diiode restante pour retrouver celle consommée par la vitamine C.

**Rappels de cours**

- Un acide cède un proton à une base. Pour une réaction dans l’eau, l’activité du solvant est prise égale à 1.
- À l’équivalence, les quantités des réactifs sont dans les proportions indiquées par les coefficients de l’équation support.
- Pour un titrage en retour, l’excès de réactif est calculé au deuxième stade. La quantité consommée au premier stade est obtenue par différence.
- La moyenne de mesures répétées estime la valeur cherchée. L’incertitude-type de cette moyenne se calcule en divisant l’écart-type expérimental par la racine du nombre de mesures indépendantes.

### Q17

**A1**

> [!INDICATION]
> Dans chaque couple acide-base, identifier le membre qui perd un proton et le membre qui le capte. Écrire les deux formes obtenues après le transfert.

#### Solution

L’acide ascorbique $\mathrm{HA}$ cède un proton et devient l’ion ascorbate $\mathrm{A^-}$. L’ion hydroxyde, qui appartient au couple eau/hydroxyde, capte ce proton et devient une molécule d’eau.

$$
\boxed{\mathrm{HA(aq)}+\mathrm{HO^-}(aq)\longrightarrow\mathrm{A^-}(aq)+\mathrm{H_2O}(\ell)}
$$

La charge totale est $-1$ avant et après la réaction. Tous les coefficients stœchiométriques valent 1.

### Q18

**A2**

> [!INDICATION]
> Appliquer la définition du quotient de réaction à l’équation de A1 en tenant compte de l’état physique de chaque espèce.

#### Solution

Pour les espèces dissoutes, on emploie les concentrations rapportées à $c^\circ=1\ \mathrm{mol\,L^{-1}}$. Le produit dissous est l’ion ascorbate. Les deux réactifs dissous sont l’acide ascorbique et l’ion hydroxyde. L’eau est le solvant, avec une activité égale à 1.

$$
\boxed{Q_{r,\text{éq}} = \frac{c^\circ[\mathrm{A^-}]_{\text{éq}}}{[\mathrm{HA}]_{\text{éq}}[\mathrm{HO^-}]_{\text{éq}}}}
$$

À l’équilibre, le quotient vaut $K$. En exprimant les concentrations en $\mathrm{mol\,L^{-1}}$, on peut remplacer $c^\circ$ par sa valeur numérique, 1.

### Q19

**A3**

> [!INDICATION]
> Écrire les équations auxquelles se rapportent $K_{a1}$ et $K_e$. Repérer l’ion commun aux deux expressions.

> [!INDICATION]
> Former leur quotient et rapprocher l’expression obtenue de celle de A2.

#### Solution

Pour la constante d’acidité, on considère la dissociation de l’acide dans l’eau.

$$
\mathrm{HA(aq)}+\mathrm{H_2O}(\ell) \rightleftharpoons \mathrm{A^-}(aq)+\mathrm{H_3O^+}(aq)
$$

$$
K_{a1} = \frac{[\mathrm{A^-}]_{\text{éq}}[\mathrm{H_3O^+}]_{\text{éq}}}{c^\circ[\mathrm{HA}]_{\text{éq}}}
$$

Le produit ionique de l’eau provient de l’autoprotolyse, qui forme en quantités égales des ions oxonium et hydroxyde à partir de l’eau.

$$
K_e = \frac{[\mathrm{H_3O^+}]_{\text{éq}}[\mathrm{HO^-}]_{\text{éq}}}{(c^\circ)^2}
$$

La concentration d’oxonium se simplifie en divisant les deux expressions.

$$
\frac{K_{a1}}{K_e} = \frac{c^\circ[\mathrm{A^-}]_{\text{éq}}}{[\mathrm{HA}]_{\text{éq}}[\mathrm{HO^-}]_{\text{éq}}}
$$

Le membre de droite est le quotient de A2, pris à l’équilibre.

$$
\boxed{K = \frac{K_{a1}}{K_e}}
$$

### Q20

**A4**

> [!INDICATION]
> Utiliser les puissances de dix données à $25\,^\circ\mathrm C$, puis comparer le résultat au critère indiqué par l’énoncé.

#### Solution

Le quotient des constantes vaut

$$
K = \frac{10^{-4{,}1}}{10^{-14}}
$$

$$
K = 10^{9{,}9}
$$

$$
\boxed{K \simeq 7{,}9\times10^9}
$$

Cette valeur dépasse de très loin $10^3$. La réaction est considérée totale d’après le critère proposé. Sa rapidité et son caractère total conviennent à un titrage acido-basique en solution d’acide ascorbique seul.

### Q21

**A5**

> [!INDICATION]
> Chercher dans le document 5 un autre constituant qui peut céder un proton au titrant.

#### Solution

Le document 5 indique $1{,}5\ \mathrm g$ d’acide citrique pour $100\ \mathrm{mL}$ de jus. L’acide citrique réagit lui aussi avec les ions hydroxyde. Au cours du titrage direct, la soude servirait donc aussi à neutraliser cet acide. **Le volume versé ne mesure pas sélectivement la teneur en acide ascorbique.**

### Q22

**A6**

> [!INDICATION]
> Distinguer la solution versée goutte à goutte de celle qui a été introduite initialement en excès. Chercher ce qui reste de cette dernière dans le bécher au moment du titrage.

#### Solution

La burette contient le thiosulfate de sodium, dont l’ion thiosulfate est l’espèce titrante. Le bécher contient le jus filtré après sa réaction avec le diiode et quelques gouttes d’empois d’amidon. L’espèce titrée est le diiode encore présent après cette première réaction.

```text
              │─  │  Burette graduée
    Support ──┼─  │  Solution de thiosulfate de sodium
              │─  │  Ion thiosulfate S2O3^2−(aq), espèce titrante
              └─┬─┘
               ─┼─   Robinet
                ↓    Ajout goutte à goutte
        │               │  Bécher
        │~~~~~~~~~~~~~~~│  Jus après réaction avec le diiode
        │               │  Diiode I2(aq) restant, espèce titrée
        │      ━━━      │  Empois d’amidon et barreau aimanté
        └───────────────┘
        Agitateur magnétique
```

Le barreau et l’agitateur homogénéisent le mélange après chaque ajout de titrant. Le volume équivalent est relevé sur la burette.

### Q23

**A7**

> [!INDICATION]
> Utiliser le sens donné à « proportions stœchiométriques » dans la réaction support. Relier la teinte de l’indicateur à l’espèce qui s’épuise.

#### Solution

L’équivalence est atteinte quand le thiosulfate versé et le diiode présent avant ce deuxième stade sont dans les proportions stœchiométriques. L’équation impose deux moles de thiosulfate pour une mole de diiode restante au début du titrage.

L’empois d’amidon donne un bleu intense en présence de diiode. Quand tout ce diiode a réagi, le bleu disparaît. On repère l’équivalence par **le passage durable du bleu intense à l’état incolore**, selon les couleurs indiquées dans le sujet.

### Q24

**A8**

> [!INDICATION]
> Calculer la moyenne de la série du document 7 et utiliser la formule d’écart-type avec son diviseur expérimental.

> [!INDICATION]
> Passer de l’écart-type des mesures à l’incertitude de la moyenne. Choisir la précision d’écriture de la moyenne après l’arrondi de l’incertitude.

#### Solution

Les mesures sont numérotées par $i$ de 1 à 8. La somme des volumes vaut $56{,}55\ \mathrm{mL}$ et la moyenne estime $V_E$.

$$
\overline V_E = \frac{\sum_i V_{E,i}}{8}
$$

$$
\overline V_E = 7{,}06875\ \mathrm{mL}
$$

On remplace chaque mesure dans la formule du document 7 en gardant la moyenne non arrondie.

$$
s = \sqrt{\frac{\sum_i (V_{E,i}-\overline V_E)^2}{7}}
$$

$$
s \simeq 0{,}2069\ \mathrm{mL}
$$

$$
u(V_E) = \frac{s}{\sqrt{8}}
$$

$$
u(V_E) \simeq 0{,}0732\ \mathrm{mL}
$$

On écrit l’incertitude à un chiffre significatif et le volume au même rang décimal.

$$
\boxed{V_E = (7{,}07\pm0{,}07)\ \mathrm{mL}}
$$

> [!PIEGE]
> Le dénominateur de la variance expérimentale est $n-1$. Celui qui transforme l’écart-type expérimental en incertitude-type de la moyenne est $\sqrt n$.

### Q25

**A9**

> [!INDICATION]
> Les données utiles sont celles de la solution de diiode introduite dans le bécher. Mettre son volume en litres.

#### Solution

Le document 6 donne $10{,}0\ \mathrm{mL}$ de diiode à la concentration $5{,}00\times10^{-3}\ \mathrm{mol\,L^{-1}}$. La quantité introduite est le produit de la concentration par le volume de cette solution.

$$
n_1 = C_1V_1
$$

$$
n_1 = (5{,}00\times10^{-3})(10{,}0\times10^{-3})\ \mathrm{mol}
$$

$$
\boxed{n_1 = 5{,}00\times10^{-5}\ \mathrm{mol}}
$$

### Q26

**A10**

> [!INDICATION]
> Lire les deux coefficients des réactifs dans l’équation 2 et relier la quantité de thiosulfate à $V_E$.

#### Solution

L’équation support est

$$
\mathrm{I_2}(aq)+2\,\mathrm{S_2O_3^{2-}}(aq)\longrightarrow 2\,\mathrm{I^-}(aq)+\mathrm{S_4O_6^{2-}}(aq)
$$

À l’équivalence, la quantité de thiosulfate versée est deux fois la quantité initiale de diiode de ce deuxième stade. On en déduit

$$
n_{\mathrm{restant}} = \frac{C_2V_E}{2}
$$

$$
n_{\mathrm{restant}} = \frac{(5{,}00\times10^{-3})(7{,}07\times10^{-3})}{2}\ \mathrm{mol}
$$

$$
\boxed{n_{\mathrm{restant}} \simeq 1{,}77\times10^{-5}\ \mathrm{mol}}
$$

> [!METHODE]
> Écrire les deux quantités divisées par leurs coefficients stœchiométriques avant de remplacer par les valeurs. Le facteur 2 vient ici du thiosulfate.

### Q27

**A11**

> [!INDICATION]
> Faire le bilan du diiode entre son introduction et le début du titrage en retour. Utiliser les coefficients de l’équation 1 pour retrouver la quantité d’acide ascorbique.

#### Solution

Le diiode introduit en A9 se répartit entre le diiode consommé par la vitamine C et l’excès mesuré en A10.

$$
n_{\text{réagit}} = n_1-n_{\text{restant}}
$$

$$
n_{\text{réagit}} \simeq 3{,}23\times10^{-5}\ \mathrm{mol}
$$

Le diiode est en excès et la réaction de l’acide ascorbique est totale selon le sujet.

$$
\mathrm{C_6H_8O_6}(aq)+\mathrm{I_2}(aq)\longrightarrow\mathrm{C_6H_6O_6}(aq)+2\,\mathrm{I^-}(aq)+2\,\mathrm{H^+}(aq)
$$

Les coefficients 1 devant les deux réactifs donnent

$$
n_a = n_{\text{réagit}}
$$

$$
\boxed{n_a \simeq 3{,}23\times10^{-5}\ \mathrm{mol}}
$$

Cette quantité est celle du prélèvement de $10{,}0\ \mathrm{mL}$. Elle correspond à une concentration en acide ascorbique d’environ $3{,}23\times10^{-3}\ \mathrm{mol\,L^{-1}}$ dans le jus.

### Q28

**A12**

> [!INDICATION]
> Convertir la quantité de matière du prélèvement en masse, puis passer au volume d’un verre en conservant la même concentration.

#### Solution

On prend le verre comme un prélèvement du même jus. Le verre contient quinze fois le volume de jus prélevé avant l’ajout du diiode. La masse est donc donnée par

$$
m_{150} = n_a M_a \frac{V_{\mathrm{verre}}}{V_{\mathrm{jus}}}
$$

$$
m_{150} \simeq (3{,}23\times10^{-5})\times176\times\frac{150}{10{,}0}\ \mathrm{g}
$$

$$
\boxed{m_{150} \simeq 85{,}3\ \mathrm{mg}}
$$

La valeur dépasse le repère de $80\ \mathrm{mg}$ donné par le sujet. **Un verre de 150 mL de ce jus couvre cet apport.**

## Partie B — Régulation de la température du jus d’orange

La cuve reçoit en continu de l’énergie thermique de l’air ambiant. Le refroidisseur l’évacue lorsqu’il fonctionne. La sonde Pt100 et le microcontrôleur commandent ces périodes de marche.

**Rappels de cours**

- Une différence de température fait passer de l’énergie thermique du milieu chaud vers le milieu froid. Un écart de $1\,^\circ\mathrm C$ vaut $1\ \mathrm K$.
- Quand la puissance est constante, l’énergie transférée est le produit de cette puissance par la durée correspondante. Un watt est un joule par seconde.
- Dans une régulation tout ou rien à deux seuils, l’état entre les seuils dépend de la dernière commande. C’est le principe de l’hystérésis.

### Q29

**B1**

> [!INDICATION]
> Identifier le côté chaud et le côté froid de la paroi. Relier le sens du transfert au comportement du jus si le refroidisseur s’arrête.

#### Solution

L’air ambiant est à $\theta_C=20\,^\circ\mathrm{C}$ et le jus est initialement à $\theta_F=4\,^\circ\mathrm{C}$. Le transfert se fait donc de l’air, plus chaud, vers le jus, plus froid, à travers la paroi. Sans extraction de cette énergie, **le jus se réchauffe** vers la température ambiante.

### Q30

**B2**

> [!INDICATION]
> Isoler la puissance dans la relation du document 9. Exprimer l’écart de température en kelvins pour utiliser la résistance thermique donnée en $\mathrm{K\,W^{-1}}$.

#### Solution

On applique la relation de la résistance thermique avec un écart de $16\ \mathrm K$.

$$
P_{\mathrm{th}} = \frac{\theta_C-\theta_F}{R_{\mathrm{th}}}
$$

$$
P_{\mathrm{th}} = \frac{16\ \mathrm K}{0{,}17\ \mathrm{K\,W^{-1}}}
$$

$$
\boxed{P_{\mathrm{th}} \simeq 94\ \mathrm{W}}
$$

### Q31

**B3**

> [!INDICATION]
> Transformer la puissance entrante en énergie sur une heure avec une durée dans l’unité du système international.

#### Solution

Dans le modèle de l’énoncé, les températures de part et d’autre de la paroi sont constantes. La puissance entrante est donc la même sur toute l’heure, soit pendant $3\,600\ \mathrm s$.

$$
Q_{\mathrm{th}} = P_{\mathrm{th}}t
$$

$$
Q_{\mathrm{th}} \simeq 94{,}1\times3\,600\ \mathrm J
$$

$$
\boxed{Q_{\mathrm{th}} \simeq 3{,}4\times10^5\ \mathrm J}
$$

### Q32

**B4**

> [!INDICATION]
> Faire le bilan sur le jus pendant une heure. Quelle variation d’énergie interne correspond à une température maintenue stable ?

#### Solution

Le jus reçoit $Q_{\mathrm{th}}$ de l’extérieur et cède une quantité d’énergie au système de refroidissement. Dans les conditions du modèle, son énergie interne reste constante sur l’heure. En comptant ce que reçoit le système de refroidissement comme une quantité positive, le bilan est

$$
Q_{\mathrm{th}}-Q_{\mathrm{SR}} = 0
$$

$$
\boxed{Q_{\mathrm{SR}} \simeq 3{,}4\times10^5\ \mathrm J}
$$

Le système reçoit du jus l’énergie à évacuer.

### Q33

**B5**

> [!INDICATION]
> Repérer pendant quel intervalle la puissance du refroidisseur vaut $320\ \mathrm W$. Utiliser le transfert trouvé pour obtenir la durée de cet intervalle.

#### Solution

Le document 8 donne $P_{\mathrm{SR}}=320\ \mathrm W$ quand le système fonctionne. Sur le reste de l’heure, la puissance qu’il évacue est nulle. La durée de marche vérifie

$$
Q_{\mathrm{SR}} = P_{\mathrm{SR}}\Delta t
$$

$$
\Delta t = \frac{Q_{\mathrm{SR}}}{P_{\mathrm{SR}}}
$$

$$
\Delta t \simeq 1{,}06\times10^3\ \mathrm s
$$

En divisant cette valeur par 60, on obtient

$$
\boxed{\Delta t \simeq 18\ \mathrm{min}}
$$

> [!METHODE]
> Intégrer une puissance par lecture d’un créneau revient à calculer l’aire de son rectangle. Ici, sa hauteur est $320\ \mathrm W$ et sa largeur est la durée de marche en secondes.

### Q34

**B6**

> [!INDICATION]
> Suivre l’effet d’une hausse de la température extérieure sur l’écart de température, puis sur chaque grandeur du bilan B2 à B5.

#### Solution

La température du jus visée et la résistance thermique de la paroi sont fixées. Si l’air se réchauffe, l’écart $\theta_C-\theta_F$ augmente, donc la puissance qui entre dans la cuve augmente. Sur la même heure, il faut extraire davantage d’énergie. Puisque la puissance du refroidisseur en marche reste égale à $320\ \mathrm W$, **il fonctionne plus longtemps**.

### Q35

**B7**

> [!INDICATION]
> Compter les états possibles de la commande et comparer les deux températures qui déclenchent les changements d’état.

#### Solution

La boucle de régulation utilise la température mesurée pour décider de la commande. Elle ne donne que deux ordres, marche ou arrêt. C’est une **régulation tout ou rien**. Le passage en marche correspond au franchissement du seuil haut, et le passage à l’arrêt au franchissement du seuil bas. Entre ces deux valeurs, la commande mémorise l’état antérieur. On parle de **régulation à hystérésis**.

### Q36

**B8**

> [!INDICATION]
> Isoler $\theta$ dans la droite d’étalonnage du document 10. Traduire cette expression avec la variable `R` et la syntaxe des décimales du programme.

#### Solution

Le document 10 fournit la résistance en ohms à partir de la température en degrés Celsius.

$$
R = 0{,}4\theta+102
$$

On soustrait d’abord l’ordonnée à l’origine, puis on divise par la pente.

$$
\theta = \frac{R-102}{0{,}4}
$$

La ligne 22 du programme est

```cpp
temperature = (R - 102.0f) / 0.4f;
```

Les parenthèses font porter la division par `0.4f` sur tout le numérateur.

### Q37

**B9**

> [!INDICATION]
> Distinguer la ligne qui vérifie le seuil haut du bloc exécuté lorsque cette comparaison est vraie.

#### Solution

Le test `if (temperature > 4)` se trouve à la **ligne 26**. Le bloc de démarrage court des **lignes 26 à 29**, avec l’affectation de `HIGH` à la **ligne 28**. La ligne 37 applique ensuite la commande mémorisée à la broche 8.

### Q38

**B10**

> [!INDICATION]
> Reprendre la deuxième comparaison de l’algorigramme. Retrouver le seuil bas dans la plage de conservation et la valeur de commande correspondant à l’arrêt.

#### Solution

Le seuil bas vaut $1\,^\circ\mathrm C$. D’après l’algorigramme du document 11, la comparaison est stricte. À partir de la ligne 30, on écrit

```cpp
if (temperature < 1.0f) {
    BoutonON_OFF_SR = LOW;
}
```

Pour toute température comprise entre $1\,^\circ\mathrm C$ et $4\,^\circ\mathrm C$, bornes comprises, aucun des deux tests ne provoque de changement. Le système conserve la commande de la boucle précédente.

> [!METHODE]
> Pour reproduire un algorigramme, vérifier les branches où la condition est fausse. Ici elles conduisent à la suite des tests ou au cycle de mesure suivant avec l’état mémorisé.

## Partie C — Mesure du niveau de jus d’orange dans une cuve

La sonde à ultrasons mesure la distance entre le haut de la cuve et la surface. Le capteur de pression mesure l’effet de la colonne de jus qui le surplombe. Les deux résultats sont comparés en tenant compte de l’incertitude donnée.

**Rappels de cours**

- La fréquence est l’inverse de la période d’une oscillation. À célérité constante, la distance parcourue est le produit de la célérité par la durée de propagation.
- Dans un fluide homogène au repos, la pression augmente linéairement avec la profondeur. La pression absolue dans le liquide inclut la pression exercée à la surface.
- Le critère de compatibilité du sujet compare un écart absolu à l’incertitude-type de la mesure. Le quotient obtenu est sans unité.

### Q39

**C1**

> [!INDICATION]
> Choisir deux maxima bien séparés dans le document 15. Compter les intervalles complets entre ces deux maxima.

#### Solution

Les maxima se trouvent approximativement à $0$, $25$, $50$, $75$ et $100\ \mathrm{\mu s}$. Du premier au cinquième, quatre périodes occupent environ $100\ \mathrm{\mu s}$.

$$
T \simeq 25\ \mathrm{\mu s}
$$

On convertit en secondes avant de prendre l’inverse.

$$
f = \frac{1}{T}
$$

$$
f \simeq \frac{1}{25\times10^{-6}\ \mathrm s}
$$

$$
\boxed{f \simeq 40\ \mathrm{kHz}}
$$

La fréquence est supérieure à $20\ \mathrm{kHz}$. **Le signal est ultrasonore.**

> [!PIEGE]
> Mesurer la période sur les oscillations à l’intérieur d’une salve. Le document 14 donne l’espacement des salves, à une tout autre échelle temporelle.

### Q40

**C2**

> [!INDICATION]
> Déterminer quand la cellule repasse en mode réception. Compter combien de fois le trajet entre la sonde et le liquide est parcouru avant le retour de l’écho.

#### Solution

La cellule émet pendant $\Delta t_2=3{,}5\ \mathrm{ms}$ et reste indisponible pour détecter un écho pendant cette durée. Pour que le début de l’écho revienne au moment où la réception devient possible, il faut que le trajet aller-retour dure au minimum $\Delta t_2$.

$$
d_{\min} = \frac{v\Delta t_2}{2}
$$

$$
d_{\min} = \frac{340\times3{,}5\times10^{-3}}{2}\ \mathrm m
$$

$$
d_{\min} = 0{,}595\ \mathrm m
$$

Le résultat est **d’environ $0{,}60\ \mathrm m$**, ce qui confirme la donnée du constructeur.

### Q41

**C3**

> [!INDICATION]
> Repérer le début de la première salve émise et celui de son écho. Lire les deux instants sur les axes du document 14.

#### Solution

Le front de la première salve émise se lit près de $0\ \mathrm{ms}$. Le front de la salve reçue se lit près de $20\ \mathrm{ms}$. Les deux axes sont gradués avec la même origine. Le délai entre ces fronts, qui correspond à l’aller-retour, vaut donc

$$
\boxed{\Delta t_{\mathrm{AR}} \simeq 20\ \mathrm{ms}}
$$

### Q42

**C4**

> [!INDICATION]
> Calculer la distance parcourue pendant le temps mesuré en C3. Regarder ensuite à quelle partie de la hauteur de la cuve correspond la distance $d$ du document 13.

#### Solution

Le signal descend de la sonde à la surface et remonte. La distance entre la sonde et le liquide est la moitié du trajet total.

$$
d = \frac{v\Delta t_{\mathrm{AR}}}{2}
$$

$$
d \simeq \frac{340\times20\times10^{-3}}{2}\ \mathrm m
$$

$$
d \simeq 3{,}4\ \mathrm m
$$

Le document 13 place la sonde à la hauteur du haut de la cuve. La hauteur totale de $5\ \mathrm m$ est la somme de la distance $d$ et de la hauteur de jus.

$$
h_{\mathrm{jus}} = H_{\mathrm{cuve}}-d
$$

$$
\boxed{h_{\mathrm{jus}} \simeq 1{,}6\ \mathrm m}
$$

### Q43

**C5**

> [!INDICATION]
> La différence de pression entre la surface et le capteur dépend de l’épaisseur de liquide au-dessus du capteur. Quel placement permet de mesurer toute la colonne ?

#### Solution

Le capteur hydrostatique doit être posé **au fond de la cuve**, avec sa prise de pression au contact du liquide. La profondeur du capteur sous la surface est alors exactement la hauteur totale de jus. Si le capteur était plus haut, il mesurerait le poids par unité de surface de la seule portion de colonne située au-dessus de sa prise de pression, en plus de la pression de l’air.

### Q44

**C6**

> [!INDICATION]
> Partir de la relation de statique des fluides entre le fond et la surface. Convertir en pascals l’écart entre les deux pressions absolues.

#### Solution

Pour un jus de masse volumique $\rho$ au repos, la pression absolue au fond s’écrit

$$
P_{\mathrm{fond}} = P_{\mathrm{air}}+\rho g h_{\mathrm{jus}}
$$

La différence de pression vaut $0{,}17\ \mathrm{bar}$.

$$
P_{\mathrm{fond}}-P_{\mathrm{air}} = 1{,}7\times10^4\ \mathrm{Pa}
$$

On utilise $\rho=1020\ \mathrm{kg\,m^{-3}}$ et $g=9{,}81\ \mathrm{m\,s^{-2}}$.

$$
h_{\mathrm{jus}} = \frac{P_{\mathrm{fond}}-P_{\mathrm{air}}}{\rho g}
$$

$$
h_{\mathrm{jus}} \simeq \frac{1{,}7\times10^4}{1020\times9{,}81}\ \mathrm m
$$

$$
\boxed{h_{\mathrm{jus}} \simeq 1{,}70\ \mathrm m}
$$

> [!PIEGE]
> La pression absolue de $1{,}17\ \mathrm{bar}$ comprend l’effet de l’air à la surface. C’est l’excès par rapport à $1{,}00\ \mathrm{bar}$ qui donne la hauteur du liquide.

### Q45

**C7**

> [!INDICATION]
> Identifier la mesure que l’énoncé prend pour référence. Appliquer le critère du document 16 avec l’incertitude-type sur la hauteur mesurée par pression.

#### Solution

La mesure ultrasonore donne la référence $h_{\mathrm{ref}}\simeq1{,}60\ \mathrm m$. La mesure par pression donne $h_{\mathrm{mes}}\simeq1{,}70\ \mathrm m$, avec $u(h_{\mathrm{mes}})=0{,}10\ \mathrm m$.

$$
z = \frac{|h_{\mathrm{mes}}-h_{\mathrm{ref}}|}{u(h_{\mathrm{mes}})}
$$

$$
z \simeq \frac{|1{,}70-1{,}60|}{0{,}10}
$$

$$
\boxed{z \simeq 1{,}0}
$$

Le document 16 fixe la limite de compatibilité à 2. L’écart observé représente environ une incertitude-type. **La mesure hydrostatique est compatible avec la référence.**

## Bilan

Le sujet mobilise plusieurs réflexes à réutiliser.

- **Synthèse et structure moléculaire.** Repérer le groupe fonctionnel par ses liaisons, vérifier quatre substituants distincts avant de marquer un carbone asymétrique et remonter du rendement réel au réactif nécessaire.
- **Optique.** Mesurer les angles depuis la normale, anticiper le rapprochement du rayon vers celle-ci lorsque l’indice augmente et additionner les rotations avant d’examiner un analyseur croisé.
- **Titrage et mesures.** Suivre séparément la quantité introduite, la quantité restante et la quantité consommée. Utiliser les coefficients de chacune des deux réactions. Calculer l’incertitude sur la moyenne avant l’arrondi final.
- **Régulation et thermique.** Passer de la puissance à l’énergie sur la durée correspondante, puis déterminer la durée de marche et comprendre le maintien de l’état entre deux seuils.
- **Niveau de liquide.** Diviser la longueur de l’aller-retour par deux pour trouver une distance simple. Soustraire la pression de surface pour isoler la contribution de la colonne de liquide. Rapporter l’écart entre résultats à l’incertitude dans le critère proposé.

Les questions 1.12, A8 à A11, B3 à B5 et C3 à C7 permettent de s’entraîner respectivement à une construction géométrique, à une chaîne de dosage, à un bilan énergétique et à une comparaison de mesures.
