# Bac général Terminale — Physique-chimie (spécialité) — jour 2 2024 · Corrigé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | GPT-6.2 Sol | max · standard | non renseignée | — |
| Révision | GPT-6.3 Astra | ultra · standard | 15/12/2026 | [voir le diff](https://github.com/knoel99/corriges-concours/commit/daacd2e9afd65fe9747559e2766e4894b13625e6#diff-b282afad958be21bb6330dd1b0dfe0b69837ed80a3f76df969d6a3a7e108887c) |

## Présentation du sujet

L’épreuve du 20 juin 2024 dure 3 h 30. La calculatrice en mode examen ou sans mémoire est autorisée. L’annexe de la page 11 est à rendre avec la copie.

Les trois exercices portent sur la mécanique et l’acoustique d’un match de basket-ball (11 points), la synthèse du cinnamate de méthyle (4 points) et la décharge d’une batterie lithium-soufre (5 points).

## Exercice 1 — Autour du basket-ball (11 points)

### 1. Étude d’une trajectoire idéale

**Première modélisation**

### Q1

#### Solution

Dans le référentiel terrestre supposé galiléen, le ballon lancé est soumis à son seul poids $m\vec g$. La deuxième loi de Newton donne

$$
m\vec a=m\vec g
$$

Dans le repère de la figure 1, l’axe $Oy$ est orienté vers le haut. Les coordonnées de l’accélération sont donc

$$
\boxed{\vec a(t)=\begin{pmatrix}0\\-g\end{pmatrix}}
$$

### Q2

#### Solution

On intègre les composantes de l’accélération en utilisant les projections de la vitesse initiale, $v_x(0)=v_0\cos\alpha$ et $v_y(0)=v_0\sin\alpha$.

$$
\boxed{\vec v(t)=\begin{pmatrix}v_0\cos\alpha\\v_0\sin\alpha-gt\end{pmatrix}}
$$

### Q3

#### Solution

On intègre les composantes de la vitesse avec $x(0)=0$ et $y(0)=H_m$, lus sur la figure 1.

$$
\boxed{\overrightarrow{OM}(t)=\begin{pmatrix}v_0t\cos\alpha\\H_m+v_0t\sin\alpha-\dfrac12gt^2\end{pmatrix}}
$$

### Q4

#### Solution

Pour le lancer considéré, $v_0\cos\alpha$ est non nul. L’équation horaire en $x$ donne

$$
t=\frac{x}{v_0\cos\alpha}
$$

On substitue cette expression dans l’équation horaire en $y$.

$$
\boxed{y(x)=-\frac{g}{2v_0^2\cos^2\alpha}x^2+x\tan\alpha+H_m}
$$

### Q5

#### Solution

Le centre du ballon passe par $C(L,H_a)$ si $y(L)=H_a$. L’équation de la trajectoire donne alors

$$
L\tan\alpha+H_m-H_a=\frac{gL^2}{2v_{0c}^2\cos^2\alpha}
$$

Lorsque $L\tan\alpha+H_m-H_a$ est strictement positif, on obtient la vitesse recherchée en prenant la racine positive.

$$
\boxed{v_{0c}=\sqrt{\frac{gL^2}{2\cos^2\alpha\left(L\tan\alpha+H_m-H_a\right)}}}
$$

### Q6

#### Solution

Pour le lancer-franc, on applique la formule de Q5 avec $L=4{,}6\,\mathrm m$ et $\alpha=49{,}5^\circ$.

$$
v_{0c}=\sqrt{\frac{9{,}8\times 4{,}6^2}{2\cos^2(49{,}5^\circ)\left(4{,}6\tan(49{,}5^\circ)+2{,}30-3{,}05\right)}}
$$

$$
\boxed{v_{0c}\simeq 7{,}3\,\mathrm{m\,s^{-1}}}
$$

### Q7

#### Solution

Sur l’agrandissement de la figure 2-b, on repère le point le plus bas de la courbe. L’abscisse donne **un angle d’environ $55^\circ$** et l’ordonnée **une vitesse d’environ $5{,}32\,\mathrm{m\,s^{-1}}$**.

À $2\,\mathrm m$, l’angle optimal est donc plus grand qu’au lancer-franc (environ $49{,}5^\circ$) et la vitesse nécessaire plus faible ($7{,}3\,\mathrm{m\,s^{-1}}$ au lancer-franc). Le même dénivelé doit être franchi sur une distance horizontale plus courte.

### Q8

#### Solution

On réécrit le facteur qui figure au dénominateur sous la racine dans l’expression de $v_{0c}$.

$$
\cos^2\alpha\left(L\tan\alpha+H_m-H_a\right)=L\sin\alpha\cos\alpha+\left(H_m-H_a\right)\cos^2\alpha
$$

Ce facteur positif tend vers zéro quand $\alpha$ approche $90^\circ$ par valeurs inférieures, alors que le numérateur $gL^2$ reste positif. **La vitesse tend vers $+\infty$ et la droite d’équation $\alpha=90^\circ$ est une asymptote verticale.**

### Deuxième modélisation

### Q9

#### Solution

Le test à insérer après le `if` de la ligne 82 est

`max(y) < Ha`

`max(y)` est l’altitude maximale échantillonnée du centre du ballon. Lorsque le test est vrai, chacun des points échantillonnés est strictement en dessous du niveau de l’arceau.

### Q10

#### Solution

Dans le plan du tir, le bord avant de l’arceau est le point $B$ de coordonnées $(L-R_a,H_a)$. La fonction `d_bord` calcule la distance du centre du ballon à ce point.

$$
d_{\mathrm{bord}}(x,y)=\sqrt{(L-R_a-x)^2+(H_a-y)^2}
$$

La ligne 89 initialise `test` à `False`. Les lignes 90 à 92 examinent tous les points calculés. **Dès que l’un d’eux se trouve à une distance du bord strictement inférieure à $R_b$, `test` passe à `True`.** Le bord empiète alors sur le ballon modélisé, et la condition 2 échoue.

### Q11

#### Solution

La plage conseillée, de $47^\circ$ à $55^\circ$, est entièrement au-dessus de la limite simulée de $45^\circ$. **Le conseil est cohérent avec le modèle du tir parfait.** L’angle de $45^\circ$ est un seuil géométrique obtenu pour les conditions de ce lancer-franc.

### 2. Étude du dribble et du rebond du ballon

### Q12

#### Solution

| Courbe | Énergie | Justification |
| --- | --- | --- |
| **1** | **Mécanique** | Elle est la somme des deux autres et reste presque constante pendant chacune des phases de vol. |
| **2** | **Potentielle de pesanteur** | Elle suit la hauteur du ballon, qui diminue pendant la chute puis augmente après le rebond. |
| **3** | **Cinétique** | Elle part de zéro, puisque le ballon est lâché sans vitesse, et augmente pendant la chute avant le rebond. |

### Q13

#### Solution

Sur la courbe 1, l’énergie mécanique vaut environ $6{,}1\,\mathrm J$ sur le palier avant le rebond et $3{,}6\,\mathrm J$ sur celui qui suit. L’énergie perdue est

$$
E_{\mathrm{perdue}}=E_{\text{m, avant}}-E_{\text{m, après}}
$$

$$
\boxed{E_{\mathrm{perdue}}\simeq 2{,}5\,\mathrm J}
$$

### Q14

#### Solution

L’énergie mécanique est quasiment constante pendant la chute et pendant la remontée, hors de la phase du rebond. Le travail des frottements est donc négligeable à la précision des mesures. **On peut négliger les frottements de l’air hors du rebond dans cette étude.**

### Q15

#### Solution

Pour atteindre tout juste la hauteur de départ après le rebond, le ballon doit avoir une vitesse nulle à cette hauteur. Ses énergies potentielles de départ et d’arrivée sont égales. L’énergie cinétique initiale doit donc compenser exactement l’énergie perdue au rebond.

$$
\frac12 mv_{\min}^2=E_{\mathrm{perdue}}
$$

$$
v_{\min}=\sqrt{\frac{2E_{\mathrm{perdue}}}{m}}
$$

Avec $m=0{,}600\,\mathrm{kg}$ et $E_{\mathrm{perdue}}\simeq 2{,}5\,\mathrm J$, on obtient

$$
\boxed{v_{\min}\simeq 2{,}9\,\mathrm{m\,s^{-1}}}
$$

La vitesse initiale est dirigée vers le bas.

### 3. Entendre l’arbitre lors d’un match

### Q16

#### Solution

Pour que le joueur le plus éloigné distingue le sifflet du bruit ambiant de $80\,\mathrm{dB}$, le niveau $L_1$ du sifflet à $d_1$ doit atteindre au moins $83\,\mathrm{dB}$. En notant $L_2$ le niveau du même sifflet à $d_2$, le modèle de la source ponctuelle donne

$$
\frac{I_2}{I_1}=\left(\frac{d_1}{d_2}\right)^2
$$

$$
L_2-L_1=10\log\!\left(\frac{I_2}{I_1}\right)
$$

À $1{,}0\,\mathrm m$ au lieu de $20\,\mathrm m$, l’intensité est multipliée par 400 et le niveau augmente d’environ $26\,\mathrm{dB}$. Le remplaçant reçoit donc un niveau d’au moins $109\,\mathrm{dB}$ dans ce modèle. La figure 5 donne un seuil de danger de $90\,\mathrm{dB}$. **Le remplaçant doit porter des protections auditives.**

## Exercice 2 — Un champignon parfumé (4 points)

### 1. Étude des réactifs de la synthèse du cinnamate de méthyle

### Q1

#### Solution

L’acide cinnamique appartient à la **famille des acides carboxyliques**. Le nom systématique « acide 3-phénylprop-2-énoïque » indique la présence du groupe carboxyle $\mathrm{-COOH}$.

### Q2

#### Solution

**Le composé A** porte le groupe carboxyle. Sa chaîne présente une double liaison entre les carbones 2 et 3 et un groupe phényle sur le carbone 3, en numérotant à partir du carbone du carboxyle.

### 2. Synthèse du cinnamate de méthyle à partir du chlorure de cinnamoyle

### Q3

#### Solution

Il s’agit d’une **substitution**. Le groupe $\mathrm{-OCH_3}$ prend la place de l’atome de chlore sur le carbone du groupe carbonyle.

### Q4

#### Solution

Le dichlorométhane est signalé comme nocif ou irritant et dangereux pour la santé. On porte **blouse, lunettes et gants adaptés aux produits manipulés**, et on travaille **sous hotte** pour limiter l’exposition aux vapeurs de solvant et au chlorure d’hydrogène. La présence de méthanol inflammable impose un chauffage électrique à reflux, dans un montage ouvert à l’atmosphère.

On laisse refroidir avant le lavage. Le dégagement de dioxyde de carbone impose d’éventer régulièrement l’ampoule à décanter, sous la hotte et en l’orientant à l’écart des personnes.

### Q5

#### Solution

**Le dichlorométhane dissout les deux réactifs**, ce qui permet de les faire réagir dans une même phase. Le chlorure de cinnamoyle est peu soluble dans l’eau et le méthanol est insoluble dans l’éther de pétrole.

### Q6

#### Solution

L’ion hydrogénocarbonate capte un proton apporté par l’ion oxonium. L’équation est

$$
\boxed{\mathrm{H_3O^+(aq)}+\mathrm{HCO_3^-(aq)}\longrightarrow\mathrm{CO_2(aq)}+2\,\mathrm{H_2O(l)}}
$$

Le dioxyde de carbone formé passe en phase gazeuse. **Les bulles de $\mathrm{CO_2}$ expliquent l’effervescence.**

### Q7

#### Solution

Les quantités initiales de chlorure de cinnamoyle et de méthanol sont

$$
n_{\mathrm{chlorure}}=\frac{m_{\mathrm{chlorure}}}{M_{\mathrm{chlorure}}}
$$

$$
n_{\mathrm{chlorure}}=\frac{8{,}3\,\mathrm g}{166{,}6\,\mathrm{g\,mol^{-1}}}
$$

$$
n_{\mathrm{chlorure}}\simeq 5{,}0\times10^{-2}\,\mathrm{mol}
$$

$$
n_{\text{méthanol}}=\frac{\rho V_{\text{méthanol}}}{M_{\text{méthanol}}}
$$

$$
n_{\text{méthanol}}\simeq 9{,}9\times10^{-2}\,\mathrm{mol}
$$

Les deux réactifs sont consommés dans les mêmes proportions. Le chlorure de cinnamoyle est limitant et produit autant de moles de $\mathrm{HCl}$, donc autant de moles de $\mathrm{H_3O^+}$ après réaction avec l’eau. D’après Q6, il faut une mole d’ions hydrogénocarbonate par mole d’ions oxonium.

$$
V_{\min}=\frac{n_{\mathrm{chlorure}}}{c}
$$

Avec $c=0{,}50\,\mathrm{mol\,L^{-1}}$, on obtient

$$
\boxed{V_{\min}\simeq 0{,}10\,\mathrm L}
$$

### Q8

#### Solution

La quantité théorique de cinnamate de méthyle est celle du réactif limitant, les coefficients stœchiométriques étant égaux à un.

$$
m_{\mathrm{th}}=n_{\mathrm{chlorure}}M_{\mathrm{cinnamate}}
$$

$$
m_{\mathrm{th}}\simeq 8{,}1\,\mathrm g
$$

Le rendement calculé avec une masse de produit pur de $6{,}2\,\mathrm g$ vaut

$$
\eta=\frac{m_{\mathrm{produit}}}{m_{\mathrm{th}}}
$$

$$
\boxed{\eta\simeq 77\,\%}
$$

Ce rendement dépasse les $40\,\%$ de la synthèse à partir de l’acide cinnamique. Des pertes lors de l’isolement peuvent expliquer l’écart au rendement théorique de $100\,\%$.

## Exercice 3 — Batterie Lithium - Soufre (5 points)

### 1. Le lithium

### Q1

#### Solution

Le lithium métallique cède un électron lorsqu’il forme un ion lithium.

$$
\mathrm{Li(s)}\longrightarrow\mathrm{Li^+(aq)}+\mathrm{e^-}
$$

**Le lithium s’oxyde et joue donc le rôle de réducteur.**

### Q2

#### Solution

D’après l’équation de réaction, deux moles de lithium consommées donnent une mole de dihydrogène. Le volume de gaz est donc

$$
V(\mathrm{H_2})=\frac{m}{2M(\mathrm{Li})}V_m
$$

Avec les données du sujet, le calcul donne environ $0{,}88\,\mathrm L$, soit **$0{,}9\,\mathrm L$ à la précision de la masse de lithium**. L’électrolyte anhydre évite la réaction du lithium métallique avec l’eau, qui consommerait du lithium et libérerait du dihydrogène inflammable ainsi que de la chaleur.

### 2. La batterie lithium – soufre

### Q3

#### Solution

À l’anode négative de lithium, une oxydation libère des électrons.

$$
\boxed{\mathrm{Li(s)}\longrightarrow\mathrm{Li^+}+\mathrm{e^-}}
$$

À la cathode positive de soufre, une réduction consomme les électrons.

$$
\boxed{\mathrm{S(s)}+2\,\mathrm{e^-}\longrightarrow\mathrm{S^{2-}}}
$$

### Q4

#### Solution

Sur l’annexe, le soufre est à gauche au pôle positif et le lithium est à droite au pôle négatif. Les flèches à tracer sont les suivantes.

| Grandeur | Sens de la flèche |
| --- | --- |
| Courant conventionnel dans les fils | **Soufre (+) → téléphone → lithium (−)** |
| Électrons dans les fils | **Lithium (−) → téléphone → soufre (+)** |
| Ions $\mathrm{Li^+}$ dans l’électrolyte | **Du lithium (−) vers le côté soufre (+)** |
| Ions $\mathrm{S^{2-}}$ dans l’électrolyte | **Du soufre (+) vers le côté lithium (−)** |

### Q5

#### Solution

Les ions formés précipitent sous la forme de sulfure de lithium.

$$
2\,\mathrm{Li^+}+\mathrm{S^{2-}}\longrightarrow\mathrm{Li_2S(s)}
$$

On double la demi-équation d’oxydation du lithium pour échanger deux électrons, puis on additionne les deux demi-équations et la précipitation. Le bilan est

$$
\boxed{2\,\mathrm{Li(s)}+\mathrm{S(s)}\longrightarrow\mathrm{Li_2S(s)}}
$$

### Q6

#### Solution

Pour un courant constant, la durée est donnée par

$$
\Delta t=\frac QI
$$

Avec $Q=3\,500\,\mathrm{mAh}$ et $I=550\,\mathrm{mA}$, on obtient

$$
\Delta t=\frac{3\,500\,\mathrm{mAh}}{550\,\mathrm{mA}}
$$

$$
\boxed{\Delta t\simeq 6{,}4\,\mathrm h}
$$

### Q7

#### Solution

La capacité et la capacité massique donnent la masse de matière active.

$$
m_{\mathrm{active}}=\frac{Q}{Q_{\mathrm{massique}}}
$$

$$
m_{\mathrm{active}}=\frac{3\,500\,\mathrm{mAh}}{300\,\mathrm{mAh\,g^{-1}}}
$$

$$
\boxed{m_{\mathrm{active}}\simeq 12\,\mathrm g}
$$

À courant constant, la durée ramenée à un gramme se déduit de la capacité massique.

$$
\frac{\Delta t}{m_{\mathrm{active}}}=\frac{Q_{\mathrm{massique}}}{I}
$$

Avec $300\,\mathrm{mAh\,g^{-1}}$ et $550\,\mathrm{mA}$, on obtient **environ $0{,}55\,\mathrm{h\,g^{-1}}$, soit 33 min par gramme de matière active**.

### Q8

#### Solution

Une mole de soufre actif échange deux moles d’électrons. La charge transférée par mole de soufre vaut donc $2F$ en $\mathrm{C\,mol^{-1}}$. On la divise par la masse molaire $M(\mathrm S)$ en $\mathrm{g\,mol^{-1}}$ pour obtenir la capacité massique.

$$
Q_{\mathrm{massique,S}}=\frac{2F}{M(\mathrm S)}
$$

$$
Q_{\mathrm{massique,S}}\simeq 6{,}01\times 10^3\,\mathrm{C\,g^{-1}}
$$

On divise la valeur numérique en coulombs par $3{,}6$ pour l’exprimer en milliampères-heures.

$$
\boxed{Q_{\mathrm{massique,S}}\simeq 1{,}67\times 10^3\,\mathrm{mAh\,g^{-1}}}
$$

$$
\frac{\Delta t_{\mathrm{Li-S}}}{m_{\mathrm S}}=\frac{Q_{\mathrm{massique,S}}}{I}
$$

Avec $I=550\,\mathrm{mA}$, on obtient **environ $3{,}0\,\mathrm h$ par gramme de soufre actif**. C’est environ 5,6 fois la durée obtenue par gramme de matière active lithium-ion. L’autonomie d’une batterie complète dépend de sa capacité totale au courant considéré.

## Bilan

- Au lancer-franc, l’angle qui minimise la vitesse initiale est voisin de $49{,}5^\circ$. Cette vitesse vaut environ $7{,}3\,\mathrm{m\,s^{-1}}$. L’angle minimal du tir parfait est voisin de $45^\circ$ dans la seconde modélisation.
- Le rebond dissipe environ $2{,}5\,\mathrm J$. Pour rester audible à $20\,\mathrm m$, le sifflet atteint au moins $109\,\mathrm{dB}$ à $1\,\mathrm m$ dans le modèle.
- Le méthanol est en excès. La synthèse conduit à un rendement d’environ $77\,\%$ et le lavage exige au moins $0{,}10\,\mathrm L$ de solution dans les conditions de Q7.
- La décharge mobilise deux électrons par atome de soufre. La capacité théorique est d’environ $1{,}67\times10^3\,\mathrm{mAh\,g^{-1}}$ de soufre actif.
