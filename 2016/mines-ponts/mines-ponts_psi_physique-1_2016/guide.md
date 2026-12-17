# Mines-Ponts PSI — Physique 1 2016 · Corrigé guidé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | GPT-6.2 Astra | max · vitesse non renseignée | non renseignée | — |

## Présentation du sujet

Comment une force aussi modeste que celle d'un pas peut-elle mettre en mouvement une passerelle ? Deux informations sont nécessaires : **à quelles fréquences pousse-t-on le tablier, et à quelles fréquences répond-il fortement ?** L'épreuve construit séparément ces deux réponses avant de les comparer.

- **Partie I, Q1 à Q9.** L'oscillateur amorti donne une fonction de transfert en déplacement. La mesure de la charge et son analyse de Fourier font intervenir la durée d'acquisition et la fréquence d'échantillonnage.
- **Partie II, Q10 à Q13.** Deux bilans sur des tranches infinitésimales débouchent sur des équations d'onde. Pour la barre, le rappel vient de l'allongement ; pour la corde, du changement de direction d'une tension déjà présente.
- **Partie III, Q14 à Q19.** La rigidité de flexion remplace la tension de la corde. La séparation des variables et les conditions d'appui sélectionnent les modes propres ; un calcul numérique permet de revenir à la marche.

**Organisation possible des 3 heures**, calculatrice autorisée : 65 minutes pour la partie I, 35 pour la partie II, 65 pour la partie III et 15 de relecture. Q1, Q6, Q7 et Q10 sont de bons points d'entrée. Les difficultés se concentrent en Q8, où une durée plus longue n'est pas toujours avantageuse, et en Q17–Q19, où il faut choisir les bonnes conditions d'appui et le bon axe de flexion. Dans le texte fourni, les graduations de plusieurs figures restent lisibles mais leurs tracés ont disparu ; on distingue ci-dessous les résultats calculables des lectures qui exigeraient l'image.

## Partie I — Oscillateur simple

On étudie d'abord le mouvement autour de l'équilibre, puis la réponse à la composante **variable** de la charge. Garder l'axe orienté vers le haut pendant ces deux étapes évite de changer par inadvertance le signe de la force du marcheur.

### Q1
> [!INDICATION]
> Comparer la position d'équilibre à la longueur à vide. Dans quel sens le ressort doit-il pousser pour soutenir la masse ?

> [!INDICATION]
> Écrire d'abord l'équation pour $x$, puis lui soustraire la même équation à l'équilibre.

#### Solution

Le poids est dirigé vers le bas. La composante de la force du ressort sur la masse est $-k(x-\ell_0)$ : si le ressort est comprimé, elle est positive, comme il convient. Le frottement s'oppose à la vitesse. On obtient

$$m\ddot x=-mg-k(x-\ell_0)-\alpha\dot x.$$

La position constante $\tilde x$ vérifie $k(\ell_0-\tilde x)=mg$. Pour $X=x-\tilde x$, les dérivées ne changent pas, et il reste

$$m\ddot X+\alpha\dot X+kX=0.$$

La comparaison avec l'équation demandée donne

$$\boxed{\omega_0=\sqrt{\frac{k}{m}}}$$

$$\boxed{\xi=\frac{\alpha}{2m\omega_0}}$$

$$\boxed{\tilde x=\ell_0-\frac{g}{\omega_0^2}}$$

$\omega_0$ est la pulsation des oscillations libres en l'absence de frottement. Le paramètre $\xi$ est le taux d'amortissement, sans dimension ; la valeur critique $\xi=1$ correspond à la viscosité $2\sqrt{km}$. Avec ces notations, l'équation s'écrit bien $\ddot X+2\xi\omega_0\dot X+\omega_0^2X=0$.

> [!METHODE]
> Pour un ressort linéaire soumis à une force constante, le calcul de la position d'équilibre traite la statique une fois pour toutes. Ici la pesanteur change cette position, pas la pulsation propre.

### Q2
> [!INDICATION]
> Dans le régime sous-amorti, écrire la solution réelle sous la forme d'un sinus et d'un cosinus multipliés par une enveloppe. Dériver aussi l'enveloppe pour utiliser la vitesse initiale.

> [!INDICATION]
> Pour l'action du vent, comparer sa puissance à celle du frottement plutôt que de recommencer la résolution complète.

#### Solution

L'équation caractéristique est $r^2+2\xi\omega_0 r+\omega_0^2=0$.

**Sans amortissement**, les racines sont $\pm i\omega_0$. Le coefficient du cosinus vaut $X_0$ ; la dérivée du sinus en zéro fixe l'autre coefficient. D'où

$$\boxed{X(t)=X_0\cos(\omega_0t)+\frac{V_0}{\omega_0}\sin(\omega_0t)}$$

La masse oscille indéfiniment dans ce modèle, à la période $2\pi/\omega_0$.

