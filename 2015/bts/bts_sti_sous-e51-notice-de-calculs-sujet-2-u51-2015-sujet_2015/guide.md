# BTS STI — sous e51 notice de calculs sujet 2 — u51 2015 sujet 2015 · Corrigé guidé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | GPT-6.3 Astra | max · standard | non renseignée | — |
| Révision | Claude Haiku 5.5 | max · standard | 20/12/2026 | [voir le diff](https://github.com/knoel99/corriges-concours/commit/fd86f6e4e561f76fefa6884402cdf83c7898c95a#diff-68e9935c78759ce44e4dde93d029152b4ff1fca6c99916f7d9273de52be5c574) |

## Présentation du sujet

Le **BTS Aménagement finition** de 2015 consacre les 15 questions de la sous-épreuve E51 à un caisson de 1,80 m de large contenant 24 bidons d’huile. Deux pattes supérieures le retiennent contre la cloison. Le poids agit en avant de celle-ci. Comment cette charge verticale peut-elle arracher les fixations et fléchir un montant M48 ?

L’épreuve dure **2 h**, avec calculatrice et sans document personnel. Le dossier réponse est à joindre à la copie.

| Questions | Travail | Temps conseillé |
|---|---|---:|
| Q1 à Q3 | Calculer les poids du MDF et de l’huile | 10 min |
| Q4 et Q5 | Isoler le caisson et consulter la fiche des chevilles | 25 min |
| Q6 à Q9 | Isoler le montant, calculer les réactions et tracer les diagrammes sur le DR1 | 50 min |
| Q10 à Q12 | Compléter le DR2 et vérifier la contrainte de flexion | 20 min |
| Q13 à Q15 | Lire la déformée, vérifier la flèche et proposer un renfort | 15 min |

Prévoir du temps pour le changement de solide isolé en Q6 et le découpage de la section en Q10. En cas de blocage, on peut reprendre en Q11 avec l’inertie fournie ou en Q13 avec le graphique du DT6.

## 1 – Étude de la charge du caisson

**Rappel de cours.** On multiplie le volume de matière par la masse volumique pour obtenir la masse. Le poids en newtons se déduit de la masse en kg avec $g=10\,\mathrm{m/s^2}$. Un décanewton vaut dix newtons.

### Q1

> [!INDICATION]
> Le DT1.A permet de distinguer le volume extérieur du meuble et celui des panneaux. Lequel intervient dans le calcul de la masse ?

> [!INDICATION]
> Dans le tableau « Propriétés mécaniques » du DT2, croiser la ligne de masse volumique moyenne avec la colonne contenant l’épaisseur des panneaux.

#### Solution

Multiplier les trois dimensions du meuble inclurait le vide des casiers. Le DT1.A donne directement $0{,}12\,\mathrm{m^3}$ de MDF. Pour 30 mm d’épaisseur, on lit $710\,\mathrm{kg/m^3}$ dans la colonne 22 à 30 mm du DT2.

$$m_p=\rho_{\mathrm{MDF}}V_{\mathrm{MDF}}$$

$$m_p=710\times0{,}12\,\mathrm{kg}$$

$$m_p=85{,}2\,\mathrm{kg}$$

Le poids propre du caisson vide s’en déduit.

$$P_p=m_pg$$

$$P_p=852\,\mathrm{N}$$

$$\boxed{P_p=85{,}2\,\mathrm{daN}}$$

> [!PIEGE]
> La masse en kg et le poids en daN ont ici la même valeur numérique. Cette coïncidence tient à $g=10\,\mathrm{m/s^2}$ combiné à $1\,\mathrm{daN}=10\,\mathrm{N}$. Les deux grandeurs gardent des unités différentes.

### Q2

> [!INDICATION]
> Additionner les capacités des bidons pleins. Dans quelle unité faut-il exprimer le volume pour employer la masse volumique de l’huile ?

#### Solution

Seule l’huile intervient dans la charge d’exploitation puisque le poids des emballages est négligé. Pour $n$ bidons de capacité $v$, le volume total est

$$V_{\mathrm{huile}}=nv$$

Les 24 bidons de 5 L contiennent 120 L. Un mètre cube contient 1 000 L, d’où

$$V_{\mathrm{huile}}=0{,}120\,\mathrm{m^3}$$

La masse volumique de l’huile est de $920\,\mathrm{kg/m^3}$.

$$P_e=\rho_{\mathrm{huile}}V_{\mathrm{huile}}g$$

$$P_e=920\times0{,}120\times10\,\mathrm{N}$$

$$\boxed{P_e=110{,}4\,\mathrm{daN}}$$

> [!METHODE]
> À volumes égaux, l’huile, plus dense que le MDF, doit peser davantage. Cette comparaison aide à détecter une erreur de conversion des litres.

### Q3

> [!INDICATION]
> Faire le bilan des poids qui s’exercent sur le meuble chargé avant de répartir les efforts entre les deux côtés.

#### Solution

Le poids propre et le poids de l’huile sont dirigés vers le bas. On additionne leurs intensités dans la même unité.

$$P_t=P_p+P_e$$

$$P_t=(85{,}2+110{,}4)\,\mathrm{daN}$$

$$\boxed{P_t=195{,}6\,\mathrm{daN}}$$

Cela représente **1 956 N** pour l’ensemble du caisson chargé.

## 2 – Choix des fixations du caisson

**Rappel de cours.** À l’équilibre, la somme des forces extérieures et la somme de leurs moments en un même point sont nulles. En statique plane, le bras de levier d’une force est la distance perpendiculaire du point choisi à sa droite d’action.

### Q4

> [!INDICATION]
> En vue de côté, les deux pattes du DT1.B se superposent. Préciser si le bilan porte sur le meuble entier ou sur une seule moitié.

> [!INDICATION]
> Choisir le point de contact inférieur avec la cloison pour écrire l’équilibre des moments. Repérer les forces qui passent par ce point, puis distinguer la profondeur du meuble de la distance entre la cloison et la verticale de G.

#### Solution

Pour **le caisson entier**, le schéma impose $P_t=1\,920\,\mathrm{N}$. La charge centrée se répartit symétriquement entre les pattes. On note $F_x$ et $F_y$ les intensités des composantes exercées par une patte sur le caisson. Les tractions vers la cloison s’opposent au basculement autour du contact bas $O$.

| Action sur le caisson | Bras de levier en $O$ | Moment, sens antihoraire positif |
|---|---:|---:|
| Poids vertical en G | $e=0{,}20\,\mathrm{m}$ | $-P_t e$ |
| Traction horizontale de chaque patte | $H=0{,}70\,\mathrm{m}$ | $+F_xH$ par patte |
| Efforts verticaux des pattes | 0 | 0 |
| Appui inférieur en O | 0 | 0 |

Le centre de gravité est à mi-profondeur du caisson de 0,40 m. Sa cote verticale de 0,35 m n’intervient pas dans le moment du poids. L’équilibre en $O$ donne

$$2F_xH-P_t e=0$$

$$F_x=\frac{P_t e}{2H}$$

$$F_x=\frac{1\,920\times0{,}20}{2\times0{,}70}\,\mathrm{N}$$

$$F_x\simeq274{,}3\,\mathrm{N}$$

$$\boxed{F_x\simeq27{,}4\,\mathrm{daN}\ \text{par fixation}}$$

L’action est dirigée vers la cloison sur le meuble, et vers le meuble sur la cheville. L’équilibre vertical donne aussi

$$2F_y-P_t=0$$

$$F_y=96\,\mathrm{daN}$$

**Lien avec la partie 3.** Si l’on reprend les 1 956 N de Q3 dans la formule de $F_x$, on trouve 279,43 N, soit 27,9 daN au dixième. C’est la valeur que le sujet fournit pour la suite.

> [!PIEGE]
> Avec le poids total, il faut compter les moments des deux tractions. Avec le demi-poids, il faut compter une seule traction. Appliquer les deux partages successivement diviserait l’effort par deux une seconde fois.

### Q5

> [!INDICATION]
> Repérer le matériau dans lequel le fabricant a effectué les essais et la nature exacte de la grandeur annoncée en daN.

> [!INDICATION]
> Comparer les familles de chevilles en traction axiale. Pour passer d’une famille à une référence, distinguer sur le croquis du DT3.B l’épaisseur serrée et celle de la pièce fixée.

#### Solution

Le DT3.A présente des chevilles métalliques à expansion pour corps creux. Le DT3.B donne les valeurs de rupture moyenne en traction axiale sur BA13.

| Type | Rupture moyenne en traction axiale |
|---|---:|
| HM 4 | 35 daN |
| HM 5, HM 6, HM 8 | 65 daN |

Les deux valeurs dépassent les 27,4 daN calculés, ainsi que les 27,9 daN repris en partie 3. La HM 4 ne donne qu’un rapport d’environ 1,25 entre sa rupture moyenne (35 daN) et 27,9 daN, contre environ 2,3 pour la HM 5 (65 daN). Je propose la **HM 5**, de plus petit diamètre parmi les trois types donnés à 65 daN.

Par exemple, la **HM 5 × 37 S** avec vis (article 62310) serre de 6 à 15 mm et accepte une pièce d’au plus 19 mm. Le DT3.B indique un perçage de diamètre 10 mm et de profondeur minimale 47 mm. Il faut vérifier ces cotes et le dégagement pour l’expansion au droit de la patte.

**Le choix reste conditionnel.** La plaque de BA13 a rompu lors des essais. Ces moyennes ne donnent ni la capacité admissible dans le support réel ni la tenue en présence des 96 daN de cisaillement par fixation. La justification se limite donc au choix d’une famille pour l’arrachement.

> [!METHODE]
> Sur le dessin du fabricant, $d_p$ désigne l’épaisseur que la cheville serre entre sa tête et ses branches déployées. La cote $t_{\mathrm{fix}}$ concerne la pièce rapportée. Les 30 mm du MDF ne renseignent pas l’épaisseur de la patte du DT1.B.

## 3 – Vérification de la résistance d’un montant

On isole le montant le plus sollicité du DT1.A. **Rappel de cours.** Deux actions réciproques ont même droite d’action, même intensité et des sens opposés. Il faut donc retourner les flèches exercées sur le caisson pour charger le montant.

### Q6

> [!INDICATION]
> Reporter les cotes du DT4 depuis A. Faire tourner tout le dessin, flèches comprises, pour obtenir le DR1.

> [!INDICATION]
> Quelles translations chaque liaison empêche-t-elle ? La rotation est-elle libre ?

#### Solution

On mesure $s$ du plafond A vers le sol B. Entre les deux, on place la fixation haute C puis le contact bas D du caisson. Sur le DT4, les longueurs successives valent 0,80 m, 0,70 m et 1,00 m.

$$L=AC+CD+DB$$

$$L=2{,}50\,\mathrm{m}$$

L’axe $x$ est orienté de la cloison vers le meuble, l’axe $y$ vers le plafond. Sur le DR1, ils pointent respectivement vers le haut et vers la gauche.

Les deux forces imposées de 27,9 daN concernent déjà **un seul montant**. On néglige les efforts verticaux de cisaillement et on retient pour la flexion les seules actions transversales représentées au DT6.

| Point | $s$ (m) | Action mécanique sur le montant | Sens sur le DR1 |
|---|---:|---|---|
| A | 0 | Appui simple, une composante $A_x$ | Vers le bas, sens supposé |
| C | 0,80 | Arrachement de 27,9 daN | Vers le haut |
| D | 1,50 | Poussée de 27,9 daN | Vers le bas |
| B | 2,50 | Pivot, composantes $B_x$ et $B_y$ | Vers le haut et vers A, sens supposés |

**Schéma d’isolement à reporter sur le DR1**

```text
              27,9 daN                            B_x
                 ↑                                 ↑
 A ──────────────C─────────────D───────────────────B ← B_y
 ↓                             ↓
 A_x                           27,9 daN
 0             0,80          1,50                2,50  s (m)
```

Les deux liaisons permettent la rotation, donc ne transmettent aucun moment. Il reste trois composantes de force à déterminer.

### Q7

> [!INDICATION]
> Les deux actions du caisson se compensent-elles en force et en moment ?

> [!INDICATION]
> Écrire le moment en A pour éliminer la réaction de cet appui. Projeter ensuite l’équilibre des forces sur les deux axes.

#### Solution

Les deux forces $F=27{,}9\,\mathrm{daN}$ forment un couple. On choisit le sens antihoraire positif sur le DR1. Par rapport à A, la force en C a un moment positif et celle en D un moment négatif.

$$\sum M_A=F\,AC-F\,AD+B_xL$$

À l’équilibre, cette somme s’annule. La différence des bras de levier vaut $CD$, d’où

$$B_x=\frac{F\,CD}{L}$$

$$B_x=\frac{27{,}9\times0{,}70}{2{,}50}\,\mathrm{daN}$$

$$\boxed{B_x=+7{,}812\,\mathrm{daN}}$$

En projection transversale,

$$A_x+F-F+B_x=0$$

$$\boxed{A_x=-7{,}812\,\mathrm{daN}}$$

En projection axiale, le pivot est seul à pouvoir exercer une force dans le modèle adopté.

$$\boxed{B_y=0}$$

Sur le DT4, **A pousse le montant vers la gauche et B vers la droite**.

> [!METHODE]
> Les deux couples doivent se compenser. Le couple du caisson vaut en intensité $27{,}9\times0{,}70$, soit 19,53 daN·m. Les réactions fournissent $7{,}812\times2{,}50$, soit la même intensité en sens inverse.

### Q8

> [!INDICATION]
> Faire une coupure dans chaque intervalle AC, CD et DB. Recenser les forces sur le tronçon de gauche.

> [!INDICATION]
> Quelle forme ont les diagrammes entre deux charges ponctuelles ? Lequel présente un saut au passage de chaque charge ?

#### Solution

On choisit pour $V$ et $M$ les actions du tronçon droit sur le tronçon gauche. À la coupe, le tranchant positif pointe vers le haut du DR1 et le moment positif tourne en sens antihoraire.

**1. Tracer les paliers de tranchant.** L’équilibre du tronçon gauche donne

$$V(s)=-\sum_{i\text{ à gauche}}F_{i,x}$$

Chaque saut est l’opposé de la force franchie. Par exemple, en C on retranche 27,9 daN au palier précédent.

| Position | $V$ à gauche (daN) | Saut de $V$ (daN) | $V$ à droite (daN) |
|---|---:|---:|---:|
| A | 0 | +7,812 | +7,812 |
| C | +7,812 | −27,900 | −20,088 |
| D | −20,088 | +27,900 | +7,812 |
| B | +7,812 | −7,812 | 0 |

**2. Calculer les ordonnées du moment.** Avec cette convention de signes, l’équilibre d’une portion de poutre donne

$$\frac{\mathrm dM}{\mathrm ds}=-V$$

La variation du moment est l’opposé de l’aire algébrique sous chaque palier de longueur $\Delta s$.

$$\Delta M=-V\Delta s$$

Le moment part de zéro en A et reste continu en C et D faute de couple ponctuel.

$$M_C=-7{,}812\times0{,}80\,\mathrm{daN\,m}$$

$$\boxed{M_C=-6{,}2496\,\mathrm{daN\,m}}$$

$$M_D=(-6{,}2496+20{,}088\times0{,}70)\,\mathrm{daN\,m}$$

$$\boxed{M_D=+7{,}812\,\mathrm{daN\,m}}$$

De D à B, on perd $7{,}812\times1{,}00$ daN·m. On retrouve bien un moment nul au pivot.

**3. Relier les points.** Le moment varie linéairement sur chaque intervalle, avec $s$ en mètres.

| Intervalle | $V$ (daN) | $M(s)$ (daN·m) |
|---|---:|---|
| AC | $+7{,}812$ | $-7{,}812s$ |
| CD | $-20{,}088$ | $-6{,}2496+20{,}088(s-0{,}80)$ |
| DB | $+7{,}812$ | $7{,}812(2{,}50-s)$ |

La croix repère l’annulation du moment sur CD.

$$s_0=AC+\frac{\lvert M_C\rvert}{\lvert V_{CD}\rvert}$$

$$s_0=\left(0{,}80+\frac{6{,}2496}{20{,}088}\right)\mathrm{m}$$

$$s_0\simeq1{,}111\,\mathrm{m}$$

**Diagrammes à reporter sur le DR1**

```text
V (daN)    A               C             D                   B
  +7,812   ┌───────────────┐             ┌───────────────────┐
       0 ──┘               │             │                   └──
                           │             │
 −20,088                   └─────────────┘
           0             0,80          1,50                2,50  s (m)

M (daN·m)  A               C             D                   B
  +7,812                                 ●
                                        ╱  ╲
                                       ╱     ╲
                                      ╱         ╲
                                     ╱            ╲
                                    ╱                ╲
                                   ╱                   ╲
                                  ╱                       ╲
       0   ●─────────────────────×───────────────────────────●
              ╲                 ╱
                ╲              ╱
                   ╲          ╱
                      ╲      ╱
                        ╲   ╱
 −6,2496                   ●
           0             0,80          1,50                2,50  s (m)
```

> [!PIEGE]
> Le palier central descend juste sous la graduation −20 daN du DR1. Garder sa valeur exacte pour le calcul des aires et vérifier que le moment s’annule en B.

### Q9

> [!INDICATION]
> Comparer les deux pointes du diagramme en valeur absolue. Écrire ensuite la majoration demandée comme la somme de la valeur initiale et d’une fraction de cette valeur.

#### Solution

Les extrema d’un tracé affine par morceaux se trouvent aux extrémités des segments. Le moment est nul aux appuis. En module, il atteint 6,2496 daN·m en C et 7,812 daN·m en D.

On majore donc de 35 % le moment **en D, à 1,50 m de A**.

$$M_{f,\max}=(1+0{,}35)\lvert M_D\rvert$$

$$M_{f,\max}=1{,}35\times7{,}812\,\mathrm{daN\,m}$$

$$\boxed{M_{f,\max}=10{,}5462\,\mathrm{daN\,m}}$$

> [!METHODE]
> Réserver la majoration au calcul de contrainte. On conservera la flèche lue au DT6 sans la majorer.

## 4 – Vérification d’un montant à la contrainte de flexion

On étudie le profilé ouvert du DT5. **Rappel de cours.** Pour une section homogène, chaque rectangle contribue au barycentre en proportion de son aire. Pour l’inertie autour de $Gz$, on tient aussi compte du carré de sa distance à cet axe.

### Q10

> [!INDICATION]
> Quel axe de symétrie lit-on sur le DR2 ? Quelle coordonnée de G reste à calculer ?

> [!INDICATION]
> Partager la coupe en cinq rectangles. Si les ailes sont prises sur toute la largeur, comment déterminer la hauteur libre de chaque partie verticale ?

> [!INDICATION]
> Distinguer la coordonnée utilisée pour le barycentre de la distance à l’axe de flexion dans le théorème de Huygens.

#### Solution

**Repère.** Sur le DR2, $O$ est à mi-hauteur sur la face extérieure de l’âme. $Y$ monte le long de cette face et $Z$ pointe vers l’ouverture, à droite. Par symétrie autour de $OZ$,

$$\boxed{Y_G=0}$$

L’âme à gauche brise la symétrie gauche-droite. Il reste à calculer $Z_G$.

**Découpage.** Avec les cotes extérieures du DT5 et l’épaisseur $t=0{,}59\,\mathrm{mm}$, on attribue les quatre coins aux ailes horizontales. Les dimensions des rectangles à angles vifs sont en mm.

| Partie | Largeur $b_i$ suivant $Z$ | Hauteur $h_i$ suivant $Y$ | Nombre |
|---|---:|---:|---:|
| Âme verticale à gauche | 0,59 | $46{,}5-2t$, soit 45,32 | 1 |
| Ailes horizontales | 36 | 0,59 | 2 |
| Retours verticaux à droite | 0,59 | $6-t$, soit 5,41 | 2 |

Mesurées depuis $OY$, les coordonnées $z_i$ des centres valent $t/2$ pour l’âme, 18 mm pour les ailes et $36-t/2$ pour les retours.

**Distances et inerties.** L’axe $Gz$ coïncide avec $OZ$. Le centre de l’âme est sur cet axe. Chaque aile a son centre à une demi-épaisseur du bord extérieur.

$$d_{\mathrm{aile}}=\frac{46{,}5}{2}-\frac{t}{2}$$

$$d_{\mathrm{aile}}=22{,}955\,\mathrm{mm}$$

Pour un retour, on retranche à la demi-hauteur une épaisseur d’aile et la moitié du retour libre.

$$d_{\mathrm{retour}}=\frac{46{,}5}{2}-t-\frac{6-t}{2}$$

$$d_{\mathrm{retour}}=19{,}955\,\mathrm{mm}$$

L’aire et le moment quadratique d’un rectangle autour de son propre axe horizontal sont donnés par

$$S_i=b_i h_i$$

$$I_{iz}=\frac{b_i h_i^3}{12}$$

Le théorème de Huygens ajoute à cette inertie le terme de transport $S_i d_z^2$, où $d_z$ est la distance du centre du rectangle à l’axe $Gz$. Par exemple, pour une aile,

$$I_{\mathrm{aile},z}=\frac{36\times0{,}59^3}{12}\,\mathrm{mm^4}$$

$$S_{\mathrm{aile}}d_{\mathrm{aile}}^2=21{,}24\times22{,}955^2\,\mathrm{mm^4}$$

**Tableau du DR2.** La dernière colonne sert à calculer le barycentre. Les sommes sont effectuées avec les valeurs non arrondies.

| Élément | $I_{iz}$ (mm⁴) | $d_z$ (mm) | $S_i$ (mm²) | $S_i d_z^2$ (mm⁴) | $z_i$ (mm) |
|---|---:|---:|---:|---:|---:|
| Âme | 4 576,574 | 0 | 26,7388 | 0 | 0,295 |
| Aile haute | 0,616 | 22,955 | 21,2400 | 11 192,036 | 18 |
| Aile basse | 0,616 | 22,955 | 21,2400 | 11 192,036 | 18 |
| Retour haut | 7,785 | 19,955 | 3,1919 | 1 271,021 | 35,705 |
| Retour bas | 7,785 | 19,955 | 3,1919 | 1 271,021 | 35,705 |
| **Totaux** | **4 593,376** | | **75,6026** | **24 926,115** | |

**Position du centre.** On additionne les produits $S_i z_i$ pour obtenir le moment statique par rapport à $OY$.

$$\sum_i S_i z_i\simeq1\,000{,}4615\,\mathrm{mm^3}$$

$$Z_G=\frac{\sum_i S_i z_i}{\sum_i S_i}$$

$$\boxed{Z_G\simeq13{,}23\,\mathrm{mm}}$$

Le centre se situe donc sur $OZ$, à gauche du milieu de la largeur, du côté de l’âme.

**Moment quadratique de la section.** En additionnant les deux colonnes en mm⁴,

$$I_{Gz}=\sum_i\left(I_{iz}+S_i d_z^2\right)$$

$$I_{Gz}\simeq(4\,593{,}376+24\,926{,}115)\,\mathrm{mm^4}$$

$$\boxed{I_{Gz}\simeq29\,519{,}49\,\mathrm{mm^4}}$$

La valeur du découpage diffère de l’inertie imposée en Q11, que l’on utilisera pour la contrainte.

> [!PIEGE]
> La formule du rectangle élève au cube la dimension perpendiculaire à l’axe. L’inertie propre d’une aile est très petite, mais sa distance à l’axe est grande. Les deux ailes fournissent à elles seules plus de 22 000 mm⁴ par le terme de transport.

### Q11

> [!INDICATION]
> Identifier les fibres les plus éloignées de $Gz$. Quelle cote du dessin détermine leur distance à cet axe ?

> [!INDICATION]
> Quelle unité choisir pour le moment afin d’obtenir des N/mm² ? Convertir séparément force et longueur.

#### Solution

**Rappel de cours.** En flexion simple, la contrainte normale est proportionnelle à la distance algébrique $y$ à l’axe neutre.

$$\sigma(y)=-\frac{M_f y}{I_{Gz}}$$

Les deux fibres extrêmes sont à la même distance de cet axe. La coupe du DR2 donne une hauteur totale de 46,5 mm.

$$\nu=\frac{h}{2}$$

$$\nu=23{,}25\,\mathrm{mm}$$

On prend $I_{Gz}=25\,520\,\mathrm{mm^4}$ conformément à la consigne. Un daN vaut 10 N et un mètre vaut 1 000 mm. Il faut donc multiplier le moment de Q9 par 10 000.

$$M_{f,\max}=105\,462\,\mathrm{N\,mm}$$

La contrainte de la fibre située à $+\nu$ dans la section D vaut

$$\sigma_m=-\frac{M_{f,\max}}{I_{Gz}/\nu}$$

$$\sigma_m=-\frac{105\,462\times23{,}25}{25\,520}\,\mathrm{N/mm^2}$$

$$\boxed{\sigma_m\simeq-96{,}1\,\mathrm{MPa}}$$

Cette fibre est comprimée. La fibre opposée est tendue à **+96,1 MPa**. Le module de la contrainte est identique des deux côtés.

### Q12

> [!INDICATION]
> Comment comparer des contraintes de signes opposés à une même limite positive ?

#### Solution

La condition à vérifier porte sur la valeur absolue maximale.

$$\lvert\sigma_m\rvert\leq\sigma_{\mathrm{adm}}$$

$$96{,}1\,\mathrm{MPa}<235\,\mathrm{MPa}$$

La section est sollicitée à environ 41 % de la limite donnée. **Le montant résiste en flexion sous le moment majoré.**

> [!PIEGE]
> Comparer directement une contrainte négative à une limite positive conduirait à accepter toute compression, quelle que soit son intensité.

## 5 – Vérification de la déformée du montant

**Rappel de cours.** La flèche est un déplacement transversal. Une poutre peut résister aux efforts tout en se déformant excessivement. On vérifie donc aussi sa rigidité.

### Q13

> [!INDICATION]
> Replacer le DT6 dans le sens du DT4, plafond en haut. Repérer la droite initiale du montant et chercher la plus grande distance horizontale qui la sépare de la courbe.

> [!INDICATION]
> Le DT6 porte une cote en mètres et une indication en millimètres. Laquelle localise une section le long du montant ?

#### Solution

La courbe du DT6 rejoint l’axe vertical en pointillés aux deux appuis. Elle s’écarte d’abord légèrement vers le caisson, recoupe l’axe près de la fixation haute, puis s’éloigne davantage vers la gauche. La déformée est **en S**.

La croix situe la flèche maximale entre D et B, à environ **0,848 m au-dessus de B**. L’abscisse depuis A sur le DR1 s’en déduit.

$$s_f=L-0{,}848\,\mathrm{m}$$

$$s_f\simeq1{,}652\,\mathrm{m}$$

On lit sur le DT6 la valeur absolue du déplacement maximal.

$$\boxed{f_{\max}=6{,}37\,\mathrm{mm}}$$

> [!METHODE]
> Le maximum du moment se trouve en D, à 1,50 m de A. Le maximum de déplacement est légèrement plus bas. Sur la déformée, c’est la tangente parallèle à l’axe initial qui repère un extremum du déplacement transversal.

### Q14

> [!INDICATION]
> Identifier les deux points qui bornent la portée du montant. Exprimer cette portée dans la même unité que la flèche lue sur le DT6.

#### Solution

La longueur de référence est la distance de l’appui A au pivot B, soit 2 500 mm. La hauteur du caisson ne couvre qu’une partie de cette portée.

$$f_{\mathrm{adm}}=\frac{L}{300}$$

$$f_{\mathrm{adm}}=\frac{2\,500}{300}\,\mathrm{mm}$$

$$f_{\mathrm{adm}}\simeq8{,}33\,\mathrm{mm}$$

La flèche fournie par le calcul de déformée vérifie

$$6{,}37\,\mathrm{mm}<8{,}33\,\mathrm{mm}$$

**Le critère de flèche est respecté.** La marge est d’environ 1,96 mm, soit près de 24 % de la valeur admissible.

### Q15

> [!INDICATION]
> Conserver la position du caisson et la nature de l’acier. Sur quelle propriété géométrique de la section peut-on agir pour réduire la déformation ?

#### Solution

À portée, appuis et charges identiques, la flèche d’une poutre de section constante en flexion élastique varie en raison inverse de sa rigidité $EI_{Gz}$. Pour un même acier, on peut donc augmenter le moment quadratique.

Je propose de **doubler le montant M48 sur toute sa hauteur, de A à B**, en assemblant deux profilés dos à dos. Un renfort limité au droit de la fixation haute n’agirait guère sur la zone de flèche maximale, à 1,65 m de A. La fixation doit transmettre l’effort aux deux profilés afin qu’ils travaillent ensemble.

Dans le modèle idéal de deux montants identiques se partageant également la charge, la rigidité totale double. À titre d’estimation dans ce modèle,

$$f_{\mathrm{double}}\simeq\frac{f_{\max}}{2}$$

$$f_{\mathrm{double}}\simeq3{,}19\,\mathrm{mm}$$

Cette estimation suppose une liaison et un partage des efforts efficaces, sur toute la portée entre A et B. Le montant simple satisfait déjà au critère de Q14.

## Bilan

- **Statique.** Le poids agit à 0,20 m de la cloison. La traction et l’appui s’équilibrent en force et produisent un couple de bras 0,70 m sur le montant.
- **Diagrammes.** Vérifier le retour du tranchant à zéro après B et la compensation des aires algébriques des paliers entre deux appuis sans moment.
- **Section mince.** Les ailes contribuent fortement à l’inertie grâce à leur éloignement de l’axe neutre.
- **Conclusion.** Le montant respecte les limites de contrainte et de flèche. L’essai de rupture sur BA13 laisse ouverte la vérification des chevilles sous les efforts combinés.
