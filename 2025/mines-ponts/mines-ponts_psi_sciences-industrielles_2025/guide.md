# Mines-Ponts PSI — Sciences industrielles 2025 · Corrigé guidé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

**Rédaction** · GPT-6.2 Astra Max · vitesse non renseignée

## Présentation du sujet

Pour analyser un cristal, il faut pouvoir l'orienter sans perdre la maîtrise de sa position dans le faisceau de rayons X. Le SmarGon possède six degrés de liberté. Le sujet se concentre sur une difficulté de conception : **deux translations motorisées doivent commander à la fois une abscisse $x_E$ et un angle $\theta$**. La même technologie d'actionneur doit aussi permettre deux usages : faire un petit pas précis, ou accumuler des pas pour aller vite.

| Étape | Questions | Outil déterminant |
|---|---|---|
| Relier composants, mouvements et exigences | Q1–Q4 | Chaîne de puissance, graphe des liaisons, hyperstatisme |
| Dimensionner les deux axes | Q5–Q11 | Fermeture géométrique, isolements en statique, enveloppes de course et d'effort |
| Construire le modèle de connaissance | Q12–Q20 | Inertie ramenée, conversion électro-mécanique, schémas-blocs |
| Exploiter le transfert | Q21–Q29 | Pôles, valeur finale, Bode réel et asymptotique |
| Vérifier le service rendu | Q30–Q33 | Vitesse nette d'approche et réponse indicielle angulaire |

**Organisation possible des 4 heures, sans calculatrice :** 1 h 35 jusqu'à la masse équivalente, 1 h 10 pour les équations dynamiques et l'analyse des pôles, 45 min pour la précision linéaire et l'étude fréquentielle, 30 min pour les chronogrammes et la relecture. Même si la fermeture géométrique résiste, Q8, Q12, Q18 et le calcul de valeur finale restent abordables indépendamment.

**Support disponible.** L'extrait conserve les données vectorielles, les lois de conversion et le catalogue. Il perd les dessins, leurs graduations, les cases du document-réponse et le contenu graphique de l'annexe 1. Certaines lectures peuvent être remplacées par un calcul, notamment celles du diagramme de Bode ; pour les autres, on indique exactement quelle information relever.

## 2. Modélisation des chaînes fonctionnelles

Il s'agit d'identifier les organes qui acheminent la puissance jusqu'au mouvement de l'échantillon, et non de reconstituer toute la commande du robot.

### Q1
> [!INDICATION]
> Partir de l'alimentation et suivre le flux d'énergie. À quel endroit change-t-il de nature ? À quel endroit le mouvement change-t-il de forme ?

#### Solution

La chaîne à inscrire peut s'exprimer par fonctions et par supports :

| Fonction | Support ou effet identifiable | Puissance en sortie |
|---|---|---|
| Alimenter | Alimentation électrique | Électrique |
| Distribuer, moduler | Électronique appliquant la tension commandée aux électrodes | Électrique modulée |
| Convertir | Céramique piézo-électrique : le champ appliqué provoque une déformation | Mécanique linéaire |
| Transmettre, adapter | Entraînement des coulisseaux et mécanisme parallèle portant le solide 5 | Mécanique à l'organe terminal |
| Agir | Porte-échantillon | Changement ou maintien de l'orientation |

On peut annoter les flèches par $(u,i)$, puis $(F,\dot\lambda)$, puis, pour la rotation étudiée, par le couple et $\dot\theta$. Il n'est pas nécessaire de supposer un moteur rotatif d'axe $\vec z$ : la rotation est produite **à partir du mouvement relatif des deux coulisseaux**. La terminologie détaillée des composants doit être reportée de l'annexe 2, illisible ici.

> [!METHODE]
> L'ordre reçu par une électronique de puissance est de l'information. La tension et le courant qu'elle délivre à l'actionneur appartiennent à la chaîne de puissance.

## 3. Validation de la structure parallèle

On passe de la chaîne fonctionnelle au modèle des solides. La question de comptage porte sur l'espace, même si les mouvements utiles se voient dans un plan.

### Q2
> [!INDICATION]
> Suivre deux chemins à partir du bâti : l'un arrive à la pièce porteuse en passant par la bielle, l'autre en passant par le point $C$.

#### Solution

Le bâti est 1. Les coordonnées de $A$ et de $C$ montrent que 2 et 4 coulissent parallèlement à $\vec x$ par rapport à 1. La longueur $AB$ reste constante : 3 relie le coulisseau 2 à la pièce 5. Enfin, $C$ est commun à 4 et 5. Le graphe minimal compatible avec les mouvements et des articulations pivots est :

| Branche du graphe | Caractéristique géométrique |
|---|---|
| $1-2$ | Glissière de direction $\vec x$ ; trajectoire de $A$ sur la droite $y=e$ |
| $2-3$ | Pivot d'axe $(A,\vec z)$ |
| $3-5$ | Pivot d'axe $(B,\vec z)$ |
| $5-4$ | Pivot d'axe $(C,\vec z)$ |
| $4-1$ | Glissière de direction $\vec x$ ; trajectoire de $C$ sur la droite $y=0$ |

Il y a une boucle : on peut aller de 1 à 5 soit par $2,3$, soit par 4. Le tableau décrit la boucle déductible de la géométrie ; seul le dessin 3D permettrait de certifier que chaque arête y est réalisée par exactement la liaison simple indiquée.

### Q3
> [!INDICATION]
> Compter les contraintes qu'imposerait chaque liaison prise isolément, puis les comparer au nombre de contraintes indépendantes nécessaire pour laisser les mobilités du mécanisme.

#### Solution

Avec le modèle à cinq arêtes de Q2, quatre solides sont mobiles. Sans liaison, ils auraient $6\times4=24$ degrés de liberté spatiaux. En position régulière, les deux entrées indépendantes fixent la configuration de la boucle, à la branche d'assemblage près : il reste deux mobilités utiles et pas de mobilité interne pour les cinq liaisons simples considérées.

Il suffit donc de $24-2=22$ contraintes indépendantes. Or chaque glissière et chaque pivot en fournissent cinq dans l'espace, soit 25 équations de contrainte. L'excédent est

$$\boxed{h=25-22=3.}$$

Si la figure 4 distingue d'autres guidages, il faut refaire le dénombrement sur **son** graphe, avec $h=\sum_i(6-f_i)-6(N-1)+m$, où $f_i$ est la mobilité de la liaison $i$, $N$ le nombre de solides bâti inclus et $m$ la mobilité totale.

> [!PIEGE]
> Un modèle plan n'a que trois degrés de liberté par solide libre. Avec ce comptage on trouverait zéro, car les contraintes hors du plan auraient déjà été éliminées. Ce résultat ne caractérise pas l'hyperstatisme spatial.

