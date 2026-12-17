# X-ENS PC — Physique B 2011 · Corrigé guidé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | GPT-6.2 Sol | ultra · standard | non renseignée | — |

## Présentation du sujet

L’épreuve « Activité optique » comporte trente questions, à traiter en quatre heures sans calculatrice. Elle suit deux mécanismes de rotation d’une polarisation rectiligne. Dans l’effet Faraday, un champ magnétique extérieur modifie le mouvement des électrons. Dans l’activité naturelle, c’est la géométrie chirale des molécules qui produit la rotation. La distinction se retrouve lorsqu’un miroir renvoie la lumière dans le milieu.

- **Parties I et II.** Un montage polarimétrique introduit la mesure. La décomposition de Fresnel transforme ensuite un problème de polarisation en deux calculs de phase.
- **Partie III.** La dynamique de l’électron lié, puis l’équation d’onde de Maxwell, donnent les indices circulaires et la constante de Verdet.
- **Partie IV.** La projection de la dynamique sur une hélice donne les moments dipolaires. Leur moyenne sur les orientations et le champ rayonné relient la forme moléculaire au pouvoir rotatoire.
- **Partie V.** La réfraction sépare légèrement les deux modes circulaires. Dans une cavité, on additionne les champs transmis après des nombres différents d’allers-retours.

Les parties III et IV concentrent les calculs. L’expression de $n_g^2$ en QIII.1.5 et les champs rayonnés de IV.2 sont donnés dans l’énoncé et permettent de reprendre plus loin en cas de blocage. QI.1–QI.2, QIV.1.1–QIV.1.2 et QV.2.1 sont de bons points de reprise. Dans les applications numériques, convertir d’abord les unités et garder les approximations à la dernière étape.

## Partie I — Introduction

**Rappel de cours.** Un filtre spectral sélectionne une bande de fréquences. Un polariseur linéaire sélectionne une direction de vibration du champ électrique. Pour une lumière rectilignement polarisée, la loi de Malus donne l’intensité après un analyseur dont l’axe fait un angle $\gamma$ avec la polarisation incidente.

$$
I=I_{\mathrm{avant}}\cos^2\gamma
$$

L’intensité s’annule lorsque les deux directions sont perpendiculaires. Une mesure d’extinction compare donc des orientations et reste exploitable si l’échantillon atténue uniformément la lumière.

### QI.1

> [!INDICATION]
> Distinguer la sélection d’une fréquence de la sélection d’une direction du champ électrique.

#### Solution

Un **laser monomode longitudinal** ou une **raie isolée d’une lampe spectrale** fournit une lumière quasi monochromatique. On sélectionne la raie de la lampe avec un filtre interférentiel ou un monochromateur. Dans les deux cas, un **polariseur linéaire** placé en aval fixe la direction de polarisation.

### QI.2

> [!INDICATION]
> Chercher un repère angulaire reproductible avec un polariseur fixe et un analyseur mobile.

> [!INDICATION]
> Comparer deux mesures d’extinction avec la même cellule, d’abord dans un état de référence, puis avec le milieu actif.

#### Solution

On éclaire un polariseur fixe suivi d’une cellule, d’un analyseur orientable et d’un détecteur. On relève l’orientation de l’analyseur à l’extinction avec la cellule vide, ou remplie du solvant inactif pour une solution. On introduit le milieu actif, puis on tourne l’analyseur jusqu’à retrouver l’extinction. Celle-ci confirme que la polarisation émergente est rectiligne. **Le déplacement angulaire algébrique entre les deux positions d’extinction donne la rotation $\alpha$ modulo $\pi$**.

> [!METHODE]
> Garder fixes la source, le polariseur et la cellule entre les deux mesures. L’axe de l’analyseur est une droite, donc on identifie l’angle modulo un demi-tour. Pour suivre une rotation plus grande, relever l’orientation du minimum en faisant varier continûment l’épaisseur ou la concentration.

## Partie II — Théorie de FRESNEL : notion de biréfringence circulaire

**Rappel de cours.** La polarisation se lit sur le champ **réel** en fonction du temps, à un point fixé. Deux composantes transverses en phase ou en opposition de phase donnent une droite. Deux composantes de même amplitude en quadrature donnent un cercle. Avec la convention temporelle $e^{-i\omega t}$, le signe de la partie imaginaire seule ne suffit pas à nommer le sens de rotation sans préciser la direction de propagation.

Dans un milieu transparent, la propagation sur la distance $\ell$ multiplie l’amplitude complexe par un facteur de module un. Le déphasage d’un mode est le produit de son nombre d’onde par $\ell$.

### QII.1

> [!INDICATION]
> Écrire les deux composantes réelles à $z$ fixé et repérer leur déphasage.

> [!INDICATION]
> Pour décider du sens de rotation, partir d’un instant où le champ pointe suivant $\vec e_x$ et regarder le signe de sa composante selon $\vec e_y$ un instant plus tard.

#### Solution

- Si les amplitudes sont réelles, les deux composantes sont proportionnelles au même cosinus. La polarisation est **rectiligne**, dans la direction de $E_{0x}\vec e_x+E_{0y}\vec e_y$ pour un champ non nul.
- Si les amplitudes sont complexes, à $z$ fixé, on peut écrire $E_x=A_x\cos u$ et $E_y=A_y\cos(u+\delta)$. Ici $u$ est la phase de la première composante et $\delta$ le déphasage de la seconde. L’extrémité du champ décrit en général une **ellipse**. Le cas est rectiligne si une composante s’annule ou si le déphasage vaut zéro modulo $\pi$. Il est circulaire si les deux amplitudes non nulles sont égales et en quadrature.
- Pour l’amplitude $(E_0,iE_0,0)$, posons $\psi=kz-\omega t$. Le champ réel vaut $E_0(\cos\psi\,\vec e_x-\sin\psi\,\vec e_y)$. À position fixée, à partir de $\psi=0$, le champ tourne de $\vec e_x$ vers $\vec e_y$ lorsque le temps augmente. C’est la **circulaire gauche** dans la convention du sujet, vue dans le sens antihoraire par un observateur en aval qui regarde la source.
- Avec $(E_0,-iE_0,0)$, le signe de la composante suivant $\vec e_y$ s’inverse. Le champ tourne dans l’autre sens. C’est la **circulaire droite**.

