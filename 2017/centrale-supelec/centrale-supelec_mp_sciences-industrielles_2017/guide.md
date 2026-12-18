# Centrale-Supélec MP — Sciences industrielles 2017 · Corrigé guidé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | GPT-6.2 Astra | max · vitesse non renseignée | non renseignée | — |

## Présentation du sujet

Comment un géomètre peut-il déplacer seul un prisme, s’arrêter à l’endroit voulu, puis déclencher une mesure fiable à distance ? Il faut distinguer trois tâches : déterminer les coordonnées à partir d’une visée, ne pas perdre le prisme lorsqu’il bouge et viser son centre avant de mesurer. Chacune fait intervenir une précision différente.

- **Parties I et II, Q1 à Q4** : projections, triangles semblables et incertitude de lecture. Le calcul décisif est un rapport d’incertitudes, pas seulement un calcul de dénivelé.
- **Partie III, Q5** : construction d’un rayon avec réfraction et réflexions. Le sens du rayon de retour se démontre indépendamment de sa position.
- **Partie IV, Q6 à Q26** : vérification de la transmission, dynamique des solides articulés, identification d’une machine à courant continu, puis précision et stabilité d’une boucle de position.

Sur les 4 h, on peut consacrer environ 35 min à la géométrie et à l’optique, 1 h 10 au dimensionnement et à la dynamique jusqu’à Q12, 50 min au moteur et à la chaîne numérique, et garder le reste pour l’asservissement et la relecture. Les questions de codeur et de hacheur sont accessibles indépendamment du calcul du moment dynamique. En cas de blocage en Q11 ou Q16, reprendre les équations données par l’énoncé pour aborder la fin.

Le document extrait conserve notamment les légendes et les calibres des essais, mais pas tous les traits des courbes. Le guide distingue une lecture effectivement disponible, une approximation justifiée par le texte et une valeur qu’il faudrait relever sur le document graphique.

## Partie I — Réalisation d’un levé topographique

**I.A — Présentation de l’étude.** Le repère du bâti est fixe, avec une verticale connue. Les mesures angulaires ne deviennent des coordonnées que si l’on sait à quel axe est attachée la ligne de visée.

**I.B — Grandeurs mesurées.** On tourne d’abord la fourche autour de la verticale, puis le bloc optique autour d’un axe emporté par la fourche.

### Q1
> [!INDICATION]
> À angles nuls, sur quel demi-axe se trouve la cible ? Utiliser ce cas pour choisir entre les formules usuelles de coordonnées sphériques.

> [!INDICATION]
> Exprimer la direction de visée dans la base 1 avant de projeter sa composante horizontale dans la base 0.

#### Solution

Pour dessiner chaque changement de base, regarder l’axe commun de face, orienté vers l’observateur. Voici la disposition pour des angles positifs aigus :

```text
Vue depuis +z0                  Vue depuis +x1
       y0 ↑   ↗ x1                     z1 ↑   ↗ y2
    y1 ↖  |  /                      z2 ↖  |  /
          O ───→ x0                       O ───→ y1
       arc x0 → x1 : φ                 arc y1 → y2 : θ
```

Dans la première vue, $\vec x_1$ s’obtient en tournant $\vec x_0$ de $\varphi$, et $\vec y_1$ en tournant $\vec y_0$ du même angle. Dans la seconde vue, $\vec y_2$ fait l’angle $\theta$ avec $\vec y_1$ vers $\vec z_1$. On lit
$$
\begin{aligned}
\vec y_1&=-\sin\varphi\,\vec x_0+\cos\varphi\,\vec y_0,\\
\vec y_2&=\cos\theta\,\vec y_1+\sin\theta\,\vec z_1.
\end{aligned}
$$
Il reste à multiplier par $D$, puisque la visée part de $O=O_0$ et que $\vec z_1=\vec z_0$. Les coordonnées sont
$$
\begin{pmatrix}x\\y\\z\end{pmatrix}
=D\begin{pmatrix}-\cos\theta\sin\varphi\\ \cos\theta\cos\varphi\\ \sin\theta\end{pmatrix}.
$$
À angles nuls, on retrouve bien $(0,D,0)$. À élévation constante, $x^2+y^2=D^2\cos^2\theta$ : c’est le carré de la portée horizontale.

> [!PIEGE]
> L’azimut repère la rotation de la fourche ; ce n’est pas ici l’angle allant de $\vec x_0$ à la projection horizontale du rayon. Recopier la formule sphérique avec un premier terme $D\cos\theta\cos\varphi$ changerait le zéro de la visée.

## Partie II — Levé topographique par pointage visuel sur une mire

La mire sert d’abord à mesurer une distance à partir d’une hauteur apparente. On incline ensuite la visée pour déterminer une différence d’altitude. Identifier le côté du triangle que représente chaque distance évite de confondre sinus et tangente.

### Q2
> [!INDICATION]
> Prolonger mentalement les deux rayons qui délimitent l’intervalle lu sur la mire. Comparer leur écart dans deux plans parallèles.

#### Solution

Le réticule, de hauteur utile $h$, est à la distance $d$ du sommet du faisceau représenté figure 3. Sur la mire, les mêmes directions délimitent un segment de hauteur $H$ à la distance $D$. Par similitude,
$$\frac{H}{h}=\frac{D}{d}.$$
L’éventuel retournement de l’image n’a pas d’effet sur ce rapport de longueurs. Le facteur de l’appareil est $d/h=100$ : un millimètre de hauteur lu représente donc dix centimètres de distance. Ici :
$$\boxed{D=\frac{d}{h}H=100\times0{,}226\ \mathrm m=22{,}6\ \mathrm m.}$$

### Q3
> [!INDICATION]
> Écrire la différence d’altitude entre le point visé et l’isocentre. Que devient la hauteur d’instrument lorsqu’on vise la même graduation sur la mire ?

> [!INDICATION]
> Nommer séparément la portée horizontale et la longueur du rayon incliné avant d’utiliser la trigonométrie.

#### Solution

Soient $z_S$ l’altitude du sol à la station et $z_M$ celle du sol sous la mire. Le rayon relie un point d’altitude $z_S+L_i$ à un point d’altitude $z_M+L_i$. Sa composante verticale est donc exactement le dénivelé algébrique $\delta=z_M-z_S$.

