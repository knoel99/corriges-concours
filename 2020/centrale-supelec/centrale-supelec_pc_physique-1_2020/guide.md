# Centrale-Supélec PC — Physique 1 2020 · Corrigé guidé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | GPT-6.2 Astra | max · vitesse non renseignée | non renseignée | — |

## Présentation du sujet

Comment mesurer une interaction entre deux atomes neutres, alors que ni l’un ni l’autre ne porte de dipôle permanent ? Le sujet demande d’abord de trouver la grandeur qui ne s’annule pas en moyenne. Il faut ensuite choisir des atomes pour lesquels l’effet soit assez grand, puis un dispositif qui fixe leur séparation sans contact matériel.

- **I, Q1 à Q14 — Électrostatique.** Le théorème de Gauss et le potentiel du dipôle conduisent à la polarisabilité, puis à une loi de force. La difficulté est de savoir ce qui reste fixé quand on prend un gradient.
- **II, Q15 à Q26 — Modèles atomiques.** On passe de la mécanique d’une orbite circulaire aux ordres de grandeur pour un atome très excité. L’expérience des fentes est un test de modèle, non une application directe d’une formule de diffraction.
- **III, Q27 à Q47 — Onde, oscillateur et mesure.** Un même modèle d’électron lié explique deux effets différents : un transfert de quantité de mouvement à résonance et un potentiel de confinement hors résonance. Les dernières questions portent sur ce qu’on peut effectivement déduire d’une mesure d’énergie.

**Organisation possible des 4 h :** 50 min pour I, 1 h pour II, 1 h 50 pour III, 20 min de lecture et de vérification réparties dans l’épreuve. Les calculs de Bohr et les questions sur le profil gaussien restent accessibles si l’on a bloqué sur l’interaction. Pour s’entraîner, chercher d’abord avec la seule première indication ; aux Q25, Q46 et Q47, distinguer les prédictions calculables des lectures qui nécessitent les tracés originaux.

## Partie I — Étude de la force de van der Waals

On utilisera successivement le champ **produit** par un dipôle et le moment **acquis** par un autre dipôle. Garder des indices sur les atomes évite de confondre ces deux relations.

**I.A — Dipôle électrostatique**

### Q1
> [!INDICATION]
> Placer deux charges sur une droite. Quel vecteur décrit à la fois la séparation et l’orientation de cette distribution neutre ?

#### Solution

Prenons une charge $-q$ au point $N$ et la charge $+q$ au point $P$. Cette paire constitue un dipôle. Pour un point de référence $O$, le premier moment des charges est la somme de leurs vecteurs position pondérés par les charges :

$$\vec p=-q\overrightarrow{ON}+q\overrightarrow{OP}$$

La relation de Chasles élimine $O$ et donne :

$$\boxed{\vec p=q\,\overrightarrow{NP}}$$

Le vecteur pointe **du moins vers le plus**. Sa norme est une charge multipliée par une longueur, en $\mathrm{C\,m}$. La même construction s’applique avec les deux centres de charge d’une distribution neutre.

### Q2
> [!INDICATION]
> Chercher une molécule dont les liaisons sont polarisées et dont la géométrie ne fait pas disparaître le moment total.

#### Solution

Dans l’eau, l’oxygène attire davantage les électrons que les hydrogènes. Les deux liaisons ne sont pas dans le prolongement l’une de l’autre : leurs contributions ne s’annulent pas. Le dipôle de la molécule isolée pointe le long de la bissectrice vers les hydrogènes. Sa norme vaut environ $1{,}85$ debye, soit **quelques $10^{-30}\ \mathrm{C\,m}$** ($6{,}2\times10^{-30}\ \mathrm{C\,m}$ environ). C’est cohérent avec une fraction de charge élémentaire déplacée sur une distance de liaison.

**I.B — Potentiel et champ du dipôle**

### Q3
> [!INDICATION]
> Dans les distances des deux charges au point d’observation, identifier la longueur qui sert de petite correction.

#### Solution

Si les charges sont distantes de $s$ et si $O$ est par exemple leur milieu, les distances au point $M$ diffèrent de $r=OM$ de longueurs d’ordre $s$ au plus. Le développement du potentiel en puissances de $s/r$ est justifié pour **$s/r\ll1$**. Le terme de charge totale est nul ; le terme suivant est celui qu’a conservé l’énoncé. « Grande distance » ne désigne donc pas une valeur absolue de $r$.

### Q4
> [!INDICATION]
> Commencer par effectuer le produit scalaire au numérateur du potentiel. De quelle coordonnée angulaire le résultat est-il indépendant ?

> [!INDICATION]
> Pour la composante polaire du gradient, relier une variation d’angle à une distance parcourue sur un arc de cercle.

#### Solution

En prenant l’axe polaire selon $\vec p$, le produit scalaire vaut $pr\cos\theta$. Il reste deux puissances de $r$ au dénominateur :

$$V(r,\theta)=\frac{p\cos\theta}{4\pi\varepsilon_0r^2}$$

Le champ est l’opposé du gradient. La dérivation radiale fait apparaître le facteur $2$ ; la dérivation polaire fait apparaître un sinus et doit être divisée par $r$. Il n’y a pas de dérivée azimutale. On trouve :

$$\boxed{\vec E=\frac{p}{4\pi\varepsilon_0r^3}\left(2\cos\theta\,\vec u_r+\sin\theta\,\vec u_\theta\right)}$$

> [!METHODE]
> Contrôler le résultat sur l’axe, puis dans le plan équatorial. Sur le demi-axe $\theta=0$, le champ est dans le sens de $\vec p$ ; à $\theta=\pi/2$, il est de sens opposé à $\vec p$. Ces deux contrôles fixent aussi les flèches du dessin suivant.

### Q5
> [!INDICATION]
> Placer d’abord les flèches près des deux charges, puis raccorder les lignes en respectant la symétrie autour de l’axe.

#### Solution

Les lignes de champ ont en tout point la tangente et le sens de $\vec E$. Avec $\vec p$ vers la droite, on obtient cette coupe schématique :

```text
            ╭────────←────────╮
            ↓                 ↑
→───────── (−) ──────←────── (+) ─────────→
            ↑                 ↓
            ╰────────←────────╯
```

Les arcs représentent une famille de lignes, **du plus au moins**. L’axe est lui aussi une ligne de champ, de part et d’autre des charges. La figure dans l’espace s’obtient par rotation autour de cet axe. Pour dessiner avec plus de précision le champ du dipôle ponctuel de Q4, on peut tracer les courbes polaires $r=C\sin^2\theta$ pour plusieurs valeurs positives de $C$.

**I.C — Polarisabilité d’un atome**

### Q6
> [!INDICATION]
> Raisonner séparément sur le déplacement d’une charge négative et sur le sens du moment dipolaire associé.

