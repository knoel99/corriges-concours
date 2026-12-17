# X PC — Physique A 2014 · Corrigé guidé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | GPT-6.2 Sol | ultra · standard | non renseignée | — |

## Présentation du sujet

L'épreuve « Pièges optiques » dure quatre heures, sans calculatrice. On demande un seul chiffre significatif pour les applications numériques. Chercher d'abord chaque question, puis lire une indication et reprendre le calcul avant d'ouvrir la solution.

- **Q1 à Q12.** Le développement du champ autour d'un dipôle sépare la force et le couple. On passe ensuite au dipôle induit et à la stabilité dans un faisceau avec diffusion.
- **Q13 à Q18.** La diffraction de la pupille et le plan focal donnent la taille de la tache. Sa courbure d'intensité fournit une estimation de la raideur transverse par watt.
- **Q19 à Q25.** Le nombre de Reynolds justifie le modèle visqueux. La réponse en fréquence et la lecture du coude permettent de calibrer un second piège.
- **Q26 à Q30.** Une marche aléatoire modélise la chaîne idéale. On lit la pente à faible force pour estimer la longueur des segments, puis on compare le signal du piège au bruit thermique.

Les Q1 à Q9, Q14 à Q16, Q19 et Q25 à Q27 permettent de progresser par calculs courts. Réserver du temps aux deux lectures graphiques et au changement de modèle entre les deux pièges. Les courbes des figures 2 et 4 sont consultables dans le PDF du sujet.

## Partie 1 — Force exercée par le champ électromagnétique sur une particule diélectrique

## 1.1 — Force de piégeage

**Rappel de cours.** La force de chaque charge est donnée par la loi de Coulomb sous la forme locale $q\vec E$. Son moment en un point est le produit vectoriel du bras de levier par la force. L'approximation dipolaire exploite une séparation des charges petite devant l'échelle de variation spatiale du champ. Un développement limité suffit à distinguer la translation du dipôle et sa rotation.

### Q1

> [!INDICATION]
> Appliquer la définition du moment dipolaire à chaque charge en prenant le milieu comme origine.

#### Solution

Le vecteur $\vec a=\overrightarrow{BA}$ va de la charge négative à la charge positive. La somme des moments des deux charges donne

$$
\boxed{\vec p=q\vec a}
$$

### Q2

> [!INDICATION]
> Écrire séparément les deux forces électriques et leurs deux moments en O.

> [!INDICATION]
> Effectuer un développement limité de part et d'autre du milieu. Repérer les termes qui s'annulent dans une somme et dans une différence.

#### Solution

La force exacte est la différence des forces électriques sur les deux charges.

$$
\vec F=q\bigl[\vec E(A)-\vec E(B)\bigr]
$$

Le développement de part et d'autre de $O$ donne, au premier ordre en $\vec a$,

$$
\boxed{\vec F=(\vec p\cdot\vec\nabla)\vec E(O)}
$$

Le moment en $O$ fait intervenir la somme des champs aux deux points, puisque les deux bras de levier sont opposés et que les charges le sont aussi.

$$
\vec M_O=\frac{q\vec a}{2}\times\bigl[\vec E(A)+\vec E(B)\bigr]
$$

À l'ordre dipolaire, il vient

$$
\boxed{\vec M_O=\vec p\times\vec E(O)}
$$

> [!METHODE]
> Dans le développement du champ, les contributions de premier ordre changent de signe d'une extrémité à l'autre. La différence sélectionne la variation du champ. Dans le moment, l'inversion à la fois du bras de levier et de la charge conserve le terme de champ uniforme.

### Q3

> [!INDICATION]
> Associer le signe du couple à une petite rotation. On peut aussi examiner les extrema de l'énergie d'un dipôle orientable dans un champ fixé.

#### Solution

Le moment tend à aligner le dipôle sur le champ, dans le même sens. En effet, à champ local fixé, l'énergie d'orientation $-\vec p\cdot\vec E(O)$ présente un minimum lorsque les deux vecteurs sont de même sens et un maximum lorsqu'ils sont de sens opposés. **L'orientation parallèle de même sens est stable, l'orientation opposée est instable.**

### Q4

> [!INDICATION]
> Identifier la direction de la dérivée dans l'expression de Q2.

