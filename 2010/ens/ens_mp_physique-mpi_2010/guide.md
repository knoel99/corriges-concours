# ENS MP — Physique MPI 2010 · Corrigé guidé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | GPT-6.2 Sol | ultra · standard | non renseignée | — |

## Présentation du sujet

Cette épreuve commune aux ENS de Paris, Lyon et Cachan dure cinq heures. Elle comporte 56 questions et se compose de quatre parties indépendantes. La calculatrice est interdite. Les calculs numériques demandent surtout des conversions et des ordres de grandeur.

Le fil conducteur est un miroir micrométrique qui peut osciller à la fréquence du mégahertz. La première partie étudie son mouvement thermique et sa réduction par contre-réaction. La deuxième construit une mesure de déplacement par interférométrie, puis stabilise son point de fonctionnement. La troisième compare deux montages de photodétection dont la capacité des photodiodes limite différemment la bande passante. La dernière modélise les fluctuations d’un laser par un comptage de photons, puis examine comment la pression de radiation peut modifier ces fluctuations.

Un premier passage peut consolider les questions sur l’oscillateur, la conversion lumière-courant et le comptage de photons. Il est utile de réserver un créneau distinct à la fin de la partie 4, où les instants et les positions aux deux bords d’un paquet doivent rester cohérents. Garder quinze à vingt minutes pour contrôler les signes dictés par les schémas, les puissances de dix et les hypothèses des développements limités. Pour chaque question, commencer sur brouillon et déplier une indication au point de blocage. Les résultats intermédiaires fournis dans le sujet permettent de reprendre une partie même lorsqu’une démonstration a résisté.

## Partie 1 — Refroidissement d’un résonateur mécanique

**Rappels de cours.** Dans un oscillateur libre, le terme de rappel est proportionnel au déplacement et le frottement visqueux est proportionnel à la vitesse. En régime pseudo-périodique, la partie réelle des racines du polynôme caractéristique fixe la décroissance de l’enveloppe, tandis que leur partie imaginaire fixe la pulsation du mouvement. Pour un oscillateur forcé, une pulsation de résonance se définit à partir du maximum d’une grandeur de réponse précisée.

La puissance instantanée d’une force est son produit scalaire avec la vitesse. On peut inclure la force de rappel dans l’énergie potentielle élastique et conserver uniquement les forces non conservatives dans le bilan d’énergie mécanique. Pour un mouvement quasi sinusoïdal, la moyenne sur une période du carré du sinus et celle du carré du cosinus valent chacune un demi. Cette moyenne locale suppose une enveloppe qui évolue peu au cours d’une période.

### Q1

> [!INDICATION]
> Faire le bilan des forces selon l’axe du miroir et comparer l’équation du mouvement libre à la forme canonique d’un oscillateur harmonique. Pour l’application numérique, convertir d’abord le mégahertz en hertz.

#### Solution

En l’absence de frottement, la deuxième loi de Newton donne

$$m\ddot x+Kx=0$$

La pulsation propre vaut donc

$$\boxed{\omega_0=\sqrt{\frac{K}{m}}}$$

Avec la fréquence proposée, $\omega_0=2\pi f_0$ donne $\omega_0\simeq 6{,}3\times10^6\,\mathrm{rad\,s^{-1}}$.

### Q2

> [!INDICATION]
> Ajouter la force visqueuse à l’équation du mouvement et résoudre le polynôme caractéristique. Identifier le paramètre sans dimension qui commande le développement de la partie imaginaire des racines.

> [!INDICATION]
> Si le mot « résonance » est pris au sens d’un maximum de déplacement forcé, ajouter une force sinusoïdale et minimiser le carré du dénominateur de la réponse en amplitude.

#### Solution

Le mouvement libre vérifie

$$\ddot x+\gamma\dot x+\omega_0^2x=0$$

Les racines de l’équation caractéristique dans le régime pseudo-périodique s’écrivent

$$r_\pm=-\frac{\gamma}{2}\pm i\sqrt{\omega_0^2-\frac{\gamma^2}{4}}$$

La pulsation des oscillations libres vaut

$$\boxed{\omega=\sqrt{\omega_0^2-\frac{\gamma^2}{4}}}$$

Le développement en $\gamma/\omega_0$ ne comporte pas de terme linéaire.

$$\frac{\omega}{\omega_0}=1-\frac18\left(\frac{\gamma}{\omega_0}\right)^2+O\!\left(\left(\frac{\gamma}{\omega_0}\right)^4\right)$$

Pour une force sinusoïdale de pulsation $\Omega$, il faut minimiser $(\omega_0^2-\Omega^2)^2+\gamma^2\Omega^2$ pour trouver le maximum de l’amplitude de déplacement. Le maximum correspond à $\sqrt{\omega_0^2-\gamma^2/2}$. Il donne aussi $\omega_0$ au premier ordre en $\gamma/\omega_0$.

### Q3

> [!INDICATION]
> Partir de la solution réelle de l’équation libre amortie. Imposer séparément le déplacement initial et la pente initiale avant de tracer l’allure et ses enveloppes.

#### Solution

Avec une vitesse initiale nulle, la solution est

$$x(t)=x_0 e^{-\gamma t/2}\left[\cos(\omega t)+\frac{\gamma}{2\omega}\sin(\omega t)\right]$$

Pour $x_0>0$, le tracé part de $x_0$ avec une tangente horizontale et une courbure négative. Il oscille autour de zéro, avec une pseudo-période $2\pi/\omega$ et des maxima et minima de module décroissant. Les premiers extrema se placent ainsi.

| Abscisse | Ordonnée | Sens du tracé à partir de ce point |
| --- | --- | --- |
| $0$ | $x_0$ | décroissant |
| $\pi/\omega$ | $-x_0e^{-\gamma\pi/(2\omega)}$ | croissant |
| $2\pi/\omega$ | $x_0e^{-\gamma\pi/\omega}$ | décroissant |
| $3\pi/\omega$ | $-x_0e^{-3\gamma\pi/(2\omega)}$ | croissant |

```text
x/x0
  ^
1 **
  | *                 *
  |  *              ** **                ***
  |   *            *     *             **   **              ***
  |               *       *           *       *           **
0 +----*---------*---------*---------*---------*---------*-----> t
  |     *       *           *       *           **     **
  |      *                   *     *              *****
  |       *   **              *****
  |        ***
  |
```

Les extrema suivants se placent sur les courbes $\pm x_0e^{-\gamma t/2}$. Le tracé pour $x_0<0$ s’obtient par symétrie autour de l’axe des temps.

> [!PIEGE]
> Dériver l’enveloppe exponentielle aussi bien que le facteur trigonométrique quand on impose la vitesse initiale. L’oubli de cette dérivée incline la tangente au départ.

### Q4

> [!INDICATION]
> Utiliser la vitesse algébrique et prendre comme origine de l’énergie élastique la configuration où le ressort est au repos. Vérifier par dérivation quels termes s’annulent dans la variation de l’énergie totale.

#### Solution

En prenant l’origine de l’énergie élastique au repos du ressort,

