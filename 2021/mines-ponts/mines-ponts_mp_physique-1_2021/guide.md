# Mines-Ponts MP — Physique 1 2021 · Corrigé guidé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

**Rédaction** · GPT-6.2 Astra Max · vitesse non renseignée

## Présentation du sujet

Comment mesurer une énergie microscopique avec un microscope et une horloge ? Perrin compte d'abord des grains à différentes hauteurs, puis il suit les déplacements de grains individuels. La première expérience donne une **longueur**, la seconde une **longueur au carré par unité de temps**. L'enjeu du problème est de relier chacune à $k_BT_0$, par deux raisonnements différents.

| Partie | Questions | Outils et objectif |
|---|---|---|
| I | Q1–Q7 | Gaz parfait localement à l'équilibre, statique des fluides, facteur de Boltzmann. |
| II | Q8–Q14 | Chute avec frottement, flux de particules opposés, exploitation d'un profil exponentiel. |
| III | Q15–Q20 | Équation de Langevin, équipartition, passage de la vitesse au déplacement quadratique moyen. |
| IV | Q21–Q24 | Conjugaison, construction de rayons et puissance du microscope réglé pour l'œil au repos. |

**Organisation possible des 3 h, sans calculatrice :** 30 min pour I, 50 min pour II, 50 min pour III et 35 min pour IV, ce qui laisse 15 min pour la lecture initiale et les vérifications. Les bilans de forces et les Q16–Q17 sont abordables indépendamment des mesures graphiques. Le passage le plus délicat est la moyenne en Q18 : préciser *quel produit* a une moyenne nulle évite de faire disparaître l'agitation que le modèle cherche à expliquer.

Les points des figures 1 et 2 manquent dans l'extrait. On donne la procédure de lecture que l'on appliquerait à l'original et des contrôles théoriques d'ordre de grandeur, sans présenter ces derniers comme des mesures.

## Partie I — Équilibre vertical d'un gaz à la température ambiante

On utilise d'abord le gaz parfait à l'échelle du récipient pour estimer sa dilution. On appliquera ensuite la même loi **localement** : la température est uniforme, mais cela n'impose pas l'uniformité de la pression.

### Q1
> [!INDICATION]
> Raisonner sur une mole : quel volume contient-elle aux conditions ambiantes ? Quel volume occupent ses molécules si on les représente par les sphères proposées ?

#### Solution

On choisit $T_0=293\,\mathrm K$, température ambiante, et $P_0=10^5\,\mathrm{Pa}$, pression atmosphérique usuelle. En appliquant $PV=nRT$ à une mole, on trouve :

$$V_m=\frac{RT_0}{P_0}\simeq2\times10^{-2}\,\mathrm{m^3\,mol^{-1}}$$

Une centaine de picomètres correspond à $R_m\simeq10^{-10}\,\mathrm m$. Il y a $N_A$ sphères par mole ; leur volume cumulé est donc de l'ordre de $3\times10^{-6}\,\mathrm{m^3}$ pour une mole. Pour $n$ moles, les deux volumes sont multipliés par $n$ : la fraction cherchée ne dépend pas de la taille du récipient.

$$\boxed{\frac{V_{\rm sphères}}{V}=\frac{4\pi N_A R_m^3 P_0}{3RT_0}\simeq10^{-4}}$$

> [!METHODE]
> Dans un calcul d'ordre de grandeur comportant un cube, convertir d'abord le rayon en mètres. Garder les valeurs non arrondies dans le quotient et n'arrondir que le résultat.

### Q2
> [!INDICATION]
> Séparer les deux approximations du modèle : l'une concerne la place prise par les particules, l'autre les forces qu'elles exercent les unes sur les autres.

#### Solution

Les particules d'un gaz parfait sont assimilées à des points, sans interaction mutuelle en dehors d'éventuels chocs élastiques très brefs. À l'équilibre, la pression, le volume et la température obéissent à $PV=nRT$. Le modèle n'exclut pas une force **extérieure**, telle que le poids.

La fraction $10^{-4}$ trouvée en Q1 rend négligeable le volume propre. Une autre façon de lire le résultat consiste à évaluer $(V_m/N_A)^{1/3}$ : la distance typique entre centres est de quelques nanomètres, contre un rayon moléculaire d'environ $0{,}1\,\mathrm{nm}$. **Le gaz est dilué**. Le modèle parfait est donc plausible aux conditions choisies pour un gaz ordinaire ; un calcul de volume seul ne permettrait pas d'écarter de fortes attractions, par exemple à proximité d'une condensation.

### Q3
> [!INDICATION]
> Pour savoir si le haut du récipient est accessible, comparer un *écart* d'énergie potentielle sur la hauteur disponible à l'énergie d'agitation thermique.

