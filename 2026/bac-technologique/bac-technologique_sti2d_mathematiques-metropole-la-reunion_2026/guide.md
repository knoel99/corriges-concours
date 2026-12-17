# Bac technologique STI2D — Physique-chimie et mathématiques — Métropole La Réunion 2026 · Corrigé guidé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | GPT-6.2 Sol | max · standard | non renseignée | — |
| Révision | GPT-6.3 Astra | max · standard | 12/12/2026 | [voir le diff](https://github.com/knoel99/corriges-concours/commit/a45dd62a521731a61b05d9970068f3e7c16cb758#diff-32fae232f24d7bde7056f6b5db1de26ebd82dbe6aca5578b5c94b01a0ee48632) |

## Présentation du sujet

L’épreuve de spécialité de physique-chimie et mathématiques dure trois heures. La calculatrice avec mode examen actif et la calculatrice sans mémoire de type collège sont autorisées. La physique-chimie compte pour 14 points et les mathématiques pour 6.

Le premier exercice part d’un graphique expérimental, puis demande de vérifier une solution d’équation différentielle et de discuter sa validité. Le deuxième utilise des résistances thermiques et des bilans de puissance et d’énergie pour étudier une Tiny House. Le troisième donne trois questions indépendantes sur une intégrale, les variations d’une fonction et l’écriture exponentielle d’un nombre complexe. Le quatrième relie les mesures d’une pile à combustible à la réaction chimique, puis utilise la longueur d’onde d’un signal radio.

Les lectures directes et l’exercice 3 sont accessibles dès un premier passage. Les questions qui combinent plusieurs données, notamment le choix du kit et le bilan de la pile, gagnent à être préparées avec les unités écrites au brouillon. Garder une dizaine de minutes pour vérifier les conversions et les arrondis.

## Exercice 1 — Refroidir une boisson

On compare d’abord des mesures, puis une fonction à ce que l’on attend physiquement. Pour le glaçon traditionnel, chaque étape du changement de température ou d’état possède son propre bilan d’énergie.

### Q1

> [!INDICATION]
> Repérer les courbes des glaçons compatibles avec la consigne de l’élève. Comparer leurs ordonnées à un même instant au début de l’expérience.

#### Solution

Le glaçon traditionnel peut faire baisser fortement la température, mais son eau de fusion dilue la boisson. Parmi les trois autres matériaux, on compare les températures après une même durée. Vers $60\,\mathrm{s}$, on lit environ $16\,{}^\circ\mathrm{C}$ pour l’acier. On lit environ $20\,{}^\circ\mathrm{C}$ pour le plastique et $21\,{}^\circ\mathrm{C}$ pour le granit.

Pendant les premières minutes, la courbe $T_2$ de l’acier donne donc la température la plus basse parmi les glaçons qui évitent la dilution. **Le choix est l’acier inoxydable.**

> [!METHODE]
> Pour comparer la rapidité de refroidissement à partir d’une même température initiale, fixer un temps court sur l’axe horizontal et comparer les baisses de température.

### Q2

> [!INDICATION]
> Rechercher la ligne « Précision » de la notice, puis choisir la plage où se trouve la température initiale. Utiliser la formule de l’énoncé avec la valeur positive lue.

#### Solution

La température de $23{,}0\,{}^\circ\mathrm{C}$ se trouve dans la plage allant de $-30{,}0$ à $120{,}0\,{}^\circ\mathrm{C}$. Pour cette plage, le fabricant indique une précision de $\pm 0{,}2\,{}^\circ\mathrm{C}$. La formule fournie donne

$$
u(T)=\frac{0{,}2}{\sqrt{3}}\,{}^\circ\mathrm{C}
$$

$$
\boxed{u(T)\approx 0{,}12\,{}^\circ\mathrm{C}}
$$

> [!PIEGE]
> La résolution de la notice donne le plus petit pas d’affichage. Pour calculer l’incertitude-type avec la formule fournie, reprendre le nombre de la ligne « Précision ».

### Q3

> [!INDICATION]
> Écrire la mesure sous la forme « valeur mesurée $\pm$ incertitude-type », avec un même rang du dernier chiffre et une unité commune.

#### Solution

La valeur mesurée est donnée au dixième. On arrondit l’incertitude-type calculée en Q2 au dixième de degré pour la présenter au même rang.

$$
\boxed{T_{\mathrm{initiale}}=(23{,}0\pm 0{,}1)\,{}^\circ\mathrm{C}}
$$

### Q4

> [!INDICATION]
> Vérifier séparément l’équation différentielle pour tout $t$ et la condition initiale pour $t=0$.

> [!INDICATION]
> Dériver l’exponentielle avec le coefficient de $t$ dans son exposant. Dans le membre de gauche de $(E)$, regrouper les termes en exponentielle.

#### Solution

La dérivée de $t\mapsto\mathrm{e}^{kt}$ est $t\mapsto k\mathrm{e}^{kt}$. Dans $T_1$, le terme constant a une dérivée nulle. On obtient

$$
T'_1(t)=11{,}5(-0{,}006)\,\mathrm{e}^{-0{,}006t}
$$

$$
T'_1(t)=-0{,}069\,\mathrm{e}^{-0{,}006t}
$$

Le membre de gauche de l’équation devient

$$
T_1'(t)+0{,}006T_1(t)=-0{,}069\,\mathrm{e}^{-0{,}006t}+0{,}006(11{,}5\,\mathrm{e}^{-0{,}006t}+11{,}5)
$$

Les termes en exponentielle s’annulent, car $0{,}006\times 11{,}5=0{,}069$. Il reste bien $0{,}069$. Comme $\mathrm{e}^0=1$, on trouve aussi

$$
T_1(0)=11{,}5+11{,}5
$$

Pour justifier l’unicité, on utilise la forme générale des solutions de $y'+ay=b$, avec $a\ne 0$.

$$
y(t)=C\,\mathrm{e}^{-at}+\frac{b}{a}
$$

Ici, le terme constant vaut $0{,}069/0{,}006$, soit $11{,}5$. En imposant $y(0)=23$, on fixe $C=11{,}5$. **$T_1$ est l’unique solution de $(E)$ qui vérifie la condition initiale.**

### Q5

> [!INDICATION]
> Déterminer vers quoi tend l’exposant $-0{,}006t$, puis utiliser la limite de l’exponentielle correspondante.

#### Solution

Lorsque $t$ tend vers $+\infty$, le produit $-0{,}006t$ tend vers $-\infty$. Comme l’exponentielle tend vers zéro en $-\infty$, on a

$$
\lim_{t\to+\infty}\mathrm{e}^{-0{,}006t}=0
$$

Le terme constant subsiste, ce qui donne

$$
\boxed{\lim_{t\to+\infty}T_1(t)=11{,}5}
$$

### Q6

> [!INDICATION]
> Reprendre l’unité de l’axe des temps et calculer l’image correspondant à trois heures.

> [!INDICATION]
> À long terme, de quelle température une boisson en échange thermique avec une pièce se rapproche-t-elle une fois le glaçon réchauffé ?

#### Solution

La fonction $T_1$ utilise le temps exprimé en secondes. Trois heures représentent $3\times 3\,600\,\mathrm{s}$, soit $10\,800\,\mathrm{s}$. En remplaçant dans la formule, on obtient

$$
T_1(10\,800)=11{,}5\,\mathrm{e}^{-64{,}8}+11{,}5
$$

Le terme exponentiel est négligeable à la précision des mesures.

$$
\boxed{T_1(10\,800)\approx 11{,}5\,{}^\circ\mathrm{C}}
$$

Physiquement, la boisson et le glaçon réutilisable se rapprochent de la température ambiante après leurs échanges avec la pièce. On attend donc une température proche de $23{,}0\,{}^\circ\mathrm{C}$ si l’équilibre est presque atteint à trois heures. La température réelle à cet instant dépend de la vitesse de réchauffement. **La limite de $11{,}5\,{}^\circ\mathrm{C}$ rend le modèle inadapté à une extrapolation de cette durée.**

> [!METHODE]
> Pour tester un modèle sur des durées bien plus longues que celles de l’expérience, comparer la valeur qu’il prévoit à l’équilibre attendu physiquement.

### Q7

> [!INDICATION]
> Repérer l’état physique de l’eau pendant cette première étape. Convertir la masse en kilogrammes pour utiliser la capacité thermique massique de cet état.

#### Solution

Sans changement d’état, l’énergie reçue par une masse $m$ est le produit de $m$, de la capacité thermique massique et de la variation de température $T_{\mathrm{finale}}-T_{\mathrm{initiale}}$. Ici la glace passe de $-18{,}0$ à $0{,}0\,{}^\circ\mathrm{C}$.

$$
Q_1=m_{\text{glaçon}}c_{\mathrm{glace}}(T_s-T_i)
$$

La masse de $34{,}0\,\mathrm g$ vaut $0{,}0340\,\mathrm{kg}$. La différence de température est positive.

$$
Q_1=0{,}0340\times 2{,}06\times[0{,}0-(-18{,}0)]\,\mathrm{kJ}
$$

$$
\boxed{Q_1\approx 1{,}26\,\mathrm{kJ}}
$$

### Q8

> [!INDICATION]
> Chercher dans les données la grandeur qui décrit l’énergie nécessaire pour faire fondre un kilogramme de glace.

#### Solution

L’énergie massique de fusion représente l’énergie nécessaire pour faire fondre un kilogramme de glace à sa température de fusion. La masse du glaçon détermine donc l’énergie reçue à cette étape.

$$
Q_2=m_{\text{glaçon}}L_f(\mathrm{glace})
$$

$$
Q_2=0{,}0340\times 333\,\mathrm{kJ}
$$

$$
\boxed{Q_2\approx 11{,}3\,\mathrm{kJ}}
$$

> [!PIEGE]
> La température reste constante pendant cette étape du modèle. Le changement d’état absorbe tout de même de l’énergie, décrite par l’énergie massique de fusion.

### Q9

> [!INDICATION]
> Reprendre le calcul de Q7 avec les températures de cette dernière étape et la capacité thermique massique de l’état correspondant.

#### Solution

Le glaçon a fondu entièrement. On utilise la même masse et la capacité thermique massique de l’eau liquide. La température passe de $T_s$ à $T_f$.

$$
Q_3=m_{\text{glaçon}}c_{\mathrm{eau}}(T_f-T_s)
$$

$$
Q_3=0{,}0340\times 4{,}18\times(11{,}8-0{,}0)\,\mathrm{kJ}
$$

$$
\boxed{Q_3\approx 1{,}68\,\mathrm{kJ}}
$$

### Q10

> [!INDICATION]
> Classer les trois énergies reçues. Dans le modèle, à quel système cette énergie est-elle prise ?

#### Solution

Le glaçon reçoit l’énergie cédée par la boisson. La fusion absorbe environ $11{,}3\,\mathrm{kJ}$, alors que les deux réchauffements absorbent respectivement environ $1{,}26$ et $1{,}68\,\mathrm{kJ}$. La fusion représente ainsi près de quatre cinquièmes de l’énergie reçue par le glaçon au cours des trois étapes. **La fusion contribue le plus au refroidissement de l’eau.**

## Exercice 2 — Étude d’une Tiny House

**A. Étude de l’isolation d’une Tiny House**

Le modèle décrit quatre couches de matériaux traversées par un flux de chaleur. On passe de la résistance surfacique de chaque couche à la puissance perdue par l’ensemble des murs.

### Q1

> [!INDICATION]
> Penser à la chaleur qui se transmet dans une paroi, à celle qu’emporte de l’air en mouvement et à celle qui arrive du Soleil.

#### Solution

- **Conduction.** L’énergie thermique passe de proche en proche par les interactions microscopiques au sein de la matière. Une paroi solide traversée par de la chaleur en est un exemple.
- **Convection.** Un déplacement de fluide transporte de l’énergie thermique, comme l’air mis en mouvement par un radiateur.
- **Rayonnement.** L’énergie est transportée par des ondes électromagnétiques. Le rayonnement solaire peut ainsi se propager dans le vide.

### Q2

> [!INDICATION]
> Examiner comment la résistance varie quand une couche devient plus épaisse, puis quand le matériau conduit mieux la chaleur.

#### Solution

Pour une couche plane, la résistance thermique surfacique utilisée par le sujet est

$$
\boxed{R=\frac{e}{\lambda}}
$$

L’épaisseur $e$ s’exprime en $\mathrm m$ et la conductivité thermique $\lambda$ en $\mathrm{W}\cdot\mathrm{m}^{-1}\cdot{}^\circ\mathrm{C}^{-1}$. Le quotient s’exprime donc en $\mathrm{m^2}\cdot{}^\circ\mathrm{C}\cdot\mathrm{W}^{-1}$.

**Rappel de cours.** Pour une surface $S$, la résistance associée à la puissance totale traversant une couche vaut

$$
R_{\mathrm{th}}=\frac{e}{\lambda S}
$$

Son unité est le degré Celsius par watt, ou le kelvin par watt. Pour $1{,}0\,\mathrm{m^2}$, les deux formules donnent la même valeur numérique. Le choix de l’unité dépend du flux auquel on rapporte la différence de température.

### Q3

> [!INDICATION]
> Diviser les épaisseurs données en millimètres par $1\,000$ avant d’appliquer la relation de Q2.

#### Solution

On divise l’épaisseur de chaque couche, exprimée en mètres, par sa conductivité. Le tableau donne le quotient avec quelques décimales, puis la valeur à deux chiffres significatifs.

| Couche | Épaisseur en m | Quotient numérique | Résistance arrondie en $\mathrm{m^2}\cdot{}^\circ\mathrm{C}\cdot\mathrm{W}^{-1}$ |
| --- | ---: | --- | ---: |
| Bardage extérieur | $0{,}019$ | $0{,}019/0{,}090\approx 0{,}2111$ | **$0{,}21$** |
| Lame d’air | $0{,}025$ | $0{,}025/0{,}024\approx 1{,}0417$ | **$1{,}0$** |
| Isolant | $0{,}100$ | $0{,}100/0{,}038\approx 2{,}6316$ | **$2{,}6$** |
| Bardage intérieur | $0{,}010$ | $0{,}010/0{,}14\approx 0{,}0714$ | **$0{,}071$** |

### Q4

> [!INDICATION]
> Suivre le trajet de la chaleur de l’intérieur vers l’extérieur. Comment se combinent les résistances des couches traversées successivement ?

#### Solution

Les couches sont en série dans le modèle de conduction. Le même flux les traverse successivement et les écarts de température de chaque couche s’ajoutent.

$$
R_{\mathrm{paroi}}=R_{\mathrm{bardage\ ext}}+R_{\mathrm{air}}+R_{\mathrm{isolant}}+R_{\mathrm{bardage\ int}}
$$

Avec les valeurs arrondies de Q3, la somme numérique est $3{,}881$, d’où le résultat attendu.

$$
\boxed{R_{\mathrm{paroi}}\approx 3{,}9\,\mathrm{m^2}\cdot{}^\circ\mathrm{C}\cdot\mathrm{W}^{-1}}
$$

Si l’on conserve les quotients sans arrondir chaque terme, la somme est d’environ $3{,}956$ dans la même unité. Elle s’arrondit à $4{,}0$ au dixième. L’écart vient de l’arrondi intermédiaire des couches, notamment de l’isolant et de la lame d’air. **On reprend $3{,}9$ pour les questions suivantes**, comme indiqué dans l’énoncé.

### Q5

> [!INDICATION]
> Former l’écart entre la température intérieure et la température extérieure. Appliquer la formule du flux surfacique.

#### Solution

La température est plus élevée à l’intérieur qu’à l’extérieur. Le transfert de chaleur s’effectue vers l’extérieur. À partir de la résistance thermique surfacique de la paroi, on calcule

$$
\varphi=\frac{T_{\mathrm{chaud}}-T_{\mathrm{froid}}}{R_{\mathrm{paroi}}}
$$

$$
\varphi=\frac{20{,}0-0{,}0}{3{,}9}\,\mathrm{W}\cdot\mathrm{m}^{-2}
$$

$$
\boxed{\varphi\approx 5{,}1\,\mathrm{W}\cdot\mathrm{m}^{-2}}
$$

Cette puissance est rapportée à un mètre carré de paroi.

### Q6

> [!INDICATION]
> Calculer l’aire des deux murs longs et des deux murs courts. Quel calcul transforme ensuite des watts par mètre carré en watts ?

#### Solution

Les quatre surfaces utiles sont les rectangles verticaux. Les murs longs ont une aire $Lh$ chacun et les murs courts une aire $\ell h$ chacun.

$$
S_{\mathrm{murs}}=2h(L+\ell)
$$

$$
S_{\mathrm{murs}}=2\times 4{,}0\times(6{,}6+2{,}5)\,\mathrm{m^2}
$$

$$
S_{\mathrm{murs}}=72{,}8\,\mathrm{m^2}
$$

Sous l’hypothèse d’un flux surfacique uniforme sur les murs, on a

$$
\Phi=\varphi S_{\mathrm{murs}}
$$

En gardant la valeur de $\varphi$ avant son arrondi d’affichage, on calcule

$$
\Phi=\frac{20{,}0}{3{,}9}\times 72{,}8\,\mathrm{W}
$$

$$
\boxed{\Phi\approx 3{,}7\times 10^2\,\mathrm{W}}
$$

> [!PIEGE]
> Le calcul porte sur les murs verticaux. Le rectangle de surface $L\ell$ correspond au sol.

### Q7

> [!INDICATION]
> À écart de température donné, dans quel sens faire varier la résistance thermique ? Revenir à la formule qui contient l’épaisseur.

#### Solution

Une résistance surfacique plus grande diminue le flux pour une même différence de température. **En augmentant l’épaisseur de l’isolant**, on augmente sa résistance $e/\lambda$, donc aussi celle de la paroi. Les pertes de chaleur par les murs diminuent.

## Exercice 2 — B. Autonomie électrique de la Tiny House

Les panneaux fournissent la puissance et la batterie stocke l’énergie. La comparaison des kits doit satisfaire les deux contraintes de l’énoncé en même temps.

### Q8

> [!INDICATION]
> Identifier l’énergie reçue par le panneau, l’énergie utile pour alimenter un appareil et la forme sous laquelle une partie de l’énergie est dissipée.

#### Solution

La flèche entrante correspond au rayonnement solaire capté. La flèche sortante horizontale indique l’énergie utile pour le circuit électrique. La flèche oblique représente l’énergie dissipée lorsque le panneau s’échauffe et échange de la chaleur avec son environnement.

~~~text
Rayonnement solaire → [Panneau photovoltaïque] → Énergie électrique
                                        ↘ Énergie thermique dissipée
~~~

### Q9

> [!INDICATION]
> Faire deux bilans séparés, l’un pour le fonctionnement simultané des appareils et l’autre pour leur utilisation sur une journée.

> [!INDICATION]
> Pour chaque ligne du tableau, multiplier la puissance d’un appareil par le nombre d’appareils. Pour l’énergie, multiplier encore par la durée d’utilisation en heures.

> [!INDICATION]
> Comparer les deux besoins aux caractéristiques de chaque kit. Utiliser le prix pour départager les kits qui satisfont les deux contraintes.

#### Solution

Lorsque tous les appareils fonctionnent ensemble, les puissances s’ajoutent. Pour calculer l’énergie journalière, on applique la relation $E=Pt$ à la puissance de chaque groupe d’appareils et à sa durée d’utilisation. On exprime le temps en heures pour obtenir l’énergie en wattheures. Les $45$ minutes des chargeurs valent $0{,}75\,\mathrm h$.

| Appareil | Puissance du groupe en W | Durée journalière en h | Énergie en Wh |
| --- | ---: | ---: | ---: |
| Ampoules LED | $5\times 5$ | $4$ | $100$ |
| Télévision | $100$ | $4$ | $400$ |
| Chargeurs de téléphone | $3\times 40$ | $0{,}75$ | $90$ |
| Ordinateur portable | $75$ | $4$ | $300$ |
| Enceinte connectée | $50$ | $3$ | $150$ |
| Réfrigérateur | $16$ | $24$ | $384$ |

On somme d’abord les puissances.

$$
\boxed{P_{\mathrm{tot}}=386\,\mathrm{W}}
$$

La somme des énergies vaut $1\,424\,\mathrm{Wh}$.

$$
\boxed{E_{\mathrm{jour}}=1{,}424\,\mathrm{kWh}}
$$

| Kit | Panneau d’au moins $386\,\mathrm{W}$ | Batterie d’au moins $1{,}424\,\mathrm{kWh}$ |
| --- | --- | --- |
| 1 | Non, $350\,\mathrm{W}$ | Oui, $1{,}44\,\mathrm{kWh}$ |
| 2 | Oui, $420\,\mathrm{W}$ | Oui, $2{,}05\,\mathrm{kWh}$ |
| 3 | Oui, $700\,\mathrm{W}$ | Oui, $2{,}05\,\mathrm{kWh}$ |
| 4 | Oui, $840\,\mathrm{W}$ | Non, $1{,}14\,\mathrm{kWh}$ |

Les kits 2 et 3 satisfont les deux critères. Le kit 2 coûte 1 037,99 € et le kit 3 coûte 2 336,99 €. **D’après les données de l’énoncé, le kit 2 est donc le plus approprié.**

> [!METHODE]
> La puissance répond à la question de l’usage simultané. L’énergie répond à la question de la durée d’usage. Comparer chaque grandeur à son propre seuil en gardant les décimales qui peuvent départager des valeurs proches.

## Exercice 3 — Mathématiques

Les deux premières questions comportent chacune deux étapes. Pour l’aire, on identifie d’abord les bornes, puis on utilise la primitive. Pour les variations, on établit d’abord la dérivée, puis on étudie son signe. Le nombre complexe se traite indépendamment.

### Q1.1

> [!INDICATION]
> Repérer les deux abscisses qui délimitent la zone hachurée, puis identifier ce qui la borde en haut et en bas.

#### Solution

Les limites verticales sont l’axe des ordonnées et la droite d’abscisse $2$. Le bord inférieur est l’axe des abscisses et le bord supérieur est la courbe $C_f$. L’énoncé admet que $f$ est positive sur $[0\,;\,2]$.

**Rappel de cours.** Lorsque $f$ est continue et positive sur un intervalle $[a\,;\,b]$, l’intégrale de $f$ sur cet intervalle mesure l’aire sous sa courbe, en unités d’aire. Ici,

$$
\boxed{\mathcal{A}=\int_0^2 f(x)\,\mathrm{d}x}
$$

### Q1.2

> [!INDICATION]
> Utiliser la primitive fournie. Écrire les deux valeurs qu’elle prend aux bornes avant de les soustraire.

#### Solution

L’intégrale est égale à la valeur de la primitive à la borne supérieure diminuée de sa valeur à la borne inférieure.

$$
\mathcal{A}=F(2)-F(0)
$$

On calcule

$$
F(2)=-(8\times 2+9)\,\mathrm{e}^{-2}
$$

$$
F(2)=-25\,\mathrm{e}^{-2}
$$

$$
F(0)=-9
$$

Soustraire $F(0)$ revient ici à ajouter $9$. En unités d’aire, le résultat exact est

$$
\boxed{\mathcal{A}=9-25\,\mathrm{e}^{-2}}
$$

La calculatrice donne environ $5{,}6166$, d’où l’arrondi demandé au centième.

$$
\boxed{\mathcal{A}\approx 5{,}62}
$$

### Q2.1

> [!INDICATION]
> Dériver la somme terme à terme. Mettre ensuite le résultat au même dénominateur.

#### Solution

Sur les réels strictement positifs, la dérivée de $\ln x$ est $1/x$. Le terme $2x$ a pour dérivée $2$, le terme constant $1$ a une dérivée nulle et le facteur $4$ devant le logarithme est conservé.

$$
g'(x)=2+\frac{4}{x}
$$

On écrit $2$ sous la forme $2x/x$, ce qui donne, pour tout $x>0$,

$$
\boxed{g'(x)=\frac{2x+4}{x}}
$$

### Q2.2

> [!INDICATION]
> Utiliser l’intervalle de définition pour déterminer séparément les signes du numérateur et du dénominateur de la dérivée.

#### Solution

Pour $x>0$, le dénominateur est strictement positif. Le numérateur est strictement positif lui aussi, car il est la somme de $2x$ et de $4$. Ainsi,

$$
g'(x)>0
$$

Une fonction dérivable dont la dérivée est strictement positive sur un intervalle y est strictement croissante. **La fonction $g$ est donc strictement croissante sur $]0\,;\,+\infty[$.**

### Q3

> [!INDICATION]
> Calculer le module avec les parties réelle et imaginaire de $z$.

> [!INDICATION]
> Diviser ces deux parties par le module. Placer le point de coordonnées obtenues sur le demi-cercle et lire un argument.

#### Solution

Pour un complexe $z=a+\mathrm{i}b$ non nul, le module est $\sqrt{a^2+b^2}$. Ici,

$$
|z|=\sqrt{(-2\sqrt{3})^2+2^2}
$$

$$
|z|=\sqrt{12+4}
$$

$$
|z|=4
$$

La forme trigonométrique a pour partie réelle $|z|\cos\theta$ et pour partie imaginaire $|z|\sin\theta$. Pour un argument $\theta$, on doit donc avoir

$$
\cos\theta=-\frac{\sqrt{3}}{2}
$$

$$
\sin\theta=\frac{1}{2}
$$

Le cosinus négatif et le sinus positif placent le point dans le deuxième quadrant. Le demi-cercle donne l’angle $\theta=5\pi/6$. La forme exponentielle est alors

$$
\boxed{z=4\,\mathrm{e}^{\mathrm{i}5\pi/6}}
$$

> [!METHODE]
> Pour retrouver un argument, commencer par le quadrant donné par les deux signes. Utiliser ensuite les valeurs remarquables du sinus et du cosinus pour choisir l’angle.

## Exercice 4 — Rouler avec une pile à combustible

La demi-équation de l’anode permet de relier le dihydrogène consommé aux électrons échangés. Les données électriques donnent accès à la charge, puis à la quantité de matière. Les deux dernières questions utilisent une autre relation, entre fréquence et longueur d’onde.

### Q1

> [!INDICATION]
> Identifier le symbole au centre de chacun des deux losanges. Associer chaque symbole à un danger indiqué sur une bouteille de gaz.

#### Solution

Le premier pictogramme représente une **flamme** et indique que le dihydrogène est **inflammable**. Le second représente une **bouteille de gaz** et signale que le gaz est **sous pression**.

### Q2

> [!INDICATION]
> Repérer de quel côté de chaque demi-équation figurent les électrons. Déterminer quelle espèce les cède et quelle espèce les capte.

#### Solution

**Rappel de cours.** Un réducteur cède des électrons lors d’une réaction. Un oxydant capte les électrons.

À l’anode, les électrons sont produits par la transformation de $\mathrm{H_2}$, qui est donc **un réducteur**. À la cathode, les électrons figurent parmi les réactifs de la transformation du dioxygène. $\mathrm{O_2}$ est donc **un oxydant**.

### Q3

> [!INDICATION]
> Associer la perte et le gain d’électrons aux noms des deux transformations, puis repérer l’électrode correspondante.

#### Solution

À l’anode, la production d’électrons traduit la perte d’électrons par le dihydrogène. **La demi-équation de l’anode décrit une oxydation.**

À la cathode, le dioxygène gagne des électrons. **La demi-équation de la cathode décrit une réduction.**

### Q4

> [!INDICATION]
> Comparer le nombre d’électrons produits à l’anode et consommés à la cathode. Ajuster les coefficients avant d’additionner les demi-équations.

#### Solution

La cathode consomme quatre électrons par molécule de dioxygène. On multiplie toute la demi-équation de l’anode par deux pour fournir le même nombre d’électrons.

$$
2\,\mathrm{H_2(g)}\longrightarrow 4\,\mathrm{H^+(aq)}+4\,\mathrm{e^-}
$$

En ajoutant cette demi-équation à celle de la cathode, on simplifie les quatre électrons produits et consommés. Les quatre ions hydrogène se simplifient aussi.

$$
\boxed{2\,\mathrm{H_2(g)}+\mathrm{O_2(g)}\longrightarrow 2\,\mathrm{H_2O(l)}}
$$

On retrouve quatre atomes d’hydrogène et deux atomes d’oxygène de chaque côté.

### Q5

> [!INDICATION]
> Lire l’en-tête de la colonne C et la fonction affichée dans la barre de formule pour la cellule C1886.

#### Solution

La colonne C est intitulée « P pile (W) ». Elle contient les puissances instantanées mesurées pour la pile. La formule `=MOYENNE(C2:C1884)` calcule la moyenne arithmétique des mesures de C2 à C1884. La cellule C1 contient le titre et la première mesure est en C2. **La cellule C1886 donne la puissance moyenne mesurée pour la pile, $24{,}04\,\mathrm{W}$.**

### Q6

> [!INDICATION]
> Trouver la ligne qui correspond à la fin de l’essai, en tenant compte du fait que les temps du tableur sont en millisecondes. Lire l’énergie de la pile sur cette ligne.

#### Solution

L’énergie cumulée de la pile est en colonne F, en joules. Elle vaut zéro au début du test. La dernière mesure, à la ligne 1884, correspond à $17\,687\,\mathrm{ms}$, soit $17{,}687\,\mathrm{s}$. La valeur cumulée de F1884 donne donc l’énergie fournie sur toute la durée du test.

$$
\boxed{E_{\mathrm{pile}}=425{,}71\,\mathrm{J}}
$$

### Q7

> [!INDICATION]
> Utiliser la définition de la puissance moyenne en divisant l’énergie fournie par le bon intervalle de temps. Comparer dans la même unité avec la cellule C1886.

#### Solution

La puissance moyenne calculée à partir de l’énergie totale est

$$
P_{\mathrm{moy}}=\frac{E_{\mathrm{pile}}}{\Delta t}
$$

La division de joules par des secondes donne des watts. Avec la durée lue à la dernière ligne du tableur, on calcule

$$
P_{\mathrm{moy}}=\frac{425{,}71}{17{,}687}\,\mathrm{W}
$$

$$
\boxed{P_{\mathrm{moy}}\approx 24{,}07\,\mathrm{W}}
$$

L’écart avec les $24{,}04\,\mathrm{W}$ affichés dans C1886 est d’environ $0{,}03\,\mathrm{W}$. En utilisant la durée arrondie à $17{,}7\,\mathrm{s}$, on trouve environ $24{,}05\,\mathrm{W}$, ce qui conduit à la même conclusion. **Les résultats sont cohérents.** La cellule donne une moyenne arithmétique sur les échantillons, alors que le quotient de l’énergie par la durée donne une moyenne sur le temps.

### Q8

> [!INDICATION]
> Utiliser la relation entre une intensité constante, la charge transférée et la durée en secondes.

#### Solution

L’intensité est la charge qui traverse le circuit par unité de temps. Pour une intensité constante, la charge fournie pendant $\Delta t$ vaut

$$
Q=I\Delta t
$$

Avec $I=2{,}70\,\mathrm A$ et $\Delta t$ voisin de $17{,}7\,\mathrm s$, le produit s’exprime en ampères-secondes, donc en coulombs.

$$
Q\approx 2{,}70\times 17{,}7\,\mathrm{C}
$$

$$
\boxed{Q\approx 47{,}8\,\mathrm{C}}
$$

### Q9

> [!INDICATION]
> Isoler la quantité de matière dans la relation donnée avec la constante de Faraday.

#### Solution

La constante de Faraday donne la charge, en coulombs, correspondant à une mole d’électrons. La quantité de matière d’électrons échangés se déduit de la charge fournie.

$$
n(\mathrm{e^-})=\frac{Q}{F}
$$

$$
n(\mathrm{e^-})\approx\frac{47{,}8}{96\,485}\,\mathrm{mol}
$$

$$
\boxed{n(\mathrm{e^-})\approx 4{,}95\times10^{-4}\,\mathrm{mol}}
$$

### Q10

> [!INDICATION]
> Partir de la demi-équation d’oxydation du dihydrogène. Comparer le coefficient de $\mathrm{H_2}$ avec celui des électrons.

#### Solution

Une mole de dihydrogène consommée à l’anode produit deux moles d’électrons. La quantité de dihydrogène consommée est donc la moitié de la quantité d’électrons échangés.

$$
n(\mathrm{H_2})=\frac{n(\mathrm{e^-})}{2}
$$

$$
n(\mathrm{H_2})\approx\frac{4{,}95\times10^{-4}}{2}\,\mathrm{mol}
$$

$$
\boxed{n(\mathrm{H_2})\approx 2{,}5\times10^{-4}\,\mathrm{mol}}
$$

> [!METHODE]
> Lire le rapport stœchiométrique dans une même demi-équation. Si l’on multiplie toute la demi-équation par deux, les deux coefficients doublent et leur rapport se conserve.

### Q11

> [!INDICATION]
> Partir de la formule de la molécule pour obtenir la masse molaire du dihydrogène. Passer de la quantité de matière à la masse, puis comparer au pas d’affichage de la balance.

#### Solution

Chaque molécule de dihydrogène contient deux atomes d’hydrogène. La masse molaire du dihydrogène est donc

$$
M(\mathrm{H_2})=2M(\mathrm{H})
$$

$$
M(\mathrm{H_2})=2{,}0\,\mathrm{g}\cdot\mathrm{mol}^{-1}
$$

La masse de dihydrogène consommée est

$$
m_{\text{consommée}}=n(\mathrm{H_2})M(\mathrm{H_2})
$$

$$
m_{\text{consommée}}\approx 2{,}5\times10^{-4}\times 2{,}0\,\mathrm{g}
$$

$$
\boxed{m_{\text{consommée}}\approx 0{,}00050\,\mathrm{g}}
$$

La dernière décimale sur l’écran représente $0{,}01\,\mathrm{g}$, soit $10\,\mathrm{mg}$. La disparition d’environ $0{,}50\,\mathrm{mg}$ de gaz représente un vingtième de ce pas d’affichage. **Une variation aussi petite peut laisser le même affichage, ici $93{,}20\,\mathrm{g}$ avant et après le test.**

### Q12

> [!INDICATION]
> Partir de la relation qui relie célérité, fréquence et longueur d’onde. Isoler la longueur d’onde.

#### Solution

En une période, l’onde parcourt une longueur d’onde. La durée d’une période vaut $1/f$ et la célérité est donnée en mètres par seconde, donc

$$
\lambda=\frac{c}{f}
$$

$$
\lambda\approx\frac{3{,}00\times10^8}{2{,}60\times10^9}\,\mathrm{m}
$$

$$
\boxed{\lambda\approx 0{,}115\,\mathrm{m}}
$$

Cette longueur d’onde est d’environ $11{,}5\,\mathrm{cm}$.

### Q13

> [!INDICATION]
> Lire la longueur de l’antenne du pied à la pointe sur la règle de la photo. Convertir la longueur d’onde dans la même unité et comparer ses sous-multiples à la lecture.

#### Solution

La photo donne une longueur d’environ $6\,\mathrm{cm}$. La longueur d’onde complète est d’environ $11{,}5\,\mathrm{cm}$ et son quart d’environ $2{,}9\,\mathrm{cm}$. Sa moitié vaut

$$
\frac{\lambda}{2}\approx 5{,}8\,\mathrm{cm}
$$

La mesure sur la photo correspond approximativement à cette demi-longueur d’onde. **L’antenne est de type demi-onde.**

## Bilan

- Pour une équation différentielle avec condition initiale, vérifier l’équation puis la valeur initiale. Dans un problème expérimental, comparer la limite du modèle à la température d’équilibre attendue.
- Pour un bilan thermique, repérer les changements d’état avant de choisir la formule. Pour une paroi, additionner les résistances des couches successives et multiplier le flux surfacique par l’aire des murs pour obtenir la puissance totale.
- Pour un bilan électrique, prévoir la puissance demandée à un instant et l’énergie consommée sur la durée d’usage. Pour une pile, partir de la charge et de la constante de Faraday, puis utiliser les coefficients de la demi-équation pour retrouver la quantité de combustible consommée.
- Pour les questions de mathématiques, revoir l’aire sous une courbe positive, le lien entre le signe de la dérivée et la monotonie, ainsi que la lecture d’un argument à partir du sinus et du cosinus.
