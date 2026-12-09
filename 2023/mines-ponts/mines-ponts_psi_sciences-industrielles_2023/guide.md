# Mines-Ponts PSI — Sciences industrielles 2023 · Corrigé guidé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

**Rédaction** · GPT-6.2 Astra Max · vitesse non renseignée

## Présentation du sujet

Comment rendre un pendule à la fois très sensible aux secousses martiennes et assez bien amorti pour que sa propre oscillation ne masque pas le signal ? Le sujet distingue le réglage de l’instrument **au repos**, sa réponse **mécanique libre de toute commande**, puis sa réponse **avec contre-réaction**. La sortie utile, dans cette dernière étude, est une tension et non un angle.

| Questions | Étude menée | Outils à mobiliser |
|---|---|---|
| Q1 à Q11 | Reproduire l’équilibre martien sur Terre ; régler le centre d’inertie | Moment sur un axe, liaisons en parallèle et en série, relation de Willis, résolution et jeu |
| Q12 à Q22 | Relier la raideur à la sensibilité du pendule | Inertie, moment dynamique en un point mobile, linéarisation, second ordre, Bode |
| Q23 à Q30 | Régler successivement les chaînes HF et BF | Schémas-blocs avec perturbation, pôles, bande passante, intégrateur, valeur finale |

**Gestion des 4 h, sans calculatrice.** Un partage possible est de consacrer 10 min au repérage, 65 min au réglage et à la cinématique, 85 min à la mécanique, 70 min à la régulation et 10 min à la relecture. Q8–Q10 et Q19–Q20 sont courtes : elles peuvent être traitées même si un schéma de liaison ou un calcul de dynamique a posé problème. Les deux points les plus délicats sont le mouvement de $O_1$ en Q13–Q14 et l’entrée de perturbation en Q23–Q29.

Les annexes et le Cahier Réponses ne figurent pas dans l’extraction. Les solutions distinguent ce que fixent les équations de ce qui doit être lu sur une figure. Pour travailler en autonomie, essayer d’abord chaque question avec la première indication seulement.

## 2 — Réglage de la position d’équilibre du pendule

**2.1 — Compensation de la gravité terrestre**

Le contrepoids ne cherche pas à reproduire sur Terre la force de pesanteur martienne. Pour un pendule en pivot, la quantité pertinente est le **moment de cette force sur l’axe du pivot**.

### Q1
> [!INDICATION]
> Choisir le système isolé de sorte que les efforts de fixation du contrepoids soient intérieurs. Quel choix de point et de direction élimine la réaction inconnue du guidage ?

> [!INDICATION]
> Écrire séparément le moment du poids d’une masse placée à une cote algébrique sur $\vec y_2$ et le moment de rappel au repos.

#### Solution

On isole l’ensemble $S=\{2+3\}$. Les efforts entre le pendule et son contrepoids sont intérieurs. Il reste les deux actions de pesanteur, l’action de guidage du bâti et le rappel élastique précontraint du système ressort/articulation. La vitesse angulaire est nulle, donc le frottement visqueux ne fournit pas de couple.

Dans le référentiel terrestre supposé galiléen pendant le réglage, on applique le théorème du moment statique **en $O_1$, en projection sur $\vec z_1$**. La partie pivot parfait de l’action de liaison ne transmet aucun moment sur cet axe. Pour une masse $m$ à la cote $s$ sur $\vec y_2$, le moment de son poids sur l’axe vaut :

$$(s\vec y_2\wedge(-mg_T\vec y_1))\cdot\vec z_1=s mg_T\sin\alpha.$$

En notant $s_3=\overrightarrow{O_1G_3}\cdot\vec y_2$, les deux cotes à utiliser sont $a$ et $s_3$. L’équilibre sur Terre s’écrit :

$$\boxed{(aM_2+s_3m_3)g_T\sin\alpha_{\rm eq}+C_0-k(\alpha_{\rm eq}-\alpha_0)=0.}$$

Le contrepoids doit agir du côté $s_3<0$ pour diminuer le moment de pesanteur. Avec $b$ distance positive de ce côté, le coefficient de $g_T\sin\alpha_{\rm eq}$ est $aM_2-bm_3$.

### Q2
> [!INDICATION]
> Écrire l’équilibre martien au même angle, sans le contrepoids. Quels termes sont strictement identiques dans les deux équilibres ?

#### Solution

La différence de moment à compenser vient uniquement de la pesanteur : le ressort se trouve à la même déformation. Sur Mars, le moment du poids est $aM_2g_M\sin\alpha_{\rm eq}$. Sur Terre, il faut obtenir exactement cette valeur avec les deux poids. Pour l’angle de service non nul, le facteur sinus se simplifie :

$$\begin{aligned}
g_T(aM_2+s_3m_3)&=g_MaM_2,\\
s_3m_3&=aM_2\left(\frac{g_M}{g_T}-1\right).
\end{aligned}$$

Si $b$ est la distance positive sur $-\vec y_2$, la réponse demandée est :

$$\boxed{bm_3=aM_2\left(1-\frac{g_M}{g_T}\right).}$$

Si l’on utilise $b$ comme cote signée sur $+\vec y_2$, c’est au contraire l’expression de $s_3m_3$ qu’il faut reporter. Cette formulation ne dépend pas d’une convention de signe illisible dans l’annexe 2.

> [!METHODE]
> Un bon contrôle est de faire tendre $g_T$ vers $g_M$ : le moment correcteur doit tendre vers zéro. Égaler les moments des poids ne signifie pas égaler les moments d’inertie ; le contrepoids influencera la dynamique de l’essai terrestre.

**2.2 — Conception d’un mécanisme de translation du centre d’inertie du pendule**

Pour les tiges, les liaisons sont **en parallèle** : un mouvement possible doit convenir à toutes. Pour le joint d’Oldham, elles sont **en série** : les mouvements relatifs se composent.

