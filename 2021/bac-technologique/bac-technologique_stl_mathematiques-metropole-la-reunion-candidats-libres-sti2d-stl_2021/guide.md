# Bac technologique STL — Mathématiques — Métropole — La Réunion (candidats libres) STI2D & STL 2021 · Corrigé guidé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | GPT-6.2 Sol | max · standard | non renseignée | — |
| Révision | Claude Haiku 5.5 | max · standard | 20/12/2026 | [voir le diff](https://github.com/knoel99/corriges-concours/commits/master/2021/bac-technologique/bac-technologique_stl_mathematiques-metropole-la-reunion-candidats-libres-sti2d-stl_2021/guide.md) |

## Présentation du sujet

Le document 21-TLPCMAME2 est l’épreuve de spécialité Physique-Chimie et Mathématiques de la série STL, session 2021. L’épreuve dure trois heures et comporte 14 points en physique-chimie et 6 points en mathématiques. La calculatrice en mode examen actif ou sans mémoire est autorisée. Le document réponse de la page 13 est à rendre avec la copie.

- **Exercice 1 (4 points).** Relier une loi de vitesse à un modèle exponentiel. Les trois graphes permettent ensuite de confronter le modèle d’ordre 1 aux données et d’estimer la date de franchissement d’un seuil.
- **Exercice 2 (6 points).** Calculer les apports d’énergie d’un avion solaire, puis traduire la croisière en un équilibre de forces. Le calcul de surface dépend de la projection verticale.
- **Exercice 3 (4 points).** Choisir quatre questions parmi six. Le calcul de $g(0)$, la primitive et le logarithme sont des applications directes. La question 2 mobilise la dérivée puis les variations de la même fonction.
- **Exercice 4 (6 points).** Choisir l’option A sur la stéréochimie et les biopiles ou l’option B sur l’équilibre acide-base et le contrôle du pH. Les deux options sont résolues ci-dessous.

Au début de l’épreuve, repérer les questions de l’exercice 3 et l’option de l’exercice 4 que l’on maîtrise le mieux. Garder quelques minutes pour relire les unités, les signes et les réponses portées sur le document à rendre. Pour travailler avec ce corrigé, chercher chaque question, lire une indication en cas de blocage, puis reprendre la recherche avant de déplier la solution.

## Exercice 1 — Pouvoir virucide d’une eau de Javel

Les Q1 à Q4 construisent le modèle de cinétique. Les Q5 à Q8 s’appuient sur les graphes pour en identifier le paramètre et comparer la concentration à la valeur minimale de l’énoncé.

**Rappel de cours.** Une dérivée de concentration mesure une variation instantanée. Le signe de la pente indique si la grandeur augmente ou diminue. L’exposant d’une exponentielle est sans unité.

### Q1

> [!INDICATION]
> Quel est le signe de la dérivée de la concentration d’un réactif qui disparaît ? Relier ce signe à celui de la vitesse d’une réaction qui avance.

#### Solution

Le volume de solution est constant et le coefficient stœchiométrique de l’ion hypochlorite dans l’équation vaut 1. La vitesse volumique de réaction est donc la vitesse de disparition de cet ion.

$$\boxed{v(t)=-\frac{\mathrm{d}C}{\mathrm{d}t}(t)}$$

> [!METHODE]
> À volume constant, dans le cas général, on divise la vitesse de disparition du réactif par son coefficient stœchiométrique.

### Q2

> [!INDICATION]
> L’ordre indique la puissance à laquelle intervient la concentration. Déduire l’unité de $k$ de celles de la concentration et de la vitesse.

#### Solution

Pour une réaction d’ordre 1 par rapport à l’ion hypochlorite, la vitesse est proportionnelle à sa concentration.

$$\boxed{v(t)=kC(t)}$$

Dans les graphes de l’énoncé, la vitesse est mesurée en $\mathrm{mol\,L^{-1}\,j^{-1}}$ et la concentration en $\mathrm{mol\,L^{-1}}$. Leur quotient donne l’unité cherchée.

$$\frac{\mathrm{mol\,L^{-1}\,j^{-1}}}{\mathrm{mol\,L^{-1}}}=\mathrm{j^{-1}}$$

### Q3

> [!INDICATION]
> Les deux expressions précédentes désignent la même vitesse. Les identifier puis ramener les deux termes du même côté.

#### Solution

En identifiant les deux expressions de $v(t)$, on obtient $-C'(t)=kC(t)$, d’où l’équation différentielle.

$$\boxed{C'(t)+kC(t)=0}$$

### Q4

> [!INDICATION]
> Reconnaître une équation de la forme $y'=ay$ et rappeler la famille des fonctions qui la vérifient.

> [!INDICATION]
> Pour déterminer la constante multiplicative, évaluer la fonction à la date initiale.

#### Solution

Les solutions de l’équation $C'=-kC$ sont de la forme $A\mathrm{e}^{-kt}$, où $A$ est une constante. En prenant $t=0$, on trouve $A=C(0)$. La concentration initiale est donc $C_0=C(0)$, soit $0{,}380\ \mathrm{mol\,L^{-1}}$ pour la solution commerciale de l’énoncé.

$$\boxed{C(t)=C_0\mathrm{e}^{-kt}}$$

On peut vérifier la solution obtenue en la dérivant. La dérivation fait apparaître le facteur $-k$, qui est précisément le coefficient de $C$ dans l’équation $C'=-kC$.

$$C'(t)=-kC_0\mathrm{e}^{-kt}$$

### Q5

> [!INDICATION]
> Prendre le logarithme de la loi de Q4. Quelle forme de graphe cette transformation prévoit-elle ?

> [!INDICATION]
> Pour distinguer une proportionnalité d’une simple relation affine, regarder le passage de la droite par l’origine sur le graphe 3.

#### Solution

Le graphe 1 montre que les points expérimentaux de $\ln C(t)$ en fonction de $t$ suivent une droite décroissante, comme le prévoit la loi d’ordre 1.

$$\ln C(t)=\ln C_0-kt$$

Le graphe 2 est bien ajusté par la décroissance exponentielle obtenue en Q4. Sur le graphe 3, les points de $v$ en fonction de $C$ sont proches d’une droite passant par l’origine. **Les trois graphes sont compatibles avec l’ordre 1**, notamment avec la proportionnalité entre $v$ et $C$.

> [!METHODE]
> Pour tester un modèle, chercher une représentation dont on peut justifier la forme à l’avance. Ici, le logarithme transforme le facteur exponentiel en un terme du premier degré en $t$.

### Q6

> [!INDICATION]
> Comparer le coefficient de $t$ dans l’équation du graphe 1 à celui donné par la loi de Q5. Recouper avec le coefficient de proportionnalité du graphe 3.

#### Solution

Le graphe 1 donne pour pente $-0{,}0042$ lorsque $t$ est en jours. Cette pente vaut $-k$. Le graphe 3 donne également $0{,}0042$ comme coefficient de proportionnalité entre la vitesse et la concentration. À $20\,^\circ\mathrm{C}$, on obtient donc

$$\boxed{k=4{,}2\times 10^{-3}\ \mathrm{j^{-1}}}$$

L’exposant dans l’ajustement du graphe 2 utilise la même constante.

### Q7

> [!INDICATION]
> À partir de quelle concentration le critère est-il satisfait ? Repérer si le modèle fait croître ou décroître la concentration.

> [!INDICATION]
> Pour trouver la date au seuil, isoler l’exponentielle puis utiliser la fonction inverse.

#### Solution

Le critère de l’énoncé est $C(t)\geq C_{\min}$. Comme $C$ est strictement décroissante, la durée maximale est la date $t_\ast$ où la concentration atteint le seuil.

$$C_0\mathrm{e}^{-kt_\ast}=C_{\min}$$

On divise par $C_0$, strictement positif, pour isoler l’exponentielle.

$$\mathrm{e}^{-kt_\ast}=\frac{C_{\min}}{C_0}$$

Le logarithme népérien permet alors de récupérer l’exposant.

$$-kt_\ast=\ln\left(\frac{C_{\min}}{C_0}\right)$$

On divise par $-k$ et l’on utilise le fait que changer le signe du logarithme revient à inverser son argument.

$$t_\ast=\frac{\ln(C_0/C_{\min})}{k}$$

$$t_\ast\approx 383{,}2\ \mathrm{j}$$

Le calcul utilise $C_0/C_{\min}=0{,}380/0{,}076$ et $k=0{,}0042\ \mathrm{j^{-1}}$. Cette date appartient à l’intervalle $[0\,;400]$. **La solution satisfait le critère virucide de l’énoncé pendant environ 380 jours.**

L’égalité au seuil est admise, puisque $C_{\min}$ est la concentration minimale exigée. Dans le modèle, les dates qui satisfont le critère sont donc celles de l’intervalle $[0\,;t_\ast]$.

### Q8

> [!INDICATION]
> Comparer le délai recommandé à la date du seuil et préciser l’usage auquel ce seuil se rapporte.

#### Solution

L’étiquette indique un délai d’utilisation de trois ans à compter de la fabrication. À $20\,^\circ\mathrm{C}$, le modèle place le franchissement du seuil fixé dans l’énoncé au bout d’un peu plus d’un an. **Le délai de trois ans est donc trop long pour garantir cet usage virucide dans les conditions étudiées.**

> [!PIEGE]
> Les mesures de concentration du graphe 2 vont jusqu’à 200 jours. Le seuil calculé repose sur la prolongation du modèle jusqu’à 400 jours donnée en Q7.

## Exercice 2 — Un avion solaire pour la stratosphère

Le premier bilan étudie l’alimentation du moteur. Le second isole l’avion en croisière pour relier le mouvement aux forces extérieures.

**Rappel de cours.** Une puissance est une énergie transférée par unité de temps. Avant de calculer un rendement, choisir le système étudié et identifier ses transferts entrants et sortants.

**1. L’avion SolarStratos**

### Q1.1

> [!INDICATION]
> Repérer dans la déclaration les contraintes auxquelles le pilote et l’avion sont soumis une fois en altitude.

#### Solution

Deux contraintes sont **la température d’environ $-70\,^\circ\mathrm{C}$** à laquelle l’avion et le pilote sont exposés, et **la faible pression en altitude**, qui impose au pilote une combinaison pressurisée puisque l’habitacle est dépourvu de pressurisation.

### Q1.2

> [!INDICATION]
> Suivre les quatre flèches à compléter du DR 1. Pour chacune, identifier le mode par lequel l’énergie passe de la source au récepteur.

#### Solution

Sur le document réponse DR 1, on complète les quatre flèches suivantes.

| Flèche | Transfert d’énergie |
| --- | --- |
| Soleil → panneaux photovoltaïques | Radiatif (énergie lumineuse) |
| Panneaux photovoltaïques → moteur électrique | Électrique |
| Batterie → moteur électrique | Électrique |
| Moteur électrique → hélice | Mécanique |

Sur le DR, la forme d’énergie de chaque source est écrite dans son cercle : énergie nucléaire pour le Soleil, énergie chimique pour la batterie. Le mode de transfert est à écrire sur les pointillés près de chaque flèche.

### Q1.3

> [!INDICATION]
> Penser à l’effet thermique du passage d’un courant dans un conducteur qui possède une résistance.

#### Solution

Les pertes correspondent à une **dissipation thermique par effet Joule**. Les conducteurs du moteur s’échauffent au passage du courant électrique du fait de leur résistance.

Pour un conducteur de résistance $R$ traversé par un courant d’intensité $I$, la puissance dissipée par ce phénomène est donnée par

$$P_{\mathrm{J}}=RI^2$$

### Q1.4

> [!INDICATION]
> Interpréter le watt par mètre carré comme une puissance reçue par unité de surface. Passer à l’ensemble des panneaux.

#### Solution

On note $G$ l’éclairement solaire moyen et $S_{\mathrm{PV}}$ la surface totale des panneaux. La puissance reçue est

$$P_{\mathrm{Sol}}=G S_{\mathrm{PV}}$$

Le produit des unités $\mathrm{W\,m^{-2}}$ et $\mathrm{m^2}$ donne des watts. Pour $G=1200\ \mathrm{W\,m^{-2}}$ et $S_{\mathrm{PV}}=22\ \mathrm{m^2}$, le calcul donne

$$P_{\mathrm{Sol}}=26\,400\ \mathrm{W}$$

On convertit cette puissance en kilowatts.

$$\boxed{P_{\mathrm{Sol}}=26{,}4\ \mathrm{kW}}$$

### Q1.5

> [!INDICATION]
> Identifier la puissance utile fournie par les panneaux et la puissance qu’ils reçoivent. Convertir le rendement en nombre décimal avant le calcul.

#### Solution

Le rendement d’un panneau est le quotient de la puissance électrique qu’il fournit par la puissance solaire qu’il reçoit. Cette relation s’applique à l’ensemble des panneaux de même rendement.

$$\boxed{\eta=\frac{P_{\mathrm{PV}}}{P_{\mathrm{Sol}}}}$$

$$P_{\mathrm{PV}}=\eta P_{\mathrm{Sol}}$$

On utilise $\eta=0{,}24$ et la puissance solaire calculée en Q1.4.

$$P_{\mathrm{PV}}=0{,}24\times26{,}4\ \mathrm{kW}$$

Le produit vaut $6{,}336\ \mathrm{kW}$. On en conserve la valeur avant arrondi pour le calcul de l’énergie en Q1.6.

$$\boxed{P_{\mathrm{PV}}\approx 6{,}3\ \mathrm{kW}}$$

### Q1.6

> [!INDICATION]
> Convertir les 45 minutes en fraction d’heure, puis relier l’énergie à la puissance moyenne et à la durée de cette phase.

#### Solution

On exprime d’abord la durée de la phase d’ascension et de maintien en heures.

$$\Delta t=\left(2+\frac{45}{60}\right)\ \mathrm{h}$$

Pour cette durée de $2{,}75\ \mathrm{h}$, l’énergie fournie s’obtient à partir de la puissance moyenne des panneaux.

$$E_{\mathrm{PV}}=P_{\mathrm{PV}}\Delta t$$

En gardant $6{,}336\ \mathrm{kW}$ pour le calcul, le produit donne $17{,}424\ \mathrm{kWh}$.

$$\boxed{E_{\mathrm{PV}}\approx 17\ \mathrm{kWh}}$$

> [!METHODE]
> Pour obtenir des kilowattheures, multiplier des kilowatts par des heures. En watts et en secondes, le produit donne des joules.

### Q1.7

> [!INDICATION]
> Faire l’inventaire des apports électriques au moteur. Utiliser l’énergie totale demandée et l’apport solaire retenu dans l’énoncé.

#### Solution

L’énergie fournie au moteur est la somme des apports électriques des panneaux et des batteries. Pour les $77\ \mathrm{kWh}$ nécessaires, le bilan donne

$$E_{\mathrm{batterie}}=E_{\mathrm{moteur}}-E_{\mathrm{PV}}$$

$$E_{\mathrm{batterie}}\approx(77-17)\ \mathrm{kWh}$$

$$\boxed{E_{\mathrm{batterie}}\approx 60\ \mathrm{kWh}}$$

> [!PIEGE]
> Le rendement du moteur relierait l’énergie électrique reçue à l’énergie mécanique transmise à l’hélice. Ici, le bilan porte sur l’énergie électrique à l’entrée du moteur.

**2. L’avion en vitesse de croisière dans la stratosphère**

**Rappel de cours.** La deuxième loi de Newton relie une somme de forces à une accélération. Après avoir écrit cette loi sous forme vectorielle, on projette sur les axes adaptés au problème.

### Q2.1

> [!INDICATION]
> Décrire séparément la forme de la trajectoire et l’évolution de la norme de la vitesse.

#### Solution

Dans le référentiel terrestre, l’avion se déplace en ligne droite avec une vitesse de norme constante. Son mouvement est donc **rectiligne uniforme**.

La direction et la norme du vecteur vitesse étant constantes, l’accélération de l’avion est nulle.

### Q2.2

> [!INDICATION]
> Indiquer le type de référentiel, puis nommer la grandeur du mouvement reliée à la résultante des forces.

#### Solution

Dans un référentiel galiléen, la somme vectorielle des forces extérieures appliquées à un système de masse constante vaut le produit de sa masse par l’accélération de son centre de masse.

$$\boxed{\sum\vec{F}_{\mathrm{ext}}=m\vec{a}_G}$$

### Q2.3

> [!INDICATION]
> Déduire l’accélération du mouvement donné en Q2.1 et dresser le bilan des forces.

> [!INDICATION]
> Projeter sur un axe dans le sens du vol et un axe vertical vers le haut. Dans quelle projection apparaît la surface cherchée ?

#### Solution

Dans le référentiel terrestre supposé galiléen, l’accélération est nulle. La deuxième loi de Newton appliquée à l’avion donne

$$\vec{R}_Z+\vec{P}+\vec{T}+\vec{R}_X=\vec{0}$$

Sur l’axe vertical orienté vers le haut, la portance intervient avec un signe positif et le poids avec un signe négatif. La projection s’écrit

$$R_Z-P=0$$

$$\boxed{R_Z=P}$$

Sur l’axe horizontal orienté dans le sens du vol, la traction intervient avec un signe positif et la traînée avec un signe négatif.

$$T-R_X=0$$

$$\boxed{T=R_X}$$

Comme le poids vaut $mg$, la relation verticale donne

$$\frac{1}{2}\rho C_Z v^2 S=mg$$

$$S=\frac{2mg}{\rho C_Z v^2}$$

L’application numérique avec la vitesse en $\mathrm{m\,s^{-1}}$ donne

$$S\approx\frac{2\times450\times9{,}7}{7{,}0\times10^{-2}\times1{,}1\times69{,}4^2}\ \mathrm{m^2}$$

$$\boxed{S\approx 23{,}5\ \mathrm{m^2}}$$

Cette surface vaut environ $24\ \mathrm{m^2}$ à deux chiffres significatifs.

> [!PIEGE]
> L’expression de la portance utilise $v$ en $\mathrm{m\,s^{-1}}$. La vitesse figure au carré. La conversion doit donc intervenir avant l’application de la formule.

### Q2.4

> [!INDICATION]
> Reprendre la surface totale des ailes calculée en Q2.3 et la comparer à celle des panneaux, exprimée dans la même unité.

#### Solution

Avec les valeurs du modèle, la surface totale des ailes est supérieure aux $22\ \mathrm{m^2}$ de panneaux.

$$23{,}5\ \mathrm{m^2}>22\ \mathrm{m^2}$$

**Les ailes offrent donc une surface totale suffisante pour accueillir les panneaux.**

L’écart est d’environ $1{,}5\ \mathrm{m^2}$ avant l’arrondi à deux chiffres significatifs. Le calcul répond au critère de surface totale posé dans l’exercice.

## Exercice 3 — Mathématiques

Les Q1 et Q2 exploitent la même fonction. Les Q3 à Q6 sont indépendantes et font intervenir, respectivement, le cercle trigonométrique, les primitives, le logarithme et le produit scalaire.

**Rappel de cours.** La dérivée permet de comparer les images de deux points d’un intervalle en passant par les variations. Pour évaluer une intégrale d’une fonction continue, on calcule la différence des valeurs d’une primitive aux bornes.

### Q1

> [!INDICATION]
> Évaluer les deux facteurs de $g$ en zéro. Quelle est la valeur de l’exponentielle à cet endroit ?

#### Solution

En remplaçant $x$ par 0 et en utilisant $\mathrm{e}^0=1$, on obtient

$$g(0)=(2\times 0-1)\mathrm{e}^0$$

$$\boxed{g(0)=-1}$$

### Q2

> [!INDICATION]
> Pour la question 2.a, repérer les deux facteurs et dériver chacun d’eux avant d’appliquer la formule du produit.

> [!INDICATION]
> Pour la question 2.b, étudier le signe de la dérivée à droite de $3/2$. Comparer ensuite les images de $x$ et de la borne $3/2$.

#### Solution

**2.a.** On applique les deux règles de dérivation suivantes.

$$(uv)'=u'v+uv'$$

$$(\mathrm{e}^u)'=u'\mathrm{e}^u$$

La dérivée de $2x-1$ est $2$. Dans le facteur exponentiel, l’exposant $-x$ a pour dérivée $-1$, ce qui donne $-\mathrm{e}^{-x}$ pour la dérivée du second facteur. Pour tout $x$ de $[0\,;+\infty[$, on obtient

$$g'(x)=2\mathrm{e}^{-x}-(2x-1)\mathrm{e}^{-x}$$

$$\boxed{g'(x)=(-2x+3)\mathrm{e}^{-x}}$$

**2.b.** L’exponentielle $\mathrm{e}^{-x}$ est strictement positive. Comme $-2x+3$ est strictement négatif pour $x>3/2$, la fonction $g$ est strictement décroissante sur $[3/2\,;+\infty[$. De plus,

$$g\left(\frac{3}{2}\right)=2\mathrm{e}^{-3/2}$$

Ainsi, pour tout $x>3/2$,

$$\boxed{g(x)<2\mathrm{e}^{-3/2}}$$

> [!METHODE]
> Pour obtenir une inégalité stricte par les variations, établir la stricte monotonie sur l’intervalle qui relie les deux abscisses.

### Q3

> [!INDICATION]
> Comparer $9\pi/5$ à un tour complet. Quelle propriété du cosinus permet de traiter des angles opposés ?

#### Solution

L’angle $9\pi/5$ s’écrit $2\pi-\pi/5$. Par périodicité de période $2\pi$ puis par parité du cosinus,

$$\cos\left(\frac{9\pi}{5}\right)=\cos\left(-\frac{\pi}{5}\right)$$

$$\cos\left(-\frac{\pi}{5}\right)=\cos\left(\frac{\pi}{5}\right)$$

On utilise alors la valeur donnée.

$$\boxed{\cos\left(\frac{\pi}{5}\right)=\frac{\sqrt{5}+1}{4}}$$

Sur le cercle trigonométrique, les points associés à des angles opposés sont symétriques par rapport à l’axe horizontal. Leurs abscisses coïncident, ce qui explique la parité utilisée.

### Q4

> [!INDICATION]
> Chercher une fonction dont la dérivée est $2x-1$, puis l’évaluer aux deux bornes dans le bon ordre.

#### Solution

La fonction $x\mapsto x^2-x$ est une primitive de $x\mapsto 2x-1$ sur $[0\,;2]$. On en déduit

$$I=\left[x^2-x\right]_0^2$$

$$I=(2^2-2)-(0^2-0)$$

$$\boxed{I=2}$$

> [!PIEGE]
> L’intégrale est algébrique. La portion où $2x-1$ est négatif contribue avec son signe. Le calcul par primitive tient compte de cette contribution.

### Q5

> [!INDICATION]
> Écrire les deux arguments du logarithme comme des puissances de $\mathrm{e}$, puis utiliser la relation entre exponentielle et logarithme népérien.

#### Solution

On a $1/\mathrm{e}^2=\mathrm{e}^{-2}$. Comme le logarithme népérien est la fonction réciproque de l’exponentielle,

$$\ln(\mathrm{e}^3)=3$$

$$\ln(\mathrm{e}^{-2})=-2$$

$$A=5\times 3-4\times(-2)$$

$$\boxed{A=23}$$

Le signe de $\ln(1/\mathrm{e}^2)$ se lit aussi sur son argument, compris entre 0 et 1. Le facteur $-4$ rend donc la seconde contribution à $A$ positive.

### Q6

> [!INDICATION]
> Sur la figure, repérer le point de la droite $(EB)$ qui est à la verticale de $D$. Utiliser les angles droits du carré et du triangle.

> [!INDICATION]
> Décomposer $\overrightarrow{ED}$ par la relation de Chasles en passant par $C$ et examiner l’effet de chaque terme dans le produit scalaire.

#### Solution

La figure de la page 8 place $C$ entre $B$ et $E$. Le carré donne $BC=CD$ et le triangle rectangle isocèle donne $CE=CD$. Ainsi $CE=3\ \mathrm{cm}$ et $EB=6\ \mathrm{cm}$.

La droite $(EB)$ est perpendiculaire à $(CD)$ et passe par $C$. Ainsi, $C$ est le projeté orthogonal de $D$ sur $(EB)$. La relation de Chasles donne

$$\overrightarrow{ED}=\overrightarrow{EC}+\overrightarrow{CD}$$

Le terme $\overrightarrow{EB}\cdot\overrightarrow{CD}$ est nul par orthogonalité. Les vecteurs $\overrightarrow{EB}$ et $\overrightarrow{EC}$ ont le même sens, d’où

$$\overrightarrow{EB}\cdot\overrightarrow{ED}=\overrightarrow{EB}\cdot\overrightarrow{EC}$$

$$\overrightarrow{EB}\cdot\overrightarrow{EC}=EB\times EC$$

$$\boxed{\overrightarrow{EB}\cdot\overrightarrow{ED}=18\ \mathrm{cm^2}}$$

## Exercice 4 – A — À propos de l’acide D-gluconique

Les Q1 à Q4 portent sur la disposition spatiale des groupes liés à un carbone. Les Q5 à Q12 suivent le trajet des électrons dans la biopile, puis s’appuient sur le pH pour identifier le produit de l’oxydation.

**Rappel de cours.** Une liaison en coin plein s’avance vers l’observateur. Un coin hachuré indique une liaison vers l’arrière et un trait simple représente une liaison dans le plan de la feuille. Dans une pile qui débite, l’oxydation libère des électrons et la réduction les consomme.

### Q1

> [!INDICATION]
> Imaginer la molécule et son reflet. Peut-on les faire coïncider en déplaçant la molécule dans l’espace et en conservant toutes ses liaisons ?

#### Solution

Une molécule est **chirale** si elle est **non superposable à son image dans un miroir**.

Une molécule chirale et son reflet constituent un couple d’énantiomères.

### Q2

> [!INDICATION]
> Pour chaque carbone, compter les groupes liés et comparer les deux chemins possibles le long de la chaîne carbonée.

#### Solution

Sur le DR 2, on place un astérisque sur **les carbones 2, 3, 4 et 5**. Chacun est lié à quatre groupes distincts, un hydrogène, un groupe hydroxyle et deux chaînes carbonées différentes. Le carbone 1 est celui du groupe carboxyle, de géométrie plane. Le carbone 6 porte deux hydrogènes identiques.

### Q3

> [!INDICATION]
> Classer les groupes par numéro atomique de l’atome directement lié au carbone 5. En cas d’égalité, comparer les listes d’atomes au rang suivant.

> [!INDICATION]
> Identifier la liaison qui pointe vers l’arrière et vérifier si elle porte le dernier groupe du classement. Lire alors le sens du parcours des trois premiers.

#### Solution

Les atomes directement liés au carbone 5 sont l’oxygène de $\mathrm{OH}$, les carbones 4 et 6 et l’hydrogène. L’oxygène a le plus grand numéro atomique et l’hydrogène le plus petit. Pour départager les deux carbones, on compare les atomes qui leur sont liés en écartant le carbone 5. Les listes ordonnées sont $(\mathrm{O},\mathrm{C},\mathrm{H})$ du côté du carbone 4 et $(\mathrm{O},\mathrm{H},\mathrm{H})$ du côté du carbone 6. La première différence favorise le côté du carbone 4.

L’ordre de priorité est donc $\mathrm{OH}$ en 1, la chaîne vers le carbone 4 en 2, la chaîne vers le carbone 6 en 3 et $\mathrm{H}$ en 4. La liaison à $\mathrm{H}$ est hachurée sur la figure de la page 9. Avec le groupe 4 vers l’arrière, le parcours 1 → 2 → 3 est horaire. **Le carbone 5 est de configuration $R$.**

> [!METHODE]
> Si le groupe 4 est orienté vers l’observateur, on inverse le sens lu sur le dessin pour attribuer la configuration.

### Q4

> [!INDICATION]
> Sur le dessin simplifié, conserver les deux liaisons dans le plan et chercher quelle permutation inverse une seule fois la disposition des deux autres groupes.

#### Solution

La représentation de Cram simplifiée du carbone 5 dans l’énantiomère s’obtient en échangeant $\mathrm{H}$ et $\mathrm{OH}$ sur le dessin de la page 9. On trace les quatre liaisons à partir du carbone 5 selon la disposition suivante.

| Position autour du carbone 5 | Groupe | Liaison de Cram |
| --- | --- | --- |
| En haut à gauche | $\mathrm{OH}$ | Coin hachuré, vers l’arrière |
| En haut à droite | $\mathrm{H}$ | Coin plein, vers l’avant |
| En bas à gauche | $R_1$ | Trait simple, dans le plan |
| En bas à droite | $R_2$ | Trait simple, dans le plan |

**Le carbone 5 de l’énantiomère est de configuration $S$.**

Pour représenter la molécule entière de l’énantiomère, il faudrait aussi inverser les trois autres centres.

### Q5

> [!INDICATION]
> Dans l’article reproduit, repérer un avantage lié aux matériaux et un avantage lié aux ressources disponibles dans l’organisme.

#### Solution

D’après l’article de l’énoncé, la biopile a **des composants biodégradables** et peut **s’alimenter avec le glucose et le dioxygène déjà présents dans l’organisme**, ce qui présente un intérêt pour les dispositifs implantés.

### Q6

> [!INDICATION]
> Suivre les flèches associées aux électrons sur le circuit extérieur. Quelle électrode les fournit au fil et laquelle les reçoit ?

#### Solution

Le schéma montre que les électrons quittent l’électrode 1 et arrivent à l’électrode 2 dans le circuit extérieur. **L’électrode 1 est l’anode, borne négative, et l’électrode 2 est la cathode, borne positive.**

> [!PIEGE]
> Dans le fil, le courant conventionnel circule dans le sens opposé au déplacement des électrons. La flèche du schéma suit ici les électrons.

### Q7

> [!INDICATION]
> Repérer le réactif consommé près de l’électrode 1. Relier la perte d’électrons au type de transformation.

#### Solution

Le **D-glucose**, de formule $\mathrm{C_6H_{12}O_6}$, est le réactif oxydé à l’électrode 1. Il cède des électrons.

### Q8

> [!INDICATION]
> Placer le pH de la zone par rapport au $\mathrm{p}K_A$ du couple, puis utiliser la règle de prédominance.

#### Solution

Dans la zone de l’abdomen étudiée, le pH est proche de 7 et dépasse le $\mathrm{p}K_A$ du couple, égal à $3{,}9$. La forme basique prédomine. C’est **l’ion gluconate** $\mathrm{C_6H_{11}O_7^-}$.

À la frontière de prédominance, les concentrations des deux formes sont égales. Quand le pH augmente au-dessus de cette frontière, la forme déprotonée devient majoritaire.

### Q9

> [!INDICATION]
> Les deux propositions diffèrent par la forme produite. Utiliser la prédominance établie en Q8 pour choisir la demi-équation.

#### Solution

L’oxydation du D-glucose forme principalement l’ion gluconate au pH considéré. On retient la **première proposition**.

$$\boxed{\mathrm{C_6H_{12}O_6}+\mathrm{H_2O}\longrightarrow\mathrm{C_6H_{11}O_7^-}+3\mathrm{H^+}+2\mathrm{e^-}}$$

Les charges du membre de droite s’équilibrent. L’ion gluconate porte une charge élémentaire négative, les trois protons apportent trois charges positives et les deux électrons apportent deux charges négatives.

### Q10

> [!INDICATION]
> Identifier, sur le côté 2 du schéma, le réactif à gauche de la demi-équation et le produit à droite. Équilibrer les atomes, puis la charge.

#### Solution

À l’électrode 2, le dioxygène capte les électrons issus du circuit extérieur. Il subit une **réduction**. Pour former de l’eau, les deux atomes d’oxygène de $\mathrm{O_2}$ nécessitent deux molécules d’eau du côté des produits. On place alors quatre protons parmi les réactifs pour conserver les atomes d’hydrogène. Quatre électrons compensent leur charge.

$$\boxed{\mathrm{O_2}+4\mathrm{H^+}+4\mathrm{e^-}\longrightarrow 2\mathrm{H_2O}}$$

### Q11

> [!INDICATION]
> Choisir des coefficients pour que l’oxydation produise exactement autant d’électrons que la réduction en consomme. Additionner ensuite membre à membre.

#### Solution

On double la demi-équation d’oxydation de Q9 puis on l’ajoute à celle de réduction de Q10. Quatre électrons, deux molécules d’eau et quatre ions $\mathrm{H^+}$ se simplifient.

$$\boxed{2\mathrm{C_6H_{12}O_6}+\mathrm{O_2}\longrightarrow 2\mathrm{C_6H_{11}O_7^-}+2\mathrm{H^+}}$$

Le bilan conserve les charges. Les deux ions gluconate et les deux protons présents parmi les produits ont ensemble une charge nulle, comme les réactifs.

### Q12

> [!INDICATION]
> Additionner les durées de fonctionnement effectif et convertir les microampères en ampères. Calculer ensuite la charge totale en coulombs.

> [!INDICATION]
> Utiliser la constante de Faraday pour passer de la charge aux moles d’électrons, puis compter les électrons fournis par mole de glucose.

#### Solution

On multiplie le nombre de jours par la durée quotidienne en secondes.

$$\Delta t=11\times10\times60\ \mathrm{s}$$

On utilise la valeur positive de la charge transférée.

$$Q=I\Delta t$$

Pour $\Delta t=6600\ \mathrm{s}$ et $I=5{,}0\times10^{-6}\ \mathrm{A}$, on trouve

$$Q=3{,}3\times10^{-2}\ \mathrm{C}$$

La constante de Faraday $F$ est la valeur de la charge transportée par une mole d’électrons. La quantité de matière cherchée est donc

$$n(\mathrm{e^-})=\frac{I\Delta t}{F}$$

Avec $I=5{,}0\times 10^{-6}\ \mathrm{A}$ et $F=96500\ \mathrm{C\,mol^{-1}}$, on obtient

$$\boxed{n(\mathrm{e^-})\approx 3{,}4\times10^{-7}\ \mathrm{mol}}$$

Les coefficients de Q9 indiquent qu’une mole de glucose fournit deux moles d’électrons. La quantité de glucose consommé est donc la moitié de celle des électrons.

$$n_{\mathrm{glucose}}=\frac{n(\mathrm{e^-})}{2}$$

Il reste à multiplier cette quantité par la masse molaire $M$ du glucose.

$$m_{\mathrm{glucose}}=\frac{n(\mathrm{e^-})M}{2}$$

Pour $M=180\ \mathrm{g\,mol^{-1}}$, on obtient environ $3{,}1\times10^{-5}\ \mathrm{g}$.

$$\boxed{m_{\mathrm{glucose}}\approx31\ \mathrm{\mu g}}$$

> [!PIEGE]
> Pendant les périodes d’arrêt, le courant délivré est nul. Seules les périodes de fonctionnement contribuent à la charge transférée.

## Exercice 4 – B — Contrôle du pH sanguin

La première moitié de l’exercice étudie le couple du tampon sanguin. À partir de la Q4, le diagramme de Davenport fournit le pH et la concentration de la forme basique. La relation (1) permet d’en déduire la concentration de la forme acide ou le sens d’une variation du pH.

**Rappel de cours.** Dans cette relation, $\log$ est le logarithme décimal. Le passage à la puissance de 10 permet de retrouver une valeur de concentration à partir du rapport des deux formes du couple.

### Q1

> [!INDICATION]
> Faire céder un proton par la forme acide et le faire capter par l’eau. Nommer les deux espèces obtenues.

#### Solution

La forme acide $\mathrm{H_2O,CO_2(aq)}$ cède un proton à l’eau, ce qui donne l’ion hydrogénocarbonate et l’ion oxonium.

$$\boxed{\mathrm{H_2O,CO_2(aq)}+\mathrm{H_2O(l)}\rightleftharpoons\mathrm{HCO_3^-(aq)}+\mathrm{H_3O^+(aq)}}$$

### Q2

> [!INDICATION]
> Dans la relation (1), se demander pour quel pH les deux concentrations sont égales. Puis étudier le quotient de la forme basique sur la forme acide de chaque côté de cette frontière.

#### Solution

Quand le quotient de la concentration en base par la concentration en acide vaut 1, son logarithme est nul. La relation (1) donne alors un pH égal au $\mathrm{p}K_A$ du couple. Au-dessus de cette valeur, le logarithme est positif, donc le quotient dépasse 1. Au-dessous, le quotient est inférieur à 1.

La frontière du diagramme se trouve donc à $6{,}1$ pour la température de $37\,^\circ\mathrm{C}$.

| $\mathrm{pH}<6{,}1$ | $\mathrm{pH}=6{,}1$ | $\mathrm{pH}>6{,}1$ |
| --- | --- | --- |
| $\mathrm{H_2O,CO_2(aq)}$ prédomine | Concentrations égales | $\mathrm{HCO_3^-(aq)}$ prédomine |

Le pH sanguin normal se situe entre $7{,}36$ et $7{,}44$. **L’ion hydrogénocarbonate prédomine** dans cet intervalle.

### Q3

> [!INDICATION]
> Envisager un ajout modéré d’acide, un ajout modéré de base et une dilution. Dans le cas de l’effort, identifier la forme qui peut capter des protons.

#### Solution

Le pH d’une solution tampon varie peu lors d’un ajout modéré d’acide ou de base et lors d’une dilution modérée. Dans le sang, par exemple lors d’un effort intense, les ions hydrogénocarbonate captent une partie des protons apportés. **Le tampon limite ainsi la baisse du pH sanguin.**

La forme acide du couple joue le rôle complémentaire lors d’un ajout modéré de base. Les deux espèces présentes expliquent la résistance du tampon aux perturbations dans les deux sens.

### Q4

> [!INDICATION]
> Projeter le centre de la croix $N$ verticalement sur l’axe du pH puis horizontalement sur l’axe des concentrations.

#### Solution

En projetant le point $N$ du diagramme de Davenport de la page 12 sur les axes, on lit approximativement les valeurs suivantes.

$$\boxed{\mathrm{pH}_N\approx7{,}40}$$

$$\boxed{[\mathrm{HCO_3^-}]_N\approx24\ \mathrm{mmol\,L^{-1}}}$$

Les grandes graduations du diagramme sont espacées de $0{,}05$ sur l’axe des pH et de $5\ \mathrm{mmol\,L^{-1}}$ sur l’axe des concentrations en ions hydrogénocarbonate. Les lectures des points se font à la précision de cette grille.

### Q5

> [!INDICATION]
> Isoler le terme logarithmique de la relation (1). Passer à la puissance de 10 et isoler la concentration qui figure au dénominateur.

#### Solution

On note $C_{A,N}$ la concentration en forme acide $\mathrm{H_2O,CO_2(aq)}$ au point $N$. La différence entre le pH et le $\mathrm{p}K_A$ est le logarithme du rapport des concentrations. En passant à la puissance de 10, on obtient

$$10^{\mathrm{pH}_N-\mathrm{p}K_A}=\frac{[\mathrm{HCO_3^-}]_N}{C_{A,N}}$$

On isole la concentration qui se trouve au dénominateur.

$$C_{A,N}=\frac{[\mathrm{HCO_3^-}]_N}{10^{\mathrm{pH}_N-\mathrm{p}K_A}}$$

$$C_{A,N}\approx\frac{24}{10^{7{,}40-6{,}1}}\ \mathrm{mmol\,L^{-1}}$$

$$\boxed{C_{A,N}\approx1{,}2\ \mathrm{mmol\,L^{-1}}}$$

> [!METHODE]
> Le rapport des concentrations est sans unité si elles sont exprimées dans la même unité. En partant de la lecture en $\mathrm{mmol\,L^{-1}}$, on obtient la concentration cherchée dans cette même unité.

### Q6

> [!INDICATION]
> Lire l’abscisse du point $A$. Comparer cette valeur aux deux bornes de l’intervalle normal et préciser dans quel sens le pH devrait varier.

#### Solution

Le point $A$ du diagramme a pour abscisse un pH voisin de $7{,}31$, inférieur à la limite normale de $7{,}36$. **Le diagnostic attendu est une acidose.** Une correction du pH est nécessaire pour revenir dans l’intervalle normal.

### Q7

> [!INDICATION]
> Quel gaz la ventilation aide-t-elle à éliminer ? Repérer la forme chimique liée à ce gaz dans le rapport de la relation (1).

> [!INDICATION]
> À numérateur supposé inchangé, étudier l’effet d’une diminution du dénominateur sur le rapport, puis sur son logarithme.

#### Solution

L’hyperventilation favorise l’élimination du dioxyde de carbone et diminue la concentration de la forme acide dissoute $\mathrm{H_2O,CO_2(aq)}$. À concentration d’ions hydrogénocarbonate supposée inchangée, le quotient de la relation (1) augmente et le pH monte. **Elle peut donc être recommandée : dans le modèle du sujet, elle rapproche le pH de l’intervalle normal.**

Retrouver exactement le point $N$ demanderait aussi de ramener la concentration d’ions hydrogénocarbonate à sa valeur normale.

## Bilan

- **Cinétique.** Pour une loi exponentielle, la représentation du logarithme de la concentration en fonction du temps permet d’identifier la constante de vitesse. Pour un problème de seuil, résoudre l’équation au seuil puis utiliser les variations pour décrire l’intervalle de validité.
- **Énergie et mouvement.** Définir la frontière du système avant d’appliquer un rendement. Pour l’équilibre en croisière, partir de la somme vectorielle des forces, puis établir une équation scalaire par axe.
- **Calcul.** Pour une majoration, relier le signe de la dérivée à la comparaison avec une valeur au bord de l’intervalle. Pour une intégrale, contrôler la primitive par dérivation. Pour un produit scalaire, exploiter un projeté orthogonal et vérifier le sens des vecteurs.
- **Chimie.** Revoir la lecture des liaisons de Cram et les règles de priorité, puis l’équilibrage des demi-équations et le lien entre charge électrique et quantité de matière. Dans un diagramme de prédominance, comparer le pH au $\mathrm{p}K_A$ avant de choisir l’espèce à placer dans une équation.
