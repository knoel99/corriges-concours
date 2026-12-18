# Mines-Ponts PC — Physique 2 2020 · Corrigé guidé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | GPT-6.2 Astra | max · vitesse non renseignée | non renseignée | — |

## Présentation du sujet

Qu’est-ce qui rend un détail observable ? Dans cette épreuve de 4 h sans calculatrice, la réponse change selon l’instrument : il faut distinguer deux images sur une rétine, transmettre une modulation spatiale, révéler un retard de phase, puis localiser l’origine d’un signal lumineux dans un volume. Distinguer **taille de l’image, résolution et contraste** permet de comprendre l’enchaînement des 28 questions.

| Partie | Questions | Outils principaux |
|---|---|---|
| I. Œil humain | Q1–Q3 | Petits angles, densité surfacique, diffraction par une pupille |
| II. Lentille boule | Q4–Q8 | Tracé de rayons, conjugaison, décomposition d’une mire en ondes planes |
| III. Contraste de phase | Q9–Q15 | Chemin optique, plan de Fourier, interférences de deux champs |
| IV. Microscopie non linéaire | Q16–Q28 | Oscillateur forcé, perturbation, spectre d’impulsions, focalisation gaussienne |

**Organisation possible.** Réserver environ 25 min à l’œil, 55 min à la lentille, 45 min au contraste de phase, 1 h 40 à la partie IV et 15 min à la vérification des signes et des unités. Q9–Q12, Q16–Q17 et Q21–Q24 offrent des points d’entrée même si un calcul précédent n’a pas abouti. Les passages les plus délicats sont la sélection de la racine en Q6, le statut de l’approximation en Q13 et le choix de la puissance du champ en Q27.

**Lecture des données.** Les documents de fin d’épreuve et les valeurs portées sur les courbes de la figure 6 ne sont pas accessibles dans le texte fourni. Les résultats dépendants sont présentés sous forme de valeurs redimensionnables. Une longueur d’onde ou une dimension utilisée pour normaliser une formule n’est pas une mesure tirée d’une figure.

## Partie I — Pouvoir de résolution de l’œil humain

Deux mécanismes différents imposent une séparation minimale. Le premier concerne le détecteur, qui est discret. Le second concerne l’image d’un point, qui n’est pas un point même si la mise au point est parfaite.

### Q1
> [!INDICATION]
> Partir de la surface disponible par cône. Quelle dimension transversale caractérise une cellule de cette aire ?

> [!INDICATION]
> Construire les images de deux points à l’infini dans le plan focal de l’œil au repos, puis comparer leur séparation au pas du détecteur.

#### Solution

Dans une zone de surface $S$ se trouvent environ $NS$ cônes. L’aire par cône est donc $1/N$, et la distance caractéristique entre centres de cônes voisins vaut $p\simeq N^{-1/2}$, à un facteur de pavage près.

Prenons un objet sur l’axe et l’autre dans une direction inclinée de $\alpha$. La rétine est dans le plan focal image pour la vision à l’infini. Le second point forme son image à la distance $f'\tan\alpha$ de l’image du premier. Il faut distinguer des positions rétiniennes distantes d’environ un pas. En radians :

$$\boxed{\alpha_1\simeq\frac{p}{f'}\simeq\frac{1}{f'\sqrt N}}$$

Pour passer aux minutes d’arc, on divise l’angle en radians par $2{,}9\times10^{-4}$. L’évaluation avec facteurs d’échelle donne

$$\alpha_1\simeq 0{,}45'\,\frac{17\,\mathrm{mm}}{f'}\sqrt{\frac{2\times10^5\,\mathrm{mm}^{-2}}{N}}.$$

Le coefficient $0{,}45'$ correspond à **un** pas pour les valeurs de normalisation, non à une lecture des documents 1 à 3. Un critère plus exigeant, selon lequel un cône sombre sépare deux cônes éclairés, utilise $2p$ : il doublerait l’angle, sans modifier sa dépendance en $N$ ou en $f'$.

> [!METHODE]
> Vérifier le produit $f'\sqrt N$ : il est sans dimension. Prendre $1/N$ pour une distance donnerait une erreur d’unité avant même le calcul numérique.

### Q2
> [!INDICATION]
> Pour une ouverture circulaire, comparer la distance entre deux maxima à la distance d’un maximum au premier minimum de sa propre tache.

#### Solution

La pupille diffracte la lumière. Un point à l’infini donne sur la rétine une tache dont le premier anneau sombre a pour rayon $r_{\mathrm A}\simeq 1{,}22\,\bar\lambda f'/D$. Les objets étant incohérents, les **intensités** de leurs taches s’ajoutent. Le critère de Rayleigh situe la limite lorsque le maximum de l’une se trouve sur le premier minimum de l’autre. On compare donc $f'\alpha_2$ à $r_{\mathrm A}$, d’où

$$\boxed{\alpha_2\simeq\frac{1{,}22\,\bar\lambda}{D}}$$

La focale a disparu : elle multiplie dans la même proportion le rayon de la tache et l’écart des centres. Avec les $500\,\mathrm{nm}$ de l’énoncé :

$$\alpha_2\simeq 2{,}1'\,\frac{1\,\mathrm{mm}}{D}.$$

Pour comparer sans présumer des valeurs documentaires, on calcule

