# X-ENS PC — Physique B 2018 · Corrigé guidé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | GPT-6.2 Sol | ultra · standard | non renseignée | — |

## Présentation du sujet

Cette épreuve de quatre heures, sans calculatrice, étudie le mouvement de lignes de tourbillon dans un fluide parfait incompressible. Le fil conducteur consiste à calculer une vitesse, puis à l'interpréter comme une vitesse de déplacement de la ligne. L'analogie magnétostatique permet de transposer le théorème d'Ampère, les arguments de symétrie et le champ dipolaire.

- **Q1 à Q5**. Établir l'analogie et calculer le champ d'une ligne infinie à partir de sa circulation.
- **Q6 à Q10**. Étudier le tube de Rankine, deux lignes rectilignes et le mouvement le long d'une paroi par la méthode des images.
- **Q11 à Q20**. Déterminer la vitesse propre d'un anneau, exploiter une trajectoire expérimentale et étudier l'interaction dipolaire entre deux anneaux.
- **Q21 à Q25**. Linéariser l'auto-induction d'une ligne et déterminer la dispersion et la polarisation des ondes de Kelvin.
- **Q26 à Q35**. Modéliser deux tourbillons de sillage et caractériser les longueurs d'onde instables, le taux de croissance et la polarisation.

Les questions de champ et de symétrie préparent plusieurs calculs ultérieurs. Au brouillon, dessiner les déplacements transverses avant de fixer les signes, puis garder du temps pour les deux études modales. En Q13 et Q14, les différences entre positions successives permettent une estimation à un ou deux chiffres significatifs, adaptée à la lecture du graphique.

## Dynamique de lignes de tourbillon dans les fluides parfaits

**Rappel de cours.** Le théorème de Stokes relie la circulation d'un champ sur une courbe fermée au flux de son rotationnel à travers une surface qui la borde. Pour simplifier la circulation, on exploite d'abord les symétries pour trouver la direction du champ, puis on choisit un contour où sa composante tangentielle est constante. Dans ce problème, la construction porte sur le champ induit par les seules lignes de vorticité.

### Q1

> [!INDICATION]
> Retrouver la loi locale qui relie le rotationnel du champ magnétique au courant, puis prendre la limite où les champs sont indépendants du temps.

#### Solution

Dans la limite magnétostatique, l'équation de Maxwell-Ampère est

$$
\boxed{\operatorname{rot}\mathbf B=\mu_0\mathbf j}
$$

L'équation (1) donne la correspondance $\mathbf u\leftrightarrow\mathbf B$ et $\boldsymbol\omega\leftrightarrow\mu_0\mathbf j$.

### Q2

> [!INDICATION]
> Chercher l'équation qui porte sur le flux magnétique à travers une surface fermée. Pour sa transposition, partir d'un bilan de masse sur un élément de fluide suivi dans son mouvement.

#### Solution

L'autre équation locale pour le champ magnétique est $\operatorname{div}\mathbf B=0$. Dans le fluide, elle devient

$$
\boxed{\operatorname{div}\mathbf u=0}
$$

La conservation de la masse s'écrit $\mathrm D\rho/\mathrm Dt+\rho\operatorname{div}\mathbf u=0$. L'incompressibilité impose $\mathrm D\rho/\mathrm Dt=0$, ce qui donne l'équation annoncée.

> [!METHODE]
> Le symbole $\mathrm D/\mathrm Dt$ désigne la dérivée le long d'une trajectoire $\mathbf x(t)$. Avec $\dot{\mathbf x}=\mathbf u$, la règle de dérivation composée donne $\mathrm D/\mathrm Dt=\partial_t+\mathbf u\cdot\nabla$ sur un champ scalaire.

### Q3

> [!INDICATION]
> Orienter la surface d'appui et le contour l'un par rapport à l'autre. Quel théorème permet de passer de l'équation locale à une intégrale sur ce contour ?

#### Solution

Soit $\mathcal C$ un contour fermé orienté et $S$ une surface qui s'appuie sur lui. La normale à $S$ est orientée par la règle de la main droite. En magnétostatique,

$$
\oint_{\mathcal C}\mathbf B\cdot\mathrm d\boldsymbol\ell=\mu_0 I_{\text{enlacé}}
$$

où $I_{\text{enlacé}}$ est la somme algébrique des intensités traversant $S$. Par analogie, ou par application du théorème de Stokes à l'équation (1),

$$
\boxed{\oint_{\mathcal C}\mathbf u\cdot\mathrm d\boldsymbol\ell=\iint_S\boldsymbol\omega\cdot\mathrm d\mathbf S}
$$

Dans le modèle des filaments, ce flux est la somme algébrique des circulations des lignes qui traversent $S$, chaque traversée étant comptée avec son signe.

> [!METHODE]
> Changer l'orientation du contour inverse aussi la normale à la surface. La circulation et le flux changent donc tous deux de signe. Cette vérification évite de compter une traversée en valeur absolue.

### Q4

> [!INDICATION]
> Raisonner sur le problème de courants équivalents. Réfléchir séparément la position d'un élément de courant et sa flèche.

> [!INDICATION]
> Examiner comment se transforme un produit vectoriel sous une réflexion. Au point d'observation situé dans le plan, chercher la composante du champ qui peut rester inchangée.

#### Solution

On définit les symétries à partir des flèches de la distribution de vorticité, traitées comme celles des courants équivalents. Pour une réflexion $S$, une distribution symétrique vérifie $\boldsymbol\omega(S\mathbf x)=S\boldsymbol\omega(\mathbf x)$. Une distribution antisymétrique vérifie $\boldsymbol\omega(S\mathbf x)=-S\boldsymbol\omega(\mathbf x)$.

Comme le champ magnétique de cette distribution de courants, le champ induit change de loi de transformation sous la réflexion. Pour une distribution symétrique, $\mathbf u(S\mathbf x)=-S\mathbf u(\mathbf x)$, et pour une distribution antisymétrique, $\mathbf u(S\mathbf x)=S\mathbf u(\mathbf x)$. En un point du plan, $S\mathbf x=\mathbf x$. La vitesse est donc **normale à un plan de symétrie et tangente à un plan d'antisymétrie**, dans la convention précisée.