Si $D_h$ est la portée de la **visée horizontale de Q2**, le triangle formé lors de l’inclinaison donne
$$\delta=D_h\tan\theta_i.$$
Avec $D_h=22{,}6\ \mathrm m$ et $\theta_i=-4{,}723^\circ$, le sol à la mire est **plus bas d’environ $1{,}867\ \mathrm m$**.

La convention générale de la figure 2 utilise $D=OP$, distance **suivant le rayon**. Pour cette convention, la relation est $\delta=D\sin\theta_i$, et attribuer $22{,}6\ \mathrm m$ à cette distance inclinée donne $-1{,}861\ \mathrm m$. Il n’y a pas deux lois différentes : pour une même visée, $D_h=D\cos\theta_i$. L’ambiguïté ne porte que sur la longueur à laquelle on attribue la donnée numérique.

### Q4
> [!INDICATION]
> Le facteur reliant la lecture de mire à la distance est une constante. Commencer par supposer l’angle parfaitement connu : cette situation favorable suffit-elle ?

#### Solution

Le modèle est linéaire en $H$. L’incertitude absolue sur la distance vaut
$$\Delta D=100\times0{,}005\ \mathrm m=0{,}50\ \mathrm m.$$
À angle fixé, le dénivelé est proportionnel à la distance, que l’on utilise la portée horizontale ou la distance inclinée. La seule incertitude de lecture représente donc une fraction $0{,}50/22{,}6\simeq0{,}0221$ du dénivelé, soit **$2{,}21\,\%$**, au lieu de $0{,}01\,\%$ au maximum.

Pour chiffrer aussi l’effet de l’angle avec la portée horizontale, la différentielle est
$$\mathrm d\delta=\tan\theta_i\,\mathrm dD_h+D_h(1+\tan^2\theta_i)\,\mathrm d\theta_i.$$
La lecture de distance contribue pour environ $4{,}13\ \mathrm{cm}$. Une variation d’un pas angulaire entier de $0{,}001^\circ$ contribue pour environ $0{,}40\ \mathrm{mm}$, après conversion en radians. Même si l’on impute seulement un demi-pas à l’arrondi angulaire, le terme dû à la mire reste inchangé. La tolérance totale vaut environ $1{,}87\times10^{-4}\ \mathrm m$. **La lecture visuelle exclut à elle seule la garantie demandée.**

> [!METHODE]
> Pour réfuter une garantie, on peut identifier une seule contribution à l’incertitude qui dépasse le budget, même en supposant toutes les autres nulles. Cela évite d’avoir à faire une hypothèse statistique sur leur combinaison.

## Partie III — Levé topographique par pointage laser sur un prisme optique rétro-réfléchissant

Le verre change la direction du rayon à l’entrée et à la sortie. À l’intérieur, le modèle plan permet de traiter le coin de cube comme deux miroirs perpendiculaires.

### Q5
> [!INDICATION]
> Marquer une normale à chacune des surfaces successivement rencontrées. Ne pas mesurer les angles optiques à partir de la surface elle-même.

> [!INDICATION]
> Pour prévoir le sens final du rayon, examiner l’effet de chaque miroir sur la composante du vecteur directeur normale à ce miroir.

#### Solution

Construction à reporter sur A :

1. **Entrée.** Depuis le point où le rayon incident atteint le verre, tracer la normale à la face avant. La loi de Snell-Descartes donne $n_{\rm air}\sin i=n_{\rm verre}\sin r$. Avec les indices fournis par le sujet,
   $$r=\arcsin\!\left(\frac{1{,}008}{1{,}520}\sin15^\circ\right)\simeq9{,}88^\circ.$$
   Le rayon transmis continue vers l’intérieur en se rapprochant de la normale.
2. **Premier miroir.** Prolonger ce rayon jusqu’au miroir rencontré. Y tracer la normale et construire le réfléchi, avec le même angle à la normale, en direction de l’autre miroir.
3. **Second miroir.** Répéter la construction. Dans la base plane des deux normales aux miroirs, la première réflexion change le signe d’une composante de direction, la seconde celui de l’autre. Le rayon interne de retour est donc **antiparallèle** au rayon interne d’aller.
4. **Sortie.** Au nouveau point d’intersection avec la face avant, la normale est parallèle à celle de l’entrée. L’incidence interne vaut encore $r$ ; de $n_{\rm verre}\sin r=n_{\rm air}\sin i_s$ on déduit $i_s=15^\circ$. Flécher le rayon émergent vers l’extérieur.

Le prisme renvoie ainsi la lumière **vers l’appareil sans exiger une incidence normale**. Il n’est pas nécessaire que le retour se fasse sur la droite exacte du rayon incident.

> [!PIEGE]
> La figure spécifie des miroirs réfléchissants. L’égalité incidence-réflexion s’applique sur ces miroirs ; il n’y a pas à supposer une réflexion totale sur toute interface verre-air.

## Partie IV — Étude de la station totale Leica TCRA 1103

**IV.A — Mesure par une station totale et exigences client.** En mouvement, atteindre n’importe quel point de la surface utile du prisme suffit à ne pas perdre le retour. À l’arrêt, l’exigence porte sur l’écart **au centre**. Les tolérances correspondantes ne sont pas interchangeables.

## IV.B — Étude partielle de l’exigence 1.1 : positionner angulairement les deux axes avec une précision ISO

On traduit ici les distances et vitesses de marche en exigences angulaires, avant tout choix de moteur ou de réducteur.

### Q6
> [!INDICATION]
> Décomposer la vitesse du marcheur en composantes radiale et transversale. Laquelle fait tourner la visée ?

> [!INDICATION]
> Rechercher séparément le cas défavorable pour la vitesse angulaire et celui pour la taille apparente du prisme.

#### Solution

Dans le plan horizontal, le déplacement transversal élémentaire du centre vaut $D\,\mathrm d\varphi$. À vitesse de marche donnée, l’azimut change le plus vite pour une marche perpendiculaire à la visée, au plus près de l’appareil. Avec $D_{\min}=1{,}5\ \mathrm m$, la vitesse minimale à rendre disponible est
$$
\begin{aligned}
\dot\varphi_{\rm ref}&=\frac{V_{\max}}{D_{\min}},\\
\dot\varphi_{\rm ref}&\simeq0{,}926\ \mathrm{rad\,s^{-1}}.
\end{aligned}
$$
Un tour vaut $2\pi$ radians ; en multipliant par $60/(2\pi)$, on obtient **$8{,}84\ \mathrm{tr\,min^{-1}}$**.

