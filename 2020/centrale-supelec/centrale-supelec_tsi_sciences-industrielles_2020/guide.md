# Centrale-Supélec TSI — Sciences industrielles 2020 · Corrigé guidé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | GPT-6.2 Astra | max · vitesse non renseignée | non renseignée | — |

## Présentation du sujet

Comment passer de la trajectoire d’un paquet à deux commandes de moteurs, puis vérifier que le paquet arrive au bon endroit ? Le robot delta soulève une charge de 30 kg et la transfère entre deux tapis. La partie II remonte des coordonnées du préhenseur aux angles, puis des efforts sur la charge au couple moteur. La partie III suit le chemin inverse de l’énergie : on part du couple et de la vitesse demandés pour déterminer quelle tension doit fournir le réseau. La partie IV relie une erreur en degrés à une erreur en millimètres. La partie V règle la boucle de position de chaque axe ; la partie VI confronte le résultat à une architecture cartésienne.

**Organisation des 4 heures.** On peut consacrer 10 min à la lecture, 65 min au modèle mécanique, 55 min à la conversion électrique, 40 min à la précision, 45 min à l’asservissement et 25 min à la synthèse et aux vérifications. Les deux difficultés les plus sensibles sont le choix de branche du modèle inverse et l’indexation du calcul de sensibilité. Un blocage en géométrie n’empêche ni le bilan de puissance de Q9, ni l’étude électrique, ni le réglage fréquentiel. Les comparaisons aux exigences en Q12, Q21 et Q25 sont courtes, à condition de comparer les bonnes grandeurs.

## Partie I — Présentation du système

Le préhenseur se déplace dans un plan, sans tourner grâce au double parallélogramme. Deux distinctions serviront tout au long du problème : **angle du moteur ou angle du bras** de part et d’autre du réducteur ; **écart à une cible ou dispersion entre répétitions** pour juger la dépose.

## Partie II — Exigence fonctionnelle « garantir le mouvement de translation »

### II.A — Élaboration du modèle articulaire inverse

Les angles sont mesurés par rapport à la même direction fixe. On peut donc écrire la position de $E$ en additionnant des vecteurs, puis éliminer l’angle du bras secondaire en utilisant sa longueur constante.

### Q1
> [!INDICATION]
> Aller de $O$ à $E$ en ne passant que par le bras principal 1 et le bras secondaire 1.

> [!INDICATION]
> Vérifier si $\theta_{30}$ est mesuré depuis le bras 1 ou depuis le bâti avant de projeter le dernier segment.

#### Solution

Le chemin choisi est $O\to A\to B\to E$. Le premier segment est fixe et horizontal. Le deuxième fait l’angle $\theta_{10}$ avec $\vec x_0$, et le troisième l’angle **absolu** $\theta_{30}$. Ainsi :

$$\overrightarrow{OE}=a\vec x_0+b\vec x_1+c\vec x_3.$$

Dans la base fixe, les composantes cherchées sont :

$$\begin{aligned}
x_E&=a+b\cos\theta_{10}+c\cos\theta_{30},\\
y_E&=b\sin\theta_{10}+c\sin\theta_{30}.
\end{aligned}$$

Un terme en $\theta_{10}+\theta_{30}$ décrirait un autre paramétrage, où le second angle serait relatif au premier bras.

### Q2
> [!INDICATION]
> Une fois $B$ repéré, quel vecteur reste-t-il à parcourir pour arriver aux coordonnées prescrites de $E$ ?

#### Solution

Notons $X=x_E-a$ et $Y=y_E$, les coordonnées de $\overrightarrow{AE}$. On retranche à ce vecteur les composantes connues de $\overrightarrow{AB}$. On obtient séparément :

$$\begin{aligned}
c\cos\theta_{30}&=X-b\cos\theta_{10},\\
c\sin\theta_{30}&=Y-b\sin\theta_{10}.
\end{aligned}$$

Ces deux expressions sont les projections d’un même segment de longueur $c$. C’est ce qui permet d’en éliminer la direction à la question suivante.

### Q3
> [!INDICATION]
> Exploiter la longueur de $\overrightarrow{BE}$ plutôt que de diviser ses deux composantes l’une par l’autre.

#### Solution

En sommant les carrés des deux équations de Q2, le membre de gauche devient $c^2$. À droite, les deux termes quadratiques en $b$ ont pour somme $b^2$. Il reste :

$$2bX\cos\theta_{10}+2bY\sin\theta_{10}=X^2+Y^2+b^2-c^2.$$

Une identification possible est donc :

$$\begin{aligned}
A&=2b(x_E-a),\\
B&=2by_E,\\
C&=(x_E-a)^2+y_E^2+b^2-c^2.
\end{aligned}$$

Les trois coefficients ont la dimension d’une longueur au carré. Une division commune par $2b$ donnerait une identification tout aussi valable.

### Q4
> [!INDICATION]
> Développer le sinus d’une somme et identifier les coefficients des deux fonctions de $\theta_{10}$.

> [!INDICATION]
> Pour que les deux coefficients identifiés puissent être le sinus et le cosinus d’un même angle, commencer par normaliser le couple de coefficients.

#### Solution

Posons $R=\sqrt{A^2+B^2}$. Pour une position accessible ici, $R$ n’est pas nul. Choisissons $\varphi$ par $\sin\varphi=A/R$ et $\cos\varphi=B/R$. Alors :

$$\begin{aligned}
R\sin(\theta_{10}+\varphi)
&=R\sin\theta_{10}\cos\varphi+R\cos\theta_{10}\sin\varphi\\
&=B\sin\theta_{10}+A\cos\theta_{10}.
\end{aligned}$$

Le dernier membre vaut $C$. On obtient bien $\boxed{\sin(\theta_{10}+\varphi)=C/R}$, avec $\tan\varphi=A/B$ lorsque $B\ne0$.

