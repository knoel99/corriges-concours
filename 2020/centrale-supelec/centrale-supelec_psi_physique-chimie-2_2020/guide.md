# Centrale-Supélec PSI — Physique-chimie 2 2020 · Corrigé guidé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | GPT-6.2 Astra | max · vitesse non renseignée | non renseignée | — |

## Présentation du sujet

Cette épreuve de 4 heures, avec calculatrice, propose quatre études liées par un même objet, l’Airbus A320, mais abordables séparément.

| Partie | Questions | Ce qu’il faut savoir faire |
|---|---|---|
| I. Vol de l’avion | Q1–Q16 | Choisir les axes de projection, interpréter des coefficients aérodynamiques et optimiser un rapport sur une polaire. |
| II. Turboréacteur | Q17–Q27 | Calculer une température de flamme, suivre deux flux d’air, passer d’un bilan de puissance à un bilan de quantité de mouvement. |
| III. Oxydes d’azote | Q28–Q33 | Séparer équilibre et cinétique ; exploiter deux régressions logarithmiques et un seuil de photodissociation. |
| IV. Matériau du fuselage | Q34–Q45 | Passer d’une maille à une densité, d’un diagramme de phases à des masses, puis de courbes électrochimiques à un mécanisme de corrosion. |

**Organisation possible.** Consacrer 50 minutes à la partie I, 65 à la partie II, 50 à la partie III et 60 à la partie IV laisse 15 minutes de relecture. Les questions de symétrie (Q4–Q5), le plané (Q12), l’enthalpie de réaction (Q28) et les demi-équations de l’eau (Q39) constituent de bons points d’entrée. Les calculs à surveiller sont ceux où change la base du bilan : surface d’une ou de deux ailes, débit primaire ou total, concentration en moles ou en micromoles.

Plusieurs courbes ne sont pas conservées dans le texte fourni. Dans ces cas, la solution indique **où placer la règle sur le graphique original**, puis jusqu’où le calcul peut aller sans la lecture manquante.

## Partie I — L’Airbus A320 en vol

### I.A – Éléments de description d’une aile

La portance et la traînée se définissent par rapport à l’écoulement incident. La poussée se définit par rapport au fuselage. Ces directions ne coïncident pas nécessairement avec celles que suggère la corde de l’aile.

### Q1
> [!INDICATION]
> Immobiliser mentalement l’aile dans une soufflerie. Dans quel sens l’air tend-il à l’entraîner ? Construire ensuite la résultante par addition vectorielle.

#### Solution

L’axe $x$ va dans le sens du vent relatif, du bord d’attaque au bord de fuite sur le dessin. La composante $R_x$ est la traînée exercée **par l’air sur l’aile** ; elle est orientée vers $+x$. À l’incidence positive représentée, $R_y$ est la portance, orientée vers $+y$.

```text
                              ↗ résultante R
                      Ry ↑   /
 bord d'attaque    ______│__/
 vent relatif →   (      •────────→ Rx          x →
                   `----------> bord de fuite