> [!INDICATION]
> Pour l’unité, utiliser le fait que $\varepsilon_0 E$ a la dimension d’une charge par unité de surface, comme dans le théorème de Gauss.

#### Solution

Sans champ, les deux centres de charge coïncident en moyenne. Le champ appliqué tend à séparer charges positives et négatives ; relativement au centre positif, le centre négatif se déplace à l’opposé du champ. Or le moment dipolaire part du centre **négatif** : il est donc de même sens que le champ.

Pour une petite perturbation on conserve la première puissance de $E_{\mathrm{ext}}$. L’isotropie permet de décrire cette réponse par un scalaire. Dans la convention (I.1), la réponse s’écrit $\vec p_{\mathrm{ind}}=\alpha\varepsilon_0\vec E_{\mathrm{ext}}$, avec **$\alpha>0$**. Le quotient d’un moment en $\mathrm{C\,m}$ par une grandeur en $\mathrm{C\,m^{-2}}$ est un **volume**.

> [!PIEGE]
> Certains cours appellent polarisabilité le coefficient qui multiplie directement $\vec E$. Ici ce coefficient est $\varepsilon_0\alpha$, et non $\alpha$.

### Q7
> [!INDICATION]
> Choisir une surface de Gauss qui passe par l’électron. Prend-elle toute la charge de la sphère à son intérieur ?

#### Solution

Plaçons l’électron en $\vec r$ avec $r<a$. La symétrie de la **distribution positive** impose un champ radial, de norme constante sur la sphère de rayon $r$. La densité volumique étant uniforme, la charge enfermée est proportionnelle au volume enfermé. Le théorème de Gauss donne :

$$4\pi r^2 E_r(r)=\frac{e}{\varepsilon_0}\frac{r^3}{a^3}$$

Il reste un champ proportionnel à $r$, dirigé vers l’extérieur. L’électron ne subit pas son propre champ. En multipliant le champ positif par $-e$, on obtient :

$$\boxed{\vec F=-\frac{e^2}{4\pi\varepsilon_0a^3}\vec r}$$

Cette force ramène l’électron vers $O$ quelle que soit la direction de son déplacement. C’est l’analogue tridimensionnel d’un ressort de raideur $k_T=e^2/(4\pi\varepsilon_0a^3)$.

### Q8
> [!INDICATION]
> Le champ extérieur est uniforme : il ajoute une force constante au ressort de Q7. Écrire l’équilibre des deux forces vectorielles.

#### Solution

À l’équilibre, $-k_T\vec r_{\mathrm{eq}}-e\vec E_{\mathrm{ext}}=\vec 0$. Le décalage est :

$$\boxed{\vec r_{\mathrm{eq}}=-\frac{4\pi\varepsilon_0a^3}{e}\vec E_{\mathrm{ext}}}$$

Un champ uniforme déplace le point d’équilibre sans modifier la raideur du rappel. La solution est donc encore stable. Elle n’est toutefois cohérente avec le champ **intérieur** utilisé que si $\|\vec r_{\mathrm{eq}}\|<a$, soit $E_{\mathrm{ext}}<e/(4\pi\varepsilon_0a^2)$.

### Q9
> [!INDICATION]
> Le vecteur trouvé en Q8 va du centre positif à l’électron. Revenir à la définition de Q1 avant d’identifier le coefficient de réponse.

#### Solution

Le moment par rapport à $O$ ne reçoit pas de contribution de la sphère positive centrée en $O$. Il vaut $-e\vec r_{\mathrm{eq}}$, donc :

$$\vec p_{\mathrm{ind}}=4\pi\varepsilon_0 a^3\vec E_{\mathrm{ext}}$$

Par identification, **$\alpha=4\pi a^3$**. Ce résultat retrouve le signe et l’unité prévus avant le calcul. Il faut choisir une échelle pour $a$, que le modèle ne fixe pas : avec $a=a_0$, on obtient **$1{,}9\times10^{-30}\ \mathrm{m^3}$**. Avec un rayon estimé plus grossièrement à $10^{-10}\ \mathrm m$, on trouverait un ordre de $10^{-29}\ \mathrm{m^3}$. L’information robuste est la proportionnalité au cube d’une longueur atomique.

**I.D — Interactions entre atomes de rubidium**

### Q10
> [!INDICATION]
> Que sait-on d’un produit de deux grandeurs fluctuantes si chacune a une moyenne nulle, mais que l’une répond aux fluctuations de l’autre ?

#### Solution

L’absence de dipôle propre signifie que le dipôle **moyen** de l’atome isolé est nul. Elle n’exclut pas des fluctuations électroniques. Dans l’image proposée, une fluctuation dipolaire de l’atome 1 crée un champ au niveau de l’atome 2. Celui-ci se polarise dans le sens de ce champ. Si la fluctuation s’inverse, la polarisation du voisin s’inverse aussi.

Le couplage fait donc intervenir deux moments **corrélés**. La moyenne de leur produit peut être non nulle : c’est l’origine de l’interaction de dispersion. Il n’est pas nécessaire de supposer que deux dipôles permanents préexistent.

### Q11
> [!INDICATION]
> Calculer d’abord la force de translation sur un dipôle donné dans un champ qui dépend de la position. Ne remplacer le moment par sa valeur induite qu’après cette opération.

#### Solution

Notons $p_1$ et $p_2$ les composantes algébriques sur l’axe. Le champ de 1 est axial au point occupé par 2. Pour un moment donné du dipôle 2, $E_{\mathrm{pot}}=-p_2E_1(x)$. La force est l’opposé de la dérivée de cette énergie par rapport à la coordonnée de translation :

$$\boxed{\vec F_{1/2}=p_2\frac{\mathrm dE_1}{\mathrm dx}\vec e_x}$$

Un champ uniforme peut orienter un dipôle mais ne fournit pas cette force de translation : l’expression s’annule bien lorsque le gradient est nul.

> [!PIEGE]
> Substituer d’abord $p_2=\alpha_2\varepsilon_0E_1$ dans $-p_2E_1$, puis tout dériver, compterait deux fois l’effet cherché. Pour dériver une énergie qui tient déjà compte de l’induction, il faut aussi tenir compte du coût de la polarisation, comme en Q14.

### Q12
> [!INDICATION]
> Isoler le champ du dipôle source sur son axe. Distinguer la loi de distance du champ et celle de sa dérivée.

> [!INDICATION]
> Le dipôle qui subit la force garde-t-il la même valeur quand on compare deux séparations ?

#### Solution

À droite de l’atome 1, la Q4 donne $E_1(x)=p_1/(2\pi\varepsilon_0x^3)$. Pour une même fluctuation source, sa dérivée par rapport à $x$ vaut $-3E_1/x$. Le moment de l’atome 2 au point d’observation vaut $\alpha_2\varepsilon_0E_1$. La force est donc :

