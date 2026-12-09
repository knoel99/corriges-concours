# Centrale-Supélec MP — Sciences industrielles 2021 · Corrigé guidé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

**Rédaction** · GPT-6.2 Astra Max · vitesse non renseignée

## Présentation du sujet

Comment passer d'une durée d'écho ultrasonore à un ordre de contre-braquage ? L'épreuve suit cette chaîne de décisions et se termine par un essai qui en montre la limite : suivre correctement un angle de roue n'est pas exactement suivre une trajectoire.

- **Partie I :** délimiter ce qui est automatique et ce qui reste à la charge du conducteur.
- **Partie II, Q1 à Q11 :** valider une place, raccorder deux arcs de cercle, puis passer de la trajectoire du train arrière à l'orientation d'une roue avant.
- **Partie III, Q12 à Q26 :** identifier les constituants de la direction RC, fermer une chaîne géométrique, ramener les inerties à un axe commun, puis identifier et boucler un modèle de servomoteur.
- **Partie IV, Q27 à Q30 :** régler un gain sous contrainte de non-dépassement, expliquer l'effet du sol et choisir un correcteur à partir des marges de stabilité.
- **Partie V, Q31 à Q33 :** distinguer la validation de l'asservissement de celle du stationnement.

**Organisation possible des 4 h, calculatrice autorisée :** 10 min de lecture, 55 min pour la partie II, 105 min pour la partie III, 45 min pour la partie IV et 25 min pour la synthèse et la relecture. Les Q1–Q3, Q12, Q21 et Q23 sont accessibles indépendamment de calculs longs. Une difficulté à lire un essai d'identification ne doit pas bloquer Q24 : les paramètres du modèle global sont redonnés.

Dans cette version du sujet, plusieurs graphiques ont conservé leurs axes mais perdu leurs courbes. Les solutions expliquent alors **quelle lecture faire et comment l'exploiter**, sans confondre une valeur imposée pour la suite et une valeur mesurée.

## Partie I — Introduction

**I.A — Présentation générale.** Le conducteur contrôle le déplacement ; le calculateur impose la direction. Une alerte de proximité n'est donc pas, à elle seule, une commande de freinage.

**I.B — Problématique et organisation de l'étude.** Le point étudié est $F$, centre du train arrière. Il est bien choisi pour construire les arcs, mais ce n'est pas nécessairement le point de la voiture qui passe le plus près d'un obstacle. Cette distinction sert dès Q8 et de nouveau à la dernière question.

## Partie II — Détection de l'environnement et prédiction de la trajectoire de stationnement

**II.A — Détection et caractérisation d'une place libre (exigence 1.4)**

Deux temps différents interviennent : une **durée de parcours du véhicule** entre les extrémités de la place et un **temps de vol de l'onde** entre émission et écho. Leur associer la bonne vitesse suffit à traiter les deux tests de dimension.

### Q1
> [!INDICATION]
> Pour chaque exigence, se demander d'abord quelle information doit être produite : la géométrie d'une place d'un côté déterminé, ou une alerte concernant un obstacle.

#### Solution

La place est côté passager. Quand la voiture avance parallèlement à la file, les capteurs latéraux **$a$ à l'avant et $c$ à l'arrière**, de ce côté, peuvent repérer l'interruption de la file puis sa reprise. Ce sont donc des candidats pour l'exigence 1.4. L'algorithme étudié n'a besoin que de **$a$** : le déplacement de ce seul capteur suffit à balayer la longueur de la place.

L'exigence 1.6.1 ne se limite pas à la place visée. Par exemple, en reculant, la voiture peut rapprocher sa face arrière d'un obstacle et déporter son avant du côté opposé. **Tous les capteurs** $a,b,c,d,a',b',c',d'$ peuvent servir à informer le conducteur, selon la zone qu'ils couvrent.

### Q2
> [!INDICATION]
> Entre les deux changements brusques de portée, quel mobile parcourt la longueur recherchée ? Appliquer ensuite le seuil de longueur de la figure 26.

#### Solution

À $T_a$ le capteur latéral quitte le premier obstacle ; à $T_b$ il atteint le second. C'est le **même capteur** aux deux instants : sa position sur la carrosserie ne nécessite aucune correction de longueur. À vitesse constante :

$$L=V_d\Delta T_p$$

Le diagramme impose une réserve longitudinale totale de deux fois $0{,}50\,\mathrm m$ en plus de la longueur du véhicule. Comme $V_d>0$ :

$$\boxed{\Delta T_p\geq\frac{L_v+1{,}00\,\mathrm m}{V_d}}$$

Si la vitesse est connue en $\mathrm{km\,h^{-1}}$, on la divise par $3{,}6$ avant de l'utiliser avec des longueurs en mètres et des temps en secondes.

### Q3
> [!INDICATION]
> Dessiner une coupe transversale : capteur, alignement du flanc des voitures déjà garées, obstacle au fond de la place. La distance entre les deux derniers repères n'est pas la portée du capteur.

> [!INDICATION]
> Le chronomètre s'arrête quand l'onde revient à la membrane, pas quand elle touche l'obstacle.

#### Solution

Une onde parcourant l'aller-retour en $T_e$ mesure une distance aller $d=V_sT_e/2$. La portée avant l'ouverture de la place vaut $D$. La plus grande portée utile pendant l'ouverture vaut $D+e$. En isolant la largeur disponible :

$$e=\frac{V_sT_{e,\max}}{2}-D$$

Le seuil est la largeur du véhicule **augmentée** de $0{,}15\,\mathrm m$. On doit donc tester :

$$\boxed{T_{e,\max}\geq \frac{2(D+e_v+0{,}15\,\mathrm m)}{340\,\mathrm{m\,s^{-1}}}}$$

> [!METHODE]
> Si la position latérale de la voiture varie d'un essai à l'autre, on peut prendre comme référence le temps d'écho $T_{e,D}$ devant la file. À distance latérale constante pendant un balayage, $e=V_s(T_{e,\max}-T_{e,D})/2$ : la référence enlève le décalage $D$.

**II.B — Trajectoire à suivre pour le stationnement (exigence 1.2)**

**II.B.1 — Caractérisation de la trajectoire à suivre**

On travaille avec l'axe $x_0$ dans le sens du recul initial et l'axe $y_0$ dirigé vers la place. Il est utile de placer **d'abord le point de départ et le point d'arrivée**, et seulement ensuite les centres des cercles.

