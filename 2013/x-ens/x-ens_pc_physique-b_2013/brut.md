# X-ENS PC — Physique B 2013 · Corrigé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | GPT-6.2 Sol | ultra · standard | non renseignée | — |

## Présentation du sujet

Cette épreuve de quatre heures, sans calculatrice, étudie l'effet Leidenfrost. Elle détermine d'abord la forme de la goutte et mesure l'épaisseur de son film de vapeur par diffraction. Un modèle de conduction et d'écoulement visqueux relie ensuite cette épaisseur à la durée d'évaporation. La dernière partie étudie le mouvement d'une goutte d'oxygène liquide au voisinage d'un aimant. Les applications numériques sont données à un chiffre significatif.

## 1 — Quelques résultats préliminaires

### 1.1 — Forme de la goutte

### Q1.a

#### Solution

L'énergie surfacique est une énergie par unité d'aire.

$$\boxed{[\gamma]=\mathsf{M}\,\mathsf{T}^{-2}}$$

L'unité SI est le joule par mètre carré, équivalent au newton par mètre. En assimilant la goutte à un cylindre de volume $\Omega$, on trouve

$$\Sigma=2\pi R^2+2\pi Rh$$

$$\boxed{E_s=2\gamma\frac{\Omega}{h}+2\gamma\sqrt{\pi\Omega h}}$$

La contribution de la tranche est plus petite que celle des deux faces d'un facteur $h/R$.

### Q1.b

#### Solution

Avec l'origine de l'énergie de pesanteur au niveau de la face inférieure du palet, son centre de masse est à l'altitude $h/2$. La masse de liquide vaut $\rho_l\Omega$.

$$\boxed{E_g=\frac{\rho_l\Omega gh}{2}}$$

En prenant la plaque pour référence, on ajoute le terme constant $\rho_l\Omega ge_0$ à épaisseur de film fixée.

### Q1.c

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

### 1.2 — Mesure optique de l'épaisseur du film de vapeur

### Q1.d

#### Solution

Le passage étroit entre le liquide et la plaque diffracte la lumière du laser. La petite dimension de l'ouverture est verticale. Le faisceau s'étale donc surtout selon la verticale, avec un maximum central et des franges secondaires séparées par des extinctions. La plaque masque la partie basse du motif.

### Q1.e

#### Solution

Soit $y$ le déplacement vertical sur l'écran par rapport à la direction incidente et $\theta$ l'angle d'observation. L'approximation de Fraunhofer revient à sommer les amplitudes issues de l'ouverture, supposée éclairée uniformément. Pour une ordonnée $\zeta$ mesurée depuis le milieu de l'ouverture,

$$\frac{A(\theta)}{A(0)}=\frac{1}{e_0}\int_{-e_0/2}^{e_0/2}\exp\!\left(-\mathrm{i}\frac{2\pi\zeta\sin\theta}{\lambda_L}\right)\mathrm{d}\zeta$$

En posant $u=\pi e_0\sin\theta/\lambda_L$ et en prenant le module au carré, on obtient

$$\frac{I(\theta)}{I(0)}=\left(\frac{\sin u}{u}\right)^2$$

Aux petits angles, $\sin\theta\simeq y/X$. Sur la partie visible de l'écran,

$$\boxed{I(y)\simeq I(0)\left[\frac{\sin\!\left(\pi e_0y/(\lambda_LX)\right)}{\pi e_0y/(\lambda_LX)}\right]^2}$$

La valeur en $y=0$ est obtenue par continuité.

### Q1.f

#### Solution

La distance $\delta$ séparant deux extinctions successives du même côté du centre vaut $\lambda_L X/e_0$. La flèche de la figure 2b, comparée au segment de $10\ \mathrm{mm}$ dans le PDF, donne $\delta\simeq 3\ \mathrm{mm}$.

$$e_0\simeq\frac{\lambda_LX}{\delta}$$

$$\boxed{e_0\simeq 1\times10^{-4}\ \mathrm{m}}$$

Le nombre de Fresnel $e_0^2/(\lambda_L X)$ est de l'ordre de $3\times10^{-2}$, ce qui justifie le régime de Fraunhofer.

### Q1.g

#### Solution