#### Solution

Une molécule de masse $m_m=M/N_A$ a pour énergie cinétique de translation $\frac12m_m v^2$. En prenant le fond pour référence, son énergie potentielle est $m_mgz$. Numériquement :

$$m_m=\frac{30\times10^{-3}}{6{,}0\times10^{23}}\,\mathrm{kg}\simeq5\times10^{-26}\,\mathrm{kg}$$

Élever cette molécule d'un mètre coûte environ $5\times10^{-25}\,\mathrm J$. Par comparaison, l'équipartition sur les trois directions de translation donne :

$$\langle E_{cm}\rangle=\frac32 k_BT_0\simeq6\times10^{-21}\,\mathrm J$$

Même sur quelques mètres, le gain d'énergie potentielle est très petit devant l'énergie d'agitation. **La gravité favorise légèrement le bas, mais n'y rassemble pas toutes les molécules.** C'est l'ampleur de ce biais que calculent les questions suivantes.

### Q4
> [!INDICATION]
> Dans une tranche de volume $S\,dz$, exprimer le nombre de moles de deux façons, puis faire le bilan des forces verticales sur la tranche.

> [!INDICATION]
> La face inférieure et la face supérieure ne subissent pas la même pression. Écrire les deux forces avant de passer à la dérivée.

#### Solution

L'équilibre thermodynamique local permet d'écrire $P(z)\,dV=dn\,RT_0$. Par définition de la masse volumique, $M\,dn=\rho(z)\,dV$. On en déduit :

$$\rho(z)=\frac{M}{RT_0}P(z)$$

La pression sur la face inférieure pousse vers le haut. La pression sur la face supérieure et le poids poussent vers le bas. Les forces latérales n'ont pas de composante verticale. La somme projetée sur l'axe ascendant vérifie :

$$P(z)S-P(z+dz)S-\rho(z)gS\,dz=0$$

En divisant par $S\,dz$ et en passant à la limite, il vient $dP/dz=-\rho(z)g$. L'équation cherchée est donc :

$$\boxed{\frac{dP}{dz}=-\frac{Mg}{RT_0}P(z)}$$

> [!PIEGE]
> Remplacer tout de suite $\rho$ par une constante donnerait une pression affine en $z$. C'est une bonne approximation sur une très petite hauteur, pas la loi exacte pour le gaz isotherme.

### Q5
> [!INDICATION]
> Intégrer l'équation à température constante. Sur quelques mètres, est-il ensuite nécessaire de conserver l'exponentielle complète pour évaluer la chute de pression ?

#### Solution

La dérivée logarithmique de $P$ est constante. L'intégrale de $dP/P$ entre le sol et l'altitude $z$ vaut $-Mgz/(RT_0)$. En utilisant la condition au sol :

$$\boxed{\frac{P(z)}{P_0}=\exp(-z/H)=A(z)}$$

$$\boxed{H=\frac{RT_0}{Mg}=\frac{k_BT_0}{m_mg}}$$

Avec une masse molaire de $30\times10^{-3}\,\mathrm{kg\,mol^{-1}}$, la hauteur caractéristique est d'environ $8\times10^3\,\mathrm m$. Sur quelques mètres, le développement $1-e^{-h/H}\simeq h/H$ donne :

$$\frac{P_0-P(h)}{h}\simeq\frac{P_0}{H}\simeq10\,\mathrm{Pa\,m^{-1}}$$

Une différence de quelques dizaines de pascals, sur un fond de $10^5\,\mathrm{Pa}$, est en général trop petite pour un manomètre ordinaire gradué pour des mesures de l'ordre du bar. Ce n'est pas une impossibilité de principe : un manomètre différentiel adéquat la détecterait.

Pour de l'eau liquide, assimilée à un fluide de masse volumique constante, on obtient $\mu_e g\simeq10^4\,\mathrm{Pa\,m^{-1}}$. Sur la même hauteur, la différence est environ mille fois plus grande et devient **facilement mesurable**.

### Q6
> [!INDICATION]
> Dans l'exposant, isoler ce qui dépend de l'altitude. Quelle est la dimension du numérateur si le dénominateur est $k_BT_0$ ?

#### Solution

En remplaçant $H$ par sa valeur, on reconnaît :

$$A(z)=\exp\left[-\frac{m_mgz}{k_BT_0}\right]$$

Ainsi **$E(z)=m_mgz$ est le coût en énergie potentielle du passage de $0$ à $z$**. À température uniforme, la pression est proportionnelle au nombre de molécules par unité de volume. Deux éléments de même volume n'ont donc pas la même population moyenne : le rapport de la population en hauteur à celle au sol vaut $A(z)$.