**Pour $0<\xi<1$**, les racines ont une partie réelle $-a$, où $a=\xi\omega_0$, et des parties imaginaires opposées de module $\omega_d=\omega_0\sqrt{1-\xi^2}$. Écrivons

$$X(t)=e^{-at}\big[A\cos(\omega_dt)+B\sin(\omega_dt)\big].$$

À $t=0$, on a $A=X_0$ et $-aA+\omega_d B=V_0$. Il vient

$$\boxed{X(t)=e^{-at}\left[X_0\cos(\omega_dt)+\frac{V_0+aX_0}{\omega_d}\sin(\omega_dt)\right]}$$

La pseudo-période $2\pi/\omega_d$ est supérieure à la période non amortie ; l'enveloppe décroît avec le temps caractéristique $1/a$.

**En présence du vent**, la somme des forces proportionnelles à la vitesse est $-(\alpha-\beta)\dot X\,\hat u_x$. Pour l'énergie $\mathcal E=m\dot X^2/2+kX^2/2$, on en déduit

$$\frac{d\mathcal E}{dt}=(\beta-\alpha)\dot X^2.$$

L'énergie décroît si $\beta<\alpha$ et reste constante si $\beta=\alpha$. Pour **$\beta>\alpha$**, le vent injecte de l'énergie dans la vibration : c'est un amortissement effectif négatif, qui rend l'équilibre instable. Le modèle linéaire décrit l'amorce de la croissance, pas son éventuelle saturation.

### Q3
> [!INDICATION]
> Séparer la charge en sa moyenne et sa partie oscillante. Par rapport à quel équilibre le déplacement $Y$ est-il mesuré ?

> [!INDICATION]
> Préciser le signe de l'entrée avant de passer aux complexes, puis remplacer chaque dérivation par son effet sur $e^{i\omega t}$.

#### Solution

Notons $F_1=0{,}4F_0$ le module de la composante harmonique. Le poids du piéton déplace l'équilibre de la masse de $-F_0/k$. Le déplacement par rapport à ce nouvel équilibre vaut donc $Y=X+F_0/k$, conformément à l'énoncé puisque $k=m\omega_0^2$. La composante selon $\hat u_x$ de la partie oscillante est $-F_1\cos(\omega t)$, avec $\omega=2\pi f$. L'équation devient

$$\boxed{\ddot Y+2\xi\omega_0\dot Y+\omega_0^2Y=-\frac{F_1}{m}\cos(\omega t)}$$

Prenons pour $\underline E$ la représentation complexe du **membre de droite**, donc de l'accélération algébrique appliquée. En régime établi,

$$(\omega_0^2-\omega^2+2i\xi\omega_0\omega)\underline Y=\underline E.$$

La fonction de transfert est alors

$$\boxed{\underline H(\omega)=\frac{1}{\omega_0^2}\frac{1}{1-\Omega^2+2i\xi\Omega}}$$

Ici $\Omega=\omega/\omega_0$. Si l'on forme le rapport à l'entrée positive vers le bas $(F_1/m)e^{i\omega t}$, il faut un signe moins devant la formule. Cette différence de convention n'a pas d'effet sur le gain.

> [!PIEGE]
> Le transfert demandé n'est pas le déplacement divisé par une force, mais le déplacement divisé par une accélération. Son module statique vaut $1/\omega_0^2$, non $1/k$.

### Q4
> [!INDICATION]
> Pour rechercher un maximum de module, travailler sur le carré du module du dénominateur. Utiliser comme variable la pulsation réduite au carré.

#### Solution

Le module de la réponse est

$$|H|=\frac{1}{\omega_0^2\sqrt{(1-\Omega^2)^2+4\xi^2\Omega^2}}.$$

Posons $s=\Omega^2$. Sous la racine figure le polynôme

$$D(s)=s^2+(4\xi^2-2)s+1.$$

Comme le coefficient de $s^2$ est positif, le sommet est un minimum. Il se situe en $s_r=1-2\xi^2$. Il faut que ce point soit **intérieur** au domaine $s\geq0$ : sinon, le système répond le plus fortement à une charge statique, non à une excitation oscillante. Pour un système amorti, la condition et la pulsation du pic sont donc

$$\boxed{0<\xi<1/\sqrt{2}}$$

$$\boxed{\omega_r=\omega_0\sqrt{1-2\xi^2}}$$

Au minimum, $D(s_r)=4\xi^2(1-\xi^2)$. D'où

$$|H(\omega_r)|=\frac{1}{2\xi\omega_0^2\sqrt{1-\xi^2}}.$$

Dans la limite demandée,

$$\boxed{|H(\omega_r)|\simeq\frac{1}{2\xi\omega_0^2}}$$

Le cas idéal $\xi=0$ correspond à un pôle sur la pulsation d'excitation $\omega_0$ : à cette pulsation il n'existe pas de réponse forcée sinusoïdale bornée.

> [!PIEGE]
> La pseudo-pulsation $\omega_d$ se lit sur un retour libre à l'équilibre. La pulsation $\omega_r$ se mesure en balayant la fréquence d'une force imposée. Elles sont toutes deux proches de $\omega_0$ à faible amortissement, mais leurs expressions exactes diffèrent.