```

En notant $q=\rho v_0^2/2$ la pression dynamique, la force sur **une aile** vaut

$$\boxed{\vec R=qS(C_x\vec e_x+C_y\vec e_y)}$$

> [!PIEGE]
> La traînée s’oppose à la vitesse de l’avion par rapport à l’air, pas à la vitesse de l’air par rapport à l’avion. Ces deux vitesses sont opposées.

### Q2
> [!INDICATION]
> Faire le bilan des forces sur l’avion entier, non sur une aile. Identifier l’incidence à partir de la position de la corde lorsque le fuselage est horizontal.

#### Solution

Le fuselage et la trajectoire sont horizontaux, mais la corde fait encore l’angle de calage $\beta=3^\circ$ avec eux. Il faut donc évaluer les coefficients à $\alpha=\beta$, et non à incidence nulle.

Notons $A$ la somme des deux surfaces portantes. Avec les dimensions moyennes, $S\simeq36\ \mathrm{m^2}$ pour une aile, soit $A=2S\simeq72\ \mathrm{m^2}$. À vitesse constante dans le référentiel terrestre galiléen, l’accélération est nulle. La projection verticale donne l’équation de **sustentation** :

$$\boxed{mg=\tfrac12\rho A v_0^2 C_y(\beta)}$$

La poussée vers l’avant compense la traînée vers l’arrière. C’est l’équation de **propulsion** :

$$\boxed{F=\tfrac12\rho A v_0^2 C_x(\beta)}$$

Ici $F$ comprend déjà les deux moteurs, de même que $A$ comprend déjà les deux ailes.

### Q3
> [!INDICATION]
> Utiliser d’abord la projection qui ne contient pas la poussée. Pour trouver celle-ci, chercher une combinaison des deux équations qui élimine la vitesse.

#### Solution

La sustentation fixe la vitesse. La grandeur $2mg/(\rho A)$ a les dimensions d’une vitesse au carré et vaut ici environ $1{,}36\times10^4\ \mathrm{m^2\,s^{-2}}$. Ainsi,

$$\boxed{v_0=\frac{116{,}7}{\sqrt{C_y(3^\circ)}}\ \mathrm{m\,s^{-1}}}$$

Pour la poussée, on divise propulsion par sustentation. On évite ainsi de reporter dans le calcul une vitesse arrondie :

$$\boxed{F=mg\,\frac{C_x(3^\circ)}{C_y(3^\circ)}=588\,\frac{C_x(3^\circ)}{C_y(3^\circ)}\ \mathrm{kN}}$$

Sur la figure 2, il faut tracer la verticale $\alpha=3^\circ$ dans **chacun des deux panneaux**, lire $C_y$ à droite et $C_x$ à gauche. Aucune des deux intersections n’est visible dans le texte extrait. Les expressions ci-dessus utilisent la masse volumique donnée ; il n’y a pas lieu d’introduire une altitude de croisière non spécifiée.

### I.B – Rôle des ailes

### Q4
> [!INDICATION]
> Examiner le signe du dénominateur de $K_p$. Comparer ensuite les actions de pression sur deux petites surfaces, l’une au-dessus, l’autre au-dessous de l’aile.

#### Solution

En amont, Bernoulli donne $P_t=P_0+\rho v_0^2/2$. Le dénominateur de $K_p$ est donc la pression dynamique $q$, qui est positive. On peut lire directement les écarts de pression à partir des écarts d’ordonnée :

$$P_{\mathrm{intrados}}-P_{\mathrm{extrados}}
=q(K_{p,\mathrm{intrados}}-K_{p,\mathrm{extrados}}).$$

Pour les incidences positives de la figure 4, la dépression de l’extrados l’emporte : dans le bilan le long de la corde, la pression de l’intrados est la plus grande. La force de pression est dirigée vers l’intérieur de l’aile sur chacune des faces. En projetant ces forces suivant $y$, leur différence, intégrée sur l’aile, donne **une résultante vers le haut**.

Bernoulli permet aussi l’interprétation $K_p=1-(v/v_0)^2$ : une zone de vitesse élevée correspond à une zone de basse pression. L’argument de portance porte toutefois sur une **intégrale**, pas uniquement sur la valeur minimale de la pression.

### Q5
> [!INDICATION]
> Utiliser simultanément la symétrie du profil et celle de la direction du vent à incidence nulle.

#### Solution

La réflexion par rapport à la corde échange l’intrados et l’extrados tout en conservant l’écoulement incident. La figure 4 précise que les deux courbes de pression sont alors confondues. Deux éléments de surface symétriques subissent donc des forces de même intensité dont les projections verticales sont opposées. En additionnant toutes ces paires, on obtient **une portance nulle**.

La conclusion concerne la portance, pas la traînée. Elle utilise le profil **symétrique** du sujet : on ne peut pas la transposer telle quelle à un profil cambré.

### Q6
> [!INDICATION]
> Que devient le coefficient de portance requis quand la vitesse diminue alors que le poids ne change pas ?

> [!INDICATION]
> Pour tenir compte exactement de l’assiette, projeter aussi la poussée. L’équilibre horizontal permet d’éliminer son intensité de l’équation verticale.

#### Solution

À trajectoire horizontale, la portance est verticale, mais la poussée suit le fuselage. Si $\theta$ est l’assiette à cabrer, l’incidence vaut $\alpha=\theta+\beta$. La poussée a une composante verticale $F\sin\theta$. Les deux projections de l’équilibre donnent

$$\begin{aligned}
F\cos\theta&=qA C_x,\\
mg&=qA C_y+F\sin\theta.
\end{aligned}$$

En remplaçant $F$ dans la seconde équation, le coefficient qui assure le soutien de l’avion est

$$C_{\mathrm{eff}}(\alpha)=C_y(\alpha)+C_x(\alpha)\tan(\alpha-\beta).$$

Il faudrait que ce coefficient prenne la valeur $2mg/(\rho A v_0^2)$, qui augmente quand $v_0$ diminue. Or les coefficients accessibles sur la plage d’incidences étudiée sont bornés. Dans l’approximation habituelle où la poussée verticale est petite devant le poids, c’est la courbe $C_y(\alpha)$ qui explique la limite : **elle présente un maximum, puis la portance décroît lorsque l’écoulement se décolle fortement**.

> [!METHODE]
> Le décrochage aérodynamique est lié à l’incidence. Il se traduit par une vitesse minimale lorsqu’on impose en plus une masse, une configuration des ailes et un équilibre de vol.

### Q7
> [!INDICATION]
> Dans l’expression de la vitesse en fonction de l’incidence, repérer la quantité dont dépend le dénominateur. Sur quel domaine faut-il l’optimiser ?

#### Solution

Pour chaque incidence compatible avec le vol étudié et un soutien positif,

$$v_0(\alpha)=\sqrt{\frac{2mg}{\rho A C_{\mathrm{eff}}(\alpha)}}.$$

La plus petite vitesse s’obtient en optimisant sur les incidences accessibles, à surface fixée et la poussée étant réglée pour équilibrer la traînée :

$$\boxed{v_{\min}=\sqrt{\frac{2mg}{\rho A\max_\alpha C_{\mathrm{eff}}(\alpha)}}}$$

Si $C_x\tan\theta$ est petit devant $C_y$, on retrouve la formule de sustentation par les seules ailes :

$$\boxed{v_{\min}\simeq\sqrt{\frac{2mg}{\rho A C_{y,\max}}}}$$

La racine carrée importe : doubler le maximum de $AC_y$ divise la vitesse minimale par $\sqrt2$, non par deux.

### Q8
> [!INDICATION]
> Distinguer sur le graphique la position horizontale d’un sommet et sa hauteur. Une seule des deux est un angle.

#### Solution

Pour l’estimation par les seules ailes, on suit la branche croissante de la courbe $C_y(\alpha)$ jusqu’au maximum précédant le décrochage. On projette ce point **sur l’axe des abscisses** : on lit l’incidence cherchée, en degrés. Ni la dernière graduation de l’axe, ni l’angle de calage ne donnent cette incidence.

Pour exploiter exactement l’assiette, on formerait $C_y+C_x\tan(\alpha-\beta)$ aux mêmes angles dans les deux panneaux, puis on repérerait son maximum. Les graduations ont été conservées, mais pas les tracés : **la valeur numérique de l’angle ne peut pas être établie avec l’extrait**.

### Q9
> [!INDICATION]
> Reprendre le même sommet de courbe que précédemment, mais cette fois utiliser son ordonnée. Faire la conversion en kilomètres par heure seulement à la fin.

#### Solution

Le coefficient issu de la géométrie et de la masse est le même qu’en croisière ; seule la valeur de $C_y$ change :

$$v_{\min}\simeq\frac{116{,}7}{\sqrt{C_{y,\max}}}\ \mathrm{m\,s^{-1}}.$$

En multipliant par $3{,}6$,

$$\boxed{v_{\min}\simeq\frac{420}{\sqrt{C_{y,\max}}}\ \mathrm{km\,h^{-1}}}$$

On peut tirer une information de l’échelle, même sans lire le pic. Avec un $C_y$ contenu dans le cadre culminant à 2, l’approximation par la portance seule donne une vitesse d’au moins $420/\sqrt2\simeq297\ \mathrm{km\,h^{-1}}$. Même en conservant la poussée verticale, la correction au coefficient ne dépasse guère $0{,}20\tan(30^\circ-3^\circ)\simeq0{,}10$ dans le cadre de la figure. La borne devient environ $290\ \mathrm{km\,h^{-1}}$. **Une borne par l’échelle n’est pas une estimation du maximum réel de la courbe.**

### Q10
> [!INDICATION]
> Comparer, entre croisière et approche, les variations du poids et de la pression dynamique.

#### Solution

L’avion doit arriver à vitesse réduite pour atterrir. Or la pression dynamique diminue comme le **carré** de la vitesse, tandis que le poids reste pratiquement constant sur cette phase. À profil inchangé, le pilote doit donc demander un $C_y$ plus élevé, ce qui rapproche l’incidence de sa valeur critique. La phase d’approche, puis le ralentissement près du sol, exposent ainsi à une **marge de sustentation insuffisante**.

### Q11
> [!INDICATION]
> Calculer le produit $AC_y$ requis à la vitesse imposée. Pourquoi est-il préférable de discuter ce produit plutôt que $C_y$ seul ?

> [!INDICATION]
> Un dispositif de bord de fuite agit sur la forme générale du profil ; celui du bord d’attaque agit notamment sur la tenue de l’écoulement à forte incidence.

#### Solution

La vitesse imposée est $250/3{,}6\simeq69{,}4\ \mathrm{m\,s^{-1}}$. Dans l’approximation $L\simeq mg$, il faut

$$AC_y=\frac{2mg}{\rho v^2}\simeq203\ \mathrm{m^2}.$$

Avec les $72\ \mathrm{m^2}$ de référence, cela demanderait $C_y\simeq2{,}82$, valeur trop élevée pour la configuration lisse de la figure 2. On peut agir sur la courbe de portance **et** sur la surface :

- Les **volets**, au bord de fuite, augmentent la cambrure. Ils accroissent la portance disponible à incidence donnée et la portance maximale ; un déploiement avec recul peut aussi agrandir la surface.
- Les **becs**, au bord d’attaque, retardent le décollement de l’écoulement sur l’extrados. Ils permettent de conserver un écoulement portant jusqu’à une incidence plus grande et d’augmenter le maximum de portance.

Sur la figure 5 originale, on comparerait donc la **hauteur** des pics et leur **position en incidence**. Augmenter le maximum de $AC_y$ permet de voler à la vitesse d’atterrissage avec une marge avant décrochage. Il n’est pas possible, avec les seules légendes extraites, de quantifier la marge de chaque configuration.

### I.C – Le vol plané

### Q12
> [!INDICATION]
> Prendre un axe tangent et un axe normal à la trajectoire. C’est alors le poids, et non la force aérodynamique, qu’il est commode de décomposer.

#### Solution

Prenons un avion qui descend vers la droite sous l’angle $\delta>0$ par rapport à l’horizontale. Le moteur est coupé :

```text
     D : opposée à la vitesse ↖   ↗ L : normale à la trajectoire
                                • G
                                ↓ mg        ↘ trajectoire
