# X-ENS PC — Physique B 2013 · Corrigé guidé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | GPT-6.2 Sol | ultra · standard | non renseignée | — |

## Présentation du sujet

Le problème part d'une observation courante. À température de plaque suffisamment élevée, une goutte est isolée par la vapeur qu'elle produit. Le sujet demande d'expliquer cette isolation, puis d'utiliser la faible résistance au mouvement pour étudier une goutte d'oxygène attirée par un aimant.

- **Partie 1.** On compare deux contributions à une énergie de forme, puis on mesure une épaisseur très petite à partir d'un motif de diffraction étalé.
- **Partie 2.** On combine la conduction, l'évaporation et un écoulement de Stokes. Le bilan de masse fixe le lien entre la quantité produite et le débit sortant. L'équilibre vertical ferme le problème.
- **Partie 3.** On passe de l'énergie magnétique au potentiel effectif. La difficulté est de distinguer un rayon accessible, un rayon de rebroussement et une orbite circulaire.

Sur les quatre heures, garder du temps pour la discussion de la figure 6. Les questions de conduction et les bilans sont accessibles même si une lecture graphique ou une estimation numérique a retardé le début. À chaque application numérique, garder un seul chiffre significatif et utiliser les valeurs non arrondies ou leurs approximations intermédiaires dans les calculs.

## 1 — Quelques résultats préliminaires

La première méthode est la minimisation d'une énergie à volume fixé. La seconde utilise la diffraction de Fraunhofer pour transformer une largeur de motif mesurable en une épaisseur de film.

### 1.1 — Forme de la goutte

### Q1.a

> [!INDICATION]
> Partir de la définition énergétique de la tension superficielle.

> [!INDICATION]
> Compter les surfaces exposées au gaz, puis remplacer le rayon grâce au volume fixé.

#### Solution

L'énergie surfacique est une énergie par unité d'aire.

$$\boxed{[\gamma]=\mathsf{M}\,\mathsf{T}^{-2}}$$

L'unité SI est le joule par mètre carré, équivalent au newton par mètre. En assimilant la goutte à un cylindre de volume $\Omega$, on trouve

$$\Sigma=2\pi R^2+2\pi Rh$$

$$\boxed{E_s=2\gamma\frac{\Omega}{h}+2\gamma\sqrt{\pi\Omega h}}$$

La contribution de la tranche est plus petite que celle des deux faces d'un facteur $h/R$.

> [!METHODE]
> Le rapport entre l'aire de la tranche et celle des faces est sans dimension. Ce rapport contrôle l'approximation géométrique de la question suivante. On peut garder le terme latéral au premier calcul même s'il sera ensuite négligé.

### Q1.b

> [!INDICATION]
> Placer le centre de masse du cylindre et choisir un niveau de référence commode.

#### Solution

Avec l'origine de l'énergie de pesanteur au niveau de la face inférieure du palet, son centre de masse est à l'altitude $h/2$. La masse de liquide vaut $\rho_l\Omega$.

$$\boxed{E_g=\frac{\rho_l\Omega gh}{2}}$$

En prenant la plaque pour référence, on ajoute le terme constant $\rho_l\Omega ge_0$ à épaisseur de film fixée.

### Q1.c

> [!INDICATION]
> Réduire le problème énergétique à une seule variable en imposant le volume.

> [!INDICATION]
> Chercher le point stationnaire puis tester sa stabilité.

#### Solution

Pour $h\ll R$, on omet la surface latérale devant les deux faces. À volume fixé,

$$E_p(h)=\frac{\rho_l\Omega gh}{2}+\frac{2\gamma\Omega}{h}$$

$$\frac{\mathrm{d}E_p}{\mathrm{d}h}=\frac{\rho_l\Omega g}{2}-\frac{2\gamma\Omega}{h^2}$$

$$\frac{\mathrm{d}^2E_p}{\mathrm{d}h^2}=\frac{4\gamma\Omega}{h^3}$$

Cette dérivée seconde est positive. Le minimum donne l'épaisseur recherchée.

$$\boxed{h_e=2\ell_c}$$

$$\ell_c=\sqrt{\frac{\gamma}{\rho_l g}}$$

$$\ell_c\simeq 2\ \mathrm{mm}$$

$$h_e\simeq 5\ \mathrm{mm}$$

L'application numérique prend $g\simeq 10\ \mathrm{m\,s^{-2}}$. L'épaisseur est arrondie à partir de la longueur capillaire avant son propre arrondi.

> [!PIEGE]
> La comparaison de deux formes exige de conserver la quantité de liquide. Dériver une énergie à rayon fixé ferait ici varier le volume et ne décrirait pas la déformation étudiée.

### 1.2 — Mesure optique de l'épaisseur du film de vapeur

### Q1.d

> [!INDICATION]
> Comparer les dimensions horizontale et verticale de l'ouverture. Dans quelle direction la lumière peut-elle s'étaler le plus ?

#### Solution

Le passage étroit entre le liquide et la plaque diffracte la lumière du laser. La petite dimension de l'ouverture est verticale. Le faisceau s'étale donc surtout selon la verticale, avec un maximum central et des franges secondaires séparées par des extinctions. La plaque masque la partie basse du motif.

> [!METHODE]
> En diffraction, la plus petite dimension de l'ouverture donne le plus grand étalement angulaire. Les franges d'une fente proviennent de la superposition des contributions émises par les différents points d'une même ouverture.

### Q1.e

> [!INDICATION]
> Exprimer le déphasage d'un point de la fente par rapport à son centre pour une direction d'observation donnée.

> [!INDICATION]
> Intégrer les amplitudes complexes sur la largeur. Passer ensuite de l'angle à l'ordonnée sur l'écran.

#### Solution

Soit $y$ le déplacement vertical sur l'écran par rapport à la direction incidente et $\theta$ l'angle d'observation. L'approximation de Fraunhofer revient à sommer les amplitudes issues de l'ouverture, supposée éclairée uniformément. Pour une ordonnée $\zeta$ mesurée depuis le milieu de l'ouverture,

