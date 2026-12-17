# X PC — Physique A 2018 · Corrigé guidé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | GPT-6.2 Sol | ultra · standard | non renseignée | — |

## Présentation du sujet

L’épreuve dure quatre heures, sans calculatrice. L’exercice de réflexion sur le cuivre et le problème sur les ondes gravitationnelles sont indépendants. L’énoncé recommande de consacrer au plus 30 % du temps à l’exercice, soit environ 1 h 10. Les applications numériques sont demandées à un chiffre significatif. Conserver des chiffres de garde dans les lectures de courbes permet d’évaluer la compatibilité des données avec les lois testées.

Dans l’exercice, la difficulté est de choisir une description du métal adaptée à une onde lumineuse et de justifier les conditions de raccordement. Le problème part d’une orbite newtonienne, puis fait intervenir l’interférométrie (Q1 à Q7). On utilise ensuite un premier signal pour tester la loi intégrée et obtenir un ordre de grandeur de masse et une contrainte de vitesse (Q8 à Q11). Le second signal sert à lire des fréquences, comprendre la localisation par retards et tester le caractère quasi périodique de l’inspirale (Q12 à Q19).

Les Q1 à Q3, Q5 à Q6, Q9, Q11 et Q18 mobilisent des outils directs. Réserver une lecture posée des axes aux Q8, Q12, Q13 et Q16. Sur ces questions, identifier la crête cohérente ou les oscillations reconstruites avant de relever les valeurs.

## Exercice

**Rappel de cours.** Pour une onde plane transverse, le champ magnétique se déduit de Maxwell-Faraday. À l’interface, le raccordement des champs tangents fixe leurs amplitudes. Dans un milieu absorbant, la partie imaginaire du nombre d’onde fixe la décroissance spatiale du champ.

> [!INDICATION]
> Écrire les champs incident, réfléchi et transmis avec une même convention de phase. Quel signe prend la composante magnétique lorsque le sens de propagation s’inverse ?

> [!INDICATION]
> Introduire le courant induit dans Maxwell-Ampère, choisir la branche physique de l’indice du cuivre, puis raccorder les deux champs tangents à la surface.

#### Solution

On place l’interface en $z=0$, le vide occupant $z<0$. Le bloc de cuivre est assimilé à un milieu linéaire, homogène, isotrope et non magnétique, épais devant la profondeur de pénétration. On néglige ainsi tout retour d’onde de sa face arrière. En régime monochromatique de convention $e^{-i\omega t}$, on note $\sigma(\omega)$ sa conductivité complexe et $\varepsilon_{b,r}$ sa permittivité relative due aux charges liées. La loi d’Ohm locale et l’équation de Maxwell-Ampère donnent

$$\nabla\times\vec H=(\sigma-i\omega\varepsilon_0\varepsilon_{b,r})\vec E$$

En regroupant les deux contributions sous la forme d’un courant de déplacement effectif, on obtient

$$\varepsilon_{\mathrm{eff},r}=\varepsilon_{b,r}+\frac{i\sigma(\omega)}{\varepsilon_0\omega}$$

L’équation d’onde transverse dans le cuivre donne $k=Nk_0$, où $k_0=\omega/c$. L’indice $N$ est choisi sur la branche passive, avec une onde sortante ou décroissante dans $z>0$.

$$N^2=\varepsilon_{\mathrm{eff},r}$$

Pour une polarisation suivant $\vec e_x$, les amplitudes électriques incidente, réfléchie et transmise sont $E_i$, $E_r$ et $E_t$. Leurs facteurs spatiaux respectifs sont $e^{ik_0z}$, $e^{-ik_0z}$ et $e^{iNk_0z}$. Le champ magnétique est dirigé suivant $\vec e_y$ et change de signe relatif pour l’onde réfléchie, par la relation de Maxwell-Faraday. Avec $Z_0=\mu_0c$, les amplitudes de $H_y$ sont ainsi $E_i/Z_0$, $-E_r/Z_0$ et $NE_t/Z_0$. Les composantes tangentielles de $\vec E$ et de $\vec H$ sont continues. Dans ce modèle, le courant induit est volumique et aucune nappe de courant singulière n’est imposée.

$$E_i+E_r=E_t$$

$$E_i-E_r=NE_t$$

En posant $r=E_r/E_i$, le coefficient de réflexion de l’amplitude électrique vaut

$$\boxed{r=\frac{1-N}{1+N}}$$

La réflectivité en puissance est $R=|r|^2$, puisque les deux ondes du vide ont la même impédance. La fraction de puissance qui entre dans le métal est

