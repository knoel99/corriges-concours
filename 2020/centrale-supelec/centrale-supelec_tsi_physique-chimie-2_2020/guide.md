# Centrale-Supélec TSI — Physique-chimie 2 2020 · Corrigé guidé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | GPT-6.2 Astra | max · vitesse non renseignée | non renseignée | — |

## Présentation du sujet

Comment retirer de l’énergie à une enceinte froide ? Comment mesurer la teneur d’un jus en antioxydant et savoir si un conservateur s’y dissoudra ? Le sujet relie ces questions à deux outils : le **choix du système** sur lequel on écrit un bilan et le **choix de la grandeur** à lire sur un diagramme.

| Partie | Questions | Travail à effectuer |
|---|---|---|
| I. Absorption | Q1–Q7 | Faire le bilan d’une machine à trois sources et établir une borne de performance. |
| II. Compression | Q8–Q25 | Passer du bilan d’un cycle au bilan d’un composant en écoulement ; lire un diagramme pression-enthalpie. |
| III. Effet magnétocalorique | Q26–Q32 | Suivre les entropies des moments magnétiques et du réseau lors du retrait d’un champ. |
| IV. Antioxydant | Q33–Q45 | Exploiter un diagramme potentiel-pH, puis séparer deux réactions successives dans un dosage en retour. |
| V. Conservateur | Q46–Q50 | Relier activité, solubilité, température et déplacement d’équilibre. |

**Organisation possible des 4 heures**, calculatrice autorisée : 25 min pour I, 75 min pour II, 25 min pour III, 65 min pour IV, 35 min pour V et 15 min de vérification. La difficulté tient moins à la longueur des calculs qu’aux dépendances entre questions : une permutation des états 1 et 4 en II ou des deux quantités de diiode en IV fausse plusieurs résultats. Les signes de I, le raisonnement de III et le bilan de matière de IV.C restent abordables indépendamment des lectures graphiques difficiles.

La figure A n’a pas conservé son fond gradué et la figure 5 n’a pas conservé ses courbes dans le texte fourni. On peut néanmoins reconstruire le cycle et mener les calculs jusqu’à la donnée précise qu’il faudrait lire. En revanche, les équations des droites de la figure B sont exploitables numériquement.

## Partie I — Machine frigorifique à absorption

Prendre pour système le fluide, et non la pièce ni les aliments. Le premier principe exprime la conservation de l’énergie ; le deuxième limite les répartitions possibles de cette énergie entre trois thermostats.

### Q1
> [!INDICATION]
> Pour l’eau, se demander d’où vient l’énergie de vaporisation et ce qui se passe si l’air est déjà saturé.

> [!INDICATION]
> Pour l’air, distinguer une masse de gaz qui se dilate en fournissant du travail et un courant d’air freiné dans un passage étroit.

#### Solution

Une surface humide peut perdre de l’eau par évaporation tant que la pression partielle de vapeur dans l’air est inférieure à la pression de saturation à la température de la surface. Il faut fournir à l’eau sa chaleur latente de vaporisation. Si celle-ci est prélevée à la surface et au milieu voisin, **leur température baisse**. Un courant d’air non saturé renouvelle la capacité de l’air à recevoir de la vapeur.

Une détente ne garantit pas, à elle seule, une baisse de température. Dans un premier modèle, une masse d’air se détend rapidement, sans apport de chaleur, contre une pression extérieure. Le travail qu’elle fournit diminue son énergie interne. À la limite adiabatique réversible, pour de l’air assimilé à un gaz parfait :

$$T_{\mathrm{aval}}=T_{\mathrm{amont}}\left(\frac{P_{\mathrm{aval}}}{P_{\mathrm{amont}}}\right)^{(\gamma-1)/\gamma}.$$

L’exposant est positif : une baisse de pression produit bien une baisse de température.

Dans un second modèle, la crevasse agit comme une résistance à l’écoulement : c’est une détente par laminage. Si le passage est calorifugé et les variations de vitesse négligeables, l’enthalpie est conservée. **Il n’y aurait pas de refroidissement pour un gaz parfait** dans ce modèle ; l’air réel aux températures ordinaires peut en revanche se refroidir légèrement par laminage.

> [!PIEGE]
> « Adiabatique » signifie sans échange thermique, et non « nécessairement isentropique ». Pour prévoir la température finale, il faut aussi préciser comment se fait la détente.

### Q2
> [!INDICATION]
> Tracer d’abord la flèche de chaleur qui correspond au service demandé : de quel objet veut-on retirer de l’énergie ?

#### Solution

Le refroidissement de l’enceinte signifie que l’énergie passe de la source 3 vers le fluide : $Q_3>0$. Le brûleur fait également entrer de l’énergie dans la machine : $Q_1>0$. Pour qu’un fonctionnement cyclique soit possible sans accumulation d’énergie, le fluide doit en restituer à la salle : **$Q_2<0$**.

### Q3
> [!INDICATION]
> Suivre le fluide jusqu’à son retour à l’état initial. Que reste-t-il de sa variation d’énergie interne ?

#### Solution

L’énergie interne est une fonction d’état : sa variation sur un cycle est nulle. Il n’y a aucun travail mécanique dans le modèle à absorption. Le premier principe s’écrit donc

$$Q_1+Q_2+Q_3=0.$$

Le seul terme négatif est $Q_2$. Sa valeur absolue dépasse celle du chauffage :

$$\boxed{|Q_2|=|Q_1|+Q_3>|Q_1|}.$$

Cela ne traduit pas une création d’énergie. La salle récupère une deuxième contribution, celle qui provient des aliments et de l’enceinte refroidie.

### Q4
> [!INDICATION]
> Identifier séparément ce que l’utilisateur cherche à obtenir et ce qu’il doit fournir.

#### Solution

L’utilisateur veut extraire de la chaleur de l’enceinte, et non chauffer la pièce. L’effet utile par cycle est donc $Q_3$. La dépense énergétique du modèle est $Q_1$, fournie par le chauffage. Le coefficient de performance, sans dimension, est

$$\boxed{\mathrm{COP}=\frac{Q_3}{Q_1}}.$$

> [!METHODE]
> Définir un COP par le service rendu avant de choisir ses symboles. Le même fluide pourrait servir à chauffer une pièce, mais la chaleur utile ne serait alors plus la même.

### Q5
> [!INDICATION]
> Écrire un bilan d’énergie, puis un bilan d’entropie, en utilisant les températures des thermostats.

