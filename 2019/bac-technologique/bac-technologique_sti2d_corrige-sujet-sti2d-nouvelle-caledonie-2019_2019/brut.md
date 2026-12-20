# Bac technologique STI2D — Romanche-Gavet - Nouvelle-Calédonie 2019 · Corrigé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | GPT-6.3 Astra | max · standard | non renseignée | — |
| Révision | Claude Haiku 5.5 | max · standard | 20/12/2026 | [voir le diff](https://github.com/knoel99/corriges-concours/commits/master/2019/bac-technologique/bac-technologique_sti2d_corrige-sujet-sti2d-nouvelle-caledonie-2019_2019/brut.md) |

## Présentation du sujet

L’épreuve d’enseignements technologiques transversaux de Nouvelle-Calédonie (19ET2D, session 2019, 4 h, coefficient 8) porte sur le **nouvel aménagement hydroélectrique de Romanche-Gavet**. La calculatrice est autorisée.

Les deux parties sont indépendantes. La première (3 h, Q1.1 à Q1.25) étudie l’aménagement de la rivière, le bilan énergétique et la régulation du débit. La seconde (1 h, Q2.1 à Q2.6) vérifie le dimensionnement des deux vérins qui manœuvrent une vanne du barrage.

## Partie 1 — Comment réduire l’impact environnemental et augmenter la production énergétique de la centrale hydroélectrique de la vallée ?

## Étude 1 — Comment réduire l’impact environnemental de la centrale ?

### Q1.1

#### Solution

Avec **un seul barrage au lieu de cinq**, la Romanche retrouve un cours plus naturel sur une plus grande longueur. La passe à poissons facilite le franchissement de l’obstacle restant. Les îlots végétalisés au pied des berges offrent aux castors un passage à couvert.

La centrale souterraine de Gavet remplace six usines réparties dans la vallée. **L’enfouissement des ouvrages et la végétalisation des digues réduisent leur impact visuel.**

### Q1.2

#### Solution

Les crêtes de digue accueillent des **chemins pour les piétons et les cyclistes**. Le DT1 prévoit également **un sentier pédestre d’environ 9 km** et repère **trois accès à la rivière pour les kayaks**.

### Q1.3

#### Solution

Le barrage interrompt la remontée des poissons. Une passe leur permet de franchir la dénivellation et de retrouver les habitats situés en amont. On complète les deux lignes manquantes du DR1 en conservant les pondérations déjà inscrites.

| Critère du DR1 | Bassins successifs | Ralentisseurs | Écluses et ascenseurs | Rivière artificielle |
|---|---:|---:|---:|---:|
| Remontée de toutes les espèces aquatiques | +1 | −1 | +1 | +1 |
| Remontée des poissons migrants | +1 | +1 | +1 | +1 |
| Faible impact visuel | −1 | −1 | −1 | +1 |
| Maintenance | +1 | +1 | −1 | +1 |
| Coût | +1 | +1 | −1 | −2 |
| Espace occupé | +1 | +1 | +2 | −1 |
| **Total** | **4** | **2** | **1** | **1** |

Les valeurs +2 (espace occupé par les écluses) et −2 (coût de la rivière artificielle) sont déjà imprimées sur le DR1. Elles sortent de la règle ±1 : on les garde telles quelles dans le total.

Les quatre solutions permettent le passage de poissons migrants. Les ralentisseurs conviennent surtout aux grands poissons. La rivière artificielle s’intègre le mieux au paysage, mais sa faible pente exige un long chenal.

**La passe à bassins successifs arrive en tête avec 4 points.** Elle divise la dénivellation en petites chutes adaptées à plusieurs espèces. Ce choix répond à la diversité de la Romanche, où le DT4 signale la truite fario et le saumon de fontaine.

### Q1.4

#### Solution

**La centrale souterraine réduit l’impact visuel.** Quatre barrages disparaissent et la passe facilite la remontée des poissons. Les berges végétalisées abritent les castors et accueillent marcheurs, cyclistes et kayakistes.

## Étude 2 — Comment améliorer le rendement énergétique ?

### Q1.5

#### Solution

D’après le DT3, on inscrit sur le DR2 **$\eta_2=0{,}94$ pour les turbines Francis** et **$\eta_3=0{,}95$ pour les alternateurs**.

### Q1.6

#### Solution

Les deux alternateurs délivrent chacun 47,5 MW, soit 95 MW au total. La puissance de sortie des turbines est la puissance d’entrée des alternateurs.

$$
\begin{aligned}
P_{\text{méca}} &= \frac{P_{\text{élec}}}{\eta_3}\\
&= \frac{95}{0{,}95}\,\mathrm{MW}\\
&= 100\,\mathrm{MW}.
\end{aligned}
$$

La puissance hydraulique à l’entrée des turbines est notée $P_c$ sur le DR2.

$$
\begin{aligned}
P_c &= \frac{P_{\text{méca}}}{\eta_2}\\
&= \frac{100}{0{,}94}\,\mathrm{MW}\\
&\approx 106{,}4\,\mathrm{MW}.
\end{aligned}
$$

On reporte sur le DR2 **106,4 MW en entrée et 100 MW en sortie** pour l’ensemble des deux turbines. Chaque turbine reçoit ainsi environ 53,2 MW et fournit 50 MW.

### Q1.7

#### Solution

Le DT5 donne **$Z_b=705\,\mathrm{m}$ au barrage** et **$Z_c=432\,\mathrm{m}$ à la centrale**. La hauteur de chute commune aux douze mois du DR3 est la différence d’altitude.

$$
\begin{aligned}
h &= Z_b-Z_c\\
&= (705-432)\,\mathrm{m}\\
&= \boxed{273\,\mathrm{m}}.
\end{aligned}
$$

### Q1.8

#### Solution

Le DT6 fixe le débit maximal des deux turbines réunies à **$41\,\mathrm{m^3/s}$**. La figure 3 montre un débit supérieur à cette limite en **mai, juin, juillet et août**. On inscrit 41 pour chacun de ces mois dans le DR3. L’excédent reste dans la rivière. En septembre, le DR3 donne seulement $39\,\mathrm{m^3/s}$.

### Q1.9

#### Solution

Avant les pertes dans les ouvrages d’amenée, la puissance hydraulique vaut

$$
\begin{aligned}
P_p &= \rho_{\mathrm{eau}}\,g\,h\,Q_{\max}\\
&= 1\,000\times 9{,}81\times273\times41\,\mathrm{W}\\
&= 109\,803\,330\,\mathrm{W}.
\end{aligned}
$$

On inscrit **109,8 MW** sur le DR2 et **109,80 MW** de mai à août sur le DR3.

### Q1.10

#### Solution

La galerie d’amenée et le puits blindé reçoivent $P_p$ et délivrent $P_c$. Avec les puissances arrondies du DR2,

$$
\begin{aligned}
P_{\mathrm{perdue}} &= P_p-P_c\\
&\approx (109{,}8-106{,}4)\,\mathrm{MW}\\
&\approx \boxed{3{,}4\,\mathrm{MW}}.
\end{aligned}
$$

$$
\begin{aligned}
\eta_1 &= \frac{P_c}{P_p}\\
&\approx \frac{106{,}4}{109{,}8}\\
&\approx 0{,}969.
\end{aligned}
$$

Le rendement de l’amenée à reporter au centième est **0,97**.

### Q1.11

#### Solution

Les trois étages sont en série. Avec les rendements portés sur le DR2,

$$
\begin{aligned}
\eta_{\mathrm{global}} &= \eta_1\eta_2\eta_3\\
&\approx 0{,}97\times0{,}94\times0{,}95\\
&\approx \boxed{0{,}866}.
\end{aligned}
$$

Le rendement à inscrire sur le DR3 est donc **86,6 %**.

### Q1.12

#### Solution

À débit maximal, la puissance électrique produite est

$$
\begin{aligned}
P_{\text{élec}} &= \eta_{\mathrm{global}}P_p\\
&\approx 0{,}866\times109{,}8\,\mathrm{MW}\\
&\approx 95{,}09\,\mathrm{MW}.
\end{aligned}
$$

À la précision du DR2, on retrouve **95 MW**, à reporter pour chacun des quatre mois à plein débit.

### Q1.13

#### Solution

Un mois conventionnel dure $30\times24$ heures, soit 720 h. De mai à août, l’énergie électrique de chaque mois est

$$
\begin{aligned}
E_{\mathrm{mois}} &= P_{\text{élec}}\,\Delta t\\
&= 95\times720\,\mathrm{MWh}\\
&= \boxed{68\,400\,\mathrm{MWh}}.
\end{aligned}
$$

Les deux cases communes du DR3 indiquent 273 m de chute et un rendement de 0,866. Pour les huit mois hors pleine charge, on conserve les données imprimées. Les huit puissances imprimées s’écartent toutes du calcul à rendement constant : en janvier, le tableau indique 29,83 MW pour 34,82 MW hydrauliques, soit environ 85,7 %. À l’arrondi près, les huit mois imprimés suivent tous un rapport voisin de 0,857, et non de 0,866 ; l’énoncé n’en donne pas la cause.

| Mois | Débit turbiné (m³/s) | Puissance hydraulique (MW) | Puissance électrique (MW) | Énergie électrique (MWh) |
|---|---:|---:|---:|---:|
| Janvier | 13 | 34,82 | 29,83 | 21 476 |
| Février | 15 | 40,17 | 34,42 | 24 779 |
| Mars | 18 | 48,21 | 41,30 | 29 735 |
| Avril | 29 | 77,67 | 66,54 | 47 907 |
| **Mai** | **41** | **109,80** | **95** | **68 400** |
| **Juin** | **41** | **109,80** | **95** | **68 400** |
| **Juillet** | **41** | **109,80** | **95** | **68 400** |
| **Août** | **41** | **109,80** | **95** | **68 400** |
| Septembre | 39 | 104,45 | 89,48 | 64 427 |
| Octobre | 24 | 64 | 55 | 39 647 |
| Novembre | 22 | 59 | 50 | 36 343 |
| Décembre | 17 | 46 | 39 | 28 083 |

Les huit mois déjà renseignés totalisent 292 397 MWh. La production annuelle est donc

$$
\begin{aligned}
E_{\mathrm{an}} &= \sum_m E_m\\
&= (292\,397+4\times68\,400)\,\mathrm{MWh}\\
&= \boxed{565\,997\,\mathrm{MWh}}.
\end{aligned}
$$

### Q1.14

#### Solution

Le rendement à plein débit atteint **86,6 %**. La production annuelle passe de 405 à 566 GWh environ, soit **161 GWh de plus (+39,8 %)**. La nouvelle centrale produit donc nettement plus, grâce à son débit de 41 m³/s sous 273 m de chute et à son rendement global. Le rendement de l’ancienne installation reste inconnu faute de bilan hydraulique.

## Étude 3 — Comment réguler le débit d’eau dans la turbine pour optimiser la production d’électricité ?

### Q1.15

#### Solution

Les cinq fonctions du DR4 se répartissent entre les deux chaînes.

| Chaîne | Composant ou groupe de composants | Fonction |
|---|---|---|
| Information | Débitmètre et codeur absolu | **Acquérir** |
| Information | Convertisseur analogique-numérique à 10 bits et automate | **Traiter** |
| Énergie | Variateur de vitesse | **Distribuer** |
| Énergie | Moteur électrique | **Convertir** |
| Énergie | Anneau de contrôle | **Transmettre** |

L’automate reçoit le débit numérisé et la position de l’arbre moteur. Il commande le variateur, qui règle l’alimentation du moteur. L’anneau entraîne les aubes directrices. Leur orientation modifie la section de passage de l’eau et donc le débit dans la turbine.

### Q1.16

#### Solution

Le débitmètre délivre 4 mA à débit nul et 20 mA pour $80\,\mathrm{m^3/s}$. Par interpolation linéaire, avec $Q$ en $\mathrm{m^3/s}$ et $I$ en mA,

$$
\begin{aligned}
I(Q) &= I(0)+\frac{I(80)-I(0)}{80}\,Q\\
&= 4+0{,}2\,Q.
\end{aligned}
$$

Pour une turbine, on applique cette loi à $Q_{\min}=8{,}2\,\mathrm{m^3/s}$ puis à $Q_{\max}=20{,}5\,\mathrm{m^3/s}$. On obtient

$$\boxed{I_{\min}=5{,}64\,\mathrm{mA}}$$

$$\boxed{I_{\max}=8{,}10\,\mathrm{mA}}$$

### Q1.17

#### Solution

Le convertisseur analogique-numérique (CAN) code la plage de 4 à 20 mA sur 10 bits, soit 1 024 niveaux. D’après le DT9,

$$
\begin{aligned}
q &= \frac{I_{\mathrm{haut}}-I_{\mathrm{bas}}}{2^N}\\
&= \frac{20-4}{2^{10}}\,\mathrm{mA}\\
&= \boxed{0{,}015625\,\mathrm{mA}}.
\end{aligned}
$$

### Q1.18

#### Solution

Avec la valeur imposée de 8 mA et le zéro du convertisseur à 4 mA, le code décimal vaut

$$
\begin{aligned}
n &= \frac{I_{\max}-I_{\mathrm{bas}}}{q}\\
&= \frac{8-4}{0{,}015625}\\
&= 256.
\end{aligned}
$$

Seul le bit de poids $2^8$ vaut 1. Le mot de **10 bits** est donc

$$\boxed{n=(01\,0000\,0000)_2}$$

### Q1.19

#### Solution

Le DT10 indique 13 bits pour la position dans un tour. Le nombre maximal de pas par tour vaut

$$
\begin{aligned}
N_{\max} &= 2^{13}\\
&= \boxed{8\,192\ \text{pas par tour}}.
\end{aligned}
$$

### Q1.20

#### Solution

Un tour couvre 360°. Le nombre moyen de pas par degré est

$$
\begin{aligned}
N_{\mathrm{pas}} &= \frac{N_{\max}}{360}\\
&\approx 22{,}76\ \text{pas par degré}.
\end{aligned}
$$

La résolution angulaire est l’inverse de ce rapport.

$$
\begin{aligned}
P_{\mathrm{RE}} &= \frac{1}{N_{\mathrm{pas}}}\\
&= \frac{360}{8\,192}\ \text{degré par pas}\\
&\approx \boxed{0{,}044^\circ\ \text{par pas}}.
\end{aligned}
$$

### Q1.21

#### Solution

La figure 5 indique une longueur de bus CAN de 900 m. Le débit de 125 kbit/s est limité à 500 m. Celui de 62,5 kbit/s est admis jusqu’à 1 000 m. Le débit maximal compatible est donc **62,5 kbit/s**.

### Q1.22

#### Solution

Pour un débit $D$ en bits par seconde, la durée d’un bit est

$$
\begin{aligned}
T &= \frac{1}{D}\\
&= \frac{1}{62\,500}\,\mathrm{s}\\
&= \boxed{16\,\mu\mathrm{s}}.
\end{aligned}
$$

### Q1.23

#### Solution

Les champs fixes de la trame de la figure 6 occupent $1+12+6+16+2+7$ bits, soit 44 bits. Le champ de données en ajoute de 0 à 64. La trame comporte donc **44 à 108 bits**. Pour une trame de $n$ bits, la durée vaut $nT$.

$$
\begin{aligned}
T_{\mathrm{trame,min}} &= 44\times 16\,\mu\mathrm{s}\\
&= \boxed{704\,\mu\mathrm{s}}.
\end{aligned}
$$

$$
\begin{aligned}
T_{\mathrm{trame,max}} &= (44+64)\times16\,\mu\mathrm{s}\\
&= \boxed{1\,728\,\mu\mathrm{s}}.
\end{aligned}
$$

Il faut retenir **la durée maximale de 1,728 ms**, car le système doit aussi transmettre une trame dont les 64 bits de données sont utilisés.

### Q1.24

#### Solution

Dans le modèle de la figure 6, les dix capteurs émettent chacun une trame, à tour de rôle.

$$
\begin{aligned}
T_{\mathrm{trame,tot}} &= 10\,T_{\mathrm{trame,max}}\\
&= 17\,280\,\mu\mathrm{s}\\
&= \boxed{17{,}28\,\mathrm{ms}}.
\end{aligned}
$$

### Q1.25

#### Solution

Le pas angulaire de **0,044°** est inférieur à 0,5°. Le cahier des charges écrit « temps minimum » : seule une borne supérieure a un sens ici. En prenant 20 ms comme délai maximal, les **17,28 ms** de transmission des dix valeurs laissent une marge de **2,72 ms**. **Les deux critères sont satisfaits dans le modèle de trame fourni.**

## Partie 2 — Les vérins choisis sont-ils correctement dimensionnés ?

### Q2.1

#### Solution

Le DT3 donne une hauteur de vanne de **3,4 m** pour une largeur de 10 m. La résultante de la poussée de l’eau en C a pour intensité

$$
\begin{aligned}
F_C &= \frac{1}{2}\rho_{\mathrm{eau}}\,g\,L\,h^2\\
&= \frac{1}{2}\times1\,000\times9{,}81\times10\times3{,}4^2\,\mathrm{N}\\
&= 567\,018\,\mathrm{N}\\
&\approx \boxed{567\,\mathrm{kN}}.
\end{aligned}
$$

### Q2.2

#### Solution

À l’échelle de 1 cm pour 100 kN, la longueur de la flèche vaut

$$
\begin{aligned}
\ell_C &= \frac{F_C}{100\,\mathrm{kN/cm}}\\
&\approx 5{,}67\,\mathrm{cm}.
\end{aligned}
$$

Sur le DR5, on trace **en C une flèche horizontale de 5,67 cm vers la gauche**. L’axe du vérin passant par B coupe cette horizontale en I, légèrement au-dessus et à gauche de B. Le poids étant négligé, la vanne en équilibre est soumise à trois forces non parallèles. Leurs supports sont concourants, donc **la droite (AI) porte la réaction en A**.

### Q2.3

#### Solution

L’équilibre de la vanne impose

$$\vec F_C+\vec F_B+\vec F_A=\vec 0.$$

À l’extrémité de la flèche représentant $\vec F_C$, on trace la parallèle à l’axe du vérin. Son intersection avec la parallèle à (AI) menée par l’origine de la flèche ferme le triangle des forces.

| Action sur la vanne | Sens | Longueur graphique | Intensité approchée |
|---|---|---:|---:|
| Réaction en A | Vers la droite et le bas | 6,4 cm | **640 kN** |
| Traction en B | Vers le haut et la gauche | 2,3 cm | **230 kN** |

La réaction en A compense à la fois la poussée de l’eau et la composante horizontale de la traction en B. **Sa norme dépasse donc 567 kN.** À la précision du tracé, les deux intensités de 643 kN et 227 kN se rapportent respectivement à A et à B : les cases imprimées du DR5 corrigé les intervertissent, car la réaction en A doit à elle seule dépasser 567 kN, ce que 227 kN ne peut pas fournir.

### Q2.4

#### Solution

En tenant compte du poids, le sujet fixe désormais l’effort total en B à 300 kN. Chacune des deux tiges reprend **150 kN en traction**. Pour une tige pleine de diamètre $d=0{,}10\,\mathrm{m}$,

$$
\begin{aligned}
S &= \frac{\pi d^2}{4}\\
&= \frac{\pi\times0{,}10^2}{4}\,\mathrm{m^2}\\
&\approx \boxed{7{,}854\times10^{-3}\,\mathrm{m^2}}.
\end{aligned}
$$

La contrainte normale et le coefficient de sécurité valent respectivement

$$
\begin{aligned}
\sigma &= \frac{F_{\text{vérin}}}{S}\\
&\approx \frac{150\,000}{7{,}854\times10^{-3}}\,\mathrm{Pa}\\
&\approx \boxed{19{,}1\,\mathrm{MPa}}.
\end{aligned}
$$

$$
\begin{aligned}
C_s &= \frac{R_e}{\sigma}\\
&\approx \frac{220}{19{,}1}\\
&\approx \boxed{11{,}5}.
\end{aligned}
$$

### Q2.5

#### Solution

La pression agit sur la section annulaire du piston côté tige. Pour un tube de diamètre $D=0{,}18\,\mathrm{m}$,

$$
\begin{aligned}
p &= \frac{4F_{\text{vérin}}}{\pi(D^2-d^2)}\\
&= \frac{4\times150\,000}{\pi(0{,}18^2-0{,}10^2)}\,\mathrm{Pa}\\
&\approx \boxed{8{,}53\,\mathrm{MPa}}.
\end{aligned}
$$

Il faut donc environ **85,3 bar** par vérin.

### Q2.6

#### Solution

Le coefficient de sécurité de 11,5 dépasse le minimum de 10. La pression disponible de 12 MPa suffit à fournir les 8,53 MPa requis. La marge est d’environ **3,47 MPa**, soit **34,7 bar**. **Les vérins sont correctement dimensionnés pour l’effort de 150 kN chacun selon les deux critères étudiés.**

## Bilan

L’aménagement associe une centrale souterraine à une passe à bassins successifs. Sous 273 m de chute, les deux groupes délivrent **95 MW** à plein débit. Le DR3 conduit à **environ 566 GWh par an**, contre 405 GWh auparavant. Dans les conditions de l’étude, le bus transmet les dix mesures en moins de 20 ms et les deux vérins peuvent soulever la vanne avec le coefficient de sécurité demandé.