### Q4
> [!INDICATION]
> Classer une grandeur en se demandant si elle change quand la même voiture se présente devant une autre place, puis si elle est mesurée ou choisie.

#### Solution

La largeur $e_v$, le porte-à-faux arrière $L_F$ et la longueur $L_v$ sont des données du **véhicule**. Elles peuvent être enregistrées indépendamment de toute manœuvre.

Les informations sur **la place et la présentation du véhicule** sont $D$ (portée devant la file), $e$ (différence de portées) et $L$ (écartement longitudinal des fronts de détection). Pour $L$, les ultrasons fournissent les instants, mais la vitesse du véhicule est également nécessaire. La position d'un obstacle peut ensuite être suivie par odométrie. Ainsi, on sait où arrêter le recul rectiligne : en $O$, à la hauteur de $B$ pour le train arrière.

Les distances finales $L_a$ et $d_r$ sont des **objectifs de dégagement**, avec des minima de $0{,}20\,\mathrm m$ et $0{,}15\,\mathrm m$. Ces minima ne sont pas des mesures et n'imposent pas de viser exactement l'égalité. Pour les objectifs retenus, on doit **déterminer $P$, puis $R$ et la position des deux centres**, en s'assurant que la construction est possible.

### Q5
> [!INDICATION]
> Pour localiser $F_f$, partir de la limite arrière de la place suivant $x_0$ et de sa limite côté trottoir suivant $y_0$. Attention : $F_f$ n'est ni sur le pare-chocs ni sur le flanc.

> [!INDICATION]
> Quelle transformation de centre $P$ échange les deux arcs ? Que fait-elle de leurs extrémités autres que $P$ ?

#### Solution

À partir de $O$, la limite arrière de la place est à l'abscisse $L$. Si l'on revient de cette limite vers le train arrière, on retire **le jeu $L_a$ puis le porte-à-faux $L_F$** :

$$x_f=L-L_a-L_F$$

Transversalement, il faut partir de l'axe médian initial du véhicule. Pour atteindre le fond de la place, on franchit $e_v/2$, puis $D$, puis $e$. Pour revenir de ce fond à l'axe médian final, on retire $d_r$ puis $e_v/2$. On obtient :

$$y_f=D+e-d_r$$

Les centres sont symétriques par rapport à $P$. Les rayons aboutissant à $O$ et $F_f$ sont verticaux, de même longueur et de sens opposés. La symétrie centrale envoie donc $O$ sur $F_f$. Puisque $O$ est l'origine de $R_0$, les coordonnées de $P$ sont :

$$\boxed{x_p=\frac{L-L_a-L_F}{2}}$$

$$\boxed{y_p=\frac{D+e-d_r}{2}}$$

> [!PIEGE]
> Le fait que $P$ soit le milieu de $[O_1O_2]$ ne signifie pas qu'il est le milieu de n'importe quel couple de points des cercles. Ici on a identifié **les deux rayons opposés** qui justifient cette propriété pour $O$ et $F_f$.

### Q6
> [!INDICATION]
> $O$ et $O_1$ ont même abscisse. Projeter le rayon qui aboutit au point de tangence sur la direction longitudinale.

#### Solution

De $O_1$ à $P$ on va vers la droite et vers le bas, selon une droite à $45^\circ$ des axes. On a $x_p=R/\sqrt{2}$. D'où, avec l'expression de l'abscisse précédente :

$$\boxed{R=\frac{L-L_a-L_F}{\sqrt{2}}}$$

Une vérification transversale est possible. Le gain d'ordonnée sur le premier arc est $R-R/\sqrt{2}$, et il est identique sur le second. Le déplacement transversal total imposé par ce choix d'arcs vaut donc $(2-\sqrt{2})R$. Ainsi :

$$D+e-d_r=(\sqrt{2}-1)(L-L_a-L_F)$$

Cette dernière relation sert à contrôler les objectifs de fin de manœuvre : une fois le déplacement longitudinal fixé, la construction à deux arcs de $45^\circ$ ne peut pas réaliser n'importe quel déplacement latéral.

**II.B.2 — Simulation et validation de la trajectoire à suivre**

### Q7
> [!INDICATION]
> Une représentation paramétrique de cercle demande deux informations : les coordonnées de son centre dans le bon repère, et les composantes du rayon tournant.

> [!INDICATION]
> Tester le sens de variation de l'angle aux deux extrémités : en $F_f$, le rayon issu de $O_2$ est vertical vers le haut.

#### Solution

Dans $R_0$, le premier centre est $(0,R)$. La tangence extérieure donne $O_1O_2=2R$. En projetant le vecteur des centres incliné de $-45^\circ$, on trouve :

$$\overrightarrow{OO_2}=\sqrt{2}R\vec x_0+(1-\sqrt{2})R\vec y_0$$

À ce vecteur, on ajoute $\overrightarrow{O_2F}$, de composantes $R\cos\theta_2$ et $R\sin\theta_2$, l'angle étant pris depuis $+\vec x_0$. Finalement :

$$\boxed{x(\theta_2)=\sqrt{2}R+R\cos\theta_2}$$

$$\boxed{y(\theta_2)=(1-\sqrt{2})R+R\sin\theta_2}$$

Au raccord, $\overrightarrow{O_2P}$ pointe en haut à gauche : $\theta_2=3\pi/4$. À la fin, $\theta_2=\pi/2$. **Pour simuler le recul, il faut parcourir l'intervalle dans le sens décroissant.** En remplaçant l'angle par $\pi/2$, on retrouve bien l'abscisse finale $\sqrt{2}R$.

### Q8
> [!INDICATION]
> Séparer trois vérifications : la place admise en entrée, le véhicule contenu dans la place à la fin, et le véhicule qui ne touche rien en chemin.

#### Solution

L'exigence 1.4 est satisfaite **par choix du cas simulé** : on prend une place de longueur au moins $L_v+1\,\mathrm m$ et de largeur au moins $e_v+0{,}15\,\mathrm m$. Cela ne valide pas encore la manœuvre : même une place profonde peut être inaccessible le long d'une trajectoire mal choisie.

En position finale de la figure 8, on doit examiner les bords du véhicule. Pour un véhicule parallèle, la lecture longitudinale à effectuer est $L_a=L-(x_f+L_F)$. La lecture transversale est $d_r=D+e-y_f$. L'exigence **1.5** requiert une voiture contenue dans la place, avec $L_a\geq0{,}20\,\mathrm m$ et $d_r\geq0{,}15\,\mathrm m$.

