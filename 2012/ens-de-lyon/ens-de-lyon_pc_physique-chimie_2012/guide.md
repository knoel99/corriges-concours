# ENS de Lyon PC — Physique-chimie 2012 · Corrigé guidé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | GPT-6.2 Sol | max · standard | non renseignée | — |

## Présentation du sujet

Cette épreuve de cinq heures, avec calculatrice autorisée, porte sur la résonance magnétique nucléaire du proton. Les deux parties se rédigent sur des copies distinctes. Les 35 questions de physique construisent le signal RMN et la façon de le mesurer. Les 38 questions principales de chimie font utiliser ce signal pour identifier, synthétiser et doser des phtalates. Les titres de section permettent de repérer les questions dont le numéro se répète en chimie.

En physique, les parties I à III se suivent. Le mouvement dans le champ statique fournit la pulsation du repère tournant, qui simplifie ensuite l’excitation continue et les impulsions. La partie IV est abordable indépendamment avec la loi de Faraday, les impédances et la multiplication de signaux. En chimie, les parties V et VIII mobilisent surtout l’intégration et l’attribution des signaux. Les parties VI et VII suivent des transformations d’aromatiques, d’organomagnésiens et de dérivés d’acides carboxyliques.

Commencez par les applications directes, comme l’indice d’insaturation de V.Q1, l’évaluation du champ de I.Q8 ou le bilan des courants de IV.Q30. Laissez du temps pour III.B.Q29 et VI.B.Q1–Q3, où un schéma de phases ou un tableau de couplages est rapide à préparer et évite de recommencer les calculs. Pour les figures, relevez d’abord avec leur unité les valeurs dont vous avez besoin, puis formulez l’argument qui relie chacune à la conclusion.

Cherchez chaque question avant d’ouvrir une indication. Lorsqu’il y en a deux, utilisez la première pour choisir un outil, puis la seconde si la mise en équation bloque.

## Partie physique — Principe de la résonance magnétique nucléaire

## I — Introduction

### I.A — Relation moment magnétique–moment cinétique

**Rappel de cours.** Le moment cinétique orbital est le produit vectoriel du rayon vecteur et de la quantité de mouvement. Le moment d’une boucle mince parcourue par un courant est le courant multiplié par sa surface orientée. Utilisez la même orientation pour compter le courant algébrique et pour choisir la normale à la boucle. Cette convention porte à elle seule le signe de la charge.

### Q1

> [!INDICATION]
> Dessinez le rayon vecteur et la quantité de mouvement dans la base locale de l’orbite. Calculez leur produit vectoriel en vous servant de l’orientation de la base.

#### Solution

La vitesse est $v\vec u_\theta$ et le rayon vecteur $r\vec u_r$. Le moment cinétique en $O$ vaut

$$\boxed{\vec\ell=m_e rv\,\vec u_z}$$

### Q2

> [!INDICATION]
> Fixez le sens positif du courant par le sens de parcours de l’orbite. Combien de charge algébrique passe au même endroit pendant un tour et combien de temps dure ce tour ?

#### Solution

La charge $q_e$ traverse une section de l’orbite par période $2\pi r/v$. Dans le sens de $\vec u_\theta$, le courant algébrique vaut

$$\boxed{I=\frac{q_e v}{2\pi r}}$$

> [!PIEGE]
> Le flux de charge compte la charge algébrique. Une charge négative se déplaçant dans le sens choisi fournit un courant négatif dans cette convention.

### Q3

> [!INDICATION]
> Reliez le moment d’une spire à son aire et à son courant. Comparez les puissances de $r$ et de $v$ avec celles du moment cinétique.

#### Solution

La surface orientée de la boucle vaut $\pi r^2\vec u_z$. Son moment magnétique est

$$\vec\mu=I\pi r^2\vec u_z$$

La comparaison avec Q1 donne $\vec\mu=\gamma_e^{\rm c}\vec\ell$, avec

$$\boxed{\gamma_e^{\rm c}=\frac{q_e}{2m_e}}$$

Le signe négatif de $q_e$ rend les deux moments antiparallèles.

### Q4

> [!INDICATION]
> Appliquez le facteur donné dans la question au résultat du modèle de la boucle, puis remplacez la charge de l’électron par sa valeur algébrique. Vérifiez l’unité avec $\mathrm{T}=\mathrm{kg\,C^{-1}\,s^{-1}}$.

#### Solution

En appliquant le doublement demandé par l’énoncé avec $q_e=-e$,

$$\gamma_e=-\frac{e}{m_e}$$

$$\boxed{\gamma_e\simeq-1{,}76\times10^{11}\ \mathrm{s^{-1}\,T^{-1}}}$$

Ce facteur doublé correspond physiquement au spin de l’électron à l’approximation considérée. Le seul moment cinétique orbital conserve le facteur de Q3.

### I.B — Relaxation nucléaire

**Rappel de cours.** Le théorème du moment cinétique relie un couple à la dérivée du moment cinétique. Dans un champ uniforme, le couple magnétique peut agir même quand le gradient est nul et que la force s’annule. Pour reconnaître une précession, cherchez une équation de la forme $\dot{\vec A}=\vec\Omega\times\vec A$. Son produit scalaire avec $\vec A$ donne la conservation de sa norme, et son produit scalaire avec $\vec\Omega$ donne la conservation de la composante axiale lorsque $\vec\Omega$ est fixe.

### Q5

> [!INDICATION]
> Écrivez le moment de chaque proton à l’aide du rapport gyromagnétique donné. Quelle opération forme le moment global de l’échantillon ?

#### Solution

Le moment global est la somme des moments des $N$ protons.

$$\boxed{\vec M=\gamma\sum_{i=1}^N\vec\ell_i}$$

### Q6

> [!INDICATION]
> Examinez séparément ce qui dépend du champ lui-même et ce qui dépend du gradient de champ. Appliquez le théorème du moment cinétique à chaque proton, puis sommez les contributions.

#### Solution

Le champ uniforme a un gradient nul, donc $\vec F_i=\vec 0$. Le couple sur le proton vaut $\vec\Gamma_i=\gamma\vec\ell_i\times\vec B_0$. On somme les équations du moment cinétique et on multiplie par $\gamma$.

$$\boxed{\left.\frac{\mathrm d\vec M}{\mathrm dt}\right|_{R_0}=\gamma\vec M\times\vec B_0}$$

### Q7

> [!INDICATION]
> Inversez l’ordre des vecteurs dans le produit vectoriel pour identifier le vecteur rotation. Vérifiez ensuite la constance des projections et de la norme que suppose une rotation autour de cet axe.

#### Solution

L’équation de Q6 est de la forme $\dot{\vec M}=\vec\omega_0\times\vec M$, avec

$$\boxed{\vec\omega_0=-\gamma B_0\vec u_z}$$

La norme et la projection sur $Oz$ sont constantes. La composante transverse effectue une rotation uniforme autour de $Oz$. L’aimantation reste fixe si cette composante est nulle.

### Q8

> [!INDICATION]
> Utilisez la définition d’une période de rotation pour passer de la pulsation signée à la fréquence positive. Le rapport gyromagnétique fourni correspond à une pulsation par tesla.

#### Solution

La fréquence est $\nu_0=|\omega_0|/(2\pi)$, avec $\omega_0=-\gamma B_0$.

$$B_0=\frac{2\pi\nu_0}{\gamma}$$

$$\boxed{B_0\simeq7{,}03\ \mathrm T}$$

Ce champ est bien supérieur à celui d’un aimant permanent ordinaire. Un électroaimant supraconducteur fournit cette gamme de champs dans un spectromètre de RMN à haut champ.

### Q9

> [!INDICATION]
> Ajoutez le couple de relaxation à l’équation du moment cinétique, puis utilisez de nouveau la proportionnalité entre les moments. Cherchez un mécanisme qui permette l’échange d’énergie avec le milieu.

#### Solution

La somme des couples de relaxation, multipliée par $\gamma$, donne

$$\boxed{\vec M_{\rm eq}=N\gamma\vec\ell_{\rm eq}}$$

$$\boxed{\left.\frac{\mathrm d\vec M}{\mathrm dt}\right|_{R_0}=\gamma\vec M\times\vec B_0+\frac{\vec M_{\rm eq}-\vec M}{\tau}}$$

Les champs locaux fluctuants dus aux mouvements moléculaires peuvent coupler les spins à leur environnement. L’échange d’énergie qui en résulte permet le retour à l’équilibre thermique.

## II — Résonance magnétique en irradiation continue

Dans le laboratoire, la direction du champ RF tourne. Le choix d’un repère qui suit ce champ le rend fixe. On étudie alors les trois composantes de l’aimantation en régime stationnaire, puis leur variation avec la fréquence.

**Rappel de cours.** La dérivation d’un vecteur dans un repère tournant fait intervenir le produit vectoriel du vecteur rotation avec ce vecteur. Pour écrire l’équation dans le repère tournant, on isole la dérivée relative. Le terme associé à la rotation du repère porte sur l’axe commun $Oz$. On retrouve la contribution du champ transverse dans la direction $OX$ et le terme de relaxation fait décroître les écarts à l’équilibre. Le décalage de pulsation s’exprime en $\mathrm{rad\,s^{-1}}$. Pour former le facteur de qualité, exprimez la largeur et la fréquence centrale dans la même unité.

### Q10

> [!INDICATION]
> Additionnez les deux couples magnétiques. Faites apparaître les vecteurs rotation introduits dans l’énoncé en mettant l’aimantation en second dans chaque produit vectoriel.

#### Solution

On additionne les deux couples magnétiques, la relaxation étant introduite à Q12.

$$\boxed{\left.\frac{\mathrm d\vec M}{\mathrm dt}\right|_{R_0}=(\vec\omega_0+\vec\omega_1)\times\vec M}$$

Ici $\vec\omega_1=-\gamma\vec B_1$.

### Q11

> [!INDICATION]
> Partez de la formule de transport donnée à la page 2. Le champ transverse a une direction fixe dans $R_1$, ce qui permet de rassembler les termes selon $\vec u_X$ et $\vec u_Z$.

#### Solution

La dérivée dans $R_1$ s’obtient en retranchant $\omega\vec u_Z\times\vec M$ à la dérivée dans $R_0$. On pose $\omega_1=-\gamma B_1$.

$$\boxed{\left.\frac{\mathrm d\vec M}{\mathrm dt}\right|_{R_1}=\bigl[\omega_1\vec u_X+(\omega_0-\omega)\vec u_Z\bigr]\times\vec M}$$

### Q12

> [!INDICATION]
> Calculez les trois composantes du produit vectoriel dans la base directe $(\vec u_X,\vec u_Y,\vec u_Z)$. Ajoutez ensuite les projections du vecteur qui pointe vers l’état d’équilibre.

#### Solution

En projetant le produit vectoriel de Q11 puis en ajoutant le terme de relaxation dans chaque direction, on obtient

$$\boxed{\dot M_X=(\omega-\omega_0)M_Y-\frac{M_X}{\tau}}$$