> [!PIEGE]
> La convention de symétrie de la source est celle des flèches de courant. La vorticité, définie comme un rotationnel, est physiquement un vecteur axial. Une réflexion agit sur un vecteur axial par l'opposé de la matrice qui agit sur un vecteur polaire. Préciser la convention permet de transposer les règles de magnétostatique sans inverser les rôles.

### Q5

> [!INDICATION]
> Pour un point hors de l'axe, choisir le plan passant par ce point et par le filament. Recenser ensuite les transformations qui laissent le filament entier invariant.

> [!INDICATION]
> Choisir un contour fermé où la composante de vitesse utile garde une valeur constante. En fixer l'orientation avant de calculer la circulation.

#### Solution

La ligne infinie est invariante par translation selon $z$ et par rotation autour de $(Oz)$. En tout point hors de l'axe, le plan méridien passant par ce point est un plan de symétrie de la distribution. La vitesse est selon $\mathbf e_\theta$ et sa composante azimutale ne dépend que de $r$.

Sur un cercle de rayon $r$ orienté positivement, le théorème de circulation donne $2\pi r u_\theta(r)=\Gamma$. Il vient, pour $r>0$,

$$
\boxed{\mathbf u(r)=\frac{\Gamma}{2\pi r}\,\mathbf e_\theta}
$$

Le modèle de ligne idéale est singulier sur l'axe.

> [!METHODE]
> Sur le cercle d'Ampère, la vitesse est partout colinéaire à l'élément de longueur tangent. Les flèches tournent avec le point, mais la composante azimutale est constante le long du cercle. C'est cette composante que l'on sort de l'intégrale.

## 1. Mouvement de lignes de vorticité

Le tube de Rankine fournit une régularisation à cœur fini. La paire rectiligne illustre ensuite la différence entre le champ autour d'une ligne et la vitesse à laquelle une autre ligne l'entraîne. **Rappel de cours.** Une paroi rigide fixe impose l'imperméabilité, et l'on peut satisfaire cette condition par superposition, car les équations de divergence et de rotationnel sont linéaires dans le champ de vitesse.

### Q6

> [!INDICATION]
> Reprendre le contour de Q5. Calculer la surface du cœur effectivement contenue dans le disque délimité par le contour.

> [!INDICATION]
> Traiter séparément un contour intérieur au cœur et un contour qui l'entoure entièrement. Vérifier le raccord sur le bord du cœur.

#### Solution

Les symétries sont celles de Q5. Pour un disque de rayon $r$ normal à $\mathbf e_z$, le flux de vorticité est $\Omega\pi\min(r,a)^2$. En divisant par la longueur du contour, on obtient, pour $0<r\leq a$,

$$
\boxed{\mathbf u=\frac{\Omega r}{2}\,\mathbf e_\theta}
$$

Pour $r>a$, on obtient

$$
\boxed{\mathbf u=\frac{\Omega a^2}{2r}\,\mathbf e_\theta}
$$

Sur l'axe, $\mathbf u=\mathbf 0$ par continuité. Les deux expressions se raccordent en $r=a$.

> [!METHODE]
> Le cœur se comporte comme une rotation solide de vitesse angulaire $\Omega/2$. À l'extérieur, la décroissance en $1/r$ correspond à la circulation totale du cœur, $\pi a^2\Omega$, identique sur tous les contours circulaires extérieurs.

### Q7

> [!INDICATION]
> Suivre une particule entraînée par la vitesse trouvée. Quelles coordonnées changent et lesquelles déterminent le champ de vorticité ?

#### Solution

Les particules suivent des cercles de rayon $r$ et de cote $z$ constants, ou restent sur l'axe. La valeur de $\boldsymbol\omega$ et sa direction $\mathbf e_z$ sont indépendantes de l'angle azimutal, et aucune particule ne traverse la frontière $r=a$. L'advection laisse donc le champ de vorticité invariant. **Le tube reste fixe et stationnaire**, avec une rotation des particules fluides autour de son axe.

> [!PIEGE]
> Une distribution stationnaire peut décrire des particules en mouvement. Ici le transport ne modifie ni le rayon d'une particule ni la vorticité associée à ce rayon. Dans la limite filamentaire de circulation non nulle, il faut faire tendre le rayon du cœur vers zéro en conservant la circulation du tube.

### Q8

> [!INDICATION]
> Orienter les deux lignes d'après la même direction de référence et utiliser des circulations algébriques.

> [!INDICATION]
> Pour chaque calcul, tracer le vecteur transverse allant de la ligne source à la ligne où on évalue le champ. Vérifier ensuite l'évolution de la distance relative.

#### Solution

Pour une ligne orientée selon $+\mathbf e_x$ de circulation algébrique $\Gamma_i$, si $\boldsymbol\rho_{i\to j}$ est le vecteur transverse allant de la ligne $i$ à la ligne $j$, Q5 donne

$$
\mathbf u_{i\to j}=\frac{\Gamma_i\,\mathbf e_x\times\boldsymbol\rho_{i\to j}}{2\pi\lVert\boldsymbol\rho_{i\to j}\rVert^2}
$$

De 1 vers 2, $\boldsymbol\rho_{1\to2}=-\ell\mathbf e_y$ et $\Gamma_1=\Gamma_0$. De 2 vers 1, $\boldsymbol\rho_{2\to1}=+\ell\mathbf e_y$ et $\Gamma_2=-\Gamma_0$. Comme $\mathbf e_x\times\mathbf e_y=\mathbf e_z$, on obtient

$$
\boxed{\mathbf u_{1\to2}=-\frac{\Gamma_0}{2\pi\ell}\,\mathbf e_z}
$$

$$
\boxed{\mathbf u_{2\to1}=\mathbf u_{1\to2}}
$$

Les vitesses propres des deux lignes droites sont nulles. Les vitesses induites sont uniformes le long des lignes et identiques, ce qui préserve leur parallélisme et leur écartement. Chaque ligne se translate donc à vitesse constante dans la direction $-\mathbf e_z$.

> [!METHODE]
> Quand on échange le rôle des deux lignes, le vecteur transverse utilisé dans le produit vectoriel change de signe. La circulation algébrique de la source change aussi de signe. C'est le produit de ces deux changements qui explique la translation de la paire.