Lorsque $A_x$ et $A_y$ sont tous deux non nuls, on peut éliminer le temps. On écrit $E_y/A_y$ comme la somme de $(E_x/A_x)\cos\delta$ et de $-\sin u\,\sin\delta$, puis on utilise $\sin^2u=1-\cos^2u$. Il vient

$$
\left(\frac{E_x}{A_x}\right)^2+\left(\frac{E_y}{A_y}\right)^2-2\frac{E_xE_y}{A_xA_y}\cos\delta=\sin^2\delta
$$

Si $\sin\delta$ est non nul, la forme quadratique est définie positive et décrit une ellipse. Quand $\cos\delta=0$, les axes de l’ellipse sont les axes du repère et le cercle correspond à des amplitudes égales.

> [!PIEGE]
> Commencer par fixer le sens de propagation et le point de vue de l’observateur. Le passage de l’amplitude complexe au champ réel dépend de la convention temporelle retenue.

### QII.2

> [!INDICATION]
> Former une combinaison des deux vecteurs circulaires pour annuler la composante suivant l’axe transverse à la polarisation d’entrée.

#### Solution

Les deux amplitudes complexes, avec le même facteur de propagation dans le milieu incident, s’ajoutent selon

$$
\boxed{
E_0\vec e_x=\frac{E_0}{2}(\vec e_x+i\vec e_y)+\frac{E_0}{2}(\vec e_x-i\vec e_y)
}
$$

Les termes à droite sont respectivement les composantes gauche et droite.

Dans la base circulaire non normalisée, les deux coefficients doivent avoir la même valeur afin d’annuler la composante suivant $\vec e_y$. Leur somme reconstitue l’amplitude $E_0$. La même construction avec des vecteurs circulaires normalisés à l’unité donnerait des coefficients $E_0/\sqrt2$.

### QII.3

> [!INDICATION]
> Dans chacune des deux ondes, remplacer l’indice par sa valeur moyenne corrigée de l’écart à la moyenne.

> [!INDICATION]
> Factoriser la phase commune, puis utiliser les formules d’Euler sur la somme et la différence des exponentielles restantes.

#### Solution

$$
\boxed{n_g=n_0-\delta n}
$$

$$
\boxed{n_d=n_0+\delta n}
$$

On pose $k_0=\omega/c$. Dans le modèle de Fresnel du sujet, on conserve les mêmes amplitudes pour les deux composantes et on tient compte de leur déphasage dans le milieu. Leur somme s’écrit

$$
\underline{\vec E}(z,t)=\frac{E_0}{2}e^{i(k_0n_0z-\omega t)}
\left[e^{-ik_0\delta n z}(\vec e_x+i\vec e_y)+e^{ik_0\delta n z}(\vec e_x-i\vec e_y)\right]
$$

$$
\underline{\vec E}(z,t)=E_0e^{i(k_0n_0z-\omega t)}
\left[\cos(k_0\delta n z)\vec e_x+\sin(k_0\delta n z)\vec e_y\right]
$$

Le vecteur entre crochets est réel. La polarisation demeure rectiligne et, à la sortie, son axe fait avec $Ox$ l’angle

$$
\boxed{\alpha\equiv\frac{\omega}{2c}(n_d-n_g)\ell\pmod{\pi}}
$$

> [!METHODE]
> Écrire la propagation comme le produit d’un facteur de phase commun et d’un vecteur réel. Le facteur commun règle la phase de l’oscillation. La direction du vecteur réel règle la polarisation et tourne d’un angle égal à la moitié de l’écart de phase entre les modes.

### QII.4

> [!INDICATION]
> Décrire d’abord l’action du miroir parfait sur les composantes tangentielles dans les axes fixes.

> [!INDICATION]
> Pour chaque mode à l’aller, identifier le mode correspondant au retour en tenant compte du sens de propagation. Additionner les longueurs parcourues pondérées par les indices successifs.

#### Solution

Le miroir à incidence normale multiplie les deux composantes tangentielles par le même facteur $-1$. Dans les axes fixes, chaque vecteur circulaire garde donc son sens de rotation temporelle. Le sens de propagation s’inverse, ce qui échange les appellations gauche et droite. En biréfringence naturelle, le mode gauche à l’aller accumule la phase $k_g\ell$ à l’aller et $k_d\ell$ au retour. L’autre mode accumule la même phase totale. Les deux composantes se recombinent suivant $Ox$. **La rotation est compensée, comme sur la figure 2.a.**

> [!PIEGE]
> Distinguer le sens de rotation temporelle d’un champ dans les axes fixes de son appellation circulaire, définie relativement à la propagation. Le miroir impose un même facteur aux deux modes. La comparaison des retards exige ensuite d’identifier le mode de retour.

## Partie III — Biréfringence circulaire induite ou effet FARADAY

**Rappel de cours.** La force de Lorentz exercée sur une charge $q$ vaut $q(\vec E+\vec v\wedge\vec B)$. Dans ce modèle, le champ magnétique constant agit par le terme en vitesse. Pour un mouvement harmonique, deux dérivations temporelles multiplient chaque composante par $-\omega^2$. On résout d’abord ce mouvement forcé, puis on utilise le courant qu’il produit dans l’équation de propagation.

Les deux échelles sont distinctes. On fige la phase spatiale pendant le calcul du déplacement électronique. Pour l’équation d’onde, on compare les champs en des points macroscopiques différents et la variation de phase avec $z$ redevient essentielle.

### QIII.1.1

> [!INDICATION]
> Calculer $\vec v\wedge\vec B_0$ en composantes avant d’introduire la charge de l’électron.

#### Solution

On pose $\psi=\varphi-\omega t$ et $\omega_c=eB_0/m$, algébrique. Le produit vectoriel qui intervient dans la force magnétique vaut

$$
\vec v\wedge\vec B_0=B_0\dot y\,\vec e_x-B_0\dot x\,\vec e_y
$$

Le principe fondamental de la dynamique appliqué à l’électron de charge $-e$ donne