### Q4
> [!INDICATION]
> Penser à ce qui arrive à l'échantillon si le mécanisme se déforme élastiquement alors que les actionneurs sont bloqués.

#### Solution

Une faible déformation des supports suffit à déplacer l'échantillon dans le faisceau. Les reprises d'effort redondantes d'une structure parallèle peuvent augmenter la raideur de l'ensemble : sous une même charge, la déformation et donc l'écart de position sont alors plus faibles. **L'hyperstatisme peut ainsi favoriser le maintien en position.**

Cette réponse est qualitative : la valeur de $h$ ne remplace pas un calcul de raideur. En contrepartie, des défauts d'alignement des guidages peuvent engendrer des efforts internes, même en l'absence de charge extérieure.

## 4. Choix des actionneurs

### 4.1. Choix d'un actionneur validant l'exigence 1.2.3 « Domaine atteignable »

Le catalogue donne une course de **chaque** actionneur. Il faut donc distinguer une translation commune aux deux axes d'une variation de leur écart.

### Q5
> [!INDICATION]
> Commencer par conserver l'orientation de toute la chaîne terminale. Se demander ensuite si fixer l'abscisse de $E$ revient nécessairement à fixer celle de $C$.

> [!INDICATION]
> Décomposer $\overrightarrow{OE}$ en passant par $C$. Lors d'une rotation, la variation de la projection horizontale de $\overrightarrow{CE}$ dépend de sa projection verticale.

#### Solution

Notons $\delta(\theta)=\lambda_4-\lambda_2$ sur la branche étudiée, $g(\theta)=\overrightarrow{CE}\cdot\vec x$ et $v(\theta)=\overrightarrow{CE}\cdot\vec y$. La géométrie de la pièce 5 donne $x_E=\lambda_4+g(\theta)$. Puisque $\overrightarrow{CE}$ est attaché à 5, sa dérivée par rapport à $\theta$ est $\vec z\times\overrightarrow{CE}$ : ainsi $g'=-v$.

**Mouvement 1.** L'orientation ne change pas. Ni $g$ ni la distance algébrique entre les coulisseaux ne changent. Pour augmenter $x_E$, il faut **augmenter $\lambda_4$ et $\lambda_2$ de la même quantité**.

**Mouvement 2.** La dérivation à $x_E$ constant donne les instructions de cette deuxième ligne du document-réponse :

