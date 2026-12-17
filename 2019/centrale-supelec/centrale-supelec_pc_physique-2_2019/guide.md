# Centrale-Supélec PC — Physique 2 2019 · Corrigé guidé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | GPT-6.2 Astra | max · vitesse non renseignée | non renseignée | — |

## Présentation du sujet

**Comment mesurer ce que l'on ne voit pas directement ?** Dans le tube de Kundt, c'est l'écart entre les nœuds de pression, non le temps de vol du son, qui donne sa célérité. Dans le film, c'est le spectre réfléchi qui renseigne sur l'épaisseur. Enfin, lorsqu'un film est si mince qu'il paraît noir, l'optique ne distingue plus facilement ses épaisseurs possibles : il faut étudier son énergie.

- **Partie I, Q1 à Q18.** Acoustique linéaire, ondes stationnaires et homogénéisation. L'enjeu est de passer de l'expérience à un modèle mécanique de la mousse.
- **Partie II, Q19 à Q42.** Capillarité, interférences, mécanique des fluides. C'est la partie la plus longue. Le calcul du débit est local ; c'est un bilan sur une tranche qui permet ensuite de prévoir l'évolution du film entier.
- **Partie III, Q43 à Q55.** Intégration d'une interaction par paires, loi de Boltzmann, équation de Poisson et stabilité d'un équilibre.

**Organisation possible des 4 heures** : 60 minutes pour I, 105 pour II, 60 pour III et 15 pour les vérifications. Les parties sont indépendantes. Q1–Q5, Q12–Q14, Q19–Q25 ou Q44–Q48 sont de bons points d'entrée. Les questions d'initiative demandent surtout d'énoncer une hypothèse exploitable : égale épaisseur sur une horizontale, absence d'alimentation au sommet ou répulsion au contact. Avant de lire chaque solution, essayer d'écrire la relation qui traduit cette hypothèse.

## Partie I — Acoustique des mousses

**I.A — Célérité dans l'air et dans l'eau.** L'inertie du milieu est caractérisée par sa masse volumique, sa réponse à la compression par une dérivée thermodynamique. C'est la dérivée le long de la transformation effectivement subie par le fluide qu'il faut employer.

### Q1
> [!INDICATION]
> Écrire l'équation de d'Alembert à une dimension avec un coefficient unité devant la dérivée spatiale seconde.

#### Solution

Dans cette convention, l'équation est $\partial_x^2 p-c_a^{-2}\partial_t^2p=0$. On identifie $c_a^{-2}=\mu_a\chi_a$, soit

$$\boxed{c_a=(\mu_a\chi_a)^{-1/2}}$$

Le produit $\mu_a\chi_a$ s'exprime en $\mathrm{s^2\,m^{-2}}$. Plus le fluide est compressible, plus petite est la célérité à masse volumique donnée.

### Q2
> [!INDICATION]
> Quelle loi relie $P$ et $V$ pour une masse donnée de gaz parfait pendant une évolution isentropique ?

> [!INDICATION]
> Prendre la différentielle logarithmique de cette loi avant d'évaluer la dérivée à l'état de repos.

#### Solution

Pour le gaz parfait de coefficient $\gamma$ constant, la loi de Laplace s'écrit $PV^\gamma=\mathrm{constante}$. Par différentiation le long d'une isentrope :

$$\frac{\mathrm dP}{P}+\gamma\frac{\mathrm dV}{V}=0$$

Le coefficient $-(1/V)(\partial V/\partial P)_s$ vaut donc $1/(\gamma P)$. Dans le coefficient de l'équation linéaire des petites perturbations, on retient la valeur à l'équilibre :

$$\boxed{\chi_a=\frac{1}{\gamma P_0}}$$

> [!PIEGE]
> Différencier $PV=\mathrm{constante}$ donnerait la compressibilité **isotherme** et ferait disparaître le facteur $\gamma$.

### Q3
> [!INDICATION]
> Effectuer le calcul de la célérité directement avec les données initiales, sans arrondir d'abord la compressibilité.

#### Solution

L'inverse de la compressibilité est le module de compression isentropique. Ici $\gamma P_0=1{,}414\times10^5\ \mathrm{Pa}$, d'où

$$\boxed{\chi_a\simeq7{,}07\times10^{-6}\ \mathrm{Pa^{-1}}}$$

La célérité est la racine du quotient de ce module par la masse volumique :

$$\boxed{c_a=\sqrt{\frac{\gamma P_0}{\mu_a}}\simeq343\ \mathrm{m\,s^{-1}}}$$

### Q4
> [!INDICATION]
> Revenir à la formule de Q1 : laquelle des propriétés utilisées en Q2 n'a pas de raison de s'appliquer à un liquide ?

#### Solution

L'eau n'est pas un gaz parfait. En revanche, sa compressibilité isentropique $\chi_e$ est fournie, de sorte que l'identification à l'équation de propagation est immédiate :

$$\boxed{c_e=\frac{1}{\sqrt{\mu_e\chi_e}}\simeq1{,}4\times10^3\ \mathrm{m\,s^{-1}}}$$

Le calcul avant arrondi donne environ $1\,429\ \mathrm{m\,s^{-1}}$. L'eau est plus dense que l'air, mais tellement moins compressible que le son s'y propage plus vite.

**I.B — Réflexion et modes propres du tube ouvert.** Une pression est scalaire ; la composante de la vitesse est mesurée selon un axe orienté. Cette différence compte lors de la réflexion.

### Q5
> [!INDICATION]
> Utiliser l'impédance caractéristique d'une onde progressive plane, en prenant la composante de vitesse dans le sens de propagation.

#### Solution

Pour l'onde incidente, la pression et la vitesse selon $+x$ sont en phase. Leur rapport est l'impédance spécifique $Z_a=\mu_a c_a$, en $\mathrm{Pa\,s\,m^{-1}}$. Donc

$$\boxed{v_i(x,t)=\frac{p_{i0}}{Z_a}\cos(\omega t-kx)}$$

En complexes, la même division par $Z_a$ s'applique à $\underline p_i$.

### Q6
> [!INDICATION]
> Imposer la condition à l'extrémité sur le **champ total**, puis convertir séparément les pressions incidente et réfléchie en vitesses.

#### Solution

À l'ouverture, la pression totale reste celle de l'atmosphère : c'est la **surpression** qui s'annule. Ainsi $\underline p_r(L,t)=-\underline p_i(L,t)$, d'où **$r_p=-1$**.

Pour une onde plane, la vitesse vectorielle est dirigée suivant le sens de propagation lorsque la surpression est positive. On a donc $\underline v_r=-\underline p_r/Z_a$ pour la composante réfléchie, toujours mesurée selon $+x$. À l'ouverture, les deux changements de signe se compensent et **$r_v=+1$**.

### Q7
> [!INDICATION]
> Écrire l'onde qui revient avec une amplitude complexe inconnue devant $\exp[j(\omega t+kx)]$.

> [!INDICATION]
> Déterminer cette amplitude en $x=L$, pas en $x=0$.

#### Solution

Notons $P_r$ l'amplitude complexe avec l'origine de phase en $x=0$. La condition en $L$ est

$$P_r\exp(jkL)=-p_{i0}\exp(-jkL)$$

