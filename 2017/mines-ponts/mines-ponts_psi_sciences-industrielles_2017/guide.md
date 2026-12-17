# Mines-Ponts PSI — Sciences industrielles 2017 · Corrigé guidé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | GPT-6.2 Astra | max · vitesse non renseignée | non renseignée | — |

## Présentation du sujet

Pourquoi la Twizy ne conserve-t-elle pas la même accélération lorsque le conducteur garde le pied sur l’accélérateur ? Et pourquoi le fonctionnement en génératrice ne remplace-t-il pas les freins ? Le sujet construit les réponses en reliant les grandeurs mesurées sur le véhicule aux grandeurs internes de sa chaîne d’énergie.

| Partie | Questions | Travail principal |
|---|---|---|
| 1. Démarrage | Q1 | Passer d’un diagramme d’état à des signaux temporels |
| 2. Essai routier | Q2–Q5 | Lire des seuils ; intégrer vitesse et courant |
| 3. Moto-réducteur | Q6–Q13 | Construire un modèle longitudinal, puis croiser des contraintes de dimensionnement |
| 4. Accélération | Q14–Q22 | Fermer deux boucles, changer de modèle à la saturation, identifier les réponses |
| 5. Récupération | Q23–Q28 | Introduire le stockage électrique et tester ce que le modèle permet de prédire |

**Gestion des 4 heures.** Une répartition possible est de consacrer 30 min aux parties 1 et 2, 65 min à la partie 3, 80 min à la partie 4, 45 min à la partie 5 et 20 min aux vérifications. Les points délicats sont le lieu d’application de l’effort roue-sol en Q6 et les conditions initiales en Q18–Q20 et Q25. Ne pas bloquer la suite si un calcul manque : l’équation mécanique est rappelée au début de la partie 4 ; le transfert utile en récupération est donné après Q24. Q13, Q14, Q17, Q19 et Q23 se traitent avec peu de calculs.

**Pour travailler sur l’extrait.** Les dents des engrenages, les inerties et les lois de la machine sont lisibles ; les traits de plusieurs courbes ne le sont pas. Un nombre écrit sur un axe n’est pas une mesure. Pour chaque lecture manquante, le corrigé indique le tracé à faire et la grandeur qu’il donnerait.

## 1 — Étude du cycle de démarrage du véhicule

Un état mémorise une situation. Un bouton peut déclencher une transition sans devoir rester appuyé pendant toute la durée du nouvel état.

### Q1
> [!INDICATION]
> Séparer les entrées du conducteur, les voyants associés aux états et l’action « Avancer ».

> [!INDICATION]
> Examiner les gardes à l’instant de chaque demande de changement d’état. Utiliser ensuite la remarque sur la pédale d’accélérateur.

#### Solution

Partir du moteur déjà démarré, avec l’indication GO de disponibilité. Pour chaque front des entrées du document réponse, conserver l’état précédent tant qu’aucune transition sortante n’est franchissable. C’est à ce stade qu’il faut consulter les conditions portées sur l’annexe 2 : position du frein, arrêt du véhicule, position de l’accélérateur ou demande D selon la transition considérée.

Les sorties se placent **après** cette mise à jour :

- en neutre, N est affiché ; après l’engagement de la marche avant, l’affichage passe de N à D ;
- l’affichage de D représente l’état engagé, non la durée de l’impulsion sur D ;
- le voyant de frein à main signale son serrage : pour cette indication, « desserré » vrai correspond à voyant éteint ;
- même en marche avant et avec les sécurités satisfaites, le véhicule ne reçoit l’ordre d’avancer que si la pédale d’accélérateur est enfoncée.

Le texte ne contient ni les transitions détaillées ni les fronts imprimés sur le document réponse. Il ne fixe donc pas les intervalles précis pendant lesquels D ou « Avancer » doivent être à 1.

> [!PIEGE]
> Une condition d’entrée dans un état et une condition d’exécution d’une action dans cet état ne sont pas interchangeables. On peut avoir D affiché et « Avancer » inactif.

## 2 — Vérification des performances annoncées du véhicule

Le même enregistrement donne plusieurs types d’informations. Une performance instantanée se lit avec un maximum, une durée avec deux abscisses, une distance ou une charge avec une aire.

**2.1 — Vérification des exigences de vitesse, d’accélération maxi et de couple maxi disponible du véhicule**

### Q2
> [!INDICATION]
> Identifier les changements de phase sur la vitesse seule. Revenir ensuite à la courbe de courant pour déterminer le sens des échanges.

#### Solution

La fin de la phase 1 est l’instant où la vitesse maximale est atteinte, avant la première décélération. La fin de la phase 2 est le début du palier stabilisé à vitesse plus faible. La fin de la phase 3 est le départ de la dernière décélération. On trace une verticale à chacun de ces trois instants ; l’arrêt termine la phase 4.

Pour le coloriage, on choisit ici le courant positif lorsque la batterie alimente la propulsion. On hachure l’aire entre la trace de courant et l’axe zéro :

- **en rouge**, les portions positives, notamment la traction de la phase 1 et l’alimentation nécessaire au maintien de la vitesse en phase 3 ;
- **en bleu**, les portions négatives, là où la machine restitue de l’énergie pendant les phases 2 et 4 ;
- sans hachure pour un courant nul.

Un ralentissement peut aussi se produire à courant nul, du seul fait des résistances. À l’inverse, un courant positif au palier n’est pas une anomalie : sans lui, la vitesse baisserait. Les changements de signe exacts et les trois abscisses de séparation demandent le tracé CAN.

### Q3
> [!INDICATION]
> Le niveau « 45 km/h » sert à une lecture horizontale ; le maximum de la courbe de vitesse sert à une lecture verticale. Ne pas confondre ces deux opérations.

#### Solution

1. Relever l’ordonnée la plus élevée de la **trace de vitesse**, en km/h : c’est $v_{\max,\mathrm{essai}}$.
2. Tracer l’horizontale à 45 km/h et projeter sur l’axe des temps sa première intersection pendant l’accélération. En retranchant l’instant du départ effectif, on obtient $T_{0-45}$ en secondes.
3. Sur la **trace de couple**, relever le maximum positif $C_{m,\max,\mathrm{essai}}$ en $\mathrm{N\,m}$. Une pointe de courant, même très visible, ne se lit pas comme un couple.