$$1-R=\frac{4\operatorname{Re}N}{|1+N|^2}$$

Si $\operatorname{Im}N>0$, l’amplitude dans le métal décroît sur la longueur suivante.

$$\delta=\frac{1}{k_0\operatorname{Im}N}$$

Les électrons de conduction répondent au champ appliqué. Dans le modèle de Drude, un électron de masse $m_e$ suit la force électrique $-e\vec E$ et subit un frottement linéaire caractérisé par un temps $\tau$. Sa vitesse harmonique $\vec u$ vérifie

$$m_e(\tau^{-1}-i\omega)\vec u=-e\vec E$$

Pour une densité électronique $n$, le courant volumique vaut $-ne\vec u$. On en déduit

$$\sigma(\omega)=\frac{ne^2}{m_e(\tau^{-1}-i\omega)}$$

Si les pertes sont faibles sur une période et si la contribution des charges liées est assimilée à celle du vide, on obtient $N^2\simeq 1-\omega_p^2/\omega^2$, où $\omega_p^2=ne^2/(\varepsilon_0m_e)$. Dans ce modèle, en dessous du seuil plasma, $N$ est essentiellement imaginaire et le champ transmis est évanescent. Dans la limite de forte réponse métallique $|N|\gg1$, **la réflexion est presque totale et le champ électrique réfléchi est presque en opposition de phase**. Pour le cuivre absorbant, la fraction de puissance qui entre dans le bloc est dissipée. Le calcul fournit $r$ en fonction de la réponse du cuivre à la fréquence du laser hélium-néon. Une valeur numérique demande des constantes optiques à cette fréquence.

Dans le modèle de Drude, les deux facteurs $-e$, dans la force électrique et dans le courant, donnent le signe positif de la conductivité dans la limite statique. À la fréquence du laser, le terme d’inertie entraîne un déphasage de la réponse. La réflexion provient du courant induit dans la couche de pénétration. La réponse des charges liées et les pertes influencent les valeurs optiques réelles.

> [!PIEGE]
> La conductivité continue est un paramètre de basse fréquence. Son emploi dans une formule d’effet de peau suppose une réponse ohmique presque instantanée et un courant de conduction dominant. La fréquence du laser impose de discuter ce domaine de validité.

> [!METHODE]
> L’inversion du sens de propagation renverse le champ magnétique pour un champ électrique de direction fixée. Dans la limite d’un conducteur parfait, $E_i$ et $E_r$ se compensent à l’interface, ce qui permet de retrouver le signe de $r$ à partir de la condition sur le champ tangent.

## Problème

**Rappels de cours.** Le centre de masse de deux corps de même masse est au milieu du segment qui les joint. Leur énergie potentielle mutuelle est $-GM^2/d$. Pour comparer des signaux, on utilise une période locale quand la fréquence est suffisamment stable sur un cycle. Pour des fronts plans, l’écart d’arrivée sur deux capteurs est la distance projetée sur la direction de propagation divisée par leur vitesse.

### Q1

> [!INDICATION]
> Placer le centre de masse et distinguer la distance séparant les astres du rayon de la trajectoire de chacun.

#### Solution

Chaque astre décrit un cercle de rayon $d/2$ autour du centre de masse. La gravitation due à l’autre astre fournit la force centripète.

$$M\Omega^2\frac{d}{2}=\frac{GM^2}{d^2}$$

La fréquence de rotation vaut

$$\boxed{f_{\mathrm{rot}}=\frac{1}{2\pi}\sqrt{\frac{2GM}{d^3}}}$$

> [!PIEGE]
> La distance entre les deux masses intervient dans la loi de gravitation. Le rayon du mouvement autour du barycentre intervient dans l’accélération centripète. Pour des masses égales, ces longueurs diffèrent d’un facteur deux.

### Q2

> [!INDICATION]
> Chercher une interaction où une source variable agit à distance. Penser au champ mesuré loin d’une antenne parcourue par un courant alternatif.

#### Solution

Un dipôle électrique oscillant constitue une analogie. Une variation des positions ou des courants des charges modifie le champ électromagnétique à distance après le temps de propagation. **Dans le vide, la perturbation se propage à la vitesse $c$.**

En champ lointain, une modulation du dipôle à l’instant $t_0$ modifie le signal à la distance $R$ autour de l’instant $t_0+R/c$. On retrouve ainsi la distinction entre le champ statique, qui décrit un régime établi, et la propagation d’une variation de la source.

