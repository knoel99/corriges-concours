# Centrale-Supélec MP — Physique-chimie 2 2023 · Corrigé guidé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

**Rédaction** · GPT-6.2 Astra Max · vitesse non renseignée

## Présentation du sujet

Deux observations ressemblent à des signatures astrophysiques. Comment savoir si l’on observe l’astre ou l’environnement du télescope ? La partie I fournit deux tests physiques bien différents : comparer une **loi de dispersion** à une trace radio, puis comparer un **temps d’amortissement** à la durée du phénomène. La partie II part de raies correctement identifiées comme celles du potassium : cette identification est exacte, mais ne dit pas où se trouve le potassium.

- **I.A, Q1–Q15 :** partir des équations de Maxwell, passer du champ à la tension mesurée, puis interpréter deux expériences et la réflexion par une grille.
- **I.B, Q16–Q28 :** relier la dynamique des électrons au temps de vol d’une impulsion. Il faut distinguer pulsation, fréquence et vitesse de groupe.
- **I.C, Q29–Q43 :** trouver les modes d’une cavité, calculer son énergie, puis la puissance perdue dans ses parois. Le passage de l’amplitude instantanée à la puissance moyenne est le point délicat.
- **II, Q44–Q52 :** distinguer thermodynamique et cinétique électrochimiques ; terminer par un calcul de solubilité à deux températures.

**Organisation possible des 4 heures :** environ une heure pour I.A, trois quarts d’heure pour I.B, un peu plus d’une heure pour I.C, puis trois quarts d’heure pour la chimie, en réservant le reste aux vérifications. Q14–Q16, Q21–Q23 et Q44–Q45 restent abordables indépendamment de plusieurs des calculs qui les précèdent. Pour les lectures de figures, donner la grandeur mesurée et sa relation au résultat avant de chercher une valeur numérique.

## Partie I — La chasse au péritio

## I.A — Un miroir pour les ondes électromagnétiques

Le fil directeur est une condition aux limites : à la surface d’un métal parfait, le champ électrique **total** ne peut pas avoir de composante tangentielle. Elle permet de prévoir aussi bien la phase de l’onde réfléchie que le fonctionnement d’un miroir grillagé.

**I.A.1)**

### Q1
> [!INDICATION]
> Écrire deux équations de divergence et deux équations de rotationnel. Repérer ensuite les termes qui font intervenir la matière chargée.

#### Solution

En unités SI, avec $\rho$ et $\vec j$ les sources locales :
$$
\begin{aligned}
\nabla\cdot\vec E&=\rho/\varepsilon_0 &&\text{(Maxwell-Gauss)},\\
\nabla\cdot\vec B&=0 &&\text{(flux magnétique)},\\
\nabla\times\vec E&=-\partial_t\vec B &&\text{(Maxwell-Faraday)},\\
\nabla\times\vec B&=\mu_0\vec j+\mu_0\varepsilon_0\partial_t\vec E &&\text{(Maxwell-Ampère)}.
\end{aligned}
$$
Dans une région vide de charges et de courants, on pose $\rho=0$ et $\vec j=\vec 0$. Il reste notamment $\nabla\cdot\vec E=0$ et $\nabla\times\vec B=c^{-2}\partial_t\vec E$. Les autres équations ne changent pas. **Même dans le vide, le rotationnel de $\vec B$ n’est pas nécessairement nul** : le champ électrique peut varier dans le temps.

### Q2
> [!INDICATION]
> Choisir l’équation dont le rotationnel permettra d’éliminer $\vec B$. Utiliser ensuite l’identité du double rotationnel donnée dans le formulaire.

#### Solution

En prenant le rotationnel de Maxwell-Faraday, on obtient
$$\nabla\times(\nabla\times\vec E)=-\partial_t(\nabla\times\vec B).$$
À droite, Maxwell-Ampère dans le vide donne $-c^{-2}\partial_t^2\vec E$. À gauche, le terme $\nabla(\nabla\cdot\vec E)$ s’annule par Maxwell-Gauss : il reste $-\Delta\vec E$. L’équation cherchée est donc
$$\boxed{\Delta\vec E-\frac{1}{c^2}\partial_t^2\vec E=\vec 0.}$$

> [!METHODE]
> Conserver la ligne du double rotationnel. En présence de courants, c’est exactement la même ligne qui donne le terme supplémentaire du plasma en Q18.

### Q3
> [!INDICATION]
> Suivre un point de phase constante. Pour la polarisation, regarder plutôt le champ en un point fixe au cours du temps.

#### Solution

Les plans d’onde sont $x=\mathrm{constante}$. Pour suivre une crête, on impose $\omega t-kx=\mathrm{constante}$ ; elle avance avec $\mathrm dx/\mathrm dt=\omega/k>0$. La propagation se fait **vers $+x$**. En un point fixe, l’extrémité de $\vec E$ oscille sur une droite parallèle à $Oy$ : la polarisation est **rectiligne selon $Oy$**.

Dans l’équation de d’Alembert, la dérivée seconde en $x$ multiplie le champ par $-k^2$ et celle en $t$ par $-\omega^2$. Pour une onde non nulle, $k^2=\omega^2/c^2$, donc **$k=\omega/c$** avec le choix $k>0$ du sujet.

### Q4
> [!INDICATION]
> Écrire la loi d’Ohm locale sous la forme « champ = résistivité × courant ».

#### Solution

Un conducteur parfait a une résistivité nulle, ou une conductivité infinie dans le modèle limite. Pour une densité de courant volumique finie, $\vec E=\vec j/\sigma_{\rm el}$ tend vers zéro. Ainsi **le champ électrique est nul dans le volume du conducteur parfait**. Cela n’interdit pas l’existence d’un courant de surface.

> [!PIEGE]
> Maxwell-Faraday donne alors $\partial_t\vec B=\vec 0$ dans le volume. La nullité du champ magnétique lui-même suppose l’absence de champ statique préexistant ; le sujet l’impose pour la réflexion étudiée.

### Q5
> [!INDICATION]
> Projeter la relation de passage électrique sur le plan de la plaque. Sur quel champ cette condition porte-t-elle : incident, réfléchi ou résultant ?

> [!INDICATION]
> L’annulation à la surface doit avoir lieu à tout instant, et non à une seule date.

#### Solution

Le saut de $\vec E$ étant normal à la surface, la composante tangentielle ne saute pas. Elle est nulle dans le conducteur : elle doit donc s’annuler du côté du vide. Or l’onde incidente vaut $E_0\cos(\omega t)\vec u_y$ à la surface. Elle ne convient pas seule.

L’onde réfléchie est plane dans le vide : son champ est perpendiculaire à $Ox$, donc entièrement tangent. En $x=0$, il faut avoir
$$\vec E_{0r}\cos(\omega't)=-E_0\cos(\omega t)\vec u_y.$$
D’où $\omega'=\omega$ pour des pulsations positives, et $\vec E_{0r}=-E_0\vec u_y$. Dans le même milieu, Q3 impose $k'=k$. Finalement,
$$\boxed{\vec E_r=-E_0\cos(\omega t+kx)\vec u_y.}$$
Le signe **dans la phase** indique une propagation vers $-x$. Le signe **devant le cosinus** traduit l’inversion du champ à la réflexion ; il ne change pas la direction de polarisation $Oy$.

### Q6
> [!INDICATION]
> Calculer le champ magnétique de chaque onde progressive séparément. Le vecteur unitaire de propagation n’est pas le même pour les deux calculs.

#### Solution

Pour l’onde incidente, $\vec B_i$ est dirigé suivant $\vec u_z$ avec pour coefficient $E_0\cos(\omega t-kx)/c$. Pour l’onde réfléchie, les changements de signe de la direction de propagation et de l’amplitude électrique se compensent dans le produit vectoriel. Le coefficient de $\vec u_z$ est alors $E_0\cos(\omega t+kx)/c$.

La différence des cosinus donne le champ électrique, leur somme le champ magnétique :
$$\boxed{\vec E=2E_0\sin(kx)\sin(\omega t)\vec u_y,}$$
$$\boxed{\vec B=\frac{2E_0}{c}\cos(kx)\cos(\omega t)\vec u_z.}$$
Les dépendances spatiale et temporelle sont séparées. À la surface se trouvent un nœud électrique et un ventre magnétique. **L’onde est stationnaire** ; le flux d’énergie moyen dans la direction $Ox$ est nul.

**I.A.2)**

