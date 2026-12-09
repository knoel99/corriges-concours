# Centrale-Supélec PC — Physique 1 2021 · Corrigé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

**Rédaction** · GPT-6.2 Astra Max · vitesse non renseignée

## Présentation du sujet

L’épreuve dure 4 heures, calculatrice autorisée. Ses 41 questions portent sur la mesure interférentielle de l’épaisseur d’un film de savon, le transport de la vorticité, la formation d’un écoulement moyen sous excitation sinusoïdale et l’émission périodique de tourbillons derrière un obstacle.

## Partie I — Interféromètre de Michelson et épaisseur d’une lame de savon

**I.A — Interféromètre de Michelson**

### Q1
#### Solution

Au point d’incidence sur la séparatrice $L$, on construit les deux trajets suivants, en appliquant l’égalité des angles d’incidence et de réflexion à chaque réflexion :

| Voie | Premier passage sur $L$ | Miroir rencontré | Second passage sur $L$ |
|---|---|---|---|
| 1 | Réflexion vers le haut | $M_1$ | Transmission vers l’observation |
| 2 | Transmission vers la droite | $M_2$ | Réflexion vers l’observation |

On déplie la voie 2 par symétrie par rapport à $L$. Le miroir $M_2$ est remplacé par son image $M'_2$, parallèle à $M_1$. Le rayon dirigé vers $M_1$, prolongé, est alors aussi le rayon incident sur $M'_2$. Construction dépliée, dans le cas où $M'_2$ est le plus éloigné de $J$ :

```text
                         B
M₂′ ─────────────────────●─────────────────
                      ↗     ↘
M₁  ───────────────●───────────↘───────────
                 A    ↘           ↘  voie 2
               ↗         ↘  voie 1
        incidence commune
```

Les émergents sont **parallèles**, mais décalés pour une incidence oblique. Si $\ell_i$ est la distance normale de $J$ au miroir $M_i$, l’épaisseur de la lame d’air équivalente est

$$\boxed{e=|\ell_2-\ell_1|}$$

### Q2
#### Solution

Soient $A$ et $C$ les points où le rayon allant au miroir éloigné coupe le plan du miroir proche, à l’aller et au retour. Son trajet supplémentaire entre ces plans vaut $2e/\cos\theta$. Pour comparer les phases sur un même plan perpendiculaire aux émergents, il faut retrancher la projection $AC\sin\theta$, avec $AC=2e\tan\theta$. En indice 1 :

$$\delta=\frac{2e}{\cos\theta}-2e\tan\theta\sin\theta$$

$$\boxed{\delta=2e\cos\theta}$$

Le signe s’inverse si l’on permute les voies.

### Q3
#### Solution

Pour chaque direction incidente, les deux émergents se rencontrent **à l’infini** : c’est la localisation des interférences avec la source étendue. On éclaire les miroirs sous plusieurs incidences et on observe dans le **plan focal image** d’une lentille convergente, d’axe parallèle à la direction centrale de sortie.

```text
source étendue → condenseur → Michelson
                                 ↓ faisceaux de diverses inclinaisons
                          lentille convergente
                                 ↓ distance f′
                      écran perpendiculaire à l’axe
                      F′ : centre ; Pθ : rayon f′ tan θ
```

Une longue focale, par exemple $f'=1\,\mathrm m$ si l’écran est assez grand, agrandit la figure.

### Q4
#### Solution

Sans déphasage constant supplémentaire de la séparatrice, l’éclairement vaut

$$I(\theta)=2I_0\left[1+\cos\left(\frac{4\pi e\cos\theta}{\lambda_0}\right)\right]$$

Une frange brillante vérifie $2e\cos\theta=m\lambda_0$, avec $m$ entier. À $m$ fixé, les directions forment un cône de demi-angle $\theta$. Son image sur l’écran est un cercle de rayon $f'\tan\theta$ centré sur l’axe. Ce sont donc des **anneaux d’égale inclinaison**.