Une **imagerie latérale avec une optique grossissante et un étalonnage** permet de mesurer la distance entre les deux surfaces dans leur plan de coupe apparent. Sous un substrat transparent, une **mesure interférométrique en réflexion** peut exploiter les faisceaux réfléchis par les deux limites du film. Une mesure spectrale ou un étalonnage permet de lever l'ambiguïté sur l'ordre d'interférence.

## 2 — Temps de vie

### 2.1 — Transfert thermique

### Q2.a

#### Solution

Sous la goutte et loin du bord, la plaque et le liquide imposent des températures uniformes à deux plans distants de $e_0$. Les effets latéraux touchent surtout le voisinage de la périphérie. Comme $e_0\ll R$, le modèle de conduction prend **$T=T(z)$** dans la zone qui fournit l'essentiel du flux.

### Q2.b

#### Solution

On oriente $z$ de la plaque vers la goutte et on note $j_q$ le flux thermique surfacique selon $+z$. En régime stationnaire, sans production volumique, le flux entrant dans une tranche de section $S$ égale le flux sortant.

$$S j_q(z)=S j_q(z+\mathrm{d}z)$$

$$j_q(z)=-\lambda\frac{\mathrm{d}T}{\mathrm{d}z}$$

La conductivité étant prise constante, il vient

$$\boxed{\frac{\mathrm{d}^2T}{\mathrm{d}z^2}=0}$$

### Q2.c

#### Solution

Le liquide qui s'évapore au contact de sa vapeur est à la température de saturation, soit environ $100\,{}^\circ\mathrm{C}$ à la pression voisine de la pression atmosphérique. Les conditions $T(0)=T_p$ et $T(e_0)=T_e$ fixent le profil affine.

$$\boxed{T(z)=T_p-\frac{T_p-T_e}{e_0}\,z}$$

### Q2.d

#### Solution

Avec $\Delta T=T_p-T_e>0$, le flux est dirigé de la plaque vers la goutte.

$$j_q=\frac{\lambda\Delta T}{e_0}$$

Sur l'aire $\pi R^2$, la puissance thermique reçue vaut

$$\boxed{\Phi=\frac{\lambda\Delta T}{e_0}\,\pi R^2}$$

### Q2.e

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

### 2.2 — Écoulement de la vapeur

### Q2.f

#### Solution

Dans Navier–Stokes, le membre de gauche est la masse volumique multipliée par l'accélération d'une particule fluide. Le terme $\rho\partial_t\vec v$ décrit la variation locale à position fixe. Le terme $\rho(\vec v\cdot\vec\nabla)\vec v$ décrit l'accélération liée au déplacement de la particule dans le champ de vitesse.

Les forces par unité de volume sont le poids $\rho\vec g$, la résultante des forces de pression $-\vec\nabla p$ et la force visqueuse $\eta\Delta\vec v$.

### Q2.g

#### Solution

Le montage et ses conditions aux limites sont invariants par réflexion dans tout plan contenant l'axe vertical. Dans le plan d'une telle réflexion, $v_\theta$ changerait de signe. Le champ compatible avec cette symétrie vérifie **$v_\theta=0$**. Les parois immobiles et la production de vapeur normale à l'interface n'imposent aucune rotation.

### Q2.h

#### Solution

Pour $v_\theta=0$, l'incompressibilité donne

$$\frac{1}{r}\frac{\partial(rv_r)}{\partial r}+\frac{\partial v_z}{\partial z}=0$$

On note $V$ et $W$ les échelles des vitesses radiale et verticale. Les deux termes sont d'ordres $V/R$ et $W/e_0$.

$$\boxed{\frac{W}{V}\sim\frac{e_0}{R}}$$

Comme $e_0\ll R$, la composante radiale domine à l'échelle du film. La composante verticale est indispensable au bilan de masse qui traduit l'alimentation du film par évaporation.

### Q2.i

#### Solution

Sur une durée de vie typique $\tau_{\mathrm{vie}}$, le volume de vapeur produit est de l'ordre de la masse initiale divisée par $\rho_v$. Avec un débit de sortie d'ordre $2\pi Re_0V$,

$$2\pi Re_0V\sim\frac{\rho_l\pi R^2h_e}{\rho_v\tau_{\mathrm{vie}}}$$

$$V\sim\frac{\rho_l Rh_e}{2\rho_v e_0\tau_{\mathrm{vie}}}$$