#### Solution

Pour $\vec p=p\vec u_x$ et $\vec E=E\vec u_x$, avec $p$ et $E$ algébriques, la dérivée directionnelle se réduit à la dérivée selon $x$.

$$
\boxed{\vec F=p\frac{\partial E}{\partial x}\vec u_x}
$$

### Q5

> [!INDICATION]
> Distinguer le sens du vecteur champ et le sens dans lequel sa norme augmente. Pour un champ algébrique, dériver son carré aide à relier les deux.

#### Solution

Si $p$ est de même signe que $E$, la force pousse le dipôle le long de l'axe $x$ vers les régions où $|E|$ augmente. Si le dipôle est maintenu en sens opposé au champ, la force est dirigée vers les champs plus faibles. Dans un champ uniforme, la force totale est nulle.

> [!PIEGE]
> Le sens de la force dépend de la variation spatiale du champ. Lorsque le champ diminue dans son propre sens, un dipôle aligné avec lui est attiré dans le sens opposé à ce vecteur.

### Q6

> [!INDICATION]
> Rapprocher le produit permittivité fois champ d'une densité surfacique au moyen du théorème de Gauss.

#### Solution

Le produit $\varepsilon_0 E$ a la dimension d'une charge par unité de surface. Multiplié par $a^3$, il a donc la dimension d'un moment dipolaire, charge fois longueur. **La polarisabilité $\alpha$ définie dans le sujet est sans dimension.**

### Q7

> [!INDICATION]
> Repartir de la force sur les deux charges en y remplaçant leur moment par sa valeur induite locale.

> [!INDICATION]
> Utiliser Maxwell-Faraday dans le régime indiqué, puis simplifier l'identité vectorielle du sujet.

#### Solution

La force de Q2, appliquée au dipôle de valeur locale $\vec p=\varepsilon_0a^3\alpha\vec E$, donne

$$
\vec F=\varepsilon_0a^3\alpha(\vec E\cdot\vec\nabla)\vec E
$$

L'équation de Maxwell-Faraday impose $\vec\nabla\times\vec E=\vec 0$ puisque le champ magnétique est indépendant du temps. Dans l'identité fournie, il reste alors uniquement le terme de dérivation directionnelle.

$$
\boxed{\vec F=\frac{\varepsilon_0a^3\alpha}{2}\vec\nabla(E^2)}
$$

> [!PIEGE]
> La dérivée directionnelle issue de Q2 porte sur le champ appliqué. Le moment induit est évalué au centre, après le développement des forces sur les deux charges. Cela évite un facteur deux parasite dans la force de gradient.

## 1.2 — Stabilité du piège et force de diffusion

**Rappel de cours.** Pour étudier la stabilité axiale, partir d'une position où la somme des forces est nulle, puis examiner si la force s'oppose à un petit déplacement. Une force élastique est le premier terme de ce développement lorsqu'il existe un rappel linéaire. Le faisceau introduit un second effet, le transfert de quantité de mouvement dans son sens de propagation.

### Q8

> [!INDICATION]
> Regarder le signe de la force axiale de chaque côté du maximum ou utiliser un potentiel dont elle dérive.

> [!INDICATION]
> Discuter séparément les deux signes de la polarisabilité.

#### Solution

La force axiale vaut

$$
F_z=\frac{\varepsilon_0a^3\alpha}{4}\partial_z(E_0^2)
$$

Elle s'annule au maximum $z_m$ de l'amplitude $E_0$. Le potentiel axial est $-\varepsilon_0a^3\alpha E_0^2/4$, à une constante près. **L'équilibre est stable pour $\alpha>0$ et instable pour $\alpha<0$.** Pour $\alpha=0$, la force est nulle partout et il n'y a aucun rappel.

### Q9

> [!INDICATION]
> Isoler le facteur de même dimension qu'une densité volumique d'énergie. Examiner ensuite la dimension de la pulsation divisée par la vitesse de la lumière.

#### Solution

Le terme $\varepsilon_0E_0^2$ a la dimension d'une densité volumique d'énergie. Le terme $a^6(\omega/c)^4$ a la dimension d'une aire. Leur produit s'exprime en $\mathrm{J\,m^{-1}}$, soit en newtons.

### Q10