Pour valider les performances, il faut que le véhicule atteigne la vitesse exigée et réalise le 0–45 dans le temps imparti. La valeur 45 km/h donne le seuil du deuxième tracé, pas les trois résultats. Sans les traces de l’annexe 3 et le contenu du diagramme d’exigences, on ne peut fournir ni les valeurs lues ni une déclaration de conformité.

**2.2 — Vérification de l’exigence d’autonomie du véhicule**

### Q4
> [!INDICATION]
> Découper la courbe simplifiée aux changements de pente. Quelle distance parcourt-on sur un segment de vitesse affine ?

#### Solution

Sur le segment $[t_j,t_{j+1}]$, la vitesse moyenne est la demi-somme des vitesses des deux extrémités. On multiplie cette moyenne par la durée du segment : c’est l’aire d’un trapèze, qui devient un rectangle sur un palier ou un triangle pour une rampe partant de zéro.

Si les vitesses sont en km/h, il faut exprimer la durée en heures pour obtenir directement des km. Avec les abscisses en secondes :

$$\boxed{d_{\mathrm{cycle}}=\sum_j\frac{v_j+v_{j+1}}{2}\,\frac{t_{j+1}-t_j}{3600}}$$

Les arrêts apportent une contribution nulle. Les sommets de la **courbe simplifiée de Q4**, et non les graduations de l’enregistrement de Q2, sont les données nécessaires au calcul numérique. Ils ne sont pas lisibles.

> [!METHODE]
> Un contrôle d’unité remplace avantageusement une conversion de mémoire : $(\mathrm{km/h})\times\mathrm h$ donne des km ; $(\mathrm{m/s})\times\mathrm s$ donne des mètres.

### Q5
> [!INDICATION]
> Calculer d’abord ce que coûte un cycle en charge électrique. En déduire combien de cycles identiques une batterie pleine permet d’effectuer.

> [!INDICATION]
> Décider du signe à donner à une aire située du côté de la recharge.

#### Solution

Dans le calcul demandé, le courant tracé représente le prélèvement sur la batterie, positif en décharge. C’est une assimilation du modèle : dans une chaîne réelle munie d’un convertisseur, un courant de phase du moteur n’est pas nécessairement le courant de la batterie. Pour les données simplifiées, on ajoute les aires positives et on retranche les aires de récupération :

$$Q_{\mathrm{cycle}}=\frac{1}{3600}\int_{\mathrm{cycle}}i(t)\,\mathrm dt\qquad\text{(en Ah, pour }t\text{ en s).}$$

Le nombre de cycles équivalents est $105/Q_{\mathrm{cycle}}$ si les 105 Ah sont disponibles. En utilisant la distance de Q4 :

$$\boxed{D_{\mathrm{aut}}=\frac{105\,d_{\mathrm{cycle}}}{Q_{\mathrm{cycle}}}}$$

On comparerait le résultat aux ordres de grandeur d’usage donnés dans l’énoncé : **environ 80 km en éco-conduite, environ 50 km en usage sévère**, à distinguer de l’autonomie annoncée d’environ 100 km. Sans la courbe de courant et celle de Q4, on ne peut choisir un style de conduite.

> [!PIEGE]
> Les 6,1 kWh sont une énergie ; les 105 Ah sont une charge. C’est la seconde donnée qui se divise directement par une aire de courant exprimée en Ah.

## 3 — Choix du moto-réducteur

Le bilan énergétique permet d’éviter le calcul des efforts dans tous les arbres. Il ne dispense pas de calculer la charge normale totale : la résistance au roulement dépend précisément de cette charge.

**3.1 — Choix de l’ensemble moto-réducteur**

**3.1.1 — Équation de mouvement du véhicule**

### Q6
> [!INDICATION]
> Isoler tout le véhicule, rotor compris. Classer le poids, le sol et le moteur de part et d’autre de la frontière du système.

> [!INDICATION]
> Le point de vitesse nulle et le point de moment nul du torseur de contact ne sont pas le même point. Transporter le torseur ou le champ des vitesses avant de calculer la puissance.

#### Solution

Pour le système $S$ constitué du véhicule chargé, dans le référentiel galiléen 0 :

$$
\frac{\mathrm d E_c(S/0)}{\mathrm dt}
=P(\mathrm{Terre}\to S/0)+P(s\to1/0)+P(s\to2/0)
+\sum_{j<\ell}P(j\leftrightarrow\ell).
$$

**Poids et contacts.** En montant la pente, le centre de masse s’élève à la vitesse $v\sin\alpha$. La puissance du poids est donc $-mgv\sin\alpha$. Pour le contact $i$, l’annexe donne un torseur de moment nul en $J_i$ et la condition de roulement en $I_i$. Son moment en $I_i$ vaut :

$$
\vec M_{I_i}(s\to i)
=\mu\vec x_s\times(T_i\vec x_s+N_i\vec z_s)
=-\mu N_i\vec y_0.
$$

En $I_i$, la puissance de la résultante est nulle puisque $\vec V(I_i,i/0)=\vec 0$. Il reste la puissance du moment, soit **$P(s\to i/0)=-\mu N_i\omega_{i0}$**. Le signe négatif convient à une résistance pour le sens de déplacement étudié. On ne rajoute pas de traînée aérodynamique.

**Actions intérieures.** Pour chaque liaison parfaite, la somme des puissances des deux actions réciproques est nulle. Il en va ainsi des guidages et de la transmission idéale. Le moteur, lui, exerce un couple actif entre stator 3 et rotor 4 : sa puissance intérieure mécanique est **$C_m\omega_m$**, couple multiplié par la vitesse *relative* du rotor. Le fait que le moteur soit intérieur à $S$ ne supprime pas cette puissance.

**Énergie cinétique.** Voici les contributions, en comptant chaque masse une seule fois :

| Élément | Translation du centre de masse | Rotation propre à ajouter |
|---|---|---|
| Châssis et éléments sans inertie de rotation retenue | $\tfrac12 m_jv^2$ par élément | Nulle dans le modèle |
| Train arrière 1 | $\tfrac12 m_1v^2$ | $J_R\omega_{10}^2$ pour les deux roues |
| Train avant 2 | $\tfrac12 m_2v^2$ | $J_R\omega_{20}^2$ pour les deux roues |
| Rotor 4 | $\tfrac12 m_4v^2$ | $\tfrac12 J_m\omega_m^2$ |

La somme des termes de translation vaut $\tfrac12 mv^2$, car $m$ est la masse **totale en charge**. En dérivant la somme :