> [!INDICATION]
> Éliminer la chaleur rejetée. Avant de diviser l’inégalité, déterminer le signe de la différence des inverses de températures qui multiplie $Q_3$.

#### Solution

Le premier principe donne $Q_2=-(Q_1+Q_3)$. L’entropie du fluide retrouve aussi sa valeur initiale. La somme des entropies échangées avec les sources est l’opposé de l’entropie créée, donc

$$\sum_{i=1}^{3}\frac{Q_i}{T_i}\leq 0.$$

Substituons l’expression de $Q_2$ :

$$Q_3\left(\frac{1}{T_3}-\frac{1}{T_2}\right)\leq Q_1\left(\frac{1}{T_2}-\frac{1}{T_1}\right).$$

Puisque $T_3<T_2<T_1$ en températures absolues, les deux parenthèses sont positives. On divise par $Q_1$ et par la parenthèse de gauche sans changer le sens de l’inégalité. On obtient $\mathrm{COP}\leq\mathrm{COP}_{\max}$, avec

$$\boxed{\mathrm{COP}_{\max}=\frac{T_3}{T_2-T_3}\left(1-\frac{T_2}{T_1}\right)}.$$

Le cas d’égalité exige l’absence de création d’entropie. Un contrôle physique est possible : si le chauffage est à peine plus chaud que la salle, la borne tend vers zéro.

### Q6
> [!INDICATION]
> Reconnaître dans l’expression précédente deux facteurs faisant intervenir chacun un couple de thermostats.

#### Solution

À $T_2$ et $T_3$ fixes, le facteur $1-T_2/T_1$ tend vers un. Il reste

$$\boxed{\lim_{T_1\to+\infty}\mathrm{COP}_{\max}=\frac{T_3}{T_2-T_3}}.$$

Pour interpréter la limite, on peut imaginer deux machines idéales couplées. Un moteur réversible utilise la chaleur du brûleur entre $T_1$ et $T_2$ ; son rendement est le premier facteur. Son travail actionne un réfrigérateur de Carnot entre $T_3$ et $T_2$. Le produit du rendement et du COP de ce réfrigérateur donne bien le froid obtenu par unité de chaleur fournie au moteur. Cette décomposition explique la borne ; elle ne décrit pas les organes réels de la machine à absorption.

### Q7
> [!INDICATION]
> Penser à une installation qui dispose de chaleur inutilisée, mais qui devrait acheter l’électricité d’un compresseur.

#### Solution

**L’apport principal peut être thermique.** Il est ainsi possible de valoriser de la chaleur de récupération ou d’utiliser directement une source de chauffage, sans le compresseur entraîné par un moteur qu’impose l’autre technologie. L’avantage porte sur la **nature de l’énergie disponible** ; il ne prouve pas que la valeur du COP soit supérieure.

## Partie II — Machine frigorifique à compression de vapeur

Il faut changer de système selon la question. Sur le cycle entier, on compare chaleur et travail ; autour d’un seul organe, on calcule une différence d’enthalpie entre sa sortie et son entrée.

### Q8
> [!INDICATION]
> Distinguer les trois objets extérieurs au fluide : deux échangent de la chaleur, un transmet du travail.

#### Solution

Le schéma énergétique, où les flèches indiquent le sens réel des transferts, est :

```text
Source froide → chaleur à basse pression, dans EV → fluide R134a
Compresseur   → travail de compression            → fluide R134a
Fluide R134a  → chaleur à haute pression, dans CD → source chaude
```

Le fluide **reçoit** de la chaleur de la source froide, soit $Q_f>0$. Il **reçoit** le travail du compresseur, soit $W_{ic}>0$. Il **cède** de la chaleur à la source chaude, soit $Q_c<0$. Les pressions indiquées sur le schéma sont celles du fluide dans les échangeurs.

> [!PIEGE]
> Dans cette partie, la « source chaude » est le milieu de rejet. Ce n’est pas le brûleur qui, dans la partie I, fournissait de la chaleur à la machine.

### Q9
> [!INDICATION]
> Quel changement d’état libère de l’énergie lorsqu’une vapeur est refroidie ?

#### Solution

En sortie de compresseur, le fluide est à haute pression et peut céder de la chaleur à la **source chaude**. Le condenseur permet d’abord de refroidir la vapeur si elle est surchauffée, puis de la **liquéfier**. La chaleur latente libérée est évacuée par cet échangeur ; on peut poursuivre le refroidissement du liquide après la fin de la condensation.

### Q10
> [!INDICATION]
> Chercher le changement d’état qui nécessite de prélever de l’énergie au compartiment à refroidir.

#### Solution

À basse pression, le fluide se vaporise à une température permettant de recevoir de la chaleur de la **source froide**. L’évaporateur est l’échangeur au contact de cette source. L’énergie fournie par l’enceinte sert en particulier à **vaporiser le liquide restant après la détente**.

### Q11
> [!INDICATION]
> Reprendre la définition « effet utile sur énergie fournie ». Pour Carnot, utiliser l’absence de création d’entropie pour éliminer la chaleur rejetée.

#### Solution

Le service rendu reste l’extraction de la chaleur $Q_f$. Cette fois, l’énergie fournie est un travail :

$$\mathrm{COP}=\frac{Q_f}{W_{ic}}.$$

Pour le réfrigérateur réversible à deux sources, $Q_f/T_f+Q_c/T_c=0$. Le premier principe sur le cycle donne alors

$$W_{ic}=Q_f\left(\frac{T_c}{T_f}-1\right).$$

On en déduit

$$\boxed{\mathrm{COP}_{\mathrm{Carnot}}=\frac{T_f}{T_c-T_f}}.$$

Plus l’écart de température à maintenir est grand à $T_f$ fixé, moins bonne est la performance limite. Un COP supérieur à un n’a rien d’impossible : la chaleur prélevée n’est pas obtenue par simple conversion du travail en chaleur.

### Q12
> [!INDICATION]
> Suivre une même masse : inclure la masse qui va entrer au début du bilan, puis celle qui est sortie à la fin. En régime permanent, le contenu restant de la machine ne change pas.

> [!INDICATION]
> Compter le travail de poussée à l’entrée et celui qu’il faut fournir pour refouler le fluide à la sortie. Les distinguer du travail d’une pièce mobile.

#### Solution

Pendant une durée donnée, la même masse traverse l’entrée $e$ et la sortie $s$. Ramenée à un kilogramme, la variation d’énergie du système matériel ainsi suivi est celle de la matière sortante moins celle de la matière entrante : la contribution du contenu fixe du volume de contrôle se compense par stationnarité.