### Q9

> [!INDICATION]
> Projeter la vitesse sur la normale à une paroi immobile et demander si une particule peut la traverser.

#### Solution

La paroi fixe est imperméable. La composante normale de la vitesse y est nulle, ce qui donne

$$
\boxed{u_y(x,0,z,t)=0}
$$

Le modèle de fluide parfait autorise le glissement tangentiel sur la paroi.

### Q10

> [!INDICATION]
> Choisir la parité des flèches sources qui force la composante normale de la vitesse à s'annuler sur le mur.

> [!INDICATION]
> Après avoir placé l'image, appliquer le résultat de la paire rectiligne en regardant quelle est la distance entre source et image.

#### Solution

La ligne réelle est en $y=d$ sur la figure 3. La réflexion dans le plan $y=0$ conserve la direction $\mathbf e_x$. En plaçant l'image en $y=-d$ et en lui donnant la circulation algébrique

$$
\boxed{\Gamma_f=-\Gamma_0}
$$

selon $+\mathbf e_x$, on obtient une distribution antisymétrique au sens de Q4. La vitesse est tangente au plan de la paroi et vérifie Q9. La ligne réelle est entraînée par l'image distante de $2d$. D'après Q8,

$$
\boxed{\mathbf u_{\mathrm{ligne}}=-\frac{\Gamma_0}{4\pi d}\,\mathbf e_z}
$$

La distance à la paroi reste égale à $d$. Le mouvement est une translation rectiligne uniforme parallèle à la paroi, vers les $z$ décroissants.

> [!PIEGE]
> La vitesse du filament réel se calcule avec la distance à l'image $2d$. Dans ce modèle, sa propre contribution à son déplacement est nulle puisqu'il reste rectiligne. Pour une ligne réelle placée de l'autre côté de la paroi, le déplacement transverse de l'image vers la ligne réelle s'inverse et le sens du mouvement aussi.

## 2. Anneau de vorticité

Deux échelles interviennent dans cette partie. Au voisinage du fond, la distance à la paroi fixe la force de l'interaction avec l'image. Loin d'un anneau, le premier terme du champ est dipolaire. **Rappel de cours.** Le moment magnétique d'une spire est l'intensité multipliée par le vecteur surface, orienté par la règle de la main droite. Le champ dipolaire décroît comme l'inverse du cube de la distance.

### Q11

> [!INDICATION]
> Appliquer la règle de Q4 au plan de l'anneau. Quelle transformation relie ensuite deux points quelconques de la ligne tout en conservant l'anneau orienté ?

#### Solution

Le plan de l'anneau est un plan de symétrie de la distribution de flèches tangentes à l'anneau. D'après Q4, la vitesse qu'il induit dans ce plan est axiale. Par invariance sous les rotations autour de $(Ox)$, sa composante selon $\mathbf e_x$ a la même valeur en tout point de l'anneau. Dans le modèle de vitesse propre de l'énoncé, on a donc

$$
\boxed{\mathbf u=V\mathbf e_x}
$$

La ligne se translate sans se déformer. Sa géométrie et sa circulation étant conservées dans le fluide infini, la translation est uniforme.

> [!METHODE]
> Pour la vitesse propre effective postulée par l'énoncé, les symétries fixent la direction et l'égalité des vitesses autour de l'anneau. La valeur de la vitesse demande un modèle complémentaire. En pratique, un cœur mince permet de régulariser la singularité du filament idéal.

### Q12

> [!INDICATION]
> Introduire une dimension de longueur et une dimension de temps. La circulation se mesure comme le produit d'une vitesse par une longueur.

#### Solution

Le membre de droite de (3) a pour dimension $L^{\alpha+2\beta}T^{-\beta}$. On identifie avec $LT^{-1}$, d'où $\beta=1$ et $\alpha=-1$. La vitesse algébrique selon l'axe est

$$
\boxed{V=\frac{C\Gamma}{R}}
$$

> [!METHODE]
> Les dimensions s'identifient séparément. La puissance du temps donne $-\beta=-1$, avant même d'examiner la longueur. Une fois $\beta$ connue, $\alpha+2\beta=1$ détermine la puissance du rayon.

### Q13

> [!INDICATION]
> Un petit élément de l'anneau et son image se traitent comme deux lignes droites. Identifier la distance au fond et la composante de vitesse correspondant au changement de rayon.

> [!INDICATION]
> Sur les trois derniers symboles, relever le déplacement radial entre les extrémités et compter les intervalles temporels. Utiliser une hauteur représentative de la portion considérée.

#### Solution

Près du fond, une portion de l'anneau et son image sont localement deux lignes rectilignes opposées à distance $2Z$. L'anneau descendant est orienté selon $-\mathbf e_\theta$ et son image selon $+\mathbf e_\theta$. Le déplacement de l'image vers l'anneau est selon $+\mathbf e_z$, ce qui donne une vitesse selon $+\mathbf e_r$. On estime ainsi la circulation absolue par

$$
|\Gamma|\simeq4\pi\overline Z\,\frac{R_{\mathrm{dernier}}-R_{\mathrm{antépénultième}}}{2\Delta t}
$$

Les trois derniers points de la figure 5 du PDF donnent $\overline Z\simeq0{,}30\,\mathrm{cm}$ et des rayons d'environ $0{,}75$, $0{,}92$ et $1{,}07\,\mathrm{cm}$. En utilisant $\Delta t=0{,}21\,\mathrm s$, on trouve une vitesse radiale d'environ $0{,}75\,\mathrm{cm\,s^{-1}}$, d'où

$$
\boxed{|\Gamma|\simeq2{,}8\times10^{-4}\,\mathrm{m^2\,s^{-1}}}
$$

> [!PIEGE]
> La pente sur le graphique de la figure 5 est $\mathrm dZ/\mathrm dR$. Pour obtenir $\mathrm dR/\mathrm dt$, il faut compter les intervalles de temps entre les symboles. Sur trois points, il y a deux intervalles. En unités du graphe, la circulation estimée est de l'ordre de $3\,\mathrm{cm^2\,s^{-1}}$.

### Q14

> [!INDICATION]
> Dans la portion initiale, identifier la coordonnée qui change sensiblement. En déduire la norme de la vitesse par une différence entre des points dont on connaît l'écart de temps.

