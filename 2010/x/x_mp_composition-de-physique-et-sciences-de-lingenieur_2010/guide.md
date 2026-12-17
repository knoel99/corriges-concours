# X MP — Composition de physique et sciences de l’ingénieur 2010 · Corrigé guidé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | GPT-6.2 Sol | ultra · standard | non renseignée | — |

## Présentation du sujet

Le sujet de quatre heures suit le fonctionnement d’un lecteur de CD, de l’avance du chariot à la détection du faisceau réfléchi. Les calculatrices sont autorisées. Les deux parties ont chacune leur numérotation, avec 26 questions de mécanique et d’asservissement, puis 25 questions d’optique. La partie optique fournit le principe physique des mesures utilisées dans la boucle étudiée en première partie.

En mécanique, les questions I.1 à I.7 mobilisent la cinématique polaire et les torseurs. Les questions I.8 à I.21 enchaînent bilan dynamique, modes propres, élasticité, force de Laplace et transformation de Laplace. I.22 à I.26 demandent de modéliser un capteur et de dimensionner une correction à avance de phase. En optique, II.1 à II.10 concernent la polarisation, la diffraction et la réfraction. II.11 à II.25 exploitent la construction des rayons pour comprendre comment le détecteur sépare les défauts de focalisation et de suivi de piste.

I.1 à I.4, I.16 à I.20 et II.1 à II.10 fournissent des points d’entrée directs. Pour les questions plus longues, un schéma coté et une expression littérale permettent de continuer avec les résultats précédents, même si une lecture de figure ou une application numérique prend du temps. On peut aborder II.17 à II.19 indépendamment du calcul des traits focaux. Cherchez chaque question avant de déplier l’indication, puis reprenez le calcul avant de consulter la solution.

## Partie I — Aspects de la mécanique d’un lecteur de CD

**I.1. Caractéristiques cinématiques des éléments du lecteur**

**Rappel de cours.** En coordonnées polaires, le déplacement élémentaire a une composante radiale $dr$ et une composante orthoradiale $r\,d\theta$. L’élément de longueur est la norme de ce déplacement. Le pas d’une spirale d’Archimède est la variation de rayon sur un tour entier. Ces deux faits permettent de calculer la vitesse d’avance et de contrôler la validité de l’approximation par des cercles.

### Q1

> [!INDICATION]
> Paramétrez le rayon en fonction de l’angle puis calculez la norme du déplacement élémentaire. Comparez le pas par radian au plus petit rayon.

#### Solution

Notons $b=p/(2\pi)$ l’accroissement du rayon par radian. Le rayon s’écrit $r=r_0+b(\theta-\theta_0)$. L’élément d’arc en coordonnées polaires donne la longueur exacte.

$$L=\frac{1}{b}\int_{r_0}^{r_1}\sqrt{r^2+b^2}\,dr$$

$$L=\frac{r_1\sqrt{r_1^2+b^2}-r_0\sqrt{r_0^2+b^2}}{2b}+\frac{b}{2}\ln\!\left(\frac{r_1+\sqrt{r_1^2+b^2}}{r_0+\sqrt{r_0^2+b^2}}\right)$$

La correction due à $b$ sous le radical est inférieure à $\tfrac b2\ln(r_1/r_0)$, soit $1{,}1\times10^{-7}\,\mathrm m$. Ainsi,

$$L\simeq\frac{\pi(r_1^2-r_0^2)}{p}$$

$$\boxed{L\simeq 5{,}38\ \mathrm{km}}$$

> [!METHODE]
> Une approximation par des tours circulaires revient à intégrer la circonférence $2\pi r$ contre le nombre de tours par unité de rayon. La formule d’arc permet en plus d’estimer l’erreur commise.

### Q2

> [!INDICATION]
> Reliez le temps de lecture à la distance réellement parcourue le long de la piste.

#### Solution

La lecture à vitesse de défilement constante parcourt la totalité de la piste.

$$T=\frac LV$$

$$\boxed{T\simeq 4{,}48\times10^3\ \mathrm s}$$

Cela représente environ $74{,}7$ minutes.

> [!METHODE]
> Convertissez le pas et les rayons dans une même unité dès Q1. Une vérification d’ordre de grandeur consiste à multiplier une circonférence moyenne par le nombre de tours.

### Q3

> [!INDICATION]
> Quelle composante de la vitesse est proportionnelle à $r\omega$ ? Reprenez l’élément d’arc pour tenir compte du faible pas.

#### Solution

Le module de la vitesse angulaire est lié à la vitesse de parcours de la piste par $V=\omega\sqrt{r^2+b^2}$.

$$\omega(r)=\frac{V}{\sqrt{r^2+b^2}}$$

$$\omega(r)\simeq\frac Vr$$

La courbe sur $[r_0,r_1]$ est une branche décroissante, convexe et presque hyperbolique. En tours par minute, la valeur est $60\omega/(2\pi)$.

| Rayon | $\omega$ en $\mathrm{rad\,s^{-1}}$ | Vitesse en $\mathrm{tr\,min^{-1}}$ |
| --- | ---: | ---: |
| $r_0=25\ \mathrm{mm}$ | 48,0 | 458 |
| $r_1=58\ \mathrm{mm}$ | 20,7 | 198 |

~~~text
ω
↑
│ ●
│  ╲
│   ╲
│    ╰──────●
└─┬─────────┬──► r
  r0        r1
~~~

> [!METHODE]
> Pour passer des radians par seconde aux tours par minute, divisez d’abord par $2\pi$ puis multipliez par 60. Placez les deux points calculés avant de tracer l’allure.

### Q4

> [!INDICATION]
> Combien de micromètres la tête doit-elle avancer pour chaque tour de disque ?

#### Solution

Le spot avance radialement de $p$ par tour. On prend le sens radial sortant positif.

$$\dot u(r)=\frac{p}{2\pi}\omega(r)$$

La vitesse est positive et décroissante.

$$\boxed{\dot u_0\simeq 12{,}2\ \mathrm{\mu m\,s^{-1}}}$$

$$\boxed{\dot u_1\simeq 5{,}27\ \mathrm{\mu m\,s^{-1}}}$$

**I.2. Une solution technologique pour le déplacement du spot laser**

**Rappel de cours.** Le torseur cinématique d’un solide comporte une rotation commune à tous les points et une vitesse évaluée au point choisi. Pour passer d’un point à un autre, on ajoute le produit vectoriel de cette rotation par le vecteur entre les points. Dans un assemblage de liaisons en parallèle, le mouvement du solide doit satisfaire toutes les contraintes à la fois.

### Q5

> [!INDICATION]
> Comptez les translations et les rotations autorisées par chaque torseur, puis repérez la direction ou la normale de la liaison correspondante.

#### Solution

Les torseurs en $A$ et $B$ autorisent trois rotations et une translation selon $\vec x$. Ce sont des **liaisons linéaires annulaires d’axe $\vec x$**. Le torseur en $C$ interdit seulement la translation normale selon $\vec z$. C’est une **liaison ponctuelle de normale $\vec z$**. Le graphe comporte deux sommets et trois arêtes en parallèle.

~~~text
Ba ── linéaire annulaire en A, axe x ── Ch
Ba ── linéaire annulaire en B, axe x ── Ch
Ba ── ponctuelle en C, normale z ───── Ch
~~~

> [!METHODE]
> Chaque contact relie directement les mêmes deux solides. Dans le graphe, il faut donc représenter trois arêtes entre les deux sommets.

### Q6

> [!INDICATION]
> Transportez le torseur du chariot de $A$ à $B$ pour restreindre la direction de la rotation.

> [!INDICATION]
> Utilisez ensuite le transport de $A$ à $C$ et projetez dans la direction où la vitesse s’annule.

#### Solution

Comme $A$ et $B$ sont sur le même axe selon $\vec x$, la relation de transport $\vec V_B-\vec V_A=\vec\Omega\times\overrightarrow{AB}$ et les contraintes transversales en $A$ et $B$ imposent $\vec\Omega=\dot\alpha\,\vec x$. Le point $C$ est décalé selon $\vec y$. En projetant le transport de $A$ à $C$ sur $\vec z$, on obtient

$$0=\dot\alpha\,(\overrightarrow{AC}\cdot\vec y)$$

D’où $\dot\alpha=0$. La translation selon $\vec x$ satisfait les trois liaisons. L’ensemble équivaut à une **glissière d’axe $\vec x$**, de torseur cinématique en $A$