> [!INDICATION]
> Additionner les composantes axiales des deux forces, en orientant l'axe dans le sens de propagation.

> [!INDICATION]
> Développer la dérivée du carré de l'amplitude. Factoriser son carré pour faire apparaître une dérivée logarithmique.

#### Solution

Dans la région éclairée où $E_0>0$, la force axiale totale se factorise.

$$
F_z=\frac{\varepsilon_0\alpha a^3}{2}E_0^2\left(\partial_z\ln E_0+\frac{\alpha a^3\omega^4}{6\pi c^4}\right)
$$

Pour $\alpha\ne 0$, l'annulation de la parenthèse fixe la position d'équilibre.

$$
\boxed{\left.\partial_z\ln E_0\right|_{z_{\mathrm{eq}}}=-\frac{\alpha a^3\omega^4}{6\pi c^4}}
$$

> [!METHODE]
> La factorisation exploite la même dépendance en amplitude pour la diffusion et pour une partie du terme de gradient. L'équilibre dépend ainsi de la pente relative du profil, exprimée par sa dérivée logarithmique.

### Q11

> [!INDICATION]
> Examiner le sens de la force totale au foyer. Chercher le côté où la force de gradient peut s'opposer à cette force pour une particule attirée par les champs forts.

#### Solution

Au maximum $z_m$, la force de gradient s'annule tandis que la force de diffusion pousse dans le sens $+z$. Pour $\alpha>0$, la compensation demande un gradient d'amplitude négatif. **L'équilibre issu du foyer est donc déplacé vers l'aval, sur le flanc décroissant du faisceau**, si le gradient y est suffisant pour équilibrer la diffusion.

### Q12

> [!INDICATION]
> Une petite perturbation autour de l'équilibre permet de déterminer si la force tend à ramener la bille.

> [!INDICATION]
> Dériver la forme factorisée obtenue à la Q10. Utiliser la condition d'équilibre pour éliminer un des termes.

#### Solution

Lorsqu'on dérive la force totale de Q10, le terme issu de la dérivation de $E_0^2$ s'annule en $z_{\mathrm{eq}}$, puisque la parenthèse y est nulle. Il reste

$$
\left.\partial_z F_z\right|_{z_{\mathrm{eq}}}
=\frac{\varepsilon_0\alpha a^3}{2}E_0^2(z_{\mathrm{eq}})
\left.\partial_z^2\ln E_0\right|_{z_{\mathrm{eq}}}
$$

Pour le piège à $\alpha>0$, une force linéaire de rappel demande que cette dérivée soit négative.

$$
\boxed{\left.\partial_z^2\ln E_0\right|_{z_{\mathrm{eq}}}<0}
$$

Si cette dérivée seconde s'annule, le signe de la force au voisinage de l'équilibre dépend des ordres supérieurs.

## Partie 2 — Faisceau laser focalisé par un objectif de microscope

**Rappel de cours.** En diffraction de Fraunhofer, les amplitudes des contributions de la pupille s'ajoutent avec une phase qui dépend de la direction d'observation. Une lentille transforme cette répartition angulaire en une figure dans son plan focal. L'enchaînement demandé passe d'une largeur géométrique à une densité de puissance, puis à une raideur locale.

### Q13

> [!INDICATION]
> Découper la fente en sources secondaires d'amplitudes égales par unité de largeur.

> [!INDICATION]
> Projeter la séparation entre un point de la fente et son centre sur la direction d'observation, puis intégrer le facteur de phase.

#### Solution

On note $u$ la coordonnée dans la largeur de la fente et $k=2\pi/\lambda$. À l'infini, la différence de marche par rapport au centre de la fente vaut, au signe de phase près, $u\sin\theta$. Chaque élément de largeur $\mathrm du$ a la même amplitude incidente. La somme cohérente s'écrit, à un facteur indépendant de $\theta$ près,

$$
\mathcal E(\theta)\propto\int_{-D/2}^{D/2} e^{ik u\sin\theta}\,\mathrm du
$$

L'évaluation de l'intégrale donne un facteur $D$ multiplié par le sinus cardinal.

$$
\boxed{\mathcal E(\theta)\propto\frac{\sin[kD\sin(\theta)/2]}{kD\sin(\theta)/2}}
$$

