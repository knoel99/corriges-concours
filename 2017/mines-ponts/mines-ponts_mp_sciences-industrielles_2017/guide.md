# Mines-Ponts MP — Sciences industrielles 2017 · Corrigé guidé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | GPT-6.2 Astra | max · vitesse non renseignée | non renseignée | — |

## Présentation du sujet

Le fil conducteur est le suivant : **qu'est-ce qui fixe la poussée, la vitesse atteignable puis le freinage d'un véhicule électrique ?** Le signe du courant permet déjà de lire le sens de l'échange d'énergie lors d'un essai routier. Pour expliquer l'essai, il faut ensuite associer le réducteur, les inerties et la limitation de tension de la machine.

| Partie | Travail demandé | Outils à mobiliser |
|---|---|---|
| 1, Q1 | Distinguer sélection de marche avant et mise en mouvement | États, événements, gardes |
| 2, Q2–Q5 | Exploiter un essai et un cycle simplifié | Lecture de seuils, intégrales de vitesse et de courant |
| 3, Q6–Q11 | Ramener la dynamique du véhicule à une équation en $v$ ; encadrer le rapport de transmission | Puissances, roulement sans glissement, inertie équivalente |
| 4, Q12–Q19 | Prévoir puis identifier la réponse en vitesse | Boucles de retour, PI, saturation, premier ordre |
| 5, Q20–Q23 | Prévoir la décélération et la vitesse résiduelle | Génératrice, condensateur, valeurs initiale et finale |

**Organisation possible des 3 heures sans calculatrice :** 25 minutes pour les deux premières parties, 45 pour la mécanique et le choix du moteur, 65 pour la mise en mouvement, 35 pour la récupération, 10 pour relire. Le bilan de puissances de Q6 et les changements de régime de Q17 méritent du temps. En revanche, il n'est pas nécessaire d'avoir terminé Q6 pour réussir Q12, Q15 ou Q16 : l'équation mécanique est rappelée. Les deux lois électriques de Q20 sont également un bon point d'entrée.

**Lecture de cette version.** Les graphes ont perdu leurs traits dans l'extraction, même lorsque leurs axes et leurs légendes subsistent. Pour ces questions, les constructions à effectuer sont décrites ; les valeurs réellement déductibles, par exemple le rapport du réducteur, sont calculées indépendamment.

## Partie 1 — Étude du cycle de démarrage du véhicule

Un chronogramme de machine à états se remplit dans l'ordre du temps. Une entrée peut avoir retrouvé sa valeur initiale alors que l'état, lui, a changé.

### Q1
> [!INDICATION]
> Séparer les actions du conducteur, les informations d'état du véhicule et les affichages. Lesquels constituent des causes de transition ?

> [!INDICATION]
> À chaque front, repartir de l'état effectivement occupé. Distinguer ce qu'autorise la sélection de D de ce que commande la pédale.

#### Solution

Le démarrage étant acquis, il ne faut pas rejouer la séquence de mise sous tension : on se place dans la configuration « GO » active. On reporte d'abord les signaux imposés, notamment la situation du frein à main, le pied sur le frein, l'arrêt éventuel du véhicule, la position de l'accélérateur et l'appui sur D. Le voyant de frein à main renseigne sur le serrage du frein.

La suite du remplissage se fait ainsi :

1. En position neutre, activer « Afficher N » et laisser « Afficher D » inactif.
2. Lors d'une demande par D, vérifier les conditions écrites sur la transition qui sort de l'état courant. Ne changer ni d'état ni d'affichage si la transition n'est pas franchie.
3. Une fois en « Marche Avant », activer l'affichage D au lieu de N. Le relâchement du bouton n'efface pas à lui seul l'état sélectionné.
4. Dans cet état et toutes les conditions de marche satisfaites, mettre « Avancer » à 1 lorsque la pédale d'accélérateur est appuyée, et non lorsqu'elle est relevée.

**D est une sélection, pas un ordre suffisant pour avancer.** Sans les gardes de l'annexe 2 et sans les niveaux temporels des entrées du document réponse, on ne peut déterminer à quel appui précis a lieu la sélection.

> [!PIEGE]
> « Avancer » est ici une action de commande. Sa désactivation ne signifie pas que la vitesse physique s'annule instantanément.

## Partie 2 — Vérification des performances annoncées du véhicule

On exploite deux documents distincts : l'essai routier sur bus CAN pour les phases et les maxima, puis le cycle simplifié pour l'autonomie. On ne doit pas prendre la durée de l'un pour intégrer le courant de l'autre.

### 2.1 — Vérification des exigences de vitesse, d'accélération maxi et de couple maxi disponible

### Q2
> [!INDICATION]
> Identifier les changements de phase sur la vitesse avant de regarder le courant. Pour les hachures, chercher ensuite dans quel sens circule l'énergie.

#### Solution

Sur la vitesse, la première frontière marque la fin de l'accélération à pleine demande, lorsque la vitesse maximale est atteinte. La deuxième est l'arrivée sur le palier de vitesse intermédiaire après la première décélération. La troisième est le départ de ce palier pour ralentir jusqu'à l'arrêt. On trace une verticale à chacune de ces trois abscisses.

Sur le courant, on prend le sens positif correspondant à la traction. La tension de la batterie gardant son signe, la puissance électrique qu'elle débite est du signe de son courant :

- **rouge** au-dessus de zéro : la batterie fournit de l'énergie, notamment au démarrage et pour compenser la résistance au roulement pendant le maintien de vitesse ;
- **bleu** au-dessous de zéro : la machine fonctionne en génératrice et de l'énergie revient vers la batterie, dans les plages de récupération des deux décélérations ;
- aucune aire à colorier sur un intervalle de courant nul.

Ainsi, les phases principalement consommatrices sont **1 et 3**, les phases où l'on recherche la récupération sont **2 et 4**. La frontière de couleur doit néanmoins suivre le passage effectif du courant par zéro. Les traits manquent pour en donner les dates.