$$\boxed{\dot M_Y=-(\omega-\omega_0)M_X-\omega_1 M_Z-\frac{M_Y}{\tau}}$$

$$\boxed{\dot M_Z=\omega_1 M_Y+\frac{M^\star-M_Z}{\tau}}$$

> [!METHODE]
> Un contrôle rapide consiste à ôter mentalement les deux champs effectifs. Les projections transverses doivent décroître et la projection longitudinale doit tendre vers la valeur d’équilibre.

### Q13

> [!INDICATION]
> Faites d’abord tendre l’amplitude du champ RF vers zéro dans la solution stationnaire.

> [!INDICATION]
> Pour tracer les courbes, centrez l’axe horizontal en $\omega_0$. Rassemblez les termes quadratiques dans un même dénominateur, puis examinez la parité, les valeurs au centre et les asymptotes.

#### Solution

Lorsque $B_1$ tend vers zéro, l’expression stationnaire (2) donne $\vec M\to M^\star\vec u_Z$. Ainsi **$M^\star=M_{\rm eq}$**.

Pour le tracé, posons $x=\tau(\omega-\omega_0)$ et $h=-\tau\omega_1>0$. Le dénominateur commun est $D=1+h^2+x^2$.

| Composante normalisée | Forme | Repères du tracé |
|---|---|---|
| $M_X/M^\star=hx/D$ | Dispersion impaire | Négative pour $x<0$, nulle à l’origine, positive pour $x>0$. Extrema en $x=\pm\sqrt{1+h^2}$ et limite nulle aux deux extrémités. |
| $M_Y/M^\star=h/D$ | Pic lorentzien pair | Maximum $h/(1+h^2)$ à l’origine et limite nulle aux deux extrémités. |
| $M_Z/M^\star=1-h^2/D$ | Creux lorentzien pair | Minimum $1/(1+h^2)$ à l’origine et limite $1$ aux deux extrémités. |

À la résonance, l’excitation transverse produit la plus grande composante $M_Y$ et réduit le plus l’aimantation longitudinale.

### Q14

> [!INDICATION]
> Évaluez le pic à désaccord nul. Il ne reste qu’une variable sans dimension, proportionnelle à l’amplitude RF. Étudiez les variations de la fonction correspondante sur les valeurs positives de cette variable.

#### Solution

La hauteur normalisée du pic est $h/(1+h^2)$. Sa dérivée est $(1-h^2)/(1+h^2)^2$, donc le maximum pour $h\geq 0$ est atteint pour **$|\tau\omega_1|=1$**.

$$B_1=\frac{1}{\gamma\tau}$$

$$\boxed{B_1\simeq3{,}7\times10^{-7}\ \mathrm T}$$

### Q15

> [!INDICATION]
> Divisez la hauteur du pic par deux et cherchez les deux fréquences correspondantes de part et d’autre du centre. Utilisez ensuite leur différence pour le facteur de qualité.

#### Solution

Pour $h=1$, la demi-hauteur est atteinte lorsque $2+x^2=4$. La largeur totale en pulsation est $2\sqrt 2/\tau$.

$$\Delta\nu_Y=\frac{\sqrt 2}{\pi\tau}$$

$$\boxed{\Delta\nu_Y\simeq45\ \mathrm{Hz}}$$

$$Q_Y=\frac{\nu_0}{\Delta\nu_Y}$$

$$\boxed{Q_Y\simeq6{,}7\times10^6}$$

La résonance occupe une fraction d’environ $1{,}5\times10^{-7}$ de la fréquence centrale.

> [!PIEGE]
> La distance du centre à l’un des points à mi-hauteur est une demi-largeur. Pour passer d’un intervalle de pulsations à un intervalle de fréquences, divisez sa largeur par $2\pi$.

### Q16

> [!INDICATION]
> Fixez le désaccord à zéro et utilisez l’amplitude RF trouvée précédemment. Pour localiser le vecteur, précisez son plan, le signe des composantes et son angle avec la direction du champ statique.

#### Solution

Avec $x=0$ et $h=1$,

$$\boxed{\vec M=\frac{M_{\rm eq}}{2}(\vec u_Y+\vec u_Z)}$$

Le vecteur est dans le plan $YZ$, à $45^\circ$ de $+Z$ en direction de $+Y$. Sa norme est $M_{\rm eq}/\sqrt 2$.

### Q17

> [!INDICATION]
> Décomposez la projection sur un axe d’une rotation plane en deux vecteurs qui tournent en sens opposés. Dans le repère en résonance, identifiez celui qui conserve sa direction.

> [!INDICATION]
> Comparez les amplitudes du champ appliqué et de la composante utile. Reportez ensuite la condition d’optimisation de Q14 sur cette dernière.

#### Solution

Le champ rectiligne est la somme de deux champs circulaires de même amplitude qui tournent en sens opposés.