Il en résulte $P_r=-p_{i0}\exp(-2jkL)$. En regroupant les termes de phase dans $\theta_r=\omega t+kx-2kL$ :

$$\begin{aligned}
\underline p_r(x,t)&=-p_{i0}\exp(j\theta_r),\\
\underline v_r(x,t)&=\frac{p_{i0}}{Z_a}\exp(j\theta_r).
\end{aligned}$$

Les grandeurs mesurables sont les parties réelles :

$$\begin{aligned}
p_r(x,t)&=-p_{i0}\cos(\omega t+kx-2kL),\\
v_r(x,t)&=\frac{p_{i0}}{Z_a}\cos(\omega t+kx-2kL).
\end{aligned}$$

> [!METHODE]
> Pour vérifier une phase d'onde réfléchie, se replacer sur le réflecteur. Les termes de propagation doivent y restituer la phase incidente ; il ne reste alors que le déphasage propre à la réflexion.

### Q8
> [!INDICATION]
> Centrer les phases sur l'ouverture en posant $A=\omega t-kL$ et $B=k(x-L)$. Appliquer les formules de somme et de différence des cosinus.

#### Solution

La phase incidente est $A-B$ et la phase réfléchie, hors signe de réflexion, $A+B$. Pour la pression, on soustrait les cosinus : les deux termes en $\cos A\cos B$ s'annulent. Pour la vitesse, on additionne les cosinus : ce sont les termes en $\sin A\sin B$ qui s'annulent. On trouve

$$\boxed{p(x,t)=2p_{i0}\sin(\omega t-kL)\sin k(x-L)}$$

$$\boxed{v(x,t)=\frac{2p_{i0}}{Z_a}\cos(\omega t-kL)\cos k(x-L)}$$

Chaque champ est le produit d'une fonction du temps et d'une fonction de l'espace : les nœuds ne se déplacent pas. Ce sont des **ondes stationnaires**. En $L$, $p$ est identiquement nul et l'amplitude de $v$ est maximale. « Ventre de vitesse » ne signifie pas que la vitesse instantanée ne s'y annule jamais.

### Q9
> [!INDICATION]
> Il reste une condition d'ouverture à imposer. Faire la différence entre une annulation à un instant et une annulation à tout instant.

#### Solution

La réflexion en $L$ a déjà garanti $p(L,t)=0$. Pour obtenir aussi $p(0,t)=0$, il faut annuler le facteur spatial $\sin(-kL)$ : le facteur temporel ne peut être nul à tout instant pour une oscillation non triviale. On obtient

$$\boxed{k_n=\frac{n\pi}{L},\qquad n\in\{1,2,3,\ldots\}}$$

Le mode nul ne correspond pas à une onde oscillante, et le sens de propagation a déjà été pris en compte dans la construction par deux ondes progressives.

### Q10
> [!INDICATION]
> Passer du nombre d'onde à la période spatiale, puis de la période spatiale à la fréquence ordinaire.

#### Solution

Par définition, $k_n\lambda_n=2\pi$. Le tube contient donc un nombre entier de demi-longueurs d'onde :

$$\boxed{\lambda_n=\frac{2L}{n}}$$

Comme $\omega_n=c_a k_n$ et $f_n=\omega_n/(2\pi)$ :

$$\boxed{f_n=\frac{n c_a}{2L}}$$

Les fréquences sont les multiples entiers du fondamental du tube ouvert aux deux bouts.

### Q11
> [!INDICATION]
> Placer d'abord les nœuds, puis le milieu de chaque intervalle entre nœuds. Les deux fuseaux successifs doivent-ils osciller en phase ?

#### Solution

Pour $k_nL=n\pi$, tous les facteurs indépendants de $x$ peuvent être rassemblés dans une amplitude instantanée $A_n(t)$. Le tracé est celui de $\sin(n\pi x/L)$, multiplié par cette amplitude. Pour un instant d'amplitude positive :

| Mode | Tracé de gauche à droite (abscisse, ordonnée normalisée) |
|---|---|
| $n=1$ | $(0,0)$ ↗ $(L/2,1)$ ↘ $(L,0)$ |
| $n=2$ | $(0,0)$ ↗ $(L/4,1)$ ↘ $(L/2,0)$ ↘ $(3L/4,-1)$ ↗ $(L,0)$ |

Relier par des **demi-sinusoïdes** entre nœuds. Pour une amplitude négative le tracé est renversé. Dessiner deux bosses positives pour $n=2$ représenterait une enveloppe, pas la surpression à un instant donné.

**I.C — Mesure dans la mousse.** Le microphone repère des nœuds de surpression. Leur écart donne la période spatiale sans qu'il soit nécessaire de connaître l'amplitude de l'onde.

### Q12
> [!INDICATION]
> Utiliser la plus grande distance mesurée. Compter les intervalles entre nœuds, non les positions listées.

#### Solution

Les nœuds sont proches de $0,10,20,30,40,50\ \mathrm{cm}$, à $2\ \mathrm{mm}$ près. La longueur $x_6-x_1$ représente **cinq** espacements nodaux. Or deux zéros consécutifs du facteur spatial de la surpression sont séparés d'une demi-longueur d'onde :

$$\lambda=\frac{2(x_6-x_1)}{5}\simeq0{,}200\ \mathrm m$$

À la fréquence imposée :

$$\boxed{c_m=f\lambda\simeq40\ \mathrm{m\,s^{-1}}}$$

Cette valeur est étonnamment faible : elle est inférieure aux célérités dans **chacun** des deux constituants. Une seule fréquence ne suffit toutefois pas pour mesurer une dispersion.

> [!METHODE]
> Sur plusieurs périodes d'une figure répétitive, les erreurs de localisation des deux extrémités portent sur une plus grande distance. Ici, même $4\ \mathrm{mm}$ d'écart sur la différence des deux lectures ne représentent que $0{,}8\,\%$ de cette distance.

### Q13
> [!INDICATION]
> Chercher une échelle intermédiaire qui contienne beaucoup de bulles, mais sur laquelle la phase de l'onde varie très peu.

#### Solution

Un milieu effectif a un sens si l'onde ne résout pas les bulles individuelles. Il faut donc $R\ll\lambda$ et une condition analogue pour l'épaisseur des films. Ici :

$$\frac{\lambda}{R}\simeq\frac{0{,}20}{20\times10^{-6}}=10^4$$

Les films, de l'ordre du micromètre, sont encore plus petits. Il est possible de moyenner sur de nombreuses bulles tout en restant très en dessous de la longueur d'onde : **le critère spatial de milieu continu est satisfait**.

**I.D — Loi de Wood.** On doit homogénéiser deux grandeurs différentes. Pour la masse volumique, il faut additionner des masses ; pour la compressibilité, il faut additionner des variations de volume.

### Q14
> [!INDICATION]
> Prendre un échantillon de volume total $V$ et exprimer la masse de chacune de ses phases.

#### Solution

Le liquide occupe $\phi V$ et l'air $(1-\phi)V$. La somme de leurs masses divisée par $V$ donne

$$\boxed{\mu_m=\phi\mu_e+(1-\phi)\mu_a}$$