$$
\boxed{\ddot x+\omega_1^2 x=-\frac{eE_0}{m}\cos\psi-\omega_c\dot y}
$$

$$
\boxed{\ddot y+\omega_1^2 y=\frac{eE_0}{m}\sin\psi+\omega_c\dot x}
$$

$$
\boxed{\ddot z+\omega_1^2 z=0}
$$

### QIII.1.2

> [!INDICATION]
> Dériver les fonctions proposées en gardant le signe de $\dot\psi$. Vérifier la compatibilité des deux équations transversales pour la même amplitude algébrique.

#### Solution

Pour le mouvement proposé, $\dot x=a\omega\sin\psi$ et $\dot y=a\omega\cos\psi$. Les accélérations vérifient $\ddot x=-\omega^2x$ et $\ddot y=-\omega^2y$. Les deux équations transversales se réduisent à

$$
(\omega_1^2+\omega_c\omega-\omega^2)a=-\frac{eE_0}{m}
$$

Le déplacement longitudinal forcé est nul. Hors résonance, l’amplitude algébrique vaut

$$
\boxed{a=-\frac{eE_0}{m(\omega_1^2-\omega^2)+eB_0\omega}}
$$

> [!PIEGE]
> La phase $\psi$ décroît au cours du temps. Écrire $\dot\psi=-\omega$ avant de dériver évite une erreur de signe dans le terme en $\omega_c\omega$. L’amplitude $a$ est algébrique. Son signe traduit la phase du déplacement par rapport au champ.

### QIII.1.3

> [!INDICATION]
> Exprimer le flux de charge à partir du nombre de porteurs par unité de volume et de leur vitesse.

#### Solution

Chaque électron de charge $-e$ porte la vitesse calculée à la question précédente. La densité volumique de courant est

$$
\boxed{\vec j(M,t)=-Nea\omega\left(\sin\psi\,\vec e_x+\cos\psi\,\vec e_y\right)}
$$

### QIII.1.4

> [!INDICATION]
> Prendre le rotationnel de Maxwell-Faraday et faire apparaître le rotationnel de $\vec B$.

> [!INDICATION]
> Examiner la divergence du champ électrique à partir de sa direction et de la variable spatiale dont il dépend.

#### Solution

À l’échelle de la propagation, le champ est transversal et ne dépend spatialement que de $z$. Sa divergence est donc nulle. On prend le rotationnel de Maxwell-Faraday et on substitue l’expression du rotationnel magnétique donnée par Maxwell-Ampère.

$$
\nabla\times(\nabla\times\vec E)=-\mu_0\frac{\partial\vec j}{\partial t}-\mu_0\varepsilon_0\frac{\partial^2\vec E}{\partial t^2}
$$

Le double rotationnel se réduit à $-\Delta\vec E$. Avec $\mu_0\varepsilon_0=1/c^2$, il vient

$$
\boxed{\Delta\vec E-\frac{1}{c^2}\frac{\partial^2\vec E}{\partial t^2}=\mu_0\frac{\partial\vec j}{\partial t}}
$$

> [!METHODE]
> Choisir l’échelle avant de dériver. Pour la dynamique d’un électron, le champ est uniforme sur la taille de son déplacement. Pour établir la dispersion, il varie le long du faisceau. En revanche, sa divergence est nulle à l’échelle de propagation du fait de sa transversalité.

### QIII.1.5

> [!INDICATION]
> Relier la dérivée temporelle du courant à l’accélération et comparer sa direction à celle du champ.

> [!INDICATION]
> Dans l’équation de propagation, rétablir la phase spatiale et appliquer le laplacien à l’onde plane. Remplacer ensuite $k_g$ par son expression.

#### Solution

À la position considérée, la dérivée temporelle du courant de QIII.1.3 est

$$
\frac{\partial\vec j}{\partial t}=\frac{Nea\omega^2}{E_0}\vec E
$$

On rétablit pour la propagation la phase spatiale $\varphi=k_gz$, figée seulement à l’échelle du mouvement électronique. Comme $\Delta\vec E=-k_g^2\vec E$, l’équation d’onde donne

$$
\frac{\omega^2}{c^2}-k_g^2=\mu_0\frac{Nea\omega^2}{E_0}
$$

Avec $k_g=n_g\omega/c$ et l’amplitude de QIII.1.2, on obtient

$$
\boxed{n_g^2=1+\frac{\omega_p^2}{\omega_1^2+\omega_c\omega-\omega^2}}
$$

$$
\boxed{\omega_p^2=\frac{Ne^2}{m\varepsilon_0}}
$$

$$
\boxed{\omega_c=\frac{eB_0}{m}}
$$

### QIII.1.6

> [!INDICATION]
> Comparer la composante suivant le second axe transverse dans les deux polarisations circulaires. Reprendre la projection de la force magnétique avec cette nouvelle excitation.

#### Solution

Pour la circulaire droite, le champ réel vaut $E_0(\cos\psi\,\vec e_x+\sin\psi\,\vec e_y)$, avec la phase du mode droit. On pose $x=a_d\cos\psi$ et $y=a_d\sin\psi$.

Cette fois $\dot y=-a_d\omega\cos\psi$. Les équations en $x$ et $y$ donnent toutes deux

$$
(\omega_1^2-\omega_c\omega-\omega^2)a_d=-\frac{eE_0}{m}
$$

Le courant reste $\vec j=-Ne\vec v$. L’accélération vaut $-\omega^2(a_d/E_0)\vec E$, donc $\partial_t\vec j=(Nea_d\omega^2/E_0)\vec E$. En reportant dans l’équation d’onde, on obtient, dans le domaine de propagation,

$$
\boxed{n_d=\sqrt{1+\frac{\omega_p^2}{\omega_1^2-\omega_c\omega-\omega^2}}}
$$

> [!METHODE]
> Inverser le champ magnétique doit échanger les deux indices. À champ nul, les deux dénominateurs se confondent et le modèle retrouve un milieu sans biréfringence circulaire induite.

### QIII.2.1

> [!INDICATION]
> Former la différence des carrés des indices, puis factoriser cette différence pour isoler l’écart qui règle la rotation.

