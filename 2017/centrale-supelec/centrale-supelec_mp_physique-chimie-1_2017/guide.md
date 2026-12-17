# Centrale-Supélec MP — Physique-chimie 1 2017 · Corrigé guidé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | GPT-6.2 Astra | max · vitesse non renseignée | non renseignée | — |

## Présentation du sujet

Le fil conducteur est une question de mesure : **que peut-on apprendre de la pesanteur en observant un mouvement vertical ?** À l'échelle d'un saut depuis la stratosphère, il faut séparer l'action de la pesanteur de celle de l'air. À l'échelle du micromètre, le poids d'un neutron intervient dans une équation d'onde ; l'observable expérimentale n'est plus une trajectoire, mais un nombre de neutrons transmis.

- **Partie I, Q1 à Q5.** Théorème de Gauss, énergie mécanique, dynamique avec traînée. La dernière question est ouverte : il faut choisir et annoncer un modèle, l'étalonner sur les documents, puis discuter l'estimation obtenue.
- **Parties II.A à II.C, Q6 à Q18.** Le rebond classique sert de référence à deux déterminations des niveaux d'énergie : intégration sur une orbite de phase, puis résolution d'un problème aux limites. Le formulaire suffit pour utiliser la fonction d'Airy.
- **Partie II.D, Q19 à Q38.** On suit les neutrons dans trois éléments successifs : un guide qui prépare l'état, un miroir qui l'excite, un guide qui analyse l'état de sortie. Il faut distinguer énergie horizontale et énergie verticale, probabilité par rebond et transmission du guide, pulsation et fréquence.

**Gestion possible des quatre heures :** 45 minutes pour I, 65 minutes pour II.A à II.C, 115 minutes pour II.D et 15 minutes de vérification. Les deux grandes parties sont indépendantes : mieux vaut laisser provisoirement Q5 que retarder tout le travail sur le neutron. Les bilans d'énergie, les dimensions, le puits infini et la durée d'un rebond sont des points d'entrée courts. Pour les questions plus longues, essayer la première indication avant de lire la suivante.

## Partie I — Un saut supersonique

Le calcul du champ donne à la fois sa valeur de surface et la distance sur laquelle il varie sensiblement. Pour le saut, on pourra simplifier ce champ ; on ne pourra pas simplifier de la même manière la densité de l'air.

## I.A — Champ de pesanteur créé par la Terre immobile

### Q1
> [!INDICATION]
> Partir de l'analogie avec le flux du champ électrostatique. Vérifier le signe sur une sphère centrée sur une masse ponctuelle.

#### Solution

**I.A.1)** Soit $S$ une surface fermée, $\mathrm d\vec S$ son élément d'aire orienté vers l'extérieur et $M_{\mathrm{int}}$ la somme des masses qu'elle enferme. Le théorème de Gauss pour la gravitation s'écrit

$$\boxed{\oiint_S\vec g\cdot\mathrm d\vec S=-4\pi\mathcal G M_{\mathrm{int}}.}$$

En effet, pour une masse ponctuelle au centre d'une sphère, le champ est dirigé vers le centre, à l'opposé de la normale sortante. Le flux est négatif. Le théorème s'applique aussi à une surface qui n'est pas une sphère.

### Q2
> [!INDICATION]
> Séparer les deux questions de symétrie : qu'est-ce qui fixe la direction du champ en un point ? Qu'est-ce qui relie les champs en deux points différents ?

> [!INDICATION]
> Choisir ensuite une surface sur laquelle le produit scalaire du flux est constant. Pour un point intérieur, établir quelle fraction du volume total elle renferme.

#### Solution

**I.A.2)** Un plan contenant $O$ et $M$ laisse la boule inchangée par réflexion. Comme le champ gravitationnel est un vecteur polaire, sa composante normale au plan doit être nulle en $M$. L'intersection de tous ces plans est la droite $OM$ : $\vec g=g_r\vec e_r$. Deux points d'une même sphère centrée en $O$ s'échangent par rotation ; la distribution étant invariante par cette rotation, $g_r$ a la même valeur aux deux points.

Sur la sphère de rayon $r$, le flux est donc $4\pi r^2g_r(r)$. À l'extérieur, le théorème de Gauss fait intervenir $M_T$ :

$$\boxed{\vec g=-\frac{\mathcal G M_T}{r^2}\vec e_r\qquad (r\geq R_T).}$$

À l'intérieur, la densité est uniforme et les volumes de deux boules sont dans le rapport des cubes de leurs rayons. La masse à utiliser est $M_T r^3/R_T^3$, d'où

$$\boxed{\vec g=-\frac{\mathcal G M_T}{R_T^3}\overrightarrow{OM}\qquad (r\leq R_T).}$$

Cette dernière écriture est valable même en $O$, où $\vec e_r$ n'est pas défini. Les deux expressions coïncident en $R_T$.

> [!METHODE]
> La symétrie simplifie le **membre de gauche** du théorème de Gauss ; la masse intérieure détermine son **membre de droite**. On ne remplace le flux par « champ fois aire » qu'après le travail de symétrie.

### Q3
> [!INDICATION]
> Se placer à la frontière entre les deux domaines. Utiliser le rayon dans l'unité compatible avec celle de $\mathcal G$.

#### Solution

**I.A.3)** La donnée $g=9{,}81\ \mathrm{m\,s^{-2}}$ est une norme, donc $g=\mathcal G M_T/R_T^2$ à la surface de la Terre immobile du modèle. Avec un rayon de $6{,}37\times10^6\ \mathrm m$ :

$$\boxed{M_T=\frac{gR_T^2}{\mathcal G}\simeq5{,}97\times10^{24}\ \mathrm{kg}.}$$

Le produit $gR_T^2$ a la dimension $L^3T^{-2}$ ; la division par $\mathcal G$ donne bien une masse.

## I.B — Le saut de Felix Baumgartner

### Q4
> [!INDICATION]
> Chercher la dernière position à laquelle le son peut être atteint si l'altitude de départ est juste suffisante.

#### Solution

**I.B.1)** Sans air, la vitesse augmente pendant toute la chute. Au seuil recherché, le sauteur arrive juste à la vitesse $c$ au sol. On suppose qu'il part au repos. Entre le départ à la hauteur $H$ et le sol, son énergie potentielle diminue de $mgH$, son énergie cinétique augmente de $mc^2/2$. D'où

$$\boxed{H_{\min}=\frac{c^2}{2g}\simeq5{,}89\ \mathrm{km}.}$$

La masse du sauteur n'intervient pas. À cette hauteur, $H_{\min}/R_T$ est de l'ordre de $10^{-3}$ : employer la valeur de surface de $g$ sur tout le trajet est cohérent.