Pendant les deux arcs, l'exigence **1.6.3** concerne le passage de **toute la carrosserie**. On surveille en particulier les coins à proximité de $B$ pendant le braquage et l'arrière en fin d'insertion. Le sujet annonce la validation pour le cas simulé ; les contours perdus dans l'extraction ne permettent pas d'en mesurer les réserves au-delà des seuils.

> [!METHODE]
> Une simulation de non-collision compare les contours à chaque pas, ou l'enveloppe balayée aux obstacles. Quatre silhouettes affichées facilitent la lecture mais ne constituent pas, à elles seules, une preuve de non-collision entre deux positions affichées.

**II.C — Direction du véhicule**

La donnée de vitesse concerne le centre $C$ de la roue avant intérieure, pas le point $F$. Ces points ont la même vitesse angulaire autour de $O_1$, mais **pas le même rayon ni la même vitesse linéaire**.

### Q9
> [!INDICATION]
> Composer les vecteurs de $C$ à $O_1$ en passant par $F$. Dans le champ des vitesses d'une rotation, vérifier ensuite le sens du vecteur multiplié par la vitesse angulaire.

#### Solution

Les données du sujet portent sur $\overrightarrow{CF}$ et $\overrightarrow{FO_1}$. Leur somme est :

$$\overrightarrow{CO_1}=L_t\vec x_v+(R-e_t)\vec y_v$$

Le point du champ des vitesses situé en $O_1$ a une vitesse nulle. Il faut donc partir de **$O_1$ vers $C$** pour le transport des vitesses. Comme $\vec z_0\times\vec x_v=\vec y_v$ et $\vec z_0\times\vec y_v=-\vec x_v$, il vient :

$$\boxed{\vec V_{C,V/R_1}=\dot\theta_1\big[(R-e_t)\vec x_v-L_t\vec y_v\big]}$$

Le signe transversal négatif a un sens géométrique : par rapport à la direction de la vitesse en $F$, la tangente au cercle en $C$ est inclinée du côté $-\vec y_v$.

### Q10
> [!INDICATION]
> Écrire les deux projections de la vitesse dirigée suivant la roue. Chercher une opération qui élimine à la fois la norme de la vitesse et la vitesse angulaire.

#### Solution

La roue roule dans la direction de $\vec x_r$. Avec l'angle orienté $\alpha=(\vec x_v,\vec x_r)$, les projections de Q9 donnent :

$$\begin{aligned}
v\cos\alpha&=(R-e_t)\dot\theta_1,\\
v\sin\alpha&=-L_t\dot\theta_1.
\end{aligned}$$

En divisant la seconde équation par la première :

$$\boxed{\tan\alpha_{c1}=-\frac{L_t}{R-e_t}}$$

Dans la plage de braquage usuelle, $\alpha_{c1}=-\arctan[L_t/(R-e_t)]$. L'angle est constant car $R$ est constant. À empattement $L_t$ fixé, son module augmente lorsque le virage se resserre : cette vérification permet aussi de repérer un quotient inversé.

### Q11
> [!INDICATION]
> Placer sur l'axe des temps le début du recul, le passage en $O$, le passage en $P$ et la fin de l'insertion. Associer à chaque intervalle sa courbure.

> [!INDICATION]
> Pour passer d'un angle parcouru à une durée, utiliser la vitesse angulaire autour du centre du cercle. Si l'on part de $v$, il faut prendre le rayon du point où $v$ est définie.

#### Solution

Soit $\beta=|\alpha_{c1}|$. La phase 0 est rectiligne : angle nul. Sur $C_1$, il faut le braquage $-\beta$ de Q10. Sur $C_2$, la courbure est de signe opposé ; la consigne de braquage de la roue intérieure, dans la description symétrique du sujet, vaut $+\beta$. Le retour à zéro après la fin est indiqué pour une éventuelle avance rectiligne.

```text
αc
+β                            ┌──────────┐
 0       ───────────┐         │          └────→ t
−β                  └─────────┘
         t0         t1        t2         t3
         rectiligne    sur C1    sur C2
```

$t_1=t_0+\Delta T_0$ est le passage en $O$ ; $t_2=t_1+\Delta T_1$ est le passage en $P$ ; $t_3=t_2+\Delta T_1$ est l'arrivée en $F_f$. Sur la ligne droite, tous les points du châssis ont la même vitesse, d'où $\Delta T_0=F_0O/v$.

Sur l'arc, la distance au centre de rotation de la roue considérée est $O_1C=\sqrt{(R-e_t)^2+L_t^2}$. La vitesse angulaire en module est $v/O_1C$. L'angle parcouru est $\pi/4$, d'où :

$$\boxed{\Delta T_1=\frac{\pi O_1C}{4v}}$$

> [!PIEGE]
> La longueur de l'arc décrit par $F$ est bien $\pi R/4$, mais la diviser par $v$ ne donnerait la durée que si $v$ était la vitesse de $F$. Par ailleurs, les sauts du graphique sont des sauts **de consigne**, pas des rotations instantanées des roues réelles.

## Partie III — Modélisation de la commande de direction et validation des performances

**III.A — Modélisation de la direction du véhicule radio commandé**

**III.A.1 — Étude structurelle de la direction du véhicule radio commandé**

Le changement d'échelle permet de travailler sur une transmission accessible. Il faut distinguer le mouvement **mesuré**, celui du bras du servomoteur, du mouvement **visé**, celui des roues.

### Q12
> [!INDICATION]
> Suivre d'abord l'énergie à partir de la batterie. Repartir ensuite du point où l'angle est mesuré pour suivre l'information en sens inverse.

#### Solution

La batterie alimente le **hacheur (1)**, qui module la puissance électrique envoyée au **moteur à courant continu (2)**. Ce moteur produit la rotation de son arbre. Le **réducteur (3)** abaisse la vitesse et augmente le couple disponible en sortie. La **transmission de direction (4)**, faite des bras, de la tige et des bielles, transmet le mouvement aux fusées.

Au niveau du **servomoteur (5)**, la grandeur de sortie utilisée pour le retour est **la position angulaire $\alpha_1$ du bras solidaire de l'axe de sortie du réducteur**. Le **potentiomètre (6)** en donne une image électrique. Le **microcontrôleur (7)** traite consigne et mesure pour commander la modulation.

Ce parcours explique la position du prélèvement dans la figure 12 : il se fait avant la transmission modélisée par $H_t$, et non directement sur la roue orientée.

**III.A.2 — Commande angulaire des roues directrices**

**a) Modélisation de la transmission de la direction et détermination de $H_t(p)$**

