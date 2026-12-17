# Bac général Terminale — Sciences de l'ingénieur (spécialité) — jour 2 2025 · Corrigé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | GPT-6.2 Sol | max · standard | non renseignée | — |
| Révision | GPT-6.3 Astra | max · standard | 12/12/2026 | [voir le diff](https://github.com/knoel99/corriges-concours/commit/8e9e81874b6d61a7e08c131548e9e22b5a99a662#diff-919e9cd0e8d4fdd5b187027e575a50cbe04d9cd9ea33e340104c74698af16b5a) |

## Présentation du sujet

L’épreuve du 18 juin 2025 dure 3 h 30. Les deux parties sont à traiter sur des copies séparées et sont chacune notées sur 20. Les documents réponses DR1 et DR2 accompagnent la copie de sciences de l’ingénieur.

- **Sciences de l’ingénieur (2 h 30 indicatives)**. Le système Solo+ motorise un fauteuil roulant manuel. Les 18 questions portent sur l’autonomie, le choix des motoréducteurs et l’alerte de température des batteries.
- **Sciences physiques (1 h indicative)**. L’exercice A comporte cinq questions sur l’atténuation du bruit au décollage d’Ariane 6. L’exercice B comporte huit questions sur la modélisation de l’orbite de l’ISS. Chaque exercice reprend la numérotation à Q1.

## Partie 1 — Sciences de l’ingénieur

Le système de propulsion électrique du fauteuil comporte deux roues motrices alimentées par un pack de deux batteries.

## Sous-partie 1 — Validation de l’autonomie du fauteuil

### Q1.1

#### Solution

Le bloc « produit » de la figure 5 multiplie la masse $M$, l’accélération de la pesanteur $g$ et le paramètre de résistance au roulement $f_r$, qui est une longueur.

$$
C_r = M g f_r
$$

Avec $M=200\ \mathrm{kg}$, $g=9{,}81\ \mathrm{m\,s^{-2}}$ et $f_r=0{,}02\ \mathrm{m}$, la valeur du couple résistant est

$$
\boxed{C_r = 39{,}24\ \mathrm{N\,m}}
$$

### Q1.2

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

### Q1.3

#### Solution

Le maximum de puissance mécanique de la figure 7 est d’environ $59\ \mathrm{W}$. Avec le rendement $\eta_m=0{,}90$ de la figure 3, la puissance électrique maximale absorbée par un moteur vaut

$$
P_{\mathrm{abs,max}} = \frac{P_{\text{méc,max}}}{\eta_m}
$$

$$
\boxed{P_{\mathrm{abs,max}} \simeq 66\ \mathrm{W}}
$$

### Q1.4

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

### Q1.5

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

### Q1.6

#### Solution

La figure 3 donne la tension nominale $U=28{,}8\ \mathrm{V}$ et la capacité $Q_{\mathrm{bat}}=16\ \mathrm{A\,h}$ pour chacune des deux batteries. Leurs énergies nominales s’ajoutent.

$$
E_{\mathrm{pack}} = 2UQ_{\mathrm{bat}}
$$

$$
E_{\mathrm{pack}} = 921{,}6\ \mathrm{W\,h}
$$

Cette énergie dépasse les $500\ \mathrm{W\,h}$ nécessaires. **Le critère d’autonomie de 15 km de l’exigence 1.4 est satisfait dans les conditions du modèle.**

## Sous-partie 2 — Validation des motoréducteurs

### Q1.7

#### Solution

Sur le DR1, inscrire **pack de deux batteries** sous « Alimenter », **moteur électrique** sous « Convertir » et **réducteur** sous « Transmettre ». Le variateur distribue la puissance électrique et la roue agit sur le sol.

| Liaison de la chaîne de puissance | Grandeur d’effort | Grandeur de flux |
|---|---|---|
| Batteries → variateur | Tension $U$ (V) | Intensité $I$ (A) |
| Variateur → moteur | Tension $U_m$ (V) | Intensité $I_m$ (A) |
| Moteur → réducteur | Couple $C_m$ (N·m) | Vitesse angulaire $\omega_m$ (rad·s⁻¹) |
| Réducteur → roue | Couple $C_{\mathrm{roue}}$ (N·m) | Vitesse angulaire $\omega_{\mathrm{roue}}$ (rad·s⁻¹) |

### Q1.8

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

### Q1.9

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

### Q1.10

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

### Q1.11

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

### Q1.12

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

## Sous-partie 3 — Assurer la sécurité des utilisateurs

### Q1.13

#### Solution

Sur le DR2, écrire **analogique** à la sortie du capteur et **numérique** à l’entrée du microprocesseur. Le bloc « Convertir » est un **convertisseur analogique-numérique (CAN)**.

### Q1.14

#### Solution

Chacun des sept bits d’adresse peut prendre deux valeurs. Le nombre théorique d’adresses est

$$
\boxed{N_{\mathrm{adresses}} = 2^7}
$$

Cela représente **128 adresses théoriques**, soit jusqu’à 128 esclaves si chaque adresse est utilisable et attribuée à un seul esclave. En écartant les deux groupes de huit adresses réservées en I²C (0x00 à 0x07 et 0x78 à 0x7F), il reste **112 adresses ordinaires**. Les quatre capteurs de la figure 10 ont des adresses distinctes, de 0x46 à 0x49. La capacité d’adressage est donc compatible avec le système.

### Q1.15

#### Solution

Pendant les sept créneaux de SCL du champ « Adresse » de la figure 14, lire SDA de gauche à droite au niveau haut de SCL. On obtient $1001000$ en binaire. En ajoutant un zéro à gauche, les groupes de quatre bits sont $0100$ et $1000$.

$$
\boxed{(1001000)_2 = (48)_{16}}
$$

D’après la figure 10, l’adresse **0x48** est celle du **capteur de température des batteries**.

### Q1.16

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

### Q1.17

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

### Q1.18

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

## Partie 2 — Sciences physiques

Les deux exercices sont indépendants. Les numéros ci-dessous reprennent ceux de chacun d’eux.

## Exercice A — Ariane 6 : un déluge d’eau pour se protéger du bruit

### Q1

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

### Q2

#### Solution

La figure 2 indique une durée limite sans protection de 1 min par jour à $107\ \mathrm{dB}$. L’observateur est exposé à un niveau encore supérieur, de $110\ \mathrm{dB}$. **Il encourt donc un risque auditif, même en présence du déluge.** La figure donne un ordre de grandeur de la durée limite, inférieur à une minute à ce niveau.

### Q3

#### Solution

À distance fixée, l’atténuation positive due au déluge est la différence entre le niveau initial et le niveau atténué.

$$
A_{\mathrm{avec}} = L_{1,\mathrm{sans}}-L_{1,\mathrm{avec}}
$$

En retranchant $110\ \mathrm{dB}$ à $180\ \mathrm{dB}$, on trouve

$$
\boxed{A_{\mathrm{avec}} = 70\ \mathrm{dB}}
$$

### Q4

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

### Q5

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

## Exercice B — Position de l’ISS en temps réel

### Q1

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

### Q2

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

### Q3

#### Solution

**L’accélération a pour direction la droite $(OS)$ et pour sens de $S$ vers $O$.**

Sur le rayon du schéma de Q1, la flèche $\vec a$ se superpose à celles de $\vec F$ et de $\vec u_n$.

```text
     R_T         h
  O───────P────←──←──←────S
               F  a u_n
```

### Q4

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

### Q5

#### Solution

On élève la relation de Q4 au carré, puis on isole la masse de la Terre.

$$
\boxed{M_T = \frac{v^2(R_T+h)}{G}}
$$

### Q6

#### Solution

Le relevé de **15 h 15** indique une altitude de **426 km** et une vitesse de **27 560 km·h⁻¹**. En unités SI, $h=4{,}26\times10^5\ \mathrm{m}$ et $v\simeq 7{,}656\times10^3\ \mathrm{m\,s^{-1}}$. On emploie l’expression de Q5 avec les valeurs converties.

$$
M_T \simeq \frac{(27\,560/3{,}6)^2(6{,}37\times10^6+4{,}26\times10^5)}{6{,}67\times10^{-11}}\ \mathrm{kg}
$$

$$
\boxed{M_T \simeq 5{,}97\times10^{24}\ \mathrm{kg}}
$$

Cette estimation coïncide, à la précision demandée, avec la valeur donnée dans l’énoncé.

### Q7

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

### Q8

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

## Bilan

Pour le fauteuil, le pack stocke nominalement **921,6 W·h** pour **500 W·h** consommés sur le trajet modélisé. Le maintien de 6 km·h⁻¹ dans la pente demande environ **340 W utiles par moteur**, au-dessus de la puissance nominale. Le code de température **215** déclenche l’alerte au-delà du seuil haut **184**.

En physique, le déluge réduit de **70 dB** le niveau sonore dû au lancement dans le modèle de l’exercice. Les mesures de l’ISS conduisent à une masse terrestre de **5,97 × 10²⁴ kg** et à une période orbitale d’environ **93 min**.