### Q5
#### Solution

On **translate un miroir suivant sa normale**, sans le tourner, pour diminuer $e$. Pour un ordre brillant fixé, $\cos\theta=m\lambda_0/(2e)$ augmente : les anneaux se contractent et disparaissent au centre. S’ils naissent au centre et se dilatent, il faut inverser le sens de translation. Le nombre d’anneaux visibles dans un champ angulaire donné diminue à l’approche du contact.

Au contact, les miroirs équivalents coïncident : $\delta=0$ dans toutes les directions. On obtient une **teinte plate**, brillante avec la convention de Q4 : $I=4I_0$. Un déphasage instrumental constant changerait le niveau uniforme, non l’absence d’anneaux.

### Q6
#### Solution

En incidence quasi normale, les franges du coin d’air sont **localisées au voisinage des miroirs**. Ce sont des lignes d’égale épaisseur, rectilignes et parallèles à l’arête du coin. On limite l’ouverture angulaire de l’éclairage autour de la normale et l’on forme sur l’écran, avec une lentille convergente, **l’image des miroirs**, non celle de l’infini.

### Q7
#### Solution

Deux franges brillantes successives correspondent à une variation de différence de marche de $\lambda_0$. Comme $|\Delta\delta|=2n|\alpha|i$,

$$\boxed{i=\frac{\lambda_0}{2n|\alpha|}=\frac{\lambda_0}{2|\alpha|}\quad(n=1)}$$

Les franges se resserrent quand $|\alpha|$ augmente et s’écartent quand il diminue.

**I.B — Interférences sur la lame de savon et drainage**

### Q8
#### Solution

Pour une couche localement plane, l’aller-retour intérieur représente un chemin optique $2ne/\cos\theta_r$. La projection du décalage latéral des émergents sur leur direction vaut $2e\tan\theta_r\sin\theta$. Avec $\sin\theta=n\sin\theta_r$, la différence de marche géométrique se réduit à $2ne\cos\theta_r$.

La réflexion air–film introduit un déphasage de $\pi$, contrairement à la réflexion film–air. En incidence quasi normale, modulo $2\pi$ :

$$\boxed{\Delta\phi\simeq\frac{2\pi}{\lambda_0}\left(2ne+\frac{\lambda_0}{2}\right)}$$

### Q9
#### Solution

Entre deux franges brillantes consécutives, l’épaisseur augmente toujours de $\Delta e=\lambda_0/(2n)$. Or cette augmentation se produit sur une distance verticale de plus en plus petite vers le bas. **La valeur absolue de la pente du profil d’épaisseur augmente donc vers le bas.** Un coin d’angle constant aurait des franges équidistantes ; le film s’épaissit au contraire de plus en plus vite avec la distance au sommet.

### Q10
#### Solution

Posons $h=H-z$. À temps fixé, la loi proposée donne $e\propto\sqrt h$. Elle prévoit bien un film plus épais en bas, mais $|\partial_z e|\propto h^{-1/2}$ **diminue** vers le bas. L’interfrange devrait donc y augmenter, à l’inverse de l’observation. **La loi ne reproduit pas le profil spatial mesuré.** L’amincissement en $t^{-1/2}$ à altitude fixée ne se teste pas sur une image unique.

### Q11
#### Solution

En numérotant $m=1$ la première brillante à partir de l’épaisseur nulle, la condition $\Delta\phi=2m\pi$ donne

$$e_m=\frac{\lambda_0}{2n}\left(m-\frac12\right)$$

Pour tester la puissance, on trace $Y_m=\ln(m-1/2)$ en fonction de $X_m=\ln[(H-z_m)/(1\,\mathrm{cm})]$. Seule l’ordonnée à l’origine dépend des unités choisies.

| $m$ | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| $X_m$ | −0,69 | −0,11 | 0,26 | 0,47 | 0,59 | 0,69 | 0,79 | 0,88 |
| $Y_m$ | −0,69 | 0,41 | 0,92 | 1,25 | 1,50 | 1,70 | 1,87 | 2,01 |

