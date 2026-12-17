# X PC — Physique A 2013 · Corrigé guidé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | GPT-6.2 Sol | ultra · standard | non renseignée | — |

## Présentation du sujet

L'épreuve « Le rayonnement solaire pour la navigation spatiale » dure quatre heures, sans calculatrice. Elle demande des résultats numériques à un chiffre significatif. Le problème part des lois locales de l'électromagnétisme pour expliquer une pression, puis réutilise cette force dans deux modèles de mécanique céleste.

- En **partie I**, on calcule la force dans la couche de peau du conducteur et on retrouve la même pression par les transferts de quantité de mouvement des photons. Les questions I.1 à I.5 remettent en place les lois locales. I.7 et I.14 demandent de soigner la géométrie.
- En **partie II**, une voile de face conserve le caractère central de la force. Le déploiement change l'énergie mécanique et la famille d'orbite. Une voile inclinée introduit un couple et une dérive du rayon. Le bilan d'énergie de II.6 et le bilan de moment cinétique de II.8 donnent chacun une étape indépendante du raisonnement.
- En **partie III**, on change de référentiel et on linéarise au voisinage de la Terre. La difficulté de III.4 vient de la direction imposée à la poussée. III.5 et III.6 se traitent à partir d'un rayon tangent et d'un rapport de longueurs.

Pour gérer les quatre heures, gardez du temps pour les croquis de fin de partie et reportez vos résultats littéraux lorsque l'application numérique peut attendre. I.11, II.1 et III.5 sont de bons points de reprise après un blocage. Les repères de l'énoncé figurent dans les solutions. À chaque question, essayez d'abord de poursuivre avec la première indication, puis ouvrez la suivante si elle est proposée.

## I. Pression de rayonnement

**Rappel de cours.** Maxwell–Faraday relie la variation du champ magnétique au rotationnel du champ électrique. Maxwell–Ampère relie à son tour le rotationnel magnétique au courant de conduction et au courant de déplacement. Pour relier champ et mouvement de matière, on applique la force de Laplace à ce courant. À la surface du métal, l'effort s'obtient en intégrant la force volumique dans la profondeur. Dans l'approche photonique, l'effort est un flux d'impulsion à travers la surface.

### Q1

> [!INDICATION]
> Prenez la divergence de la loi d'Ohm au repos et utilisez la loi de Gauss avant d'intégrer en temps.

#### Solution

**I.1** — La conservation locale de la charge s'écrit

$$\partial_t\rho+\nabla\cdot\vec j=0.$$

Dans un conducteur ohmique homogène au repos, de conductivité $\gamma$,

$$\vec j=\gamma\vec E.$$

D'après la loi de Gauss, $\nabla\cdot\vec E=\rho/\varepsilon_0$. À chaque point intérieur $\vec r$, il vient

$$\partial_t\rho+\frac{\gamma}{\varepsilon_0}\rho=0.$$

$$\boxed{\rho(\vec r,t)=\rho(\vec r,0)\exp(-t/\tau)}$$

$$\boxed{\tau=\frac{\varepsilon_0}{\gamma}}$$

La densité volumique de charge tend exponentiellement vers zéro.

> [!METHODE]
> La conservation de la charge s'applique aussi en régime variable. L'homogénéité du matériau permet d'écrire $\nabla\cdot(\gamma\vec E)=\gamma\nabla\cdot\vec E$. La solution est locale en chaque point du volume. Des charges de surface peuvent subsister alors que le volume s'est neutralisé.

### Q2

> [!INDICATION]
> Dans les équations de Maxwell, repérez le terme contenant la densité de charge et celui contenant la densité de courant.

#### Solution

**I.2** — Pour $\rho=0$, les équations de Maxwell dans le conducteur sont

$$\nabla\cdot\vec E=0.$$

$$\nabla\cdot\vec B=0.$$

$$\nabla\times\vec E=-\partial_t\vec B.$$

$$\nabla\times\vec B=\mu_0\gamma\vec E+\mu_0\varepsilon_0\partial_t\vec E.$$

> [!PIEGE]
> La neutralité volumique laisse subsister un courant. Les densités de charges positives et négatives peuvent se compenser alors que leurs mouvements diffèrent.

### Q3

> [!INDICATION]
> Partez du mouvement que le champ électrique impose aux charges mobiles. Quelles conséquences produit le courant ainsi créé, de chaque côté de l'interface ?

#### Solution

**I.3** — Le champ électrique incident met en mouvement les charges mobiles du conducteur. Les courants induits rayonnent et produisent l'onde réfléchie. Le champ total pénètre dans le conducteur en s'atténuant sur une profondeur caractéristique, appelée épaisseur de peau. Une partie de la puissance incidente est dissipée par effet Joule lorsque la conductivité est finie. **La réflexion est due aux courants induits au voisinage de la surface.**

> [!METHODE]
> Pour relier l'explication microscopique au bilan d'énergie, suivez la puissance moyenne. À la surface, le flux net entrant est le flux incident diminué du flux réfléchi. Dans un conducteur épais et en régime périodique, il alimente les pertes Joule de la couche de peau.

### Q4

> [!INDICATION]
> Comparez les courants de conduction et de déplacement pour un champ sinusoïdal.

> [!INDICATION]
> Examinez le devenir de la profondeur de peau et la condition imposée au champ électrique tangentiel de l'onde dans le vide.

#### Solution

**I.4** — Pour une pulsation $\omega$, les amplitudes du courant de conduction et du courant de déplacement sont respectivement $\gamma|\vec E|$ et $\varepsilon_0\omega|\vec E|$. La limite de bonne conduction correspond à

$$\boxed{\gamma\gg\varepsilon_0\omega}$$

Dans cette limite, la profondeur de peau vaut

$$\delta_{\rm p}=\sqrt{\frac{2}{\mu_0\gamma\omega}}.$$

Pour un conducteur épais devant $\delta_{\rm p}$, la limite parfaite correspond à une pénétration négligeable et à une réflexion totale, sans perte moyenne. À la surface, le champ électrique tangentiel total s'annule. Le champ magnétique tangentiel extérieur est associé à un courant qui devient surfacique dans la limite idéale.