$$B'_1\cos(\omega t)\vec u_x=\frac{B'_1}{2}\bigl(\cos(\omega t)\vec u_x+\sin(\omega t)\vec u_y\bigr)+\frac{B'_1}{2}\bigl(\cos(\omega t)\vec u_x-\sin(\omega t)\vec u_y\bigr)$$

Près de la résonance, la composante qui tourne comme la précession reste presque fixe dans le repère des spins. L’autre oscille à une pulsation voisine de $2|\omega_0|$ dans ce repère et s’y moyenne au premier ordre. L’amplitude efficace est donc $B'_1/2$.

$$\boxed{B'_{1,\rm opt}=\frac{2}{\gamma\tau}}$$

Elle vaut environ $7{,}5\times10^{-7}\ \mathrm T$.

## III — Résonance magnétique en irradiation pulsée

### III.A — Action d’une impulsion sur l’aimantation

Le calcul comporte deux problèmes de Cauchy. Le premier commence à l’équilibre au début de l’impulsion. Le second reprend l’état final du premier et utilise un champ RF désormais éteint.

**Rappel de cours.** Une rotation uniforme autour d’un axe conserve la composante parallèle à cet axe et transforme les deux composantes perpendiculaires par une rotation plane. Après extinction, deux évolutions se superposent dans le repère fixe, une rotation rapide et une variation lente de l’enveloppe. En fréquence, la multiplication d’un signal lent par une sinusoïde déplace son spectre au voisinage de la porteuse. La résolution demande une durée d’observation suffisante pour distinguer deux fréquences voisines.

### Q18

> [!INDICATION]
> Éliminez dans le système de Q12 les termes sans effet pendant l’impulsion. Quelle composante du vecteur rotation effectif subsiste ?

> [!INDICATION]
> Suivez le signe de la dérivée initiale de la composante $Y$. Ce signe fixe le sens du sinus dans la solution obtenue en résolvant les deux équations couplées.

#### Solution

Pendant l’impulsion, $\omega=\omega_0$ et les termes de relaxation sont négligés. Dans $R_1$,

$$\dot M_X=0$$

$$\dot M_Y=-\omega_1 M_Z$$

$$\dot M_Z=\omega_1 M_Y$$

Avec $\vec M(0)=M_{\rm eq}\vec u_Z$, la solution est

$$M_X(t)=0$$

$$M_Y(t)=-M_{\rm eq}\sin(\omega_1t)$$

$$M_Z(t)=M_{\rm eq}\cos(\omega_1t)$$

**L’aimantation tourne autour de $OX$**, vers $+Y$ au début puisque $\omega_1<0$. Sa norme reste égale à $M_{\rm eq}$.

### Q19

> [!INDICATION]
> Exprimez l’angle accumulé par une rotation uniforme pendant la durée de l’impulsion. Utilisez des radians et vérifiez la position de départ à chaque fois que vous fixez un angle de basculement.

#### Solution

L’angle orienté autour de $+X$ est $\delta\theta=\omega_1\delta T$. Un quart de tour vers $+Y$ demande

$$\delta T_{90}=\frac{\pi}{2\gamma B_1}$$

$$\boxed{\delta T_{90}\simeq9{,}0\ \mathrm{\mu s}}$$

### Q20

> [!INDICATION]
> Écrivez l’état atteint à la fin de l’impulsion, puis décalez l’origine des temps. Pour la composante longitudinale, résolvez l’équation sur l’écart à sa valeur d’équilibre.

#### Solution

Après l’impulsion, $\omega_1=0$ et le repère tourne toujours à $\omega_0$. Pour $t_+=t-\delta T_{90}$,

$$\dot M_X=-\frac{M_X}{\tau}$$

$$\dot M_Y=-\frac{M_Y}{\tau}$$

$$\dot M_Z=\frac{M_{\rm eq}-M_Z}{\tau}$$

L’état initial est $M_{\rm eq}\vec u_Y$. Les composantes sont

$$M_X(t_+)=0$$

$$M_Y(t_+)=M_{\rm eq}\mathrm e^{-t_+/\tau}$$

$$M_Z(t_+)=M_{\rm eq}(1-\mathrm e^{-t_+/\tau})$$

Dans $R_1$, l’extrémité du vecteur suit le segment de $M_{\rm eq}\vec u_Y$ à $M_{\rm eq}\vec u_Z$.

### Q21

> [!INDICATION]
> Tournez la projection transverse de l’angle que le repère accumule dans le laboratoire. Au nouvel instant zéro, le repère tournant peut déjà avoir une phase.

> [!INDICATION]
> Pour le tracé, préparez deux courbes enveloppes. Placez ensuite des points sur la sinusoïde à des intervalles d’un quart de période et multipliez leurs ordonnées par l’enveloppe.

#### Solution

On note $\phi_+$ l’angle de $OX$ par rapport à $Ox$ à l’extinction de l’impulsion. Il était aligné sur $Ox$ à $t=0$ si la phase initiale du champ RF a été choisie nulle, ce qui donne alors $\phi_+=\omega_0\delta T_{90}$.

$$\boxed{M_x(t_+)=-M_{\rm eq}\mathrm e^{-t_+/\tau}\sin(\omega_0 t_++\phi_+)}$$

$$M_y(t_+)=M_{\rm eq}\mathrm e^{-t_+/\tau}\cos(\omega_0 t_++\phi_+)$$

$$M_z(t_+)=M_{\rm eq}(1-\mathrm e^{-t_+/\tau})$$

Le tracé de $M_x$ est une sinusoïde de période $1/\nu_0$ entre les deux enveloppes $\pm M_{\rm eq}\mathrm e^{-t_+/\tau}$. Avec une référence de phase prise à $t_+=0$, elle part de zéro et croît au début puisque $\omega_0<0$.

| $t_+$ | $0$ | $1/(4\nu_0)$ | $1/(2\nu_0)$ | $3/(4\nu_0)$ | $1/\nu_0$ |
|---|---:|---:|---:|---:|---:|
| $M_x$ rapporté à l’enveloppe positive | $0$ | $+1$ | $0$ | $-1$ | $0$ |

### Q22

> [!INDICATION]
> Quelle opération transforme un enregistrement temporel numérisé en spectre ? Pensez à la durée pendant laquelle le signal reste cohérent et au lien entre durée et largeur.

> [!INDICATION]
> Pour trouver un coefficient précis, transformez d’abord une exponentielle décroissante complexe, définie uniquement après l’impulsion. Considérez la composante d’absorption du profil, après réglage de la phase.

#### Solution

On enregistre et numérise le signal de précession libre, généralement après démodulation, puis on calcule sa transformée de Fourier. Une fois la phase réglée, la composante d’absorption de la raie à fréquence positive a le profil

$$L(\nu)\propto\frac{1}{1+4\pi^2\tau^2(\nu-\nu_0)^2}$$

Il est obtenu en prenant la partie réelle de la transformée du signal complexe causal $\mathrm e^{-t_+/\tau}\mathrm e^{2\pi\mathrm i\nu_0 t_+}$. Les deux demi-hauteurs sont à $1/(2\pi\tau)$ du centre.

$$\boxed{\delta\nu=\frac{1}{\pi\tau}}$$

L’ordre de grandeur est l’inverse de la durée de cohérence du signal.

### Q23

> [!INDICATION]
> Imaginez deux profils semblables dont vous rapprochez les centres. Quelle largeur comparez-vous à l’écart entre les centres si vous souhaitez les distinguer ?

#### Solution

Pour des raies d’intensités comparables, une résolution usuelle exige un écart de l’ordre de leur largeur à mi-hauteur. Avec $\tau\simeq1\ \mathrm s$,

$$\Delta\nu_{\min}\sim\frac{1}{\pi\tau}$$

$$\boxed{\Delta\nu_{\min}\sim0{,}3\ \mathrm{Hz}}$$

Ce seuil est un ordre de grandeur dans le modèle de relaxation libre. Il dépend aussi du rapport des intensités, du bruit et de la durée d’acquisition.

### Q24

> [!INDICATION]
> Dans la figure 2 du PDF, comparez l’écart entre deux pics voisins d’un même massif à la graduation d’un ppm. Transformez cet écart en hertz avec la définition de l’axe, puis confrontez-le à la largeur naturelle.

#### Solution

À $300\ \mathrm{MHz}$, un écart de $1\ \mathrm{ppm}$ représente $300\ \mathrm{Hz}$.

$$\Delta\nu=10^{-6}\nu_0|\Delta\delta|$$

Les raies voisines dans les multiplets de la figure 2 sont séparées de quelques centièmes de ppm à un dixième de ppm à la précision du tracé. Cela représente au moins plusieurs hertz sur cette échelle à $300\ \mathrm{MHz}$, largement au-dessus de la largeur naturelle estimée. **La structure fine est résoluble dans les conditions idéales de la question.**

### III.B — Effet d’une inhomogénéité de champ

**Rappel de cours.** La fréquence de Larmor suit la valeur locale du champ statique. La phase accumulée est l’intégrale de l’écart de pulsation dans le repère tournant. L’aimantation transverse est une somme vectorielle, ce qui permet à des moments de norme appréciable de donner un signal global faible s’ils sont déphasés. Un déphasage statique est reproductible au cours de deux intervalles successifs. Cette propriété est à exploiter entre les impulsions de l’écho de spin de la figure 3.

### Q25

> [!INDICATION]
> Évaluez la fréquence de Larmor pour les deux champs extrêmes. Leur différence établit l’étendue de fréquences possibles pour une aimantation initialement cohérente.

#### Solution

La fréquence locale est $\gamma B_{0i}/(2\pi)$. L’intervalle des fréquences locales a donc pour largeur

$$\boxed{\Delta_B\nu=\frac{\gamma\,\delta B_0}{2\pi}}$$

### Q26

> [!INDICATION]
> Inversez la formule de Q25. Une comparaison relative avec le champ statique de Q8 permet d’apprécier la petitesse de cette inhomogénéité.

#### Solution

$$\delta B_0=\frac{2\pi\,\Delta_B\nu}{\gamma}$$

$$\boxed{\delta B_0\simeq2{,}3\times10^{-7}\ \mathrm T}$$

Cela représente environ $3{,}3\times10^{-8}$ du champ principal. Une très faible variation relative suffit à dépasser la largeur naturelle.

### Q27

> [!INDICATION]
> Comparez la rotation locale au mouvement du repère tournant. Examinez le signe que prend cette différence lorsque le champ local est au-dessus ou au-dessous de sa valeur centrale.

#### Solution

La pulsation locale de laboratoire est $-\gamma B_{0i}$. Après soustraction de la rotation de $R_1$,

$$\boxed{\left.\frac{\mathrm d\vec\mu_i}{\mathrm dt}\right|_{R_1}=\delta\omega_i\vec u_Z\times\vec\mu_i}$$

La projection sur $OZ$ et la norme restent constantes. La projection transverse tourne à la pulsation algébrique $\delta\omega_i$, de signe opposé de part et d’autre de $B_0$.

### Q28

> [!INDICATION]
> Calculez les phases des deux spins extrêmes pour une même phase au départ. Quelle dispersion angulaire suffit pour que de nombreuses directions différentes se compensent dans la somme ?

> [!INDICATION]
> Si vous voulez préciser l’ordre de grandeur, imaginez une distribution uniforme des fréquences locales et faites la moyenne des phaseurs sur leur intervalle.

#### Solution

À la sortie de l’impulsion courte, les phases transverses sont alignées. La différence de phase entre les deux extrémités de l’intervalle des champs croît ensuite comme

$$\boxed{\delta\theta=\gamma\,\delta B_0\,t_+}$$

Quand l’étalement atteint $2\pi$, la somme transverse d’une population répartie sur l’intervalle est fortement réduite.

$$\boxed{\Delta T\sim\frac{2\pi}{\gamma\,\delta B_0}}$$

On trouve environ $0{,}10\ \mathrm s$ pour $10\ \mathrm{Hz}$. Pour une distribution uniforme des fréquences, le facteur de déphasage est $\sin(\pi\Delta_B\nu t_+)/(\pi\Delta_B\nu t_+)$ et $\Delta T$ en est le premier zéro. Le profil précis dépend de la distribution.

### Q29

> [!INDICATION]
> Dans le plan $XY$, identifiez l’effet de la rotation de $180^\circ$ autour de $X$ sur les parties réelle et imaginaire d’un phaseur. Écrivez la phase juste avant et juste après la première impulsion.

> [!INDICATION]
> Après cette impulsion, additionnez la phase accumulée avec la même pulsation locale qu’au départ. Cherchez un instant où le coefficient de cette pulsation dans la phase s’annule.

> [!INDICATION]
> Pour la suite, répétez la transformation à chaque retournement. Repérez les instants où les phases sont regroupées et suivez l’amplitude signée, puis son évolution en valeur absolue.

#### Solution

**a) Retournement.** Le complexe représente $\mu_X+\mathrm i\mu_Y$. La rotation de $\pi$ autour de $OX$ conserve $\mu_X$ et renverse $\mu_Y$. Elle conjugue donc le complexe au temps $T$. La précession suivante ajoute $\delta\omega^\pm(t- T)$ à la phase.

$$\boxed{\mu^\pm(t)=\mu\exp\!\left(\mathrm i\left[\delta\omega^\pm(t-2T)-\frac{\pi}{2}\right]\right)}$$

Cette expression vaut pour $t\geq T$ après le retournement instantané.

**b) Premier écho.** La phase est indépendante de $\delta\omega^\pm$ à **$t^\ast=2T$**. Les deux moments, comme l’ensemble des moments transverses, pointent vers $-Y$. La relaxation donne pour chacun

$$\boxed{\mu_Y^\pm(2T)=-\mu\,\mathrm e^{-2T/\tau}}$$

**c) Train d’échos.** La $k$-ième impulsion de $180^\circ$ survient vers $(2k-1)T$. Entre cette impulsion et la suivante, chaque phase est de la forme $(-1)^k\pi/2+\delta\omega_i(t-2kT)$. Le signal décroît lorsque les phases s’étalent et forme un nouveau lobe quand elles se reconcentrent autour de chaque instant $2kT$. Les sommets alternent de signe pour des impulsions toutes autour de $OX$.

| Temps | $0$ | $2T$ | $4T$ | $6T$ |
|---|---|---|---|---|
| $M_Y$ au centre de l’écho | $M_{\rm eq}$ | $-M_{\rm eq}\mathrm e^{-2T/\tau}$ | $M_{\rm eq}\mathrm e^{-4T/\tau}$ | $-M_{\rm eq}\mathrm e^{-6T/\tau}$ |

L’allure est celle de lobes centrés sur ces instants, avec une largeur de l’ordre de $\Delta T$. Les valeurs absolues des échos suivent $M_{\rm eq}\mathrm e^{-t/\tau}$. La pente de leur logarithme en fonction du temps est **$-1/\tau$**.

> [!METHODE]
> Sur un diagramme phase–temps, tracez une droite de pente $\delta\omega_i$ pour chaque spin entre deux impulsions. Au retournement, reportez le point à l’ordonnée opposée et gardez la même pente pendant l’intervalle libre suivant.

## IV — Aspect expérimental de la résonance magnétique (irradiation continue)

La bobine convertit une variation de flux en tension et le circuit accordé favorise la bande utile. Un multiplieur et un filtre passe-bas transposent ensuite le signal à des fréquences que la carte d’acquisition peut exploiter.

**Rappel de cours.** Pour un dipôle série en régime sinusoïdal, les impédances s’additionnent. La loi de Faraday porte sur la dérivée du flux et exige de conserver la convention de signe de la maille. La résonance en courant du RLC série survient lorsque les réactances se compensent. Pour la détection synchrone, le produit de deux sinusoïdes crée une composante à la somme et une autre à la différence des pulsations. Utilisez ce résultat une fois avec une référence en phase et une fois avec une référence en quadrature.

### Q30

> [!INDICATION]
> Sur la figure 4, identifiez la maille qui porte le courant. Introduisez une charge de condensateur et ajoutez l’effet du flux imposé dans la loi de Faraday. Dérivez ensuite la relation de maille.

#### Solution

Le flux total de la bobine comprend $Li$ et le flux imposé $\phi_x$. La f.é.m. due à ce dernier vaut $-\dot\phi_x$. En notant $q$ la charge du condensateur avec $\dot q=i$, la maille donne

$$L\dot i+(r+R)i+\frac{q}{C}=-\dot\phi_x$$

$$\boxed{L\ddot i+(r+R)\dot i+\frac{i}{C}=-\ddot\phi_x}$$

### Q31

> [!INDICATION]
> En régime harmonique, remplacez la dérivation temporelle par une multiplication par $\mathrm i\omega$. Identifiez la partie de l’impédance du circuit que le condensateur peut compenser.

#### Solution

En convention $\mathrm e^{\mathrm i\omega t}$, la f.é.m. a pour amplitude $-\mathrm i\omega\phi_\omega$. La tension aux bornes de $R$ vaut

$$\boxed{U_\omega=\frac{-\mathrm i\omega R\phi_\omega}{r+R+\mathrm i\left(\omega L-\frac{1}{\omega C}\right)}}$$

À fréquence donnée, l’amplitude est maximale lorsque la réactance série s’annule. On accorde le circuit à $|\omega_0|$.