$$E_c(t)=\frac12m\dot x(t)^2$$

$$E_p(t)=\frac12Kx(t)^2$$

$$\boxed{E_m(t)=\frac12m\dot x(t)^2+\frac12Kx(t)^2}$$

### Q5

> [!INDICATION]
> Comparer, dans un gaz à l’équilibre et sans écoulement moyen, la fréquence et l’intensité statistique des chocs qui donnent une impulsion selon les deux sens de l’axe. Préciser sur quel ensemble la compensation s’entend.

#### Solution

Dans un gaz à l’équilibre sans écoulement moyen, la composante fluctuante des chocs suivant $Ox$ est centrée. La contribution systématique dépendant de la vitesse est déjà comptée dans $F_v$. La moyenne statistique de $F_T$ est donc nulle, comme sa moyenne temporelle sur un échantillonnage suffisamment long en régime stationnaire. Une réalisation quelconque peut fluctuer sur une période.

Dans le modèle sinusoïdal de l’énoncé, intégrer l’équation du mouvement sur une période donne aussi une moyenne nulle, puisque $x$, $\dot x$ et $\ddot x$ ont chacun une moyenne nulle.

### Q6

> [!INDICATION]
> Choisir l’énergie élastique, puisqu’elle s’exprime directement en fonction de la position. Remplacer cette position par le mouvement quasi sinusoïdal et effectuer la moyenne avant d’utiliser l’équipartition.

#### Solution

La moyenne du carré du cosinus sur une période vaut $1/2$.

$$\langle E_p\rangle=\frac14Kx_T^2$$

L’équipartition donne alors

$$\boxed{x_T=\sqrt{\frac{2k_BT}{K}}}$$

De même, $\langle E_c\rangle=m\omega_0^2x_T^2/4$, ce qui donne la même amplitude.

### Q7

> [!INDICATION]
> Écrire la masse en kilogrammes, évaluer la raideur à partir de la fréquence donnée, puis comparer une énergie thermique à l’énergie élastique. Utiliser une température ambiante en kelvins.

#### Solution

Pour $m=10^{-7}\,\mathrm{kg}$ et $f_0=10^6\,\mathrm{Hz}$, la raideur $m(2\pi f_0)^2$ vaut environ $4{,}0\times10^6\,\mathrm{N\,m^{-1}}$. À $T\simeq300\,\mathrm K$,

$$x_T=\sqrt{\frac{2k_BT}{m(2\pi f_0)^2}}$$

$$\boxed{x_T\simeq4{,}6\times10^{-14}\,\mathrm m}$$

L’amplitude vaut quelques dizaines de femtomètres.

### Q8

> [!INDICATION]
> Écrire la dérivée de l’énergie mécanique en présence des deux forces exercées par le gaz. En régime permanent, moyenner ce bilan et exprimer la dissipation avec l’énergie cinétique moyenne.

#### Solution

La puissance mécanique totale des forces autres que celle du ressort donne

$$\frac{\mathrm dE_m}{\mathrm dt}=F_T\dot x-m\gamma\dot x^2$$

En régime thermique stationnaire, le membre de gauche est de moyenne nulle. Avec $m\langle\dot x^2\rangle=k_BT$ par équipartition,

$$P_{F_T}=m\gamma\langle\dot x^2\rangle$$

$$\boxed{P_{F_T}=\gamma k_BT}$$

> [!METHODE]
> Une force aléatoire peut avoir une moyenne nulle et transférer de l’énergie. Pour établir sa puissance moyenne, conserver la moyenne du produit force-vitesse. Leur corrélation compte dans l’échange avec l’oscillateur.

### Q9

> [!INDICATION]
> Reprendre le bilan précédent avec les deux forces visqueuses. Identifier ce que l’énoncé maintient constant quand le gain de contre-réaction augmente, puis chercher quelle moyenne quadratique de vitesse équilibre la nouvelle dissipation.

#### Solution

La dissipation moyenne vaut désormais $m\gamma(1+g)\langle\dot x^2\rangle$. L’approximation sinusoïdale en régime faiblement amorti donne

$$\langle\dot x^2\rangle\simeq\frac12\omega_0^2x_{\mathrm{cr}}^2$$

À l’équilibre du bilan de puissance,

$$\frac12m\gamma(1+g)\omega_0^2x_{\mathrm{cr}}^2=\gamma k_BT$$

Pour $\gamma>0$, on obtient

$$\boxed{x_{\mathrm{cr}}=\frac{x_T}{\sqrt{1+g}}}$$

### Q10

> [!INDICATION]
> Évaluer l’énergie mécanique au point de rebroussement dans l’approximation sinusoïdale. Comparer la valeur obtenue à l’énergie moyenne imposée par l’équipartition pour un oscillateur à la température recherchée.

#### Solution

Dans l’approximation harmonique, l’énergie vaut $Kx_{\mathrm{cr}}^2/2$. Par Q6 et Q9,

$$\boxed{E_{m,\mathrm{cr}}=\frac{k_BT}{1+g}}$$

En identifiant cette énergie à l’énergie mécanique moyenne $k_BT'$ d’un oscillateur à l’équilibre thermique, on définit