### Q7
> [!INDICATION]
> Le boîtier moyenne le carré du champ, pas le champ. Quelle distance sépare deux minima consécutifs de ce carré ?

> [!INDICATION]
> Mesurer plusieurs intervalles ensemble ; compter les intervalles et non les points qui les délimitent.

#### Solution

L’origine de Q6 est sur la plaque. À la position de l’antenne, il faut donc prendre $x=d-D$. Comme la moyenne temporelle de $\sin^2(\omega t)$ vaut $1/2$,
$$U(d)=2\alpha E_0^2\sin^2\!\big(k(d-D)\big),$$
où $\alpha$ est le coefficient de détection. Deux minima correspondent à un changement de $k(d-D)$ de $\pi$ : l’interfrange est $\pi/k=\lambda/2$. La valeur approximative de $D$ n’a pas d’incidence sur ce pas.

Les cinq creux discernables sur la figure 3 délimitent quatre pas, sur environ $5{,}5\ \mathrm{cm}$ à la précision de lecture de l’extrait. On en déduit $\lambda\simeq2{,}75\ \mathrm{cm}$, puis
$$\boxed{f=\frac{4c}{2\Delta d}\simeq10{,}9\ \mathrm{GHz},}$$
soit environ $11\ \mathrm{GHz}$. Ce sont les abscisses des creux qui importent : des hauteurs de pics variables n’empêchent pas cette estimation.

### Q8
> [!INDICATION]
> Attribuer une incertitude aux abscisses lues. La distance utilisée en Q7 est une différence de deux abscisses.

> [!INDICATION]
> Pour comparer deux résultats indépendants, rapporter la différence à son incertitude-type, en utilisant la même unité partout.

#### Solution

Il n’y a pas de série de lectures répétées. On explicite donc un **modèle de lecture** : par exemple, chaque creux extrême est localisé à $0{,}2\ \mathrm{cm}$ près, intervalle estimé au vu de l’étalement des points. Avec une loi rectangulaire sur cet intervalle de demi-largeur $h$, l’incertitude-type est $h/\sqrt 3$. En supposant les erreurs de localisation indépendantes, il vient
$$u(\Delta d)=\sqrt{\frac{2}{3}}\,h\simeq0{,}16\ \mathrm{cm}.$$
Comme $f$ est inversement proportionnelle à $\Delta d$, les incertitudes-types relatives sont égales au premier ordre :
$$u(f)=10{,}9\,\frac{0{,}16}{5{,}5}\ \mathrm{GHz}\simeq0{,}3\ \mathrm{GHz}.$$
On compare **les valeurs non arrondies à l’unité**. En combinant cette incertitude et les $0{,}6\ \mathrm{GHz}$ du constructeur,
$$\boxed{E_N=\frac{|10{,}9-11|}{\sqrt{0{,}32^2+0{,}6^2}}\simeq0{,}1.}$$
L’écart est inférieur à 2 : **pas d’incompatibilité mise en évidence**. Une autre estimation raisonnable de $h$ change la valeur numérique de $E_N$ ; il n’y a pas une incertitude de lecture unique imposée par le texte.

> [!PIEGE]
> Le constructeur a déjà converti sa demi-largeur de tolérance en incertitude-type. Il ne faut pas diviser les $0{,}6\ \mathrm{GHz}$ une seconde fois par $\sqrt 3$.

**I.A.3)**

### Q9
> [!INDICATION]
> Suivre deux trajets distincts menant de l’émetteur au même récepteur, chacun avec une réflexion sur l’une des plaques métalliques.

#### Solution

Les plaques $\mathrm P_1$ et $\mathrm P_2$ renvoient chacune l’onde vers S. À l’aller, S fournit une onde transmise dans l’un des bras et une onde réfléchie dans l’autre. Au retour, une partie de chacune est dirigée vers R. S joue donc les rôles de **séparatrice et de recombinatrice**. Ce montage est un **Michelson** en ondes centimétriques. Déplacer un seul miroir modifie la différence de marche sans modifier la fréquence de l’émetteur.

### Q10
> [!INDICATION]
> Écrire les deux champs au récepteur avec la même pulsation et deux phases. Développer le carré de leur somme avant de moyenner.

#### Solution

Pour deux champs colinéaires d’amplitudes $A_1,A_2$, chaque bras seul donne $U_j=\alpha A_j^2/2$. Le terme croisé dans la tension à deux bras est $\alpha A_1A_2\cos(\phi_2-\phi_1)$. Le miroir mobile est parcouru à l’aller et au retour : la variation de phase est $2kx$ au signe près. Le signe n’importe pas dans la formule suivante, où $\phi_0$ absorbe le choix d’origine et les phases de réflexion :
$$\boxed{U=U_1+U_2+2\sqrt{U_1U_2}\cos(4\pi x/\lambda+\phi_0).}$$
Deux maxima successifs correspondent à une augmentation de $2\pi$ de la phase. Leur espacement est donc $i_x=\lambda/2$. La succession des oscillations sur la figure 4 donne $i_x$ de l’ordre de $1{,}4\ \mathrm{cm}$. Ainsi **$f=c/(2i_x)\simeq11\ \mathrm{GHz}$**, en accord avec l’autre expérience.

> [!METHODE]
> En Q7 on déplaçait le détecteur entre des nœuds fixes. Ici on déplace un miroir et le détecteur reste fixe. Le facteur 2 a une interprétation différente dans les deux montages.

### Q11
> [!INDICATION]
> Comparer la modulation à la valeur moyenne. Que faudrait-il, en particulier, pour annuler complètement le champ à un minimum ?

#### Solution

Une lecture représentative de la courbe donne des maxima voisins de $6\ \mathrm V$ et des minima de l’ordre de $2\ \mathrm V$. Le contraste est donc approximativement
$$\boxed{\mathcal C=\frac{U_{\max}-U_{\min}}{U_{\max}+U_{\min}}\simeq\frac{6-2}{6+2}=0{,}5.}$$
Dans le modèle de Q10, $\mathcal C=2\sqrt{U_1U_2}/(U_1+U_2)$. Pour atteindre 1, il faut $U_1=U_2$ : à l’opposition de phase, les champs doivent être de même amplitude pour s’annuler. Une différence de distance ou de couplage au récepteur peut déséquilibrer les deux bras. Des trajets parasites ou un fond de détection peuvent également relever les minima. La courbe seule ne permet pas de choisir une cause unique.

**I.A.4)**

### Q12
> [!INDICATION]
> Préciser de quel côté vers quel côté pointe la normale. Utiliser le champ magnétique résultant, évalué en $x=0^-$.

#### Solution

Du vide (milieu 1) au métal (milieu 2), $\vec n_{1\to2}=\vec u_x$. Le champ intérieur est nul et le champ extérieur à la surface est $2E_0\cos(\omega t)\vec u_z/c$. Il faut donc que $\mu_0\vec j_s\times\vec u_x$ soit égal à l’opposé de ce dernier. Comme $\vec u_y\times\vec u_x=-\vec u_z$, on obtient
$$\boxed{\vec j_s=\frac{2E_0}{\mu_0 c}\cos(\omega t)\vec u_y.}$$
Ce courant est une densité **surfacique**, en $\mathrm{A\,m^{-1}}$. Les charges mobiles mises en mouvement à la surface rayonnent : c’est l’origine physique de l’onde réfléchie.