### Q5
> [!INDICATION]
> La masse du sauteur, son aire projetée et le coefficient de traînée ne sont pas donnés. Quelle donnée de vitesse permet de les éliminer d'un bilan de forces ?

> [!INDICATION]
> Distinguer l'altitude à laquelle la vitesse passe par un maximum de l'altitude d'où il faut partir pour atteindre ce maximum.

> [!INDICATION]
> Pour trouver la distance d'accélération, utiliser l'altitude plutôt que le temps comme variable indépendante. Le carré de la vitesse vérifie une équation plus simple que la vitesse elle-même.

#### Solution

**I.B.2)** **Étalonner la traînée.** Prenons $z$ vers le haut et $v=-\dot z$ positif à la descente. La pesanteur est pratiquement constante à l'échelle du saut, mais non la densité de l'air. Dans le modèle isotherme, introduisons $b=RT/(M_ag)$. À titre de choix de modélisation, prenons $T=250\ \mathrm K$, d'où $b=7{,}33\ \mathrm{km}$. En quelques dizaines de kilomètres, la densité varie donc de plusieurs facteurs $e$.

Le document 1 fournit une vitesse terminale, pas le produit $KA$. Supposons que l'équilibre correspondant soit réalisé à la fin de la chute libre. Celle-ci se termine à $z_t=38{,}9694-36{,}4026=2{,}5668\ \mathrm{km}$. En écrivant $mg=KA\rho(z_t)v_t^2$ et en gardant $KA$ constant, on peut rapporter la traînée en tout point au poids :

$$\frac{F_D(z,v)}{mg}=\exp\left(-\frac{z-z_t}{b}\right)\frac{v^2}{v_t^2}.$$

**Trouver où la vitesse est maximale.** La dynamique selon la descente donne $\dot v=g(1-F_D/(mg))$. La densité croît à mesure que le sauteur descend ; il peut donc commencer par accélérer, puis ralentir. Pour un lâcher juste assez haut, sa vitesse maximale vaut $c$. Au maximum, la traînée égale le poids. L'altitude correspondante se calcule sans connaître l'altitude de départ :

$$z_*=z_t+b\ln(c^2/v_t^2)\simeq23{,}9\ \mathrm{km}.$$

Ce n'est **pas** la réponse finale : il est impossible, en partant au repos à $z_*$, d'y avoir déjà la vitesse du son. Même en négligeant la traînée pendant l'accélération, il faudrait ajouter les $5{,}89\ \mathrm{km}$ de Q4 ; on a ainsi une borne inférieure d'environ $30\ \mathrm{km}$ dans le modèle choisi.

**Remonter jusqu'au point de lâcher.** Soient $s=(z-z_*)/b$ et $w=v^2/c^2$. La relation $\mathrm d(v^2)/\mathrm dz=-2\dot v$ évite toute division problématique par la vitesse dans l'équation obtenue. En notant $\beta=2gb/c^2$, on doit résoudre

$$\frac{\mathrm dw}{\mathrm ds}-\beta e^{-s}w=-\beta,$$

avec $w(0)=1$ au maximum. On intègre vers les $s$ positifs, donc **vers l'amont** de la trajectoire. Après multiplication par $\exp(\beta e^{-s})$, le membre de gauche est une dérivée de produit. La première valeur $s_0$ pour laquelle $w=0$ vérifie

$$\int_0^{s_0}\exp(\beta e^{-u})\,\mathrm du=\frac{e^\beta}{\beta}.$$

L'intégrande est positif ; une quadrature suivie d'une dichotomie donne $s_0\simeq1{,}36$ pour $\beta\simeq1{,}24$. Il faut donc une descente d'accélération d'environ $10\ \mathrm{km}$ avant le maximum. Partir plus haut que ce seuil donne déjà une vitesse non nulle au passage à l'altitude seuil, donc une vitesse plus élevée à $z_*$.

$$\boxed{z_{\mathrm{départ,min}}\simeq23{,}9\ \mathrm{km}+10\ \mathrm{km}\simeq34\ \mathrm{km}.}$$

Le départ réel à près de $39\ \mathrm{km}$ est cohérent avec une vitesse maximale supérieure à $340\ \mathrm{m\,s^{-1}}$. Il ne s'agit pas d'une détermination au kilomètre près : le choix de $T$, le point d'étalonnage de $v_t$, les variations de posture, de coefficient de traînée et de célérité locale du son limitent le modèle.

> [!METHODE]
> Dans une estimation ouverte, une mesure d'équilibre peut remplacer plusieurs paramètres inconnus. Il faut préciser **à quel endroit** l'équilibre est supposé réalisé : ici, l'altitude détermine la densité qui intervient dans l'étalonnage.

## Partie II — États stationnaires d'un neutron dans le champ de pesanteur

On étudie d'abord le seul mouvement vertical. Le sol de la situation classique deviendra le miroir de la situation quantique ; le point de retournement classique, lui, ne deviendra pas une paroi.

## II.A — Échelle caractéristique de hauteur

### Q6
> [!INDICATION]
> Relier la force à la dérivée du potentiel sur le demi-axe accessible. Examiner séparément les phases de vol et le rebond.

#### Solution

**II.A.1)** La composante verticale du poids est $-mg$. Comme $F_z=-\mathrm dV/\mathrm dz$, le potentiel a une pente positive. Le choix $V(0)=0$ fixe la constante et donne $V(z)=mgz$ pour $z\geq0$. La région $z<0$ est exclue par un potentiel infini.

Au départ la particule est immobile : son énergie mécanique est $mgH$. En vol, seule une force conservative travaille. Au rebond, l'énergie potentielle ne varie pas et la vitesse change de signe sans changer de norme. **La même énergie $E=mgH$ est donc conservée d'un vol au suivant.**

```text
Énergie
   ^                  / potentiel
 E |-----------------*---------
   |             /   :
   |         /       :
   |     /           :
  0+-----------------H--------> z
```

La distance verticale entre l'horizontale et la droite du potentiel représente l'énergie cinétique dans le domaine accessible.

### Q7
> [!INDICATION]
> À une altitude quelconque, écrire l'énergie totale comme somme du potentiel local et de l'énergie demandée.

#### Solution

**II.A.2)** L'énergie totale n'ayant pas varié depuis le lâcher, $E_c(z)+mgz=mgH$. Il vient

$$\boxed{E_c(z)=mg(H-z).}$$

Elle est nulle pour $z=H$ et maximale juste avant ou juste après le rebond. Ces deux cas limites vérifient le signe.

### Q8
> [!INDICATION]
> Pour transformer un mouvement déterministe en loi de présence, imaginer une photographie prise à un instant tiré au hasard sur une période.

> [!INDICATION]
> Compter les traversées d'une tranche de largeur $\mathrm dz$ pendant la même période que celle utilisée pour normaliser.

#### Solution