$$\frac{A(\theta)}{A(0)}=\frac{1}{e_0}\int_{-e_0/2}^{e_0/2}\exp\!\left(-\mathrm{i}\frac{2\pi\zeta\sin\theta}{\lambda_L}\right)\mathrm{d}\zeta$$

En posant $u=\pi e_0\sin\theta/\lambda_L$ et en prenant le module au carré, on obtient

$$\frac{I(\theta)}{I(0)}=\left(\frac{\sin u}{u}\right)^2$$

Aux petits angles, $\sin\theta\simeq y/X$. Sur la partie visible de l'écran,

$$\boxed{I(y)\simeq I(0)\left[\frac{\sin\!\left(\pi e_0y/(\lambda_LX)\right)}{\pi e_0y/(\lambda_LX)}\right]^2}$$

La valeur en $y=0$ est obtenue par continuité.

> [!METHODE]
> Dans cette approximation, la différence de marche croît linéairement en travers de la fente. La première extinction intervient lorsque la phase parcourt un tour complet d'un bord à l'autre. Le module carré donne alors une intensité nulle.

### Q1.f

> [!INDICATION]
> Repérer deux extinctions successives du même côté du maximum central. Utiliser le segment d'échelle fourni sur la figure.

#### Solution

La distance $\delta$ séparant deux extinctions successives du même côté du centre vaut $\lambda_L X/e_0$. La flèche de la figure 2b, comparée au segment de $10\ \mathrm{mm}$ dans le PDF, donne $\delta\simeq 3\ \mathrm{mm}$.

$$e_0\simeq\frac{\lambda_LX}{\delta}$$

$$\boxed{e_0\simeq 1\times10^{-4}\ \mathrm{m}}$$

Le nombre de Fresnel $e_0^2/(\lambda_L X)$ est de l'ordre de $3\times10^{-2}$, ce qui justifie le régime de Fraunhofer.

> [!PIEGE]
> La largeur de la tache centrale complète correspond à deux espacements entre extinctions du même côté. Avec un motif partiellement masqué, une mesure entre deux minima au-dessus du centre évite ce facteur deux.

### Q1.g

> [!INDICATION]
> Chercher une mesure géométrique directe et une mesure fondée sur la phase d'une onde.

#### Solution

Une **imagerie latérale avec une optique grossissante et un étalonnage** permet de mesurer la distance entre les deux surfaces dans leur plan de coupe apparent. Sous un substrat transparent, une **mesure interférométrique en réflexion** peut exploiter les faisceaux réfléchis par les deux limites du film. Une mesure spectrale ou un étalonnage permet de lever l'ambiguïté sur l'ordre d'interférence.

> [!METHODE]
> L'imagerie exige une résolution suffisante et un étalonnage réalisé dans le plan de la goutte. En réflexion à incidence quasi normale, la différence de marche liée à la traversée du film est voisine de $2n_v e_0$, où $n_v$ est l'indice de la vapeur.

## 2 — Temps de vie

On commence par modéliser la chaleur qui atteint la goutte, puis la manière dont la vapeur s'échappe. Une fois trouvée l'épaisseur nécessaire au soutien de la goutte, on peut la faire varier avec le rayon dans le bilan d'évaporation. Le même symbole $e_0$ désigne l'épaisseur uniforme sous la goutte à un instant donné.

### 2.1 — Transfert thermique

### Q2.a

> [!INDICATION]
> Chercher la direction dans laquelle les conditions aux limites imposent une variation de température. Comparer les échelles de distance.

#### Solution

Sous la goutte et loin du bord, la plaque et le liquide imposent des températures uniformes à deux plans distants de $e_0$. Les effets latéraux touchent surtout le voisinage de la périphérie. Comme $e_0\ll R$, le modèle de conduction prend **$T=T(z)$** dans la zone qui fournit l'essentiel du flux.

> [!METHODE]
> Dans un film mince, une variation sur l'épaisseur donne des dérivées plus grandes qu'une variation comparable sur la longueur du dispositif. Ici, les deux températures imposées sont en plus constantes dans le plan des parois. Le profil unidimensionnel s'applique surtout à l'intérieur du disque.

### Q2.b

> [!INDICATION]
> Tracer mentalement les deux faces horizontales de la tranche. Que devient la différence entre leurs puissances thermiques en régime permanent ?

> [!INDICATION]
> Insérer la loi de Fourier après avoir écrit le bilan.

#### Solution

On oriente $z$ de la plaque vers la goutte et on note $j_q$ le flux thermique surfacique selon $+z$. En régime stationnaire, sans production volumique, le flux entrant dans une tranche de section $S$ égale le flux sortant.

$$S j_q(z)=S j_q(z+\mathrm{d}z)$$

$$j_q(z)=-\lambda\frac{\mathrm{d}T}{\mathrm{d}z}$$

La conductivité étant prise constante, il vient

$$\boxed{\frac{\mathrm{d}^2T}{\mathrm{d}z^2}=0}$$

> [!METHODE]
> **Rappel de cours.** La loi de Fourier relie la densité de flux au gradient de température avec un signe moins. Le bilan stationnaire impose un flux constant lorsque la tranche ne possède ni source ni puits thermique.

### Q2.c

> [!INDICATION]
> Identifier la température d'équilibre d'un liquide avec sa vapeur sous la pression considérée. Utiliser ensuite les deux températures aux parois.

#### Solution

Le liquide qui s'évapore au contact de sa vapeur est à la température de saturation, soit environ $100\,{}^\circ\mathrm{C}$ à la pression voisine de la pression atmosphérique. Les conditions $T(0)=T_p$ et $T(e_0)=T_e$ fixent le profil affine.

$$\boxed{T(z)=T_p-\frac{T_p-T_e}{e_0}\,z}$$

### Q2.d

> [!INDICATION]
> Projeter la loi de Fourier selon l'axe choisi, puis préciser sur quelle surface intégrer la densité de flux.