Le prisme, lui, a sa plus petite taille apparente à $D_{\max}=500\ \mathrm m$. Pour ne pas sortir du disque en partant d’une visée centrée, on dispose du **rayon** $R_{\rm Pr}=0{,}050\ \mathrm m$. La demi-ouverture est
$$\Delta\varphi_{\rm ref}=\arctan\!\left(\frac{R_{\rm Pr}}{D_{\max}}\right)\simeq1{,}00\times10^{-4}\ \mathrm{rad}.$$
Cela correspond à **$0{,}00573^\circ$**. C’est une borne supérieure sur le pas de positionnement pour ce critère de suivi, et non la précision requise pour déclencher la mesure.

## IV.C — Étude partielle de l’exigence 1.2 : identifier l’écart au centre du prisme et assurer le suivi au centre en continu

**IV.C.1 — Données pour l’étude dynamique.** On dispose de deux pivots motorisés. Les rapports de transmission sont définis dans le sens « vitesse de sortie divisée par vitesse moteur ».

**IV.C.2 — Validation des exigences de suivi dynamique et de précision du positionnement.** Avant d’introduire les inerties, vérifier que les débattements angulaires par point de codeur et les vitesses maximales sont compatibles.

### Q7
> [!INDICATION]
> Écrire le couple de valeurs entrée-sortie du codeur pour exactement un tour. Regarder l’unité de l’angle sur le schéma-bloc.

#### Solution

L’entrée du codeur est l’angle de l’arbre moteur, pas celui de la fourche. Lorsque $\theta_{\rm m1}$ augmente de $2\pi\ \mathrm{rad}$, l’indication augmente de 512 points, d’après la définition fournie dans l’énoncé. Le modèle à gain pur est $G_{\rm p1}=K_{c1}\Theta_{\rm m1}$, avec
$$\boxed{K_{c1}=\frac{512}{2\pi}\simeq81{,}5\ \mathrm{points\,rad^{-1}}.}$$
Aucun facteur supplémentaire de décodage n’est annoncé.

### Q8
> [!INDICATION]
> Faire les deux comparaisons du même côté du réducteur. Partir successivement de la vitesse maximale du moteur puis du déplacement moteur associé à un point.

#### Solution

Les deux réductions inversent chacune le sens. Leur produit est positif :
$$\rho_1=\left(-\frac27\right)\left(-\frac1{210}\right)=\frac1{735}.$$
La vitesse de la fourche est 735 fois plus petite que la vitesse moteur. Le maximum en charge donne donc $7700/735\simeq10{,}48\ \mathrm{tr\,min^{-1}}$ en sortie, ce qui dépasse les $8{,}84\ \mathrm{tr\,min^{-1}}$ requis.

En revanche, la réduction est favorable à la finesse du positionnement : un tour de fourche représente $735\times512=376\,320$ points. Le pas ramené à la fourche est
$$\Delta\varphi_{\rm cod}=\frac{360^\circ}{376\,320}\simeq0{,}000957^\circ.$$
Il est plus fin que la borne de Q6 et que les $0{,}0012^\circ$ de l’exigence 1.1.1. **Les deux critères cinématiques sont compatibles avec le matériel choisi.**

> [!METHODE]
> Une réduction n’améliore pas toutes les performances : elle affine le déplacement de sortie par point, mais abaisse la vitesse maximale. Il faut vérifier les deux inégalités, de sens contraires.

## IV.C.3 — Modélisation du comportement dynamique

Les centres d’inertie et les axes se rencontrent en $O$. Cette propriété simplifie les moments extérieurs, mais ne supprime pas le couplage entre azimut et élévation.

### Q9
> [!INDICATION]
> Commencer par les trois solides et leurs deux liaisons. Distinguer ensuite réactions de guidage, couples axiaux et actions de pesanteur.

#### Solution

On peut représenter le graphe enrichi ainsi :
```text
                         Terre                  Terre
                       poids en O             poids en O
                           ↓                      ↓
0 ── pivot motorisé ────── 1 ── pivot motorisé ── 2
        (O, z0)                     (O, x1)
          Γ1                          Γ2
```
Le solide 0 est le bâti, 1 la fourche et 2 le bloc optique. Chaque arête de pivot porte les réactions du guidage idéal ; ce dernier ne transmet pas de moment suivant l’axe libre. On ajoute sur cette même arête les couples modélisés par la figure 11 : entraînement, résistance sèche et frottement visqueux.

Posons $q_1=\varphi$ et $q_2=\theta$. En appelant $F_i$ le coefficient de la figure 11 multipliant $\dot q_i$ à l’intérieur de la parenthèse, le couple axial sur le solide aval vaut
$$\Gamma_i=\frac{k_i}{\rho_i}\left(c_{\rm mi}+c_{\rm ri}-F_i\dot q_i\right).$$
L’action sur le solide amont est opposée. Les forces de pesanteur $M_1\vec g$ et $M_2\vec g$ s’appliquent toutes deux en $O$.

> [!PIEGE]
> Le couple $c_{\rm ri}$ est algébrique : il est négatif lors d’un mouvement positif dans les essais. Le schéma doit l’additionner, et non retrancher une seconde fois son signe.

### Q10
> [!INDICATION]
> Pour étudier l’azimut, choisir un ensemble dans lequel les actions de l’axe d’élévation deviennent intérieures.

> [!INDICATION]
> Quelle projection d’un moment en un point de l’axe d’un pivot idéal élimine toutes les réactions inconnues de ce pivot ?

#### Solution

Dans le repère galiléen du bâti, le PFD en moment en $O$ égalise moment extérieur et moment dynamique. Le point $O$ est fixe. À reporter sur B :

| Ligne | Isolement | Théorème, point et projection | Actions éliminées |
|---|---|---|---|
| E1 | Fourche et bloc, $\{1,2\}$ | Moment dynamique en $O$ suivant $\vec z_0$ | Tous les échanges entre 1 et 2 sont intérieurs. Le pivot idéal du bâti n’a pas de moment axial. |
| E2 | Bloc seul, $\{2\}$ | Moment dynamique en $O$ suivant $\vec x_1=\vec x_2$ | Les réactions du guidage $2/1$ ne contribuent pas au moment suivant cet axe. |

Les forces de pesanteur passent par $O$. Les seules actions extérieures qui restent dans les deux projections sont donc, respectivement, $\Gamma_1$ et $\Gamma_2$. Isoler 1 seul dans E1 laisserait des actions inconnues de 2 sur 1 ; elles ne sont pas nulles, même si le centre du bloc est en $O$.