> [!INDICATION]
> Appliquer les approximations aux facteurs du dénominateur avant de convertir les pulsations en longueurs d’onde.

#### Solution

Posons $D=\omega_1^2-\omega^2$. La différence des carrés obtenus en QIII.1.5 et QIII.1.6 vaut

$$
n_d^2-n_g^2=\frac{2\omega_p^2\omega_c\omega}{D^2-\omega_c^2\omega^2}
$$

On divise par $n_d+n_g$. Les corrections aux carrés des indices sont petites, donc $n_d+n_g\simeq2$. Dans les conditions $\omega\ll\omega_1$ et $|\omega_c|\ll\omega_1$, le dénominateur de la différence des carrés est équivalent à $\omega_1^4$. Il vient

$$
n_d-n_g\simeq\frac{\omega_p^2\omega_c\omega}{\omega_1^4}
$$

En utilisant QII.3 et $\omega_c=eB_0/m$, on identifie, pour l’angle en radians,

$$
V_e\simeq\frac{e\omega_p^2\omega^2}{2mc\omega_1^4}
$$

La conversion en longueurs d’onde donne

$$
\boxed{V_e\simeq\frac{e\omega_p^2\lambda_1^4}{8\pi^2mc^3\lambda^2}}
$$

L’unité usuelle est $\mathrm{rad\,T^{-1}\,m^{-1}}$.

> [!METHODE]
> Une faible différence entre deux grandeurs proches se calcule proprement en les soustrayant avant d’arrondir. Ici, la différence de carrés fait apparaître le facteur $\omega_c$ à conserver pour la loi de Verdet. Dans cette limite de basse fréquence, une longueur d’onde doublée divise la constante de Verdet par quatre.

### QIII.2.2

> [!INDICATION]
> Suivre une composante circulaire dans les axes du laboratoire. Identifier ce qui change dans les équations du mouvement électronique lorsqu’on inverse la propagation et qu’on maintient le champ extérieur.

#### Solution

Le champ $\vec B_0$ garde sa direction après réflexion. Pour un même vecteur circulaire exprimé dans les axes fixes, la rotation temporelle du champ et le signe du terme magnétique dans l’équation électronique sont conservés. Le signe du vecteur d’onde n’intervient pas dans cette réponse locale. Chaque composante fixe accumule donc deux fois sa phase de propagation à l’aller, en plus de la phase de réflexion commune. **La rotation est doublée, comme sur la figure 2.b, conformément au modèle.**

> [!METHODE]
> Sous un champ statique maintenu, le terme $\vec v\wedge\vec B_0$ est lié au mouvement local de la charge. Au retour, le déplacement le long de $Oz$ et le vecteur d’onde changent tous deux de signe. Leur produit scalaire, qui donne la phase de propagation accumulée sur une traversée, garde la même valeur si l’indice est conservé.

### QIII.2.3

> [!INDICATION]
> Combiner la loi de Verdet avec le champ d’un solénoïde infini. Choisir une unité angulaire commune à l’angle et à la constante de Verdet.

#### Solution

Le champ d’un solénoïde infini vaut $B_0=\mu_0 n I$ en choisissant le sens de $I$. En valeur absolue,

$$
|I|=\frac{|\alpha|}{|V_e|\ell\mu_0 n}
$$

Avec l’angle et la constante de Verdet tous deux exprimés en degrés,

$$
|I|\simeq\frac{10}{10^2\times 0{,}30\times 4\pi\,10^{-7}\times 10^5}\ \mathrm A
$$

$$
\boxed{|I|\simeq 3\ \mathrm A}
$$

Il s’agit d’un ordre de grandeur, la constante de Verdet du liquide étant seulement estimée.

Un calcul mental peut partir du champ requis. La rotation visée vaut le tiers de la rotation sous $1\ \mathrm T$ pour cette épaisseur, donc $|B_0|\simeq 0{,}33\ \mathrm T$. Chaque ampère produit $\mu_0n\simeq0{,}13\ \mathrm T\mathrm A^{-1}$. Il faut ainsi un peu moins de trois ampères.

## Partie IV — Biréfringence circulaire naturelle : du microscopique au macroscopique

**Rappel de cours.** Une liaison sans frottement impose le mouvement selon la tangente. Projeter le principe fondamental de la dynamique sur cette direction élimine la réaction. Si $\theta$ varie, les vecteurs de la base cylindrique varient aussi. La dérivée de $\vec e_\theta$ ajoute une composante radiale à l’accélération, orthogonale à la tangente dans ce problème.

Pour plusieurs charges, les moments dipolaires s’ajoutent comme des vecteurs. La rotation de $\pi$ qui échange les brins conserve les composantes axiales et inverse les composantes transverses. L’étape suivante consiste à moyenner la réponse d’une molécule sur toutes les directions de son axe.

### QIV.1.1

> [!INDICATION]
> Relier la composante axiale de la force de rappel à la dérivée de l’énergie potentielle suivant la cote.

#### Solution

La composante du rappel selon $\vec e_Z$ est $-\mathrm d U/\mathrm d Z$. En fixant l’origine de l’énergie à $Z=0$,

$$
\boxed{U(Z)=\frac12 m\omega_1^2 Z^2}
$$

### QIV.1.2

> [!INDICATION]
> Appliquer la loi de Faraday à un disque de rayon $r$, orienté selon $\vec e_Z$.

> [!INDICATION]
> Utiliser la symétrie de révolution pour écrire la circulation du champ électrique le long du bord.

#### Solution

On oriente le disque de rayon $r$ par $\vec e_Z$. Sa frontière est parcourue dans le sens de $\vec e_\theta$. Le théorème de Faraday donne

$$
2\pi r E(r,t)=-\pi r^2\dot B(t)
$$

$$
\boxed{E(r,t)=\frac{rB_0\omega}{2}\sin(\omega t)}
$$

> [!PIEGE]
> Orienter ensemble le disque et son bord par la règle de la main droite. Quand le flux magnétique décroît, la circulation est positive dans le sens du bord ainsi orienté.

### QIV.1.3

> [!INDICATION]
> Exprimer le déplacement autorisé et la vitesse en dérivant $Z=P\theta$.