C'est l'interprétation du facteur de Boltzmann. Une différence d'énergie petite devant $k_BT_0$ modifie peu les populations ; une différence positive de plusieurs $k_BT_0$ raréfie fortement l'état le plus haut en énergie. Le facteur est **relatif** : $A(0)=1$ ne signifie pas que toutes les molécules sont au sol.

### Q7
> [!INDICATION]
> Vérifier ce que compte $c_g$ : des moles ou des molécules ? Choisir en conséquence la forme de l'équation d'état.

#### Solution

Une tranche de volume $dV$ contient $dn=P(z)dV/(RT_0)$ moles. Il s'ensuit que $c_g(z)=P(z)/(RT_0)$. Le dénominateur étant indépendant de $z$, la concentration suit exactement le profil de pression :

$$\boxed{c_g(z)=c_{g0}A(z)}$$

$$\boxed{c_{g0}=\frac{P_0}{RT_0}\simeq4\times10^1\,\mathrm{mol\,m^{-3}}}$$

> [!PIEGE]
> $P/(k_BT_0)$ serait correct pour un **nombre de molécules** par mètre cube, pas pour une concentration molaire. Dans la partie II, en revanche, $c$ comptera bien des particules.

## Partie II — Étude d'un équilibre de sédimentation

Le point de départ est une chute déterministe sous l'effet du poids apparent. Le profil stationnaire ne se comprend qu'en ajoutant à ce transport descendant un transport par diffusion.

### Q8
> [!INDICATION]
> Distinguer les actions qui subsisteraient sur un grain immobile de celle qui change de sens si la vitesse s'inverse.

#### Solution

Le poids est $\vec P=m_b\vec g$. La différence des pressions du liquide sur le grain donne la poussée d'Archimède, opposée au poids du volume de liquide déplacé :

$$\vec\Pi=-\mu_e V_b\vec g$$

Le liquide exerce aussi la force visqueuse $\vec f=-\alpha\vec v$. Au lâcher, cette dernière est nulle. Dès que le grain descend, elle est dirigée vers le haut. Comme $\mu_b>\mu_e$, la poussée seule ne compense pas le poids : le grain initialement au repos accélère vers le bas. Ce bilan décrit la chute à l'échelle où les chocs moléculaires ne sont pas suivis individuellement.

### Q9
> [!INDICATION]
> L'axe est ascendant, mais la grandeur positive demandée est la vitesse de *chute*. Fixer sa relation avec la composante algébrique de la vitesse.

> [!INDICATION]
> Chercher d'abord une solution constante de l'équation du mouvement, puis étudier l'écart à cette solution.

#### Solution

On écrit $\vec v=-v\hat e_z$. Le poids et la poussée réunis ont pour résultante $(m_b-\mu_eV_b)\vec g$. En projetant sur la direction descendante, on obtient :

$$m_b\dot v=(\mu_b-\mu_e)V_b g-\alpha v$$

La quantité qui joue le rôle d'une masse dans la force motrice est donc $\boxed{m^\ast=(\mu_b-\mu_e)V_b}$. Elle vaut environ $7\times10^{-18}\,\mathrm{kg}$. On parle de masse « apparente » parce qu'elle tient compte de la poussée ; ce n'est pas le coefficient de l'accélération dans la loi de Newton.

En régime permanent, l'accélération s'annule : la force visqueuse équilibre le poids apparent. On obtient $\boxed{v_\ell=m^\ast g/\alpha}$, de l'ordre de $10^{-8}\,\mathrm{m\,s^{-1}}$. L'écart $v-v_\ell$ obéit à une équation homogène de constante de temps $\tau=m_b/\alpha$. La condition de lâcher donne :

$$\boxed{v(t)=v_\ell\left(1-e^{-t/\tau}\right)}$$

$$\tau=\frac{4{,}1\times10^{-17}}{4{,}5\times10^{-9}}\,\mathrm s\simeq9\times10^{-9}\,\mathrm s$$

> [!METHODE]
> Contrôler la solution aux deux extrémités : au lâcher la vitesse est nulle et la pente est positive ; à long terme la vitesse est constante, bien que les forces prises séparément ne soient pas nulles.

### Q10
> [!INDICATION]
> Un flux à travers une section s'obtient en multipliant la densité de flux normale par l'aire. En déduire les unités avant de raisonner sur les signes.

> [!INDICATION]
> Considérer les grains situés entre le fond imperméable et un plan horizontal quelconque. Leur nombre ne varie pas à l'équilibre.

#### Solution

Une densité de flux particulaire compte les grains qui franchissent une unité de surface pendant une unité de temps. Son unité est $\mathrm{m^{-2}\,s^{-1}}$. Le gradient $dc/dz$ s'exprime en $\mathrm{m^{-4}}$ ; la loi de Fick impose donc pour $D$ l'unité $\mathrm{m^2\,s^{-1}}$.