$$\vec F_{1/2}=-\frac{3\alpha_2\varepsilon_0}{x}E_1^2\,\vec e_x$$

En remplaçant $E_1$ :

$$\boxed{\vec F_{1/2}=-\frac{3\alpha_2 p_1^2}{4\pi^2\varepsilon_0x^7}\vec e_x}$$

Ainsi $K<0$. Le signe ne dépend pas du sens de la fluctuation. Pour la force moyenne, le modèle fait intervenir $\langle p_1^2\rangle$ et non $\langle p_1\rangle^2$.

> [!METHODE]
> Pour retrouver l’exposant sans refaire l’algèbre : la dérivée du champ apporte quatre puissances inverses de distance, le moment induit en apporte trois. Deux dipôles **fixés** ne donneraient pas la même loi.

### Q13
> [!INDICATION]
> Dessiner les signes des quatre charges dans la configuration où le second dipôle est induit par le premier. Repérer les charges les plus proches.

#### Solution

Puisque $x>0$ désigne la distance vers la droite, une force suivant $-\vec e_x$ rapproche les deux atomes. L’interaction est **attractive**. Pour le comprendre sans dériver un potentiel, orientons $p_1$ vers la droite : le moment induit est alors lui aussi vers la droite. La charge négative du second dipôle fait face à la charge positive du premier, là où son champ est le plus intense. Si l’on inverse les deux moments, les deux charges en regard restent de signes opposés.

### Q14
> [!INDICATION]
> Fixer d’abord le niveau de référence de l’énergie. Contrôler le signe de la primitive par le sens de la force qu’elle redonnerait.

#### Solution

Une interaction qui disparaît à l’infini permet de choisir $E_p(\infty)=0$. La relation $F_x=-\mathrm d E_p/\mathrm dx$ donne :

$$E_p(x)=-\int_{\infty}^{x}\frac{K}{s^7}\,\mathrm ds$$

Par conséquent :

$$\boxed{E_p(x)=\frac{K}{6x^6}=-\frac{A}{x^6}}$$

Avec $A=-K/6>0$, l’énergie est plus basse à petite distance, comme l’exige l’attraction. Autre contrôle dans le modèle : la force de Q11 est $\alpha_2\varepsilon_0E_1\,\mathrm dE_1/\mathrm dx$. Elle dérive bien de $-\alpha_2\varepsilon_0 E_1^2/2$. Le facteur $1/2$ apparaît parce que le moment est **induit** et croît avec le champ.

## Partie II — Atomes de Rydberg

Le modèle de Bohr associe une orbite et une énergie au même entier $n$. Pour les questions expérimentales, ce sont surtout les échelles qui comptent : taille de l’orbite, énergie de liaison, puis décalage possible des centres de charge.

**II.A — Atome d’hydrogène**

### Q15
> [!INDICATION]
> Distinguer la forme de la trajectoire, postulée ici, de l’évolution de la norme de la vitesse, qui se déduit de la dynamique.

#### Solution

Le modèle sélectionne des trajectoires circulaires centrées sur le proton. La force coulombienne, attractive, est alors radiale et orthogonale à la vitesse. Sa puissance est nulle : l’énergie cinétique et donc la norme de la vitesse restent constantes. **Le mouvement circulaire est uniforme.**

> [!PIEGE]
> La force coulombienne ne suffit pas à imposer un cercle. Pour d’autres conditions initiales, la mécanique classique permet notamment des orbites elliptiques, utilisées plus loin dans le sujet.

### Q16
> [!INDICATION]
> Prendre le moment de la force par rapport au point vers lequel elle est dirigée.

#### Solution

Avec le proton en $O$, $\vec L_O=\overrightarrow{OM}\times m_e\vec v$. Le bras de levier est colinéaire à la force coulombienne, donc le moment de la force est nul. Le théorème du moment cinétique donne :

$$\boxed{\frac{\mathrm d\vec L_O}{\mathrm dt}=\vec 0}$$

C’est le **vecteur entier** qui se conserve. Sa direction fixe est la normale au plan orbital, et pour le cercle sa norme vaut $L=m_e r v$.

### Q17
> [!INDICATION]
> Quelles valeurs de la norme de $\vec L_O$ seraient autorisées par la seule mécanique de Newton ?

#### Solution

En mécanique classique, la norme conservée dépend des conditions initiales et peut varier continûment d’une expérience à l’autre. Bohr conserve la description classique par une trajectoire et une force, mais ajoute la restriction **$L=n\hbar$**, avec $n$ entier strictement positif. La quantification sélectionne des mouvements classiques : c’est le sens de **semi-classique**. La conservation de Q16 et la quantification de Q17 sont deux propriétés distinctes.

### Q18
> [!INDICATION]
> Écrire une équation pour la trajectoire circulaire et une pour la quantification. Éliminer la grandeur qui n’apparaît pas dans le résultat demandé.

#### Solution

Notons $\kappa=e^2/(4\pi\varepsilon_0)$. L’accélération centripète exige $m_e v^2/r=\kappa/r^2$. La quantification exige $m_e r v=n\hbar$. Pour éviter une racine carrée, élevons la seconde équation au carré :

$$
\begin{aligned}
n^2\hbar^2&=m_e^2r^2v^2\\
&=m_e r^2\,\frac{\kappa}{r}.
\end{aligned}
$$

On en tire **$r_n=n^2a_0$**, où :

$$\boxed{a_0=\frac{\hbar^2}{m_e\kappa}=\frac{4\pi\varepsilon_0\hbar^2}{m_e e^2}}$$

Le premier rayon autorisé est $a_0$ ; passer de $n$ à $2n$ multiplie le rayon par quatre.

### Q19
> [!INDICATION]
> Utiliser l’équation radiale pour exprimer les deux termes de l’énergie mécanique avec le même dénominateur. Vérifier le signe avant de remplacer $r$.

#### Solution

Avec le zéro d’énergie potentielle à l’infini, l’attraction proton–électron donne $E_p=-\kappa/r$. L’équation du mouvement donne $E_c=m_e v^2/2=\kappa/(2r)$. Le terme cinétique ne compense que la moitié du terme potentiel :

$$E_{\mathrm m}=-\frac{\kappa}{2r}$$

En remplaçant $r$ par $n^2a_0$ :

$$\boxed{E_n=-\frac{E_I}{n^2}}$$

$$\boxed{E_I=\frac{\kappa}{2a_0}=\frac{m_e e^4}{2(4\pi\varepsilon_0)^2\hbar^2}}$$

En unités SI, $E_I\simeq2{,}179\times10^{-18}\ \mathrm J$. La division par $1{,}602\times10^{-19}\ \mathrm{J/eV}$ donne **$13{,}60\ \mathrm{eV}$**. La constante $E_I$ est positive, les énergies des états liés sont négatives.

