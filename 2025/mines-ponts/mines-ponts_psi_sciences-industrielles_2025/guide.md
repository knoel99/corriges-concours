# Mines-Ponts PSI — Sciences industrielles 2025 · Corrigé guidé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | GPT-6.2 Astra | max · vitesse non renseignée | non renseignée | — |
| Révision | GPT-6.3 Astra | max · standard | 12/12/2026 | [voir le diff](https://github.com/knoel99/corriges-concours/commit/0937e5c0c4bed877aa9fb66566ec9b6ec91dfdfa#diff-74ff3958613b26e2ea347d3ad7a6256d487d9822d3e8b50f98df7b14065de818) |
| Révision | Claude Fable 5.2 | max · standard | 20/12/2026 | [voir le diff](https://github.com/knoel99/corriges-concours/commit/ddc64a9ece96e61cf13db56131811aa0f1d30318#diff-74ff3958613b26e2ea347d3ad7a6256d487d9822d3e8b50f98df7b14065de818) |

## Présentation du sujet

Pour analyser un cristal, il faut pouvoir l'orienter sans perdre la maîtrise de sa position dans le faisceau de rayons X. Le SmarGon possède six degrés de liberté. Le sujet se concentre sur une difficulté de conception : **deux translations motorisées doivent commander à la fois une abscisse $x_E$ et un angle $\theta$**. La même technologie d'actionneur doit aussi permettre deux usages : faire un petit pas précis, ou accumuler des pas pour aller vite.

- **Q1–Q4 · Relier composants, mouvements et exigences** — Chaîne de puissance, graphe des liaisons, hyperstatisme.
- **Q5–Q11 · Dimensionner les deux axes** — Fermeture géométrique, isolements en statique, enveloppes de course et d'effort.
- **Q12–Q20 · Construire le modèle de connaissance** — Inertie ramenée, conversion électro-mécanique, schémas-blocs.
- **Q21–Q29 · Exploiter le transfert** — Pôles, valeur finale, Bode réel et asymptotique.
- **Q30–Q33 · Vérifier le service rendu** — Vitesse nette d'approche et réponse indicielle angulaire.

**Organisation possible des 4 heures, sans calculatrice :** 1 h 35 jusqu'à la masse équivalente, 1 h 10 pour les équations dynamiques et l'analyse des pôles, 45 min pour la précision linéaire et l'étude fréquentielle, 30 min pour les chronogrammes et la relecture. Même si la fermeture géométrique résiste, Q8, Q12, Q18 et le calcul de valeur finale restent abordables indépendamment.

## 2. Modélisation des chaînes fonctionnelles

Il s'agit d'identifier les organes qui acheminent la puissance jusqu'au mouvement de l'échantillon, et non de reconstituer toute la commande du robot.

### Q1
> [!INDICATION]
> Partir de l'alimentation et suivre le flux d'énergie. À quel endroit change-t-il de nature ? À quel endroit le mouvement change-t-il de forme ?

#### Solution

Dans l'annexe 2, le secteur (230 V, 50 Hz) fournit la puissance électrique disponible. L'organe de commande envoie ses ordres à la carte de conditionnement, premier des quatre blocs à remplir.

1. **Distribuer** la puissance électrique par la carte de conditionnement.
2. **Convertir** la puissance distribuée en puissance mécanique de translation par les deux actionneurs piézo-électriques.
3. **Transmettre** cette puissance par la structure terminale à barres pour obtenir la puissance mécanique de rotation de l'axe étudié.
4. **Agir** sur l'échantillon par son support. En sortie, l'échantillon est orienté à l'angle demandé.

On peut annoter les flèches par $(u,i)$, puis $(F,\dot\lambda)$, puis, pour la rotation étudiée, par le couple et $\dot\theta$. La rotation est produite **à partir du mouvement relatif des deux coulisseaux**.

> [!METHODE]
> L'ordre reçu par une électronique de puissance est de l'information. La tension et le courant qu'elle délivre à l'actionneur appartiennent à la chaîne de puissance.

## 3. Validation de la structure parallèle

On passe de la chaîne fonctionnelle au modèle des solides. La question de comptage porte sur l'espace, même si les mouvements utiles se voient dans un plan.

### Q2
> [!INDICATION]
> Suivre deux chemins à partir du bâti : l'un arrive à la pièce porteuse en passant par la bielle, l'autre en passant par le point $C$.

#### Solution

Le bâti est 1. Les coordonnées de $A$ et de $C$ montrent que 2 et 4 coulissent parallèlement à $\vec x$ par rapport à 1. La bielle 3 relie le coulisseau 2 à la pièce 5. Sur la figure 4, distinguer les deux centres de liaison à chaque extrémité des axes portés par 5.

- **1–2** — Glissière de direction $\vec x$. Le point $A$ se déplace sur la droite $y=e$.
- **2–3** — Pivot d'axe $(A,\vec z)$.
- **3–5** — Deux liaisons sphériques (rotules) en parallèle de centres $B_1$ et $B_2$, avec $(B_1B_2)$ parallèle à $\vec z$.
- **5–4** — Deux liaisons sphériques en parallèle de centres $C_1$ et $C_2$, avec $(C_1C_2)$ parallèle à $\vec z$.
- **4–1** — Glissière de direction $\vec x$. Le point $C$ se déplace sur $(O,\vec x)$.

Tracer deux arêtes en parallèle entre 3 et 5, et deux entre 5 et 4. Le graphe à cinq sommets et sept arêtes comporte **trois boucles indépendantes**. Chaque paire de sphériques fixe deux points communs aux deux solides, laissant la seule rotation autour de la droite des centres. On retrouve ainsi les deux pivots équivalents de la figure 5.

### Q3
> [!INDICATION]
> Compter les contraintes qu'imposerait chaque liaison prise isolément, puis les comparer au nombre de contraintes indépendantes nécessaire pour laisser les mobilités du mécanisme.

#### Solution

Sans liaison, les quatre solides mobiles auraient $6\times4=24$ degrés de liberté spatiaux. Les deux translations indépendantes fixent la position de $A$ et de l'axe $(C_1C_2)$. La bielle de longueur imposée détermine alors l'orientation de 5, à la branche d'assemblage près. En configuration régulière, il reste **deux mobilités utiles et aucune mobilité interne**.

Il suffit donc de $24-2=22$ contraintes indépendantes. Les deux glissières et le pivot en $A$ imposent chacun cinq contraintes. Chaque sphérique en impose trois. Le nombre total d'équations de contrainte vaut $3\times5+4\times3=27$. L'excédent est

$$\boxed{h=27-22=5.}$$

> [!PIEGE]
> Deux sphériques en parallèle sont équivalentes à un pivot pour le mouvement. Elles apportent ensemble six inconnues d'effort, contre cinq pour le pivot. Le calcul sur les pivots équivalents donnerait $h=3$ en omettant deux redondances.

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

Notons $\delta(\theta)=\lambda_4-\lambda_2$ sur la branche étudiée, $g(\theta)=\overrightarrow{CE}\cdot\vec x$ et $v(\theta)=\overrightarrow{CE}\cdot\vec y$. La géométrie de la pièce 5 donne $x_E=\lambda_4+g(\theta)$.

Puisque $\overrightarrow{CE}$ est attaché à 5, sa dérivée par rapport à $\theta$ est $\vec z\times\overrightarrow{CE}$ : ainsi $g'=-v$.

**Mouvement 1.** L'orientation ne change pas. Ni $g$ ni la distance algébrique entre les coulisseaux ne changent. Pour augmenter $x_E$, il faut **augmenter $\lambda_4$ et $\lambda_2$ de la même quantité**.

**Mouvement 2.** La dérivation à $x_E$ constant donne

$$
\begin{aligned}
\dot\lambda_4&=v\dot\theta,\\
\dot\lambda_2&=(v-\delta')\dot\theta.
\end{aligned}
$$

Sur la figure 5, $C$ et $E$ sont sur la même horizontale, donc $v=0$.

Les composantes $X,Y$ de $\overrightarrow{CB}$ sont positives et la bielle descend vers la droite. Ainsi $\tan\alpha<0$ et la fermeture de Q6 donne $\delta'=Y-X\tan\alpha>0$. Pour $\dot\theta>0$, l'écart doit augmenter alors que 4 est instantanément immobile.

$$
\begin{array}{c|cc}
\text{Cases à cocher}&\text{Mouvement 1}&\text{Mouvement 2}\\ \hline
\dot\lambda_2 & >0 & <0\\
\dot\lambda_4 & >0 & =0
\end{array}
$$

L'arrêt de 4 vaut dans la position dessinée. Au cours d'une rotation finie, $E$ change de hauteur par rapport à $C$. Le point $E$ étant à droite de $C$, on a $g>0$. Avec $v'=g$, il vient $g''=-g<0$ : la projection $g$ est maximale dans cette position. L'abscisse $\lambda_4=x_E-g$ n'augmente donc qu'au second ordre, alors que 2 recule au premier ordre.

### Q6
> [!INDICATION]
> Exprimer $\overrightarrow{OB}$ une fois en passant par $A$, une fois en passant par $C$.

> [!INDICATION]
> La direction de la bielle est inconnue, mais sa longueur est connue. Chercher une opération sur les deux projections qui fasse disparaître $\alpha$.

#### Solution

Écrivons la fermeture :

$$
\lambda_2\vec x+e\vec y+l_3\vec x_3
=\lambda_4\vec x+b\vec x_5+c\vec y_5.
$$

Les composantes de $\vec x_5$ sont $(\cos\theta,\sin\theta)$ ; celles de $\vec y_5$ sont $(-\sin\theta,\cos\theta)$. Les composantes de $\overrightarrow{CB}$ sont donc

$$
\begin{aligned}
X(\theta)&=b\cos\theta-c\sin\theta,\\
Y(\theta)&=b\sin\theta+c\cos\theta .
\end{aligned}
$$

Les projections de $\overrightarrow{AB}$ sur la base fixe sont :

$$
\begin{aligned}
l_3\cos\alpha&=\Delta\lambda+X,\\
l_3\sin\alpha&=Y-e.
\end{aligned}
$$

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

L'annexe 1 demande de couvrir $0<x_E<9\ \mathrm{cm}$ et $-90^\circ<\theta<0^\circ$. La translation commune mobilise donc **90 mm sur chaque axe**.

La figure 6 donne environ $50\ \mathrm{mm}$ pour $\theta=-\pi/2$ et $88\ \mathrm{mm}$ pour $\theta=0$. Le débattement différentiel est **$88-50=38\ \mathrm{mm}$**.

Pour un premier dimensionnement, prolongeons le mouvement instantané de Q5 en négligeant la variation de $g$. La translation déplace les deux coulisseaux et la rotation est obtenue en agissant sur 2 seul. Pour que les deux réglages soient disponibles indépendamment, 2 doit pouvoir passer de la position d'abscisse maximale et d'écart minimal à celle d'abscisse minimale et d'écart maximal. Les courses s'ajoutent sur cet axe.

- **Axe 4** — La course de $90\ \mathrm{mm}$ est couverte par les CLS 32, CLS 52 et CLS 92.
- **Axe 2** — La course de $(90+38)\ \mathrm{mm}=128\ \mathrm{mm}$ requiert le CLS 92.

Les SLC 17 et SLC 24 sont limités à 12 et 54 mm. Les 102 et 123 mm des CLS 32 et CLS 52 suffisent à la translation seule. **Le CLS 92 (160 mm) est le seul choix commun dans cette approximation.**

**Portée de l'approximation.** L'immobilité instantanée de 4 en Q5 ne garantit pas son immobilité sur un quart de tour. Pour chaque position spécifiée, les consignes individuelles sont

$$
\begin{aligned}
\lambda_4(x_E,\theta)&=x_E-g(\theta),\\
\lambda_2(x_E,\theta)&=x_E-g(\theta)-\delta(\theta).
\end{aligned}
$$

La course nécessaire de chaque actionneur est l'étendue de sa consigne sur l'ensemble des positions à atteindre. Sur le rectangle demandé, notons $L_x=90\ \mathrm{mm}$ et $\operatorname{osc}(q)=\max_\theta q-\min_\theta q$ sur la plage angulaire, limites comprises. Alors

$$
\begin{aligned}
L_4&=L_x+\operatorname{osc}(g),\\
L_2&=L_x+\operatorname{osc}(g+\delta).
\end{aligned}
$$

On peut préciser la limite du calcul. Écrivons $\overrightarrow{CE}=u\vec x_5+w\vec y_5$. Si $u\geq w$, comme le suggère la figure 5, alors $g(0)=u\geq g(-\pi/2)=w$. Entre les deux orientations extrêmes, la variation de $g+\delta$ est alors au moins égale à $38\ \mathrm{mm}$. La course de 2 vaut donc au moins $128\ \mathrm{mm}$.

Avec le CLS 92 il reste $160-90=70\ \mathrm{mm}$ pour chacune des deux étendues. Il suffit par exemple que $\operatorname{osc}(g)\leq32\ \mathrm{mm}$, car l'étendue d'une somme est au plus la somme des étendues. Le sujet ne cote pas la position de $E$ sur 5, ce qui empêche de certifier les courses exactes sur tout le domaine.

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

Le solide isolé est 5. Il reçoit la réaction de 4 en $C$, l'action de 3 en $B$ et le poids en $G_5$. L'action en $B$ est **$-X_{53}\vec x_3$** par action-réaction.

Le moment autour de $(C,\vec z)$ de l'effort en $B$ s'obtient par le déterminant plan :

$$M_{C,z}(3\to5)=X_{53}(Y\cos\alpha-X\sin\alpha).$$

En remplaçant $X,Y$ par leurs expressions, le coefficient de $X_{53}$ est

$$D=b\sin(\theta-\alpha)+c\cos(\theta-\alpha).$$

L'abscisse de $G_5$ par rapport à $C$ est $d\cos\theta-(c/2)\sin\theta$. Le poids est vertical vers le bas, donc son moment algébrique est l'opposé du produit de $P$ par cette abscisse. La réaction en $C$ a un moment nul sur l'axe du pivot. Le **théorème du moment statique sur $(C,\vec z)$** donne donc

$$X_{53}D-P\left(d\cos\theta-\tfrac c2\sin\theta\right)=0.$$

En isolant la composante recherchée, on obtient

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

Sur la figure 7, l'effort est négatif dans toute la plage étudiée. Le **minimum algébrique** se situe vers $\Delta\lambda=68\ \mathrm{mm}$ et vaut environ $-6{,}4\ \mathrm N$. L'actionneur doit donc supporter **$F_*=\max |F|\simeq6{,}4\ \mathrm N$**.

On compare cet effort aux capacités de l'annexe 3.

$$
\begin{array}{c|ccccc}
\text{Référence} &\text{SLC 17}&\text{SLC 24}&\text{CLS 32}&\text{CLS 52}&\text{CLS 92}\\ \hline
\text{Force (N)} &3{,}5&5{,}5&7&10{,}5&16
\end{array}
$$

Puisque $5{,}5<6{,}4<7$, les **CLS 32, CLS 52 et CLS 92** vérifient le critère d'effort de l'exigence 1.1. En croisant avec le dimensionnement de Q7 pour une référence commune, on retient **le CLS 92**.

## 5. Validation des exigences de stabilité et de précision

### 5.1. Vérification de l'exigence de stabilité

Le déplacement élémentaire d'une céramique sous tension est l'objet du modèle dynamique. La pesanteur, importante pour le maintien statique précédent, est négligée pour l'étude du petit déplacement. Il faut d'abord déterminer quelle inertie l'actionneur « voit » dans sa direction de translation.

### 5.2. Détermination de la masse équivalente

### Q12
> [!INDICATION]
> Associer à chaque élément de masse son symétrique par rapport au plan donné. Quels produits de deux coordonnées changent de signe ?

#### Solution

En coordonnées centrées en $G_5$, la réflexion par rapport au plan $(\vec x_5,\vec y_5)$ envoie $(x,y,z)$ sur $(x,y,-z)$ sans changer la répartition de masse.

Les termes en $xz$ et $yz$ s'annulent donc dans l'intégration. Le produit $xy$, lui, ne change pas de signe.

La matrice simplifiée est

$$
I(G_5,5)=
\begin{pmatrix}
A_5&-F_5&0\\
-F_5&B_5&0\\
0&0&C_5
\end{pmatrix}_{(\vec x_5,\vec y_5,\vec z)}.
$$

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

La figure 6 est graduée en millimètres et en radians. La tangente au point $(88\ \mathrm{mm},0)$ passe approximativement par $(68\ \mathrm{mm},-0{,}62\ \mathrm{rad})$. Tracer le triangle rectangle de base $20\ \mathrm{mm}$ et de hauteur $0{,}62\ \mathrm{rad}$.

$$
\begin{aligned}
K_c&\simeq\frac{0-(-0{,}62)}{88-68}\ \mathrm{rad\,mm^{-1}}\\
&\simeq0{,}031\ \mathrm{rad\,mm^{-1}}\\
&\simeq31\ \mathrm{rad\,m^{-1}}.
\end{aligned}
$$

On peut contrôler la construction analytiquement. D'après Q6, la dérivée de $\Delta\lambda$ par rapport à $\theta$ est $Y-X\tan\alpha$. Pour $\theta=0$, $X=b$ et $Y=c$. En inversant la pente, on obtient

$$\boxed{K_c=\frac{1}{c-b\tan\alpha_0}.}$$

La relation $\theta=K_c\Delta\lambda$ écrite dans la suite du sujet suppose que l'entrée a été recentrée. Le zéro de l'angle correspond à $\Delta\lambda_0\simeq88\ \mathrm{mm}$ sur le graphique.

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

Les relations $i_M=k_i\dot\lambda$ et $F=k_i e$ ne contiennent pas la tension de commande $u_m$. La figure 8 montre une résistance $R$ en série entre la source et le port de conversion, avec une capacité $C$ aux bornes de ce port. La loi des nœuds et la loi des mailles donnent successivement

$$
\begin{aligned}
i_R&=i_C+i_M=C\dot e+i_M,\\
u_m&=e+Ri_R.
\end{aligned}
$$

En remplaçant $e$ par $F/k_i$ et $i_M$ par $k_i\dot\lambda$, on trouve

$$u_m=\frac{F}{k_i}+\frac{RC}{k_i}\dot F+Rk_i\dot\lambda.$$

Pour cette topologie, les trois coefficients demandés sont

$$
\begin{aligned}
a_0&=\frac{1}{k_i},\\
a_1&=\frac{RC}{k_i},\\
a_2&=Rk_i.
\end{aligned}
$$

Le terme en $\dot F$ provient de la capacité, celui en $\dot\lambda$ de la chute de tension créée par le courant de conversion.

### Q17
> [!INDICATION]
> En variables de Laplace, regrouper les termes en $F(p)$. Identifier ce qu'il faut soustraire de la tension de commande avant le bloc qui délivre la force.

#### Solution

Les conditions initiales sont nulles, donc les dérivées deviennent des multiplications par $p$. En notant $V(p)=p\Lambda(p)$ la vitesse, l'équation électrique s'écrit

$$F(p)=\frac{U_m(p)-a_2V(p)}{a_0+a_1p}.$$

Le schéma de la page 7 du document-réponse prélève le signal $V(p)$ avant l'intégration qui fournit la position.

1. **Bloc 1, tension corrigée → force.** Son transfert est $1/(a_0+a_1p)=k_i/(1+RCp)$.
2. **Bloc 2, vitesse → tension.** Le gain $a_2=Rk_i$ est raccordé à l'entrée négative du premier sommateur.

### Q18
> [!INDICATION]
> Faire le bilan des forces sur la masse, en choisissant l'axe positif dans le sens du déplacement $\lambda$.

#### Solution

Le système isolé est **la masse équivalente de la chaîne de transmission**. On travaille dans le référentiel du bâti, supposé galiléen. Le poids et la réaction de la glissière parfaite n'ont pas de composante suivant l'axe horizontal. L'effort de l'actionneur est compté positivement, le ressort s'oppose au déplacement et l'amortisseur à la vitesse.

Le théorème de la résultante dynamique projeté sur l'axe donne

$$M_{\rm eq}\ddot\lambda=F-k\lambda-\eta\dot\lambda.$$

En regroupant les termes de mouvement à gauche :

$$\boxed{M_{\rm eq}\ddot\lambda+\eta\dot\lambda+k\lambda=F.}$$

À l'arrêt stabilisé, cette équation redonne $k\lambda=F$ ; c'est un contrôle utile des signes.

### Q19
> [!INDICATION]
> Repérer le signal qui repart vers le deuxième sommateur. Comment retrouver à partir de ce signal les deux efforts résistants de Q18 ?

#### Solution

Posons $M=M_{\rm eq}$. Le retour du bloc 3 part de la vitesse $V$. L'effort visqueux vaut $-\eta V$ et celui du ressort $-k\Lambda=-kV/p$. L'équation de Q18 devient

$$MpV(p)=F(p)-\left(\eta+\frac{k}{p}\right)V(p).$$

Le deuxième sommateur fournit la force nette. Il faut ensuite obtenir la vitesse, puis la position.

- **Bloc 3** — La vitesse donne l'effort à retrancher par le transfert $\eta+k/p$.
- **Bloc 4** — La force nette donne la vitesse par le transfert $1/(Mp)$.
- **Bloc 5** — La vitesse donne le déplacement par l'intégrateur $1/p$.

On vérifie que la boucle mécanique donne bien $F=(Mp+\eta+k/p)V$ sans avoir à dériver la position.

> [!PIEGE]
> Le signe moins est déjà porté par le sommateur. Il faut donc additionner les deux contributions dans le bloc 3.

### Q20
> [!INDICATION]
> Il y a deux équations et une grandeur intermédiaire, la force. L'éliminer avant de développer le polynôme.

> [!INDICATION]
> Pour normaliser un dénominateur, diviser numérateur **et** dénominateur par son terme constant.

#### Solution

Écrivons les deux relations avec la même force :

$$
\begin{aligned}
F(p)&=(Mp^2+\eta p+k)\Lambda(p),\\
U_m(p)&=(a_0+a_1p)F(p)+a_2p\Lambda(p).
\end{aligned}
$$

Le transfert vaut donc d'abord

$$H(p)=\frac{1}{(a_0+a_1p)(Mp^2+\eta p+k)+a_2p}.$$

Dans le dénominateur, le terme constant vaut $a_0k$, celui de degré trois $a_1M$. En collectant les deux degrés intermédiaires et en normalisant, on trouve

$$\boxed{H(p)=\frac{\dfrac{1}{a_0k}}{1+\dfrac{a_0\eta+a_1k+a_2}{a_0k}p+\dfrac{a_0M+a_1\eta}{a_0k}p^2+\dfrac{a_1M}{a_0k}p^3}.}$$

Vérifications : le modèle est d'ordre trois, son gain statique est $1/(a_0k)=k_i/k$, et la vitesse ramenée dans le circuit électrique contribue au coefficient de $p$. Multiplier simplement un transfert électrique et un transfert mécanique **sans** ce couplage ferait perdre le terme $a_2p$.

### Q21
> [!INDICATION]
> Distinguer l'abscisse, qui règle la décroissance, et l'ordonnée, associée à l'oscillation. Pour un modèle à coefficients réels, que sait-on d'un pôle non réel ?

#### Solution

Sur la figure 9, une grande division vaut $500\ \mathrm{s^{-1}}$ sur chacun des axes. Le point $p_1$ est sur l'axe réel, un peu à droite de $-3500$. Les deux autres points ont la même abscisse, voisine de $-1500$, et leurs ordonnées sont opposées. On lit approximativement

$$
\begin{aligned}
p_1&\simeq-3{,}43\times10^3\ \mathrm{s^{-1}},\\
p_2&\simeq(-1{,}48+j\,1{,}94)\times10^3\ \mathrm{s^{-1}},\\
p_3&\simeq(-1{,}48-j\,1{,}94)\times10^3\ \mathrm{s^{-1}}.
\end{aligned}
$$

**Le pôle réel comme la paire complexe se trouvent dans le demi-plan gauche ouvert.** Toutes les contributions libres décroissent ; les pôles non réels produisent des oscillations amorties. L'exigence de stabilité 1.2.4 est satisfaite par le modèle.

### 5.4. Vérification de l'exigence 1.2.1 a du cahier des charges

L'échelon de tension sert à calculer le déplacement **une fois le transitoire terminé**. Il n'est pas nécessaire de déterminer toute la réponse temporelle pour obtenir ce déplacement.

### Q22
> [!INDICATION]
> Construire un facteur de terme constant 1 pour chaque pôle. Multiplier ensemble les deux facteurs conjugués, puis comparer au second ordre canonique.

#### Solution

Un facteur normalisé de racine $p_i$ est $1-p/p_i$. Le facteur réel $1-p/p_1$ s'identifie à $1+\tau p$. Les deux autres donnent

$$
\left(1-\frac{p}{p_2}\right)\left(1-\frac{p}{p_3}\right)
=1-\frac{p_2+p_3}{p_2p_3}p+\frac{p^2}{p_2p_3}.
$$

Comme $p_3=\overline{p_2}$, le produit $p_2p_3$ est réel positif. D'après Q21, la somme $p_2+p_3=2\Re(p_2)$ est réelle négative. Par identification,

$$
\begin{aligned}
\tau&=-\frac{1}{p_1},\\
\omega_0&=\sqrt{p_2p_3},\\
\xi&=-\frac{p_2+p_3}{2\sqrt{p_2p_3}}.
\end{aligned}
$$

On retrouve exactement la forme demandée :

$$\boxed{H(p)=\frac{H_0}{(1+\tau p)\left(1+\dfrac{2\xi}{\omega_0}p+\dfrac{p^2}{\omega_0^2}\right)}.}$$

> [!METHODE]
> Sur le plan complexe, $\omega_0$ est la **distance à l'origine** d'un pôle de la paire. La valeur absolue de son ordonnée est la pulsation amortie ; ce n'est pas rigoureusement $\omega_0$.

### Q23
> [!INDICATION]
> Comparer les temps de décroissance pour le transitoire et l'effet de chaque facteur dans la bande de fréquences que l'on veut utiliser.

#### Solution

Une suppression de facteur doit être motivée pour un usage donné. Il n'y a ici aucune annulation exacte pôle-zéro. Le mode réel décroît comme $e^{-t/\tau}$, la paire comme $e^{-\xi\omega_0t}$ pour son enveloppe. Les temps caractéristiques sont

$$
\begin{aligned}
T_{\text{réel}}&=\frac{1}{|p_1|}\simeq0{,}29\ \mathrm{ms},\\
T_{\text{paire}}&=\frac{1}{|\Re(p_2)|}\simeq0{,}68\ \mathrm{ms}.
\end{aligned}
$$

Un facteur voisin de deux n'établit pas une séparation nette. Les deux modes contribuent donc au transitoire à des échelles de temps comparables.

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

Le sujet impose à partir de 5.5 de nouvelles valeurs numériques. Le gain $H_0=0{,}3\ \mu\mathrm m\,\mathrm V^{-1}$ remplace les $0{,}25\ \mu\mathrm m\,\mathrm V^{-1}$ de Q25.

De même, la figure 9 et les formules de Q22 donneraient $\omega_0\simeq2{,}44\times10^3\ \mathrm{rad\,s^{-1}}$ et $\xi\simeq0{,}61$. Pour l'étude fréquentielle on utilise bien $\omega_0=2\times10^4\ \mathrm{rad\,s^{-1}}$ et $\xi=0{,}08$, comme demandé.

### Q26
> [!INDICATION]
> Décomposer le diagramme en un gain constant, un passe-bas du premier ordre et un passe-bas du deuxième ordre. Classer leurs cassures avant d'additionner les pentes.

#### Solution

Les deux pulsations de cassure sont

$$
\begin{aligned}
\omega_1&=\frac1{0{,}3\times10^{-3}}\simeq3{,}3\times10^3\ \mathrm{rad\,s^{-1}},\\
\omega_0&=2\times10^4\ \mathrm{rad\,s^{-1}}.
\end{aligned}
$$

Le gain numérique dépend de l'unité du déplacement. Prenons la sortie en micromètres et l'entrée en volts, comme pour $H_0$. On part du niveau $G_0=20\log_{10}(0{,}3)\simeq-10{,}5$ dB. Le diagramme asymptotique de **gain** se trace ainsi :

1. Horizontale à $G_0$ jusqu'à $\omega_1$.
2. Droite de pente $-20$ dB/décade jusqu'à $\omega_0$. Comme $\omega_0/\omega_1=6$, on arrive au niveau $G_0-20\log_{10}6\simeq-26$ dB.
3. À partir de $\omega_0$, pente totale $-20-40=-60$ dB/décade.

Avec une graduation référencée à $1\ \mathrm m\,\mathrm V^{-1}$, tout le gain serait décalé de $-120$ dB, sans autre modification.

Pour la **phase asymptotique en paliers**, les niveaux successifs sont $0^\circ$, $-90^\circ$ et $-270^\circ$, avec transitions à $\omega_1$ et $\omega_0$.

Les deux diagrammes partagent le même axe logarithmique de pulsation.

```text
  Gain (dB)
  −10,5 ────────●   0 dB/décade
                  · · · ·   −20 dB/décade
    −26                   · ●
                              ╲
                                ╲
                                  ╲   −60 dB/décade
                                    ╲
    −68                               ●
                                        ╲
                                          ╲
                                            ╲
                                              ╲
                                                ╲
                                                  ╲
                                                    ╲
   −128                                               ●

  Phase (°)
      0 ────────┐
    −90         └───────────┐
                            │
   −270                     └─────────────────────────
        ┬───────┬──────┬────┬─────────┬───────────────┬─→ ω (rad/s)
        10³     ω₁    10⁴   ω₀       10⁵             10⁶
```

Si on utilise la convention des raccordements obliques sur deux décades, les deux transitions se recouvrent. Les pentes de phase s'additionnent dans cette zone.

$$
\begin{array}{c|r}
\text{Pulsation en }\mathrm{rad\,s^{-1}}&\text{Pente en degrés par décade}\\ \hline
\omega<3{,}3\times10^2 & 0\\
3{,}3\times10^2<\omega<2\times10^3 & -45\\
2\times10^3<\omega<3{,}3\times10^4 & -135\\
3{,}3\times10^4<\omega<2\times10^5 & -90\\
\omega>2\times10^5 & 0
\end{array}
$$

> [!PIEGE]
> Ces tracés sont asymptotiques. Pour un facteur quadratique très peu amorti, lire l'ordonnée de sa résonance sur l'asymptote de gain conduit à une forte erreur.

### Q27
> [!INDICATION]
> Sur la figure 12, chercher le maximum de gain dans la plage indiquée. Vérifier le facteur multiplicatif porté sur l'axe des abscisses.

> [!INDICATION]
> Une fois l'ordonnée en décibels connue, revenir à un rapport d'amplitudes avant de multiplier par la tension.

#### Solution

Posons $r=\omega/\omega_0$. Le module du transfert est

$$|H(j\omega)|=\frac{H_0}{\sqrt{1+(\tau\omega)^2}\sqrt{(1-r^2)^2+4\xi^2r^2}}.$$

Sur la figure 12, l'abscisse du maximum est voisine de $1{,}97$ avec un facteur $10^4$. Le gain y est d'environ $-10{,}1$ dB. Pour contrôler cette lecture à partir du modèle, on peut poser $x=r^2$ et minimiser, dans la zone du pic, le polynôme

$$D(x)=(1+36x)\big[(1-x)^2+4\xi^2x\big],$$

car $(\tau\omega_0)^2=36$. L'annulation de $D'$ donne au minimum proche de $x=1$ la valeur $x\simeq0{,}974$. Ainsi

$$\omega_R\simeq0{,}987\omega_0\simeq1{,}97\times10^4\ \mathrm{rad\,s^{-1}}.$$

À la précision d'un diagramme, retenir **$2\times10^4\ \mathrm{rad\,s^{-1}}$**. Au pic, le module vaut environ $0{,}31\ \mu\mathrm m\,\mathrm V^{-1}$, soit $-10$ dB à la précision de lecture. Pour une composante harmonique d'amplitude 10 V, le calcul avec les décibels est

$$\widehat\lambda_R\simeq10\times10^{-10/20}\ \mu\mathrm m=\sqrt{10}\ \mu\mathrm m.$$

**L'amplitude harmonique est donc voisine de $3\ \mu\mathrm m$** (environ $3{,}1\ \mu\mathrm m$ avec le module calculé).

> [!METHODE]
> Un Bode décrit la réponse à une sinusoïde. Pour une commande périodique non sinusoïdale, chaque harmonique de tension est multipliée par son propre gain et déphasée. L'amplitude crête de la réponse complète n'est pas en général le produit de l'amplitude crête de la commande par le gain de la fondamentale.

**Cas de la figure 11.** Les 10 V représentent la hauteur de la dent de scie. Pour isoler la composante de pulsation $\omega_R=2\pi/T$, on projette la rampe $u_m(t)=U_0t/T$ sur le cosinus et le sinus de cette pulsation. Les deux fonctions sont orthogonales sur une période et chacune a pour carré moyen $1/2$. Une intégration par parties donne

$$
\begin{aligned}
\frac{2}{T}\int_0^T u_m(t)\cos(\omega_Rt)\,\mathrm dt&=0,\\
\frac{2}{T}\int_0^T u_m(t)\sin(\omega_Rt)\,\mathrm dt&=-\frac{U_0}{\pi}.
\end{aligned}
$$

La fondamentale du déplacement a donc pour amplitude $U_0|H(j\omega_R)|/\pi\simeq1{,}0\ \mu\mathrm m$. Le rapport de Q28 s'applique aussi aux fondamentales des deux rampes de même hauteur.

### Q28
> [!INDICATION]
> Comparer deux sorties pour la même amplitude d'entrée. Sur une échelle en décibels, quelle opération représente le rapport de deux gains ?

#### Solution

À $\omega=10^4\ \mathrm{rad\,s^{-1}}$, la première racine du dénominateur du module vaut $\sqrt{10}$. Pour le facteur quadratique, $r=1/2$, donc $1-r^2=3/4$ et $2\xi r=0{,}08$. Le gain linéaire vaut

$$
|H(j10^4)|=\frac{0{,}3}{\sqrt{10}\sqrt{(3/4)^2+0{,}08^2}}\ \mu\mathrm m\,\mathrm V^{-1}
\simeq0{,}126\ \mu\mathrm m\,\mathrm V^{-1}.
$$

Soit environ $-18$ dB, contre $-10$ dB à la résonance. L'écart est de **8 dB**. Le facteur d'amplitude correspondant est

$$\boxed{10^{8/20}=\sqrt[5]{100}\simeq2{,}5.}$$

Il s'agit d'un facteur sur le déplacement harmonique à tension égale, non d'un facteur sur la fréquence ni directement sur la vitesse moyenne du coulisseau.

### Q29
> [!INDICATION]
> Relever dans l'annexe 1 la condition sur la pulsation et l'unité du seuil de sensibilité. Garder assez de chiffres pour tester l'inégalité stricte.

#### Solution

La pulsation de résonance dépasse $10^4\ \mathrm{rad\,s^{-1}}$ et correspond à environ $3{,}1$ kHz. L'exigence 1.2.2 d porte sur le déplacement par volt. Au pic, on obtient **$0{,}31\ \mu\mathrm m\,\mathrm V^{-1}$**, au-dessus des **$0{,}3\ \mu\mathrm m\,\mathrm V^{-1}$** exigés.

Une vérification sans calculatrice évite l'ambiguïté de l'arrondi $\sqrt{10}\simeq3$. Le maximum est au moins égal au module à $\omega_0$. À cette pulsation, $r=1$ et $\tau\omega_0=6$, donc

$$|H(j\omega_0)|=\frac{0{,}3}{0{,}16\sqrt{37}}\ \mu\mathrm m\,\mathrm V^{-1}.$$

Le carré du dénominateur vaut $37\times(4/25)^2=592/625<1$. **L'exigence 1.2.2 d est donc vérifiée au point de pilotage choisi.** Elle ne l'est pas à toute pulsation supérieure à $10^4\ \mathrm{rad\,s^{-1}}$, comme le montre le creux de la figure 12.

## 6. Synthèse : validation des performances en précision et en rapidité

Les sorties des simulations sont maintenant des **angles de l'organe terminal**, déjà affectés par le gain cinématique. Il ne faut pas multiplier une deuxième fois les lectures angulaires par $K_c$.

### Première phase : mode d'approche « stick-slip »

### Q30
> [!INDICATION]
> Comparer le mouvement de la surface entraînante et celui du coulisseau. C'est leur vitesse **relative** qui distingue adhérence et glissement.

#### Solution

Sur un cycle de la figure 13, repérer la partie correspondant à l'avance lente de l'actionneur. L'effort de contact nécessaire pour entraîner le coulisseau reste compatible avec l'adhérence : il suit l'actionneur. Annoter **stick** sur cette phase d'entraînement.

Lors du changement rapide de vitesse et du retour, l'inertie empêche le coulisseau de suivre exactement la surface entraînante. Il y a déplacement relatif : annoter **slip** sur cette phase. Le coulisseau peut bouger un peu pendant le glissement ; il ne faut pas imposer que sa vitesse soit identiquement nulle. Ce qui crée un pas net est qu'il ne refait pas en arrière la totalité de son avance.

Sur la figure 13, les montées de la courbe rouge, accompagnées des impulsions de vitesse positive, correspondent au **stick**. Dans cette simulation, les paliers où la vitesse est nulle correspondent au **slip**. À la fin du tracé on peut placer les repères suivants, à quelques centièmes de milliseconde près.

- **2,47 à 2,63 ms** — Stick, la position augmente.
- **2,63 à 2,79 ms** — Slip, la position reste constante.
- **2,79 à 2,95 ms** — Stick, la position augmente.
- **2,95 à 3,00 ms** — Début du slip suivant, la position reste constante.

On reporte ces mêmes indications sur chaque montée et chaque palier, en suivant les transitions visibles dès le démarrage.

### Q31
> [!INDICATION]
> La grandeur utile en approche est la vitesse de progression de l'échantillon. Choisir deux points qui permettent de mesurer l'avance nette et non la vitesse d'une fraction de cycle.

#### Solution

Prendre en régime établi deux points de $\theta(t)$ séparés d'un nombre entier $n$ de périodes, par exemple juste avant deux débuts d'avance. La vitesse moyenne vaut

$$\boxed{\overline{\dot\theta}=\frac{\theta(t+nT)-\theta(t)}{nT}.}$$

C'est aussi l'intégrale de la courbe de vitesse sur cet intervalle divisée par $nT$. Si le graphe est en degrés et millisecondes, multiplier une pente en degrés par milliseconde par 1000 pour obtenir des degrés par seconde.

À la résonance $T=2\pi/\omega_R\simeq0{,}32\ \mathrm{ms}$. Au début, les pics de vitesse grandissent encore. Prenons donc deux points homologues des derniers paliers de la figure 13, vers $2{,}65$ et $2{,}97\ \mathrm{ms}$. Les angles lus sont voisins de $0{,}0421^\circ$ et $0{,}0484^\circ$.

$$
\begin{aligned}
\overline{\dot\theta}&\simeq\frac{0{,}0484-0{,}0421}{(2{,}97-2{,}65)\times10^{-3}}\ {}^\circ\,\mathrm{s^{-1}}\\
&\simeq20^\circ\,\mathrm{s^{-1}}.
\end{aligned}
$$

**La vitesse moyenne en régime établi est compatible avec les $20^\circ\,\mathrm{s^{-1}}$ de l'exigence 1.2.2 a**, à la précision du graphique.

> [!PIEGE]
> Le déplacement harmonique de Q27 n'est pas le pas net par période. Le glissement, et en particulier le recul pendant le retour, intervient dans le second mais pas dans le premier.

### Seconde phase : mode « scan »

### Q32
> [!INDICATION]
> Lire d'abord le plateau, puis construire une bande autour de lui. S'il y a plusieurs entrées dans la bande, laquelle prouve que le transitoire est terminé au sens demandé ?

> [!INDICATION]
> Vérifier le facteur d'échelle de l'axe vertical. Après le premier passage dans la bande, examiner notamment le creux qui suit la graduation de 1 ms.

#### Solution

**Valeur finale.** La figure 14 donne directement l'angle en degrés, avec un facteur $10^{-6}$. La position initiale est nulle. Les dernières oscillations se centrent autour de la graduation 6, d'où **$\theta_{\rm fin}\simeq6\times10^{-6}\,{}^\circ$**, soit **6 microdegrés**.

**Temps de réponse graphique.** Tracer deux horizontales distantes du plateau de $0{,}05|\theta_{\rm fin}-\theta(0)|$. En microdegrés, leurs ordonnées sont

$$
\begin{aligned}
0{,}95\times6&=5{,}7,\\
1{,}05\times6&=6{,}3.
\end{aligned}
$$

En partant de la droite, revenir au dernier franchissement de l'une de ces droites. Le creux vers $1{,}04\ \mathrm{ms}$ est encore sous la borne basse. La courbe rentre ensuite dans la bande par cette borne et y reste. En projetant l'intersection sur l'axe des temps, on lit **$t_{5\%}\simeq1{,}1\ \mathrm{ms}$**.

> [!PIEGE]
> Ni la première intersection avec le plateau ni la première entrée dans la bande ne définit le temps de réponse. Une oscillation peut faire ressortir la courbe. De même, $3\tau$ est un résultat de premier ordre, pas la formule du système de Q20.

### Q33
> [!INDICATION]
> Écrire séparément un test sur l'amplitude du pas angulaire et un test sur la durée. Vérifier les unités de chacun.

#### Solution

La précision demandée en 1.2.1 b est la finesse du pas obtenu pour un échelon de 10 V. Il faut comparer la variation angulaire entière au seuil de l'annexe 1.

- **1.2.1 b, pas angulaire.** Les 6 microdegrés lus sur la figure 14 sont strictement inférieurs aux 10 microdegrés exigés. La simulation affichée satisfait le critère.
- **1.2.1 c, temps de réponse à 5 %.** Comme $1{,}1\ \mathrm{ms}<1{,}2\ \mathrm{ms}$, le critère de rapidité est vérifié.

**Contrôle de l'échelle angulaire.** Le résultat graphique pose toutefois un problème de cohérence avec le modèle. Si seul 2 est actionné et 4 fixe, la variation angulaire est l'opposé de $K_c\,\delta\lambda_2$. Avec le gain de Q14 et les données de 5.5, la valeur absolue prévue est

$$
\begin{aligned}
|K_c|H_0U_0&\simeq31\times3\times10^{-6}\ \mathrm{rad}\\
&\simeq5{,}3\times10^{-3}\,{}^\circ.
\end{aligned}
$$

Même avec le pas de $2{,}5\ \mu\mathrm m$ de Q25, on trouverait environ $4{,}4\times10^{-3}\,{}^\circ$. Cet écart de près de trois ordres de grandeur avec la figure 14 dépasse l'incertitude de lecture. **La validation de 1.2.1 b repose sur la graduation publiée**, que le modèle à un seul coulisseau mobile ne permet pas de retrouver. Un facteur d'échelle constant ne change pas le temps de réponse relatif à 5 %.

## Bilan

Trois liens permettent de reconstruire l'essentiel du sujet :

1. **De la géométrie au dimensionnement.** La fermeture fournit $\Delta\lambda(\theta)$ ; la course se calcule sur chaque coordonnée d'actionneur et l'effort par équilibre des solides. Comparer ensuite des étendues et des maxima absolus aux capacités du catalogue.
2. **De la géométrie à la dynamique.** La dérivée locale donne $K_c$ ; le carré du rapport de vitesses ramène l'inertie de rotation à une masse en translation. Les bilans électrique et mécanique doivent ensuite être couplés, pas seulement mis en cascade.
3. **Du transfert à l'exigence.** Les parties réelles des pôles testent la stabilité ; $H(0)$ donne le pas stabilisé ; $|H(j\omega)|$ donne une sensibilité harmonique. Pour une vitesse nette de « stick-slip » ou un temps de réponse à 5 %, il faut revenir à la définition temporelle de la performance.

Les contrôles d'unités les plus utiles ici sont la conversion de la pente angulaire en radians par mètre, la référence choisie pour le gain en décibels, et le passage des millisecondes aux secondes pour une vitesse d'approche.