### Q3
> [!INDICATION]
> Dans le graphe, créer un sommet par classe d’équivalence cinématique, et non par portée. Compter ensuite combien d’arêtes peuvent être retirées pour obtenir un arbre.

#### Solution

Les tiges et leur support mobile forment la classe (4) ; le corps du pendule est la classe (2). Les quatre portées constituent quatre arêtes entre ces **deux mêmes sommets**. Les deux portées d’une tige ont pour axe $(M,\vec y_2)$, celles de l’autre ont pour axe $(N,\vec y_2)$.

Pour compléter les noms sur le dessin, une douille modélisée par un guidage cylindrique long est un **pivot glissant** de l’axe correspondant. Dans ce modèle, il y en a deux de chaque axe. Si le symbole est celui d’une **linéaire annulaire**, il faut indiquer le centre de la portée courte concernée et la direction de la tige. Deux portées courtes sur une même tige n’ont pas le même centre. L’extraction a conservé les noms $M,N$ mais pas les symboles permettant de départager ces modèles.

Une seule arête suffit à relier les deux classes. Chacune des trois arêtes supplémentaires ferme une boucle indépendante :

$$\boxed{\gamma=L-S+1=4-2+1=3.}$$

### Q4
> [!INDICATION]
> Comparer le nombre de contraintes élémentaires des quatre liaisons au nombre de contraintes indépendantes de la liaison équivalente. Y a-t-il une pièce qui puisse bouger sans déplacer le chariot ?

#### Solution

Il n’y a que deux classes. Une fois fixée la position selon $\vec y_2$ du chariot (4), il ne reste aucun mouvement : **$m_u=1$ et $m_i=0$**. Sur les six composantes possibles du mouvement relatif, la glissière équivalente en interdit cinq.

Une liaison à $f_i$ degrés de liberté apporte $6-f_i$ contraintes élémentaires. Celles qui s’ajoutent aux cinq contraintes indépendantes sont redondantes :

$$h=\sum_i(6-f_i)-5.$$

- Si les quatre liaisons sont des pivots glissants, elles apportent chacune quatre contraintes : **$h=16-5=11$**.
- Si les quatre liaisons sont des linéaires annulaires, elles en apportent chacune deux : **$h=8-5=3$**.
- Dans une modélisation mixte avec $r$ pivots glissants et $4-r$ linéaires annulaires, on obtient $h=3+2r$.

Le choix numérique requiert les symboles de la figure 5. L’intérêt physique du montage à plusieurs appuis est de mieux répartir les charges et de limiter les déformations du guidage sous vibrations ou chocs, notamment au lancement. Le maintien en position de l’organe de réglage en bénéficie. En revanche, un défaut de coaxialité des deux portées d’une tige ou de parallélisme des tiges peut faire coincer la translation.

> [!PIEGE]
> Remplacer les quatre liaisons par la glissière équivalente **avant** de compter les contraintes efface précisément les redondances que l’on cherche.

### Q5
> [!INDICATION]
> Examiner le déplacement d’un tenon dans sa propre rainure, les faces en contact restant jointives. Faire ensuite le même examen sur l’autre face de la noix.

#### Solution

Les faces planes en contact bloquent la rotation et le déplacement transversal du tenon ; la face d’appui maintenue en contact empêche le déplacement normal au plateau. Seule la translation dans la longueur de la rainure subsiste. Il s’agit donc d’une **glissière (5)/(N)** et d’une **glissière (N)/(v)**.

Sur la perspective :

1. entre le plateau de (5) et la noix (N), tracer le symbole de glissière parallèlement à la rainure du plateau d’entrée ;
2. entre la noix (N) et le plateau de (v), tracer le second symbole parallèlement à la rainure du plateau de sortie.

Les directions ainsi tracées sont $\vec x_5$ et $\vec z_5$, **perpendiculaires entre elles et à l’axe des arbres**. Cette description repère chaque liaison par sa surface réelle ; les traits de la vue éclatée nécessaires pour attribuer nommément $\vec x_5$ à l’une des deux faces ne sont pas présents dans le texte.

### Q6
> [!INDICATION]
> Composer les deux mouvements permis par les rainures. Tester chaque défaut en se demandant s’il exige aussi un changement d’orientation ou de distance axiale entre les plateaux.

#### Solution

Les deux glissements indépendants engendrent un déplacement relatif de la forme $\lambda\vec x_5+\eta\vec z_5$. Aucun d’eux ne change l’orientation relative des plateaux. Ainsi, un défaut de **coaxialité par décalage latéral** est acceptable tant que les axes restent parallèles et que le joint dispose de suffisamment de course.

| Mouvement nécessaire pour corriger le défaut | Réponse |
|---|---|
| Translation suivant $\vec x_5$ | **OUI** |
| Translation suivant $\vec z_5$ | **OUI** |
| Translation suivant $\vec y_5$, axe des arbres | **NON** |
| Basculement autour de $\vec x_5$ | **NON** |
| Basculement autour de $\vec z_5$ | **NON** |

Pour un croquis combinant plusieurs défauts, la réponse n’est OUI que si le déplacement relatif est **entièrement transversal**. On ne peut pas numéroter ces réponses dans l’ordre du tableau absent.

> [!PIEGE]
> L’Oldham transmet la rotation autour de l’axe moteur ; cela ne veut pas dire qu’il admet un angle de rotation relative libre entre l’entrée et la sortie. Il ne faut pas non plus le confondre avec un joint de Cardan.

**2.3 — Validation de la précision du positionnement du centre d’inertie du pendule**

On passe d’un pas **angulaire** du moteur à un déplacement **linéaire** de la vis. La première conclusion porte sur un mécanisme idéal ; le chronogramme sert ensuite à la confronter à un changement de sens réel.

### Q7
> [!INDICATION]
> La relation entre les engrenages est celle d’un train à axes fixes si l’on observe le train depuis le porte-satellites.

> [!INDICATION]
> Distinguer le signe de l’engrènement extérieur soleil–satellite de celui de l’engrènement intérieur satellite–couronne. Éliminer ensuite la vitesse propre du satellite.