### Q13
> [!INDICATION]
> Fermer le contour $A,B,C,D,A$ sans remplacer les angles par de petits angles. Quelle projection profite le mieux de la quasi-verticalité de la tige 2 ?

#### Solution

Avec les vecteurs orientés du paramétrage, l'équation vectorielle est :

$$l_1\vec x_1+b\vec x_2+(a-l_1)\vec x_3=a\vec x+b\vec y$$

Les composantes transversales des $\vec x_i$ sont les $\sin\alpha_i$. La projection suivant $\vec y$ donne :

$$l_1\sin\alpha_1+b\sin\alpha_2+(a-l_1)\sin\alpha_3=b$$

La tige 2 est proche de la verticale, donc $\sin\alpha_2\simeq1$. On élimine les deux termes en $b$. Dans ce modèle :

$$\boxed{\sin\alpha_3=k\sin\alpha_1\,,\qquad k=-\frac{l_1}{a-l_1}}$$

Le signe indique des rotations de sens opposés. Il n'a pas été nécessaire de supposer $\alpha_1$ et $\alpha_3$ petits.

### Q14
> [!INDICATION]
> Identifier la fenêtre de fonctionnement puis comparer le tracé, sur cette fenêtre seulement, à une droite. Quelle est la position neutre du mécanisme ?

#### Solution

Au neutre les deux angles sont nuls : l'approximation affine à rechercher est donc une **proportionnalité**. Sur le domaine utile, de $\alpha_3=0$ à $\alpha_3=-45^\circ$, on assimile la branche de la figure 15 à sa droite moyenne. On en tire $\alpha_3\simeq K_{31}\alpha_1$, avec un **gain négatif**. Si $\alpha_1^*$ est la valeur lue pour $\alpha_3=-45^\circ$, une estimation de ce gain est :

$$K_{31}\simeq-\frac{45^\circ}{\alpha_1^*}$$

On peut aussi calculer la pente entre deux points éloignés appartenant à la portion quasi rectiligne. Le rapport est le même en degrés par degré qu'en radians par radian. La courbe manque dans l'extraction : l'abscisse $\alpha_1^*$ et donc le nombre demandé ne peuvent pas être lus.

La relation de Q13 fournit un contrôle local : par dérivation au neutre, $\mathrm d\alpha_3/\mathrm d\alpha_1=k$. C'est **la pente à l'origine**, pas nécessairement la pente moyenne sur toute la course. Pour la suite, on garde $K_{31}$ symbolique ; le second mécanisme conduit au gain global $\lambda$ entre bras et roue.

**b) Comportement dynamique de la direction et modélisation du servomoteur**

### Q15
> [!INDICATION]
> Tracer la frontière de $\Sigma$. Où sont le stator du moteur, le châssis, la source du couple visqueux modélisé et les deux membres de chaque liaison de transmission ?

> [!INDICATION]
> Pour une liaison intérieure, le bilan d'énergie de l'ensemble fait intervenir la somme des puissances réciproques, pas la puissance reçue par un seul des solides.

#### Solution

On calcule les puissances **dans le référentiel du châssis**. Une action extérieure possède un acteur hors de $\Sigma$ ; une interaction intérieure a ses deux acteurs dans $\Sigma$.

**Puissances extérieures :**

1. Le stator, lié au châssis, exerce le couple $C_m$ sur le rotor. Sa puissance est $C_m\omega_m$. Puisque $\dot\alpha_1=K_r\omega_m$, elle vaut $(C_m/K_r)\dot\alpha_1$.
2. L'action visqueuse est explicitement modélisée comme extérieure et appliquée au bras 1. Le produit du moment $-f\dot\alpha_1$ par la vitesse angulaire $\dot\alpha_1$ donne **$-f\dot\alpha_1^2$**.
3. Chaque poids a une puissance nulle, la vitesse du centre de masse étant horizontale ou nulle.
4. Les réactions de liaison du bâti ont une puissance nulle : les axes sont supportés par des liaisons parfaites à un bâti fixe. C'est notamment le cas des pivots des renvois et des fusées.
5. Il n'y a pas de puissance des contacts pneus-sol : il n'y a pas de contact dans cet essai.

**Puissances intérieures :** les liaisons entre bras, tige, bielles et ensembles de roues ainsi que les liaisons idéales dans le motoréducteur transmettent de la puissance. Mais, pour chaque interaction idéale $i\leftrightarrow j$, la somme des puissances reçues par $i$ et $j$ est la puissance de l'action dans le **mouvement relatif**, ici nulle. La puissance intérieure totale est donc nulle.

Le théorème de l'énergie cinétique donne :

$$\boxed{\frac{\mathrm dE_c(\Sigma/0)}{\mathrm dt}=C_m\frac{\dot\alpha_1}{K_r}-f\dot\alpha_1^2}$$

> [!PIEGE]
> Écrire que « les engrenages ne transmettent aucune puissance » serait faux. C'est précisément parce que la puissance transmise par l'un est reçue par l'autre, sans perte dans le modèle, que leur interaction disparaît du bilan global.

### Q16
> [!INDICATION]
> Sur le solide 3, partir du pivot fixe $D$. Sur le solide 5, exploiter la nature de la liaison en $E$ avant d'utiliser la translation.

#### Solution

Le vecteur $\overrightarrow{DE}=l_3\vec y_3$ tourne à la vitesse angulaire $\dot\alpha_3\vec z$. Sa dérivée dans le bâti est $\dot\alpha_3\vec z\times l_3\vec y_3$. Comme $\vec z\times\vec y_3=-\vec x_3$, la vitesse de $E$ sur 3 est $-l_3\dot\alpha_3\vec x_3$.

La liaison en $E$ impose l'égalité des vitesses en ce point, sans imposer l'égalité des vitesses angulaires des deux solides. En utilisant la proportionnalité de Q14 :

$$\boxed{\vec V_{E,5/0}=\vec V_{E,3/0}=-l_3K_{31}\dot\alpha_1\vec x_3}$$

Le solide 5 étant en translation, cette vitesse est également celle de son centre de masse.

### Q17
> [!INDICATION]
> Pour chaque solide, choisir entre « translation » et « rotation autour d'un axe fixe ». Vérifier à quel axe se rapporte chaque inertie donnée.

#### Solution

L'énergie cinétique d'une translation est $mV_G^2/2$ ; celle d'une rotation autour d'un axe fixe est $J_{\rm axe}\omega^2/2$. Il faut tout exprimer avec la même vitesse généralisée $\dot\alpha_1$.

