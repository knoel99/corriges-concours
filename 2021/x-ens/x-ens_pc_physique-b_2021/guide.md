# X-ENS PC — Physique B 2021 · Corrigé guidé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | GPT-6.2 Sol | ultra · standard | non renseignée | — |
| Révision | GPT-6.3 Astra | ultra · standard | 15/12/2026 | [voir le diff](https://github.com/knoel99/corriges-concours/commit/95264b92d8a38c3dec18a693655d7f4d73d299f9#diff-f25964b1c1b78a5f8262db2c57bc9f8fbbee8659b836d8835af10688f5e2921c) |

## Présentation du sujet

« Mécanique de la cellule » est une épreuve de quatre heures sans calculatrice qui compte 48 questions. Le suivi d'une bille renseigne sur la diffusion et permet, sous certaines hypothèses, de remonter à la viscosité du cytoplasme. L'indentation par une pointe de microscope à force atomique permet de caractériser le stockage et la dissipation d'énergie sous sollicitation mécanique.

Les parties I et II mobilisent la mécanique des fluides et les bilans de diffusion. On passe des ordres de grandeur à l'échelle de la cellule à trois modèles successifs, le gaz dilué, la marche aléatoire et le mouvement brownien d'une bille. Les parties III et IV peuvent se traiter indépendamment des deux premières. Elles mobilisent les déformations, les amplitudes complexes et le calcul du travail. Q29, Q30, Q34 et Q48 s'appuient sur des courbes à lire dans le PDF du sujet.

En temps limité, Q1 à Q7, Q21 à Q28 et Q35 à Q39 offrent des points d'entrée courts. Les changements de modèle de la partie II et l'interprétation des courbes dans les dernières parties demandent plus de temps. Essayer chaque question avant d'ouvrir les indications. Pour une lecture graphique, noter les coordonnées et leurs unités avant d'estimer une pente ou un rapport.

## Partie I — Questions préliminaires et ordres de grandeur

Les comparaisons portent sur la même échelle spatiale mais peuvent mettre en jeu des durées très différentes.

**Rappel de cours.** Dans la dérivée particulaire, $\partial_t\vec v$ décrit la variation de vitesse en un point fixe, tandis que $(\vec v\cdot\vec\nabla)\vec v$ provient du déplacement de la particule de fluide dans un champ non uniforme. Pour estimer l'ordre de grandeur d'une dérivée spatiale, diviser la variation typique du champ par la longueur sur laquelle elle se produit.

### Q1

> [!INDICATION]
> Estimer chaque dérivée spatiale à l'aide de $L$. Combien de dérivées le terme visqueux contient-il ?

> [!INDICATION]
> Convertir les micromètres et les vitesses en unités SI avant de prendre le rapport.

#### Solution

Sur une distance caractéristique $L$, le terme convectif est d'ordre $\rho_c u^2/L$ et le terme visqueux d'ordre $\eta_c u/L^2$, avec $\eta_c=\rho_c\nu_c$ en $\mathrm{Pa\,s}$. Leur rapport vaut

$$\boxed{\mathrm{Re}=\frac{uL}{\nu_c}}$$

Les données en unités SI sont $u=10^{-7}\,\mathrm{m\,s^{-1}}$, $L=10^{-5}\,\mathrm m$ et $\nu_c=10^{-3}\,\mathrm{m^2\,s^{-1}}$. On trouve $\mathrm{Re}\sim 10^{-9}$. **La convection est négligeable devant la viscosité.**

> [!METHODE]
> On peut vérifier le résultat en comparant un temps de diffusion de la quantité de mouvement, d'ordre $L^2/\nu_c$, au temps de parcours de $L$ à la vitesse $u$. Ce rapport redonne la comparaison des forces volumiques.

### Q2

> [!INDICATION]
> Introduire une durée quelconque $T$ sur laquelle le champ de vitesse change et estimer l'accélération locale.

> [!INDICATION]
> Définir la durée qui équilibre inertie locale et viscosité, puis refaire la comparaison pour la durée expérimentale.

#### Solution

L'égalité des ordres de grandeur s'écrit

$$\frac{\rho_c u}{\tau_{\mathrm{inertie}}}\sim\frac{\eta_c u}{L^2}$$

On en tire

$$\boxed{\tau_{\mathrm{inertie}}=\frac{\rho_c L^2}{\eta_c}}$$

L'application numérique donne

$$\boxed{\tau_{\mathrm{inertie}}\sim10^{-7}\,\mathrm s}$$

Pour des variations sur une durée expérimentale $T_{\mathrm{exp}}$ supérieure à la milliseconde, à l'échelle spatiale $L$, le rapport de l'inertie locale à la viscosité est d'ordre $\tau_{\mathrm{inertie}}/T_{\mathrm{exp}}\lesssim 10^{-4}$. **L'inertie locale est donc négligeable à l'échelle de la mesure.** La conservation des deux termes demandée dans le sujet se justifie pour la dynamique du transitoire rapide, sur une durée comparable à $\tau_{\mathrm{inertie}}$.

> [!PIEGE]
> Le Reynolds de Q1 porte sur l'inertie convective. Un faible Reynolds laisse la possibilité d'un transitoire rapide pendant lequel l'accélération locale compte. Pour juger cet effet, il faut une échelle de temps.

### Q3

> [!INDICATION]
> Garder dans Navier–Stokes les termes qui décrivent le transitoire de Q2. Comparer la forme de l'équation à celle de la chaleur.

#### Solution

Pour décrire le transitoire, on conserve l'accélération locale et la viscosité. Les forces de volume extérieures et le gradient de pression sont écartés conformément aux hypothèses. L'équation de Navier–Stokes se réduit à

$$\boxed{\frac{\partial\vec v}{\partial t}=\nu_c\Delta\vec v}$$

C'est l'**équation de diffusion de la quantité de mouvement** de densité $\rho_c\vec v$. La viscosité cinématique $\nu_c$ est son coefficient de diffusion. À l'échelle lente de la question précédente, le bilan devient $\Delta\vec v\simeq0$ dans ce modèle, avec les conditions aux limites appropriées.

> [!METHODE]
> Traiter une composante de $\vec v$ comme un champ scalaire. À masse volumique constante, elle est proportionnelle à la composante correspondante de la quantité de mouvement par unité de volume.

## Partie II — Suivi de particule unique et viscosité du cytoplasme

Chaque modèle relie une fluctuation microscopique à la dispersion des positions. Les questions changent de modèle de collision puis de particule, et le suivi vidéo projette le mouvement sur deux coordonnées.

**II.A — Approche microscopique de la diffusion dans un gaz**

**Rappel de cours.** La loi de Fick relie le flux diffusif au gradient de densité. Le flux compte des particules par aire et par unité de temps. La diffusivité a la dimension d'une aire divisée par une durée. Le signe de Fick exprime le transport des régions les plus concentrées vers les moins concentrées.

### Q4

> [!INDICATION]
> Suivre le volume balayé par la particule qui avance jusqu'au premier choc. Quel événement termine ce trajet ?

#### Solution

Dans le modèle à vitesse unique, on note $v$ la vitesse quadratique moyenne $\bar v$ de l'énoncé. La distance moyenne parcourue entre deux chocs vaut

$$\boxed{\ell=v\tau_{\mathrm{col}}}$$

La particule balaie un tube de volume $\sigma_{\mathrm{eff}}\ell$. Il contient en moyenne $n\sigma_{\mathrm{eff}}\ell$ centres de particules, soit un nombre d'ordre un puisqu'un choc termine le parcours. Avec le facteur numérique donné par le sujet,

$$\boxed{\ell=\frac{1}{\sqrt{2}\,n\sigma_{\mathrm{eff}}}}$$

> [!METHODE]
> Le contact entre deux sphères identiques intervient au moment où la distance des centres atteint deux rayons. Le tube des centres interceptés a pour section $\pi(2r_p)^2$. Le facteur donné par l'énoncé affine le comptage d'ordre de grandeur lorsque les autres particules bougent aussi.

### Q5

> [!INDICATION]
> Dessiner une lame juste en amont de chaque face. Estimer l'épaisseur qui peut franchir cette face pendant $\mathrm dt$.

> [!INDICATION]
> Développer les deux densités au même point pour faire apparaître le gradient.

#### Solution

Pendant $\mathrm dt$, seules les particules situées dans une lame d'épaisseur $v\,\mathrm dt$ juste en amont de chaque face peuvent la franchir vers $+x$. D'où

$$\mathrm dN_e=Sv\,n(x-\ell)\,\mathrm dt$$

$$\mathrm dN_s=Sv\,n(x+\ell)\,\mathrm dt$$

On divise le bilan $\mathrm dN_e-\mathrm dN_s$ par $S\,\mathrm dt$.

$$\Phi_{N,+x}=v\bigl[n(x-\ell)-n(x+\ell)\bigr]$$

Les deux développements au premier ordre en $\ell$ donnent

$$\boxed{\Phi_{N,+x}\simeq -2v\ell\frac{\mathrm dn}{\mathrm dx}}$$

> [!PIEGE]
> Les nombres entrant et sortant sont comptés positivement. C'est le bilan qui soustrait la contribution sortante. Pour une densité décroissante selon $x$, vérifier que le flux calculé est positif vers $+x$.

### Q6

> [!INDICATION]
> Écrire la loi de Fick selon $x$ et identifier le facteur qui multiplie le gradient dans le flux donné.

#### Solution

La loi de Fick s'écrit $\Phi_N=-D\,\mathrm dn/\mathrm dx$. D'après l'énoncé, le flux tenant compte de toutes les directions vaut $\Phi_N=\Phi_{N,+x}/6$, où $\Phi_{N,+x}$ est le flux dirigé calculé en Q5. Par identification,

$$\boxed{D=\frac{v\ell}{3}}$$

> [!METHODE]
> Le facteur $1/6$ est fourni pour passer du flux dirigé au flux selon $x$ dans le modèle du sujet. L'unité de $v\ell$ permet de vérifier l'identification du coefficient.

### Q7

> [!INDICATION]
> Remplacer la longueur par le produit de la vitesse caractéristique et du temps entre chocs. Compter les termes quadratiques de l'énergie cinétique.

#### Solution

On utilise $\ell=v\tau_{\mathrm{col}}$ dans l'approximation à vitesse unique de ce modèle. L'équipartition pour trois composantes de vitesse donne $mv^2=3k_BT$. Ainsi,

$$\boxed{D=\frac{k_BT}{m}\tau_{\mathrm{col}}}$$

> [!PIEGE]
> Le $v$ de cette question est une vitesse quadratique moyenne en trois dimensions. L'équipartition pour une seule composante donne la relation qui sera utilisée en Q13.

**II.B — Mouvement brownien et modèle de marche au hasard**

**Rappel de cours.** Pour des pas sans corrélation directionnelle, les variances des déplacements s'additionnent. Un déplacement moyen nul exprime l'absence de dérive. Le carré moyen peut être positif et croître avec le nombre de pas.

### Q8

> [!INDICATION]
> Écrire le déplacement de $A$ à $P_{i+1}$ en passant par $P_i$, puis calculer le carré de sa longueur.

#### Solution

La relation de Chasles donne $\overrightarrow{AP_{i+1}}=\overrightarrow{AP_i}+\vec d_i$. En prenant le carré de la norme,

$$AP_{i+1}^{2}=AP_i^{2}+d_i^{2}+2\vec d_i\cdot\overrightarrow{AP_i}$$

Par linéarité de la moyenne sur les marches à $N$ pas, on obtient

$$\boxed{\langle AP_{i+1}^{2}\rangle=\langle AP_i^{2}\rangle+\langle d_i^{2}\rangle+2\langle\vec d_i\cdot\overrightarrow{AP_i}\rangle}$$

> [!METHODE]
> Effectuer le calcul vectoriel avant la moyenne met en évidence le produit scalaire. C'est le seul terme dont la moyenne dépend de l'hypothèse sur les orientations.

### Q9

> [!INDICATION]
> À position $P_i$ donnée, associer à toute direction du pas suivant sa direction opposée.

> [!INDICATION]
> Décomposer le carré de la longueur du pas sur la base cartésienne.

#### Solution

À $P_i$ fixé, l'isotropie du nouveau pas rend les orientations opposées équiprobables. On a donc $\langle\cos\theta_i\rangle=0$ lorsque l'angle est défini. Par l'indépendance supposée de l'angle et des normes, la moyenne de $\lVert\vec d_i\rVert\,AP_i\cos\theta_i$ est nulle. Le terme croisé s'annule aussi lorsque $P_i=A$. D'après la convention du sujet, le carré de chaque composante du pas a pour moyenne $\ell^2$. La somme des trois contributions donne

$$\langle d_i^2\rangle=3\ell^2$$

Il vient

$$\boxed{\langle AP_{i+1}^{2}\rangle=\langle AP_i^{2}\rangle+3\ell^2}$$

> [!PIEGE]
> L'isotropie des pas considérés séparément autoriserait une persistance entre pas successifs. Le modèle de marche suppose ici que le nouveau pas n'a pas d'orientation privilégiée par rapport au déplacement déjà accumulé.

### Q10

> [!INDICATION]
> Appliquer la récurrence à partir de $P_0$. Quelle est la valeur initiale du carré du déplacement ?

#### Solution

La moyenne porte sur les marches partant de $P_0=A$, avec un point d'arrivée aléatoire. On ajoute $3\ell^2$ à chacun des $N$ pas à partir du carré initial nul. Avec $\vec\delta=\overrightarrow{AP_N}$,

$$\boxed{\langle\lVert\vec\delta\rVert^2\rangle=3N\ell^2}$$

> [!METHODE]
> La racine du déplacement quadratique moyen donne la taille caractéristique du nuage des positions finales. Les réalisations peuvent terminer à différentes distances du point de départ.

### Q11

> [!INDICATION]
> Écrire la durée totale sur un chemin comme somme des durées des pas, puis moyenner.

#### Solution

La moyenne de la somme des durées des $N$ pas vaut

$$t=N\tau_{\mathrm{col}}$$

La substitution donne

$$\boxed{\langle\lVert\vec\delta\rVert^2\rangle=\frac{3\ell^2}{\tau_{\mathrm{col}}}\,t}$$

> [!METHODE]
> La moyenne de la somme vaut la somme des moyennes, même si certaines durées sont corrélées. Le nombre de pas $N$ est fixé.

### Q12

> [!INDICATION]
> Identifier le coefficient du temps dans le déplacement quadratique moyen en trois dimensions.

> [!INDICATION]
> Réécrire la réponse de Q6 avec une longueur et une durée. Vérifier quelle longueur intervient dans chaque modèle.

#### Solution

L'hypothèse d'ergodicité de l'énoncé permet d'identifier la moyenne d'ensemble de Q11 à la moyenne temporelle $\overline{\lVert\vec\delta\rVert^2}=6Dt$. En comparant les coefficients de $t$, on obtient

$$\boxed{D=\frac{\ell^2}{2\tau_{\mathrm{col}}}}$$

Dans le gaz, en éliminant $v$ entre Q4 et Q6, on obtient

$$D_{\mathrm{gaz}}=\frac{\ell^2}{3\tau_{\mathrm{col}}}$$

Les deux expressions ont la même dépendance en longueur et en temps de collision, avec des facteurs $1/2$ et $1/3$ dans les conventions de l'énoncé. La longueur de Q9 est une valeur quadratique moyenne pour une **projection** du pas. Celle de Q4 caractérise le parcours **entier** entre deux chocs. En notant $s_{\mathrm{rms}}=\sqrt{\langle d_i^2\rangle}$ la longueur quadratique moyenne du pas entier en II.B, on a

$$D=\frac{s_{\mathrm{rms}}^2}{6\tau_{\mathrm{col}}}$$

Les facteurs numériques mobilisent donc aussi des conventions différentes sur la longueur.

> [!PIEGE]
> Les trois projections du pas contribuent au carré de sa norme. Les facteurs numériques se comparent avec les définitions de la longueur adoptées dans chaque modèle.

**II.C — Particule brownienne mésoscopique et modèle de Langevin**

**Rappel de cours.** Le théorème d'équipartition attribue une énergie moyenne $k_BT/2$ à chaque terme quadratique indépendant de l'énergie à l'équilibre. La loi de Stokes donnée dans le sujet décrit la traînée linéaire sur une sphère en mouvement lent dans un fluide newtonien. Malgré cette traînée, la force aléatoire entretient les fluctuations thermiques.

### Q13

> [!INDICATION]
> Repérer le terme de l'énergie cinétique associé à $\dot x$ et appliquer l'équipartition à ce seul terme.

#### Solution

Le terme cinétique $m\dot x^2/2$ contribue pour $k_BT/2$ en moyenne à l'équilibre thermique. D'où

$$\boxed{\langle\dot x^{2}\rangle=\frac{k_BT}{m}}$$

> [!PIEGE]
> La moyenne d'une composante de vitesse et la moyenne de son carré sont deux informations distinctes. Un mouvement sans dérive conserve des fluctuations de vitesse.

### Q14

> [!INDICATION]
> Projeter la dynamique selon $x$ et la multiplier par la coordonnée $x$ avant de moyenner.

> [!INDICATION]
> Développer la dérivée de $x\dot x$. Quelle hypothèse simplifie l'effet de la force aléatoire ?

#### Solution

En posant $\gamma=6\pi\eta r_p$, la projection du principe fondamental de la dynamique donne

$$m\ddot x=-\gamma\dot x+f_x$$

On multiplie par $x$ et on moyenne. L'indépendance supposée et le fait que $f_x$ est de moyenne nulle donnent $\langle xf_x\rangle=0$. Pour $Y=\langle x\dot x\rangle$, la dérivée du produit donne $\dot Y=\langle\dot x^2\rangle+\langle x\ddot x\rangle$. En injectant Q13, on obtient

$$\boxed{m\dot Y+\gamma Y=k_BT}$$

> [!METHODE]
> L'équation instantanée contient une force inconnue. En multipliant par la position, on fait apparaître une corrélation qui régit l'évolution de $\langle x^2\rangle$. L'indépendance postulée et l'équipartition suffisent à fermer l'équation moyennée.

### Q15

> [!INDICATION]
> Chercher la solution constante, puis écrire l'équation que vérifie l'écart à cette valeur.

#### Solution

L'équation du premier ordre a pour temps caractéristique

$$\boxed{\tau=\frac{m}{6\pi\eta r_p}}$$

Sa solution est

$$Y(t)=\frac{k_BT}{\gamma}+\left(Y(0)-\frac{k_BT}{\gamma}\right)e^{-t/\tau}$$

Pour $t\gg\tau$, l'exponentielle est négligeable et

$$\boxed{\langle x\dot x\rangle_{\mathrm{perm}}=\frac{k_BT}{6\pi\eta r_p}}$$

> [!METHODE]
> Le temps caractéristique est le rapport d'une masse à un coefficient de frottement linéaire. Il mesure l'amortissement de l'inertie de la bille, tandis que la durée de Q2 décrit la diffusion de la quantité de mouvement à travers le cytoplasme sur la longueur $L$.

### Q16

> [!INDICATION]
> Dériver le carré moyen de la position et réutiliser la fonction calculée en Q15.

> [!INDICATION]
> Exploiter la condition initiale avant d'intégrer. Prendre la limite des temps longs après cette intégration.

#### Solution

Comme $\langle x^2(0)\rangle=0$, la coordonnée initiale est nulle pour presque toutes les réalisations et $Y(0)=0$. En posant $D=k_BT/\gamma$, on intègre $\mathrm d\langle x^2\rangle/\mathrm dt=2Y(t)$ depuis l'instant initial.

$$\langle x^2(t)\rangle=2D\left[t-\tau\left(1-e^{-t/\tau}\right)\right]$$

Pour $t\gg\tau$, le terme linéaire domine, d'où

$$\boxed{\langle x^2(t)\rangle\sim 2Dt}$$

Le coefficient est donné par la relation d'Einstein,

$$\boxed{D=\frac{k_BT}{6\pi\eta r_p}}$$

> [!METHODE]
> La solution garde la trace du transitoire. Pour $t\ll\tau$, le développement de l'exponentielle donne $\langle x^2(t)\rangle\simeq(k_BT/m)t^2$, comme pour un déplacement initialement balistique. À long terme, l'amortissement des corrélations de vitesse conduit à la croissance diffusive.

**II.D — Rhéologie passive du cytoplasme cellulaire par suivi de particule unique**

La vidéo mesure deux coordonnées. Pour une trajectoire longue et des incréments stationnaires, on estime le déplacement quadratique moyen à un retard donné en moyennant les carrés des déplacements entre images séparées par ce retard.

### Q17

> [!INDICATION]
> Compter les composantes du déplacement accessibles sur la vidéo et écrire la contribution de chacune.

> [!INDICATION]
> Identifier la quantité donnée par la pente du tracé et revenir à la relation d'Einstein.

#### Solution

Pour une diffusion isotrope, chacune des deux coordonnées observées, mesurée depuis la position initiale, contribue pour $2Dt$. On a donc

$$\boxed{\delta^2(t)=4Dt}$$

```text
δ²
↑          /
│        /
│      /
│    /
│  /
O────────────→ t
```

Le déplacement quadratique moyen est une droite issue de l'origine. Si $p$ est la pente mesurée, $D=p/4$. La relation d'Einstein donne

$$\boxed{\eta_c=\frac{2k_BT}{3\pi R_b p}}$$

> [!METHODE]
> À retard fixé, soustraire à chaque position celle du début de l'intervalle retenu. Répéter sur plusieurs intervalles ou réalisations affine l'estimation. L'inversion d'Einstein repose sur l'hypothèse d'une agitation thermique dans un fluide newtonien et sur la loi de traînée de la bille.

### Q18

> [!INDICATION]
> Examiner l'unité du nombre $0{,}2$. Quelle conversion s'applique à une distance ? À un carré de distance ?

> [!INDICATION]
> Exprimer le retard entre images en secondes et utiliser la relation établie en Q17.

#### Solution

Le temps entre images est $\Delta t_{\min}=(1/6)\,\mathrm s$. L'unité indiquée, le pixel, correspond à une longueur, la racine du déplacement quadratique moyen $s=\sqrt{\delta^2(\Delta t_{\min})}$. On convertit $s$ avant de l'élever au carré.

$$s=(0{,}2\,\mathrm{pixel})(0{,}05\,\mu\mathrm m\,\mathrm{pixel}^{-1})$$

$$D=\frac{s^2}{4\Delta t_{\min}}$$

$$\boxed{D\simeq 1{,}5\times10^{-16}\,\mathrm{m^2\,s^{-1}}}$$

$$\eta_c=\frac{k_BT}{6\pi R_b D}$$

$$\boxed{\eta_c\simeq 1{,}5\,\mathrm{Pa\,s}}$$

Si la donnée visait le déplacement quadratique moyen $\delta^2$ lui-même, son unité devait être le pixel carré. Dans cette lecture,

$$\delta^2(\Delta t_{\min})=(0{,}2\,\mathrm{pixel}^2)(0{,}05\,\mu\mathrm m\,\mathrm{pixel}^{-1})^2$$

$$\boxed{D\simeq 7{,}5\times10^{-16}\,\mathrm{m^2\,s^{-1}}}$$

$$\boxed{\eta_c\simeq 0{,}31\,\mathrm{Pa\,s}}$$

> [!PIEGE]
> Le facteur d'étalonnage s'applique une fois à une longueur, son carré s'applique à une aire. Ici le terme « déplacement quadratique moyen » et l'unité « pixel » orientent vers deux interprétations dimensionnelles distinctes.

### Q19

> [!INDICATION]
> Écrire le déplacement total comme une somme vectorielle. Que devient le produit croisé après moyenne ?

> [!INDICATION]
> Comparer les deux contributions aux petites et grandes durées. Utiliser l'effet du logarithme sur une loi en puissance.

#### Solution

La trajectoire présente des écarts aléatoires autour d'une progression dans le sens de la dérive.

```text
               •──╮        • arrivée
        •────╮╱   ╰──•────╯
départ •╯    ╰──•
          sens de la dérive →
```

On écrit le déplacement dans le plan comme la somme d'un déplacement diffusif centré et du déplacement $\overline{\vec v}_{\mathrm{mot}}t$, où la vitesse est projetée dans le plan d'observation. Le produit croisé s'annule en moyenne. Avec $\bar v_{\mathrm{mot}}$ la norme de cette projection,

$$\boxed{\delta^2(t)=4Dt+\bar v_{\mathrm{mot}}^2t^2}$$

La diffusion domine pour $t\ll t_c$, où $t_c=4D/\bar v_{\mathrm{mot}}^2$. Pour $t\gg t_c$, le terme de dérive domine. En coordonnées logarithmiques, la pente passe de **1 à 2**.

```text
log δ²
↑                           ╱  pente 2
│                         ╱
│                       ╱
│                    ╱
│               ╱──╯
│        ╱─────╯  pente 1
│ ╱─────╯
└──────────────────────────────→ log t
                    log t_c
```

> [!METHODE]
> Pour une grandeur de loi $At^p$, la pente en coordonnées logarithmiques vaut $p$. Un changement de pente signale un changement de mécanisme dominant. Projeter la dérive dans le plan de la vidéo avant d'interpréter la courbe à deux dimensions.

### Q20

> [!INDICATION]
> Développer l'exponentielle près de l'origine puis prendre sa limite aux grandes durées.

> [!INDICATION]
> Contrôler la pente initiale avec Q17 pour donner au paramètre $D$ le même sens dans les deux expériences.

#### Solution

La bille explore une région bornée par la cage. Le schéma montre une trajectoire projetée.

```text
       ╭────────────╮
       │    •──╮    │
       │ •─╯   ╰─•  │
       │ ╰──•╮  ╱   │
       │     ╰─•    │
       ╰────────────╯
        bord de cage
```

Le temps caractéristique du modèle est $t_c=R_{\mathrm{cage}}^2/(4D)$. Aux temps courts, le développement de $1-e^{-t/t_c}$ au premier ordre donne

$$\delta^2(t)\sim4\alpha Dt$$

La croissance linéaire est diffusive. Pour retrouver le coefficient $D$ de la diffusion libre avec l'exponentielle proposée, il faut **$\alpha=1$**. Aux temps longs, le modèle sature à l'échelle du rayon de la cage au carré, comme attendu pour une exploration dans une région bornée.

$$\lim_{t\to\infty}\delta^2(t)=\alpha R_{\mathrm{cage}}^2$$

En coordonnées logarithmiques, la pente passe de **1 à 0**.

```text
log δ²
↑               ╭──────── plateau
│             ╱
│           ╱
│         ╱  pente 1
└───────────────────────→ log t
             log t_c
```

> [!METHODE]
> La transition se produit en un temps de l'ordre de celui qu'il faut pour que le déplacement quadratique moyen libre atteigne le carré du rayon de la cage. Le plateau renseigne donc sur une échelle spatiale du confinement.

## Partie III — Expériences d’indentation et d’élasticité de la cellule

On passe d'une contrainte uniforme sur un matériau à une force mesurée lors d'un contact localisé. L'expérience oscillatoire compare ensuite force et indentation au voisinage d'un point de fonctionnement.

**III.A — Déformations d’un solide élastique**

**Rappel de cours.** Une déformation est un déplacement rapporté à une longueur de référence. Une contrainte est une force rapportée à une surface et s'exprime en pascals. La force est normale à la section en traction et tangentielle au plan sollicité en cisaillement.

**III.A.a — Étirement longitudinal**

### Q21

> [!INDICATION]
> Diviser le volume final par le volume initial et développer le produit aux petites variations relatives.

#### Solution

On note $V_0=\pi r_0^2L_0$. Le volume après traction est $\pi(r_0+\Delta r)^2(L_0+\Delta L)$. Au premier ordre,

$$\frac{\Delta V}{V_0}\simeq 2\frac{\Delta r}{r_0}+\frac{\Delta L}{L_0}$$

La conservation du volume donne

$$\frac{\Delta r}{r_0}\simeq -\frac12\frac{\Delta L}{L_0}$$

Ainsi **le coefficient de Poisson vaut $\nu=1/2$** à la limite incompressible.

> [!METHODE]
> Le facteur deux vient des deux dimensions transverses. On le retrouve en écrivant la variation relative de volume d'un petit parallélépipède comme la somme des trois petites déformations de ses arêtes.

### Q22

> [!INDICATION]
> Partir de la loi de Hooke et exprimer la dimension de la contrainte à partir de la force et de l'aire.

#### Solution

Dans $\sigma=E\varepsilon_{\parallel}$, la déformation est sans dimension et la contrainte est une force par unité de surface. Le module de Young a donc la dimension d'une pression.

$$\boxed{[E]=\mathsf M\mathsf L^{-1}\mathsf T^{-2}}$$

Son unité SI est le **pascal**.

> [!METHODE]
> Un module élastique s'exprime en $\mathrm{N\,m^{-2}}$. La raideur d'un ressort reliant force et déplacement s'exprime en $\mathrm{N\,m^{-1}}$.

### Q23

> [!INDICATION]
> Reprendre le développement du volume de Q21 au premier ordre sans imposer la conservation du volume. Injecter les deux lois données pour la traction.

#### Solution

Au premier ordre, Q21 donne $\Delta V/V_0\simeq 2\varepsilon_\perp+\varepsilon_\parallel$. Comme $\varepsilon_\perp=-\nu\varepsilon_\parallel$ et $\varepsilon_\parallel=\sigma/E$,

$$\boxed{\frac{\Delta V}{V_0}\simeq\frac{1-2\nu}{E}\,\sigma}$$

> [!METHODE]
> Les lois de Poisson et de Hooke éliminent successivement la déformation transversale puis la déformation longitudinale. Contrôler la limite incompressible trouvée en Q21.

**III.A.b — Contrainte de cisaillement**

### Q24

> [!INDICATION]
> Exprimer géométriquement le rapport $\Delta x/L$ à partir de l'inclinaison, puis identifier le petit paramètre.

#### Solution

La contrainte tangentielle vaut $F/S$ et la déformation vaut $\tan\theta$. La loi de Hooke donne $G=F/(S\tan\theta)$. Pour $|\theta|\ll1$ en radians,

$$\boxed{G\simeq\frac{F}{S\theta}}$$

> [!PIEGE]
> La force tangentielle relève du module $G$. L'approximation de la tangente par l'angle suppose un angle petit, exprimé en radians.

### Q25

> [!INDICATION]
> Suivre un point du plan supérieur situé à une distance $r$ de l'axe. Rapporter le déplacement tangent à la distance entre les plans.

#### Solution

À la distance $r$ de l'axe, la rotation du plan supérieur donne au premier ordre un déplacement orthoradial algébrique $r\varphi$. Le plan inférieur étant fixe, on rapporte ce déplacement à la hauteur $L$.

$$\boxed{\varepsilon(r)=\frac{r}{L}\varphi}$$

> [!METHODE]
> Au premier ordre, la rotation déplace le point selon la tangente au cercle. La déformation augmente près du bord, ce qui importe pour pondérer les forces dans le calcul du couple.

### Q26

> [!INDICATION]
> Passer de la déformation locale à la contrainte, puis de la contrainte à la force sur l'élément d'aire.

#### Solution

La contrainte tangentielle signée vaut $G\varepsilon(r)$. La composante de la force appliquée selon le vecteur orthoradial direct $\vec e_\theta$ est cette contrainte multipliée par $\mathrm dS$.

$$\mathrm d\vec F=G\frac{r\varphi}{L}\,\mathrm dS\,\vec e_\theta$$

Sa norme vaut donc

$$\boxed{\mathrm dF=G\frac{r|\varphi|}{L}\,\mathrm dS}$$

> [!PIEGE]
> La composante selon le sens orthoradial choisi porte le signe de la torsion. Sa norme est positive ou nulle.

### Q27

> [!INDICATION]
> Former le moment d'une force tangentielle par rapport à $O$. Étudier séparément la dépendance en $r$ de la force surfacique, du bras de levier et de l'aire d'un anneau.

#### Solution

Au point $O$ du plan supérieur, le bras de levier est $r\vec e_r$. Le produit vectoriel avec la force de Q26 est porté par $\vec e_z$. On somme sur les anneaux de surface $2\pi r\,\mathrm dr$.

$$\vec M=\frac{2\pi G\varphi}{L}\left(\int_0^R r^3\,\mathrm dr\right)\vec e_z$$

Le moment appliqué pour maintenir la torsion et la constante de torsion vérifient

$$\boxed{\vec M=C\varphi\vec e_z}$$

$$\boxed{C=\frac{\pi GR^4}{2L}}$$

Le couple de rappel exercé par le fil sur le dispositif a le signe opposé.

> [!METHODE]
> Les directions des forces élémentaires tournent avec l'angle polaire, alors que leurs moments sont tous portés par l'axe du cylindre. La symétrie permet d'intégrer sur des anneaux.

**III.B — Indentation par pointe AFM (Atomic Force Microscope)**

En indentation, on commande la position du levier et on mesure sa flexion. La loi de contact relie la force à la profondeur d'enfoncement pour la géométrie pyramidale donnée.

### Q28

> [!INDICATION]
> Reconstituer la déflexion du levier à partir des deux positions verticales, puis isoler la pointe pour le bilan de forces.

#### Solution

L'axe vertical est orienté vers le bas et les positions sont comptées depuis le contact initial. Le piézoélectrique donne $z$. La photodiode détecte le déplacement du spot laser réfléchi, ce qui donne après étalonnage la position de la pointe ou, de façon équivalente, la déflexion $\zeta=z-\delta$. À l'équilibre mécanique de la pointe, la cellule reçoit une force vers le bas de norme

$$\boxed{F=k_{\mathrm{AFM}}(z-\delta)}$$

> [!PIEGE]
> Le déplacement piézoélectrique se répartit entre l'enfoncement et la flexion. Au contact initial les positions verticales sont alignées. Leur différence à partir de cet état mesure la flexion.

### Q29

> [!INDICATION]
> Comparer les forces à une profondeur commune. Isoler le module dans la loi de contact.

> [!INDICATION]
> Utiliser un repère lisible. Convertir le quotient d'une force en nanonewtons par un carré d'indentation en micromètres.

#### Solution

À indentation positive donnée, la courbe 2 demande la force la plus faible. **La cellule 2 est la plus déformable.** D'après la loi d'indentation,

$$E^*=\frac{F(\delta)}{C\delta^2}$$

Sur la figure 10, à la graduation marquée $1\,\mu\mathrm m$, on lit environ $0{,}9\,\mathrm{nN}$ pour la courbe 1 et $0{,}4\,\mathrm{nN}$ pour la courbe 2. Avec $C=0{,}5$,

$$\boxed{E_1^*\simeq1{,}8\,\mathrm{kPa}}$$

$$\boxed{E_2^*\simeq0{,}8\,\mathrm{kPa}}$$

> [!METHODE]
> Le quotient $1\,\mathrm{nN}/\mu\mathrm m^2$ vaut $1\,\mathrm{kPa}$. Avec des données numériques, l'ajustement de $F$ en fonction de $\delta^2$ permet d'utiliser plusieurs points et de réduire l'effet de l'incertitude de lecture.

### Q30

> [!INDICATION]
> Comparer les forces à même indentation à l'aller et au retour. Examiner le signe près de la séparation.

> [!INDICATION]
> Réfléchir à l'effet d'un terme proportionnel à la vitesse lorsque le sens de déplacement s'inverse.

#### Solution

Sur la figure 10, la branche de retrait passe sous celle d'approche. Le déplacement lent du levier permet de négliger l'inertie. Une contribution de type $b\dot\delta$, avec $b>0$, peut augmenter la force requise à l'enfoncement et la diminuer au retrait. La force légèrement négative au retrait près du contact est aussi compatible avec une adhésion de la pointe à la cellule avant décollement.

**L'aire de la boucle mesure le travail net sur le cycle.** Pour un cycle d'indentation donné, la contribution visqueuse $\int_{\text{cycle}} b\dot\delta^2\,\mathrm dt$ est positive et tend vers zéro quand on parcourt ce cycle de plus en plus lentement. Une série de cycles à différentes vitesses permettrait de tester la part de la dissipation due à la viscosité.

> [!METHODE]
> Une force élastique fonction de l'indentation seule donne des branches confondues. Si la pointe adhère à la cellule, une traction au retrait peut contribuer à former une boucle même à faible vitesse. La comparaison de boucles à plusieurs vitesses aide à évaluer la part visqueuse.

**III.C — Oscillations de la pointe AFM et réponse harmonique**

**Rappel de cours.** Une dérivation temporelle correspond au facteur $i\omega$ avec la convention $e^{i\omega t}$. Pour deux sinusoïdes de même fréquence, le quotient de leurs amplitudes complexes donne un rapport d'amplitudes par son module et un déphasage par son argument.

### Q31

> [!INDICATION]
> Écrire l'indentation sous la forme $\delta_0$ plus un écart et développer le carré à l'ordre linéaire.

#### Solution

On développe $CE^*\delta^2$ autour de $\delta_0$ et on garde le terme du premier ordre en $\delta-\delta_0$, petit devant $\delta_0$.

$$\boxed{F(\delta)-F_0\simeq 2CE^*\delta_0(\delta-\delta_0)}$$

> [!METHODE]
> La dérivée de la loi force-indentation au point moyen donne une raideur locale. Le terme quadratique négligé corrige la force moyenne et introduit une oscillation à deux fois la fréquence d'excitation.

### Q32

> [!INDICATION]
> Remplacer $E$ par son expression en fonction de $G$ et factoriser le dénominateur de $E^*$.

#### Solution

En substituant $E=2(1+\nu)G$ dans la définition du module effectif, on obtient

$$E^*=\frac{2G}{1-\nu}$$

L'identification avec la raideur linéarisée de Q31 donne

$$\boxed{G=\frac{1-\nu}{4C\delta_0}\frac{F-F_0}{\delta-\delta_0}}$$

Le quotient représente la pente autour du point de fonctionnement.

> [!METHODE]
> Un rapport de force à une indentation a l'unité d'une raideur. Le facteur de conversion doit donc comporter l'inverse d'une longueur pour donner un module en pascals.

### Q33

> [!INDICATION]
> Identifier la grandeur mécanique représentée par l'amplitude complexe $i\omega\,\delta(\omega)$.

> [!INDICATION]
> Lire l'argument du rapport force-indentation et examiner les réponses à phase nulle et en quadrature.

#### Solution

À pulsation fixée, la dérivation multiplie l'amplitude complexe par $i\omega$. Le retour aux signaux réels fournit

$$F(t)-F_0=\operatorname{Re}(Z)\bigl(\delta(t)-\delta_0\bigr)+\frac{\operatorname{Im}(Z)}{\omega}\dot\delta(t)$$

Le facteur reliant $Z$ à $G$ est réel positif. **$G'$ décrit la réponse élastique en phase avec l'indentation, et $G''$ la réponse dissipative en quadrature**, en phase avec la vitesse pour un milieu passif. L'avance de phase de la force sur l'indentation est $\varphi=\varphi_F-\varphi_\delta$.

$$\boxed{\varphi=\arg G(\omega)}$$

Pour $G'>0$ et $G''\geq0$,

$$\boxed{\tan\varphi=\frac{G''}{G'}}$$

À $\varphi=0$, $F-F_0$ est proportionnel à $\delta-\delta_0$ et la réponse est purement élastique. À $\varphi=\pi/2$, $F-F_0$ est proportionnel à la vitesse d'indentation et la réponse est purement dissipative.

> [!METHODE]
> Une réponse proportionnelle à la vitesse accomplit un travail net sur une oscillation si son coefficient est positif. Une réponse proportionnelle à la position emmagasine puis restitue le travail élastique au cours du cycle.

### Q34

> [!INDICATION]
> Pour une indentation fixée, comparer les deux instants du cycle donnant cette indentation. Comment leurs vitesses se comparent-elles ?

> [!INDICATION]
> Repérer séparément les extrêmes horizontaux et les intersections avec l'axe vertical. S'appuyer sur les deux panneaux de la figure 1 pour comprendre de quoi dépend la forme.

#### Solution

On pose $x=\delta-\delta_0$ et $y=F-F_0$, puis on choisit l'origine des temps de sorte que $x(t)=\delta_1\cos(\omega t)$. En éliminant le temps de la relation de Q33, on obtient une expression pour les deux branches.

$$\boxed{y=\operatorname{Re}(Z)x\ \pm\ \operatorname{Im}(Z)\sqrt{\delta_1^2-x^2}}$$

Le tracé est une ellipse lorsque $\sin\varphi\ne 0$ et se réduit à un segment lorsque $\sin\varphi=0$. La droite des milieux des deux branches a pour pente $\operatorname{Re}(Z)$. Le demi-écart vertical à $x=0$ vaut $\delta_1|\operatorname{Im}(Z)|$. En le divisant par l'amplitude horizontale $\delta_1$, on compare les composantes dissipatives de l'impédance.

Sur la figure 11, de $0{,}1$ à $100\,\mathrm{Hz}$, **le demi-grand axe se redresse et l'écart vertical au centre augmente**, tandis que l'amplitude horizontale diminue. À $y=0$, l'écart horizontal reste voisin de $20\,\mathrm{nm}$.

La pente de la corde reliant les extrêmes horizontaux augmente également. Ces lectures indiquent une hausse de $\operatorname{Re}(Z)$ et de $|\operatorname{Im}(Z)|$. La direction du grand axe dépend du déphasage, du rapport des amplitudes et des échelles du tracé. L'amplitude horizontale $\delta_1$ se lit directement et varie d'une ellipse à l'autre, avec des valeurs inférieures aux $50\,\mathrm{nm}$ annoncés pour l'oscillation de la pointe.

> [!METHODE]
> Avec la force en ordonnée et l'indentation en abscisse, le travail fourni sur un cycle est l'aire orientée donnée par $\oint (F-F_0)\,\mathrm d\delta$. Pour les signaux de Q33, sa valeur est $\pi\delta_1^2\operatorname{Im}(Z)$. Une même réponse dissipative peut ainsi donner des aires différentes si l'amplitude d'indentation varie.

## Partie IV — Modèles visco-élastiques du cytoplasme cellulaire

Le fluage impose un échelon de contrainte et suit l'évolution de la déformation. L'essai harmonique mesure le déphasage de la contrainte par rapport à la déformation et permet de retrouver les échanges d'énergie au cours du cycle.

**IV.A — Cas élémentaires : solide de Hooke et fluide newtonien**

Le ressort et l'amortisseur idéaux relient la contrainte à des grandeurs différentes. Cette distinction détermine leur réponse à un échelon.

### Q35

> [!INDICATION]
> Repérer si la loi du matériau fait intervenir la déformation elle-même ou sa dérivée. Appliquer l'échelon demandé.

#### Solution

La loi de Hooke donne, pour $t>0$,

$$\boxed{\varepsilon(t)=\frac{\sigma_0}{E}}$$

Pour un matériau initialement au repos sans déformation, la déformation saute à cette valeur dès l'application de l'échelon.

> [!METHODE]
> Le saut de déformation est une conséquence de l'élément élastique idéal soumis à un échelon de contrainte. Un essai réel met un temps fini à établir la contrainte.

### Q36

> [!INDICATION]
> Isoler le taux de déformation pour $t>0$, puis intégrer en tenant compte de la condition initiale.

#### Solution

La loi newtonienne fixe le taux de déformation à $\dot\varepsilon=\sigma_0/\eta$. L'intégration avec déformation initiale nulle donne, pour $t>0$,

$$\boxed{\varepsilon(t)=\frac{\sigma_0}{\eta}t}$$

> [!METHODE]
> Une contrainte constante entretient un taux de déformation constant. La déformation s'accumule aussi longtemps que la contrainte agit dans ce modèle.

**IV.B — Cas harmonique et aspects énergétiques**

**Rappel de cours.** En régime périodique, le travail net est l'intégrale de la contrainte réelle par rapport à la déformation réelle sur le cycle. Les amplitudes complexes servent à repérer les composantes en phase et en quadrature. Pour obtenir le travail instantané, on multiplie les signaux réels.

### Q37

> [!INDICATION]
> Écrire les lois du ressort et de l'amortisseur en notation complexe. Former le quotient de la contrainte à la déformation.

> [!INDICATION]
> Lire les deux composantes, le module et l'argument de chaque résultat.

#### Solution

Le solide de Hooke obéit à $\sigma=E\varepsilon$. Dans le fluide newtonien, la dérivation de la déformation harmonique donne $\sigma=i\eta\omega\varepsilon$. Pour $\omega>0$, on en déduit

| Matériau | $G$ | $G'$ | $G''$ | $G_0$ | $\varphi$ |
| --- | --- | --- | --- | --- | --- |
| Solide de Hooke | $E$ | $E$ | $0$ | $E$ | $0$ |
| Fluide newtonien | $i\eta\omega$ | $0$ | $\eta\omega$ | $\eta\omega$ | $\pi/2$ |

> [!PIEGE]
> La viscosité s'exprime en $\mathrm{Pa\,s}$. Le facteur de pulsation donne une composante du module en pascals.

### Q38

> [!INDICATION]
> Revenir au travail d'une force appliquée sur une face d'aire $S$. Relier le déplacement élémentaire et le changement de déformation.

#### Solution

Pour un volume $SL$, le travail fourni est la force $\sigma S$ multipliée par le déplacement conjugué $L\,\mathrm d\varepsilon$. En divisant par le volume,

$$\boxed{\delta w=\sigma\,\mathrm d\varepsilon}$$

Il s'exprime en $\mathrm{J\,m^{-3}}$.

> [!METHODE]
> La contrainte et la déformation sont algébriques. Le travail volumique peut être négatif pendant une décharge. Un pascal est aussi un joule par mètre cube.

### Q39

> [!INDICATION]
> Calculer la différentielle de la déformation réelle. Développer le cosinus de la somme dans l'autre signal.

#### Solution

La déformation vérifie $\mathrm d\varepsilon=-\omega\varepsilon_0\sin(\omega t)\,\mathrm dt$. Le développement du cosinus de la somme dans la contrainte décompose le travail en deux termes.

$$\delta w=\delta w_1+\delta w_2$$

$$\boxed{\delta w_1=-\omega\sigma_0\varepsilon_0\cos\varphi\cos(\omega t)\sin(\omega t)\,\mathrm dt}$$

$$\boxed{\delta w_2=\omega\sigma_0\varepsilon_0\sin\varphi\sin^2(\omega t)\,\mathrm dt}$$

> [!METHODE]
> Les deux contributions proviennent des composantes de la contrainte en phase avec la déformation et avec sa dérivée. Les séparer prépare les intégrations de Q40 et Q41.

### Q40

> [!INDICATION]
> Examiner la moyenne de chaque produit trigonométrique obtenu en Q39 sur un tour complet.

#### Solution

Sur une période, la moyenne de $\cos(\omega t)\sin(\omega t)$ est nulle et celle de $\sin^2(\omega t)$ vaut $1/2$. Comme $T=2\pi/\omega$,

$$\boxed{w_T=\pi\sigma_0\varepsilon_0\sin\varphi}$$

Le solide de Hooke donne $w_T=0$. Le fluide newtonien donne

$$\boxed{w_{T,\mathrm{Newton}}=\pi\eta\omega\varepsilon_0^2}$$

En régime périodique, la contribution élastique est intégralement restituée sur le cycle. **Le travail net mesure l'énergie volumique dissipée par cycle.**

$$w_T=\pi G''\varepsilon_0^2$$

> [!METHODE]
> L'énergie fournie à la composante élastique pendant une partie du cycle est récupérée pendant une autre. La composante en phase avec le taux de déformation donne une puissance dissipée positive en moyenne pour un matériau passif.

### Q41

> [!INDICATION]
> Suivre la déformation de $t=0$ à $T/4$. Repérer le changement de variable qui simplifie l'intégration de la composante en phase.

#### Solution

Sur $[0,T/4]$, l'intégrale de $\cos(\omega t)\sin(\omega t)$ vaut $1/(2\omega)$. Ainsi,

$$\boxed{w_{1,T/4}=-\frac12\sigma_0\varepsilon_0\cos\varphi}$$

Pour le solide de Hooke, $w_{1,T/4}=-E\varepsilon_0^2/2$. Pour le fluide newtonien, $w_{1,T/4}=0$. Sur ce premier quart de période, la déformation décroît de $\varepsilon_0$ à zéro. La composante en phase de la contrainte, $G'\varepsilon$, se comporte à cette fréquence comme un ressort. L'opposé de son travail de décharge vaut l'énergie volumique maximale stockée par ce ressort équivalent, $G'\varepsilon_0^2/2$.

$$\boxed{U_{\max}=-w_{1,T/4}}$$

> [!PIEGE]
> L'intégrale porte seulement sur $\delta w_1$. La composante élastique restitue de l'énergie si $G'>0$. Le travail total sur ce quart de période comprend aussi la contribution dissipative $\delta w_2$ et peut être positif.

### Q42

> [!INDICATION]
> Former le quotient entre la perte sur un cycle et l'énergie stockée au début de la décharge. Comparer leurs facteurs trigonométriques.

#### Solution

En prenant le rapport des expressions précédentes pour une réponse avec stockage élastique,

$$\boxed{\tan\varphi=-\frac{w_T}{2\pi w_{1,T/4}}}$$

Le facteur de perte compare l'énergie dissipée par cycle à $2\pi$ fois l'énergie maximale stockée par le ressort équivalent à cette fréquence.

$$\tan\varphi=\frac{w_T}{2\pi U_{\max}}$$

On retrouve $\tan\varphi=G''/G'$ lorsque $G'>0$. Ce rapport est nul pour le solide de Hooke. Dans la limite du fluide newtonien, le stockage s'annule et $\varphi$ tend vers $\pi/2$.

> [!METHODE]
> La perte est accumulée sur un cycle complet de $2\pi$ radians. Dans la convention du facteur de perte, on divise cette perte par $2\pi$ fois l'énergie élastique maximale.

**IV.C — Modèles de Kelvin-Voigt d’un fluide visco-élastique**

Dans un montage en parallèle, les branches ont un déplacement commun et leurs forces s'additionnent. La réponse du matériau se déduit donc des lois des deux éléments soumis à la même déformation.

### Q43

> [!INDICATION]
> Dessiner les branches entre un support fixe et une extrémité mobile. Comparer les allongements et faire le bilan des forces à l'extrémité.

#### Solution

Les deux branches sont montées en parallèle entre les mêmes extrémités, d'où une déformation commune. Leurs contributions à la force totale s'additionnent.

$$\varepsilon_{\mathrm{KV}}=\varepsilon_{\mathrm{el}}$$

$$\varepsilon_{\mathrm{KV}}=\varepsilon_{\mathrm{visc}}$$

$$\boxed{\sigma_{\mathrm{KV}}=\sigma_{\mathrm{el}}+\sigma_{\mathrm{visc}}}$$

> [!PIEGE]
> Les éléments en parallèle subissent la même déformation et se partagent la contrainte totale dans ce modèle.

### Q44

> [!INDICATION]
> Remplacer les deux contraintes par leurs lois constitutives. Mettre l'équation à l'échelle du coefficient élastique.

#### Solution

On remplace les contraintes des branches par les lois de Hooke et de Newton dans la relation de Q43.

$$\boxed{\eta\dot\varepsilon_{\mathrm{KV}}+E\varepsilon_{\mathrm{KV}}=\sigma_{\mathrm{KV}}}$$

En divisant par $E$, on obtient

$$\tau\dot\varepsilon_{\mathrm{KV}}+\varepsilon_{\mathrm{KV}}=\frac{\sigma_{\mathrm{KV}}}{E}$$

$$\boxed{\tau=\frac{\eta}{E}}$$

Ce temps gouverne le retard de la déformation dans l'expérience de fluage.

> [!METHODE]
> Le rapport $\eta/E$ a l'unité d'une durée. En fluage, il mesure le retard avec lequel la déformation se rapproche de son plateau.

### Q45

> [!INDICATION]
> Déterminer la déformation d'équilibre dans l'équation différentielle puis appliquer la condition initiale à la solution générale.

> [!INDICATION]
> Calculer la pente initiale à partir de l'équation et repérer la limite de la déformation pour préparer le tracé.

#### Solution

Pour $t>0$, la solution particulière est $\sigma_0/E$ et l'écart à cette valeur décroît exponentiellement. Avec $\varepsilon_{\mathrm{KV}}(0)=0$,

$$\boxed{\varepsilon_{\mathrm{KV}}(t)=\frac{\sigma_0}{E}\left(1-e^{-t/\tau}\right)}$$

Pour $\sigma_0>0$, la contrainte saute à $\sigma_0$. La déformation croît continûment avec pente initiale $\sigma_0/\eta$ et tend vers $\sigma_0/E$.

```text
  σKV ↑          ┌────────── σ₀        εKV ↑  · · · · · · · σ₀/E
      │          │                         │           ╭──────
      │          │                         │       ╭───╯
      │          │                         │    ╭──╯
      │──────────┼──────────→ t            │────╯─────────────→ t
                 0                              0
```

> [!METHODE]
> La contrainte imposée saute. La déformation part continûment de zéro, donc toute la contrainte est alors portée par l'amortisseur. Quand la vitesse de déformation s'annule, la contrainte est portée par le ressort.

### Q46

> [!INDICATION]
> Traduire la dérivée dans la convention complexe de l'énoncé. Identifier le facteur qui transforme l'amplitude de déformation en amplitude de contrainte.

#### Solution

On remplace la dérivée par la multiplication par $i\omega$ dans la loi différentielle.

$$\sigma_{\mathrm{KV}}(\omega)=E(1+i\omega\tau)\varepsilon_{\mathrm{KV}}(\omega)$$

Le quotient des grandeurs complexes et ses composantes donnent

$$\boxed{G_{\mathrm{KV}}(\omega)=E(1+i\omega\tau)}$$

$$\boxed{G'_{\mathrm{KV}}(\omega)=E}$$

$$\boxed{G''_{\mathrm{KV}}(\omega)=E\omega\tau}$$

$$\boxed{\varphi_{\mathrm{KV}}(\omega)=\arctan(\omega\tau)}$$

> [!METHODE]
> Chaque branche contribue à une composante du module. Le déphasage s'obtient à partir de l'argument de la somme complexe, car les contraintes des deux branches oscillent avec des phases différentes.

### Q47

> [!INDICATION]
> Comparer le terme proportionnel à la pulsation et le terme constant. Repérer l'intersection puis examiner chaque côté de cette pulsation.

#### Solution

En axes linéaires, $G'_{\mathrm{KV}}$ est l'horizontale d'ordonnée $E$, tandis que $G''_{\mathrm{KV}}$ est une droite de pente $\eta$ issue de l'origine. Les deux tracés se coupent à

$$\boxed{\omega_c=\frac{1}{\tau}}$$

```text
module ↑                          ╱ G″KV
       │                      ╱
     E │─────────────────●────────── G′KV
       │            ╱    ┆
       │        ╱        ┆
       │    ╱            ┆
       O─────────────────┴────────→ ω
                         ωc
```

À $\omega_c$, les deux composantes ont la même amplitude et $\varphi_{\mathrm{KV}}=\pi/4$. Aux basses fréquences, qui sondent les temps longs, la contrainte est essentiellement élastique et $\varphi_{\mathrm{KV}}\to0$. Aux hautes fréquences, qui sondent les temps courts, la contrainte est dominée par la viscosité et $\varphi_{\mathrm{KV}}\to\pi/2$, comme pour un fluide newtonien.

> [!METHODE]
> La fréquence $f$ et la pulsation $\omega$ sont liées par $\omega=2\pi f$. À faible fréquence pour une amplitude de déformation donnée, le taux de déformation est faible et la contribution de l'amortisseur pèse peu devant celle du ressort.

### Q48

> [!INDICATION]
> Identifier sur chaque boucle des mesures indépendantes de son inclinaison visuelle. Réutiliser Q34 pour les relier aux composantes du module.

> [!INDICATION]
> Utiliser aussi les intersections avec l'axe horizontal et l'amplitude de l'indentation pour estimer le déphasage. Comparer sa variation à la prédiction de Q46.

#### Solution

Le modèle à paramètres constants impose une pente en phase indépendante de la fréquence, à géométrie et indentation moyenne fixées. La figure 11 montre une augmentation de la pente de la corde joignant les deux extrêmes d'indentation. C'est cette corde qui donne $\operatorname{Re}(Z)$, indépendamment de la rotation du grand axe. Le demi-écart vertical au centre, rapporté à $\delta_1$, augmente également. Il traduit une réponse dissipative plus forte à géométrie et indentation moyenne comparables.

On peut aussi tester le déphasage sans connaître le facteur géométrique ni supposer $\delta_0$ identique d'un tracé à l'autre.

À une intersection avec $y=0$, on a $\omega t+\varphi=\pi/2$ modulo $\pi$, après choix de la phase de $x$. Comme $x=\delta_1\cos(\omega t)$, la valeur absolue $a$ de cette abscisse vérifie

$$|\sin\varphi|=\frac{a}{\delta_1}$$

La valeur absolue de la tangente s'en déduit.

$$|\tan\varphi|=\frac{a}{\sqrt{\delta_1^2-a^2}}$$

Sur la figure 11, $a$ est de l'ordre de $10\,\mathrm{nm}$ aux deux fréquences extrêmes. L'amplitude $\delta_1$ passe d'environ $30\,\mathrm{nm}$ à environ $14\,\mathrm{nm}$.

La valeur absolue de la tangente est donc d'environ $0{,}35$ à $0{,}1\,\mathrm{Hz}$ et de l'ordre de $1$ à $100\,\mathrm{Hz}$. La loi $\tan\varphi_{\mathrm{KV}}=\omega\tau$ imposerait un facteur mille, alors que la lecture graphique donne un facteur de l'ordre de trois.

**Le modèle de Kelvin-Voigt rend compte de la coexistence de l'élasticité et de la dissipation. Sa dépendance en fréquence avec des paramètres constants est incompatible avec ces mesures.**

> [!METHODE]
> La comparaison des tangentes du déphasage est indépendante du facteur réel qui relie $Z$ à $G$. Le rapport des pulsations est égal au rapport des fréquences, ce qui permet de confronter directement les extrêmes de la figure.

## Bilan

**En écoulement lent**, comparer les termes de Navier–Stokes avec une longueur et une durée adaptées. Le Reynolds teste la convection. La diffusion de quantité de mouvement fixe la durée du transitoire visqueux.

**En suivi de particule**, comparer les déplacements quadratiques moyens au même retard. Leur croissance linéaire donne une diffusivité si l'on tient compte du nombre de dimensions observées. Chercher ensuite une évolution vers une pente logarithmique de deux, révélatrice d'une dérive, ou vers un plateau, compatible avec un confinement.

**En indentation**, déterminer la géométrie du contact et la déflexion du levier. En oscillations, exploiter les coordonnées de la boucle pour séparer les contributions en phase et en quadrature. La loi de Kelvin-Voigt fournit un test quantitatif avec l'évolution du déphasage quand on change la fréquence.

Les prérequis à reprendre sont le calcul de variance d'une somme de pas, l'interprétation physique de la dérivée complexe et le lien entre le signe du travail et la restitution d'énergie.