### Q3

> [!INDICATION]
> Observer la binaire après une demi-révolution en imaginant que les astres sont indiscernables.

> [!INDICATION]
> Pour déterminer le premier motif variable, suivre l’orientation de la droite portant les deux astres ou écrire les produits quadratiques de leurs coordonnées.

#### Solution

Après une demi-révolution, les deux masses égales ont échangé leurs places et leurs vitesses. La configuration de la source est donc identique. Le premier motif variable a bien cette période. Par exemple, si un astre est aux coordonnées $x=(d/2)\cos\Omega t$ et $y=(d/2)\sin\Omega t$, les deux astres contribuent de la même façon aux moments en $x^2-y^2$ et en $2xy$. Ces moments varient respectivement en $\cos(2\Omega t)$ et en $\sin(2\Omega t)$. Le retard de propagation jusqu’à un point fixe décale les phases et conserve la période.

$$\boxed{f=2f_{\mathrm{rot}}}$$

Cette fréquence est celle de la composante dominante, lorsque l’antenne y est sensible.

> [!METHODE]
> Pour repérer la périodicité d’une source, appliquer la rotation à tout le système et demander quelles grandeurs physiques reviennent à leur valeur initiale. En suivant une seule masse étiquetée, on trouverait la période du mouvement individuel. Les moments quadratiques tiennent compte des deux masses et rendent le doublement explicite.

### Q4

> [!INDICATION]
> Suivre les deux faisceaux de la séparatrice aux miroirs puis jusqu’à leur recombinaison. Quelle longueur supplémentaire chacun parcourt-il si son bras s’allonge ?

> [!INDICATION]
> Relier une variation d’une frange à un déphasage d’un tour. Ensuite, exprimer le déplacement dû à une déformation relative donnée.

#### Solution

Une séparatrice $S$ partage le faisceau du laser en deux faisceaux dirigés vers les miroirs $M_x$ et $M_y$. Au retour sur $S$, les deux faisceaux se recombinent vers le photodétecteur $D$.

~~~text
             M_y
              |
              |
Laser ------> S -------- M_x
              |
              v
              D
~~~

Si $L_x$ et $L_y$ sont les longueurs des bras, le déphasage lié à leurs allers-retours vaut, à une constante instrumentale près,

$$\Delta\phi=\frac{4\pi}{\lambda}(L_x-L_y)$$

Une frange correspond donc à $\delta(L_x-L_y)=\lambda/2$, soit une échelle de quelques $10^{-7}\ \mathrm m$ en lumière visible. Une variation d’intensité mesurable sur le flanc d’une frange résout une fraction de cette échelle. La plus petite variation accessible dépend du bruit et du dispositif optique. Pour deux bras de longueur $L$ et une déformation différentielle effective $h_{\mathrm{diff}}$, le signal s’écrit, tant que le trajet reste court devant la longueur d’onde gravitationnelle,

$$\delta(L_x-L_y)=Lh_{\mathrm{diff}}$$

Des bras kilométriques convertissent une déformation de l’ordre de $10^{-21}$ en un déplacement de l’ordre de $10^{-18}\ \mathrm m$. **À déformation et orientation données, allonger les bras augmente le déplacement différentiel et le signal de phase.**

Pour deux faisceaux de même intensité, l’intensité recombinée varie comme $1+\cos\Delta\phi$ à une constante de phase près. Autour d’une phase où cette courbe a une pente non nulle, une petite variation de longueur produit une variation d’intensité au premier ordre.

> [!PIEGE]
> Bien distinguer l’échelle de déplacement qui déplace le signal d’une frange et la résolution obtenue en mesurant une petite variation de phase. Le facteur deux dans la différence de marche vient du trajet aller-retour.

### Q5

> [!INDICATION]
> Écrire l’énergie du système entier sur une orbite circulaire. Utiliser Q1 pour éliminer la vitesse avant d’étudier le signe d’une dérivée.

#### Solution

Si l’évolution est lente à l’échelle d’une révolution, l’orbite est approximativement circulaire à chaque instant. La vitesse de chaque astre est $v=\Omega d/2$ et leur énergie cinétique totale est $Mv^2$. Avec Q1, les énergies cinétique et potentielle mutuelle valent

$$E_{\mathrm c}=\frac{GM^2}{2d}$$

$$E_{\mathrm p}=-\frac{GM^2}{d}$$

On en déduit

$$E_{\mathrm m}=-\frac{GM^2}{2d}$$