> [!PIEGE]
> « Sans freinage » dans le protocole n'implique pas « sans couple résistant ». On peut décélérer sans actionner le frein de service et récupérer de l'énergie.

### Q3
> [!INDICATION]
> Pour mesurer une durée de 0 à 45 km/h, il faut deux abscisses ; pour relever un couple maximal, il faut une ordonnée sur la bonne courbe.

#### Solution

Sur la courbe de vitesse, on lit l'ordonnée la plus élevée : c'est $v_{\max,\mathrm{essai}}$. Puis on trace l'horizontale $45\ \mathrm{km/h}$ et on projette sur l'axe du temps sa première intersection avec la branche montante. Si cette abscisse est $t_{45}$ et celle du début du mouvement $t_d$, la durée mesurée est :

$$T_{0\to45}=t_{45}-t_d$$

Sur la courbe de couple, on lit le maximum de l'ordonnée en $\mathrm{N\,m}$ dans le sens moteur. Ce maximum, et non le maximum de la valeur absolue du couple de freinage, caractérise la poussée maximale en traction.

Pour conclure, les inégalités à vérifier sont **$v_{\max,\mathrm{essai}}\ge v_{\mathrm{exigée}}$** et **$T_{0\to45}\le T_{\mathrm{admis}}$**. La valeur 45 km/h est le seuil du chronométrage ; elle ne suffit pas à déterminer le maximum mesuré. Les courbes et les valeurs des exigences ne sont pas lisibles.

### 2.2 — Vérification de l'exigence sur l'autonomie du véhicule

### Q4
> [!INDICATION]
> Quelle grandeur obtient-on en additionnant, pour chaque intervalle, la vitesse moyenne multipliée par la durée ? Vérifier l'unité de cette durée.

#### Solution

Tout le cycle est parcouru en marche avant : l'intégrale de la vitesse donne bien la distance parcourue. Pour un segment reliant deux sommets du diagramme, la vitesse moyenne est la demi-somme des vitesses aux extrémités. La contribution en kilomètres du segment $j$ vaut, pour $v_j$ en $\mathrm{km/h}$ et $t_j$ en secondes :

$$d_j=\frac{v_j+v_{j+1}}{2}\,\frac{t_{j+1}-t_j}{3600}$$

On additionne les contributions :

$$\boxed{d_{\mathrm{cyc}}=\sum_j d_j}$$

Une montée linéaire depuis zéro donne un triangle, un palier donne un rectangle, une décélération entre deux vitesses non nulles donne un trapèze. Une attente à vitesse nulle ajoute du temps mais pas de distance. La courbe simplifiée du document réponse ne fournit plus les sommets dans sa version extraite.

> [!METHODE]
> Contrôle d'unité : une vitesse en km/h multipliée par une durée en heures donne directement des kilomètres. Si l'on préfère convertir d'abord les vitesses en m/s, l'aire obtenue avec les secondes est en mètres.

### Q5
> [!INDICATION]
> Reprendre le calcul d'aire, mais cette fois avec un signe. Puis chercher combien de cycles identiques la réserve de charge peut alimenter.

#### Solution

Un ampère pendant une seconde donne un coulomb ; un ampère pendant 3 600 secondes donne un ampère-heure. On lit séparément l'aire positive du courant débité et la valeur absolue de l'aire négative du courant récupéré. Leur différence, convertie en Ah, est la charge prélevée sur un cycle :

$$q_{\mathrm{cyc}}=\frac{1}{3600}\int_0^T i(t)\,\mathrm dt$$

C'est le bilan simplifié voulu ici avec la courbe de courant fournie. Pour une mesure réelle, si le courant disponible était uniquement celui d'une phase du moteur, il faudrait connaître le courant côté batterie ou le modèle de conversion de l'onduleur avant de l'intégrer pour ce bilan.

Pour $q_{\mathrm{cyc}}>0$, le nombre équivalent de cycles est la charge disponible divisée par la charge consommée par cycle. Avec la distance de Q4 :

$$\boxed{D_{\mathrm{aut}}=\frac{105\ \mathrm{Ah}}{q_{\mathrm{cyc}}}\,d_{\mathrm{cyc}}}$$

La comparaison se fait ensuite avec les indications de l'énoncé : environ 80 km en éco-conduite, environ 50 km en usage sévère, pour une autonomie annoncée d'environ 100 km dans les conditions de référence. On ne peut pas attribuer un style de conduite à l'essai en l'absence des deux aires numériques.

> [!PIEGE]
> Les 6,1 kWh sont une énergie ; les 105 Ah sont une charge. C'est la seconde donnée qu'il faut diviser par une intégrale de courant exprimée en Ah.

## Partie 3 — Choix du moto-réducteur

Le bilan mécanique porte sur **tout le véhicule**, pas seulement sur le châssis. Ce choix fait disparaître les efforts de liaison intérieurs parfaits, mais pas la puissance du moteur ni celle de la résistance au roulement.

### 3.1 — Équation de mouvement du véhicule

### Q6
> [!INDICATION]
> Faire l'inventaire avant tout calcul : quelles actions traversent la frontière du véhicule ? Quels mouvements relatifs à l'intérieur du véhicule peuvent fournir de la puissance ?

> [!INDICATION]
> Au contact, le point de vitesse nulle est $I_i$. La force du sol passe-t-elle par ce point ? Transporter son moment au point où la vitesse est connue.

#### Solution

**Système et théorème.** On choisit le véhicule chargé $\Sigma$ dans le référentiel galiléen du sol. On note $\omega_i=\omega_{i/0}$, positive suivant $\vec y_0$. Le châssis est en translation sur une pente rectiligne. La dérivée de la somme des énergies cinétiques est la somme des puissances extérieures et intérieures :

$$\frac{\mathrm d}{\mathrm dt}\sum_{j\in\Sigma}E_c(j/0)
=\sum_{j\in\Sigma}P(\mathrm{pes}\to j/0)+P(s\to1/0)+P(s\to2/0)+\sum_{\{j,\ell\}}P(j\leftrightarrow\ell)$$