Pour $R\sim 1\ \mathrm{cm}$, $e_0\sim 100\ \mathrm{\mu m}$ et une durée de quelques minutes, la vitesse est **de l'ordre du mètre par seconde**. On obtient typiquement $2\ \mathrm{m\,s^{-1}}$ avec $\tau_{\mathrm{vie}}\sim 200\ \mathrm{s}$.

### Q2.j

#### Solution

En régime stationnaire, dans la composante radiale, l'accélération advective est

$$(\vec v\cdot\vec\nabla)v_r=v_r\frac{\partial v_r}{\partial r}+v_z\frac{\partial v_r}{\partial z}$$

Le premier terme est d'ordre $V^2/R$. Le second est d'ordre $WV/e_0$, également $V^2/R$ d'après Q2.h.

$$\boxed{\left|\rho_v(\vec v\cdot\vec\nabla)\vec v\right|\sim\frac{\rho_v V^2}{R}}$$

### Q2.k

#### Solution

Le profil radial varie transversalement entre les deux parois distantes de $e_0$. La dérivée seconde transverse est de l'ordre de $V/e_0^2$, tandis que les termes comportant des variations radiales sont d'ordre $V/R^2$. Le terme visqueux est donc dominé par la diffusion transverse de quantité de mouvement.

$$\boxed{|\eta\Delta\vec v|\sim\frac{\eta V}{e_0^2}}$$

### Q2.l

#### Solution

Le nombre de Reynolds compare l'inertie à la viscosité. Avec les échelles du film, le rapport pertinent est

$$\boxed{\mathrm{Re}_{\mathrm{film}}\sim\frac{\rho_vVe_0^2}{\eta R}}$$

$$\mathrm{Re}_{\mathrm{film}}\sim 10^{-1}$$

L'inertie stationnaire est secondaire. Le poids de la vapeur est vertical et le gradient hydrostatique correspondant ne produit qu'une variation $\rho_vge_0$ de l'ordre de $6\times10^{-4}\ \mathrm{Pa}$ sur l'épaisseur, contre une surpression de soutien de l'ordre de $10^2\ \mathrm{Pa}$.

On peut incorporer le poids dans la pression réduite $p+\rho_vgz$, assimilée ensuite à $p$ à l'ordre retenu. L'équation de Stokes s'écrit

$$\boxed{\vec\nabla p=\eta\Delta\vec v}$$

### Q2.m

#### Solution

La géométrie, la masse injectée par unité d'aire et la condition de pression à la périphérie sont indépendantes de l'azimut. L'écoulement de Stokes est **axisymétrique**. Les composantes de la vitesse dans la base cylindrique ne dépendent donc pas de $\theta$.

### Q2.n

#### Solution

Pour un champ axisymétrique sans composante orthoradiale, la projection radiale du laplacien vectoriel vaut

$$(\Delta\vec v)_r=\frac{\partial^2v_r}{\partial z^2}+\frac{1}{r}\frac{\partial}{\partial r}\left(r\frac{\partial v_r}{\partial r}\right)-\frac{v_r}{r^2}$$

Les deux termes radiaux sont d'ordre $V/R^2$ à l'échelle du film et la dérivée selon $z$ d'ordre $V/e_0^2$. Le champ est régulier à l'axe. À l'ordre dominant, la projection radiale de Stokes donne

$$\boxed{\frac{\partial p}{\partial r}=\eta\frac{\partial^2v_r}{\partial z^2}}$$

### Q2.o

#### Solution

Le gradient de pression est indépendant de $z$. Les deux intégrations par rapport à $z$ donnent un profil quadratique. On applique le non-glissement tangentiel aux parois immobiles, $v_r(r,0)=0$ et $v_r(r,e_0)=0$.

$$\boxed{v_r(r,z)=-\frac{1}{2\eta}\frac{\mathrm{d}p}{\mathrm{d}r}\,z(e_0-z)}$$

Le débit est vers l'extérieur lorsque $p$ décroît avec $r$.

### Q2.p

#### Solution

Le débit sortant traverse le cylindre de rayon $r$ et de hauteur $e_0$.

$$Q(r)=2\pi r\int_0^{e_0}v_r(r,z)\,\mathrm{d}z$$

$$\int_0^{e_0}z(e_0-z)\,\mathrm{d}z=\frac{e_0^3}{6}$$

$$\boxed{Q(r)=-\frac{\pi re_0^3}{6\eta}\frac{\mathrm{d}p}{\mathrm{d}r}}$$