À travers toute section, la chute donne un flux vertical $-cv_\ell$. La diffusion donne un flux $-Dc'(z)$, positif si la concentration décroît vers le haut. Aucun grain ne traverse le fond. La conservation du nombre de grains sous la section exige donc que **le flux total à travers elle soit nul** :

$$-cv_\ell-Dc'(z)=0$$

L'intégration avec $c(0)=c_0$ donne :

$$\boxed{c(z)=c_0e^{-z/H_b}}$$

$$\boxed{H_b=\frac{D}{v_\ell}=\frac{6\pi\eta R_bD}{m^\ast g}}$$

C'est la fonction $A(z)$ du sujet, avec $H_b$ à la place de la hauteur du gaz. Une diffusion plus forte augmente $H_b$ : elle rend la population plus uniforme.

> [!PIEGE]
> La stationnarité seule impose un flux total **constant**. C'est l'absence de transport à travers le fond qui fixe cette constante à zéro. Ni le flux de chute ni le flux de diffusion n'est nul séparément.

### Q11
> [!INDICATION]
> Calculer le travail à fournir contre la résultante du poids et de la poussée. Comparer ensuite les exposants des deux expressions du profil d'équilibre.

#### Solution

Quand un grain monte de $dz$, le travail des forces conservatives est $-m^\ast g\,dz$. La variation d'énergie potentielle est l'opposé de ce travail ; avec le fond pour référence, $E_p^\ast(z)=m^\ast gz$.

La description statistique à la température $T_0$ prévoit le facteur $\exp[-m^\ast gz/(k_BT_0)]$. Pour retrouver le profil de Q10 à toute hauteur, les coefficients de $z$ doivent coïncider :

$$\frac{v_\ell}{D}=\frac{m^\ast g}{k_BT_0}$$

La vitesse limite étant proportionnelle au poids apparent, celui-ci se simplifie. Il reste la relation de Stokes-Einstein :

$$\boxed{D=\frac{k_BT_0}{\alpha}=\frac{k_BT_0}{6\pi\eta R_b}}$$

On lit aussi $\boxed{H_b=k_BT_0/(m^\ast g)}$. Le coefficient de diffusion ne dépend pas de la différence de masse volumique, alors que la hauteur de sédimentation en dépend.

### Q12
> [!INDICATION]
> Le nombre $N$ est une somme sur les grains de toutes les tranches, et non la concentration au fond multipliée par le volume entier.

#### Solution

Dans la tranche d'épaisseur $dz$, le nombre moyen de grains est $dN=Sc(z)\,dz$. Avant toute approximation sur la borne supérieure, on a :

$$N=Sc_0\int_0^{h_1}e^{-z/H_b}\,dz$$

$$N=Sc_0H_b(1-e^{-h_1/H_b})$$

Lorsque $e^{-h_1/H_b}$ est négligeable devant 1, la normalisation s'écrit :

$$\boxed{c_0=\frac{N}{S H_b}}$$

Le produit $S H_b$ est un volume. La formule revient à dire qu'une colonne uniforme de concentration $c_0$ et de hauteur $H_b$ contiendrait autant de grains que la colonne exponentielle de hauteur infinie.

### Q13
> [!INDICATION]
> Les tranches ont le même volume observé. Chercher une combinaison de deux comptages qui élimine ce volume, ainsi que la concentration inconnue au fond.

> [!INDICATION]
> Pour tester la borne infinie, revenir au terme précisément négligé en Q12. Si les comptages sont absents, distinguer le test fait avec la valeur théorique de celui qui utiliserait la valeur mesurée.

#### Solution

Soit $S_{\rm obs}$ l'aire observée dans chaque tranche, égale à $S$ si la section entière est explorée. Le quotient $n(z)/(S_{\rm obs}e)$ est la concentration **moyenne dans la tranche**, assimilable à $c(z)$ pour $e\ll H_b$. Plus précisément, si $z$ désigne l'altitude du bord inférieur :

$$n(z)=S_{\rm obs}c_0H_b(1-e^{-e/H_b})e^{-z/H_b}$$

Le facteur dépendant de l'épaisseur est le même pour toutes les tranches. On peut donc ajuster une droite à $\ln[n(z)/n(0)]$ en fonction de $z$ : sa pente est $-1/H_b$. Avec deux points seulement :

$$\boxed{H_b^{\rm mes}=\frac{z_2-z_1}{\ln[n(z_1)/n(z_2)]}}$$

Le logarithme au dénominateur doit être **positif** si $z_2>z_1$. La figure 1 de l'extrait ne permet pas cette lecture numérique.

