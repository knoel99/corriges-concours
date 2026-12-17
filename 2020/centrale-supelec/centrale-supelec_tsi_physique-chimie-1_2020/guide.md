# Centrale-Supélec TSI — Physique-chimie 1 2020 · Corrigé guidé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | GPT-6.2 Astra | max · vitesse non renseignée | non renseignée | — |

## Présentation du sujet

Comment exploiter la tension qui apparaît entre les faces d'un matériau comprimé ? La première partie en fait un instrument de mesure ; la deuxième demande de prendre une décision à partir de cette mesure. La troisième change d'objectif : il ne suffit plus de produire une tension, il faut fournir de la puissance à une charge. La dernière partie étudie la sélection d'une fréquence d'oscillation.

| Partie | Questions | Outils à mobiliser |
|---|---|---|
| I — Capteur de forces | Q1–Q8 | ALI idéal, loi des nœuds, impédances, mesure d'un déphasage |
| II — Airbag | Q9–Q18 | Référentiel en translation accélérée, réponse à un échelon, comparateur et LED |
| III — Microgénérateur | Q19–Q27 | Oscillateur mécanique forcé, amplitudes complexes, puissance moyenne |
| IV — Oscillateurs | Q28–Q45 | Signe du retour, filtre de Wien, résonance série et antirésonance |

**Gestion des 4 heures.** Les parties sont indépendantes. Les calculs de décélération de Q13–Q16 et les questions mécaniques de Q19–Q23 sont accessibles sans avoir réussi le premier filtre. Réserver du temps à Q18 : on y demande un montage dimensionné et pas seulement le nom d'un composant. En IV, noter les potentiels des nœuds avant d'écrire une condition de phase ; c'est plus sûr que de choisir de mémoire entre deux formules de retour.

La calculatrice est autorisée. Les dessins ne sont pas intégralement restitués dans l'extrait : en particulier, pour les tensions continues de la figure 1, on donne le câblage et la polarité sous lesquels le résultat numérique s'applique.

## Partie I — Utilisation en capteur de forces

La lame fournit une charge, donc une tension. Dans la première mesure, c'est la **valeur** de la tension qui importe ; dans la seconde, c'est sa **phase par rapport à celle de la sortie d'un filtre réglable**.

**I.A — Mesure de l'intensité d'une force s'exerçant sur une lame piézoélectrique**

### Q1
> [!INDICATION]
> Distinguer les deux propriétés utiles de l'ALI : que peut-on dire des courants dans ses entrées, puis des potentiels de ces entrées en régime linéaire ?

> [!INDICATION]
> Repérer, de chaque côté de la résistance de retour, le potentiel par rapport à la masse. Faire de même pour la résistance qui va de l'entrée inverseuse à la référence.

#### Solution

Le gain différentiel en boucle ouverte d'un ALI idéal est infini. En régime linéaire, sa sortie restant finie, la différence de potentiel entre ses entrées est nulle. L'impédance d'entrée infinie impose deux courants d'entrée nuls ; l'impédance de sortie du modèle est nulle.

Voici la lecture non inverseuse utilisée pour le calcul. La lame, de borne basse à la masse, est reliée par $R_1$ à l'entrée $+$. Puisque le courant de cette entrée est nul, les deux extrémités de $R_1$ ont le même potentiel : $V_+=V_e$. L'autre entrée est reliée à $V_s$ par $R_2$ et à un potentiel $U_r$ par $R_3$. La loi des nœuds s'écrit
$$\frac{V_--V_s}{R_2}+\frac{V_--U_r}{R_3}=0.$$
La condition $V_-=V_+$ permet de remplacer l'inconnue de nœud par la tension recherchée. Pour une source $e_1$ qui porte le pied de $R_3$ au potentiel $+e_1$ par rapport à la masse :
$$\boxed{V_e=\frac{R_3V_s+R_2e_1}{R_2+R_3}}.$$

**Contrôle de polarité.** C'est la tension algébrique du pied de $R_3$ qui doit figurer à la place de $e_1$ si sa flèche est orientée autrement. Si le pied de la lame n'est pas pris à la masse, $V_+$ est un potentiel, et il faut lui retrancher le potentiel du pied de la lame pour obtenir $V_e$.

> [!PIEGE]
> « Même potentiel » ne signifie pas que les entrées sont reliées par un fil. Un fil pourrait transporter un courant d'une entrée à l'autre ; l'ALI idéal, lui, ne prélève aucun courant.

### Q2
> [!INDICATION]
> Utiliser la même unité pour les deux tensions. Pour les résistances, seules leurs proportions interviennent.

#### Solution

Avec la lecture de Q1, $V_e$ est une moyenne des potentiels $V_s$ et $e_1$, pondérée par les conductances des deux branches. La résistance la plus faible est $R_3$ : $V_e$ doit être plus proche de $e_1$ que de $V_s$. En utilisant des volts et des kilohms :
$$V_e=\frac{6{,}50\times1{,}0+0{,}100\times6{,}5}{6{,}5+1{,}0}\ \mathrm V.$$
$$\boxed{V_e\simeq0{,}95\ \mathrm V}$$

La valeur de $R_1$ n'a pas servi : ce n'est pas une approximation numérique, mais une conséquence du courant d'entrée nul.

### Q3
> [!INDICATION]
> La même charge est décrite par la loi du condensateur et par celle du capteur. Éliminer cette charge.

#### Solution

Partant de $q=CV_e$ et de $q=KF$, on obtient $F=(C/K)V_e$. Le coefficient de conversion, dans ce sens, vaut
$$\frac{C}{K}=\frac{8{,}0\times10^{-13}}{1{,}0\times10^{-12}}\ \mathrm{N\,V^{-1}}.$$
Avec la valeur non arrondie de Q2 :
$$\boxed{F\simeq0{,}76\ \mathrm N}.$$