> [!INDICATION]
> Projeter l’accélération et les forces sur le vecteur tangent associé à une variation unitaire de la cote.

#### Solution

Sur l’hélice, $Z=P\theta$ et $\vec v=R\dot\theta\,\vec e_\theta+\dot Z\,\vec e_Z$. On pose $S=R^2+P^2$. La norme au carré de la vitesse donne

$$
\boxed{K=\frac{mS}{2P^2}\dot Z^2}
$$

On projette la dynamique sur le vecteur tangent $\vec\tau=\partial\overrightarrow{OM_1}/\partial Z$.

$$
\vec \tau=\frac{R}{P}\vec e_\theta+\vec e_Z
$$

La réaction de la liaison et la force magnétique sont orthogonales à $\vec\tau$, la seconde parce que la vitesse est portée par la tangente. La composante radiale de l’accélération disparaît dans la projection. Il reste

$$
\frac{mS}{P^2}\ddot Z+m\omega_1^2Z=-\frac{eR}{P}E(R,t)
$$

$$
\boxed{\omega_0^2=\frac{\omega_1^2P^2}{S}}
$$

$$
\boxed{\ddot Z+\omega_0^2Z=-\frac{eB_0PR^2}{2mS}\omega\sin(\omega t)}
$$

On peut vérifier le coefficient de $\ddot Z$ en dérivant la vitesse cylindrique. Dans l’accélération, la partie orthogonale au rayon vaut

$$
\vec a-(\vec a\cdot\vec e_r)\vec e_r=R\ddot\theta\,\vec e_\theta+\ddot Z\,\vec e_Z
$$

Le produit scalaire avec $\vec\tau$ incorpore l’accélération suivant $\vec e_\theta$ en plus de celle suivant $\vec e_Z$. Cela explique le facteur $S/P^2$, identique à celui obtenu dans l’énergie cinétique.

### QIV.1.4

> [!INDICATION]
> En régime forcé, relier l’accélération à la position et exprimer le second membre avec la dérivée temporelle du champ magnétique.

> [!INDICATION]
> Examiner séparément les composantes du vecteur allant du centre choisi au nuage électronique.

#### Solution

Avec QIV.1.2, l’équation précédente a pour second membre $[ePR^2/(2mS)]\dot B(t)$. En régime forcé hors résonance, $\ddot Z=-\omega^2Z$. Comme $p_Z=-eZ$, il vient

$$
\boxed{p_Z(t)=\beta_1\dot B(t)}
$$

$$
\boxed{\beta_1=\frac{e^2PR^2}{2mS(\omega^2-\omega_0^2)}}
$$

Le dipôle a aussi une composante radiale. En effet,

$$
\vec p(t)=-eR\vec e_r(\theta)-eZ\vec e_Z
$$

**Pour une hélice de rayon non nul, le dipôle d’un seul brin n’est pas parallèle à $\vec e_Z$.**

> [!PIEGE]
> La consigne de régime forcé sélectionne la solution particulière harmonique. Dans le modèle sans dissipation, quand $\omega=\omega_0$, un forçage sinusoïdal non nul ne donne plus de réponse particulière périodique bornée. La formule du coefficient vaut pour $\omega\neq\omega_0$.

### QIV.1.5

> [!INDICATION]
> Comparer les deux réponses forcées en utilisant la rotation qui échange les brins. Additionner les deux vecteurs positions à une même cote.

#### Solution

Les deux brins sont images l’un de l’autre par une rotation de $\pi$ autour de $\vec e_Z$. Ils ont la même réponse forcée $Z(t)$, car le champ induit exerce la même action suivant leur tangente respective. Pour cette même cote, leurs composantes radiales sont opposées. La somme des moments dipolaires de QIV.1.4 donne

$$
\vec p(t)=-e\bigl(\overrightarrow{OM_1}+\overrightarrow{OM_2}\bigr)
$$

$$
\vec p(t)=-2eZ(t)\vec e_Z
$$

$$
\boxed{\vec p(t)=2\beta_1\frac{\mathrm d\vec B}{\mathrm dt}}
$$

### QIV.1.6

> [!INDICATION]
> Prendre la direction du champ pour axe polaire et écrire l’angle solide élémentaire. Intégrer la composante longitudinale de la réponse avec cette mesure.

#### Solution

Avec $\vec u$ unitaire suivant l’axe moléculaire, le modèle axial donne

$$
\vec p(t)=2\beta_1\left(\vec u\cdot\frac{\mathrm d\vec B}{\mathrm dt}\right)\vec u
$$

Projeter cette réponse sur l’axe du champ fournit un second facteur $\cos\eta$. Les composantes transverses ont une moyenne nulle par symétrie azimutale. L’isotropie rend équiprobables les éléments d’angle solide. L’intégration sur l’azimut donne la densité $\tfrac12\sin\eta$ pour l’angle polaire $\eta$. On obtient

$$
\left\langle\cos^2\eta\right\rangle=\frac12\int_0^\pi\cos^2\eta\,\sin\eta\,\mathrm d\eta
$$

$$
\left\langle\cos^2\eta\right\rangle=\frac13
$$

On en déduit

$$
\boxed{\left\langle\vec p(t)\right\rangle=\beta_e\frac{\mathrm d\vec B}{\mathrm dt}}
$$

$$
\boxed{\beta_e=\frac{e^2PR^2}{3mS(\omega^2-\omega_0^2)}}
$$

> [!METHODE]
> Une répartition isotrope est uniforme par unité d’angle solide. À largeur égale en angle polaire, une bande proche de l’équateur couvre davantage d’angle solide qu’une bande proche d’un pôle. On retrouve le facteur $1/3$ en remarquant que les trois carrés des composantes d’un vecteur unitaire ont même moyenne par isotropie et que leur somme vaut $1$.

### QIV.1.7

> [!INDICATION]
> Garder le même vecteur tangent et projeter la nouvelle force électrique. Identifier la partie de l’équation du mouvement qui dépend du forçage.

#### Solution

La force électrique $-eE(t)\vec e_Z$ donne $-eE(t)$ en projection sur la tangente $\vec\tau$ définie en QIV.1.3. Le facteur devant $\ddot Z$ est le même qu’en QIV.1.3 et vaut $mS/P^2$. Pour chacun des deux brins, on obtient