Les forces de pression apportent $P_e v_e$ à l’entrée et retirent $P_s v_s$ à la sortie, où $v$ est le volume massique. Le premier principe général s’écrit, en notant $c$ la vitesse,

$$u_s-u_e+\frac{c_s^2-c_e^2}{2}+g(z_s-z_e)=q+w_i+P_e v_e-P_s v_s.$$

On regroupe $u+Pv$ de chaque côté : c’est $h$, l’enthalpie massique. Dans les hypothèses de l’énoncé, les termes de vitesse et d’altitude disparaissent. Il reste

$$\boxed{h_s-h_e=w_i+q}.$$

> [!METHODE]
> Une fois le bilan écrit en enthalpie, ne pas rajouter le travail de poussée. Le $w_i$ restant est celui des parties mobiles, par exemple l’arbre du compresseur.

### Q13
> [!INDICATION]
> Traduire séparément les mots « calorifugé » et « sans parties mobiles » dans le bilan de Q12.

#### Solution

Le premier terme d’apport, la chaleur massique, est nul car l’enveloppe est calorifugée. Le second, le travail indiqué, est nul car le détendeur ne comporte pas de partie mobile. L’entrée est l’état 3 et la sortie l’état 4. Donc

$$\boxed{h_4=h_3}.$$

Il s’agit d’un **laminage** : la pression diminue sans diminution d’enthalpie. Cela n’impose ni température constante ni entropie constante. Une partie du liquide peut se vaporiser lors de cette chute de pression.

### Q14
> [!INDICATION]
> Se placer sur une isobare inférieure à la pression critique et imaginer que l’on chauffe progressivement du liquide.

#### Solution

Une isobare est horizontale puisque la pression est portée en ordonnée. Lorsqu’on apporte de la chaleur sans travail indiqué, l’enthalpie croît : on lit donc le chauffage **de gauche à droite**.

1. Avant la cloche, le fluide est **liquide**. La branche gauche est la limite du liquide saturé, au début de l’ébullition.
2. Entre les branches, liquide et vapeur coexistent : c’est le domaine de la **vapeur humide**. La proportion de vapeur augmente au cours du chauffage.
3. Sur la branche droite, toute la masse est vaporisée : c’est la vapeur saturée sèche. Plus à droite se trouve la **vapeur surchauffée**.

Cette description permet d’inscrire les noms des domaines même sans connaître l’échelle d’enthalpie.

### Q15
> [!INDICATION]
> Pour trouver le sens, partir du compresseur, puis suivre le rejet de chaleur à haute pression. Pour trouver le signe de la chaleur totale, faire un bilan distinct.

#### Solution

La compression augmente la pression et, puisque le fluide reçoit un travail sans céder de chaleur, augmente aussi l’enthalpie. Le rejet de chaleur qui suit va vers la gauche à haute pression. La détente descend verticalement et l’évaporation revient vers la droite. Le parcours est donc **trigonométrique**, ou antihoraire.

Sur le cycle complet, le seul travail indiqué est reçu par le fluide. La somme des différences d’enthalpie est nulle ; il en résulte

$$q_f+q_c=-w_{ic}<0.$$

**La chaleur nette est bien fournie à l’extérieur pour ce cycle.** Cette conclusion vaut pour toute machine cyclique qui reçoit un travail net, par conservation de l’énergie. En revanche, une aire orientée dans le plan $(h,\log P)$ ne mesure pas ce travail : **le sens de rotation seul n’est pas un critère universel** pour une transformation cyclique quelconque dans ce diagramme.

### Q16
> [!INDICATION]
> À l’ébullition d’un corps pur, peut-on choisir indépendamment la pression et la température d’équilibre ?

#### Solution

Sous la cloche, la pression vaut nécessairement $P_{\mathrm{sat}}(T)$. Fixer $T$ fixe donc l’ordonnée. En revanche, à cette même température, le système peut contenir plus ou moins de vapeur, et son enthalpie massique change. **L’isotherme joint horizontalement** les deux enthalpies de saturation.

### Q17
> [!INDICATION]
> Utiliser la deuxième loi de Joule pour savoir de quelle variable dépend l’enthalpie d’un gaz parfait.

#### Solution

Pour un gaz parfait, $\mathrm dh=c_p(T)\,\mathrm dT$. À température fixée, l’abscisse $h$ est donc fixée quelle que soit la pression : **l’isotherme est verticale**. Cela explique l’allure presque verticale des isothermes dans la vapeur suffisamment diluée. Près de la cloche, la vapeur réelle n’obéit plus exactement au modèle du gaz parfait et les isothermes peuvent s’incurver.

### Q18
> [!INDICATION]
> Repérer d’abord les deux extrémités à haute pression. Relier ensuite la sortie du condenseur à la sortie du détendeur en appliquant Q13.

#### Solution

Le dessin qualitatif, sans échelle, est le suivant :

```text
log P
  ↑
  |    3 ←──────────────── 2
  |    |                 ↗
  |    ↓               /
  |    4 ───────────→ 1
  +──────────────────────────→ h
```

**2** suit le compresseur et précède le condenseur. **3** suit le condenseur. **4**, situé sous 3, suit le détendeur et précède l’évaporateur. La différence d’abscisse entre 1 et 2 représente le travail reçu pendant la compression adiabatique.

### Q19
> [!INDICATION]
> Associer à chaque branche une propriété fournie par l’énoncé. Le changement d’état dans un échangeur ne suffit pas à caractériser la transformation entière.

#### Solution

| Branche et organe | Nature de la transformation | Conséquence utile |
|---|---|---|
| $1\to2$, compresseur | Adiabatique et réversible, donc isentropique | $s_2=s_1$ ; $h$ augmente. |
| $2\to3$, condenseur | Isobare à haute pression, avec rejet de chaleur et condensation | $h$ diminue. |
| $3\to4$, détendeur | Isenthalpique, irréversible | $P$ diminue à abscisse fixe. |
| $4\to1$, évaporateur | Isobare à basse pression, avec vaporisation | $h$ augmente. |

L’isobare du condenseur peut commencer dans de la vapeur surchauffée. Seule la portion de coexistence liquide-vapeur est nécessairement isotherme.

### Q20
> [!INDICATION]
> Reporter d’abord les égalités certaines entre pressions et entre enthalpies. Elles réduisent le nombre de lectures indépendantes.

> [!INDICATION]
> Si une courbe de titre n’est pas étiquetée, utiliser les enthalpies aux deux bords de la cloche sur la même horizontale que le point considéré.

#### Solution