Par mètre cube de mousse, le liquide représente $100\ \mathrm{kg}$ et l'air $1{,}08\ \mathrm{kg}$. Malgré la prédominance du gaz en volume, on peut écrire **$\mu_m\simeq\phi\mu_e$**, à environ $1\,\%$ près ici.

### Q15
> [!INDICATION]
> Appliquer une petite variation commune de pression aux deux phases. Que peut-on additionner avant de revenir à la définition d'une compressibilité ?

#### Solution

Notons $V_e$ et $V_a$ les volumes avant la perturbation. À masses fixées, chacun varie selon sa compressibilité isentropique. Dans le modèle de pression commune de la loi de Wood :

$$\mathrm dV=-\chi_e V_e\,\mathrm dP-\chi_a V_a\,\mathrm dP$$

L'identification à $\mathrm dV=-\chi_m V\,\mathrm dP$ conduit à

$$\boxed{\chi_m=\phi\chi_e+(1-\phi)\chi_a}$$

Les pondérations sont les fractions de volume **à l'état de référence**. Il n'est pas nécessaire de supposer qu'elles restent constantes pendant la compression.

### Q16
> [!INDICATION]
> Comparer les contributions pondérées, pas seulement les compressibilités des corps purs.

#### Solution

Les deux termes qui s'additionnent sont

$$\begin{aligned}
\phi\chi_e&=4{,}9\times10^{-11}\ \mathrm{Pa^{-1}},\\
(1-\phi)\chi_a&\simeq6{,}36\times10^{-6}\ \mathrm{Pa^{-1}}.
\end{aligned}$$

Le premier terme est inférieur au second d'environ cinq ordres de grandeur. Ainsi **$\chi_m\simeq(1-\phi)\chi_a$**. En particulier, le cout en pression d'une diminution du volume de la mousse dépend essentiellement de la phase gazeuse.

### Q17
> [!INDICATION]
> Dans la relation de propagation, substituer séparément les approximations de masse volumique et de compressibilité. Ne pas moyenner des célérités.

#### Solution

Au produit $\mu_m\chi_m$ on substitue $\phi\mu_e(1-\phi)/(\gamma P_0)$. La loi de Wood donne alors

$$\boxed{c_m\simeq\sqrt{\frac{\gamma P_0}{\mu_e\phi(1-\phi)}}}$$

La mousse associe une **inertie élevée** par rapport à l'air et une **grande compressibilité** par rapport à l'eau. Cela explique pourquoi la vitesse peut être en dehors de l'intervalle délimité par celles des phases pures.

> [!PIEGE]
> Ne pas prolonger la formule approchée jusqu'à $\phi=0$ ou $\phi=1$ : les termes négligés en Q14 ou Q16 redeviendraient prépondérants.

### Q18
> [!INDICATION]
> Vérifier que le dénominateur de la formule approchée a les unités d'une masse volumique. Comparer ensuite les deux célérités par un écart relatif.

#### Solution

La masse volumique pondérée au dénominateur est $\mu_e\phi(1-\phi)=90\ \mathrm{kg\,m^{-3}}$. En utilisant $\gamma P_0=1{,}414\times10^5\ \mathrm{Pa}$, il vient

$$\boxed{c_W\simeq39{,}6\ \mathrm{m\,s^{-1}}}$$

L'écart avec la mesure de $40\ \mathrm{m\,s^{-1}}$ est de l'ordre de $1\,\%$. Le résultat significatif est l'accord sur une célérité d'environ $40\ \mathrm{m\,s^{-1}}$, non sur ses décimales : les propriétés du liquide ont été assimilées à celles de l'eau et les moyennes ont été simplifiées.

## Partie II — Formation et drainage d'un film de savon plan

**II.A — Quelques résultats préliminaires.** La tension superficielle peut se lire comme une énergie par unité d'aire, une force par unité de longueur, ou, après division par un rayon de courbure, une échelle de pression.

### Q19
> [!INDICATION]
> À volume d'air fixé, quel terme de l'énergie dépend encore de la forme si l'on retire la gravité ?

#### Solution

La création d'une interface d'aire $A$ coute une énergie $\sigma A$ pour une tension superficielle uniforme. À volume fixé, l'équilibre sans gravité correspond au minimum d'aire. La sphère réalise ce minimum ; **la bulle est donc sphérique**. La condition de petite taille sert précisément à négliger la déformation due à la pesanteur.

### Q20
> [!INDICATION]
> Passer du gaz intérieur au gaz extérieur en introduisant la pression dans le liquide du film. Combien d'interfaces franchit-on ?

#### Solution

Soit $P_\ell$ la pression dans la mince couche liquide. À la surface intérieure, le centre de courbure est côté gaz intérieur ; à la surface extérieure, il est côté liquide. Les deux lois de Laplace sont

$$\begin{aligned}
P_i-P_\ell&=2\sigma/R_i,\\
P_\ell-P_e&=2\sigma/R_e.
\end{aligned}$$

En les **additionnant**, on élimine $P_\ell$. Comme $R_i$ et $R_e$ sont tous deux voisins du rayon $R$ :

$$\boxed{P_i-P_e\simeq\frac{4\sigma}{R}}$$

### Q21
> [!INDICATION]
> Identifier les deux lieux à pression atmosphérique. Entre eux, effectuer un saut de Laplace, puis un déplacement vertical dans du liquide au repos.

> [!INDICATION]
> Pour fixer le signe du saut, situer le centre de la sphère dont le ménisque est une moitié.

#### Solution

Le trajet $A,B,C$ mobilise trois pressions : celle de l'air au ménisque, celle du liquide immédiatement sous le ménisque, et celle du liquide au niveau de la surface libre du bécher. L'air est pratiquement isobare. La surface libre du bécher étant plane, le liquide à son niveau est aussi à $P_{\rm atm}$.

Au ménisque, le centre de courbure est dans l'air. Juste sous la surface concave, la pression est ainsi $P_M=P_{\rm atm}-2\sigma/R$. En descendant de $h$ depuis ce point, l'hydrostatique donne $P_M+\rho gh=P_{\rm atm}$. Par conséquent :

$$\boxed{h=\frac{2\sigma}{\rho gR}}$$

> [!METHODE]
> Un contrôle de signe ne nécessite aucun calcul : pour soutenir une colonne qui monte, la pression sous le ménisque doit être **plus petite** que la pression atmosphérique.

### Q22
> [!INDICATION]
> Exprimer $\sigma$ et $\rho g$ avec la même unité de force au numérateur.

#### Solution

On a $[\sigma]=\mathrm{N\,m^{-1}}$ et $[\rho g]=\mathrm{N\,m^{-3}}$ en unités SI. Leur rapport est homogène à une longueur au carré. À un facteur sans dimension près, l'analyse dimensionnelle impose la forme ; la définition usuelle retient

$$\boxed{\kappa^{-1}=\sqrt{\frac{\sigma}{\rho g}}}$$

On la retrouve en comparant, à une échelle $a$, la pression capillaire d'ordre $\sigma/a$ et la différence de pression hydrostatique d'ordre $\rho ga$.

### Q23
> [!INDICATION]
> Choisir la donnée de tension superficielle qui correspond à l'eau **pure**. Un joule par mètre carré est un newton par mètre.