$$
\begin{aligned}
\frac{\mathrm dE_c}{\mathrm dt}
&=mv\dot v+2J_R(\omega_{10}\dot\omega_{10}+\omega_{20}\dot\omega_{20})+J_m\omega_m\dot\omega_m,\\
\frac{\mathrm dE_c}{\mathrm dt}
&=C_m\omega_m-mgv\sin\alpha-\mu(N_1\omega_{10}+N_2\omega_{20}).
\end{aligned}
$$

Égaler les deux membres droits donne le bilan demandé. **Ce n’est pas encore une équation différentielle pour la seule vitesse $v$** : il contient les charges normales et plusieurs coordonnées cinématiques.

> [!PIEGE]
> « Roulement sans glissement » annule la vitesse en $I_i$, pas le moment en $I_i$. Annuler toute la puissance du contact ferait disparaître du modèle la résistance que l’on cherche ensuite à mesurer.

### Q7
> [!INDICATION]
> Chercher une projection pour laquelle on connaît l’accélération du centre de masse sans connaître l’accélération longitudinale.

#### Solution

La trajectoire est rectiligne sur une route de pente constante ; le véhicule n’a pas de mouvement normal à cette route. Le théorème de la résultante dynamique projeté sur $\vec z_s$ donne :

$$N_1+N_2-mg\cos\alpha=0.$$

On n’a pas besoin de la répartition entre essieux. En effet, les deux trains roulent sans glisser à la même vitesse de translation et ont le même rayon. En notant $\omega$ leur vitesse angulaire commune, la puissance totale de roulement est $-\mu\omega(N_1+N_2)$. L’équation de mouvement issue du bilan devient :

$$
mv\dot v+J_m\omega_m\dot\omega_m+4J_R\omega\dot\omega
=C_m\omega_m-mgv\sin\alpha-\mu mg\omega\cos\alpha.
$$

Il reste à traduire toutes les vitesses de rotation en fonction de $v$.

> [!METHODE]
> Avant de calculer deux réactions d’appui séparément par un bilan de moments, vérifier si le modèle n’utilise que leur somme. Cela évite d’introduire des distances qui ne seraient pas nécessaires.

### Q8
> [!INDICATION]
> Écrire la vitesse du point inférieur d’une roue à partir de celle de son centre. Pour le rotor, bien relire le sens de définition de $r$.

> [!INDICATION]
> Une fois les vitesses substituées, identifier le coefficient de $v^2/2$ dans l’énergie cinétique.

#### Solution

La translation du châssis à la vitesse $v\vec x_s$ entraîne les centres des roues à cette vitesse. Pour $i=1,2$ :

$$
\vec V(I_i,i/0)=v\vec x_s+\omega_{i0}\vec y_0\times(-R\vec z_s).
$$

La nullité de cette vitesse donne $\omega_{10}=\omega_{20}=v/R$. Comme $\vec\Omega_{3/0}=\vec0$, la vitesse de la roue arrière par rapport au châssis est aussi $\omega_{13}=\omega_{10}$. La transmission impose donc **$\omega_m=rv/R$**.

L’énergie cinétique totale s’écrit alors :

$$E_c(S/0)=\frac12\left(m+\frac{4J_R+r^2J_m}{R^2}\right)v^2.$$

La puissance motrice devient $(rC_m/R)v$. En factorisant aussi $v$ dans les puissances résistantes et en simplifiant pour une marche en avant à $v>0$, on trouve :

$$\boxed{M_{\mathrm{eq}}\dot v=\frac rR C_m-F_r}$$

$$
\begin{aligned}
M_{\mathrm{eq}}&=m+\frac{4J_R+r^2J_m}{R^2},\\
F_r&=mg\left(\sin\alpha+\frac{\mu}{R}\cos\alpha\right).
\end{aligned}
$$

Le modèle de la phase de mise en mouvement utilise cette équation du côté de la marche avant. Sur route horizontale, seule subsiste la résistance $\mu mg/R$.

> [!METHODE]
> Un rapport de vitesse intervient **au carré** lorsqu’on ramène une inertie, parce que l’énergie cinétique est quadratique. Contrôle indépendant : $J/R^2$ a la dimension d’une masse. Ici $\mu$ est une longueur, et non un coefficient de frottement sans dimension.

**3.1.2 — Détermination du coefficient de résistance au roulement**

### Q9
> [!INDICATION]
> Se placer là où le terme contenant la masse équivalente disparaît. Quelle grandeur du bus CAN fournit alors un effort de traction connu ?

#### Solution

Choisir un intervalle à l’intérieur de la **phase 3**, où la vitesse est stabilisée et non nulle. Vérifier que $v(t)$ présente bien un palier. Sur le même intervalle, faire la moyenne du signal de couple pour obtenir $\overline C_m$, en évitant les deux transitions.

Sur la route horizontale de l’essai, la pesanteur ne travaille pas. On suppose la masse en charge et le rapport de réduction connus, le dispositif de freinage mécanique inactif, la transmission idéale et les roues en roulement sans glissement. Si les pertes aérodynamiques et les autres frottements sont négligeables, la traction compense uniquement le roulement :

$$
\begin{aligned}
0&=\frac{r\overline C_m}{R}-\frac{\mu mg}{R},\\
\mu&=\frac{r\overline C_m}{mg}.
\end{aligned}
$$

Le rayon disparaît ; le résultat est en mètres. La valeur donnée en annexe 4, $3\times10^{-3}\ \mathrm m$, est une **référence de comparaison**, pas une mesure effectuée sur le palier dans cet extrait.

Une autre expérience consisterait à mesurer $\dot v$ en roue libre avec couple moteur **vérifié nul**. On aurait alors $\mu=-RM_{\mathrm{eq}}\dot v/(mg)$. Cette méthode dépend de l’inertie équivalente et ne s’applique pas telle quelle à une phase de récupération.

**3.1.3 — Choix du moto-réducteur**

### Q10
> [!INDICATION]
> Le cahier des charges et l’abaque doivent être exprimés dans les mêmes unités. Convertir un éventuel temps de montée imposé en accélération moyenne.

#### Solution

Si l’annexe 1 spécifie un 0–45 km/h en au plus $T_{\mathrm{lim}}$ secondes, la variation de vitesse est $45/3{,}6=12{,}5\ \mathrm{m\,s^{-1}}$. L’accélération moyenne minimale correspondante est :