#### Solution

La couronne (4) peut se translater par rapport à (2) mais ne tourne pas par rapport à lui : $\omega_{4/2}=0$. Dans le porte-satellites (5), notons $\omega_{i/5}=\omega_{i/2}-\omega_{5/2}$. Les conditions d’engrènement donnent :

$$\begin{aligned}
Z_7\omega_{7/5}&=-Z_6\omega_{6/5},\\
Z_4\omega_{4/5}&=Z_6\omega_{6/5}.
\end{aligned}$$

Il en résulte $Z_7\omega_{7/5}=-Z_4\omega_{4/5}$. En revenant aux vitesses par rapport à (2) et en utilisant l’absence de rotation de la couronne :

$$(Z_7+Z_4)\omega_{5/2}=Z_7\omega_{7/2}.$$

Avec les dentures de la figure 9 :

$$\boxed{k=\frac{\omega_{5/2}}{\omega_{7/2}}=\frac{Z_7}{Z_7+Z_4}=\frac14.}$$

La sortie tourne dans le même sens que l’entrée, quatre fois moins vite.

### Q8
> [!INDICATION]
> Suivre un tour moteur jusqu’à la sortie du quatrième étage : la sortie d’un étage est l’entrée du suivant.

#### Solution

En multipliant les quatre rapports sortie/entrée, les vitesses intermédiaires se simplifient. Le même facteur $k$ intervient quatre fois :

$$\boxed{k_g=k^4=\left(\frac14\right)^4=\frac1{256}.}$$

Le rapport est inférieur à 1, ce qui convient à un réducteur avec la convention sortie sur entrée adoptée dans l’énoncé.

### Q9
> [!INDICATION]
> Faire le calcul en tours : partir d’un seul pas du moteur, puis utiliser la définition du pas de vis en millimètres par tour de vis.

#### Solution

Un tour moteur exige $N_m$ pas. Un seul pas donne donc $1/N_m$ tour moteur, puis $k_g/N_m$ tour de l’arbre (5). Il n’y a pas de facteur de transmission supplémentaire à introduire pour l’Oldham. Le déplacement commandé vaut :

$$\begin{aligned}
d_v&=p_v\frac{k_g}{N_m},\\
d_v&=\frac{0{,}35}{256\times20}\ \mathrm{mm},\\
d_v&\simeq 6{,}8\times10^{-2}\ \mathrm{\mu m}.
\end{aligned}$$

**L’incrément nominal est d’environ 68 nm**, donc très inférieur à la tolérance de $\pm3\ \mathrm{\mu m}$. Même l’arrondi à un nombre entier de pas, en visant le pas le plus proche, n’introduirait idéalement qu’un demi-incrément d’erreur au maximum.

> [!PIEGE]
> Une résolution fine n’est pas une preuve de précision réelle. Elle dit que la consigne peut être discrétisée assez finement, non que chaque pas produit immédiatement le déplacement prévu.

### Q10
> [!INDICATION]
> Chercher un phénomène qui dépend du **sens d’approche** d’une position, et pas seulement du rapport de réduction.

#### Solution

Un **jeu entre les flancs de dents** ou entre la vis et l’écrou explique la non-linéarité. En marche dans un sens, un flanc est chargé. À l’inversion, le moteur parcourt le jeu avant de charger le flanc opposé : pendant cette phase, il peut y avoir des pas moteur avec peu ou pas de déplacement de la vis. Une fois le jeu repris, on retrouve la pente nominale.

Inutile de faire appel à un jeu du joint d’Oldham, que l’étude a précisément modélisé sans jeu.

### Q11
> [!INDICATION]
> Prendre pour origine la position au retournement. À partir du second graphe, prédire ce que devrait indiquer le capteur si la transmission était sans jeu.

#### Solution

Notons $n_r$ le compteur de pas et $x_r$ la position au retournement. Pour un comptage signé, le déplacement idéal ultérieur se déduit de :

$$x_{\rm id}(t)=x_r+d_v\big(n(t)-n_r\big).$$

L’erreur d’inversion est l’écart maximal entre cette référence et la mesure pendant la reprise. Si la vis reste immobile durant $|\Delta n|$ pas puis suit de nouveau la pente prévue, cet écart vaut **$d_v|\Delta n|$**. Il est également lisible verticalement, en micromètres, si l’on prolonge la loi idéale sur le graphe des positions.

Le seuil de décision, rapporté à la vis comme en Q9, est :

$$|\Delta n|\leq\frac{3\ \mathrm{\mu m}}{d_v}\simeq 43{,}9\ \text{pas}.$$

Ce nombre est le **jeu maximal admissible exprimé en pas**, pas le jeu mesuré. Les courbes et leurs échelles ne figurent pas dans l’extraction de la figure 10. On ne peut donc ni chiffrer l’erreur réelle ni confirmer ou infirmer expérimentalement l’exigence 1.1.

## 3 — Caractérisation dynamique de l’ensemble mobile

**3.1 — Modélisation dynamique de l’ensemble mobile en réponse à un séisme**

Le bâti ne tourne pas dans $R_0$, mais il est accéléré par le sol. Le pendule est donc à étudier en **rotation autour d’un point en translation**, et non en rotation autour d’un point fixe du référentiel galiléen.

### Q12
> [!INDICATION]
> Repérer les produits d’inertie négligeables. Quelle réflexion change le signe des intégrandes de ces produits sans changer la répartition des masses ?

#### Solution

Les termes en $xz$ et en $yz$ sont de l’ordre de $10^{-7}$ et $10^{-8}\ \mathrm{kg\,m^2}$, alors que les termes diagonaux sont de l’ordre de $10^{-4}\ \mathrm{kg\,m^2}$. Le terme en $xy$, de valeur absolue $0{,}94\times10^{-4}\ \mathrm{kg\,m^2}$, n’est pas négligeable.