#### Solution

Pour l'eau pure, la tension vaut $72\times10^{-3}\ \mathrm{N\,m^{-1}}$. En utilisant la masse volumique de l'eau :

$$\boxed{\sqrt{\frac{\sigma_e}{\mu_e g}}\simeq2{,}7\times10^{-3}\ \mathrm m}$$

L'échelle de compétition capillarité-gravité est donc **millimétrique**, non micrométrique.

### Q24
> [!INDICATION]
> Rendre la formule de montée capillaire sans dimension en prenant le rayon du tube comme longueur de référence.

#### Solution

D'après Q21, $h/R=2\sigma/(\rho gR^2)$. Avec Q22 :

$$\boxed{\frac hR=2\left(\frac{\kappa^{-1}}R\right)^2}$$

Le critère $h/R\ll1$ se traduit, en ordre de grandeur, par **$R\gg\kappa^{-1}$**. Inversement, dans un tube très fin, l'élévation peut représenter de nombreux rayons. Pour un tube très large, l'argument donne un critère d'échelle, pas la forme précise du ménisque, qui n'est alors plus hémisphérique.

**II.B — Formation d'un film plan et observations macroscopiques.** L'entraînement visqueux fixe une première échelle d'épaisseur. Pour suivre son évolution sans toucher le film, on exploite une différence de trajet optique.

### Q25
> [!INDICATION]
> Remplacer le pascal par le newton par mètre carré dans l'unité de $\eta V$.

#### Solution

La viscosité dynamique a pour unité $\mathrm{Pa\,s}$ et $V$ est en $\mathrm{m\,s^{-1}}$. Ainsi $\eta V$ est en $\mathrm{Pa\,m}$, c'est-à-dire en $\mathrm{N\,m^{-1}}$. C'est aussi l'unité de $\sigma$ : **le nombre capillaire $Ca=\eta V/\sigma$ est adimensionnel**.

### Q26
> [!INDICATION]
> Distinguer le mécanisme qui entraîne la solution avec le cadre de celui qui s'oppose à la déformation du ménisque de raccordement au bain.

#### Solution

Le cadre mobile communique un mouvement au liquide par les contraintes visqueuses. Pour entraîner un film, il faut déformer l'interface et en augmenter l'aire, ce à quoi s'oppose la tension superficielle. À une même échelle $a$, une contrainte visqueuse caractéristique est $\eta V/a$ et une pression capillaire caractéristique est $\sigma/a$. Leur rapport est $Ca$.

**$Ca$ compare donc l'efficacité de l'entraînement à celle du rappel capillaire.** Il est naturel que l'épaisseur rapportée à une longueur de référence en dépende. Cet argument justifie le paramètre de contrôle, pas à lui seul l'exposant $2/3$ de la loi fournie ensuite.

### Q27
> [!INDICATION]
> Recalculer la longueur capillaire : la tension superficielle a changé depuis Q23. Vérifier aussi l'hypothèse de faible $Ca$.

#### Solution

La vitesse est $10^{-2}\ \mathrm{m\,s^{-1}}$. Avec $\eta\simeq\eta_e$ et $\sigma=\sigma_s$, les deux facteurs de la loi d'entraînement sont

$$\begin{aligned}
Ca&\simeq4{,}0\times10^{-4},\\
\kappa^{-1}&=\sqrt{\frac{\sigma_s}{\mu_e g}}\simeq1{,}6\times10^{-3}\ \mathrm m.
\end{aligned}$$

Le nombre capillaire est bien petit devant 1. En prenant sa puissance $2/3$ puis en multipliant par $2\kappa^{-1}$ :

$$\boxed{e\simeq1{,}7\times10^{-5}\ \mathrm m\simeq17\ \mathrm{\mu m}}$$

Il s'agit de l'épaisseur **fraîchement formée** ; il n'y a pas de contradiction avec des épaisseurs ultérieures bien inférieures.

### Q28
> [!INDICATION]
> Modéliser une petite région du film par une lame à faces parallèles. Où les deux rayons réfléchis se séparent-ils et quel trajet le second effectue-t-il en plus ?

> [!INDICATION]
> Ajouter le déphasage de réflexion avant de chercher les franges sombres. Faire ensuite varier l'épaisseur avec la hauteur.

#### Solution

Prenons $z$ vers le bas. Le drainage laisse un film plus mince en haut ; loin des bords, son épaisseur dépend de $z$, pas de la position sur une même horizontale. À l'échelle de quelques longueurs d'onde, on assimile les deux faces à deux plans parallèles. Le premier rayon est réfléchi sur la face d'entrée ; le second traverse la lame, se réfléchit sur la face de sortie et revient. À incidence normale, l'excédent de chemin optique est $2n_s e(z)$.

La réflexion sur la première face change le signe du champ, pas celle sur la deuxième. Pour deux ondes réfléchies de même intensité approchée $I_1(\lambda)$, l'intensité résultante s'écrit donc

$$I_r(\lambda,z)\simeq4I_1(\lambda)\sin^2\left(\frac{2\pi n_s e(z)}{\lambda}\right)$$

L'égalité exacte des amplitudes n'est pas nécessaire pour situer les extrema. Les conditions sont :

- **Minimum** : $2n_s e=m\lambda$.
- **Maximum** : $2n_s e=(m+1/2)\lambda$.

Les différentes composantes de la lumière blanche ne sont pas renforcées aux mêmes épaisseurs. La couleur est identique à $e$ identique : ce sont des **franges d'égale épaisseur, horizontales**.

> [!PIEGE]
> Oublier le changement de signe à la première réflexion échange les maxima et les minima. Le test expérimental est fourni par le sujet : une région très mince est sombre en réflexion.

### Q29
> [!INDICATION]
> Avec de la lumière incidente blanche, raisonner sur une couleur **retirée** du spectre. La roue relie cette couleur à la teinte observée.

> [!INDICATION]
> Commencer par la première extinction non triviale. Se demander si le même renseignement fixe l'entier d'interférence.

#### Solution

Dans le modèle simple du document 2, si l'on retire du blanc une bande centrée sur le bleu-indigo, il reste une teinte orangée. Le rayon correspondant sur la roue est voisin de $460\ \mathrm{nm}$. Pour laisser du rouge, la bande retirée est centrée sur le bleu-vert, vers $490\ \mathrm{nm}$. Il faut appliquer la condition de **minimum** à ces longueurs d'onde.

$$e_m=\frac{m\lambda_{\rm ext}}{2n_s}$$

À la première extinction de chaque radiation, on obtient

$$\begin{aligned}
e_{1,\rm orangé}&\simeq\frac{460\ \mathrm{nm}}{2{,}8}\simeq164\ \mathrm{nm},\\
e_{1,\rm rouge}&\simeq\frac{490\ \mathrm{nm}}{2{,}8}\simeq175\ \mathrm{nm}.
\end{aligned}$$

Ce sont **des estimations de premier ordre**, non des mesures absolues d'épaisseur. Par exemple, environ $328\ \mathrm{nm}$ satisfait également la condition de minimum pour le bleu-indigo. Aux grands ordres il faudrait reconstituer tout le spectre avant de prédire la couleur.