> [!INDICATION]
> Avec la relation de Q12, utiliser la circulation estimée au voisinage du fond et le rayon lu dans la phase initiale.

#### Solution

Au début de la trajectoire, le rayon est presque constant et l'anneau descend à la vitesse propre donnée par Q12. L'estimation du coefficient est

$$
C\simeq\frac{\overline R\,|\Delta Z|}{|\Gamma|\,\Delta t_{\mathrm{mesure}}}
$$

Sur les quatre premiers points de la figure 5, on lit $\overline R\simeq0{,}58\,\mathrm{cm}$ et une baisse de hauteur d'environ $0{,}8\,\mathrm{cm}$ en $0{,}63\,\mathrm s$. Cela donne une vitesse axiale de norme voisine de $1{,}3\,\mathrm{cm\,s^{-1}}$. Avec la circulation de Q13,

$$
\boxed{C\simeq0{,}26}
$$

> [!METHODE]
> On peut travailler entièrement en centimètres et en secondes pour déterminer ce coefficient sans dimension, en reprenant la circulation dans les mêmes unités. Utiliser une autre fenêtre de quelques points sur la partie quasi verticale permet d'apprécier la sensibilité de l'estimation à la lecture des symboles.

### Q15

> [!INDICATION]
> Identifier la surface orientée de la spire équivalente et se rappeler que la circulation remplace le produit de la perméabilité par l'intensité.

> [!INDICATION]
> Pour construire le croquis, repérer le sens du champ sur l'axe et dans le plan équatorial, puis raccorder les directions en coupe méridienne.

#### Solution

Le moment magnétique d'une spire de courant est le produit de $I$ par sa surface orientée. Dans (4), le facteur qui serait $\mu_0$ en magnétostatique est incorporé au moment. En remplaçant $\mu_0 I$ par $\Gamma$, il vient

$$
\boxed{\mathbf m=\Gamma\pi R^2\,\mathbf e_x}
$$

Pour $\Gamma>0$, le champ axial est orienté vers $+\mathbf e_x$ de part et d'autre du centre $O$. En coupe méridienne, les branches extérieures reviennent du côté $x>0$ vers le côté $x<0$. Le croquis représente le champ dipolaire à grande distance.

```text
                ╭────────←────────╮
                 ╲                ╱
                  ↘              ↗
   ────────────→──────── O ────────────→──── x
                  ↗              ↘
                 ╱                ╲
                ╰────────←────────╯
```

> [!METHODE]
> En coupe méridienne, une ligne de champ vérifie $\mathrm dr/(r\,\mathrm d\theta)=u_r/u_\theta$. Ici ce rapport vaut $2\cot\theta$, ce qui donne les courbes $r=r_\ast\sin^2\theta$, avec $r_\ast$ constant. Cette construction décrit la géométrie des branches dans la zone lointaine où le champ est dipolaire.

### Q16

> [!INDICATION]
> Évaluer la formule dipolaire sur chacun des deux demi-axes. Vérifier la direction du vecteur radial et le signe du cosinus avant de les multiplier.

#### Solution

Sur le demi-axe positif, $\cos\theta=1$ et $\mathbf e_r=\mathbf e_x$. Sur le demi-axe négatif, $\cos\theta=-1$ et $\mathbf e_r=-\mathbf e_x$. Le terme polaire en $\mathbf e_\theta$ est nul sur les deux demi-axes. En reportant le moment de Q15 dans (4), la vitesse dipolaire à distance $L\gg R$ est

$$
\boxed{\mathbf u\simeq\frac{\Gamma R^2}{2L^3}\,\mathbf e_x}
$$

> [!PIEGE]
> Le vecteur unitaire radial est défini à partir du centre de l'anneau. Sur le demi-axe négatif, le signe de ce vecteur et le signe du cosinus se compensent. La vitesse dipolaire axiale garde donc son sens lorsqu'on change de côté.

### Q17

> [!INDICATION]
> Prendre successivement pour origine le centre de chaque anneau. Repérer le demi-axe sur lequel se trouve l'anneau qui reçoit le champ.

#### Solution

L'anneau 2 se trouve du côté positif de l'axe de l'anneau 1. L'anneau 1 se trouve du côté négatif de celui de l'anneau 2. Q16 donne, dans l'approximation où les champs induits sont uniformes sur les anneaux receveurs,

$$
\boxed{\mathbf u_{1\to2}\simeq\frac{\Gamma_1R_1^2}{2\xi^3}\,\mathbf e_x}
$$

$$
\boxed{\mathbf u_{2\to1}\simeq\frac{\Gamma_2R_2^2}{2\xi^3}\,\mathbf e_x}
$$

### Q18

> [!INDICATION]
> Pour chaque anneau, ajouter sa vitesse de translation isolée au champ créé en sa position par l'autre. Choisir ensuite une combinaison des deux équations qui élimine la translation commune.

#### Solution

Les contributions axiales uniformes conservent les rayons dans ce modèle. En ajoutant la vitesse propre de chaque anneau à la vitesse due à l'autre, on obtient

$$
\dot x_1=\frac{C\Gamma_1}{R_1}+\frac{\Gamma_2R_2^2}{2\xi^3}
$$

$$
\dot x_2=\frac{C\Gamma_2}{R_2}+\frac{\Gamma_1R_1^2}{2\xi^3}
$$

En soustrayant la première équation de la seconde,

$$
\boxed{\dot\xi=C\left(\frac{\Gamma_2}{R_2}-\frac{\Gamma_1}{R_1}\right)+\frac{\Gamma_1R_1^2-\Gamma_2R_2^2}{2\xi^3}}
$$

> [!METHODE]
> Soustraire les deux vitesses retire ce qui est commun au déplacement des centres. Puisque le système est invariant par translation globale sur l'axe, l'équation pour l'écart se ferme. En connaissant cet écart, on peut ensuite réintégrer l'une des équations de position.

### Q19

> [!INDICATION]
> Substituer les deux rapports donnés en (5) séparément dans les termes propre et mutuel.

> [!INDICATION]
> Voir la vitesse relative comme une fonction de l'écart. Étudier le nombre de ses zéros et le signe de part et d'autre d'un zéro.

