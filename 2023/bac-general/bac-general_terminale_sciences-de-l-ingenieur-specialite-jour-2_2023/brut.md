# Bac général Terminale — Sciences de l'ingénieur (spécialité) — jour 2 2023 · Corrigé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | GPT-6.2 Sol | max · standard | non renseignée | — |
| Révision | GPT-6.3 Astra | ultra · standard | 15/12/2026 | [voir le diff](https://github.com/knoel99/corriges-concours/commit/b599241e1f90ebf43662a84b6262de03d3b00a01#diff-d2c6b138a6c291eb46c317b1892d337037c8903cd9a4b893fde45b3bec5c9296) |

## Présentation du sujet

L’épreuve du 21 mars 2023 dure quatre heures. La partie de sciences de l’ingénieur étudie le déplacement, l’autonomie et le levage d’un robot horticole. La partie de sciences physiques comprend deux exercices, l’un sur un radar anti-bruit, l’autre sur la détermination de la masse de Sagittarius A*. Les deux parties sont traitées sur des copies séparées. Les documents réponses DR1 à DR3 accompagnent la première copie.

## Partie 1 — Sciences de l’ingénieur

Le robot horticole Trooper saisit des pots, les transporte et les dépose selon l’espacement demandé. L’étude porte sur un déplacement en ligne droite, puis sur le transfert d’un pot vers le magasin.

## Sous-partie 1 — Permettre le positionnement des pots en toute sécurité

### Q1.1

#### Solution

Dans la figure 3, l’exigence **Id 1.1.2 « Précision »** fixe une tolérance de **±2 mm** pour le positionnement du robot.

### Q1.2

#### Solution

En roulement sans glissement, un tour de roue correspond à une distance $\pi D$, où $D$ est le diamètre de la roue.

$$
n_{\mathrm{roue}}=\frac{d}{\pi D}
$$

$$
n_{\mathrm{roue}}\approx 21{,}95\ \text{tours}
$$

Le moteur tourne $1/i$ fois plus vite que la roue. Le codeur monté sur son arbre délivre 12 impulsions par tour de moteur.

$$
N=\frac{12\,n_{\mathrm{roue}}}{i}
$$

$$
\frac{12\times 37{,}6\times 20}{\pi\times 0{,}290}\approx 9\,904{,}93
$$

Le nombre entier le plus proche est **9 905 impulsions**.

### Q1.3

#### Solution

Le pas de mesure $p$, distance correspondant à une impulsion, est d’environ 2 mm.

$$
p=\frac{\pi D\,i}{12}
$$

Pour la consigne de 20 m, l’écart de position calculé à partir du nombre entier de la Q1.2 est le suivant.

$$
\left|9\,905p-20\ \mathrm{m}\right|\approx 0{,}15\ \mathrm{mm}
$$

Avec $p\simeq 2{,}019\ \mathrm{mm}$, le choix du nombre d’impulsions le plus proche borne l’erreur de quantification à un demi-pas, soit environ $1{,}01\ \mathrm{mm}$. **Le comptage permet de respecter la tolérance de ±2 mm dans le modèle étudié.**

### Q1.4

#### Solution

On utilise le pas de $0{,}002\ \mathrm{m}$ donné pour le programme. Le compteur de départ sert de référence à chaque appel. L’arrondi à six décimales évite qu’une erreur de calcul en virgule flottante fasse attendre une impulsion de trop.

```python
def avancer_ligne_droite(d):
    N_impuls_d = round(d / 0.002, 6)
    impulsions_depart = pulse_g

    while pulse_g < impulsions_depart + N_impuls_d:
        if pulse_g < impulsions_depart + 0.95 * N_impuls_d:
            Commander_RD(5)
            Commander_RG(5)
        else:
            Commander_RD(2.5)
            Commander_RG(2.5)

    Commander_RD(0)
    Commander_RG(0)
```

Les deux roues reçoivent la même consigne. Le programme les arrête au premier comptage atteignant ou dépassant la cible.

### Q1.5

#### Solution

Le rapport de réduction est $i=\omega_{\mathrm{roue}}/\omega_{\mathrm{mot}}$. En valeur absolue, le rendement $\eta_{\mathrm{red}}$ relie les puissances mécaniques d’entrée et de sortie.

$$
C_{\mathrm{roue}}\,\omega_{\mathrm{roue}}=\eta_{\mathrm{red}}\,C_{\mathrm{mot}}\,\omega_{\mathrm{mot}}
$$

$$
C_{\mathrm{roue}}=\frac{\eta_{\mathrm{red}}}{i}\,C_{\mathrm{mot}}
$$

$$
\boxed{C_{\mathrm{roue,max}}\approx 72{,}5\ \mathrm{N\cdot m}}
$$

### Q1.6

#### Solution

Sur la figure 5, $\vec{x}$ est orienté vers le bas de la pente et $\vec{z}$ est normal au sol, vers l’extérieur. En notant $N_A$, $T_A$ et $B_z$ les intensités des composantes de contact représentées, on écrit les actions extérieures sur l’ensemble.

$$
\vec{P}=m_Tg\sin\beta\,\vec{x}-m_Tg\cos\beta\,\vec{z}
$$

$$
\vec{N}_A=N_A\,\vec{z}
$$

$$
\vec{T}_A=-T_A\,\vec{x}
$$

$$
\vec{B}_{0\to3}=B_z\,\vec{z}
$$

Le théorème de la résultante dynamique, projeté sur $\vec{x}$, donne uniquement les contributions du poids et de la composante tangentielle en $A$.

$$
m_Ta_{Gx}=m_Tg\sin\beta-T_A
$$

$$
\boxed{a_{Gx}=\frac{m_Tg\sin\beta-T_A}{m_T}}
$$

### Q1.7

#### Solution

L’accélération est constante pendant le freinage.

$$
d_{\text{arrêt}}=V_{\mathrm{max}}\,t_{\text{arrêt}}+\frac12 a_{Gx}\,t_{\text{arrêt}}^2
$$

$$
d_{\text{arrêt}}\approx \left(1{,}4\times 0{,}16-\frac12\times 9\times 0{,}16^2\right)\ \mathrm{m}
$$

$$
\boxed{d_{\text{arrêt}}\approx 0{,}11\ \mathrm{m}}
$$

Cette distance est inférieure à 0,25 m. **L’exigence de sécurité Id 1.1.3 relative à l’arrêt est satisfaite dans les conditions étudiées.**

## Sous-partie 2 — Vérifier l’exigence de vitesse et l’autonomie du robot

### Q1.8

#### Solution

| Repère de la figure 6 | Constituant | Fonction |
| --- | --- | --- |
| 1 | Batterie | Stocker l’énergie sous forme chimique et alimenter le circuit en énergie électrique. |
| 2 | Hacheur | Moduler la tension moyenne fournie au moteur selon le rapport cyclique. |
| 3 | Moteur à courant continu | Convertir la puissance électrique en puissance mécanique de rotation. |
| 4 | Réducteur | Transmettre la puissance mécanique à la roue en réduisant la vitesse de rotation et en augmentant le couple disponible. |

### Q1.9

#### Solution

Sur la figure 6, l’afficheur de vitesse linéaire donne la valeur simulée en régime établi à 30 s pour un rapport cyclique égal à 1.

$$
\boxed{V_S=1{,}438\ \mathrm{m\cdot s^{-1}}}
$$

### Q1.10

#### Solution

L’exigence Id 1.1.1 de la figure 3 fixe la vitesse maximale à $5\ \mathrm{km\cdot h^{-1}}$ avec une tolérance de $\pm 0{,}5\ \mathrm{km\cdot h^{-1}}$. La vitesse simulée vaut donc, après conversion,

$$
V_S\approx 5{,}18\ \mathrm{km\cdot h^{-1}}
$$

Elle appartient à l’intervalle de 4,5 à $5{,}5\ \mathrm{km\cdot h^{-1}}$. **Le modèle satisfait le critère de vitesse maximale.**

### Q1.11

#### Solution

L’aller-retour représente deux trajets de 20 m à une vitesse de $4{,}8\ \mathrm{km\cdot h^{-1}}$.

$$
t_{\mathrm{AR}}=\frac{2\,AB}{v}
$$

$$
\boxed{\frac{2\times 20}{4{,}8/3{,}6}\ \mathrm{s}=30\ \mathrm{s}}
$$

Les deux moteurs consomment chacun $I t_{\mathrm{AR}}$ sur cette durée.

$$
Q_{\text{déplacement}}=2\,I\,t_{\mathrm{AR}}
$$

$$
\boxed{2\times 2{,}5\times 30\ \mathrm{C}=150\ \mathrm{C}}
$$

### Q1.12

#### Solution

La ligne « Déplacement » du DR2 compte une fois l’aller-retour complet des deux moteurs.

| Cycle complet | Consommation unitaire | Nombre de mouvements | Consommation totale |
| --- | --- | ---: | ---: |
| Levage | 3,5 C | 12 | 42 C |
| Rotation du magasin | 2 C | 10 | 20 C |
| Serrage ou desserrage | 2 C | 12 | 24 C |
| Déplacement, moteurs M1 et M2 | 150 C | 1 | 150 C |
| IHM, PC, capteurs et cartes | 20 C par cycle | — | 20 C |

$$
Q_G=(42+20+24+150+20)\ \mathrm{C}
$$

$$
\boxed{Q_G=256\ \mathrm{C}}
$$

### Q1.13

#### Solution

La capacité de la batterie est exprimée en coulombs à l’aide de la conversion $1\ \mathrm{A\cdot h}=3\,600\ \mathrm{C}$.

$$
32\times 3\,600\ \mathrm{C}=115\,200\ \mathrm{C}
$$

$$
N_{\mathrm{cycles}}=\frac{Q_{\mathrm{batt}}}{Q_G}
$$

$$
\boxed{\frac{115\,200}{256}=450}
$$

Chaque cycle dure 60 s.

$$
t_{\mathrm{utilisation}}=N_{\mathrm{cycles}}\,t_{\mathrm{cycle}}
$$

$$
\boxed{450\times 60\ \mathrm{s}=7{,}5\ \mathrm{h}}
$$

Le robot peut travailler 7 h 30 dans ce scénario. **L’exigence Id 1.2 de sept heures sans recharge est satisfaite.**

### Q1.14

#### Solution

La figure 6 donne une charge électrique simulée de $83{,}252\ \mathrm{C}$ pour un moteur. La valeur expérimentale correspondante est de 75 C.

$$
\frac{Q_{\mathrm{sim}}-Q_{\mathrm{M1}}}{Q_{\mathrm{M1}}}\approx 11\ \%
$$

La simulation donne une vitesse établie de $5{,}18\ \mathrm{km\cdot h^{-1}}$ et une distance de $42{,}808\ \mathrm{m}$ en 30 s. Le scénario expérimental de référence porte sur 40 m à $4{,}8\ \mathrm{km\cdot h^{-1}}$. Le modèle prévoit donc une charge un peu plus élevée pour un trajet plus long parcouru à une vitesse plus élevée. **Les résultats sont cohérents pour une estimation de consommation. Une validation quantitative de l’écart demande une comparaison dans les mêmes conditions.**

## Sous-partie 3 — Permettre le transfert du pot vers le magasin

### Q1.15

#### Solution

Les deux axes sont perpendiculaires au plan $(O,\vec{z},\vec{x})$ de la figure 8.

| Centre | Pièces | Liaison et direction | Mouvement par rapport au châssis | Trajectoire |
| --- | --- | --- | --- | --- |
| $S$ | Bras supérieur $\{S5\}$ et châssis $\{S1\}$ | Pivot de direction $\vec{y}$ | Rotation autour de l’axe $(S,\vec{y})$ | Pour $U$, arc de cercle de centre $S$ et de rayon $SU$. |
| $T$ | Bras inférieur $\{S6\}$ et châssis $\{S1\}$ | Pivot de direction $\vec{y}$ | Rotation autour de l’axe $(T,\vec{y})$ | Pour $V$, arc de cercle de centre $T$ et de rayon $TV$. |

### Q1.16

#### Solution

1. Sur le DR3, tracer les cercles de centres $S$ et $T$ passant respectivement par $U$ et $V$. Les arcs parcourus partent de $U$ et de $V$ dans le sens horaire sur le dessin.
2. Reporter la rotation de 120° autour de $S$ dans le sens de la flèche. **Le point $U'$ est sur la demi-droite verticale ascendante issue de $S$**, à la distance $SU$.
3. Les articulations $S,U,V,T$ forment un parallélogramme dans la configuration du schéma. Placer $V'$ sur le cercle de centre $T$, à l’intersection avec la demi-droite verticale ascendante issue de $T$. On conserve ainsi le côté $U'V'$ parallèle à $ST$, de même longueur et dans le même sens de $S$ vers $T$.
4. La pince se translate. Reporter de $U'$ le vecteur $\overrightarrow{UW}$, horizontal et dirigé vers la gauche du dessin, pour obtenir $W'$.

$$
\overrightarrow{U'W'}=\overrightarrow{UW}
$$

Croquis sans échelle des deux trajectoires, représentées séparément, et de la pince en fin de levage.

```text
          · · · ● U'            · · · ● V'       W' ●─┬──● U'
      · ·       │           · ·       │               │
    ·           │         ·           │               ● V'
   ·            │        ·            │
  ·             │       ·             │
 ·              │      ·              │
 ·              │      ·              │
·               │     ·               │
↑               ● S   ↑               ● T
·                     ·
 ·                     ·
 ·                     ·
  ● U                   ● V
```

### Q1.17

#### Solution

La position construite garde $U'W'$ horizontal, comme $UW$ au départ. Au cours du mouvement, le parallélogramme articulé maintient la pince parallèle à sa position initiale. Dans le modèle à liaisons parfaites, la variation d’inclinaison vaut donc **0°**, ce qui satisfait la limite de 10° de l’exigence Id 1.3.1 pour l’orientation du pot.

### Q1.18

#### Solution

Le maximum de la courbe de la figure 9, pour une position angulaire voisine de 30°, se lit légèrement sous la graduation de $30\ \mathrm{N\cdot m}$.

$$
\boxed{C_{\mathrm{max},S5}\approx 29{,}5\ \mathrm{N\cdot m}}
$$

### Q1.19

#### Solution

À travers la transmission pignons-chaîne de rendement $\eta$ et de rapport $i=\omega_{S5}/\omega_{\mathrm{mr}}$, le bilan de puissance donne

$$
C_{\mathrm{max},S5}\,\omega_{S5}=\eta\,C_{\mathrm{mr}}\,\omega_{\mathrm{mr}}
$$

$$
C_{\mathrm{mr}}=\frac{i}{\eta}\,C_{\mathrm{max},S5}
$$

$$
\boxed{C_{\mathrm{mr}}\approx 15{,}6\ \mathrm{N\cdot m}}
$$

### Q1.20

#### Solution

Pour effectuer la rotation de 120° en une seconde comme le demande l’exigence Id 1.3.1.1, la vitesse angulaire du bras est

$$
\omega_{S5}=\frac{\Delta\theta}{t_{\mathrm{levage}}}
$$

$$
\omega_{S5}=\frac{2\pi/3}{1}\ \mathrm{rad\cdot s^{-1}}
$$

Le rapport de transmission donne la vitesse en sortie du motoréducteur.

$$
\omega_{\mathrm{mr}}=\frac{\omega_{S5}}{i}
$$

$$
\boxed{\omega_{\mathrm{mr}}\approx 3{,}95\ \mathrm{rad\cdot s^{-1}}}
$$

À cette vitesse constante, le couple maximal détermine la puissance maximale pendant le levage.

$$
P_{\mathrm{mr,max}}=C_{\mathrm{mr}}\,\omega_{\mathrm{mr}}
$$

$$
\boxed{P_{\mathrm{mr,max}}\approx 61{,}8\ \mathrm{W}}
$$

Le couple demandé d’environ $15{,}6\ \mathrm{N\cdot m}$ reste inférieur au maximum de $17{,}2\ \mathrm{N\cdot m}$. La puissance calculée est inférieure aux 100 W nominaux. **Le motoréducteur permet de soulever le pot de 10 kg en une seconde dans le modèle retenu.**

## Partie 2 — Sciences physiques

## Exercice A — La « méduse » : radar anti-bruit

## Première approche — Le contrôle statique

### Q1

#### Solution

Le champ U.1 de la carte grise, figure 1, donne un niveau $L_{50}$ de 77 dB. On isole l’intensité dans la définition du niveau sonore.

$$
I_{50}=I_0\,10^{L_{50}/10}
$$

$$
\boxed{I_{50}\approx 5{,}0\times 10^{-5}\ \mathrm{W\cdot m^{-2}}}
$$

### Q2

#### Solution

À source identique, l’intensité varie comme l’inverse du carré de la distance.

$$
\frac{I_{100}}{I_{50}}=\left(\frac{0{,}50}{1{,}00}\right)^2
$$

$$
\boxed{I_{100}=\frac{I_{50}}{4}}
$$

C’est la **proposition c**.

### Q3

#### Solution

La différence des niveaux est le logarithme du rapport des intensités, multiplié par 10.

$$
L_{100}-L_{50}=10\log_{10}\!\left(\frac{I_{100}}{I_{50}}\right)
$$

$$
L_{100}-L_{50}\approx -6{,}0\ \mathrm{dB}
$$

**Le niveau mesuré à 1 m a diminué de 6,0 dB.**

## Deuxième approche — Le contrôle dynamique

### Q4

#### Solution

On repère le niveau de 85 dB sur l’axe vertical de la figure 3, puis on projette sur l’axe des horaires les pics qui franchissent ce seuil. **Trois pics** le dépassent, vers **7 h 34**, **7 h 34 min 45 s** et **7 h 35 min 20 s**. Cela correspond à trois véhicules en infraction si chaque pic provient d’un seul véhicule. L’attribution doit être confirmée par les images.

### Q5

#### Solution

Les bruits des $N$ motos étant indépendants, leurs intensités s’additionnent. On suppose que chaque moto contribue avec la même intensité au point de mesure et que le bruit ambiant est négligeable.

$$
I_N=N I_{\mathrm{m}}
$$

Le niveau total vérifie alors

$$
L_N=L_{\mathrm{m}}+10\log_{10}(N)
$$

La limite de 85 dB impose

$$
N\le 10^{(85-78)/10}
$$

La borne vaut environ 5,01. **Cinq motos au maximum** peuvent passer simultanément dans ce modèle.

### Q6

#### Solution

Plusieurs véhicules ou une autre source sonore peuvent contribuer à un même pic. Le seuil peut ainsi être dépassé alors que les motos présentes respectent chacune le seuil individuellement. La caméra synchronisée avec les mesures permet de regarder quels véhicules sont présents aux heures de la Q4 et de rapprocher leur position de la direction de provenance du bruit fournie par les microphones. **Elle permet de vérifier l’attribution des trois dépassements.**

## Exercice B — Sagittarius A*

### Q1

#### Solution

On place S1 à droite du centre du cercle et on choisit un sens de parcours tel que la vitesse soit dirigée vers le haut au point représenté.

```text
                          ↑ u_T et v
                          │
Sgr A* ●─────────←────────● S1
                u_N et F
```

Au point S1, le vecteur unitaire $\vec u_T$ est tangent au cercle et orienté dans le sens de $\vec v$. Le vecteur $\vec u_N$ pointe vers Sgr A*. La force gravitationnelle exercée sur S1 est dirigée suivant $\vec u_N$.

### Q2

#### Solution

Si $m$ désigne la masse de S1, la force exercée par Sgr A* s’écrit

$$
\vec F_{\mathrm{Sgr\,A^\ast}\to\mathrm{S1}}=\frac{G M_{A^\ast}m}{R^2}\,\vec u_N
$$

Dans le référentiel supposé galiléen, c’est la seule force exercée sur S1. La deuxième loi de Newton donne $m\vec a=\vec F_{\mathrm{Sgr\,A^\ast}\to\mathrm{S1}}$. Après simplification par $m$,

$$
\boxed{\vec a=\frac{G M_{A^\ast}}{R^2}\,\vec u_N}
$$

### Q3

#### Solution

Dans le repère de Frenet, la composante tangentielle de l’accélération vaut $\mathrm{d}v/\mathrm{d}t$. L’accélération obtenue à la Q2 est dirigée vers le centre du cercle. Sa projection sur $\vec u_T$ est donc nulle.

$$
\frac{\mathrm{d}v}{\mathrm{d}t}=0
$$

La norme de la vitesse est donc **constante**. Le mouvement est circulaire uniforme.

### Q4

#### Solution

La composante normale de l’accélération sur une trajectoire circulaire vaut $v^2/R$. En l’identifiant à la composante trouvée à la Q2,

$$
\frac{v^2}{R}=\frac{G M_{A^\ast}}{R^2}
$$

$$
\boxed{v=\sqrt{\frac{G M_{A^\ast}}{R}}}
$$

### Q5

#### Solution

Pendant la période $T$, S1 parcourt une circonférence à vitesse constante.

$$
v=\frac{2\pi R}{T}
$$

En élevant au carré et en utilisant la Q4, on obtient

$$
\frac{4\pi^2R^2}{T^2}=\frac{G M_{A^\ast}}{R}
$$

$$
\boxed{\frac{T^2}{R^3}=\frac{4\pi^2}{G M_{A^\ast}}}
$$

### Q6

#### Solution

Le graphe de la figure 1 montre que les points des cinq étoiles se placent au voisinage d’une droite passant par l’origine. Le modèle de la figure donne donc un même rapport $T^2/a^3$ pour les étoiles qui orbitent autour de Sgr A*.

$$
\boxed{\frac{T^2}{a^3}=\frac{4\pi^2}{G M_{A^\ast}}}
$$

Les mesures appuient la généralisation de la troisième loi de Kepler aux trajectoires elliptiques avec le **demi-grand axe $a$**. Pour le cercle de la Q5, $a$ est le rayon $R$.

### Q7

#### Solution

La pente $k$ de la droite de la figure 1 vaut $7{,}342\times 10^{-26}\ \mathrm{s^2\cdot m^{-3}}$. On l’identifie au coefficient de proportionnalité de la loi de Kepler.

$$
k=\frac{4\pi^2}{G M_{A^\ast}}
$$

$$
M_{A^\ast}=\frac{4\pi^2}{Gk}
$$

$$
M_{A^\ast}\approx 8{,}06\times 10^{36}\ \mathrm{kg}
$$

$$
\boxed{\frac{M_{A^\ast}}{M_S}\approx 4{,}05\times 10^6}
$$

Cette valeur appartient à l’intervalle de la mesure de 2002, de 2,2 à 5,2 millions de masses solaires. Elle est du même ordre de grandeur que celle de 2021, avec un écart d’environ 6 % et une valeur en dessous de l’intervalle annoncé de 4,29 à 4,31 millions de masses solaires. L’incertitude de la pente utilisée ici reste inconnue.

## Bilan

Dans le scénario retenu, le robot satisfait les critères de précision, d’arrêt, de vitesse et d’autonomie. Le parallélogramme maintient le pot à son orientation initiale. Le couple et la puissance disponibles permettent le levage en une seconde.

En sciences physiques, le modèle acoustique prévoit un maximum de cinq motos identiques simultanées au seuil de 85 dB. L’ajustement orbital conduit à une masse de Sagittarius A* d’environ **4,05 millions de masses solaires**.