On néglige l'air comme le prescrit l'énoncé. Les deux actions du sol portent respectivement sur le train arrière et le train avant, non sur deux roues isolées.

**Actions extérieures.** Pour les poids, on peut utiliser directement le centre de gravité de l'ensemble. En montant la pente à la vitesse $v$, il gagne de l'altitude à la vitesse $v\sin\alpha$. La puissance de la pesanteur est donc $-mgv\sin\alpha$.

Pour le contact $i$, le moment en $J_i$ est nul. En $I_i$, il s'obtient en multipliant vectoriellement le décalage $\mu\vec x_s$ par la résultante $T_i\vec x_s+N_i\vec z_s$ :

$$\vec M_{I_i}(s\to i)=-\mu N_i\vec y_0$$

En ce même point, la partie « résultante scalaire vitesse » de la puissance est nulle, car le point de la roue en $I_i$ ne glisse pas. La partie « moment scalaire vitesse angulaire » subsiste :

$$\boxed{P(s\to i/0)=-\mu N_i\omega_i}$$

**Actions intérieures.** Les pivots roues–châssis, arbre–carter et les engrènements parfaits transmettent des efforts mais leur puissance *intérieure* est nulle. Le couple électromagnétique, lui, travaille dans la rotation du rotor par rapport au stator. Les actions réciproques du moteur ont pour puissance totale $C_m\omega_m$.

**Énergies.** Introduisons $m_i$, masse totale des deux roues du train $i$. Leurs centres avancent à $v$ et chacune tourne à $\omega_i$ :

$$E_c(i/0)=\frac12 m_iv^2+2\left(\frac12 J_R\omega_i^2\right)$$

Pour le rotor, de masse $m_4$, le terme analogue est :

$$E_c(4/0)=\frac12 m_4v^2+\frac12 J_m\omega_m^2$$

Le châssis avec les éléments qu'il porte n'a que de l'énergie de translation ; pour les autres éléments du réducteur, on néglige l'inertie de rotation. **Toutes les masses de translation sont déjà comprises dans $m$.** Ainsi :

$$E_c(\Sigma/0)=\frac12 mv^2+J_R(\omega_1^2+\omega_2^2)+\frac12 J_m\omega_m^2$$

En dérivant et en égalant aux puissances calculées :

$$
\begin{aligned}
mv\dot v+2J_R(\omega_1\dot\omega_1+\omega_2\dot\omega_2)+J_m\omega_m\dot\omega_m
&=C_m\omega_m-mgv\sin\alpha\\
&\phantom{={}}-\mu(N_1\omega_1+N_2\omega_2).
\end{aligned}
$$

Ce n'est pas encore une équation résolue en la seule coordonnée de mouvement : il faut éliminer les efforts normaux, puis relier les vitesses de rotation à la vitesse du véhicule.

> [!PIEGE]
> Un contact qui roule sans glisser en $I_i$ n'a pas forcément une puissance nulle. Ici la normale décalée produit un couple résistant. Le signe négatif est cohérent avec une perte de puissance en marche avant.

### Q7
> [!INDICATION]
> Chercher une projection du bilan des forces dans laquelle les deux efforts tangentiels disparaissent. A-t-on besoin de la répartition de la charge entre les essieux ?

#### Solution

D'après le théorème de la résultante dynamique, la somme des forces extérieures vaut $m\vec a_G$. La trajectoire de $G$ étant rectiligne et parallèle au sol incliné, $\vec a_G$ n'a pas de composante suivant $\vec z_s$. Sur cet axe :

$$0=N_1+N_2-mg\cos\alpha$$

D'où **$N_1+N_2=mg\cos\alpha$**. Il ne s'agit pas de la projection sur la verticale, sauf lorsque la route est horizontale.

Les rayons sont identiques, les vitesses des centres aussi, et aucun train de roues ne glisse. Leurs deux vitesses angulaires sont donc une même grandeur $\omega_R$. Le terme de résistance au roulement ne fait intervenir que la somme des normales. On obtient :

$$mv\dot v+4J_R\omega_R\dot\omega_R+J_m\omega_m\dot\omega_m
=C_m\omega_m-mgv\sin\alpha-\mu mg\cos\alpha\,\omega_R$$

> [!METHODE]
> Avant d'écrire un théorème du moment dynamique pour calculer deux réactions séparées, vérifier de quelle combinaison des réactions on a réellement besoin. Ici, un seul bilan scalaire suffit.

### Q8
> [!INDICATION]
> Écrire la vitesse du point de contact à partir de celle du centre de roue. Vérifier ensuite par rapport à quel solide est définie la vitesse d'entrée du réducteur.

> [!INDICATION]
> Pour ramener une inertie à la vitesse de translation, remplacer la vitesse angulaire dans l'énergie cinétique : c'est son carré qui intervient.

#### Solution

Le point de contact vérifie $\overrightarrow{O_i I_i}=-R\vec z_s$. La vitesse du point de la roue qui s'y trouve est donc :

$$\vec V(I_i,i/0)=v\vec x_s+\omega_i\vec y_0\times(-R\vec z_s)$$

Le roulement sans glissement sur le sol fixe impose la nullité de ce vecteur. Pour les deux trains, **$\omega_{1/0}=\omega_{2/0}=v/R$**. On suppose un déplacement rectiligne, sans rotation du châssis ni différence de vitesse entre les roues d'un même train. La rotation des roues arrière par rapport au châssis coïncide alors avec leur rotation par rapport au sol. Avec le rapport du sujet, **$\omega_m=r\omega_{1/0}=rv/R$**.

Le bilan se simplifie si on ramène d'abord l'énergie à $v$ :

$$E_c(\Sigma/0)=\frac12\left(m+\frac{4J_R}{R^2}+\frac{J_mr^2}{R^2}\right)v^2$$

Du côté des puissances, celle du moteur devient $(rC_m/R)v$ et celle des contacts devient $-(\mu/R)mg\cos\alpha\,v$. Après ajout de la puissance du poids et simplification par $v$ en mouvement, on trouve :