Une réflexion $z\mapsto-z$ change le signe de $xz$ et $yz$, mais pas celui de $xy$. Avec une symétrie par rapport au **plan $(O_1,\vec x_2,\vec y_2)$**, les contributions à $I_{xz}$ et $I_{yz}$ se compensent deux à deux. La matrice idéalisée est :

$$\overline I_{O_1,S}=
\begin{pmatrix}
I_{xx}&-I_{xy}&0\\
-I_{xy}&I_{yy}&0\\
0&0&I_{zz}
\end{pmatrix}_{(\vec x_2,\vec y_2,\vec z_1)}.$$

Les valeurs CAO rendent l’hypothèse cohérente sans prouver une symétrie exacte. Seul $\vec z_1$ est identifié ici comme direction principale ; rien n’oblige à annuler le terme $I_{xy}$.

### Q13
> [!INDICATION]
> Dans l’intégrale définissant le moment cinétique en $O_1$, écrire la vitesse de chaque point comme la somme de la vitesse de $O_1$ et de la vitesse due à la rotation.

#### Solution

Soit $P$ un point matériel de $S=\{2+3\}$. Comme $O_1$ appartient à l’axe du pivot, la vitesse du point du solide en $O_1$ est celle imposée par le bâti. Notons-la $\vec V_O$. Le champ des vitesses s’écrit :

$$\vec V_{P/0}=\vec V_O+\dot\alpha\vec z_1\wedge\overrightarrow{O_1P}.$$

Dans l’intégrale de $\overrightarrow{O_1P}\wedge\vec V_{P/0}$, le premier terme fait intervenir le premier moment de masse $M\overrightarrow{O_1G}$, le second l’inertie en $O_1$. D’où :

$$\vec\sigma_{O_1,S/R_0}=M\overrightarrow{O_1G}\wedge\vec V_O+\overline I_{O_1,S}\dot\alpha\vec z_1.$$

Prenons $\overrightarrow{O_1G}=d\vec y_2$ et notons $X,Y$ les coordonnées de $O_1$ dans les directions fixes $\vec x_1,\vec y_1$. La vitesse $\vec V_O$ a pour composante suivant $\vec x_2$ le scalaire $\dot X\cos\alpha+\dot Y\sin\alpha$. Puisque $\vec y_2\wedge\vec x_2=-\vec z_1$ et que la dernière colonne de la matrice de Q12 est simplifiée :

$$\boxed{\vec\sigma_{O_1,S/R_0}=\left[I_{zz}\dot\alpha-dM(\dot X\cos\alpha+\dot Y\sin\alpha)\right]\vec z_1.}$$

> [!PIEGE]
> $O_1$ est fixe dans le bâti (1), pas dans $R_0$. Écrire uniquement $I_{zz}\dot\alpha\vec z_1$ donnerait le moment cinétique associé à la rotation relative et ferait perdre la contribution du séisme.

### Q14
> [!INDICATION]
> Si l’on dérive le moment cinétique de Q13, quel terme correctif faut-il ajouter lorsque le point de réduction est mobile ?

> [!INDICATION]
> Calculer aussi la vitesse de $G$. Les termes faisant intervenir la vitesse du bâti et la dérivée de la direction $\vec x_2$ doivent se compenser.

#### Solution

Pour le point mobile $O_1$, la relation entre moments dynamique et cinétique est :

$$\vec\delta_{O_1,S/R_0}=\left.\frac{\mathrm d\vec\sigma_{O_1,S/R_0}}{\mathrm dt}\right|_{R_0}+\vec V_O\wedge M\vec V_{G/0}.$$

D’après Q13, la composante cinétique est $I_{zz}\dot\alpha-dM\vec V_O\cdot\vec x_2$. Dans sa dérivée, on doit dériver aussi $\vec x_2$, dont la dérivée vaut $\dot\alpha\vec y_2$. On obtient :

$$\frac{\mathrm d}{\mathrm dt}\big(\vec\sigma_{O_1,S/R_0}\cdot\vec z_1\big)=I_{zz}\ddot\alpha-dM\vec a_{O_1/0}\cdot\vec x_2-dM\dot\alpha\vec V_O\cdot\vec y_2.$$

Or $\vec V_{G/0}=\vec V_O-d\dot\alpha\vec x_2$. La projection du terme correctif vaut donc $+dM\dot\alpha\vec V_O\cdot\vec y_2$. Il reste :

$$\boxed{\vec\delta_{O_1,S/R_0}\cdot\vec z_1=I_{zz}\ddot\alpha-dM\gamma_{x_2}.}$$

$$\boxed{\gamma_{x_2}=\ddot X\cos\alpha+\ddot Y\sin\alpha.}$$

C’est bien l’accélération du **sol** projetée sur la direction instantanée $\vec x_2$. Une accélération selon $\vec y_2$, parallèle à $\overrightarrow{O_1G}$, ne contribue pas au moment sur l’axe.

### Q15
> [!INDICATION]
> Reprendre le système et le choix d’axe de la statique, mais choisir cette fois le référentiel en fonction de l’accélération du support.

#### Solution

On isole l’ensemble mobile $S$ et on écrit dans **$R_0$ galiléen** le théorème du moment dynamique en $O_1$, projeté sur $\vec z_1$. Le moment extérieur projeté comprend :

- le moment des poids sur Terre, équivalent, par Q2, à $aM_2g_M\sin\alpha$ ;
- le moment élastique précontraint $C_0-k(\alpha-\alpha_0)$ ;
- le couple de frottement visqueux $-\mu\dot\alpha$.

La réaction de guidage idéale n’intervient pas dans cette projection. En égalant la somme à la composante dynamique calculée en Q14, on retrouve :

$$I_{zz}\ddot\alpha+\mu\dot\alpha+k(\alpha-\alpha_0)=aM_2g_M\sin\alpha+dM\gamma_{x_2}+C_0.$$

La fonction $\alpha\mapsto\sin\alpha$ n’est pas linéaire. Il n’est donc pas nécessaire d’examiner une éventuelle dépendance de $\gamma_{x_2}$ en $\alpha$ pour conclure à la **non-linéarité**.