### Q20
> [!INDICATION]
> Décrire l’état final correspondant au seuil d’ionisation, en précisant à la fois la distance au proton et l’énergie cinétique.

#### Solution

Au seuil, l’électron peut atteindre l’infini sans vitesse résiduelle. Il a alors une énergie totale nulle. Le fondamental étant à $-E_I$, il faut fournir **$E_I$** pour en extraire l’électron. Une énergie moindre le laisse lié ; un excédent peut se retrouver sous forme cinétique. Depuis un état déjà excité de nombre quantique $n$, le seuil n’est plus que $E_I/n^2$.

**II.B — État de Rydberg d’un atome hydrogénoïde**

### Q21
> [!INDICATION]
> Appliquer la loi des rayons avant de convertir les picomètres. Garder en mémoire si la valeur trouvée est un rayon ou un diamètre.

#### Solution

$$r_{100}=10^4\times52{,}92\times10^{-12}\ \mathrm m$$

Ainsi **$r_{100}=5{,}292\times10^{-7}\ \mathrm m=0{,}5292\ \mathrm{\mu m}$**. Une orbite de Rydberg peut donc avoir une extension comparable à une longueur d’onde optique. Le diamètre qu’il faudra comparer à une fente serait ici d’environ $1{,}06\ \mathrm{\mu m}$.

### Q22
> [!INDICATION]
> Un photon de transition fournit une différence d’énergies. Préciser de quel niveau l’atome est supposé partir.

#### Solution

En l’absence de préparation initiale précisée, prenons le fondamental. L’énergie finale est légèrement négative, mais l’énergie **absorbée** est positive :

$$E_{100}-E_1=E_I(1-100^{-2})$$

En égalant cette différence à $hc/\lambda$ et en exprimant $E_I$ en joules avec les constantes SI :

$$\boxed{\lambda\simeq9{,}12\times10^{-8}\ \mathrm m=91{,}2\ \mathrm{nm}}$$

C’est l’ultraviolet extrême. Ce photon est à peine moins énergétique qu’un photon au seuil d’ionisation. Pour une préparation différente, il faudrait remplacer $1-100^{-2}$ par $n_{\mathrm{initial}}^{-2}-100^{-2}$.

### Q23
> [!INDICATION]
> Faire le bilan de charge de tout ce qui reste à l’intérieur de la grande orbite de l’électron de valence.

#### Solution

Pour l’électron éloigné, le noyau de sodium et ses dix électrons de cœur constituent une petite distribution de charge nette $+e$. Le terme dominant de son potentiel est le potentiel coulombien d’une charge $+e$, exactement comme pour un proton. La masse du cœur est grande devant $m_e$ dans les deux cas. On attend donc **des niveaux de Rydberg proches de ceux de l’hydrogène**.

La réserve porte sur le mot « proches ». Si l’orbite pénètre dans le cœur, l’écrantage n’est plus complet sur cette portion du mouvement. Le défaut quantique évoqué dans le document 3 traduit cet écart.

### Q24
> [!INDICATION]
> Remplacer l’atome par un disque en projection sur l’écran. Dessiner l’intervalle permis pour **son centre**, et non pour son bord.

#### Solution

On néglige toute déviation et on suppose les incidences uniformément réparties. Dans le modèle de Bohr, prenons $R_n=a_0n^2$ comme rayon d’encombrement. Le centre de l’atome doit passer à plus de $R_n$ de chacune des deux parois. La largeur utile est donc $\max(0,d-2R_n)$.

On divise cette largeur par celle disponible pour l’état fondamental, pratiquement égale à $d$. La transmission relative prédite est :

$$\boxed{T_{\mathrm{geom}}\simeq\max\left(0,1-\frac{2a_0n^2}{d}\right)}$$

Le modèle explique une décroissance approximativement linéaire **en $n^2$** tant que le passage est possible. Il suppose des atomes à bord net et des fentes identiques ; on ne s’attend pas à une coupure parfaitement nette pour des largeurs dispersées.

### Q25
> [!INDICATION]
> Calculer la fermeture prévue pour la largeur moyenne et la placer mentalement sur l’axe horizontal de la figure. Cet axe porte-t-il $n$ ou $n^2$ ?

> [!INDICATION]
> Si un atome ne touche pas la paroi en trajectoire rectiligne, quelle interaction pourrait néanmoins l’empêcher de traverser ?

#### Solution

La coupure géométrique correspond à une égalité de **diamètre** et de largeur. Pour $d=2\ \mathrm{\mu m}$ :

$$n_{\mathrm{geom}}^2=\frac{d}{2a_0}\simeq1{,}89\times10^4$$

Il faudrait donc **$n\simeq137$ à $138$**. Prendre des largeurs de $1{,}5$ et $2{,}5\ \mathrm{\mu m}$ pour estimer l’effet de la dispersion donne encore des seuils d’environ $119$ et $154$. La largeur des fentes ne suffit pas à expliquer une quasi-extinction dans la fenêtre $n^2\leq4000$ : même à sa borne haute, le modèle de la fente moyenne donne $T_{\mathrm{geom}}\simeq0{,}79$.

Sur le tracé original, il faudrait relever l’abscisse à partir de laquelle le signal reste négligeable devant sa valeur de référence, **puis en prendre la racine carrée**. Les graduations seules ne donnent pas cette abscisse. Un seuil situé dans le cadre tracé serait au plus d’environ $63$, très inférieur au seuil géométrique.

Un mécanisme plausible est l’**attraction atome–surface**. Un atome de Rydberg se polarise fortement près d’une paroi conductrice ; les trajectoires passant près des bords peuvent finir sur la plaque. La largeur perdue inclut alors une zone de capture de chaque côté, et non simplement le diamètre de Bohr.

**II.C — Moment dipolaire induit d’un atome de Rydberg**

### Q26
> [!INDICATION]
> Sur une ellipse, distinguer le foyer, le centre géométrique et la position moyenne dans le temps. Où l’électron se déplace-t-il le moins vite ?

> [!INDICATION]
> Faire deux moyennes successives : le long d’une orbite orientée, puis sur les orientations prises par l’orbite. Se demander ce que change une direction extérieure privilégiée.

#### Solution