$$C_{\rm opt}=\frac{1}{L\omega_0^2}$$

$$\boxed{C_{\rm opt}\simeq2{,}8\times10^{-14}\ \mathrm F}$$

### Q32

> [!INDICATION]
> Repérez les deux résistances parcourues par le même courant. Reliez le facteur de qualité à la largeur autour de la résonance. Convertissez ensuite toute la fenêtre horizontale de la figure 2 en hertz.

#### Solution

La résistance série totale vaut $R_0=r+R$. À l’accord,

$$Q_s=\frac{|\omega_0|L}{r+R}$$

$$Q_s\simeq188$$

La largeur entre les points à $-3\ \mathrm{dB}$ vaut, à grand $Q_s$,

$$\Delta\nu_s=\frac{\nu_0}{Q_s}$$

$$\boxed{\Delta\nu_s\simeq1{,}6\ \mathrm{MHz}}$$

Les $11\ \mathrm{ppm}$ de la fenêtre de la figure 2 correspondent à environ $3{,}3\ \mathrm{kHz}$. La réponse du circuit est pratiquement constante sur cette fenêtre autour de la résonance.

### Q33

> [!INDICATION]
> À la résonance et sur une fenêtre beaucoup plus étroite que celle du circuit, considérez quels termes de l’impédance restent importants. Dérivez la projection écrite dans l’énoncé et comparez les dérivées de l’enveloppe et de la porteuse.

#### Solution

Pour les fréquences utiles, la réactance est négligeable devant $R+r$. Avec $R=r$, on obtient

$$u(t)\simeq-\frac12\frac{\mathrm d\phi_x}{\mathrm dt}$$

On dérive $\phi_x=(\mu_0/\ell)(M_X\cos(\omega_0t)-M_Y\sin(\omega_0t))$. Les termes de dérivation des enveloppes sont négligeables devant ceux dus à la porteuse puisque $|\omega_0|\tau\gg 1$.

$$\boxed{u(t)\simeq\frac{\mu_0\omega_0}{2\ell}\bigl[M_X(t)\sin(\omega_0t)+M_Y(t)\cos(\omega_0t)\bigr]}$$

> [!PIEGE]
> Deux approximations interviennent. La largeur de bande du circuit motive son assimilation locale à un diviseur résistif, et la séparation des échelles de temps motive la dérivation de la porteuse seule.

### Q34

> [!INDICATION]
> Multipliez la réponse de Q33 par la référence de la figure 4. Utilisez les identités trigonométriques pour repérer les termes qui varient lentement et ceux qui oscillent au double de la fréquence.

> [!INDICATION]
> Placez la coupure entre les échelles de fréquence qui viennent d’apparaître, en tenant compte du déplacement des raies par rapport à la fréquence centrale.

#### Solution

Le gain du multiplieur est noté $k$. En écrivant $v(t)=k e_0 u(t)\cos(\omega_0t)$ puis en utilisant les formules d’angle double, on trouve

$$v(t)\simeq\frac{k e_0\mu_0\omega_0}{4\ell}\bigl[M_Y(t)+M_X(t)\sin(2\omega_0t)+M_Y(t)\cos(2\omega_0t)\bigr]$$

Le filtre passe-bas doit laisser passer la bande des enveloppes et supprimer les termes au voisinage de $2\nu_0$. Une coupure de $30\ \mathrm{kHz}$ satisfait ces deux conditions pour la fenêtre de Q32.

$$\boxed{s(t)\simeq\frac{k e_0\mu_0\omega_0}{4\ell}M_Y(t)}$$

### Q35

> [!INDICATION]
> Décalez la phase de la référence de manière à sélectionner l’autre quadrature. Examinez les produits sinus-cosinus et les carrés des deux fonctions après filtrage.

#### Solution

On remplace la référence par **$e_0\sin(\omega_0t)$**. Le produit de deux sinus possède une composante lente, tandis que le produit sinus-cosinus est transposé au voisinage de $2\nu_0$. Avec le même passe-bas,

$$\boxed{s(t)\simeq\frac{k e_0\mu_0\omega_0}{4\ell}M_X(t)}$$

## Partie chimie — Application de la RMN du proton à l’analyse structurale de phtalates

## V — Étude structurale préliminaire

**Rappel de cours.** Le déficit d’hydrogène par rapport à un composé saturé acyclique donne deux hydrogènes par cycle ou liaison double. En RMN du proton, l’aire d’un massif fournit le nombre relatif de protons, le déplacement signale un environnement et l’écartement des raies renseigne sur les couplages. Examiner ces trois informations dans cet ordre évite d’attribuer un signal par une simple ressemblance avec une valeur tabulée. À $300\ \mathrm{MHz}$, notez séparément les centres en ppm et les écarts de sous-raies en hertz.

### Q1

> [!INDICATION]
> Comparez la formule à celle d’une chaîne carbonée saturée acyclique ayant le même nombre de carbones. Consultez la formule de l’indice d’insaturation pour savoir comment tenir compte de l’oxygène.

#### Solution

L’oxygène est sans effet sur l’indice d’insaturation. Pour $\mathrm{C_{16}H_{22}O_4}$,

$$I=\frac{2\times16+2-22}{2}$$

$$\boxed{I=6}$$

### Q2

> [!INDICATION]
> Sur la figure 18, isolez les massifs encadrés. Additionnez leurs intégrales pour choisir la conversion d’une aire en nombre de protons. Repérez ensuite les zones aromatique, aliphatique et aliphatique au voisinage d’un oxygène.

#### Solution

Les aires de la figure 18 totalisent environ $22$, en accord avec les $22$ protons de $P_0$. Les déplacements sont lus au centre des massifs. Pour les agrandissements, une fréquence en hertz se divise par $300\ \mathrm{Hz/ppm}$.

| $\delta$ (ppm) | Aire lue | Protons | Nature |
|---:|---:|---:|---|
| $\simeq 7{,}65$ | 1,90 | 2 | $\mathrm{Ar{-}H}$ |
| $\simeq 7{,}47$ | 1,99 | 2 | $\mathrm{Ar{-}H}$ |
| 4,25 | 3,95 | 4 | $\mathrm{O{-}CH_2}$ |
| 1,66 | 4,21 | 4 | $\mathrm{CH_2}$ aliphatique |
| 1,38 | 4,01 | 4 | $\mathrm{CH_2}$ aliphatique |
| 0,90 | 6,00 | 6 | $\mathrm{CH_3}$ aliphatique |

Un noyau benzénique disubstitué rend compte des quatre protons aromatiques et de quatre insaturations. Les deux autres insaturations sont compatibles avec les deux carbonyles du diester. Le signal du solvant près de $7{,}2\ \mathrm{ppm}$ et la référence à zéro sont hors intégration de $P_0$.

### Q3

> [!INDICATION]
> Relevez l’écart entre les raies d’un triplet sur les agrandissements. Pour les deux massifs plus complexes, mesurez aussi la distance des raies extrêmes pour tester un recouvrement de couplages voisins.

> [!INDICATION]
> Écrivez pour chaque méthylène les façons de répartir ses voisins entre les deux atomes qui l’encadrent. Partez du méthyle terminal et rattachez-lui le groupe dont l’un des ensembles de voisins est un méthyle.

> [!INDICATION]
> Comparez le déplacement du groupe à plus grand $\delta$ dans le fragment avec le tableau 2. Recalculez ensuite l’intégrale que donnerait une seule occurrence du fragment.

#### Solution

**a–b) Multiplicités et couplages.** On mesure les écarts sur les agrandissements de la figure 18, en hertz.

| $\delta$ (ppm) | Multiplicité apparente | Espacement moyen (Hz) | Voisins vicinaux |
|---:|---|---:|---:|
| 4,25 | Triplet | 6,69 | 2 |
| 1,66 | Quintuplet | 7,14 | 4 |
| 1,38 | Sextuplet | 7,45 | 5 |
| 0,90 | Triplet | 7,35 | 2 |

Pour les triplets, le demi-écart des raies extrêmes donne le couplage. Pour les deux massifs centraux, l’espacement moyen décrit le recouvrement de deux couplages voisins. En nommant $\alpha,\beta,\gamma$ les trois $\mathrm{CH_2}$ par ordre de déplacement décroissant et $\delta$ le méthyle, on lit $J_{\alpha\beta}\simeq6{,}7\ \mathrm{Hz}$ et $J_{\gamma\delta}\simeq7{,}35\ \mathrm{Hz}$. La largeur de $28{,}54\ \mathrm{Hz}$ du quintuplet est voisine de $2J_{\alpha\beta}+2J_{\beta\gamma}$, d’où $J_{\beta\gamma}\simeq7{,}6\ \mathrm{Hz}$. Cette valeur est cohérente avec la largeur du sextuplet, voisine de $2J_{\beta\gamma}+3J_{\gamma\delta}$.

**c) Motifs locaux.** Dans le modèle des couplages vicinaux dominants, $M$ désigne le carbone qui porte les protons du signal. $X$ désigne un voisin sans proton couplé.

| Signal | Motifs locaux possibles d’après le nombre de voisins |
|---|---|
| Triplet du méthyle | $\mathrm{CH_3{-}CH_2{-}}$ |
| Triplet d’un méthylène | $\mathrm{X{-}M{-}CH_2{-}}$ ou $\mathrm{{-}CH(R){-}M{-}CH(R'){-}}$ si les deux dédoublements coïncident |
| Quintuplet d’un méthylène | $\mathrm{{-}CH_2{-}M{-}CH_2{-}}$ ou $\mathrm{CH_3{-}M{-}CH(R){-}}$ |
| Sextuplet d’un méthylène | $\mathrm{CH_3{-}M{-}CH_2{-}}$ |

**d) Enchaînement.** Le méthyle triplet se raccorde au méthylène sextuplet. Celui-ci se raccorde à son tour au méthylène quintuplet, puis au méthylène triplet. Le bilan d’intégration se ferme avec ces quatre groupes par chaîne. Le fragment est **$\mathrm{{-}CH_2{-}CH_2{-}CH_2{-}CH_3}$**, de type butyle linéaire.

**e) Raccordement.** Le $\mathrm{CH_2}$ terminal à $4{,}25\ \mathrm{ppm}$ correspond à la valeur $4{,}2\ \mathrm{ppm}$ du tableau 2 pour $\mathrm{CH_2{-}O{-}C(=O){-}\Phi}$. Le fragment est raccordé à **l’oxygène d’un ester**.

**f) Bilan des intégrales.** Chaque chaîne apporte $2$, $2$, $2$ et $3$ protons, soit la moitié des intégrales aliphatiques. **Le composé est un benzènedicarboxylate de dibutyle**, avec deux chaînes équivalentes. Il reste à fixer leurs positions sur le noyau.

> [!METHODE]
> Pour un massif issu de plusieurs couplages, les déplacements extrêmes s’obtiennent en décalant la fréquence centrale dans le même sens à chaque dédoublement. La largeur entre les deux extrêmes additionne donc les contributions des différents ensembles de voisins.