La dérivée de $E_{\mathrm m}$ par rapport à $d$ est strictement positive. La puissance rayonnée fait diminuer $E_{\mathrm m}$. **La distance $d$ décroît et la fréquence orbitale augmente.**

> [!METHODE]
> La perte d’énergie porte sur la somme de l’énergie cinétique et de l’énergie potentielle. Lorsque les astres se rapprochent, leur vitesse augmente et l’énergie potentielle devient plus négative. La baisse d’énergie potentielle l’emporte sur la hausse de l’énergie cinétique.

### Q6

> [!INDICATION]
> Utiliser le résultat énergétique pour déterminer le sens d’évolution de la fréquence.

> [!INDICATION]
> Trouver une puissance de $f$ dont la dérivée est constante. Déterminer l’instant où cette puissance s’annule dans la solution intégrée.

#### Solution

Puisque $f\propto d^{-3/2}$ et que $d$ décroît, $\dot f>0$ et donc **$K>0$**. Pour $f(t_0)=f_0>0$, la séparation des variables donne

$$\frac{\mathrm d}{\mathrm dt}f^{-8/3}=-\frac83K$$

$$f^{-8/3}(t)=f_0^{-8/3}-\frac83K(t-t_0)$$

En posant $t_c=t_0+3/(8Kf_0^{8/3})$, on obtient pour $t<t_c$

$$\boxed{f(t)=\left[\frac83K(t_c-t)\right]^{-3/8}}$$

La courbe est croissante et convexe. Elle est peu pentue loin de $t_c$, puis se redresse vers l’asymptote verticale $t=t_c$ du modèle.

~~~text
f                         : t_c
^                      /  :
|                    _/   :
|                 __/     :
|            ____/        :
|___________/             :
+----------------------------> t
~~~

La convexité se vérifie aussi en dérivant la loi d’évolution. Pour $K>0$, l’expression est strictement positive.

$$\ddot f=\frac{11}{3}K^2 f^{19/3}$$

> [!METHODE]
> Une loi $\dot f=Kf^p$ avec $p\ne1$ rend la variable $f^{1-p}$ affine en temps. Cette variable sert aussi à vérifier le modèle sur des données et à en estimer la constante.

### Q7

> [!INDICATION]
> Interpréter la montée de la fréquence en termes de taille de l’orbite, puis repérer où la description par une suite d’orbites circulaires atteint sa limite.

#### Solution

Les deux astres se rapprochent en suivant des spirales autour de leur centre de masse. Le resserrement des orbites accélère la rotation et le balayage en fréquence. À la fin de l’inspirale, l’évolution n’est plus lente devant la période orbitale et les astres fusionnent en un seul objet. **La divergence de Q6 est celle d’une extrapolation de l’inspirale.**

La dernière partie du mouvement réclame une nouvelle description. Pour des étoiles à neutrons, leur taille et la déformation croissante des astres interviennent près de la fusion. Le modèle mécanique des questions précédentes décrit l’évolution qui y conduit.

### Q8

> [!INDICATION]
> Suivre la crête du signal. Prélever des points suffisamment éloignés de la fusion et lire leurs fréquences par interpolation logarithmique.

> [!INDICATION]
> Former des couples d’instants séparés par le même facteur de temps restant. Quelle propriété prévoit une loi de puissance sur l’axe des ordonnées ?

#### Solution

Sur la crête du signal de la figure 1, on relève les valeurs approximatives suivantes. Les fréquences intermédiaires entre graduations sont lues sur un axe logarithmique.

| Temps avant la fusion, $-t$ (s) | 8 | 4 | 2 | 1 | 0,4 |
| --- | ---: | ---: | ---: | ---: | ---: |
| Fréquence lue (Hz) | 62 | 80 | 105 | 137 | 190 |

En prenant l’origine de la figure pour $t_c$, la loi de Q6 donne $f\propto(-t)^{-3/8}$. Chaque division par deux du temps restant correspond alors au même accroissement sur l’axe logarithmique.

$$\Delta\log_{10}(f/\mathrm{Hz})=\frac38\log_{10}2$$

Cet accroissement vaut environ $0{,}11$. Les trois premiers rapports de fréquences valent environ $1{,}29$, $1{,}31$ et $1{,}30$, proches de $2^{3/8}\simeq1{,}30$. Pour le dernier intervalle, le facteur attendu est $(1/0{,}4)^{3/8}\simeq1{,}4$. Le rapport lu $190/137$ vaut également environ $1{,}4$. **La variation observée est compatible avec la loi de Q6 et un temps extrapolé $t_c$ proche de zéro.**