### Q5
> [!INDICATION]
> Identifier les deux informations indépendantes portées par un pic : sa position sur l'axe horizontal et sa hauteur par rapport à la réponse quasi statique.

> [!INDICATION]
> Si le niveau statique est difficile à lire, penser aux deux pulsations situées à trois décibels sous le maximum.

#### Solution

Il faut prendre la courbe **sans** amortisseur harmonique : les résultats de Q4 concernent un seul degré de liberté. À faible amortissement, la correction relative entre $\omega_r$ et $\omega_0$ est de l'ordre de $\xi^2$ ; **l'abscisse du sommet donne donc $\omega_0$** à cette précision.

Pour l'ordonnée, on forme un rapport sans dimension :

$$R=\frac{|H(\omega_r)|}{|H(0)|}\simeq\frac{1}{2\xi}.$$

Si $\Delta G$ est l'écart « niveau du sommet moins niveau statique », en dB, alors $R=10^{\Delta G/20}$. Ainsi,

$$\boxed{\xi\simeq\frac{1}{2}\,10^{-\Delta G/20}}$$

Pour un tracé de $20\log_{10}(\omega_0^2|H|)$, le niveau statique est déjà zéro. Une autre lecture possible exploite la largeur du pic : près de $\Omega=1$, le carré du dénominateur réduit est approximativement $4(\Omega-1)^2+4\xi^2$. Il double par rapport à son minimum pour $|\Omega-1|\simeq\xi$. En notant $\omega_-$ et $\omega_+$ les pulsations à $-3\,\mathrm{dB}$ **du sommet**, on obtient

$$\boxed{\xi\simeq\frac{\omega_+-\omega_-}{2\omega_r}}$$

Dans le texte transmis, on distingue l'unité de pulsation, les graduations et la légende, mais pas le sommet ni les intersections avec un niveau donné. **Une graduation de l'axe n'est pas une mesure du pic.** On ne peut donc chiffrer ni $\xi$ ni $\omega_0$ par cette figure. L'ordre du hertz mentionné dans l'introduction est compatible avec des pulsations de plusieurs radians par seconde.

### Q6
> [!INDICATION]
> Une excitation périodique n'est pas nécessairement sinusoïdale. Que faut-il comparer au pic du transfert si la charge comporte plusieurs raies ?

#### Solution

À chaque composante de l'excitation correspond une composante de la réponse multipliée par le transfert à **sa propre fréquence**. Ainsi, même si la fréquence fondamentale de l'action n'est pas résonante, une harmonique peut exciter un mode peu amorti. À la résonance, le facteur d'amplification par rapport au cas quasi statique est de l'ordre de $1/(2\xi)$ pour l'oscillateur de Q4.

Déterminer les fréquences de résonance permet donc de **repérer les cas de forte réponse**, gênants pour le confort et potentiellement dommageables par contraintes répétées. On peut ensuite modifier la raideur ou la masse, ou amortir spécifiquement le mode concerné.

### Q7
> [!INDICATION]
> La grandeur à mesurer est la force transmise au sol. Distinguer une technologie qui mesure aussi une charge constante d'une technologie surtout sensible aux variations.

#### Solution

Une solution est une **plateforme dynamométrique** : les appuis du plateau comportent des éléments élastiques instrumentés par des jauges. La déformation fait varier leur résistance et déséquilibre un pont électrique. Après tarage et étalonnage, sa tension représente l'effort vertical. On somme les réactions mesurées sous le plateau, ou les charges de deux appuis instrumentés si chaque pied est mesuré séparément.

Un capteur **piézoélectrique** délivre une charge électrique en réponse à l'effort. Avec un conditionnement adapté, il permet de suivre la composante dynamique du pas. En revanche, les fuites électriques ne permettent pas de conserver indéfiniment un signal proportionnel à un poids constant.

> [!METHODE]
> Pour proposer un capteur, expliciter la chaîne de mesure : « force → déformation → variation électrique étalonnée » est plus précis que « utiliser une jauge ». Un accéléromètre posé sur le tablier mesurerait sa réponse et non directement la charge du piéton.

### Q8
> [!INDICATION]
> Construire, pour chaque enregistrement, deux colonnes différentes : la fréquence maximale accessible et le pas entre deux fréquences de calcul.

> [!INDICATION]
> Pour interpréter les raies attendues, distinguer le temps entre deux pas successifs du temps entre deux contacts du même pied.

#### Solution

**Ce que fixent les acquisitions.** Il y a $N-1$ intervalles entre le premier et le dernier des $N=300$ échantillons. Si $T=t_{\max}-t_{\min}$, le pas temporel vaut $\Delta t=T/(N-1)$. La fréquence d'échantillonnage est son inverse. Le spectre des échantillons est périodique de période $f_e$ : pour un signal réel, on représente habituellement les fréquences de zéro à $f_e/2$. Une composante supérieure à cette limite est confondue avec une fréquence plus basse si on ne la filtre pas **avant** l'échantillonnage.