#### Solution

Avec $\Delta T=T_p-T_e>0$, le flux est dirigé de la plaque vers la goutte.

$$j_q=\frac{\lambda\Delta T}{e_0}$$

Sur l'aire $\pi R^2$, la puissance thermique reçue vaut

$$\boxed{\Phi=\frac{\lambda\Delta T}{e_0}\,\pi R^2}$$

> [!METHODE]
> La densité de flux est en watts par mètre carré. Le flux total reçu par la goutte est une puissance en watts. L'aire pertinente est celle de la face inférieure au-dessus du film.

### Q2.e

> [!INDICATION]
> Relier l'énergie nécessaire à la vaporisation d'une masse donnée au temps pendant lequel la plaque la fournit.

> [!INDICATION]
> Pour une première durée caractéristique, prendre le rapport de la masse initiale au débit initial.

#### Solution

On note $\dot m>0$ le débit de masse évaporée. À température du liquide constante, la puissance reçue fournit l'enthalpie de vaporisation au débit $\dot m$.

$$L\dot m=\Phi$$

$$\boxed{\dot m=\frac{\lambda\Delta T}{Le_0}\,\pi R^2}$$

Pour $R=10\ \mathrm{mm}$, $\Delta T=200\ \mathrm{K}$ et $e_0\simeq 10^{-4}\ \mathrm{m}$,

$$\dot m\simeq 7\times10^{-6}\ \mathrm{kg\,s^{-1}}$$

L'estimation à débit gelé à sa valeur initiale donne

$$\tau_{\mathrm{est}}=\frac{\rho_l\pi R^2h_e}{\dot m}$$

$$\tau_{\mathrm{est}}=\frac{\rho_l h_eLe_0}{\lambda\Delta T}$$

$$\boxed{\tau_{\mathrm{est}}\simeq 2\times10^2\ \mathrm{s}}$$

> [!METHODE]
> Il faut conserver les unités SI dans l'application numérique, en particulier les mètres pour le rayon et l'épaisseur. La durée obtenue est une échelle construite avec un instant donné. En Q2.w, on intégrera une loi de débit qui varie avec le rayon.

### 2.2 — Écoulement de la vapeur

### Q2.f

> [!INDICATION]
> Suivre mentalement une particule fluide qui traverse une région où le champ de vitesse varie. Identifier ensuite les forces du membre de droite.

#### Solution

Dans Navier–Stokes, le membre de gauche est la masse volumique multipliée par l'accélération d'une particule fluide. Le terme $\rho\partial_t\vec v$ décrit la variation locale à position fixe. Le terme $\rho(\vec v\cdot\vec\nabla)\vec v$ décrit l'accélération liée au déplacement de la particule dans le champ de vitesse.

Les forces par unité de volume sont le poids $\rho\vec g$, la résultante des forces de pression $-\vec\nabla p$ et la force visqueuse $\eta\Delta\vec v$.

> [!METHODE]
> **Rappel de cours.** La dérivée particulaire suit le fluide. Elle peut rester non nulle dans un écoulement stationnaire, par exemple quand une particule se déplace vers une zone où la vitesse est différente.

### Q2.g

> [!INDICATION]
> Utiliser une réflexion dans un plan vertical contenant l'axe de la goutte.

#### Solution

Le montage et ses conditions aux limites sont invariants par réflexion dans tout plan contenant l'axe vertical. Dans le plan d'une telle réflexion, $v_\theta$ changerait de signe. Le champ compatible avec cette symétrie vérifie **$v_\theta=0$**. Les parois immobiles et la production de vapeur normale à l'interface n'imposent aucune rotation.

### Q2.h

> [!INDICATION]
> Comparer les longueurs sur lesquelles varie chaque composante dans l'équation de divergence.

#### Solution

Pour $v_\theta=0$, l'incompressibilité donne

$$\frac{1}{r}\frac{\partial(rv_r)}{\partial r}+\frac{\partial v_z}{\partial z}=0$$

On note $V$ et $W$ les échelles des vitesses radiale et verticale. Les deux termes sont d'ordres $V/R$ et $W/e_0$.

$$\boxed{\frac{W}{V}\sim\frac{e_0}{R}}$$

Comme $e_0\ll R$, la composante radiale domine à l'échelle du film. La composante verticale est indispensable au bilan de masse qui traduit l'alimentation du film par évaporation.

> [!METHODE]
> Le rapport déduit est un rapport d'échelles typiques. Près de l'axe, la vitesse radiale s'annule par symétrie. À l'interface, la composante verticale est petite mais sa dérivée selon $z$ peut intervenir au premier ordre.

### Q2.i

> [!INDICATION]
> Évaluer le volume de vapeur fourni par l'évaporation de la goutte, puis déterminer la section qu'il traverse au bord du film.

#### Solution

Sur une durée de vie typique $\tau_{\mathrm{vie}}$, le volume de vapeur produit est de l'ordre de la masse initiale divisée par $\rho_v$. Avec un débit de sortie d'ordre $2\pi Re_0V$,

$$2\pi Re_0V\sim\frac{\rho_l\pi R^2h_e}{\rho_v\tau_{\mathrm{vie}}}$$

$$V\sim\frac{\rho_l Rh_e}{2\rho_v e_0\tau_{\mathrm{vie}}}$$

Pour $R\sim 1\ \mathrm{cm}$, $e_0\sim 100\ \mathrm{\mu m}$ et une durée de quelques minutes, la vitesse est **de l'ordre du mètre par seconde**. On obtient typiquement $2\ \mathrm{m\,s^{-1}}$ avec $\tau_{\mathrm{vie}}\sim 200\ \mathrm{s}$.

> [!METHODE]
> La conversion de masse en volume utilise la masse volumique de la vapeur. Avec la section latérale $2\pi R e_0$, la vitesse estimée est une moyenne sur l'épaisseur au bord. Le profil de Q2.o permettra ensuite de la distinguer de la vitesse maximale.