$$\boxed{\left\{\mathcal V(\mathrm{Ch}/\mathrm{Ba})\right\}_A=\left.\begin{pmatrix}\vec 0\\ \dot u\,\vec x\end{pmatrix}\right|_A}$$

Pour voir le rang directement, notez que les deux contraintes en $A$ éliminent $\vec V_A\cdot\vec y$ et $\vec V_A\cdot\vec z$. Les deux contraintes en $B$ bloquent ensuite les rotations selon $\vec y$ et $\vec z$. La dernière contrainte, en $C$, supprime la rotation restante. Chaque groupe fournit donc une information nouvelle.

> [!METHODE]
> L’efficacité du point $C$ dépend de son bras de levier transversal. Si $C$ se trouvait sur la droite $AB$, sa contrainte normale ne bloquerait pas la rotation résiduelle.

### Q7

> [!INDICATION]
> Comptez les contraintes apportées par chaque liaison et comparez ce total avec ce qu’impose la mobilité trouvée en Q6.

#### Solution

Les deux linéaires annulaires apportent chacune deux contraintes et le contact ponctuel en apporte une. La mobilité est $m_{\mathrm{cin}}=1$, ce qui donne cinq contraintes indépendantes pour les six composantes du mouvement relatif.

$$h=(2+2+1)-(6-1)$$

$$\boxed{h=0}$$

Le guidage est **isostatique**. Les cinq contraintes maintiennent le chariot sans imposer de contrainte redondante dans le modèle idéal.

> [!METHODE]
> Une redondance se verrait par un total supérieur au nombre de contraintes indépendantes. Le rang s’obtient ici à partir de la mobilité du chariot.

**I.3. Dynamique du déplacement radial du chariot**

**Rappel de cours.** Un ressort de torsion emmagasine une énergie proportionnelle au carré de l’angle relatif de ses extrémités. Avec deux coordonnées généralisées, la recherche d’un mode propre revient à trouver les mouvements harmoniques compatibles avec les équations libres. La nullité du déterminant vient du fait qu’un vecteur d’amplitude non nul doit appartenir au noyau de la matrice dynamique.

### Q8

> [!INDICATION]
> Quel écart angulaire déforme l’arbre ? Choisissez le signe du couple sur l’extrémité entraînée en supposant le moteur en avance.

#### Solution

L’arbre élastique tend à réduire l’écart entre l’angle du moteur et celui de l’entrée de la transmission. Le couple sur cette dernière est

$$\boxed{C_1=K_t(\theta_m-\theta_1)}$$

> [!METHODE]
> Identifiez le solide sur lequel le couple est appliqué avant de lui donner un signe. L’arbre applique à ses deux extrémités des couples opposés.

### Q9

> [!INDICATION]
> Faites le bilan autour de l’axe du rotor et attribuez à chaque action son moment projeté.

#### Solution

Sur le rotor agissent le couple moteur $C_m$, la réaction élastique de couple $-C_1$, les actions du guidage et le poids. La liaison pivot parfaite et le poids ne créent aucun moment autour de l’axe de rotation dans le modèle représenté. Le théorème du moment dynamique projeté sur cet axe donne

$$I_m\ddot\theta_m=C_m-C_1$$

$$\boxed{I_m\ddot\theta_m+K_t(\theta_m-\theta_1)=C_m}$$

> [!METHODE]
> Le modèle de pivot parfait élimine le couple de guidage autour de son propre axe. Les composantes d’effort et de moment sur les autres axes n’entrent pas dans cette équation scalaire.

### Q10

> [!INDICATION]
> Isolez le chariot et projetez la résultante extérieure selon le degré de liberté.

#### Solution

Le chariot reçoit son poids, les réactions du guidage et la poussée de la crémaillère. Le poids est vertical et la glissière parfaite ne transmet aucun effort selon l’axe de translation. Le théorème de la résultante dynamique sur cet axe donne

$$\boxed{M\ddot u=F_p}$$

> [!METHODE]
> Pour un solide en translation pure, tous les points ont la même accélération. La résultante dynamique se calcule donc à partir de la masse totale et de l’accélération de la crémaillère.

### Q11

> [!INDICATION]
> Remplacez l’angle côté transmission par le déplacement, puis exprimez le couple transmis de deux façons.

#### Solution

La relation cinématique donne $\theta_1=u/K_e$. La loi d’effort et Q10 donnent $C_1=K_e M\ddot u$. En substituant dans les équations du rotor et de l’arbre, on obtient

$$\boxed{I_m\ddot\theta_m+K_t\theta_m-\frac{K_t}{K_e}u=C_m}$$

$$\boxed{M\ddot u-\frac{K_t}{K_e}\theta_m+\frac{K_t}{K_e^2}u=0}$$

> [!METHODE]
> Pour mettre la seconde équation sous forme dynamique, divisez la relation de couple par $K_e$. On retrouve naturellement le même coefficient de couplage dans les deux équations.

### Q12

> [!INDICATION]
> Rangez les coefficients dans l’ordre fixé par le vecteur $X$. Distinguez ce qui multiplie la position de ce qui multiplie l’accélération.

#### Solution

Dans les coordonnées $(\theta_m,u)$, le système $\mathsf M\ddot X+\mathsf KX=F$ s’écrit avec

$$X=\begin{pmatrix}\theta_m\\u\end{pmatrix}$$

$$\mathsf M=\begin{pmatrix}I_m&0\\0&M\end{pmatrix}$$

$$\mathsf K=K_t\begin{pmatrix}1&-1/K_e\\-1/K_e&1/K_e^2\end{pmatrix}$$

$$F=\begin{pmatrix}C_m\\0\end{pmatrix}$$

Les coefficients numériques dans les unités SI valent

$$\boxed{\mathsf M=\begin{pmatrix}1{,}25\times10^{-10}&0\\0&5{,}00\times10^{-4}\end{pmatrix}}$$

$$\boxed{\mathsf K=\begin{pmatrix}0{,}785&-1{,}9625\times10^4\\-1{,}9625\times10^4&4{,}90625\times10^8\end{pmatrix}}$$

> [!METHODE]
> La symétrie de la matrice de raideur provient de l’énergie de torsion. Ses coefficients mélangent des unités parce que les coordonnées généralisées sont un angle et une longueur.

### Q13

> [!INDICATION]
> Substituez le mouvement harmonique dans l’équation libre et imposez une condition pour une amplitude non nulle.

> [!INDICATION]
> Examinez également un mouvement qui laisse l’arbre sans torsion. Que devient la force de rappel dans ce cas ?

#### Solution

L’amplitude $A$ vérifie $(\mathsf K-\omega^2\mathsf M)A=0$. Pour obtenir un mode non nul, il faut annuler le déterminant. Comme $\det\mathsf K=0$, la condition s’écrit

$$I_m M\omega^4-K_t\left(M+\frac{I_m}{K_e^2}\right)\omega^2=0$$

$$\boxed{\omega^4-(9{,}8753\times10^{11}\ \mathrm{s^{-2}})\,\omega^2=0}$$

La fréquence nulle correspond au déplacement sans torsion $u=K_e\theta_m$. Ce mode peut aussi évoluer à vitesse constante. Le mode élastique a pour pulsation positive $\sqrt{K_t(1/I_m+1/(MK_e^2))}$. Les deux fréquences propres sont donc

$$\boxed{f_1=0\ \mathrm{Hz}}$$

$$\boxed{f_2\simeq1{,}58\times10^5\ \mathrm{Hz}}$$

Le système **possède un mode oscillant** et un mode rigide.

L’équation temporelle du mode libre sans torsion est une accélération nulle. Elle admet un déplacement constant ou affine en $t$. Le fait que l’essai exponentiel à fréquence nulle ne donne que le déplacement constant ne retire pas la solution de dérive de l’équation différentielle.

> [!METHODE]
> Calculez le déterminant symboliquement avant toute application numérique. Un arrondi séparé des coefficients peut faire disparaître la singularité exacte et créer une fréquence artificielle. Le mode rigide correspond aux trajectoires pour lesquelles l’énergie élastique reste nulle.

**I.4. Système de suivi de la piste spirale**