Une autre vérification consiste à placer $f^{-8/3}$ en ordonnée et $t$ en abscisse. Les points doivent s’aligner, avec une pente de signe négatif et une extrapolation vers zéro près de l’instant de fusion. Cette représentation expérimentalement équivalente fournit $K$ par la pente.

> [!METHODE]
> Sur l’axe logarithmique, des hauteurs égales correspondent à des rapports égaux. On peut donc comparer trois divisions successives du temps restant par deux sans convertir chaque position verticale au hertz près. La dispersion de la crête fixe la précision utile, surtout quand elle se redresse.

### Q9

> [!INDICATION]
> Déterminer d’abord la dimension de $K$ en se servant des deux membres de l’équation (1). Chercher ensuite une combinaison de $G$, $M$ et $c$ qui a la dimension d’un temps.

#### Solution

Comme $[\dot f]=\mathsf T^{-2}$ et $[f]=\mathsf T^{-1}$, on a $[K]=\mathsf T^{5/3}$. Pour $K=A M^aG^bc^\gamma$, l’annulation des exposants de masse et de longueur impose $a-b=0$ et $3b+\gamma=0$. L’exposant de temps donne $-2b-\gamma=5/3$. Il vient

$$\boxed{K=A\left(\frac{GM}{c^3}\right)^{5/3}}$$

Le facteur $A$ est sans dimension et positif.

> [!METHODE]
> Quand un produit de paramètres a déjà la dimension voulue au bon exposant, la méthode des puissances sert à vérifier l’unicité de la combinaison. Ici les trois relations d’exposants sont indépendantes. Le coefficient sans dimension devra être obtenu par un modèle dynamique plus détaillé ou mesuré à partir d’une masse connue.

### Q10

> [!INDICATION]
> Utiliser la relation intégrée de Q6 pour estimer $K$ à partir de la distance horizontale à la fusion et d’une fréquence lue.

> [!INDICATION]
> Inverser Q9. Examiner le rôle de la constante sans dimension avant de comparer à une masse stellaire.

#### Solution

Avec $t_c\simeq0$, chaque point de Q8 fournit une estimation par

$$K=\frac{3 f^{-8/3}(t)}{8(-t)}$$

La lecture près de $t=-2\ \mathrm s$ à environ $10^2\ \mathrm{Hz}$ donne $K$ de l’ordre de $10^{-6}\ \mathrm{s}^{5/3}$. Les lectures de Q8 avec chiffres de garde donnent toutes environ $8\times10^{-7}\ \mathrm{s}^{5/3}$. D’après Q9,

$$M=\frac{c^3}{G}\left(\frac KA\right)^{3/5}$$

$$\boxed{M\simeq 8\times10^{31}A^{-3/5}\ \mathrm{kg}}$$

Prendre $A$ de l’ordre de l’unité donnerait une masse individuelle d’ordre $10^{32}\ \mathrm{kg}$, soit plusieurs dizaines de masses solaires avec $M_\odot\simeq2\times10^{30}\ \mathrm{kg}$. C’est beaucoup pour une étoile à neutrons. La figure détermine la combinaison $A^{3/5}M$. Il faut une prédiction de $A$ pour en extraire la masse.

Sans calculatrice, prendre $c^3/G\simeq 4\times10^{35}\ \mathrm{kg}\,\mathrm{s}^{-1}$ et $K^{3/5}\sim 10^{-3{,}6}\ \mathrm s$. Cette dernière puissance de dix est de quelques $10^{-4}\ \mathrm s$, ce qui retrouve directement l’ordre de grandeur du produit mesurable $A^{3/5}M$.

> [!PIEGE]
> La méthode dimensionnelle laisse libres les facteurs numériques. Ici la comparaison à une masse astrophysique change sensiblement si $A$ dépasse l’unité de plusieurs ordres de grandeur. Comparer deux binaires modélisées de la même façon, comme à la Q16, élimine ce coefficient.

### Q11

> [!INDICATION]
> Convertir la distance en temps de parcours à la vitesse de la lumière. Écrire les deux durées de propagation avant de faire une approximation.

#### Solution

On suppose les deux émissions simultanées et issues d’une même source à la distance $D$. L’arrivée des ondes gravitationnelles précède celle du rayonnement électromagnétique de $\Delta t=2\ \mathrm s$. Il vient

$$\Delta t=\frac{D}{c}-\frac{D}{v_g}$$

$$\frac{v_g-c}{c}=\frac{\Delta t}{D/c-\Delta t}$$