Le quotient est prolongé par continuité à la valeur $1$ sur l'axe.

> [!METHODE]
> La phase de référence est celle du centre de la pupille. Changer l'origine ne fait qu'ajouter un facteur de phase global, qui disparaît lorsqu'on calcule le module carré.

### Q14

> [!INDICATION]
> Pour passer d'une somme cohérente de champs à la grandeur photométrique, appliquer la relation entre intensité et amplitude complexe.

#### Solution

L'intensité étant proportionnelle au module carré de l'amplitude, si $I(0)$ désigne l'intensité sur l'axe on obtient

$$
\boxed{I(\theta)=I(0)\left[\frac{\sin[kD\sin(\theta)/2]}{kD\sin(\theta)/2}\right]^2}
$$

> [!PIEGE]
> Un changement de signe du sinus cardinal correspond à un changement de phase de l'amplitude. Une intensité mesurée est toujours positive ou nulle.

### Q15

> [!INDICATION]
> Tracer le rayon passant par le centre optique. Repérer son intersection avec le plan focal image, puis utiliser la géométrie du triangle.

#### Solution

Le rayon qui passe par le centre optique permet de repérer le foyer du faisceau incliné dans le plan focal image. Sa coordonnée selon $y$ est nulle et sa position selon $x$ vaut

$$
\boxed{x=f\tan\theta}
$$

Dans l'approximation paraxiale, $x\simeq f\theta$.

### Q16

> [!INDICATION]
> Chercher le premier zéro non nul du sinus qui apparaît au numérateur.

> [!INDICATION]
> Vérifier que l'angle obtenu est petit. Déterminer la largeur en utilisant les zéros des deux côtés de l'axe.

#### Solution

Le premier zéro positif de la figure de diffraction vérifie

$$
\sin\theta_1=\frac{\lambda}{D}
$$

Comme $\lambda\ll D$, la distance entre l'axe et ce zéro dans le plan focal vaut $x_1\simeq f\lambda/D$. La largeur entre les deux premiers zéros est

$$
\boxed{w\simeq2N_o\lambda}
$$

Avec les valeurs du sujet,

$$
\boxed{w\simeq0{,}8\,\mu\mathrm m}
$$

> [!PIEGE]
> L'énoncé choisit comme diamètre la distance entre les deux premiers zéros. Le calcul d'une seule abscisse fournit le rayon de ce lobe.

### Q17

> [!INDICATION]
> Répartir la fraction dominante de la puissance transmise sur l'aire du lobe central de la tache physique. Distinguer la puissance reçue par cette aire et celle reçue par unité de surface.

#### Solution

Le lobe central concentre une fraction d'ordre un de la puissance transmise. La puissance qui traverse sa section vérifie donc $P_{\mathrm{lobe}}\sim P$. Pour le faisceau focalisé en deux dimensions par la pupille circulaire, l'aire du lobe est de l'ordre de $w^2$. La densité surfacique de flux, utile pour la force de gradient, est

$$
\boxed{I\sim\frac{P}{w^2}}
$$

### Q18

> [!INDICATION]
> Relier l'intensité à la moyenne temporelle du carré du champ. Développer la force obtenue en un petit déplacement par rapport à l'axe.

> [!INDICATION]
> Développer au voisinage de zéro le profil de Q14 exprimé dans le plan focal. Utiliser la surface de la tache pour estimer l'intensité centrale et calculer la raideur par unité de puissance.

#### Solution

Dans l'estimation optique usuelle, l'intensité est $I\simeq\varepsilon_0cE_0^2/2$, à un facteur d'indice d'ordre un près. En développant l'équation (2) autour de l'axe, où $I'(0)=0$, on trouve

$$
k_p\simeq-\frac{\alpha a^3}{2c}I''(0)
$$

Le profil de la fente, ramené au plan focal et développé au voisinage de l'axe, donne

$$
I(x)=I(0)\left[1-\frac{1}{3}\left(\frac{\pi x}{x_1}\right)^2+O\left(\left(\frac{x}{x_1}\right)^4\right)\right]
$$

Avec $I(0)\sim P/(\pi x_1^2)$ pour la tache physique, on obtient

$$
\boxed{k_p\sim\frac{\pi\alpha a^3P}{3c x_1^4}}
$$