> [!METHODE]
> Repérer une extinction et repérer un maximum ne sont pas la même mesure. Ainsi, pour la composante orangée de longueur d'onde $600\ \mathrm{nm}$, le premier maximum se situe à $\lambda/(4n_s)\simeq107\ \mathrm{nm}$. Cela n'établit pas que le mélange de toutes les composantes réfléchies y paraît orangé.

### Q30
> [!INDICATION]
> Suivre un ordre donné lorsque l'épaisseur augmente. Parcourir la roue d'abord pour la radiation éteinte, puis lire le point diamétralement opposé.

#### Solution

De haut en bas, l'épaisseur augmente. Pour un ordre $m\ge1$, la longueur d'onde annulée, $\lambda_{\rm ext}=2n_s e/m$, **augmente**. La radiation manquante va donc du violet au rouge, et non l'inverse. Dans l'interprétation par une bande spectrale dominante manquante, la lecture des rayons de la roue donne le cycle approximatif suivant :

| Radiation retirée, repère en nm | 400 | 430 | 460 | 490 | 560 | 580 | 620 | 700 |
|---|---|---|---|---|---|---|---|---|
| Teinte complémentaire sur la roue | vert | jaune | orangé | rouge | violet | indigo | bleu | vert |

Ainsi **l'orangé de Q29 précède le rouge** si l'on suit le même ordre vers le bas. Si l'on suit plutôt les **maxima monochromatiques**, eux aussi passent du violet au rouge à ordre fixé. Il ne faut pas identifier cette dernière liste au mélange perçu en lumière blanche. La zone tout en haut peut être noire ; ni sa transition vers les premières teintes claires ni le chevauchement des ordres plus bas ne sont décrits exactement par la seule roue.

### Q31
> [!INDICATION]
> Examiner la limite $e\to0$ dans le facteur d'interférence de Q28, puis chercher la plus petite épaisseur qui donnerait déjà un maximum pour une radiation visible.

#### Solution

En épaisseur très faible, les ondes réfléchies ont presque la même amplitude et presque exactement des phases opposées, quelle que soit la longueur d'onde visible. Le film transmet alors presque toute la lumière. Avec un fond lumineux, cette lumière transmise pourrait masquer la zone sombre ; **l'écran noir permet d'observer la seule faible réflexion**.

Sur la branche sombre qui part de $e=0$, une majoration large consiste à rester avant tout premier maximum. Le premier rencontré est celui de la radiation la plus courte :

$$\boxed{e<\frac{400\ \mathrm{nm}}{4n_s}\simeq71\ \mathrm{nm}}$$

Être juste en dessous de cette borne ne suffit pas à paraître noir. Un critère suffisant plus exigeant est que la phase de propagation $4\pi n_s e/\lambda_{\min}$ soit très petite devant un radian ; cela donnerait $e\ll23\ \mathrm{nm}$. Aucune épaisseur de transition visuelle précise n'est calculable sans seuil d'intensité.

**II.C — Étude du drainage gravitaire du film.** Le modèle consiste à calculer le débit entre deux interfaces immobiles et presque parallèles, puis à réemployer ce débit dans un bilan non stationnaire. Les deux étapes n'ont pas la même hypothèse de stationnarité.

### Q32
> [!INDICATION]
> Utiliser deux arguments distincts pour les deux directions à éliminer : absence de bords latéraux dans le modèle et conservation locale de la masse.

#### Solution

Loin des montants du cadre, aucun élément du problème ne distingue deux positions selon la largeur $y$. D'autre part, la masse volumique est constante : la conservation de la masse impose $\operatorname{div}\vec v=0$. Avec la seule composante $v_z$, cette relation donne $\partial_z v_z=0$. Pour l'écoulement parallèle, il reste donc **$v_z=v_z(x)$**.

Il s'agit d'une description **locale** si $e=e(z)$. On résout le problème dans une tranche comme si ses parois étaient parallèles. Le profil obtenu dépendra de la cote par la valeur locale de $e$ ; une description exacte d'interfaces inclinées nécessiterait de petites composantes transverses.

### Q33
> [!INDICATION]
> Projeter l'équation de quantité de mouvement normalement au film, puis exploiter la pression imposée à sa surface. Le liquide n'est pas au repos.

#### Solution

Le champ parallèle ne comporte aucune accélération selon $x$. La pesanteur est selon $z$ et le terme visqueux n'a qu'une composante selon $z$. La projection normale impose donc $\partial_x P=0$ : on peut transporter la pression de la surface au centre de la tranche. À cette surface le sujet impose la continuité de pression. Comme la variation de pression dans l'air est négligeable, **$P$ est pratiquement uniforme et vaut la pression atmosphérique**.

> [!PIEGE]
> Ne pas imposer une loi hydrostatique au liquide en écoulement. Ici, le poids est compensé par les contraintes visqueuses, non par un gradient vertical de pression.

### Q34
> [!INDICATION]
> Prendre l'origine de $x$ au milieu de la tranche. Écrire le bilan des forces selon l'axe **descendant** et traduire la rigidification des deux interfaces.

#### Solution

Le terme convectif serait $v_z\partial_z v_z$ ; il est nul dans le problème local parallèle. Le terme instationnaire et le gradient de pression sont aussi nuls. La projection de Navier-Stokes devient

$$0=\rho g+\eta\frac{\mathrm d^2 v_z}{\mathrm dx^2}$$

L'intégration fournit un terme quadratique négatif, un terme linéaire et une constante. Par symétrie par rapport à $x=0$, le terme linéaire est nul. Le non-glissement sur les deux interfaces immobiles, en $x=\pm e/2$, fixe la constante. D'où

$$\boxed{v_z(x)=\frac{\rho g}{2\eta}\left[\left(\frac e2\right)^2-x^2\right]}$$

La vitesse est **positive vers le bas**, maximale au centre et nulle sur les faces.

### Q35
> [!INDICATION]
> Intégrer la vitesse, pas seulement sa valeur maximale, sur l'aire de la section horizontale.

#### Solution

Dans une bande d'aire $l\,\mathrm dx$, le débit élémentaire descendant est $l v_z(x)\,\mathrm dx$. L'intégrale du facteur géométrique est

$$\int_{-e/2}^{e/2}\left(\frac{e^2}{4}-x^2\right)\mathrm dx=\frac{e^3}{6}$$

Après multiplication par le préfacteur de Q34 :

$$\boxed{d_v(z)=\frac{l\rho g}{12\eta}\,[e(z)]^3}$$

On retrouve le cube de l'épaisseur : à largeur constante, la section contribue pour un facteur $e$ et la vitesse moyenne pour un facteur $e^2$. Le résultat s'exprime en $\mathrm{m^3\,s^{-1}}$.

### Q36
> [!INDICATION]
> Fixer dans l'espace les cotes $z$ et $z+\mathrm dz$. Quelle différence de débits augmente le volume de liquide compris entre ces cotes ?

> [!INDICATION]
> Garder d'abord une forme de conservation, puis dériver le cube de l'épaisseur.

#### Solution

À l'instant $t$, la tranche contient la masse $\rho l e(z,t)\,\mathrm dz$. Le débit à la cote $z$ entre dans la tranche et celui à la cote $z+\mathrm dz$ en sort. Ainsi :