**Rappel de cours.** La raideur ramenée à un déplacement est le coefficient du terme quadratique de l’énergie, une fois celle-ci exprimée dans cette coordonnée. La dérivée de l’énergie donne l’opposé de la force de rappel. Pour un actionneur électrodynamique idéal, la puissance associée à la force mécanique se retrouve dans la puissance de la force électromotrice de mouvement. Ce lien permet de vérifier les signes choisis dans les équations électrique et mécanique.

### Q14

> [!INDICATION]
> Exprimez la projection radiale d’une biellette. Pour l’équilibre, utilisez le travail virtuel et comptez les zones amincies de la figure 8.

#### Solution

Soit $\ell_r$ la distance entre les amincissements d’une biellette du parallélogramme de la figure 8. Avec les sens positifs du dessin, le déplacement radial est

$$x_r=\ell_r\sin\alpha_r$$

Les quatre amincissements tournent chacun d’un angle de module $\alpha_r$. Leur énergie élastique totale est $2c\alpha_r^2$. À l’équilibre, le travail virtuel de $f_r$ compense la variation de cette énergie.

$$f_r\ell_r\cos\alpha_r=4c\alpha_r$$

Sur la branche des petits mouvements, cela donne

$$f_r=\frac{4c\,\arcsin(x_r/\ell_r)}{\ell_r\sqrt{1-(x_r/\ell_r)^2}}$$

> [!METHODE]
> Les amincissements peuvent tourner avec des signes opposés, mais leurs énergies s’ajoutent. Le travail de la force motrice est lié au déplacement du support, dont la dérivée par rapport à l’angle introduit le cosinus.

### Q15

> [!INDICATION]
> Développez la loi d’équilibre autour de la position non déformée et identifiez le coefficient de rappel.

#### Solution

Au premier ordre, $x_r\simeq \ell_r\alpha_r$ et $\cos\alpha_r\simeq 1$. La force appliquée à l’équilibre est donc $f_r\simeq 4cx_r/\ell_r^2$. La force élastique correspondante est de signe opposé.

$$\boxed{k_r=\frac{4c}{\ell_r^2}}$$

> [!METHODE]
> Contrôlez la dimension à la fin. Une raideur de torsion par radian divisée par une longueur au carré donne une raideur de translation en force par longueur, les radians étant sans dimension.

### Q16

> [!INDICATION]
> Projetez le principe fondamental de la dynamique sur l’axe radial. Transformez ensuite l’équation autonome en conditions initiales nulles.

#### Solution

Sur l’axe radial agissent la force motrice $f_r$, le rappel $-k_rx_r$ et le frottement visqueux $-\mu\dot x_r$. Les autres actions n’ont pas de composante sur cet axe dans le modèle linéarisé.

$$m\ddot x_r+\mu\dot x_r+k_rx_r=f_r$$

La transformation de Laplace à conditions initiales nulles donne

$$\boxed{H_r(p)=\frac{1}{mp^2+\mu p+k_r}}$$

> [!METHODE]
> Au repos, la compliance statique est l’inverse de la raideur. On peut vérifier la fonction de transfert en faisant tendre la variable de Laplace vers zéro.

### Q17

> [!INDICATION]
> Appliquez la force de Laplace à la longueur conductrice active et utilisez le sens de déplacement associé à la f.é.m. donnée.

#### Solution

La force de Laplace sur la longueur active de bobinage, perpendiculaire au champ, est orientée selon le sens positif de $x_r$ lorsque $i>0$ dans la convention retenue.

$$\boxed{f_r(t)=Bl\,i(t)}$$

> [!METHODE]
> La cohérence énergétique s’écrit $f_r\dot x_r=e_m i$ avec les orientations de l’énoncé. Elle permet de retrouver le produit $Bl$ dans les deux lois de couplage.

### Q18

> [!INDICATION]
> Écrivez la loi des mailles côté bobine et remontez de sa tension d’alimentation à la tension de commande.

#### Solution

La tension appliquée au bobinage est $u_b=K_bu$. La force électromotrice de mouvement $e_m$ intervient comme une chute de tension dans l’équation de maille.

$$\boxed{K_bu=Ri+L\frac{di}{dt}+e_m}$$

> [!METHODE]
> Si la bobine se déplace dans le sens positif, la f.é.m. de mouvement réduit le courant à tension imposée. Ce test permet de contrôler le signe électrique.

### Q19

> [!INDICATION]
> Transformez la loi de la maille en Laplace, puis appliquez la loi de la force de Q17.

#### Solution

On remplace $e_m$ par $Bl\dot x_r$ et on transforme la relation précédente à conditions initiales nulles.

$$\boxed{I(p)=\frac{K_bU(p)-Bl\,pX_r(p)}{R+Lp}}$$

$$\boxed{F_r(p)=\frac{Bl\,[K_bU(p)-Bl\,pX_r(p)]}{R+Lp}}$$

> [!METHODE]
> Les termes initiaux sont nuls pour une fonction de transfert. La substitution de la f.é.m. fait apparaître une rétroaction interne du déplacement sur le courant.

### Q20

> [!INDICATION]
> Utilisez les deux expressions de la force dans le domaine de Laplace pour éliminer $F_r$.

#### Solution

On égalise cette expression de $F_r$ avec $(mp^2+\mu p+k_r)X_r$, obtenu en Q16.

$$\boxed{\frac{X_r(p)}{U(p)}=\frac{K_bBl}{(R+Lp)(mp^2+\mu p+k_r)+(Bl)^2p}}$$

> [!METHODE]
> Le couplage magnétique se traduit par un terme dissipatif dans le modèle à inductance négligeable. Un signe négatif devant ce terme signalerait une incohérence dans la maille ou la loi mécanique.

### Q21

> [!INDICATION]
> Développez le dénominateur pour voir quels coefficients contiennent encore l’inductance après la troncature.

> [!INDICATION]
> Divisez par $mR$ et comparez le résultat aux rapports numériques fournis.

#### Solution

Notons $q=L/R$, $b_r=\mu/m$, $\kappa=k_r/m$, $\gamma=\mu/m+(Bl)^2/(mR)$ et $A=K_bBl/(mR)$. Après division par $mR$ et suppression du seul terme cubique, il reste

$$\frac{X_r(p)}{U(p)}\simeq\frac{A}{(1+qb_r)p^2+(\gamma+q\kappa)p+\kappa}$$

Dans la forme canonique $G_r/(1+2\zeta p/\omega_n+p^2/\omega_n^2)$, on identifie

$$G_r=\frac A\kappa$$

$$\omega_n=\sqrt{\frac{\kappa}{1+qb_r}}$$

$$\zeta=\frac{\gamma+q\kappa}{2\sqrt{\kappa(1+qb_r)}}$$

Les coefficients du second ordre sont positifs et les pôles sont à partie réelle strictement négative. Les données numériques ne spécifient pas les corrections $qb_r$ et $q\kappa$. En les négligeant également dans l’approximation d’inductance faible, on trouve

$$\boxed{G_r\simeq11{,}3\ \mathrm{m\,V^{-1}}}$$

$$\boxed{\omega_n\simeq313\ \mathrm{rad\,s^{-1}}}$$

$$\boxed{\zeta\simeq9{,}38\times10^{-3}}$$

La fréquence propre non amortie vaut environ $49{,}8\ \mathrm{Hz}$. Le système réduit est **stable et faiblement amorti**.

> [!METHODE]
> Vérifiez séparément le gain statique, la pulsation propre et le facteur d’amortissement. Une fois le dénominateur normalisé par le terme constant, le coefficient du terme linéaire est $2\zeta/\omega_n$. Les données fournissent directement les rapports du modèle sans inductance.

**I.5. Asservissements du suivi de la piste spirale ou de focalisation**

**Rappel de cours.** Un retour unitaire négatif compare la position obtenue à la position à suivre. L’erreur alimente successivement le capteur, le correcteur et l’actionneur dans le modèle du sujet. Sur le diagramme de Bode de cette chaîne ouverte, la marge de phase se mesure par rapport à $-180^\circ$ à la traversée de $0\ \mathrm{dB}$. Les effets de chaque bloc s’additionnent en décibels et en phase.

### Q22

> [!INDICATION]
> Traduisez le signe du sommateur, puis isolez la sortie et l’erreur en fonction de l’entrée.

#### Solution

Le sommateur forme $\varepsilon=X-Y$ et la chaîne directe donne $Y=H\varepsilon$.

