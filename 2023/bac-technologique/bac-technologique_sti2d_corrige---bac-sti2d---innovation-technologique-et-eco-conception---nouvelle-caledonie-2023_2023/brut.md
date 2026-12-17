# Bac technologique STI2D — Innovation technologique et éco-conception, Nouvelle-Calédonie 2023 · Corrigé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | GPT-6.3 Astra | max · standard | non renseignée | — |
| Révision | GPT-6.2 Sol | ultra · standard | 15/12/2026 | [voir le diff](https://github.com/knoel99/corriges-concours/commit/0091a3efc0d7f4c12338ddabbc16e0b0933e2c0b#diff-458dc376203d1745a0a74e5134e742b88ff014de660d61c97c216dc649b655be) |

## Présentation du sujet

À Morsbach, le Sydeme collecte ensemble les sacs de trois couleurs puis les sépare par tri optique. Les sacs verts alimentent la filière de méthanisation, les sacs orange celle du recyclage et les sacs bleus celle des déchets résiduels.

L’épreuve dure **4 h** et comporte **31 questions**. La partie commune (2 h 30) porte sur le bilan environnemental, la cadence de tri, la commande des trappes et la production photovoltaïque. La partie spécifique ITEC (1 h 30) étudie l’auge et la motorisation du convoyeur à vis d’Archimède.

## Partie commune — Le centre de tri multiflux (12 points)

## Partie 1 — La collecte multiflux simultanée présente-t-elle un intérêt environnemental ?

### Q1.1
#### Solution

D’après le DT2, le site reçoit 760 t par jour de collecte pendant 5 jours par semaine et 52 semaines par an. Pour une masse annuelle totale $M$ et une fraction massique $f$, la masse du flux vaut $M_f=fM$. On obtient le DR1 suivant.

```text
Flux de déchets       Calcul           Part  Masse (t/an)
────────────────────  ──────────────  ─────  ────────────
Tous les sacs         760 × 5 × 52    100 %       197 600
Biodéchets (vert)     197 600 × 0,26   26 %        51 376
Recyclables (orange)  197 600 × 0,34   34 %        67 184
Résiduels (bleu)      197 600 × 0,40   40 %        79 040
```

Le site collecte ainsi **197 600 tonnes par an**, dont **67 184 tonnes de recyclables**.

### Q1.2
#### Solution

Le camion roule au **biométhane**. La figure 1 indique que l’usine de méthanisation, alimentée par les biodéchets des sacs verts, fournit ce carburant au camion.

### Q1.3
#### Solution

On reporte sur le DR1 la consommation d’énergie non renouvelable sur **50 ans**, en équivalents-jours de consommation d’un Européen moyen. Les lectures du DT3 sont approchées. On additionne les contributions avec leur signe.

```text
Collecte              Transport  Production  Total sur 50 ans
────────────────────  ─────────  ──────────  ────────────────
Classique             1 950 000           0         1 950 000
Multiflux simultanée    400 000  −1 250 000          −850 000
```

La consommation nette passe de **1 950 000 à −850 000 équivalents-jours**.

La valeur négative de la production correspond à l’énergie non renouvelable que la valorisation des déchets permet d’éviter.

### Q1.4
#### Solution

Le ramassage simultané limite les tournées. La consommation non renouvelable imputée au transport baisse d’environ $1-400\,000/1\,950\,000$, soit **79 %**. Dans le bilan du DT3, le crédit d’énergie non renouvelable lié au biométhane dépasse la consommation du transport. Pour cet indicateur, la collecte multiflux économise environ **2 800 000 équivalents-jours** sur 50 ans par rapport à la collecte classique.

## Partie 2 — L’exigence de cadence du centre de tri multiflux est-elle vérifiée ?

### Q2.1
#### Solution

Le diamètre du sac est de 0,50 m. Son rayon vaut donc 0,25 m. Pour la sphère qui modélise le sac plein,

$$V_{\mathrm{sac}}=\frac{4\pi R^3}{3}$$

$$V_{\mathrm{sac}}=\frac{4\pi(0{,}25)^3}{3}\ \mathrm{m^3}$$

$$\boxed{V_{\mathrm{sac}}\simeq 0{,}06545\ \mathrm{m^3}}$$

Cela représente **environ 65 L**.

### Q2.2
#### Solution

La déformation et le remplissage partiel des sacs permettent d’en charger 25 % de plus que les 1 384 sacs théoriques indiqués pour une remorque de 90 m³.

$$N_{\text{réel}}=N_{\mathrm{th}}(1+t)$$

$$N_{\text{réel}}=1\,384\times 1{,}25$$

On estime ainsi le chargement à **1 730 sacs par remorque**. Pour la suite, l’énoncé fixe la capacité à 1 800 sacs.

### Q2.3
#### Solution

La figure 2 donne un écart $d$ de 1,5 m entre deux sacs orange successifs. Un sac toutes les 5 s correspond à un débit de 0,20 sac par seconde et par ligne. Les sacs doivent donc parcourir cet écart en 5 s au plus.

$$v_{\min}=\frac{d}{\Delta t}$$

$$\boxed{v_{\min}=0{,}30\ \mathrm{m\cdot s^{-1}}}$$

### Q2.4
#### Solution

D’après le DT5, le motoréducteur **NORD SK 9052.1 AZBH 132 LH/4 TF** associé à la vis au pas de 510 mm produit une avance de $0{,}3145\ \mathrm{m\cdot s^{-1}}$. Elle dépasse les $0{,}30\ \mathrm{m\cdot s^{-1}}$ requis. **Le modèle 1 convient.** Le modèle 2, limité à $0{,}2295\ \mathrm{m\cdot s^{-1}}$, serait trop lent.

## Partie 3 — La communication avec les chaînes de tri est-elle vérifiée ?

**Étude de la technologie de communication**

### Q3.1
#### Solution

Une trappe orange restée ouverte au démarrage pourrait détourner un sac bleu vers le bac des recyclables avant qu’il n’atteigne sa propre trappe. La fermeture générale place les cinq chaînes dans **un état initial connu, toutes trappes fermées**.

### Q3.2
#### Solution

Le bloc du poste de contrôle du DT6 attribue l’adresse de diffusion **`0x00`** aux cinq chaînes. Le champ de donnée `0x15` commande la fermeture de toutes les trappes. Le DR2 se complète ainsi en hexadécimal.

```text
Début  Adresse  Fonction  Donnée  Contrôle  Fin
─────  ───────  ────────  ──────  ────────  ───
start  00       10        15      XX        end
```

### Q3.3
#### Solution

La trame du DR2 contient l’adresse `0x30`, la fonction `0x06` et la donnée `0x01`. D’après le DT6, on obtient le tableau suivant.

```text
Rubrique du DR2          Réponse
───────────────────────  ───────────────────────
Chaîne concernée         N° 3 (adresse 0x30)
Trappe associée          Sacs orange (bloc 3.1)
Sens de manœuvre         Ouverture (donnée 0x01)
Objectif de tri atteint  Oui
```

**L’objectif est atteint.** La trappe ouverte dirige le sac orange vers le bac des recyclables.

## Partie 3 (suite) — Étude de la fiabilité de la communication par décodage d’une trame Modbus

### Q3.4
#### Solution

Le caractère comprend un bit de départ, huit bits de données, un bit de parité et un bit d’arrêt.

$$n=1+8+1+1$$

Il faut donc **11 bits par octet**. Les huit cases à entourer sur le DR3 sont celles entre crochets, du bit 0 au bit 7 dans l’ordre du temps.

```text
Repos   Départ      Données         Parité   Arrêt   Repos
  1        0     [1 0 0 0 1 0 0 0]    P        1       1
```

### Q3.5
#### Solution

Le DR3 indique une durée $T_b$ de **104,16 µs** par bit. Le débit binaire est l’inverse de cette durée en secondes.

$$D=\frac{1}{T_b}$$

$$D=\frac{1}{104{,}16\times10^{-6}}\ \mathrm{bit\cdot s^{-1}}$$

$$\boxed{D\simeq 9\,600\ \mathrm{bit\cdot s^{-1}}}$$

Sur cette liaison binaire, chaque symbole transporte un bit. **Le débit est conforme aux 9 600 bauds configurés.**

### Q3.6
#### Solution

Entre le début du bit de départ et la fin du bit d’arrêt, la durée vaut

$$T_{\mathrm{car}}=nT_b$$

$$T_{\mathrm{car}}=11\times104{,}16\ \mathrm{\mu s}$$

On obtient **1 145,76 µs**, soit environ **1,146 ms** par octet transmis.

### Q3.7
#### Solution

Les bits 0 et 4 sont les seuls bits de données à 1. Leur nombre est déjà pair. Le **bit de parité vaut 0**. Sur le DR3, le signal reste au niveau bas pendant toute la case de parité, puis remonte à 1 au début du bit d’arrêt.

### Q3.8
#### Solution

Dans le tableau du DR3, on écrit en premier le bit de poids fort.

```text
Rang du bit       7  6  5  4     3  2  1  0
Valeur binaire    0  0  0  1     0  0  0  1
Hexadécimal           1              1
```

L’octet est **`0001 0001`** en binaire. Chaque groupe de quatre bits code 1, d’où **`0x11`** en hexadécimal.

### Q3.9
#### Solution

D’après le DT6, `0x11` commande la **fermeture de la trappe orange**. À l’arrivée du sac bleu sur la chaîne n° 3, cette fermeture empêche sa chute dans le bac orange. **L’ordre reçu est cohérent et la parité est correcte.**

Le contrôle de parité détecte toute inversion d’un nombre impair de bits parmi les données et la parité. Deux inversions peuvent se compenser. L’absence d’erreur détectée ne garantit donc pas l’intégrité de l’octet.

## Partie 4 — Les intérêts économiques et environnementaux des panneaux photovoltaïques sont-ils justifiés ?

### Q4.1
#### Solution

La chaîne de puissance du DR4 est la suivante.

```text
Énergie solaire
    ↓
Convertir  ──  Modules photovoltaïques standard (15 %)
    ↓
Énergie électrique continue (DC)
    ↓
Adapter    ──  Onduleur (96 %)
    ↓
Énergie électrique alternative (AC, 400 V, 50 Hz)
    ↓
Compteur d’énergie
    ↓
Réseau Enedis
```

Le **compteur d’énergie** placé entre l’onduleur et le réseau Enedis mesure en kWh l’énergie injectée. Cette mesure sert à calculer le montant versé au Sydeme.

$$\eta_{\mathrm{global}}=\eta_{\mathrm{PV}}\eta_{\mathrm{ond}}$$

$$\eta_{\mathrm{global}}=0{,}15\times0{,}96$$

$$\boxed{\eta_{\mathrm{global}}=14{,}4\,\%}$$

### Q4.2
#### Solution

La ligne annuelle du DT8 donne **48 575 kWh** d’énergie électrique alternative. La vente au tarif $t$ de 0,19 € par kWh procure une recette annuelle $G$.

$$G=E_{\mathrm{an}}t$$

$$G=48\,575\times0{,}19\ \text{euros par an}$$

$$\boxed{G=9\,229{,}25\ \text{euros par an}}$$

Le temps de retour simple pour un investissement $I$ de 150 000 € vaut

$$T=\frac{I}{G}$$

$$T=\frac{150\,000}{9\,229{,}25}\ \mathrm{ans}$$

On obtient **16,25 ans**, soit environ **16 ans et 3 mois**, à production et tarif constants, hors frais.

### Q4.3
#### Solution

Le facteur d’émission donné est de 80 g de CO₂ par kWh, soit 0,080 kg par kWh. La masse évitée sur un an est

$$m_{\mathrm{CO_2}}=E_{\mathrm{an}}f_{\mathrm{CO_2}}$$

$$m_{\mathrm{CO_2}}=48\,575\times0{,}080\ \mathrm{kg}$$

$$\boxed{m_{\mathrm{CO_2}}=3\,886\ \mathrm{kg}}$$

Cela représente **environ 3,89 t de CO₂ par an**.

### Q4.4
#### Solution

Les **420 m² de toiture** permettent de produire près de 48,6 MWh par an à partir du rayonnement solaire, avec un rendement global de 14,4 %. L’installation évite ainsi environ **3,89 t de CO₂ par an** dans le bilan proposé.

La vente rapporte environ **9 229 € par an**. Il faut un peu plus de 16 ans de recettes pour couvrir l’investissement initial. **L’intérêt environnemental est établi pour l’indicateur étudié. L’intérêt économique dépend de la durée d’exploitation et des coûts d’entretien et de remplacement.**

## Partie spécifique — Innovation technologique et éco-conception (8 points)

## Partie A — La forme de la structure de l’auge est-elle validée au regard du matériau choisi et des contraintes mécaniques ?

### QA.1
#### Solution

Dans le modèle du DTS5 et du DTS6, le mouvement utile des sacs se réduit à une avance suivant l’axe $x$. On complète le DRS1 en prenant le second élément de chaque ligne comme référence.

- **Vis d’Archimède / auge** — **Rotation** autour de $x$. La vis tourne sans se déplacer axialement dans l’auge.
- **Vis d’Archimède / sacs** — **Hélicoïdal** dans le modèle idéal. Par rapport à un sac en translation, la vis tourne et recule d’un pas par tour. Un glissement est possible au contact.
- **Sacs / auge** — **Translation** suivant $x$. Les sacs avancent le long de l’auge.

La **forme hélicoïdale de la spire** lui permet, en tournant, de pousser les sacs dans la direction axiale.

### QA.2
#### Solution

Le bâti 0 réunit l’auge et le carter du motoréducteur M. Le solide 1 réunit l’arbre de sortie et la vis qui lui est solidaire. Le schéma cinématique plan comporte une **liaison pivot motorisée d’axe $x$** entre 0 et 1, côté entraînement.

```text
           pivot d’axe x          vis (1)
              ───────
 [ M ]───────│───────│────╱──╱──╱──╱──╱──╱──     → x
   │          ───┬───                         libre
   └─────────────┴───────────────────────────────┘
                        auge (0)
                           ┴
                          ///
```

L’autre extrémité de la vis est **libre**. Le contact de la spirale avec le fond de l’auge n’ajoute pas de palier en bout.

### QA.3
#### Solution

On retient **l’acier inoxydable**. Le DTS1 indique une dureté Vickers élevée pour certaines nuances, avec une masse volumique voisine de $7\,800\ \mathrm{kg\cdot m^{-3}}$, inférieure à celle du bronze. D’après le DTS2, son prix, de l’ordre de 5 €/kg, est supérieur à celui des aciers au carbone et inférieur à celui des superalliages à base de nickel. Ce compromis assure une bonne résistance à la corrosion et limite l’usure par frottement de la vis et des sacs.

### QA.4
#### Solution

Le DTS3 indique la limite d’élasticité de l’acier.

$$R_e=1{,}724\times10^8\ \mathrm{N\cdot m^{-2}}$$

Les maxima affichés par la simulation se lisent en haut des échelles des DTS3 et DTS4.

$$\sigma_{\max}\simeq 2{,}083\times10^7\ \mathrm{N\cdot m^{-2}}$$

$$u_{\max}\simeq 0{,}6568\ \mathrm{mm}$$

Les plages signalées par les flèches concernent les zones entourées. Elles comportent les repères de 15,63 MPa et 0,4926 mm repris dans le corrigé officiel.

$$\sigma_{\max}<R_e$$

$$u_{\max}<2\ \mathrm{mm}$$

**L’auge reste dans le domaine élastique et son déplacement maximal respecte la limite imposée.** Aucune modification de sa forme n’est nécessaire pour ce chargement.

## Partie B — Le choix des motoréducteurs d’entraînement de la spirale est-il validé ?

### QB.1
#### Solution

Le DTS7 donne un diamètre $d$ de 0,60 m et une longueur $\ell$ de 8 m. Le volume de déchets est celui du cylindre entier.

$$V=\frac{\pi d^2}{4}\ell$$

$$V=\frac{\pi(0{,}60)^2}{4}\times 8\ \mathrm{m^3}$$

$$V\simeq 2{,}262\ \mathrm{m^3}$$

Avec la masse volumique imposée de $2\,000\ \mathrm{kg\cdot m^{-3}}$, le poids des déchets seuls vaut

$$P_{\text{déchets}}=\rho Vg$$

$$P_{\text{déchets}}=2\,000\times\frac{\pi(0{,}60)^2}{4}\times8\times9{,}81\ \mathrm{N}$$

$$\boxed{P_{\text{déchets}}\simeq 44\,380\ \mathrm{N}}$$

### QB.2
#### Solution

La composante axiale du poids est dirigée vers le bas de la pente, à l’opposé de $x$. Sa valeur absolue est

$$F_{\mathrm{axiale}}=P_{\text{déchets}}\sin\alpha$$

$$F_{\mathrm{axiale}}\simeq 44\,380\times\sin 30^\circ\ \mathrm{N}$$

$$\boxed{F_{\mathrm{axiale}}\simeq 22\,190\ \mathrm{N}}$$

En prenant une valeur approchée du poids de 45 000 N, cette même projection donne **22 500 N**.

### QB.3
#### Solution

La vis est accouplée à la sortie du réducteur. Pour le modèle 1, le DTS9 indique une fréquence de rotation $N$ de 37 tr/min et un pas $p$ de 0,510 m.

$$\omega=\frac{2\pi N}{60}$$

$$\boxed{\omega\simeq 3{,}87\ \mathrm{rad\cdot s^{-1}}}$$

Sur le DRS2, la verticale issue de 3,87 coupe la droite à une ordonnée d’environ **0,29 m/s**. Le DTS6 et le pas donné par le DTS9 permettent de calculer séparément l’avance théorique.

$$\lvert\lambda\rvert=\frac{p}{2\pi}$$

$$\lvert\lambda\rvert\simeq 0{,}08117\ \mathrm{m\cdot rad^{-1}}$$

$$v=\lvert\lambda\rvert\omega$$

$$v=\frac{0{,}510\times37}{60}\ \mathrm{m\cdot s^{-1}}$$

$$\boxed{v=0{,}3145\ \mathrm{m\cdot s^{-1}}}$$

La droite du DRS2 donne une avance inférieure d’environ 0,02 m/s. On reporte la valeur calculée, **environ 0,31 m/s**, sur le DRS3.

### QB.4
#### Solution

En négligeant les pertes, le couple moteur doit compenser l’effet de la composante axiale du poids. D’après le DTS6,

$$C=\lvert\lambda\rvert F_{\mathrm{axiale}}$$

$$C\simeq \frac{0{,}510}{2\pi}\times 22\,190\ \mathrm{N\cdot m}$$

Le calcul donne environ $1\,801\ \mathrm{N\cdot m}$. La valeur à reporter sur le DRS3 à deux chiffres significatifs est **1 800 N·m**.

### QB.5
#### Solution

Le tableau DRS3 compare les résultats aux caractéristiques de sortie du modèle 1.

```text
Grandeur            A. Étude  B  C. Constructeur  D. Conforme
─────────────────  ─────────  ─  ───────────────  ───────────
Vitesse d’avance    0,31 m/s  ≈       0,3145 m/s  Oui
Couple sur la vis  1 800 N·m  <        2 407 N·m  Oui
```

**D’après le calcul et le DTS9, le modèle 1 convient en vitesse et en couple.** Il est dimensionné au plus juste en vitesse, avec seulement 4,8 % de plus que le minimum de 0,30 m/s. Son couple disponible dépasse le besoin théorique d’environ 600 N·m.

### QB.6
#### Solution

Les **frottements et glissements de la vis sur le fond de l’auge et des sacs dans l’auge** dissipent de l’énergie. Le glissement des sacs par rapport aux spires peut aussi réduire leur avance. Au démarrage, **l’inertie de la vis** impose un couple supplémentaire pour la mettre en rotation. Ces effets justifient une réserve de couple.

## Bilan

La collecte simultanée réduit la consommation d’énergie non renouvelable. Les ordres d’ouverture et de fermeture étudiés orientent correctement les sacs et la toiture photovoltaïque évite environ **3,89 t de CO₂ par an** selon le modèle proposé.

L’auge en acier inoxydable satisfait les critères de résistance et de déplacement. Le motoréducteur retenu assure **0,3145 m/s** d’avance théorique et fournit **2 407 N·m** pour un besoin idéal d’environ **1 800 N·m**.
