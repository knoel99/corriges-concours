# Centrale-Supélec MP — Physique-chimie 2 2019 · Corrigé guidé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | GPT-6.2 Astra | max · vitesse non renseignée | non renseignée | — |

## Présentation du sujet

Pourquoi le relief d'un doigt donne-t-il une image contrastée ? La partie I (Q1 à Q27) commence par mettre en défaut une explication plausible : avec une seule lentille, on pourrait espérer voir les crêtes nettes et les creux très flous. La suite cherche l'explication du côté de l'éclairage. Les raccordements d'ondes à un dioptre et à une marche de potentiel font apparaître la même distinction entre **amplitude présente** et **flux transmis**.

La partie II (Q28 à Q44), indépendante, change d'échelle : échappement d'une particule alpha, puissance dégagée par un échantillon, température d'un fût entier. La chimie finale traite une autre étape, la fabrication du verre : un équilibre bien choisi évite le moussage.

**Organisation possible des 4 heures**, calculatrice autorisée : 2 h 15 pour la première partie, 1 h 30 pour la seconde, 15 min de vérification. Les questions de lois de cours (Q9, Q12, Q29, Q36, Q39) et les bilans courts (Q15, Q32 à Q35) sont abordables indépendamment de plusieurs calculs antérieurs. Les difficultés se concentrent dans les signes des vecteurs d'onde, la comparaison de longueurs en Q27 et la distinction entre deux températures limites en Q38.

## Partie I — Capture d’empreintes digitales par réflexion totale frustrée

On traite successivement la position de l'image, la netteté et le contraste. Un système qui conjugue parfaitement deux plans n'explique pas encore pourquoi deux points du plan objet renvoient des quantités de lumière différentes.

### I.A — Optique géométrique

### I.A.1) Conception du système optique

### Q1
> [!INDICATION]
> Suivre un rayon qui atteint la face de sortie un peu au-dessus de l'axe. Quel prolongement permet de construire l'image apparente ?

> [!INDICATION]
> Les deux triangles de sommet $A$ et $A_1$ ont la même hauteur. Écrire leurs tangentes avant d'utiliser l'approximation des petits angles.

#### Solution

Soient $i$ et $r$ les angles du rayon avec la normale en $I$, dans le verre et dans l'air respectivement. Le rayon sortant diverge de l'axe ; son prolongement vers la gauche rencontre l'axe en $A_1$. En distances positives,

$$
\begin{aligned}
\tan i&=\frac{HI}{AH},\\
\tan r&=\frac{HI}{A_1H}.
\end{aligned}
$$

La loi exacte est $n\sin i=\sin r$. Dans les conditions de Gauss, sinus et tangente sont tous deux assimilables à l'angle en radians. Il vient $A_1H=AH/n$. Le résultat ne dépend pas du rayon paraxial choisi. Avec l'axe orienté vers le CCD, les deux abscisses par rapport à $H$ sont négatives :

$$\boxed{\overline{HA_1}=\frac{\overline{HA}}{n}}$$

> [!METHODE]
> Identifier l'objet de chaque élément optique. $A_1$ est une image virtuelle pour le dioptre, mais les rayons qui arrivent sur la lentille divergent comme s'ils venaient de $A_1$ : c'est un objet réel pour elle.

### Q2
> [!INDICATION]
> Exprimer la distance objet apparent-écran à partir des deux abscisses prises depuis $O$. Le grandissement fournit une seconde équation.

#### Solution

L'objet et son image sont de part et d'autre de la lentille. Il ne faut pas additionner leurs abscisses algébriques : la distance imposée est $D_1=p'-p$. En remplaçant $p'$ par $\gamma p$, puis en isolant successivement les deux inconnues, on trouve

$$
\begin{aligned}
p&=\frac{D_1}{\gamma-1},\\
p'&=\frac{\gamma D_1}{\gamma-1}.
\end{aligned}
$$