### Q13
> [!INDICATION]
> Décomposer le champ incident dans une base du plan de la grille dont un axe est parallèle aux barreaux. Quelle composante peut engendrer le courant de Q12 ?

#### Solution

Notons $\vec s$ la direction des fils. Un courant peut se former le long de $\vec s$ et assurer la réflexion de la composante électrique correspondante. Dans le modèle admis, rien de tel n’est possible perpendiculairement aux fils. L’amplitude transmise est donc la projection de l’amplitude incidente sur la direction perpendiculaire aux barreaux dans leur plan :
$$\boxed{\vec E_t=E_0\big[\vec u_y-(\vec u_y\cdot\vec s)\vec s\big]\cos(\omega t-kx).}$$

| Orientation des barreaux | Observation derrière la grille |
|---|---|
| Selon $Oy$, parallèles au champ | Pas d’onde transmise dans le modèle idéal. |
| Selon $Oz$, perpendiculaires au champ | Onde incidente intégralement transmise : même phase, même amplitude et même polarisation. |
| Cas n°3, à $45^\circ$ | Onde vers $+x$, d’amplitude $E_0/\sqrt 2$, polarisée à angle droit des barreaux dans le plan $yOz$. |

Dans le troisième cas, si les fils suivent $\vec u_y+\vec u_z$, le champ transmis a pour amplitude vectorielle $E_0(\vec u_y-\vec u_z)/2$. On change le signe devant $\vec u_z$ pour l’inclinaison symétrique des fils. La puissance transmise vaut la moitié de la puissance incidente. Pour les cas n°1 et n°2, le tableau donne les réponses sans supposer un ordre entre les deux dessins dont les traits ont disparu de l’extraction.

### Q14
> [!INDICATION]
> Chercher l’élément d’optique qui réalise une projection du champ électrique sur une droite.

#### Solution

Il s’agit d’un **polariseur rectiligne** ; on peut aussi utiliser la grille comme analyseur d’une polarisation inconnue. L’axe passant correspond à la direction qui **ne peut pas** porter le courant, donc à la perpendiculaire aux fils, dans le plan de la grille.

**I.A.5)**

### Q15
> [!INDICATION]
> Un miroir centimétrique a-t-il besoin d’être plein à l’échelle du millimètre ? Penser également à une onde dont on ne connaît pas la polarisation.

#### Solution

On réalise une armature de forme parabolique, recouverte d’un **grillage métallique avec deux directions de fils**. Le pas des mailles est choisi très petit devant la plus courte longueur d’onde à réfléchir : la surface se comporte alors comme un conducteur continu à l’échelle de l’onde. Contrairement à une simple série de fils parallèles, elle peut porter un courant pour les deux composantes du champ tangentiel.

La précision de forme importe aussi : des défauts petits devant la longueur d’onde limitent les différences de phase au foyer. La solution grillagée réduit la masse à supporter et la prise au vent, deux avantages déterminants pour une antenne de cent mètres.

## I.B — L’énigme des péritios

Dans cette partie, la matière n’impose plus une condition de surface : ses électrons portent un courant **dans le volume**. On va d’abord travailler à densité fixée, puis sommer les temps de propagation à travers des régions de densités éventuellement différentes.

**I.B.1)**

### Q16
> [!INDICATION]
> Calculer la divergence d’un champ transverse qui dépend seulement de $x$ et de $t$.

#### Solution

La dérivée spatiale de l’exponentielle de l’onde fait apparaître $-ik\vec u_x$. La divergence du champ complexe vaut donc $-ik\underline E_x$, qui est nulle par transversalité. Par Maxwell-Gauss, $\rho=0$ **localement**, et non seulement après une intégration sur le plasma entier.

Les ions, immobiles, ont conservé leur densité $n_c=n$. Comme $\rho=e(n_c-n_e)$, il en résulte **$n_e=n$**. Les électrons peuvent avoir une vitesse transverse sans qu’il y ait de compression de leur population.

### Q17
> [!INDICATION]
> Écrire l’équation du mouvement d’un électron, puis former la densité de courant en tenant compte du signe de sa charge.

#### Solution

L’équation linéarisée du mouvement sous la seule force électrique est $m\partial_t\vec v=-e\vec E$. Avec la convention temporelle de l’énoncé,
$$\underline{\vec v}=-\frac{e}{im\omega}\underline{\vec E}.$$
La densité de courant est le produit de la densité numérique, de la charge et de la vitesse. Seuls les électrons bougent ; il vient $\underline{\vec j}=-ne\underline{\vec v}$. D’où
$$\boxed{\underline{\theta}_B=\frac{ne^2}{im\omega}=-i\frac{ne^2}{m\omega}.}$$
La conductivité est purement imaginaire : le courant est en quadrature avec le champ. Sans collisions dans ce modèle, il n’y a pas de puissance moyenne dissipée par ce courant.

### Q18
> [!INDICATION]
> Refaire Q2 sans supprimer $\vec j$ de Maxwell-Ampère. Remplacer seulement ensuite les dérivées par leurs multiplicateurs complexes.

#### Solution

Le double rotationnel électrique vaut encore $-\Delta\vec E$, car la neutralité a été démontrée en Q16. Le second membre de Maxwell-Faraday fait cette fois apparaître aussi la dérivée du courant :
$$\Delta\vec E=\mu_0\partial_t\vec j+c^{-2}\partial_t^2\vec E.$$
Sur l’onde plane, $\Delta$ multiplie par $-k^2$ et $\partial_t$ par $i\omega$. Après division par l’amplitude commune,
$$-k^2=i\mu_0\omega\underline{\theta}_B-\frac{\omega^2}{c^2}.$$
Le premier terme du second membre est réel et positif, égal à $\mu_0ne^2/m$. On utilise enfin $\mu_0 c^2=1/\varepsilon_0$ :
$$\boxed{k^2=\frac{\omega^2-\omega_p^2}{c^2},\qquad \omega_p^2=\frac{ne^2}{m\varepsilon_0}.}$$

> [!METHODE]
> Tester la limite $n\to0$ : le terme de matière doit disparaître et on doit retrouver la relation du vide.

### Q19
> [!INDICATION]
> Distinguer nombre d’onde réel non nul, nombre d’onde nul et nombre d’onde imaginaire pur.

#### Solution

Pour propager une phase suivant $x$, il faut ici $k^2>0$. La **bande de propagation** est donc $\omega>\omega_p$. Pour $\omega<\omega_p$, on peut avoir un champ pénétrant dans le plasma, mais il décroît spatialement au lieu de propager une phase : c’est un champ évanescent. À $\omega=\omega_p$, $k=0$ ; c’est la coupure, non un cas ordinaire de propagation.

### Q20
> [!INDICATION]
> Dériver la relation de dispersion sous la forme $\omega^2(k)$, pour un milieu donné.

#### Solution

La vitesse de groupe est la dérivée de la pulsation par rapport au nombre d’onde. La différentiation à $\omega_p$ fixée donne $2\omega\,\mathrm d\omega=2c^2k\,\mathrm dk$, d’où $v_g=c^2k/\omega$. En remplaçant $k$ par la racine positive de Q18 :
$$\boxed{v_g=c\sqrt{1-(\omega_p/\omega)^2}.}$$
Elle tend vers zéro à la coupure et vers $c$ à haute fréquence. C’est la vitesse à employer pour dater l’arrivée d’une composante d’une **impulsion**, par opposition à la vitesse de phase $\omega/k$.

**I.B.2)**

### Q21
> [!INDICATION]
> Une fréquence fixée suffit-elle à déterminer une vitesse sans connaître la densité du milieu ?

#### Solution

Non : la pulsation plasma dépend de la densité locale, qui peut varier entre l’astre et la Terre. Une composante de fréquence fixée traverse donc des portions de trajet à des vitesses différentes. Le temps total est **la somme des temps locaux** $\mathrm d\ell/v_g(\ell,\omega)$. On ne peut écrire $L/v_g$ avec une unique vitesse locale que si celle-ci est constante sur le trajet.