$$\boxed{M_{\mathrm{eq}}\dot v=\frac{r}{R}C_m-F_r}$$

$$\boxed{M_{\mathrm{eq}}=m+\frac{4J_R+J_mr^2}{R^2}}$$

$$\boxed{F_r=mg\left(\sin\alpha+\frac{\mu}{R}\cos\alpha\right)}$$

L'équation s'étend par continuité au démarrage en marche avant. Sur le plat, la résistance ne s'annule pas : elle vaut $mg\mu/R$. Ici $\mu=3\times10^{-3}\ \mathrm m$ est **une longueur** ; c'est $\mu/R$ qui est sans dimension.

> [!METHODE]
> Deux contrôles rapides : $J_R/R^2$ doit être une masse, et un réducteur qui multiplie la vitesse du rotor par $r$ à vitesse du véhicule fixée doit multiplier son énergie de rotation par $r^2$.

### 3.2 — Choix du moto-réducteur

### Q9
> [!INDICATION]
> Traduire l'exigence en ordonnée sur le graphique d'accélération. Distinguer, sur chaque courbe, le premier rapport admissible de celui qui maximise l'accélération.

#### Solution

On appelle $a_*$ le seuil à reporter en $\mathrm{m/s^2}$. Si l'exigence est donnée sous forme d'un temps maximal $T_*$ pour passer de 0 à $45\ \mathrm{km/h}$, le calcul de l'accélération moyenne utilise $45/3{,}6=12{,}5\ \mathrm{m/s}$ :

$$a_*=\frac{12{,}5}{T_*}$$

Pour le moteur 1, on trace $a=a_*$, on repère la première intersection avec la courbe du moteur 1 et on redescend verticalement sur l'axe $r$ : on y lit $r_{\min,1}$. La même horizontale donne $r_{\min,2}$ et $r_{\min,3}$ sur les deux autres courbes. Si une courbe reste entièrement sous le seuil, le moteur correspondant est éliminé.

On peut contrôler le sens de cette construction par Q8. Par exemple, pour une accélération calculée au couple maximal constant $C_j$ du moteur $j$, la condition est :

$$a_*\frac{J_m}{R^2}r^2-\frac{C_j}{R}r+F_r+a_*\left(m+\frac{4J_R}{R^2}\right)\le 0$$

Lorsqu'il existe deux racines positives, c'est la **plus petite** qui donne le rapport minimal. Cela explique aussi pourquoi l'on ne peut pas affirmer qu'un rapport arbitrairement grand améliore toujours l'accélération. Dans le texte transmis, ni la valeur imposée de $a_*$ ni les intersections des trois courbes ne sont lisibles.

### Q10
> [!INDICATION]
> Cette fois, imposer la vitesse de translation et calculer ce qu'elle demande au moteur. Dans quel sens faut-il limiter le rapport $r$ ?

#### Solution

À la vitesse exigée $v_*$, les roues tournent à $v_*/R$ et le moteur à $rv_*/R$. Si $n_{\max}$ est le régime maximal en tours par minute lu sur sa caractéristique, la condition cinématique devient :

$$\frac{rv_*}{R}\le \frac{2\pi n_{\max}}{60}$$

On en tire :

$$\boxed{r_{\max}=\frac{R}{v_*}\,\frac{2\pi n_{\max}}{60}}$$

Le rayon à introduire vaut $0{,}280\ \mathrm m$ et il faut convertir $v_*$ en $\mathrm{m/s}$. Si les trois moteurs ont le même régime limite, ce calcul donne une unique borne ; sinon il s'applique moteur par moteur. Le résultat numérique requiert la caractéristique de l'annexe 4 et la vitesse prescrite dans l'annexe 1.

> [!PIEGE]
> Une grande réduction favorise le couple aux roues mais **pénalise** la vitesse atteignable à régime moteur fixé. La contrainte obtenue ici est bien une borne supérieure. Elle est cinématique ; la disponibilité du couple sous charge est une autre vérification.

### Q11
> [!INDICATION]
> Superposer les domaines admissibles des deux questions précédentes sur un axe des rapports. Comparer des largeurs, non des couples maximaux pris isolément.

#### Solution

Pour chaque moteur $j$, on forme le domaine simultanément autorisé :

$$\mathcal D_j=\{r>0:\ a_j(r)\ge a_* \text{ et } r\le r_{\max,j}\}$$

Si l'on se trouve sur le domaine croissant des courbes jusqu'à $r_{\max,j}$, on lit les deux extrémités $r_{\min,j}$ et $r_{\max,j}$. Une borne minimale supérieure à la borne maximale signifie que **le moteur ne convient à aucun rapport**. Pour les autres, la largeur à comparer est $r_{\max,j}-r_{\min,j}$.

Le choix demandé est celui de la **plus grande latitude de réglage**. Avec une borne supérieure commune, il suffit donc de retenir le plus petit rapport minimal, sous réserve que l'accélération reste admissible jusqu'à cette borne. Les légendes « Moteur 1 », « Moteur 2 » et « Moteur 3 » sans leurs courbes ne permettent pas d'appliquer numériquement ce classement.

## Partie 4 — Modélisation de la mise en mouvement du véhicule

La machine asynchrone commandée est représentée par un modèle de machine à courant continu. Avant la limitation de tension, le correcteur pilote le courant, donc le couple. Après limitation, c'est la tension disponible qui fixe l'évolution du courant à mesure que la f.é.m. augmente.

### 4.1 — Temps de réponse en accélération avec une consigne de courant constante

### 4.1.1 — Réponse en vitesse avant saturation

### Q12
> [!INDICATION]
> Séparer le passage du couple à la force et celui de la force résultante à la vitesse. Repérer aussi le bloc utilisé pour reconstruire la vitesse du moteur.

#### Solution

La transformée de $\dot v$ est $pV(p)-v(0)$. Pour le démarrage étudié, $v(0)=0$ ; on obtient :

$$M_{\mathrm{eq}}pV(p)=\frac rR C_m(p)-F_r(p)$$

