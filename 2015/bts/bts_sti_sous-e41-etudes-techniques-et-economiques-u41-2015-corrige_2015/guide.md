# BTS STI — sous e41 etudes techniques et economiques — u41 2015 corrige 2015 · Corrigé guidé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | GPT-6.2 Sol | ultra · standard | non renseignée | — |
| Révision | Claude Haiku 5.5 | max · standard | 20/12/2026 | [voir le diff](https://github.com/knoel99/corriges-concours/commit/e9732db701c3573367da45df62fc581ec96afcbf#diff-92f81e71b333d137df1d81d7c5067a7c810456f79d299550ae58665dc9734c09) |

## Présentation du sujet

La sous-épreuve E41 du BTS Aménagement Finition, session 2015 (AFE4ETE), porte sur un collectif de 14 logements à Guipavas. Elle dure **8 h**, avec calculatrice autorisée. Le dossier candidat rassemble le dossier technique (DT), le dossier travail et les documents réponses (DR). Les annexes techniques donnent les conditions du marché et les données de calcul. Le dossier de correction AFE4ETE-C fournit des résultats et dessins de comparaison dont certaines valeurs doivent être recalculées.

- **Cloisons SAA 120, Q1 à Q7, 2 h conseillées.** Le dessin indique la composition et la disposition des éléments. Le métré mesure l'ouvrage. Le sous-détail de prix valorise un mètre carré, et le bon de commande convertit un besoin en conditionnements entiers.
- **Peinture, Q8 à Q16, 3 h conseillées.** Traiter d'abord les heures et le déboursé de l'équipe, puis les consommations, le prix unitaire et le développé des sas. Vérifier la sous-traitance du nettoyage avant de compléter le devis.
- **Revêtements de sols, Q17 à Q21, 2 h 30 conseillées.** Traduire les notices en opérations, distinguer la charge de main-d'œuvre et la durée du planning, puis comparer le prix de revient réel au prix vendu.

Il reste environ une demi-heure sur les temps conseillés pour reprendre les reports, les calculs de TVA et les totaux. Q6, Q14 et Q21 sont de bons points d'appui quand un dessin ou un métré prend du temps. La durée imprimée du Soytex diffère entre le DT 12 et le DR 10 : la solution chiffre les deux lectures et indique laquelle alimente le devis principal.

## Étude 1 — Cloisons SAA 120

**Rappel de cours.** La cloison associe deux parements, une ossature et un absorbant dans la cavité. Les joints des deux peaux sont décalés et les montants intermédiaires alternent d'une face à l'autre. L'étanchéité à l'air aux raccords complète ce dispositif acoustique. Les plans déterminent la quantité d'ouvrage, puis les ratios traduisent cette quantité en fournitures.

## 1.1 — Dessins de détails

Une coupe horizontale montre les parements, les montants et l'isolant. Une coupe verticale de pied complète le dessin en montrant le rail, le résilient et le mastic. À l'échelle $1/n$, une cote portée sur le plan est la dimension réelle divisée par $n$, exprimée dans la même unité.

### Q1
> [!INDICATION]
> Repérer sur le DR 1 les extrémités des deux cotes et déterminer de quel côté de la cloison se trouve l'intérieur de l'angle.

> [!INDICATION]
> Tracer d'abord le contour à l'échelle. Décomposer ensuite le détail en parements, cavité et raccord d'angle, en utilisant la nomenclature de Q3.

#### Solution

**DR 1 — Coupe horizontale à reporter au 1/5.** La cloison en L sépare la chambre 2, à l’intérieur de l’angle, du cellier. Les cotes hors tout des branches, 650 mm et 440 mm, donnent **130 mm et 88 mm sur le dessin**. L’épaisseur nominale de 120 mm donne **24 mm sur le dessin**.

~~~text
             branche de 130 mm
          ┌──────────────────────┐
Appui     │ 4+4   2/3 + 8   4+4 │
          └─────────────────┐    │
                            │    │  Cellier
            Chambre 2       │    │  branche de 88 mm
                            │    │
                            └────┘  Appui
~~~

Pour tracer le contour à la règle, placer l’origine au coin supérieur gauche du schéma et orienter les axes vers la droite et vers le bas. Relier successivement les points (en mm sur le dessin) **(0 ; 0), (130 ; 0), (130 ; 88), (106 ; 88), (106 ; 24), (0 ; 24)**, puis fermer le contour. Sur chaque face, tracer deux BA 13 (repère 4) à joints croisés et prolonger les parements au retour. Avec des plaques de 12,5 mm, tracer 2,5 mm par peau au 1/5. Représenter la reprise de l’angle par les profils d’ossature, la laine minérale (8) dans le vide et les vissages (5 à 7). Indiquer le joint papier (9) à l’angle rentrant et la bande armée (10) sur l’arête saillante, avec l’enduit de collage (11) et l’enduit de finition (12). Appliquer le code couleur de Q3. Le rail bas et les deux étanchéités se reportent sur le détail de pied décrit en Q2.

> [!METHODE]
> Pour un tracé de détail, coter l'épaisseur totale puis répartir les couches de chaque côté. Au retour, suivre chaque peau de plaque avec le crayon jusqu'à son raccord. La position des cotes hors tout sur le contour du L explique la variante de métré de Q4.

### Q2
> [!INDICATION]
> Dans une coupe à travers la partie courante, compter les peaux de chaque parement d'après le DT 7 bis.

> [!INDICATION]
> À partir du DR 2, distinguer les profils qui soutiennent le côté cellier et ceux qui soutiennent le côté chambre. Traiter le pied dans une vue verticale complémentaire.

#### Solution

**DR 2 — Coupe horizontale à reporter au 1/10.** Le segment droit de **1,98 m** donne un tracé de **198 mm**, pour **12 mm** d’épaisseur nominale dessinée. Le DR 2 indique « chambre 2 » sous le détail.

~~~text
                    Cellier
         ═══════════════════════════   4 + 4
 Appui   │   3       3       3     │   Appui
         │ ~~~  8  ~~~~~  8  ~~~~~ │
         │       3       3      3  │
         ═══════════════════════════   4 + 4
                    Côté chambre
~~~

Tracer les deux parements, chacun à deux BA 13 à joints croisés, à raison de 1,25 mm par peau au 1/10 pour des plaques de 12,5 mm. Selon les DT 7 et 8, la cavité entre parements mesure au moins **70 mm**, soit **7 mm** au 1/10. Les montants intermédiaires sont doublés dos à dos et posés en quinconce, avec l’entraxe maximal de **0,60 m** sur une même face. Le DR 2 représente trois couples appuyés sur chaque face. Les décaler d’une face à l’autre, fermer aux appuis et hachurer les panneaux de laine de 70 mm en continu. Reporter les repères de Q3. En coupe de pied, représenter de bas en haut le plancher, le ruban résilient à cellules fermées et le rail bas R 70. Placer le mastic acrylique entre plancher et parement. En tête, la séparation atteint le plafond béton ou la sous-face de couverture. Les doublages et plafonds suspendus viennent en butée.

> [!PIEGE]
> Le croisement des joints concerne les plaques d'une même face. Le quinconce concerne les montants : ceux d'une face sont décalés par rapport à ceux de l'autre face. Si l'on dessine un montant intermédiaire partagé par les deux parements, on crée une liaison différente de l'ossature alternée prescrite.

### Q3
> [!INDICATION]
> Pour chaque repère, identifier sa famille : ossature, parement, fixation, isolant, joint ou étanchéité.

> [!INDICATION]
> Pour les vis, se demander combien de peaux la fixation traverse. Pour les enduits, distinguer la fonction du produit qui reçoit la bande de celle du produit de finition.

#### Solution

**Nomenclature commune aux DR 1 et 2.** Le code couleur proposé accompagne les numéros sur les dessins.

| N° | Couleur | Désignation | Fonction |
|---:|---|---|---|
| 1 | Bleu foncé | Rail R 70 | Guider et maintenir l’ossature en pied et en tête. |
| 2 | Rouge | Montant M 70 | Former une reprise d’ossature et fournir un appui de vissage. |
| 3 | Orange | Montant M 48 | Former l’ossature alternée et porter les plaques. |
| 4 | Beige | Plaque de plâtre BA 13 | Former les deux peaux de chaque parement. |
| 5 | Noir | Vis TTPC 25 | Fixer la première peau sur le profil métallique. |
| 6 | Violet | Vis TTPC 35 | Fixer la seconde peau à travers la première sur le profil. |
| 7 | Brun | Vis TRPF | Assembler les profils métalliques. |
| 8 | Jaune | Laine minérale, 70 mm | Garnir la cavité et contribuer à l’isolement acoustique. |
| 9 | Vert clair | Bande papier pour joint | Assurer la continuité entre plaques. |
| 10 | Vert foncé | Bande armée | Assurer la continuité et protéger une arête saillante. |
| 11 | Gris foncé | Enduit PR 4 | Garnir le joint et enrober la bande. |
| 12 | Gris clair | Enduit GDX | Finir le joint avant décoration. |
| R | Bleu clair | Ruban résilient à cellules fermées | Assurer l’étanchéité entre le rail bas et le support. |
| M | Rose | Mastic acrylique | Assurer l’étanchéité entre le sol et le parement. |

Les repères R et M complètent les douze lignes renseignées du DR 3 pour le détail de pied.

> [!METHODE]
> Un numéro se lit même lorsque le dessin est photocopié en noir et blanc. Utiliser le même numéro et la même couleur sur les deux coupes, et relier à chaque élément une fonction observable dans l'assemblage.

## 1.2 — Réaliser un bon de commande

Le sous-détail se calcule à partir des **quantités consommées**, avec les pertes prévues et des prix d'achat ramenés à l'unité. Le bon de commande se calcule à partir des **conditionnements achetés**. Garder les deux colonnes d'unités visibles tout au long de la conversion.

### Q4
> [!INDICATION]
> Repérer toutes les séparations de l'article 5.3.2 sur les plans de niveau, puis vérifier où elles s'arrêtent en tête dans la coupe.

> [!INDICATION]
> Pour un retour en L, comparer les cotes mesurées hors tout avec un développé mesuré sur l'axe. La surface se calcule selon la convention de métré retenue.

#### Solution

**DR 4 — Avant-métré de l’article 5.3.2.** Les cloisons en L sont relevées aux DT 2 à 4 et la cloison droite de 1,98 m au DT 5. Les hauteurs du DT 6 vont jusqu’au support supérieur. On applique à chaque niveau la convention de développé hors tout du DR 4.

$$
S=L_{\text{développé}}\,H
$$

| Niveau et logement | Développé (m) | Hauteur brute (m) | Surface (m²) |
|---|---:|---:|---:|
| RDC, A-002 | 0,44 + 0,65 | 2,64 | 2,8776 |
| R+1, A-102 | 0,44 + 0,65 | 2,56 | 2,7904 |
| R+2, A-202 | 0,44 + 0,65 | 2,56 | 2,7904 |
| R+3, A-302 | 1,98 | 3,01 | 5,9598 |
| **Total DR 4** | | | **14,4182** |

**Surface suivant la convention du DR 4 : 14,42 m².** Pour un développé à l’axe des deux branches, retrancher une épaisseur de 0,12 m par angle commun. Les trois L mesurent alors chacun 0,97 m en développé et le métré total est **13,49 m²**. Les 15 m² de Q6 constituent la base imposée pour l’achat.

> [!PIEGE]
> Le métré porte sur le mètre carré de cloison. Les quatre peaux interviennent dans le ratio d'approvisionnement des plaques, au moment de valoriser les fournitures. Multiplier déjà le métré par quatre ferait compter deux fois cette composition.

### Q5
> [!INDICATION]
> Relever les quantités de base au DT 8 et distinguer le partage des montants entre références de la majoration pour chutes.

> [!INDICATION]
> Mettre à côté de chaque taux son assiette, en particulier pour les frais généraux et la marge. Écrire le prix de revient en fonction du prix de vente avant d'isoler ce dernier.

#### Solution

**DR 5 — Sous-détail pour 1 m² de cloison.** Le DT 8 donne 4,20 m² de BA 13 et 7 m de montants avant pertes. Affecter 2 m aux M 70 et 5 m aux M 48, puis appliquer 10 % de chute à ces trois fournitures. Appliquer 5 % de perte à la laine et répartir 0,66 kg de poudre en deux tiers de PR 4 et un tiers de GDX. Le prix d’achat HT est calculé avec la remise de 42 %.

$$
DS_i=q_i\,p_{i,\mathrm{catalogue}}\,(1-0{,}42)
$$

| Fourniture | Quantité pour 1 m² | PU catalogue ramené à l’unité (€) | Déboursé net (€/m²) |
|---|---:|---:|---:|
| BA 13 | 4,62 m² | 3,58 | 9,59 |
| Rail R 70 | 1,15 m | 1,87 | 1,25 |
| Montant M 48 | 5,50 m | 1,54 | 4,91 |
| Montant M 70 | 2,20 m | 2,27 | 2,90 |
| Vis TTPC 25 | 6 | 8,39 / 1 000 | 0,03 |
| Vis TTPC 35 | 20 | 14,28 / 1 000 | 0,17 |
| Vis TRPF | 10 | 21,57 / 500 | 0,25 |
| Ruban résilient | 0,80 m | 34,69 / 15 | 1,07 |
| Mastic acrylique | 100 mL | 2,48 / 310 | 0,46 |
| Bande papier | 2,80 m | 7,11 / 150 | 0,08 |
| Bande armée | 0,60 m | 17,30 / 30 | 0,20 |
| PR 4 | 0,44 kg | 22,51 / 25 | 0,23 |
| GDX | 0,22 kg | 29,57 / 25 | 0,15 |
| Laine de 70 mm | 1,05 m² | 3,52 | 2,14 |
| **Total sur valeurs non arrondies** | | | **23,43** |

| Étape | Calcul | Montant (€/m²) |
|---|---|---:|
| Main-d’œuvre | 1,10 h/m² × 23,35 €/h | 25,69 |
| Déboursé sec (DS) | Fournitures + main-d’œuvre | 49,12 |
| Frais de chantier (FC) | 2 % du DS | 0,98 |
| Coût de production (CP) | DS + FC | 50,10 |
| Frais généraux (FG) | 45 % du déboursé de main-d’œuvre | 11,56 |
| Prix de revient (PR) | CP + FG | 61,66 |
| Marge et aléas | 12 % du prix de vente HT | 8,41 |

Le prix de revient représente 88 % du prix de vente HT.

$$
PV_{\mathrm{HT}}=\frac{PR}{1-0{,}12}
$$

**Prix de vente de l’article 5.3.2 : 70,07 € HT/m².**

> [!METHODE]
> Reconstituer les assiettes du bas vers le haut : le prix de revient reçoit les frais généraux, puis la marge est définie sur le prix de vente. Avec 12 % sur la vente, une vente de 100 € laisse 88 € pour couvrir le coût. La division par 0,88 réalise cette proportion.

### Q6
> [!INDICATION]
> Se placer sur la surface explicitement imposée à cette question. Pour chaque article, multiplier le ratio par cette surface.

> [!INDICATION]
> Comparer la quantité obtenue au contenu d'un conditionnement. Mettre les deux dans la même unité et repérer de quel côté il faut arrondir.

#### Solution

**DR 6 — Commande pour les 15 m² imposés.** Soit $r$ la consommation par mètre carré et $c$ le contenu d’un article, exprimé dans la même unité que le besoin. Le nombre d’articles est

$$
N=\left\lceil\frac{15r}{c}\right\rceil
$$

| Réf. DR 6 | Produit | Ratio par m² | Besoin | Conditionnement | À commander |
|---|---|---:|---:|---|---:|
| 501403 | BA 13 | 4,62 m² | 69,30 m² | 3,60 m² | **20 plaques** |
| 1317003 | Rail R 70 | 1,15 m | 17,25 m | 3 m | **6 rails** |
| 1305103 | Montant M 48 | 5,50 m | 82,50 m | 2,99 m | **28 montants** |
| 1307203 | Montant M 70 | 2,20 m | 33,00 m | 2,99 m | **12 montants** |
| 38320 | Vis TTPC 25 | 6 | 90 | Boîte de 1 000 | **1 boîte** |
| 38420 | Vis TTPC 35 | 20 | 300 | Boîte de 1 000 | **1 boîte** |
| 1044420 | Vis TRPF | 10 | 150 | Boîte de 500 | **1 boîte** |
| 2015003 | Ruban résilient | 0,80 m | 12,00 m | Rouleau de 15 m | **1 rouleau** |
| 4653620 | Mastic acrylique | 100 mL | 1 500 mL | Cartouche de 310 mL | **5 cartouches** |
| 29303 | Bande papier | 2,80 m | 42,00 m | Rouleau de 150 m | **1 rouleau** |
| 29603 | Bande armée | 0,60 m | 9,00 m | Rouleau de 30 m | **1 rouleau** |
| 28003 | PR 4 | 0,44 kg | 6,60 kg | Sac de 25 kg | **1 sac** |
| 28203 | GDX | 0,22 kg | 3,30 kg | Sac de 25 kg | **1 sac** |
| 4719 | Laine de 70 mm | 1,05 m² | 15,75 m² | Ballot de 6 m² | **3 ballots** |

Le DT 9 indique **1074420** pour les mêmes vis TRPF. Vérifier la référence auprès du fournisseur. À R+3, la hauteur brute de 3,01 m impose de vérifier le jeu de pose et le calepinage avec les longueurs proposées de 2,99 m et 3 m.

> [!PIEGE]
> Le quotient du besoin par le colisage est un nombre de colis. Même un dépassement de quelques centimètres sur la quantité totale impose le colis supplémentaire : onze montants M 70 donnent 32,89 m, alors que la quantité calculée est de 33,00 m. La longueur disponible par pièce reste à contrôler sur le calepinage.

### Q7
> [!INDICATION]
> Le nombre à facturer dépend de la présentation du catalogue. Vérifier si le DR 7 chiffre le prix par colis ou par unité de consommation.

> [!INDICATION]
> Reprendre le quantitatif de Q6, puis calculer le prix remisé et la TVA. Contrôler aussi la cohérence entre la date d'émission et la date souhaitée.

#### Solution

**Bon de commande n° 203595, établi à Brest le 19 septembre 2014.** Acheteur : Ets Cloison déco, 8 rue du Pont de Bois, 29200 Brest. Fournisseur : Société Tanguy Matériaux, ZI de Loscoat, 29200 Brest. Affaire : Le Moulin de Goarem Vors, Guipavas (29), partie A, lot 05. Livraison : date à confirmer, le 29 septembre 2013 préimprimé étant antérieur à l’émission. Visa : le gérant.

Le total d’une ligne correspond au nombre de conditionnements multiplié par son prix catalogue, puis par 0,58.

| Réf. DR 7 | Désignation et conditionnement | Nombre | PU catalogue (€) | PU net HT affiché (€) | Total net HT (€) |
|---|---|---:|---:|---:|---:|
| 501403 | BA 13, 300 × 120 cm | 20 | 12,89 | 7,48 | 149,52 |
| 1317003 | Rail R 70, 3 m | 6 | 5,61 | 3,25 | 19,52 |
| 1305103 | M 48, 2,99 m | 28 | 4,60 | 2,67 | 74,70 |
| 1307203 | M 70, 2,99 m | 12 | 6,79 | 3,94 | 47,26 |
| 38320 | TTPC 25, 1 000 vis | 1 | 8,39 | 4,87 | 4,87 |
| 38420 | TTPC 35, 1 000 vis | 1 | 14,28 | 8,28 | 8,28 |
| 1044420 à vérifier | TRPF, 500 vis | 1 | 21,57 | 12,51 | 12,51 |
| 2015003 | Ruban résilient, 15 m | 1 | 34,69 | 20,12 | 20,12 |
| 4653620 | Mastic, 310 mL | 5 | 2,48 | 1,44 | 7,19 |
| 29303 | Bande papier, 150 m | 1 | 7,11 | 4,12 | 4,12 |
| 29603 | Bande armée, 30 m | 1 | 17,30 | 10,03 | 10,03 |
| 28003 | PR 4, 25 kg | 1 | 22,51 | 13,06 | 13,06 |
| 28203 | GDX, 25 kg | 1 | 29,57 | 17,15 | 17,15 |
| 4719 | Laine de 70 mm, 6 m² | 3 | 21,12 | 12,25 | 36,75 |

D’après les PU par conditionnement du DR 7, en arrondissant après sommation des valeurs nettes, la commande s’élève à **425,09 € HT**, **85,02 € de TVA** à 20 % et **510,11 € TTC**. Le téléphone et le fax sont à renseigner si disponibles.

> [!METHODE]
> Avec des prix au mètre, multiplier d'abord la longueur exacte du colis par le PU puis choisir une convention d'arrondi. Le DR 7 affiche les prix par colis au centime et calcule ses lignes avant d'arrondir la remise. Les écarts d'un centime se contrôlent en comparant l'ordre des opérations.

## Étude 2 — Peinture

Le lot est chiffré du salaire jusqu'à l'offre. L'effectif sert à pondérer le déboursé moyen. Le prix de vente unitaire s'applique ensuite à la surface de l'article dans le devis. Le nettoyage suit son propre chiffrage de sous-traitance.

## 2.1 — Chiffrage de l’ouvrage 7.6.1 « Toile de verre sur support en béton »

## 2.1.1 — Calcul du déboursé horaire de main-d’œuvre

**Rappel de cours.** Une heure de présence peut être productive ou improductive. Le salaire et les heures supplémentaires correspondent à des règles de rémunération, tandis que le déboursé horaire de production divise le coût total de l'employeur par les heures effectivement productives.

### Q8
> [!INDICATION]
> Reconstituer la semaine à partir des horaires journaliers du DT 10.

> [!INDICATION]
> Quel volume horaire sert d'assiette au taux d'improductivité ? Distinguer la base contractuelle de paie du nombre d'heures passées au travail.

#### Solution

Les quatre journées de 8 h et le vendredi de 4 h donnent **36 h de présence hebdomadaire**. Pour 4,33 semaines par mois, la présence vaut 155,88 h. Le temps improductif correspond à 3 % de cette présence, soit 4,6764 h.

$$
T_{\mathrm{productif}}=36\times4{,}33\times(1-0{,}03)
$$

**Temps productif mensuel par personne : 151,20 h.** Les 35 h servent de base au salaire, la 36e est rémunérée comme heure supplémentaire et fait partie de la présence.

> [!METHODE]
> Écrire les unités à chaque étape : heures par semaine × semaines par mois donne des heures par mois. Le taux d'improductivité est une part du temps observé et la majoration de la 36e heure est une règle de paie.

### Q9
> [!INDICATION]
> Construire d'abord un tableau avec deux colonnes de catégories et trois sous-totaux : soumis, charges et exonéré.

> [!INDICATION]
> Le vendredi, on vient travailler le matin. Comparer le nombre de déplacements et le nombre de repas comptés sur place. Ventiler chaque indemnité selon son plafond.

#### Solution

**DR 8 — Déboursé mensuel d’un OE1 et d’un CE1.** Le salaire de base du DT 10 est mensualisé sur 151,67 h. Le transport et le trajet sont comptés sur cinq jours, le panier sur les quatre journées complètes. Le taux de charges est de 80 %.

| Poste mensuel | Calcul | OE1 (€) | CE1 (€) |
|---|---|---:|---:|
| Salaire mensuel de base | Grille DT 10 | 1 458,70 | 1 972,50 |
| 36e heure majorée de 25 % | Taux horaire de 9,62 € ou 13,01 € × 4,33 × 1,25 | 52,07 | 70,42 |
| Prime du chef d’équipe | Salaire de base du CE1 / 10,85 | — | 181,80 |
| Fraction soumise du transport | 5 × 4,33 × (4,63 − 4,50) | 2,81 | 2,81 |
| Trajet, entièrement soumis | 5 × 4,33 × 1,96 | 42,43 | 42,43 |
| Fraction soumise du panier | 4 × 4,33 × (9,45 − 8,70) | 12,99 | 12,99 |
| **A. Assiette des charges** | Total des postes soumis | **1 569,01** | **2 282,95** |
| **B. Charges sociales** | 80 % de A | **1 255,21** | **1 826,36** |
| Part exonérée du panier | 4 × 4,33 × 8,70 | 150,68 | 150,68 |
| Part exonérée du transport | 5 × 4,33 × 4,50 | 97,43 | 97,43 |
| **C. Indemnités exonérées** | Somme des deux parts | **248,11** | **248,11** |
| **Déboursé mensuel** | A + B + C, sur valeurs non arrondies | **3 072,32** | **4 357,42** |

> [!PIEGE]
> Une indemnité exonérée reste un paiement. Les fractions au-delà des plafonds entrent dans l'assiette des cotisations. L'assiette est donc différente du montant total versé, et l'employeur supporte à la fois ces versements et les charges.

### Q10
> [!INDICATION]
> Additionner les coûts des salariés en comptant tous les OE1. Additionner ensuite leurs heures productives.

> [!INDICATION]
> L'unité demandée est l'heure de main-d'œuvre d'une personne. Pour une heure d'intervention de tous les salariés, combien d'heures individuelles sont payées ?

#### Solution

Pour 151,2036 h productives par personne, les déboursés horaires sont **20,32 €/h par OE1** et **28,82 €/h par CE1**. L’équipe compte deux OE1 et un CE1.

$$
DH_{\mathrm{moyen}}=\frac{2DM_{\mathrm{OE1}}+DM_{\mathrm{CE1}}}{3T_{\mathrm{productif}}}
$$

**Déboursé horaire moyen : 23,15 € par heure productive de main-d’œuvre.** Une heure travaillée simultanément par les trois personnes coûte **69,46 €**.

> [!METHODE]
> La moyenne pondérée est indispensable si les effectifs diffèrent. S'ils ont aussi des volumes horaires différents, additionner les heures individuelles réelles au dénominateur. Le taux de 24,25 €/h utilisé plus loin provient d'une consigne propre au sous-détail.

> [!PIEGE]
> Ne pas mélanger deux bases horaires. Le dossier de correction imprime 151,55 h (35 h × 4,33), puis retranche 3 % de 36 h pour arriver à 146,87 h productives. La présence réelle est de 36 h par semaine, soit 155,88 h, et la base de 35 h ne sert qu'au salaire mensuel. Ce même dossier compte cinq paniers exonérés (188,36 €) alors que le vendredi finit à midi, et additionne 1 569,39 € pour un OE1 dont les postes font 1 568,99 €. Il arrive ainsi à 24,09 €/h pour l'équipe, contre 23,15 € ici.

## 2.1.2 — Calcul du prix de vente hors taxe

Établir le coût des fournitures et le temps de main-d'œuvre séparément. Pour les fournitures, suivre dans l'ordre le conditionnement, la remise et la quantité nécessaire par mètre carré. Pour les frais, noter à côté de chaque pourcentage l'assiette demandée dans le DT 12 bis.

### Q11
> [!INDICATION]
> Pour un rendement en m² par litre, écrire d'abord son inverse. Respecter le nombre de couches prévu dans le CCTP.

> [!INDICATION]
> Traiter pertes et remises sur des colonnes différentes. Pour le dégraissant, le bidon contient plusieurs litres et le prix par litre doit être calculé avant le coût par mètre carré.

#### Solution

**DR 9 — Fournitures par m² de béton fini.** Une quantité issue d’un rendement s’obtient en divisant le nombre de couches par le rendement, puis en majorant des pertes. Pour un conditionnement de contenu $c$, au prix catalogue $P$, avec remise $r$, le prix d’achat par unité de matériau vaut

$$
p_{\mathrm{net}}=\frac{P(1-r)}{c}
$$

| Matériau | Calcul de la consommation par m² fini | PU net HT et calcul | Déboursé (€/m² fini) |
|---|---|---|---:|
| Film de protection | 0,40 m² | 8,78 / 75, soit 0,11707 €/m² | 0,04683 |
| Dégraissant Lessiv’net | 1/60 L | 16,76 / 5, soit 3,352 €/L | 0,05587 |
| Enduit de rebouchage | 0,150 kg | 24,71 / 25, soit 0,9884 €/kg | 0,14826 |
| Enduit pelliculaire | 0,650 kg pour l’enduisage repassé | 17,14 / 25, soit 0,6856 €/kg | 0,44564 |
| Abrasif, deux ponçages | 2 / 40, soit 0,050 feuille | 2,50 / 10, soit 0,25 €/feuille | 0,01250 |
| Impression Muroprim | 1,03 / 10, soit 0,103 L | 17,43 × 0,40, soit 6,972 €/L | 0,71812 |
| Colle Climcol V | 0,175 × 1,05, soit 0,18375 kg | 49,61 × 0,36 / 20, soit 0,89298 €/kg | 0,16409 |
| Toile de verre | 1 × 1,10, soit 1,10 m² | 1,45 €/m² | 1,59500 |
| Soytex, deux couches | 2 × 1,03 / 9, soit 0,22889 L | 257,55 × 0,40 / 15, soit 6,868 €/L | 1,57201 |
| Vernis 825 | 1,05 / 15, soit 0,070 L | 49,88 / 5, soit 9,976 €/L | 0,69832 |

**Déboursé total des matériaux : 5,45662 €/m², soit 5,46 €/m².**

> [!PIEGE]
> Pour le Lessiv'net, 3,352 €/L est un prix unitaire de produit. Le coût de 0,05587 €/m² résulte du facteur 1/60 L/m². Écrire les unités permet de voir où un rendement a déjà été appliqué.

### Q12
> [!INDICATION]
> Calculer le déboursé sec avec le taux horaire imposé au DT 12 bis. Lire la désignation de chaque ligne de peinture aussi attentivement que sa durée.

> [!INDICATION]
> Reconstituer le coût de production et le coût de revient de l'exercice de référence. Retrouver chaque taux et l'appliquer au même stade du calcul unitaire.

#### Solution

**DR 10 — Prix de vente unitaire.** Le DT 12 bis fixe le déboursé de main-d’œuvre à **24,25 €/h** pour ce poste. La ligne de base de la correction ci-dessous reprend les durées de réalisation du DR 10, dont **0,15 h/m² pour les deux couches**. Le DT 12 donne une durée de peinture différente, chiffrée en variante.

| Tâche | Temps du DR 10 (h/m²) |
|---|---:|
| Protection des sols | 0,01 |
| Dégraissage | 0,01 |
| Brossage | 0,01 |
| Rebouchage | 0,03 |
| Enduisage repassé | 0,05 |
| Ponçage isolé dans le DR 10 | 0,01 |
| Impression | 0,08 |
| Collage et pose de la toile | 0,15 |
| Deux couches de Soytex | 0,15 |
| Vernis | 0,08 |
| **Total** | **0,58** |

$$
DS=DS_{\text{matériaux}}+24{,}25\,T
$$

Les données annuelles du DT 12 bis donnent un coût de production de 3 233 692,27 € et un coût de revient de 4 090 437,24 €. Chaque taux s’applique à son assiette.

| Étape | Taux et assiette | Montant (€/m²) |
|---|---|---:|
| Matériaux et main-d’œuvre | 5,45662 + 24,25 × 0,58 | 19,52162 |
| Frais de chantier | 70 228,89 / 3 163 463,38, soit 2,2200 % du DS | 0,43338 |
| Coût de production | DS + FC | 19,95500 |
| Frais généraux | 856 744,97 / 3 233 692,27, soit 26,4943 % du CP | 5,28694 |
| Coût de revient | CP + FG | 25,24195 |
| Marge et aléas | 331 374,02 / 4 090 437,24, soit 8,1012 % du CR | 2,04490 |
| **Prix de vente HT unitaire sur la base du DR 10** | CR + marge et aléas | **27,29** |

Les taux exacts produisent le coefficient de passage du déboursé sec au prix de vente.

$$
K=\frac{4\,421\,811{,}26}{3\,163\,463{,}38}
$$

Avec la durée imprimée au **DT 12**, soit **0,75 h/m² par couche**, on obtient 1,93 h/m² en conservant la ligne de ponçage du DR 10. Le DS passe à 52,25912 €/m² et le **prix de vente à 73,05 € HT/m²**. Si les deux ponçages sont intégralement comptés dans le rebouchage et l’enduisage repassé, supprimer la ligne séparée de 0,01 h, ce qui donne 1,92 h/m² et **72,71 € HT/m²** avec le temps de peinture du DT 12. Cette divergence de durée doit être levée pour un prix contractuel.

**Écart avec le dossier de correction (Q12).** Le DR 10 imprimé aboutit à 27,14 € HT. Il applique 0,39 € de frais de chantier à un déboursé sec de 19,46 € (2,22 % de 19,46 € donnent 0,43 €), et chiffre le dégraissage à 0,00 € : le coût de 0,06 € par m² y est lu comme un prix au litre (3,352 € le litre, à raison de 1/60 L/m², donne 0,0559 € par m²). Le DT 12 imprime 0,75 h/m² par couche ; à 0,075 h/m² par couche, il donnerait exactement les 0,15 h du DR 10, mais cette lecture n'est pas retenue sans confirmation.

> [!METHODE]
> Le produit des trois coefficients successifs se simplifie. Le rapport CP/DS applique les frais de chantier, le rapport CR/CP ajoute les frais généraux, et CA/CR ajoute la marge. Dans leur produit, les assiettes intermédiaires s'éliminent. Le rapport CA/DS permet donc une vérification indépendante du prix, à partir des chiffres non arrondis.

## 2.1.3 — Quantité d’ouvrage à réaliser

Tracer le contour à métrer avec un trait distinct pour chaque nature de support. Porter à part les embrasures et les ouvertures. Si plusieurs niveaux sont identiques, calculer le premier en détail puis indiquer explicitement la répétition.

### Q13
> [!INDICATION]
> Vérifier au CCTP quels locaux et quels supports relèvent de l'article 7.6.1.

> [!INDICATION]
> Sur le DR 11, les embrasures ajoutent de la surface et les vides en retirent. Trouver les niveaux répétitifs et contrôler séparément le dernier.

#### Solution

**DR 11 — Métré de la toile sur béton des quatre sas.** Pour chaque niveau, multiplier le développé des murs en béton par la hauteur finie de 2,50 m, ajouter les tableaux de l’ascenseur et retrancher les ouvertures.

$$
S_{\mathrm{nette}}=L\,H+S_{\mathrm{tableaux}}-S_{\mathrm{portes}}-S_{\mathrm{ascenseur}}
$$

Le développé des trois premiers sas est donné par 0,18 + 0,40 + 1,51 + 3,03 + 3,00 + 1,60 + 0,18 + 2,00 + 1,25, soit 13,15 m. Au R+3, le développé est de 17,31 m, obtenu par 0,18 + 2,28 + 1,51 + 2,28 + 3,03 + 3,00 + 1,60 + 0,18 + 2,00 + 1,25. Les deux jambages et le linteau de l’ascenseur donnent un développé de 6,00 m sur 0,18 m de profondeur.

| Sas | Nombre | Murs bruts par sas (m²) | Tableaux (+) (m²) | Portes 0,90 × 2,10 m (−) | Baie 1,60 × 2,20 m (−) | Net par sas arrondi (m²) |
|---|---:|---:|---:|---|---:|---:|
| RDC, R+1, R+2 | 3 | 32,875 | 1,08 | 3 portes, 5,67 m² | 3,52 | 24,77 |
| R+3 | 1 | 43,275 | 1,08 | 4 portes, 7,56 m² | 3,52 | 33,28 |

Le DR 11 totalise les quatre surfaces arrondies par niveau.

$$
S_{\mathrm{DR11}}=3\times24{,}77+33{,}28
$$

**Quantité à reporter suivant le DR 11 : 107,59 m².** La somme calculée avant arrondi par sas vaut **107,57 m²**.

> [!METHODE]
> Garder une colonne pour chaque déduction et une autre pour chaque ajout. Une ouverture déduite de la face du mur laisse des surfaces à revêtir sur les tableaux. En gardant les millièmes jusqu'au total, on peut quantifier exactement l'effet d'un arrondi anticipé.

## 2.2 — Étude de sous-traitance

Pour comparer deux offres reçues TTC avec le prix signé HT, les ramener sur une même base fiscale. La décision demande aussi de vérifier le périmètre d'intervention et les conditions de réception.

### Q14
> [!INDICATION]
> Relire l'objet des offres dans le dossier travail. Commencer par calculer leur montant hors taxe.

> [!INDICATION]
> Les frais généraux sont proportionnels au montant sous-traité HT. Le coût de revient doit couvrir ce montant et les frais.

#### Solution

Les deux offres portent sur le **nettoyage de réception et de livraison, article 7.7**. Retirer la TVA de 20 % et ajouter 6 % de frais généraux, calculés sur le montant sous-traité HT.

$$
CR=\frac{P_{\mathrm{TTC}}}{1+0{,}20}\,(1+0{,}06)
$$

| Entreprise | Offre TTC (€) | Montant sous-traité HT (€) | Frais généraux (€) | Coût de revient HT (€) |
|---|---:|---:|---:|---:|
| 1 | 2 493,37 | 2 077,81 | 124,67 | **2 202,48** |
| 2 | 2 815,20 | 2 346,00 | 140,76 | **2 486,76** |

> [!PIEGE]
> Une TVA de 20 % correspond à une multiplication par 1,20 du HT. Pour revenir du TTC au HT, on inverse ce coefficient. Les 6 % de frais sont ensuite calculés en supplément du prix HT.

### Q15
> [!INDICATION]
> Comparer le même prix facturé au maître d'ouvrage avec chacun des deux prix de revient.

> [!INDICATION]
> Pour le pourcentage, conserver l'assiette demandée et le signe. Examiner la qualification du sous-traitant, les délais et les autorisations prévues.

#### Solution

Le prix de vente du nettoyage reste **2 268,00 € HT**. Le résultat et son taux se calculent comme suit.

$$
B=PV_{\mathrm{HT}}-CR
$$

$$
t=\frac{B}{PV_{\mathrm{HT}}}
$$

| Entreprise | Résultat (€) | Résultat en % du prix de vente HT |
|---|---:|---:|
| 1 | **+65,52** | **+2,89 %** |
| 2 | **−218,76** | **−9,65 %** |

**Retenir l’entreprise 1** si elle assure l’intégralité du nettoyage dans le délai convenu et si la maîtrise d’œuvre et la maîtrise d’ouvrage autorisent la sous-traitance comme prévu au DT 11 ter. Une équipe spécialisée peut sécuriser la date de réception ou libérer l’équipe interne pour un autre chantier. La marge disponible est de 65,52 €.

> [!METHODE]
> Garder la même assiette de comparaison pour les deux prestataires. Un résultat positif, même modeste, peut être approprié si la prestation libère l'équipe pour une tâche mieux rémunérée et que le délai ainsi que le périmètre sont contractualisés.

## 2.3 — Construction de l’offre de prix

### Q16
> [!INDICATION]
> Reporter au devis la surface et le PU déterminés dans les questions précédentes et conserver le forfait de nettoyage signé.

> [!INDICATION]
> Vérifier les montants des deux pages du DR 13. Calculer la TVA sur la somme HT du lot et contrôler la cohérence entre les trois totaux.

#### Solution

**DR 13 — Devis n° 12DE314C du 12 novembre 2014, lot 07 Peinture.** Prestige Décoration, ZAC de Kérébars, 29820 Guilers, à Armorique Habitat, parc d’innovation de Mescoat, 29419 Landerneau Cedex. Construction de 14 logements collectifs à Goarem Vors, Guipavas. Validité de l’offre : trois mois. Le devis applique la quantité de Q13 et le prix unitaire recalculé de Q12 sur la base du DR 10.

| Réf. | Ouvrage | Unité | Quantité | PU HT (€) | Montant HT (€) |
|---|---|---|---:|---:|---:|
| 7.1 | Ouvrages métalliques | m² | 76 | 11,50 | 874,00 |
| 7.2.1 | Portes prépeintes | m² | 296 | 8,50 | 2 516,00 |
| 7.2.2 | Huisseries, plinthes et poteaux | m² | 368 | 12,50 | 4 600,00 |
| 7.2.3 | Tablettes | U | 14 | 35,00 | 490,00 |
| 7.3 | Canalisations | Forfait | 1 | 350,00 | 350,00 |
| 7.4.1 | Plafonds béton et sous-faces d’escalier | m² | 866 | 4,20 | 3 637,20 |
| 7.4.2 | Plafonds en plaques | m² | 1 151 | 8,30 | 9 553,30 |
| 7.5.1 | Enduit sur murs béton | m² | 498 | 4,20 | 2 091,60 |
| 7.5.2 | Peinture satinée sur murs | m² | 2 873 | 8,80 | 25 282,40 |
| 7.6.1 | Toile de verre sur béton, peinture et vernis | m² | 107,59 | 27,29 | **2 936,13** |
| 7.7 | Nettoyage de réception et de livraison | Ensemble | 1 | 2 268,00 | 2 268,00 |
| | **Total HT** | | | | **54 598,63** |

La TVA à 20 % s’élève à **10 919,73 €** et le **total TTC à 65 518,36 €**. Si le DT 12 est appliqué avec le ponçage isolé du DR 10, le PU de **73,05 € HT/m²** porte la ligne 7.6.1 à **7 859,45 € HT** et le devis à **59 521,95 € HT**, soit **71 426,34 € TTC**. Dans la variante à 72,71 € HT/m² sans ponçage isolé, le total vaut **59 485,37 € HT**, soit **71 382,44 € TTC**.

> [!METHODE]
> Contrôler le devis avec la somme des neuf postes déjà chiffrés, 49 394,50 €, et le forfait de nettoyage de 2 268,00 €. Seul l'article 7.6.1 change lorsqu'on révise son métré ou son temps unitaire. En gardant la base constante, on peut refaire rapidement les trois totaux.

**Écart avec le DR 13 imprimé.** Le DR 13 du dossier de correction porte 25,48 €/m² pour la ligne 7.6.1, soit 2 741,39 €, et un total HT de 54 403,89 €. Sa TVA imprimée, 10 663,16 €, n'est pas égale à 20 % de ce total (10 880,78 €) ; le TTC imprimé est de 65 067,06 €. Cette rédaction retient le prix recalculé de Q12, 27,29 €/m², soit 2 936,13 € pour la ligne et 54 598,63 € HT.

## Étude 3 — Revêtements de sols

Le mode opératoire décrit l'enchaînement technique. Le planning combine les charges du bordereau avec les horaires, congés et temps d'attente. Le bilan utilise ensuite des dépenses constatées, à comparer au prix de vente signé.

## 3.1 — Étude de mise en œuvre

Une ligne de mode opératoire doit associer une action contrôlable, le détail qui conditionne sa réussite et l'outillage correspondant. Repérer dans les DT les valeurs qui changent concrètement le geste, notamment l'état du support, le gommage, l'affichage et le délai de soudure.

### Q17
> [!INDICATION]
> Délimiter les volées à traiter, puis classer les opérations par ordre d'exécution depuis la réception du support jusqu'aux finitions.

> [!INDICATION]
> Relire les fiches de pose et de colle en suivant le trajet de la pièce, du débit au marouflage. Identifier les deux temps d'attente qui précèdent la mise en contact et la soudure au palier.

#### Solution

**DR 14 et DR 14 bis — Mode opératoire TARASTEP.** Il s’applique aux volées au-dessus du R+1. La première volée, du RDC au R+1, est carrelée. La marche intégrale comprend le plat, le nez strié et la contremarche. Le CCTP prévoit une finition par clips.

| N° | Action | Détails techniques | Matériel et matériaux |
|---:|---|---|---|
| 1 | Réceptionner et baliser | Vérifier la conformité du revêtement, l’aspect, les teintes et la disponibilité d’un accès de remplacement. Contrôler la sécheresse, la cohésion, la planéité et la propreté du support. Air et support à 10 °C au minimum. | Fiches DT 13 à 15 bis, règle, thermomètre, balisage |
| 2 | Reprofiler les nez | Remplir le creux sous un bec de corbin. Arrondir une arête vive en plusieurs passes. Vérifier un rayon de nez supérieur à 12 mm. | Mortier adapté ou profil de reprise, meuleuse avec aspiration, gabarit |
| 3 | Ragréer et dépoussiérer | Ragréer les plats et les contremarches, avec un produit thixotrope en partie verticale. Après séchage, poncer et aspirer. Sur ragréage autolissant, appliquer le primaire PE 360 et le laisser sécher 1 h. Respecter les 24 h du DT 16 avant recouvrement du ragréage. | Ragréage P3, lisseuse, primaire, abrasif et aspirateur |
| 4 | Préparer les fonds et repérer les nez | Coller les embases de clip dans les angles rentrants. Tracer la ligne médiane de chaque arrondi du nez. | Embases H 158, colle, crayon |
| 5 | Relever et débiter | Relever et numéroter les pièces. Débiter la veille dans le sens longitudinal avec 5 cm de surlongueur. Préparer les première et dernière contremarches contrastées sur au moins 10 cm, en soudant à plat les pièces rapportées si nécessaire. | TARASTEP, mètre, gabarit, couteau de solier, soudeuse |
| 6 | Tracer et présenter à sec | Au dos, tracer le repère parallèle aux stries aux deux tiers de la zone striée depuis le plat. Vérifier qu’il coïncide avec le milieu de l’arrondi du support. | Règle, crayon, pièces numérotées |
| 7 | Encoller et laisser gommer | Encoller support et envers à raison de 150 à 200 g/m² par face. Couvrir soigneusement les angles et arêtes. À 20 °C et 65 % HR, laisser gommer 20 à 40 min. La fenêtre de contact est d’au moins 2 h, ramenée à 90 min si une face a été encollée la veille. | UZIN WK 222, rouleau mousse et pinceau |
| 8 | Afficher de bas en haut | Présenter le nez en premier, aligner les deux repères, puis dérouler. Le collage par contact est immédiat dès la mise en place. | Pièce de revêtement roulée |
| 9 | Maroufler et reprendre | Presser le nez dans le sens des stries, le plat du milieu vers les bords, l’arrondi vers le bas, puis la contremarche du centre vers les côtés. Reprendre le marouflage après 10 à 20 min. | Roulette, cale à maroufler |
| 10 | Araser et clipser | Ajuster les rives, araser à 2 mm de part et d’autre de l’ergot de l’embase, encliqueter le profil dans le fond de marche. | Couteau, règle, profil de finition |
| 11 | Raccorder au palier | Couper la marche palière à la première strie. Attendre au moins 12 h après collage, puis souder à chaud le joint au palier. | Soudeuse, cordon CR40, araseur |
| 12 | Nettoyer et contrôler | Essuyer les traces fraîches à l’eau tiède. Vérifier adhérence, nez, clips, contraste et soudures. La résistance finale de la colle est atteinte après deux jours dans les conditions de référence. | Chiffon, eau, matériel de nettoyage |

L’éveil à la vigilance de l’article 6.7, réalisé par clous en aluminium scellés, est une prestation distincte. Contrôler le classement U4 P3 E2 C2, la réaction au feu M3 ou Cfl-s1 et l’efficacité acoustique requise d’au moins 17 dB selon le CCTP.

> [!PIEGE]
> Le gommage prépare les films de colle avant l'affichage. La fenêtre de contact est la durée pendant laquelle l'assemblage reste possible. Le délai de soudure du raccord et la résistance finale concernent des étapes ultérieures. Sur un bordereau de travaux, ils doivent apparaître à des endroits différents.

## 3.2 — Étude de planification

**Rappel de cours.** Une charge de travail en heures de main-d'œuvre se divise par l'effectif disponible pour donner une durée lorsque les salariés peuvent travailler en parallèle. Un délai de séchage se décompte en temps écoulé et relève des contraintes d'enchaînement. La disponibilité effective dépend aussi des zones accessibles pendant cette attente.

### Q18
> [!INDICATION]
> Associer à chaque ligne du DR 15 un temps unitaire du DT 16 dans la même unité de mesure.

> [!INDICATION]
> Observer à quel niveau le DR 15 demande la charge qui sera reportée au planning. Additionner les lignes d'un même poste avant de régler la question de l'arrondi.

#### Solution

La charge d’une ligne est le produit de la quantité $Q_i$ par le temps unitaire $u_i$ du DT 16. Additionner les produits avant d’arrondir à l’heure supérieure chaque groupe du DR 15.

$$
T_i=Q_i\,u_i
$$

| Groupe | Tâche | Quantité | TU (h/unité) | Charge (h) |
|---|---|---:|---:|---:|
| A | TMS et chape autonivellante | 255 m² | 0,72 | 183,60 |
| A | Isolant phonique | 36,32 m² | 0,21 | 7,63 |
| B | Primaire et ragréage P3 | 952 m² | 0,10 | 95,20 |
| C | Grès cérame | 36,32 m² | 1,28 | 46,49 |
| C | Plinthe droite | 36,35 m | 0,24 | 8,72 |
| D | Chape ciment armée | 23,55 m² | 0,64 | 15,07 |
| E | Marches carrelées | 20,40 m | 1,24 | 25,30 |
| E | Plinthe en crémaillère | 15,30 m | 0,38 | 5,81 |
| F | PVC Sarlon mousse | 948 m² | 0,44 | 417,12 |
| F | PVC spécial douche | 64,08 m² | 0,80 | 51,26 |
| F | PVC Sarlon trafic | 101,79 m² | 0,58 | 59,04 |
| G | Marches intégrales PVC | 40,80 m | 0,83 | 33,86 |
| G | Éveil à la vigilance par clous | 14 m | 3,80 | 53,20 |
| H | Butoirs de porte | 114 U | 0,11 | 12,54 |
| H | Barres de seuil | 14 m | 0,20 | 2,80 |
| I | Protection à l’eau sous faïence | 112 m² | 0,32 | 35,84 |
| I | Faïence | 210 m² | 0,78 | 163,80 |
| J | Façades de douche et trappes | 14 U | 1,10 | 15,40 |

Le DT 17 intervertit les surfaces de protection et de faïence. Le DR 15 est la base du planning et ses 210 m² de faïence correspondent à 15 m² par logement pour 14 logements.

| Groupe | A | B | C | D | E | F | G | H | I | J | Total |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| Heures à planifier | 192 | 96 | 56 | 16 | 32 | 528 | 88 | 16 | 200 | 16 | **1 240** |

**Charge théorique totale : 1 232,689 h. Charge à planifier selon les regroupements du DR 15 : 1 240 h de main-d’œuvre.**

> [!METHODE]
> Pour le groupe A, les deux produits donnent 183,6000 h et 7,6272 h. Leur somme, 191,2272 h, devient 192 h. Appliquer la même règle à chaque groupe explique l'écart entre la charge à planifier et la somme des dix-huit produits.

### Q19
> [!INDICATION]
> Tracer la capacité hebdomadaire de l'équipe en réservant les congés et les demi-journées de fermeture. Faire apparaître les deux temps de séchage en temps calendaire.

> [!INDICATION]
> Placer les travaux dans l'ordre des supports. Vérifier ensuite chaque ligne par un produit effectif × temps de présence, surtout lors des changements d'effectif et des travaux en parallèle.

#### Solution

**Planning à reporter au DR 16, avec les deux plages d’attente collective comptées au DR 17.** Huit salariés travaillent 8 h du lundi au jeudi et 4 h le vendredi matin. DG est absent en S4 et LD en S5. Les autres salariés sont ES, AV, BM, ND, CT et OG.

| Groupe et prestation | S1 | S2 | S3 | S4 | S5 | S6 | Charge (h) |
|---|---:|---:|---:|---:|---:|---:|---:|
| A. Isolants et chape autonivellante | 192 | 0 | 0 | 0 | 0 | 0 | 192 |
| B. Primaire et ragréage | 0 | 96 | 0 | 0 | 0 | 0 | 96 |
| C. Grès cérame et plinthe droite | 0 | 56 | 0 | 0 | 0 | 0 | 56 |
| D. Chape ciment armée | 0 | 16 | 0 | 0 | 0 | 0 | 16 |
| E. Premier escalier carrelé et crémaillère | 0 | 32 | 0 | 0 | 0 | 0 | 32 |
| F. Revêtements PVC | 0 | 8 | 176 | 196 | 148 | 0 | 528 |
| G. Marches PVC et vigilance | 0 | 0 | 0 | 56 | 32 | 0 | 88 |
| H. Butoirs et seuils | 0 | 0 | 0 | 0 | 16 | 0 | 16 |
| I. Protection sous faïence et faïence | 0 | 0 | 112 | 0 | 56 | 32 | 200 |
| J. Façades de douche et trappes | 0 | 16 | 0 | 0 | 0 | 0 | 16 |
| **Affectation totale** | **192** | **224** | **288** | **252** | **252** | **32** | **1 240** |

- **S1.** Les huit salariés réalisent A du lundi au mercredi, isolants avant coulage. Le séchage occupe le jeudi, le vendredi et le samedi. Reprendre le lundi de S2.
- **S2.** Toute l’équipe fait B le lundi et le mardi matin. Réserver le mardi après-midi et le mercredi matin au séchage du ragréage. Sur les 16 h ouvrées restantes par personne, placer successivement D pendant 2 h, C pendant 7 h, J pendant 2 h, E pendant 4 h et F pendant 1 h. Affecter D, C et E à des supports et zones distincts déjà accessibles et aptes à recevoir leur prestation. En F, commencer sur le PVC hors salles d’eau, après le délai de 24 h.
- **S3.** Sur les 28 premières heures ouvrées, affecter ES, AV, DG et BM à I, les quatre autres à F. Les 8 dernières heures, l’équipe entière passe à F. Avancer la protection et la faïence dans les locaux à libérer en priorité pour le PVC de douche. Exécuter la protection avant la faïence par local.
- **S4.** ES et AV font G pendant les 28 premières heures, les autres présents font F. Tous terminent la semaine sur F. Placer dans G le débit, la pose des marches et le raccord soudé après le délai de 12 h, puis commencer l’éveil à la vigilance. DG est en congé.
- **S5.** Lundi et mardi, affecter ES et AV à G, DG et BM à I, ND, CT et OG à F. Du mercredi matin au jeudi midi, BM est sur I tandis que les six autres sont sur F. Jeudi après-midi, finir F à sept. Vendredi matin, quatre salariés posent butoirs et seuils (H), les trois autres poursuivent I. LD est en congé. Protéger les sols posés et coordonner l’accès aux pièces lors des travaux de faïence.
- **S6.** Lundi, l’équipe réalise les 32 h restantes de I en quatre heures, ou une équipe de quatre en huit heures. Cette proposition conduit à **une fin le lundi S6**, après l’échéance du vendredi S5 à midi.

> [!METHODE]
> Pour contrôler une semaine mixte, relire les affectations salarié par salarié. En S4, deux salariés consacrent 28 h chacun à G. Les cinq autres fournissent 140 h à F sur le même créneau. Les 8 dernières heures à sept ajoutent 56 h à F. Cette vérification retrouve à la fois 252 h productives et les deux charges de la semaine.

### Q20
> [!INDICATION]
> Traduire les deux attentes en heures ouvrées effectivement perdues dans le scénario du DR 17. Comparer la capacité restante avec la charge de Q18.

> [!INDICATION]
> Identifier les tâches indépendantes du ragréage, puis chercher un volume de travail récupérable égal au déficit. Comparer le coût d'un renfort au coût du retard.

#### Solution

La capacité jusqu’au vendredi S5 à midi est de 36 h par semaine sur cinq semaines pour huit personnes, avec deux semaines individuelles de congé à retrancher.

$$
C=5\times36\times8-2\times36
$$

**Capacité avant les attentes : 1 368 h de main-d’œuvre.** Le scénario du DR 17 réserve 12 h ouvrées par salarié pour la prise de la chape et 8 h ouvrées par salarié pour le séchage du ragréage. Ces plages mobilisent respectivement 96 h et 64 h de capacité.

$$
B=1\,368-96-64-1\,240
$$

**Déficit au vendredi S5 à midi : 32 h de main-d’œuvre.** Pour récupérer ces heures, on peut avancer 32 h de travaux indépendants dans les zones accessibles pendant les 24 h avant pose du PVC, affecter un renfort qualifié de 32 h avant l’échéance, répartir des heures supplémentaires autorisées ou sous-traiter une prestation encore disponible. Par exemple, deux équipes de quatre pendant le mardi après-midi et le mercredi matin libèrent 64 h au total si leurs zones sont indépendantes du ragréage. Une seule de ces équipes représente déjà 32 h. Les délais de séchage et les congés de DG et LD restent des contraintes.

Si le déficit subsiste, quatre ouvriers pendant 8 h le lundi S6 achèvent l’ouvrage avec **1 000 €** de pénalité pour une journée de retard, au barème du DT 16. Comparer cette pénalité et le coût des heures du lundi au surcoût d’un renfort avant l’échéance.

> [!PIEGE]
> Le ragréage doit sécher avant la pose du PVC sur la zone traitée. Une faïence ou une préparation dans une autre zone accessible peut être exécutée pendant cette attente si le phasage le permet. Consigner cette possibilité dans le planning évite de soustraire une indisponibilité générale lorsque seuls certains locaux sont concernés.

## 3.3 — Bilan de chantier. Contrôle de rentabilité

Le bilan du lot rapproche des montants HT : celui signé au marché, celui consommé en personnel et fournitures et les frais affectés au chantier. L'écart à la marge prévue se mesure en euros ou en points de pourcentage.

### Q21
> [!INDICATION]
> Additionner les montants réellement dépensés en heures et matériaux, puis ajouter les frais en tenant compte de leurs assiettes.

> [!INDICATION]
> Pour le taux réalisé, partir du prix de vente déjà signé. Pour le prix de vente cible, laisser le prix de revient inchangé et imposer la marge demandée en pourcentage du nouveau prix de vente.

#### Solution

Le montant du lot 06 est **61 237,04 € HT** (DT 17). Le total HT de la facture H&M est de 20 062,63 € (DT 18). Les heures constatées et les frais sont ceux du DT 19.

| Poste | Base de calcul | Montant (€) |
|---|---|---:|
| Main-d’œuvre CE | 360 h × 28,95 €/h | 10 422,00 |
| Main-d’œuvre OE | 872 h × 22,90 €/h | 19 968,80 |
| Fournitures | Total HT de la facture | 20 062,63 |
| **Déboursé sec** | 30 390,80 + 20 062,63 | **50 453,43** |
| Frais de chantier | Forfait | 1 250,00 |
| **Coût de production** | DS + FC | **51 703,43** |
| Frais généraux | 15 % du DS | 7 568,01 |
| **Prix de revient constaté** | CP + FG | **59 271,44** |

Le bilan se mesure sur le prix de vente effectivement signé. Aucune pénalité facturée n’est documentée.

$$
B_{\text{réel}}=PV_{\mathrm{HT}}-PR
$$

$$
t_{\text{réel}}=\frac{B_{\text{réel}}}{PV_{\mathrm{HT}}}
$$

**Bénéfice réalisé : 1 965,60 €, soit 3,21 % du prix de vente HT.** L’écart à l’objectif initial de 8 % est de **4,79 points**.

$$
PR_{\mathrm{cible}}=0{,}92\,PV_{\mathrm{HT}}
$$

À vente inchangée, le prix de revient cible est **56 338,08 €**, soit un écart de **2 933,36 €** entre les deux coûts de revient arrondis. À coût constaté inchangé, viser 8 % du prix de vente implique un prix d’environ **64 425,48 € HT**. Cela représente une hausse d’environ 5,21 % sur le prix signé. Pour les chantiers futurs, rapprocher les consommations et prix des fournitures, les heures par qualification et les frais réels des valeurs prévues au sous-détail, puis réviser les postes qui expliquent l’écart.

> [!METHODE]
> En distinguant bénéfice et hausse de vente, écrire deux calculs séparés. Le premier prend la différence entre le prix signé et le coût constaté. Le second résout l'objectif de marge sur un nouveau prix. Leurs pourcentages répondent à des questions différentes. Pour analyser la cause de l'écart, il faut comparer poste par poste les coûts prévus et réels.

**Écart d'arrondi avec le dossier de correction.** Le dossier imprime 59 271,45 € de prix de revient constaté, contre 59 271,44 € ici ; l'écart d'un centime n'a pas d'effet sur le pourcentage de 3,21 %.

## Bilan

Sur un sujet voisin, commencer par mettre les unités et l'assiette de chaque taux dans les tableaux. Cela permet de contrôler à la fois la longueur du développé, le prix d'achat ramené à la consommation et le taux de marge. Comparer aussi le niveau où le sujet attend un arrondi : colis, sous-total par local, groupe de tâches ou devis entier.

Les questions à savoir refaire sont le sous-détail et le bon de commande (Q5 à Q7), la paie mensuelle et le taux d'une heure productive (Q8 à Q10), la formation d'un prix puis son report dans le devis (Q12 à Q16), et le rapprochement entre charge, capacité et marge réalisée (Q18 à Q21). Lorsque deux documents donnent des chiffres incompatibles, indiquer la pièce utilisée et chiffrer l'effet de l'autre lecture sur le résultat demandé. Pour cet exercice, le point à résoudre avant toute offre est le temps de peinture du DT 12 et du DR 10.