### Q2.q

#### Solution

La production volumique totale sous la goutte est $\dot m/\rho_v$. Comme elle est uniforme sur le disque,

$$\boxed{j_v=\frac{\dot m}{\rho_v\pi R^2}}$$

Le débit gagné entre les cylindres de rayons $r$ et $r+\mathrm{d}r$ provient de l'anneau de surface $2\pi r\,\mathrm{d}r$.

$$\boxed{\frac{\mathrm{d}Q}{\mathrm{d}r}=\frac{2\dot m}{\rho_vR^2}\,r}$$

En substituant le résultat de Q2.p,

$$\boxed{\frac{1}{r}\frac{\mathrm{d}}{\mathrm{d}r}\left(r\frac{\mathrm{d}p}{\mathrm{d}r}\right)=-\frac{12\eta\dot m}{\pi\rho_ve_0^3R^2}}$$

### Q2.r

#### Solution

À l'axe $Q(0)=0$. L'intégration du bilan de Q2.q donne

$$Q(r)=\frac{\dot m}{\rho_v}\frac{r^2}{R^2}$$

En utilisant la relation débit–pression,

$$\frac{\mathrm{d}p}{\mathrm{d}r}=-\frac{6\eta\dot m}{\pi\rho_ve_0^3R^2}\,r$$

L'intégration avec $p(R)=p_a$ donne

$$\boxed{p(r)=p_a+\frac{3\eta\dot m}{\pi\rho_ve_0^3}\left(1-\frac{r^2}{R^2}\right)}$$

### Q2.s

#### Solution

Sur le palet, la surpression du film intégrée sur le disque compense le poids. La pression atmosphérique, commune à l'extérieur, se retranche. En notant $A=p(0)-p_a$,

$$2\pi A\int_0^R\left(1-\frac{r^2}{R^2}\right)r\,\mathrm{d}r=\frac{A\pi R^2}{2}$$

Le poids vaut $\rho_l\pi R^2h_eg$. Avec $h_e=2\ell_c$,

$$\boxed{p(0)=p_a+4\rho_lg\ell_c}$$

La pression moyenne excédentaire est la moitié de la surpression centrale.

### Q2.t

#### Solution

On identifie la surpression centrale calculée à partir de l'écoulement à celle requise pour soutenir la goutte. Avec le débit de vaporisation de Q2.e,

$$4\rho_lg\ell_c=\frac{3\eta\lambda\Delta T R^2}{L\rho_v e_0^4}$$

$$\boxed{e_0=R^{1/2}\left(\frac{3\eta\lambda\Delta T}{4\rho_lg\ell_c L\rho_v}\right)^{1/4}}$$

À un coefficient près, on retrouve l'équation (11). Pour les données de Q2.e,

$$e_0\simeq 1\times 10^{-4}\ \mathrm{m}$$

La valeur concorde avec l'ordre de grandeur optique de Q1.f.

### 2.3 — Évolution du rayon de la goutte

### Q2.u

#### Solution

En conservant la forme de palet d'épaisseur $2\ell_c$,

$$M_l(t)=2\pi\rho_l\ell_cR(t)^2$$

$$\boxed{\frac{\mathrm{d}M_l}{\mathrm{d}t}=4\pi\rho_l\ell_c R\dot R}$$

Le débit positif de vapeur est $\dot m=-\mathrm{d}m/\mathrm{d}t$ dans la convention de Q2.e.

### Q2.v

#### Solution

Posons $e_0(R)=C\sqrt R$, où $C$ est le facteur entre parenthèses de Q2.t élevé à la puissance $1/4$. La vitesse de perte de masse par conduction vérifie

$$-4\pi\rho_l\ell_c R\dot R=\frac{\pi\lambda\Delta T}{LC}R^{3/2}$$

$$\boxed{\frac{\dot R}{\sqrt R}=-\alpha}$$

$$\boxed{\alpha=\frac{\lambda\Delta T}{4\rho_l\ell_c LC}}$$

### Q2.w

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

### Q2.x

#### Solution

La figure 4 du PDF montre une décroissance initialement bien reproduite par les courbes de la loi quadratique. À $380\,{}^\circ\mathrm{C}$, elle est plus rapide qu'à $300\,{}^\circ\mathrm{C}$, conformément à $\tau\propto(\Delta T)^{-3/4}$.