### Q22
> [!INDICATION]
> Examiner la limite de l’intégrande avant l’intégration.

#### Solution

Pour une densité finie, $\omega_p^2/\omega^2$ tend vers zéro à haute fréquence. L’intégrande tend donc vers $1/c$ quelle que soit la région traversée. Il vient **$t(\infty)=L/c$**. Ce temps de référence est celui qu’aurait mis la lumière dans le vide pour parcourir $L$ ; ce n’est pas la date d’émission du signal.

### Q23
> [!INDICATION]
> Comparer les temps élémentaires sur le même élément de longueur, dans le vide et dans le plasma.

#### Solution

Dans la bande de propagation, $v_g\le c$. Chaque élément de trajet prend donc un temps au moins égal à $\mathrm d\ell/c$. Après intégration, **$\tau(\omega)=t(\omega)-L/c\ge0$**. Il est strictement positif pour une fréquence finie si l’onde traverse effectivement du plasma sur une distance non nulle. Concrètement, $\tau$ est le retard par rapport à l’arrivée qu’aurait une composante de fréquence arbitrairement élevée partie au même instant.

### Q24
> [!INDICATION]
> Convertir d’abord la densité en unités SI et évaluer la fréquence plasma. En déduire le petit paramètre à utiliser.

> [!INDICATION]
> C’est l’inverse de la vitesse qui intervient dans le temps de vol. Développer cet inverse avant d’intégrer.

#### Solution

Un mètre cube contient $10^6$ centimètres cubes : $10^{-4}\ \mathrm{cm^{-3}}$ correspond à $10^2\ \mathrm{m^{-3}}$. On obtient $\omega_p\simeq5{,}6\times10^2\ \mathrm{s^{-1}}$, soit $f_p\simeq90\ \mathrm{Hz}$. Le rapport $(f_p/f)^2$ est extrêmement petit au gigahertz.

Au premier ordre dans ce rapport, le temps par unité de longueur est
$$\frac{1}{v_g}\simeq\frac{1}{c}\left(1+\frac{\omega_p^2(\ell)}{2\omega^2}\right).$$
La contribution du premier terme est exactement $t(\infty)$. Dans le second, $\omega$ est constant sur le trajet mais $\omega_p^2$ est proportionnel à la densité locale. Ainsi,
$$\tau\simeq\frac{e^2}{2cm\varepsilon_0\omega^2}\int_0^L n_e(\ell)\,\mathrm d\ell.$$
En introduisant $f$ en hertz, on obtient
$$\boxed{\tau(f)\simeq A\frac{\mathrm{DM}}{f^2},\qquad A=\frac{e^2}{8\pi^2\varepsilon_0mc}.}$$

### Q25
> [!INDICATION]
> Déterminer l’unité de $A$ à partir de la loi du retard : elle fournit un contrôle indépendant du calcul numérique.

#### Solution

La mesure de dispersion est une densité volumique intégrée sur une longueur : sa dimension est celle d’un nombre par unité d’aire. Il faut donc que $A$ s’exprime en $\mathrm{m^2\,s^{-1}}$ pour obtenir un temps avec $f$ en hertz. La substitution dans l’expression de Q24 donne
$$\boxed{A\simeq1{,}34\times10^{-7}\ \mathrm{m^2\,s^{-1}}.}$$
Le facteur $4\pi^2$ provenant de $\omega^2=(2\pi f)^2$ est essentiel. Cette valeur numérique de $A$ ne s’utilise pas telle quelle avec une fréquence exprimée en gigahertz.

### Q26
> [!INDICATION]
> Pour une même émission à plusieurs fréquences, chercher quelle partie de l’impulsion a le moins de retard.

#### Solution

Une haute fréquence a un retard plus faible ; elle atteint donc le récepteur en premier. En traçant la fréquence reçue en fonction du temps, on attend une dérive **des hautes vers les basses fréquences**, comme celle décrite pour le péritio. L’accord est qualitatif. Pour tester spécifiquement la loi en $1/f^2$, il faudrait comparer plusieurs dates à la loi et pas seulement constater que la fréquence décroît.

### Q27
> [!INDICATION]
> La date de réception à une seule fréquence contient une constante inconnue. Chercher une opération sur deux points de la trace qui élimine cette constante.

> [!INDICATION]
> Convertir séparément le parsec en mètres et la densité par centimètre cube en densité par mètre cube.

#### Solution

On suit la crête du signal dans le diagramme temps-fréquence. Appelons $t_h$ la date correspondant à une fréquence haute $f_h$ et $t_b$ celle correspondant à une fréquence basse $f_b$. La loi à tester est $t_{\rm reçu}(f)=t_0+A\,\mathrm{DM}/f^2$, avec une constante $t_0$ inconnue. La différence des dates fixe directement le coefficient :
$$\boxed{\mathrm{DM}_{\rm SI}=\frac{t_b-t_h}{A(f_b^{-2}-f_h^{-2})}.}$$
Les deux différences sont positives. On introduit les dates en secondes et les fréquences en hertz. Comme $1\ \mathrm{pc\,cm^{-3}}$ correspond à $3{,}086\times10^{16}\times10^6\ \mathrm{m^{-2}}$, la valeur en unités astronomiques est la valeur SI divisée par $3{,}086\times10^{22}$.

**Ce que l’on peut chiffrer sans la crête de la figure 6.** Le texte donne une ancienne bande de réception de $400\ \mathrm{MHz}$ centrée sur $1382\ \mathrm{MHz}$. Si le signal balaie toute cette bande, la différence des inverses des carrés des fréquences extrêmes vaut environ $0{,}316\ \mathrm{GHz^{-2}}$. Les deux expressions correspondantes sont alors
$$
\begin{aligned}
\mathrm{DM}_{\rm SI}&\simeq 2{,}36\times10^{25}\frac{t_b-t_h}{1\ \mathrm s}\ \mathrm{m^{-2}},\\
\mathrm{DM}&\simeq \frac{t_b-t_h}{1{,}31\ \mathrm{ms}}\ \mathrm{pc\,cm^{-3}}.
\end{aligned}
$$
Pour une dérive de quelques centaines de millisecondes, cela place l’échelle vers $10^{25}\ \mathrm{m^{-2}}$, soit quelques centaines de $\mathrm{pc\,cm^{-3}}$. La bande **disponible** n’est toutefois pas nécessairement la bande **balayée**. Ni le couple de fréquences ni le délai ne peuvent être lus sur la figure extraite : cette estimation conditionnelle ne remplace pas leur mesure.

> [!METHODE]
> Avec plusieurs points de la crête, ajuster une droite à $t_{\rm reçu}$ en fonction de $1/f^2$. La pente donne $A\,\mathrm{DM}$ et les écarts à la droite renseignent sur la pertinence du modèle.

### Q28
> [!INDICATION]
> Distinguer les deux affirmations : « une origine est compatible avec la dispersion » et « la dispersion établit cette origine ».

#### Solution

L’échelle du retard n’est pas manifestement incompatible avec une dispersion de quelques centaines de $\mathrm{pc\,cm^{-3}}$. **On ne peut pas exclure une origine extragalactique sur ce seul critère.** Inversement, la loi de temps de vol a été déduite en supposant des composantes émises ensemble. Une source locale qui change de fréquence au cours du temps peut imiter une dispersion.

Les directions sous l’horizon et la concentration des événements pendant les heures de bureau constituent des tests d’une autre nature : ils portent sur la localisation et l’activité de la source, pas seulement sur la forme de son signal.

## I.C — Le four à micro-ondes

On change deux fois de modèle. Les parois parfaites permettent de trouver les modes et l’énergie stockée ; les parois de conductivité finie permettent de calculer les pertes. Il sera légitime de combiner les deux calculs si la perte d’énergie par oscillation est faible.

**I.C.1)**