En amont du soustracteur de force résistante, la grandeur est la force motrice $F=(r/R)C_m$. En aval, on intègre la résultante divisée par la masse équivalente. Les identifications sont donc :

$$\boxed{A(p)=\frac rR}$$

$$\boxed{B(p)=\frac{1}{M_{\mathrm{eq}}p}}$$

Sur le chemin de retour, la cinématique donne $\Omega_m=(r/R)V$, ce qui explique la deuxième occurrence de $A(p)$. Les mêmes facteurs sont cohérents avec la conservation de puissance $C_m\omega_m=Fv$ dans la transmission parfaite.

### Q13
> [!INDICATION]
> Annuler la perturbation mécanique ne supprime pas la f.é.m. Exprimer d'abord $E(p)$ en partant de $I(p)$ et en suivant toute la chaîne mécanique.

> [!INDICATION]
> Introduire cette expression dans la loi de la maille électrique, avec la tension commandée par l'erreur de courant. Regrouper tous les termes en $I(p)$.

#### Solution

Sans force résistante, le courant donne un couple $K_m I$, puis une force par $A(p)$, puis une vitesse par $B(p)$. En remontant par le second $A(p)$ et par la constante de f.é.m., on obtient :

$$E(p)=K_m^2 A(p)^2 B(p) I(p)$$

La tension en sortie du correcteur et du hacheur est $C(p)H(p)(I_c(p)-I(p))$. Dans la maille de l'induit, c'est **la différence entre cette tension et la f.é.m.** qui produit le courant. Par conséquent :

$$(R_m+L_m p)I(p)=C(p)H(p)(I_c(p)-I(p))-K_m^2A(p)^2B(p)I(p)$$

Les deux retours se retrouvent avec le signe plus au dénominateur :

$$\frac{I(p)}{I_c(p)}=\frac{C(p)H(p)}{R_m+L_mp+C(p)H(p)+K_m^2A(p)^2B(p)}$$

Dans la branche non saturée du hacheur, $u_m=u$, donc $H(p)=1$. Posons $k=K_mr/R$. Le terme de retour mécanique vaut $k^2/(M_{\mathrm{eq}}p)$. Pour simplifier, on peut écrire le correcteur sous la forme :

$$C(p)=\frac{R_m(R_m+L_m p)}{L_m p}$$

En multipliant numérateur et dénominateur du transfert par $L_m p$, on trouve :

$$\boxed{\frac{I(p)}{I_c(p)}=\frac{R_m(R_m+L_m p)}{(R_m+L_m p)^2+L_m k^2/M_{\mathrm{eq}}}}$$

> [!PIEGE]
> Oublier un facteur $r/R$ dans la f.é.m. revient à utiliser la vitesse du véhicule comme vitesse du rotor. Le retour contient deux conversions mécaniques : couple vers force, puis vitesse linéaire vers vitesse angulaire.

### Q14
> [!INDICATION]
> Appliquer le théorème de la valeur finale au courant, pas à la vitesse. Le gain à basse fréquence est-il rigoureusement égal à un ?

#### Solution

Le dénominateur du transfert de Q13 est un polynôme du second degré à coefficients strictement positifs ; ses pôles sont à partie réelle négative. L'entrée en échelon a pour transformée $I_0/p$. On peut donc appliquer le théorème de la valeur finale :

$$i(\infty)=\lim_{p\to0}p\,\frac{I(p)}{I_c(p)}\,\frac{I_0}{p}$$

En posant $\varepsilon=L_m k^2/(R_m^2M_{\mathrm{eq}})$, cela donne :

$$\boxed{i(\infty)=\frac{I_0}{1+\varepsilon}}$$

Pour $\varepsilon=5\times10^{-4}$, l'écart relatif $\varepsilon/(1+\varepsilon)$ est d'environ **0,05 %**. On peut donc assimiler le courant à sa consigne pour l'étude mécanique avant saturation.

Le résultat concerne le modèle de cette phase, prolongé pour calculer son gain statique. En réalité la vitesse et donc la tension nécessaire augmentent ; le hacheur finit par saturer. Dans la suite, il ne faut pas imposer $i=I_0$ *et* $u_m=U_{\max}$ pendant toute l'accélération.

### Q15
> [!INDICATION]
> Remplacer la boucle de courant par le courant imposé. Quelle est la réponse d'une masse soumise à une force résultante constante ?

#### Solution

Lorsque $i=i_c$, la force de traction vaut $k i_c$ avec $k=K_mr/R$. Il reste une soustraction et une intégration :

$$\boxed{V(p)=\frac{kI_c(p)-F_r(p)}{M_{\mathrm{eq}}p}}$$

La consigne est $I_0/p$ et la perturbation est $F_0/p$. On en déduit :

$$V(p)=\frac{kI_0-F_0}{M_{\mathrm{eq}}p^2}$$

Or $1/p^2$ est la transformée de la rampe $t$. Depuis le repos :

$$\boxed{v(t)=a_c t,\qquad a_c=\frac{kI_0-F_0}{M_{\mathrm{eq}}}}$$

L'accélération est positive si la force de traction est supérieure à la force résistante. Le modèle prédit donc une droite de pente constante, **uniquement tant qu'il reste assez de tension pour imposer le courant**.

### 4.1.2 — Temps de réponse à partir de la saturation en tension

### Q16
> [!INDICATION]
> Les deux entrées de la vitesse en variation ont-elles des constantes de temps différentes ? Pour une réponse indicielle, raisonner sur la fraction d'écart qui reste à parcourir.

#### Solution

Les gains de $H_1$ et $H_2$ sont différents, et de signes contraires, mais les deux réponses à des échelons contiennent la même exponentielle. En lisant le coefficient de $p$ au dénominateur normalisé :

$$\tau_m=\frac{R_mM_{\mathrm{eq}}}{k^2}$$

À une durée $s$ après l'application des échelons, la fraction restante de l'écart à l'asymptote est $e^{-s/\tau_m}$. Le temps de réponse à 5 % satisfait $e^{-s/\tau_m}=1/20$, d'où :