| Système | Vitesse à utiliser | Énergie |
|---|---|---|
| $S$, axe moteur et réducteur | $\dot\alpha_1$ car $J_m$ est déjà rapporté à la sortie | $\tfrac12 J_m\dot\alpha_1^2$ |
| Solide 5 | Norme de la vitesse de Q16 | $\tfrac12 m_5(l_3K_{31})^2\dot\alpha_1^2$ |
| Ensemble 6 | $\dot\alpha=\lambda\dot\alpha_1$ autour de l'axe passant par $P$ | $\tfrac12 J_6\lambda^2\dot\alpha_1^2$ |
| Ensemble $6'$ | Même module de vitesse angulaire, axe passant par $P'$ | $\tfrac12 J_6\lambda^2\dot\alpha_1^2$ |

Le signe d'un gain cinématique importe pour la direction d'une vitesse mais disparaît de chacune de ces énergies.

### Q18
> [!INDICATION]
> Dans la somme des énergies, factoriser la demi-vitesse angulaire au carré. Quelle dimension doit avoir le coefficient restant ?

#### Solution

Les solides 1, 2, 3, $3'$, 4 et $4'$ sont négligés dans l'énergie cinétique. Il reste $S$, la barre en translation et les deux ensembles orientables. Leur somme s'écrit :

$$E_c(\Sigma/0)=\tfrac12\big[J_m+m_5l_3^2K_{31}^2+2J_6\lambda^2\big]\dot\alpha_1^2$$

Par identification :

$$\boxed{J_{\rm eq}=J_m+m_5l_3^2K_{31}^2+2J_6\lambda^2}$$

Chaque terme a bien la dimension $\mathrm{kg\,m^2}$. En dérivant l'énergie et en utilisant Q15, on retrouve l'équation mécanique (III.1) avec le couple moteur rapporté à la sortie.

> [!METHODE]
> Une inertie ramenée à un axe se calcule par égalité des énergies. Pour une rotation, multiplier l'inertie par le **carré du rapport des vitesses angulaires** ; pour une translation, multiplier la masse par le carré du rapport vitesse linéaire/vitesse angulaire.

**c) Identification du servomoteur**

On sépare deux essais : le premier observe une **position** quand le moteur tourne ; le second observe un **courant** quand le moteur ne peut pas tourner. Ils n'identifient pas la même constante de temps.

### Q19
> [!INDICATION]
> Examiner l'expression temporelle à un instant où le terme exponentiel est devenu négligeable. La tension de position tend-elle vers une constante ?

> [!INDICATION]
> Prolonger la droite des grands temps jusqu'à l'axe des temps. Sa pente et son intersection donnent deux informations différentes.

#### Solution

On notera $\tau_s$ la constante de temps appelée $\tau_m$ dans **cet essai du servo seul**. La réponse peut s'écrire, avec $s=K_mK_cK_ru_0$ :

$$u_{\rm mes}(t)=s\big[t-\tau_s+\tau_s e^{-t/\tau_s}\big]$$

La tension de position tend vers une **rampe** : en boucle ouverte, la vitesse devient constante mais l'angle continue à augmenter. L'asymptote est la droite $u_{\rm as}(t)=s(t-\tau_s)$. En relevant deux points suffisamment éloignés sur sa partie droite on obtient $s$, puis :

$$\boxed{K_m=\frac{s}{K_cK_ru_0}}$$

En prolongeant l'asymptote jusqu'à la tension nulle, on lit directement **l'abscisse $\tau_s$**. Équivalent : pour une droite de pente $s$ et d'ordonnée à l'origine $b_0$, $\tau_s=-b_0/s$.

Les données sont $K_c=1{,}05\,\mathrm{V\,rad^{-1}}$, $K_r=1/120$ et $u_0=3\,\mathrm V$. Le gain admis ensuite, $K_m=256\,\mathrm{rad\,s^{-1}\,V^{-1}}$, correspondrait à $s=6{,}72\,\mathrm{V\,s^{-1}}$. C'est un contrôle par une valeur fournie, **pas un relevé** sur la figure 17 : la courbe et son décalage ne figurent pas dans le texte extrait.

> [!PIEGE]
> $0{,}030\,\mathrm s$ est donné plus loin pour la **direction assemblée**, dont l'inertie est $J_{\rm eq}$. On ne peut pas attribuer cette valeur au servo déconnecté pour remplacer la lecture manquante.

### Q20
> [!INDICATION]
> Inverser d'abord la relation donnant le gain moteur. La constante de temps identifie-t-elle déjà l'inertie seule ?

#### Solution

Le moteur est modélisé en vitesse par un premier ordre de gain $1/k_e$. L'inversion donne :

$$\boxed{k_e=\frac{1}{256}\,\mathrm{V\,s\,rad^{-1}}\simeq3{,}91\times10^{-3}\,\mathrm{V\,s\,rad^{-1}}}$$

La formule d'identification imposée, $\tau_s=RJ_m/k_e^2$, donne **un produit** :

$$\boxed{RJ_m=\tau_s k_e^2=\frac{\tau_s}{K_m^2}}$$

Si $\tau_s$ est lue en secondes, la valeur de $RJ_m$ en $\Omega\,\mathrm{kg\,m^2}$ est $1{,}53\times10^{-5}$ fois ce nombre. Il manque cette abscisse pour aller plus loin numériquement. Même avec un tracé complet de la figure 17, il faudrait encore un autre essai pour séparer $R$ et $J_m$.

### Q21
> [!INDICATION]
> Le blocage du rotor annule un terme de tension dans le modèle électrique. Il n'annule pas le courant, puisque le moteur reste alimenté.

#### Solution

La force contre-électromotrice $e=k_e\omega_m$ est nulle parce que la vitesse du rotor est nulle. L'équation d'induit devient $L\,\mathrm di/\mathrm dt+Ri=u_m$. À courant initial nul, la transformation de Laplace donne :

$$\boxed{\frac{I(p)}{U_m(p)}=\frac{1/R}{1+\tau_e p}\,,\qquad \tau_e=\frac{L}{R}}$$

C'est un premier ordre de **gain statique $1/R$**. L'unité de ce gain est l'ampère par volt et celle de $L/R$ est la seconde. Le blocage dispense de modéliser le couple de réaction du dispositif qui immobilise le rotor pour exploiter cette mesure électrique.

### Q22
> [!INDICATION]
> Sur une réponse indicielle du premier ordre, une lecture verticale et une lecture horizontale suffisent. Regarder l'unité de l'axe horizontal avant de calculer l'inductance.

