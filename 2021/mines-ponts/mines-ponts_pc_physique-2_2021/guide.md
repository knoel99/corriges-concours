# Mines-Ponts PC — Physique 2 2021 · Corrigé guidé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | GPT-6.2 Astra | max · vitesse non renseignée | non renseignée | — |
| Révision | Claude Sonnet 5.5 | max · standard | 20/12/2026 | [voir le diff](https://github.com/knoel99/corriges-concours/commit/32ead930fab780a5a06261cf2799a756ba9b2fea#diff-9ff90d73cc3a34eb6a21e53a83e24f6a35b4d26db6e449a675cef56faefad96d) |

## Présentation du sujet

Comment peser un astre dont on observe surtout les effets sur son environnement ? L'enquête sur Grs 1915+105 utilise trois mesures différentes. Une **durée** de variation lumineuse renseigne sur une taille. Un **décalage de fréquence** renseigne sur une composante de vitesse, donc sur la masse qui maintient le compagnon en orbite. Enfin, deux **déplacements angulaires** renseignent sur l'orientation de cette orbite, si les jets lui sont perpendiculaires.

- **Partie I, Q1 à Q10.** Comparer les conséquences de deux hypothèses : étoile ordinaire, puis objet compact qui accrète de la matière. Il faut savoir passer d'une puissance à une force et d'une taille à un temps de propagation.
- **Partie II, Q11 à Q16.** Relier un spectre à une masse par l'effet Doppler et la troisième loi de Kepler. La difficulté est de bien identifier la grandeur mesurée sur le phasogramme.
- **Partie III, Q17 à Q22.** Distinguer la date à laquelle un éjecta occupe une position et la date à laquelle on le voit à cette position. Cette distinction donne les vitesses apparentes sans loi de composition relativiste des vitesses.

Sur les 4 h sans calculatrice, on peut consacrer 80 min à la première partie, 65 min à la deuxième, 75 min à la troisième et garder 20 min pour les vérifications. Les bilans de force de Q3 à Q5, la causalité en Q7 et la dynamique circulaire en Q15 sont des points d'entrée accessibles. Pour les dernières questions, conserver les expressions littérales jusqu'au bout, puis lire soigneusement les graphiques : la courbe du document 4 donne l'amplitude Doppler, et les courbes d'arctangente et de cosinus fournies avec l'énoncé donnent l'inclinaison et la vitesse réelle des jets.

## Partie I — La nature de Grs 1915+105

Il faut ici tester la *même* hypothèse contre deux observations. Une masse suffisante pour expliquer la luminosité ne suffit pas : il faut encore que la taille de l'étoile soit compatible avec la rapidité de ses variations.

### Q1
> [!INDICATION]
> Repérer le méridien d'ascension droite puis le parallèle de déclinaison. Pour la distance, construire l'année-lumière à partir de sa définition avant de convertir les parsecs.

#### Solution

Le point d'ascension droite $19\,\mathrm h\,15\,\mathrm{min}$ et de déclinaison proche de $+11^\circ$ se situe dans la constellation de **l'Aigle**, ou *Aquila*. C'est cette intersection que l'on chercherait sur la carte du document 1.

Une année contient environ $3{,}16\times10^7\,\mathrm s$. Dans le vide, la lumière parcourt donc $9{,}5\times10^{15}\,\mathrm m$ en un an. D'autre part,

$$D=12\times10^3\times3{,}0\times10^{16}\,\mathrm m.$$

Le quotient des deux longueurs vaut environ $3{,}8\times10^4$. La consigne particulière de la question porte sur l'arrondi final :

$$\boxed{D\simeq4\times10^4\ \text{années-lumière}}$$

### I.A — Une étoile normale ?

### Q2
> [!INDICATION]
> Quelle grandeur vectorielle représente une puissance électromagnétique traversant une surface orientée ? Utiliser ensuite la relation entre les deux champs d'une onde plane progressive.

#### Solution

L'éclairement, noté ici $\mathcal E$, est une puissance moyenne par unité d'aire. C'est la composante normale du vecteur de Poynting moyen, et non la moyenne du champ électrique. Pour la propagation selon $\hat e_x$, le champ électrique selon $\hat e_y$ est accompagné d'un champ magnétique selon $\hat e_z$, en phase et d'amplitude $E_0/c$. Ainsi,

$$
\begin{aligned}
\vec\Pi&=\frac{1}{\mu_0}\vec E\times\vec B,\\
\vec\Pi\cdot\hat e_x&=\frac{E_0^2}{\mu_0c}\cos^2(\omega t-kx).
\end{aligned}
$$

On utilise $\varepsilon_0\mu_0c^2=1$ et on moyenne sur une période :

$$\boxed{\mathcal E=\frac{\varepsilon_0 cE_0^2}{2}}$$

> [!PIEGE]
> $E_0$ est une amplitude crête. Le facteur $1/2$ disparaîtrait si l'on écrivait le résultat avec le carré du champ **efficace**.

### Q3
> [!INDICATION]
> Faire deux bilans successifs : un bilan d'énergie pour compter les photons, puis un bilan de quantité de mouvement pour trouver la force.

> [!INDICATION]
> Au cours d'une absorption, comparer la quantité de mouvement du rayonnement juste avant et juste après le choc.

#### Solution

Un photon de fréquence $\nu$ transporte l'énergie $E_\gamma=h\nu$. Toute la puissance interceptée est $\mathcal E S$ car la paroi est normale au faisceau. En divisant l'énergie incidente pendant $\mathrm dt$ par celle d'un photon, on trouve

$$\mathrm dN=\frac{\mathcal E S}{h\nu}\,\mathrm dt.$$

Pour la quantité de mouvement, la relation de de Broglie s'écrit $p_\gamma=h/\lambda$. Comme la longueur d'onde dans le vide vaut $c/\nu$,

$$\vec p_\gamma=\frac{h\nu}{c}\,\hat e_r.$$

Après absorption, il ne reste pas de photon sortant. La variation de quantité de mouvement du rayonnement pour ce choc vaut $-\vec p_\gamma$, le transfert à la paroi vaut $+\vec p_\gamma$. Les transferts s'additionnent pendant $\mathrm dt$, ce qui donne

$$
\begin{aligned}
\vec F&=\frac{\mathrm dN}{\mathrm dt}\,\vec p_\gamma,\\
\vec F&=\frac{\mathcal E S}{c}\,\hat e_r.
\end{aligned}
$$

**La pression de radiation en absorption normale est $\mathcal E/c$.** Que $\nu$ disparaisse du résultat s'interprète ainsi : pour un éclairement fixé, des photons plus énergétiques transportent chacun davantage de quantité de mouvement mais sont moins nombreux.

> [!PIEGE]
> Un facteur 2 correspondrait à une réflexion avec inversion de la quantité de mouvement normale. Ce n'est pas le modèle de paroi de l'énoncé.

### Q4
> [!INDICATION]
> Imaginer une sphère entière de rayon $R$ traversée par les photons. Quelle fraction de la luminosité traverse la petite surface $S$ ?

#### Solution

La luminosité est une **puissance totale**. Dans le modèle à symétrie sphérique, toute sphère centrée sur le noyau est traversée par la même puissance $L$. À la surface de l'étoile, chaque mètre carré reçoit donc en moyenne la puissance $L/(4\pi R^2)$.

L'élément de matière intercepte la puissance $LS/(4\pi R^2)$. Pour une absorption totale, Q3 permet de convertir cette puissance en force en divisant par $c$. La direction est celle des photons incidents :

$$\boxed{\vec F_{\mathrm{rad}}=\frac{LS}{4\pi R^2c}\,\hat e_r}$$

### Q5
> [!INDICATION]
> Écrire les deux forces sur **le même élément de matière**. La luminosité cherchée est celle pour laquelle leur résultante radiale change de signe.

#### Solution

La force radiative est dirigée vers l'extérieur, tandis que le noyau attire la masse $m$ vers le centre. La composante de leur somme selon le rayon sortant est

$$F_r=\frac{1}{R^2}\left(\frac{SL}{4\pi c}-GMm\right).$$

Les deux forces décroissent en $1/R^2$ : changer le rayon ne suffit pas à rendre l'une dominante devant l'autre. C'est la luminosité qui règle le signe de la parenthèse. La valeur qui l'annule est

$$\boxed{L_{\mathrm{Edd}}=4\pi GMc\,\frac mS}$$

Au-delà, le rayonnement pousse la couche plus fortement que la gravitation ne la retient. En deçà, le rayonnement seul ne l'éjecte pas.

> [!METHODE]
> Le rapport $m/S$ intervient parce que l'attraction porte sur une **masse**, tandis que la poussée dépend d'une **surface interceptante**. C'est la masse par unité d'aire qu'il faut maintenir constante en comparant deux étoiles dans ce modèle.

### Q6
> [!INDICATION]
> Calculer d'abord la luminosité limite que donnerait le modèle à une masse solaire. La comparer à la luminosité effectivement rayonnée par le Soleil.

#### Solution

À $m/S$ fixé, $L_{\mathrm{Edd}}$ est proportionnelle à $M$. Écrivons cette proportionnalité en utilisant $M_\odot$ pour la masse et $L_\odot$ pour la luminosité :

$$L_{\mathrm{Edd}}=K_1\frac{M}{M_\odot}L_\odot.$$

Pour $M=M_\odot$, Q5 donne environ $1{,}3\times10^{31}\,\mathrm W$. Le coefficient cherché est le rapport de cette limite à $L_\odot$, et non l'inverse :

$$K_1=\frac{4\pi Gc(m/S)M_\odot}{L_\odot}\simeq3{,}3\times10^4.$$

Le coefficient est sans dimension. La source observée rayonne $2\times10^6$ fois plus que le Soleil. Pour qu'une étoile ordinaire puisse le faire sans dépasser sa limite dans ce modèle, il faut

$$\frac{M}{M_\odot}\ge\frac{2\times10^6}{K_1}.$$

**La masse minimale est donc voisine de $61M_\odot$.** Ce résultat ne pèse pas encore l'astre central : il énonce une conséquence testable de la première hypothèse.

### Q7
> [!INDICATION]
> Le document 2 décrit plusieurs structures emboîtées. Chercher la plus rapide de celles pour lesquelles il indique une périodicité.

> [!INDICATION]
> Se demander quelle distance un signal physique peut parcourir pendant cette durée, puis comparer deux **rayons** dans la même unité.

#### Solution

Les grands pics contiennent des structures plus brèves. On ne doit donc pas utiliser le temps séparant deux grands pics comme plus petite échelle. Le texte du document donne la fréquence des sursauts les plus rapides, $f_3\simeq10\,\mathrm{Hz}$. La durée caractéristique correspondante est

$$\Delta t\simeq\frac{1}{f_3}\simeq0{,}10\,\mathrm s.$$

D'après la limite de causalité du document, une région qui varie de façon coordonnée à cette échelle doit avoir un rayon inférieur à la distance parcourue par la lumière pendant $\Delta t$ :

$$R<c\Delta t\simeq3{,}0\times10^4\,\mathrm{km}.$$

Une géante bleue du type envisagé aurait au contraire un rayon de l'ordre de $15\times7{,}0\times10^5\,\mathrm{km}$. Le rapport à la borne précédente vaut environ 350. **La masse exigée par la luminosité pouvait convenir à une géante bleue ; la taille de cette géante ne convient pas à l'émission X variable.**

> [!PIEGE]
> La causalité contraint la taille de la **région variable**, pas la distance entre les deux membres d'une éventuelle binaire. Elle n'exclut pas la présence d'une étoile ordinaire à côté de la source compacte.

### I.B — Un objet compact ?

### Q8
> [!INDICATION]
> Fixer le zéro d'énergie potentielle à l'infini. Distinguer la variation de l'énergie potentielle de l'énergie disponible pour un autre processus.

#### Solution

Dans le champ d'un astre sphérique de masse $M$, l'énergie potentielle de la masse $m$ à l'extérieur de l'astre vaut $-GMm/r$. Le déplacement de l'infini à la surface correspond à une descente dans le puits gravitationnel :

$$\Delta E_p=E_p(R)-E_p(\infty)=-\frac{GMm}{R}.$$

Dans l'écriture signée $\Delta E_p=K_2mc^2$, on a

$$K_2=-\frac{GM}{Rc^2}.$$

Pour comparer des sources d'énergie, on utilise la quantité **positive** $\eta=|K_2|$. Elle mesure l'énergie libérable par unité d'énergie de masse accrétée. En unités SI :

| Cas | Calcul de $\eta$ | Fraction disponible |
|---|---|---:|
| Soleil | $\dfrac{(7{,}0\times10^{-11})(2{,}0\times10^{30})}{(7{,}0\times10^8)(3{,}0\times10^8)^2}$ | $2{,}2\times10^{-6}$ |
| Objet compact | $\dfrac{(7{,}0\times10^{-11})(4{,}0\times10^{30})}{(2{,}0\times10^4)(3{,}0\times10^8)^2}$ | $0{,}16$ |

C'est le rapport $M/R$ qui fait la différence, bien plus que la masse seule. L'accrétion sur l'objet compact peut fournir, par unité de masse, plus d'énergie que la référence de fusion $0{,}07mc^2$ donnée dans le sujet. Le calcul évalue une énergie **disponible** ; il ne dit pas que toute cette énergie ressort sous forme de lumière.

### Q9
> [!INDICATION]
> Écrire la conservation de l'énergie entre le point de départ et l'infini. Au seuil de libération, quelle vitesse reste-t-il à l'infini ?

#### Solution

La force gravitationnelle est conservative. Avec la convention de Q8, l'énergie mécanique à la distance $r$ est

$$E_m=\frac12mv^2-\frac{GMm}{r}.$$

Pour un objet qui atteint l'infini, cette énergie doit s'y retrouver sous forme cinétique. Si $E_m<0$, c'est impossible : le mouvement est lié. Si $E_m>0$, l'état de diffusion a une vitesse à l'infini non nulle. L'état $E_m=0$ sépare ces deux régimes et correspond à une arrivée à l'infini avec une vitesse tendant vers zéro.

La norme minimale de la vitesse de lancement permettant d'échapper à l'attraction est donc

$$v_{\mathrm{lib}}(r)=\sqrt{\frac{2GM}{r}}.$$

Plus le point de départ est proche de l'astre, plus cette vitesse est élevée. La distance à laquelle l'expression atteint $c$ est

$$\boxed{R_s=\frac{2GM}{c^2}}$$

> [!PIEGE]
> Il n'est pas nécessaire d'attribuer une masse newtonienne au photon. On extrapole la formule de la **vitesse de libération** comme le propose l'énoncé ; la physique d'un horizon ne se déduit pas de la mécanique newtonienne.

### Q10
> [!INDICATION]
> D'après le document 2, la variabilité est la plus petite durée d'une variation **périodique**. Quelle matière du système a le mouvement périodique le plus rapide ?

> [!INDICATION]
> Sur la dernière orbite stable, la dynamique d'une orbite circulaire (Q15) donne la période. La comparer ensuite au test de causalité de Q7.

#### Solution

Le rayon de Schwarzschild est proportionnel à la masse. Avec les constantes du sujet, il vaut environ $3{,}1\,\mathrm{km}$ par masse solaire. Pour $100M_\odot$, le rayon de la dernière orbite stable est donc

$$R_o=3R_s\simeq9{,}3\times10^2\,\mathrm{km}.$$

Pour de la matière qui gravite autour du trou noir, la période la plus courte est celle de l'orbite la plus interne, de rayon $R_o$. Sur une orbite circulaire, $v^2=GM/R_o$ (Q15), d'où

$$
\begin{aligned}
T_o&=\frac{2\pi R_o}{v}\\
&=2\pi\sqrt{\frac{R_o^3}{GM}}\\
&=2\pi\sqrt6\,\frac{R_o}{c}.
\end{aligned}
$$

Avec $R_o/c\simeq3{,}1\times10^{-3}\,\mathrm s$, on obtient

$$\boxed{T_o\simeq4{,}8\times10^{-2}\,\mathrm s}$$

soit une fréquence d'environ $20\,\mathrm{Hz}$. La seule causalité (Q7) donnerait la borne, moins contraignante, $\Delta t\gtrsim R_o/c\simeq3\times10^{-3}\,\mathrm s$.

Cette échelle est du même ordre que celle des sursauts observés ($0{,}10\,\mathrm s$) et lui est inférieure. **Le test qui écartait la géante bleue n'écarte pas le trou noir** : cette variabilité est compatible avec un trou noir de $100M_\odot$. Cela ne prouve pas que l'objet ait exactement cette masse.

> [!METHODE]
> Une borne de causalité et une période orbitale ne répondent pas à la même question. La première compare taille et durée sans préciser le mécanisme ; la seconde suppose que la modulation est portée par la matière en orbite. Ici, la période orbitale ($\simeq50\,\mathrm{ms}$) est bien plus contraignante que la borne de causalité ($\simeq3\,\mathrm{ms}$).

## Partie II — La nature de l'astre central

Le compagnon joue le rôle de masse d'essai. La spectroscopie ne fournit cependant pas sa vitesse totale : il faut donc conserver, jusqu'au bout du calcul képlérien, le facteur de projection géométrique.

### Q11
> [!INDICATION]
> Écrire les deux attractions avec un seul vecteur séparation orienté. Examiner d'abord la **somme** des équations, puis le mouvement autour de l'astre le plus massif.

> [!INDICATION]
> Pour établir la planéité, chercher un vecteur constant qui reste orthogonal au rayon orbital.

#### Solution

Prenons $\vec r=\overrightarrow{S_0S_1}$ : il pointe de l'astre compact vers le compagnon. L'astre compact est attiré dans le sens de $\vec r$, le compagnon en sens inverse. Dans le référentiel de centre $O$ :

$$
\begin{aligned}
M\frac{\mathrm d^2\overrightarrow{OS_0}}{\mathrm dt^2}&=GMm\frac{\vec r}{r^3},\\
m\frac{\mathrm d^2\overrightarrow{OS_1}}{\mathrm dt^2}&=-GMm\frac{\vec r}{r^3}.
\end{aligned}
$$

Les seconds membres s'annulent dans la somme. D'après la définition de $K$, le premier membre de cette somme est $(M+m)\mathrm d^2\overrightarrow{OK}/\mathrm dt^2$. Le point $K$ est ainsi en mouvement rectiligne uniforme ou au repos. **Le référentiel barycentrique dont les axes restent parallèles aux axes initiaux est galiléen.** Cette propriété ne suppose pas $m\ll M$.

En revanche, $S_0$ subit une accélération. Le rapport de sa norme à celle de l'accélération du compagnon vaut $m/M$. C'est donc pour $m\ll M$ qu'on peut négliger le mouvement accéléré de $S_0$ et travailler dans son référentiel non tournant comme s'il était galiléen.

Dans ce dernier référentiel, le moment de la force appliquée au compagnon est nul en $S_0$, puisque la force est colinéaire à $\vec r$. Le théorème du moment cinétique donne

$$\frac{\mathrm d}{\mathrm dt}\left(\vec r\times m\dot{\vec r}\right)=\vec 0.$$

Le moment cinétique est un vecteur fixe. À toute date, $\vec r$ lui est orthogonal : l'orbite appartient donc à un **plan fixe**. Le cas dégénéré où ce vecteur est nul est celui du mouvement radial.

### Q12
> [!INDICATION]
> Dessiner deux positions d'émission mais un seul détecteur. Écrire une date d'arrivée pour chaque signal avant de prendre leur différence.

> [!INDICATION]
> Dans le triangle ainsi construit, développer la seconde longueur de trajet au premier ordre en déplacement de la source. L'approximation sur la fréquence intervient ensuite.

#### Solution

Notons $A$ et $B$ les positions successives de la source, distantes de $vT$. Voici la géométrie, non à l'échelle ; $\theta$ est l'angle en $A$ entre la flèche de mouvement et le segment $AD$.

```text
                      D (détecteur fixe)
                     / \
                 d1 /   \ d2
                   /     \
                  A---→---B--------→ x
                      vT
```

Le premier signal fait le trajet $AD$ après son émission à $t_0$. Le suivant fait le trajet $BD$ après son émission à $t_0+T$. La période reçue est donc exactement

$$T'=T+\frac{d_2-d_1}{c}.$$

Pour $vT$ petit devant la distance au détecteur, on utilise

$$d_2=d_1\sqrt{1-2\frac{vT}{d_1}\cos\theta+\left(\frac{vT}{d_1}\right)^2}.$$

Le développement de la racine donne $d_2\simeq d_1-vT\cos\theta$. Géométriquement, seule la composante du déplacement selon la visée modifie le trajet au premier ordre. On en déduit

$$T'\simeq T\left(1-\frac vc\cos\theta\right).$$

Enfin, $f'=1/T'$ ; l'hypothèse $v\ll c$ autorise le développement de l'inverse :

$$\boxed{f'\simeq f\left(1+\frac vc\cos\theta\right)}$$

C'est l'effet Doppler-Fizeau. Le signe se contrôle sans formule : si la source vient vers le détecteur, le second signal a moins de chemin à parcourir, donc les signaux arrivent plus rapprochés.

### Q13
> [!INDICATION]
> Tracer d'abord la tangente en un point quelconque du cercle. Pour placer la flèche de vitesse projetée, conserver la composante de cette tangente parallèle à la visée.

#### Solution

Orientons l'axe horizontal $\hat n$ vers l'observateur et choisissons un mouvement dans le sens trigonométrique. Pour une position dans le quart supérieur droit du cercle, les flèches sont disposées ainsi :

```text
                 ↖ vitesse tangente
       projection ←──• S₁
                    /
                   / rayon
               S₀ •----------------→ observateur
```

Si le rayon fait l'angle $\varphi$ avec $\hat n$, la tangente fait l'angle $\varphi+\pi/2$ avec ce même axe. La composante algébrique et son intensité sont respectivement

$$
\begin{aligned}
\vec v\cdot\hat n&=-v\sin\varphi,\\
v_p&=v|\sin\varphi|.
\end{aligned}
$$

Lorsque le compagnon est devant ou derrière l'astre central, son rayon est sur la visée et sa vitesse est dirigée en travers : **$v_p=0$ aux conjonctions**. Un quart de tour plus tard, son rayon est perpendiculaire à la visée et il se déplace exactement vers l'observateur ou à l'opposé : **$v_p=v$ aux quadratures**. Ce sont les deux phases auxquelles la mesure Doppler permet de retrouver directement $v$ pour cette orbite vue par la tranche.

> [!PIEGE]
> Le minimum d'une **norme** n'est pas $-v$. Le signe observé dans un spectre distingue l'approche de l'éloignement ; les deux extrema signés peuvent donc correspondre à la même norme maximale.

### Q14
> [!INDICATION]
> Examiner l'orbite vue de face, puis par la tranche. Dans le cas intermédiaire, projeter d'abord **la direction de visée** dans le plan où tourne la vitesse.

> [!INDICATION]
> Une vitesse constante du système entier décalerait verticalement le phasogramme. Chercher une mesure de son amplitude qui soit insensible à ce décalage.

#### Solution

La ligne de visée est normale au plan du ciel. Son vecteur unitaire $\hat n$ fait par conséquent l'angle $i$ avec la normale au plan orbital. Sa composante dans le plan orbital a pour norme $\sin i$. Or, pour calculer $\vec v\cdot\hat n$, seule cette composante intervient, puisque $\vec v$ est dans le plan orbital.

Au cours d'un tour, la vitesse devient successivement parallèle puis antiparallèle à cette direction projetée. Pour $i\ne0$, les deux positions correspondantes sont sur l'intersection du plan orbital et du plan du ciel : le rayon y est perpendiculaire à la visée. On obtient la semi-amplitude

$$\boxed{K=v_{p,\max}=v\sin i}$$

Pour $i=0^\circ$, le signal orbital est nul à toute phase. Pour $i=90^\circ$, l'amplitude atteint $v$, le résultat de Q13. C'est bien l'**amplitude** sur un tour qui est la plus grande dans ce second cas : même par la tranche, la vitesse projetée passe par zéro à certaines phases.

Le document 4 est un repliement des mesures sur la période orbitale. Une phase $\phi$ qui augmente d'une unité représente un tour. À une origine des phases près, le modèle pour la vitesse signée est

$$u(\phi)=u_{\mathrm{sys}}+K\sin(2\pi\phi+\phi_0).$$

On lit le haut $u_+$ et le bas $u_-$ de la courbe ajustée, plutôt que les deux points expérimentaux les plus dispersés. Leur différence vaut le double de $K$. Si les lectures sont encadrées avec des demi-largeurs $\delta u_+$ et $\delta u_-$, une estimation conservative est

$$
\begin{aligned}
K&=\frac{u_+-u_-}{2},\\
\delta K_{\mathrm{lecture}}&=\frac{\delta u_++\delta u_-}{2}.
\end{aligned}
$$

Les barres d'erreur des points servent à apprécier ces demi-largeurs.

Sur le document 4, la courbe ajustée est une sinusoïde centrée sur $0$ : la vitesse d'ensemble est déjà retranchée, $u_{\mathrm{sys}}\simeq0$. Elle culmine vers $u_+\simeq+140\,\mathrm{km\,s^{-1}}$ à la phase $0{,}25$ et descend vers $u_-\simeq-140\,\mathrm{km\,s^{-1}}$ à la phase $0{,}75$. Les barres d'erreur des points voisins des extrema ont des demi-hauteurs de $20$ à $30\,\mathrm{km\,s^{-1}}$ ; par prudence, on retient $\delta u_\pm\simeq30\,\mathrm{km\,s^{-1}}$. D'où

$$\boxed{K=v_{p,\max}\simeq(140\pm30)\,\mathrm{km\,s^{-1}}}$$

### Q15
> [!INDICATION]
> Pour une orbite circulaire, projeter l'équation du mouvement selon le rayon. Remplacer ensuite la vitesse par la longueur d'un tour divisée par sa durée.

#### Solution

Le mouvement est uniforme en norme mais non en direction. Son accélération est centripète et a pour norme $v^2/r$. Dans le référentiel de $S_0$ supposé galiléen, l'attraction de $M$ produit cette accélération :

$$m\frac{v^2}{r}=G\frac{Mm}{r^2}.$$

La masse du compagnon s'élimine. En injectant $v=2\pi r/P$ dans $v^2=GM/r$, puis en rassemblant les grandeurs orbitales du même côté, on obtient

$$\boxed{\frac{r^3}{P^2}=\frac{GM}{4\pi^2}}$$

C'est la troisième loi de Kepler pour une orbite circulaire autour d'une masse dominante. La constante du second membre dépend de l'astre central, pas du rayon de l'orbite.

### Q16
> [!INDICATION]
> Le rayon orbital n'est pas observé directement. L'éliminer entre la relation de vitesse de Q15 et l'expression de la période.

> [!INDICATION]
> Déterminer de quel côté de la masse vraie se trouve la fonction de masse, puis comparer cette borne à la plus grande masse d'étoile à neutrons admise par le document 3.

#### Solution

Puisque $r=Pv/(2\pi)$, la relation $rv^2=GM$ devient $Pv^3=2\pi GM$. Or l'expérience fournit $K$ et non $v$. En élevant $K=v\sin i$ au cube, on retrouve exactement la combinaison annoncée :

$$\boxed{g(M,i)=\frac{PK^3}{2\pi G}=M\sin^3 i}$$

Le quotient $PK^3/G$ a bien la dimension d'une masse. Comme le sinus est au plus égal à 1, la masse vraie est au moins égale à $g$. Il est donc possible, **même sans connaître l'inclinaison**, de démontrer qu'un objet est trop massif pour être une étoile à neutrons.

Prenons la période en secondes telle qu'elle est donnée, $P=2{,}8\times10^6\,\mathrm s$. En choisissant $100\,\mathrm{km\,s^{-1}}$ comme unité de comparaison pour $K$, le coefficient à calculer est

$$\frac{(2{,}8\times10^6)(10^5)^3}{2\pi(7{,}0\times10^{-11})(2{,}0\times10^{30})}\simeq3{,}2.$$

La masse minimale en unités solaires est donc

$$\frac{g}{M_\odot}\simeq3{,}2\left(\frac{K}{100\,\mathrm{km\,s^{-1}}}\right)^3.$$

Avec $K\simeq140\,\mathrm{km\,s^{-1}}$ (Q14), $1{,}4^3\simeq2{,}7$ et

$$\boxed{g\simeq8{,}7M_\odot}$$

Avec les valeurs approchées $1{,}4^3\simeq11/4$ et $3\pi\simeq10$ fournies par le sujet, on trouve $g\simeq8M_\odot$, au même ordre de grandeur. Comme $M\ge g$, la masse minimale de l'objet compact est **$M_{\min}\simeq8{,}7M_\odot$**.

Le seuil $g=3M_\odot$ correspond à $K\simeq98\,\mathrm{km\,s^{-1}}$. Même avec la borne basse $K=110\,\mathrm{km\,s^{-1}}$, on obtient encore $g\simeq4{,}2M_\odot$. Dans tous les cas, $g$ dépasse la masse maximale de $3M_\odot$ d'une étoile à neutrons (document 3) : **l'objet compact est un trou noir.** Une fonction de masse *inférieure* au seuil ne prouverait pas, à l'inverse, la présence d'une étoile à neutrons : la masse vraie pourrait être plus élevée.

> [!METHODE]
> Dans cette mesure, une petite erreur relative sur l'amplitude compte trois fois au premier ordre dans l'erreur relative sur la masse, à période fixée. Distinguer amplitude et écart crête à crête est donc décisif.

## Partie III — Éjection par l'astre central

Le tableau du document 5 suffit pour mesurer deux vitesses angulaires. Pour interpréter leur différence, on va conserver l'hypothèse la plus simple sur la matière — deux éjectas de même vitesse réelle — et calculer séparément les deux temps de propagation de la lumière.

### Q17
> [!INDICATION]
> Partir d'une longueur d'onde radio familière et utiliser la relation de dispersion dans le vide. Un exemple suffit pour donner un ordre de grandeur.

#### Solution

Les fréquences radio couvrent un domaine très étendu, du kilohertz à des centaines de gigahertz selon les bandes. Pour fixer un ordre de grandeur pertinent, une longueur d'onde de $0{,}30\,\mathrm m$ correspond à

$$\nu=\frac{c}{\lambda}\sim10^9\,\mathrm{Hz}.$$

**Le gigahertz est donc un exemple de fréquence radio**, sans que cela fixe la bande précise des observations du document 5.

### Q18
> [!INDICATION]
> Pourquoi le document précise-t-il que l'espacement vertical des images est proportionnel à l'intervalle de temps ? Identifier ce que représente la pente d'un alignement de taches.

> [!INDICATION]
> Pour convertir les pentes, deux chemins sont proposés par les unités de l'énoncé : déduire des ua avec la définition du pc, ou calculer une longueur transverse avec la distance en mètres et l'angle en radians. Vérifier leur cohérence.

#### Solution

Les croix centrales donnent une origine fixe du déplacement. Si les positions d'un même éjecta s'alignent sur les clichés ainsi empilés, sa distance angulaire à la croix est une fonction affine du temps. Le déplacement par unité de temps est donc constant. C'est cette lecture géométrique que demande la question, et non l'égalité des espacements entre clichés successifs : ils ne sont pas pris à intervalles égaux. Les valeurs du tableau suivent approximativement cette évolution linéaire.

Du 18 mars au 31 mars, il y a 13 jours écoulés, puis encore 16 jours jusqu'au dernier cliché. Les angles étant mesurés depuis la position initiale commune, on obtient les fractions demandées :

$$\mu_1=\frac{0{,}50}{29}\,\mathrm{arcsec\,j^{-1}}.$$

$$\mu_2=\frac{0{,}26}{29}\,\mathrm{arcsec\,j^{-1}}.$$

**Première conversion : utiliser l'ua métrique du texte.** Une ua est vue sous $1''$ à un parsec. En multipliant la distance en parsecs par l'angle en secondes d'arc, on obtient donc la longueur projetée en ua, dans l'approximation des petits angles. Pour l'éjecta 1, cette longueur vaut $12\,000\times0{,}50\,\mathrm{ua}$. Pour l'éjecta 2, elle vaut $12\,000\times0{,}26\,\mathrm{ua}$. On multiplie chacune par $2{,}0\times10^8\,\mathrm{km/ua}$, puis on divise par la durée $29\times86\,400\,\mathrm s$.

**Seconde conversion : utiliser le pc métrique du texte.** Cette fois, la distance à la source est $D=3{,}6\times10^{17}\,\mathrm{km}$. Pour une variation angulaire exprimée en secondes d'arc, l'angle en radians se calcule par

$$\Delta\theta_{\mathrm{rad}}=\Delta\theta_{\mathrm{arcsec}}\frac{\pi}{180\times3600}.$$

La longueur projetée vaut $D\,\Delta\theta_{\mathrm{rad}}$. Les résultats sont :

| Choix de l'étalon de longueur | $v_1$ ($\mathrm{km\,s^{-1}}$) | $v_2$ ($\mathrm{km\,s^{-1}}$) |
|---|---:|---:|
| $1\,\mathrm{ua}\simeq2{,}0\times10^{11}\,\mathrm m$ et définition du pc | $4{,}8\times10^5$ | $2{,}5\times10^5$ |
| $1\,\mathrm{pc}\simeq3{,}0\times10^{16}\,\mathrm m$ et définition du radian | $3{,}5\times10^5$ | $1{,}8\times10^5$ |

L'écart est explicable : avec le pc métrique fourni, la longueur interceptée par $1''$ à $1\,\mathrm{pc}$ vaut $1{,}45\times10^{11}\,\mathrm m$. Les deux substitutions métriques ne respectent donc pas entre elles la définition angulaire à la précision demandée. Il faut garder trace du choix effectué car il affectera l'inversion de Q21.

Dans les deux calculs, $v_1>c$ alors que $v_2<c$. À ce stade, on a mesuré un déplacement sur le ciel entre **deux images reçues**. Aucun chronomètre n'a mesuré sur place le temps mis par l'éjecta pour parcourir cette distance. Une vitesse supérieure à $c$ serait impossible pour de la matière : c'est une vitesse **apparente**, que Q19 explique.

### Q19
> [!INDICATION]
> Décomposer le déplacement d'un éjecta en une composante dans le plan du ciel et une composante sur la visée. Laquelle modifie le trajet des photons ?

> [!INDICATION]
> Pour chaque jet, prendre comme origine des temps observés la **réception** de l'image du lancement, et non le lancement lui-même.

#### Solution

La droite d'éjection est normale au plan orbital ; la visée est normale au plan du ciel. L'angle aigu entre ces deux normales est donc le même $i$ qu'en partie II. Numérotons 1 le jet dont la composante radiale est dirigée vers la Terre : c'est celui dont la distance angulaire est la plus grande dans le document 5, et celui dont la vitesse apparente $v_1(i)$ passe par un maximum en Q20. Sur la figure 5 telle qu'elle est dessinée (observateur à droite), le jet 1 s'éloigne au contraire de l'observateur ; on suit ici la numérotation du document 5.

Dans le référentiel de la source centrale, la distance au centre est $R(t)=v_et$ pour les deux jets. La projection dans le plan du ciel a pour norme $R(t)\sin i$ ; les deux vecteurs projetés sont opposés. Le déplacement angulaire correspondant est, à grande distance, $R(t)\sin i/D$ en radians.

Pour des photons émis simultanément à la date $t$, les distances géométriques à la Terre sont

$$\ell_{1,2}=\sqrt{D^2+R(t)^2\mp2DR(t)\cos i},$$

avec le signe moins pour l'approche. Les dates de réception sont $t_{1,2}=t+\ell_{1,2}/c$. Comme $R(t)\ll D$, on peut garder le premier ordre dans les distances, ce qui donne

$$
\begin{aligned}
t_1&\simeq t+\frac{D-v_et\cos i}{c},\\
t_2&\simeq t+\frac{D+v_et\cos i}{c}.
\end{aligned}
$$

La toute première image de chacun est reçue à $D/c$. En notant $\beta=v_e/c$, les durées écoulées pour l'observateur sont donc respectivement $t(1-\beta\cos i)$ et $t(1+\beta\cos i)$. Les distances parcourues en projection étant les mêmes à l'émission, on obtient pour les vitesses apparentes :

$$\boxed{v_1=\frac{v_e\sin i}{1-\beta\cos i}}$$

$$\boxed{v_2=\frac{v_e\sin i}{1+\beta\cos i}}$$

> [!METHODE]
> Le signe se retrouve par une phrase : du côté qui s'approche, le second photon **rattrape une partie du retard** parce qu'il part de moins loin. Les images arrivent plus resserrées dans le temps ; c'est de ce côté que le déplacement semble le plus rapide.

### Q20
> [!INDICATION]
> Garder la norme de la vitesse réelle fixe et faire varier l'orientation. Établir d'abord le maximum de la vitesse apparente, puis le comparer à $c$.

#### Solution

À $v_e$ fixé, l'angle intervient à la fois dans le déplacement projeté et dans le raccourcissement du trajet lumineux. Ni un jet exactement dirigé vers la Terre (déplacement transverse nul), ni un jet exactement dans le plan du ciel (pas de raccourcissement) ne réalise le meilleur compromis.

La dérivation du quotient de Q19 donne

$$
\begin{aligned}
\frac{\mathrm dv_1}{\mathrm di}
&=v_e\frac{\cos i(1-\beta\cos i)-\beta\sin^2 i}{(1-\beta\cos i)^2},\\
&=v_e\frac{\cos i-\beta}{(1-\beta\cos i)^2}.
\end{aligned}
$$

Le dénominateur est strictement positif. La dérivée change de signe de $+$ à $-$ pour $\cos i_*=\beta$. À cet angle, $\sin i_*=\sqrt{1-\beta^2}$. En substituant dans la vitesse apparente et en introduisant le facteur de Lorentz de l'énoncé :

$$\boxed{v_{1,\max}=\frac{v_e}{\sqrt{1-\beta^2}}=\gamma v_e}$$

Le maximum dépasse $c$ lorsque $\beta^2>1-\beta^2$, donc lorsque **$v_e>c/\sqrt 2$**. Au seuil, il atteint seulement $c$. Pour un jet plus rapide que le seuil, toutes les orientations ne conviennent pas : à $i$ donné, l'inégalité exacte à vérifier est $\beta(\sin i+\cos i)>1$.

Le jet fuyant a un dénominateur au moins égal à 1 ; sa norme de vitesse apparente ne peut dépasser $v_e$. Il n'y a donc pas deux vitesses matérielles différentes à expliquer.

### Q21
> [!INDICATION]
> Chercher séparément les composantes radiale et transverse de la vitesse réelle. Dans le rapport des vitesses apparentes, l'une des composantes s'élimine.

> [!INDICATION]
> Pour le calcul numérique, utiliser les déplacements angulaires non arrondis dans les rapports. Tester à la fin que la norme de la vitesse matérielle obtenue est admissible.

#### Solution

Posons $X=\beta\cos i$ et $Y=\beta\sin i$. En multipliant les équations de Q19 par leurs dénominateurs, on obtient deux expressions de la même quantité :

$$
\begin{aligned}
v_1(1-X)&=cY,\\
v_2(1+X)&=cY.
\end{aligned}
$$

L'égalité des membres de gauche donne $X$ ; en le réinjectant dans la première ligne on trouve $Y$ :

$$
\begin{aligned}
X&=\frac{v_1-v_2}{v_1+v_2},\\
Y&=\frac{2v_1v_2}{c(v_1+v_2)}.
\end{aligned}
$$

Puisque $\tan i=Y/X$ et que $v_e\cos i=cX$, les expressions demandées sont

$$\boxed{\tan i=\frac{2v_1v_2}{c(v_1-v_2)}}$$

$$\boxed{v_e=\frac{c(v_1-v_2)}{(v_1+v_2)\cos i}}$$

**Ce qui ne dépend pas de la distance.** Les deux vitesses apparentes s'obtiennent avec le même multiplicateur à partir des déplacements angulaires. Ainsi,

$$X=\frac{0{,}50-0{,}26}{0{,}50+0{,}26}=\frac6{19}.$$

**Ce qui dépend de la distance métrique.** Pour $Y$, il reste un facteur de vitesse à comparer à $c$. Avec le pc en mètres et les angles en radians, le calcul de Q18 donne $Y\simeq0{,}79$. Le rapport $Y/X$ vaut environ $2{,}5$ : la courbe d'arctangente de l'énoncé en donne l'angle, puis la courbe de cosinus donne $\cos i\simeq0{,}37$, d'où $\beta=X/\cos i\simeq0{,}85$. La norme $\sqrt{X^2+Y^2}$, vitesse réelle en unités de $c$, donne le même résultat. En gardant les valeurs non arrondies jusqu'à la fin :

$$\boxed{i\simeq68^\circ}$$

$$\boxed{v_e\simeq2{,}6\times10^5\,\mathrm{km\,s^{-1}}\simeq0{,}85c}$$

Cette vitesse est inférieure à $c$ mais supérieure au seuil de Q20, ce qui explique la possibilité du mouvement apparent superluminique.

Avec l'ua en mètres imprimée dans le sujet, on trouverait au contraire $Y>1$ : la **composante transverse réelle** dépasserait déjà $c$. Les valeurs formelles seraient $i\simeq74^\circ$ et $v_e\simeq3{,}4\times10^5\,\mathrm{km\,s^{-1}}$. Il faut rejeter cette solution, et non conclure que de la matière dépasse la vitesse de la lumière.

> [!METHODE]
> Contrôle rapide de compatibilité : les formules donnent $v_1v_2/c^2=Y^2/(1-X^2)$. Si le mouvement réel est subluminique, $X^2+Y^2<1$, donc le produit des vitesses apparentes doit être inférieur à $c^2$, même si l'une des deux dépasse $c$.

### Q22
> [!INDICATION]
> Quelle inconnue de la fonction de masse vient d'être mesurée par une voie indépendante ? Vérifier quelle hypothèse géométrique permet de réunir les deux mesures.

#### Solution

La fonction de masse déduite de l'orbite est $g=M\sin^3 i$. Les jets donnent en réalité l'angle entre **leur axe** et la visée. C'est parce qu'ils sont supposés perpendiculaires au plan orbital que cet angle permet de corriger la projection dans la mesure de masse.

Pour effectuer le calcul sans arrondir l'angle en degrés, on peut employer directement

$$\sin i=\frac{Y}{\sqrt{X^2+Y^2}}.$$

La solution subluminique de Q21 donne $\sin i\simeq0{,}93$, soit $\sin^3 i\simeq0{,}80$. La masse vraie est donc le quotient de la masse minimale de Q16 par environ $0{,}80$. En reprenant le coefficient calculé avec la période du document 4, il vient

$$\frac{M}{M_\odot}=\frac{PK^3}{2\pi G M_\odot\sin^3 i}\simeq4{,}0\left(\frac{K}{100\,\mathrm{km\,s^{-1}}}\right)^3.$$

Le facteur $100\,\mathrm{km\,s^{-1}}$ est une unité de comparaison. Avec $K\simeq140\,\mathrm{km\,s^{-1}}$ (Q14), $4{,}0\times1{,}4^3\simeq11$ :

$$\boxed{M\simeq\frac{8{,}7}{0{,}80}M_\odot\simeq11M_\odot}$$

C'est une dizaine de masses solaires, nettement au-dessus de la limite de $3M_\odot$ : l'objet compact est bien un trou noir. La précision reste limitée par la lecture de $K$, qui intervient au cube : $\pm30\,\mathrm{km\,s^{-1}}$ sur $K$ donnent environ $\pm60\,\%$ sur $M$.

## Bilan

Trois distinctions permettent de reconstruire l'essentiel de l'épreuve :

1. **Puissance, énergie et quantité de mouvement.** Une puissance interceptée donne un débit de photons ; le transfert de quantité de mouvement donne une force. C'est ainsi qu'une luminosité se compare à une attraction gravitationnelle.
2. **Borne et mesure.** La causalité donne une borne supérieure sur la taille. L'orbite spectroscopique donne une borne inférieure sur la masse. Ni l'une ni l'autre n'est une mesure directe de la grandeur cherchée.
3. **Émission et réception.** Une vitesse apparente se calcule avec un intervalle entre arrivées de lumière. Les deux jets permettent de retrouver deux composantes d'une même vitesse réelle, puis de corriger la masse pour l'inclinaison.

Pour vérifier une copie, on peut reprendre trois cas limites : l'orbite vue de face ne donne aucun signal Doppler orbital ; un jet dans le plan du ciel a la même vitesse apparente que son jet opposé ; une masse déduite après correction de l'inclinaison ne peut pas être inférieure à la fonction de masse.