$$a_{\mathrm{req}}=\frac{12{,}5}{T_{\mathrm{lim}}}\ \mathrm{m\,s^{-2}},$$

où $T_{\mathrm{lim}}$ est pris numériquement en secondes. Si l’exigence est donnée directement en accélération, on porte directement ce niveau sur l’axe vertical.

Tracer l’horizontale $a=a_{\mathrm{req}}$. Pour chaque courbe moteur, projeter sur l’axe de $r$ le point où, pour la première fois, la courbe atteint ce niveau. On obtient respectivement **$r_{\min,1}$, $r_{\min,2}$ et $r_{\min,3}$** ; s’il n’y a aucune portion au niveau requis ou au-dessus, le moteur n’est pas admissible.

On peut contrôler la construction à partir de Q8 : pour un couple maximal disponible $C_{m,\max,j}$, le critère à tester est

$$\frac{rC_{m,\max,j}}{R}-F_r\ \ge\ a_{\mathrm{req}}\left(m+\frac{4J_R+r^2J_m}{R^2}\right).$$

Les noms des trois moteurs restent visibles dans l’extrait, mais ni le seuil de l’annexe 1 ni les intersections ne le sont. Les positions des légendes ne donnent pas les rapports minimaux.

### Q11
> [!INDICATION]
> À vitesse du véhicule imposée, exprimer le régime moteur nécessaire. Décider dans quel sens agit une augmentation de $r$ sur ce régime.

#### Solution

À la vitesse $v_{\mathrm{req}}$ visée, la roue tourne à $v_{\mathrm{req}}/R$ et le moteur doit tourner $r$ fois plus vite. Le critère cinématique est donc $rv_{\mathrm{req}}/R\le\omega_{m,\lim}$. D’où :

$$\boxed{r_{\max}=\frac{R\omega_{m,\lim}}{v_{\mathrm{req}}}}$$

Pour une lecture de l’annexe 4 en tr/min et une exigence en km/h, l’expression prête à l’emploi est :

$$r_{\max}=\frac{0{,}280\,(2\pi n_{\lim}/60)}{v_{\mathrm{req,km/h}}/3{,}6}.$$

Utiliser le régime limite de chaque moteur s’ils diffèrent ; s’il est commun, il n’y a qu’une borne supérieure. Cette borne vérifie le régime disponible, non à elle seule le couple disponible sous charge. Le régime limite et la vitesse exigée ne peuvent pas être relevés dans les annexes extraites.

> [!PIEGE]
> Une réduction plus forte favorise le couple aux roues, mais, à régime moteur donné, **réduit** leur vitesse. C’est pourquoi l’exigence de vitesse impose un maximum de $r$, non un minimum.

### Q12
> [!INDICATION]
> Pour chaque moteur, représenter sur la même droite les rapports qui passent les deux tests. Ce n’est pas la plus grande valeur isolée de $r$ que l’on cherche.

#### Solution

Former pour chaque moteur l’intersection du domaine d’accélération admissible et de $r\le r_{\max,j}$. Pour les plages délimitées par les deux bornes recherchées dans le sujet :

- si $r_{\min,j}>r_{\max,j}$, le moteur ne convient pas ;
- sinon la largeur de sa plage est $r_{\max,j}-r_{\min,j}$.

**Choisir la plus grande largeur admissible.** Cela laisse la plus grande liberté sur le choix des engrenages. Si $r_{\max}$ est commun, il suffit de comparer les bornes inférieures et de choisir la plus petite, à condition qu’elle soit admissible. Le numéro du moteur gagnant dépend des intersections de Q10 et des données de Q11 : il n’est pas établi par le texte seul.

**3.2 — Validation du choix constructeur du moto-réducteur**

### Q13
> [!INDICATION]
> Parcourir la chaîne de l’entrée E vers la sortie S. Distinguer l’égalité des vitesses de deux roues solidaires d’une relation de denture entre deux roues qui engrènent.

#### Solution

Le carter fixe est 3. Y représenter trois pivots d’axes parallèles : celui de l’arbre moteur 4, celui de l’arbre intermédiaire 5 et celui de la sortie 1. Le schéma de transmission à placer entre les pivots est le suivant :

| Arbre menant | Contact | Arbre mené |
|---|---|---|
| 4, pignon de 17 dents | Engrènement extérieur | 5, roue 5a de 57 dents |
| 5, pignon 5b de 17 dents solidaire de 5a | Engrènement extérieur | 1, roue de 68 dents |

À chaque engrènement, les vitesses périphériques sont égales en valeur absolue et les rotations sont opposées. Ainsi :

$$
\begin{aligned}
\omega_{5/3}&=-\frac{17}{57}\omega_{4/3},\\
\omega_{1/3}&=-\frac{17}{68}\omega_{5/3}.
\end{aligned}
$$

Les deux inversions se compensent. Le rapport **demandé** est l’inverse du produit sortie/entrée :

$$\boxed{r=\frac{\omega_{4/3}}{\omega_{1/3}}=\frac{57\times68}{17\times17}=\frac{228}{17}\simeq13{,}4}$$

Par exemple, à 45 km/h, ce rapport demanderait un régime moteur voisin de $5{,}7\times10^3$ tr/min, par application de $\omega_m=rv/R$. C’est un régime **calculé**, que l’on pourrait confronter à l’annexe 4. Pour valider complètement le choix, il faut tester l’appartenance de 13,4 à l’intervalle de Q12, non chiffrable ici.

## 4 — Modélisation de la mise en mouvement du véhicule

On assimile la machine pilotée à une machine à courant continu. Pour alléger les calculs, on pose $M=M_{\mathrm{eq}}$, $b=r/R$ et $k=K_m b$. Le même $k$ intervient dans l’effort $ki$ et dans la f.c.é.m. $kv$ : c’est la conversion électromécanique ramenée à la translation du véhicule.

**4.1 — Détermination du temps de réponse du véhicule lors de l’accélération avec une consigne de courant constante**

**4.1.1 — Réponse en vitesse hors saturation**

### Q14
> [!INDICATION]
> Identifier les entrées et sorties de chaque bloc avant de transformer l’équation. Le sommateur mécanique manipule des forces.

#### Solution

L’équation temporelle est $M\dot v=bC_m-F_r$. En transformée de Laplace :

$$M[pV(p)-v(0^-)]=bC_m(p)-F_r(p).$$