Les points sont proches de la droite $Y=1{,}71X+0{,}51$. **Une loi de puissance convient sur l’intervalle exploré**, avec

$$\boxed{\beta\simeq1{,}7}$$

## Partie II — Caractéristiques des écoulements bi-dimensionnels

### Q12
#### Solution

$\partial_t\vec v$ est **l’accélération locale** : variation temporelle de la vitesse en un point fixe du laboratoire. $(\vec v\cdot\nabla)\vec v$ est **l’accélération convective** : la particule se déplace entre des points de vitesses différentes. Leur somme est l’accélération de cette particule. Le second terme peut subsister en régime stationnaire.

### Q13
#### Solution

Les trois termes sont des forces par unité de volume, en $\mathrm{N\,m^{-3}}$ :

- $\vec f_v$ : forces volumiques appliquées au fluide, par exemple $\rho\vec g$ ;
- $-\nabla P$ : résultante volumique des forces de pression, orientée vers les pressions décroissantes ;
- $\eta\Delta\vec v$ : résultante volumique des contraintes visqueuses pour le fluide newtonien incompressible à viscosité uniforme.

### Q14
#### Solution

Pour le fluide homogène, sans viscosité ni force volumique imposée, on prend le rotationnel de l’équation d’Euler. Les gradients de $P/\rho$ et de $v^2/2$ ont un rotationnel nul. Il reste

$$\partial_t\vec\Omega=\nabla\times(\vec v\times\vec\Omega)$$

Dans le développement de ce rotationnel, $\nabla\cdot\vec v=0$ par incompressibilité et $\nabla\cdot\vec\Omega=0$ car $\vec\Omega$ est un rotationnel. D’où

$$\boxed{\frac{D\vec\Omega}{Dt}=\partial_t\vec\Omega+(\vec v\cdot\nabla)\vec\Omega=(\vec\Omega\cdot\nabla)\vec v}$$

### Q15
#### Solution

L’épaisseur, d’ordre micrométrique au plus en ordre de grandeur, est très petite devant les échelles planes ; son rapport à $H$ est de l’ordre de $2\times10^{-5}$ ou moins. Pour les mouvements à grande échelle dans le film, on néglige la vitesse normale et on décrit la vitesse dans le plan par un champ indépendant de $y$ : c’est l’approximation bidimensionnelle.

Avec $\vec v=v_x(x,z,t)\vec e_x+v_z(x,z,t)\vec e_z$, le rotationnel n’a qu’une composante, $\Omega_y=\partial_z v_x-\partial_x v_z$. Ainsi

$$\boxed{(\vec\Omega\cdot\nabla)\vec v=\Omega_y\,\partial_y\vec v=\vec 0}$$

## Partie III — Couche limite oscillante et écoulement redressé

**III.A — Diffusion de la vorticité dans une couche limite oscillante au voisinage d’une plaque plane et infinie, analogie électromagnétique**

### Q16
#### Solution

La loi d’Ohm est $\vec j=\sigma_0\vec E$. Dans le conducteur neutre, en négligeant le courant de déplacement devant le courant de conduction, les équations de Maxwell sont

$$\begin{aligned}
\nabla\cdot\vec E&=0,\\
\nabla\cdot\vec B&=0,\\
\nabla\times\vec E&=-\partial_t\vec B,\\
\nabla\times\vec B&=\mu_0\sigma_0\vec E.
\end{aligned}$$

Le double rotationnel de $\vec E$ vaut $-\Delta\vec E$ par neutralité, et aussi $-\partial_t(\nabla\times\vec B)$ par induction. On obtient l’équation de diffusion

$$\boxed{\partial_t\vec E=\frac{1}{\mu_0\sigma_0}\Delta\vec E}$$

### Q17
#### Solution