### Q2.j

> [!INDICATION]
> Projeter l'accélération particulaire selon la direction radiale. Évaluer séparément chacun des termes advectifs à l'aide de Q2.h.

#### Solution

En régime stationnaire, dans la composante radiale, l'accélération advective est

$$(\vec v\cdot\vec\nabla)v_r=v_r\frac{\partial v_r}{\partial r}+v_z\frac{\partial v_r}{\partial z}$$

Le premier terme est d'ordre $V^2/R$. Le second est d'ordre $WV/e_0$, également $V^2/R$ d'après Q2.h.

$$\boxed{\left|\rho_v(\vec v\cdot\vec\nabla)\vec v\right|\sim\frac{\rho_v V^2}{R}}$$

> [!METHODE]
> La petite composante verticale traverse le profil sur une courte distance. Le facteur $1/e_0$ dans le gradient transversal compense le faible rapport des vitesses. Il fallait donc estimer son terme avant de négliger l'ensemble de l'inertie.

### Q2.k

> [!INDICATION]
> Dans quelle direction la vitesse radiale doit-elle passer de sa valeur intérieure à sa valeur à la paroi ?

#### Solution

Le profil radial varie transversalement entre les deux parois distantes de $e_0$. La dérivée seconde transverse est de l'ordre de $V/e_0^2$, tandis que les termes comportant des variations radiales sont d'ordre $V/R^2$. Le terme visqueux est donc dominé par la diffusion transverse de quantité de mouvement.

$$\boxed{|\eta\Delta\vec v|\sim\frac{\eta V}{e_0^2}}$$

> [!METHODE]
> Une dérivée seconde apporte deux facteurs inverses de longueur. Le rapport entre la contribution des variations radiales et la contribution transverse est de l'ordre de $(e_0/R)^2$.

### Q2.l

> [!INDICATION]
> Former le quotient des deux ordres de grandeur précédents. Examiner séparément le poids de la vapeur.

#### Solution

Le nombre de Reynolds compare l'inertie à la viscosité. Avec les échelles du film, le rapport pertinent est

$$\boxed{\mathrm{Re}_{\mathrm{film}}\sim\frac{\rho_vVe_0^2}{\eta R}}$$

$$\mathrm{Re}_{\mathrm{film}}\sim 10^{-1}$$

L'inertie stationnaire est secondaire. Le poids de la vapeur est vertical et le gradient hydrostatique correspondant ne produit qu'une variation $\rho_vge_0$ de l'ordre de $6\times10^{-4}\ \mathrm{Pa}$ sur l'épaisseur, contre une surpression de soutien de l'ordre de $10^2\ \mathrm{Pa}$.

On peut incorporer le poids dans la pression réduite $p+\rho_vgz$, assimilée ensuite à $p$ à l'ordre retenu. L'équation de Stokes s'écrit

$$\boxed{\vec\nabla p=\eta\Delta\vec v}$$

> [!PIEGE]
> Le nombre construit avec la seule épaisseur, $\rho_v V e_0/\eta$, suppose implicitement que l'inertie varie elle aussi sur cette échelle à la vitesse $V$. Pour le film, il faut le multiplier par $e_0/R$. C'est ce second rapport qui teste la réduction de l'équation radiale.

### Q2.m

> [!INDICATION]
> Faire tourner le dispositif et les conditions d'alimentation autour de l'axe vertical.

#### Solution

La géométrie, la masse injectée par unité d'aire et la condition de pression à la périphérie sont indépendantes de l'azimut. L'écoulement de Stokes est **axisymétrique**. Les composantes de la vitesse dans la base cylindrique ne dépendent donc pas de $\theta$.

### Q2.n

> [!INDICATION]
> Projeter Stokes selon la direction radiale. Comparer les dérivées secondes en tenant compte de la géométrie du film.

#### Solution

Pour un champ axisymétrique sans composante orthoradiale, la projection radiale du laplacien vectoriel vaut

$$(\Delta\vec v)_r=\frac{\partial^2v_r}{\partial z^2}+\frac{1}{r}\frac{\partial}{\partial r}\left(r\frac{\partial v_r}{\partial r}\right)-\frac{v_r}{r^2}$$

Les deux termes radiaux sont d'ordre $V/R^2$ à l'échelle du film et la dérivée selon $z$ d'ordre $V/e_0^2$. Le champ est régulier à l'axe. À l'ordre dominant, la projection radiale de Stokes donne

$$\boxed{\frac{\partial p}{\partial r}=\eta\frac{\partial^2v_r}{\partial z^2}}$$

> [!METHODE]
> La formule (3) est un laplacien scalaire. Dans le laplacien vectoriel, la variation du vecteur unitaire radial introduit un terme de courbure. Ce terme et les dérivées radiales deviennent secondaires devant la dérivée selon $z$.

### Q2.o

> [!INDICATION]
> Intégrer suivant l'épaisseur, puis imposer les deux conditions tangentielles aux parois.

#### Solution

Le gradient de pression est indépendant de $z$. Les deux intégrations par rapport à $z$ donnent un profil quadratique. On applique le non-glissement tangentiel aux parois immobiles, $v_r(r,0)=0$ et $v_r(r,e_0)=0$.

$$\boxed{v_r(r,z)=-\frac{1}{2\eta}\frac{\mathrm{d}p}{\mathrm{d}r}\,z(e_0-z)}$$

Le débit est vers l'extérieur lorsque $p$ décroît avec $r$.

> [!METHODE]
> Un gradient de pression constant en $z$ fixe la courbure du profil. Pour un gradient radial négatif, le profil est positif à l'intérieur, symétrique autour de la mi-épaisseur et maximal en son milieu.

### Q2.p

> [!INDICATION]
> Choisir la surface traversée par la vapeur au rayon considéré. Faire entrer la dépendance en $z$ dans l'intégrale.

#### Solution

Le débit sortant traverse le cylindre de rayon $r$ et de hauteur $e_0$.