$$\boxed{t_{r,5\,\%}=\tau_m\ln20\simeq3\tau_m}$$

C'est un temps propre **au régime à tension limitée** ; son origine est $t_0$ et son amplitude de référence est la variation entre $v_0$ et la vitesse finale.

### 4.1.3 — Passage de la vitesse nulle à 95 % de la vitesse maximale

### Q17
> [!INDICATION]
> Raccorder les deux réponses en conservant la vitesse à la commutation. Pour éliminer la tension maximale du calcul, écrire la loi électrique juste à la fin de la phase à courant constant.

> [!INDICATION]
> Sur le tracé raccordé, marquer séparément « 95 % de la vitesse finale » et « 95 % de la montée restante ». Mesure-t-on le même temps ?

#### Solution

**Première phase.** La vitesse est $v(t)=a_c t$ avec $a_c=(kI_0-F_0)/M_{\mathrm{eq}}>0$. Lorsque la tension atteint sa limite, la vitesse vaut $v_0$. La durée de la rampe est donc :

$$t_0=\frac{v_0}{a_c}$$

À courant constant, la chute inductive est nulle. L'équation électrique à la commutation s'écrit $U_{\max}=R_m I_0+k v_0$.

**Seconde phase.** Dans l'approximation de Q16, on néglige le transitoire électrique rapide. À tension limitée, le courant est alors $(U_{\max}-kv)/R_m$. Son introduction dans l'équation mécanique donne :

$$M_{\mathrm{eq}}\dot v=\frac{k}{R_m}(U_{\max}-kv)-F_0$$

La pente diminue à mesure que $v$ augmente. En annulant cette pente et en utilisant l'expression de $U_{\max}$, on trouve l'asymptote :

$$v_f=v_0+\tau_m a_c$$

Avec pour condition de raccordement $v(t_0)=v_0$, la solution s'écrit :

$$\boxed{v(t)=v_f-(v_f-v_0)e^{-(t-t_0)/\tau_m}\quad(t\ge t_0)}$$

Le croquis comporte donc une droite issue de l'origine puis un arc exponentiel concave vers le bas, asymptote horizontale $v_f$. La pente à droite du raccord est $(v_f-v_0)/\tau_m=a_c$ : dans ce modèle, il n'y a pas de cassure de pente.

**Estimation par temps de réponse.** En additionnant la durée de la rampe et trois constantes de temps, on obtient :

$$t_{\mathrm{estimé}}=\frac{M_{\mathrm{eq}}v_0}{(K_mr/R)I_0-F_0}+\frac{3R_mM_{\mathrm{eq}}}{(K_mr/R)^2}$$

C'est l'estimation déduite directement des deux phases. À $t_0+\tau_m\ln20$, il reste exactement 5 % de **$v_f-v_0$** à parcourir. C'est moins que 5 % de $v_f$ si $v_0>0$.

**Seuil absolu demandé.** Si $v_0<0{,}95v_f$, on cherche l'instant où l'écart résiduel est $0{,}05v_f$. La seconde phase doit alors satisfaire :

$$(v_f-v_0)e^{-(t_{\max}-t_0)/\tau_m}=0{,}05v_f$$

D'où, sans introduire de paramètre électrique supplémentaire :

$$\boxed{t_{\max}=\frac{v_0}{a_c}+\tau_m\ln\left(\frac{20\tau_m a_c}{v_0+\tau_m a_c}\right)}$$

Si $v_0\ge0{,}95v_f$, on lit le temps sur la droite initiale, soit $0{,}95v_f/a_c$. Dans les deux cas, $k=K_mr/R$ et $\tau_m=R_mM_{\mathrm{eq}}/k^2$.

> [!METHODE]
> Après un changement de régime, préciser à la fois l'origine des temps et l'origine des variations. La règle « trois constantes de temps » porte sur l'amplitude du premier ordre étudié ; elle ne se transpose pas automatiquement à toute une réponse raccordée.

### 4.2 — Validation du choix de la machine électrique et du réducteur associé

### Q18
> [!INDICATION]
> Filtrer les rapports par le temps d'accélération, puis par la plage trouvée pour le moteur. Les dentures fournies donnent-elles une valeur concrète à essayer ?

#### Solution

Sur le document réponse, on devrait tracer l'horizontale du temps maximal admis pour la performance étudiée. Les abscisses de la portion de courbe située **en dessous** forment la plage compatible avec le temps de montée. Un choix valable doit aussi appartenir au domaine du moteur retenu en Q11, notamment respecter la vitesse maximale demandée. Un rapport donnant un bon temps de montée vers une vitesse finale trop faible ne conviendrait pas.

L'annexe 5 permet un contrôle indépendant. Il y a deux étages : le pignon de 17 dents entraîne la roue de 57 dents ; sur le même arbre intermédiaire, le second pignon de 17 dents entraîne la roue de 68 dents. Chaque engrènement extérieur inverse le sens de rotation ; les deux inversions donnent un rapport global positif. Comme $r$ est la vitesse moteur divisée par la vitesse des roues :

$$r=\frac{57}{17}\,\frac{68}{17}$$

$$\boxed{r=\frac{228}{17}\simeq13{,}4}$$

**Proposition : tester $r\simeq13{,}4$** dans l'intersection des plages. À titre de vérification cinématique, pour ce rapport et à $45\ \mathrm{km/h}$, le régime demandé serait :

$$n_m=\frac{60}{2\pi}\,\frac{r}{R}\,\frac{45}{3{,}6}\simeq 5{,}7\times10^3\ \mathrm{tr/min}$$

Il faudrait comparer ce régime aux caractéristiques moteur et lire le temps à $r\simeq13{,}4$ sur la courbe. Ces deux lectures manquent : la valeur calculée par les dents n'est pas, à elle seule, une validation de performance.

