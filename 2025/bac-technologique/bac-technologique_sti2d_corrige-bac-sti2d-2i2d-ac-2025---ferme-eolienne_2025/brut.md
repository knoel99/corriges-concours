# Bac technologique STI2D — 2I2D Architecture et construction — Ferme éolienne 2025 · Corrigé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | GPT-6.3 Astra | max · standard | non renseignée | — |
| Révision | GPT-6.2 Sol | ultra · standard | 15/12/2026 | [voir le diff](https://github.com/knoel99/corriges-concours/commit/29b3228eda8cf72f32eaed53b318c4446f2a9ae6#diff-b7033d428e6d87696051ad7648e8eafb83f90967f922068ecbe451f9589e8fe9) |

## Présentation du sujet

L’épreuve de 2I2D du 18 juin 2025 dure 4 h. Elle étudie un projet de ferme éolienne de **12 MW** en Auvergne-Rhône-Alpes.

- La **partie commune** (2 h 30, 12 points) compare deux implantations, évalue la production et la rentabilité, puis étudie la chaîne de puissance, le mât et la surveillance à distance.
- La **partie spécifique Architecture et construction** (1 h 30, 8 points) vérifie la stabilité de la fondation d’une éolienne et les niveaux de bruit aux habitations.

Les deux parties sont indépendantes. Les tableaux et les indications de tracé reprennent les repères des documents réponses DR1 à DR8 et DRS1 à DRS2.

## Partie commune — Projet de ferme éolienne

## Partie 1 — Comment choisir le lieu d’implantation des éoliennes ?

### Q1.1
#### Solution

Sur le DR1, la barre de 200 m mesure 1 cm au format d’origine. Le rayon à tracer vaut donc

$$
\begin{aligned}
r_{\text{plan}} &= \frac{d_{\min}}{200\,\mathrm{m}}\times 1\,\mathrm{cm} \\
&= \frac{500}{200}\times 1\,\mathrm{cm} \\
&= 2{,}5\,\mathrm{cm}.
\end{aligned}
$$

On centre un cercle de ce rayon sur chacune des six éoliennes E1 à E6 du premier plan, puis sur chacune des cinq éoliennes E1 à E5 du second. Aucune habitation ne se trouve à l’intérieur des disques. **Les deux projets respectent la distance minimale de 500 m.**

### Q1.2
#### Solution

On attribue $+1$ à un effet favorable et $-1$ à un effet défavorable. Le DR2 complété à partir du DT1 donne les pondérations suivantes.

- **Effet barrière pour les oiseaux** — C1.1 vaut −1 et C2.1 vaut +1.
- **Évitement des zones à enjeu écologique** — C1.2 et C2.2 valent +1.
- **Emprise au sol comparée** — C1.3 vaut −1 et C2.3 vaut +1.
- **Éloignement des zones humides et des lisières** — C1.4 vaut −1 et C2.4 vaut +1.
- **Compatibilité avec les pratiques agricoles** — C1.5 et C2.5 valent +1.
- **Impact visuel depuis le sud-est** — C1.6 vaut −1 et C2.6 vaut +1.
- **Éloignement de la vallée de la Mâtre** — C1.7 vaut −1 et C2.7 vaut +1.

**Totaux** — −3 pour le projet 1 et +7 pour le projet 2.

Le projet 1 réunit deux critères favorables et cinq défavorables. Les sept critères sont favorables au projet 2.

### Q1.3
#### Solution

Les deux implantations satisfont la contrainte de recul. **On retient le projet 2, à cinq éoliennes**, qui obtient $+7$ contre $-3$. Avec quatre machines en ligne et une cinquième décalée vers le nord, la largeur du parc passe de 1 600 à 1 100 m. L’effet barrière pour les oiseaux diminue. Cette implantation réduit aussi l’emprise au sol et éloigne les machines des milieux humides de la Mâtre.

## Partie 2 — L’augmentation de cette production « verte » permet-elle d’assurer l’équivalent des besoins en énergie électrique des communes environnantes ?

### Q2.1
#### Solution

Le parc compte cinq machines de 2,4 MW, soit 12 MW installés. Sur 365 jours, la durée est de 8 760 h. Le DT2 indique un facteur de charge éolien de 22 % en Auvergne-Rhône-Alpes.

$$
\begin{aligned}
E_{\text{an}} &= N P_{\text{nom}}\,t\,f_c \\
&= 5\times 2{,}4\times 8\,760\times 0{,}22\ \mathrm{MWh} \\
&= \boxed{23\,126{,}4\ \mathrm{MWh}}.
\end{aligned}
$$

### Q2.2
#### Solution

Hors chauffage et eau chaude sanitaire, un foyer consomme 3 200 kWh par an, soit 3,2 MWh. Le nombre de foyers équivalents est

$$
\begin{aligned}
N_{\text{foyers}} &= \frac{E_{\text{an}}}{E_{\text{foyer}}} \\
&= \frac{23\,126{,}4}{3{,}2} \\
&= \boxed{7\,227}.
\end{aligned}
$$

### Q2.3
#### Solution

Les 7 000 foyers voisins consomment ensemble $7\,000\times 3{,}2$ MWh, soit 22 400 MWh par an pour les usages considérés. La production estimée dépasse ce besoin de 726,4 MWh, soit l’équivalent de 227 foyers.

**Le bilan annuel couvre les besoins considérés et le projet contribue au développement de l’électricité renouvelable.** Le vent permet de produire de l’électricité sans brûler de combustible. Lorsque cette électricité remplace une production fossile, les émissions de gaz à effet de serre diminuent. La production dépendant du vent, cette comparaison annuelle ne garantit pas l’autonomie à chaque instant.

## Partie 3 — Ce projet est-il économiquement viable ?

### Q3.1
#### Solution

Le DT3 donne un investissement de 1 500 € par kW, des frais annuels de 3 % de l’investissement et un tarif de vente de 100 € par MWh. On utilise ici la production imposée de 25 000 MWh par an. Les 12 MW installés représentent 12 000 kW.

- **Investissement initial $I$** — $1\,500\times 12\,000/1\,000$ donne **18 000 k€**.
- **Exploitation, entretien et maintenance annuels $M$** — $0{,}03\times 18\,000$ donne **540 k€**.
- **Recettes annuelles $R$** — $100\times 25\,000/1\,000$ donne **2 500 k€**.

La première année, les dépenses cumulées atteignent **18 540 k€**, investissement compris.

### Q3.2
#### Solution

Après $n$ années, les dépenses cumulées $D$ et les recettes cumulées $C$ s’expriment en k€.

$$
\begin{aligned}
D(n) &= I+nM \\
&= 18\,000+540n, \\
C(n) &= nR \\
&= 2\,500n.
\end{aligned}
$$

Sur le DR4, on porte les années en abscisse et les montants cumulés en ordonnée. On place les points du tableau, puis on trace les recettes en **trait plein** et les dépenses en **tirets**.

$$
\begin{array}{l|rrrr}
\text{Année} & 0 & 5 & 10 & 15 \\
\hline
\text{Recettes} & 0 & 12\,500 & 25\,000 & 37\,500 \\
\text{Dépenses} & 18\,000 & 20\,700 & 23\,400 & 26\,100
\end{array}
$$

### Q3.3
#### Solution

À l’intersection, les recettes compensent exactement les dépenses.

$$
\begin{aligned}
2\,500n &= 18\,000+540n \\
n &= \frac{18\,000}{2\,500-540} \\
&\approx \boxed{9{,}2\ \text{ans}}.
\end{aligned}
$$

Le solde devient positif après ce seuil, au cours de la dixième année. Sur les 25 ans de durée de vie, le solde cumulé en k€ vaut

$$
\begin{aligned}
C(25)-D(25) &= 25(R-M)-I \\
&= 25\times 1\,960-18\,000 \\
&= 31\,000.
\end{aligned}
$$

**Le projet est rentable dans le modèle financier proposé.**

## Partie 4 — Les éoliennes choisies conviennent-elles au regard des objectifs de la production visée ?

### Q4.1
#### Solution

On complète les trois étiquettes en trait plein du DR5 dans le sens du transfert de puissance.

- **Rotor à pales → arbre principal** — Énergie mécanique.
- **Multiplicateur → génératrice** — Énergie mécanique.
- **Génératrice → convertisseur** — Énergie électrique.

Le multiplicateur modifie la vitesse de rotation. La génératrice assure la conversion de l’énergie mécanique en énergie électrique.

### Q4.2
#### Solution

**En A, l’énergie est primaire.** L’énergie cinétique de l’air est disponible dans la nature avant transformation.

**En B, l’énergie est secondaire.** L’électricité injectée sur le réseau provient de la conversion de l’énergie du vent.

### Q4.3
#### Solution

**En rouge**, on relie A à B en suivant le chemin principal du DR5.

1. Vent → rotor à pales et moyeu → arbre principal.
2. Arbre principal → train épicycloïdal → train classique du multiplicateur.
3. Sortie du multiplicateur → rotor puis stator de la génératrice asynchrone → convertisseur → transformateur → réseau électrique.

**En vert**, on trace les deux liaisons de mesure des positions angulaires des pales et de la nacelle vers l’unité de contrôle-commande, ainsi que les liaisons entre cette unité et le groupe hydraulique, le système de lubrification, le convertisseur et le transformateur.

### Q4.4
#### Solution

Sur le DR6, on mène la verticale d’abscisse $5{,}5\ \mathrm{m\,s^{-1}}$ jusqu’à la courbe, puis l’horizontale jusqu’à l’axe des puissances. Pour une éolienne, on lit

$$
\boxed{P_v\approx 1\,000\ \mathrm{kW}}.
$$

### Q4.5
#### Solution

Les rendements à reporter dans les cases grisées du DR5 proviennent du DT4.

- **Pales** (repère 17) — 0,80.
- **Multiplicateur de vitesse** (repère 13) — 0,85.
- **Génératrice asynchrone** (repère 10) — 0,90.
- **Convertisseur** (repère 18) — 0,99.
- **Transformateur** (repère 21) — 0,95.

### Q4.6
#### Solution

Les cinq rendements se multiplient le long de la chaîne de puissance.

$$
\begin{aligned}
\eta &= \eta_p\,\eta_m\,\eta_g\,\eta_c\,\eta_t \\
&= 0{,}80\times 0{,}85\times 0{,}90\times 0{,}99\times 0{,}95 \\
&= 0{,}575586 \\
&\approx \boxed{57{,}6\,\%}.
\end{aligned}
$$

Pour une puissance moyenne du vent de 1 MW par machine, l’énergie annuelle livrée au réseau par une éolienne est

$$
\begin{aligned}
E_1 &= \eta P_v t \\
&= 0{,}575586\times 1\times 8\,760\ \mathrm{MWh} \\
&\approx \boxed{5\,042\ \mathrm{MWh}}.
\end{aligned}
$$

Avec le rendement arrondi à 0,576 dès le départ, on obtient 5 045,76 MWh, soit **5 046 MWh**.

### Q4.7
#### Solution

Sans arrondi intermédiaire, la production annuelle des cinq machines vaut

$$
\begin{aligned}
E_{\text{parc}} &= 5\eta P_v t \\
&\approx \boxed{25\,211\ \mathrm{MWh}}.
\end{aligned}
$$

L’écart relatif à la prévision s’obtient en rapportant l’écart de production à la valeur annoncée.

$$
\begin{aligned}
\varepsilon &= \frac{E_{\text{parc}}-E_{\text{prévu}}}{E_{\text{prévu}}} \\
&\approx \frac{25\,211-25\,000}{25\,000} \\
&\approx 0{,}84\,\%.
\end{aligned}
$$

En reprenant 5 046 MWh par machine, on trouve **25 230 MWh**, soit un écart de 0,92 %. **L’estimation du bureau d’études de 25 000 MWh par an est cohérente avec ce modèle.**

## Partie 5 — Le mât des éoliennes peut-il résister aux actions mécaniques qu’il subit tout en limitant son impact environnemental ?

### Q5.1
#### Solution

Les forces horizontales du vent sur le rotor et sur le mât tendent à courber le mât encastré dans sa fondation. La sollicitation principale est la **flexion**.

### Q5.2
#### Solution

Sur le DR7, on entoure la **zone 1**, au pied du mât. C’est à l’encastrement que les efforts horizontaux présentent les plus grands bras de levier et que le moment de flexion est maximal.

### Q5.3
#### Solution

La limite d’élasticité et la contrainte maximale sont exprimées en pascals. Leur rapport est sans unité.

$$
\begin{aligned}
s &= \frac{R_e}{\sigma_{\max}} \\
&= \frac{6{,}204\times 10^8}{7{,}056\times 10^7} \\
&\approx \boxed{8{,}8}.
\end{aligned}
$$

### Q5.4
#### Solution

Le coefficient obtenu, 8,8, dépasse le minimum de 3. **Le mât est correctement dimensionné pour la flexion sous le vent étudié.**

### Q5.5
#### Solution

Deux modifications peuvent réduire la quantité d’acier.

- **Réduire l’épaisseur de la paroi** dans les zones les moins sollicitées.
- **Réduire progressivement le diamètre vers le sommet** en conservant une base plus large, ce qui donne un mât conique.

Chaque géométrie modifiée nécessite une nouvelle vérification en flexion avec un coefficient de sécurité d’au moins 3.

### Q5.6
#### Solution

Le volume économisé est rapporté au volume initial du mât cylindrique.

$$
\begin{aligned}
\Delta V &= V_{\text{cyl}}-V_{\text{con}} \\
&= (34{,}7-27{,}78)\ \mathrm{m^3} \\
&= 6{,}92\ \mathrm{m^3}, \\
g_V &= \frac{\Delta V}{V_{\text{cyl}}} \\
&= \frac{6{,}92}{34{,}7} \\
&\approx \boxed{19{,}94\,\%}.
\end{aligned}
$$

La forme conique économise **environ 20 % d’acier**. Le pilier **environnemental** est concerné par la réduction des ressources extraites et de l’acier à produire. Le pilier **économique** l’est par la diminution des achats de matière première.

## Partie 6 — Comment surveiller à distance et de façon fiable le fonctionnement des éoliennes ?

### Q6.1
#### Solution

Le masque 255.255.255.0 du DR8 impose de conserver les trois premiers octets de l’adresse du serveur. Dans le réseau 210.119.73.0/24, le routeur côté LAN utilise 210.119.73.1 et le serveur 210.119.73.5. Voici **cinq adresses distinctes disponibles**.

- **E1** — 210.119.73.11
- **E2** — 210.119.73.12
- **E3** — 210.119.73.13
- **E4** — 210.119.73.14
- **E5** — 210.119.73.15

### Q6.2
#### Solution

Il reste huit bits pour les hôtes. On exclut les adresses de réseau (210.119.73.0) et de diffusion (210.119.73.255), puis les cinq éoliennes, le serveur et l’interface locale du routeur.

$$
\begin{aligned}
N_{\text{libres}} &= 2^8-2-(5+1+1) \\
&= \boxed{247}.
\end{aligned}
$$

Il reste **247 adresses sur le réseau local du site**. Le DR8 n’attribue aucune adresse de gestion au commutateur.

### Q6.3
#### Solution

Dans l’octet 01101001, les bits de rangs 6, 5, 3 et 0 sont à 1.

$$
\begin{aligned}
N &= 2^6+2^5+2^3+2^0 \\
&= 64+32+8+1 \\
&= \boxed{105}.
\end{aligned}
$$

L’octet code la fréquence en dixièmes de tour par minute.

$$
\begin{aligned}
f &= \frac{N}{10}\ \mathrm{tr\,min^{-1}} \\
&= \boxed{10{,}5\ \mathrm{tr\,min^{-1}}}.
\end{aligned}
$$

### Q6.4
#### Solution

Les vingt sites regroupent $20\times 5$ machines, soit **100 éoliennes**. Chaque site peut adresser ses cinq machines et centraliser les mesures sur son serveur local. Les **247 adresses libres par site** permettent aussi d’étendre un parc. Le routeur relie le site au réseau distant. **La surveillance des vingt parcs est possible** si le poste central peut identifier et joindre chaque site.

Un octet non signé prend les valeurs de 0 à 255. La fréquence maximale de 13,2 tr/min correspond au code 132. Deux codes consécutifs sont séparés de 0,1 tr/min. **La plage et la résolution du codage conviennent.**

## Partie spécifique — Architecture et construction

## Partie A — La structure est-elle stable sous l’effet du poinçonnement ?

### QA.1
#### Solution

Le DTS1 donne **8,3 t par pale**, **72 t pour la nacelle** et **210 t pour le mât**. Le rotor a trois pales. Hors fondation, on obtient

$$
\begin{aligned}
m_{\text{éol}} &= 3m_{\text{pale}}+m_{\text{nacelle}}+m_{\text{mât}} \\
&= (3\times 8{,}3+72+210)\ \mathrm{t} \\
&= \boxed{306{,}9\ \mathrm{t}}.
\end{aligned}
$$

### QA.2
#### Solution

D’après le DTS2, le petit rayon $r$ vaut 2,25 m et le grand rayon $R$ vaut 9,25 m. Les cylindres supérieur et inférieur ont chacun une hauteur $H$ de 1,20 m. Le tronc de cône intermédiaire a une hauteur $h$ de 0,80 m.

$$
\begin{aligned}
V_1 &= \pi r^2 H \\
&= \pi\times 2{,}25^2\times 1{,}20\ \mathrm{m^3} \\
&\approx \boxed{19{,}1\ \mathrm{m^3}}, \\
V_2 &= \frac{\pi h}{3}(R^2+r^2+Rr) \\
&= \frac{0{,}80\pi}{3}(9{,}25^2+2{,}25^2+9{,}25\times 2{,}25)\ \mathrm{m^3} \\
&\approx \boxed{93{,}4\ \mathrm{m^3}}, \\
V_3 &= \pi R^2 H \\
&= \pi\times 9{,}25^2\times 1{,}20\ \mathrm{m^3} \\
&\approx \boxed{322{,}6\ \mathrm{m^3}}.
\end{aligned}
$$

En conservant les valeurs non arrondies pour la somme et la masse, on obtient

$$
\begin{aligned}
V_{\text{fond}} &= V_1+V_2+V_3 \\
&\approx \boxed{435{,}006\ \mathrm{m^3}}, \\
m_{\text{fond}} &= \rho V_{\text{fond}} \\
&\approx 2\,700\times 435{,}006\ \mathrm{kg} \\
&\approx \boxed{1\,174\,516\ \mathrm{kg}} \\
&\approx \boxed{1\,174{,}52\ \mathrm{t}}.
\end{aligned}
$$

En additionnant les trois volumes déjà arrondis au dixième, on trouve 435,1 m³, d’où **1 174 770 kg**, soit **1 174,77 t**.

### QA.3
#### Solution

La charge permanente est le poids de l’éolienne et de sa fondation. Avec les masses en kg, on divise le résultat en newtons par 1 000 pour l’exprimer en kN.

$$
\begin{aligned}
P_V &= (m_{\text{fond}}+m_{\text{éol}})g \\
&\approx \frac{(1\,174\,516+306\,900)\times 9{,}81}{1\,000}\ \mathrm{kN} \\
&\approx \boxed{14\,533\ \mathrm{kN}}.
\end{aligned}
$$

La force est verticale et dirigée vers le bas. Avec la masse de fondation issue des volumes arrondis, on obtient **14 535 kN**.

### QA.4
#### Solution

Deux charges variables verticales à considérer sont **le poids de la neige ou de la glace accumulée** sur la structure et **la charge d’exploitation liée aux interventions de maintenance** (personnel et matériel).

### QA.5
#### Solution

Le contact avec le sol se fait par toute la base du cylindre inférieur de diamètre 18,5 m.

$$
\begin{aligned}
S &= \frac{\pi D^2}{4} \\
&= \frac{\pi\times 18{,}5^2}{4}\ \mathrm{m^2} \\
&\approx \boxed{268{,}8\ \mathrm{m^2}}.
\end{aligned}
$$

On prend la charge imposée de 15 000 kN, soit 15 000 000 N. Sous l’hypothèse d’une répartition uniforme,

$$
\begin{aligned}
\sigma &= \frac{P_V}{S} \\
&= \frac{15\,000\,000}{\pi\times 9{,}25^2}\ \mathrm{Pa} \\
&\approx 55\,803\ \mathrm{Pa} \\
&\approx \boxed{0{,}056\ \mathrm{MPa}}.
\end{aligned}
$$

### QA.6
#### Solution

Avec la contrainte conservée avant arrondi et la contrainte admissible de 0,3 MPa,

$$
\begin{aligned}
s &= \frac{\sigma_{\text{adm}}}{\sigma} \\
&\approx \frac{0{,}3}{0{,}055803} \\
&\approx \boxed{5{,}38}.
\end{aligned}
$$

Avec la pression arrondie à 0,056 MPa, on trouve environ 5,36. Dans les deux cas, le coefficient dépasse le minimum de 2. **La fondation vérifie le critère de poinçonnement pour la charge étudiée.**

## Partie B — La structure est-elle stable sous l’effet du glissement ?

### QB.1
#### Solution

La valeur maximale dans le cercle de la carte du DTS3 est **140 km/h**. Pour lire le DTS4, on la convertit en mètres par seconde.

$$
\begin{aligned}
v_{\max} &= 140\times\frac{1\,000}{3\,600}\ \mathrm{m\,s^{-1}} \\
&\approx \boxed{38{,}9\ \mathrm{m\,s^{-1}}}.
\end{aligned}
$$

La verticale proche de $39\ \mathrm{m\,s^{-1}}$ coupe la courbe de traînée un peu avant le point d’abscisse 40. En reportant l’ordonnée sur l’axe des efforts, on retient **$H\approx 600\ \mathrm{kN}$**.

### QB.2
#### Solution

Sans coefficient de sécurité, la résistance au glissement vaut

$$
\begin{aligned}
H_{\text{lim}} &= P_{V,\min}\tan\delta \\
&= 15\,000\tan(25^\circ)\ \mathrm{kN} \\
&\approx \boxed{6\,995\ \mathrm{kN}}.
\end{aligned}
$$

L’effort de 600 kN reste inférieur à cette limite. **Le non-glissement est vérifié.** Avec le coefficient de sécurité, l’inégalité imposée est

$$
H<\frac{H_{\text{lim}}}{\gamma}.
$$

Le rapport limite vaut

$$
\begin{aligned}
\gamma_{\text{lim}} &= \frac{H_{\text{lim}}}{H} \\
&\approx \frac{6\,995}{600} \\
&\approx 11{,}66.
\end{aligned}
$$

L’entier inférieur demandé est **$\gamma=11$**.

### QB.3
#### Solution

Pour garder un coefficient de 2 au poinçonnement, la pression ne doit pas dépasser la moitié de 0,3 MPa, soit 0,15 MPa. La pression calculée est environ 2,7 fois plus faible. La résistance au glissement sans coefficient vaut environ 11,7 fois l’effort horizontal.

On peut **réduire le volume de béton en diminuant l’épaisseur de la fondation à diamètre constant**. Cela économise des matières premières et réduit la pression au sol. Le poids stabilisateur diminue aussi, donc la résistance au glissement baisse. Il faut recalculer les deux critères après modification. Le basculement reste hors du champ de cette étude.

## Partie C — Le bruit généré par les éoliennes respecte-t-il la réglementation ?

### QC.1
#### Solution

Sur le DRS1, le sommet du mât, le pied du mât et le point de réception forment un triangle rectangle au pied du mât. Les côtés de l’angle droit mesurent 89 m et 500 m. Par le théorème de Pythagore,

$$
\begin{aligned}
D &= \sqrt{h_{\text{mât}}^2+d_{\text{sol}}^2} \\
&= \sqrt{89^2+500^2}\ \mathrm{m} \\
&\approx \boxed{507{,}9\ \mathrm{m}}.
\end{aligned}
$$

### QC.2
#### Solution

La source est en hauteur et rayonne dans toutes les directions en champ libre. On retient **$Q=1$**. Avec $d$ exprimée en mètres et le logarithme décimal, le niveau en dB(A) vaut

$$
\begin{aligned}
L_P(d) &= L_W+10\log_{10}\!\left(\frac{Q}{4\pi d^2}\right) \\
L_P(4) &= 102+10\log_{10}\!\left(\frac{1}{4\pi\times 4^2}\right) \\
&\approx 78{,}97.
\end{aligned}
$$

À 4 m, on obtient **79 dB(A)** à l’entier le plus proche.

### QC.3
#### Solution

À chaque doublement de distance, on retranche environ 6 dB(A). Pour la dernière ligne du DRS1, à 516 m, la formule de propagation donne 36,75 dB(A).

$$
\begin{array}{r|r}
\text{Distance (m)} & \text{Niveau (dB(A))} \\
\hline
1 & 91 \\
2 & 85 \\
4 & 79 \\
8 & 73 \\
16 & 67 \\
32 & 61 \\
64 & 55 \\
128 & 49 \\
256 & 43 \\
516 & 37
\end{array}
$$

Dès 256 m, le niveau d’une éolienne est inférieur à 45 dB(A). À la distance minimale de 507,9 m de la source, il est d’environ **36,9 dB(A)**.

Pour les cinq éoliennes, en supposant leurs bruits indépendants, le cas majorant consiste à les placer toutes à cette distance minimale. Les intensités s’additionnent. En dB(A),

$$
\begin{aligned}
L_{\text{majorant}} &= L_P(D)+10\log_{10}(5) \\
&\approx 36{,}9+7{,}0 \\
&\approx 43{,}9.
\end{aligned}
$$

**Le bruit propre au parc reste sous 45 dB(A) aux habitations dans ce modèle.**

### QC.4
#### Solution

À vitesse du vent et période identiques, on soustrait le bruit résiduel du bruit ambiant.

$$
E=L_{\text{ambiant}}-L_{\text{résiduel}}.
$$

Le DRS2 donne alors les résultats suivants, en dB(A).

- **3 m/s** — De jour, 44,3 − 43,4 donne **0,9**. De nuit, 43,2 − 42,4 donne **0,8**.
- **5 m/s** — De jour, 46,8 − 44,5 donne **2,3**. De nuit, 43,5 − 41,7 donne **1,8**.
- **7 m/s** — De jour, 49,1 − 47,9 donne **1,2**. De nuit, 46,8 − 45,7 donne **1,1**.
- **9 m/s** — De jour, 52,2 − 51,4 donne **0,8**. De nuit, 47,6 − 47,1 donne **0,5**.

### QC.5
#### Solution

Les deux émergences maximales sont obtenues pour un vent de 5 m/s. Elles sont calculées à partir des niveaux ambiants et résiduels mesurés.

- **De jour, de 7 h à 22 h**, le maximum de 2,3 dB(A) est inférieur à la limite de 5 dB(A).
- **De nuit, de 22 h à 7 h**, le maximum de 1,8 dB(A) est inférieur à la limite de 3 dB(A).

**Les limites d’émergence du sujet sont respectées** à l’habitation étudiée pour les quatre vitesses de vent mesurées.

### QC.6
#### Solution

Pour le projet non conforme, on peut **programmer un bridage acoustique** pendant les plages horaires et pour les vitesses de vent qui entraînent un dépassement. On réduit la vitesse de rotation des pales pour diminuer le bruit aérodynamique, avec un arrêt ponctuel si nécessaire. Cette mesure réduit la production. De nouveaux relevés permettent de vérifier l’émergence après réglage.

## Bilan

Le **projet 2** associe le meilleur bilan d’impact à une production annuelle équivalente aux besoins de **7 227 foyers** hors chauffage et eau chaude sanitaire. L’investissement est compensé en **9,2 ans** avec l’hypothèse de vente de 25 000 MWh par an.

Le mât respecte le critère de flexion et la forme conique économise environ **20 % d’acier**. Les vérifications de poinçonnement et de glissement laissent une marge pour étudier un allègement de la fondation. Les émergences maximales de **2,3 dB(A) de jour** et **1,8 dB(A) de nuit** respectent les limites fixées dans l’énoncé.