### Q4

> [!INDICATION]
> Fixez un ester en position 1 sur un hexagone. Dessinez les positions distinctes possibles pour le second ester, puis marquez les permutations de protons permises par la symétrie de chaque isomère.

> [!INDICATION]
> Pour chaque classe, comptez séparément la distance aux deux esters sur l’anneau. Additionnez les incréments correspondants puis comparez le nombre de massifs et les intégrales avec la figure 18.

#### Solution

**a–c) Isomères et déplacements.** On place un ester en C1 et le second en C2, C3 ou C4. À la base $7{,}26\ \mathrm{ppm}$, on ajoute, pour chacun des deux esters, $0{,}71$ en ortho, $0{,}08$ en méta ou $0{,}19\ \mathrm{ppm}$ en para (tableau 5).

| Isomère | Classes de protons aromatiques par symétrie | $\delta_{\rm th}$ (ppm) |
|---|---|---|
| 1,2, ortho | H3 et H6 (2 H), H4 et H5 (2 H) | $7{,}26+0{,}71+0{,}08=8{,}05$ pour H3/H6, $7{,}26+0{,}08+0{,}19=7{,}53$ pour H4/H5 |
| 1,3, méta | H2 (1 H), H4 et H6 (2 H), H5 (1 H) | $7{,}26+2(0{,}71)=8{,}68$ pour H2, $7{,}26+0{,}71+0{,}19=8{,}16$ pour H4/H6, $7{,}26+2(0{,}08)=7{,}42$ pour H5 |
| 1,4, para | H2, H3, H5 et H6 (4 H) | $7{,}26+0{,}71+0{,}08=8{,}05$ |

Les classes forment respectivement deux, trois et un groupes de résonance. Pour l’isomère ortho, la symétrie échange C1 et C2, ainsi que H3 et H6, puis H4 et H5. Pour l’isomère méta, la symétrie échange H4 et H6 et laisse H2 et H5 distincts. Pour l’isomère para, les symétries relient les quatre sites protonés.

**d) Identification.** Les deux massifs observés intègrent chacun pour $2\ \mathrm H$, signature de l’isomère ortho. L’ordre des déplacements théoriques attribue le massif le plus déblindé à H3/H6, les plus proches des esters. Les incréments donnent une estimation, avec un écart d’environ $0{,}4\ \mathrm{ppm}$ pour ce massif.

$$\boxed{P_0\ \text{est le benzène-1,2-dicarboxylate de di-}n\text{-butyle}}$$

## VI — Synthèse et analyse d’un phtalate

### VI.A — Synthèse

**Rappel de cours.** Dans une substitution électrophile aromatique, l’attaque donne un intermédiaire dont l’aromaticité est momentanément rompue. La perte du proton rétablit le système conjugué. Un organomagnésien, nucléophile et basique, forme une liaison C–C quand il attaque le carbone du dioxyde de carbone. Pour un dérivé d’acide carboxylique, suivez systématiquement l’addition au carbonyle, le sort de l’intermédiaire tétraédrique et la reformation du carbonyle avec départ d’un groupe.

### Q1

> [!INDICATION]
> Cherchez comment un acide de Lewis polarise le dibrome. Sur le cycle qui a attaqué, entourez le carbone qui porte à la fois le nouvel halogène et le proton à éliminer.

> [!INDICATION]
> Pour le second passage, placez le brome initial en C1 et faites l’attaque en C2 pour suivre la voie de la figure 5. Déplacez les liaisons $\pi$ et examinez la contribution du doublet du premier brome quand la charge est en C1.

#### Solution

Le benzène $P_1$ subit deux substitutions électrophiles aromatiques (figure 5). $\mathrm{FeBr_3}$ polarise $\mathrm{Br_2}$ en se liant à l’un des bromes. Le complexe $\mathrm{Br^{\delta+}{-}Br^{\delta-}\cdots FeBr_3}$ transfère le brome électrophile et donne $\mathrm{FeBr_4^-}$.

Au premier passage, une liaison $\pi$ du benzène attaque ce brome. Le complexe $\sigma$ de Wheland porte H et Br sur le même carbone $sp^3$, C1. Les trois formes mésomères délocalisent la charge positive en C2, C4 et C6. $\mathrm{FeBr_4^-}$ capte le proton de C1, les électrons de la liaison C–H reforment la liaison $\pi$, et on obtient le bromobenzène, $\mathrm{HBr}$ et $\mathrm{FeBr_3}$.

Au second passage, l’attaque en C2 donne le complexe $\sigma$ portant H et le nouveau Br sur C2, avec les formes de charge en C1, C3 et C5. Le doublet d’un brome déjà lié à C1 stabilise la forme chargée sur C1 par donation mésomère. La déprotonation de C2 restaure l’aromaticité et donne **le 1,2-dibromobenzène $P_2$**.

### Q2

> [!INDICATION]
> Suivez l’espèce au fer à la fois lors de l’activation du dibrome et lors de l’étape qui rétablit l’aromaticité. Quel rôle électronique joue le fer au début de ce cycle ?

#### Solution

**$\mathrm{FeBr_3}$ est un catalyseur acide de Lewis.** Il accepte un doublet de $\mathrm{Br_2}$ et rend le brome transféré plus électrophile. Il est régénéré à la déprotonation du complexe de Wheland.

### Q3

> [!INDICATION]
> Comparez le bilan global de consommation des réactifs à la participation de $\mathrm{FeBr_3}$ dans le mécanisme. Estimez qualitativement le nombre de fois où une même entité au fer peut intervenir.

#### Solution

Une quantité **catalytique**, de l’ordre d’une fraction d’équivalent par rapport à $P_1$, suffit en principe. La régénération permet au même catalyseur d’activer plusieurs molécules de $\mathrm{Br_2}$. La charge optimale de catalyseur dépend des conditions opératoires.

### Q4

> [!INDICATION]
> Distinguez l’effet du premier brome sur la réactivité totale du cycle et son effet sur les positions d’attaque. Comparez les intermédiaires des trois substitutions du bromobenzène.

> [!INDICATION]
> Comptez les sites équivalents pour chaque position et examinez leur encombrement. Demandez-vous quelle hypothèse supplémentaire serait nécessaire pour convertir ce simple décompte en proportions.

#### Solution

Le brome désactive le cycle par effet inductif attracteur, mais son effet mésomère donneur favorise les substitutions **ortho et para**. Le 1,4-dibromobenzène est donc un sous-produit important, généralement favorisé par l’encombrement moindre du site para. Le 1,3-dibromobenzène est minoritaire. Une conversion partielle laisse du bromobenzène et du benzène, tandis qu’un excès de dibrome favorise les polybromations.

Le rapport statistique ortho/para serait $2:1$ à réactivité égale par site, puisqu’il existe deux sites ortho et un site para. Les réactivités par site diffèrent. L’énoncé permet seulement une prévision qualitative des proportions.

### Q5

> [!INDICATION]
> Une mesure doit repérer les espèces dans un mélange, et une autre peut les attribuer. Pour distinguer des isomères de position ayant la même masse, comptez leurs classes de protons aromatiques.

#### Solution

Une chromatographie en phase gazeuse sépare les constituants du brut si la colonne résout leurs pics. Une comparaison aux étalons, par co-injection, permet de les identifier. La spectrométrie de masse repère le nombre de bromes, par exemple le motif isotopique approximatif $1:2:1$ pour deux bromes dans l’ion moléculaire.

La RMN du proton distingue les isomères dibromés isolés. Le dérivé ortho donne deux groupes de $2\ \mathrm H$, le méta trois groupes de $1$, $2$ et $1\ \mathrm H$, et le para un singulet de $4\ \mathrm H$.

### Q6

> [!INDICATION]
> Choisissez une technique préparative capable de séparer des composés organiques de structures proches. Expliquez comment vous reliez les fractions isolées à l’identification faite à la question précédente.

#### Solution

Après extraction de la phase organique et élimination du catalyseur par lavage, on peut réaliser **une chromatographie préparative** dans des conditions où les isomères sont résolus. On collecte les fractions, les contrôle par chromatographie analytique et RMN, puis on évapore le solvant des fractions contenant le 1,2-dibromobenzène pur.

### Q7

> [!INDICATION]
> Faites le schéma d’un ballon équipé pour une addition progressive avec chauffage ou reflux. Repérez les ouvertures qui doivent être protégées de l’air humide.

> [!INDICATION]
> Lisez l’ordre des réactifs sur la seconde flèche de la figure 6. Décrivez l’introduction du réactif gazeux et le moment où intervient le traitement aqueux.

#### Solution

Pour la double insertion du magnésium (figure 6), on emploie un ballon sec sous atmosphère inerte avec agitation, ampoule d’addition et réfrigérant à reflux muni d’une protection contre l’humidité. La solution de $P_2$ en éther anhydre ou en THF anhydre est ajoutée progressivement au magnésium pour maîtriser le reflux.

Pour la carboxylation, on refroidit le milieu et on y introduit du $\mathrm{CO_2}$ sec, par exemple par un tube plongeant raccordé à l’arrivée de gaz. On réalise ensuite l’hydrolyse acide pour libérer le diacide $P_4$.

### Q8

> [!INDICATION]
> Examinez la réactivité d’une liaison carbone–magnésium avec l’eau, le dioxygène et le dioxyde de carbone. Justifiez le choix du solvant et de l’atmosphère par ces réactions.

#### Solution

L’eau et les autres composés protiques détruisent les liaisons C–Mg par protonolyse. Le dioxygène peut oxyder l’organomagnésien et le $\mathrm{CO_2}$ de l’air peut le carboxyler prématurément. La verrerie sèche, le solvant anhydre et l’atmosphère inerte permettent d’écarter ces réactifs jusqu’à l’étape voulue.

Le couplage de l’organomagnésien avec un dérivé halogéné résiduel peut concurrencer l’insertion. Une addition progressive à du magnésium en quantité suffisante limite la concentration en dérivé halogéné. Le traitement aqueux intervient après la carboxylation.

### Q9

> [!INDICATION]
> Suivez les deux carbones qui portaient initialement un brome. Pour chacune de ces positions, localisez la nouvelle liaison au carbone du dioxyde de carbone puis représentez l’état après acidification.

#### Solution

Les deux bromes occupent des positions voisines. Dans le schéma idéal, chaque liaison C–Br fournit une liaison C–MgBr, qui attaque le carbone du $\mathrm{CO_2}$. L’acidification des deux carboxylates fournit les deux groupes COOH.

| Produit | Structure et nom |
|---|---|
| $P_2$ | $\mathrm{1,2{-}C_6H_4Br_2}$, 1,2-dibromobenzène |
| $P_3$ | $\mathrm{1,2{-}C_6H_4(MgBr)_2}$, bis-organomagnésien |
| $P_4$ | $\mathrm{1,2{-}C_6H_4(COOH)_2}$, acide phtalique |

### Q10

> [!INDICATION]
> Comparez les deux fonctions de l’acide de départ et le pont entre acyles dans la structure dessinée en figure 7. Faites le bilan des atomes qui quittent la molécule.

