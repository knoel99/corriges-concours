# Bac général Terminale — Sciences de l'ingénieur (spécialité) — jour 1 2023 · Corrigé guidé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | GPT-6.2 Sol | max · standard | non renseignée | — |
| Révision | GPT-6.3 Astra | ultra · standard | 15/12/2026 | [voir le diff](https://github.com/knoel99/corriges-concours/commit/a865ed901f9829be06fcb5fb6b98c9db62744348#diff-9012cfa90e1eb79699c1b9a3fc281491f4b66f466dce1a14118a5a7e3a8c290b) |

## Présentation du sujet

L’épreuve du 20 mars 2023 dure 4 heures et comprend deux parties obligatoires, rédigées sur des copies séparées.

- **Sciences de l’ingénieur, 3 heures indicatives.** Le TAF35, un robot anti-incendie télécommandé, sert de support à 20 questions sur le basculement, la conversion analogique-numérique, la cinématique d’un parallélogramme déformable et le rendement des chaînes de puissance. Les documents réponses DR1 à DR3 servent à compléter un algorithme, un schéma cinématique et un diagramme de puissance.
- **Sciences physiques, 1 heure indicative.** L’exercice A compare le mouvement mesuré d’un volant de badminton à un modèle de chute libre. L’exercice B relie les pertes thermiques d’un méthanier à la fraction de gaz liquéfié évaporée par jour. L’annexe de chronophotographie sert à réaliser trois réponses graphiques.

Les principales difficultés sont le passage d’un angle à un seuil entier et l’exploitation de figures à plusieurs échelles. Les calculs directs de Q1.2, Q1.16 et de l’exercice B peuvent avancer indépendamment des tracés. Réserver le temps de reporter les flèches et les points sur les documents réponses. Pour travailler le sujet, essayer d’abord chaque question, puis utiliser les indications une à une avant d’ouvrir la solution.

## Partie 1 — Sciences de l’ingénieur

## Sous-partie 1 — Comment assurer la stabilité du véhicule ?

La bascule en pente s’étudie par le moment du poids autour d’une limite de la surface d’appui. En dévers, la mesure de roulis devient un entier utilisé par le programme de mise en sécurité.

### Q1.1

> [!INDICATION]
> Repérer la droite d’action du poids et le point autour duquel le véhicule basculerait. Quelle distance perpendiculaire intervient dans la norme du moment ?

> [!INDICATION]
> Comparer la position de la verticale du poids avec la zone d’appui. Déterminer si le poids favorise ou s’oppose à la rotation qui ferait basculer le véhicule.

#### Solution

La droite d’action du poids est verticale et passe par le centre de gravité $G$. Le bras de levier par rapport à $I$ est donc horizontal. Sur la figure 3, il vaut $d_1=0{,}25\ \mathrm{m}$ en montée et $d_2=0{,}80\ \mathrm{m}$ en descente.

La norme du poids et la norme de son moment s’écrivent

$$
P=mg
$$

$$
M_I=Pd.
$$

La norme du poids vaut $38\,259\ \mathrm{N}$. En multipliant cette valeur par chacun des deux bras de levier, on obtient

$$
\boxed{M_{I1}\simeq9\,565\ \mathrm{N\,m}}
$$

$$
\boxed{M_{I2}\simeq30\,607\ \mathrm{N\,m}}
$$

Dans les deux configurations, la verticale du poids passe du côté de la surface d’appui. Le moment du poids tend donc à maintenir le véhicule en appui. Son effet stabilisant est moins important en montée, où le bras de levier est plus court. **Le risque de renversement est plus grand en montée.**

> [!METHODE]
> À la limite du basculement sous l’effet du poids, sa droite d’action passe par le pivot et son moment est nul. Le sens du moment se détermine en situant cette droite par rapport au pivot.

### Q1.2

> [!INDICATION]
> Sur la portion droite de la courbe, écrire la tension sous forme affine. Utiliser deux points pour déterminer la pente et la valeur à angle nul pour déterminer l’autre coefficient.

#### Solution

Sur la plage de mesure, $U_S$ est une fonction affine de l’angle $\theta$ exprimé en degrés. Entre $-45^\circ$ et $+45^\circ$, la tension augmente de $5\ \mathrm V$ pour un écart de $90^\circ$. La pente vaut

$$
a=\frac{5\ \mathrm V}{90^\circ}.
$$

Le point d’abscisse nulle donne l’ordonnée à l’origine $b=2{,}5\ \mathrm{V}$.

$$
\boxed{U_S(\theta)=\left(2{,}5+\frac{\theta}{18}\right)\,\mathrm{V}}
$$

Aux deux bornes de la plage, cette expression donne respectivement 0 V et 5 V.

### Q1.3

> [!INDICATION]
> Suivre le signal sur la figure 5. Repérer à quel bloc la grandeur acquise devient un nombre codé.

#### Solution

| Point | Grandeur transmise | Nature et justification |
| --- | --- | --- |
| A | Angle de roulis $\theta_R$ | **Analogique**. L’angle peut prendre toute valeur dans la plage de mesure. |
| B | Tension $U_S$ issue de l’inclinomètre | **Analogique**. La tension varie continûment de 0 à 5 V. |
| C | Code $N$ à la sortie du CAN | **Numérique**. Le résultat appartient à un ensemble fini d’entiers représentables sur 10 bits. |

### Q1.4

> [!INDICATION]
> Identifier les codes des deux bornes de la plage de tension. En déduire à quel entier arrondir le code associé à chaque tension du tableau.

> [!INDICATION]
> Utiliser les tensions déjà inscrites dans le DR1. Pour convertir un entier en binaire, le décomposer en puissances de deux puis écrire les dix bits, y compris les zéros éventuels à gauche.

#### Solution

Un mot de 10 bits offre $2^{10}$ codes. Ils vont de 0, associé à 0 V, à 1023, associé à 5 V. En interpolant entre ces bornes puis en arrondissant à l’entier le plus proche, on utilise

$$
N=\operatorname{arrondi}\!\left(1023\,\frac{U_S}{5\ \mathrm{V}}\right).
$$

À $+15^\circ$, la tension $3{,}33\ \mathrm{V}$ donnée par le DR1 conduit à $681{,}318$ avant arrondi. Pour vérifier le code binaire associé, on décompose l’entier obtenu.

$$
681=2^9+2^7+2^5+2^3+2^0
$$

| Angle de roulis | $U_S$ en V | $N$ en décimal | $N$ sur 10 bits |
| --- | ---: | ---: | --- |
| $+45^\circ$ | 5,00 | 1023 | **1111111111** |
| $+15^\circ$ | 3,33 | 681 | **1010101001** |
| $+12^\circ$ | 3,17 | 649 | 1010001001 |
| $0^\circ$ | 2,50 | 512 | 1000000000 |
| $-12^\circ$ | 1,83 | 374 | 0101110110 |
| $-15^\circ$ | 1,67 | 342 | 0101010110 |
| $-45^\circ$ | 0,00 | 0 | **0000000000** |

Les codes binaires des trois cases ouvertes du DR1 sont en gras. Au milieu de la plage, $511{,}5$ est arrondi à 512. Les tensions arrondies données dans le tableau permettent de retrouver les seuils 681 et 342 imprimés dans le programme.

### Q1.5

> [!INDICATION]
> Calculer l’écart d’angle correspondant à un incrément de $N$. Le comparer à la précision demandée.

#### Solution

Le pas angulaire est l’écart entre les angles associés à deux codes consécutifs. Avec le codage retenu, l’écart de $90^\circ$ entre les deux extrémités de la plage correspond à 1 023 incréments.

$$
q_\theta=\frac{90^\circ}{1023}
$$

$$
\boxed{q_\theta\simeq0{,}088^\circ}
$$

Un arrondi au code le plus proche correspond, pour un convertisseur idéal, à une erreur de quantification d’au plus un demi-pas. **La résolution de la numérisation est inférieure à $0{,}1^\circ$.**

### Q1.6

> [!INDICATION]
> Sur chacune des vues de derrière de la figure 3, repérer la chenille située du côté le plus bas du terrain. Associer ensuite le signe du roulis au sous-programme.

#### Solution

Pour $\theta_R>0$, le profil du terrain monte de gauche à droite dans la vue de derrière. Le véhicule doit tourner à gauche pour diriger son avant vers l’aval. Le programme principal appelle **SP1 pour tourner à gauche** lorsque le seuil de $+15^\circ$ est franchi.

Pour $\theta_R<0$, le côté droit est en aval. Le programme appelle **SP2 pour tourner à droite** lorsque l’angle devient inférieur à $-15^\circ$.

### Q1.7

> [!INDICATION]
> Dans le programme principal, faire correspondre chaque test du DR1 à un appel de sous-programme. Dans SP1, identifier d’abord l’état du capteur qui impose de poursuivre la descente.

> [!INDICATION]
> Pour choisir le signe des deux commandes, se placer derrière le véhicule pendant le pivotement vers l’aval. Utiliser ensuite le code du seuil de fin dans le tableau de Q1.4.

#### Solution

Le code augmente avec l’angle. Le premier test repère le dévers positif excessif et le second le dévers négatif excessif. Le programme principal est exécuté toutes les 5 s.

```text
Début
    Lecture de N
    Si N > 681
        Alors exécuter SP1
    Sinon Si N < 342
        Alors exécuter SP2
    Fin Si
Fin
```

SP1 verrouille les commandes par la valeur 1. La valeur 0 de `Pos_Turbine_Bas` signifie que la descente doit se poursuivre. Une fois la turbine en bas, l’avant du véhicule doit pivoter à gauche. La chenille gauche recule pendant que la droite avance. Le seuil de retour est $+12^\circ$, soit $N=649$ dans le DR1. Le test de fin est donc $N\leq649$.

```text
Début SP1
    Com_Opérateur [1]
    Lecture « Pos_Turbine_Bas »
    Tant que Pos_Turbine_Bas = 0
        Faire Turbine [-1]
        Lecture « Pos_Turbine_Bas »
    Fin Tant que
    Répéter
        Chenille_Gauche [-1]
        Chenille_Droite [+1]
        Lecture de N
    Jusqu’à N ≤ 649
    Chenille_Gauche [0]
    Chenille_Droite [0]
    Com_Opérateur [0]
Fin
```

> [!METHODE]
> Deux seuils différents créent une hystérésis. L’écart entre le déclenchement et la fin de la manœuvre laisse au véhicule le temps de réduire le dévers avant que l’opérateur reprenne la commande. Chaque boucle actualise la mesure qui commande sa sortie.

## Sous-partie 2 — Comment assurer l’élévation de la turbine ?

Les positions du bras inférieur se déduisent de sa liaison au châssis. La course obtenue sur le DR2 et la puissance calculée à partir de l’effort et de la vitesse simulés permettent de vérifier le dimensionnement des vérins.

### Q1.8

> [!INDICATION]
> Repérer sur le DR2 le centre de la liaison entre 04 et 01. Utiliser la distance constante de ce centre au point $I$.

#### Solution

Le bras inférieur 04 est articulé sur le châssis 01 par une liaison pivot de centre $B$, d’axe perpendiculaire au plan du dessin. Le point $B$ est fixe par rapport au châssis. Le bras a donc **un mouvement de rotation autour de $(B,\vec z)$**.

Au cours de cette rotation, la distance $BI$ reste constante. **La trajectoire de $I$ est un arc de cercle de centre $B$ et de rayon $BI$**, dans le plan du dessin.

### Q1.9

> [!INDICATION]
> Le DR2 donne $H'$ et le centre de rotation $B$. Chercher deux distances qui restent constantes parce que $B$, $H$ et $I$ sont des points du même bras.

> [!INDICATION]
> Tracer les deux arcs au compas. Si les arcs se coupent deux fois, conserver l’orientation du triangle $BHI$.

#### Solution

Reporter sur le DR2 les deux longueurs relevées en position basse.

1. Tracer l’arc de centre $B$ et de rayon $BI$. C’est la trajectoire du point $I$ pendant la rotation de 04.
2. Tracer l’arc de centre $H'$ et de rayon $HI$. La distance entre les points $H$ et $I$ du bras rigide se conserve.
3. Choisir l’intersection située du même côté de la droite orientée $BH'$ que $I$ par rapport à la droite orientée $BH$. Le triangle de position haute garde l’orientation du triangle de position basse.

**On obtient $I'$**. Sur le DR2 à sa taille d’origine, le point se situe environ 31 mm à droite et 38 mm au-dessus de $B$. Une autre construction consiste à reporter sur le rayon $BI$ la même rotation que celle qui transforme $\overrightarrow{BH}$ en $\overrightarrow{BH'}$.