#### Solution

Avec les relations (5), l'équation se réduit à

$$
\dot\xi=\frac{C\Gamma_1\varepsilon}{R_1}-\frac{\delta\Gamma_1R_1^2}{2\xi^3}
$$

Le second membre est strictement croissant sur $\xi>0$. Son unique zéro est

$$
\boxed{\xi_c=R_1\left(\frac{\delta}{2C\varepsilon}\right)^{1/3}}
$$

Pour $\xi_0>\xi_c$, la vitesse relative est positive et le reste, donc les anneaux s'éloignent. Pour $0<\xi_0<\xi_c$, elle est négative et le rapprochement s'accentue. À $\xi_0=\xi_c$, les deux anneaux avancent à la même vitesse et l'écart reste constant. Ce seuil est instable, dans le domaine où l'approximation dipolaire s'applique.

> [!METHODE]
> L'anneau 2 est le plus rapide lorsqu'on ne considère que l'auto-propulsion. Il produit aussi le champ dipolaire le plus intense et accélère donc davantage l'anneau 1. La dépendance en inverse du cube de la distance explique que l'interaction puisse inverser le signe de la vitesse relative à plus faible distance.

### Q20

> [!INDICATION]
> Revenir à l'hypothèse utilisée pour évaluer le champ induit au centre de l'anneau receveur. Comparer les longueurs en jeu à l'approche de la rencontre.

#### Solution

**Le modèle cesse d'être valable avant la rencontre.** L'approximation exige $R_1,R_2\ll\xi$. Dès que $\xi$ est de l'ordre des rayons, il faut tenir compte de la variation du champ induit sur chaque anneau et des déformations qui peuvent en résulter. Une éventuelle annulation de $\xi$ dans l'équation de Q18 serait une extrapolation hors de son domaine de validité.

> [!PIEGE]
> Vérifier le domaine de l'équation à l'instant où l'on tire une conclusion. Une configuration initiale avec $\xi_0\gg R_1,R_2$ satisfait l'hypothèse dipolaire au départ. Un rapprochement peut ensuite faire sortir le système de ce domaine.

## 3. Auto-induction d'une ligne de vorticité

L'approximation locale remplace la ligne par son cercle de courbure au point étudié. On passe ensuite de cette description géométrique à deux équations d'évolution couplées. **Rappel de cours.** Dans une onde de phase $\omega t-kx$, les dérivées temporelle et seconde spatiale deviennent respectivement des multiplications par $i\omega$ et $-k^2$. L'amplitude complexe relative porte à la fois le rapport des amplitudes et le déphasage.

### Q21

> [!INDICATION]
> Prendre un point du cercle placé sur un axe du repère. Orienter la tangente suivant la circulation et la normale en direction du centre.

> [!INDICATION]
> Reconnaître la direction de la binormale en calculant le produit vectoriel dans l'ordre de l'équation (6).

#### Solution

On regarde l'anneau depuis le côté $x>0$, avec $\mathbf e_y$ vers la droite et $\mathbf e_z$ vers le haut. On choisit $\mathbf x_0=R\mathbf e_y$.

La circulation directe autour de $\mathbf e_x$ donne la tangente $\mathbf t=\mathbf e_z$. La normale intérieure est $\mathbf n=-\mathbf e_y$.

```text
                    z
                    ↑
               .----│----.
             .'     │     '.   ↑ t
            /       │       \  │
           │        O    n ←───● x₀   ⊙ u
            \               /
             '.           .'
               '---------'              → y

         ⊙ désigne la direction +x, vers l'observateur.
```

Le produit $\mathbf e_z\times(-\mathbf e_y)$ vaut $\mathbf e_x$. La relation (6) rend donc

$$
\boxed{\mathbf u=\frac{C\Gamma}{R}\,\mathbf e_x}
$$

On retrouve le sens et la norme de la vitesse propre de l'anneau de Q11 et Q12.

> [!METHODE]
> La binormale s'obtient par le produit de la tangente avec la normale intérieure. Pour un cercle, elle est la même en tout point. Le rayon de courbure étant également uniforme, tous les points ont la même vitesse.

### Q22

> [!INDICATION]
> Développer le produit vectoriel avec la tangente rectiligne et le vecteur de courbure donné. Regarder d'abord la composante longitudinale.

#### Solution

En posant $a=C\Gamma_0$, la loi d'auto-induction et les expressions (7) et (8) donnent

$$
\mathbf u=a\,\mathbf e_x\times\left(\frac{\partial^2Y}{\partial x^2}\mathbf e_y+\frac{\partial^2Z}{\partial x^2}\mathbf e_z\right)
$$

À cet ordre, la vitesse longitudinale est nulle. À abscisse fixée, les vitesses transverses sont donc $\partial_tY$ et $\partial_tZ$.

Les produits $\mathbf e_x\times\mathbf e_y=\mathbf e_z$ et $\mathbf e_x\times\mathbf e_z=-\mathbf e_y$ donnent

$$
\boxed{\frac{\partial Y}{\partial t}=-a\frac{\partial^2Z}{\partial x^2}}
$$

$$
\boxed{\frac{\partial Z}{\partial t}=a\frac{\partial^2Y}{\partial x^2}}
$$

> [!METHODE]
> En suivant un point de la ligne, sa vitesse selon $y$ est $\partial_tY+\dot x\,\partial_xY$. Le terme longitudinal disparaît à l'ordre retenu, car la loi linéarisée donne $\dot x=0$. Le même raisonnement vaut pour $Z$.

### Q23

> [!INDICATION]
> Écrire les deux équations sur les amplitudes complexes et chercher sous quelle condition elles admettent une solution non nulle.

> [!INDICATION]
> Pour la dispersion, examiner si deux valeurs de $k$ se propagent à la même vitesse de phase sur une branche donnée.

#### Solution

La substitution de (11) remplace $\partial_t$ par $i\omega$ et $\partial_x^2$ par $-k^2$. Ainsi,

$$
i\omega Y_0=ak^2 Z_0
$$

$$
i\omega Z_0=-ak^2 Y_0
$$

La condition d'existence d'un mode non nul donne $\omega^2=a^2k^4$. La dispersion est décrite par deux paraboles tangentes en l'origine.