```

L’avion ne ralentit pas : la composante tangentielle du poids compense exactement la traînée. La composante normale du poids est équilibrée par la portance :

$$\begin{aligned}
D&=mg\sin\delta,\\
L&=mg\cos\delta.
\end{aligned}$$

La géométrie de la trajectoire donne $h/d=\tan\delta$ pour une hauteur perdue $h$ et une distance horizontale $d$, en air calme. Ainsi,

$$\boxed{f=\frac{d}{h}=\frac{L}{D}=\frac{C_y}{C_x}}$$

> [!PIEGE]
> L’angle $\delta$ est celui de la trajectoire, pas celui du fuselage. En vol plané, la portance n’est pas exactement égale au poids.

### Q13
> [!INDICATION]
> Sur un repère cartésien, quelle construction géométrique représente le rapport « ordonnée divisée par abscisse » d’un point ?

#### Solution

Pour un point $M$ de la polaire, la droite $OM$ a pour coefficient directeur $C_y/C_x$ en coordonnées physiques. Une droite d’équation $C_y=f C_x$ rassemble donc les points de même finesse. On augmente sa pente jusqu’à la limite où elle rencontre encore la polaire à portance positive : **à l’optimum, la droite issue de l’origine est une tangente d’appui**.

Si la polaire est régulière près du contact, la pente locale y est égale au rapport des coordonnées :

$$\left.\frac{dC_y}{dC_x}\right|_T=\frac{C_{y,T}}{C_{x,T}}.$$

Le sommet de portance maximale de Q8 n’a pas, en général, cette propriété.

### Q14
> [!INDICATION]
> Après avoir placé la tangente, choisir deux points éloignés sur celle-ci pour lire sa pente. Vérifier le multiplicateur porté sur l’axe horizontal.

#### Solution

La tangente passe par l’origine : un autre point suffit, par exemple son point de contact $T$. À une graduation horizontale $u_T$ correspond $C_{x,T}=u_T\times10^{-2}$, alors que l’ordonnée $C_{y,T}$ est directement graduée. Le calcul à faire est

$$\boxed{f_{\max}=\frac{C_{y,T}}{10^{-2}u_T}}$$

La finesse est sans dimension. La pente apparente mesurée en centimètres sur le dessin ne suffit pas, car les deux axes n’ont pas la même échelle. **Le texte fourni ne contient pas la courbe sur laquelle poser la tangente** : il n’autorise pas de valeur numérique.

### Q15
> [!INDICATION]
> Revenir à la définition de la finesse. Dans quelle unité la hauteur donnée vaut-elle exactement un ?

#### Solution

Le meilleur point de fonctionnement est celui de Q14, supposé maintenu pendant la descente. En air immobile, la définition $f=d/h$ donne

$$d_{\max}=f_{\max}\times1000\ \mathrm m.$$

Autrement dit, **$d_{\max}=f_{\max}\ \mathrm{km}$** pour cette panne à un kilomètre de hauteur. Le calcul est entièrement déterminé dès que la finesse est lue ; la lecture manquante de Q14 empêche seulement de remplacer $f_{\max}$ par un nombre. À ce stade, on utilise encore l’assimilation de l’avion à ses ailes.

### Q16
> [!INDICATION]
> Examiner séparément l’effet des autres parties de l’avion sur le numérateur et sur le dénominateur du rapport de finesse.

#### Solution

Les ailes ont pour fonction principale de porter l’avion. Ajouter le fuselage, les nacelles et les empennages ajoute des surfaces de frottement, des obstacles à l’écoulement et des jonctions génératrices de traînée. Ces éléments n’ajoutent pas une portance proportionnelle à cette traînée supplémentaire. **La finesse de l’appareil complet diminue.**

La réduction de moitié est une information du sujet, non un facteur à déduire de la seule géométrie. Si on l’applique à Q15, la distance maximale réaliste dans ce modèle corrigé est également réduite de moitié.

## Partie II — Turboréacteur double corps, avec soufflante, à flux séparés

Sur le banc, l’air est initialement presque immobile. Une même soufflante traite tout le débit, mais seule une fraction de l’air est comprimée dans le cœur puis chauffée. Il faut garder cette distinction dans le bilan de l’arbre mécanique.

### Q17
> [!INDICATION]
> Équilibrer la combustion pour une mole de décane, puis ajouter le diazote qui accompagne exactement le dioxygène nécessaire.

> [!INDICATION]
> Imaginer un chemin enthalpique en deux étapes : réaction à température fixée, puis chauffage des produits. Quelle hypothèse donne l’élévation maximale ?

#### Solution

Dix atomes de carbone fournissent dix molécules de $\mathrm{CO_2}$ et vingt-deux atomes d’hydrogène onze molécules d’eau. Il faut donc $31/2$ moles de $\mathrm{O_2}$ par mole de combustible. Chaque mole de dioxygène de l’air est accompagnée de quatre moles de diazote :

$$\mathrm{C_{10}H_{22}(l)}+15{,}5\,\mathrm{O_2}+62\,\mathrm{N_2}
\longrightarrow10\,\mathrm{CO_2}+11\,\mathrm{H_2O(g)}+62\,\mathrm{N_2}.$$

Dans la chambre isobare, on cherche la limite où aucune chaleur n’est perdue. On néglige le travail utile et les variations d’énergie cinétique ; l’enthalpie totale en sortie égale alors celle en entrée. Avec les états de référence à $298\ \mathrm K$ et l’eau à l’état gazeux, la réaction libère, par mole de décane,

$$-\Delta_rH^\circ_{298}=-[10(-393{,}5)+11(-241{,}8)+249{,}7]=6345{,}1\ \mathrm{kJ\,mol^{-1}}.$$

Cette énergie chauffe **tous les produits**, pas uniquement les espèces formées. À capacités thermiques constantes, leur capacité par mole de décane est

$$C_P^{\mathrm{prod}}=10C_{p,\mathrm{CO_2}}+11C_{p,\mathrm{H_2O}}+62C_{p,\mathrm{N_2}}
=2{,}5626\ \mathrm{kJ\,mol^{-1}\,K^{-1}}.$$

En prenant les réactifs à la température de référence, le bilan $\Delta_rH^\circ_{298}+C_P^{\mathrm{prod}}\Delta T=0$ conduit à

$$\boxed{\Delta T_{\max}\simeq2{,}48\times10^3\ \mathrm K}$$

Cela donnerait environ $2{,}77\times10^3\ \mathrm K$ de température absolue pour un départ à $298\ \mathrm K$. Pour un départ à une autre température commune $T_i$, c’est $\Delta_rH(T_i)$ qu’il faudrait utiliser dans le calcul de l’élévation. Capacités constantes, combustion totale et absence de dissociation sont des hypothèses de **température de flamme idéale**. La température moyenne $T_4$ après abaissement de température n’est pas cette température maximale.

> [!PIEGE]
> Le diazote disparaît du calcul de l’enthalpie de réaction, mais pas de la capacité thermique des produits. L’omettre de ce second calcul surestime fortement la température.

### Q18
> [!INDICATION]
> Préciser quelles transformations sont isentropiques avant d’utiliser une loi de Laplace. On peut aussi partir de la différentielle de l’entropie d’un gaz parfait.

#### Solution

Pour une mole de gaz parfait, en supposant les capacités thermiques constantes,

$$ds_m=C_{p,m}\frac{dT}{T}-R\frac{dP}{P}.$$

Si l’évolution est adiabatique **et** réversible, cette différentielle est nulle le long de la transformation. On intègre entre les états $i$ et $j$ :

$$\ln(P_j/P_i)=\frac{C_{p,m}}{R}\ln(T_j/T_i).$$

La relation de Mayer $C_{p,m}-C_{v,m}=R$ et la définition de $\gamma$ donnent $C_{p,m}/R=\gamma/(\gamma-1)$. Par conséquent,

$$\boxed{P_j=P_i(T_j/T_i)^{\gamma/(\gamma-1)}}$$

Cette relation s’applique aux étages idéaux de compression et de détente ; elle **ne s’applique pas à la combustion isobare**.

### Q19
> [!INDICATION]
> Déterminer d’abord les états 2 et 3 par les rapports de pression. Pour l’état 5, dresser la liste des appareils qui reçoivent du travail de l’arbre et de celui qui en fournit.

> [!INDICATION]
> Écrire une égalité de puissances en watts. Devant chaque travail massique, écrire le débit qui traverse effectivement l’appareil.

#### Solution

Posons $a=(\gamma-1)/\gamma=2/7$. La soufflante est modélisée comme un premier compresseur adiabatique réversible. Le taux de compression jusqu’à l’état 3 est le produit des deux taux, et non leur somme :

$$\begin{aligned}
T_2&=T_1\,2^a\simeq351\ \mathrm K,\\
T_3&=T_1(2\times13)^a\simeq731\ \mathrm K.
\end{aligned}$$

La chambre porte le gaz à $T_4=1450\ \mathrm K$ sans chute de pression dans le modèle : $P_4=26\ \mathrm{bar}$. Pour déterminer $T_5$, le bilan se fait sur l’**arbre**, pas sur l’ensemble des tuyères. En notant $c_p$ la capacité thermique massique :

| Appareil | Débit traversant | Puissance mécanique en valeur positive |
|---|---|---|
| Soufflante | $D_m$ | reçue : $D_m c_p(T_2-T_1)$ |
| Compresseur du cœur | $D_{m1}$ | reçue : $D_{m1}c_p(T_3-T_2)$ |
| Turbine | $D_{m1}$ | fournie : $D_{m1}c_p(T_4-T_5)$ |

Sans pertes mécaniques, la troisième puissance est la somme des deux premières. Après division par $D_{m1}c_p$, le facteur $D_m/D_{m1}=1+\beta$ subsiste devant l’échauffement de la soufflante :

$$\boxed{T_5=T_4-(T_3-T_2)-(1+\beta)(T_2-T_1)\simeq648\ \mathrm K}$$

La détente dans la turbine étant isentropique,

$$\boxed{P_5=P_4(T_5/T_4)^{1/a}\simeq1{,}55\ \mathrm{bar}}$$

La pression est plus faible qu’à l’entrée de la turbine, mais reste supérieure à l’ambiante : une détente supplémentaire dans la tuyère chaude est possible.

### Q20
> [!INDICATION]
> Une tuyère n’entraîne aucun arbre. Combiner le bilan énergétique sans travail utile et la relation isentropique entre ses sections d’entrée et de sortie.

#### Solution

L’étage $5\to6$ abaisse la pression jusqu’à $P_6=1\ \mathrm{bar}$. La température statique en sortie est

$$T_6=T_5(P_6/P_5)^a\simeq572\ \mathrm K.$$

Dans le bilan massique de l’énoncé, $w_{5\to6}=0$ et $c_5$ est négligeable. Il reste $c_6^2/2=c_p(T_5-T_6)$ : c’est la **chute d’enthalpie**, et non la température chaude absolue, qui est convertie en énergie cinétique. Ainsi,

$$\boxed{c_6=\sqrt{2c_pT_5[1-(P_6/P_5)^a]}\simeq391\ \mathrm{m\,s^{-1}}}$$

Utiliser les températures non arrondies dans la différence améliore la précision : on soustrait ici deux nombres de plusieurs centaines de kelvins pour obtenir environ $76\ \mathrm K$.

### Q21
> [!INDICATION]
> Quel état se trouve à l’entrée de la tuyère froide ? Comparer les pressions de l’air ambiant au début et à la fin du trajet froid.

#### Solution

Le flux froid n’est passé ni par la chambre de combustion ni par la turbine. Il arrive à la tuyère dans l’état 2, le trajet de contournement étant sans perte dans le modèle. La compression et la détente idéales relient successivement les pressions $P_1$, $P_2$, puis $P_7=P_1$. On retrouve donc la température initiale en sortie :

$$T_7=T_2(P_7/P_2)^a=T_1.$$

Comme dans la tuyère chaude, la vitesse d’entrée est négligeable et il n’y a pas de travail d’arbre dans la tuyère :

$$\boxed{c_7=\sqrt{2c_p(T_2-T_1)}\simeq355\ \mathrm{m\,s^{-1}}}$$

Le retour à $T_1$ n’implique pas un retour à l’état de repos. Le travail fourni en amont par la soufflante se retrouve précisément en énergie cinétique du jet.

### Q22
> [!INDICATION]
> Placer l’entrée du volume de contrôle assez loin de l’aspiration pour connaître la vitesse de l’air. Choisir les sections de sortie là où la pression est connue.

> [!INDICATION]
> Orienter un axe vers les jets et distinguer la force nécessaire pour accélérer l’air de la réaction propulsive.

#### Solution

Considérons le moteur et l’air contenu dans un volume fixe sur le banc. La frontière coupe les deux jets à pression ambiante ; elle se referme dans l’ambiance avec prise d’air très loin en amont. Le débit entrant est fini, mais la vitesse amont est suffisamment petite pour négliger le **flux entrant de quantité de mouvement**. On raisonne en pression relative à l’ambiante : il ne reste pas de correction de pression aux sorties.

En régime stationnaire, le flux net de quantité de mouvement, compté positivement vers l’arrière, est

$$\dot{\mathcal P}_{\mathrm{sortie}}-\dot{\mathcal P}_{\mathrm{entrée}}
\simeq D_{m1}c_6+D_{m2}c_7.$$

C’est l’intensité de la force axiale que doit équilibrer la fixation du banc. Le moteur communique de la quantité de mouvement à l’air vers l’arrière et subit une poussée vers l’avant, dont les contributions sont

$$\begin{aligned}
F_c&=D_{m1}c_6,\\
F_f&=D_{m2}c_7.
\end{aligned}$$

> [!PIEGE]
> Si l’on isole uniquement le morceau de tuyère situé après la turbine, sa section d’entrée est à $P_5$, non à la pression ambiante. Le bilan global est le moyen de justifier les contributions propulsives sans oublier des forces de pression internes.

### Q23
> [!INDICATION]
> Résoudre les deux relations qui définissent le débit total et le taux de dilution avant d’additionner les poussées.

#### Solution

La définition $\beta=D_{m2}/D_{m1}$ donne $D_m=(1+\beta)D_{m1}$. La fraction du débit dans le cœur est donc $1/(1+\beta)$, et celle du débit contournant le cœur $\beta/(1+\beta)$. En pondérant chaque vitesse par le débit correspondant,

$$\boxed{F=D_m\,\frac{c_6+\beta c_7}{1+\beta}}$$

Il s’agit désormais de la poussée d’**un** turboréacteur, objet de l’essai, et non de la poussée totale des deux moteurs de la partie I.

### Q24
> [!INDICATION]
> Vérifier la dimension de la poussée divisée par un débit massique. Entre quelles valeurs le résultat doit-il se trouver ?

#### Solution

Sur le banc, la poussée spécifique est une moyenne des vitesses d’éjection pondérée par les fractions de débit :

$$F_s=\frac{c_6+\beta c_7}{1+\beta}.$$

Avec $\beta=5{,}7$, le flux froid est nettement prépondérant dans la moyenne :

$$\boxed{F_s\simeq360\ \mathrm{N\,s\,kg^{-1}}}$$

Cette unité équivaut à $\mathrm{m\,s^{-1}}$. Le résultat est bien entre $355$ et $391\ \mathrm{m\,s^{-1}}$, beaucoup plus près de la première valeur.

### Q25
> [!INDICATION]
> Comparer des poussées et non les seules vitesses de sortie. Le débit primaire est un facteur commun que l’on peut simplifier.

#### Solution

La poussée totale s’écrit $D_{m1}(c_6+\beta c_7)$. La fraction attribuable au cœur vaut donc

$$\frac{F_c}{F}=\frac{c_6}{c_6+\beta c_7}\simeq0{,}162.$$

**Le flux chaud assure environ 16 % de la poussée ; le flux froid en assure 84 %.** Le jet chaud est légèrement plus rapide, mais cela ne compense pas le rapport des débits en faveur du jet froid.

### Q26
> [!INDICATION]
> La soufflante se trouve avant la séparation des flux. Utiliser la poussée spécifique avec une poussée exprimée en newtons.

#### Solution

L’inversion de la définition de la poussée spécifique suffit :

$$\boxed{D_m=\frac{F}{F_s}\simeq\frac{2{,}0\times10^4}{360}\ \mathrm{kg\,s^{-1}}\simeq55{,}5\ \mathrm{kg\,s^{-1}}}$$

C’est le débit **total** qui traverse la soufflante. Le seul débit du cœur serait plus petit d’un facteur $1+\beta$.

### Q27
> [!INDICATION]
> Refaire mentalement le bilan de quantité de mouvement dans le référentiel du moteur. Quel terme négligé sur le banc ne l’est plus en vol ?

#### Solution

Le flux amont, dans le référentiel du moteur en translation uniforme, possède déjà une quantité de mouvement axiale. Si sa vitesse est $v_0$ vers l’arrière dans ce référentiel et si les tuyères restent adaptées, le bilan devient

$$F_{\mathrm{net}}=D_{m1}c_6+D_{m2}c_7-D_m v_0.$$

À débit et vitesses **relatives d’éjection** identiques, on aurait donc une poussée plus faible en vol. En outre, les états de pression et de température en amont du moteur peuvent changer, donc aussi les vitesses d’éjection. **Le débit trouvé sur banc ne suffit pas à garantir $20\ \mathrm{kN}$ en croisière.**

## Partie III — NOx et production de gaz à effet de serre

Trois questions différentes sont posées à propos des mêmes espèces : combien de NO peut se former à l’équilibre, à quelle vitesse NO s’oxyde ensuite, et quelle énergie lumineuse peut dissocier le produit. Les observables ne se déduisent pas les unes des autres.

### Q28
> [!INDICATION]
> Appliquer la loi de Hess à l’équation telle qu’elle est écrite. Identifier les corps simples pris dans leur état standard de référence.

#### Solution

Le diazote et le dioxygène gazeux ont une enthalpie standard de formation nulle par convention. La réaction $\mathrm{N_2+O_2\longrightarrow 2\,NO}$ forme deux moles de NO par mole d’avancement, d’où

$$\boxed{\Delta_rH^\circ=2(90{,}4)=180{,}8\ \mathrm{kJ\,mol^{-1}}}$$

Le signe positif traduit le caractère **endothermique** de la formation de NO. D’après la loi de van ’t Hoff, la constante d’équilibre de cette réaction augmente avec la température. Cela ne signifie pas que tout le diazote réagit à haute température : il reste à calculer l’équilibre.

### Q29
> [!INDICATION]
> Calculer d’abord la constante d’équilibre à la température demandée. Attention à l’unité de l’entropie.

> [!INDICATION]
> Partir d’une mole d’air. Le nombre total de moles varie-t-il ? Écrire les fractions molaires en fonction de l’avancement avant de faire une approximation.

#### Solution

Dans l’approximation d’Ellingham, $\Delta_rH^\circ$ et $\Delta_rS^\circ$ sont prises indépendantes de la température. On trouve

$$\Delta_rS^\circ=2S_m^\circ(\mathrm{NO})-S_m^\circ(\mathrm{N_2})-S_m^\circ(\mathrm{O_2})
=24{,}7\ \mathrm{J\,mol^{-1}\,K^{-1}}.$$

À $1450\ \mathrm K$, le terme $T\Delta_rS^\circ$ vaut $35{,}8\ \mathrm{kJ\,mol^{-1}}$. On obtient $\Delta_rG^\circ\simeq145{,}0\ \mathrm{kJ\,mol^{-1}}$ puis

$$K^\circ=\exp\left(-\frac{\Delta_rG^\circ}{RT}\right)\simeq6{,}0\times10^{-6}.$$

Pour une mole initiale d’air, notons $x$ l’avancement rapporté à la quantité initiale totale. Les fractions molaires sont directement $0{,}80-x$, $0{,}20-x$ et $2x$ car il y a toujours une mole au total. Dans le quotient des pressions partielles, les facteurs de pression totale se simplifient :

$$K^\circ=\frac{(2x)^2}{(0{,}80-x)(0{,}20-x)}.$$

En première approximation, le dénominateur vaut $0{,}16$, d’où

$$\boxed{y_{\mathrm{NO}}=2x\simeq9{,}8\times10^{-4}\simeq0{,}098\,\%}$$

Vérification : $x$ vaut environ $4{,}9\times10^{-4}$, bien moins que $0{,}20$. On pouvait donc négliger la consommation relative des réactifs, mais pas le facteur 2 devant $x$ pour NO.

### Q30
> [!INDICATION]
> La réaction étudiée n’est plus la formation de NO. Examiner le signe de l’enthalpie libre standard fournie pour l’oxydation de NO, aux températures pertinentes.

#### Solution

Pour (III.2), l’expression fournie donne à $400\ \mathrm K$

$$\Delta_rG^\circ=-114{,}4+0{,}1462\times400=-55{,}9\ \mathrm{kJ\,mol^{-1}}.$$

Il en résulte $K^\circ\simeq2{,}0\times10^7$. À cette température, en partant de NO et de dioxygène en excès sans $\mathrm{NO_2}$, on étudie une réaction très favorisée dans le sens direct, dont le retour est négligeable loin de l’équilibre. À titre de comparaison, le changement de signe de $\Delta_rG^\circ$ se produit vers $114{,}4/0{,}1462\simeq783\ \mathrm K$ et, à $1450\ \mathrm K$, la valeur standard est positive. **La température retenue correspond donc mieux à l’oxydation de NO dans un gaz refroidi qu’à la formation de NO dans la flamme.**

> [!PIEGE]
> Une grande constante d’équilibre ne prouve pas que la réaction est rapide. Ce sont les mesures en fonction du temps qui renseignent la cinétique.

### Q31
> [!INDICATION]
> Comparer la quantité maximale de dioxygène consommable à la quantité initiale dans chaque expérience. Que représente alors la pente du graphe logarithmique ?

> [!INDICATION]
> Les deux expériences diffèrent par une concentration initiale. Soustraire leurs ordonnées à l’origine permet d’éliminer la constante de vitesse.

#### Solution

Essayons une loi de la forme $v=k[\mathrm{NO}]^p[\mathrm{O_2}]^r$. La réaction consommant deux NO pour un $\mathrm{O_2}$, la consommation maximale de dioxygène vaut $5\ \mathrm{\mu mol\,L^{-1}}$. Elle est très petite devant $5000$ ou $2000\ \mathrm{\mu mol\,L^{-1}}$. Dans chaque expérience, $[\mathrm{O_2}]$ peut être remplacée par sa valeur initiale : c’est une **dégénérescence de l’ordre**.

En utilisant les valeurs numériques dans les unités du graphique, on écrit

$$\ln v=p\ln[\mathrm{NO}]+b_j.$$

La pente donne $p$ : $1{,}9871$ et $1{,}9979$ sont toutes deux compatibles avec **l’ordre 2 en NO**. L’ordonnée à l’origine contient la dépendance en dioxygène. Avec l’ajustement supérieur pour la concentration de dioxygène la plus élevée,

$$b_1-b_2=r\ln\left(\frac{[\mathrm{O_2}]_{0,1}}{[\mathrm{O_2}]_{0,2}}\right).$$

Le décalage vertical est $0{,}9389$, pour un rapport de concentrations de $2{,}5$. On obtient $r\simeq1{,}02$ ; on retient **l’ordre 1 en dioxygène**.

Pour déterminer $k$, gardons toutes les concentrations en micromoles par litre et le temps en minutes. Avec les ordres arrondis à leurs valeurs entières, $e^{b_j}$ représente $k[\mathrm{O_2}]_{0,j}$ dans ces unités. L’essai 1 donne $k\simeq4{,}55\times10^{-6}$ et l’essai 2 $k\simeq4{,}44\times10^{-6}$ en $\mathrm{L^2\,\mu mol^{-2}\,min^{-1}}$. En convertissant les deux puissances de quantité de matière et le temps :

$$\boxed{v=k[\mathrm{NO}]^2[\mathrm{O_2}]}$$

$$\boxed{k\simeq4{,}5\times10^6\ \mathrm{L^2\,mol^{-2}\,min^{-1}}\simeq7{,}5\times10^4\ \mathrm{L^2\,mol^{-2}\,s^{-1}}}$$

Les exposants expérimentaux reproduisent la stœchiométrie. Cette correspondance serait imposée pour un acte élémentaire ; on **ne peut pas la déduire de l’équation-bilan seule**.

> [!METHODE]
> Garder jusqu’au bout les unités dans lesquelles la régression a été réalisée. Par ailleurs, l’ordonnée utilise déjà la vitesse d’avancement volumique $v$ : il ne faut pas l’identifier à $-d[\mathrm{NO}]/dt$, qui vaut $2v$.

### Q32
> [!INDICATION]
> Compter les électrons de valence avant d’imposer des octets. Vérifier à la fin la charge totale et l’équivalence entre les deux oxygènes.

#### Solution

Le total est impair : $5+2\times6=17$. Aucun schéma ne peut apparier tous les électrons. Avec l’azote au centre, on place une liaison double d’un côté, une liaison simple de l’autre, et l’électron célibataire sur N :

$$\mathrm O=\overset{\bullet}{\mathrm N}{}^+-\mathrm O^-
\quad\longleftrightarrow\quad
\mathrm O^--\overset{\bullet}{\mathrm N}{}^+=\mathrm O.$$

L’oxygène de la double liaison possède deux doublets non liants et une charge formelle nulle. Celui de la liaison simple possède trois doublets et la charge $-1$. L’azote a la charge formelle $+1$. On vérifie le compte : six électrons liants, dix électrons en doublets libres sur les oxygènes et un électron célibataire.

**Il s’agit d’une molécule radicalaire neutre.** Les deux formules décrivent la mésomérie, non une alternance temporelle entre deux molécules différentes.

### Q33
> [!INDICATION]
> Chercher la radiation la moins énergétique qui permet encore la dissociation. Quelle extrémité de la courbe de rendement faut-il examiner ?

> [!INDICATION]
> Passer de l’énergie d’un photon à une énergie par mole de molécules et contrôler les conversions nanomètre–mètre et joule–kilojoule.

#### Solution

La dissociation considérée enlève **un atome O** : $\mathrm{NO_2\longrightarrow NO+O}$. Dans le modèle à un photon, plus $\lambda$ est grande, moins le photon est énergétique. La limite de dissociation est donc à chercher là où, du côté des grandes longueurs d’onde, la production d’atomes O disparaît. Il ne faut pas chercher le maximum du rendement.

Un photon à la longueur d’onde seuil $\lambda_s$ apporte l’énergie $hc/\lambda_s$ ; pour une mole, l’estimation est

$$\boxed{D\simeq\frac{\mathcal N_Ahc}{\lambda_s}
\simeq\frac{1{,}20\times10^5}{\lambda_s/\mathrm{nm}}\ \mathrm{kJ\,mol^{-1}}}$$

La figure conserve les graduations de $280$ à $420\ \mathrm{nm}$ mais pas le tracé de $\Phi$. Si le seuil se situe dans cette fenêtre, l’énergie est de l’ordre de **quelques centaines de $\mathrm{kJ\,mol^{-1}}$**, entre environ 285 et 427. Pour fixer l’échelle de conversion, $400\ \mathrm{nm}$ donnerait $299\ \mathrm{kJ\,mol^{-1}}$ ; ce n’est pas une lecture attestée du seuil.

La gamme se situe au-dessus des $210\ \mathrm{kJ\,mol^{-1}}$ d’une liaison simple N–O et au-dessous des $630\ \mathrm{kJ\,mol^{-1}}$ d’une liaison double. Cela est cohérent avec les deux liaisons équivalentes de Q32, sans exiger que l’énergie de cette première dissociation soit la moyenne arithmétique des deux valeurs tabulées.

## Partie IV — Aluminium et alliage 2024

La même composition intervient à trois échelles : les atomes dans la maille d’aluminium, le cuivre réparti entre deux phases et les zones anodiques et cathodiques à la surface du matériau. Les pourcentages du diagramme d’alliage sont **massiques**.

### Q34
> [!INDICATION]
> Compter les atomes effectivement contenus dans une maille c.f.c. Sur quelle diagonale deux atomes voisins sont-ils en contact ?

#### Solution

Les huit atomes aux sommets comptent chacun pour un huitième et les six atomes au centre des faces pour un demi. Une maille contient donc quatre atomes. Le long d’une diagonale de face, la distance entre deux sommets correspond à quatre rayons atomiques, d’où $a=2\sqrt2\,r\simeq4{,}04\times10^{-10}\ \mathrm m$.

La masse d’un atome est $M_{\mathrm{Al}}/\mathcal N_A$. En exprimant $M_{\mathrm{Al}}$ en kilogrammes par mole et $a$ en mètres :

$$\boxed{\rho_{\mathrm{Al}}=\frac{4M_{\mathrm{Al}}}{\mathcal N_Aa^3}\simeq2{,}71\times10^3\ \mathrm{kg\,m^{-3}}}$$

La densité par rapport à l’eau vaut $2{,}71$, soit seulement $2{,}71/7{,}8\simeq35\,\%$ de celle de l’acier. L’avantage est donc la **faible masse pour un volume donné**. L’emploi d’un alliage plutôt que de l’aluminium pur répond à une autre contrainte, celle de la tenue mécanique. Cette comparaison de densités n’impose pas que deux pièces dimensionnées pour le même effort aient exactement le même volume.

### Q35
> [!INDICATION]
> Un composé défini a une composition fixe. À son abscisse sur le diagramme, imaginer un prélèvement de 100 grammes et convertir les masses des deux éléments en quantités de matière.

#### Solution

À la verticale d’abscisse $w_\theta$ en fraction massique de cuivre, les quantités d’aluminium et de cuivre sont proportionnelles respectivement à $(1-w_\theta)/M_{\mathrm{Al}}$ et $w_\theta/M_{\mathrm{Cu}}$. L’indice entier de l’aluminium est donc

$$x=\frac{1-w_\theta}{w_\theta}\frac{M_{\mathrm{Cu}}}{M_{\mathrm{Al}}}.$$

Le composé intermétallique attendu dans cette partie du système aluminium–cuivre est **$\mathrm{Al_2Cu}$**, noté $\theta$. On peut préciser comment tester son identification malgré l’absence du trait vertical dans l’extrait. Avec les masses molaires données, les trois hypothèses $x=1,2,3$ placeraient la verticale respectivement à environ $70{,}2\,\%$, $54{,}1\,\%$ et $44{,}0\,\%$ de cuivre. C’est donc **une verticale un peu à droite de la graduation 50 %** qu’il faut vérifier pour $x=2$.

> [!PIEGE]
> Dans $\mathrm{Al_2Cu}$, un atome sur trois est du cuivre, mais le cuivre représente plus de la moitié de la masse. Lire un pourcentage atomique à la place du pourcentage massique conduirait à une autre formule.

### Q36
> [!INDICATION]
> Commencer par les domaines monophasés : liquide, solution solide riche en aluminium et composé défini. Remplir ensuite les zones intermédiaires par paires de phases voisines.

#### Solution

La branche de liquidus partant de l’aluminium pur descend vers l’eutectique ; celle du côté du composé défini rejoint le même point. Au-dessus du liquidus se trouve le liquide homogène. Sous la branche de gauche, les premiers cristaux sont ceux de $\alpha$ ; sous la branche de droite, ce sont ceux de $\theta$. Voici une représentation par coupes horizontales, **de gauche à droite dans le sens des teneurs croissantes en cuivre** :

| Niveau de la coupe | Domaines rencontrés sur la tranche Al–$\mathrm{Al_2Cu}$ |
|---|---|
| Au-dessus des deux liquidus | Liquide $L$. |
| Juste au-dessus de l’isotherme eutectique | $\alpha$ ; $\alpha+L$ ; $L$ ; $L+\theta$ ; composé $\theta$ à son abscisse. |
| Sur l’isotherme eutectique | Équilibre possible entre le liquide de composition eutectique, $\alpha$ et $\theta$ sur le palier. |
| Sous l’eutectique | $\alpha$ à très faible teneur en cuivre ; $\alpha+\theta$ au-delà du solvus ; $\theta$ à l’abscisse du composé. |

Pour reconstruire le croquis, raccorder le solidus de $\alpha$ au point de fusion de l’aluminium pur ; en dessous du palier, tracer le solvus vers les faibles teneurs en cuivre lorsque la température diminue. À droite, le composé défini est représenté par une verticale dans son domaine solide. **Le point d’interrogation du domaine biphasé est $\mathrm{Al_2Cu}$, pas du cuivre métallique pur.**

### Q37
> [!INDICATION]
> Convertir la température avant d’utiliser l’axe vertical. Distinguer la composition de chaque phase de la proportion de cette phase dans l’échantillon.

> [!INDICATION]
> Écrire le bilan du cuivre pour une masse totale unité. Si le cuivre dissous dans la matrice est négligé, où doit se trouver tout le cuivre de l’alliage ?

#### Solution

$300\ \mathrm K$ correspondent à environ $27\,^\circ\mathrm C$ et **non à $300\,^\circ\mathrm C$**. À l’équilibre à basse température, on considère une matrice $\alpha$ pauvre en cuivre et le composé $\theta$. La composition globale est $w_0=0{,}040$. Notons $f_\theta$ la proportion massique du composé. Le bilan élémentaire du cuivre est

$$w_0=(1-f_\theta)w_\alpha+f_\theta w_\theta.$$

On obtient la règle du levier :

$$f_\theta=\frac{w_0-w_\alpha}{w_\theta-w_\alpha}.$$

À température ambiante, dans l’approximation où la teneur résiduelle $w_\alpha$ est négligeable, $w_\theta\simeq0{,}541$ conduit à

$$\boxed{f_\theta\simeq7{,}4\,\%}$$

$$\boxed{f_\alpha\simeq92{,}6\,\%}$$

Contrôle sur 100 grammes : les quelque 7,4 grammes de composé contiennent environ 4 grammes de cuivre. Une solubilité résiduelle positive diminuerait légèrement la quantité nécessaire de composé. Le solvus à $27\,^\circ\mathrm C$ se situe **en dehors de la plage représentée** ; le calcul numérique est une estimation et non une lecture exacte à cette température.

### Q38
> [!INDICATION]
> Séparer deux opérations : mesurer un potentiel par rapport à une valeur stable et faire circuler un courant pour polariser l’échantillon.

#### Solution

Les trois électrodes sont au contact du même électrolyte. Le montage de principe est :

```text
                      potentiostat
 référence ───── entrée de mesure à très grande impédance
 travail   ───── borne de l'échantillon (Al, puis Cu)
 auxiliaire ──── sortie de puissance
