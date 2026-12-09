# Mines-Ponts MP — Sciences industrielles 2021 · Corrigé guidé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

**Rédaction** · GPT-6.2 Astra Max · vitesse non renseignée

## Présentation du sujet

Une mesure de résistance à l'avancement d'une maquette n'est exploitable que si le chariot tient sa vitesse assez longtemps. Deux questions physiques se posent avant même de régler l'asservissement : reste-t-il assez de rail pour accélérer et freiner ? Les roues peuvent-elles transmettre l'effort correspondant sans glisser ? L'étude du batteur à houle pose ensuite un autre problème : remonter de la puissance dissipée dans l'eau à la puissance électrique qu'il faut installer.

| Questions | Étude | Outils principaux |
|---|---|---|
| Q1 à Q9 | Course utile, adhérence, levage à l'arrêt | Aire sous une courbe de vitesse, dynamique plane, loi de Coulomb, gains cinématiques |
| Q10 à Q17 | Vitesse en présence d'une perturbation, puis réglage du PI | Schéma-blocs, superposition, valeur finale, marge de phase, réponse du second ordre |
| Q18 à Q26 | Mouvement alternatif du volet et choix hydraulique | Fermeture géométrique, linéarisation, champ des vitesses, intégration d'une puissance, rendements |

**Organisation des 3 h.** On peut consacrer environ une heure à chaque étude, en réservant quelques minutes de vérification sur la dernière. Le choix du point de moment en Q4 et l'identification du système corrigé en Q14–Q15 méritent du temps. En revanche, il ne faut pas laisser une difficulté de dynamique empêcher de traiter Q7 : les coefficients d'adhérence nécessaires sont redonnés. De même, la puissance de l'eau est fournie avant Q24 ; les trois dernières questions restent accessibles indépendamment de l'intégration de Q21.

Certaines figures, les feuilles à compléter et le diagramme des exigences ne sont pas lisibles dans le texte transmis. Lorsqu'une lecture manque, le corrigé indique la construction à effectuer ; lorsqu'un modèle permet de remplacer la lecture par un calcul, les deux démarches sont distinguées.

## 2 — Étude de l'exigence 1.1.1 : « Durée de l'essai »

**2.1 — Détermination de l'accélération minimale.** La contrainte porte sur une distance et une durée à vitesse constante. Le lien entre les deux est l'aire sous la courbe de vitesse.

### Q1
> [!INDICATION]
> Retirer de la course utile la distance effectivement consacrée à l'acquisition.

> [!INDICATION]
> Le reste se partage entre deux triangles identiques dans le diagramme vitesse-temps. Chercher d'abord leur base, puis la pente du premier.

#### Solution

La course utile est $X_f-X_0=120\ \mathrm m$, et non la longueur totale du bassin. Pendant l'acquisition, le chariot parcourt $V_m t_{\rm acq}=80\ \mathrm m$. Il reste donc $20\ \mathrm m$ pour démarrer et autant pour freiner.

Soit $T_1$ le temps de passage de 0 à $V_m$. Les accélérations ayant la même valeur absolue au départ et au freinage, les deux rampes durent chacune $T_1$. Ainsi

$$X_f-X_0=V_m t_{\rm acq}+2\left(\frac12 T_1V_m\right).$$

On obtient

$$\boxed{T_1=\frac{X_f-X_0}{V_m}-t_{\rm acq}=5\ \mathrm s.}$$

La pente de la rampe est alors

$$\boxed{a=\frac{V_m}{T_1}=\frac{V_m^2}{X_f-X_0-V_m t_{\rm acq}}=1{,}6\ \mathrm{m\,s^{-2}}.}$$

C'est bien un minimum si l'acquisition doit durer **au moins** dix secondes : diminuer $a$ allongerait les rampes, donc consommerait de la distance au détriment du palier.

**2.2 — Détermination du facteur de frottement minimal.** On travaille sur le demi-chariot simplifié, avec deux roues motrices. On déterminera séparément l'effort tangentiel, qui accélère le chariot, et l'effort normal, qui conditionne l'adhérence disponible.

### Q2
> [!INDICATION]
> Choisir le centre d'inertie de la roue pour écrire son moment dynamique. Distinguer ensuite ce que transmet le pivot de ce que transmet le réducteur.

> [!INDICATION]
> Pour chaque action, préciser où son moment est connu : le contact avec le rail n'est pas situé au centre de la roue.

#### Solution

Notons $O_1$ le centre d'inertie de la roue avant et $I_1$ le point où elle touche le rail. La plateforme est en translation par rapport au sol ; la vitesse angulaire de la roue dans le référentiel du sol est donc aussi $\omega_R\vec z_0$. En dynamique plane, le moment dynamique au centre d'inertie est le produit de l'inertie axiale par l'accélération angulaire. Avec la convention de roulement $\omega_R=-V_3/R$, il vient

$$\boxed{\vec\delta_{O_1,1/0}=J_R\dot\omega_R\,\vec z_0=-J_R\frac{a}{R}\vec z_0.}$$

Voici les torseurs, notés par un couple (résultante ; moment au point de réduction).

| Origine de l'action | Point | Torseur réduit en ce point |
|---|---|---|
| Terre | $O_1$ | $(-m_Rg\vec y_0\,;\,\vec 0)$ |
| Plateforme, guidage en pivot | $O_1$ | $(X_{31}\vec x_0+Y_{31}\vec y_0\,;\,\vec 0)$ |
| Rail | $I_1$ | $(X_{01}\vec x_0+Y_{01}\vec y_0\,;\,\vec 0)$ |
| Réducteur, entraînement | $O_1$ | $(\vec 0\,;\,C_R\vec z_0)$ |

Le pivot parfait ne transmet pas de moment suivant son axe. Cela n'empêche nullement la roue de recevoir un couple : celui-ci vient de la motorisation, pas de la liaison pivot.

