# Mines-Ponts PSI — Sciences industrielles 2020 · Corrigé guidé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | GPT-6.2 Astra | max · vitesse non renseignée | non renseignée | — |

## Présentation du sujet

**I — Présentation.** Comment placer une visseuse au-dessus de chaque vis avec moins de 0,05 mm d'erreur et moins de 5 % de dépassement ? Le manipulateur FESTO EXCM-30 a deux coordonnées de translation dans le plan, mais il n'a pas un moteur par direction. Les deux moteurs agissent sur la **même courroie**. Cette particularité explique aussi bien la forme des consignes que la trajectoire de retour en position initiale.

- **Partie II, Q1 à Q8 :** partir des exigences de sauvegarde, compter des longueurs de courroie, puis traduire une trajectoire en ordres moteurs.
- **Partie III, Q9 à Q29 :** tenir compte de l'élasticité, passer des lois mécaniques aux blocs, puis régler deux boucles imbriquées. C'est la partie la plus longue ; il faut y distinguer quatre notions : résolution, erreur statique, dépassement et temps de réponse.
- **Partie IV, Q30 à Q32 :** passer du montage physique au graphe des liaisons et expliquer le coût géométrique d'un guidage rigide.
- **Partie V, Q33 à Q37 :** calculer ce que l'outil fait subir au chariot en mouvement. L'enjeu principal est de choisir le système isolé et de conserver les signes des bras de levier.

**Organisation des 4 h, sans calculatrice.** Réserver environ la moitié du temps à la partie III. Si une identification graphique bloque, conserver les deux paramètres de la fonction de transfert sous forme littérale : le réglage entier peut se poursuivre. Les Q4, Q19 et Q30 à Q33 sont des points d'entrée courts. Garder quelques minutes pour vérifier les unités et comparer chaque résultat au **bon** seuil : 30 ms pour la vitesse, 2 s pour un transfert complet.

Dans cette version texte, le fascicule d'annexes, les figures du document-réponse et plusieurs tracés ne sont pas disponibles. Le guide indique où effectuer chaque lecture et sépare ce qu'on peut calculer de ce qu'une graduation seule ne prouve pas.

## Partie II — Établissement de la logique de commande

**II.1 et II.2 — Processus normal et mode de sauvegarde.** Une garde décide *quand changer d'état*. Une action décide *quoi commander dans cet état*. Cette distinction suffit pour traiter séparément les deux premières questions.

### Q1
> [!INDICATION]
> Pour chaque phrase du cahier des charges, identifier l'état actif avant l'événement, la condition observable et l'état qui doit devenir actif.

#### Solution

Le défaut interrompt le fonctionnement qui aurait dû continuer. Il faut donc deux transitions entrantes, ou leur équivalent si les deux modes sont regroupés dans un état composite :

| Origine | Condition | Destination |
|---|---|---|
| Mode manuel | `dysfonc = 1` | Mode_sauvegarde |
| Mode automatique | `dysfonc = 1` | Mode_sauvegarde |
| Mode_sauvegarde | `outil_haut = 1` | Retour en PI |

Si une transition normale est envisageable en même temps que le défaut, c'est la transition de sauvegarde qui doit l'emporter. À la sortie, ce qui rend possible le mouvement dans le plan est **la confirmation de position haute**. Exiger en plus l'effacement du défaut modifierait le cahier des charges.

### Q2
> [!INDICATION]
> Séparer le réglage qui peut être mémorisé dès l'entrée et l'ordre mécanique qui doit durer jusqu'à la réponse du capteur.

#### Solution

Une écriture d'état possible, sans préjuger des noms de sorties du tableau T1, est :

- **Entrée :** imposer le profil de vitesse de valeur constante `v_mini`.
- **Pendant l'état :** activer la remontée de l'outil tant que `outil_haut` est faux.
- **Fin :** lorsque `outil_haut` devient vrai, cesser la commande de remontée et laisser la transition vers `Retour en PI` s'effectuer.

Le déplacement de retour ne fait pas partie de l'action de remontée. Les séparer empêche un déplacement latéral alors que la visseuse n'est pas encore dégagée.

**II.3.1 — Modèle géométrique direct.** Pour cette partie seulement, la courroie est inextensible. Sa longueur matérielle totale ne change pas ; un moteur peut néanmoins faire entrer de la courroie dans une portion du circuit et en faire sortir ailleurs.

### Q3
> [!INDICATION]
> Suivre le trajet depuis le point d'attache sur le chariot jusqu'au contact avec la poulie motrice. Quels brins de longueur variable rencontre-t-on ?

> [!INDICATION]
> Au point de tangence, comparer le déplacement périphérique de la poulie à la longueur fournie au trajet étudié. Écrire le sens positif choisi avant l'équation.

#### Solution

Côté A, le trajet arrivant en D a pour longueur $\ell_1=x_1+y_1+\text{constante}$. Bloquer $P_2$ évite tout débit au second contact moteur. En tournant de $\Delta\theta_1$, $P_1$ fait défiler une longueur de valeur absolue $R_P|\Delta\theta_1|$. Il n'y a pas le facteur 2 que l'on rencontrerait en comptant deux brins d'un palan : ici on compte **ce qui traverse un seul contact moteur**.

Pour expliciter les sens malgré l'absence de l'annexe 1, notons $\sigma_1=+1$ si la flèche positive de $P_1$ débite de D vers le trajet menant à A, et $-1$ si elle en reprend. Définissons $\sigma_2$ de même pour le trajet de I vers L. En posant $q_i=\sigma_i\Delta\theta_i$, on compte donc chaque rotation positivement lorsqu'elle augmente la longueur servie de son côté. Il vient :

$$\begin{aligned}
\Delta \ell_1=\Delta x_1+\Delta y_1&=R_P q_1,\\
\Delta \ell_2=\Delta x_2+\Delta y_2&=R_P q_2.
\end{aligned}$$

La seconde équation se construit en bloquant $P_1$ et en faisant tourner $P_2$. Sans glissement, ces relations de débit restent vraies lorsque les deux moteurs tournent ensemble.

> [!METHODE]
> Sur un schéma orienté, dessiner la vitesse tangentielle au contact, non une flèche au centre de la poulie. On voit alors immédiatement si le moteur fournit de la longueur au trajet choisi ou en retire.

### Q4
> [!INDICATION]
> Écrire chaque contrainte à l'instant initial et à l'instant final, puis soustraire.

#### Solution

Une distance totale fixée par le bâti a une variation nulle. Deux longueurs identiques dans toutes les configurations ont également des variations identiques. D'où les quatre équations :

$$\begin{aligned}
\Delta x_1+\Delta x_3&=0,\\
\Delta y_1+\Delta y_2&=0,\\
\Delta x_1&=\Delta x_2,\\
\Delta x_3&=\Delta x_4.
\end{aligned}$$