### Q19
> [!INDICATION]
> Utiliser les formes prédites en Q17, mais identifier leurs paramètres sur la mesure. Pour un premier ordre partant d'une vitesse non nulle, où faut-il placer les 63 % de la montée ?

#### Solution

On prend l'origine des durées au **début mesuré du mouvement**. Si la mesure comporte un retard avant le départ, il faut le soustraire avant de déterminer la pente. On note $t_b$ la durée écoulée au franchissement de $v_b=15\ \mathrm{km/h}$.

**Zone 1.** On ajuste une droite passant par l'origine. La lecture de deux points de la portion rectiligne donne la pente ; en utilisant les deux extrémités de la zone :

$$\boxed{v(t)=a_1t,\qquad a_1=\frac{v_b}{t_b}}$$

Pour une pente en $\mathrm{m/s^2}$, la vitesse au raccord est $15/3{,}6\simeq4{,}17\ \mathrm{m/s}$. Prendre 15 sans conversion donnerait des $(\mathrm{km/h})/\mathrm s$.

**Zone 2.** On ajuste un premier ordre qui ne repart pas de zéro. On lit la vitesse limite $v_f$ sur le palier ou on estime l'asymptote sur le tracé :

$$\boxed{v(t)=v_b+(v_f-v_b)\bigl(1-e^{-(t-t_b)/\tau_2}\bigr)}$$

Deux constructions donnent $\tau_2$ :

- tracer la tangente au début de l'arc et son intersection avec l'horizontale $v_f$ ; retrancher $t_b$ à l'abscisse de cette intersection ;
- tracer l'horizontale $v_b+0{,}632(v_f-v_b)$ et retrancher $t_b$ à l'instant où elle est franchie.

Par exemple, **si** l'asymptote lue était $45\ \mathrm{km/h}$, l'horizontale utile serait proche de $34\ \mathrm{km/h}$, pas de $0{,}632\times45\ \mathrm{km/h}$. La mention « zone 2 entre 15 et 45 km/h » ne remplace pas la lecture du palier ni celle de $t_b$. L'extraction ne permet pas de chiffrer les paramètres identifiés.

## Partie 5 — Récupération d'énergie

Le courant est désormais orienté dans le sens de la charge de l'accumulateur. Le couple de la machine s'oppose au mouvement. Le schéma remplace l'accumulateur réel par un condensateur : sa tension n'est donc plus supposée constante quand il reçoit du courant.

### 5.1 — Influence de la capacité sur la décélération

### Q20
> [!INDICATION]
> Écrire la maille dans le sens du débit de la génératrice. Puis relier la charge électrique stockée à la tension du condensateur.

#### Solution

**Bloc de l'induit.** La f.é.m. $e$ doit vaincre la tension $u_a$ de l'accumulateur ainsi que les chutes ohmique et inductive :

$$e(t)-u_a(t)=R_m i(t)+L_m\frac{\mathrm di}{\mathrm dt}$$

À courant initial nul, le passage dans le domaine de Laplace donne :

$$\boxed{\frac{I(p)}{E(p)-U_a(p)}=\frac{1}{R_m+L_m p}}$$

**Bloc de stockage.** La charge portée par le condensateur est $q=Cu_a$. Le courant entrant étant $\dot q$, on a $i=C\dot u_a$. Il faut donc intégrer le courant pour obtenir la variation de tension :

$$U_a(p)=\frac{u_a(0)}{p}+\frac{I(p)}{Cp}$$

Le bloc entre $I(p)$ et la tension due au courant est bien **$1/(Cp)$**. Une tension initiale non nulle est une condition initiale à ajouter, non un changement de fonction de transfert.

> [!PIEGE]
> La différence de tension motrice est ici $e-u_a$. Si l'on écrivait $u_a-e$ en gardant le courant positif vers l'accumulateur, on prédirait une décharge pour une génératrice dont la f.é.m. dépasse la tension de stockage.

### Q21
> [!INDICATION]
> Simplifier les transferts en utilisant le même facteur pour $H_3$ et $H_4$. La vitesse initiale n'étant pas nulle, commencer par écrire correctement la transformée de sa dérivée.

> [!INDICATION]
> Pour la valeur initiale, examiner les hautes fréquences **après** avoir posé $L_m=0$, comme demandé.

#### Solution

Reprenons $k=K_mr/R$ et notons $M=M_{\mathrm{eq}}$. Le produit $k^2 C$ a la dimension d'une masse. En posant $\beta=k^2 C/M$ et en supprimant l'inductance dans les transferts donnés, on obtient :

$$H_3(p)=\frac{1+R_mCp}{1+\beta+R_mCp}$$

$$H_4(p)=-\frac{1}{Mp}H_3(p)$$

L'entrée $V_1(p)=v_0/p$ rend compte de la vitesse au début de la récupération. Pour $F_r(p)=F_0/p$, la vitesse vaut :

$$V(p)=\frac{v_0}{p}H_3(p)-\frac{F_0}{Mp^2}H_3(p)$$

Le véhicule ne passe pas de zéro à $v_0$ sous l'effet d'une impulsion au début du freinage : il roule **déjà** à $v_0$. La transformée à considérer est donc $\mathcal L\{\dot v\}=pV(p)-v_0$. Le théorème de la valeur initiale donne :

$$a_0=\lim_{p\to\infty}\left[v_0p(H_3(p)-1)-\frac{F_0}{M}H_3(p)\right]$$

À haute fréquence, $H_3$ tend vers 1. Pour le premier terme, la différence avant multiplication par $p$ vaut :

$$H_3(p)-1=-\frac{\beta}{1+\beta+R_mCp}$$

D'où le résultat, avec son signe pour une vitesse positive :

$$\boxed{a_0=-\frac{1}{M}\left(F_0+\frac{k^2v_0}{R_m}\right)}$$

**Vérification physique.** Dans le modèle donné, la tension initiale du condensateur est nulle. Sans inductance, le courant initial vaut donc $kv_0/R_m$ ; il crée une force de freinage de module $k^2v_0/R_m$, qui s'ajoute à $F_0$. Cette vérification explique pourquoi $C$ n'apparaît pas dans $a_0$ : la capacité fixe la vitesse de variation de la tension, pas sa valeur initiale. Avec une inductance conservée, le courant ne pourrait pas sauter ; l'énoncé écarte précisément ce très court transitoire.

