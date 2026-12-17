# X PC — Physique A 2016 · Corrigé guidé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | GPT-6.2 Sol | ultra · standard | non renseignée | — |

## Présentation du sujet

Le problème « Miroir à atomes » s’appuie sur l’article « L’atome devant son miroir ». Il compte 35 questions en quatre parties. Les Q1 à Q5 construisent l’onde évanescente à partir de la réflexion totale. Les Q6 à Q16 expliquent comment le champ repousse les atomes et dans quelles conditions ceux-ci rebondissent. Les Q17 à Q27 étudient l’attraction par la surface, la barrière effective et l’effet tunnel. Les Q28 à Q35 montrent comment les interférences lumineuses produisent un réseau pour les ondes de matière.

L’épreuve dure quatre heures sans calculatrice et demande un seul chiffre significatif pour les applications numériques. Le sujet prévoit 25 à 30 minutes de lecture. Pendant cette lecture, repérer les ordres de grandeur, les légendes et les lignes auxquelles renvoient les questions. Les Q1 à Q5, les bilans des Q10 à Q16 et les calculs d’interférence des Q28 à Q32 offrent plusieurs points d’entrée. Les Q23 et Q27 demandent davantage de temps, car elles relient une analyse locale ou globale de la courbe à une conclusion physique. Les schémas ci-dessous sont construits à partir des lois et des données lisibles dans le texte et ses légendes.

## I — Onde évanescente

**Rappel de cours.** Sur une interface plane, raccorder la phase parallèlement au dioptre fixe la composante tangentielle du vecteur d’onde. La relation de dispersion dans chaque milieu détermine sa composante normale. Cette démarche complète la construction de Snell-Descartes par une description du champ transmis.

### Q1

> [!INDICATION]
> Repérer le milieu d’où vient le rayon et mesurer les deux angles depuis la même normale.

> [!INDICATION]
> Dans la loi de Snell-Descartes, pousser l’angle réfracté jusqu’à la limite d’un rayon qui longe le dioptre.

#### Solution

Le faisceau vient du prisme. L’angle d’incidence $i$ et l’angle de réfraction $r$ sont mesurés depuis la normale à l’interface. La loi de Snell-Descartes, avec un indice unité dans le vide, donne

$$\sin r=n\sin i$$

```text
                                  ↑ normale
                vide              │       /  rayon réfracté si i < iℓ
                                  │    /
     ─────────────────────────────●────────────────── interface
                              /   │   \
                   incident ↗   i │    ↘ réfléchi
                prisme            │
```

À la limite, le rayon réfracté serait tangent à la surface. L’angle limite vaut $i_\ell=\arcsin(1/n)$. Au-delà, il n’existe plus de rayon réfracté propagatif et la réflexion est totale.

$$\boxed{i>i_\ell}$$

Pour $n=2$, l’angle limite est **30°**.

> [!METHODE]
> Pour qu’une direction de propagation réelle existe, le sinus calculé par la loi de réfraction doit être au plus égal à un. Au seuil, l’onde transmise limite longe l’interface et le flux normal s’annule. La décroissance exponentielle apparaît strictement au-delà du seuil.

### Q2

> [!INDICATION]
> Écrire la phase des ondes sur le plan $z=0$. Demander à quelles conditions les relations de raccordement peuvent tenir en chaque point.

#### Solution

On choisit $z>0$ dans le vide et une dépendance complexe en $\exp[i(k_xx+k_zz-\omega t)]$ pour l’onde incidente. À l’interface plane, les conditions de raccordement doivent être satisfaites pour tout $x$ et tout $t$. Les phases de l’onde incidente, de l’onde réfléchie et du champ dans le vide doivent donc avoir la même dépendance tangentielle et temporelle. En particulier,