$$
\boxed{\ddot Z+\omega_0^2Z=-\frac{eP^2}{mS}E_0\cos(\omega t)}
$$

### QIV.1.8

> [!INDICATION]
> Dans chaque produit vectoriel, repérer les termes modifiés par la rotation qui échange les deux brins.

> [!INDICATION]
> Exprimer la vitesse angulaire via la vitesse axiale et utiliser la solution harmonique de l’équation précédente.

#### Solution

On prend $\vec e_r$ et $\vec e_\theta$ sur le premier brin. Pour les deux brins, de même $Z(t)$ et de même $\theta(t)$ dans leurs paramétrisations, on peut écrire

$$
\overrightarrow{OM_{1,2}}=\pm R\vec e_r+Z\vec e_Z
$$

$$
\vec v_{1,2}=\pm R\dot\theta\,\vec e_\theta+\dot Z\vec e_Z
$$

Dans la somme des deux produits vectoriels, les termes transverses sont opposés et les deux termes axiaux s’ajoutent. Avec $\dot\theta=\dot Z/P$, le moment vaut

$$
\vec M=-eR^2\frac{\dot Z}{P}\vec e_Z
$$

La solution harmonique forcée de QIV.1.7 est

$$
Z(t)=\frac{eP^2}{mS(\omega^2-\omega_0^2)}E(t)
$$

Il en résulte

$$
\boxed{\vec M(t)=-\beta_2\frac{\mathrm d\vec E}{\mathrm dt}}
$$

$$
\boxed{\beta_2=\frac{e^2PR^2}{mS(\omega^2-\omega_0^2)}}
$$

Le coefficient moyen $\beta_m$ donné dans le sujet vérifie $\beta_m=\beta_2/3$.

La composante axiale de chaque produit vectoriel provient de $\vec e_r\wedge\vec e_\theta=\vec e_Z$. Les signes opposés du rayon et de la vitesse azimutale sur le second brin se compensent dans ce produit. Les termes contenant un seul vecteur transverse s’annulent à la somme. On vérifie enfin $\beta_2=2\beta_1$, puis $\beta_m=\beta_e$ avec la moyenne donnée dans l’énoncé.

### QIV.2.1

> [!INDICATION]
> Factoriser la dépendance spatio-temporelle commune. Lire ensuite la pente de la direction de polarisation dans le plan transverse.

#### Solution

On additionne le champ incident et les deux champs rayonnés. Tous ont le même facteur temporel et spatial. On trouve

$$
\boxed{
\vec E(z,t)=E_0\cos(k_0z-\omega t)
\left[\vec e_x+\frac{\beta_e+\beta_m}{2\varepsilon_0}k_0^2Nh\,\vec e_y\right]
}
$$

L’axe de polarisation est fixe. Sa pente dans le plan transverse vaut

$$
\tan\alpha=\frac{\beta_e+\beta_m}{2\varepsilon_0}k_0^2Nh
$$

Dans les hypothèses de couche mince et d’observation lointaine du modèle, pour une rotation très faible,

$$
\boxed{\alpha\simeq\frac{\beta_e+\beta_m}{2\varepsilon_0}k_0^2Nh}
$$

> [!PIEGE]
> Les hypothèses $k_0h\ll1$ et $k_0z\gg1$ fixent le domaine de validité des champs rayonnés donnés. Pour passer de la pente à l’angle, on emploie en plus l’approximation $\tan\alpha\simeq\alpha$, avec l’angle en radians.

### QIV.2.2

> [!INDICATION]
> Choisir un plan miroir contenant l’axe. Écrire les coordonnées images et reparamétrer les courbes pour retrouver les mêmes expressions transversales.

#### Solution

Choisissons le plan miroir $XZ$, l’azimut du plan pouvant être fixé en tournant les axes. La réflexion conserve $X$ et $Z$ et change $Y$ en $-Y$. Avec le paramètre $\theta$ d’origine, les deux hélices images ont donc pour équations

$$
X_{1,2}=\pm R\cos\theta
$$

$$
Y_{1,2}=\mp R\sin\theta
$$

$$
Z_{1,2}=P\theta
$$

On reprend la forme initiale en posant $\theta'=-\theta$. Les équations transversales retrouvent leur forme et l’équation axiale devient $Z_{1,2}=-P\theta'$.

La réflexion change le signe de $P$, tandis que $S$ et $\omega_0^2$ sont inchangés. Les coefficients $\beta_e$ et $\beta_m$ changent donc de signe. **La rotation de l’énantiomère est $-\alpha$.**

> [!METHODE]
> La réflexion inverse la chiralité, et le signe de chaque coefficient de rotation suit celui du pas algébrique. Des populations égales des deux énantiomères donnent des contributions opposées de même amplitude dans le modèle de couche mince.

## Partie V — Mise en évidence et mesure de rotations faibles

**Rappel de cours.** La réfraction se mesure relativement à la normale locale à l’interface. Dans une cavité, les contributions qui émergent dans le même mode se superposent par addition des amplitudes complexes. Un aller-retour introduit une atténuation d’amplitude et un déphasage. À la résonance choisie, les contributions de QV.2.3 ont une phase optique commune et on peut les additionner comme des vecteurs réels du plan transverse.

### QV.1.1

> [!INDICATION]
> Convertir le pouvoir rotatoire pour en déduire la différence des indices circulaires.

> [!INDICATION]
> À incidence fixée, différencier la loi de Snell-Descartes par rapport à l’indice autour de sa valeur moyenne.

#### Solution

Les angles de réfraction sont mesurés depuis la normale. Pour chaque composante, la loi de Snell-Descartes donne

$$
n_g\sin\theta_g=n_{\rm air}\sin\phi
$$

$$
n_d\sin\theta_d=n_{\rm air}\sin\phi
$$

D’après QII.3, avec $\alpha/\ell$ en radians par mètre,

$$
\delta n=\frac{\lambda_0}{2\pi}\frac{\alpha}{\ell}
$$

La conversion de $7{,}5\ \mathrm{deg\,cm^{-1}}$ donne $25\pi/6\ \mathrm{rad\,m^{-1}}$.