Pour établir l'échelle de pénétration, on prend le rotationnel de Maxwell–Ampère à l'ordre dominant dans le métal, puis on utilise Maxwell–Faraday. Avec $\nabla\cdot\vec B=0$, on trouve une équation de diffusion.

$$\Delta\vec B=\mu_0\gamma\,\partial_t\vec B.$$

En représentation complexe de convention $\exp(i\omega t)$, le profil décroissant varie comme $\exp[-(1+i)x/\delta_{\rm p}]$. Il donne à la fois l'atténuation et le déphasage dans le métal. La limite de bonne conduction rend $\delta_{\rm p}$ petite devant la longueur d'onde dans le vide.

> [!PIEGE]
> Dans la limite parfaite, le champ magnétique peut rester non nul juste à l'extérieur. Le courant surfacique permet le saut de sa composante tangentielle.

### Q5

> [!INDICATION]
> Revenez à Maxwell–Ampère et appliquez la comparaison d'ordres de grandeur dans le métal.

#### Solution

**I.5** — Dans l'équation de Maxwell–Ampère **à l'intérieur du conducteur**, on néglige le courant de déplacement $\varepsilon_0\partial_t\vec E$ devant $\vec j$. Ainsi,

$$\boxed{\nabla\times\vec B\simeq\mu_0\vec j}$$

> [!PIEGE]
> Le rapport utilisé compare deux amplitudes à la même fréquence dans le métal. Dans le vide, le courant de déplacement reste dans Maxwell–Ampère et intervient dans la propagation des ondes.

### Q6

> [!INDICATION]
> Écrivez l'action magnétique sur la densité de courant, puis éliminez celle-ci avec l'équation précédente.

#### Solution

**I.6** — La densité volumique de force de Laplace exercée sur le courant est $\vec f_{\rm L}=\vec j\times\vec B$. La relation précédente donne

$$\boxed{\vec f_{\rm L}=\frac{1}{\mu_0}(\nabla\times\vec B)\times\vec B}$$

> [!METHODE]
> Travaillez avec des champs réels pour le produit $\vec j\times\vec B$. En notation complexe, une force moyenne issue de deux champs sinusoïdaux doit être calculée à partir du produit des champs réels ou de la formule de moyenne avec conjugaison.

### Q7

> [!INDICATION]
> Choisissez un axe normal à l'interface. Qu'imposent la géométrie plane et la divergence du champ magnétique ?

> [!INDICATION]
> Dans la force de Laplace, cherchez une dérivée spatiale totale. Intégrez dans la profondeur du conducteur avant de passer à la limite idéale.

#### Solution

**I.7** — On prend $x=0$ à la surface et $\vec e_x$ dirigé vers l'intérieur du métal. L'invariance dans le plan de la surface impose que les champs ne dépendent que de $x$ et de $t$. La composante normale de $\vec B$ est nulle par $\nabla\cdot\vec B=0$ et décroissance en profondeur. Ainsi $(\vec B\cdot\nabla)\vec B=\vec 0$. L'identité du double produit vectoriel différentiel donne

$$\vec f_{\rm L}=-\frac{1}{2\mu_0}\frac{\partial \lVert\vec B\rVert^2}{\partial x}\vec e_x.$$

On intègre la force par unité de surface dans la couche de peau, où $\vec B$ décroît vers zéro en profondeur. On obtient

$$\boxed{P(t)=\frac{\lVert\vec B(0,t)\rVert^2}{2\mu_0}}$$

La force est dirigée vers l'intérieur du conducteur. À conductivité finie, le champ magnétique est continu à l'interface dans ce modèle de courant volumique. On identifie donc $\vec B(0,t)$ au champ de la face extérieure avant de prendre la limite parfaite.

On peut vérifier le signe directement pour un champ de direction $\vec e_y$. Le rotationnel est dirigé selon $\vec e_z$ et porte le coefficient $\partial_xB_y$. Le produit de $\vec e_z$ par $\vec e_y$ donne $-\vec e_x$. Dans le profil harmonique, la moyenne temporelle de $B_y^2$ décroît exponentiellement en profondeur. La force normale moyenne est donc dirigée vers l'intérieur.

> [!METHODE]
> Gardez un modèle à profondeur de peau finie pendant l'intégration. Le courant se concentre dans une épaisseur qui tend vers zéro, tandis que son intégrale et la pression de surface restent finies.

### Q8

> [!INDICATION]
> Appliquez la condition électrique de surface, puis écrivez la relation entre champs électrique et magnétique pour chaque sens de propagation.

#### Solution

**I.8** — À la surface, la condition sur le champ électrique tangentiel impose $\vec E_{\rm r}=-\vec E_{\rm i}$. Pour une onde plane dans le vide,

$$\vec B=\frac{\vec e_{\rm prop}\times\vec E}{c}.$$

Les sens de propagation étant opposés, $\vec B_{\rm r}=\vec B_{\rm i}$ à la surface. On en déduit

$$\boxed{\vec B(0,t)=2\vec B_{\rm i}(0,t)}$$

> [!PIEGE]
> Une même formule vectorielle relie $\vec E$ et $\vec B$ pour les deux ondes, avec un vecteur de propagation propre à chacune. En réflexion normale, il faut tenir compte du changement de ce vecteur en même temps que de la condition sur $\vec E$.

### Q9

> [!INDICATION]
> Écrivez les deux contributions à l'énergie volumique de l'onde incidente. Utilisez ensuite le champ total trouvé à la surface.

#### Solution

**I.9** — Dans l'onde incidente, $\lVert\vec E_{\rm i}\rVert=c\lVert\vec B_{\rm i}\rVert$. Les densités d'énergie électrique et magnétique sont égales. Leur somme vaut

$$u=\frac{\lVert\vec B_{\rm i}\rVert^2}{\mu_0}.$$

Les résultats de I.7 et I.8 donnent donc

$$\boxed{P=2u}$$

Cette relation vaut pour les grandeurs instantanées à la surface et pour leurs moyennes temporelles.