| Axe | Vitesse pour $\dot\theta>0$ | Choix de la case |
|---|---|---|
| 4 | $v\dot\theta$ | Avance si $E$ est au-dessus de $C$, recul s'il est au-dessous, arrêt instantané au même niveau |
| 2 | $(v-\delta')\dot\theta$ | Avance si $v>\delta'$, recul si $v<\delta'$, arrêt si égalité |

La pente $\delta'$ découle de la fermeture ci-dessous. La vue géométrique qui permettrait de trancher ces signes dans la position dessinée manque. En particulier, $\alpha<0$ et $\theta<0$ ne spécifient pas la position de $E$ sur 5.

### Q6
> [!INDICATION]
> Exprimer $\overrightarrow{OB}$ une fois en passant par $A$, une fois en passant par $C$.

> [!INDICATION]
> La direction de la bielle est inconnue, mais sa longueur est connue. Chercher une opération sur les deux projections qui fasse disparaître $\alpha$.

#### Solution

Écrivons la fermeture :

$$\lambda_2\vec x+e\vec y+l_3\vec x_3
=\lambda_4\vec x+b\vec x_5+c\vec y_5.$$

Les composantes de $\vec x_5$ sont $(\cos\theta,\sin\theta)$ ; celles de $\vec y_5$ sont $(-\sin\theta,\cos\theta)$. Les composantes de $\overrightarrow{CB}$ sont donc

$$\begin{aligned}
X(\theta)&=b\cos\theta-c\sin\theta,\\
Y(\theta)&=b\sin\theta+c\cos\theta .
\end{aligned}$$

Les projections de $\overrightarrow{AB}$ sur la base fixe sont :

$$\begin{aligned}
l_3\cos\alpha&=\Delta\lambda+X,\\
l_3\sin\alpha&=Y-e.
\end{aligned}$$

Élever au carré et sommer ramène le calcul à la conservation de la longueur $AB$. Après développement,

$$\Delta\lambda^2+2X\Delta\lambda+X^2+Y^2-2eY+e^2-l_3^2=0.$$

La norme de $\overrightarrow{CB}$ est la même dans les deux bases : $X^2+Y^2=b^2+c^2$. Finalement,

$$\boxed{A_1(\theta)=2(b\cos\theta-c\sin\theta)}$$

$$\boxed{B_1(\theta)=b^2+c^2+e^2-l_3^2-2e(b\sin\theta+c\cos\theta).}$$

Pour retrouver la règle de Q5, dériver les deux projections par rapport à $\theta$. On a $X'=-Y$ et $Y'=X$ ; la deuxième projection fournit $l_3\cos\alpha\,\alpha'=X$. La première fournit alors $\delta'=Y-X\tan\alpha$, si $\cos\alpha\ne0$.

> [!METHODE]
> Contrôle rapide : $A_1$ est une longueur, $B_1$ une longueur au carré. Le signe du terme linéaire dépend de la définition de $\Delta\lambda$, ici « 4 moins 2 ».

### Q7
> [!INDICATION]
> Placer sur la courbe entrée-sortie les orientations limites. Un écart entre coulisseaux et une course de coulisseau sont-ils la même grandeur ?

#### Solution

La figure 6 choisit la branche du trinôme correspondant au montage réel. Elle fournit la différence de positions $\delta(\theta)$. Pour chaque position spécifiée par l'exigence 1.2.3, les consignes individuelles sont

$$\begin{aligned}
\lambda_4(x_E,\theta)&=x_E-g(\theta),\\
\lambda_2(x_E,\theta)&=x_E-g(\theta)-\delta(\theta).
\end{aligned}$$

La course nécessaire de chaque actionneur est l'étendue de sa consigne sur l'ensemble des positions à atteindre. Par exemple, si tous les couples d'un rectangle $[x_{\min},x_{\max}]\times[\theta_{\min},\theta_{\max}]$ sont exigés, notons $L_x=x_{\max}-x_{\min}$ et $\operatorname{osc}(q)=\max_\theta q-\min_\theta q$. Alors

$$\begin{aligned}
L_4&=L_x+\operatorname{osc}(g),\\
L_2&=L_x+\operatorname{osc}(g+\delta).
\end{aligned}$$

Si le domaine est défini autrement, on prend simplement les extrema sur **le domaine réellement exigé**. Le catalogue se lit ensuite sans interpolation : seuils successifs **12, 54, 102, 123, 160 mm**, pour **SLC 17, SLC 24, CLS 32, CLS 52, CLS 92**. Pour deux actionneurs de même référence, ne garder que les seuils supérieurs ou égaux à la plus grande des deux courses nécessaires. Les plages exigées et les lectures de la loi simulée ne sont pas disponibles numériquement.

> [!PIEGE]
> Une course est une différence entre deux positions extrêmes, pas la plus grande abscisse algébrique. Diviser d'office le débattement différentiel par deux supposerait une répartition de mouvement qui n'est pas imposée par la fermeture.

### 4.2. Choix d'un actionneur validant l'exigence 1.1 « Maintenir en position »

Pour l'effort, il est inutile de calculer toutes les réactions. Le choix du système isolé et du point de réduction des moments élimine l'essentiel des inconnues.

### Q8
> [!INDICATION]
> Dresser le bilan des actions extérieures à 3 seulement. Utiliser d'abord un moment plutôt que deux projections de forces.

#### Solution

La bielle 3 ne reçoit en statique que l'action du coulisseau 2 au point $A$ et celle de la pièce 5 au point $B$ ; son poids est négligé. En statique plane, les pivots parfaits ne transmettent pas de moment autour de $\vec z$. Au point $A$, l'équation scalaire des moments s'écrit donc

$$(\overrightarrow{AB}\times\vec R_{5\to3})\cdot\vec z=0.$$

Les deux vecteurs sont dans le plan : l'action en $B$ est portée par la bielle. L'équilibre des forces donne la même droite d'action pour l'effort en $A$, de sens opposé. D'où **$\vec R_{5\to3}=X_{53}\vec x_3$**, où $X_{53}$ peut être négatif.

### Q9
> [!INDICATION]
> Sur 5, il reste une réaction inconnue au pivot en $C$. Chercher une équation scalaire où elle n'apparaît pas.

> [!INDICATION]
> Pour le poids, le bras de levier signé se lit avec la projection de $\overrightarrow{CG_5}$ sur l'horizontale. Pour l'effort de bielle, tenir compte du solide sur lequel il agit.

#### Solution

Le solide isolé est 5. Il reçoit la réaction de 4 en $C$, l'action de 3 en $B$ et le poids en $G_5$. L'action en $B$ est **$-X_{53}\vec x_3$** par action-réaction. Le moment autour de $(C,\vec z)$ de l'effort en $B$ s'obtient par le déterminant plan :

$$M_{C,z}(3\to5)=X_{53}(Y\cos\alpha-X\sin\alpha).$$

En remplaçant $X,Y$ par leurs expressions, le coefficient de $X_{53}$ est

$$D=b\sin(\theta-\alpha)+c\cos(\theta-\alpha).$$

L'abscisse de $G_5$ par rapport à $C$ est $d\cos\theta-(c/2)\sin\theta$. Le poids est vertical vers le bas, donc son moment algébrique est l'opposé du produit de $P$ par cette abscisse. La réaction en $C$ a un moment nul sur l'axe du pivot. Le **théorème du moment statique sur $(C,\vec z)$** donne finalement

$$\boxed{X_{53}=P\frac{d\cos\theta-\tfrac c2\sin\theta}{D}.}$$

Le calcul suppose $D\ne0$ : un bras de levier nul ne permettrait pas d'équilibrer par cette force un moment de poids non nul.

### Q10
> [!INDICATION]
> Réunir 2 et 3 pour rendre interne l'action en $A$. Dans quelle direction la glissière parfaite n'oppose-t-elle pas d'effort ?

#### Solution

Sur le système $\{2,3\}$, l'effort en $A$ disparaît du bilan extérieur. Restent l'action de la glissière du bâti sur 2, l'action motrice $F\vec x$ et l'action $X_{53}\vec x_3$ de 5 sur 3. La liaison glissière autorise la translation selon $\vec x$ et ne transmet pas de composante d'effort dans cette direction. Le théorème de la résultante statique projeté sur $\vec x$ se réduit à

$$F+X_{53}\cos\alpha=0.$$

Après substitution du résultat de Q9,

$$\boxed{F=P\,\frac{-d\cos\theta+\tfrac c2\sin\theta}{c\cos(\theta-\alpha)+b\sin(\theta-\alpha)}\cos\alpha.}$$

Ainsi **$A_2=-d$ et $B_2=c/2$**. Les deux constantes sont des longueurs, comme le dénominateur : l'expression est bien homogène à une force.

> [!PIEGE]
> La force en $B$ est l'action de 3 sur 5 en Q9, mais celle de 5 sur 3 en Q10. Employer le même vecteur dans les deux bilans change le signe de l'effort moteur.

### Q11
> [!INDICATION]
> Identifier la position la plus défavorable, pas nécessairement la position centrale. Se demander comment comparer une force signée à une capacité catalogue positive.

#### Solution

Dans la plage de $\Delta\lambda$ utilisée, il faut lire l'écart maximal de la courbe de la figure 7 à l'axe $F=0$. Notons-le $F_*$. Par exemple, si la totalité de la courbe est sous l'axe, c'est **le minimum algébrique** qui fixe $F_*$ après changement de signe.

Le filtre sur l'effort est le suivant :

| Référence | Condition d'acceptation |
|---|---|
| SLC 17 | $F_*\leq3{,}5$ N |
| SLC 24 | $F_*\leq5{,}5$ N |
| CLS 32 | $F_*\leq7$ N |
| CLS 52 | $F_*\leq10{,}5$ N |
| CLS 92 | $F_*\leq16$ N |

Les références satisfaisant toutes les exigences étudiées sont celles qui survivent **aux deux filtres**, course en Q7 et force ici. La sélection ne peut pas être achevée en remplaçant $F_*$ par le poids : le rapport des bras de levier modifie l'effort. L'ordonnée extrême de la figure 7 manque.

## 5. Validation des exigences de stabilité et de précision

### 5.1. Vérification de l'exigence de stabilité

Le déplacement élémentaire d'une céramique sous tension est l'objet du modèle dynamique. La pesanteur, importante pour le maintien statique précédent, est négligée pour l'étude du petit déplacement. Il faut d'abord déterminer quelle inertie l'actionneur « voit » dans sa direction de translation.

### 5.2. Détermination de la masse équivalente

### Q12
> [!INDICATION]
> Associer à chaque élément de masse son symétrique par rapport au plan donné. Quels produits de deux coordonnées changent de signe ?

#### Solution

En coordonnées centrées en $G_5$, la réflexion par rapport au plan $(\vec x_5,\vec y_5)$ envoie $(x,y,z)$ sur $(x,y,-z)$ sans changer la répartition de masse. Les termes en $xz$ et $yz$ s'annulent donc dans l'intégration. Le produit $xy$, lui, ne change pas de signe.

La matrice simplifiée est

$$I(G_5,5)=
\begin{pmatrix}
A_5&-F_5&0\\
-F_5&B_5&0\\
0&0&C_5
\end{pmatrix}_{(\vec x_5,\vec y_5,\vec z)}.$$

**L'axe $\vec z$ est principal en $G_5$ ; rien n'impose que $\vec x_5$ et $\vec y_5$ soient tous deux principaux.**

### Q13
> [!INDICATION]
> La fixation de 4 immobilise un point particulier de 5. Utiliser une expression de l'énergie adaptée au mouvement autour de ce point.

#### Solution

Le point $C$ est fixe dans 1 et la vitesse de rotation de 5 vaut $\dot\theta\vec z$. La vitesse de son centre de masse est $\dot\theta\vec z\times\overrightarrow{CG_5}$. Comme $\overrightarrow{CG_5}$ est perpendiculaire à $\vec z$, on obtient

$$V_{G_5}^2=\dot\theta^2\left(d^2+\frac{c^2}{4}\right).$$

L'énergie cinétique est la somme de l'énergie de translation du centre de masse et de celle de rotation autour de ce centre. Seul $C_5$, moment d'inertie suivant $\vec z$ en $G_5$, intervient dans le terme de rotation. Ainsi

$$\boxed{E_c(5/1)=\frac12\left[C_5+m_5\left(d^2+\frac{c^2}{4}\right)\right]\dot\theta^2.}$$

La quantité entre crochets, notée désormais $J_C$, est aussi le moment d'inertie suivant $(C,\vec z)$ par le théorème de Huygens. Ces deux démarches donnent donc le même résultat.

### Q14
> [!INDICATION]
> Identifier entrée et sortie sur la figure 6 avant de calculer une pente. Le gain est local : quels points faut-il utiliser pour mesurer cette pente ?

#### Solution

L'entrée est $\Delta\lambda$ et la sortie $\theta$. Sur le document graphique, repérer le point $(\Delta\lambda_0,0)$ et y tracer la tangente. Prendre deux points **de la tangente**, suffisamment éloignés l'un de l'autre pour réduire l'erreur de lecture, puis diviser la variation d'ordonnée par la variation d'abscisse. C'est le coefficient $K_c$ de la loi

$$\theta\simeq K_c(\Delta\lambda-\Delta\lambda_0).$$

Si les angles sont lus en degrés et les distances en millimètres, la pente obtenue doit être multipliée par $(\pi/180)\times1000$ pour être exprimée en $\mathrm{rad\,m^{-1}}$.

Même sans graduation, on peut contrôler la construction analytiquement. D'après Q6, la dérivée de $\Delta\lambda$ par rapport à $\theta$ est $Y-X\tan\alpha$. Pour $\theta=0$, $X=b$ et $Y=c$. En inversant la pente, on obtient

$$\boxed{K_c=\frac{1}{c-b\tan\alpha_0}.}$$

Cas particulier : si les origines géométriques donnent effectivement $\Delta\lambda_0=0$, alors $l_3\cos\alpha_0=b$ et $l_3\sin\alpha_0=c-e$. Le gain vaut **$1/e$**. Il n'y a dans l'extrait ni longueur $e$ chiffrée ni pente graphique lisible.

### Q15
> [!INDICATION]
> Pour ramener plusieurs inerties à une seule masse, exprimer toutes les énergies avec la même vitesse. Quelle est la dérivée de $\lambda_4-\lambda_2$ quand 4 est fixé ?

#### Solution

L'énergie de 2 est $\tfrac12m_2\dot\lambda_2^2$, car ce solide est en translation. Celle de 3 est négligée et celle de 5 a été calculée en Q13. Le point délicat est le rapport de vitesses. Au voisinage de la position étudiée,

$$\dot\theta=K_c(\dot\lambda_4-\dot\lambda_2)=-K_c\dot\lambda_2.$$

La somme des énergies devient donc

$$E_c(\Sigma/1)=\frac12 m_2\dot\lambda_2^2+\frac12 J_C K_c^2\dot\lambda_2^2.$$

On définit la masse équivalente en imposant que sa seule translation, à vitesse $\dot\lambda_2$, possède cette énergie. Il vient

$$\boxed{M_{\rm eq}=m_2+\left[C_5+m_5\left(d^2+\frac{c^2}{4}\right)\right]K_c^2.}$$

> [!METHODE]
> Le rapport cinématique intervient **au carré** dans une inertie ramenée. Avec $J_C$ en $\mathrm{kg\,m^2}$, utiliser un gain en radians par mètre : le produit $J_CK_c^2$ s'exprime alors en kilogrammes.

### 5.3. Validation de l'exigence 1.2.4 du cahier des charges

On dispose désormais d'une seule coordonnée mécanique $\lambda$. L'objectif est d'obtenir son transfert par rapport à la tension, en conservant l'action de la vitesse sur le circuit électrique.

### Q16
> [!INDICATION]
> Écrire les lois électriques avant d'utiliser la conversion piézo-électrique. Distinguer le courant dans la capacité du courant associé à la vitesse mécanique.

#### Solution

Les relations lisibles sont $i_M=k_i\dot\lambda$ et $F=k_i e$. Elles ne contiennent pas la tension de commande $u_m$ ; le circuit est nécessaire pour relier $u_m$ à la tension interne $e$.

Explicitons la reconstruction utilisée en l'absence de la figure 8 : une résistance $R$ en série entre la source et le port de conversion, avec une capacité $C_p$ aux bornes de ce port. La loi des nœuds et la loi des mailles donnent successivement

$$\begin{aligned}
i&=C_p\dot e+i_M,\\
u_m&=e+Ri .
\end{aligned}$$

En remplaçant $e$ par $F/k_i$ et $i_M$ par $k_i\dot\lambda$, on trouve

$$u_m=\frac{F}{k_i}+\frac{RC_p}{k_i}\dot F+Rk_i\dot\lambda.$$

Pour cette topologie, les trois coefficients demandés sont

$$\begin{aligned}
a_0&=\frac{1}{k_i},\\
a_1&=\frac{RC_p}{k_i},\\
a_2&=Rk_i.
\end{aligned}$$

Le terme en $\dot F$ provient de la capacité, celui en $\dot\lambda$ de la chute de tension créée par le courant de conversion. Les lettres $R,C_p$ désignent ici des **fonctions de composants** ; leur implantation ne peut pas être contrôlée sur le dessin absent.

### Q17
> [!INDICATION]
> En variables de Laplace, regrouper les termes en $F(p)$. Identifier ce qu'il faut soustraire de la tension de commande avant le bloc qui délivre la force.

#### Solution

Les conditions initiales sont nulles, donc les dérivées deviennent des multiplications par $p$. En notant $V(p)=p\Lambda(p)$ la vitesse, l'équation électrique s'écrit

$$F(p)=\frac{U_m(p)-a_2V(p)}{a_0+a_1p}.$$

Deux inscriptions suffisent :

1. **Voie directe, tension corrigée → force :** $1/(a_0+a_1p)$, soit $k_i/(1+RC_pp)$.
2. **Voie de retour, vitesse → tension :** $a_2=Rk_i$ au signe moins du sommateur. Si la flèche part de la position, inscrire $a_2p$.

Il s'agit de deux dessins du même système, selon l'emplacement de la prise d'information. Sans le document-réponse, l'identification par signaux est possible, mais pas l'attribution certaine aux cases numérotées 1 et 2.

### Q18
> [!INDICATION]
> Faire le bilan des forces sur la masse, en choisissant l'axe positif dans le sens du déplacement $\lambda$.

#### Solution

Le système isolé est **la masse équivalente de la chaîne de transmission**. On travaille dans le référentiel du bâti, supposé galiléen. Le poids n'a pas de composante axiale dans le modèle horizontal. L'effort de l'actionneur est compté positivement, le ressort s'oppose au déplacement et l'amortisseur à la vitesse.

Le théorème de la résultante dynamique projeté sur l'axe donne

$$M_{\rm eq}\ddot\lambda=F-k\lambda-h\dot\lambda.$$

En regroupant les termes de mouvement à gauche :

$$\boxed{M_{\rm eq}\ddot\lambda+h\dot\lambda+k\lambda=F.}$$

À l'arrêt stabilisé, cette équation redonne $k\lambda=F$ ; c'est un contrôle utile des signes.

### Q19
> [!INDICATION]
> Construire un sommateur dont la sortie est la force nette. Selon que l'on part de la vitesse ou de la position, comment fabriquer l'effort de l'amortisseur ?

#### Solution

Posons $M=M_{\rm eq}$. Une réalisation directement issue du bilan est

$$\Lambda(p)=\frac{1}{Mp^2}\big[F(p)-k\Lambda(p)-hp\Lambda(p)\big].$$

Sur un schéma à retour de position, les trois blocs mécaniques sont donc :

- **force nette → déplacement :** $1/(Mp^2)$ ;
- **déplacement → module algébrique de l'effort à retrancher pour le ressort :** $k$ ;
- **déplacement → effort à retrancher pour l'amortisseur :** $hp$.

Autre raccordement fréquent : la force nette passe par $1/(Mp)$ pour donner la vitesse, puis par $1/p$ pour donner la position. Le retour visqueux, pris avant le dernier intégrateur, porte alors $h$. Si l'on incorpore ce retour à la voie directe, le transfert de $F-k\Lambda$ vers la vitesse devient $1/(Mp+h)$. Ces écritures permettent de choisir les bonnes expressions dès que les entrées et sorties des cases 3 à 5 sont visibles.

> [!PIEGE]
> Si le signe « moins » est déjà écrit sur le sommateur, le gain du bloc de rappel est $k$, et non $-k$. Inscrire les deux signes produirait un ressort déstabilisant.

### Q20
> [!INDICATION]
> Il y a deux équations et une grandeur intermédiaire, la force. L'éliminer avant de développer le polynôme.

> [!INDICATION]
> Pour normaliser un dénominateur, diviser numérateur **et** dénominateur par son terme constant.

#### Solution

Écrivons les deux relations avec la même force :

$$\begin{aligned}
F(p)&=(Mp^2+hp+k)\Lambda(p),\\
U_m(p)&=(a_0+a_1p)F(p)+a_2p\Lambda(p).
\end{aligned}$$

Le transfert vaut donc d'abord

$$H(p)=\frac{1}{(a_0+a_1p)(Mp^2+hp+k)+a_2p}.$$

Dans le dénominateur, le terme constant vaut $a_0k$, celui de degré trois $a_1M$. En collectant les deux degrés intermédiaires et en normalisant, on trouve

$$\boxed{H(p)=\frac{\dfrac{1}{a_0k}}{1+\dfrac{a_0h+a_1k+a_2}{a_0k}p+\dfrac{a_0M+a_1h}{a_0k}p^2+\dfrac{a_1M}{a_0k}p^3}.}$$

Vérifications : le modèle est d'ordre trois, son gain statique est $1/(a_0k)=k_i/k$, et la vitesse ramenée dans le circuit électrique contribue au coefficient de $p$. Multiplier simplement un transfert électrique et un transfert mécanique **sans** ce couplage ferait perdre le terme $a_2p$.

### Q21
> [!INDICATION]
> Distinguer l'abscisse, qui règle la décroissance, et l'ordonnée, associée à l'oscillation. Pour un modèle à coefficients réels, que sait-on d'un pôle non réel ?

#### Solution

Le graphe du plan complexe devrait fournir un pôle réel et une paire conjuguée. Faute de graduations, on peut utiliser en sens inverse les paramètres caractéristiques fournis pour la suite. Pour $\tau=0{,}3$ ms, le pôle réel est

$$p_1=-\frac1\tau\simeq-3{,}3\times10^3\ \mathrm{s^{-1}}.$$

Avec $\xi=0{,}08$ et $\omega_0=2\times10^4\ \mathrm{rad\,s^{-1}}$, les racines du facteur du second ordre sont

$$p_{2,3}=-\xi\omega_0\pm j\omega_0\sqrt{1-\xi^2}.$$

La partie réelle vaut environ $-1{,}6\times10^3\ \mathrm{s^{-1}}$ et les parties imaginaires valent environ $\pm1{,}99\times10^4\ \mathrm{s^{-1}}$. Ce sont des coordonnées reconstituées, à la précision des données de 5.5.

**Le pôle réel comme la paire complexe se trouvent dans le demi-plan gauche ouvert.** Toutes les contributions libres décroissent ; les pôles non réels produisent des oscillations amorties. L'exigence de stabilité 1.2.4 est satisfaite par le modèle.

### 5.4. Vérification de l'exigence 1.2.1 a du cahier des charges

L'échelon de tension sert à calculer le déplacement **une fois le transitoire terminé**. Il n'est pas nécessaire de déterminer toute la réponse temporelle pour obtenir ce déplacement.

### Q22
> [!INDICATION]
> Construire un facteur de terme constant 1 pour chaque pôle. Multiplier ensemble les deux facteurs conjugués, puis comparer au second ordre canonique.

#### Solution

Un facteur normalisé de racine $p_i$ est $1-p/p_i$. Le facteur réel $1-p/p_1$ s'identifie à $1+\tau p$. Les deux autres donnent

$$\left(1-\frac{p}{p_2}\right)\left(1-\frac{p}{p_3}\right)
=1-\frac{p_2+p_3}{p_2p_3}p+\frac{p^2}{p_2p_3}.$$

Comme $p_3=\overline{p_2}$, le produit $p_2p_3$ est réel positif et la somme $p_2+p_3$ est réelle négative. Par identification,

$$\begin{aligned}
\tau&=-\frac{1}{p_1},\\
\omega_0&=\sqrt{p_2p_3},\\
\xi&=-\frac{p_2+p_3}{2\sqrt{p_2p_3}}.
\end{aligned}$$

On retrouve exactement la forme demandée :

$$\boxed{H(p)=\frac{H_0}{(1+\tau p)\left(1+\dfrac{2\xi}{\omega_0}p+\dfrac{p^2}{\omega_0^2}\right)}.}$$

> [!METHODE]
> Sur le plan complexe, $\omega_0$ est la **distance à l'origine** d'un pôle de la paire. La valeur absolue de son ordonnée est la pulsation amortie ; ce n'est pas rigoureusement $\omega_0$.

### Q23
> [!INDICATION]
> Comparer les temps de décroissance pour le transitoire et l'effet de chaque facteur dans la bande de fréquences que l'on veut utiliser.

#### Solution

Une suppression de facteur doit être motivée pour un usage donné. Il n'y a ici aucune annulation exacte pôle-zéro. Le mode réel décroît comme $e^{-t/\tau}$, la paire comme $e^{-\xi\omega_0t}$ pour son enveloppe. Les temps caractéristiques sont

$$\begin{aligned}
T_{\rm réel}&=0{,}30\ \mathrm{ms},\\
T_{\rm paire}&=\frac{1}{0{,}08\times2\times10^4}\ \mathrm s\simeq0{,}63\ \mathrm{ms}.
\end{aligned}$$

Un facteur voisin de deux n'établit pas une séparation nette. En fréquence, supprimer le premier ordre à la résonance ferait disparaître une atténuation d'environ $1/\sqrt{37}$. Supprimer la paire complexe ferait disparaître la résonance elle-même, étudiée dans la suite.

**On conserve donc le troisième ordre.** À des pulsations très inférieures à $\omega_0$, on pourrait remplacer le facteur quadratique par 1 si seule la réponse sur cette bande était nécessaire. Ce ne serait pas un modèle valable pour toute l'épreuve.

### Q24
> [!INDICATION]
> Que devient le ressort à l'équilibre ? On peut aussi appliquer un théorème sur les transformées de Laplace en utilisant la stabilité déjà vérifiée.

#### Solution

La transformée de l'entrée est $U_0/p$. Par le théorème de la valeur finale,

$$\lambda_{\rm fin}=\lim_{p\to0}p\,H(p)\frac{U_0}{p}=U_0H(0).$$

À fréquence nulle, les facteurs dynamiques normalisés valent 1. Avec $H(0)=k_i/k$, cela donne

$$\boxed{\lambda_{\rm fin}=\frac{k_iU_0}{k}.}$$

Vérification physique : en régime permanent, la vitesse et la dérivée de la force sont nulles, donc $F=k_iU_0$. L'inertie et l'amortisseur ne développent plus d'effort et la force compense exactement le rappel $k\lambda_{\rm fin}$.

### Q25
> [!INDICATION]
> Garder la raideur dans l'unité donnée : dans quelle unité sort alors le quotient force sur raideur ?

#### Solution

Le numérateur $k_iU_0$ vaut 40 N. La raideur est $16\ \mathrm N\,\mu\mathrm m^{-1}$, de sorte que la division donne directement des micromètres :

$$|\lambda_{\rm fin}|=\frac{40}{16}\ \mu\mathrm m=2{,}5\ \mu\mathrm m.$$

**$2{,}5\ \mu\mathrm m\leq3\ \mu\mathrm m$ : le pas de déplacement stabilisé respecte 1.2.1 a.** Il s'agit du pas associé à l'échelon de 10 V de cette expérience, pas d'une mesure de toutes les erreurs de positionnement possibles de la machine.

### 5.5. Vérification de l'exigence 1.2.2 d du cahier des charges

Pour la suite, le sujet prescrit le gain arrondi $H_0=0{,}3\ \mu\mathrm m\,\mathrm V^{-1}$. Ce jeu de données doit être utilisé pour le tracé fréquentiel ; il ne change pas le calcul de Q25 fait avec $k_i$ et $k$.

### Q26
> [!INDICATION]
> Décomposer le diagramme en un gain constant, un passe-bas du premier ordre et un passe-bas du deuxième ordre. Classer leurs cassures avant d'additionner les pentes.

#### Solution

Les deux pulsations de cassure sont

$$\begin{aligned}
\omega_1&=\frac1{0{,}3\times10^{-3}}\simeq3{,}3\times10^3\ \mathrm{rad\,s^{-1}},\\
\omega_0&=2\times10^4\ \mathrm{rad\,s^{-1}}.
\end{aligned}$$

Le gain numérique dépend de l'unité du déplacement. Prenons la sortie en micromètres et l'entrée en volts, comme pour $H_0$. On part du niveau $G_0=20\log_{10}(0{,}3)\simeq-10{,}5$ dB. Le diagramme asymptotique de **gain** se trace ainsi :

1. Horizontale à $G_0$ jusqu'à $\omega_1$.
2. Droite de pente $-20$ dB/décade jusqu'à $\omega_0$. Comme $\omega_0/\omega_1=6$, on arrive au niveau $G_0-20\log_{10}6\simeq-26$ dB.
3. À partir de $\omega_0$, pente totale $-20-40=-60$ dB/décade.

Avec une graduation référencée à $1\ \mathrm m\,\mathrm V^{-1}$, tout le gain serait décalé de $-120$ dB, sans autre modification.

Pour la **phase asymptotique en paliers**, les niveaux successifs sont $0^\circ$, $-90^\circ$ et $-270^\circ$, avec transitions à $\omega_1$ et $\omega_0$. Si le document-réponse adopte la convention des raccordements obliques sur deux décades, les deux transitions se recouvrent. Les pentes à tracer dans cette convention sont :

| Intervalle de pulsations ($\mathrm{rad\,s^{-1}}$) | Pente de phase (degrés/décade) |
|---|---:|
| Avant $3{,}3\times10^2$ | 0 |
| De $3{,}3\times10^2$ à $2\times10^3$ | $-45$ |
| De $2\times10^3$ à $3{,}3\times10^4$ | $-135$ |
| De $3{,}3\times10^4$ à $2\times10^5$ | $-90$ |
| Après $2\times10^5$ | 0, phase finale $-270^\circ$ |

> [!PIEGE]
> Ces tracés sont asymptotiques. Pour un facteur quadratique très peu amorti, lire l'ordonnée de sa résonance sur l'asymptote de gain conduit à une forte erreur.

### Q27
> [!INDICATION]
> Sur le diagramme réel, chercher le maximum de gain dans la plage indiquée. Sans la figure, utiliser le module obtenu en remplaçant $p$ par $j\omega$.

> [!INDICATION]
> Une fois l'ordonnée en décibels connue, revenir à un rapport d'amplitudes avant de multiplier par la tension.

#### Solution

Posons $r=\omega/\omega_0$. Le module du transfert est

$$|H(j\omega)|=\frac{H_0}{\sqrt{1+(\tau\omega)^2}\sqrt{(1-r^2)^2+4\xi^2r^2}}.$$

Pour $\xi=0{,}08$, le pic se situe à proximité de $\omega_0$. On peut le localiser sans la figure 12. En posant $x=r^2$, il faut minimiser, dans la zone du pic, le polynôme

$$D(x)=(1+36x)\big[(1-x)^2+4\xi^2x\big],$$

car $(\tau\omega_0)^2=36$. L'annulation de $D'$ donne au minimum proche de $x=1$ la valeur $x\simeq0{,}974$. Ainsi

$$\omega_R\simeq0{,}987\omega_0\simeq1{,}97\times10^4\ \mathrm{rad\,s^{-1}}.$$

À la précision d'un diagramme, retenir **$2\times10^4\ \mathrm{rad\,s^{-1}}$**. Au pic, le module vaut environ $0{,}31\ \mu\mathrm m\,\mathrm V^{-1}$, soit $-10$ dB à la précision de lecture. Pour une composante harmonique d'amplitude 10 V, le calcul avec les décibels est

$$\widehat\lambda_R\simeq10\times10^{-10/20}\ \mu\mathrm m=\sqrt{10}\ \mu\mathrm m.$$

**L'amplitude harmonique est donc voisine de $3\ \mu\mathrm m$** (environ $3{,}1\ \mu\mathrm m$ avec le module calculé).

> [!METHODE]
> Un Bode décrit la réponse à une sinusoïde. Pour une commande périodique non sinusoïdale, chaque harmonique de tension est multipliée par son propre gain et déphasée. L'amplitude crête de la réponse complète n'est pas en général le produit de l'amplitude crête de la commande par le gain de la fondamentale.

### Q28
> [!INDICATION]
> Comparer deux sorties pour la même amplitude d'entrée. Sur une échelle en décibels, quelle opération représente le rapport de deux gains ?

#### Solution

À $\omega=10^4\ \mathrm{rad\,s^{-1}}$, la première racine du dénominateur du module vaut $\sqrt{10}$. Pour le facteur quadratique, $r=1/2$, donc $1-r^2=3/4$ et $2\xi r=0{,}08$. Le gain linéaire vaut

$$|H(j10^4)|=\frac{0{,}3}{\sqrt{10}\sqrt{(3/4)^2+0{,}08^2}}\ \mu\mathrm m\,\mathrm V^{-1}
\simeq0{,}126\ \mu\mathrm m\,\mathrm V^{-1}.$$

Soit environ $-18$ dB, contre $-10$ dB à la résonance. L'écart est de **8 dB**. Le facteur d'amplitude correspondant est

$$\boxed{10^{8/20}=\sqrt[5]{100}\simeq2{,}5.}$$

Il s'agit d'un facteur sur le déplacement harmonique à tension égale, non d'un facteur sur la fréquence ni directement sur la vitesse moyenne du coulisseau.

### Q29
> [!INDICATION]
> Rassembler la pulsation de travail et le gain obtenu. Distinguer ce que ces nombres prouvent de ce qui demanderait la lecture du seuil exact.

#### Solution

À la résonance, $\omega_R$ est supérieure à $10^4\ \mathrm{rad\,s^{-1}}$ ; elle correspond à environ $3{,}1$ kHz. L'amplitude mécanique par volt est maximale dans la plage explorée, et est environ 2,5 fois celle au début de cette plage. **Le pilotage à la résonance répond donc bien à l'objectif de sensibilité maximale énoncé pour l'approche.**

Pour une vérification contractuelle de 1.2.2 d, reporter ces valeurs en face du critère de l'annexe 1. Par exemple, si le critère porte sur un facteur minimal d'amplification par rapport à $10^4\ \mathrm{rad\,s^{-1}}$, la valeur disponible pour la comparaison est 2,5. Le texte extrait ne donne pas le seuil à placer en regard. La vitesse réellement obtenue avec adhérence et glissement se vérifie à l'étape suivante.

## 6. Synthèse : validation des performances en précision et en rapidité

Les sorties des simulations sont maintenant des **angles de l'organe terminal**, déjà affectés par le gain cinématique. Il ne faut pas multiplier une deuxième fois les lectures angulaires par $K_c$.

### Première phase : mode d'approche « stick-slip »

### Q30
> [!INDICATION]
> Comparer le mouvement de la surface entraînante et celui du coulisseau. C'est leur vitesse **relative** qui distingue adhérence et glissement.

#### Solution

Sur un cycle de la figure 13, repérer la partie correspondant à l'avance lente de l'actionneur. L'effort de contact nécessaire pour entraîner le coulisseau reste compatible avec l'adhérence : il suit l'actionneur. Annoter **stick** sur cette phase d'entraînement.

Lors du changement rapide de vitesse et du retour, l'inertie empêche le coulisseau de suivre exactement la surface entraînante. Il y a déplacement relatif : annoter **slip** sur cette phase. Le coulisseau peut bouger un peu pendant le glissement ; il ne faut pas imposer que sa vitesse soit identiquement nulle. Ce qui crée un pas net est qu'il ne refait pas en arrière la totalité de son avance.

La même annotation se répète à chaque période. L'extrait permet cette identification physique, mais pas le placement précis des traits de séparation sur l'axe des temps.

### Q31
> [!INDICATION]
> La grandeur utile en approche est la vitesse de progression de l'échantillon. Choisir deux points qui permettent de mesurer l'avance nette et non la vitesse d'une fraction de cycle.

#### Solution

Prendre en régime établi deux points de $\theta(t)$ séparés d'un nombre entier $n$ de périodes, par exemple juste avant deux débuts d'avance. La vitesse moyenne vaut

$$\boxed{\overline{\dot\theta}=\frac{\theta(t+nT)-\theta(t)}{nT}.}$$

C'est aussi l'intégrale de la courbe de vitesse sur cet intervalle divisée par $nT$. Si le graphe est en degrés et millisecondes, multiplier une pente en degrés par milliseconde par 1000 pour obtenir des degrés par seconde.

À la résonance $T=2\pi/\omega_R\simeq0{,}32$ ms. Ainsi, si l'on lit un pas net angulaire $\delta\theta_{\rm net}$ en degrés, la vitesse en degrés par seconde est approximativement $3{,}1\times10^3\,\delta\theta_{\rm net}$. On la compare au minimum prescrit pour l'approche. **Le pas net et le seuil de 1.2.2 a ne sont pas lisibles.**

> [!PIEGE]
> Le déplacement harmonique de Q27 n'est pas le pas net par période. Le glissement, et en particulier le recul pendant le retour, intervient dans le second mais pas dans le premier.

### Seconde phase : mode « scan »

### Q32
> [!INDICATION]
> Lire d'abord le plateau, puis construire une bande autour de lui. S'il y a plusieurs entrées dans la bande, laquelle prouve que le transitoire est terminé au sens demandé ?

> [!INDICATION]
> En l'absence de chronogramme gradué, séparer l'échelle verticale, qui dépend de $K_c$, de la forme temporelle normalisée, qui n'en dépend pas.

#### Solution

**Valeur finale.** Pour une variation de différence de positions $\delta(\Delta\lambda)$, la variation angulaire est $K_c\,\delta(\Delta\lambda)$. Si seul 2 est actionné et 4 fixe, elle est l'opposé de $K_c\,\delta\lambda_2$. Pour un pas d'un seul actionneur et en valeur absolue,

$$|\theta_{\rm fin}-\theta(0)|=|K_c|H_0U_0.$$

Avec $K_c$ en radians par mètre, $H_0U_0$ doit être en mètres ; on multiplie ensuite l'angle par $180/\pi$ pour obtenir les degrés de la figure 14. Le déplacement final est $2{,}5\ \mu\mathrm m$ avec la raideur et la constante de force données en 5.4, ou $3\ \mu\mathrm m$ si l'on reprend le gain arrondi $0{,}3\ \mu\mathrm m\,\mathrm V^{-1}$ de la suite. Sans la pente de la figure 6 ou l'ordonnée du plateau de la figure 14, on ne peut pas annoncer un angle numérique.

**Temps de réponse graphique.** Tracer deux horizontales distantes du plateau de $0{,}05|\theta_{\rm fin}-\theta(0)|$. En partant de la droite du graphe, revenir au dernier franchissement d'une de ces droites. La durée depuis l'application de l'échelon jusqu'à ce franchissement est $t_{5\%}$.

**Estimation calculable sans le graphique.** Si la simulation utilise $H$ de 5.5 suivi du seul gain $K_c$, la réponse normalisée ne dépend ni de ce gain ni de $U_0$. Posons $a=1/\tau$, $\beta=\xi\omega_0$ et $\omega_d=\omega_0\sqrt{1-\xi^2}$. L'écart normalisé au plateau est $\varepsilon(t)=(\theta_{\rm fin}-\theta(t))/(\theta_{\rm fin}-\theta(0))$. Sa transformée pour l'échelon est

$$\mathcal L[\varepsilon](p)=\frac{1-H(p)/H_0}{p}.$$

La décomposition sur les trois pôles donne un terme $Ae^{-at}$ et un terme $e^{-\beta t}[B\cos(\omega_dt)+C\sin(\omega_dt)]$. Le coefficient du pôle réel est $A=\omega_0^2/(a^2-2\beta a+\omega_0^2)$. Les conditions $\varepsilon(0)=1$ et $\dot\varepsilon(0)=0$ donnent $B=1-A$ et $C=(aA+\beta B)/\omega_d$. Avec $s=t/(1\ \mathrm{ms})$, cela donne

$$\varepsilon(s)\simeq0{,}999e^{-3{,}333s}
+e^{-1{,}6s}\big[0{,}0011\cos(19{,}94s)+0{,}167\sin(19{,}94s)\big].$$

L'écart passe de plus de $5\,\%$ à moins de $5\,\%$ entre $1{,}06$ et $1{,}07$ ms. Il décroît encore juste après ce passage ; dès $1{,}15$ ms, la somme des enveloppes est inférieure à $5\,\%$. On obtient **$t_{5\%}\simeq1{,}1$ ms** avec le modèle arrondi. Sur le document-réponse original, la construction sur la courbe suffit.

> [!PIEGE]
> Ni la première intersection avec le plateau ni la première entrée dans la bande ne définit le temps de réponse. Une oscillation peut faire ressortir la courbe. De même, $3\tau$ est un résultat de premier ordre, pas la formule du système de Q20.

### Q33
> [!INDICATION]
> Écrire séparément un test sur l'amplitude du pas angulaire et un test sur la durée. Vérifier les unités de chacun.

#### Solution

Pour les exigences 1.2.1 b et 1.2.1 c, le tableau de contrôle du mode « scan » a la forme suivante :

| Performance | Grandeur obtenue | Condition à vérifier |
|---|---|---|
| Finesse angulaire du pas | Amplitude du plateau par rapport à la position initiale, ou $|K_c|H_0U_0$ en unités cohérentes | Ne pas dépasser le pas angulaire maximal |
| Rapidité d'établissement | Dernière entrée dans la bande à 5 % ; estimation du modèle : environ $1{,}1$ ms | Ne pas dépasser le temps maximal |

Le texte du sujet annonce une validation par les simulations. **La vérification chiffrée indépendante demande le plateau angulaire et les deux seuils du diagramme des exigences.** La spécification générale de précision du goniomètre présentée en introduction ne remplace pas automatiquement un seuil sur le pas obtenu par un échelon de 10 V.

## Bilan

Trois liens permettent de reconstruire l'essentiel du sujet :

1. **De la géométrie au dimensionnement.** La fermeture fournit $\Delta\lambda(\theta)$ ; la course se calcule sur chaque coordonnée d'actionneur et l'effort par équilibre des solides. Comparer ensuite des étendues et des maxima absolus aux capacités du catalogue.
2. **De la géométrie à la dynamique.** La dérivée locale donne $K_c$ ; le carré du rapport de vitesses ramène l'inertie de rotation à une masse en translation. Les bilans électrique et mécanique doivent ensuite être couplés, pas seulement mis en cascade.
3. **Du transfert à l'exigence.** Les parties réelles des pôles testent la stabilité ; $H(0)$ donne le pas stabilisé ; $|H(j\omega)|$ donne une sensibilité harmonique. Pour une vitesse nette de « stick-slip » ou un temps de réponse à 5 %, il faut revenir à la définition temporelle de la performance.

Les contrôles d'unités les plus utiles ici sont la conversion de la pente angulaire en radians par mètre, la référence choisie pour le gain en décibels, et le passage des millisecondes aux secondes pour une vitesse d'approche.