La dépendance $\exp[\mathrm i(\omega t-kz)]$ donne la relation de dispersion $k^2=-\mathrm i\mu_0\sigma_0\omega$. Il faut retenir la racine de partie imaginaire négative pour que le champ décroisse vers $z=+\infty$. Avec $\delta=\sqrt{2/(\mu_0\sigma_0\omega)}$,

$$\boxed{\vec k=\frac{1-\mathrm i}{\delta}\,\vec e_z}$$

### Q18
#### Solution

En choisissant l’origine des temps pour que $E_0$ soit réel positif :

$$\boxed{\vec E(z,t)=E_0e^{-z/\delta}\cos(\omega t-z/\delta)\,\vec e_x}$$

Allure à $t=0$, sans échelle verticale pour le petit lobe négatif :

```text
Eₓ/E₀
 1 ●
   │╲
   │ ╲
   │  ╲
 0 ┼───●───────────────●──────→ z/δ
   │    ╲__●__________╱
       π/2 3π/4       3π/2
```

Les enveloppes sont $\pm E_0 e^{-z/\delta}$. À la profondeur $\delta$, **l’amplitude est divisée par le nombre d’Euler** ; au-delà de quelques $\delta$, champ et courant oscillants sont négligeables. C’est l’effet de peau.

### Q19
#### Solution

La puissance volumique instantanée est $\vec j\cdot\vec E=\sigma_0 E^2$. En moyennant sur une période puis en intégrant :

$$\langle\mathcal P_J\rangle=S\int_0^\infty \frac{\sigma_0E_0^2}{2}e^{-2z/\delta}\,dz$$

$$\boxed{\langle\mathcal P_J\rangle=\frac{\sigma_0E_0^2 S\delta}{4}}$$

À fréquence fixée, $\sigma_0\to\infty$ entraîne $\delta\to0$. **Les champs oscillants ne pénètrent plus dans le volume** ; le champ électrique intérieur est nul dans le conducteur parfait. Un champ magnétique statique initial n’est pas exclu. Le volume reste électriquement neutre ; un excès de charge éventuel et les courants de peau sont superficiels dans cette limite.

### Q20
#### Solution

La vitesse n’a qu’une composante suivant $x$, indépendante de $x$. Par conséquent,

$$\boxed{(\vec v\cdot\nabla)\vec v=v(z,t)\,\partial_x\vec v=\vec 0}$$

### Q21
#### Solution

La projection suivant $z$, en l’absence de pesanteur, donne $0=-dP/dz$. Comme $P=P(z)$, **la pression est constante**. Suivant $x$, il reste $\rho\partial_t v=\eta\partial_z^2 v$, soit

$$\boxed{\partial_t v=\nu_c\partial_z^2 v}$$

### Q22
#### Solution

La direction du champ de vitesse est $\vec e_x$, comme celle de la plaque ; $\vec e_z$ dans la forme proposée est une coquille. Pour la composante tangentielle, $f''=(\mathrm i\omega/\nu_c)f$. En posant $\delta=\sqrt{2\nu_c/\omega}$ :

$$\boxed{f(z)=A e^{-(1+\mathrm i)z/\delta}+B e^{(1+\mathrm i)z/\delta}}$$

### Q23
#### Solution

Le fluide au loin est au repos, donc $B=0$. L’adhérence donne $v(0,t)=V_0\cos\omega t$, donc $A=V_0$. En régime sinusoïdal établi :

$$\boxed{\vec v(z,t)=V_0e^{-z/\delta}\cos(\omega t-z/\delta)\,\vec e_x}$$

L’oscillation est atténuée et retardée en phase avec la profondeur. L’entraînement est appréciable sur une épaisseur de l’ordre de $\delta$ ; la vitesse moyenne temporelle est nulle.

### Q24
#### Solution

Les deux problèmes ont la même équation de diffusion avec une excitation harmonique en $z=0$.