On peut toutefois évaluer la pertinence de la hauteur du récipient **d'après les constantes fournies** :

$$H_b^{\rm th}=\frac{k_BT_0}{(\mu_b-\mu_e)V_b g}\simeq6\times10^{-5}\,\mathrm m$$

Cent micromètres ne représentent même pas deux de ces hauteurs caractéristiques. Le terme négligé en Q12 vaut alors environ $0{,}2$ : dans le profil prolongé à l'infini, environ un cinquième des grains serait au-dessus de $h_1$. **La troncature importe pour le calcul de $c_0$.** En revanche, le rapport des comptages de deux tranches intérieures reste exponentiel : la mesure par la pente ne requiert pas que la colonne soit infinie.

### Q14
> [!INDICATION]
> Inverser la relation entre hauteur caractéristique et température en se demandant quelle grandeur doit être issue de l'expérience. Repérer ensuite le paramètre géométrique qui intervient au cube.

#### Solution

La valeur à utiliser est la hauteur déduite **des comptages**. En kelvins, la température de l'expérience est $T_0=293\,\mathrm K$. L'estimateur est :

$$\boxed{k_B^{\rm séd}=\frac{(\mu_b-\mu_e)V_b g H_b^{\rm mes}}{T_0}}$$

Pour exploiter directement une lecture en micromètres, chaque micromètre de hauteur mesurée apporte environ $2\times10^{-25}\,\mathrm{J\,K^{-1}}$ à cette expression. Sans les comptages, on ne peut pas annoncer la valeur trouvée par Perrin.

Plusieurs erreurs ont des effets distincts :

- **Comptage :** les passages aléatoires des grains dans le champ font fluctuer les effectifs, en particulier dans les tranches élevées et peu peuplées.
- **Géométrie :** la calibration de la profondeur affecte la pente ; une incertitude relative sur le rayon a un effet environ triple sur le volume du grain.
- **Milieu :** les masses volumiques sont proches, si bien que leur différence est relativement difficile à connaître. Une température non uniforme peut aussi créer des courants et fausser le profil d'équilibre.

> [!PIEGE]
> Réinjecter $H_b^{\rm th}$ de Q13 redonnerait le $k_B$ fourni par construction. Ce calcul ne constituerait pas une mesure de la constante.

## Partie III — Le modèle de Langevin

On change d'observable : ce n'est plus la population à une altitude donnée qui renseigne sur l'agitation, mais le carré du déplacement le long d'un axe. La position initiale est fixée ; la vitesse, elle, est une variable d'agitation thermique.

### Q15
> [!INDICATION]
> Reprendre la deuxième loi de Newton avec les deux forces conservées dans cette partie. Trouver le temps de relaxation dans le cas sans chocs.

#### Solution

La force visqueuse freine la vitesse instantanée, tandis que la force fluctuante représente les chocs du liquide. La pesanteur n'intervient pas dans le modèle unidimensionnel considéré :

$$\boxed{m_b\frac{d\vec v}{dt}=-\alpha\vec v+\vec F_c}\tag{EL}$$

Si $\vec F_c=\vec 0$, l'équation devient homogène et sa solution est $\vec v(0)\exp(-t/\tau)$ avec $\tau=m_b/\alpha$. La valeur $9\times10^{-9}\,\mathrm s$ trouvée en Q9 est négligeable à l'échelle d'une observation au microscope. **Le frottement seul ne peut pas expliquer la persistance du mouvement.**

### Q16
> [!INDICATION]
> Dériver le produit de la position par la vitesse sans effectuer de moyenne à ce stade.

#### Solution

Les deux termes de la dérivée du produit sont $\dot x\,v$ et $x\,\dot v$. Le premier est $v^2$, puisque $v=\dot x$. Par conséquent :

$$\boxed{x\dot v=\frac{d(xv)}{dt}-v^2}$$

Cette identité permet de faire apparaître, à côté d'une dérivée, une grandeur dont la moyenne est connue à l'équilibre thermique.

### Q17
> [!INDICATION]
> Compter les termes quadratiques d'énergie cinétique qui correspondent au mouvement effectivement étudié. Ne pas confondre moyenne de la vitesse et vitesse quadratique moyenne.

#### Solution

Par définition, $u^2=\langle v^2\rangle$ et $u$ est positif. Le théorème d'équipartition attribue en moyenne $\frac12 k_BT_0$ à chaque terme quadratique indépendant de l'énergie. Ici, il n'y a qu'une composante de vitesse :

$$\frac12m_b\langle v^2\rangle=\frac12k_BT_0$$

$$\boxed{u=\sqrt{\frac{k_BT_0}{m_b}}}$$