> [!METHODE]
> Pour choisir entre un coefficient d'étalonnage et son inverse, examiner l'unité dont on a besoin. Ici, on connaît des volts et l'on cherche des newtons.

**I.B — Mesure de la fréquence d'une force excitatrice sinusoïdale s'exerçant sur une lame**

### Q4
> [!INDICATION]
> Remplacer les branches d'entrée et de retour par leurs impédances. Dans quelle branche faut-il additionner les impédances, et dans laquelle faut-il additionner les admittances ?

> [!INDICATION]
> Une fois la fraction obtenue, développer le dénominateur. Pour retrouver la forme demandée, normaliser par son terme proportionnel à $j\omega$.

#### Solution

L'entrée non inverseuse est à la masse. La contre-réaction maintient l'autre entrée au potentiel nul : c'est la masse virtuelle. Le courant fourni par la branche série $C_1,R_1$ doit repartir par la branche parallèle $R_2,C_2$. En notant les tensions complexes comme les tensions de l'énoncé :
$$\frac{V_e}{Z_e}=\frac{-V_s}{Z_f}.$$
Les impédances utiles sont
$$\begin{aligned}
Z_e&=\frac{1+j\omega R_1C_1}{j\omega C_1},\\
Z_f&=\frac{R_2}{1+j\omega R_2C_2}.
\end{aligned}$$
On pose $\tau_1=R_1C_1$, $\tau_2=R_2C_2$ et $S=\tau_1+\tau_2$. La fonction de transfert devient
$$H(j\omega)=-\frac{j\omega R_2C_1}{1+j\omega S-\omega^2\tau_1\tau_2}.$$
En divisant par $j\omega S$, la partie réelle du nouveau dénominateur vaut $1$. Sa partie imaginaire est $\omega\tau_1\tau_2/S-1/(\omega S)$. Par identification :
$$\boxed{H(j\omega)=-\frac{A}{1+j(\omega/\omega_1-\omega_2/\omega)}}$$
avec
$$\begin{aligned}
A&=\frac{R_2C_1}{S},\\
\omega_1&=\frac{S}{R_1C_1R_2C_2},\\
\omega_2&=\frac{1}{S}.
\end{aligned}$$

> [!METHODE]
> Contrôler les dimensions après une identification : $A$ est sans dimension, tandis que $\omega_1$ et $\omega_2$ sont des inverses de temps. Ces paramètres de la forme imposée ne sont pas, par définition, les pulsations de coupure.

### Q5
> [!INDICATION]
> Examiner ce que devient chacun des condensateurs aux deux extrêmes de fréquence.

#### Solution

À basse fréquence, le condensateur série $C_1$ empêche le passage du courant d'entrée. À haute fréquence, le condensateur $C_2$ court-circuite pratiquement la résistance de retour : l'impédance de retour et donc le gain deviennent très faibles. Entre ces deux limites, le gain ne s'annule pas. C'est un **passe-bande actif**, dont le dénominateur avant normalisation est du deuxième degré en $j\omega$.

### Q6
> [!INDICATION]
> Faut-il vraiment dériver le module ? Chercher sa plus grande valeur possible en minorant le dénominateur.

#### Solution

Pour $\omega>0$,
$$|H|=\frac{A}{\sqrt{1+(\omega/\omega_1-\omega_2/\omega)^2}}.$$
Le dénominateur est au moins égal à $1$. Cette borne est atteinte quand $\omega/\omega_1=\omega_2/\omega$. Il n'y a qu'une racine positive :
$$\boxed{\omega_m=\sqrt{\omega_1\omega_2}}.$$
Le gain maximal vaut $A$. En remplaçant les deux paramètres, on trouve aussi $\omega_m=1/\sqrt{\tau_1\tau_2}$. À ce point, la fonction de transfert elle-même vaut **$-A$** : le signe, invisible sur la courbe de gain, va servir à faire la mesure.

### Q7
> [!INDICATION]
> Chercher une signature de l'opposition de phase qui n'exige pas que les deux tensions aient la même amplitude.

#### Solution

Brancher un oscilloscope à deux voies : pointe de la première sonde sur $V_e$, pointe de la seconde sur $V_s$, références de masse au **même point de masse du circuit**. Ne pas inverser l'une des voies. En base de temps commune, mesurer la période $T$ et l'écart entre les maxima des deux courbes. À l'opposition, cet écart vaut $T/2$ modulo $T$ ; au sommet de l'une correspond le creux de l'autre.

On peut aussi affecter $V_e$ à l'axe X et $V_s$ à l'axe Y. Pour des signaux centrés en opposition de phase, il existe un coefficient $b>0$ tel que $V_s(t)=-bV_e(t)$. **La figure de Lissajous est un segment descendant**, pas nécessairement incliné à $45^\circ$.

### Q8
> [!INDICATION]
> Traduire « en opposition de phase » en une propriété du nombre complexe $H$. Convertir en hertz seulement à la fin.

#### Solution

Pour les deux tensions non nulles, $H$ doit être réel négatif. Le numérateur est déjà réel négatif : il faut annuler la partie imaginaire du dénominateur. C'est précisément le réglage de Q6. Comme la tension de la lame est proportionnelle à la force, la fréquence électrique trouvée est celle de la contrainte.

Les produits $10^4\times50\times10^{-9}$ et $10^5\times5{,}0\times10^{-9}$ donnent tous deux $5{,}0\times10^{-4}\ \mathrm s$. Il vient
$$\begin{aligned}
\omega_m&=\frac{1}{\sqrt{\tau_1\tau_2}}=2{,}0\times10^3\ \mathrm{rad\,s^{-1}},\\
f&=\frac{\omega_m}{2\pi}.
\end{aligned}$$
$$\boxed{f\simeq3{,}2\times10^2\ \mathrm{Hz}}$$

## Partie II — Utilisation d'un matériau piézoélectrique dans un airbag

Il faut distinguer l'accélération du véhicule par rapport au sol, le mouvement de la masse par rapport au véhicule et la tension délivrée par le quartz. Le modèle mécanique de II.A explique pourquoi cette tension ne suit pas instantanément un changement de décélération.