Les deux termes de l'énergie volumique sont à évaluer dans la seule onde incidente.

$$u=\frac{\varepsilon_0\lVert\vec E_{\rm i}\rVert^2}{2}+\frac{\lVert\vec B_{\rm i}\rVert^2}{2\mu_0}.$$

À l'inverse, la formule de pression en I.7 utilise le champ total à la surface. Le passage de $\vec B_{\rm i}$ à $2\vec B_{\rm i}$ multiplie le carré du champ par quatre. Si l'onde est sinusoïdale, la moyenne du carré comporte un facteur $1/2$ qui intervient dans $u$ comme dans $P$.

### Q10

> [!INDICATION]
> Le vecteur de Poynting est un produit vectoriel de deux champs. Exploitez leur orthogonalité et la relation entre leurs modules.

#### Solution

**I.10** — Le vecteur de Poynting incident est $\vec\Pi_{\rm i}=\vec E_{\rm i}\times\vec B_{\rm i}/\mu_0$. Le module vaut $cu$, d'où

$$\boxed{P=\frac{2\lVert\vec\Pi_{\rm i}\rVert}{c}}$$

> [!METHODE]
> Pour une onde progressive dans le vide, on peut interpréter $cu$ comme l'énergie par unité de temps qui traverse une aire unité perpendiculaire à la propagation. La division par $c$ convertit ce flux d'énergie en flux de quantité de mouvement.

### Q11

> [!INDICATION]
> Identifiez la grandeur incidente donnée en watts par mètre carré. Déterminez le facteur à appliquer pour obtenir une pression et vérifiez l'unité.

#### Solution

**I.11** — Le flux solaire donné est la puissance incidente moyenne par unité de surface sous incidence normale. Ainsi,

$$P_0=\frac{2\Phi_0}{c}.$$

$$\boxed{P_0\simeq 9\times10^{-6}\ \mathrm{Pa}}$$

La force est de quelques micronewtons par mètre carré. Cette pression est environ dix milliards de fois plus faible que la pression atmosphérique.

Le calcul peut se faire de tête en divisant $2\times1350$ par $3$, puis en tenant compte de la puissance de dix du dénominateur. Pour les unités, la puissance divisée par une vitesse donne une force et $\Phi_0$ est déjà rapportée à un mètre carré.

### Q12

> [!INDICATION]
> Comparez l'énergie qui traverse par unité de temps deux sphères centrées sur le Soleil.

#### Solution

**I.12** — La luminosité solaire se répartit sur une sphère d'aire $4\pi r^2$. À incidence fixée, la pression est donc proportionnelle à $r^{-2}$. Sous incidence normale,

$$\boxed{P(r)=P_0\left(\frac{D}{r}\right)^2}$$

> [!METHODE]
> La quantité conservée dans ce raisonnement est la puissance totale traversant une sphère. Le flux par unité de surface diminue à mesure que la même puissance se répartit sur une aire plus grande.

### Q13

> [!INDICATION]
> Comptez les photons présents dans le volume qui atteint un élément de surface pendant une durée donnée.

> [!INDICATION]
> Comparez la projection normale de la quantité de mouvement de chaque photon avant et après son rebond. Reliez ensuite la densité de photons à l'énergie volumique.

#### Solution

**I.13** — Dans le vide,

$$\omega=c\lVert\vec k\rVert.$$

Le module de la quantité de mouvement d'un photon est donc $p=\hbar\omega/c$. Sous incidence normale, $nc$ photons frappent une unité de surface par unité de temps. Chacun transmet la quantité de mouvement normale $2p$ en rebondissant. Il vient

$$P=2ncp.$$

Comme $u=n\hbar\omega$, on retrouve **$P=2u$**.

Pour une surface $S$ et une durée $\Delta t$, la tranche de photons qui arrive à incidence normale a pour volume $Sc\Delta t$. Le nombre de chocs est donc $nSc\Delta t$. L'impulsion reçue par le miroir est ce nombre multiplié par $2p$. On divise successivement par $\Delta t$ puis par $S$ pour obtenir la pression. La description par une densité de photons uniforme correspond ici au flux moyen d'une onde harmonique.

### Q14

> [!INDICATION]
> Pour une incidence oblique, distinguez la surface réelle et la surface vue par le faisceau.

> [!INDICATION]
> Projetez aussi la quantité de mouvement sur la normale. Examinez ce qui est conservé lors d'une réflexion spéculaire.

#### Solution

**I.14** — Pour un angle $\alpha$ entre la direction incidente et la normale dirigée dans le sens de la pression, le nombre de photons reçus par unité de surface réelle et par unité de temps est $nc\cos\alpha$. La réflexion spéculaire inverse la composante normale de la quantité de mouvement et conserve sa composante tangentielle. Le transfert normal par photon vaut $2p\cos\alpha$. Ainsi,

$$\boxed{P=2u\cos^2\alpha}$$

**La force de pression est normale à la voile.**

> [!PIEGE]
> Les deux projections ont des origines distinctes. Une voile inclinée intercepte moins de photons par unité de surface réelle et reçoit une impulsion normale plus petite à chaque choc. Vérifiez les limites à incidence normale et à incidence rasante.

### Q15

> [!INDICATION]
> Exploitez séparément l'aire de la voile et la masse de la sonde. Pensez à convertir un mois en secondes.

#### Solution

**I.15** — En notant $F$ la force mesurée et $S$ l'aire de la voile, la pression expérimentale est

$$P_{\rm exp}=\frac{F}{S}.$$

$$\boxed{P_{\rm exp}\simeq 6\times10^{-6}\ \mathrm{Pa}}$$

Elle est du même ordre que la pression idéale à la distance terrestre. La distance au Soleil, l'incidence et la réflectivité effective peuvent influer sur cette comparaison.

Pour une force de module $F$ et de direction approximativement constante pendant un mois, l'ordre de grandeur de la variation de vitesse imputable à la voile est

$$\lVert\Delta\vec v\rVert\sim\frac{F\Delta t}{m}.$$

Avec $\Delta t$ de l'ordre de $2{,}6\times10^6\ \mathrm{s}$ comme valeur de calcul intermédiaire, on obtient