Pour $a=200\,\mathrm{nm}$ et $\alpha$ d'ordre un, cette estimation donne

$$
\boxed{\frac{k_p}{P}\sim10^{-3}\,\mathrm{N\,m^{-1}\,W^{-1}}}
$$

Ce coefficient dépend de l'approximation du profil focal. La puissance $P$ n'étant pas chiffrée, la valeur absolue de $k_p$ reste indéterminée pour ce piège.

> [!METHODE]
> Le profil de diffraction fixe la courbure au centre et le bilan de puissance fixe la hauteur du profil. Deux profils de même largeur peuvent donner des coefficients de raideur différents. Le modèle dipolaire est imposé ici pour l'estimation, avec un diamètre de bille voisin de quatre dixièmes de la longueur d'onde.

## Partie 3 — Calibration du piège par les fluctuations thermiques

**Rappel de cours.** Un mouvement dans un fluide visqueux peut être étudié par superposition de réponses sinusoïdales tant que la traînée et le rappel sont linéaires. Pour une excitation proportionnelle à l'exponentielle complexe, chaque dérivation multiplie son amplitude par la pulsation fois l'unité imaginaire. La dynamique de la bille se lit alors comme un filtre qui atténue les variations rapides de la force.

### Q19

> [!INDICATION]
> Construire la vitesse caractéristique avec la distance et le temps fournis. Employer le diamètre de la bille de la partie 3.

#### Solution

Le nombre de Reynolds compare les effets d'inertie et de viscosité dans l'écoulement. Avec le diamètre de la bille comme longueur caractéristique et une vitesse typique $U$,

$$
\mathrm{Re}=\frac{\rho_e U(2a)}{\eta}
$$

Les excursions de l'ordre de $10\,\mathrm{nm}$ en $10^{-2}\,\mathrm s$ donnent une vitesse de l'ordre de $10^{-6}\,\mathrm{m\,s^{-1}}$. Pour la bille de diamètre $2\,\mu\mathrm m$,

$$
\boxed{\mathrm{Re}\sim2\times10^{-6}}
$$

### Q20

> [!INDICATION]
> Identifier les termes dominants dans la dynamique d'un fluide au nombre de Reynolds calculé.

> [!INDICATION]
> Estimer la contrainte de cisaillement, puis intégrer son échelle sur la surface de la bille.

#### Solution

À ce faible nombre de Reynolds, l'écoulement quasi stationnaire autour de la sphère est régi par un problème visqueux linéaire en la vitesse relative. La contrainte caractéristique est d'ordre $\eta v/a$ et s'exerce sur une aire d'ordre $a^2$. La force s'oppose à la vitesse.

$$
\boxed{\vec F_T=-C\eta a\vec v}
$$

Le coefficient $C$ est un nombre sans dimension fixé par la géométrie et les conditions aux limites.

Le temps de diffusion visqueuse sur une longueur $a$ est de l'ordre de $\rho_e a^2/\eta$. Ici, il vaut environ $10^{-6}\,\mathrm s$, ce qui est court devant la durée des excursions et devant le temps de réponse près de la coupure. La traînée quasi stationnaire est donc cohérente avec les échelles considérées.

> [!METHODE]
> La viscosité relie la contrainte au gradient de vitesse. Multiplier l'échelle de cette contrainte par une aire donne la bonne dépendance en rayon et laisse un coefficient géométrique sans dimension.

### Q21

> [!INDICATION]
> Faire le bilan des trois forces latérales en maintenant d'abord le terme inertiel.

> [!INDICATION]
> À partir de la masse et du coefficient de traînée, former un temps caractéristique et le comparer aux temps du mouvement.

#### Solution

La masse de la bille vaut $m=4\pi a^3\rho_p/3$. Le principe fondamental de la dynamique suivant $x$ donne

$$
m\ddot x=f_e(t)-k_px-\gamma\dot x
$$

Le coefficient de traînée est

$$
\boxed{\gamma=C\eta a}
$$

Le rapport de l'inertie à la traînée est de l'ordre de $m/(\gamma\tau)$ pour un mouvement de temps caractéristique $\tau$. En prenant $C=6\pi$, le temps inertiel vaut