$$Q(r)=2\pi r\int_0^{e_0}v_r(r,z)\,\mathrm{d}z$$

$$\int_0^{e_0}z(e_0-z)\,\mathrm{d}z=\frac{e_0^3}{6}$$

$$\boxed{Q(r)=-\frac{\pi re_0^3}{6\eta}\frac{\mathrm{d}p}{\mathrm{d}r}}$$

> [!METHODE]
> Le flux d'une vitesse à travers une surface est un débit volumique. Son unité, $\mathrm{m^3\,s^{-1}}$, se retrouve dans le résultat en multipliant un périmètre par l'intégrale d'une vitesse sur une longueur.

### Q2.q

> [!INDICATION]
> Faire d'abord un bilan sur tout le disque pour relier le débit massique à la production de vapeur. Faire ensuite un bilan local sur un anneau.

#### Solution

La production volumique totale sous la goutte est $\dot m/\rho_v$. Comme elle est uniforme sur le disque,

$$\boxed{j_v=\frac{\dot m}{\rho_v\pi R^2}}$$

Le débit gagné entre les cylindres de rayons $r$ et $r+\mathrm{d}r$ provient de l'anneau de surface $2\pi r\,\mathrm{d}r$.

$$\boxed{\frac{\mathrm{d}Q}{\mathrm{d}r}=\frac{2\dot m}{\rho_vR^2}\,r}$$

En substituant le résultat de Q2.p,

$$\boxed{\frac{1}{r}\frac{\mathrm{d}}{\mathrm{d}r}\left(r\frac{\mathrm{d}p}{\mathrm{d}r}\right)=-\frac{12\eta\dot m}{\pi\rho_ve_0^3R^2}}$$

> [!METHODE]
> Dans une couche alimentée par sa face supérieure, un débit horizontal croissant est compatible avec l'incompressibilité. Le bilan intégré de la fin de Q2.r rend le débit au bord égal à la production de vapeur totale.

### Q2.r

> [!INDICATION]
> Utiliser la régularité à l'axe pour intégrer le bilan de débit. Chercher ensuite la condition au bord qui fixe la constante de pression.

#### Solution

À l'axe $Q(0)=0$. L'intégration du bilan de Q2.q donne

$$Q(r)=\frac{\dot m}{\rho_v}\frac{r^2}{R^2}$$

En utilisant la relation débit–pression,

$$\frac{\mathrm{d}p}{\mathrm{d}r}=-\frac{6\eta\dot m}{\pi\rho_ve_0^3R^2}\,r$$

L'intégration avec $p(R)=p_a$ donne

$$\boxed{p(r)=p_a+\frac{3\eta\dot m}{\pi\rho_ve_0^3}\left(1-\frac{r^2}{R^2}\right)}$$

> [!METHODE]
> En intégrant directement l'équation de pression, une constante non nulle dans $r p'(r)$ donnerait un terme logarithmique. La régularité du champ à l'axe élimine ce terme. Le bilan en débit permet d'imposer cette condition dès la première intégration.

### Q2.s

> [!INDICATION]
> Écrire l'équilibre vertical de la goutte entière puis intégrer la surpression avec l'aire d'un anneau.

#### Solution

Sur le palet, la surpression du film intégrée sur le disque compense le poids. La pression atmosphérique, commune à l'extérieur, se retranche. En notant $A=p(0)-p_a$,

$$2\pi A\int_0^R\left(1-\frac{r^2}{R^2}\right)r\,\mathrm{d}r=\frac{A\pi R^2}{2}$$

Le poids vaut $\rho_l\pi R^2h_eg$. Avec $h_e=2\ell_c$,

$$\boxed{p(0)=p_a+4\rho_lg\ell_c}$$

La pression moyenne excédentaire est la moitié de la surpression centrale.

> [!PIEGE]
> La surpression du centre ne représente pas celle des autres points du film. La force est l'intégrale de la surpression et correspond à sa valeur moyenne multipliée par l'aire. L'écart entre le centre et la moyenne vient du profil parabolique.

### Q2.t

> [!INDICATION]
> Mettre en regard la surpression qui soutient la goutte et celle que produit l'écoulement. Remplacer au bon moment le débit évaporé par la loi thermique.

#### Solution

On identifie la surpression centrale calculée à partir de l'écoulement à celle requise pour soutenir la goutte. Avec le débit de vaporisation de Q2.e,

$$4\rho_lg\ell_c=\frac{3\eta\lambda\Delta T R^2}{L\rho_v e_0^4}$$

$$\boxed{e_0=R^{1/2}\left(\frac{3\eta\lambda\Delta T}{4\rho_lg\ell_c L\rho_v}\right)^{1/4}}$$

À un coefficient près, on retrouve l'équation (11). Pour les données de Q2.e,

$$e_0\simeq 1\times 10^{-4}\ \mathrm{m}$$

La valeur concorde avec l'ordre de grandeur optique de Q1.f.

> [!METHODE]
> Le débit dû à la conduction apporte un facteur inverse de l'épaisseur et le profil de Poiseuille en apporte trois. Cette combinaison explique la faible sensibilité de l'épaisseur aux coefficients et aux paramètres qui figurent sous la racine quatrième.

### 2.3 — Évolution du rayon de la goutte

### Q2.u

> [!INDICATION]
> Écrire la masse liquide en fonction du volume et préciser quelle grandeur géométrique varie au cours du temps.

#### Solution

En conservant la forme de palet d'épaisseur $2\ell_c$,

$$M_l(t)=2\pi\rho_l\ell_cR(t)^2$$

$$\boxed{\frac{\mathrm{d}M_l}{\mathrm{d}t}=4\pi\rho_l\ell_c R\dot R}$$

Le débit positif de vapeur est $\dot m=-\mathrm{d}m/\mathrm{d}t$ dans la convention de Q2.e.

### Q2.v

> [!INDICATION]
> Éliminer l'épaisseur par la loi obtenue en Q2.t, puis traduire la perte de masse en variation du rayon.