Conséquence utile : augmenter $y_2$ raccourcit $y_1$ de la même distance. Il ne faut donc pas remplacer $\Delta y_1$ par $+\Delta y_2$ dans l'équation du premier moteur.

### Q5
> [!INDICATION]
> Garder seulement les inconnues demandées, puis chercher une combinaison des deux équations qui élimine une inconnue à la fois.

#### Solution

Dans le trajet côté A, $x_1$ varie comme $x_2$, alors que $y_1$ varie à l'opposé de $y_2$. Côté L, les deux coordonnées interviennent avec le signe plus :

$$\begin{aligned}
\Delta x_2-\Delta y_2&=R_P q_1,\\
\Delta x_2+\Delta y_2&=R_P q_2.
\end{aligned}$$

Additionner les lignes isole la variation longitudinale ; retrancher la première de la seconde isole la variation transversale. Le résultat est :

$$\begin{pmatrix}\Delta x_2\\ \Delta y_2\end{pmatrix}
=\frac{R_P}{2}
\begin{pmatrix}1&1\\-1&1\end{pmatrix}
\begin{pmatrix}\sigma_1\Delta\theta_1\\ \sigma_2\Delta\theta_2\end{pmatrix}.$$

Ainsi, si seul le second moteur débite, les deux coordonnées augmentent également : le mouvement obtenu est diagonal. Cette vérification sera directement utilisable pour le retour en PI.

### Q6
> [!INDICATION]
> Le modèle inverse reçoit des longueurs et rend des angles. Repartir des relations de débit plutôt que d'inverser formellement une matrice.

#### Solution

**II.3.2 — Modèle géométrique inverse.** La différence des déplacements demandés indique la quantité à fournir côté A ; leur somme indique la quantité à fournir côté L. On divise par le rayon et on revient aux sens de rotation repérés :

$$\boxed{\Delta\theta_1=\sigma_1\frac{\Delta x_2-\Delta y_2}{R_P}}$$

$$\boxed{\Delta\theta_2=\sigma_2\frac{\Delta x_2+\Delta y_2}{R_P}}$$

Le rayon doit être exprimé dans la même unité de longueur que les déplacements. Le résultat est alors en radians, pas en tours.

### Q7
> [!INDICATION]
> Annuler la variation transversale dans le modèle inverse et comparer les débits nécessaires des deux côtés.

#### Solution

Pour un mouvement longitudinal, on obtient $q_1=q_2=\Delta x_2/R_P$. Si $x_2$ augmente, **$M_1$ fournit de la courroie vers A et $M_2$ en fournit vers L**. Si $x_2$ diminue, les deux la reprennent. Aucun des moteurs ne reste bloqué.

En signes angulaires, pour $\Delta x_2>0$, les sens sont $\sigma_1$ pour le premier et $\sigma_2$ pour le second. Par exemple, pour des tangences en miroir avec le même axe positif vu de dessus, les sens de rotation sont opposés : si $P_1$ débite en tournant dans le sens positif, c'est le sens négatif qu'il faut à $P_2$. C'est le **même signe de débit**, et non nécessairement le même signe angulaire, qu'impose le mouvement longitudinal.

**II.4 — Retour en position initiale**

### Q8
> [!INDICATION]
> Traduire les trois segments possibles de trajectoire en variations : diagonale vers le coin, puis éventuellement mouvement parallèle à l'un des deux côtés.

> [!INDICATION]
> Construire la décision avec deux tests indépendants de fin de course. Que doit-il se passer si les deux sont déjà vrais ?

#### Solution

Sur la diagonale de retour, $\Delta x_2=\Delta y_2<0$. Le premier moteur n'a donc aucune longueur à débiter ni à reprendre. Le second doit reprendre la somme des deux diminutions. Dès qu'une limite est atteinte, on conserve une coordonnée et on diminue seulement l'autre.

On note « + débit » le sens qui fournit de la longueur au trajet de Q3, et « − débit » celui qui en retire. À chaque passage dans l'algorigramme :

| `x_mini` atteint ? | `y_mini` atteint ? | $M_1$ | $M_2$ | Suite |
|---|---|---|---|---|
| Non | Non | Bloqué | − débit | Poursuivre la diagonale et retester |
| Oui | Non | + débit | − débit | Longer le bord à $x_2$ fixé et retester |
| Non | Oui | − débit | − débit | Longer le bord à $y_2$ fixé et retester |
| Oui | Oui | Bloqué | Bloqué | Terminer |

Les sens électriques correspondants s'obtiennent en multipliant les signes de débit par $\sigma_i$. Comme les vitesses absolues disponibles sont égales, les deux commandes du mouvement le long d'un bord ont bien les amplitudes relatives requises. L'ordre des tests n'impose pas que l'un des deux bords soit toujours rencontré le premier.

## Partie III — Commande des axes du manipulateur

L'axe transversal est maintenant immobilisé et l'on étudie un axe longitudinal équivalent. On change d'hypothèse : la différence entre le déplacement imposé côté moteur et le déplacement réel de la masse est précisément ce que le modèle élastique doit conserver.

**III.1.1 — Détermination de la raideur équivalente**

### Q9
> [!INDICATION]
> Quel point représente la charge ? Par rapport à quel solide sa position est-elle demandée ? Distinguer la liaison mécanique de la sortie d'information du capteur.

#### Solution

Il faut compléter la chaîne de mesure sur le **nœud de translation K**, solidaire de E. Le montage fonctionnel est le suivant :

| Élément | Connexion ou fonction |
|---|---|
| Masse en translation $M_t$ | Attachée en K, au côté charge du réseau de courroie |
| Capteur de position en translation | Port mobile en K ; référence au bâti 0 pour une mesure relative |
| Sortie de mesure | Sélectionner la position, pas la vitesse ni l'effort |
| Afficheur temporel | Alimenté par la sortie du capteur, après conversion de signal si nécessaire |

Dans la représentation équivalente, l'autre côté du ressort est le point de déplacement imposé $x_c$. Un capteur entre **les deux extrémités du ressort** mesurerait son allongement ; un capteur côté poulie mesurerait l'entrée. Aucun des deux branchements ne répondrait à la question. Le nom graphique exact des blocs dépend de la palette de l'annexe 3.

### Q10
> [!INDICATION]
> Se placer après la fin de l'excitation : quel mouvement peut encore effectuer une masse attachée à l'extrémité d'un ressort dont l'autre extrémité est immobilisée ?

> [!INDICATION]
> Mesurer le temps séparant deux événements de même phase. Si plusieurs oscillations sont visibles, utiliser toute leur durée.

#### Solution