#### Solution

Le chauffage du diacide ortho provoque une **déshydratation intramoléculaire**. Elle forme l’anhydride phtalique $P_5$, dont le cycle anhydride à cinq chaînons est fusionné au benzène, et libère une molécule d’eau.

### Q11

> [!INDICATION]
> Identifiez l’oxygène de l’un des groupes acides qui peut attaquer le carbone acyle de l’autre. Dans l’intermédiaire tétraédrique, cherchez quel groupe peut devenir un bon partant après un transfert de proton.

#### Solution

Après activation d’un carbonyle carboxylique par protonation, l’oxygène hydroxyle de l’autre groupe COOH attaque le carbone de ce carbonyle. Le nouvel enchaînement $\mathrm{C_{acyle}{-}O{-}C_{acyle}}$ ferme un cycle à cinq chaînons et le carbone attaqué est tétraédrique. Des transferts de proton transforment l’hydroxyle issu du groupe attaqué en groupe partant $\mathrm{OH_2^+}$. Le doublet de l’oxygène carbonylé reforme $\mathrm{C{=}O}$ avec départ de l’eau. La déprotonation finale donne **l’anhydride phtalique $P_5$**.

### Q12

> [!INDICATION]
> Lisez la position de l’oxygène dans la structure de l’alcool sur la figure 8. Raccordez chaque alcool au squelette en suivant le devenir du carbone acyle lors de l’estérification.

#### Solution

L’alcool allylique est $\mathrm{HO{-}CH_2{-}CH{=}CH_2}$. Les deux groupes carboxyliques du squelette deviennent des esters allyliques.

$$\boxed{P_6:\ \mathrm{1,2{-}C_6H_4[C(=O)OCH_2CH{=}CH_2]_2}}$$

C’est le **phtalate de diallyle**.

### Q13

> [!INDICATION]
> Décomposez la transformation suivant la première et la seconde molécule d’alcool. Lors de l’ouverture de l’anhydride, repérez quel atome d’oxygène reste sur le second acyle.

> [!INDICATION]
> Identifiez la fonction qui subsiste après le premier transfert de proton. Reconstituez le mécanisme d’estérification de cette fonction avec un nouvel alcool et indiquez le groupe partant.

#### Solution

L’oxygène d’une première molécule d’alcool allylique attaque un carbonyle de l’anhydride. L’intermédiaire tétraédrique se referme en carbonyle et rompt la liaison entre le carbone acyle attaqué et l’oxygène du pont. L’ouverture donne un ester et un carboxylate sur la même molécule. Un transfert de proton livre le monoester acide.

La seconde molécule d’alcool réagit avec ce monoester par estérification de Fischer. Le carbonyle de l’acide est protoné, l’alcool s’y additionne, puis des transferts de proton permettent l’élimination d’eau et la reformation du carbonyle. La déprotonation donne **le diester $P_6$**. L’élimination de l’eau favorise cette seconde transformation.

> [!PIEGE]
> Le groupe qui part dans une substitution d’acyle se lit sur l’intermédiaire tétraédrique. Pour écrire le bilan d’eau de l’étape, suivez ses atomes pendant chaque addition et chaque élimination.

### Q14

> [!INDICATION]
> Comparez la réactivité du premier groupe acyle dans un anhydride et dans un diacide. Comptez les molécules d’eau libérées sur chacune des voies jusqu’au même produit.

#### Solution

L’anhydride est un dérivé d’acyle activé. Son ouverture par l’alcool est favorisée par le départ d’un carboxylate et livre directement le monoester. **Un seul équivalent d’eau est produit lors de la conversion de $P_5$ en diester**, contre deux si l’on part du diacide $P_4$. L’estérification restante peut être déplacée en retirant l’eau.

### VI.B — Caractérisation de $P_6$

**Rappel de cours.** L’équivalence chimique concerne la fréquence de résonance. L’équivalence magnétique demande aussi des couplages identiques avec chacun des autres spins. Pour prédire un multiplet suffisamment bien résolu au premier ordre, ouvrez une branche par valeur du nombre de voisins ayant chaque orientation de spin. Les contributions qui arrivent à la même fréquence s’additionnent. Le nombre de maxima observés dépend donc des valeurs de $J$ autant que du nombre de voisins.

### Q1

> [!INDICATION]
> Sur la figure 9, repérez les couples cis, trans, géminaux, vicinaux au méthylène et allyliques. Associez chaque catégorie à une valeur de l’annexe 1.

> [!INDICATION]
> Construisez un arbre par type de proton. Dédoublez chaque branche par le groupe de voisins suivant et superposez les contributions si leurs positions se confondent.

#### Solution

**a) Groupe de voisins équivalents.** Au premier ordre, $n$ protons voisins équivalents couplés par la même constante $J$ scindent le signal en $n+1$ raies espacées de $|J|$. Les intensités suivent les coefficients binomiaux.

**b) Deux groupes.** Chaque raie issue du premier groupe est dédoublée à son tour en $n_2+1$ raies. On obtient **$(n_1+1)(n_2+1)$ contributions** dont les intensités sont les produits des deux séries binomiales. Les contributions de fréquences égales ou très proches se superposent.

**c) Couplages dans le fragment de la figure 9.** Sa structure est $\mathrm{X{-}CH_2(d){-}CH(a){=}C(H_b)(H_c)}$. Les deux H$_d$ sont équivalents dans le modèle. Le tableau 6 donne les ordres de grandeur suivants.

| Paire | Géométrie | $\lvert J\rvert$ (Hz) |
|---|---|---:|
| $a,b$ | Vicinal alcénique cis | 10 |
| $a,c$ | Vicinal alcénique trans | 17 |
| $b,c$ | Géminal alcénique | 1,5 |
| $a,d$ (chaque H$_d$) | Vicinal entre $\mathrm{CH}$ et $\mathrm{CH_2}$ | 7 |
| $b,d$ et $c,d$ (chaque H$_d$) | Allylique à quatre liaisons | 1,5 |

**d–e) Multiplets.** Les intensités indiquées s’entendent pour des groupes suffisamment séparés, avec recouvrement possible si les écarts sont voisins.

| Proton | Voisins et constantes | Multiplet prévu |
|---|---|---|
| $a$ | Un $c$ à $17$, un $b$ à $10$, deux $d$ à $7\ \mathrm{Hz}$ | Doublet de doublets de triplets, $12$ contributions. Chaque triplet suit $1:2:1$. |
| $b$ | Un $a$ à $10$, un $c$ et deux $d$ vers $1{,}5\ \mathrm{Hz}$ | Doublet de quartets apparent, deux groupes $1:3:3:1$. |
| $c$ | Un $a$ à $17$, un $b$ et deux $d$ vers $1{,}5\ \mathrm{Hz}$ | Doublet de quartets apparent, deux groupes $1:3:3:1$. |
| $d$ | Un $a$ à $7$, un $b$ et un $c$ vers $1{,}5\ \mathrm{Hz}$ | Doublet de triplets apparent, deux groupes $1:2:1$. Des constantes allyliques différentes donnent un doublet de doublets de doublets. |

### Q2

> [!INDICATION]
> Dessinez les deux chaînes ester côte à côte sur le cycle et reportez les lettres de la figure 9. La comparaison cis/trans autour de la double liaison et la symétrie du noyau donnent les classes à intégrer.

> [!INDICATION]
> Utilisez le tableau d’incréments correspondant à chaque type de proton. Pour le méthylène lié à l’oxygène, examinez les deux substituants directs. Pour les protons terminaux alcéniques, situez le substituant oxygéné dans l’espace pour choisir l’incrément.

#### Solution

**a) Numérotation et équivalence.** On numérote les esters en C1 et C2 et on reprend les lettres de la figure 9 dans chaque chaîne. H$_a$ est vinylique interne, H$_b$ est cis à H$_a$, H$_c$ est trans à H$_a$ et H$_d$ désigne le méthylène lié à O. La symétrie du diester rend les deux chaînes équivalentes. Les deux H$_d$ d’une chaîne sont énantiotopiques et isochrones en solvant achiral. H$_b$ et H$_c$ restent distincts à cause de la géométrie de la double liaison. Le noyau donne H3/H6 et H4/H5, chacun pour $2\ \mathrm H$.

**b) Prédiction.** Les tableaux 3 à 5 fournissent les incréments. Pour H$_d$, le groupe ester oxygéné et la double liaison sont tous deux en $\alpha$ du méthylène. Pour H$_b$, le substituant $\mathrm{{-}CH_2OZ}$ est trans. Pour H$_c$, il est cis.

| Proton | Intégration | $\delta_{\rm th}$ (ppm) | Multiplicité | Intensité relative prévue |
|---|---:|---|---|---|
| H3/H6 | 2 | $7{,}26+0{,}71+0{,}08=8{,}05$ | Massif aromatique, doublet de doublets au premier ordre | $1:1:1:1$ au premier ordre |
| H4/H5 | 2 | $7{,}26+0{,}08+0{,}19=7{,}53$ | Massif aromatique, doublet de doublets au premier ordre | $1:1:1:1$ au premier ordre |
| H$_a$ | 2 | $5{,}28+0{,}67=5{,}95$ | Doublet de doublets de triplets | $1:2:1$ dans chacune des quatre familles |
| H$_c$ | 2 | $5{,}28-0{,}02=5{,}26$ | Doublet de quartets apparent | $1:3:3:1$ dans chaque branche |
| H$_b$ | 2 | $5{,}28-0{,}07=5{,}21$ | Doublet de quartets apparent | $1:3:3:1$ dans chaque branche |
| H$_d$ | 4 | $1{,}20+2{,}98+0{,}75=4{,}93$ | Doublet de triplets apparent | $1:2:1$ dans chaque branche |

Pour les protons aromatiques, le doublet de doublets est l’estimation qui retient un voisin ortho et un voisin méta de l’autre classe. Le couplage para est négligeable. Les paires isochrones sont magnétiquement non équivalentes, ce qui modifie la forme des massifs réels.

### Q3

> [!INDICATION]
> Attribuez d’abord la zone aromatique et le massif de quatre protons proche de l’oxygène. Dans la zone alcénique de la figure 19, mesurez l’écart entre les centres des deux groupes de raies de chaque proton terminal et repérez la géométrie du couplage.

#### Solution

Les fréquences affichées dans les agrandissements de la figure 19 se convertissent en ppm par division par $300\ \mathrm{Hz/ppm}$. L’écart entre les centres des deux branches des quartets apparents distingue les deux protons terminaux.

| $\delta_{\rm obs}$ (ppm) | Aire lue | Attribution | Justification |
|---:|---:|---|---|
| $\simeq 7{,}67$ | 2,00 | H3/H6 | Protons ortho à un ester, aromatiques les plus déblindés |
| $\simeq 7{,}48$ | 2,03 | H4/H5 | Protons méta et para par rapport aux esters |
| 5,94 | 1,89 | H$_a$ | Proton alcénique interne, dédoublements cis, trans et vicinal avec H$_d$ |
| 5,33 | 1,95 | H$_c$ | Branche trans avec H$_a$, écart d’environ $17{,}2\ \mathrm{Hz}$ |
| 5,22 | 2,01 | H$_b$ | Branche cis avec H$_a$, écart d’environ $10{,}4\ \mathrm{Hz}$ |
| 4,73 | 4,03 | H$_d$ | $\mathrm{O{-}CH_2}$ allylique, grand dédoublement d’environ $5{,}8\ \mathrm{Hz}$ par H$_a$ |