$$
\boxed{\omega_\pm(k)=\pm ak^2}
$$

```text
                ω
                ↑
    ╲           │           ╱   +ak²
      ╲         │         ╱
        ╰────╮  │  ╭────╯
    ─────────╰──O──╯──────────→ k
        ╭────╯  │  ╰────╮
      ╱         │         ╲
    ╱           │           ╲   −ak²
```

Pour $k\ne0$, la vitesse de phase vaut $\omega_\pm/k=\pm ak$ et la vitesse de groupe vaut $\mathrm d\omega_\pm/\mathrm dk=\pm 2ak$. Elles dépendent de $k$, donc **les ondes sont dispersives**. À $k=0$, les équations décrivent un décalage uniforme et statique.

> [!METHODE]
> L'égalité du module des pulsations sur les deux branches ne suffit pas pour juger la dispersion. Il faut comparer les vitesses à différents nombres d'onde sur la même branche. La dérivée de la pulsation donne la vitesse d'un paquet d'ondes à spectre étroit.

### Q24

> [!INDICATION]
> Calculer le rapport des deux amplitudes complexes sur chaque branche. Son module et son argument donnent les caractéristiques de la polarisation.

> [!INDICATION]
> À temps fixé, faire varier $x$ sur une longueur d'onde et suivre le point dans le plan transverse.

#### Solution

Pour $k\ne0$, la première équation de Q23 donne

$$
\boxed{Z_0=\pm iY_0}
$$

avec le signe de la branche $\omega_\pm$. Les amplitudes sont égales et les composantes sont en quadrature. Après avoir absorbé la phase de $Y_0$ dans $\phi=\omega_\pm t-kx+\phi_0$, on écrit, avec $A=|Y_0|$,

$$
Y=A\cos\phi
$$

$$
Z=\mp A\sin\phi
$$

À abscisse fixée, le déplacement décrit un cercle dans le plan transverse. À instant fixé, la ligne est **une hélice d'axe $(Ox)$, de rayon $A$ et de pas $2\pi/|k|$**. Pour un même signe de $k$, les deux branches donnent les deux sens d'enroulement.

> [!PIEGE]
> La polarisation se lit à abscisse fixée, en suivant l'extrémité du déplacement au cours du temps. La forme de la ligne se lit à temps fixé, en suivant les déplacements de points successifs. Le cercle transverse de la première construction devient une hélice dans la seconde.

### Q25

> [!INDICATION]
> L'approximation porte sur l'inclinaison locale de la tangente. Calculer l'ordre de grandeur de la dérivée spatiale d'un déplacement sinusoïdal.

#### Solution

La linéarisation de la tangente exige que la pente transverse soit petite devant l'unité. Pour le mode de Q24, la norme de cette pente est $|k|A$. La condition est donc

$$
\boxed{A\ll\frac{\lambda}{2\pi}}
$$

> [!METHODE]
> La longueur réduite $1/|k|$ est celle sur laquelle la phase varie d'un radian. À amplitude donnée, augmenter $|k|$ raidit la déformation et peut faire sortir de l'approximation linéaire. La courbure linéarisée et la tangente approchée sont toutes deux fondées sur cette faible pente.

## 4. Sillage d'un avion

L'induction mutuelle introduit une vitesse de descente commune et une correction liée à la distance locale entre les lignes. On étudie les déformations dans le repère qui suit cette descente. **Rappel de cours.** Un système linéaire homogène admet un mode d'amplitude non nulle si le déterminant du système sur les amplitudes s'annule. Avec $\exp(i\omega t)$, l'amplitude évolue comme $\exp(-\operatorname{Im}(\omega)t)$. Le signe de la partie imaginaire dépend donc de la convention temporelle.

### Q26

> [!INDICATION]
> Projeter les deux paramétrisations (12) sur les axes $y$ et $z$. Représenter aussi les deux positions de référence, pour matérialiser les déplacements signés.

#### Solution

Dans la coupe transverse, le point $P_i$ appartient à la ligne $i$. Les deux points sont à la cote commune $Z$. Ils sont symétriques par rapport à l'axe vertical $y=0$.

Le croquis correspond à $Y>0$ et $Z>0$.

```text
                         ↑ z
         P₂ ●            │            ● P₁   cote Z
            │            │            │
    ────────┼─────┼──────O──────┼─────┼────→ y
          −ℓ/2−Y −ℓ/2          ℓ/2  ℓ/2+Y
                  |←──── ℓ ────→|
            |← Y →|              |← Y →|
```

La distance est la valeur absolue de la différence des abscisses transverses.

$$
d(x,t)=|\ell+2Y(x,t)|
$$

Dans le régime de faibles déformations, le point $P_1$ reste du côté $y>0$ et

$$
\boxed{d(x,t)=\ell+2Y(x,t)}
$$

> [!METHODE]
> Le déplacement horizontal est signé. Un même déplacement vers le plan médian de part et d'autre réduit la distance de deux fois sa valeur absolue. Une variation commune de cote, à elle seule, conserve l'écartement transverse.

### Q27

> [!INDICATION]
> Pour une tranche donnée, appliquer la règle d'une ligne droite avec le signe de la circulation de la ligne 2 et le vecteur orienté vers la ligne 1.

#### Solution

Dans l'approximation des lignes rectilignes locales, la ligne 2 a une circulation $-\Gamma_0$ selon $+\mathbf e_x$, et le déplacement de la ligne 2 vers la ligne 1 est selon $+\mathbf e_y$. En appliquant Q8 à l'écart local,

$$
\boxed{\mathbf u_{2\to1}(x,t)=-\frac{\Gamma_0}{2\pi(\ell+2Y(x,t))}\,\mathbf e_z}
$$

### Q28

> [!INDICATION]
> Factoriser $\ell$ dans le dénominateur issu de Q27 puis développer l'inverse. Identifier les contributions d'ordre zéro et d'ordre un.

> [!INDICATION]
> Ajouter l'auto-induction composante par composante. Contrôler quelle équation reçoit la contribution mutuelle.

#### Solution

Pour $|Y|\ll\ell$, le développement de $(1+2Y/\ell)^{-1}$ au premier ordre donne