### Q3
> [!INDICATION]
> Le moment au centre annule ceux du poids et de la réaction du pivot. Quel est le bras de levier de l'effort tangentiel ?

> [!INDICATION]
> Utiliser ensuite l'équation énergétique donnée dans le sujet pour éliminer le couple de sortie du réducteur.

#### Solution

Le moment du contact au centre s'obtient par $\overrightarrow{O_1I_1}\wedge\vec R_{0\to1}$. Le vecteur de transport vaut $-R\vec y_0$ : la normale n'a pas de moment, mais une composante $X_{01}$ positive donne un moment **positif** suivant $\vec z_0$. Le théorème du moment dynamique conduit à

$$C_R+R X_{01}=-J_R\frac aR.$$

D'autre part, l'équation énergétique de l'ensemble donne $C_R=-RM_{\rm eq}a/2$. En reportant cette valeur,

$$X_{01}=\left(\frac{M_{\rm eq}}2-\frac{J_R}{R^2}\right)a.$$

Or $M_{\rm eq}$ contient à la fois la masse en translation $m_3+2m_R$ et le terme $2J_R/R^2$ dû à la rotation des roues. Ce dernier se simplifie dans l'expression cherchée :

$$\boxed{X_{01}=\left(\frac{m_3}{2}+m_R\right)a.}$$

Le couple, le rayon et l'accélération angulaire sont identiques à l'arrière, donc **$X_{02}=X_{01}$**. Vérification indépendante : la somme des deux efforts tangentiels est bien $(m_3+2m_R)a$, résultante nécessaire à l'accélération de toute la masse.

### Q4
> [!INDICATION]
> Pour obtenir une normale sans avoir à connaître l'autre, écrire une équation de moment au contact opposé.

> [!INDICATION]
> Transporter les moments dynamiques en partant des centres d'inertie. Pour la translation de chaque centre, c'est sa **hauteur au-dessus du rail** qui intervient.

#### Solution

On isole $\Sigma$, formé de la plateforme, des deux roues et des motorisations. Les interactions entre ces éléments sont internes. À l'extérieur restent les deux contacts roue-rail et les poids. Choisissons, à l'instant étudié, le point fixe du rail qui coïncide avec le contact arrière $I_2$. Autour de ce point, l'action arrière n'a pas de moment ; les deux efforts tangentiels ont également un moment nul car leur droite d'action est le rail.

Il faut calculer le moment dynamique au **même point**. Pour chaque solide de centre $G$, le terme de transport est $\overrightarrow{I_2G}\wedge m a\vec x_0$. Sa composante suivant $\vec z_0$ est négative et vaut l'opposé de la masse multipliée par $a$ et par la hauteur du centre.

- Pour la plateforme, cette hauteur est $R+h_G$, où $h_G=1\ \mathrm m$ est mesuré depuis les centres des roues.
- Pour chacune des deux roues, elle vaut $R$. À la contribution de transport s'ajoute le moment dynamique propre $-J_Ra/R$.

Au total,

$$\boxed{\delta_{I_2,\Sigma/0,z}=-a\left[m_3(R+h_G)+2m_R R+\frac{2J_R}{R}\right].}$$

Côté actions mécaniques, le bras de levier de $Y_{01}$ est l'entraxe $2\ell$ ; ceux du poids de la plateforme et du poids de la roue avant sont respectivement $\ell$ et $2\ell$. Le poids de la roue arrière passe par $I_2$. Le théorème du moment dynamique sur $\vec z_0$ donne donc

$$2\ell Y_{01}-\ell(m_3+2m_R)g=\delta_{I_2,\Sigma/0,z}.$$

Cette équation détermine directement $Y_{01}$. **À poids total inchangé, la normale avant diminue quand l'accélération augmente.**

> [!PIEGE]
> Le plateau ne tourne pas, mais son moment dynamique en $I_2$ n'est pas nul. C'est son moment dynamique **en son centre d'inertie** qui est nul.

### Q5
> [!INDICATION]
> Une fois la normale avant connue, chercher une équation de résultante plutôt que recommencer un calcul de moment.

#### Solution

On garde l'isolement de tout le demi-chariot. L'inventaire extérieur comprend les poids de la plateforme et des roues, ainsi que les actions du rail aux deux contacts. La résultante dynamique verticale est nulle car tous les centres d'inertie accélèrent horizontalement. Le théorème de la résultante dynamique, projeté sur $\vec y_0$, donne

$$Y_{01}+Y_{02}-(m_3+2m_R)g=0.$$

Il suffit d'y reporter le résultat de Q4 pour déterminer la normale arrière. Aucun isolement des motoréducteurs n'est nécessaire.

### Q6
> [!INDICATION]
> En roulement sans glissement, la loi de Coulomb est une inégalité. Dans quel cas détermine-t-elle la plus petite valeur admissible du coefficient ?

#### Solution

Pour chaque roue $i$, le contact est maintenu si $Y_{0i}>0$. La force tangentielle peut alors prendre toute valeur telle que $|X_{0i}|\le f_iY_{0i}$. Le plus petit $f_i$ compatible avec les efforts calculés est donc

$$\boxed{f_{i,\min}=\frac{|X_{0i}|}{Y_{0i}}.}$$

La masse totale est $6\,400\ \mathrm{kg}$ et chaque effort tangentiel vaut $5\,120\ \mathrm N$. À l'arrêt, la normale serait de $32\,000\ \mathrm N$ par roue. En accélération, la Q4 donne une diminution de $3\,104\ \mathrm N$ à l'avant ; la Q5 impose la même augmentation à l'arrière. On obtient

$$f_{1,\min}=\frac{5\,120}{28\,896}\simeq0{,}177,$$

$$f_{2,\min}=\frac{5\,120}{35\,104}\simeq0{,}146.$$