Le temps de parcours de la lumière est $D/c\simeq10^8$ années, soit $3\times10^{15}\ \mathrm s$. À un chiffre significatif,

$$\boxed{\frac{v_g-c}{c}\simeq 7\times10^{-16}}$$

Dans cette hypothèse, $v_g$ est très légèrement supérieure à $c$. Un décalage des émissions à la source contribue lui aussi au retard mesuré. Les deux secondes sont compatibles avec des vitesses égales si le rayonnement électromagnétique a été émis plus tard.

> [!METHODE]
> Partir d’une différence de durées permet de déterminer le signe avant l’approximation. Le petit paramètre est le retard mesuré divisé par le temps de vol. Il gouverne la précision relative sur la vitesse sous l’hypothèse de simultanéité.

### Q12

> [!INDICATION]
> Sur la courbe grise de L1, sélectionner deux maxima voisins à différents endroits du signal. Lire leur écart temporel sur le panneau du bas.

> [!INDICATION]
> Comparer l’inverse de chaque écart à la fréquence lue sur la crête du haut à l’instant milieu.

#### Solution

Dans le panneau inférieur de L1, on relève des maxima successifs de la bande reconstruite vers $0{,}469$, $0{,}487$, $0{,}503$, $0{,}514$ et $0{,}522\ \mathrm s$. L’inverse de l’intervalle entre deux maxima estime la fréquence à l’instant milieu. Les lectures ci-dessous sont approximatives.

| Instant milieu (s) | Période lue (ms) | Fréquence déduite (Hz) | Crête du panneau supérieur (Hz) |
| ---: | ---: | ---: | ---: |
| 0,48 | 18 | 50 | 50–60 |
| 0,51 | 11 | 90 | 90–100 |
| 0,52 | 8 | $1\times10^2$ | 100–130 |

**Les deux représentations sont compatibles** compte tenu de la largeur de la crête, du bruit et de la rapidité de la variation en fin de signal.

Les instants du tableau correspondent au milieu des intervalles entre maxima. C’est un repère adapté pour une fréquence croissante. Vers la fin, la fréquence change fortement sur un seul intervalle, et la comparaison est alors une moyenne locale. La bande grise du bas permet de suivre le motif cohérent quand les oscillations rapides du trait fin rendent les maxima ambigus.

> [!METHODE]
> Pour mieux résister au bruit, on peut chronométrer plusieurs cycles. Dans un signal modulé, cette moyenne est représentative d’une fréquence locale seulement sur un intervalle où la fréquence bouge peu.

### Q13

> [!INDICATION]
> À la taille de la Terre, dessiner deux fronts successifs comme des droites perpendiculaires à la direction d’arrivée dans le plan du schéma.

> [!INDICATION]
> Comparer des repères semblables dans les deux signaux et projeter le segment qui joint les détecteurs sur la direction de la source.

#### Solution

La source étant très éloignée, ses fronts d’onde peuvent être assimilés à des plans à l’échelle terrestre. On note $\vec n$ le vecteur unitaire pointant vers la source, opposé au sens de propagation, et $\vec b=\overrightarrow{H_1L_1}$. Le schéma montre une direction compatible avec une arrivée plus précoce à L1.

~~~text
              ↗ n (vers la source)
             /
            / θ
          H1 ---------------- L1
                  b →
~~~

Un front d’onde vérifie $ct+\vec n\cdot\vec r=\mathrm{constante}$. En prenant la vitesse de propagation égale à $c$ à la précision requise,

$$\boxed{t_{H_1}-t_{L_1}=\frac{\vec b\cdot\vec n}{c}}$$

La projection $\vec b\cdot\vec n$ est $\lVert\vec b\rVert\cos\theta$.

La distance de $3\times10^3\ \mathrm{km}$ donne un retard maximal de $10\ \mathrm{ms}$. L’extrémité haute du signal temps-fréquence est vers $0{,}522\ \mathrm s$ à L1 et $0{,}530\ \mathrm s$ à H1. Le retard positif est donc d’environ $8\ \mathrm{ms}$, à quelques millisecondes près. On lit $\cos\theta\simeq0{,}8$, soit **un angle de l’ordre de $40^\circ$** avec la direction H1 vers L1. Le retard fixe la projection de $\vec n$ sur cette base.

> [!PIEGE]
> Le vecteur pointant vers la source est de sens opposé au vecteur propagation. Avec la base orientée de H1 vers L1, une projection positive de la direction de la source met L1 en avant de H1 face au front arrivant. Un retard supérieur à la durée de traversée de la base serait incompatible avec la géométrie du modèle.