1. **À orientation donnée.** Le noyau est au foyer, non au centre géométrique. Le moment cinétique se conserve pendant un mouvement coulombien : près de l’apocentre l’électron va moins vite qu’au péricentre. Le barycentre temporel de sa charge est décalé vers l’apocentre. Le dipôle de cette ellipse est dirigé du barycentre négatif vers le foyer positif.
2. **Sans puis avec champ.** Dans l’image de la précession, en l’absence de direction privilégiée les orientations se compensent en moyenne. Appliquer un champ modifie la forme et la précession de l’orbite. Les décalages de charge ne se compensent plus ; pour la réponse induite considérée, le nuage négatif est décalé à l’opposé du champ et le moment moyen est dans le sens du champ. Ce n’est pas le noyau qui quitterait le foyer sous l’effet d’une simple rotation de tout l’atome.
3. **Échelle du moment.** Pour $\ell$ pas trop petit, l’orbite ne pénètre pas sensiblement dans le cœur : l’échelle hydrogénoïde $a\sim a_0n^2$ reste utilisable pour le demi-grand axe. La distance centre–foyer est $a\epsilon$, et le décalage temporel de l’électron sur une ellipse orientée est de cet ordre. Il est petit pour une ellipse presque circulaire ; pour une excentricité appréciable il peut être de l’ordre de $a$. Il ne peut dépasser la distance maximale au foyer, $a(1+\epsilon)$.

Ainsi **l’échelle maximale du dipôle induit est $p_{\max}\sim e a_0n^2$**, à un facteur d’ordre un près. À titre d’application avec le $n=100$ de Q21, on trouve $8{,}5\times10^{-26}\ \mathrm{C\,m}$ : plusieurs ordres de grandeur au-dessus du moment moléculaire de Q2.

> [!PIEGE]
> C’est une échelle **maximale**, pas le moment acquis dans n’importe quel champ faible. Ni l’orientation complète de l’orbite ni une grande excentricité ne sont automatiques.

## Partie III — Mesure de l’énergie potentielle d’interaction de van der Waals à l’aide d’atomes de Rydberg piégés

On calcule d’abord le mouvement de l’électron au premier ordre en champ. Ce mouvement suffit ensuite pour calculer des effets moyens du deuxième ordre : puissance absorbée, poussée de l’onde ou énergie de piégeage.

**III.A — Interaction d’un atome de rubidium avec un laser**

### Q27
> [!INDICATION]
> Au point origine, la simplification de la phase est exacte. Pourquoi faut-il tout de même une condition pour l’atome ?

#### Solution

Le centre de l’atome est en $z=0$, mais son électron ne reste pas nécessairement en ce point. Pour que la phase $\omega t-kz$ soit pratiquement la même sur toute la distribution, la variation de phase d’un bout à l’autre doit être petite devant un radian. Pour une extension $s$ le long de $z$, la condition est :

$$\boxed{ks=\frac{2\pi s}{\lambda}\ll1}$$

On peut alors traiter $\vec E$ comme uniforme à l’échelle atomique, mais toujours variable dans le temps. Cette hypothèse locale ne dit pas que le faisceau est spatialement uniforme à l’échelle du piège.

### Q28
> [!INDICATION]
> Déduire le sens de propagation du signe de la phase. Orienter le champ magnétique pour que le flux d’énergie ait ce sens.

#### Solution

Une phase constante se déplace vers les $z$ croissants. Dans une onde plane du vide, $\vec E$, $\vec B$ et la direction de propagation forment un trièdre direct et $B=E/c$ en norme. Ainsi :

$$\boxed{\vec B(z,t)=\frac{E_0}{c}\cos(\omega t-kz)\vec u_y}$$

Le vecteur de Poynting est dirigé vers $+\vec u_z$. Sa norme instantanée vaut $E_0^2\cos^2(\omega t-kz)/(\mu_0c)$. La moyenne de $\cos^2$ sur une période vaut $1/2$, d’où :

$$\boxed{I=\frac{E_0^2}{2\mu_0 c}=\frac{\varepsilon_0 c E_0^2}{2}}$$

> [!METHODE]
> $E_0$ est ici une amplitude crête. Si l’on raisonne avec le champ efficace, la même relation s’écrit $I=\varepsilon_0c E_{\mathrm{eff}}^2$, sans facteur $1/2$ supplémentaire.

### Q29
> [!INDICATION]
> Utiliser des amplitudes complexes et conserver le signe de la charge dans le second membre.

> [!INDICATION]
> Comparer parties réelle et imaginaire à celles de $x_0e^{-i\varphi}$ : une tangente seule ne fixe pas une phase.

#### Solution

Adoptons la convention $x(t)=\operatorname{Re}(X e^{i\omega t})$. Une dérivation multiplie par $i\omega$ ; l’équation devient :

$$(\omega_0^2-\omega^2+i\gamma\omega)X=-\frac{eE_0}{m_e}$$

Le module du facteur entre parenthèses est $D=\sqrt{(\omega_0^2-\omega^2)^2+\gamma^2\omega^2}$. On a donc :

$$\boxed{x_0=\frac{eE_0}{m_eD}}$$

Pour la phase, multiplions numérateur et dénominateur de $X$ par le conjugué du dénominateur. Le signe moins de la charge donne une partie imaginaire de $X$ **positive** pour $\omega>0$. Puisque $X=x_0(\cos\varphi-i\sin\varphi)$ :

$$
\begin{aligned}
\cos\varphi&=\frac{\omega^2-\omega_0^2}{D},\\
\sin\varphi&=-\frac{\gamma\omega}{D}.
\end{aligned}
$$

Ces deux valeurs donnent $\varphi$ sans ambiguïté modulo $2\pi$. À basse fréquence le déplacement est presque opposé au champ, comme en régime statique. À la résonance on peut prendre $\varphi=-\pi/2$.

### Q30
> [!INDICATION]
> Comparer l’énergie mécanique au début et à la fin d’un cycle, puis dresser le bilan des travaux reçus sur ce cycle.

#### Solution

Multiplier l’équation du mouvement par $m_e\dot x$ donne le bilan instantané :

$$\frac{\mathrm d}{\mathrm dt}\left(\frac{m_e\dot x^2}{2}+\frac{m_e\omega_0^2 x^2}{2}\right)=-e E(t)\dot x-m_e\gamma\dot x^2$$

La parenthèse est périodique en régime forcé ; sa variation sur un cycle est nulle. Le dernier terme est toujours négatif ou nul et son intégrale est strictement négative pour un mouvement non trivial. **Le travail du champ est donc positif sur le cycle.** L’énergie absorbée compense les pertes représentées par l’amortissement ; elle ne s’accumule pas indéfiniment dans l’oscillation.

### Q31
> [!INDICATION]
> Le bilan précédent permet de calculer la puissance sans avoir à réutiliser la phase de Q29.

> [!INDICATION]
> Pour repérer exactement le maximum en pulsation, diviser le numérateur et le dénominateur de l’expression obtenue par $\omega^2$.

#### Solution

L’énergie mécanique est stationnaire en moyenne. La puissance absorbée est donc $m_e\gamma\langle\dot x^2\rangle$. L’amplitude de vitesse est $\omega x_0$, d’où :

$$\boxed{\langle P\rangle=\frac{e^2E_0^2}{2m_e}\frac{\gamma\omega^2}{(\omega_0^2-\omega^2)^2+\gamma^2\omega^2}}$$