```

Le potentiostat mesure et règle la différence de potentiel entre **travail et référence**. La référence, par exemple Ag/AgCl ou une électrode au calomel, doit rester à un potentiel connu ; le courant de son circuit de mesure est pratiquement nul. L’appareil ajuste pour cela le courant qui circule **entre l’auxiliaire et le travail**. L’auxiliaire peut être une contre-électrode de platine de surface suffisante. Le courant enregistré est celui de l’échantillon.

Avec deux électrodes seulement, la seconde devrait servir à la fois de retour de courant et de référence. Sa polarisation varierait avec le courant : on ne saurait plus attribuer les variations de tension au seul métal étudié. Le montage à trois électrodes permet ainsi de tracer **$i$ en fonction du potentiel de l’échantillon**.

### Q39
> [!INDICATION]
> Écrire la réduction en milieu acide, puis ajouter des ions hydroxyde de chaque côté pour passer à l’écriture en milieu basique.

#### Solution

En milieu acide, les protons reçoivent deux électrons pour former une molécule de dihydrogène :

$$2\,\mathrm{H^+}+2e^-\rightleftharpoons\mathrm{H_2(g)}.$$

En ajoutant $2\,\mathrm{OH^-}$ aux deux membres et en formant de l’eau du côté gauche, on obtient l’écriture adaptée au milieu basique :

$$\boxed{2\,\mathrm{H_2O}+2e^-\rightleftharpoons\mathrm{H_2(g)}+2\,\mathrm{OH^-}}$$

On vérifie les quatre atomes d’hydrogène et la charge totale $-2$ dans chaque membre de cette dernière demi-équation.

### Q40
> [!INDICATION]
> Écrire la loi de Nernst pour le couple en milieu acide et faire apparaître le pH. La nature du métal intervient-elle dans le potentiel d’équilibre ou dans le déclenchement mesurable du courant ?

#### Solution

Pour la réduction de deux protons, le quotient intervenant dans la loi de Nernst conduit à

$$E=E^\circ+\frac{RT}{2F_{\mathrm{Far}}}\ln\left(\frac{a_{\mathrm{H^+}}^2}{p_{\mathrm{H_2}}/p^\circ}\right).$$

Avec $E^\circ=0$, $p_{\mathrm{H_2}}=p^\circ$ et $\log_{10}a_{\mathrm{H^+}}=-\mathrm{pH}$, la pente est $-RT\ln10/F_{\mathrm{Far}}$, soit $-0{,}0592\ \mathrm V$ par unité de pH à $298\ \mathrm K$. Il vient

$$\boxed{E^{\circ\prime}_{14}\simeq-0{,}83\ \mathrm V}$$

Le potentiel d’équilibre est **le même sur les deux supports**, mais le dégagement cathodique exige une surtension négative dépendant du métal. Avec la convention arrondie $0{,}06\ \mathrm V$ par unité de pH, le départ de la branche correspond à $-0{,}84-0{,}10=-0{,}94\ \mathrm V$ sur cuivre, et $-0{,}84-1{,}00=-1{,}84\ \mathrm V$ sur aluminium. La réduction de l’eau est donc beaucoup plus facile sur cuivre.

**Contrôle du formulaire.** La valeur physique $F_{\mathrm{Far}}\simeq9{,}65\times10^4\ \mathrm{C\,mol^{-1}}$ est nécessaire ici. Avec $10^3$ comme dans la transcription, le potentiel à pH 14 serait voisin de $-8{,}3\ \mathrm V$, en contradiction avec les deux branches repérées de la figure 12.

### Q41
> [!INDICATION]
> Choisir sur la figure 12 une dissolution métallique et une réduction qui peut lui être couplée. Additionner les deux demi-équations en éliminant les électrons.

#### Solution

L’aluminium constitue la zone anodique active : $\mathrm{Al\longrightarrow Al^{3+}+3e^-}$. Les électrons peuvent atteindre une zone riche en cuivre, où la surtension de réduction de l’eau est moins défavorable. **Le cuivre sert de site cathodique ; il n’est pas consommé par le bilan.**

Deux oxydations de Al libèrent six électrons, nécessaires à trois réductions de l’eau de Q39. Le bilan correspondant aux branches tracées est

$$\boxed{2\,\mathrm{Al}+6\,\mathrm{H_2O}\longrightarrow2\,\mathrm{Al^{3+}}+3\,\mathrm{H_2}+6\,\mathrm{OH^-}}$$

Cette écriture distingue les espèces produites aux deux sites. Si les ions se rencontrent et précipitent, le bilan global peut aussi s’écrire

$$2\,\mathrm{Al}+6\,\mathrm{H_2O}\longrightarrow2\,\mathrm{Al(OH)_3(s)}+3\,\mathrm{H_2}.$$

En fond de piqûre acide, l’écriture utilisant les protons est $2\,\mathrm{Al}+6\,\mathrm{H^+}\longrightarrow2\,\mathrm{Al^{3+}}+3\,\mathrm{H_2}$. Ces écritures ne supposent pas que le pH et la spéciation soient uniformes dans toute la cavité.

### Q42
> [!INDICATION]
> À circuit extérieur ouvert, que vaut la somme algébrique des courants ? Pour faire apparaître une intersection, modifier le signe de l’une des ordonnées.

#### Solution

Sur un diagramme de courants signés, la branche d’oxydation de Al est positive et croissante vers les potentiels élevés. La branche de réduction de l’eau sur Cu se développe vers les courants négatifs quand le potentiel diminue. Pour lire le courant interne de la pile, on porte $-i_c$ à la place de $i_c$ :

```text
intensité ↑     −ic : eau/Cu    ia : aluminium
          │          ╲          ╱
          │            ╲      ╱
    Icorr │···············×
          │            ╱  ┊  ╲
          └───────────────┼────────→ potentiel
                         Ecorr
