# CCINP PC — Physique 2017 · Corrigé guidé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

**Rédaction** · mistral-large-4 High · vitesse non renseignée

## Présentation du sujet

Épreuve spécifique de Physique du concours CCINP, filière PC, session 2017 (code PCPH003, mercredi 3 mai 2017, 8 h – 12 h, durée 4 h, « d'après documents fournis », réf. Imprimerie nationale 17 1184).

**Limite de la source, majeure.** L'extraction textuelle `data/sources/annales/ccinp_pc_physique_2017/sujet.txt` (14 014 octets, 480 lignes, lue en entier) est corrompue : la prose du PDF (titre, parties, questions, données, légendes) n'a pas été extraite ; seuls l'en-tête, le N.B. de rédaction, le pied de page et les symboles mathématiques sont lisibles, et le PDF est binaire (non lisible en lecture textuelle). **Aucune numérotation de question n'est récupérable.**

Ce guidé fait donc deux choses, et seulement deux : (1) inventorier les fragments mathématiques lisibles, en proposant pour chacun l'interprétation la plus probable, explicitement signalée comme telle ; (2) donner le rappel de cours correspondant à chaque fragment, pour préparer la reprise du sujet sur une source lisible. Les sections `###` ci-dessous sont des **thèmes reconstruits à partir des fragments**, pas des questions du sujet : aucune question n'a été inventée, conformément à la règle « n'invente rien ».

## Thème 1 — Contraintes et mouvement d'un fluide visqueux (équation de Navier-Stokes)

> [!INDICATION]
> Un tenseur noté $\Sigma$, un terme en $\eta\,\Delta$, une dérivée particulaire suivie d'un terme d'advection : reconnaître le tenseur des contraintes d'un fluide newtonien et le bilan de quantité de mouvement.

> [!INDICATION]
> Le terme en $\eta\,\Delta\vec{v}$ n'apparaît que si le fluide est visqueux ; dans un fluide parfait, il disparaît et il reste la dérivée particulaire égale à $-\nabla p$.

#### Solution
Le fragment lu est de la forme « $\rho\,(\partial\vec{v}/\partial t + (\vec{v}\cdot\nabla)\vec{v}) = (-\nabla p + \eta\,\Delta\vec{v})$ », avec le terme « $\eta\,\Delta\vec{v}$ » repris isolément à côté : c'est l'**équation de Navier-Stokes** d'un fluide visqueux newtonien.

Tenseur des contraintes d'un fluide newtonien (forme la plus générale) :

$$
\Sigma = -p\,\mathrm{I} + \eta\left(\nabla\vec{v} + (\nabla\vec{v})^{\top}\right) + \left(\eta' - \frac{2\eta}{3}\right)(\mathrm{div}\,\vec{v})\,\mathrm{I}
$$

soit, composante par composante :

$$
\tau_{ij} = \eta\left(\frac{\partial v_i}{\partial x_j} + \frac{\partial v_j}{\partial x_i}\right) + \left(\eta' - \frac{2\eta}{3}\right)\delta_{ij}\,\mathrm{div}\,\vec{v}
$$

Bilan de quantité de mouvement sur une particule de fluide (équation de Navier-Stokes) :

$$
\rho\left(\frac{\partial\vec{v}}{\partial t} + (\vec{v}\cdot\nabla)\vec{v}\right) = -\nabla p + \eta\,\Delta\vec{v} + \left(\eta' + \frac{\eta}{3}\right)\nabla(\mathrm{div}\,\vec{v})
$$

Dans le cas d'un écoulement incompressible ($\mathrm{div}\,\vec{v} = 0$), le dernier terme disparaît :

$$
\rho\left(\frac{\partial\vec{v}}{\partial t} + (\vec{v}\cdot\nabla)\vec{v}\right) = -\nabla p + \eta\,\Delta\vec{v}
$$

> [!METHODE]
> « Dérivée particulaire + terme en laplacien de la vitesse + gradient de pression » = Navier-Stokes ; sans laplacien = Euler (fluide parfait). Le terme $\eta\,\Delta\vec{v}$ est le terme de diffusion visqueuse de la quantité de mouvement.

## Thème 2 — Linéarisation acoustique autour d'un état d'équilibre

> [!INDICATION]
> Des égalités du type « $\rho(\ldots) = \rho_0 + \rho'(\ldots)$ » avec « $\rho_0 \gg \rho'$ » : c'est la linéarisation des champs autour d'un état d'équilibre au repos.

> [!INDICATION]
> Le coefficient $\chi$ défini par une dérivée partielle de $\rho$ par rapport à $p$ est une compressibilité ; l'associer à la vitesse du son par $c^2 = 1/(\rho\chi)$.

#### Solution
On pose, en tout point $M$ et à chaque instant :

$$
\rho(M,t) = \rho_0 + \rho'(M,t)
$$

$$
p(M,t) = p_0 + p'(M,t)
$$

$$\vec{v}(M,t) = \vec{0} + \vec{v}'(M,t)
$$

$$T(M,t) = T_0 + \theta(M,t)
$$

avec les ordres de grandeur :

$$
\rho_0 \gg \rho'(M,t)
$$

$$p_0 \gg p'(M,t)
$$

**Fragments lus** : « $\rho(\ldots) = \rho_0 + \rho'(\ldots)$ », « $\rho_0 \gg \rho'$ », « $p = p_0 + p'$ » — lecture certaine quant à la forme (les lettres latines ont disparu, les symboles sont ceux de la linéarisation acoustique standard).

Équation de continuité (conservation de la masse) :

$$
\frac{\partial\rho}{\partial t} + \mathrm{div}(\rho\,\vec{v}) = 0
$$

linéarisée au premier ordre :

$$
\frac{\partial\rho'}{\partial t} + \rho_0\,\mathrm{div}\,\vec{v} = 0
$$

Compressibilité isentropique (coefficient de compressibilité adiabatique) :

$$
\chi_S = \frac{1}{\rho}\left(\frac{\partial\rho}{\partial p}\right)_S
$$

linéarisée :

$$
\chi_S \approx \frac{1}{\rho_0}\left(\frac{\partial\rho'}{\partial p'}\right)
$$

d'où la relation d'état linéarisée :

$$
\rho' = \rho_0\,\chi_S\,p'
$$

et la vitesse du son dans le fluide au repos :

$$
c^2 = \frac{1}{\rho_0\,\chi_S}
$$

**Fragments lus** : « $\chi = \frac{1}{\rho}\frac{\partial\rho}{\partial p}$ », « $\chi \approx \frac{1}{\rho_0}\frac{\partial\rho'}{\partial p'}$ », « $\frac{1}{c^2} = \rho\,\chi$ » — c² = 1/(ρχ) est exactement le fragment central « $\rho\,\chi$ » surmontant « $= 1/c^2$ ».

En combinant continuité linéarisée et relation d'état, on obtient l'équation de propagation de la pression en fluide parfait au repos :

$$
\frac{1}{c^2}\frac{\partial^2 p'}{\partial t^2} - \Delta p' = 0
$$

## Thème 3 — Régime harmonique, onde plane progressive, règles de correspondance

> [!INDICATION]
> Le symbole $\Re$ (partie réelle) devant des expressions entre accolades : c'est la notation complexe d'un régime sinusoïdal forcé.

> [!INDICATION]
> Des flèches « $\to$ » devant des opérateurs : ce sont les règles de correspondance entre dérivation et multiplication complexe, valables pour une onde plane progressive.

#### Solution
En régime harmonique de pulsation $\omega$, toute grandeur perturbée s'écrit :

$$
p'(M,t) = \mathrm{Re}\!\left[\underline{P}(M)\,e^{i\omega t}\right]
$$

$$\vec{v}(M,t) = \mathrm{Re}\!\left[\underline{\vec{V}}(M)\,e^{i\omega t}\right]
$$

$$\theta(M,t) = \mathrm{Re}\!\left[\underline{\Theta}(M)\,e^{i\omega t}\right]
$$

**Fragments lus** : plusieurs blocs « $\Re(\ldots)$ » — notation complexe, lecture certaine.

Onde plane progressive monochromatique (OPPM) se propageant vers les $x$ croissants :

$$
\underline{P}(M) = P_0\,e^{-ikx}
$$

soit, en notation réelle :

$$
p'(x,t) = \mathrm{Re}\!\left[P_0\,e^{i(\omega t - kx)}\right]
$$

**Fragment lu** : « $= e^{i(\omega t - kx)}$ » répété — OPPS, lecture certaine.

Règles de correspondance pour une OPPS (les flèches « $\to$ » du texte) :

$$
\frac{\partial}{\partial t} \to i\omega
$$

$$\nabla \to -ik\,\vec{u_x}
$$

$$\Delta \to -k^2
$$

**Fragment lu** : « $\Delta = -\ldots$ » (le laplacien devient $-k^2$) et la ligne de flèches — lecture certaine.

Relations entre pulsation, fréquence, période, nombre d'onde, longueur d'onde et célérité (les produits avec $\pi$ du texte) :

$$
\omega = 2\pi f
$$

$$T = \frac{1}{f}
$$

$$k = \frac{2\pi}{\lambda}
$$

$$c = \frac{\omega}{k}
$$

$$c = \lambda f
$$

Viscosité cinématique :

$$\nu = \frac{\eta}{\rho_0}
$$

**Fragment lu** : « $\nu = \eta/\rho$ » — lecture certaine.

## Thème 4 — Onde de cisaillement visqueuse et profondeur de pénétration

> [!INDICATION]
> Un nombre d'onde de la forme « $(1-i)\sqrt{\pi\rho f/\eta}$ » : c'est la solution de l'équation de diffusion pour une onde de cisaillement dans un fluide visqueux.

> [!INDICATION]
> Poser $k^2 = -i\omega/\nu$ dans l'équation de Navier-Stokes harmonique d'une onde transverse ($\mathrm{div}\,\vec{v} = 0$), puis extraire la racine carrée.

#### Solution
Pour une onde transverse (de cisaillement), $\mathrm{div}\,\vec{v} = 0$ : l'équation de Navier-Stokes linéarisée se réduit, en régime harmonique, à une équation de diffusion :

$$
i\omega\rho_0\,\vec{V} = \eta\,\Delta\vec{V}
$$

Pour une OPPS selon $x$ ($\Delta \to -k^2$) :

$$
i\omega\rho_0\,\vec{V} = -\eta k^2\,\vec{V}
$$

d'où la relation de dispersion de l'onde de cisaillement :

$$
k^2 = -i\,\frac{\omega}{\nu}
$$

avec $\nu = \eta/\rho_0$. Les deux racines carrées s'écrivent :

$$
k = \pm(1-i)\sqrt{\frac{\omega}{2\nu}}
$$

L'onde qui pénètre dans le fluide en s'atténuant est celle de partie réelle positive ; en posant la **profondeur de pénétration visqueuse** $\delta$ :

$$
k = \frac{1-i}{\delta}
$$

$$
\delta = \sqrt{\frac{2\nu}{\omega}}
$$

$$
\delta = \sqrt{\frac{\eta}{\pi\rho_0 f}}
$$

**Fragments lus** : une formule de la forme « $\delta^2 = \eta/(\pi\rho f)$ » (constantes $\eta$, $\pi$, $\rho$ réunies au début du texte) et une formule de la forme « $k = (1-i)\sqrt{\pi\rho f/\eta}$ » — lectures probables, signalées comme telles ; la forme en $(1-i)$ et la présence de $\pi$, $\eta$, $\rho$ rendent cette interprétation très vraisemblable.

> [!METHODE]
> Onde de cisaillement visqueuse = onde évanescente de diffusion, d'épaisseur $\delta = \sqrt{2\nu/\omega}$ : elle ne se propage pas, elle dissipe. C'est le pendant visqueux de l'onde thermique (thème 7).

## Thème 5 — Relation de dispersion complète : quatre modes $\lambda_\alpha, \lambda_\beta, \lambda_\gamma, \lambda_\delta$

> [!INDICATION]
> Quatre symboles $\lambda$ indicés $\alpha, \beta, \gamma, \delta$, certains primés : ce sont les quatre racines d'une équation de dispersion du quatrième degré, conjuguées deux à deux.

> [!INDICATION]
> Le système linéarisé complet (continuité + Navier-Stokes + énergie + équation d'état), écrit pour une OPPS, est un système linéaire homogène : sa matrice (les points « ⋅ » du texte) doit avoir un déterminant nul.

#### Solution
En régime harmonique, pour une OPPS, le système linéarisé complet (continuité, Navier-Stokes, équation de l'énergie, relation d'état) s'écrit comme un système linéaire homogène en les amplitudes complexes ($\underline{P}$, $\underline{\vec{V}}$, $\underline{\Theta}$, $\underline{\rho'}$) :

$$
\mathrm{M}(\omega,k)\,\begin{pmatrix}\underline{P}\\ \underline{\vec{V}}\\ \underline{\Theta}\\ \underline{\rho'}\end{pmatrix} = \vec{0}
$$

**Fragment lu** : une matrice dont tous les coefficients sont des points « ⋅ » (huit lignes) — la matrice $\mathrm{M}$ du système, coefficients illisibles.

La condition d'existence d'une solution non triviale est l'annulation du déterminant :

$$
\det\mathrm{M}(\omega,k) = 0
$$

ce qui donne une équation polynomiale du quatrième degré en $\lambda$ (vraisemblablement $\lambda = k^2$, ou $-ik$ selon la convention du texte) :

$$
(\lambda - \lambda_\alpha)(\lambda - \lambda_\beta)(\lambda - \lambda_\gamma)(\lambda - \lambda_\delta) = 0
$$

Les coefficients étant réels, les racines sont réelles ou conjuguées deux à deux :

$$
\lambda_\beta = \overline{\lambda_\alpha}
$$

$$\lambda_\delta = \overline{\lambda_\gamma}
$$

**Fragment lu** : « $\lambda_\alpha, \lambda_\beta, \lambda_\gamma, \lambda_\delta$ » avec des variantes primées (conjuguées) — lecture probable, signalée comme telle.

Les **quatre modes** du fluide réel sont alors : deux ondes acoustiques (propagatives, faiblement atténuées, $k \approx \pm\omega/c - i\alpha$) et deux ondes évanescentes (l'onde de cisaillement visqueuse du thème 4 et l'onde thermique du thème 7).

> [!PIEGE]
> Ne pas confondre les quatre modes avec quatre ondes propagatives : seules les deux racines « acoustiques » donnent une propagation ; les deux autres sont des ondes de diffusion évanescentes.

## Thème 6 — Atténuation de Stokes d'une onde sonore

> [!INDICATION]
> Un coefficient $\alpha$ relié à $\eta$, à une pulsation (symbole $\phi$ du texte) et à $\rho$ : c'est le coefficient d'atténuation d'une onde sonore dans un fluide visqueux.

> [!INDICATION]
> En négligeant la thermique, combiner continuité linéarisée, Navier-Stokes linéarisée et relation d'état pour une OPPS longitudinale, et résoudre en $k^2$.

#### Solution
Onde longitudinale ($\vec{v}$ selon $x$) : en régime harmonique, Navier-Stokes linéarisée :

$$
i\omega\rho_0\,V = -ik\,P - \eta k^2\,V
$$

continuité linéarisée :

$$
i\omega\,\rho' + \rho_0\,ik\,V = 0
$$

relation d'état :

$$
P = c^2\,\rho'
$$

En éliminant $\rho'$ et $P$, on obtient la relation de dispersion exacte du fluide visqueux (thermiquement parfait) :

$$
k^2 = \frac{\omega^2}{c^2}\,\frac{1}{1 + i\,\dfrac{\eta\,\omega}{\rho_0 c^2}}
$$

En régime de faible atténuation ($\eta\omega \ll \rho_0 c^2$), le développement limité donne :

$$
k \approx \frac{\omega}{c}\left(1 - i\,\frac{\eta\,\omega}{2\rho_0 c^2}\right)
$$

$$
k \approx \frac{\omega}{c} - i\,\alpha
$$

avec le **coefficient d'atténuation de Stokes** :

$$
\boxed{\alpha = \frac{\eta\,\omega^2}{2\rho_0 c^3}}
$$

**Fragment lu** : « $\alpha \approx \eta\,\omega^2/(2\rho c^3)$ » (le symbole $\phi$ du texte correspond très probablement à la pulsation $\omega$) — lecture probable, signalée comme telle, mais c'est la loi classique de Stokes.

L'amplitude de l'onde décroît comme $e^{-\alpha x}$ et l'intensité acoustique comme :

$$
I(x) = I_0\,e^{-2\alpha x}
$$

Validité de la loi de Stokes (fragment « $\alpha \ll \ldots$ » du texte) :

$$
\alpha \ll k
$$

soit :

$$
\frac{\eta\,\omega}{2\rho_0 c^2} \ll 1
$$

> [!PIEGE]
> Avec la convention $e^{i(\omega t - kx)}$, une onde atténuée se propageant vers les $x$ croissants a $k = k' - i\alpha$ (partie imaginaire **négative**) : l'amplitude vaut $e^{-\alpha x}$ et l'intensité $e^{-2\alpha x}$. Une partie imaginaire positive décrirait une onde amplifiée, non physique ici.

## Thème 7 — Équation de l'énergie et couplage thermique

> [!INDICATION]
> Des fragments où la température perturbée $\theta$ est reliée à un laplacien et à un coefficient $\lambda$ : c'est l'équation de l'énergie (équation de la chaleur) linéarisée, couplée à la divergence de la vitesse.

#### Solution
L'équation de l'énergie linéarisée autour du repos s'écrit (conduction thermique de conductivité $\lambda_{th}$, fluide de capacité thermique massique $c_v$) :

$$
\rho_0 c_v\frac{\partial\theta}{\partial t} = -p_0\,\mathrm{div}\,\vec{v} + \lambda_{th}\,\Delta\theta
$$

En régime harmonique, pour une OPPS ($\mathrm{div}\,\vec{V} = ik\,V$, $\Delta \to -k^2$) :

$$
i\omega\rho_0 c_v\,\Theta = -p_0\,ik\,V - \lambda_{th}\,k^2\,\Theta
$$

L'onde thermique associée est une onde de diffusion évanescente, de longueur de diffusion thermique :

$$
\delta_{th} = \sqrt{\frac{2\lambda_{th}}{\rho_0 c_v\,\omega}}
$$

**Fragments lus** : symboles $\theta$ répétés, $\lambda$, $\varepsilon$, $\in$ (appartenance, par exemple $k \in \mathbb{C}$), « $\approx$ » — interprétation prudente et signalée : équation de l'énergie avec terme de couplage $-p_0\,\mathrm{div}\,\vec{v}$ et diffusion thermique. Aucune valeur numérique n'est lisible.

## Thème 8 — Éléments non interprétables

> [!INDICATION]
> Plusieurs fragments (matrice à points, « $\mu = \ldots + \ldots$ », quotients de $\lambda_\alpha$, liste à puce, inégalité « $\alpha \ll \ldots$ ») n'ont pas de texte associé : ne rien en déduire.

#### Solution
Sont regroupés ici, sans interprétation au-delà de leur forme :

- la matrice à coefficients en points « ⋅ » (huit lignes) : vraisemblablement la matrice du système linéaire du thème 5 — coefficients illisibles, aucune valeur déduite ;
- « $\mu = \ldots + \ldots$ » et des quotients de la forme « $(\lambda_\alpha - \lambda_\beta)/(\lambda_\alpha\lambda_\beta)$ » : relations entre racines (formules de Viète du polynôme de dispersion) ou définition d'une viscosité seconde — sans le texte, non interprétable ;
- une liste à puce « • » et des égalités partielles « $= \ldots = -\ldots$ » : probablement l'énoncé de la condition de compatibilité (déterminant nul) ou une liste de résultats intermédiaires ;
- l'inégalité « $\alpha \ll \ldots$ » : un paramètre supposé petit (voir thème 6) ;
- le symbole « $\in$ » : une appartenance ($\omega \in \mathbb{R}$, $k \in \mathbb{C}$).

**Rien n'est inventé** à partir de ces fragments : aucune valeur numérique, aucun énoncé, aucune légende de figure n'est attribuée au sujet.

> [!PIEGE]
> Ne pas reconstituer les questions du sujet à partir des seuls symboles mathématiques : les lettres latines, les nombres et les légendes ayant disparu, toute « question » reconstruite serait une invention.

## Bilan

- **Méthode à retenir** : face à une extraction corrompue, inventorier les symboles lisibles, proposer des interprétations explicitement prudentes, donner les rappels de cours correspondants, et signaler la limite — plutôt que de fabriquer un énoncé.
- **Pré-requis à revoir pour la reprise du sujet** (d'après les fragments) : tenseur des contraintes d'un fluide newtonien et équation de Navier-Stokes ; linéarisation acoustique ($\rho'$, $p'$, $\theta$, $\chi_S$, $c^2 = 1/(\rho_0\chi_S)$) ; régime harmonique complexe et OPPS (règles $i\omega$, $-ik$, $-k^2$ ; $\omega = 2\pi f$, $k = 2\pi/\lambda$, $c = \lambda f$) ; onde de cisaillement visqueuse et profondeur de pénétration $\delta = \sqrt{2\nu/\omega}$ ; relation de dispersion à quatre modes d'un fluide visqueux conducteur thermique ; atténuation de Stokes $\alpha = \eta\omega^2/(2\rho_0 c^3)$ et $I(x) = I_0 e^{-2\alpha x}$ ; équation de l'énergie et longueur de diffusion thermique.
- **Blocage à lever** : obtenir une extraction lisible de l'énoncé (réextraction du PDF avec tables de transcodage, OCR, ou transcription) pour rédiger le corrigé complet, question par question, dans la numérotation exacte du sujet. Le brut et le guidé publiés ici ne contiennent volontairement aucune section `### Q<n>`.