La valeur est de l'ordre de $10^{-2}\,\mathrm{m\,s^{-1}}$. Elle peut être très supérieure à la vitesse de sédimentation sans produire une dérive rapide : cette vitesse thermique change de sens. Le facteur 3 de Q3 concernait l'énergie de translation **totale** en trois dimensions.

### Q18
> [!INDICATION]
> Quelle multiplication de l'équation scalaire ferait apparaître exactement le produit de moyenne nulle donné dans l'énoncé ?

> [!INDICATION]
> Utiliser Q16 avant de moyenner, puis Q17 pour obtenir un second membre constant.

#### Solution

La projection de (EL) sur l'axe du mouvement, multipliée par $x$, s'écrit :

$$m_b x\dot v=-\alpha xv+xF_c$$

On remplace $x\dot v$ par la différence trouvée en Q16. L'hypothèse de moyenne du sujet autorise à remplacer $\langle d(xv)/dt\rangle$ par $\dot\varphi$. Il reste :

$$m_b\dot\varphi+\alpha\varphi=m_b\langle v^2\rangle+\langle xF_c\rangle$$

Le dernier terme est nul **par hypothèse**, alors que le premier vaut $k_BT_0$ et ne doit pas être supprimé. La solution constante vaut $k_BT_0/\alpha$. On lui ajoute une exponentielle de temps caractéristique $m_b/\alpha$ ; la condition $\varphi(0)=0$, conforme à $x(0)=0$, en fixe l'amplitude :

$$\boxed{\varphi(t)=\frac{k_BT_0}{\alpha}\left(1-e^{-\alpha t/m_b}\right)}$$

> [!PIEGE]
> C'est $\langle xF_c\rangle$ qui est posé nul, et non $\langle vF_c\rangle$. Ce dernier produit représente une puissance : les chocs doivent justement entretenir l'agitation en présence du frottement.

### Q19
> [!INDICATION]
> Chercher une quantité dont la dérivée contient $xv$. Intégrer de zéro à $t$ avant de faire l'approximation des temps longs.

> [!INDICATION]
> Une exponentielle négligeable dans la dérivée peut laisser une constante dans la primitive. Comparer cette constante au terme croissant.

#### Solution

Posons $\psi(t)=\langle x^2\rangle$. La règle de moyenne admise et la dérivation de $x^2$ donnent :

$$\dot\psi(t)=2\langle xv\rangle=2\varphi(t)$$

L'origine des déplacements est le point de départ du grain, donc $\psi(0)=0$. En intégrant le résultat de Q18 :

$$\boxed{\psi(t)=\frac{2k_BT_0}{\alpha}\left[t-\tau(1-e^{-t/\tau})\right]}$$

Pour $t\gg\tau$, le terme retranché tend vers $\tau$ et l'erreur relative commise en ne gardant que $t$ est de l'ordre de $\tau/t$. Dès le premier relevé à $30\,\mathrm s$, ce rapport est inférieur à $10^{-9}$. Le régime accessible est donc **diffusif** :

$$\langle x^2\rangle\simeq D_x t$$

$$\boxed{D_x=\frac{2k_BT_0}{\alpha}}$$

Deux vérifications sont utiles. D'abord, $D_x$ a bien l'unité d'une aire par unité de temps. Ensuite, à l'autre extrême, le développement de l'exponentielle pour $t\ll\tau$ donne $\psi(t)\simeq(k_BT_0/m_b)t^2$ : sur un temps trop court pour que la vitesse change sensiblement, on retrouve le carré du déplacement $vt$ moyenné.

> [!METHODE]
> Lire la définition du coefficient de diffusion avant de reporter une pente. Avec $D$ de la loi de Fick, on écrit $\langle x^2\rangle\simeq 2Dt$ ; le sujet appelle **$D_x$ la pente entière**, soit $2D$.

### Q20
> [!INDICATION]
> Identifier l'ordonnée de la figure : un carré de déplacement, et non une distance. Quelle grandeur faut-il extraire de plusieurs relevés ?

> [!INDICATION]
> Comparer les deux estimations de $k_B$ par un rapport sans dimension. Cela permet de formuler le test même sans les valeurs graphiques.

#### Solution

Sur le graphique de $\langle x^2\rangle$ en fonction de $t$, on ajusterait une droite aux points expérimentaux. Avec deux points éloignés sur cette droite, sa pente est :

$$p=\frac{\langle x^2\rangle(t_2)-\langle x^2\rangle(t_1)}{t_2-t_1}$$

Il faut exprimer le temps en secondes et l'ordonnée en mètres carrés ; en particulier, $1\,\mu\mathrm{m}^2=10^{-12}\,\mathrm{m^2}$. La pente mesure $D_x$, non $D$. L'estimation à $T_0=293\,\mathrm K$ devient :