#### Solution

La réponse au créneau de tension pris à son front montant, rotor bloqué, est :

$$i(t)=\frac{u_0}{R}\left(1-e^{-t/\tau_e}\right)$$

**Lecture verticale :** le palier vaut $i_\infty=u_0/R$, d'où $R=3\,\mathrm V/i_\infty$. **Lecture horizontale :** à $63{,}2\ \%$ de ce palier, le temps écoulé vaut $\tau_e$. On peut aussi utiliser l'intersection de la tangente à l'origine avec l'asymptote horizontale. On calcule ensuite :

$$\boxed{L=R\tau_e}$$

Le temps de la figure 18 est en millisecondes : on multiplie sa valeur lue par $10^{-3}$ pour obtenir les secondes. Enfin, on reprend le produit de Q20 et on le divise par la résistance :

$$\boxed{J_m=\frac{\tau_s}{RK_m^2}}$$

Sans courbe sur les axes de la figure 18, aucune graduation particulière ne s'impose pour $i_\infty$ ni pour $\tau_e$. On ne peut donc pas donner les valeurs expérimentales en ohms et en henrys, ni l'inertie en $\mathrm{kg\,m^2}$.

**III.A.3 — Modèle global et performances de la commande sans correction**

L'identification est maintenant remplacée par les valeurs données pour l'ensemble. Le critère de précision porte sur un **angle**, alors que le comparateur de la figure 12 soustrait deux **tensions**.

### Q23
> [!INDICATION]
> Imposer mentalement que la roue soit exactement à l'angle demandé. Remonter des deux côtés du comparateur pour calculer les deux tensions correspondantes.

#### Solution

La consigne du bras est $\alpha_{1c}=\alpha_c/\lambda$ ; l'angle réel du bras est $\alpha_1=\alpha/\lambda$. Les tensions entrantes au comparateur sont donc respectivement $K_a\alpha_c/\lambda$ et $K_c\alpha/\lambda$. À angles de roue égaux, elles ne sont égales pour toute consigne constante que si :

$$\boxed{K_a=K_c=1{,}05\,\mathrm{V\,rad^{-1}}}$$

Ce réglage **étalonne** la consigne sur la mesure. Un comparateur à écart de tension nul, mais mal étalonné, ne garantirait pas que la roue a atteint le bon angle.

### Q24
> [!INDICATION]
> Boucler d'abord du sommateur à l'angle du bras. Ne pas inclure la transmission jusqu'à la roue dans le chemin de retour du potentiomètre.

> [!INDICATION]
> Pour lire pulsation propre et amortissement, mettre le dénominateur sous la forme dont le terme constant est 1.

#### Solution

La chaîne entre la sortie du sommateur et la position du bras, pour $C=1$, est :

$$B(p)=\frac{K_rK_m}{p(1+\tau_m p)}$$

Le retour est $K_c$. La chaîne bouclée entre $U_c$ et $A_1$ est donc $B/(1+K_cB)$. À l'extérieur de cette boucle, la conversion de consigne apporte $K_a/\lambda$ et le passage du bras à la roue apporte $\lambda$. Ainsi :

$$H(p)=\frac{K_aK_rK_m}{\tau_m p^2+p+K_cK_rK_m}$$

Posons $g=K_cK_rK_m=2{,}24\,\mathrm{s^{-1}}$. En divisant par $g$, on identifie le gain statique, le coefficient de $p$ et celui de $p^2$ d'un **deuxième ordre sans zéro** :

$$\begin{aligned}
H_0&=\frac{K_a}{K_c}=1,\\
\frac{2\xi}{\omega_0}&=\frac1g,\\
\frac{1}{\omega_0^2}&=\frac{\tau_m}{g}.
\end{aligned}$$

Avec $\tau_m=0{,}030\,\mathrm s$ :

$$\boxed{\omega_0=\sqrt{g/\tau_m}\simeq8{,}64\,\mathrm{rad\,s^{-1}}}$$

$$\boxed{\xi=\frac1{2\sqrt{g\tau_m}}\simeq1{,}93}$$

En unités SI, on obtient $H(p)\simeq1/(1+0{,}446p+0{,}0134p^2)$. L'intégrateur est celui du passage vitesse-position ; l'autre ordre vient de la dynamique du moteur.

### Q25
> [!INDICATION]
> Lire séparément le gain à pulsation nulle et la nature des pôles. Quel critère du tableau 2 n'est pas encore évalué par ces deux lectures ?

#### Solution

Le système a deux pôles à partie réelle négative. Pour un échelon d'amplitude $\alpha_0$, la valeur finale est $H_0\alpha_0=\alpha_0$. La commande est donc **précise en régime permanent** dans le modèle hors sol.

L'amortissement est supérieur à 1. Pour ce deuxième ordre à numérateur constant, les deux pôles sont réels négatifs et la réponse à un échelon positif est monotone : **pas de dépassement**. Cela répond au niveau du tableau 2, plus exigeant que la seule convergence. En revanche, un système très amorti peut prendre beaucoup de temps pour atteindre son palier : il reste à vérifier la rapidité.

### Q26
> [!INDICATION]
> Pour un échelon de $\pi/4$, tracer mentalement la limite inférieure de la bande à $5\ \%$. Comparer l'instant de franchissement à la durée exigée, et non à la fin de l'enregistrement.

> [!INDICATION]
> Si la lecture graphique manque pour la courbe théorique, utiliser les deux pôles de Q24 pour retrouver la réponse temporelle.

#### Solution

La réponse théorique est monotone. Son temps de réponse à $5\ \%$ est donc l'instant où elle atteint pour la première fois $0{,}95\,\pi/4\simeq0{,}746\,\mathrm{rad}$. Notons $-\mu$ et $-\nu$ les racines de $\tau_m p^2+p+g$, avec $0<\mu<\nu$. Numériquement, $\mu\simeq2{,}41\,\mathrm{s^{-1}}$ et $\nu\simeq30{,}9\,\mathrm{s^{-1}}$. L'erreur indicielle normalisée s'écrit :

$$1-\frac{\alpha(t)}{\alpha_0}=\frac{\nu e^{-\mu t}-\mu e^{-\nu t}}{\nu-\mu}$$

En l'égalant à $0{,}05$, on trouve **$t_{r5\%}\simeq1{,}27\,\mathrm s$**. Il est donc inutile de discuter une incertitude de lecture de quelques centièmes de seconde pour le modèle : il est nettement trop lent.

