# Bac technologique STL — Physique-chimie et mathématiques — Métropole 2026 · Corrigé guidé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | GPT-6.2 Sol | max · standard | non renseignée | — |
| Révision | GPT-6.3 Astra | max · standard | 12/12/2026 | [voir le diff](https://github.com/knoel99/corriges-concours/commit/eeb3fbbffbfdc03593a6a5a4cc298d7069f2baff#diff-db4a3dafd4f4c47d982727ad6c7dd1ab4845cb4d2a13e9a6b334e0e29784f3fb) |

## Présentation du sujet

L'épreuve de spécialité de physique-chimie et mathématiques (26-TLPCMAME1) dure trois heures. La physique-chimie compte pour 14 points et les mathématiques pour 6 points. La calculatrice en mode examen actif ou de type collège sans mémoire est autorisée. Les deux feuilles de documents réponse, numérotées 11 et 12, sont à joindre à la copie.

Les exercices sur les verres photochromes et la capture du dioxyde de carbone demandent de passer d'une observation à un modèle, puis d'interpréter les résultats. L'exercice 3 comporte quatre questions indépendantes de calcul. Le dernier exercice associe lecture de courbe et calcul de rendement.

Les quatre questions de l'exercice 3, la dilution et le calcul de surface sont des points d'entrée rapides. Les calculs du pH au volume d'eau salée forment la chaîne la plus longue. Garder une quinzaine de minutes sur les trois heures pour vérifier les unités, les comparaisons aux seuils et les tracés sur les documents réponse.

## Exercice 1 — Verres photochromes (5 points)

On repère d'abord l'espèce responsable de la coloration. Une représentation semi-logarithmique permet ensuite de caractériser sa disparition, puis l'exponentielle fournie sert à calculer un délai.

### Q1

> [!INDICATION]
> Repérer les carbones qui portent quatre liaisons simples. Suivre les branches autour de chacun pour vérifier si les quatre groupes sont différents.

#### Solution

Un carbone asymétrique est tétraédrique et lié à quatre groupes différents. Sur le DR 1, **entourer le carbone commun aux deux cycles, au-dessus des lettres N et O**.

Il est directement lié à N ainsi qu'à O. Ses deux autres liaisons mènent, l'une, au carbone portant deux groupes méthyle et, l'autre, à un carbone engagé dans une double liaison. Les quatre groupes sont donc différents.

> [!PIEGE]
> Pour comparer deux groupes qui commencent tous deux par un carbone, suivre les liaisons au-delà de ce premier atome. Un carbone qui porte deux groupes méthyle identiques échoue au critère des quatre groupes différents.

### Q2

> [!INDICATION]
> Relier le facteur de dilution au rapport du volume final au volume de solution mère prélevé.

> [!INDICATION]
> Choisir la verrerie jaugée adaptée à chacun des deux volumes.

#### Solution

Lors d'une dilution, la quantité de soluté présente dans le prélèvement est conservée. Pour un facteur de dilution $F$ et un volume final $V_{\text{final}}$, le volume de solution mère à prélever vérifie

$$
V_{\text{prélevé}}=\frac{V_{\text{final}}}{F}
$$

Ici, on obtient

$$
V_{\text{prélevé}}=\frac{100\,\mathrm{mL}}{10}
$$

Verser un peu de $S_0$ dans **un bécher** pour éviter de contaminer la réserve. Y prélever $10{,}0\,\mathrm{mL}$ avec **une pipette jaugée de 10,0 mL**, munie d'une propipette, puis verser ce prélèvement dans **une fiole jaugée de 100 mL**. Compléter avec de la propanone jusqu'au trait de jauge et homogénéiser.

### Q3

> [!INDICATION]
> Suivre, sur la figure 3, la flèche dont la légende correspond aux conditions après l'arrêt de la lampe.

#### Solution

Pendant l'irradiation, la transformation produit la forme colorée P. Après l'arrêt de la lampe, la cuve est à température ambiante et sans UV. La flèche de la figure 3 correspondant à ces conditions va de P vers R. **La transformation se fait dans le sens 2.**

### Q4

> [!INDICATION]
> Relier le sens de la transformation à la couleur de chacune des deux espèces.

#### Solution

À l'arrêt de l'irradiation, la solution contient P, responsable de la couleur bleu foncé. Comme P est consommé au profit de la forme incolore R, son effet sur la coloration diminue. **Le bleu s'atténue progressivement et la solution devient pratiquement incolore.**

### Q5

> [!INDICATION]
> Comparer les deux tracés et repérer celui dont les points s'alignent approximativement.

> [!INDICATION]
> Appliquer la formule du logarithme d'un produit pour déterminer l'effet du facteur $10^5$ sur l'ordonnée.

#### Solution

La figure 4 montre que $C_P$ décroît suivant une courbe. La figure 5 montre que les valeurs de $\ln(C_P\times 10^5)$ en fonction de $t$ s'alignent sur une droite décroissante. Avec $C_P$ exprimée numériquement en $\mathrm{mol\,L^{-1}}$, on a

$$
\ln(C_P\times 10^5)=\ln(C_P)+5\ln(10)
$$

Ce décalage vertical conserve la pente et l'alignement. Le tracé de $\ln(C_P)$ en fonction du temps est donc affine. C'est le critère graphique d'une **cinétique d'ordre 1 par rapport à P**.

### Q6

> [!INDICATION]
> Pour une cinétique d'ordre 1, la constante de vitesse intervient dans le coefficient directeur du tracé semi-logarithmique. Examiner le signe de la pente.

> [!INDICATION]
> Choisir deux points suffisamment éloignés sur la droite d'ajustement pour calculer son coefficient directeur.

#### Solution

On trace la droite qui représente au mieux les points de la figure 5. On relève deux abscisses $t_1$ et $t_2$ sur cette droite et les ordonnées correspondantes $y_1$ et $y_2$. La pente est le quotient de la différence des ordonnées par la différence des abscisses.

Pour une cinétique d'ordre 1, la pente vaut $-k$. On prend donc son opposé.

$$
\boxed{k=-\frac{y_2-y_1}{t_2-t_1}}
$$

L'ordonnée logarithmique est sans unité et le temps est en secondes, ce qui donne $k$ en $\mathrm{s^{-1}}$.

> [!METHODE]
> Pour estimer une pente à partir d'un nuage de points, choisir sur la droite d'ajustement deux points dont les abscisses sont éloignées l'une de l'autre. Cela réduit l'effet de l'imprécision de lecture des coordonnées.

### Q7

> [!INDICATION]
> Repérer le facteur constant devant l'exponentielle, puis appliquer la règle de dérivation de $\mathrm{e}^{u(t)}$.

#### Solution

Pour une fonction $u$ dérivable, on a

$$
(\mathrm{e}^u)'=u'\mathrm{e}^u
$$

Ici, $u(t)=-0{,}00702t$ et sa dérivée vaut $-0{,}00702$. Le facteur $3{,}1\times 10^{-5}$ reste en facteur dans la dérivée de $C$. Pour tout $t$ de $[0\,;\,1200]$, il vient

$$
\boxed{C'(t)=-0{,}00702\times 3{,}1\times 10^{-5}\,\mathrm{e}^{-0{,}00702t}}
$$

### Q8

> [!INDICATION]
> Interpréter la pente de la tangente à la courbe de $C$ à l'instant $t$. Quelles sont son unité et sa signification si elle est négative ?

#### Solution

La dérivée $C'(t)$ donne **la variation instantanée de la concentration en P par unité de temps**. L'unité est $\mathrm{mol\,L^{-1}\,s^{-1}}$, obtenue en divisant celle de la concentration par celle du temps. Le signe négatif traduit la consommation de P.

En convention positive, la vitesse volumique de disparition de P vaut

$$
v_{\text{disp}}(t)=-C'(t)
$$

### Q9

> [!INDICATION]
> Diviser par le facteur commun pour isoler l'exponentielle. Quel rapport reste-t-il à droite ?

> [!INDICATION]
> Appliquer le logarithme aux deux membres, isoler le temps et vérifier son appartenance à l'intervalle.

#### Solution

On divise les deux membres par $3{,}1\times 10^{-5}$, ce qui donne

$$
\mathrm{e}^{-0{,}00702t}=0{,}1
$$

Les deux membres sont strictement positifs. Le logarithme est strictement croissant sur $]0\,;\,+\infty[$. L'équation est donc équivalente à

$$
-0{,}00702t=\ln(0{,}1)
$$

Comme $0{,}1$ est l'inverse de $10$, on obtient $\ln(0{,}1)=-\ln(10)$. En divisant par $-0{,}00702$, on trouve la solution exacte

$$
t=\frac{\ln(10)}{0{,}00702}
$$

Sa valeur appartient à l'intervalle $[0\,;\,1200]$. En arrondissant à la seconde, **on obtient 328 s**.

### Q10

> [!INDICATION]
> Comparer le délai trouvé à la Q9 à la limite donnée dans l'énoncé, après avoir choisi une unité commune.

#### Solution

La concentration décroît, de sorte que l'instant trouvé à la Q9 est celui où la solution atteint le seuil associé à l'aspect pratiquement incolore. Les 3 min autorisées correspondent à 180 s.

$$
328\,\mathrm{s}>180\,\mathrm{s}
$$

Selon l'hypothèse de l'énoncé, le délai dans le verre est celui de la solution. **Le composé R est inadapté aux verres optiques selon le critère imposé**, car il leur faudrait environ 5 min 28 s pour redevenir pratiquement incolores.

> [!METHODE]
> Pour une concentration décroissante, on peut aussi évaluer la concentration au temps limite et comparer cette valeur au seuil de décoloration. Cela teste directement l'état de la solution à l'échéance.

## Exercice 2 — Capture du dioxyde de carbone (5 points)

La première partie porte sur la solubilité, exprimée en masse par litre. Dans la seconde, le pH et la constante d'acidité permettent de déterminer une concentration molaire. Le calcul de volume combine ensuite quantité de matière et concentration.

### Q1

> [!INDICATION]
> Repérer 25 °C à mi-chemin entre les graduations de 24 °C et 26 °C, puis suivre la verticale jusqu'au segment du graphique. Lire l'autre coordonnée et son unité.

#### Solution

Sur la figure 6, tracer la verticale à 25 °C, à mi-chemin entre 20 °C et 30 °C. Elle coupe le segment qui relie les deux points expérimentaux voisins. Depuis l'intersection, tracer l'horizontale vers l'axe des solubilités. On lit une solubilité massique $s$ d'environ $1{,}5\,\mathrm{g\,L^{-1}}$.

La masse maximale dans un volume $V$ d'eau salée est

$$
m_{\max}=sV
$$

Pour $V=1\,\mathrm{L}$, **la masse maximale dissoute est d'environ 1,5 g de dioxyde de carbone**.

### Q2

> [!INDICATION]
> Lire le graphique de gauche à droite et suivre l'évolution des ordonnées lorsque l'abscisse augmente.

#### Solution

Tous les segments de la figure 6 descendent quand on se déplace vers la droite. La solubilité massique diminue donc avec la température. **Un litre d'eau salée peut dissoudre une masse maximale de dioxyde de carbone d'autant plus faible que sa température est élevée.**

### Q3

> [!INDICATION]
> Garder le volume d'eau fixé et traduire la variation de solubilité en variation de la masse que l'eau peut capter.

#### Solution

Si l'eau de mer se réchauffe, la capacité de dissolution d'un même volume diminue dans les conditions considérées. **Le piégeage devient moins efficace à volume d'eau fixé.** À conditions par ailleurs identiques, il faut davantage d'eau salée pour dissoudre la même masse de dioxyde de carbone.

### Q4

> [!INDICATION]
> Identifier le donneur et l'accepteur de proton. Utiliser l'eau pour équilibrer la demi-équation du couple qui forme l'ion hydrogénocarbonate.

> [!INDICATION]
> Additionner les deux demi-équations et simplifier le proton échangé.

#### Solution

Dans un couple acide-base, l'acide peut céder un proton à une base. Le dioxyde de carbone dissous joue ici le rôle d'acide sous sa forme hydratée. La demi-équation formelle qui fait apparaître l'ion hydrogénocarbonate est

$$
\mathrm{CO_2(aq)+H_2O(l)\rightleftharpoons HCO_3^-(aq)+H^+}
$$

L'eau joue aussi le rôle de base du couple $\mathrm{H_3O^+/H_2O}$.

$$
\mathrm{H_2O(l)+H^+\rightleftharpoons H_3O^+(aq)}
$$

Le proton échangé se simplifie quand on additionne les demi-équations.

$$
\boxed{\mathrm{CO_2(aq)+2\,H_2O(l)\rightleftharpoons HCO_3^-(aq)+H_3O^+(aq)}}
$$

Chaque membre contient un atome de carbone, quatre d'hydrogène et quatre d'oxygène. La charge totale est nulle des deux côtés.

### Q5

> [!INDICATION]
> Dans le quotient à l'équilibre, placer au numérateur les concentrations des espèces dissoutes formées. L'eau, qui est le solvant, ne figure pas dans ce quotient.

#### Solution

Les produits dissous sont les ions $\mathrm{HCO_3^-}$ et $\mathrm{H_3O^+}$. Le réactif dissous est $\mathrm{CO_2(aq)}$. Tous trois ont un coefficient stœchiométrique de 1. Avec les valeurs des concentrations à l'équilibre exprimées en $\mathrm{mol\,L^{-1}}$, la constante de l'équilibre s'écrit

$$
\boxed{K_{\mathrm a}=\frac{[\mathrm{HCO_3^-}]\,[\mathrm{H_3O^+}]}{[\mathrm{CO_2(aq)}]}}
$$

### Q6

> [!INDICATION]
> Remplacer la concentration en hydrogénocarbonate par celle donnée dans l'hypothèse. Isoler ensuite la concentration de dioxyde de carbone dissous.

#### Solution

Le sujet admet $[\mathrm{HCO_3^-}]=[\mathrm{H_3O^+}]$. En posant $C=[\mathrm{CO_2(aq)}]$, le quotient de la Q5 devient

$$
K_{\mathrm a}=\frac{[\mathrm{H_3O^+}]^2}{C}
$$

On multiplie par $C$ et on divise par $K_{\mathrm a}$.

$$
\boxed{C=\frac{[\mathrm{H_3O^+}]^2}{K_{\mathrm a}}}
$$

### Q7

> [!INDICATION]
> Inverser les définitions du pH et du $\mathrm{p}K_{\mathrm a}$ pour retrouver les valeurs à substituer.

> [!INDICATION]
> Mettre au carré la concentration en oxonium. Pour diviser des puissances de 10, soustraire leurs exposants.

#### Solution

La définition du pH donne la concentration en ions oxonium.

$$
[\mathrm{H_3O^+}]=10^{-3{,}5}\,\mathrm{mol\,L^{-1}}
$$

Par définition du $\mathrm{p}K_{\mathrm a}$, on a aussi

$$
K_{\mathrm a}=10^{-6{,}35}
$$

En substituant les valeurs dans la relation obtenue à la Q6, on trouve

$$
C=\frac{(10^{-3{,}5})^2}{10^{-6{,}35}}\,\mathrm{mol\,L^{-1}}
$$

$$
C=10^{-0{,}65}\,\mathrm{mol\,L^{-1}}
$$

Ce résultat vaut environ $0{,}2239\,\mathrm{mol\,L^{-1}}$. À deux chiffres significatifs,

$$
\boxed{C\approx 0{,}22\,\mathrm{mol\,L^{-1}}}
$$

### Q8

> [!INDICATION]
> Avant d'utiliser la masse molaire donnée, exprimer la masse d'une tonne dans l'unité de masse qui figure dans cette donnée.

#### Solution

La masse molaire $M$ représente la masse d'une mole, donc

$$
n=\frac{m}{M}
$$

Une tonne vaut mille kilogrammes, soit un million de grammes. Pour une tonne de dioxyde de carbone, on obtient

$$
n=\frac{1{,}00\times 10^6\,\mathrm{g}}{44{,}0\,\mathrm{g\,mol^{-1}}}
$$

Les grammes se simplifient et le résultat s'exprime en moles.

$$
\boxed{n\approx 2{,}27\times 10^4\,\mathrm{mol}}
$$

### Q9

> [!INDICATION]
> Utiliser la relation entre quantité de matière, concentration et volume de solution. Déterminer l'unité du quotient de deux grandeurs à partir de leurs unités.

#### Solution

La quantité de dioxyde de carbone dissous que contient un volume $V_1$ de solution à concentration $C$ est

$$
n=CV_1
$$

Le volume d'eau salée est assimilé au volume de solution. En isolant $V_1$, on obtient

$$
V_1=\frac{n}{C}
$$

Avec les valeurs arrondies données aux Q7 et Q8, le calcul en litres est

$$
V_1\approx\frac{2{,}27\times 10^4}{0{,}22}\,\mathrm{L}
$$

Le quotient est proche de $1{,}03\times 10^5\,\mathrm{L}$. Comme un mètre cube contient $10^3$ litres, **il faut environ $1{,}0\times 10^2\,\mathrm{m^3}$ d'eau salée par tonne**.

> [!PIEGE]
> La consigne de Q9 fixe la concentration à partir du pH, via la Q7. La solubilité lue à la Q1 se rapporte aux conditions de la figure 6.

### Q10

> [!INDICATION]
> À concentration fixée, quel facteur applique-t-on au volume lorsque la masse de dioxyde de carbone à piéger augmente ?

#### Solution

La quantité de matière est proportionnelle à la masse de dioxyde de carbone et le volume est proportionnel à la quantité de matière. Pour la même concentration, on a donc

$$
V_{5{,}80}=\frac{5{,}80\,\mathrm{t}}{1{,}00\,\mathrm{t}}\,V_1
$$

On reprend le résultat du quotient de la Q9 avant d'arrondir le volume.

$$
V_{5{,}80}\approx 5{,}98\times 10^5\,\mathrm{L}
$$

$$
\boxed{V_{5{,}80}\approx 6{,}0\times 10^2\,\mathrm{m^3}}
$$

Il s'agit d'environ 600 000 L d'eau salée pour piéger la masse de dioxyde de carbone émise en moyenne par une seule personne en 2022. Ce volume par personne montre l'importance des besoins en eau si la méthode est déployée à grande échelle.

## Exercice 3 — Mathématiques (4 points)

Les questions sont indépendantes. Les trois premières utilisent les propriétés du logarithme et de l'exponentielle. La dernière fait intervenir une primitive et une valeur initiale.

### Q1

> [!INDICATION]
> Remplacer $x$ par 0. Quelle est la valeur du logarithme obtenue ?

#### Solution

Le domaine de $f$ est $]-1\,;\,+\infty[$ et contient bien 0. L'argument du logarithme devient 1.

$$
f(0)=3+5\ln(1)
$$

On a $\ln(1)=0$ puisque $\mathrm{e}^0=1$. Ainsi,

$$
\boxed{f(0)=3}
$$

### Q2

> [!INDICATION]
> Transformer la somme de logarithmes en un seul logarithme. Chercher ensuite à écrire son argument comme un carré.

#### Solution

Pour deux réels strictement positifs $a$ et $b$, le logarithme transforme un produit en somme.

$$
\ln(a)+\ln(b)=\ln(ab)
$$

On applique cette propriété à 9 et 4.

$$
\ln(9)+\ln(4)=\ln(9\times 4)
$$

Le produit vaut 36, soit le carré de 6.

$$
\ln(9\times 4)=\ln(6^2)
$$

Puis la règle du logarithme d'une puissance donne

$$
\ln(6^2)=2\ln(6)
$$

On a donc justifié l'égalité **$\ln(9)+\ln(4)=2\ln(6)$**.

### Q3

> [!INDICATION]
> Appliquer la fonction qui permet de retrouver l'exposant. Isoler ensuite $x$ et conserver la valeur exacte.

#### Solution

Les deux membres de $\mathrm{e}^{2x}=3$ sont strictement positifs, donc on peut leur appliquer le logarithme. Comme $\ln(\mathrm{e}^{2x})=2x$ et que le logarithme est strictement croissant, on obtient une équation équivalente.

$$
2x=\ln(3)
$$

La seule solution réelle est

$$
\boxed{x=\frac{\ln(3)}{2}}
$$

### Q4

> [!INDICATION]
> Écrire toutes les primitives de la constante 2, puis déterminer la constante à l'aide de la valeur initiale.

#### Solution

Par définition, la vitesse vérifie $v'(t)=a(t)$. Sur $[0\,;\,10]$, les primitives de l'accélération constante sont

$$
v(t)=2t+b
$$

La valeur $v(0)=5$ impose $b=5$. La vitesse en $\mathrm{m\,s^{-1}}$ au temps $t$ en secondes est donc

$$
\boxed{v(t)=2t+5}
$$

> [!METHODE]
> Pour vérifier une primitive soumise à une condition initiale, dériver l'expression trouvée et évaluer sa valeur à l'instant initial. Ces deux opérations vérifient les deux données de l'énoncé.

## Exercice 4 — Panneau photovoltaïque (6 points)

Le rendement se calcule à partir de deux puissances relatives à une seule cellule. L'une s'obtient avec l'éclairement et la surface, l'autre se lit au sommet de la caractéristique puissance-tension.

### Q1

> [!INDICATION]
> Identifier l'énergie fournie par le Soleil, l'énergie utile obtenue à la sortie et la forme sous laquelle une partie de l'énergie est dissipée.

#### Solution

Sur le DR 2, on indique les formes d'énergie suivantes.

- La flèche entrante à gauche porte **énergie lumineuse du Soleil**, qui arrive sous forme de rayonnement.
- La flèche de sortie à droite, dans le prolongement, porte **énergie électrique utile**.
- La flèche de sortie inférieure porte **énergie thermique dissipée**, transférée vers le milieu extérieur.

### Q2

> [!INDICATION]
> Convertir chaque dimension en mètres avant de multiplier les deux longueurs.

#### Solution

La cellule est un rectangle, donc sa surface est le produit de ses deux dimensions.

$$
S=L\ell
$$

La longueur $365\,\mathrm{mm}$ vaut $0{,}365\,\mathrm{m}$. La largeur $295\,\mathrm{mm}$ vaut $0{,}295\,\mathrm{m}$.

$$
S=0{,}365\times 0{,}295\,\mathrm{m^2}
$$

Le produit vaut $0{,}107675\,\mathrm{m^2}$. Après arrondi, on obtient bien

$$
\boxed{S\approx 0{,}108\,\mathrm{m^2}}
$$

### Q3

> [!INDICATION]
> Traduire $\mathrm{W\,m^{-2}}$ en mots. Quelle opération avec la surface donne alors des watts ?

#### Solution

L'éclairement $E$ représente la puissance reçue par mètre carré. Le flux reçu par la cellule est

$$
\Phi=ES
$$

On utilise la surface d'une cellule de la Q2. Les mètres carrés se simplifient dans le produit.

$$
\Phi\approx 680\,\mathrm{W\,m^{-2}}\times 0{,}108\,\mathrm{m^2}
$$

Le produit numérique vaut 73,44 W avec cette surface arrondie. **Le flux reçu est d'environ 73,4 W.**

### Q4

> [!INDICATION]
> Sur le DR 3, chercher le point le plus haut de la courbe. Pour lire ses coordonnées, reporter ce point sur chacun des deux axes.

#### Solution

Le DR 3 donne la puissance en ordonnée et la tension en abscisse. On marque le sommet de la courbe. Depuis ce point, on trace une horizontale jusqu'à l'axe de la puissance et une verticale jusqu'à l'axe de la tension. On lit respectivement

$$
\boxed{P_{\max}\approx 7{,}0\,\mathrm{W}}
$$

$$
\boxed{U_{\mathrm m}\approx 16\,\mathrm{V}}
$$

> [!PIEGE]
> L'abscisse du sommet est la tension de fonctionnement à puissance maximale. À l'intersection de la courbe avec l'axe horizontal, la puissance vaut zéro.

### Q5

> [!INDICATION]
> Identifier, dans les grandeurs calculées et lues aux questions précédentes, la puissance utile fournie et la puissance reçue.

#### Solution

La puissance utile à ce point de fonctionnement est la puissance électrique maximale $P_{\max}$ délivrée par la cellule. La puissance reçue est le flux énergétique solaire $\Phi$. On applique la définition du rendement.

$$
\boxed{\eta=\frac{P_{\max}}{\Phi}}
$$

Le rendement est sans unité puisque les deux puissances sont exprimées en watts.

### Q6

> [!INDICATION]
> Calculer le quotient des puissances avec le flux avant l'arrondi d'affichage. Convertir ensuite le quotient en pourcentage.

#### Solution

On utilise $P_{\max}\approx 7{,}0\,\mathrm{W}$ d'après le DR 3. Avec la surface arrondie de la Q2, le produit de la Q3 donne $\Phi\approx 73{,}44\,\mathrm{W}$. Il vient

$$
\eta\approx\frac{7{,}0\,\mathrm{W}}{73{,}44\,\mathrm{W}}
$$

Le rapport vaut environ $0{,}0953$, soit $9{,}53\,\%$. On retrouve la valeur demandée.

$$
\boxed{\eta\approx 9{,}5\,\%}
$$

### Q7

> [!INDICATION]
> Comparer le rendement de la cellule aux trois valeurs de référence du tableau. Chercher celle qui en est la plus proche.

#### Solution

Le rendement d'environ 9,5 % est voisin de 10 %. Les rendements de référence de 15 % et 20 % sont plus éloignés. Le tableau associe un rendement voisin de 10 % à la technologie **amorphe**.

### Q8

> [!INDICATION]
> Repérer dans le tableau l'avantage des panneaux amorphes qui répond à une contrainte liée à la forme du voilier.

#### Solution

Les panneaux amorphes **s'intègrent facilement aux surfaces courbées du voilier**. On peut ainsi adapter l'installation à la géométrie disponible à bord. Le tableau indique aussi que ces panneaux sont peu coûteux.

## Bilan

- Une droite obtenue après passage au logarithme relie une cinétique d'ordre 1 à la pente du tracé. Pour un problème de seuil, réinvestir l'inversion de l'exponentielle par le logarithme et ramener les durées à la même unité.
- Dans un problème de stockage, partir de la grandeur demandée. Un volume peut s'obtenir en remontant de la masse à la quantité de matière, puis en utilisant la concentration. La simplification des unités donne un contrôle à chaque étape.
- Pour une condition initiale, écrire d'abord la famille des primitives, puis chercher celle qui prend la bonne valeur à l'instant imposé.
- Pour exploiter une caractéristique expérimentale, justifier la lecture des deux coordonnées par les traits de projection et conserver une précision cohérente avec les graduations dans le calcul de rendement.