$$\boxed{\frac{Y}{X}=\frac{H}{1+H}}$$

$$\boxed{\frac{\varepsilon}{X}=\frac{1}{1+H}}$$

Pour une boucle rationnelle, la stabilité asymptotique interne exige que les racines du polynôme caractéristique soient strictement dans le demi-plan gauche, en examinant le système avant toute simplification qui masquerait un mode. Dans le cadre usuel d’une boucle ouverte stable à une seule traversée pertinente, on contrôle la marge de phase à la pulsation de gain unité et la marge de gain à la pulsation où la phase atteint $-180^\circ$.

> [!METHODE]
> Le dénominateur formé à la fermeture de la boucle est commun aux deux fonctions. Les pôles s’étudient pour la boucle fermée, tandis que les marges se lisent sur la boucle ouverte.

### Q23

> [!INDICATION]
> Dessinez les deux spots au centrage vu sur la figure 12. Pour un petit décalage, quelle portion de disque entre dans la bande ?

> [!INDICATION]
> Pour obtenir l’ordre du premier terme, cherchez comment varie la longueur d’une corde située à une faible profondeur sous la tangente.

#### Solution

Sur la figure 12, lorsque $\xi_r=0$, chaque spot auxiliaire est tangent extérieurement au bord voisin de la piste. Pour le sens positif représenté, le spot correspondant à $a^+$ s’éloigne et celui correspondant à $a^-$ recouvre une partie de la piste. Soit $S(d)$ l’aire d’une calotte de hauteur $d$ d’un disque de rayon $R_s$.

$$S(d)=R_s^2\arccos(1-d/R_s)-(R_s-d)\sqrt{2R_sd-d^2}$$

Cette expression vaut pour $0\le d\le 2R_s$. On prolonge $S$ par zéro pour $d<0$ et par $\pi R_s^2$ pour $d>2R_s$. L’intersection du spot avec la bande est la différence de deux calottes, délimitées par les deux bords de la piste. En conservant la contribution des deux spots, l’expression est

$$\boxed{\Delta a(\xi_r)=S(\xi_r)-S(\xi_r-h)-S(-\xi_r)+S(-\xi_r-h)}$$

Au voisinage de zéro, $S(d)$ se calcule en intégrant la largeur de corde $2\sqrt{2R_s d-d^2}$ depuis la tangence. Cela donne

$$\Delta a(\xi_r)\sim\frac{4}{3}\sqrt{2R_s}\,\xi_r\sqrt{|\xi_r|}$$

La tangente est horizontale. **La linéarisation au premier ordre donne un gain nul**, tandis que le terme d’ordre $3/2$ porte l’information de position.

> [!METHODE]
> L’aire ajoutée au bord d’une bande se calcule en intégrant les longueurs de cordes parallèles à ce bord. Avec une tangence initiale, la longueur de corde part de zéro. Pour des spots qui recouvrent déjà une portion de piste au point de réglage, une corde initiale non nulle peut au contraire produire une pente non nulle.

### Q24

> [!INDICATION]
> Lisez la pente de la partie centrale de la courbe et convertissez l’abscisse dans l’unité SI.

#### Solution

Un capteur statique dans sa zone linéaire délivre une tension égale à l’écart de focalisation multiplié par la pente de sa caractéristique. Sur la figure 13, le repère $(20\ \mathrm{\mu m},5\ \mathrm V)$ donne la pente centrale.

$$H_1(p)=\frac{5\ \mathrm V}{20\ \mathrm{\mu m}}$$

$$\boxed{H_1(p)\simeq2{,}5\times10^5\ \mathrm{V\,m^{-1}}}$$

> [!METHODE]
> Un capteur instantané et linéaire se traduit en Laplace par un gain constant. Utilisez la droite centrale, puisque la courbe complète comprend aussi des zones où le gain varie.

### Q25

> [!INDICATION]
> Sur l’axe imaginaire, écrivez les arguments du numérateur et du dénominateur. Repérez les deux pulsations de cassure.

> [!INDICATION]
> Pour chercher le maximum, dérivez l’écart des deux arctangentes par rapport à la pulsation.

#### Solution

Pour une avance de phase on prend $k>1$ et $\tau>0$. Le zéro est en $-1/(k\tau)$ et le pôle en $-k/\tau$. À la pulsation $\omega$,

$$|H_2(j\omega)|=\sqrt{\frac{1+(k\tau\omega)^2}{1+(\tau\omega/k)^2}}$$

$$\varphi_2(\omega)=\arctan(k\tau\omega)-\arctan(\tau\omega/k)$$

Le gain asymptotique est de $0\ \mathrm{dB}$ à basse fréquence, croît avec une pente de $20\ \mathrm{dB}$ par décade entre les deux cassures, puis atteint $40\log_{10}k$ en décibels. L’avance tend vers zéro aux deux extrémités. En dérivant $\varphi_2$, son maximum se situe à la moyenne géométrique des deux pulsations de cassure.

$$\boxed{\omega_\ast=\frac1\tau}$$

$$p_\ast=\frac j\tau$$

$$\boxed{\varphi_{2,\max}=2\arctan k-\frac{\pi}{2}}$$

Le module vaut $k$ à cette pulsation. La marge de phase de la boucle complète se calcule à la traversée de gain unité.

> [!METHODE]
> Une avance de phase ne subsiste qu’entre les deux régimes asymptotiques où les arguments des facteurs se compensent. La moyenne géométrique des cassures se trouve au milieu sur un axe logarithmique.

### Q26

> [!INDICATION]
> Formez la boucle ouverte en mettant les trois blocs en cascade. La marge impose une phase et le point où elle est évaluée doit vérifier une condition de module.

> [!INDICATION]
> Utilisez la pulsation de phase maximale de Q25 pour ajouter une condition de réglage, puis examinez le polynôme de boucle fermée.

#### Solution

Avec les données de focalisation identiques à celles du suivi radial, le modèle numérique réduit de Q21 donne

$$H_3(p)=\frac{A}{p^2+\gamma p+\kappa}$$

Ici $A=1{,}11045\times10^6\ \mathrm{m\,V^{-1}\,s^{-2}}$, $\gamma=5{,}87\ \mathrm{s^{-1}}$ et $\kappa=9{,}79\times10^4\ \mathrm{s^{-2}}$.

~~~text
Position du disque X ─► (+) Σ ─► ε ─► H1 ─► H2 ─► H3 ─► Y
                             ▲                           │
                             └──────── (−) ─────────────┘
~~~

Le gain de boucle est $H_1H_2H_3$. Posons $B=H_1A$ et $t_a=\tau/k$. Le polynôme caractéristique est

$$P(p)=t_a p^3+(1+\gamma t_a)p^2+(\gamma+\kappa t_a+Bk\tau)p+\kappa+B$$

Tous les coefficients $a_i$ de $p^i$ sont positifs. Il vient

$$a_2a_1-a_3a_0=\gamma+B\tau(k-1/k)+\gamma t_a(\gamma+\kappa t_a+Bk\tau)$$

Cette quantité est strictement positive pour $k>1$. Toute racine réelle est négative. Si les deux autres racines formaient une paire $x\pm iy$ avec $x\geq0$, on pourrait factoriser $P(p)$ sous la forme $a_3(p+r)[(p-x)^2+y^2]$ avec $r>0$. La comparaison des coefficients donnerait alors

$$a_2a_1-a_3a_0=-2x a_3^2[(r-x)^2+y^2]$$

Le membre de droite serait négatif ou nul, ce qui contredit le calcul précédent. **La boucle fermée du modèle réduit est stable.**

On choisit de placer le maximum d’avance à la traversée de gain unité, donc $\omega_c=1/\tau$. Le gain continu de la boucle vaut $B/\kappa\gg1$. Les équations de réglage à cette traversée sont

$$\sqrt{(\omega_c^2-\kappa)^2+\gamma^2\omega_c^2}=Bk$$

$$85^\circ=2\arctan k-\frac{\pi}{2}+\arctan\!\left(\frac{\gamma\omega_c}{\omega_c^2-\kappa}\right)$$

Dans la dernière équation, les angles sont pris dans une même unité et $\omega_c>\sqrt{\kappa}$. La résolution fournit

$$\boxed{k\simeq22{,}9}$$

$$\boxed{\omega_c\simeq2{,}52\times10^6\ \mathrm{rad\,s^{-1}}}$$