Pour lire les fonctions de transfert, on se place à conditions initiales nulles. La force de traction vaut $F=bC_m$. La vitesse est obtenue en intégrant $(F-F_r)/M$. Sur la branche cinématique, la même multiplication par $b$ transforme $V$ en $\Omega_m$. On en déduit :

$$
\begin{aligned}
A(p)&=\frac rR,\\
B(p)&=\frac{1}{M_{\mathrm{eq}}p}.
\end{aligned}
$$

Le signe moins appartient au sommateur de $F_r$, et non au bloc $B$.

### Q15
> [!INDICATION]
> Écrire une équation à la borne de l’induit. Remonter ensuite de $I$ vers la f.c.é.m. en passant par le mouvement du véhicule.

> [!INDICATION]
> Distinguer le retour de vitesse, responsable de la f.c.é.m., du retour de courant au correcteur.

#### Solution

Écrivons $Z=R_m+L_m p$ et omettons momentanément les arguments $p$. L’erreur du correcteur est $I_c-I$ ; la tension de l’induit est $HC(I_c-I)$. L’équation électrique devient :

$$ZI=HC(I_c-I)-E.$$

Pour $F_r=0$, le couple $K_m I$ donne successivement la force $AK_mI$, la vitesse $BAK_mI$, puis la vitesse angulaire moteur $A^2 BK_m I$. En multipliant encore par $K_m$, on obtient $E=K_m^2 A^2 B I$. Tous les termes autres que celui contenant la consigne sont maintenant proportionnels à $I$ :

$$\frac{I}{I_c}=\frac{HC}{Z+HC+K_m^2 A^2 B}.$$

Dans la zone non saturée du hacheur, $H=1$. Avec Q14, le dernier terme du dénominateur devient $k^2/(Mp)$. Le PI s’écrit $C(p)=R_m(R_m+L_m p)/(L_m p)$. En multipliant le numérateur et le dénominateur par $L_m p$, il vient :

$$\boxed{\frac{I(p)}{I_c(p)}=\frac{R_m(R_m+L_m p)}{(R_m+L_m p)^2+L_m k^2/M}}$$

> [!METHODE]
> Quand deux retours sont imbriqués, écrire les équations des sommateurs est souvent plus court que déplacer les points de prélèvement. Les signes restent associés aux grandeurs physiques qui les justifient.

### Q16
> [!INDICATION]
> Utiliser le gain statique du transfert de Q15 pour un échelon. Ne pas remplacer d’emblée le courant par sa consigne.

#### Solution

Le transfert de Q15 est stable pour les paramètres positifs du modèle ; en particulier, les racines du dénominateur ont une partie réelle négative. Pour une entrée $I_0/p$, le théorème de la valeur finale donne :

$$
\begin{aligned}
i(\infty)&=I_0\lim_{p\to0}\frac{I(p)}{I_c(p)},\\
i(\infty)&=\frac{I_0}{1+\eta},\\
\eta&=\frac{L_m(K_m r/R)^2}{R_m^2M_{\mathrm{eq}}}.
\end{aligned}
$$

Avec $\eta=5\times10^{-4}$, l’écart relatif à la consigne est d’environ **0,05 %**. On retient donc $i\simeq I_0$ après le transitoire électrique dans ce modèle. Il s’agit du régime du **courant hors saturation** : cela ne signifie pas que la vitesse du véhicule a cessé de croître.

### Q17
> [!INDICATION]
> Une fois le courant imposé, identifier la résultante des forces. Quelle est la transformée d’une rampe partant de zéro ?

#### Solution

Après simplification de la boucle électrique, le courant de consigne donne la force $kI_c(p)$. Il reste à soustraire la force résistante avant d’intégrer :

$$V(p)=\frac{kI_c(p)-F_r(p)}{Mp}.$$

Pour $I_c=I_0/p$ et $F_r=F_0/p$, on reconnaît une constante multipliée par $1/p^2$. Avec $v(0)=0$ :

$$\boxed{v(t)=at,\qquad a=\frac{kI_0-F_0}{M}}$$

Cette première phase exige $a>0$. La rampe n’est valable que tant que la tension disponible suffit à imposer le courant : quand $v$ augmente, la f.c.é.m. augmente aussi.

**4.1.2 — Réponse en vitesse à partir de la saturation en tension**

### Q18
> [!INDICATION]
> À la saturation, ce n’est plus le courant qui est imposé. Partir de la tension effectivement disponible et soustraire la f.c.é.m.

> [!INDICATION]
> Écrire $v=v_0+\Delta v$. Si l’on écrit également $i=i_0+\Delta i$, conserver les termes constants dans les équations électrique et mécanique.

#### Solution

On recommence le comptage du temps à l’instant de saturation. La tension **totale** est fixée à $U_{\max}$ ; le correcteur ne peut plus l’augmenter pour compenser la f.c.é.m. Celle-ci se décompose en une partie déjà présente $kv_0$ et une partie variable $\Delta e=k\Delta v$.

Voici le remplissage du document réponse, en suivant les signaux :

| Emplacement | Opération ou bloc |
|---|---|
| Entrée du premier comparateur | $U_m=U_{\max}/p$ moins $kv_0/p$, donnant la tension notée $\Delta U$ sur le support |
| Comparateur de f.c.é.m. | Soustraire $\Delta E$ |
| Tension nette vers courant | $1/(R_m+L_m p)$ |
| Courant vers couple, puis couple vers force | $K_m$, puis $r/R$ |
| Sommateur mécanique et bloc de mouvement | Soustraire $F_r$ à la force de traction, puis intégrer avec $1/(Mp)$ |
| Retour de la sortie $\Delta V$ | Multiplier par $r/R$ pour $\Delta\Omega_m$, puis par $K_m$ pour $\Delta E$ |

La vitesse totale est $V=v_0/p+\Delta V$. Il y a une précaution de notation : la tension notée $\Delta U$ au premier comparateur du support est **$U_m-kv_0/p$**. Ce n’est pas la variation $U_m-U_{\max}/p$, qui serait nulle. De même, la force motrice à opposer à $F_r$ est la force totale, pas seulement sa variation.

Pour une écriture rigoureuse en écarts, posons $i_0=i(t_0)$, avec $\Delta i$ et $\Delta v$ initialement nuls. Les équations associées aux blocs sont :