> [!PIEGE]
> Une tangente ne détermine un angle que modulo $\pi$. Pour conserver les deux signes nécessaires à l’identification, utiliser $\varphi=\operatorname{atan2}(A,B)$ : le premier argument correspond ici au sinus, le second au cosinus.

### Q5
> [!INDICATION]
> Pour un sinus imposé, distinguer la valeur principale rendue par la calculatrice et l’autre angle possible sur un tour.

> [!INDICATION]
> Pour choisir la solution mécanique, regarder de quel côté de la droite $AE$ se trouve le coude $B$.

#### Solution

Avec $q=\arcsin(C/R)$, on trouve $\theta_{10}+\varphi=q$ ou $\theta_{10}+\varphi=\pi-q$ modulo $2\pi$. Ainsi les angles cherchés en fonction des coefficients sont :

$$\begin{aligned}
\theta_{10}^{(1)}&=q-\operatorname{atan2}(A,B),\\
\theta_{10}^{(2)}&=\pi-q-\operatorname{atan2}(A,B).
\end{aligned}$$

Pour les écrire en fonction des dimensions, introduisons la direction $\alpha=\operatorname{atan2}(Y,X)$ de $AE$ et sa longueur $\rho=\sqrt{X^2+Y^2}$. Dans Q3, la combinaison $X\cos\theta_{10}+Y\sin\theta_{10}$ devient $\rho\cos(\theta_{10}-\alpha)$. Il vient :

$$\boxed{\theta_{10}=\operatorname{atan2}(y_E,x_E-a)\ \pm\ \arccos\!\left(\frac{\rho^2+b^2-c^2}{2b\rho}\right)\pmod{2\pi}}.$$

Les deux expressions correspondent aux deux triangles $ABE$ symétriques par rapport à $AE$. Dans la pose initiale, $AB$ est dirigé vers la droite et $AE$ vers le bas et la droite : $\theta_{10}-\alpha$ est positif. C’est donc la branche $+$ que l’on suit pour cet assemblage. Un point ne peut être atteint par cette chaîne que si $|b-c|\le\rho\le b+c$, condition qui garantit aussi que l’argument de l’arccosinus est dans $[-1,1]$.

### Q6
> [!INDICATION]
> Le cosinus donne une position de la droite support de $BE$ à une ambiguïté près. Utiliser la position de $E$ par rapport à $B$ pour la lever.

#### Solution

La première équation de Q2 fournit le cosinus de $\theta_{30}$. Puisque $E$ est sous $B$ dans la pose représentée, le sinus est négatif ; on choisit un angle entre $-\pi$ et $0$ :

$$\boxed{\theta_{30}=-\arccos\!\left(\frac{x_E-a-b\cos\theta_{10}}{c}\right)}.$$

Si l’on programme la commande, les deux projections sont déjà disponibles. On peut donc calculer directement :

$$\theta_{30}=\operatorname{atan2}\bigl(y_E-b\sin\theta_{10},\,x_E-a-b\cos\theta_{10}\bigr).$$

Cette deuxième écriture évite de choisir un signe à partir du seul cosinus.

### II.B — Élaboration du modèle dynamique

La charge est la seule masse en translation conservée par le modèle ; l’inertie du rotor est traitée séparément. On suit donc les efforts du préhenseur jusqu’au réducteur, puis on ajoute l’effort nécessaire à l’accélération du rotor.

### Q7
> [!INDICATION]
> Isoler le préhenseur avec la charge. Le poids est une action extérieure ; ne pas l’inclure dans la définition de l’accélération.

> [!INDICATION]
> Chercher une direction de projection qui élimine l’effort inconnu de la branche 2.

#### Solution

Les bras secondaires appliquent en $E$ les forces $T_{bs1}\vec x_3$ et $T_{bs2}\vec x_4$. En appliquant le théorème de la résultante dynamique dans $R_0$, on obtient :

$$\begin{aligned}
T_{bs1}\cos\theta_{30}+T_{bs2}\cos\theta_{40}&=ma_x,\\
T_{bs1}\sin\theta_{30}+T_{bs2}\sin\theta_{40}&=m(a_y+g).
\end{aligned}$$

On multiplie la première ligne par $\sin\theta_{40}$ et on en retranche la seconde multipliée par $\cos\theta_{40}$. Le coefficient de $T_{bs2}$ s’annule ; celui de $T_{bs1}$ est le sinus d’une différence :

$$\boxed{T_{bs1}=m\,\frac{a_x\sin\theta_{40}-(a_y+g)\cos\theta_{40}}{\sin(\theta_{40}-\theta_{30})}}.$$

> [!METHODE]
> L’élimination revient à projeter perpendiculairement à $\vec x_4$. Le dénominateur a un sens physique : si les deux directions d’effort sont parallèles, elles ne permettent plus d’équilibrer une résultante arbitraire dans le plan.

### Q8
> [!INDICATION]
> Distinguer la force appliquée au préhenseur en $E$ de celle appliquée au bras principal en $B$.

> [!INDICATION]
> Choisir le point de calcul des moments pour éliminer les inconnues de la liaison au bâti.

#### Solution

Le bras $bs1$ est sans masse dans le modèle. Il tire ou pousse à ses deux extrémités avec des forces opposées. S’il exerce $T_{bs1}\vec x_3$ sur le préhenseur, il exerce donc $-T_{bs1}\vec x_3$ sur le bras principal en $B$.

Isolons $bp1$. La réaction du pivot de centre $A$ n’a pas de moment suivant son axe en $A$. Le moment de la force en $B$ a pour composante $-bT_{bs1}\sin(\theta_{30}-\theta_{10})$. Le couple fourni par le réducteur doit le compenser :

$$\boxed{C_1=bT_{bs1}\sin(\theta_{30}-\theta_{10})}.$$

On retrouve le produit d’une force par un bras de levier : si la ligne d’action passe par $A$, le sinus s’annule.

### Q9
> [!INDICATION]
> Faire le bilan des puissances entrant dans le motoréducteur et en sortant. À quel arbre est rapportée l’inertie donnée ?