Le pas entre cases fréquentielles est $f_e/N$, pratiquement $1/T$ ici. Les deux critères donnent :

| Spectre | Durée $T$ (s) | $f_e$ (Hz) | Limite $f_e/2$ (Hz) | Pas $\delta f$ (Hz) |
|---|---:|---:|---:|---:|
| 1 | 179 | 1,67 | 0,835 | 0,0056 |
| 2 | 26 | 11,5 | 5,75 | 0,038 |
| 3 | 89 | 3,36 | 1,68 | 0,011 |
| 4 | 9 | 33,2 | 16,6 | 0,111 |

**Choix du spectre.** À nombre de points fixé, allonger l'enregistrement affine le pas fréquentiel **en réduisant la bande accessible**.

- Le spectre **1** a le pas le plus fin, mais ne couvre même pas $1\,\mathrm{Hz}$. Des raies apparemment lentes peuvent être des images repliées de la cadence.
- Le spectre **3** couvre un domaine un peu plus large, encore insuffisant pour une cadence voisine de $2\,\mathrm{Hz}$ et ses harmoniques. Un pic situé dans sa bande ne prouve pas que son origine soit une oscillation à cette fréquence.
- Le spectre **4** est le plus pertinent pour un **premier inventaire** : on peut y rechercher des composantes jusqu'à environ $16{,}6\,\mathrm{Hz}$. Les pics y sont en revanche localisés moins finement.
- Le spectre **2** est le **meilleur compromis pour mesurer la cadence et les premières harmoniques** : par exemple, les domaines de $2$ et $4\,\mathrm{Hz}$ sont accessibles avec un pas de $0{,}038\,\mathrm{Hz}$. Cette exploitation suppose que les composantes au-dessus de $5{,}75\,\mathrm{Hz}$ ne produisent pas de repliement significatif. La comparaison avec le spectre 4 aiderait à le vérifier.

**Ce qui est prévisible physiquement.** La charge combinée reste de moyenne positive : sauf soustraction préalable de la moyenne, elle donne une contribution à $f=0$. La succession pied droit–pied gauche produit un effort vertical comparable à chaque pas. Pour un intervalle de quelques dixièmes de seconde entre pas, on attend une cadence d'ordre hertz, typiquement voisine de deux pas par seconde. Si la forme se répète sans être sinusoïdale, le spectre contient des multiples entiers de cette cadence. Dans le modèle simplifié de Q3, seule la première harmonique est conservée en plus de la moyenne. Si les pieds ne chargent pas le sol de manière identique, la répétition exacte peut n'avoir lieu qu'après deux pas, ce qui autorise aussi une composante à $f_{\rm pas}/2$.

Enfin, une durée d'observation finie et une marche pas tout à fait régulière peuvent étaler les raies autour de leur fréquence centrale. **Les quatre tracés eux-mêmes ont disparu de l'extraction** : on peut justifier les domaines fréquentiels et le choix de l'acquisition, mais pas annoncer des fréquences mesurées ni classer les amplitudes des harmoniques.

### Q9
> [!INDICATION]
> Faire le rapprochement en trois étapes : spectre de la force, gain du tablier dans la même bande, effet d'une masse auxiliaire accordée.

> [!INDICATION]
> Avant de comparer au déplacement de $75\,\mathrm{mm}$, vérifier la direction du mouvement dont parle l'introduction.

#### Solution

La charge statique d'un piéton produirait une compression supplémentaire $F_0/k$. La composante harmonique a, elle, une amplitude de $0{,}4F_0$. Si sa fréquence est proche d'une résonance peu amortie, Q4 donne

$$\frac{|Y_m|}{F_0/k}\simeq\frac{0{,}4}{2\xi}.$$

Le facteur décisif n'est donc pas seulement le poids sur le tablier. C'est la présence d'un **effort périodique dans la bande de forte réponse**. La marche fournit des sollicitations à l'échelle du hertz, ordre de grandeur des oscillations observées. Avec beaucoup de piétons, les efforts peuvent se renforcer s'ils deviennent cohérents. En particulier, un tablier qui bouge de côté peut inciter les piétons à adapter leurs appuis, renforçant en retour l'effort latéral. Ce mécanisme est compatible avec le rôle de l'affluence rapporté par le sujet. La force modélisée en Q3 est verticale : elle illustre l'amplification mais ne prédit ni le spectre latéral ni les $75\,\mathrm{mm}$ observés dans cette direction.

Un **amortisseur harmonique** est un oscillateur auxiliaire accordé près de la fréquence gênante. Dans cette bande, le déplacement relatif de sa masse produit une réaction qui s'oppose au mouvement du tablier ; l'élément visqueux dissipe de l'énergie. Le système couplé a deux degrés de liberté : on peut ainsi remplacer un pic unique élevé par deux pics moins élevés séparés par un creux. Ce qui importe en service est la baisse de $|H|$ dans la bande des sollicitations piétonnes. C'est la comparaison à faire entre les courbes 1 et 2 ; aucune atténuation chiffrée ne peut être lue sur le texte extrait.