La conjugaison de Descartes peut s'écrire $1/f'=-D_1/(pp')$. D'où

$$\boxed{f'=-\frac{\gamma D_1}{(1-\gamma)^2}}$$

Pour $\gamma<0$, les expressions donnent bien $p<0$, $p'>0$ et $f'>0$ : les trois signes sont cohérents avec la construction.

### Q3
> [!INDICATION]
> Introduire le module du grandissement pour ne manipuler que des nombres positifs. Chercher le minimum d'une expression inchangée si l'on échange un nombre avec son inverse.

#### Solution

Notons $g=|\gamma|$. L'expression de Q2 se réarrange en

$$
\begin{aligned}
\frac{D_1}{f'}&=\frac{(1+g)^2}{g},\\
\frac{D_1}{f'}-4&=\frac{(g-1)^2}{g}.
\end{aligned}
$$

Le membre de droite de la seconde ligne est positif ou nul ; il s'annule pour $g=1$. **Pour une focale donnée, la distance minimale objet réel-image réelle est $4f'$.** Pour une distance donnée, la condition demandée est donc

$$\boxed{0<f'\leq D_1/4}$$

À la limite, les distances objet-lentille et lentille-écran valent chacune $2f'$. En deçà de la focale limite, les grandissements de modules $g$ et $1/g$ correspondent aux deux positions conjuguées de la lentille.

### Q4
> [!INDICATION]
> Avant d'appliquer les formules de Q2, enlever de la distance doigt-écran le décalage dû au dioptre.

#### Solution

La distance physique entre $A$ et la face de sortie est $L=3\,\mathrm{cm}$. Vu depuis l'air, le point paraît à $L/n=2\,\mathrm{cm}$ en arrière de cette face. Le point $A_1$ est donc avancé de $1\,\mathrm{cm}$ par rapport à $A$. La bonne séparation pour la lentille est

$$D_1=D-L+\frac Ln=9\,\mathrm{cm}.$$

Puisque l'image est deux fois plus grande que l'objet, la distance image doit être le double de la distance objet en valeur absolue. Leur somme géométrique valant $9\,\mathrm{cm}$, on trouve $p=-3\,\mathrm{cm}$ et $p'=6\,\mathrm{cm}$. Enfin,

$$f'=\left(\frac1{p'}-\frac1p\right)^{-1}=2\,\mathrm{cm}.$$

**On place la lentille à $6\,\mathrm{cm}$ devant le CCD et on choisit une focale de $2\,\mathrm{cm}$.**

### Q5
> [!INDICATION]
> Se placer sur la branche où l'image est déjà agrandie. Quand la lentille se rapproche de l'objet apparent, quelle surface matérielle rencontre-t-elle en premier ?

#### Solution

À séparation $D_1$ donnée, considérons la focale comme fonction de $g=|\gamma|$ :

$$\frac{\mathrm df'}{\mathrm dg}=D_1\frac{1-g}{(1+g)^3}.$$

Sur la branche $g>1$, cette dérivée est négative. **Pour agrandir davantage sans allonger le dispositif, il faut réduire $f'$** et choisir la position de lentille proche de l'objet. En effet, $|p|=D_1/(1+g)$ diminue.

La limite $|p|\to 0$ du modèle abstrait n'est pas accessible : $A_1$ est dans le prisme, alors que la lentille est dans l'air. Même si son centre atteignait la face de sortie, $|p|$ vaudrait encore $L/n$. Ainsi

$$g\leq\frac{nD_1}{L}-1=3{,}5$$

pour le montage numérique. D'autres contraintes peuvent intervenir plus tôt : une image entière doit tenir sur le CCD et, à diamètre utile fixé, de fortes ouvertures rendent l'approximation paraxiale moins bonne.

### I.A.2) Résolution de l’image

### Q6
> [!INDICATION]
> Comparer des longueurs dans le même plan. Combien de mesures par période permettent de représenter une alternance clair-sombre ?

#### Solution

Le CCD ne reçoit pas un réseau de pas $a$, mais un réseau image de pas $a'=|\gamma|a$. Le signe négatif du grandissement inverse l'image sans changer ses espacements positifs. Ici, $a'=200\,\mu\mathrm m$.

La condition grossière $l_c<a'$ évite qu'un pixel couvre toute la période. Pour restituer le motif périodique et pas seulement déceler une variation de signal, le critère d'échantillonnage de sa fréquence fondamentale demande au moins deux échantillons par période :

$$\boxed{l_c\leq a'/2=100\,\mu\mathrm m}$$

À la limite exacte, le contraste mesuré peut être mauvais suivant le placement du motif par rapport aux pixels. **Un pas de $50\,\mu\mathrm m$, par exemple**, donne quatre échantillons par période ; c'est une recommandation, non une dimension imposée du capteur.

### Q7
> [!INDICATION]
> Le déplacement du creux est longitudinal, pas transversal. Comment la distance image varie-t-elle quand on modifie un peu la distance objet ?

> [!INDICATION]
> Une fois le sommet $M'_2$ du cône localisé, comparer ses sections prises à la monture et sur le CCD.

#### Solution

La conjugaison porte sur les abscisses algébriques. Quand $p$ varie à focale fixée, sa différentielle donne

$$-\frac{\mathrm dp'}{p'^2}+\frac{\mathrm dp}{p^2}=0.$$

Le creux est en arrière des crêtes côté objet : son abscisse est $p-e$. L'image se déplace donc de $-\gamma^2 e$ au premier ordre. Sa distance positive à l'écran est **$e'\simeq\gamma^2e$**. Pour les données, elle vaut environ $120\,\mu\mathrm m$, petite devant $p'=6\,\mathrm{cm}$.

Le faisceau issu de $M_2$ converge en $M'_2$, puis diverge de nouveau avant d'atteindre le CCD. Les deux diamètres considérés sont proportionnels aux distances à $M'_2$ :

$$
\begin{aligned}
\frac{\phi}{d}&=\frac{e'}{p'-e'},\\
\phi&\simeq\frac{d\gamma^2 e}{p'}.
\end{aligned}
$$

En remplaçant $p'$ par $\gamma p$, on obtient **$\phi\simeq\gamma d e/p$**.

> [!PIEGE]
> Le facteur $|\gamma|$ agrandit une longueur dans un plan transversal. Pour deux plans objets voisins séparés axialement, le facteur de déplacement des plans images est $\gamma^2$.

### Q8
> [!INDICATION]
> Traduire le flou recherché en comparant deux longueurs sur le CCD. Tester ensuite la pente d'un rayon marginal côté objet.

#### Solution

La tache doit être plus large que l'espacement des deux images nettes, soit $|\gamma|a$. D'après Q7, son diamètre vaut approximativement $|\gamma|de/|p|$. Le grandissement se simplifie dans la comparaison, qui devient

$$\boxed{d>|p|\frac ae}.$$

Le rapport $a/e$ vaut environ $3{,}3$. La lentille devrait donc avoir un diamètre supérieur à $10\,\mathrm{cm}$ pour un objet placé à seulement $3\,\mathrm{cm}$ de son centre. Pour le point objet axial, l'angle du rayon allant au bord de la monture aurait une tangente supérieure à $1{,}67$, soit un angle supérieur à environ $59^\circ$.

**L'ouverture nécessaire n'est pas paraxiale.** C'est une vérification de cohérence : on ne peut pas utiliser le résultat de Gauss pour garantir un flou qui demanderait précisément de sortir du domaine de Gauss.

### I.A.3) Réflexion totale

### Q9
> [!INDICATION]
> Distinguer le plan qui contient les rayons, la loi angulaire de réflexion et celle de réfraction. Préciser la référence des angles.

#### Solution

Au point de rencontre avec un dioptre entre milieux isotropes, on trace la normale locale. Sauf en incidence normale, elle définit avec le rayon incident le **plan d'incidence**.

- **Réflexion.** Le rayon réfléchi est dans ce plan, dans le milieu d'origine. Les demi-droites incidente et réfléchie issues du point d'incidence sont symétriques par rapport à la normale. Pour les angles non orientés à cette normale, $i'_1=i_1$.
- **Réfraction.** Le rayon réfracté, s'il existe, est dans le même plan et passe dans le second milieu en conservant le sens de la composante tangentielle de propagation. Avec les angles mesurés à la normale, $n_1\sin i_1=n_2\sin i_2$.

En incidence normale, le rayon réfracté reste dans le prolongement du rayon incident, tandis que le rayon réfléchi repart en sens inverse.

### Q10
> [!INDICATION]
> Demander si la loi de réfraction admet toujours un angle réel dans le second milieu.

#### Solution

La loi de Snell-Descartes impose $\sin i_2=(n_1/n_2)\sin i_1$. Si $n_1\leq n_2$, cette relation n'interdit jamais la réfraction. Si $n_1>n_2$, il existe un angle critique $i_c$ défini par une réfraction à $90^\circ$ :

$$i_c=\arcsin(n_2/n_1).$$

Pour **$i_1>i_c$**, le sinus exigé serait supérieur à 1. On parle de **réflexion totale** : à une interface unique entre deux milieux transparents semi-infinis, toute la puissance incidente revient du côté incident. Le cas d'égalité est le cas limite d'une propagation rasante.

> [!PIEGE]
> « Totale » qualifie la réflexion en puissance. Cela ne démontre pas que le champ électrique soit nul de l'autre côté du dioptre.

### Q11
> [!INDICATION]
> Suivre le rayon qui entre sans déviation dans le prisme rectangle isocèle, puis appliquer le test de Q10 à l'hypoténuse.

#### Solution

L'entrée normale sur l'une des petites faces fixe la direction du rayon dans le prisme. La normale à l'hypoténuse fait alors un angle de $45^\circ$ avec ce rayon. Or, pour sortir du verre d'indice $1{,}5$ vers l'air, l'angle critique est

$$i_c=\arcsin(1/1{,}5)\simeq41{,}8^\circ.$$

Le rayon est réfléchi. **Si l'on modélise la face par le seul dioptre verre-air, aucun rayon réfracté n'éclaire le doigt à travers l'air.** Cela ne contredit pas la possibilité de former une image par la lentille : le problème est d'expliquer l'intensité renvoyée par chaque point. Au contact direct de la peau, le second milieu n'est d'ailleurs plus l'air.

### I.B — Passage d’une onde électromagnétique sur un dioptre

### I.B.1) Relation de dispersion

### Q12
> [!INDICATION]
> Partir des quatre équations locales. Pour éliminer le champ magnétique, quelle opération appliquer à Maxwell-Faraday ?

> [!INDICATION]
> Une fois l'équation d'onde obtenue, y substituer une onde plane harmonique avant de conclure sur la dispersion.

#### Solution

En l'absence de charges et de courants dans le vide, les équations locales sont

$$
\begin{aligned}
\nabla\cdot\vec E&=0,\\
\nabla\cdot\vec B&=0,\\
\nabla\times\vec E&=-\partial_t\vec B,\\
\nabla\times\vec B&=\mu_0\varepsilon_0\,\partial_t\vec E.
\end{aligned}
$$

Le rotationnel de la troisième équation a pour premier membre $\nabla(\nabla\cdot\vec E)-\Delta\vec E$, donc $-\Delta\vec E$. Son second membre est $-\partial_t(\nabla\times\vec B)$, que l'on exprime par la dernière équation. On obtient la même équation pour $\vec B$ en permutant le rôle des deux rotationnels :

$$\boxed{\Delta\vec F-\mu_0\varepsilon_0\,\partial_t^2\vec F=\vec 0,\qquad \vec F\in\{\vec E,\vec B\}}$$

Sur une onde proportionnelle à $\exp[j(\vec k\cdot\vec r-\omega t)]$, le laplacien multiplie par $-k^2$, la dérivée temporelle seconde par $-\omega^2$. En posant $c=(\mu_0\varepsilon_0)^{-1/2}$ :

$$
\begin{aligned}
k^2&=\omega^2/c^2,\\
v_\varphi&=\omega/k=c.
\end{aligned}
$$

La vitesse de phase étant identique pour toutes les pulsations, **le vide est non dispersif**.

### Q13
> [!INDICATION]
> Reprendre l'étape où apparaît le produit perméabilité-permittivité. La transparence renseigne-t-elle sur la dépendance en fréquence de l'indice ?

#### Solution

Le milieu du sujet conserve la perméabilité $\mu_0$ mais sa permittivité à la fréquence considérée est $n^2\varepsilon_0$. Pour une onde monochromatique, le nombre d'onde positif est donc

$$\boxed{k=\frac{n(\omega)\omega}{c}=nk_0}.$$

La vitesse de phase, vitesse de déplacement d'un plan de phase constante, vaut

$$\boxed{v_\varphi=\frac{c}{n(\omega)}}.$$

Une dépendance de $n$ en $\lambda_0$ est une dépendance en $\omega$, puisque $\lambda_0=2\pi c/\omega$. **Il y a dispersion si $n$ varie dans la bande considérée.** Un indice réel exprime ici l'absence d'atténuation d'une onde plane progressive dans le milieu homogène ; il n'impose pas un indice constant.

### I.B.2) Coefficients de réflexion et de transmission

### Q14
> [!INDICATION]
> Évaluer les champs totaux juste à gauche et juste à droite de l'interface, au même point et au même instant.

#### Solution

Du côté verre, le champ total est la somme des champs incident et réfléchi. Du côté air, il n'y a que le champ transmis. Les trois champs électriques sont selon $\vec e_y$, tangent au dioptre. La continuité impose l'égalité des composantes selon $y$.

Pour un point du dioptre, $z=0$ ; chacun des produits scalaires de phase se réduit à $k_xx$. Le facteur $E_0\exp(-j\omega\tau)$, où $\tau$ est le temps d'observation, est commun aux trois termes. Après simplification :

$$\boxed{\exp(jk_{ix}x)+r\exp(jk_{rx}x)=t\exp(jk_{tx}x)}\tag{I.1}$$

Cette condition porte sur **tout** le dioptre, et non seulement sur le point d'incidence d'un rayon.

### Q15
> [!INDICATION]
> Choisir un point de l'interface où toutes les phases spatiales sont particulièrement simples.

#### Solution

Puisque (I.1) est vraie pour tout $x$, elle l'est à l'origine. En $x=0$, chaque exponentielle vaut 1. Les amplitudes **complexes**, et non leurs modules ou leurs carrés, satisfont donc

$$\boxed{1+r=t}\tag{I.2}$$

### Q16
> [!INDICATION]
> Écrire géométriquement la composante parallèle au dioptre pour chacun des trois vecteurs. L'angle du sujet est compté depuis la normale.

#### Solution

Pour les rayons incident et réfléchi, le module du vecteur d'onde vaut $nk_0$. Leurs composantes selon $x$ sont $nk_0\sin i_1$ et $nk_0\sin i'_1$. Leur égalité, pour les angles géométriques entre 0 et $\pi/2$, donne la loi de réflexion **$i'_1=i_1$**.

Dans l'air, une onde propagative a pour module $k_0$ et pour composante tangentielle $k_0\sin i_2$. L'accord avec le champ incident impose

$$\boxed{\sin i_2=n\sin i_1}.$$

On retrouve la loi de réfraction verre-air. Même si le membre de droite dépasse 1, l'accord des composantes tangentielles reste valable ; c'est alors la représentation du champ transmis par un rayon d'angle réel $i_2$ qu'il faut abandonner.

### Q17
> [!INDICATION]
> Calculer le champ magnétique de chaque onde à partir de Maxwell-Faraday. Laquelle de ses composantes change de signe, à amplitude électrique égale, quand on réfléchit le vecteur d'onde ?

#### Solution

Avec la convention $\exp[j(\vec k\cdot\vec r-\omega\tau)]$, Maxwell-Faraday devient $\vec k\times\vec E=\omega\vec B$. Pour un champ électrique selon $y$, on en tire

$$
\begin{aligned}
B_x&=-k_z E_y/\omega,\\
B_z&=k_x E_y/\omega.
\end{aligned}
$$

Dans le verre, $k_z$ vaut $+k_{iz}$ à l'aller et $-k_{iz}$ au retour. À l'origine, la somme des composantes magnétiques selon $x$ est donc proportionnelle à $-k_{iz}+rk_{iz}$ ; dans l'air, elle est proportionnelle à $-tk_{tz}$, avec le même facteur. La continuité donne

$$\boxed{k_{iz}(1-r)=k_{tz}t}\tag{I.3}$$

La composante $B_z$ ne fournit pas de troisième équation indépendante, car les $k_x$ sont égaux. Avec $\nu=k_{tz}/k_{iz}$, la nouvelle équation et Q15 redonnent $r=(1-\nu)/(1+\nu)$ et $t=2/(1+\nu)$.

### Q18
> [!INDICATION]
> Placer mentalement l'angle droit entre le dioptre et sa normale ; repérer la composante adjacente à $i_1$.

#### Solution

L'onde incidente avance à la fois vers les $x$ croissants et vers les $z$ croissants dans la convention de la figure 7. Son vecteur d'onde est dans le plan $xz$ et a pour module $nk_0$. Puisque l'angle $i_1$ est pris avec $\vec e_z$, les composantes sont

$$
\begin{aligned}
\boxed{k_{ix}=nk_0\sin i_1},\\
\boxed{k_{iz}=nk_0\cos i_1}.
\end{aligned}
$$

Il n'y a pas de composante selon $y$, qui est ici la direction de polarisation électrique.

### Q19
> [!INDICATION]
> Utiliser d'abord l'accord de phase selon $x$, puis la relation de dispersion dans l'air. Examiner le signe du carré qui en résulte.

> [!INDICATION]
> Pour choisir entre deux racines, imposer soit une propagation vers l'air, soit un champ borné loin du dioptre, avec la convention de phase donnée.

#### Solution

Introduisons $s=n\sin i_1$. L'accord de phase impose $k_{tx}=k_0s$ ; la dispersion dans l'air s'écrit $k_{tx}^2+k_{tz}^2=k_0^2$. Il s'agit de carrés algébriques, non de modules au carré. Ainsi

$$k_{tz}^2=k_0^2(1-s^2).$$

**Si $s<1$**, la racine positive $k_{tz}=k_0\sqrt{1-s^2}$ décrit l'onde sortante. En notant $\tau$ l'instant d'observation :

$$\vec E_t=tE_0\vec e_y\exp\!\left[j\left(k_0sx+k_0\sqrt{1-s^2}\,z-\omega\tau\right)\right].$$

À $s=1$, la même formule s'applique avec $k_{tz}=0$ et la propagation est tangente au dioptre.

**Si $s>1$**, posons $\kappa_o=k_0\sqrt{s^2-1}>0$. Avec $k_{tz}=+j\kappa_o$, le facteur $\exp(jk_{tz}z)$ décroît dans l'air. La racine opposée donnerait un champ croissant jusqu'à l'infini. La solution physique est

$$\boxed{\vec E_t=tE_0\vec e_y\exp(-\kappa_o z)\exp[j(k_0sx-\omega\tau)]}.$$

> [!METHODE]
> Pour choisir le signe d'un nombre d'onde imaginaire, le réinjecter dans l'exponentielle complète. Le bon signe dépend de la convention ; la décroissance loin de la source n'en dépend pas.

### Q20
> [!INDICATION]
> Séparer les directions de variation de la phase et de l'amplitude. Pour le flux normal, repérer les deux composantes de champ qui interviennent dans le vecteur de Poynting.

#### Solution

L'exponentielle complexe décrit une progression parallèle au dioptre. L'exponentielle réelle décrit une atténuation normale : c'est une **onde évanescente dans la direction $z$**. L'amplitude est divisée par le nombre d'Euler pour $z=\delta$ avec

$$\boxed{\delta=\frac1{\kappa_o}=\frac{\lambda_0}{2\pi\sqrt{n^2\sin^2 i_1-1}}}.$$

La seule composante de $\vec B$ contribuant au flux selon $z$ est $B_x$. Elle est proportionnelle à $-k_{tz}E_y$, donc en quadrature avec $E_y$ lorsque $k_{tz}$ est imaginaire pur. Plus précisément, en amplitudes complexes locales,

$$\langle S_z\rangle=-\frac{1}{2\mu_0}\operatorname{Re}(E_yB_x^*)=0.$$

**Il n'y a pas de transport moyen d'énergie vers les $z$ croissants pour cette onde seule.** Un transport parallèle à la surface reste possible.

> [!PIEGE]
> $\delta$ est une longueur de décroissance du champ, pas du carré du champ. Cette distinction donnera un facteur 2 dans l'exposant en Q27.

### I.C — Barrière de potentiel et effet tunnel en physique quantique. Analogie avec la réflexion totale frustrée

### I.C.1) Marche de potentiel

### Q21
> [!INDICATION]
> Dans une région à potentiel constant, mettre l'équation stationnaire sous la forme d'une équation différentielle à coefficients constants.

#### Solution

Dans la région de gauche, $V=0$ et le laplacien se réduit à la dérivée seconde selon $x$. Après multiplication par $-2m/\hbar^2$, l'équation de Schrödinger devient

$$\Phi_G''+\frac{2mE}{\hbar^2}\Phi_G=0.$$

Pour une particule incidente d'énergie positive, les racines de l'équation caractéristique sont opposées et imaginaires pures. En choisissant $k=\sqrt{2mE}/\hbar>0$ :

$$\boxed{\Phi_G=A\exp(jkx)+B\exp(-jkx)}.$$

Pour identifier les sens de propagation, il faut rétablir le facteur $\exp(-j\omega\tau)$. Le premier terme avance vers la marche, le second s'en éloigne.

### Q22
> [!INDICATION]
> Reprendre le calcul à droite avec l'énergie disponible dans cette région. Distinguer une condition d'incidence et une condition de comportement à l'infini.

#### Solution

Le coefficient de $\Phi_D$ dans l'équation $\Phi_D''+q^2\Phi_D=0$ vaut $q^2=2m(E-V_0)/\hbar^2$. Pour les deux cas demandés, la forme générale est

$$\Phi_D=C\exp(jqx)+D\exp(-jqx).$$

- **Au-dessus de la marche**, $q=\sqrt{2m(E-V_0)}/\hbar$ est réel positif. Le terme en $D$ représenterait une onde venant de la droite. Or la particule arrive uniquement de la gauche : $D=0$.
- **Sous le seuil**, $q=j\kappa$ avec $\kappa=\sqrt{2m(V_0-E)}/\hbar>0$. Le terme en $C$ décroît comme $\exp(-\kappa x)$, celui en $D$ croît comme $\exp(+\kappa x)$. Pour une marche qui s'étend jusqu'à $+\infty$, cette croissance est inadmissible : $D=0$.

> [!PIEGE]
> Le terme croissant est exclu dans une région interdite *semi-infinie*. Dans une barrière d'épaisseur finie, les deux solutions exponentielles sont en général nécessaires pour satisfaire le raccordement sur la deuxième face.

### Q23
> [!INDICATION]
> Raccorder d'abord les valeurs des fonctions en zéro, puis leurs pentes. Normaliser ensuite l'amplitude incidente à l'unité.

#### Solution

Pour un saut **fini** de potentiel à masse constante, $\Phi$ et $\Phi'$ sont continues. La première condition donne $A+B=C$. Lors de la dérivation, le terme réfléchi acquiert le signe opposé à celui du terme incident ; la deuxième condition donne donc $k(A-B)=qC$.

Après division par $A$, et par $k$ dans la seconde équation, posons $r=B/A$, $t=C/A$ et $\nu=q/k$. On retrouve la structure des deux raccordements optiques :

$$
\begin{aligned}
1+r&=t,\\
1-r&=\nu t.
\end{aligned}
$$

L'addition élimine $r$, puis la première équation redonne $r$ :

$$
\begin{aligned}
\boxed{t=\frac{2}{1+\nu}},\\
\boxed{r=\frac{1-\nu}{1+\nu}}.
\end{aligned}
$$

Ces formules d'**amplitude** restent valables pour $q$ imaginaire.

### Q24
> [!INDICATION]
> La probabilité de traverser se définit par un rapport de flux, pas seulement par le carré d'une amplitude. Comparer les vitesses associées aux deux nombres d'onde.

#### Solution

Le courant $\vec J=(\hbar/m)\operatorname{Im}(\Psi^*\nabla\Psi)$ mesure un flux de probabilité. Pour une onde plane de vecteur d'onde réel, $\nabla\Psi=j\vec k\Psi$, donc

$$\vec J=|\Psi|^2\frac{\hbar\vec k}{m}.$$

Le flux incident est positif selon $x$. Le courant réfléchi est dirigé vers $-x$, mais son coefficient de réflexion est défini positif. Le courant transmis utilise le nombre d'onde $q$ et non $k$. Il en résulte

$$
\begin{aligned}
R&=-\frac{J_{rx}}{J_{ix}}=\frac{|B|^2}{|A|^2},\\
T&=\frac{J_{tx}}{J_{ix}}=\frac{q|C|^2}{k|A|^2}.
\end{aligned}
$$

En particulier $R=|r|^2$ et $T=\nu|t|^2$. Avec $\nu$ réel positif, Q23 donne

$$
\begin{aligned}
\boxed{R=\frac{(1-\nu)^2}{(1+\nu)^2}},\\
\boxed{T=\frac{4\nu}{(1+\nu)^2}}.
\end{aligned}
$$

La somme des numérateurs vaut $(1+\nu)^2$. Ainsi **$R+T=1$** : aucune probabilité n'est absorbée par la marche. Pour $V_0=0$, on retrouverait bien $\nu=1$, donc aucune réflexion.

### Q25
> [!INDICATION]
> Une amplitude qui pénètre à droite suffit-elle pour qu'il y ait un courant ? Examiner la phase spatiale de l'exponentielle retenue.

#### Solution

Sous le seuil, le champ de probabilité à droite est proportionnel à une unique exponentielle réelle décroissante. Sa phase ne dépend pas de la position. On peut le vérifier sans attribuer de vitesse à un nombre d'onde imaginaire :

$$\Phi_D^*\Phi_D'=-\kappa |C|^2\exp(-2\kappa x).$$

Cette quantité étant réelle, le courant transmis, proportionnel à sa partie imaginaire, est nul. **$T=0$ et $R=1$.** La densité $|\Phi_D|^2$, elle, n'est pas nulle. C'est exactement la distinction rencontrée en optique entre la présence d'un champ dans l'air et l'absence de flux moyen normal.

### I.C.2) Synthèse I.B.2 et I.C.1

### Q26
> [!INDICATION]
> Mettre face à face les deux directions de franchissement : $x$ pour la particule, la normale $z$ pour la lumière. Former dans chaque cas le rapport des nombres d'onde associés à cette direction.

#### Solution

En mécanique quantique, $\hbar^2q^2/(2m)=E-V_0$ est négatif dans le cas considéré. En optique, $k_{tz}^2=k_0^2-k_{tx}^2$ est négatif pour une tout autre raison : la composante tangentielle imposée est trop grande. Le résultat mathématique est le même pour la dépendance **normale** du champ.

| Masque | Contenu | Justification |
|---|---|---|
| 1 | $k_{tz}^2<0$, avec $k_{tz}\in j\mathbb R_+^*$ | La racine retenue donne la décroissance pour $z>0$. |
| 2 | $\nu=j\sqrt{(V_0-E)/E}$ | Diviser le $q$ imaginaire de Q22 par le $k$ réel de Q21. |
| 3 | $r=(1-\nu)/(1+\nu)$ | Raccordement quantique ; le numérateur et le dénominateur sont conjugués. |
| 4 | $\nu=j\sqrt{n^2\sin^2 i_1-1}/(n\cos i_1)$ | Diviser $k_{tz}$ par la composante incidente $k_{iz}$. |
| 5 | Un champ électromagnétique transmis non nul | C'est l'analogue de l'amplitude de probabilité présente dans la marche. |

Dans les deux colonnes, le coefficient de réflexion en amplitude peut avoir une **phase** non nulle bien que son module soit égal à 1.

### I.C.3) Effet tunnel et réflexion totale frustrée

### Q27
> [!INDICATION]
> Quelle longueur de la lame d'air joue le rôle de la largeur de barrière ? Comparer cette longueur à la pénétration de l'amplitude, puis passer à une transmission en puissance.

> [!INDICATION]
> Pour conclure sur le contraste, suivre la lumière que collecte le CCD : est-ce la voie réfléchie ou la voie transmise ?

#### Solution

Dans la barrière quantique, l'échelle d'atténuation de l'amplitude est $1/\kappa$. Son analogue optique est $\delta$. Pour le creux, la séparation normale est $e=30\,\mu\mathrm m$. Or, à l'incidence de $45^\circ$ :

$$
\begin{aligned}
\delta&=\frac{\lambda_0}{2\pi\sqrt{n^2/2-1}},\\
\delta&\simeq 0{,}284\,\mu\mathrm m.
\end{aligned}
$$

Le creux est donc à environ **106 longueurs de pénétration**. Pour une telle épaisseur, l'analogie donnée conduit à une transmission en puissance de dépendance exponentielle $\exp(-2e/\delta)$. Pour chiffrer un nombre très petit, on peut passer au logarithme :

$$\log_{10}T_{\rm creux}\simeq-\frac{2e}{\delta\ln 10}\simeq-91{,}9$$

à un terme de préfacteur près. **$T_{\rm creux}$ est de l'ordre de $10^{-92}$ : la lumière est pratiquement toute réfléchie.**

Au niveau d'une crête, la peau arrive au contact ou dans la zone de champ évanescent. De la lumière peut alors se coupler à la peau au lieu de revenir dans le faisceau réfléchi : la réflexion totale est **frustrée**. La lentille forme sur le CCD l'image de cette répartition d'intensité : **crêtes sombres, creux clairs**.

> [!PIEGE]
> Ne pas utiliser la loi asymptotique de barrière épaisse à $e=0$ pour annoncer une transmission exactement égale à 1. Le contraste demande une baisse de la réflexion au contact, pas la disparition de toute réflexion.

## Partie II — Stockage de déchets radioactifs à haute activité

Le même phénomène tunnel explique à présent une désintégration. Pour passer ensuite du modèle microscopique au bilan thermique, il faut compter des événements par seconde et l'énergie déposée par événement.

### II.A — Énergie cinétique des particules alpha émises et émission thermique d’un échantillon radioactif

### II.A.1) Quelques données sur la radioactivité alpha

L'activité mesure un nombre de désintégrations par seconde pour un échantillon ; la constante radioactive est le taux de désintégration rapporté au nombre de noyaux encore présents.

### II.A.2) Modèle de Gamow (1928)

Le modèle combine une fréquence classique de rencontres avec la barrière et une probabilité quantique de sortie à chaque rencontre. L'expression BKW de cette probabilité est donnée ; il n'est pas demandé de recalculer l'intégrale.

### II.A.3) Questions

### Q28
> [!INDICATION]
> Identifier les charges des deux fragments *après* séparation. Fixer le niveau de référence de l'énergie potentielle.

#### Solution

Quand la particule alpha est hors du puits nucléaire, les deux charges en interaction sont $+2e$ et $+(Z-2)e$. En choisissant $V(+\infty)=0$, l'énergie potentielle coulombienne est leur produit divisé par $4\pi\varepsilon_0r$ :

$$V(r)=\frac{2(Z-2)e^2}{4\pi\varepsilon_0 r}.$$

Comme $e^2/(4\pi\varepsilon_0)=\alpha\hbar c$, il vient

$$\boxed{V(r)=2(Z-2)\alpha\frac{\hbar c}{r}\quad (r>R)}.$$

Le signe positif et la décroissance avec $r$ correspondent bien à une répulsion : la force $-V'(r)\vec e_r$ est dirigée vers l'extérieur.

### Q29
> [!INDICATION]
> Écrire l'équation différentielle pour la population restante, puis imposer la définition de la demi-vie à sa solution.

#### Solution

Pour un nucléide donné, $\lambda$ est indépendante du temps. L'équation $\mathrm dN/\mathrm dt=-\lambda N$ s'intègre par séparation des variables :

$$\ln\frac{N(t)}{N(0)}=-\lambda t.$$

À l'instant $T$ où il reste la moitié des noyaux initiaux, le membre de gauche vaut $\ln(1/2)$. On obtient

$$\boxed{T=\frac{\ln 2}{\lambda}}.$$

Le résultat ne dépend pas du nombre de noyaux de départ. Une activité initiale plus grande ne signifie donc pas nécessairement une demi-vie plus courte : elle peut simplement provenir d'un échantillon plus massif.

### Q30
> [!INDICATION]
> Conserver l'énergie mécanique entre le puits et l'infini. Pour la fréquence, identifier la distance parcourue entre deux rencontres successives avec la barrière.

#### Solution

L'énergie notée $E_\alpha$ est l'énergie mécanique de la particule ; loin du noyau, elle est entièrement cinétique. Dans le puits, le potentiel a la valeur **négative** $-V_0$. La particule y a donc davantage d'énergie cinétique qu'à l'infini :

$$\boxed{E_c=E_\alpha+V_0}.$$

Cette énergie reste petite devant $mc^2=3727\,\mathrm{MeV}$ ; la relation classique $E_c=mv^2/2$ convient pour estimer la vitesse. Dans le modèle diamétral, la particule qui vient de rebondir d'un côté rencontre la barrière de l'autre côté après le temps $2R/v$. Chaque rencontre constituant une tentative de sortie, sa fréquence est

$$\boxed{f=\frac{v}{2R}=\frac{c}{2R}\sqrt{\frac{2(E_\alpha+V_0)}{mc^2}}}.$$

Le rapport sous la racine est sans dimension et $c/R$ a bien la dimension d'une fréquence.

### Q31
> [!INDICATION]
> Distinguer les deux facteurs de la constante radioactive : l'un dépend exponentiellement de l'énergie, l'autre beaucoup plus lentement.

> [!INDICATION]
> Prendre le logarithme de la demi-vie. Examiner ce qui change entre deux isotopes du même élément, plutôt que de supposer toutes les grandeurs constantes.

#### Solution

La combinaison de $\lambda=Pf$ et $P=\exp(-\gamma)$ donne $T=(\ln 2/f)\exp(\gamma)$. Fixons l'unité de temps $t_u$, par exemple l'année pour la figure 10. Alors

$$\log_{10}(T/t_u)=\frac{\gamma}{\ln 10}+\log_{10}\frac{\ln 2}{f t_u}.$$

Avec $K=2(Z-2)\alpha\sqrt{2mc^2}$, le développement de l'exposant tunnel fourni par le sujet conduit à

$$\log_{10}(T/t_u)\simeq\frac{\pi K}{\ln 10}\frac{1}{\sqrt{E_\alpha}}
-\frac{4K}{\ln 10\,\sqrt{V_m}}+\log_{10}\frac{\ln 2}{f t_u}.$$

Pour une famille isotopique, $K$ ne change pas : ni la charge du père ni la masse de l'alpha ne changent. Le rayon nucléaire varie peu, donc la hauteur coulombienne $V_m$, proportionnelle à $1/R$, aussi. Enfin $f$ dépend de l'énergie par un facteur $\sqrt{E_\alpha+V_0}$ qui ne figure que **sous un logarithme**. À la précision de la loi empirique, on remplace ces termes lentement variables par leur valeur typique. On retrouve

$$\boxed{\log_{10}(T/t_u)\simeq C_1/\sqrt{E_\alpha}+C_2}$$

avec $C_1=\pi K/\ln 10$. La diminution de la demi-vie quand l'énergie augmente a un sens physique : le franchissement devient plus probable. Il n'est pas nécessaire de prétendre que $f$ est rigoureusement constante.

### Q32
> [!INDICATION]
> Partir d'un kilogramme de matière. Combien de désintégrations s'y produisent chaque seconde, et que devient l'énergie cinétique des fragments ?

#### Solution

La grandeur intensive cherchée est le quotient de la puissance thermique par la masse de matière qui la produit. Si l'énergie libérée sous forme cinétique est arrêtée et thermalisée dans l'échantillon, la puissance est le produit « nombre de désintégrations par seconde × énergie déposée par désintégration ». Pour un échantillon homogène,

$$w=A_m\langle E_{\rm déposée}\rangle.$$

Les énergies alpha de la figure 10 sont de quelques MeV. Pour l'ordre de grandeur, négligeons le recul du noyau lourd et prenons par exemple $5\,\mathrm{MeV}$ par désintégration, soit $8\times10^{-13}\,\mathrm J$. Un kilogramme contient mille grammes : l'activité correspondante est donc $3\times10^{13}\,\mathrm{Bq}$, non $3\times10^7\,\mathrm{Bq}$. Le produit donne

$$\boxed{w\simeq 24\,\mathrm{W\,kg^{-1}}}.$$

Le résultat significatif est **quelques dizaines de watts par kilogramme** ; le sujet ne fixe pas l'isotope qui permettrait de donner une énergie exacte.

### Q33
> [!INDICATION]
> Multiplier la puissance par kilogramme par le nombre de kilogrammes contenus dans un volume élémentaire.

#### Solution

Dans un volume $\mathrm dV$, la masse est $\rho\,\mathrm dV$ et la puissance radioactive thermalisée vaut $w\rho\,\mathrm dV$. Le coefficient du volume est donc

$$\boxed{u_{\rm échantillon}=\rho w\quad\text{en }\mathrm{W\,m^{-3}}}.$$

C'est une **source volumique de chaleur**, non une énergie déjà stockée par unité de volume. Pour le colis de verre de la suite, le sujet fournira directement la puissance totale : il ne faut pas lui attribuer l'activité massique de l'échantillon de Q32.

### II.B — Température d’un fût de stockage

### II.B.1) Présentation d’un fût de stockage

Le verre produit de la chaleur dans tout son volume ; le milieu extérieur l'évacue par la surface. On néglige les bases du cylindre et la chute de température dans l'acier. Le refroidissement ventilé et le refroidissement naturel se distinguent par leur coefficient d'échange.

### II.B.2) Bilan thermique

### Q34
> [!INDICATION]
> Repérer dans les données la puissance d'un colis entier et le volume de matière qui la dégage.

#### Solution

L'émission volumique moyenne s'obtient en divisant la puissance $\mathcal P$ par le volume actif $V$. Le volume de verre indiqué est $175\,\mathrm L$, soit $0{,}175\,\mathrm{m^3}$. Pour la première décennie,

$$\boxed{u=\frac{\mathcal P}{V}\simeq\frac{2{,}0\times10^3}{0{,}175}\,\mathrm{W\,m^{-3}}
\simeq1{,}14\times10^4\,\mathrm{W\,m^{-3}}}.$$

Ce $u$ est pris uniforme dans le modèle. Les dimensions du conteneur sont des dimensions d'encombrement : pour déterminer la puissance par volume de matière, on utilise le volume de verre annoncé.

### Q35
> [!INDICATION]
> Dessiner deux cylindres emboîtés. Pour le système constitué par la couronne, préciser quel flux entre, quel flux sort et quelle puissance naît sur place.

#### Solution

Comptons tous les flux $\phi(r)$ positivement dans le sens radial sortant. Le flux sur le cylindre de rayon $r$ **entre** dans la couronne, tandis que celui sur le cylindre de rayon $r+\mathrm dr$ **sort** de la couronne. Son volume au premier ordre vaut $2\pi rH\,\mathrm dr$. Il n'y a pas de transfert par les bases dans le modèle radial.

Sur une même durée élémentaire, la variation d'énergie interne est négligeable en régime quasi-permanent. Après division du bilan par cette durée :

$$0=\phi(r)-\phi(r+\mathrm dr)+u\,2\pi rH\,\mathrm dr+o(\mathrm dr).$$

On en déduit

$$\boxed{\frac{\mathrm d\phi}{\mathrm dr}=2\pi rHu}\tag{II.1}$$

Le signe est vérifiable : en allant vers la paroi, chaque cylindre doit évacuer la chaleur d'un volume de verre plus grand.

### Q36
> [!INDICATION]
> Ne pas confondre le vecteur densité de flux de Fourier avec la puissance qui traverse la surface latérale entière.

#### Solution

Pour le verre de conductivité thermique $\lambda$, la loi locale de Fourier s'écrit

$$\vec j_{\rm th}=-\lambda\nabla T.$$

La température ne dépend que de $r$, donc $\nabla T=T'(r)\vec e_r$. À rayon donné, la composante radiale de $\vec j_{\rm th}$ est la même sur tout le cylindre. L'intégrale de flux sur la surface latérale d'aire $2\pi rH$ se réduit donc à

$$\boxed{\phi(r)=-2\pi rH\lambda T'(r)}\tag{II.2}$$

Pour un centre plus chaud que la paroi, $T'<0$ et la puissance est bien dirigée vers l'extérieur.

### Q37
> [!INDICATION]
> Quelle puissance totale peut traverser un cylindre dont le rayon tend vers zéro en l'absence de source linéique sur l'axe ?

> [!INDICATION]
> Utiliser la condition sur l'axe pour le flux, puis la condition sur la paroi pour la température.

#### Solution

L'intégration de (II.1) donne $\phi(r)=\pi Hu r^2+C$. Le flux tend vers zéro sur l'axe : il n'y a pas de fil chauffant concentrant une puissance finie à rayon nul. Ainsi $C=0$. Ce résultat se lit aussi directement : le cylindre de rayon $r$ évacue toute la puissance créée dans son volume intérieur $\pi r^2H$.

En reportant dans (II.2), il vient $T'(r)=-ur/(2\lambda)$. La pente s'annule sur l'axe, comme l'exige la symétrie. Intégrons cette relation entre le point $r$ et la paroi de rayon $R$ (le rayon $a$ de l'introduction) :

$$\boxed{T(r)=T(R)+\frac{u}{4\lambda}(R^2-r^2)}.$$

Le profil est parabolique, **maximal au centre**, et l'écart centre-paroi vaut $uR^2/(4\lambda)$. La conduction intérieure fixe cet écart mais ne suffit pas à déterminer $T(R)$.

### Q38
> [!INDICATION]
> Il manque une condition pour connaître la température de paroi. Identifier la grandeur qui doit être identique de part et d'autre de l'interface verre-air dans le modèle du fût.

> [!INDICATION]
> Calculer séparément la surtempérature paroi-air et la surtempérature cœur-paroi. À laquelle s'applique directement la ventilation ?

#### Solution

À rayon $R$, le flux de Q37 divisé par $2\pi RH$ vaut $uR/2$. Il est égal au flux conducto-convectif de Newton, $h[T(R)-T_f]$. D'où deux contributions, toutes deux positives :

$$
\begin{aligned}
T(R)-T_f&=\frac{uR}{2h},\\
T(0)-T(R)&=\frac{uR^2}{4\lambda}.
\end{aligned}
$$

Le rayon est la moitié de $43\,\mathrm{cm}$, soit $0{,}215\,\mathrm m$. Pour la puissance initiale, le flux surfacique est de l'ordre de $1{,}23\,\mathrm{kW\,m^{-2}}$. Le verre oppose un écart cœur-paroi de $132\,\mathrm K$, qu'il y ait ou non ventilation. La division de l'activité par trois divise par trois la puissance thermique à énergie moyenne déposée inchangée ; **toutes les surtempératures**, et non les températures absolues, sont alors divisées par trois.

| Étape | Échange avec l'extérieur | Paroi au-dessus de $T_f$ | Cœur au-dessus de $T_f$ |
|---|---|---:|---:|
| Puissance initiale | Forcé, $h=25\,\mathrm{W\,m^{-2}\,K^{-1}}$ | $49\,\mathrm K$ | $181\,\mathrm K$ |
| Puissance initiale | Naturel, $h=9\,\mathrm{W\,m^{-2}\,K^{-1}}$ | $137\,\mathrm K$ | $269\,\mathrm K$ |
| Puissance divisée par trois | Naturel | $45{,}5\,\mathrm K$ | $89{,}5\,\mathrm K$ |

**Première décennie.** Pour une ambiance ordinaire, la température maximale du verre reste inférieure à $510\,^\circ\mathrm C$ en puits ventilé. En fait, la condition sur le cœur y impose seulement $T_f\lesssim329\,^\circ\mathrm C$ ; la paroi y serait même sous $90\,^\circ\mathrm C$ pour $T_f<41\,^\circ\mathrm C$ environ. Mais il faut refaire le calcul si l'on coupe la ventilation. En convection naturelle, le respect des $90\,^\circ\mathrm C$ demanderait $T_f<-46{,}5\,^\circ\mathrm C$ environ : **le stockage profond non ventilé n'est pas adapté initialement dans des conditions ambiantes usuelles**.

**À plus long terme.** Après la baisse d'activité indiquée à 50 ans, la condition en paroi devient $T_f<90-45{,}5=44{,}5\,^\circ\mathrm C$ environ. Le cœur se trouve alors sous $134\,^\circ\mathrm C$ environ, donc largement sous la limite du verre. **Le stockage sans ventilation devient possible sous cette condition de température extérieure**, dans le modèle. Aucune température de l'air n'étant spécifiée, les écarts et les seuils sur $T_f$ sont les résultats numériques indépendants d'une hypothèse ambiante.

### II.C — Fonte du verre

### II.C.1) Verre R7T7

Le problème n'est plus celui de la température du fût solide. Dans le bain en fusion, il faut contrôler la répartition du cérium entre deux degrés d'oxydation tout en évitant un dégagement gazeux.

### II.C.2) Mesure de l’activité du dioxygène dans un bain de verre

Un capteur compare les potentiels d'un même couple redox dans deux conditions d'activité du dioxygène. La membrane de référence permet aux ions oxyde d'intervenir avec la même activité que dans le bain.

### II.C.3) Questions

### Q39
> [!INDICATION]
> Équilibrer l'oxygène, puis la charge. Le milieu contient des ions oxyde et non des ions hydroxyde.

#### Solution

Une molécule de dioxygène contient deux atomes d'oxygène au degré d'oxydation zéro. Chaque atome devient un ion oxyde de charge $-2$, donc reçoit deux électrons. La demi-équation dans le sens de la réduction est

$$\boxed{\mathrm O_2+4e^-\rightleftharpoons 2\,\mathrm O^{2-}}.$$

Le nombre d'électrons pour **une molécule** de dioxygène fixe le dénominateur du coefficient de Nernst en Q40.

### Q40
> [!INDICATION]
> Écrire deux fois la même loi de Nernst. Identifier l'activité qui est commune et celle qui change, puis choisir le sens de la tension mesurée.

#### Solution

Pour le couple de Q39, notons $a_O$ l'activité de l'ion oxyde. Le potentiel de réduction s'écrit

$$E=E_O^\circ+\frac{RT}{4F}\ln\frac{a(\mathrm O_2)}{a_O^2}.$$

Le carré au dénominateur vient du coefficient stœchiométrique de l'ion oxyde. L'électrode de référence voit le dioxygène de l'atmosphère à la pression partielle $P_{\mathrm O_2\,ref}$ ; l'électrode de travail voit le dioxygène du bain à la fugacité $f_{\mathrm O_2}$. À même température :

$$
\begin{aligned}
E_{\rm ref}&=E_O^\circ+\frac{RT}{4F}\ln\frac{P_{\mathrm O_2\,ref}/P^\circ}{a_O^2},\\
E_{\rm trav}&=E_O^\circ+\frac{RT}{4F}\ln\frac{f_{\mathrm O_2}/P^\circ}{a_O^2}.
\end{aligned}
$$

La membrane assure l'identité du terme en $a_O$. En soustrayant les potentiels dans le sens travail moins référence, il reste

$$\boxed{\Delta E=\frac{RT}{4F}\ln\frac{f_{\mathrm O_2}}{P_{\mathrm O_2\,ref}}}.$$

Un contrôle du signe : si les deux activités de dioxygène sont égales, la tension est nulle ; si le bain est plus oxydant que la référence, elle est positive.

### Q41
> [!INDICATION]
> À l'équilibre dans le bain, il n'y a qu'un potentiel redox. Écrire celui du cérium, puis examiner la condition définissant la fugacité seuil.

#### Solution

Pour $\mathrm{Ce}^{4+}+e^-\rightleftharpoons\mathrm{Ce}^{3+}$, posons $a_4=a(\mathrm{Ce}^{4+})$ et $a_3=a(\mathrm{Ce}^{3+})$. Le potentiel de Nernst est

$$E_C=E_C^\circ+\frac{RT}{F}\ln\frac{a_4}{a_3}.$$

Au seuil, on identifie l'égalité des quantités à $a_4=a_3$ dans le modèle de l'exercice. Alors $E_C=E_C^\circ$. Il faut l'égaler au potentiel du dioxygène **dans le bain**, et non à celui de la référence. Avec $f_{\mathrm O_2}=f_{\mathrm O_2}^{*}$ :

$$E_C^\circ-E_O^\circ=\frac{RT}{4F}\ln\frac{f_{\mathrm O_2}^{*}/P^\circ}{a_O^2}.$$

L'isolement de la fugacité, puis la conversion de $\ln$ en logarithme décimal donnent

$$\boxed{\log_{10}\frac{f_{\mathrm O_2}^{*}}{P^\circ}=
\frac{4F}{RT\ln 10}(E_C^\circ-E_O^\circ)+2\log_{10}a_O}.$$

> [!METHODE]
> Une écriture abrégée telle que « $\log f$ » prend pour argument la valeur rapportée à une pression de référence. Autre hypothèse à distinguer : si les deux ions du cérium avaient des coefficients d'activité différents non incorporés au modèle, l'égalité des quantités ne suffirait pas à annuler le logarithme de leur rapport d'activités.

### Q42
> [!INDICATION]
> Comparer un état quelconque au seuil à la même température et à la même activité en ions oxyde. La soustraction évite de recalculer les potentiels standard.

#### Solution

Au seuil, le potentiel vaut $E_C^\circ$. Si seulement la fugacité d'oxygène change dans l'expression de Nernst de l'oxygène, la différence de potentiel par rapport au seuil est $(RT/4F)\ln(f_{\mathrm O_2}/f_{\mathrm O_2}^{*})$. Pour le cérium, la même différence est $(RT/F)\ln(a_4/a_3)$.

Après simplification et inversion du rapport pour répondre dans le sens **réduit sur oxydé**, on trouve

$$\boxed{\log_{10}\frac{a_3}{a_4}=\frac14\log_{10}\frac{f_{\mathrm O_2}^{*}}{f_{\mathrm O_2}}}.$$

Ainsi $f_{\mathrm O_2}>f_{\mathrm O_2}^{*}$ donne un logarithme négatif, donc $a_3<a_4$. **Un bain plus riche en dioxygène favorise Ce(IV)**, ce qui fournit aussi un contrôle chimique du signe.

### Q43
> [!INDICATION]
> Pour chacun des deux premiers réglages, déterminer si l'on agit sur la fugacité réelle ou sur la valeur du seuil. Pour le troisième, raisonner en transfert d'électrons.

#### Solution

On veut augmenter $a_3/a_4$. Les expressions précédentes montrent que ce rapport augmente avec $f_{\mathrm O_2}^{*}/f_{\mathrm O_2}$.

1. **Atmosphère : abaisser la pression partielle de dioxygène.** L'énoncé indique que la fugacité dans le bain varie dans le même sens que cette pression. On agit donc à la baisse sur le dénominateur du rapport de fugacités.
2. **Basicité : augmenter l'activité des ions oxyde.** D'après Q41, à température donnée, $f_{\mathrm O_2}^{*}$ est proportionnelle à $a_O^2$. À fugacité réelle fixée, on augmente ainsi le numérateur. On peut le vérifier sur la réaction donnée : l'ion oxyde est du côté des réactifs de la réduction de Ce(IV).
3. **Ajout : choisir une matière réductrice.** Elle peut céder les électrons nécessaires à la transformation de Ce(IV) en Ce(III). Un apport oxydant déplacerait au contraire la répartition vers Ce(IV).

### Q44
> [!INDICATION]
> Équilibrer la consommation du dioxygène par Fe(II) avec la demi-équation de Q39. Quel seuil de pression faut-il ensuite regarder sur la figure ?

#### Solution

Lorsque deux ions Ce(IV) sont réduits en Ce(III) suivant la réaction du sujet, un demi-équivalent de dioxygène est libéré. Le fer(II) de la fritte peut s'oxyder en fer(III). En combinant cette oxydation à la réduction du dioxygène, on obtient

$$4\,\mathrm{Fe}^{2+}+\mathrm O_2\longrightarrow 4\,\mathrm{Fe}^{3+}+2\,\mathrm O^{2-}.$$

Si l'on additionne les transformations en éliminant oxygène et ions oxyde, le bilan par ion cérium est simplement

$$\mathrm{Ce}^{4+}+\mathrm{Fe}^{2+}\longrightarrow\mathrm{Ce}^{3+}+\mathrm{Fe}^{3+}.$$

La figure 16 compare la fugacité dans la fonte en fonction de la température à un repère d'environ **$1\,\mathrm{atm}$**. Sans fritte réductrice, une fugacité assez élevée pour dépasser ce repère correspond au domaine de formation de bulles. Avec la fritte à redox contrôlé, le dioxygène est consommé : **la fugacité reste plus faible et le bullage est évité dans les conditions représentées**. La comparaison est qualitative ; elle ne nécessite pas d'attribuer une température précise à l'apparition de la première bulle.

## Bilan

Trois raisonnements sont transposables à d'autres sujets :

- **Choisir la grandeur à comparer.** En imagerie, comparer le pas image au pas du CCD, non le pas objet ; pour une traversée de barrière, comparer des flux, non de simples amplitudes.
- **Utiliser chaque condition à l'endroit où elle s'applique.** À un dioptre, raccorder les champs sur toute la surface puis choisir la branche qui reste physique à l'infini. Dans un cylindre chauffant, fixer le flux par la régularité sur l'axe et la température par l'échange à la paroi.
- **Soustraire deux états bien définis.** Les écarts de température suffisent à tester les conditions de stockage sans inventer de température ambiante. La différence des potentiels de Nernst, entre deux électrodes ou par rapport à un seuil, élimine les termes communs et fait apparaître le rapport mesurable.