$$
\begin{aligned}
(R_m+L_m p)\Delta I&=U_m-\frac{kv_0+R_m i_0}{p}-k\Delta V,\\
Mp\Delta V&=k\Delta I+\frac{k i_0}{p}-F_r.
\end{aligned}
$$

On retrouve ainsi les gains du tableau sans perdre l’accélération initiale. Le point de bascule est un point de fonctionnement **en mouvement accéléré**, non un équilibre.

### Q19
> [!INDICATION]
> Identifier le coefficient de $p$ lorsque le terme constant du dénominateur est normalisé à un. Raisonner sur l’écart qui reste à parcourir.

#### Solution

Les numérateurs de $H_1$ et $H_2$ sont différents : une tension positive augmente la vitesse alors qu’une force résistante positive la diminue. Leurs dénominateurs approchés sont cependant identiques, de la forme $1+\tau p$, avec

$$\tau=\frac{R_m M_{\mathrm{eq}}}{(K_m r/R)^2}.$$

Pour une excitation par échelons, l’écart à la valeur finale est multiplié par $e^{-s/\tau}$ après une durée $s$ dans cette phase. Il n’en reste que 5 % lorsque $s/\tau=\ln 20$. Le temps de réponse vaut donc :

$$\boxed{t_{r,5\%}=\tau\ln20\simeq3\tau}$$

Cette durée est indépendante du gain et de l’amplitude de l’échelon. Elle est définie relativement à la **variation de vitesse de la phase saturée**.

**4.1.3 — Temps nécessaire pour passer d’une vitesse nulle à 95 % de la vitesse maximale**

### Q20
> [!INDICATION]
> Raccorder les deux phases en vitesse. Utiliser l’équation de tension à la fin de la rampe pour éliminer $U_{\max}$.

> [!INDICATION]
> Dessiner deux niveaux : 95 % de la vitesse finale depuis zéro, puis 95 % de la variation depuis le point de saturation. Vérifier s’ils coïncident.

#### Solution

Pendant la première phase, la vitesse est la droite $v=at$, avec $a=(kI_0-F_0)/M$. Elle atteint $v_0$ après $t_0=v_0/a$. Comme le courant est approximativement constant juste avant la bascule, la tension à cet instant est $U_{\max}=R_m I_0+kv_0$.

À tension fixée, en négligeant le transitoire électrique, la machine impose $i=(U_{\max}-kv)/R_m$. En reportant dans la dynamique :

$$M\dot v=\frac{k}{R_m}(U_{\max}-kv)-F_0.$$

La vitesse limite s’obtient en annulant le membre de gauche. Avec $\tau=R_mM/k^2$ :

$$
\begin{aligned}
v_f&=\frac{U_{\max}}{k}-\frac{R_m F_0}{k^2},\\
v_f&=v_0+a\tau.
\end{aligned}
$$

La réponse à tracer est donc :

$$
v(t)=
\begin{cases}
at & 0\le t\le t_0,\\
v_f-(v_f-v_0)e^{-(t-t_0)/\tau} & t\ge t_0 .
\end{cases}
$$

L’exponentielle repart de $v_0$ avec la pente $(v_f-v_0)/\tau=a$ : il y a raccordement en vitesse **et en pente** dans cette approximation. La courbe s’aplatit ensuite vers $v_f$.

**Estimation par durées successives.** Prendre toute la rampe, puis le temps de réponse de Q19, donne la formule de dimensionnement :

$$\boxed{t_{\mathrm{est}}\simeq\frac{M_{\mathrm{eq}}v_0}{K_m(r/R)I_0-F_0}+\frac{3R_m M_{\mathrm{eq}}}{(K_m r/R)^2}}$$

**Seuil littéral de 95 % depuis le départ.** Après $t_0+\tau\ln20$, la vitesse est $v_f-0{,}05(v_f-v_0)$, un peu *supérieure* à $0{,}95v_f$ si $v_0>0$. Pour le premier passage exact au niveau demandé, dans le modèle approché de Q19 :

- si $v_0<0{,}95v_f$, résoudre $v_f-v(t)=0{,}05v_f$ sur l’exponentielle :

  $$\boxed{t_{\max}=\frac{v_0}{a}+\tau\ln\!\left(\frac{20a\tau}{v_0+a\tau}\right)}$$

- si $v_0\ge0{,}95v_f$, la rampe a déjà atteint le seuil ; **$t_{\max}=0{,}95(v_0+a\tau)/a$**.

Les grandeurs $a$ et $\tau$ sont exprimées ci-dessus avec les paramètres de l’énoncé. L’addition des durées est donc une estimation, tandis que la résolution au niveau $0{,}95v_f$ fixe précisément la convention.

**4.2 — Validation du choix de la machine électrique et du réducteur associé**

### Q21
> [!INDICATION]
> Lire une plage admissible plutôt que rechercher automatiquement le minimum de la courbe. Reporter ensuite le rapport issu des dentures.

#### Solution

Sur le graphe du temps nécessaire en fonction de $r$, tracer l’horizontale correspondant au temps maximal admis pour la performance étudiée. Projeter sur l’axe de $r$ les portions de courbe **au-dessous ou au niveau** de cette horizontale. Un rapport de cette plage reste à tester sur l’accélération et le régime maximal : le choix final doit appartenir aussi à l’intervalle de Q12.

La proposition directement justifiée par la géométrie du véhicule est de **tester $r=228/17\simeq13{,}4$**. Placer cette verticale sur le graphique et lire l’ordonnée. Si les trois critères sont satisfaits, le modèle valide le choix constructeur. Sinon, il faut proposer une autre abscisse de l’intersection admissible, ou constater que celle-ci est vide.

Ni la courbe numérique ni le temps limite ne sont lisibles dans l’extrait. Connaître le nombre de dents suffit pour proposer le candidat constructeur, pas pour déclarer son temps conforme.

### Q22
> [!INDICATION]
> Sur la première zone, identifier une pente avec ses unités. Sur la seconde, mesurer une durée relativement au passage à 15 km/h, pas relativement au départ de l’essai.

> [!INDICATION]
> Pour un premier ordre, on peut utiliser soit la tangente initiale, soit une fraction connue de l’excursion entre la condition initiale et l’asymptote.

#### Solution

**Zone 1 : modèle à accélération constante.** Soit $t_d$ l’instant du départ effectif, et $t_{15}$ le premier instant à 15 km/h. On ajuste une droite sur les points de la première zone. Avec $v$ en $\mathrm{m\,s^{-1}}$ :