L'avant est donc plus proche du glissement, **non parce qu'il transmet plus de traction, mais parce qu'il appuie moins sur le rail**.

### Q7
> [!INDICATION]
> Distinguer deux opérations : passer du modèle à deux roues au bogie réel, puis prendre une marge pour les incertitudes de modélisation.

#### Solution

Une roue libre reprend environ la moitié de la charge normale supportée par une roue motrice dans le modèle simplifié. Elle ne reprend pas la moitié de son effort de traction. Le rapport effort tangentiel/effort normal de la roue motrice est donc multiplié par deux. Pour un matériau commun à toutes les roues, il faut partir du plus grand des deux rapports de Q6. Le coefficient de sécurité $s=2$ s'applique en dernier :

$$\boxed{f_{\rm requis}=s\times2\times0{,}177=0{,}708.}$$

L'acier sec sur acier donne seulement 0,2 et le PVC sur acier 0,5. Le Téflon est encore moins adhérent. **Le caoutchouc est le seul choix proposé dont même la valeur basse, 1 sur rail sec, satisfait la condition.** Le modèle valide ainsi la transmission de l'accélération imposée par la durée d'essai.

**2.3 — Étude du système de levage.** Le choix du caoutchouc résout le problème d'adhérence mais pose celui du méplat à l'arrêt. La levée du chariot décharge les bandages entre les essais.

### Q8
> [!INDICATION]
> Suivre le mouvement depuis l'arbre moteur. Pour un tour de vis, de combien de dents la roue avance-t-elle ?

> [!INDICATION]
> Seul le dernier bloc transforme une rotation en translation. Employer son rayon primitif.

#### Solution

Les noms et gains des blocs s'obtiennent sans le dessin du cahier réponses :

| Bloc | Relation cinématique en module |
|---|---|
| Roue et vis sans fin | $\lvert\omega_{\rm roue}\rvert=(n_{\rm vis}/Z_{\rm roue})\lvert\omega_{mL}\rvert$ |
| Réducteur de levage | $\lvert\omega_{\rm pignon}\rvert=\lvert k_L\rvert\,\lvert\omega_{\rm roue}\rvert$ |
| Pignon-crémaillère | $V_T=(d_{\rm pignon}/2)\lvert\omega_{\rm pignon}\rvert$ |

La tige et la crémaillère sont solidaires : il n'y a aucun gain supplémentaire entre les deux. D'où

$$V_T=\frac{d_{\rm pignon}}{2}|k_L|\frac{n_{\rm vis}}{Z_{\rm roue}}|\omega_{mL}|.$$

Le moteur tourne à $200\ \mathrm{rad\,s^{-1}}$. Avec deux filets et cinquante dents, la roue tourne à $8\ \mathrm{rad\,s^{-1}}$. Le rayon primitif est de $0{,}01\ \mathrm m$, ce qui donne

$$\boxed{V_T=0{,}080\,|k_L|\ \mathrm{m\,s^{-1}}.}$$

La fraction numérique du second réducteur est détériorée dans le texte transmis ; la vitesse finale reste proportionnelle à ce rapport.

> [!PIEGE]
> Le diamètre donné n'est pas le bras de levier. Par ailleurs, les vitesses étant déjà en radians par seconde, il ne faut pas introduire un facteur $2\pi$.

### Q9
> [!INDICATION]
> La course est une distance de translation, pas un angle à reconvertir au niveau du moteur.

#### Solution

À la vitesse de sortie calculée en Q8, la manœuvre dure

$$T_V=\frac{C_T}{V_T}.$$

En substituant les gains, on obtient

$$\boxed{T_V=\frac{2C_T Z_{\rm roue}}{d_{\rm pignon}|k_L|n_{\rm vis}|\omega_{mL}|}=\frac{0{,}125}{|k_L|}\ \mathrm s.}$$

Une manière pratique d'achever l'application est de lire le dénominateur $N$ si le rapport vaut $1/N$ : il suffit alors de diviser $N$ par huit pour obtenir le nombre de secondes. **La comparaison pertinente est $T_V\le T_{\rm admissible}$ pour l'exigence 3.3.2.** Ni le rapport numérique complet ni le temps admissible ne sont disponibles ici ; la conformité ne se déduit pas de la seule course de $1\ \mathrm{cm}$.

## 3 — Étude de l'exigence 1.2 : « Garantir un déplacement du chariot à vitesse constante »

**3.1 — Modélisation de l'asservissement en vitesse.** Une boucle compare ici deux tensions, bien que la grandeur à commander soit une vitesse. Il faut d'abord vérifier l'étalonnage de la comparaison.

### Q10
> [!INDICATION]
> Le premier gain demandé va de la rotation à la translation, le second parcourt la même relation cinématique en sens inverse.

> [!INDICATION]
> Écrire les deux tensions aux entrées du comparateur, puis y imposer une même vitesse physique.

#### Solution

En valeur absolue, le roulement sans glissement d'une roue de rayon $R$ donne $V=R|\omega|$. Les sens de mesure étant choisis positifs en marche avant, il en résulte :

- pour la **roue motrice**, $\boxed{K_8=R=0{,}25\ \mathrm{m\,rad^{-1}}}$ ;
- pour la **roue libre**, $\boxed{K_9=1/r\simeq6{,}67\ \mathrm{rad\,m^{-1}}}$.

Si l'on conserve des rotations comptées suivant $\vec z_0$, une roue avançant suivant $\vec x_0$ tourne dans le sens négatif. Dans cette convention algébrique, les gains roue-rail et rail-roue sont respectivement $-R$ et $-1/r$ ; le signe de la mesure et celui de l'adaptation doivent alors être traités en cohérence.