$$\rho l\,\mathrm dz\,\partial_t e=\rho\big[d_v(z,t)-d_v(z+\mathrm dz,t)\big]$$

Le développement au premier ordre conduit à **$l\partial_t e+\partial_z d_v=0$**. En employant le débit quasi stationnaire admis par l'énoncé, deux écritures équivalentes de l'équation sont

$$\partial_t e+\frac{\rho g}{12\eta}\partial_z(e^3)=0$$

$$\boxed{\partial_t e+\frac{\rho g}{4\eta}e^2\partial_z e=0}$$

Le signe est contrôlable : si le débit sortant est plus grand que le débit entrant, le film doit s'amincir.

### Q37
> [!INDICATION]
> Une solution de l'équation dans l'intérieur satisfait-elle nécessairement le bilan au sommet du film ?

#### Solution

Pour $e=e_0$ partout, l'équation locale est satisfaite : les débits entrant et sortant de chaque tranche sont égaux. Mais ils sont aussi **non nuls**. La première tranche, située tout en haut, aurait donc besoin d'un réservoir qui l'alimente continûment au débit $l\rho g e_0^3/(12\eta)$. Ce réservoir n'existe pas pendant le drainage du film sur son cadre. **La solution constante est inadmissible pour le film entier à tout instant**, même si elle peut subsister dans la partie basse pendant un certain temps.

### Q38
> [!INDICATION]
> Remplacer $e$ par $fh$ sans oublier le carré dans le coefficient de $\partial_z e$. Diviser ensuite de façon à isoler toute la dépendance temporelle.

#### Solution

Posons $a=\rho g/(4\eta)$. La dérivée temporelle est $fh'$, et le terme non linéaire est $af^2f'h^3$. On obtient donc, là où $e>0$,

$$aff'=-\frac{h'}{h^3}$$

Le membre de gauche ne change pas si l'on fait varier $t$ à $z$ fixé ; le membre de droite ne change pas si l'on fait varier $z$ à $t$ fixé. Leur valeur commune est donc une constante $C$ :

$$\boxed{\frac{\rho g}{4\eta}f(z)f'(z)=-h'(t)h(t)^{-3}=C}$$

### Q39
> [!INDICATION]
> Reconnaître dans $ff'$ une dérivée. Pour fixer la constante spatiale d'intégration, utiliser le bord par lequel aucun liquide n'arrive.

#### Solution

La solution temporelle donnée est réelle pour $C>0$. L'équation spatiale donne $(f^2)'=2C/a$, puis $f^2=2Cz/a+b$. Dans ce modèle sans alimentation au sommet, $d_v(0,t)=0$ ; la loi de débit implique $e(0,t)=0$. Ainsi $b=0$. La même origine spatiale correspond à un front d'amincissement qui part de $z=0$ à $t=0$.

En multipliant la racine positive de $f^2$ par le facteur temporel imposé, $C$ disparaît et il reste

$$\boxed{e(z,t)=\alpha\sqrt{\frac{z}{t}}}$$

$$\boxed{\alpha=\sqrt{\frac{4\eta}{\rho g}}}$$

> [!METHODE]
> Ne pas imposer $e(z,0)=e_0$ à cette formule singulière en $t=0$. Elle ne décrit que la zone **déjà amincie** ; c'est son raccordement au plateau d'épaisseur $e_0$ qui porte l'information initiale.

### Q40
> [!INDICATION]
> Le front n'est pas un lieu où l'épaisseur saute à zéro. Identifier les deux valeurs d'épaisseur qui doivent y coïncider.

#### Solution

Au front, la solution amincie rejoint continûment le plateau : $\alpha\sqrt{z_l/t}=e_0$. Cela donne

$$\boxed{z_l(t)=\frac{\rho g e_0^2}{4\eta}\,t}$$

Pour $z<z_l$ le profil de Q39 est inférieur à $e_0$ ; pour $z>z_l$, son prolongement excéderait $e_0$ et ne doit pas être retenu. Le profil complet peut s'écrire, tant qu'il reste du film sur le cadre :

$$e(z,t)=\min\left(e_0,\sqrt{\frac{4\eta z}{\rho g t}}\right)$$

### Q41
> [!INDICATION]
> Un profil du film montre **deux** faces. Utiliser $z$ vertical descendant et placer une demi-épaisseur de chaque côté de l'axe.

#### Solution

À un instant donné, dans la région amincie, les interfaces vérifient $2|x|/e_0=\sqrt{z/z_l}$. Pour tracer $z$ en fonction de $x$, il faut donc une **parabole** et non deux segments obliques :

$$z=z_l\left(\frac{2x}{e_0}\right)^2,\qquad -e_0/2\le x\le e_0/2$$

Voici un gabarit de tracé avec les deux axes mesurés en unités de $e_0$. Les ordonnées croissent **vers le bas** :

| $x/e_0$ | $-1/2$ | $-1/4$ | $0$ | $1/4$ | $1/2$ |
|---|---:|---:|---:|---:|---:|
| $z/e_0$ à $t_1$ | $0{,}1$ | $0{,}025$ | $0$ | $0{,}025$ | $0{,}1$ |
| $z/e_0$ à $t_2$ | $5$ | $1{,}25$ | $0$ | $1{,}25$ | $5$ |

Pour chaque ligne, relier les points par la parabole, puis tracer les deux demi-droites verticales issues de ses extrémités vers le bas. Les deux tracés ont la même largeur maximale $e_0$ ; **c'est la profondeur de la zone amincie qui a été multipliée par 50**.

### Q42
> [!INDICATION]
> Dériver la position du front. Pour tester l'approximation d'interfaces quasi verticales, estimer la pente de l'épaisseur près du raccordement.

#### Solution

La loi $z_l\propto t$ donne une progression à vitesse constante vers le bas :

$$\boxed{\frac{\mathrm dz_l}{\mathrm dt}=\frac{\rho g e_0^2}{4\eta}}$$

Dans la calotte, $\partial_z e=e/(2z)$. La pente de l'épaisseur du côté aminci du raccordement est donc $e_0/(2z_l)$ : elle vaut environ $5$ au premier instant, contre $0{,}1$ au second. Dans la phase initiale, la variation suivant $z$ n'est pas lente à l'échelle de l'épaisseur. **L'approximation d'écoulement entre parois presque verticales n'y est pas fiable.** Même plus tard, la pente calculée diverge tout près de $O$ ; la description locale ne résout pas le raccordement réel au cadre.

## Partie III — Film noir

**III.A — Attraction de van der Waals.** On change ici d'échelle : deux molécules ont une énergie d'interaction de paire, alors qu'un plan de matière contient un très grand nombre de partenaires à des distances différentes.

### Q43
> [!INDICATION]
> Choisir l'axe normal au demi-espace et passant par $A$. Découper chaque plan parallèle à sa frontière en couronnes centrées sur cet axe.

> [!INDICATION]
> Intégrer d'abord sur le rayon de la couronne ; à cote fixée, le carré de la distance est une bonne variable d'intégration.

#### Solution