$$\boxed{\tau\simeq3{,}97\times10^{-7}\ \mathrm s}$$

À cette pulsation, la phase de l’actionneur est très proche de $-180^\circ$. Pour vérifier l’unicité de la traversée, on écrit $|H_1H_2H_3|^2=1$ avec $s=\omega^2$ et on pose $d=\gamma^2-2\kappa$.

$$t_a^2s^3+(1+d t_a^2)s^2+(d+\kappa^2t_a^2-B^2 k^2\tau^2)s+\kappa^2-B^2=0$$

Avec le réglage obtenu, les signes des coefficients sont $+,+,-,-$. Après division par $s>0$, le membre de gauche croît strictement de $-\infty$ à $+\infty$. Il existe donc une seule traversée. Le réglage suppose que la réduction à inductance négligée reste valable au voisinage de $\omega_c$, ce que les données électriques ne permettent pas de vérifier.

Pour la résolution numérique, on peut utiliser comme départ $k=\tan((90^\circ+85^\circ)/2)$, en assimilant d’abord la phase mécanique à $-180^\circ$. La condition de module donne alors l’ordre de grandeur de la coupure. Avec la coupure trouvée, la petite correction mécanique vaut environ $1{,}33\times10^{-4}$ degré, de sorte qu’elle affecte peu les chiffres retenus.

> [!METHODE]
> Une marge cible ne choisit pas à elle seule les deux paramètres d’un correcteur. Centrer l’avance sur le recouvrement donne une condition de conception supplémentaire. Après calcul, on peut contrôler l’hypothèse d’actionneur très en retard de phase en comparant la coupure à sa pulsation propre. Le rapport $L/R$ serait nécessaire pour savoir si le modèle simplifié reste satisfaisant à cette coupure.

## Partie II — Aspects de la partie optique d’un lecteur de CD

**II.1. Isolateur optique**

**Rappel de cours.** Une lame biréfringente se traite en projetant le champ entrant sur ses deux axes propres. Dans la convention de l’énoncé, une propagation de longueur optique $\mathcal L$ multiplie l’amplitude par $\mathrm e^{-ik_0\mathcal L}$. Au retour, les mêmes directions physiques servent de base pour additionner les retards d’aller et de retour.

### Q1

> [!INDICATION]
> Décomposez $\vec e_x$ sur les deux axes propres de la lame. Écrivez ensuite la phase acquise pour chaque indice.

#### Solution

Comme $\vec e_x=(\vec e_L+\vec e_R)/\sqrt2$, les deux composantes entrantes sont identiques.

$$\left.\frac{E_R}{E_L}\right|_{\mathrm e}=1$$

Les chemins optiques sont $n_Ld$ et $n_Rd$. Dans la convention temporelle $\mathrm e^{i\omega t}$, la traversée multiplie la composante $j$ par $\exp(-ik_0n_jd)$, en négligeant les différences de transmission aux interfaces.

$$\boxed{\left.\frac{E_R}{E_L}\right|_{\mathrm s}=\exp\!\big(ik_0(n_L-n_R)d\big)}$$

> [!METHODE]
> Formez le rapport après avoir écrit séparément les deux facteurs de propagation. Cette démarche fixe quel indice est soustrait et évite de changer la convention temporelle en cours de calcul.

### Q2

> [!INDICATION]
> Calculez la différence de marche en unités de $\lambda_0$ et séparez tours complets et phase résiduelle.

#### Solution

Le déphasage de $R$ par rapport à $L$ est

$$\Delta=k_0(n_L-n_R)d$$

$$\Delta\simeq89{,}62\ \mathrm{rad}$$

$$\Delta\simeq1{,}65\ \mathrm{rad}\pmod{2\pi}$$

L’écart vaut environ $94{,}6^\circ$ modulo un tour. Le rapport complexe vaut approximativement $-0{,}0805+0{,}997i$, soit $i$ à l’approximation quart d’onde. La différence de marche vaut environ $14{,}263\,\lambda_0$, proche d’un nombre entier de longueurs d’onde plus $\lambda_0/4$. **Le retard utile est donc proche d’un quart de période.**

> [!METHODE]
> Une lame portant le même nom peut cumuler un grand nombre de longueurs d’onde et produire le même état de polarisation qu’une lame plus mince. À la longueur d’onde donnée, le rapport complexe ne dépend que de la phase modulo un tour.

### Q3

> [!INDICATION]
> Revenez aux composantes selon $x$ et $y$ en prenant la somme et la différence des composantes propres. Passez ensuite aux champs réels.

#### Solution

En notant $\Phi$ la phase commune moyenne à $z_0$ et $E_0$ l’amplitude incidente, les composantes réelles en sortie sont

$$E_x=E_0\cos(\Delta/2)\cos\Phi$$

$$E_y=E_0\sin(\Delta/2)\sin\Phi$$

Leurs oscillations en quadrature donnent **une ellipse d’axes $Ox$ et $Oy$**, presque circulaire avec les valeurs numériques. Dans le modèle quart d’onde idéal $\Delta=\pi/2$ modulo $2\pi$, les demi-axes coïncident et la trajectoire est un cercle.

> [!METHODE]
> Deux composantes réelles sinusoïdales en quadrature tracent une ellipse dont les demi-axes sont leurs amplitudes. L’égalité des amplitudes est la condition qui transforme cette ellipse en cercle.

### Q4

> [!INDICATION]
> Quelle composante du champ total doit s’annuler à la surface d’un conducteur parfait ? Gardez les mêmes axes pour comparer les polarisations.

#### Solution

À la surface d’un conducteur parfait, la composante tangentielle du champ électrique total s’annule. Ici le champ est transverse à l’axe normal au miroir. Les champs incident et réfléchi s’opposent à la surface, dans la même base fixe.

$$\vec E_{\mathrm{réfl},t}=-\vec E_{\mathrm{inc},t}$$

Chaque composante acquiert le même facteur $-1$. Ainsi,

$$\boxed{\left.\frac{E_R}{E_L}\right|_{\mathrm{réfl}}=\mathrm e^{i\Delta}}$$

> [!METHODE]
> Le champ réel réfléchi est opposé au champ incident au plan du miroir. Une description en axes qui tournent avec la propagation pourrait modifier les coordonnées, ce qui est évité ici en conservant le repère de laboratoire.

### Q5

> [!INDICATION]
> Reprenez le facteur de propagation de chaque composante pour une deuxième traversée et projetez le champ sur les axes du cube.

#### Solution

Au retour, la traversée ajoute la même différence de phase dans les axes fixes de la lame. On obtient

$$\left.\frac{E_R}{E_L}\right|_{\mathrm{retour}}=\mathrm e^{2i\Delta}$$

Pour une lame quart d’onde idéale, le rapport est $-1$. Le champ est alors dirigé selon $\vec e_L-\vec e_R$, donc **polarisé rectilignement suivant $Oy$ et dévié à $90^\circ$ par le cube vers le détecteur**. Avec les données exactes, la polarisation est elliptique, de grand axe $Oy$, car il reste une faible composante en quadrature suivant $Ox$. Dans le modèle de transmissions idéales, la fraction d’intensité qui suit la voie transmise vaut $\cos^2\Delta$, soit environ $0{,}65\,\%$.

> [!METHODE]
> À l’aller le cube transmet la polarisation du laser. Au retour, le retard cumulé doit orienter le champ suivant l’autre axe pour l’envoyer au photodétecteur. L’écart à la quadrature idéale se traduit par une fuite mesurable en intensité.

**II.2. Focalisation**

**Rappel de cours.** Le rayon du premier minimum de diffraction est la distance entre le centre de la tache et le premier anneau noir. Il faut le distinguer du diamètre demandé et de l’angle géométrique d’ouverture du faisceau. Au dioptre plan, on emploie Snell-Descartes pour les angles et la conjugaison paraxiale pour la position axiale du foyer dans le modèle demandé.

### Q6

> [!INDICATION]
> Transformez l’angle du premier minimum en distance à l’axe dans le plan focal et identifiez le facteur qui donne le diamètre.

#### Solution

Le rayon du premier anneau noir dans le plan focal vaut $f_2\tan\alpha_1$. L’angle de diffraction $\alpha_1$ étant petit, on emploie l’expression de l’énoncé.

$$\boxed{\phi_D\simeq1{,}22\,\frac{\lambda_0f_2}{a}}$$