### Q29
> [!INDICATION]
> Dresser la liste des composantes tangentielles sur une face $x=\mathrm{constante}$. Recommencer par permutation des coordonnées.

#### Solution

Sur les parois $x=0$ et $x=a$, ce sont $E_y$ et $E_z$ qui sont tangents, non $E_x$. La forme proposée assure déjà l’annulation en $x=0$ grâce au facteur $\sin(k_x x)$. L’annulation sur la seconde face impose $\sin(k_xa)=0$ pour des composantes tangentielles non identiquement nulles. Si seule la composante normale $E_x$ existe, la divergence nulle impose son indépendance en $x$, soit $k_x=0$. Le raisonnement est le même pour les autres axes :
$$\boxed{k_x=m\pi/a,\qquad k_y=n\pi/b,\qquad k_z=\ell\pi/d.}$$
Les indices sont entiers non négatifs. Si l’un est nul, seule peut survivre la composante normale aux faces correspondantes. Deux indices nuls rendraient le champ proposé identiquement nul. Lorsque les trois sont positifs, la divergence fournit aussi la contrainte $k_xE_1+k_yE_2+k_zE_3=0$.

> [!PIEGE]
> Une paroi métallique n’impose pas que le champ extérieur entier s’annule. Une composante normale peut être portée par une charge de surface ; ce point explique les taches près des bords en Q31.

### Q30
> [!INDICATION]
> Appliquer le laplacien à un produit de trois fonctions sinusoïdales, chacune d’une coordonnée différente.

#### Solution

La dérivée seconde suivant chaque direction fait apparaître l’opposé du carré du nombre d’onde correspondant, que le facteur soit un sinus ou un cosinus. Le laplacien d’une composante est donc $-(k_x^2+k_y^2+k_z^2)$ fois cette composante. D’après l’équation d’onde dans le vide, cette somme des carrés doit valoir $\omega^2/c^2$. La fréquence d’un mode est ainsi
$$\boxed{f_{mn\ell}=\frac{c}{2}\sqrt{\left(\frac m a\right)^2+\left(\frac n b\right)^2+\left(\frac{\ell}{d}\right)^2}.}$$
La formule additionne **des carrés** : on n’additionne pas les fréquences des trois oscillations spatiales.

### Q31
> [!INDICATION]
> Les taches révèlent un échauffement. Pour les interpréter, étudier le carré du champ sur chaque coupe, et non le signe du champ.

> [!INDICATION]
> Sur la coupe $x=a/2$, examiner séparément le bord $y=0$ et le bord $z=0$. La paroi sélectionne une composante différente sur chacun.

#### Solution

Les zones bleues ont été assez chauffées pour déshydrater le sel. Elles repèrent donc des régions de fort champ électrique, avec un effet de seuil ; elles ne constituent pas une mesure calibrée de $E$. Dans une direction de longueur $a$, par exemple, un facteur $\sin^2(m\pi x/a)$ présente $m$ ventres espacés de $a/m$. Il faut compter des répétitions de la **même famille** de taches : deux composantes différentes peuvent produire deux familles intercalées.

Le test fréquentiel seul est insuffisant. Avec les trois dimensions en mètres, Q30 donne notamment :

| Triplet | Fréquence calculée | Compatible avec la fréquence arrondie $2{,}45\ \mathrm{GHz}$ ? |
|---|---:|---|
| $(3,2,3)$ | $2{,}451\ \mathrm{GHz}$ | Oui |
| $(5,1,2)$ | $2{,}452\ \mathrm{GHz}$ | Oui |

Voici comment les départager sur la figure. Pour ces deux modes, $m$ est impair. À mi-largeur, $\cos(m\pi/2)=0$ et $\sin^2(m\pi/2)=1$. Le champ $E_x$ ne contribue donc pas à la figure 8b ; les deux autres composantes, orthogonales, donnent
$$2\langle E^2\rangle=E_2^2\cos^2(k_y y)\sin^2(k_z z)+E_3^2\sin^2(k_y y)\cos^2(k_z z).$$

- Sur $y=0$, $E_z$ est tangentiel et nul. L’intensité due à $E_y$ est maximale en $z=(j+1/2)d/\ell$, pour $j=0,\ldots,\ell-1$ : il y a **$\ell$ ventres** sur ce bord si la composante est excitée.
- Sur $z=0$, $E_y$ est tangentiel et nul. Cette fois les maxima de $E_z$ se trouvent en $y=(j+1/2)b/n$ : il y a **$n$ ventres** sur ce bord si la composante est excitée.
- Au coin des deux parois, aucun des deux champs ne subsiste. Dans la coupe, les maxima du premier terme correspondent à des minima du second et réciproquement : les familles sont décalées suivant $y$ et $z$.

Trois ventres sur le premier bord et deux sur le second indiqueraient $(3,2,3)$ parmi les deux candidats. Deux ventres puis un indiqueraient $(5,1,2)$. Le nombre de répétitions suivant $x$ se contrôle sur les coupes 8a ou 8c. **Les taches ne figurent pas dans le texte extrait** : le mode observé ne peut pas être désigné de façon fiable en choisissant simplement la fréquence calculée la plus proche.

**I.C.2)**

### Q32
> [!INDICATION]
> Partir de Maxwell-Faraday : le champ donné est stationnaire, et la formule de structure d’une seule onde progressive ne s’applique pas au champ total.

#### Solution

Notons $k=n\pi/a$. Seule la composante suivant $Oz$ du rotationnel électrique est non nulle, et elle vaut $\partial_x E_y$. On en déduit
$$\partial_t B_z=-kE_0\cos(kx)\sin(\omega t).$$
L’intégration en temps donne un cosinus avec un signe positif. Sans composante statique additionnelle, et puisque $\omega=ck$ pour ce mode à une dimension, on trouve
$$\boxed{\vec B=B_0\cos(kx)\cos(\omega t)\vec u_z,\qquad B_0=E_0/c.}$$
Un ventre magnétique se trouve sur chacune des deux parois, là où le champ électrique tangentiel est nul.

### Q33
> [!INDICATION]
> Intégrer les deux contributions à la densité d’énergie à un instant donné. Ne pas commencer par une moyenne temporelle.

#### Solution

Les énergies électrique et magnétique sont les intégrales sur le volume de $\varepsilon_0 E^2/2$ et de $B^2/(2\mu_0)$. La section est constante et les deux intégrales spatiales de sinus carré ou cosinus carré valent $a/2$, car la cavité contient un nombre entier de demi-longueurs d’onde. On obtient
$$
\begin{aligned}
W_E(t)&=\frac{\varepsilon_0 E_0^2 Sa}{4}\sin^2(\omega t),\\
W_B(t)&=\frac{B_0^2 Sa}{4\mu_0}\cos^2(\omega t).
\end{aligned}
$$
Les coefficients sont identiques puisque $E_0=cB_0$. La somme est donc **indépendante de l’instant** :
$$\boxed{W=\frac{SaB_0^2}{4\mu_0}.}$$
La constance n’est pas seulement vraie en moyenne : l’énergie passe de la forme électrique à la forme magnétique dans une cavité fermée sans pertes.

**I.C.3)**

### Q34
> [!INDICATION]
> Dans Maxwell-Ampère, comparer les amplitudes des deux termes qui ont la dimension d’une densité de courant.

#### Solution

Le courant de conduction a pour amplitude $\sigma E$, le courant de déplacement $\varepsilon_0\omega E$. Le rapport à tester en régime sinusoïdal est donc
$$r=\frac{2\pi f\varepsilon_0}{\sigma}.$$
Ici $\varepsilon_0 f\simeq2{,}2\times10^{-2}\ \mathrm{S\,m^{-1}}$ contre $\sigma=1{,}5\times10^6\ \mathrm{S\,m^{-1}}$. Même avec le facteur $2\pi$, $r\simeq9{,}1\times10^{-8}$. Le courant de déplacement est négligeable dans le métal :
$$\boxed{\nabla\times\vec B\simeq\mu_0\vec j=\mu_0\sigma\vec E.}$$
Cette approximation concerne les **parois**, pas le vide de la cavité.