### Q1.10

> [!INDICATION]
> Dans chaque configuration, relever la longueur du vérin entre les centres de ses deux pivots. Appliquer l’échelle à la variation de cette longueur.

#### Solution

Le corps du vérin pivote en $C$, point fixe sur le châssis. L’autre centre est $I$ en position basse et $I'$ en position haute. La course est la variation de longueur entre ces deux positions. À l’échelle $1:20$, 1 mm sur le document représente 20 mm réels.

$$
c=20\,(CI'-CI)_{\text{sur le DR2}}
$$

Les mesures sur le document sont proches de 37,3 mm pour $CI$ et de 61,5 mm pour $CI'$. Le vérin s’allonge donc d’environ 24 mm sur le dessin.

$$
\boxed{c\simeq480\ \mathrm{mm}}
$$

> [!PIEGE]
> Mesurer les deux longueurs depuis $C$. La longueur du segment $II'$ est celle de la corde entre deux points de la trajectoire circulaire.

### Q1.11

> [!INDICATION]
> Pour chacun des six pivots, relever les deux solides connectés dans la figure 10. Retrouver la paire correspondante sur la figure 9 ou sur le DR2.

#### Solution

Le repérage part du châssis 01 pour distinguer les trois pivots fixes $A$, $B$ et $C$. Les trois autres sont aux extrémités opposées du vérin et des deux bras.

| Point du modèle | Solides connectés par le pivot | Centre |
| --- | --- | --- |
| 1 | Châssis 01 et corps de vérin 07a | **C** |
| 2 | Tige de vérin 07b et bras inférieur 04 | **I** |
| 3 | Châssis 01 et bras inférieur 04 | **B** |
| 4 | Bras inférieur 04 et groupe de la turbine | **H** |
| 5 | Châssis 01 et bras supérieur 03 | **A** |
| 6 | Bras supérieur 03 et groupe de la turbine | **F** |

### Q1.12

> [!INDICATION]
> Suivre le signal partant du port de position de la liaison pilotée. Quelle grandeur obtient-on en le dérivant par rapport au temps ?

#### Solution

D’après les figures 10 et 11, le signal d’entrée du bloc « Derivative » est **la position relative $p_z$ de la tige par rapport au corps**, mesurée en mètres le long de l’axe de la liaison. Le bloc calcule sa dérivée temporelle.

$$
v_z=\frac{\mathrm{d}p_z}{\mathrm{d}t}
$$

**Scope4 affiche la vitesse relative de translation de la tige, en $\mathrm{m\,s^{-1}}$.** Scope3 reçoit l’autre sortie renseignant l’effort en newtons.

### Q1.13

> [!INDICATION]
> Choisir un instant où les courbes sont stabilisées. Associer chaque courbe à son axe vertical à l’aide de la légende et des unités.

> [!INDICATION]
> Utiliser le produit de l’effort par le flux pour le mouvement de translation de la tige.

#### Solution

À environ 1 s, les deux courbes de la figure 12 sont sur leur plateau. La courbe en pointillés donne la vitesse sur l’axe de droite, à mi-chemin entre $0{,}10$ et $0{,}20\ \mathrm{m\,s^{-1}}$. La courbe pleine se lit sur l’axe de gauche, à mi-chemin entre $7\,500$ et $10\,000\ \mathrm{N}$.

$$
V\simeq0{,}15\ \mathrm{m\,s^{-1}}
$$

$$
F\simeq8\,750\ \mathrm{N}
$$

L’effort développé est dans le sens du mouvement de la tige. La puissance mécanique délivrée par un vérin vaut

$$
P=FV.
$$

$$
\boxed{P\simeq1{,}31\ \mathrm{kW}}
$$

> [!PIEGE]
> Le pic d’effort initial appartient au démarrage. Pour une puissance à un instant donné, prendre l’effort et la vitesse au même instant.

### Q1.14

> [!INDICATION]
> Comparer séparément la course et la puissance obtenues aux deux caractéristiques annoncées. Identifier à combien de vérins s’applique chaque valeur de puissance.

#### Solution

La course mesurée est d’environ 480 mm. La limite de 500 mm laisse une marge d’environ 20 mm à la lecture du DR2. La puissance requise en régime permanent pour un vérin est d’environ 1,31 kW, contre 1,50 kW de puissance nominale par vérin. Le modèle utilise un vérin par symétrie du mécanisme.

**Les vérins conviennent selon les critères de course et de puissance en régime permanent.**

## Sous-partie 3 — L’autonomie du système est-elle assurée ?

Le cas étudié combine propulsion en montée, rotation de la turbine et mouvements de ses vérins. Pour dimensionner le moteur diesel, il faut remonter des puissances utiles vers la pompe, puis distinguer la puissance disponible de la quantité de carburant.

### Q1.15

> [!INDICATION]
> Pour chaque liaison du DR3, identifier d’abord la forme d’énergie transportée. Dans chaque paire effort-flux, le produit des deux grandeurs doit s’exprimer en watts.

#### Solution

La pression et le débit renseignent une liaison hydraulique. En mécanique, une translation est décrite par une force et une vitesse linéaire, une rotation par un couple et une vitesse angulaire. Les produits $pQ$, $Fv$ et $C\omega$ ont la dimension d’une puissance.

| Lien du DR3 | Effort | Flux |
| --- | --- | --- |
| Alimentation hydraulique des actionneurs | Pression $p$ en Pa | Débit volumique $Q$ en $\mathrm{m^3\,s^{-1}}$ |
| Vérins d’élévation vers le mécanisme de la turbine | **Force $F$ en N** | **Vitesse linéaire $v$ en $\mathrm{m\,s^{-1}}$** |
| Vérins d’inclinaison vers le mécanisme de la turbine | **Force $F$ en N** | **Vitesse linéaire $v$ en $\mathrm{m\,s^{-1}}$** |
| Moteur hydraulique vers la turbine | **Couple $C$ en $\mathrm{N\,m}$** | **Vitesse angulaire $\omega$ en $\mathrm{rad\,s^{-1}}$** |
| Chaque moteur de propulsion vers sa chenille | Couple $C$ en $\mathrm{N\,m}$ | Vitesse angulaire $\omega$ en $\mathrm{rad\,s^{-1}}$ |
| Sortie de chaque chenille | **Force tangentielle de propulsion $T_{\mathrm{g}}$ ou $T_{\mathrm{d}}$ en N** | **Vitesse d’avance $V$ en $\mathrm{m\,s^{-1}}$** |

Les paires en gras correspondent aux cadres à remplir sur le DR3.

### Q1.16

> [!INDICATION]
> Déterminer l’accélération du véhicule en montée rectiligne à vitesse constante. Projeter le poids et les deux composantes de la réaction du sol sur l’axe de la pente.

> [!INDICATION]
> La puissance utile à l’avancement s’obtient avec la vitesse exprimée en unités SI.

#### Solution

Le véhicule se déplace à vitesse constante en ligne droite. Son accélération est nulle. Dans la figure 13, l’axe $\vec{x}_1$ est orienté vers le haut de la pente. La composante normale est perpendiculaire à cet axe. Les efforts des chenilles gauche et droite s’additionnent sur cet axe, ce qui donne $T=T_{\mathrm{g}}+T_{\mathrm{d}}$. Le poids contribue par $-mg\sin\alpha$.

$$
T-mg\sin\alpha=0
$$

$$
T=mg\sin\alpha
$$

$$
\boxed{T\simeq1{,}31\times10^4\ \mathrm{N}}
$$

La vitesse d’avance de $3{,}6\ \mathrm{km\,h^{-1}}$ correspond à $1{,}0\ \mathrm{m\,s^{-1}}$. La puissance utile pour monter à cette vitesse est

$$
P_{\text{motrice}}=TV.
$$

$$
\boxed{P_{\text{motrice}}\simeq13\ \mathrm{kW}}
$$

On retrouve ce résultat en calculant la variation d’énergie potentielle de pesanteur par unité de temps. À vitesse constante, la vitesse verticale vaut $V\sin\alpha$.

### Q1.17

> [!INDICATION]
> Remonter à l’entrée hydraulique d’une branche de propulsion à partir de sa puissance utile. Les deux branches ayant les mêmes rendements, appliquer ensuite ce raisonnement à leur somme.

#### Solution

Dans chaque branche, le moteur hydraulique entraîne la chenille. Le rendement de l’ensemble est le produit des rendements des deux blocs en série.

$$
\eta_{\text{branche}}=\eta_{\text{moteur}}\eta_{\text{chenille}}
$$

$$
\eta_{\text{branche}}=0{,}76
$$

Chaque branche fournit la même fraction de sa puissance d’entrée. En additionnant les puissances droite et gauche, on peut donc appliquer ce rendement à la puissance motrice totale.

$$
P_{\text{hydrau-motrice}}=\frac{P_{\text{motrice}}}{\eta_{\text{branche}}}
$$

$$
\boxed{P_{\text{hydrau-motrice}}\simeq17{,}2\ \mathrm{kW}}
$$

Ce résultat correspond aux 17 kW arrondis de la figure 14.

### Q1.18

> [!INDICATION]
> Convertir la fréquence de rotation en radians par seconde. Calculer la puissance à l’arbre, puis remonter à l’entrée hydraulique avec le rendement.

#### Solution

Un tour correspond à $2\pi$ radians et une minute à 60 s. La vitesse angulaire de la turbine vaut

$$
\omega_{\text{turbine}}=\frac{2\pi N_{\text{turbine}}}{60}.
$$

À $2\,000\ \mathrm{tr\,min^{-1}}$, elle vaut environ $209\ \mathrm{rad\,s^{-1}}$. Le couple fourni par le moteur est de $77\ \mathrm{N\,m}$.

$$
P_{\text{moteur-turbine}}=C_{\text{moteur-turbine}}\,\omega_{\text{turbine}}
$$

$$
\boxed{P_{\text{moteur-turbine}}\simeq16{,}1\ \mathrm{kW}}
$$

Le DR3 donne un rendement de $0{,}80$ pour le moteur hydraulique qui entraîne la turbine. La puissance à son entrée doit compenser ses pertes.

$$
P_{\text{hydrau-turbine}}=\frac{P_{\text{moteur-turbine}}}{\eta_{\text{moteur}}}
$$

$$
\boxed{P_{\text{hydrau-turbine}}\simeq20{,}2\ \mathrm{kW}}
$$

### Q1.19

> [!INDICATION]
> Faire le bilan des puissances en sortie de la pompe. Utiliser le rendement de la pompe pour calculer la puissance fournie par le diesel.

#### Solution

La pompe alimente simultanément quatre fonctions. On additionne les puissances hydrauliques de la figure 14.

$$
P_{\text{sortie pompe}}=(17+20+2{,}7+1{,}5)\,\mathrm{kW}
$$

$$
P_{\text{sortie pompe}}=41{,}2\ \mathrm{kW}
$$

Avec un rendement de $0{,}82$, la puissance demandée à l’arbre du diesel est

$$
P_{\text{moteur-diesel}}=\frac{P_{\text{sortie pompe}}}{\eta_{\text{pompe}}}.
$$

$$
\boxed{P_{\text{moteur-diesel}}\simeq50{,}2\ \mathrm{kW}}
$$

Le moteur peut fournir jusqu’à 53 kW. **Il est correctement dimensionné pour le fonctionnement simultané envisagé**, avec une marge d’environ 2,8 kW.

### Q1.20

> [!INDICATION]
> Convertir la capacité du réservoir en mètres cubes, puis calculer la masse disponible. Chercher le régime correspondant à la puissance maximale et reporter ce régime sur la courbe de consommation.

> [!INDICATION]
> Diviser la masse disponible par la consommation horaire. Pour exprimer le résultat en heures et minutes, multiplier la partie décimale de l’heure par 60.

#### Solution

La capacité de $75\ \mathrm L$ correspond à $0{,}075\ \mathrm{m^3}$. La masse volumique du gazole vaut $840\ \mathrm{kg\,m^{-3}}$.

$$
m_{\text{gazole}}=\rho_{\text{gazole}}V_{\text{réservoir}}
$$

$$
\boxed{m_{\text{gazole}}=63\ \mathrm{kg}}
$$

Sur la figure 15, la puissance maximale de 53 kW correspond à $3\,000\ \mathrm{tr\,min^{-1}}$. Au même régime, on relève une consommation massique d’environ $12\ \mathrm{kg\,h^{-1}}$. L’autonomie est le rapport de la masse embarquée à la masse consommée par heure.

$$
t_{\text{autonomie}}=\frac{m_{\text{gazole}}}{\dot m_{\text{gazole}}}
$$

$$
t_{\text{autonomie}}\simeq5{,}25\ \mathrm h
$$

$0{,}25\ \mathrm h$ correspond à 15 min. **À puissance maximale, le véhicule peut fonctionner environ 5 h 15 min.** Pour atteindre les 7 h annoncées avec le même plein, il faut descendre à une consommation moyenne d’au plus $9\ \mathrm{kg\,h^{-1}}$.

## Partie 2 — Sciences physiques

## Exercice A — Forces aérodynamiques sur un volant de badminton

Les positions successives permettent une estimation expérimentale de la vitesse. La deuxième loi de Newton fournit ensuite une prédiction dans l’hypothèse où seul le poids s’exerce. L’écart entre les deux résultats renseigne sur le rôle de l’air.

### Q1

> [!INDICATION]
> Utiliser un point juste avant $G_4$ et un point juste après. Rapporter la distance entre ces deux positions à leur écart de temps.

> [!INDICATION]
> Mesurer sur la même annexe le segment entre ces points et la barre de 1,0 m. Leur rapport permet de passer de la mesure sur le papier à la distance réelle.

#### Solution

On encadre $G_4$ par $G_3$ et $G_5$ pour estimer la vitesse par un quotient centré. L’écart de temps entre ces deux positions vaut

$$
2\tau=0{,}080\ \mathrm s.
$$

Sur le PDF à sa taille d’origine, la barre d’échelle mesure environ 14,1 mm et $G_3G_5$ environ 20,1 mm. En multipliant leur rapport par 1,0 m, on obtient une distance réelle d’environ 1,43 m.

$$
v_4\simeq\frac{G_3G_5}{2\tau}
$$

$$
\boxed{v_4\simeq18\ \mathrm{m\,s^{-1}}}
$$

> [!METHODE]
> Sur une chronophotographie à intervalles réguliers, la corde reliant les points qui encadrent la position étudiée donne une direction approchée de la tangente. Le quotient de sa longueur par l’intervalle de temps donne alors une estimation locale de la vitesse.

### Q2

> [!INDICATION]
> Construire la flèche à partir du point demandé. Utiliser la corde de Q1 pour sa direction et l’échelle des vitesses pour sa longueur.

#### Solution

La direction approchée de $\vec v_4$ est parallèle à $(G_3G_5)$. Son sens est celui du mouvement, de $G_3$ vers $G_5$. La longueur $L_4$ à tracer correspond à la vitesse mesurée, avec 1,0 cm pour $5{,}0\ \mathrm{m\,s^{-1}}$.

$$
L_4=\frac{v_4}{5{,}0\ \mathrm{m\,s^{-1}}}\times1{,}0\ \mathrm{cm}
$$

**Tracer depuis $G_4$ une flèche d’environ 3,6 cm vers le haut et la droite, parallèle à $(G_3G_5)$.** La barre de 1,0 m a servi à trouver la vitesse en Q1. L’échelle en centimètres par unité de vitesse règle ici la longueur de la flèche.

### Q3

> [!INDICATION]
> Dans l’hypothèse étudiée, faire le bilan des forces. Projeter la deuxième loi de Newton sur les axes horizontal et vertical ascendant.

> [!INDICATION]
> Pour obtenir les composantes de la vitesse, intégrer celles de l’accélération. Déterminer les constantes avec les projections de la vitesse initiale.

#### Solution

Dans le référentiel terrestre supposé galiléen, le volant a pour seule force son poids. En notant $\vec e_y$ le vecteur unitaire vers le haut, la deuxième loi de Newton s’écrit

$$
m\frac{\mathrm{d}\vec v}{\mathrm{d}t}=-mg\,\vec e_y.
$$

En divisant par $m$, on obtient une accélération horizontale nulle et une accélération verticale de $-g$. La composante horizontale de la vitesse se conserve. La composante verticale de la vitesse diminue de $gt$.

Les composantes initiales valent $v_0\cos\theta_0$ sur l’axe horizontal et $v_0\sin\theta_0$ sur l’axe vertical. En tenant compte de leur évolution, on trouve

$$
\boxed{v_x(t)=v_0\cos\theta_0}
$$

$$
\boxed{v_y(t)=v_0\sin\theta_0-gt}
$$

### Q4

> [!INDICATION]
> Évaluer les projections initiales pour $\theta_0=60^\circ$. Ajouter à la composante verticale la variation de vitesse acquise pendant $0{,}160\ \mathrm{s}$.

#### Solution

La composante horizontale est constante. On multiplie la vitesse initiale par $\cos 60^\circ$, qui vaut 0,5.

$$
\boxed{v_x=20\ \mathrm{m\,s^{-1}}}
$$

Initialement, la composante verticale vaut environ $34{,}64\ \mathrm{m\,s^{-1}}$. Entre le départ et $t=0{,}160\ \mathrm{s}$, la pesanteur la réduit d’environ $1{,}57\ \mathrm{m\,s^{-1}}$.

$$
\boxed{v_y\simeq33{,}1\ \mathrm{m\,s^{-1}}}
$$

### Q5

> [!INDICATION]
> Utiliser les deux composantes de la vitesse pour obtenir sa norme. Comparer les deux vitesses à la même date.

#### Solution

Les axes du repère sont orthogonaux, donc

$$
v_{\text{modèle}}=\sqrt{v_x^2+v_y^2}.
$$

$$
\boxed{v_{\text{modèle}}\simeq39\ \mathrm{m\,s^{-1}}}
$$

L’expérience donne environ $18\ \mathrm{m\,s^{-1}}$ au même instant. Le modèle prévoit une vitesse plus de deux fois supérieure à la mesure. **Un modèle du mouvement doit inclure l’action de l’air** pour rendre compte de ce ralentissement.

### Q6

> [!INDICATION]
> Lire le signe de la force dans l’expression vectorielle de la traînée. Utiliser les deux positions qui encadrent $G_1$ pour orienter la vitesse locale.

#### Solution

La norme $v$ et le coefficient $k$ sont positifs au point étudié. Le signe moins dans $\vec F_D=-k\,v\,\vec v$ indique que la traînée s’oppose au mouvement. La vitesse est tangente à la trajectoire en $G_1$, dirigée vers le haut et la droite comme $\overrightarrow{G_0G_2}$.

**Tracer en $G_1$ une flèche parallèle à $(G_0G_2)$, vers le bas et la gauche, dans le sens de $G_2$ vers $G_0$.** La longueur est libre dans cette question.

### Q7

> [!INDICATION]
> Prendre la norme de la force de traînée. Comparer les deux forces en newtons après avoir converti la masse du volant en kilogrammes.

#### Solution

L’expression vectorielle contient un facteur $v$ et un vecteur de norme $v$. Pour $v_0=40\ \mathrm{m\,s^{-1}}$, la norme de la traînée est donc

$$
F_D=kv_0^2
$$

$$
F_D\simeq2{,}2\ \mathrm N.
$$

La masse est de $5{,}3\times10^{-3}\ \mathrm{kg}$. On calcule la norme du poids à partir de $P=mg$.

$$
P\simeq5{,}2\times10^{-2}\ \mathrm N
$$

$$
\frac{F_D}{P}\simeq43
$$

**Au lancement, la traînée domine largement le poids.** Comme elle dépend du carré de la vitesse, cette comparaison correspond à la vitesse initiale.

### Q8

> [!INDICATION]
> Sur la figure 2, comparer les abscisses des deux volants à une même hauteur pendant la descente. Relier l’écart à l’effet de la traînée sur la vitesse horizontale.

#### Solution

Les deux volants atteignent des hauteurs maximales voisines. À la descente, la courbe du volant en plastique reste à droite de celle du volant en plume. Le volant en plastique parcourt donc une plus grande distance horizontale avant de revenir à la hauteur du lancement.

Une traînée plus forte freinerait plus rapidement le mouvement horizontal pour une même masse. **Le graphique suggère une traînée plus faible pour le volant en plastique**, pour des masses et des vitesses comparables. On interprète ici une tendance qualitative de la trajectoire.

## Exercice B — Étude thermique d’un méthanier

La différence de température crée un transfert thermique vers le GNL. L’énergie reçue pendant une journée est ensuite reliée à la masse vaporisée, au volume liquide correspondant et au coefficient BOR.

### Q1

> [!INDICATION]
> Comparer les températures des deux extrémités du modèle. Rappeler le sens spontané d’un transfert thermique.

#### Solution

La température extérieure moyenne pondérée est de $39\,^\circ\mathrm{C}$ et celle du GNL est de $-162\,^\circ\mathrm{C}$. Les deux milieux échangent de l’énergie du plus chaud vers le plus froid. **La flèche de $P_{\mathrm{GNL}}$ va donc de l’extérieur vers les cuves de GNL.**

### Q2

> [!INDICATION]
> Relier la puissance thermique à l’écart de température et à la résistance équivalente. Isoler cette résistance puis convertir la puissance en watts.

#### Solution

Dans le modèle stationnaire, la puissance thermique est proportionnelle à la différence de température. La résistance thermique est le quotient de cette différence par la puissance transférée.

$$
R_{\mathrm{th}}=\frac{T_{\text{env}}-T_{\mathrm{GNL}}}{P_{\mathrm{GNL}}}
$$

L’écart vaut $201\ \mathrm K$. Une différence de température a la même valeur numérique en kelvins et en degrés Celsius. La puissance vaut $4{,}00\times10^5\ \mathrm W$.

$$
\boxed{R_{\mathrm{th}}\simeq5{,}0\times10^{-4}\ \mathrm{K\,W^{-1}}}
$$

### Q3

> [!INDICATION]
> Pour mesurer la part de la coque externe dans l’ensemble, diviser sa résistance thermique par celle trouvée à la question précédente.

#### Solution

La coque externe a pour résistance thermique $1{,}4\times10^{-7}\ \mathrm{K\,W^{-1}}$. Cette valeur est cohérente avec la formule d’une paroi homogène, avec son épaisseur en mètres et la conductivité de l’acier.

$$
R_{\mathrm{ce}}=\frac{e_{\mathrm{ce}}}{S_{\mathrm{GNL}}\lambda_{\mathrm{ce}}}
$$

$$
\frac{R_{\mathrm{ce}}}{R_{\mathrm{th}}}\simeq2{,}8\times10^{-4}
$$

La coque externe contribue ainsi à environ 0,028 % de la résistance thermique totale. **Sa résistance est environ 3 600 fois plus faible que celle de l’ensemble des parois.**

### Q4

> [!INDICATION]
> Repérer sur le modèle où se trouvent les coefficients $h$ et où se trouvent les coefficients $\lambda$. Les premiers concernent des surfaces d’échange et les seconds des matériaux traversés.

#### Solution

Les coefficients $h$ représentent **la convection**, c’est-à-dire l’échange thermique entre une paroi et un fluide, associé au mouvement du fluide. Les conductivités $\lambda$ représentent **la conduction**, c’est-à-dire le transfert de chaleur à l’intérieur d’un matériau, ici l’acier ou l’isolant.

### Q5

> [!INDICATION]
> Le watt est un joule par seconde. Convertir une journée en secondes avant de calculer l’énergie reçue.

#### Solution

Pour une puissance constante, l’énergie transférée pendant la durée $\Delta t$ est

$$
Q_{\mathrm{GNL}}=P_{\mathrm{GNL}}\,\Delta t.
$$

Une journée dure $24\times3\,600$ secondes. La puissance reçue par le GNL est de $4{,}00\times10^5\ \mathrm W$.

$$
\boxed{Q_{\mathrm{GNL}}\simeq3{,}46\times10^{10}\ \mathrm J}
$$

### Q6

> [!INDICATION]
> À partir de l’énergie reçue et de l’énergie nécessaire pour vaporiser un kilogramme, calculer la masse vaporisée. Relier cette masse à son volume à l’état liquide.

#### Solution

Toute l’énergie reçue sert à la vaporisation dans le modèle. L’énergie massique de vaporisation doit être exprimée en joules par kilogramme.

$$
Q_{\mathrm{GNL}}=m_{\text{vap}}\ell_{\text{vap}}
$$

$$
m_{\text{vap}}=\rho V
$$

On combine les deux relations pour obtenir le volume de liquide vaporisé.

$$
V=\frac{Q_{\mathrm{GNL}}}{\rho\ell_{\text{vap}}}
$$

Avec $\rho=430\ \mathrm{kg\,m^{-3}}$ et $\ell_{\text{vap}}=5{,}10\times10^5\ \mathrm{J\,kg^{-1}}$, la valeur calculée est voisine de $158\ \mathrm{m^3}$. **Environ $160\ \mathrm{m^3}$ de GNL liquide se vaporisent par jour.**

### Q7

> [!INDICATION]
> Diviser le volume vaporisé pendant un jour par le volume initial. Exprimer la fraction en pourcentage et relier sa valeur à la qualité de l’isolation.

#### Solution

Le BOR est le rapport du volume vaporisé quotidiennement au volume de GNL initialement embarqué, exprimé en pourcentage.

$$
\mathrm{BOR}=\frac{V}{V_{\mathrm{GNL}}}
$$

$$
\frac{V}{V_{\mathrm{GNL}}}\simeq1{,}33\times10^{-3}
$$

On obtient ce rapport avec $V\simeq160\ \mathrm{m^3}$ et $V_{\mathrm{GNL}}=1{,}2\times10^5\ \mathrm{m^3}$. Sa conversion donne **un BOR d’environ 0,13 % par jour**.

Le LNG Endeavour perd 0,09 % de son volume initial de GNL par jour. Son BOR est plus faible, donc **l’isolation du LNG Endeavour est plus performante selon ce critère.**

## Bilan

- **Stabilité et commande.** Identifier la droite d’action d’une force avant de mesurer son bras de levier. Pour passer d’un angle à un seuil de commande, enchaîner la caractéristique du capteur et l’arrondi au code entier. Vérifier le sens des inégalités et la mise à jour des capteurs dans les boucles.
- **Cinématique et puissance.** Dans un mouvement de rotation plane, les distances au pivot sont invariantes. Pour un vérin, mesurer la variation de l’entraxe de ses pivots. À travers un montage en série, multiplier les rendements. Pour des branches alimentées en parallèle, additionner les puissances demandées.
- **Trajectoires.** Sur une chronophotographie, convertir la distance graphique avant de diviser par le temps. Vérifier séparément le sens et la longueur des vecteurs. Comparer la prédiction du modèle aux mesures au même instant.
- **Thermique.** Enchaîner l’écart de température, la puissance reçue, l’énergie transférée et la masse vaporisée. Le BOR exprime la perte journalière en fraction de la quantité initiale, convertie en pourcentage.