$$\boxed{\lVert\Delta\vec v\rVert\sim 9\ \mathrm{m\,s^{-1}}}$$

Ce résultat est compatible avec la dizaine de mètres par seconde annoncée. La variation du module de la vitesse dépend de la direction de la poussée.

> [!METHODE]
> Le test compare deux rapports indépendants. La division par l'aire teste la pression. La division par la masse teste l'accélération, dont l'ordre de grandeur est $4\times10^{-6}\ \mathrm{m\,s^{-2}}$. L'épaisseur serait utile pour estimer la masse de la voile à partir d'une masse volumique.

## II. Satellite en orbite héliocentrique

**Rappel de cours.** Pour une force centrale, le moment cinétique est conservé. En coordonnées polaires, son module par unité de masse vaut $r^2\dot\theta$. Une force en $1/r^2$ dérive d'un potentiel en $1/r$. Avec une poussée oblique, le mouvement reste plan dans le modèle mais le moment cinétique évolue. Il faut alors calculer la projection de la force sur la direction orthoradiale.

### Q16

> [!INDICATION]
> Écrivez la loi de Newton dans la direction radiale en utilisant l'accélération du mouvement circulaire uniforme.

#### Solution

**II.1** — Sur une orbite circulaire, l'accélération est centripète, de module $v^2/r$. La gravitation solaire donne

$$\frac{v^2}{r}=\frac{GM}{r^2}.$$

$$\boxed{v=\sqrt{\frac{GM}{r}}}$$

> [!PIEGE]
> La vitesse est tangentielle et l'accélération est radiale. L'égalité écrite avec les modules donne $v^2/r$, même si le module de la vitesse est constant.

### Q17

> [!INDICATION]
> Multipliez par l'aire de la voile la pression trouvée en I.12 et précisez le sens de la force.

#### Solution

**II.2** — Sous incidence normale, la voile reçoit la pression de I.12 sur toute sa surface. En notant $\vec e_r$ le vecteur unitaire dirigé du Soleil vers le satellite,

$$\boxed{\vec F_{\rm R}=P_0S\frac{D^2}{r^2}\vec e_r}$$

> [!METHODE]
> Fixez le sens des forces avant de comparer leurs modules. Avec $\vec e_r$ sortant, la gravitation a une projection négative et la poussée normale a une projection positive.

### Q18

> [!INDICATION]
> Égalisez les modules des deux forces. Quelle dépendance commune en $r$ disparaît ?

> [!INDICATION]
> Appliquez le résultat de II.1 à la Terre pour éliminer $GM$.

#### Solution

**II.3** — Les modules des deux forces sont égaux pour la masse surfacique critique $\sigma_c$ telle que

$$GM\sigma_c=P_0D^2.$$

La relation de II.1 appliquée à la Terre donne $GM=Dv_0^2$. Ainsi,

$$\boxed{\sigma_c=\frac{P_0D}{v_0^2}}$$

Cette compensation peut se produire à plusieurs distances avec la même masse surfacique, car le rapport des modules est indépendant de $r$. Le rapport $\sigma_c/\sigma$ est géométriquement lié à l'aire disponible par unité de masse. Il servira aussi de coefficient de poussée dans les questions suivantes.

### Q19

> [!INDICATION]
> Convertissez la distance et la vitesse en unités SI. Pour une plaque homogène, exprimez la masse par unité d'aire à partir de son volume.

#### Solution

**II.4** — En unités SI, on applique la relation précédente avec $D=1{,}5\times10^{11}\ \mathrm m$ et $v_0=3\times10^4\ \mathrm{m\,s^{-1}}$. Le calcul intermédiaire donne $1{,}5\times10^{-3}\ \mathrm{kg\,m^{-2}}$, soit à un chiffre significatif

$$\boxed{\sigma_c\simeq 2\times10^{-3}\ \mathrm{kg\,m^{-2}}}$$

Pour une voile seule, de masse volumique $\rho_{\rm mat}$ de l'ordre de $10^3\ \mathrm{kg\,m^{-3}}$, l'épaisseur correspondante est $e=\sigma_c/\rho_{\rm mat}$. **Elle est de l'ordre du micromètre.** La masse surfacique $\sigma$ de l'énoncé comprend aussi la charge utile et la structure.

Avant arrondi, les puissances de dix du produit au numérateur donnent $10^{-6}\times10^{11}=10^5$ et celles du carré au dénominateur donnent $10^8$. Cela place naturellement la masse surfacique à l'échelle de $10^{-3}\ \mathrm{kg\,m^{-2}}$. Pour l'épaisseur, utiliser une masse volumique typique suffit à répondre en ordre de grandeur.

### Q20

> [!INDICATION]
> Factorisez la force radiale totale et intégrez par rapport à $r$ en fixant l'origine du potentiel.

> [!INDICATION]
> Distinguez le signe du coefficient de la force centrale du signe de l'énergie mécanique.

#### Solution

**II.5** — On pose $q=\sigma_c/\sigma$. Sous incidence normale, la résultante est

$$\vec F=-\frac{GMm(1-q)}{r^2}\vec e_r.$$

Avec une origine de l'énergie potentielle à l'infini, $\vec F=-(\mathrm dE_{\rm p}/\mathrm dr)\vec e_r$ donne

$$\boxed{E_{\rm p}(r)=-\frac{GMm}{r}\left(1-\frac{\sigma_c}{\sigma}\right)}$$

Pour un moment cinétique non nul, la classification est la suivante.

| Masse surfacique | Résultante | Trajectoires possibles |
| --- | --- | --- |
| $\sigma>\sigma_c$ | Attractive | Ellipse, dont le cercle, si $E_{\rm m}<0$. Parabole si $E_{\rm m}=0$. Hyperbole si $E_{\rm m}>0$. |
| $\sigma=\sigma_c$ | Nulle | Mouvement rectiligne uniforme ou repos. |
| $\sigma<\sigma_c$ | Répulsive | Branche d'hyperbole, avec $E_{\rm m}>0$. |

Un moment cinétique nul donne un mouvement radial lorsque la force est non nulle.