**II.A — Principe d'un accéléromètre**

### Q9
> [!INDICATION]
> Faire d'abord l'inventaire des interactions réelles de la masse. Ajouter ensuite, et seulement ensuite, le terme exigé par le choix du référentiel.

#### Solution

La Terre exerce le poids, le support exerce une réaction normale et il n'y a pas de frottement solide. Ces deux forces verticales se compensent car la masse ne quitte pas le support. Horizontalement, le ressort exerce $-k(x-L_0)\vec u_x$ et l'amortisseur $-\alpha\dot x\,\vec u_x$. La vitesse qui intervient dans l'amortisseur est la vitesse **relative au cadre**.

Le cadre accélère selon $-a\vec u_x$ par rapport au sol galiléen. La force d'inertie d'entraînement à ajouter dans le référentiel du cadre est dirigée en sens opposé :
$$\boxed{\vec F_{\rm ie}=ma\vec u_x}.$$
Lors d'un freinage, la masse tend ainsi à avancer par rapport au véhicule.

### Q10
> [!INDICATION]
> Projeter sur l'axe de la figure. Quelle est la différence entre la dérivée de la longueur du ressort et celle de son allongement ?

#### Solution

La projection donne
$$m\ddot x=-k(x-L_0)-\alpha\dot x+ma.$$
Comme $L_0$ est constant, $\dot X=\dot x$ et $\ddot X=\ddot x$. On obtient donc
$$\ddot X+\frac{\alpha}{m}\dot X+\frac{k}{m}X=a.$$
L'identification porte **sur les coefficients** : celui de $X$ vaut $\omega_0^2$ et celui de $\dot X$ vaut $\omega_0/Q$. Ainsi
$$\boxed{\omega_0=\sqrt{\frac{k}{m}}}$$
et
$$\boxed{Q=\frac{\sqrt{km}}{\alpha}}.$$

> [!PIEGE]
> Le second membre est $+a$ : l'énoncé utilise $a$ pour une grandeur positive, alors que la composante de l'accélération de la voiture est négative.

### Q11
> [!INDICATION]
> Identifier l'origine choisie pour $X$ : est-ce le point d'attache du ressort ou sa position de repos ?

#### Solution

Avant le freinage, la voiture roule à vitesse constante et le ressort conserve sa longueur à vide. La coordonnée $x$ vaut donc $L_0$, ce qui donne **$X(t)=0$ pour tout $t<0$**. On dispose aussi de la condition de vitesse initiale : $\dot X(0^-)=0$.

### Q12
> [!INDICATION]
> Découper le temps en trois intervalles et chercher, sur chacun, la position d'équilibre correspondant au second membre.

> [!INDICATION]
> Le passage d'une accélération constante à une autre est un échelon, pas une impulsion. Quelles grandeurs doivent se raccorder sans saut ?

#### Solution

Pour $Q=1/2$, le polynôme caractéristique est $(r+\omega_0)^2$. Il ne contient pas de paire de racines complexes : c'est le régime critique. Pendant le freinage, l'équilibre se détermine sans intégrer l'équation, en annulant les dérivées :
$$X_p=\frac{a}{\omega_0^2}=\frac{ma}{k}.$$
Le déplacement quitte zéro avec une pente nulle : la force change brusquement mais n'imprime pas un saut de vitesse. D'abord $\ddot X(0^+)=a$, puis la courbe s'infléchit et atteint pratiquement le plateau. À $t_0$, l'excitation disparaît. La masse est alors pratiquement immobile mais le ressort est encore allongé ; il ramène la masse vers son équilibre initial.

```text
X
Xp |                 ____________
   |              __/            \__
   |            _/                  \__
 0 |___________/                       \____ ...  t
               0                 t0
```

Les portions horizontales proches du plateau et en fin de tracé représentent des approches asymptotiques. Les valeurs à retenir sont **$X(t_0)\simeq a/\omega_0^2$** et **$X(+\infty)=0$**. Le départ du retour est dessiné avec $\dot X(t_0)\simeq0$, conformément à l'hypothèse de plateau établi.

> [!METHODE]
> Pour tracer une réponse temporelle, placer d'abord les équilibres, puis les conditions de raccordement, enfin la forme imposée par l'amortissement. Le calcul des constantes d'intégration n'est pas nécessaire ici.

**II.B — Utilisation du matériau piézoélectrique**

### Q13
> [!INDICATION]
> Calculer une variation de vitesse, et non un quotient entre la vitesse finale seule et la durée.

#### Solution

L'axe positif est celui de la vitesse initiale. Le véhicule passe de $25\ \mathrm{m\,s^{-1}}$ à zéro en $2{,}5\ \mathrm s$, donc
$$\bar a_x=\frac{V_f-V_i}{\Delta t}.$$
$$\boxed{\bar a_x=-10\ \mathrm{m\,s^{-2}}}$$
La valeur de la décélération en intensité est donc $10\ \mathrm{m\,s^{-2}}$.

### Q14
> [!INDICATION]
> La variation de vitesse a-t-elle changé entre les deux expériences ? Comparer les durées avant de calculer.

#### Solution

La variation de vitesse est la même, mais elle se produit en $0{,}15\ \mathrm s$. Avec la même orientation :
$$\boxed{\bar a_x=-\frac{25}{0{,}15}\ \mathrm{m\,s^{-2}}\simeq-1{,}7\times10^2\ \mathrm{m\,s^{-2}}}.$$
L'intensité est multipliée par $2{,}5/0{,}15\simeq16{,}7$. Ce rapport se retrouvera dans les tensions si le capteur suit effectivement ces accélérations.

### Q15
> [!INDICATION]
> L'intensité demandée est positive. Vérifier l'unité de la masse avant de l'introduire dans la loi dynamique.

#### Solution