#### Solution

Posons $e_0(R)=C\sqrt R$, où $C$ est le facteur entre parenthèses de Q2.t élevé à la puissance $1/4$. La vitesse de perte de masse par conduction vérifie

$$-4\pi\rho_l\ell_c R\dot R=\frac{\pi\lambda\Delta T}{LC}R^{3/2}$$

$$\boxed{\frac{\dot R}{\sqrt R}=-\alpha}$$

$$\boxed{\alpha=\frac{\lambda\Delta T}{4\rho_l\ell_c LC}}$$

### Q2.w

> [!INDICATION]
> Reconnaître une dérivée simple dans le quotient qui contient $\dot R$. Déterminer la date où la grandeur intégrée s'annule.

#### Solution

Comme $\mathrm{d}\sqrt R/\mathrm{d}t=\dot R/(2\sqrt R)$, l'équation s'intègre avec $R(0)=R_0$.

$$\sqrt{R(t)}=\sqrt{R_0}-\frac{\alpha t}{2}$$

$$\boxed{R(t)=R_0\left(1-\frac{t}{\tau}\right)^2}$$

Cette expression vaut pour $0\le t\le\tau$, avec

$$\tau=\frac{2\sqrt{R_0}}{\alpha}$$

$$\boxed{\tau=\frac{8\rho_l\ell_c Le_0(R_0)}{\lambda\Delta T}}$$

Pour $R_0=10\ \mathrm{mm}$ et $T_p=300\,{}^\circ\mathrm{C}$,

$$\tau\simeq 1\times10^3\ \mathrm{s}$$

À même épaisseur initiale, $\tau=4\tau_{\mathrm{est}}$. Le débit de vaporisation baisse avec le rayon, alors que Q2.e le maintenait constant dans l'estimation de durée.

> [!METHODE]
> Au cours de la vie de la goutte, la masse décroît comme la quatrième puissance de $1-t/\tau$. La pente de cette loi à l'origine explique le facteur quatre entre la durée intégrée et l'extrapolation fondée sur la tangente initiale de la masse.

### Q2.x

> [!INDICATION]
> Repérer à quel rayon les données s'écartent des courbes. Comparer cette taille à la longueur qui gouverne la déformation par pesanteur.

#### Solution

La figure 4 du PDF montre une décroissance initialement bien reproduite par les courbes de la loi quadratique. À $380\,{}^\circ\mathrm{C}$, elle est plus rapide qu'à $300\,{}^\circ\mathrm{C}$, conformément à $\tau\propto(\Delta T)^{-3/4}$.

En fin de vie, les points se situent sous les courbes et l'évaporation s'achève plus tôt que ne le suggère leur prolongement. Le rayon s'annule vers $5\times10^2\ \mathrm{s}$ à $300\,{}^\circ\mathrm{C}$. À $380\,{}^\circ\mathrm{C}$, on lit une durée d'environ $4\times10^2\ \mathrm{s}$.

À un rayon de quelques millimètres, du même ordre que $\ell_c$, la tension superficielle arrondit la goutte. Le volume varie alors approximativement comme $R^3$ et l'étendue de la zone d'échange sous la goutte change. L'hypothèse d'un palet d'épaisseur constante, d'où provient la loi quadratique avec pente finale nulle, cesse d'être valable. L'accord initial avec des courbes de cette forme est distinct de la prédiction absolue de durée de Q2.w.

> [!METHODE]
> Une bonne description de la première partie de la courbe teste les hypothèses dans le régime où elles ont été établies. En fin de vie, le rapport entre taille et longueur capillaire change et la géométrie d'échange doit être revue en même temps que la relation entre masse et rayon.

## 3 — Goutte d'oxygène en caléfaction

On suit une goutte quasi sphérique sur un plan horizontal et on prend sa masse constante. La conservation de l'énergie et du moment cinétique permet de lire les mouvements radiaux sur un diagramme à une dimension.

### Q3.a

> [!INDICATION]
> Écrire l'énergie totale comme une intégrale sur le liquide. Utiliser la hiérarchie d'échelles fournie.

#### Solution

Si le champ est presque uniforme à l'échelle de la goutte, on multiplie sa densité d'énergie magnétique par le volume $\Omega$, qui vaut $4\pi R^3/3$ dans l'approximation sphérique.

$$\boxed{E_{\mathrm{mag}}=-\frac{\chi\Omega}{2\mu_0}B^2}$$

### Q3.b

> [!INDICATION]
> Relier la force au gradient de l'énergie. Regarder dans quel sens l'énergie diminue.

#### Solution

Pour une susceptibilité et un volume constants, la force dérive de l'énergie précédente.

$$\boxed{\vec F_{\mathrm{mag}}=\frac{\chi\Omega}{2\mu_0}\vec\nabla(B^2)}$$

Comme $\chi>0$, la goutte est attirée vers les régions de champ plus intense. Dans le modèle de champ décroissant avec la distance à l'axe, la composante horizontale est dirigée vers l'axe de l'aimant.

> [!METHODE]
> L'énergie dépend de l'intensité du champ au carré. Le signe du champ vertical n'inverse donc pas le sens de l'attraction lorsque l'on retourne l'aimant.

### Q3.c

> [!INDICATION]
> Situer la goutte par rapport à l'axe d'un dipôle vertical dans la limite des grandes distances horizontales.

#### Solution

L'équation (15) est le champ d'un dipôle de moment $M\vec e_z$ dans son plan équatorial. Le signe moins traduit un champ opposé au moment dipolaire dans ce plan. La dépendance $r^{-3}$ est caractéristique du champ lointain dipolaire. À la surface de la plaque, cette approximation suppose que la distance horizontale $r$ soit grande devant la taille de l'aimant et sa profondeur sous la plaque. La divergence en $r=0$ traduit la limite de cette approximation.

### Q3.d

> [!INDICATION]
> Insérer l'expression du champ dans l'énergie calculée pour la goutte entière.

#### Solution