#### Solution

L’énergie cinétique de l’ensemble modélisé vaut $\tfrac12J_m\omega_{m1}^2$. La puissance reçue du moteur vaut $C_{m1}\omega_{m1}$. En sortie, $C_1$ est le couple **fourni au bras**, donc $C_1\dot\theta_{10}$ est à retrancher du bilan de l’ensemble isolé. Le réducteur donne $\dot\theta_{10}=\omega_{m1}/r_{ed}$. Ainsi :

$$J_m\omega_{m1}\dot\omega_{m1}
=C_{m1}\omega_{m1}-C_1\frac{\omega_{m1}}{r_{ed}}.$$

Après simplification, avec prolongement au démarrage :

$$\boxed{C_{m1}=J_m\dot\omega_{m1}+\frac{C_1}{r_{ed}}}.$$

> [!PIEGE]
> Seul le couple de sortie est divisé par 35. Le terme $J_m\dot\omega_{m1}$ est déjà exprimé au moteur.

### Q10
> [!INDICATION]
> Sur la première montée, mesurer une variation de vitesse angulaire et la diviser par une durée en secondes. Distinguer une sécante sur la rampe de la tangente au départ.

> [!INDICATION]
> Pour contrôler la pente sans le tracé, partir de la vitesse verticale prescrite à $E$. Le long de $BE$, $B$ et $E$ ont la même composante de vitesse.

#### Solution

La première phase accélérée dure $t_a=0{,}10\,\mathrm s$. L’accélération de **translation** est constante et vaut $20\,\mathrm{m\,s^{-2}}$. La figure 4 ne conserve pas son trait dans le texte fourni. Voici comment obtenir les deux vitesses nécessaires à la lecture de pente.

- Au départ, $\omega_{m1}=0$. En utilisant $\theta_{10}=0$ et $\theta_{30}=-90^\circ$ de Q11, la position donnée par la chaîne droite est $(0{,}550\,\mathrm m,-0{,}850\,\mathrm m)$.
- À la fin de la rampe, le déplacement vertical est l’aire sous la rampe de vitesse : $\tfrac12 vt_a=0{,}100\,\mathrm m$. Avec $y_E=-0{,}750\,\mathrm m$ et $x_E$ inchangé, le modèle inverse donne $\theta_{10}\simeq14{,}5^\circ$ et $\theta_{30}\simeq-89{,}1^\circ$.

La vitesse relative de $E$ par rapport à $B$ est perpendiculaire à $BE$. En égalant les projections des vitesses de ces deux points sur $\vec x_3$ :

$$v\sin\theta_{30}=b\dot\theta_{10}\sin(\theta_{30}-\theta_{10}).$$

Avec $v=2\,\mathrm{m\,s^{-1}}$, on trouve $\omega_{m1}(t_a)=35\dot\theta_{10}\simeq180\,\mathrm{rad\,s^{-1}}$. La pente de la sécante, celle qu’on peut estimer à l’échelle du graphique, vaut donc :

$$\boxed{\frac{\Delta\omega_{m1}}{t_a}\simeq+1{,}8\times10^3\ \mathrm{rad\,s^{-2}}}.$$

Pour la **valeur instantanée au départ** demandée par le calcul de couple suivant, on peut être plus précis. À cet instant les termes en vitesse au carré sont nuls. La double dérivation de $y_E$ ne laisse que $b\ddot\theta_{10}$ puisque $\cos\theta_{30}=0$. On obtient donc $35\times20/0{,}400=1750\,\mathrm{rad\,s^{-2}}$. Ces deux valeurs proches ne sont pas contradictoires : le rapport entre vitesse de l’effecteur et vitesse du bras varie avec la géométrie.

### Q11
> [!INDICATION]
> À la pose considérée, dessiner les directions des deux bras secondaires et celle de la résultante à appliquer. Est-il nécessaire que les deux bras portent la charge ?

#### Solution

La montée impose $a_x=0$ et $a_y=+20\,\mathrm{m\,s^{-2}}$. Le bras secondaire 1 est vertical et le bras secondaire 2 ne l’est pas. Comme aucune résultante horizontale n’est nécessaire, $T_{bs2}=0$. Or $\vec x_3$ pointe vers le bas, tandis que le préhenseur doit recevoir une force vers le haut. L’effort algébrique est donc négatif :

$$T_{bs1}=-m(g+a_y)=-894{,}3\ \mathrm N.$$

Le bras principal est horizontal. Il faut fournir en $A$ un couple positif de $357{,}7\,\mathrm{N\,m}$, produit de $894{,}3\,\mathrm N$ par $0{,}400\,\mathrm m$. Le moteur doit fournir le couple de charge ramené au rotor **et** accélérer celui-ci :

$$\begin{aligned}
C_{m1}&=\frac{357{,}7}{35}+5\times10^{-4}\times1750\\
&\simeq11{,}1\ \mathrm{N\,m}.
\end{aligned}$$

L’emploi de la pente arrondie à $1800\,\mathrm{rad\,s^{-2}}$ conduit aussi à **$11{,}1\,\mathrm{N\,m}$** à la précision utile.

### Q12
> [!INDICATION]
> Un dépassement bref du couple nominal n’a pas la même signification qu’un dépassement du couple maximal. Faire trois comparaisons indépendantes.

#### Solution

| Vérification | Sollicitation | Capacité du moteur |
|---|---|---|
| Échauffement sur le cycle | $C_{\mathrm{eff}}=4{,}23\,\mathrm{N\,m}$ | $C_{\mathrm{nom}}=6{,}37\,\mathrm{N\,m}$ |
| Surcharge transitoire | Environ $11\,\mathrm{N\,m}$ dans le cas défavorable | $C_{\max}=19{,}1\,\mathrm{N\,m}$ |
| Vitesse | $200\,\mathrm{rad\,s^{-1}}$ correspondent à environ $1910\,\mathrm{tr\,min^{-1}}$ | $3000\,\mathrm{tr\,min^{-1}}$ nominaux, $6000\,\mathrm{tr\,min^{-1}}$ maximaux |