### Q14

> [!INDICATION]
> Traduire les retards en contraintes de projection sur le vecteur unitaire pointant vers la source. Que devient chaque projection si l’on réfléchit ce vecteur dans le plan des détecteurs ?

#### Solution

Un seul retard fixe une projection de $\vec n$. Les directions possibles décrivent un cône autour de $\vec b$, donc en général un cercle sur la sphère céleste. Un troisième détecteur non aligné fournit un second retard indépendant. Les deux projections déterminent la composante de $\vec n$ dans le plan des bases. La norme unité fixe la valeur absolue de sa composante normale. **Il reste en général deux directions symétriques par rapport à ce plan.** Elles coïncident si la direction appartient au plan. Les réponses en amplitude et en polarisation des antennes peuvent aider à les départager, de même qu’un retard sur une base sortant de ce plan.

On peut aussi construire la solution dans l’espace des vecteurs $\vec n$. Chaque projection imposée est un plan. L’intersection des deux plans est une droite perpendiculaire au plan des bases. Cette droite coupe généralement la sphère unité en deux points.

### Q15

> [!INDICATION]
> Comparer le sens et la rapidité du balayage en fréquence avec la figure 1. Chercher aussi l’évolution de l’amplitude autour de la fin du signal.

#### Solution

La crête temps-fréquence montre une fréquence croissante dont le balayage s’accélère. Dans les signaux reconstruits de H1 et L1, les oscillations se resserrent, l’amplitude augmente dans l’ensemble, puis le signal s’atténue rapidement. **Cette succession est celle attendue pour l’inspirale et la fusion d’un système binaire**, comme pour la figure 1. Sa cohérence entre détecteurs étaye cette interprétation.

Dans l’interprétation orbitale, la croissance de la fréquence signale la réduction de la distance entre les astres. L’atténuation après le maximum et l’accord entre les traces des deux détecteurs confortent cette lecture. Les panneaux donnent ainsi plusieurs indices concordants de la même évolution.

### Q16

> [!INDICATION]
> Choisir deux fréquences bien visibles dans les deux figures. Comparer les temps mis par les crêtes pour passer de l’une à l’autre.

> [!INDICATION]
> Écrire l’équation intégrée sur cet intervalle, puis utiliser la dépendance en masse de Q9.

#### Solution

On compare les temps $\Delta t_i$ passés à parcourir une même bande $[f_a,f_b]$ par les deux signaux. En intégrant l’équation (1) avec les bornes de fréquence,

$$K_i\Delta t_i=\frac38\left(f_a^{-8/3}-f_b^{-8/3}\right)$$

La montée d’environ $70$ à $100\ \mathrm{Hz}$ dure environ $4\ \mathrm s$ sur la figure 1, de $-6$ à $-2\ \mathrm s$. Sur L1 (figure 2), elle dure environ $2\times10^{-2}\ \mathrm s$, de $0{,}495$ à $0{,}515\ \mathrm s$. Les lectures sont grossières. Pour deux binaires dont chacune est formée de deux masses égales, le facteur $A$ de Q9 est commun. Le rapport $K_2/K_1$ vaut $\Delta t_1/\Delta t_2$, de l’ordre de $2\times10^2$. On en déduit

$$\frac{M_2}{M_1}=\left(\frac{K_2}{K_1}\right)^{3/5}$$

$$\boxed{\frac{M_2}{M_1}\sim 2\times10^1}$$

Le rapport est le même pour les masses totales, qui valent $2M_i$.

> [!METHODE]
> Les origines de temps des deux figures diffèrent. Le temps de parcours d’une même bande est invariant par translation de l’origine et ne demande pas d’extrapoler la crête jusqu’à la fusion. Au niveau de précision des figures, la comparaison peut être refaite avec des bornes légèrement différentes dans la zone où les traces restent visibles.

### Q17

> [!INDICATION]
> Dans une bande commune, comparer le nombre de périodes écoulées pendant la montée. Réfléchir à la longueur de la portion de signal utilisée pour définir une fréquence locale.

#### Solution