### Q11
> [!INDICATION]
> Exprimer la vitesse angulaire absolue de 2 dans sa base principale d’inertie. Il faut y projeter la verticale.

> [!INDICATION]
> Pour l’azimut, la projection se fait sur une direction fixe du bâti. Pour l’élévation, elle se fait sur une direction mobile : prendre la dérivée du vecteur moment cinétique avant de projeter.

#### Solution

La composition des rotations donne
$$\vec\Omega_{2/0}=\dot\theta\,\vec x_2+\dot\varphi\,\vec z_0.$$
La verticale exprimée dans la base 2 vaut $\sin\theta\,\vec y_2+\cos\theta\,\vec z_2$. Comme la matrice d’inertie de 2 est diagonale dans cette base, le moment cinétique se calcule composante par composante :
$$
[\vec H_2]_2=
\begin{pmatrix}
J_{x2}\dot\theta\\
J_{y2}\dot\varphi\sin\theta\\
J_{z2}\dot\varphi\cos\theta
\end{pmatrix}.
$$

**Projection d’azimut.** La fourche apporte $J_{z1}\dot\varphi$ au moment cinétique vertical. Pour le bloc, il faut reprojeter les composantes ci-dessus sur $\vec z_0$. Le moment cinétique vertical total est
$$H_z=\left(J_{z1}+J_{y2}\sin^2\theta+J_{z2}\cos^2\theta\right)\dot\varphi.$$
E1 s’écrit $\Gamma_1=\mathrm dH_z/\mathrm dt$. L’inertie autour de la verticale dépend donc de l’inclinaison du bloc. On doit dériver le **produit** de cette inertie par la vitesse.

**Projection d’élévation.** Dans le calcul de la dérivée absolue de $\vec H_2$, la dérivée des composantes fournit $J_{x2}\ddot\theta$ suivant $\vec x_2$. La rotation de la base fournit en plus
$$
\begin{aligned}
(\vec\Omega_{2/0}\times\vec H_2)\cdot\vec x_2
&=\Omega_y H_{2,z}-\Omega_z H_{2,y}\\
&=(J_{z2}-J_{y2})\dot\varphi^2\sin\theta\cos\theta.
\end{aligned}
$$
E2 identifie $\Gamma_2$ à la somme de ces deux termes.

Pour revenir aux **couples moteurs**, multiplier E1 par $\rho_1/k_1$ et E2 par $\rho_2/k_2$, puis reporter les termes visqueux à droite. Il vient
$$
\begin{aligned}
c_{\rm m1}+c_{\rm r1}
&=A_1\ddot\varphi+B_1\dot\varphi+
\frac{\mathrm d}{\mathrm dt}\left[(C_{11}\sin^2\theta+C_{12}\cos^2\theta)\dot\varphi\right],\\
c_{\rm m2}+c_{\rm r2}
&=A_2\ddot\theta+B_2\dot\theta+C_2\sin(2\theta)\dot\varphi^2.
\end{aligned}
$$
L’identification des coefficients est la suivante :

| Coefficient | Expression | Origine |
|---|---|---|
| $A_1$ | $\rho_1J_{z1}/k_1$ | Inertie verticale de la fourche |
| $B_1$ | $F_1$ | Frottement proportionnel à $\dot\varphi$ dans l’équation en couple moteur |
| $C_{11}$ | $\rho_1J_{y2}/k_1$ | Projection liée à l’axe $y_2$ |
| $C_{12}$ | $\rho_1J_{z2}/k_1$ | Projection liée à l’axe $z_2$ |
| $A_2$ | $\rho_2J_{x2}/k_2$ | Inertie du bloc autour de son pivot |
| $B_2$ | $F_2$ | Frottement proportionnel à $\dot\theta$ dans l’équation en couple moteur |
| $C_2$ | $\rho_2(J_{z2}-J_{y2})/(2k_2)$ | Terme de transport, avec $\sin\theta\cos\theta=\sin(2\theta)/2$ |

Un contrôle du couplage consiste à poser $J_{y2}=J_{z2}$. Dans ce cas, tourner le bloc autour de $\vec x_2$ ne modifie plus son inertie verticale, et le terme en $\sin(2\theta)\dot\varphi^2$ disparaît également.

## IV.C.4 — Identification des éléments cinétiques équivalents

On ne commande maintenant qu’un axe à la fois. Le changement de configuration mécanique et le changement d’arbre de référence sont deux opérations distinctes.

### Q12
> [!INDICATION]
> Dans l’essai d’azimut, l’élévation est bloquée à une valeur particulière. Dans l’essai d’élévation, c’est la vitesse d’azimut qui est nulle.

> [!INDICATION]
> Une fois les équations réduites, remplacer l’accélération de sortie par son expression en fonction de l’accélération moteur. Regarder à quel arbre se rapporte déjà le couple du membre de gauche.

#### Solution

Pour l’essai d’azimut, $\theta=0$ et ne varie pas : le coefficient en $\sin^2\theta$ ne contribue pas et celui en $\cos^2\theta$ est conservé. Pour l’essai d’élévation, le terme de couplage est nul car $\dot\varphi=0$, sans qu’il soit nécessaire d’imposer $\theta=0$. Les équations utiles sont alors
$$
\begin{aligned}
c_{\rm m1}+c_{\rm r1}&=(A_1+C_{12})\ddot\varphi+B_1\dot\varphi,\\
c_{\rm m2}+c_{\rm r2}&=A_2\ddot\theta+B_2\dot\theta.
\end{aligned}
$$
Pour éviter toute ambiguïté sur « l’inertie équivalente par rapport à un axe », on peut préciser pour chaque coefficient le couple et l’accélération employés :

| Grandeurs dans l’équation | Azimut | Élévation |
|---|---|---|
| Couple moteur et accélération de liaison : coefficients $J_{\mathrm{Eq}\varphi}$ et $J_{\mathrm{Eq}\theta}$ de la forme ci-dessus | $A_1+C_{12}$ | $A_2$ |
| Couple de sortie et accélération de liaison : inertie physique autour du pivot | $(k_1/\rho_1)(A_1+C_{12})=J_{z1}+J_{z2}$ | $(k_2/\rho_2)A_2=J_{x2}$ |
| Couple moteur et accélération moteur : inertie effective de la figure 12 | $J_{\mathrm{Eq}1}=\rho_1(A_1+C_{12})$ | $J_{\mathrm{Eq}2}=\rho_2 A_2$ |