### Q16
> [!INDICATION]
> Développer la fonction sinus au point de fonctionnement, pas au point zéro. Identifier ensuite les termes déjà liés par l’équation de statique.

#### Solution

On pose $\alpha=\alpha_0+\Delta\alpha$. Le déplacement d’équilibre $\alpha_0$ est constant, et c’est $\Delta\alpha$ qui est petit en radians. Au premier ordre :

$$\sin(\alpha_0+\Delta\alpha)=\sin\alpha_0+\cos\alpha_0\,\Delta\alpha+O((\Delta\alpha)^2).$$

Dans l’équation dynamique, $C_0+aM_2g_M\sin\alpha_0$ s’annule en vertu de l’équilibre avec $\alpha_{\rm eq}=\alpha_0$. Les dérivées ne portent que sur la variation. En conservant l’entrée d’accélération projetée du sujet :

$$\boxed{I_{zz}\Delta\ddot\alpha+\mu\Delta\dot\alpha+k\Delta\alpha=aM_2g_M\cos\alpha_0\,\Delta\alpha+dM\gamma_{x_2}.}$$

Si l’on repart des composantes de l’accélération du sol, elles sont elles-mêmes des perturbations autour du repos : le produit d’une de ces composantes par $\Delta\alpha$ est du second ordre.

> [!METHODE]
> Dans une linéarisation autour d’un équilibre, les termes d’ordre zéro doivent redonner l’équation d’équilibre. Leur non-annulation signale souvent un signe de précontrainte erroné ou un développement autour du mauvais angle.

### Q17
> [!INDICATION]
> Regrouper à gauche tous les termes proportionnels à la variation angulaire. Avant de normaliser le dénominateur, examiner le signe du coefficient constant.

#### Solution

Introduisons la raideur effective $K_e=k-aM_2g_M\cos\alpha_0$. À conditions initiales nulles, l’équation en transformées de Laplace est :

$$(I_{zz}p^2+\mu p+K_e)\alpha(p)=dM\gamma_{x_2}(p).$$

La mise sous forme canonique s’effectue en divisant par $K_e$ :

$$\boxed{\frac{\alpha(p)}{\gamma_{x_2}(p)}=\frac{dM/K_e}{1+(\mu/K_e)p+(I_{zz}/K_e)p^2}.}$$

Avec $I_{zz}>0$ et $\mu>0$, le second ordre est asymptotiquement stable si et seulement si $K_e>0$. En effet, pour $K_e<0$ les racines ont un produit négatif, et pour $K_e=0$ l’une est nulle. Du côté $K_e>0$, le produit est positif et la somme négative pour des racines réelles, ou bien la paire complexe a une partie réelle négative.

**Il faut donc $k>aM_2g_M\cos\alpha_0$.** Le ressort apporte non seulement un couple au repos, mais une pente de rappel capable de l’emporter sur la pente déstabilisante du couple de pesanteur.

### Q18
> [!INDICATION]
> Comparer les coefficients à ceux d’un second ordre de dénominateur constant égal à 1. Le coefficient de $p^2$ fournit la pulsation propre avant que l’on cherche l’amortissement.

#### Solution

Le numérateur normalisé est le gain statique. Au dénominateur, $I_{zz}/K_e$ s’identifie à $1/\omega_0^2$, puis $\mu/K_e$ à $2\xi/\omega_0$. Les caractéristiques sont donc :

$$\begin{aligned}
A&=\frac{dM}{k-aM_2g_M\cos\alpha_0},\\
\omega_0&=\sqrt{\frac{k-aM_2g_M\cos\alpha_0}{I_{zz}}},\\
\xi&=\frac{\mu}{2\sqrt{I_{zz}(k-aM_2g_M\cos\alpha_0)}}.
\end{aligned}$$

$A$ transforme une accélération en angle, $\omega_0$ est une pulsation et $\xi$ est sans dimension. À premier moment de masse et inertie imposés, le produit $A\omega_0^2=dM/I_{zz}$ reste constant : diminuer la raideur effective augmente la sensibilité statique mais abaisse la pulsation propre.

**3.2 — Choix du couple ressort/articulation pour le système**

On revient maintenant au pendule **sans contrepoids sur Mars**. Le premier moment de masse intervenant dans le couple de pesanteur est désormais noté $dM$.

### Q19
> [!INDICATION]
> À l’angle de réglage, examiner séparément le terme de raideur et le moment de précontrainte. Lequel subsiste à déformation angulaire nulle par rapport à $\alpha_0$ ?

#### Solution

Puisque $\alpha_{\rm eq}=\alpha_0$, le terme $-k(\alpha_{\rm eq}-\alpha_0)$ disparaît, mais le ressort exerce toujours son couple de précontrainte. L’équation de statique martienne donne :

$$\begin{aligned}
C_0&=-dMg_M\sin\alpha_0,\\
C_0&=-4{,}4\times10^{-3}\times4\times\tfrac12\ \mathrm{N\,m},\\
C_0&=-8{,}8\times10^{-3}\ \mathrm{N\,m}.
\end{aligned}$$

**Le signe est négatif pour $C_0$** ; c’est sa valeur opposée, positive, qui sera utilisée sur la figure A.

### Q20
> [!INDICATION]
> Travailler d’abord sur la raideur **effective**. Une condition l’empêche d’être trop petite ou négative, l’autre l’empêche d’être trop grande.

#### Solution

Notons $k_g^\ast=dMg_M\cos\alpha_0$, contribution de la gravité à retrancher à la raideur. La stabilité impose $k-k_g^\ast>0$. L’exigence 2.1 impose $dM/(k-k_g^\ast)>A_{\min}$, avec $A_{\min}=2\ \mathrm{rad\,s^2\,m^{-1}}$.

Le dénominateur étant maintenant connu positif, la seconde inégalité donne $k-k_g^\ast<dM/A_{\min}$. On dispose ainsi d’une plage, et non d’une cible unique :