**Le choix est compatible avec le cycle de transfert à pleine charge.** Le couple efficace est le critère thermique pertinent ici : à commande de couple optimale, le courant est proportionnel au couple, alors que les pertes Joule varient comme le carré du courant. Un couple moyen algébrique pourrait masquer de fortes sollicitations alternées.

## Partie III — Exigence fonctionnelle « fournir l’énergie électrique aux moteurs »

### III.A — Tension d’alimentation du moteur

Le schéma électrique est donné **par phase**, alors que le réseau et le tableau des harmoniques sont caractérisés **entre phases**. On conservera les valeurs efficaces dans tout le calcul.

### Q13
> [!INDICATION]
> À l’intérieur du modèle par phase, identifier la tension associée à la conversion électromécanique plutôt qu’aux pertes cuivre.

#### Solution

La puissance active reçue par une force électromotrice sinusoïdale est le produit de sa valeur efficace, du courant efficace et du cosinus de leur déphasage. Les trois phases équilibrées contribuent également :

$$\boxed{P_{em}=3EI_s\cos\psi}.$$

Employer $V_s$ et le déphasage $\varphi$ donnerait la puissance électrique totale reçue aux bornes du stator. Elle inclut les pertes $3R_s I_s^2$, contrairement à $P_{em}$.

### Q14
> [!INDICATION]
> Relier la puissance convertie au couple en utilisant une vitesse mécanique ; repérer ensuite le rôle du synchronisme.

#### Solution

Sans pertes mécaniques, $P_{em}=C_m\omega_m$. La force électromotrice est proportionnelle à la vitesse du champ tournant : $E=k_e\omega_s$. En régime synchrone, la vitesse du rotor est celle de ce champ. On obtient :

$$C_m\omega_m=3k_e\omega_m I_s\cos\psi.$$

D’où la loi de couple $\boxed{C_m=3k_e I_s\cos\psi}$. Le nombre de paires de pôles n’apparaît pas ici : $k_e$ est défini par rapport à la **vitesse mécanique** du champ.

### Q15
> [!INDICATION]
> À courant fixé, rechercher les déphasages qui rendent le couple maximal en valeur absolue. Interpréter ensuite son signe.

#### Solution

Le seul facteur réglable dans l’expression du couple à courant donné est $\cos\psi$. Il vaut $+1$ pour $\psi=0$ et $-1$ pour $\psi=\pi$. Ces réglages exploitent tout le courant pour créer du couple ; pour obtenir une valeur donnée de $|C_m|$, ils demandent le plus petit courant efficace et donc les plus faibles pertes cuivre.

Pour une vitesse positive, le premier réglage produit un couple moteur, le second un couple de freinage. En notant $k_c$ la constante positive :

$$\boxed{k_c=3k_e}.$$

Avec un **courant efficace**, donc non négatif, la loi signée s’écrit $C_m=+k_c I_s$ ou $C_m=-k_c I_s$. Une écriture unique $C_m=k_c I$ suppose que le courant de couple $I$ est lui-même signé.

### Q16
> [!INDICATION]
> Prendre le courant comme référence de phase. Placer successivement la force électromotrice, la chute résistive et la chute inductive.

#### Solution

En convention moteur, la tension appliquée doit compenser la force électromotrice et les deux chutes de tension :

$$\underline V_s=\underline E+R_s\underline I_s+j\omega L_c\underline I_s.$$

Pour $\psi=0$, la première flèche $OA$, de longueur $E$, et la deuxième $AB$, de longueur $R_s I_s$, sont horizontales et orientées dans le sens du courant. La multiplication par $j$ place la troisième, $BD$, à $+90^\circ$ :

```text
                             D
                        ↗    ↑
                  V_s ↗      │ ω L_c I_s
                ↗            │
O ───── E ────→ A ─ R_s I_s → B ─→ sens de I_s
```

Le vecteur résultant va de $O$ à $D$. Son abscisse est $E+R_s I_s$, son ordonnée $\omega L_c I_s$. Sa norme vaut :

$$\boxed{V_s=\sqrt{(E+R_s I_s)^2+(\omega L_c I_s)^2}}.$$

> [!PIEGE]
> $\psi=0$ met le courant en phase avec la force électromotrice, pas nécessairement avec la tension aux bornes. Additionner les trois longueurs des flèches surestimerait $V_s$.

### Q17
> [!INDICATION]
> Faire d’abord les calculs qui relèvent de la mécanique, puis convertir la vitesse mécanique en fréquence électrique avant de calculer la chute inductive.

#### Solution

Au point demandé, le couple fixe le courant et la vitesse mécanique fixe la force électromotrice. L’impédance inductive, en revanche, utilise la pulsation électrique.

| Grandeur | Calcul | Résultat |
|---|---|---|
| Constante de f.é.m. par phase | $k_e=k_c/3$ | $0{,}517\,\mathrm{V\,s\,rad^{-1}}$ |
| F.é.m. efficace par phase | $E=k_c\omega_m/3$ | $103{,}3\,\mathrm V$ |
| Courant efficace | $I_s=C_m/k_c$ | $7{,}10\,\mathrm A$ |
| Pulsation électrique | $\omega=p\omega_m$ | $1000\,\mathrm{rad\,s^{-1}}$ |
| Fréquence | $f=p\omega_m/(2\pi)$ | $159\,\mathrm{Hz}$ |

Les valeurs non arrondies donnent $R_s I_s\simeq4{,}97\,\mathrm V$ et $\omega L_c I_s\simeq40{,}45\,\mathrm V$. En construisant le triangle de Q16, on obtient **$V_s\simeq115{,}6\,\mathrm V$ par phase**. Pour le réseau triphasé équilibré en étoile, la tension entre phases est la différence de deux tensions simples déphasées de $120^\circ$ :