À fréquence égale, la période est la même pour les deux signaux et la fréquence change beaucoup moins vite dans le système de la figure 1. Dans la bande utilisée à la Q16, la montée occupe quelques centaines d’oscillations pour la figure 1 et seulement quelques oscillations pour la figure 2. **L’approximation quasi périodique est meilleure pour le premier système.** Pour analyser la figure 2, une fenêtre courte contient peu d’oscillations et résout mal les fréquences. Une fenêtre plus longue mélange des fréquences qui évoluent rapidement. Cela contribue à l’épaisseur et au caractère moins régulier des crêtes supérieures. Le bruit et la réponse des antennes contribuent aussi aux différences entre panneaux.

Dans la bande de $70$ à $100\ \mathrm{Hz}$, on peut rapporter la pente moyenne à $f^2$ près de $80\ \mathrm{Hz}$. On obtient un ordre de grandeur de $10^{-3}$ dans la figure 1 et quelques $10^{-1}$ dans la figure 2. Cela annonce le critère de Q18 et explique pourquoi une estimation locale est plus délicate pour le second signal.

> [!PIEGE]
> Une carte temps-fréquence dépend de la fenêtre d’analyse et du rapport signal sur bruit. Les zones claires isolées ne fournissent pas toutes un point fiable de la trajectoire fréquentielle de la source.

### Q18

> [!INDICATION]
> Sur une période instantanée, linéariser la variation de fréquence et former sa variation relative.

#### Solution

Pendant une période instantanée $1/f$, la variation de fréquence est approximativement $|\dot f|/f$. Elle doit rester petite devant $f$, ce qui donne

$$\boxed{\frac{|\dot f|}{f^2}\ll1}$$

> [!METHODE]
> Le même critère se lit comme une séparation de temps caractéristiques. Le temps local $f/|\dot f|$ nécessaire pour changer la fréquence d’une fraction d’ordre un doit être grand devant la période $1/f$.

### Q19

> [!INDICATION]
> Éliminer $d$ entre la loi de l’orbite et la vitesse tangentielle. Relier la pulsation orbitale à la fréquence de l’onde, puis remplacer le produit $GMf$ dans le critère.

#### Solution

Avec $f=\Omega/\pi$ et $v=\Omega d/2$, la dynamique circulaire de Q1 donne

$$v^3=\frac{GM\Omega}{4}$$

On introduit cette relation dans le paramètre de Q18 à l’aide des résultats de Q6 et Q9.

$$\frac{\dot f}{f^2}=A\left(\frac{GM f}{c^3}\right)^{5/3}$$

$$A\left(\frac4\pi\right)^{5/3}\left(\frac vc\right)^5\ll1$$

On peut isoler le rapport des vitesses.

$$\boxed{\frac vc\ll\left(\frac\pi4\right)^{1/3}A^{-1/5}}$$

Pour un facteur $A$ fixé, le régime non relativiste suffisamment prononcé assure l’approximation quasi périodique. La condition se dégrade rapidement lorsque $v$ augmente. À l’approche de la fusion elle peut cesser d’être satisfaite, et la dynamique newtonienne elle-même devient insuffisante si les vitesses deviennent relativistes.

> [!METHODE]
> Le rapport $GMf/c^3$ associe le temps gravitationnel $GM/c^3$ au temps d’oscillation. La relation orbitale transforme ce rapport en un cube de $v/c$. La puissance $5/3$ de la loi d’évolution devient alors une puissance cinquième. Ce critère souligne la sensibilité à la vitesse, même quand les données ne fixent pas le seuil numérique précis.

## Bilan

- **Réflexion**. Revoir la relation entre les champs d’une onde plane, les composantes tangentielles à l’interface et le choix de l’indice complexe d’un milieu passif. Le raccordement de l’exercice s’étend à tout dioptre plan sous incidence normale.
- **Orbite et émission**. Q1, Q3, Q5 et Q6 relient la symétrie de la source, son énergie de liaison et la croissance de la fréquence. Refaire le calcul en distinguant le rayon autour du centre de masse de la séparation entre les astres.
- **Lecture et comparaison**. Q8, Q10 et Q16 illustrent trois outils qui se réutilisent sur d’autres lois de puissance. Lire des rapports sur un axe logarithmique, transformer la variable pour obtenir une droite et comparer des temps de parcours mesurés entre les mêmes valeurs.
- **Mesure et géométrie**. Q4 et Q12 à Q14 font passer d’une phase optique, d’une période locale ou d’un retard à la grandeur physique cherchée. Revoir la différence de marche en aller-retour et la projection sur la direction d’un front d’onde.
- **Domaine de validité**. Q17 à Q19 demandent de comparer la période au temps d’évolution du signal. Retenir les deux écritures pratiques du critère, en fonction de la dérivée de la fréquence et en fonction de la vitesse orbitale.