```

Au croisement, $i_a+i_c=0$ : **aucun courant ne sort de l’ensemble**, mais les deux demi-réactions débitent avec la même intensité non nulle. L’abscisse est le potentiel de corrosion commun. Pour les seuils de la figure 12, il se situe au-dessus de $-1{,}66\ \mathrm V$ pour que Al puisse s’oxyder et au-dessous de $-0{,}94\ \mathrm V$ pour que l’eau puisse se réduire sur Cu. L’ordonnée est $I_{\mathrm{corr}}=i_a=-i_c$. Il n’y a pas d’échelle de courant permettant un chiffrage.

Les électrons passent de la zone anodique à la zone cathodique par le métal, tandis que les ions assurent la conduction dans le liquide. On a bien les deux électrodes et les deux chemins de conduction d’une **pile locale**, dont les électrodes sont directement en contact.

> [!METHODE]
> L’égalité porte sur des courants totaux. Si les courbes étaient données en densités de courant pour des surfaces actives différentes, il faudrait multiplier chaque densité par la surface correspondante avant de chercher l’équilibre.

### Q43
> [!INDICATION]
> Repérer l’espèce libre qui intervient dans Nernst pour le couple de l’aluminium. Traiter séparément l’effet du pH sur la branche cathodique.

#### Solution

À potentiel d’équilibre pour l’aluminium,

$$E_{\mathrm{Al}}=E^\circ_{\mathrm{Al^{3+}/Al}}+\frac{RT}{3F_{\mathrm{Far}}}\ln a_{\mathrm{Al^{3+}}}.$$

Les chlorures fixent l’aluminium(III) sous forme $\mathrm{AlCl_4^-}$. À teneur totale en aluminium dissous donnée, l’activité **libre** de $\mathrm{Al^{3+}}$ diminue. Le potentiel d’équilibre baisse ; la **branche anodique se déplace vers la gauche** sur l’axe des potentiels. L’oxydation peut ainsi débiter à des potentiels plus négatifs.

Pour le dihydrogène, la pente $dE/d\mathrm{pH}$ est négative. Au fond de la piqûre, le passage à un pH inférieur à 3 déplace donc l’équilibre vers des potentiels **plus positifs**. À surtension inchangée, la **branche cathodique locale se déplace vers la droite**. Ce second effet s’applique là où l’électrolyte s’acidifie, pas nécessairement à une surface éloignée restée au pH du milieu marin. La réduction du milieu devient possible plus facilement, y compris sur l’aluminium actif en milieu suffisamment acide.

Sur la construction en intensités de Q42, ces effets tendent à **augmenter le courant de corrosion**. La dissolution crée ainsi des conditions qui favorisent sa poursuite. En revanche, sans les deux courbes quantitatives, on ne peut pas conclure à un sens universel de déplacement du potentiel mixte.

### Q44
> [!INDICATION]
> Examiner si les nombres d’oxydation changent entre les deux espèces. Chercher ensuite la condition de saturation en hydroxyde d’aluminium.

#### Solution

L’aluminium est au degré $+\mathrm{III}$ dans les deux espèces : la frontière n’est pas une frontière redox. À l’apparition du précipité, l’équilibre de dissolution donne

$$K_s=a_{\mathrm{Al^{3+}}}a_{\mathrm{OH^-}}^3.$$

À la concentration de travail, dans la convention du diagramme, on prend $a_{\mathrm{Al^{3+}}}=c_t/c^\circ$. Le produit ionique de l’eau donne $a_{\mathrm{OH^-}}=10^{\mathrm{pH}-\mathrm pK_e}$. En prenant le logarithme décimal, on trouve

$$-\mathrm pK_s=\log_{10}(c_t/c^\circ)+3(\mathrm{pH}-\mathrm pK_e).$$

La frontière a donc pour équation

$$\boxed{\mathrm{pH}=\mathrm pK_e-\frac{\mathrm pK_s+\log_{10}(c_t/c^\circ)}{3}}$$

Pour $c_t=1\ \mathrm{mol\,L^{-1}}$, elle se situe à **$\mathrm{pH}=14-33/3=3$**. Elle est verticale car aucune des conditions écrites ne dépend de $E$. À plus faible pH, l’ion libre est favorisé ; du côté des pH croissants, l’hydroxyde peut précipiter.

### Q45
> [!INDICATION]
> Comparer le point de vue du fond de piqûre acide et celui du milieu extérieur à pH 8. Quelle propriété un dépôt doit-il avoir pour vraiment protéger le métal ?

#### Solution

Dans la cavité acide, l’aluminium oxydé peut rester en solution ; la complexation par les chlorures contribue à maintenir cet état actif. Mais la consommation locale de protons, la production d’ions hydroxyde aux sites cathodiques ou un renouvellement du liquide de la cavité peuvent faire **remonter le pH**. Dans le domaine intermédiaire de pH du diagramme, notamment autour de 8 pour l’aluminium(III), c’est $\mathrm{Al(OH)_3(s)}$ qui est stable.

Si le produit $a_{\mathrm{Al^{3+}}}a_{\mathrm{OH^-}}^3$ atteint le seuil de précipitation, un hydroxyde peut se déposer. **La passivation exige que le film soit continu et adhérent sur le métal actif** : il sépare alors ce métal de l’électrolyte, limite les échanges et réduit fortement le courant anodique. Un simple précipité en suspension n’aurait pas le même effet.

La frontière à pH 3 est celle du diagramme fourni à sa concentration de travail, sans prise en compte explicite des complexes chlorés. La repassivation est donc une **possibilité**, non la conséquence automatique du pH extérieur si le fond de la cavité reste acide.

## Bilan

- **Projeter avant de simplifier.** Portance et traînée suivent les axes liés à la trajectoire ; la poussée suit le fuselage. Écrire les deux projections permet de voir quand on peut remplacer la condition exacte par $L\simeq mg$.
- **Choisir le bon optimum.** Un sommet de $C_y$ renseigne sur la vitesse minimale ; une tangente à la polaire issue de l’origine renseigne sur la distance maximale de plané. Ce sont deux constructions différentes.
- **Identifier ce qui traverse la frontière du système.** L’arbre échange de la puissance ; les jets emportent de la quantité de mouvement. Dans les deux cas, le choix du débit est aussi important que celui de la formule.
- **Lire une expérience avec ses unités.** Une pente logarithmique fournit un ordre ; une ordonnée à l’origine contient une constante numérique qui dépend des unités choisies. Un rendement quantique, lui, permet de repérer un seuil énergétique.
- **Distinguer composition, équilibre et vitesse d’attaque.** Le levier traduit un bilan de matière, le diagramme potentiel-pH donne des domaines de stabilité, et les branches courant-potentiel déterminent le courant de corrosion. Aucun de ces outils ne remplace les deux autres.
