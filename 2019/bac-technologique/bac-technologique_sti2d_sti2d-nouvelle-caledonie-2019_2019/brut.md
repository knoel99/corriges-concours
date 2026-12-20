# Bac technologique STI2D — sti2d nouvelle caledonie 2019 2019 · Corrigé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | GPT-6.2 Sol | max · standard | non renseignée | — |
| Révision | Claude Haiku 5.5 | max · standard | 20/12/2026 | [voir le diff](https://github.com/knoel99/corriges-concours/commit/208bdc4ed37b219b583b9c31506c4d8360e81667#diff-2b9f8e97e7297c596ea3040cf94142ade01d23772cec45e63dbad9be3fe6d2ed) |

## Présentation du sujet

L’épreuve d’enseignements technologiques transversaux (19ET2D, coefficient 8) dure quatre heures, avec calculatrice. Elle porte sur le nouvel aménagement hydroélectrique de Romanche-Gavet. La partie 1, prévue pour trois heures, étudie l’intégration environnementale, la production électrique et la régulation du débit. La partie 2, indépendante et prévue pour une heure, vérifie le dimensionnement des vérins d’une vanne.

## Partie 1 — Comment réduire l’impact environnemental et augmenter la production hydroélectrique de la rivière ?

### Étude 1 — Comment réduire l’impact environnemental de la centrale ?

### Q1.1

#### Solution

Le regroupement des six centrales et des cinq barrages en une centrale et un barrage réduit le nombre d’obstacles sur la Romanche et l’emprise des ouvrages en surface. La centrale et la galerie d’amenée sont souterraines, conformément à l’exigence d’intégration paysagère du DT3. Le DT2 prévoit de rendre à la rivière un aspect plus naturel et de permettre la remontée des poissons au barrage restant.

Le DT1 complète cette restauration par des îlots végétalisés en pied de berge pour la faune terrestre, dont le castor, ainsi que par la végétalisation des digues et des replantations. La mise en situation de la partie 2 précise qu’un débit minimal de 4 m³/s doit rester dans la rivière pour des raisons écologiques. **Le projet réduit donc l’impact paysager et rétablit des connexions écologiques.**

### Q1.2

#### Solution

Le DT1 prévoit **des cheminements piétons et cyclables en crête de digue, un sentier pédestre d’environ 9 km et trois accès à la rivière pour le kayak**, repérés sur la carte.

### Q1.3

#### Solution

Le barrage coupe la continuité du cours d’eau. La passe permet aux poissons de le franchir vers l’amont et de retrouver l’accès à leurs habitats. Le DT4 signale notamment la truite fario et le saumon de fontaine.

On code la possibilité de passage des migrateurs par +1 pour les quatre dispositifs. Les ralentisseurs conviennent surtout aux grands poissons, ce que sanctionne déjà la ligne sur l’ensemble des espèces. Pour l’impact visuel, on attribue +1 à la rivière artificielle, dont le DT7 indique l’aspect le plus naturel, et −1 aux trois ouvrages aménagés visibles sur le DR1.

| Critère du DR1 | Bassins successifs | Ralentisseurs | Écluses et ascenseurs | Rivière artificielle |
|---|---:|---:|---:|---:|
| Remontée de toutes les espèces aquatiques | +1 | −1 | +1 | +1 |
| Remontée des poissons migrants | +1 | +1 | +1 | +1 |
| Impact visuel | −1 | −1 | −1 | +1 |
| Maintenance | +1 | +1 | −1 | +1 |
| Coût | +1 | +1 | −1 | −2 |
| Espace occupé | +1 | +1 | +2 | −1 |
| **Total** | **+4** | **+2** | **+1** | **+1** |

**La passe à bassins successifs obtient le meilleur total.** Elle fractionne la chute en petits ressauts franchissables par plusieurs espèces.

### Q1.4

#### Solution

**Le remplacement de cinq barrages par un seul réduit les obstacles sur la Romanche. Une passe permet aux poissons de franchir le barrage restant. La centrale souterraine et la végétalisation des berges améliorent l’intégration des ouvrages dans la vallée.**

### Étude 2 — Comment améliorer le rendement énergétique ?

### Q1.5

#### Solution

Les rendements de chaque turbine Francis et de chaque alternateur sont donnés sur le DT3. On reporte sur le DR2 le rendement des turbines puis celui des alternateurs.

$$\boxed{\eta_2 = 94\,\%}$$

$$\boxed{\eta_3 = 95\,\%}$$

### Q1.6

#### Solution

La puissance électrique totale en sortie des deux alternateurs est de 95 MW. La puissance mécanique à l’entrée des alternateurs est la puissance de sortie des turbines.

$$P_{\text{méca}} = \frac{P_{\text{élec}}}{\eta_3}$$

$$\boxed{P_{\text{méca}} = 100\ \mathrm{MW}}$$

La puissance hydraulique à l’entrée des turbines correspond à $P_\mathrm{c}$ sur le DR2.

$$P_\mathrm{c} = \frac{P_{\text{méca}}}{\eta_2}$$

$$\boxed{P_\mathrm{c} \simeq 106{,}38\ \mathrm{MW}}$$

### Q1.7

#### Solution

Le DT5 indique $Z_{\text{amont}}=705\ \mathrm{m}$ et $Z_{\text{aval}}=432\ \mathrm{m}$. La chute brute est la différence d’altitude.

$$h = Z_{\text{amont}} - Z_{\text{aval}}$$

$$\boxed{h = 273\ \mathrm{m}}$$

Cette hauteur s’applique à tous les mois du DR3.

### Q1.8

#### Solution

Le DT6 fixe le débit maximal accepté par les deux turbines à **41 m³/s**. Les barres de **mai, juin, juillet et août** dépassent ce seuil sur la figure 3. Les valeurs numériques du DR3 le confirment : le débit le plus élevé qu’il renseigne est celui de septembre, 39 m³/s, sous le seuil ; les quatre mois sans valeur sont donc ceux où la figure 3 dépasse 41 m³/s. On inscrit donc **41 m³/s dans chacune de ces quatre cases du DR3**. Les autres débits turbinés sont ceux qui figurent déjà dans le tableau.

### Q1.9

#### Solution

$$P_\mathrm{p} = \rho_{\text{eau}} g h Q_{\max}$$

$$P_\mathrm{p} = 1000\times 9{,}81\times 273\times 41\ \mathrm{W}$$

$$P_\mathrm{p} \simeq 1{,}098\times 10^{8}\ \mathrm{W}$$

$$\boxed{P_\mathrm{p} \simeq 109{,}80\ \mathrm{MW}}$$

Cette valeur est à reporter sur le DR2 et dans les quatre colonnes de mai à août du DR3.

### Q1.10

#### Solution

La perte est l’écart entre la puissance hydraulique sans pertes et celle qui parvient aux turbines.

$$P_{\text{perdue}} = P_\mathrm{p} - P_\mathrm{c}$$

$$\boxed{P_{\text{perdue}} \simeq 3{,}42\ \mathrm{MW}}$$

Le rendement de l’amenée d’eau à reporter sur le DR2 est

$$\eta_1 = \frac{P_\mathrm{c}}{P_\mathrm{p}}$$

$$\boxed{\eta_1 \simeq 96{,}89\,\%}$$

### Q1.11

#### Solution

Le DR2 permet de calculer le rendement de la chute brute jusqu’à la sortie des alternateurs. Les trois rendements de cette chaîne se multiplient.

$$\eta_{\text{globale}} = \eta_1\eta_2\eta_3$$

Dans le produit, les puissances intermédiaires se simplifient.

$$\eta_{\text{globale}} = \frac{P_{\text{élec}}}{P_\mathrm{p}}$$

$$\boxed{\eta_{\text{globale}} \simeq 86{,}52\,\%}$$

On reporte ce rendement sur le DR3. Les données préremplies du DR3 correspondent à un rendement différent, voisin de 85,67 % d’après le rapport des puissances de septembre.

### Q1.12

#### Solution

$$P_{\text{élec,max}} = \eta_{\text{globale}} P_{\mathrm{p,max}}$$

$$\boxed{P_{\text{élec,max}} = 95\ \mathrm{MW}}$$

On retrouve la puissance électrique totale du DR2 en conservant les chiffres du calcul jusqu’au résultat. Reporter **95 MW** dans les quatre cases vides de la ligne « Puissance centrale », de mai à août.

### Q1.13

#### Solution

Chaque mois est modélisé par une durée de 720 h.

$$E_{\text{mois}} = P_{\text{élec}}\,\Delta t$$

$$E_{\text{mois,max}} = 95\times 720\ \mathrm{MWh}$$

$$\boxed{E_{\text{mois,max}} = 68\,400\ \mathrm{MWh}}$$

Le tableau reprend les valeurs fournies et les cases complétées. La chute est de 273 m et le rendement à inscrire en Q1.11 est de 86,52 %.

| Mois | Débit turbiné (m³/s) | Puissance hydraulique (MW) | Puissance centrale (MW) | Énergie mensuelle (MWh) |
|---|---:|---:|---:|---:|
| Janvier | 13 | 34,82 | 29,83 | 21 476 |
| Février | 15 | 40,17 | 34,42 | 24 779 |
| Mars | 18 | 48,21 | 41,30 | 29 735 |
| Avril | 29 | 77,67 | 66,54 | 47 907 |
| Mai | 41 | 109,80 | 95 | 68 400 |
| Juin | 41 | 109,80 | 95 | 68 400 |
| Juillet | 41 | 109,80 | 95 | 68 400 |
| Août | 41 | 109,80 | 95 | 68 400 |
| Septembre | 39 | 104,45 | 89,48 | 64 427 |
| Octobre | 24 | 64 | 55 | 39 647 |
| Novembre | 22 | 59 | 50 | 36 343 |
| Décembre | 17 | 46 | 39 | 28 083 |

La somme des huit énergies déjà inscrites vaut 292 397 MWh. La somme des douze colonnes du DR3 complété donne

$$E_{\text{an,DR3}} = (292\,397 + 4\times 68\,400)\ \mathrm{MWh}$$

$$\boxed{E_{\text{an,DR3}} = 565\,997\ \mathrm{MWh}}$$

Si l’on recalcule tous les mois avec le rendement de Q1.11 et une chute constante, la puissance électrique est proportionnelle au débit turbiné.

$$P_{\text{élec}}(Q) = P_{\text{élec,max}}\frac{Q}{Q_{\max}}$$

La somme des douze débits mensuels du tableau vaut 341 m³/s. Le total recalculé est donc

$$E_{\text{an,recalculé}} = 720\times 95\times \frac{341}{41}\ \mathrm{MWh}$$

$$\boxed{E_{\text{an,recalculé}} \simeq 568\,888\ \mathrm{MWh}}$$

### Q1.14

#### Solution

**La nouvelle centrale a un rendement calculé de 86,5 %. Le DR3 complété estime sa production annuelle à 566 GWh, soit environ 40 % de plus que le maximum de 405 GWh des anciennes installations. La comparaison de leurs rendements demanderait aussi l’énergie hydraulique reçue par les anciens ouvrages.**

### Étude 3 — Comment réguler le débit d’eau dans la turbine Francis pour optimiser la production d’électricité ?

### Q1.15

#### Solution

| Chaîne | Élément repéré sur le DR4 | Fonction à inscrire |
|---|---|---|
| Information | Débitmètre et codeur absolu | **Acquérir** |
| Information | Automate, précédé du CAN 10 bits pour le débitmètre | **Traiter** |
| Énergie | Variateur de vitesse | **Distribuer** |
| Énergie | Moteur | **Convertir** |
| Énergie | Anneau de contrôle | **Transmettre** |

### Q1.16

#### Solution

Les deux débits sont compris entre 0 et 30 m³/s. L’interpolation s’écrit, avec $I$ en mA et $Q$ en m³/s,

$$I(Q) = 4 + \frac{10-4}{30-0}\,Q$$

$$\boxed{I_{\min} = 5{,}64\ \mathrm{mA}}$$

$$\boxed{I_{\max} = 8{,}10\ \mathrm{mA}}$$

### Q1.17

#### Solution

Sur le DR4, le CAN de 10 bits reçoit le signal 4–20 mA du débitmètre. En prenant cet intervalle comme plage de conversion, la formule du DT9 donne

$$q = \frac{I_{\text{haut}}-I_{\text{bas}}}{2^{10}}$$

$$\boxed{q = 0{,}015\,625\ \mathrm{mA}}$$

### Q1.18

#### Solution

Sur la plage 4–20 mA, le code nul correspond à 4 mA. Pour la valeur de 8 mA demandée, l’indice $n$ de quantification est

$$n = \frac{I_{\max}-I_{\text{bas}}}{q}$$

$$n = \frac{8-4}{0{,}015\,625}$$

$$n = 256$$

Sur 10 bits, le mot à la sortie du CAN est **0100000000**.

### Q1.19

#### Solution

Le DT10 donne 13 bits pour la position dans un tour.

$$N_{\max} = 2^{13}$$

$$\boxed{N_{\max} = 8\,192\ \text{pas par tour}}$$

### Q1.20

#### Solution

$$N_{\text{pas}} = \frac{N_{\max}}{360}$$

$$\boxed{N_{\text{pas}} \simeq 22{,}76\ \text{pas par degré}}$$

$$\mathrm{PRE} = \frac{1}{N_{\text{pas}}}$$

$$\boxed{\mathrm{PRE} \simeq 0{,}043\,9^\circ\ \text{par pas}}$$

### Q1.21

#### Solution

Le bus CAN mesure 900 m d’après la figure 5. À 125 kbit/s, la longueur maximale est de 500 m. Le réglage immédiatement inférieur admet jusqu’à 1 000 m.

$$\boxed{D_{\max} = 62{,}5\ \mathrm{kbit/s}}$$

### Q1.22

#### Solution

$$T = \frac{1}{D_{\max}}$$

$$T = \frac{1}{62\,500}\ \mathrm{s}$$

$$\boxed{T = 16\ \mathrm{\mu s}}$$

### Q1.23

#### Solution

D’après la figure 6, le nombre de bits hors données est

$$N_{\text{fixe}} = 1+12+6+16+2+7$$

$$N_{\text{fixe}} = 44\ \text{bits}$$

Le champ de données va de 0 à 64 bits. La trame comporte donc de 44 à 108 bits dans le format fourni.

$$T_{\text{TRAME,min}} = 44\,T$$

$$\boxed{T_{\text{TRAME,min}} = 0{,}704\ \mathrm{ms}}$$

$$T_{\text{TRAME,max}} = 108\,T$$

$$\boxed{T_{\text{TRAME,max}} = 1{,}728\ \mathrm{ms}}$$

**Il faut retenir 1,728 ms** pour couvrir la trame la plus longue. La durée minimale est la borne du format, obtenue avec un champ de données vide.

### Q1.24

#### Solution

Les dix trames se succèdent sur le bus. Avec une trame de longueur maximale par capteur, on obtient

$$T_{\text{TRAME,tot}} = 10\,T_{\text{TRAME,max}}$$

$$\boxed{T_{\text{TRAME,tot}} = 17{,}28\ \mathrm{ms}}$$

### Q1.25

#### Solution

Le pas angulaire du codeur, environ 0,044°, est inférieur à 0,5°. Les dix trames sont transmises en 17,28 ms au plus dans le modèle du sujet, pour un délai alloué de 20 ms. **Les deux exigences du cahier des charges sont satisfaites dans ce modèle.**

## Partie 2

### Étude 4 — Les vérins choisis sont-ils correctement dimensionnés ?

### Q2.1

#### Solution

Le DT3 donne **3,4 m pour la hauteur de la vanne** et 10 m pour sa largeur. Le volet supérieur est un élément distinct.

$$\lVert\vec F_{\text{eau}\to\text{vanne}}\rVert = \frac{\rho_{\text{eau}}gLh^2}{2}$$

$$\lVert\vec F_{\text{eau}\to\text{vanne}}\rVert = \frac{1000\times 9{,}81\times 10\times 3{,}4^2}{2}\ \mathrm{N}$$

$$\boxed{\lVert\vec F_{\text{eau}\to\text{vanne}}\rVert \simeq 567\ \mathrm{kN}}$$

### Q2.2

#### Solution

Sur le DR5, tracer en **C une flèche horizontale de 5,67 cm vers la gauche**, de l’amont vers l’aval dans la disposition du DT5. Cette longueur représente 567 kN à l’échelle demandée.

Prolonger l’axe du vérin passant par B jusqu’à son intersection $I$ avec l’horizontale passant par C. Les deux droites d’action se coupent en $I$, donc l’équilibre impose que la réaction en A passe aussi par ce point. **La direction cherchée en A est la droite $(AI)$.**

### Q2.3

#### Solution

On note $\vec F_C$ la poussée de l’eau. Sans le poids, l’équilibre impose

$$\vec F_A+\vec F_B+\vec F_C = \vec 0$$

À la pointe du vecteur $\vec F_C$, tracer la parallèle à l’axe du vérin. Par son origine, tracer la parallèle à $(AI)$. L’intersection ferme le triangle des forces. La lecture du DR5 donne environ 6,4 cm pour la réaction en A, dirigée vers $I$, et 2,2 cm pour l’effort en B, dirigé vers le haut de l’axe du vérin.

$$\boxed{\lVert\vec F_A\rVert \simeq 640\ \mathrm{kN}}$$

$$\boxed{\lVert\vec F_B\rVert \simeq 220\ \mathrm{kN}}$$

### Q2.4

#### Solution

Pour la suite, l’énoncé impose 150 kN par vérin, poids de la vanne compris. La section droite de la tige de diamètre 0,10 m est

$$S_{\text{tige}} = \frac{\pi d^2}{4}$$

$$\boxed{S_{\text{tige}} \simeq 7{,}85\times 10^{-3}\ \mathrm{m^2}}$$

La valeur absolue de la contrainte normale dans la tige est

$$\lvert\sigma\rvert = \frac{F_{\text{vérin}}}{S_{\text{tige}}}$$

$$\boxed{\lvert\sigma\rvert \simeq 19{,}1\ \mathrm{MPa}}$$

Avec la limite élastique $R_{\mathrm{e}}$ de 220 MPa, le coefficient de sécurité vaut

$$s = \frac{R_{\mathrm{e}}}{\lvert\sigma\rvert}$$

$$\boxed{s \simeq 11{,}5}$$

### Q2.5

#### Solution

Pour le mouvement considéré, la pression agit sur la section annulaire du piston côté tige.

$$p = \frac{4F_{\text{vérin}}}{\pi(D^2-d^2)}$$

$$p = \frac{4\times 150\,000}{\pi(0{,}18^2-0{,}10^2)}\ \mathrm{Pa}$$

$$\boxed{p \simeq 8{,}53\ \mathrm{MPa}}$$

Il faut une pression d’environ **85,3 bar** par vérin.

### Q2.6

#### Solution

Le coefficient de sécurité de 11,5 dépasse l’exigence de 10. La pression nécessaire de 85,3 bar est inférieure aux 120 bar disponibles. **Les vérins sont correctement dimensionnés pour l’effort de calcul de 150 kN par vérin, selon les deux critères de l’énoncé.**

## Bilan

- La centrale souterraine et le barrage unique réduisent l’emprise visible et les obstacles. Le DR1 conduit à retenir la passe à bassins successifs selon la notation proposée.
- La chute de 273 m et le débit maximal de 41 m³/s donnent 109,80 MW hydrauliques. Le rendement global calculé de 86,52 % donne 95 MW électriques à plein débit. Le DR3 complété donne une production annuelle d’environ 566 GWh.
- Le pas du codeur est d’environ 0,044°. Le temps maximal des dix trames est de 17,28 ms selon le format de l’énoncé.
- Pour les vérins, le calcul nominal donne un coefficient de sécurité de 11,5 et une pression requise de 85,3 bar.