La rotation de la roue libre est transmise à l'axe du capteur par le gain $K_{10}$, puis convertie en tension par $K_{11}$. La tension de mesure est donc $K_{11}K_{10}K_9 V$. La tension de consigne est $K_1V_c$. Pour que l'égalité des deux vitesses physiques donne exactement zéro volt d'écart, il faut

$$\boxed{K_1=K_{11}K_{10}K_9.}$$

L'unité est le volt par mètre par seconde, soit $\mathrm{V\,s\,m^{-1}}$. Cette condition est une condition d'étalonnage : elle ne prouve pas encore que la boucle atteindra $V=V_c$.

**3.2 — Influence de la perturbation sur la réponse.** La force de l'eau est modélisée comme une deuxième entrée. Elle ne passe pas par le même chemin que la consigne.

### Q11
> [!INDICATION]
> Écrire une seule équation pour la sortie en repérant le point de soustraction de la perturbation.

> [!INDICATION]
> Rassembler les termes contenant la sortie. Pour les deux échelons, distinguer le gain statique de chaque transfert et le signe de sa contribution.

#### Solution

Au comparateur principal, l'écart est $V_c-V$. Il traverse le correcteur $C$ et le gain $K_a$. À l'entrée du moteur on retranche l'image $K_c F_{\rm res}$ de la force résistante. Le moteur et le gain $K_b$ agissent sur l'ensemble du signal obtenu :

$$V=K_bH_m(p)\big[C K_a(V_c-V)-K_c F_{\rm res}\big].$$

Posons $D(p)=(1+T_e p)(1+T_m p)$, de sorte que $H_m=K_m/D$, et $K_{\rm BO}=C K_a K_b K_m$. Après multiplication par $D(p)$ et regroupement,

$$\big[D(p)+K_{\rm BO}\big]V=K_{\rm BO}V_c-K_cK_bK_m F_{\rm res}.$$

Par identification à $V=H_1V_c-H_2F_{\rm res}$ :

$$\boxed{H_1(p)=\frac{K_{\rm BO}}{D(p)+K_{\rm BO}},}$$

$$\boxed{H_2(p)=\frac{K_cK_bK_m}{D(p)+K_{\rm BO}}.}$$

Le dénominateur est commun parce que c'est la même boucle qui réagit aux deux excitations. Pour $C>0$, ses coefficients sont positifs et, étant du second degré, il est stable. Le théorème de la valeur finale appliqué aux entrées $V_0/p$ et $F_0/p$ donne alors

$$\boxed{v_1=\frac{K_{\rm BO}V_0}{1+K_{\rm BO}},}$$

$$\boxed{v_2=\frac{K_cK_bK_m F_0}{1+K_{\rm BO}}.}$$

Le signe moins est **déjà** dans la décomposition $v_\infty=v_1-v_2$.

### Q12
> [!INDICATION]
> Comparer directement les deux contributions permanentes plutôt que calculer séparément leurs valeurs numériques.

#### Solution

D'après Q11, le facteur $1/(1+K_{\rm BO})$ disparaît dans le rapport. En remplaçant ensuite $K_{\rm BO}$ par le produit des gains, les facteurs $K_b$ et $K_m$ disparaissent aussi. Il reste

$$\frac{|v_2|}{|v_1|}=\frac{K_c|F_0|}{C K_a|V_0|}.$$

La condition demandée est que ce rapport soit inférieur ou égal à $1/10$. Pour un gain positif, cela donne une **borne inférieure** :

$$\boxed{C\ge C_{\rm pert}=\frac{10K_c|F_0|}{K_a|V_0|}.}$$

L'image de la force vaut $0{,}1\times400=40$ dans l'unité de commande, tandis que $K_a V_0=8\,000$ dans la même unité. Le gain minimal est donc **$C_{\rm pert}=0{,}05$**.

> [!METHODE]
> Pour comparer deux entrées, les ramener au même sommateur. Les blocs situés en aval agissent de la même manière sur leurs contributions.

**3.3 — Choix d'un correcteur.** On néglige désormais la perturbation et on travaille sur le modèle linéaire de petites variations de vitesse.

### Q13
> [!INDICATION]
> Examiner le gain de boucle ouverte lorsque $p$ tend vers zéro. Un écart constant peut-il produire la commande nécessaire si cet écart est strictement nul ?

#### Solution

Le procédé possède deux pôles du premier ordre, mais pas d'intégrateur. Avec le correcteur proportionnel, le gain de la boucle ouverte à fréquence nulle reste fini : il vaut $C K_V$. En retour unitaire, le transfert de la consigne vers l'écart est $1/(1+C H(p))$, où $H$ est le procédé. Pour un échelon $V_0$ :

$$\boxed{\varepsilon_\infty=\frac{V_0}{1+C K_V}.}$$

Pour toute valeur finie positive de $C$ et tout échelon non nul, il subsiste un écart. **Le critère que le proportionnel ne peut satisfaire est celui d'une erreur statique nulle.** Si un cahier des charges demandait seulement un écart *borné* non nul, il faudrait au contraire comparer la formule à cette borne. L'extrait ne reproduit pas les libellés détaillés de l'annexe 4.

L'ajout d'une action intégrale répond précisément à cette limite : une commande permanente non nulle peut alors être maintenue avec un écart redevenu nul.

### Q14
> [!INDICATION]
> Simplifier le produit correcteur-procédé avant de calculer la phase. Un gain positif déplace le diagramme de gain, pas le diagramme de phase.

> [!INDICATION]
> Déterminer la plus grande pulsation à laquelle la phase reste admissible. À la limite du réglage, le module de boucle y vaut un.

#### Solution

Le PI est $C(p)=C(1+T_i p)/(T_i p)$. Le choix $T_i=T_m$ permet de simplifier le facteur $1+T_m p$ du procédé. Il reste en boucle ouverte

$$L(p)=\frac{C K_V}{T_m p(1+T_e p)}.$$