$$\boxed{U_s=\sqrt3\,V_s\simeq200\ \mathrm V}.$$

Le courant trouvé dépasse le courant nominal, ce qui est cohérent avec le caractère transitoire du couple de $11\,\mathrm{N\,m}$.

### III.B — Tension en amont de l’onduleur du variateur

Deux conversions successives interviennent : le pont à diodes produit une tension redressée à partir du réseau, et l’onduleur utilise le bus continu pour synthétiser un fondamental à la fréquence du moteur.

### Q18
> [!INDICATION]
> Repérer dans le tableau 3 la seule colonne qui corresponde à la tension sinusoïdale recherchée en Q17.

#### Solution

La tension de $200\,\mathrm V$ désigne le **fondamental entre phases**. Le rapport entre sa valeur efficace et la tension continue vaut $0{,}67$. Le niveau de bus demandé est donc :

$$\boxed{U_{0,\mathrm{requis}}=\frac{200}{0{,}67}\simeq299\ \mathrm V}.$$

Les deux composantes voisines de $12\,\mathrm{kHz}$ contribueraient à la valeur efficace totale du signal MLI, pas à la valeur efficace de son fondamental.

### Q19
> [!INDICATION]
> À chaque instant, chercher quelle phase peut alimenter le rail positif et par quelle autre phase le courant revient du rail négatif.

> [!INDICATION]
> Pour la moyenne, centrer l’intégrale sur le sommet d’un seul arc. Quelle fraction de la période réseau représente-t-il ?

#### Solution

Dans le pont idéal en conduction, la diode supérieure de la phase la plus positive et la diode inférieure de la phase la plus négative imposent les potentiels de sortie. La tension $u_{\mathrm{red}}$ est donc la plus grande des six tensions composées orientées. Sur la figure A, il faut **repasser le bord supérieur des six sinusoïdes**, en changeant de courbe à leur intersection supérieure.

Avec $\omega_rt=0$ à l’origine spécifiée, les sommets à conserver sont :

| $t/T_r$ | 0 | $1/6$ | $2/6$ | $3/6$ | $4/6$ | $5/6$ |
|---|---|---|---|---|---|---|
| Tension au sommet | $u_{r32}$ | $u_{r12}$ | $u_{r13}$ | $u_{r23}$ | $u_{r21}$ | $u_{r31}$ |

Par exemple, $u_{r12}=\sqrt2 U_r\sin(\omega_r t+\pi/6)$ atteint son maximum pour $\omega_r t=\pi/3$ ; son arc est retenu de $\pi/6$ à $\pi/2$. Chaque sommet vaut $\sqrt2 U_r$, chaque raccord vaut $\sqrt2 U_r\cos(\pi/6)$. Le motif se reproduit toutes les $3{,}33\,\mathrm{ms}$ environ sur le document réponse.

Si $u$ est l’angle compté depuis un sommet, la moyenne sur une période réseau s’écrit :

$$\begin{aligned}
U_{\mathrm{red}}&=\frac{6}{2\pi}\int_{-\pi/6}^{\pi/6}\sqrt2\,U_r\cos u\,\mathrm du\\
&=\frac{3\sqrt2}{\pi}U_r.
\end{aligned}$$

> [!METHODE]
> Le facteur six vient du nombre d’arcs par période. On obtient le même résultat en divisant l’intégrale d’un seul arc par sa largeur angulaire $\pi/3$.

### Q20
> [!INDICATION]
> Intégrer la tension de la bobine entre deux instants séparés d’une période du courant.

#### Solution

Orientée selon le courant, la tension aux bornes de l’inductance vaut $u_L=u_{\mathrm{red}}-U_0$. La loi $u_L=L\,\mathrm di_L/\mathrm dt$ conduit à :

$$\frac1T\int_0^T u_L(t)\,\mathrm dt=\frac{L}{T}\bigl(i_L(T)-i_L(0)\bigr).$$

Le membre de droite est nul en régime périodique. Il en résulte **$U_{\mathrm{red}}=U_0$**. Il s’agit d’une égalité entre valeurs continues ou moyennes : $u_L(t)$ n’est pas nul à tout instant. Si l’on représente l’ondulation du condensateur, c’est la moyenne de sa tension qui intervient.

### Q21
> [!INDICATION]
> Pour tester une insuffisance de tension, prendre l’extrémité défavorable de l’intervalle garanti par le distributeur.

#### Solution

Le réseau peut descendre à $400(1-0{,}10)=360\,\mathrm V$ **entre phases**. La tension moyenne du bus disponible avec le pont à diodes vaut alors :

$$U_{0,\min}=\frac{3\sqrt2}{\pi}\times360\simeq486\ \mathrm V.$$

Deux comparaisons équivalentes sont possibles : $486\,\mathrm V$ sur le bus dépassent les $299\,\mathrm V$ nécessaires ; ou bien $0{,}67\times486\simeq326\,\mathrm V$ de fondamental disponible dépassent les $200\,\mathrm V$ demandés. **La tension est suffisante**, la commande MLI permettant d’adapter la tension effectivement appliquée au moteur.

## Partie IV — Exigence fonctionnelle « assurer une pose précise »

Le modèle direct `MGD` est fourni : il ne s’agit pas de le réécrire, mais d’en mesurer numériquement la sensibilité. Les angles manipulés par la fonction sont en radians ; les paramètres de tracé du document réponse sont en degrés.

### Q22
> [!INDICATION]
> Dans la première boucle, identifier l’angle qui change entre `xEinf` et `xEsup`, puis celui qui change lorsque l’on passe à la case suivante de `xEmid`.

> [!INDICATION]
> Pour une différence centrée à l’indice $i$, repérer les tranches correspondant à $i+1$, $i-1$ et $i$. Toutes les valeurs de `dxE` doivent correspondre aux mêmes abscisses que `xEmid[1:-1]`.

#### Solution