$$
\begin{aligned}
v(t)&=a_1(t-t_d),\\
a_1&\simeq\frac{15/3{,}6}{t_{15}-t_d}.
\end{aligned}
$$

La justification à rechercher sur le second axe du graphique est un **couple approximativement constant** pendant cette zone. Sur la route horizontale du modèle, $F_r$ varie peu ; la relation $M\dot v=(r/R)C_m-F_r$ transforme alors un palier de couple en pente constante de vitesse.

**Zone 2 : modèle à vitesse limite.** La saturation en tension suggère une réponse du premier ordre raccordée à la fin de la droite. Avec $v_{15}=4{,}17\ \mathrm{m\,s^{-1}}$, le modèle littéral est :

$$v(t)=v_f-(v_f-v_{15})e^{-(t-t_{15})/\tau_2}.$$

Pour identifier ses constantes, tracer le palier asymptotique $v_f$ s’il apparaît, ou l’ajuster à la courbe. Tracer ensuite la tangente du côté de la zone 2 au point $(t_{15},v_{15})$. L’écart horizontal entre $t_{15}$ et l’intersection de cette tangente avec $v_f$ est $\tau_2$. Autre construction : lire l’horaire de passage au niveau

$$v_\tau=v_{15}+(1-e^{-1})(v_f-v_{15})$$

et en retrancher $t_{15}$. Par exemple, **si** l’asymptote lue était 45 km/h, ce dernier niveau serait voisin de 34 km/h, non de $0{,}632\times45$ km/h.

L’énoncé impose les bornes de zones, 15 et 45 km/h, soit environ 4,17 et 12,5 $\mathrm{m\,s^{-1}}$. Il ne fournit pas dans le texte les points chronométrés, le palier mesuré ni le profil de couple. Il manque donc les lectures permettant de chiffrer $a_1$, $t_{15}$, $v_f$, $\tau_2$ et de vérifier expérimentalement le palier de couple.

## 5 — Récupération d’énergie

La convention la plus simple est de compter le courant positivement lorsqu’il **charge** l’accumulateur. Le couple correspondant est alors un couple résistant dans l’équation de mouvement. On conserve $k=K_m r/R$ et $M=M_{\mathrm{eq}}$.

**5.1 — Influence de la capacité $C$ sur les performances en décélération par récupération d’énergie**

### Q23
> [!INDICATION]
> Écrire séparément la loi des mailles de l’induit en génératrice et la relation entre courant et tension pour un condensateur.

#### Solution

En génératrice, la f.c.é.m. doit dépasser la tension aux bornes de l’accumulateur pour débiter un courant de charge en régime établi. Avec la résistance et l’inductance de l’induit :

$$e(t)-u_a(t)=R_m i(t)+L_m\dot i(t).$$

À conditions initiales nulles, on en déduit **$I/(E-U_a)=1/(R_m+L_m p)$**. Le bloc transforme un écart de tension en courant ; sa sortie n’est pas commandée par $E$ seul.

Pour le condensateur, la charge stockée vaut $q=Cu_a$ et le courant entrant est $\dot q$. Il vient $i=C\dot u_a$, donc **$U_a/I=1/(Cp)$** à tension initiale nulle. Si l’accumulateur est initialement chargé, il faut écrire $U_a=u_a(0^-)/p+I/(Cp)$. Cette distinction est importante pour comparer les simulations de Q27.

### Q24
> [!INDICATION]
> Réduire d’abord la boucle électrique en exprimant le courant en fonction de $V$. Repérer ensuite le point où la perturbation $F_r$ entre dans la mécanique.

#### Solution

La vitesse du véhicule produit la f.c.é.m. $E=kV$. Remplacer $U_a$ par $I/(Cp)$ dans l’équation de l’induit donne :

$$
\begin{aligned}
\left(R_m+L_m p+\frac{1}{Cp}\right)I&=kV,\\
I&=\frac{Cp}{D(p)}kV,\\
D(p)&=1+(R_m+L_m p)Cp .
\end{aligned}
$$

Le courant produit un effort de freinage $kI$ sur le véhicule. La branche mécanique du schéma se lit $V=V_1-(F_r+kI)/(Mp)$. En substituant le courant puis en regroupant les termes en $V$ :

$$\left(1+\frac{k^2 C}{M D(p)}\right)V=V_1-\frac{F_r}{Mp}.$$

On peut lire simultanément les deux transferts :

$$
\begin{aligned}
H_3(p)&=\frac{M D(p)}{M D(p)+k^2 C},\\
H_4(p)&=-\frac{D(p)}{p[MD(p)+k^2 C]}.
\end{aligned}
$$

**Vérification courte :** les deux entrées subissent la même rétroaction, mais $F_r$ est précédé du facteur $-1/(Mp)$ par rapport à $V_1$. On retrouve bien $H_4=-H_3/(Mp)$ ; une résistance positive ralentit le véhicule.

### Q25
> [!INDICATION]
> Le véhicule est déjà lancé. Avant d’appliquer le théorème de la valeur initiale à l’accélération, transformer la dérivée d’une vitesse initialement non nulle.

> [!INDICATION]
> Effectuer la limite à haute fréquence **après** avoir appliqué l’hypothèse sur l’inductance.

#### Solution

La vitesse initiale est $v_0$. Pour $t\ge0$, les deux entrées constantes ont pour transformées $V_1=v_0/p$ et $F_r=F_0/p$. La transformée de l’accélération physique est $pV-v_0$, car on s’intéresse au ralentissement à partir de $v_0$, non à un saut fictif de vitesse depuis zéro.

Avec $L_m=0$, on a $D=1+R_mCp$. Pour $p\to\infty$, il vient :

$$
\begin{aligned}
p(H_3-1)&=-\frac{p k^2C}{M(1+R_mCp)+k^2C}\ \longrightarrow\ -\frac{k^2}{MR_m},\\
pH_4&=-\frac{H_3}{M}\ \longrightarrow\ -\frac1M .
\end{aligned}
$$

Le théorème de la valeur initiale donne alors :

$$
\begin{aligned}
a_0&=\lim_{p\to\infty}p(pV-v_0),\\
a_0&=\lim_{p\to\infty}\big[v_0p(H_3-1)+F_0 pH_4\big],\\
a_0&=-\frac{1}{M}\left(F_0+\frac{k^2v_0}{R_m}\right).
\end{aligned}
$$