$$
\mathbf u_{2\to1}\simeq\left(-\frac{\Gamma_0}{2\pi\ell}+\frac{\Gamma_0}{\pi\ell^2}Y\right)\mathbf e_z
$$

L'induction mutuelle ne contribue qu'à la vitesse selon $\mathbf e_z$. En ajoutant l'auto-induction de Q22, on obtient

$$
\boxed{\frac{\partial Y}{\partial t}=-C\Gamma_0\frac{\partial^2 Z}{\partial x^2}}
$$

$$
\boxed{\frac{\partial Z}{\partial t}=C\Gamma_0\frac{\partial^2 Y}{\partial x^2}-\frac{\Gamma_0}{2\pi\ell}+\frac{\Gamma_0}{\pi\ell^2}Y}
$$

> [!METHODE]
> Si les lignes se rapprochent localement, la vitesse verticale induite par l'autre ligne est plus intense vers le bas. Si elles s'écartent, la descente est moins rapide. Ce contrôle physique fixe le signe du coefficient linéaire issu du développement.

### Q29

> [!INDICATION]
> Dériver la définition de $\zeta$ par rapport au temps et deux fois par rapport à $x$. Comparer le déplacement soustrait au mouvement calculé en Q8.

#### Solution

Avec $\zeta=Z+\Gamma_0 t/(2\pi\ell)$, la dérivée seconde spatiale reste inchangée et le terme constant dans $\partial_t Z$ disparaît. Il vient

$$
\boxed{\frac{\partial Y}{\partial t}=-C\Gamma_0\frac{\partial^2\zeta}{\partial x^2}}
$$

$$
\boxed{\frac{\partial\zeta}{\partial t}=C\Gamma_0\frac{\partial^2Y}{\partial x^2}+\frac{\Gamma_0}{\pi\ell^2}Y}
$$

On se place dans un référentiel en translation descendante à la vitesse $\Gamma_0/(2\pi\ell)$, celle de la paire rectiligne de Q8.

> [!METHODE]
> Pour introduire un repère mobile, soustraire à la coordonnée observée la coordonnée de l'origine mobile. Ici cette origine descend, d'où le signe plus dans la définition de la nouvelle cote. Sa translation est uniforme en espace et ne contribue à aucune dérivée selon $x$.

### Q30

> [!INDICATION]
> Procéder comme pour les ondes de Kelvin, en gardant le terme proportionnel à $Y$ dans la dérivée temporelle de $\zeta$.

> [!INDICATION]
> Après calcul du déterminant, étudier le signe de $\omega^2$. Dans le cas imaginaire, revenir à l'exponentielle de (15) pour sélectionner la branche croissante.

#### Solution

On pose $q=C\Gamma_0 k^2$ et $b=\Gamma_0/(\pi\ell^2)$. Avec la convention de phase de (15), les amplitudes obéissent à

$$
i\omega Y_0=q\zeta_0
$$

$$
i\omega\zeta_0=(b-q)Y_0
$$

Le déterminant doit être nul pour obtenir un mode propre non trivial. On trouve

$$
\boxed{\omega^2=q(q-b)}
$$

Pour $0<q<b$, $\omega$ est imaginaire pure. En posant $\sigma=\sqrt{q(b-q)}>0$, la branche $\omega=-i\sigma$ contient le facteur $\exp(\sigma t)$ et croît. L'autre branche décroît.

Pour $q>b$, les pulsations sont réelles et les solutions modales sont oscillantes. Pour $q=0$ ou $q=b$, la pulsation est nulle.

> [!PIEGE]
> Il faut lire le signe du taux dans l'exponentielle complète. Pour $\omega=-i\sigma$, $i\omega$ vaut $+\sigma$. Le signe apparent de la partie imaginaire serait inversé avec une convention temporelle en $\exp(-i\omega t)$.

### Q31

> [!INDICATION]
> Traduire l'inégalité sur $k^2$ en une inégalité sur $2\pi/|k|$. Réserver un traitement distinct au mode uniforme.

#### Solution

Pour $k\ne0$, on définit $\lambda=2\pi/|k|$. L'égalité $q=b$ donne le seuil

$$
\boxed{\lambda_c=2\pi\ell\sqrt{\pi C}}
$$

Les modes de longueur d'onde finie $\lambda>\lambda_c$ admettent une branche croissante. Pour $0<\lambda<\lambda_c$, ils sont oscillants. Au seuil, la croissance exponentielle s'annule. Le mode uniforme $k=0$ a aussi un taux exponentiel nul.

> [!METHODE]
> Un faible nombre d'onde correspond à une grande longueur d'onde. Dans le tracé en longueur d'onde, le domaine instable est donc à droite du seuil. Le mode uniforme est obtenu en posant directement le nombre d'onde à zéro dans les équations transformées.

### Q32

> [!INDICATION]
> Maximiser le carré du taux dans l'intervalle instable. Le calcul est plus direct en fonction de $k^2$ qu'en fonction de $\lambda$.

#### Solution

Dans l'intervalle instable, maximiser $\sigma$ revient à maximiser son carré, $q(b-q)$. Cette parabole concave atteint son maximum en $q=b/2$. Puisque $q/b=(\lambda_c/\lambda)^2$,

$$
\boxed{\lambda_m=\sqrt{2}\,\lambda_c}
$$

$$
\boxed{\lambda_m=2\pi\ell\sqrt{2\pi C}}
$$

### Q33

> [!INDICATION]
> Repérer les longueurs d'onde pour lesquelles la pulsation est réelle, puis suivre le taux depuis le seuil jusqu'à sa limite aux grandes longueurs d'onde.

> [!INDICATION]
> Pour positionner le sommet, reporter le maximum de Q32 et calculer la valeur du taux au point correspondant.

#### Solution

Le taux est nul pour $0<\lambda\leq\lambda_c$. Pour $\lambda>\lambda_c$,

$$
\boxed{\sigma(\lambda)=b\,\frac{\lambda_c}{\lambda}\sqrt{1-\left(\frac{\lambda_c}{\lambda}\right)^2}}
$$

Il augmente depuis le seuil, atteint $b/2$ en $\lambda_m$, puis décroît vers zéro comme $b\lambda_c/\lambda$.