$$\boxed{k_B^{\rm diff}=\frac{\alpha p}{2T_0}}$$

Le contrôle d'ordre de grandeur à partir du $k_B$ *donné* est une pente voisine de $2\,\mu\mathrm{m^2\,s^{-1}}$, où l'aire est exprimée en micromètres carrés. Pour comparer les **mesures**, on formerait plutôt :

$$\frac{k_B^{\rm diff}}{k_B^{\rm séd}}=\frac{p}{2v_\ell H_b^{\rm mes}}$$

Un rapport compatible avec 1 dans les incertitudes montrerait qu'une mesure dynamique d'étalement et une mesure statique de population donnent la même échelle d'énergie thermique. Les figures 1 et 2 n'étant pas chiffrables ici, on ne peut ni donner la valeur expérimentale de diffusion de Perrin, ni affirmer un degré précis d'accord.

## Partie IV — Observations optiques

L'oculaire transforme la taille de l'image intermédiaire en un angle. Pour construire la marche des rayons, il est efficace de partir de l'exigence sur l'image finale, avant de placer l'objet de l'objectif.

### Q21
> [!INDICATION]
> Préciser où passent les rayons et selon quelles inclinaisons. Distinguer ensuite la propriété relative à un point de celle relative à un plan.

#### Solution

Les rayons paraxiaux passent **près de l'axe** et font avec lui de **petits angles**. On travaille au premier ordre, où le sinus et la tangente d'un petit angle en radians sont assimilables à l'angle lui-même. Pour une lentille mince centrée, on dispose alors de deux propriétés :

1. **Stigmatisme approché :** les rayons issus d'un point objet, ou leurs prolongements, concourent pratiquement en un point image. Pour une image à l'infini, les rayons émergents ont une direction commune.
2. **Aplanétisme approché :** les points d'un petit objet plan transverse ont leurs images dans un même plan transverse. On peut donc construire l'image d'une flèche perpendiculaire à l'axe par son pied et son extrémité.

### Q22
> [!INDICATION]
> Quelle position d'un point objet d'une lentille convergente donne, en sortie, un faisceau parallèle ? Appliquer cette question à l'oculaire, pas à l'objectif.

> [!INDICATION]
> Pour la première lentille, choisir un rayon passant par son centre et un rayon passant par son foyer objet. Suivre ensuite ces mêmes rayons jusqu'à la seconde lentille.

#### Solution

Le pied $A_1$ de l'image intermédiaire doit coïncider avec $F_2$. Le point $B_1$ est donc hors de l'axe, dans le **plan** focal objet de l'oculaire. Voici la construction pour une flèche initiale dirigée vers le haut, les distances étant volontairement hors d'échelle :

```text
             L₁                                  L₂
 B           │                                   │
 ↑╲  ╲       │                                   │
 │  ╲    ╲   │                                   │             ↗     ↗
─A───F₁──────O₁──────F′₁─────────────F₂──────────O₂──────────F′₂──────→
      ╲      │   ╲                   │           │         ╱     ╱
        ╲    │       ╲               │           │       ╱     ╱
         ╲   │           ╲           │           │     ╱     ╱
          ╲  │               ╲       │           │   ╱     ╱
            ╲│                   ╲   ↓           │ ╱     ╱
             I────────────→──────────B₁──────────J     ╱
                                         ╲       │   ╱
                                             ╲   │ ╱
                                                 K
```

- **À travers $L_1$ :** le rayon issu de $B$ passant par $F_1$ est réfracté en $I$ parallèlement à l'axe. Le rayon $BO_1$ n'est pas dévié. Leur intersection donne $B_1$, image réelle sous l'axe.
- **À travers $L_2$ :** le rayon horizontal atteint l'oculaire en $J$ et en ressort en passant par $F'_2$. Le rayon de $BO_1$ passe par $B_1$, arrive en $K$ et ressort parallèlement à $JF'_2$.
- **Vérification :** le rayon auxiliaire $B_1O_2$ ne serait pas dévié par l'oculaire. Sa pente est celle qu'il faut retrouver pour les deux rayons sortants.

> [!PIEGE]
> L'image finale d'un **point** à l'infini se traduit par des rayons parallèles entre eux, pas nécessairement parallèles à l'axe. Les faisceaux issus de $A$ et de $B$ sortent dans des directions différentes : c'est justement ce qui crée une taille angulaire.

### Q23
> [!INDICATION]
> La distance connue est mesurée depuis le foyer image de l'objectif. Choisir la formule de conjugaison qui utilise cette origine.

> [!INDICATION]
> Pour l'autre signe de $\overline{AF_1}$, placer un objet réel sur l'axe avant d'appliquer les règles sur les images virtuelles.

#### Solution