Sur la figure A originale, on projette chaque point sur l’axe horizontal pour lire $h$. Les ordonnées sont des pressions sur une échelle logarithmique. La température se lit sur l’isotherme passant par le point ; elle ne se lit pas directement sur l’axe vertical.

Avec $P_b$ pour la basse pression, $P_h$ pour la haute pression et $\theta$ pour les températures en degrés Celsius, les contraintes du tableau sont :

| Grandeur | 1 | 2 | 3 | 4 |
|---|---|---|---|---|
| Pression (bar) | $P_b$ | $P_h$ | $P_h$ | $P_b$ |
| Température (°C) | $\theta_1\geq\theta_{\mathrm{sat}}(P_b)$ | $\theta_2\geq\theta_{\mathrm{sat}}(P_h)$ | $\theta_3\leq\theta_{\mathrm{sat}}(P_h)$ | $\theta_{\mathrm{sat}}(P_b)$ dans le mélange |
| Enthalpie ($\mathrm{kJ\,kg^{-1}}$) | $h_1$ | $h(P_h,s_1)$ | $h_3$ | $h_3$ |
| Fraction massique de vapeur | 1, vapeur | 1, vapeur | 0, liquide | $x_4$ |

Les égalités de température avec $\theta_{\mathrm{sat}}$ s’appliquent aux points situés sur un bord de la cloche. Par exemple, il ne faut pas déclarer la vapeur en 1 saturée si le point est en fait à droite du bord. En dehors de la cloche, la mention « liquide seul » ou « vapeur seule » est plus explicite qu’un titre, notion utilisée dans le domaine de coexistence.

Pour le point 4, notons $h_\ell(P_b)$ et $h_v(P_b)$ les enthalpies sur les bords gauche et droit. L’enthalpie du mélange est la moyenne pondérée par les fractions massiques :

$$h_4=(1-x_4)h_\ell(P_b)+x_4h_v(P_b).$$

En utilisant l’isenthalpie du détendeur, on trouve

$$\boxed{x_4=\frac{h_3-h_\ell(P_b)}{h_v(P_b)-h_\ell(P_b)}}.$$

Les nombres à reporter dans le tableau ne sont pas déterminés par le seul nom « R134a » : il manque, dans l’extraction, **les coordonnées du cycle choisi**.

### Q21
> [!INDICATION]
> Isoler le compresseur et non l’ensemble de la machine. Quel terme du bilan d’enthalpie s’annule ?

#### Solution

Dans le compresseur, l’entrée est 1 et la sortie 2. Comme $q=0$, la différence d’enthalpie est intégralement due au travail :

$$\boxed{w_{ic}=h_2-h_1}.$$

Le résultat est positif et se lit en $\mathrm{kJ\,kg^{-1}}$ si l’on soustrait les abscisses de la figure A. Il n’est pas nécessaire de connaître une capacité thermique de la vapeur. L’écart d’abscisses n’est pas disponible numériquement ici.

### Q22
> [!INDICATION]
> Suivre le fluide dans l’évaporateur et utiliser la propriété de la branche qui le précède.

#### Solution

L’évaporateur n’a pas de parties mobiles. La chaleur fournie par la source froide à un kilogramme de fluide est donc $h_1-h_4$. Or l’état 4 est à la même abscisse que l’état 3, d’où

$$\boxed{q_f=h_1-h_3}.$$

C’est une quantité positive : le fluide progresse vers la droite sur l’isobare basse. Sa valeur numérique nécessiterait les abscisses manquantes de la figure A.

> [!PIEGE]
> Ne pas prendre systématiquement l’enthalpie de vaporisation entière : en 4, une partie du fluide peut être déjà vaporisée. L’effet utile correspond au parcours effectivement effectué.

### Q23
> [!INDICATION]
> Vérifier quel produit d’unités transforme une énergie par kilogramme en une énergie par seconde.

#### Solution

Chaque kilogramme extrait $q_f$ de l’enceinte et $D_m$ kilogrammes passent par seconde. La puissance frigorifique, c’est-à-dire la puissance thermique prélevée à la source froide, vaut

$$\boxed{P_f=D_m(h_1-h_3)}.$$

Comme $\mathrm{kg\,s^{-1}}\times\mathrm{kJ\,kg^{-1}}=\mathrm{kW}$, la substitution du débit donne directement

$$\frac{P_f}{\mathrm{kW}}=0{,}2\,\frac{h_1-h_3}{\mathrm{kJ\,kg^{-1}}}.$$

Seule manque la lecture de Q22 ; il ne faut pas ajouter un facteur mille si le résultat est demandé en kilowatts.

### Q24
> [!INDICATION]
> Former le rapport de deux puissances, toutes deux proportionnelles au même débit.

> [!INDICATION]
> Pour tester l’égalité avec Carnot, examiner aussi le détendeur, même s’il n’échange ni chaleur ni travail.

#### Solution

La puissance du compresseur est $D_m(h_2-h_1)$. Le COP de l’installation s’obtient en divisant la puissance frigorifique par cette puissance mécanique :

$$\boxed{\mathrm{COP}=\frac{h_1-h_3}{h_2-h_1}}.$$

Pour la comparaison, la borne entre les **sources** est $\mathrm{COP}_{\mathrm{Carnot}}=T_f/(T_c-T_f)$. Si l’on identifie les températures des sources aux températures de vaporisation et de condensation pour une estimation graphique, on utilise ces deux températures de saturation, en convertissant le numérateur en kelvins. La température de refoulement du compresseur n’est pas celle d’un thermostat.

Le résultat de l’installation est **strictement inférieur à la borne réversible**. En particulier, la perte de pression dans le détendeur se produit par laminage. Même en l’absence de transfert thermique, cet organe crée de l’entropie. Un échange de chaleur sous différence finie de température est une autre cause d’irréversibilité. On peut donc conclure sur le sens de la comparaison sans inventer une valeur des deux COP.

### Q25
> [!INDICATION]
> Appliquer les 5 % à la puissance utile, puis à la chaleur utile par kilogramme. Ne pas les appliquer directement à l’enthalpie du liquide.

> [!INDICATION]
> Repérer ce qui reste inchangé : débit, état en sortie d’évaporateur et pression du condenseur.

#### Solution

L’état 1 reste le même. Après sous-refroidissement, la nouvelle détente conserve $h'_3$, si bien que l’évaporateur peut recevoir $h_1-h'_3$ par kilogramme. La condition sur la puissance donne