L'intégrateur apporte $-90^\circ$, le pôle électrique apporte $-\arctan(T_e\omega)$. Une marge minimale $\Phi$ signifie qu'au passage à 0 dB la phase ne doit pas descendre au-dessous de $-180^\circ+\Phi$. La pulsation limite vérifie donc

$$\omega_\varphi=\frac{\cot\Phi}{T_e}.$$

D'autre part, la condition $|L(j\omega_c)|=1$ s'écrit

$$C=\frac{T_m\omega_c}{K_V}\sqrt{1+(T_e\omega_c)^2}.$$

Une augmentation de $C$ augmente la pulsation de coupure et réduit donc la marge. On obtient la condition

$$\boxed{0<C\le C_\varphi=\frac{T_m}{K_V T_e}\frac{\cos\Phi}{\sin^2\Phi}.}$$

Le facteur $T_m/(K_V T_e)$ vaut **0,50**. Il manque la valeur imposée de $\Phi$ pour obtenir la borne chiffrée finale. En revanche on peut contrôler le réglage fourni plus loin : pour $C=0{,}25$, le module vaut un à $\omega_c\simeq0{,}91\ \mathrm{rad\,s^{-1}}$, ce qui donne une marge d'environ **$65{,}5^\circ$**.

> [!METHODE]
> Sur le Bode tracé pour $C=1$, partir de la phase limite, remonter à l'ordonnée de gain $G_1$ à cette même pulsation, puis imposer $G_1+20\log_{10} C_\varphi=0$. Le sens de l'inégalité se vérifie en imaginant une augmentation du gain.

### Q15
> [!INDICATION]
> Former la boucle fermée, puis diviser tout le dénominateur par son terme constant avant l'identification canonique.

#### Solution

La boucle est à retour unitaire négatif. La formule $L/(1+L)$ donne

$$\mathrm{FTBF}(p)=\frac{C K_V}{T_m T_e p^2+T_m p+C K_V}.$$

Sous forme normalisée :

$$\boxed{\mathrm{FTBF}(p)=\frac{1}{1+\dfrac{T_m}{C K_V}p+\dfrac{T_m T_e}{C K_V}p^2}.}$$

Dans la forme canonique du second ordre, le coefficient de $p^2$ est $1/\omega_0^2$ et celui de $p$ est $2\zeta/\omega_0$. On en tire

$$\boxed{\omega_0=\sqrt{\frac{C K_V}{T_m T_e}},}$$

$$\boxed{\zeta=\frac12\sqrt{\frac{T_m}{C K_V T_e}}.}$$

Le gain statique est **unitaire** : le dénominateur et le numérateur ont le même terme constant. Avec les constantes numériques et les temps exprimés en secondes, $\omega_0=\sqrt{8C}\ \mathrm{rad\,s^{-1}}$ et $\zeta=1/\sqrt{8C}$. Augmenter $C$ accroît donc la pulsation propre, mais diminue l'amortissement.

### Q16
> [!INDICATION]
> Le temps de réponse est le temps d'entrée **définitive** dans une bande. Se demander ce qui se passe lorsque le premier dépassement franchit juste le bord supérieur.

> [!INDICATION]
> L'abaque porte sur un temps réduit. Utiliser les deux paramètres de Q15 pour relier l'amortissement et le temps réel au gain.

#### Solution

Pour une réponse indicielle du second ordre, un fort amortissement ralentit la montée ; un amortissement trop faible peut faire sortir la réponse de la bande après une première entrée. Le réglage rapide à 5 % est situé près du coude où le premier dépassement atteint 5 %. On peut retrouver ce point sans lire la figure 10 : dans le régime sous-amorti, le premier dépassement relatif vaut

$$D_1=\exp\left(-\frac{\pi\zeta}{\sqrt{1-\zeta^2}}\right).$$

La condition $D_1=0{,}05$ donne

$$\zeta_5=\frac{\ln 20}{\sqrt{\pi^2+(\ln 20)^2}}\simeq0{,}69.$$

Dans l'utilisation de l'abaque, l'ordonnée $\omega_0t_{5\%}$ se divise par $\omega_0$ pour obtenir des secondes ; ici $1/\omega_0=2T_e\zeta$. La branche rapide où la première entrée est définitive se termine à $\zeta_5$. On se règle près de cette limite, sans passer sensiblement en dessous en amortissement.

D'après Q15,

$$C=\frac{T_m}{4K_V T_e\zeta^2}.$$

Le gain limite associé à $\zeta_5$ est d'environ $0{,}26$. **Le réglage pratique $C_{\rm rapid}\simeq0{,}25$** correspond à $\zeta=1/\sqrt2$, très proche de l'optimum et du côté où le premier dépassement reste dans la bande.

> [!PIEGE]
> « Échelon d'amplitude la plus élevée » n'ajoute pas de facteur $V_0$ dans le calcul de $C$. Dans le modèle linéaire, doubler $V_0$ double la réponse et la largeur de la bande : leur temps de rencontre est inchangé. Une saturation réelle sortirait de ce raisonnement.

### Q17
> [!INDICATION]
> Tracer les deux horizontales délimitant la bande autour de la **valeur finale**, puis regarder le graphe en remontant le temps depuis la droite.

> [!INDICATION]
> Pour un contrôle par le calcul, remplacer le gain dans la FTBF de Q15 et vérifier si le premier maximum dépasse le bord supérieur.

#### Solution

Le gain statique est unitaire : la valeur finale est $8\ \mathrm{m\,s^{-1}}$, et 5 % de cette valeur représentent $0{,}4\ \mathrm{m\,s^{-1}}$. Les deux horizontales sont donc à **7,6 et $8{,}4\ \mathrm{m\,s^{-1}}$**. L'abscisse du dernier franchissement d'une de ces limites est le temps recherché.