### Q35
> [!INDICATION]
> Prendre le rotationnel de l’équation simplifiée de Q34. Observer l’ordre de la dérivée temporelle dans l’équation obtenue.

#### Solution

Le double rotationnel de $\vec B$ se réduit à $-\Delta\vec B$ puisque $\nabla\cdot\vec B=0$. À droite, pour un métal homogène, il apparaît $\mu_0\sigma\nabla\times\vec E=-\mu_0\sigma\partial_t\vec B$. On trouve l’équation de **diffusion magnétique** :
$$\boxed{\partial_t\vec B=D_m\Delta\vec B,\qquad D_m=\frac{1}{\mu_0\sigma}.}$$
Avec $D_m>0$, une modulation spatiale sinusoïdale libre s’atténue au lieu de se reconstituer. Sous $t\mapsto-t$, la dérivée première change de signe et l’équation ne garde pas sa forme : l’évolution est irréversible. L’équation de la chaleur présente la même structure avec la diffusivité thermique.

### Q36
> [!INDICATION]
> Transformer l’équation de diffusion en équation différentielle pour l’amplitude. Pour choisir une racine carrée complexe, vérifier à la fois son carré et le comportement à grande profondeur.

#### Solution

Il faut d’abord lever une incohérence de direction : une solution strictement selon $\vec u_z$ ne peut pas avoir une valeur non nulle selon $\vec u_y$ en surface. Prenons une même direction tangentielle $\vec u_t$ pour le champ imposé et pour la solution. On peut retenir $\vec u_z$ pour rester cohérent avec Q32, ou $\vec u_y$ pour respecter la condition en surface telle qu’elle est imprimée. Le calcul scalaire est identique.

L’amplitude complexe $f(x)$ vérifie
$$f''-i\mu_0\sigma\omega f=0.$$
Puisque $(1+i)^2=2i$, on pose $\delta=\sqrt{2/(\mu_0\sigma\omega)}$. Les solutions élémentaires sont alors $\exp[\pm(1+i)x/\delta]$. Dans le demi-espace $x>0$, on écarte l’exponentielle croissante ; la condition $f(0)=B_0$ fixe le coefficient de l’autre. En prenant la partie réelle du champ complexe,
$$\boxed{\vec B=B_0e^{-x/\delta}\cos(\omega t-x/\delta)\vec u_t.}$$

### Q37
> [!INDICATION]
> Séparer ce qui affecte l’amplitude de ce qui affecte la phase. Donner une définition quantitative de la longueur de pénétration.

#### Solution

À mesure que $x$ augmente, la phase locale retarde de $x/\delta$ radians et l’amplitude est multipliée par $e^{-x/\delta}$. Il s’agit d’un champ harmonique fortement atténué dans le métal. À $x=\delta$, son amplitude vaut $B_0/e$ : **$\delta$ est l’épaisseur de peau**. Elle décroît comme $1/\sqrt{\omega}$ : à plus haute fréquence, le champ pénètre moins profondément.

> [!PIEGE]
> Le carré de l’amplitude décroît comme $e^{-2x/\delta}$. C’est cette seconde exponentielle qu’il faudra intégrer pour une puissance.

### Q38
> [!INDICATION]
> Partir de la puissance de la force électrique sur une charge et sommer par unité de volume.

#### Solution

La puissance reçue par une charge est $q\vec E\cdot\vec v$ ; la force magnétique ne travaille pas. En sommant les contributions par unité de volume, on obtient $\vec j\cdot\vec E$. La loi d’Ohm réelle donne donc
$$\boxed{p_v=\sigma E^2=\frac{j^2}{\sigma}\ge0.}$$
C’est une puissance volumique **instantanée**, en $\mathrm{W\,m^{-3}}$. Pour une amplitude harmonique complexe de crête $\underline{\vec j}$, la moyenne est $|\underline{\vec j}|^2/(2\sigma)$.

### Q39
> [!INDICATION]
> Retrouver le courant à partir de la dérivée spatiale du champ magnétique dans une paroi. Utiliser son module pour calculer la moyenne temporelle.

> [!INDICATION]
> Faire le calcul pour une paroi en prenant une profondeur positive vers l’intérieur du métal. Traiter ensuite la seconde paroi.

#### Solution

Pour un champ selon $Oz$, $\underline j_y=-\partial_x\underline B_z/\mu_0$. En notant les amplitudes complexes sans le facteur temporel,
$$\underline j_y=\frac{(1+i)B_0}{\mu_0\delta}\exp[-(1+i)x/\delta].$$
Le module carré apporte un facteur $|1+i|^2=2$, qui compense le $1/2$ de la moyenne harmonique. D’où
$$\langle p_v(x)\rangle=\frac{B_0^2}{\sigma\mu_0^2\delta^2}e^{-2x/\delta}.$$
L’intégrale en profondeur de l’exponentielle vaut $\delta/2$. La puissance dissipée dans **une** paroi de section $S$ est donc $SB_0^2/(2\sigma\mu_0^2\delta)$. À l’autre paroi, le champ peut être de signe opposé mais a la même amplitude : $\cos(n\pi)=(-1)^n$. Les puissances s’additionnent. Avec $\delta^2=2/(\mu_0\sigma\omega)$, on obtient
$$\boxed{\langle P\rangle=\frac{SB_0^2}{\sigma\mu_0^2\delta}=\frac{SB_0^2\omega\delta}{2\mu_0}.}$$

> [!METHODE]
> Distinguer trois facteurs de 2 : celui de la moyenne temporelle, celui de l’intégration du carré de l’amplitude en profondeur et celui du nombre de parois.

### Q40
> [!INDICATION]
> Le dénominateur de la définition de $Q$ est une énergie, non une puissance. Exprimer la période en fonction de la pulsation.

#### Solution

Si les pertes sont faibles sur une oscillation, l’énergie perdue pendant celle-ci vaut $T\langle P\rangle$ avec $T=2\pi/\omega$. La définition devient $Q=\omega W/\langle P\rangle$. En insérant l’énergie de la cavité parfaite de Q33 et la perte dans les deux parois de Q39,
$$\boxed{Q=\frac{\omega SaB_0^2/(4\mu_0)}{SB_0^2\omega\delta/(2\mu_0)}=\frac{a}{2\delta}.}$$
C’est bien un nombre sans dimension. Il ne dépend pas de $B_0$ : énergie stockée et pertes sont toutes deux quadratiques en amplitude.

### Q41
> [!INDICATION]
> Commencer par calculer l’épaisseur de peau en mètres. Comparer ensuite deux longueurs dans la même unité.

#### Solution

Avec $\omega=2\pi f$, la formule pratique est $\delta=1/\sqrt{\pi\mu_0\sigma f}$. Pour $f=2{,}45\ \mathrm{GHz}$ et la conductivité donnée, elle fournit $\delta\simeq8{,}3\times10^{-6}\ \mathrm m$. Ainsi,
$$\boxed{Q=\frac{0{,}36}{2\times8{,}3\times10^{-6}}\simeq2{,}2\times10^4.}$$
La perte relative par période, $2\pi/Q$, est petite : la séparation entre calcul du mode parfait et calcul perturbatif des pertes est cohérente dans ce modèle à deux parois.

### Q42
> [!INDICATION]
> Une fois la source éteinte, faire un bilan d’énergie en utilisant la puissance perdue au niveau d’énergie atteint à chaque instant.

#### Solution

L’amplitude varie lentement sur une période. La formule $Q=\omega W/\langle P\rangle$ reste donc utilisable localement en temps pour l’enveloppe de l’énergie. Le bilan sans apport extérieur s’écrit
$$\frac{\mathrm dW}{\mathrm dt}=-\frac{\omega}{Q}W.$$
La solution est une décroissance exponentielle :
$$\boxed{W(t)=W(0)e^{-t/\tau},\qquad \tau=\frac Q\omega.}$$