## Partie II — Système élastique continu

Le principe commun aux deux modèles est d'isoler une tranche. Les efforts exercés sur ses deux faces ne s'additionnent pas en norme : leur **différence** est précisément ce qui produit l'accélération.

### Q10
> [!INDICATION]
> Dans la loi de Hooke, isoler le facteur géométrique sans dimension et identifier la nature de $F/S$.

#### Solution

L'allongement relatif $\Delta L/L$ est un rapport de longueurs. Le module d'Young est donc de même dimension que la contrainte de traction $F/S$, c'est-à-dire une force par unité de surface. L'unité SI demandée est **le pascal ($\mathrm{Pa}$)**.

### Q11
> [!INDICATION]
> $x$ repère une section au repos. Écrire les positions actuelles de deux sections voisines avant d'effectuer un développement limité.

> [!INDICATION]
> La loi de Hooke fournit l'effort à travers une section ; le principe fondamental de la dynamique utilise la différence de deux de ces efforts.

#### Solution

La tranche de référence $[x,x+dx]$ a pour longueur actuelle

$$d\ell=dx+X(x+dx,t)-X(x,t).$$

Au premier ordre, la différence des déplacements vaut $\partial_xX\,dx$. Il en résulte

$$\frac{d\ell-dx}{dx}=\partial_xX.$$

Si cette quantité est positive, la tranche est étirée et la partie de droite tire celle de gauche vers les $x$ croissants. La force algébrique s'écrit aussi bien en traction qu'en compression :

$$\boxed{\vec F(x,t)=ES\,\partial_xX\,\hat u_x}$$

À droite de la tranche agit $\vec F(x+dx,t)$ ; à gauche agit $-\vec F(x,t)$ par action-réaction. En appliquant la dynamique à la masse $\rho S\,dx$, puis en faisant tendre $dx$ vers zéro, on obtient successivement

$$\rho S\,dx\,\partial_t^2X=F(x+dx,t)-F(x,t),$$

$$\rho S\,\partial_t^2X=\partial_x(ES\,\partial_xX).$$

Comme $E$ et $S$ sont constants,

$$\boxed{\partial_t^2X=\frac{E}{\rho}\,\partial_x^2X}$$

Il s'agit d'une onde **longitudinale** de célérité $\sqrt{E/\rho}$. Une déformation uniforme produit une tension uniforme, mais n'accélère pas la tranche : les deux forces se compensent alors.

### Q12
> [!INDICATION]
> Projeter d'abord sur l'axe où l'accélération est nulle. Ne remplacer le cosinus par son approximation qu'après avoir écrit le bilan.

#### Solution

La tension à droite est $T(x+dx,t)\hat u_\tau(x+dx,t)$ ; celle exercée sur le tronçon à gauche est $-T(x,t)\hat u_\tau(x,t)$. La longueur actuelle du tronçon vaut

$$d\ell=\sqrt{1+(\partial_xy)^2}\,dx.$$

L'écart entre $d\ell$ et $dx$ est du deuxième ordre en pente. À l'ordre de l'étude, la masse est donc $\mu\,dx$ et l'accélération est purement verticale. Horizontalement, on obtient

$$0=[T\cos\alpha](x+dx,t)-[T\cos\alpha](x,t).$$

C'est d'abord **la composante horizontale** qui est indépendante de $x$. Or $\cos\alpha=1+O(\alpha^2)$. On en déduit qu'à l'ordre linéaire **le module lui-même est uniforme**, noté $T_0$.

> [!PIEGE]
> Ce bilan ne démontre que l'uniformité spatiale. Pour utiliser une célérité constante, on considère une corde soumise à une prétension qui ne varie pas au cours de l'expérience.

### Q13
> [!INDICATION]
> Reprendre le même bilan sur l'autre axe. Quelle différence géométrique entre les deux faces peut donner une force verticale même si les modules des tensions sont égaux ?

#### Solution

Les deux tensions ont des directions légèrement différentes. La résultante de leurs composantes verticales donne

$$\mu\,dx\,\partial_t^2y=[T\sin\alpha](x+dx,t)-[T\sin\alpha](x,t).$$

On peut remplacer $\sin\alpha$ par $\tan\alpha=\partial_xy$ à l'ordre linéaire. Puisque la tension est uniforme, il reste $\mu\,\partial_t^2y=T_0\,\partial_x^2y$. On reconnaît l'équation des ondes transversales :

$$\boxed{\partial_t^2y=c_\ell^2\,\partial_x^2y}$$

$$\boxed{c_\ell=\sqrt{\frac{T_0}{\mu}}}$$