$$k_g^\ast<k<k_g^\ast+\frac{dM}{A_{\min}}.$$

Numériquement, $dM/A_{\min}$ vaut $2{,}2\times10^{-3}\ \mathrm{N\,m\,rad^{-1}}$. En ajoutant la contribution gravitaire tabulée :

$$\boxed{15<\frac{k}{\mathrm{mN\,m\,rad^{-1}}}<17{,}2.}$$

> [!PIEGE]
> Les deux bornes sont exclues pour des raisons différentes : en bas, il n’y a plus de raideur de rappel effective ; en haut, l’amplification est égale à 2 et non strictement supérieure à 2.

### Q21
> [!INDICATION]
> Transformer chacune des deux contraintes de Q20 en frontière sur le nuage de points. N’optimiser la précontrainte que parmi les points admissibles en raideur.

#### Solution

Sur l’axe portant $k$, placer $15$ puis $17{,}2\ \mathrm{mN\,m\,rad^{-1}}$ ; par ces deux graduations, tracer les droites à $k$ constant. Les couples stables et suffisamment sensibles se trouvent **entre** elles.

Sur l’axe portant $-C_0$, placer $8{,}8\ \mathrm{mN\,m}$ et tracer la droite à $-C_0$ constant. On entoure le point de la bande admissible qui atteint cette valeur ou s’en rapproche le plus. Il ne s’agit pas de choisir le ressort le plus raide, ni de choisir un point idéal en précontrainte mais du mauvais côté de la limite de stabilité.

**Le point à entourer ne peut pas être identifié** sans les positions des 16 couples de la figure A du Cahier Réponses.

### Q22
> [!INDICATION]
> Revenir à la formulation exacte de 2.2 : porte-t-elle sur le sommet d’une courbe de résonance ou sur le gain minimal d’un intervalle ?

#### Solution

Sur le diagramme en pulsation, délimiter l’intervalle par deux verticales à **$0{,}06$ et $3\ \mathrm{rad\,s^{-1}}$**. Tracer l’horizontale à **$10\ \mathrm{dB}$**. L’exigence est satisfaite si la courbe reste au-dessus ou sur cette horizontale pour **toute** la portion comprise entre les verticales.

En gain linéaire, le seuil numérique correspondant est $10^{10/20}=\sqrt{10}\simeq 3{,}16$, dans les unités de gain du sujet. On voit pourquoi le gain statique $A>2$ de Q20 ne tranche pas la question. À défaut du diagramme, il faudrait évaluer le module à partir des paramètres du couple choisi, notamment sa raideur effective $K_e$, l’inertie martienne $J$ et le frottement $\mu$ :

$$|H_m(j\omega)|=\frac{dM}{\sqrt{(K_e-J\omega^2)^2+\mu^2\omega^2}}.$$

**La validation quantitative de 2.2 n’est pas déterminable dans l’extrait.** Sur le plan de la mesure, même une réponse respectant le seuil inférieur peut exagérer fortement les fréquences proches de la résonance. Une grande oscillation de sortie ne signifie alors pas qu’il y a eu une secousse de même importance relative dans le sol. C’est la raison de rechercher ensuite un amortissement par contre-réaction.

## 4 — Performances de l’asservissement

La consigne est nulle et l’on observe l’effet d’une **perturbation d’accélération**. Il faut distinguer trois transferts : celui du couple vers la tension, celui en boucle ouverte et celui de l’accélération vers la tension en boucle fermée. Ils n’ont ni le même numérateur ni le même usage.

### Q23
> [!INDICATION]
> Écrire la relation entre tension et somme des couples au second sommateur. Exprimer ensuite le couple HF en fonction de la tension de sortie.

> [!INDICATION]
> Ne placer au numérateur du transfert de perturbation que les blocs effectivement parcourus depuis l’entrée d’accélération.

#### Solution

Dans la boucle négative, $\varepsilon=U_C-U=-U$. Le couple fourni par la bobine HF vaut donc :

$$C_{\rm HF}(p)=-\frac{K_1K_Hp}{1+\tau_Hp}U(p).$$

Le couple total appliqué au pendule est $dM\gamma_{x_2}+C_{\rm HF}$. Le pendule et le capteur donnent alors :

$$(K+Jp^2)U(p)=K_D\big[dM\gamma_{x_2}(p)+C_{\rm HF}(p)\big].$$

On reporte le couple HF, on regroupe les termes en $U$, puis on multiplie par $1+\tau_Hp$. Le transfert obtenu est :

$$H_\gamma(p)=\frac{dM K_D(1+\tau_Hp)}{(K+Jp^2)(1+\tau_Hp)+K_1K_HK_Dp}.$$

Le coefficient constant du dénominateur est $K$. Après normalisation, les cinq identifications sont :

$$\begin{aligned}
K_{\rm HF}&=\frac{dM K_D}{K},\\
a_1&=\tau_H,\\
b_1&=\tau_H+\frac{K_1K_HK_D}{K},\\
b_2&=\frac JK,\\
b_3&=\frac{J\tau_H}{K}.
\end{aligned}$$

> [!METHODE]
> Un contrôle simple consiste à poser $p=0$. La branche dérivée n’agit plus et il doit rester le gain statique du trajet accélération–pendule–capteur.

### Q24
> [!INDICATION]
> Séparer deux questions : la position des pôles par rapport à l’axe imaginaire et la forme du diagramme de gain. Pour l’intervalle continu de réglage, chercher si un pôle pourrait traverser cet axe entre deux lignes de la table.

#### Solution

Pour les trois réglages tabulés, tous les pôles ont une partie réelle strictement négative. Pour généraliser, le dénominateur non normalisé de Q23 s’écrit, en posant $c=K_1K_HK_D>0$ :

$$D(p)=(K+Jp^2)(1+\tau_Hp)+cp.$$