À $\theta_{10}$ nominal fixé, `xEsup` et `xEinf` contiennent les résultats de deux calculs séparés de $2h_{10}$, à **même** $\theta_{20}$. Pour faire varier seulement $\theta_{20}$, on reste dans `xEmid` et on décale l’indice de part et d’autre du point étudié. Les valeurs supplémentaires aux deux extrémités de la grille assurent une différence centrée jusque sur les bornes du tracé.

Voici les deux boucles, en utilisant les vecteurs `theta20simu` et `theta10simu` construits comme dans le sujet :

```python
h10, h20 = np.radians([dtheta10, dtheta20])

for theta10 in theta10trace:
    t10 = np.radians(theta10)
    xEinf, _ = MGD(t10 - h10, theta20simu)
    xEmid, _ = MGD(t10, theta20simu)
    xEsup, _ = MGD(t10 + h10, theta20simu)

    dxEsurDtheta10 = (xEsup[1:-1] - xEinf[1:-1]) / (2*h10)
    dxEsurDtheta20 = (xEmid[2:] - xEmid[:-2]) / (2*h20)
    dxE = dxEsurDtheta10*h10 + dxEsurDtheta20*h20
    axTheta10.plot(xEmid[1:-1], dxE)

for theta20 in theta20trace:
    t20 = np.radians(theta20)
    xEinf, _ = MGD(theta10simu, t20 - h20)
    xEmid, _ = MGD(theta10simu, t20)
    xEsup, _ = MGD(theta10simu, t20 + h20)

    dxEsurDtheta10 = (xEmid[2:] - xEmid[:-2]) / (2*h10)
    dxEsurDtheta20 = (xEsup[1:-1] - xEinf[1:-1]) / (2*h20)
    dxE = dxEsurDtheta10*h10 + dxEsurDtheta20*h20
    axTheta20.plot(xEmid[1:-1], dxE)
```

Les deux termes que l’on additionne sont des millimètres : chacun est le produit d’une dérivée en $\mathrm{mm\,rad^{-1}}$ et d’une perturbation en radians. Ici le sujet utilise la même valeur pour le pas de différence finie et pour la perturbation à propager.

> [!PIEGE]
> Calculer `xEsup - xEinf` sans prendre les points intérieurs donne deux valeurs de plus que `xEmid[2:] - xEmid[:-2]`. L’enjeu n’est pas seulement d’égaliser les tailles : il faut centrer les deux dérivées sur les **mêmes poses**.

### Q23
> [!INDICATION]
> Chercher la pose la plus sensible parmi les deux familles de tracés. La différentielle permet ensuite une règle de proportionnalité.

> [!INDICATION]
> Le programme perturbe les angles des bras ; le codeur mesure un angle d’un autre arbre. Dans quel rapport sont leurs déplacements ?

#### Solution

Notons $D$ le maximum de $|\mathrm dx_E|$ pour les perturbations d’essai de $1^\circ$ simultanément sur les deux bras. Comme le trait des courbes a disparu de l’extraction de la figure 7, on peut retrouver cette lecture à partir des lignes tracées par le programme :

```python
D = max(np.max(np.abs(ligne.get_ydata()))
        for axe in (axTheta10, axTheta20)
        for ligne in axe.lines)
```

On obtient environ $13{,}78\,\mathrm{mm}$, soit $14\,\mathrm{mm}$ en arrondissant la lecture vers le haut. Pour une autre amplitude commune $\delta\theta_b$, l’erreur horizontale dans l’approximation différentielle est multipliée par $\delta\theta_b/(1^\circ)$. Pour rester dans $0{,}1\,\mathrm{mm}$ en valeur absolue, le pas côté bras doit donc être au plus de l’ordre de :

$$\delta\theta_b=\frac{0{,}1}{14}\times1^\circ\simeq0{,}00714^\circ.$$

Un incrément du moteur est divisé par 35 en sortie de réducteur. L’angle admissible **côté codeur** est donc plus grand, et non plus petit :

$$\boxed{\delta\theta_m\leq 35\,\delta\theta_b\simeq0{,}25^\circ}.$$

Par « résolution minimale », on entend ici une finesse de comptage au moins aussi bonne que ce seuil ; c’est bien un **maximum** pour la taille d’un incrément. Sans l’arrondi graphique de $D$, le seuil est voisin de $0{,}254^\circ$.

### Q24
> [!INDICATION]
> Séparer le nombre de périodes du signal d’une voie et le nombre de transitions que le compteur exploite pendant un tour.

#### Solution

Une période sur chaque voie en quadrature fournit au total quatre transitions : deux sur la voie A et deux sur la voie B. Pour un codeur à $n$ points physiques par tour, le pas de comptage moteur vaut $360^\circ/(4n)$.

En retenant $0{,}25^\circ$ pour le pas admissible, il faut au moins $360/0{,}25=1440$ transitions. Le nombre de points demandé est donc :

$$\boxed{n_{\min}=1440/4=360\ \text{points par tour}}.$$

Si l’on exploite numériquement la figure B plutôt qu’une lecture graphique arrondie, le seuil est légèrement différent : $n_{\min}=\lceil 360D/(4\times35\times0{,}1)\rceil=355$ pour $D\simeq13{,}78$ exprimé en mm. **360 points** assurent la condition avec l’arrondi conservateur de la figure. On ne divise pas à nouveau par 35 : le changement d’arbre a déjà été fait en Q23.

### Q25
> [!INDICATION]
> Relever l’unité angulaire dans la rigidité donnée. La sensibilité de dépose emploie-t-elle la même unité ?

#### Solution

La rigidité associe $41\,\mathrm{N\,m}$ à **une minute d’arc** de déformation. Sous $358\,\mathrm{N\,m}$, la torsion est donc de $8{,}73$ minutes d’arc. Une minute d’arc étant le soixantième d’un degré :

$$|\Delta\theta_{20}|=\frac{358}{41\times60}\,^\circ\simeq0{,}1455^\circ.$$