> [!METHODE]
> Dans cette conversion, c’est le petit angle de diffraction qui permet de remplacer la tangente par l’angle. La validité de Gauss pour les rayons géométriques se teste séparément.

### Q7

> [!INDICATION]
> Après le calcul de la tache, tracez le rayon du bord de la lentille au foyer et estimez son angle avec l’axe.

#### Solution

Avec les trois valeurs données,

$$\boxed{\phi_D\simeq1{,}90\ \mathrm{\mu m}}$$

Les rayons géométriques marginaux font avec l’axe l’angle $u=\arctan(a/f_2)$, soit $26{,}6^\circ$. **L’ouverture est trop grande pour une approximation de Gauss précise.** Le petit angle de diffraction de Q6 caractérise une grandeur différente.

> [!METHODE]
> La taille du spot ne renseigne pas directement sur la pente des rayons marginaux. Cette pente dépend du rapport entre rayon de pupille et distance focale.

### Q8

> [!INDICATION]
> Écrivez le sinus de l’angle marginal à partir du triangle formé par le rayon de pupille et la focale.

#### Solution

Dans l’air et pour le cône de convergence donné,

$$\mathrm{NA}=\sin u$$

$$\mathrm{NA}=\frac{a}{\sqrt{a^2+f_2^2}}$$

$$\boxed{\mathrm{NA}\simeq0{,}447}$$

La formule non paraxiale, écrite avec la longueur d’onde dans le vide, donne

$$\phi_{\mathrm{NP}}=\frac{1{,}22\,\lambda_0}{\mathrm{NA}}$$

$$\boxed{\phi_{\mathrm{NP}}\simeq2{,}13\ \mathrm{\mu m}}$$

Cette valeur dépasse celle de Q7 d’environ $12\,\%$, ce qui correspond au facteur $1/\cos u$ entre les deux estimations.

> [!METHODE]
> Le rapport des deux diamètres permet de vérifier le calcul sans tenir compte de la longueur d’onde. Le modèle paraxial approche $\sin u$ par $\tan u$ dans cette comparaison.

### Q9

> [!INDICATION]
> Calculez où convergerait le faisceau sans la couche. Faites ensuite entrer un rayon paraxial dans la couche et comparez ses pentes avant et après réfraction.

#### Solution

Soit $s$ la distance entre $L_2$ et la face avant du disque. Le foyer qu’aurait le faisceau dans l’air est à $f_2-s$ au-delà du dioptre. Dans Gauss, la réfraction air-diélectrique fait correspondre à cette profondeur une profondeur réelle $n(f_2-s)$. La focalisation voulue vérifie donc $e=n(f_2-s)$.

$$s=f_2-\frac en$$

$$\boxed{s\simeq1{,}73\ \mathrm{mm}}$$

> [!METHODE]
> Si un rayon coupe le dioptre à une hauteur donnée, une plus petite pente dans le diélectrique repousse son intersection axiale. Cela fixe le sens du facteur d’indice dans le calcul.

### Q10

> [!INDICATION]
> Appliquez Snell-Descartes au rayon le plus incliné. Pour le grandissement transverse, utilisez un rayon incident normal au dioptre.

#### Solution

La relation de Snell-Descartes pour le rayon marginal donne

$$n_{\mathrm{air}}\sin u_{\mathrm{air}}=n\sin u_{\mathrm{diél}}$$

L’ouverture numérique est inchangée au passage du dioptre. La longueur d’onde dans le vide restant la même, **le diamètre estimé par la formule en ouverture numérique est inchangé**. Dans Gauss, le rayon passant par un point du dioptre à la verticale du point objet, selon la normale, n’est pas dévié. L’image d’un point conserve sa coordonnée transverse. Le grandissement transverse $+1$ est donc cohérent avec ce résultat.

> [!METHODE]
> Dans la formule en ouverture numérique, l’indice est déjà pris en compte par le produit $n\sin u$. La longueur d’onde qui figure au numérateur est celle du vide. Pour une grande ouverture, un dioptre plan peut aussi introduire une aberration que la comparaison demandée ne modélise pas.

**II.3. Détection optique des défauts de focalisation**

**Rappel de cours.** Une lentille cylindrique possède une puissance de convergence dans le plan de la section courbe et une puissance nulle suivant l’axe du cylindre. L’étude se fait donc dans deux plans méridiens. Chacun fournit une projection du faisceau en aval, et la section complète s’obtient en combinant les deux projections.

### Q11

> [!INDICATION]
> Identifiez sur la figure 16 le sens dans lequel la lentille se répète par translation. Dessinez ensuite une coupe perpendiculaire à cette direction.

#### Solution

La figure 16 montre que le cylindre a son axe suivant $x$. Dans le plan $xOz$, la lentille est d’épaisseur constante suivant $x$ et les rayons parallèles à $Oz$ ressortent parallèles. Dans chaque plan $x=\mathrm{constante}$, parallèle à $yOz$, le profil convexe concentre les rayons dans ce plan à la même abscisse axiale. Les foyers de ces plans forment un **trait parallèle à $x$**.

~~~text
Plan xOz                          Coupe parallèle à yOz
       LC                                  LC
───►───│─────────►                 ───►───│╲
───►───│─────────►                 ───►───│──●─────► z
───►───│─────────►                 ───►───│╱
~~~

> [!METHODE]
> Dans la coupe courbée, le profil se comporte comme une lentille convergente. Quand on déplace cette coupe le long de l’axe du cylindre, le point de convergence se déplace d’autant, formant un segment focal.

### Q12

> [!INDICATION]
> Demandez-vous quelle lentille a une puissance optique dans le plan $xOz$.

#### Solution

Dans $xOz$, la lentille cylindrique n’ajoute aucune puissance de convergence. **La partie sphérique seule focalise** les rayons parallèles de ce plan en un point de l’axe optique.

> [!METHODE]
> On peut raisonner avec la vergence dans chaque plan méridien. Ici la puissance de la lentille cylindrique est nulle dans le plan étudié, même si elle est positive dans le plan orthogonal.

### Q13

> [!INDICATION]
> Construisez les projections d’un même rayon dans les deux plans. Lorsque l’une passe par l’axe, déterminez la latitude possible de l’autre.

#### Solution

L’ensemble présente deux puissances différentes. Dans la direction transverse $x$, seule la partie sphérique agit. Dans la direction $y$, la lentille cylindrique augmente la convergence. Soient $(x_0,y_0)$ les coordonnées d’un rayon dans le plan de $L_C$, et $R_1$ et $R_2$ les abscisses où ses projections traversent l’axe.

$$x(z)=x_0(1-z/R_1)$$

$$y(z)=y_0(1-z/R_2)$$

La coordonnée $y$ s’annule d’abord en $C_2$, où les rayons ont des valeurs de $x$ différentes et s’appuient sur un trait parallèle à $Ox$. Plus loin, en $C_1$, c’est $x$ qui s’annule et le trait est parallèle à $Oy$.

~~~text
Section transverse      cercle     trait ∥ x    ellipse    trait ∥ y
Plan                                   C2       entre eux      C1
Axial depuis LC          O ────────────┼────────────┼───────────┼──► z
~~~

> [!METHODE]
> Chaque rayon traverse un point de chacun des deux traits. Les deux points particuliers $C_1$ et $C_2$ désignent les centres de ces segments, tandis que l’ensemble des rayons utilise des positions transverses différentes.

### Q14

> [!INDICATION]
> Associez le rayon qui conserve son point de convergence au plan insensible à la puissance cylindrique.

#### Solution

Les rayons $A_1A'_1$ et $A_2A'_2$ convergent à la distance inchangée $R_1$. Leur plan est **$xOz$**. Les rayons $B_1B'_1$ et $B_2B'_2$, affectés par la courbure cylindrique, convergent à $R_2$. Leur plan est **$yOz$**, qui contient aussi $C_1$ puisque les deux points $C_1$ et $C_2$ sont sur $Oz$.

> [!METHODE]
> La formulation cite $C_1$ pour nommer le plan des rayons $B$. Puisque le plan contient l’axe, on le nommerait de la même façon en remplaçant ce repère par $C_2$.

### Q15

> [!INDICATION]
> Dans chacun des plans focaux, repérez le couple de rayons dont la projection garde une largeur. Calculez cette largeur par triangles semblables.

#### Solution