En fin de vie, les points se situent sous les courbes et l'évaporation s'achève plus tôt que ne le suggère leur prolongement. Le rayon s'annule vers $5\times10^2\ \mathrm{s}$ à $300\,{}^\circ\mathrm{C}$. À $380\,{}^\circ\mathrm{C}$, on lit une durée d'environ $4\times10^2\ \mathrm{s}$.

À un rayon de quelques millimètres, du même ordre que $\ell_c$, la tension superficielle arrondit la goutte. Le volume varie alors approximativement comme $R^3$ et l'étendue de la zone d'échange sous la goutte change. L'hypothèse d'un palet d'épaisseur constante, d'où provient la loi quadratique avec pente finale nulle, cesse d'être valable. L'accord initial avec des courbes de cette forme est distinct de la prédiction absolue de durée de Q2.w.

## 3 — Goutte d'oxygène en caléfaction

### Q3.a

#### Solution

Si le champ est presque uniforme à l'échelle de la goutte, on multiplie sa densité d'énergie magnétique par le volume $\Omega$, qui vaut $4\pi R^3/3$ dans l'approximation sphérique.

$$\boxed{E_{\mathrm{mag}}=-\frac{\chi\Omega}{2\mu_0}B^2}$$

### Q3.b

#### Solution

Pour une susceptibilité et un volume constants, la force dérive de l'énergie précédente.

$$\boxed{\vec F_{\mathrm{mag}}=\frac{\chi\Omega}{2\mu_0}\vec\nabla(B^2)}$$

Comme $\chi>0$, la goutte est attirée vers les régions de champ plus intense. Dans le modèle de champ décroissant avec la distance à l'axe, la composante horizontale est dirigée vers l'axe de l'aimant.

### Q3.c

#### Solution

L'équation (15) est le champ d'un dipôle de moment $M\vec e_z$ dans son plan équatorial. Le signe moins traduit un champ opposé au moment dipolaire dans ce plan. La dépendance $r^{-3}$ est caractéristique du champ lointain dipolaire. À la surface de la plaque, cette approximation suppose que la distance horizontale $r$ soit grande devant la taille de l'aimant et sa profondeur sous la plaque. La divergence en $r=0$ traduit la limite de cette approximation.

### Q3.d

#### Solution

Le carré du champ de l'équation (15) dans l'expression de Q3.a donne

$$\boxed{E_{\mathrm{mag}}(r)=-\frac{\chi\Omega\mu_0 M^2}{32\pi^2r^6}}$$

### Q3.e

#### Solution

L'aimant réel a une taille finie et son centre est à distance non nulle de la goutte même lorsque celle-ci passe à sa verticale. Le champ à cet endroit reste fini et le champ sur la plaque s'écarte du champ équatorial idéal. La formule proposée décrit une profondeur centrale finie $E_0$ et une transition sur l'échelle $r_0$. Pour $r\gg r_0$,

$$E_{\mathrm{mag}}(r)\sim-\frac{E_0r_0^6}{r^6}$$

Si on raccorde le modèle à Q3.d au loin, on identifie

$$\boxed{E_0r_0^6=\frac{\chi\Omega\mu_0M^2}{32\pi^2}}$$

### Q3.f

#### Solution

Pour le mouvement dans le plan, on choisit l'origine de l'énergie potentielle à l'infini et on omet la constante de pesanteur. À rayon quelconque,

$$\boxed{E_m=\frac{m}{2}\left(\dot r^2+r^2\dot\theta^2\right)-\frac{E_0}{1+(r/r_0)^6}}$$

L'énergie magnétique tend vers zéro au lancement à l'infini.

$$\boxed{E_m=\frac12 mV_0^2}$$

### Q3.g

#### Solution

Le film de vapeur réduit le frottement sur le support et la durée du mouvement permet de tenir la masse pour constante. La pesanteur et la réaction verticale du support ne travaillent pas pour le déplacement horizontal. La force magnétique dérive d'un potentiel statique. **L'énergie mécanique du mouvement dans le plan est donc approximativement conservée.**

### Q3.h

#### Solution

La composante horizontale de la force magnétique est centrale. Le poids et la réaction n'exercent aucun moment selon l'axe vertical. La composante axiale $J_z$ du moment cinétique de la translation est donc conservée. Initialement, le bras de levier de la quantité de mouvement est $b$.

$$|J_z|=mbV_0$$