Pour confronter ce résultat à l'essai hors sol, on compare **le palier, la monotonie et l'échelle des temps** des deux réponses. La suite du sujet retient le modèle pour la synthèse et traite le défaut de rapidité de la commande réelle comme de la commande simulée. C'est une validation d'usage, pas une affirmation d'égalité des deux courbes. Les tracés de la figure 19 n'étant pas restitués, un temps de réponse expérimental ou une valeur d'écart modèle-essai ne peuvent pas être annoncés comme lus.

## Partie IV — Amélioration des performances – choix d'une correction de la commande

**IV.A — Amélioration et correction du modèle de l'asservissement en position des roues**

On repart de la figure 20, à retour unitaire, avec **ses propres valeurs** $K=2{,}2\,\mathrm{rad\,V^{-1}\,s^{-1}}$ et $\tau=0{,}015\,\mathrm s$. Le premier réglage se fait toujours sur un modèle hors sol.

### Q27
> [!INDICATION]
> Fermer la boucle pour un gain quelconque. Examiner ce qui arrive au pôle lent lorsqu'on augmente le gain, jusqu'à la limite entre pôles réels et pôles complexes.

#### Solution

La FTBO est $KK_p/[p(1+\tau p)]$. Pour le retour unitaire négatif :

$$H(p)=\frac{KK_p}{\tau p^2+p+KK_p}$$

La précision statique reste inchangée car le gain en boucle fermée vaut 1 à $p=0$. Le discriminant du dénominateur est $1-4\tau KK_p$. Pour $K_p>0$ et un discriminant positif, le pôle lent se déplace vers la gauche quand on augmente $K_p$ : la lenteur diminue. Au-delà de la racine double, l'amortissement devient inférieur à 1 et un dépassement apparaît. Le choix le plus rapide compatible avec la contrainte est donc **le régime critique** :

$$\boxed{K_p=\frac{1}{4\tau K}\simeq7{,}58\,\mathrm{V\,rad^{-1}}}$$

> [!PIEGE]
> Le réglage classique de rapidité à $5\ \%$ qui tolère un petit dépassement n'est pas admissible ici. Le tableau 2 demande **aucun** dépassement.

### Q28
> [!INDICATION]
> Avec une racine double, le dénominateur est un carré parfait. On peut ainsi contrôler les trois lectures demandées sur la figure 21 par un calcul indépendant.

#### Solution

En substituant le gain critique, on obtient $H(p)=1/(1+2\tau p)^2$. Sa réponse à l'échelon d'amplitude $\alpha_0=\pi/4$ est :

$$\alpha(t)=\alpha_0\left[1-\left(1+\frac{t}{2\tau}\right)e^{-t/(2\tau)}\right]$$

Le terme retranché est positif et décroît de 1 à 0. La sortie est donc **monotone**, reste sous la consigne et atteint asymptotiquement $\pi/4$ : précision et non-dépassement sont assurés. Pour la rapidité, en posant $u=t/(2\tau)$, on résout $(1+u)e^{-u}=0{,}05$. La solution est $u\simeq4{,}74$, d'où :

$$\boxed{t_{r5\%}\simeq4{,}74\times2\tau\simeq0{,}142\,\mathrm s}$$

La limite de $0{,}4\,\mathrm s$ est respectée avec une marge sensible. Les **trois critères sont satisfaits pour la réponse théorique**. On ne peut pas encore conclure pour un braquage lorsque les pneus supportent le poids de la voiture.

**IV.B — Performances dans le domaine réel et amélioration de la correction**

### Q29
> [!INDICATION]
> Comparer les valeurs finales plutôt que les seules pentes au démarrage. De quel couple supplémentaire le moteur a-t-il besoin quand la voiture est posée sur le sol ?

#### Solution

Hors sol, le servomoteur déplace un mécanisme peu chargé ; le modèle prévoit que la roue finit à la consigne. L'essai au sol introduit une résistance au pivotement des pneus sur la chaussée, particulièrement sensible à l'arrêt. Les frottements secs et la déformation des pneus peuvent ainsi expliquer que l'angle se stabilise **en deçà de l'angle demandé**.

En effet, dans la représentation proportionnelle, $u_m=K_p(\alpha_c-\alpha)$. Pour entretenir au repos un couple moteur qui équilibre un couple résistant, il faut du courant, donc une tension non nulle. Si $K_p$ est fini, il faut alors **un écart permanent non nul**. Le contact au sol dégrade donc la précision par rapport au comportement hors sol ; l'écart exact entre les paliers de la figure 22 n'est pas accessible dans l'extrait.

> [!METHODE]
> Distinguer le suivi de consigne et le rejet de perturbation. L'intégrateur cinématique qui transforme une vitesse en position aide à suivre un échelon à vide ; il n'intègre pas l'erreur de position pour fournir le couple de maintien en charge.

### Q30
> [!INDICATION]
> Compter les intégrateurs déjà présents dans la FTBO. Puis comparer les phases des deux corrections là où le module de leur FTBO respective vaut 1.

> [!INDICATION]
> Pour le PI, isoler l'effet du zéro du correcteur et celui du pôle du moteur. Leurs pulsations caractéristiques sont-elles dans le même ordre ?

#### Solution

Avec le correcteur $K_p/p$, la position apporte un intégrateur et le correcteur en ajoute un second :

$$L_I(p)=\frac{KK_p}{p^2(1+\tau p)}$$

Les deux intégrateurs donnent déjà $-180^\circ$. Le pôle en $-1/\tau$ ajoute encore du retard. Au passage à $0\,\mathrm{dB}$, la phase est strictement inférieure à $-180^\circ$ : **la marge de phase est négative**, l'intégrateur seul ne convient pas.

Pour le correcteur $K_p(1+1/(T_ip))$, on a :

$$L_{PI}(p)=\frac{KK_p(1+T_ip)}{T_ip^2(1+\tau p)}$$

Il y a toujours deux intégrateurs en basse fréquence, mais aussi un zéro de pulsation $1/T_i$. À la coupure $\omega_c$, le décalage de phase par rapport à $-180^\circ$ est :

$$M_\varphi=\arctan(T_i\omega_c)-\arctan(\tau\omega_c)$$

Il est positif puisque $T_i>\tau$ : le zéro agit avant le pôle du moteur. Le gain décroît avec la pulsation, avec un seul passage à $0\,\mathrm{dB}$. **Le PI est le choix stable** dans cette comparaison. Son action intégrale peut conserver la commande nécessaire à l'équilibre d'un couple constant même après disparition de l'erreur, tant que l'actionneur peut fournir cette commande.