La rampe commence à 10 ms et dure 25 ms. Après 35 ms, la position $x_c$ de l'extrémité motrice est constante. Pour la charge, le bilan est :

$$M_t\ddot x=K_{\rm eq}(x_c-x).$$

En introduisant $y=x-x_c$ sur cet intervalle, on reconnaît un oscillateur libre non amorti, de pulsation $\omega_0=\sqrt{K_{\rm eq}/M_t}$. La période est $T=2\pi/\omega_0$. Sur la figure 9, si $j$ intervalles séparent deux maxima bien identifiés, on prend leur différence d'abscisses divisée par $j$. Finalement :

$$\boxed{K_{\rm eq}=M_t\left(\frac{2\pi}{T}\right)^2}$$

Pour $M_t=1\ \mathrm{kg}$, une lecture $T_{\rm ms}$ en millisecondes donnerait $3{,}95\times10^7/T_{\rm ms}^2$ en $\mathrm{N\,m^{-1}}$. La figure extraite ne contient pas les oscillations à mesurer.

> [!PIEGE]
> Deux extrema successifs de signes opposés sont séparés d'une demi-période. La durée de la rampe, elle, est une donnée d'entrée : ce n'est ni une période ni une demi-période mesurée.

**III.1.2 — Modèle de connaissance mécanique.** On utilise le référentiel galiléen du bâti, le mouvement autour d'un équilibre et des conditions initiales nulles pour les fonctions de transfert.

### Q11
> [!INDICATION]
> Isoler tout ce qui tourne rigidement avec le rotor. Projeter le moment dynamique sur l'axe du pivot pour éliminer ses réactions idéales.

#### Solution

Le système isolé est $\{\mathrm{RM},\mathrm{PM}\}$, d'inertie totale $J_R$ autour de l'axe en D. Retenons comme sens positif du moteur celui qui donne $v_c=R_P\omega_m$ dans ce modèle d'axe. Le moteur fournit le couple $c_m$. Les dissipations ramenées à cet axe s'opposent à la vitesse, d'où $-f_1\omega_m$. Enfin, une force tangentielle de module $|t_c|$ a pour bras de levier le rayon $R_P$ ; la courroie renvoie au moteur un couple résistant $-R_P t_c$. Le pivot est idéal en dehors du frottement déjà modélisé.

Le théorème du moment dynamique conduit à :

$$\begin{aligned}
J_R\dot\omega_m&=c_m-R_Pt_c-f_1\omega_m,\\
(J_Rp+f_1)\Omega_m&=C_m-R_PT_c.
\end{aligned}$$

On lit **$B_1(p)=1/(J_Rp+f_1)$** entre le couple net au sommateur et la vitesse angulaire ; **$B_3=R_P$** transforme la tension résultante de la courroie en couple de retour. Le signe moins est **déjà** inscrit au sommateur. Dans la chaîne directe, $B_2=R_P$ convertit la vitesse angulaire en vitesse tangentielle.

> [!METHODE]
> Le même rayon intervient une fois pour convertir une vitesse et une fois pour convertir un effort. Contrôle de puissance au contact : $(R_Pt_c)\omega_m=t_c v_c$.

### Q12
> [!INDICATION]
> Un ressort lie force et déplacement relatif. Vérifier si le sommateur qui précède le bloc travaille en déplacements ou en vitesses.

#### Solution

La force croît lorsque l'extrémité motrice avance plus que la charge : $t_c=K_{\rm eq}(x_c-x)$. Or le sommateur calcule $v_c-v_x$. Il faut donc intégrer cette différence pour former l'allongement incrémental, puis multiplier par la raideur :

$$T_c(p)=\frac{K_{\rm eq}}{p}\bigl[V_c(p)-V_x(p)\bigr].$$

Ainsi **$B_4(p)=K_{\rm eq}/p$**. La raideur seule serait correcte entre des déplacements et une force, mais non entre des vitesses et une force.

### Q13
> [!INDICATION]
> Isoler maintenant la masse qui se translate. Identifier les seules actions gardant une projection non nulle dans la direction du déplacement.

#### Solution

E regroupe la traverse, le chariot et sa charge ; leur masse totale dans ce modèle est $M_t$. Sur l'axe horizontal libre du guidage, la courroie exerce $+t_c$, et le frottement visqueux de glissière $-f_2v_x$. Le poids et les réactions idéales du guidage n'entraînent pas E dans cette direction. Le théorème de la résultante dynamique et sa transformée donnent :

$$\begin{aligned}
M_t\dot v_x&=t_c-f_2v_x,\\
(M_t p+f_2)V_x&=T_c.
\end{aligned}$$

D'où **$B_5(p)=1/(M_t p+f_2)$**. L'analogie avec $B_1$ porte sur la forme, pas sur les unités : masse et force remplacent inertie axiale et couple.

### Q14
> [!INDICATION]
> Au lieu de déplacer les sommateurs, écrire les trois équations de blocs. Remonter de $V_x$ vers l'entrée afin de n'avoir à éliminer qu'une variable à chaque étape.

#### Solution

Notons $k_e=K_{\rm eq}$ et $R=R_P$. Les inconnues internes utiles sont $T_c$ et $\Omega_m$. Exprimons-les en fonction de la sortie :

$$\begin{aligned}
T_c&=(M_t p+f_2)V_x,\\
R\Omega_m&=V_x+\frac{p}{k_e}T_c.
\end{aligned}$$

Il reste à utiliser $C_m=(J_Rp+f_1)\Omega_m+RT_c$. En multipliant par $Rk_e$, le dénominateur apparaît sans fractions imbriquées :

$$Rk_e C_m=\bigl\{(J_Rp+f_1)[k_e+p(M_t p+f_2)]+R^2 k_e(M_t p+f_2)\bigr\}V_x.$$

Le numérateur de $H=V_x/C_m$ est **$Rk_e$**. En rangeant le dénominateur par puissances croissantes de $p$ :

$$\begin{aligned}
a_0&=k_e(f_1+R^2 f_2),\\
a_1&=k_e(J_R+R^2 M_t)+f_1 f_2,\\
a_2&=J_R f_2+M_t f_1,\\
a_3&=J_R M_t.
\end{aligned}$$

> [!METHODE]
> Contrôle indépendant du terme constant : à vitesse uniforme, les deux extrémités du ressort ont la même vitesse. Le moteur équilibre les deux frottements et l'on doit retrouver $H(0)=R/(f_1+R^2 f_2)$, sans raideur dans le résultat.

### Q15
> [!INDICATION]
> Pour remplacer trois facteurs du premier degré par un seul, comparer les positions des pôles à l'échelle de pulsation que l'on veut conserver.

#### Solution