$$
\delta n\simeq 1{,}3\times10^{-6}
$$

Pour l’indice moyen, l’angle est défini par $n_0\sin\theta_0=n_{\rm air}\sin\phi$. Il vaut environ $20^\circ$. À incidence fixée, la différentiation de la loi de réfraction donne $\mathrm d\theta/\mathrm dn=-\tan\theta/n$. Comme l’écart d’indices est très faible,

$$
\theta_g-\theta_d\simeq\frac{2\delta n}{n_0}\tan\theta_0
$$

$$
\boxed{\theta_g-\theta_d\simeq 6{,}4\times10^{-7}\ \mathrm{rad}}
$$

La composante gauche, d’indice inférieur, est la plus éloignée de la normale. **La séparation est inférieure au microradian**, ce qui rend difficile sa mise en évidence directe.

Pour le calcul mental, $\sin\theta_0$ vaut environ $0{,}34$. On en déduit $\cos\theta_0\simeq0{,}94$, puis $\tan\theta_0\simeq0{,}36$. Après un trajet de longueur $L$ à partir de l’interface, la distance entre les deux rayons mesurée perpendiculairement à leur direction moyenne vaut environ $L|\theta_g-\theta_d|$. Même après un mètre de propagation dans le milieu, cela représente moins d’un micromètre.

> [!PIEGE]
> Dans la relation de Fresnel, $\alpha/\ell$ s’exprime en radians par mètre si $\lambda_0$ est en mètres. Calculer d’abord les deux angles au dixième de degré ferait disparaître l’écart. La linéarisation préserve l’information de premier ordre.

### QV.1.2

> [!INDICATION]
> Dessiner la normale dirigée vers le nouveau milieu à chacun des deux flancs.

> [!INDICATION]
> Indiquer pour chaque mode si l’indice augmente ou diminue à chaque traversée, puis combiner les deux déviations.

#### Solution

Sur les deux dessins de la figure 5.b, le rayon entre horizontalement dans le milieu 1. Le milieu 2 forme le triangle central, pointe en bas. Les deux tracés sont superposés ci-dessous, avec des angles agrandis. $A$ est l’entrée dans le triangle. Les composantes gauche et droite en sortent respectivement en $G$ et $D$.

~~~text
                      milieu 2
          ╲                         ╱         ↗ gauche
           ╲                       ╱      ↗
            ╲                 ↗   G   ↗
             ╲       ↗           ╱
   ───────────A                 ╱
               ╲     ↘         ╱
                ╲          ↘  D
                 ╲           ╱   ↘
                  ╲         ╱        ↘ droite
                   ╲       ╱
                    ╲     ╱
                     ╲   ╱
                      ╲ ╱
                       V
        milieu 1                  milieu 1
~~~

Au premier flanc, la normale dirigée vers le triangle pointe vers le haut et la droite. Le rayon gauche passe de $n_0-\delta n$ à $n_0+\delta n$ et se rapproche de la normale. Au second flanc, la normale de sortie pointe vers le bas et la droite. Le rayon gauche revient à $n_0-\delta n$ et s’écarte de cette normale, ce qui accentue sa déviation vers le haut. Le rayon droit subit les variations d’indice inverses et les deux déviations se font vers le bas. La face extérieure de sortie, verticale, conserve le sens de chaque inclinaison.

**Une série de prismes d’activités alternées, orientés pour que ces déviations s’ajoutent, augmente la séparation angulaire des deux composantes**, qui se traduit aussi par une séparation spatiale en aval.

> [!METHODE]
> À une interface, un indice plus grand rapproche le rayon de la normale, et un indice plus petit l’en éloigne. La normale bascule d’un flanc à l’autre et le saut d’indice change de signe. Ces deux changements expliquent l’addition des déviations.

### QV.2.1

> [!INDICATION]
> Compter séparément les transmissions, les réflexions et les trajets simples avant l’émergence. Identifier le facteur apporté par un aller-retour supplémentaire.

#### Solution

Pour émerger après $p$ allers-retours, le champ est transmis deux fois, réfléchi $2p$ fois et traverse $2p+1$ fois la cavité. Ainsi,

$$
\boxed{\underline E_p(d^+)=T R^p e^{i(2p+1)\delta\phi}\underline E_i}
$$

L’amplitude totale est la somme cohérente de cette série géométrique de raison $q=Re^{2i\delta\phi}$, de module $R<1$.

$$
\boxed{\underline E_s=\frac{T e^{i\delta\phi}}{1-Re^{2i\delta\phi}}\underline E_i}
$$

> [!PIEGE]
> Les coefficients $r$ et $t$ multiplient des champs. Les coefficients $R$ et $T$ apparaissent ici parce que les réflexions vont par paires et que l’onde franchit deux miroirs en transmission. La phase de parcours reste dans la somme jusqu’au calcul du champ total.

### QV.2.2

> [!INDICATION]
> Repérer le premier terme omis et factoriser la queue de la série.

> [!INDICATION]
> Pour déterminer le dernier rang retenu, prendre le logarithme de l’inégalité et développer celui de la réflectivité près de l’unité.

#### Solution

Pour un champ incident non nul, la somme au-delà du rang $f$ vaut $q^{f+1}\underline E_s$. L’écart relatif au champ total est donc

$$
\frac{\left|\underline E_s-\sum_{p=0}^f\underline E_p\right|}{|\underline E_s|}=R^{f+1}
$$

Le plus petit entier compatible avec $R^{f+1}\le 0{,}01$ est

$$
\boxed{f_{\min}=\left\lceil\frac{\ln(0{,}01)}{\ln R}\right\rceil-1}
$$

Comme $-\ln R\simeq 1-R$ au voisinage de $1$,

$$
f\simeq\frac{\ln 100}{1-R}
$$

Pour $R=0{,}999$,

$$
\boxed{f\simeq 4{,}6\times10^3}
$$

Le dernier rang retenu est de l’ordre de quelques milliers, et la somme partielle comporte $f+1$ termes.