**II.A.3)** Le mouvement est possible là où la particule peut aller sans pénétrer dans le sol et sans avoir une énergie cinétique négative : c'est l'intervalle fermé $[0,H]$. La norme de sa vitesse s'y déduit de Q7 :

$$|v_z|=\sqrt{2g(H-z)}.$$

Pour $z<H$, le temps passé dans une tranche d'épaisseur $\mathrm dz$ à la descente est $\mathrm dz/|v_z|$. S'y ajoute la même durée à la montée. La période entre deux passages successifs au sommet vaut $T_b=2\sqrt{2H/g}$. Le rapport du temps de séjour à la période vaut alors

$$\boxed{\mathrm dP_{\mathrm{cl}}=\frac{\mathrm dz}{2\sqrt{H(H-z)}}\qquad (0\leq z<H).}$$

La densité est nulle hors du domaine accessible. Pour vérifier la normalisation, calculons la probabilité d'être sous une hauteur $u$ comprise entre $0$ et $H$ :

$$\int_0^u\frac{\mathrm dz}{2\sqrt{H(H-z)}}=1-\sqrt{1-u/H}.$$

Elle tend bien vers $1$ quand $u$ tend vers $H$. Allure du graphe sur le domaine de vol :

```text
densité classique
  ^                   : H, asymptote à gauche
  |                  /:
  |                 / :
  |              __/  :
  |         ____/     :
  | o______/          :
  +-0-----------------H--------> z
```

La valeur à droite de $0$ est $1/(2H)$ ; la montée devient de plus en plus raide. On photographie plus souvent la particule près de son point de retournement, où elle va lentement.

> [!PIEGE]
> Une densité infinie à la limite $z\to H^-$ n'est pas une probabilité infinie. Une probabilité se calcule sur une **largeur** : ici, la probabilité d'être dans les derniers $\delta z$ vaut $\sqrt{\delta z/H}$ et tend vers zéro avec $\delta z$.

### Q9
> [!INDICATION]
> Utiliser que la constante de Planck a la dimension d'une énergie multipliée par un temps.

#### Solution

**II.A.4)** On a $[\hbar]=ML^2T^{-1}$, $[g]=LT^{-2}$ et $[m]=M$. Le quotient sous la racine cubique a donc pour dimension

$$\frac{M^2L^4T^{-2}}{LT^{-2}M^2}=L^3.$$

Ainsi **$[\ell_g]=L$**. C'est une hauteur construite à partir de l'inertie du neutron, de la pesanteur et de la constante quantique.

### Q10
> [!INDICATION]
> Considérer le travail à fournir pour élever le neutron d'une longueur caractéristique dans le champ uniforme.

#### Solution

**II.A.5)** L'énergie potentielle augmente de $mg\ell_g$ entre les altitudes $z$ et $z+\ell_g$. Le quantum au sens d'**échelle caractéristique** est

$$\boxed{\varepsilon_g=mg\ell_g.}$$

La définition de $\ell_g$ entraîne aussi $\hbar^2/(2m\ell_g^2)=mg\ell_g$. C'est cette identité qui rendra égaux les coefficients du terme cinétique et du terme de potentiel dans l'équation sans dimension. Elle donne $\varepsilon_g=(m\hbar^2g^2/2)^{1/3}$.

### Q11
> [!INDICATION]
> Tout calculer d'abord en unités SI. Pour la conversion finale, se demander s'il faut multiplier ou diviser l'énergie en joules par la valeur d'un électron-volt.

#### Solution

**II.A.6)** En introduisant la masse $1{,}67\times10^{-27}\ \mathrm{kg}$ du neutron dans la définition, on trouve

$$\boxed{\ell_g=\left(\frac{\hbar^2}{2gm^2}\right)^{1/3}\simeq5{,}86\times10^{-6}\ \mathrm m.}$$

L'énergie $mg\ell_g$ est d'environ $9{,}60\times10^{-32}\ \mathrm J$. En divisant cette valeur numérique par $1{,}60\times10^{-19}$ :

$$\boxed{\varepsilon_g\simeq6{,}00\times10^{-13}\ \mathrm{eV},\ \text{soit }0{,}600\ \mathrm{peV}.}$$

Une hauteur de quelques micromètres est accessible à un montage mécanique, mais l'énergie gravitationnelle correspondante est très inférieure à un électron-volt.

### Q12
> [!INDICATION]
> Classer les quatre catégories par longueur d'onde de de Broglie. Puis distinguer la vitesse du faisceau de sa composante qui fait monter le neutron.

#### Solution

**II.A.7)** À masse fixée, la longueur d'onde de de Broglie $h/(mv)$ est d'autant plus grande que la particule est lente. Parmi les catégories proposées, les **neutrons ultrafroids** ont la plus faible énergie et sont les meilleurs candidats à l'observation des effets ondulatoires recherchés.

Il ne s'ensuit pas que l'énergie totale typique de ces neutrons soit déjà de l'ordre du peV. Pour sonder une hauteur de l'ordre de $\ell_g$, c'est à l'énergie **verticale** qu'il faut imposer cette échelle. La vitesse verticale au miroir est alors de l'ordre de

$$\sqrt{\frac{2\varepsilon_g}{m}}=\sqrt{2g\ell_g}\simeq1{,}1\times10^{-2}\ \mathrm{m\,s^{-1}}.$$

Un faisceau de vitesse horizontale de quelques mètres par seconde est compatible avec une telle sélection verticale. C'est le rôle de la géométrie étudiée en II.D.

## II.B — Approche semi-classique

### Q13
> [!INDICATION]
> Le document 3 donne une recette sur une orbite fermée. Identifier ici l'abscisse, l'impulsion conjuguée et les deux extrémités du trajet en position.

> [!INDICATION]
> Sur la branche de retour, l'impulsion et le sens d'intégration changent tous deux de signe. Examiner aussi le segment de l'orbite associé au choc sur le miroir.

#### Solution

**II.B)** Pour une énergie verticale $E$, l'extrémité haute est $H=E/(mg)$. La conservation de l'énergie classique donne une branche montante d'impulsion $+\sqrt{2m(E-mgz)}$ et une branche descendante d'impulsion opposée. À $z=0$, le rebond referme l'orbite dans le plan $(z,p_z)$ par un saut d'impulsion qui ne contribue pas à $\int p_z\,\mathrm dz$, puisque $\mathrm dz=0$ pendant ce saut.

Les contributions de montée et de descente s'ajoutent. Avec le changement de variable $u=E-mgz$ :

$$\begin{aligned}
S&=2\int_0^{E/(mg)}\sqrt{2m(E-mgz)}\,\mathrm dz\\
 &=\frac{2\sqrt{2m}}{mg}\int_0^E\sqrt u\,\mathrm du\\
 &=\frac{4\sqrt{2m}}{3mg}E^{3/2}.