L'axe est orienté de $L_1$ vers $L_2$. Dans le réglage précédent, $\overline{F'_1A_1}=\overline{F'_1F_2}=\Delta$. La formule de Newton s'écrit :

$$\overline{F_1A}\,\overline{F'_1A_1}=-(f'_1)^2$$

Elle montre que $A$ est en amont de $F_1$, et l'écart vaut :

$$\boxed{\overline{AF_1}=\frac{(f'_1)^2}{\Delta}\simeq7\,\mu\mathrm m}$$

Le rapport de cet écart à la focale de $1\,\mathrm{mm}$ est inférieur à un centième. L'objet est donc **presque**, mais pas exactement, au foyer. Le placer exactement en $F_1$ rejetterait déjà l'image de l'objectif à l'infini : ce n'est pas le réglage demandé.

L'image intermédiaire est réelle dans le plan de $F_2$ ; c'est l'image finale, après l'oculaire, qui est à l'infini. Un œil emmétrope la voit nette sur la rétine sans effort d'accommodation. Avec $\overline{AF_1}<0$, l'objet se trouverait entre le foyer et l'objectif. Les rayons sortiraient alors de l'objectif en divergeant ; leurs prolongements se couperaient **du côté de l'objet**. L'image intermédiaire serait virtuelle, droite et agrandie, et ne servirait plus d'objet dans le plan de $F_2$.

### Q24
> [!INDICATION]
> Décomposer la transformation en deux étapes : une longueur devient une autre longueur par l'objectif ; cette dernière devient un angle par l'oculaire.

> [!INDICATION]
> Pour juger de la visibilité d'un grain, comparer l'angle associé à son **diamètre** au seuil de l'œil. Ne pas comparer une puissance en dioptries à un grossissement sans dimension.

#### Solution

Pour l'objectif, la formule de grandissement avec origine au foyer image donne :

$$\gamma_1=\frac{\overline{F'_1A_1}}{\overline{F'_1O_1}}=-\frac{\Delta}{f'_1}$$

Le signe négatif traduit le renversement de l'image intermédiaire. Le rayon $B_1O_2$ permet ensuite de lire l'angle du faisceau émergent : en valeur absolue, sa tangente est $|A_1B_1|/f'_2$. Aux petits angles, la puissance exprimée en taille angulaire par unité de longueur est donc :

$$\boxed{P_i=\frac{|\gamma_1|}{f'_2}=\frac{\Delta}{f'_1 f'_2}}$$

Avec $15\,\mathrm{cm}$ d'intervalle optique et les deux focales de l'exemple, on trouve $P_i\simeq8\times10^3\,\mathrm{m^{-1}}$, soit autant de dioptries. Le diamètre du grain est $2R_b=4\times10^{-7}\,\mathrm m$. Le microscope le présente ainsi sous un angle $P_i(2R_b)\simeq3\times10^{-3}\,\mathrm{rad}$.

Plus généralement, pour un seuil angulaire $\varepsilon$ de l'œil, la puissance minimale du point de vue géométrique est :

$$P_{i,\min}\simeq\frac{\varepsilon}{2R_b}$$

L'émmétropie fixe la mise au point de l'œil au repos, pas une valeur exacte de son acuité. Avec le **repère usuel** d'une minute d'arc, environ $3\times10^{-4}\,\mathrm{rad}$, on trouve $P_{i,\min}\simeq8\times10^2\,\mathrm{m^{-1}}$. Le microscope de l'exemple est donc suffisant en taille angulaire. Ce test ne prouve pas que des détails arbitrairement fins du grain soient résolus : il faudrait aussi connaître notamment l'ouverture de l'objectif pour discuter la diffraction.

## Bilan

- **Du local au global :** l'équation d'état s'applique à chaque tranche du gaz. C'est le bilan de forces qui relie ensuite les tranches entre elles.
- **Équilibre n'est pas immobilité :** dans la suspension, deux flux opposés se compensent. La longueur de décroissance mesure le rapport diffusion/vitesse de chute.
- **Choisir la bonne mesure :** pour la sédimentation, tracer le logarithme du comptage en fonction de la hauteur ; pour le mouvement brownien, tracer le déplacement **quadratique moyen** en fonction du temps. Ne remplacer aucune de ces pentes par une prévision utilisant déjà $k_B$.
- **Garder les conventions :** $m_b$ gouverne l'inertie, $m^\ast$ gouverne le poids apparent ; $D$ intervient dans le flux de Fick, $2D$ est la pente en dimension un.
- **Construire le microscope à rebours :** l'image finale à l'infini fixe d'abord le plan intermédiaire. La conjugaison donne ensuite la position de l'objet, puis le grandissement et l'angle permettent de tester la visibilité.
