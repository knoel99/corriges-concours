# Bac général Terminale — Physique-chimie (spécialité) — jour 2 2021 · Corrigé guidé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | GPT-6.2 Sol | max · standard | non renseignée | — |
| Révision | Claude Haiku 5.5 | max · standard | 20/12/2026 | [voir le diff](https://github.com/knoel99/corriges-concours/commit/117479a2e702b9e7c52196ecfb6578e768dcaef2#diff-9b9e75be14cf6acab6b0dac593b76f6c9b473d8c765a3076e74d95ff9fa5a39b) |

## Présentation du sujet

L’épreuve dure 3 h 30. L’exercice 1, commun à tous les candidats, vaut 10 points. Il associe l’équilibre acide-base, une synthèse organique et le suivi cinétique d’une polymérisation. Deux des trois exercices suivants, à 5 points chacun, complètent la copie.

- **A — Saut à l’élastique.** La deuxième loi de Newton donne les équations de la chute libre. Les courbes d’énergie permettent ensuite de déterminer l’allongement maximal de l’élastique.
- **B — Mesures d’épaisseur.** Une construction à deux lentilles précède la mesure optique. Une seconde mesure exploite la charge d’un condensateur dans un circuit RC.
- **C — Étude d’un film de savon.** L’écart de phase entre deux ondes réfléchies relie les franges à l’épaisseur du film.

Pour répartir les 3 h 30, on peut consacrer environ 1 h 30 à l’exercice 1, 50 min à chacune des deux options et 20 min à la lecture initiale et à la vérification. Les questions directes sur les couples acide-base, la chute libre et les conditions d’interférence permettent d’avancer avant les constructions et les estimations graphiques. Le corrigé couvre les trois options. À l’entraînement, cherchez d’abord chaque question, puis essayez de repartir avec l’indication avant d’ouvrir la solution.

## Exercice 1 — Vers la synthèse du Plexiglas

La synthèse passe par deux transformations successives. L’estérification produit le monomère MMA, puis la polymérisation l’assemble en longues chaînes de PMMA.

## 1. Étude de l’acide méthacrylique

Un acide de Brønsted cède un proton et sa base conjuguée peut en capter un. Dans l’eau, un acide faible forme un mélange à l’équilibre. Le tableau d’avancement et la constante d’acidité relient alors le pH à la concentration préparée.

### Q1.1

> [!INDICATION]
> Associer chaque voie d’exposition mentionnée dans la fiche de sécurité à un moyen de protection adapté.

#### Solution

L’acide méthacrylique est corrosif pour la peau et les yeux, et le contact cutané est toxique. Il faut donc porter **une blouse, des gants adaptés et des lunettes de protection**. Les vapeurs sont nocives par inhalation et peuvent irriter les voies respiratoires, d’où la **manipulation sous hotte aspirante**. Un prélèvement à la pipette se fait avec une propipette pour limiter le risque d’ingestion.

### Q1.2

> [!INDICATION]
> Partir de la formule semi-développée. Laisser implicites les carbones du squelette et les hydrogènes qu’ils portent. Conserver les symboles des oxygènes et le H porté par l’oxygène.

#### Solution

Le trait double relie le carbone terminal au carbone portant la ramification méthyle. Les points marquent les jonctions du squelette, à des positions où les atomes de carbone restent implicites.

```text
               O
               ║
    ═════●─────●──OH
         │
         │
```

**Entourer le groupe carboxyle** $\mathrm{-C(=O)-OH}$, qui comprend le carbone et les deux oxygènes, **et la double liaison** $\mathrm{C{=}C}$ caractéristique d’un alcène.

### Q1.3

> [!INDICATION]
> Repérer la liaison du groupe carboxyle qui peut libérer un proton. Déterminer la charge de l’espèce qui reste.

#### Solution

L’hydrogène porté par l’oxygène du carboxyle peut partir sous forme de $\mathrm{H^+}$. L’acide forme alors l’ion méthacrylate, qui porte une charge négative. Le squelette carboné et la liaison $\mathrm{C{=}C}$ sont conservés. Le couple acide/base est **acide méthacrylique / ion méthacrylate**, de formules $\mathrm{CH_2{=}C(CH_3){-}COOH}$ et $\mathrm{CH_2{=}C(CH_3){-}COO^-}$.

### Q1.4

> [!INDICATION]
> Écrire un transfert de proton entre les deux couples impliqués. Quelle espèce capte le proton libéré par HA ?

#### Solution

L’eau accepte le proton cédé par $\mathrm{HA}$ et forme un ion oxonium. L’équation de l’équilibre est

$$
\boxed{\mathrm{HA_{(aq)} + H_2O_{(l)} \rightleftharpoons A^-_{(aq)} + H_3O^+_{(aq)}}}
$$

On vérifie que les charges des deux ions produits se compensent.

### Q1.5

> [!INDICATION]
> Utiliser l’équation précédente pour écrire le quotient de réaction à l’équilibre. Identifier le solvant.

#### Solution

Le numérateur rassemble les espèces formées et le dénominateur contient l’acide restant. L’eau est le solvant. En introduisant la concentration de référence $c^\circ=1\,\mathrm{mol\,L^{-1}}$ pour écrire une constante sans dimension, on obtient

$$
\boxed{K_{\mathrm A}=\frac{[\mathrm{A^-}]_{\mathrm{eq}}[\mathrm{H_3O^+}]_{\mathrm{eq}}}{[\mathrm{HA}]_{\mathrm{eq}}c^\circ}}
$$

Au lycée, on écrit souvent le quotient sans faire apparaître $c^\circ$. On y introduit alors les valeurs numériques des concentrations exprimées en $\mathrm{mol\,L^{-1}}$.

### Q1.6

> [!INDICATION]
> Convertir la concentration massique en concentration en quantité de matière, puis relier la quantité d’acide dissociée à celle d’ions oxonium produits.

> [!INDICATION]
> Poser l’avancement par litre de solution et l’introduire dans le quotient d’équilibre. Le pH s’obtient à partir de la racine physiquement possible.

#### Solution

La concentration initiale d’acide s’obtient en divisant la masse d’acide par litre par la masse d’une mole.

$$
c=\frac{c_m}{M}
$$

$$
c\simeq 1{,}16\,\mathrm{mol\,L^{-1}}
$$

On note $x$ l’avancement par litre. En négligeant l’autoprotolyse de l’eau, la stœchiométrie de Q1.4 donne les concentrations suivantes.

| Espèce | Concentration à l’équilibre |
| --- | --- |
| Acide $\mathrm{HA}$ | $c-x$ |
| Ion méthacrylate $\mathrm{A^-}$ | $x$ |
| Ion oxonium $\mathrm{H_3O^+}$ | $x$ |

On convertit le $\mathrm pK_{\mathrm A}$ en constante.

$$
K_{\mathrm A}=10^{-\mathrm pK_{\mathrm A}}
$$

L’expression issue de Q1.5 conduit à

$$
x^2+K_{\mathrm A}c^\circ x-K_{\mathrm A}c^\circ c=0
$$

On conserve la racine positive.

$$
x=\frac{\sqrt{(K_{\mathrm A}c^\circ)^2+4K_{\mathrm A}c^\circ c}-K_{\mathrm A}c^\circ}{2}
$$

$$
x\simeq 4{,}8\times10^{-3}\,\mathrm{mol\,L^{-1}}
$$

Cette valeur dépasse largement la concentration en ions oxonium dans l’eau pure, d’environ $10^{-7}\,\mathrm{mol\,L^{-1}}$ à 25 °C. L’hypothèse sur l’autoprotolyse est donc cohérente. On calcule le pH.

$$
\mathrm{pH}=-\log_{10}(x/c^\circ)
$$

$$
\boxed{\mathrm{pH}\simeq 2{,}3}
$$

> [!METHODE]
> Pour un calcul approché, on pourrait remplacer $c-x$ par $c$ dans l’expression de $K_{\mathrm A}$. Vérifiez alors cette approximation après le calcul. Ici, environ 0,4 % de l’acide est dissocié.

## 2. Synthèse du monomère — le méthacrylate de méthyle (MMA)

Le protocole enchaîne la réaction au reflux, la séparation par extraction et lavage, puis la purification par distillation. Pour déterminer le rendement, la masse théorique d’ester se calcule à partir de la quantité du réactif limitant.

### Q2.1

> [!INDICATION]
> Représenter séparément le trajet des vapeurs du ballon et celui de l’eau de refroidissement. Réfléchir au sens de circulation qui remplit la chemise du réfrigérant.

#### Solution

L’étape est un **chauffage à reflux sous agitation**.

```text
                  Ouvert à l’air
                        │
  Sortie d’eau ← ┌──────┴──────┐  raccord supérieur
                 │ Réfrigérant │
                 │   vertical  │
 Entrée d’eau  → └──────┬──────┘  raccord inférieur
                        │
                   .─────────.
                  (   Ballon  )  mélange réactionnel agité
                   '─────────'
                  Chauffe-ballon
```

L’eau de refroidissement entre en bas et sort en haut. La chemise reste ainsi pleine d’eau. Les vapeurs du mélange montent dans le tube central, se condensent au contact de ses parois froides et retombent dans le ballon. Le montage permet de chauffer en limitant les pertes de matière.

### Q2.2

> [!INDICATION]
> Associer la fonction acide carboxylique du premier réactif à la fonction alcool du second. Vérifier les atomes conservés quand une molécule d’eau est produite.

#### Solution

Le MMA comporte le groupement ester $\mathrm{-COOCH_3}$. Il provient de la combinaison du groupe carboxyle et du méthanol. La double liaison du squelette est conservée. L’estérification étant limitée, on représente l’équilibre par une double flèche.

$$
\boxed{\mathrm{CH_2{=}C(CH_3){-}COOH + CH_3OH \rightleftharpoons CH_2{=}C(CH_3){-}COOCH_3 + H_2O}}
$$

Les quatre coefficients stœchiométriques valent 1.

### Q2.3

> [!INDICATION]
> La solubilité renseigne sur la répartition des espèces entre les phases. La densité renseigne sur l’ordre des deux couches dans l’ampoule.

#### Solution

L’éther diéthylique est peu soluble dans l’eau et dissout le MMA. Il constitue donc le solvant de la phase organique, qui contient l’essentiel de l’ester extrait. L’éther a une densité de $0{,}71$ et le MMA une densité de $0{,}94$. La phase organique a une densité inférieure à celle de l’eau et forme **la couche supérieure**.

**La couche inférieure est aqueuse.** Le lavage entraîne dans cette couche une partie du méthanol et de l’acide méthacrylique résiduels, solubles dans l’eau, ainsi que des espèces issues de l’acide sulfurique.

> [!METHODE]
> Pour identifier la couche qui contient le produit, lisez d’abord les solubilités. Pour la placer dans l’ampoule, appuyez-vous sur la densité du solvant majoritaire de cette couche.

### Q2.4

> [!INDICATION]
> Repérer, dans le tableau, la propriété physique utilisée en distillation. Quelle grandeur enregistrer dans les vapeurs qui arrivent au réfrigérant ?

#### Solution

La distillation fractionnée sert à **séparer le MMA des autres constituants du liquide et à le purifier** grâce à leurs températures d’ébullition différentes. On place le thermomètre en tête de la colonne, à l’entrée du réfrigérant, pour mesurer la température des vapeurs qui vont être recueillies. À pression atmosphérique, on prélève la fraction du **palier vers $101\,^\circ\mathrm C$**, température d’ébullition du MMA. L’éther diéthylique et le méthanol sont plus volatils d’après les données.

### Q2.5

> [!INDICATION]
> Pour chaque réactif, chercher sa masse avant de diviser par sa masse molaire. Utiliser la densité de l’eau pour passer de la densité du méthanol à sa masse volumique.

#### Solution

Pour l’acide méthacrylique, la masse introduite vaut $10{,}0\,\mathrm g$. On calcule

$$
n_{\mathrm{acide}}=\frac{m_{\mathrm{acide}}}{M_{\mathrm{acide}}}
$$

$$
\boxed{n_{\mathrm{acide}}\simeq 0{,}116\,\mathrm{mol}}
$$

Le méthanol est mesuré en volume. Sa masse volumique s’obtient en multipliant sa densité par celle de l’eau.

$$
\rho_{\text{méthanol}}=d_{\text{méthanol}}\rho_{\mathrm{eau}}
$$

Elle vaut $0{,}79\,\mathrm{g\,mL^{-1}}$. Avec le volume $V=35\,\mathrm{mL}$ introduit à l’étape a, on en déduit

$$
n_{\text{méthanol}}=\frac{\rho_{\text{méthanol}}V_{\text{méthanol}}}{M_{\text{méthanol}}}
$$

$$
\boxed{n_{\text{méthanol}}\simeq 0{,}86\,\mathrm{mol}}
$$

L’acide sulfurique intervient dans le protocole comme catalyseur de l’estérification.

### Q2.6

> [!INDICATION]
> Comparer les quantités introduites après division par les coefficients stœchiométriques. Utiliser ensuite le coefficient du MMA pour obtenir sa quantité maximale.

#### Solution

Une mole d’acide réagit avec une mole de méthanol et donne une mole de MMA. Les coefficients des deux réactifs valent 1, donc celui dont la quantité initiale est la plus faible, **l’acide méthacrylique**, est limitant. Dans l’hypothèse d’une transformation totale, on consomme tout cet acide et on forme autant de MMA.

$$
m_{\mathrm{MMA,max}}=n_{\mathrm{acide}}M_{\mathrm{MMA}}
$$

$$
\boxed{m_{\mathrm{MMA,max}}\simeq 11{,}6\,\mathrm g}
$$

> [!METHODE]
> Dans un calcul de rendement, cette masse théorique sert de référence. La masse recueillie expérimentalement peut être plus faible du fait de l’équilibre et des pertes pendant les étapes de séparation.

### Q2.7

> [!INDICATION]
> Dans le protocole, repérer une action qui agit sur la durée nécessaire pour former le MMA, puis une action sur les proportions des réactifs.

#### Solution

**Le chauffage à reflux augmente la vitesse de formation du MMA** en élevant la température. L’ajout d’acide sulfurique fournit une autre réponse pour la vitesse, par catalyse. Un catalyseur accélère l’établissement de l’équilibre en accélérant les deux sens de la réaction. La composition à l’équilibre est la même pour des quantités initiales et une température données.

**Le méthanol est introduit en excès**, ce qui favorise la formation de l’ester à l’équilibre et augmente le rendement. Les quantités calculées en Q2.5 montrent que cet excès est important.

## 3. Synthèse et propriétés du polymère — le polyméthacrylate de méthyle (PMMA)

La structure chimique indique quelle bande infrarouge suivre. Les mesures de concentration permettent ensuite d’étudier le temps de demi-réaction, la vitesse instantanée et l’ordre de la loi de vitesse.

### Q3.1

> [!INDICATION]
> Repérer, dans le monomère, les deux carbones qui se raccordent aux motifs voisins lors de la polymérisation. Suivre les substituants portés par chacun.

#### Solution

La liaison double $\mathrm{C{=}C}$ du MMA devient une liaison simple dans la chaîne du PMMA. Le premier carbone du motif porte deux hydrogènes. Le deuxième porte un groupe méthyle et un groupe ester, conservés lors de la transformation.

$$
\boxed{\mathrm{-CH_2-C(CH_3)(COOCH_3)-}}
$$

Les deux tirets aux extrémités du motif représentent ses liaisons avec le reste de la chaîne.

### Q3.2

> [!INDICATION]
> Comparer les liaisons du motif à celles du monomère. Chercher dans le tableau quel domaine de nombres d’onde renseigne sur la liaison consommée.

#### Solution

Le monomère MMA possède une liaison $\mathrm{C{=}C}$, consommée par la polymérisation. Le tableau place son absorption entre $1620$ et $1690\,\mathrm{cm^{-1}}$. Le spectre du MMA montre une bande plus faible du côté des petits nombres d’onde de la forte bande du carbonyle. Elle disparaît dans le spectre du PMMA. La liaison $\mathrm{C{=}O}$ du groupe ester est présente dans les deux espèces, d’où la persistance de sa bande d’absorption.

**La bande attribuée à la liaison $\mathrm{C{=}C}$ s’atténue au fur et à mesure que le monomère est consommé.** En suivant cette bande, on peut donc suivre l’avancement de la polymérisation.

### Q3.3

> [!INDICATION]
> Calculer la concentration au milieu de l’intervalle entre la concentration initiale et la concentration finale. Tracer sur la figure 3 les deux projections nécessaires pour lire le temps.

#### Solution

Le temps de demi-réaction correspond à la moitié de l’avancement final. Ici, la concentration finale de MMA est négligeable devant sa concentration initiale à l’échelle du graphe. On cherche donc l’instant où le mélange contient environ la moitié du MMA initial.

$$
[\mathrm{MMA}](t_{1/2})\simeq \frac{[\mathrm{MMA}](0)}{2}
$$

Avec le tableau de la figure 2, l’ordonnée à reporter est $259\,\mathrm{mmol\,L^{-1}}$. On va horizontalement jusqu’à la courbe pointillée de la figure 3, puis verticalement vers l’axe des temps. **On lit $t_{1/2}$ d’environ $1{,}2\,\mathrm h$.** Le point à 1 h est encore à $311\,\mathrm{mmol\,L^{-1}}$, au-dessus de $259\,\mathrm{mmol\,L^{-1}}$. La moitié du monomère est consommée à l’échelle de l’heure. Au bout de 6 h, les $14{,}4\,\mathrm{mmol\,L^{-1}}$ restants représentent environ 3 % de la quantité initiale.

### Q3.4

> [!INDICATION]
> Sur un graphe concentration-temps, identifier la pente qui caractérise la vitesse instantanée au tout début de la transformation.

> [!INDICATION]
> Choisir deux points assez écartés sur la tangente tracée et examiner le signe du rapport des variations de concentration et de temps.

#### Solution

Pour que la vitesse de disparition soit positive quand la concentration diminue, on prend l’opposé de la dérivée.

$$
v_p=-\frac{\mathrm d[\mathrm{MMA}]}{\mathrm dt}
$$

On trace la tangente à la courbe pointillée de la figure 3 à $t=0$. Elle part de $(0\,\mathrm h\,;\,518\,\mathrm{mmol\,L^{-1}})$ et passe au voisinage de $(1{,}0\,\mathrm h\,;\,310\,\mathrm{mmol\,L^{-1}})$. Ces deux lectures permettent d’estimer la pente. La figure 4 confirme l’ordre de grandeur : son point d’abscisse $518\,\mathrm{mmol\,L^{-1}}$ a une ordonnée voisine de $207\,\mathrm{mmol\,L^{-1}\,h^{-1}}$.

$$
v_{p,0}\simeq -\frac{310-518}{1{,}0-0}\,\mathrm{mmol\,L^{-1}\,h^{-1}}
$$

$$
\boxed{v_{p,0}\simeq 2{,}1\times10^2\,\mathrm{mmol\,L^{-1}\,h^{-1}}}
$$

> [!PIEGE]
> Deux points expérimentaux de la courbe, à 0 h et à 1 h, donnent par exemple $207\,\mathrm{mmol\,L^{-1}\,h^{-1}}$. Ce quotient mesure une variation moyenne sur la première heure. Pour la vitesse instantanée, les deux points de lecture doivent appartenir à la tangente à l’instant choisi.

### Q3.5

> [!INDICATION]
> Traduire graphiquement la proportionnalité entre deux grandeurs. Vérifier si cette description correspond à la tendance d’ensemble de la figure 4.

#### Solution

Si la réaction admet une loi de vitesse d’ordre 1 en MMA, sa vitesse de disparition vérifie

$$
v_p=k[\mathrm{MMA}]
$$

Le coefficient $k$ a alors pour unité $\mathrm{h^{-1}}$ avec les axes du sujet. Le graphique attendu est une droite passant par l’origine. La droite pointillée proposée est de cette forme à la précision de lecture et suit la tendance générale du nuage. **Une loi d’ordre 1 est compatible avec les données à titre de modèle approché.** Les points sont dispersés, notamment celui d’abscisse $311\,\mathrm{mmol\,L^{-1}}$.

## Exercice A — Saut à l’élastique

La chute libre prend fin lorsque la distance au point de départ atteint la longueur de l’élastique non étiré. L’étude énergétique distingue ensuite l’altitude du sauteur, la distance parcourue depuis le pont et l’allongement de l’élastique.

### Q1

> [!INDICATION]
> Faire le bilan des forces pendant la chute libre, puis projeter la deuxième loi de Newton sur les axes du sujet.

#### Solution

Le système étudié est le sauteur avec son équipement. Dans le référentiel terrestre supposé galiléen et pendant la chute libre, son poids est la seule force prise en compte.

$$
m\vec a=m\vec g
$$

Le poids est vertical vers le bas. Comme $\vec k$ pointe vers le haut et que la projection horizontale du poids est nulle, on a

$$
\boxed{\vec a(t)=\begin{pmatrix}0\\-g\end{pmatrix}_{(\vec i,\vec k)}}
$$

### Q2

> [!INDICATION]
> Intégrer deux fois la composante verticale de l’accélération. À chaque intégration, utiliser la donnée initiale correspondant à la grandeur recherchée.

#### Solution

L’accélération projetée sur $Oz$ vaut $-g$. La vitesse initiale pointe vers le bas, donc sa projection initiale vaut $-v_0$.

$$
v_z(t)=-gt-v_0
$$

Cette vitesse est la dérivée de l’altitude. Comme le départ s’effectue à l’altitude $H$,

$$
\boxed{z(t)=-\frac{1}{2}gt^2-v_0t+H}
$$

### Q3

> [!INDICATION]
> Relier les coefficients du polynôme expérimental à des grandeurs physiques connues du sujet. Donner deux comparaisons chiffrées.

#### Solution

**Le modèle expérimental est cohérent avec l’équation de la chute libre.**

- Le coefficient prévu de $t^2$ est $-g/2$, soit environ $-4{,}905\,\mathrm{m\,s^{-2}}$. Il est compatible avec le coefficient ajusté $-4{,}90\,\mathrm{m\,s^{-2}}$.
- Le terme constant représente $z(0)$, la hauteur initiale. La valeur ajustée $49{,}8\,\mathrm m$ est cohérente avec une hauteur de pont d’environ $50\,\mathrm m$.

### Q4

> [!INDICATION]
> Exprimer le chemin parcouru vers le bas en fonction de $z(t)$ et de la hauteur de départ. Quelle est la longueur de l’élastique au début de la mise en tension ?

#### Solution

L’élastique atteint juste sa longueur à vide quand le sauteur est descendu de $L_0$. Avec l’équation ajustée, la référence de départ est $H=49{,}8\,\mathrm m$.

$$
H-z(t)=L_0
$$

En posant $a=4{,}90\,\mathrm{m\,s^{-2}}$ pour le coefficient de $t^2$ en valeur absolue, on résout

$$
at^2+v_0t-L_0=0
$$

La solution positive est

$$
t=\frac{\sqrt{v_0^2+4aL_0}-v_0}{2a}
$$

Avec $v_0=1{,}10\,\mathrm{m\,s^{-1}}$ et $L_0=8{,}0\,\mathrm m$,

$$
\boxed{t\simeq 1{,}17\,\mathrm s}
$$

### Q5

> [!INDICATION]
> Reprendre l’expression de la composante de la vitesse trouvée en Q2. Tenir compte du sens du mouvement pour retrouver la norme.

#### Solution

Le vecteur vitesse est vertical vers le bas au moment de la mise en tension. Sa composante $v_z$ est négative et sa norme est l’opposé de cette composante.

$$
v=gt+v_0
$$

En prenant la date trouvée en Q4, on obtient

$$
\boxed{v\simeq 12{,}6\,\mathrm{m\,s^{-1}}}
$$

> [!PIEGE]
> Le signe de $v_z$ indique le sens de déplacement suivant l’axe vertical. La valeur demandée de la vitesse est une norme.

## 6. Distance de sécurité

### Q6.1

> [!INDICATION]
> À la fin de la deuxième phase, le sauteur s’arrête et son altitude est minimale. Repérer les courbes dont le comportement traduit chacun de ces deux faits. Examiner aussi la somme des deux énergies en chute libre.

#### Solution

L’énergie cinétique dépend du carré de la vitesse.

$$
E_{\mathrm c}=\frac{1}{2}mv^2
$$

Elle est faible au début et près du point bas, et augmente pendant la chute libre. **C’est la courbe C.** L’énergie potentielle de pesanteur s’écrit

$$
E_{\mathrm p}=mgz
$$

Elle est élevée au départ, diminue pendant la descente, quand $z$ décroît, et passe par un minimum au point bas avant d’augmenter à nouveau. **C’est la courbe B.**

Quand l’élastique est détendu, l’énergie mécanique se réduit à la somme de ces deux énergies. Elle reste à peu près constante pendant la chute libre, où le poids est la seule force prise en compte. **L’énergie mécanique correspond à la courbe A.**

### Q6.2

> [!INDICATION]
> Une nouvelle forme d’énergie intervient lorsque l’élastique se tend. Chercher quelles données permettraient de calculer l’énergie stockée par l’élastique à un instant donné.

#### Solution

Aux énergies cinétique et potentielle de pesanteur, il faut ajouter **l’énergie potentielle élastique**. L’allongement à chaque instant se déduit de la différence entre la longueur en tension et la longueur à vide. La première se déduit ici de l’altitude du sauteur mesurée sur la vidéo, en supposant l’élastique vertical à partir du pont. Il manque la relation entre la tension de l’élastique et l’allongement.

Dans le modèle d’un élastique linéaire, cette caractéristique est donnée par la raideur $k$ et l’énergie élastique vaut

$$
E_{\text{p, él}}=\frac{1}{2}k(\Delta L)^2
$$

**La raideur et l’allongement permettent alors de compléter la courbe A.**

### Q6.3

> [!INDICATION]
> Repérer l’instant où le sauteur atteint son altitude minimale. Lire le niveau d’énergie qui donne cette altitude, puis distinguer la descente totale de l’allongement de l’élastique.

#### Solution

À l’arrivée au point bas, vers $2{,}5\,\mathrm s$, la courbe B indique une énergie potentielle minimale d’environ $2{,}25\times 10^4\,\mathrm J$. Comme le niveau de référence est le sol, on obtient l’altitude minimale par

$$
z_{\min}=\frac{E_{\mathrm{p,min}}}{mg}
$$

Avec $m=80\,\mathrm{kg}$ et $g=9{,}81\,\mathrm{m\,s^{-2}}$, l’altitude minimale est voisine de $29\,\mathrm m$. La distance maximale parcourue lors de la descente est

$$
d_{\max}=H-z_{\min}
$$

$$
\boxed{d_{\max}\simeq 21\,\mathrm m}
$$

L’élastique a déjà une longueur $L_0$ quand il commence à tirer sur le sauteur. Celui-ci descend donc d’une distance supplémentaire $\Delta L_{\max}$ pendant la mise en tension.

$$
\Delta L_{\max}=d_{\max}-L_0
$$

On trouve $\Delta L_{\max}\simeq 13\,\mathrm m$. Le critère impose un allongement d’au plus $4L_0$, soit $32\,\mathrm m$. **Cette exigence est satisfaite pour le saut étudié.**

> [!METHODE]
> On peut aussi traduire la limite en une distance totale maximale autorisée. Ajouter la chute libre $L_0$ aux $4L_0$ d’allongement permis donne $5L_0$, soit $40\,\mathrm m$.

## Exercice B — Mesures d’épaisseur

La technique optique mesure le déplacement nécessaire pour faire la mise au point sur chaque face d’un film. La méthode électrique exploite la capacité du condensateur formé par la pochette entière et deux armatures d’aluminium.

## 1. Mesure optique de l’épaisseur du film plastique

Pour une lentille convergente, un rayon qui passe par le centre optique continue en ligne droite. Un rayon incident parallèle à l’axe ressort en passant par le foyer image. La position de l’objet par rapport au foyer objet détermine si les rayons émergents peuvent se croiser.

### Q1.1

> [!INDICATION]
> Tracer deux rayons remarquables par lentille en partant du sommet de l’objet. Le point image de la première lentille devient le point de départ de la deuxième construction.

#### Solution

**Objectif.** Depuis $B$, tracer un rayon parallèle à l’axe jusqu’à l’objectif. Après traversée, il passe par $F'_1$. Tracer aussi le rayon $BO_1$ et le prolonger en ligne droite.

Leur intersection $B_1$ se trouve sous l’axe. En projetant perpendiculairement ce point sur l’axe, on place $A_1$ entre $F'_1$ et $F_2$.

**Oculaire.** Repartir de $B_1$. Un rayon passe sans déviation par $O_2$. Un autre atteint l’oculaire parallèlement à l’axe et ressort par $F'_2$.

Leurs parties émergentes se coupent en $B_2$ au-dessus de l’axe et à droite de $F'_2$. La projection sur l’axe donne $A_2$.

Sur l’annexe, les points de l’axe apparaissent dans l’ordre suivant lorsqu’on suit la lumière.

```text
A — F₁ — O₁ — F′₁ — A₁ — F₂ — O₂ — F′₂ — A₂
```

### Q1.2

> [!INDICATION]
> Examiner si les rayons émergents se coupent, puis comparer la hauteur et le sens des flèches de l’image finale et de l’objet initial.

#### Solution

**L’image est réelle** puisque les rayons issus de l’oculaire convergent vers $B_2$. L’objectif a donné une image intermédiaire avec $B_1$ sous l’axe. L’oculaire effectue un deuxième renversement car $A_1$ se trouve avant $F_2$.

Comme $B$ et $B_2$ sont du même côté de l’axe, **l’image finale est droite par rapport à $AB$**. Sur la construction, sa hauteur dépasse celle de l’objet. **L’image est agrandie.**

### Q1.3

> [!INDICATION]
> Une image à l’infini correspond à des rayons émergents parallèles pour chaque point pris séparément. Utiliser la propriété du plan focal objet d’une lentille convergente.

#### Solution

Pour placer l’image finale à l’infini, il faut que **l’image intermédiaire soit dans le plan focal objet de l’oculaire**. On règle l’appareil pour que $A_1$ soit confondu avec $F_2$. La construction à partir de $B_1$, situé dans le même plan, donne alors un faisceau émergent parallèle et incliné par rapport à l’axe.

### Q1.4

> [!INDICATION]
> Lire les deux graduations à partir du trait blanc et ne garder que leur écart. Convertir cet écart en déplacement réel de la vis, puis utiliser l’indice du film.

#### Solution

Les photographies de la figure 3 indiquent environ 128 pour le premier réglage et 150 pour le second. L’écart est donc de 22 unités sur la graduation. Le constructeur indique que 10 unités correspondent à $20\,\mathrm{\mu m}$ de déplacement.

$$
\Delta d=\frac{\Delta g}{10}\times 20\,\mathrm{\mu m}
$$

$$
\Delta d\simeq 44\,\mathrm{\mu m}
$$

L’énoncé identifie ce déplacement à $e/n$. L’épaisseur recherchée est celle du film.

$$
e=n\Delta d
$$

$$
\boxed{e\simeq 66\,\mathrm{\mu m}}
$$

Cette valeur est comprise dans l’intervalle annoncé de $50$ à $120\,\mathrm{\mu m}$.

> [!PIEGE]
> Le déplacement entre les mises au point correspond à une épaisseur apparente. Pour retrouver l’épaisseur du film avec la relation donnée, il faut multiplier par l’indice $n$.

## 2. Mesure capacitive de l’épaisseur du film plastique

Dans un circuit RC série, le condensateur initialement déchargé se charge progressivement sous une tension constante. Le temps caractéristique est le produit de la résistance par la capacité. La forme de la courbe de charge permet de mesurer ce produit.

### Q2.1

> [!INDICATION]
> Écrire la loi des mailles dans le circuit fermé. Exprimer ensuite le courant en fonction de la charge, puis de la tension du condensateur.

#### Solution

On oriente $i$ vers l’armature de charge $q$. Avec la convention récepteur pour la résistance et le condensateur, la loi des mailles donne

$$
E=Ri+u_C
$$

D’après la définition du courant et la relation du condensateur,

$$
i=\frac{\mathrm dq}{\mathrm dt}
$$

$$
q=Cu_C
$$

Comme $C$ est constante, la loi des mailles s’écrit alors, pour $t\geq 0$,

$$
\boxed{RC\frac{\mathrm du_C}{\mathrm dt}+u_C=E}
$$

### Q2.2

> [!INDICATION]
> Déterminer d’abord les constantes accessibles avec les limites à $t=0$ et en régime permanent. Injecter ensuite l’expression de la tension dans l’équation différentielle.

#### Solution

En régime permanent, $u_C$ tend vers $B$ et sa dérivée tend vers zéro. L’équation de Q2.1 donne

$$
\boxed{B=E}
$$

À l’instant initial, la tension est nulle puisque le condensateur est déchargé.

$$
A+B=0
$$

$$
\boxed{A=-E}
$$

Pour déterminer $\tau$, on dérive la forme proposée.

$$
\frac{\mathrm du_C}{\mathrm dt}=-\frac{A}{\tau}\mathrm e^{-t/\tau}
$$

Après substitution dans l’équation différentielle, le coefficient du terme exponentiel doit s’annuler.

$$
A\left(1-\frac{RC}{\tau}\right)=0
$$

Comme la tension varie pendant la charge, $A$ est non nul.

$$
\boxed{\tau=RC}
$$

On retrouve la loi de charge pour un condensateur initialement déchargé.

$$
u_C(t)=E\left(1-\mathrm e^{-t/(RC)}\right)
$$

### Q2.3

> [!INDICATION]
> Repérer la tension finale sur la figure 6. Calculer la fraction de cette tension atteinte après une durée $\tau$, puis lire l’abscisse correspondante.

#### Solution

La courbe de charge se stabilise sur un palier. Son ordonnée donne **$B\simeq 6{,}0\,\mathrm V$**. Le facteur exponentiel vaut $\mathrm e^{-1}$ lorsque $t=\tau$.

$$
u_C(\tau)=B(1-\mathrm e^{-1})
$$

À la date $\tau$, le condensateur est donc chargé à environ 63 % de la tension finale. Sur la figure 6, tracer l’horizontale d’ordonnée voisine de $3{,}8\,\mathrm V$, puis projeter son intersection avec la courbe sur l’axe des temps. **On lit $\tau\simeq 6{,}0\times 10^{-5}\,\mathrm s$.**

> [!METHODE]
> Une deuxième construction consiste à tracer la tangente à l’origine. Son intersection avec l’horizontale du régime permanent a pour abscisse $\tau$ si la charge suit le modèle RC.

### Q2.4

> [!INDICATION]
> Isoler la capacité dans la relation entre $\tau$, $R$ et $C$.

#### Solution

$$
C=\frac{\tau}{R}
$$

On utilise $R=1{,}00\times10^4\,\mathrm{\Omega}$ et la constante de temps obtenue en Q2.3.

$$
\boxed{C\simeq 6{,}0\times10^{-9}\,\mathrm F}
$$

En unités usuelles, cela correspond à environ $6{,}0\,\mathrm{nF}$.

### Q2.5

> [!INDICATION]
> Calculer l’aire d’une armature en mètres carrés. Identifier dans la formule la distance qui sépare les deux armatures et la relier à l’épaisseur d’un film.

#### Solution

La surface en regard vaut

$$
S=(0{,}20\,\mathrm m)^2
$$

La pochette comporte deux films, donc les armatures sont séparées par $2e$. En isolant l’épaisseur d’un seul film dans la relation imposée en unités SI,

$$
e=\frac{1{,}95\times10^{-11}S}{2C}
$$

$$
e\simeq 6{,}5\times10^{-5}\,\mathrm m
$$

$$
\boxed{e\simeq 65\,\mathrm{\mu m}}
$$

Ce résultat appartient à la gamme annoncée de 50 à $120\,\mathrm{\mu m}$. Il est très proche de la valeur optique d’environ $66\,\mathrm{\mu m}$, compte tenu de la précision des deux lectures.

## Exercice C — Étude d’un film de savon

Deux ondes réfléchies par les faces du film se superposent. L’une parcourt un aller-retour à l’intérieur du film. La différence de chemin optique donnée dans le sujet tient également compte de l’effet des réflexions sur la phase.

## 1. Le phénomène d’interférences

### Q1.1

> [!INDICATION]
> Relier l’aspect clair ou sombre d’une bande à l’intensité reçue après la superposition des deux ondes.

#### Solution

La figure 3 est filtrée pour sélectionner la longueur d’onde de $600\,\mathrm{nm}$. Dans les **bandes claires**, l’intensité est renforcée, ce qui caractérise les interférences **constructives**. Dans les **bandes sombres**, elle est minimale, ce qui caractérise les interférences **destructives**.

### Q1.2

> [!INDICATION]
> Se représenter une crête de la première onde au point d’observation. Examiner ce qui se produit si elle coïncide avec une crête ou avec un creux de la seconde.

#### Solution

Lors d’interférences **constructives**, les deux ondes arrivent en phase. Les crêtes coïncident entre elles et les creux coïncident entre eux. Les amplitudes se renforcent. Lors d’interférences **destructives**, les ondes arrivent en opposition de phase. Une crête de l’une coïncide avec un creux de l’autre. Si les amplitudes sont égales, la superposition s’annule.

Quand la différence de chemin optique effective est $\delta$, les deux conditions s’écrivent, avec $k$ entier,

$$
\delta=k\lambda
$$

pour les maxima, et

$$
\delta=\left(k+\frac{1}{2}\right)\lambda
$$

pour les minima.

### Q1.3

> [!INDICATION]
> Calculer la différence de chemin optique avec la formule donnée. L’exprimer en nombre de longueurs d’onde et comparer ce nombre à un entier ou à un demi-entier.

#### Solution

L’épaisseur au point $M$ vaut $900\,\mathrm{nm}$ et la longueur d’onde dans l’air vaut $600\,\mathrm{nm}$. Les deux longueurs sont exprimées dans la même unité. On obtient

$$
\delta(M)=2ne-\frac{\lambda}{2}
$$

$$
\delta(M)\simeq 2{,}11\times10^3\,\mathrm{nm}
$$

$$
\frac{\delta(M)}{\lambda}\simeq 3{,}52
$$

Le rapport est très proche de $3{,}5$, qui correspond à une opposition de phase, avec un écart d’environ $0{,}02$ longueur d’onde. **Les interférences au point $M$ sont quasi destructives.**

> [!PIEGE]
> La formule donnée retranche déjà $\lambda/2$ pour tenir compte de l’effet de la réflexion. Le rapport se compare directement à un entier ou à un demi-entier.

## 2. Comparaison du phénomène d’interférences suivant la longueur d’onde étudiée

À une longueur d’onde donnée, les différentes franges claires correspondent à une suite d’épaisseurs. Changer de longueur d’onde change cette suite et les épaisseurs qui donnent un maximum d’intensité.

### Q2.1

> [!INDICATION]
> Appliquer la condition de maximum d’intensité à la différence de chemin optique donnée en Q1.3. Isoler l’épaisseur.

#### Solution

Une frange brillante correspond à un décalage effectif de $k$ longueurs d’onde, avec $k$ entier.

$$
2ne_k-\frac{\lambda}{2}=k\lambda
$$

En reportant le terme dû à la réflexion dans le membre de droite, on obtient

$$
2ne_k=\left(k+\frac{1}{2}\right)\lambda
$$

$$
\boxed{e_k=\frac{2k+1}{4}\frac{\lambda}{n}}
$$

Une épaisseur positive exige $2k+1>0$, donc $k$ est positif ou nul.

### Q2.2

> [!INDICATION]
> Prendre le plus petit ordre autorisé dans la formule et utiliser la longueur d’onde de l’image bleue.

#### Solution

Dans l’expression de $e_k$, tous les facteurs sont positifs et $e_k$ augmente avec $k$. L’ordre $k=0$ donne l’épaisseur minimale.

$$
e_{\min}=\frac{\lambda_{\mathrm{bleu}}}{4n}
$$

Avec $\lambda_{\mathrm{bleu}}=458\,\mathrm{nm}$ et $n=1{,}34$,

$$
\boxed{e_{\min}\simeq 85{,}4\,\mathrm{nm}}
$$

### Q2.3

> [!INDICATION]
> Considérer ce que la pesanteur fait au liquide dans la partie haute du film. Relier ensuite l’approche d’une très faible épaisseur à l’aspect de la zone observée.

#### Solution

La pesanteur entraîne le liquide vers le bas et le film s’amincit dans sa partie haute. Les régions situées plus bas atteignent progressivement, elles aussi, de très faibles épaisseurs. Lorsque $2ne$ est très petit devant $\lambda$, la différence de chemin optique est proche de $-\lambda/2$. Les deux ondes arrivent alors approximativement en opposition de phase. **La zone d’interférences destructives s’étend vers le bas à mesure que le film s’amincit.**

### Q2.4

> [!INDICATION]
> Sur chaque moitié de la figure 5, suivre les franges claires à partir de la dernière frange numérotée et prolonger le comptage jusqu’au repère $A$.

> [!INDICATION]
> Calculer séparément l’épaisseur avec l’ordre relevé en bleu et celui relevé en rouge-orangé. Comparer les deux estimations.

#### Solution

On continue la numérotation des franges claires, vers les épaisseurs croissantes, à partir de la frange $k=3$ de chaque demi-image. On atteint le point $A$ à **$k=8$ pour l’image bleue** et **$k=6$ pour l’image rouge-orangée**.

Pour l’image bleue,

$$
e_{8,\mathrm{bleu}}=\frac{17\lambda_{\mathrm{bleu}}}{4n}
$$

$$
e_{8,\mathrm{bleu}}\simeq 1453\,\mathrm{nm}
$$

Pour l’image rouge-orangée,

$$
e_{6,\mathrm{rouge}}=\frac{13\lambda_{\mathrm{rouge}}}{4n}
$$

$$
e_{6,\mathrm{rouge}}\simeq 1455\,\mathrm{nm}
$$

L’écart est de quelques nanomètres. Il est très petit devant l’écart entre les épaisseurs de deux franges consécutives, qui vaut $\lambda/(2n)$ pour une longueur d’onde donnée. La même zone du film peut donc être claire dans les deux images, pour une épaisseur d’environ

$$
\boxed{e_A\simeq 1{,}45\,\mathrm{\mu m}}
$$

## Bilan

- **Chimie.** Écrire la réaction et son quotient avant de calculer un pH. Pour le rendement d’une synthèse, identifier le réactif limitant à partir des coefficients stœchiométriques. En cinétique, un temps se lit sur l’axe horizontal et une vitesse instantanée se déduit de la pente d’une tangente.
- **Mécanique.** Poser l’orientation de l’axe et les conditions initiales avant d’intégrer. Pour retrouver une altitude sur un graphe d’énergie, commencer par identifier le niveau de référence de l’énergie potentielle.
- **Optique et électricité.** Dans une association de lentilles, construire chaque image dans l’ordre où la lumière rencontre les lentilles. Dans un circuit RC, utiliser le palier pour lire la tension finale, puis le niveau à 63 % pour lire le temps caractéristique.
- **Interférences.** Exprimer les longueurs dans la même unité et rapporter la différence de chemin optique à la longueur d’onde. Sur une photo numérotée, prolonger le comptage des franges séparément pour chaque couleur.