```text
    σ
    ↑
    │                ●  b/2
    │              ╱   ╲____
    │             ╱         ╲______
    │            ╱                  ╲____
    O━━━━━━━━━━━●──────────────────────────→ λ
                λc   λm
```

> [!METHODE]
> On peut graduer l'axe horizontal en $\lambda/\lambda_c$ et l'axe vertical en $\sigma/b$. Le seuil est alors à l'abscisse $1$, et le sommet de la courbe à l'abscisse $\sqrt{2}$ a pour ordonnée $1/2$. La courbe repart de l'axe avec une variation en racine carrée à droite du seuil.

### Q34

> [!INDICATION]
> Former un rapport sans dimension à partir de la longueur d'onde dominante et de l'écartement des lignes. Chercher sur le zoom des repères longitudinaux qui correspondent à des phases semblables de la déformation.

#### Solution

Avec $C\simeq0{,}26$, la prédiction de Q32 donne

$$
\boxed{\frac{\lambda_m}{\ell}\simeq 8}
$$

Dans le zoom de la figure 8 du PDF, une longueur d'onde s'estime par la distance projetée entre des rapprochements successifs des deux traînées. Cette distance est de plusieurs fois leur séparation transversale apparente. **L'ordre de grandeur est compatible avec la prédiction.** Le cliché est en projection et l'écartement initial $\ell$ n'y est pas étalonné, ce qui limite la comparaison à un ordre de grandeur.

> [!PIEGE]
> Le zoom permet de comparer deux espacements apparents sur le même cliché. La distance entre les traînées varie déjà au cours de la déformation, et la projection affecte les directions longitudinale et transversale. Le rapport lu ainsi reste une estimation géométrique grossière.

### Q35

> [!INDICATION]
> Examiner le rapport des amplitudes à partir de l'une des équations linéaires. Comparer le cas où la pulsation est réelle à celui où elle est imaginaire pure.

> [!INDICATION]
> Regarder les cas limites au seuil et aux petites longueurs d'onde, puis appliquer la réflexion du plan médian au déplacement de la première ligne.

#### Solution

Pour $k\ne0$, l'équation modale de Q30 donne

$$
\frac{\zeta_0}{Y_0}=\frac{i\omega}{q}
$$

- **Pour $\lambda<\lambda_c$**, $\omega$ est réelle. Les composantes sont en quadrature et la polarisation est elliptique, de grand axe selon $\mathbf e_y$. Le rapport du petit axe au grand axe est $\sqrt{1-(\lambda/\lambda_c)^2}$. L'ellipse s'aplatit à l'approche du seuil.
- **Pour $\lambda=\lambda_c$**, le mode propre a $\omega=0$ et $\zeta_0=0$. Il représente une déformation stationnaire dirigée selon $\mathbf e_y$. Le système au seuil admet aussi une solution séculaire, avec $\zeta$ constante dans le temps et $Y$ qui varie linéairement.
- **Pour $\lambda>\lambda_c$**, $\omega$ est imaginaire pure. Les composantes sont en phase pour le mode croissant et en opposition de phase pour le décroissant. Chaque mode a une polarisation rectiligne, avec les pentes

$$
\boxed{\frac{\zeta_0}{Y_0}=\pm\sqrt{\left(\frac{\lambda}{\lambda_c}\right)^2-1}}
$$

Le signe plus correspond au mode croissant. Les droites sont inclinées de $\pm45^\circ$ en $\lambda_m$ et tendent vers la verticale quand $\lambda$ augmente. Pour $k=0$ exactement, le mode propre est un déplacement vertical uniforme stationnaire. Une variation uniforme de l'écart peut aussi donner une dérive verticale linéaire dans le repère de Q29.

Dans le plan transverse commun, le déplacement de la ligne 2 est $(-Y,\zeta)$. Sa polarisation est donc la réflexion de celle de la ligne 1 dans le plan médian. Elle parcourt l'ellipse en sens inverse et ses droites ont les pentes opposées.

Dans la limite formelle $\lambda/\lambda_c\to0$, $q\gg b$. L'auto-induction, proportionnelle à $k^2$, domine le terme d'induction mutuelle du modèle. Les deux axes de l'ellipse deviennent égaux et on retrouve la polarisation circulaire de Kelvin. La prévision quantitative du modèle couplé reste soumise à l'approximation de Q27, $\lambda\gg\ell$.

> [!METHODE]
> Pour un mode harmonique, le rapport complexe porte deux informations. Un rapport imaginaire pur donne une quadrature et des axes alignés sur ceux du repère, tandis qu'un rapport réel donne deux déplacements proportionnels à chaque instant. En superposant les branches croissante et décroissante, on combine deux directions propres et l'on peut obtenir une direction instantanée qui évolue.

## Bilan

- **Champ d'un filament et effet d'une paroi.** Orienter le contour et résoudre d'abord la géométrie du champ par symétrie. Pour déplacer un filament, évaluer le champ de l'autre filament à son emplacement. Ces deux réflexes se réutilisent en Q5, Q8 et Q10.
- **Anneaux et choix d'échelle.** Près du fond, relever la vitesse radiale et la hauteur pour remonter à la circulation. Dans la phase initiale, mesurer la vitesse verticale et le rayon pour estimer le coefficient d'auto-propulsion. Pour deux anneaux distants, isoler la dynamique de l'écart et vérifier le domaine dipolaire au seuil obtenu.
- **Ondes et instabilité.** Transformer les équations aux dérivées partielles en un système sur les amplitudes. Utiliser le déterminant pour trouver les pulsations, puis un rapport d'amplitudes pour décrire la polarisation. Pour le sillage, le terme mutuel crée une bande instable et un maximum à $\lambda_m=\sqrt{2}\,\lambda_c$. Le signe de la partie imaginaire doit toujours être interprété avec la convention de phase.
- **Prérequis à revoir.** Rotationnel et circulation, symétries de sources en magnétostatique, analyse dimensionnelle, linéarisation d'un inverse, ondes harmoniques et lecture d'un diagramme de dispersion. Q13–Q14 entraînent à faire la différence entre une pente géométrique et une vitesse mesurée par échantillonnage temporel. Q30–Q35 entraînent à distinguer trois lectures d'un même mode, sa pulsation, sa croissance et sa polarisation.