## Partie V — Conclusion et synthèse

L'essai de Q31 porte sur une direction qui braque **voiture à l'arrêt**. Celui de Q32–Q33 porte sur un véhicule **qui recule pendant les transitoires**. Réussir le premier test ne rend pas le second superflu.

### Q31
> [!INDICATION]
> Placer un trait à la valeur demandée et deux traits pour la bande à $5\ \%$. Le critère « aucun dépassement » se lit-il par rapport au trait central ou à la limite supérieure de la bande ?

#### Solution

La consigne est un échelon de $\pi/4$. Pour une réponse précise, le trait central et les deux limites sont, en radians :

$$\begin{aligned}
\alpha_0&\simeq0{,}785,\\
0{,}95\alpha_0&\simeq0{,}746,\\
1{,}05\alpha_0&\simeq0{,}825.
\end{aligned}$$

1. **Précision :** vérifier que le palier mesuré rejoint le trait central. Le PI stable est conçu pour annuler l'erreur statique malgré un couple résistant constant.
2. **Stabilité et dépassement :** la réponse doit converger ; le tableau impose de plus qu'elle ne franchisse pas le trait central vers le haut. Un faible dépassement, même intérieur à la bande à $5\ \%$, contreviendrait au tableau.
3. **Rapidité :** relever l'instant à partir duquel la réponse reste dans la bande à $5\ \%$ de son palier. Il faut un temps écoulé d'au plus $0{,}4\,\mathrm s$. Pour une réponse précise et monotone, c'est simplement le temps de passage à $0{,}746\,\mathrm{rad}$.

Le bilan annoncé en fin de partie IV est celui d'une correction répondant au besoin. **Le bilan expérimental de ces trois tests demande cependant le tracé de la figure 24** : les axes seuls ne donnent ni le palier mesuré, ni le maximum, ni l'instant d'entrée dans la bande. Il serait notamment incorrect de reprendre les $0{,}142\,\mathrm s$ de Q28, qui concernent une autre correction et un modèle hors sol.

### Q32
> [!INDICATION]
> Examiner ce que fait le véhicule pendant que l'angle réel passe d'un palier à l'autre. Même une commande précise en régime permanent a-t-elle, pendant cet intervalle, la bonne courbure ?

#### Solution

Le calcul géométrique suppose que lorsque $F$ passe en $O$, la courbure passe instantanément de 0 à celle du premier cercle. Il suppose également que son signe s'inverse instantanément en $P$. Or le servomoteur et la transmission ont une **dynamique de réponse**. Lors du contre-braquage, en particulier, l'angle réel doit quitter un palier, passer par zéro et atteindre l'autre palier : la courbure passe progressivement d'une valeur à l'autre.

Même à vitesse de recul parfaitement constante, une **distance non nulle** est parcourue pendant ces transitions. À une même abscisse curviligne, le véhicule n'a donc plus exactement le cap théorique. L'erreur de cap modifie ensuite la direction du déplacement, d'où un écart de position de $F$. Atteindre enfin le bon angle donne la bonne courbure pour la suite, mais n'efface pas le déplacement déjà réalisé. Les frottements ou un écart de vitesse peuvent ajouter un écart, sans être nécessaires pour expliquer le phénomène.

> [!METHODE]
> Repérer la grandeur effectivement asservie. Ici la boucle ramène l'angle du bras à sa consigne ; elle ne ramène pas directement $F$ sur un arc dont il se serait écarté. L'essai ne fait intervenir aucun capteur de proximité pour ce recalage.

### Q33
> [!INDICATION]
> Distinguer « arriver dans la place » et « satisfaire tous les jeux ». À l'échelle du modèle, quelles distances faudrait-il comparer aux jeux mesurés ?

> [!INDICATION]
> Si une insertion unique ne peut pas être garantie, distinguer une amélioration de l'algorithme et une modification de la manœuvre autorisée.

#### Solution

**a) Possibilité d'une insertion en une fois.** Le texte atteste la réussite de l'insertion de la voiture RC. C'est une indication de faisabilité, mais il faut encore superposer **la carrosserie réelle** aux limites de la place et aux obstacles sur toute la trajectoire. À similitude géométrique exacte au dixième, les conditions finales incluent :

$$\begin{aligned}
L_{a,\rm RC}&\geq0{,}20\,\mathrm m/10=20\,\mathrm{mm},\\
d_{r,\rm RC}&\geq0{,}15\,\mathrm m/10=15\,\mathrm{mm}.
\end{aligned}$$

Le véhicule doit en outre être entièrement contenu dans la place. Si le cap final n'est pas tout à fait parallèle au trottoir, ce sont les **points les plus proches** des obstacles qu'il faut considérer. Il ne suffit pas de convertir l'écart entre les deux positions finales de $F$. Le tracé extrait ne donne pas ces mesures. **Une insertion conforme en une fois est envisageable s'il reste de la marge ; l'essai ne la garantit pas sur un véhicule réel**, en particulier dans une place proche des dimensions minimales.

**b) Possibilité de stationner malgré un écart.** On peut d'abord chercher à préserver l'insertion unique : exploiter les ultrasons durant le recul, estimer les jeux réels et recalculer le déclenchement du contre-braquage en tenant compte du temps de réponse. Si le passage ne peut plus être achevé avec les marges de sécurité, on avertit le conducteur pour qu'il arrête le déplacement. Une avance de recentrage ou un dégagement suivi d'une seconde marche arrière peut alors finir le stationnement. **Ne pas réussir l'insertion en une fois ne signifie pas que la place est inutilisable.**

## Bilan

Trois pratiques se transposent à d'autres problèmes de S2I :

- **Définir le bon point et le bon repère.** La portée du capteur n'est pas la largeur libre, le rayon de la roue avant n'est pas celui du centre du train arrière, et la trajectoire d'un point n'est pas l'enveloppe balayée par une carrosserie.
- **Ramener les grandeurs au même axe ou au même comparateur.** Les rapports cinématiques interviennent au carré dans l'inertie équivalente ; les gains d'adaptation doivent faire correspondre une égalité de tensions à une égalité d'angles.
- **Associer chaque validation à son essai.** Le gain critique valide une réponse théorique sans dépassement. Le sol introduit un couple qui justifie l'intégration de l'erreur. La validation finale du créneau demande encore des mesures de distance : ni un palier précis ni une marge de phase positive ne prouvent l'absence de collision.