Pour une force attractive, on peut retrouver la classification avec le potentiel effectif. En notant $h$ le moment cinétique par unité de masse, on écrit

$$E_{\rm eff}(r)=\frac{mh^2}{2r^2}-\frac{GMm(1-q)}{r}.$$

Lorsque $q<1$, le minimum correspond au cercle. Une énergie supérieure à ce minimum mais négative impose deux rayons extrêmes. La conique de la force en $1/r^2$ est alors une ellipse, comme le montre aussi l'équation polaire de II.6. À partir de l'énergie nulle, l'infini devient accessible. Lorsque $q>1$, le potentiel effectif décroît de l'infini vers zéro et une trajectoire non radiale a un seul rayon de rebroussement, ce qui correspond à une hyperbole répulsive.

### Q21

> [!INDICATION]
> Au déploiement, déterminez les grandeurs cinématiques qui restent continues. Évaluez avec elles l'énergie dans le nouveau potentiel.

> [!INDICATION]
> Pour placer les courbes sur un croquis commun, partez du même point avec la même tangente. Le moment cinétique permet de calculer l'évolution de l'inverse du rayon en fonction de l'angle.

#### Solution

**II.6** — Soit $r$ le rayon initial et $A$ le point de déploiement. Le déploiement est supposé instantané et sans impulsion, de sorte que la vitesse en $A$ reste tangentielle et de module $\sqrt{GM/r}$. Après déploiement, le potentiel de II.5 fixe la nouvelle énergie mécanique, qui est ensuite conservée.

$$\boxed{E_{\rm m}=\frac{GMm}{r}\left(\frac{\sigma_c}{\sigma}-\frac12\right)}$$

| Rapport $\sigma/\sigma_c$ | Nouvelle trajectoire |
| --- | --- |
| $>2$ | Ellipse |
| $2$ | Parabole |
| Entre $1$ et $2$ | Hyperbole attractive |
| $1$ | Droite tangente au cercle |
| $<1$ | Hyperbole répulsive |

Pour préciser le tracé, on note $R(\varphi)$ la distance au Soleil et on mesure $\varphi$ à partir de $OA$ dans le sens du mouvement. Le moment cinétique par unité de masse est $h=R^2\dot\varphi$ et vérifie $h^2=GMr$. En posant $u=1/R$, l'accélération radiale s'écrit $-h^2u^2(u''+u)$, où la dérivation est faite par rapport à $\varphi$. La force en $1/R^2$ impose alors

$$u''+u=\frac{1-q}{r}.$$

En $A$, $u(0)=1/r$ et $u'(0)=0$. Par suite,

$$\boxed{R(\varphi)=\frac{r}{1-q+q\cos\varphi}}$$

On retient la branche accessible depuis $\varphi=0$ et de dénominateur positif. Les nouvelles trajectoires sont tangentes au cercle en $A$, point de distance minimale au Soleil pour $q>0$.

Dans le croquis, $A$ est à droite de $O$ et la vitesse initiale est orientée vers le haut. Les tracés représentent $q=0$ (cercle C), $q=1/4$ (ellipse E), $q=1/2$ (parabole P), $q=3/4$ (hyperbole attractive H), $q=1$ (tangente T) et $q=2$ (hyperbole répulsive R). Une étoile marque des courbes très proches à l'échelle du dessin. Les trajectoires ouvertes sont tracées après le déploiement.

```text
                            HH          T                    RR
                             HH         T                   RR
                              H         T                  RR
PPP                           HH        T                 RR
  PPPPP                        HH       T                RR
      PPPPP                     H       T              RRR
          PPPPP                 HH      T             RR
              PPPP               HH     T            RR
                 PPPP             H     T           RR
                    PPPP          HH    T          RR
                       PPPP        HH   T         RR
                          PPPP      H   T        RR
                             PPP    HH  T       RR
                               PPP   H  T     RRR
                                 PPP HH T    RR
                         EEEEEEE   PP H T   RR
                     EEEEE     EEEEEPPHHT  RR
                   EEE      CCCCCCC***PHT RR
                 EEE      CCC       C****RR
                EE       CC           C**R
                E       CC             C*R
----------------E-------C-------O-------A--------------------------->
                E       CC             C*
                EE       CC           C*E
                 EEE      CCC       C**E
                   EEE      CCCCCCC**E
                     EEEEE     EEEEE
                         EEEEEEE
```

Au déploiement, la vitesse circulaire initiale est plus grande que la vitesse d'un cercle de même rayon sous l'attraction effective, si celle-ci subsiste. Plus généralement, à l'instant de déploiement le terme centrifuge cinématique vaut encore $GM/r^2$ dans l'équation polaire de $\ddot R$. Il vient

$$\ddot R(t_0^+)=\frac{qGM}{r^2}.$$

Le satellite commence donc à s'éloigner du Soleil, y compris dans le cas de l'ellipse. Pour une trajectoire ouverte et $q>1/2$, l'angle polaire limite se lit à l'annulation du dénominateur. Il est compris entre $\pi/2$ et $\pi$ pour une hyperbole attractive et entre $0$ et $\pi/2$ pour une hyperbole répulsive. La tangente rectiligne a pour angle limite $\pi/2$.

> [!PIEGE]
> Le seuil énergétique dépend de la vitesse acquise avant le déploiement. Le seuil qui sépare attraction et répulsion dépend de la résultante après déploiement.

### Q22

> [!INDICATION]
> Appliquez la loi de pression oblique et rapportez le module de la force de voilure à celui de la gravitation.

#### Solution

**II.7** — D'après I.14, la force de pression sous incidence $\alpha$ est $P_0S(D/r)^2\cos^2\alpha$ selon $\vec n$. En la rapportant à $F_{\rm G}=GMm/r^2$, il vient

$$\boxed{\vec F_{\rm R}=\beta F_{\rm G}\vec n}$$

$$\boxed{\beta=\frac{\sigma_c}{\sigma}\cos^2\alpha}$$

Le coefficient est positif sous éclairement oblique ou normal et nul à incidence rasante.