En translation rectiligne, la force d'inertie est opposée à l'accélération d'entraînement et a pour norme $m|\bar a_x|$ dans le modèle à accélération constante. La seule masse chiffrée est $2{,}81\ \mathrm g$. Pour cette masse, exprimée en kilogrammes, on trouve :
$$\begin{aligned}
F_{i,\mathrm{freinage}}&=2{,}81\times10^{-3}\times\frac{25}{2{,}5}\ \mathrm N\simeq0{,}028\ \mathrm N,\\
F_{i,\mathrm{choc}}&=2{,}81\times10^{-3}\times\frac{25}{0{,}15}\ \mathrm N\simeq0{,}47\ \mathrm N.
\end{aligned}$$
La figure distingue une masse mobile et le quartz, alors que le texte chiffre la masse du quartz. Les valeurs ci-dessus utilisent cette donnée comme masse inertielle ; si une autre masse comprime le cristal, il faut la substituer à $m$.

### Q16
> [!INDICATION]
> Lire les unités de $\chi$. Comparer ensuite l'écart des niveaux de tension à une tension seuil que l'on pourrait réaliser.

#### Solution

La sensibilité est donnée en volts par newton. Dans le sens de compression choisi positif, la loi est $U=\chi F_i$. En gardant les forces non arrondies pendant le calcul :
$$\begin{aligned}
U_{\mathrm{freinage}}&=\chi m\frac{25}{2{,}5}\simeq0{,}17\ \mathrm V,\\
U_{\mathrm{choc}}&=\chi m\frac{25}{0{,}15}\simeq2{,}8\ \mathrm V.
\end{aligned}$$
L'écart, voisin de $2{,}6\ \mathrm V$, est **décelable** : un seuil situé nettement entre ces valeurs discrimine les deux cas idéalisés. Cela ne prouve pas encore que le signal réel aura le temps d'atteindre le niveau calculé.

### Q17
> [!INDICATION]
> Comparer deux risques différents : un pic de tension trop élevé lors d'un freinage, et une tension encore trop faible à la fin d'un choc.

#### Solution

Le régime critique est le retour rapide à l'équilibre à la limite des régimes non oscillants. À l'application d'une décélération constante, la tension se rapproche de son plateau sans le dépasser. Un capteur sous-amorti pourrait dépasser le niveau associé au freinage et provoquer un déclenchement intempestif ; un amortissement très fort ralentirait la mesure.

Si la durée de la décélération est trop brève devant le temps de réponse, **la mesure de crête ne représente plus le niveau statique** calculé en Q16. La tension associée au choc peut alors rester sous le seuil. Régler $Q$ ne suffit donc pas : l'échelle de temps $1/\omega_0$ doit elle aussi être suffisamment petite devant la durée du choc.

**II.C — Détecteur de tension**

### Q18
> [!INDICATION]
> Séparer la décision « au-dessus ou en dessous ? » de l'alimentation de la LED. Les deux fonctions n'imposent pas les mêmes contraintes.

> [!INDICATION]
> Partir d'un seuil entre les deux mesures, puis vérifier le fonctionnement du circuit de sortie pour chacune des deux saturations de l'ALI.

#### Solution

**1. Choisir le seuil.** On peut, par exemple, prendre $U_{\rm ref}=1{,}5\ \mathrm V$. Cette valeur est supérieure à celle du freinage et inférieure à celle du choc. Relier une résistance $R_h=90\ \mathrm{k\Omega}$ entre $+15\ \mathrm V$ et le nœud de référence, puis une résistance $R_b=10\ \mathrm{k\Omega}$ entre ce nœud et la masse. Le diviseur, non chargé par l'entrée de l'ALI, fournit
$$U_{\rm ref}=15\ \mathrm V\,\frac{R_b}{R_h+R_b}=1{,}5\ \mathrm V.$$

**2. Comparer.** Orienter le quartz pour que la compression donne la tension positive calculée en Q16. Relier cette tension à l'entrée non inverseuse, la référence à l'entrée inverseuse, et alimenter l'ALI sous $\pm15\ \mathrm V$. Il n'y a pas de liaison de retour de la sortie : l'ALI fonctionne en comparateur. Pour $U<U_{\rm ref}$, la sortie est basse ; pour $U>U_{\rm ref}$, elle est haute.

**3. Alimenter et protéger la LED.** Le trajet en conduction est : sortie de l'ALI, résistance $R_L$, anode de la LED, cathode de la LED à la masse. La puissance maximale fixe d'abord un **plafond** de courant :
$$I_{\max}=\frac{P_{\max}}{U_d}\simeq53\ \mathrm{mA}.$$
Ce plafond n'est pas le courant qu'il faut demander à l'ALI. En majorant sa saturation haute par $15\ \mathrm V$, on obtient la limite de sécurité pour la LED :
$$R_{L,\min}=\frac{15\ \mathrm V-U_d}{I_{\max}}\simeq249\ \Omega.$$
Avec **$R_L=2{,}2\ \mathrm{k\Omega}$**, le niveau haut idéal donne $I\simeq6{,}0\ \mathrm{mA}$ et $P_{\rm LED}\simeq11\ \mathrm{mW}$. En saturation négative, on protège la LED par une diode ordinaire montée en sens inverse à ses bornes, anode de protection à la masse. C'est alors cette diode qui conduit, toujours avec limitation par $R_L$, et la LED reste éteinte. En réalisation pratique, on vérifie que la sortie de l'ALI accepte les courants correspondants ou on utilise un étage de commande.

> [!PIEGE]
> $U_d=1{,}9\ \mathrm V$ est la tension **de la LED en conduction**, pas le seuil du détecteur. Ne pas brancher la LED seule sur une sortie saturée ; ne pas non plus imposer $V_+=V_-$ au comparateur en saturation.

## Partie III — Microgénérateur piézoélectrique