La courbe du cahier réponses n'étant pas disponible, calculons la valeur attendue. À $C=0{,}25$, la FTBF, en unités SI, est $2/(p^2+2p+2)$ ; ses pôles sont $-1\pm j$. Pour l'échelon de hauteur 8, on obtient

$$v(t)=8\left[1-e^{-t}(\cos t+\sin t)\right]\ \mathrm{m\,s^{-1}}.$$

Le premier maximum, à $t=\pi\ \mathrm s$, dépasse la valeur finale de $e^{-\pi}\simeq4{,}3\,\%$, donc reste sous la limite haute. Les oscillations suivantes sont plus petites. La dernière entrée est en fait la **première** rencontre avec la limite basse. Elle satisfait

$$e^{-t}(\cos t+\sin t)=0{,}05.$$

D'où **$t_{5\%}\simeq2{,}07\ \mathrm s$**, soit environ $2{,}1\ \mathrm s$ à la précision d'un graphique. Ce nombre est calculé, pas lu sur un document absent.

**Conclusion sur l'exigence 1.2 :** l'écart permanent est nul, la boucle est stable et le texte garantit que le réglage satisfait le critère de marge de phase. Le modèle satisfait le critère temporel si le délai autorisé est au moins égal au temps trouvé. Il manque le seuil de l'annexe 4 pour transformer cette dernière comparaison en verdict inconditionnel.

## 4 — Étude de l'exigence 2 : « Générer une houle unidirectionnelle régulière »

**4.1–4.2 — Principe de génération et calcul de puissance.** La fermeture du mécanisme relie la vitesse du vérin à celle du volet. On pourra alors calculer une puissance locale au contact de l'eau et la sommer sur toute la surface immergée.

### Q18
> [!INDICATION]
> Suivre le triangle formé par le pivot du volet, l'attache de la tige et l'ancrage du vérin.

> [!INDICATION]
> Pour éliminer l'orientation du vérin, isoler son vecteur longueur puis prendre la norme. Ne linéariser qu'après avoir fixé le signe de la longueur.

#### Solution

Les vecteurs donnés décrivent la chaîne $A\to B\to D$ : $\overrightarrow{AB}=b\vec y_7$, $\overrightarrow{BD}=\lambda\vec x_9$ et $\overrightarrow{AD}=d\vec x_0+b\vec y_0$. Leur fermeture conduit à

$$\lambda\vec x_9=d\vec x_0+b\vec y_0-b\vec y_7.$$

Quand le repère 7 tourne de $\alpha$ autour de $\vec z_0$, son vecteur vertical devient $\vec y_7=-\sin\alpha\,\vec x_0+\cos\alpha\,\vec y_0$. Les composantes de $\overrightarrow{BD}$ sont ainsi $d+b\sin\alpha$ horizontalement et $b(1-\cos\alpha)$ verticalement. En prenant la racine positive de la somme des carrés et en regroupant les termes, on obtient

$$\boxed{\lambda=\sqrt{d^2+2bd\sin\alpha+2b^2(1-\cos\alpha)}.}$$

Au voisinage de zéro, $\sin\alpha=\alpha+O(\alpha^3)$, alors que $1-\cos\alpha$ n'a pas de terme d'ordre un. On peut soit développer la racine, soit noter que $\lambda(0)=d$ et $\lambda'(0)=b$. Dans les deux cas,

$$\boxed{\lambda\simeq d+b\alpha.}$$

> [!METHODE]
> Vérifier le signe avec le mouvement : pour $\alpha$ positif petit, l'attache $B$ part vers la gauche et s'éloigne de l'ancrage $D$ situé à droite. La longueur doit augmenter.

### Q19
> [!INDICATION]
> La position médiane est un décalage constant : elle disparaît à la dérivation.

#### Solution

Le déplacement utile autour du point de fonctionnement est $\lambda-d$, et le modèle linéarisé donne $\lambda-d=b\alpha$. La pente locale $b$ convertit donc une vitesse angulaire du volet en vitesse de tige. Dans le sens demandé :

$$\boxed{\frac{\mathrm d\alpha}{\mathrm dt}=\frac1b\frac{\mathrm d\lambda}{\mathrm dt}.}$$

C'est une relation de petits angles, non une identité pour tout le débattement du mécanisme.

### Q20
> [!INDICATION]
> Écrire la vitesse d'un point d'un solide tournant autour d'un axe fixe. Sa distance à l'axe intervient à la première puissance.

> [!INDICATION]
> La différence de pression donne la norme de la force par unité de surface. Choisir son sens de sorte que l'eau retire de l'énergie au volet.

#### Solution

Soit $M$ situé à la cote $u$ le long du volet, donc $\overrightarrow{AM}=u\vec y_7$. Le point $A$ est fixe et $\vec\Omega_{7/0}=\dot\alpha\vec z_0$. Comme $\vec z_0\wedge\vec y_7=-\vec x_7$, la vitesse est

$$\boxed{\vec V_{M\in7/0}=-\frac{u}{b}\dot\lambda\,\vec x_7.}$$

Les pressions hydrostatiques se compensent sur les deux faces. Pour expliciter la loi dynamique, écrivons $\Delta p=c_p\rho\|\vec V\|^2$. Le coefficient usuel est $c_p=1/2$ ; le conserver un instant sous forme littérale évite toute ambiguïté liée à la fraction mal restituée dans l'extraction. Sur l'alternance étudiée, $\dot\alpha>0$, la vitesse est selon $-\vec x_7$. La résultante des pressions est donc selon $+\vec x_7$ et vaut sur $\mathrm dS$ :

$$\boxed{\mathrm d\vec F=c_p\rho\left(\frac ub\right)^2\dot\lambda^2\,\mathrm dS\,\vec x_7.}$$

La puissance élémentaire est le produit scalaire de cette force avec la vitesse **du même point** :