Par symétrie, on peut considérer le côté de lancement pour lequel $J_z\ge 0$. Dans ce cas,

$$\boxed{mr^2\dot\theta=mbV_0}$$

### Q3.i

#### Solution

On élimine la vitesse angulaire de l'énergie en utilisant la constante $J_z$. Le mouvement radial vérifie

$$E_m=\frac12m\dot r^2+U(r)$$

où $U$ désigne le potentiel effectif $E_{p\mathrm{eff}}$ demandé.

$$\boxed{U(r)=\frac{mb^2V_0^2}{2r^2}+E_{\mathrm{mag}}(r)}$$

Les rayons accessibles satisfont $U(r)\le E_m$.

### Q3.j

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

### Q3.k

#### Solution

Depuis l'infini, l'énergie positive $E_m=mV_0^2/2$ est conservée. Si elle est inférieure au maximum extérieur, la goutte rebrousse chemin à l'extérieur de la barrière. Si elle est supérieure, la goutte traverse la barrière dans les deux sens après le rebroussement interne pour $b>0$. En l'absence de point stationnaire, elle repart également. Pour $b=0$, le mouvement incident passe radialement par le centre dans le modèle régularisé et ressort de l'autre côté.

Il n'y a donc **aucune capture dans le puits depuis l'infini**. Lorsque le niveau d'énergie coïncide exactement avec celui du maximum extérieur, la trajectoire entrante s'approche asymptotiquement de l'orbite circulaire instable. Elle vient de l'infini et reste au voisinage du cercle dans le futur. Un arrêt radial asymptotique est également possible au point stationnaire dégénéré si son énergie coïncide avec celle du lancement.

D'autres conditions initiales permettent des états liés. Pour un moment cinétique donnant un puits, un départ dans sa composante accessible et une énergie $U(r_1)\le E_m<U(r_2)$ confinent le rayon. Au niveau exact du sommet, l'orbite circulaire au sommet et les séparatrices du côté intérieur sont aussi bornées. Pour un moment cinétique nul, une énergie négative permet un mouvement radial borné sur une droite.

### Q3.l

#### Solution

Pour décrire un cercle de rayon $r_c>0$, la goutte doit avoir une vitesse radiale nulle et une accélération radiale effective nulle.

$$U'(r_c)=0$$

Ce mouvement nécessite l'énergie $E_m=U(r_c)$. Sa vitesse angulaire vaut $J_z/(mr_c^2)$. Pour $0<b<b^*$, la figure 6 donne **un cercle stable au minimum $r_1$** et **un cercle instable au maximum $r_2$**.

À vitesse incidente fixée, $r_1$ croît et $r_2$ décroît quand $b$ augmente. Au seuil $b^*$, les deux rayons se confondent en un cercle dégénéré et instable.

$$r_*=2^{1/6}r_0$$

Pour $b>b^*$, il n'existe plus de rayon stationnaire. Pour $b=0$, le mouvement est radial et il n'existe aucun cercle de rayon positif.

### Q3.m

#### Solution

Dans le régime où le potentiel présente une barrière, une trajectoire qui repart après plusieurs tours a une énergie proche du niveau du maximum extérieur. Graphiquement, on lit le rayon recherché **près de l'abscisse $r_2$ du sommet extérieur**, là où la droite horizontale $E_m$ passe près de la tangence. Si l'énergie est juste sous le sommet, le point de rebroussement extérieur est lui-même proche de $r_2$.

$$|\dot r|=\sqrt{\frac{2}{m}\bigl(E_m-U(r)\bigr)}$$

Le mouvement radial y est lent, alors que la vitesse angulaire $J_z/(mr^2)$ reste non nulle. La goutte accumule une rotation importante avant de repartir. Au niveau exact du sommet, elle s'approche indéfiniment du cercle dans le modèle conservatif.

## Bilan

La compétition entre gravité et tension superficielle fixe $h_e=2\ell_c$. La diffraction et le couplage entre conduction et écoulement visqueux donnent la même échelle de film, de l'ordre de $100\ \mathrm{\mu m}$. Le modèle de palet conduit à une décroissance linéaire de $\sqrt R$ puis perd sa validité lorsque la goutte s'arrondit. Pour la goutte d'oxygène, le potentiel effectif distingue la diffusion depuis l'infini, les orbites confinées dans le puits et les passages lents près du cercle instable.