Pour passer de la première ligne à la dernière, on n’a changé **que l’accélération**, par $\ddot q_i=\rho_i\dot\omega_{\rm mi}$. En partant de l’inertie physique de sortie, on retrouve le facteur global $\rho_i^2/k_i$ du modèle d’entraînement. Pour le frottement, la figure 11 emploie la vitesse de liaison tandis que la figure 12 emploie la vitesse moteur : le coefficient de cette dernière vitesse est $\rho_i B_i$ et non $B_i$.

### Q13
> [!INDICATION]
> Lire chaque équation de la machine comme « sortie du bloc = transfert × entrée du bloc ». Les tensions s’additionnent dans une maille, les couples dans le bilan mécanique.

#### Solution

La figure à compléter est celle du moteur et de la boucle de position, légendée **C** dans le document réponse. Avec $J=J_{\mathrm{Eq}1}$ et $f$ rapporté à l’arbre moteur, la chaîne à inscrire est :

| Entrée du bloc | Bloc | Sortie |
|---|---|---|
| $U_{\rm m1}-E_1$ | $1/(R+Lp)$ | $I_1$ |
| $I_1$ | $K_T$ | $C_{\rm m1}$ |
| $C_{\rm m1}+C_{\rm r1}$ | $1/(Jp+f)$ | $\Omega_{\rm m1}$ |
| $\Omega_{\rm m1}$ | $K_E$, en retour vers le signe moins | $E_1$ |
| $\Omega_{\rm m1}$ | $1/p$ | $\Theta_{\rm m1}$ |

Le dernier bloc est un intégrateur car on passe d’une vitesse à une position avec conditions initiales nulles. Le codeur lit cet angle moteur, puis la relation d’angle du réducteur est $\Phi=\rho_1\Theta_{\rm m1}$.

On peut vérifier le sous-schéma moteur par superposition. En posant $D_m(p)=(R+Lp)(Jp+f)+K^2$, on obtient
$$
\begin{aligned}
M_1(p)&=\frac{K}{D_m(p)},\\
G_1(p)&=\frac{R+Lp}{D_m(p)}.
\end{aligned}
$$
Ces deux transferts donnent les contributions respectives de la tension et du couple résistant algébrique à la vitesse. Ils redonnent bien les expressions fournies plus loin si $L$ et $f$ sont négligés.

## IV.C.5 — Identification des constantes de la machine à courant continu de l’axe d’azimut en charge

Plutôt que d’estimer chaque inertie et chaque perte du mécanisme, on utilise un essai sur le moteur en charge. Le régime permanent renseigne sur le couple résistant ; la vitesse de décroissance du courant renseigne sur l’inertie.

### Q14
> [!INDICATION]
> Comparer ce qui varie entre les essais et ce qui reste identique. Traduire le courant final en couple moteur et la tension finale en vitesse.

#### Solution

Les échelons de $4{,}9$, $5{,}9$ et $6{,}9\ \mathrm V$ donnent tous une intensité finale d’environ $0{,}2\ \mathrm A$. D’après l’équation électrique en régime permanent,
$$\omega_\infty=\frac{u_0-Ri_\infty}{K}.$$
Les vitesses finales sont donc différentes. Or le couple moteur $Ki_\infty$, qui équilibre les pertes, ne change pas de façon décelable. Un frottement visqueux appréciable ferait croître la demande de couple avec la vitesse. Dans le modèle « frottement sec et frottement visqueux » et pour ce sens de rotation, on peut retenir un couple sec constant et négliger la variation visqueuse.

L’équilibre $0=Ki_\infty+c_{\rm r10}$ conduit à
$$\boxed{c_{\rm r10}\simeq-(6{,}92\times10^{-3})(0{,}2)\ \mathrm{N\,m}\simeq-1{,}4\times10^{-3}\ \mathrm{N\,m}.}$$
Il s’agit d’une estimation à la précision des oscillogrammes ; elle ne signifie pas que le frottement soit rigoureusement constant à toute vitesse ou au changement de sens.

### Q15
> [!INDICATION]
> En Laplace, utiliser l’équation électrique pour exprimer la force contre-électromotrice. Éliminer ensuite la vitesse à l’aide de l’équation mécanique.

> [!INDICATION]
> À l’inversion, séparer une réponse exponentielle libre et une réponse indicielle. Contrôler le résultat aux deux extrémités du transitoire.

#### Solution

Avec $L=f=0$ et $J=J_{\mathrm{Eq}1}$, les relations deviennent
$$
\begin{aligned}
K\Omega_{\rm m1}&=U_{\rm m1}-RI_1,\\
Jp\Omega_{\rm m1}&=KI_1+C_{\rm r1}.
\end{aligned}
$$
En multipliant la première par $Jp$ et la seconde par $K$, on élimine la vitesse. Les termes en $I_1$ se regroupent :
$$(K^2+RJp)I_1=JpU_{\rm m1}-KC_{\rm r1}.$$
La tension et le couple sec modélisé étant des échelons,
$$I_1(p)=\frac{1}{K^2+RJp}\left(Ju_0-\frac{Kc_{\rm r10}}{p}\right).$$

La constante de temps du dénominateur est $T_1=RJ/K^2$. Le premier terme donne $(u_0/R)e^{-t/T_1}$ et le second donne $-(c_{\rm r10}/K)(1-e^{-t/T_1})$. En posant $i_\infty=-c_{\rm r10}/K$, on peut donc écrire le résultat sous la forme directement exploitable sur une courbe :
$$\boxed{i_1(t)=i_\infty+\left(\frac{u_0}{R}-i_\infty\right)e^{-t/T_1}\quad(t\geq0).}$$

> [!METHODE]
> À $0^+$, le moteur n’a pas encore pris de vitesse : dans le modèle sans inductance, le courant saute à $u_0/R$. À long terme, il ne subsiste que le courant nécessaire au couple résistant. Ces deux contrôles fixent notamment le signe du terme en $c_{\rm r10}$.

### Q16
> [!INDICATION]
> Sur une décroissance du premier ordre, ce qui est divisé par $e$ après une constante de temps est la distance à l’asymptote, non l’ordonnée elle-même.

#### Solution

