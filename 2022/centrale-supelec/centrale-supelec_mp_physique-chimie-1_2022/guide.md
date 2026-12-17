# Centrale-Supélec MP — Physique-chimie 1 2022 · Corrigé guidé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | GPT-6.2 Astra | max · vitesse non renseignée | non renseignée | — |
| Révision | GPT-6.2 Sol | ultra · standard | 15/12/2026 | [voir le diff](https://github.com/knoel99/corriges-concours/commit/f14f2e60bc5ba27d85f5df2b058287465cac1e5c#diff-f9d4e63af6e89e90e1e40966b7667f6f19decb870e3663ad8508226683a981fd) |

## Présentation du sujet

L’épreuve « Centres de données » dure 4 heures, calculatrice autorisée. Ses 39 questions se répartissent en problèmes assez indépendants pour que l’on puisse reprendre le travail au début d’une sous-partie après un blocage.

| Questions | Problème posé | Outil décisif |
|---|---|---|
| Q1–Q8 | Quelle longueur donner à une ailette ? | Bilan local de puissance et conditions aux deux extrémités |
| Q9–Q11 | Quand l’air extérieur suffit-il à refroidir la salle ? | Bilan d’enthalpie d’un écoulement, puis comparaison des consommations |
| Q12–Q15 | Combien de temps un satellite est-il visible ? | Dynamique du mouvement circulaire et géométrie de l’horizon |
| Q16–Q30 | À quelles fréquences l’ionosphère transmet-elle l’onde ? | Équations de Maxwell, réponse inertielle des électrons, signe de $k^2$ |
| Q31–Q39 | Comment passer du lithium à la capacité d’une batterie ? | Équilibre de dissolution, demi-équations et loi de Faraday |

**Organisation possible.** Consacrer environ 70 minutes à la partie I, 25 minutes à l’orbite, 80 minutes aux ondes et 50 minutes à la chimie ; il reste 15 minutes pour contrôler signes et unités. Les questions sur le COP, le mouvement circulaire et la structure du lithium sont accessibles sans avoir résolu les questions de modélisation. Pour les ondes, fixer dès le début la convention de phase : elle détermine trois signes successifs, dans la conductivité, dans $k$ et dans le champ magnétique.

## Partie I — Refroidir les centres de données, quelques solutions techniques contemporaines

On suit d’abord la chaleur depuis le composant jusqu’à l’air. On change ensuite de système : c’est la salle entière qui doit céder de l’énergie à l’extérieur.

## I.A – À l’échelle des composants

### Q1
> [!INDICATION]
> Repérer la direction dans laquelle la température varie. Tester le signe de la loi en imaginant la base plus chaude que la pointe.

#### Solution

La loi de Fourier traduit le transport par conduction dans le solide : la densité de flux de chaleur est opposée au gradient de température. Ici, le modèle rend $T$ uniforme sur chaque disque perpendiculaire à l’axe, pas sur toute l’ailette. Le gradient n’a qu’une composante axiale :

$$\boxed{\vec j_Q=-\lambda\frac{\mathrm dT}{\mathrm dx}\,\vec u_x}$$

Si $T$ décroît en allant du composant vers la pointe, $T'<0$ et la chaleur est bien transportée vers $+x$. La grandeur obtenue est une puissance **par unité de surface**, et non une puissance.

### Q2
> [!INDICATION]
> Isoler une tranche. Distinguer ses deux faces droites, où intervient Fourier, de sa surface latérale, où intervient Newton.

> [!INDICATION]
> Orienter la puissance axiale dans le même sens aux deux abscisses, puis écrire « entrée moins sorties ». Ne développer qu’après avoir fait le bilan.

#### Solution

Notons $S=\pi a^2$ et $p=2\pi a$. À travers un disque normal à l’axe, la puissance comptée vers $+x$ est $\Phi(x)=-\lambda ST'(x)$. Sur la tranche, la différence entre entrée et sortie axiales alimente exactement la perte latérale : il n’y a ni production ni accumulation dans le solide.

$$\Phi(x)-\Phi(x+\mathrm dx)=hp\,\mathrm dx\,(T(x)-T_a)$$

En divisant par $\mathrm dx$ et en passant à la limite, on trouve $-\Phi'=hp(T-T_a)$. La substitution de la loi de Fourier donne

$$T''=\frac{hp}{\lambda S}(T-T_a)$$

Le rapport $hp/(\lambda S)$ est l’inverse du carré de la longueur caractéristique. Ainsi,

$$\boxed{\delta=\sqrt{\frac{\lambda a}{2h}}}$$

$$\boxed{T''-\frac{T}{\delta^2}=-\frac{T_a}{\delta^2}}$$

> [!METHODE]
> Garder $S$ et $p$ jusqu’à la fin rend le bilan réutilisable pour une ailette non cylindrique. La conduction utilise la section ; l’échange latéral, le périmètre multiplié par la longueur.

### Q3
> [!INDICATION]
> Comparer les puissances de mètre dans les unités de $\lambda$ et de $h$. Pour choisir le coefficient d’échange, revenir au rôle du ventilateur.

#### Solution

La conductivité thermique a pour unité $\mathrm{W\,m^{-1}\,K^{-1}}$ ; le coefficient d’échange a pour unité $\mathrm{W\,m^{-2}\,K^{-1}}$. Le rapport $\lambda/h$ est donc une longueur. Multiplié par $a$ puis pris sous une racine carrée, il redonne une longueur : l’équation de Q2 est homogène.

Avec $a=10^{-3}\ \mathrm m$ et **$h=300\ \mathrm{W\,m^{-2}\,K^{-1}}$**, car l’air est renouvelé,

$$\delta_{\rm Si}^2=\frac{148\times10^{-3}}{600}\ \mathrm{m^2}$$

$$\boxed{\delta_{\rm Si}\simeq1{,}57\times10^{-2}\ \mathrm m}$$

La décroissance de la température se joue donc à l’échelle du centimètre, non du millimètre.

### Q4
> [!INDICATION]
> Une condition peut porter sur une température, l’autre sur un flux. Demander, pour chaque extrémité, ce qui se trouve juste de l’autre côté.

#### Solution

À gauche, le composant est à température imposée et le contact est parfait : il n’y a pas de saut de température.

$$\boxed{T(0)=T_d}$$

À droite, la chaleur acheminée par conduction jusqu’à la pointe traverse la face terminale pour atteindre l’air. Sa normale sortante est $\vec u_x$. La conservation de l’énergie sur cette interface donne $-\lambda ST'(b)=hS(T(b)-T_a)$, soit

$$\boxed{-\lambda T'(b)=h(T(b)-T_a)}$$

> [!PIEGE]
> C’est l’air renouvelé qui est à $T_a$, pas nécessairement le disque terminal. Imposer $T(b)=T_a$ supprimerait la différence de température motrice de l’échange sur ce disque. Imposer $T'(b)=0$ reviendrait à l’isoler.

### Q5
> [!INDICATION]
> Retrancher une solution constante de l’équation non homogène. Quels sont les deux modes spatiaux de l’équation obtenue ?

> [!INDICATION]
> Si l’extrémité est repoussée très loin sur l’échelle caractéristique, remplacer la condition terminale par une condition à l’infini.

#### Solution

Posons $\theta(x)=T(x)-T_a$. L’équation devient $\theta''-\theta/\delta^2=0$, dont la solution générale est $A e^{-x/\delta}+B e^{x/\delta}$. Dans l’approximation d’une ailette semi-infinie, le deuxième terme est exclu : sinon la température divergerait à grande distance. Il reste à imposer $\theta(0)=T_d-T_a$, d’où

$$\boxed{T(x)\simeq T_a+(T_d-T_a)e^{-x/\delta}}$$

Ce raisonnement néglige l’effet de la pointe pour $b\gg\delta$ ; il ne prétend pas satisfaire exactement la condition convective en $b$. À cet endroit, l’écart de température est déjà très faible en valeur absolue.

Pour comparer à la figure 2, il faut changer **les deux axes**. À l’abscisse $X=x/b$ correspond l’ordonnée normalisée $\exp[-(b/\delta)X]$. Elle vaut 1 à l’origine, $1/e$ pour $X=\delta/b$ et presque 0 en bout d’ailette.

On lit bien environ $0{,}37$ à $X=0{,}2$ pour $b/\delta=5$, et à $X=0{,}1$ pour $b/\delta=10$. Les courbes à grand rapport $b/\delta$ concentrent donc la décroissance près de la base.

### Q6
> [!INDICATION]
> Quand la longueur diminue, commencer par estimer la température de toute l’ailette. Faire ensuite la liste des surfaces encore au contact de l’air.

#### Solution

Sur une longueur très petite devant $\delta$, le matériau de l’ailette oppose peu de résistance au transport axial. Quand $b$ tend vers zéro à matériau fixé, $T(x)$ reste voisin de $T_d$ partout. On peut alors intégrer la loi de Newton sans avoir besoin du profil détaillé : la surface d’échange est $2\pi ab+\pi a^2$ et

$$R_{\rm th}\simeq\frac{1}{h(2\pi ab+\pi a^2)}$$

Tous les matériaux conduisent alors assez bien pour que la limitation soit l’**échange avec l’air**. Dans la limite $b\to0$, la contribution latérale disparaît. Avec le rayon de $1\ \mathrm{mm}$ de la figure 3, il reste

$$\boxed{R_{\rm th}(0^+)=\frac{1}{300\pi(10^{-3})^2}\ \mathrm{K\,W^{-1}}\simeq1{,}06\times10^3\ \mathrm{K\,W^{-1}}}$$

Cette valeur correspond au plateau commun à gauche de la figure 3.

> [!PIEGE]
> « Presque isotherme » ne veut pas dire « surface latérale négligeable ». Si $a\ll b\ll\delta$, il faut garder $2\pi ab$. Le plateau numérique à gauche correspond à la limite formelle $b\to0$ du modèle, qui sort de l’hypothèse géométrique initiale $b\gg a$.

### Q7
> [!INDICATION]
> La puissance totale sortie par toutes les surfaces est aussi une puissance d’entrée sur une seule surface. Laquelle ?

#### Solution

En régime stationnaire, il suffit de connaître la dérivée du profil à la base. La puissance fournie par le composant est entièrement évacuée dans l’air :

$$\mathcal P=-\lambda S T'(0)$$

Pour une ailette longue, Q5 donne $T'(0)\simeq-(T_d-T_a)/\delta$. En divisant l’écart de température par cette puissance, on trouve

$$\boxed{R_{\rm th,\infty}=\frac{\delta}{\lambda S}}$$

Pour le silicium, $S=\pi\times10^{-6}\ \mathrm{m^2}$ et $\delta\simeq0{,}0157\ \mathrm m$, soit **$33{,}8\ \mathrm{K\,W^{-1}}$**. Ce deuxième plateau, contrairement à celui de Q6, dépend de $\lambda$.

> [!METHODE]
> Une vérification indépendante consiste à intégrer l’échange latéral de l’ailette infinie. L’intégrale de $e^{-x/\delta}$ de 0 à l’infini vaut $\delta$ : la surface latérale effectivement exploitée est $2\pi a\delta$.

### Q8
> [!INDICATION]
> Comparer les matériaux à la même longueur physique et non à la même valeur de $b/\delta$. Comparer ensuite la résistance de l’aluminium à sa propre limite d’ailette longue.

> [!INDICATION]
> Pour vérifier la lecture de l’abaque, écrire la solution en sinus et cosinus hyperboliques avec l’origine des arguments à la pointe. Pour dimensionner l’ensemble, chercher la puissance d’une seule ailette à la température maximale admissible.

#### Solution

Pour l’aluminium, la longueur caractéristique vaut $1{,}99\ \mathrm{cm}$. Une ailette de $2\ \mathrm{cm}$ correspond à $b/\delta\simeq1$. Sur la figure 3, on lit environ $35\ \mathrm{K\,W^{-1}}$ à cette abscisse, à comparer au plateau de l’aluminium vers $27\ \mathrm{K\,W^{-1}}$.

À même longueur, les abscisses du silicium et de l’acier sont respectivement proches de $1{,}3$ et $2{,}2$. On lit environ $40$ et $60\ \mathrm{K\,W^{-1}}$.

On peut vérifier la lecture avec $s=b/\delta$ et $\beta=h\delta/\lambda$. En partant de la pointe, la condition de Q4 est satisfaite par

$$T(x)-T_a=A\left[\cosh\frac{b-x}{\delta}+\beta\sinh\frac{b-x}{\delta}\right]$$

En $x=b$, l’écart vaut en effet $A$ et la dérivée vaut $-A\beta/\delta$. À la base, on divise la valeur de cet écart par $-\lambda ST'(0)$ ; l’inconnue $A$ s’élimine :

$$R_{\rm th}(b)=\frac{\delta}{\lambda S}\frac{1+\beta\tanh s}{\tanh s+\beta}$$

Pour l’aluminium, cela donne **$34{,}5\ \mathrm{K\,W^{-1}}$**, contre $39{,}1$ pour le silicium et $59{,}4\ \mathrm{K\,W^{-1}}$ pour l’acier, à longueur égale. L’aluminium est donc le plus favorable des trois. Sa résistance limite est $26{,}7\ \mathrm{K\,W^{-1}}$ : avec $2\ \mathrm{cm}$, on dispose déjà, à écart de température fixé, d’une fraction $26{,}7/34{,}5\simeq77\,\%$ de la puissance limite. Allonger davantage apporte de moins en moins pour chaque centimètre ajouté.

L’air doit arriver à une température $T_a<60\,^\circ\mathrm C$ pour que le composant puisse lui céder de la chaleur à la température maximale admissible. Chaque ailette peut alors évacuer au plus $(60\,^\circ\mathrm C-T_a)/R_{\rm th}(b)$. Les puissances s’ajoutent, puisque toutes les ailettes voient le même écart de température. Le nombre minimal dans ce modèle est

$$\boxed{N_{\min}=\left\lceil\frac{200\ \mathrm W}{(60\,^\circ\mathrm C-T_a)/R_{\rm th}(b)}\right\rceil}$$

Il n’y a pas de $T_a$ imposé pour cette question. **Si l’air arrive à $35\,^\circ\mathrm C$**, température limite envisagée pour la salle dans la sous-partie suivante, chaque ailette évacue environ $0{,}725\ \mathrm W$ et il en faut **environ 276**. Les disques de base occuperaient déjà environ $8{,}7\ \mathrm{cm^2}$ sans aucun intervalle. Un dissipateur réel doit aussi répartir la chaleur et laisser passer l’air ; le comptage d’ailettes indépendantes ne règle pas ces deux problèmes.

## I.B – À l’échelle des locaux

La grandeur à comparer dans cette sous-partie est la puissance thermique à extraire. La facture, elle, porte sur l’énergie **électrique** utilisée pour assurer cette extraction.

### Q9
> [!INDICATION]
> Identifier laquelle des deux énergies figurant dans le COP est donnée en $\mathrm{kW\,h}$ par jour.

#### Solution

Les serveurs apportent quotidiennement $100\ \mathrm{kW\,h}$ de chaleur à la salle. Pour maintenir sa température sans autre apport ni perte, il faut extraire cette énergie. Le COP frigorifique est l’énergie thermique extraite divisée par l’énergie électrique consommée. L’électricité achetée par an est donc

$$E_{\rm el,an}=365\,\frac{100}{3}\ \mathrm{kW\,h}$$

Cela représente environ $12\,200\ \mathrm{kW\,h}$. À 0,17 € le kilowattheure, le coût annuel de refroidissement est **environ 2 070 €**.

> [!PIEGE]
> Les $100\ \mathrm{kW\,h}$ sont déjà une énergie journalière. On ne multiplie pas ce nombre par 24. C’est pour obtenir une puissance moyenne en kilowatts que l’on divisera par 24.

### Q10
> [!INDICATION]
> Introduire la masse molaire moyenne de l’air dans la loi des gaz parfaits. Convertir le débit de volume avant de le multiplier par la masse volumique.

#### Solution

Un modèle suffisant pour l’air sec est le mélange molaire 80 % $\mathrm{N_2}$, 20 % $\mathrm{O_2}$. Les molécules ont respectivement pour masses molaires 28 et $32\ \mathrm{g\,mol^{-1}}$. Le mélange a donc pour masse molaire $M_{\rm air}\simeq0{,}0288\ \mathrm{kg\,mol^{-1}}$.

Dans $pV=nRT$, remplacer $n$ par $m/M_{\rm air}$ fait apparaître $m/V$. À la pression atmosphérique usuelle $1{,}013\times10^5\ \mathrm{Pa}$ et à $308{,}15\ \mathrm K$, on trouve

$$\boxed{\rho_{\rm air}=\frac{pM_{\rm air}}{RT_{\max}}\simeq1{,}14\ \mathrm{kg\,m^{-3}}}$$

Le ventilateur brasse $830/3600\simeq0{,}231\ \mathrm{m^3}$ chaque seconde. La masse correspondante par seconde vaut

$$\boxed{D_m=\rho_{\rm air}D_v\simeq0{,}263\ \mathrm{kg\,s^{-1}}}$$

### Q11
> [!INDICATION]
> Modéliser la pièce comme un système ouvert : à même débit de masse, l’air sortant emporte plus d’enthalpie que l’air entrant si la salle est plus chaude que l’extérieur.

> [!INDICATION]
> Trouver d’abord le seuil de température extérieure pour une salle à la limite admissible. Sur le relevé, une journée peut compter pour 24 heures, pour zéro heure ou pour une fraction de journée.

#### Solution

**Bilan thermique.** On suppose les serveurs à puissance constante, l’air de sortie à la température de la salle et les parois sans apport thermique notable. Le volume de la pièce est renouvelé en $25/830\ \mathrm h$, soit environ 108 s : à l’échelle de variation de la température extérieure, un calcul quasi stationnaire est raisonnable pour l’air seul.

Pour un gaz parfait diatomique, la capacité thermique molaire à pression constante vaut $7R/2$. Ainsi $c_p\simeq1{,}01\ \mathrm{kJ\,kg^{-1}\,K^{-1}}$. À la température maximale admissible, l’air peut emporter la puissance

$$P_{\text{évac}}=D_m c_p(T_{\max}-T_{\rm ext})$$

Les serveurs fournissent $P_s=100/24\simeq4{,}17\ \mathrm{kW}$. Il faut que $P_{\text{évac}}$ soit au moins aussi grande que $P_s$. Le produit $D_m c_p$ est d’environ $265\ \mathrm{W\,K^{-1}}$ : il faut donc près de 16 degrés d’écart, pas simplement un air un peu plus frais que la salle.

$$\boxed{T_{\rm ext}\leq T_* = T_{\max}-\frac{P_s}{D_m c_p}\simeq19{,}3\,^\circ\mathrm C}$$

Si toute la puissance du ventilateur chauffe l’air à l’intérieur de la salle, remplacer $P_s$ par $P_s+\mathcal P_v$ donne environ $19{,}1\,^\circ\mathrm C$ ; la précision du modèle ne justifie pas une distinction plus fine.

**Exploitation d’un relevé de minima et maxima.** Tracer l’horizontale $T=T_*$. Pour le jour $j$, notons $L_j$ le minimum et $U_j$ le maximum. Une estimation consiste à faire varier la température linéairement entre ces extrêmes à la montée comme à la descente. La fraction du jour pendant laquelle le ventilateur suffit est alors

$$
f_j=\begin{cases}
1 & U_j\leq T_*\\
0 & L_j>T_*\\
(T_*-L_j)/(U_j-L_j) & L_j\leq T_*<U_j
\end{cases}
$$

Le nombre d’heures annuel de free-cooling est estimé par $H=24\sum_j f_j$. Cette méthode inclut le fonctionnement nocturne lors des journées mixtes. Sans modèle intrajournalier, on peut encore encadrer la durée en comptant les journées entièrement favorables, puis toutes les journées au moins partiellement favorables.

En appliquant cette règle aux deux courbes de la figure 4, on obtient environ 150 journées équivalentes de novembre à mars, 71 pour avril, mai et octobre réunis, et 13 de juin à septembre. Le fonctionnement est donc presque continu de novembre à mars et fréquent en avril, mai et octobre. De juin à septembre, il se concentre sur les heures fraîches. Le total estimé est de **234 journées équivalentes**, soit environ **5 600 heures** sur l’année.

**Économie.** Pendant chacune de ces heures, la climatisation, qui aurait absorbé $P_s/3$, est arrêtée ; le ventilateur consomme $0{,}060\ \mathrm{kW}$. Pour $H$ exprimé en nombre d’heures :

$$\boxed{G=0{,}17\left(\frac{100}{24\times3}-0{,}060\right)H\ \text{euros}\simeq0{,}226\,H\ \text{euros}}$$

Le gain vaut donc **5,42 € par journée équivalente**, soit environ **1 300 € sur l’année 2021**. Le résultat dépend du modèle de variation de la température entre les extrêmes journaliers.

## Partie II — Délocaliser les centres de données, une solution d’avenir ?

La mécanique impose des fenêtres de visibilité ; le plasma impose une condition de fréquence. Ces deux limitations d’une liaison radio ne sont pas de même nature.

## II.A – De la difficulté d’une communication directe

### Q12
> [!INDICATION]
> Projeter la dynamique dans la direction de la vitesse. La symétrie sphérique de la Terre fixe la direction de la force.

#### Solution

À l’extérieur de la Terre sphérique, la force de gravitation est dirigée selon $-\vec u_r$. Sur un cercle, la vitesse est tangentielle. La projection de la dynamique selon $\vec u_\theta$ donne donc

$$m_S r\ddot\theta=0$$

Le rayon $r$ est fixe et non nul : $\dot\theta$ est constant. La norme de la vitesse vaut $r|\dot\theta|$, elle est donc **constante**. La direction de la vitesse, elle, tourne.

### Q13
> [!INDICATION]
> Exploiter maintenant la projection radiale. Mesurer la distance gravitationnelle depuis le centre de la Terre.

#### Solution

Dans le référentiel géocentrique galiléen, l’accélération centripète a pour norme $v_0^2/r$. C’est la gravitation seule qui la produit :

$$m_S\frac{v_0^2}{r}=\frac{GM_Tm_S}{r^2}$$

La masse du satellite s’élimine. Le rayon orbital est $R_T+h$, d’où

$$\boxed{v_0=\sqrt{\frac{GM_T}{R_T+h}}}$$

> [!PIEGE]
> Le rayon du cercle n’est pas l’altitude. Utiliser $h$ seul dans le dénominateur conduirait aussi à une circonférence erronée à la question suivante.

### Q14
> [!INDICATION]
> Convertir l’altitude dans la même unité que le rayon terrestre. Pour la période, quelle distance le satellite parcourt-il au cours d’un tour ?

#### Solution

On a $r=6{,}40\times10^6+0{,}650\times10^6=7{,}05\times10^6\ \mathrm m$. Le paramètre gravitationnel $GM_T$ vaut environ $3{,}98\times10^{14}\ \mathrm{m^3\,s^{-2}}$. Q13 donne alors **$v_0\simeq7{,}52\times10^3\ \mathrm{m\,s^{-1}}$**.

Un tour représente $2\pi r$ à cette vitesse. On en déduit

$$T_0=2\pi\sqrt{\frac{r^3}{GM_T}}$$

$$\boxed{T_0\simeq5{,}89\times10^3\ \mathrm s\simeq98{,}2\ \mathrm{min}}$$

Cette échelle de temps est cohérente avec la somme des durées d’ombre et d’éclairement données en fin de sujet.

### Q15
> [!INDICATION]
> Pour tester une affirmation d’impossibilité, choisir un passage favorable : la station est sur la trace de l’orbite et le satellite passe au zénith.

> [!INDICATION]
> Au lever et au coucher du satellite, construire le triangle formé par la station, le centre de la Terre et le satellite. Quel segment est tangent à la Terre ?

#### Solution

Notons $A$ la station et $M$ le satellite. On néglige la rotation de la Terre pendant un passage et on autorise une visée jusqu’à l’horizon géométrique. Dans le plan de l’orbite, la droite de visée limite est la tangente en $A$, perpendiculaire à $OA$. L’angle $\alpha=\widehat{AOM}$ à cet instant vérifie

$$\cos\alpha=\frac{OA}{OM}=\frac{R_T}{R_T+h}$$

Au zénith, cet angle est nul ; au coucher il reprend la valeur $\alpha$ de l’autre côté de la verticale. L’arc orbital visible a donc pour longueur $2(R_T+h)\alpha$, et non $2R_T\alpha$. Sa durée de parcours est

$$\Delta t_{\max}=\frac{2(R_T+h)\alpha}{v}$$

L’article parle de **l’ISS à 400 km**. Avec les valeurs de l’article, le demi-angle vaut $0{,}345\ \mathrm{rad}$ ; l’arc mesure environ $4\,690\ \mathrm{km}$, parcourus en **un peu plus de 10 minutes**. Pour le satellite du problème à $650\ \mathrm{km}$, le même calcul avec la vitesse de Q14 donne **13,5 minutes**.

La visibilité géométrique ne garantit pas une liaison exploitable jusqu’à l’horizon. Un passage éloigné du zénith, le relief ou une antenne imposant une élévation minimale modifient la durée. Le calcul réfute l’idée d’une **limite universelle d’une minute due à la vitesse** ; il confirme bien l’intérêt de relais pour communiquer au-delà de chaque passage.

## II.B – Communication avec les satellites relais

## II.B.1) Propagation dans le vide

Pour les questions suivantes, un soulignement désigne la représentation complexe, et la grandeur physique est sa partie réelle. On conserve partout la phase $\omega t-kx$ de l’énoncé.

### Q16
> [!INDICATION]
> Pour éliminer le champ magnétique, appliquer un rotationnel à la loi de Faraday. Utiliser ensuite la loi de Maxwell-Ampère et l’identité du formulaire.

#### Solution

Les deux équations portant sur les divergences et les deux équations de couplage sont

$$
\begin{aligned}
\nabla\cdot\vec E&=\rho/\varepsilon_0\\
\nabla\cdot\vec B&=0\\
\nabla\times\vec E&=-\partial_t\vec B\\
\nabla\times\vec B&=\mu_0\vec j+\mu_0\varepsilon_0\partial_t\vec E
\end{aligned}
$$

Sans sources, $\rho=0$ et $\vec j=\vec 0$. D’une part, le double rotationnel de $\vec E$ vaut $-\Delta\vec E$, puisque le gradient de sa divergence est nul. D’autre part, en prenant la dérivée temporelle de la dernière équation :

$$\nabla\times(\nabla\times\vec E)=-\mu_0\varepsilon_0\partial_t^2\vec E$$

L’identification donne l’équation de d’Alembert avec $c^2=1/(\mu_0\varepsilon_0)$ :

$$\boxed{\Delta\vec E-\frac{1}{c^2}\partial_t^2\vec E=\vec 0}$$

### Q17
> [!INDICATION]
> Appliquer chaque dérivée au facteur exponentiel, puis examiner si toutes les fréquences ont la même vitesse de phase.

#### Solution

Dans l’onde plane proposée, dériver selon $x$ revient à multiplier par $-ik$, et dériver selon $t$ par $i\omega$. Dans l’équation de propagation, on obtient donc

$$\left(-k^2+\frac{\omega^2}{c^2}\right)\underline{\vec E}=\vec 0$$

Pour un champ non nul, **$k^2=\omega^2/c^2$**. Pour la propagation vers les $x$ croissants à pulsation positive, on choisit $k=\omega/c$. Comme $\omega/k=c$ ne dépend pas de la pulsation, **le vide est non dispersif**.

### Q18
> [!INDICATION]
> Utiliser l’équation de Maxwell qui couple $\nabla\times\vec E$ à la dérivée du champ magnétique. Vérifier la direction par un produit vectoriel.

#### Solution

La loi de Faraday sur l’onde complexe s’écrit

$$-ik\vec u_x\times\underline{\vec E}=-i\omega\underline{\vec B}$$

Les signes moins se simplifient. Comme $\vec u_x\times\vec u_y=\vec u_z$ et $k/\omega=1/c$, il vient

$$\boxed{\underline{\vec B}=\frac{E_0}{c}e^{i(\omega t-kx)}\,\vec u_z}$$

Les champs sont transverses et en phase. Le trièdre formé de $\vec E$, $\vec B$ et de la direction de propagation est direct.

> [!METHODE]
> La relation issue de Faraday, $\underline{\vec B}=(k/\omega)\vec u_x\times\underline{\vec E}$, restera valable dans le plasma. C’est le remplacement de $k/\omega$ par $1/c$ qui est propre au vide.

## II.B.2) Propagation dans le plasma

La stratégie consiste à relier d’abord la vitesse des charges à $\vec E$, puis le courant à $\vec E$. Ce courant devient une source dans les équations de Maxwell.

### Q19
> [!INDICATION]
> Comparer les amplitudes des deux termes de la force de Lorentz, en majorant le produit vectoriel par le produit des normes.

#### Solution

La force électrique a pour amplitude $|q|E$. L’ordre de grandeur de la partie magnétique est au plus $|q|vB$. Avec le rapport $E/B$ assimilé à celui du vide pour cette estimation, on obtient

$$\frac{|q|vB}{|q|E}\simeq\frac{v}{c}$$

Les particules étant non relativistes, ce rapport est très petit. On peut donc **négliger la force magnétique dans l’équation du mouvement**. Il s’agit d’une comparaison en amplitudes, non d’une division des champs instantanés aux instants où l’un d’eux s’annule.

### Q20
> [!INDICATION]
> Écrire l’équation du mouvement pour une charge algébrique $q$ avant de particulariser à l’électron et au cation.

#### Solution

Dans l’approximation de l’énoncé, $m\partial_t\vec v=q\vec E$. Pour la composante harmonique, l’intégration temporelle revient à diviser par $i\omega$. Ainsi $\underline{\vec v}=q\underline{\vec E}/(i m\omega)$. Or $1/i=-i$. Pour l’électron, le signe de sa charge compense ce signe moins :

$$\boxed{\underline{\vec v}_e=\frac{ie}{m_e\omega}\underline{\vec E}}$$

Le cation, de charge $+e$, a pour vitesse

$$\boxed{\underline{\vec v}_c=-\frac{ie}{m_c\omega}\underline{\vec E}}$$

Les vitesses oscillent en opposition de phase. Le rapport de leurs amplitudes, $v_c/v_e=m_e/m_c$, est très inférieur à 1. La plus grande inertie du cation réduit l’amplitude de sa réponse, pas sa fréquence.

### Q21
> [!INDICATION]
> Écrire le courant de chaque espèce comme le produit de sa densité de charge par sa vitesse. Ne faire l’approximation sur les masses qu’après la somme.

#### Solution

La densité totale de charge serait suffisante pour calculer le courant si toutes les charges avaient la même vitesse. Ce n’est pas le cas ici : les électrons et les cations se déplacent en sens contraires. Il faut sommer séparément :

$$\underline{\vec j}=n_c e\underline{\vec v}_c-n_e e\underline{\vec v}_e$$

Avec les vitesses de Q20, les deux contributions au courant sont **en phase**. L’égalité $n_c=n_e$ conduit à

$$\underline{\vec j}=-i\frac{n_e e^2}{\omega}\left(\frac{1}{m_e}+\frac{1}{m_c}\right)\underline{\vec E}$$

Le deuxième terme de la parenthèse est négligeable. Par identification à $\underline{\vec j}=\gamma\underline{\vec E}$ :

$$\boxed{\gamma\simeq-i\frac{n_e e^2}{m_e\omega}}$$

> [!PIEGE]
> La neutralité signifie $\sum n_jq_j=0$, et non $\sum n_jq_j\vec v_j=\vec 0$. Une charge totale nulle est compatible avec un courant non nul.

### Q22
> [!INDICATION]
> Quel terme de la force de Lorentz peut travailler ? Pour la moyenne du produit, utiliser le conjugué indiqué dans le formulaire.

#### Solution

La force magnétique est perpendiculaire à la vitesse, donc de puissance nulle. Pour la population électronique, la puissance électrique par unité de volume est $p_e=\vec j_e\cdot\vec E$. Sa moyenne vaut

$$\langle p_e\rangle=\tfrac12\operatorname{Re}\bigl(\underline{\vec j}_e\cdot\underline{\vec E}^{\,*}\bigr)$$

Or $\underline{\vec j}_e=\gamma_e\underline{\vec E}$, avec $\gamma_e=-i n_e e^2/(m_e\omega)$. Le produit à moyenner a pour facteur complexe $\gamma_e|\underline{\vec E}|^2$, imaginaire pur. Par conséquent,

$$\boxed{\langle p_e\rangle=0\ \mathrm{W\,m^{-3}}}$$

Le champ accélère puis ralentit les électrons. Il leur fournit momentanément de l’énergie, mais ne produit pas d’échauffement moyen dans ce modèle sans collisions.

### Q23
> [!INDICATION]
> Reprendre le double rotationnel de Q16. Quel terme que l’on avait annulé dans le vide faut-il maintenant conserver ?

> [!INDICATION]
> Pour éliminer le courant, c’est sa dérivée temporelle qui est nécessaire. On peut la déduire directement de l’équation du mouvement de l’électron.

#### Solution

La neutralité permet toujours d’écrire $\nabla\cdot\vec E=0$. Cette fois, la loi de Maxwell-Ampère contient le courant de Q21. En prenant le rotationnel de la loi de Faraday, on trouve

$$-\Delta\vec E=-\mu_0\partial_t\vec j-\mu_0\varepsilon_0\partial_t^2\vec E$$

Dans l’approximation des cations immobiles, $\vec j=-n_e e\vec v_e$. Comme $n_e$ est constant et que $m_e\partial_t\vec v_e=-e\vec E$, on a

$$\partial_t\vec j=\frac{n_e e^2}{m_e}\vec E$$

Il en résulte, après multiplication par $c^2$ et réarrangement,

$$\boxed{\partial_t^2\vec E-c^2\Delta\vec E+\frac{n_e e^2}{m_e\varepsilon_0}\vec E=\vec 0}$$

L’équation est linéaire et s’applique au champ réel comme à sa représentation complexe. Par rapport au vide, elle comporte un terme proportionnel au champ lui-même, pas à sa dérivée première : la réponse des électrons est inertielle, non résistive.

### Q24
> [!INDICATION]
> Remplacer les dérivées par les multiplicateurs de l’onde plane. Regrouper les termes ayant la dimension d’une pulsation au carré.

#### Solution

L’équation de Q23, divisée par le facteur commun de l’onde, donne

$$-\omega^2+c^2 k^2+\frac{n_e e^2}{m_e\varepsilon_0}=0$$

Le dernier terme est positif et homogène à $\mathrm{s^{-2}}$. En définissant la **pulsation plasma**

$$\boxed{\omega_p=\sqrt{\frac{n_e e^2}{m_e\varepsilon_0}}}$$

on obtient la relation de dispersion

$$\boxed{k^2=\frac{\omega^2-\omega_p^2}{c^2}}$$

C’est le signe de la différence de carrés, et non le signe de la conductivité, qui sépare ici les deux régimes spatiaux.

### Q25
> [!INDICATION]
> Lorsque le carré d’un nombre d’onde est réel négatif, deux racines sont possibles. Insérer chacune dans le facteur spatial de l’onde pour choisir celle qui décroît.

> [!INDICATION]
> Conserver le nombre d’onde complexe dans la relation de Faraday jusqu’au moment de prendre la partie réelle de $\vec B$.

#### Solution

Pour $\omega<\omega_p$, le nombre d’onde est imaginaire pur. Le facteur spatial est $e^{-ikx}$ : si $k=k'+ik''$, son module est $e^{k''x}$. La solution retenue dans le demi-espace $x>0$ a donc $k''<0$ :

$$k=-i\frac{\sqrt{\omega_p^2-\omega^2}}{c}$$

On définit $\delta_p$ comme la distance sur laquelle l’amplitude est divisée par le nombre d’Euler :

$$\boxed{\delta_p=\frac{c}{\sqrt{\omega_p^2-\omega^2}}}$$

Ainsi $k=-i/\delta_p$ et $\underline E_y=E_0 e^{-x/\delta_p}e^{i\omega t}$. Pour le champ magnétique, $\underline B_z=(k/\omega)\underline E_y$. La partie réelle de $-i e^{i\omega t}$ est **$+\sin(\omega t)$**. Les champs physiques sont donc

$$\boxed{\vec E=E_0 e^{-x/\delta_p}\cos(\omega t)\,\vec u_y}$$

$$\boxed{\vec B=\frac{E_0}{\omega\delta_p} e^{-x/\delta_p}\sin(\omega t)\,\vec u_z}$$

> [!PIEGE]
> Changer de convention de phase au milieu du calcul donnerait une croissance en $x$ ou inverserait le signe de $B_z$. Une vérification rapide consiste à tester $\partial_x E_y=-\partial_t B_z$ avec les deux champs réels.

### Q26
> [!INDICATION]
> Figer l’instant : toute la dépendance temporelle devient alors un simple coefficient multiplicatif devant la fonction de $x$.

#### Solution

À un instant $t_0$, les deux composantes $E_y$ et $B_z$ ont la même forme spatiale. Pour l’une ou l’autre composante $Y$ non nulle à la surface, le tracé réduit est le suivant :

| $x/\delta_p$ | $0$ | $1$ | $2$ | $3$ | $+\infty$ |
|---|---:|---:|---:|---:|---:|
| $Y(x,t_0)/Y(0,t_0)$ | $1$ | $0{,}368$ | $0{,}135$ | $0{,}050$ | $0$ |

Les points se placent sur l’exponentielle décroissante.

```text
Y(x,t₀)/Y(0,t₀)
  1 ●
    │╲
    │ ╲
1/e │   ╲●╲
    │       ╰──────
  0 └────┬────────────→ x/δₚ
    0    1
```

Pour obtenir les **deux profils signés**, multiplier les ordonnées par $E_0\cos(\omega t_0)$ pour $E_y$, par $E_0\sin(\omega t_0)/(\omega\delta_p)$ pour $B_z$. Un coefficient négatif retourne la courbe sous l’axe ; un coefficient nul l’aplatit sur l’axe entier.

Au cours du temps, les profils ne se déplacent pas. À $t=0$, seul le champ électrique est non nul ; un quart de période plus tard, seul le champ magnétique l’est. Un quart de période encore plus tard, le profil électrique réapparaît avec le signe opposé. **Tous les points oscillent avec la même phase pour un champ donné ; les deux champs sont en quadrature temporelle.**

### Q27
> [!INDICATION]
> La direction de $\vec E\times\vec B$ est axiale. Reste à déterminer si sa composante selon cet axe garde le même signe au cours du temps.

#### Solution

Le vecteur de Poynting vaut $\vec E\times\vec B/\mu_0$. Avec les champs de Q25, le produit temporel est $\cos(\omega t)\sin(\omega t)$. Il change de signe tous les quarts de la période de l’onde :

$$\vec\Pi(x,t)=\frac{E_0^2}{2\mu_0\omega\delta_p}e^{-2x/\delta_p}\sin(2\omega t)\,\vec u_x$$

L’intégrale du sinus sur une période est nulle :

$$\boxed{\langle\vec\Pi\rangle=\vec 0}$$

L’onde est **évanescente** : elle pénètre dans le plasma mais n’y transporte pas de puissance moyenne vers $+x$. La décroissance de son amplitude ne traduit pas une dissipation par effet Joule ; la puissance moyenne cédée aux électrons était nulle en Q22.

### Q28
> [!INDICATION]
> Refaire la sélection de la racine avec le nouveau signe de $k^2$. Examiner le déphasage de $\vec B$ par rapport à $\vec E$ avant de calculer la puissance.

#### Solution

Pour $\omega>\omega_p$, $k^2$ est positif. La condition $k'\geq0$ et la propagation vers $+x$ sélectionnent

$$\boxed{k=\frac{\sqrt{\omega^2-\omega_p^2}}{c}}$$

Il n’y a pas de partie imaginaire, donc pas de décroissance exponentielle. Le facteur $k/\omega$ est réel positif dans la relation de Faraday. Avec $\psi=\omega t-kx$, les parties réelles sont

$$\boxed{\vec E=E_0\cos\psi\,\vec u_y}$$

$$\boxed{\vec B=\frac{kE_0}{\omega}\cos\psi\,\vec u_z}$$

Cette fois, la composante axiale de $\vec E\times\vec B$ est proportionnelle à $\cos^2\psi$ ; la moyenne du carré vaut $1/2$. On obtient

$$\boxed{\langle\vec\Pi\rangle=\frac{kE_0^2}{2\mu_0\omega}\,\vec u_x}$$

À amplitude électrique donnée, la puissance transportée tend vers zéro lorsqu’on s’approche de la coupure par fréquences supérieures.

### Q29
> [!INDICATION]
> Une première vitesse décrit une surface de phase constante. L’autre s’obtient en différentiant la relation de dispersion.

> [!INDICATION]
> Pour le tracé, réduire les axes avec $c$ et $\omega_p$. Examiner la limite à la coupure et celle des très hautes fréquences.

#### Solution

Suivre une phase $\omega t-kx$ constante donne $v_\varphi=\omega/k$. Pour la vitesse de groupe, dérivons $\omega^2=\omega_p^2+c^2k^2$ à densité électronique fixée :

$$2\omega\frac{\mathrm d\omega}{\mathrm dk}=2c^2k$$

Les deux vitesses s’écrivent donc

$$\boxed{v_\varphi=\frac{c}{\sqrt{1-(\omega_p/\omega)^2}}}$$

$$\boxed{v_g=c\sqrt{1-(\omega_p/\omega)^2}}$$

Voici les éléments du tracé sur le domaine propagatif, avec $u=\omega/\omega_p$ :

| Abscisse $u$ | $1^+$ | $2/\sqrt3$ | $\sqrt2$ | $2$ | $u\to+\infty$ |
|---|---:|---:|---:|---:|---:|
| Courbe supérieure $v_\varphi/c$ | $+\infty$ | $2$ | $1{,}414$ | $1{,}155$ | $1^+$ |
| Courbe inférieure $v_g/c$ | $0$ | $0{,}5$ | $0{,}707$ | $0{,}866$ | $1^-$ |

La branche de $v_\varphi/c$ décroît et possède une asymptote verticale en $u=1$. La branche de $v_g/c$ croît à partir de $(1,0)$ en limite. Les deux tendent vers l’horizontale d’ordonnée 1. Le contrôle $v_gv_\varphi=c^2$ vaut en tout point des deux courbes à même abscisse.

```text
v/c ↑  ╲
    │   ╲
    │    ╰───────────  vφ/c
  1 ├┄┄┄┄┄┄┄┄┄┄┄┄┄┄┄┄┄
    │     ╭──────────  vg/c
    │   ╭─╯
  0 └───●─────────────→ ω/ωₚ
        1
```


**Le plasma est dispersif**, puisque les différentes composantes fréquentielles n’ont pas la même vitesse de phase. Le déplacement d’une crête d’une sinusoïde infinie à $v_\varphi>c$ ne constitue pas un transport supraluminique d’information. Pour un paquet étroit en fréquence dans ce modèle, l’enveloppe avance à $v_g<c$.

### Q30
> [!INDICATION]
> Une onde qui traverse plusieurs couches doit satisfaire la condition de propagation dans chacune d’elles. Chercher sur le profil la couche la plus contraignante, pas seulement la densité au niveau du satellite.

#### Solution

À l’altitude $z$, il faut localement $\omega>\omega_p(z)$. La pulsation plasma croît avec la racine carrée de la densité électronique. Pour une émission à un instant donné, on prend donc le maximum de $n_e$ le long du trajet ; pour un fonctionnement à toute heure, le maximum sur l’ensemble des profils pertinents. Le seuil en fréquence, à dépasser, est

$$\boxed{f_{\min}=\frac{1}{2\pi}\sqrt{\frac{n_{e,\max}e^2}{m_e\varepsilon_0}}}$$

L’application numérique des constantes peut être faite avant la lecture graphique. Si l’on entre la valeur numérique de $n_{e,\max}$ en $\mathrm{m^{-3}}$ :

$$\frac{f_{\min}}{\mathrm{Hz}}\simeq8{,}98\sqrt{\frac{n_{e,\max}}{\mathrm{m^{-3}}}}$$

Le pic le plus élevé de la figure 6 est celui du profil de jour, vers $300\ \mathrm{km}$ d’altitude. L’axe des densités est logarithmique. Le pic se situe aux trois quarts environ de la graduation allant de $10^{12}$ à $10^{13}\ \mathrm{m^{-3}}$, ce qui donne $n_{e,\max}\simeq6\times10^{12}\ \mathrm{m^{-3}}$. Ainsi,

$$\boxed{f_{\min}\simeq8{,}98\sqrt{6}\ \mathrm{MHz}\simeq22\ \mathrm{MHz}}$$

Cette fréquence appartient au domaine des **ondes radio**, dans la bande HF (ondes courtes, de 3 à $30\ \mathrm{MHz}$).

> [!PIEGE]
> Vérifier l’unité de densité avant l’application numérique : une densité donnée par centimètre cube doit être multipliée par $10^6$ pour être exprimée par mètre cube. Ne pas confondre non plus la pulsation en $\mathrm{rad\,s^{-1}}$ et la fréquence en hertz.

## II.C – Disposer d’une source d’énergie

On passe de l’atome isolé à l’équilibre de dissolution d’un sel, puis à deux solides d’insertion. Dans la batterie, la conservation de l’élément lithium et celle de la charge permettent de contrôler chaque équation.

## II.C.1) L’élément lithium

### Q31
> [!INDICATION]
> Dans l’écriture d’un isotope, distinguer le nombre de nucléons du numéro atomique. C’est ce dernier qui fixe le nombre d’électrons de l’atome neutre.

#### Solution

Pour ${}^{7}_{3}\mathrm{Li}$, le noyau porte trois charges élémentaires positives. On place donc trois électrons dans les orbitales par ordre d’énergie croissante : deux dans $1s$, puis un dans $2s$.

$$\boxed{\mathrm{Li}:1s^2\,2s^1}$$

La couche de valence de type $ns^1$ place le lithium, dans la deuxième période, parmi les **métaux alcalins**. Le nombre de masse 7 ne modifie pas ce classement.

### Q32
> [!INDICATION]
> Comparer le nombre d’électrons à céder ou à capter pour atteindre la configuration électronique d’un gaz noble.

#### Solution

Il suffit au lithium de perdre son électron $2s$ pour conserver une couche $1s^2$ pleine, celle de l’hélium. Il forme donc facilement **$\mathrm{Li^+}$**. La transformation $\mathrm{Li}\to\mathrm{Li^+}+e^-$ est une oxydation : le lithium fournit l’électron qui peut réduire une autre espèce. C’est en ce sens qu’il est **réducteur**.

## II.C.2) Obtention du lithium

### Q33
> [!INDICATION]
> Séparer les ions du cristal sans modifier l’ion carbonate. Contrôler simultanément les atomes et la charge totale.

#### Solution

Le carbonate est $\mathrm{CO_3^{2-}}$. Il faut deux ions lithium monovalents pour lui associer une charge totale nulle. La dissolution est l’équilibre

$$\boxed{\mathrm{Li_2CO_3(s)}\rightleftharpoons2\,\mathrm{Li^+(aq)}+\mathrm{CO_3^{2-}(aq)}}$$

À saturation dans l’eau pure et en l’absence de réactions secondaires, une solubilité molaire $s$ conduit donc aux concentrations $2s$ en lithium et $s$ en carbonate.

### Q34
> [!INDICATION]
> La relation de Van ’t Hoff porte sur la constante d’équilibre, pas directement sur la solubilité. Exprimer d’abord cette constante à l’aide de la stœchiométrie de Q33.

> [!INDICATION]
> Intégrer entre les deux températures en supposant l’enthalpie standard peu variable. Vérifier a posteriori le signe avec le sens de variation de la solubilité.

#### Solution

La masse molaire de $\mathrm{Li_2CO_3}$ est $73{,}88\ \mathrm{g\,mol^{-1}}$. Les solubilités molaires sont donc $s_1\simeq0{,}177\ \mathrm{mol\,L^{-1}}$ à $20\,^\circ\mathrm C$ et $s_2\simeq0{,}0975\ \mathrm{mol\,L^{-1}}$ à $100\,^\circ\mathrm C$.

En prenant l’activité du solide pur égale à 1, les activités des ions égales à leurs concentrations divisées par $c^\circ$, et en négligeant la protonation du carbonate, on a

$$K_s=\left(\frac{2s}{c^\circ}\right)^2\frac{s}{c^\circ}$$

Le quotient $K_s(T_2)/K_s(T_1)$ est donc le **cube** du quotient des solubilités. La masse molaire se simplifie dans ce quotient : on peut utiliser directement $7{,}2/13{,}1$. La relation de Van ’t Hoff s’écrit $\mathrm d\ln K_s/\mathrm dT=\Delta_rH^\circ/(RT^2)$. À enthalpie standard constante entre les deux températures, son intégration donne

$$\ln\frac{K_s(T_2)}{K_s(T_1)}=\frac{\Delta_rH^\circ}{R}\left(\frac{1}{T_1}-\frac{1}{T_2}\right)$$

Avec $T_1=293{,}15\ \mathrm K$ et $T_2=373{,}15\ \mathrm K$, on obtient

$$\boxed{\Delta_rH^\circ\simeq-20{,}4\ \mathrm{kJ\,mol^{-1}}}$$

Le logarithme est négatif, tandis que $1/T_1-1/T_2$ est positif. La dissolution **libère de la chaleur** ; chauffer favorise le sens inverse et diminue la solubilité. La valeur est une estimation dans le modèle d’activités adopté.

> [!PIEGE]
> Utiliser directement $\ln(s_2/s_1)$ à la place de $\ln(K_2/K_1)$ ferait perdre un facteur trois. Le facteur 4 dans $K_s$ se simplifie entre les températures, l’exposant 3 ne se simplifie pas.

## II.C.3) Accumulateur lithium-ion

### Q35
> [!INDICATION]
> Pendant la charge, suivre successivement l’électron reçu par l’ion et l’entrée du lithium dans le graphite. Éliminer l’intermédiaire lors de la somme.

#### Solution

La réduction demandée se représente formellement par

$$\mathrm{Li^+}+e^-\longrightarrow\mathrm{Li}$$

L’étape d’insertion utilise un motif de six atomes de carbone :

$$\mathrm{Li}+\mathrm{C_6(s)}\longrightarrow\mathrm{LiC_6(s)}$$

En additionnant ces étapes, le lithium atomique intermédiaire disparaît :

$$\boxed{\mathrm{C_6(s)}+\mathrm{Li^+}+e^-\longrightarrow\mathrm{LiC_6(s)}}$$

Ce bilan décrit une insertion électrochimique ; il ne nécessite pas de supposer qu’une couche de lithium métallique s’accumule à la surface du graphite.

### Q36
> [!INDICATION]
> Convertir le gramme de carbone en moles **d’atomes**. Utiliser ensuite le motif d’insertion pour compter le lithium.

> [!INDICATION]
> À chaque lithium extrait correspond un électron dans le circuit extérieur. Choisir la constante adaptée selon que l’on compte des atomes ou une quantité de charge.

#### Solution

Pour $m=1\ \mathrm g$ de graphite, la quantité d’atomes de carbone est $m/M_C$. À saturation, il y a un lithium pour six carbones, donc $1/72$ mole de lithium dans cet échantillon. Cela représente

$$\boxed{N_{\rm Li,max}=\mathcal N_A\frac{m}{6M_C}\simeq8{,}36\times10^{21}\ \text{atomes}}$$

Lors d’une décharge complète, chaque mole de lithium inséré fournit une mole d’électrons, soit une charge $\mathcal F$. Pour **un kilogramme de graphite**, prendre $M_C=0{,}0120\ \mathrm{kg\,mol^{-1}}$ ; la charge en coulombs par kilogramme est $\mathcal F/(6M_C)$. La conversion en ampères-heures demande une division par 3 600. Il vient

$$\boxed{q_m\simeq372\ \mathrm{A\,h\,kg^{-1}}}$$

C’est également $372\ \mathrm{mA\,h\,g^{-1}}$. Le dénominateur est la masse de **graphite**, sans masse de lithium, d’électrolyte ou de boîtier.

### Q37
> [!INDICATION]
> Attribuer leurs nombres d’oxydation usuels au lithium et à l’oxygène, puis déduire celui du cobalt de la neutralité. Dans quel sens le cobalt cède-t-il un électron ?

#### Solution

Dans $\mathrm{LiCoO_2}$, le lithium est à $+\mathrm I$ et l’oxygène à $-\mathrm{II}$. Si $x$ est le nombre d’oxydation du cobalt, la neutralité donne $1+x-4=0$, soit $x=+3$.

Dans $\mathrm{CoO_2}$, seul le cobalt compense les deux oxygènes : il est à $+\mathrm{IV}$.

La forme la plus oxydée, susceptible d’accepter un électron, est **$\mathrm{CoO_2}$**. La forme réduite est **$\mathrm{LiCoO_2}$**. Pendant la charge, le graphite capte des électrons et des ions lithium ; l’autre électrode doit donc en fournir. Cela correspond bien à l’oxydation du cobalt de $+\mathrm{III}$ à $+\mathrm{IV}$ :

$$\boxed{\mathrm{LiCoO_2(s)}\longrightarrow\mathrm{CoO_2(s)}+\mathrm{Li^+}+e^-}$$

> [!METHODE]
> Vérifier la demi-équation de deux façons : l’augmentation du nombre d’oxydation impose l’émission d’un électron, et la sortie simultanée de $\mathrm{Li^+}$ assure la conservation de la charge totale.

### Q38
> [!INDICATION]
> Mettre les demi-équations dans le même mode de fonctionnement avant de les additionner. L’électron circule à l’extérieur, l’ion lithium dans l’électrolyte : ni l’un ni l’autre ne doit subsister dans le bilan global.

#### Solution

Lors de la décharge, l’électrode de graphite se délithie : $\mathrm{LiC_6}$ redonne $\mathrm{C_6}$, $\mathrm{Li^+}$ et un électron. Au pôle positif, $\mathrm{CoO_2}$ capte cet ion et cet électron pour former $\mathrm{LiCoO_2}$. Le bilan de **décharge** est

$$\boxed{\mathrm{LiC_6(s)}+\mathrm{CoO_2(s)}\longrightarrow\mathrm{C_6(s)}+\mathrm{LiCoO_2(s)}}$$

En **charge**, le générateur extérieur impose la transformation opposée :

$$\boxed{\mathrm{C_6(s)}+\mathrm{LiCoO_2(s)}\longrightarrow\mathrm{LiC_6(s)}+\mathrm{CoO_2(s)}}$$

Un contrôle simple consiste à suivre l’élément lithium : il se trouve dans le graphite après la charge et dans l’oxyde après la décharge.

### Q39
> [!INDICATION]
> Identifier la partie de la révolution pendant laquelle la batterie doit fournir seule le courant. Dans une association en série, quelle grandeur est commune à toutes les batteries ?

#### Solution

Les tensions s’ajoutent en série, mais le courant de $10\ \mathrm A$ traverse **chaque** batterie. Pour $35\ \mathrm{min}$ d’éclipse, la capacité à fournir par batterie vaut

$$Q_{\rm ombre}=10\times\frac{35}{60}\ \mathrm{A\,h}$$

Cela correspond à $5{,}83\ \mathrm{A\,h}$, ou $21\,000\ \mathrm C$. En divisant la capacité nécessaire par la capacité massique du graphite de Q36, on obtient

$$\boxed{m_{\min}=\frac{Q_{\rm ombre}}{q_m}\simeq0{,}0157\ \mathrm{kg}\simeq15{,}7\ \mathrm g}$$

Les $65\ \mathrm{min}$ éclairées interviennent dans le dimensionnement de la recharge, pas dans la charge électrique à restituer pendant l’éclipse. Il s’agit d’un minimum de **matière active**, supposée entièrement utilisable, sans marge de vieillissement.

## Bilan

- **Choisir la surface et le système.** Pour l’ailette, une section sert à la conduction et une surface extérieure à l’échange. Pour une salle ventilée, c’est le débit d’enthalpie, non la seule quantité d’air présente dans le volume, qui détermine la puissance évacuée en régime permanent.
- **Distinguer limite et point de fonctionnement.** Une longueur $b=\delta$ n’est pas une longueur infinie. De même, pour une orbite, la vitesse ne donne une durée de contact qu’après détermination de l’arc visible.
- **Conserver une convention complexe.** Partir de Faraday, déterminer $k$, puis prendre les parties réelles permet de prédire le sens du flux d’énergie. Un champ qui décroît dans l’espace n’est pas nécessairement dissipatif.
- **Passer par la stœchiométrie avant l’application numérique.** Le coefficient 2 de l’ion lithium intervient dans le produit de solubilité ; le motif à six carbones fixe la capacité du graphite. Ces coefficients sont aussi importants que les constantes tabulées.