$$\boxed{k'_x=k_x}$$

> [!METHODE]
> Retrouver le raccordement en dérivant les phases selon une direction de l’interface. Une interface immobile impose aussi une pulsation commune. La dépendance selon la normale relève de la dispersion propre à chaque milieu.

### Q3

> [!INDICATION]
> Projeter le vecteur d’onde incident sur le plan de l’interface et utiliser la relation de dispersion du milieu extérieur.

#### Solution

Avec $k=n\omega/c$ la norme du vecteur d’onde incident, la composante tangentielle vaut $k_x=k\sin i$. La dispersion dans le vide impose

$$(k'_x)^2+(k'_z)^2=\frac{\omega^2}{c^2}$$

Le remplacement de $k'_x$ par $k\sin i$ donne

$$\boxed{(k'_z)^2=k^2\left(\frac{1}{n^2}-\sin^2 i\right)}$$

> [!PIEGE]
> Dans la dispersion, le carré complexe de la composante normale conserve son signe. Employer son module carré empêcherait de décrire la branche évanescente. Le nombre d’onde de référence dans le vide vaut $k/n$.

### Q4

> [!INDICATION]
> Examiner le signe du carré de la composante normale. Tester les deux racines en regardant le comportement du champ loin du prisme.

#### Solution

Le carré de $k'_z$ est négatif si $n\sin i>1$. On retrouve le domaine de réflexion totale. Avec la convention de Q2, on choisit la racine imaginaire de partie imaginaire positive pour que le champ reste borné lorsque $z$ tend vers l’infini.

$$k'_z=i\frac{\omega}{c}\sqrt{n^2\sin^2 i-1}$$

Le champ décroît en $\exp(-z/\ell)$. En notant $\lambda$ la longueur d’onde dans le vide, on obtient

$$\boxed{\ell=\frac{\lambda}{2\pi\sqrt{n^2\sin^2 i-1}}}$$

> [!METHODE]
> Le signe à retenir se lit directement dans l’exponentielle. Avec $k'_z=i\kappa$, le facteur spatial selon la normale est $e^{-\kappa z}$. Si la convention de phase change, le signe de la racine change et le profil physique reste décroissant.

### Q5

> [!INDICATION]
> Étudier le dénominateur de la longueur obtenue en Q4 à chacune des deux extrémités du domaine des incidences évanescentes.

#### Solution

Sur le domaine évanescent, $\sin i$ croît et $\ell$ décroît. La courbe part d’une asymptote verticale en $i_\ell$. Elle atteint sa valeur minimale en incidence rasante, à tangente horizontale.

$$\ell_{\min}=\frac{\lambda}{2\pi\sqrt{n^2-1}}$$

```text
     ℓ ↑     ╎╲
       │     ╎ ╲
       │     ╎  ╲___
       │     ╎      ──●
       └─────┴────────┴──→ i
             iℓ       π/2
```

Pour un indice de l’ordre de l’unité et une incidence suffisamment éloignée du seuil pour que la racine au dénominateur soit de l’ordre de l’unité, les lignes 34–37 donnent bien **une longueur de décroissance de l’ordre de $\lambda/(2\pi)$, soit $10^2\ \mathrm{nm}$**.

> [!METHODE]
> Près du seuil, développer $n^2\sin^2 i-1$ au premier ordre en $i-i_\ell$. Cela donne une divergence en $(i-i_\ell)^{-1/2}$. Une estimation à partir de $\lambda/(2\pi)$ est donc sensible au réglage de l’angle au voisinage du seuil.

## II — Rebond des atomes

**Rappel de cours.** En régime forcé, l’oscillateur répond à la fréquence du laser. Dans l’approximation d’un champ peu variable à l’échelle atomique, le potentiel dipolaire suit le carré de l’amplitude du champ. Le mouvement normal se traite ensuite comme un problème d’énergie à une dimension, puisque le potentiel est invariant dans le plan du miroir.

### Q6

> [!INDICATION]
> Appliquer le principe fondamental de la dynamique à l’électron en présence du rappel du noyau et du champ extérieur.

> [!INDICATION]
> Chercher le déplacement forcé sous forme harmonique. Former ensuite le moment dipolaire des deux charges.

#### Solution

On note $m_e$ la masse de l’électron, désignée par $m$ dans l’appendice. En négligeant l’amortissement, le mouvement relatif au noyau satisfait

$$m_e\ddot{\vec r}+m_e\omega_0^2\vec r=-e\vec E_0\cos(\omega t)$$

En régime forcé et hors résonance, la solution harmonique est

$$\vec r(t)=-\frac{e\vec E_0\cos(\omega t)}{m_e(\omega_0^2-\omega^2)}$$

Le dipôle de l’ensemble noyau-électron est $\vec p=-e\vec r$. En l’identifiant à $\varepsilon_0\alpha\vec E$, on trouve

$$\boxed{\alpha(\omega)=\frac{e^2}{\varepsilon_0m_e(\omega_0^2-\omega^2)}}$$

Le rapport $p/(\varepsilon_0 E)$ a l’unité **$\mathrm{m^3}$** puisque $p$ s’exprime en $\mathrm{C\,m}$ et $\varepsilon_0 E$ en $\mathrm{C\,m^{-2}}$.

> [!METHODE]
> Un calcul en régime forcé consiste ici à substituer un déplacement proportionnel à $\cos(\omega t)$. L’accélération multiplie ce déplacement par $-\omega^2$. La réponse change de signe à la résonance, où le modèle sans amortissement perd sa solution forcée harmonique bornée.

### Q7

> [!INDICATION]
> Partir de l’énergie d’interaction d’un dipôle de moment instantané donné, puis introduire la réponse harmonique de Q6 avant de moyenner.

#### Solution

Le terme d’interaction d’un dipôle instantané avec le champ est $-\vec p(t)\cdot\vec E(t)$. En utilisant le régime forcé de Q6, on obtient

$$-\vec p(t)\cdot\vec E(t)=-\varepsilon_0\alpha|\vec E_0|^2\cos^2(\omega t)$$

La moyenne temporelle de $\cos^2(\omega t)$ sur une période vaut $1/2$. Le terme moyen est donc celui de la ligne 234.

$$\boxed{U=-\frac12\varepsilon_0\alpha|\vec E_0|^2}$$

Pour la force mécanique, la dérivée spatiale s’effectue à moment dipolaire fixé, puis on substitue le dipôle induit. Avec le champ crête $\vec E_0$ de l’appendice, cette procédure donne un potentiel mécanique $-\varepsilon_0\alpha|\vec E_0|^2/4$. La suite utilise le profil spatial et la hauteur $U_0$ donnés par le sujet.

Pour voir le facteur mécanique, les deux charges subissent des champs évalués en des positions légèrement différentes. Leur résultante selon $z$, au premier ordre en leur séparation, est $\sum_a p_a\partial_z E_a$, en sommant sur les composantes cartésiennes $a$. En insérant le dipôle induit puis en moyennant, on trouve

$$\overline F_z=\frac{\varepsilon_0\alpha}{4}\partial_z|\vec E_0|^2$$

La moyenne demandée en Q7 porte sur le couplage instantané de l’appendice. La force s’obtient en dérivant le champ dans le couplage avant de substituer la réponse du dipôle.

### Q8

> [!INDICATION]
> Déduire de la fréquence du laser le signe de la polarisabilité. Examiner comment varie l’énergie lorsque l’atome s’éloigne du prisme.

#### Solution

Au-dessus de la résonance, $\alpha<0$ et l’énergie potentielle est positive et proportionnelle à $|\vec E_0|^2$. Cette quantité diminue lorsque $z$ augmente. On en déduit

$$\boxed{F_z=-\frac{\mathrm dU}{\mathrm dz}}$$

La dérivée est négative, donc **l’atome est repoussé vers le vide** dans le modèle dipolaire des lignes 39–44.

> [!PIEGE]
> Une polarisabilité négative correspond à un dipôle en opposition de phase. C’est le gradient du carré de l’amplitude qui fixe la direction de la force moyenne. Le déphasage seul ne donne cette direction qu’une fois le profil spatial connu.

### Q9

> [!INDICATION]
> Distinguer la décroissance de l’amplitude du champ et celle de la grandeur qui détermine le potentiel.

#### Solution

La valeur du champ à la surface est multipliée par $\exp(-z/\ell)$ à la distance $z$. L’énergie dépend du carré du champ, d’où

$$\boxed{U(z)=U_0\exp(-2z/\ell)}$$

Pour $z\geq 0$ et $\alpha<0$, cette barrière croît à mesure que l’atome approche de la face et atteint **$U_0$ à la surface**. Sa longueur de décroissance est $\ell/2$.

> [!METHODE]
> Dans une expérience, préciser à quelle grandeur on applique une longueur de décroissance. À une distance $\ell$, le champ est réduit d’un facteur $e$ et l’énergie potentielle d’un facteur $e^2$.

### Q10

> [!INDICATION]
> Identifier la composante de vitesse qui reste constante. Chercher à quelle distance la composante restante peut s’annuler.

#### Solution

Le potentiel de la figure 2 à gauche est invariant par translation le long du miroir. La vitesse tangentielle est conservée et l’énergie normale incidente $E_{c,z}$ vérifie, à proximité de la surface,

$$\frac12m_{\mathrm{Rb}}\dot z^2+U(z)=E_{c,z}$$

La variation d’énergie de pesanteur sur une distance $\ell$ vaut de l’ordre de $10^{-31}\ \mathrm J$, négligeable devant la hauteur de barrière indiquée. Si $0<E_{c,z}<U_0$, la composante normale de la vitesse s’annule en

$$\boxed{z_t=\frac{\ell}{2}\ln\!\left(\frac{U_0}{E_{c,z}}\right)}$$

À cette distance positive, la force est dirigée vers les $z$ croissants. **L’atome repart vers le vide**. Pour l’arrivée verticale décrite dans l’article, l’énergie normale est toute l’énergie cinétique incidente.

> [!METHODE]
> Sur un graphe de potentiel, délimiter la région accessible en traçant la droite d’énergie normale. En arrivant du vide, l’atome atteint la frontière de cette région. La force en ce point détermine dans quel sens il repart.

### Q11

> [!INDICATION]
> Passer de la masse d’une mole de rubidium à celle d’un atome. Identifier l’énergie de la ligne 53 à une énergie cinétique.

#### Solution

La masse d’un atome de rubidium vaut

$$m_{\mathrm{Rb}}=\frac{M}{N_A}$$

Elle est de l’ordre de $10^{-25}\ \mathrm{kg}$ avec les données du sujet. Pour une énergie cinétique égale à $U_0$, la vitesse vaut

$$v_*=\sqrt{\frac{2U_0}{m_{\mathrm{Rb}}}}$$

Avec $U_0\simeq 10^{-25}\ \mathrm J$, **$v_*\simeq 1\ \mathrm{m\,s^{-1}}$**, en accord avec les lignes 53–55.

### Q12

> [!INDICATION]
> Utiliser l’équipartition de l’énergie pour les trois composantes de la vitesse d’un atome libre.

#### Solution

L’équipartition pour un gaz classique à température $T$ donne une énergie cinétique moyenne de $3k_BT/2$ par atome. La vitesse quadratique moyenne est donc

$$v_{\rm rms}=\sqrt{\frac{3k_BT}{m_{\mathrm{Rb}}}}$$

À température ambiante, avec $T\simeq 3\times 10^2\ \mathrm K$, **$v_{\rm rms}\simeq 3\times10^2\ \mathrm{m\,s^{-1}}$**, conformément aux lignes 55–57.

> [!PIEGE]
> La moyenne du vecteur vitesse peut être nulle à température non nulle. Pour chiffrer l’agitation, prendre une grandeur positive telle que la racine de la moyenne de $v^2$.

### Q13

> [!INDICATION]
> Mesurer l’angle entre la trajectoire incidente et le plan du miroir. Projeter la vitesse sur la verticale et appliquer le critère de Q10.

#### Solution

Si $\beta$ est l’angle entre la vitesse et le plan du miroir, la composante normale incidente en valeur absolue vaut $v\sin\beta$. La condition de rebond de Q10 devient

$$\boxed{\sin\beta<\frac{v_*}{v}}$$

À la vitesse thermique ambiante, l’angle maximal est $\arcsin(v_*/v)$. Les expressions littérales des Q11 et Q12 donnent **environ $5\times10^{-3}\ \mathrm{rad}$, soit $0{,}3^\circ$**, par rapport au plan. L’autre possibilité est de refroidir les atomes puis de limiter leur hauteur de chute, de manière à rester sous le seuil normal même pour une arrivée presque perpendiculaire.

> [!METHODE]
> Pour un angle mesuré à la normale, l’incidence correspondante est proche de $90^\circ$. Pour un angle mesuré au plan, elle est proche de zéro. Écrire la projection avant de faire l’approximation de petit angle et conserver les expressions littérales jusqu’à la conversion finale.

### Q14

> [!INDICATION]
> Remplacer le nuage par une sphère uniforme. Pour l’air, convertir l’équation du gaz parfait en une relation entre pression et nombre de molécules par unité de volume.

#### Solution

Pour $N$ atomes dans une sphère de diamètre $D$, la densité volumique moyenne est

$$n_{\text{piège}}=\frac{6N}{\pi D^3}$$

Avec $N=10^8$ et $D=1\ \mathrm{mm}$, **$n_{\text{piège}}\simeq 2\times 10^{17}\ \mathrm{m^{-3}}$**. Pour l’air ambiant supposé parfait,

$$n_{\rm air}=\frac{P_{\rm air}}{k_BT_{\rm air}}$$

À $P_{\rm air}\simeq10^5\ \mathrm{Pa}$ et $T_{\rm air}\simeq3\times10^2\ \mathrm K$, **$n_{\rm air}\simeq 3\times10^{25}\ \mathrm{m^{-3}}$**. Le nuage est environ huit ordres de grandeur moins dense que l’air.

> [!PIEGE]
> La donnée d’un millimètre est le diamètre du nuage. Dans le calcul pour l’air, la quantité obtenue avec $k_B$ est un nombre de molécules par volume. Avec la constante des gaz parfaits, il faudrait encore convertir les moles en molécules.

### Q15

> [!INDICATION]
> Associer à la densité du nuage sa température en kelvins, puis examiner ce que provoquerait une rencontre avec une molécule de gaz résiduel.

#### Solution

Dans le modèle du gaz parfait, la pression associée au nuage à $T\simeq 10\ \mu\mathrm K$ vaut

$$P_{\text{piège}}=n_{\text{piège}}k_BT$$

On obtient **$P_{\text{piège}}\simeq 2\times10^{-11}\ \mathrm{Pa}$**. Une enceinte à vide poussé est nécessaire pour qu’un atome ait une faible probabilité de collision avec le gaz résiduel pendant le piégeage et le rebond. La pression calculée est celle du gaz froid de rubidium.

La contrainte porte sur le nombre moyen de collisions pendant la durée utile $\tau$. Si $n_{\rm rés}$ est la densité de gaz résiduel, $\sigma$ une section efficace et $v_{\rm rel}$ une vitesse relative typique, ce nombre s’estime par $n_{\rm rés}\sigma v_{\rm rel}\tau$. La pression admissible de ce gaz dépend de ces paramètres. La pression du nuage fournit seulement son échelle cinétique propre.

### Q16

> [!INDICATION]
> Comparer les énergies d’un atome au lâcher et juste avant l’entrée dans la zone du miroir. Estimer aussi l’agitation verticale au départ.

#### Solution

En prenant une vitesse verticale initiale négligeable, la conservation de l’énergie pendant la chute libre sur une hauteur $h$ donne

$$v_{\rm chute}=\sqrt{2gh}$$

Pour $h\simeq 1\ \mathrm{cm}$, **$v_{\rm chute}\simeq0{,}4\ \mathrm{m\,s^{-1}}$**, cohérent avec l’estimation de $0{,}5\ \mathrm{m\,s^{-1}}$ de l’article. La vitesse thermique initiale selon la verticale, $\sqrt{k_BT/m_{\mathrm{Rb}}}$, est de l’ordre de $3\times10^{-2}\ \mathrm{m\,s^{-1}}$ à $10\ \mu\mathrm K$.

> [!METHODE]
> Le centimètre fixe l’énergie acquise pendant la chute. La température fixe la dispersion autour de cette énergie. Comparer une composante thermique à la vitesse de chute justifie de prendre une vitesse verticale initiale nulle pour l’estimation centrale.

## III — Interaction d’un atome avec une surface diélectrique

**Rappel de cours.** Le principe de superposition permet de reconstruire le champ d’un dipôle à partir de ses charges. Pour étudier le potentiel résultant près de la paroi, son signe, ses limites et ses extrema donnent l’essentiel du portrait. Dans un domaine où le potentiel est supérieur à l’énergie, le mouvement classique est interdit et l’onde de matière peut être évanescente.

### Q17

> [!INDICATION]
> Superposer les champs coulombiens des deux charges. Utiliser les symétries pour déterminer la direction du champ sur l’axe et dans le plan médiateur.

#### Solution

Un dipôle est représenté par deux charges opposées voisines. Le moment dipolaire pointe de la charge négative vers la charge positive. Les lignes de champ sortent de la charge positive et entrent dans la charge négative, avec symétrie de révolution autour de l’axe des charges.

```text
                   .──────→──────.
                ↗                   ↘
     ←─────── (+q) ───────→─────── (−q) ←───────
                ↘                   ↗
                   '──────→──────'
```

Dans le plan médiateur, les composantes des deux champs perpendiculaires à l’axe se compensent et les composantes axiales s’additionnent. **Le champ y est opposé au moment dipolaire**.

> [!METHODE]
> Une ligne de champ est tangente au champ en chaque point. Dessiner les flèches avant les courbes facilite le tracé. Dans le plan médiateur, vérifier par superposition la direction qui servira ensuite pour interpréter le champ du dipôle image.

### Q18

> [!INDICATION]
> Placer le dipôle et son image, puis repérer où se trouve le premier par rapport à l’axe du second.

> [!INDICATION]
> Dans le plan médiateur, projeter les champs des deux charges sur l’axe du dipôle. En déduire la loi de distance du couplage.

#### Solution

Le dipôle réel parallèle à la paroi est dans le plan médiateur de son image. L’image a un moment opposé à celui du dipôle réel. D’après Q17, son champ au niveau du dipôle réel est donc parallèle au moment de celui-ci.

Si les charges du dipôle image sont séparées d’une distance $d$, le champ dans son plan médiateur à une distance $r$ du centre est proportionnel à $d/(r^2+d^2/4)^{3/2}$ par projection des deux champs coulombiens. À l’ordre dipolaire, il décroît donc en $1/r^3$. Ici la distance entre le dipôle et son image vaut $2z$. Le couplage $-\vec p\cdot\vec E_{\rm image}$ est négatif et proportionnel à $-1/z^3$.

L’énergie due à la polarisation linéaire de la paroi est la moitié de ce couplage, car le champ image croît linéairement pendant l’établissement du dipôle. Le facteur change le coefficient, et le modèle donne

$$\boxed{U_{\rm vdW}(z)=-\frac{A}{z^3}}$$

L’énergie décroît lorsque le dipôle approche de la paroi. **La force est attractive**. Pour un dipôle fluctuant, le champ image suit le moment instantané dans l’approximation de Q19. Le couplage est quadratique en ce moment et subsiste en moyenne.

On peut également retrouver le signe par un bilan des forces. À la position du dipôle réel, si l’image est tenue fixe, son champ parallèle au dipôle réel devient plus faible lorsque le dipôle s’en éloigne. La résultante normale est alors dirigée vers l’image. Cette méthode évite de différencier une énergie à deux dipôles en déplaçant simultanément le dipôle et son image.

### Q19

> [!INDICATION]
> Comparer un temps de propagation du champ et la durée sur laquelle le dipôle change sensiblement.

#### Solution

La perturbation électromagnétique se propage à la vitesse $c$ dans le vide. Un aller-retour entre l’atome et la paroi dure de l’ordre de $2z/c$. On peut assimiler le dipôle à un dipôle instantanément figé si cette durée est petite devant le temps caractéristique de fluctuation $\nu^{-1}$.

$$\frac{2z}{c}\ll\frac{1}{\nu}$$

On retrouve, à un facteur géométrique près, **la condition $z\ll\lambda_{\rm opt}$**, avec $\lambda_{\rm opt}=c/\nu$.

> [!METHODE]
> Une approximation quasi statique compare une durée de propagation à un temps de variation des sources. Pour une fluctuation optique, le rapport est de l’ordre de $z/\lambda_{\rm opt}$, avec un facteur $2\pi$ si l’on mesure le retard en radians de phase.

### Q20

> [!INDICATION]
> Rapporter les distances caractéristiques des lignes 83–86 et 119–121 à une échelle optique donnée par le sujet.

#### Solution

La longueur d’onde du laser, proche d’une résonance, fournit l’échelle optique. Avec $z$ de l’ordre de $10^2\ \mathrm{nm}$ aux lignes 83–86 et $\lambda\simeq 780\ \mathrm{nm}$, le rapport $z/\lambda$ est de l’ordre de **$0{,}1$**. Au sommet mentionné aux lignes 119–121, il est d’environ **$0{,}06$**. La distance est bien inférieure à la longueur d’onde au sens de l’ordre de grandeur du texte. La séparation d’échelles reste modeste pour une approximation quantitative sans retard.

Les deux distances ont des rôles différents. La centaine de nanomètres est l’échelle annoncée pour les approches dans la zone évanescente. Les cinquante nanomètres localisent le sommet du potentiel total décrit par le texte. L’argument de retard devient plus favorable en se rapprochant de la paroi.

### Q21

> [!INDICATION]
> Relier le signe du terme de van der Waals au sens de la force. À chaque extrémité du domaine, identifier le terme qui domine.

#### Solution

L’attraction de van der Waals correspond à **$A>0$**. On définit

$$V(z)=U_0e^{-2z/\ell}-\frac{A}{z^3}$$

À courte distance, le terme dipolaire tend vers $U_0$ et le terme attractif diverge. À grande distance, l’exponentielle décroît plus vite que l’inverse du cube. Dans le modèle,

$$\lim_{z\to0^+}V(z)=-\infty$$

$$V(z)\underset{z\to+\infty}{\sim}-\frac{A}{z^3}$$

**Le potentiel tend vers zéro par valeurs négatives à grande distance.**

> [!PIEGE]
> Un potentiel négatif ne suffit pas à caractériser une attraction. Ici le signe se vérifie avec $F_z=-\mathrm dU_{\rm vdW}/\mathrm dz$, qui donne une force dirigée vers les $z$ décroissants pour $A>0$. La divergence à la paroi est celle du modèle en inverse du cube.

### Q22

> [!INDICATION]
> Trouver la dimension de $A$ à partir du terme de potentiel, puis choisir des unités naturelles de distance et d’énergie.

#### Solution

$A$ a la dimension du produit d’une énergie par une longueur au cube. On peut donc choisir

$$\boxed{\delta=\frac{A}{U_0\ell^3}}$$

Pour $x=z/\ell$, le potentiel réduit devient

$$\frac{V(z)}{U_0}=e^{-2x}-\frac{\delta}{x^3}$$

> [!METHODE]
> À $z=\ell$, $\delta$ mesure le rapport entre $|U_{\rm vdW}|$ et la hauteur de référence $U_0$. Choisir cette échelle fait apparaître un seul paramètre dans le problème de forme. La normalisation du potentiel n’influence ni l’abscisse réduite des extrema ni leur nature.

### Q23

> [!INDICATION]
> Étudier le signe de la dérivée du potentiel réduit pour déterminer où la courbe monte et où elle descend.

> [!INDICATION]
> Isoler $\delta$ dans l’équation stationnaire. Étudier la fonction restante, puis utiliser la position du sommet indiquée dans l’article.

#### Solution

On note $u(x)=V(\ell x)/U_0$. Sa dérivée se met sous la forme

$$u'(x)=\frac{3}{x^4}\left(\delta-\frac{2}{3}x^4e^{-2x}\right)$$

La fonction $(2/3)x^4e^{-2x}$ croît jusqu’à $x=2$ puis décroît vers zéro. Son maximum vaut $(32/3)e^{-4}$. Pour $\delta\gg 1$, $u'>0$ partout. Pour $\delta\ll1$, il y a deux points stationnaires, un maximum près de la surface puis un minimum à plus grande distance. En un point stationnaire, l’expression du potentiel se réduit à

$$u(x)=e^{-2x}(1-2x/3)$$

Le maximum est positif dans la limite de faible $\delta$ et le minimum est négatif.

```text
     δ ≫ 1                        δ ≪ 1
       V/U₀ ↑                       V/U₀ ↑
            │                            │    /\  maximum
       0 ───┼──────────────→ x      0 ───┼───/──\────────────────→ x
            │         ____               │  /    \_____  ______
            │     ___/                   │ /           \/ minimum
            │ ___/                       │/
            │/
```

Avec $z_*\simeq50\ \mathrm{nm}$ pour le maximum et $\ell$ de l’ordre de $10^2\ \mathrm{nm}$, la condition stationnaire donne $\delta$ de l’ordre de $10^{-2}$. **La figure 2 à droite relève du régime de faible $\delta$**, comme l’indique aussi l’existence d’une barrière positive.

Pour détailler le tracé de la seconde courbe, la quantité $(2/3)x^4e^{-2x}$ part de zéro, franchit le niveau $\delta$ une première fois et le franchit à nouveau en redescendant. Le signe de $u'$ passe donc de positif à négatif, puis redevient positif. La remontée finale vers zéro est imposée par la queue attractive, même lorsque le potentiel près du sommet est principalement répulsif. Si $\delta$ est très petit, la première intersection est près de zéro et la seconde est rejetée loin du prisme.

### Q24

> [!INDICATION]
> Écrire séparément la conservation de l’énergie et la condition géométrique au sommet de la barrière. Estimer la contribution de la pesanteur à cet endroit.

#### Solution

Au seuil classique, l’énergie d’un atome lâché sans vitesse de l’altitude $h$ coïncide avec le sommet de la barrière. Le potentiel de surface à l’altitude initiale est négligeable. Au sommet, $z_*\ll h$, ce qui permet de négliger $m_{\mathrm{Rb}}gz_*$ devant $m_{\mathrm{Rb}}gh$. Le poids est également négligeable devant les forces de surface caractéristiques, d’échelle $U_0/\ell$. Les équations pour $A$ et pour l’abscisse $z_*$ du maximum sont

$$\boxed{U_0e^{-2z_*/\ell}-\frac{A}{z_*^3}=m_{\mathrm{Rb}}gh}$$

$$\boxed{-\frac{2U_0}{\ell}e^{-2z_*/\ell}+\frac{3A}{z_*^4}=0}$$

> [!METHODE]
> Au seuil, il y a deux informations indépendantes. La conservation de l’énergie fixe la valeur de la barrière et l’annulation de la dérivée fixe sa position. Dans un bilan complet, la gravité ajoute $m_{\mathrm{Rb}}gz$ au potentiel. Sur l’échelle de la chute elle fournit l’énergie incidente, et sur l’échelle nanométrique sa variation est négligeable.

### Q25

> [!INDICATION]
> Comparer la dispersion optique de Q3 à ce que donne l’équation de Schrödinger stationnaire quand l’énergie est sous le potentiel.

#### Solution

Dans un domaine de potentiel constant $V>E_c$, l’équation de Schrödinger stationnaire impose un carré de nombre d’onde négatif.

$$k_{\rm at}^2=\frac{2m_{\mathrm{Rb}}(E_c-V)}{\hbar^2}$$

L’onde a donc une composante évanescente, comme le champ de la partie I dans le vide en réflexion totale. La décroissance de l’amplitude s’accompagne d’une décroissance du carré du module deux fois plus rapide dans l’exposant. **Une région interdite de largeur finie permet une transmission**, analogue à la réflexion totale frustrée si l’on place un deuxième milieu réfringent au-delà d’une mince lame de vide.

> [!METHODE]
> Distinguer la décroissance de l’onde de la mesure d’un flux. En réflexion totale sur un milieu extérieur semi-infini, le champ évanescent existe mais ne transporte pas de puissance moyenne normale. Avec un milieu propagatif de l’autre côté d’une couche finie, les conditions de raccordement autorisent un flux transmis.

### Q26

> [!INDICATION]
> Tracer une horizontale au niveau de l’énergie incidente. Utiliser ses intersections avec la courbe pour délimiter la zone à remplacer.

#### Solution

Pour une énergie positive $E_c<V_{\max}$, les deux intersections $z_1<z_2$ de la droite d’énergie avec le voisinage du sommet délimitent la zone classiquement interdite. On remplace le sommet arrondi dans cet intervalle par un rectangle de hauteur $V_{\max}$.

```text
     V ↑             ┌───────────┐  Vmax du rectangle
       │             │    ╭─╮    │
       │             │  ╭─╯ ╰─╮  │  potentiel arrondi
    Ec │─────────────●─╯       ╰─●─────────────
       │           ╭─╯           ╰─╮
       └─────────────┬───────────┬────────────→ z
                     z₁          z₂
```

La largeur utilisée est **$a=z_2-z_1$** et la hauteur au-dessus de l’énergie incidente est **$V_{\max}-E_c$**. Le rectangle conserve l’étendue de la région interdite et surestime la hauteur du profil à l’intérieur.

L’atome arrivant du vide va d’abord vers les $z$ décroissants. Son point de rebroussement classique est donc $z_2$. Le point $z_1$ borne la région interdite du côté de la paroi. Les deux bords du rectangle doivent se déplacer quand on change l’énergie incidente, même lorsque la hauteur retenue pour le plateau reste fixe.

### Q27

> [!INDICATION]
> Juste sous le sommet, développer le potentiel jusqu’au premier terme qui varie avec la position. En déduire les abscisses des deux points de rebroussement.

> [!INDICATION]
> Reporter leur écart dans la formule donnée. Chercher l’écart énergétique sur lequel l’exposant change sensiblement.

#### Solution

On note $K=-V''(z_*)>0$ la courbure en valeur absolue au maximum et $\Delta=V_{\max}-E_c$. Au voisinage immédiat de $z_*$, on utilise le développement quadratique

$$V(z)\simeq V_{\max}-\frac K2(z-z_*)^2$$

Les intersections avec le niveau $E_c$ se rapprochent en racine carrée de $\Delta$.

$$\boxed{a\simeq 2\sqrt{\frac{2\Delta}{K}}}$$

La formule de transmission donnée dans le sujet conduit alors à

$$\boxed{T\simeq\exp\!\left(-\frac{8\Delta}{\hbar}\sqrt{\frac{m_{\mathrm{Rb}}}{K}}\right)}$$

La transmission croît lorsque $E_c$ approche du sommet. En prenant un exposant de module unité pour fixer une échelle, la largeur énergétique du côté sous la barrière est de l’ordre de

$$\boxed{\Delta E_{\rm tr}\sim\frac{\hbar}{8}\sqrt{\frac{K}{m_{\mathrm{Rb}}}}}$$

Le coefficient dépend du choix du rectangle et du critère retenu. La formule fournie pour $T\ll1$ donne ici une échelle de transition.

L’ordre de grandeur de la largeur se vérifie à partir du profil de Q21. La condition stationnaire élimine $A$ de la dérivée seconde au maximum et donne

$$K=\frac{4U_0}{\ell^2}e^{-2z_*/\ell}\left(\frac{2\ell}{z_*}-1\right)$$

Avec les échelles du texte, $K$ est de l’ordre de $4\times10^{-11}\ \mathrm{J\,m^{-2}}$ et $\Delta E_{\rm tr}$ de $3\times10^{-28}\ \mathrm J$. Comparé à $m_{\mathrm{Rb}}v^2/2$ pour un atome à $0{,}5\ \mathrm{m\,s^{-1}}$, cela donne quelques centièmes, en accord en ordre de grandeur avec les lignes 140–143.

> [!PIEGE]
> Prendre une largeur fixe conduirait à une dépendance de l’exposant en $\sqrt{\Delta}$. Le rapprochement des points de rebroussement près du sommet fournit un second facteur proportionnel à $\sqrt{\Delta}$.

## IV — Mesure des rugosités de surface

**Rappel de cours.** Des ondes cohérentes contre-propagatives produisent une modulation de l’intensité. La géométrie des surfaces d’énergie constante prédit le relief du miroir ressenti par les atomes. La diffraction par un profil périodique impose des variations discrètes de la quantité de mouvement tangentielle.

### Q28

> [!INDICATION]
> Reprendre les dépendances en $x$ et $z$ de Q4. Identifier la composante du vecteur d’onde qui change de signe au retour.

> [!INDICATION]
> Déterminer comment un rapport d’intensités se traduit dans les amplitudes complexes.

#### Solution

On représente les champs par leurs amplitudes complexes avec le facteur temporel commun $e^{-i\omega t}$ omis. On suppose des couplages de même module vers le vide et des polarisations évanescentes communes, ce qui est réalisé par exemple en polarisation perpendiculaire au plan d’incidence. L’onde évanescente due au faisceau aller est

$$\boxed{\mathcal E_+(x,z)=\mathcal E_s e^{-z/\ell}e^{ik_xx}}$$

Le faisceau retour inverse $k_x$ et conserve $\ell$. La réflectivité $R$ porte sur l’intensité, si bien que le rapport des amplitudes est $\sqrt R$. En notant $\varphi$ le déphasage constant, on obtient

$$\boxed{\mathcal E_-(x,z)=\sqrt R\,\mathcal E_s e^{-z/\ell}e^{-ik_xx+i\varphi}}$$

> [!METHODE]
> Le changement de signe de la composante tangentielle inverse la propagation de phase selon $x$. Comme la décroissance dépend du carré de cette composante, elle est la même dans les deux champs.

### Q29

> [!INDICATION]
> Sommer les amplitudes avant de former l’intensité. Isoler le terme d’interférence et comparer son coefficient à la contribution moyenne.

#### Solution

Le potentiel est proportionnel au module carré de la somme des deux champs. On obtient

$$|\mathcal E_++\mathcal E_-|^2=|\mathcal E_s|^2e^{-2z/\ell}\left[1+R+2\sqrt R\cos(2k_xx-\varphi)\right]$$

On choisit l’origine de $x$ pour absorber $\varphi$ et on incorpore le facteur $1+R$ dans $U_1$.

$$\boxed{U(x,z)=U_1e^{-2z/\ell}[1+\varepsilon\cos(2k_xx)]}$$

$$\boxed{\varepsilon=\frac{2\sqrt R}{1+R}}$$

La période est **$d=\pi/k_x$**. Comme $k_x=(2\pi/\lambda)n\sin i$, cette période vaut $\lambda/(2n\sin i)$ et l’article l’estime à environ $\lambda/2$.

> [!PIEGE]
> Deux ondes cohérentes s’ajoutent en amplitude. Le produit croisé porte la différence de phase, ce qui double ici le nombre d’onde selon $x$. Pour une réflectivité faible, c’est l’échelle $\sqrt R$ qui commande la modulation.

### Q30

> [!INDICATION]
> À valeur de potentiel fixée, isoler l’exponentielle et utiliser un développement de logarithme. Comparer les formes obtenues pour deux valeurs du potentiel.

#### Solution

Sur l’équipotentielle de valeur $U_*>0$, on pose $z_*=(\ell/2)\ln(U_1/U_*)$, altitude en l’absence de modulation. La résolution de $U(x,z)=U_*$ donne

$$z(x)=z_*+\frac{\ell}{2}\ln[1+\varepsilon\cos(2k_xx)]$$

Au premier ordre pour $\varepsilon\ll1$,

$$\boxed{z(x)\simeq z_*+\frac{\ell\varepsilon}{2}\cos(2k_xx)}$$

Les courbes correspondant à plusieurs valeurs de $U_*$ sont des sinusoïdes en phase, translatées verticalement.

```text
     z ↑
       │   ╭╮        ╭╮        ╭╮
       │  ╯  ╰──────╯  ╰──────╯  ╰──
       │   ╭╮        ╭╮        ╭╮
       │  ╯  ╰──────╯  ╰──────╯  ╰──
       │   ╭╮        ╭╮        ╭╮
       │  ╯  ╰──────╯  ╰──────╯  ╰──
       └───────────────────────────→ x
           ←── d ───→
```

Pour deux valeurs de $U_*$, seul le terme $z_*$ change. Ainsi, les crêtes des différentes courbes se trouvent aux mêmes abscisses, comme leurs creux. À abscisse fixée le potentiel diminue avec $z$, de sorte que les valeurs de $U_*$ les plus grandes correspondent aux courbes les plus basses.

### Q31

> [!INDICATION]
> Repérer les deux phases extrêmes d’une même sinusoïde et soustraire leurs altitudes.

#### Solution

La profondeur est mesurée entre une crête et un creux, comme le précise la légende de la figure 3. Le cosinus y prend respectivement les valeurs $1$ et $-1$. Au premier ordre,

$$\boxed{b\simeq\ell\varepsilon}$$

Le calcul à partir du logarithme conserve le contraste sans linéariser.

$$b=\frac{\ell}{2}\ln\!\left(\frac{1+\varepsilon}{1-\varepsilon}\right)$$

Le terme linéaire est $\ell\varepsilon$ et le premier écart est cubique en $\varepsilon$. Le coefficient du cosinus dans le profil linéarisé correspond à la demi-profondeur.

### Q32

> [!INDICATION]
> Relier la longueur d’onde à la quantité de mouvement, puis utiliser les données de masse et de vitesse du rubidium.

#### Solution

La longueur d’onde de de Broglie associée à une quantité de mouvement de norme $p$ est $h_{\rm P}/p$, où $h_{\rm P}=2\pi\hbar$ est la constante de Planck. Pour un atome non relativiste,

$$\boxed{\lambda_{\mathrm{dB}}=\frac{2\pi\hbar}{m_{\mathrm{Rb}}v}}$$

À $v\simeq0{,}5\ \mathrm{m\,s^{-1}}$, les constantes arrondies du sujet donnent **$\lambda_{\mathrm{dB}}\simeq 10\ \mathrm{nm}$**, cohérent avec les $8\ \mathrm{nm}$ de l’article.

> [!PIEGE]
> Lorsque les données fournissent $\hbar$, rétablir le facteur $2\pi$ pour passer de l’inverse du nombre d’onde à la longueur d’onde. Confondre ces échelles fausse directement l’évaluation des angles en Q35.

### Q33

> [!INDICATION]
> Combiner le contraste de la légende avec la décroissance optique. Comparer le relief du miroir atomique à l’échelle ondulatoire des atomes.

#### Solution

La légende de la figure 3 donne $\varepsilon=0{,}023$. Avec l’estimation $\ell\sim\lambda/(2\pi)$, on a

$$b\sim\frac{\varepsilon\lambda}{2\pi}$$

On obtient **une profondeur de quelques nanomètres**, de l’ordre de $3\ \mathrm{nm}$, à comparer aux $8\ \mathrm{nm}$ de l’article. Pour une réflexion quasi normale, le déplacement du miroir effectif change la phase du double trajet. L’amplitude de modulation de phase vaut donc, à l’ordre de grandeur,

$$\Delta\phi_{\rm amp}\sim \frac{2\pi b}{\lambda_{\mathrm{dB}}}$$

Cette amplitude est de l’ordre de l’unité en radians. **La modulation de phase suffit pour rendre la diffraction observable**, comme l’indiquent les ordres décrits par la légende.

Sur une crête et sur un creux, la différence de longueur du trajet aller-retour est de l’ordre de $2b$. La différence de phase complète est donc de l’ordre de $4\pi b/\lambda_{\mathrm{dB}}$, soit deux fois l’amplitude de modulation. Le critère expérimental porte sur un déphasage appréciable. C’est ce qui permet de détecter une ondulation verticale bien plus petite que la période horizontale du réseau de lumière.

### Q34

> [!INDICATION]
> Dans le modèle d’interférence, simplifier la formule du contraste dans le régime de renvoi faible, puis remonter à l’intensité réfléchie.

#### Solution

Dans la branche de faible réflectivité de Q29, $\varepsilon\simeq 2\sqrt R$. Pour le contraste fourni dans la légende,

$$R\simeq\frac{\varepsilon^2}{4}$$

D’où **$R\simeq 10^{-4}$**, en accord avec les lignes 185–187.

> [!METHODE]
> Le contrôle de l’approximation vient après l’inversion. La réflectivité calculée est suffisamment petite pour que la contribution $R$ dans le dénominateur de $\varepsilon$ soit négligeable. En revanche, le terme d’interférence, proportionnel à $\sqrt R$, reste mesurable.

### Q35

> [!INDICATION]
> Identifier les ordres à partir des quantités de mouvement données dans la légende. Projeter la quantité de mouvement sortante sur le miroir.

#### Solution

Pour l’incidence normale moyenne du nuage, la période $d$ quantifie la quantité de mouvement tangentielle diffractée en $p_{x,j}=j h_{\rm P}/d$. Dans une diffraction élastique, la norme de la quantité de mouvement reste celle de l’atome incident. L’angle $\theta_j$ par rapport à la normale sortante vérifie

$$\boxed{\sin\theta_j=j\frac{\lambda_{\mathrm{dB}}}{d}}$$

Les pics de la légende, en $\pm2\hbar k_x$ et $\pm4\hbar k_x$, correspondent à $j=\pm1$ et $j=\pm2$. En prenant $d\simeq\lambda/2$ et la longueur d’onde atomique indiquée dans l’article, les angles faibles valent

$$\boxed{\theta_{\pm1}\simeq\pm 2\times10^{-2}\ \mathrm{rad}}$$

$$\boxed{\theta_{\pm2}\simeq\pm 4\times10^{-2}\ \mathrm{rad}}$$

**Cela représente environ $\pm1^\circ$ et $\pm2^\circ$**. La légende indique que ces ordres ne sont pas résolus dans la mesure.

La périodicité impose le déphasage entre deux motifs voisins. Pour une incidence normale, cette différence de phase vaut $2\pi d\sin\theta/\lambda_{\mathrm{dB}}$. L’interférence est constructive lorsque ce déphasage est un multiple entier de $2\pi$. On retrouve les mêmes angles qu’en utilisant les quantités de mouvement données par la légende. L’échelle expérimentale de $d$ suffit à ces estimations.

## Bilan

Trois démarches sont transposables à d’autres sujets.

- **Raccorder une onde à une interface.** Identifier la composante de phase imposée par la géométrie, puis utiliser la dispersion pour décider si l’onde se propage ou décroît suivant la normale. Revoir la distinction entre amplitude et intensité.
- **Analyser un seuil mécanique.** Isoler la composante d’énergie cinétique pertinente et comparer son niveau aux extrema du potentiel. Près d’un maximum, le développement quadratique détermine la largeur de la région interdite. Refaire les Q23 et Q27 en traçant les courbes avant le calcul.
- **Relier interférence et diffraction.** Additionner les champs en amplitude, déduire le relief des équipotentielles puis projeter la quantité de mouvement atomique sur le plan du miroir. Refaire la conversion du contraste en profondeur et en réflectivité, puis passer des ordres aux angles avec la longueur d’onde de de Broglie.

Pour travailler en autonomie, refaire les schémas des Q5, Q23, Q26 et Q30 de mémoire. Dans chaque cas, indiquer ce qui est fixé par une équation et ce qui relève seulement d’un ordre de grandeur de l’expérience.