En notant $p_r$ le pôle réel et $p_+,p_-$ les pôles conjugués, la fonction sans zéro fini s'écrit :

$$H(p)=\frac{H(0)}{(1-p/p_r)(1-p/p_+)(1-p/p_-)}.$$

Sur le lieu des pôles, il faut contrôler que le pôle réel est dans le demi-plan gauche et que la paire élastique stable est à une échelle de pulsation très supérieure à $|p_r|$. Alors, dans la bande utile du mode lent, $p/p_+$ et $p/p_-$ sont petits. Les deux derniers facteurs peuvent être remplacés par 1 :

$$\boxed{H_a(p)=\frac{H(0)}{1+\tau p}},\qquad \tau=-\frac{1}{p_r}.$$

La figure 11 ne permet pas ici de mesurer la séparation. Il s'agit d'une **approximation de basse fréquence**. Une grande partie imaginaire traduit une oscillation rapide ; ce n'est pas, à elle seule, la preuve que cette oscillation s'amortit vite. C'est la partie réelle qui commande la décroissance de son enveloppe.

### Q16
> [!INDICATION]
> Dans la fraction de Q14, rechercher les termes qui subsistent après normalisation par la raideur. Interpréter ensuite l'inertie et le frottement obtenus.

#### Solution

Après division par $k_e$, le premier terme du dénominateur est $(J_Rp+f_1)[1+p(M_t p+f_2)/k_e]$. Pour une grande raideur et à $p$ fixé, le terme en $1/k_e$ disparaît. Le second terme est $R_P^2(M_t p+f_2)$. Ainsi :

$$H_a(p)=\frac{R_P}{(J_R+R_P^2 M_t)p+f_1+R_P^2 f_2}.$$

La masse en translation se ramène à une inertie $R_P^2 M_t$ sur l'axe moteur. De même, le frottement de translation devient $R_P^2 f_2$. On en déduit :

$$\begin{aligned}
K&=\frac{R_P}{f_1+R_P^2 f_2},\\
\tau&=\frac{J_R+R_P^2 M_t}{f_1+R_P^2 f_2}.
\end{aligned}$$

**III.1.3 — Conclusion partielle.** L'indépendance vis-à-vis de $K_{\rm eq}$ concerne la dynamique réduite. Elle ne permet pas de supprimer l'élasticité dans une étude portant précisément sur des oscillations ou un dépassement.

**III.2.1 à III.2.3 — Principe de commande, modèle simplifié et précision.** Le modèle de vitesse est désormais celui de l'ensemble commande–moteur–charge alimenté en tension. Ne pas lui ajouter une seconde fois la fonction mécanique $H$ de Q14.

### Q17
> [!INDICATION]
> Compter les événements détectés pendant une période de la piste A, puis convertir le résultat par tour en résultat par radian.

#### Solution

Un motif fournit un front montant et un front descendant de A. Sur la même période, B fournit deux autres fronts ; le décalage d'un quart de pas permet de les distinguer et de déterminer le sens. Avec $n$ fentes sur chaque piste, on obtient donc $4n$ points par tour :

$$\boxed{K_{\rm pos}=\frac{4n}{2\pi}\ \mathrm{pt\,rad^{-1}}}$$

Le nombre $n$ n'est pas lisible dans l'extraction. Le top zéro marque un tour de référence. Les **2 000 micro-pas** donnés par ailleurs décrivent la commande du moteur et ne donnent pas à eux seuls le nombre de fentes du codeur.

### Q18
> [!INDICATION]
> Imaginer que la traverse est exactement à la position demandée. Quelles valeurs doivent alors coïncider à l'entrée du comparateur ?

#### Solution

Si $X=X_{\rm cons}$, le comparateur ne doit demander aucune correction. L'entrée de consigne doit donc être transformée en **points de codeur**. Dans le modèle longitudinal, une rotation $\Theta_m$ déplace la charge de $R_P\Theta_m$, et le codeur indique $K_{\rm pos}\Theta_m$. On impose :

$$K_a X_{\rm cons}=K_{\rm pos}\frac{X_{\rm cons}}{R_P}.$$

Ainsi $K_a=K_{\rm pos}/R_P$. Avec le rayon de 5 mm et le nombre $n$ de fentes par piste :

$$\boxed{K_a=\frac{2n}{5\pi}\ \mathrm{pt\,mm^{-1}}}$$

Si la position est saisie en mètres, la valeur numérique de ce gain est mille fois plus grande. L'adaptateur réalise une conversion d'unités ; ce n'est pas le gain du correcteur de position à régler en Q26.

### Q19
> [!INDICATION]
> Oublier provisoirement le codeur. Quelle fraction de la circonférence primitive correspond à une impulsion de micro-pas ?

#### Solution

Un tour complet fait avancer la courroie de $2\pi R_P$ et nécessite $N_{\rm pas}=2\,000$ pas de commande. Sur l'axe équivalent, l'incrément de translation est donc :

$$\delta x=\frac{2\pi\times5}{2\,000}\ \mathrm{mm}\simeq0{,}0157\ \mathrm{mm}.$$

Pour une cible arrondie au micro-pas le plus proche, la contribution maximale de l'arrondi est environ $0{,}0079\ \mathrm{mm}$. Même en prenant l'incrément entier comme estimation de la précision, **le seuil de $0{,}05\ \mathrm{mm}$ est respecté par la résolution moteur**.

> [!PIEGE]
> Une résolution fine ne prouve pas que la cible est effectivement atteinte : perte de pas, erreur de mesure ou déformation mécanique sont d'autres sources d'écart.

**III.2.4 — Réglage de la boucle tachymétrique**

### Q20
> [!INDICATION]
> Ramener la comparaison en unités de vitesse et utiliser la fonction de transfert de l'écart, non celle de la sortie.

#### Solution

Notons $L_\Omega(p)$ le gain de boucle et $g_\Omega=L_\Omega(0)$ sans correction. Avec des gains de consigne et de mesure accordés, $K_b=K_{\rm vit}$, on peut travailler avec un retour unitaire en $\mathrm{rad\,s^{-1}}$. Pour le correcteur unitaire, $g_\Omega$ inclut le produit $K_m K_{\rm vit}$ ; c'est le gain de la chaîne **complète** ramenée au comparateur. L'écart physique à une consigne $\Omega_{\rm cons}$ vérifie :

$$E_\Omega(p)=\frac{\Omega_{\rm cons}(p)}{1+L_\Omega(p)}.$$

Pour un échelon unitaire et une boucle stable, multiplier par $p$ et faire tendre $p$ vers zéro donne :

$$\boxed{\varepsilon_{\Omega,\infty}=\frac{1}{1+g_\Omega}\ \mathrm{rad\,s^{-1}}}$$