Le modèle se résout en cascade : force vers déplacement, déplacement vers vitesse, vitesse vers courant, puis courant vers tension de charge. Ici les amplitudes complexes sont des **amplitudes de crête**, car le signal réel est la partie réelle de l'amplitude multipliée par $e^{j\omega t}$.

**III.A — Équation mécanique**

### Q19
> [!INDICATION]
> Repérer le membre qui, dans la deuxième loi de Newton, contient l'accélération du système étudié.

#### Solution

$M\ddot z$ est la composante verticale de la dérivée de la quantité de mouvement du système modélisé, de masse constante $M$. C'est donc **le terme d'inertie**, égal à la résultante verticale des forces dans le référentiel terrestre supposé galiléen. Il ne s'agit pas d'une force supplémentaire qu'il faudrait ajouter aux forces extérieures.

### Q20
> [!INDICATION]
> Pour chacun des deux termes, demander ce qui change si l'on inverse le déplacement, puis si l'on inverse la vitesse à déplacement fixé.

#### Solution

La force $-kz$ change de sens avec l'écart à l'équilibre. Elle tend à redresser la poutre fléchie : $k$ est une raideur effective. La force $-\alpha\dot z$ s'oppose au mouvement dans les deux sens. Sa puissance vaut $-\alpha\dot z^2$, négative ou nulle : elle modélise les **pertes** de la vibration, par exemple celles dues aux frottements internes ou au milieu environnant. La première force peut restituer de l'énergie élastique, la seconde la dissipe.

**III.B — Vibration en régime sinusoïdal forcé**

### Q21
> [!INDICATION]
> Écrire également le cosinus de la force comme partie réelle. On peut alors traiter toute l'équation à la même fréquence.

#### Solution

Avec $z(t)=\operatorname{Re}(Z_m e^{j\omega t})$, les amplitudes complexes de $\dot z$ et de $\ddot z$ valent respectivement $j\omega Z_m$ et $-\omega^2Z_m$. La force $F_0\cos(\omega t)$ a pour amplitude complexe $F_0$, réelle. L'équation mécanique devient
$$(k-M\omega^2+j\alpha\omega)Z_m=F_0,$$
d'où
$$\boxed{Z_m=\frac{F_0}{k-M\omega^2+j\alpha\omega}}.$$
À très basse pulsation, cette expression tend bien vers le déplacement statique $F_0/k$.

### Q22
> [!INDICATION]
> Substituer la pulsation imposée avant de prendre le module ou la phase. Quel terme subsiste au dénominateur ?

#### Solution

À la pulsation propre non amortie $\omega_0$, on a $M\omega_0^2=k$. Les contributions d'inertie et de rappel se compensent dans l'équation complexe et il reste
$$Z_m=\frac{F_0}{j\alpha\omega_0}=-j\frac{F_0}{\alpha\omega_0}.$$
Le déplacement a une amplitude $F_0/(\alpha\omega_0)$ et une phase $-\pi/2$ par rapport à la force. Le centre d'inertie décrit donc un mouvement vertical harmonique autour de sa position d'équilibre :
$$\boxed{z(t)=\frac{F_0}{\alpha\omega_0}\sin(\omega_0t)}.$$

> [!PIEGE]
> La question impose $\sqrt{k/M}$. Avec amortissement, ce n'est pas nécessairement la pulsation du maximum d'amplitude du **déplacement**. Il n'y a pas à rechercher ce maximum pour répondre.

### Q23
> [!INDICATION]
> Dériver l'expression réelle du déplacement, ou appliquer directement le facteur de dérivation à son amplitude complexe.

#### Solution

La dérivation du sinus produit un facteur $\omega_0$ qui compense celui de l'amplitude :
$$\boxed{v_z(t)=\frac{F_0}{\alpha}\cos(\omega_0t)}.$$
La vitesse a pour amplitude complexe $F_0/\alpha$, **réelle positive**. On peut vérifier qu'à cette pulsation $\alpha v_z(t)=F_E(t)$ : la force excitatrice équilibre à tout instant le terme d'amortissement dans l'équation.

**III.C — Puissance récupérée**

### Q24
> [!INDICATION]
> Même immobile, à quel dipôle électrique font penser deux faces métalliques séparées par une lame isolante ?

#### Solution

La capacité $C_0$ est celle du sandwich électrode–diélectrique–électrode formé par la lame. Elle peut stocker des charges même en l'absence de vitesse mécanique. Le générateur de courant représente, lui, la conversion liée au mouvement : il ne faut pas identifier $C_0$ à la charge d'utilisation $R$.

### Q25
> [!INDICATION]
> Faire apparaître une puissance au numérateur en associant une force et une vitesse.

#### Solution

Le rapport force sur tension se mesure en $\mathrm{N\,V^{-1}}$. En multipliant par une vitesse, on obtient
$$[\beta v_z]=\frac{\mathrm{N\,m\,s^{-1}}}{\mathrm V}.$$
Une force multipliée par une vitesse a l'unité d'une puissance, et une puissance divisée par une tension a celle d'un courant. **L'unité de $\beta v_z$ est donc l'ampère.**

### Q26
> [!INDICATION]
> Le courant de la source ne traverse pas intégralement la résistance. Quelle grandeur est commune aux deux branches passives ?

#### Solution

La tension est commune au condensateur et à la résistance. Compter le courant de source entrant au nœud de potentiel $V$, les courants dans les branches passives quittant ce nœud. Leurs amplitudes complexes ont pour somme
$$\frac{V_m}{R}+j\omega_0 C_0V_m=\beta\,\frac{F_0}{\alpha}.$$
Il en résulte
$$\boxed{V_m=\frac{\beta F_0R}{\alpha(1+j\omega_0RC_0)}}.$$
Le terme $\omega_0RC_0$ compare l'admittance du condensateur à celle de la résistance. S'il est très petit, presque tout le courant passe dans $R$ ; le résultat se réduit alors au courant de source multiplié par $R$.

### Q27
> [!INDICATION]
> Partir de la puissance instantanée dans la résistance. Que devient le carré d'un cosinus lorsqu'on le moyenne sur une période ?