$$
\frac{m}{\gamma}=\frac{2\rho_p a^2}{9\eta}
$$

Numériquement, il est de l'ordre de $2\times10^{-7}\,\mathrm s$, très inférieur au centième de seconde des excursions décrites et au temps caractéristique de la réponse près de la coupure (Q24). L'équation réduite s'écrit donc

$$
\boxed{f_e(t)=k_px+\gamma\dot x}
$$

> [!METHODE]
> Il y a deux temps distincts. Le temps inertiel $m/\gamma$ gouverne l'ajustement de la vitesse sous l'effet de la traînée. Le temps $\gamma/k_p$ gouverne le retour de la position vers l'équilibre dans le modèle réduit.

### Q22

> [!INDICATION]
> Écrire une réponse sinusoïdale de même pulsation que le forçage et remplacer la dérivation temporelle par son action sur le facteur exponentiel.

> [!INDICATION]
> Prendre le module et factoriser la raideur afin de lire l'amplitude statique et la pulsation caractéristique.

#### Solution

En régime sinusoïdal établi, $x(t)=\operatorname{Re}(\underline X e^{i\omega t})$. La dérivation multiplie l'amplitude complexe par $i\omega$, d'où

$$
\underline X=\frac{f_0}{k_p+i\gamma\omega}
$$

Le module de $\underline X$ s'écrit sous la forme demandée.

$$
\boxed{A=\frac{A_0}{\sqrt{1+\omega^2/\omega_c^2}}}
$$

L'amplitude statique et la pulsation de coupure sont données par

$$
A_0=\frac{|f_0|}{k_p}
$$

$$
\boxed{\omega_c=\frac{k_p}{\gamma}}
$$

> [!METHODE]
> La mise sous forme canonique isole l'échelle de fréquence. À la coupure, la contribution du terme de traînée et celle du terme élastique ont le même module. Les deux contributions restent en quadrature pour un forçage sinusoïdal.

### Q23

> [!INDICATION]
> Identifier le terme dominant sous la racine pour chacune des deux limites.

> [!INDICATION]
> La pente sur un graphe logarithmique correspond à l'exposant de la loi de puissance. Lire la grandeur représentée sur l'axe vertical de la figure.

#### Solution

À basse fréquence, $A$ tend vers $A_0$. À haute fréquence dans le modèle sans inertie,

$$
A\sim A_0\frac{\omega_c}{\omega}
$$

Les asymptotes en coordonnées logarithmiques se rejoignent en $\omega_c$.

~~~text
log A
  ^
  |------------------+
  |                  :\
  |                  : \
  |                  :  \  pente -1
  +------------------+---------> log omega
                 log omega_c
~~~

La figure 2 présente un plateau à basse fréquence et une décroissance approximativement de pente $-1$ au-delà du coude. Le passage de la pulsation à la fréquence translate l'abscisse logarithmique d'une constante. L'allure est compatible avec cette réponse si l'amplitude spectrale de l'excitation brownienne est approximativement constante dans la bande observée.

> [!PIEGE]
> Le graphe donne une amplitude. Une densité spectrale de puissance associée au même filtre décroîtrait comme le carré de cette amplitude. La loi haute fréquence de l'équation réduite s'interprète dans la bande où $\omega m/\gamma$ reste petit.

### Q24

> [!INDICATION]
> Lire sur la courbe le point d'atténuation issu de la Q22, ou prolonger les deux asymptotes jusqu'à leur intersection.

> [!INDICATION]
> Vérifier l'unité de l'axe horizontal avant de relier la lecture au rapport entre raideur et coefficient de traînée.

#### Solution

Dans le PDF du sujet, l'intersection des asymptotes de la figure 2 est de l'ordre de quelques centaines de hertz. On peut aussi lire l'abscisse où l'amplitude vaut celle du plateau divisée par $\sqrt{2}$. L'axe est gradué en hertz.

$$
f_c\simeq2\times10^2\,\mathrm{Hz}
$$

La pulsation de coupure $\omega_c=2\pi f_c$ est de l'ordre de $10^3\,\mathrm{rad\,s^{-1}}$. Pour $a=1\,\mu\mathrm m$ et $C=6\pi$, la calibration donne

$$
k_p=12\pi^2\eta a f_c
$$