Le carré du champ de l'équation (15) dans l'expression de Q3.a donne

$$\boxed{E_{\mathrm{mag}}(r)=-\frac{\chi\Omega\mu_0 M^2}{32\pi^2r^6}}$$

### Q3.e

> [!INDICATION]
> Comparer les limites des deux expressions près de l'axe et à grande distance. Quelle longueur physique était négligée dans le modèle lointain ?

#### Solution

L'aimant réel a une taille finie et son centre est à distance non nulle de la goutte même lorsque celle-ci passe à sa verticale. Le champ à cet endroit reste fini et le champ sur la plaque s'écarte du champ équatorial idéal. La formule proposée décrit une profondeur centrale finie $E_0$ et une transition sur l'échelle $r_0$. Pour $r\gg r_0$,

$$E_{\mathrm{mag}}(r)\sim-\frac{E_0r_0^6}{r^6}$$

Si on raccorde le modèle à Q3.d au loin, on identifie

$$\boxed{E_0r_0^6=\frac{\chi\Omega\mu_0M^2}{32\pi^2}}$$

### Q3.f

> [!INDICATION]
> Écrire en coordonnées polaires la norme de la vitesse. Examiner ensuite la limite du potentiel loin de l'aimant.

#### Solution

Pour le mouvement dans le plan, on choisit l'origine de l'énergie potentielle à l'infini et on omet la constante de pesanteur. À rayon quelconque,

$$\boxed{E_m=\frac{m}{2}\left(\dot r^2+r^2\dot\theta^2\right)-\frac{E_0}{1+(r/r_0)^6}}$$

L'énergie magnétique tend vers zéro au lancement à l'infini.

$$\boxed{E_m=\frac12 mV_0^2}$$

### Q3.g

> [!INDICATION]
> Classer les forces selon leur travail ou leur potentiel. Identifier l'effet du coussin de vapeur sur la dissipation.

#### Solution

Le film de vapeur réduit le frottement sur le support et la durée du mouvement permet de tenir la masse pour constante. La pesanteur et la réaction verticale du support ne travaillent pas pour le déplacement horizontal. La force magnétique dérive d'un potentiel statique. **L'énergie mécanique du mouvement dans le plan est donc approximativement conservée.**

> [!METHODE]
> La conservation est celle du modèle mécanique sans frottement dans le plan. Une faible dissipation peut être sensible près d'une trajectoire limite si la goutte séjourne longtemps autour de l'aimant.

### Q3.h

> [!INDICATION]
> Appliquer le théorème du moment cinétique projeté sur l'axe de l'aimant.

> [!INDICATION]
> À grande distance, exprimer le bras de levier à l'aide de la droite de lancement.

#### Solution

La composante horizontale de la force magnétique est centrale. Le poids et la réaction n'exercent aucun moment selon l'axe vertical. La composante axiale $J_z$ du moment cinétique de la translation est donc conservée. Initialement, le bras de levier de la quantité de mouvement est $b$.

$$|J_z|=mbV_0$$

Par symétrie, on peut considérer le côté de lancement pour lequel $J_z\ge 0$. Dans ce cas,

$$\boxed{mr^2\dot\theta=mbV_0}$$

### Q3.i

> [!INDICATION]
> Utiliser la constante de mouvement relative à l'angle pour éliminer la vitesse tangentielle de l'énergie.

#### Solution

On élimine la vitesse angulaire de l'énergie en utilisant la constante $J_z$. Le mouvement radial vérifie

$$E_m=\frac12m\dot r^2+U(r)$$

où $U$ désigne le potentiel effectif $E_{p\mathrm{eff}}$ demandé.

$$\boxed{U(r)=\frac{mb^2V_0^2}{2r^2}+E_{\mathrm{mag}}(r)}$$

Les rayons accessibles satisfont $U(r)\le E_m$.

> [!METHODE]
> À moment cinétique fixé, l'énergie cinétique de rotation est une fonction du rayon. C'est le terme centrifuge du potentiel effectif. La droite d'énergie sépare ensuite les intervalles permis des intervalles inaccessibles.

### Q3.j

> [!INDICATION]
> Comparer les deux termes du potentiel à petit et à grand rayon.

> [!INDICATION]
> Pour les rayons intermédiaires, chercher à quelles valeurs de $b$ la dérivée peut s'annuler.

#### Solution

Pour $b>0$, le terme centrifuge domine près du centre, où $U$ tend vers $+\infty$. Il domine également au loin, où $U$ tend vers zéro par valeurs positives. Entre les deux, l'attraction magnétique peut former un puits. Pour le vérifier, posons $x=r/r_0$ et $k=mb^2V_0^2/(2E_0r_0^2)$.

$$\frac{U}{E_0}=\frac{k}{x^2}-\frac{1}{1+x^6}$$

$$\frac{\mathrm{d}U}{\mathrm{d}r}=\frac{2E_0}{r_0x^3}\left(F(x)-k\right)$$

$$F(x)=\frac{3x^8}{(1+x^6)^2}$$

La dérivée de $F$ est du signe de $2-x^6$. La fonction part de zéro, atteint son maximum en $x_*=2^{1/6}$, puis décroît vers zéro.

$$k_*=F(x_*)$$

$$k_*=\frac{2^{4/3}}{3}$$

Soit $b^*$ le paramètre d'impact correspondant à $k_*$. La figure 6 montre les trois régimes suivants.

- Pour $0<b<b^*$, le potentiel présente un **minimum intérieur $r_1$** puis un **maximum extérieur $r_2$**.
- Pour $b=b^*$, les deux extrema fusionnent en un point d'inflexion horizontal.
- Pour $b>b^*$, le potentiel est strictement décroissant.

Pour $b=0$, le terme centrifuge disparaît et le potentiel magnétique seul croît vers zéro.

