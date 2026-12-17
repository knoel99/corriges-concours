# Bac technologique STL — Épreuves écrites de spécialité hors mathématiques — 26-TLSPCLME1 2026 · Corrigé guidé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | GPT-6.2 Sol | max · standard | non renseignée | — |
| Révision | GPT-6.3 Astra | max · standard | 12/12/2026 | [voir le diff](https://github.com/knoel99/corriges-concours/commit/ba0d74eafcea8d083a16c58cf6cec22e53701620#diff-d33cdd60da2aebbe69da8b7e9724a452f7c8618e544bfa5b6a9878061c2a0ea0) |

## Présentation du sujet

« Le lait de vache : de la traite au stockage » est l’épreuve de sciences physiques et chimiques en laboratoire du 17 juin 2026. Elle dure trois heures. Les calculatrices en mode examen actif ou sans mémoire sont autorisées. Le sujet numérote 25 questions et les documents-réponses des pages 9 et 10 sont à rendre avec la copie.

- **Partie A, 4 points.** Le dosage des chlorures combine une réaction de précipitation, une lecture graphique et l’exploitation d’une série de mesures.
- **Partie B, 5 points.** Un bilan d’énergie permet de vérifier les températures du pré-refroidisseur et de déterminer combien de modules installer.
- **Partie C, 6 points.** Après la reconnaissance des fonctions chimiques de l’acide lactique, le titrage acide-base conduit à un verdict sur la fraîcheur.
- **Partie D, 5 points.** Le temps de retour d’un écho donne une profondeur. La longueur d’onde fixe la résolution dans le modèle du sujet.

Le repérage du matériel, des groupes fonctionnels et de l’indicateur se fait rapidement. Prévoir du temps pour justifier le verdict de Q5 et le dimensionnement de Q7 à Q11. Une répartition possible est de consacrer environ 35, 40, 45 et 40 minutes aux quatre parties, puis 20 minutes à la relecture et aux documents-réponses.

## Partie A — Contrôle qualité du lait par titrage conductimétrique

**Rappel de cours.** Les ions dissous assurent la conduction dans une solution. Un titrage conductimétrique suit l’évolution de la conductivité au fur et à mesure de l’ajout du titrant. L’équivalence correspond aux proportions stœchiométriques entre le titrant ajouté et l’espèce titrée présente au départ.

### Q1

> [!INDICATION]
> Suivre chaque flèche jusqu’à sa pointe. Repérer la verrerie qui délivre le titrant, le capteur, l’appareil qui affiche la mesure et le dispositif qui entraîne le barreau.

#### Solution

- À gauche, flèche vers le tube gradué — **burette graduée**. Elle contient la solution de nitrate d’argent et permet de relever le volume versé.
- À gauche, flèche vers le boîtier qui porte $\sigma$ — **conductimètre**. Il affiche la conductivité mesurée.
- À droite, flèche vers le capteur immergé — **cellule conductimétrique** ou **sonde de conductivité**. Elle mesure la conductivité dans le bécher.
- À droite, flèche vers le socle — **agitateur magnétique**. Il fait tourner le barreau aimanté pour homogénéiser la solution.

### Q2

> [!INDICATION]
> À partir de la formule du précipité, retrouver les deux ions qui le constituent. Vérifier la conservation des atomes et de la charge.

#### Solution

Le précipité de chlorure d’argent associe un ion argent de charge $+1$ à un ion chlorure de charge $-1$.

$$
\boxed{\mathrm{Ag}^{+}(\mathrm{aq})+\mathrm{Cl}^{-}(\mathrm{aq})\longrightarrow\mathrm{AgCl}(\mathrm{s})}
$$

Le nitrate apporté avec l’argent reste dissous. C’est un ion spectateur.

### Q3

> [!INDICATION]
> Repérer deux ensembles de points avec des tendances distinctes. Comment localiser la transition en utilisant tous les points de chaque ensemble ?

> [!INDICATION]
> Tracer une droite pour chaque tendance, puis reporter l’intersection sur l’axe qui porte le volume du titrant.

#### Solution

Sur la figure 1, ajuster une droite décroissante aux points situés entre $0$ et environ $5{,}5\ \mathrm{mL}$. Ajuster une droite croissante aux points situés entre $6$ et $12\ \mathrm{mL}$. Prolonger ces droites et abaisser une verticale de leur point d’intersection vers l’axe $V_2$. L’abscisse obtenue est d’environ

$$
\boxed{V_E\simeq 5{,}7\ \mathrm{mL}}
$$

Avant l’équivalence, les ions argent ajoutés précipitent avec les ions chlorure, tandis que les ions nitrate s’accumulent dans la solution. Après l’équivalence, les ions argent ajoutés restent eux aussi en solution, d’où le changement de pente.

> [!METHODE]
> La lecture repose sur l’intersection des deux droites d’ajustement. Le choix d’un seul point près du creux ferait dépendre le résultat du pas entre deux ajouts.

### Q4

> [!INDICATION]
> Égaler les quantités d’argent versé et de chlorure initial à l’équivalence. Pour obtenir une concentration en masse, convertir la quantité d’ions chlorure en masse puis identifier le volume de lait correspondant.

#### Solution

L’équation de Q2 fixe un rapport 1:1. À l’équivalence, la quantité initiale d’ions chlorure est donc

$$
n_{\mathrm{initial}}(\mathrm{Cl}^{-})=C_2 V_E
$$

On multiplie cette quantité par $M(\mathrm{Cl}^{-})$, puis on divise par le volume de lait d’origine. Ajouter de l’eau distillée au bécher conserve la quantité d’ions chlorure prélevée.

$$
C_{\mathrm{m,Cl^-}}=\frac{C_2 V_E M(\mathrm{Cl}^{-})}{V_1}
$$

Les deux volumes sont exprimés en millilitres.

$$
C_{\mathrm{m,Cl^-}}\simeq \frac{(1{,}0\times10^{-1})\times5{,}7\times35{,}5}{20{,}0}\ \mathrm{g\,L^{-1}}
$$

Le calcul donne environ $1{,}01\ \mathrm{g\,L^{-1}}$, soit **$1{,}0\ \mathrm{g\,L^{-1}}$ à deux chiffres significatifs**.

### Q5

> [!INDICATION]
> Utiliser le document 1 pour évaluer l’incertitude-type de la moyenne des mesures.

> [!INDICATION]
> Ajouter cette incertitude à la moyenne pour obtenir une borne haute à comparer au seuil.

#### Solution

La moyenne des huit mesures vaut $\overline{C}_{\mathrm{m,Cl^-}}=1{,}02\ \mathrm{g\,L^{-1}}$. Le document 1 relie son incertitude-type à la dispersion des mesures, donnée par l’écart-type expérimental.

$$
u(C_{\mathrm{m,Cl^-}})=\frac{\sigma_{\mathrm{exp}}}{\sqrt N}
$$

$$
u(C_{\mathrm{m,Cl^-}})=\frac{0{,}09}{\sqrt 8}\ \mathrm{g\,L^{-1}}
$$

On obtient $u(C_{\mathrm{m,Cl^-}})\simeq0{,}032\ \mathrm{g\,L^{-1}}$. L’intervalle centré sur la moyenne à une incertitude-type s’étend d’environ $0{,}99$ à $1{,}05\ \mathrm{g\,L^{-1}}$. Sa borne haute reste en dessous de $1{,}4\ \mathrm{g\,L^{-1}}$. Même avec une marge de deux incertitudes-types, la borne haute est seulement d’environ $1{,}08\ \mathrm{g\,L^{-1}}$.

**Le résultat satisfait donc le critère de teneur en chlorures pour la consommation retenu dans la partie A.** La conclusion porte sur cet indicateur, tandis que la partie C examine la fraîcheur.

## Partie B — Pré-refroidissement du lait

**Rappel de cours.** Pour un fluide sans changement d’état, l’énergie thermique reçue s’exprime avec la masse, la capacité thermique massique et la variation de température. En régime stationnaire, la puissance transférée permet de dimensionner la surface d’échange.

**Pré-refroidissement du lait issu de la traite**

### Q6

> [!INDICATION]
> Suivre chaque fluide depuis son entrée jusqu’à sa sortie du serpentin. Comparer les positions des deux entrées.

#### Solution

Le lait à $35\,^{\circ}\mathrm C$ entre dans la partie haute du serpentin après avoir été pompé depuis le réservoir. Il en sort par le bas à $17\,^{\circ}\mathrm C$ et rejoint le tank. L’eau entre dans l’enveloppe par le bas à $12\,^{\circ}\mathrm C$ et ressort par le haut à $24\,^{\circ}\mathrm C$.

L’entrée du lait se trouve du côté de la sortie de l’eau. Ces sens opposés caractérisent un **échangeur à contre-courant**.

### Q7

> [!INDICATION]
> Calculer d’abord la masse de lait à traiter. Dans la formule de l’énergie reçue, écrire la température finale moins la température initiale.

#### Solution

Le volume de lait et sa masse volumique donnent

$$
m_{\mathrm{lait}}=\rho_{\mathrm{lait}}V_{\mathrm{lait}}
$$

On obtient $422{,}3\ \mathrm{kg}$ pour les $410\ \mathrm L$ de lait. Le passage de $35$ à $17\,^{\circ}\mathrm C$ correspond à une variation de $-18\ \mathrm K$.

$$
Q_{\mathrm{lait}}=m_{\mathrm{lait}}c_{\mathrm{lait}}\Delta\theta_{\mathrm{lait}}
$$

$$
Q_{\mathrm{lait}}\simeq 422{,}3\times3{,}97\times10^3\times(-18)\ \mathrm J
$$

L’énergie reçue est négative, puisque le lait se refroidit. L’énergie à lui retirer est donc

$$
\boxed{|Q_{\mathrm{lait}}|\simeq 3{,}0\times10^7\ \mathrm J}
$$

### Q8

> [!INDICATION]
> Avec des pertes négligeables, établir le lien entre l’énergie cédée par le lait et celle reçue par l’eau. En déduire le changement de température de l’eau.

#### Solution

L’eau reçoit une énergie positive de même valeur absolue que celle cédée par le lait.

$$
Q_{\mathrm{eau}}=|Q_{\mathrm{lait}}|
$$

Sa masse vaut $615\ \mathrm{kg}$. En isolant la variation de température dans la relation thermique, on obtient

$$
\Delta\theta_{\mathrm{eau}}=\frac{|Q_{\mathrm{lait}}|}{m_{\mathrm{eau}}c_{\mathrm{eau}}}
$$

$$
\Delta\theta_{\mathrm{eau}}\simeq\frac{3{,}0\times10^7}{615\times4{,}18\times10^3}\ \mathrm K
$$

Le résultat, environ $11{,}7\ \mathrm K$, conduit à **une élévation de $12\ \mathrm K$** à la précision des données. Sur le document 2, l’eau passe de $12$ à $24\,^{\circ}\mathrm C$. L’écart est bien de $12\,^{\circ}\mathrm C$, soit $12\ \mathrm K$.

> [!METHODE]
> Un écart de température a la même valeur numérique en degrés Celsius et en kelvins. Le bilan signé permet de retrouver immédiatement quel fluide se réchauffe.

**Dimensionnement du pré-refroidisseur**

### Q9

> [!INDICATION]
> Sur la coupe du document 3, trouver la paroi en contact avec les deux fluides. Imaginer sa surface cylindrique déroulée sur une longueur de tube.

#### Solution

Le lait circule au centre et l’eau dans l’espace annulaire. La paroi d’échange est celle du tube intérieur, de diamètre $D=0{,}032\ \mathrm m$. Déroulée, elle a pour largeur la circonférence $\pi D$ et pour longueur $L$.

$$
S_{\mathrm{module}}=\pi D L
$$

$$
S_{\mathrm{module}}\simeq\pi\times0{,}032\times28\ \mathrm{m^2}
$$

L’aire d’échange d’un module est **d’environ $2{,}8\ \mathrm{m^2}$**.

### Q10

> [!INDICATION]
> Pour exploiter le document 4, convertir le besoin énergétique sur vingt minutes en puissance moyenne. Vérifier l’unité de durée utilisée.

> [!INDICATION]
> Une fois la puissance déterminée, isoler la surface dans la relation qui fait intervenir le coefficient d’échange et l’écart moyen entre fluides.

#### Solution

Le watt est un joule par seconde. On convertit les vingt minutes en $1\,200\ \mathrm s$. L’échangeur doit transférer

$$
\Phi=\frac{|Q_{\mathrm{lait}}|}{\Delta t}
$$

$$
\Phi=\frac{3{,}0\times10^7}{1\,200}\ \mathrm W
$$

La puissance requise est de $2{,}5\times10^4\ \mathrm W$. Avec le coefficient global d’échange du document 3 et l’écart moyen $\Delta\theta_{\mathrm{moy}}=7{,}6\ \mathrm K$, on trouve

$$
S=\frac{\Phi}{K\,\Delta\theta_{\mathrm{moy}}}
$$

$$
S\simeq\frac{2{,}5\times10^4}{400\times7{,}6}\ \mathrm{m^2}
$$

**La surface minimale vaut environ $8{,}2\ \mathrm{m^2}$.**

> [!METHODE]
> Dans $K\,S\,\Delta\theta_{\mathrm{moy}}$, les mètres carrés et les kelvins simplifient ceux qui figurent au dénominateur de l’unité de $K$. Le produit s’exprime donc en watts. Ici, $\Delta\theta_{\mathrm{moy}}$ mesure l’écart entre les deux fluides, alors que Q7 et Q8 utilisent la variation de température d’un fluide entre son entrée et sa sortie.

### Q11

> [!INDICATION]
> Écrire l’inégalité qui garantit une surface suffisante. Le nombre de modules est entier.

#### Solution

Pour $N$ modules identiques, la surface totale doit vérifier

$$
N S_{\mathrm{module}}\ge S
$$

Le rapport $S/S_{\mathrm{module}}$ vaut environ $2{,}9$. Deux modules fournissent environ $5{,}6\ \mathrm{m^2}$. Trois modules atteignent environ $8{,}4\ \mathrm{m^2}$ et dépassent la surface minimale. **Trois modules sont nécessaires.**

## Partie C — Contrôle de la fraîcheur du lait par titrage colorimétrique

**Rappel de cours.** Un carbone tétraédrique portant quatre substituants différents est asymétrique. Pour un titrage, l’indicateur coloré sert à repérer l’équivalence grâce à un changement de couleur dans un intervalle de pH donné.

**Étude de l’acide lactique**

### Q12

> [!INDICATION]
> Repérer le motif contenant les deux oxygènes du même groupe, puis l’autre liaison entre le squelette carboné et un oxygène portant un hydrogène.

#### Solution

Sur le document-réponse, entourer le motif complet **$\text{–}\mathrm{COOH}$**, écrit au-dessus du carbone central. C’est le **groupe carboxyle**, caractéristique de la fonction acide carboxylique.

Entourer ensuite le motif **$\text{–}\mathrm{OH}$** lié au carbone central par le coin plein qui descend vers la droite. C’est le **groupe hydroxyle**, caractéristique de la fonction alcool de cette molécule.

### Q13

> [!INDICATION]
> Comparer les quatre substituants du carbone central et examiner si les deux dessins sont reliés par une symétrie miroir.

#### Solution

Le carbone central est lié à $\mathrm H$, à $\text{–}\mathrm{CH_3}$, à $\text{–}\mathrm{OH}$ et à $\text{–}\mathrm{COOH}$. Il est donc asymétrique. Les dessins de Cram sont images l’un de l’autre par réflexion dans le miroir représenté par le trait pointillé. Ces images sont non superposables. **La relation est une énantiomérie.**

### Titrage de l’acide lactique

### Q14

> [!INDICATION]
> Choisir une verrerie étalonnée pour délivrer avec précision un volume fixé à l’avance.

#### Solution

On prélève $V_A=50{,}0\ \mathrm{mL}$ à l’aide d’une **pipette jaugée de $50{,}0\ \mathrm{mL}$**, utilisée avec une propipette. Le trait de jauge fixe le volume de la prise d’essai.

### Q15

> [!INDICATION]
> Écrire l’équation dont $K_a$ est la constante. Comparer cette équation à celle du titrage pour repérer l’espèce à éliminer.

> [!INDICATION]
> Utiliser la réaction de l’eau dans le sens qui consomme les ions oxonium et hydroxyde. Quelle est alors sa constante ?

#### Solution

La réaction acide-base entre l’acide lactique et l’eau est

$$
\mathrm{HA}(\mathrm{aq})+\mathrm{H_2O}(\ell)\rightleftharpoons \mathrm{A}^{-}(\mathrm{aq})+\mathrm{H_3O}^{+}(\mathrm{aq})
$$

Sa constante est $K_a$. L’autoprotolyse de l’eau a pour constante $K_e$. La réaction inverse, qui consomme l’ion oxonium et l’ion hydroxyde, a donc pour constante $1/K_e$.

$$
\mathrm{H_3O}^{+}(\mathrm{aq})+\mathrm{HO}^{-}(\mathrm{aq})\rightleftharpoons 2\,\mathrm{H_2O}(\ell)
$$

En additionnant les deux équations, on simplifie l’ion oxonium et une molécule d’eau. On retrouve l’équation du titrage. Pour voir pourquoi les constantes se multiplient, on écrit le quotient de réaction à l’équilibre avec les concentrations exprimées en $\mathrm{mol\,L^{-1}}$. On multiplie le numérateur et le dénominateur par $[\mathrm{H_3O}^+]$ pour faire apparaître $K_a$ et $K_e$.

$$
\begin{aligned}
K&=\frac{[\mathrm{A}^-]}{[\mathrm{HA}][\mathrm{HO}^-]}\\
&=\frac{[\mathrm{A}^-][\mathrm{H_3O}^+]}{[\mathrm{HA}]}
\times\frac{1}{[\mathrm{H_3O}^+][\mathrm{HO}^-]}\\
&=\frac{K_a}{K_e}
\end{aligned}
$$

$$
K=\frac{1{,}26\times10^{-4}}{1{,}00\times10^{-14}}
$$

$$
\boxed{K=1{,}26\times10^{10}}
$$

### Q16

> [!INDICATION]
> Comparer l’ordre de grandeur trouvé au seuil fixé dans l’énoncé.

#### Solution

Le seuil donné est $K\ge 10^4$. La valeur de $1{,}26\times10^{10}$ le dépasse largement. **La transformation utilisée pour le titrage peut être considérée comme totale.**

### Q17

> [!INDICATION]
> Chercher quelle zone de virage du document 5 contient le pH à l’équivalence.

#### Solution

Le point équivalent se situe à $pH_E=8{,}2$. L’intervalle du vert de bromocrésol se termine à $5{,}4$ et celui du bleu de bromothymol à $7{,}6$. Seule la zone de virage du **rouge de crésol**, de $7{,}2$ à $8{,}8$, contient $8{,}2$. En ajoutant la solution basique, l’indicateur passe progressivement du jaune de sa forme acide au rouge de sa forme basique, au voisinage de la fin du titrage.

### Q18

> [!INDICATION]
> À l’équivalence, relier la quantité d’acide du prélèvement à celle d’ions hydroxyde apportée par la burette. Lire leurs coefficients stœchiométriques dans l’équation du titrage.

#### Solution

Les deux réactifs ont un coefficient stœchiométrique égal à 1. On a donc

$$
C_A V_A=C_B V_E
$$

$$
C_A=\frac{C_B V_E}{V_A}
$$

On exprime le prélèvement et le volume équivalent en millilitres.

$$
C_A=\frac{0{,}25\times9{,}40}{50{,}0}\ \mathrm{mol\,L^{-1}}
$$

On obtient **$C_A\simeq4{,}7\times10^{-2}\ \mathrm{mol\,L^{-1}}$**.

### Q19

> [!INDICATION]
> Mettre le résultat de Q18 dans la même unité que le seuil de fraîcheur. Quelle donnée permet de passer d’une quantité de matière à une masse ?

#### Solution

La masse molaire de l’acide lactique, $90\ \mathrm{g\,mol^{-1}}$, convertit les moles par litre en grammes par litre.

$$
C_{\mathrm{m,HA}}=C_A M(\mathrm{HA})
$$

$$
C_{\mathrm{m,HA}}\simeq4{,}7\times10^{-2}\times90\ \mathrm{g\,L^{-1}}
$$

On trouve environ $4{,}2\ \mathrm{g\,L^{-1}}$, alors que le seuil de fraîcheur est de $1{,}8\ \mathrm{g\,L^{-1}}$. **Le lait analysé est classé non frais selon le critère du sujet.**

## Partie D — Échographie d’une mamelle

**Rappel de cours.** Une interface peut renvoyer une partie d’une onde acoustique incidente. La sonde reçoit alors un écho après le trajet aller-retour. La célérité relie la durée du trajet à la distance totale parcourue.

**Propagation des ultrasons**

### Q20

> [!INDICATION]
> Convertir la fréquence de la sonde dans l’unité utilisée pour exprimer la limite supérieure de l’audition humaine.

#### Solution

Le préfixe méga correspond à un facteur $10^6$. La fréquence vaut donc

$$
f=3{,}5\times10^6\ \mathrm{Hz}
$$

Elle est supérieure à $20\ \mathrm{kHz}$, limite haute du domaine audible par l’être humain. **Il s’agit d’ultrasons.**

### Q21

> [!INDICATION]
> Repérer la sonde et les deux limites de l’abcès. Pour l’écho étudié, identifier l’interface qui doit terminer le trajet aller.

#### Solution

Tracer une flèche de la sonde vers la **face inférieure**, sur l’axe du faisceau et en traversant le premier pointillé. Au point de réflexion, tracer une flèche sur le même axe vers la sonde. Un léger décalage des deux flèches sur le dessin permet de lire leurs sens.

~~~text
                 Sonde
                  ↓ ↑
        ─── Interface supérieure ───
                  ↓ ↑
        ─── Interface inférieure ───
               Réflexion
~~~

### Q22

> [!INDICATION]
> Calculer la longueur du trajet effectué par l’onde pendant la durée mesurée. Combien de fois cette longueur contient-elle la profondeur cherchée ?

#### Solution

L’onde parcourt $d_2$ à l’aller jusqu’à la face inférieure, puis $d_2$ au retour vers la sonde. Sa célérité est constante dans le modèle.

$$
2d_2=v\Delta t_2
$$

$$
d_2=\frac{v\Delta t_2}{2}
$$

On convertit les $58\ \mathrm{\mu s}$ en $58\times10^{-6}\ \mathrm s$.

$$
d_2=\frac{1\,540\times58\times10^{-6}}{2}\ \mathrm m
$$

La valeur avant arrondi est $4{,}466\ \mathrm{cm}$. D’où **$d_2\simeq4{,}5\ \mathrm{cm}$**.

> [!PIEGE]
> Le temps mesuré part de l’émission et va jusqu’à la réception de l’écho. Le produit $v\Delta t_2$ contient donc deux fois la profondeur.

### Q23

> [!INDICATION]
> Sur l’axe du faisceau, repérer le début et la fin de la traversée de l’abcès. Utiliser ensuite les intervalles du document 7.

#### Solution

Dans le modèle, le diamètre s’obtient en retranchant la profondeur de l’interface supérieure, $2{,}0\ \mathrm{cm}$, à celle de l’interface inférieure, environ $4{,}5\ \mathrm{cm}$.

$$
D=d_2-d_1
$$

$$
D\simeq2{,}5\ \mathrm{cm}
$$

Cette valeur appartient à l’intervalle de $2$ à $5\ \mathrm{cm}$. Le document 7 classe l’abcès parmi les **petits abcès** et indique **qu’aucun drainage n’est nécessaire** pour cette catégorie.

### Q24

> [!INDICATION]
> Relier la célérité, la fréquence et la longueur d’onde. Penser à exprimer la fréquence en hertz avant le calcul.

#### Solution

La longueur d’onde est la distance parcourue pendant une période. La période vaut $1/f$, d’où

$$
\lambda=\frac{v}{f}
$$

$$
\lambda=\frac{1\,540}{3{,}5\times10^6}\ \mathrm m
$$

$$
\boxed{\lambda=4{,}4\times10^{-4}\ \mathrm m}
$$

Cela correspond à **$0{,}44\ \mathrm{mm}$**.

### Q25

> [!INDICATION]
> Exprimer le diamètre et la résolution dans la même unité. Comparer la taille de la zone à la taille du plus petit détail observable dans le modèle.

#### Solution

Le diamètre d’environ $25\ \mathrm{mm}$ représente près de 57 fois la résolution de $0{,}44\ \mathrm{mm}$. **La longueur d’onde utilisée est adaptée à la détection de l’abcès dans ce modèle.**

## Bilan

- Les deux titrages ont le même point de départ pour le calcul des concentrations, l’égalité des quantités de matière à l’équivalence dans une stœchiométrie 1:1. La conductimétrie repère cette équivalence par un changement de pente. La colorimétrie la repère par le virage d’un indicateur choisi à partir du pH d’équivalence.
- Une comparaison avec un seuil s’appuie sur la grandeur demandée et son unité. Pour les chlorures, la borne haute tenant compte de l’incertitude est sous le seuil de la partie A. Pour l’acide lactique, la concentration massique dépasse la limite de fraîcheur.
- Dans l’échangeur, passer des joules aux watts permet de traduire un besoin de refroidissement en surface. Le dernier calcul est une inégalité qui impose ici trois modules.
- Pour l’écho, identifier les deux branches du trajet permet de retrouver le facteur deux. La géométrie donne ensuite le diamètre et la comparaison avec la longueur d’onde répond à la question de résolution.
