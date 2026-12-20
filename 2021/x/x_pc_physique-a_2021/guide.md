# X PC — Physique A 2021 · Corrigé guidé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | GPT-6.2 Sol | ultra · standard | non renseignée | — |
| Révision | Claude Sonnet 5.5 | max · standard | 20/12/2026 | [voir le diff](https://github.com/knoel99/corriges-concours/commit/9641564d44d3702b2cfb117697de03e746c1a625#diff-bbe43bad72cbb725d07c0a3eea587ee9d5181499ff67d5988aa49cba48ef07df) |

## Présentation du sujet

En quatre heures et sans calculatrice, cette épreuve de 31 questions suit le trajet de l’information dans une expérience de tomographie photoacoustique. L’impulsion laser dépose de l’énergie dans une nanoparticule d’or. Le chauffage de l’eau environnante met le fluide en mouvement et produit un signal de pression, exploité pour localiser la source et mesurer une vitesse.

- **Q1 à Q4. Source laser.** Les niveaux d’énergie fixent la longueur d’onde du laser. Le mélange non linéaire, l’absorption spectrale et la diffraction déterminent les réglages optiques.
- **Q5 à Q12. Génération photo-acoustique.** Les bilans thermiques donnent les équations dans l’or et dans l’eau. La comparaison des temps de diffusion explique l’allure des profils.
- **Q13 à Q23. Génération acoustique et formation d’image.** La linéarisation des équations des fluides conduit à une onde sphérique. Son temps de vol, la diffraction acoustique et les délais d’un réseau bornent la résolution.
- **Q24 à Q31. Mesure de la vitesse du sang.** Le décalage Doppler fournit une vitesse. La mécanique des fluides relie ensuite le débit aux pertes de charge dans l’aorte et les capillaires.

Les quatre parties sont largement indépendantes. Les premiers calculs de chaque partie et les estimations de temps de vol se traitent rapidement. Garder du temps pour Q12, qui demande de justifier un profil de diffusion, pour Q23, qui demande une construction géométrique précise, et pour Q27 à Q31, qui enchaînent plusieurs hypothèses d’écoulement. Les valeurs lues sur des figures et les résultats d’ordre de grandeur se préparent en repérant les axes, les unités et les échelles avant tout calcul. Pour travailler avec ce guide, chercher chaque question, ouvrir une première indication en cas de blocage, puis reprendre le calcul avant de consulter la solution.

## I. Étude de la source laser

**Rappel de cours.** L’énergie d’un photon s’écrit $h\nu$ et sa longueur d’onde dans le vide vaut $c/\nu$. Une loi en carré du champ ajoute des composantes spectrales que l’on repère avec les formules trigonométriques. Une ouverture de diamètre $d$ diffracte la lumière sur un angle de l’ordre de $\lambda/d$ en radians lorsque cet angle est petit.

### Q1

> [!INDICATION]
> Dans le diagramme d’énergie, repérer la flèche associée à une émission lumineuse et relever ses deux extrémités.

> [!INDICATION]
> Convertir la différence de niveaux en joules avant d’appliquer la relation de Planck puis la relation entre longueur d’onde et fréquence.

#### Solution

La flèche d’émission de la figure 1 relie les niveaux à $1{,}45\,\mathrm{eV}$ et $0{,}20\,\mathrm{eV}$. L’énergie du photon est leur différence.

$$E_\gamma=E_{\rm haut}-E_{\rm bas}$$

$$\boxed{E_\gamma=1{,}25\,\mathrm{eV}}$$

Avec $1\,\mathrm{eV}=1{,}6\times10^{-19}\,\mathrm J$,

$$E_\gamma\simeq 2{,}0\times 10^{-19}\,\mathrm{J}$$

Avec $h\simeq (20/3)\times10^{-34}\,\mathrm{J\,s}$, valeur approchée fournie dans l’énoncé, et $c=3\times10^{8}\,\mathrm{m\,s^{-1}}$, la longueur d’onde dans le vide vaut

$$\lambda_0=\frac{hc}{E_\gamma}=\frac{(20/3)\times10^{-34}\times3\times10^{8}}{2{,}0\times10^{-19}}$$

$$\boxed{\lambda_0\simeq 1{,}0\,\mu\mathrm{m}}$$

Ce rayonnement appartient à **l’infrarouge proche**.

> [!PIEGE]
> Le pompage et l’émission relient deux couples de niveaux différents. Pour calculer l’énergie du photon émis, suivre la seule flèche portant $h\nu$. Les transitions non radiatives entre les autres niveaux dissipent de l’énergie dans le milieu du laser.

### Q2

> [!INDICATION]
> Développer le carré du champ total. Se servir des identités trigonométriques pour transformer les produits de sinus en sommes.

> [!INDICATION]
> Commencer avec deux ondes au fondamental. Pour étudier les passages suivants, chercher ce que produit le mélange d’une composante déjà obtenue avec le fondamental.

#### Solution

Les carrés des sinus donnent des composantes à $2\omega_1$ et $2\omega_2$ ainsi qu’une composante constante.

Le produit des sinus donne les pulsations $\omega_1+\omega_2$ et $|\omega_1-\omega_2|$. Une composante continue ne fournit aucune longueur d’onde lumineuse finie.

Au premier passage, deux ondes au fondamental engendrent l’harmonique 2. En recombinant l’harmonique d’ordre $n$ avec le fondamental, la somme donne l’harmonique d’ordre $n+1$. Toutes les opérations conservent le caractère entier du rapport à la pulsation fondamentale. Les longueurs d’onde accessibles dans le modèle sont donc

$$\boxed{\lambda_n=\frac{\lambda_0}{n}}$$

Ici $n$ est un entier strictement positif. Le rang 1 est fourni par le laser et peut être régénéré par différence des rangs 2 et 1.

Les premiers rangs convertis donnent environ $500\,\mathrm{nm}$, $330\,\mathrm{nm}$ et $250\,\mathrm{nm}$. Cette liste résulte du modèle spectral de l’énoncé.

> [!METHODE]
> Établir d’abord une contrainte sur les fréquences, puis montrer qu’elles sont toutes réalisables dans le modèle. Les carrés et produits de composantes d’ordres entiers redonnent des ordres entiers. La somme avec le fondamental permet une construction par récurrence. En pratique, l’efficacité de chaque conversion dépend notamment de l’accord de phase et de la transparence du cristal.

### Q3

> [!INDICATION]
> Repérer la plage dans laquelle les courbes de l’eau et de l’hémoglobine indiquent toutes deux une faible absorption. Tenir compte de l’échelle logarithmique des longueurs d’onde.

#### Solution

Sur la figure 2, l’absorption par l’hémoglobine décroît vers l’infrarouge et celle de l’eau augmente fortement dès $1{,}3\,\mu\mathrm{m}$ environ. La fenêtre de faible absorption se situe **autour de $1\,\mu\mathrm{m}$**, approximativement de $0{,}7$ à $1{,}3\,\mu\mathrm{m}$ selon le seuil retenu. Le **fondamental du laser sans conversion** se trouve dans cette fenêtre. Les harmoniques d’ordres 2 à 4 sont davantage absorbés par l’hémoglobine.

> [!PIEGE]
> La fenêtre se lit en tenant compte simultanément des deux absorbeurs. Le niveau qui définit une absorption acceptable dépend de la profondeur et du tissu traversés. Le graphe justifie donc une plage indicative, avec des bords dépendant du seuil choisi.

### Q4

> [!INDICATION]
> Identifier le diamètre de l’ouverture éclairée, puis convertir l’angle au premier zéro de diffraction en rayon dans le plan focal.

> [!INDICATION]
> Exprimer l’énergie d’une impulsion en fonction de la puissance crête. Compter ensuite le nombre d’impulsions qui traversent la tache en une seconde.

#### Solution

On note $d$ le diamètre du faisceau éclairant l’objectif et $f_{\rm obj}$ sa focale. La diffraction devient sensible lorsque la différence de marche $d\sin\theta$ entre les bords de l’ouverture est de l’ordre de $\lambda_0$. Aux petits angles, le rayon de la tache est donc de l’ordre de $f_{\rm obj}\lambda_0/d$, soit $10\,\mu\mathrm m$.

Pour préciser cette estimation, on suppose la pupille circulaire uniformément éclairée et on délimite la tache au premier zéro de la figure d’Airy. Avec cette convention, le rayon du disque central vaut

$$r_{\rm A}=1{,}22\,\frac{\lambda_0 f_{\rm obj}}{d}$$

$$r_{\rm A}\simeq 12\,\mu\mathrm{m}$$

$$S=\pi r_{\rm A}^2$$

$$\boxed{S\simeq 4{,}7\times10^{-10}\,\mathrm{m^2}}$$

Pour des impulsions assimilées à des créneaux de durée $\tau_p$, la puissance moyenne vaut $P_{\text{crête}} f_{\rm rep}\tau_p$. En estimant l’irradiance moyenne au foyer par cette puissance divisée par $S$, on obtient la limite du modèle.

$$P_{\text{crête},\max}=\frac{\Phi S}{f_{\rm rep}\tau_p}$$

La surface vaut $4{,}7\times10^{-6}\,\mathrm{cm^2}$ et le rapport cyclique $5\times10^{-6}$.

$$\boxed{P_{\text{crête},\max}\simeq 9{,}4\times10^1\,\mathrm{W}}$$

Ce résultat est un ordre de grandeur, car il dépend de la convention retenue pour la taille de la tache. Avec le rayon $f_{\rm obj}\lambda_0/d=10\,\mu\mathrm m$, on trouverait $6\times10^1\,\mathrm W$. Dans les deux cas, la puissance crête admissible est de l’ordre de $10^2\,\mathrm W$.

> [!METHODE]
> Vérifier séparément les dimensions de chaque étape. Le rapport $\lambda_0/d$ est un angle en radians dans l’approximation paraxiale. Le multiplier par la focale fournit une longueur. Le rapport cyclique $f_{\rm rep}\tau_p$ est sans dimension et fait passer de la puissance pendant une impulsion à la puissance moyenne sur plusieurs tirs. Convertir enfin la surface dans l’unité de la norme donnée.

## II. Génération photo-acoustique

**Rappel de cours.** La loi de Fourier donne $\vec q=-\kappa\nabla T$ pour le flux conductif. Dans un matériau homogène, le rapport $\kappa/(\rho c_p)$ est une diffusivité, en $\mathrm{m^2\,s^{-1}}$. La chaleur diffuse sur une distance qui croît comme la racine carrée du temps.

### Q5

> [!INDICATION]
> Suivre l’énergie reçue par la matière après son excitation. Distinguer les voies de désexcitation et penser aux cas où un photon ou un électron emporte de l’énergie.

#### Solution

L’absorption excite la matière. Une désexcitation non radiative transfère l’énergie à l’agitation thermique, comme dans la nanoparticule d’or. Une désexcitation radiative peut réémettre une partie de l’énergie sous forme lumineuse, par exemple en fluorescence. L’émission stimulée transfère l’énergie d’un état excité au champ lumineux incident, comme dans le laser Nd:YAG. L’énergie peut aussi déclencher une transformation chimique, comme en photosynthèse, ou produire un électron emportant de l’énergie cinétique par effet photoélectrique. La diffusion élastique, telle la diffusion Rayleigh, change la direction de la lumière et conserve son énergie. La diffusion Raman implique aussi un échange d’énergie avec la matière.

> [!METHODE]
> Classer les exemples par destination de l’énergie. Dans la fluorescence, l’absorption peuple un état excité avant la réémission d’un photon. Un changement de fréquence du photon ne suffit pas à identifier ce mécanisme, car la diffusion Raman change aussi la fréquence. Dans une relaxation non radiative, les collisions et la relaxation des excitations internes transmettent de l’énergie à l’agitation thermique.

### Q6

> [!INDICATION]
> Utiliser le choix spectral précédent pour justifier l’absence de source volumique directe dans l’eau.

> [!INDICATION]
> Entourer l’eau comprise entre deux sphères de rayons voisins. Orienter le flux dans le sens des $r$ croissants, écrire les puissances sur les deux faces, puis passer à la limite.

#### Solution

À la longueur d’onde retenue en Q3, la figure 2 montre une faible absorption par l’eau. Dans un modèle de Beer–Lambert, la distance d’absorption est de l’ordre du centimètre ou davantage autour de $1\,\mu\mathrm m$. À l’échelle de la nanoparticule, le dépôt direct d’énergie optique dans l’eau est donc négligé devant le chauffage par l’or. Dans le modèle sphérique, $T$ ne dépend que de $r$ et du temps. Le flux thermique radial surfacique est donné par la loi de Fourier.

$$q_r=-\kappa\,\partial_r T$$

Pour la coquille comprise entre $r$ et $r+\mathrm dr$, le taux de croissance de l’énergie interne égale la puissance entrant par la face interne diminuée de la puissance sortant par la face externe.

$$4\pi r^2\mathrm dr\,\rho c_p\,\partial_t T=-\partial_r(4\pi r^2 q_r)\,\mathrm dr$$

$$\boxed{\rho c_p\,\partial_t T=\frac{\kappa}{r^2}\partial_r\!\left(r^2\partial_r T\right)}$$

> [!PIEGE]
> Le flux $q_r$ peut varier avec $r$, tout comme l’aire de la sphère traversée. La puissance à dériver est donc $4\pi r^2q_r$. La forme locale s’obtient en divisant la variation de cette puissance par le volume de la coquille, au premier ordre en son épaisseur.

### Q7

> [!INDICATION]
> Reprendre le bilan sur une coquille située dans l’or et intégrer la puissance volumique reçue dans cette coquille. Examiner la régularité du champ au centre.

#### Solution

Dans l’or, le bilan de Q6 utilise $q_r=-\kappa_g\partial_r T$ et reçoit en plus la puissance $4\pi r^2\mathrm dr\,P_V(r,t)$ dans la coquille. On obtient

$$\boxed{\rho_g c_{p,g}\,\partial_t T=\frac{\kappa_g}{r^2}\partial_r\!\left(r^2\partial_r T\right)+P_V(r,t)}$$

Au centre, la régularité du champ sphérique impose que le gradient radial s’annule.

> [!METHODE]
> Faire correspondre les termes du bilan local à des puissances par unité de volume. La quantité $P_V$ est en $\mathrm{W\,m^{-3}}$, comme la divergence de la densité de flux thermique et la dérivée temporelle de l’énergie volumique. Au centre, une solution sphérique régulière est différentiable dans toutes les directions, ce qui impose une dérivée radiale nulle.

### Q8

> [!INDICATION]
> Comparer les dimensions d’une dérivée temporelle et d’une dérivée spatiale seconde. Prendre la même longueur caractéristique pour comparer les deux matériaux.

> [!INDICATION]
> Placer la durée du laser parmi les deux temps de diffusion obtenus. En déduire quelles régions ont le temps de s’échauffer durant le tir.

#### Solution

Un terme diffusif de la forme $D\Delta T$ donne un temps caractéristique $\ell^2/D$ pour une longueur parcourue $\ell$.

En prenant $\ell=a$ pour les deux milieux, il vient

$$\tau_g=\frac{\rho_g c_{p,g}a^2}{\kappa_g}$$

$$\tau_e=\frac{\rho c_pa^2}{\kappa}$$

Avec $\rho\simeq10^3\,\mathrm{kg\,m^{-3}}$ pour l’eau, on trouve

$$\tau_g\simeq 80\,\mathrm{ps}$$

$$\tau_e\simeq 80\,\mathrm{ns}$$

$$\boxed{\tau_g\ll\tau_p}$$

$$\boxed{\tau_p\ll\tau_e}$$

Comme $\tau_g\ll\tau_p$, la température de l’or reste uniforme pendant l’impulsion et suit le dépôt d’énergie. Comme $\tau_p\ll\tau_e$, la chaleur n’a presque pas le temps de pénétrer dans l’eau pendant le tir : l’échauffement de la nanoparticule est quasi adiabatique et l’eau reste à $T_0$, sauf dans une couche mince contre l’interface, d’épaisseur $\sqrt{D\tau_p}\simeq25\,\mathrm{nm}$ avec $D=\kappa/(\rho c_p)$ (voir Q12).

Après l’impulsion, l’or uniformément chaud cède sa chaleur à l’eau : sa température décroît, tandis que l’eau voisine s’échauffe sur une épaisseur qui croît comme $\sqrt{Dt}$ et atteint $a$ à l’échelle $\tau_e$.

La chaleur s’étale ensuite dans l’eau sur des distances grandes devant $a$, et l’ensemble revient vers $T_0$ en un temps long devant $\tau_e$.

> [!PIEGE]
> Le temps $\tau_g$ gouverne l’homogénéisation interne sur le rayon de l’or. La perte d’énergie de la particule est contrôlée par l’échange avec l’eau. Le temps $\tau_e$ concerne une diffusion sur un rayon entier dans l’eau, alors qu’une couche plus proche de l’interface absorbe déjà de la chaleur pendant le tir.

### Q9

> [!INDICATION]
> Multiplier l’équation locale par l’élément de volume sphérique. Reconnaître une dérivée totale dans le terme conductif et traiter séparément la source homogène.

#### Solution

Notons $V=4\pi a^3/3$ le volume de la particule. La moyenne $T_g$ est définie par

$$T_g(t)=\frac{1}{V}\int_0^a T(r,t)\,4\pi r^2\,\mathrm dr$$

Pour une absorption homogène, $P_V$ dépend seulement du temps. En intégrant l’équation de Q7, le terme de diffusion devient un terme de surface. Le terme à $r=0$ s’annule par régularité.

$$\boxed{\rho_g c_{p,g}V\,\frac{\mathrm dT_g}{\mathrm dt}=4\pi a^2\kappa_g\,\partial_rT(a^-,t)+VP_V(t)}$$

Quand l’or cède de la chaleur à l’eau, le gradient du côté de l’or est négatif et le terme de surface diminue $T_g$.

> [!METHODE]
> Le passage de l’équation locale au bilan global peut aussi se vérifier en lisant le signe de la puissance au bord. Si la température décroît vers l’extérieur, la densité de flux radial $q_r(a^-,t)$ est positive. La puissance sortante $4\pi a^2 q_r(a^-,t)$ se retranche alors de la puissance absorbée.

### Q10

> [!INDICATION]
> Utiliser la forme radiale du laplacien donnée dans le formulaire pour changer la variable thermique dans l’eau.

> [!INDICATION]
> Dans le bilan de la particule, diviser par la capacité thermique totale et simplifier le quotient de l’aire par le volume.

#### Solution

Le formulaire donne $\Delta T=r^{-1}\partial_r^2(rT)$ en symétrie sphérique. Multiplions l’équation dans l’eau par $r$. Dans l’or, divisons le bilan de Q9 par $\rho_g c_{p,g}V$.

$$\boxed{\partial_t(rT)=D\,\partial_r^2(rT)}$$

$$D=\frac{\kappa}{\rho c_p}$$

$$\boxed{\frac{\mathrm dT_g}{\mathrm dt}=\alpha_g\,\partial_rT(a^-,t)+\beta_g P_V(t)}$$

$$\alpha_g=\frac{3\kappa_g}{a\rho_g c_{p,g}}$$

$$\beta_g=\frac{1}{\rho_g c_{p,g}}$$

> [!METHODE]
> Le produit $rT$ ramène la diffusion sphérique à une équation à une seule variable spatiale. Il faut ensuite diviser la solution par $r$ pour retrouver le champ physique. Le contrôle des unités dans la particule donne une vitesse pour $\alpha_g$ et l’inverse d’une capacité thermique volumique pour $\beta_g$.

### Q11

> [!INDICATION]
> Après avoir supprimé l’échange avec l’eau, relier la pente du tracé demandé à la forme de l’impulsion laser.

> [!INDICATION]
> Prendre l’état initial avant le tir comme référence et chercher le comportement de l’intégrale aux deux extrémités de l’axe des temps.

#### Solution

Sans pertes par l’interface, la variation de $T_g$ est l’intégrale de la puissance volumique multipliée par $\beta_g$. En prenant $P_V(t)=P_\star\exp[-(t-t_\star)^2/\tau_p^2]$ pour fixer la convention de largeur, on obtient

$$\boxed{T_g(t)-T_0=\beta_g P_\star\tau_p\int_{-\infty}^{(t-t_\star)/\tau_p}e^{-s^2}\,\mathrm ds}$$

La courbe est une **sigmoïde**, avec une pente maximale au centre de l’impulsion. La montée se fait sur une durée de l’ordre de $\tau_p=5\,\mathrm{ns}$. Le plateau correspond à l’énergie totale déposée.

Pour calculer sa hauteur, posons $I=\int_{-\infty}^{+\infty}e^{-s^2}\,\mathrm ds$. Le produit $I^2$ est l’intégrale de $e^{-(x^2+y^2)}$ sur le plan. En sommant sur des couronnes d’aire $2\pi r\,\mathrm dr$, on obtient

$$I^2=2\pi\int_0^\infty r e^{-r^2}\,\mathrm dr$$

L’intégrale radiale vaut $1/2$. Comme $I>0$, il vient

$$T_g(+\infty)-T_0=\beta_g P_\star\tau_p\sqrt{\pi}$$

```text
Tg − T0
  │                    ╭──────── plateau
  │                 ╭──╯
  │               ╭─╯
  │             ╭─╯
  │─────────────╯
  └───────────────┬────────────── t
                  t★
```

> [!PIEGE]
> La gaussienne décrit la puissance et donc la pente de la température dans cette approximation. L’aire sous la gaussienne donne l’élévation finale. Le plateau persiste dans ce modèle parce que le terme de conduction qui évacue la chaleur a été supprimé.

### Q12

> [!INDICATION]
> Chercher une longueur en combinant la diffusivité de l’eau et la durée du chauffage.

> [!INDICATION]
> Soustraire la température initiale, puis utiliser la grandeur multipliée par $r$ introduite en Q10. Pour une montée en marche à la surface, chercher une variable sans dimension bâtie sur $r-a$ et la longueur de diffusion.

#### Solution

La diffusivité de l’eau vaut environ $1{,}25\times10^{-7}\,\mathrm{m^2\,s^{-1}}$. Pendant l’impulsion, la chaleur pénètre dans l’eau sur une distance radiale comptée depuis la surface.

$$\ell_{\rm th}\sim\sqrt{D\tau_p}$$

$$\boxed{\ell_{\rm th}\sim25\,\mathrm{nm}}$$

Posons $\theta=T-T_0$ et $\theta_s(t)=T(a,t)-T_0$, avec un contact thermique parfait. Dans l’eau, $u=r\theta$ vérifie l’équation de diffusion à une dimension.

Pour une marche de température de surface $\theta_\star$ à l’instant $t=0$, on cherche $u=a\theta_\star g(y)$. On choisit la variable de similitude $y=(r-a)/(2\sqrt{Dt})$. La substitution donne

$$g''+2yg'=0$$

Une première intégration donne $g'(y)=C e^{-y^2}$. La température imposée à la surface fixe $g(0)=1$ et l’eau initialement à $T_0$ impose $g(+\infty)=0$. En intégrant $g'$ de zéro à l’infini et en utilisant la moitié de l’intégrale de Q11, on trouve $C=-2/\sqrt{\pi}$. Le profil est donc

$$\boxed{\theta(r,t)=\frac{a}{r}\theta_\star\,\operatorname{erfc}\!\left(\frac{r-a}{2\sqrt{Dt}}\right)}$$

$$\operatorname{erfc}(y)=\frac{2}{\sqrt{\pi}}\int_y^\infty e^{-s^2}\,\mathrm ds$$

Pour la montée réelle, on décompose $\theta_s(t)$ en marches de hauteur $\theta_s'(s)\,\mathrm ds$ appliquées aux instants $s<t$. Leur somme vaut $\int_{-\infty}^t\theta_s'(s)\,\mathrm ds=\theta_s(t)$ puisque l’élévation initiale est nulle. Par linéarité, chaque marche contribue au profil avec une durée de diffusion $t-s$.

$$\theta(r,t)=\frac{a}{r}\int_{-\infty}^{t}\theta_s'(s)\operatorname{erfc}\!\left(\frac{r-a}{2\sqrt{D(t-s)}}\right)\mathrm ds$$

Le schéma représente le profil au terme d’une montée de température de surface. Il est presque plat dans l’or, continu à la surface et raccordé à $T_0$ dans l’eau sur une distance de l’ordre de $\ell_{\rm th}$.

La continuité du flux donne une pente plus marquée dans l’eau car $\kappa\ll\kappa_g$. Si la surface a déjà commencé à se refroidir, l’allure au voisinage de $a$ dépend de son histoire thermique.

```text
T − T0
  │─────────╮
  │         ╲
  │          ╲
  │           ╰────────────
  └─────────┬────────────── r
  0         a
       or       eau
```

> [!METHODE]
> Pour une marche imposée à la surface, la solution réduite $u/(a\theta_\star)$ ne dépend de $r$ et de $t$ que par le rapport de la distance $r-a$ à la longueur $2\sqrt{Dt}$. On intègre une première fois l’équation de similitude en remarquant que $g'$ est proportionnel à une gaussienne. Les conditions au bord et au loin fixent les constantes. La superposition traite ensuite une température de bord variable, puisque l’équation dans l’eau est linéaire.

## III. Génération acoustique et formation d'image

**Rappel de cours.** En acoustique linéaire, chaque champ est développé autour de son état d’équilibre. Les produits de deux perturbations sont d’ordre deux. Dans le modèle non dispersif et sans pertes du sujet, l’onde sphérique progressive conserve sa forme temporelle et la géométrie du front détermine l’évolution de l’amplitude.

### Q13

> [!INDICATION]
> Partir du flux de masse $\rho\vec v$. Développer le produit autour de l’état au repos et repérer les termes de premier ordre.

#### Solution

Le bilan local de masse s’écrit

$$\partial_t\rho+\operatorname{div}(\rho\vec v)=0$$

Dans le produit $\rho\vec v$, le terme $\rho_a\vec v_a$ est du second ordre. Comme $\rho_0$ est uniforme et stationnaire, au premier ordre on obtient

$$\boxed{\partial_t\rho_a+\rho_0\operatorname{div}\vec v_a=0}$$

> [!METHODE]
> Dans un développement au premier ordre, classer les facteurs avant de développer un produit. La vitesse au repos est nulle, donc le flux linéarisé ne garde que la densité de base multipliée par la vitesse perturbée. La continuité fait ainsi intervenir la divergence de la vitesse comme source de variation de densité.

### Q14

> [!INDICATION]
> Partir de l’équation de Navier–Stokes du formulaire et isoler les simplifications physiques avant d’effectuer le développement perturbatif.

#### Solution

Pour le fluide parfait sans pesanteur, l’équation d’Euler est

$$\rho\bigl[\partial_t\vec v+(\vec v\cdot\nabla)\vec v\bigr]=-\nabla P$$

L’écoulement de base est au repos et $P_0$ uniforme. Le terme d’advection est quadratique, ainsi que $\rho_a\partial_t\vec v_a$. Au premier ordre,

$$\boxed{\rho_0\partial_t\vec v_a=-\nabla p_a}$$

> [!PIEGE]
> L’accélération locale $\partial_t\vec v_a$ est du premier ordre. L’accélération convective contient deux facteurs perturbés et tombe au second ordre autour du fluide au repos. La viscosité disparaît pour une autre raison, l’hypothèse de fluide parfait.

### Q15

> [!INDICATION]
> Éliminer la vitesse en prenant deux opérations différentielles adaptées sur les équations précédentes.

> [!INDICATION]
> Une fois la densité reliée au laplacien de la pression, utiliser la relation d’état fournie pour faire apparaître la variation de température.

#### Solution

Dérivons le bilan de masse par rapport au temps et prenons la divergence de l’équation d’Euler linéarisée. Leur combinaison donne

$$\partial_t^2\rho_a=\Delta p_a$$

En dérivant deux fois l’équation d’état fournie et en remplaçant $\partial_t^2\rho_a$, on obtient

$$\boxed{\frac{1}{c_0^2}\partial_t^2p_a-\Delta p_a=\rho_0\beta\,\partial_t^2T_a}$$

> [!METHODE]
> La divergence transforme le gradient de pression en laplacien. Une dérivation en temps de la continuité fait apparaître la même divergence de l’accélération. Pour contrôler le signe final, substituer d’abord directement la relation d’état dans $\partial_t^2\rho_a$ et déplacer le terme thermique après cette substitution.

### Q16

> [!INDICATION]
> Se placer à distance de la région chauffée. Procéder avec le même changement radial que dans le problème thermique.

> [!INDICATION]
> Identifier les deux sens de propagation en suivant au cours du temps un point de phase constante pour chaque profil temporel.

#### Solution

À l’extérieur de la source ponctuelle isotrope, on mesure $r$ depuis la particule. Le terme source s’annule et le champ de pression possède la symétrie sphérique. En utilisant le laplacien donné dans le formulaire, on trouve

$$\frac{1}{c_0^2}\partial_t^2(rp_a)-\partial_r^2(rp_a)=0$$

La solution générale pour $rp_a$ est une somme d’un profil sortant, en $t-r/c_0$, et d’un profil entrant, en $t+r/c_0$. En l’absence d’onde incidente depuis l’extérieur, il reste

$$\boxed{p_a(r,t)=\frac{1}{r}\mathcal F(t-r/c_0)}$$

L’onde est **sphérique progressive**. À grande distance, **l’amplitude de pression décroît en $1/r$** dans le modèle sans atténuation.

> [!METHODE]
> En trois dimensions, une sphère de rayon $r$ intercepte un front d’aire proportionnelle à $r^2$. Dans la zone de rayonnement, l’intensité est proportionnelle au carré de la pression. Pour comparer les puissances traversant deux sphères, il faut suivre le même point de l’impulsion, donc fixer le temps retardé $t-r/c_0$. La conservation de la puissance ainsi comparée permet de vérifier la loi en $1/r$.

### Q17

> [!INDICATION]
> Repérer les extrema successifs de signe opposé sur la figure 3. S’en servir pour estimer la durée d’une oscillation caractéristique.

> [!INDICATION]
> Comparer la longueur d’onde acoustique obtenue avec la taille géométrique de la nanoparticule.

#### Solution

Sur la figure 3, le maximum positif et le minimum négatif sont espacés d’environ $5\,\mathrm{ns}$. En identifiant cet intervalle à une demi-période caractéristique du signal bipolaire, on estime

$$f_{\rm car}\sim\frac{1}{2\times5\,\mathrm{ns}}$$

$$\boxed{f_{\rm car}\sim100\,\mathrm{MHz}}$$

$$\lambda_{\rm ac}\sim\frac{c_0}{f_{\rm car}}$$

$$\boxed{\lambda_{\rm ac}\sim15\,\mu\mathrm m}$$

L’impulsion possède un spectre étalé autour de cette échelle de fréquence. Le diamètre $2a=0{,}20\,\mu\mathrm m$ est très inférieur à $\lambda_{\rm ac}$. **La nanoparticule est une source ultrasonore ponctuelle à cette échelle.**

> [!PIEGE]
> La figure montre une excitation brève à deux lobes. L’écart entre les extrema permet d’estimer une fréquence caractéristique, avec une précision limitée par la forme de l’impulsion. Pour tester le caractère ponctuel, c’est l’échelle de la longueur d’onde ultrasonore qui compte.

### Q18

> [!INDICATION]
> Écrire la solution sphérique en deux rayons différents pour relier le signal de surface et celui du capteur.

> [!INDICATION]
> Distinguer l’échelle temporelle du trajet et l’écart temporel entre les deux lobes. Reporter ces deux échelles sur le tracé.

#### Solution

Soit $r_C=3\,\mathrm{cm}$ la distance du centre de la particule au capteur et $p_s(t)=p_a(a,t)$ le signal de la figure 3. En appliquant le modèle de propagation sphérique sortante sans pertes dès la surface de la particule, on trouve

$$\boxed{p_C(t)=\frac{a}{r_C}\,p_s\!\left(t-\frac{r_C-a}{c_0}\right)}$$

Le retard mesuré depuis la surface est

$$t_d=\frac{r_C-a}{c_0}$$

$$\boxed{t_d\simeq20\,\mu\mathrm s}$$

La pression à la surface a des extrema de l’ordre de $\pm3\,\mathrm{kPa}$. Le rapport $a/r_C$ vaut environ $3{,}3\times10^{-6}$, d’où des extrema d’environ $\pm0{,}010\,\mathrm{Pa}$ au capteur.

Le tracé est **une bosse positive suivie d’un creux négatif et d’un retour à zéro**, comme l’indiquent ses points caractéristiques au voisinage de $t_d$.

```text
p_C (mPa)
 +10 │             ╭──╮
     │           ╭─╯  ╰╮
     │         ╭─╯     ╲
   0 ├─────────╯────────╳────────╭─────────→ t − t_d (ns)
     │                   ╲     ╭─╯
     │                   ╰╮  ╭─╯
 −10 │                    ╰──╯
                   −2,5 0 +2,5
```

| Temps relatif à $t_d$ | Pression au capteur |
| --- | --- |
| Avant les lobes | Voisine de zéro |
| $-2{,}5\,\mathrm{ns}$ | Maximum d’environ $+0{,}010\,\mathrm{Pa}$ |
| $0\,\mathrm{ns}$ | Passage par zéro |
| $+2{,}5\,\mathrm{ns}$ | Minimum d’environ $-0{,}010\,\mathrm{Pa}$ |
| Après les lobes | Retour vers zéro |

> [!METHODE]
> Construire le signal reçu par translation horizontale et changement d’échelle verticale. Le premier effet vient du temps de propagation, le second de l’étalement sphérique. À l’échelle des microsecondes, les deux lobes paraissent confondus. Un zoom à l’échelle des nanosecondes autour du passage par zéro est nécessaire pour montrer leur largeur.

### Q19

> [!INDICATION]
> Comparer le temps de vol de l’ultrason à la durée entre deux tirs. Identifier précisément le trajet effectué à la vitesse du son.

#### Solution

Pour attribuer un signal à l’impulsion lumineuse qui l’a déclenché, son retard acoustique doit être inférieur à l’intervalle entre tirs. Le temps de parcours de la lumière est négligeable ici. Il y a un seul trajet acoustique, de la source au capteur.

$$z_{\max}\simeq\frac{c_0}{f_{\rm rep}}$$

$$\boxed{z_{\max}\simeq1{,}5\,\mathrm m}$$

Cette profondeur donne la limite d’ambiguïté temporelle. Elle est très supérieure aux profondeurs accessibles dans les tissus, où l’atténuation lumineuse et acoustique réduit le signal.

> [!PIEGE]
> Le chauffage déclenche le signal au niveau de la nanoparticule. Le retard est donc celui d’un aller simple pour le son. Un facteur deux intervient pour une mesure par écho quand l’onde acoustique parcourt la distance à l’objet puis revient au capteur.

### Q20

> [!INDICATION]
> Dessiner deux copies décalées de l’impulsion bipolaire. Évaluer à partir de quel décalage les deux copies deviennent discernables.

> [!INDICATION]
> Traduire ce décalage en différence de distances parcourues jusqu’au même capteur.

#### Solution

Soient $r_1$ et $r_2$ les distances des nanoparticules au capteur. Pour distinguer leurs impulsions, il faut un écart entre temps d’arrivée comparable à la durée caractéristique $\Delta t_{\rm sig}$ du signal reçu. Cela donne

$$\boxed{|r_2-r_1|\gtrsim c_0\Delta t_{\rm sig}}$$

Avec $\tau_p=5\,\mathrm{ns}$ comme échelle de durée, le produit $c_0\tau_p$ vaut $7{,}5\,\mu\mathrm m$.

Une estimation sur la largeur des deux lobes, de l’ordre de $10\,\mathrm{ns}$, donne $15\,\mu\mathrm m$. **La résolution en distance est de l’ordre de $10\,\mu\mathrm m$.** Elle dépend de la durée de l’impulsion acoustique, liée ici à la durée de l’excitation laser et à la bande passante du capteur. Deux sources à égale distance donnent des signaux simultanés, même si elles sont éloignées l’une de l’autre.

> [!METHODE]
> La durée de l’impulsion fixe l’écart temporel qu’il faut résoudre. Cette limite se traduit aussi en bande passante. Un capteur à bande étroite peut allonger la réponse et détériorer la résolution. Quand la séparation est oblique, seule la différence de distance au capteur intervient dans le retard mesuré.

### Q21

> [!INDICATION]
> Choisir un temps d’arrivée et construire le lieu géométrique des sources qui pourraient donner ce même temps pour un tir connu.

#### Solution

Un retard $t_d$ indique la distance $c_0t_d$ au capteur pour un déclenchement connu. Il localise ainsi la source sur une **sphère centrée sur le capteur**. Les sources situées sur une même sphère contribuent simultanément au signal et leurs coordonnées angulaires demeurent indéterminées. Il faut des mesures depuis d’autres positions ou une détection directionnelle pour former une image.

> [!METHODE]
> Un second point de mesure fournit une autre sphère isochrone. Leur intersection réduit les positions possibles. Un réseau apporte ainsi plusieurs temps de vol et permet de tester des positions candidates en cherchant pour lesquelles les signaux se superposent après retard.

### Q22

> [!INDICATION]
> Identifier les équivalents acoustiques de la longueur d’onde, de la focale et de l’ouverture d’un instrument optique. Appliquer un critère de séparation dans le plan focal.

#### Solution

Comme en Q4, l’ouverture diffracte sur un angle de l’ordre de $\lambda_{\rm ac}/D$. Dans le plan focal, deux points séparés de $\delta_\perp$ sont vus sous un angle voisin de $\delta_\perp/F$. La résolution latérale est donc de l’ordre de $\lambda_{\rm ac}F/D$, soit $45\,\mu\mathrm m$.

Pour préciser ce résultat, on suppose le disque uniformément sensible. Selon le critère de Rayleigh, le maximum de la réponse à un point coïncide avec le premier minimum de la réponse à l’autre. On retrouve ainsi le facteur de la tache d’Airy de Q4.

$$\delta_\perp\simeq1{,}22\,\frac{\lambda_{\rm ac}F}{D}$$

Avec $F/D=3$ et $\lambda_{\rm ac}\sim15\,\mu\mathrm m$, on trouve

$$\boxed{\delta_\perp\simeq55\,\mu\mathrm m}$$

Il s’agit de la **résolution latérale** du capteur focalisé à cette fréquence.

> [!PIEGE]
> Le rayon de la tache au premier minimum fournit l’écart du critère de Rayleigh. Le diamètre entier de cette tache donnerait le double de la séparation cherchée. Cette estimation concerne une différence de position perpendiculaire à l’axe, tandis que Q20 concernait une différence de distance au capteur.

### Q23

> [!INDICATION]
> Écrire les abscisses des éléments en comptant le nombre d’intervalles entre les deux bords. Utiliser Pythagore pour chaque trajet acoustique.

> [!INDICATION]
> Comme les signaux peuvent être retardés, choisir pour référence l’impulsion reçue en dernier. Identifier ensuite l’élément qui a reçu l’impulsion en premier.

#### Solution

Les abscisses des $N\geq2$ éléments sont

$$x_i=-\frac D2+(i-1)\frac{D}{N-1}$$

Le temps de propagation entre la nanoparticule et l’élément $i$ est

$$t_i=\frac{\sqrt{F^2+x_i^2}}{c_0}$$

Les éléments de bord reçoivent les derniers. En prenant leur temps d’arrivée comme référence, on ajoute aux signaux le délai positif

$$\boxed{\delta_i=\frac{\sqrt{F^2+(D/2)^2}-\sqrt{F^2+x_i^2}}{c_0}}$$

Le délai minimal est nul aux bords. En notant $x_{\min}=\min_i|x_i|$, l’écart demandé est

$$\Delta\delta=\frac{\sqrt{F^2+(D/2)^2}-\sqrt{F^2+x_{\min}^2}}{c_0}$$

Pour $N$ impair, $x_{\min}=0$. Pour $N$ pair, $x_{\min}=D/[2(N-1)]$.

Avec un élément central, ou un réseau assez dense, le développement pour $D/(2F)\ll1$ donne

$$\Delta\delta\simeq\frac{D^2}{8Fc_0}$$

$$\boxed{\Delta\delta\simeq0{,}28\,\mu\mathrm s}$$

Le calcul sans développement donne environ $0{,}276\,\mu\mathrm s$ avec un élément central. Pour un réseau pair peu dense, la valeur exacte dépend de $N$.

> [!METHODE]
> Un délai commun à tous les signaux décale l’enregistrement aligné dans son ensemble. Le délai minimal peut donc être fixé à zéro, ce qui garantit des retards réalisables sur tous les éléments. Pour un foyer hors de l’axe, la même construction fonctionne avec les distances individuelles recalculées entre le foyer choisi et les éléments.

## IV. Mesure de la vitesse du sang

**Rappel de cours.** Pour une source en mouvement et un récepteur fixe, le Doppler acoustique s’obtient en comparant les dates d’émission et de réception. En régime stationnaire, le débit volumique se calcule par intégration du champ de vitesse sur la section. La vitesse moyenne ainsi déterminée est celle qui entre dans le nombre de Reynolds d’une conduite et dans la définition de Darcy–Weisbach.

### Q24

> [!INDICATION]
> Suivre deux fronts émis à une période d’intervalle. Chacun parcourt une distance différente jusqu’à la sonde fixe.

> [!INDICATION]
> Dans le schéma, projeter la vitesse sur la direction de visée. Établir d’abord le sens de variation de la distance à la sonde.

#### Solution

Notons $d(t)$ la distance entre la nanoparticule au temps d’émission $t$ et la sonde fixe. Le front émis à cet instant arrive à la date

$$t_{\rm rec}=t+\frac{d(t)}{c_0}$$

Pendant une période $1/f$, la direction de visée varie peu puisque le déplacement de la source est petit devant la longueur d’onde, elle-même petite devant $d(t)$. D’après le schéma, la nanoparticule s’éloigne de la sonde. La projection de sa vitesse sur la direction de la sonde vers la nanoparticule vaut $\dot d=v\cos\alpha$. La durée entre deux réceptions s’obtient en différentiant le temps d’arrivée.

$$\frac{1}{f'}\simeq\frac{1}{f}\left(1+\frac{v\cos\alpha}{c_0}\right)$$

$$\boxed{f'\simeq\frac{f}{1+v\cos\alpha/c_0}}$$

Le décalage s’écrit, dans la même approximation de direction fixe,

$$\Delta f\simeq-\frac{fv\cos\alpha}{c_0+v\cos\alpha}$$

Comme $v\ll c_0$, à l’ordre dominant,

$$\boxed{\Delta f\simeq-\frac{f v\cos\alpha}{c_0}}$$

Le signe est négatif pour l’éloignement représenté. Pour une source qui se rapproche, la vitesse radiale $\dot d$ serait négative.

> [!METHODE]
> La dérivée du temps d’arrivée par rapport au temps d’émission est le facteur d’étirement temporel. Si la distance augmente, elle est supérieure à un et la fréquence reçue diminue. Cette méthode garde le signe correct sans retenir de mémoire une formule écrite avec une convention d’angle différente. La nanoparticule émet le signal, qui est détecté directement par la sonde.

### Q25

> [!INDICATION]
> Isoler le module de la vitesse dans la formule de décalage petit devant la fréquence d’émission. Uniformiser les préfixes des fréquences.

#### Solution

Avec $\cos 60^\circ=1/2$ et $f=100\,\mathrm{MHz}$, le module de la vitesse se déduit de Q24.

$$v\simeq\frac{c_0|\Delta f|}{f|\cos\alpha|}$$

$$\boxed{v_{\rm aorte}\simeq0{,}48\,\mathrm{m\,s^{-1}}}$$

$$\boxed{v_{\rm cap}\simeq3{,}0\times10^{-4}\,\mathrm{m\,s^{-1}}}$$

> [!PIEGE]
> Les mesures données sont des valeurs absolues. Elles fixent le module de la vitesse. Le sens du décalage découle de l’orientation du mouvement. À fréquence reçue et décalage donnés, une visée plus proche de la perpendiculaire au vaisseau implique une vitesse plus élevée, car seule la composante radiale est mesurée.

### Q26

> [!INDICATION]
> Choisir la longueur adaptée à l’écoulement en conduite. Former le rapport des échelles des termes inertiel et visqueux de Navier–Stokes.

#### Solution

Le nombre de Reynolds compare les effets inertiels, d’échelle $\rho\bar v^2/D$, aux effets visqueux, d’échelle $\eta\bar v/D^2$.

Le diamètre $D=2R$ et la vitesse moyenne $\bar v$ sont les échelles usuelles en conduite.

$$\boxed{\mathrm{Re}=\frac{\rho\bar v D}{\eta}}$$

On prend les vitesses déduites du Doppler comme représentatives des vitesses moyennes. Avec les diamètres $2\,\mathrm{cm}$ et $20\,\mu\mathrm m$,

$$\boxed{\mathrm{Re}_{\rm aorte}\simeq3{,}8\times10^3}$$

$$\boxed{\mathrm{Re}_{\rm cap}\simeq2{,}4\times10^{-3}}$$

Les effets visqueux dominent dans le capillaire. L’aorte se situe près de la transition de régime d’une conduite.

> [!METHODE]
> Comparer systématiquement les ordres de grandeur avant de choisir une loi hydrodynamique. À très faible Reynolds les contraintes visqueuses dominent, ce qui justifie le modèle laminaire du capillaire. Au voisinage de la transition, le régime dépend aussi de l’état de la paroi et des perturbations de l’écoulement.

### Q27

> [!INDICATION]
> Dans la partie pleinement développée, écrire un champ axial et axisymétrique. Exploiter l’incompressibilité pour préciser sa dépendance spatiale.

> [!INDICATION]
> Projeter Navier–Stokes radialement puis axialement. Dans l’équation axiale, examiner de quelles variables dépendent les deux membres.

#### Solution

Le cylindre et les pressions imposées à ses extrémités sont invariants par rotation autour de l’axe. On adopte un écoulement axial et axisymétrique, pleinement développé hors des régions d’entrée et de sortie puisque le capillaire est long devant son rayon. On comprend l’hypothèse d’irrotationnalité « selon l’axe » comme l’annulation de la composante axiale du rotationnel. Un rotationnel entièrement nul imposerait une vitesse axiale uniforme et, avec l’adhérence à la paroi, un écoulement nul.

Dans ce modèle, $\vec v=u(r,z)\vec e_z$. La divergence nulle impose $\partial_z u=0$. Le terme convectif s’annule donc. Le laplacien vectoriel de $\vec v=u(r)\vec e_z$ est purement axial. Les projections radiale et azimutale de l’équation de Navier–Stokes donnent

$$\partial_rP=0$$

$$\partial_\theta P=0$$

Ainsi, $P$ est uniforme dans chaque section. La projection axiale s’écrit

$$\frac{\mathrm dP}{\mathrm dz}=\frac{\eta}{r}\frac{\mathrm d}{\mathrm dr}\!\left(r\frac{\mathrm du}{\mathrm dr}\right)$$

Le membre de gauche dépend seulement de $z$, celui de droite seulement de $r$. Leur valeur commune est constante. En imposant les pressions d’entrée et de sortie,

$$\boxed{P(z)=P_e-\frac{P_e-P_s}{L}\,z}$$

> [!PIEGE]
> Une vitesse axiale peut varier avec le rayon. L’écoulement présente alors un cisaillement et un rotationnel azimutal $-u'(r)\vec e_\theta$. L’annulation de la composante axiale du rotationnel est compatible avec ce profil. Pour la dépendance de la pression, c’est l’équation radiale de quantité de mouvement qui fournit le résultat.

### Q28

> [!INDICATION]
> Intégrer par rapport à $r$ l’équation issue de la projection axiale de Q27. Fixer les constantes par la régularité sur l’axe et par la condition de paroi.

> [!INDICATION]
> Pour la moyenne, additionner les contributions des anneaux concentriques en utilisant l’aire propre à chacun.

#### Solution

Posons $\Delta P=P_e-P_s$. Après une première intégration de l’équation axiale de Q27, la régularité en $r=0$ annule la constante d’intégration de $r u'(r)$.

$$u'(r)=-\frac{\Delta P}{2\eta L}\,r$$

L’adhérence à la paroi impose $u(R)=0$. Une seconde intégration donne le **profil de Poiseuille**.

$$\boxed{\vec v(r)=\frac{\Delta P}{4\eta L}(R^2-r^2)\,\vec e_z}$$

La moyenne sur la section se calcule en pondérant la vitesse par l’aire $2\pi r\,\mathrm dr$.

$$\bar v=\frac{2}{R^2}\int_0^R u(r)r\,\mathrm dr$$

$$\boxed{\bar v=\frac{\Delta P\,R^2}{8\eta L}}$$

> [!METHODE]
> La constante de la première intégration donnerait un terme en $1/r$ pour la dérivée de vitesse et un logarithme pour la vitesse. La régularité sur l’axe élimine ce terme. Pour le calcul de la moyenne, les couronnes proches de la paroi occupent davantage d’aire que des couronnes de même largeur près du centre. La moyenne vaut la moitié de la vitesse axiale maximale dans ce profil.

### Q29

> [!INDICATION]
> Contrôler que le facteur de Darcy–Weisbach est sans dimension et retrouver sa définition dans la figure 4.

> [!INDICATION]
> Réécrire la perte de charge de Poiseuille en fonction du diamètre et de la vitesse moyenne. Remplacer cette perte de charge dans la définition du facteur.

#### Solution

Le facteur de Darcy–Weisbach inclut la perte de charge $\Delta P$, omise dans le texte de la question et présente dans la formule au bas de la figure 4.

$$\xi=\frac{2D\,\Delta P}{\rho\bar v^2 L}$$

La relation de Poiseuille de Q28 s’écrit en fonction du diamètre

$$\Delta P=\frac{32\eta L\bar v}{D^2}$$

En la substituant dans la définition de $\xi$, on trouve

$$\boxed{\xi=\frac{64}{\mathrm{Re}}}$$

Pour le capillaire de Q26, puis pour une longueur $L=1\,\mathrm{cm}$,

$$\boxed{\xi_{\rm cap}\simeq2{,}7\times10^4}$$

$$\boxed{\Delta P_{\rm cap}\simeq7{,}2\times10^2\,\mathrm{Pa}}$$

> [!PIEGE]
> Le facteur de Darcy–Weisbach est la perte de charge rapportée à une échelle de pression dynamique et au rapport géométrique $L/D$. La très faible vitesse du capillaire rend la pression dynamique très petite. Un grand facteur sans dimension est donc compatible avec une perte de charge finie. En laminaire, la perte de charge effective est proportionnelle à $\bar v$.

### Q30

> [!INDICATION]
> Placer le Reynolds de l’aorte sur le diagramme. Préciser la courbe à utiliser en formulant une hypothèse sur la rugosité et le régime.

> [!INDICATION]
> Une fois le coefficient lu, revenir à la définition de Darcy–Weisbach en gardant le diamètre comme longueur transverse.

#### Solution

On assimile l’aorte à une conduite **hydrauliquement lisse** et l’on retient la branche turbulente. À $\mathrm{Re}\simeq3{,}8\times10^3$, la lecture de cette branche sur la figure 4 donne

$$\boxed{\xi_{\rm aorte}\simeq0{,}04}$$

Le Reynolds est proche de la zone de transition. Cette valeur donne un ordre de grandeur sous les hypothèses indiquées. En prenant $L=15\,\mathrm{cm}$,

$$\Delta P_{\rm aorte}=\xi_{\rm aorte}\frac{L}{D}\frac{\rho\bar v_{\rm aorte}^2}{2}$$

$$\boxed{\Delta P_{\rm aorte}\simeq4\times10^1\,\mathrm{Pa}}$$

> [!METHODE]
> Le diagramme est à axes logarithmiques. Choisir d’abord une courbe de rugosité relative, puis lire l’ordonnée au Reynolds voulu. Près de la transition, garder une précision cohérente avec la lecture et l’hypothèse d’écoulement. L’aorte réelle présente en outre un écoulement pulsé et une paroi déformable, alors que ce calcul applique un modèle de conduite en régime stationnaire.

### Q31

> [!INDICATION]
> Utiliser la vitesse moyenne pour calculer chaque débit, puis former le rapport de la perte de charge au débit.

> [!INDICATION]
> Pour le faisceau de capillaires, raisonner à perte de charge commune et additionner les débits individuels.

#### Solution

Pour chaque vaisseau, le débit volumique et la résistance au point de fonctionnement s’obtiennent par

$$D_V=\pi R^2\bar v$$

$$\mathcal R=\frac{\Delta P}{D_V}$$

On distingue ainsi le rayon $R$ de la résistance $\mathcal R$. Avec les données du capillaire puis de l’aorte,

$$D_{V,\rm cap}\simeq9{,}4\times10^{-14}\,\mathrm{m^3\,s^{-1}}$$

$$D_{V,\rm aorte}\simeq1{,}5\times10^{-4}\,\mathrm{m^3\,s^{-1}}$$

$$\boxed{\mathcal R_{\rm cap}\simeq7{,}6\times10^{15}\,\mathrm{Pa\,s\,m^{-3}}}$$

$$\boxed{\mathcal R_{\rm aorte}\simeq2{,}8\times10^5\,\mathrm{Pa\,s\,m^{-3}}}$$

Pour le capillaire, la loi de Poiseuille donne directement $\mathcal R_{\rm cap}=8\eta L/(\pi R^4)$. Cette résistance est indépendante de la vitesse.

En parallèle, les capillaires identiques partagent la même perte de charge et leurs débits s’additionnent. La résistance du réseau vaut donc $\mathcal R_{\rm cap}/N$. Pour qu’elle égale celle de l’aorte,

$$N=\frac{\mathcal R_{\rm cap}}{\mathcal R_{\rm aorte}}$$

$$\boxed{N\simeq2{,}8\times10^{10}}$$

> [!METHODE]
> Le passage d’un capillaire à un réseau en parallèle se fait en additionnant les conductances, car une même différence de pression agit sur chaque branche. En régime de Poiseuille, la perte de charge est proportionnelle au débit et la résistance est constante. Pour l’aorte modélisée sur la branche turbulente, le rapport de la perte de charge au débit dépend du point de fonctionnement choisi.

## Bilan

- **Optique.** Lire les transitions sur un diagramme d’énergie, décomposer une réponse quadratique en fréquences et relier angle de diffraction, taille de tache et puissance moyenne. Q2 et Q4 se transposent aux conversions de fréquence et aux estimations d’irradiance en régime pulsé.
- **Thermique.** Partir du flux sur la surface d’une coquille, puis distinguer temps d’homogénéisation et temps d’échange. Q8 et Q12 illustrent les deux utilisations de la diffusivité. On peut prévoir une durée à distance donnée ou une distance de pénétration après un temps donné.
- **Acoustique.** S’entraîner à linéariser les équations autour du repos et à retrouver la solution sphérique. En imagerie, repérer quelle coordonnée est limitée par la largeur temporelle de l’impulsion et quelle coordonnée dépend de l’ouverture du détecteur. Q19 à Q23 relient temps de vol, résolution et focalisation électronique.
- **Mécanique des fluides.** Reprendre le signe du Doppler à partir des temps d’arrivée, puis la loi de Poiseuille à partir de l’équation axiale. Dans les applications numériques, repérer la vitesse locale mesurée et la moyenne sur la section, ainsi que les hypothèses de régime et de géométrie qui permettent d’estimer une perte de charge.