$$\boxed{\mathrm dP=-c_p\rho\left(\frac ub\right)^3\dot\lambda^3\,\mathrm dS.}$$

Le signe négatif traduit le caractère résistant. Le facteur $\Delta p$ étant déjà une *différence* entre faces, il ne faut pas multiplier cette force par deux.

### Q21
> [!INDICATION]
> Découper la surface en bandes parallèles à l'axe de rotation. Sur chacune d'elles, tous les points ont la même vitesse.

> [!INDICATION]
> Dériver le déplacement sinusoïdal avant de rechercher la puissance extrême. Celle-ci est liée à la vitesse, non à la position extrême.

#### Solution

La largeur du volet suivant $\vec z_0$ est $L$. Une bande entre $u$ et $u+\mathrm du$ a pour surface $L\,\mathrm du$. Au voisinage de la verticale, la limite immergée est $u\simeq h$ : remplacer $h/\cos\alpha$ par $h$ ne crée pas de terme du premier ordre en $\alpha$. Pour $\dot\alpha>0$, l'intégration de Q20 donne

$$P_{e\to7/0}=-\frac{c_p\rho L}{b^3}\dot\lambda^3\int_0^h u^3\,\mathrm du.$$

Ainsi le résultat dépend de la **quatrième puissance** de la hauteur immergée. Pour la loi imposée, $\dot\lambda=\lambda_0\omega_B\cos(\omega_Bt)$. On trouve

$$\boxed{P_{e\to7/0}(t)=-\frac{c_p\rho Lh^4}{4b^3}(\lambda_0\omega_B)^3\cos^3(\omega_Bt).}$$

L'instant dimensionnant est le passage au milieu de la course, quand la vitesse est extrême, et non le point de rebroussement où elle est nulle. La puissance à compenser a pour valeur de crête

$$\boxed{|P_{e\to7/0}|_{\max}=\frac{c_p\rho Lh^4}{4b^3}(\lambda_0\omega_B)^3.}$$

Avec la convention de pression dynamique $c_p=1/2$, le coefficient est $\rho Lh^4/(8b^3)$. Sur l'alternance opposée, la force change de sens avec la vitesse, donc la puissance reste négative : la loi sur le cycle entier contient $|\cos(\omega_Bt)|^3$.

> [!PIEGE]
> La « puissance maximale » pour le dimensionnement est la plus grande puissance **dissipée en valeur absolue**. Une puissance algébrique de l'eau égale à zéro est certes plus grande qu'une valeur négative, mais ne dimensionne pas l'actionneur.

**4.3 — Détermination des caractéristiques du mouvement du volet.** Il faut d'abord sélectionner une houle réalisable, puis convertir sa hauteur en amplitude de commande du vérin. Ces deux lectures ne portent pas sur la même courbe.

### Q22
> [!INDICATION]
> Repérer un couple fréquence-hauteur par ses deux coordonnées avant d'examiner le nombre inscrit dans sa case.

#### Solution

Pour chaque fréquence de la grille, relever sur la figure 12 la hauteur maximale autorisée. Elle est la plus petite des trois bornes physiques : à basse fréquence le débattement limite le volume déplacé, dans la zone intermédiaire c'est la vitesse hydraulique, et à haute fréquence le déferlement empêche d'obtenir une houle régulière plus haute.

On barre la case $(f_H,a_0)$ dès que $a_0$ dépasse la limite à cette fréquence. Une fois toutes les cases hors domaine éliminées, on entoure la plus grande valeur restante de $f_Ha_0$. **Deux cases qui portent le même produit ne sont pas nécessairement toutes deux réalisables.**

La suite du texte désigne le cas de calcul par $\omega_H=4\ \mathrm{rad\,s^{-1}}$ et $a_0=0{,}50\ \mathrm m$. Il faut convertir la pulsation en fréquence :

$$f_H=\frac{\omega_H}{2\pi}\simeq0{,}64\ \mathrm{Hz}.$$

Le produit correspondant est donc

$$\boxed{f_Ha_0\simeq0{,}32\ \mathrm{m\,s^{-1}}.}$$

C'est une reconstitution à partir du cas annoncé pour la suite. Sans la grille ni les frontières graphiques, on ne peut ni reproduire les croix, ni préciser l'arrondi utilisé dans la case à entourer.

### Q23
> [!INDICATION]
> En régime sinusoïdal établi, quelles caractéristiques du signal un système linéaire peut-il modifier ?

> [!INDICATION]
> Lire l'ordonnée à la pulsation d'entrée et convertir les décibels en rapport d'amplitudes, non en rapport de puissances.

#### Solution

L'entrée est $a(t)=a_0\sin(\omega_Ht)$. La réponse permanente d'un système linéaire stable à cette entrée est sinusoïdale à la même pulsation ; seules changent l'amplitude et la phase. On obtient

$$\boxed{\lambda^*(t)=a_0|H(j\omega_H)|\sin\big(\omega_H t+\arg H(j\omega_H)\big).}$$

Il s'agit du déplacement **centré** : il faudrait ajouter $d$ pour retrouver la longueur totale $\lambda(t)$. La hauteur $a_0$ est déjà l'amplitude de l'entrée dans la loi donnée ; il n'y a pas à la diviser à nouveau par deux.

À l'abscisse $4\ \mathrm{rad\,s^{-1}}$ de la figure 13, il faut relever $G_{\rm dB}=20\log_{10}|H(j4)|$. L'amplitude demandée s'en déduit :

$$\boxed{\lambda_0^*=0{,}50\,10^{G_{\rm dB}(4)/20}\ \mathrm m.}$$

L'ordonnée manque dans la source. La vitesse maximale **admissible** de l'actionneur donnée plus loin n'est pas une mesure du gain de Bode : on ne peut pas supposer, sans information supplémentaire, que la commande atteint exactement cette limite.

