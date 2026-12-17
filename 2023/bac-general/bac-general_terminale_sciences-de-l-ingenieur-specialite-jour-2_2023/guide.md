# Bac général Terminale — Sciences de l'ingénieur (spécialité) — jour 2 2023 · Corrigé guidé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | GPT-6.2 Sol | max · standard | non renseignée | — |
| Révision | GPT-6.3 Astra | ultra · standard | 15/12/2026 | [voir le diff](https://github.com/knoel99/corriges-concours/commit/b599241e1f90ebf43662a84b6262de03d3b00a01#diff-671230fc1de723c46411dda8f2ab45f38a5db77845e56de25802a46fd447f54f) |

## Présentation du sujet

L’épreuve du 21 mars 2023 dure quatre heures. Le sujet indique trois heures pour les sciences de l’ingénieur, de coefficient 12, et une heure pour les sciences physiques, de coefficient 4. Les deux parties se rendent sur des copies séparées. Les documents réponses DR1 à DR3 sont à joindre à la copie de sciences de l’ingénieur.

Le robot horticole Trooper fournit le support des 20 premières questions. Le déplacement fait intervenir le comptage d’impulsions, un programme Python et un bilan des forces pendant le freinage. L’autonomie se calcule à partir de la charge électrique consommée par cycle. Le levage associe une construction au compas et un calcul de puissance. Les 13 questions de sciences physiques se répartissent entre l’acoustique, avec des logarithmes et une lecture de courbe, et la mécanique orbitale, avec le repère de Frenet et la loi de Kepler.

Pour organiser la première partie, repérez d’emblée les seuils de la figure 3 et les consignes qui renvoient aux trois documents réponses. Les questions de conversion et de lecture de données permettent d’avancer rapidement. Si le tracé de levage prend du temps, le calcul de dimensionnement peut se poursuivre en relevant le couple sur la figure 9. En physique, chaque exercice peut être commencé indépendamment.

## Partie 1 — Sciences de l’ingénieur

Le robot déplace des lots de pots pour les espacer, les rapprocher ou les transférer. On vérifie des exigences successives en comparant une valeur mesurée ou calculée au critère correspondant du diagramme.

## Sous-partie 1 — Permettre le positionnement des pots en toute sécurité

**Rappel de cours.** En roulement sans glissement, la distance parcourue est le nombre de tours de roue multiplié par sa circonférence. Un codeur incrémental fournit un comptage. Pour relier ce comptage à la distance, il faut repérer l’arbre sur lequel il est monté. Dans la phase de freinage, la vitesse et l’accélération se projettent sur un axe orienté avant d’écrire les équations.

### Q1.1

> [!INDICATION]
> Repérer les exigences rattachées au déplacement, puis identifier celle qui concerne la position atteinte.

#### Solution

Dans la figure 3, sous « Se déplacer sur une zone en toute sécurité », lire le bloc « Précision ». **L’exigence Id 1.1.2 autorise un écart de ±2 mm autour de la position visée.**

### Q1.2

> [!INDICATION]
> Calculer d’abord la distance obtenue quand la roue effectue un tour.

> [!INDICATION]
> Passer des tours de roue aux tours de moteur avec le rapport du réducteur. Appliquer ensuite la résolution du codeur, donnée pour un tour moteur.

#### Solution

Le diamètre de 290 mm vaut $0{,}290\ \mathrm{m}$. La circonférence vaut environ $0{,}911\ \mathrm{m}$. Sur une distance $d$ parcourue sans glissement,

$$
n_{\mathrm{roue}}=\frac{d}{\pi D}
$$

$$
n_{\mathrm{roue}}\approx 21{,}95\ \text{tours}
$$

La vitesse de la roue vaut $i$ fois celle du moteur. Sur la durée du déplacement, le même rapport s’applique aux nombres de tours.

$$
n_{\mathrm{mot}}=\frac{n_{\mathrm{roue}}}{i}
$$

Le codeur émet 12 impulsions pour chaque tour du moteur. En gardant la valeur complète de $n_{\mathrm{roue}}$ dans le calcul,

$$
N=12\,n_{\mathrm{mot}}
$$

$$
\frac{12\times 37{,}6\times 20}{\pi\times 0{,}290}\approx 9\,904{,}93
$$

La roue effectue environ **21,95 tours**. Le compteur doit atteindre **9 905 impulsions**, à l’entier le plus proche.

> [!PIEGE]
> Garder les décimales du premier calcul. Arrondir à 22 tours avant d’appliquer le réducteur et le codeur conduit à un écart de plusieurs dizaines d’impulsions.

### Q1.3

> [!INDICATION]
> Calculer la distance représentée par une impulsion. Comparer ensuite la position associée au nombre entier d’impulsions de la Q1.2 à la position demandée.

#### Solution

En divisant la circonférence de la roue par le nombre d’impulsions qui correspondent à un tour de roue, on obtient le pas nominal $p$. La valeur de $20\ \mathrm{m}$ divisée par 9 905 donne la même estimation du pas, de l’ordre de 2 mm.

$$
p=\frac{\pi D\,i}{12}
$$

$$
p\approx 2{,}019\ \mathrm{mm}
$$

L’écart à 20 m se calcule avec le pas nominal gardé à sa précision de calcul.

$$
\left|9\,905p-20\ \mathrm{m}\right|\approx 0{,}15\ \mathrm{mm}
$$

Lorsqu’on choisit l’entier le plus proche, la cible se trouve à une distance d’au plus un demi-pas d’une position mesurable. La marge de quantification reste donc inférieure à la tolérance de 2 mm.

$$
\frac{p}{2}\approx 1{,}01\ \mathrm{mm}
$$

**Sur le déplacement de 20 m, la précision est suffisante dans le modèle de comptage.** Ce calcul mesure l’effet de la discrétisation avec le diamètre nominal et le roulement sans glissement.

### Q1.4

> [!INDICATION]
> Utiliser le pas que donne le texte pour le DR1. Exprimer la distance cible en impulsions, dans la même unité que le compteur du codeur gauche.

> [!INDICATION]
> Former deux seuils à partir du relevé du compteur au départ. Quelle consigne faut-il envoyer aux deux roues entre ces seuils, puis à la sortie de la boucle ?

#### Solution

On convertit $d$, en mètres, en nombre d’impulsions avec le pas de $0{,}002\ \mathrm{m}$ indiqué pour cette question. La différence entre le relevé courant du codeur gauche et son relevé initial donne le nombre d’impulsions depuis le départ. Chaque impulsion représente ici 2 mm. Les commandes du DR1 attendent des vitesses en $\mathrm{km\cdot h^{-1}}$.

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

Avant le seuil à 95 %, les deux roues reçoivent la vitesse maximale de $5\ \mathrm{km\cdot h^{-1}}$. Le reste du parcours se fait à demi-vitesse. Le seuil final peut être fractionnaire. Comme le compteur est entier, la boucle s’arrête au premier relevé atteignant ou dépassant ce seuil.

Pour 8,05 m, la cible exacte est de 4 025 impulsions. En Python, `8.05 / 0.002` donne `4025.0000000000005`. Avec un compteur initialement nul, la boucle attendrait alors 4 026 impulsions. L’arrondi à six décimales élimine cet écart de calcul tout en conservant les fractions d’impulsion utiles au test.

> [!METHODE]
> Mémoriser le compteur au départ permet d’enchaîner plusieurs déplacements avec un compteur cumulatif. La conversion simplifiée du DR1 donne 10 000 impulsions pour 20 m. Le résultat de la Q1.2 utilise la circonférence nominale et le rapport exact donnés dans cette question.

### Q1.5

> [!INDICATION]
> Écrire la puissance mécanique de rotation sous la forme « couple × vitesse angulaire ». Relier les deux puissances par le rendement, puis remplacer le rapport des vitesses.

#### Solution

On raisonne sur les valeurs absolues du couple et de la vitesse angulaire. Le rendement du réducteur est sa puissance de sortie divisée par sa puissance d’entrée.

$$
C_{\mathrm{roue}}\,\omega_{\mathrm{roue}}=\eta_{\mathrm{red}}\,C_{\mathrm{mot}}\,\omega_{\mathrm{mot}}
$$

Le rapport de réduction $i$ est la vitesse de sortie divisée par celle d’entrée. Il figure donc au dénominateur dans l’expression du couple à la roue.

$$
C_{\mathrm{roue}}=\frac{\eta_{\mathrm{red}}}{i}\,C_{\mathrm{mot}}
$$

Avec le couple moteur maximal de $2{,}57\ \mathrm{N\cdot m}$, on multiplie par le rendement 0,75 et par 37,6.

$$
\boxed{C_{\mathrm{roue,max}}\approx 72{,}5\ \mathrm{N\cdot m}}
$$

En freinage, le couple exercé s’oppose à la rotation de la roue. Le résultat est son intensité maximale pour l’essieu d’une roue.

### Q1.6

> [!INDICATION]
> Suivre le sens de $\vec{x}$ sur la figure 5. Repérer en quel sens le poids tend à faire glisser le robot et dans quel sens agit la composante tangentielle du sol pendant le freinage.

> [!INDICATION]
> Pour la projection de la résultante dynamique sur la pente, seules les composantes parallèles à cette pente interviennent.

#### Solution

Le robot se déplace vers le bas de la pente, dans le sens de $\vec{x}$. La normale $\vec{z}$ pointe hors du sol. Le poids fait un angle $\beta$ avec la direction $-\vec{z}$. Sa composante parallèle au sol pointe vers le bas de la pente.

$$
\vec P=m_Tg\sin\beta\,\vec{x}-m_Tg\cos\beta\,\vec{z}
$$

Les actions normales du sol sont dans le sens de $\vec{z}$. Sur les roues avant motrices, la composante tangentielle de freinage est dirigée vers le haut de la pente. Dans le modèle de la figure, le contact des roues arrière est normal.

$$
\vec N_A=N_A\,\vec{z}
$$

$$
\vec T_A=-T_A\,\vec{x}
$$

$$
\vec B_{0\to3}=B_z\,\vec{z}
$$

On applique le théorème de la résultante dynamique à l’ensemble du robot et de sa charge, de masse totale $m_T$. La projection sur $\vec{x}$ élimine les deux actions normales.

$$
m_Ta_{Gx}=m_Tg\sin\beta-T_A
$$

$$
\boxed{a_{Gx}=\frac{m_Tg\sin\beta-T_A}{m_T}}
$$

L’accélération est négative lorsque l’intensité tangentielle de freinage dépasse la composante du poids dans la pente. La masse à prendre dans le modèle chargé est de 90 kg.

### Q1.7

> [!INDICATION]
> Écrire la distance parcourue sous accélération constante. Utiliser la vitesse au début du freinage et donner à l’accélération son signe selon l’axe de la Q1.6.

#### Solution

On prend pour origine de temps le début du freinage. La vitesse diminue linéairement en fonction du temps.

$$
v(t)=V_{\mathrm{max}}+a_{Gx}t
$$

L’intégration sur la durée du freinage donne le déplacement le long de la pente.

$$
d_{\text{arrêt}}=V_{\mathrm{max}}\,t_{\text{arrêt}}+\frac12 a_{Gx}\,t_{\text{arrêt}}^2
$$

$$
d_{\text{arrêt}}\approx \left(1{,}4\times 0{,}16-\frac12\times 9\times 0{,}16^2\right)\ \mathrm{m}
$$

$$
\boxed{d_{\text{arrêt}}\approx 0{,}11\ \mathrm{m}}
$$

Avec les données de vitesse et d’accélération, le temps calculé à vitesse nulle vaut environ 0,156 s, cohérent avec les 0,16 s arrondies de l’énoncé. La figure 3 fixe une distance strictement inférieure à 0,25 m. **Le freinage remplit ce critère de l’exigence Id 1.1.3.**

## Sous-partie 2 — Vérifier l’exigence de vitesse et l’autonomie du robot

**Rappel de cours.** En régime constant, la charge électrique consommée est le produit de l’intensité du courant par la durée. Un ampère-seconde correspond à un coulomb. Une capacité exprimée en ampères-heures se convertit en coulombs en multipliant par 3 600.

### Q1.8

> [!INDICATION]
> Suivre la chaîne depuis la source jusqu’à la roue. Pour chaque constituant, identifier la nature de la puissance à l’entrée et à la sortie.

#### Solution

| Repère de la figure 6 | Constituant | Fonction et grandeurs en jeu |
| --- | --- | --- |
| 1 | Batterie | Stocker l’énergie sous forme chimique et alimenter le circuit en énergie électrique. La tension et le courant en sortie sont $U_{\mathrm{batt}}$ et $I_{\mathrm{batt}}$. |
| 2 | Hacheur | Distribuer la puissance électrique au moteur en modulant la tension moyenne $U_S$ à l’aide du rapport cyclique $\alpha$. |
| 3 | Moteur à courant continu | Convertir la puissance électrique en puissance mécanique de rotation, caractérisée par $C_{\mathrm{mot}}$ et $\omega_{\mathrm{mot}}$. |
| 4 | Réducteur | Adapter et transmettre la puissance mécanique à la roue en abaissant la vitesse de rotation et en augmentant le couple disponible. |

### Q1.9

> [!INDICATION]
> Chercher l’afficheur de la grandeur linéaire de déplacement qui est exprimée en mètres par seconde.

#### Solution

L’afficheur « Vitesse linéaire », relié à la sortie du modèle de roue de la figure 6, porte la valeur en régime établi pour $\alpha=1$ à 30 s.

$$
\boxed{V_S=1{,}438\ \mathrm{m\cdot s^{-1}}}
$$

La distance résulte de l’intégration de la vitesse. Elle est indiquée sur l’afficheur en mètres.

### Q1.10

> [!INDICATION]
> Relever la consigne de vitesse maximale et sa tolérance sur la figure 3. Exprimer la vitesse simulée dans la même unité.

#### Solution

Le bloc « Performances », Id 1.1.1, indique une vitesse maximale de $5\ \mathrm{km\cdot h^{-1}}$ à $0{,}5\ \mathrm{km\cdot h^{-1}}$ près. Le passage des mètres par seconde aux kilomètres par heure multiplie la valeur par 3,6.

$$
1{,}438\times 3{,}6=5{,}1768
$$

La vitesse simulée est d’environ $5{,}18\ \mathrm{km\cdot h^{-1}}$. Elle est comprise entre 4,5 et $5{,}5\ \mathrm{km\cdot h^{-1}}$. **Le critère de vitesse maximale est respecté dans la simulation.**

### Q1.11

> [!INDICATION]
> Compter les deux trajets et convertir la vitesse en mètres par seconde. Le courant de l’énoncé correspond à un moteur.

#### Solution

La distance entre $A$ et $B$ vaut 20 m. La distance totale est de 40 m, et le déplacement est supposé uniforme à $4{,}8\ \mathrm{km\cdot h^{-1}}$.

$$
t_{\mathrm{AR}}=\frac{2\,AB}{v}
$$

$$
\frac{40}{4{,}8/3{,}6}\ \mathrm{s}=30\ \mathrm{s}
$$

Pour chaque moteur, l’intensité de 2,5 A est maintenue pendant ces 30 s. La charge totale est la somme des charges des deux moteurs.

$$
Q_{\text{déplacement}}=2\,I\,t_{\mathrm{AR}}
$$

$$
2\times 2{,}5\times 30\ \mathrm{C}=150\ \mathrm{C}
$$

**Les déplacements prennent 30 s et consomment 150 C pour les deux moteurs.** Un seul moteur consomme 75 C sur cet aller-retour.

### Q1.12

> [!INDICATION]
> Associer à chaque ligne du DR2 son nombre d’opérations par cycle. Vérifier ce que couvre déjà la valeur unitaire de la ligne « Déplacement ».

#### Solution

Chaque coût unitaire de manutention est multiplié par le nombre d’opérations correspondant. Le déplacement regroupe déjà les deux trajets et les deux moteurs. L’électronique a un coût fixe pour le cycle.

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

> [!INDICATION]
> Mettre la capacité de la batterie et la charge par cycle dans la même unité. Utiliser ensuite la durée du cycle complet.

#### Solution

La capacité de 32 ampères-heures s’obtient en ampères-secondes en multipliant par 3 600 secondes par heure.

$$
Q_{\mathrm{batt}}=115\,200\ \mathrm{C}
$$

On divise la charge disponible par la charge consommée pendant un cycle. Le quotient est entier ici, donc il donne directement un nombre de cycles complets.

$$
N_{\mathrm{cycles}}=\frac{Q_{\mathrm{batt}}}{Q_G}
$$

$$
\frac{115\,200}{256}=450
$$

Le temps de cycle inclut le chargement et le déchargement. À une minute par cycle, 450 cycles correspondent à 450 minutes.

$$
t_{\mathrm{utilisation}}=N_{\mathrm{cycles}}\,t_{\mathrm{cycle}}
$$

$$
\boxed{t_{\mathrm{utilisation}}=7{,}5\ \mathrm{h}}
$$

**L’exigence Id 1.2 de sept heures sans recharge est satisfaite**, avec une marge de 30 minutes dans ce scénario de travail répété.

### Q1.14

> [!INDICATION]
> Lire la charge calculée dans la figure 6 et utiliser la référence expérimentale d’un seul moteur. Comparer ensuite les distances et les vitesses associées à ces deux charges.

#### Solution

Dans la figure 6, l’intégrale du courant $I_S$ donne la charge consommée par une chaîne de motorisation. L’afficheur donne $83{,}252\ \mathrm{C}$ en simulation. Du côté de l’expérimentation, la référence est $75\ \mathrm{C}$ pour un moteur.

$$
\frac{Q_{\mathrm{sim}}-Q_{\mathrm{M1}}}{Q_{\mathrm{M1}}}\approx 11\ \%
$$

Pendant les 30 s, la simulation donne $42{,}808\ \mathrm{m}$ parcourus et une vitesse établie de $1{,}438\ \mathrm{m\cdot s^{-1}}$, soit environ $5{,}18\ \mathrm{km\cdot h^{-1}}$. L’aller-retour expérimental de référence a une longueur de 40 m et une vitesse de $4{,}8\ \mathrm{km\cdot h^{-1}}$.

La charge par mètre est d’environ $1{,}945\ \mathrm{C\cdot m^{-1}}$ en simulation et $1{,}875\ \mathrm{C\cdot m^{-1}}$ avec la référence expérimentale. Ramené au mètre parcouru, l’écart relatif est d’environ 4 %. **Le modèle fournit une estimation cohérente pour ce scénario. La validation quantitative demande de comparer des essais et des simulations à distance et vitesse identiques.**

> [!METHODE]
> Une charge se calcule en intégrant le courant sur la durée. Pour obtenir l’énergie électrique fournie au moteur, il faut intégrer la puissance électrique, produit de la tension et du courant.

## Sous-partie 3 — Permettre le transfert du pot vers le magasin

**Rappel de cours.** Lorsqu’un solide tourne autour d’un axe fixe, les points de l’axe restent immobiles et les autres décrivent des cercles centrés sur l’axe. Dans un parallélogramme articulé, le solide opposé au bâti garde une orientation constante. Ses points peuvent suivre des trajectoires courbes pendant que le solide se translate.

### Q1.15

> [!INDICATION]
> Repérer sur la figure 8 les centres des liaisons des bras avec le châssis. Déterminer la direction de leur axe à partir du plan de mouvement.

#### Solution

Les centres $S$ et $T$ sont fixes dans le châssis $\{S1\}$. Les bras tournent dans le plan $(O,\vec{z},\vec{x})$. La direction perpendiculaire à ce plan est $\vec{y}$. Pour chaque trajectoire demandée au DR3, le rayon est la distance du point mobile au centre fixe.

| Centre | Pièces | Nom et direction de la liaison | Nature du mouvement | Nature et caractéristiques de la trajectoire |
| --- | --- | --- | --- | --- |
| $S$ | Bras supérieur $\{S5\}$ et châssis $\{S1\}$ | Pivot selon $\vec{y}$ | Rotation de $\{S5\}$ par rapport à $\{S1\}$ autour de $(S,\vec{y})$. | Pour $U$, arc de cercle de centre $S$ et de rayon $SU$. |
| $T$ | Bras inférieur $\{S6\}$ et châssis $\{S1\}$ | Pivot selon $\vec{y}$ | Rotation de $\{S6\}$ par rapport à $\{S1\}$ autour de $(T,\vec{y})$. | Pour $V$, arc de cercle de centre $T$ et de rayon $TV$. |

### Q1.16

> [!INDICATION]
> Tracer au compas les supports des trajectoires. Amener le rayon qui passe par $U$ dans la direction repérée par l’angle de 120° sur le DR3.

> [!INDICATION]
> Une fois $U'$ obtenu, conserver la distance entre les deux articulations de la pince. Choisir sur la trajectoire de $V$ la position qui prolonge le mouvement du mécanisme figuré.

#### Solution

Sur le DR3, tracer l’arc de centre $S$ passant par $U$ ainsi que l’arc de centre $T$ passant par $V$. Le schéma indique une rotation horaire du bras supérieur sur la feuille. Faire tourner le rayon $\overrightarrow{SU}$ de 120° dans ce sens.

- **$U'$** est l’intersection du premier arc avec la demi-droite verticale ascendante d’origine $S$.
- **$V'$** appartient au deuxième arc et doit vérifier $U'V'=UV$, puisque la pince est rigide. Le cercle de centre $U'$ et de rayon $UV$ fournit cette condition. On prend l’intersection correspondant au parallélogramme $SU'V'T$, au-dessus de $T$ sur sa verticale. Dans cette configuration, $\overrightarrow{TV'}$ est égal à $\overrightarrow{SU'}$.
- **$W'$** s’obtient en reportant horizontalement, de $U'$ vers la gauche, la longueur $UW$. La pince a gardé son orientation et le décalage de $W$ par rapport à $U$ est conservé.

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

> [!METHODE]
> Dans une construction de mécanisme, la trajectoire impose où le point peut se trouver. La rigidité des pièces et la configuration de départ permettent de sélectionner la position qu’il atteint sur cette trajectoire.

### Q1.17

> [!INDICATION]
> Comparer la direction de $U'W'$ avec celle de $UW$. Examiner si le montage impose la même propriété pendant les positions intermédiaires.

#### Solution

Sur le tracé, la direction de $U'W'$ est horizontale comme celle de $UW$. Les côtés $SU$ et $TV$ du parallélogramme articulé restent parallèles pendant le levage. Le segment $UV$ solidaire de la pince reste parallèle au segment fixe $ST$. La pince et le pot conservent donc leur orientation sur tout l’arc.

$$
\boxed{\left|\Delta\theta_{\mathrm{pot}}\right|=0^\circ}
$$

Avec les liaisons parfaites de l’étude, cette valeur reste dans la limite de 10°. **Le critère d’inclinaison de l’exigence Id 1.3.1 est vérifié.** La capacité à soulever la masse de 10 kg est vérifiée par les questions suivantes.

### Q1.18

> [!INDICATION]
> Localiser le sommet de la courbe sur la figure 9 et lire son ordonnée sur l’axe des couples.

#### Solution

Le couple augmente d’abord puis diminue vers la fin de la course. Le sommet se trouve vers 30° et un peu en dessous de la ligne des $30\ \mathrm{N\cdot m}$. La lecture graphique donne

$$
\boxed{C_{\mathrm{max},S5}\approx 29{,}5\ \mathrm{N\cdot m}}
$$

### Q1.19

> [!INDICATION]
> Reprendre le bilan de puissance de la Q1.5 avec les grandeurs de la transmission à chaîne. Cette fois, le couple demandé est celui à l’entrée de la transmission.

#### Solution

Le rapport de réduction $i$ vaut 0,53 et le rendement $\eta$ de la transmission est égal à 1. La sortie du motoréducteur entraîne l’entrée de la transmission pignons-chaîne. Le bilan de puissance donne

$$
C_{\mathrm{max},S5}\,\omega_{S5}=\eta\,C_{\mathrm{mr}}\,\omega_{\mathrm{mr}}
$$

$$
C_{\mathrm{mr}}=\frac{i}{\eta}\,C_{\mathrm{max},S5}
$$

La multiplication du couple lu à la Q1.18 par 0,53 donne le couple à fournir au pignon.

$$
\boxed{C_{\mathrm{mr}}\approx 15{,}6\ \mathrm{N\cdot m}}
$$

### Q1.20

> [!INDICATION]
> Convertir l’angle à parcourir en radians et relever le temps de levage imposé par la figure 3. En déduire la vitesse du bras puis celle du motoréducteur.

> [!INDICATION]
> Utiliser le couple maximal trouvé à la Q1.19 pour évaluer la puissance au point le plus exigeant du levage. Comparer les deux grandeurs aux limites de la figure 10.

#### Solution

Le bras doit tourner de 120°, soit $2\pi/3$ radians, en une seconde selon l’exigence Id 1.3.1.1. Diviser cet angle par la durée donne la vitesse angulaire constante à imposer au bras.

$$
\omega_{S5}=\frac{\Delta\theta}{t_{\mathrm{levage}}}
$$

$$
\omega_{S5}\approx 2{,}09\ \mathrm{rad\cdot s^{-1}}
$$

La figure 10 place $\omega_{\mathrm{mr}}$ à la sortie du motoréducteur, en amont des pignons et de la chaîne.

$$
\omega_{\mathrm{mr}}=\frac{\omega_{S5}}{i}
$$

$$
\boxed{\omega_{\mathrm{mr}}\approx 3{,}95\ \mathrm{rad\cdot s^{-1}}}
$$

La vitesse étant constante, la puissance fournie est maximale à l’angle où le couple est maximal. Avec le couple et la vitesse de l’arbre de sortie du motoréducteur,

$$
P_{\mathrm{mr,max}}=C_{\mathrm{mr}}\,\omega_{\mathrm{mr}}
$$

$$
\boxed{P_{\mathrm{mr,max}}\approx 61{,}8\ \mathrm{W}}
$$

Le couple requis d’environ $15{,}6\ \mathrm{N\cdot m}$ est inférieur aux $17{,}2\ \mathrm{N\cdot m}$ disponibles. La puissance maximale du mouvement est inférieure à la puissance nominale de 100 W. **Le robot peut soulever le pot de 10 kg en une seconde avec le motoréducteur proposé**, dans les conditions de l’étude.

## Partie 2 — Sciences physiques

## Exercice A — La « méduse » : radar anti-bruit

**Rappel de cours.** L’intensité sonore est exprimée en $\mathrm{W\cdot m^{-2}}$. Le niveau en décibels résulte d’un logarithme d’un rapport d’intensités. Un facteur multiplicatif sur l’intensité entraîne un écart additif sur le niveau.

## Première approche — Le contrôle statique

### Q1

> [!INDICATION]
> Lire U.1 sur la carte grise. Dans la formule du niveau, isoler le logarithme, puis utiliser la puissance de 10 qui l’inverse.

#### Solution

Le champ U.1 de la figure 1 indique 77 dB, niveau mesuré à 50 cm du pot d’échappement. On part de la définition du niveau sonore.

$$
L_{50}=10\log_{10}\!\left(\frac{I_{50}}{I_0}\right)
$$

$$
I_{50}=I_0\,10^{L_{50}/10}
$$

Le rapport $I_{50}/I_0$ vaut $10^{7{,}7}$. En le multipliant par l’intensité de référence $1{,}0\times 10^{-12}\ \mathrm{W\cdot m^{-2}}$, on obtient

$$
\boxed{I_{50}\approx 5{,}0\times 10^{-5}\ \mathrm{W\cdot m^{-2}}}
$$

### Q2

> [!INDICATION]
> Former le rapport entre les intensités pour la même source afin d’éliminer la constante $k$. Placer le carré au bon endroit dans ce rapport.

#### Solution

Le modèle indique une dépendance en $1/d^2$. La constante $k$ se simplifie dans le rapport des intensités. En prenant les deux distances dans la même unité,

$$
\frac{I_{100}}{I_{50}}=\left(\frac{d_{50}}{d_{100}}\right)^2
$$

Le doublement de la distance fait donc apparaître le facteur $(1/2)^2$.

$$
\boxed{I_{100}=\frac{I_{50}}4}
$$

La **proposition c** est correcte.

### Q3

> [!INDICATION]
> Soustraire les deux expressions logarithmiques du niveau. Réunir les logarithmes pour faire apparaître le rapport établi à la Q2.

#### Solution

La différence $\log_{10}(x)-\log_{10}(y)$ vaut $\log_{10}(x/y)$, d’où la simplification de l’intensité de référence.

$$
L_{100}-L_{50}=10\log_{10}\!\left(\frac{I_{100}}{I_{50}}\right)
$$

Le rapport vaut $1/4$. Le logarithme est négatif, ce qui correspond à une baisse du niveau mesuré.

$$
\boxed{L_{100}-L_{50}\approx -6{,}0\ \mathrm{dB}}
$$

Le niveau à 1 m est donc voisin de 71 dB.

## Deuxième approche — Le contrôle dynamique

### Q4

> [!INDICATION]
> Tracer mentalement l’horizontale au niveau du seuil. Pour chaque maximum qui la franchit, utiliser les graduations de temps pour estimer l’heure de passage.

#### Solution

Sur la figure 3, la ligne de 85 dB se situe à un quart de l’intervalle de 80 à 100 dB au-dessus de la graduation 80 dB. **Trois pics** franchissent ce seuil. La projection de leurs sommets sur l’axe horizontal donne les horaires estimés suivants.

- Vers **7 h 34**.
- Vers **7 h 34 min 45 s**.
- Vers **7 h 35 min 20 s**.

Avec un véhicule à l’origine de chaque pic, on compte **trois véhicules en infraction**. La courbe fournit les dépassements et leurs horaires. Les images et la localisation sonore permettent d’en vérifier l’attribution.

### Q5

> [!INDICATION]
> Calculer l’intensité totale reçue pour des motos identiques qui contribuent chacune comme la moto isolée. Exprimer ensuite le niveau du groupe et résoudre l’inégalité de seuil.

#### Solution

Sous les hypothèses de contributions sonores indépendantes, égales au point de mesure et de bruit ambiant négligeable, les intensités des $N$ motos s’additionnent.

$$
I_N=N I_{\mathrm{m}}
$$

Dans le logarithme, le produit par $N$ ajoute un terme $10\log_{10}(N)$ au niveau de la moto isolée.

$$
L_N=L_{\mathrm{m}}+10\log_{10}(N)
$$

Avec $L_{\mathrm{m}}=78\ \mathrm{dB}$ et le seuil de 85 dB,

$$
10\log_{10}(N)\le 7
$$

La fonction puissance de base 10 est croissante. On obtient la borne suivante.

$$
N\le 10^{7/10}
$$

La borne vaut environ 5,012. **Le plus grand entier admissible est 5.** Cinq motos atteignent environ $84{,}99\ \mathrm{dB}$ et six motos environ $85{,}78\ \mathrm{dB}$. La conclusion utilise les valeurs nominales de l’énoncé, avec cinq motos au voisinage immédiat du seuil.

### Q6

> [!INDICATION]
> Imaginer plusieurs véhicules entendus au même instant. Dans la figure 2, repérer ce qui permet de localiser le bruit, puis d’associer la mesure à un véhicule visible.

#### Solution

Plusieurs véhicules passant ensemble peuvent produire un niveau global supérieur au seuil tout en respectant chacun ce seuil individuellement. Un bruit extérieur à la circulation peut aussi contribuer à un pic. Ces situations rendent l’identification sur la seule courbe incertaine.

Les quatre microphones de la figure 2 exploitent les différences de temps d’arrivée du son pour en estimer la provenance. La caméra enregistre la scène au même moment. On peut ainsi vérifier, aux trois horaires de la Q4, la présence d’un ou de plusieurs véhicules et rapprocher leur position de la direction d’où provient le bruit. **Le croisement entre images et mesures sonores aide à attribuer les dépassements.**

## Exercice B — Sagittarius A*

**Rappel de cours.** Sur une trajectoire circulaire, l’accélération tangentielle traduit la variation de la norme de la vitesse. L’accélération normale, dirigée vers le centre du cercle, traduit le changement de direction du vecteur vitesse.

### Q1

> [!INDICATION]
> Placer l’astre attracteur au centre du cercle. En un point choisi de l’orbite, tracer le rayon et la tangente. Utiliser la direction de la force d’attraction pour orienter la normale.

#### Solution

On choisit S1 à droite du centre Sgr A* et un déplacement vers le haut au point considéré.

```text
                          ↑ u_T et v
                          │
Sgr A* ●─────────←────────● S1
                u_N et F
```

Le repère de Frenet a pour origine S1. $\vec u_T$ est tangent à l’orbite dans le sens du déplacement, donc $\vec v$ a la même direction et le même sens. $\vec u_N$ est perpendiculaire à $\vec u_T$ et pointe vers le centre du cercle. La force gravitationnelle sur S1 pointe aussi vers Sgr A* et se trace avec son origine en S1.

### Q2

> [!INDICATION]
> Écrire la force gravitationnelle avec le vecteur unitaire dirigé de S1 vers Sgr A*. Faire le bilan des forces sur S1 dans le référentiel d’étude.

#### Solution

On note $m$ la masse de S1. La force exercée par Sgr A* sur S1 est attractive. Avec la normale de Frenet dirigée vers l’astre attracteur, elle s’écrit

$$
\vec F_{\mathrm{Sgr\,A^\ast}\to\mathrm{S1}}=\frac{G M_{A^\ast}m}{R^2}\,\vec u_N
$$

Selon les hypothèses, S1 est soumise à cette seule force. La deuxième loi de Newton dans le référentiel supposé galiléen donne

$$
m\vec a=\vec F_{\mathrm{Sgr\,A^\ast}\to\mathrm{S1}}
$$

Après division par la masse de S1,

$$
\boxed{\vec a=\frac{G M_{A^\ast}}{R^2}\,\vec u_N}
$$

### Q3

> [!INDICATION]
> Dans la décomposition de Frenet, repérer la composante qui renseigne sur la variation de la norme de la vitesse. Calculer cette composante pour l’accélération de la Q2.

#### Solution

Pour le mouvement circulaire considéré, la décomposition de Frenet est

$$
\vec a=\frac{\mathrm{d}v}{\mathrm{d}t}\,\vec u_T+\frac{v^2}{R}\,\vec u_N
$$

L’accélération gravitationnelle ne porte que sur $\vec u_N$. Sa projection sur $\vec u_T$, perpendiculaire à $\vec u_N$, est nulle.

$$
\boxed{\frac{\mathrm{d}v}{\mathrm{d}t}=0}
$$

La norme de la vitesse est constante, tandis que le vecteur vitesse tourne avec la tangente à l’orbite. **Le mouvement circulaire est uniforme.**

### Q4

> [!INDICATION]
> Identifier la composante normale de l’accélération gravitationnelle avec celle du mouvement circulaire. Isoler le carré de la vitesse.

#### Solution

La composante normale du mouvement de S1 découle de la décomposition de Frenet. La Q2 fournit la même composante à partir de l’attraction gravitationnelle.

$$
\frac{v^2}{R}=\frac{G M_{A^\ast}}{R^2}
$$

Après multiplication par $R$, on prend la racine positive, puisque $v$ désigne une norme.

$$
\boxed{v=\sqrt{\frac{G M_{A^\ast}}{R}}}
$$

### Q5

> [!INDICATION]
> Relier $T$ à la longueur d’un tour parcouru à vitesse constante. Utiliser les carrés des vitesses pour combiner cette relation avec la Q4.

#### Solution

La distance parcourue en une période est la circonférence du cercle. L’uniformité du mouvement autorise l’expression suivante de la vitesse.

$$
v=\frac{2\pi R}{T}
$$

On égale son carré au carré de la vitesse issu de la gravitation.

$$
\frac{4\pi^2R^2}{T^2}=\frac{G M_{A^\ast}}{R}
$$

Après multiplication par $T^2 R$ et division par $G M_{A^\ast}R^3$, on obtient

$$
\boxed{\frac{T^2}{R^3}=\frac{4\pi^2}{G M_{A^\ast}}}
$$

Le rapport dépend de la masse de l’astre attracteur, commune aux étoiles de l’amas dans cette étude.

### Q6

> [!INDICATION]
> Examiner l’allure du graphe de $T^2$ en fonction de $a^3$. Déterminer quelle propriété des rapports $T^2/a^3$ est suggérée par la position des cinq points.

#### Solution

Les cinq points de la figure 1 sont proches de la droite de modélisation passant par l’origine. Ce passage par l’origine indique une proportionnalité. Le coefficient directeur représente la valeur commune du rapport $T^2/a^3$.

Pour des orbites elliptiques autour du même astre dominant, la troisième loi de Kepler s’écrit avec le demi-grand axe $a$.

$$
\boxed{\frac{T^2}{a^3}=\frac{4\pi^2}{G M_{A^\ast}}}
$$

Quand l’ellipse est un cercle, son demi-grand axe est son rayon. La relation de la Q5 se retrouve ainsi comme cas particulier. **Les mesures des cinq étoiles sont cohérentes avec la généralisation aux orbites elliptiques.**

### Q7

> [!INDICATION]
> Identifier le coefficient de la droite de modélisation avec celui de la loi de Kepler. Exprimer ensuite la masse estimée en unités de masse solaire et la situer dans les intervalles de l’énoncé.

#### Solution

Le coefficient directeur de la figure 1 est $k=7{,}342\times 10^{-26}\ \mathrm{s^2\cdot m^{-3}}$. Il représente le rapport $T^2/a^3$ du modèle.

$$
k=\frac{4\pi^2}{G M_{A^\ast}}
$$

$$
M_{A^\ast}=\frac{4\pi^2}{Gk}
$$

On applique l’expression avec la constante gravitationnelle donnée.

$$
\frac{4\pi^2}{6{,}67\times10^{-11}\times7{,}342\times10^{-26}}\approx 8{,}06\times10^{36}
$$

La masse estimée est d’environ $8{,}06\times10^{36}\ \mathrm{kg}$. On la divise par $M_S$ pour exprimer le résultat en masses solaires.

$$
\boxed{\frac{M_{A^\ast}}{M_S}\approx 4{,}05\times10^6}
$$

- **Mesure de 2002.** L’intervalle donné va de 2,2 à 5,2 millions de masses solaires. L’estimation appartient à cet intervalle.
- **Mesure de 2021.** L’intervalle donné va de 4,29 à 4,31 millions de masses solaires. L’estimation se situe en dessous de cet intervalle, avec un écart d’environ 6 % par rapport à la valeur centrale.

L’énoncé fournit une pente sans incertitude associée. La comparaison situe l’estimation par rapport aux valeurs publiées dans le sujet. Pour évaluer la compatibilité statistique des estimations, il faudrait aussi connaître l’incertitude de la masse tirée de l’ajustement.

## Bilan

Pour vérifier une exigence technique, relever d’abord la grandeur, son unité et son seuil, puis comparer une valeur obtenue pour des conditions définies. Le freinage illustre le choix du repère avant toute projection. Le levage illustre le choix de l’arbre sur lequel associer couple et vitesse dans un bilan de puissance.

En acoustique, passer par les intensités pour combiner plusieurs sources, puis revenir au niveau en décibels pour tester le seuil. En mécanique orbitale, projeter l’accélération dans le repère de Frenet pour établir l’uniformité du mouvement. La pente de la droite représentant $T^2$ en fonction de $a^3$ permet d’estimer la masse de l’astre attracteur. On compare ensuite cette masse aux mesures de référence.