Les deux branches de H$_d$ montrent chacune quatre composantes, dont deux centrales très proches. Les petits couplages allyliques se lisent autour de $1{,}3$ et $1{,}5\ \mathrm{Hz}$. Leur valeur voisine explique le triplet apparent de la prédiction. Le signal du solvant et celui de la référence sont exclus de l’attribution.

## VII — Synthèse d’un isomère de $P_0$

### VII.A — Synthèse

**Rappel de cours.** Dans une alkylation de Friedel–Crafts, comparez la réactivité du noyau avant et après avoir introduit un alkyle. À l’oxydation de la position benzylique, l’orientation des substituants sur le cycle est conservée. Écrivez le bilan dans le milieu indiqué par le schéma, puis traitez l’acidification comme une étape distincte. Pour les chlorures d’acyle, suivre les groupes activants et partants fait apparaître la force motrice de leur formation et de leur alcoolyse.

### Q1

> [!INDICATION]
> Identifiez l’électrophile formé au voisinage de $\mathrm{AlCl_3}$. Après une première substitution sur le benzène, estimez l’effet du nouveau groupe sur la réactivité du cycle et sur la position de la substitution suivante.

#### Solution

$\mathrm{CH_3Cl/AlCl_3}$ alkyle le benzène par substitution électrophile aromatique de Friedel–Crafts. Un excès de benzène favorise la formation du toluène. Un groupe méthyle active le cycle suivant et dirige en ortho et para. Avec assez de chlorométhane, on peut ainsi former surtout les **xylènes ortho et para**, avec une contribution méta plus faible. La polyalkylation peut avoir lieu dès la première étape et un excès de chlorométhane favorise les tri- et polyméthylbenzènes. La proportion des produits dépend des conditions.

### Q2

> [!INDICATION]
> Convertissez les deux aires de la figure 17 en nombres de protons. Comparez les symétries des diméthylbenzènes et la distance attendue entre leurs résonances aromatiques.

> [!INDICATION]
> Examinez la structure du massif aromatique sous le pic principal. Demandez-vous quelle attribution est compatible avec la présence de plusieurs composantes, même si les déplacements des classes de protons sont proches.

#### Solution

La figure 17 donne un singulet de $6\ \mathrm H$ vers $2{,}23\ \mathrm{ppm}$ et un massif de $4\ \mathrm H$ près de $7{,}1\ \mathrm{ppm}$. Le bilan correspond à deux méthyles aromatiques équivalents. Les incréments du tableau 5 prévoient pour le xylène ortho deux classes de $2\ \mathrm H$ très rapprochées, vers $7{,}01$ et $7{,}00\ \mathrm{ppm}$. Le xylène para donne un singulet aromatique de $4\ \mathrm H$. Pour le méta, trois classes de $1$, $2$ et $1\ \mathrm H$ sont attendues, l’une vers $7{,}08$ et les deux autres vers $6{,}94\ \mathrm{ppm}$.

La structure fine visible dans le massif aromatique favorise **l’ortho-xylène (1,2-diméthylbenzène)**. Une lecture limitée aux deux intégrales laisserait aussi envisager le para. Les deux massifs de $2\ \mathrm H$ de $P_{11}$ (figure 20) confirment la substitution ortho, conservée lors des transformations suivantes.

### Q3

> [!INDICATION]
> Suivez le carbone du méthyle benzylique vers le carboxylate. Comparez ses degrés d’oxydation avant et après la transformation et identifiez l’espèce qui reçoit les électrons.

#### Solution

Le permanganate est **l’oxydant des deux chaînes benzyliques**. Il porte chaque carbone de $\mathrm{Ar{-}CH_3}$ du degré d’oxydation $-III$ à $+III$, sous forme carboxylate dans le milieu basique. Le permanganate est réduit en $\mathrm{MnO_2}$ dans le bilan usuel de cette oxydation.

### Q4

> [!INDICATION]
> Choisissez un autre oxydant capable d’atteindre un acide carboxylique à partir d’un carbone benzylique. Précisez dans quel milieu il faut l’employer.

#### Solution

**Le dichromate de potassium en milieu acide**, à chaud, est un autre oxydant utilisable pour transformer une chaîne portant un hydrogène benzylique en groupe carboxylique. Le diacide est alors obtenu dans le milieu acide.

### Q5

> [!INDICATION]
> Écrivez une demi-équation pour une seule chaîne méthyle et une demi-équation pour le permanganate en milieu basique.

> [!INDICATION]
> Comptez les électrons pour les deux chaînes avant d’additionner les demi-équations. Contrôlez la conservation des éléments et des charges indépendamment.

#### Solution

Les demi-équations en milieu basique, pour un seul méthyle, sont

$$\mathrm{ArCH_3}+7\,\mathrm{OH^-}\longrightarrow\mathrm{ArCOO^-}+5\,\mathrm{H_2O}+6\,\mathrm{e^-}$$

$$\mathrm{MnO_4^-}+2\,\mathrm{H_2O}+3\,\mathrm{e^-}\longrightarrow\mathrm{MnO_2}+4\,\mathrm{OH^-}$$

Deux méthyles transfèrent douze électrons. Le bilan ionique est

$$\boxed{\mathrm{C_6H_4(CH_3)_2}+4\,\mathrm{MnO_4^-}\longrightarrow\mathrm{C_6H_4(COO)_2^{2-}}+4\,\mathrm{MnO_2}+2\,\mathrm{H_2O}+2\,\mathrm{OH^-}}$$

### Q6

> [!INDICATION]
> La figure 11 indique une oxydation en milieu basique suivie d’une acidification. Identifiez l’état de protonation de chacune des deux fonctions après chaque flèche.

#### Solution

$P_8$ est **le benzène-1,2-dicarboxylate de dipotassium**. L’acidification protonne les deux carboxylates. $P_9$ est **l’acide phtalique** $\mathrm{1,2{-}C_6H_4(COOH)_2}$.

### Q7

> [!INDICATION]
> Placez le soufre au centre et utilisez les électrons de valence de chaque élément. Complétez les doublets libres et vérifiez les charges formelles de votre représentation.

#### Solution

$\mathrm{SOCl_2}$ est **le chlorure de thionyle**. Une structure de Lewis s’écrit $\mathrm{Cl{-}S(=O){-}Cl}$. Le soufre porte un doublet libre, l’oxygène deux et chaque chlore trois. Les trois directions de liaison et le doublet du soufre donnent une géométrie pyramidale autour de S.

### Q8

> [!INDICATION]
> Écrivez une formule de Kekulé du cycle. Localisez le doublet de l’azote et indiquez quelle espèce la pyridine peut fixer pendant la formation du chlorure d’acyle.

#### Solution

La pyridine a un cycle à six chaînons contenant cinq $\mathrm{CH}$ et un azote, avec trois doubles liaisons alternées. L’azote porte un doublet libre dans le plan du cycle, hors du sextet aromatique. La pyridine joue le rôle de **base**. Elle aide à la déprotonation de l’intermédiaire et capte le chlorure d’hydrogène sous forme de chlorure de pyridinium.

### Q9

> [!INDICATION]
> Trouvez quel atome de $\mathrm{SOCl_2}$ est électrophile au premier contact avec l’acide. Dessinez le dérivé d’acyle obtenu après activation et identifiez le nucléophile produit par cette étape.

> [!INDICATION]
> Suivez ce nucléophile vers le carbone acyle. La reformation du carbonyle libère un fragment soufré. Établissez le devenir de ce fragment et appliquez la transformation aux deux fonctions.

#### Solution

Pour chaque fonction COOH, l’oxygène carbonylé attaque le soufre électrophile de $\mathrm{SOCl_2}$, avec départ de $\mathrm{Cl^-}$. La pyridine déprotone l’ancien hydroxyle. Son oxygène reforme le carbonyle pendant que les électrons de l’ancienne liaison $\pi$ reviennent sur l’oxygène lié au soufre. On obtient le chlorosulfite d’acyle $\mathrm{R{-}C(=O){-}O{-}S(=O){-}Cl}$.

Le chlorure s’additionne ensuite au carbone acyle. L’intermédiaire tétraédrique reforme le carbonyle en expulsant $\mathrm{{^-}O{-}S(=O){-}Cl}$, qui se fragmente en $\mathrm{SO_2}$ et $\mathrm{Cl^-}$. La transformation des deux groupes fournit

$$\boxed{P_{10}:\ \mathrm{1,2{-}C_6H_4[C(=O)Cl]_2}}$$

C’est le **dichlorure de phtaloyle**.

### Q10

> [!INDICATION]
> Redessinez l’alcool de la figure 13 en formule semi-développée en partant de son OH. Faites la substitution séparément sur chacun des carbones acyles.

#### Solution

L’alcool dessiné en figure 13 est le 2-méthylpropan-1-ol. Deux substitutions nucléophiles d’acyle remplacent les deux Cl par des groupes isobutoxy.

$$\boxed{P_{11}:\ \mathrm{1,2{-}C_6H_4[C(=O)OCH_2CH(CH_3)_2]_2}}$$

C’est le **phtalate de diisobutyle**, de formule brute $\mathrm{C_{16}H_{22}O_4}$.

### Q11

> [!INDICATION]
> Évaluez la facilité de départ du chlorure et le devenir de l’acide libéré. Le bilan stœchiométrique et les conditions du milieu suffisent-ils à chiffrer le rendement d’isolement ?

#### Solution

L’alcoolyse d’un chlorure d’acyle est **effectivement totale dans le modèle usuel** si l’alcool est disponible en quantité suffisante et si le $\mathrm{HCl}$ est évacué ou piégé. L’addition de l’alcool est suivie de l’élimination facile de $\mathrm{Cl^-}$. Une base peut capter le proton libéré. Le rendement isolé dépend notamment de l’hydrolyse concurrente et des pertes lors de l’isolement.

### VII.B — Caractérisation de $P_{11}$

**Rappel de cours.** Pour attribuer un massif aliphatique à plusieurs couplages, comparez les constantes trouvées dans tous les signaux reliés par le même couplage. La constante $J_{ij}$ est la même vue depuis les deux protons. Dans une chaîne ramifiée, des groupes de voisins chimiquement différents peuvent donner des valeurs de $J$ très proches. Sur un cycle aromatique, les positions ortho, méta et para donnent des ordres de grandeur distincts. Les symétries du cycle déterminent d’abord les intégrales par classe.

### Q1

> [!INDICATION]
> Commencez par les trois intégrales aliphatiques et repérez lesquelles correspondent au méthyle, au méthine et au méthylène oxygéné. Relevez les espacements en hertz pour tester que les groupes s’expliquent mutuellement.