\end{aligned}$$

Comme $\varepsilon_g^{3/2}=\hbar g\sqrt{m/2}$, cette action vaut $(4\hbar/3)(E/\varepsilon_g)^{3/2}$. Le document impose $S=nh$ avec $h=2\pi\hbar$. On en déduit

$$\boxed{E_n^{\mathrm{sc}}=\varepsilon_g\left(\frac{3\pi n}{2}\right)^{2/3}.}$$

La hauteur de retournement est la même puissance de $n$ multipliée par $\ell_g$. Les niveaux ne sont donc pas régulièrement espacés.

> [!PIEGE]
> L'intégrale sur la seule montée n'est pas l'action du cycle. Par ailleurs, la règle **donnée dans le document** porte sur un multiple de $h$, et non de $\hbar$.

## II.C — Détermination des états stationnaires par résolution de l'équation de Schrödinger

### Q14
> [!INDICATION]
> Examiner la dépendance temporelle d'un état d'énergie bien définie, puis celle de son module carré.

#### Solution

**II.C.1)** Pour un hamiltonien indépendant du temps, un état stationnaire est un état propre d'énergie : sa dépendance temporelle est un simple facteur de phase commun à toute la fonction d'onde,

$$\psi(z,t)=\varphi(z)e^{-iEt/\hbar}.$$

La densité $|\psi(z,t)|^2=|\varphi(z)|^2$ ne varie pas. Plus généralement, les distributions des mesures d'observables sans dépendance explicite en temps sont constantes. **Stationnaire ne signifie pas immobile** : l'énergie cinétique du neutron n'est pas nécessairement nulle.

### Q15
> [!INDICATION]
> Effectuer le changement de variable dans la dérivée seconde avant de diviser l'équation par l'échelle d'énergie.

#### Solution

**II.C.2)** Dans la zone accessible, on part de l'équation en variable physique :

$$-\frac{\hbar^2}{2m}\frac{\mathrm d^2\varphi}{\mathrm dz^2}+mgz\varphi=E\varphi.$$

Une dérivation en $z$ apporte un facteur $1/\ell_g$ par rapport à la dérivation en $\zeta$. Le coefficient cinétique devient $\hbar^2/(2m\ell_g^2)$ ; le potentiel devient $mg\ell_g\zeta$. Les deux coefficients dimensionnés sont précisément $\varepsilon_g$. Après division :

$$\boxed{-\varphi''(\zeta)+\zeta\varphi(\zeta)=\varepsilon\varphi(\zeta)\qquad(\zeta>0).}$$

> [!METHODE]
> Une bonne adimensionnalisation ne consiste pas seulement à renommer les variables. Ici, elle ramène tous les couples $(m,g)$ à la **même** équation ; seules les unités de hauteur et d'énergie changent.

### Q16
> [!INDICATION]
> Le bord gauche est une paroi infinie. Le bord droit n'est pas une paroi : quelle condition physique y remplace celle du miroir ?

#### Solution

**II.C.3)** Le neutron ne peut pas se trouver dans le miroir : $\varphi$ est nulle à gauche et **$\varphi(0)=0$**. Sur le demi-axe positif, il faut pouvoir normaliser l'état, donc intégrer $|\varphi|^2$ jusqu'à l'infini. Pour les solutions de cette équation dans un potentiel croissant, cela sélectionne la branche telle que **$\varphi(\zeta)\to0$ quand $\zeta\to+\infty$**.

On n'impose pas $\varphi'(0)=0$. Pour l'équation différentielle régulière du côté droit, une valeur et une dérivée toutes deux nulles au même point donneraient la solution identiquement nulle.

### Q17
> [!INDICATION]
> Appliquer la condition au miroir à la solution décalée. Prendre garde au signe de l'argument de la fonction d'Airy.

#### Solution

**II.C.4)** La fonction proposée, $\mathcal N\operatorname{Ai}(\zeta-\varepsilon)$, décroît à l'infini. Pour satisfaire en plus à la condition en $\zeta=0$, il faut que **$-\varepsilon$**, et non $\varepsilon$, soit un zéro de $\operatorname{Ai}$. Les deux zéros les plus proches de l'origine donnent les deux énergies les plus basses.

| Rang | Zéro du formulaire | $E_n/\varepsilon_g$ | Résultat de Q13 | Écart relatif du semi-classique |
|---|---:|---:|---:|---:|
| 1 | $-2{,}34$ | **$2{,}34$** | $2{,}81$ | $+20\,\%$ |
| 2 | $-4{,}09$ | **$4{,}09$** | $4{,}46$ | $+9\,\%$ |

La règle approchée donne l'ordre de grandeur et l'ordre des niveaux, mais elle est moins bonne pour le fondamental. Sur ces deux valeurs, l'écart **relatif** diminue avec le rang.

### Q18
> [!INDICATION]
> Pour chaque état, repérer quelle partie du graphe de $\operatorname{Ai}$ est parcourue lorsque $z$ va du miroir à l'infini.

> [!INDICATION]
> Suivre séparément les zéros de la fonction, ses extrema et le point où son argument s'annule. Ces trois repères n'ont pas la même signification.

#### Solution

**II.C.5)** La densité par unité de hauteur est $p_n(z)=|\mathcal N_n|^2\operatorname{Ai}^2(z/\ell_g-\varepsilon_n)$ sur $z\geq0$. Pour la tracer, on part du zéro $-\varepsilon_n$ sur le graphe de la fonction d'Airy, on parcourt le graphe vers la droite, puis on élève les ordonnées au carré. Les lobes négatifs deviennent positifs ; les zéros restent des zéros.

- **État 1.** Au miroir, on part du dernier zéro d'Airy avant les arguments positifs. Il n'y a ensuite aucun nœud : la densité part de zéro, atteint un maximum, puis décroît. À $H_1=\varepsilon_1\ell_g$, son argument vaut zéro, mais $\operatorname{Ai}(0)$ n'est pas nul.
- **État 2.** On part cette fois de l'avant-dernier zéro. Le dernier zéro est atteint pour $z_N/\ell_g-\varepsilon_2=-\varepsilon_1$, soit $z_N\simeq10{,}3\ \mu\mathrm m$. Il y a deux lobes séparés par ce nœud. La densité décroît après le deuxième maximum.

Allures schématiques, sans échelle verticale commune :

```text
p1 : miroir 0  ↗  maximum  ↘  valeur finie en H1  ↘  0 à l'infini

p2 : miroir 0  ↗  maximum  ↘  0 en zN  ↗  maximum
                                           ↘  valeur finie en H2  ↘  0 à l'infini
```