| Électromagnétisme | Mécanique des fluides |
|---|---|
| Champ électrique $\vec E$ | Vitesse tangentielle $\vec v$ |
| Diffusivité $1/(\mu_0\sigma_0)$ | Viscosité cinématique $\nu_c=\eta/\rho$ |
| Épaisseur de peau $\sqrt{2/(\mu_0\sigma_0\omega)}$ | Épaisseur de couche oscillante $\sqrt{2\nu_c/\omega}$ |
| Variation en $\omega^{-1/2}$ | Même variation en $\omega^{-1/2}$ |
| À $\omega$ fixée : conducteur parfait, $\sigma_0\to\infty$ | À $\omega$ fixée : limite du fluide parfait, $\nu_c\to0$ |

Dans les deux limites, **le champ oscillant tend vers zéro à toute profondeur $z>0$ fixée**. Dans le fluide, le mouvement tangentiel de la plaque n’est plus transmis au volume ; l’adhérence ne s’impose pas au fluide strictement parfait.

### Q25
#### Solution

Sous l’action de la seule viscosité, la vitesse obéit à une équation de diffusion de coefficient $\nu_c$. Une variation sur la longueur $L$ est lissée en un temps de l’ordre de $L^2/\nu_c$. **Le terme $\eta\Delta\vec v$ traduit la diffusion de quantité de mouvement** entre couches voisines ; son rotationnel donne aussi la diffusion de la vorticité.

### Q26
#### Solution

Le rotationnel vaut $\partial_z v\,\vec e_y$. Avec $\phi=\omega t-z/\delta$ :

$$\boxed{\vec\Omega=\frac{V_0}{\delta}e^{-z/\delta}(\sin\phi-\cos\phi)\,\vec e_y}$$

Pour $z\gg\delta$, **la vorticité est exponentiellement faible** : l’extérieur de la couche est pratiquement irrotationnel.

**III.B — Cas d’un cylindre oscillant à basse fréquence**

### Q27
#### Solution

Les tourbillons décrits s’étendent sur des longueurs grandes devant $d$. En attribuant la région de vorticité appréciable à la diffusion depuis le cylindre, conformément à la généralisation admise après Q26, sa portée, d’ordre $\delta$, doit être grande devant $d$. **Le régime modélisé est donc $\delta\gg d$**, ce que favorise la basse fréquence.

### Q28
#### Solution

Le changement de régime correspond à $\delta\sim d$. Avec $\delta^2=2\nu_c/\omega$, l’échelle limite est

$$\boxed{\omega_{\mathrm{lim}}=\frac{2\nu_c}{d^2}}$$

La condition de Q27 demande $\omega\ll\omega_{\mathrm{lim}}$.

### Q29
#### Solution

Pour une vitesse caractéristique $v$ variant sur $L$, l’inertie convective par unité de volume est d’ordre $\rho v^2/L$ et la force visqueuse d’ordre $\eta v/L^2$. Ainsi

$$\frac{\|\rho(\vec v\cdot\nabla)\vec v\|}{\|\eta\Delta\vec v\|}\sim\frac{\rho vL}{\eta}$$

$$\boxed{Re=\frac{vL}{\nu_c}}$$

Le nombre de Reynolds compare **l’inertie convective aux effets visqueux** ; il ne compare pas directement l’inertie locale aux effets visqueux.

### Q30
#### Solution

Au voisinage du cylindre, on prend $L=d$. La condition suffisante sur la vitesse caractéristique est

$$\boxed{v\ll\frac{\nu_c}{d}}$$

Pour l’eau savonneuse, $\nu_c\simeq1{,}0\times10^{-6}\,\mathrm{m^2\,s^{-1}}$. La vitesse à laquelle comparer $v$ est donc $1{,}0\,\mathrm{mm\,s^{-1}}\times(1\,\mathrm{mm}/d)$. Il n’y a pas de valeur numérique de $d$ spécifiée dans le texte de cette expérience.

### Q31
#### Solution