Si l’on appelle « décélération » une grandeur positive, donner **$-a_0$**. On peut contrôler physiquement le résultat : pour un condensateur initialement déchargé, $u_a(0^+)=0$ ; en supprimant l’inductance, le courant initial vaut $kv_0/R_m$. L’effort de freinage est donc $k^2v_0/R_m$ dès le début du modèle mécanique. La capacité n’intervient pas dans cette valeur initiale.

> [!PIEGE]
> Avec une inductance non nulle, le courant ne pourrait pas sauter. Le calcul demandé décrit le début du ralentissement à l’échelle mécanique, en négligeant le très bref transitoire électrique.

### Q26
> [!INDICATION]
> Ici la résistance extérieure est annulée. Calculer le gain à fréquence nulle de la voie reliant la vitesse initiale à la vitesse du véhicule.

#### Solution

Pour $F_r=0$, $V=H_3 v_0/p$. Les paramètres étant positifs, le transitoire de cette voie s’amortit ; on peut prendre la valeur finale. Or $D(0)=1$, d’où :

$$\boxed{v_\infty=v_0 H_3(0)=\frac{M v_0}{M+k^2 C}}$$

Pour $v_0>0$, augmenter $C$ réduit $v_\infty$. Il n’y a pas contradiction avec Q25 : à tension initiale identique, la capacité ne modifie pas le courant initial du modèle sans inductance, mais elle modifie **la vitesse à laquelle la tension de stockage augmente**. Une grande capacité permet de continuer à débiter plus longtemps avant que $u_a$ rejoigne $kv$. Pour $C$ fini, sans autre résistance et avec condensateur initialement déchargé, le véhicule conserve une vitesse positive.

**Complément pour l’essai suivant.** Ne pas confondre augmenter la capacité et augmenter la charge initiale à capacité fixée. Pour $F_r=0$, les lois $M\dot v=-ki$ et $C\dot u_a=i$ impliquent que $Mv+kCu_a$ est constant. À l’équilibre électrique, $i=0$ et $u_a=kv_\infty$. Si la tension initiale vaut $u_{a0}$, on trouve ainsi :

$$v_\infty=\frac{Mv_0+kCu_{a0}}{M+k^2C}.$$

À même $C$ et même $v_0$, une tension de stockage initialement plus haute conduit donc, dans ce modèle, à une vitesse résiduelle **plus élevée**.

**5.2 — Validation du modèle et choix technologiques pour le freinage**

### Q27
> [!INDICATION]
> Traduire une réduction « de » 30 % en vitesse restante. Faire les mêmes constructions sur chaque simulation et sur la mesure, avec la bonne origine des temps.

#### Solution

Notons $t_{d,j}$ le début de récupération et $v_{0,j}$ la vitesse à cet instant pour la courbe $j$. Les trois courbes à considérer sont la simulation « chargée à 0 % », la simulation « chargée à 50 % » et la mesure. Pour chacune :

| Réduction demandée | Horizontale à tracer | Durée à lire |
|---|---|---|
| 30 % | $v=0{,}70v_{0,j}$ | Abscisse de la première intersection moins $t_{d,j}$ |
| 50 % | $v=0{,}50v_{0,j}$ | Abscisse de la première intersection moins $t_{d,j}$ |

Si le départ est à 45 km/h, ces horizontales sont à **31,5 km/h** et à **22,5 km/h**. Si le départ est seulement *proche* de 45 km/h, ajuster les niveaux au départ réellement lu. Ne pas transformer une absence d’intersection pendant les 20 secondes représentées en un temps numérique ; distinguer aussi « non atteint pendant l’essai » et « jamais atteint dans le modèle ».

Pour comparer, examiner d’une part l’ordre des temps à 0 % et à 50 %, d’autre part la position du temps mesuré par rapport à ces deux résultats, pour **chaque** seuil. Un stockage initialement moins chargé peut absorber davantage d’énergie ; à paramètres identiques et en régime de charge, on s’attend à un freinage électrique plus marqué. Si les mesures sont encadrées par les simulations, cela rendrait le modèle compatible avec ces seuils sans pour autant valider toute la courbe. Si elles ne le sont pas, il faudrait notamment examiner les résistances mécaniques négligées et la représentation de la batterie par un condensateur.

Les légendes de l’extrait n’indiquent pas les intersections. **Aucune des six durées, ni l’accord effectif entre mesure et simulations, ne peut être affirmé.** Les pourcentages des légendes portent sur l’état de charge, alors que Q26 faisait varier la capacité en farads.

### Q28
> [!INDICATION]
> Rechercher des circonstances où le couple générateur disparaît alors que le conducteur doit encore pouvoir freiner.

#### Solution

À basse vitesse, la f.c.é.m. devient faible. Si la tension de stockage lui est proche, le courant de récupération diminue, donc le couple résistant aussi. Le résultat de Q26 fournit un cas précis où ce couple s’annule **avant l’arrêt**. Par ailleurs, un accumulateur déjà chargé peut ne pas accepter la puissance d’un freinage d’urgence. La récupération seule ne garantit donc ni la distance d’arrêt ni la disponibilité permanente de la fonction de freinage.

Il faut **un frein de service à friction**, indépendant de la capacité de recharge, par exemple des disques et plaquettes à commande hydraulique. L’immobilisation à l’arrêt relève également d’un dispositif indépendant de la génération électrique, en particulier du frein de stationnement.

## Bilan

- **Exploiter une mesure.** Lire sur la bonne trace, convertir avant de calculer et distinguer un maximum, un franchissement de seuil et une aire algébrique. Le courant récupéré diminue la charge nette consommée.
- **Changer d’échelle mécanique.** Un couple ramené en force fait intervenir $r/R$ ; une inertie de rotor ramenée en masse fait intervenir $(r/R)^2$. La distinction entre $I_i$ et $J_i$ explique la perte par roulement.
- **Changer de régime de commande.** À courant fixé, la force est fixée. À tension fixée, la f.c.é.m. fait baisser le courant à mesure que la vitesse augmente. Au raccord, conserver les valeurs initiales et préciser par rapport à quelle excursion on définit les 5 %.
- **Distinguer modèle et validation.** Les dentures suffisent à calculer $r\simeq13{,}4$. Seuls les critères et les courbes permettent de valider ce choix en performance. De même, la capacité et la charge initiale ont des effets distincts sur le freinage ; le modèle explique pourquoi une technologie de freinage indépendante reste nécessaire.