Un pôle en $p=j\omega$ exigerait que la partie réelle $K-J\omega^2$ soit nulle. La partie imaginaire deviendrait alors $c\omega$, qui ne peut s’annuler à cette pulsation puisque $K,J,c>0$. Il n’y a donc aucun pôle sur l’axe imaginaire, pour aucune valeur positive de $K_1$ de la gamme. Les coefficients varient continûment et le coefficient de plus haut degré ne s’annule pas : en partant d’une des lignes stables de la table, aucun pôle ne peut passer dans le demi-plan droit. **La stabilité vaut dans toute la gamme.**

Pour l’exigence 3.1, il faut ensuite comparer les performances :

- Avec $K_1=0{,}05\ \mathrm{s}$, l’amortissement de la paire de pôles vaut $0{,}38/\sqrt{0{,}38^2+2{,}33^2}\simeq 0{,}16$. Il est très inférieur à $1/\sqrt 2$ : cette paire produit un pic que les facteurs rapides, à des pulsations de l’ordre de $10^3\ \mathrm{rad\,s^{-1}}$, ne suppriment pas.
- Avec $K_1=0{,}5\ \mathrm{s}$, la réponse est sans pic ; les deux pôles utiles sont réels, et le plus lent correspond à une pulsation de $0{,}64\ \mathrm{rad\,s^{-1}}$.
- Avec $K_1=5\ \mathrm{s}$, la réponse est aussi sans pic, mais le pôle à $-0{,}069\ \mathrm{s^{-1}}$ rétrécit fortement la bande passante.

Dans les deux derniers cas, l’autre pôle utile est assez éloigné pour que la coupure à $-3\ \mathrm{dB}$ soit proche de la pulsation du pôle lent. **On choisit $K_1=0{,}5\ \mathrm{s}$ parmi les trois propositions.**

> [!PIEGE]
> Un pôle stable n’est pas synonyme d’absence de résonance. Inversement, une paire complexe n’implique pas toujours une résonance : c’est son faible amortissement qui est décisif ici.

### Q25
> [!INDICATION]
> Factoriser le dénominateur à partir des pôles, sans modifier le gain statique. Comparer le facteur le plus rapide au zéro du numérateur.

#### Solution

Un pôle réel $p_i<0$ donne le facteur normalisé $1-p/p_i$, de constante de temps $-1/p_i$. Pour $K_1=0{,}5\ \mathrm{s}$, la table fournit un pôle très rapide voisin de $-1000\ \mathrm{s^{-1}}$. Le numérateur contient le facteur $1+\tau_Hp$.

Même sans la donnée numérique de l’annexe 5, on peut comparer les échelles : d’après Q23, le rapport des coefficients de $p^2$ et de $p^3$ au dénominateur est $1/\tau_H$. Par factorisation, ce même rapport est l’opposé de la somme des trois pôles. La ligne retenue de la table donne donc un zéro de pulsation de l’ordre de $10^3\ \mathrm{rad\,s^{-1}}$, très proche de la pulsation du pôle rapide. Aux pulsations sismiques, le rapport de ces deux facteurs vaut pratiquement 1.

Il reste les deux facteurs associés aux pôles $-0{,}64$ et $-9{,}32\ \mathrm{s^{-1}}$ :

$$\boxed{H_\gamma(p)\simeq \frac{dM K_D}{K}\,\frac{1}{(1+\tau_2p)(1+\tau_3p)}.}$$

$$\begin{aligned}
\tau_2&\simeq \frac{1}{0{,}64}\ \mathrm{s}\simeq1{,}56\ \mathrm{s},\\
\tau_3&\simeq \frac{1}{9{,}32}\ \mathrm{s}\simeq0{,}107\ \mathrm{s}.
\end{aligned}$$

Le rapport est d’environ 15 : **le pôle associé à $\tau_2$ est le pôle lent**. La réduction est une approximation dans la bande d’étude et non une égalité exacte entre un pôle et un zéro.

### Q26
> [!INDICATION]
> Pour 3.2, chercher la valeur finale de la **tension d’écart** après un échelon de perturbation. Pour 3.3, examiner la forme du gain en dessous de la bande utile.

#### Solution

Appliquons un échelon d’accélération $\gamma_0/p$. Le système étant stable, le théorème de la valeur finale donne :

$$U(\infty)=\lim_{p\to0}pH_\gamma(p)\frac{\gamma_0}{p}=\frac{dM K_D}{K}\gamma_0.$$

Pour $\gamma_0\neq0$, cette tension et l’écart $\varepsilon(\infty)=-U(\infty)$ sont non nuls. **L’exigence 3.2 n’est pas satisfaite.** Physiquement, une fois tout mouvement arrêté, l’action dérivée s’annule ; elle ne peut fournir le couple constant qui équilibrerait la perturbation à déplacement nul.

Pour 3.3, le module de la fonction de Q25 vaut :

$$|H_\gamma(j\omega)|=\frac{dM K_D/K}{\sqrt{1+\tau_2^2\omega^2}\sqrt{1+\tau_3^2\omega^2}}.$$

Il décroît depuis la fréquence nulle. Ou bien il n’atteint pas $110\ \mathrm{dB}$ dans la bande recherchée, ou bien il atteint aussi ce seuil pour des pulsations inférieures à $0{,}06\ \mathrm{rad\,s^{-1}}$. **Le caractère limité en bande exigé par 3.3 est impossible avec la HF seule.**

### Q27
> [!INDICATION]
> Examiner le gain de boucle quand $p$ tend vers zéro. La perturbation entre-t-elle avant ou après le correcteur intégral ?

#### Solution

Notons $P(p)=K_D/[K(1+\tau_2p)(1+\tau_3p)]$ le transfert du couple ajouté au sommateur vers la tension, la boucle HF étant déjà prise en compte. Son gain statique est fini. Avec la chaîne BF, le gain de boucle $H_{\rm BO}$ comporte un intégrateur et devient infini lorsque $p$ tend vers zéro. Le transfert de perturbation est :

$$\frac{U(p)}{\gamma_{x_2}(p)}=\frac{dM P(p)}{1+H_{\rm BO}(p)}.$$