Classiquement, les altitudes supérieures à $H_n$ sont inaccessibles et la densité diverge lorsqu'on approche $H_n$ par la gauche. En mécanique quantique, elle est **finie au point de retournement**, puis non nulle et rapidement décroissante au-delà : c'est la queue de la fonction d'onde en région classiquement interdite. Une autre différence est la présence de zéros de densité, au miroir et, pour le deuxième état, dans le domaine de vol lui-même.

## II.D — Spectroscopie résonante gravitationnelle

Le mouvement horizontal fixe la durée de séjour dans chaque élément. Le mouvement vertical détermine le niveau d'énergie, donc la possibilité d'être transmis. Ces deux rôles de la vitesse doivent rester distincts tout au long de la partie.

## II.D.1) Niveaux d'énergie dans le guide à neutrons

### Q19
> [!INDICATION]
> Faire agir séparément la dérivée en temps, le laplacien horizontal et le laplacien vertical sur le produit des facteurs de la fonction d'onde.

#### Solution

**II.D.1.a)** Le facteur $\exp(i(kx-\omega t))$ est une onde plane progressive de de Broglie. Le neutron a une impulsion horizontale $\hbar k$ et une énergie de translation horizontale $E_x=\hbar^2 k^2/(2m)$. L'onde plane traduit l'absence d'action mécanique selon $x$ dans le modèle.

Le membre $i\hbar\partial_t\psi_I$ apporte un terme $E$ venant de la phase verticale et un terme $\hbar\omega$ venant de l'onde horizontale. La dérivée seconde en $x$ donne $-k^2\psi_I$ ; il n'y a pas de dépendance en $y$. Après simplification des exponentielles communes :

$$(E+\hbar\omega)\varphi_I=-\frac{\hbar^2}{2m}\varphi_I''+\left(\frac{\hbar^2k^2}{2m}+mgz\right)\varphi_I.$$

La relation de dispersion donnée assure que les deux termes horizontaux sont égaux. Il reste

$$\boxed{-\frac{\hbar^2}{2m}\varphi_I''+mgz\,\varphi_I=E\varphi_I.}$$

L'énergie notée $E$ dans la suite est bien l'énergie **verticale**, non l'énergie totale du faisceau.

### Q20
> [!INDICATION]
> Oublier le potentiel de pesanteur ne supprime pas les conditions aux bords. Résoudre l'équation libre avec ces deux conditions.

#### Solution

**II.D.1.b)** Pour cette question seulement, le neutron est libre selon $z$ entre $0$ et $H$, mais son onde s'annule aux deux extrémités. Le problème aux limites est exactement celui du puits de potentiel infiniment profond. Une fonction propre non nulle a une énergie cinétique positive. En posant $k_z^2=2mE/\hbar^2$, l'équation devient $\varphi_I''+k_z^2\varphi_I=0$.

Le cosinus est éliminé par la condition au miroir. Il reste un sinus qui doit s'annuler en $H$ : $k_zH=n\pi$, avec $n\geq1$, car $n=0$ ne donne pas d'état. D'où

$$\boxed{E_{\infty,n}=\frac{\pi^2\hbar^2n^2}{2mH^2}.}$$

### Q21
> [!INDICATION]
> Comparer la variation du potentiel entre les deux parois à l'énergie cinétique du fondamental du puits. Pour l'autre limite, se demander si l'onde atteint sensiblement le plafond.

#### Solution

**II.D.1.c)** Écrivons $s=H/\ell_g$. La variation de potentiel vaut $\varepsilon_gs$ et l'énergie du fondamental du puits sans gravité vaut $\varepsilon_g\pi^2/s^2$. Le rapport « variation de potentiel sur énergie de confinement » est donc $s^3/\pi^2$. Il tend vers zéro quand $s\ll1$ : **le confinement entre les deux parois l'emporte sur la pesanteur**. Dans ce régime,

$$\ln\varepsilon_1\simeq\ln(\pi^2)-2\ln s.$$

La pente de l'asymptote log-log est donc **$-2$**, quelle que soit la base du logarithme.

Dans la limite $s\gg1$, le plafond est dans la queue évanescente du fondamental. L'état tend vers celui trouvé avec un miroir inférieur seul. On retrouve l'asymptote horizontale **$\varepsilon_1=2{,}34$**.

### Q22
> [!INDICATION]
> La valeur portée en abscisse n'est pas la hauteur en micromètres. Former d'abord le rapport qui figure sur l'axe de la figure 6.

#### Solution

**II.D.1.d)** L'abscisse est $s=25{,}5/5{,}86\simeq4{,}35$. Sur la figure complète, il faut se placer entre $1$ et $10$ à cette abscisse **en échelle logarithmique**, remonter jusqu'à la courbe et lire l'ordonnée. Le fondamental est déjà proche de sa valeur sans plafond : la réponse est **environ $2{,}3$ à $2{,}4$** en unités de $\varepsilon_g$.

On peut contrôler cette réponse sans prétendre lire une courbe effacée par l'extraction. Pour une énergie d'essai, intégrer

$$y''=(\zeta-\varepsilon)y$$

depuis $y(0)=0$, $y'(0)=1$. Cette pente arbitraire fixe seulement l'échelle de l'onde. La valeur au plafond, $y(s)$, doit s'annuler pour une énergie propre. Par exemple, avec un pas $\delta=s/N$ petit, on peut partir de $y_0=0$, $y_1\simeq\delta$ et itérer

$$y_{j+1}=2y_j-y_{j-1}+\delta^2(j\delta-\varepsilon)y_j.$$

En cherchant la première annulation de $y_N$ en fonction de $\varepsilon$ et en affinant le pas, on la situe **entre $2{,}34$ et $2{,}35$**. C'est un résultat du modèle à deux parois, pas une lecture au centième sur la figure.

## II.D.2) Absorption sélective des neutrons dans le guide

### Q23
> [!INDICATION]
> Choisir le sommet comme origine des temps pour calculer une demi-durée de vol. Utiliser ensuite l'indépendance des deux mouvements.

#### Solution

**II.D.2.a)** À partir du sommet, la vitesse verticale initiale est nulle. La distance descendue au bout de $t$ vaut $gt^2/2$. La chute jusqu'au miroir dure donc $\sqrt{2H_n/g}$. Par réversibilité du vol sans dissipation, la montée a la même durée. Pendant le vol complet, la composante horizontale de la vitesse ne change pas, d'où la portée

$$\boxed{L_n=2v_x\sqrt{\frac{2H_n}{g}}.}$$

Ce résultat porte sur la trajectoire **classique associée** au niveau par le modèle d'absorption ; il ne donne pas une trajectoire suivie par l'onde stationnaire.

### Q24
> [!INDICATION]
> Appliquer d'abord le seul critère de collision classique. Le mot « susceptibles » demande-t-il une transmission certaine ?

#### Solution