> [!PIEGE]
> Il s’agit du temps de décroissance de l’énergie. Comme l’énergie est proportionnelle au carré de l’amplitude, le temps de décroissance de l’amplitude est $2\tau$.

### Q43
> [!INDICATION]
> Un grand nombre d’oscillations au gigahertz peut correspondre à un temps très court. Comparer deux durées exprimées en secondes avant de conclure.

#### Solution

En utilisant le facteur de qualité non arrondi de Q41,
$$\boxed{\tau=\frac{Q}{2\pi f}\simeq1{,}4\times10^{-6}\ \mathrm s.}$$
Le champ stocké disparaît donc à l’échelle de quelques microsecondes, même si l’on raisonne sur l’amplitude plutôt que sur l’énergie. Les péritios durent quelques centaines de millisecondes : l’écart est d’environ cinq ordres de grandeur. L’ouverture d’une porte offre de surcroît à l’énergie une voie de fuite absente du modèle fermé.

**Ce qui est exclu est la vidange passive de la cavité comme explication du signal long.** On n’a pas calculé l’évolution de l’émetteur pendant son arrêt ; on n’a donc pas réfuté l’identification du four comme source des parasites.

## Partie II — Le mystère des étoiles à éruptions de potassium

Les raies du potassium se comprennent à l’échelle de l’atome. Pour la suite, il faut changer de description : les potentiels d’équilibre comparent des espèces, les courbes intensité-potentiel décrivent des réactions à vitesse finie, et la solubilité fait intervenir un équilibre entre phases.

### Q44
> [!INDICATION]
> Remplir les sous-couches jusqu’au gaz noble précédent, puis placer le dernier électron du potassium.

#### Solution

Les dix-huit premiers électrons donnent la configuration de l’argon. Le dix-neuvième occupe $4s$, d’où
$$\boxed{1s^2\,2s^2\,2p^6\,3s^2\,3p^6\,4s^1.}$$
La configuration externe $ns^1$ place K dans la famille des **métaux alcalins**. En perdant son électron de valence, l’atome conduit à $\mathrm K^+$ avec une sous-couche externe complète. Le nombre d’oxydation non nul usuel est donc **$+\mathrm I$**.

### Q45
> [!INDICATION]
> Inclure le solvant dans l’inventaire des espèces électroactives. À chaque électrode, comparer les couples dans le bon sens.

#### Solution

À l’anode a lieu une **oxydation**. On compare l’oxydation de l’eau en dioxygène à celle de $\mathrm{Cl^-}$ en dichlore. Le couple $\mathrm{O_2/H_2O}$ a le plus petit des deux potentiels standard ($1{,}23$ contre $1{,}36\ \mathrm V$) : sur ce seul critère, l’oxydation de l’eau est prévue en premier :
$$2\mathrm H_2\mathrm O\longrightarrow\mathrm O_2+4\mathrm H^++4e^-.$$
À la cathode a lieu une **réduction**. Le potentiel du couple du dihydrogène est beaucoup plus élevé que celui de $\mathrm{Na^+/Na}$ ($-2{,}71\ \mathrm V$). Le dégagement de dihydrogène, non le dépôt de sodium, est attendu. En milieu aqueux non acidifié, on peut écrire
$$2\mathrm H_2\mathrm O+2e^-\longrightarrow\mathrm H_2+2\mathrm{OH^-}.$$
Ces conclusions utilisent des comparaisons d’équilibre. Pour prévoir un courant mesurable, il manque encore l’information cinétique.

### Q46
> [!INDICATION]
> Sur un diagramme intensité-potentiel, distinguer le potentiel d’équilibre et le potentiel nécessaire pour atteindre une intensité positive observable.

#### Solution

Pour une branche anodique, le potentiel nécessaire à l’intensité $i$ s’écrit $E(i)=E_{\rm eq}+\eta_a(i)$, où $\eta_a$ est la surtension anodique. La production de dioxygène peut être suffisamment lente pour nécessiter une surtension nettement plus grande que celle de l’oxydation des ions chlorure. Le classement des **potentiels à courant fixé** n’est alors pas le classement des potentiels d’équilibre.

```text
intensité anodique
^                   / Cl₂          / O₂
|                  /              /
| i* -------------•--------------•
|                /              /
+--------------------------------------> potentiel
             potentiel       potentiel
             pour Cl₂        pour O₂
```

Ce schéma représente les **montées de courant appréciable**, pas des positions chiffrées des potentiels réversibles. À l’intensité de comparaison, la branche du chlore est à gauche. On observe ainsi **$2\mathrm{Cl^-}\longrightarrow\mathrm{Cl_2}+2e^-$** à l’anode, sans contredire les potentiels standard.

### Q47
> [!INDICATION]
> Commencer par les nombres d’oxydation du chlore. Pour départager deux espèces au même nombre d’oxydation, utiliser l’axe des pH.

#### Solution

Le chlore est à $-\mathrm I$ dans $\mathrm{Cl^-}$, à zéro dans $\mathrm{Cl_2}$, et à $+\mathrm I$ dans $\mathrm{HClO}$ comme dans $\mathrm{ClO^-}$. Le domaine de bas potentiel A est donc celui du **chlorure**. Le domaine intermédiaire qui subsiste du côté acide, B, est celui du **dichlore**. Aux potentiels plus oxydants, les deux espèces restantes sont conjuguées : l’acide prédomine à gauche de leur limite de pH et la base à droite.

$$\boxed{A:\mathrm{Cl^-}\ ;\quad B:\mathrm{Cl_2}\ ;\quad C:\mathrm{HClO}\ ;\quad D:\mathrm{ClO^-}.}$$

### Q48
> [!INDICATION]
> Chercher une frontière faisant intervenir le couple dont le potentiel standard est donné. La pression conventionnelle du gaz simplifie l’équation de Nernst.

> [!INDICATION]
> Si le trait horizontal est illisible, utiliser le fait que le point où le domaine B disparaît appartient aussi à la frontière A/C.

#### Solution

Pour $\mathrm{Cl_2}+2e^-\rightleftharpoons2\mathrm{Cl^-}$, la loi de Nernst s’écrit, à $25\,^\circ\mathrm C$ et en volts,
$$E=1{,}36+0{,}03\log_{10}\!\left(\frac{p_{\mathrm{Cl_2}}/p^\circ}{a_{\mathrm{Cl^-}}^2}\right).$$
Sur la frontière A/B, le rapport de pressions vaut 1 et l’activité du chlorure est assimilée à $c_0/c^\circ$. On devrait lire le potentiel $E_{AB}$ du palier et calculer
$$\boxed{c_0=c^\circ\,10^{(1{,}36-E_{AB})/0{,}06}.}$$

**Recoupement permis par le texte.** Q49 situe la disparition de B vers $\mathrm{pH}=2{,}5$ et la frontière acide-base vers $\mathrm pK_a=7{,}5$. Au point A/B/C, $[\mathrm{HClO}]=[\mathrm{Cl^-}]$. L’équilibre acide-base donne alors $[\mathrm{ClO^-}]/[\mathrm{Cl^-}]=10^{\mathrm{pH}-\mathrm pK_a}$. Pour le couple $\mathrm{ClO^-/Cl^-}$, la demi-équation de réduction fait intervenir deux protons et deux électrons. Son potentiel au point triple est donc
$$
\begin{aligned}
E_{AB}&=1{,}73+0{,}03\log_{10}\!\left(\frac{a_{\mathrm{ClO^-}}a_{\mathrm H^+}^2}{a_{\mathrm{Cl^-}}}\right)\\
&\simeq 1{,}73-0{,}03(\mathrm{pH}+\mathrm pK_a)\\
&\simeq 1{,}43\ \mathrm V.
\end{aligned}
$$
Cela donne environ $0{,}07\ \mathrm{mol\,L^{-1}}$, soit une concentration de tracé **de l’ordre de $0{,}1\ \mathrm{mol\,L^{-1}}$**. Pour comparaison, $0{,}10\ \mathrm{mol\,L^{-1}}$ correspond à un palier à $1{,}42\ \mathrm V$. Les centièmes de volt comptent ici : on ne peut pas certifier une ordonnée plus précise du trait absent à partir des seuls pH et potentiels arrondis.

