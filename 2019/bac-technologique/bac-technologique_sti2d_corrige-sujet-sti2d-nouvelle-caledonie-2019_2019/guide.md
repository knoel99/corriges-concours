# Bac technologique STI2D — Romanche-Gavet - Nouvelle-Calédonie 2019 · Corrigé guidé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | GPT-6.3 Astra | max · standard | non renseignée | — |
| Révision | Claude Haiku 5.5 | max · standard | 20/12/2026 | [voir le diff](https://github.com/knoel99/corriges-concours/commits/master/2019/bac-technologique/bac-technologique_sti2d_corrige-sujet-sti2d-nouvelle-caledonie-2019_2019/guide.md) |

## Présentation du sujet

Comment exploiter la chute entre le barrage et Gavet tout en préservant la Romanche ? L’épreuve d’enseignements technologiques transversaux de Nouvelle-Calédonie (19ET2D, session 2019, 4 h, coefficient 8) étudie le nouvel aménagement hydroélectrique de Romanche-Gavet.

Les **31 questions** se répartissent en deux parties indépendantes. La calculatrice est autorisée. Voici une répartition possible du temps.

- **Partie 1, 3 h.** Consacrer environ 30 min aux aménagements et au choix de la passe (Q1.1 à Q1.4), 1 h 10 au bilan énergétique (Q1.5 à Q1.14) et 1 h 20 à la régulation et à la transmission des mesures (Q1.15 à Q1.25).
- **Partie 2, 1 h.** Réserver une demi-heure au calcul de la poussée et au tracé des forces (Q2.1 à Q2.3). Garder l’autre demi-heure pour la résistance des tiges, la pression et les vérifications finales (Q2.4 à Q2.6).

Les lectures directes des DT3, DT5 et DT10 permettent d’avancer rapidement. Les difficultés principales sont le sens de calcul des rendements et la construction graphique du DR5. Même si le tracé reste inachevé, l’effort donné après la Q2.3 permet de poursuivre.

## Partie 1 — Comment réduire l’impact environnemental et augmenter la production énergétique de la centrale hydroélectrique de la vallée ?

## Étude 1 — Comment réduire l’impact environnemental de la centrale ?

On compare les deux aménagements à l’échelle de la vallée, puis les quatre passes à poissons à l’échelle du barrage. **Rappel de cours.** La continuité écologique d’un cours d’eau comprend la possibilité, pour les espèces aquatiques, de circuler entre leurs différents habitats.

### Q1.1

> [!INDICATION]
> Comparer le nombre d’obstacles que rencontre un poisson et le nombre d’ouvrages que voit une personne depuis la berge.

> [!INDICATION]
> Repérer dans le DT1 un aménagement utile à un animal terrestre et un autre qui modifie l’aspect des digues. Les relier aux objectifs des DT2 et DT3.

#### Solution

Passer de cinq barrages à un seul supprime quatre obstacles et rend à la Romanche un cours plus naturel. Une passe permet aux poissons de franchir le nouveau barrage.

Les îlots végétalisés permettent aux castors de se déplacer à couvert. Les plantations intègrent les digues au paysage et l’usine souterraine de Gavet remplace six centrales réparties dans la vallée.

**La solution réduit à la fois la fragmentation des habitats et l’impact visuel des ouvrages.**

### Q1.2

> [!INDICATION]
> Repérer les symboles de loisirs sur la carte du DT1, puis chercher la longueur du parcours dans le texte.

#### Solution

Le projet prévoit des **chemins piétons et cyclables** en crête de digue et un **sentier pédestre d’environ 9 km**. La carte du DT1 repère aussi **trois accès pour les kayaks**.

### Q1.3

> [!INDICATION]
> Expliquer d’abord la difficulté créée par une différence de niveau entre l’aval et l’amont du barrage.

> [!INDICATION]
> Dans le DR1, distinguer les deux lignes à compléter des lignes déjà chiffrées. Pour l’aspect visuel, chercher dans le DT7 quelle solution reproduit le lit d’un cours d’eau.

#### Solution

La passe permet aux poissons de remonter la rivière malgré la chute créée par le barrage. Le DT4 cite la truite fario et le saumon de fontaine. Il faut donc tenir compte de la diversité des espèces.

Les quatre passes permettent la remontée de poissons migrants. Les ralentisseurs conviennent surtout aux grands poissons. Seule la rivière artificielle reproduit l’aspect naturel d’un cours d’eau.

| Critère du DR1 | Bassins successifs | Ralentisseurs | Écluses et ascenseurs | Rivière artificielle |
|---|---:|---:|---:|---:|
| Remontée de toutes les espèces aquatiques | +1 | −1 | +1 | +1 |
| Remontée des poissons migrants | +1 | +1 | +1 | +1 |
| Faible impact visuel | −1 | −1 | −1 | +1 |
| Maintenance | +1 | +1 | −1 | +1 |
| Coût | +1 | +1 | −1 | −2 |
| Espace occupé | +1 | +1 | +2 | −1 |
| **Total** | **4** | **2** | **1** | **1** |

On additionne les notes de chaque colonne. Pour les bassins successifs, on obtient

$$
\begin{aligned}
S_{\mathrm{bassins}} &= 1+1-1+1+1+1\\
&= 4.
\end{aligned}
$$

**La passe à bassins successifs arrive en tête.** Ses petites chutes conviennent à plusieurs espèces. Seul l’impact visuel est défavorable. La rivière artificielle exige davantage d’espace et coûte plus cher.

> [!PIEGE]
> La consigne de noter par +1 ou −1 concerne les deux lignes à compléter. Le +2 pour l’encombrement des écluses et le −2 pour le coût de la rivière artificielle sont déjà imprimés sur le DR1.

### Q1.4

> [!INDICATION]
> En cinq lignes au maximum, rapprocher un effet sur le paysage, un effet sur les déplacements de la faune et un effet sur les loisirs.

#### Solution

**La centrale souterraine s’intègre mieux au paysage.** Quatre barrages disparaissent et la passe facilite la remontée des poissons. Les chemins et les accès pour les kayaks ouvrent les berges aux loisirs.

## Étude 2 — Comment améliorer le rendement énergétique ?

L’eau fournit de l’énergie à la turbine, qui entraîne l’alternateur. Le DR2 décrit ce trajet à pleine puissance. Le DR3 tient compte des variations du débit au fil des mois.

**Rappel de cours.** Pour un convertisseur, le rendement est le rapport entre la puissance utile en sortie et la puissance reçue en entrée.

$$\eta=\frac{P_{\mathrm{sortie}}}{P_{\text{entrée}}}$$

Un rendement inférieur à 1 traduit une perte. Une puissance en MW multipliée par une durée en heures donne une énergie en MWh.

### Q1.5

> [!INDICATION]
> Repérer sur le DR2 l’organe qui fournit le mouvement de rotation et celui qui produit l’électricité. Chercher leurs caractéristiques dans les exigences 1.3 et 1.4 du DT3.

#### Solution

Les turbines entraînent les alternateurs. On inscrit les rendements de ces deux étages sous forme décimale.

| Case du DR2 | Organe | Rendement |
|---|---|---:|
| $\eta_2$ | Turbines Francis | **0,94** |
| $\eta_3$ | Alternateurs | **0,95** |

Les groupes travaillent en parallèle. Quand chacun fournit la même puissance, les puissances s’additionnent et le rendement reste inchangé.

### Q1.6

> [!INDICATION]
> Partir de la valeur en MW inscrite à la sortie des alternateurs et remonter vers les turbines, un organe à la fois.

> [!INDICATION]
> Isoler la puissance d’entrée dans la définition du rendement. Doit-elle être plus grande ou plus petite que la puissance de sortie ?

#### Solution

Les deux alternateurs délivrent chacun 47,5 MW, soit 95 MW au total. La puissance mécanique fournie par les turbines est la puissance d’entrée des alternateurs.

$$
\begin{aligned}
P_{\text{méca}} &= \frac{P_{\text{élec}}}{\eta_3}\\
&= \frac{95}{0{,}95}\,\mathrm{MW}\\
&= \boxed{100\,\mathrm{MW}}.
\end{aligned}
$$

À l’entrée des turbines, la puissance hydraulique est notée $P_c$ sur le DR2.

$$
\begin{aligned}
P_c &= \frac{P_{\text{méca}}}{\eta_2}\\
&= \frac{100}{0{,}94}\,\mathrm{MW}\\
&\approx \boxed{106{,}4\,\mathrm{MW}}.
\end{aligned}
$$

Le DR2 porte les puissances totales des deux groupes. Par turbine, on obtient 53,2 MW en entrée et 50 MW en sortie.

> [!METHODE]
> Vérifier dans le sens des flèches que la puissance diminue à chaque conversion, de 106,4 MW à 100 MW puis à 95 MW.

### Q1.7

> [!INDICATION]
> Les deux cotes du DT5 sont des altitudes. Chercher de quelle distance verticale l’eau descend entre le départ et l’arrivée.

#### Solution

On lit l’altitude amont au barrage, **$Z_b=705\,\mathrm{m}$**, puis l’altitude aval à la centrale, **$Z_c=432\,\mathrm{m}$**. La chute brute est la dénivellation entre ces deux points.

$$
\begin{aligned}
h &= Z_b-Z_c\\
&= (705-432)\,\mathrm{m}\\
&= \boxed{273\,\mathrm{m}}.
\end{aligned}
$$

On reporte cette valeur dans la case « Chute » commune aux douze mois du DR3.

> [!PIEGE]
> Le DT5 donne aussi la hauteur du barrage sur sa fondation. La chute exploite le dénivelé de toute la vallée entre la prise d’eau et la centrale.

### Q1.8

> [!INDICATION]
> Comparer la hauteur des barres de la figure 3 à la limite du DT6. En cas de doute, consulter les chiffres du DR3.

#### Solution

Le débit turbiné est limité à la fois par l’eau disponible et par la capacité des machines.

$$Q_{\text{turbiné}}=\min\left(Q_{\mathrm{disponible}},Q_{\max}\right).$$

La prise d’eau accepte au maximum **$41\,\mathrm{m^3/s}$ pour les deux turbines réunies**. En **mai, juin, juillet et août**, la rivière dépasse ce seuil. L’excédent est délesté dans la rivière et chacune des quatre cases du DR3 reçoit 41.

En septembre, le DR3 donne $39\,\mathrm{m^3/s}$, juste sous le seuil.

### Q1.9

> [!INDICATION]
> Quelle masse d’eau franchit la chute en une seconde ? Quelle énergie chaque kilogramme cède-t-il en descendant de la hauteur trouvée en Q1.7 ?

#### Solution

À plein débit, $1\,000\times41$ kg d’eau, soit 41 000 kg, franchissent la chute chaque seconde. Chaque kilogramme perd $gh$ joules d’énergie potentielle de pesanteur. La puissance brute est donc

$$
\begin{aligned}
P_p &= \rho_{\mathrm{eau}}\,g\,h\,Q_{\max}\\
&= 1\,000\times9{,}81\times273\times41\,\mathrm{W}\\
&= 109\,803\,330\,\mathrm{W}\\
&\approx \boxed{109{,}80\,\mathrm{MW}}.
\end{aligned}
$$

On place cette puissance dans la case $P_p$ du DR2 et dans les quatre cases de mai à août de la ligne « Puissance hydraulique » du DR3.

> [!METHODE]
> À chute constante, la puissance hydraulique est proportionnelle au débit. Celle de septembre doit donc se situer légèrement sous celle d’août.

### Q1.10

> [!INDICATION]
> Encadrer mentalement la galerie d’amenée et le puits blindé sur le DR2. Quelles puissances traversent les deux extrémités de cet ensemble ?

> [!INDICATION]
> Utiliser une différence pour trouver les pertes et un quotient pour obtenir le rendement.

#### Solution

La galerie et le puits reçoivent la puissance brute $P_p$ et délivrent $P_c$ aux turbines.

$$
\begin{aligned}
P_{\mathrm{perdue}} &= P_p-P_c\\
&\approx (109{,}8-106{,}4)\,\mathrm{MW}\\
&\approx \boxed{3{,}4\,\mathrm{MW}}.
\end{aligned}
$$

Le rendement est la fraction de la puissance brute qui parvient aux turbines.

$$
\begin{aligned}
\eta_1 &= \frac{P_c}{P_p}\\
&\approx \frac{106{,}4}{109{,}8}\\
&\approx 0{,}969.
\end{aligned}
$$

Les pertes représentent environ 3,1 % de la puissance disponible. La valeur à inscrire au centième sur le DR2 est **0,97**.

### Q1.11

> [!INDICATION]
> Écrire chaque rendement comme un quotient de puissances. Chercher l’opération qui fait disparaître les deux puissances intermédiaires.

#### Solution

La puissance de sortie d’un étage alimente l’étage suivant. En multipliant les trois rendements, $P_c$ et $P_{\text{méca}}$ se simplifient.

$$
\begin{aligned}
\eta_{\mathrm{global}} &= \frac{P_c}{P_p}\times\frac{P_{\text{méca}}}{P_c}\times\frac{P_{\text{élec}}}{P_{\text{méca}}}\\
&= \frac{P_{\text{élec}}}{P_p}.
\end{aligned}
$$

Avec les valeurs arrondies du DR2, le calcul demandé donne

$$
\begin{aligned}
\eta_{\mathrm{global}} &= \eta_1\eta_2\eta_3\\
&\approx 0{,}97\times0{,}94\times0{,}95\\
&\approx \boxed{0{,}866}.
\end{aligned}
$$

On inscrit **0,866**, soit **86,6 %**, sur le DR3. Le rapport direct de 95 MW à 109,80333 MW donne 86,52 %. Cet écart vient de l’arrondi de $\eta_1$ au centième.

### Q1.12

> [!INDICATION]
> Cette fois, partir de l’eau et suivre les conversions jusqu’à l’électricité. Comparer ensuite le résultat à la puissance déjà inscrite sur le DR2.

#### Solution

À plein débit, les alternateurs délivrent la fraction $\eta_{\mathrm{global}}$ de la puissance de la chute.

$$
\begin{aligned}
P_{\text{élec}} &= \eta_{\mathrm{global}}\,P_p\\
&\approx 0{,}866\times109{,}8\,\mathrm{MW}\\
&\approx 95{,}09\,\mathrm{MW}.
\end{aligned}
$$

On retient **95 MW de mai à août**, ce qui correspond à la puissance nominale des deux alternateurs.

> [!METHODE]
> Vérifier le bilan à pleine charge en additionnant les pertes. L’amenée perd environ 3,4 MW, les turbines 6,4 MW et les alternateurs 5 MW. On retrouve bien les 14,8 MW d’écart entre la chute et la sortie électrique.

### Q1.13

> [!INDICATION]
> Faire l’inventaire des cases laissées vides sur le DR3. Calculer le nombre d’heures d’un mois selon la convention de l’épreuve.

> [!INDICATION]
> Pour le total annuel, additionner la ligne des énergies une fois complétée. Les puissances déjà imprimées dans les autres colonnes ont été arrondies.

#### Solution

**Rappel de cours.** À puissance constante, l’énergie est le produit de la puissance par la durée. On calcule cette durée en heures pour chaque mois de 30 jours.

$$
\begin{aligned}
\Delta t &= 30\times24\,\mathrm{h}\\
&= 720\,\mathrm{h}.
\end{aligned}
$$

Pour chacun des quatre mois à pleine puissance,

$$
\begin{aligned}
E_{\mathrm{mois}} &= P_{\text{élec}}\,\Delta t\\
&= 95\times720\,\mathrm{MWh}\\
&= \boxed{68\,400\,\mathrm{MWh}}.
\end{aligned}
$$

Les deux cases communes du DR3 indiquent **273 m** de chute et un rendement de **0,866**. Les quatre mois complétés sont en gras.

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

Les huit mois déjà renseignés totalisent 292 397 MWh. Les quatre mois à plein débit ajoutent 273 600 MWh.

$$
\begin{aligned}
E_{\mathrm{an}} &= \sum_m E_m\\
&= (292\,397+4\times68\,400)\,\mathrm{MWh}\\
&= \boxed{565\,997\,\mathrm{MWh}}.
\end{aligned}
$$

> [!PIEGE]
> En janvier, 86,6 % de 34,82 MW donnent 30,15 MW, alors que le DR3 indique 29,83 MW. Les huit mois imprimés suivent tous, à l’arrondi près, un rapport voisin de 0,857. Pour le bilan annuel, conserver les huit énergies fournies, dont les 21 476 MWh de janvier.

### Q1.14

> [!INDICATION]
> Exprimer les deux productions dans la même unité. Pour calculer un gain relatif, prendre l’ancienne production comme référence. De quelle donnée aurait-on aussi besoin pour comparer les rendements ?

#### Solution

Le rendement atteint **86,6 %** à plein débit. La production passe de 405 à 565,997 GWh par an, soit **39,8 % de plus**. La nouvelle centrale produit donc nettement plus, grâce à son débit de 41 m³/s sous 273 m de chute et à son rendement global. Sans l’énergie hydraulique reçue auparavant, on ne peut comparer les rendements.

> [!METHODE]
> En GWh, le gain relatif se calcule par $(565{,}997-405)/405$. Une hausse de production peut venir d’une hauteur de chute plus grande, d’un débit exploité plus élevé ou de pertes plus faibles.

## Étude 3 — Comment réguler le débit d’eau dans la turbine pour optimiser la production d’électricité ?

L’automate commande l’orientation des aubes directrices. On vérifie la résolution des capteurs et la durée de transmission de leurs mesures.

**Rappel de cours.** La chaîne d’information recueille les mesures et élabore les ordres. La chaîne d’énergie fournit à l’actionneur la puissance nécessaire à leur exécution.

### Q1.15

> [!INDICATION]
> Suivre les mesures jusqu’à l’automate, puis l’énergie électrique de l’alimentation au moteur.

> [!INDICATION]
> Observer la nature de l’énergie à l’entrée et à la sortie de chaque composant. Où passe-t-on de l’électricité au mouvement ?

#### Solution

Le débitmètre délivre un courant analogique, le codeur absolu un mot numérique. Seule la mesure du débit passe par le convertisseur à 10 bits.

| Chaîne | Éléments repérés sur le DR4 | Fonction à inscrire | Rôle |
|---|---|---|---|
| Information | Débitmètre et codeur absolu | **Acquérir** | Mesurer le débit et la position |
| Information | Convertisseur à 10 bits et automate | **Traiter** | Numériser la mesure de débit et calculer l’ordre de commande |
| Énergie | Variateur de vitesse | **Distribuer** | Régler l’alimentation électrique du moteur |
| Énergie | Moteur | **Convertir** | Produire un mouvement de rotation |
| Énergie | Anneau de contrôle | **Transmettre** | Communiquer le mouvement aux aubes directrices |

L’anneau fait pivoter les directrices pour modifier la section de passage de l’eau. Les nouvelles mesures de débit et de position permettent à l’automate de corriger sa commande.

### Q1.16

> [!INDICATION]
> Tracer la caractéristique du débitmètre. Quelle est son ordonnée à l’origine ? Comment déterminer sa pente ?

#### Solution

Le courant vaut 4 mA à débit nul. Avec $I$ en mA et $Q$ en m³/s, la droite $I(Q)=I(0)+aQ$ a pour pente

$$
\begin{aligned}
a &= \frac{I(80)-I(0)}{80-0}\\
&= \frac{20-4}{80}\\
&= 0{,}2.
\end{aligned}
$$

La relation **$I(Q)=4+0{,}2Q$** donne bien 10 mA pour un débit de $30\,\mathrm{m^3/s}$, comme dans le tableau. On l’applique aux deux limites de fonctionnement d’une turbine.

$$
\begin{aligned}
I_{\min} &= (4+0{,}2\times8{,}2)\,\mathrm{mA}\\
&= \boxed{5{,}64\,\mathrm{mA}}.
\end{aligned}
$$

$$
\begin{aligned}
I_{\max} &= (4+0{,}2\times20{,}5)\,\mathrm{mA}\\
&= \boxed{8{,}10\,\mathrm{mA}}.
\end{aligned}
$$

> [!PIEGE]
> Chaque turbine possède son débitmètre. À plein débit, chacun mesure la moitié du débit de la centrale.

### Q1.17

> [!INDICATION]
> Repérer sur le DR4 le nombre de bits du convertisseur. Distinguer la plage électrique complète de l’appareil de la plage utilisée en fonctionnement normal.

#### Solution

**Rappel de cours.** Avec $N$ bits, on forme $2^N$ mots binaires. Le quantum représente un pas de conversion.

Le convertisseur analogique-numérique (CAN) du DR4 possède 10 bits. Il répartit l’étendue de 4 à 20 mA en 1 024 intervalles.

$$
\begin{aligned}
q &= \frac{I_{\mathrm{haut}}-I_{\mathrm{bas}}}{2^N}\\
&= \frac{20-4}{2^{10}}\,\mathrm{mA}\\
&= \boxed{0{,}015625\,\mathrm{mA}}.
\end{aligned}
$$

Un pas représente donc **15,625 µA**.

> [!PIEGE]
> Les codes vont de 0 à 1 023 inclus. On compte 1 024 codes, même si le plus grand s’écrit 1 023 en décimal.

### Q1.18

> [!INDICATION]
> Relever la valeur de courant imposée juste avant la question. Compter les pas depuis le bas de l’échelle, puis chercher quelle puissance de deux intervient dans le résultat.

#### Solution

La consigne impose ici **8 mA**. On compte les pas depuis le bas de l’échelle, à 4 mA.

$$
\begin{aligned}
n &= \frac{I_{\max}-I_{\mathrm{bas}}}{q}\\
&= \frac{8-4}{0{,}015625}\\
&= 256.
\end{aligned}
$$

Comme $256=2^8$, seul le bit de rang 8 vaut 1. Le mot de dix bits commence au rang 9.

| Rang du bit | 9 | 8 | 7 | 6 | 5 | 4 | 3 | 2 | 1 | 0 |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| Valeur | 0 | 1 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |

$$\boxed{n=(01\,0000\,0000)_2}$$

> [!METHODE]
> En ajoutant 256 quanta aux 4 mA du départ, on doit retrouver le courant imposé.

### Q1.19

> [!INDICATION]
> La fiche DT10 d’un codeur multitour donne deux nombres de bits. Repérer celui qui décrit les positions distinctes de l’arbre pendant un tour.

#### Solution

Le DT10 réserve **13 bits** au codage de la position dans un tour. Chaque bit peut prendre deux valeurs.

$$
\begin{aligned}
N_{\max} &= 2^{13}\\
&= \boxed{8\,192\ \text{pas par tour}}.
\end{aligned}
$$

Les 12 bits de la ligne suivante servent à compter les tours entiers.

### Q1.20

> [!INDICATION]
> Rapporter le nombre de pas d’un tour à son angle en degrés. Quelle grandeur obtient-on en inversant ce rapport ?

#### Solution

Un tour de 360° comporte 8 192 pas. Pour un degré, on obtient en moyenne

$$
\begin{aligned}
N_{\mathrm{pas}} &= \frac{N_{\max}}{360}\\
&= \frac{8\,192}{360}\\
&\approx \boxed{22{,}76\ \text{pas par degré}}.
\end{aligned}
$$

La résolution est l’angle entre deux positions consécutives.

$$
\begin{aligned}
P_{\mathrm{RE}} &= \frac{1}{N_{\mathrm{pas}}}\\
&= \frac{360}{8\,192}\ \text{degré par pas}\\
&\approx \boxed{0{,}044^\circ\ \text{par pas}}.
\end{aligned}
$$

### Q1.21

> [!INDICATION]
> Lire la cote sous le bus de la figure 5. Parcourir le tableau des débits du plus rapide au plus lent jusqu’à trouver une portée suffisante.

#### Solution

Le bus CAN relie les capteurs à l’unité de traitement sur **900 m** (figure 5). La liaison Ethernet est distincte.

| Débit envisagé | Longueur maximale | Compatibilité avec 900 m |
|---|---:|---|
| 125 kbit/s | 500 m | Portée insuffisante |
| 62,5 kbit/s | 1 000 m | Portée suffisante |

Au-delà de 125 kbit/s, la portée descend sous 500 m. Le débit maximal est donc **62,5 kbit/s**.

> [!PIEGE]
> Le tableau donne des configurations disponibles. Un débit obtenu par interpolation ne figure pas parmi les réglages proposés.

### Q1.22

> [!INDICATION]
> Après conversion en bits par seconde, quelle opération donne des secondes par bit ?

#### Solution

Le bus émet 62 500 bits en une seconde. La durée d’un bit est l’inverse du débit $D$.

$$
\begin{aligned}
T &= \frac{1}{D}\\
&= \frac{1}{62\,500}\,\mathrm{s}\\
&= 0{,}000016\,\mathrm{s}\\
&= \boxed{16\,\mu\mathrm{s}}.
\end{aligned}
$$

### Q1.23

> [!INDICATION]
> Dans la figure 6, séparer les champs de longueur fixe du champ de longueur variable. Une trame sans donnée utile occupe-t-elle encore le bus ?

> [!INDICATION]
> Calculer les deux longueurs extrêmes en bits. Quel cas est le plus contraignant pour le réseau ?

#### Solution

On additionne les champs fixes de la figure 6, du bit de début aux sept bits de fin, en passant par l’arbitrage, la commande, le contrôle et l’acquittement.

$$
\begin{aligned}
n_{\mathrm{fixe}} &= 1+12+6+16+2+7\\
&= 44\ \text{bits}.
\end{aligned}
$$

Selon que le champ de données contient 0 ou 64 bits, la trame compte **44 ou 108 bits**. On multiplie chaque longueur par la durée d’un bit.

$$
\begin{aligned}
T_{\mathrm{trame,min}} &= n_{\mathrm{fixe}}T\\
&= 44\times16\,\mu\mathrm{s}\\
&= \boxed{704\,\mu\mathrm{s}}.
\end{aligned}
$$

$$
\begin{aligned}
T_{\mathrm{trame,max}} &= (n_{\mathrm{fixe}}+64)T\\
&= 108\times16\,\mu\mathrm{s}\\
&= \boxed{1\,728\,\mu\mathrm{s}}.
\end{aligned}
$$

**On retient 1,728 ms par trame** pour que les 64 bits de données puissent tous être transmis.

### Q1.24

> [!INDICATION]
> Les dix capteurs partagent le même support. Représenter sur une ligne de temps l’envoi successif d’une trame complète par chacun.

#### Solution

Sur le bus partagé, on additionne les durées des dix trames les plus longues.

$$
\begin{aligned}
T_{\mathrm{trame,tot}} &= 10\,T_{\mathrm{trame,max}}\\
&= 10\times1\,728\,\mu\mathrm{s}\\
&= 17\,280\,\mu\mathrm{s}\\
&= \boxed{17{,}28\,\mathrm{ms}}.
\end{aligned}
$$

On compte uniquement les champs de la figure 6, sans attente entre les trames.

### Q1.25

> [!INDICATION]
> Pour chaque exigence, comparer deux grandeurs de même unité. Se demander si une valeur plus petite améliore ou dégrade le service rendu.

#### Solution

Le pas angulaire de **0,044°** est environ onze fois plus petit que le seuil de 0,5°. Le critère de résolution est donc satisfait.

La Q1.23 demande d’étudier le cas le plus défavorable. Le sujet écrit « temps minimum », formulation qui ne peut viser qu’une borne supérieure : on interprète donc les 20 ms comme le délai maximal pour acheminer les dix mesures.

$$
\begin{aligned}
\Delta T &= T_{\mathrm{disponible}}-T_{\mathrm{trame,tot}}\\
&= (20-17{,}28)\,\mathrm{ms}\\
&= \boxed{2{,}72\,\mathrm{ms}}.
\end{aligned}
$$

La marge est positive. **Les deux critères sont respectés dans le modèle étudié.**

> [!PIEGE]
> La résolution indique l’écart entre deux positions codables. Elle ne suffit pas, à elle seule, à prouver que l’erreur absolue de mesure est inférieure à une tolérance donnée.

## Partie 2 — Les vérins choisis sont-ils correctement dimensionnés ?

On étudie la poussée de l’eau au début de la manœuvre. Le poids de la vanne est négligé pour le tracé, puis pris en compte pour vérifier les deux vérins.

**Rappel de cours.** Lorsqu’un solide est en équilibre sous trois forces coplanaires non parallèles, leurs supports passent par un même point et leur somme vectorielle est nulle.

### Q2.1

> [!INDICATION]
> Repérer dans le DT3 la hauteur de la partie mobile qui ferme une voie du barrage.

> [!INDICATION]
> Quelle dimension intervient au carré dans la formule de la poussée ?

#### Solution

L’exigence 1.1.1 du DT3 précise que chaque voie comporte une vanne de hauteur **$h=3{,}4\,\mathrm{m}$** et de largeur **$L=10\,\mathrm{m}$**.

Dans le modèle du sujet, la pression croît de zéro en surface à $\rho_{\mathrm{eau}}gh$ au bas de la vanne. On multiplie sa valeur moyenne par la surface $Lh$.

$$
\begin{aligned}
F_C &= \frac{\rho_{\mathrm{eau}}gh}{2}\,Lh\\
&= \frac{1}{2}\rho_{\mathrm{eau}}gLh^2\\
&= \frac{1}{2}\times1\,000\times9{,}81\times10\times3{,}4^2\,\mathrm{N}\\
&= 567\,018\,\mathrm{N}\\
&\approx \boxed{567\,\mathrm{kN}}.
\end{aligned}
$$

Cette force s’exerce sur **une vanne entière**.

### Q2.2

> [!INDICATION]
> Isoler la vanne sans son poids. Repérer sur le DR5 le support de la poussée en C et celui de l’action du vérin en B.

> [!INDICATION]
> Prolonger ces deux supports et utiliser la propriété de concours des trois forces pour déterminer la droite passant par A.

#### Solution

La poussée agit horizontalement en C. La longueur du vecteur à l’échelle demandée est

$$
\begin{aligned}
\ell_C &= \frac{F_C}{100\,\mathrm{kN/cm}}\\
&\approx \frac{567}{100}\,\mathrm{cm}\\
&= \boxed{5{,}67\,\mathrm{cm}}.
\end{aligned}
$$

Sur le DR5, la construction se fait en trois étapes.

1. À partir de **C**, tracer la flèche de 5,67 cm **horizontalement vers la gauche**.
2. Prolonger l’axe de la tige qui passe par **B** jusqu’à l’horizontale de C. Nommer **I** l’intersection, située légèrement au-dessus et à gauche de B.
3. Joindre le pivot **A** à **I**. La réaction du pivot a pour support **la droite (AI)**, inclinée vers le bas lorsqu’on va d’A vers I.

Les moments des actions en B et C sont nuls en I. À l’équilibre, celui de la réaction en A doit donc l’être aussi.

> [!PIEGE]
> Relier directement A à B fausserait le tracé. L’axe du vérin coupe l’horizontale de C un peu au-dessus de son attache.

### Q2.3

> [!INDICATION]
> Sur les axes à droite du DR5, reporter les directions obtenues en Q2.2 par des parallèles.

> [!INDICATION]
> À la pointe du vecteur connu, tracer une parallèle à l’axe du vérin. Comment fermer le triangle ?

#### Solution

Le poids étant négligé, l’équilibre s’écrit

$$\vec F_C+\vec F_B+\vec F_A=\vec 0.$$

On nomme O, P et R les sommets du triangle des forces.

1. Tracer de O vers P la poussée de l’eau, sur 5,67 cm vers la gauche.
2. Par P, tracer la parallèle à l’axe du vérin. Par O, tracer la parallèle à (AI). Elles se coupent en R.
3. Parcourir le triangle de O à P, puis à R et enfin à O. Mesurer ses côtés à l’échelle de 100 kN par centimètre.

| Côté | Action | Sens sur le DR5 | Longueur lue | Intensité approchée |
|---|---|---|---:|---:|
| OP | Eau en C | Vers la gauche | 5,67 cm | 567 kN |
| PR | Vérins en B | Vers le haut et légèrement à gauche | 2,3 cm | **230 kN** |
| RO | Pivot en A | Vers la droite et le bas | 6,4 cm | **640 kN** |

**La réaction en A dépasse 567 kN** car la poussée de l’eau et la traction en B ont toutes deux une composante vers la gauche. Les valeurs de 643 kN et 227 kN du DR5 corrigé correspondent donc respectivement à A et B. Les cases imprimées les intervertissent.

> [!METHODE]
> Les supports concourants donnent les directions. La fermeture du triangle fixe les sens et permet de mesurer les intensités.

### Q2.4

> [!INDICATION]
> Après la Q2.3, quelle charge le sujet fixe-t-il pour une seule tige ? Sur quelle section s’exerce-t-elle ?

> [!INDICATION]
> Exprimer la contrainte et la limite élastique dans la même unité avant de calculer leur rapport.

#### Solution

Poids compris, l’effort total en B vaut désormais 300 kN. Les deux vérins se partagent la charge.

$$
\begin{aligned}
F_{\text{vérin}} &= \frac{F_B}{2}\\
&= 150\,\mathrm{kN}.
\end{aligned}
$$

**Section de la tige.** Le disque plein de 10 cm de diamètre a un rayon de 0,05 m.

$$
\begin{aligned}
S &= \pi\left(\frac{d}{2}\right)^2\\
&= \pi\times0{,}05^2\,\mathrm{m^2}\\
&\approx \boxed{7{,}854\times10^{-3}\,\mathrm{m^2}}.
\end{aligned}
$$

**Contrainte normale.** En traction simple, on rapporte l’effort axial à la section d’acier.

$$
\begin{aligned}
\sigma &= \frac{F_{\text{vérin}}}{S}\\
&= \frac{150\,000}{\pi\times0{,}05^2}\,\mathrm{Pa}\\
&\approx \boxed{19{,}1\,\mathrm{MPa}}.
\end{aligned}
$$

**Coefficient de sécurité.** Le rapport de la limite élastique à la contrainte de service est sans unité.

$$
\begin{aligned}
C_s &= \frac{R_e}{\sigma}\\
&\approx \frac{220}{19{,}1}\\
&\approx \boxed{11{,}5}.
\end{aligned}
$$

> [!METHODE]
> Le diamètre de 100 mm donne une section de 7 854 mm² environ. Une force en N divisée par une aire en mm² donne directement des MPa.

### Q2.5

> [!INDICATION]
> Sur la face du piston située du côté de la tige, quelle partie du disque reste accessible au fluide sous pression ?

> [!INDICATION]
> Soustraire les deux aires circulaires. Utiliser ensuite la relation entre pression, aire utile et force exercée par le fluide.

#### Solution

**Rappel de cours.** Une pression uniforme $p$ sur une aire $S_u$ produit une force d’intensité $pS_u$. Côté tige, le fluide agit sur une couronne.

$$
\begin{aligned}
S_u &= \frac{\pi D^2}{4}-\frac{\pi d^2}{4}\\
&= \frac{\pi}{4}(0{,}18^2-0{,}10^2)\,\mathrm{m^2}\\
&\approx 0{,}01759\,\mathrm{m^2}.
\end{aligned}
$$

Pour un effort de 150 kN par vérin, la pression nécessaire vaut

$$
\begin{aligned}
p &= \frac{F_{\text{vérin}}}{S_u}\\
&= \frac{4F_{\text{vérin}}}{\pi(D^2-d^2)}\\
&= \frac{4\times150\,000}{\pi(0{,}18^2-0{,}10^2)}\,\mathrm{Pa}\\
&\approx \boxed{8{,}53\,\mathrm{MPa}}.
\end{aligned}
$$

Comme un bar vaut $10^5\,\mathrm{Pa}$, la pression requise est d’environ **85,3 bar**.

> [!PIEGE]
> Pour la contrainte de la tige, on prend la section d’acier. Pour la pression du fluide, on calcule l’aire de la couronne en soustrayant les deux aires circulaires.

### Q2.6

> [!INDICATION]
> Comparer séparément le coefficient de sécurité et la pression à leurs seuils. Dans quel sens chaque inégalité doit-elle être vérifiée ?

#### Solution

**Tenue de la tige.** Le coefficient de 11,5 dépasse le minimum de 10. Une seconde vérification consiste à calculer la contrainte admissible.

$$
\begin{aligned}
\sigma_{\mathrm{adm}} &= \frac{R_e}{C_{s,\mathrm{requis}}}\\
&= \frac{220}{10}\,\mathrm{MPa}\\
&= 22\,\mathrm{MPa}.
\end{aligned}
$$

La contrainte de 19,1 MPa reste inférieure aux 22 MPa admissibles.

**Pression disponible.** L’exploitation prévoit 120 bar, soit 12 MPa. La marge vaut

$$
\begin{aligned}
\Delta p &= p_{\mathrm{disponible}}-p_{\text{nécessaire}}\\
&\approx (12-8{,}53)\,\mathrm{MPa}\\
&\approx 3{,}47\,\mathrm{MPa}.
\end{aligned}
$$

Il reste environ **34,7 bar**. **Les deux vérins conviennent pour la charge étudiée de 150 kN chacun.**

## Bilan

| Pour résoudre une question analogue | Contrôle utile sur ce sujet |
|---|---|
| Choisir une solution à partir d’une grille | Conserver les pondérations fournies et justifier le critère défavorable de la solution retenue. |
| Remonter une chaîne de puissance | Retrouver 100 MW mécaniques en partant de 95 MW électriques, puis vérifier le bilan des pertes. |
| Passer d’une puissance à une énergie | Calculer les heures de fonctionnement. Ici, les quatre mois à plein débit produisent ensemble 273 600 MWh. |
| Numériser une mesure | Repérer la valeur physique correspondant au code zéro et contrôler le nombre de bits. |
| Vérifier une durée de transmission | Compter tous les champs de la trame la plus longue et additionner les durées sur le support partagé. |
| Résoudre un équilibre à trois forces | Déterminer les supports, fermer le triangle, puis vérifier les sens des composantes horizontales. |
| Vérifier un vérin | Distinguer la section pleine de la tige et la surface annulaire du piston. |

Pour réviser, refaire le DR2 dans les deux sens, puis le triangle du DR5 sans regarder les longueurs. Vérifier le bilan des puissances dans le premier cas et la somme des forces dans le second.