Pour $\omega>0$, le dénominateur après division par $\omega^2$ est la somme de $\gamma^2$ et du carré de $(\omega_0^2-\omega^2)/\omega$. Il est minimal exactement à $\omega_0$. Le maximum de puissance vaut $P_{\max}=e^2E_0^2/(2m_e\gamma)$.

```text
〈P〉
Pmax │                ╭╮
     │               ╱  ╲
     │            __╱    ╲___
   0 └─────────────────────────────→ ω
                      ω0
```

À basse pulsation la puissance croît comme $\omega^2$ ; à haute pulsation elle décroît comme $1/\omega^2$. Près du maximum, avec $\gamma\ll\omega_0$ et $|\Delta|\ll\omega_0$, le rapport $\langle P\rangle/P_{\max}$ vaut approximativement $1/[1+(2\Delta/\gamma)^2]$. Les deux points à mi-hauteur sont donc séparés d’environ $\gamma$ **en pulsation**.

> [!PIEGE]
> On cherche le maximum de puissance, donc celui de l’amplitude de **vitesse** au carré. Le maximum de l’amplitude de déplacement d’un oscillateur amorti n’est pas exactement à la même pulsation.

### Q32
> [!INDICATION]
> À résonance, rechercher la vitesse qui équilibre la force excitatrice par le terme d’amortissement. Vérifier ensuite la quadrature du déplacement.

#### Solution

À $\omega=\omega_0$, pour une solution sinusoïdale, $\ddot x+\omega_0^2 x=0$. La partie restante de l’équation impose :

$$\boxed{v(t)=-\frac{eE_0}{m_e\gamma}\cos(\omega_0t)}$$

La primitive sans composante constante est le déplacement du régime forcé :

$$\boxed{x(t)=-\frac{eE_0}{m_e\gamma\omega_0}\sin(\omega_0t)}$$

La vitesse est en phase avec la **force électrique** et en opposition avec le champ électrique. Le produit force–vitesse est donc ici positif ou nul à chaque instant, ce qui confirme le signe de l’absorption.

### Q33
> [!INDICATION]
> Faire la moyenne des deux termes de Lorentz séparément. Un produit de deux signaux de moyenne nulle n’est pas nécessairement de moyenne nulle.

#### Solution

La force électrique $-e\vec E$ oscille et a une moyenne nulle. Le mouvement transverse a été calculé sans la force magnétique ; on peut maintenant utiliser cette vitesse au premier ordre pour calculer $-e\vec v\times\vec B$ au deuxième ordre en $E_0$. Avec $\vec u_x\times\vec u_y=\vec u_z$, les signes du produit sont donnés par :

$$-e v_xB_y=\frac{e^2E_0^2}{m_e\gamma c}\cos^2(\omega_0t)$$

L’électron est donc poussé dans le **sens de propagation**, et non dans celui de la polarisation électrique. En moyennant et en utilisant Q28 :

$$\boxed{\langle\vec F_L\rangle=\frac{e^2E_0^2}{2m_e\gamma c}\vec u_z=\frac{\mu_0 e^2 I}{m_e\gamma}\vec u_z}$$

Un contrôle est immédiat : la norme vaut $P_{\max}/c$, qui a bien la dimension d’une force.

### Q34
> [!INDICATION]
> Passer d’une énergie reçue par seconde à un nombre de photons reçus par seconde. Faire ensuite le bilan de leur quantité de mouvement.

#### Solution

À chaque absorption, l’atome reçoit d’un photon l’impulsion $h\nu/c$ dans le sens du faisceau. Tous les photons incidents arrivent du même côté. En revanche, si la réémission est symétrique en moyenne, ses différentes directions de recul se compensent sur un grand nombre d’événements. Le taux d’absorption étant $\langle P\rangle/(h\nu)$, le gain moyen de quantité de mouvement par unité de temps vaut **$\langle P\rangle/c$**. C’est l’interprétation corpusculaire de la force de Q33.

### Q35
> [!INDICATION]
> Ce n’est plus le déplacement qu’il faut comparer au champ, mais le moment dipolaire. Comparer les parties réactive et dissipative du dénominateur.

#### Solution

Pour le cœur positif à l’origine, le dipôle électronique a pour amplitude complexe $-eX$. En le divisant par $\varepsilon_0E_0$, on trouve la réponse complexe :

$$\alpha_{\mathrm c}(\omega)=\frac{e^2}{m_e\varepsilon_0(\omega_0^2-\omega^2+i\gamma\omega)}$$

Le désaccord est rouge : $\omega_0^2-\omega^2=(\omega_0+\omega)|\Delta|$ est positif. Pour $|\Delta|\gg\gamma$, il domine $\gamma\omega$. Au premier ordre utile, le dipôle suit le champ sans déphasage :

$$\boxed{\alpha\simeq\frac{e^2}{m_e\varepsilon_0(\omega_0^2-\omega^2)}>0}$$

Il n’est pas nécessaire de remplacer $\omega_0+\omega$ par $2\omega_0$ ; cette simplification demanderait, en plus, $|\Delta|\ll\omega_0$.

### Q36
> [!INDICATION]
> Comparer l’énergie de couplage à deux endroits du faisceau qui diffèrent par l’amplitude du champ, mais non par sa fréquence.

#### Solution

À la fréquence choisie, la polarisabilité est pratiquement réelle et positive. Le dipôle s’inverse à chaque demi-période **en même temps que le champ** : le produit $\vec p\cdot\vec E$ garde son signe. Ainsi le couplage $-\vec p\cdot\vec E$ est plus négatif aux endroits de grande amplitude.

Plus précisément, pour le potentiel de la force de gradient, le moment n’est pas permanent. À une variation de champ correspond une variation d’énergie $-\vec p\cdot\mathrm d\vec E$, comme on peut le vérifier avec Q11. L’intégration pour une réponse linéaire donne un potentiel proportionnel à $-\varepsilon_0\alpha E^2/2$. La moyenne de $E^2$ est proportionnelle à l’intensité locale. Le résultat demandé est donc :

$$\boxed{\langle E_{\mathrm{pot}}\rangle=-\eta I(r,z),\qquad \eta>0}$$

> [!METHODE]
> Le signe suffit pour localiser le piège. Une intensité élevée est un puits d’énergie pour ce désaccord rouge ; une poussée uniforme dans le sens du faisceau ne pourrait pas jouer ce rôle.

### Q37
> [!INDICATION]
> À $z$ donné, séparer la hauteur du profil et la fonction qui décrit sa décroissance radiale.

#### Solution

La hauteur sur l’axe est $I(0,z)=I_0[W_0/W(z)]^2$. Le profil normalisé est :

$$\frac{I(r,z)}{I(0,z)}=\exp\left(-\frac{2r^2}{W(z)^2}\right)$$