**II.D.2.b)** Le plafond est à $25{,}5\ \mu\mathrm m$. Les sommets à $13{,}4$ et $24{,}0\ \mu\mathrm m$ sont en dessous ; le troisième, à $32{,}4\ \mu\mathrm m$, est au-dessus. Les hauteurs croissant avec l'énergie verticale, le troisième niveau et les suivants sont bloqués par collision selon la règle de l'énoncé.

**Les énergies susceptibles d'être transmises sont $E_1$ et $E_2$.** Pour elles, il n'y a pas de collision sur la trajectoire classique, mais l'onde peut atteindre l'absorbeur. Il faut donc un second calcul pour savoir si les deux niveaux sont transmis en proportions comparables.

### Q25
> [!INDICATION]
> Distinguer la condition classique d'accès à une région et la condition d'annulation d'une fonction d'onde dans cette région.

#### Solution

**II.D.2.c)** Pour une barrière de hauteur supérieure à son énergie, une particule classique ne peut pas passer. En mécanique quantique, l'onde peut pénétrer dans la région interdite et son amplitude n'est pas nécessairement nulle de l'autre côté d'une barrière de largeur finie. Il en résulte une **probabilité de transmission par effet tunnel**.

Dans un microscope à effet tunnel, un courant électronique peut ainsi circuler entre une pointe conductrice et un échantillon très proche sans contact matériel. Dans le guide, c'est le recouvrement de la queue de l'onde avec l'absorbeur qui rend possible une perte même pour $H_n<H$.

### Q26
> [!INDICATION]
> Utiliser la hauteur de trajectoire fournie pour le modèle d'absorption. Mettre les trois longueurs dans la même unité avant de calculer l'exponentielle.

#### Solution

**II.D.2.d)** Le niveau 1 laisse un intervalle classiquement interdit de largeur $H-H_1=25{,}5-13{,}4=12{,}1\ \mu\mathrm m$. En unités de $\ell_g$, cette largeur est d'environ $2{,}06$. L'exposant est donc négatif et voisin de $-5{,}93$. On obtient

$$\boxed{T_1\simeq\exp\left[-2\left(\frac{H-H_1}{\ell_g}\right)^{3/2}\right]\simeq2{,}66\times10^{-3}.}$$

Il s'agit d'environ $0{,}27\,\%$ de perte **par passage au sommet**, pas de la perte totale dans le guide.

### Q27
> [!INDICATION]
> Conditionner la survie au passage suivant par la survie à tous les passages précédents.

#### Solution

**II.D.2.e)** Pour être encore présent après $p+1$ rebonds, le neutron doit avoir survécu aux $p$ premiers, puis au passage supplémentaire. Le modèle attribue toujours la même probabilité conditionnelle $1-T_1$ à ce dernier événement. On a donc

$$P_{p+1}=(1-T_1)P_p.$$

À l'entrée $P_0=1$. La suite est géométrique :

$$\boxed{P_p=(1-T_1)^p.}$$

L'addition directe de $p$ probabilités de perte serait incorrecte : au deuxième passage, seule la population qui a survécu au premier peut être absorbée.

### Q28
> [!INDICATION]
> Combien de sommets sont rencontrés par longueur de vol $L_1$ ? Prendre ensuite le logarithme de la loi discrète.

#### Solution

**II.D.2.f)** La formule exacte du modèle par essais est $P(x)=(1-T_1)^{p(x)}$, où $p(x)$ compte les sommets effectivement franchis. À un passage près selon la phase d'entrée, $p(x)$ vaut $x/L_1$. En traitant ce nombre comme continu, on écrit

$$P(x)\simeq\exp\left(\frac{x}{L_1}\ln(1-T_1)\right).$$

La longueur de décroissance serait donc $-L_1/\ln(1-T_1)$. Comme $T_1$ est très petit, $\ln(1-T_1)=-T_1+O(T_1^2)$. À l'ordre retenu dans le sujet :

$$\boxed{P(x)\simeq e^{-x/D_1},\qquad D_1=\frac{L_1}{T_1}.}$$

> [!METHODE]
> Une perte faible par événement, répétée à intervalles réguliers, donne une atténuation exponentielle à grande échelle. La longueur caractéristique est grande devant l'espacement des événements quand la probabilité de perte est petite.

### Q29
> [!INDICATION]
> Former la longueur d'absorption avec les résultats précédents. La comparaison pertinente pour chaque état est avec la longueur du guide, pas seulement avec la longueur de l'autre état.

#### Solution

**II.D.2.g)** Avec $v_x=6{,}50\ \mathrm{m\,s^{-1}}$ et la hauteur $H_1$ fournie, la portée $2v_x\sqrt{2H_1/g}$ vaut $0{,}0215\ \mathrm m$. En divisant par la probabilité calculée en Q26 :

$$\boxed{D_1\simeq8{,}1\ \mathrm m.}$$

Le neutron parcourt $D=0{,}150\ \mathrm m$, soit environ sept portées au niveau 1, mais seulement $0{,}019$ longueur d'absorption de cet état. Sa probabilité de survie est voisine de $e^{-0{,}019}\simeq0{,}98$. En revanche, $D/D_2=15{,}0/3{,}73\simeq4{,}0$ : le guide s'étend sur plusieurs longueurs d'absorption du deuxième état.

**Le guide fournit surtout des neutrons dans le fondamental.** Ce résultat affine Q24 : « possible pour le niveau 2 » ne signifiait pas « probable pour le niveau 2 ».

## II.D.3) Mesure de l'intensité du champ de pesanteur

### Q30
> [!INDICATION]
> Considérer une translation sans rotation et déterminer le sens de la force d'inertie lorsque le miroir accélère vers le haut.

#### Solution

**II.D.3.a)** Le référentiel $\mathcal R'$ est accéléré de $a(t)\vec e_z$ par rapport au laboratoire supposé galiléen. Une origine en mouvement oscillant ne définit pas un référentiel galiléen, même si sa vitesse moyenne est nulle. Dans les axes en translation du miroir, il faut ajouter au poids la force d'inertie d'entraînement $-ma(t)\vec e_z$.

À temps fixé, la relation force-potentiel impose $-\partial V_{ie}/\partial z=-ma(t)$. En choisissant l'origine du potentiel en $z=0$ :

$$\boxed{V_{ie}(z,t)=ma(t)z.}$$

On pourrait ajouter une fonction du temps indépendante de $z$ sans modifier la force. Avec ce choix, le coefficient de $z$ dans le potentiel total est $m(g+a(t))$ : lorsque le miroir accélère vers le haut, le poids apparent augmente.

### Q31
> [!INDICATION]
> Isoler d'abord le hamiltonien du problème sans excitation. Quels termes de la dérivée temporelle sont déjà pris en compte par le choix des phases ?

> [!INDICATION]
> Après cette simplification, projeter l'équation successivement sur chacun des deux états. Ne pas appliquer l'orthogonalité à un produit qui contient aussi le facteur $z$.