> [!METHODE]
> Pour la suite, décomposez la poussée suivant $\vec e_r$ et $\vec e_\theta$. L'incidence agit sur le module par la pression et sur les projections par l'orientation de la normale.

### Q23

> [!INDICATION]
> Calculez le moment de la poussée par rapport au Soleil. Quelle projection de la force y contribue ?

> [!INDICATION]
> Insérez la loi de vitesse circulaire dans $rv_\theta$ avant de dériver par rapport au temps.

#### Solution

**II.8** — On oriente $\theta$ dans le sens de révolution, de sorte que $v_\theta>0$. Dans le plan orbital, on mesure l'angle signé $\alpha$ de $\vec e_r$ vers $\vec n$. Ainsi, $\vec n\cdot\vec e_\theta=\sin\alpha$. En projection sur l'axe normal à l'orbite, le théorème du moment cinétique par unité de masse donne

$$\frac{\mathrm d}{\mathrm dt}(rv_\theta)=\frac{\beta GM}{r}\sin\alpha.$$

La gravitation et la composante radiale de la pression ont un moment nul au Soleil. À l'ordre de l'approximation quasi circulaire de l'énoncé, $v_\theta=\sqrt{GM/r}$. On en déduit

$$\boxed{\dot r=2\beta\sin\alpha\sqrt{\frac{GM}{r}}}$$

$$\boxed{\frac{v_r}{v_\theta}=2\beta\sin\alpha}$$

Pour un angle constant, si $r_i$ est le rayon au début de la manœuvre à $t_i$, la loi d'évolution approchée s'intègre sous la forme

$$r(t)^{3/2}=r_i^{3/2}+3\beta\sqrt{GM}\sin\alpha\,(t-t_i).$$

Si $\alpha$ désigne seulement la valeur positive de l'incidence, le signe du rapport est celui de $\vec n\cdot\vec e_\theta$.

En remplaçant $rv_\theta$ par $\sqrt{GMr}$, sa dérivée vaut

$$\frac{\mathrm d}{\mathrm dt}\sqrt{GMr}=\frac12\sqrt{\frac{GM}{r}}\,\dot r.$$

Le couple change ainsi le moment cinétique de l'orbite presque circulaire et entraîne une dérive du rayon. Une vérification de cohérence consiste à s'assurer que $2\beta|\sin\alpha|\ll1$. L'approximation décrit cette dérive lente. Si la voile est réorientée brusquement, la vitesse radiale est encore nulle à l'instant précis de la manœuvre et le modèle quasi circulaire laisse de côté le transitoire orbital.

### Q24

> [!INDICATION]
> Dans l'équation radiale approchée, remplacez le temps par l'angle polaire grâce à la définition de $v_\theta$.

#### Solution

**II.9** — Puisque $v_\theta=r\dot\theta$, le rapport obtenu en II.8 conduit à

$$\frac{\mathrm dr}{\mathrm d\theta}=2\beta\sin\alpha\,r.$$

$$\boxed{r(\theta)=r_i\exp\!\big[2\beta\sin\alpha\,(\theta-\theta_i)\big]}$$

La trajectoire est une **spirale logarithmique** sortante pour un couple moteur positif et rentrante pour un couple négatif. Si le couple est nul, le modèle donne un cercle. L'angle entre la tangente et la direction orthoradiale reste constant.

Croquis d'une spirale sortante, parcourue depuis $A$ dans le sens trigonométrique autour de $O$. L'écartement est amplifié.

```text
                **********
            *****        ******
         ****                 ***
        **           **         ***
      ***      *************      **
     **      ***           ***     **
    **      **               **     *
    *      **                 **    **
    *      *                   *     *
   **     **          O        A     *
          **                        **
           *                        *
           **                      **
            **                   ***
             ***               ***
               ****         ****
                  ***********
```

> [!METHODE]
> Une équation de la forme $\mathrm dr/\mathrm d\theta=kr$ donne un rayon multiplié par le même facteur à chaque tour. Ici, ce facteur est $\exp(4\pi\beta\sin\alpha)$. C'est une manière de vérifier l'allure du croquis et de distinguer cette spirale d'une spirale dont le rayon augmente d'une quantité fixe à chaque tour.

### Q25

> [!INDICATION]
> Écrivez le facteur angulaire de la dérive radiale en combinant le résultat de II.7 et celui de II.8.

> [!INDICATION]
> Comparez les bornes et l'extremum intérieur. Pensez au signe du couple recherché.

#### Solution

**II.10** — On incline la normale vers l'avant, avec $\alpha\in[0,\pi/2]$. Pour un même rayon, maximiser $\dot r$ revient à maximiser $f(\alpha)=\sin\alpha\cos^2\alpha$. La même orientation minimise le temps de transfert entre deux rayons fixés d'après II.8.

$$f'(\alpha)=\cos\alpha\left(1-3\sin^2\alpha\right).$$

Le maximum est intérieur, car $f$ est positive à l'intérieur et nulle aux deux bornes. Il correspond à

$$\boxed{\alpha=\arcsin\!\left(\frac{1}{\sqrt3}\right)}$$

Une voile de face reçoit la pression maximale mais cette poussée est purement radiale. Une voile presque de profil reçoit peu de rayonnement par unité de surface. L'angle optimal combine un flux encore important et une composante orthoradiale motrice. Une inclinaison symétrique vers l'arrière produit la dérive opposée.

## III. Statite

**Rappel de cours.** Dans un repère tournant à vitesse angulaire constante, la force centrifuge s'éloigne de l'axe de rotation et est proportionnelle à la distance à cet axe. La force de Coriolis dépend de la vitesse relative et s'annule pour un objet immobile dans le repère. Un statite est ici un équilibre dans ce repère, éventuellement réalisé par une poussée solaire. La détermination des régions accessibles combine donc une équation de statique et une contrainte de direction de poussée.

### Q26

> [!INDICATION]
> Écrivez la distance à l'axe de rotation et celle au Soleil. Placez la Terre à l'équilibre pour déterminer la vitesse du repère.

> [!INDICATION]
> Au premier ordre, gardez la variation de la norme du rayon solaire en plus des variations de ses composantes.