À $Re\ll1$, le terme convectif est négligeable devant le terme visqueux. Pour l’écoulement dû à l’excitation, en écartant le drainage de fond et en retranchant si nécessaire la pression hydrostatique, on obtient

$$\boxed{\rho\,\partial_t\vec v\simeq-\nabla P+\eta\Delta\vec v}$$

### Q32
#### Solution

Un déplacement $a\sin\omega t$ donne une vitesse de surface $a\omega\cos\omega t$. Par adhérence, **la vitesse caractéristique de l’écoulement oscillant près du cylindre** est

$$\boxed{v\sim a\omega}$$

### Q33
#### Solution

Au voisinage du cylindre, l’inertie locale est d’ordre $\rho\omega v$ et le terme visqueux d’ordre $\eta v/d^2$. Leur rapport est de l’ordre de

$$\frac{\omega d^2}{\nu_c}=2\left(\frac d\delta\right)^2$$

Il est petit d’après Q27. L’équation de Q31 se réduit, à cette échelle, au bilan de Stokes quasi stationnaire :

$$\boxed{\nabla P\simeq\eta\Delta\vec v}$$

### Q34
#### Solution

La moyenne sur une période de ce problème **linéaire** est un problème de Stokes sans forçage moyen : le gradient de pression acoustique est de moyenne nulle et la vitesse imposée sur le cylindre, linéarisée à sa position moyenne, aussi. Avec le repos au loin, **la solution moyenne en vitesse est nulle**. Ce modèle ne produit donc pas les tourbillons stationnaires observés ; il faut réintroduire la convection non linéaire.

### Q35
#### Solution

Notons $V_p$ et $V_s$ les échelles des deux vitesses. Les termes de l’équation développée sont des forces par unité de volume :

| Terme | Ordre de grandeur |
|---|---:|
| $\rho(\vec v_p\cdot\nabla)\vec v_p$ | $\rho V_p^2/d$ |
| $\rho(\vec v_p\cdot\nabla)\vec v_s$ | $\rho V_pV_s/d$ |
| $\rho(\vec v_s\cdot\nabla)\vec v_p$ | $\rho V_sV_p/d$ |
| $\rho(\vec v_s\cdot\nabla)\vec v_s$ | $\rho V_s^2/d$ |
| $\eta\Delta\vec v_p$ | $\eta V_p/d^2$ |
| $\eta\Delta\vec v_s$ | $\eta V_s/d^2$ |

Le gradient de pression est d’ordre $\Delta P/d$, où $\Delta P$ est une variation de pression sur $d$. Sa partie principale équilibre $\eta\Delta\vec v_p$ : **$\Delta P_p\sim\eta V_p/d$**. Une correction de pression accompagne le mouvement secondaire.

### Q36
#### Solution

En moyenne temporelle, les termes croisés avec $\vec v_s$ stationnaire sont nuls puisque $\langle\vec v_p\rangle=\vec 0$. On néglige le terme en $V_s^2$. En notant $\overline P_s$ la correction moyenne de pression :

$$\eta\Delta\vec v_s-\nabla\overline P_s\simeq\rho\left\langle(\vec v_p\cdot\nabla)\vec v_p\right\rangle$$

Pour la partie qui engendre de la circulation, le rotationnel élimine le gradient de pression. On compare alors $\eta V_s/d^3$ à $\rho\langle\|\vec v_p\|^2\rangle/d^2$. D’où

$$\boxed{V_s\sim\frac{\rho d}{\eta}\left\langle\|\vec v_p\|^2\right\rangle}$$

### Q37
#### Solution

Avec $V_p$ une vitesse caractéristique, $\langle\|\vec v_p\|^2\rangle$ est d’ordre $V_p^2$. Il vient

$$\boxed{\frac{V_s}{V_p}\sim\frac{\rho V_p d}{\eta}=Re_d\ll1}$$

**La perturbation est petite** par rapport à l’amplitude du mouvement principal.

### Q38
#### Solution