Son gain statique est donc nul. Pour une boucle fermée stable et un échelon d’accélération, **$U(\infty)=0$ et $\varepsilon(\infty)=0$ : 3.2 est satisfaite**.

L’intégrateur peut conserver une commande non nulle alors que l’erreur est revenue à zéro. En régime permanent, c’est cette commande qui permet à la bobine BF d’exercer le couple opposé à $dM\gamma_0$.

### Q28
> [!INDICATION]
> Pour calculer un transfert en boucle ouverte, annuler l’autre entrée. Repérer ensuite, parmi les pôles **finis non nuls**, celui qui correspond à la plus grande constante de temps.

#### Solution

On coupe le retour unitaire, on impose $\gamma_{x_2}=0$, et l’on suit la voie directe depuis $\varepsilon$. Le PI, la bobine BF et le bloc équivalent pendule-capteur sont en série :

$$H_{\rm BO}(p)=\frac{K_4(1+\tau_4p)}{p}\,\frac{K_B}{1+\tau_Bp}\,\frac{K_D}{K(1+\tau_2p)(1+\tau_3p)}.$$

Le PI possède un zéro en $-1/\tau_4$. Pour compenser un pôle $-1/\tau_i$, il faut poser $\tau_4=\tau_i$. Il n’est pas question d’éliminer l’intégration : elle est précisément ce qui a rendu possible la correction statique de Q27.

On doit comparer $\tau_B$, $\tau_2$ et $\tau_3$. Q25 écarte $\tau_3$ puisque $\tau_2>\tau_3$. Il reste :

$$\boxed{\tau_4=\max(\tau_2,\tau_B).}$$

Si la bobine BF a une constante de temps inférieure ou égale à celle du mode mécanique lent, **le choix est $\tau_4=\tau_2\simeq1{,}56\ \mathrm{s}$** et le facteur $1+\tau_2p$ disparaît de la boucle ouverte. Si $\tau_B>\tau_2$, c’est **$\tau_4=\tau_B$** qu’il faut retenir. La donnée de l’annexe 5 nécessaire pour confirmer le cas numérique n’est pas présente.

### Q29
> [!INDICATION]
> Préparer le gabarit à vérifier avant de comparer les courbes. L’exigence sur le maximum et celle sur la bande à fort gain correspondent à deux lectures différentes.

#### Solution

La figure C représente la tension par rapport à l’accélération perturbatrice, retour fermé. Pour toute valeur candidate de $K_4$, le transfert à tracer ou à lire est $dM P/(1+H_{\rm BO})$. En remplaçant les blocs, on peut aussi l’écrire :

$$\frac{U(p)}{\gamma_{x_2}(p)}=
\frac{dM K_D}{K}\,
\frac{p(1+\tau_Bp)}
{p(1+\tau_Bp)(1+\tau_2p)(1+\tau_3p)+(K_4K_BK_D/K)(1+\tau_4p)}.$$

Sur la figure C, la construction demandée est la suivante :

1. **Tracer le plafond à $120\ \mathrm{dB}$.** Comparer le maximum de chaque courbe à ce plafond sur tout le domaine. Atteindre le plafond ne respecte pas l’inégalité stricte de 3.4.
2. **Tracer le seuil à $110\ \mathrm{dB}$**, puis les verticales à $0{,}06$ et $3\ \mathrm{rad\,s^{-1}}$. Repérer les intersections de chaque courbe avec le seuil.
3. **Choisir le compromis.** La zone au-dessus ou sur le seuil doit couvrir la bande demandée sans s’étendre significativement en dehors. Parmi les réglages évitant la saturation, privilégier celui dont cette zone coïncide le mieux avec la bande spécifiée ; s’il subsiste un écart, indiquer de quel côté de la bande il se produit.

Les valeurs candidates et les tracés de la figure C sont absents. **Il ne serait pas justifié de donner une valeur numérique de $K_4$** ni de déclarer la conformité du réglage final.

### Q30
> [!INDICATION]
> Comparer le transfert de perturbation aux deux extrêmes : que devient la tension pour une accélération très lente, puis pour une accélération très rapide ?

#### Solution

À très basse fréquence, $H_{\rm BO}$ est dominé par l’intégrateur ; le transfert de perturbation se comporte comme $dM p/(K_4K_B)$. Le gain tend vers zéro. À haute fréquence, $H_{\rm BO}$ devient petit et le comportement est celui du pendule corrigé en HF, dont le module décroît comme $1/\omega^2$. Entre les deux, une bande de fréquences est privilégiée.

**Le dispositif est un filtre passe-bande pour le trajet accélération du sol–tension mesurée.** Il rejette les dérives très lentes, notamment thermiques, et atténue les fréquences supérieures à la bande VBB. Dans la bande sismique visée, la tension reste exploitable, sans que les oscillations propres du pendule dominent le signal grâce à l’amortissement HF.

> [!METHODE]
> Nommer un filtre suppose de préciser son entrée et sa sortie. Ici, le fait que la position revienne à zéro sous une perturbation constante est compatible avec une forte tension de mesure pour une perturbation sinusoïdale dans la bande utile.

## Bilan

- **Pour un équilibre en pivot**, raisonner en moments sur l’axe. La précontrainte fixe l’équilibre ; la pente locale du couple total fixe sa stabilité.
- **Pour un mécanisme de précision**, calculer séparément la mobilité, l’hyperstatisme, la résolution de commande et l’erreur mesurée. Un rapport de réduction élevé ne supprime pas un jeu d’inversion.
- **Pour un capteur monté sur une base mobile**, choisir un référentiel galiléen et conserver les termes de translation du point de réduction. C’est précisément l’un de ces termes qui porte ici l’accélération à mesurer.
- **Pour une régulation**, distinguer l’entrée de consigne de l’entrée perturbatrice. L’action HF amortit le pendule ; l’action intégrale BF élimine l’effet statique d’un échelon. La lecture de Bode doit ensuite vérifier un seuil sur une bande entière et un plafond global, et non un seul point favorable.