Utilisons le zoom de la mesure sous $6{,}9\ \mathrm V$. Juste après la montée rapide, le modèle prévoit $i_0=6{,}9/1{,}94\simeq3{,}56\ \mathrm A$. Le palier est $i_\infty\simeq0{,}20\ \mathrm A$. L’ordonnée à marquer est
$$i(T_1)=i_\infty+\frac{i_0-i_\infty}{e}\simeq1{,}43\ \mathrm A.$$
Sur D, mener l’horizontale à ce niveau, puis la verticale du point d’intersection avec la décroissance. Compter le nombre $N$ de carreaux **depuis l’instant de l’échelon**. Une autre construction consiste à tangenter la décroissance à son départ : la tangente atteint l’asymptote horizontale à $t=T_1$.

Avec le calibre temporel indiqué, le calcul final serait
$$
\begin{aligned}
T_1&=0{,}025\,N\ \mathrm s,\\
J_{\mathrm{Eq}1}&=\frac{K^2}{R}T_1,\\
\frac{J_{\mathrm{Eq}1}}{\mathrm{kg\,m^2}}&\simeq2{,}47\times10^{-5}\frac{T_1}{\mathrm s}
\simeq6{,}17\times10^{-7}N.
\end{aligned}
$$
On connaît donc la conversion d’une lecture en inertie. En revanche, l’extraction ne conserve pas la position de la courbe par rapport au quadrillage : **$25\ \mathrm{ms}$ est une durée par carreau, pas une mesure de $T_1$**.

## IV.C.6 — Modulation de la tension électrique d’alimentation de la machine à courant continu

Le modèle continu emploie la tension moyenne du hacheur. Il faut convertir une commande numérique signée en volts, sans confondre le bit de sens avec un bit de module.

### Q17
> [!INDICATION]
> Placer sur une droite les deux couples « code, tension moyenne » du fonctionnement positif. Calculer la pente entre les deux extrémités.

#### Solution

Les bits $a_8$ à $a_0$ donnent l’entier $m$ ; $a_9$ ne sert qu’au signe. Les valeurs extrêmes de $m$ sont 0 et $2^9-1=511$. La loi linéaire compatible avec les deux tensions extrêmes est $\alpha=m/511$. Comme la tension est appliquée durant la fraction $\alpha$ de la période, la valeur moyenne est $(-1)^{a_9}U_0\alpha$. Le gain de conversion en module est
$$\boxed{K_{h1}=\frac{U_0}{511}\simeq0{,}01174\ \mathrm{V\,point^{-1}}.}$$

> [!PIEGE]
> Il y a 512 niveaux, mais 511 intervalles entre le premier et le dernier. Diviser par 512 n’associerait pas la tension nominale au code maximal.

## IV.C.7 — Réglage du gain de l’adaptateur

Les deux entrées du comparateur doivent représenter la même position dans la même unité. L’une vient de la consigne de fourche et l’autre du codeur moteur.

### Q18
> [!INDICATION]
> Imaginer une fourche exactement à sa consigne. Combien de radians l’arbre moteur a-t-il parcourus pour un radian de fourche ?

#### Solution

Le codeur mesure $\Theta_{\rm m1}=\Phi/\rho_1$. Son information, en points, est donc $(K_{c1}/\rho_1)\Phi$. L’autre entrée du comparateur est $K_{\rm ad1}\Phi_c$. Exiger l’annulation de la différence pour **toute** position exacte et pas seulement à l’origine impose
$$K_{\rm ad1}=\frac{K_{c1}}{\rho_1}.$$
On retrouve la même conversion par un tour de fourche : $376\,320$ points pour $2\pi$ radians, soit **$5{,}99\times10^4\ \mathrm{points\,rad^{-1}}$ de fourche**. Désormais, on peut remplacer toute la comparaison par
$$\varepsilon_1=K_{\rm ad1}(\Phi_c-\Phi).$$
L’écart du comparateur est compté en points ; l’erreur de position entre parenthèses est exprimée en radians.

## IV.C.8 — Synthèse de la loi de commande dédiée à la chaîne d’azimut

Le correcteur doit résoudre deux problèmes. En basse fréquence, il faut assez de gain pour maintenir une faible erreur malgré le mouvement et le frottement. Au voisinage de la coupure, il faut une phase suffisante pour conserver la marge imposée.

### Q19
> [!INDICATION]
> Écrire la vitesse moteur comme la somme de deux contributions, l’une issue de la commande de tension, l’autre issue du couple perturbateur.

> [!INDICATION]
> Ramener la vitesse à un angle de sortie, puis utiliser le réglage de l’adaptateur avant de normaliser le dénominateur.

#### Solution

Le correcteur est d’abord proportionnel. Avec $\varepsilon_1=K_{\rm ad1}(\Phi_c-\Phi)$, la chaîne directe attendue sur C est décrite par
$$
\begin{aligned}
U_{\rm m1}&=K_{h1}K_{p1}\varepsilon_1,\\
\Omega_{\rm m1}&=M_1U_{\rm m1}+G_1C_{\rm r1},\\
p\Phi&=\rho_1\Omega_{\rm m1}.
\end{aligned}
$$
Le numérateur de $M_1$ est $K$, celui de $G_1$ est $R$, et leur dénominateur commun est $K^2+RJp$, où $J=J_{\mathrm{Eq}1}$. En utilisant $\rho_1K_{\rm ad1}=K_{c1}$ et en posant $b=K_{p1}K_{h1}K_{c1}$, il vient
$$(RJp^2+K^2p+Kb)\Phi=Kb\Phi_c+\rho_1 R C_{\rm r1}.$$
Le coefficient constant $Kb$ normalise la fonction de transfert. On retrouve
$$\Phi=\frac{\Phi_c+K_{1r}C_{\rm r1}}{1+a_1p+a_2p^2},$$
avec
$$
\begin{aligned}
K_{1r}&=\frac{\rho_1R}{K K_{p1}K_{h1}K_{c1}},\\
a_1&=\frac{K}{K_{p1}K_{h1}K_{c1}},\\
a_2&=\frac{RJ}{K K_{p1}K_{h1}K_{c1}}.
\end{aligned}
$$
On vérifie $a_2/a_1=T_1$. Pour $K_{p1}>0$, $a_1$ et $a_2$ sont positifs. Si les pôles sont réels, leur produit positif et leur somme négative les rendent négatifs tous les deux ; s’ils sont complexes conjugués, leur partie réelle est $-a_1/(2a_2)<0$. **Il y a stabilité dans le modèle simplifié pour tout gain strictement positif.** Cela ne préjuge pas de la valeur de la marge de phase.