Si l'on écrit l'écart électrique ou numérique au comparateur avant de revenir en vitesse, il faut le multiplier par le gain d'acquisition correspondant. Faute de valeur lisible de la chaîne réduite de la figure 15, on ne chiffre pas $g_\Omega$ à partir du seul gain dimensionné $K_m=0{,}25\ \mathrm{rad\,s^{-1}\,V^{-1}}$. Le point décisif est que $g_\Omega$ est fini : **l'écart statique n'est pas nul**.

### Q21
> [!INDICATION]
> Rechercher ce que devient le gain de boucle lorsque la pulsation tend vers zéro après introduction du correcteur proposé.

#### Solution

Le correcteur proportionnel-intégral a pour expression :

$$C_\Omega(p)=K_{\rm cor}\frac{1+T_i p}{T_i p}.$$

Il ajoute un pôle en zéro à la boucle ouverte. Avec $K_{\rm cor}>0$ et un procédé de gain continu non nul, le gain de boucle tend maintenant vers l'infini en continu. Pour une boucle fermée stable, le facteur de sensibilité $1/(1+L_\Omega)$ tend donc vers zéro : **la vitesse suit sans erreur permanente une consigne constante**.

L'action intégrale corrige ainsi le défaut précis de Q20. Le choix du gain n'est pas pour autant terminé : un bon résultat en régime permanent ne dit rien du temps nécessaire pour l'atteindre.

### Q22
> [!INDICATION]
> Transformer les 5 % en une bande exprimée en unités de l'ordonnée. Le temps à retenir est lié à la dernière sortie de cette bande.

#### Solution

La consigne vaut $20\ \mathrm{rad\,s^{-1}}$, donc la demi-largeur du couloir à 5 % vaut $1\ \mathrm{rad\,s^{-1}}$. Tracer $y=19$, $y=21$ et $t=0{,}030\ \mathrm{s}$. Pour chaque gain proposé sur R4 :

1. vérifier que la courbe converge bien vers 20 ;
2. repérer le premier instant à partir duquel **toute la suite de la réponse** est dans le couloir ;
3. retenir le gain si cet instant est au plus 30 ms.

Une réponse peut franchir très tôt la valeur 20 et néanmoins ne pas convenir à cause d'une oscillation tardive. Inversement, le dépassement maximal de 5 % spécifié pour la **position** n'est pas une interdiction de toute sortie du couloir de **vitesse** avant 30 ms. La sélection nominative des gains nécessite R4.

**III.2.5 — Réglage de la boucle de position.** La boucle intérieure est supposée réglée. On cherche maintenant une fonction de transfert externe, en utilisant le Bode en boucle **ouverte** et la réponse indicielle en boucle **fermée**.

### Q23
> [!INDICATION]
> Associer la pente à basse fréquence au passage de la vitesse à la position. Compter ensuite la variation de pente à la cassure.

> [!INDICATION]
> Pour chiffrer le modèle, relever une pulsation de cassure et un seul point sur l'asymptote basse fréquence. Un point sur la courbe réelle près de la cassure n'est pas un point de cette droite.

#### Solution

La position est l'intégrale de la vitesse. Si le transitoire de vitesse est représenté sur la bande étudiée par un pôle supplémentaire, la boucle ouverte du modèle conduisant au second ordre de l'énoncé prend la forme :

$$H_{{\rm bo},\theta}(p)=\frac{A}{p(1+\tau_b p)}.$$

Pour identifier $A$ et $\tau_b$ sur R5 :

| Zone | Gain asymptotique en dB | Pente |
|---|---|---|
| $\omega<1/\tau_b$ | $20\log_{10}(A/\omega)$ | $-20\ \mathrm{dB/décade}$ |
| $\omega>1/\tau_b$ | $20\log_{10}[A/(\tau_b\omega^2)]$ | $-40\ \mathrm{dB/décade}$ |

La pulsation d'intersection donne $\tau_b=1/\omega_b$. En lisant $G_\ell$ sur la première droite à $\omega_\ell$, on déduit $A=\omega_\ell10^{G_\ell/20}$. Autre construction : prolonger cette droite jusqu'à 0 dB ; son intersection donne directement $\omega=A$. Ce n'est pas nécessairement le passage à 0 dB de la **courbe réelle**.

La phase réelle est $-90^\circ-\arctan(\tau_b\omega)$. Pour le tracé approché, elle part de $-90^\circ$, passe à $-135^\circ$ à la cassure et tend vers $-180^\circ$. R5 n'étant pas reproduite, rien dans la seule liste des approximations de racines et de logarithmes ne fixe les deux paramètres numériques.

### Q24
> [!INDICATION]
> Fermer la boucle dans des unités cohérentes, puis diviser numérateur et dénominateur par le terme constant du dénominateur.

#### Solution

L'adaptateur de Q18 rend la rétroaction équivalente à un retour unitaire pour le transfert de la position demandée à la position obtenue. D'où :

$$\begin{aligned}
H_{{\rm bf},\theta}(p)
&=\frac{H_{{\rm bo},\theta}(p)}{1+H_{{\rm bo},\theta}(p)}\\
&=\frac{1}{1+p/A+(\tau_b/A)p^2}.
\end{aligned}$$

On compare le dénominateur à $1+2\xi p/\omega_n+p^2/\omega_n^2$. En commençant par le coefficient de $p^2$, puis en utilisant celui de $p$, on trouve :

$$\begin{aligned}
K_{\rm bf}&=1,\\
\omega_n&=\sqrt{A/\tau_b},\\
\xi&=\frac{1}{2\sqrt{A\tau_b}}.
\end{aligned}$$

La pulsation propre s'exprime en $\mathrm{rad\,s^{-1}}$ et l'amortissement est sans dimension. La cassure $1/\tau_b$ du Bode ouvert et la pulsation propre de la boucle fermée sont deux grandeurs différentes. Leur évaluation numérique demande les lectures de Q23.

### Q25
> [!INDICATION]
> Sur l'abaque d'un second ordre, c'est l'amortissement qui détermine le dépassement relatif. Distinguer l'ordonnée du premier pic de la hauteur dont il dépasse la valeur finale.

#### Solution

Pour $\xi\ge1$, le modèle à numérateur constant répond sans dépassement. Pour $0<\xi<1$, la lecture de R6 peut être remplacée par la relation du second ordre :

$$d_1=\exp\!\left(-\frac{\pi\xi}{\sqrt{1-\xi^2}}\right).$$

Le maximum d'une réponse à un échelon unitaire est ici $1+d_1$, puisque le gain statique vaut 1. En insérant Q24, on obtient $d_1=\exp[-\pi/\sqrt{4A\tau_b-1}]$ dans le domaine oscillant.