### Q22
> [!INDICATION]
> Une fois la force résistante annulée, quel transfert suffit pour la valeur finale ? Se demander ce que devient le courant lorsque la tension du condensateur rejoint la f.é.m.

#### Solution

Pour $F_r=0$, il reste $V(p)=v_0 H_3(p)/p$. Les paramètres résistifs étant positifs, le régime électrique transitoire s'amortit. Le gain de $H_3$ en $p=0$ vaut $1/(1+\beta)$, y compris si l'on conserve l'inductance. Le théorème de la valeur finale donne :

$$\boxed{v_\infty=\frac{Mv_0}{M+k^2C}}$$

**Interprétation.** Avec le condensateur initialement déchargé, une capacité plus élevée permet de recevoir davantage de charge avant que la tension ne rejoigne la f.é.m. Le courant de récupération peut donc réduire davantage la vitesse. Cela n'est pas en contradiction avec Q21 : **la pente initiale ne change pas, mais la vitesse finale change**. Pour une capacité finie, $v_\infty$ reste strictement positive si $v_0>0$. Cette conclusion porte sur le modèle privé de toute résistance mécanique extérieure.

Pour préparer la comparaison avec Q23, on peut refaire le bilan pour une tension initiale $u_{a,i}$ quelconque. En l'absence de $F_r$, l'équation mécanique est $M\dot v=-ki$ et le courant vaut $C\dot u_a$. Ainsi $Mv+kCu_a$ reste constant. À la fin, le courant est nul et $u_a=k v_\infty$. On retrouve la formule précédente pour $u_{a,i}=0$ et, plus généralement :

$$v_\infty=\frac{Mv_0+kC u_{a,i}}{M+k^2C}$$

À **capacité fixée**, un condensateur initialement à tension plus élevée conduit donc à une vitesse résiduelle plus élevée, dans les conditions de charge de ce modèle.

### 5.2 — Validation du modèle et choix technologiques pour le freinage

### Q23
> [!INDICATION]
> Une réduction de 30 % n'est pas un passage à 30 % de la vitesse initiale. Préparer les deux niveaux à lire avant de comparer les courbes.

> [!INDICATION]
> Vérifier ce qui varie entre les deux simulations : une valeur en farads et un pourcentage de charge désignent-ils la même chose ?

#### Solution

Notons $t_d$ le début de la décélération et $v_i$ la vitesse lue à cet instant sur la courbe examinée. Les seuils à tracer sont les suivants :

| Réduction | Vitesse au seuil | Si $v_i=45\ \mathrm{km/h}$ |
|---|---|---|
| 30 % | $0{,}70v_i$ | $31{,}5\ \mathrm{km/h}$ |
| 50 % | $0{,}50v_i$ | $22{,}5\ \mathrm{km/h}$ |

Si les trois vitesses initiales ne sont pas exactement égales, on ajuste les niveaux pour chaque courbe. Pour une courbe $q$, notons $t_q(h)$ l'abscisse de son premier passage descendant par la vitesse $h$. Le tableau du document réponse se complète alors selon la règle :

| Courbe $q$ | Durée de réduction de 30 % | Durée de réduction de 50 % |
|---|---|---|
| Simulation, charge initiale 0 % | $t_q(0{,}70v_i)-t_d$ | $t_q(0{,}50v_i)-t_d$ |
| Simulation, charge initiale 50 % | $t_q(0{,}70v_i)-t_d$ | $t_q(0{,}50v_i)-t_d$ |
| Mesure | $t_q(0{,}70v_i)-t_d$ | $t_q(0{,}50v_i)-t_d$ |

On projette chaque intersection sur l'axe **des temps**. Si un tracé se termine au-dessus d'un seuil, l'information est « non atteint sur la fenêtre représentée », et non une durée égale à l'abscisse de fin de la courbe. Les légendes seules ne permettent aucune des six lectures.

**Comparaison à effectuer.** Pour le même pourcentage de réduction, une simulation plus rapide que la mesure surestime l'effet de freinage ; une simulation plus lente le sous-estime. Une mesure comprise entre les deux simulations serait compatible avec une influence de l'état de charge, sans prouver que celui-ci explique à lui seul l'écart.

**Portée de Q22.** Augmenter la capacité $C$ d'un condensateur initialement déchargé et augmenter son état de charge *à capacité constante* sont deux opérations différentes. Dans le second cas, il y a moins d'écart initial $e-u_a$ disponible pour faire passer le courant. En outre, la vitesse résiduelle de Q22 a été calculée pour $F_r=0$ ; les résistances à l'avancement peuvent continuer à ralentir le véhicule réel. Le modèle explique donc une **limitation du freinage récupératif**, mais les traits absents empêchent de valider quantitativement sa décélération. Pour obtenir un arrêt garanti indépendamment de l'état de l'accumulateur, il faut disposer d'un autre moyen de freinage.

## Bilan

Trois raisonnements se transposent directement à d'autres épreuves :

- **Choisir le point de calcul d'une puissance.** Au point de non-glissement, la vitesse est nulle, mais un couple de résistance au roulement peut encore travailler. Pour ramener les inerties, passer par l'énergie évite de perdre un carré du rapport de transmission.
- **Identifier la grandeur imposée avant de calculer une réponse.** Courant constant signifie couple constant ; tension constante ne signifie pas courant constant, car la f.é.m. varie avec la vitesse. Pour raccorder deux régimes, conserver la vitesse et préciser le seuil sur lequel porte le temps annoncé.
- **Séparer paramètre, condition initiale et mesure.** Les farads du condensateur, sa tension initiale et les secondes lues sur une courbe de décélération ont des rôles différents. Une prédiction du modèle devient une validation seulement après comparaison de la même grandeur, au même seuil, dans les mêmes conditions.
