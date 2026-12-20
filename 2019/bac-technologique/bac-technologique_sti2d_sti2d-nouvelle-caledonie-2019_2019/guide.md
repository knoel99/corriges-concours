# Bac technologique STI2D — sti2d nouvelle caledonie 2019 2019 · Corrigé guidé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | GPT-6.2 Sol | max · standard | non renseignée | — |
| Révision | Claude Haiku 5.5 | max · standard | 20/12/2026 | [voir le diff](https://github.com/knoel99/corriges-concours/commit/208bdc4ed37b219b583b9c31506c4d8360e81667#diff-7b8b873ab4de389329e54080e6e7569e81f9389baa1e63930d1e28b2e1f38d91) |

## Présentation du sujet

L’épreuve d’enseignements technologiques transversaux de STI2D (19ET2D, coefficient 8) dure quatre heures, avec calculatrice et sans documents personnels. Les 31 questions portent sur la transformation des aménagements de la Romanche entre Livet et Gavet.

- **Trois heures pour la partie 1.** L’étude 1 exploite les documents sur les aménagements des berges et les passes à poissons. L’étude 2 utilise un bilan de puissances pour compléter la production mensuelle et annuelle. L’étude 3 suit la régulation du débit, de la mesure à la commande des directrices, et vérifie la résolution du codeur et le délai de transmission.
- **Une heure pour la partie 2.** L’étude 4 part de la poussée de l’eau sur une vanne. Elle passe par un équilibre de trois forces et se termine par deux vérifications sur les vérins.

Les deux parties sont indépendantes. En partie 1, relever les données et avancer de Q1.5 à Q1.13 en tenant à jour les DR2 et DR3. Les conversions et les lectures des questions Q1.15 à Q1.22 sont courtes une fois les schémas repérés. En partie 2, l’effort fourni après Q2.3 permet de traiter la fin de l’étude même si la construction graphique prend du temps.

## Partie 1 — Comment réduire l’impact environnemental et augmenter la production hydroélectrique de la rivière ?

### Étude 1 — Comment réduire l’impact environnemental de la centrale ?

La continuité écologique permet à la faune de circuler entre ses habitats le long du cours d’eau et des berges. Un barrage interrompt la circulation des poissons. Une passe aménage un trajet de franchissement, avec un compromis entre efficacité pour la faune, emprise, coût et intégration paysagère.

### Q1.1

> [!INDICATION]
> Repérer dans le DT2 les objectifs concernant le cours d’eau. Chercher ensuite, dans le DT1 et le DT3, les aménagements qui permettent de les atteindre.

#### Solution

Le regroupement des six centrales et des cinq barrages en une centrale et un barrage réduit le nombre d’obstacles sur la Romanche et l’emprise des ouvrages en surface. La centrale et la galerie d’amenée sont souterraines, conformément à l’exigence d’intégration paysagère du DT3. Le DT2 prévoit de rendre à la rivière un aspect plus naturel et de permettre la remontée des poissons au barrage restant.

Le DT1 complète cette restauration par des îlots végétalisés en pied de berge pour la faune terrestre, dont le castor, ainsi que par la végétalisation des digues et des replantations. La mise en situation de la partie 2 précise qu’un débit minimal de 4 m³/s doit rester dans la rivière pour des raisons écologiques. **Le projet réduit donc l’impact paysager et rétablit des connexions écologiques.**

La figure 2 situe l’usine et les transformateurs sous terre, et le DT8 indique l’ouvrage de restitution en aval. Le tunnel d’amenée de 9,3 km mentionné au DT3 permet de regrouper la production à Gavet. Les actions du DT1 concernent ensuite les milieux liés à la rivière, par exemple les déplacements à couvert le long des berges.

### Q1.2

> [!INDICATION]
> Parcourir le texte et la carte du DT1. Quels usages des berges et de la rivière y sont associés à un aménagement précis ?

#### Solution

Le DT1 prévoit **des cheminements piétons et cyclables en crête de digue, un sentier pédestre d’environ 9 km et trois accès à la rivière pour le kayak**, repérés sur la carte.

### Q1.3

> [!INDICATION]
> Partir des déplacements des poissons dans la rivière et de l’obstacle que constitue un barrage.

> [!INDICATION]
> Distinguer la remontée de poissons migrants et la capacité à faire passer toutes les espèces. Pour l’impact visuel, comparer les photos du DR1 et les descriptions du DT7. Additionner ensuite les points de chaque colonne.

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

> [!METHODE]
> Recopier les pondérations déjà données avant d’attribuer les notes manquantes. Le coût de la rivière artificielle est déjà noté −2 et l’encombrement des écluses et ascenseurs est déjà noté +2. Si l’on exige aussi le passage des migrateurs de petite taille, la note des ralentisseurs sur cette ligne peut être abaissée à −1. La passe à bassins conserve le meilleur total avec la notation visuelle retenue.

### Q1.4

> [!INDICATION]
> Construire une réponse courte avec un effet sur le cours d’eau et un effet sur le paysage. Appuyer chacun sur un choix concret du projet.

#### Solution

**Le remplacement de cinq barrages par un seul réduit les obstacles sur la Romanche. Une passe permet aux poissons de franchir le barrage restant. La centrale souterraine et la végétalisation des berges améliorent l’intégration des ouvrages dans la vallée.**

### Étude 2 — Comment améliorer le rendement énergétique ?

La puissance suit la chaîne de l’amenée d’eau aux turbines, puis aux alternateurs. Le rendement d’un étage sans apport d’énergie externe est le rapport de la puissance utile à la puissance reçue.

$$\eta = \frac{P_{\text{utile}}}{P_{\text{reçue}}}$$

Pour une chaîne en série, on multiplie les rendements des étages. Dans ce sujet, la puissance hydraulique est calculée à partir de la chute brute et du débit turbiné. En prenant une puissance moyenne constante sur un mois, on calcule ensuite l’énergie en multipliant cette puissance par la durée du mois.

### Q1.5

> [!INDICATION]
> Repérer les deux exigences du DT3 qui décrivent une conversion d’énergie. Suivre les flèches du DR2 pour associer chaque rendement à sa case.

#### Solution

Les rendements de chaque turbine Francis et de chaque alternateur sont donnés sur le DT3. On reporte sur le DR2 le rendement des turbines puis celui des alternateurs.

$$\boxed{\eta_2 = 94\,\%}$$

$$\boxed{\eta_3 = 95\,\%}$$

> [!METHODE]
> Pour des machines en parallèle de même rendement, la somme des puissances de sortie se calcule en appliquant ce rendement à la somme des puissances d’entrée. On utilise donc une seule fois le rendement du groupe de turbines et une seule fois celui du groupe d’alternateurs.

### Q1.6

> [!INDICATION]
> Remonter la chaîne depuis les 95 MW. Quelle puissance occupe à la fois la sortie des turbines et l’entrée des alternateurs ?

#### Solution

La puissance électrique totale en sortie des deux alternateurs est de 95 MW. La puissance mécanique à l’entrée des alternateurs est la puissance de sortie des turbines.

$$P_{\text{méca}} = \frac{P_{\text{élec}}}{\eta_3}$$

$$\boxed{P_{\text{méca}} = 100\ \mathrm{MW}}$$

La puissance hydraulique à l’entrée des turbines correspond à $P_\mathrm{c}$ sur le DR2.

$$P_\mathrm{c} = \frac{P_{\text{méca}}}{\eta_2}$$

$$\boxed{P_\mathrm{c} \simeq 106{,}38\ \mathrm{MW}}$$

> [!METHODE]
> Lorsqu’on connaît la sortie et qu’on cherche l’entrée, on divise par le rendement. Ici les 95 MW sont la somme des deux puissances de 47,5 MW données par le DT3. Les 100 MW et 106,38 MW représentent également les puissances des deux machines de chaque groupe réunies.

### Q1.7

> [!INDICATION]
> Identifier sur le DT5 l’altitude du plan d’eau amont et celle côté centrale. Exprimer le dénivelé entre ces deux niveaux.

#### Solution

Le DT5 indique $Z_{\text{amont}}=705\ \mathrm{m}$ et $Z_{\text{aval}}=432\ \mathrm{m}$. La chute brute est la différence d’altitude.

$$h = Z_{\text{amont}} - Z_{\text{aval}}$$

$$\boxed{h = 273\ \mathrm{m}}$$

Cette hauteur s’applique à tous les mois du DR3.

> [!PIEGE]
> Les 13,5 m indiqués au DT5 mesurent la hauteur du barrage sur fondation. Pour la chute exploitée par la centrale, on compare les deux altitudes le long du trajet de l’eau.

### Q1.8

> [!INDICATION]
> Sur la figure 3, comparer le sommet des barres à la ligne horizontale. Que représente cette ligne ?

> [!INDICATION]
> Sur le DR3, les cases à remplir donnent le débit qui passe dans les turbines. Examiner ce que devient l’eau quand le débit en rivière dépasse leur capacité.

#### Solution

Le DT6 fixe le débit maximal accepté par les deux turbines à **41 m³/s**. Les barres de **mai, juin, juillet et août** dépassent ce seuil sur la figure 3. Les valeurs numériques du DR3 le confirment : le débit le plus élevé qu’il renseigne est celui de septembre, 39 m³/s, sous le seuil ; les quatre mois sans valeur sont donc ceux où la figure 3 dépasse 41 m³/s. On inscrit donc **41 m³/s dans chacune de ces quatre cases du DR3**. Les autres débits turbinés sont ceux qui figurent déjà dans le tableau.

On peut écrire le plafonnement du débit avec $Q_{\text{disponible}}$ pour le débit disponible dans le modèle du DR3.

$$Q_{\text{turbiné}} = \min(Q_{\text{disponible}}, Q_{\max})$$

Au maximum, le débit est de 20,5 m³/s par turbine. Le surplus reste dans la rivière.

### Q1.9

> [!INDICATION]
> Appliquer la formule de l’énoncé avec la chute brute et le débit total des deux turbines. Effectuer le calcul en SI, puis convertir les watts en mégawatts.

#### Solution

$$P_\mathrm{p} = \rho_{\text{eau}} g h Q_{\max}$$

$$P_\mathrm{p} = 1000\times 9{,}81\times 273\times 41\ \mathrm{W}$$

$$P_\mathrm{p} \simeq 1{,}098\times 10^{8}\ \mathrm{W}$$

$$\boxed{P_\mathrm{p} \simeq 109{,}80\ \mathrm{MW}}$$

Cette valeur est à reporter sur le DR2 et dans les quatre colonnes de mai à août du DR3.

À hauteur de chute constante, la puissance hydraulique disponible est proportionnelle au débit turbiné. On peut retrouver une valeur déjà inscrite au DR3 en remplaçant le débit maximal par celui de septembre.

$$P_\mathrm{p}(39\ \mathrm{m^3/s}) \simeq 104{,}45\ \mathrm{MW}$$

### Q1.10

> [!INDICATION]
> Identifier la puissance à l’entrée et la puissance à la sortie du sous-ensemble « amenée d’eau ». Faire intervenir ces mêmes grandeurs dans le calcul de la perte et du rendement.

#### Solution

La perte est l’écart entre la puissance hydraulique sans pertes et celle qui parvient aux turbines.

$$P_{\text{perdue}} = P_\mathrm{p} - P_\mathrm{c}$$

$$\boxed{P_{\text{perdue}} \simeq 3{,}42\ \mathrm{MW}}$$

Le rendement de l’amenée d’eau à reporter sur le DR2 est

$$\eta_1 = \frac{P_\mathrm{c}}{P_\mathrm{p}}$$

$$\boxed{\eta_1 \simeq 96{,}89\,\%}$$

La fraction de puissance dissipée dans la galerie et le puits vaut environ 3,11 % de la puissance hydraulique brute. La somme de cette fraction et du rendement de l’amenée doit donner 100 %.

### Q1.11

> [!INDICATION]
> Écrire chaque rendement comme un rapport de puissances. En formant leur produit, repérer les puissances présentes au numérateur et au dénominateur.

#### Solution

Le DR2 permet de calculer le rendement de la chute brute jusqu’à la sortie des alternateurs. Les trois rendements de cette chaîne se multiplient.

$$\eta_{\text{globale}} = \eta_1\eta_2\eta_3$$

Dans le produit, les puissances intermédiaires se simplifient.

$$\eta_{\text{globale}} = \frac{P_{\text{élec}}}{P_\mathrm{p}}$$

$$\boxed{\eta_{\text{globale}} \simeq 86{,}52\,\%}$$

On reporte ce rendement sur le DR3. Les données préremplies du DR3 correspondent à un rendement différent, voisin de 85,67 % d’après le rapport des puissances de septembre.

Pour retrouver la valeur implicite du DR3, on peut diviser les deux puissances préremplies de septembre.

$$\eta_{\text{DR3,septembre}} = \frac{89{,}48}{104{,}45}$$

Cet écart explique les deux évaluations de l’énergie annuelle en Q1.13.

### Q1.12

> [!INDICATION]
> Utiliser la puissance hydraulique de Q1.9 et le rendement trouvé en Q1.11. Chercher sur le DR2 la valeur qui permet de vérifier le calcul.

#### Solution

$$P_{\text{élec,max}} = \eta_{\text{globale}} P_{\mathrm{p,max}}$$

$$\boxed{P_{\text{élec,max}} = 95\ \mathrm{MW}}$$

On retrouve la puissance électrique totale du DR2 en conservant les chiffres du calcul jusqu’au résultat. Reporter **95 MW** dans les quatre cases vides de la ligne « Puissance centrale », de mai à août.

> [!METHODE]
> Garder le rendement sous forme non arrondie, soit le rapport des puissances de Q1.11. Sa multiplication par la même puissance hydraulique redonne exactement la puissance nominale. Avec le rendement exprimé en pourcentage, il faut d’abord le convertir en proportion.

### Q1.13

> [!INDICATION]
> Convertir en heures la durée du mois conventionnel. Choisir les unités de puissance et de temps pour obtenir directement des MWh.

> [!INDICATION]
> Pour contrôler le total annuel, vérifier quelles cases du DR3 sont déjà renseignées. On peut aussi appliquer un unique modèle de puissance aux douze débits mensuels.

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

Le calcul à rendement constant revient à pondérer chaque débit par la même durée de 720 h. En septembre, par exemple, on obtient à partir du débit de 39 m³/s

$$P_{\text{élec}}(39\ \mathrm{m^3/s}) = 95\,\frac{39}{41}\ \mathrm{MW}$$

$$E_{\text{septembre,recalculé}} \simeq 65\,063\ \mathrm{MWh}$$

La valeur de 64 427 MWh est celle que fournit le DR3 pour ce mois. Pour sommer les énergies recalculées, on conserve les valeurs de puissance avant arrondi.

### Q1.14

> [!INDICATION]
> Exprimer les productions annuelles dans la même unité. Vérifier quelles grandeurs supplémentaires seraient nécessaires pour comparer des rendements.

#### Solution

**La nouvelle centrale a un rendement calculé de 86,5 %. Le DR3 complété estime sa production annuelle à 566 GWh, soit environ 40 % de plus que le maximum de 405 GWh des anciennes installations. La comparaison de leurs rendements demanderait aussi l’énergie hydraulique reçue par les anciens ouvrages.**

> [!METHODE]
> Le gain de production se calcule en rapportant les quelque 161 GWh supplémentaires aux 405 GWh de référence. Le rendement compare pour sa part l’énergie utile à l’énergie reçue durant une même période.

### Étude 3 — Comment réguler le débit d’eau dans la turbine Francis pour optimiser la production d’électricité ?

Dans une boucle de régulation, les capteurs fournissent des informations sur le système. L’automate les utilise pour agir sur le débit par l’intermédiaire des directrices. La conversion analogique-numérique donne un mot de longueur finie. En transmission série, la durée d’un message dépend du nombre total de bits envoyés et du débit du bus. Le sigle CAN désigne le convertisseur analogique-numérique sur le DR4 et le bus de communication sur les figures 5 et 6.

### Q1.15

> [!INDICATION]
> Suivre d’abord les signaux de mesure et de commande dans le DR4. Puis suivre l’énergie électrique depuis la source jusqu’au premier élément qui fournit un mouvement.

#### Solution

| Chaîne | Élément repéré sur le DR4 | Fonction à inscrire |
|---|---|---|
| Information | Débitmètre et codeur absolu | **Acquérir** |
| Information | Automate, précédé du CAN 10 bits pour le débitmètre | **Traiter** |
| Énergie | Variateur de vitesse | **Distribuer** |
| Énergie | Moteur | **Convertir** |
| Énergie | Anneau de contrôle | **Transmettre** |

Le débitmètre délivre un courant analogique que le convertisseur transforme en mot numérique. Le codeur produit déjà une information numérique de position. L’automate exploite ces deux mesures pour commander le variateur. Enfin, le moteur entraîne l’anneau qui transmet le mouvement aux directrices, dont l’orientation règle le passage de l’eau.

### Q1.16

> [!INDICATION]
> Encadrer les deux débits par des valeurs d’étalonnage. Déterminer la pente du segment correspondant et le courant à débit nul.

#### Solution

Les deux débits sont compris entre 0 et 30 m³/s. L’interpolation s’écrit, avec $I$ en mA et $Q$ en m³/s,

$$I(Q) = 4 + \frac{10-4}{30-0}\,Q$$

$$\boxed{I_{\min} = 5{,}64\ \mathrm{mA}}$$

$$\boxed{I_{\max} = 8{,}10\ \mathrm{mA}}$$

> [!METHODE]
> Entre deux points d’étalonnage, on multiplie l’écart de débit à la borne basse par la pente du segment. Puis on ajoute le courant de cette borne. Ici la pente vaut 0,20 mA pour chaque m³/s.

> [!PIEGE]
> Le débit nul correspond à 4 mA. Ce courant de départ doit figurer dans l’expression du courant mesuré.

### Q1.17

> [!INDICATION]
> Le DT9 donne la relation de pleine échelle. Rechercher sur le DR4 le nombre de bits du CAN et les bornes du courant qui lui est transmis.

#### Solution

Sur le DR4, le CAN de 10 bits reçoit le signal 4–20 mA du débitmètre. En prenant cet intervalle comme plage de conversion, la formule du DT9 donne

$$q = \frac{I_{\text{haut}}-I_{\text{bas}}}{2^{10}}$$

$$\boxed{q = 0{,}015\,625\ \mathrm{mA}}$$

Les 10 bits donnent 1 024 niveaux sur une étendue de 16 mA. Un quantum correspond à une variation de **15,625 µA** sur cette plage.

### Q1.18

> [!INDICATION]
> Compter les quanta à partir de la borne basse de la plage. Décomposer l’entier obtenu en puissances de deux, puis respecter la largeur du mot de sortie.

#### Solution

Sur la plage 4–20 mA, le code nul correspond à 4 mA. Pour la valeur de 8 mA demandée, l’indice $n$ de quantification est

$$n = \frac{I_{\max}-I_{\text{bas}}}{q}$$

$$n = \frac{8-4}{0{,}015\,625}$$

$$n = 256$$

Sur 10 bits, le mot à la sortie du CAN est **0100000000**.

Le nombre obtenu est une puissance de deux.

$$256 = 2^8$$

Le bit de poids $2^8$ vaut donc 1. Les autres valent 0, y compris le bit de tête de poids $2^9$.

### Q1.19

> [!INDICATION]
> Dans le DT10, repérer la ligne qui décrit l’angle à l’intérieur d’un seul tour. Le codeur possède un champ distinct pour compter les tours effectués.

#### Solution

Le DT10 donne 13 bits pour la position dans un tour.

$$N_{\max} = 2^{13}$$

$$\boxed{N_{\max} = 8\,192\ \text{pas par tour}}$$

Le codeur est absolu multitours. Les 12 bits dédiés au comptage des rotations mémorisent jusqu’à 4 096 tours selon le DT10. Seuls les 13 bits de position dans le tour interviennent dans le calcul du pas angulaire.

### Q1.20

> [!INDICATION]
> Un tour représente 360°. Passer du nombre de pas par tour au nombre de pas par degré, puis inverser ce dernier rapport.

#### Solution

$$N_{\text{pas}} = \frac{N_{\max}}{360}$$

$$\boxed{N_{\text{pas}} \simeq 22{,}76\ \text{pas par degré}}$$

$$\mathrm{PRE} = \frac{1}{N_{\text{pas}}}$$

$$\boxed{\mathrm{PRE} \simeq 0{,}043\,9^\circ\ \text{par pas}}$$

On peut obtenir le même pas angulaire en divisant directement l’angle d’un tour par le nombre de positions dans ce tour.

$$\mathrm{PRE} = \frac{360^\circ}{8\,192}$$

### Q1.21

> [!INDICATION]
> Lire la longueur portée sur le bus de la figure 5. Dans le tableau, chercher le débit le plus élevé dont la longueur admissible couvre cette distance.

#### Solution

Le bus CAN mesure 900 m d’après la figure 5. À 125 kbit/s, la longueur maximale est de 500 m. Le réglage immédiatement inférieur admet jusqu’à 1 000 m.

$$\boxed{D_{\max} = 62{,}5\ \mathrm{kbit/s}}$$

> [!METHODE]
> Pour ce choix, on compare la longueur réelle à une longueur maximale admissible pour chaque réglage du tableau. La cote de 900 m porte sur le bus CAN qui relie les capteurs à l’unité de traitement. La liaison Ethernet entre cette unité et le PC est une autre liaison.

### Q1.22

> [!INDICATION]
> Exprimer le débit en bits par seconde et en déduire le temps nécessaire pour transmettre un seul bit.

#### Solution

$$T = \frac{1}{D_{\max}}$$

$$T = \frac{1}{62\,500}\ \mathrm{s}$$

$$\boxed{T = 16\ \mathrm{\mu s}}$$

À ce débit, la durée d’un bit exprimée en millisecondes vaut également 0,016 ms. Cette unité permet de calculer directement les durées des trames à la question suivante.

### Q1.23

> [!INDICATION]
> Additionner les largeurs des champs fixes de la figure 6. Déterminer ensuite les deux tailles extrêmes permises par le champ de données.

> [!INDICATION]
> Choisir le cas qui laisse le moins de temps disponible pour les autres capteurs.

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

La borne haute utilise les huit octets du champ de données, quelle que soit la quantité de données envoyée effectivement par un codeur.

> [!PIEGE]
> Inclure tous les champs de la figure dans la durée de chaque trame. Même une trame à charge utile courte comprend des bits d’arbitrage, de commande, de contrôle, d’acquittement, de début et de fin.

### Q1.24

> [!INDICATION]
> Considérer la transmission successive d’une trame par capteur. Utiliser la borne choisie à la question précédente.

#### Solution

Les dix trames se succèdent sur le bus. Avec une trame de longueur maximale par capteur, on obtient

$$T_{\text{TRAME,tot}} = 10\,T_{\text{TRAME,max}}$$

$$\boxed{T_{\text{TRAME,tot}} = 17{,}28\ \mathrm{ms}}$$

### Q1.25

> [!INDICATION]
> Comparer séparément les résultats de résolution et de temps de collecte aux exigences. Mettre toutes les durées dans la même unité.

#### Solution

Le pas angulaire du codeur, environ 0,044°, est inférieur à 0,5°. Les dix trames sont transmises en 17,28 ms au plus dans le modèle du sujet, pour un délai alloué de 20 ms. **Les deux exigences du cahier des charges sont satisfaites dans ce modèle.**

La vérification temporelle traite 20 ms comme la durée allouée à la collecte. La marge de calcul vaut

$$\Delta t_{\text{marge}} = (20-17{,}28)\ \mathrm{ms}$$

$$\boxed{\Delta t_{\text{marge}} = 2{,}72\ \mathrm{ms}}$$

Le calcul utilise la structure de trame de la figure 6, avec une trame par capteur sur le cycle.

## Partie 2

### Étude 4 — Les vérins choisis sont-ils correctement dimensionnés ?

La vanne est étudiée au début de la manœuvre. Le poids est écarté pour la construction graphique, puis l’énoncé fixe la charge de dimensionnement des deux vérins avec le poids. Pour un solide en équilibre, la somme des forces et la somme des moments sont nulles.

$$\sum \vec F = \vec 0$$

$$\sum \vec M_A = \vec 0$$

Le moment d’une force autour de A a pour norme l’intensité de la force multipliée par la distance perpendiculaire de A à sa droite d’action. Une fois l’effort par vérin fixé, la résistance de la tige se calcule sur sa section droite et la pression sur la surface hydraulique côté tige.

### Q2.1

> [!INDICATION]
> Chercher dans le DT3 l’exigence « Partie barrage ». Sur le DT5, identifier la vanne secteur et son clapet supérieur.

#### Solution

Le DT3 donne **3,4 m pour la hauteur de la vanne** et 10 m pour sa largeur. Le volet supérieur est un élément distinct.

$$\lVert\vec F_{\text{eau}\to\text{vanne}}\rVert = \frac{\rho_{\text{eau}}gLh^2}{2}$$

$$\lVert\vec F_{\text{eau}\to\text{vanne}}\rVert = \frac{1000\times 9{,}81\times 10\times 3{,}4^2}{2}\ \mathrm{N}$$

$$\boxed{\lVert\vec F_{\text{eau}\to\text{vanne}}\rVert \simeq 567\ \mathrm{kN}}$$

La pression hydrostatique augmente linéairement avec la profondeur. En prenant la hauteur mouillée de l’énoncé, la pression moyenne sur la projection verticale de la vanne vaut

$$p_{\text{moy}} = \rho_{\text{eau}}g\frac{h}{2}$$

La multiplication par l’aire projetée $Lh$ donne le terme en $h^2$ dans la formule de la poussée.

### Q2.2

> [!INDICATION]
> Placer la poussée au point C dans le sens imposé par la retenue, puis convertir sa norme en longueur. Utiliser l’intersection des deux droites d’action déjà tracées.

#### Solution

Sur le DR5, tracer en **C une flèche horizontale de 5,67 cm vers la gauche**, de l’amont vers l’aval dans la disposition du DT5. Cette longueur représente 567 kN à l’échelle demandée.

Prolonger l’axe du vérin passant par B jusqu’à son intersection $I$ avec l’horizontale passant par C. Les deux droites d’action se coupent en $I$, donc l’équilibre impose que la réaction en A passe aussi par ce point. **La direction cherchée en A est la droite $(AI)$.**

> [!METHODE]
> Au point d’intersection des supports de deux forces, leurs moments sont nuls. L’équilibre des moments impose alors que la troisième force passe par ce point. On peut ainsi déterminer sa direction avant de construire le triangle des forces.

### Q2.3

> [!INDICATION]
> Translater les trois vecteurs pour que leurs extrémités se suivent. Quelle figure obtient-on lorsque leur somme est nulle ?

> [!INDICATION]
> Pour vérifier l’effort du vérin, écrire l’équilibre des moments autour du pivot de la vanne. Mesurer les distances perpendiculaires aux droites d’action.

#### Solution

On note $\vec F_C$ la poussée de l’eau. Sans le poids, l’équilibre impose

$$\vec F_A+\vec F_B+\vec F_C = \vec 0$$

À la pointe du vecteur $\vec F_C$, tracer la parallèle à l’axe du vérin. Par son origine, tracer la parallèle à $(AI)$. L’intersection ferme le triangle des forces. La lecture du DR5 donne environ 6,4 cm pour la réaction en A, dirigée vers $I$, et 2,2 cm pour l’effort en B, dirigé vers le haut de l’axe du vérin.

$$\boxed{\lVert\vec F_A\rVert \simeq 640\ \mathrm{kN}}$$

$$\boxed{\lVert\vec F_B\rVert \simeq 220\ \mathrm{kN}}$$

On peut contrôler les normes en prenant les moments autour de A. La réaction en A a un moment nul au pivot. Si $d_C$ et $d_B$ sont les distances perpendiculaires de A aux droites d’action en C et B, les deux autres moments se compensent.

$$\lVert\vec F_B\rVert\,d_B = \lVert\vec F_C\rVert\,d_C$$

Le rapport $d_C/d_B$ lu sur le DR5 est voisin de 0,39. Il donne environ 220 kN pour les deux vérins ensemble dans le modèle sans poids. Au besoin, on contrôle la norme en A en projetant les forces suivant une horizontale vers la droite et une verticale vers le haut. L’axe de B fait un angle $\alpha$ d’environ 8° avec la verticale.

$$F_{Ax} = \lVert\vec F_C\rVert+\lVert\vec F_B\rVert\sin\alpha$$

$$F_{Ay} = -\lVert\vec F_B\rVert\cos\alpha$$

$$\lVert\vec F_A\rVert = \sqrt{F_{Ax}^2+F_{Ay}^2}$$

On retrouve une réaction d’environ 640 kN. Les mesures du dessin justifient de donner les efforts à la dizaine de kilonewtons.

### Q2.4

> [!INDICATION]
> Utiliser la charge par vérin donnée après Q2.3. Calculer l’aire du disque de la tige, puis exprimer la contrainte et la limite élastique dans la même unité.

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

On peut aussi utiliser une tige de diamètre 100 mm. La section vaut alors environ 7 854 mm². En divisant 150 000 N par cette section, la contrainte sort directement en N/mm², unité égale au MPa.

> [!PIEGE]
> À partir de Q2.4, repartir de l’effort total conventionnel de 300 kN indiqué par l’énoncé. Chaque vérin en reprend la moitié.

### Q2.5

> [!INDICATION]
> La formule se rapporte au côté tige. Identifier la surface qui reçoit la pression et l’effort à fournir par un seul vérin.

#### Solution

Pour le mouvement considéré, la pression agit sur la section annulaire du piston côté tige.

$$p = \frac{4F_{\text{vérin}}}{\pi(D^2-d^2)}$$

$$p = \frac{4\times 150\,000}{\pi(0{,}18^2-0{,}10^2)}\ \mathrm{Pa}$$

$$\boxed{p \simeq 8{,}53\ \mathrm{MPa}}$$

Il faut une pression d’environ **85,3 bar** par vérin.

La surface pressurisée est l’aire intérieure du tube diminuée de l’aire occupée par la tige.

$$S_{\text{annulaire}} = \frac{\pi(D^2-d^2)}{4}$$

$$S_{\text{annulaire}} \simeq 1{,}76\times10^{-2}\ \mathrm{m^2}$$

La pression nécessaire est l’effort par vérin divisé par cette aire. En utilisant les mètres et les newtons, on obtient la pression en pascals. La conversion utilise 100 000 Pa pour 1 bar.

### Q2.6

> [!INDICATION]
> Comparer le coefficient obtenu au minimum exigé et la pression nécessaire à la pression dont dispose l’exploitant.

#### Solution

Le coefficient de sécurité de 11,5 dépasse l’exigence de 10. La pression nécessaire de 85,3 bar est inférieure aux 120 bar disponibles. **Les vérins sont correctement dimensionnés pour l’effort de calcul de 150 kN par vérin, selon les deux critères de l’énoncé.**

Le critère de résistance peut également s’écrire sous la forme d’une contrainte admissible. Avec le coefficient imposé de 10,

$$\sigma_{\text{admissible}} = \frac{220\ \mathrm{MPa}}{10}$$

$$\boxed{\sigma_{\text{admissible}} = 22\ \mathrm{MPa}}$$

La contrainte calculée de 19,1 MPa reste inférieure à ce seuil. La pression disponible dépasse la pression nécessaire d’environ 35 bar.

## Bilan

- La centrale souterraine et le barrage unique réduisent l’emprise visible et les obstacles. Le DR1 conduit à retenir la passe à bassins successifs selon la notation proposée.
- La chute de 273 m et le débit maximal de 41 m³/s donnent 109,80 MW hydrauliques. Le rendement global calculé de 86,52 % donne 95 MW électriques à plein débit. Le DR3 complété porte la production annuelle à environ 566 GWh.
- Le pas du codeur est d’environ 0,044°. Le temps maximal des dix trames est de 17,28 ms selon le format de l’énoncé.
- Pour les vérins, le calcul nominal donne un coefficient de sécurité de 11,5 et une pression requise de 85,3 bar.