Pour tester les 5 %, la valeur limite d'amortissement résout $d_1=1/20$. En prenant le logarithme puis en isolant $\xi$, on trouve :

$$\boxed{\xi_5=\frac{\ln 20}{\sqrt{\pi^2+\ln^2 20}}\simeq0{,}690}$$

Le dépassement décroît lorsque $\xi$ augmente. **La boucle non corrigée satisfait l'exigence si $\xi>\xi_5$, soit $A\tau_b<1/(4\xi_5^2)$.** Pour déclarer effectivement conforme ou non la boucle de R5, il manque sa calibration. L'abaque du second ordre seul ne la remplace pas.

### Q26
> [!INDICATION]
> Introduire le gain proportionnel dans la boucle ouverte avant de refermer. Le terme en $p$ du polynôme non normalisé change-t-il ?

#### Solution

Notons $k=K_{\rm cor}$ le gain du correcteur **de position**. La boucle ouverte corrigée a pour numérateur $kA$. La fermeture donne :

$$\boxed{H_{{\rm bf},\theta{\rm\,cor}}(p)=\frac{kA}{\tau_b p^2+p+kA}}$$

Le gain statique reste unitaire. En revanche, la pulsation propre devient $\sqrt{kA/\tau_b}$ et l'amortissement $\xi_k=1/(2\sqrt{kA\tau_b})$. Augmenter $k$ élève la pulsation propre mais **diminue l'amortissement**. Appliquer la condition de Q25 donne :

$$\boxed{0<k<k_{\rm lim},\qquad k_{\rm lim}=\frac{1}{4\xi_5^2 A\tau_b}}$$

Numériquement, le produit limite $k_{\rm lim}A\tau_b$ vaut environ $0{,}525$ ; le gain lui-même dépend de R5. Pour un tracé à la précision de l'abaque, prendre un amortissement de $0{,}70$ est un choix du côté conforme.

> [!PIEGE]
> Avec l'inégalité stricte « dépassement < 5 % », le gain calculé pour exactement 5 % est une borne supérieure. Arrondir un réglage vers le haut peut faire franchir la limite.

### Q27
> [!INDICATION]
> Examiner séparément ce que fait une multiplication par une constante positive sur le module en décibels et sur l'argument complexe.

#### Solution

À toute pulsation, le module est multiplié par $k$. Sur R5, reporter donc en couleur les deux asymptotes de Q23 décalées verticalement de $20\log_{10}k$ dB. Si $k<1$, ce décalage est vers le bas. Le premier segment garde sa pente de $-20\ \mathrm{dB/décade}$, le second celle de $-40\ \mathrm{dB/décade}$ ; ils se rejoignent toujours à $1/\tau_b$.

Pour positionner la courbe réelle de gain, on peut utiliser :

$$G_{\rm cor}(\omega)=20\log_{10}\!\left(\frac{kA}{\omega}\right)-10\log_{10}\!\left[1+(\tau_b\omega)^2\right].$$

À la cassure, cette courbe est environ 3 dB sous l'intersection. Le correcteur n'apporte aucun déphasage : **la courbe de phase corrigée se superpose à l'ancienne**. Dans la construction linéaire usuelle, la transition de phase est dessinée de $\omega_b/10$ à $10\omega_b$, avec passage par $-135^\circ$ à $\omega_b$.

### Q28
> [!INDICATION]
> D'abord démontrer la stabilité sur le polynôme caractéristique. Ensuite seulement, rechercher les deux croisements qui définissent les marges sur les courbes réelles.

> [!INDICATION]
> Pour obtenir une estimation même sans échelle de fréquences, utiliser la pulsation réduite $u=\tau_b\omega$ et le produit limite déterminé en Q26.

#### Solution

La stabilité demandée est celle de la boucle **fermée**. Les racines du dénominateur sont :

$$p_{1,2}=\frac{-1\pm\sqrt{1-4\tau_b kA}}{2\tau_b}.$$

Si elles sont complexes, leur partie réelle est $-1/(2\tau_b)<0$. Si elles sont réelles, la racine carrée est strictement inférieure à 1 pour $kA>0$, donc les deux racines sont négatives. La stabilité est ainsi établie même si le gain est trop grand pour respecter le dépassement.

**Marge de gain.** La phase ouverte réelle tend vers $-180^\circ$ sans atteindre cette valeur à fréquence finie. Il n'y a donc pas de croisement de phase donnant une marge finie : **$M_G=+\infty$** dans ce modèle.

**Marge de phase.** Lire sur le gain réel l'abscisse $\omega_c$ pour laquelle $G_{\rm cor}=0\ \mathrm{dB}$. À la même abscisse, l'écart entre la phase et $-180^\circ$ est la marge recherchée. Analytiquement, en posant $u_c=\tau_b\omega_c$ :

$$\begin{aligned}
u_c\sqrt{1+u_c^2}&=kA\tau_b,\\
M_\varphi&=90^\circ-\arctan(u_c).
\end{aligned}$$

Au gain limite, le membre droit de la première équation vaut environ $0{,}525$. On en tire $u_c^2=(\sqrt{1+4(0{,}525)^2}-1)/2$, soit $u_c\simeq0{,}475$ et **$M_\varphi\simeq64{,}6^\circ$**. Diminuer $k$ diminue $u_c$ et augmente encore la marge. Les deux critères, au moins 10 dB et au moins $40^\circ$, sont donc vérifiés pour le réglage de Q26. Cette estimation vient du calcul, et non d'une lecture prétendue de R5.

### Q29
> [!INDICATION]
> Faire une vérification par exigence. Demander pour chacune si elle concerne la boucle de position, la boucle de vitesse ou la trajectoire complète de la machine.

#### Solution

Pour $0<k<k_{\rm lim}$ :

| Critère | Justification |
|---|---|
| Erreur statique en position | Le gain fermé vaut 1 et la boucle est stable. Sur un échelon, l'écart permanent du modèle est nul. |
| Finesse de commande | L'incrément de Q19, environ 0,016 mm, est inférieur à 0,05 mm. |
| Dépassement en position | Le gain est choisi pour $\xi_k>\xi_5$. |
| Stabilité et marges | Les racines sont stables et les marges de Q28 dépassent les seuils. |

**III.2.6 — Conclusion partielle.** Un simple correcteur proportionnel **dans la boucle externe** suffit. L'intégrateur qui assure la précision en position existe déjà dans la conversion vitesse–position ; cette justification ne s'appliquait pas à la boucle de vitesse non corrigée. La validation suppose la boucle intérieure réglée conformément à Q22. Démontrer un transfert réel en moins de 2 s demanderait, en plus, la trajectoire et le profil de mouvement.

## Partie IV — Réalisation des guidages en translation du manipulateur

