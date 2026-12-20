# Bac technologique STI2D — Corrigé — Enseignements technologiques transversaux - Bac STI2D - Polynésie - Juin 2018 · Corrigé guidé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | GPT-6.2 Sol | ultra · standard | non renseignée | — |
| Révision | Claude Haiku 5.5 | max · standard | 20/12/2026 | [voir le diff](https://github.com/knoel99/corriges-concours/commits/master/2018/bac-technologique/bac-technologique_sti2d_corrige-enseignements-technologiques-transversaux---bac-sti2d---polynesie---juin-2018_2018/guide.md) |

## Présentation du sujet

L’épreuve 18ET2D dure quatre heures, avec calculatrice autorisée. Le dossier propose trois heures pour l’avion et une heure pour le hangar. Les parties sont indépendantes. La première mobilise le bilan d’énergie, les rendements, les caractéristiques photovoltaïques et le choix d’une structure. La seconde utilise la géométrie, le bilan de forces et la résistance en traction.

Le classement des avions, les bilans de la journée et de la nuit, la vérification de flèche et le calcul de masse fournissent des points d’appui rapides. Garder du temps pour les constructions sur le DR3 et le DR4 et pour les conclusions intermédiaires. Les graphiques et le schéma statique se lisent dans le dossier sujet. Dans le texte, on peut refaire les calculs à partir des lectures indiquées.

## Partie 1 — Comment rendre un avion autonome en énergie sur une distance illimitée par bonnes conditions météorologiques ?

Les critères comparent des avions de missions différentes. L’étude énergétique porte ensuite sur un cycle de 24 heures, puis sur les solutions qui réduisent la consommation ou améliorent la charge. **Rappel de cours.** L’énergie est le produit d’une puissance moyenne et d’une durée. Un rendement compare une sortie utile à l’énergie ou à la puissance reçue.

### Q1.1

> [!INDICATION]
> Repérer les trois cases laissées vides dans la première colonne du DR1. Pour chacune, chercher dans le DT1 la formulation mesurable associée au critère.

#### Solution

La première colonne du DR1 se complète ainsi d’après le DT1.

| Ligne | Critère | Exigence |
| --- | --- | --- |
| 1 | Empreinte de CO₂ en utilisation | 0 kg de CO₂ par kilomètre |
| 4 | Autonomie énergétique en vol | Vol indéfini en bonnes conditions météorologiques |
| 5 | Masse de l’avion | Masse totale inférieure à 2 500 kg |

> [!METHODE]
> Un critère désigne ce que l’on veut vérifier. L’exigence fixe la valeur ou la condition qui permet ensuite d’attribuer le score. La ligne « autonomie en vol » porte sur l’énergie disponible pendant le trajet. La distance de 9 000 km appartient à une autre ligne du DR1.

### Q1.2

> [!INDICATION]
> Lire les caractéristiques de chaque appareil dans le DT2 et traiter une ligne à la fois, en appliquant le même seuil aux quatre appareils.

> [!INDICATION]
> Pour le critère d’autonomie en énergie, repérer à quel moment le rechargement peut avoir lieu.

#### Solution

Les émissions du DT2 sont de 0,33, 0,12, 0,05 et 0 kg de CO₂ par kilomètre dans l’ordre du tableau. Les portées des trois premiers appareils sont respectivement de 2 250, 160 et 30 km. Celle du Solar Impulse 2 est illimitée en bonnes conditions météorologiques. Le Diamond fonctionne au gazole et seuls les panneaux du Solar Impulse 2 permettent la recharge en vol. Les quatre masses, respectivement 2 000, 1 300, 300 et 2 300 kg, satisfont l’exigence.

| Critère du DR1 | Diamond DA42–VI | X-57 de la NASA | Ehang 184 | Solar Impulse 2 |
| --- | ---: | ---: | ---: | ---: |
| Empreinte de CO₂ en utilisation | −1 | −1 | −1 | +1 |
| 9 000 km sans atterrissage | −1 | −1 | −1 | +1 |
| Indépendance vis-à-vis des carburants fossiles | −1 | +1 | +1 | +1 |
| Autonomie énergétique en vol | −1 | −1 | −1 | +1 |
| Limitation de masse | +1 | +1 | +1 | +1 |
| **Total** | **−3** | **−1** | **−1** | **+5** |

> [!PIEGE]
> Les empreintes des appareils électriques sont les valeurs estimées du DT2. Il faut les utiliser telles qu’elles sont données pour le classement. Les notes « carburant fossile » et « empreinte de CO₂ » répondent à deux critères distincts.

### Q1.3

> [!INDICATION]
> Quel score faut-il obtenir pour satisfaire simultanément les cinq critères du DR1 ?

#### Solution

**Le Solar Impulse 2 est le seul appareil à satisfaire les cinq critères**, avec cinq notes positives.

Dans un barème à cinq critères, une seule note négative fait perdre deux points par rapport au total maximal. Chercher une colonne avec cinq notes positives revient donc à chercher le total de +5.

### Q1.4

> [!INDICATION]
> Sur le DT3, suivre la courbe d’altitude depuis le début de la montée jusqu’à la fin de la descente. Associer chaque phase à sa source d’énergie et à son besoin en puissance.

#### Solution

Le jour, la production solaire permet de monter de 5 000 à 10 000 m tout en rechargeant les batteries. L’altitude acquise permet ensuite de planer environ quatre heures en début de nuit. En descendant vers 5 000 m, l’avion vole avec ses moteurs au ralenti. **Le vol plané réduit l’énergie prélevée sur les batteries et donc la capacité de batteries à embarquer.**

> [!METHODE]
> L’altitude acquise pendant la montée correspond à une augmentation de l’énergie potentielle de pesanteur. Entre 18 h et 22 h sur le DT3, l’avion mobilise cette énergie en descendant. Les batteries alimentent toujours les équipements et les moteurs au ralenti, avec une puissance appelée plus faible.

### Q1.5

> [!INDICATION]
> Pour la production solaire, partir du flux reçu par mètre carré. Faire intervenir la surface, puis la durée et la fraction effectivement convertie en électricité.

> [!INDICATION]
> Pour les batteries, regarder l’unité de la densité énergétique afin de déterminer par quelle grandeur la multiplier.

#### Solution

Avec la puissance solaire moyenne surfacique $p_s$, la surface $S$, la durée diurne $t_j$ et le rendement $\eta_{\mathrm{cel}}$, on obtient

$$E_{\mathrm{cel}}=p_s S t_j\eta_{\mathrm{cel}}$$

$$E_{\mathrm{cel}}=520\times269{,}5\times12\times0{,}227\ \mathrm{W\cdot h}$$

$$\boxed{E_{\mathrm{cel}}\simeq381{,}7\ \mathrm{kW\cdot h}}$$

La capacité énergétique totale est le produit de la masse des batteries par leur énergie massique $e_m$.

$$C_{\mathrm{bat}}=m_{\mathrm{bat}}e_m$$

$$C_{\mathrm{bat}}=633\times260\ \mathrm{W\cdot h}$$

$$\boxed{C_{\mathrm{bat}}\simeq164{,}6\ \mathrm{kW\cdot h}}$$

> [!PIEGE]
> Les 520 W·m⁻² sont une puissance solaire incidente moyenne. Le rendement de 22,7 % s’insère comme le facteur 0,227. Les heures conduisent aux W·h avec une puissance en watts. La masse de batterie du bilan est celle du DT3, soit 633 kg.

### Q1.6

> [!INDICATION]
> Convertir la puissance moyenne de vol en énergie sur la durée diurne. Écrire séparément les deux usages de l’énergie produite.

> [!INDICATION]
> Pour vérifier une recharge totale, évaluer le besoin maximal en supposant que les batteries commencent la journée vides.

#### Solution

$$E_{\mathrm{c,j}}=\overline P_{\mathrm{j}}t_{\mathrm{j}}$$

$$E_{\mathrm{c,j}}=12{,}88\times12\ \mathrm{kW\cdot h}$$

$$E_{\mathrm{c,j}}=154{,}56\ \mathrm{kW\cdot h}$$

$$E_{\mathrm{c,j}}+C_{\mathrm{bat}}=319{,}14\ \mathrm{kW\cdot h}$$

Cette demande est inférieure aux 381,74 kW·h produits. **La production diurne suffit au vol et à une recharge complète, même en supposant les batteries initialement vides.**

La différence entre la production et ces deux besoins est d’environ 62,60 kW·h. Dans le cycle répété du DT3, il reste même de l’énergie dans les batteries à l’aube. Comparer à une recharge depuis l’état vide donne une condition suffisante plus exigeante pour le bilan demandé.

### Q1.7

> [!INDICATION]
> Repartir de la puissance moyenne nocturne et mesurer la dépense sur toute la durée de la nuit, phase planée incluse.

> [!INDICATION]
> Pour estimer le niveau de charge restant en fin de nuit, prendre la capacité pleine pour référence.

#### Solution

$$E_{\mathrm{c,n}}=\overline P_{\mathrm{n}}t_{\mathrm{n}}$$

$$E_{\mathrm{c,n}}=9{,}2\times12\ \mathrm{kW\cdot h}$$

$$\boxed{E_{\mathrm{c,n}}=110{,}4\ \mathrm{kW\cdot h}}$$

La capacité de 164,58 kW·h couvre cette dépense. Il reste 54,18 kW·h à l’aube si les batteries étaient pleines au début de la nuit. Le taux de charge restant vaut

$$\boxed{\frac{C_{\mathrm{bat}}-E_{\mathrm{c,n}}}{C_{\mathrm{bat}}}\simeq 32{,}9\,\%}$$

> [!PIEGE]
> La moyenne de 9,2 kW couvre les douze heures de nuit. Elle intègre déjà la phase de descente. Le rapport entre 110,4 kW·h et la capacité donne la fraction consommée. La question de la réserve conduit à la fraction complémentaire.

### Q1.8

> [!INDICATION]
> Assembler les conclusions du jour et de la nuit dans l’ordre d’un cycle. Vérifier que l’état des batteries permet de recommencer le lendemain.

#### Solution

**Le cycle journalier peut se répéter en conditions météorologiques favorables.** Le jour, les cellules alimentent les moteurs et rechargent les batteries. La nuit, les batteries suffisent à alimenter l’avion. La descente planée diminue la dépense nocturne et la capacité de stockage requise.

Le bilan établit l’autonomie pour le vol modélisé de 24 heures, avec l’ensoleillement retenu dans le DT3. Le niveau de charge restant constitue une marge en cas de consommation accrue ou de recharge incomplète. Plusieurs cycles restent possibles si, chaque jour, la production reconstitue l’énergie dépensée.

### Q1.9

> [!INDICATION]
> Chercher le point le plus haut de la courbe du DT5 et lire ses deux coordonnées.

> [!INDICATION]
> Isoler la fréquence de rotation dans la relation proposée. Relever dans le DT1 la vitesse de l’avion et le diamètre de l’hélice.

#### Solution

Sur le DT5, le sommet de la courbe correspond à $\gamma\simeq0{,}05$ et $\eta_{\mathrm h}\simeq0{,}80$. Avec $V_a$ en km·h⁻¹, $d$ en mètres et $N_{\mathrm h}$ en tr·min⁻¹, comme le prévoit la relation de l’énoncé, on obtient

$$N_{\mathrm h}=\frac{V_a}{d\gamma}$$

$$N_{\mathrm h}\simeq\frac{70}{3{,}50\times0{,}05}\ \mathrm{tr\cdot min^{-1}}$$

$$\boxed{N_{\mathrm h}\simeq400\ \mathrm{tr\cdot min^{-1}}}$$

Le rendement maximal associé est **d’environ 80 %**.

> [!PIEGE]
> La relation numérique et le DT5 utilisent ensemble la convention de l’énoncé. On y reporte la vitesse en km·h⁻¹, le diamètre en mètres et on lit une fréquence en tr·min⁻¹. Une conversion isolée de la vitesse modifierait la valeur de la fréquence calculée.

### Q1.10

> [!INDICATION]
> Écrire le rapport d’un réducteur comme fréquence d’entrée divisée par fréquence de sortie. Calculer le rapport voulu avant de consulter le catalogue.

> [!INDICATION]
> Pour le modèle retenu, calculer la fréquence effectivement obtenue et contrôler les deux limites de vitesse.

#### Solution

$$i_{\mathrm{idéal}}=\frac{N_{\mathrm{m,opt}}}{N_{\mathrm{h,opt}}}$$

$$i_{\mathrm{idéal}}=\frac{4\,000}{400}$$

Le rapport idéal est de 10:1. Le rapport disponible le plus proche est 9:1, celui du **DHE008-9**. Pour 4 000 tr·min⁻¹ en entrée, il donne environ 444 tr·min⁻¹ à l’hélice. Les deux vitesses restent sous les limites catalogue respectives de 5 000 et 555,5 tr·min⁻¹.

> [!METHODE]
> Les deux optima déterminent un rapport théorique unique. Avec le modèle disponible, on peut aussi viser 400 tr·min⁻¹ à l’hélice en réglant le moteur vers 3 600 tr·min⁻¹. À chacun de ces réglages, un seul des deux composants est exactement à son optimum de fréquence.

### Q1.11

> [!INDICATION]
> Écrire le rendement d’un étage comme rapport de sa puissance utile sur sa puissance reçue. Relier la sortie de chaque étage à l’entrée du suivant.

#### Solution

Le rendement global est le produit des quatre rendements successifs.

$$\eta_{\mathrm{global}}=\eta_{\mathrm{contrôleur}}\eta_{\mathrm{moteur}}\eta_{\mathrm{réducteur}}\eta_{\mathrm{h}}$$

$$\eta_{\mathrm{global}}=0{,}99\times0{,}91\times0{,}92\times0{,}80$$

$$\boxed{\eta_{\mathrm{global}}\simeq 0{,}663}$$

Avec les rendements retenus dans le bilan, la valeur obtenue dépasse la valeur recherchée de 0,65 d’environ 1,3 point de pourcentage.

> [!METHODE]
> Quand on multiplie les quatre rapports de puissance, les puissances intermédiaires se simplifient. Il reste le rapport entre puissance de traction et puissance électrique reçue. Les nombres en pourcentage du catalogue s’expriment en coefficients avant le produit.

### Q1.12

> [!INDICATION]
> Comparez le résultat du calcul à la cible du DT1 en points de pourcentage. Précisez à quel jeu de rendements se rapporte votre conclusion.

#### Solution

**Au rendement de référence, la chaîne atteint 66,3 %, ce qui satisfait l’exigence de 65 %.** Ce calcul suppose le rendement maximal de l’hélice. Avec le réducteur 9:1 et le moteur à 4 000 tr·min⁻¹, l’hélice tourne vers 444 tr·min⁻¹. Le DT5 indique alors un rendement d’hélice d’environ 0,78, soit un rendement global d’environ 64,6 %, juste sous le seuil. La conformité n’est donc pas démontrée à ce régime. Pour la garantir, il faut améliorer le rendement de chaque composant (contrôleur, moteur, réducteur, hélice) et adapter leurs vitesses de rotation.

L’estimation au régime moteur optimal illustre l’effet du choix catalogue. Avec le rapport 9:1, la valeur de $\gamma$ est voisine de 0,045. La lecture d’environ 0,78 sur le DT5 donne

$$0{,}99\times0{,}91\times0{,}92\times0{,}78\simeq0{,}646$$

Ce résultat, légèrement inférieur à 0,65, reste une estimation graphique. Le calcul de la Q1.11 donne le résultat attendu aux valeurs de référence. Une validation au régime retenu demanderait des rendements plus précis à ce point de fonctionnement.

### Q1.13

> [!INDICATION]
> Distinguer les étapes en série de l’étape en parallèle. À chaque niveau du DR2, repartir des caractéristiques de l’assemblage qui précède.

> [!INDICATION]
> En série, suivre le chemin du courant. En parallèle, identifier la tension commune aux branches.

#### Solution

En série, les tensions à vide s’additionnent et le courant de court-circuit reste celui d’un élément identique. En parallèle, la tension à vide commune est conservée et les courants de court-circuit s’additionnent.

| Assemblage du DR2 | Tension à vide | Courant de court-circuit |
| --- | --- | --- |
| Module, 36 cellules en série | $V_{\mathrm{MOC}}=36\times0{,}6\ \mathrm V$, soit **21,6 V** | $I_{\mathrm{MCC}}=7{,}64\ \mathrm A$ |
| Chaîne (string), 29 modules en série | $V_{\mathrm{SOC}}=29\times21{,}6\ \mathrm V$, soit **626,4 V** | $I_{\mathrm{SCC}}=7{,}64\ \mathrm A$ |
| Panneau, 2 chaînes en parallèle | $V_{\mathrm{POC}}=626{,}4\ \mathrm V$ | $I_{\mathrm{PCC}}=2\times7{,}64\ \mathrm A$, soit **15,28 A** |

> [!METHODE]
> À vide, le courant est nul. L’intersection de la courbe du DR3 avec l’axe des tensions donne alors la tension à vide. En court-circuit, la tension aux bornes est nulle et on lit le courant sur l’autre axe. La puissance vaut zéro à chacun de ces points.

### Q1.14

> [!INDICATION]
> En branchement direct, repérer la tension commune du pack et du panneau sur l’axe horizontal. Utiliser la courbe pour lire l’ordonnée associée.

> [!INDICATION]
> Utiliser le couple tension-courant ainsi trouvé pour calculer la puissance reçue.

#### Solution

Sur le DR3, tracer la verticale d’abscisse 304,5 V. Depuis son intersection avec la caractéristique du panneau, projeter horizontalement sur l’axe des courants. On lit **environ 15 A**.

$$P_{\mathrm{bat}}=U_{\mathrm{bat}}I_{\mathrm{bat}}$$

$$P_{\mathrm{bat}}\simeq 304{,}5\times15\ \mathrm W$$

$$\boxed{P_{\mathrm{bat}}\simeq4{,}57\ \mathrm{kW}}$$

> [!PIEGE]
> Le courant de court-circuit de 15,28 A correspond à une tension nulle, très éloignée de la tension du pack. La lecture au point de raccordement donne un courant voisin, mais c’est l’intersection à 304,5 V qui justifie son emploi. La lecture graphique limite la précision de la puissance.

### Q1.15

> [!INDICATION]
> Comparer la puissance au point de fonctionnement imposé par la batterie à celle du point MPP. Traduire l’écart en conséquence sur la charge.

#### Solution

Le branchement direct impose au panneau la tension du pack, soit 304,5 V au point étudié. Le panneau fournit alors environ 4,57 kW sur les 6,96 kW qu’il pourrait délivrer au point de puissance maximale. **Environ un tiers de la puissance disponible à ce point de comparaison reste inexploité**, ce qui pénalise la recharge et réduit la marge d’autonomie.

La différence est d’environ 2,39 kW, soit 34 % du maximum disponible dans l’exemple. À durée égale et dans ces conditions, le pack reçoit moins d’énergie. Selon l’éclairement, le point de puissance maximale se déplace, alors que le raccordement direct oblige toujours à fonctionner à la tension instantanée du pack.

### Q1.16

> [!INDICATION]
> Repérer sur le DR3 le point marqué comme maximum de puissance. Lire une abscisse et une ordonnée pour ce même point.

#### Solution

Sur le DR3, projeter le point repéré $P_{\mathrm{MPP}}$ sur les deux axes de la caractéristique. Le module MPPT doit faire fonctionner le panneau à une **tension voisine de 500 V** et à un **courant voisin de 13,9 A** dans les conditions du graphique. La puissance maximale indiquée est **6,96 kW**.

> [!METHODE]
> Le DR3 trace le courant en fonction de la tension. Maximiser la puissance revient à rechercher le plus grand produit de ces deux grandeurs. Le produit des coordonnées arrondies donne environ 6,95 kW, cohérent avec l’étiquette à 6,96 kW.

### Q1.17

> [!INDICATION]
> Imaginer que l’éclairement change et que la caractéristique du panneau se déplace. Quelle grandeur le module cherche-t-il à optimiser de nouveau ?

#### Solution

Intercalé entre le panneau et le pack, le MPPT ajuste le point de fonctionnement côté panneau pour extraire la puissance maximale disponible et améliorer le transfert vers les batteries. **Quand l’ensoleillement change, le module suit le déplacement du maximum**, par exemple au passage d’une zone nuageuse.

Le convertisseur adapte les grandeurs électriques côté panneau au point recherché et fournit côté pack des grandeurs compatibles avec la charge. Le maximum suivi est celui de la puissance produite par le panneau à cet instant. La puissance reçue par le pack tient aussi compte du rendement du convertisseur.

### Q1.18

> [!INDICATION]
> Dans le DT1, repérer l’exigence qui limite le déplacement de l’empennage. Appliquer la fraction de longueur à la portion étudiée sur la figure du dossier sujet.

#### Solution

Le DT1 fixe une limite égale au deux-centième de la longueur de la partie du fuselage étudiée.

$$\delta_{\mathrm{adm}}=\frac{L}{200}$$

$$\delta_{\mathrm{adm}}=\frac{13{,}3}{200}\ \mathrm m$$

$$\boxed{\delta_{\mathrm{adm}}\simeq0{,}067\ \mathrm m}$$

> [!METHODE]
> Une limite de flèche écrite comme fraction d’une longueur donne une flèche dans la même unité que cette longueur. Garder 0,0665 m pour la comparaison avec le DT7 et arrondir seulement la valeur demandée dans la réponse.

### Q1.19

> [!INDICATION]
> Sur le DT8, comparer les matériaux à l’aide des droites pointillées. Chercher dans quel sens leur indice augmente.

#### Solution

On repère sur le DT8 les droites d’indice $E/\rho$ constant et on cherche celle d’indice le plus élevé atteignant les matériaux repérés. Le meilleur compromis se trouve dans le domaine des **composites renforcés de fibres de carbone**. Le matériau retenu est le **carbone HR**.

Le module de Young $E$ caractérise la rigidité du matériau. À masse volumique égale, un module de Young plus grand augmente l’indice. À module égal, réduire la masse volumique l’augmente aussi. Les axes du DT8 sont logarithmiques, d’où l’intérêt des droites déjà tracées pour comparer les rapports. Le DT7 donne pour le carbone HR 110 GPa et 1 650 kg·m⁻³.

$$\frac E\rho\simeq6{,}67\times10^7\ \mathrm{m^2\cdot s^{-2}}$$

### Q1.20

> [!INDICATION]
> Comparer d’abord la flèche de chaque solution à la valeur autorisée. Lorsque les deux structures satisfont la limite, comparer leur masse.

#### Solution

Le DT7 fournit les résultats suivants pour les deux structures en carbone HR.

| Géométrie | Déplacement maximal de l’empennage | Masse |
| --- | ---: | ---: |
| Tube | 0,062 m | 246,3 kg |
| Treillis | 0,062 m | 101,6 kg |

Les deux flèches sont identiques et inférieures à la limite de 0,0665 m. **Le treillis est le plus performant** pour les critères étudiés, avec une masse inférieure de 144,7 kg.

Le matériau est le même dans les deux simulations. La différence de masse et l’égalité des déplacements s’interprètent pour les deux géométries et le même chargement. Les deux flèches laissent une marge de 4,5 mm par rapport à la limite exacte.

### Q1.21

> [!INDICATION]
> Prendre la masse de la structure tubulaire comme référence. Calculer la part de masse économisée et préciser la performance mécanique comparée.

#### Solution

Le treillis conserve la même flèche sous le chargement simulé, pour une masse qui représente environ 41 % de celle du tube. **La structure en treillis réduit donc la masse d’environ 59 % à déplacement maximal identique** dans la comparaison du DT7.

L’allègement relatif vaut

$$\frac{246{,}3-101{,}6}{246{,}3}\simeq0{,}5875$$

La masse du tube est environ 2,42 fois celle du treillis. La comparaison porte sur la flèche maximale de l’empennage dans l’essai décrit.

## Partie 2 — Comment abriter le Solar Impulse 2 entre les étapes ?

On vérifie d’abord le critère de masse avec la composition modulaire du hangar. Le bilan statique porte ensuite sur un demi-cylindre soumis à un vent latéral. **Rappel de cours.** À l’équilibre, la somme vectorielle des actions extérieures et la somme de leurs moments sont nulles. En traction simple, la contrainte moyenne est l’effort axial rapporté à la section résistante.

### Q2.1

> [!INDICATION]
> Dans le DT9, repérer la surface courbe et relever le diamètre extérieur et la largeur. Dérouler mentalement la surface pour calculer son aire.

> [!INDICATION]
> La masse surfacique suffit pour le textile modélisé. Lire dans le DT9 la masse de l’équipement qui s’ajoute.

#### Solution

La surface extérieure courbe est le produit du demi-périmètre extérieur par la largeur du module. Le DT9 donne un diamètre extérieur $D$ de 22 m et une largeur $b$ de 8,5 m.

$$S_{\mathrm{ext}}=\frac{\pi D b}{2}$$

$$S_{\mathrm{ext}}\simeq 293{,}74\ \mathrm{m^2}$$

La masse surfacique $\mu$ vaut 0,9 kg·m⁻² et la soufflerie a une masse de 52 kg.

$$m_{\mathrm{mod}}=\mu S_{\mathrm{ext}}+m_{\mathrm{soufflerie}}$$

$$m_{\mathrm{mod}}\simeq 316{,}4\ \mathrm{kg}$$

Avec l’approximation $g\simeq10\ \mathrm{N\cdot kg^{-1}}$, le poids est

$$P_{\mathrm{mod}}=m_{\mathrm{mod}}g$$

$$\boxed{P_{\mathrm{mod}}\simeq3{,}16\ \mathrm{kN}}$$

> [!PIEGE]
> Le coefficient 0,9 kg·m⁻² s’applique déjà à la paroi de l’épaisseur indiquée. Un facteur supplémentaire de 2 m donnerait une unité et un résultat erronés. La multiplication par $g$ convertit la masse en poids, exprimé en newtons.

### Q2.2

> [!INDICATION]
> Distinguer les trois familles de modules et relever leurs effectifs. Multiplier la masse unitaire de chaque famille par le bon effectif avant la somme.

#### Solution

Le hangar comporte six demi-cylindres, deux quarts de sphère et un module central.

$$m_{\mathrm{hangar}}=6m_{\mathrm{mod}}+2m_{\mathrm{quart}}+m_{\mathrm{central}}$$

$$m_{\mathrm{hangar}}\simeq (6\times316{,}4+2\times394+655)\ \mathrm{kg}$$

$$\boxed{m_{\mathrm{hangar}}\simeq3{,}34\ \mathrm t}$$

Masse des câbles négligée, **le seuil de 3,5 t est respecté**.

Avec la masse unitaire du demi-cylindre conservée avant arrondi, la somme est d’environ 3 341 kg, environ 159 kg sous la limite. Si on arrondit d’abord le demi-cylindre à 316 kg, le total vaut 3 339 kg. Les deux calculs donnent 3,34 t à la précision retenue.

### Q2.3

> [!INDICATION]
> Regarder le module dans la direction du vent pour identifier sa projection dans le plan du DT10.

> [!INDICATION]
> Lire la masse volumique de l’air à 10 °C et convertir la vitesse avant de l’élever au carré.

#### Solution

$$V=\frac{100}{3{,}6}\ \mathrm{m\cdot s^{-1}}$$

$$V\simeq27{,}78\ \mathrm{m\cdot s^{-1}}$$

Dans le plan vertical du DT10, la projection est un rectangle de hauteur $D/2$ et de largeur $b$.

$$S=\frac D2b$$

$$S=93{,}5\ \mathrm{m^2}$$

À 10 °C, le DT10 donne $\rho\simeq1{,}25\ \mathrm{kg\cdot m^{-3}}$. Avec $C_x=1$, on obtient

$$F_{Vx}=\frac12\rho S C_x V^2$$

$$F_{Vx}\simeq \frac12\times1{,}25\times93{,}5\times1\times\left(\frac{100}{3{,}6}\right)^2\ \mathrm N$$

$$\boxed{F_{Vx}\simeq45{,}09\ \mathrm{kN}}$$

> [!PIEGE]
> Les 93,5 m² sont la surface vue dans la direction du vent. Les 293,74 m² de la Q2.1 correspondent au textile extérieur courbe. Garder la vitesse non arrondie dans le calcul limite l’erreur, car son influence est quadratique.

### Q2.4

> [!INDICATION]
> Dresser le bilan des actions sur le module lorsque le contact en A disparaît. Pour trois forces non parallèles à l’équilibre, chercher le point commun de leurs droites d’action.

> [!INDICATION]
> Construire le triangle des forces à part. Reporter d’abord la seule force connue en norme et en sens, puis fermer le triangle avec des parallèles aux deux autres supports.

#### Solution

En limite de basculement, l’action en A est nulle. Le module est soumis aux trois forces appliquées en G, B et C. À l’équilibre, leurs supports sont concourants. Sur le DR4, repérer le point $J$ où le support de la résultante en G rencontre celui de l’action des câbles en C. La réaction en B a pour support **la droite $(BJ)$**.

Tracer le vecteur de la résultante imposée, de longueur 4,52 cm à l’échelle 1 cm pour 10 kN. Depuis sa pointe, tracer une parallèle au support de l’action des câbles et, depuis son origine, une parallèle à $(BJ)$. Fermer le triangle des forces. Les côtés associés aux forces en B et C mesurent environ 4,32 et 1,01 cm. Le vecteur en B est orienté vers le haut et la gauche sur le DR4. Celui en C est orienté vers l’ancrage.

| Case du DR4 | Valeur |
| --- | --- |
| $F_B$ | **43,2 kN** |
| $F_C$ | **10,1 kN** |
| État des câbles | **Tendus** |

> [!METHODE]
> La résultante en G est déjà la somme du vent et du poids dans ce modèle. La donnée de 45,2 kN sert à construire le premier côté du triangle. Une fois le point de concours trouvé, la fermeture graphique exprime l’équilibre
>
> $$\vec F_G+\vec F_C+\vec F_B=\vec 0$$
>
> Suivre les flèches bout à bout donne le sens des forces, en particulier la traction du câble vers le sol.

### Q2.5

> [!INDICATION]
> Répartir l’effort de 10,1 kN entre les trois câbles, puis repérer la section résistante du modèle EIE180 dans la documentation.

> [!INDICATION]
> Comparer une contrainte appliquée à une contrainte limite exprimée dans la même unité.

#### Solution

La force totale en C se partage entre trois câbles. Pour le câble EIE180, la section résistante d’acier vaut $A_s=7{,}60\ \mathrm{mm^2}$.

$$\sigma=\frac{F_C}{3A_s}$$

$$\sigma\simeq\frac{10\,100}{3\times7{,}60}\ \mathrm{N\cdot mm^{-2}}$$

$$\boxed{\sigma\simeq443\ \mathrm{MPa}}$$

Avec la limite élastique $R_e$ de 1 560 MPa, le coefficient de sécurité vaut

$$s=\frac{R_e}{\sigma}$$

$$\boxed{s\simeq3{,}52}$$

**Les câbles satisfont la vérification en traction vis-à-vis de la limite élastique.**

> [!PIEGE]
> Le câble de diamètre extérieur 4 mm est constitué de fils. La section d’acier donnée par le constructeur est celle à utiliser. Avec une force en N et cette section en mm², la contrainte est directement en MPa, puisque 1 N·mm⁻² vaut 1 MPa.

### Q2.6

> [!INDICATION]
> Appuyer la conclusion sur les deux vérifications numériques. Préciser quelles forces et quels câbles la modélisation du sujet prend en compte.

#### Solution

Avec une masse d’environ 3,34 t dans le modèle retenu, le hangar satisfait l’exigence de masse liée au transport. Sous le vent latéral de 100 km·h⁻¹ étudié, les trois câbles sollicités travaillent en traction avec un coefficient de sécurité de 3,52. **Le dispositif anti-soulèvement satisfait la vérification pour le cas de charge étudié.**

Le résultat associe la masse du hangar à l’exigence de transport et le coefficient de sécurité à la tenue en traction. Le calcul porte sur les câbles anti-soulèvement du demi-cylindre sous vent latéral à 100 km·h⁻¹. Les câbles de maintien horizontal et les ancrages sont hors du périmètre de cette vérification.

## Bilan

Pour le bilan d’autonomie, passer séparément de la puissance à l’énergie le jour et la nuit. Vérifier que la production permet de reconstituer le stockage, puis que le stockage couvre la demande nocturne. Pour une chaîne de propulsion, associer les rapports de vitesses aux points de fonctionnement et multiplier les rendements correspondants.

Sur une caractéristique photovoltaïque, une tension imposée fixe le courant par lecture de la courbe. Pour juger la structure, contrôler la flèche admissible avant de départager les masses. En statique graphique, déterminer les droites d’action avant de construire le triangle des forces. Pour vérifier le câble, repartir ensuite de l’effort par câble et de la section d’acier.