$$
\boxed{k_p\simeq2\times10^{-5}\,\mathrm{N\,m^{-1}}}
$$

> [!PIEGE]
> La valeur lue sur l'axe horizontal est une fréquence en hertz. La relation de Q22 fait intervenir une pulsation en radians par seconde. Le facteur de conversion intervient directement dans la raideur.

### Q25

> [!INDICATION]
> Chercher en électrocinétique une équation linéaire du premier ordre dont le signal de sortie suit lentement les variations de l'entrée.

#### Solution

**Le circuit RC série avec sortie aux bornes du condensateur** présente une réponse passe-bas du premier ordre. Son équation $u_e=u_C+RC\,\dot u_C$ a la même structure que celle de la bille.

## Partie 4 — Application en biophysique

## 4.1 — Modèle de chaîne idéale

**Rappel de cours.** Pour une marche isotrope, chaque pas a un vecteur moyen nul. L'indépendance permet de factoriser la moyenne des produits entre pas différents. L'énergie donnée dans l'énoncé est une énergie effective de déformation à température fixée. La dériver fournit la force nécessaire pour imposer une extension.

### Q26

> [!INDICATION]
> Écrire le vecteur bout à bout en additionnant les pas orientés.

> [!INDICATION]
> Avant de prendre la moyenne, distinguer dans le carré les produits d'un vecteur par lui-même et les produits entre deux pas différents.

#### Solution

Le vecteur reliant les deux extrémités est la somme des vecteurs des segments. En élevant cette somme au carré puis en prenant la moyenne, on obtient

$$
\langle r^2\rangle=\sum_{i=1}^{N}\langle|\vec r_i|^2\rangle
+2\sum_{i<j}\langle\vec r_i\cdot\vec r_j\rangle
$$

Les orientations des différents pas sont indépendantes et isotropes. Tous les termes croisés sont donc nuls, tandis que chaque terme diagonal vaut $\ell^2$. Avec $L=N\ell$, il vient

$$
\boxed{\langle r^2\rangle=L\ell}
$$

> [!METHODE]
> La taille typique d'une marche idéale varie comme $\sqrt N$ fois la longueur du pas. L'addition directe des longueurs donne le contour total, qui correspondrait à une chaîne entièrement tendue.

### Q27

> [!INDICATION]
> Utiliser le travail fourni par l'agent extérieur pendant un allongement quasi statique de la chaîne, puis exploiter la taille quadratique trouvée à la Q26.

#### Solution

Sur l'axe orienté vers les $x$ croissants, la composante de la force exercée par la chaîne vaut $-\mathrm dU/\mathrm dx$. La force extérieure nécessaire au maintien de l'extension est opposée à ce rappel. En dérivant l'énergie donnée et en substituant le résultat de Q26, on trouve

$$
\boxed{f(x)=\frac{3k_BT}{\ell L}x}
$$

> [!PIEGE]
> La formule donne la force exercée par l'expérimentateur pour étirer la chaîne. La force exercée par la chaîne sur l'extrémité tirée est de sens opposé.

## 4.2 — Élasticité d'une molécule d'ADN

**Rappel de cours.** Une bille déplacée dans la zone harmonique du piège sert de capteur de force. La raideur calibrée convertit son déplacement par rapport à l'équilibre sans traction en force sur la molécule. Pour analyser la courbe d'élasticité, on rapporte ensuite l'extension de la molécule à sa longueur de contour.

### Q28

> [!INDICATION]
> Exprimer la force théorique directement en fonction de l'abscisse de la figure 4.

> [!INDICATION]
> Choisir un point repéré dans le domaine des faibles forces, où le modèle s'applique. Tenir compte de la graduation logarithmique de l'axe des forces.

#### Solution

Dans le domaine de validité du modèle, la force est proportionnelle à l'extension relative $x/L$. La longueur rigide effective s'en déduit par

$$
\ell=\frac{3k_BT}{f}\,\frac{x}{L}
$$

Le repère $f\simeq0{,}08\,\mathrm{pN}$ de la figure 4 du PDF correspond à $x/L\simeq0{,}45$. Avec $k_BT=4\times10^{-21}\,\mathrm J$,

$$
\boxed{\ell\simeq7\times10^{-8}\,\mathrm m}
$$

