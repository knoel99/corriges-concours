# Mines-Ponts PC — Physique 1 2022 · Corrigé guidé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | GPT-6.2 Astra | max · vitesse non renseignée | non renseignée | — |
| Révision | GPT-6.2 Sol | ultra · standard | 15/12/2026 | [voir le diff](https://github.com/knoel99/corriges-concours/commit/8b7f6085d02dc48eb9934ca1f8d5d8171a92005b#diff-4fe28d7e22b133edf3ea9e6c420063cc61049c664b56e33c4bacf4f6cb3d6c78) |

## Présentation du sujet

Comment mesurer une séparation trop petite pour voir deux images ou deux raies distinctes ? L’épreuve propose deux expériences de Michelson. Dans la première, deux étoiles décalées sur le ciel donnent deux systèmes de franges de même interfrange, mais décalés l’un par rapport à l’autre. Dans la seconde, deux raies voisines donnent des oscillations de périodes légèrement différentes lorsqu’on déplace un miroir. Dans les deux cas, il faut savoir **additionner des éclairements**, puis interpréter une perte de contraste.

- **I.A, Q1–Q7 :** du mouvement circulaire de deux étoiles identiques au problème gravitationnel à deux corps. Les distances à distinguer sont le rayon barycentrique et la séparation des étoiles.
- **I.B, Q8–Q14 :** diffraction du télescope, différence de marche, interfrange et visibilité. La difficulté est de séparer les rôles de l’entrée et de la sortie du dispositif.
- **II.A, Q15–Q21 :** force centrale, potentiel effectif, quantification de Bohr et ordre de grandeur relativiste. Le calcul reste classique jusqu’à l’introduction de la condition sur le moment cinétique.
- **II.B, Q22–Q26 :** réglage en lame d’air, déplacement du miroir et mesure d’un doublet. Le calcul de contraste de I.B peut être réutilisé.

**Organisation possible des 3 heures, sans calculatrice :** 35 minutes pour I.A, 50 pour I.B, 40 pour II.A, 40 pour II.B, puis 15 de vérification. Les blocs de mécanique et d’optique peuvent être abordés séparément. En particulier, un blocage sur la géométrie de Q9 ne doit pas faire perdre Q15–Q20 ; il est aussi possible d’exploiter en Q26 la formule donnée en Q25. Les applications numériques sont demandées à deux chiffres significatifs.

## Partie I — Les étoiles binaires et leur mesure

On commence dans le référentiel du barycentre, où la dynamique des deux étoiles se décrit par un seul vecteur. Pour l’observation, on change de point de vue : depuis la Terre, c’est la projection de ce vecteur sur le plan du ciel qui importe.

### I.A — Structure gravitationnelle d’une étoile binaire

### I.A.1 — Un premier modèle très simple

### Q1
> [!INDICATION]
> Tracer la force reçue par $B$. Pour sa norme, quelle longueur faut-il porter dans la loi de la gravitation : la distance à $O$ ou la distance à l’autre étoile ?

> [!INDICATION]
> Écrire d’abord l’énergie potentielle de la paire pour une séparation quelconque $R$, puis passer à la géométrie de la figure 1.

#### Solution

Le vecteur $\vec e_r$ est orienté de $O$ vers $B$. Comme les étoiles ont même masse, $O$ est le milieu du segment $AB$.

La source de la force sur $B$ est $A$, à distance $2r$. L’attraction est de sens opposé à $\vec e_r$. Par conséquent,

$$\boxed{\vec F_B=-\frac{GM^2}{4r^2}\vec e_r}$$

La troisième loi de Newton donne $\vec F_A=-\vec F_B$. Pour une variation de la séparation $R$, le travail des forces intérieures est $-GM^2\,\mathrm dR/R^2$. L’énergie potentielle, opposée à la primitive de ce travail et nulle à l’infini, est $-GM^2/R$. Ici :

$$\boxed{E_p(r)=-\frac{GM^2}{2r}}$$

> [!PIEGE]
> Il y a deux forces, mais une seule paire en interaction. Attribuer à chacune des deux étoiles l’énergie $-GM^2/(2r)$ puis additionner compterait deux fois cette interaction.

### Q2
> [!INDICATION]
> Appliquer la deuxième loi de Newton à une seule étoile. Dans son accélération normale intervient le rayon de sa propre trajectoire.

> [!INDICATION]
> Pour éviter le calcul d’une racine de grandes puissances de dix, comparer la loi obtenue à celle de la Terre autour du Soleil.

#### Solution

Les forces sont radiales, donc sans composante tangentielle. Le mouvement circulaire de chaque étoile est uniforme. Pour $B$, l’accélération est $-r\omega^2\vec e_r$ ; la projection radiale s’écrit

$$Mr\omega^2=\frac{GM^2}{(2r)^2}$$

Il s’ensuit que $\omega^2=GM/(4r^3)$, puis, avec $T_1=2\pi/\omega$,

$$\boxed{T_1=4\pi\sqrt{\frac{r^3}{GM}}}$$

Dans l’application numérique, c’est la séparation $D=2r$ qui vaut une unité astronomique. Réécrivons la période avec cette donnée :

$$T_1^2=\frac{4\pi^2D^3}{G(2M)}$$

À la même échelle de distance, l’année terrestre vérifie $T_0^2\simeq 4\pi^2D^3/(GM)$, la masse de la Terre étant négligeable devant celle du Soleil. Le rapport des carrés des périodes vaut donc $1/2$.

$$\boxed{T_1\simeq\frac{T_0}{\sqrt{2}}\simeq0{,}71\ \mathrm{an}}$$

Le calcul direct avec les valeurs arrondies de $G$, $M$ et de l’unité astronomique donne $0{,}70$ an à deux chiffres significatifs.

### Q3
> [!INDICATION]
> Compter les contributions cinétiques dans le référentiel où $O$ est immobile. Éliminer la vitesse à l’aide de l’équation du mouvement circulaire.

#### Solution

Les deux étoiles ont même vitesse en norme. L’addition de leurs deux énergies cinétiques fournit

$$E_c=2\times\frac12 M(r\omega)^2$$

L’équation de Q2 implique $Mr^2\omega^2=GM^2/(4r)$. L’énergie cinétique est donc la moitié de la valeur absolue de l’énergie potentielle. En additionnant les deux contributions avec leur signe,

$$\boxed{E_m=-\frac{GM^2}{4r}}$$

Pour une séparation infinie, l’énergie potentielle tendrait vers zéro et l’énergie cinétique resterait positive ou nulle. Un tel état n’est pas accessible à énergie totale négative : **la paire est liée**.

### I.A.2 — Généralisation partielle du modèle

### Q4
> [!INDICATION]
> Commencer par écrire le vecteur unitaire allant de $A$ vers $B$. La force sur laquelle des deux étoiles est de même sens que ce vecteur ?

#### Solution

Le vecteur unitaire choisi est $\vec R/R$. La force sur $B$ a pour norme $Gm_A m_B/R^2$ et est de sens opposé à ce vecteur. Ainsi

$$\boxed{\vec F_B=-Gm_A m_B\frac{\vec R}{R^3}}$$

La force sur $A$ est l’opposée. La puissance trois au dénominateur provient de l’emploi du **vecteur** $\vec R$ au numérateur ; la norme de la force reste en $1/R^2$.

Changer de référentiel ne change pas la séparation physique des deux étoiles à un même instant newtonien. **Les forces gravitationnelles sont donc les mêmes**, même si leurs composantes sont à exprimer dans les axes choisis. D’éventuelles forces d’inertie dans un référentiel non galiléen seraient d’une autre nature.

### Q5
> [!INDICATION]
> Faire le bilan des forces pour le système complet, puis distinguer le mouvement de l’origine $G$ de l’orientation des axes $Gxyz$.

#### Solution

Dans $(\Omega xyz)$, la dérivée de la quantité de mouvement totale est la résultante extérieure. Celle-ci est nulle : les deux forces de Q4 sont intérieures au système. Le théorème du centre de masse donne donc

$$(m_A+m_B)\vec a_G=\vec 0$$

Le centre $G$ a une vitesse constante, qui n’est pas nécessairement nulle. Comme les axes de $(Gxyz)$ restent parallèles aux axes galiléens initiaux, il n’y a pas non plus de rotation du nouveau référentiel. **$(Gxyz)$ est galiléen.**

> [!METHODE]
> Pour établir le caractère galiléen d’un référentiel par comparaison à un autre, contrôler les deux points : translation à vitesse constante de l’origine **et** absence de rotation des axes. Des axes tournant avec la droite $AB$ ne conviendraient pas ici.

### Q6
> [!INDICATION]
> Les deux vecteurs barycentriques vérifient une relation sur leur somme pondérée et une relation sur leur différence.

> [!INDICATION]
> Dériver deux fois le vecteur allant de $A$ vers $B$. Avant de soustraire les lois de Newton, les mettre sous forme d’équations donnant des accélérations.

#### Solution

Posons $m_{\rm tot}=m_A+m_B$. La définition de $G$ donne $m_A\overrightarrow{GA}+m_B\overrightarrow{GB}=\vec 0$, alors que la relation de Chasles donne $\overrightarrow{GB}=\overrightarrow{GA}+\vec R$. La résolution de ces deux relations fournit

$$\boxed{\overrightarrow{GA}=-\frac{m_B}{m_{\rm tot}}\vec R}$$

$$\boxed{\overrightarrow{GB}=\frac{m_A}{m_{\rm tot}}\vec R}$$

Le signe de la première relation est imposé par la géométrie : depuis le barycentre, on rejoint $A$ en allant dans le sens opposé à $\overrightarrow{AB}$. De plus, l’étoile la plus massive, $A$, est bien la plus proche de $G$.

La dérivée seconde de $\vec R$ est l’accélération de $B$ moins celle de $A$. Comme les forces ont des sens opposés, **les contributions des deux masses s’ajoutent** dans l’accélération relative :

$$
\begin{aligned}
\ddot{\vec R}
&=\frac{\vec F_B}{m_B}-\frac{\vec F_A}{m_A}\\
&=-G(m_A+m_B)\frac{\vec R}{R^3}.
\end{aligned}
$$

Avec le signe moins déjà présent dans la relation demandée, les constantes sont **$K=Gm_{\rm tot}$ et $n=3$**.

### Q7
> [!INDICATION]
> Comparer l’équation relative à celle d’une planète dans un champ newtonien. Identifier le paramètre qui y joue le rôle de $GM$.

> [!INDICATION]
> La longueur qui intervient dans la troisième loi de Kepler appartient à la trajectoire du vecteur qui vérifie cette équation.

#### Solution

Le vecteur $\vec R$ vérifie l’équation de Kepler avec le paramètre $\gamma=Gm_{\rm tot}$. Pour le mouvement lié usuel, de moment cinétique non nul, la première loi de Kepler identifie une ellipse, donc une trajectoire fermée. Notons $a_{\rm rel}$ son demi-grand axe. La loi des aires assure le parcours périodique de cette ellipse et la troisième loi de Kepler s’écrit $T_2^2/a_{\rm rel}^3=4\pi^2/\gamma$. Ainsi

$$\boxed{T_2=2\pi\sqrt{\frac{a_{\rm rel}^3}{G(m_A+m_B)}}}$$

D’après Q6, les trajectoires autour de $G$ sont des copies de l’ellipse relative, à des facteurs d’échelle constants près. Les deux étoiles reprennent donc leur position **à la même période**. En particulier, le demi-grand axe $a_A$ vaut $(m_B/m_{\rm tot})a_{\rm rel}$ et celui de $B$ vaut $(m_A/m_{\rm tot})a_{\rm rel}$. Leur somme vaut $a_{\rm rel}$.

**Vérification :** pour la paire symétrique circulaire, $a_{\rm rel}=2r$. On retrouve Q2. Une chute strictement radiale aboutissant à une collision n’est pas une orbite périodique régulière de deux points matériels.

### I.B — Mesure de l’écartement angulaire des étoiles doubles

La diffraction limite la séparation de deux images stellaires. L’interféromètre n’essaie pas de rendre ces deux images nettes : il révèle la différence de direction des étoiles par le déplacement relatif de leurs franges.

### Q8
> [!INDICATION]
> Comparer deux angles, et non deux longueurs : l’échelle de diffraction de l’ouverture et l’angle sous lequel on voit la séparation des étoiles.

#### Solution

L’angle élémentaire donné par l’énoncé est très petit, donc son sinus peut être remplacé par l’angle en radians. Pour l’ouverture de diamètre $d$,

$$\boxed{\theta_{\min}\simeq\frac{\lambda_0}{d}\simeq 1{,}1\times10^{-7}\ \mathrm{rad}}$$

Soit $D_\perp$ la séparation physique projetée dans le plan du ciel. L’angle apparent vaut $D_\perp/L$ à cette précision. La situation la plus favorable correspond à $D_\perp=D=1\,\mathrm{UA}$. La distance limite dans cette situation est

$$L_{\max}\simeq\frac{Dd}{\lambda_0}$$

En unités astronomiques de longueur demandées, le calcul est

$$\frac{L_{\max}}{1\,\mathrm{AL}}\simeq\frac{1{,}49\times10^{11}}{(1{,}1\times10^{-7})(9{,}46\times10^{15})}$$

On obtient **$L_{\max}\simeq1{,}4\times10^2\ \mathrm{AL}$**. Au-delà, aucune orientation de la paire ne permet de la résoudre directement. En deçà, une projection défavorable peut encore empêcher la séparation.

> [!PIEGE]
> L’énoncé fixe l’échelle angulaire à utiliser. Introduire un facteur de critère de résolution différent modifierait artificiellement la valeur numérique recherchée. La focale, elle, n’intervient pas dans cette résolution **angulaire**.

### Q9
> [!INDICATION]
> Traiter d’abord $P=F'$. Pour $P$ hors axe, appliquer le retour inverse de la lumière depuis le plan focal et tracer un front d’onde du faisceau parallèle obtenu.

> [!INDICATION]
> La différence de marche à la sortie se lit en projetant l’écart entre les deux faisceaux. Relier ensuite l’angle du faisceau à l’abscisse de $P$.

#### Solution

D’après **Malus-Dupin**, après des réflexions ou réfractions successives, les rayons d’une onde issue d’un point restent normaux aux surfaces d’onde. Sur chacune d’elles, le chemin optique compté depuis la source est le même. En particulier, entre un point du plan focal et un front plan conjugué par la lentille, il n’est pas nécessaire de calculer le trajet à travers le verre de la lentille.

L’étoile $A$ est sur l’axe et ses rayons arrivent en phase sur les deux voies. Par symétrie, ils sont en phase en $F'$. Notons $a$ la base transverse de sortie, d’un centre de faisceau à l’autre.

Prenons $x=0$ en $F'$ et $x$ croissant de la voie 1 vers la voie 2. Pour $P$ d’abscisse positive, le trajet de sortie de la voie 1 est le plus long.

La projection sur la direction inclinée de $\beta$ donne $a\sin\beta$. La lentille associe à cette direction $x=f'\tan\beta$, de sorte qu’en approximation paraxiale

$$\boxed{\delta_A=(AM_1P)-(AM_2P)\simeq\frac{ax}{f'}}$$

Deux maxima voisins correspondent à un tour de phase. Il faut donc que $\delta_A(x+i)-\delta_A(x)=\lambda_0$, d’où

$$i=\frac{\lambda_0 f'}{a}$$

Avec $a=2{,}50\ \mathrm m$, $f'=33\ \mathrm m$ et $\lambda_0=550\ \mathrm{nm}$, **$i\simeq7{,}3\ \mu\mathrm m$**. À l’échelle du plan focal, il faut donc agrandir l’image ou utiliser un capteur dont l’échantillonnage soit assez fin pour distinguer les franges.

> [!METHODE]
> Pour signer une différence de marche, annoncer « voie 1 moins voie 2 », orienter l’axe, puis regarder quel trajet est le plus long en un point d’abscisse positive. Le signe ne se voit pas dans le cosinus d’une source sur l’axe, mais sert lorsqu’on ajoute une source inclinée.

### Q10
> [!INDICATION]
> Appliquer la formule à deux ondes avec la phase associée à la différence de marche. Vérifier la normalisation en examinant un maximum.

#### Solution

La division du faisceau de $A$ en deux copies donne deux contributions cohérentes. Pour deux éclairements individuels $I_{0A}$, le fond moyen est $2I_{0A}$ et le terme croisé est $2I_{0A}\cos(2\pi\delta_A/\lambda_0)$. Par substitution de Q9 :

$$\boxed{I_A(P)=2I_{0A}\left[1+\cos\left(\frac{2\pi ax}{\lambda_0 f'}\right)\right]}$$

Cette expression décrit la modulation en traitant l’éclairement d’une voie comme constant à l’échelle d’un interfrange. La largeur finie d’une voie donne en réalité une enveloppe, dont on estimera l’étendue en Q14.

Au centre, le résultat vaut $4I_{0A}$ : les amplitudes s’y ajoutent avant élévation au carré. À mi-distance entre deux maxima, le résultat est nul, puisque les amplitudes égales sont en opposition de phase.

### Q11
> [!INDICATION]
> Distinguer une paire d’ondes venant de la même étoile par deux chemins et une paire d’ondes venant d’étoiles différentes.

> [!INDICATION]
> Pour la nouvelle direction incidente, le front d’onde atteint-il les deux miroirs d’entrée à la même phase ? Projeter cette fois la base d’entrée.

#### Solution

Les processus d’émission des étoiles n’entretiennent pas de différence de phase stable. Le terme croisé entre un champ issu de $A$ et un champ issu de $B$ s’annule en moyenne : **les sources sont mutuellement incohérentes**. Cela n’annule pas les interférences de chaque étoile avec elle-même.

Soit $\vec u_B$ le vecteur unitaire de propagation incidente de la lumière de $B$. Pour une onde plane, la contribution d’entrée à « voie 1 moins voie 2 » est $\vec u_B\cdot\overrightarrow{M_2M_1}$.

Sur la figure 4, le rayon incident descend pour $\theta>0$. Sa composante dans le sens de $M_2$ vers $M_1$ vaut $\sin\theta$.

La base d’entrée ayant pour longueur $b$, sa contribution à la différence de marche vaut $b\sin\theta$. La partie de sortie, pour le même point $P$, est inchangée.

$$\boxed{\delta_B=\delta_A+b\sin\theta\simeq\frac{ax}{f'}+b\theta}$$

### Q12
> [!INDICATION]
> Écrire la somme des deux éclairements en isolant le fond moyen. Les deux termes variables ont-ils la même période en $x$ ?

> [!INDICATION]
> Dans le formulaire de l’énoncé, identifier les deux poids et surtout la demi-différence des phases. L’expression du déphasage global n’est pas demandée.

#### Solution

Avec la normalisation de Q10 pour chacune des étoiles, le signal de $B$ est obtenu en changeant $I_{0A}$ en $I_{0B}$ et $\delta_A$ en $\delta_B$.

Posons $\phi=2\pi x/i$ et $\psi=2\pi b\sin\theta/\lambda_0$. L’incohérence mutuelle autorise la somme

$$I=2(I_{0A}+I_{0B})+2\left[I_{0A}\cos\phi+I_{0B}\cos(\phi+\psi)\right]$$

Le terme entre crochets est une seule sinusoïde en $\phi$. Le formulaire donne son amplitude $A$ par

$$A^2=(I_{0A}+I_{0B})^2-4I_{0A}I_{0B}\sin^2(\psi/2)$$

Une phase constante de cette sinusoïde se traduit par une translation $x_0$ des franges. Pour écrire le signal sous la forme demandée,

$$I(P)=K\left[1+V(\theta)\cos\left(2\pi\frac{x-x_0}{\Delta x}\right)\right],$$

on lit **$K=2(I_{0A}+I_{0B})$** et **$\Delta x=i=\lambda_0 f'/a$**. Le coefficient $V$ est le rapport de l’amplitude de modulation au fond moyen. En remplaçant $\sin\theta$ par $\theta$ :

$$\boxed{V(\theta)=\sqrt{1-\frac{4I_{0A}I_{0B}}{(I_{0A}+I_{0B})^2}\sin^2\left(\frac{\pi b\theta}{\lambda_0}\right)}}$$

**Contrôle :** si $I_{0B}$ devient négligeable, on retrouve le contraste unité de l’étoile $A$ seule. Pour deux éclats égaux, la visibilité devient $|\cos(\pi b\theta/\lambda_0)|$ ; une annulation complète est alors possible.

### Q13
> [!INDICATION]
> Identifier ce qui change et ce qui ne change pas si l’on déplace les miroirs d’entrée en laissant les miroirs de sortie en place.

> [!INDICATION]
> Chercher un repère expérimental qui reste identifiable même si le contraste ne s’annule pas. Distinguer ensuite une mesure à une date et un suivi de la paire.

#### Solution

Lorsque $V>0$, **$x_0$ repère un maximum** de la figure résultante ; il n’est défini qu’à un nombre entier d’interfranges près. Ce n’est pas, en général, l’abscisse de l’image d’une étoile. **$\Delta x$ sépare deux maxima consécutifs** : cette longueur dépend de la base de sortie $a$, mais pas de la base d’entrée $b$.

On mesure localement le contraste par

$$V=\frac{I_{\max}-I_{\min}}{I_{\max}+I_{\min}}$$

Puis on le suit en fonction de $b$. À la première opposition des deux systèmes de franges, les maxima de l’un coïncident avec les minima de l’autre. Le contraste passe alors par son premier minimum : $\pi b_1|\theta_\parallel|/\lambda_0=\pi/2$. La séparation angulaire projetée sur la base vaut donc

$$\boxed{|\theta_\parallel|\simeq\frac{\lambda_0}{2b_1}}$$

Le repérage du minimum fonctionne même si une étoile est plus brillante et que ses franges ne sont pas complètement effacées. On peut aussi mesurer l’écart entre deux minima successifs en $b$, qui vaut $\lambda_0/|\theta_\parallel|$.

En orientant la base suivant plusieurs directions, on peut déterminer la séparation sur le ciel à une date donnée. En recommençant à plusieurs dates, on cherche une **trajectoire relative compatible avec une orbite périodique projetée**. Une simple proximité à une date ne distingue pas une binaire d’un alignement fortuit. Il est utile de suivre aussi l’orientation de la paire : pour une orbite circulaire vue de face, la distance apparente ne varie pas, mais la droite joignant les étoiles tourne.

### Q14
> [!INDICATION]
> Dans le plan focal, comparer la position d’un maximum d’ordre donné à celle du premier zéro de l’enveloppe de diffraction d’un seul miroir.

#### Solution

Pour une largeur transverse utile $\ell_\perp$, le premier zéro de diffraction est à un angle de l’ordre de $\lambda_0/\ell_\perp$. Les franges les mieux visibles sont dans le lobe central, de **demi-largeur** $X\simeq f'\lambda_0/\ell_\perp$. L’ordre $k$, à distance $ki$ du centre pour le système de référence, doit être à l’intérieur de ce lobe. Or

$$\frac{X}{i}\simeq\frac{a}{\ell_\perp}$$

Pour obtenir une dizaine de franges **en tout**, réparties de part et d’autre, il faut atteindre environ le cinquième ordre de chaque côté. Cela demande $5i<X$, soit une largeur projetée $\ell_\perp<a/5=0{,}50\ \mathrm m$.

Sur la figure 4, les miroirs auxiliaires sont à $45^\circ$ du faisceau axial. La largeur $\ell$ mesurée sur la surface du miroir a donc pour projection $\ell_\perp=\ell/\sqrt{2}$. La borne pour la largeur du miroir s’en déduit.

$$\boxed{\ell<\frac{\sqrt{2}\,a}{5}\simeq0{,}71\ \mathrm m}$$

Prendre un peu moins que cette borne évite de placer le cinquième ordre au bord sombre du lobe.

> [!METHODE]
> Pour compter des franges sous une enveloppe, calculer séparément l’interfrange et la demi-largeur du lobe. Le quotient donne le nombre d’intervalles **d’un seul côté**. Ici, resserrer chaque ouverture élargit l’enveloppe sans resserrer les franges.

## Partie II — La raie rouge de l’hydrogène

La force coulombienne, comme la gravitation, est centrale et attractive en $1/r^2$. Le modèle de Bohr sélectionne certaines orbites circulaires ; il donne une énergie de transition à laquelle comparer un petit écart spectral.

### II.A — Les raies d’émission de l’atome d’hydrogène

### II.A.1 — Le modèle de Bohr et les raies de Balmer

### Q15
> [!INDICATION]
> Chercher une grandeur vectorielle constante dont la direction impose une contrainte à la position de l’électron.

#### Solution

Le proton est fixe en $O$, et l’électron subit la force $\vec F=-k\vec e_r/r^2$, où $k=e^2/(4\pi\varepsilon_0)>0$. Sa ligne d’action passe toujours par $O$. Le théorème du moment cinétique donne

$$\frac{\mathrm d\vec L_O}{\mathrm dt}=\vec r\times\vec F=\vec 0$$

Le vecteur $\vec L_O$ conserve donc non seulement sa norme, mais aussi sa direction. Or $\vec L_O=\vec r\times m_e\vec v$ est orthogonal à $\vec r$ à tout instant. **Le rayon vecteur demeure dans le plan fixe normal à $\vec L_O$ passant par $O$.** Si $\vec L_O=\vec 0$, aucune direction normale n’est ainsi sélectionnée, mais le mouvement est radial et reste bien plan.

Comme dans l’énoncé, on note $\sigma=\|\vec L_O\|$ la norme du moment cinétique.

### Q16
> [!INDICATION]
> Décomposer la vitesse dans le plan en composantes radiale et orthoradiale. Utiliser la conservation du moment cinétique pour éliminer la vitesse angulaire.

#### Solution

La force coulombienne est conservative, d’énergie potentielle $-k/r$ avec zéro à l’infini. En polaires, la conservation de l’énergie mécanique s’écrit

$$E=\frac12m_e\dot r^2+\frac12m_e r^2\dot\varphi^2-\frac{k}{r}$$

Orientons l’angle dans le sens du mouvement. Comme $\sigma=m_e r^2\dot\varphi$ est constant, le deuxième terme vaut $\sigma^2/(2m_e r^2)$. À moment cinétique fixé, c’est désormais une fonction de la seule position radiale. On obtient l’équation recherchée :

$$\frac12m_e\dot r^2+U_{\rm eff}(r)=E$$

$$\boxed{U_{\rm eff}(r)=\frac{\sigma^2}{2m_e r^2}-\frac{e^2}{4\pi\varepsilon_0 r}}$$

> [!METHODE]
> Le terme positif en $1/r^2$ est de l’énergie cinétique angulaire réécrite, et non une nouvelle interaction. Cette réécriture permet de lire les distances accessibles sur l’inégalité $U_{\rm eff}(r)\leq E$.

### Q17
> [!INDICATION]
> Pour une orbite circulaire, le rayon ne varie pas. Chercher dans le problème radial réduit la condition d’équilibre, puis celle de stabilité.

#### Solution

À $\sigma$ fixé, le mouvement radial est celui d’une coordonnée soumise à la force effective $-U'_{\rm eff}(r)$. Au minimum de $U_{\rm eff}$, cette force est nulle et une petite perturbation du rayon produit une force de rappel. Il s’agit d’un **équilibre radial stable**. Si le rayon est celui du minimum et que la vitesse radiale est nulle, l’électron reste à ce rayon et tourne : l’orbite est circulaire.

La condition d’équilibre donne

$$-\frac{\sigma^2}{m_e r_c^3}+\frac{k}{r_c^2}=0$$

Il en résulte $r_c=\sigma^2/(m_e k)$. La stabilité se vérifie par $U''_{\rm eff}(r_c)=k/r_c^3>0$. En revenant aux constantes électriques, on obtient

$$\boxed{r_c=\frac{4\pi\varepsilon_0 \sigma^2}{m_e e^2}}$$

Au minimum, le terme angulaire vaut $k/(2r_c)$ et le terme d’attraction $-k/r_c$. Il reste $E_c=-k/(2r_c)$, soit

$$\boxed{E_c=-\frac{m_e e^4}{2(4\pi\varepsilon_0)^2\sigma^2}}$$

> [!PIEGE]
> Un électron qui **passe** à $r_c$ avec une vitesse radiale non nulle n’est pas sur l’orbite circulaire. Il faut que l’énergie totale soit égale au minimum, pas seulement que le rayon prenne momentanément cette valeur.

### Q18
> [!INDICATION]
> Introduire les valeurs quantifiées du moment cinétique dans l’énergie circulaire. Pour une émission, identifier lequel des deux niveaux est le plus haut avant de faire la différence.

> [!INDICATION]
> La longueur d’onde concerne un photon émis lors du passage entre deux orbites, pas le mouvement sur une seule orbite.

#### Solution

Avec $\sigma=n\hbar$ et $\hbar=h/(2\pi)$, la formule précédente devient

$$E_n=-\frac{m_e e^4}{8\varepsilon_0^2h^2}\frac{1}{n^2}$$

Le niveau $n=3$ est moins négatif que le niveau $n=2$. L’atome perd de l’énergie lors du passage $3\to2$, et le photon emporte l’énergie positive $E_3-E_2$. En utilisant $1/4-1/9=5/36$, il vient

$$\boxed{\Delta E=\frac{5m_e e^4}{288\varepsilon_0^2 h^2}}$$

La relation de Planck-Einstein $\Delta E=h\nu$ et la relation $\nu=c/\lambda_0$ dans le vide donnent alors

$$\boxed{\lambda_0=\frac{288\varepsilon_0^2 h^3c}{5m_e e^4}}$$

L’énergie du photon est d’environ $3{,}0\times10^{-19}\ \mathrm J$. La longueur d’onde est de l’ordre de $6{,}6\times10^{-7}\ \mathrm m$, en accord avec la raie rouge indiquée.

### II.A.2 — Une correction relativiste

### Q19
> [!INDICATION]
> Déduire l’unité de $e^2/(4\pi\varepsilon_0)$ de celle de l’énergie coulombienne. La comparer à l’unité d’une action multipliée par une vitesse.

#### Solution

Puisque $k/r$ est une énergie, $k=e^2/(4\pi\varepsilon_0)$ a la dimension d’une énergie multipliée par une longueur.

D’autre part, $\hbar$ a pour unité $\mathrm{J\,s}$ et $c$ pour unité $\mathrm{m\,s^{-1}}$. Leur produit s’exprime donc aussi en $\mathrm{J\,m}$. **$\alpha=k/(\hbar c)$ est sans dimension.**

Pour le calcul sans calculatrice, la forme de l’énoncé utilisant $h$ évite les facteurs $\pi$ :

$$\alpha=\frac{(1{,}60\times10^{-19})^2}{2(8{,}85\times10^{-12})(6{,}63\times10^{-34})(3{,}00\times10^8)}$$

On obtient **$\alpha\simeq7{,}3\times10^{-3}$**, d’ordre $10^{-2}$. La petitesse de ce nombre permettra une estimation perturbative.

### Q20
> [!INDICATION]
> Faire le développement de la fonction $(1-u)^{-1/2}$ en la variable $u=v^2/c^2$. À quel ordre en $u$ faut-il s’arrêter ?

#### Solution

En posant $\beta=v/c$, l’expansion à l’ordre quatre en $\beta$ est

$$E=mc^2\left[1+\frac{\beta^2}{2}+\frac{3\beta^4}{8}+o(\beta^4)\right]$$

Le terme indépendant de la vitesse est **l’énergie de repos $E_0=mc^2$**. Le terme quadratique est $mv^2/2$ : on retrouve **l’énergie cinétique classique**, d’où $\kappa=m/2$. Enfin,

$$\boxed{\mu=\frac{3m}{8c^2}}$$

La formule développée est celle de l’énergie de la particule libre à vitesse donnée. Dans l’atome, il faut tenir compte aussi de l’interaction avec le proton ; l’estimation suivante ne prétend pas fournir un nouveau spectre exact.

### Q21
> [!INDICATION]
> Comparer la première correction de vitesse à une énergie de liaison, et non à l’énergie de repos.

> [!INDICATION]
> Sur une orbite circulaire, combiner l’équation radiale et la définition du moment cinétique pour exprimer $v$ sans faire intervenir le rayon.

#### Solution

L’équation radiale donne $m_e v^2=k/r$, alors que le moment cinétique est $\sigma=m_evr$. Il en résulte $\sigma v=k$. En introduisant $\sigma=n\hbar$, on obtient la vitesse réduite

$$\frac{v_n}{c}=\frac{\alpha}{n}$$

L’énergie circulaire classique a pour module $k/(2r)$, donc $m_ev_n^2/2$. Le rapport du terme correctif de Q20 à cette échelle est

$$\frac{3m_e v_n^4/(8c^2)}{m_e v_n^2/2}=\frac34\frac{v_n^2}{c^2}$$

Pour les niveaux considérés, l’énergie de liaison est ainsi d’ordre $m_ec^2\alpha^2$, et la correction d’ordre $m_ec^2\alpha^4$, avec des facteurs dépendant de $n$. En soustrayant les niveaux $3$ et $2$, on conserve ces ordres respectifs ; l’énergie de repos, identique dans les deux états, disparaît. On conclut

$$\boxed{p=2}$$

Numériquement, l’échelle du **rapport** est $\alpha^2\simeq5{,}3\times10^{-5}$. Le signe et le coefficient précis d’une correction de transition ne se déduisent pas de cette seule comparaison de termes.

> [!PIEGE]
> L’ordre quatre du terme en vitesse ne conduit pas à $p=4$ pour le rapport demandé. Le dénominateur est déjà une énergie d’ordre deux en $v/c$.

### II.B — Spectrométrie interférentielle

### II.B.1 — La méthode de Michelson

L’interféromètre transforme un déplacement connu en retard optique. Avant d’interpréter le signal temporel, il faut vérifier ce qui introduit la différence de marche : du verre non compensé et un écart de position des miroirs n’ont pas le même effet sur différentes longueurs d’onde.

### Q22
> [!INDICATION]
> Suivre les deux trajets jusqu’à la même sortie et compter les traversées du **verre** de S. Selon la face traitée, une réflexion peut avoir lieu avant ou après un passage dans le verre.

> [!INDICATION]
> Identifier le bras sur lequel C ajoute un aller-retour. C’est ce bras qui doit avoir le déficit de verre en l’absence de compensation.

#### Solution

Prenons l’entrée suivant $+x$ et la sortie suivant $-y$. Le schéma de trajets suivant isole les opérations utiles au comptage ; une traversée commune éventuelle avant la division est omise.

```text
                       Mf
                       ↑↓
                       C
                       ↑↓
entrée →                S    ⇄    Mm
                       ↓
                     sortie
```

Si la couche réfléchissante est sur la face supérieure (1), tournée vers le bras fixe et C, le faisceau renvoyé d’abord vers $M_f$ est réfléchi sans pénétrer le verre de S. Au retour, il traverse S pour gagner la sortie. Pour le bras mobile, le faisceau traverse S à l’aller ; au retour, il entre dans le verre de S, est réfléchi sur la couche (1) puis ressort du verre.

| Voie | Verre de S | Passages supplémentaires dans C sur le bras |
|---|---:|---:|
| Par $M_f$ | 1 traversée | 2 traversées |
| Par $M_m$ | 3 traversées | 0 traversée |

Le bilan est identique ; ajouter un passage commun dans C ne change pas l’égalité. Avec la couche sur l’autre face, le déficit de verre se trouverait sur l’autre bras et C ne le corrigerait pas. Il faut donc **la face supérieure (1)** pour cette disposition.

Le rôle de C n’est pas seulement d’annuler un retard à une longueur d’onde donnée. Son épaisseur, son orientation et son indice étant les mêmes que ceux de S, les deux voies traversent des épaisseurs de verre optiquement équivalentes, **y compris lorsque l’indice varie avec la longueur d’onde**. La différence de marche restante est alors commandée par les miroirs.

### Q23
> [!INDICATION]
> Construire mentalement l’image d’un miroir à travers la séparatrice. Dans le dispositif déplié, les deux miroirs forment-ils un coin ou une lame à faces parallèles ?

#### Solution

Les miroirs physiques sont perpendiculaires entre eux, mais l’un est vu par réflexion sur la séparatrice inclinée à $45^\circ$. Son image est **parallèle** à l’autre miroir. Le montage équivaut donc optiquement à une lame d’air à faces parallèles, dont l’épaisseur $e_{\rm air}$ s’annule au contact optique.

Pour un rayon incliné de $j$ sur la normale, la différence de marche de cette lame est $2e_{\rm air}\cos j$. Tous les rayons de même inclinaison donnent la même phase indépendamment de leur point de passage. Avec une source étendue, on regroupe donc les rayons **par direction** : les franges sont localisées à l’infini. L’ensemble des directions de même $j$ est un cône d’axe la normale, d’où des **anneaux d’égale inclinaison**.

Une lentille d’observation forme ces anneaux dans son **plan focal image**, autour du point de l’axe. Au contact optique, la différence de marche ne dépend plus de $j$ : l’éclairement est uniforme, sans anneaux distincts.

### Q24
> [!INDICATION]
> Relier d’abord le déplacement mécanique à la variation de chemin sur l’axe. Passer ensuite à la phase et normaliser à l’aide de la mesure avec un seul miroir.

#### Solution

Depuis le contact, l’épaisseur équivalente de la lame d’air est $vt$ en valeur algébrique. Pour le faisceau axial, le déplacement agit à l’aller et au retour. La différence de marche vaut $2vt$, et le déphasage géométrique est donc $4\pi vt/\lambda_0$.

Lorsque l’on bloque un bras, l’autre donne $I_0$. Pour deux bras équilibrés, la moyenne du signal vaut $2I_0$ et l’amplitude de l’oscillation vaut également $2I_0$. Dans la convention usuelle de contact brillant :

$$\boxed{I(t)=2I_0\left[1+\cos\left(\frac{4\pi vt}{\lambda_0}\right)\right]}$$

Ainsi le miroir doit parcourir **$\lambda_0/2$ pour une oscillation complète** ; la période temporelle est $\lambda_0/(2|v|)$. Un déphasage constant de la séparatrice ajouterait une constante à la phase. Par exemple, un contact choisi sombre changerait le signe devant le cosinus, sans changer la période ni les résultats de contraste.

### II.B.2 — La mesure de la structure fine de la raie rouge

### Q25
> [!INDICATION]
> Écrire deux signaux du type de Q24. Les raies ont des fréquences optiques distinctes : quelle grandeur faut-il additionner pour décrire le signal détecté ?

> [!INDICATION]
> Reprendre le calcul de Q12, mais cette fois les phases glissent lentement l’une par rapport à l’autre quand le miroir avance. Développer la différence des inverses des longueurs d’onde.

#### Solution

Après moyenne sur les oscillations optiques, les éclairements des deux raies s’ajoutent. Posons $\phi_j=4\pi vt/\lambda_j$. À un facteur commun de normalisation près, le fond moyen est $I_1+I_2$ et la modulation est

$$I_1\cos\phi_1+I_2\cos\phi_2$$

Comme les périodes sont voisines, la différence de phase varie peu durant une frange. L’amplitude locale $A(t)$ de la modulation donne les extrema locaux par addition ou soustraction au fond moyen. Selon le formulaire, son carré vaut

$$A(t)^2=I_1^2+I_2^2+2I_1I_2\cos(\phi_1-\phi_2)$$

Le contraste est $A(t)/(I_1+I_2)$. En faisant apparaître le sinus du demi-déphasage :

$$C(t)^2=1-\frac{4I_1I_2}{(I_1+I_2)^2}\sin^2\left(\frac{\phi_1-\phi_2}{2}\right)$$

Il reste à relier ce demi-déphasage à la séparation spectrale. Pour $\lambda_1=\lambda_0$ et $\lambda_2=\lambda_0+\Delta\lambda$,

$$
\begin{aligned}
\frac{1}{\lambda_1}-\frac{1}{\lambda_2}
&=\frac{\Delta\lambda}{\lambda_0(\lambda_0+\Delta\lambda)}\\
&\simeq\frac{\Delta\lambda}{\lambda_0^2}.
\end{aligned}
$$

On retrouve bien

$$\boxed{C(t)\simeq\sqrt{1-\frac{4I_1I_2}{(I_1+I_2)^2}\sin^2\left(\frac{2\pi vt\,\Delta\lambda}{\lambda_0^2}\right)}}$$

Lorsque les modulations coïncident, les amplitudes s’ajoutent : **$C_{\max}=1$**. Lorsqu’elles sont en opposition, seule leur différence subsiste. Comme $I_1>I_2$,

$$\boxed{C_{\min}=\frac{I_1-I_2}{I_1+I_2}}$$

> [!METHODE]
> Le battement observé est celui de deux systèmes de franges dans le signal du détecteur. Il ne nécessite pas que les deux raies soient cohérentes entre elles. Comme en I.B, la valeur du minimum renseigne sur les poids relatifs des deux contributions.

### Q26
> [!INDICATION]
> Deux mesures différentes sont fournies pour le même minimum : sa profondeur et sa position. Les exploiter séparément.

> [!INDICATION]
> La décroissance est progressive depuis le contact. Quel minimum de l’enveloppe faut-il retenir ? Vérifier que la longueur donnée est un déplacement du miroir, et non une différence de marche.

#### Solution

Notons $\rho=I_2/I_1$. La profondeur du minimum donne $C_{\min}=(1-\rho)/(1+\rho)$. En isolant $\rho$ et en prenant $C_{\min}=0{,}15$, on trouve

$$\boxed{\rho=\frac{1-C_{\min}}{1+C_{\min}}\simeq0{,}74}$$

Pour la position, le contraste part de son maximum au contact et décroît jusqu’à la valeur indiquée. C’est donc la première opposition de phase des modulations. Le demi-déphasage qui intervient dans le sinus de Q25 atteint $\pi/2$, et non $\pi$. Avec $x=|vt|$, cela donne

$$2\pi x\frac{|\Delta\lambda|}{\lambda_0^2}\simeq\frac{\pi}{2}$$

La séparation spectrale relative vaut donc

$$\frac{|\Delta\lambda|}{\lambda_0}\simeq\frac{\lambda_0}{4x}$$

En utilisant la **longueur d’onde de la raie rouge**, $656\ \mathrm{nm}$, et $x=8{,}5\times10^{-3}\ \mathrm m$, on obtient

$$\boxed{\frac{|\Delta\lambda|}{\lambda_0}\simeq1{,}9\times10^{-5}}$$

L’écart absolu n’est que d’environ $0{,}013\ \mathrm{nm}$. Le contraste détermine le module de l’écart, pas son signe. Pour comparer à la mécanique, on utilise $E_\gamma=hc/\lambda$ : une petite variation relative de longueur d’onde donne, au premier ordre, la même variation relative d’énergie en module. Le résultat mesuré est inférieur à $\alpha^2\simeq5{,}3\times10^{-5}$ d’un facteur de l’ordre de l’unité. **Il y a accord d’échelle, non prédiction quantitative du doublet.**

> [!PIEGE]
> Un minimum isolé, sans suivi depuis le contact, pourrait être d’ordre plus élevé. C’est la décroissance observée depuis le départ qui autorise à choisir le premier minimum et à lever cette ambiguïté.

## Bilan

- **Réduire le problème mécanique à la bonne coordonnée.** Pour les étoiles, c’est $\overrightarrow{AB}$ qui vérifie l’équation de Kepler avec la masse totale. Pour l’électron, c’est le rayon à moment cinétique fixé qui permet la lecture du potentiel effectif.
- **Distinguer la frange et son contraste.** Dans le télescope, $\lambda_0 f'/a$ fixe l’interfrange, tandis que $b\theta$ règle le décalage entre les deux systèmes. Dans le Michelson, un déplacement de $\lambda_0/2$ donne une frange, mais il faut un déplacement beaucoup plus grand pour que les franges des deux raies passent de la coïncidence à l’opposition.
- **Exploiter deux informations indépendantes.** La profondeur du minimum mesure un rapport d’intensités ; sa position mesure une séparation angulaire ou spectrale. Cet argument reste utilisable si les contributions sont inégales et que les franges ne disparaissent jamais complètement.
- **Vérifier les facteurs deux par leur origine physique.** Séparation des étoiles ou rayon barycentrique, demi-largeur ou largeur totale d’un lobe, déplacement d’un miroir ou chemin aller-retour : un schéma de ces longueurs est plus fiable que la mémorisation de chaque formule finale.