Dans la représentation superposée de la figure 17, au plan de $C_2$ les rayons $B$ se rejoignent sur l’axe et les rayons $A$ délimitent le trait transverse dans $xOz$. Au plan de $C_1$, les rayons $A$ se rejoignent et les rayons $B$ délimitent le trait dans $yOz$ après s’être croisés.

~~~text
Abscisse       Extrémités du trait       Orientation
z = R2         rayons A1 et A2            // x, ⟂ au plan B
z = R1         rayons B2 et B1            // y, ⟂ au plan A
~~~

Pour un rayon à distance transverse initiale $a$ qui traverse l’axe à $R$, les triangles semblables donnent la distance $a|1-z/R|$ au plan $z$. Le double vaut la longueur du trait associé. On note $\Delta_j$ la longueur du trait passant par $C_j$.

$$\boxed{\Delta_1=2a\,\frac{R_1-R_2}{R_2}}$$

$$\boxed{\Delta_2=2a\,\frac{R_1-R_2}{R_1}}$$

> [!METHODE]
> La longueur associée à une abscisse se calcule en utilisant le faisceau qui converge dans l’autre plan. Après son croisement, prenez la valeur absolue de la hauteur du rayon marginal. Le résultat doit tendre vers zéro si les deux abscisses se confondent.

### Q16

> [!INDICATION]
> Exprimez les deux demi-largeurs en fonction de $z$ entre les traits focaux et cherchez leur égalité.

#### Solution

Une pupille circulaire est transformée en ellipse par les deux facteurs de projection transverses. Entre $R_2$ et $R_1$, l’égalité des demi-axes donne

$$a(1-z_{\mathrm{mc}}/R_1)=a(z_{\mathrm{mc}}/R_2-1)$$

$$\boxed{z_{\mathrm{mc}}=\frac{2R_1R_2}{R_1+R_2}}$$

Le diamètre commun vaut

$$\boxed{d_{\mathrm{mc}}=2a\,\frac{R_1-R_2}{R_1+R_2}}$$

Le signe des deux facteurs de projection est différent dans l’intervalle étudié : dans un plan les rayons ont déjà franchi l’axe et dans l’autre ils convergent encore. On égalise donc leurs valeurs absolues. C’est cette inversion géométrique qui donne une condition linéaire en $z$.

> [!METHODE]
> Entre les traits, une dimension augmente quand l’autre diminue. L’égalité est donc unique. Le milieu des deux distances serait une approximation, car les pentes des rayons marginaux dans les deux plans diffèrent.

**II.4. Étude pratique du faisceau réfléchi**

**Rappel de cours.** Le grandissement transverse compare les écarts à l’axe dans les plans conjugués. Le grandissement axial compare les petits déplacements longitudinaux de ces plans. Un défaut de position du miroir s’ajoute à cet effet de conjugaison. Pour suivre les signes, on oriente l’axe du faisceau réfléchi de $L_2$ vers le détecteur.

### Q17

> [!INDICATION]
> Différentiez la relation de conjugaison avec des distances algébriques. Reliez ensuite leur quotient au rayon passant par le centre optique.

#### Solution

Notons $s=\overline{OA}$ et $s'=\overline{OA'}$ les distances algébriques. La conjugaison donne $1/s'-1/s=1/f'$. On différentie à focale et position de lentille constantes.

$$-\frac{ds'}{s'^2}+\frac{ds}{s^2}=0$$

Comme le rayon passant par $O$ n’est pas dévié, $G=s'/s$.

$$\frac{ds'}{ds}=\frac{s'^2}{s^2}$$

$$\boxed{g=G^2}$$

> [!METHODE]
> La dérivation fait apparaître le carré des distances, d’où un grandissement axial positif dans un même milieu. Cela permet de prévoir le signe d’un petit déplacement d’image avant de calculer sa valeur.

### Q18

> [!INDICATION]
> Reliez la hauteur de l’objet à l’inclinaison du faisceau collimaté après $L_2$. Que fait $L_1$ de cette inclinaison ?

#### Solution

Pour un point objet de hauteur $y$ dans le plan focal objet de $L_2$, les rayons émergent parallèles avec une inclinaison $-y/f_2$. La lentille $L_1$ les concentre à la hauteur image $-f_1y/f_2$. Avec des axes transverses de même orientation,

$$\boxed{G=-\frac{f_1}{f_2}}$$

> [!METHODE]
> Le système se comporte comme un relais entre deux plans focaux. Fixez une même orientation transverse pour l’objet et l’image afin de déterminer le signe, puis utilisez la valeur absolue pour une taille.

### Q19

> [!INDICATION]
> Commencez par construire l’image de la source dans le miroir déplacé, puis propagez ce nouveau point source jusqu’au détecteur.

#### Solution

Le point source du faisceau réfléchi est le symétrique du point de convergence incident par rapport au miroir plan. Le foyer incident reste fixe lorsque le miroir avance de $\delta$ vers $L_2$. Son symétrique avance donc de $2\delta$ dans le même sens.

Un rayon issu de la nouvelle source axiale avec un angle $\beta$ a, par prolongement en arrière, la hauteur $-2\delta\beta$ dans le plan nominal de $F_2$. Par Q18, sa hauteur dans le plan nominal de $F'_1$ est $-2G\delta\beta$. Son inclinaison en sortie de $L_1$ vaut $\beta/G$ : en appliquant successivement les déviations des lentilles, le terme en hauteur d’entrée s’annule puisque l’écartement vaut $f_1+f_2$. L’intersection avec l’axe dans le plan déplacé de $\delta'$ vérifie

$$-2G\delta\beta+\delta'\frac{\beta}{G}=0$$