> [!METHODE]
> Calculer la pente initiale avec les valeurs physiques de force et d'extension relative. Sur un graphe semi-logarithmique, l'inclinaison du tracé résulte aussi de la transformation de l'axe vertical.

### Q29

> [!INDICATION]
> Faire un bilan de forces dans la nouvelle position moyenne. Pour chacune des billes, reprendre les données du piège auquel elle appartient.

#### Solution

Pour une force latérale constante, le déplacement de la position d'équilibre satisfait

$$
\delta x=\frac{f}{k_p}
$$

Pour $f=0{,}1\,\mathrm{pN}$ et le piège calibré à la Q24, cela donne

$$
\boxed{\delta x\simeq5\,\mathrm{nm}}
$$

Pour le piège de la partie 2, l'estimation de Q18 conduit à $\delta x\sim0{,}1\,\mathrm{nm}\,(1\,\mathrm W/P)$, tant que le déplacement reste dans la zone de rappel linéaire.

> [!PIEGE]
> L'extension de l'ADN et la déviation de la bille sont deux déplacements distincts. Le premier décrit la chaîne et le second donne accès à la force, une fois la raideur du piège connue.

### Q30

> [!INDICATION]
> Comparer le signal moyen de Q29 aux excursions latérales décrites dans la partie 3.

> [!INDICATION]
> Distinguer une mesure unique d'une moyenne portant sur de nombreuses fluctuations. Examiner comment la raideur agit sur le signal et sur le confinement.

#### Solution

Pour le piège calibré, le déplacement moyen sous $0{,}1\,\mathrm{pN}$ est inférieur aux excursions thermiques de l'ordre de $10\,\mathrm{nm}$ indiquées dans le sujet. **Une mesure instantanée résout mal une force de cet ordre.** En moyennant la position sur une durée couvrant de nombreuses fluctuations indépendantes, on peut mesurer le décalage moyen. Le piège est donc utilisable à faible force avec une mesure moyennée. Un piège moins raide accroît le décalage, sous réserve de conserver un confinement suffisant. À l'autre extrémité de la courbe de la figure 4, une force de 65 pN correspondrait à un déplacement de l'ordre de $3\,\mu\mathrm m$ en extrapolant cette calibration. L'accès à cette gamme de forces exige de vérifier la plage de rappel du piège choisi. Pour le piège de la partie 2, l'appréciation dépend de la puissance, qui fixe la raideur.

L'équipartition fournit un contrôle de l'ordre de grandeur des fluctuations. Pour un degré de liberté de potentiel harmonique, l'énergie potentielle moyenne vaut la moitié de l'énergie thermique. Avec la raideur de Q24 et l'énergie thermique donnée dans la partie 4, l'écart-type de la position est

$$
\sigma_x=\sqrt{\frac{k_BT}{k_p}}
$$

Cette échelle est de l'ordre de $10\,\mathrm{nm}$, comme les excursions annoncées. Le déplacement sous faible traction apparaît donc dans le déplacement moyen d'une série de mesures.

> [!METHODE]
> Une moyenne sur des positions séparées de plusieurs temps de relaxation réduit le bruit sur l'estimation du déplacement moyen. La mesure requiert aussi que la bille reste dans le domaine de déplacement où la calibration linéaire est valable.

## Bilan

La force de gradient dépend de la variation de l'intensité, tandis que la diffusion est proportionnelle à l'intensité locale et pousse vers l'aval. Factoriser les forces avant de les dériver exploite directement la condition d'équilibre. Pour un piège focalisé, distinguer le diamètre entre les premiers zéros, l'intensité au centre et sa courbure.

Pour analyser une calibration, partir du bilan dynamique, estimer le temps inertiel et identifier la gamme de fréquences où le modèle du premier ordre est valable. Sur un graphe logarithmique, vérifier les unités et la grandeur tracée avant de lire la coupure. La raideur calibrée relie ensuite une force au déplacement moyen de la bille.

Dans le modèle de chaîne idéale, le paramètre moléculaire se lit dans la pente initiale de la force en fonction de l'extension relative. L'usage d'une pince comme capteur demande alors de comparer la déviation de la bille aux fluctuations thermiques et de choisir une durée de mesure adaptée au temps de relaxation.