**4.4 — Vérification du dimensionnement.** Pour les trois dernières questions, la puissance maximale dissipée est donnée : $6\ \mathrm{kW}$. Il faut répondre successivement à deux questions différentes : le vérin peut-il exercer l'effort requis, et le groupe peut-il fournir la puissance requise ?

### Q24
> [!INDICATION]
> Faire le bilan des puissances extérieures du volet seul dans la configuration médiane. Le point du volet où agit la tige se déplace-t-il dans le sens ou à l'opposé de cette force ?

#### Solution

Le volet (7) reçoit l'action du pivot, celle de l'eau et celle de la tige. Son poids et son inertie sont négligés. Le pivot est parfait et son centre est fixe : sa puissance est nulle. À l'instant étudié, la force de tige est $-F_V\vec x_0$ et la vitesse du point $B$ du volet est $-V_V\vec x_0$. La puissance motrice est donc **positive**, égale à $F_VV_V$.

La dérivée de l'énergie cinétique étant négligée, le théorème de l'énergie cinétique s'écrit

$$F_VV_V+P_{e\to7/0}=0.$$

L'écriture quadratique en vitesse de la force s'obtient en divisant la valeur absolue de la puissance par $V_V$. Le facteur $1/2$ de la loi de puissance est celui qui redonne les $6\ \mathrm{kW}$ annoncés avec $\rho=1000\ \mathrm{kg\,m^{-3}}$, $K=1{,}5\ \mathrm{m^2}$ et $V_V=2\ \mathrm{m\,s^{-1}}$. Ainsi

$$\boxed{F_V=\frac{|P_{e\to7/0}|}{V_V}=\frac12\rho K V_V^2=3{,}0\ \mathrm{kN}.}$$

Aucun rendement n'intervient encore : le système isolé est le **volet**, pas l'ensemble qui convertit l'énergie électrique en énergie mécanique.

### Q25
> [!INDICATION]
> Représenter la surface de piston réellement exposée à la pression dans l'une des chambres. La tige traverse le piston des deux côtés.

> [!INDICATION]
> Écrire la puissance utile et la puissance reçue avant d'introduire le rendement.

#### Solution

Pour une tige traversante, la pression travaille sur un anneau aussi bien dans une chambre que dans l'autre. Il faut soustraire la section de la tige à celle du piston :

$$\boxed{S_V=\frac{\pi D^2}{4}-\frac{\pi d^2}{4}.}$$

Le débit est $q=S_VV_V$. La puissance hydraulique reçue est $\Delta P_V q$, tandis que la puissance mécanique utile est $F_V V_V$. En utilisant le rendement propre du vérin, on obtient

$$F_V V_V=\eta_3\Delta P_V S_V V_V.$$

Pour la pression maximale, $50\ \mathrm{bar}=5{,}0\times10^6\ \mathrm{Pa}$. Avec $S_V\simeq0{,}01\ \mathrm{m^2}$,

$$\boxed{F_{V,\max}=\eta_3\Delta P_{V,\max}S_V\simeq40\ \mathrm{kN}.}$$

**La capacité en effort est suffisante.** Pour fournir seulement les $3\ \mathrm{kN}$ de Q24, une différence de pression d'environ $3{,}75\ \mathrm{bar}$ suffirait dans ce modèle. Cela ne démontre pas encore qu'à grande vitesse le groupe fournit assez de puissance : c'est le contrôle suivant.

### Q26
> [!INDICATION]
> Partir de la puissance utile à garantir, appliquer le coefficient de sécurité, puis remonter successivement du vérin au distributeur et au groupe.

#### Solution

Le coefficient de sécurité porte sur la puissance résistante théorique. La chaîne doit réellement pouvoir délivrer en bout de tige

$$P_{\rm méc,requise}=s|P_{e\to7/0}|_{\max}=24\ \mathrm{kW}.$$

En allant de l'entrée vers la sortie, le groupe convertit la puissance électrique en puissance hydraulique avec le rendement $\eta_1$ ; la distribution transmet une fraction $\eta_2$ de cette puissance ; le vérin en convertit une fraction $\eta_3$ en puissance mécanique. Le rendement global vaut donc $0{,}75\times0{,}5\times0{,}8=0{,}30$. Pour **remonter** la chaîne on divise par ce produit :

$$\boxed{P_{\rm élec,réelle}=\frac{s|P_{e\to7/0}|_{\max}}{\eta_1\eta_2\eta_3}=80\ \mathrm{kW}.}$$

**Le groupe de $90\ \mathrm{kW}$ suffit pour la houle dimensionnante.** On peut vérifier la comparaison dans l'autre sens : à pleine puissance électrique, il peut délivrer $27\ \mathrm{kW}$ mécaniques, pour un besoin de $24\ \mathrm{kW}$ sécurité incluse.

## Bilan

Trois réflexes résument l'épreuve :

- **Choisir un point de réduction qui élimine des inconnues.** Le centre de roue donne accès à la traction ; le contact arrière donne accès à la normale avant. Ce ne sont pas les mêmes isolements ni les mêmes moments dynamiques.
- **Séparer précision, stabilité et rapidité.** L'intégrateur supprime l'écart statique, la phase au passage à 0 dB borne le gain, et l'amortissement détermine si la première entrée dans la bande à 5 % est définitive.
- **Raisonner en puissances au bon niveau de la chaîne.** Sur le volet, la puissance de l'eau est négative et celle de la tige positive. Pour dimensionner le groupe, on part de la valeur absolue de la puissance résistante, on la majore pour la sécurité, puis on la divise par le rendement global.

Les comparaisons finales n'ont de sens qu'entre grandeurs homogènes : $f_H$ en hertz n'est pas $\omega_H$ en radians par seconde ; un gain en décibels n'est pas un multiplicateur direct ; un groupe assez puissant ne dispense pas de vérifier séparément la pression admissible du vérin.