#### Solution

**II.D.3.b)** Écrivons $\widehat H=\widehat H_0+ma(t)z$. Les états du miroir fixe vérifient $\widehat H_0\varphi_j=E_j\varphi_j$. Dans la dérivée temporelle de $c_j e^{-iE_jt/\hbar}$, le terme provenant de l'exponentielle, une fois multiplié par $i\hbar$, est exactement $E_jc_j e^{-iE_jt/\hbar}$. Il se simplifie avec l'action de $\widehat H_0$. Reste l'égalité de fonctions de $z$ :

$$i\hbar\sum_{j=1,3}\dot c_j e^{-iE_jt/\hbar}\varphi_j(z)
=ma(t)\sum_{j=1,3}c_j e^{-iE_jt/\hbar}z\varphi_j(z).$$

Pour isoler l'inconnue $\dot c_i$, multiplions par $\varphi_i(z)$, réelle, et intégrons de $0$ à $+\infty$. À gauche, seule subsiste la contribution $j=i$ par orthonormalité. À droite, les intégrales sont les $Z_{ij}$ et pas les symboles de Kronecker. Multiplier enfin par $e^{iE_it/\hbar}$ donne

$$i\hbar\dot c_i=ma(t)\sum_{j=1,3} Z_{ij}e^{i(E_i-E_j)t/\hbar}c_j.$$

Dans la première ligne, $E_1-E_3$ est négatif ; dans la seconde, $E_3-E_1$ est positif. Comme $Z_{31}=Z_{13}$, il vient bien

$$\boxed{i\hbar\dot c_1=ma(t)\left(Z_{11}c_1+Z_{13}e^{-i\Omega_R t}c_3\right),}$$

$$\boxed{i\hbar\dot c_3=ma(t)\left(Z_{13}e^{i\Omega_R t}c_1+Z_{33}c_3\right).}$$

> [!METHODE]
> Un contrôle des phases est possible sans refaire le calcul : les coefficients de couplage de $3$ vers $1$ et de $1$ vers $3$ doivent être conjugués. Le hamiltonien est hermitien et la somme des populations doit se conserver sur le miroir non absorbant.

### Q32
> [!INDICATION]
> Revenir à l'élément du montage immédiatement en amont du miroir oscillant. Distinguer l'état physique préparé de sa phase globale.

#### Solution

**II.D.3.c)** À $t=0$, le neutron vient de franchir le premier guide, qui transmet presque uniquement le niveau 1. Le niveau 3, en particulier, est arrêté. En négligeant les imperfections de préparation et dans la description à deux états, la population initiale du niveau 1 est l'unité, celle du niveau 3 est nulle.

Cela fixe $|c_1(0)|=1$ et $c_3(0)=0$. La phase globale de l'état étant arbitraire, on choisit **$c_1(0)=1$**.

### Q33
> [!INDICATION]
> Mettre l'accélération à zéro dans les équations projetées, et non dans les facteurs de phase des états propres.

#### Solution

**II.D.3.d)** Sans accélération, les seconds membres des deux équations s'annulent. Les amplitudes $c_j$ restent constantes. Avec la préparation précédente, **$c_1(t)=1$ et $c_3(t)=0$**. La fonction verticale reste $\varphi_1(z)e^{-iE_1t/\hbar}$ : elle évolue en phase, mais il ne se produit aucun échange de population. Le second guide doit donc transmettre le neutron avec la forte transmission du fondamental.

### Q34
> [!INDICATION]
> Comparer les populations, pas les phases complexes. Dans le couplage, décomposer le cosinus en deux exponentielles et rechercher une phase qui varie lentement.

#### Solution

**II.D.3.e)** Le miroir oscillant impose une perturbation périodique $ma_0z\cos(\Omega t)$. Son élément $Z_{13}$ couple les deux niveaux, de sorte qu'un neutron injecté dans l'état 1 peut être détecté dans l'état 3. Pendant l'interaction, **les populations oscillent** et $|c_1|^2+|c_3|^2=1$.

Dans l'équation pour $c_3$, le produit qui entraîne la transition contient

$$e^{i\Omega_R t}\cos(\Omega t)
=\tfrac12\left(e^{i(\Omega_R+\Omega)t}+e^{i(\Omega_R-\Omega)t}\right).$$

Loin de l'accord, les contributions au transfert tendent à se compenser au fil des cycles. À l'accord **$\Omega=\Omega_R$**, l'un des termes est constant : l'excitation peut accumuler ses effets et produire un transfert de grande amplitude, jusqu'à une inversion de population pour une durée appropriée. C'est la résonance associée à $\hbar\Omega=E_3-E_1$.

À l'accord, les courbes à comparer pour différentes accélérations décrivent des échanges d'autant plus rapides que $a_0$ est grand. Il faut distinguer la **pulsation de l'excitation résonante**, fixée par l'écart d'énergie, et la **cadence des échanges de population**, qui dépend aussi de l'amplitude du couplage. Aucune lecture de période chiffrée sur la figure 8 n'est nécessaire.

### Q35
> [!INDICATION]
> Pour relier les courbes temporelles au flux mesuré, préciser quel état traverse le deuxième guide et à quel instant il faut évaluer sa population.

> [!INDICATION]
> Une plus grande accélération implique-t-elle nécessairement davantage de neutrons excités à la **sortie**, si une conversion inverse est possible avant cette sortie ?

#### Solution

**II.D.3.f)** Au premier creux, le montage réalise la suite suivante :

1. le premier guide prépare surtout des neutrons dans l'état 1 ;
2. au voisinage de $464\ \mathrm{Hz}$, le miroir transfère une partie importante de cette population dans l'état 3 ;
3. le deuxième guide transmet bien l'état 1 mais élimine l'état 3, dont la hauteur de rebond dépasse $H$.

Le détecteur voit donc un **creux** à résonance, et non un pic, précisément parce qu'il est placé après le deuxième guide. À un facteur de transmission près, le nombre détecté mesure $|c_1(\tau)|^2$ à l'instant $\tau=d/v_x$ où le neutron quitte le miroir oscillant.

À $a_0=0$, il n'y a aucune conversion. Si $a_0$ augmente, l'échange de population s'accélère ; à durée $\tau$ fixée, la proportion excitée commence par augmenter, et le minimum du nombre détecté baisse. Pour une excitation plus forte encore, l'échange peut **dépasser le premier maximum de conversion** : une partie de la population est déjà revenue vers l'état 1 à l'instant $\tau$. Le minimum remonte donc, sans que la condition de résonance ait disparu.

Le second creux relève du même mécanisme avec un écart d'énergie plus grand. Il s'agit de la transition **$1\to4$**, également identifiée dans la légende scientifique extraite avec la figure 9. Cet état ne passe pas non plus le second guide. Le système limité à $1$ et $3$ explique la première résonance, pas les deux simultanément.