### Q49
> [!INDICATION]
> Lorsqu’un domaine de stabilité disparaît, examiner les espèces qui le remplacent vers les nombres d’oxydation inférieur et supérieur. La forme oxydée dépend ici du pH.

#### Solution

Au-dessus de $\mathrm{pH}\simeq2{,}5$, il ne reste plus de domaine pour le dichlore. Une partie des atomes de chlore passe de zéro à $-\mathrm I$, l’autre de zéro à $+\mathrm I$. Il s’agit donc d’une **dismutation**.

Avant la frontière acide-base, l’espèce à $+\mathrm I$ est l’acide :
$$\mathrm{Cl_2}+\mathrm H_2\mathrm O\longrightarrow\mathrm{HClO}+\mathrm{Cl^-}+\mathrm H^+.$$
Au-delà de $\mathrm{pH}\simeq7{,}5$, elle est sous forme de base conjuguée. Le bilan écrit avec les ions hydroxyde est
$$\mathrm{Cl_2}+2\mathrm{OH^-}\longrightarrow\mathrm{ClO^-}+\mathrm{Cl^-}+\mathrm H_2\mathrm O.$$
Dans les deux bilans, **les deux atomes de chlore d’une même molécule ont des devenirs redox différents**.

### Q50
> [!INDICATION]
> Superposer les deux exigences de stabilité pour l’hypochlorite. Équilibrer ensuite les électrons entre les deux couples ; c’est leur nombre échangé dans le bilan qui intervient dans $\ln K$.

#### Solution

Pour ne pas être réduit en chlorure, l’hypochlorite doit se trouver à potentiel assez élevé. Pour ne pas être oxydé en chlorate, il doit se trouver à potentiel assez bas. Dans le domaine basique, la limite imposée par $\mathrm{ClO^-/Cl^-}$ est au-dessus de celle de $\mathrm{ClO_3^-/ClO^-}$ : il n’y a pas d’intervalle commun. On peut le vérifier sans lire les traits de la figure 11. Les potentiels des deux couples ont la même pente en pH sur ces frontières à concentrations égales, mais leurs ordonnées à l’origine sont respectivement $1{,}73$ et $1{,}32\ \mathrm V$.

La réduction d’un hypochlorite en chlorure consomme deux électrons, l’oxydation d’un hypochlorite en chlorate en fournit quatre. En multipliant la réduction par deux, les électrons, les protons et l’eau s’éliminent :
$$\boxed{3\mathrm{ClO^-}\longrightarrow2\mathrm{Cl^-}+\mathrm{ClO_3^-}.}$$
Le nombre d’électrons échangés est quatre. La relation $RT\ln K=4\mathcal F(E^\circ_{\rm accepteur}-E^\circ_{\rm donneur})$ donne
$$\boxed{K=10^{4(1{,}73-1{,}32)/0{,}06}\simeq2\times10^{27}.}$$
La transformation est donc très favorisée à l’équilibre. Cette conclusion ne renseigne pas sur le temps nécessaire pour observer la décomposition.

### Q51
> [!INDICATION]
> Choisir le sens « précipitation » avant de former la différence des enthalpies de formation. Vérifier dans quel sens varie sa constante lorsque $T$ augmente.

#### Solution

Dans le sens de formation du solide, il y a un produit, $\mathrm{KClO_3(s)}$, et deux réactifs aqueux. La loi de Hess donne
$$\Delta_{\rm préc}H^\circ=-397{,}7+252{,}4+104{,}0=-41{,}3\ \mathrm{kJ\,mol^{-1}}.$$
La précipitation est exothermique. Plus précisément, $\mathrm d\ln K_{\rm préc}/\mathrm dT=\Delta_{\rm préc}H^\circ/(RT^2)$ est négative. Si on baisse la température, la constante de précipitation augmente : **l’équilibre est déplacé en faveur du solide**. En sens inverse, c’est le produit de solubilité qui diminue.

### Q52
> [!INDICATION]
> Pour une solubilité, il est commode d’écrire la réaction de dissolution. Recalculer les signes des deux grandeurs standard pour cette réaction.

> [!INDICATION]
> Écrire la constante en activités avant d’introduire la solubilité molaire. Ne passer aux grammes par litre qu’à la dernière étape.

#### Solution

La dissolution fournit un ion potassium et un ion chlorate par unité de solide consommée. Avec les données de l’énoncé,
$$
\begin{aligned}
\Delta_{\rm diss}H^\circ&=+41{,}3\ \mathrm{kJ\,mol^{-1}},\\
\Delta_{\rm diss}S^\circ&=(102{,}5+162{,}3-143{,}1)\ \mathrm{J\,K^{-1}\,mol^{-1}}\\
&=121{,}7\ \mathrm{J\,K^{-1}\,mol^{-1}}.
\end{aligned}
$$
On les suppose constants sur l’intervalle de température, faute de données sur les capacités thermiques. De $\Delta_r G^\circ=\Delta_r H^\circ-T\Delta_r S^\circ=-RT\ln K_s$, on tire
$$K_s(T)=\exp\!\left(\frac{121{,}7}{R}-\frac{41300}{RT}\right),$$
avec $T$ en kelvins et les énergies en joules par mole. L’activité du solide pur vaut 1. Dans l’eau pure, les deux ions ont à saturation la même concentration $s$. Si les coefficients d’activité sont pris égaux à 1, $K_s=(s/c^\circ)^2$. Enfin, $M=39{,}1+35{,}5+3\times16=122{,}6\ \mathrm{g\,mol^{-1}}$.

| $T$ | $K_s$ | $s$ en $\mathrm{mol\,L^{-1}}$ | $Ms$ en $\mathrm{g\,L^{-1}}$ |
|---|---:|---:|---:|
| $348{,}15\ \mathrm K$ | $1{,}45$ | $1{,}20$ | **environ $148$** |
| $283{,}15\ \mathrm K$ | $0{,}0547$ | $0{,}234$ | **environ $28{,}7$** |

La solubilité est plus faible à froid, conformément à Q51. Ces nombres sont ceux du **modèle idéal en eau pure** ; en particulier, une concentration de l’ordre de la mole par litre ne garantit pas des coefficients d’activité proches de 1.

## Bilan

- **Champs et mesures :** imposer la condition aux limites sur la somme des champs ; identifier ensuite ce que moyenne le détecteur. Un facteur 2 dans une période spatiale peut provenir d’un carré du champ ou d’un trajet aller-retour.
- **Dispersion :** passer de $k(\omega)$ à la vitesse de groupe, puis intégrer l’inverse de cette vitesse. Une différence de dates élimine l’origine temporelle inconnue. Toujours convertir ensemble fréquence, distance et densité.
- **Énergie et pertes :** intégrer d’abord l’énergie sur le volume, puis les pertes moyennes sur les régions où circulent les courants. $Q$ compte des oscillations ; seul $Q/\omega$ est un temps d’amortissement de l’énergie.
- **Chimie :** fixer le sens de réaction avant tout calcul de potentiel, d’enthalpie ou de constante. Un domaine de stabilité, une vitesse d’électrode et une solubilité sont trois informations différentes.
- **Conclusion expérimentale :** un accord d’ordre de grandeur peut rendre une hypothèse plausible ; un désaccord de cinq ordres de grandeur peut écarter un mécanisme précis. Ni l’un ni l’autre ne doit être étendu à une affirmation que le modèle ne teste pas.