### Q20
> [!INDICATION]
> Former l’erreur avant d’introduire les entrées particulières. La partie liée à la consigne contient alors la différence entre le dénominateur bouclé et son terme constant.

#### Solution

Notons $D_f(p)=1+a_1p+a_2p^2$. Par définition,
$$\zeta=\frac{(D_f-1)\Phi_c-K_{1r}C_{\rm r1}}{D_f}.$$
L’entrée de position est une rampe, donc sa transformée contient $1/p^2$, alors que celle du couple contient $1/p$. Comme $D_f-1=p(a_1+a_2p)$, on simplifie un facteur $p$ dans le terme de consigne. On obtient
$$\boxed{\zeta(p)=\frac{\Omega_{c0}(a_1+a_2p)-K_{1r}c_{\rm r10}}{p(1+a_1p+a_2p^2)}.}$$
Pour une rampe positive avec frottement opposé au mouvement, $c_{\rm r10}<0$ : la contribution du frottement **augmente** le retard de la visée.

### Q21
> [!INDICATION]
> La sortie de position ne tend pas vers une constante sous une rampe, mais son erreur peut le faire. Appliquer le théorème de la valeur finale à la bonne grandeur.

#### Solution

Tous les pôles de $p\zeta(p)$ sont à partie réelle négative. Le théorème de la valeur finale s’applique donc et donne
$$\zeta_\infty=\lim_{p\to0}p\zeta(p)=a_1\Omega_{c0}-K_{1r}c_{\rm r10}.$$
Les deux termes sont inversement proportionnels à $K_{p1}$. En remplaçant $a_1$ et $K_{1r}$ par leurs expressions et en imposant $|\zeta_\infty|\leq\Delta\varphi$, on trouve
$$K_{p1}\ \geq\ \frac{\left|K\Omega_{c0}-(\rho_1R/K)c_{\rm r10}\right|}{K_{h1}K_{c1}\Delta\varphi}.$$
Utiliser ici la vitesse de visée **à 500 m**, non la vitesse maximale de rotation obtenue à $1{,}5\ \mathrm m$. Avec les valeurs de Q21 et la tolérance de $10^{-4}\ \mathrm{rad}$, la borne est **$K_{p1,\min}\simeq5{,}38$**.

Une vérification physique est possible sans Laplace : en poursuite établie, le moteur doit fournir la tension $K\Omega_{c0}/\rho_1-Rc_{\rm r10}/K$, soit environ $0{,}379\ \mathrm V$. L’erreur maximale admise correspond à environ $5{,}99$ points au comparateur. Multipliés par $K_{p1}$ puis par $K_{h1}$, ces points doivent suffire à produire les $0{,}379\ \mathrm V$ : on retrouve le même gain minimal.

### Q22
> [!INDICATION]
> Marquer la pulsation imposée sur les deux diagrammes de Bode. Parmi les deux ordonnées lues à cette pulsation, laquelle peut-on modifier par un gain réel positif ?

#### Solution

En parcourant la boucle de C, on rencontre le moteur simplifié, l’intégrateur de position, le codeur, le hacheur et le correcteur. Pour une correction unité, la boucle ouverte vaut
$$L_0(p)=\frac{g_0}{p(1+T_1p)},\qquad g_0=\frac{K_{h1}K_{c1}}{K}.$$
L’intégrateur apporte $-90^\circ$ de phase ; le premier ordre ajoute $-\arctan(\omega T_1)$. Sur la figure E, tracer la verticale à $\omega_1$ et marquer le niveau de phase $-180^\circ+45^\circ=-135^\circ$. Le trait continu devrait passer par leur intersection pour qu’il suffise d’ajuster le gain.

On peut décider même sans la courbe : le sujet précise que $T_1$ est très supérieur à $50\ \mathrm{\mu s}$, et cette durée est précisément $1/\omega_1$. La phase de $L_0$ à $\omega_1$ est donc proche de **$-180^\circ$**, et non de $-135^\circ$. Déplacer le module de $20\log_{10}K_{p1}$ pour le faire passer par $0\ \mathrm{dB}$ à $\omega_1$ ne modifierait pas cette phase. **Une action proportionnelle seule ne convient pas.**

> [!PIEGE]
> Un gain peut modifier la marge de phase en déplaçant la pulsation de coupure. Ici, on ne peut pas exploiter cette liberté : la pulsation de coupure est elle-même imposée.

### Q23
> [!INDICATION]
> Soustraire la phase de la boucle non corrigée à la phase voulue à la coupure. Placer le maximum d’avance du réseau exactement à cette pulsation.

#### Solution

La phase de boucle visée est $-135^\circ$, celle de la boucle non corrigée est $-90^\circ-\arctan(\omega_1T_1)$. L’avance nécessaire est donc
$$\varphi_m=\arctan(\omega_1T_1)-45^\circ.$$
Comme $\omega_1 T_1\gg1$, on peut retenir **$\varphi_m\simeq45^\circ$** à la précision de la synthèse graphique. Il s’agit de l’avance **à ajouter**, pas de la phase finale de la boucle.

La formule de l’énoncé donne alors
$$a\simeq\frac{1+\sin45^\circ}{1-\sin45^\circ}\simeq5{,}83.$$
La pulsation centrale est la moyenne géométrique de la pulsation du zéro $1/(aT_d)$ et de celle du pôle $1/T_d$. Lui imposer la valeur $\omega_1$ conduit à
$$\boxed{T_d=\frac{1}{\omega_1\sqrt a}\simeq20{,}7\ \mathrm{\mu s}.}$$
Le facteur est bien supérieur à 1 : le zéro agit avant le pôle lorsque la fréquence croît, conformément au caractère d’avance de phase.

### Q24
> [!INDICATION]
> Le pointillé comprend déjà le zéro et le pôle du correcteur. Chercher seulement la translation verticale manquante.

> [!INDICATION]
> À défaut d’une lecture en dB, évaluer le module du réseau d’avance à sa pulsation centrale puis celui de la boucle ouverte.

#### Solution

Sur la verticale de Q22, lire **le pointillé de module** et reporter son ordonnée $G_*$ sur l’axe en dB. Le gain à ajouter doit vérifier
$$G_*+20\log_{10}K_{p1}=0.$$
Ainsi $K_{p1}=10^{-G_*/20}$. Une ordonnée négative demande un gain supérieur à un ; il ne faut pas changer le signe dans la lecture elle-même, puis le changer une seconde fois dans la conversion.