### Q36
> [!INDICATION]
> Relier d'abord la fréquence à un écart d'énergie physique et non à un écart sans dimension. Isoler ensuite la dépendance de l'échelle d'énergie en $g$.

> [!INDICATION]
> Une fois $g$ exprimé comme une puissance de la fréquence, utiliser une différentielle logarithmique pour propager l'incertitude.

#### Solution

**II.D.3.g)** L'écart des valeurs absolues des zéros d'Airy du troisième et du premier niveaux est $\Delta\varepsilon=5{,}52-2{,}34=3{,}18$. Il est sans dimension. L'écart d'énergie physique est $\Delta\varepsilon\,\varepsilon_g$. À la résonance mesurée en hertz :

$$2\pi\hbar f_R=\Delta\varepsilon\left(\frac{m\hbar^2g^2}{2}\right)^{1/3}.$$

Le cube de cette équation contient $g^2$ ; en prenant sa racine positive on trouve

$$g=\sqrt{\frac{2\hbar}{m}}\left(\frac{2\pi f_R}{\Delta\varepsilon}\right)^{3/2}.$$

Avec $464\ \mathrm{Hz}$, cela donne $g\simeq9{,}84\ \mathrm{m\,s^{-2}}$. Pour propager l'incertitude donnée, on traite les constantes et les valeurs tabulées comme fixées. La loi $g\propto f_R^{3/2}$ entraîne

$$\frac{u(g)}{g}\simeq\frac{3}{2}\frac{u(f_R)}{f_R}.$$

L'incertitude relative est donc de $0{,}32\,\%$, soit $u(g)\simeq0{,}032\ \mathrm{m\,s^{-2}}$. En arrondissant ensemble la valeur et son incertitude :

$$\boxed{g=(9{,}84\pm0{,}03)\ \mathrm{m\,s^{-2}}.}$$

> [!PIEGE]
> Ici $\varepsilon_g$ doit rester une fonction de l'**inconnue** $g$. Réutiliser sa valeur numérique de Q11, calculée en supposant $g=9{,}81\ \mathrm{m\,s^{-2}}$, rendrait le raisonnement circulaire.

### Q37
> [!INDICATION]
> Écrire une position sinusoïdale autour d'une position moyenne. Comparer l'amplitude de sa dérivée seconde à la donnée expérimentale.

#### Solution

**II.D.3.h)** À la fréquence de résonance, on peut écrire la cote du miroir $z_m(t)=\bar z_m-A_m\cos(2\pi f_Rt)$ pour obtenir une accélération proportionnelle à $+\cos(2\pi f_Rt)$. Les amplitudes de position et d'accélération sont donc reliées par $a_0=(2\pi f_R)^2 A_m$. D'où

$$\boxed{A_m=\frac{6{,}10}{(2\pi\times464)^2}\ \mathrm m\simeq0{,}718\ \mu\mathrm m.}$$

Il s'agit de l'amplitude autour de la position moyenne, pas du déplacement crête à crête. Elle ne représente qu'environ $12\,\%$ de $\ell_g$ et moins de $3\,\%$ de $H$. Une oscillation si petite peut néanmoins donner une accélération appréciable en raison du carré de la pulsation.

### Q38
> [!INDICATION]
> Le formulaire relie durée d'interaction et largeur spectrale. Sur une courbe présentant un creux, construire un niveau à mi-chemin entre le fond du creux et la transmission hors résonance.

> [!INDICATION]
> Pour le contrôle cinématique, identifier la longueur de l'élément qui **excite** le neutron, et non celle de l'élément qui le prépare.

#### Solution

**II.D.3.i)** Notons $R_0$ la transmission locale hors résonance et $R_{\min}$ la transmission minimale du creux $1\to3$. Sur la courbe originale, on tracerait l'horizontale de niveau $(R_0+R_{\min})/2$. Les abscisses de ses intersections avec les deux flancs, $f_-$ et $f_+$, donnent une largeur caractéristique $\Delta f=f_+-f_-$. Le formulaire porte sur la **pulsation** ; après conversion, la durée spectrale estimée est

$$\boxed{\tau_{\mathrm{spectre}}\sim\frac{2\pi}{2\pi\Delta f}=\frac{1}{f_+-f_-}.}$$

C'est une estimation de durée : le coefficient numérique précis dépend de la définition de largeur et du profil de raie. Dans le texte fourni, les deux flancs ne sont pas restitués. La mention « entre $400$ et $500\ \mathrm{Hz}$ » localise le premier creux ; elle ne signifie pas que sa largeur à mi-profondeur est $100\ \mathrm{Hz}$.

On dispose en revanche d'une estimation cinématique indépendante du tracé. La longueur active est $d=20{,}0\ \mathrm{cm}$ et le neutron la parcourt à $v_x=6{,}50\ \mathrm{m\,s^{-1}}$, donc

$$\boxed{\tau_{\mathrm{cin}}=\frac{d}{v_x}=3{,}08\times10^{-2}\ \mathrm s.}$$

La comparaison attendue est ainsi **une durée de quelques dizaines de millisecondes**, correspondant à une largeur de l'ordre de $1/\tau_{\mathrm{cin}}=32{,}5\ \mathrm{Hz}$. Cette dernière valeur est prédite par la géométrie ; elle ne constitue pas une seconde mesure effectuée sur la figure 9.

> [!PIEGE]
> L'incertitude de $1{,}0\ \mathrm{Hz}$ sur la **position du centre** de la résonance n'est pas la **largeur de la résonance**. Ces deux informations n'interviennent pas dans la même question.

## Bilan

Trois distinctions permettent de reconstruire l'essentiel de l'épreuve :

- **Équilibre des forces et histoire du mouvement.** Pour le saut, équilibrer poids et traînée trouve l'altitude de la vitesse maximale. Il faut encore calculer la distance nécessaire pour acquérir cette vitesse.
- **Point de retournement et condition aux limites.** Le poids détermine une hauteur classique $E/(mg)$ ; seul le miroir impose un zéro de l'onde. La distinction explique à la fois le spectre d'Airy, la queue de probabilité et l'absorption sélective.
- **Préparation, excitation et détection.** Une transition entre niveaux devient mesurable parce que le second guide ne transmet pas également les deux états. La position fréquentielle du creux renseigne sur $g$, sa profondeur sur la population transférée en fin d'interaction, et sa largeur sur la durée d'interaction.

Pour retravailler le sujet, on peut refaire sans aide la normalisation de Q8, la fermeture de l'orbite en Q13 et la projection de Q31. Ces trois calculs vérifient respectivement que l'on compte correctement les temps de séjour, les branches d'un cycle et les phases relatives de deux états.