#### Solution

Dans la résistance, la puissance instantanée vaut $V(t)^2/R$. Avec l'amplitude de crête $|V_m|$, la moyenne de $V(t)^2$ est $|V_m|^2/2$, indépendamment du déphasage de la tension. La puissance recherchée est donc
$$P=\frac{|V_m|^2}{2R}.$$
En utilisant $|1+ju|^2=1+u^2$, on obtient
$$\boxed{P=\frac{\beta^2F_0^2R}{2\alpha^2[1+(\omega_0RC_0)^2]}}.$$
À paramètres fixés, doubler l'amplitude de la force double celle de la tension mais **multiplie la puissance par quatre**. La formule tend bien vers zéro en court-circuit, faute de tension, et en circuit ouvert, faute de courant dans la charge.

> [!METHODE]
> En régime sinusoïdal, annoncer « crête » ou « efficace » avant le calcul d'une puissance. Avec une amplitude efficace, le facteur $1/2$ ne serait pas à introduire.

## Partie IV — Oscillateurs

Le signe à conserver est celui d'un **tour complet** : amplifier, filtrer, puis réinjecter. On définit d'abord le retour avec un signe de soustraction explicite. Le modèle du quartz en fin de partie relève d'un autre calcul : il faut déterminer les zéros et les pôles de l'impédance d'un dipôle.

**IV.A — Rôle de la contre-réaction**

### Q28
> [!INDICATION]
> Identifier quelle tension entre dans le bloc $H$, sans utiliser pour l'instant le bloc de retour.

#### Solution

La définition d'une fonction de transfert est le rapport de l'amplitude complexe de sortie à celle d'entrée. Le bloc $H$ reçoit $v_e$, et non directement $v_1$. Sa relation constitutive est donc
$$\boxed{v_s=H(j\omega)v_e}.$$

### Q29
> [!INDICATION]
> Nommer d'abord la tension à la sortie du second quadripôle. Écrire ensuite l'addition des tensions en précisant le sens choisi pour la tension d'erreur.

#### Solution

Le bloc $K$ reçoit $v_s$ et renvoie une tension $v_r=K(j\omega)v_s$. On adopte pour $v_e$ le sens « tension extérieure moins tension de retour ». Dans cette convention de contre-réaction,
$$v_e=v_1-v_r,$$
soit
$$\boxed{v_1=v_e+K(j\omega)v_s}.$$
L'orientation est importante : les modules de $v_e$ et de $v_r$ ne s'additionnent pas en général. C'est une loi écrite entre **tensions complexes orientées**.

### Q30
> [!INDICATION]
> Éliminer la tension interne sans diviser tout de suite par une expression pouvant s'annuler.

#### Solution

En reportant Q29 dans Q28, on trouve $v_s=H(v_1-Kv_s)$. On rassemble les termes en $v_s$ :
$$(1+HK)v_s=Hv_1.$$
Pour une réponse forcée avec dénominateur non nul :
$$\boxed{A(j\omega)=\frac{H}{1+HK}}.$$

> [!METHODE]
> On rencontre aussi la notation d'un retour **signé** $K_{\rm alg}=-K$, additionné à l'entrée. Le dénominateur s'écrit alors $1-HK_{\rm alg}$. Ce sont les mêmes équations si le signe est changé partout et pas seulement dans la formule du gain.

### Q31
> [!INDICATION]
> Revenir à l'équation avant division et annuler l'excitation externe. Ne pas annuler la tension interne pour autant.

#### Solution

Avec $v_1=0$, on obtient $(1+HK)v_s=0$. Pour qu'une solution sinusoïdale de sortie non nulle soit possible à une pulsation $\omega>0$, il faut
$$\boxed{HK=-1}.$$
En effet, en partant de $v_e$ et en parcourant la boucle sans excitation externe, on retrouve $-KHv_e$. Le nombre complexe qui multiplie le signal après **tout le tour**, signe de réinjection compris, doit être $+1$. Il s'agit d'une condition d'entretien en régime linéaire, pas d'un calcul de l'amplitude de sortie.

### Q32
> [!INDICATION]
> Prendre le module du critère complexe. Imaginer une boucle qui restituerait une amplitude plus petite à chaque passage.

#### Solution

Le module d'un produit est le produit des modules, et $|-1|=1$. Donc
$$\boxed{|H|\,|K|=1}\qquad\text{(R1)}.$$
L'atténuation d'un quadripôle doit être exactement compensée par le gain de l'autre pour que l'amplitude soit reproduite après un tour.

### Q33
> [!INDICATION]
> Prendre l'argument du même critère, sans perdre le signe réel du produit.

#### Solution

Dans la convention soustractive de Q29, on prend l'argument de $-1$, ce qui donne
$$\boxed{\arg H+\arg K=\pi\pmod{2\pi}}\qquad\text{(R2)}.$$
La soustraction à la réinjection apporte une autre demi-période de phase. Ainsi, pour le produit signé $-HK$, la phase totale est nulle modulo $2\pi$ : le signal se reproduit **en phase** après un tour.

**IV.B — Filtre de Wien**

### Q34
> [!INDICATION]
> La sortie est à vide. Regrouper les quatre dipôles en deux impédances formant un diviseur.

> [!INDICATION]
> Pour simplifier, introduire la pulsation réduite $\omega RC$ et calculer l'inverse du rapport de transfert.

#### Solution

Avec $x=\omega RC$, la branche entre l'entrée et la sortie a pour impédance $Z_s=R(1+1/(jx))$. La branche entre la sortie et la masse a pour admittance $(1+jx)/R$, donc pour impédance $Z_p=R/(1+jx)$. Aucun courant ne sort vers une charge externe ; le diviseur est applicable :
$$K=\frac{Z_p}{Z_s+Z_p}.$$
L'inversion évite une réduction de fractions imbriquées :
$$\begin{aligned}
\frac{1}{K}&=1+\frac{Z_s}{Z_p}\\
&=1+\left(1+\frac{1}{jx}\right)(1+jx)\\
&=3+j(x-1/x).
\end{aligned}$$
D'où
$$\boxed{K(j\omega)=\frac{1}{3+j(\omega RC-1/(\omega RC))}}.$$