C’est une demi-gaussienne car la distance $r$ est positive. La tangente est horizontale en $r=0$, puis l’intensité décroît vers zéro, sans s’annuler à distance finie.

```text
I/I(0,z)
    1 │──╮
      │   ╲
      │    ╲
 e⁻²  │     •╲___
    0 └─────┴──────────→ r
      0    W(z)
```

Si l’on trace l’intensité le long d’un diamètre avec une coordonnée **signée**, on complète le dessin par symétrie pour obtenir la gaussienne entière.

### Q38
> [!INDICATION]
> Évaluer le rapport de l’intensité locale à l’intensité sur l’axe lorsque $r$ prend précisément la valeur $W(z)$.

#### Solution

À ce rayon, l’argument de l’exponentielle vaut $-2$. On a donc **$I(W(z),z)=I(0,z)/e^2$**, soit environ $13{,}5\,\%$ de l’intensité axiale **au même $z$**. $W(z)$ est le rayon caractéristique du faisceau ; le diamètre correspondant vaut $2W(z)$. Pour l’amplitude du champ, qui varie comme la racine carrée de l’intensité, ce rayon correspond à une diminution d’un facteur $e$.

### Q39
> [!INDICATION]
> Dans un plan contenant l’axe du laser, porter de part et d’autre de cet axe le rayon défini en Q38. Étudier séparément les deux limites de la racine carrée dans $W(z)$.

#### Solution

Dans le plan $(x,z)$, on trace $x=\pm W(z)$. La largeur minimale est atteinte en $z=0$. Voici les contours à $1/e^2$, non des frontières au-delà desquelles le champ serait nul :

```text
           ╲                       ╱
            ╲_____           _____╱
                  ───────────         +W0
───────────────────────O──────────────────→ z
                  ───────────         −W0
            ╱‾‾‾‾‾           ‾‾‾‾‾╲
           ╱                       ╲
```

- **Près du col**, $|z|\ll L_R$ : $W(z)\simeq W_0[1+z^2/(2L_R^2)]$. La tangente au contour est parallèle à l’axe au col.
- **Loin du col**, $|z|\gg L_R$ : $W(z)\simeq W_0|z|/L_R$. Les contours ont des asymptotes rectilignes et forment en trois dimensions les deux nappes d’un cône asymptotique.

La valeur absolue est importante pour décrire aussi la partie convergente du faisceau à gauche du col.

### Q40
> [!INDICATION]
> Construire un triangle rectangle sur une asymptote du contour supérieur. Que devient son angle si l’on réduit le rayon minimal à longueur d’onde fixée ?

#### Solution

Le rapport du rayon à la distance axiale tend en champ lointain vers $W_0/L_R$. Si $\theta_{\mathrm{div}}$ est l’angle d’une asymptote avec l’axe :

$$\boxed{\tan\theta_{\mathrm{div}}=\frac{W_0}{L_R}=\frac{\lambda}{\pi W_0}}$$

Dans l’approximation paraxiale, la quantité demandée est donc le **demi-angle de divergence**. L’ouverture angulaire totale serait le double. La même dépendance en raison inverse de la taille transverse apparaît en diffraction par une ouverture : une petite ouverture ou un petit col donne un faisceau plus divergent. Il ne faut pas identifier exactement un profil gaussien au motif d’un trou circulaire à bord net.

### Q41
> [!INDICATION]
> Substituer $z=L_R$ dans le rayon puis dans l’intensité sur l’axe. Distinguer une distance comptée depuis le col de la longueur totale d’une zone symétrique.

#### Solution

En $z=L_R$, $W=\sqrt{2}\,W_0$. La section caractéristique, proportionnelle à $W^2$, a doublé. L’intensité axiale $I_0W_0^2/W^2$ est donc devenue $I_0/2$. **$L_R$ est la distance du col à ce plan**, qui marque la transition entre la zone de largeur presque constante et la zone divergente. Il existe un plan symétrique en $z=-L_R$ : la distance entre les deux plans est $2L_R$, et non $L_R$.

### Q42
> [!INDICATION]
> Chercher successivement le maximum d’intensité dans une section puis parmi les sections. Pour la stabilité, regarder comment l’énergie varie lors d’un petit écart.

#### Solution

À $z$ donné, l’intensité est maximale sur l’axe. Sur cet axe elle vaut $I_0/(1+z^2/L_R^2)$, maximale au col. Comme l’énergie est **l’opposé** d’une constante positive fois l’intensité, le point $r=z=0$ est un minimum du potentiel.

On peut préciser la stabilité en développant à l’ordre deux les deux facteurs de $I$. Le terme croisé en $r^2z^2$ ne contribue pas à cet ordre :

$$\langle E_{\mathrm{pot}}\rangle\simeq-\eta I_0+\eta I_0\left(\frac{2r^2}{W_0^2}+\frac{z^2}{L_R^2}\right)$$

Les deux courbures sont positives : la force de gradient est une force de rappel transverse et, lorsque l’on conserve la variation de l’enveloppe, axiale. L’atome suffisamment froid reste dans ce puits de profondeur finie et peut suivre le déplacement lent du foyer. **C’est la pince optique.**

> [!PIEGE]
> La poussée longitudinale de l’onde progressive, calculée à résonance, est négligée dans le modèle de piégeage. Elle est distincte du gradient longitudinal de l’**enveloppe** focalisée. Si l’on traite le faisceau comme rigoureusement cylindrique et néglige tout effet axial, on ne peut conclure qu’au rappel transverse.

### Q43
> [!INDICATION]
> Une lentille transforme une répartition en directions en une répartition de positions dans son plan focal. Utiliser le rayon passant par le centre optique pour faire cette construction.

> [!INDICATION]
> L’angle disponible en Q40 est un demi-angle. Quelle largeur le triangle de construction donne-t-il dans le plan focal ?

#### Solution

Une composante arrivant sous l’angle $\theta$ se focalise à la hauteur où le rayon non dévié passant par le centre optique coupe le plan focal, soit $f'\tan\theta$. Les directions caractéristiques opposées vont donc à deux points symétriques :

```text
                   centre optique        plan focal
                         │                   • +Rf
                         │              ╱    │
                         │         ╱         │
axe ─────────────────────O───────────────────F′────→ z
                         │         ╲         │
                         │              ╲    │
                         │                   • −Rf
                         |<------- f′ ------>|
```

En l’absence de troncature du faisceau par la lentille, l’étalement angulaire est celui du faisceau incident. Avec la convention de rayon de Q38, $R_f=f'\lambda/(\pi W_0)$. D’où le diamètre :