> [!METHODE]
> Le premier terme oublié correspond à $p=f+1$. La queue de série a le même dénominateur que le champ total, d’où la disparition de la phase dans l’erreur relative. Dans l’inégalité logarithmique, diviser par $\ln R<0$ inverse son sens.

### QV.2.3

> [!INDICATION]
> Placer les premiers champs dans le plan transverse en marquant à la fois leur direction et leur longueur. Construire leur somme.

> [!INDICATION]
> Déterminer l’effet d’un aller-retour sur l’orientation pour chaque mécanisme. En régime de faible rotation, comparer la somme des petites composantes transverses avec celle des composantes suivant la polarisation incidente.

#### Solution

Sur la résonance choisie, les champs transmis sont en phase optique. Dans le plan transverse, on peut les placer à la même origine. Pour $\alpha>0$ et les premiers ordres à faible rotation, les directions s’ordonnent comme dans le croquis, dont les angles sont agrandis.

~~~text
Oy
↑
│  ↗ p = 2
│  ╱  ↗ p = 1
│ ╱ ╱    ↗ p = 0
│╱╱  ╱───
O────────────────────→ Ox
~~~

Leurs coordonnées polaires précisent la construction. La direction s’éloigne de $Ox$ à chaque aller-retour tandis que la longueur de la flèche décroît lentement pour $R$ proche de $1$.

| Flèche | Angle depuis $Ox$, compté vers $Oy$ | Longueur |
|---|---|---|
| $\vec E_0$ | $\alpha$ | $E_0(1-R)$ |
| $\vec E_1$ | $3\alpha$ | $E_0(1-R)R$ |
| $\vec E_2$ | $5\alpha$ | $E_0(1-R)R^2$ |
| $\vec E_p$ | $(2p+1)\alpha$ | $E_0(1-R)R^p$ |

La diagonale de la construction par parallélogrammes donne le champ total. Tant que les angles des termes de poids appréciable restent faibles, ces flèches renforcent la composante selon $Oy$. Pour quantifier l’effet, on représente géométriquement le vecteur réel dans le plan par son affixe $F=E_{s,x}+iE_{s,y}$. Alors

$$
F=E_0(1-R)\sum_{p=0}^{\infty}R^pe^{i(2p+1)\alpha}
$$

$$
F=\frac{E_0(1-R)}{(1-R)\cos\alpha-i(1+R)\sin\alpha}
$$

$$
\tan\alpha_{\rm sortie}=\frac{1+R}{1-R}\tan\alpha
$$

Si $(1+R)|\alpha|/(1-R)\ll1$, on obtient

$$
\boxed{\alpha_{\rm sortie}\simeq\frac{1+R}{1-R}\alpha}
$$

Le gain angulaire est de l’ordre de $2\times10^3$ pour la réflectivité de QV.2.2.

En **activité naturelle**, chaque aller-retour compense la rotation (QII.4). Toutes les flèches font donc l’angle $\alpha$ de la traversée supplémentaire avec $Ox$. Leurs poids $(1-R)R^p$ ont pour somme $1$, de sorte que

$$
\vec E_s=E_0(\cos\alpha\,\vec e_x+\sin\alpha\,\vec e_y)
$$

$$
\boxed{\alpha_{\rm sortie}\equiv\alpha\pmod{\pi}}
$$

La rotation naturelle reste de l’ordre de $k_0|\delta n|\ell$, celui d’un passage. **La cavité ne l’amplifie pas.**

On peut aussi retrouver le gain linéaire directement par projection. Posons $w_p=(1-R)R^p$. Au premier ordre, $E_{s,x}\simeq E_0$ car les poids ont pour somme $1$. Chaque terme contribue à $E_{s,y}$ avec un poids supplémentaire $2p+1$ lié à sa longueur de parcours.

$$
\frac{E_{s,y}}{E_0}\simeq\alpha\sum_{p=0}^\infty (2p+1)w_p
$$

En dérivant la série géométrique par rapport à $R$, on obtient

$$
\sum_{p=0}^\infty p\,w_p=\frac{R}{1-R}
$$

Le gain est donc le nombre moyen pondéré de traversées simples. Le rang $f$ de QV.2.2 mesure, lui, à partir d’où on peut négliger la queue de la série selon le seuil de $1\,\%$.

> [!PIEGE]
> L’affixe $F$ code deux coordonnées spatiales réelles. Le facteur complexe utilisé ailleurs pour représenter la phase temporelle a un rôle différent. Le gain linéaire suppose que les termes de poids appréciable restent orientés à petit angle, ce qui exige un angle par passage d’autant plus faible que $R$ est proche de $1$.

## Bilan

- **Fresnel, QII.2–QII.4.** Décomposer dans la base des modes circulaires, séparer la phase moyenne du déphasage relatif, puis revenir à une direction réelle. Pour un trajet réfléchi, comparer les indices dans la même base de laboratoire sur les deux parcours.
- **Faraday, QIII.1–QIII.2.** Établir la dynamique forcée, calculer le courant, puis chercher la dispersion dans l’équation d’onde. Les deux indices s’échangent quand le signe de $B_0$ s’inverse. Le montage au solénoïde donne un courant de l’ordre de $3\ \mathrm A$ pour la rotation proposée.
- **Activité naturelle, QIV.1–QIV.2.** Choisir la coordonnée de la liaison, projeter les forces sur sa tangente, additionner les moments dipolaires, puis moyenner sur l’angle solide. Le pas algébrique est le facteur qui change de signe entre énantiomères.
- **Mesures, QV.1–QV.2.** Linéariser la loi de réfraction quand les indices sont très proches. Additionner les amplitudes dans une cavité en conservant leurs phases. Pour les données de l’énoncé, l’écart angulaire du limonène est d’environ $6{,}4\times10^{-7}\ \mathrm{rad}$. La réflectivité $R=0{,}999$ conduit à environ $4{,}6\times10^3$ termes au seuil de $1\,\%$ et à un gain Faraday d’environ $2\times10^3$ dans le régime linéaire. Pour la rotation naturelle, le résultat est l’angle d’une traversée.

Les exercices les plus transposables sont la détermination du sens d’une polarisation circulaire, le passage de Maxwell à une relation de dispersion, la projection d’une dynamique contrainte et la sommation cohérente des champs en cavité.