Plaçons $A$ en $z=0$, le premier plan de molécules en $z=d$ et la matière $B$ en $z\ge d$. À cote $z$ fixée, tous les points d'un cercle de rayon $s$ sont à distance $\sqrt{s^2+z^2}$ de $A$. La couronne élémentaire contient $n_B\,2\pi s\,\mathrm ds\,\mathrm dz$ molécules. Son énergie est l'énergie de paire multipliée par cet effectif. On a donc

$$E(d)=-2\pi K n_B\int_d^\infty\left(\int_0^\infty\frac{s\,\mathrm ds}{(s^2+z^2)^3}\right)\mathrm dz$$

À $z$ fixé, posons $u=s^2+z^2$. On trouve

$$\int_0^\infty\frac{s\,\mathrm ds}{(s^2+z^2)^3}=\frac12\int_{z^2}^\infty u^{-3}\,\mathrm du=\frac{1}{4z^4}$$

Il reste à intégrer cette expression suivant $z$, d'où

$$\boxed{E(d)=-\frac{\pi K n_B}{6d^3}}$$

> [!METHODE]
> L'intégration sur un volume transforme la puissance $-6$ de la distance en puissance $-3$. C'est un contrôle dimensionnel : $K$ a pour dimension énergie fois longueur à la puissance six, et $n_B/d^3$ est en $\mathrm{m^{-6}}$.

**III.B — Double couche électrostatique.** Dans cette partie, $e$ est la charge élémentaire positive. Les longueurs de Bjerrum et de Debye répondent à deux questions différentes : interaction d'une **paire** d'ions ou écrantage **collectif** d'une paroi.

### Q44
> [!INDICATION]
> Partir du potentiel créé par la première charge, nul à l'infini, et y placer la seconde.

#### Solution

Le potentiel à distance $r$ de $q_1$ est $q_1/(4\pi\varepsilon_0 r)$ dans le vide. Le produit par $q_2$ donne l'énergie de la paire :

$$\boxed{V(r)=\frac{q_1q_2}{4\pi\varepsilon_0 r}}$$

Le signe est celui du produit des charges. L'énergie tend bien vers zéro quand on éloigne les deux charges à l'infini.

### Q45
> [!INDICATION]
> Former le rapport de l'énergie électrostatique en solution à l'énergie thermique. Pour quelle distance ce rapport est-il de l'ordre de l'unité ?

#### Solution

Pour deux charges $+e$ dans l'eau, il faut remplacer $\varepsilon_0$ par $\varepsilon=\varepsilon_r\varepsilon_0$. Fixons la distance caractéristique par l'égalité $V(l_B)=k_BT$. On obtient

$$\boxed{l_B=\frac{e^2}{4\pi\varepsilon_r\varepsilon_0 k_BT}}$$

Le rapport $V(r)/(k_BT)$ vaut $l_B/r$. Ainsi les deux énergies sont comparables **autour de** $l_B$ ; au-delà, c'est l'agitation thermique qui l'emporte sur l'énergie de paire.

### Q46
> [!INDICATION]
> Garder les constantes en unités SI et ne convertir en nanomètres qu'à la fin.

#### Solution

Au voisinage de $300\ \mathrm K$, l'énergie thermique vaut environ $4{,}14\times10^{-21}\ \mathrm J$. Le facteur électrostatique $e^2/(4\pi\varepsilon_r\varepsilon_0)$ est une énergie multipliée par une longueur. Leur quotient donne

$$\boxed{l_B\simeq6{,}96\times10^{-10}\ \mathrm m\simeq0{,}70\ \mathrm{nm}}$$

Cette longueur ne dépend pas de la concentration de sel dans le modèle : seuls la charge, le solvant et la température sont intervenus.

### Q47
> [!INDICATION]
> L'énergie d'une charge dans un potentiel donné est linéaire en cette charge. Fixer le zéro du potentiel dans le volume de la solution.

#### Solution

Pour $\psi(\infty)=0$, les énergies à utiliser dans les facteurs de Boltzmann sont

$$\begin{aligned}
E_{p+}(x)&=+e\psi(x),\\
E_{p-}(x)&=-e\psi(x).
\end{aligned}$$

Près d'une paroi négative, $\psi<0$ ; l'énergie d'un cation y est plus basse que dans le volume. Ce signe annonce une accumulation de cations.

### Q48
> [!INDICATION]
> Dans un petit volume donné, compter les charges avec leur signe avant de diviser par ce volume.

#### Solution

Les concentrations sont **particulaires**. Il y a $c_+\,\mathrm dV$ cations et $c_-\,\mathrm dV$ anions dans $\mathrm dV$. La charge volumique de la solution est donc

$$\boxed{\rho(x)=e c_+(x)-e c_-(x)}$$

La charge des têtes fixées à la surface n'est pas à ajouter à cette densité dans le liquide ; c'est une charge de paroi.

### Q49
> [!INDICATION]
> Introduire le potentiel réduit $u=e\psi/(k_BT)$ dans les deux lois de Boltzmann, puis regrouper les exponentielles de la densité de charge.

> [!INDICATION]
> Utiliser ensuite l'équation de Poisson plane. Vérifier le signe et la dimension du facteur devant le sinus hyperbolique.

#### Solution

Dans le volume loin de la paroi, chaque espèce du sel a la concentration $c_0$. Dans le potentiel réduit $u$, les concentrations locales sont $c_0\exp(-u)$ pour les cations et $c_0\exp(u)$ pour les anions. Leur différence donne

$$\rho=-2ec_0\sinh u$$

L'invariance parallèle au plan réduit le laplacien à une dérivée seconde selon $x$. En multipliant $\psi''=-\rho/(\varepsilon_r\varepsilon_0)$ par $e/(k_BT)$, on arrive à

$$u''=\frac{2e^2c_0}{\varepsilon_r\varepsilon_0 k_BT}\sinh u$$

Le coefficient est positif et a la dimension de l'inverse d'une surface. Par identification :

$$\boxed{\lambda_D=\sqrt{\frac{\varepsilon_r\varepsilon_0 k_BT}{2e^2c_0}}}$$

Enfin $e^2/(\varepsilon_r\varepsilon_0 k_BT)=4\pi l_B$. La seconde écriture demandée est donc

$$\boxed{\lambda_D=(8\pi l_B c_0)^{-1/2}}$$

> [!PIEGE]
> Le facteur 2 vient des **deux espèces** du sel monovalent. $c_0$ est la concentration de chacune loin du plan, pas leur somme.

### Q50
> [!INDICATION]
> Avant l'application numérique, transformer une concentration en moles par litre en un nombre de particules par mètre cube.

#### Solution

Une mole de sel monovalent dissocié fournit une mole de chaque espèce. La première solution est à $1\ \mathrm{mol\,m^{-3}}$, la seconde à $100\ \mathrm{mol\,m^{-3}}$. On multiplie par $\mathcal N_A$, puis on applique $\lambda_D=(8\pi l_B c_0)^{-1/2}$ :

| Concentration molaire | Densité particulaire de chaque espèce | Longueur de Debye à $300\ \mathrm K$ |
|---|---:|---:|
| $10^{-3}\ \mathrm{mol\,L^{-1}}$ | $6{,}02\times10^{23}\ \mathrm{m^{-3}}$ | **environ $9{,}7\ \mathrm{nm}$** |
| $0{,}1\ \mathrm{mol\,L^{-1}}$ | $6{,}02\times10^{25}\ \mathrm{m^{-3}}$ | **environ $0{,}97\ \mathrm{nm}$** |