### Q35
> [!INDICATION]
> Pour tracer le gain, déterminer les deux équivalents extrêmes puis chercher où cesse la croissance. L'ordonnée demandée n'est pas en décibels.

#### Solution

Le gain linéaire vaut
$$|K|=\frac{1}{\sqrt{9+(x-1/x)^2}}.$$
Pour $x\ll1$, le terme $1/x$ domine en valeur absolue et $|K|\sim x$. Pour $x\gg1$, on a au contraire $|K|\sim1/x$. Entre les deux, la fonction $x-1/x$ est strictement croissante et change de signe à $1$. Son carré décroît d'abord puis croît.

| Pulsation réduite $x$ | $0^+$ | De $0$ à $1$ | $1$ | De $1$ à $+\infty$ | $+\infty$ |
|---|---|---|---|---|---|
| Gain | $0$ en limite | Croissant | $1/3$ | Décroissant | $0$ en limite |

La courbe part donc de l'origine avec une tangente de pente $RC$ en fonction de $\omega$, présente un sommet arrondi, puis redescend asymptotiquement vers l'axe des pulsations. Elle est symétrique par $x\mapsto1/x$ **en échelle logarithmique** de pulsation, pas en échelle linéaire.

### Q36
> [!INDICATION]
> Au sommet, quelle partie du dénominateur de $K$ disparaît ? En déduire également la phase transmise.

#### Solution

Le minimum du module du dénominateur correspond à $x-1/x=0$. La pulsation étant positive, $x=1$, soit
$$\boxed{\omega_0=\frac{1}{RC}}.$$
Il reste $K=1/3$. **Le gain maximal vaut $1/3$ et le déphasage est nul** : le filtre de Wien ne crée pas d'amplification à la résonance, il sélectionne une fréquence et atténue le signal d'un facteur trois.

**IV.C — Filtre de Wien inséré dans le montage à ALI**

### Q37
> [!INDICATION]
> Évaluer séparément l'impédance du condensateur à la pulsation choisie. Garder son caractère complexe.

#### Solution

Comme $\omega_0RC=1$, l'impédance du condensateur est $1/(j\omega_0C)=-jR$. L'addition en série donne
$$\boxed{Z_s=R-jR=R(1-j)}.$$
Les deux impédances ont le même module, mais pas la même phase : leur somme ne vaut pas $2R$.

### Q38
> [!INDICATION]
> Cette fois, ce sont les admittances qui s'ajoutent. Rationaliser l'expression pour faciliter la comparaison avec Q37.

#### Solution

À la pulsation choisie, l'admittance de la branche parallèle est $(1+j)/R$. Son inverse vaut
$$\boxed{Z_p=\frac{R}{1+j}=\frac{R(1-j)}{2}}.$$
Les branches série et parallèle ont donc exactement le même argument à cette pulsation, avec des modules différents.

### Q39
> [!INDICATION]
> Quelle impédance porte la tension $v$ ? Comparer les deux impédances avant d'effectuer la division complexe.

#### Solution

La tension $v$ est celle de la branche parallèle. L'entrée de l'ALI ne prélève pas de courant ; en orientant $v$ et $v_s$ à partir de la même référence, on a
$$\frac{v}{v_s}=\frac{Z_p}{Z_s+Z_p}.$$
Or $Z_s=2Z_p$. Le rapport est donc réel positif, et
$$\boxed{\left|\frac{v}{v_s}\right|=\frac13}.$$
On retrouve à la fois l'atténuation et l'absence de déphasage de IV.B. Le filtre n'a pas changé de comportement lorsqu'on l'a raccordé à l'entrée idéale.

### Q40
> [!INDICATION]
> Nommer les trois nœuds : sortie, entrée inverseuse, extrémité libre de $R_1$. Ne pas identifier une différence de potentiel entre deux nœuds à un potentiel par rapport à la masse.

#### Solution

L'entrée non inverseuse est au potentiel de retour $v$. L'entrée inverseuse est donc elle aussi à $v$. Notons $L$ le point où arrive $R_1$ du côté opposé à l'entrée inverseuse. Son potentiel par rapport à la masse est $v_1$. La tension d'erreur orientée comme en Q29 est $v_e=v_1-v$ : c'est aussi la différence de potentiel de $L$ au nœud inverseur.

Le courant entrant par $R_1$ ressort par $R_2$, soit
$$\frac{v_1-v}{R_1}=\frac{v-v_s}{R_2}.$$
Cela donne, sans supposer $v_1=0$,
$$\boxed{v=v_s+\frac{R_2}{R_1}v_e}.$$

> [!PIEGE]
> Mettre $L$ à la masse dès cette question supprimerait l'entrée externe avant d'avoir identifié le rapport demandé. On ne le fera que pour étudier l'oscillation autonome.

### Q41
> [!INDICATION]
> Combiner les relations du filtre et du nœud inverseur à la pulsation choisie. Bien vérifier quelle tension apparaît au dénominateur de $H$.

#### Solution

À $\omega_0$, on remplace $v$ par $v_s/3$ dans Q40 :
$$\frac{v_s}{3}-v_s=\frac{R_2}{R_1}v_e.$$
On en déduit, avec $v_e$ orientée de $v$ vers $L$,
$$\boxed{H(j\omega_0)=-\frac{3R_2}{2R_1}}.$$
Il s'agit de $v_s/v_e$, et non de $v_s/v$. C'est pourquoi le résultat n'est pas simplement la formule du gain d'un amplificateur non inverseur. Si l'on oriente la flèche de $v_e$ en sens opposé, le rapport $v_s/v_e$ change de signe et l'équation de réinjection doit être modifiée en même temps.