**IV.1 — Modélisation cinématique.** Cette partie demande le modèle des **constituants réellement montés** et pas seulement la mobilité globale de la machine. Remplacer d'emblée les deux patins de traverse par une glissière équivalente ferait perdre l'information nécessaire en Q32.

### Q30
> [!INDICATION]
> Faire un sommet par solide puis une arête par liaison physique modélisée. Deux arêtes peuvent avoir exactement les mêmes sommets.

#### Solution

Le graphe contient les liaisons suivantes :

- **0–1 :** deux arêtes glissières de direction $\vec x$. Les deux patins sont éloignés l'un de l'autre, mais guident la même traverse par rapport au même bâti.
- **1–2 :** une glissière de direction $\vec y$ ; le déplacement du chariot est relatif à la traverse.
- **2–3 :** un encastrement ; l'axe Z embarqué a un support fixé sur le chariot.
- **3–4 :** une glissière de direction $\vec z$ ; le coulisseau porte le corps de la visseuse.
- **4–5 :** un pivot d'axe $(G_5,\vec z)$ ; la broche tourne par rapport au corps.

L'encastrement peut conduire à regrouper 2 et 3 dans une classe d'équivalence cinématique, mais il faut conserver l'interface 2–3 pour la question d'efforts de la partie V.

### Q31
> [!INDICATION]
> Construire la vue spatiale en partant du bâti et non de la visseuse. Repérer sur quelle pièce se trouve le rail de chaque guidage.

#### Solution

Voici la disposition à reporter avec les symboles de glissière dans la vue spatiale R8 :

```text
0, rail latéral gauche (x)  -- patin gauche de 1  \
                                                   traverse rigide 1 (suivant y)
0, rail latéral droit  (x)  -- patin droit de 1   /

rail de 1 (y) -- patin du chariot 2 -- fixation rigide -- porte-outil 3
rail de 3 (z) -- patin du coulisseau 4 et corps de visseuse
```

Les deux rails du bâti sont parallèles et séparés dans la direction transversale. Le rail porté par la traverse est orthogonal aux deux premiers ; le dernier rail est vertical. Les deux occurrences de 0 désignent **le même bâti** et les deux patins latéraux appartiennent au **même solide 1**. Le dessin s'arrête à 4 : contrairement au graphe complet, il ne doit montrer ni le pivot de broche ni les motorisations.

### Q32
> [!INDICATION]
> Comparer le nombre de composantes d'action transmissibles par les deux patins au nombre de contraintes indépendantes imposées au mouvement relatif de 1 par rapport à 0.

#### Solution

**IV.2 — Analyse de la liaison traverse–bâti.** Une glissière spatiale idéale autorise une translation et interdit les cinq autres mouvements élémentaires. Elle peut transmettre cinq composantes d'action. Avec deux glissières en parallèle, on introduit dix inconnues de liaison. Pourtant, les deux glissières étant de même direction, la translation selon $\vec x$ reste possible : le rang des contraintes vaut toujours cinq. Le degré d'hyperstatisme vaut donc :

$$\boxed{h=2\times5-(6-1)=5}$$

Le grand écartement des appuis favorise la rigidité sous les efforts et moments dus à l'outil déporté. En contrepartie, un défaut de parallélisme ou de montage peut imposer des déformations et créer des efforts internes même à faible charge extérieure. La répartition des efforts entre patins ne se calcule pas par la seule statique des solides rigides.

## Partie V — Compatibilité de l'axe Z embarqué avec le manipulateur

**V.1 et V.2 — Du mouvement prescrit à la sollicitation du guidage.** Le constructeur limite des composantes d'effort et de moment **au point $O_2$**. Un bilan au centre de masse ne suffit pas : une accélération de translation peut solliciter le guidage en moment si la charge est déportée.

### Q33
> [!INDICATION]
> Faire tourner mentalement la base transverse autour de l'axe de la broche. Quelles différences entre les directions transverses seraient incompatibles avec la symétrie de révolution ?

#### Solution

La distribution de masse est de révolution autour de $(G_5,\vec z)$. La direction $\vec z$ est principale d'inertie. Dans le plan orthogonal, toutes les directions ont le même moment d'inertie et deux axes orthogonaux sont principaux. Dans la base $\mathcal B_5=(\vec x_5,\vec y_5,\vec z)$, on peut donc écrire :

$$[I(G_5,5)]_{\mathcal B_5}=
\begin{pmatrix}
A_5&0&0\\
0&A_5&0\\
0&0&C_5
\end{pmatrix}.$$

Il n'y a aucune raison de poser $A_5=C_5$ : la symétrie de révolution n'est pas une symétrie sphérique.

### Q34
> [!INDICATION]
> Calculer d'abord le moment dynamique au centre d'inertie, puis transporter le torseur dynamique en $O_2$. Ne pas supposer que le centre d'inertie est immobile.

#### Solution

La vitesse de rotation absolue de la broche est $\omega_z\vec z$ : les liaisons qui la précèdent n'apportent que des translations. Au centre $G_5$, le moment cinétique est $C_5\omega_z\vec z$. Sa norme est constante et sa direction est fixe dans le bâti ; sa dérivée est donc nulle. Il n'y a pas ici de terme gyroscopique transverse.

Cela n'annule que **le moment dynamique au centre**. Comme $G_5$ se trouve sur l'axe de la broche, il accompagne la translation de 4 : son accélération absolue est $a_x\vec x+a_z\vec z$, avec $a_x=\dot v_x$ et $a_z=\dot v_z$. Le transport du moment dynamique donne :

$$\vec\delta(O_2,5/0)=\overrightarrow{O_2G_5}\wedge m_5(a_x\vec x+a_z\vec z).$$

En utilisant $\vec z\wedge\vec x=\vec y$ et $\vec x\wedge\vec z=-\vec y$ :

$$\boxed{\vec\delta(O_2,5/0)\cdot\vec y=m_5(z_5a_x-x_5a_z)}$$

> [!METHODE]
> Le transport du torseur dynamique est valable même en un point $O_2$ mobile. Il évite de traiter à tort le moment dynamique comme la simple dérivée du moment cinétique en un point mobile quelconque.

### Q35
> [!INDICATION]
> Couper le mécanisme à l'interface dont l'action est inconnue. En isolant toutes les pièces situées du même côté de la coupure, quelles actions deviennent internes ?

> [!INDICATION]
> Établir une ligne par solide : accélération horizontale, accélération verticale et bras de levier du poids. Vérifier enfin si le bilan donne l'action demandée ou son opposée.

#### Solution