#### Solution

**III.1** — On note $r_{\rm S}$ la distance du satellite au Soleil. La force centrifuge dépend de la distance à l'axe de rotation, tandis que la gravitation solaire est dirigée vers $O$. Leur somme exacte dans le modèle vaut

$$\vec F_{\rm S+c}=m\omega^2\big[(D+x')\vec e_x+y\vec e_y\big]-\frac{GMm}{r_{\rm S}^3}\big[(D+x')\vec e_x+y\vec e_y+z\vec e_z\big].$$

Le mouvement circulaire de la Terre donne

$$\boxed{\omega=\sqrt{\frac{GM}{D^3}}}$$

Avec $r_{\rm S}=\sqrt{(D+x')^2+y^2+z^2}$, le développement au premier ordre est

$$\frac{1}{r_{\rm S}^3}\simeq\frac{1}{D^3}\left(1-3\frac{x'}{D}\right).$$

Les termes constants en $\vec e_x$ et les termes linéaires en $y$ se compensent. Il reste

$$\boxed{\vec F_{\rm S+c}\simeq m\omega^2(3x'\vec e_x-z\vec e_z)}$$

Au premier ordre, la variation de $r_{\rm S}^2$ est $2Dx'$. Les termes en $y^2$ et $z^2$ sont du deuxième ordre. Dans la force solaire, la variation du dénominateur et celle du numérateur contribuent toutes deux à la composante en $\vec e_x$. Suivant $\vec e_z$, la gravitation solaire ramène vers le plan orbital et la force centrifuge n'a aucune projection.

### Q27

> [!INDICATION]
> Sur l'axe, écrivez la gravitation terrestre avec un signe valable des deux côtés de la Terre, puis annulez la force totale.

#### Solution

**III.2** — Sur l'axe $Ox$, la gravitation terrestre a pour composante $-GM_\oplus m x'/|x'|^3$. La force de Coriolis s'annule à l'équilibre. Pour $x'\ne0$, la condition d'équilibre s'écrit

$$3\omega^2=\frac{GM_\oplus}{|x'|^3}.$$

Les deux solutions sont $x'=-d$ pour $L_1$ et $x'=d$ pour $L_2$, où

$$\boxed{d=D\left(\frac{M_\oplus}{3M}\right)^{1/3}}$$

La condition de validité est $d/D\ll1$. Elle est satisfaite pour le rapport de masses de la question suivante, qui donne $d/D=10^{-2}$.

> [!METHODE]
> Comparez l'action terrestre, dont le module décroît en $1/|x'|^2$, à la force résiduelle solaire et centrifuge, dont le module croît comme $|x'|$. L'égalité entre ces deux lois explique la racine cubique. La symétrie des deux distances résulte de la linéarisation autour de la Terre.

### Q28

> [!INDICATION]
> Calculez le rapport $d/D$ avant de multiplier par la distance Terre–Soleil.

#### Solution

**III.3** — Avec $M_\oplus/M=3\times10^{-6}$, le rapport sous la racine cubique vaut $10^{-6}$. On obtient $d=10^{-2}D$, soit $1{,}5\times10^6\ \mathrm{km}$ avant arrondi.

$$\boxed{d\simeq 2\times10^6\ \mathrm{km}}$$

Le rapport $d/D$ est aussi un contrôle du développement de III.1. En conservant les valeurs de calcul jusqu'à la comparaison avec l'ombre, on évite qu'un arrondi masque la proximité de $d$ et $\delta$.

### Q29

> [!INDICATION]
> La voile réalise une partie des directions de poussée, même si son aire est réglable. Identifiez la condition sur la projection de la force requise suivant les rayons.

> [!INDICATION]
> Distinguez les signes de $x'$ et du facteur qui dépend de la distance à la Terre. Traitez à part les frontières où la projection s'annule.

#### Solution

**III.4** — Soit $s=\sqrt{x'^2+y^2+z^2}$ la distance au centre de la Terre. La force à fournir par la voile est l'opposée de la somme des forces centrifuge et gravitationnelles. Avec le résultat de III.1,

$$\vec F_{\rm requise}=m\omega^2\left[3x'\left(\frac{d^3}{s^3}-1\right)\vec e_x+3\frac{d^3}{s^3}y\vec e_y+\left(1+3\frac{d^3}{s^3}\right)z\vec e_z\right].$$

Toute poussée non nulle de la voile a une composante selon $\vec e_x$ strictement positive. En effet, la normale prise dans le sens de la poussée vérifie $\vec n\cdot\vec e_x=\cos\alpha>0$ pour une voile éclairée. Lorsque la voile est de profil, cette projection et la pression sont nulles. Réciproquement, pour une force à composante longitudinale positive, on oriente $\vec n$ dans sa direction et on ajuste l'aire à $\lVert\vec F_{\rm requise}\rVert/P(\alpha)$.

La condition est donc $x'(d^3/s^3-1)>0$. Dans le domaine de l'approximation et à l'extérieur de la Terre, **l'équilibre est possible dans les régions suivantes**.

- **Côté Soleil,** $x'<0$ et $s>d$.
- **Côté opposé,** $x'>0$ et $s<d$.
- **Aux points $L_1$ et $L_2$,** la force requise est nulle et la voile peut être mise de profil.

Sur les frontières $x'=0$ ou $s=d$, les deux composantes transversales de la force requise s'annulent simultanément seulement en $L_1$ et $L_2$.

Dans cette coupe hors échelle contenant l'axe $Ox$, les dièses marquent les régions admissibles, les points dessinent le cercle frontière de rayon $d$ et les deux « o » indiquent les équilibres à poussée nulle. Le trait vertical est la trace du plan $x'=0$. La Terre est repérée par T.

```text
rayons solaires --->
####################....|....
###############..       |#######..
#############.          |##########.
###########.            |############.
##########.             |#############.
#########.              |##############.
---------o--------------T--------------o--------> x'
        L1            Terre           L2
#########.              |##############.
##########.             |#############.
###########.            |############.
#############.          |##########.
###############..       |#######..
####################....|....
```

Pour tracer la coupe, partez du plan médian $x'=0$ et de la sphère de rayon $d$ centrée sur la Terre. Sur une coupe qui contient $Ox$, cette sphère devient un cercle. Du côté solaire, testez le signe de la force requise en un point de l'axe avant $L_1$. Du côté opposé, testez-le entre la surface terrestre et $L_2$. Dans chaque demi-plan, le passage par le cercle change le signe de la composante longitudinale requise.

> [!PIEGE]
> Le calcul concerne l'existence d'un équilibre statique. Sur le cercle ou le plan frontière, une poussée purement transverse est irréalisable dans ce modèle. Il faut vérifier séparément où la force requise s'annule complètement.

### Q30

> [!INDICATION]
> Placez-vous à l'extrémité de l'ombre sur l'axe. Tracez un rayon tangent à la Terre et au Soleil, puis comparez les deux rayons angulaires.

#### Solution

**III.5** — Au sommet du cône d'ombre, le Soleil et la Terre vus depuis l'axe ont le même rayon angulaire. Leurs centres sont à des distances respectives $D+\delta$ et $\delta$. L'égalité des sinus des rayons angulaires donne

$$\frac{R_\oplus}{\delta}=\frac{R}{D+\delta}.$$

$$\boxed{\delta=D\frac{R_\oplus}{R-R_\oplus}}$$

Sur l'axe au-delà de la Terre, le disque terrestre masque entièrement le Soleil jusqu'à cette limite.

Pour chaque astre, le rayon tiré au point de tangence est perpendiculaire à la ligne de visée tangente. Le rapport du rayon de l'astre à sa distance au satellite donne donc le sinus exact du rayon apparent. La géométrie des triangles rectangles suffit à établir le résultat sans approximation de petits angles. Plus près de la Terre que la pointe du cône, le rayon apparent terrestre est le plus grand.

### Q31

> [!INDICATION]
> Exprimez d'abord $\delta/D$ en fonction du rapport des rayons. Gardez ce rapport pour comparer la pointe à $L_2$.

#### Solution

**III.6** — En reportant $R_\oplus/R=9\times10^{-3}$ dans l'expression de III.5, on obtient

$$\frac{\delta}{D}=\frac{9\times10^{-3}}{1-9\times10^{-3}}.$$

Le produit par $D$ donne environ $1{,}36\times10^6\ \mathrm{km}$ avant arrondi, soit

$$\boxed{\delta\simeq 1\times10^6\ \mathrm{km}}$$

La comparaison des distances avant arrondi donne $\delta/d\simeq0{,}91$. **La pointe du cône d'ombre se trouve entre la Terre et $L_2$.**

> [!METHODE]
> Comparez directement les rapports à $D$. Le rapport $\delta/D$ est voisin de $9\times10^{-3}$, à corriger légèrement par le facteur $1/(1-9\times10^{-3})$. Il reste inférieur à $10^{-2}$, valeur de $d/D$.

### Q32

> [!INDICATION]
> Superposez le cône d'ombre au croquis de III.4. Distinguez les points qui exigent une poussée de ceux où les autres forces se compensent.

#### Solution

**III.7** — Dans l'ombre totale, la pression solaire s'annule. Il faut donc retirer de la région admissible côté opposé au Soleil la portion comprise dans le cône d'ombre de la Terre. En coupe, les deux tangentes communes au Soleil et à la Terre délimitent l'ombre totale et convergent vers le point axial $x'=\delta$. La région côté Soleil et les points $L_1$ et $L_2$ subsistent. En pénombre, la partie visible du Soleil fournit encore un flux. Dans le modèle à direction des rayons fixée et à aire ajustable, la diminution de ce flux entraîne une augmentation de l'aire requise.

Le croquis reprend la coupe de III.4. Les « x » figurent l'ombre totale retranchée. L'astérisque situe sa pointe, à $x'=\delta$. L'ouverture du cône est amplifiée.

```text
rayons solaires --->
####################....|....
###############..       |#######..
#############.          |##########.
###########.            |xx##########.
##########.             |xxxxx########.
#########.              |xxxxxxxx######.
---------o--------------Txxxxxxxxxxx*--o--------> x'
        L1            Terre           L2
#########.              |xxxxxxxx######.
##########.             |xxxxx########.
###########.            |xx##########.
#############.          |##########.
###############..       |#######..
####################....|....
```

Le cône d'ombre est centré sur l'axe antisolaire. La coupe de III.4 doit donc être évidée au voisinage de cet axe uniquement à l'intérieur de la région aval. Sur l'axe, au-delà de la pointe, le Soleil redevient partiellement visible. Comme $\delta<d$, un intervalle axial admissible subsiste entre la sortie de l'ombre totale et $L_2$. Ce raisonnement conserve l'hypothèse de rayons localement parallèles pour calculer la poussée lorsque le Soleil est partiellement visible.

## Bilan

- **Pression et flux incident.** Refaire I.7 en choisissant une normale explicite, puis I.14 en comptant les photons par unité d'aire réelle. Les deux calculs entraînent à distinguer force volumique, pression de surface et flux d'énergie. Pour les applications numériques, vérifiez que le flux d'énergie divisé par une vitesse a l'unité d'une pression.
- **Mouvements à force centrale.** En II.6, séparer l'instant où le potentiel change et l'intervalle où l'énergie se conserve. Inscrire le rayon et la vitesse de départ sur le croquis permet de retrouver la tangente commune. En II.8, repérer la composante qui crée un moment avant de différencier le moment cinétique.
- **Référentiel tournant.** La force centrifuge dépend des deux coordonnées perpendiculaires à l'axe de rotation. La gravitation solaire dépend des trois coordonnées. En III.1, leur différence au premier ordre est donc anisotrope. En III.4, tester la direction de la force exigée à un point de chaque région aide à dessiner les frontières.
- **Travail à reprendre.** I.7, II.6 et III.4 forment trois exercices courts de synthèse. Revoir le calcul d'une dérivée de champ au bord d'un conducteur, le potentiel effectif et la géométrie des rayons tangents avant de les refaire sans indication.