> [!INDICATION]
> Pour le signal du méthine, comptez les deux ensembles de voisins, même si leurs couplages à ce proton sont très proches. Prévoyez le nombre de positions différentes après recouvrement.

#### Solution

La figure 20 montre deux chaînes $\mathrm{O{-}CH_2{-}CH(CH_3)_2}$ équivalentes. Les deux méthyles d’un bras et les deux H du méthylène sont équivalents en solvant achiral. Les déplacements observés sont obtenus au centre des agrandissements.

| $\delta_{\rm obs}$ (ppm) | Aire lue | Protons | Déplacement et couplages |
|---:|---:|---:|---|
| 0,922 | 12,00 | 12 H des $\mathrm{CH_3}$ | Méthyles aliphatiques. Doublet par le méthine, $J=6{,}72\ \mathrm{Hz}$. |
| 1,975 | 1,93 | 2 H des $\mathrm{CH}$ | Le voisinage de $\mathrm{CH_2{-}O}$ donne un déplacement de l’ordre de $1{,}85\ \mathrm{ppm}$ selon le tableau 2. Les six H des méthyles et les deux H du méthylène ont des couplages voisins de $6{,}7\ \mathrm{Hz}$. On observe un nonuplet apparent. |
| 4,024 | 3,99 | 4 H des $\mathrm{O{-}CH_2}$ | La liaison à l’oxygène d’ester explique le déplacement élevé, estimé à $4{,}2\ \mathrm{ppm}$. Doublet par le méthine, $J=6{,}72\ \mathrm{Hz}$. |
| 7,470 | 2,06 | 2 H, H4/H5 | Protons aromatiques méta à un ester et para à l’autre. Massif étudié en Q2. |
| 7,665 | 2,01 | 2 H, H3/H6 | Protons aromatiques ortho à un ester et méta à l’autre. Massif étudié en Q2. |

Ainsi les intégrations $12:2:4:2:2$ et les deux doublets aliphatiques avec le même couplage valident **le phtalate de diisobutyle**.

### Q2

> [!INDICATION]
> Identifiez les deux classes aromatiques sur le cycle. Pour un proton de chaque classe, énumérez les relations de position avec les trois autres protons et reliez-les aux constantes de l’annexe.

> [!INDICATION]
> Comparez les nombres de raies et les écarts du zoom de la figure 20 à ceux d’un doublet de doublets idéal. Les protons de même fréquence ont-ils aussi chacun les mêmes couplages avec les protons de l’autre classe ?

#### Solution

Avec les esters en C1 et C2, la symétrie donne H3/H6 à $2\ \mathrm H$ et H4/H5 à $2\ \mathrm H$. Les incréments prévoient respectivement $8{,}05$ et $7{,}53\ \mathrm{ppm}$. Le massif le plus déblindé est celui des protons en ortho d’un ester. Les positions lues sont $7{,}665$ et $7{,}470\ \mathrm{ppm}$.

| Couplage | Paires | Valeur indicative (annexe 1) |
|---|---|---:|
| Ortho | H3–H4, H4–H5, H5–H6 | $9\ \mathrm{Hz}$ |
| Méta | H3–H5, H4–H6 | $3\ \mathrm{Hz}$ |
| Para | H3–H6 | $\simeq0\ \mathrm{Hz}$ |

Chaque proton a un couplage ortho et un couplage méta avec les protons de l’autre classe. Pour H3 et H6 ces couplages sont intervertis relativement à H4 et H5. C’est un **système $\mathrm{AA'BB'}$**. Le modèle du premier ordre suggère deux doublets de doublets, tandis que l’isochronie au sein des paires jointe à cette différence de couplages modifie intensités et positions.

Le massif à $7{,}470\ \mathrm{ppm}$ a quatre raies principales, deux écarts extérieurs de $3{,}33$ et $3{,}36\ \mathrm{Hz}$ et une largeur de $9{,}03\ \mathrm{Hz}$ entre ses raies extrêmes. Le massif à $7{,}665\ \mathrm{ppm}$ a une largeur voisine de $9{,}06\ \mathrm{Hz}$ et comporte une structure centrale serrée. Les échelles observées concordent avec les couplages aromatiques. L’identification individuelle de toutes les constantes à partir de ces raies demanderait un ajustement du système de spins.

> [!METHODE]
> Pour parler d’équivalence magnétique, comparez les couplages à un même troisième proton. Comparer uniquement la liste des constantes de chacun des deux protons peut masquer une permutation entre voisins.

## VIII — Dosage d’un mélange de phtalates

**Rappel de cours.** L’aire intégrée caractérise un nombre de protons. Pour comparer des quantités de molécules, divisez chaque aire par le nombre de protons qui contribuent à ce signal dans une molécule. Un ajout dosé transforme l’accroissement d’aire sur une échelle commune en réponse par unité de masse. Suivez ensuite le dénominateur de chaque pourcentage, masse totale du mélange pour la composition ou masse du plastique pour la teneur.

### Q1

> [!INDICATION]
> Superposez mentalement les figures 18 à 20 à la figure 21. Cherchez un signal isolé et caractéristique de chaque chaîne. Utilisez la zone alcénique pour tester spécifiquement le composé insaturé.

#### Solution

Sur la figure 21, le triplet vers $4{,}25\ \mathrm{ppm}$ et les deux massifs vers $1{,}66$ et $1{,}38\ \mathrm{ppm}$ identifient les chaînes $n$-butyle de **$P_0$**. Le doublet vers $4{,}02\ \mathrm{ppm}$ et le massif à neuf raies vers $2{,}0\ \mathrm{ppm}$ identifient les chaînes isobutyle de **$P_{11}$**. Le chevauchement des signaux de méthyle près de $0{,}9\ \mathrm{ppm}$ et celui des massifs aromatiques sont cohérents avec le mélange. Les signaux vinyliques caractéristiques de $P_6$ entre $5{,}2$ et $6{,}0\ \mathrm{ppm}$ sont absents à la sensibilité du spectre.

### Q2

> [!INDICATION]
> Choisissez deux signaux dont les aires sont séparées, puis divisez par le nombre de protons que chaque molécule leur apporte. Comparez les formules brutes avant de convertir les fractions en masses.

#### Solution

Une aire est proportionnelle au produit de la quantité de matière par le nombre de protons qui contribuent. Les deux signaux $\mathrm{O{-}CH_2}$ sont séparés et comptent chacun pour quatre protons par molécule. Les intégrales lues sont $A_0=2{,}57$ et $A_{11}=15{,}59$.

$$x_0=\frac{A_0/4}{A_0/4+A_{11}/4}$$

$$\boxed{x_0\simeq14{,}2\,\%}$$

$$\boxed{x_{11}\simeq85{,}8\,\%}$$

Les deux composés sont isomères et ont la même masse molaire (environ $278\ \mathrm{g\,mol^{-1}}$). **Les fractions massiques du mélange sont donc également $14{,}2\,\%$ pour $P_0$ et $85{,}8\,\%$ pour $P_{11}$.**

Les deux composés ont aussi chacun quatre protons aromatiques. Leur aire aromatique cumulée devrait donc être voisine de $2{,}57+15{,}59$, soit $18{,}16$. On lit $18{,}26$ dans l’agrandissement de cette zone, ce qui confirme l’ordre de grandeur des intégrales choisies.

### Q3

> [!INDICATION]
> Identifiez d’abord le composé ajouté par le signal choisi. Reliez le changement d’aire du même massif à la masse ajoutée et exprimez l’aire initiale sur cette même échelle.

> [!INDICATION]
> Une fois la masse du premier composé obtenue, utilisez le rapport des fractions massiques du mélange. Effectuez une deuxième conversion pour rapporter les deux masses à la prise d’essai de plastique.

#### Solution

Le signal à $2\ \mathrm{ppm}$ appartient à $P_{11}$. Son aire initiale lue dans l’agrandissement est $A=7{,}644$. L’ajout de masse $m_{\rm aj}=1\ \mathrm{mg}$ l’amène à $A'=9{,}55$, sur la même échelle d’intégration. En supposant une réponse linéaire, la différence $A'-A$ correspond à la masse ajoutée.

$$m_{11}=m_{\rm aj}\frac{A}{A'-A}$$

$$\boxed{m_{11}\simeq4{,}0\ \mathrm{mg}}$$

$$m_0=m_{11}\frac{x_0}{x_{11}}$$

$$\boxed{m_0\simeq0{,}66\ \mathrm{mg}}$$

Rapportées à la prise d’essai de $1{,}0\ \mathrm g$ et pour la récupération quantitative supposée, les teneurs sont **$0{,}40\,\%$ de $P_{11}$** et **$0{,}066\,\%$ de $P_0$** en masse.

> [!PIEGE]
> Pour un ajout dosé, la nouvelle aire doit rester comparable à l’ancienne. Normaliser indépendamment les deux spectres change l’échelle. Même pur, le composé qui produit le massif à $2\ \mathrm{ppm}$ y consacre seulement deux de ses vingt-deux protons.

### Q4

> [!INDICATION]
> Relisez la limite exprimée en pourcentage du plastique. Calculez la teneur concernée sur l’échantillon de départ avec la même unité, puis comparez.

#### Solution

La masse cumulée est d’environ $4{,}7\ \mathrm{mg}$ dans $1{,}0\ \mathrm g$, soit $0{,}47\,\%$. **Le plastique est hors du seuil de $0{,}1\,\%$ fixé par les arrêtés cités**, déjà dépassé par $P_{11}$ seul.

## Bilan

Regroupez les résultats par méthode pour reprendre le sujet sans les indications.

- **I et II.** Refaire les projections à partir du produit vectoriel. Vérifier le signe de la précession avec le couple et réserver la valeur absolue à la conversion en fréquence. En régime stationnaire, repérer les quantités paires, les composantes dispersives et la largeur totale à mi-hauteur.
- **III.** Écrire les conditions initiales à chaque changement de champ. Associer la durée de cohérence à une largeur spectrale. Pour un écho, suivre une phase relative de part et d’autre du retournement et utiliser l’enveloppe des amplitudes pour accéder à $\tau$.
- **IV.** Retrouver la f.é.m. induite avant de chercher l’impédance totale. Comparer trois échelles de fréquence, celle du signal utile en bande de base, celle du filtre passe-bas et celle de la porteuse. Le changement de phase de la référence sélectionne une autre composante.
- **V à VII.** Construire un tableau des protons avec les sites équivalents, les intégrales, les déplacements et les voisins. Relever une constante en hertz et vérifier sa présence dans le massif du partenaire. Utiliser les incréments comme estimations et la symétrie comme contrainte de structure.
- **VIII.** Retenir un signal distinct par composé et comparer le résultat à une deuxième zone si elle est lisible. Le passage des fractions molaires aux fractions massiques est direct pour ces deux isomères. L’ajout dosé donne les masses de l’échantillon, qui permettent la comparaison au seuil de $0{,}1\,\%$ indiqué dans le sujet.