$$\boxed{D_f=\frac{2f'\lambda}{\pi W_0}}$$

Si $f'=W_0$, il reste $2\lambda/\pi$, soit **environ $541\ \mathrm{nm}$**. Négliger la diffraction par la pupille de la lentille ne revient pas à annuler la divergence propre du faisceau gaussien : c’est elle qui donne ici une tache de taille finie.

### Q44
> [!INDICATION]
> Pour distinguer deux sites, comparer une largeur de focalisation et une distance entre centres. Cette comparaison fixe-t-elle aussi le nombre de particules chargées dans le piège ?

#### Solution

Le diamètre caractéristique focalisé est d’environ $0{,}54\ \mathrm{\mu m}$. Il est comparable à une dimension d’atome très excité (Q21) et surtout inférieur aux **séparations de quelques micromètres** utilisées pour l’expérience. Un foyer centré sur un des sites exerce donc une action localisée sur celui-ci ; l’intensité a déjà fortement décru au site voisin.

Dans un échantillon suffisamment dilué, il est ainsi possible de **sélectionner et manipuler un seul atome préparé**. Il s’agit d’une possibilité de résolution et de chargement, non d’une preuve qu’un foyer gaussien contiendrait nécessairement un et un seul atome, quelle que soit la densité.

**III.B — Mesure de l’énergie potentielle d’interaction de van der Waals**

### Q45
> [!INDICATION]
> Identifier deux perturbations indépendantes : l’incertitude sur la distance entre les deux partenaires et l’intervention d’un troisième partenaire.

#### Solution

À basse température, la vitesse d’agitation et l’amplitude d’exploration du piège sont faibles. Par exemple, pour un atome de masse $M=M_{\mathrm{Rb}}/N_A$, la vitesse quadratique sur une direction a pour échelle $\sqrt{k_BT/M}$, soit environ $0{,}070\ \mathrm{m\,s^{-1}}$ à $50\ \mathrm{\mu K}$. Refroidir permet de garder les atomes dans le piège et de limiter la dispersion de $d$. C’est important pour une énergie très sensible à la distance.

La basse pression, elle, augmente le temps entre rencontres avec les molécules du gaz résiduel. Une collision pourrait modifier le mouvement, désexciter ou ioniser l’atome de Rydberg peu lié. **Le froid assure la localisation ; le vide assure l’isolement de la paire** pendant la mesure.

### Q46
> [!INDICATION]
> Identifier la grandeur effectivement portée en ordonnée. Transformer la loi de Q14 en un critère qui ne nécessite pas de connaître $A$ à l’avance.

> [!INDICATION]
> Une erreur relative sur la distance est amplifiée lorsqu’on élève la distance à une puissance. En tenir compte avant de juger un écart à la théorie.

#### Solution

L’ordonnée est une fréquence exprimée en MHz. Le facteur $h$ convertit une fréquence en énergie mais ne modifie pas l’exposant en distance. Pour un nombre quantique donné, comparons les modules et notons $Y=|U|/h$. La prédiction est :

$$\boxed{Y(d)=\frac{A_n/h}{d^6}}$$

En unités fixées, $\ln Y$ doit donc décroître linéairement avec $\ln d$, avec une pente de **$-6$**. On peut aussi former, pour chaque point d’une série, $Yd^6$ : toutes les estimations doivent être compatibles. Une distance multipliée par deux produit une diminution de $Y$ d’un facteur $64$, non d’un facteur six. Le coefficient $A_n$ peut changer d’une série à l’autre.

La légende précise que les bandes correspondent à $5\,\%$ d’incertitude sur $d$. Comme $\mathrm dY/Y=-6\,\mathrm dd/d$ pour la prédiction, cela représente au premier ordre environ $30\,\%$ sur $Y$ en valeur relative. **L’accord recherché est celui des points avec la loi en $d^{-6}$ dans ces incertitudes.** L’extrait ne conserve pas les points ni les traits et ne permet pas d’en attester l’ajustement.

Enfin, une ordonnée logarithmique positive ne représente pas directement une énergie négative. Si elle représente le module du déplacement d’énergie, l’accord en distance est possible sans renseignement sur le signe. Si on la lisait au contraire comme une énergie signée positive par rapport à l’infini, elle ne confirmerait pas l’attraction du modèle de Q14.

### Q47
> [!INDICATION]
> Pour la tendance physique, raisonner à séparation constante. Pour l’exposant, chercher une comparaison qui élimine l’effet de la distance.

> [!INDICATION]
> Deux valeurs de $n$ suffisent toujours à définir un exposant entre deux coefficients positifs. Que permet de vérifier la troisième série ?

#### Solution

Plus $n$ est élevé, plus la taille du nuage et les décalages de charge possibles sont grands. Les niveaux voisins se rapprochent en énergie et le nuage se déforme facilement. Ainsi, à même distance, **le couplage est plus fort : c’est $|U|$ qui augmente**. Ce raisonnement ne fixe pas à lui seul un exposant.

Voici deux façons équivalentes de faire le test graphique :

- **En exploitant chaque série à sa propre distance :** estimer $A_n/h=Yd^6$ pour $n=53$, $62$ et $82$. Si $A_n$ suit une puissance unique, les trois points $(\ln n,\ln A_n)$ doivent être alignés dans les incertitudes. On compare notamment $\ln(A_{62}/A_{53})/\ln(62/53)$ et $\ln(A_{82}/A_{62})/\ln(82/62)$.
- **À ordonnée commune $Y$ :** lire sur les trois droites les distances $d_n$ qui donnent le même module d’énergie. Alors $A_{n_j}/A_{n_i}=(d_{n_j}/d_{n_i})^6$. Cela permet de mener le même test sans extrapoler toutes les séries à une distance commune.

Des exposants significativement différents excluraient la puissance unique ; des exposants compatibles la rendraient admissible **sur la plage testée**, sans la prouver pour tout $n$. Les labels et graduations disponibles ne fournissent pas les couples $(d,Y)$ : **le verdict expérimental sur cette puissance ne peut pas être extrait de la transcription**.

## Bilan

Trois distinctions permettent de réutiliser la démarche :

- **Valeur moyenne et corrélation.** La moyenne d’un dipôle peut s’annuler alors que celle d’un produit de dipôles ne s’annule pas. La force d’interaction ne se calcule pas en remplaçant d’abord tous les moments par leurs moyennes.
- **Absorption et confinement.** La partie dissipative de la réponse de l’électron produit absorption et poussée longitudinale. Loin de la résonance, la partie en phase permet de relier le potentiel à l’intensité locale : c’est son gradient qui piège.
- **Loi prédite et loi mesurée.** Il faut préciser la référence d’énergie, le signe ou le module, l’exposant en distance et le paramètre que l’on maintient fixe. Une pente en distance ne donne pas un exposant en nombre quantique.

Pour reprendre le sujet sans indications, trois bons exercices sont de retrouver $d^{-7}$ en expliquant chaque facteur, de calculer la poussée résonante à la fois par Lorentz et par bilan de photons, et de proposer un test de puissance en $n$ avec seulement trois séries expérimentales.