Cette valeur est déjà donnée en **sortie** de réducteur. L’axe 1 ne contribuant pratiquement pas à cette erreur, on emploie la sensibilité mesurée pour l’axe 2 seul à la dépose :

$$\boxed{|\Delta x_E|\simeq6\times0{,}1455=0{,}87\ \mathrm{mm}<5\ \mathrm{mm}}.$$

> [!PIEGE]
> Comparer directement $0{,}87\,\mathrm{mm}$ à $0{,}1\,\mathrm{mm}$ confondrait précision et répétabilité. Une torsion identique à chaque dépose d’une même charge peut déplacer la position moyenne sans disperser les déposes autour de cette moyenne.

## Partie V — Exigence fonctionnelle « gérer le mouvement »

Le motovariateur est ici ramené à un premier ordre de **vitesse**. Un intégrateur supplémentaire transforme cette vitesse en position. Le retour de position corrige l’erreur, tandis que l’anticipation utilise la dérivée de la consigne sans attendre l’apparition d’un écart.

### Q26
> [!INDICATION]
> Pour chaque gain, diviser la variation de sortie par la variation d’entrée. Préciser si la donnée du codeur est donnée avant ou après l’unité de comptage.

#### Solution

À régime constant, $10\,\mathrm V$ en entrée donnent $629\,\mathrm{rad\,s^{-1}}$ en sortie. On a donc $\boxed{K_1=62{,}9\,\mathrm{rad\,s^{-1}\,V^{-1}}}$.

L’écriture extraite « 217 » est comprise comme $2^{17}$ incréments par tour du système codeur-compteur. Cette lecture est cohérente avec le besoin de plus de mille incréments par tour de Q24, contrairement à 217 incréments. Un tour étant égal à $2\pi$ radians :

$$\boxed{K_2=\frac{131072}{2\pi}\simeq20861\ \mathrm{rad^{-1}}}.$$

Le facteur quatre de Q24 ne doit pas réapparaître : les incréments sont ceux **délivrés par l’unité de comptage**.

### Q27
> [!INDICATION]
> Trouver d’abord la pulsation à laquelle la phase donne la marge voulue. Le gain proportionnel doit ensuite placer la coupure à cette pulsation.

#### Solution

Pour $K_3>0$, les gains ne déphasent pas. L’intégrateur apporte $-90^\circ$ et le premier ordre apporte $-\arctan(\omega/\omega_0)$. La marge de phase se mesure à $\omega_c$ tel que $|H_{\mathrm{BO}}(j\omega_c)|=1$. Imposer $45^\circ$ revient donc à écrire :

$$-90^\circ-\arctan(\omega_c/\omega_0)=-135^\circ.$$

D’où $\omega_c=\omega_0=2\pi\times2000\,\mathrm{rad\,s^{-1}}$. À cette pulsation, le premier ordre réduit son gain statique d’un facteur $\sqrt2$ et l’intégrateur a pour module $1/\omega_0$. Ainsi :

$$\begin{aligned}
1&=\frac{K_1K_2K_3}{\sqrt2\,\omega_0},\\
K_3&=\frac{\sqrt2\,\omega_0}{K_1K_2}.
\end{aligned}$$

**Numériquement, $K_3\simeq0{,}0135\,\mathrm V$ par unité d’écart numérique.** La marge de $45^\circ$ se situe bien dans l’intervalle exigé.

> [!METHODE]
> Pour régler un gain réel positif, utiliser la phase pour trouver **où** couper, puis le module pour savoir **de combien** multiplier. La phase à une pulsation donnée ne change pas quand on règle ce gain, mais la pulsation de coupure change.

### Q28
> [!INDICATION]
> Se demander si le bloc d’anticipation est parcouru lorsque l’on fait un tour de la boucle de retour. Examiner ensuite l’effet de $K_3$ sur l’amortissement des pôles.

#### Solution

L’anticipation est alimentée par la consigne : elle modifie la réponse à cette consigne sans modifier le dénominateur fermé à $K_3$ fixé. Avec $G=K_1K_2K_3$, ce dénominateur est $\tau p^2+p+G$. En divisant par $\tau$ et en identifiant à $p^2+2\zeta\omega_n p+\omega_n^2$, on trouve :

$$\zeta=\frac{1}{2\sqrt{\tau G}}.$$

Pour amortir davantage le mouvement et réduire le dépassement, il faut donc **diminuer $K_3$**. La coupure se déplace alors vers les basses fréquences et la marge de phase augmente. On ne doit pas diminuer le gain sans limite : la borne de $50^\circ$ correspond à $\omega_c/\omega_0=\tan40^\circ$, soit $K_3\simeq0{,}0105\,\mathrm V$. Une diminution depuis le réglage de Q27 doit rester au-dessus de ce seuil pour respecter la marge spécifiée. L’énoncé n’impose pas un dépassement chiffré permettant de fixer un nouveau gain unique.

### Q29
> [!INDICATION]
> Écrire séparément les deux contributions à la tension de commande. L’anticipation porte sur la consigne et la correction proportionnelle sur l’écart mesuré.

> [!INDICATION]
> Déterminer le rapport sortie/consigne avant de passer au rapport erreur/consigne.

#### Solution

Notons $\theta_c=\theta_{m1c}$ et $\theta=\theta_{m1}$. L’écart physique est $\mu=\theta_c-\theta$ ; l’écart numérique en sortie de comparateur est $\varepsilon=K_2\mu$. Les signaux vérifient :

$$\begin{aligned}
U_c&=K_3K_2(\theta_c-\theta)+K_4p\theta_c,\\
p(\tau p+1)\theta&=K_1U_c.
\end{aligned}$$

Après substitution et regroupement des termes en $\theta$, le rapport fermé est :

$$\frac{\theta}{\theta_c}=\frac{G+K_1K_4p}{p(\tau p+1)+G},\qquad G=K_1K_2K_3.$$