$$\boxed{\delta'=2G^2\delta}$$

Pour $\delta>0$ vers $L_2$, le déplacement de l’image se fait vers l’aval, au-delà de $F'_1$ dans le sens de propagation du retour.

> [!METHODE]
> Deux facteurs indépendants interviennent dans le déplacement total. Le miroir multiplie le déplacement de la surface par celui de son symétrique, puis le relais agit sur la distance axiale comme sur un déplacement de plan conjugué. Dans le relais confocal, les angles et les hauteurs ont des grandissements réciproques.

### Q20

> [!INDICATION]
> Ramenez le rayon fourni sur $L_1$ au plan de la lentille cylindrique avant d’utiliser les résultats de II.3.

#### Solution

Le rayon du faisceau sur $L_1$ est $1{,}25\ \mathrm{mm}$. Dans le cône convergent de la figure 19, le rayon à l’entrée de $L_C$ est réduit par le rapport $R_1/f_1$.

$$a=(1{,}25\ \mathrm{mm})\frac{R_1}{f_1}$$

$$a=0{,}750\ \mathrm{mm}$$

Avec $R_2=10{,}1\ \mathrm{mm}$, la relation de courbure donne

$$R_C=(n_C-1)\frac{R_1R_2}{R_1-R_2}$$

$$\boxed{R_C\simeq133\ \mathrm{mm}}$$

En appliquant Q15 et Q16 avec ce rayon du faisceau,

$$\boxed{\Delta_1\simeq59{,}4\ \mathrm{\mu m}}$$

$$\boxed{\Delta_2\simeq57{,}1\ \mathrm{\mu m}}$$

$$\boxed{d_{\mathrm{mc}}\simeq29{,}1\ \mathrm{\mu m}}$$

Le plan du cercle est à $z_{\mathrm{mc}}\simeq10{,}296\ \mathrm{mm}$ de $L_C$.

> [!METHODE]
> La figure 19 donne deux distances au même sommet du cône. Leur rapport relie les rayons dans les deux sections. Prendre directement le rayon à la sortie de $L_1$ surestimerait toutes les dimensions transverses au détecteur.

### Q21

> [!INDICATION]
> Pour un point source légèrement décalé, imaginez comment se déplace sa petite figure au voisinage du détecteur. Superposez ensuite ces figures.

#### Solution

Chaque point de la source étendue contribue avec sa propre figure géométrique, légèrement décalée. Le grandissement transverse est de l’ordre de $|G|=f_1/f_2$ dans la zone des traits focaux. Avec le diamètre de source imposé ici $d_s=1{,}4\ \mathrm{\mu m}$, l’échelle de cet étalement est

$$d_{\mathrm{im}}\simeq |G|d_s$$

$$d_{\mathrm{im}}\simeq9{,}8\ \mathrm{\mu m}$$

Les traits deviennent donc des taches allongées de largeur voisine de $10\ \mathrm{\mu m}$, de longueur d’environ $67$ à $69\ \mathrm{\mu m}$. Le diamètre géométrique de la tache au plan de moindre confusion passe d’environ $29$ à **$39\ \mathrm{\mu m}$** si l’on additionne les étendues. Ces valeurs donnent une estimation d’encombrement dans le modèle de source de diamètre fini.

> [!METHODE]
> Une largeur de l’ordre du diamètre agrandi du point d’origine subsiste dans la direction qui se focalise. L’addition d’étendues suppose une tache de diamètre utile fixé. Une largeur mesurée à mi-hauteur dépendrait aussi du profil d’intensité et du poids de chaque contribution.

### Q22

> [!INDICATION]
> Orientez l’axe dans le sens de propagation du retour. Quand les deux traits se déplacent, quel trait se rapproche du détecteur fixe ?

#### Solution

Au départ, le détecteur est placé entre les deux traits, dans le plan où la section d’un faisceau ponctuel est circulaire. Lorsque le CD **se rapproche de $L_2$**, les foyers se déplacent vers l’aval. Au détecteur fixe, la section devient une ellipse allongée suivant $x$, atteint le trait suivant $x$ au passage de $C_2$ et s’élargit de nouveau transversalement au-delà de ce passage. Lorsque le CD **s’éloigne de $L_2$**, les foyers se déplacent vers l’amont. L’ellipse s’allonge suivant $y$, passe par le trait suivant $y$ au passage de $C_1$, puis s’élargit de nouveau transversalement. Pour la source étendue de Q21, les deux traits correspondent à des taches de largeur minimale non nulle. Près de l’équilibre, la direction de l’élongation donne le signe du défaut.

Près du réglage, déplacer les foyers vers l’aval revient à explorer, sur le faisceau de référence, des abscisses inférieures à $z_{\mathrm{mc}}$. Le demi-axe selon $x$ augmente alors et celui selon $y$ diminue jusqu’au passage de $C_2$. L’autre sens se traite en parcourant des abscisses supérieures à $z_{\mathrm{mc}}$.

> [!METHODE]
> Au voisinage du réglage, un détecteur à quatre secteurs distingue une ellipse allongée horizontalement d’une ellipse allongée verticalement. Avec le repérage de la figure 21 et les axes alignés, on peut comparer $A+C$ et $B+D$. La différence change de signe quand on traverse le réglage.

### Q23

> [!INDICATION]
> Convertissez chacun des deux écarts axiaux entre un trait et le plan du détecteur en un déplacement du disque.

#### Solution

On utilise le déplacement axial $2G^2\delta$ des positions focales comme demandé, avec $\delta>0$ pour un rapprochement vers $L_2$. Comme $|G|=7$, le plan du détecteur est atteint par $C_2$ pour

$$\delta_2=\frac{z_{\mathrm{mc}}-R_2}{2G^2}$$

$$\boxed{\delta_2\simeq+2{,}00\ \mathrm{\mu m}}$$

Pour $C_1$,

$$\delta_1=\frac{z_{\mathrm{mc}}-R_1}{2G^2}$$

$$\boxed{\delta_1\simeq-2{,}08\ \mathrm{\mu m}}$$

> [!METHODE]
> Calculez séparément les deux signes. Le plan de moindre confusion n’est pas exactement au milieu, d’où deux modules légèrement différents.

### Q24

> [!INDICATION]
> Convertissez la densité de traits en pas de réseau. Utilisez les ordres latéraux puis le lien entre angle d’incidence et hauteur dans le plan focal.

#### Solution

Le pas du réseau est $d_g=100\ \mathrm{\mu m}$. Pour la direction centrale à incidence normale, l’interférence constructive des ordres $m_g=\pm1$ vérifie

$$d_g\sin\theta_{m_g}=m_g\lambda_0$$

$$\boxed{\theta_\pm\simeq\pm7{,}80\ \mathrm{mrad}}$$

Ces angles valent environ $\pm0{,}447^\circ$. En assimilant ces inclinaisons à celles des faisceaux collimatés incidents sur $L_2$, leur séparation d’avec le spot principal dans son plan focal vaut

$$d_{\mathrm{CD}}=f_2|\tan\theta_\pm|$$

$$\boxed{d_{\mathrm{CD}}\simeq19{,}5\ \mathrm{\mu m}}$$

Le grandissement dans la voie de retour donne, à l’approximation de Q18,

$$d_{\mathrm{PD}}\simeq|G|d_{\mathrm{CD}}$$

$$\boxed{d_{\mathrm{PD}}\simeq137\ \mathrm{\mu m}}$$

Si le réseau est modélisé dans le faisceau divergent à une distance $s_g$ de la diode, avec $L_1$ à la distance $f_1$ de celle-ci, l’écart angulaire en sortie de $L_1$ vaut $(s_g/f_1)\theta_\pm$ au premier ordre. En effet, la déviation par le réseau augmente la hauteur sur $L_1$ de $(f_1-s_g)\theta_\pm$ et $L_1$ retranche à l’angle cette hauteur divisée par $f_1$. Les deux séparations sont alors multipliées par $s_g/f_1$. Les valeurs numériques ci-dessus supposent que le réseau imprime effectivement le plein angle dans le faisceau collimaté. La position du réseau dans la voie divergente n’est pas cotée.

> [!METHODE]
> Le calcul direct d’une position dans un plan focal suppose un faisceau collimaté d’inclinaison connue. Si l’élément déviateur est placé en amont du collimateur, il peut modifier à la fois la hauteur et l’angle du rayon entrant. Une position axiale ou une hypothèse de montage est alors nécessaire.

### Q25

> [!INDICATION]
> Sur la figure 21, additionnez les cotes depuis le centre du détecteur jusqu’aux bords de chaque zone latérale. Comparez aussi les demi-longueurs des traits à la zone centrale.

#### Solution

Dans la direction de la ligne joignant les deux zones auxiliaires, la figure 21 donne $50\ \mathrm{\mu m}$ de zone centrale de part et d’autre du centre, puis $30\ \mathrm{\mu m}$ d’intervalle et $120\ \mathrm{\mu m}$ de zone latérale. De chaque côté, celle-ci s’étend donc de $80$ à $200\ \mathrm{\mu m}$ du centre, avec un milieu à $140\ \mathrm{\mu m}$. Sa dimension perpendiculaire vaut $200\ \mathrm{\mu m}$.

Les traits de Q20, centrés et de longueur inférieure à $60\ \mathrm{\mu m}$, et le cercle de diamètre $29\ \mathrm{\mu m}$ tiennent dans la zone des quatre secteurs. Les images auxiliaires calculées en Q24, à environ $137\ \mathrm{\mu m}$ du centre dans la direction des zones latérales, tombent près du milieu de chacune. **Les dimensions sont compatibles avec le modèle de calcul de Q24.**

> [!METHODE]
> Comparez les distances des spots au centre avec les intervalles actifs plutôt qu’avec la seule largeur des photodiodes. Pour les traits focaux centrés, comparez le rayon d’encombrement à la demi-largeur utile.

## Bilan

- **Mécanique et modélisation.** Refaire I.6 en transportant deux fois le torseur. Pour I.13, relier la singularité de la raideur à la translation rigide avant de calculer des racines. Reprendre I.14 à I.16 pour passer d’une raideur de rotation locale à une force de rappel équivalente.
- **Asservissement.** Retrouver le signe du couplage électrique par la puissance, puis tracer le Bode d’un correcteur à avance de phase à partir de ses deux cassures. I.26 montre comment placer une phase à une pulsation qui doit aussi satisfaire le critère de gain. La justification de stabilité et la validité du modèle à cette pulsation sont deux vérifications distinctes.
- **Optique ondulatoire.** Décomposer une polarisation incidente sur les axes d’une lame et conserver une convention de phase au retour. En diffraction, distinguer le diamètre du premier anneau noir, la longueur d’onde dans le vide et le rôle de l’ouverture numérique.
- **Optique géométrique.** Refaire II.15 et II.16 en dessinant deux projections du même cône. Utiliser ensuite II.19 et II.23 pour passer d’un déplacement du miroir à un déplacement du faisceau au détecteur. La lecture des cotes de II.25 demande de conserver les distances dans le repère propre à la photodiode.