Pour calculer la même quantité, posons $F(p)=(1+aT_dp)/(1+T_dp)$. Comme $\omega_1T_d=1/\sqrt a$,
$$|F(j\omega_1)|=\sqrt{\frac{1+a}{1+1/a}}=\sqrt a.$$
La condition de coupure est $K_{p1}\sqrt a\,|L_0(j\omega_1)|=1$. D’où
$$\boxed{K_{p1}=\frac{\omega_1\sqrt{1+(\omega_1T_1)^2}}{g_0\sqrt a}.}$$
Les données numériques fixent $g_0\simeq138\ \mathrm{s^{-1}}$. Pour $\omega_1T_1\gg1$, on obtient $K_{p1}\simeq1{,}20\times10^6(T_1/\mathrm s)$, ou environ $3{,}0\times10^4 N$ si $N$ est la lecture en carreaux de Q16. La phase était estimable sans cette lecture car elle était presque asymptotique ; **le module, lui, dépend encore de la valeur de $T_1$**. Le texte sans le pointillé de E ni la décroissance de D ne fixe donc pas une valeur numérique unique.

### Q25
> [!INDICATION]
> Pour chaque exigence, convertir l’écart linéaire admissible en largeur de bande angulaire à la distance d’essai. Comparer les angles à des angles et les délais à des délais.

> [!INDICATION]
> Au changement de consigne, partir de l’instant d’arrêt du marcheur. Le temps recherché n’est pas le premier passage de la sortie par sa valeur finale.

#### Solution

Notons $e(t)=\varphi_c(t)-\varphi(t)$. À la distance de $500\ \mathrm m$, l’écart transversal est $D|\tan e|\simeq D|e|$. Les deux lignes utiles du cahier des charges se traduisent ainsi :

| Phase | Critère physique | Vérification sur la réponse temporelle |
|---|---|---|
| Déplacement à $5\ \mathrm{km\,h^{-1}}$ | Rester sur le prisme de rayon $50\ \mathrm{mm}$ | Vérifier $\vert e(t)\vert \leq10^{-4}\ \mathrm{rad}$ pendant la rampe. |
| Arrêt puis mesure | Être à moins de $100\ \mathrm{\mu m}$ du centre en moins de $1\ \mathrm s$ | Repérer l’entrée définitive de $\varphi$ dans la bande $\varphi_c(T_{\rm op})\pm2\times10^{-7}\ \mathrm{rad}$ et vérifier que le délai depuis $T_{\rm op}$ est inférieur à $1\ \mathrm s$. |

**Pendant la marche**, le correcteur a un gain statique $K_{p1}$ car $F(0)=1$. L’erreur de rampe en régime établi est donc celle calculée en Q21 pour le même gain. Même la borne $\omega_1/(g_0\sqrt a)$ de Q24, environ 60, dépasse $5{,}38$ : le gain synthétisé est suffisant sur ce critère. Le contrôle temporel porte en plus sur les éventuels transitoires.

**Après l’arrêt**, la figure 14 est graduée de $0{,}0002\times10^{-3}\ \mathrm{rad}$ en ordonnée, soit exactement la tolérance de recentrage. Tracer une horizontale **une graduation au-dessus et une graduation au-dessous du plateau**. Avec la pente arrondie utilisée pour le zoom, le plateau est à $5{,}5600\times10^{-3}\ \mathrm{rad}$ : les bords sont à $5{,}5598$ et $5{,}5602$ en unités de $10^{-3}\ \mathrm{rad}$. Mesurer le temps entre $2\ \mathrm s$ et la dernière entrée dans la bande. Un maintien dans cette bande établi dès la partie du zoom allant jusqu’à $2{,}001\ \mathrm s$ correspondrait à un délai d’au plus $1\ \mathrm{ms}$, bien inférieur au délai autorisé.

C’est **le maintien sur le disque pendant la marche, puis le maintien dans la bande étroite après l’arrêt**, qui justifie la possibilité d’enchaîner les mesures dans la simulation. Les graduations de la figure 14 sont disponibles mais pas les trajectoires : on ne peut pas donner le dernier instant de franchissement ni attester visuellement le résultat du second test dans cette extraction.

> [!PIEGE]
> Le seuil de suivi est 500 fois plus large que le seuil de recentrage. Vérifier l’erreur permanente de rampe ou obtenir une bonne marge de phase ne suffit pas à valider le délai d’entrée dans la seconde bande. De même, une simulation sur l’azimut n’est pas une mesure d’incertitude sur les trois coordonnées réelles.

## IV.D — Conclusion et perspectives de l’étude

La comparaison au cahier des charges a porté en grande partie sur un système simulé. Les essais déjà faits sur le moteur ont servi à identifier le modèle ; ils n’ont pas testé les performances finales de la station corrigée.

### Q26
> [!INDICATION]
> Dans le triangle commanditaire–laboratoire–simulation, identifier les comparaisons qui exigent une mesure sur la station complète. Formuler une action et ses critères en moins de 50 mots.

#### Solution

Implanter la correction sur la station réelle. Mesurer, dans les conditions simulées, l’erreur de suivi, le délai de recentrage et la précision des coordonnées. Confronter ces mesures aux prévisions et aux exigences pour quantifier les écarts simulation–laboratoire et laboratoire–commanditaire.

## Bilan

- **Géométrie** : partir du vecteur effectivement porté par la visée, distinguer distance horizontale et distance inclinée, puis convertir une petite erreur angulaire en écart transversal à la distance d’essai.
- **Dynamique** : choisir l’isolement qui rend les actions gênantes intérieures. La projection d’une dérivée sur un axe mobile n’est en général pas la dérivée de la projection.
- **Identification** : le palier d’un courant renseigne sur le couple à vaincre ; l’écart à son asymptote renseigne sur la constante de temps. Une échelle d’oscilloscope sans courbe n’est pas une mesure.
- **Asservissement** : rapporter capteur et consigne au même arbre. Traiter séparément la précision par le gain à basse fréquence, la marge par la phase à la coupure et le recentrage par la réponse temporelle.
- **Validation** : pour chaque exigence, annoncer une grandeur, un seuil et des conditions d’essai. Le dernier passage de la simulation au système réel est une étape de mesure, pas une nouvelle manipulation du modèle.