Le rapport d'une force à une masse par unité de longueur a bien la dimension d'une vitesse au carré. À la différence de Q11, il n'est pas nécessaire de modifier la longueur du tronçon au premier ordre pour créer la force de rappel.

## Partie III — Modèle de la poutre élancée

La corde tendue de la partie II et la poutre de cette partie ne s'opposent pas à la déformation de la même façon. Pour la poutre, le terme spatial est d'ordre quatre. Cela change à la fois le nombre de conditions aux limites et la dépendance des fréquences propres envers le numéro du mode.

### Q14
> [!INDICATION]
> Dessiner mentalement les profils à deux dates où $g$ est non nul. Le second profil est-il translaté ou simplement multiplié par un nombre ?

#### Solution

Pour une solution réelle $y(x,t)=f(x)g(t)$, les points où $f(x)=0$ restent toujours au repos. Entre ces nœuds, tous les points ont la même dépendance temporelle, à un facteur algébrique près. Le profil n'avance pas : c'est une **onde stationnaire**.

Dans le régime linéaire des petites déformations, une poutre de longueur finie munie de conditions aux limites fixes admet des modes propres. Les appuis réfléchissent les ondes ; dans le cas d'un profil sinusoïdal, la superposition de deux ondes harmoniques de même amplitude se propageant en sens opposés donne justement une onde stationnaire. Dans le modèle conservatif, un mode propre excité seul conserve son profil et son amplitude d'oscillation. Des conditions initiales quelconques peuvent en revanche exciter plusieurs modes : le mouvement total ne se réduit alors pas, en général, à un seul produit $f(x)g(t)$.

### Q15
> [!INDICATION]
> Après substitution, rassembler d'un côté ce qui dépend de $x$ et de l'autre ce qui dépend de $t$. Le caractère constant du rapport et son signe sont deux questions distinctes.

> [!INDICATION]
> Pour justifier le signe, considérer un mode de flexion stable. On peut utiliser les conditions d'appui simple données pour la suite et intégrer $f f^{(4)}$ sur la poutre.

#### Solution

L'équation de la poutre devient $\rho S f g''+EI f^{(4)}g=0$. Aux points où le produit est non nul,

$$-\frac{g''(t)}{g(t)}=\frac{EI}{\rho S}\frac{f^{(4)}(x)}{f(x)}.$$

Le premier membre ne dépend que du temps et le second que de la position : leur valeur commune est une constante $\lambda$. Les équations différentielles ainsi obtenues restent valables aux zéros des fonctions par continuité.

**Pourquoi $\lambda$ est-elle positive ?** Pour les appuis simples retenus dans le problème, $f$ et $f''$ sont nuls aux extrémités. Deux intégrations par parties donnent