$$\boxed{T'=\frac{T}{1+g}}$$

### Q11

> [!INDICATION]
> Examiner l’effet d’une pression accrue à la fois sur la dissipation et sur les collisions aléatoires. Identifier la grandeur du bain qui fixe les moyennes d’énergie une fois l’équilibre retrouvé.

#### Solution

Une augmentation de pression accroît le taux de collisions. À température fixée, le gaz augmente à la fois le frottement $\gamma$ et la puissance fluctuante $\gamma k_BT$ qu’il fournit. L’équilibre du bilan laisse donc $\langle E_m\rangle=k_BT$ et **l’amplitude thermique reste inchangée** à raideur fixée. La contre-réaction de Q9 ajoute une dissipation sans accroître l’excitation du gaz.

## Partie 2 — Mesure de petits déplacements

**Rappels de cours.** Un déplacement d’un miroir agit deux fois sur le chemin optique, à l’aller et au retour. Pour calculer l’intensité sur un port, additionner d’abord les amplitudes complexes qui y arrivent, puis prendre le module carré. Il faut suivre les réflexions sur chaque face de la lame. Une phase commune aux deux trajets disparaît dans le module carré. La conservation de l’intensité sur l’ensemble des ports donne un contrôle du calcul.

Pour exploiter localement une frange, sa pente donne le gain de conversion déplacement-tension. La position moyenne peut dériver assez loin pour qu’on doive recalculer cette pente, même avec un déplacement oscillant infinitésimal. Dans une boucle à retour soustractif, la correction d’une perturbation dépend du gain de boucle à la fréquence de cette perturbation. La pulsation de coupure du filtre seul et celle qui sépare les régimes de la boucle peuvent donc différer.

### Q12

> [!INDICATION]
> Suivre les deux allers-retours à partir de la lame séparatrice et relever, à chaque passage, le coefficient d’amplitude attribué à la face rencontrée. Repérer quel port passe par le circulateur.

> [!INDICATION]
> Pour chaque photorécepteur, additionner les deux amplitudes en gardant leur phase de propagation. Vérifier ensuite le bilan entre les deux intensités de sortie.

#### Solution

Notons $a_0$ l’amplitude complexe incidente et $\varphi_j$ la phase acquise lors d’un aller-retour dans le bras du miroir $M_j$, à une phase commune près.

D’après les figures 5 et 6, $Ph_1$ reçoit le retour transmis de $M_1$. Il reçoit aussi le retour de $M_2$, réfléchi sur la face de coefficient $-r$. Vers $Ph_2$, les deux contributions sont respectivement réfléchi-réfléchi et transmis-transmis. Le circulateur achemine ce second faisceau sans modifier son amplitude.

$$a_1=rt\,a_0\bigl(e^{i\varphi_1}-e^{i\varphi_2}\bigr)$$

$$a_2=a_0\bigl(r^2e^{i\varphi_1}+t^2e^{i\varphi_2}\bigr)$$

L’aller-retour double la différence de marche. En posant

$$\theta(t)=\frac{4\pi}{\lambda}\bigl(\Delta L_0+x(t)\bigr)$$

et en prenant les modules au carré avec $r=t=1/\sqrt2$, on obtient

$$\boxed{I_1=\frac{I_0}{2}\bigl(1-\cos\theta(t)\bigr)}$$

$$\boxed{I_2=\frac{I_0}{2}\bigl(1+\cos\theta(t)\bigr)}$$

À bras égaux, $Ph_1$ est sombre et $Ph_2$ reçoit toute l’intensité incidente.

> [!PIEGE]
> Les coefficients donnés sont des coefficients d’amplitude. Le signe d’une réflexion intervient dans le terme d’interférence et se perd si l’on calcule séparément les intensités de chaque trajet.

### Q13

> [!INDICATION]
> Traiter la tension comme une fonction du déplacement pour un réglage moyen fixé. Identifier son ordonnée à l’origine et sa dérivée en ce point. Évaluer la petitesse de la variation de phase associée à l’oscillation.

#### Solution

La différence des intensités donne $s(t)=\eta I_0\cos\theta(t)$. Pour $\lvert 4\pi x/\lambda\rvert\ll1$, le développement à l’ordre un donne $s(t)\simeq s_0+\alpha x(t)$. En notant $\theta_0=4\pi\Delta L_0/\lambda$,

$$\boxed{s_0=\eta I_0\cos\theta_0}$$

$$\boxed{\alpha=-\frac{4\pi\eta I_0}{\lambda}\sin\theta_0}$$

### Q14

> [!INDICATION]
> Localiser les points de la frange où la pente a son module maximal. Parmi ces points, imposer le signe demandé de la pente en respectant l’ordre des intensités dans le soustracteur. Traduire le réglage de phase en une famille de longueurs.

#### Solution

La pente est maximale et positive pour $\sin\theta_0=-1$. On choisit donc

$$\boxed{\Delta L_0=-\frac{\lambda}{8}+n\frac{\lambda}{2}}$$

où $n$ est entier. Les deux photorécepteurs reçoivent alors la même intensité à l’équilibre, d’où $s_0=0$. La pente vaut

$$\boxed{\alpha_{\max}=\frac{4\pi\eta I_0}{\lambda}}$$

### Q15

> [!INDICATION]
> Convertir la dérive annoncée en un changement de phase aller-retour. Situer le nouveau point de fonctionnement sur la même frange et regarder la pente locale.

#### Solution

Pour une dérive $D$, on développe la réponse autour de $\Delta L_0+D$. Au réglage de Q14, la pente devient

$$\alpha'=\alpha_{\max}\cos\!\left(\frac{4\pi D}{\lambda}\right)$$

**Une dérive de $\lambda/8$ en module suffit à annuler la sensibilité au premier ordre.** La pente change de signe au passage de ce seuil.

### Q16

> [!INDICATION]
> À chaque instant, incorporer la dérive au point de fonctionnement. Développer uniquement en fonction du déplacement rapide, puis observer comment le coefficient du terme linéaire évolue pendant la rampe thermique.

> [!INDICATION]
> Comparer le temps du premier changement important de pente à une durée choisie pour une petite tolérance sur le gain. Une limite d’ordre de grandeur suffit si la tolérance reste libre.

#### Solution

On écrit la sortie exacte au réglage initial sous la forme $s(t)=\eta I_0\sin(4\pi(D(t)+x(t))/\lambda)$. Avec $D(t)=\lambda t/t_d$, un développement en $x$ seul donne $s(t)\simeq s'_0(t)+\alpha'(t)x(t)$, où

$$\boxed{s'_0(t)=\eta I_0\sin\!\left(\frac{4\pi t}{t_d}\right)}$$

$$\boxed{\alpha'(t)=\alpha_{\max}\cos\!\left(\frac{4\pi t}{t_d}\right)}$$

Le premier zéro donne le temps caractéristique $t_{\mathrm{exp}}\sim t_d/8$, soit de l’ordre de la seconde. Une sensibilité quasi constante exige de rester en deçà de cette échelle. Pour une perte relative admissible $\varepsilon$ entre 0 et 1, la limite sur la première plage est

$$t_\varepsilon=\frac{t_d}{4\pi}\arccos(1-\varepsilon)$$

### Q17

> [!INDICATION]
> Compter combien de périodes mécaniques tiennent dans la fenêtre de mesure. Effectuer la comparaison même pour une fenêtre sensiblement plus courte que le temps caractéristique trouvé à la question précédente.

#### Solution

La période mécanique vaut $1/f_0=1\,\mathrm{\mu s}$. Il s’écoule de l’ordre de $10^6$ périodes avant le premier zéro de sensibilité. **Une acquisition brève permet donc d’observer un grand nombre d’oscillations à sensibilité presque constante.** Pour une mesure prolongée, il faut stabiliser le point de fonctionnement.

### Q18

> [!INDICATION]
> Écrire d’abord la sortie en fonction de l’écart de longueur résiduel, puis remplacer le déplacement piloté du miroir par son expression en fonction de cette même sortie. Regrouper les termes en tension.

#### Solution

Dans le régime linéaire, $l_C=\beta s$. Il vient

$$s=\alpha_{\max}(D-\beta s+x)$$

En posant $G=\beta\alpha_{\max}$, on isole le signal

$$\boxed{s(t)=\frac{\alpha_{\max}}{1+G}\bigl(D(t)+x(t)\bigr)}$$

### Q19

> [!INDICATION]
> Appliquer le critère de fonctionnement linéaire à l’écart réel des bras. Pour estimer la durée, chercher l’instant où le terme thermique résiduel atteint la limite pertinente, en comparant préalablement le déplacement mécanique à cette limite.

#### Solution

La différence résiduelle de longueur des bras vaut

$$\Delta L(t)-\Delta L_0=\frac{D(t)+x(t)}{1+G}$$

La sortie du régime linéaire est estimée par un résidu de l’ordre de $\lambda/8$. Avec $D(t)=\lambda t/t_d$ et $x(t)$ de faible amplitude, on trouve

$$\boxed{t_{\max}\sim\frac{(1+G)t_d}{8}}$$

Pour $G$ de l’ordre de $10^3$ et $t_d$ de l’ordre de $10\,\mathrm s$, cela donne environ $1{,}3\times10^3\,\mathrm s$, soit une vingtaine de minutes. Pour garder une marge de linéarité, la durée d’acquisition doit rester inférieure à cette échelle.

### Q20

> [!INDICATION]
> Relever la pente par rapport au déplacement du micro-résonateur dans l’expression en boucle fermée. Prendre la dérivée à dérive thermique fixée et comparer à la pente de départ.

#### Solution

Le coefficient de $x(t)$ dans l’expression de Q18 est

$$\boxed{\alpha_{\mathrm{asservie}}=\frac{\alpha_{\max}}{1+\beta\alpha_{\max}}}$$

Le gain de mesure est divisé par $1+\beta\alpha_{\max}$ puisque la platine compense aussi le mouvement du résonateur.

### Q21

> [!INDICATION]
> Étudier les limites du module de la fonction de transfert aux basses et aux hautes pulsations. Associer une échelle temporelle à chacune des deux composantes que la commande doit distinguer.

#### Solution

À basse pulsation le gain tend vers 1. À haute pulsation son module décroît comme $\omega_c/\lvert\omega\rvert$. C’est un **passe-bas du premier ordre**, de pulsation de coupure $\omega_c$. Pour transmettre la dérive lente et atténuer l’oscillation dans la voie de commande, on choisit

$$\boxed{\frac{1}{t_d}\ll\omega_c}$$

$$\boxed{\omega_c\ll\omega_0}$$

### Q22

> [!INDICATION]
> Introduire le filtre sur le trajet allant de la tension mesurée à la commande de la platine. Écrire une relation de boucle en amplitudes complexes et isoler la sortie.

> [!INDICATION]
> Pour juger de l’action de la boucle aux deux échelles de temps, examiner le produit du gain optique, du gain de la platine et de la fonction de transfert du filtre. Un fort gain statique fixe une contrainte sur l’atténuation nécessaire à la fréquence mécanique.

#### Solution

En notation complexe, $u_C(\omega)=H(\omega)s(\omega)$. Le déplacement de la platine vaut $l_C(\omega)=\beta u_C(\omega)$. Dans la boucle linéarisée,

$$\boxed{s(\omega)=\frac{\alpha_{\max}\bigl(D(\omega)+x(\omega)\bigr)}{1+G H(\omega)}}$$

Pour les variations lentes, $H\simeq 1$ et la dérive résiduelle garde la pente de Q19, à un transitoire près. Pour une rampe démarrant à $t=0$ avec la boucle initialement au repos et hors oscillations du miroir, le résidu $e_D=D-l_C$ se calcule à partir de $\dot l_C+(1+G)\omega_c l_C=G\omega_c D$.

$$e_D(t)=\frac{\lambda}{t_d}\left[\frac{t}{1+G}+\frac{G\bigl(1-e^{-(1+G)\omega_c t}\bigr)}{(1+G)^2\omega_c}\right]$$

Le second terme entre crochets ne produit qu’un décalage borné, négligeable devant le seuil de linéarité une fois multiplié par $\lambda/t_d$, si $\omega_c t_d\gg1$ pour le grand gain considéré. **La durée reste de l’ordre de $t_{\max}$.**

À la pulsation mécanique, il faut $G|H(\omega_0)|\ll1$ pour retrouver une sensibilité voisine de $\alpha_{\max}$. Une fenêtre de coupure suffisante est donc

$$\boxed{\frac{1}{t_d}\ll\omega_c}$$

$$\boxed{\omega_c\ll\frac{\omega_0}{1+G}}$$

Elle est large ici. Par exemple une coupure de l’ordre de $10^2\,\mathrm{rad\,s^{-1}}$ satisfait les deux contraintes pour $G\simeq10^3$.

> [!METHODE]
> Distinguer le signal envoyé à la platine de la tension utilisée pour la mesure. Le filtre agit sur la commande. Son effet sur le signal mesuré se calcule en fermant la boucle avec le signe du déplacement du miroir compensateur.

## Partie 3 — Le photodétecteur

**Rappels de cours.** Le débit de photons s’obtient en divisant le débit d’énergie par l’énergie d’un photon. Une photodiode idéale convertit chaque photon capté en une charge élémentaire mise en circulation dans le circuit. Le modèle de la photodiode réelle ajoute une capacité en parallèle à la source de courant. Le courant capacitif dépend de la dérivée de la tension entre les bornes du composant.

L’amplificateur opérationnel idéal en régime linéaire impose des potentiels d’entrée égaux et des courants d’entrée nuls. L’égalité des potentiels vient de la contre-réaction et du fonctionnement sans saturation. Dans un suiveur, la sortie reproduit le potentiel d’entrée. Dans un montage transimpédance dont l’autre entrée est à la masse, le nœud de sommation est à potentiel nul et le courant de la photodiode transite par la branche de contre-réaction.

### Q23

> [!INDICATION]
> Sur un intervalle de temps, exprimer l’énergie reçue d’une part avec la puissance et d’autre part avec le nombre de photons. Comparer les deux expressions puis ramener le nombre de photons à l’unité de temps.

#### Solution

Chaque photon apporte l’énergie $hc/\lambda$. Le débit de photons est la puissance captée divisée par cette énergie.

$$\boxed{\Phi=\frac{P\lambda}{hc}}$$

### Q24

> [!INDICATION]
> Déterminer la charge transférée quand un seul photon est capté. Utiliser le débit de photons de la question précédente et l’orientation du courant inverse définie par le sujet.

#### Solution

Dans la photodiode idéale, chaque photon produit une charge collectée de module $e$. Le courant inverse positif vaut $i_D=e\Phi$. En identifiant avec $i_D=\kappa P$,

$$\boxed{\kappa=\frac{e\lambda}{hc}}$$

### Q25

> [!INDICATION]
> Convertir la longueur d’onde en mètres avant de former le quotient. Pour contrôler le résultat, lire l’unité de la photosensibilité comme une charge par unité d’énergie.

#### Solution

Pour $\lambda=630\,\mathrm{nm}$, l’énergie par photon est d’environ $3{,}1\times10^{-19}\,\mathrm J$. Le rapport $e/E_{\mathrm{ph}}$ donne

$$\boxed{\kappa\simeq0{,}51\,\mathrm{A\,W^{-1}}}$$

### Q26

> [!INDICATION]
> Repérer le suiveur dans la figure 10 et déterminer quel potentiel il recopie. Appliquer la loi des nœuds au point commun des photodiodes et de la résistance en repérant quel courant arrive et quel courant repart.

#### Solution

Sur la figure 10, la tension du nœud commun aux photodiodes est recopiée en sortie par le suiveur. L’amplificateur idéal ne prélève pas de courant à son entrée. Le photocourant de la diode éclairée par $P_2$ entre dans ce nœud et celui de la diode éclairée par $P_1$ en sort. La loi des nœuds donne

$$\frac{s}{R}=\kappa(P_2-P_1)$$

$$\boxed{s=\kappa R(P_2-P_1)}$$

### Q27

> [!INDICATION]
> Exprimer la tension inverse de chacune des deux photodiodes à partir des rails fixes et du potentiel du nœud central. Rechercher les valeurs extrêmes de ce potentiel quand les deux puissances parcourent indépendamment la plage autorisée.

#### Solution

Les tensions inverses aux bornes des photodiodes sont

$$u_{D1}=V_{\mathrm{cc}}+s$$

$$u_{D2}=V_{\mathrm{cc}}-s$$

Pour qu’elles dépassent ou atteignent toutes deux $10\,\mathrm V$, il faut $\lvert s\rvert\le5\,\mathrm V$. Dans ces conditions, la sortie reste entre les tensions d’alimentation. L’écart de puissance maximal est $P_{\max}=10\,\mathrm{mW}$, obtenu lorsqu’une diode reçoit cette puissance et l’autre aucune. La sensibilité $\kappa R$ croît avec $R$, d’où

$$R_{\max}=\frac{V_{\mathrm{cc}}-10\,\mathrm V}{\kappa P_{\max}}$$

$$\boxed{R_{\max}\simeq 9{,}8\times10^2\,\Omega}$$

Avec la photosensibilité idéale de Q25, une valeur de $980\,\Omega$ respecte la contrainte et donne un gain proche du maximum.

> [!PIEGE]
> Avec une mesure différentielle, le cas défavorable pour la polarisation se produit quand les puissances aux deux entrées sont très inégales. Tester seulement le cas où les deux valent leur maximum peut laisser passer une contrainte.

### Q28

> [!INDICATION]
> Ajouter à la loi des nœuds les courants des deux capacités. Les rails ont un potentiel constant. Pour chaque capacité, écrire le courant vu du nœud central en fonction de la dérivée de ce potentiel.

> [!INDICATION]
> Séparer la composante constante de la composante sinusoïdale du courant différentiel. Pour la seconde, utiliser le module et l’argument de la réponse complexe.

#### Solution

Les deux capacités sont reliées au nœud commun et à des potentiels d’alimentation fixes. Leur courant total sortant du nœud est $2C\dot s$. La loi des nœuds devient

$$2C\dot s+\frac{s}{R}=\kappa(P_2-P_1)$$

La composante continue de $P_2-P_1$ est nulle. En prenant les amplitudes complexes selon la convention $e^{i\omega t}$, le signal forcé vérifie

$$\underline s=\frac{2\kappa RP_0\xi}{1+i\,2RC\omega}$$

Il en résulte en régime permanent

$$\boxed{s(t)=\frac{2\kappa RP_0\xi}{\sqrt{1+(2RC\omega)^2}}\cos\!\bigl(\omega t-\arctan(2RC\omega)\bigr)}$$

### Q29

> [!INDICATION]
> Définir la coupure en comparant le gain d’amplitude au gain statique. Dans le dénominateur de la réponse complexe, repérer la pulsation à laquelle les termes réel et imaginaire ont le même module.

#### Solution

Le montage est un passe-bas à une constante de temps $2RC$. À la coupure, le module du gain est divisé par $\sqrt2$ par rapport au gain statique.

$$\boxed{f_c=\frac{1}{4\pi RC}}$$

### Q30

> [!INDICATION]
> Reprendre la résistance qui maximisait la sensibilité aux basses fréquences. Comparer la fréquence mécanique à la coupure, puis estimer l’effet sur l’amplitude et la phase de la tension mesurée avec ce réglage.

#### Solution

Avec $R$ choisi en Q27 et $C\simeq1\,\mathrm{nF}$, on obtient $f_c\simeq8\times10^4\,\mathrm{Hz}$. À $1\,\mathrm{MHz}$, le rapport du gain au gain statique vaut

$$\frac{1}{\sqrt{1+(f_0/f_c)^2}}\simeq0{,}08$$

Pour $P_0=5\,\mathrm{mW}$, il reste une amplitude d’environ $0{,}4\,\xi\,\mathrm V$ sur les $5\,\xi\,\mathrm V$ qu’aurait données le gain statique.

Le retard de phase est d’environ $85^\circ$. **Ce montage avec la résistance de Q27 est donc inadapté à une mesure directe au gain statique à $1\,\mathrm{MHz}$.** Réduire fortement $R$ améliorerait la bande passante, au prix d’une conversion courant-tension plus faible.

### Q31

> [!INDICATION]
> Dans chacun des deux étages, relever le potentiel imposé par la contre-réaction au nœud de la photodiode. Examiner ce que devient au cours du temps la tension aux bornes de la capacité parasite.

#### Solution

Sur la figure 12, la contre-réaction de chacun des deux premiers étages impose à l’entrée inverseuse le potentiel nul de l’entrée non inverseuse. L’anode de la photodiode est au potentiel $-V_{\mathrm{cc}}$ et la cathode à cette masse virtuelle. La tension inverse vaut donc constamment $V_{\mathrm{cc}}$. Comme le courant capacitif est proportionnel à sa dérivée temporelle, **chaque capacité parasite a un courant nul dans ce modèle d’amplificateur idéal**.

### Q32

> [!INDICATION]
> Chercher les tensions des deux premiers étages en écrivant une loi des nœuds dans chacun. Étudier ensuite le pont qui fixe l’entrée non inverseuse de l’étage 3 et écrire la loi des nœuds à l’entrée inverseuse.

#### Solution

Notons $v_1$ et $v_2$ les sorties des deux premiers étages. Dans chaque étage, le photocourant sort du nœud de masse virtuelle en direction de $-V_{\mathrm{cc}}$. Le courant fourni par la résistance de rétroaction $R'$ impose

$$v_i=\kappa R'P_i$$

pour $i=1$ et $i=2$. À l’étage 3, le diviseur formé de deux résistances $R$ impose $v_+=v_2/2$. En régime linéaire, $v_-=v_+$. La loi des nœuds à l’entrée inverseuse donne

$$\frac{v_1-v_-}{R}+\frac{s-v_-}{R}=0$$

La sortie est donc la différence $v_2-v_1$.

$$\boxed{s=\kappa R'(P_2-P_1)}$$

Les quatre résistances $R$ de l’étage 3 donnent un gain différentiel unitaire.

> [!METHODE]
> Contrôler un soustracteur par deux essais symboliques. Des puissances égales doivent s’annuler en sortie. En éclairant une seule photodiode, on vérifie le signe et le coefficient de conversion de la voie correspondante.

## Partie 4 — Fluctuations d’intensité d’un laser

**Rappels de cours.** L’émission stimulée permet l’amplification d’une onde dans une cavité. Le temps de vie moyen d’un photon dépend du temps entre ses rencontres avec le miroir de sortie et de la probabilité de transmission par rencontre. Le comptage à temps d’observation fixé transforme cette probabilité en fluctuations du nombre de photons sortis.

Une somme d’essais de Bernoulli indépendants suit une loi binomiale. La loi de Poisson apparaît pour des événements rares lorsqu’on maintient la moyenne du nombre de succès. Le moment factoriel d’ordre deux se calcule en décalant l’indice de sommation dans la série exponentielle. Il permet de déduire la variance de la loi. Pour convertir un comptage en puissance, multiplier par l’énergie par photon et diviser par la durée de mesure.

Pour la pression de radiation, faire le bilan de quantité de mouvement avant de calculer une force moyenne. Lorsqu’un miroir se déplace, deux fronts émis de part et d’autre d’un paquet se réfléchissent en des positions différentes. Le calcul de leur séparation à un même instant permet de comparer les densités avant et après réflexion.

#### 4.1 — Le laser

### Q33

> [!INDICATION]
> Reconstituer l’acronyme à partir de l’expression anglaise. Identifier le rayonnement amplifié et le mécanisme microscopique d’émission qui assure le gain.

#### Solution

**LASER** signifie *Light Amplification by Stimulated Emission of Radiation*, soit amplification de lumière par émission stimulée de rayonnement.

### Q34

> [!INDICATION]
> Situer le premier laser optique réalisé en laboratoire dans la chronologie des sources fondées sur l’émission stimulée. Le nom du milieu actif peut aider à retrouver l’expérience et la date attendues.

#### Solution

Le premier laser a fonctionné en **1960**. Theodore Maiman a réalisé un laser à rubis.

### Q35

> [!INDICATION]
> Comparer les deux sources suivant l’ouverture angulaire, la largeur du spectre et la stabilité des relations de phase. Relier ces propriétés au rôle de la cavité et à l’émission du filament chaud.

#### Solution

La lumière laser est **directive, spectralement étroite et cohérente**. Le faisceau diverge peu et sa faible largeur spectrale favorise la cohérence temporelle. Les relations de phase à travers le faisceau traduisent aussi sa cohérence spatiale. Une ampoule à incandescence émet un spectre thermique large dans de nombreuses directions, avec une faible cohérence.

### Q36

> [!INDICATION]
> Estimer quelle fraction de la puissance de chaque source peut entrer dans une pupille située à distance de la source. Comparer ensuite les aires sur lesquelles cette puissance est déposée sur la rétine, en tenant compte de l’étendue apparente de l’ampoule et de la focalisation du faisceau laser.

#### Solution

À un mètre d’une ampoule supposée isotrope, une pupille de diamètre $3\,\mathrm{mm}$ présente une aire $S_p\simeq7\times10^{-6}\,\mathrm{m^2}$. En majorant la puissance rayonnée par les $100\,\mathrm W$ électriques, la puissance entrant dans la pupille est bornée par

$$P_{\mathrm{pupille}}\le(100\,\mathrm W)\frac{S_p}{4\pi r^2}$$

$$P_{\mathrm{pupille}}\lesssim6\times10^{-5}\,\mathrm W$$

Un faisceau laser de $10\,\mathrm{mW}$ plus étroit que la pupille peut apporter la quasi-totalité de sa puissance dans l’œil.

Pour un faisceau peu divergent, la diffraction donne une taille de tache de l’ordre de $\lambda f/D$. Avec une longueur d’onde de $0{,}6\,\mathrm{\mu m}$, une focale oculaire de $17\,\mathrm{mm}$ et un diamètre éclairé de quelques millimètres, le rayon de la tache est de l’ordre de $10\,\mathrm{\mu m}$. Un filament de quelques millimètres vu à un mètre forme une image rétinienne de quelques dizaines de micromètres. Le flux laser, bien supérieur au flux capté de l’ampoule, est concentré sur une très petite aire. L’éclairement énergétique de cette tache peut atteindre **quelques $10^7\,\mathrm{W\,m^{-2}}$**, d’où le danger pour la rétine.

### Q37

> [!INDICATION]
> Calculer le temps entre deux possibilités de sortie et le nombre moyen de possibilités avant une transmission. On peut aussi écrire la probabilité qu’un photon soit encore présent après un nombre donné d’allers-retours.

#### Solution

La durée d’un aller-retour est $2L/c$. Le nombre de rencontres avec le miroir avant jusqu’à la première transmission suit une loi géométrique de paramètre $T$. Sa moyenne vaut $1/T$. Le décalage entre la création du photon et sa première rencontre avec le miroir est de l’ordre d’un aller-retour au plus. Pour $T\ll1$,

$$\boxed{t_{\mathrm{vie}}\simeq\frac{2L}{cT}}$$

### Q38

> [!INDICATION]
> Exprimer ce que le miroir laisse sortir à partir de la puissance qui le frappe. Pour la durée de vie, calculer séparément le temps d’un aller-retour et le nombre moyen d’allers-retours.

#### Solution

Le miroir avant transmet la fraction $T$ de la puissance incidente sur sa face intérieure, d’où

$$P_{\mathrm{in}}=\frac{P}{T}$$

$$\boxed{P_{\mathrm{in}}=0{,}20\,\mathrm W}$$

Par Q37, avec $L=0{,}20\,\mathrm m$ et $T=0{,}05$,

$$\boxed{t_{\mathrm{vie}}\simeq2{,}7\times10^{-8}\,\mathrm s}$$

#### 4.2 — Statistique des photons émis par un laser

### Q39

> [!INDICATION]
> Utiliser l’énergie qui frappe le miroir avant durant l’intervalle de mesure. Remplacer la puissance incidente sur ce miroir à l’aide de la puissance moyenne émise et du coefficient de transmission.

#### Solution

L’énergie incidente sur le miroir avant pendant $\tau$ vaut $P_{\mathrm{in}}\tau$. En la divisant par l’énergie $hc/\lambda$ d’un photon et en utilisant $P_{\mathrm{in}}=P/T$, on trouve

$$\boxed{N=\frac{P\tau\lambda}{Thc}}$$

### Q40

> [!INDICATION]
> Calculer la probabilité d’une liste fixée de transmissions et de réflexions en posant l’indépendance des essais. Compter ensuite combien de listes distinctes contiennent exactement le nombre voulu de transmissions.

#### Solution

Dans le modèle, chaque incidence est un essai de Bernoulli indépendant de probabilité de transmission $T$. Les $k$ transmissions peuvent être placées parmi les $N$ incidences de $\binom Nk$ façons.

$$\boxed{p_k=\binom Nk T^k(1-T)^{N-k}}$$

### Q41

> [!INDICATION]
> Remplacer la probabilité de transmission par le rapport de la moyenne au nombre d’essais. Réécrire le coefficient binomial sous la forme d’un produit comportant un nombre fixé de facteurs.

> [!INDICATION]
> Isoler le facteur dont l’exposant tend vers l’infini. Passer au logarithme pour traiter sa limite, en conservant la précision adaptée à ce grand exposant.

#### Solution

On pose $T=\mu/N$. Pour $k$ fixé,

$$\binom Nk\left(\frac{\mu}{N}\right)^k=\frac{\mu^k}{k!}\prod_{j=0}^{k-1}\left(1-\frac{j}{N}\right)$$

Le produit tend vers 1, avec la convention du produit vide pour $k=0$. Par ailleurs,

$$(N-k)\ln\!\left(1-\frac{\mu}{N}\right)\longrightarrow-\mu$$

Par exponentiation de ce dernier terme et multiplication par le premier facteur,

$$\boxed{p_k\longrightarrow\frac{\mu^k}{k!}e^{-\mu}}$$

### Q42

> [!INDICATION]
> Dans chaque terme de la somme de la moyenne, utiliser le facteur de comptage pour abaisser d’une unité l’indice de la factorielle. Identifier la série qui apparaît après changement d’indice et interpréter la moyenne via la probabilité par essai.

#### Solution

Dans la somme de la moyenne, le terme $k=0$ est nul et $k/k!=1/(k-1)!$ pour $k\ge1$. Le changement d’indice $j=k-1$ donne

$$\bar k=\mu e^{-\mu}\sum_{j=0}^{\infty}\frac{\mu^j}{j!}$$

La somme vaut $e^\mu$, d’où

$$\bar k=\mu$$

$$\boxed{\bar k=NT}$$

La fraction moyenne des incidences qui donnent une transmission est $T$, conformément à la transmission en intensité du miroir.

### Q43

> [!INDICATION]
> Décomposer le carré du nombre de photons en un produit de deux entiers consécutifs et un terme linéaire. Relier la puissance mesurée au nombre de photons avec une durée et une longueur d’onde fixées.

#### Solution

Le facteur $k(k-1)$ annule les termes $k=0$ et $k=1$. Le changement d’indice $j=k-2$ donne

$$\overline{k(k-1)}=\mu^2 e^{-\mu}\sum_{j=0}^{\infty}\frac{\mu^j}{j!}$$

Par conséquent, $\overline{k^2}=\mu^2+\mu$ et la variance est $\mu$.

$$\boxed{\sigma(k)=\sqrt{\mu}}$$

La puissance mesurée est proportionnelle au nombre de photons reçus pendant $\tau$. Avec $\mu=P\tau\lambda/(hc)$,

$$\boxed{\frac{\sigma(k)}{\bar k}=\sqrt{\frac{hc}{P\tau\lambda}}}$$

> [!PIEGE]
> Un moment d’ordre deux et une variance représentent des grandeurs différentes. Pour former la variance, retirer le carré de la moyenne, puis prendre la racine seulement au stade de l’écart-type.

### Q44

> [!INDICATION]
> Évaluer l’énergie d’un photon puis le nombre moyen de photons pour la durée la plus longue. Pour la seconde durée, utiliser la loi d’échelle avec le temps établie à partir du comptage de Poisson.

#### Solution

Pour $\lambda=630\,\mathrm{nm}$, l’énergie d’un photon vaut environ $3{,}1\times10^{-19}\,\mathrm J$. À $P=10\,\mathrm{mW}$, le débit moyen est donc d’environ $3{,}2\times10^{16}\,\mathrm{s^{-1}}$. En appliquant Q43 pour une mesure de durée $1\,\mathrm s$,

$$\boxed{\frac{\sigma(k)}{\bar k}\simeq5{,}6\times10^{-9}}$$

Pour une mesure de durée $1\,\mathrm{ns}$,

$$\boxed{\frac{\sigma(k)}{\bar k}\simeq1{,}8\times10^{-4}}$$

#### 4.3 — Réduction des fluctuations d’intensité

### Q45

> [!INDICATION]
> Écrire les quantités de mouvement d’un photon juste avant et juste après sa réflexion. En déduire l’impulsion transmise au miroir, puis faire intervenir le débit de photons et l’équilibre avec le ressort.

#### Solution

On oriente $Ox$ dans le sens de propagation incidente. À la réflexion, la composante de la quantité de mouvement du photon passe de $h/\lambda$ à $-h/\lambda$. Chaque photon cède au miroir l’impulsion $2h/\lambda$ selon $Ox$.

Pendant $\mathrm dt$, le miroir reçoit en moyenne $P\lambda\,\mathrm dt/(hc)$ photons, ce qui donne

$$\overline F=\frac{2P}{c}$$

L’équilibre quasi statique avec la force de rappel impose $K\bar x=\overline F$.

$$\boxed{\bar x=\frac{2P}{Kc}}$$

### Q46

> [!INDICATION]
> Utiliser la longueur du paquet incident et la répartition uniforme des photons. Vérifier la dimension de la densité demandée.

#### Solution

Les $k_n$ photons occupent initialement une longueur $c\tau$.

$$\boxed{d_n=\frac{k_n}{c\tau}}$$

### Q47

> [!INDICATION]
> Se placer à l’instant où le premier photon du paquet atteint le miroir. Repérer la position du premier photon du paquet suivant à cet instant, puis écrire sa condition de rencontre avec le miroir en mouvement.

#### Solution

À $t_n$, le premier photon du paquet suivant se trouve à l’abscisse $x_n-c\tau$. Il atteint le miroir en $x_{n+1}$ après avoir parcouru $c(t_{n+1}-t_n)$. On en déduit

$$\boxed{t_{n+1}-t_n=\tau+\frac{x_{n+1}-x_n}{c}}$$

### Q48

> [!INDICATION]
> Comparer les positions des deux frontières réfléchies à l’instant où la seconde vient d’être réfléchie. La première a déjà parcouru une distance durant l’intervalle de la question précédente. Conserver le nombre de photons du paquet.

#### Solution

À $t_{n+1}$, le front du paquet réfléchi a atteint l’abscisse $x_n-c(t_{n+1}-t_n)$, tandis que son arrière se trouve en $x_{n+1}$. Leur séparation est la longueur réfléchie.

$$\ell'_n=x_{n+1}-x_n+c(t_{n+1}-t_n)$$

Par Q47,

$$\boxed{\ell'_n=c\tau+2(x_{n+1}-x_n)}$$

Le nombre de photons est conservé à la réflexion.

$$\boxed{d'_n=\frac{k_n}{c\tau+2(x_{n+1}-x_n)}}$$

> [!METHODE]
> Un diagramme position-temps aide à suivre les deux fronts. Les segments incidents et réfléchis ont des pentes opposées et leurs sommets sont sur la trajectoire du miroir. Pour lire la longueur finale, prendre les deux positions sur une même horizontale temporelle si le temps est porté en ordonnée.

### Q49

> [!INDICATION]
> Partir d’un miroir initialement à son recul moyen. Relier le signe de la variation de sa position à celui de la pression de radiation, puis utiliser la longueur du paquet réfléchi pour comparer ses densités.

#### Solution

Quand le miroir part de sa position moyenne, un paquet plus dense que la moyenne tend à accroître la pression de radiation. Le miroir recule, de sorte que $x_{n+1}-x_n>0$. Le paquet s’allonge après réflexion et sa densité diminue. Pour un paquet moins dense, le rappel élastique ramène le miroir vers la source. Le paquet se raccourcit et sa densité augmente s’il contient des photons. **Le mouvement du miroir atténue ainsi l’écart à la densité moyenne dans le régime de faibles déplacements étudié ensuite, lorsque le paquet précédent a laissé le miroir en $\bar x$.** Pour une position initiale quelconque, le changement de densité dépend du déplacement pendant le paquet.

### Q50

> [!INDICATION]
> Faire le bilan de quantité de mouvement sur tous les photons du paquet. Diviser par la durée effective trouvée précédemment, et utiliser la position initiale indiquée pour ce paquet particulier.

#### Solution

L’impulsion cédée par les $k_n$ photons, comptée suivant $Ox$, vaut

$$\boxed{\Delta p_n=\frac{2hk_n}{\lambda}}$$

La force moyenne associée s’obtient en divisant l’impulsion par la durée de Q47, avec $x_n=\bar x$.

$$\boxed{F_n=\frac{2hc\,k_n}{\lambda(c\tau+x_{n+1}-\bar x)}}$$

### Q51

> [!INDICATION]
> Combiner la force du paquet avec le rappel du ressort à la fin de l’interaction. Faire apparaître le polynôme en multipliant l’équation par le dénominateur qui provient de la durée.

#### Solution

À l’instant $t_{n+1}$, l’équilibre des forces impose $Kx_{n+1}=F_n$. On multiplie par $c\tau+x_{n+1}-\bar x$, qui est positif puisque c’est $c$ fois la durée d’interaction.

$$\boxed{x_{n+1}^2-x_{n+1}(\bar x-c\tau)-\frac{2hc}{\lambda K}k_n=0}$$

### Q52

> [!INDICATION]
> Chercher dans les expressions du recul et du comptage moyens une combinaison dont la dimension correspond à celle du terme constant du polynôme. Faire ensuite apparaître le nombre de photons relatif du paquet considéré.

#### Solution

On élimine $P$ entre $\bar x=2P/(Kc)$ et $\bar k=P\tau\lambda/(hc)$.

$$\frac{2hc}{\lambda K}=\frac{c\tau\bar x}{\bar k}$$

L’équation de Q51 s’écrit alors

$$\boxed{x_{n+1}(c\tau+x_{n+1}-\bar x)=c\tau\bar x\,\frac{k_n}{\bar k}}$$

### Q53

> [!INDICATION]
> Regrouper les termes qui multiplient le recul final avant de négliger les petites longueurs. Vérifier que l’approximation conserve l’échelle de déplacement annoncée pour les fluctuations usuelles du comptage.

#### Solution

Puisque $\lvert x_{n+1}-\bar x\rvert\ll c\tau$, le facteur entre parenthèses en Q52 est équivalent à $c\tau$. Sur la branche physique où la force de rappel s’oppose à la pression de radiation,

$$\boxed{x_{n+1}\simeq\bar x\frac{k_n}{\bar k}}$$

### Q54

> [!INDICATION]
> Substituer la relation entre le recul final et le nombre de photons à l’expression de la longueur réfléchie. Réexprimer le rapport des comptages à partir des densités avant réflexion.

#### Solution

Le rapport $k_n/\bar k$ est égal à $d_n/\bar d$. En reportant le déplacement de Q53 dans la longueur réfléchie de Q48, on obtient, dans la même approximation,

$$\boxed{d'_n\simeq\frac{d_n}{1+A(d_n-\bar d)/\bar d}}$$

$$\boxed{A=\frac{2\bar x}{c\tau}}$$

### Q55

> [!INDICATION]
> Relier le flux sortant au nombre total de photons répartis sur une grande longueur de faisceau. Quand les longueurs des paquets changent, déterminer le poids de chaque paquet dans cette moyenne et comparer à la moyenne employée dans un développement au premier ordre.

#### Solution

La densité moyenne du faisceau réfléchi est le nombre total de photons divisé par la longueur totale du train. Pour $M$ paquets consécutifs, la somme des longueurs réfléchies est télescopique.

$$\sum_{n=1}^M\ell'_n=Mc\tau+2(x_{M+1}-x_1)$$

Les photons sont conservés et le terme de bord est négligeable devant $Mc\tau$ sur un long train. **La densité moyenne réfléchie pondérée par les longueurs des paquets vaut donc $\bar d$.** La moyenne arithmétique par paquet vaut aussi $\bar d$ à l’ordre linéaire en fluctuation utilisé en Q56.

### Q56

> [!INDICATION]
> Introduire l’écart relatif de densité et développer le quotient donné par la Q54 autour de la densité moyenne. Identifier la partie fluctuante linéaire, en gardant le premier terme où le petit déplacement du miroir modifie son coefficient.

> [!INDICATION]
> Après centrage à l’ordre retenu, utiliser l’effet d’une multiplication par une constante sur l’écart-type. Estimer aussi l’ordre du terme quadratique qui a été laissé de côté.

#### Solution

On pose $\delta_n=(d_n-\bar d)/\bar d$. Cette fluctuation est centrée et son écart-type vaut $1/\sqrt{\bar k}$ par Q43. Dans le modèle de Q54,

$$\frac{d'_n}{\bar d}=1+(1-A)\frac{\delta_n}{1+A\delta_n}$$

Le développement au premier ordre en $\delta_n$ conserve le terme croisé $A\delta_n$.

$$d'_n=\bar d+(1-A)(d_n-\bar d)+O(\bar d A\delta_n^2)$$

Le reste est d’ordre supérieur en fluctuation et peut décaler la moyenne arithmétique d’un ordre relatif $A/\bar k$. Comme $0<A\ll1$, la partie linéaire donne

$$\boxed{\sigma(d'_n)\simeq(1-A)\sigma(d_n)}$$

La réduction est faible, car le recul moyen est très petit devant la longueur du paquet.

> [!PIEGE]
> Le changement du bruit apparaît dans un terme qui combine la petitesse du recul et celle de la fluctuation. Déclarer négligeable tout produit de ces paramètres ferait disparaître l’effet recherché avant son évaluation.

## Bilan

- **Mécanique.** Fonder un bilan stationnaire sur les puissances moyennes, distinguer le couplage au bain de la dissipation ajoutée par une boucle et exprimer les amortissements par rapport à la pulsation propre.
- **Optique et asservissement.** Additionner les champs sur chaque port, lire la pente locale de la frange et vérifier le gain de boucle aux deux échelles de temps. Le facteur deux de l’aller-retour intervient aussi dans la géométrie du miroir mobile, sous la forme d’une séparation entre fronts réfléchis.
- **Électronique.** Déduire la polarisation admissible d’un bilan de potentiels, puis la bande passante d’un bilan de courants. Une masse virtuelle peut stabiliser la tension aux bornes d’un composant sans absorber elle-même son courant.
- **Statistique et rayonnement.** Retrouver la limite de Poisson et son écart-type par le comptage. Pour des paquets de longueurs variables, distinguer le comptage, la densité et la pondération pertinente pour la moyenne. La comparaison des écarts-types se fait à l’ordre où le premier effet mécanique apparaît.
