# Centrale-Supélec PC — Physique 1 2024 · Corrigé guidé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | GPT-6.2 Astra | max · vitesse non renseignée | non renseignée | — |
| Révision | GPT-6.2 Sol | ultra · standard | 15/12/2026 | [voir le diff](https://github.com/knoel99/corriges-concours/commit/6f7cf3c83c2f32a108a1402f94748bd7136671f6#diff-99d4f4c17e610a315747487f309136f8a632cca7448d6827cea4f2d333e1ab4f) |

## Présentation du sujet

Comment un océan dont la surface et le fond ne diffèrent que d'une vingtaine de degrés peut-il alimenter un moteur ? Pourquoi des vagues nées au large finissent-elles par présenter des crêtes presque parallèles à la plage ? Ces questions structurent les deux parties indépendantes de l'épreuve (4 heures, calculatrice autorisée).

- **A, Q1 à Q27.** Après la borne de Carnot et l'hydrostatique, il faut construire une table d'états du R717. Les calculs de puissance qui suivent sont courts si l'on a distingué les deux circuits, réel et virtuel, et porté les débits sur les branches.
- **B, Q28 à Q52.** La principale difficulté est de linéariser **autour du bon écoulement de base**, différent dans l'air et dans l'eau. La relation V.1 sert deux fois : d'abord comme équation de stabilité, ensuite comme relation de dispersion. La fin mobilise la réfraction et une intégration numérique du premier ordre.

Une organisation possible est de réserver environ 1 h 45 à A, 2 h à B et le reste aux vérifications. Q1–Q5, Q15–Q16, les conditions au fond et à l'infini, puis Q45–Q51 sont accessibles sans avoir résolu les questions les plus techniques. Une lecture de diagramme incertaine n'empêche pas de poursuivre : conserver les $h_i$ dans les expressions littérales.

Les documents réponses figurent sur un feuillet distinct. Pour construire le cycle de l'ammoniac, placer d'abord les états de saturation, puis suivre les courbes qui correspondent aux grandeurs conservées.

## Partie A — L’énergie thermique des mers

On passe d'un modèle de moteur entre deux thermostats à un bilan composant par composant. La convention « positif si reçu par le fluide étudié » sera la même dans les deux modèles.

## I — Généralités

### Q1
> [!INDICATION]
> Choisir le système avant de dessiner les flèches. Que doit-il fournir pour mériter le nom de moteur ?

#### Solution

Prenons **le fluide de travail** comme système. La source chaude lui fournit de la chaleur. Une partie est convertie en travail fourni à l'extérieur ; le reste est rejeté à la source froide.

```text
Source chaude ───> [fluide décrivant un cycle] ───> Source froide
                         |
                         └──────────> Travail vers l'extérieur
```

Le sens physique des flèches donne $Q_c>0$, $Q_f<0$, $W<0$ en convention reçue. Comme l'énergie interne est une fonction d'état, sa variation sur un tour est nulle :

$$\boxed{Q_c+Q_f+W=0}.$$

> [!PIEGE]
> Le travail *produit* est positif en valeur disponible pour l'utilisateur. C'est donc $-W$, et non $W$, avec la convention choisie.

### Q2
> [!INDICATION]
> Combiner le bilan énergétique avec le bilan d'entropie d'un cycle réversible. Vérifier l'échelle des températures dans ce second bilan.

#### Solution

Le rendement est le rapport du travail produit à la chaleur prise à la source chaude. Q1 donne $\eta=1+Q_f/Q_c$. Pour le moteur réversible, il n'y a pas de création d'entropie ; le fluide revenant à son état initial, la somme algébrique des entropies reçues est nulle :

$$\frac{Q_c}{T_c}+\frac{Q_f}{T_f}=0.$$

Le rendement maximal s'écrit donc

$$\boxed{\eta_{\rm C}=1-\frac{T_f}{T_c}=\frac{T_c-T_f}{T_c}}.$$

L'écart thermique est de $21\ \mathrm K$ et la température chaude de $299{,}15\ \mathrm K$ : **$\eta_{\rm C}\simeq0{,}070$**. Sur 100 unités de chaleur prélevées, au mieux 7 sont converties en travail, contre plusieurs dizaines pour un moteur thermique usuel. C'est le rapport de l'écart à la température **absolue** qui est petit.

### Q3
> [!INDICATION]
> Traduire le critère économique en une température maximale admissible pour la prise profonde, avant de chercher une abscisse.

#### Solution

Appelons $T_s=T(0)$ la température effective en surface et $d$ la profondeur. La condition de l'IFREMER s'écrit

$$T_s-T(d)\ge20\ \mathrm K.$$

La figure 1 donne $T_s\simeq26\,^\circ\mathrm C$. On trace donc l'horizontale à $6\,^\circ\mathrm C$, puis on projette son intersection avec le profil sur l'axe des profondeurs. On lit une **profondeur minimale d'environ $900\ \mathrm m$**.

### Q4
> [!INDICATION]
> La pression demandée est-elle la pression due à la seule colonne d'eau, ou la pression totale au point de prélèvement ?

#### Solution

Dans une colonne au repos, l'eau supporte le poids des couches sus-jacentes. L'axe $d$ étant descendant, l'équation hydrostatique s'écrit $\mathrm dP/\mathrm dd=+\rho_1 g$. On néglige la variation de masse volumique avec la pression, la salinité et la température, ainsi que la variation de $g$. À la surface libre, $P=P^0$.

$$\boxed{P(d)=P^0+\rho_1 g d}.$$

Avec les données, le gradient est $9{,}8\times10^3\ \mathrm{Pa\,m^{-1}}$, soit une augmentation d'environ $1\ \mathrm{bar}$ tous les $10\ \mathrm m$. À la profondeur lue en Q3, l'eau ajoute environ $88\ \mathrm{bar}$ à la pression atmosphérique. La **pression absolue** est donc **$P\simeq89\ \mathrm{bar}$**.

### Q5
> [!INDICATION]
> Séparer la disponibilité de la ressource, l'énergie nette vendable et les contraintes d'installation.

#### Solution

Dans les régions adaptées, la stratification thermique marine constitue une ressource renouvelable, présente de jour comme de nuit. La centrale peut fonctionner sans brûler de combustible sur place.

En revanche, le plafond de Carnot est déjà très bas : pour une puissance électrique donnée, il faut échanger beaucoup de chaleur, donc prévoir de grands débits et de grandes surfaces d'échange. Le pompage consomme une part du travail produit. S'y ajoutent le coût d'une conduite profonde, la corrosion, l'encrassement et les effets des prises et rejets sur le milieu marin. **Disponibilité régulière ne signifie donc pas rentabilité sur n'importe quel littoral.**

## II — Centrale ETM en cycle fermé

Le prototype contient un étranglement et un mélangeur, pas une turbine récupérant du travail. La sortie du mélangeur est néanmoins réglée pour reproduire **l'état** de sortie d'une turbine idéale. On note $P_H=9\ \mathrm{bar}$ et $P_B=6\ \mathrm{bar}$ les deux pressions de fonctionnement. Les indices $\ell$ et $v$ désignent le liquide et la vapeur saturés.

### Q6
> [!INDICATION]
> Parcourir mentalement une isobare sous-critique depuis le liquide froid jusqu'à la vapeur. À quel endroit apparaît la première bulle ? À quel endroit disparaît la dernière goutte ?

#### Solution

La première bulle apparaît sur la branche de **liquide juste saturant**, dite courbe d'ébullition. La dernière goutte disparaît sur la branche de **vapeur juste saturante**, dite courbe de rosée. Ces branches sont respectivement à gauche et à droite sur les deux diagrammes demandés.

- À gauche de la cloche, du côté des liquides : liquide monophasé sous-refroidi.
- Sous la cloche : mélange liquide-vapeur à l'équilibre. À pression fixée, les deux phases ont une même température de saturation.
- À droite, du côté des vapeurs : vapeur monophasée surchauffée.

Les deux branches se rejoignent au **point critique**, au sommet de la cloche sur les DR1 et DR2. Lorsqu'on s'en approche le long de la saturation, l'écart des volumes massiques et l'enthalpie de vaporisation tendent vers zéro. On ne distingue plus liquide et vapeur au point critique. Repères de l'ammoniac : **environ $132\,^\circ\mathrm C$ et $113\ \mathrm{bar}$**. À pression et température supérieures à ces deux valeurs, le fluide est monophasé et supercritique.

### Q7
> [!INDICATION]
> Repérer le domaine dans lequel une isobare est également une isotherme. Utiliser le diagramme où la température se lit directement sur un axe.

#### Solution

Le corps pur en équilibre liquide-vapeur ne possède qu'une seule température de vaporisation pour une pression donnée. Dans $(T,s)$, on suit l'isobare 9 bar jusqu'à sa traversée horizontale de la cloche et on lit la température. On recommence à 6 bar. Dans $(P,h)$, on identifierait l'isotherme à partir de la traversée de la cloche par l'isobare.

À la précision du diagramme, on obtient **$T_{\mathrm{vap,HP}}=T_H\simeq22\,^\circ\mathrm C$** et **$T_{\mathrm{vap,BP}}=T_B\simeq9\,^\circ\mathrm C$**. Ces valeurs sont possibles dans les échangeurs : l'eau chaude arrive à $26\,^\circ\mathrm C$, l'eau froide à $5\,^\circ\mathrm C$.

### Q8
> [!INDICATION]
> Pour une vaporisation complète, quels sont les *deux* états dont il faut soustraire les enthalpies ? Sur quel côté de la cloche est l'état initial ?

#### Solution

À la pression $P$, on part du liquide juste saturant, d'enthalpie $h_\ell(P)$, pour arriver à la vapeur juste saturante, d'enthalpie $h_v(P)$. La chaleur massique de changement d'état à pression constante est la différence d'enthalpie. On lit donc deux abscisses le long d'une horizontale du diagramme $(P,h)$ :

$$\Delta h_{\rm vap}(P)=h_v(P)-h_\ell(P).$$

À 9 bar, on soustrait environ $300$ à $1\,480\ \mathrm{kJ\,kg^{-1}}$ et on obtient **$\Delta h_{\mathrm{vap,HP}}\simeq1{,}18\ \mathrm{MJ\,kg^{-1}}$**. À 6 bar, on soustrait environ $240$ à $1\,470\ \mathrm{kJ\,kg^{-1}}$ et on obtient **$\Delta h_{\mathrm{vap,BP}}\simeq1{,}23\ \mathrm{MJ\,kg^{-1}}$**. Une différence d'enthalpies ne dépend pas du choix de leur zéro.

> [!PIEGE]
> À 9 bar, $h_2-h_1$ n'est pas la seule chaleur latente : avant la vaporisation, le liquide sous-refroidi doit atteindre l'état $1'$.

### Q9
> [!INDICATION]
> Partir de l'identité thermodynamique en variables $s,P$. Comparer l'ordre de grandeur de la variation d'enthalpie à la largeur de la cloche.

#### Solution

Sur une évolution réversible d'une masse unité de fluide fermé, la chaleur reçue est $T\,\mathrm ds$ et le travail des forces de pression est $-P\,\mathrm dv$. Leur somme donne $\mathrm du$. En différentiant $h=u+Pv$, on obtient $\mathrm dh=T\,\mathrm ds+v\,\mathrm dP$.

La pompe est supposée réversible et adiabatique, donc $\mathrm ds=0$. Le volume massique $v$ est pratiquement constant dans le liquide :

$$h_1-h_4\simeq v_\ell(P_H-P_B).$$

En ordre de grandeur, le liquide R717 a un volume massique de $1{,}6\times10^{-3}\ \mathrm{m^3\,kg^{-1}}$ ; le saut de pression est de $3\times10^5\ \mathrm{Pa}$. Leur produit ne vaut qu'environ $480\ \mathrm{J\,kg^{-1}}$, contre plus d'un million de joules par kilogramme pour la vaporisation. La pression augmente nettement, l'abscisse $h$ presque pas : **le segment monte, avec un très léger déplacement vers la droite**.

> [!METHODE]
> Si deux enthalpies sont graphiquement indiscernables, ne pas calculer un petit travail de pompe en soustrayant deux lectures arrondies. Pour un liquide, $v\,\Delta P$ est beaucoup plus précis.

### Q10
> [!INDICATION]
> Localiser d'abord l'état amont avec les mots « vapeur juste saturante ». Descendre jusqu'à la pression aval en conservant la bonne abscisse.

> [!INDICATION]
> Comparer l'enthalpie obtenue à celle de la vapeur juste saturante **à la pression aval** pour décider de la phase.

#### Solution

Le point 2 est l'intersection de l'isobare 9 bar avec la courbe de rosée. Sa détente dans WV2 est isenthalpique. Sur le DR3, on descend donc jusqu'à $P_{2'}=6\ \mathrm{bar}$ avec $h_{2'}=h_2$.

À 6 bar, la vapeur saturée a une enthalpie un peu plus basse. Le point $2'$ est donc **à droite de la courbe de rosée**, dans la vapeur surchauffée. On reporte l'enthalpie **$h_{2'}\simeq1\,480\ \mathrm{kJ\,kg^{-1}}$** lue sur le DR3, puis on relève sur le DR4 **$T_{2'}\simeq13\,^\circ\mathrm C$** et **$s_{2'}\simeq5{,}5\ \mathrm{kJ\,kg^{-1}\,K^{-1}}$**. La vapeur s'est refroidie par rapport à 2 et reste au-dessus de la température de saturation à 6 bar.

### Q11
> [!INDICATION]
> Repartir du point 2, pas de $2'$. La transformation virtuelle conserve une autre grandeur que la vanne.

> [!INDICATION]
> Si l'état final est diphasé, les grandeurs massiques s'expriment par moyenne pondérée sur les deux phases. Chercher d'abord la fraction massique de vapeur.

#### Solution

La construction virtuelle impose $P_3=P_B$ et $s_3=s_2$. Le DR3 donne **$h_3\simeq1\,430\ \mathrm{kJ\,kg^{-1}}$** et situe 3 sous la cloche. Dans le DR4, on descend à $s$ constant depuis 2 jusqu'au palier à 6 bar. La pression fixe la température du mélange, **$T_3=T_B\simeq9\,^\circ\mathrm C$**.

Pour un mélange de titre massique $x$, l'entropie est $(1-x)s_\ell+xs_v$. En inversant cette relation, puis en appliquant la même pondération à l'enthalpie, on trouve

$$x_3=\frac{s_2-s_{\ell B}}{s_{vB}-s_{\ell B}},$$

$$h_3=h_{\ell B}+x_3(h_{vB}-h_{\ell B}).$$

On peut obtenir $s_v-s_\ell$ par $\Delta h_{\rm vap}/T_{\rm sat}$, avec $T_{\rm sat}$ en kelvins. L'isentrope de détente donne **$s_3=s_2\simeq5{,}35\ \mathrm{kJ\,kg^{-1}\,K^{-1}}$**. La fraction massique de vapeur vaut **$x_3\simeq0{,}97$**, ce qu'on peut vérifier par le rapport de l'écart $h_3-h_4$ à l'enthalpie de vaporisation à 6 bar. Dans la turbine, la baisse d'enthalpie fournit du travail.

### Q12
> [!INDICATION]
> Placer d'abord les états saturés à chaque pression. Ajouter ensuite les états définis par une grandeur conservée. Ne relier les points qu'en dernier.

#### Solution

Trois points sont directement sur les bords de la cloche : $1'$ et 2 à haute pression, respectivement sur l'ébullition et la rosée ; 4 à basse pression, sur l'ébullition. On obtient 1 à partir de 4 par compression isentropique. Les états $2'$ et 3 sont les intersections de la basse pression avec, respectivement, l'isenthalpe et l'isentrope issues de 2.

| Parcours orienté | Sur $(P,h)$ | Sur $(T,s)$ |
|---|---|---|
| $1\to1'$ | À 9 bar vers la droite, jusqu'au bord liquide | Échauffement du liquide sur l'isobare HP |
| $1'\to2$ | Traversée horizontale de la cloche | Palier horizontal à $T_H$, vers la droite |
| $2\to2'$ réel | Verticale descendante | Isenthalpe vers le bas et la droite, jusqu'à 6 bar |
| $2'\to3$ réel | Isobare BP vers la gauche, au-delà de la rosée | Désurchauffe jusqu'à la rosée, puis progression à $T_B$ vers la gauche |
| $3\to4$ | Même isobare, jusqu'au liquide saturé | Fin de la condensation sur le palier à $T_B$ |
| $4\to1$ | Montée presque verticale | À entropie constante, points très voisins |
| $2\to3$ virtuel | Isentrope descendante vers la gauche | Verticale descendante, jusqu'au mélange BP |

Flécher les deux alternatives et donner une légende distincte au **trajet virtuel**. La liaison $2'\to3$ indique une désurchauffe par mélange à pression imposée ; elle ne signifie pas que chaque parcelle de vapeur subit une transformation réversible.

### Q13
> [!INDICATION]
> Remplir d'abord les colonnes ne nécessitant aucune interpolation : pressions par branche, phases imposées, égalités d'enthalpie et d'entropie.

#### Solution

Dans $(P,h)$ on relève commodément les enthalpies, et dans $(T,s)$ les températures et les entropies. Il faut conserver les égalités exactes du modèle même si deux lectures indépendantes donnent des résultats légèrement différents. Les valeurs approchées complètent les données déjà inscrites sur le DR5.

| État | $P$ (bar) | $T$ (°C) | Nature et fraction massique de vapeur | $h$ ($\mathrm{kJ\,kg^{-1}}$) | $s$ ($\mathrm{kJ\,kg^{-1}\,K^{-1}}$) |
|---|---:|---:|---|---:|---:|
| 1 | 9 | 12, donné | Liquide sous-refroidi, 0 | 240 | 1,15 |
| $1'$ | 9 | $\simeq22$ | Liquide saturé, 0 | $\simeq300$ | $\simeq1{,}35$ |
| 2 | 9 | $\simeq22$ | Vapeur saturée, 1 | $\simeq1\,480$ | $\simeq5{,}35$ |
| $2'$ | 6 | $\simeq13$ | Vapeur surchauffée, 1 | $h_2$ | $\simeq5{,}5$ |
| 3 | 6 | $\simeq9$ | Mélange, $\simeq0{,}97$ | $\simeq1\,430$ | $s_2$ |
| 4 | 6 | $\simeq9$ | Liquide saturé, 0 | $h_1-v_\ell\Delta P\simeq240$ en unités cohérentes | $s_1$ |

Le « titre de saturation » n'est en général tabulé que dans le domaine diphasé. Ici, si $x$ est pris au sens littéral de *fraction massique de vapeur*, il vaut bien 1 dans la vapeur surchauffée et 0 dans le liquide sous-refroidi.

> [!METHODE]
> Contrôles rapides : $h_{2'}=h_2$ mais $s_{2'}>s_2$ ; $s_3=s_2$ mais $h_3<h_2$ ; $h_1>h_4$ d'une quantité trop petite pour être bien lue sur la cloche entière.

### Q14
> [!INDICATION]
> Repérer deux points à la même pression entre lesquels le fluide reste entièrement liquide. Quel quotient donne la pente calorimétrique ?

#### Solution

Par définition, à pression constante, $\mathrm dh=c_p\,\mathrm dT$. De 1 à $1'$ il n'y a pas de changement de phase. Si l'on assimile $c_p$ à une constante $c_a$ sur ce petit intervalle,

$$\boxed{c_a=\frac{h_{1'}-h_1}{T_{1'}-T_1}}.$$

La différence de températures se calcule indifféremment en kelvins ou en degrés Celsius. Avec les valeurs du tableau, le quotient $(300-240)/(22-12)$ donne **$c_a\simeq6\ \mathrm{kJ\,kg^{-1}\,K^{-1}}$**.

Dans le modèle de liquide incompressible de volume massique constant, une compression isentropique conserve la température. Pour le liquide réel, l'élévation sur 3 bar reste très faible. Une table de propriétés donne donc en sortie de pompe une température proche de $9{,}3\,^\circ\mathrm C$, tandis que l'énoncé fixe $T_1=12\,^\circ\mathrm C$. Une pente calculée entre deux états liquides cohérents à 9 bar donne environ **$4{,}7$ à $4{,}8\ \mathrm{kJ\,kg^{-1}\,K^{-1}}$**. L'écart avec l'estimation graphique vient de la sensibilité du quotient à la valeur imposée de $T_1$.

### Q15
> [!INDICATION]
> La difficulté avec l'eau ne vient pas de son incapacité à bouillir à basse température. Demander à quelle pression elle devrait le faire.

#### Solution

Un liquide peut bouillir en dessous de sa température d'ébullition normale si l'on réduit la pression. Aux températures du problème, il faudrait cependant faire fonctionner un cycle à eau **sous vide**, avec une vapeur de très faible masse volumique. Les grands volumes à faire circuler et à détendre, ainsi que les entrées d'air possibles, rendraient l'installation peu commode.

L'ammoniac, au contraire, présente dans la même plage de températures des pressions de saturation de plusieurs bars, compatibles avec un circuit fermé de dimensions plus raisonnables. **La toxicité d'une fuite** impose en contrepartie confinement et surveillance.

### Q16
> [!INDICATION]
> Comparer ce qu'une masse transporte en traversant une section et ce que la pression doit fournir pour la faire entrer. Ne pas compter deux fois le travail d'écoulement.

> [!INDICATION]
> Écrire d'abord la version avec énergie cinétique et pesanteur, puis seulement utiliser les hypothèses propres au prototype.

#### Solution

Considérons un volume de contrôle fixe dans le référentiel d'étude. On applique le premier principe à un **système fermé** que l'on suit pendant $\mathrm dt$. À $t$, il contient le fluide du volume et la masse qui va entrer. À $t+\mathrm dt$, il contient le fluide du volume et la masse qui vient de sortir. En régime stationnaire, la masse et l'énergie contenues dans le volume de contrôle restent constantes. Les masses entrante et sortante sont donc égales à $\mathrm dm=D_m\,\mathrm dt$. On prend les grandeurs d'état et la vitesse uniformes sur chaque section.

Chaque kilogramme transporte $u+V^2/2+gz$. En amont, la pression pousse le fluide entrant, pour un travail $+P_e v_e$ par kilogramme ; en aval, le fluide repousse le milieu extérieur, pour un travail reçu $-P_s v_s$. Le bilan d'énergie, les puissances thermique et de pièces mobiles étant comptées reçues, s'écrit

$$D_m\left[u+\frac{V^2}{2}+gz\right]_e^s
=\mathcal P_{\rm th}+\mathcal P_u+D_m(P_e v_e-P_s v_s).$$

En passant les termes d'écoulement à gauche, on reconnaît $u+Pv=h$. Avec les variations d'énergie cinétique et de pesanteur négligées **entre les sections** :

$$\boxed{D_m(h_s-h_e)=\mathcal P_u+\mathcal P_{\rm th}}.$$

> [!PIEGE]
> « Stationnaire » ne signifie pas $h_s=h_e$. Le contenu du composant ne change pas avec le temps, mais la matière qui le traverse peut en ressortir avec une autre enthalpie.

### Q17
> [!INDICATION]
> Isoler uniquement l'ammoniac dans E. Y a-t-il une pièce mobile ? Les deux cycles diffèrent-ils sur la branche d'évaporation ?

#### Solution

L'ammoniac entre en 1, sous-refroidi, et sort en 2, vapeur juste saturante. Il ne reçoit aucun travail utile dans E. Sa chaleur massique reçue est donc $q_E=h_2-h_1$, somme de la chaleur sensible du liquide et de la chaleur latente. Les deux cycles utilisent les mêmes états extrêmes.

D'après la figure 3, le débit dans E vaut $\dot m_1=0{,}40\ \mathrm{kg\,s^{-1}}$ pour les deux cycles. Dans le montage réel, l'appoint $\dot m_2$ s'ajoute à ce débit en aval de WV2, entre $2'$ et 3. Le bilan de Q16 donne

$$\boxed{\mathcal P_{\mathrm{th},E,R}=\mathcal P_{\mathrm{th},E,V}=\dot m_1 q_E}.$$

Avec $q_E\simeq1{,}24\times10^3\ \mathrm{kJ\,kg^{-1}}$, on obtient **environ $+0{,}50\ \mathrm{MW}$ dans chaque cas**. Le signe positif correspond au sens du transfert, de l'eau chaude vers l'ammoniac.

### Q18
> [!INDICATION]
> Changer de système : suivre cette fois un kilogramme d'eau chaude. Identifier l'entrée et la sortie par leur numéro.

#### Solution

L'eau chaude arrive en 5 à $26\,^\circ\mathrm C$ et repart en 6 à $24{,}5\,^\circ\mathrm C$. L'évaporateur complet est calorifugé. La chaleur que l'eau cède est donc reçue par l'ammoniac. Pour l'eau liquide, on prend $c_e$ constante et on néglige les pertes de charge, d'où une variation d'enthalpie massique égale à $c_e(T_6-T_5)$. En l'absence de travail d'arbre, Q16 donne

$$\boxed{\mathcal P_{\mathrm{th},ec}=\dot m_e c_e(T_6-T_5)}.$$

Cette puissance **reçue** est négative. Son opposé est la puissance cédée par l'eau.

### Q19
> [!INDICATION]
> Agrandir le système aux deux fluides contenus dans l'échangeur. Quel flux thermique traverse encore la frontière extérieure de ce nouveau système ?

#### Solution

L'échangeur complet est adiabatique et ne fournit pas de travail. La puissance perdue par un courant est donc la puissance gagnée par l'autre :

$$\mathcal P_{\mathrm{th},ec}+\mathcal P_{\mathrm{th},E,R}=0.$$

Avec les deux questions précédentes, cela donne

$$\boxed{\dot m_e=\frac{\dot m_1(h_2-h_1)}{c_e(T_5-T_6)}}.$$

L'eau ne se refroidit que de $1{,}5\ \mathrm K$. Chaque kilogramme ne fournit que $4{,}0\times1{,}5=6{,}0\ \mathrm{kJ}$, alors que chaque kilogramme d'ammoniac absorbe environ $1\,240\ \mathrm{kJ}$. Il faut donc un débit d'eau très supérieur à celui de travail : **environ $83\ \mathrm{kg\,s^{-1}}$**. Ce résultat explique l'importance des auxiliaires de pompage en ETM.

### Q20
> [!INDICATION]
> Reprendre le bilan de Q16 pour un étranglement thermiquement isolé. Une perte de pression implique-t-elle ici un travail d'arbre ?

#### Solution

WV2 n'est pas une turbine : le fluide ne déplace aucune pièce susceptible d'en extraire de la puissance. La détente est modélisée comme adiabatique et le régime est permanent. Entre les sections amont et aval, les variations d'énergie cinétique et potentielle sont négligées. Le premier principe pour le flux donne donc

$$\dot m_1(h_{2'}-h_2)=0.$$

Ainsi **$h_{2'}=h_2$**. La chute de pression s'accompagne de création d'entropie ; il n'existe pas de conservation générale de la température dans cet étranglement.

### Q21
> [!INDICATION]
> Entourer le dispositif entre $2'$ et 3 : combien de courants entrent dans ce volume, combien en sortent ?

#### Solution

Ce dispositif est un **désurchauffeur**. D'après la figure 3(a), il met en contact la vapeur issue de WV2, de débit $\dot m_1$, avec le liquide injecté, de débit $\dot m_2$. Le débit $\dot m_3$ sort vers le condenseur. Le bilan massique stationnaire donne

$$\boxed{\dot m_3=\dot m_1+\dot m_2=0{,}45\ \mathrm{kg\,s^{-1}}}.$$

Le débit de la boucle virtuelle, qui ne comporte pas le mélangeur, ne reçoit pas cet appoint.

### Q22
> [!INDICATION]
> L'état 3 est le même dans les deux dispositifs. En est-il de même de la masse qui arrive en 3 par seconde ?

#### Solution

Dans les deux cas, l'ammoniac passe d'un mélange de titre $x_3$ au liquide saturé 4, à basse pression. La chaleur cédée par kilogramme vaut $h_3-h_4=x_3\Delta h_{\mathrm{vap,BP}}$ puisque seule la fraction vapeur se condense. La puissance algébrique **reçue** s'obtient avec la différence $h_4-h_3$.

- Dans le cycle **réel**, $\mathcal P_{C,R}=\dot m_3(h_4-h_3)$. Avec $\dot m_3=0{,}45\ \mathrm{kg\,s^{-1}}$, on trouve environ **$-0{,}54\ \mathrm{MW}$**.
- Dans le cycle **virtuel**, $\mathcal P_{C,V}=\dot m_1(h_4-h_3)$. Avec $\dot m_1=0{,}40\ \mathrm{kg\,s^{-1}}$, on trouve environ **$-0{,}48\ \mathrm{MW}$**.

Les deux résultats sont négatifs. Le premier a une valeur absolue plus grande parce que le condenseur réel traite le **débit mélangé**.

### Q23
> [!INDICATION]
> Le condenseur complet est isolé comme l'évaporateur. Pour calculer l'échauffement de l'eau, faut-il reprendre le résultat réel ou le résultat virtuel ?

#### Solution

Le condenseur complet est calorifugé. Dans le prototype, la puissance reçue par l'eau froide vaut donc l'opposé de celle reçue par l'ammoniac dans le cycle **réel**. Comme à la Q18, on néglige les pertes de charge côté eau. L'eau entre en 7 et sort en 8, d'où

$$\mathcal P_{ef}=\dot m_e c_e(T_8-T_7)=-\mathcal P_{C,R}.$$

Les deux courants d'eau ayant par hypothèse le même débit massique, la valeur de Q19 s'applique au côté froid. On en déduit

$$\boxed{T_8=T_7+\frac{\dot m_3(h_3-h_4)}{\dot m_e c_e}\simeq6{,}6\,^\circ\mathrm C}.$$

Contrôle physique : l'eau s'est réchauffée au-dessus de $5\,^\circ\mathrm C$, tout en restant plus froide que l'ammoniac qui condense vers $9$ à $10\,^\circ\mathrm C$.

### Q24
> [!INDICATION]
> Reprendre le bilan d'un composant adiabatique avec pièce mobile. Comparer l'enthalpie de sortie à l'enthalpie d'entrée.

#### Solution

La turbine virtuelle ne reçoit pas de chaleur. Contrairement à WV2, elle possède un arbre, de sorte qu'une chute d'enthalpie totale du flux peut alimenter un travail utile. Ici la variation d'énergie cinétique est négligée :

$$\boxed{\mathcal P_{T,V}=\dot m_1(h_3-h_2)}.$$

Le fluide perd environ $50\ \mathrm{kJ}$ par kilogramme, et il en passe $0{,}40\ \mathrm{kg}$ chaque seconde. La puissance **reçue par l'ammoniac est d'environ $-20\ \mathrm{kW}$** ; la turbine idéale fournit donc environ $20\ \mathrm{kW}$ au milieu extérieur. On ne doit pas attribuer cette puissance à la vanne du prototype.

### Q25
> [!INDICATION]
> Le travail de pompe par kilogramme a déjà été obtenu sans utiliser la différence de deux grandes lectures graphiques. Pour passer à une puissance, repérer le débit à l'emplacement de P1.

#### Solution

La pompe adiabatique transfère de la puissance au liquide. La dépense massique est petite mais positive :

$$w_P=h_1-h_4\simeq v_\ell(P_1-P_4)\simeq0{,}48\ \mathrm{kJ\,kg^{-1}}.$$

Dans la boucle virtuelle, le débit $\dot m_1$ parcourt tous les composants. Ainsi **$\mathcal P_{P1,V}=\dot m_1w_P\simeq+0{,}19\ \mathrm{kW}$**.

Sur la figure 3(a), le liquide sort du condenseur et traverse P1 avant d'atteindre le piquage d'injection. La pompe reçoit donc le débit total $\dot m_3=0{,}45\ \mathrm{kg\,s^{-1}}$. Il vient **$\mathcal P_{P1,R}=\dot m_3 w_P\simeq+0{,}22\ \mathrm{kW}$**.

> [!PIEGE]
> La faible puissance de la pompe **à ammoniac liquide** ne préjuge pas des puissances des pompes **à eau de mer**. Ces dernières traitent des débits beaucoup plus élevés.

### Q26
> [!INDICATION]
> Construire le numérateur du rendement du point de vue de l'utilisateur de la machine. Le travail de la pompe est-il une recette ou une dépense ?

#### Solution

Pour la boucle virtuelle, la puissance utile nette fournie à l'extérieur vaut $-\mathcal P_{T,V}-\mathcal P_{P1,V}$. La puissance thermique achetée à la source chaude du point de vue du moteur est $\mathcal P_{\mathrm{th},E,V}>0$. En simplifiant le débit commun, on obtient

$$\boxed{\eta_V=\frac{h_2-h_3-(h_1-h_4)}{h_2-h_1}}.$$

Sur environ $1\,240\ \mathrm{kJ}$ reçus à chaud par kilogramme, on récupère près de $50\ \mathrm{kJ}$ dans la turbine, dont il faut retrancher environ $0{,}48\ \mathrm{kJ}$ pour la pompe. D'où **$\eta_V\simeq4\,\%$**.

> [!METHODE]
> Deux contrôles indépendants : le débit doit disparaître du rendement d'une boucle simple ; le rendement doit être inférieur à la borne de Carnot entre les eaux à $26$ et $5\,^\circ\mathrm C$. On peut aussi retrouver le résultat par $1-(h_3-h_4)/(h_2-h_1)$.

### Q27
> [!INDICATION]
> Distinguer les écarts à l'idéalisation *dans* la boucle et les consommations laissées *en dehors* de la boucle.

#### Solution

À pression finale donnée, une turbine irréversible fournit moins de travail que la turbine isentropique. Une pompe réelle consomme plus que le minimum calculé, les canalisations ont des pertes de charge et la conversion du travail mécanique en électricité n'est pas parfaite.

Surtout, le rendement de Q26 n'enlève pas la dépense nécessaire à la circulation des eaux chaude et froide. Or Q19 montre que les débits d'eau sont grands. Il faut donc distinguer **rendement thermodynamique idéal de la boucle**, **rendement électrique net de la centrale** et **fonctionnement du banc d'essai** : dans ce dernier, la vanne dissipe la possibilité de produire du travail et une pompe à chaleur entretient les sources.

## Partie B — Naissance et propagation de la houle

On étudie maintenant un problème indépendant. Le vent de base peut être fort alors que les perturbations sont petites. Le classement en ordres porte sur les perturbations, non sur la vitesse totale de l'air.

## III — Mise en équation et linéarisation

### Q28
> [!INDICATION]
> Écrire la conservation locale de la masse dans un fluide incompressible, puis remplacer le champ des vitesses par son expression en fonction du potentiel.

#### Solution

Une vitesse incompressible vérifie $\operatorname{div}\vec V=0$. Pour l'eau, $\vec V=\nabla\varphi_1$, d'où $\operatorname{div}(\nabla\varphi_1)=\Delta\varphi_1=0$. Pour l'air, le potentiel total est $Ux+\varphi_2$ ; la vitesse $U\vec u_x$ est uniforme, donc sa divergence est nulle. Il reste

$$\boxed{\Delta\varphi_1=0\quad\text{dans l'eau}},$$

$$\boxed{\Delta\varphi_2=0\quad\text{dans l'air}}.$$

Les invariances réduisent ici chaque laplacien à $\partial_x^2+\partial_z^2$. Cette étape n'exige pas de négliger un produit de perturbations.

### Q29
> [!INDICATION]
> Dans la dérivée particulaire, classer séparément le terme local et le terme convectif. Réécrire la pesanteur à l'aide de l'altitude $z$.

#### Solution

L'eau est au repos à l'ordre zéro. La vitesse $\vec v_1$ et ses dérivées sont du premier ordre, donc $(\vec v_1\cdot\nabla)\vec v_1$ est du second ordre. Au premier ordre Euler donne

$$\partial_t\vec v_1=-\frac{1}{\rho_1}\nabla p_1-\nabla(gz).$$

Comme $\partial_t\vec v_1=\nabla(\partial_t\varphi_1)$ et que $\rho_1$ est constante, tous les termes sont des gradients. Leur somme est nulle. La quantité entre parenthèses ci-dessous est donc indépendante de la position, mais pas nécessairement du temps :

$$\boxed{\partial_t\varphi_1+\frac{p_1}{\rho_1}+gz=C_1(t)}.$$

### Q30
> [!INDICATION]
> Développer le terme convectif de la vitesse **totale** de l'air. Parmi les termes croisés, lequel contient la dérivée d'une perturbation multipliée par une vitesse d'ordre zéro ?

#### Solution

Euler s'applique à $\vec V_2=U\vec u_x+\vec v_2$ :

$$\rho_2\left[\partial_t\vec V_2+(\vec V_2\cdot\nabla)\vec V_2\right]=-\nabla p_2+\rho_2\vec g.$$

Les dérivées de $U\vec u_x$ sont nulles. L'advection de la perturbation par elle-même est du second ordre. L'advection de la perturbation par le vent uniforme, $U\partial_x\vec v_2$, reste du premier ordre.

L'accélération linéarisée est donc $(\partial_t+U\partial_x)\nabla\varphi_2$. Comme $U$ est constant, cet opérateur commute avec le gradient, et il vient

$$\boxed{\partial_t\varphi_2+U\partial_x\varphi_2+\frac{p_2}{\rho_2}+gz=C_2(t)}.$$

> [!METHODE]
> Pour une perturbation d'un écoulement uniforme, la dérivée naturelle est la dérivée en suivant l'écoulement **de base**. C'est le même opérateur qui se retrouvera dans la condition cinématique côté air.

## IV — Conditions limites

Les équations dans le volume ne suffisent pas à déterminer les modes. Il faut imposer deux conditions loin de l'interface, puis des conditions de mouvement et de pression à l'interface elle-même.

### Q31
> [!INDICATION]
> Pour un fluide parfait au contact d'un fond fixe, quelle composante de la vitesse est contrainte par l'imperméabilité ?

#### Solution

L'écoulement étant plan et potentiel, $\vec v_1=(\partial_x\varphi_1,0,\partial_z\varphi_1)$ dans la base du sujet. Le fond est le plan $z=-h$, de normale verticale. L'eau ne le traverse pas, donc sa vitesse normale y est nulle :

$$\boxed{\partial_z\varphi_1(x,-h,t)=0}.$$

On n'impose pas $u_1=0$ : ce serait une condition d'adhérence que le modèle de fluide parfait ne prévoit pas.

### Q32
> [!INDICATION]
> Séparer ce qu'un observateur mesurerait loin au-dessus de l'eau de la différence entre cette vitesse et le vent de base.

#### Solution

La vitesse totale a pour composantes $(U+\partial_x\varphi_2,0,\partial_z\varphi_2)$. Le vecteur noté $\vec v_2$ dans la définition de l'énoncé est seulement la perturbation : sa composante horizontale est $\partial_x\varphi_2$ et non $U+\partial_x\varphi_2$.

L'écoulement non perturbé à l'infini signifie $\vec V_2\to U\vec u_x$. Les conditions physiques sont donc **$\partial_x\varphi_2\to0$ et $\partial_z\varphi_2\to0$** lorsque $z\to+\infty$. Ce sont les gradients qui ont une signification directe ; pour le mode de nombre d'onde $k>0$ étudié ensuite, le potentiel de perturbation retenu décroîtra lui aussi.

### Q33
> [!INDICATION]
> Suivre une particule qui reste sur $z=\eta(x,t)$. Son abscisse varie : il faut une dérivée composée et non une simple dérivée temporelle à $x$ fixé.

> [!INDICATION]
> Distinguer, dans la vitesse horizontale qui multiplie la pente, la vitesse de base et sa perturbation.

#### Solution

Pour une particule située sur l'interface, dériver $z(t)=\eta(x(t),t)$ donne $w_i=\partial_t\eta+V_{ix}\partial_x\eta$ à la surface. La pente est du premier ordre. Dans l'eau, $V_{1x}=u_1$ est lui-même du premier ordre, donc son produit par la pente est négligeable. Dans l'air, il subsiste $U\partial_x\eta$.

Enfin, évaluer $w_i$ en 0 au lieu de $\eta$ ne change la valeur que d'un terme du type $\eta\partial_z w_i$, d'ordre deux. Comme $w_i=\partial_z\varphi_i$, les conditions cinématiques sont

$$\boxed{\partial_z\varphi_1(x,0,t)=\partial_t\eta(x,t)},$$

$$\boxed{\partial_z\varphi_2(x,0,t)=\partial_t\eta(x,t)+U\partial_x\eta(x,t)}.$$

> [!PIEGE]
> L'absence de traversée impose la même vitesse **normale relative à l'interface**, pas nécessairement la même composante verticale des deux vitesses lorsqu'un vent tangentiel rencontre une interface inclinée.

### Q34
> [!INDICATION]
> La pression est continue sur la surface déplacée. Repérer, dans la pression de base, le seul terme dont l'évaluation à une altitude déplacée a déjà un effet au premier ordre.

#### Solution

Sans tension superficielle, il n'y a pas de saut de pression : les **pressions totales** sont égales en $z=\eta$. Dans chacune, les termes faisant intervenir une dérivée du potentiel de perturbation sont déjà du premier ordre ; les déplacer de 0 à $\eta$ n'a qu'un effet du second ordre. En revanche, le gradient hydrostatique existe dans l'état de base : déplacer la surface fait apparaître le terme de premier ordre $g\eta$.

On égalise donc les deux expressions de pression données dans l'énoncé, en gardant $g\eta$ et en évaluant les dérivées à $z=0$. La référence commune s'élimine :

$$\boxed{\rho_1\left[\partial_t\varphi_1\big|_0+g\eta\right]
=\rho_2\left[(\partial_t+U\partial_x)\varphi_2\big|_0+g\eta\right]}.$$

La condition est **dynamique**, à la différence des conditions cinématiques de Q33.

## V — Condition de démarrage des oscillations

Le nombre d'onde $k$ est réel et positif. On cherche si, à ce $k$, la pulsation peut acquérir une partie imaginaire qui amplifie l'onde au cours du temps.

### Q35
> [!INDICATION]
> Appliquer le laplacien au produit d'une fonction de $z$ par le facteur d'onde. Tester ensuite les deux solutions verticales à grande altitude.

#### Solution

Le facteur $\exp[j(\omega t-kx)]$ est multiplié par $-k^2$ lorsqu'on le dérive deux fois en $x$. Les dérivées en $z$ ne portent que sur $\phi_2$. Après simplification par le facteur commun, Q28 donne

$$\phi_2''-k^2\phi_2=0.$$

La solution générale est $A\exp(kz)+B\exp(-kz)$. Si $A\ne0$, la vitesse verticale, notamment, diverge en altitude, en contradiction avec Q32. Il reste $B=\phi_2(0)=\phi_{20}$, soit

$$\boxed{\phi_2(z)=\phi_{20}e^{-kz}}.$$

La longueur $1/k$ mesure l'épaisseur sur laquelle la perturbation de l'air décroît.

### Q36
> [!INDICATION]
> Choisir une base de solutions adaptée à une dérivée imposée au fond. Le choix de l'origine de l'argument hyperbolique peut supprimer un calcul.

#### Solution

La même substitution dans l'équation de Laplace de l'eau donne $\phi_1''-k^2\phi_1=0$. Écrivons la solution sous la forme

$$\phi_1(z)=A\cosh(k(z+h))+B\sinh(k(z+h)).$$

Au fond $z=-h$, la dérivée de la première fonction est nulle et celle de la seconde vaut $k$. L'imperméabilité donne $kB=0$, donc $B=0$. En surface, $\phi_1(0)=A\cosh(kh)$. Avec les notations de l'énoncé :

$$\boxed{\phi_1(z)=\phi_{10}\cosh(k(z+h))},$$

où $\phi_{10}=\phi_1(0)/\cosh(kh)$. Contrairement à $\phi_{20}$, le coefficient $\phi_{10}$ n'est pas directement la valeur du potentiel en surface.

### Q37
> [!INDICATION]
> Reprendre les deux conditions cinématiques, cette fois sur les amplitudes complexes. Faire très attention au signe de la dérivée en $x$.

#### Solution

La dépendance choisie conduit aux substitutions $\partial_t\mapsto j\omega$ et $\partial_x\mapsto-jk$. L'opérateur de transport côté air devient donc $j(\omega-kU)$. La vitesse verticale se calcule en dérivant les profils de Q35 et Q36, ce qui donne en surface $\phi_2'(0)=-k\phi_{20}$ et $\phi_1'(0)=k\sinh(kh)\phi_{10}$.

Après simplification par l'exponentielle commune, les deux conditions s'écrivent

$$\boxed{-k\phi_{20}=j(\omega-kU)\eta_m},$$

$$\boxed{k\sinh(kh)\phi_{10}=j\omega\eta_m}.$$

Le signe négatif de la première égalité vient de la décroissance du mode dans l'air, non d'un changement de convention sur $w$.

### Q38
> [!INDICATION]
> La condition de pression utilise les valeurs des potentiels à l'interface, tandis que les conditions cinématiques concernaient leurs dérivées. Éliminer les valeurs des potentiels en faveur de la même amplitude de déplacement.

#### Solution

Q37 permet de déterminer les deux amplitudes en surface. Pour l'eau, il faut remultiplier $\phi_{10}$ par $\cosh(kh)$, ce qui fait apparaître $\cosh(kh)/\sinh(kh)$. On obtient

$$\phi_1(0)=\frac{j\omega\,\eta_m}{k\tanh(kh)},$$

$$\phi_2(0)=-\frac{j(\omega-kU)\eta_m}{k}.$$

La condition dynamique de Q34 s'écrit en amplitudes $\rho_1[j\omega\phi_1(0)+g\eta_m]=\rho_2[j(\omega-kU)\phi_2(0)+g\eta_m]$. En substituant les deux expressions puis en simplifiant par $\eta_m/k$, on trouve bien V.1 :

$$\boxed{\rho_1\left[\frac{(j\omega)^2}{\tanh(kh)}+kg\right]=
\rho_2\left[kg-\big(j(\omega-kU)\big)^2\right]}.$$

Pour la suite, il est commode d'utiliser $j^2=-1$ et de réunir les termes d'inertie :

$$\frac{\rho_1}{\tanh(kh)}\omega^2+\rho_2(\omega-kU)^2=(\rho_1-\rho_2)gk.$$

> [!METHODE]
> Cette dernière écriture offre deux contrôles : la gravité est multipliée par la différence des masses volumiques ; la pulsation vue dans l'air est décalée par le vent, celle vue dans l'eau ne l'est pas.

### Q39
> [!INDICATION]
> Insérer explicitement la partie réelle et la partie imaginaire de la pulsation dans l'exponentielle de l'énoncé.

#### Solution

L'écriture $\omega=\omega'+j\omega''$ donne

$$e^{j(\omega t-kx)}=e^{-\omega''t}e^{j(\omega't-kx)}.$$

Le second facteur décrit l'oscillation, le premier son amplification ou son amortissement temporel. Une petite perturbation peut croître si **$\omega''<0$**. Si $\omega''=0$, son amplitude reste constante dans ce modèle. Le mot « démarrage » désigne la croissance d'une perturbation initiale, aussi petite soit-elle, et non la création d'une onde par la solution identiquement nulle.

### Q40
> [!INDICATION]
> À profondeur infinie, écrire V.1 comme un polynôme du second degré dont l'inconnue est la pulsation. À quelle condition existe-t-il deux racines complexes conjuguées ?

> [!INDICATION]
> Effectuer l'approximation de faible densité de l'air **après** avoir isolé le seuil de stabilité.

#### Solution

La limite de $\tanh(kh)$ vaut 1. En développant le carré dans la dernière forme de Q38, on obtient

$$(\rho_1+\rho_2)\omega^2-2\rho_2 kU\omega+
\rho_2 k^2 U^2-(\rho_1-\rho_2)gk=0.$$

Les coefficients sont réels. Un discriminant négatif donne deux racines conjuguées dont une à partie imaginaire négative, c'est-à-dire le mode croissant de Q39. Le quart du discriminant se simplifie :

$$\begin{aligned}
\frac{\Delta}{4}
&=\rho_2^2 k^2U^2-(\rho_1+\rho_2)\big[\rho_2 k^2U^2-(\rho_1-\rho_2)gk\big]\\
&=(\rho_1^2-\rho_2^2)gk-\rho_1\rho_2 k^2U^2.
\end{aligned}$$

La condition exacte dans cette limite de profondeur est

$$U^2>\frac{g}{k}\frac{\rho_1^2-\rho_2^2}{\rho_1\rho_2}.$$

En négligeant $(\rho_2/\rho_1)^2$ devant 1 dans le numérateur factorisé, il reste **$\boxed{U^2>(g/k)(\rho_1/\rho_2)}$**.

> [!PIEGE]
> Supprimer d'emblée tout le membre de V.1 contenant $\rho_2$ ferait disparaître le vent. Un petit coefficient multiplié par une vitesse au carré ne donne pas nécessairement un petit terme au seuil.

### Q41
> [!INDICATION]
> Remplacer le nombre d'onde par la longueur d'onde dans l'inégalité, puis tester l'hypothèse sur la profondeur avec la longueur d'onde la plus défavorable.

#### Solution

Comme $1/k=\lambda/(2\pi)$, la condition de croissance limite **par le haut** la longueur d'onde :

$$\lambda<\lambda_{\rm lim}\simeq\frac{2\pi U^2}{g}\frac{\rho_2}{\rho_1}.$$

La vitesse vaut $27{,}8\ \mathrm{m\,s^{-1}}$, et $\rho_2/\rho_1=1{,}2\times10^{-3}$. On obtient **$\lambda_{\rm lim}\simeq0{,}59\ \mathrm m$**. C'est une borne au seuil dans ce modèle de naissance des vagues, et non une taille maximale de toutes les houles océaniques.

Pour pouvoir poser $\tanh(kh)\simeq1$, il faut $h\gg1/k$. La plus grande valeur à considérer est $\lambda_{\rm lim}/(2\pi)\simeq9{,}4\ \mathrm{cm}$. Comme $\tanh(3)\simeq0{,}995$, une profondeur de l'ordre de $0{,}30\ \mathrm m$ suffit déjà à rendre le **facteur de profondeur** égal à 1 à mieux qu'un demi-pourcent. Pour une profondeur océanique, l'approximation est donc très bonne pour ces modes.

## VI — Propagation de la houle sans vent

On ne recherche plus une fréquence complexe instable : il s'agit de suivre une onde périodique après disparition du vent. La vitesse des crêtes et celle d'un groupe de crêtes peuvent alors être différentes.

### Q42
> [!INDICATION]
> Annuler le vent dans la relation exacte. Isoler la pulsation avant de simplifier le rapport des masses volumiques.

#### Solution

Lorsque $U=0$, les pulsations dans les deux termes inertiels de V.1 sont les mêmes. L'équation devient

$$\left(\frac{\rho_1}{\tanh(kh)}+\rho_2\right)\omega^2=(\rho_1-\rho_2)gk.$$

Après division par $\rho_1$ et multiplication par $\tanh(kh)$, le facteur correctif appliqué à $gk\tanh(kh)$ est $(1-\rho_2/\rho_1)/(1+(\rho_2/\rho_1)\tanh(kh))$. Il est très proche de 1 car $\tanh(kh)\le1$. D'où

$$\boxed{\omega^2=gk\tanh(kh)}$$

à l'ordre d'approximation demandé. Ici, contrairement à Q40, le retrait des termes d'air ne supprime pas le phénomène étudié : la propagation subsiste sans vent.

### Q43
> [!INDICATION]
> Pour un paquet allant vers les $x$ croissants, choisir la branche de pulsation appropriée. Comparer le quotient donnant la vitesse des crêtes et la dérivée donnant la vitesse de l'enveloppe.

#### Solution

Si $kh\gg1$, la relation se réduit à $\omega^2=gk$. Sur la branche positive, $\omega=\sqrt{gk}$. Une phase constante vérifie $\omega t-kx=\mathrm{constante}$ ; sa vitesse est

$$\boxed{c_\varphi=\omega/k=\sqrt{g/k}}.$$

Pour un paquet étroit en nombre d'onde, le déplacement de l'enveloppe est régi par la pente de la relation de dispersion :

$$\boxed{c_g=\mathrm d\omega/\mathrm dk=\tfrac12\sqrt{g/k}}.$$

Les célérités dépendent de $k$, la houle est donc **dispersive**. On a en particulier $c_\varphi=2c_g$ : une crête peut traverser le groupe alors que celui-ci avance moins vite.

### Q44
> [!INDICATION]
> Sur chaque suite de profils, suivre séparément le centre de l'enveloppe, une crête et, si le paquet s'étale, la distance entre crêtes à l'avant et à l'arrière.

#### Solution

Un paquet non dispersif se retrouve translaté sans changement de sa structure interne. Un élargissement de l'enveloppe manifeste des vitesses de groupe différentes selon les composantes. Même si cet élargissement est peu marqué sur la distance observée, un mouvement des crêtes à travers l'enveloppe distingue déjà vitesse de phase et vitesse de groupe.

Sur la figure 5, **les deux enveloppes s'élargissent** de $t_r=0$ à $t_r=400$. Les deux cas sont donc dispersifs.

En eau profonde, $c_g(k)$ décroît avec $k$. Les composantes de plus grande longueur d'onde se déplacent plus vite et se retrouvent à droite, à l'avant du paquet.

Pour la figure 5(b), à $t_r=400$, les crêtes à l'arrière sont espacées d'environ 5 unités de $x_r$ (vers 104, 109 et 114). À l'avant, l'écart est de 8 à 9 unités (crêtes vers 134, 142 et 151). Dans 5(a), l'écart entre crêtes diminue quand $x_r$ augmente. **La figure 5(b) correspond donc à la houle en eau profonde.**

### Q45
> [!INDICATION]
> Reprendre Q42, mais utiliser cette fois le développement pour un petit argument de la tangente hyperbolique.

#### Solution

Si $kh\ll1$, alors $\tanh(kh)=kh+O((kh)^3)$. Au premier ordre utile, $\omega^2=gh\,k^2$. Pour une onde progressive vers la droite, $\omega=k\sqrt{gh}$. Le quotient $c_\varphi=\omega/k$ et la dérivée $c_g=\mathrm d\omega/\mathrm dk$ donnent donc

$$\boxed{c_\varphi=c_g=\sqrt{gh}}.$$

À profondeur uniforme, cette vitesse est indépendante du nombre d'onde : la houle est **non dispersive** dans l'approximation d'eau peu profonde. Le fond joue ici un rôle essentiel puisque la vitesse diminue lorsque la profondeur diminue.

### Q46
> [!INDICATION]
> Si toutes les composantes de Fourier se propagent à la même vitesse, que devient la somme de ces composantes à un instant ultérieur ?

#### Solution

Chaque composante vers la droite dépend de $x-ct$ avec la même valeur de $c$. Leur somme garde donc exactement sa forme au cours du déplacement. Sur le DR, il faut **recopier le profil entier** : même largeur de l'enveloppe gaussienne, même hauteur du maximum, même nombre d'oscillations, mêmes positions des crêtes relativement au centre.

Le centre initial est en $x_r=0$, comme sur la figure 5 à $t_r=0$. La translation demandée est donc de $150$ unités réduites vers la droite.

$$\boxed{\eta(x_r,300)=\eta(x_r-150,0)}.$$

Sur le DR6, utiliser la ligne de référence repérée $t_r=300$. Le tableau indique les principaux points à reporter, avec $A$ la hauteur de la crête centrale mesurée depuis cette ligne. Chaque crête et chaque creux gardent le même écart à la ligne de référence que sur le profil initial.

| $x_r$ | 144 | 147 | 150 | 153 | 156 |
|---|---:|---:|---:|---:|---:|
| Écart à la ligne de référence divisé par $A$ | $0{,}4$ | $-0{,}8$ | $1$ | $-0{,}8$ | $0{,}4$ |

## VII — Réfraction de la houle par la bathymétrie

La célérité locale de Q45 dépend du fond. On traite les lignes de propagation comme des rayons et les crêtes comme des fronts de phase. Le fond restant invariant selon $y$, toutes les normales aux changements de profondeur sont parallèles à $Ox$.

### Q47
> [!INDICATION]
> Partir de la définition d'un indice comme rapport d'une célérité de référence à une célérité locale.

#### Solution

À la profondeur de référence, $c_0=\sqrt{gh_0}$. À la profondeur $h$, on a $c=\sqrt{gh}$. Leur rapport fournit l'indice sans dimension tel que $c=c_0/n$ :

$$\boxed{n(h)=\frac{c_0}{c}=\sqrt{\frac{h_0}{h}}}.$$

On vérifie $n(h_0)=1$. Lorsque l'eau devient moins profonde, la célérité diminue et l'indice augmente, comme dans le passage vers un milieu optiquement plus réfringent.

### Q48
> [!INDICATION]
> Utiliser la profondeur locale, pas la distance au rivage, dans le rapport de Q47. Vérifier la valeur à l'entrée de la pente.

#### Solution

Pour $x\le0$, la profondeur est $h_0$ et l'indice est 1. Dans la zone en pente, $h(x)=h_0-\beta x$. On trouve donc

$$\boxed{n(x)=\frac{1}{\sqrt{1-\beta x/h_0}}}.$$

La quantité $\beta x/h_0$ est sans dimension. L'indice part continûment de 1 en $x=0$ et croît. En $x=h_0/\beta$, l'eau disparaît : l'indice infini est une **limite** du modèle et non la valeur d'une propriété de propagation sur la plage sèche.

### Q49
> [!INDICATION]
> Écrire la loi de réfraction entre deux couches voisines. Identifier la quantité qui ne change à aucune des traversées et utiliser sa valeur en $x=0$.

#### Solution

Pour chaque séparation élémentaire, la normale est l'axe des $x$, ce qui permet d'utiliser la même convention d'angle pour toutes les couches. La loi de Snell-Descartes assure que le produit $n\sin\theta$ a la même valeur d'une couche à la suivante. Il reste donc constant à la limite d'un profil continu. En $x=0$ il vaut $\sin\theta_0$. Ainsi,

$$\boxed{\sin\theta(x)=\frac{\sin\theta_0}{n(x)}
=\sin\theta_0\sqrt{1-\frac{\beta x}{h_0}}}.$$

Pour une incidence initiale entre 0 et $\pi/2$, l'angle diminue progressivement jusqu'à zéro : la direction de propagation se rapproche de la normale aux isobathes.

### Q50
> [!INDICATION]
> Quel angle fait la tangente à la trajectoire avec $Ox$ ? En déduire la pente du graphe $y$ en fonction de $x$, en choisissant le signe compatible avec une progression vers le rivage.

#### Solution

Un petit déplacement sur une ligne de champ de $\vec k$ a une pente $\mathrm dy/\mathrm dx=\tan\theta$. Pour le rayon incident étudié, la composante selon $Ox$ est positive, donc $\cos\theta=+\sqrt{1-\sin^2\theta}$. Si l'on pose pour le calcul $a(x)=\sin\theta_0\sqrt{1-\beta x/h_0}$, le second membre est $a(x)/\sqrt{1-a(x)^2}$, c'est-à-dire

$$\boxed{y'(x)=f(x)=
\frac{\sin\theta_0\sqrt{1-\beta x/h_0}}
{\sqrt{1-\sin^2\theta_0(1-\beta x/h_0)}}}.$$

Avec $y(0)=0$, la solution est la primitive de $f$ nulle en 0. Pour l'angle choisi, la pente part de $\tan\theta_0>0$ et décroît vers 0 ; le rayon s'aplatit sur un graphique ayant $x$ horizontal et $y$ vertical.

### Q51
> [!INDICATION]
> Intégrer la pente sur un seul intervalle. Par quelle aire de rectangle peut-on approcher l'incrément d'ordonnée ?

> [!INDICATION]
> Distinguer le nombre d'intervalles du nombre de points à conserver dans les listes. Tester aussi la dimension du pas.

#### Solution

Sur $[x_n,x_{n+1}]$, l'incrément exact est l'intégrale de $f$. On l'approche par l'aire $p f(x_{n+1})$ d'un rectangle, ce qui utilise l'abscisse suivante déjà calculée dans le DR7.

$$\boxed{y_{n+1}=y_n+p f(x_{n+1})},$$

avec $x_n=np$, $p=h_0/(N\beta)$ et $y_0=0$. Ici la longueur totale en abscisse est $2/0{,}01=200\ \mathrm m$ et le pas est donc $200/N$ mètres.

La fonction de pente utilise les variables du DR7. On introduit le sinus local dans une variable intermédiaire pour restituer le quotient de Q50.

```python
def f(x):
    s = mt.sin(theta0) * mt.sqrt(1 - beta * x / h0)
    return s / mt.sqrt(1 - s**2)
```

Dans la boucle, l'affectation à compléter est celle de l'ordonnée, à la ligne 20 du DR7. Elle suit le calcul de l'abscisse suivante. La ligne 22 citée dans l'énoncé ajoute cette ordonnée à `Y`.

```python
x = X[n] + p
y = Y[n] + p * f(x)
```

Avec $N=200$, le dernier appel à la fonction de pente se fait en $x=200\ \mathrm m$, où le sinus local s'annule et où la pente vaut bien zéro.

### Q52
> [!INDICATION]
> Ne pas confondre le chemin suivi par l'onde avec une crête à un instant donné. Exploiter l'invariance selon $y$ pour disposer de plusieurs chemins voisins, sans refaire l'intégration numérique.

#### Solution

Une équiphase a pour normale le vecteur d'onde local. Sur le graphique, placer quelques points sur le rayon de Q51 et tracer en chacun une courte portion de crête **perpendiculaire** au rayon. Pour prolonger correctement ces portions, imaginer les rayons voisins obtenus par translation selon $Oy$ : un front doit les couper tous orthogonalement. Il ne s'agit donc pas, en général, de prolonger chaque petite portion par une droite sur toute la figure.

Sur le DR8, l'abscisse est $x$ et l'ordonnée est $y$, en mètres. À abscisse fixée, tous les rayons ont le même angle $\theta(x)$.

Leurs trajectoires ont pour pente $\tan\theta(x)$ et les crêtes ont donc pour pente $-\cot\theta(x)$. Le front passant par $(x_*,y_*)$ suit alors la courbe d'équation

$$y_{\text{crête}}(x)=y_*-\int_{x_*}^{x}\cot\theta(\xi)\,\mathrm d\xi.$$

On prend par exemple les points du rayon aux abscisses $55$, $115$ et $155\ \mathrm m$. En intégrant la pente de chaque front de part et d'autre de son point d'intersection, on trouve les points suivants à relier par trois courbes.

| Front | Points $(x,y)$ à relier, en mètres |
|---|---|
| Premier | (0, 138), (25, 127), (55, 108), (75, 92), (100, 68), (125, 37), (145, 6) |
| Deuxième | (95, 195), (115, 171), (140, 135), (160, 98), (180, 47), (190, 9) |
| Troisième | (155, 197), (165, 176), (175, 150), (185, 118), (195, 71), (199, 34), (200, 5) |

Près du rivage, $\theta\to0$. Les rayons deviennent presque horizontaux sur le graphique, les crêtes presque verticales, **parallèles aux isobathes $x=\mathrm{constante}$ et donc au rivage rectiligne du modèle**. La fréquence est conservée sur ce fond fixe. Comme la célérité diminue, la longueur d'onde diminue aussi. Sur la figure 6, on observe que les lignes d'écume se courbent et épousent de plus en plus l'orientation du littoral à son voisinage.

## Bilan

Trois méthodes se réutilisent au-delà de ce sujet :

- **En thermodynamique, construire les états avant les puissances.** Une vanne conserve $h$, une turbine idéale conserve $s$, un mélangeur conserve le débit massique total. Deux systèmes peuvent avoir le même état de sortie sans fournir le même travail.
- **Dans un problème d'interface, séparer volume, cinématique et dynamique.** L'incompressibilité donne les profils de potentiel, la cinématique les relie au déplacement, la pression relie les deux milieux. Garder le déplacement de la pression hydrostatique est indispensable pour retrouver la force de rappel.
- **Avant d'interpréter une figure d'onde, choisir ce qu'on suit.** Une crête avance à la vitesse de phase, une enveloppe étroite à la vitesse de groupe, et un rayon est normal au front. Cette distinction donne aussi bien le sens du tri des longueurs d'onde au large que l'orientation des crêtes près du rivage.