$$\int_0^L f f^{(4)}\,dx=[f f'''-f'f'']_0^L+\int_0^L(f'')^2\,dx.$$

Le crochet est nul. L'intégrale restante est strictement positive pour un mode non nul : sinon $f$ serait affine et, étant nulle aux deux bouts, identiquement nulle. L'équation spatiale intégrée contre $f$ donne donc

$$\lambda=\frac{EI}{\rho S}\frac{\int_0^L(f'')^2\,dx}{\int_0^L f^2\,dx}>0.$$

On écrit $\lambda=\omega^2$. Les équations et la solution temporelle sont

$$\boxed{f^{(4)}-\frac{\rho S\omega^2}{EI}f=0}$$

$$\boxed{g''+\omega^2g=0}$$

$$g(t)=P\cos(\omega t)+Q\sin(\omega t).$$

Le mode vibre donc périodiquement à pulsation constante. La séparation seule donnait une constante ; c'est le caractère de **vibration stable non rigide** qui justifie d'en faire le carré d'une pulsation non nulle.

**Comptage.** À $\omega$ fixée, l'équation spatiale est d'ordre quatre et l'équation temporelle d'ordre deux : il y a **quatre plus deux constantes d'intégration**. Dans le produit, multiplier $f$ par un facteur non nul et diviser $g$ par le même facteur ne change pas $y$ : les six constantes formelles ne représentent pas six paramètres physiques indépendants. Les appuis sélectionnent $\omega$ et la forme de $f$ à une normalisation près. Pour un mode ainsi normalisé, seules restent les deux constantes déterminées par le déplacement et la vitesse initiaux.

### Q16
> [!INDICATION]
> Tester une exponentielle spatiale. Classer les quatre racines selon qu'elles sont réelles ou imaginaires pures, puis former des solutions réelles.

#### Solution

En posant $f(x)=e^{rx}$ dans l'équation de Q15 et en simplifiant par l'exponentielle, on obtient $r^4=\rho S\omega^2/(EI)$. Le membre de droite est positif. Sa racine quatrième réelle positive est

$$\boxed{\beta=\left(\frac{\rho S\omega^2}{EI}\right)^{1/4}}$$

$\beta$ a la dimension de l'inverse d'une longueur, ce qui rend $\beta x$ sans dimension. Les deux racines imaginaires $\pm i\beta$ donnent un cosinus et un sinus, tandis que les deux racines réelles $\pm\beta$ donnent deux exponentielles, ou, de façon équivalente, un cosinus et un sinus hyperboliques. Les racines étant distinctes, ces quatre solutions forment une base :

$$\boxed{f(x)=A\cos(\beta x)+B\sin(\beta x)+C\cosh(\beta x)+D\sinh(\beta x)}$$

> [!PIEGE]
> La poutre a une longueur finie. On ne peut pas éliminer les fonctions hyperboliques sous prétexte qu'elles croîtraient à l'infini. Ce sont les conditions d'appui qui décideront si elles contribuent.

### Q17
> [!INDICATION]
> Commencer à gauche, où les fonctions trigonométriques et hyperboliques ont des valeurs simples. Comparer les conditions sur $f$ et sur $f''$.

> [!INDICATION]
> À droite, chercher une solution non identiquement nulle. Cette exigence sélectionne les valeurs de $\beta$.

#### Solution

Un appui simple bloque le déplacement vertical mais laisse tourner la section. Il impose un moment fléchissant nul, donc ici une courbure nulle : les conditions sont bien $f=f''=0$, et non $f=f'=0$.

À $x=0$, l'annulation du déplacement impose $A+C=0$. Dans la dérivée seconde, le cosinus porte un signe moins, le cosinus hyperbolique un signe plus : $-A+C=0$. D'où $A=C=0$. À $x=L$, la condition de déplacement puis la condition de courbure divisée par $\beta^2$ donnent

$$B\sin(\beta L)+D\sinh(\beta L)=0,$$

$$-B\sin(\beta L)+D\sinh(\beta L)=0.$$

Par addition, $D\sinh(\beta L)=0$. On a $\beta L>0$ et par conséquent $D=0$. Par différence, $B\sin(\beta L)=0$ ; imposer aussi $B=0$ ne donnerait aucune vibration. Il faut donc $\beta_n=n\pi/L$, où $n$ est entier strictement positif. En revenant à la relation entre $\beta$ et $\omega$, on obtient

$$\boxed{\omega_n=\left(\frac{n\pi}{L}\right)^2\sqrt{\frac{EI}{\rho S}}}$$

Le profil associé est proportionnel à $\sin(n\pi x/L)$. Le cas $\omega=0$ ne fournit pas de mode supplémentaire : un profil statique sans charge vérifie $f^{(4)}=0$ et les quatre conditions d'appui ne laissent que la solution nulle.

> [!METHODE]
> Comparer les lois modales : pour la corde tendue sur deux appuis, la pulsation est proportionnelle au nombre d'onde ; pour la poutre en flexion, elle est proportionnelle à son carré. Doubler $n$ multiplie ici la fréquence par quatre.

### Q18
> [!INDICATION]
> Avant de compter quoi que ce soit, comparer les déplacements des deux bords du tablier à une même abscisse. Écarter les formes qui nécessiteraient un déplacement latéral ou une torsion.

> [!INDICATION]
> Une fois la famille de modes reconnue, chercher les sections immobiles entre les deux appuis sur une déformée de vibration non nulle.

#### Solution

Le modèle est décrit par une seule fonction $y(x,t)$, commune à toute la largeur du tablier. On doit donc retrouver une **flexion dans le plan vertical longitudinal**. Une section peut s'incliner suivant la pente longitudinale, mais son bord droit ne peut pas se soulever pendant que son bord gauche s'abaisse. Un tel dessin représenterait une torsion. De même, une ligne moyenne infléchie dans le plan horizontal ne représente pas la flexion verticale de cette section du sujet.

Pour chaque dessin restant, la forme spatiale doit avoir deux nœuds d'extrémité et les nœuds intérieurs du sinus de Q17. La lecture se fait ainsi :

| Profil vertical entre les appuis | Nœuds intérieurs | Indice |
|---|---:|---:|
| Une arche | 0 | $n=1$ |
| Deux ventres de sens opposés | 1 | $n=2$ |
| Trois ventres de sens alternés | 2 | $n=3$ |
| $p$ ventres successifs | $p-1$ | $n=p$ |

Il faut compter **le long de la portée**, et non additionner les ventres vus sur les deux bords. Dans l'extrait, les huit lettres a à h sont lisibles mais pas les déformées ; aucune correspondance lettre–indice ne peut être établie sans les dessins.

### Q19
> [!INDICATION]
> Pour comparer aux pas du piéton, convertir les pulsations en hertz. Simplifier $I/S$ avant de remplacer les données numériques.

> [!INDICATION]
> Pour la flexion latérale, déterminer de nouveau l'axe autour duquel la section fléchit. Pour le forçage latéral, se demander au bout de combien de pas l'effort reprend le même sens.

#### Solution

**Fréquences des travées.** Comme première estimation, isolons chaque travée de longueur $L$ entre deux appuis simples. En divisant la pulsation de Q17 par $2\pi$, on obtient

$$f_n=\frac{\pi n^2}{2L^2}\sqrt{\frac{EI}{\rho S}}.$$

Pour la flexion verticale, l'axe de flexion est parallèle à $\hat u_z$ et $I_z/S=h^2/12$. Pour la flexion latérale, cet axe est parallèle à $\hat u_y$ et $I_y/S=b^2/12$. On peut donc écrire $f_{n,\mathrm v}=C_{\mathrm v} n^2/L^2$ et $f_{n,\mathrm{lat}}=C_{\mathrm{lat}} n^2/L^2$, avec

$$C_{\mathrm v}=\frac{\pi h}{2}\sqrt{\frac{E}{12\rho}}\simeq2{,}45\times10^3\,\mathrm{m^2\,s^{-1}},$$

$$C_{\mathrm{lat}}=\frac{\pi b}{2}\sqrt{\frac{E}{12\rho}}\simeq9{,}17\times10^3\,\mathrm{m^2\,s^{-1}}.$$

Pour une même travée et un même indice, la fréquence latérale est donc plus élevée d'un facteur $b/h\simeq3{,}74$. Voici les fréquences calculées, **toutes en hertz** :

| $L$ (m) | Verticale, $n=1$ | Verticale, $n=2$ | Verticale, $n=3$ | Verticale, $n=4$ | Latérale, $n=1$ | Latérale, $n=2$ |
|---:|---:|---:|---:|---:|---:|---:|
| 70 | 0,501 | 2,00 | 4,51 | 8,01 | 1,87 | 7,49 |
| 144 | 0,118 | 0,473 | 1,06 | 1,89 | 0,442 | 1,77 |
| 108 | 0,210 | 0,841 | 1,89 | 3,36 | 0,786 | 3,14 |

**Comparaison verticale.** Une charge qui se reproduit près de deux fois par seconde peut exciter le mode 2 de la première travée. Une cadence un peu moindre, près de $1{,}9\,\mathrm{Hz}$, est compatible avec le mode 4 de la deuxième et le mode 3 de la troisième. Ces exemples suffisent à répondre **oui** à la question de possibilité. Une harmonique de la marche peut elle aussi rencontrer une fréquence propre. Pour une marche donnée, la réponse dépend de l'écart de fréquence par rapport à la largeur du pic et de la répartition spatiale de la charge : des forces qui agissent sur des ventres de signes opposés peuvent se compenser dans un mode.

**Comparaison latérale.** Une force strictement verticale ne force pas la flexion latérale du modèle linéaire. Or la marche réelle comporte aussi un effort horizontal. Dans la direction latérale, le transfert de l'appui d'un pied à l'autre inverse le sens du balancement. Pour des pas symétriques, la fréquence fondamentale attendue est donc voisine de $f_{\rm pas}/2$, non de $f_{\rm pas}$. Par exemple, le mode latéral à $0{,}786\,\mathrm{Hz}$ de la travée de $108\,\mathrm m$ correspondrait à une cadence d'environ $1{,}57$ pas par seconde. **Un accord latéral est donc plausible**, sans être automatique pour toute marche. Les modes latéraux calculés vers $1{,}77$ et $1{,}87\,\mathrm{Hz}$ sont également à l'échelle du hertz, mais la présence d'une raie **verticale** près de ces fréquences ne prouve pas l'existence d'une raie **latérale** au même endroit.

**Portée de l'estimation.** Si l'on ignorait les appuis intermédiaires et prenait $L=322\,\mathrm m$, on obtiendrait par exemple un fondamental vertical de seulement $0{,}0237\,\mathrm{Hz}$ et un mode vertical $n=9$ vers $1{,}92\,\mathrm{Hz}$. Ce serait la réponse d'une poutre sur **deux** appuis distants de $322\,\mathrm m$, pas celle du pont décrit. Inversement, isoler les trois travées néglige leur solidarité. Pour calculer les modes du tablier continu sur quatre appuis, il faudrait imposer le déplacement nul sur chacun d'eux et raccorder les solutions des travées, notamment par continuité de la pente et du moment de flexion. Les calculs du tableau repèrent des fréquences candidates ; ils ne constituent pas une mesure des modes du pont réel.

## Bilan

Trois vérifications se transposent à d'autres problèmes de vibrations :

1. **Quel déplacement mesure-t-on ?** Partir de l'équilibre sous la charge moyenne, puis calculer la réponse à la partie oscillante. Ne pas confondre pulsation propre, pseudo-pulsation et pulsation du pic de déplacement.
2. **Quelle fréquence peut-on réellement identifier ?** Calculer séparément la limite de Nyquist et le pas fréquentiel. Un pic très fin peut être entièrement replié ; une fréquence exprimée en hertz ne se compare à une pulsation qu'après conversion.
3. **Quel mode la force peut-elle exciter ?** Identifier les appuis, la direction de flexion, les nœuds et les ventres. Un accord en fréquence ne produit une forte réponse que si la charge agit effectivement sur ce mode et si l'amortissement est assez faible.