L’erreur rapportée à la consigne est $1-\theta/\theta_c$. Les termes constants $G$ s’annulent au numérateur, d’où :

$$\boxed{\mu(p)=\frac{p(\tau p+1-K_1K_4)}{p(\tau p+1)+K_1K_2K_3}\,\theta_{m1c}(p)}.$$

La disparition du terme constant annonce déjà un bon comportement en poursuite d’une position constante.

### Q30
> [!INDICATION]
> Utiliser le théorème de la valeur finale sur le signal d’erreur, pas directement sur une fonction de transfert. Introduire successivement les deux entrées demandées.

#### Solution

Le polynôme caractéristique $\tau p^2+p+G$ est du second ordre à coefficients strictement positifs pour $G>0$ : ses racines sont à partie réelle négative. On peut donc utiliser la valeur finale pour les erreurs considérées. Notons $H_\mu=\mu/\theta_c$.

- Pour l’échelon unité, $\mu(p)=H_\mu(p)/p$. La valeur finale vaut $H_\mu(0)$, nulle à cause du facteur $p$ du numérateur.
- Pour la rampe unité, $\mu(p)=H_\mu(p)/p^2$. Il reste un facteur $1/p$ après multiplication par $p$ dans le théorème de la valeur finale.

On obtient :

$$\begin{aligned}
\boxed{\mu_p=0}\\
\boxed{\mu_v=\frac{1-K_1K_4}{K_1K_2K_3}}
\end{aligned}$$

L’**erreur de position** permanente est donc inférieure à $0{,}1\,\%$ de l’échelon. En revanche, la présence d’un intégrateur ne suffit pas, à elle seule, à annuler le traînage : si $K_4=0$, celui-ci vaut $1/G$ pour la rampe unité.

### Q31
> [!INDICATION]
> Une rampe de position correspond à une vitesse constante. Quelle commande de vitesse faudrait-il fournir si la boucle de retour n’avait plus aucun écart à corriger ?

#### Solution

Pour minimiser la valeur absolue du traînage, on peut l’annuler exactement dans le modèle. Il suffit que $K_1K_4=1$, soit :

$$\boxed{K_4=\frac1{62{,}9}\simeq0{,}0159\ \mathrm{V\,s\,rad^{-1}}}.$$

Physiquement, l’anticipation transforme une vitesse de consigne en la tension qui produit cette vitesse en régime établi. Le retour proportionnel n’a alors pas besoin d’un écart de position permanent pour entretenir le mouvement. **L’erreur de traînage est nulle**, donc conforme au seuil de $0{,}1\,\%$. Cela ne signifie pas que l’erreur soit nulle pendant les accélérations.

## Partie VI — Synthèse

La comparaison porte sur l’emplacement des masses mobiles et sur la conversion entre trajectoire de l’objet et trajectoires des axes. Elle ne se réduit pas à comparer deux technologies de moteurs.

### Q32
> [!INDICATION]
> Pour un déplacement horizontal, faire l’inventaire de ce qui se déplace dans chaque robot. Pour un déplacement vertical, demander combien d’axes doivent recevoir une nouvelle consigne.

#### Solution

| Point de comparaison | Structure cartésienne | Structure delta 2 axes |
|---|---|---|
| Masses à accélérer | Le chariot entraîne le produit mais aussi l’ensemble de motorisation verticale. L’axe horizontal doit donc développer un effort important à chaque accélération. | Les moteurs et les réducteurs restent fixes ; seuls les bras, le préhenseur et la charge sont déplacés. Cette architecture favorise les transferts rapides. |
| Transmission des efforts | Les directions d’action sont fixes et le lien entre effort moteur et effort de translation est simple pour une transmission de rapport donné. | Les efforts passent par deux chaînes. Leur partage dépend de la géométrie : en Q11, un seul bras secondaire porte l’effort. Une pose proche d’une singularité peut être pénalisante. |
| Élaboration des consignes | Les coordonnées horizontale et verticale correspondent directement aux courses des axes ; il reste à coordonner les profils temporels pour une trajectoire composée. | Deux axes suffisent et l’orientation est maintenue mécaniquement, mais une translation suivant une seule direction exige en général deux rotations coordonnées, calculées par le modèle inverse. |
| Maîtrise de la position | La conversion incréments-course d’un axe est essentiellement fixée par sa transmission. Les performances restent limitées par les masses embarquées et les déformations. | On peut asservir chaque moteur en position, mais la conversion d’une erreur de codeur en erreur de dépose dépend de la pose. La torsion en aval du codeur échappe à sa mesure directe. |

Le compromis est donc **inertie mobile plus faible contre commande géométrique plus complexe**. Il ne s’agit pas d’un gain de force uniforme dans tout l’espace de travail.

## Bilan

Trois contrôles permettent de retrouver le fil du sujet :

- **Suivre l’arbre de référence.** Le réducteur divise la vitesse moteur pour obtenir celle du bras ; il divise aussi le couple de charge lorsqu’on le ramène au moteur. En revanche, l’inertie donnée au rotor et la torsion annoncée en sortie sont déjà sur leurs arbres respectifs.
- **Comparer des grandeurs de même nature.** Couple efficace et couple nominal renseignent sur le régime thermique ; couple de pointe et couple maximal sur la faisabilité instantanée. De même, le fondamental entre phases ne se compare ni à la tension simple ni à la valeur efficace totale de la MLI.
- **Identifier l’erreur que l’on règle.** La résolution du codeur limite l’erreur discrète ; la rigidité limite le décalage sous charge ; le gain de boucle fixe l’amortissement ; l’anticipation de vitesse agit sur le traînage. Aucun de ces réglages ne remplace les trois autres.

Les résultats à retenir pour ce transfert sont un couple de pointe voisin de $11\,\mathrm{N\,m}$, une tension moteur de $200\,\mathrm V$ entre phases, un pas de comptage moteur d’environ un quart de degré au plus et une anticipation égale à l’inverse du gain statique de vitesse.