$$\frac{\alpha_2}{\alpha_1}\simeq \frac{1{,}22\,\bar\lambda f'\sqrt N}{D}$$

avec le critère d’un pas. La valeur de travail $1'$ utilisée juste après est du même ordre que le seuil rétinien et supérieure au repère à un pas de Q1. Une pupille plus petite augmente le seuil de diffraction mais ne change pas le pas des cônes. Le seuil effectif est de l’ordre du **maximum** des deux seuils.

> [!PIEGE]
> Utiliser le rayon de la tache d’Airy, pas son diamètre. Le facteur $1{,}22$ correspond au premier minimum d’une pupille circulaire de **diamètre** $D$.

### Q3
> [!INDICATION]
> À taille de motif fixée, comment augmenter l’angle sous lequel on le voit, tout en conservant une image nette ?

#### Solution

À la distance $d$, deux points écartés de $a$ sont vus sous un angle voisin de $a/d$. Pour minimiser $a$ à la limite angulaire imposée, il faut prendre la plus petite distance à laquelle l’œil peut encore accommoder. C’est le punctum proximum $d_{\mathrm{pp}}$, et non la distance focale de l’œil.

$$
\begin{aligned}
a_1&\simeq d_{\mathrm{pp}}\alpha_2\\
   &\simeq 2{,}9\times10^{-4}\,d_{\mathrm{pp}}.
\end{aligned}
$$

À la distance conventionnelle de $25\,\mathrm{cm}$, cela donne **$a_1\simeq 73\,\mu\mathrm m$**. Pour une autre distance documentaire, multiplier ce résultat par $d_{\mathrm{pp}}/(25\,\mathrm{cm})$. Le diamètre d’un cheveu donne une comparaison familière pour cette longueur.

## Partie II — Microscope de Van Leeuwenhoek

On commence par demander ce que la lentille fait aux rayons. On demande ensuite ce qu’elle fait aux différentes directions d’une onde diffractée. La seconde description explique pourquoi un grandissement élevé ne garantit pas à lui seul une bonne résolution.

### Q4
> [!INDICATION]
> Choisir une position de l’objet qui permette l’observation sans accommodation. Depuis un même point de cet objet, construire un rayon central et un rayon incident parallèle à l’axe.

> [!INDICATION]
> Comparer l’angle du faisceau émergent à celui que pourrait sous-tendre le même objet à l’œil nu en vision nette.

#### Solution

Pour décrire l’usage en loupe, représentons la lentille par son centre $C$ et ses foyers. L’axe $z$ est dirigé de l’objet vers l’œil ; $x$ est la hauteur. Plaçons le pied $A$ de l’objet en $F$, et son sommet $B$ à la hauteur $h$. Le tracé est entièrement déterminé par les trois points de passage de chaque rayon :

| Rayon issu de $B$ | Dans le plan objet $z=-f'_L$ | Dans le plan de la lentille $z=0$ | Dans le plan $z=f'_L$ |
|---|---|---|---|
| Par le centre, sans déviation | $B$, hauteur $h$ | $C$, hauteur $0$ | hauteur $-h$ |
| Parallèle à l’axe avant la lentille | $B$, hauteur $h$ | hauteur $h$ | $F'$, hauteur $0$ |

Relier les points d’une même ligne, de gauche à droite, puis prolonger les segments émergents vers l’œil. Leurs pentes sont égales : ils appartiennent au faisceau parallèle issu de $B$ après réfraction. Le faisceau provenant de $A$ est parallèle à l’axe. L’angle entre les deux faisceaux a donc pour module $\alpha'\simeq h/f'_L$.

Sans lentille, le plus grand angle en vision nette est de l’ordre de $h/d_{\mathrm{pp}}$. Le rapport est

$$\boxed{\frac{\alpha'}{\alpha_{\mathrm{nu}}}\simeq \frac{d_{\mathrm{pp}}}{f'_L}}$$

L’intérêt de la lentille est de présenter à l’œil un objet très proche **sous un grand angle et avec une image nette**. Si l’objet est un peu en deçà du foyer, l’image est virtuelle à distance finie. Q6 étudie un autre réglage, celui d’une image réelle agrandie.

### Q5
> [!INDICATION]
> Joindre $C$ aux deux points de réfraction. Utiliser la géométrie d’un triangle à deux côtés égaux avant d’appliquer la loi des sinus de Snell-Descartes.

> [!INDICATION]
> Repérer séparément la pente du rayon intérieur, celle de la normale de sortie et celle du rayon émergent. Elles ne sont pas mesurées par le même angle.

#### Solution

Considérons un rayon incident au-dessus de l’axe, à la hauteur $x$. La normale orientée vers le centre en $I$ descend sous l’angle $i_1$ par rapport à l’axe. Comme $CI=R$, on a $\sin i_1=x/R$. La réfraction air-silice donne $\sin i_1=n\sin r_1$.

Au point $J$, la normale est portée par $CJ$. Dans le triangle isocèle $CIJ$, les angles à la base donnent $r_2=r_1$. La réfraction silice-air impose alors $\sin i_2=n\sin r_2=\sin i_1$, donc **$i_2=i_1$**. Au premier ordre :

$$
\begin{aligned}
i_1&\simeq x/R,\\
r_1&\simeq i_1/n.
\end{aligned}
$$

À l’intérieur, la direction du rayon est inclinée de $-(i_1-r_1)$ relativement à l’axe. Pour obtenir la direction de $CJ$, on ajoute $r_2$ à cet angle orienté. Ainsi l’angle $r=\widehat{F'CJ}$ vaut

$$
\begin{aligned}
r&=2r_1-i_1\\
 &\simeq (2/n-1)i_1\\
 &\simeq \frac{(2-n)x}{nR}.
\end{aligned}
$$

La déviation totale vers l’axe est $\delta=i_2-r$. En utilisant le résultat précédent :

$$
\begin{aligned}
\delta&=2(i_1-r_1)\\
      &\simeq \frac{2(n-1)x}{nR}.
\end{aligned}
$$

D’après le point d’intersection des supports des rayons donné dans l’énoncé, le triangle formé avec le foyer vérifie $x=f'_L\tan\delta$. Au premier ordre en $x/R$ :

$$\boxed{f'_L\simeq\frac{nR}{2(n-1)}=0{,}90\,\mathrm{mm}}$$

> [!METHODE]
> Contrôle de limite : si $n$ tend vers $1$, la sphère devient indiscernable de l’air. La déviation doit tendre vers zéro et la focale vers l’infini. Pour la suite de l’épreuve, remplacer la valeur calculée par la focale imposée de $1{,}0\,\mathrm{mm}$.

### Q6
> [!INDICATION]
> Pour un objet réel et une image réelle, introduire deux distances positives. La distance imposée par la norme est-elle leur somme ou leur différence ?

> [!INDICATION]
> Deux positions de lentille peuvent donner la même distance objet-image. Utiliser le grandissement pour choisir entre elles.

#### Solution

Notons $p$ la distance de l’objet à la lentille et $p'$ la distance de la lentille à l’image. On a $\overline{CA}=-p$ et $\overline{CA'}=p'$. La relation de conjugaison devient $1/p+1/p'=1/f'_L$. La condition géométrique est $p+p'=\ell$, donc le produit $pp'$ vaut $\ell f'_L$.

En remplaçant $p'$ par $\ell-p$, on trouve un trinôme en $p$ :

$$p^2-\ell p+\ell f'_L=0.$$

Les deux racines existent pour $\ell\geq 4f'_L$ ; les échanger revient à permuter les distances objet et image. Le rayon central donne $\gamma=-p'/p$. L’image est agrandie si $p'>p$, donc si $p$ est la petite racine. La grandeur **algébrique** demandée est

$$\boxed{\overline{CA}=-\frac{\ell}{2}\left(1-\sqrt{1-\frac{4f'_L}{\ell}}\right)}.$$

Le signe moins devant la parenthèse situe bien l’objet à gauche de $C$. Pour $\ell\gg4f'_L$, la petite racine est voisine de $f'_L$, du côté $p>f'_L$, tandis que $p'\simeq\ell$. Le grandissement vaut, au premier ordre dominant,

$$\boxed{\gamma\simeq -\ell/f'_L}.$$

Avec les données, son module est de l’ordre de $195$. Ce résultat est un **grandissement transversal**, avec un signe négatif décrivant le renversement, et non le grossissement angulaire défini en Q4.

### Q7
> [!INDICATION]
> Décomposer la transmittance en exponentielles dans le plan $z=0$. Quelles composantes du vecteur d’onde sont ainsi directement déterminées ?

> [!INDICATION]
> Après la mire, chaque onde se propage dans le même milieu à la même fréquence. S’en servir pour trouver la composante longitudinale, puis utiliser le rôle du plan focal image.

#### Solution

Un collimateur, constitué d’une lentille convergente avec une source ponctuelle monochromatique à son foyer objet, fournit une onde plane dans l’approximation de l’exercice. On peut par exemple éclairer un petit trou axial avec une source laser.

Avec $\kappa=2\pi/a$, la transmittance en amplitude se décompose en

$$t_1(x)=\frac12+\frac14e^{-i\kappa x}+\frac14e^{i\kappa x}.$$

À $z=0$, la multiplication par $A_0e^{i\omega t}$ fixe les amplitudes. La convention choisie est $e^{i(\omega t-k_xx-k_zz)}$ : le terme $e^{-i\kappa x}$ correspond donc à $k_x=+\kappa$. Toutes les ondes ont la norme $k_0=2\pi/\lambda$. On prend la racine positive pour $k_z$, puisque la lumière se propage vers la lentille. On obtient explicitement

$$
\begin{aligned}
s_t(x,z,t)={}&\frac{A_0}{2}e^{i(\omega t-k_0z)}\\
 &+\frac{A_0}{4}e^{i(\omega t-\kappa x-k_sz)}\\
 &+\frac{A_0}{4}e^{i(\omega t+\kappa x-k_sz)},\\
k_s={}&\sqrt{(2\pi/\lambda)^2-(2\pi/a)^2}.
\end{aligned}
$$

Les trois vecteurs d’onde ont donc pour composantes $(k_x,k_z)$ respectivement $(0,k_0)$, $(+\kappa,k_s)$ et $(-\kappa,k_s)$. Les deux directions obliques font des angles de signes opposés avec l’axe, de même module $\theta$ fixé par $\sin\theta=\lambda/a$.

Un faisceau parallèle dans une direction donnée converge vers un point déterminé du plan focal image. Si l’ouverture transmet les trois ordres, **on obtient trois images réelles de la source**, élargies en taches par la pupille finie : une centrale et deux en $x'=\pm f'_L\tan\theta$, soit $\pm f'_L\lambda/a$ dans l’approximation de Gauss. Pour des taches bien séparées et sans pertes différentielles, la tache centrale est quatre fois plus intense que chaque latérale.

> [!PIEGE]
> Les trois taches ne constituent pas l’image de la mire. Dans le **plan focal**, on sépare ses composantes angulaires ; c’est dans le **plan image** qu’elles se recombinent pour restituer une modulation.

### Q8
> [!INDICATION]
> Imaginer que seul l’ordre axial traverse la lentille. Quelle information sur le pas de la mire resterait-il dans cette onde ?

#### Solution

On a directement $\tan U=0{,}60/1{,}0=0{,}60$. L’ordre axial seul n’a aucune variation en $x$ : il ne peut pas former une image modulée. Il faut qu’un ordre oblique interfère avec lui. Sous l’éclairage axial, les deux ordres latéraux sont admis ou rejetés ensemble par symétrie. La condition est $\theta\le U$.

Comme $\sin\theta=\lambda/a$, la limite de transmission de la modulation est

$$\boxed{a_2=\frac{\lambda}{\sin U}}.$$

Il ne faut pas confondre le sinus de cet angle avec sa tangente. La géométrie du cône donne $\sin U=R/\sqrt{R^2+f_L'^2}$, ici environ $0{,}51$. Par conséquent :

$$
\begin{aligned}
a_2&=\lambda\sqrt{1+(f'_L/R)^2}\\
   &\simeq 0{,}97\,\mu\mathrm m.
\end{aligned}
$$

Le rapport $a_1/a_2$ est d’environ **75** pour le repère de vision à $25\,\mathrm{cm}$. La lentille permet donc d’accéder à un détail de l’ordre du micromètre. Multiplier encore la taille d’une image après la perte des ordres latéraux n’en ferait pas réapparaître le motif.

> [!METHODE]
> Identifier d’abord la nature du test de résolution : en Q2, on séparait les taches de deux sources **incohérentes** ; ici, on transmet les composantes d’une mire éclairée **de façon cohérente**. Les deux raisonnements n’appellent pas le même coefficient numérique.

## Partie III — Microscope à contraste de phase

Le détecteur mesure une intensité et ne lit pas directement la phase du champ. Le montage de Zernike utilise une propriété du plan focal image : le champ direct y est concentré, alors que la perturbation créée par un objet localisé y est étalée. On peut donc agir différemment sur les deux champs.

### Q9
> [!INDICATION]
> Suivre deux portions initialement coplanaires du front d’onde : l’une traverse l’échantillon, l’autre la même épaisseur d’air. Comparer leurs temps de parcours.

#### Solution

Une portion du front franchit l’épaisseur $e$ en $n_0e/c$ dans l’échantillon, contre $e/c$ dans l’air. Pour $n_0>1$, la portion centrale sort donc en retard. Une fois les deux portions revenues dans l’air, ce retard correspond à la distance $(n_0-1)e$ dans le sens de propagation.

En coupe dans le plan $(x,z)$, on peut tracer la surface d’égale phase après la sortie à l’aide de ce tableau :

| Intervalle transverse | Position longitudinale du front à l’instant choisi |
|---|---|
| $x<-b$ | $z_{\mathrm{ext}}$ |
| $-b<x<b$ | $z_{\mathrm{ext}}-(n_0-1)e$ |
| $x>b$ | $z_{\mathrm{ext}}$ |

Le front présente donc **un retrait central**, et non une avance, pour l’indice supérieur à l’unité. Les trois portions planes constituent une construction géométrique : elle ne décrit pas la zone diffractée au voisinage des deux bords.

### Q10
> [!INDICATION]
> Évaluer séparément les deux chemins optiques jusqu’au même plan de sortie. Puis choisir comme référence le champ qui n’a rencontré que l’air.

#### Solution

$\lambda$ est la longueur d’onde de référence dans le milieu d’indice unitaire. Le nombre d’onde dans la lame est $n_0$ fois plus grand. Avec la propagation écrite sous la forme $e^{i(\omega t-\varphi)}$ :

$$
\begin{aligned}
\varphi_1&=2\pi n_0e/\lambda &&\text{dans la zone de l’objet},\\
\varphi_2&=2\pi e/\lambda &&\text{hors de cette zone}.
\end{aligned}
$$

Le champ extérieur contient lui aussi une phase de propagation. Pour écrire une transmittance extérieure égale à $1$, on retire le facteur commun $e^{-i\varphi_2}$, sans aucun effet sur les intensités. Le facteur intérieur est alors $e^{-i\varphi_0}$, avec

$$\boxed{\varphi_0=\varphi_1-\varphi_2=\frac{2\pi(n_0-1)e}{\lambda}}.$$

> [!PIEGE]
> La présence de $n_0-1$, et non du seul $n_0$, traduit une mesure **relative** : lorsqu’on remplace l’échantillon par de l’air, la perturbation doit disparaître.

### Q11
> [!INDICATION]
> Quelle quantité sans dimension doit être petite pour que le premier développement limité de l’exponentielle suffise ?

#### Solution

L’objet est transparent : son rôle est de modifier la phase, sans atténuation dans le modèle. Cela ne dit pas encore que la modification de phase est petite. Pour écrire $t_2\simeq 1-i\varphi_0$ dans la zone $|x|<b$, il faut $|\varphi_0|\ll1$ radian, soit

$$\boxed{|n_0-1|e\ll\frac{\lambda}{2\pi}}.$$

Il s’agit d’une condition sur la **différence de chemin optique**. L’épaisseur n’a pas besoin d’être elle-même très inférieure à $\lambda$ si le contraste d’indice est suffisamment petit.

### Q12
> [!INDICATION]
> Paramétrer par un même angle la direction du vecteur d’onde et le point de convergence dans le plan focal.

#### Solution

Considérons une onde plane faisant l’angle orienté $\theta$ avec l’axe. Sa composante transverse de vecteur d’onde vaut $(2\pi/\lambda)\sin\theta$. La fréquence spatiale, en cycles par mètre, est donc $u=\sin\theta/\lambda$. Dans le plan focal, le foyer secondaire correspondant est à $x'=f'_L\tan\theta$.

Pour les petits angles, $\tan\theta$ et $\sin\theta$ sont tous deux équivalents à $\theta$, ce qui donne

$$\boxed{u\simeq\frac{x'}{\lambda f'_L}}.$$

La fréquence nulle arrive en $F'$. Plus la structure à transmettre est fine, plus les composantes qui la décrivent sont éloignées de $F'$.

### Q13
> [!INDICATION]
> Séparer la transmittance en un fond uniforme et une perturbation limitée à l’échantillon. Utiliser sur chacun la correspondance objet-image fournie par le tableau.

> [!INDICATION]
> Examiner la phase relative des deux contributions au champ. Pour l’intensité, distinguer le carré du modèle tronqué d’un développement limité cohérent en ordre.

#### Solution

Le fond uniforme donne un champ commun $\alpha$ dans l’image. La perturbation $-i\varphi_0$ n’existe que dans la zone objet $|x|<b$ ; elle se retrouve dans la zone image $|X|<|\gamma|b$. L’inversion éventuelle de l’image est sans effet sur cette zone symétrique. Par linéarité, les champs s’additionnent :

| Zone image | Amplitude $S_1$ | Intensité calculée avec cette amplitude |
|---|---|---|
| $\vert X\vert >\vert \gamma\vert b$ | $\alpha$ | $\vert \alpha\vert ^2$ |
| $\vert X\vert <\vert \gamma\vert b$ | $\alpha[1-i\,2\pi(n_0-1)e/\lambda]$ | $\vert \alpha\vert ^2[1+(2\pi(n_0-1)e/\lambda)^2]$ |

Il n’y a pas de terme d’intensité linéaire en $\varphi_0$ : la perturbation et le fond sont en quadrature. Si l’on calcule le contraste demandé avec ces deux carrés de modules, on trouve

$$\boxed{C_1=\frac{\varphi_0^2}{2+\varphi_0^2}\simeq\frac{\varphi_0^2}{2}}.$$

**Portée du résultat.** L’amplitude de Q11 n’est correcte qu’au premier ordre. La conclusion physique rigoureuse à cet ordre est l’absence de contraste. Si l’on restitue la transmittance exacte $e^{-i\varphi_0}$, son module vaut $1$ ; le contraste d’une image idéale sans filtrage est alors nul à tous les ordres. Dans le développement de l’exponentielle, c’est le terme réel $-\varphi_0^2/2$ omis dans le champ qui annule la variation apparente d’intensité en $\varphi_0^2$.

### Q14
> [!INDICATION]
> Le spectre du fond uniforme est un Dirac ; celui d’une perturbation d’extension finie ne l’est pas. Quel champ est modifié par un très petit disque centré sur l’axe ?

> [!INDICATION]
> Appliquer le facteur de phase à ce champ seul, **avant** d’effectuer la somme dans le plan image.

#### Solution

Avec la convention d’un ajout de $+\pi/2$ à l’argument complexe, le disque multiplie l’ordre direct par $e^{i\pi/2}=i$. Il couvre le pic direct mais une fraction négligeable du spectre étalé de la perturbation. Le fond devient $i\alpha$, tandis que la perturbation reste $-i\alpha\varphi_0$ dans l’image de l’objet.

| Zone | Champ résultant | Intensité |
|---|---|---|
| $\vert X\vert >\vert \gamma\vert b$ | $i\alpha$ | $\vert \alpha\vert ^2$ |
| $\vert X\vert <\vert \gamma\vert b$ | $i\alpha(1-\varphi_0)$ | $\vert \alpha\vert ^2(1-\varphi_0)^2$ |

La différence absolue des intensités est $|\alpha|^2|2\varphi_0-\varphi_0^2|$. En divisant par leur somme :

$$\boxed{C_2=\frac{|2\varphi_0-\varphi_0^2|}{2-2\varphi_0+\varphi_0^2}\simeq|\varphi_0|}.$$

Le terme utile en intensité provient cette fois de l’interférence du fond et de la perturbation, qui, pour $\varphi_0>0$, sont en opposition de phase. Une faible différence de chemin optique donne donc **une différence d’intensité dès le premier ordre**. Le fond n’est pas éteint par un disque purement déphasant.

> [!METHODE]
> Préciser la convention par un multiplicateur complexe. Si le disque est décrit par un **retard** supplémentaire de $\pi/2$ dans l’écriture $\omega t-\varphi$, son facteur est $-i$ ; les amplitudes extérieure et intérieure sont alors $-i\alpha$ et $-i\alpha(1+\varphi_0)$. Les clairs et les sombres s’inversent, mais le contraste au premier ordre est inchangé.

### Q15
> [!INDICATION]
> Introduire la transmission du disque **en amplitude**. Calculer les deux intensités avant de décider laquelle est maximale.

#### Solution

Posons $t=|t_3(0)|$, avec $0<t<1$. Le champ de référence transmis est $it\alpha$ dans la convention de Q14. À l’extérieur de l’image de l’objet, il est seul ; à l’intérieur, on lui ajoute $-i\alpha\varphi_0$. Ainsi

$$
\begin{aligned}
I_{\mathrm{ext}}&=|\alpha|^2t^2,\\
I_{\mathrm{int}}&=|\alpha|^2(t-\varphi_0)^2.
\end{aligned}
$$

En utilisant la valeur absolue de la différence, on ne suppose pas a priori que l’image intérieure est la plus sombre :

$$\boxed{C_3=\frac{|2t\varphi_0-\varphi_0^2|}{2t^2-2t\varphi_0+\varphi_0^2}}.$$

On retrouve le contraste de Q14 avec $\varphi_0/t$ à la place de $\varphi_0$. Tant que $|\varphi_0|\ll t$, on obtient $C_3\simeq|\varphi_0|/t$. Une atténuation modérée du fond rend donc la perturbation plus visible **relativement** au fond. Elle ne crée pas de photons supplémentaires.

> [!PIEGE]
> La formule approchée ne signifie pas que le contraste peut dépasser $1$ en rendant le disque très absorbant. Si les amplitudes deviennent comparables, il faut utiliser le quotient non développé. Par exemple, pour $t=\varphi_0>0$, le modèle de champ linéarisé prédit une extinction dans l’image de l’objet.

## Partie IV — Microscopie non linéaire

### IV.A — Réponse non linéaire de l’échantillon

Le calcul consiste à résoudre **deux problèmes linéaires successifs**. Le champ incident force le premier ; le carré de la solution du premier force le second. Notons $\Gamma$ le coefficient de frottement par unité de masse et $\beta$ celui de l’accélération de rappel quadratique, afin d’expliciter les symboles mal restitués dans l’extraction.

### Q16
> [!INDICATION]
> Projeter les forces sur l’axe du mouvement. Chercher d’abord la réponse au terme en $e^{i\omega t}$ ; la réalité du déplacement permet de reconstruire l’autre terme.

#### Solution

La charge subit la force électrique $qE(t)$, le rappel $-m\omega_p^2x$ et le frottement $-m\Gamma\dot x$. L’équation de Newton dans le référentiel galiléen de l’échantillon, divisée par $m$, s’écrit

$$\ddot x+\Gamma\dot x+\omega_p^2x=\frac{q}{m}E(t).$$

La dérivation d’une composante de pulsation $\Omega$ représentée par $e^{i\Omega t}$ équivaut à la multiplication par $i\Omega$. Introduisons le facteur de réponse

$$\boxed{D(\Omega)=\omega_p^2-\Omega^2+i\Gamma\Omega}.$$

Pour le terme du champ en $e^{i\omega t}$, l’identification donne $D(\omega)X_1=qE_0/m$. Le second terme est le conjugué du premier, car les coefficients de l’équation sont réels et $E_0$ est ici réel. Le régime permanent est donc

$$\boxed{x_1(t)=\frac{qE_0}{mD(\omega)}e^{i\omega t}+\frac{qE_0}{mD^*(\omega)}e^{-i\omega t}}.$$

La solution libre amortie n’a pas à être ajoutée dans le régime établi.

> [!PIEGE]
> Le signe de la partie imaginaire de $D$ dépend de la convention temporelle. Avec $e^{+i\omega t}$, la dérivée première produit **$+i\omega$**, alors que la dérivée seconde produit $-\omega^2$.

### Q17
> [!INDICATION]
> Intégrer la composante de la force en conservant le signe qui relie force et potentiel. Comparer ensuite les configurations $x$ et $-x$.

#### Solution

Sur l’axe, $F_x=-m(\omega_p^2x+\beta x^2)$. La dérivée du potentiel est l’opposé de la composante de la force. Une intégration donne

$$\boxed{V(x)=V(0)+\frac12m\omega_p^2x^2+\frac13m\beta x^3}.$$

Si $O$ était un centre de symétrie, deux déplacements opposés à partir de $O$ donneraient la même énergie potentielle. La partie quadratique vérifie cette propriété ; la partie cubique change de signe. **Il faut donc $\beta=0$ dans une entité centrosymétrique** pour ce modèle de couplage. Le potentiel proposé avec $\beta\ne0$ décrit localement un environnement asymétrique.

### Q18
> [!INDICATION]
> Substituer la décomposition du mouvement dans l’équation non linéaire. Retrancher l’équation déjà satisfaite par $x_1$ avant de supprimer des termes.

#### Solution

Notons $L[x]=\ddot x+\Gamma\dot x+\omega_p^2x$. L’équation complète est $L[x]+\beta x^2=qE(t)/m$. Avec $x=x_1+x_2$, la linéarité de $L$ permet de supprimer $L[x_1]$ et le forçage électrique, identiques d’après Q16. On trouve

$$L[x_2]=-\beta(x_1^2+2x_1x_2+x_2^2).$$

$x_1$ est proportionnel à l’amplitude incidente. Le premier forçage non linéaire, $\beta x_1^2$, est d’ordre deux en cette amplitude et produit $x_2$ à cet ordre. Les produits $x_1x_2$ et $x_2^2$ seraient respectivement d’ordres trois et quatre. L’équation cherchée est donc, à l’ordre conservé,

$$\boxed{\ddot x_2+\Gamma\dot x_2+\omega_p^2x_2=-\beta x_1^2}.$$

> [!METHODE]
> Classer les amplitudes par ordre de perturbation évite de diviser par $x_1(t)$, une sinusoïde qui s’annule à certains instants.

### Q19
> [!INDICATION]
> Avant de résoudre l’équation, dresser la liste des pulsations présentes dans son second membre. Ne pas oublier le produit d’un terme par son conjugué.

#### Solution

Développons le carré du déplacement réel :

$$x_1^2=X_1^2e^{2i\omega t}+2X_1X_1^*+(X_1^*)^2e^{-2i\omega t}.$$

Le terme croisé est indépendant du temps. Les deux autres sont conjugués et oscillent à la seconde harmonique. Puisque $L$ est linéaire à coefficients constants, chacune de ces composantes force une réponse à sa propre pulsation. En régime établi, il n’y a pas d’oscillation libre à ajouter. Avec un déplacement réel, l’écriture est nécessairement

$$\boxed{x_2(t)=K+X_2(\omega)e^{2i\omega t}+X_2^*(\omega)e^{-2i\omega t}}.$$

Le terme constant est un décalage de la position moyenne. Il ne doit pas être confondu avec un terme transitoire.

### Q20
> [!INDICATION]
> Faire agir l’opérateur $L$ sur les trois termes de la solution proposée. À quelle pulsation faut-il évaluer sa réponse pour le terme constant ?

#### Solution

Identifions les coefficients dans $L[x_2]=-\beta x_1^2$ :

$$
\begin{aligned}
D(2\omega)X_2&=-\beta X_1^2,\\
D^*(2\omega)X_2^*&=-\beta(X_1^*)^2,\\
\omega_p^2 K&=-2\beta |X_1|^2.
\end{aligned}
$$

En effet, pour $K$, les deux dérivées sont nulles et seul le rappel statique agit. En reportant l’expression de Q16, on obtient

$$\boxed{X_2(\omega)=-\frac{\beta(qE_0)^2}{m^2D(\omega)^2D(2\omega)}}$$

$$\boxed{X_2^*(\omega)=-\frac{\beta(qE_0)^2}{m^2[D^*(\omega)]^2D^*(2\omega)}}$$

$$\boxed{K=-\frac{2\beta(qE_0)^2}{m^2\omega_p^2D(\omega)D^*(\omega)}}.$$

Les deux facteurs $D(\omega)$ dans la première expression proviennent du **carré du mouvement à la fréquence incidente**. Le facteur $D(2\omega)$ décrit la **réponse à la fréquence créée**. Conformément à l’énoncé, le terme constant ne sera plus pris en compte ; de toute façon, le filtrage le sépare de la seconde harmonique.

### Q21
> [!INDICATION]
> Faire un bilan énergétique en utilisant l’énergie d’un photon de pulsation donnée. Identifier la fréquence du photon effectivement détecté.

#### Solution

Le photon détecté à la pulsation $2\omega$ transporte l’énergie $\hbar(2\omega)$. Le processus élémentaire lui fournissant cette énergie met en jeu **deux photons du faisceau excitateur**, chacun d’énergie $\hbar\omega$. Le signal étudié est une seconde harmonique cohérente, et non la fluorescence d’un état peuplé après absorption.

Le calcul classique est cohérent avec cette interprétation : $E_{2\omega}$ est proportionnel à $X_2$, qui varie comme $E_0^2$. L’intensité émise varie donc comme $E_0^4$, ou encore comme **le carré de l’intensité d’excitation**. Cette dernière propriété est celle que l’on exploitera pour sélectionner une profondeur.

### IV.B — Laser pulsé Titane-Saphir

Il intervient maintenant deux durées, la période de répétition et la durée d’une impulsion, puis deux rayons de waist, avant et après l’objectif. Les distinguer dès leur introduction évite de confondre la structure du spectre avec celle d’une raie, ou la taille du faisceau incident avec la résolution du microscope.

### Q22
> [!INDICATION]
> Choisir la courbe spectrale utile pour le rayonnement du laser. Si l’axe est gradué en longueurs d’onde, convertir les deux extrémités de la bande séparément.

#### Solution

C’est la bande **d’émission** du Ti:saphir, et non la bande d’absorption du pompage, qui indique l’étendue des fréquences susceptibles de participer à une impulsion. Sur une figure lisible, on repérerait deux longueurs d’onde $\lambda_<$ et $\lambda_>$ qui délimitent cette bande, par exemple à mi-hauteur. La plus courte correspond à la plus grande fréquence. Ainsi

$$\Delta\nu=c\left(\frac1{\lambda_<}-\frac1{\lambda_>}\right).$$

Pour une impulsion exploitant toute cette largeur, la relation d’ordre de grandeur du sujet donne

$$\boxed{\tau_c\sim\frac{\lambda_<\lambda_>}{c(\lambda_>-\lambda_<)}}.$$

Le spectre d’émission du cristal indique une durée accessible, non la garantie que toute impulsion du laser a cette durée : il faut effectivement utiliser des fréquences sur toute la bande. Les bornes ne sont pas lisibles dans l’extrait. Le texte ultérieur donne $\tau_c=10\,\mathrm{fs}$ en pratique ; **l’ordre de grandeur est $10^{-14}\,\mathrm s$**, cohérent avec une largeur de l’ordre de $10^{14}\,\mathrm{Hz}$. Cette dernière vérification ne remplace pas une lecture des bornes.

> [!PIEGE]
> On ne convertit pas une largeur par $\Delta\nu=c/\Delta\lambda$. On soustrait deux fréquences, ou, pour une bande relativement étroite, on utilise $|\mathrm d\nu/\mathrm d\lambda|$ près du centre de la bande.

### Q23
> [!INDICATION]
> Distinguer trois informations : la position du spectre optique, la répétition de la même impulsion et l’étendue spectrale nécessaire à une impulsion courte.

> [!INDICATION]
> Convertir en pulsations seulement après avoir identifié les fréquences en hertz.

#### Solution

La longueur d’onde centrale $\lambda_0$ s’estime au centre de la bande d’émission de la figure 6. À défaut de lecture des abscisses, écrivons $s=\lambda_0/(0{,}80\,\mu\mathrm m)$ : on utilise ainsi une échelle usuelle du Ti:saphir sans imposer la valeur de la figure. La fréquence optique centrale est $c/\lambda_0$, donc

$$\boxed{\omega_0\simeq (2{,}36\times10^{15}\,\mathrm{rad\,s^{-1}})/s}.$$

La répétition à l’identique à la période $T$ impose un peigne de fréquences de pas $1/T$, soit $80\,\mathrm{MHz}$. Ce pas est un écart entre deux dents consécutives, non une largeur de l’enveloppe :

$$\boxed{\delta\omega=\frac{2\pi}{T}\simeq 5{,}03\times10^8\,\mathrm{rad\,s^{-1}}}.$$

La largeur de l’enveloppe est celle associée à une impulsion isolée. Avec la relation durée-largeur fournie et la durée pratique $1{,}00\times10^{-14}\,\mathrm s$ :

$$\boxed{\Delta\omega\sim\frac{2\pi}{\tau_c}\sim 6\times10^{14}\,\mathrm{rad\,s^{-1}}}.$$

Un coefficient de forme interviendrait pour une relation exacte entre deux largeurs à mi-hauteur. Ici, $\tau_c\ll T$ explique qu’un très grand nombre de raies tiennent dans l’enveloppe.

### Q24
> [!INDICATION]
> Écrire l’énergie transportée pendant une période complète dans les deux modes de fonctionnement. Dans quel cas la puissance est-elle concentrée sur une fraction seulement de cette période ?

#### Solution

Le flux d’énergie d’une onde plane est, en moyenne sur l’oscillation optique, proportionnel au carré de l’amplitude électrique. Par exemple, dans l’air, une amplitude crête $E$ correspond à l’intensité $\varepsilon_0cE^2/2$ pour une sinusoïde. Les carrés comparent donc directement les intensités ; par Q20, ils comparent aussi les sources du champ de seconde harmonique.

Soit $S=\pi W_0^2$ la section commune. Approchons l’enveloppe d’une impulsion par un créneau de champ crête $E_0$ durant $\tau_c$, nul le reste du temps. L’énergie traversant $S$ durant $T$ vaut approximativement $(\varepsilon_0c/2)SE_0^2\tau_c$. En continu, elle vaut $(\varepsilon_0c/2)SE_{00}^2T$. Ces deux énergies sont égales car chacune vaut $PT$. D’où

$$\boxed{\frac{E_0^2}{E_{00}^2}\simeq\frac{T}{\tau_c}=1{,}25\times10^6}.$$

Le facteur géométrique et la puissance moyenne se sont simplifiés. Le champ de crête lui-même est environ mille fois plus grand, et non un million de fois. Avec $P=1\,\mathrm W$, la puissance de crête est de l’ordre du mégawatt dans ce modèle.

> [!METHODE]
> C’est la non-linéarité qui rend ce gain de crête utile même pour une détection moyennée dans le temps. Pour une réponse en $I^2$, on doit moyenner **le carré de l’intensité instantanée**, non prendre le carré de son intensité moyenne.

### Q25
> [!INDICATION]
> La longueur de Rayleigh mesure l’échelle d’évolution longitudinale du faisceau. La comparer à la focale de l’objectif plutôt qu’à la durée des impulsions.

#### Solution

Le waist incident est $W_0=5{,}0\times10^{-4}\,\mathrm m$. Avec $\lambda_0=(0{,}80\,\mu\mathrm m)s$, la formule donnée conduit à

$$
\begin{aligned}
z_R&=\frac{\pi W_0^2}{\lambda_0}\\
   &\simeq\frac{0{,}98\,\mathrm m}{s}.
\end{aligned}
$$

Cette échelle est environ mille fois plus grande que $f'_L$ pour une longueur d’onde voisine de la référence. Dans la zone de waist du faisceau incident, $W(z)$ est alors pratiquement constant sur une distance millimétrique. L’objectif reçoit un faisceau de très faible divergence qui se comporte, pour la focalisation, comme un faisceau parallèle à l’axe. **Son nouveau waist se trouve pratiquement au foyer image $F'$.**

> [!PIEGE]
> Il s’agit du faisceau **avant** la lentille. Réutiliser cette longueur de Rayleigh métrique **après** focalisation prédirait à tort une profondeur de détection macroscopique.

### Q26
> [!INDICATION]
> Appliquer la loi $W(z)$ au faisceau qui a son waist en $F'$. Loin de ce petit waist, quelle pente a le bord caractéristique du faisceau ?

> [!INDICATION]
> Évaluer cette même pente par la largeur du faisceau sur la lentille et la distance de la lentille au foyer.

#### Solution

Notons $W'_0$ le rayon minimal après la lentille et $z'_R=\pi W_0'^2/\lambda_0$ la nouvelle longueur de Rayleigh. En mesurant $z'$ depuis le foyer, la loi gaussienne donne, pour $|z'|\gg z'_R$,

$$W(z')\simeq |z'|\frac{W'_0}{z'_R}.$$

Dans le plan de l’objectif, la distance au foyer vaut approximativement $f'_L$ et le rayon éclairé vaut $W_0$. Dans le modèle paraxial de focalisation, la pente de l’enveloppe vérifie donc

$$\frac{W_0}{f'_L}\simeq \frac{W'_0}{z'_R}.$$

Remplaçons $z'_R$ par son expression et isolons le rayon, non le diamètre :

$$\boxed{W'_0\simeq\frac{\lambda_0 f'_L}{\pi W_0}\simeq 0{,}51\,s\,\mu\mathrm m}.$$

Le résultat est cohérent : la longueur de Rayleigh correspondante est de l’ordre du micromètre, bien plus petite que la distance millimétrique à la lentille, ce qui justifie l’asymptote utilisée. **La résolution latérale définie par l’énoncé est $2W'_0\simeq 1{,}0\,s\,\mu\mathrm m$.**

### Q27
> [!INDICATION]
> Se placer sur l’axe pour simplifier le profil gaussien. Compter combien de fois intervient une élévation au carré entre le champ incident et l’intensité mesurée.

> [!INDICATION]
> Le seuil est imposé de chaque côté du foyer. Distinguer la distance du foyer au seuil et la profondeur totale.

#### Solution

Sur l’axe $x=0$, l’exponentielle transverse vaut $1$. L’amplitude fondamentale est proportionnelle à $W'_0/W(z')$, de sorte que son rapport à l’amplitude au foyer vaut $[1+(z'/z'_R)^2]^{-1/2}$.

Le **champ** de seconde harmonique est proportionnel au carré de l’amplitude fondamentale. L’**intensité** détectée est proportionnelle au carré de ce nouveau champ. On doit donc élever le rapport précédent à la puissance quatre :

$$\frac{I_{2\omega_0}(z')}{I_{2\omega_0}(0)}=\left[1+\left(\frac{z'}{z'_R}\right)^2\right]^{-2}.$$

À la cote $z'=\Delta z'/2$, la condition de détection s’écrit

$$1+\left(\frac{\Delta z'}{2z'_R}\right)^2=\sqrt{10}.$$

La solution positive pour la profondeur totale est

$$\boxed{\Delta z'=2\,\frac{\pi W_0'^2}{\lambda_0}\sqrt{\sqrt{10}-1}}.$$

Numériquement, $z'_R\simeq 1{,}0\,s\,\mu\mathrm m$ et le multiplicateur $2\sqrt{\sqrt{10}-1}$ vaut environ $2{,}94$. Ainsi **$\Delta z'\simeq 3{,}0\,s\,\mu\mathrm m$**. Au seuil choisi, le volume détecté est plus allongé suivant l’axe que dans le plan transverse.

### Q28
> [!INDICATION]
> Une mesure du détecteur n’est pas encore une image. Chercher quelle position lui associer, quel rayonnement éliminer et quel mouvement ajouter pour passer de deux à trois dimensions.

#### Solution

Le foyer définit un petit volume d’excitation. Le collagène peut y engendrer de la seconde harmonique grâce à sa réponse non linéaire, sans qu’on lui fixe de colorant. Hors du foyer, l’onde incidente existe encore mais son intensité diminue ; le signal utile décroît plus vite puisqu’il varie comme le carré de cette intensité. C’est ce qui confère au montage sa **sélectivité en profondeur**.

La construction de l’image se décompose en trois opérations :

1. **Détecter sélectivement.** L’objectif recueille la fraction de seconde harmonique émise ou renvoyée vers lui. Une séparation spectrale rejette le fondamental et transmet vers le photodétecteur le signal à $2\omega_0$, de longueur d’onde $\lambda_0/2$ dans l’air.
2. **Former une coupe.** À profondeur fixée, déplacer le foyer par rapport à l’échantillon dans les deux directions transverses. Pour chaque position connue, inscrire l’intensité mesurée dans le pixel correspondant.
3. **Former le volume.** Modifier la profondeur de focalisation, par déplacement relatif de l’objectif et de l’échantillon, puis recommencer. L’empilement des coupes attribue un signal à chaque élément de volume et restitue l’organisation des fibres.

Le contraste renseigne sur les régions qui génèrent et renvoient la seconde harmonique. **La localisation spatiale vient du foyer et du balayage, la discrimination spectrale vient du filtre, et le contraste intrinsèque vient du matériau.** Ces fonctions se déduisent du texte sans identifier les composants particuliers du document 4 absent.

## Bilan

- **Passer d’un angle à une longueur.** Identifier le plan pertinent : multiplier par $f'$ pour obtenir une distance sur la rétine, par la distance de vision pour obtenir une dimension dans l’objet.
- **Distinguer les plans d’un instrument.** Le plan focal trie les directions ou fréquences spatiales ; le plan image fait correspondre des points conjugués. C’est cette distinction qui explique aussi bien la coupure de la mire que le fonctionnement du disque de Zernike.
- **Additionner les champs avant de calculer l’intensité.** Une perturbation en quadrature avec le fond ne produit pas de terme d’interférence linéaire. Agir sur la phase du fond peut être plus efficace que chercher à augmenter la perturbation elle-même.
- **Respecter l’ordre d’un calcul approché.** En Q13, le carré d’une amplitude au premier ordre ne fournit pas en général l’intensité exacte au deuxième ordre. En Q18, le classement en puissances du champ indique sans ambiguïté les termes à conserver.
- **Suivre la chaîne de détection.** Une réponse du champ en $E^2$ conduit à une intensité en $E^4$. Avec des impulsions courtes, cette loi valorise la puissance de crête ; avec un faisceau focalisé, elle sélectionne un petit volume. Ce sont deux conséquences d’un même mécanisme.