### Q42
> [!INDICATION]
> Vérifier l'argument puis le module du produit. On peut aussi repartir du circuit autonome : quel gain doit compenser le facteur d'atténuation du pont ?

#### Solution

Dans la convention adoptée, $H$ est négatif et $K=1/3$ positif ; la condition de phase est satisfaite. Le produit à la fréquence choisie est
$$HK=-\frac{R_2}{2R_1}.$$
Il vaut $-1$ si **$R_2=2R_1$**. Un exemple de choix est $R_1=10\ \mathrm{k\Omega}$ et $R_2=20\ \mathrm{k\Omega}$.

Vérification indépendante des flèches intermédiaires : pour $v_1=0$, $L$ est à la masse et la partie amplificatrice impose
$$v_s=\left(1+\frac{R_2}{R_1}\right)v.$$
Le Wien renvoie $v=v_s/3$. Un signal peut se maintenir si le premier facteur vaut trois. L'égalité de gains décrit l'entretien idéal ; elle ne fixe pas l'amplitude et ne garantit pas le démarrage à partir d'un état rigoureusement nul.

**IV.D — Modèle électrique du quartz**

### Q43
> [!INDICATION]
> Raisonner branche par branche. Si deux impédances tendent toutes les deux vers l'infini, cela ne suffit pas à éliminer l'une devant l'autre.

#### Solution

Le quartz est modélisé par une branche $RLC$ série en parallèle avec $C_0$. À très basse fréquence, dans la branche série, $1/(j\omega C)$ domine à la fois $R$ et $j\omega L$. L'admittance de cette branche est donc équivalente à $j\omega C$. En ajoutant celle de $C_0$, on trouve un **condensateur équivalent de capacité $C+C_0$**, soit un circuit ouvert dans la limite continue.

À très haute fréquence, l'inductance domine dans la branche série. Son admittance tend vers zéro alors que celle de $C_0$ croît en module. Le quartz est alors équivalent à **$C_0$ seul**, soit un court-circuit dans la limite de pulsation infinie. Plus précisément :
$$\begin{aligned}
Z_{AB}&\sim\frac{1}{j\omega(C+C_0)} &&(\omega\to0),\\
Z_{AB}&\sim\frac{1}{j\omega C_0} &&(\omega\to\infty).
\end{aligned}$$

### Q44
> [!INDICATION]
> Une pulsation remarquable peut correspondre à un court-circuit de la branche série. Pour l'autre, chercher quand les courants réactifs des deux branches se compensent.

> [!INDICATION]
> Écrire l'admittance totale avant de chercher le pôle d'impédance. On n'a pas besoin de lire une graduation de la figure 12.

#### Solution

On pose $R=0$ dans le modèle idéal de la courbe. La branche série a pour impédance $j\omega L+1/(j\omega C)$. Quand cette somme est nulle, elle court-circuite le quartz entier : c'est la résonance série
$$\boxed{\omega_s=\frac{1}{\sqrt{LC}}}.$$

Pour trouver l'autre pulsation, écrivons la somme des admittances :
$$Y_{AB}=j\omega\left(C_0+\frac{C}{1-LC\omega^2}\right).$$
À pulsation non nulle, l'admittance s'annule lorsque $C_0(1-LC\omega^2)+C=0$. C'est l'antirésonance :
$$\boxed{\omega_p=\sqrt{\frac{C+C_0}{LCC_0}}=\omega_s\sqrt{1+\frac{C}{C_0}}}.$$
Elle est située **au-dessus** de $\omega_s$. Dans le modèle sans pertes, la partie imaginaire de l'impédance passe par zéro en $\omega_s$ et a une asymptote verticale en $\omega_p$. Une résistance non négligeable ne laisserait pas subsister ces valeurs idéales de module nul et infini.

### Q45
> [!INDICATION]
> Avec la convention $e^{j\omega t}$, regarder le signe de la partie imaginaire de l'impédance d'un simple condensateur. Puis dresser le tableau de signes pour le quartz.

#### Solution

L'impédance d'un condensateur vaut $-j/(\omega C)$ : sa partie imaginaire est négative. Pour le quartz idéal, on inverse l'expression de Q44 :
$$\operatorname{Im}Z_{AB}=-\frac{1-LC\omega^2}{\omega(C+C_0-LCC_0\omega^2)}.$$
Le facteur du numérateur change de signe en $\omega_s$ et celui du dénominateur en $\omega_p$, avec $\omega_s<\omega_p$.

| Intervalle | Signe de $\operatorname{Im}Z_{AB}$ | Comportement |
|---|---|---|
| $0<\omega<\omega_s$ | Négatif | Capacitif |
| $\omega_s<\omega<\omega_p$ | Positif | Inductif |
| $\omega>\omega_p$ | Négatif | Capacitif |

Les deux intervalles capacitifs sont donc **$]0,\omega_s[$ et $]\omega_p,+\infty[$**. Les bornes de résonance et d'antirésonance ne sont pas incluses.

## Bilan

- **Décider du régime de l'ALI avant d'écrire ses équations.** L'égalité des potentiels d'entrée résout les montages linéaires de I et IV ; elle serait fausse pour la décision à deux saturations de Q18.
- **Séparer statique et dynamique.** Le plateau d'un accéléromètre donne sa sensibilité, mais sa durée d'établissement conditionne la détection d'un choc.
- **Choisir la grandeur adaptée à la question.** Un module sert à chercher un gain maximal ; la valeur complexe, signe compris, sert à détecter une opposition de phase ou à fermer une boucle. Le carré d'une valeur efficace sert au calcul de puissance.
- **Deux vérifications à refaire sans calcul long :** retrouver le rapport des résistances de Wien en annulant l'entrée extérieure ; prévoir les deux intervalles capacitifs du quartz en combinant ses limites de fréquence avec l'ordre de son zéro et de son pôle.
