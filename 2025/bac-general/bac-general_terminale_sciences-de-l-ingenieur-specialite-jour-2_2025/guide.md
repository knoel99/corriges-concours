# Bac général Terminale — Sciences de l'ingénieur (spécialité) — jour 2 2025 · Corrigé guidé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | GPT-6.2 Sol | max · standard | non renseignée | — |
| Révision | GPT-6.3 Astra | max · standard | 12/12/2026 | [voir le diff](https://github.com/knoel99/corriges-concours/commit/8e9e81874b6d61a7e08c131548e9e22b5a99a662#diff-7bcc1517487684b741efe3791a9fe1710e2fa176193e90c38bc3ff213a9bfa4c) |

## Présentation du sujet

Cette épreuve du 18 juin 2025 dure 3 h 30. Les deux parties, chacune sur 20 points, se rédigent sur des copies séparées. Le sujet prévoit 2 h 30 pour les sciences de l’ingénieur et 1 h pour les sciences physiques. Les documents réponses DR1 et DR2 sont à rendre avec la première copie.

- En sciences de l’ingénieur, on étudie le fauteuil roulant motorisé Solo+. Les six premières questions mobilisent les conversions d’énergie et une lecture graphique. Les six suivantes relient la statique dans une pente, la cinématique des roues et le choix du moteur. Les six dernières suivent la température de la batterie depuis le capteur jusqu’au message d’alerte.
- L’exercice A de sciences physiques traite de deux atténuations acoustiques, par le déluge d’eau et par la distance au pas de tir. L’exercice B fait passer d’un modèle d’orbite à des grandeurs mesurées, puis à un décompte de levers et de couchers de Soleil.

Les bilans énergétiques à puissance constante (Q1.5 et Q1.6), la chaîne d’information (Q1.13), le calcul du niveau sonore (A, Q1) et la lecture du relevé de l’ISS (B, Q6) s’appuient sur des données directes. Gardez du temps pour les changements d’unité et les conclusions sur les exigences. En cas de blocage, essayez une indication avant d’ouvrir la solution.

## Partie 1 — Sciences de l’ingénieur

Le système de propulsion électrique du fauteuil comporte deux roues motrices alimentées par un pack de deux batteries.

## Sous-partie 1 — Validation de l’autonomie du fauteuil

Le rendement d’un moteur est le rapport de la puissance mécanique délivrée à la puissance électrique absorbée. Quand la puissance varie, l’énergie transférée se lit comme une aire en watts-secondes, donc en joules. Une puissance en watts multipliée par une durée en heures fournit une énergie en wattheures.

### Q1.1

> [!INDICATION]
> Suivez les trois flèches qui convergent vers le premier bloc « produit » de la figure 5.

> [!INDICATION]
> Examinez l’unité du paramètre de roulement. Quelle unité obtient-on quand on le multiplie par le poids ?

#### Solution

Le bloc « produit » de la figure 5 multiplie la masse $M$, l’accélération de la pesanteur $g$ et le paramètre de résistance au roulement $f_r$, qui est une longueur.

$$
C_r = M g f_r
$$

Avec $M=200\ \mathrm{kg}$, $g=9{,}81\ \mathrm{m\,s^{-2}}$ et $f_r=0{,}02\ \mathrm{m}$, la valeur du couple résistant est

$$
\boxed{C_r = 39{,}24\ \mathrm{N\,m}}
$$

> [!METHODE]
> Pour obtenir la valeur absolue d’un moment en newtons-mètres, multipliez l’intensité de la force par son bras de levier. Ici, $f_r$ joue ce rôle pour le poids. L’unité du paramètre de roulement permet de le distinguer d’un coefficient sans dimension.

### Q1.2

> [!INDICATION]
> Identifiez le signal situé de part et d’autre de chaque triangle de gain. Le bloc de traînée reçoit deux fois le même signal de vitesse.

> [!INDICATION]
> Pour comprendre le rôle du rayon, comparez les unités des deux grandeurs qui entrent dans le sommateur.

#### Solution

Le gain $K_3$ applique le facteur de la loi de traînée au produit $\rho S C_x$.

$$
\boxed{K_3 = \frac{1}{2}}
$$

Le gain $K_4$ convertit la vitesse indiquée en kilomètres par heure en mètres par seconde. La vitesse convertie alimente deux entrées du bloc « produit », ce qui forme $V^2$.

$$
\boxed{K_4 = \frac{1}{3{,}6}}
$$

Le bloc « rayon roue » multiplie la force de traînée par le rayon $R=0{,}305\ \mathrm{m}$ pour la ramener à un couple résistant équivalent à la roue. Ce couple peut alors s’ajouter au couple de roulement.

$$
\boxed{C_{\mathrm{air}} = R F_{\mathrm{air}}}
$$

> [!METHODE]
> Pour identifier un gain de conversion d’unités, appliquez-le à une valeur simple. Un déplacement d’un mètre par seconde représente 3 600 mètres en une heure, soit 3,6 kilomètres en une heure.

### Q1.3

> [!INDICATION]
> Repérez le pic sur la figure 7. Identifiez si l’axe vertical représente la puissance absorbée ou la puissance délivrée par le moteur.

#### Solution

Le maximum de puissance mécanique de la figure 7 est d’environ $59\ \mathrm{W}$. Avec le rendement $\eta_m=0{,}90$ de la figure 3, la puissance électrique maximale absorbée par un moteur vaut

$$
P_{\mathrm{abs,max}} = \frac{P_{\text{méc,max}}}{\eta_m}
$$

$$
\boxed{P_{\mathrm{abs,max}} \simeq 66\ \mathrm{W}}
$$

> [!PIEGE]
> Les valeurs de la figure 7 sont données pour un moteur. À ce stade, le calcul de puissance absorbée se fait sur le même périmètre. Le rendement inférieur à un impose une puissance absorbée supérieure à la puissance mécanique lue.

### Q1.4

> [!INDICATION]
> Utilisez le profil de vitesse pour délimiter les phases, puis reconnaissez la forme de la surface sous la courbe de puissance sur chacune.

> [!INDICATION]
> Une fois les aires additionnées, appliquez le rendement au total et tenez compte du nombre de moteurs représenté par la courbe.

#### Solution

L’énergie mécanique délivrée par un moteur est l’aire sous sa courbe de puissance. Les figures 6 et 7 séparent le cycle en trois phases. Les hauteurs des triangles et du rectangle lues sur la figure 7 sont d’environ $59\ \mathrm{W}$, $38\ \mathrm{W}$ et $16\ \mathrm{W}$.

| Phase du cycle | Aire sous la courbe | Énergie mécanique délivrée par un moteur |
|---|---|---:|
| Accélération, de 0 à 5 s | Triangle de base 5 s et de hauteur 59 W | $\dfrac{5\times 59}{2}\ \mathrm{J}$, soit environ 148 J |
| Vitesse constante, de 5 à 55 s | Rectangle de base 50 s et de hauteur 38 W | $50\times 38\ \mathrm{J}$, soit environ 1 900 J |
| Décélération, de 55 à 60 s | Triangle de base 5 s et de hauteur 16 W | $\dfrac{5\times 16}{2}\ \mathrm{J}$, soit environ 40 J |

La somme donne environ $2\,088\ \mathrm{J}$ pour un moteur. Pour les deux moteurs, l’énergie électrique absorbée est

$$
E_{\mathrm{abs}} = \frac{2E_{\text{méc}}}{\eta_m}
$$

Cela représente environ $4\,639\ \mathrm{J}$. En utilisant $1\ \mathrm{W\,h}=3\,600\ \mathrm{J}$, on obtient

$$
\boxed{E_{\mathrm{abs}} \simeq 1{,}29\ \mathrm{W\,h}}
$$

> [!METHODE]
> Un saut vertical de puissance occupe une durée nulle et apporte donc une aire nulle. La décélération contribue positivement au bilan puisque la courbe de puissance reste au-dessus de l’axe du temps. Les lectures approchées du palier influent davantage sur l’énergie que celles du pic, car le palier dure 50 secondes.

### Q1.5

> [!INDICATION]
> Divisez la distance du trajet par la vitesse en conservant les kilomètres. Utilisez ensuite la puissance constante pour calculer l’énergie.

#### Solution

Le trajet a une longueur $d=15\ \mathrm{km}$ et s’effectue à la vitesse constante $v=6\ \mathrm{km\,h^{-1}}$.

$$
t = \frac{d}{v}
$$

$$
\boxed{t = 2{,}5\ \mathrm{h}}
$$

Avec une puissance absorbée totale de $200\ \mathrm{W}$, on trouve

$$
E_{\mathrm{trajet}} = P_{\mathrm{abs,tot}}\,t
$$

$$
\boxed{E_{\mathrm{trajet}} = 500\ \mathrm{W\,h}}
$$

> [!PIEGE]
> Les 200 W désignent déjà la puissance absorbée par les deux moteurs. La durée trouvée est en heures, ce qui donne des wattheures directement.

### Q1.6

> [!INDICATION]
> Repérez la tension et la capacité d’une batterie sur la figure 3. Quel produit permet de passer des ampères-heures aux wattheures ?

#### Solution

La figure 3 donne la tension nominale $U=28{,}8\ \mathrm{V}$ et la capacité $Q_{\mathrm{bat}}=16\ \mathrm{A\,h}$ pour chacune des deux batteries. Leurs énergies nominales s’ajoutent.

$$
E_{\mathrm{pack}} = 2UQ_{\mathrm{bat}}
$$

$$
E_{\mathrm{pack}} = 921{,}6\ \mathrm{W\,h}
$$

Cette énergie dépasse les $500\ \mathrm{W\,h}$ nécessaires. **Le critère d’autonomie de 15 km de l’exigence 1.4 est satisfait dans les conditions du modèle.**

> [!METHODE]
> La capacité en ampères-heures représente une quantité de charge électrique. La tension nominale donne l’énergie par quantité de charge. On additionne ensuite les énergies des deux batteries pour calculer le stock du pack, quelle que soit la disposition électrique de celles-ci.

## Sous-partie 2 — Validation des motoréducteurs

La projection du bilan des forces suivant la pente donne l’effort de traction. Pour remonter de la roue au moteur, on utilise à la fois le rapport des vitesses et le rendement de transmission. En rotation, la puissance mécanique est le produit du couple par la vitesse angulaire exprimée en radians par seconde.

### Q1.7

> [!INDICATION]
> Identifiez l’élément qui fait passer la chaîne d’une puissance électrique à une puissance mécanique. Repérez les éléments qui alimentent cette conversion et qui transmettent ensuite le mouvement.

#### Solution

Sur le DR1, inscrire **pack de deux batteries** sous « Alimenter », **moteur électrique** sous « Convertir » et **réducteur** sous « Transmettre ». Le variateur distribue la puissance électrique et la roue agit sur le sol.

| Liaison de la chaîne de puissance | Grandeur d’effort | Grandeur de flux |
|---|---|---|
| Batteries → variateur | Tension $U$ (V) | Intensité $I$ (A) |
| Variateur → moteur | Tension $U_m$ (V) | Intensité $I_m$ (A) |
| Moteur → réducteur | Couple $C_m$ (N·m) | Vitesse angulaire $\omega_m$ (rad·s⁻¹) |
| Réducteur → roue | Couple $C_{\mathrm{roue}}$ (N·m) | Vitesse angulaire $\omega_{\mathrm{roue}}$ (rad·s⁻¹) |

> [!METHODE]
> Le produit de la grandeur d’effort par la grandeur de flux donne la puissance transférée. Avant la conversion, ce sont des grandeurs électriques. Pour les arbres qui tournent en sortie du moteur et du réducteur, ce sont des grandeurs mécaniques de rotation.

### Q1.8

> [!INDICATION]
> Orientez les axes suivant la pente et sa normale. Pour chaque flèche de la figure 8, projetez son sens sur chacun des deux axes.

> [!INDICATION]
> Pour le poids, utilisez le fait que l’angle entre la verticale descendante et la normale vers le sol vaut l’angle de pente.

#### Solution

L’axe $\vec x$ monte la pente et l’axe $\vec y$ est normal au sol, dirigé vers l’extérieur. Dans la base $(\vec x,\vec y)$, la figure 8 donne une réaction purement normale en $A$ et une réaction oblique en $B$, dont la composante tangentielle est dirigée vers le haut de la pente.

$$
\vec A_{\mathrm{sol}\to\mathrm{roues}} = \begin{pmatrix}0\\N_A\end{pmatrix}
$$

$$
\vec B_{\mathrm{sol}\to\mathrm{roues}} = \begin{pmatrix}T_B\\N_B\end{pmatrix}
$$

Le poids, vertical et dirigé vers le bas, a deux composantes négatives.

$$
\vec P = \begin{pmatrix}-Mg\sin\alpha\\-Mg\cos\alpha\end{pmatrix}
$$

> [!PIEGE]
> L’angle $\varphi$ de la figure situe la réaction en $B$. L’angle $\alpha$ situe la pente et intervient dans la projection du poids. À pente nulle, cette projection doit donner une composante tangentielle nulle et une composante normale égale au poids en valeur absolue.

### Q1.9

> [!INDICATION]
> À vitesse constante, quelle valeur prend l’accélération ? Repérez les forces qui ont une composante selon l’axe de la pente.

#### Solution

La translation est à vitesse constante dans le référentiel galiléen. La somme des forces extérieures est donc nulle. Sa projection sur $\vec x$ donne

$$
T_B-Mg\sin\alpha = 0
$$

$$
T_B = Mg\sin\alpha
$$

Pour $M=200\ \mathrm{kg}$, $g=9{,}81\ \mathrm{m\,s^{-2}}$ et $\alpha=11{,}31^\circ$, on obtient

$$
\boxed{T_B \simeq 385\ \mathrm{N}}
$$

> [!METHODE]
> Une pente de 20 % correspond à 20 m de dénivelé pour 100 m parcourus à l’horizontale. Cette donnée fixe la tangente de l’angle. On utilise ensuite le sinus de cet angle pour la composante du poids parallèle à la pente.

### Q1.10

> [!INDICATION]
> Ramenez l’effort tangentiel à une roue et passez de la force au couple à l’aide du rayon.

> [!INDICATION]
> Reliez ensuite la puissance à la roue à celle de sortie d’un moteur. Éliminez les vitesses grâce au rapport de réduction.

#### Solution

Par symétrie, chaque roue motrice reprend la moitié de $T_B$. Le couple à fournir à une roue de rayon $R=0{,}305\ \mathrm{m}$ vaut

$$
C_{\mathrm{roue}} = \frac{T_B R}{2}
$$

$$
C_{\mathrm{roue}} \simeq 58{,}7\ \mathrm{N\,m}
$$

Le rapport de vitesse du réducteur est $r_{\mathrm{red}}=\omega_{\mathrm{roue}}/\omega_m$. En écrivant que la puissance de sortie du réducteur est égale à sa puissance d’entrée multipliée par son rendement, on a

$$
C_{\mathrm{roue}}\omega_{\mathrm{roue}} = \eta_{\mathrm{red}}C_m\omega_m
$$

$$
C_m = \frac{r_{\mathrm{red}}C_{\mathrm{roue}}}{\eta_{\mathrm{red}}}
$$

Avec $r_{\mathrm{red}}=1/30$ et $\eta_{\mathrm{red}}=0{,}95$, le couple demandé en sortie d’un moteur est

$$
\boxed{C_m \simeq 2{,}06\ \mathrm{N\,m}}
$$

> [!METHODE]
> Identifiez les frontières des composants avant d’utiliser un rendement. La sortie du moteur est l’entrée du réducteur. Le rendement utilisé entre cet arbre et la roue est donc le rendement du réducteur.

### Q1.11

> [!INDICATION]
> Convertissez la vitesse de déplacement en mètres par seconde. Écrivez la relation de roulement sans glissement, puis appliquez le rapport du réducteur.

#### Solution

Le roulement sans glissement donne la vitesse angulaire de la roue à partir de la vitesse linéaire $v\simeq 1{,}667\ \mathrm{m\,s^{-1}}$.

$$
\omega_{\mathrm{roue}} = \frac{v}{R}
$$

$$
\boxed{\omega_{\mathrm{roue}} \simeq 5{,}46\ \mathrm{rad\,s^{-1}}}
$$

La sortie du moteur tourne trente fois plus vite que la roue.

$$
\omega_m = \frac{\omega_{\mathrm{roue}}}{r_{\mathrm{red}}}
$$

$$
\boxed{\omega_m \simeq 164\ \mathrm{rad\,s^{-1}}}
$$

$$
n_m = \frac{60\omega_m}{2\pi}
$$

$$
\boxed{n_m \simeq 1\,565\ \mathrm{tr\,min^{-1}}}
$$

> [!PIEGE]
> Pour passer des radians par seconde aux tours par minute, on divise par le nombre de radians d’un tour et on multiplie par le nombre de secondes d’une minute. Gardez aussi la valeur en radians par seconde pour le calcul de puissance.

### Q1.12

> [!INDICATION]
> Calculez la puissance mécanique à partir du couple et de la vitesse sur le même arbre. Comparez ensuite les trois grandeurs à celles du moteur dans la figure 3.

> [!INDICATION]
> Relisez les termes des exigences 1.1 et 1.3. Identifiez ce qu’il faudrait vérifier au moment où le fauteuil commence à avancer.

#### Solution

La puissance mécanique en sortie d’un moteur est

$$
P_m = C_m\omega_m
$$

$$
\boxed{P_m \simeq 338\ \mathrm{W}}
$$

Il faut donc environ **340 W par moteur**. Les besoins à $6\ \mathrm{km\,h^{-1}}$ dans la pente dépassent les valeurs de la figure 3 sur les trois grandeurs.

| Grandeur en sortie d’un moteur | Nécessaire dans la pente à 6 km·h⁻¹ | Indiquée figure 3 |
|---|---:|---:|
| Puissance | 338 W | 300 W (nominale) |
| Couple | 2,06 N·m | 2 N·m |
| Vitesse de rotation | 1 565 tr·min⁻¹ | 1 500 tr·min⁻¹ |

À $1\,500\ \mathrm{tr\,min^{-1}}$ côté moteur, la roue tourne à $50\ \mathrm{tr\,min^{-1}}$. En multipliant sa vitesse angulaire par $R$, puis en convertissant en kilomètres par heure, on obtient **5,75 km·h⁻¹**, valeur compatible à ce point avec le plafond de marche avant de l’exigence 1.1. La vérification du plafond de 3 km·h⁻¹ en marche arrière relève de la commande.

Le couple de 2 N·m est inférieur à celui nécessaire pour équilibrer la composante du poids dans la pente avec le rendement retenu. **Le fonctionnement à 6 km·h⁻¹ dans la pente dépasse le dimensionnement indiqué. La validation du démarrage en côte (exigence 1.3) demande de connaître le couple disponible à faible vitesse.**

> [!METHODE]
> On peut contrôler le résultat en partant de la puissance de traction au sol, $T_Bv$ pour les deux roues. Pour un moteur, la puissance utile en amont du réducteur s’écrit
>
> $$
> P_m = \frac{T_B v}{2\eta_{\mathrm{red}}}
> $$
>
> À l’arrêt, le démarrage dépend du couple disponible et de l’adhérence. La puissance au point de fonctionnement en mouvement renseigne sur la tenue de la vitesse dans la pente.

## Sous-partie 3 — Assurer la sécurité des utilisateurs

Le capteur fait passer la température du domaine physique au domaine électrique. La numérisation associe ensuite une plage de températures à un ensemble fini de codes. Sur le bus I²C, SCL cadence la lecture et SDA porte successivement les champs d’adresse et de données.

### Q1.13

> [!INDICATION]
> Demandez-vous si la grandeur électrique à la sortie de l’élément sensible varie continûment et sous quelle forme un microprocesseur traite une mesure.

#### Solution

Sur le DR2, écrire **analogique** à la sortie du capteur et **numérique** à l’entrée du microprocesseur. Le bloc « Convertir » est un **convertisseur analogique-numérique (CAN)**.

> [!METHODE]
> Le DR2 représente l’acquisition et la conversion comme deux fonctions distinctes. Lorsque la suite du sujet parle du code délivré par le capteur, elle se place à la sortie de la chaîne d’acquisition et de conversion.

### Q1.14

> [!INDICATION]
> Pour chaque bit, comptez les choix possibles. Multipliez les nombres de choix, puis comptez les esclaves représentés sur la figure 10.

#### Solution

Chacun des sept bits d’adresse peut prendre deux valeurs. Le nombre théorique d’adresses est

$$
\boxed{N_{\mathrm{adresses}} = 2^7}
$$

Cela représente **128 adresses théoriques**, soit jusqu’à 128 esclaves si chaque adresse est utilisable et attribuée à un seul esclave. En écartant les deux groupes de huit adresses réservées en I²C (0x00 à 0x07 et 0x78 à 0x7F), il reste **112 adresses ordinaires**. Les quatre capteurs de la figure 10 ont des adresses distinctes, de 0x46 à 0x49. La capacité d’adressage est donc compatible avec le système.

> [!METHODE]
> Les seules données du sujet permettent de compter les combinaisons de sept bits. Le détail des adresses réservées relève du protocole. Pour vérifier la compatibilité du schéma, assurez-vous aussi que chaque capteur possède sa propre adresse.

### Q1.15

> [!INDICATION]
> Dans la zone « Adresse », repérez un point au milieu de chaque plateau haut de SCL et relevez le niveau de SDA à cet instant.

> [!INDICATION]
> Pour convertir en hexadécimal, formez les groupes en partant du bit de droite. Utilisez la figure 10 pour associer l’adresse à son capteur.

#### Solution

Pendant les sept créneaux de SCL du champ « Adresse » de la figure 14, lire SDA de gauche à droite au niveau haut de SCL. On obtient $1001000$ en binaire. En ajoutant un zéro à gauche, les groupes de quatre bits sont $0100$ et $1000$.

$$
\boxed{(1001000)_2 = (48)_{16}}
$$

D’après la figure 10, l’adresse **0x48** est celle du **capteur de température des batteries**.

> [!PIEGE]
> Le bit lecture/écriture et l’acquittement sont placés après le champ d’adresse. Le mot de huit bits qui suit ces champs contient la mesure, à exploiter séparément.

### Q1.16

> [!INDICATION]
> Calculez la largeur totale de la plage. À combien de mots binaires différents peut-on associer des intervalles de température ?

#### Solution

Le mot de huit bits représente $2^8$ codes. Avec un quantum par code, la résolution est le quotient de la largeur de la plage par le nombre de codes.

$$
r = \frac{\theta_{\mathrm{haut}}-\theta_{\mathrm{bas}}}{2^8}
$$

$$
r = \frac{85-(-40)}{256}\ {}^\circ\mathrm{C}
$$

$$
\boxed{r \simeq 0{,}488\ {}^\circ\mathrm{C}}
$$

À $85\ {}^\circ\mathrm{C}$, la loi de codage de l’énoncé donne toutefois $\lfloor 85/r+82\rfloor=256$. Le plus grand code sur huit bits est 255. Le sujet ne précise pas comment le capteur traite ce dépassement.

> [!METHODE]
> Le pas de quantification est ici la largeur d’un intervalle de température représenté par un code. Le décalage de 82 fixe la position des codes sur l’échelle. Il ne change pas la largeur des intervalles.

### Q1.17

> [!INDICATION]
> Additionnez les puissances de deux correspondant aux bits à 1, en comptant à partir de la droite.

> [!INDICATION]
> En inversant le codage, retirez d’abord le décalage. La résolution indique combien de degrés représente un incrément du code.

#### Solution

On additionne les poids des bits à 1 du mot $11010111$.

$$
N = 2^7+2^6+2^4+2^2+2^1+2^0
$$

$$
N = 215
$$

Le code indique une température estimée par inversion de la loi de codage au pas de quantification près.

$$
\theta_{\text{estimée}} = (N-82)r
$$

$$
\boxed{\theta_{\text{estimée}} \simeq 64{,}9\ {}^\circ\mathrm{C}}
$$

**La limite de 50 °C est dépassée. Le pack est en dehors de la plage de fonctionnement de l’exigence 1.5 et le défaut doit être affiché.** L’exigence est donnée dans la figure 4.

> [!METHODE]
> La partie entière signifie que plusieurs températures correspondent à un même code. Pour $N=215$, le bas de l’intervalle vaut $(N-82)r$ et le haut, exclu, vaut $(N-81)r$. La borne basse dépasse déjà 50 °C, ce qui suffit pour conclure.

### Q1.18

> [!INDICATION]
> Appliquez la loi de codage à chaque température seuil. Repérez précisément la portée de la partie entière dans la formule de l’énoncé.

> [!INDICATION]
> Le message d’alerte doit apparaître dès qu’un seul des deux dépassements se produit. Choisissez le connecteur logique qui traduit cette condition.

#### Solution

On applique la partie entière à la valeur décalée par 82, comme dans la loi de codage.

$$
N_{\min} = \left\lfloor \frac{-10}{r}+82\right\rfloor
$$

$$
\boxed{N_{\min} = 61}
$$

$$
N_{\max} = \left\lfloor \frac{50}{r}+82\right\rfloor
$$

$$
\boxed{N_{\max} = 184}
$$

La variable `temp` du DR2 contient le code mesuré. Le test porte sur les deux bornes avec des comparaisons strictes.

```python
def alerte_bat():
    if temp < 61 or temp > 184:
        print("Défaut batterie")
    else:
        print("Pas de défaut batterie")
```

Ce test détecte les dépassements certains. Les températures −10,1 °C et −10 °C donnent le même code 61. De même, 50 °C et 50,1 °C donnent le code 184. Avec le seul code `temp`, il est donc impossible de détecter tous les dépassements sans fausse alerte.

> [!PIEGE]
> Vérifiez quatre cas autour des bornes. Les codes 60 et 185 déclenchent l’alerte, tandis que 61 et 184 sont acceptés par les comparaisons strictes. La quantification associe plusieurs températures à chacun de ces codes seuils.

## Partie 2 — Sciences physiques

Les deux exercices sont indépendants. Les numéros ci-dessous reprennent ceux de chacun d’eux.

## Exercice A — Ariane 6 : un déluge d’eau pour se protéger du bruit

Une intensité s’exprime en watts par mètre carré, tandis qu’un niveau d’intensité sonore compare deux intensités sur une échelle logarithmique. Une atténuation s’obtient en comparant deux niveaux dans des conditions précisées. Le tableau de la figure 2 relie le niveau à la durée d’exposition sans protection.

### Q1

> [!INDICATION]
> Écrivez le rapport entre l’intensité après le déluge et l’intensité de référence sous la forme d’une puissance de dix.

#### Solution

Le niveau d’intensité sonore se calcule à partir de l’intensité après le passage à travers l’eau.

$$
L_{1,\mathrm{avec}} = 10\log_{10}\!\left(\frac{I_{1,\mathrm{avec}}}{I_0}\right)
$$

$$
\frac{I_{1,\mathrm{avec}}}{I_0} = \frac{0{,}10}{1{,}0\times 10^{-12}}
$$

Le rapport vaut $10^{11}$. D’où

$$
\boxed{L_{1,\mathrm{avec}} = 110\ \mathrm{dB}}
$$

> [!METHODE]
> Le logarithme décimal d’une puissance de dix en donne l’exposant. L’argument du logarithme est sans unité puisque les deux intensités sont exprimées dans la même unité.

### Q2

> [!INDICATION]
> Repérez dans la figure 2 le niveau tabulé le plus proche en dessous de la valeur calculée. Lisez la durée qui lui correspond et comparez les niveaux.

#### Solution

La figure 2 indique une durée limite sans protection de 1 min par jour à $107\ \mathrm{dB}$. L’observateur est exposé à un niveau encore supérieur, de $110\ \mathrm{dB}$. **Il encourt donc un risque auditif, même en présence du déluge.** La figure donne un ordre de grandeur de la durée limite, inférieur à une minute à ce niveau.

> [!METHODE]
> Le tableau se lit en associant chaque niveau à un temps d’exposition. Une augmentation du niveau raccourcit la durée d’exposition admissible.

### Q3

> [!INDICATION]
> À la distance fixée, choisissez l’ordre de la soustraction qui fournit l’atténuation positive définie dans le sujet.

#### Solution

À distance fixée, l’atténuation positive due au déluge est la différence entre le niveau initial et le niveau atténué.

$$
A_{\mathrm{avec}} = L_{1,\mathrm{sans}}-L_{1,\mathrm{avec}}
$$

En retranchant $110\ \mathrm{dB}$ à $180\ \mathrm{dB}$, on trouve

$$
\boxed{A_{\mathrm{avec}} = 70\ \mathrm{dB}}
$$

> [!METHODE]
> La différence de deux niveaux en décibels vaut dix fois le logarithme décimal du rapport des intensités. Les 70 dB d’atténuation correspondent à un rapport $I_{1,\mathrm{sans}}/I_{1,\mathrm{avec}}$ de $10^7$.

### Q4

> [!INDICATION]
> En vous éloignant, quel niveau est le plus élevé ? Utilisez cette comparaison pour choisir l’ordre des termes dans la différence de niveaux.

> [!INDICATION]
> Divisez l’atténuation par le coefficient devant le logarithme, puis utilisez la fonction puissance de dix.

#### Solution

Quand on s’éloigne, le niveau diminue. Pour que l’atténuation soit positive comme le prescrit l’énoncé, on écrit $L_{1,\mathrm{sans}}-L_{2,\mathrm{sans}}$ du côté gauche de la loi de distance.

$$
L_{1,\mathrm{sans}}-L_{2,\mathrm{sans}} = 20\log_{10}\!\left(\frac{d_2}{d_1}\right)
$$

Un niveau de $95\ \mathrm{dB}$ correspond à une atténuation de $85\ \mathrm{dB}$ par rapport au niveau à $d_1=1{,}0\ \mathrm{m}$. La distance limite est

$$
d_{\min} = d_1\,10^{(180-95)/20}
$$

$$
\boxed{d_{\min} \simeq 17{,}8\ \mathrm{km}}
$$

**Il faut se tenir à cette distance ou au-delà pour satisfaire le seuil de l’exercice.**

> [!METHODE]
> Le signe se vérifie avec la formule de niveau. Dans ce modèle, doubler la distance divise l’intensité par quatre, donc diminue le niveau d’environ 6 dB. Ce contrôle permet de choisir le signe avant de résoudre une inégalité.

### Q5

> [!INDICATION]
> Comparez la distance de Carapa à la distance limite. Si vous calculez le niveau avec déluge, tenez compte successivement des deux réductions du niveau.

#### Solution

À Carapa, la distance $d_C$ est de $18\ \mathrm{km}$. Sans déluge, le modèle de propagation donne

$$
L_{C,\mathrm{sans}} = L_{1,\mathrm{sans}}-20\log_{10}\!\left(\frac{d_C}{d_1}\right)
$$

$$
L_{C,\mathrm{sans}} \simeq 94{,}9\ \mathrm{dB}
$$

En reportant l’atténuation de $70\ \mathrm{dB}$ due au déluge sur la contribution sonore du lancement, on obtient

$$
L_{C,\mathrm{avec}} = L_{C,\mathrm{sans}}-A_{\mathrm{avec}}
$$

$$
L_{C,\mathrm{avec}} \simeq 24{,}9\ \mathrm{dB}
$$

**La distance suffit tout juste pour respecter le seuil de 95 dB dans ce modèle. Le déluge réduit fortement le bruit du lancement et augmente la marge sous le seuil.**

> [!PIEGE]
> Les 24,9 dB représentent la contribution du lancement dans le modèle à la distance de Carapa. Pour connaître le niveau sonore total sur le site, il faudrait aussi disposer des autres contributions, dont le bruit de fond.

## Exercice B — Position de l’ISS en temps réel

L’étude dynamique est conduite dans le référentiel géocentrique supposé galiléen. Les cartes de la figure 1 sont liées à la surface terrestre. Dans le mouvement circulaire uniforme, la norme de la vitesse est constante et sa direction change, ce qui donne une accélération normale à la trajectoire.

### Q1

> [!INDICATION]
> Placez un centre commun pour la Terre et l’orbite. Sur quel segment peut-on mesurer l’altitude au-dessus de la surface ?

> [!INDICATION]
> En $S$, dessinez la tangente au cercle. Le rayon passant par $S$ fournit la direction perpendiculaire.

#### Solution

On représente la Terre par un cercle de centre $O$ et l’orbite par un cercle concentrique passant par $S$. L’ISS est placée à droite et le mouvement est choisi vers le haut en $S$.

Le rayon $[OS]$ coupe la surface terrestre en $P$. On a $OP=R_T$ et $PS=h$.

```text
                       Orbite                     ↑ u_t
             .-------------------------.          │
        .---'           Terre           '---.     │
     .-'             .---------.             '-.  │
   .'              .'       R_T '.        h     '.│
  |               |       O───────P────←─────←────S
   '.              '.           .'     F    u_n .'
     '-.             '---------'             .-'
        '---.                           .---'
             '-------------------------'
```

Les flèches de $\vec F$ et de $\vec u_n$ partent toutes deux de $S$ et pointent vers le centre de la Terre. La flèche vers le haut en $S$ figure $\vec u_t$, tangent à l’orbite et orienté dans le sens du mouvement.

> [!METHODE]
> Pour orienter une base de Frenet, suivez d’abord le sens du mouvement pour la tangente. La normale pointe vers le centre de courbure, ici le centre de la Terre.

### Q2

> [!INDICATION]
> Dressez le bilan des forces sur l’ISS dans le référentiel choisi. Écrivez la force retenue en veillant à la distance à utiliser dans la loi gravitationnelle.

#### Solution

Dans le référentiel géocentrique supposé galiléen, la seule force sur l’ISS de masse $m$ est l’attraction terrestre. Sa distance au centre de la Terre est $R_T+h$ et le vecteur $\vec u_n$ est dirigé vers ce centre.

$$
\vec F = \frac{G M_T m}{(R_T+h)^2}\,\vec u_n
$$

La deuxième loi de Newton donne

$$
m\vec a = \vec F
$$

D’où le vecteur accélération du point $S$.

$$
\boxed{\vec a = \frac{G M_T}{(R_T+h)^2}\,\vec u_n}
$$

> [!METHODE]
> La masse de l’ISS est un facteur aussi bien dans l’expression de la force que dans le terme inertiel de la deuxième loi de Newton. Après simplification, l’accélération dépend de la Terre et de la position du satellite.

### Q3

> [!INDICATION]
> Quel est le signe du coefficient qui multiplie le vecteur normal dans le résultat de Q2 ? Reportez le sens correspondant sur le schéma.

#### Solution

**L’accélération a pour direction la droite $(OS)$ et pour sens de $S$ vers $O$.**

Sur le rayon du schéma de Q1, la flèche $\vec a$ se superpose à celles de $\vec F$ et de $\vec u_n$.

```text
     R_T         h
  O───────P────←──←──←────S
               F  a u_n
```

> [!PIEGE]
> Le rayon donne la direction de l’accélération. La tangente donne celle de la vitesse. Les deux sont perpendiculaires dans le modèle circulaire uniforme.

### Q4

> [!INDICATION]
> Écrivez l’accélération normale du mouvement circulaire uniforme et comparez-la à celle obtenue grâce à la gravitation.

> [!INDICATION]
> Projetez sur le vecteur unitaire normal. Repérez les facteurs de rayon qui se simplifient avant d’isoler la norme de la vitesse.

#### Solution

Dans le mouvement circulaire uniforme de rayon $R_T+h$, l’accélération est normale à la trajectoire.

$$
\vec a = \frac{v^2}{R_T+h}\,\vec u_n
$$

La projection de cette expression et de celle de Q2 sur $\vec u_n$ donne

$$
\frac{v^2}{R_T+h} = \frac{G M_T}{(R_T+h)^2}
$$

En multipliant par $R_T+h$ puis en prenant la racine positive, on obtient

$$
\boxed{v = \sqrt{\frac{G M_T}{R_T+h}}}
$$

> [!METHODE]
> À masse centrale fixée, le modèle donne une vitesse orbitale plus faible lorsque le rayon de l’orbite augmente. C’est un moyen de contrôler la position de $R_T+h$ dans le résultat.

### Q5

> [!INDICATION]
> Éliminez la racine de la relation précédente avant de regrouper tous les termes connus du même côté.

#### Solution

On élève la relation de Q4 au carré, puis on isole la masse de la Terre.

$$
\boxed{M_T = \frac{v^2(R_T+h)}{G}}
$$

### Q6

> [!INDICATION]
> Convertissez séparément l’altitude et la vitesse du relevé demandé en unités SI. Dans la relation de Q5, quelle grandeur faut-il ajouter au rayon terrestre et laquelle faut-il élever au carré ?

#### Solution

Le relevé de **15 h 15** indique une altitude de **426 km** et une vitesse de **27 560 km·h⁻¹**. En unités SI, $h=4{,}26\times10^5\ \mathrm{m}$ et $v\simeq 7{,}656\times10^3\ \mathrm{m\,s^{-1}}$. On emploie l’expression de Q5 avec les valeurs converties.

$$
M_T \simeq \frac{(27\,560/3{,}6)^2(6{,}37\times10^6+4{,}26\times10^5)}{6{,}67\times10^{-11}}\ \mathrm{kg}
$$

$$
\boxed{M_T \simeq 5{,}97\times10^{24}\ \mathrm{kg}}
$$

Cette estimation coïncide, à la précision demandée, avec la valeur donnée dans l’énoncé.

> [!PIEGE]
> L’altitude s’ajoute au rayon terrestre en mètres. La vitesse intervient au carré, donc une erreur de conversion de km·h⁻¹ en m·s⁻¹ est elle aussi élevée au carré dans le calcul de masse.

### Q7

> [!INDICATION]
> Quelle longueur l’ISS parcourt-elle pendant un tour complet ? Cherchez ensuite deux relevés de la figure 1 séparés d’une durée voisine du résultat.

#### Solution

La durée d’une révolution est la longueur de l’orbite divisée par la vitesse de l’ISS.

$$
T = \frac{2\pi(R_T+h)}{v}
$$

$$
T \simeq 5{,}58\times10^3\ \mathrm{s}
$$

$$
\boxed{T \simeq 93{,}0\ \mathrm{min}}
$$

Les positions des captures de 14 h 45 et de 16 h 15 montrent l’ISS revenue dans une région voisine après 90 min, durée proche de la période calculée. La rotation de la Terre et les quelques minutes d’écart avec une période expliquent que la position sur la carte soit décalée.

> [!METHODE]
> Les relevés sont espacés de 30 min, soit presque un tiers de la durée calculée. Les trois intervalles de la figure 1 couvrent donc presque un tour. Le calcul emploie la vitesse dans le référentiel géocentrique, qui correspond au modèle d’orbite.

### Q8

> [!INDICATION]
> Comptez les passages de la lumière à l’ombre et de l’ombre à la lumière pendant un tour qui traverse l’ombre de la Terre.

> [!INDICATION]
> Divisez la durée d’une journée par la période dans la même unité. Conservez la valeur décimale avant de discuter l’arrondi.

#### Solution

En supposant que l’ISS traverse l’ombre de la Terre à chaque tour, elle observe un coucher en y entrant et un lever en en sortant. Le nombre de tours par jour vaut

$$
N_{\mathrm{tours}} = \frac{24\times 3\,600}{T}
$$

$$
N_{\mathrm{tours}} \simeq 15{,}49
$$

Le nombre total moyen de levers et de couchers par jour vaut $2N_{\mathrm{tours}}\simeq 30{,}98$, soit **31 événements** à l’entier le plus proche.

Pour chaque type de passage pris séparément, la moyenne calculée avec les valeurs de 15 h 15 est juste sous $15{,}5$ et s’arrondit à 15. Les valeurs de 14 h 45 donnent environ $15{,}51$ tours par jour, ce qui s’arrondit à 16. L’affirmation du sujet, **environ 16 levers et autant de couchers par jour**, est donc plausible. Pour obtenir le total, on double la moyenne avant de l’arrondir.

> [!METHODE]
> Le quotient donne une fréquence moyenne par jour. Sur une journée donnée, le nombre entier de passages dépend aussi du moment où l’on commence à compter par rapport à la position de l’ISS sur son orbite.

## Bilan

- Pour un **bilan d’autonomie**, lisez la grandeur portée sur l’axe vertical avant de calculer les aires. Passez de l’énergie mécanique à l’énergie électrique avec le rendement, puis comparez le besoin à l’énergie nominale du pack dans la même unité.
- Pour un **dimensionnement sur une pente**, projetez le poids et identifiez les roues qui entraînent le fauteuil. Suivez ensuite séparément le couple et la vitesse à travers le réducteur. Q1.10 à Q1.12 montrent comment valider un point de fonctionnement et comment formuler le contrôle restant pour le démarrage.
- Pour une **alerte numérique**, séparez le décodage de l’adresse du calcul sur l’octet reçu. Appliquez la loi de codage aux seuils et testez le programme sur les codes situés de part et d’autre des bornes.
- En **acoustique**, fixez le signe de l’atténuation avant d’inverser un logarithme. Comparez le niveau obtenu au seuil et, quand la situation le demande, à la durée d’exposition du document.
- En **mécanique orbitale**, écrivez les deux expressions de l’accélération normale en utilisant le rayon mesuré depuis le centre de la Terre. Conservez assez de chiffres pendant les calculs pour interpréter un résultat qui tombe près d’un seuil d’arrondi.
