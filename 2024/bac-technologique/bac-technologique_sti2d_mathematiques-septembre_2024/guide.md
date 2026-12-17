# Bac technologique STI2D — Mathématiques (septembre) 2024 · Corrigé guidé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | GPT-6.2 Sol | max · standard | non renseignée | — |
| Révision | GPT-6.3 Astra | ultra · standard | 15/12/2026 | [voir le diff](https://github.com/knoel99/corriges-concours/commit/dae2f94e4497beb999a6e34dffc5d85c7944b1d1#diff-60f0d7b345984cbe280a6d60a4c65e3eb9c7165682b659932c26741c76b90f1f) |

## Présentation du sujet

L’épreuve de spécialité du 11 septembre 2024 (24-2DPCMAME3) associe physique-chimie (14 points) et mathématiques (6 points). Elle dure trois heures. Une calculatrice en mode examen ou une calculatrice sans mémoire est autorisée.

- **Exercice 1 (4 points)**. On modélise l’atténuation dans une mousse par une équation différentielle, puis on classe un autre isolant à partir de signaux mesurés.
- **Exercice 2 (7 points)**. La réaction acide-base est suivie de calculs sur la pierre, puis sur le laser utilisé pour enlever le dépôt de gypse. Plusieurs résultats servent dans la question suivante.
- **Exercice 3 (4 points)**. Quatre questions indépendantes portent sur le logarithme népérien, la dérivation, les complexes et une intégrale. Les deux premières demandent une lettre de réponse.
- **Exercice 4 (5 points)**. Les graphiques donnent accès à la distance et à l’accélération. On en déduit le bilan des forces, puis on étudie le signal de télécommande.

Les formules du cours suffisent aux calculs. Les lectures graphiques et les changements d’unités demandent le plus d’attention. En temps limité, on peut commencer par les questions indépendantes de l’exercice 3 et garder une relecture pour les calculs en chaîne de l’exercice 2. Pour travailler avec ce corrigé, chercher la question, lire une indication en cas de blocage, puis reprendre le calcul avant d’ouvrir la solution.

## Exercice 1 — Isolation phonique et réverbération

Après avoir modélisé la décroissance de l’intensité acoustique dans la mousse de mélamine, on compare les signaux reçus dans deux expériences, d’abord dans l’air sans plaque, puis avec une plaque de feutrine de polyester.

**Rappel de cours.** Le logarithme décimal s’inverse avec une puissance de 10, tandis que $\ln$ s’inverse avec l’exponentielle de base $\mathrm e$. Leurs arguments sont strictement positifs.

### Q1

> [!INDICATION]
> Isole le logarithme. Quelle opération permet ensuite de retrouver son argument ?

#### Solution

Le rapport $I_1/I_0$ est positif. En divisant la formule du niveau sonore par 10, on obtient

$$
\log\left(\frac{I_1}{I_0}\right)=\frac{L_1}{10}
$$

On élève 10 à la puissance de chaque membre, puis on multiplie par l’intensité de référence.

$$
I_1=I_0\,10^{L_1/10}
$$

$$
I_1=10^{-12}\times 10^{8{,}5}\,\mathrm{W\cdot m^{-2}}
$$

$$
\boxed{I_1\approx 3{,}2\times 10^{-4}\,\mathrm{W\cdot m^{-2}}}
$$

Le rapport dans le logarithme est sans unité. Le produit par $I_0$ redonne une intensité.

### Q2

> [!INDICATION]
> Reconnais une équation du type $y'=ay$ avec un coefficient constant. Quelle famille de fonctions a une dérivée proportionnelle à la fonction elle-même ?

#### Solution

Les solutions d’une équation $y'=ay$ à coefficient constant sont les fonctions de la forme $x\mapsto C\mathrm e^{ax}$ avec $C$ réel. On lit ici $a=-0{,}262$.

$$
\boxed{y(x)=C\,\mathrm{e}^{-0{,}262x}}
$$

La formule vaut sur $[0\,;+\infty[$. Le choix $C=0$ donne la solution nulle, qui fait partie de la famille.

### Q3

> [!INDICATION]
> Évalue en zéro une solution générale de Q2. La condition initiale fixe le paramètre restant.

#### Solution

À $x=0$, l’exponentielle vaut 1. Une solution de Q2 vérifie donc $y(0)=C$. La condition imposée donne

$$
C=3{,}2\times 10^{-4}
$$

En remplaçant $C$, on retrouve

$$
\boxed{f(x)=3{,}2\times 10^{-4}\,\mathrm e^{-0{,}262x}}
$$

Le paramètre $C$ est fixé de manière unique. Ainsi $f$ est l’unique solution de l’équation différentielle qui prend la valeur demandée en zéro.

### Q4

> [!INDICATION]
> Traduis l’expression « divisée par 2 » par un rapport entre l’intensité à la distance cherchée et l’intensité à l’entrée.

> [!INDICATION]
> Applique le logarithme népérien aux deux membres de l’équation, puis examine le signe de la solution.

#### Solution

Dans le modèle, la fraction d’intensité qui subsiste après une épaisseur $x$ est

$$
\frac{f(x)}{f(0)}=\mathrm e^{-0{,}262x}
$$

Pour diviser l’intensité par deux, cette fraction doit valoir $0{,}5$. Le logarithme népérien donne

$$
-0{,}262x=\ln(0{,}5)
$$

Comme $\ln(0{,}5)=-\ln 2$, la solution est

$$
\boxed{x=\frac{\ln 2}{0{,}262}}
$$

Elle appartient à l’intervalle étudié puisque $\ln 2>0$. La variable $x$ désigne une distance en centimètres.

$$
\boxed{d\approx 2{,}65\,\mathrm{cm}}
$$

> [!METHODE]
> Dans un modèle exponentiel décroissant, on divise par la valeur initiale pour faire apparaître la fraction restante. Cette fraction permet de retrouver la distance même si on change l’intensité à l’entrée.

### Q5

> [!INDICATION]
> Sur chaque tracé, repère l’axe des tensions et mesure l’écart entre une crête et le niveau autour duquel le signal oscille.

#### Solution

L’amplitude est la moitié de l’écart entre la tension maximale et la tension minimale sur une période. Comme les deux signaux sont centrés sur zéro, elle se lit directement au sommet d’une crête.

$$
U=\frac{u_{\max}-u_{\min}}{2}
$$

Les figures 2.a et 2.b du PDF donnent respectivement $U_a\approx 1{,}2\,\mathrm V$ et $U_b\approx 0{,}9\,\mathrm V$.

$$
\frac{U_b}{U_a}\approx\frac{0{,}9}{1{,}2}
$$

$$
\boxed{\frac{U_b}{U_a}\approx 0{,}75}
$$

### Q6

> [!INDICATION]
> Convertis le rapport des amplitudes en fraction d’intensité transmise. Calcule ensuite la fraction absorbée et situe-la dans le document 1.

#### Solution

La fraction transmise est le rapport des intensités $I_b/I_a$. Ici, elle est donnée par le carré du rapport des amplitudes.

$$
\frac{I_b}{I_a}=\left(\frac{U_b}{U_a}\right)^2
$$

$$
\frac{I_b}{I_a}\approx 0{,}75^2
$$

Le coefficient $\alpha$ est le complément à 1 de cette fraction.

$$
\alpha=1-\frac{I_b}{I_a}
$$

$$
\alpha\approx 1-0{,}5625
$$

$$
\boxed{\alpha\approx 0{,}44}
$$

Le document 1 associe à la classe D les coefficients strictement supérieurs à $0{,}30$ et inférieurs ou égaux à $0{,}60$. **La plaque étudiée est de classe D.**

> [!PIEGE]
> Applique le carré au rapport des amplitudes avant de calculer le complément à 1. Le tableau classe la plaque d’après la fraction d’intensité absorbée.

## Exercice 2 — Impact de la pollution atmosphérique sur les bâtiments historiques

On explique d’abord l’acidification des pluies et la réaction des ions oxonium au contact du calcaire.

**Rappel de cours.** Un acide et sa base conjuguée diffèrent d’un proton. Lors d’une réaction acide-base, le proton cédé par l’acide d’un couple est capté par la base de l’autre couple.

### Q1

> [!INDICATION]
> Relie la dissolution du dioxyde de soufre à l’apparition d’ions en solution, puis compare le pH indiqué à celui d’une eau neutre.

#### Solution

Le dioxyde de soufre dissous entraîne, d’après l’énoncé, la formation d’acide sulfurique. Lorsqu’il se dissocie dans l’eau, cet acide libère des ions oxonium $\mathrm{H_3O^+}$. Leur concentration augmente et le pH diminue. Une eau de pluie dont le pH est inférieur à 5 vérifie donc $\mathrm{pH}<7$. **Cette eau est acide.**

### Q2

> [!INDICATION]
> Dans chacun des deux couples donnés, repère l’espèce qui reçoit le proton ou le cède. Vérifie ensuite la charge totale de chaque côté de l’équation.

#### Solution

L’acide $\mathrm{H_3O^+}$ cède un proton et devient $\mathrm{H_2O}$. La base $\mathrm{CO_3^{2-}}$ capte ce proton et devient $\mathrm{HCO_3^-}$. On obtient

$$
\boxed{\mathrm{H_3O^+(aq)}+\mathrm{CO_3^{2-}(aq)}\longrightarrow\mathrm{H_2O(l)}+\mathrm{HCO_3^-(aq)}}
$$

La charge totale vaut $-1$ dans chaque membre. L’équation conserve aussi les atomes de carbone, d’oxygène et d’hydrogène.

## Étude expérimentale

On exploite le pH initial, puis la pesée pour remonter de la masse perdue au volume et à l’épaisseur de calcaire enlevés.

### Q3

> [!INDICATION]
> Inverse la définition du pH en faisant attention au signe dans l’exposant.

#### Solution

Le pH est l’opposé du logarithme décimal de la valeur numérique de la concentration en ions oxonium exprimée en $\mathrm{mol\cdot L^{-1}}$. On retrouve la concentration en prenant la puissance de 10 correspondante.

$$
[\mathrm{H_3O^+}]_0=10^{-\mathrm{pH}}\,\mathrm{mol\cdot L^{-1}}
$$

$$
[\mathrm{H_3O^+}]_0=10^{-4{,}5}\,\mathrm{mol\cdot L^{-1}}
$$

$$
\boxed{[\mathrm{H_3O^+}]_0\approx 3{,}2\times 10^{-5}\,\mathrm{mol\cdot L^{-1}}}
$$

Pour contrôler l’ordre de grandeur, le pH est entre 4 et 5, donc la concentration est comprise entre $10^{-5}\,\mathrm{mol\cdot L^{-1}}$ et $10^{-4}\,\mathrm{mol\cdot L^{-1}}$.

### Q4

> [!INDICATION]
> Le tableau donne les durées en minutes. Convertis la durée demandée, puis relève les deux masses utiles.

#### Solution

En minutes, la durée de l’expérience à considérer est

$$
t=4{,}5\times 60\,\mathrm{min}
$$

$$
t=270\,\mathrm{min}
$$

On lit $4{,}622\,\mathrm g$ à l’instant initial et $4{,}610\,\mathrm g$ après 270 minutes. La perte demandée est la masse initiale moins la masse restante.

$$
\Delta m=(4{,}622-4{,}610)\,\mathrm g
$$

$$
\Delta m=0{,}012\,\mathrm g
$$

$$
\boxed{\Delta m=12\,\mathrm{mg}}
$$

### Q5

> [!INDICATION]
> Pars de la définition de la masse volumique. Dans quelle unité faut-il écrire la masse pour utiliser directement la valeur de $\rho$ donnée ?

#### Solution

Pour une pierre homogène de masse volumique $\rho$, la masse de calcaire enlevée est le produit de cette masse volumique par le volume enlevé.

$$
\Delta m=\rho\,\Delta V
$$

$$
\Delta V=\frac{\Delta m}{\rho}
$$

La donnée de $\rho$ utilise des grammes par mètre cube. Avec la perte exprimée en grammes, le quotient donne un volume en mètres cubes.

$$
\Delta V=\frac{0{,}012}{2{,}500\times 10^6}\,\mathrm{m^3}
$$

$$
\boxed{\Delta V=4{,}8\times 10^{-9}\,\mathrm{m^3}}
$$

### Q6

> [!INDICATION]
> Utilise la surface exposée pour relier le volume enlevé à l’épaisseur perdue, puis convertis cette épaisseur en micromètres.

> [!INDICATION]
> À vitesse d’attaque constante, compare la couche de 1 mm à celle qui disparaît pendant la durée de mesure. Exprime les deux épaisseurs dans la même unité.

#### Solution

Dans le modèle retenu, la couche enlevée a pour volume l’aire exposée multipliée par son épaisseur.

$$
\Delta e=\frac{\Delta V}{S}
$$

$$
\Delta e=\frac{4{,}8\times 10^{-9}}{6{,}7\times 10^{-4}}\,\mathrm m
$$

$$
\Delta e\approx 7{,}2\times 10^{-6}\,\mathrm m
$$

$$
\boxed{\Delta e\approx 7{,}2\,\mathrm{\mu m}}
$$

La vitesse d’attaque est supposée constante. Par conséquent, la durée $t$ nécessaire pour enlever $e_{\mathrm{cible}}$ est proportionnelle à cette épaisseur.

$$
t=\Delta t\,\frac{e_{\mathrm{cible}}}{\Delta e}
$$

Chaque millimètre contient $1\,000$ micromètres. Avec la valeur arrondie de $\Delta e$ et la durée de mesure $\Delta t=4{,}5\,\mathrm h$, le calcul donne

$$
t\approx 4{,}5\times\frac{1\,000}{7{,}2}\,\mathrm h
$$

$$
t\approx 6{,}3\times 10^2\,\mathrm h
$$

Une journée compte 24 heures. **La durée est d’environ 26 jours.**

> [!METHODE]
> Pour extrapoler à vitesse constante, multiplie la durée observée par le rapport « épaisseur cherchée sur épaisseur observée ». Ce rapport est sans unité.

## La formation de gypse

Le dépôt modifie le contact entre le calcaire et la pluie. Pour étudier son nettoyage au laser, on calcule successivement l’énergie d’un photon, l’énergie d’une impulsion et la puissance moyenne par unité de surface.

### Q7

> [!INDICATION]
> Imagine une goutte de pluie arrivant sur une partie recouverte de gypse. Quelle surface rencontre-t-elle d’abord ?

#### Solution

La couche solide de gypse s’interpose entre la pluie et la pierre. Sur les zones recouvertes, elle réduit le contact direct des ions oxonium de la pluie avec le calcaire. **Le dépôt de gypse limite ainsi l’attaque du calcaire par les pluies acides.**

### Q8

> [!INDICATION]
> Relie l’énergie d’un photon à la fréquence, puis exprime la fréquence à partir de la longueur d’onde. Convertis les nanomètres en mètres.

#### Solution

L’énergie d’un photon de fréquence $\nu$ vaut

$$
E_{\mathrm{photon}}=h\nu
$$

La fréquence est obtenue à partir de la célérité et de la longueur d’onde.

$$
\nu=\frac c\lambda
$$

$$
E_{\mathrm{photon}}=\frac{hc}{\lambda}
$$

L’unité de $h$ est le joule-seconde. La longueur d’onde en mètres vaut $1064\times 10^{-9}\,\mathrm m$.

$$
E_{\mathrm{photon}}=\frac{6{,}63\times 10^{-34}\times 3{,}00\times 10^8}{1064\times 10^{-9}}\,\mathrm J
$$

$$
\boxed{E_{\mathrm{photon}}\approx 1{,}87\times 10^{-19}\,\mathrm J}
$$

### Q9

> [!INDICATION]
> Repère dans le document 4 le nombre de photons émis au cours d’une seule impulsion.

#### Solution

Chaque photon a l’énergie calculée en Q8. Une impulsion contient $N_{\mathrm{ph}}$ photons à cette longueur d’onde, et leurs énergies s’ajoutent.

$$
E_{\mathrm{imp}}=N_{\mathrm{ph}}E_{\mathrm{photon}}
$$

$$
E_{\mathrm{imp}}\approx 4{,}0\times 10^{14}\times 1{,}87\times 10^{-19}\,\mathrm J
$$

$$
\boxed{E_{\mathrm{imp}}\approx 7{,}5\times 10^{-5}\,\mathrm J}
$$

Le facteur $N_{\mathrm{ph}}$ est un nombre de photons. Le produit garde donc l’unité d’une énergie.

### Q10

> [!INDICATION]
> Compte les impulsions émises pendant une durée $\Delta t$. Exprime l’énergie totale émise pendant cette durée.

> [!INDICATION]
> La puissance moyenne est le quotient d’une énergie par la durée correspondante. Utilise cette définition, puis isole la cadence des impulsions.

#### Solution

La cadence $n_{\mathrm{imp}}$ s’exprime en impulsions par seconde. Pendant $\Delta t$ secondes, le laser émet $n_{\mathrm{imp}}\Delta t$ impulsions. L’énergie totale émise vaut

$$
\Delta E=n_{\mathrm{imp}}\Delta t\,E_{\mathrm{imp}}
$$

En divisant par $\Delta t$, on obtient

$$
P_{\mathrm{moy}}=\frac{\Delta E}{\Delta t}
$$

$$
\boxed{P_{\mathrm{moy}}=n_{\mathrm{imp}}E_{\mathrm{imp}}}
$$

On divise la puissance moyenne fournie par l’énergie d’une impulsion.

$$
n_{\mathrm{imp}}=\frac{P_{\mathrm{moy}}}{E_{\mathrm{imp}}}
$$

$$
n_{\mathrm{imp}}\approx\frac{300}{7{,}5\times 10^{-5}}\,\mathrm{s^{-1}}
$$

$$
\boxed{n_{\mathrm{imp}}\approx 4{,}0\times 10^6\,\mathrm{s^{-1}}}
$$

> [!PIEGE]
> Pour une puissance moyenne, la durée de comptage comprend les impulsions et les intervalles qui les séparent.

### Q11

> [!INDICATION]
> Dans la colonne des énergies maximales du document 5, cherche le premier plafond qui couvre l’énergie calculée en Q9.

#### Solution

L’énergie par impulsion vaut environ $7{,}5\times 10^{-5}\,\mathrm J$. Elle dépasse $2\times 10^{-5}\,\mathrm J$, le plafond d’énergie de R2. Le plafond de R3 est de $2\times 10^{-4}\,\mathrm J$ et couvre la valeur calculée. **Le critère de l’énergie par impulsion impose au minimum des verres R3 d’après le tableau.**

### Q12

> [!INDICATION]
> Déduis de l’unité $\mathrm{W\cdot m^{-2}}$ le quotient à former avec les deux grandeurs du document 4.

> [!INDICATION]
> Repère le premier échelon qui accepte l’irradiance, puis vérifie qu’il satisfait aussi le critère de Q11.

#### Solution

Pour une puissance moyenne $P_{\mathrm{moy}}$ répartie sur une section de faisceau $S_{\mathrm f}$, l’irradiance moyenne vaut

$$
I_{\mathrm{moy}}=\frac{P_{\mathrm{moy}}}{S_{\mathrm f}}
$$

$$
I_{\mathrm{moy}}=\frac{300}{1{,}4\times 10^{-2}}\,\mathrm{W\cdot m^{-2}}
$$

$$
\boxed{I_{\mathrm{moy}}\approx 2{,}1\times 10^4\,\mathrm{W\cdot m^{-2}}}
$$

L’irradiance dépasse le plafond de R3, fixé à $10^4\,\mathrm{W\cdot m^{-2}}$. Celui de R4, fixé à $10^5\,\mathrm{W\cdot m^{-2}}$, couvre la valeur calculée. Le plafond d’énergie par impulsion de R4, égal à $2\times 10^{-3}\,\mathrm J$, couvre aussi l’énergie de Q9. **Le plus petit échelon satisfaisant les deux critères du document 5 est R4.**

## Exercice 3 — Mathématiques

Les questions sont indépendantes. Les deux premières permettent de contrôler rapidement les règles de calcul, puis les deux suivantes demandent une rédaction.

### Q1

> [!INDICATION]
> Développe le logarithme du produit $2x$. Écris aussi 8 comme une puissance de 2.

#### Solution

Puisque $x>0$, la règle du logarithme d’un produit s’applique.

$$
\ln(2x)=\ln 2+\ln x
$$

La règle du logarithme d’une puissance donne

$$
\ln 8=3\ln 2
$$

On remplace les deux logarithmes dans l’expression.

$$
3\ln(2x)-\ln 8=3\ln 2+3\ln x-3\ln 2
$$

$$
\boxed{3\ln(2x)-\ln 8=3\ln x}
$$

**Réponse B.** La lettre suffit sur la copie.

### Q2

> [!INDICATION]
> Applique la formule de dérivation d’un produit. Pour l’exponentielle, pense à la dérivée de l’exposant.

#### Solution

La formule du produit est $(uv)'=u'v+uv'$. Ici, la dérivée de $x^2$ vaut $2x$. La dérivée de $\mathrm e^{-2x}$ vaut $-2\mathrm e^{-2x}$.

$$
g'(x)=2x\mathrm e^{-2x}-2x^2\mathrm e^{-2x}
$$

En mettant $2x\mathrm e^{-2x}$ en facteur, on obtient

$$
\boxed{g'(x)=2x\mathrm e^{-2x}(1-x)}
$$

**Réponse A.** La lettre suffit sur la copie.

### Q3

> [!INDICATION]
> Pour $z_A$, convertis la forme exponentielle en forme trigonométrique. Pour $z_B$, commence par calculer le module à partir des parties réelle et imaginaire.

> [!INDICATION]
> Pour trouver l’argument de $z_B$, divise chacune de ses coordonnées par son module. Utilise les deux signes pour identifier le quadrant.

#### Solution

**Rappel de cours.** Pour un module $r$ et un argument $\theta$, la forme exponentielle et la forme trigonométrique sont reliées par

$$
r\mathrm e^{\mathrm i\theta}=r(\cos\theta+\mathrm i\sin\theta)
$$

Pour $z_A$, le module est 2 et l’argument donné est $\pi/3$.

$$
z_A=2\left(\cos\frac{\pi}{3}+\mathrm i\sin\frac{\pi}{3}\right)
$$

On utilise $\cos(\pi/3)=1/2$ et $\sin(\pi/3)=\sqrt 3/2$.

$$
\boxed{z_A=1+\mathrm i\sqrt 3}
$$

Pour $z_B$, le module est la distance à l’origine.

$$
|z_B|=\sqrt{(-\sqrt 3)^2+1^2}
$$

$$
|z_B|=2
$$

Si $\theta$ est un argument de $z_B$, on a

$$
\cos\theta=-\frac{\sqrt 3}{2}
$$

$$
\sin\theta=\frac12
$$

Ces valeurs placent le point dans le deuxième quadrant. L’angle de référence est $\pi/6$, et l’angle $\pi-\pi/6$ convient.

$$
\boxed{z_B=2\,\mathrm e^{\mathrm i\frac{5\pi}{6}}}
$$

### Q4

> [!INDICATION]
> Dérive $\sin(2x)$ et ajuste le coefficient pour obtenir le cosinus de l’énoncé. Évalue ensuite la primitive aux bornes.

#### Solution

La dérivation de la fonction composée donne

$$
\bigl(\sin(2x)\bigr)'=2\cos(2x)
$$

Une primitive de $\cos(2x)$ est donc $x\mapsto \frac12\sin(2x)$. Soit $J$ l’intégrale cherchée.

$$
J=\int_0^{\pi/2}\cos(2x)\,\mathrm dx
$$

$$
J=\left[\frac12\sin(2x)\right]_0^{\pi/2}
$$

$$
J=\frac12\bigl(\sin(\pi)-\sin(0)\bigr)
$$

Les deux sinus valent zéro.

$$
\boxed{J=0}
$$

## Exercice 4 — Mouvement d’un drone

**Étude du mouvement du drone pendant le décollage**

Les trois graphiques représentent l’altitude, la vitesse verticale et l’accélération verticale. La force résultante se déduit de l’accélération mesurée.

### Q1

> [!INDICATION]
> Commence par qualifier la trajectoire. Examine ensuite la forme du graphe de vitesse et l’évolution de l’accélération.

#### Solution

Le texte indique que le déplacement suit la verticale. Le document 1 montre que l’altitude augmente. Cela identifie une trajectoire rectiligne parcourue vers le haut.

Le document 3 montre une accélération verticale positive et constante. Le document 2 le confirme par des points alignés sur une droite de pente positive, ce qui traduit un gain de vitesse identique pour des durées égales. **Le mouvement est rectiligne uniformément accéléré vers le haut.**

> [!METHODE]
> Pour qualifier le mouvement, utilise la trajectoire pour le premier terme et l’évolution de la vitesse pour le second. Le graphe d’altitude a le temps en abscisse. Il sert à lire les positions du drone sur sa trajectoire verticale.

### Q2

> [!INDICATION]
> Lis les ordonnées du document 1 aux extrémités de l’intervalle de temps demandé. Utilise le fait que le drone monte pendant toute cette durée.

#### Solution

Le graphique du document 1 dans le PDF donne, à la précision de lecture près,

$$
z(0)\approx 1{,}5\,\mathrm m
$$

$$
z(3)\approx 7{,}0\,\mathrm m
$$

Comme le déplacement est toujours vertical et ascendant, la distance correspond à l’altitude gagnée.

$$
d=z(3)-z(0)
$$

$$
d\approx(7{,}0-1{,}5)\,\mathrm m
$$

$$
\boxed{d\approx 5{,}5\,\mathrm m}
$$

### Q3

> [!INDICATION]
> L’accélération verticale se lit par la pente du graphe $V_z(t)$. Choisis deux points suffisamment éloignés pour calculer cette pente.

> [!INDICATION]
> Contrôle le résultat en lisant l’ordonnée du graphe d’accélération.

#### Solution

Sur le document 2 du PDF, la vitesse vaut environ $1{,}3\,\mathrm{m\cdot s^{-1}}$ à $1\,\mathrm s$. Elle vaut environ $3{,}5\,\mathrm{m\cdot s^{-1}}$ à $3\,\mathrm s$. La vitesse est représentée par une droite, donc l’accélération est constante et égale à son coefficient directeur.

$$
a_z=\frac{V_z(t_2)-V_z(t_1)}{t_2-t_1}
$$

$$
a_z\approx\frac{3{,}5-1{,}3}{3-1}\,\mathrm{m\cdot s^{-2}}
$$

$$
\boxed{a_z\approx 1{,}1\,\mathrm{m\cdot s^{-2}}}
$$

Dans le document 3, les points d’accélération restent proches de l’horizontale située à $1{,}1\,\mathrm{m\cdot s^{-2}}$. **Les deux documents concordent.**

### Q4

> [!INDICATION]
> Applique le principe fondamental de la dynamique avec la masse en kilogrammes. Utilise l’accélération déterminée en Q3.

#### Solution

Le principe fondamental de la dynamique donne la résultante des forces.

$$
\vec F_{\mathrm{totale}}=m\vec a
$$

L’accélération est verticale. La norme de la résultante s’obtient donc en multipliant la masse par la valeur absolue de la composante verticale de l’accélération.

$$
F_{\mathrm{totale}}=m|a_z|
$$

$$
F_{\mathrm{totale}}\approx 0{,}895\times 1{,}1\,\mathrm N
$$

$$
\boxed{F_{\mathrm{totale}}\approx 9{,}8\times 10^{-1}\,\mathrm N}
$$

La résultante a le même sens que l’accélération, vers le haut.

### Q5

> [!INDICATION]
> Pour décrire le poids, précise le point d’application, la direction, le sens et la valeur. Identifie l’unité de masse compatible avec le newton.

#### Solution

Le poids est la force de pesanteur. Il s’applique au centre de gravité du drone et il est vertical, dirigé vers le bas, en direction du centre de la Terre.

$$
P=mg
$$

La masse de $895\,\mathrm g$ s’écrit $0{,}895\,\mathrm{kg}$.

$$
P=0{,}895\times 9{,}81\,\mathrm N
$$

$$
\boxed{P\approx 8{,}78\,\mathrm N}
$$

### Q6

> [!INDICATION]
> Dessine le poids et utilise la direction de la résultante pour déterminer celle de la force aérodynamique.

> [!INDICATION]
> Projette la somme des deux forces sur l’axe vertical orienté vers le haut. Déduis le sens de la force cherchée de son signe.

#### Solution

La somme du poids et de la force de l’air est la résultante $m\vec a$. Comme cette résultante et le poids sont verticaux, la force de l’air est verticale. Voici le schéma du bilan des forces, sans souci d’échelle.

```text
        ↑  Force de l’air
        │
        ●  Drone
        │
        ↓  Poids
```

Sur un axe orienté vers le haut, la composante du poids vaut $-mg$. On note $F_{\mathrm{air},z}$ la composante verticale de la force de l’air.

$$
F_{\mathrm{air},z}-mg=ma_z
$$

$$
F_{\mathrm{air},z}=m(g+a_z)
$$

Cette composante est positive, donc **la force de l’air est dirigée vers le haut**. Sa norme est égale à cette composante.

$$
F_{\mathrm{air}}\approx 0{,}895(9{,}81+1{,}1)\,\mathrm N
$$

$$
\boxed{F_{\mathrm{air}}\approx 9{,}76\,\mathrm N}
$$

> [!METHODE]
> La projection transforme une somme de vecteurs en une équation de composantes signées. Le signe du résultat indique le sens de la force par rapport à l’axe choisi.

## Caractéristiques de la télécommande du drone

La célérité et la fréquence donnent la longueur d’onde du signal, qui sert de référence pour comparer les longueurs d’antennes.

### Q7

> [!INDICATION]
> Convertis les gigahertz en hertz et isole la longueur d’onde dans la relation entre fréquence, longueur d’onde et célérité.

#### Solution

La relation de propagation est $c=\lambda f$. Avec une fréquence en hertz et une célérité en mètres par seconde, le quotient donne une longueur en mètres.

$$
\lambda=\frac{c}{f}
$$

Un gigahertz vaut $10^9\,\mathrm{Hz}$.

$$
\lambda=\frac{3{,}00\times 10^8}{2{,}400\times 10^9}\,\mathrm m
$$

$$
\boxed{\lambda\approx 0{,}125\,\mathrm m}
$$

### Q8

> [!INDICATION]
> Calcule les deux longueurs théoriques dans la même unité que celle des antennes de la télécommande.

#### Solution

La longueur d’onde est d’environ $12{,}5\,\mathrm{cm}$. Une antenne quart d’onde et une antenne demi-onde auraient respectivement pour longueurs

$$
\frac{\lambda}{4}\approx 3{,}125\,\mathrm{cm}
$$

$$
\frac{\lambda}{2}\approx 6{,}25\,\mathrm{cm}
$$

Au centième de centimètre, la première valeur s’arrondit à $3{,}13\,\mathrm{cm}$, comme dans l’énoncé. **Les quatre antennes sont du type quart d’onde.**

## Bilan

- Pour retrouver une épaisseur à partir d’une atténuation, commence par exprimer la fraction transmise, puis choisis le logarithme adapté à la formule. C’est le même raisonnement pour un autre coefficient d’absorption.
- En physique-chimie, contrôle une relation par ses unités avant de l’évaluer. Un quotient de masse par une masse volumique donne un volume. Un quotient de puissance par une aire donne une irradiance.
- Sur les graphiques du drone, les premières lectures servent à identifier la nature du mouvement. Les écarts d’altitude donnent des distances et les pentes d’un graphe de vitesse donnent des accélérations. Une fois l’axe choisi, la projection des forces suit le même raisonnement pour tout mouvement vertical.
- Pour réviser les calculs indépendants, vérifie une primitive en la dérivant et un argument complexe à l’aide de son cosinus et de son sinus.
