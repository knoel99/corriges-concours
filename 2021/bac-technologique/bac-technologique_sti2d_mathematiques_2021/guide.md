# Bac technologique STI2D — Mathématiques 2021 · Corrigé guidé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | GPT-6.2 Sol | max · standard | non renseignée | — |
| Révision | GPT-6.3 Astra | ultra · standard | 15/12/2026 | [voir le diff](https://github.com/knoel99/corriges-concours/commit/2ef7c56e6b3a7623585a7ef9bb57fa7120277560#diff-d5215f5e76292ca29c487025ba30bc3c4d0404172a06ac34cc45b662abf9ed65) |

## Présentation du sujet

L’épreuve de spécialité Physique-Chimie et Mathématiques du 7 juin 2021 dure trois heures. La physique-chimie compte pour 14 points et les mathématiques pour 6 points. Une calculatrice autorisée par l’énoncé peut servir aux applications numériques. Le document réponse de la page 16 concerne le panneau photovoltaïque de l’exercice 2.

- **Exercice 1.** Modéliser la montée en température par une équation différentielle, puis exploiter le temps de chauffe dans un bilan d’énergie.
- **Exercice 2.** Suivre l’énergie de la batterie au moteur du volet, puis du panneau photovoltaïque aux batteries. Les conversions entre minutes, secondes et heures interviennent à plusieurs étapes.
- **Exercice 3.** Choisir quatre questions indépendantes sur les six proposées. La tangente et l’équation exponentielle sont des points d’entrée courts si les formules du logarithme sont maîtrisées.
- **Exercice 4.** Choisir l’électrolyse au sel ou le casque audio. Le premier sujet mobilise l’oxydoréduction, les concentrations et le pH. Le second demande plusieurs lectures graphiques et des calculs en décibels.

Les six questions de l’exercice 3 et les deux variantes de l’exercice 4 sont résolues ici. Pour un entraînement en trois heures, on peut prévoir 30 min pour chacun des exercices 1 et 3, 50 min pour chacun des exercices 2 et 4, et garder 20 min pour choisir les questions et relire les résultats.

## Exercice 1 — Four de recuit de détente

L’écart à la température d’équilibre suit une décroissance exponentielle. Le temps obtenu avec ce modèle intervient ensuite dans le calcul d’une puissance moyenne.

### Q1

> [!INDICATION]
> Chercher à quelle température la dérivée s’annule.

> [!INDICATION]
> Écrire l’équation vérifiée par l’écart à cette température et repérer l’échelle de temps dans son exponentielle.

#### Solution

Une température constante correspond à une dérivée nulle. L’équation impose alors la température d’équilibre $\theta_{\mathrm{eq}}=600\,^\circ\mathrm C$. On pose $z(t)=\theta(t)-600$. L’équation devient

$$
z'(t)=-\frac{z(t)}{800}
$$

**Rappel de cours.** Une fonction qui vérifie $z'=az$ est de la forme $t\mapsto z(0)\mathrm e^{at}$. Ici,

$$
z(t)=z(0)\mathrm e^{-t/800}
$$

L’exposant est de la forme $-t/\tau$, où $\tau$ est la durée caractéristique. Après une durée $\tau$, l’écart initial est multiplié par $\mathrm e^{-1}$. À long terme, le facteur exponentiel tend vers zéro, donc la température tend vers l’équilibre.

$$
\boxed{\tau=800\,\mathrm s}
$$

$$
\boxed{\lim_{t\to+\infty}\theta(t)=600\,^\circ\mathrm C}
$$

### Q2

> [!INDICATION]
> Repartir de l’expression de l’écart, puis utiliser la donnée à l’allumage pour fixer la constante.

> [!INDICATION]
> Convertir les dix minutes dans l’unité de temps du modèle avant d’évaluer la température.

#### Solution

**a.** Les solutions de l’équation différentielle s’écrivent

$$
\theta(t)=600+C\mathrm e^{-t/800}
$$

La température initiale est de 25 °C. Comme $\mathrm e^0=1$, on doit avoir $600+C=25$. Il vient $C=-575$. La conversion $1/800=0{,}00125$ donne, pour tout $t\ge 0$,

$$
\boxed{\theta(t)=600-575\mathrm e^{-0{,}00125t}}
$$

**b.** Dix minutes durent $600\,\mathrm s$. On substitue donc 600 à $t$.

$$
\theta(600)=600-575\mathrm e^{-0{,}00125\times600}
$$

$$
\boxed{\theta(600)\approx 328\,^\circ\mathrm C}
$$

### Q3

> [!INDICATION]
> Fixer la température au seuil demandé et isoler le facteur exponentiel avant de prendre le logarithme.

> [!INDICATION]
> Pour décider si le four peut dépasser l’équilibre, étudier le signe de l’écart à cette température pour une durée finie.

#### Solution

**a.** Comme l’exponentielle $\mathrm e^{-t/800}$ décroît strictement, $\theta$ croît strictement. L’égalité $\theta(t)=550$ s’écrit

$$
575\mathrm e^{-t/800}=50
$$

Le facteur exponentiel est donc égal à $50/575$. On utilise l’identité $\ln(\mathrm e^u)=u$.

$$
-\frac{t}{800}=\ln\!\left(\frac{50}{575}\right)
$$

$$
t=800\ln\!\left(\frac{575}{50}\right)
$$

On trouve environ $1\,954\,\mathrm s$. La division par 60 donne environ 32,56 min. **Il faut attendre 33 min à la minute près pour atteindre 550 °C.**

**b.** L’écart de la température d’équilibre à celle du four est

$$
600-\theta(t)=575\mathrm e^{-t/800}
$$

L’exponentielle est strictement positive à tout instant fini. **La température reste en dessous de 600 °C et s’en approche au cours du temps.**

### Q4

> [!INDICATION]
> Calculer d’abord l’élévation de température. Relier l’énergie à la masse et à la capacité thermique massique.

> [!INDICATION]
> Pour calculer une puissance moyenne, utiliser l’énergie absorbée par la charge et la durée trouvée en Q3.a.

#### Solution

La capacité thermique massique donne l’énergie nécessaire pour élever d’un kelvin la température d’un kilogramme de matériau. Un écart de 525 °C correspond à un écart de 525 K.

$$
E_{\mathrm{charge}}=mc_m\Delta T
$$

$$
E_{\mathrm{charge}}=2{,}50\times460\times(550-25)\,\mathrm J
$$

$$
\boxed{E_{\mathrm{charge}}\approx6{,}0\times10^5\,\mathrm J}
$$

La puissance moyenne absorbée par l’acier pendant le chauffage est l’énergie reçue par la charge divisée par le temps de chauffe $t_{550}$ exprimé en secondes.

$$
P_{\mathrm{moy}}=\frac{E_{\mathrm{charge}}}{t_{550}}
$$

$$
P_{\mathrm{moy}}\approx\frac{603\,750}{1\,954}\,\mathrm W
$$

$$
\boxed{P_{\mathrm{moy}}\approx0{,}31\,\mathrm{kW}}
$$

Le quotient de 0,31 kW par les 2,0 kW du four vaut environ 0,15. **Environ 15 % de la puissance est consacrée en moyenne à l’élévation de température de l’acier.** Le chauffage des parois et de l’air du four ainsi que les pertes vers l’extérieur contribuent au reste du bilan.

## Exercice 2 — Mise en sécurité d’une piscine avec un volet roulant

On part de la rotation du moteur pour obtenir la durée d’une fermeture. Les durées servent ensuite à calculer des énergies consommées ou stockées.

### 1. Étude du moteur

### Q1.1

> [!INDICATION]
> Déterminer la longueur de volet déroulée en un tour, puis utiliser le nombre de tours par minute.

#### Solution

Au rayon moyen $R=0{,}25\,\mathrm m$, un tour déroule le périmètre $2\pi R$. On multiplie cette longueur par la vitesse de rotation $n$ exprimée en tours par minute.

$$
v=2\pi Rn
$$

$$
v=2\pi\times0{,}25\times3\,\mathrm{m\,min^{-1}}
$$

$$
\boxed{v\approx4{,}7\,\mathrm{m\,min^{-1}}}
$$

En divisant par 60, on obtient **environ $7{,}9\times10^{-2}\,\mathrm{m\,s^{-1}}$.**

### Q1.2

> [!INDICATION]
> Repérer la direction de déroulement. Diviser la distance parcourue par la vitesse moyenne du volet.

#### Solution

Comme l’axe du volet est placé dans la largeur, le bord mobile parcourt la longueur $\ell=7{,}0\,\mathrm m$ du bassin. Avec la vitesse en mètres par minute, la durée calculée est en minutes.

$$
\Delta t=\frac{\ell}{v}
$$

$$
\Delta t\approx1{,}49\,\mathrm{min}
$$

**La fermeture prend environ 1 min 30 s.** Deux trajets de ce type prennent environ 3 min, ce qui est cohérent avec la durée du cycle utilisée ensuite.

### Q1.3

> [!INDICATION]
> Identifier dans la fiche la puissance absorbée. Utiliser le rendement pour obtenir la puissance utile.

#### Solution

**Rappel de cours.** Le rendement est le quotient de la puissance utile par la puissance absorbée. Pour le moteur, la puissance mécanique est la puissance utile et la puissance électrique est la puissance absorbée.

$$
P_{\text{méc}}=\eta P_{\text{élec}}
$$

$$
P_{\text{méc}}=0{,}90\times120\,\mathrm W
$$

Le calcul donne **108 W, soit environ 110 W** compte tenu de la précision du rendement. La différence avec la puissance électrique est dissipée **principalement sous forme de chaleur**, par effet Joule dans les enroulements et par frottement mécanique.

### Q1.4

> [!INDICATION]
> Un tour correspond à un angle de $2\pi$ radians. Convertir la vitesse en radians par seconde avant d’utiliser la relation entre couple et puissance.

#### Solution

Pour une vitesse de rotation $n$ donnée en tours par minute, la vitesse angulaire s’exprime en radians par seconde par

$$
\omega=\frac{2\pi n}{60}
$$

$$
\omega\approx0{,}314\,\mathrm{rad\,s^{-1}}
$$

La relation $P_{\text{méc}}=C\omega$ permet d’isoler le couple $C$. En conservant la valeur de 108 W dans le quotient, on trouve

$$
C=\frac{P_{\text{méc}}}{\omega}
$$

$$
\boxed{C\approx3{,}4\times10^2\,\mathrm{N\,m}}
$$

### 2. Étude de la batterie

### Q2.1

> [!INDICATION]
> Associer les volts de la tension et les ampères-heures de la capacité pour obtenir des watts-heures.

#### Solution

À tension d’utilisation $U$, l’énergie électrique disponible pour une capacité $Q$ vaut

$$
E_{\mathrm{bat}}=UQ
$$

Le volt multiplié par l’ampère donne un watt, donc des ampères-heures multipliés par des volts donnent des watts-heures.

$$
E_{\mathrm{bat}}=12\times8{,}0\,\mathrm{W\,h}
$$

$$
\boxed{E_{\mathrm{bat}}=96\,\mathrm{W\,h}}
$$

### Q2.2

> [!INDICATION]
> Utiliser la puissance électrique et exprimer la durée du cycle en heures.

#### Solution

Une puissance de 120 W maintenue pendant une heure consommerait 120 Wh. Un cycle dure $3/60\,\mathrm h$, soit $0{,}050\,\mathrm h$. La consommation par cycle est

$$
E_{\mathrm{cycle}}=P_{\text{élec}}\Delta t
$$

$$
E_{\mathrm{cycle}}=120\times0{,}050\,\mathrm{W\,h}
$$

$$
\boxed{E_{\mathrm{cycle}}\approx6\,\mathrm{W\,h}}
$$

### Q2.3

> [!INDICATION]
> Prendre en compte l’énergie stockée par les deux batteries et la rapporter au coût d’un cycle.

#### Solution

En série, les deux batteries de 12 V donnent une tension totale de 24 V. Le même courant les traverse et la capacité du montage reste $8{,}0\,\mathrm{A\,h}$. L’énergie totale $E_{\mathrm{tot}}$ est donc la somme des énergies individuelles.

$$
E_{\mathrm{tot}}=2E_{\mathrm{bat}}
$$

$$
E_{\mathrm{tot}}=192\,\mathrm{W\,h}
$$

Le nombre de cycles est

$$
N=\frac{E_{\mathrm{tot}}}{E_{\mathrm{cycle}}}
$$

**Le modèle donne 32 cycles avant recharge** en supposant toute l’énergie stockée utilisable.

### 3. Étude du panneau photovoltaïque

### Q3.1

> [!INDICATION]
> Repérer dans la notice les grandeurs associées à la puissance crête. Lire les grandeurs portées sur chacun des deux axes.

#### Solution

La caractéristique $I=f(U)$ place la tension en abscisse et l’intensité en ordonnée. Reporter les deux valeurs données pour le fonctionnement à la puissance crête, puis placer leur intersection sur le coude de la courbe du document réponse. **Les coordonnées du point sont $U_{\max}=36{,}50\,\mathrm V$ et $I_{\max}=2{,}74\,\mathrm A$.**

On peut vérifier l’ordre de grandeur en calculant la puissance $UI$. Le produit de ces deux mesures vaut environ $100\,\mathrm W$, la puissance crête annoncée.

### Q3.2

> [!INDICATION]
> Repérer dans le document réponse une branche de charge ouverte, puis une branche fermée directement par l’ampèremètre.

#### Solution

**Rappel de cours.** Une tension se mesure entre deux points avec un voltmètre en dérivation. L’intensité se mesure en insérant un ampèremètre sur le trajet du courant.

- **Montage 1 pour la tension à vide.** La branche de charge est ouverte. Le courant débité est nul et le voltmètre branché aux bornes du panneau indique $U_{\mathrm{co}}$.
- **Montage 3 pour le courant de court-circuit.** Le trajet se referme par le fil et l’ampèremètre. La tension aux bornes est pratiquement nulle et l’appareil indique $I_{\mathrm{cc}}$.

Dans le montage 2, la résistance réglable sert de charge pour relever d’autres couples de valeurs de tension et d’intensité.

### Q3.3

> [!INDICATION]
> Prendre l’énergie des deux batteries réunies. Choisir une unité d’énergie qui donne directement une durée en heures lorsque l’on divise par la puissance.

#### Solution

La recharge complète rend aux deux batteries leurs $192\,\mathrm{W\,h}$. Dans le modèle où les 100 W délivrés en régime de puissance crête sont intégralement transmis aux batteries, la durée vérifie

$$
t_{\mathrm{recharge}}=\frac{E_{\mathrm{tot}}}{P_c}
$$

$$
t_{\mathrm{recharge}}=\frac{192}{100}\,\mathrm h
$$

On obtient 1,92 h. La fraction d’heure 0,92 vaut 55,2 min. **La durée de recharge est donc d’environ 1 h 55 min à puissance crête.**

## Exercice 3 — Mathématiques

Les questions sont indépendantes. Chacune mobilise une méthode courte à partir de l’énoncé. Pour un entraînement en conditions d’épreuve, relever au début de l’exercice les quatre numéros traités.

### Q1

> [!INDICATION]
> Écrire l’équation de la tangente avec l’ordonnée connue du point de contact et la dérivée en son abscisse.

#### Solution

**Rappel de cours.** La tangente au graphe de $f$ au point d’abscisse $a$ a pour équation

$$
y=f(a)+f'(a)(x-a)
$$

Ici, $a=\mathrm e$ et $f(\mathrm e)=1$. La dérivée du logarithme vaut $1/x$, donc la pente est $1/\mathrm e$.

$$
y=1+\frac{x-\mathrm e}{\mathrm e}
$$

$$
y=\frac{x}{\mathrm e}
$$

L’ordonnée de la droite en $x=0$ vaut 0. **La tangente passe bien par l’origine du repère.**

### Q2

> [!INDICATION]
> Dériver chaque terme, puis ramener l’expression au même dénominateur. Développer le produit demandé pour identifier le numérateur.

> [!INDICATION]
> Sur l’intervalle donné, déterminer quels facteurs de la dérivée gardent un signe constant. En déduire les variations de $f$.

#### Solution

**a.** Sur l’intervalle, $x$ est strictement positif et le logarithme se dérive. On obtient

$$
f'(x)=2x-1-\frac3x
$$

$$
f'(x)=\frac{2x^2-x-3}{x}
$$

Le développement de $(x+1)(2x-3)$ redonne $2x^2-x-3$. On a bien

$$
\boxed{f'(x)=\frac{(x+1)(2x-3)}{x}}
$$

**b.** Les facteurs $x+1$ et $x$ sont positifs. Le signe dépend donc de $2x-3$, négatif pour $x<3/2$ et positif pour $x>3/2$. La dérivée s’annule en $3/2$.

| Intervalle | De $0{,}5$ à $3/2$ | De $3/2$ à $10$ |
|---|---|---|
| Signe de $f'$ à l’intérieur | $-$ | $+$ |
| Variation de $f$ | décroissante | croissante |

La fonction atteint son minimum lorsqu’elle passe de la décroissance à la croissance, en $3/2$. On évalue alors $f$ en ce point.

$$
f\!\left(\frac32\right)=\frac94-\frac32-2-3\ln\!\left(\frac32\right)
$$

$$
\boxed{f\!\left(\frac32\right)=-\frac54-3\ln\!\left(\frac32\right)}
$$

### Q3

> [!INDICATION]
> Utiliser la fonction réciproque de l’exponentielle pour isoler l’exposant.

> [!INDICATION]
> Exprimer la puissance restante comme une fraction de la puissance initiale avant de résoudre l’équation de distance.

#### Solution

**a.** L’exponentielle prend des valeurs strictement positives et le second membre est positif. On peut donc prendre le logarithme des deux membres. Comme le logarithme est la fonction réciproque de l’exponentielle, la transformation est équivalente.

$$
-0{,}0434x=\ln(0{,}01)
$$

Comme $0{,}01$ est l’inverse de 100, son logarithme est l’opposé de $\ln(100)$. La division par le coefficient de $x$ donne l’unique solution.

$$
\boxed{x=\frac{\ln(100)}{0{,}0434}}
$$

**b.** Une perte de 99 % laisse 1 % du signal initial. En écrivant $P(x)=0{,}01P(0)$, on obtient

$$
6{,}75\,\mathrm e^{-0{,}0434x}=0{,}01\times6{,}75
$$

La division par 6,75 ramène à la question a. Le calcul donne environ $106{,}11\,\mathrm{km}$. **Le signal a parcouru 106 km à l’arrondi demandé.**

### Q4

> [!INDICATION]
> Passer de la forme exponentielle à la forme algébrique, puis chercher si une affixe est le produit de l’autre par un réel.

#### Solution

On utilise la relation $\mathrm e^{\mathrm i\varphi}=\cos(\varphi)+\mathrm i\sin(\varphi)$ avec $\varphi=-\pi/3$. Le cosinus vaut $1/2$ et le sinus vaut $-\sqrt3/2$. Il vient

$$
z_A=\frac32-\frac{3\sqrt3}{2}\,\mathrm i
$$

$$
z_A=\frac32(1-\mathrm i\sqrt3)
$$

L’affixe $z_B=-1+\mathrm i\sqrt3$ s’obtient en multipliant $z_A$ par un réel.

$$
z_B=-\frac23z_A
$$

Les vecteurs $\overrightarrow{OA}$ et $\overrightarrow{OB}$ sont donc colinéaires. **Les points O, A et B sont alignés.** Le coefficient négatif place A et B de part et d’autre de O.

### Q5

> [!INDICATION]
> Lire l’intégrale comme une aire. Identifier les deux trapèzes qui l’encadrent et leurs côtés parallèles.

> [!INDICATION]
> Pour obtenir la valeur exacte, chercher une primitive de chacun des trois termes.

#### Solution

**a.** La courbe est au-dessus du segment $[CD]$, dont les deux extrémités ont des ordonnées positives. La fonction est donc positive sur $[1\,;2]$ et l’intégrale est l’aire sous la courbe. Cette aire contient le trapèze $ABDC$ et est contenue dans le trapèze $ABFE$.

L’aire d’un trapèze est la demi-somme des longueurs des côtés parallèles multipliée par la distance entre eux. Ici, ces côtés sont verticaux et leur distance vaut $2-1$, soit 1.

$$
\mathcal A(ABDC)=\frac{2+8}{2}\times1
$$

$$
\mathcal A(ABFE)=\frac{3+9}{2}\times1
$$

On obtient l’encadrement demandé.

$$
\boxed{\int_1^2f(x)\,\mathrm dx\in[5\,;6]}
$$

**b.** Une primitive de $x$ est $x^2/2$. La fonction exponentielle est sa propre primitive et $\ln(x)$ est une primitive de $1/x$ pour $x>0$. On peut donc prendre

$$
G(x)=\frac{x^2}{2}+\mathrm e^x-\ln(x)
$$

L’intégrale se calcule par différence des valeurs de la primitive aux bornes.

$$
\int_1^2f(x)\,\mathrm dx=G(2)-G(1)
$$

$$
\int_1^2f(x)\,\mathrm dx=\left(2+\mathrm e^2-\ln(2)\right)-\left(\frac12+\mathrm e\right)
$$

$$
\boxed{\int_1^2f(x)\,\mathrm dx=\frac32+\mathrm e^2-\mathrm e-\ln(2)}
$$

La valeur approchée 5,48 est bien comprise entre les deux aires de la question a.

### Q6

> [!INDICATION]
> Développer le cosinus de la somme proposée. Calculer le sinus et le cosinus de l’angle constant.

> [!INDICATION]
> Dans un signal sinusoïdal, repérer la pulsation dans l’expression de l’angle.

#### Solution

**a.** D’après la formule d’addition,

$$
\cos\!\left(70t+\frac\pi4\right)=\cos(70t)\cos\!\left(\frac\pi4\right)-\sin(70t)\sin\!\left(\frac\pi4\right)
$$

Le sinus et le cosinus de $\pi/4$ valent $\sqrt2/2$. En multipliant par $120\sqrt2$, le coefficient de $\cos(70t)$ devient 120 et celui de $\sin(70t)$ devient $-120$. On retrouve bien la tension donnée, d’où

$$
\boxed{u(t)=120\sqrt2\cos\!\left(70t+\frac\pi4\right)}
$$

**b.** Dans $A\cos(\omega t+\varphi)$, l’angle augmente de $2\pi$ pendant une période. La pulsation est le coefficient de $t$, ici $70\,\mathrm{rad\,s^{-1}}$. On applique la relation de l’énoncé.

$$
f=\frac{\omega}{2\pi}
$$

$$
f\approx11{,}14\,\mathrm{Hz}
$$

**La fréquence arrondie à l’unité est de 11 Hz.**

## Exercice 4 – A — L’électrolyse au sel

Le traitement du bassin relie trois notions. Le bilan de l’électrolyse indique quels ions sont oxydés, la concentration massique fixe la quantité de sel, et le pH renseigne sur la concentration en ions oxonium.

### Q1

> [!INDICATION]
> Écrire la demi-équation dans le sens de la réduction. Équilibrer les atomes de chlore, puis les charges à l’aide d’électrons.

#### Solution

Dans le couple donné, le dichlore est l’oxydant et l’ion chlorure est le réducteur. Une molécule de dichlore apporte deux atomes de chlore. Il faut donc deux ions chlorure à droite. L’ajout de deux électrons à gauche équilibre la charge électrique.

$$
\boxed{\mathrm{Cl}_2(\mathrm{aq})+2\,\mathrm e^-\longrightarrow 2\,\mathrm{Cl}^-(\mathrm{aq})}
$$

### Q2

> [!INDICATION]
> Repérer dans l’équation globale de quel côté figurent les ions chlorure, puis écrire la demi-équation dans le sens où ils réagissent.

#### Solution

Les ions chlorure sont consommés dans le bilan et le dichlore est produit. La demi-équation s’écrit donc dans le sens inverse de la question précédente.

$$
2\,\mathrm{Cl}^-(\mathrm{aq})\longrightarrow\mathrm{Cl}_2(\mathrm{aq})+2\,\mathrm e^-
$$

**Les ions chlorure sont oxydés.** Une oxydation correspond à une perte d’électrons, qui figurent ici dans les produits de la demi-équation.

### Q3

> [!INDICATION]
> Utiliser la borne basse de concentration indiquée dans la fiche. Exprimer le volume du bassin dans l’unité adaptée à cette concentration.

> [!INDICATION]
> Après le calcul de la masse minimale, chercher le plus petit nombre entier de sacs qui fournit cette masse.

#### Solution

Pour un bassin rectangulaire à fond plat, le volume s’obtient en multipliant la longueur $L$, la largeur $l$ et la profondeur $h$.

$$
V=L\,l\,h
$$

$$
V=7{,}0\times3{,}5\times1{,}5\,\mathrm{m^3}
$$

Un mètre cube contient mille litres. Le volume obtenu, $36{,}75\,\mathrm{m^3}$, correspond à $36\,750\,\mathrm L$. La concentration massique est une masse par unité de volume. Avec la borne inférieure de $2{,}5\,\mathrm{g\,L^{-1}}$, il vient

$$
m_{\min}=c_{\min}V
$$

$$
m_{\min}=2{,}5\times36\,750\,\mathrm g
$$

**Il faut dissoudre environ 92 kg de sel au minimum.** Trois sacs fournissent 75 kg, tandis que quatre sacs fournissent 100 kg. **Il faut acheter quatre sacs de 25 kg.**

### Q4

> [!INDICATION]
> Reconnaître les dangers à partir des éléments dessinés dans chaque losange. Relier chaque danger à une précaution concrète.

#### Solution

| Pictogramme figurant dans le sujet | Signification | Précautions |
|---|---|---|
| Gouttes sur une main et un métal | **Produit corrosif**, susceptible de causer des brûlures et des lésions oculaires. | Porter des gants et des lunettes de protection. Éviter tout contact avec les yeux et la peau. |
| Arbre et poisson | **Produit dangereux pour le milieu aquatique.** | Éviter tout rejet dans l’environnement. Déposer les restes de produit dans la filière de collecte adaptée. |

### Q5

> [!INDICATION]
> Identifier le logarithme utilisé pour définir le pH et vérifier l’unité de la concentration à introduire.

#### Solution

Le pH est l’opposé du logarithme décimal de la concentration en ions $\mathrm{H_3O^+}$ prise en $\mathrm{mol\,L^{-1}}$. Le quotient par $1\,\mathrm{mol\,L^{-1}}$ permet d’employer la valeur numérique de la concentration dans le logarithme.

$$
\boxed{\mathrm{pH}=-\log_{10}\!\left(\frac{[\mathrm{H_3O^+}]}{1\,\mathrm{mol\,L^{-1}}}\right)}
$$

### Q6

> [!INDICATION]
> Isoler le logarithme dans la relation précédente. Appliquer ensuite la puissance de base 10 aux deux membres.

#### Solution

En appliquant l’identité $10^{\log_{10}(a)}=a$ pour $a>0$, la formule du pH donne

$$
[\mathrm{H_3O^+}]=10^{-\mathrm{pH}}\,\mathrm{mol\,L^{-1}}
$$

$$
[\mathrm{H_3O^+}]=10^{-7{,}4}\,\mathrm{mol\,L^{-1}}
$$

$$
\boxed{[\mathrm{H_3O^+}]\approx4{,}0\times10^{-8}\,\mathrm{mol\,L^{-1}}}
$$

### Q7

> [!INDICATION]
> Décrire les étapes qui mènent du prélèvement à la comparaison avec le nuancier. Identifier la zone réactive correspondant au pH.

#### Solution

1. Prélever un peu d’eau de la piscine dans un récipient propre.
2. Tremper la zone réactive de la bandelette dans l’échantillon, puis la retirer en suivant la notice.
3. Après le délai indiqué sur la notice, **comparer la couleur de la zone pH à l’échelle colorée** et relever la valeur la plus proche.
4. Comparer cette mesure à la plage de pH comprise entre 7,0 et 7,4 donnée par l’énoncé.

## Exercice 4 – B — Casque audio à réduction de bruit active

Les premiers graphiques décrivent un signal et une échelle de niveaux sonores. Les derniers permettent de comparer l’émission de l’avion et l’atténuation du casque selon la fréquence.

### 1. Production d’un son

### Q1.1

> [!INDICATION]
> Observer la forme d’un motif et vérifier si elle correspond à une sinusoïde.

#### Solution

Le signal présente des maxima et des minima régulièrement espacés. Les oscillations ont une allure sinusoïdale et une amplitude constante. Un tel signal contient une seule fréquence. **Le son produit est pur.**

### Q1.2

> [!INDICATION]
> Choisir deux maxima éloignés et compter les périodes entières qui les séparent. Lire la différence entre leurs dates sur l’axe supérieur.

#### Solution

La période est la durée qui sépare deux maxima successifs. Entre un maximum proche de 1,800 s et celui situé près de 1,850 s, on compte environ 22 périodes. Pour une durée totale $\Delta t$ couvrant $N$ périodes, on a

$$
T=\frac{\Delta t}{N}
$$

$$
T\approx\frac{0{,}050}{22}\,\mathrm s
$$

$$
\boxed{T\approx2{,}3\times10^{-3}\,\mathrm s}
$$

> [!METHODE]
> Mesurer plusieurs oscillations à la fois réduit l’effet de l’incertitude de lecture sur la durée d’une période.

### Q1.3

> [!INDICATION]
> Relier le nombre de périodes par seconde à la durée d’une période exprimée en secondes.

#### Solution

**Rappel de cours.** La fréquence est le nombre d’oscillations par seconde. Elle est l’inverse de la période.

$$
f=\frac1T
$$

En reprenant le quotient avant arrondi de la période, on obtient

$$
f\approx\frac{22}{0{,}050}\,\mathrm{Hz}
$$

$$
\boxed{f\approx440\,\mathrm{Hz}}
$$

> [!PIEGE]
> L’indication 44 100 Hz sur le panneau d’Audacity est la fréquence d’échantillonnage de la piste. Pour trouver la fréquence du son, utiliser les oscillations du chronogramme.

### Q1.4

> [!INDICATION]
> Représenter les composantes en fréquence d’un son pur. Dans le chronogramme, lire l’écart maximal à la valeur moyenne pour estimer la hauteur de la raie.

#### Solution

Un son pur possède une seule composante dans le spectre en fréquences positives. Le chronogramme donne une amplitude voisine de 0,8 sur son échelle verticale. **On trace une seule raie de cette hauteur à environ 440 Hz.**

```text
Amplitude
   ↑
   │             │
   │             │
   └─────────────┴────────────→ Fréquence (Hz)
                440
```

### 2. Mesures des risques encourus par le personnel de piste d’un aéroport

### Q2.1

> [!INDICATION]
> Sur l’échelle de niveaux sonores, repérer l’avion au décollage et lire la catégorie de risque grâce à la légende.

#### Solution

L’échelle situe l’avion au décollage à environ 130 dB pour la distance de référence de 1 m. Cette valeur correspond à la zone la plus sombre, associée aux sons exceptionnels pouvant causer des dommages irréversibles. **Le personnel exposé à un tel niveau risque une atteinte irréversible de l’audition.**

### Q2.2

> [!INDICATION]
> Lire les deux niveaux sur la même échelle. Soustraire leurs expressions logarithmiques pour obtenir le rapport des intensités.

#### Solution

Sur l’échelle, l’avion au décollage est à 130 dB et le marteau piqueur à 110 dB. Notons $I_A$ l’intensité de l’avion et $I_M$ celle du marteau piqueur. Dans la différence des niveaux, les références $I_0$ se simplifient grâce à l’identité $\log_{10}(a)-\log_{10}(b)=\log_{10}(a/b)$.

$$
L_A-L_M=10\log_{10}\!\left(\frac{I_A}{I_M}\right)
$$

$$
\log_{10}\!\left(\frac{I_A}{I_M}\right)=\frac{20}{10}
$$

$$
\boxed{\frac{I_A}{I_M}=100}
$$

**L’intensité sonore de l’avion au décollage est 100 fois celle du marteau piqueur.**

### Q2.3

> [!INDICATION]
> Compter combien de diminutions de 6 dB sont nécessaires. Appliquer autant de doublements à la distance de référence.

#### Solution

Entre 130 dB et 100 dB, le niveau doit baisser de 30 dB. Cela demande cinq doublements car $30/6=5$. Chaque étape multiplie la distance par deux. En partant de $d_0=1\,\mathrm m$, on obtient

$$
d=2^5d_0
$$

$$
\boxed{d\approx32\,\mathrm m}
$$

### 3. Étude de l’efficacité du casque à réduction de bruit active

### Q3.1

> [!INDICATION]
> Comparer les courbes « sans le casque » et « avec casque sans fonction anti bruit ». Chercher sur quelles plages la deuxième se trouve sous la première.

#### Solution

À chaque fréquence, la différence verticale entre les deux courbes donne l’atténuation en mode passif. En parcourant l’axe logarithmique des fréquences, on distingue deux plages principales d’atténuation.

- **D’environ 25 à 60 Hz.** La baisse est surtout nette vers l’extrémité basse du tracé, jusque vers 40 Hz.
- **D’un peu plus de 300 Hz jusqu’à la fin du graphe.** Les courbes se croisent juste après la graduation 300 Hz. La baisse devient nette au-delà d’environ 500 Hz.

Les bornes sont des lectures approchées. Vers 80 Hz, les deux courbes se superposent presque et le gain reste inférieur à 1 dB.

### Q3.2

> [!INDICATION]
> Comparer l’aspect du spectre fourni à celui d’un son périodique, dont les fréquences sont des multiples entiers de la fréquence fondamentale.

#### Solution

**Rappel de cours.** Pour un son de période fondamentale $T$, les fréquences des raies du spectre sont des multiples entiers de $1/T$. Certaines raies peuvent être absentes, y compris celle de fréquence $1/T$. Le spectre de l’avion au décollage occupe une bande de fréquences avec de nombreuses fluctuations et sans série reconnaissable de raies harmoniques. **Ce spectre est celui d’un bruit non périodique.**

### Q3.3

> [!INDICATION]
> Sur le spectre de l’avion, repérer une plage où le niveau est élevé. Vérifier l’écart entre les deux courbes du test de l’isolation passive dans cette plage.

#### Solution

L’avion émet des composantes sonores importantes dans les basses fréquences. Le graphe de la page 14 présente notamment des maxima entre environ 150 et 300 Hz. Sur le graphe du test, dans cette plage, le niveau avec le casque en mode passif reste voisin de celui sans casque. **Le casque en mode passif laisse donc passer une partie importante du bruit du décollage.**

### Q4

> [!INDICATION]
> À l’abscisse 80 Hz, lire les niveaux sans casque et avec la réduction active. Calculer leur différence dans cet ordre.

> [!INDICATION]
> Substituer le rapport demandé dans la formule de la différence de niveaux, puis inverser le logarithme décimal.

#### Solution

À 80 Hz, la courbe sans casque passe près de 110 dB. Avec la réduction active, on lit environ 85 dB. En soustrayant les deux niveaux, on obtient

$$
A=L_{\mathrm{sans}}-L_{\mathrm{actif}}
$$

$$
\boxed{A\approx25\,\mathrm{dB}}
$$

L’intensité sans casque figure au numérateur du rapport $r$.

$$
A=10\log_{10}(r)
$$

$$
r=10^{A/10}
$$

En utilisant la lecture graphique, le rapport est voisin de $10^{25/10}$.

$$
\boxed{r\approx3{,}2\times10^2}
$$

**À 80 Hz, l’intensité mesurée avec la réduction active est environ trois cents fois plus faible.** Elle représente environ 0,3 % de celle mesurée sans casque à cette fréquence.

## Bilan

- Pour un seuil dans un modèle exponentiel, isoler le terme exponentiel et vérifier que le logarithme porte sur une quantité positive. Pour justifier un minimum de fonction, étudier le signe de la dérivée sur tout l’intervalle.
- Garder les valeurs intermédiaires jusqu’au résultat final. Une énergie en joules divisée par une durée en secondes donne des watts. Une puissance en watts multipliée par une durée en heures donne des watts-heures.
- Pour un dimensionnement, traduire le sens du seuil dans l’arrondi. Le nombre de sacs s’arrondit par excès pour garantir la masse minimale.
- Pour lire un graphe, commencer par les unités et les graduations. Une période se mesure plus précisément sur plusieurs cycles et une atténuation se calcule en comparant les niveaux à la même fréquence. Pour une atténuation de $A$ décibels, le rapport de l’intensité sans casque à l’intensité avec casque vaut $10^{A/10}$.