> [!METHODE]
> Le terme centrifuge croît avec $b^2$ à tout rayon fixé. On peut aussi représenter $F(x)$ et la droite horizontale de hauteur $k$. Deux intersections correspondent aux deux extrema, et la tangence correspond à leur disparition. Le maximum de $F$ est atteint là où la dérivée suivante s'annule.
>
> $$F'(x)=\frac{12x^7(2-x^6)}{(1+x^6)^3}$$

### Q3.k

> [!INDICATION]
> Sur la figure, imaginer une droite horizontale à l'énergie initiale et partir de la branche accessible à grande distance.

> [!INDICATION]
> Refaire la lecture pour un départ placé directement près du minimum.

#### Solution

Depuis l'infini, l'énergie positive $E_m=mV_0^2/2$ est conservée. Si elle est inférieure au maximum extérieur, la goutte rebrousse chemin à l'extérieur de la barrière. Si elle est supérieure, la goutte traverse la barrière dans les deux sens après le rebroussement interne pour $b>0$. En l'absence de point stationnaire, elle repart également. Pour $b=0$, le mouvement incident passe radialement par le centre dans le modèle régularisé et ressort de l'autre côté.

Il n'y a donc **aucune capture dans le puits depuis l'infini**. Lorsque le niveau d'énergie coïncide exactement avec celui du maximum extérieur, la trajectoire entrante s'approche asymptotiquement de l'orbite circulaire instable. Elle vient de l'infini et reste au voisinage du cercle dans le futur. Un arrêt radial asymptotique est également possible au point stationnaire dégénéré si son énergie coïncide avec celle du lancement.

D'autres conditions initiales permettent des états liés. Pour un moment cinétique donnant un puits, un départ dans sa composante accessible et une énergie $U(r_1)\le E_m<U(r_2)$ confinent le rayon. Au niveau exact du sommet, l'orbite circulaire au sommet et les séparatrices du côté intérieur sont aussi bornées. Pour un moment cinétique nul, une énergie négative permet un mouvement radial borné sur une droite.

> [!METHODE]
> Pour décider si le rayon est confiné, il faut suivre la composante accessible qui contient l'état initial. Une autre composante peut exister au même niveau d'énergie et rester séparée par une région interdite. Pour une trajectoire issue de l'infini, l'approche asymptotique d'un cercle demande un réglage exact du niveau.

### Q3.l

> [!INDICATION]
> Chercher à quelles conditions une goutte peut conserver un rayon constant. Tester ensuite sa réponse à un petit déplacement radial.

#### Solution

Pour décrire un cercle de rayon $r_c>0$, la goutte doit avoir une vitesse radiale nulle et une accélération radiale effective nulle.

$$U'(r_c)=0$$

Ce mouvement nécessite l'énergie $E_m=U(r_c)$. Sa vitesse angulaire vaut $J_z/(mr_c^2)$. Pour $0<b<b^*$, la figure 6 donne **un cercle stable au minimum $r_1$** et **un cercle instable au maximum $r_2$**.

À vitesse incidente fixée, $r_1$ croît et $r_2$ décroît quand $b$ augmente. Au seuil $b^*$, les deux rayons se confondent en un cercle dégénéré et instable.

$$r_*=2^{1/6}r_0$$

Pour $b>b^*$, il n'existe plus de rayon stationnaire. Pour $b=0$, le mouvement est radial et il n'existe aucun cercle de rayon positif.

> [!METHODE]
> **Rappel de cours.** Un point de rebroussement satisfait $\dot r=0$ pendant un instant. Pour avoir un cercle, il faut aussi que la force radiale effective soit nulle. Au minimum, de petites perturbations restent confinées près du rayon d'équilibre. Au maximum ou à l'inflexion horizontale de la figure, des perturbations peuvent emmener la goutte loin du rayon circulaire.

### Q3.m

> [!INDICATION]
> Repérer où le mouvement radial devient lent sur un intervalle alors que la composante tangentielle reste appréciable.

#### Solution

Dans le régime où le potentiel présente une barrière, une trajectoire qui repart après plusieurs tours a une énergie proche du niveau du maximum extérieur. Graphiquement, on lit le rayon recherché **près de l'abscisse $r_2$ du sommet extérieur**, là où la droite horizontale $E_m$ passe près de la tangence. Si l'énergie est juste sous le sommet, le point de rebroussement extérieur est lui-même proche de $r_2$.

$$|\dot r|=\sqrt{\frac{2}{m}\bigl(E_m-U(r)\bigr)}$$

Le mouvement radial y est lent, alors que la vitesse angulaire $J_z/(mr^2)$ reste non nulle. La goutte accumule une rotation importante avant de repartir. Au niveau exact du sommet, elle s'approche indéfiniment du cercle dans le modèle conservatif.

> [!METHODE]
> Près du sommet, le potentiel varie peu avec le rayon. Si le niveau d'énergie le frôle, la vitesse radiale est faible sur cette zone et le temps passé à son voisinage augmente. À l'approche d'un simple point de rebroussement loin du sommet, une pente non nulle provoque un demi-tour sans ce séjour prolongé.

## Bilan

- **Énergie de forme.** Fixer d'abord la contrainte de volume et comparer les surfaces avant de dériver. La longueur capillaire indique aussi quand le modèle géométrique doit changer.
- **Diffraction.** Intégrer les amplitudes, puis prendre le module carré. Sur une image, repérer le centre, l'échelle et les extinctions avant d'associer une distance à la formule.
- **Film mince.** Comparer les longueurs sur lesquelles varient les champs. Les bilans de chaleur et de masse sont complémentaires. Le premier donne la production de vapeur et le second fixe le débit qui traverse chaque cylindre.
- **Équilibre et évolution.** Intégrer la surpression sur le disque avant de l'identifier au poids. Distinguer une estimation à débit initial constant d'une durée obtenue en intégrant un débit qui varie.
- **Mouvement central.** Construire le potentiel effectif à moment cinétique fixé. Pour une énergie donnée, suivre la composante des rayons autorisés qui contient le départ. Lire la stabilité des cercles à partir des extrema et le séjour près d'un cercle instable à partir de la vitesse radiale.