Isolons $\Sigma=\{3,4,5\}$ dans le référentiel galiléen 0. Les actions entre 3, 4 et 5, y compris les actions d'entraînement internes, ne figurent pas au bilan extérieur. En déplacement, on ne considère pas d'action de contact d'une vis sur l'outil. Il reste **les poids et l'action de 2 sur 3**. L'énoncé demande l'action de **3 sur 2** : son moment projeté intervient donc avec le signe opposé dans le bilan de $\Sigma$.

| Solide | Accélération du centre | Moment dynamique en $O_2$, composante $y$ |
|---|---|---|
| 3 | $a_x\vec x$ | $m_3 z_3 a_x$ |
| 4 | $a_x\vec x+a_z\vec z$ | $m_4(z_4 a_x-x_4a_z)$ |
| 5 | $a_x\vec x+a_z\vec z$ | $m_5(z_5 a_x-x_5a_z)$ |

Pour chaque poids $-m_i g\vec z$, le moment en $O_2$ projeté sur $\vec y$ est $+m_i g x_i$. L'équation scalaire du moment dynamique est donc :

$$-M_{32}+g\sum_{i=3}^{5}m_i x_i
=a_x\sum_{i=3}^{5}m_i z_i-a_z(m_4x_4+m_5x_5).$$

On obtient pour l'action exercée **sur le chariot** :

$$\boxed{M_{32}=g\sum_{i=3}^{5}m_i x_i-a_x\sum_{i=3}^{5}m_i z_i+a_z(m_4x_4+m_5x_5)}$$

Un contrôle consiste à annuler les accélérations : il reste le moment des poids déportés. Un autre consiste à regarder le terme en $a_z$ : il ne doit contenir aucune contribution de 3, qui ne coulisse pas verticalement.

### Q36
> [!INDICATION]
> Comparer les extrémités des droites à la fois au-dessus et au-dessous de zéro. Pour le guidage, une grande ordonnée négative n'est pas une petite sollicitation.

#### Solution

Sur la figure originale, il faut repérer l'extrémité **la plus éloignée de l'axe $M_{32}=0$**, relever son abscisse $a_x$, puis identifier $a_z$ à l'aide de la légende de la droite. On rend la valeur signée de $M_{32}$ à ce point, bien que le critère de choix soit sa valeur absolue.

Le caractère affine de Q35 donne une vérification indépendante. Écrivons :

$$M_{32}=C-S_z a_x+B a_z,$$

où $C=g\sum m_i x_i$, $S_z=\sum m_i z_i$ et $B=m_4x_4+m_5x_5$. Pour un intervalle horizontal symétrique et les accélérations verticales de la figure, les valeurs extrêmes sont aux coins : comparer les extrémités horizontales des droites $a_z=-10$ et $a_z=+10\ \mathrm{m\,s^{-2}}$ suffit. Les droites pour $\pm3$ sont intermédiaires. Pour $C\ne0$, on choisit le signe de $a_x$ tel que $-S_z a_x$ soit de même signe que $C$, et celui de $a_z$ tel que $B a_z$ soit aussi de ce signe. Cela donne :

$$|M_{32}|_{\max}=|C|+a_{x,\max}|S_z|+a_{z,\max}|B|.$$

Dans l'extrait, les droites ne sont pas visibles et les bras de levier ne sont pas chiffrés. La graduation $-2{,}5\ \mathrm{N\,m}$, en particulier, **n'est pas une mesure du moment extrême**. On peut en revanche utiliser l'échelle pour un contrôle conservatif à la question suivante.

### Q37
> [!INDICATION]
> Le facteur de charge combine des modules. Calculer l'effort vertical par la résultante dynamique ; quelle fraction de la masse subit effectivement l'accélération verticale ?

> [!INDICATION]
> Si la valeur exacte manque, rechercher si un majorant certain à l'échelle du graphique est déjà suffisamment petit pour décider.

#### Solution

Le poids est celui de **tout** l'ensemble, $m_\Sigma=m_3+m_4+m_5$. Seules les masses de 4 et 5 ont une accélération verticale ; posons $m_{45}=m_4+m_5$. Avec $\vec z$ vers le haut, l'action de 2 sur l'ensemble isolé a pour composante verticale $-Z_{32}$. La résultante dynamique donne :

$$\begin{aligned}
-Z_{32}-m_\Sigma g&=m_{45}a_z,\\
Z_{32}&=-m_\Sigma g-m_{45}a_z.
\end{aligned}$$

Comme $L_{32}=N_{32}=0$, la combinaison des charges se réduit, en unités SI, à :

$$f_v=\frac{|m_\Sigma g+m_{45}a_z|}{100}+\frac{|M_{32}|}{67}.$$

Cette expression s'évalue avec le moment **et** l'accélération verticale du point retenu en Q36. La masse totale d'environ 1 kg n'indique pas, à elle seule, la valeur de $m_{45}$. En revanche, elle la majore. Avec $g=10\ \mathrm{m\,s^{-2}}$ et $|a_z|\le10\ \mathrm{m\,s^{-2}}$, le terme de force vaut au plus $20/100$. Il suffit alors que $|M_{32}|$ reste inférieur à $67(1-0{,}20)=53{,}6\ \mathrm{N\,m}$ pour satisfaire le critère combiné.

L'échelle de la figure 18 va de $-2{,}5$ à $+1{,}5\ \mathrm{N\,m}$. Pour des courbes contenues dans cette fenêtre, on dispose d'une borne bien meilleure :

$$\boxed{f_v\le0{,}20+\frac{2{,}5}{67}<0{,}24<1}$$

**Le poste est compatible du point de vue de cette sollicitation des guidages.** Majorer indépendamment les deux termes reste valable même si leurs maxima ne surviennent pas simultanément. La contrepartie est qu'on obtient une borne de dimensionnement, pas le facteur de charge exact d'un essai.

## Bilan

Trois vérifications permettent de retrouver l'essentiel du sujet :

1. **Suivre un déplacement imposé.** Dans le modèle géométrique, ce qui passe au contact d'une poulie se répartit entre deux coordonnées. Dans le modèle élastique, ce qui n'est pas reproduit immédiatement par la masse devient un allongement de ressort. Les deux raisonnements correspondent à deux hypothèses distinctes.
2. **Suivre un écart de commande.** L'intégration nécessaire à la précision n'est pas placée au même endroit dans les deux boucles. Le PI la fournit en vitesse ; le passage de la vitesse à la position la fournit déjà dans la boucle externe. Le gain proportionnel externe se règle alors sur l'amortissement, et les marges se contrôlent sur la boucle ouverte.
3. **Suivre un effort jusqu'au guidage.** Compter les patins réels pour l'hyperstatisme ; isoler tout l'équipement embarqué pour éliminer les efforts internes ; transporter les moments au point où le constructeur fixe la limite. Une majoration du facteur de charge peut suffire à valider le montage même lorsqu'une lecture fine n'est pas accessible.