La vitesse principale change de signe après une demi-période, mais le produit $(\vec v_p\cdot\nabla)\vec v_p$ ne change pas de signe sous cette inversion. Un produit de deux sinusoïdes de même fréquence contient en général une **composante constante**, en plus d’un terme à $2\omega$. Sa partie moyenne entretient les tourbillons stationnaires contre la viscosité. On parle d’**écoulement redressé** car un forçage alternatif de moyenne nulle produit une vitesse moyenne non nulle.

## Partie IV — Étude d’une allée de von Kármán dans une lame de savon

### Q39
#### Solution

Le temps d’advection sur la dimension de l’obstacle est $\tau_1=L/v_\infty$. La période d’émission, mesurée entre deux tourbillons successifs d’une même rangée, est $\tau_2=1/f$. Ainsi

$$\boxed{St=\frac{\tau_1}{\tau_2}}$$

### Q40
#### Solution

Avec $d=2\,\mathrm{mm}$ et $v_\infty=2\,\mathrm{cm\,s^{-1}}$, le Reynolds $v_\infty d/\nu_c$ vaut **environ 40**, à l’ordre de grandeur du seuil annoncé. La branche $Re<200$ donne

$$St_{\mathrm{mod}}=0{,}2665-\frac{1{,}018}{\sqrt{Re}}\simeq0{,}106$$

La distance $X$ sépare deux tourbillons de même sens dans une rangée. Avec $v_t\simeq v_\infty/2$, la fréquence $f_{\mathrm{exp}}=v_t/X$ vaut environ $1\,\mathrm{Hz}$. Donc

$$\boxed{St_{\mathrm{exp}}=\frac{f_{\mathrm{exp}}d}{v_\infty}\simeq0{,}10}$$

L’écart est de l’ordre de 5 % : **le modèle rend compte quantitativement de l’observation** à la précision des vitesses et distances estimées.

### Q41
#### Solution

On assimile l’île à un obstacle de largeur $L$ **perpendiculaire au vent**, dans un écoulement plan de vitesse $U=5\,\mathrm{m\,s^{-1}}$. Soit $cU$ la vitesse d’advection des tourbillons par rapport à l’île. Avec $X\simeq10\,\mathrm{km}$, la fréquence vaut $f=cU/X$, d’où

$$L=\frac{St}{c}X$$

En transposant l’hypothèse de laboratoire $c\simeq1/2$ et en prenant la limite à grand Reynolds $St\simeq0{,}2234$, on obtient $f\simeq2{,}5\times10^{-4}\,\mathrm{Hz}$ et

$$\boxed{L\simeq4{,}5\,\mathrm{km}}$$

Le contrôle donne $Re=\rho_a UL/\eta_a\simeq1{,}6\times10^9$, ce qui justifie la branche choisie et rend la correction $0{,}3490/\sqrt{Re}$ négligeable.

Sur la photo, la largeur transverse devrait donc représenter **environ 0,45 fois le repère de 10 km**. Le contour et le segment étalon ne sont pas mesurables sur l’extraction textuelle. L’estimation dépend aussi de l’advection supposée : avec $c\simeq1$ au lieu de $1/2$, on trouverait $2{,}2\,\mathrm{km}$. La conclusion robuste à ces deux hypothèses est une largeur de **quelques kilomètres**.

## Bilan

La phase réfléchie du film permet de mesurer des incréments d’épaisseur de $\lambda_0/(2n)$ ; les positions des brillantes donnent ici un exposant proche de 1,7, incompatible avec le profil en racine carrée. Dans le modèle plan, il n’y a pas d’étirement de vortex. La viscosité diffuse la vorticité sur une longueur d’ordre $\sqrt{2\nu_c/\omega}$, tandis que la convection, petite mais quadratique, produit l’écoulement redressé. Pour le sillage du fil, les mesures donnent $Re\simeq40$ et $St\simeq0{,}10$, en accord avec la corrélation proposée.