$$D_m(h_1-h'_3)=1{,}05D_m(h_1-h_3).$$

On isole l’inconnue :

$$\boxed{h'_3=h_3-0{,}05(h_1-h_3)}.$$

L’enthalpie à la sortie du condenseur doit **diminuer**. Sur le graphique, on part de 3 et on va vers la gauche à pression constante jusqu’à l’abscisse calculée. On lit ou on interpole l’isotherme passant par $3'$ pour obtenir $T'_3$. La chute supplémentaire est $T_3-T'_3$. Le sous-refroidissement par rapport à la fin de condensation vaut

$$\boxed{\Delta T=T_{\mathrm{sat}}(P_h)-T'_3}.$$

Les deux différences coïncident si 3 représente le liquide juste saturé. L’extrait ne permet pas de chiffrer $h'_3$ ni de lire $T'_3$. Qualitativement, le nouvel état $4'$ est aussi plus à gauche sur l’isobare basse : il reste davantage de liquide à vaporiser dans l’évaporateur.

## Partie III — Réfrigération magnétique

Le système est maintenant le matériau solide. Un échange de chaleur avec l’extérieur et une redistribution interne entre contributions à l’entropie sont deux phénomènes distincts.

### Q26
> [!INDICATION]
> Comparer le nombre d’orientations possibles des moments avant et après application du champ.

#### Solution

Sans orientation privilégiée, de nombreuses configurations d’orientation des moments sont possibles. Le champ favorise leur alignement : il réduit le désordre de ces orientations. **L’entropie magnétique diminue**, donc $\Delta S_m<0$ pendant l’aimantation considérée.

### Q27
> [!INDICATION]
> Écrire le bilan d’entropie du matériau entier avant d’examiner le réseau seul.

#### Solution

L’adiabaticité annule l’entropie échangée avec l’extérieur et la réversibilité annule l’entropie créée. Ainsi $\Delta S=0$ pour le matériau entier. D’après la décomposition fournie,

$$\Delta S_m+\Delta S_r=0.$$

À l’aimantation, le terme magnétique diminue. Par conséquent,

$$\boxed{\Delta S_r=-\Delta S_m>0}.$$

L’entropie du réseau est une fonction croissante de sa température : **la température monte**. Cet échauffement n’est pas dû à une chaleur reçue de l’extérieur.

### Q28
> [!INDICATION]
> Refaire le bilan précédent en retirant le champ, en gardant les mêmes hypothèses thermodynamiques.

#### Solution

Au retrait du champ, les orientations se dispersent à nouveau. Cette fois $\Delta S_m>0$. Le bilan adiabatique réversible impose encore une compensation, donc $\Delta S_r<0$ : **la température du réseau baisse**. Le matériau ainsi refroidi peut ensuite, lors d’une phase de contact thermique distincte, prélever de la chaleur à l’objet à refroidir.

### Q29
> [!INDICATION]
> Identifier tous les facteurs qui ont un signe imposé dans la relation fournie.

#### Solution

La température absolue et la capacité thermique molaire sont positives. Le signe de $\Delta T$ est donc l’opposé de celui de $\Delta\widetilde S_m$. Pendant une désaimantation, la variation d’entropie magnétique molaire est positive ; la formule

$$\Delta T=-\frac{T}{C_p}\Delta\widetilde S_m$$

prévoit bien un **refroidissement**. Le quotient d’une variation d’entropie molaire par une capacité thermique molaire est sans dimension : le résultat a bien l’unité d’une température.

### Q30
> [!INDICATION]
> À température voisine de l’ambiante, comparer l’amplitude d’entropie que peuvent restituer des moments plus ou moins alignés.

#### Solution

À température et capacité thermique données, ce n’est pas l’abscisse du pic qui détermine l’amplitude du refroidissement, mais la valeur de $|\Delta\widetilde S_m|$ à la température de travail. Un champ initial plus fort produit un alignement plus important ; sa suppression permet une variation magnétique plus grande. Parmi les excursions de champ indiquées, **on choisit le champ de 10 T**, puis la désaimantation. Ce choix qualitatif ne donne pas l’ordonnée numérique de la courbe à 5 T demandée ensuite.

### Q31
> [!INDICATION]
> Distinguer les coordonnées du maximum : sa température est donnée dans le texte, son ordonnée doit être lue sur la courbe de champ appropriée.

#### Solution

On se place à 294 K et on note $\sigma_5$ l’ordonnée en valeur absolue de la courbe à 5 T. Pour le retrait du champ, l’entropie magnétique augmente de cette quantité. Il faut donc calculer

$$\Delta T=-\frac{294\ \mathrm K}{36{,}1\ \mathrm{J\,mol^{-1}\,K^{-1}}}\,\sigma_5.$$

Sous une forme prête à recevoir la lecture graphique :

$$\boxed{\frac{|\Delta T|}{\mathrm K}=8{,}14\,\frac{\sigma_5}{\mathrm{J\,mol^{-1}\,K^{-1}}}}.$$

La variation signée est négative. Les graduations et les noms des champs figurent dans l’extrait, mais pas les tracés. On ne peut donc pas identifier la valeur de $\sigma_5$ et l’on ne peut pas annoncer un refroidissement numérique précis.

> [!PIEGE]
> La plus haute graduation de l’axe n’est pas l’ordonnée du pic. Elle donne une échelle, pas la mesure sur la courbe choisie.

### Q32
> [!INDICATION]
> Comparer un écart de température accessible en un étage à l’écart que l’installation complète doit maintenir. Ne pas comparer une température à une puissance.

#### Solution

Dans le dispositif simple envisagé, l’écart chaud-froid ne peut pas dépasser l’amplitude adiabatique accessible au matériau. Pour situer l’ordre de grandeur, une amplitude d’entropie de $2{,}5\ \mathrm{J\,mol^{-1}\,K^{-1}}$, graduation supérieure visible, ne correspondrait elle-même qu’à environ 20 K. Ce calcul d’échelle n’est **pas** une lecture du pic à 5 T.

Un faible écart autour de l’ambiante est envisageable, mais de nombreuses installations, notamment pour la congélation avec rejet à l’ambiance, demandent plusieurs dizaines de kelvins. **Un seul étage fondé directement sur cet EMC ne répond donc pas en général au besoin.** Cette limite n’interdit pas une technologie magnétique utilisant plusieurs étages ou une régénération. La puissance frigorifique évoquée dans l’énoncé, exprimée en watts, ne fixe pas à elle seule l’écart de température accessible.

## Partie IV — Utilisation d’un anti-oxydant

Le dosage est indirect : le réactif titré à la burette n’est pas la vitamine C. La lecture des diagrammes sert à vérifier que le diiode ajouté réagit comme prévu avant de faire le bilan des quantités.

### Q33
> [!INDICATION]
> Relier l’observation à une propriété chimique plutôt qu’à l’identification d’une molécule précise.

#### Solution

L’absence ou le ralentissement du brunissement sur la pomme arrosée indique que le jus contient des substances capables de protéger la tranche de l’oxydation. Cela est cohérent avec le fait que l’orange conserve sa couleur. **Les agrumes contiennent des antioxydants** ; la vitamine C étudiée dans la suite en est un. Cette observation n’est cependant pas un test sélectif de la vitamine C.

### IV.A — Diagramme E-pH de l’iode et de la vitamine C

### Q34
> [!INDICATION]
> Calculer les nombres d’oxydation, puis parcourir le graphique de bas en haut à un pH acide où les trois domaines existent.

#### Solution

Dans l’iodure, l’iode est au nombre d’oxydation $-\mathrm I$. Le corps simple $\mathrm{I_2}$ a un nombre d’oxydation nul. Dans l’iodate, les trois oxygènes comptent pour $-6$ et la charge vaut $-1$, ce qui donne $+\mathrm V$ pour l’iode.

Un potentiel élevé favorise la forme oxydée et un potentiel bas la forme réduite. Ainsi le domaine intermédiaire B est celui du **diiode** ; le domaine A au-dessus est celui de **l’iodate $\mathrm{IO_3^-}$**, et le domaine C en dessous celui de **l’iodure $\mathrm{I^-}$**.

### Q35
> [!INDICATION]
> Équilibrer la réduction de l’iodate en diiode, en milieu acide : traiter dans l’ordre l’iode, l’oxygène, l’hydrogène puis la charge.

> [!INDICATION]
> Dans Nernst, chercher le rapport entre le coefficient des protons et celui des électrons. Les espèces iodées ont des concentrations fixées sur la frontière.

#### Solution

La demi-équation avec coefficients entiers s’écrit

$$2\,\mathrm{IO_3^-}+12\,\mathrm{H^+}+10\,e^-\rightleftharpoons\mathrm{I_2}+6\,\mathrm{H_2O}.$$

L’eau solvant a une activité assimilée à un. La relation de Nernst correspondante est

$$E=E^\circ+\frac{0{,}06\ \mathrm V}{10}\log_{10}\left(\frac{a_{\mathrm{IO_3^-}}^2\,a_{\mathrm{H^+}}^{12}}{a_{\mathrm{I_2}}}\right).$$

La condition de frontière fixe les concentrations **atomiques** égales : $[\mathrm{IO_3^-}]=2[\mathrm{I_2}]$. Comme la concentration totale en élément iode est imposée, les termes iodés n’affectent que l’ordonnée à l’origine. Avec $\log_{10}a_{\mathrm{H^+}}=-\mathrm{pH}$, la pente est

$$\boxed{-0{,}072\ \mathrm V\ \text{par unité de pH}}.$$

> [!METHODE]
> Si une réduction consomme des protons, sa frontière redox descend quand le pH augmente. Ce contrôle de signe complète le calcul du rapport des coefficients.

### Q36
> [!INDICATION]
> Repérer la frontière entre deux espèces qui ne diffèrent que d’un proton. Quelle coordonnée de cette frontière renseigne sur l’acidité ?

#### Solution

Pour le premier couple acide-base de la vitamine C, la relation d’équilibre en solution diluée donne

$$\mathrm{pH}=\mathrm pK_{a1}+\log_{10}\frac{[\mathrm{AscH^-}]}{[\mathrm{AscH_2}]}.$$

Quand les deux concentrations sont égales, le logarithme est nul. On lit **$\mathrm pK_{a1}=4{,}096\simeq4{,}10$** sur la verticale séparant $\mathrm{AscH_2}$ et $\mathrm{AscH^-}$. La valeur $11{,}60$ concerne la perte du second proton et ne répond pas à la question.

### IV.B — Analyse des différentes étapes

### Q37
> [!INDICATION]
> Suivre le domaine B vers les pH élevés. Si ce domaine disparaît, quelles formes plus oxydée et plus réduite peuvent remplacer le diiode ?

#### Solution

En milieu acide, un domaine de prédominance existe pour le diiode. En milieu basique, les domaines de l’iodate et de l’iodure deviennent adjacents : le diiode peut produire simultanément ces deux espèces. Une partie de l’iode au nombre d’oxydation zéro est oxydée en $+\mathrm V$, l’autre est réduite en $-\mathrm I$. C’est une **dismutation**.

Pour compenser les cinq électrons perdus par un atome d’iode oxydé, il faut cinq atomes d’iode réduits. En équilibrant ensuite avec $\mathrm{OH^-}$ et $\mathrm{H_2O}$, on trouve

$$\boxed{3\,\mathrm{I_2}+6\,\mathrm{OH^-}\longrightarrow\mathrm{IO_3^-}+5\,\mathrm{I^-}+3\,\mathrm{H_2O}}.$$

On acidifie **avant** l’ajout du diiode pour ne pas en perdre par cette voie. Sans cette précaution, le bilan « diiode disparu = diiode consommé par la vitamine C » ne serait pas assuré.

### Q38
> [!INDICATION]
> Distinguer un volume qui intervient dans le calcul final d’un volume ajouté seulement pour fixer le milieu réactionnel.

#### Solution

Les deux prélèvements quantitatifs se font à la **pipette jaugée** : 10,0 mL pour le jus et 20,0 mL pour la solution de diiode. Ils fixent respectivement la prise d’essai et la quantité d’oxydant introduite. Une propipette sert à remplir chaque pipette.

Le volume d’acide phosphorique n’est demandé qu’approximativement et n’entre pas dans le bilan de matière du dosage. Une **éprouvette graduée** convient pour les quelque 10 mL d’acide. La burette, quant à elle, sert au volume variable de solution titrante à l’étape 4.

### Q39
> [!INDICATION]
> À un même pH acide, comparer la position de la frontière du couple du diiode et celle du couple de l’acide ascorbique.

#### Solution

Le diiode prédomine du côté oxydant de la frontière $\mathrm{I_2/I^-}$. L’acide ascorbique prédomine du côté réducteur de la frontière $\mathrm{ADA/AscH_2}$. À pH acide, la première frontière est nettement plus haute que la seconde : les domaines de $\mathrm{I_2}$ et de $\mathrm{AscH_2}$ ne se recouvrent pas. En revanche, iodure et ADA peuvent coexister. L’évolution spontanée est donc l’oxydation de la vitamine C par le diiode.

L’écart est assez grand pour que la réaction soit pratiquement totale. Pour (IV.1), qui échange deux électrons, les potentiels standard fournis donnent

$$\log_{10}K^\circ_{\mathrm{IV.1}}=\frac{2(0{,}62-0{,}13)}{0{,}06}\simeq16{,}3.$$

Dans les conditions du protocole et avec le diiode en excès, **c’est la vitamine C qui est consommée quantitativement**, pas tout le diiode.

### Q40
> [!INDICATION]
> Une très grande constante d’équilibre renseigne-t-elle sur le temps nécessaire pour atteindre l’état final ?

#### Solution

Non : la constante fixe le caractère favorable de la réaction, mais pas sa vitesse. L’attente de 20 minutes laisse à la transformation entre l’acide ascorbique et le diiode le temps de s’achever. **Ce n’est qu’ensuite que le diiode restant mesure l’excès recherché.** Si une part de vitamine C n’a pas encore réagi, il reste trop de diiode par rapport au bilan attendu, ce qui risque de conduire à une sous-estimation de sa teneur.

### Q41
> [!INDICATION]
> Identifier l’espèce réduite et compter les électrons échangés pour l’équation (IV.2) telle qu’elle est écrite.

> [!INDICATION]
> Relier l’écart des potentiels standard à la constante d’équilibre à l’aide de l’énergie libre standard de réaction.

#### Solution

Le diiode est réduit en deux iodures, ce qui nécessite deux électrons. Deux ions thiosulfate fournissent ces électrons en formant un ion tétrathionate. L’écart de potentiels standard à utiliser est celui du couple qui subit la réduction moins celui du couple qui subit l’oxydation :

$$\Delta E^\circ=0{,}62\ \mathrm V-0{,}08\ \mathrm V=0{,}54\ \mathrm V.$$

Avec $\Delta_r G^\circ=-2F\Delta E^\circ$ et $\Delta_r G^\circ=-RT\ln K^\circ$, on obtient, à 298 K,

$$\log_{10}K^\circ=\frac{2\times0{,}54}{0{,}06}=18.$$

**$K^\circ\simeq10^{18}$** : le diiode résiduel est dosé par une réaction pratiquement totale. Comme elle est supposée rapide, la disparition de sa coloration permet le repérage de l’équivalence.

### IV.C — Détermination du titre massique d’acide ascorbique dans un jus d’orange

### Q42
> [!INDICATION]
> Relever le volume et la concentration de la solution de diiode avant son introduction, et non son volume après mélange.

#### Solution

La quantité introduite est conservée lors du simple mélange, avant réaction. En utilisant les litres,

$$n_{\mathrm{I_2},0}=C_{\mathrm{I_2}}V_2.$$

Avec $5{,}00\times10^{-3}\ \mathrm{mol\,L^{-1}}$ et $20{,}0\times10^{-3}\ \mathrm L$, on obtient **$1{,}00\times10^{-4}\ \mathrm{mol}$ de diiode initial**. Le volume d’acide phosphorique n’intervient pas.

### Q43
> [!INDICATION]
> L’équivalence concerne le diiode qui restait après l’étape 3. Lire le nombre de thiosulfates requis pour chaque diiode dans (IV.2).

#### Solution

La burette a délivré $C_sV_e=1{,}24\times10^{-4}\ \mathrm{mol}$ de thiosulfate à l’équivalence. La stœchiométrie impose deux moles de thiosulfate par mole de diiode :

$$\boxed{n_{\mathrm{I_2},e}=\frac{C_sV_e}{2}=6{,}20\times10^{-5}\ \mathrm{mol}}.$$

Il s’agit de la quantité **consommée pendant l’étape 4**, donc de celle qui était encore présente **au début** de cette étape ; il ne s’agit pas de la quantité restant après décoloration.

### Q44
> [!INDICATION]
> Écrire un partage de la quantité de diiode introduite entre ses deux partenaires successifs : vitamine C d’abord, thiosulfate ensuite.

#### Solution

Il y avait initialement environ $100\ \mathrm{\mu mol}$ de diiode. Le thiosulfate en a retrouvé $62{,}0\ \mathrm{\mu mol}$. La différence a donc réagi avec l’acide ascorbique. Dans (IV.1), une molécule de diiode oxyde une molécule d’acide ascorbique, d’où, pour la prise d’essai,

$$n_{\mathrm{AscH_2}}=C_{\mathrm{I_2}}V_2-\frac{C_sV_e}{2}\simeq3{,}8\times10^{-5}\ \mathrm{mol}.$$

Cette quantité est celle que contenaient les 10,0 mL de jus prélevés. Ainsi

$$\boxed{C(\mathrm{AscH_2})=\frac{C_{\mathrm{I_2}}V_2-C_sV_e/2}{V_0}\simeq3{,}8\times10^{-3}\ \mathrm{mol\,L^{-1}}}.$$

> [!PIEGE]
> Diviser par le volume final dans l’erlenmeyer donnerait une concentration dans le mélange de dosage. On cherche au contraire la concentration dans le jus d’origine.

### Q45
> [!INDICATION]
> Choisir l’opération sur la concentration molaire et la masse molaire qui laisse des grammes par litre.

#### Solution

Chaque mole d’acide ascorbique pèse 176 g. La concentration massique se calcule donc en multipliant :

$$C_m=M_{\mathrm{AscH_2}}\,C(\mathrm{AscH_2}).$$

L’application numérique donne **$C_m\simeq0{,}67\ \mathrm{g\,L^{-1}}$**, soit environ **67 mg pour 100 mL** de jus. Cette seconde expression représente la même teneur, non une nouvelle dilution.

## Partie V — Étude d’un conservateur agroalimentaire, l’acide benzoïque

La dissolution du solide et la dissociation acide-base de la molécule dissoute sont deux équilibres différents. La distinction devient essentielle lors de l’ajout de soude.

### Q46
> [!INDICATION]
> Écrire un quotient sans dimension. Identifier l’espèce présente sous forme de corps pur et celle présente en solution.

#### Solution

Pour (V.1), une mole de $\mathrm{PhCOOH(s)}$ donne une mole de $\mathrm{PhCOOH(aq)}$. Le quotient à l’équilibre est

$$K(T)=\frac{a_{\mathrm{PhCOOH(aq)},\mathrm{eq}}}{a_{\mathrm{PhCOOH(s)}}}.$$

L’activité du solide pur vaut un dès lors que la phase solide est présente. En solution diluée, avec la concentration standard $c^\circ=1\ \mathrm{mol\,L^{-1}}$ :

$$a_{\mathrm{PhCOOH(aq)}}\simeq\frac{[\mathrm{PhCOOH}]}{c^\circ}.$$

**La constante fixe la concentration moléculaire de saturation** : $[\mathrm{PhCOOH}]_{\mathrm{sat}}\simeq c^\circ K(T)$. S’il existe également du benzoate, la concentration analytique totale dissoute est la somme des concentrations de la molécule et de l’ion ; ce n’est pas cette somme qui figure dans le quotient de (V.1).

### Q47
> [!INDICATION]
> Convertir la recommandation en unités de solubilité molaire pour la comparer à la saturation à 298 K.

> [!INDICATION]
> Si le tracé de la figure 7 manque, chercher dans la figure B une relation numérique donnant la constante à la température voulue.

#### Solution

La concentration molaire visée est

$$c_{\mathrm{visée}}=\frac{0{,}3\ \mathrm{g\,L^{-1}}}{122\ \mathrm{g\,mol^{-1}}}\simeq2{,}5\ \mathrm{mmol\,L^{-1}}.$$

Sur la figure 7 originale, il suffirait de comparer cette valeur à l’ordonnée à 298 K. On dispose ici d’une autre détermination : la figure B donne $\ln K=6{,}73-3{,}08\times10^3/T$ pour $T$ en kelvins. À 298 K, le logarithme vaut environ $-3{,}61$, d’où $K\simeq2{,}7\times10^{-2}$.

La solution saturée contient donc environ **$27\ \mathrm{mmol\,L^{-1}}$ d’acide moléculaire**, soit environ $3{,}3\ \mathrm{g\,L^{-1}}$. La teneur recommandée est plus de dix fois plus petite. Même sans compter l’acide présent sous forme benzoate, **la dissolution ne limite pas cette utilisation** dans les conditions étudiées.

### Q48
> [!INDICATION]
> Déterminer si le chauffage favorise ou défavorise la dissolution, puis traduire cette observation dans la relation de Van’t Hoff.

#### Solution

La saturation augmente lorsqu’on chauffe. La régression de la figure B le confirme : le terme négatif proportionnel à $1/T$ devient moins négatif quand $T$ augmente, donc $\ln K$ augmente. Or

$$\frac{\mathrm d\ln K}{\mathrm dT}=\frac{\Delta_r H^\circ}{RT^2}.$$

Le dénominateur est positif ; ainsi **$\Delta_r H^\circ>0$**. Le chauffage favorise le sens endothermique, qui est ici le passage de l’acide solide à l’acide dissous.

### Q49
> [!INDICATION]
> Choisir le graphe sur lequel la loi de Van’t Hoff intégrée donne directement une droite de pente liée à l’enthalpie.

> [!INDICATION]
> Vérifier si la variable horizontale est $T$ ou $1/T$ avant de décider du signe et de l’unité de la pente.

#### Solution

À $\Delta_r H^\circ$ constante, on peut écrire la loi différentielle sous la forme

$$\mathrm d\ln K=-\frac{\Delta_r H^\circ}{R}\,\mathrm d(1/T).$$

La pente du graphe de $\ln K$ en fonction de $1/T$ vaut donc $-\Delta_r H^\circ/R$. L’équation de droite donnée dans la figure B indique une pente de $-3{,}08\times10^3\ \mathrm K$. Par identification,

$$\boxed{\Delta_r H^\circ=8{,}314\times3{,}08\times10^3\ \mathrm{J\,mol^{-1}}\simeq+25{,}6\ \mathrm{kJ\,mol^{-1}}}.$$

On peut contrôler la lecture sur le dernier graphe : si $\ln K=b-\Delta_r H^\circ/(RT)$, alors $T\ln K=bT-\Delta_r H^\circ/R$. Sur **ce** graphe, c’est l’ordonnée à l’origine et non la pente qui redonne $-3{,}08\times10^3\ \mathrm K$.

> [!PIEGE]
> Le facteur d’échelle de l’axe $1/T$ sert à lire ses graduations. Il ne faut pas l’appliquer une seconde fois à la pente déjà écrite dans l’équation de la régression.

### Q50
> [!INDICATION]
> Séparer deux temps : l’effet de la neutralisation sur l’acide dissous, puis la réponse de l’équilibre avec le solide.

#### Solution

Les ions sodium sont spectateurs. Les ions hydroxyde captent un proton de l’acide dissous :

$$\mathrm{PhCOOH(aq)}+\mathrm{OH^-}\longrightarrow\mathrm{PhCOO^-}+\mathrm{H_2O}.$$

Cette réaction consomme la **forme moléculaire** de l’acide. À partir d’une solution en équilibre avec le solide, elle fait donc baisser le quotient de (V.1) au-dessous de $K(36\ ^\circ\mathrm C)$. Pour rétablir l’équilibre, du solide passe en solution : **le déplacement se fait vers la droite**.

Il ne faut pas confondre cette tendance initiale à la baisse avec la concentration finale. **S’il reste du solide**, l’acide moléculaire dissous retrouve sa concentration de saturation, soit environ $3{,}94\times10^{-2}\ \mathrm{mol\,L^{-1}}$ à 36 °C, alors que du benzoate s’est formé en solution. **Si le solide est épuisé**, rien ne garantit le retour à cette concentration. À température fixée, l’ajout de base a modifié le quotient réactionnel, pas la constante de dissolution.

## Bilan

- **Choisir le système avant de signer les échanges.** Le fluide reçoit la chaleur utile dans les deux réfrigérateurs ; le coût est de la chaleur pour l’absorption et du travail pour la compression.
- **Associer un bilan à un organe.** Le détendeur conserve l’enthalpie, le compresseur idéal conserve l’entropie, les deux échangeurs conservent chacun la pression. Un seul de ces résultats ne permet pas de reconstruire les autres.
- **Distinguer variation totale et contributions.** Le matériau magnétique peut changer de température à entropie totale constante parce que son entropie magnétique change.
- **Tenir deux comptes dans un dosage en retour.** La burette renseigne sur l’excès restant ; la différence avec l’apport initial renseigne sur la vitamine C. On rapporte ensuite cette quantité au volume de jus prélevé.
- **Identifier la forme chimique qui figure dans $K$.** C’est la concentration de l’acide moléculaire que le solide fixe à saturation. Consommer cette forme permet de dissoudre davantage de solide sans modifier $K$.