Le rapport entre les deux résultats est prévisible sans calcul de constantes : multiplier la concentration par $100$ divise la portée de l'écrantage par $10$.

### Q51
> [!INDICATION]
> Écrire les deux solutions exponentielles de l'équation linéarisée. Laquelle est compatible avec une solution électriquement neutre loin du plan ?

#### Solution

L'hypothèse de faible potentiel signifie $|e\psi|\ll k_BT$, soit un module petit devant environ $26\ \mathrm{mV}$ à $300\ \mathrm K$. Comme $\sinh u\simeq u$, on a $\psi''=\psi/\lambda_D^2$. Sa solution générale sur $x\ge0$ est la combinaison d'une exponentielle croissante et d'une décroissante. Le retour à $\psi=0$ dans la solution loin du plan élimine l'exponentielle croissante. La condition $\psi(0)=\psi_0$ fixe l'autre coefficient :

$$\boxed{\psi(x)=\psi_0\exp(-x/\lambda_D)}$$

Le potentiel d'une paroi négative remonte vers zéro ; c'est son **module** qui décroît.

### Q52
> [!INDICATION]
> Réinjecter le profil de potentiel dans les lois de Boltzmann. Pour tracer, déterminer la valeur à la paroi, la limite dans le volume et le signe de l'écart entre les deux.

#### Solution

Avec $u_0=e\psi_0/(k_BT)$, les facteurs de Boltzmann évalués avec le potentiel de Q51 donnent

$$c_\pm(x)=c_0\exp\left[\mp u_0\exp(-x/\lambda_D)\right]$$

À la précision du calcul de faible potentiel, on développe aussi l'exponentielle extérieure :

$$\boxed{c_\pm(x)\simeq c_0\left[1\mp u_0\exp(-x/\lambda_D)\right]}$$

Comme $u_0<0$, les contre-ions positifs sont en excès près de la paroi. Les co-ions négatifs en sont repoussés. Pour tracer sur les mêmes axes, posons $b=|u_0|$. Les coordonnées suivantes donnent les deux profils au premier ordre :

| $x$ | $0$ | $\lambda_D$ | $\infty$ |
|---|---:|---:|---:|
| $c_+/c_0$ | $1+b$ | $1+b/\exp(1)$ | $1$ |
| $c_-/c_0$ | $1-b$ | $1-b/\exp(1)$ | $1$ |

Relier par deux exponentielles, l'une décroissante au-dessus de la droite $c=c_0$, l'autre croissante au-dessous. **La longueur de Debye est la distance de décroissance d'un facteur $\exp(1)$ de la perturbation** ; à quelques longueurs de Debye, la paroi est pratiquement écrantée.

**III.C — Énergie d'interaction entre les parois.** La somme d'une attraction et d'une répulsion ne donne pas nécessairement un équilibre stable. Il faut déterminer si un petit déplacement ramène l'épaisseur vers sa valeur d'équilibre.

### Q53
> [!INDICATION]
> Étudier séparément les limites en $D=0$ des deux termes de l'énergie. Le modèle permet-il l'interpénétration des molécules ?

#### Solution

L'énergie par unité de surface considérée est

$$E_t(D)=-\frac{H}{12\pi D^2}+W_0\exp(-D/\lambda_D)$$

Le terme répulsif ne dépasse pas $W_0$, alors que le terme attractif diverge vers $-\infty$ lorsque $D\to0$. Cela prédirait un gain d'énergie sans limite en comprimant tout le film jusqu'à une épaisseur nulle. Or la description par deux demi-espaces continus et des interactions attractives en $r^{-6}$ n'est plus valable au contact. La taille des têtes polaires et la répulsion à très courte portée empêchent l'interpénétration.

**Allure corrigée :** en suivant la courbe vers les $D$ décroissants, remplacer la chute finale par un minimum à distance moléculaire, puis une remontée très raide aux plus petites distances. Aucune abscisse précise de ce retournement ne résulte de la loi fournie.

### Q54
> [!INDICATION]
> Partir d'une grande épaisseur et descendre en énergie. Distinguer le premier puits susceptible d'arrêter le drainage de l'état accessible si la barrière suivante est franchie.

#### Solution

La force d'interaction par unité d'aire, comptée vers les $D$ croissants, est $-\mathrm dE_t/\mathrm dD$. Un minimum correspond à une force de rappel : un écart vers les grandes ou les petites épaisseurs fait remonter l'énergie. Un maximum est au contraire instable.

- **Film noir commun.** L'attraction attire d'abord les parois l'une vers l'autre. Le recouvrement des doubles couches produit une répulsion qui peut créer un minimum à distance relativement grande. Le film peut rester dans ce puits, même s'il n'est que métastable.
- **Film noir de Newton.** Si la barrière qui protège le premier puits est franchie, ou si elle manque, le rapprochement se poursuit jusqu'au puits à courte distance de Q53. La très courte portée de la répulsion de contact explique l'épaisseur plus faible de cet état.

Il ne s'agit pas de deux ordres d'interférence optique : **ce sont deux épaisseurs mécaniquement stabilisées**, toutes deux assez faibles pour réfléchir peu de lumière.

### Q55
> [!INDICATION]
> Reprendre l'effet de la concentration sur la longueur de Debye et en déduire la portée de la barrière répulsive. Il n'est pas nécessaire de lire une abscisse sur la figure 7.

#### Solution

Une salinité plus élevée réduit $\lambda_D$. À distance $D$ donnée, le facteur $\exp(-D/\lambda_D)$ devient plus petit : la répulsion des doubles couches est de plus courte portée. Elle peut alors ne plus arrêter le rapprochement dans le puits correspondant au film commun. L'accès au puits de faible épaisseur est facilité.

**Le sel en forte concentration favorise donc le film noir de Newton ; à salinité moindre, la répulsion à plus grande distance favorise le film noir commun.** C'est une tendance qualitative : rien dans les données ne fixe une concentration seuil de transition.

## Bilan

- **Pour exploiter une onde stationnaire**, imposer les conditions aux limites au champ total et distinguer nœud, ventre et période spatiale. Le test expérimental le plus direct ici est le comptage des cinq demi-longueurs d'onde.
- **Pour homogénéiser un mélange**, revenir aux grandeurs additives. On additionne masses et variations de volume, jamais directement les célérités.
- **Pour interpréter une couleur de lame mince**, inclure le déphasage de réflexion et préciser s'il s'agit d'une radiation renforcée ou d'une bande supprimée dans du blanc. Une teinte n'indique pas à elle seule l'ordre.
- **Pour passer du local au global en mécanique des fluides**, calculer d'abord un profil et un débit, puis conserver la masse entre deux sections. La condition au sommet et le raccordement au plateau sont aussi importants que l'équation aux dérivées partielles.
- **Pour analyser le film noir**, distinguer la longueur de Bjerrum, caractéristique d'une paire de charges, de la longueur de Debye, sensible à la concentration. C'est la portée de la répulsion, et non le seul signe de l'interaction, qui décide si le film peut atteindre le puits de très faible épaisseur.
